"""
Multi-Signal Game UI State, Popup, & Before/After Transition Extractor
with Boosted Single-Pass Lossless Caching & Filtered PaddleOCR (RapidOCR ONNX).

Designed for LINE Rangers 60fps 2340x1080 recordings on Redmi Note 8 Pro.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import re
import shutil
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import cv2
import numpy as np


@dataclass
class Viewport:
    x1: int
    y1: int
    x2: int
    y2: int
    frame_w: int
    frame_h: int

    @property
    def width(self) -> int:
        return self.x2 - self.x1

    @property
    def height(self) -> int:
        return self.y2 - self.y1

    def to_1920x1080(self, x: int, y: int) -> tuple[int, int]:
        rel_x = (x - self.x1) / max(1, self.width)
        rel_y = (y - self.y1) / max(1, self.height)
        nx = int(round(max(0.0, min(1.0, rel_x)) * 1920))
        ny = int(round(max(0.0, min(1.0, rel_y)) * 1080))
        return nx, ny


@dataclass
class SampleFeature:
    sample_idx: int
    frame_no: int
    timestamp_sec: float
    tiles_bgr: np.ndarray      # shape (6, 12, 3) float32
    tiles_edge: np.ndarray     # shape (6, 12) float32
    sharpness: float
    backdrop_ratio: float
    thumb_gray: np.ndarray     # shape (90, 180) uint8 for fine bbox localization


GRID_ROWS = 6
GRID_COLS = 12
WORK_W = 360
WORK_H = 180
PNG_FAST_PARAMS = [cv2.IMWRITE_PNG_COMPRESSION, 1]


def format_ts(sec: float) -> str:
    m = int(sec // 60)
    s = sec - m * 60
    return f"{m:02d}:{s:05.2f}"


def format_ts_slug(sec: float) -> str:
    m = int(sec // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100)) % 100
    return f"{m:02d}m{s:02d}s{cs:02d}"


def slugify(text: str, max_len: int = 36) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip().lower()).strip("_")
    return (cleaned[:max_len].rstrip("_")) or "state"


def detect_active_viewport(video_path: Path) -> Viewport:
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video: {video_path}")
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total = max(1, int(cap.get(cv2.CAP_PROP_FRAME_COUNT)))

    xs1, xs2, ys1, ys2 = [], [], [], []
    for frac in (0.05, 0.20, 0.35, 0.50, 0.65, 0.80, 0.95):
        fno = min(total - 1, max(0, int(total * frac)))
        cap.set(cv2.CAP_PROP_POS_FRAMES, fno)
        ok, frame = cap.read()
        if not ok or frame is None:
            continue
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        col_max = gray.max(axis=0)
        row_max = gray.max(axis=1)
        cx = np.where(col_max > 16)[0]
        ry = np.where(row_max > 16)[0]
        if len(cx) > w // 3 and len(ry) > h // 3:
            xs1.append(int(cx[0]))
            xs2.append(int(cx[-1]) + 1)
            ys1.append(int(ry[0]))
            ys2.append(int(ry[-1]) + 1)
    cap.release()

    if not xs1:
        return Viewport(0, 0, w, h, w, h)
    return Viewport(min(xs1), min(ys1), max(xs2), max(ys2), w, h)


def compute_frame_features(
    frame_bgr: np.ndarray,
    vp: Viewport,
    sample_idx: int,
    frame_no: int,
    timestamp_sec: float,
) -> SampleFeature:
    crop = frame_bgr[vp.y1:vp.y2, vp.x1:vp.x2]
    if crop.size == 0:
        crop = frame_bgr
    small = cv2.resize(crop, (WORK_W, WORK_H), interpolation=cv2.INTER_AREA)
    blurred = cv2.GaussianBlur(small, (3, 3), 0.8)
    gray = cv2.cvtColor(blurred, cv2.COLOR_BGR2GRAY)

    raw_gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    sharpness = float(cv2.Laplacian(raw_gray, cv2.CV_64F).var())

    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    edge_mag = cv2.magnitude(gx, gy)

    th = WORK_H // GRID_ROWS
    tw = WORK_W // GRID_COLS
    tiles_bgr = (
        blurred.astype(np.float32)
        .reshape(GRID_ROWS, th, GRID_COLS, tw, 3)
        .mean(axis=(1, 3))
    )
    tiles_edge = (
        edge_mag
        .reshape(GRID_ROWS, th, GRID_COLS, tw)
        .mean(axis=(1, 3))
    )

    luma_tiles = tiles_bgr.mean(axis=2)
    center_mean = float(luma_tiles[1:5, 2:10].mean()) + 1.0
    border_mask = np.ones((GRID_ROWS, GRID_COLS), dtype=bool)
    border_mask[1:5, 2:10] = False
    border_mean = float(luma_tiles[border_mask].mean()) + 1.0
    backdrop_ratio = border_mean / center_mean

    thumb_gray = cv2.resize(gray, (180, 90), interpolation=cv2.INTER_AREA)

    return SampleFeature(
        sample_idx=sample_idx,
        frame_no=frame_no,
        timestamp_sec=timestamp_sec,
        tiles_bgr=tiles_bgr,
        tiles_edge=tiles_edge,
        sharpness=sharpness,
        backdrop_ratio=backdrop_ratio,
        thumb_gray=thumb_gray,
    )


def tile_diff_matrix(a: SampleFeature, b: SampleFeature) -> np.ndarray:
    color_d = np.abs(a.tiles_bgr - b.tiles_bgr).mean(axis=2)
    edge_d = np.abs(a.tiles_edge - b.tiles_edge) * 0.35
    return color_d + edge_d


HUD_MASK = np.zeros((GRID_ROWS, GRID_COLS), dtype=bool)
HUD_MASK[0, :] = True
HUD_MASK[5, :] = True
HUD_MASK[:, 11] = True
PLAYFIELD_MASK = ~HUD_MASK


def detect_battle_combat_flags(features: list[SampleFeature]) -> np.ndarray:
    n = len(features)
    if n < 6:
        return np.zeros(n, dtype=bool)

    pf_diffs = np.zeros(n, dtype=np.float32)
    hud_diffs = np.zeros(n, dtype=np.float32)
    for i in range(1, n):
        td = tile_diff_matrix(features[i - 1], features[i])
        pf_diffs[i] = float(np.percentile(td[PLAYFIELD_MASK], 80))
        hud_diffs[i] = float(np.median(td[HUD_MASK]))

    win = min(15, max(3, n // 3))
    kernel = np.ones(win, dtype=np.float32) / float(win)
    pf_smooth = np.convolve(pf_diffs, kernel, mode="same")
    hud_smooth = np.convolve(hud_diffs, kernel, mode="same")

    local_pf = np.zeros(n, dtype=np.float32)
    for i in range(n):
        s = max(0, i - 1)
        e = min(n, i + 2)
        local_pf[i] = float(pf_diffs[s:e].max())

    raw_flags = (
        (pf_smooth >= 4.2)
        & (local_pf >= 2.8)
        & (hud_smooth <= 5.5)
        & (pf_smooth > hud_smooth * 1.65)
    )
    return raw_flags


def state_distance(
    a: SampleFeature,
    b: SampleFeature,
    battle_mode: bool = False,
) -> tuple[float, float]:
    td = tile_diff_matrix(a, b)
    if battle_mode:
        hud_td = td[HUD_MASK]
        backdrop_shift = abs(a.backdrop_ratio - b.backdrop_ratio) * 28.0
        center_shift = float(td[1:5, 3:9].mean())
        hud_mean = float(hud_td.mean())
        hud_max = float(hud_td.max())
        if center_shift > 26.0 or backdrop_shift > 8.5:
            return float(td.mean()), float(td.max())
        return hud_mean, hud_max
    else:
        flat = np.sort(td.ravel())
        local_peak = float(0.65 * flat[-1] + 0.35 * flat[-2]) if len(flat) >= 2 else float(flat[-1])
        return float(td.mean()), local_peak


@dataclass
class UIStateSegment:
    state_id: int
    start_sample: int
    end_sample: int
    keyframe_sample: int
    is_battle: bool


@dataclass
class UITransition:
    step_id: int
    from_state_id: int
    to_state_id: int
    before_sample: int
    after_sample: int
    global_diff: float
    local_diff: float
    transition_kind: str
    changed_bbox_vp: tuple[int, int, int, int]


def localize_changed_bbox(
    a: SampleFeature,
    b: SampleFeature,
    vp: Viewport,
    battle_mode: bool = False,
) -> tuple[int, int, int, int]:
    diff = cv2.absdiff(a.thumb_gray, b.thumb_gray)
    if battle_mode:
        td = tile_diff_matrix(a, b)
        if float(td[HUD_MASK].max()) >= 11.0 and float(td[1:5, 3:9].mean()) < 24.0:
            mask = np.zeros_like(diff)
            mask[:16, :] = 1
            mask[74:, :] = 1
            mask[:, 162:] = 1
            diff = diff * mask

    peak = int(diff.max())
    if peak < 10:
        return (0, 0, vp.width, vp.height)
    thresh_val = max(14, int(peak * 0.38))
    _, bw = cv2.threshold(diff, thresh_val, 255, cv2.THRESH_BINARY)
    bw = cv2.morphologyEx(bw, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    ys, xs = np.where(bw > 0)
    if len(xs) == 0:
        return (0, 0, vp.width, vp.height)

    sx = vp.width / 180.0
    sy = vp.height / 90.0
    x1 = max(0, int(xs.min() * sx) - 16)
    y1 = max(0, int(ys.min() * sy) - 16)
    x2 = min(vp.width, int((xs.max() + 1) * sx) + 16)
    y2 = min(vp.height, int((ys.max() + 1) * sy) + 16)
    return (x1, y1, x2, y2)


def classify_transition_kind(
    a: SampleFeature,
    b: SampleFeature,
    global_d: float,
    local_d: float,
    bbox_vp: tuple[int, int, int, int],
    vp: Viewport,
) -> str:
    area_ratio = ((bbox_vp[2] - bbox_vp[0]) * (bbox_vp[3] - bbox_vp[1])) / max(1.0, float(vp.width * vp.height))
    backdrop_delta = b.backdrop_ratio - a.backdrop_ratio

    if backdrop_delta <= -0.16 and b.backdrop_ratio < 0.85:
        return "POPUP_OPEN"
    if backdrop_delta >= 0.16 and a.backdrop_ratio < 0.85:
        return "POPUP_CLOSE"
    if global_d >= 16.0 and area_ratio >= 0.55:
        return "SCENE_CHANGE"
    if area_ratio <= 0.18:
        return "BUTTON_OR_TOGGLE"
    if area_ratio <= 0.52:
        return "POPUP_OR_PANEL_UPDATE"
    return "UI_MOVEMENT"


def segment_states_and_transitions(
    features: list[SampleFeature],
    vp: Viewport,
    min_plateau_samples: int = 3,
    settle_global_thresh: float = 2.6,
    settle_local_thresh: float = 7.2,
    state_global_thresh: float = 4.0,
    state_local_thresh: float = 14.0,
) -> tuple[list[UIStateSegment], list[UITransition]]:
    n = len(features)
    if n == 0:
        return [], []
    if n == 1:
        return [UIStateSegment(1, 0, 0, 0, False)], []

    battle_flags = detect_battle_combat_flags(features)

    settled = np.ones(n, dtype=bool)
    step_instability = np.zeros(n, dtype=np.float32)
    for i in range(1, n):
        b_mode = bool(battle_flags[i] and battle_flags[i - 1])
        gd, ld = state_distance(features[i - 1], features[i], battle_mode=b_mode)
        step_instability[i] = gd + 0.35 * ld
        if gd > settle_global_thresh or ld > settle_local_thresh:
            settled[i] = False

    raw_plateaus: list[tuple[int, int]] = []
    i = 0
    while i < n:
        if not settled[i]:
            i += 1
            continue
        j = i
        while j + 1 < n and settled[j + 1]:
            if battle_flags[j + 1] != battle_flags[i]:
                break
            j += 1
        if (j - i + 1) >= min_plateau_samples:
            raw_plateaus.append((i, j))
        i = j + 1

    if not raw_plateaus:
        best = int(np.argmax([f.sharpness for f in features]))
        return [UIStateSegment(1, 0, n - 1, best, bool(battle_flags[best]))], []

    def pick_best_in_range(s: int, e: int) -> int:
        inner_s = s + 1 if (e - s) >= 2 else s
        inner_e = e - 1 if (e - s) >= 2 else e
        best_i = inner_s
        best_score = -1e18
        for k in range(inner_s, inner_e + 1):
            score = features[k].sharpness - 8.0 * float(step_instability[k])
            if score > best_score:
                best_score = score
                best_i = k
        return best_i

    merged: list[list[int]] = []
    for (ps, pe) in raw_plateaus:
        rep = pick_best_in_range(ps, pe)
        if not merged:
            merged.append([ps, pe, rep])
            continue

        prev_s, prev_e, prev_rep = merged[-1]
        both_battle = bool(battle_flags[prev_rep] and battle_flags[rep])
        gd, ld = state_distance(features[prev_rep], features[rep], battle_mode=both_battle)

        prev_tail = pick_best_in_range(max(prev_s, prev_e - 5), prev_e)
        gd_tail, ld_tail = state_distance(features[prev_tail], features[rep], battle_mode=both_battle)
        eff_gd = max(gd, gd_tail)
        eff_ld = max(ld, ld_tail)

        if eff_gd < state_global_thresh and eff_ld < state_local_thresh and (battle_flags[prev_rep] == battle_flags[rep]):
            merged[-1][1] = pe
            merged[-1][2] = pick_best_in_range(merged[-1][0], pe)
        else:
            merged.append([ps, pe, rep])

    states: list[UIStateSegment] = []
    for idx, (ms, me, mrep) in enumerate(merged, 1):
        states.append(
            UIStateSegment(
                state_id=idx,
                start_sample=ms,
                end_sample=me,
                keyframe_sample=mrep,
                is_battle=bool(battle_flags[mrep]),
            )
        )

    transitions: list[UITransition] = []
    for idx in range(len(states) - 1):
        st_a = states[idx]
        st_b = states[idx + 1]

        tail_end = st_a.end_sample - 1 if (st_a.end_sample - st_a.start_sample) >= 2 else st_a.end_sample
        tail_start = max(st_a.start_sample, tail_end - 5)
        before_s = pick_best_in_range(tail_start, tail_end)

        head_start = st_b.start_sample + 1 if (st_b.end_sample - st_b.start_sample) >= 2 else st_b.start_sample
        head_end = min(st_b.end_sample, head_start + 5)
        after_s = pick_best_in_range(head_start, head_end)

        b_mode = bool(st_a.is_battle and st_b.is_battle)
        gd, ld = state_distance(features[before_s], features[after_s], battle_mode=b_mode)
        bbox_vp = localize_changed_bbox(features[before_s], features[after_s], vp, battle_mode=b_mode)
        kind = classify_transition_kind(features[before_s], features[after_s], gd, ld, bbox_vp, vp)

        transitions.append(
            UITransition(
                step_id=idx + 1,
                from_state_id=st_a.state_id,
                to_state_id=st_b.state_id,
                before_sample=before_s,
                after_sample=after_s,
                global_diff=round(gd, 2),
                local_diff=round(ld, 2),
                transition_kind=kind,
                changed_bbox_vp=bbox_vp,
            )
        )

    return states, transitions


class PaddleOcrAnalyzer:
    """
    Boosted Game-UI PaddleOCR (PP-OCR ONNX via rapidocr_onnxruntime):
    1. Runs DBNet text_detector on active viewport (960px fast mode, 1440px full_res mode).
    2. Filters out dimmed inactive backdrop boxes & tiny copyright/timer clutter in fast mode,
       or preserves all legible UI labels/buttons in full_res mode.
    3. Runs SVTR text_recognizer ONLY on selected foreground boxes.
    """

    def __init__(self) -> None:
        from rapidocr_onnxruntime import RapidOCR
        self.engine = RapidOCR()
        # rapidocr-onnxruntime renamed text_detector/text_recognizer to
        # text_det/text_rec; support both so the pipeline runs on either.
        if not hasattr(self.engine, "text_detector") and hasattr(self.engine, "text_det"):
            self.engine.text_detector = self.engine.text_det
        if not hasattr(self.engine, "text_recognizer") and hasattr(self.engine, "text_rec"):
            self.engine.text_recognizer = self.engine.text_rec

    def analyze_frame(
        self,
        frame_bgr: np.ndarray,
        vp: Viewport,
        backdrop_ratio: float = 1.0,
        max_boxes: int = 22,
        full_res: bool = False,
    ) -> list[dict[str, Any]]:
        crop = frame_bgr[vp.y1:vp.y2, vp.x1:vp.x2]
        if crop.size == 0:
            crop = frame_bgr

        cap_w = 1440 if full_res else 960
        eff_max_boxes = max(max_boxes, 38) if full_res else max_boxes
        target_w = min(cap_w, crop.shape[1])
        scale = crop.shape[1] / float(target_w)
        target_h = max(1, int(round(crop.shape[0] / scale)))
        resized = cv2.resize(crop, (target_w, target_h), interpolation=cv2.INTER_AREA)

        dt_boxes, _ = self.engine.text_detector(resized)
        if dt_boxes is None or len(dt_boxes) == 0:
            return []

        dt_boxes = self.engine.sorted_boxes(dt_boxes)
        gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
        is_modal = (backdrop_ratio < 0.72) and (not full_res)

        scored_boxes: list[tuple[float, np.ndarray]] = []
        min_bh = 8 if not full_res else 10
        for box in dt_boxes:
            b = np.asarray(box, dtype=np.float32)
            xs = b[:, 0]
            ys = b[:, 1]
            x1, y1 = max(0, int(xs.min())), max(0, int(ys.min()))
            x2, y2 = min(target_w, int(xs.max()) + 1), min(target_h, int(ys.max()) + 1)
            bw, bh = x2 - x1, y2 - y1
            if bh < min_bh or bw < 10:
                continue
            patch = gray[y1:y2, x1:x2]
            if patch.size == 0:
                continue
            p95_luma = float(np.percentile(patch, 95))
            if is_modal and p95_luma < 120.0:
                continue
            priority = bh * (0.5 + p95_luma / 255.0)
            scored_boxes.append((priority, b))

        if not scored_boxes:
            return []

        scored_boxes.sort(key=lambda pair: pair[0], reverse=True)
        selected = [pair[1] for pair in scored_boxes[:eff_max_boxes]]

        img_crops = self.engine.get_crop_img_list(resized, selected)
        rec_res, _ = self.engine.text_recognizer(img_crops)
        if not rec_res:
            return []

        items: list[dict[str, Any]] = []
        for b, (text_raw, conf_raw) in zip(selected, rec_res):
            text = str(text_raw).strip()
            conf = float(conf_raw)
            if not text or conf < 0.48:
                continue
            xs = [pt[0] * scale + vp.x1 for pt in b]
            ys = [pt[1] * scale + vp.y1 for pt in b]
            x1 = max(0, int(round(min(xs))))
            y1 = max(0, int(round(min(ys))))
            x2 = min(vp.frame_w, int(round(max(xs))))
            y2 = min(vp.frame_h, int(round(max(ys))))
            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2
            cx19, cy10 = vp.to_1920x1080(cx, cy)
            items.append({
                "text": text,
                "confidence": round(conf, 3),
                "bbox_2340": [x1, y1, x2, y2],
                "center_2340": [cx, cy],
                "center_1920": [cx19, cy10],
            })

        items.sort(key=lambda d: (d["bbox_2340"][1] // 36, d["bbox_2340"][0]))
        return items


def _norm_alnum(s: str) -> str:
    return re.sub(r"[^a-z0-9/★+%]", "", s.lower())


def is_system_notification_shade(
    ocr_items: list[dict[str, Any]],
    frame_bgr: np.ndarray | None = None,
    vp: Viewport | None = None,
) -> bool:
    """
    Detect Android SystemUI Notification Shade / Screen-Recorder stop overlay
    OR pulled-down Android top status bar (clock/battery in black notch bars)
    so non-game frames & personal notifications are excluded.
    """
    compact_all = " ".join(_norm_alnum(it["text"]) for it in ocr_items)
    strong_markers = (
        "recordingscreen",
        "screenrecordingsaved",
        "systemui",
        "systemul",
        "signinrequired",
    )
    if any(m in compact_all for m in strong_markers):
        return True
    has_carrier = any(_norm_alnum(it["text"]).startswith("telko") for it in ocr_items)
    has_stop_or_rec = any(k in compact_all for k in ("stop", "recording", "taptoview"))
    if has_carrier and has_stop_or_rec:
        return True

    # Pixel check for Android top status-bar swipe overlay (white clock/battery inside black pillarbox margin)
    if frame_bgr is not None and vp is not None and frame_bgr.shape[0] >= 900:
        gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY) if frame_bgr.ndim == 3 else frame_bgr
        if vp.x1 >= 48:
            top_p99 = float(np.percentile(gray[8:64, 8:vp.x1 - 8], 99))
            mid_p99 = float(np.percentile(gray[200:900, 8:vp.x1 - 8], 99))
            if top_p99 > 80.0 and mid_p99 < 25.0:
                return True
        if (vp.frame_w - vp.x2) >= 48 and gray.shape[1] >= vp.frame_w:
            r_top_p99 = float(np.percentile(gray[8:64, vp.x2 + 8:vp.frame_w - 8], 99))
            r_mid_p99 = float(np.percentile(gray[200:900, vp.x2 + 8:vp.frame_w - 8], 99))
            if r_top_p99 > 80.0 and r_mid_p99 < 25.0:
                return True

    return False


def has_center_loading_spinner(frame_bgr: np.ndarray | None, vp: Viewport | None = None) -> bool:
    """
    Detect LINE Rangers' centered dark translucent 192x192 (+/-96px at 1080p) server-loading spinner box.
    """
    if frame_bgr is None or frame_bgr.size == 0:
        return False
    h, w = frame_bgr.shape[:2]
    cx = (vp.x1 + vp.x2) // 2 if vp is not None else w // 2
    cy = (vp.y1 + vp.y2) // 2 if vp is not None else h // 2
    half = max(36, int(round(96 * h / 1080.0)))
    out_margin = max(12, int(round(24 * h / 1080.0)))
    if cx < half + out_margin or cy < half + out_margin or cx + half + out_margin > w or cy + half + out_margin > h:
        return False

    patch = frame_bgr[cy - half:cy + half, cx - half:cx + half]
    if patch.shape[0] < 72 or patch.shape[1] < 72:
        return False
    gray = cv2.cvtColor(patch, cv2.COLOR_BGR2GRAY)
    sat = patch.max(axis=2).astype(np.int16) - patch.min(axis=2).astype(np.int16)

    # Four inner corners inside the 192x192 dark rounded box but outside the central rotating white spokes
    c1, c2 = int(round(patch.shape[0] * 0.09)), int(round(patch.shape[0] * 0.25))
    c3, c4 = patch.shape[0] - c2, patch.shape[0] - c1
    corners_g = [
        gray[c1:c2, c1:c2],
        gray[c1:c2, c3:c4],
        gray[c3:c4, c1:c2],
        gray[c3:c4, c3:c4],
    ]
    c_meds = [float(np.median(c)) for c in corners_g]
    if max(c_meds) > 66.0 or min(c_meds) < 10.0 or (max(c_meds) - min(c_meds)) > 18.0:
        return False
    c_stds = [float(np.std(c)) for c in corners_g]
    if max(c_stds) > 12.0:
        return False
    corners_sat = [
        float(np.median(sat[c1:c2, c1:c2])),
        float(np.median(sat[c1:c2, c3:c4])),
        float(np.median(sat[c3:c4, c1:c2])),
        float(np.median(sat[c3:c4, c3:c4])),
    ]
    if max(corners_sat) > 32.0:
        return False

    r1, r2 = int(round(patch.shape[0] * 0.30)), int(round(patch.shape[0] * 0.70))
    core = gray[r1:r2, r1:r2]
    if float(np.percentile(core, 97)) < 120.0 or float(np.percentile(core, 15)) > 64.0:
        return False

    # Contrast jump between just outside the 192x192 spinner box and its dark interior edge
    span = int(round(half * 0.55))
    outer_top = cv2.cvtColor(frame_bgr[cy - half - out_margin:cy - half - 4, cx - span:cx + span], cv2.COLOR_BGR2GRAY)
    inner_top = gray[c1:c2, patch.shape[1] // 2 - span:patch.shape[1] // 2 + span]
    outer_left = cv2.cvtColor(frame_bgr[cy - span:cy + span, cx - half - out_margin:cx - half - 4], cv2.COLOR_BGR2GRAY)
    inner_left = gray[patch.shape[0] // 2 - span:patch.shape[0] // 2 + span, c1:c2]
    jump_top = float(np.median(outer_top)) - float(np.median(inner_top))
    jump_left = float(np.median(outer_left)) - float(np.median(inner_left))
    if max(jump_top, jump_left) < 8.0:
        return False
    return True


EXACT_BUTTON_TOKENS: set[str] = {
    "ok",
    "cancel",
    "yes",
    "no",
    "next",
    "start",
    "skip",
    "acceptall",
    "accept",
    "claim",
    "claimall",
    "get",
    "go",
    "close",
    "auto",
    "x2",
    "retry",
    "confirm",
    "agree",
    "playagain",
    "oncemore",
    "gototeam",
    "enter",
    "free",
    "shop",
    "swapshop",
    "history",
    "record",
    "defenders",
    "friendbattle",
    "battle",
    "myteam",
    "upgrade",
    "giftbox",
    "mission",
    "rangers",
    "gear",
    "gift",
    "friendshippoints",
    "friends",
    "guild",
    "sidekick",
    "home",
    "gacha",
    "pvp",
    "advent",
    "lab",
    "infinitower",
    "mainstage",
    "specialstage",
    "dontshowtoday",
}

QUICK_MENU_TOKENS: set[str] = {
    "home",
    "upgrade",
    "mission",
    "gacha",
    "myteam",
    "guild",
    "lab",
    "infinitower",
    "advent",
    "pvp",
    "gear",
    "mainstage",
    "specialstage",
}


TOP_LEFT_HEADER_TOKENS: set[str] = {
    "gacha",
    "pvp",
    "guild",
    "mainstage",
    "specialstage",
    "adventstage",
    "friendbattle",
}


def extract_visible_buttons(
    ocr_items: list[dict[str, Any]],
    frame_bgr: np.ndarray | None = None,
    backdrop_ratio: float = 1.0,
) -> list[str]:
    all_norms = {re.sub(r"[^a-z0-9]", "", it["text"].lower()) for it in ocr_items}
    has_gacha_tab_context = bool(all_norms & {"gear", "gacha"})
    gray = (
        cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
        if (frame_bgr is not None and frame_bgr.size > 0 and frame_bgr.ndim == 3)
        else None
    )
    filter_dim_backdrop = gray is not None and backdrop_ratio < 0.72

    buttons: list[str] = []
    for it in ocr_items:
        raw = it["text"].strip()
        if len(raw) > 22:
            continue
        norm = re.sub(r"[^a-z0-9]", "", raw.lower())
        if not norm:
            continue
        # Exclude sentence-ending fragments (e.g. "Gift!", "Shop.", "PVP.") while keeping "Don't show today."
        if raw.endswith((".", "!", "?", ",")) and not norm.startswith("dontshowtoday"):
            continue
        if norm in EXACT_BUTTON_TOKENS or norm.startswith("dontshowtoday"):
            cx, cy = it.get("center_2340", [0, 0])
            # Exclude top-left static screen headers & Gift Box popup title banner
            if norm in TOP_LEFT_HEADER_TOKENS and cx < 560 and cy < 90:
                continue
            if norm == "giftbox" and cy < 220:
                continue
            # "RANGERS" is only an interactive tab on Gacha Menu; everywhere else it is the "LINE RANGERS" brand logo
            if norm == "rangers" and not (has_gacha_tab_context and 1450 <= cx <= 1780 and 120 <= cy <= 215):
                continue
            # When a modal darkens the outer backdrop, omit dimmed background Lobby/GiftBox buttons
            if filter_dim_backdrop and gray is not None and "bbox_2340" in it:
                x1, y1, x2, y2 = it["bbox_2340"]
                patch = gray[max(0, y1):min(gray.shape[0], y2), max(0, x1):min(gray.shape[1], x2)]
                if patch.size > 0 and float(np.percentile(patch, 95)) < 135.0:
                    continue
            label = f"{raw} ({cx},{cy})"
            if label not in buttons:
                buttons.append(label)
    return buttons


def classify_screen(
    ocr_items: list[dict[str, Any]],
    is_battle: bool,
    backdrop_ratio: float,
    frame_bgr: np.ndarray | None = None,
    has_spinner: bool = False,
) -> tuple[str, list[str]]:
    texts = [it["text"] for it in ocr_items]
    joined = " | ".join(texts).lower()
    norm_tokens = [_norm_alnum(t) for t in texts if _norm_alnum(t)]
    compact = " ".join(norm_tokens)
    nospace = "".join(norm_tokens)
    buttons = extract_visible_buttons(ocr_items, frame_bgr=frame_bgr, backdrop_ratio=backdrop_ratio)

    # Spatial zones in 2340x1080 coordinates
    top_left_headers: list[str] = []
    top_modal_titles: list[str] = []
    right_quick_hits: set[str] = set()
    for it in ocr_items:
        cx, cy = it.get("center_2340", [1170, 540])
        nt = re.sub(r"[^a-z0-9]", "", it["text"].lower())
        if not nt:
            continue
        if cx < 880 and cy < 150:
            top_left_headers.append(nt)
        if 420 <= cx <= 1920 and cy < 250:
            top_modal_titles.append(nt)
        if cx > 1320 and nt in QUICK_MENU_TOKENS:
            right_quick_hits.add(nt)

    header_str = " ".join(top_left_headers)
    header_ns = "".join(top_left_headers)
    modal_str = " ".join(top_modal_titles)

    # 1. Right-side Quick Menu Dropdown overlay (HOME, UPGRADE, MISSION, GACHA, MY TEAM, LAB, etc.)
    if len(right_quick_hits) >= 4 and any(k in right_quick_hits for k in ("home", "upgrade", "lab", "infinitower", "myteam")):
        return "Overlay: Quick Menu Dropdown", buttons

    # 2. High-priority Modals & Popups (Notice Board, Attendance, Gift Box, Gacha Confirm/Summon/Result, Login Rewards, Missions, Notices)
    if sum(1 for tab in ("news", "notice", "schedule", "attend") if tab in top_modal_titles or tab in norm_tokens) >= 3:
        return "Popup: In-Game News / Notice Board", buttons

    if "attendance" in nospace:
        return "Popup: Attendance Event", buttons

    if "acceptallgifts" in nospace:
        return "Popup: Gift Box Confirm (Accept All?)", buttons

    if "unclaimed" in nospace and "gift" in nospace:
        return "Popup: Unclaimed Gift Alert", buttons

    if (
        "giftbox" in modal_str
        or "acceptall" in nospace
        or "/200" in compact
        or ("friendship" in nospace and "gift" in compact and ("points" in nospace or "stageinfo" in nospace or "free" in compact))
    ):
        return "Popup: Gift Box", buttons

    if "playthegacha" in nospace or ("1times" in nospace and "times?" in joined):
        return "Popup: Gacha Confirm (Play Gacha?)", buttons

    if any(nt == "skip" for nt in norm_tokens) and len(norm_tokens) <= 5:
        return "Gacha: Summon Animation", buttons

    if (
        "oncemore" in nospace
        or "gototeam" in nospace
        or (
            any(lvl in compact for lvl in ("1/120", "1/140", "1/100"))
            and "gacha" not in header_ns
            and "aeha" not in header_ns
        )
    ):
        return "Gacha: Result / Obtained Ranger & Gear", buttons

    if any(k in nospace for k in ("receivedreward", "yougotrewards", "rewardsobtained")):
        return "Popup: Received Rewards", buttons

    is_notice_banner = any(
        k in nospace
        for k in (
            "dontshowtoday",
            "collabevent",
            "tieupsticker",
            "tieupbonanza",
            "celebrationpackages",
            "randomdiceevent",
            "decembereventpackage",
            "eventpackage",
            "skillvictorypose",
            "updatecelebration",
            "obtainablerewards",
        )
    ) or ("collablogin" in nospace and ("11/30" in compact or "12/28" in compact or "maintenance" in nospace))

    if is_notice_banner:
        return "Popup: Event Notice Banner", buttons

    if any(k in nospace for k in ("eventrewards", "surpriseloginbonus", "collablogin")):
        return "Popup: Login / Event Bonus", buttons

    if (
        "guild" not in header_ns
        and "guildmissions" not in nospace
        and any(
            k in nospace
            for k in (
                "comebackplayers",
                "clear4dailymissions",
                "finalreward",
                "cumulativelogin",
                "dailymission",
                "weeklymission",
            )
        )
    ):
        return "Popup: Comeback / Event Mission", buttons

    # 3. Battle Clear, Roulette Bonus, & PVP Win Results (checked BEFORE Guild Level Up so Stage Clear + Level Up stays Stage Clear!)
    if "clearbonus" in nospace:
        return "Battle Clear Bonus (Roulette)", buttons
    if "stageclear" in nospace or ("victory" in nospace and "victorypose" not in nospace):
        return "Battle Clear / Victory", buttons
    if ("ruby" in nospace or "chip" in nospace) and any(nt == "ok" for nt in norm_tokens) and any("ar" in nt for nt in norm_tokens):
        return "Battle Clear Bonus: Reward Obtained", buttons

    # 4. Guild & Guild Raid flows
    if "raid" in compact and "complete" in nospace and "damage" in nospace:
        return "Guild Raid: Battle Result (RAID COMPLETE)", buttons
    if "timeover" in nospace:
        return "Guild Raid: Time Over", buttons
    if "guardianintroduction" in nospace:
        return "Guild Raid: Guardian Intro", buttons
    if "raidreward" in nospace and ("guildreward" in nospace or "specialreward" in nospace or "winning" in nospace):
        return "Popup: Guild Raid Reward Info", buttons
    if "levelup" in nospace or "gearchest" in nospace:
        return "Guild Raid: Level Up / Chest Reward", buttons
    if "raidreward" in nospace or any(tag in compact for tag in ("05/50", "06/50", "08/50")):
        return "Guild Raid: Reward & Team Select", buttons
    if "jointhebestguild" in nospace or "fighttogether" in nospace:
        return "Guild: Story Intro", buttons
    if (
        "guildraid" in nospace
        or ("guild" in header_str and "stage1" not in header_ns and "adventstage" not in header_ns)
        or "member50/50" in nospace
        or "joinforceswith" in nospace
        or "guildmissions" in nospace
    ):
        return "Guild Raid / Guild Lobby", buttons

    # 5. PVP & Friend Battle flows (evaluate League Rank / Intro modals BEFORE Ranker Info so dimmed background headers never hijack!)
    if "cannotgetatrophy" in nospace or "continueanyway" in nospace:
        return "PVP: No Trophy Confirm", buttons
    if any(
        k in nospace
        for k in (
            "bestteamintheworld",
            "trophiesaspossible",
            "challengethelegend",
            "aimforthetopofthisseason",
            "changesinpvp",
            "newrules",
            "significantbuff",
            "getadebuff",
            "elementaleffects",
            "differentelement",
            "elementsarekey",
            "elementsarecrucial",
            "taptheiconfordetails",
        )
    ) or ("bronze" in nospace and "trophies" in nospace):
        return "PVP: League Rank / Intro", buttons
    if "rankerinfo" in nospace or ("pvp" in header_str and any(k in nospace for k in ("defenders", "swapshop", "record"))):
        return "PVP Arena: Ranker Info", buttons

    if "friendbattle" in header_ns or ("friendbattle" in nospace and "rankerinfo" not in nospace):
        if any(k in nospace for k in ("guildguardian", "selectaguardian", "watchoveryou")):
            return "Friend Battle: Guardian Setup", buttons
        if "selectateam" in nospace:
            return "Friend Battle: Team & Item Setup", buttons
        return "Friend Battle: Opponent List", buttons

    if any(nt == "win" for nt in norm_tokens) and "lv" in nospace:
        return "PVP / Friend Battle Result (WIN)", buttons

    # 6. Stage Tutorials (checked BEFORE Lobby so "newly added features ... enjoy main stages!" never hijacks as Lobby!)
    if any(
        k in nospace
        for k in (
            "repeatplay",
            "multiplierplay",
            "multiplierfeature",
            "playagainfeature",
            "samestageagain",
            "nextstagefaster",
            "enjoymainstages",
        )
    ):
        return "Stage: Tutorial (Repeat / Multiplier / Shortcut)", buttons

    # 7. Lobby / Home Screen (checked BEFORE non-header Special/Advent/Main Stage buttons on the Lobby bottom-right!)
    is_lobby_banners = any(k in nospace for k in ("freeeventgacha", "puzzleevent", "collectionevent", "rangersgear"))
    is_lobby_bar = "myteam" in nospace and "upgrade" in nospace and "giftbox" in nospace
    has_stage_screen_header = any(
        h in header_ns for h in ("mainstage", "specialstage", "adventstage", "stage1", "gacha", "aeha", "pvp", "guild")
    )
    if (not has_stage_screen_header) and (
        is_lobby_banners
        or is_lobby_bar
        or ("main" in compact and "stage" in compact and any(k in nospace for k in ("giftbox", "collect", "comeback", "new")))
    ):
        return "Lobby / Home Screen", buttons

    # 8. Friend Support & Main/Special/Advent Stage Maps
    if (
        "sidekick" in nospace
        or "selectafriend" in nospace
        or (
            ("adventstage" in header_ns or "stage1" in header_ns)
            and "friends" in compact
            and any(k in compact for k in ("guild", "legend", "start"))
        )
    ):
        if "adventstage" in header_ns:
            return "Advent Stage: Select Friend Support", buttons
        return "Stage: Select Friend Support", buttons

    if "mainstage" in header_ns or ("valleyof" in nospace and "100%" in compact and "stage1" not in header_ns):
        return "Main Stage Map", buttons

    if "stage1" in header_ns or ("valleyofwind" in nospace and "rightoverthere" not in nospace):
        return "Stage: Team & Item Setup", buttons

    if "valleyofwindisrightoverthere" in nospace or "savesally" in nospace:
        return "Main Stage: Story Intro", buttons

    if any(
        k in nospace
        for k in (
            "newadventstage",
            "evolvethemintorangers",
            "difficultylevelforeach",
            "higherthedifficulty",
            "priortoentering",
            "compareyourrangerteam",
        )
    ):
        return "Advent Stage: Tutorial / Difficulty", buttons

    if "adventstage" in header_ns or "adventstage" in nospace:
        if "veryeasy" in nospace or "recommendedability" in nospace or ("stalwarthero" in nospace and "enter" not in compact):
            return "Advent Stage: Stage Info & Entry", buttons
        return "Advent Stage Map", buttons

    if "evolutionmaterials" in nospace or "unleashyourrangers" in nospace:
        return "Special Stage: Tutorial", buttons

    if "specialstage" in header_ns or ("specialstage" in nospace and "home" not in right_quick_hits):
        return "Special Stage Map", buttons

    # 9. Gacha Menu (checked BEFORE Battle HUD so animated showcase banners never misclassify as Battle!)
    if (
        header_ns.startswith("gacha")
        or header_ns.startswith("aeha")
        or ("rangers" in compact and "gear" in compact and any(k in nospace for k in ("myhero", "oddsup", "superleonard", "friendshippoints", "classic", "specialgear", "normalgear")))
    ):
        if "normalgear" in nospace or "allkindsofgear" in nospace:
            return "Gacha Menu (Normal Gear)", buttons
        if "specialgear" in nospace or "collabgearitems" in nospace or "gearrandombox" in nospace:
            return "Gacha Menu (Gear)", buttons
        if "friendshippoints" in nospace:
            return "Gacha Menu (Normal / Friendship)", buttons
        return "Gacha Menu", buttons

    # 10. Active Battle Gameplay HUD
    has_mineral_hud = any(m in compact for m in ("/2500", "/2800", "/2950", "/1000", "taprangerstodispatch"))
    has_auto_hud = any(nt in ("auto", "x2") for nt in norm_tokens) and ("timeleft" in nospace or "lv" in nospace or "%" in compact)
    if has_mineral_hud or has_auto_hud or (is_battle and texts):
        return "Battle Gameplay HUD", buttons

    if "defeat" in nospace or "lose" in compact or "failed" in nospace:
        return "Battle Defeat / Failed", buttons

    if "taptostart" in nospace:
        return "Title Screen", buttons

    if any(k in nospace for k in ("touchscreen", "yellowstone", "staysealed")):
        return "Tutorial / NPC Dialog", buttons

    if has_spinner and not texts:
        return "Loading Overlay", buttons

    if backdrop_ratio < 0.72:
        top_text = texts[0][:32] if texts else "Dialog"
        return f"Modal Popup ({top_text})", buttons

    if texts:
        return f"UI Screen ({texts[0][:28]})", buttons
    return "Transition / Loading Screen", buttons


def describe_transition_action(
    tr: UITransition,
    state_before: dict[str, Any],
    state_after: dict[str, Any],
    vp: Viewport,
) -> str:
    bx1, by1, bx2, by2 = tr.changed_bbox_vp
    abs_bbox = [bx1 + vp.x1, by1 + vp.y1, bx2 + vp.x1, by2 + vp.y1]
    sb_label = state_before["screen_type"]
    sa_label = state_after["screen_type"]
    kind = tr.transition_kind
    b_spin = bool(state_before.get("has_loading_spinner", False))
    a_spin = bool(state_after.get("has_loading_spinner", False))

    if (not b_spin) and a_spin and sb_label == sa_label:
        return f"Klik konfirmasi -> loading / menunggu respons server pada [{sa_label}]"
    if (
        sb_label == "Popup: Event Notice Banner"
        and sa_label == "Popup: Event Notice Banner"
        and abs_bbox[0] < 700
        and abs_bbox[3] > 930
        and (abs_bbox[2] - abs_bbox[0]) < 360
    ):
        return "Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]"

    if kind == "POPUP_OPEN":
        if sb_label == sa_label:
            return f"Popup / dialog baru muncul pada [{sa_label}]"
        return f"Popup terbuka: [{sb_label}] -> [{sa_label}]"
    if kind == "POPUP_CLOSE":
        if sb_label == sa_label:
            return f"Dismiss lapisan popup pada [{sa_label}]"
        return f"Tutup/dismiss popup [{sb_label}] -> lanjut ke [{sa_label}]"
    if kind == "BUTTON_OR_TOGGLE":
        btn_hits: list[str] = []
        for it in state_before["ocr"] + state_after["ocr"]:
            cx, cy = it["center_2340"]
            if (abs_bbox[0] - 60) <= cx <= (abs_bbox[2] + 60) and (abs_bbox[1] - 60) <= cy <= (abs_bbox[3] + 60):
                raw = it["text"].strip()
                norm = re.sub(r"[^a-z0-9]", "", raw.lower())
                if raw.endswith((".", "!", "?", ",")) and not norm.startswith("dontshowtoday"):
                    continue
                if (norm in EXACT_BUTTON_TOKENS or norm.startswith("dontshowtoday")) and raw not in btn_hits:
                    btn_hits.append(raw)
        focus_cx, focus_cy = (abs_bbox[0] + abs_bbox[2]) // 2, (abs_bbox[1] + abs_bbox[3]) // 2
        if btn_hits:
            target = ", ".join(btn_hits[:3])
            if sb_label != sa_label:
                return f"Klik tombol [{target}]: [{sb_label}] -> [{sa_label}]"
            return f"Toggle / klik kontrol UI [{target}] pada [{sb_label}]"
        if sb_label != sa_label:
            return f"Aksi UI lokal pada area ({focus_cx}, {focus_cy}): [{sb_label}] -> [{sa_label}]"
        return f"Perubahan elemen UI lokal pada area ({focus_cx}, {focus_cy}) di [{sb_label}]"
    if sb_label != sa_label:
        return f"Navigasi / aksi dari [{sb_label}] -> [{sa_label}]"
    return f"Perubahan panel / scroll / pilih banner pada [{sa_label}]"


def render_comparison_card(
    before_bgr: np.ndarray,
    after_bgr: np.ndarray,
    tr: UITransition,
    before_ts: float,
    after_ts: float,
    before_title: str,
    after_title: str,
    action_desc: str,
    vp: Viewport,
) -> np.ndarray:
    thumb_w, thumb_h = 930, 430
    b_vis = before_bgr.copy()
    a_vis = after_bgr.copy()

    bx1 = tr.changed_bbox_vp[0] + vp.x1
    by1 = tr.changed_bbox_vp[1] + vp.y1
    bx2 = tr.changed_bbox_vp[2] + vp.x1
    by2 = tr.changed_bbox_vp[3] + vp.y1
    cv2.rectangle(b_vis, (bx1, by1), (bx2, by2), (0, 190, 255), 4)
    cv2.rectangle(a_vis, (bx1, by1), (bx2, by2), (120, 230, 40), 4)

    b_small = cv2.resize(b_vis, (thumb_w, thumb_h), interpolation=cv2.INTER_AREA)
    a_small = cv2.resize(a_vis, (thumb_w, thumb_h), interpolation=cv2.INTER_AREA)

    card_w = thumb_w * 2 + 60
    card_h = thumb_h + 150
    card = np.full((card_h, card_w, 3), (23, 20, 18), dtype=np.uint8)

    cv2.rectangle(card, (0, 0), (card_w, 82), (33, 28, 24), -1)
    header = f"STEP {tr.step_id:02d}  [{tr.transition_kind}]   |   {action_desc[:95]}"
    cv2.putText(card, header, (20, 34), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (240, 245, 249), 2, cv2.LINE_AA)
    sub = f"BEFORE {format_ts(before_ts)} ({before_title[:42]})   --->   AFTER {format_ts(after_ts)} ({after_title[:42]})   |   diff=({tr.global_diff}, peak={tr.local_diff})"
    cv2.putText(card, sub, (20, 66), cv2.FONT_HERSHEY_SIMPLEX, 0.54, (140, 220, 175), 1, cv2.LINE_AA)

    y0 = 96
    card[y0:y0 + thumb_h, 20:20 + thumb_w] = b_small
    card[y0:y0 + thumb_h, 40 + thumb_w:40 + thumb_w * 2] = a_small

    cv2.rectangle(card, (20, y0), (20 + thumb_w, y0 + thumb_h), (0, 190, 255), 2)
    cv2.rectangle(card, (40 + thumb_w, y0), (40 + thumb_w * 2, y0 + thumb_h), (120, 230, 40), 2)

    cv2.rectangle(card, (20, y0), (255, y0 + 34), (0, 140, 210), -1)
    cv2.putText(card, f"SEBELUM  {format_ts(before_ts)}", (30, y0 + 24), cv2.FONT_HERSHEY_SIMPLEX, 0.62, (255, 255, 255), 2, cv2.LINE_AA)

    cv2.rectangle(card, (40 + thumb_w, y0), (40 + thumb_w + 235, y0 + 34), (45, 165, 65), -1)
    cv2.putText(card, f"SESUDAH  {format_ts(after_ts)}", (50 + thumb_w, y0 + 24), cv2.FONT_HERSHEY_SIMPLEX, 0.62, (255, 255, 255), 2, cv2.LINE_AA)

    return card


# (slug, normalized_alnum_patterns, pad_left, pad_top, pad_right, pad_bottom, min_confidence)
TEMPLATE_CROP_TARGETS: list[tuple[str, list[str], int, int, int, int, float]] = [
    ("btn_ok", ["ok"], 64, 22, 64, 22, 0.58),
    ("btn_cancel", ["cancel"], 36, 20, 36, 20, 0.72),
    ("btn_start", ["start"], 42, 22, 42, 22, 0.72),
    ("btn_next", ["next"], 38, 20, 38, 20, 0.72),
    ("btn_enter", ["enter"], 30, 18, 30, 18, 0.72),
    ("btn_get", ["get"], 42, 20, 42, 20, 0.62),
    ("btn_go", ["go"], 48, 16, 48, 12, 0.58),
    ("btn_skip", ["skip"], 28, 18, 28, 18, 0.68),
    ("btn_accept_all", ["acceptall"], 34, 20, 34, 20, 0.72),
    ("btn_accept", ["accept"], 32, 18, 32, 18, 0.72),
    ("btn_once_more", ["oncemore"], 32, 20, 32, 20, 0.72),
    ("btn_go_to_team", ["gototeam"], 38, 20, 38, 20, 0.72),
    ("btn_auto", ["auto"], 26, 24, 26, 24, 0.68),
    ("btn_x2", ["x2"], 26, 22, 26, 22, 0.52),
    ("btn_retry", ["retry"], 34, 20, 34, 20, 0.70),
    ("btn_history", ["history"], 30, 18, 30, 18, 0.70),
    ("btn_shop", ["shop"], 24, 16, 24, 16, 0.72),
    ("btn_swap_shop", ["swapshop"], 26, 18, 26, 18, 0.72),
    ("btn_record", ["record"], 32, 18, 32, 18, 0.72),
    ("btn_defenders", ["defenders"], 26, 18, 26, 18, 0.72),
    ("btn_friend_battle", ["friendbattle"], 34, 20, 34, 20, 0.74),
    ("btn_battle", ["battle"], 42, 20, 42, 20, 0.72),
    ("btn_free", ["free"], 28, 18, 28, 18, 0.72),
    ("tab_rangers", ["rangers"], 28, 16, 28, 16, 0.74),
    ("tab_gear", ["gear"], 32, 16, 32, 16, 0.72),
    ("tab_friends", ["friends"], 28, 16, 28, 16, 0.72),
    ("tab_sidekick", ["sidekick"], 26, 16, 26, 16, 0.72),
    ("nav_home", ["home"], 32, 98, 32, 18, 0.72),
    ("nav_mission", ["mission"], 26, 94, 26, 16, 0.72),
    ("nav_upgrade", ["upgrade"], 26, 94, 26, 16, 0.72),
    ("nav_my_team", ["myteam"], 24, 94, 24, 16, 0.72),
    ("nav_friends", ["friends"], 28, 94, 28, 16, 0.72),
    ("nav_giftbox", ["giftbox"], 26, 94, 26, 16, 0.72),
    ("chk_dont_show_today", ["dontshowtoday"], 96, 16, 20, 16, 0.72),
]


def extract_template_crops(
    frame_bgr: np.ndarray,
    ocr_items: list[dict[str, Any]],
    crops_dir: Path,
    saved_registry: dict[str, float],
    video_tag: str,
    vp: Viewport | None = None,
    screen_type: str = "",
) -> list[dict[str, Any]]:
    crops_dir.mkdir(parents=True, exist_ok=True)
    h, w = frame_bgr.shape[:2]
    extracted: list[dict[str, Any]] = []
    line_centers = [
        it.get("center_2340", [0, 0])
        for it in ocr_items
        if re.sub(r"[^a-z0-9]", "", it["text"].lower()) == "line"
    ]

    for slug, patterns, pad_l, pad_t, pad_r, pad_b, min_conf in TEMPLATE_CROP_TARGETS:
        for it in ocr_items:
            norm = re.sub(r"[^a-z0-9]", "", it["text"].lower())
            if not norm:
                continue
            x1, y1, x2, y2 = it["bbox_2340"]
            cx_it, cy_it = (x1 + x2) // 2, (y1 + y2) // 2

            # Spatial & screen-context guards so headers/logos never impersonate buttons/tabs/nav icons
            if slug == "btn_friend_battle" and y1 < 150:
                continue
            if slug == "btn_shop" and y1 > 160:
                continue
            if slug == "btn_go" and y1 > 920:
                continue
            if slug in ("tab_rangers", "tab_gear", "tab_friends", "tab_sidekick"):
                if y1 < 110 or y1 > 265:
                    continue
                if slug in ("tab_rangers", "tab_gear"):
                    if x1 < 1450:
                        continue
                    if screen_type and not screen_type.startswith("Gacha Menu"):
                        continue
                if slug in ("tab_friends", "tab_sidekick"):
                    if screen_type and "Select Friend Support" not in screen_type:
                        continue
                if slug == "tab_rangers" and any(abs(cx_it - lx) < 85 and 0 < (cy_it - ly) < 60 for lx, ly in line_centers):
                    continue
            if slug in ("nav_giftbox", "nav_my_team", "nav_upgrade", "nav_mission", "nav_friends"):
                if y1 < 900:
                    continue
                if screen_type and screen_type != "Lobby / Home Screen":
                    continue
            if slug == "nav_home":
                if x1 < 1800 or y1 < 150 or y1 > 340:
                    continue
                if screen_type and screen_type != "Overlay: Quick Menu Dropdown":
                    continue
            if slug == "chk_dont_show_today" and y1 < 880:
                continue

            if any(norm == p for p in patterns) and it["confidence"] >= min_conf:
                eff_pad_l, eff_pad_r = pad_l, pad_r
                if slug == "btn_ok" and (x2 - x1) < 96 and 1040 <= cx_it <= 1390:
                    eff_pad_l = eff_pad_r = 88

                prev_conf = saved_registry.get(slug, 0.0)
                cx1 = max(0, x1 - eff_pad_l)
                cy1 = max(0, y1 - pad_t)
                cx2 = min(w, x2 + eff_pad_r)
                cy2 = min(h, y2 + pad_b)
                if (cx2 - cx1) < 32 or (cy2 - cy1) < 20 or (cx2 - cx1) > 640:
                    continue
                patch = frame_bgr[cy1:cy2, cx1:cx2]
                patch_gray = cv2.cvtColor(patch, cv2.COLOR_BGR2GRAY) if patch.ndim == 3 else patch
                p90_luma = float(np.percentile(patch_gray, 90))
                min_p90 = 88.0 if slug.startswith("tab_") else 125.0
                if p90_luma < min_p90:
                    continue
                if slug == "btn_swap_shop" and float(np.percentile(patch_gray, 50)) < 45.0:
                    continue
                if it["confidence"] > prev_conf:
                    out_p = crops_dir / f"{slug}.png"
                    cv2.imwrite(str(out_p), patch, PNG_FAST_PARAMS)
                    saved_registry[slug] = it["confidence"]
                    center_2340 = [(cx1 + cx2) // 2, (cy1 + cy2) // 2]
                    center_1920 = (
                        list(vp.to_1920x1080(center_2340[0], center_2340[1]))
                        if vp is not None
                        else it.get("center_1920", center_2340)
                    )
                    extracted.append({
                        "slug": slug,
                        "text": it["text"],
                        "confidence": it["confidence"],
                        "source_video": video_tag,
                        "bbox_2340": [cx1, cy1, cx2, cy2],
                        "center_2340": center_2340,
                        "center_1920": center_1920,
                        "width": cx2 - cx1,
                        "height": cy2 - cy1,
                        "file": out_p.name,
                    })
    return extracted


def is_idle_animation_duplicate(
    frm_a: np.ndarray | None,
    frm_b: np.ndarray | None,
    screen_a: str,
    screen_b: str,
    ocr_a: list[dict[str, Any]],
    ocr_b: list[dict[str, Any]],
    vp: Viewport,
    spinner_a: bool = False,
    spinner_b: bool = False,
) -> bool:
    """
    Return True ONLY when two consecutive states are the exact same UI screen & banner/scroll/toggle state,
    differing solely due to idle background/character showcase animations (e.g., Gacha character preview attacks,
    Special Stage glowing portal behind Quick Menu, or idle Lobby/Result sparkles).
    Never collapses checkbox ticks, banner selection changes, list/map scrolls, or popup/spinner changes.
    """
    if frm_a is None or frm_b is None or screen_a != screen_b or spinner_a != spinner_b:
        return False

    ca_raw = frm_a[vp.y1:vp.y2, vp.x1:vp.x2]
    cb_raw = frm_b[vp.y1:vp.y2, vp.x1:vp.x2]
    if ca_raw.size == 0 or cb_raw.size == 0:
        return False

    ca = cv2.resize(ca_raw, (WORK_W, WORK_H), interpolation=cv2.INTER_AREA).astype(np.float32)
    cb = cv2.resize(cb_raw, (WORK_W, WORK_H), interpolation=cv2.INTER_AREA).astype(np.float32)
    diff = np.abs(ca - cb).mean(axis=2)

    # Never collapse Event Notice Banner when "Don't show today." checkbox square [x:450..565, y:950..1035] changes
    if screen_a == "Popup: Event Notice Banner":
        chk_a = frm_a[952:1032, 455:560]
        chk_b = frm_b[952:1032, 455:560]
        if chk_a.size > 0 and chk_b.shape == chk_a.shape:
            chk_d = float(np.percentile(np.abs(chk_a.astype(np.float32) - chk_b.astype(np.float32)).mean(axis=2), 95))
            if chk_d >= 16.0:
                return False
        # Also verify same notice banner title/content outside animated sparkles
        return float(diff.mean()) < 2.2 and float(np.percentile(diff, 98)) < 16.0

    # Gacha Menu: isolate static UI chrome (top timer strip, left banner title outside central tall character sprite,
    # bottom price buttons, right banner list) from the central animated character/gear showcase box
    if screen_a.startswith("Gacha Menu"):
        date_d = diff[13:22, 85:185]
        title_left_d = diff[18:38, 58:112]
        btns_d = diff[134:162, 55:210]
        rlist_d = diff[20:163, 220:315]
        return (
            float(date_d.mean()) < 1.8
            and float(title_left_d.mean()) < 2.0
            and float(np.percentile(title_left_d, 98)) < 15.0
            and float(btns_d.mean()) < 1.5
            and float(rlist_d.mean()) < 3.6
            and float(np.percentile(rlist_d, 98)) < 24.0
        )

    # Quick Menu Dropdown: opaque right 2 icon columns [x:1844..2258, y:140..880] must be static & buttons identical
    if screen_a == "Overlay: Quick Menu Dropdown":
        qm_d = diff[23:148, 286:355]
        btns_a = {re.sub(r"\s*\(\d+,\d+\)$", "", b) for b in extract_visible_buttons(ocr_a)}
        btns_b = {re.sub(r"\s*\(\d+,\d+\)$", "", b) for b in extract_visible_buttons(ocr_b)}
        return (
            float(qm_d.mean()) < 2.8
            and float(np.percentile(qm_d, 98)) < 26.0
            and btns_a == btns_b
        )

    # Static maps, lobbies, battle results, and reward popups with minor background glow/bobbing
    collapsible_screens = {
        "Lobby / Home Screen",
        "Special Stage Map",
        "Main Stage Map",
        "Advent Stage Map",
        "Battle Gameplay HUD",
        "Battle Clear / Victory",
        "PVP / Friend Battle Result (WIN)",
        "Guild Raid: Battle Result (RAID COMPLETE)",
        "Guild Raid: Level Up / Chest Reward",
        "Guild Raid: Time Over",
        "Guild Raid / Guild Lobby",
        "Popup: Gift Box",
    }
    if screen_a in collapsible_screens:
        # Ensure button labels did not change (e.g. AUTO/x2 toggle or Gift Box ACCEPT -> empty)
        btns_a = {re.sub(r"\s*\(\d+,\d+\)$", "", b) for b in extract_visible_buttons(ocr_a)}
        btns_b = {re.sub(r"\s*\(\d+,\d+\)$", "", b) for b in extract_visible_buttons(ocr_b)}
        if btns_a and btns_b and btns_a != btns_b and screen_a in ("Battle Gameplay HUD", "Popup: Gift Box"):
            return False
        return float(diff.mean()) < 3.5 and float(np.percentile(diff, 98)) < 34.0

    return False


def _harmonize_cutscene_fallbacks(states: list[dict[str, Any]]) -> None:
    """
    Resolve textless/1-word intro comic panels (e.g., Leonard Frog hologram before speech bubble,
    or Main Stage black-and-white monster panel before speech bubble) using adjacent tutorial context.
    """
    n = len(states)
    for idx, st in enumerate(states):
        sc = st["screen_type"]
        if not (sc.startswith("Modal Popup (") or sc == "Transition / Loading Screen"):
            continue
        if st.get("has_loading_spinner", False):
            st["screen_type"] = "Loading Overlay"
            continue
        ocr_words = [re.sub(r"[^a-z0-9]", "", t.lower()) for t in st.get("ocr_summary", []) if t.strip()]
        if len(ocr_words) > 1:
            continue
        prev_sc = states[idx - 1]["screen_type"] if idx > 0 else ""
        next_sc = states[idx + 1]["screen_type"] if idx + 1 < n else ""
        neighbors = (prev_sc, next_sc)
        if any("Special Stage: Tutorial" in nb for nb in neighbors):
            st["screen_type"] = "Special Stage: Tutorial"
        elif any("Main Stage: Story Intro" in nb for nb in neighbors):
            st["screen_type"] = "Main Stage: Story Intro"
        elif any("Guild: Story Intro" in nb for nb in neighbors):
            st["screen_type"] = "Guild: Story Intro"


def _compute_pair_transition_metrics(
    before_bgr: np.ndarray,
    after_bgr: np.ndarray,
    vp: Viewport,
    battle_mode: bool = False,
    before_ts: float = 0.0,
    after_ts: float = 0.0,
) -> tuple[float, float, tuple[int, int, int, int], str]:
    fa = compute_frame_features(before_bgr, vp, 0, 0, before_ts)
    fb = compute_frame_features(after_bgr, vp, 1, 1, after_ts)
    gd, ld = state_distance(fa, fb, battle_mode=battle_mode)
    bbox_vp = localize_changed_bbox(fa, fb, vp, battle_mode=battle_mode)
    kind = classify_transition_kind(fa, fb, gd, ld, bbox_vp, vp)
    return round(gd, 2), round(ld, 2), bbox_vp, kind


def _worker_process_video(args: tuple[int, str, str, bool]) -> dict[str, Any]:
    video_index, video_path_s, output_base_s, reuse_existing = args
    video_path = Path(video_path_s)
    output_base = Path(output_base_s)
    vid_folder_name = f"{video_index:02d}_{video_path.stem}"
    vid_out = output_base / vid_folder_name
    wf_json = vid_out / "workflow.json"
    if reuse_existing and wf_json.exists():
        return json.loads(wf_json.read_text(encoding="utf-8"))

    ocr_analyzer = PaddleOcrAnalyzer()
    local_crops_dir = vid_out / "_candidate_crops"
    crop_registry: dict[str, float] = {}
    return process_single_video(
        video_index=video_index,
        video_path=video_path,
        output_base=output_base,
        ocr_analyzer=ocr_analyzer,
        crops_dir=local_crops_dir,
        crop_registry=crop_registry,
        sample_stride=6,
    )


def process_single_video(
    video_index: int,
    video_path: Path,
    output_base: Path,
    ocr_analyzer: PaddleOcrAnalyzer,
    crops_dir: Path,
    crop_registry: dict[str, float],
    sample_stride: int = 6,
) -> dict[str, Any]:
    t0 = time.time()
    stem = video_path.stem
    vid_folder_name = f"{video_index:02d}_{stem}"
    vid_out = output_base / vid_folder_name
    if vid_out.exists():
        shutil.rmtree(vid_out)
    keyframes_dir = vid_out / "keyframes"
    ba_dir = vid_out / "before_after"
    keyframes_dir.mkdir(parents=True, exist_ok=True)
    ba_dir.mkdir(parents=True, exist_ok=True)

    vp = detect_active_viewport(video_path)

    cap = cv2.VideoCapture(str(video_path))
    fps = float(cap.get(cv2.CAP_PROP_FPS)) or 60.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration_sec = total_frames / fps

    # Pass 1: Lightweight feature scan (~10 Hz at stride=6, zero PNG encoding overhead!)
    features: list[SampleFeature] = []
    fno = 0
    s_idx = 0
    while True:
        if fno % sample_stride == 0:
            ok, frame = cap.read()
            if not ok or frame is None:
                break
            ts = fno / fps
            feat = compute_frame_features(frame, vp, s_idx, fno, ts)
            features.append(feat)
            s_idx += 1
        else:
            if not cap.grab():
                break
        fno += 1
    cap.release()

    states, transitions = segment_states_and_transitions(features, vp)

    def pick_best_sample(s: int, e: int) -> int:
        inner_s = s + 1 if (e - s) >= 2 else s
        inner_e = e - 1 if (e - s) >= 2 else e
        return max(range(inner_s, inner_e + 1), key=lambda k: features[k].sharpness)

    needed_samples: set[int] = set()
    state_tail_head: dict[int, tuple[int, int]] = {}
    for st in states:
        needed_samples.add(st.keyframe_sample)
        tail_end = st.end_sample - 1 if (st.end_sample - st.start_sample) >= 2 else st.end_sample
        tail_s = pick_best_sample(max(st.start_sample, tail_end - 5), tail_end)
        head_start = st.start_sample + 1 if (st.end_sample - st.start_sample) >= 2 else st.start_sample
        head_s = pick_best_sample(head_start, min(st.end_sample, head_start + 5))
        state_tail_head[st.state_id] = (head_s, tail_s)
        needed_samples.add(head_s)
        needed_samples.add(tail_s)
    for tr in transitions:
        needed_samples.add(tr.before_sample)
        needed_samples.add(tr.after_sample)

    # Pass 2: Single sequential pass reading ONLY the exact selected frame indices
    fno_to_samples: dict[int, list[int]] = {}
    for s in needed_samples:
        fno_to_samples.setdefault(features[s].frame_no, []).append(s)

    full_frames: dict[int, np.ndarray] = {}
    if fno_to_samples:
        max_fno = max(fno_to_samples.keys())
        cap2 = cv2.VideoCapture(str(video_path))
        cur_fno = 0
        while cur_fno <= max_fno:
            if cur_fno in fno_to_samples:
                ok, frm = cap2.read()
                if not ok or frm is None:
                    break
                for s in fno_to_samples[cur_fno]:
                    full_frames[s] = frm
            else:
                if not cap2.grab():
                    break
            cur_fno += 1
        cap2.release()

    # Filter non-game SystemUI notification shades & status-bar overlays
    prelim_states: list[dict[str, Any]] = []
    for st in states:
        kf_feat = features[st.keyframe_sample]
        frm = full_frames.get(st.keyframe_sample)
        if frm is None:
            continue
        ocr_items = ocr_analyzer.analyze_frame(frm, vp, backdrop_ratio=kf_feat.backdrop_ratio, full_res=True)
        if is_system_notification_shade(ocr_items, frame_bgr=frm, vp=vp):
            continue
        spin = has_center_loading_spinner(frm, vp)
        screen_type, buttons = classify_screen(
            ocr_items, st.is_battle, kf_feat.backdrop_ratio, frame_bgr=frm, has_spinner=spin
        )
        head_s, tail_s = state_tail_head[st.state_id]
        prelim_states.append({
            "raw_seg": st,
            "head_sample": head_s,
            "tail_sample": tail_s,
            "frame": frm,
            "backdrop_ratio": kf_feat.backdrop_ratio,
            "has_loading_spinner": spin,
            "screen_type": screen_type,
            "visible_buttons": buttons,
            "ocr": ocr_items,
            "ocr_summary": [it["text"] for it in ocr_items[:16]],
        })

    _harmonize_cutscene_fallbacks(prelim_states)

    # Collapse consecutive idle-animation duplicates while preserving real actions & bridging start/end/tail samples
    dedup_states: list[dict[str, Any]] = []
    for item in prelim_states:
        if dedup_states and is_idle_animation_duplicate(
            dedup_states[-1]["frame"],
            item["frame"],
            dedup_states[-1]["screen_type"],
            item["screen_type"],
            dedup_states[-1]["ocr"],
            item["ocr"],
            vp,
            spinner_a=dedup_states[-1]["has_loading_spinner"],
            spinner_b=item["has_loading_spinner"],
        ):
            prev = dedup_states[-1]
            prev["tail_sample"] = item["tail_sample"]
            prev["end_sample"] = item["raw_seg"].end_sample
            if features[item["raw_seg"].keyframe_sample].sharpness > features[prev["keyframe_sample"]].sharpness:
                prev["keyframe_sample"] = item["raw_seg"].keyframe_sample
                prev["frame"] = item["frame"]
                prev["ocr"] = item["ocr"]
                prev["ocr_summary"] = item["ocr_summary"]
                prev["visible_buttons"] = item["visible_buttons"]
            continue

        seg = item["raw_seg"]
        item["start_sample"] = seg.start_sample
        item["end_sample"] = seg.end_sample
        item["keyframe_sample"] = seg.keyframe_sample
        item["is_battle"] = seg.is_battle
        dedup_states.append(item)

    raw_tr_map: dict[tuple[int, int], UITransition] = {
        (tr.from_state_id, tr.to_state_id): tr for tr in transitions
    }

    state_records: dict[int, dict[str, Any]] = {}
    auto_crops: list[dict[str, Any]] = []
    for new_id, item in enumerate(dedup_states, 1):
        kf_feat = features[item["keyframe_sample"]]
        frm = item["frame"]
        ocr_items = item["ocr"]
        screen_type = item["screen_type"]

        slug = slugify(screen_type)
        ts_slug = format_ts_slug(kf_feat.timestamp_sec)
        kf_name = f"state_{new_id:02d}_{ts_slug}_{slug}.png"
        cv2.imwrite(str(keyframes_dir / kf_name), frm, PNG_FAST_PARAMS)

        new_crops = extract_template_crops(
            frm, ocr_items, crops_dir, crop_registry, vid_folder_name, vp=vp, screen_type=screen_type
        )
        auto_crops.extend(new_crops)

        start_ts = features[item["start_sample"]].timestamp_sec
        end_ts = features[item["end_sample"]].timestamp_sec
        state_records[new_id] = {
            "state_id": new_id,
            "screen_type": screen_type,
            "is_battle": item["is_battle"],
            "has_loading_spinner": item["has_loading_spinner"],
            "ocr_full_res": True,
            "start_sec": round(start_ts, 2),
            "end_sec": round(end_ts, 2),
            "duration_sec": round(max(0.05, end_ts - start_ts), 2),
            "keyframe_sec": round(kf_feat.timestamp_sec, 2),
            "keyframe_time": format_ts(kf_feat.timestamp_sec),
            "keyframe_frame_no": kf_feat.frame_no,
            "sharpness": round(kf_feat.sharpness, 1),
            "keyframe_file": f"keyframes/{kf_name}",
            "visible_buttons": item["visible_buttons"],
            "ocr_summary": item["ocr_summary"],
            "ocr": ocr_items,
        }

    # Build continuous transitions across all surviving adjacent state pairs (bridging skipped interior SystemUI/duplicates!)
    transition_records: list[dict[str, Any]] = []
    for step_id in range(1, len(dedup_states)):
        item_a = dedup_states[step_id - 1]
        item_b = dedup_states[step_id]
        direct_tr = raw_tr_map.get((item_a["raw_seg"].state_id, item_b["raw_seg"].state_id))
        if direct_tr is not None and item_a["end_sample"] == item_a["raw_seg"].end_sample:
            before_s = direct_tr.before_sample
            after_s = direct_tr.after_sample
        else:
            before_s = item_a["tail_sample"]
            after_s = item_b["head_sample"]

        b_feat = features[before_s]
        a_feat = features[after_s]
        b_frm = full_frames.get(before_s, item_a["frame"])
        a_frm = full_frames.get(after_s, item_b["frame"])
        b_mode = bool(item_a["is_battle"] and item_b["is_battle"])
        gd, ld = state_distance(b_feat, a_feat, battle_mode=b_mode)
        bbox_vp = localize_changed_bbox(b_feat, a_feat, vp, battle_mode=b_mode)
        kind = classify_transition_kind(b_feat, a_feat, gd, ld, bbox_vp, vp)

        tr_clean = UITransition(
            step_id=step_id,
            from_state_id=step_id,
            to_state_id=step_id + 1,
            before_sample=before_s,
            after_sample=after_s,
            global_diff=round(gd, 2),
            local_diff=round(ld, 2),
            transition_kind=kind,
            changed_bbox_vp=bbox_vp,
        )
        st_before = state_records[step_id]
        st_after = state_records[step_id + 1]
        action_desc = describe_transition_action(tr_clean, st_before, st_after, vp)

        b_ts_slug = format_ts_slug(b_feat.timestamp_sec)
        a_ts_slug = format_ts_slug(a_feat.timestamp_sec)
        b_name = f"step_{step_id:02d}_{b_ts_slug}_before.png"
        a_name = f"step_{step_id:02d}_{a_ts_slug}_after.png"
        c_name = f"step_{step_id:02d}_compare.jpg"

        cv2.imwrite(str(ba_dir / b_name), b_frm, PNG_FAST_PARAMS)
        cv2.imwrite(str(ba_dir / a_name), a_frm, PNG_FAST_PARAMS)
        comp_card = render_comparison_card(
            b_frm,
            a_frm,
            tr_clean,
            b_feat.timestamp_sec,
            a_feat.timestamp_sec,
            st_before["screen_type"],
            st_after["screen_type"],
            action_desc,
            vp,
        )
        cv2.imwrite(str(ba_dir / c_name), comp_card, [cv2.IMWRITE_JPEG_QUALITY, 90])

        bx1, by1, bx2, by2 = tr_clean.changed_bbox_vp
        abs_bbox = [bx1 + vp.x1, by1 + vp.y1, bx2 + vp.x1, by2 + vp.y1]
        cx, cy = (abs_bbox[0] + abs_bbox[2]) // 2, (abs_bbox[1] + abs_bbox[3]) // 2
        cx19, cy10 = vp.to_1920x1080(cx, cy)

        transition_records.append({
            "step_id": step_id,
            "transition_kind": tr_clean.transition_kind,
            "from_state_id": step_id,
            "to_state_id": step_id + 1,
            "from_screen": st_before["screen_type"],
            "to_screen": st_after["screen_type"],
            "action_description": action_desc,
            "before_sec": round(b_feat.timestamp_sec, 2),
            "before_time": format_ts(b_feat.timestamp_sec),
            "before_frame_no": b_feat.frame_no,
            "after_sec": round(a_feat.timestamp_sec, 2),
            "after_time": format_ts(a_feat.timestamp_sec),
            "after_frame_no": a_feat.frame_no,
            "global_diff": tr_clean.global_diff,
            "local_diff": tr_clean.local_diff,
            "changed_bbox_2340": abs_bbox,
            "changed_center_2340": [cx, cy],
            "changed_center_1920": [cx19, cy10],
            "before_file": f"before_after/{b_name}",
            "after_file": f"before_after/{a_name}",
            "compare_file": f"before_after/{c_name}",
        })

    elapsed = round(time.time() - t0, 2)
    summary = {
        "video_index": video_index,
        "video_file": video_path.name,
        "folder": vid_folder_name,
        "resolution": [vp.frame_w, vp.frame_h],
        "active_viewport": [vp.x1, vp.y1, vp.x2, vp.y2],
        "fps": round(fps, 2),
        "total_frames": total_frames,
        "duration_sec": round(duration_sec, 2),
        "duration_formatted": format_ts(duration_sec),
        "sampled_frames": len(features),
        "distinct_states_count": len(state_records),
        "transitions_count": len(transition_records),
        "processing_sec": elapsed,
        "states": [state_records[k] for k in sorted(state_records.keys())],
        "transitions": transition_records,
        "auto_cropped_templates": auto_crops,
    }

    (vid_out / "workflow.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return summary


def _compute_backdrop_ratio(frame_bgr: np.ndarray, vp: Viewport) -> float:
    crop = frame_bgr[vp.y1:vp.y2, vp.x1:vp.x2]
    if crop.size == 0:
        crop = frame_bgr
    small = cv2.resize(crop, (WORK_W, WORK_H), interpolation=cv2.INTER_AREA)
    th = WORK_H // GRID_ROWS
    tw = WORK_W // GRID_COLS
    luma_tiles = small.astype(np.float32).reshape(GRID_ROWS, th, GRID_COLS, tw, 3).mean(axis=(1, 3, 4))
    center_mean = float(luma_tiles[1:5, 2:10].mean()) + 1.0
    border_mask = np.ones((GRID_ROWS, GRID_COLS), dtype=bool)
    border_mask[1:5, 2:10] = False
    border_mean = float(luma_tiles[border_mask].mean()) + 1.0
    return border_mean / center_mean


def refine_existing_extraction(
    root_dir: Path,
    run_full_res_ocr: bool = True,
    resume_ocr: bool = False,
) -> dict[str, Any]:
    """
    Lossless post-extraction sanitizer, full-res PaddleOCR enricher, & idle-animation deduplicator:
    1. Purges non-game Android SystemUI Notification Shade & status-bar swipe overlays.
    2. Runs full-resolution (1440px, 38-box) PaddleOCR across ALL surviving states (when run_full_res_ocr=True)
       so zero frames remain on stale 640px/13-box OCR (with optional resume_ocr skipping already-enriched states).
    3. Collapses pure idle-animation duplicates (e.g., Gacha preview character attacks, portal glow)
       while preserving every checkbox tick, banner selection, scroll, button toggle, and popup.
    4. Bridges all surviving state transitions continuously (even across skipped interior states) via
       collision-free temporary file staging, regenerates `compare.jpg` cards, and extracts clean
       `cropped_templates/` + `templates_index.json`.
    """
    extracted_base = root_dir / "extracted"
    crops_dir = root_dir / "cropped_templates"
    crops_dir.mkdir(parents=True, exist_ok=True)
    for old_crop in crops_dir.glob("*.png"):
        old_crop.unlink()

    ocr_analyzer = PaddleOcrAnalyzer() if run_full_res_ocr else None
    crop_registry: dict[str, float] = {}
    best_crop_records: dict[str, dict[str, Any]] = {}

    vid_dirs = sorted(d for d in extracted_base.iterdir() if d.is_dir() and (d / "workflow.json").exists())
    all_summaries: list[dict[str, Any]] = []

    for vid_out in vid_dirs:
        wf_path = vid_out / "workflow.json"
        vid = json.loads(wf_path.read_text(encoding="utf-8"))
        ax1, ay1, ax2, ay2 = vid["active_viewport"]
        rw, rh = vid["resolution"]
        vp = Viewport(ax1, ay1, ax2, ay2, rw, rh)
        keyframes_dir = vid_out / "keyframes"
        ba_dir = vid_out / "before_after"
        for d_clean in (keyframes_dir, ba_dir):
            if d_clean.exists():
                for stale_tmp in d_clean.glob("__tmp_*"):
                    if stale_tmp.is_file():
                        stale_tmp.unlink()

        # Index existing transition metadata & pre-load existing before/after paths by old state IDs
        direct_tr_by_pair: dict[tuple[int, int], dict[str, Any]] = {}
        outgoing_tr_by_from: dict[int, dict[str, Any]] = {}
        incoming_tr_by_to: dict[int, dict[str, Any]] = {}
        for tr_rec in vid.get("transitions", []):
            ofrom, oto = int(tr_rec["from_state_id"]), int(tr_rec["to_state_id"])
            direct_tr_by_pair[(ofrom, oto)] = tr_rec
            outgoing_tr_by_from.setdefault(ofrom, tr_rec)
            incoming_tr_by_to[oto] = tr_rec

        # Step 1: Load keyframes, run full-res OCR + SystemUI/status-bar filter, and classify all states
        prelim_states: list[dict[str, Any]] = []
        removed_system_count = 0
        ocr_enriched_count = 0

        for st in vid["states"]:
            old_id = int(st["state_id"])
            kf_p = vid_out / st["keyframe_file"]
            frm = cv2.imread(str(kf_p), cv2.IMREAD_COLOR) if kf_p.exists() else None
            ocr_items = st.get("ocr", [])

            if is_system_notification_shade(ocr_items, frame_bgr=frm, vp=vp):
                removed_system_count += 1
                continue

            b_ratio = _compute_backdrop_ratio(frm, vp) if frm is not None else 0.85
            if "ocr_full_res" in st:
                already_full_res = bool(st["ocr_full_res"])
            else:
                already_full_res = bool("has_loading_spinner" in st and ocr_items)
            is_full_res = already_full_res
            if run_full_res_ocr and ocr_analyzer is not None and frm is not None:
                if resume_ocr and already_full_res:
                    is_full_res = True
                else:
                    hi_ocr = ocr_analyzer.analyze_frame(frm, vp, backdrop_ratio=b_ratio, full_res=True)
                    ocr_enriched_count += 1
                    is_full_res = True
                    if is_system_notification_shade(hi_ocr, frame_bgr=frm, vp=vp):
                        removed_system_count += 1
                        continue
                    if hi_ocr or not ocr_items:
                        ocr_items = hi_ocr

            spin = has_center_loading_spinner(frm, vp) if frm is not None else bool(st.get("has_loading_spinner", False))
            screen_type, buttons = classify_screen(
                ocr_items,
                bool(st.get("is_battle", False)),
                b_ratio,
                frame_bgr=frm,
                has_spinner=spin,
            )
            prelim_states.append({
                "orig": st,
                "first_old_id": old_id,
                "last_old_id": old_id,
                "keyframe_old_path": kf_p,
                "frame": frm,
                "backdrop_ratio": b_ratio,
                "has_loading_spinner": spin,
                "ocr_full_res": is_full_res,
                "screen_type": screen_type,
                "visible_buttons": buttons,
                "ocr": ocr_items,
                "ocr_summary": [it["text"] for it in ocr_items[:16]],
            })

        _harmonize_cutscene_fallbacks(prelim_states)

        # Step 2: Collapse pure idle-animation duplicates while preserving start/end span & sharpest keyframe
        dedup_states: list[dict[str, Any]] = []
        collapsed_idle_count = 0
        for item in prelim_states:
            if dedup_states and is_idle_animation_duplicate(
                dedup_states[-1]["frame"],
                item["frame"],
                dedup_states[-1]["screen_type"],
                item["screen_type"],
                dedup_states[-1]["ocr"],
                item["ocr"],
                vp,
                spinner_a=dedup_states[-1]["has_loading_spinner"],
                spinner_b=item["has_loading_spinner"],
            ):
                prev = dedup_states[-1]
                collapsed_idle_count += 1
                prev["last_old_id"] = item["last_old_id"]
                prev["end_sec"] = max(float(prev["end_sec"]), float(item["orig"]["end_sec"]))
                # Prefer non-spinner clean frame, then sharper keyframe
                if float(item["orig"].get("sharpness", 0.0)) > float(prev["sharpness"]):
                    prev["sharpness"] = float(item["orig"]["sharpness"])
                    prev["keyframe_sec"] = float(item["orig"]["keyframe_sec"])
                    prev["keyframe_time"] = item["orig"]["keyframe_time"]
                    prev["keyframe_frame_no"] = item["orig"]["keyframe_frame_no"]
                    prev["keyframe_old_path"] = item["keyframe_old_path"]
                    prev["frame"] = item["frame"]
                    prev["ocr"] = item["ocr"]
                    prev["ocr_summary"] = item["ocr_summary"]
                    prev["visible_buttons"] = item["visible_buttons"]
                continue

            orig = item["orig"]
            item["start_sec"] = float(orig["start_sec"])
            item["end_sec"] = float(orig["end_sec"])
            item["sharpness"] = float(orig.get("sharpness", 0.0))
            item["keyframe_sec"] = float(orig["keyframe_sec"])
            item["keyframe_time"] = orig["keyframe_time"]
            item["keyframe_frame_no"] = orig.get("keyframe_frame_no", 0)
            item["is_battle"] = bool(orig.get("is_battle", False))
            dedup_states.append(item)

        # Step 3: Stage surviving keyframe PNGs safely via __tmp_ names, purge deleted keyframes, & rename to final
        staged_kf: list[tuple[Path, Path]] = []
        final_states: list[dict[str, Any]] = []
        video_crops: list[dict[str, Any]] = []

        for final_id, item in enumerate(dedup_states, 1):
            slug = slugify(item["screen_type"])
            ts_slug = format_ts_slug(item["keyframe_sec"])
            new_kf_rel = f"keyframes/state_{final_id:02d}_{ts_slug}_{slug}.png"
            new_kf_p = vid_out / new_kf_rel
            tmp_kf_p = keyframes_dir / f"__tmp_state_{final_id:03d}.png"
            src_p = item["keyframe_old_path"]
            if src_p.exists():
                shutil.copy2(src_p, tmp_kf_p)
            elif item["frame"] is not None:
                cv2.imwrite(str(tmp_kf_p), item["frame"], PNG_FAST_PARAMS)
            staged_kf.append((tmp_kf_p, new_kf_p))

            if item["frame"] is not None:
                c_list = extract_template_crops(
                    item["frame"],
                    item["ocr"],
                    crops_dir,
                    crop_registry,
                    vid["folder"],
                    vp=vp,
                    screen_type=item["screen_type"],
                )
                for c in c_list:
                    best_crop_records[c["slug"]] = c
                video_crops.extend(c_list)

            final_states.append({
                "state_id": final_id,
                "screen_type": item["screen_type"],
                "is_battle": item["is_battle"],
                "has_loading_spinner": item["has_loading_spinner"],
                "ocr_full_res": item["ocr_full_res"],
                "start_sec": round(item["start_sec"], 2),
                "end_sec": round(item["end_sec"], 2),
                "duration_sec": round(max(0.05, item["end_sec"] - item["start_sec"]), 2),
                "keyframe_sec": round(item["keyframe_sec"], 2),
                "keyframe_time": item["keyframe_time"],
                "keyframe_frame_no": item["keyframe_frame_no"],
                "sharpness": round(item["sharpness"], 1),
                "keyframe_file": new_kf_rel,
                "visible_buttons": item["visible_buttons"],
                "ocr_summary": item["ocr_summary"],
                "ocr": item["ocr"],
            })

        # Step 4: Build continuous bridged transitions for every adjacent pair (1..N-1) via __tmp_ staging
        staged_ba: list[tuple[Path, Path]] = []
        final_transitions: list[dict[str, Any]] = []

        for step_id in range(1, len(dedup_states)):
            item_a = dedup_states[step_id - 1]
            item_b = dedup_states[step_id]
            st_before = final_states[step_id - 1]
            st_after = final_states[step_id]

            direct = (
                direct_tr_by_pair.get((item_a["last_old_id"], item_b["first_old_id"]))
                if item_a["first_old_id"] == item_a["last_old_id"] and item_b["first_old_id"] == item_b["last_old_id"]
                else None
            )
            out_tr = direct or outgoing_tr_by_from.get(item_a["last_old_id"])
            in_tr = direct or incoming_tr_by_to.get(item_b["first_old_id"])

            if out_tr is not None and (vid_out / out_tr["before_file"]).exists():
                b_src_p = vid_out / out_tr["before_file"]
                b_sec = float(out_tr["before_sec"])
                b_fno = int(out_tr.get("before_frame_no", st_before["keyframe_frame_no"]))
                b_frm = cv2.imread(str(b_src_p), cv2.IMREAD_COLOR)
            else:
                b_src_p = item_a["keyframe_old_path"]
                b_sec = float(st_before["keyframe_sec"])
                b_fno = int(st_before["keyframe_frame_no"])
                b_frm = item_a["frame"]

            if in_tr is not None and (vid_out / in_tr["after_file"]).exists():
                a_src_p = vid_out / in_tr["after_file"]
                a_sec = float(in_tr["after_sec"])
                a_fno = int(in_tr.get("after_frame_no", st_after["keyframe_frame_no"]))
                a_frm = cv2.imread(str(a_src_p), cv2.IMREAD_COLOR)
            else:
                a_src_p = item_b["keyframe_old_path"]
                a_sec = float(st_after["keyframe_sec"])
                a_fno = int(st_after["keyframe_frame_no"])
                a_frm = item_b["frame"]

            b_mode = bool(st_before["is_battle"] and st_after["is_battle"])
            if direct is not None:
                gd = float(direct["global_diff"])
                ld = float(direct["local_diff"])
                abs_bbox = list(direct["changed_bbox_2340"])
                bbox_vp = (
                    max(0, abs_bbox[0] - vp.x1),
                    max(0, abs_bbox[1] - vp.y1),
                    min(vp.width, abs_bbox[2] - vp.x1),
                    min(vp.height, abs_bbox[3] - vp.y1),
                )
                kind = direct["transition_kind"]
            elif b_frm is not None and a_frm is not None:
                gd, ld, bbox_vp, kind = _compute_pair_transition_metrics(
                    b_frm, a_frm, vp, battle_mode=b_mode, before_ts=b_sec, after_ts=a_sec
                )
                abs_bbox = [bbox_vp[0] + vp.x1, bbox_vp[1] + vp.y1, bbox_vp[2] + vp.x1, bbox_vp[3] + vp.y1]
            else:
                gd, ld, bbox_vp, kind = 0.0, 0.0, (0, 0, vp.width, vp.height), "UI_MOVEMENT"
                abs_bbox = [vp.x1, vp.y1, vp.x2, vp.y2]

            tr_obj = UITransition(
                step_id=step_id,
                from_state_id=step_id,
                to_state_id=step_id + 1,
                before_sample=0,
                after_sample=0,
                global_diff=gd,
                local_diff=ld,
                transition_kind=kind,
                changed_bbox_vp=bbox_vp,
            )
            action_desc = describe_transition_action(tr_obj, st_before, st_after, vp)

            b_ts_slug = format_ts_slug(b_sec)
            a_ts_slug = format_ts_slug(a_sec)
            b_rel = f"before_after/step_{step_id:02d}_{b_ts_slug}_before.png"
            a_rel = f"before_after/step_{step_id:02d}_{a_ts_slug}_after.png"
            c_rel = f"before_after/step_{step_id:02d}_compare.jpg"

            tmp_b = ba_dir / f"__tmp_step_{step_id:03d}_before.png"
            tmp_a = ba_dir / f"__tmp_step_{step_id:03d}_after.png"
            tmp_c = ba_dir / f"__tmp_step_{step_id:03d}_compare.jpg"

            if b_src_p.exists():
                shutil.copy2(b_src_p, tmp_b)
            elif b_frm is not None:
                cv2.imwrite(str(tmp_b), b_frm, PNG_FAST_PARAMS)

            if a_src_p.exists():
                shutil.copy2(a_src_p, tmp_a)
            elif a_frm is not None:
                cv2.imwrite(str(tmp_a), a_frm, PNG_FAST_PARAMS)

            if b_frm is not None and a_frm is not None:
                card = render_comparison_card(
                    b_frm,
                    a_frm,
                    tr_obj,
                    b_sec,
                    a_sec,
                    st_before["screen_type"],
                    st_after["screen_type"],
                    action_desc,
                    vp,
                )
                cv2.imwrite(str(tmp_c), card, [cv2.IMWRITE_JPEG_QUALITY, 90])

            staged_ba.extend([
                (tmp_b, vid_out / b_rel),
                (tmp_a, vid_out / a_rel),
                (tmp_c, vid_out / c_rel),
            ])

            cx, cy = (abs_bbox[0] + abs_bbox[2]) // 2, (abs_bbox[1] + abs_bbox[3]) // 2
            cx19, cy10 = vp.to_1920x1080(cx, cy)
            final_transitions.append({
                "step_id": step_id,
                "transition_kind": kind,
                "from_state_id": step_id,
                "to_state_id": step_id + 1,
                "from_screen": st_before["screen_type"],
                "to_screen": st_after["screen_type"],
                "action_description": action_desc,
                "before_sec": round(b_sec, 2),
                "before_time": format_ts(b_sec),
                "before_frame_no": b_fno,
                "after_sec": round(a_sec, 2),
                "after_time": format_ts(a_sec),
                "after_frame_no": a_fno,
                "global_diff": gd,
                "local_diff": ld,
                "changed_bbox_2340": abs_bbox,
                "changed_center_2340": [cx, cy],
                "changed_center_1920": [cx19, cy10],
                "before_file": b_rel,
                "after_file": a_rel,
                "compare_file": c_rel,
            })

        # Unlink all non-staged files in keyframes/ and before_after/ so zero orphans remain, then finalize __tmp_ names
        if keyframes_dir.exists():
            for p in keyframes_dir.iterdir():
                if p.is_file() and not p.name.startswith("__tmp_"):
                    p.unlink()
        for tmp_p, dst_p in staged_kf:
            if tmp_p.exists():
                tmp_p.rename(dst_p)

        if ba_dir.exists():
            for p in ba_dir.iterdir():
                if p.is_file() and not p.name.startswith("__tmp_"):
                    p.unlink()
        for tmp_p, dst_p in staged_ba:
            if tmp_p.exists():
                tmp_p.rename(dst_p)

        vid["distinct_states_count"] = len(final_states)
        vid["transitions_count"] = len(final_transitions)
        vid["states"] = final_states
        vid["transitions"] = final_transitions
        vid["auto_cropped_templates"] = video_crops
        wf_path.write_text(json.dumps(vid, indent=2, ensure_ascii=False), encoding="utf-8")
        all_summaries.append(vid)
        print(
            f"[Refined {vid['video_index']}/{len(vid_dirs)}] {vid['video_file']} -> "
            f"{len(final_states)} clean states (removed {removed_system_count} SystemUI, "
            f"collapsed {collapsed_idle_count} idle-anim duplicates), "
            f"{len(final_transitions)} transitions, {ocr_enriched_count} full-res OCR frames",
            flush=True,
        )

    sorted_crops = [best_crop_records[k] for k in sorted(best_crop_records.keys())]
    (crops_dir / "templates_index.json").write_text(
        json.dumps(
            {
                "total_templates": len(sorted_crops),
                "templates": sorted_crops,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    manifest = {
        "project": "LINE Rangers Video Template & Workflow Suite (FinalsLR)",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "ocr_engine": "PaddleOCR PP-OCR ONNX (rapidocr_onnxruntime, 1440px full-dataset game UI)",
        "resource_reference": "https://ranger-kiwi.com/res (rangers.lerico.net/res/)",
        "video_count": len(all_summaries),
        "total_distinct_states": sum(v["distinct_states_count"] for v in all_summaries),
        "total_before_after_transitions": sum(v["transitions_count"] for v in all_summaries),
        "total_cropped_templates": len(sorted_crops),
        "videos": all_summaries,
    }
    (root_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Refinement complete: {manifest['total_distinct_states']} states, {manifest['total_before_after_transitions']} transitions, {len(sorted_crops)} cropped templates.")
    return manifest


def run_all_videos(root_dir: Path, max_workers: int = 3, reuse_existing: bool = True) -> dict[str, Any]:
    videos = sorted(root_dir.glob("*.mp4"))
    extracted_base = root_dir / "extracted"
    crops_dir = root_dir / "cropped_templates"
    extracted_base.mkdir(parents=True, exist_ok=True)
    crops_dir.mkdir(parents=True, exist_ok=True)

    tasks = [
        (idx, str(vpath), str(extracted_base), reuse_existing)
        for idx, vpath in enumerate(videos, 1)
    ]

    results_by_idx: dict[int, dict[str, Any]] = {}
    with ProcessPoolExecutor(max_workers=max_workers) as pool:
        fut_map = {pool.submit(_worker_process_video, t): t for t in tasks}
        for fut in as_completed(fut_map):
            idx, vpath_s, _, _ = fut_map[fut]
            res = fut.result()
            results_by_idx[idx] = res
            print(
                f"[{idx}/{len(videos)}] {Path(vpath_s).name} -> "
                f"{res['distinct_states_count']} states, {res['transitions_count']} transitions ({res['processing_sec']}s)",
                flush=True,
            )

    all_summaries = [results_by_idx[i] for i in sorted(results_by_idx.keys())]

    # Deterministically aggregate highest-confidence candidate crops across workers without race conditions
    best_crop_records: dict[str, dict[str, Any]] = {}
    for vid in all_summaries:
        cand_dir = extracted_base / vid["folder"] / "_candidate_crops"
        for c in vid.get("auto_cropped_templates", []):
            slug = c["slug"]
            prev = best_crop_records.get(slug)
            if prev is None or float(c["confidence"]) > float(prev["confidence"]):
                src_p = cand_dir / c["file"]
                if src_p.exists():
                    shutil.copy2(src_p, crops_dir / c["file"])
                    best_crop_records[slug] = c
        if cand_dir.exists():
            shutil.rmtree(cand_dir, ignore_errors=True)

    sorted_crops = [best_crop_records[k] for k in sorted(best_crop_records.keys())]
    if sorted_crops or not (crops_dir / "templates_index.json").exists():
        (crops_dir / "templates_index.json").write_text(
            json.dumps(
                {
                    "total_templates": len(sorted_crops),
                    "templates": sorted_crops,
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    manifest = {
        "project": "LINE Rangers Video Template & Workflow Suite (FinalsLR)",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "ocr_engine": "PaddleOCR PP-OCR ONNX (rapidocr_onnxruntime, 1440px full-dataset game UI)",
        "resource_reference": "https://ranger-kiwi.com/res (rangers.lerico.net/res/)",
        "video_count": len(all_summaries),
        "total_distinct_states": sum(v["distinct_states_count"] for v in all_summaries),
        "total_before_after_transitions": sum(v["transitions_count"] for v in all_summaries),
        "total_cropped_templates": len(sorted_crops),
        "videos": all_summaries,
    }
    (root_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return manifest


if __name__ == "__main__":
    import sys
    target_root = Path(r"C:\Bots\Template Line Rangers")
    if "--reclassify-only" in sys.argv:
        refine_existing_extraction(target_root, run_full_res_ocr=False)
    elif "--refine" in sys.argv:
        refine_existing_extraction(
            target_root,
            run_full_res_ocr=True,
            resume_ocr=("--resume" in sys.argv),
        )
    else:
        run_all_videos(target_root)
