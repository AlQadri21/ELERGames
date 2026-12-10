"""
Unit & Edge-Case Verification Suite for LINE Rangers Video Extraction & Atlas Unpacker.
"""

from __future__ import annotations

import plistlib
import tempfile
import json
from pathlib import Path
import unittest
from PIL import Image
import cv2
import numpy as np

from build_viewer_and_docs import build_all, infer_video_theme
from extract_workflows import (
    PaddleOcrAnalyzer,
    UITransition,
    Viewport,
    classify_screen,
    compute_frame_features,
    describe_transition_action,
    extract_template_crops,
    has_center_loading_spinner,
    is_idle_animation_duplicate,
    is_system_notification_shade,
    process_single_video,
    refine_existing_extraction,
    run_all_videos,
    segment_states_and_transitions,
)
from harvest_game_resources import parse_cocos_ints, unpack_plist_atlas


class TestViewportAndPlistUnpacker(unittest.TestCase):
    def test_viewport_mapping_center_and_clamping(self) -> None:
        vp = Viewport(x1=128, y1=0, x2=2288, y2=1080, frame_w=2340, frame_h=1080)
        self.assertEqual(vp.width, 2160)
        # Center of 2160x1080 viewport is x=128+1080=1208, y=540 -> (960, 540)
        self.assertEqual(vp.to_1920x1080(1208, 540), (960, 540))
        # Left black notch bar clamps to 0; right nav bar clamps to 1920
        self.assertEqual(vp.to_1920x1080(20, 0), (0, 0))
        self.assertEqual(vp.to_1920x1080(2335, 1080), (1920, 1080))

    def test_parse_cocos_ints_handles_negative_offsets(self) -> None:
        self.assertEqual(parse_cocos_ints("{{-12, 34}, {120, 64}}"), [-12, 34, 120, 64])

    def test_unpack_plist_empty_raises(self) -> None:
        sheet = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        with self.assertRaises(ValueError):
            unpack_plist_atlas(b"", sheet)

    def test_unpack_plist_unrotated_and_rotated_format3(self) -> None:
        # Build a 64x64 atlas containing:
        # 1. normal.png: 20x10 at (4, 4), top half red, bottom half green
        # 2. rotated.png: logical 20x10 sprite rotated 90 deg CW on sheet -> occupies 10x20 at (30, 4)
        sheet = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        orig = Image.new("RGBA", (20, 10), (0, 0, 0, 0))
        for y in range(5):
            for x in range(20):
                orig.putpixel((x, y), (255, 0, 0, 255))
        for y in range(5, 10):
            for x in range(20):
                orig.putpixel((x, y), (0, 255, 0, 255))

        sheet.paste(orig, (4, 4))
        rot_cw = orig.transpose(Image.Transpose.ROTATE_270)  # 90 deg CW -> size (10, 20)
        self.assertEqual(rot_cw.size, (10, 20))
        sheet.paste(rot_cw, (30, 4))

        plist_dict = {
            "frames": {
                "normal.png": {
                    "textureRect": "{{4, 4}, {20, 10}}",
                    "textureRotated": False,
                    "spriteSize": "{20, 10}",
                    "spriteSourceSize": "{20, 10}",
                    "spriteOffset": "{0, 0}",
                },
                "sub/rotated.png": {
                    "textureRect": "{{30, 4}, {20, 10}}",
                    "textureRotated": True,
                    "spriteSize": "{20, 10}",
                    "spriteSourceSize": "{20, 10}",
                    "spriteOffset": "{0, 0}",
                },
            },
            "metadata": {"format": 3},
        }
        raw_plist = plistlib.dumps(plist_dict)
        out = unpack_plist_atlas(raw_plist, sheet)

        self.assertIn("normal.png", out)
        self.assertIn("rotated.png", out)
        self.assertEqual(out["rotated.png"].size, (20, 10))
        # Top row of restored rotated sprite must be red, bottom row green!
        self.assertEqual(out["rotated.png"].getpixel((10, 1)), (255, 0, 0, 255))
        self.assertEqual(out["rotated.png"].getpixel((10, 8)), (0, 255, 0, 255))


