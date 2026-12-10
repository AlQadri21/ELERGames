"""
Cocos2d-x Sprite Atlas Harvester & Unpacker for LINE Rangers Automation
Sources:
  - Primary mirror: https://ranger-kiwi.com/gameres/res/ (see https://ranger-kiwi.com/res & game-res.js)
  - Upstream fallback: https://rangers.lerico.net/res/
  - Official UI Font: https://ranger-kiwi.com/fonts/linebold.ttf?v=2
"""

from __future__ import annotations

import io
import json
import os
import plistlib
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from PIL import Image

KIWI_FONT_URL = "https://ranger-kiwi.com/fonts/linebold.ttf?v=2"
KIWI_MIRROR_BASE = "https://ranger-kiwi.com/gameres/res/"
LERICO_BASE = "https://rangers.lerico.net/res/"
KIWI_LIST_URL = "https://ranger-kiwi.com/gameres/res/_list.js"

# Curated core UI atlases covering Login, Popups, Lobby, Gift Box, Missions,
# Main Stage, Special Stage, Advent Stage, Friend Battle/PVP, Gacha, and Battle HUD.
CURATED_UI_ATLASES: list[str] = [
    "hd/common/common_ui",
    "hd/common/ml_common_en.16",
    "hd/common/quick_menu",
    "hd/common/popup/common_popup_ui",
    "hd/common/popup/ml_common_popup_en.16",
    "common_popup_ui/common_popup_ui",
    "hd/common/balance/fx25-ruby",
    "hd/common/balance/fx26-coin",
    "hd/home/home_ui",
    "hd/home/main_home_ui",
    "hd/home/ml_home_en",
    "home_anim_icon/event",
    "hd/battle/battle_icon",
    "hd/battle/battle_clear",
    "hd/battle/battle_clearbonus",
    "hd/battle/battle_fail",
    "hd/battle/battle_result_ml",
    "hd/area/area",
    "hd/area/entry",
    "hd/area/ml_area_en.16",
    "hd/special/special_stage_entry_ui",
    "hd/special/ml_special_stage_entry_en.16",
    "hd/special_area/special_stage_area_ui",
    "advent_entry/advent_entry",
    "advent_select/advent",
    "advent_select/ml_advent_en",
    "hd/friend/friend_ui",
    "hd/friend/ml_friend_locale_en",
    "pvp_main/ml_pvp_entry_en",
    "pvp_popup/pvp_popup",
    "pvp_popup/ml_pvp_popup_en",
    "hd/gacha/gacha_ui",
    "hd/gacha/gacha_play_ui",
    "hd/gacha/gacha_play_ui2",
    "event_attendance/event_attendance",
    "event_mission_ver2/event_mission_ver2",
    "event_mission_ver2/ml_event_mission_ver2_en",
    "rewardbox/rewardbox",
    "rewardbox/ml_rewardbox_en",
    "guild_atnd/guild_atnd",
    "guild_mission/guild_mission",
]

STANDALONE_PNGS: list[str] = [
    "hd/battle/auto_battle_icon.png",
    "gachapanel/com_btn_bl01.png",
    "gachapanel/com_btn_purple.png",
]

_INT_RE = re.compile(r"-?\d+")


def parse_cocos_ints(raw: str) -> list[int]:
    """Extract all signed integers from Cocos2d-x string fields like '{{388, 258}, {42, 44}}'."""
    return [int(x) for x in _INT_RE.findall(raw)]


def unpack_plist_atlas(plist_bytes: bytes, sheet_image: Image.Image) -> dict[str, Image.Image]:
    """
    Unpack a Cocos2d-x TexturePacker .plist (format 0/1/2/3) + RGBA sprite sheet
    into individual full-frame RGBA PIL Images, handling rotated & trimmed frames.
    """
    if not plist_bytes:
        raise ValueError("Empty plist_bytes")
    pl = plistlib.loads(plist_bytes)
    frames: dict[str, Any] = pl.get("frames") or {}
    metadata: dict[str, Any] = pl.get("metadata") or {}
    fmt = int(metadata.get("format", 2))
    rgba_sheet = sheet_image.convert("RGBA")
    sheet_w, sheet_h = rgba_sheet.size

    unpacked: dict[str, Image.Image] = {}
    for frame_name, info in frames.items():
        if not isinstance(info, dict):
            continue

        if fmt == 3 or "textureRect" in info:
            rect_vals = parse_cocos_ints(str(info.get("textureRect", "{{0,0},{0,0}}")))
            if len(rect_vals) < 4:
                continue
            tx, ty, tw, th = rect_vals[:4]
            rotated = bool(info.get("textureRotated", False))
            src_vals = parse_cocos_ints(str(info.get("spriteSourceSize", f"{{{tw},{th}}}")))
            src_w, src_h = (src_vals[0], src_vals[1]) if len(src_vals) >= 2 else (tw, th)
            off_vals = parse_cocos_ints(str(info.get("spriteOffset", "{0,0}")))
            off_x, off_y = (off_vals[0], off_vals[1]) if len(off_vals) >= 2 else (0, 0)
        else:
            rect_vals = parse_cocos_ints(str(info.get("frame", "{{0,0},{0,0}}")))
            if len(rect_vals) < 4:
                continue
            tx, ty, tw, th = rect_vals[:4]
            rotated = bool(info.get("rotated", False))
            src_vals = parse_cocos_ints(str(info.get("sourceSize", f"{{{tw},{th}}}")))
            src_w, src_h = (src_vals[0], src_vals[1]) if len(src_vals) >= 2 else (tw, th)
            off_vals = parse_cocos_ints(str(info.get("offset", "{0,0}")))
            off_x, off_y = (off_vals[0], off_vals[1]) if len(off_vals) >= 2 else (0, 0)

        if tw <= 0 or th <= 0 or src_w <= 0 or src_h <= 0:
            continue

        # In Cocos2d-x TexturePacker format 2 & 3, rotated=True means the sprite
        # was rotated 90 degrees clockwise on the sheet, so its bounding box on
        # the sheet has width=th and height=tw; rotating 90 deg CCW restores it.
        crop_w, crop_h = (th, tw) if rotated else (tw, th)
        x2 = min(sheet_w, tx + crop_w)
        y2 = min(sheet_h, ty + crop_h)
        if tx < 0 or ty < 0 or x2 <= tx or y2 <= ty:
            continue

        patch = rgba_sheet.crop((tx, ty, x2, y2))
        if rotated:
            patch = patch.transpose(Image.Transpose.ROTATE_90)

        # Reconstruct trimmed canvas if spriteSourceSize differs from patch size
        if (src_w, src_h) != patch.size or (off_x, off_y) != (0, 0):
            canvas = Image.new("RGBA", (max(src_w, patch.width), max(src_h, patch.height)), (0, 0, 0, 0))
            paste_x = int(round((src_w - patch.width) / 2.0 + off_x))
            paste_y = int(round((src_h - patch.height) / 2.0 - off_y))
            paste_x = max(0, min(canvas.width - patch.width, paste_x))
            paste_y = max(0, min(canvas.height - patch.height, paste_y))
            canvas.paste(patch, (paste_x, paste_y))
            patch = canvas

        clean_key = Path(frame_name).name
        if not clean_key.lower().endswith(".png"):
            clean_key += ".png"
        unpacked[clean_key] = patch

    return unpacked


def fetch_url_bytes(url: str, timeout: float = 20.0) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (FinalsLR-ResourceHarvester/1.0)"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def load_kiwi_mirror_set() -> set[str]:
    try:
        js = fetch_url_bytes(KIWI_LIST_URL, timeout=15.0).decode("utf-8", errors="replace")
        m = re.search(r"Set\((\[.*\])\)", js, re.S)
        if m:
            return set(json.loads(m.group(1)))
    except Exception:
        pass
    return set()


def fetch_res_file(rel_path: str, mirror_set: set[str]) -> tuple[bytes, str]:
    """
    Follows ranger-kiwi.com/game-res.js policy:
    1. Try ranger-kiwi.com/gameres/res/<path> if listed in _list.js (zero worker quota).
    2. Fallback directly to rangers.lerico.net/res/<path>.
    """
    candidates: list[str] = []
    if rel_path in mirror_set and not rel_path.startswith("hd/"):
        candidates.append(KIWI_MIRROR_BASE + rel_path)
    candidates.append(LERICO_BASE + rel_path)

    last_err: Exception | None = None
    for url in candidates:
        try:
            return fetch_url_bytes(url), url
        except Exception as err:
            last_err = err
    raise RuntimeError(f"Failed to download {rel_path}: {last_err}")