class TestTransitionSegmentation(unittest.TestCase):
    def setUp(self) -> None:
        self.vp = Viewport(0, 0, 720, 360, 720, 360)

    def _make_lobby(self) -> np.ndarray:
        img = np.full((360, 720, 3), (95, 130, 165), dtype=np.uint8)
        cv2.rectangle(img, (20, 15), (200, 60), (40, 200, 240), -1)
        cv2.putText(img, "LOBBY", (40, 48), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (10, 10, 10), 2)
        cv2.rectangle(img, (540, 295), (690, 345), (50, 180, 90), -1)
        return img

    def _make_popup(self, base: np.ndarray) -> np.ndarray:
        # Dim outer backdrop by 50% and draw bright central modal
        dimmed = (base.astype(np.float32) * 0.45).astype(np.uint8)
        cv2.rectangle(dimmed, (150, 55), (570, 305), (225, 235, 245), -1)
        cv2.rectangle(dimmed, (150, 55), (570, 305), (40, 90, 160), 4)
        cv2.putText(dimmed, "ATTENDANCE", (230, 130), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (20, 30, 80), 3)
        cv2.circle(dimmed, (555, 70), 18, (0, 215, 255), -1)
        return dimmed

    def test_empty_and_single_frame_boundaries(self) -> None:
        states, trans = segment_states_and_transitions([], self.vp)
        self.assertEqual(states, [])
        self.assertEqual(trans, [])

        f0 = compute_frame_features(self._make_lobby(), self.vp, 0, 0, 0.0)
        states1, trans1 = segment_states_and_transitions([f0], self.vp)
        self.assertEqual(len(states1), 1)
        self.assertEqual(len(trans1), 0)

    def test_popup_open_and_close_skips_blurry_fade_frames(self) -> None:
        lobby = self._make_lobby()
        popup = self._make_popup(lobby)

        frames: list[np.ndarray] = []
        # 6 settled lobby frames
        for _ in range(6):
            frames.append(lobby.copy())
        # 2 mid-fade blurry transition frames
        for alpha in (0.35, 0.70):
            blend = cv2.addWeighted(lobby, 1.0 - alpha, popup, alpha, 0)
            frames.append(cv2.GaussianBlur(blend, (15, 15), 5.0))
        # 6 settled popup frames
        for _ in range(6):
            frames.append(popup.copy())
        # 1 mid-fade close frame
        frames.append(cv2.GaussianBlur(cv2.addWeighted(popup, 0.5, lobby, 0.5, 0), (15, 15), 5.0))
        # 6 settled lobby frames again
        for _ in range(6):
            frames.append(lobby.copy())

        feats = [
            compute_frame_features(frm, self.vp, idx, idx * 4, idx * 0.07)
            for idx, frm in enumerate(frames)
        ]
        states, trans = segment_states_and_transitions(feats, self.vp)
        self.assertEqual(len(states), 3)
        self.assertEqual(len(trans), 2)
        self.assertEqual(trans[0].transition_kind, "POPUP_OPEN")
        self.assertEqual(trans[1].transition_kind, "POPUP_CLOSE")
        # Ensure neither BEFORE nor AFTER picked the blurry mid-fade indices (6, 7, 14)
        for tr in trans:
            self.assertNotIn(tr.before_sample, (6, 7, 14))
            self.assertNotIn(tr.after_sample, (6, 7, 14))

    def test_small_single_button_toggle_detected_and_sparkle_merged(self) -> None:
        lobby = self._make_lobby()
        # Transient 1-frame small sparkle in middle of lobby should merge back into state 1
        sparkle = lobby.copy()
        cv2.circle(sparkle, (360, 180), 22, (255, 255, 255), -1)

        # Persistent AUTO button toggle in top-right tile (col 11, row 1)
        toggled = lobby.copy()
        cv2.rectangle(toggled, (662, 65), (715, 115), (0, 240, 255), -1)
        cv2.putText(toggled, "ON", (668, 98), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)

        seq = [lobby] * 5 + [sparkle] + [lobby] * 5 + [toggled] * 6
        feats = [
            compute_frame_features(frm, self.vp, idx, idx * 4, idx * 0.07)
            for idx, frm in enumerate(seq)
        ]
        states, trans = segment_states_and_transitions(feats, self.vp)
        self.assertEqual(len(states), 2)
        self.assertEqual(len(trans), 1)
        self.assertEqual(trans[0].transition_kind, "BUTTON_OR_TOGGLE")

    def test_battle_combat_suppresses_playfield_explosions_but_catches_victory_popup(self) -> None:
        rng = np.random.default_rng(42)
        base_battle = np.full((360, 720, 3), (70, 120, 85), dtype=np.uint8)
        # Anchored top & bottom HUD bars
        cv2.rectangle(base_battle, (0, 0), (720, 52), (35, 45, 55), -1)
        cv2.rectangle(base_battle, (0, 305), (720, 360), (40, 35, 30), -1)
        for slot in range(5):
            cv2.rectangle(base_battle, (140 + slot * 85, 310), (215 + slot * 85, 355), (180, 90, 160), 2)

        frames: list[np.ndarray] = []
        # 24 frames of chaotic mid-playfield combat (rows 1..4 changing wildly every frame!)
        for k in range(24):
            f = base_battle.copy()
            for _ in range(8):
                cx = int(rng.integers(60, 620))
                cy = int(rng.integers(85, 275))
                col = tuple(int(c) for c in rng.integers(50, 255, size=3))
                cv2.circle(f, (cx, cy), int(rng.integers(14, 34)), col, -1)
            frames.append(f)

        # Then 6 settled VICTORY popup frames
        victory = self._make_popup(base_battle)
        for _ in range(6):
            frames.append(victory.copy())

        feats = [
            compute_frame_features(frm, self.vp, idx, idx * 4, idx * 0.07)
            for idx, frm in enumerate(frames)
        ]
        states, trans = segment_states_and_transitions(feats, self.vp)
        # Playfield explosions must NOT spam 10+ states; should be 1 battle state + 1 victory popup state!
        self.assertLessEqual(len(states), 3)
        self.assertGreaterEqual(len(trans), 1)
        self.assertEqual(states[-1].is_battle, False)

    def test_paddle_ocr_analyzer_reads_synthetic_button_and_maps_coords(self) -> None:
        vp = Viewport(x1=128, y1=0, x2=2288, y2=1080, frame_w=2340, frame_h=1080)
        canvas = np.zeros((1080, 2340, 3), dtype=np.uint8)
        canvas[:, 128:2288] = (240, 240, 240)
        cv2.rectangle(canvas, (1020, 860), (1396, 980), (40, 180, 70), -1)
        cv2.putText(canvas, "ACCEPT ALL", (1045, 938), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (255, 255, 255), 4, cv2.LINE_AA)

        analyzer = PaddleOcrAnalyzer()
        items = analyzer.analyze_frame(canvas, vp)
        texts = [it["text"].upper() for it in items]
        self.assertTrue(any("ACCEPT" in t for t in texts), f"Expected ACCEPT in {texts}")
        hit = next(it for it in items if "ACCEPT" in it["text"].upper())
        cx, cy = hit["center_2340"]
        self.assertTrue(1000 <= cx <= 1420 and 850 <= cy <= 990)

    def test_doc_and_viewer_builder_handles_zero_and_normal_transitions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "extracted" / "01_vid").mkdir(parents=True)
            (root / "game_resources").mkdir(parents=True)
            (root / "cropped_templates").mkdir(parents=True)
            manifest = {
                "video_count": 1,
                "total_distinct_states": 1,
                "total_before_after_transitions": 0,
                "videos": [
                    {
                        "video_index": 1,
                        "video_file": "vid.mp4",
                        "folder": "01_vid",
                        "resolution": [2340, 1080],
                        "active_viewport": [128, 0, 2288, 1080],
                        "fps": 60.0,
                        "total_frames": 120,
                        "duration_sec": 2.0,
                        "duration_formatted": "00:02.00",
                        "distinct_states_count": 1,
                        "transitions_count": 0,
                        "states": [
                            {
                                "state_id": 1,
                                "screen_type": "Popup: Attendance Event",
                                "keyframe_time": "00:01.00",
                                "duration_sec": 2.0,
                                "sharpness": 320.5,
                                "keyframe_file": "keyframes/state_01.png",
                                "visible_buttons": ["X (1850,120)"],
                                "ocr_summary": ["ATTENDANCE EVENT"],
                            }
                        ],
                        "transitions": [],
                    }
                ],
            }
            (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            (root / "game_resources" / "catalog.json").write_text(
                json.dumps({"total_unpacked_sprites": 5, "atlases": []}), encoding="utf-8"
            )
            self.assertIn("Attendance", infer_video_theme(manifest["videos"][0]))
            build_all(root)
            self.assertTrue((root / "ALUR_KERJA_7_VIDEO.md").exists())
            self.assertTrue((root / "PADDLEOCR_DAN_RANGER_KIWI_GUIDE.md").exists())
            self.assertTrue((root / "INDEX_VIEWER.html").exists())
            self.assertTrue((root / "extracted" / "01_vid" / "WORKFLOW.md").exists())


class TestClassificationSanitizationAndCrops(unittest.TestCase):
    def _it(self, text: str, cx: int = 1170, cy: int = 540, conf: float = 0.92) -> dict:
        return {
            "text": text,
            "confidence": conf,
            "bbox_2340": [max(0, cx - 60), max(0, cy - 22), cx + 60, cy + 22],
            "center_2340": [cx, cy],
            "center_1920": [cx, cy],
        }

    def test_system_notification_shade_detection_and_game_preservation(self) -> None:
        shade = [
            self._it("TELKO", 400, 60),
            self._it("SystemUl", 780, 180),
            self._it("Recordingscreen", 900, 260),
        ]
        self.assertTrue(is_system_notification_shade(shade))

        attendance_with_pct = [
            self._it("ATTENDANCE", 1170, 90),
            self._it("36%", 2100, 40),
            self._it("EVENT", 1170, 160),
        ]
        self.assertFalse(is_system_notification_shade(attendance_with_pct))

    def test_classify_screen_disambiguates_quick_menu_giftbox_gacha_pvp_and_lobby(self) -> None:
        # 1. Quick Menu Dropdown open over Special Stage
        qm = [
            self._it("SPECIAL STAGE", 420, 55),
            self._it("ADVENT", 1600, 220),
            self._it("GACHA", 1960, 220),
            self._it("HOME", 2160, 220),
            self._it("UPGRADE", 1960, 400),
            self._it("MISSION", 2160, 400),
            self._it("MY TEAM", 2160, 580),
        ]
        self.assertEqual(classify_screen(qm, False, 0.80)[0], "Overlay: Quick Menu Dropdown")

        # 2. Gift Box with FRIENDSHIP POINTS tab must NOT become Friend Battle
        gb = [
            self._it("GIFT BOX", 740, 130),
            self._it("GIFT", 1210, 130),
            self._it("FRIENDSHIP POINTS", 1610, 130),
            self._it("FREE", 1710, 310),
        ]
        self.assertEqual(classify_screen(gb, True, 0.55)[0], "Popup: Gift Box")

        # 3. Surprise Login Bonuses & Receivedrewards without spaces
        bonus = [
            self._it("SurpriseLogin Bonuses!", 1170, 310),
            self._it("Check your Gift Box", 1320, 560),
            self._it("OK", 1170, 740),
        ]
        self.assertEqual(classify_screen(bonus, False, 0.50)[0], "Popup: Login / Event Bonus")

        rec = [
            self._it("Receivedrewards", 1170, 310),
            self._it("Checkthegiftbox.", 1320, 540),
            self._it("OK", 1170, 740),
        ]
        self.assertEqual(classify_screen(rec, False, 0.50)[0], "Popup: Received Rewards")

        # 4. Lobby with FreeEventGacha & GACHA button must be Lobby, not Gacha Menu
        lobby = [
            self._it("130", 1450, 55),
            self._it("FreeEventGacha", 2100, 160),
            self._it("MAIN", 2060, 920),
            self._it("STAGE", 2060, 975),
            self._it("GIFTBOX", 1760, 1010),
        ]
        self.assertEqual(classify_screen(lobby, True, 0.95)[0], "Lobby / Home Screen")

        # 5. Gacha Menu with animated showcase (is_battle=True) must stay Gacha Menu, not Battle HUD
        gacha = [
            self._it("GACHA", 360, 55),
            self._it("RANGERS", 1640, 160),
            self._it("GEAR", 1850, 160),
            self._it("9-StarSuper Leonard is here!", 980, 195),
        ]
        self.assertEqual(classify_screen(gacha, True, 0.90)[0], "Gacha Menu")

        # 6. Gacha Result with ONCE MORE / 1/120
        g_res = [
            self._it("Mozart JAMES", 1430, 340),
            self._it("1/120", 1560, 460),
            self._it("OK", 860, 815, 0.64),
            self._it("ONCE MORE", 1210, 815, 0.91),
            self._it("Go to Team", 1540, 815, 0.89),
        ]
        self.assertEqual(classify_screen(g_res, False, 0.95)[0], "Gacha: Result / Obtained Ranger & Gear")

        # 7. PVP Ranker Info with cyan FRIEND BATTLE button must stay PVP Arena: Ranker Info
        pvp = [
            self._it("PVP", 315, 55),
            self._it("RANKERINFO", 670, 205),
            self._it("SWAPSHOP", 1810, 650),
            self._it("FRIEND BATTLE", 1685, 750),
            self._it("BATTLE", 1685, 860),
        ]
        self.assertEqual(classify_screen(pvp, False, 0.90)[0], "PVP Arena: Ranker Info")

        # 8. Advent Stage Friend Support selection
        adv_sup = [
            self._it("ADVENT STAGE", 475, 55),
            self._it("FRIENDS", 775, 195),
            self._it("GUILD", 1065, 195),
            self._it("SIDEKICK", 1355, 195),
            self._it("START", 1425, 885),
        ]
        self.assertEqual(classify_screen(adv_sup, False, 0.90)[0], "Advent Stage: Select Friend Support")

        # 9. Guardian Intro mentioning "defeat" must NOT become Battle Defeat / Failed
        guard = [
            self._it("*Guardian Introduction: Tutangki*", 1170, 260),
            self._it("Defeat Guardians with your guild!", 1170, 540),
        ]
        label, btns = classify_screen(guard, False, 0.60)
        self.assertEqual(label, "Guild Raid: Guardian Intro")
        # Long sentences containing button substrings must NOT pollute visible_buttons
        long_notice = [
            self._it("Fromafterthe11/30maintenanceuntilthestartofthe12/28maintenance", 1170, 420),
            self._it("thatareobtainablefromSpecialMissions,", 1170, 500),
            self._it("OK", 1170, 820),
        ]
        _, notice_btns = classify_screen(long_notice, False, 0.55)
        self.assertEqual(notice_btns, ["OK (1170,820)"])

        # 10. Mission with "Combine Gears 1 times" must NOT become Gacha Confirm ("1 times?")
        mission_1times = [
            self._it("COMEBACK PLAYERS", 1170, 110),
            self._it("Clear 4 Daily Missions", 820, 460),
            self._it("Combine Gears 1 times", 820, 620),
            self._it("GET", 1425, 625),
        ]
        self.assertEqual(classify_screen(mission_1times, False, 0.55)[0], "Popup: Comeback / Event Mission")

        # 11. Stage Clear with LEVEL UP! must stay Battle Clear / Victory, not Guild Raid Level Up
        clear_lvlup = [
            self._it("STAGECLEAR", 1170, 180),
            self._it("LEVEL UP!", 1170, 420),
            self._it("Level 28", 1170, 500),
        ]
        self.assertEqual(classify_screen(clear_lvlup, False, 0.85)[0], "Battle Clear / Victory")

        # 12. Lobby with bottom-right SPECIAL STAGE button must stay Lobby / Home Screen
        lobby_with_sp = [
            self._it("FreeEventGacha", 2100, 160),
            self._it("SPECIAL STAGE", 1820, 950),
            self._it("MAIN STAGE", 2080, 950),
        ]
        self.assertEqual(classify_screen(lobby_with_sp, False, 0.95)[0], "Lobby / Home Screen")

    def test_extract_template_crops_handles_nospace_and_short_buttons(self) -> None:
        vp = Viewport(128, 0, 2288, 1080, 2340, 1080)
        frm = np.full((1080, 2340, 3), 180, dtype=np.uint8)
        ocr = [
            self._it("ACCEPTALL", 1648, 926, conf=0.86),
            self._it("ONCE MORE", 1210, 815, conf=0.91),
            self._it("OK", 864, 877, conf=0.64),
            # Top-left header FRIEND BATTLE at y=55 must NOT be cropped as btn_friend_battle
            self._it("FRIEND BATTLE", 460, 55, conf=0.95),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            crops_dir = Path(tmp)
            reg: dict[str, float] = {}
            out = extract_template_crops(frm, ocr, crops_dir, reg, "01_vid", vp=vp)
            slugs = {c["slug"] for c in out}
            self.assertIn("btn_accept_all", slugs)
            self.assertIn("btn_once_more", slugs)
            self.assertIn("btn_ok", slugs)
            self.assertNotIn("btn_friend_battle", slugs)
            self.assertTrue((crops_dir / "btn_accept_all.png").exists())

    def test_viewer_html_escapes_quotes_and_script_close_tags(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "extracted" / "01_vid").mkdir(parents=True)
            (root / "game_resources").mkdir(parents=True)
            (root / "cropped_templates").mkdir(parents=True)
            manifest = {
                "video_count": 1,
                "total_distinct_states": 1,
                "total_before_after_transitions": 0,
                "videos": [
                    {
                        "video_index": 1,
                        "video_file": "vid.mp4",
                        "folder": "01_vid",
                        "resolution": [2340, 1080],
                        "active_viewport": [128, 0, 2288, 1080],
                        "fps": 60.0,
                        "total_frames": 60,
                        "duration_sec": 1.0,
                        "duration_formatted": "00:01.00",
                        "distinct_states_count": 1,
                        "transitions_count": 0,
                        "states": [
                            {
                                "state_id": 1,
                                "screen_type": 'Modal Popup (Aim\'s "Top" </script>)',
                                "keyframe_time": "00:00.50",
                                "duration_sec": 1.0,
                                "sharpness": 200.0,
                                "keyframe_file": "keyframes/state_01.png",
                                "visible_buttons": ["Don't show today. (600,980)"],
                                "ocr_summary": ["</script>", "Skip >"],
                            }
                        ],
                        "transitions": [],
                    }
                ],
            }
            (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            (root / "game_resources" / "catalog.json").write_text(
                json.dumps({"total_unpacked_sprites": 0, "atlases": []}), encoding="utf-8"
            )
            build_all(root)
            viewer_html = (root / "INDEX_VIEWER.html").read_text(encoding="utf-8")
            # Raw </script> inside JSON must be escaped as <\/script> so only the real closing tag exists!
            self.assertEqual(viewer_html.lower().count("</script>"), 1)
            self.assertNotIn("onclick=\"openLightbox(", viewer_html)

    def test_new_classification_pitfalls_and_modal_button_filtering(self) -> None:
        # 1. Stage tutorial mentioning "newly added ... enjoy main stages!" must NOT hijack as Lobby
        tut = [self._it("Thenewlyadded features make it evenmore"), self._it("convenienttoenjoymainstages!")]
        self.assertEqual(classify_screen(tut, False, 0.55)[0], "Stage: Tutorial (Repeat / Multiplier / Shortcut)")

        # 2. Guild tutorial mentioning Daily Missions on GUILD header must stay Guild Raid / Guild Lobby
        guild_tut = [
            self._it("GUILD", 350, 54),
            self._it("Guild Missions have been updated and Daily Missions have been added."),
        ]
        self.assertEqual(classify_screen(guild_tut, False, 0.65)[0], "Guild Raid / Guild Lobby")

        # 3. RAID REWARD info modal before battle must NOT classify as Level Up / Chest Reward
        raid_info = [
            self._it("RAID REWARD", 800, 180),
            self._it("Guild Reward", 760, 320),
            self._it("Last Attack ★5-★6 Gear Chest", 880, 660),
        ]
        self.assertEqual(classify_screen(raid_info, False, 0.55)[0], "Popup: Guild Raid Reward Info")

        # 4. Collab Login Rewards banner with maintenance dates must classify as Popup: Event Notice Banner
        collab_banner = [
            self._it("Collab Login Rewards", 780, 260),
            self._it("From after the 11/30 maintenance until 12/28", 820, 400),
            self._it("LINE", 800, 130),
            self._it("RANGERS", 800, 165),
        ]
        lbl, btns = classify_screen(collab_banner, False, 0.55)
        self.assertEqual(lbl, "Popup: Event Notice Banner")
        # "LINE RANGERS" logo inside banner must NOT appear in visible_buttons
        self.assertEqual(btns, [])

        # 5. Unclaimed Gift Alert modal
        unclaimed = [self._it("There is an unclaimed gift waiting for you!"), self._it("OK", 1210, 720)]
        self.assertEqual(classify_screen(unclaimed, False, 0.50)[0], "Popup: Unclaimed Gift Alert")

        # 6. Advent Stage Team Setup (with Recommended Ability) vs Friend Support (without GUILD/SIDEKICK)
        adv_entry = [self._it("ADVENT STAGE", 475, 55), self._it("Recommended Ability", 700, 820), self._it("NEXT", 1206, 951)]
        self.assertEqual(classify_screen(adv_entry, False, 0.90)[0], "Advent Stage: Stage Info & Entry")

        adv_friends = [
            self._it("ADVENT STAGE", 475, 55),
            self._it("FRIENDS", 777, 214),
            self._it("LEGEND", 700, 380),
            self._it("START", 1420, 950),
        ]
        self.assertEqual(classify_screen(adv_friends, False, 0.90)[0], "Advent Stage: Select Friend Support")

        # 7. Gacha Gear & Normal Gear differentiation
        g_gear = [self._it("GACHA", 359, 54), self._it("SPECIAL GEAR ★5-★9", 950, 790)]
        self.assertEqual(classify_screen(g_gear, False, 0.90)[0], "Gacha Menu (Gear)")
        g_ngear = [self._it("GACHA", 359, 54), self._it("NORMAL GEAR ★1-★4", 950, 790)]
        self.assertEqual(classify_screen(g_ngear, False, 0.90)[0], "Gacha Menu (Normal Gear)")

        # 8. Modal backdrop filtering omits dark background buttons while preserving bright foreground modal buttons
        modal_frm = np.full((1080, 2340, 3), 50, dtype=np.uint8)
        modal_frm[760:860, 950:1450] = 220  # bright foreground buttons
        modal_ocr = [
            self._it("Accept all gifts?", 1208, 430),
            self._it("CANCEL", 1058, 813),
            self._it("OK", 1358, 813),
            self._it("ACCEPT", 1713, 694),  # dimmed background Gift Box button (luma=50)
        ]
        _, modal_btns = classify_screen(modal_ocr, False, 0.50, frame_bgr=modal_frm)
        self.assertEqual(modal_btns, ["CANCEL (1058,813)", "OK (1358,813)"])

    def test_status_bar_overlay_roi_crops_and_idle_dedup(self) -> None:
        vp = Viewport(128, 0, 2288, 1080, 2340, 1080)
        # 1. Status bar clock in left black margin triggers is_system_notification_shade
        clean_frm = np.zeros((1080, 2340, 3), dtype=np.uint8)
        clean_frm[:, 128:2288] = 140
        self.assertFalse(is_system_notification_shade([], frame_bgr=clean_frm, vp=vp))
        dirty_frm = clean_frm.copy()
        cv2.putText(dirty_frm, "7:02", (24, 42), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
        self.assertTrue(is_system_notification_shade([], frame_bgr=dirty_frm, vp=vp))

        # 2. ROI-guarded & asymmetric template crops
        ocr = [
            self._it("GIFT BOX", 739, 136, conf=0.95),     # Modal title -> must NOT become nav_giftbox!
            self._it("GIFTBOX", 1781, 1002, conf=0.81),    # Lobby bottom bar -> nav_giftbox with icon pad_top!
            self._it("FRIENDS", 1396, 1002, conf=0.88),    # Lobby bottom bar -> nav_friends, NOT tab_friends!
            self._it("FRIENDS", 777, 214, conf=0.87),      # Select Friend Support tab -> tab_friends!
            self._it("Don't show today.", 742, 994, conf=0.91),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            cdir = Path(tmp)
            out = extract_template_crops(clean_frm, ocr, cdir, {}, "01_vid", vp=vp)
            by_slug = {c["slug"]: c for c in out}
            self.assertIn("nav_giftbox", by_slug)
            self.assertGreater(by_slug["nav_giftbox"]["center_2340"][1], 880)
            self.assertGreaterEqual(by_slug["nav_giftbox"]["height"], 130)
            self.assertIn("nav_friends", by_slug)
            self.assertIn("tab_friends", by_slug)
            self.assertLess(by_slug["tab_friends"]["center_2340"][1], 280)
            # Checkbox crop must extend >= 75px left of text x1 (742 - 60 = 682 -> cx1 <= 605)
            self.assertLessEqual(by_slug["chk_dont_show_today"]["bbox_2340"][0], 605)

        # 3. Idle-animation deduplication collapses central Gacha animation flash, but preserves checkbox tick!
        g1 = clean_frm.copy()
        g2 = clean_frm.copy()
        cv2.circle(g2, (980, 500), 110, (255, 240, 60), -1)  # pure showcase explosion
        self.assertTrue(is_idle_animation_duplicate(g1, g2, "Gacha Menu", "Gacha Menu", [], [], vp))
        g3 = clean_frm.copy()
        cv2.rectangle(g3, (500, 150), (1100, 210), (250, 80, 80), -1)  # banner title changed!
        self.assertFalse(is_idle_animation_duplicate(g1, g3, "Gacha Menu", "Gacha Menu", [], [], vp))

        n1 = clean_frm.copy()
        n2 = clean_frm.copy()
        cv2.rectangle(n2, (480, 968), (525, 1012), (255, 255, 255), -1)  # "Don't show today." checkbox ticked!
        self.assertFalse(
            is_idle_animation_duplicate(n1, n2, "Popup: Event Notice Banner", "Popup: Event Notice Banner", [], [], vp)
        )

    def test_mid_video_systemui_pulldown_bridges_transitions_and_run_all_videos_fresh(self) -> None:
        # End-to-end synthetic MP4 with 3 states:
        # State 1: Popup Attendance -> State 2 (MID-VIDEO!): SystemUI Recordingscreen -> State 3: Gacha Summon Skip
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mp4_path = root / "01_clip.mp4"
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            writer = cv2.VideoWriter(str(mp4_path), fourcc, 30.0, (1280, 720))

            s1 = np.full((720, 1280, 3), (60, 70, 90), dtype=np.uint8)
            cv2.rectangle(s1, (260, 100), (1020, 620), (240, 240, 240), -1)
            cv2.putText(s1, "ATTENDANCE", (430, 250), cv2.FONT_HERSHEY_SIMPLEX, 1.8, (20, 20, 20), 4, cv2.LINE_AA)

            s2_sys = np.full((720, 1280, 3), (25, 25, 25), dtype=np.uint8)
            cv2.putText(s2_sys, "SystemUI", (450, 240), cv2.FONT_HERSHEY_SIMPLEX, 1.8, (245, 245, 245), 4, cv2.LINE_AA)
            cv2.putText(s2_sys, "Recording screen", (380, 380), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (245, 245, 245), 4, cv2.LINE_AA)

            s3 = np.full((720, 1280, 3), (120, 80, 40), dtype=np.uint8)
            cv2.rectangle(s3, (880, 560), (1180, 665), (40, 190, 75), -1)
            cv2.putText(s3, "ACCEPT ALL", (900, 628), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 255, 255), 3, cv2.LINE_AA)

            for frm in ([s1] * 30 + [s2_sys] * 30 + [s3] * 30):
                writer.write(frm)
            writer.release()

            # Test fresh run_all_videos(reuse_existing=False) (previously crashed with NameError: run_full_res_ocr!)
            manifest = run_all_videos(root, max_workers=1, reuse_existing=False)
            self.assertEqual(manifest["video_count"], 1)
            vid = manifest["videos"][0]
            # Mid-video SystemUI state MUST be purged, leaving 2 game states AND 1 bridged transition (1 -> 2)!
            self.assertEqual(vid["distinct_states_count"], 2)
            self.assertEqual(vid["transitions_count"], 1)
            self.assertEqual(vid["transitions"][0]["from_state_id"], 1)
            self.assertEqual(vid["transitions"][0]["to_state_id"], 2)
            self.assertTrue((root / "cropped_templates" / "templates_index.json").exists())

            # Also test refine_existing_extraction idempotence & interior SystemUI bridging
            refined = refine_existing_extraction(root, run_full_res_ocr=False)
            self.assertEqual(refined["total_distinct_states"], 2)
            self.assertEqual(refined["total_before_after_transitions"], 1)

    def test_refine_cleans_stale_tmp_files_and_supports_resume_ocr(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            vid_dir = root / "extracted" / "01_vid"
            kf_dir = vid_dir / "keyframes"
            ba_dir = vid_dir / "before_after"
            kf_dir.mkdir(parents=True)
            ba_dir.mkdir(parents=True)

            # Leave orphan __tmp_ files simulating an interrupted mid-staging crash
            (kf_dir / "__tmp_state_999.png").write_bytes(b"stale")
            (ba_dir / "__tmp_step_999_before.png").write_bytes(b"stale")

            frm = np.full((1080, 2340, 3), 180, dtype=np.uint8)
            cv2.putText(frm, "ATTENDANCE", (920, 220), cv2.FONT_HERSHEY_SIMPLEX, 2.0, (20, 20, 20), 4)
            cv2.imwrite(str(kf_dir / "state_01.png"), frm)
            cv2.imwrite(str(kf_dir / "state_02.png"), frm)

            sentinel_ocr = [self._it("ATTENDANCE", 1100, 200, conf=0.99)]
            wf = {
                "video_index": 1,
                "video_file": "vid.mp4",
                "folder": "01_vid",
                "resolution": [2340, 1080],
                "active_viewport": [128, 0, 2288, 1080],
                "fps": 60.0,
                "total_frames": 120,
                "duration_sec": 2.0,
                "duration_formatted": "00:02.00",
                "distinct_states_count": 2,
                "transitions_count": 0,
                "states": [
                    {
                        "state_id": 1,
                        "screen_type": "Popup: Attendance Event",
                        "is_battle": False,
                        "has_loading_spinner": False,
                        "ocr_full_res": True,
                        "start_sec": 0.0,
                        "end_sec": 1.0,
                        "duration_sec": 1.0,
                        "keyframe_sec": 0.5,
                        "keyframe_time": "00:00.50",
                        "keyframe_frame_no": 30,
                        "sharpness": 250.0,
                        "keyframe_file": "keyframes/state_01.png",
                        "visible_buttons": [],
                        "ocr_summary": ["ATTENDANCE"],
                        "ocr": sentinel_ocr,
                    },
                    {
                        "state_id": 2,
                        "screen_type": "UI Screen",
                        "is_battle": False,
                        "start_sec": 1.1,
                        "end_sec": 2.0,
                        "duration_sec": 0.9,
                        "keyframe_sec": 1.5,
                        "keyframe_time": "00:01.50",
                        "keyframe_frame_no": 90,
                        "sharpness": 240.0,
                        "keyframe_file": "keyframes/state_02.png",
                        "visible_buttons": [],
                        "ocr_summary": [],
                        "ocr": [],
                    },
                ],
                "transitions": [],
            }
            (vid_dir / "workflow.json").write_text(json.dumps(wf), encoding="utf-8")

            refined = refine_existing_extraction(root, run_full_res_ocr=True, resume_ocr=True)
            self.assertEqual(list(kf_dir.glob("__tmp_*")), [])
            self.assertEqual(list(ba_dir.glob("__tmp_*")), [])
            states_out = refined["videos"][0]["states"]
            self.assertTrue(all(s.get("ocr_full_res") is True for s in states_out))
            # State 1 kept its pre-enriched sentinel confidence 0.99, while State 2 ran fresh full-res OCR
            self.assertEqual(states_out[0]["ocr"][0]["confidence"], 0.99)
            self.assertTrue(any("ATTENDANCE" in it["text"].upper() for it in states_out[1]["ocr"]))

    def test_infer_video_theme_no_substring_hijack_and_standalone_sprites_in_viewer(self) -> None:
        v1_like = {
            "states": [
                {"screen_type": "Popup: Attendance Event"},
                {"screen_type": "Popup: Comeback / Event Mission"},
                {"screen_type": "Special Stage: Tutorial"},
                {"screen_type": "Popup: Gift Box"},
            ]
        }
        t1 = infer_video_theme(v1_like)
        self.assertNotIn("Main Stage", t1)
        self.assertIn("Special Stage", t1)
        self.assertIn("Gift Box Claim", t1)

        v5_like = {
            "states": [
                {"screen_type": "Advent Stage: Tutorial / Difficulty"},
                {"screen_type": "Advent Stage Map"},
                {"screen_type": "Battle Gameplay HUD"},
            ]
        }
        t5 = infer_video_theme(v5_like)
        self.assertNotIn("Main Stage", t5)
        self.assertIn("Advent Stage", t5)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "extracted" / "01_vid").mkdir(parents=True)
            (root / "game_resources" / "unpacked_sprites" / "_standalone").mkdir(parents=True)
            (root / "cropped_templates").mkdir(parents=True)
            manifest = {
                "video_count": 1,
                "total_distinct_states": 0,
                "total_before_after_transitions": 0,
                "videos": [
                    {
                        "video_index": 1,
                        "video_file": "vid.mp4",
                        "folder": "01_vid",
                        "resolution": [2340, 1080],
                        "active_viewport": [128, 0, 2288, 1080],
                        "fps": 60.0,
                        "total_frames": 60,
                        "duration_sec": 1.0,
                        "duration_formatted": "00:01.00",
                        "distinct_states_count": 0,
                        "transitions_count": 0,
                        "states": [],
                        "transitions": [],
                    }
                ],
            }
            catalog = {
                "total_unpacked_sprites": 1,
                "atlases": [],
                "standalone_sprites": [
                    {
                        "source": "hd/battle/auto_battle_icon.png",
                        "width": 84,
                        "height": 84,
                        "rel_path": "unpacked_sprites/_standalone/hd__battle__auto_battle_icon.png",
                    }
                ],
            }
            (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            (root / "game_resources" / "catalog.json").write_text(json.dumps(catalog), encoding="utf-8")
            build_all(root)
            viewer_html = (root / "INDEX_VIEWER.html").read_text(encoding="utf-8")
            self.assertIn("hd__battle__auto_battle_icon.png", viewer_html)

    def test_spinner_192_detection_and_transition_description(self) -> None:
        vp = Viewport(128, 0, 2288, 1080, 2340, 1080)
        cx, cy = (vp.x1 + vp.x2) // 2, (vp.y1 + vp.y2) // 2
        base = np.full((1080, 2340, 3), 120, dtype=np.uint8)
        self.assertFalse(has_center_loading_spinner(base, vp))

        # Authentic 192x192 (+/-96px) dark translucent spinner box with bright central spokes
        spun = base.copy()
        cv2.rectangle(spun, (cx - 96, cy - 96), (cx + 96, cy + 96), (42, 42, 42), -1)
        for angle_deg in range(0, 360, 30):
            rad = np.deg2rad(angle_deg)
            x1 = int(round(cx + 22 * np.cos(rad)))
            y1 = int(round(cy + 22 * np.sin(rad)))
            x2 = int(round(cx + 46 * np.cos(rad)))
            y2 = int(round(cy + 46 * np.sin(rad)))
            val = 235 if angle_deg < 120 else 95
            cv2.line(spun, (x1, y1), (x2, y2), (val, val, val), 6)
        self.assertTrue(has_center_loading_spinner(spun, vp))

        # Non-button OCR tokens must never be mislabeled as "kontrol UI [I times?, COST]"
        tr = UITransition(1, 1, 2, 0, 1, 1.2, 8.0, "BUTTON_OR_TOGGLE", (980, 440, 1180, 640))
        sb = {
            "screen_type": "Popup: Gacha Confirm (Play Gacha?)",
            "has_loading_spinner": False,
            "ocr": [self._it("I times?", 1208, 490), self._it("COST", 1208, 530)],
        }
        sa_no_spin = {
            "screen_type": "Popup: Gacha Confirm (Play Gacha?)",
            "has_loading_spinner": False,
            "ocr": [self._it("I times?", 1208, 490)],
        }
        desc_local = describe_transition_action(tr, sb, sa_no_spin, vp)
        self.assertNotIn("COST", desc_local)
        self.assertNotIn("times?", desc_local)

        sa_spin = dict(sa_no_spin, has_loading_spinner=True)
        desc_spin = describe_transition_action(tr, sb, sa_spin, vp)
        self.assertIn("loading", desc_spin.lower())

    def test_notice_board_pvp_intro_guardian_setup_and_sentence_button_filter(self) -> None:
        # 1. NEWS | NOTICE | SCHEDULE | ATTEND modal over dimmed Rangers&Gear background must NOT become Lobby
        notice_board = [
            self._it("NEWS", 680, 115),
            self._it("NOTICE", 1040, 115),
            self._it("SCHEDULE", 1410, 115),
            self._it("ATTEND", 1770, 115),
            self._it("Rangers&Gear", 2110, 160),
            self._it("RANGERS", 1539, 222),
            self._it("FREE", 1700, 519),
        ]
        lbl_nb, btns_nb = classify_screen(notice_board, False, 0.48)
        self.assertEqual(lbl_nb, "Popup: In-Game News / Notice Board")
        self.assertTrue(all(not b.startswith("RANGERS ") for b in btns_nb))

        # 2. PVP League Rank / Intro modals with dimmed background RANKER INFO / SWAP SHOP must NOT hijack as Ranker Info
        pvp_bronze = [
            self._it("PVP", 315, 55),
            self._it("RANKERINF", 650, 205),
            self._it("BRONZE", 1208, 155),
            self._it("Rank", 1030, 355),
            self._it("Trophies", 1075, 425),
            self._it("SWAP SHOP", 1808, 694),
            self._it("OK", 1208, 760),
        ]
        self.assertEqual(classify_screen(pvp_bronze, False, 0.25)[0], "PVP: League Rank / Intro")

        pvp_elem = [
            self._it("PVP", 315, 55),
            self._it("RANKERINFO", 670, 205),
            self._it("There have been some new changes in"),
            self._it("PVP.", 909, 457),
        ]
        lbl_pe, btns_pe = classify_screen(pvp_elem, False, 0.28)
        self.assertEqual(lbl_pe, "PVP: League Rank / Intro")
        self.assertEqual(btns_pe, [])

        # 3. Friend Battle Guardian Setup with "Select a guardian to watch over you in PVP!"
        fb_guard = [
            self._it("FRIEND BATTLE", 475, 55),
            self._it("Select", 375, 405),
            self._it("a guardian", 375, 440),
            self._it("to watch", 375, 475),
            self._it("over you", 375, 510),
            self._it("START", 1627, 951),
        ]
        self.assertEqual(classify_screen(fb_guard, False, 0.81)[0], "Friend Battle: Guardian Setup")

        # 4. Sentence-ending punctuation ("Gift!", "Shop.") must never be treated as clickable buttons
        banner_gift = [
            self._it("Collab Event"),
            self._it("RANGERS", 1636, 223),
            self._it("Gift!", 1440, 647),
            self._it("Shop.", 926, 635),
            self._it("Don't show today.", 743, 993),
        ]
        _, btns_bg = classify_screen(banner_gift, False, 0.55)
        self.assertEqual(btns_bg, ["Don't show today. (743,993)"])

    def test_extract_template_crops_rejects_dimmed_patches_and_wrong_screen_tabs(self) -> None:
        vp = Viewport(128, 0, 2288, 1080, 2340, 1080)
        dim_frm = np.full((1080, 2340, 3), 50, dtype=np.uint8)
        bright_frm = np.full((1080, 2340, 3), 200, dtype=np.uint8)

        with tempfile.TemporaryDirectory() as tmp:
            cdir = Path(tmp)
            reg: dict[str, float] = {}
            # 1. Higher-confidence RANGERS brand logo on non-Gacha screen must be rejected; Gacha Menu RANGERS accepted
            out_wrong = extract_template_crops(
                bright_frm,
                [self._it("RANGERS", 1539, 222, conf=0.96)],
                cdir,
                reg,
                "01_vid",
                vp=vp,
                screen_type="Popup: In-Game News / Notice Board",
            )
            self.assertEqual([c["slug"] for c in out_wrong], [])

            out_right = extract_template_crops(
                bright_frm,
                [self._it("RANGERS", 1639, 169, conf=0.86)],
                cdir,
                reg,
                "06_vid",
                vp=vp,
                screen_type="Gacha Menu",
            )
            self.assertEqual([c["slug"] for c in out_right], ["tab_rangers"])

            # 2. High-confidence dimmed GIFTBOX/FRIENDBATTLE (luma=50) must be rejected so bright active button wins
            out_dim = extract_template_crops(
                dim_frm,
                [
                    self._it("GIFTBOX", 1781, 1002, conf=0.95),
                    self._it("FRIENDBATTLE", 1686, 805, conf=0.95),
                ],
                cdir,
                reg,
                "01_vid",
                vp=vp,
                screen_type="Lobby / Home Screen",
            )
            self.assertEqual(out_dim, [])

            out_bright = extract_template_crops(
                bright_frm,
                [
                    self._it("GIFTBOX", 1781, 1002, conf=0.85),
                    self._it("Don't show today.", 742, 994, conf=0.91),
                ],
                cdir,
                reg,
                "03_vid",
                vp=vp,
                screen_type="Lobby / Home Screen",
            )
            by_slug = {c["slug"]: c for c in out_bright}
            self.assertIn("nav_giftbox", by_slug)
            # Checkbox left padding >= 95px from text x1 (742 - 60 = 682 -> cx1 <= 588)
            self.assertLessEqual(by_slug["chk_dont_show_today"]["bbox_2340"][0], 588)

    def test_reclassify_only_does_not_poison_resume_ocr_and_all_might_idle_dedup(self) -> None:
        vp = Viewport(128, 0, 2288, 1080, 2340, 1080)
        # 1. Central tall Gacha character animation reaching y=145 in horizontal center [x:900..1150] collapses
        g1 = np.full((1080, 2340, 3), 140, dtype=np.uint8)
        g2 = g1.copy()
        cv2.rectangle(g2, (920, 145), (1120, 680), (255, 240, 60), -1)
        self.assertTrue(is_idle_animation_duplicate(g1, g2, "Gacha Menu", "Gacha Menu", [], [], vp))

        # 2. --reclassify-only (run_full_res_ocr=False) must NOT cause --refine --resume to skip unrefined states
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            vid_dir = root / "extracted" / "01_vid"
            kf_dir = vid_dir / "keyframes"
            ba_dir = vid_dir / "before_after"
            kf_dir.mkdir(parents=True)
            ba_dir.mkdir(parents=True)

            frm = np.full((1080, 2340, 3), 210, dtype=np.uint8)
            cv2.putText(frm, "ATTENDANCE", (860, 220), cv2.FONT_HERSHEY_SIMPLEX, 2.0, (20, 20, 20), 4)
            cv2.putText(frm, "EVENT", (960, 360), cv2.FONT_HERSHEY_SIMPLEX, 2.0, (20, 20, 20), 4)
            cv2.imwrite(str(kf_dir / "state_01.png"), frm)

            wf = {
                "video_index": 1,
                "video_file": "vid.mp4",
                "folder": "01_vid",
                "resolution": [2340, 1080],
                "active_viewport": [128, 0, 2288, 1080],
                "fps": 60.0,
                "total_frames": 60,
                "duration_sec": 1.0,
                "duration_formatted": "00:01.00",
                "distinct_states_count": 1,
                "transitions_count": 0,
                "states": [
                    {
                        "state_id": 1,
                        "screen_type": "Popup: Attendance Event",
                        "is_battle": False,
                        "start_sec": 0.0,
                        "end_sec": 1.0,
                        "duration_sec": 1.0,
                        "keyframe_sec": 0.5,
                        "keyframe_time": "00:00.50",
                        "keyframe_frame_no": 30,
                        "sharpness": 250.0,
                        "keyframe_file": "keyframes/state_01.png",
                        "visible_buttons": [],
                        "ocr_summary": ["ATTENDANCE"],
                        # Partial low-res OCR (missing "EVENT") without ocr_full_res flag
                        "ocr": [self._it("ATTENDANCE", 1050, 200, conf=0.88)],
                    }
                ],
                "transitions": [],
            }
            (vid_dir / "workflow.json").write_text(json.dumps(wf), encoding="utf-8")

            # Step A: run --reclassify-only (run_full_res_ocr=False)
            r1 = refine_existing_extraction(root, run_full_res_ocr=False)
            self.assertFalse(r1["videos"][0]["states"][0]["ocr_full_res"])

            # Step B: run --refine --resume (run_full_res_ocr=True, resume_ocr=True) -> MUST still run full-res OCR!
            r2 = refine_existing_extraction(root, run_full_res_ocr=True, resume_ocr=True)
            st_final = r2["videos"][0]["states"][0]
            self.assertTrue(st_final["ocr_full_res"])
            ocr_texts = [it["text"].upper() for it in st_final["ocr"]]
            self.assertTrue(any("EVENT" in t for t in ocr_texts), f"Expected EVENT after full-res OCR, got {ocr_texts}")


class TestByGoalBuilderAndViewer(unittest.TestCase):
    EXPECTED_SLUGS = [
        "00_common_lobby_and_popups",
        "01_giftbox_and_missions",
        "02_main_stage",
        "03_special_stage",
        "04_advent_stage",
        "05_guild_raid",
        "06_pvp_arena",
        "07_friend_battle",
        "08_gacha",
    ]

    def test_sequence_aware_goal_assignment_contextual_states(self) -> None:
        from build_by_goal import GOAL_SPECS, assign_video_states_and_transitions

        self.assertEqual([g["slug"] for g in GOAL_SPECS], self.EXPECTED_SLUGS)

        # Video A: Login Bonus -> Received Rewards (must stay 00) -> Mission -> Received Rewards (must be 01) -> Main Stage -> Battle HUD (02 + 00) -> Clear (02)
        vid_a = {
            "video_index": 1,
            "video_file": "a.mp4",
            "folder": "01_a",
            "states": [
                {"state_id": 1, "screen_type": "Popup: Login / Event Bonus", "ocr_summary": ["Bonus"]},
                {"state_id": 2, "screen_type": "Popup: Received Rewards", "ocr_summary": ["Ruby(+50)"]},
                {"state_id": 3, "screen_type": "Popup: Comeback / Event Mission", "ocr_summary": ["GET"]},
                {"state_id": 4, "screen_type": "Popup: Received Rewards", "ocr_summary": ["You got rewards."]},
                {"state_id": 5, "screen_type": "Lobby / Home Screen", "ocr_summary": ["MAIN STAGE"]},
                {"state_id": 6, "screen_type": "Main Stage Map", "ocr_summary": ["MAIN STAGE"]},
                {"state_id": 7, "screen_type": "Battle Gameplay HUD", "ocr_summary": ["AUTO", "x2"]},
                {"state_id": 8, "screen_type": "Battle Clear / Victory", "ocr_summary": ["STAGECLEAR"]},
            ],
            "transitions": [
                {"step_id": i, "from_state_id": i, "to_state_id": i + 1, "from_screen": "", "to_screen": ""}
                for i in range(1, 8)
            ],
        }
        st_map_a, tr_map_a = assign_video_states_and_transitions(vid_a)
        self.assertEqual(st_map_a[2]["primary_goal"], "00_common_lobby_and_popups")
        self.assertEqual(st_map_a[4]["primary_goal"], "01_giftbox_and_missions")
        self.assertEqual(st_map_a[7]["primary_goal"], "02_main_stage")
        self.assertIn("00_common_lobby_and_popups", st_map_a[7]["goals"])
        self.assertEqual(st_map_a[8]["primary_goal"], "02_main_stage")
        # Entry transition 5(Lobby) -> 6(Main Stage Map) belongs to 02_main_stage, NOT 00_common_lobby_and_popups
        self.assertIn("02_main_stage", tr_map_a[5])
        self.assertNotIn("00_common_lobby_and_popups", tr_map_a[5])

        # Video B: PVP Ranker Info -> Friend Battle -> PVP: No Trophy Confirm (must stay 07) -> Friend Battle Guardian -> Battle HUD (07 + 06 + 00) -> WIN (07 + 06) -> PVP Ranker Info
        vid_b = {
            "video_index": 4,
            "video_file": "b.mp4",
            "folder": "04_b",
            "states": [
                {"state_id": 1, "screen_type": "PVP Arena: Ranker Info", "ocr_summary": ["PVP"]},
                {"state_id": 2, "screen_type": "Friend Battle: Guardian Setup", "ocr_summary": ["FRIEND BATTLE"]},
                {"state_id": 3, "screen_type": "PVP: No Trophy Confirm", "ocr_summary": ["FRIEND BATTLE"]},
                {"state_id": 4, "screen_type": "Friend Battle: Guardian Setup", "ocr_summary": ["START"]},
                {"state_id": 5, "screen_type": "Battle Gameplay HUD", "ocr_summary": ["VS", "AUTO"]},
                {"state_id": 6, "screen_type": "PVP / Friend Battle Result (WIN)", "ocr_summary": ["Win"]},
                {"state_id": 7, "screen_type": "PVP Arena: Ranker Info", "ocr_summary": ["PVP"]},
            ],
            "transitions": [
                {"step_id": i, "from_state_id": i, "to_state_id": i + 1, "from_screen": "", "to_screen": ""}
                for i in range(1, 7)
            ],
        }
        st_map_b, _ = assign_video_states_and_transitions(vid_b)
        self.assertEqual(st_map_b[3]["primary_goal"], "07_friend_battle")
        self.assertEqual(st_map_b[5]["primary_goal"], "07_friend_battle")
        self.assertIn("06_pvp_arena", st_map_b[5]["goals"])
        self.assertIn("00_common_lobby_and_popups", st_map_b[5]["goals"])
        self.assertEqual(st_map_b[6]["primary_goal"], "07_friend_battle")
        self.assertIn("06_pvp_arena", st_map_b[6]["goals"])

    def test_build_by_goal_creates_9_folders_merges_gacha_cleans_stale_and_keeps_extracted_intact(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Create 2 videos (both having Gacha states with state_01.png to test multi-video collision prevention!)
            for folder in ("06_vid", "07_vid"):
                (root / "extracted" / folder / "keyframes").mkdir(parents=True)
                (root / "extracted" / folder / "before_after").mkdir(parents=True)
                (root / "extracted" / folder / "keyframes" / "state_01.png").write_bytes(f"kf1_{folder}".encode())
                (root / "extracted" / folder / "keyframes" / "state_02.png").write_bytes(f"kf2_{folder}".encode())
                (root / "extracted" / folder / "before_after" / "step_01_before.png").write_bytes(b"bef")
                (root / "extracted" / folder / "before_after" / "step_01_after.png").write_bytes(b"aft")
                (root / "extracted" / folder / "before_after" / "step_01_compare.jpg").write_bytes(b"cmp")

            (root / "cropped_templates").mkdir(parents=True)
            (root / "cropped_templates" / "btn_skip.png").write_bytes(b"crop_skip")
            (root / "cropped_templates" / "templates_index.json").write_text(
                json.dumps({
                    "total_templates": 1,
                    "templates": [{
                        "slug": "btn_skip",
                        "text": "Skip >",
                        "confidence": 0.91,
                        "source_video": "07_vid",
                        "center_2340": [2136, 987],
                        "center_1920": [1785, 987],
                        "width": 160,
                        "height": 72,
                        "file": "btn_skip.png",
                    }],
                }),
                encoding="utf-8",
            )

            sp_dir = root / "game_resources" / "unpacked_sprites" / "hd__gacha__gacha_play_ui"
            sp_dir.mkdir(parents=True)
            (sp_dir / "gacha_skip_btn.png").write_bytes(b"rgba_skip")
            st_dir = root / "game_resources" / "unpacked_sprites" / "_standalone"
            st_dir.mkdir(parents=True)
            (st_dir / "gachapanel__com_btn_purple.png").write_bytes(b"rgba_purple")
            (root / "game_resources" / "catalog.json").write_text(
                json.dumps({
                    "total_unpacked_sprites": 2,
                    "standalone_sprites": [{
                        "source": "gachapanel/com_btn_purple.png",
                        "width": 180,
                        "height": 64,
                        "rel_path": "unpacked_sprites/_standalone/gachapanel__com_btn_purple.png",
                    }],
                    "atlases": [{
                        "atlas": "hd/gacha/gacha_play_ui",
                        "slug": "hd__gacha__gacha_play_ui",
                        "sprites": [{
                            "name": "gacha_skip_btn.png",
                            "width": 140,
                            "height": 54,
                            "rel_path": "unpacked_sprites/hd__gacha__gacha_play_ui/gacha_skip_btn.png",
                        }],
                    }],
                }),
                encoding="utf-8",
            )

            # Seed stale file inside by_goal/08_gacha/keyframes to ensure regeneration purges stale artifacts
            stale_kf = root / "by_goal" / "08_gacha" / "keyframes" / "stale_old.png"
            stale_kf.parent.mkdir(parents=True)
            stale_kf.write_bytes(b"stale")

            def _make_vid(idx: int, folder: str, s1_type: str, s2_type: str) -> dict:
                return {
                    "video_index": idx,
                    "video_file": f"{folder}.mp4",
                    "folder": folder,
                    "resolution": [2340, 1080],
                    "active_viewport": [128, 0, 2288, 1080],
                    "fps": 60.0,
                    "total_frames": 120,
                    "duration_sec": 2.0,
                    "duration_formatted": "00:02.00",
                    "distinct_states_count": 2,
                    "transitions_count": 1,
                    "states": [
                        {
                            "state_id": 1,
                            "screen_type": s1_type,
                            "keyframe_time": "00:00.50",
                            "duration_sec": 1.0,
                            "sharpness": 300.0,
                            "keyframe_file": "keyframes/state_01.png",
                            "visible_buttons": ["RANGERS (1639,169)"],
                            "ocr_summary": ["GACHA"],
                        },
                        {
                            "state_id": 2,
                            "screen_type": s2_type,
                            "keyframe_time": "00:01.50",
                            "duration_sec": 1.0,
                            "sharpness": 310.0,
                            "keyframe_file": "keyframes/state_02.png",
                            "visible_buttons": ["Skip > (2136,987)"],
                            "ocr_summary": ["Skip >"],
                        },
                    ],
                    "transitions": [
                        {
                            "step_id": 1,
                            "from_state_id": 1,
                            "to_state_id": 2,
                            "transition_kind": "SCENE_CHANGE",
                            "before_time": "00:00.80",
                            "after_time": "00:01.20",
                            "from_screen": s1_type,
                            "to_screen": s2_type,
                            "action_description": "Summon Gacha",
                            "changed_center_2340": [2136, 987],
                            "changed_center_1920": [1785, 987],
                            "before_file": "before_after/step_01_before.png",
                            "after_file": "before_after/step_01_after.png",
                            "compare_file": "before_after/step_01_compare.jpg",
                        }
                    ],
                }

            manifest = {
                "video_count": 2,
                "total_distinct_states": 4,
                "total_before_after_transitions": 2,
                "videos": [
                    _make_vid(6, "06_vid", "Gacha Menu", "Gacha Menu (Gear)"),
                    _make_vid(7, "07_vid", "Popup: Gacha Confirm (Play Gacha?)", "Gacha: Summon Animation"),
                ],
            }
            (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

            build_all(root)

            # 1. All 9 goal folders must exist with FLOW.md, goal_workflow.json, keyframes/, before_after/, templates/
            for slug in self.EXPECTED_SLUGS:
                gdir = root / "by_goal" / slug
                self.assertTrue((gdir / "FLOW.md").exists(), f"Missing FLOW.md in {slug}")
                self.assertTrue((gdir / "goal_workflow.json").exists(), f"Missing goal_workflow.json in {slug}")
                self.assertTrue((gdir / "keyframes").is_dir())
                self.assertTrue((gdir / "before_after").is_dir())
                self.assertTrue((gdir / "templates" / "templates_manifest.json").exists())

            # 2. Stale file purged; Video 06 + Video 07 merged without collision in 08_gacha
            gacha_dir = root / "by_goal" / "08_gacha"
            self.assertFalse(stale_kf.exists())
            self.assertEqual((gacha_dir / "keyframes" / "v06_state_01.png").read_bytes(), b"kf1_06_vid")
            self.assertEqual((gacha_dir / "keyframes" / "v07_state_01.png").read_bytes(), b"kf1_07_vid")
            self.assertTrue((gacha_dir / "before_after" / "v06_step_01_before.png").exists())
            self.assertTrue((gacha_dir / "before_after" / "v07_step_01_compare.jpg").exists())
            self.assertTrue((gacha_dir / "templates" / "cropped" / "btn_skip.png").exists())
            self.assertTrue(
                (gacha_dir / "templates" / "sprites" / "hd__gacha__gacha_play_ui" / "gacha_skip_btn.png").exists()
            )
            self.assertTrue(
                (gacha_dir / "templates" / "sprites" / "_standalone" / "gachapanel__com_btn_purple.png").exists()
            )

            # 3. Mutating a file inside by_goal must NOT mutate extracted/ (true byte isolation)
            (gacha_dir / "keyframes" / "v06_state_01.png").write_bytes(b"mutated_copy")
            self.assertEqual(
                (root / "extracted" / "06_vid" / "keyframes" / "state_01.png").read_bytes(),
                b"kf1_06_vid",
            )

            # 4. Master docs & INDEX_VIEWER.html contain by_goal filter mode and valid escaping
            self.assertTrue((root / "by_goal" / "README.md").exists())
            self.assertTrue((root / "by_goal" / "goals_manifest.json").exists())
            self.assertTrue((root / "ALUR_PER_TUJUAN_BY_GOAL.md").exists())
            viewer_html = (root / "INDEX_VIEWER.html").read_text(encoding="utf-8")
            self.assertIn("08_gacha", viewer_html)
            self.assertIn("by_goal/08_gacha/keyframes/v06_state_01.png", viewer_html)
            self.assertEqual(viewer_html.lower().count("</script>"), 1)


class TestCoverageAuditMetadata(unittest.TestCase):
    def test_goals_carry_honest_coverage_and_quality_flags(self) -> None:
        from build_by_goal import GOAL_SPECS, build_by_goal_structure

        for spec in GOAL_SPECS:
            self.assertIn(spec["coverage_status"], ("sebagian", "belum lengkap"))
            self.assertTrue(spec["known_gaps"])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "cropped_templates").mkdir(parents=True)
            (root / "cropped_templates" / "btn_x2.png").write_bytes(b"x2")
            (root / "cropped_templates" / "templates_index.json").write_text(
                json.dumps({"templates": [{
                    "slug": "btn_x2", "text": "x2", "confidence": 0.556,
                    "file": "btn_x2.png",
                }]}),
                encoding="utf-8",
            )
            state = {
                "screen_type": "Gacha Menu",
                "keyframe_time": "00:00.50",
                "duration_sec": 1.0,
                "visible_buttons": [],
                "ocr_summary": ["GACHA"],
            }
            manifest = {"videos": [{
                "video_index": 6, "video_file": "g.mp4", "folder": "06_g",
                "states": [
                    {**state, "state_id": 1, "keyframe_file": "keyframes/state_01.png"},
                    {**state, "state_id": 2, "keyframe_file": "keyframes/state_02.png"},
                ],
                "transitions": [{
                    "step_id": 1, "from_state_id": 1, "to_state_id": 2,
                    "from_screen": "Gacha Menu", "to_screen": "Gacha Menu",
                    "action_description": "Perubahan panel / scroll pada [Gacha Menu]",
                    "before_file": "before_after/step_01_before.png",
                    "after_file": "before_after/step_01_after.png",
                    "compare_file": "before_after/step_01_compare.jpg",
                }],
            }]}
            summary = build_by_goal_structure(root, manifest)
            gacha = next(
                g for g in summary["goal_workflows"] if g["slug"] == "08_gacha"
            )
            self.assertEqual(gacha["counts"]["unique_states"], 1)
            self.assertEqual(gacha["counts"]["duplicate_states"], 1)
            self.assertEqual(
                gacha["counts"]["transitions_action_unidentified"], 1
            )
            self.assertFalse(gacha["transitions"][0]["action_identified"])
            self.assertIn("tidak teridentifikasi", gacha["transitions"][0]["derived_action"])
            common = next(
                g for g in summary["goal_workflows"]
                if g["slug"] == "00_common_lobby_and_popups"
            )
            x2 = next(
                t for t in common["templates"]["cropped_templates"]
                if t["file"] == "btn_x2.png"
            )
            self.assertEqual(x2["quality"], "perlu-ukur-ulang")
            flow = (root / "by_goal" / "08_gacha" / "FLOW.md").read_text(
                encoding="utf-8"
            )
            self.assertIn("Status cakupan", flow)
            self.assertIn("bukan titik tap", flow)
            self.assertIn("PNG tidak ada di clone", flow)


if __name__ == "__main__":
    unittest.main(verbosity=2)