def harvest_all(output_root: Path) -> dict[str, Any]:
    fonts_dir = output_root / "fonts"
    raw_dir = output_root / "raw_atlases"
    unpacked_dir = output_root / "unpacked_sprites"
    for d in (fonts_dir, raw_dir, unpacked_dir):
        d.mkdir(parents=True, exist_ok=True)

    catalog: dict[str, Any] = {
        "source_portal": "https://ranger-kiwi.com/res",
        "upstream_cdn": LERICO_BASE,
        "font": None,
        "atlases": [],
        "standalone_sprites": [],
        "total_unpacked_sprites": 0,
    }

    # 1. Official LINE Rangers UI font (linebold.ttf)
    try:
        font_path = fonts_dir / "linebold.ttf"
        if not font_path.exists():
            font_bytes = fetch_url_bytes(KIWI_FONT_URL)
            font_path.write_bytes(font_bytes)
        catalog["font"] = {
            "name": "linebold.ttf",
            "url": KIWI_FONT_URL,
            "path": str(font_path.relative_to(output_root)).replace("\\", "/"),
            "size_bytes": font_path.stat().st_size,
        }
    except Exception as e:
        catalog["font_error"] = str(e)

    mirror_set = load_kiwi_mirror_set()

    # 2. Curated Cocos2d-x UI Atlases (.plist + .png)
    for atlas_rel in CURATED_UI_ATLASES:
        plist_rel = f"{atlas_rel}.plist"
        png_rel = f"{atlas_rel}.png"
        atlas_slug = atlas_rel.replace("/", "__").replace(".", "_")
        local_plist = raw_dir / f"{atlas_slug}.plist"
        local_png = raw_dir / f"{atlas_slug}.png"
        try:
            if local_plist.exists() and local_png.exists():
                plist_bytes = local_plist.read_bytes()
                png_bytes = local_png.read_bytes()
                src_url = "cached"
            else:
                plist_bytes, src_url = fetch_res_file(plist_rel, mirror_set)
                png_bytes, _ = fetch_res_file(png_rel, mirror_set)
                local_plist.write_bytes(plist_bytes)
                local_png.write_bytes(png_bytes)

            sheet_img = Image.open(io.BytesIO(png_bytes))
            sprites = unpack_plist_atlas(plist_bytes, sheet_img)
            target_sub = unpacked_dir / atlas_slug
            target_sub.mkdir(parents=True, exist_ok=True)

            sprite_records = []
            for sname, simg in sorted(sprites.items()):
                out_p = target_sub / sname
                if not out_p.exists():
                    simg.save(out_p, format="PNG")
                alpha_extrema = simg.getchannel("A").getextrema()
                has_transparency = alpha_extrema[0] < 250
                sprite_records.append({
                    "name": sname,
                    "width": simg.width,
                    "height": simg.height,
                    "has_alpha_mask": has_transparency,
                    "rel_path": str(out_p.relative_to(output_root)).replace("\\", "/"),
                })

            catalog["atlases"].append({
                "atlas": atlas_rel,
                "slug": atlas_slug,
                "source_url": src_url,
                "sheet_size": [sheet_img.width, sheet_img.height],
                "sprite_count": len(sprite_records),
                "sprites": sprite_records,
            })
            catalog["total_unpacked_sprites"] += len(sprite_records)
        except Exception as err:
            catalog["atlases"].append({
                "atlas": atlas_rel,
                "slug": atlas_slug,
                "error": str(err),
            })

    # 3. Standalone UI PNGs
    standalone_dir = unpacked_dir / "_standalone"
    standalone_dir.mkdir(parents=True, exist_ok=True)
    for png_rel in STANDALONE_PNGS:
        try:
            out_name = png_rel.replace("/", "__")
            out_p = standalone_dir / out_name
            if not out_p.exists():
                data, src_url = fetch_res_file(png_rel, mirror_set)
                out_p.write_bytes(data)
            else:
                src_url = "cached"
            with Image.open(out_p) as im:
                w, h = im.size
            catalog["standalone_sprites"].append({
                "source": png_rel,
                "source_url": src_url,
                "width": w,
                "height": h,
                "rel_path": str(out_p.relative_to(output_root)).replace("\\", "/"),
            })
            catalog["total_unpacked_sprites"] += 1
        except Exception as err:
            catalog["standalone_sprites"].append({"source": png_rel, "error": str(err)})

    catalog_path = output_root / "catalog.json"
    catalog_path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8")
    return catalog


if __name__ == "__main__":
    root = Path(r"C:\Bots\Template Line Rangers\game_resources")
    result = harvest_all(root)
    ok_atlases = sum(1 for a in result["atlases"] if "error" not in a)
    print(f"Harvest complete: {ok_atlases}/{len(result['atlases'])} atlases, {result['total_unpacked_sprites']} sprites unpacked.")
