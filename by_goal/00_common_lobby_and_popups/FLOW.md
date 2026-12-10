# Common — Lobby, Popups & Battle HUD Umum (`00_common_lobby_and_popups`)

Lobby/Home Screen, Quick Menu, popup login/attendance/notice, loading, dan HUD battle umum (AUTO/x2) yang dipakai semua fitur.

- **Status cakupan: sebagian** — Tidak ada login guest/terms/nickname/tap-to-start, loading hanya 1 state, tidak ada network error / insufficient resource, kalender 7D belum terverifikasi (attendance hanya 2 state).
- **States:** `76` (primary: `69`, unik layar+OCR: `56`, duplikat: `20`)
- **Transisi Sebelum -> Sesudah:** `55`
- **Cropped templates:** `12` di `templates/cropped/`
- **Sprite RGBA resmi:** `488` di `templates/sprites/`
- **Sumber video:** `01_screen-20261210-070210`, `02_screen-20261210-070442`, `03_screen-20261210-070939`, `04_screen-20261210-071247`, `05_screen-20261210-071531`, `06_screen-20261210-071903`

> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil `git clone` file itu bisa tidak ada (`asset_available: false` di `goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, dan sprite tetap tersedia. Di disk lokal, jalankan ulang `python tools/build_by_goal.py` untuk menyalin PNG-nya.

---

## States

| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |
|---|---|---|---|---|---|
| V01 S01 | `00:01.44` | **Popup: Attendance Event** | `00_common_lobby_and_popups` | [`v01_state_01_00m01s44_popup_attendance_event.png`](keyframes/v01_state_01_00m01s44_popup_attendance_event.png) | ATTENDANCE · EVENT · MARO · 04 · 05 · 20 |
| V01 S02 | `00:07.56` | **Popup: Login / Event Bonus** | `00_common_lobby_and_popups` | [`v01_state_02_00m07s56_popup_login_event_bonus.png`](keyframes/v01_state_02_00m07s56_popup_login_event_bonus.png) | max · 80 · 50,497,956 · LEVEL · EVENT · 28 |
| V01 S03 | `00:10.18` | **Popup: Login / Event Bonus** | `00_common_lobby_and_popups` | [`v01_state_03_00m10s18_popup_login_event_bonus.png`](keyframes/v01_state_03_00m10s18_popup_login_event_bonus.png) | 322 · max · 80 · 50.497.956 · LEVEL · EVENT |
| V01 S04 | `00:11.53` | **Popup: Received Rewards** | `00_common_lobby_and_popups` | [`v01_state_04_00m11s53_popup_received_rewards.png`](keyframes/v01_state_04_00m11s53_popup_received_rewards.png) | Received rewards · All Might Ticket(+10) · Check the gift box. · OK |
| V01 S05 | `00:14.14` | **Popup: Login / Event Bonus** | `00_common_lobby_and_popups` | [`v01_state_05_00m14s14_popup_login_event_bonus.png`](keyframes/v01_state_05_00m14s14_popup_login_event_bonus.png) | 322 · 80 · 50,497,956 · LEVEL · EVENT · 28 |
| V01 S06 | `00:17.65` | **Popup: Received Rewards** | `00_common_lobby_and_popups` | [`v01_state_06_00m17s65_popup_received_rewards.png`](keyframes/v01_state_06_00m17s65_popup_received_rewards.png) | Received rewards · All Might Ticket(+5) · Check the gift box. · OK |
| V01 S07 | `00:20.44` | **Popup: Received Rewards** | `00_common_lobby_and_popups` | [`v01_state_07_00m20s44_popup_received_rewards.png`](keyframes/v01_state_07_00m20s44_popup_received_rewards.png) | Received rewards · Ruby(+50) · Check the gift box. · OK |
| V01 S08 | `00:22.15` | **Popup: Received Rewards** (duplikat) | `00_common_lobby_and_popups` | [`v01_state_08_00m22s15_popup_received_rewards.png`](keyframes/v01_state_08_00m22s15_popup_received_rewards.png) | Received rewards · Ruby(+50) · Check the gift box. · OK |
| V01 S09 | `00:28.91` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_09_00m28s91_popup_event_notice_banner.png`](keyframes/v01_state_09_00m28s91_popup_event_notice_banner.png) | UIMASTER · 50,497.956 · ACKDEA · RANGERS · LINE · PuzzleEvent |
| V01 S10 | `00:32.51` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_10_00m32s51_popup_event_notice_banner.png`](keyframes/v01_state_10_00m32s51_popup_event_notice_banner.png) | IMASTER · 50,497,956 · RANGERS · Rangers&Gear · Collab Login · 18d3h米 |
| V01 S11 | `00:35.30` | **Popup: Received Rewards** | `00_common_lobby_and_popups` | [`v01_state_11_00m35s30_popup_received_rewards.png`](keyframes/v01_state_11_00m35s30_popup_received_rewards.png) | Received rewards · All Might Ticket(+1) · Check the gift box. · OK |
| V01 S12 | `00:40.79` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_12_00m40s79_popup_event_notice_banner.png`](keyframes/v01_state_12_00m40s79_popup_event_notice_banner.png) | UMASTER · 50.497.956 · EVENT · 28 · ACADEMIA · MYHERO |
| V01 S13 | `00:43.50` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_13_00m43s50_popup_event_notice_banner.png`](keyframes/v01_state_13_00m43s50_popup_event_notice_banner.png) | MASTER · 50,497.956 · EVENT · EVE · 28 · ACADEMIA |
| V01 S14 | `00:44.85` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_14_00m44s85_popup_event_notice_banner.png`](keyframes/v01_state_14_00m44s85_popup_event_notice_banner.png) | 50.497.956 · IMASTER · MYHERO · LINE · ACADEMIA · RANGERS |
| V01 S15 | `00:46.47` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_15_00m46s47_popup_event_notice_banner.png`](keyframes/v01_state_15_00m46s47_popup_event_notice_banner.png) | IMASTER · 50,497.956 · PuzzleEvent · MYHERO · ACADEMIA · RANGERS |
| V01 S16 | `00:52.68` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_16_00m52s68_popup_event_notice_banner.png`](keyframes/v01_state_16_00m52s68_popup_event_notice_banner.png) | IMASTER · 50,497.956 · Rangers&Gear · MYHERO · ACADEMIA · RANGERS |
| V01 S17 | `00:53.40` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_17_00m53s40_popup_event_notice_banner.png`](keyframes/v01_state_17_00m53s40_popup_event_notice_banner.png) | UIMASTER · 50.497.956 · 3 December Collab · Rangers&Gear · 18d3h · Celebration Packages |
| V01 S18 | `00:55.20` | **Popup: Event Notice Banner** (duplikat) | `00_common_lobby_and_popups` | [`v01_state_18_00m55s20_popup_event_notice_banner.png`](keyframes/v01_state_18_00m55s20_popup_event_notice_banner.png) | UIMASTER · 50.497.956 · 3 December Collab · Rangers&Gear · 18d3h · Celebration Packages |
| V01 S19 | `00:57.45` | **Popup: Event Notice Banner** (duplikat) | `00_common_lobby_and_popups` | [`v01_state_19_00m57s45_popup_event_notice_banner.png`](keyframes/v01_state_19_00m57s45_popup_event_notice_banner.png) | MASTER · 50,497.956 · EVENT · ACXBER · EVE · 28 |
| V01 S20 | `01:00.43` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_20_01m00s43_popup_event_notice_banner.png`](keyframes/v01_state_20_01m00s43_popup_event_notice_banner.png) | IMASTER · 50,497,956 · EVENT · EVE · 28 · Collection Event |
| V01 S21 | `01:01.78` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_21_01m01s78_popup_event_notice_banner.png`](keyframes/v01_state_21_01m01s78_popup_event_notice_banner.png) | 50,497.956 · December Event Package · Collection Event · 18d3h · 12/100:00.~12/3123:59(GMT+9) · 4D21:19 |
| V01 S22 | `01:03.67` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_22_01m03s67_popup_event_notice_banner.png`](keyframes/v01_state_22_01m03s67_popup_event_notice_banner.png) | 50,497,956 · ACADEMA · 28 · RANGERS · eeEventGacha · 18d3h |
| V01 S23 | `01:05.92` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_23_01m05s92_popup_event_notice_banner.png`](keyframes/v01_state_23_01m05s92_popup_event_notice_banner.png) | 50,497.956 · ACADEMIA · 28 · RANGERS · LINE · eeEventGacha |
| V01 S24 | `01:07.54` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_24_01m07s54_popup_event_notice_banner.png`](keyframes/v01_state_24_01m07s54_popup_event_notice_banner.png) | MASTER · 50,497,956 · EVENT · 28 · 9-Star GearUpdate Celebration · DPuzzle Event |
| V01 S25 | `01:09.70` | **Popup: Event Notice Banner** | `00_common_lobby_and_popups` | [`v01_state_25_01m09s70_popup_event_notice_banner.png`](keyframes/v01_state_25_01m09s70_popup_event_notice_banner.png) | IMASTER · 50,497.956 · EVENT · 28 · 9-Star Gear Update Celebration · DPuzzle Event |
| V01 S26 | `01:10.51` | **Popup: Event Notice Banner** (duplikat) | `00_common_lobby_and_popups` | [`v01_state_26_01m10s51_popup_event_notice_banner.png`](keyframes/v01_state_26_01m10s51_popup_event_notice_banner.png) | MASTER · 50,497,956 · EVENT · 28 · 9-Star GearUpdate Celebration · DPuzzleEvent |
| V01 S29 | `01:17.63` | **Popup: In-Game News / Notice Board** | `00_common_lobby_and_popups` | [`v01_state_29_01m17s63_popup_in_game_news_notice_board.png`](keyframes/v01_state_29_01m17s63_popup_in_game_news_notice_board.png) | NEWS · NOTICE · SCHEDULE · 28 · ATTEND · 28 |
| V01 S30 | `01:27.71` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v01_state_30_01m27s71_lobby_home_screen.png`](keyframes/v01_state_30_01m27s71_lobby_home_screen.png) | .322/85 · 80 · 50,497,956 · EVENT · 28 · NEWS |
| V01 S31 | `01:31.94` | **Popup: Attendance Event** | `00_common_lobby_and_popups` | [`v01_state_31_01m31s94_popup_attendance_event.png`](keyframes/v01_state_31_01m31s94_popup_attendance_event.png) | 50,497.956 · COMEBACK · ATTEND · MISSION · Attendance check!Get 28 daysof comeback rewardsright here! · 02 |
| V01 S38 | `02:01.21` | **Overlay: Quick Menu Dropdown** | `00_common_lobby_and_popups` | [`v01_state_38_02m01s21_overlay_quick_menu_dropdown.png`](keyframes/v01_state_38_02m01s21_overlay_quick_menu_dropdown.png) | SPECIAL STAGE · .322 · 80 · 50,497,956 · EVENT · ADVENT |
| V01 S39 | `02:03.01` | **Overlay: Quick Menu Dropdown** (duplikat) | `00_common_lobby_and_popups` | [`v01_state_39_02m03s01_overlay_quick_menu_dropdown.png`](keyframes/v01_state_39_02m03s01_overlay_quick_menu_dropdown.png) | SPECIAL STAGE · .322 · 80 · 50,497,956 · EVENT · ADVENT |
| V01 S40 | `02:05.62` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v01_state_40_02m05s62_lobby_home_screen.png`](keyframes/v01_state_40_02m05s62_lobby_home_screen.png) | 322/ · 80 · 50,497,956 · EVENT · 28 · NEWS |
| V01 S41 | `02:06.70` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v01_state_41_02m06s70_lobby_home_screen.png`](keyframes/v01_state_41_02m06s70_lobby_home_screen.png) | .322 · 80 · 50,497,956 · EVENT · 28 · NEWS |
| V01 S53 | `02:47.68` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v01_state_53_02m47s68_lobby_home_screen.png`](keyframes/v01_state_53_02m47s68_lobby_home_screen.png) | 322 · 80 · 50,497,956 · EVENT · 28 · NEWS |
| V01 S55 | `02:50.20` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v01_state_55_02m50s20_lobby_home_screen.png`](keyframes/v01_state_55_02m50s20_lobby_home_screen.png) | 322 · 80 · 50,497,956 · EVENT · 28 · NEWS |
| V01 S61 | `03:05.69` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v01_state_61_03m05s69_lobby_home_screen.png`](keyframes/v01_state_61_03m05s69_lobby_home_screen.png) | .322 · 130 · 50,497,956 · EVENT · 28 · NEWS |
| V01 S62 | `03:10.28` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v01_state_62_03m10s28_lobby_home_screen.png`](keyframes/v01_state_62_03m10s28_lobby_home_screen.png) | 322/ · 130 · 50,497,956 · EVENT · 28 · NEWS |
| V01 S63 | `03:13.16` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v01_state_63_03m13s16_lobby_home_screen.png`](keyframes/v01_state_63_03m13s16_lobby_home_screen.png) | .322 · 130 · 50,497,956 · EVENT · 28 · NEWS |
| V01 S64 | `03:25.59` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v01_state_64_03m25s59_lobby_home_screen.png`](keyframes/v01_state_64_03m25s59_lobby_home_screen.png) | 322/ · 130 · 50,497,956 · EVENT · 28 · NEWS |
| V02 S01 | `00:03.86` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v02_state_01_00m03s86_lobby_home_screen.png`](keyframes/v02_state_01_00m03s86_lobby_home_screen.png) | .322 · 130 · 50,497,956 · EVENT · 28 · NEWS |
| V02 S15 | `01:01.19` | **Battle Gameplay HUD** | `02_main_stage` | [`v02_state_15_01m01s19_battle_gameplay_hud.png`](keyframes/v02_state_15_01m01s19_battle_gameplay_hud.png) | 72500/2500 · AUTO · 100% · X2 · Tap Rangers to dispatch them. · Lv.1 |
| V02 S16 | `01:04.53` | **Battle Gameplay HUD** | `02_main_stage` | [`v02_state_16_01m04s53_battle_gameplay_hud.png`](keyframes/v02_state_16_01m04s53_battle_gameplay_hud.png) | 72317/2500 · AUTO · 100% · x2 · Lv.1 · MISSILE |
| V02 S23 | `01:54.97` | **Overlay: Quick Menu Dropdown** | `00_common_lobby_and_popups` | [`v02_state_23_01m54s97_overlay_quick_menu_dropdown.png`](keyframes/v02_state_23_01m54s97_overlay_quick_menu_dropdown.png) | MAIN STAGE · 1.321/85 · 100% · 130 · 50,503,236 · EVENT |
| V02 S24 | `01:56.74` | **Overlay: Quick Menu Dropdown** (duplikat) | `00_common_lobby_and_popups` | [`v02_state_24_01m56s74_overlay_quick_menu_dropdown.png`](keyframes/v02_state_24_01m56s74_overlay_quick_menu_dropdown.png) | MAIN STAGE · 1.321/85 · 100% · 130 · 50,503,236 · EVENT |
| V03 S01 | `00:08.67` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v03_state_01_00m08s67_lobby_home_screen.png`](keyframes/v03_state_01_00m08s67_lobby_home_screen.png) | 130 · 50,503,236 · EVENT · 28 · NEWS · BOOSTER |
| V03 S02 | `00:11.00` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v03_state_02_00m11s00_lobby_home_screen.png`](keyframes/v03_state_02_00m11s00_lobby_home_screen.png) | 321/ · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V03 S03 | `00:12.16` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v03_state_03_00m12s16_lobby_home_screen.png`](keyframes/v03_state_03_00m12s16_lobby_home_screen.png) | .3217 · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V03 S04 | `00:17.02` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v03_state_04_00m17s02_lobby_home_screen.png`](keyframes/v03_state_04_00m17s02_lobby_home_screen.png) | 1.321/ · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V03 S05 | `00:18.08` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v03_state_05_00m18s08_lobby_home_screen.png`](keyframes/v03_state_05_00m18s08_lobby_home_screen.png) | 1.321/85 · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V03 S06 | `00:20.51` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v03_state_06_00m20s51_lobby_home_screen.png`](keyframes/v03_state_06_00m20s51_lobby_home_screen.png) | 1.321/ · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V03 S07 | `00:21.99` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v03_state_07_00m21s99_lobby_home_screen.png`](keyframes/v03_state_07_00m21s99_lobby_home_screen.png) | 1.321/ · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V03 S08 | `00:23.68` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v03_state_08_00m23s68_lobby_home_screen.png`](keyframes/v03_state_08_00m23s68_lobby_home_screen.png) | 1.321/ · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V03 S09 | `00:25.06` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v03_state_09_00m25s06_lobby_home_screen.png`](keyframes/v03_state_09_00m25s06_lobby_home_screen.png) | 1.321/ · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V03 S10 | `00:26.64` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v03_state_10_00m26s64_lobby_home_screen.png`](keyframes/v03_state_10_00m26s64_lobby_home_screen.png) | 1.321/ · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V03 S11 | `00:30.45` | **Tutorial / NPC Dialog** | `00_common_lobby_and_popups` | [`v03_state_11_00m30s45_tutorial_npc_dialog.png`](keyframes/v03_state_11_00m30s45_tutorial_npc_dialog.png) | Itlooks like we need other's help protecting · the Yellow Stone, the power of the universe. |
| V03 S12 | `00:32.57` | **Tutorial / NPC Dialog** | `00_common_lobby_and_popups` | [`v03_state_12_00m32s57_tutorial_npc_dialog.png`](keyframes/v03_state_12_00m32s57_tutorial_npc_dialog.png) | Iwashopingforthisprojecttostaysealed · permanently...We cannot delay it · any longer. We have to get stronger  |
| V03 S16 | `00:43.03` | **Loading Overlay** | `00_common_lobby_and_popups` | [`v03_state_16_00m43s03_loading_overlay.png`](keyframes/v03_state_16_00m43s03_loading_overlay.png) | - |
| V03 S36 | `02:39.13` | **Battle Gameplay HUD** | `05_guild_raid` | [`v03_state_36_02m39s13_battle_gameplay_hud.png`](keyframes/v03_state_36_02m39s13_battle_gameplay_hud.png) | 1558/2500 · 37% · AUTO · ★★ · ★★ · TIMELEFT |
| V03 S51 | `04:24.33` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v03_state_51_04m24s33_lobby_home_screen.png`](keyframes/v03_state_51_04m24s33_lobby_home_screen.png) | 1.321/ · 130 · EVENT · 28 · NEWS · Rangers&Gear |
| V04 S01 | `00:08.44` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v04_state_01_00m08s44_lobby_home_screen.png`](keyframes/v04_state_01_00m08s44_lobby_home_screen.png) | 1.321 · 130 · EVENT · 28 · BUFF · Puzzle Event |
| V04 S02 | `00:12.91` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v04_state_02_00m12s91_lobby_home_screen.png`](keyframes/v04_state_02_00m12s91_lobby_home_screen.png) | 1.321/ · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V04 S03 | `00:16.14` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v04_state_03_00m16s14_lobby_home_screen.png`](keyframes/v04_state_03_00m16s14_lobby_home_screen.png) | 1321 · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V04 S04 | `00:17.60` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v04_state_04_00m17s60_lobby_home_screen.png`](keyframes/v04_state_04_00m17s60_lobby_home_screen.png) | 1.321 · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V04 S05 | `00:18.74` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v04_state_05_00m18s74_lobby_home_screen.png`](keyframes/v04_state_05_00m18s74_lobby_home_screen.png) | 1.321/ · 130 · 50,503,236 · EVENT · 28 · NEWS |
| V04 S24 | `01:34.66` | **Battle Gameplay HUD** | `07_friend_battle` | [`v04_state_24_01m34s66_battle_gameplay_hud.png`](keyframes/v04_state_24_01m34s66_battle_gameplay_hud.png) | 609aa5d2 · 28 · VS · LV.40JAMES · 1388/2800 · AUTO |
| V04 S25 | `01:38.51` | **Battle Gameplay HUD** (duplikat) | `07_friend_battle` | [`v04_state_25_01m38s51_battle_gameplay_hud.png`](keyframes/v04_state_25_01m38s51_battle_gameplay_hud.png) | 609aa5d2 · 28 · VS · LVv.40JAMES · 185/2950 · AUTO |
| V05 S01 | `00:13.69` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v05_state_01_00m13s69_lobby_home_screen.png`](keyframes/v05_state_01_00m13s69_lobby_home_screen.png) | 1.321/85 · 140 · 50,503,236 · EVENT · Free Event Gacha · 18d3h |
| V05 S02 | `00:20.13` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v05_state_02_00m20s13_lobby_home_screen.png`](keyframes/v05_state_02_00m20s13_lobby_home_screen.png) | 321 · 140 · 50,503,236 · EVENT · 28 · NEWS |
| V05 S03 | `00:21.15` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v05_state_03_00m21s15_lobby_home_screen.png`](keyframes/v05_state_03_00m21s15_lobby_home_screen.png) | 1321 · 140 · 50,503,236 · EVENT · 28 · NEWS |
| V05 S04 | `00:22.69` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v05_state_04_00m22s69_lobby_home_screen.png`](keyframes/v05_state_04_00m22s69_lobby_home_screen.png) | 1.321 · 140 · 50,503,236 · EVENT · 28 · NEWS |
| V05 S05 | `00:24.32` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v05_state_05_00m24s32_lobby_home_screen.png`](keyframes/v05_state_05_00m24s32_lobby_home_screen.png) | 1.321 · 140 · 50,503,236 · EVENT · 28 · NEWS |
| V05 S06 | `00:26.47` | **Lobby / Home Screen** (duplikat) | `00_common_lobby_and_popups` | [`v05_state_06_00m26s47_lobby_home_screen.png`](keyframes/v05_state_06_00m26s47_lobby_home_screen.png) | 1.321 · 140 · 50,503,236 · EVENT · 28 · NEWS |
| V05 S07 | `00:27.18` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v05_state_07_00m27s18_lobby_home_screen.png`](keyframes/v05_state_07_00m27s18_lobby_home_screen.png) | 1.321/ · 140 · 50,503,236 · EVENT · 28 · NEWS |
| V05 S23 | `01:32.28` | **Battle Gameplay HUD** | `04_advent_stage` | [`v05_state_23_01m32s28_battle_gameplay_hud.png`](keyframes/v05_state_23_01m32s28_battle_gameplay_hud.png) | 100% · 71366/2800 · AUTO · 100% · Lv.3 · MISSILE |
| V05 S24 | `01:34.84` | **Battle Gameplay HUD** | `04_advent_stage` | [`v05_state_24_01m34s84_battle_gameplay_hud.png`](keyframes/v05_state_24_01m34s84_battle_gameplay_hud.png) | 100% · 516/2950 · AUTO · 100 % · Lv.4 · MISSILE |
| V06 S01 | `00:00.30` | **Lobby / Home Screen** | `00_common_lobby_and_popups` | [`v06_state_01_00m00s30_lobby_home_screen.png`](keyframes/v06_state_01_00m00s30_lobby_home_screen.png) | 140 · 436 · EVENT · 28 · NEWS · Collection Event |

---

## Transisi Sebelum -> Sesudah

> `changed_center_*` adalah pusat area piksel yang berubah, **bukan titik tap** yang terverifikasi.

1. **V01 Step 01** `[00:06.39 -> 00:07.56]` (SCENE_CHANGE) — Navigasi / aksi dari [Popup: Attendance Event] -> [Popup: Login / Event Bonus]  
   - [`Sebelum`](before_after/v01_step_01_00m06s39_before.png) · [`Sesudah`](before_after/v01_step_01_00m07s56_after.png) · [`Kartu Perbandingan`](before_after/v01_step_01_compare.jpg)
2. **V01 Step 02** `[00:09.64 -> 00:10.18]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Login / Event Bonus]  
   - [`Sebelum`](before_after/v01_step_02_00m09s64_before.png) · [`Sesudah`](before_after/v01_step_02_00m10s18_after.png) · [`Kartu Perbandingan`](before_after/v01_step_02_compare.jpg)
3. **V01 Step 03** `[00:10.09 -> 00:10.81]` (POPUP_OPEN) — Popup terbuka: [Popup: Login / Event Bonus] -> [Popup: Received Rewards]  
   - [`Sebelum`](before_after/v01_step_03_00m10s09_before.png) · [`Sesudah`](before_after/v01_step_03_00m10s81_after.png) · [`Kartu Perbandingan`](before_after/v01_step_03_compare.jpg)
4. **V01 Step 04** `[00:12.70 -> 00:13.42]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Login / Event Bonus]  
   - [`Sebelum`](before_after/v01_step_04_00m12s70_before.png) · [`Sesudah`](before_after/v01_step_04_00m13s42_after.png) · [`Kartu Perbandingan`](before_after/v01_step_04_compare.jpg)
5. **V01 Step 05** `[00:15.40 -> 00:16.57]` (POPUP_OPEN) — Popup terbuka: [Popup: Login / Event Bonus] -> [Popup: Received Rewards]  
   - [`Sebelum`](before_after/v01_step_05_00m15s40_before.png) · [`Sesudah`](before_after/v01_step_05_00m16s57_after.png) · [`Kartu Perbandingan`](before_after/v01_step_05_compare.jpg)
6. **V01 Step 06** `[00:17.92 -> 00:19.00]` (POPUP_CLOSE) — Dismiss lapisan popup pada [Popup: Received Rewards]  
   - [`Sebelum`](before_after/v01_step_06_00m17s92_before.png) · [`Sesudah`](before_after/v01_step_06_00m19s00_after.png) · [`Kartu Perbandingan`](before_after/v01_step_06_compare.jpg)
7. **V01 Step 07** `[00:20.44 -> 00:21.61]` (POPUP_OPEN) — Popup / dialog baru muncul pada [Popup: Received Rewards]  
   - [`Sebelum`](before_after/v01_step_07_00m20s44_before.png) · [`Sesudah`](before_after/v01_step_07_00m21s61_after.png) · [`Kartu Perbandingan`](before_after/v01_step_07_compare.jpg)
8. **V01 Step 08** `[00:24.31 -> 00:25.57]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Event Notice Banner]  
   - [`Sebelum`](before_after/v01_step_08_00m24s31_before.png) · [`Sesudah`](before_after/v01_step_08_00m25s57_after.png) · [`Kartu Perbandingan`](before_after/v01_step_08_compare.jpg)
9. **V01 Step 09** `[00:29.27 -> 00:30.98]` (SCENE_CHANGE) — Popup: Event Notice Banner -> Popup: Event Notice Banner (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_09_00m29s27_before.png) · [`Sesudah`](before_after/v01_step_09_00m30s98_after.png) · [`Kartu Perbandingan`](before_after/v01_step_09_compare.jpg)
10. **V01 Step 10** `[00:33.50 -> 00:34.67]` (SCENE_CHANGE) — Navigasi / aksi dari [Popup: Event Notice Banner] -> [Popup: Received Rewards]  
   - [`Sebelum`](before_after/v01_step_10_00m33s50_before.png) · [`Sesudah`](before_after/v01_step_10_00m34s67_after.png) · [`Kartu Perbandingan`](before_after/v01_step_10_compare.jpg)
11. **V01 Step 11** `[00:35.66 -> 00:36.83]` (SCENE_CHANGE) — Navigasi / aksi dari [Popup: Received Rewards] -> [Popup: Event Notice Banner]  
   - [`Sebelum`](before_after/v01_step_11_00m35s66_before.png) · [`Sesudah`](before_after/v01_step_11_00m36s83_after.png) · [`Kartu Perbandingan`](before_after/v01_step_11_compare.jpg)
12. **V01 Step 12** `[00:40.79 -> 00:41.78]` (BUTTON_OR_TOGGLE) — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - [`Sebelum`](before_after/v01_step_12_00m40s79_before.png) · [`Sesudah`](before_after/v01_step_12_00m41s78_after.png) · [`Kartu Perbandingan`](before_after/v01_step_12_compare.jpg)
13. **V01 Step 13** `[00:43.50 -> 00:44.76]` (SCENE_CHANGE) — Popup: Event Notice Banner -> Popup: Event Notice Banner (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_13_00m43s50_before.png) · [`Sesudah`](before_after/v01_step_13_00m44s76_after.png) · [`Kartu Perbandingan`](before_after/v01_step_13_compare.jpg)
14. **V01 Step 14** `[00:44.85 -> 00:46.02]` (SCENE_CHANGE) — Popup: Event Notice Banner -> Popup: Event Notice Banner (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_14_00m44s85_before.png) · [`Sesudah`](before_after/v01_step_14_00m46s02_after.png) · [`Kartu Perbandingan`](before_after/v01_step_14_compare.jpg)
15. **V01 Step 15** `[00:49.08 -> 00:49.71]` (BUTTON_OR_TOGGLE) — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - [`Sebelum`](before_after/v01_step_15_00m49s08_before.png) · [`Sesudah`](before_after/v01_step_15_00m49s71_after.png) · [`Kartu Perbandingan`](before_after/v01_step_15_compare.jpg)
16. **V01 Step 16** `[00:52.59 -> 00:53.40]` (SCENE_CHANGE) — Popup: Event Notice Banner -> Popup: Event Notice Banner (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_16_00m52s59_before.png) · [`Sesudah`](before_after/v01_step_16_00m53s40_after.png) · [`Kartu Perbandingan`](before_after/v01_step_16_compare.jpg)
17. **V01 Step 17** `[00:53.40 -> 00:54.57]` (BUTTON_OR_TOGGLE) — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - [`Sebelum`](before_after/v01_step_17_00m53s40_before.png) · [`Sesudah`](before_after/v01_step_17_00m54s57_after.png) · [`Kartu Perbandingan`](before_after/v01_step_17_compare.jpg)
18. **V01 Step 18** `[00:56.37 -> 00:57.45]` (SCENE_CHANGE) — Popup: Event Notice Banner -> Popup: Event Notice Banner (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_18_00m56s37_before.png) · [`Sesudah`](before_after/v01_step_18_00m57s45_after.png) · [`Kartu Perbandingan`](before_after/v01_step_18_compare.jpg)
19. **V01 Step 19** `[00:57.45 -> 00:58.17]` (BUTTON_OR_TOGGLE) — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - [`Sebelum`](before_after/v01_step_19_00m57s45_before.png) · [`Sesudah`](before_after/v01_step_19_00m58s17_after.png) · [`Kartu Perbandingan`](before_after/v01_step_19_compare.jpg)
20. **V01 Step 20** `[01:00.88 -> 01:01.78]` (SCENE_CHANGE) — Popup: Event Notice Banner -> Popup: Event Notice Banner (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_20_01m00s88_before.png) · [`Sesudah`](before_after/v01_step_20_01m01s78_after.png) · [`Kartu Perbandingan`](before_after/v01_step_20_compare.jpg)
21. **V01 Step 21** `[01:01.78 -> 01:02.77]` (BUTTON_OR_TOGGLE) — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - [`Sebelum`](before_after/v01_step_21_01m01s78_before.png) · [`Sesudah`](before_after/v01_step_21_01m02s77_after.png) · [`Kartu Perbandingan`](before_after/v01_step_21_compare.jpg)
22. **V01 Step 22** `[01:04.75 -> 01:05.92]` (SCENE_CHANGE) — Popup: Event Notice Banner -> Popup: Event Notice Banner (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_22_01m04s75_before.png) · [`Sesudah`](before_after/v01_step_22_01m05s92_after.png) · [`Kartu Perbandingan`](before_after/v01_step_22_compare.jpg)
23. **V01 Step 23** `[01:05.74 -> 01:06.37]` (BUTTON_OR_TOGGLE) — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - [`Sebelum`](before_after/v01_step_23_01m05s74_before.png) · [`Sesudah`](before_after/v01_step_23_01m06s37_after.png) · [`Kartu Perbandingan`](before_after/v01_step_23_compare.jpg)
24. **V01 Step 24** `[01:08.44 -> 01:09.61]` (SCENE_CHANGE) — Popup: Event Notice Banner -> Popup: Event Notice Banner (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_24_01m08s44_before.png) · [`Sesudah`](before_after/v01_step_24_01m09s61_after.png) · [`Kartu Perbandingan`](before_after/v01_step_24_compare.jpg)
25. **V01 Step 25** `[01:09.61 -> 01:10.51]` (BUTTON_OR_TOGGLE) — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - [`Sebelum`](before_after/v01_step_25_01m09s61_before.png) · [`Sesudah`](before_after/v01_step_25_01m10s51_after.png) · [`Kartu Perbandingan`](before_after/v01_step_25_compare.jpg)
26. **V01 Step 29** `[01:21.59 -> 01:25.55]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: In-Game News / Notice Board] -> lanjut ke [Lobby / Home Screen]  
   - [`Sebelum`](before_after/v01_step_29_01m21s59_before.png) · [`Sesudah`](before_after/v01_step_29_01m25s55_after.png) · [`Kartu Perbandingan`](before_after/v01_step_29_compare.jpg)
27. **V01 Step 30** `[01:28.79 -> 01:30.86]` (POPUP_OPEN) — Popup terbuka: [Lobby / Home Screen] -> [Popup: Attendance Event]  
   - [`Sebelum`](before_after/v01_step_30_01m28s79_before.png) · [`Sesudah`](before_after/v01_step_30_01m30s86_after.png) · [`Kartu Perbandingan`](before_after/v01_step_30_compare.jpg)
28. **V01 Step 38** `[02:02.11 -> 02:03.10]` (POPUP_OR_PANEL_UPDATE) — Klik konfirmasi -> loading / menunggu respons server pada [Overlay: Quick Menu Dropdown]  
   - [`Sebelum`](before_after/v01_step_38_02m02s11_before.png) · [`Sesudah`](before_after/v01_step_38_02m03s10_after.png) · [`Kartu Perbandingan`](before_after/v01_step_38_compare.jpg)
29. **V01 Step 39** `[02:04.63 -> 02:05.71]` (POPUP_CLOSE) — Tutup/dismiss popup [Overlay: Quick Menu Dropdown] -> lanjut ke [Lobby / Home Screen]  
   - [`Sebelum`](before_after/v01_step_39_02m04s63_before.png) · [`Sesudah`](before_after/v01_step_39_02m05s71_after.png) · [`Kartu Perbandingan`](before_after/v01_step_39_compare.jpg)
30. **V01 Step 40** `[02:05.62 -> 02:06.70]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_40_02m05s62_before.png) · [`Sesudah`](before_after/v01_step_40_02m06s70_after.png) · [`Kartu Perbandingan`](before_after/v01_step_40_compare.jpg)
31. **V01 Step 61** `[03:05.60 -> 03:10.19]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_61_03m05s60_before.png) · [`Sesudah`](before_after/v01_step_61_03m10s19_after.png) · [`Kartu Perbandingan`](before_after/v01_step_61_compare.jpg)
32. **V01 Step 62** `[03:12.44 -> 03:13.16]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_62_03m12s44_before.png) · [`Sesudah`](before_after/v01_step_62_03m13s16_after.png) · [`Kartu Perbandingan`](before_after/v01_step_62_compare.jpg)
33. **V01 Step 63** `[03:13.16 -> 03:25.68]` (UI_MOVEMENT) — Klik konfirmasi -> loading / menunggu respons server pada [Lobby / Home Screen]  
   - [`Sebelum`](before_after/v01_step_63_03m13s16_before.png) · [`Sesudah`](before_after/v01_step_63_03m25s68_after.png) · [`Kartu Perbandingan`](before_after/v01_step_63_compare.jpg)
34. **V02 Step 23** `[01:56.01 -> 01:56.85]` (POPUP_OR_PANEL_UPDATE) — Klik konfirmasi -> loading / menunggu respons server pada [Overlay: Quick Menu Dropdown]  
   - [`Sebelum`](before_after/v02_step_23_01m56s01_before.png) · [`Sesudah`](before_after/v02_step_23_01m56s85_after.png) · [`Kartu Perbandingan`](before_after/v02_step_23_compare.jpg)
35. **V03 Step 01** `[00:08.67 -> 00:11.00]` (SCENE_CHANGE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_01_00m08s67_before.png) · [`Sesudah`](before_after/v03_step_01_00m11s00_after.png) · [`Kartu Perbandingan`](before_after/v03_step_01_compare.jpg)
36. **V03 Step 02** `[00:11.00 -> 00:12.26]` (UI_MOVEMENT) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_02_00m11s00_before.png) · [`Sesudah`](before_after/v03_step_02_00m12s26_after.png) · [`Kartu Perbandingan`](before_after/v03_step_02_compare.jpg)
37. **V03 Step 03** `[00:12.05 -> 00:17.13]` (SCENE_CHANGE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_03_00m12s05_before.png) · [`Sesudah`](before_after/v03_step_03_00m17s13_after.png) · [`Kartu Perbandingan`](before_after/v03_step_03_compare.jpg)
38. **V03 Step 04** `[00:16.92 -> 00:18.40]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_04_00m16s92_before.png) · [`Sesudah`](before_after/v03_step_04_00m18s40_after.png) · [`Kartu Perbandingan`](before_after/v03_step_04_compare.jpg)
39. **V03 Step 05** `[00:18.82 -> 00:20.62]` (UI_MOVEMENT) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_05_00m18s82_before.png) · [`Sesudah`](before_after/v03_step_05_00m20s62_after.png) · [`Kartu Perbandingan`](before_after/v03_step_05_compare.jpg)
40. **V03 Step 06** `[00:20.51 -> 00:21.15]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_06_00m20s51_before.png) · [`Sesudah`](before_after/v03_step_06_00m21s15_after.png) · [`Kartu Perbandingan`](before_after/v03_step_06_compare.jpg)
41. **V03 Step 07** `[00:21.99 -> 00:23.68]` (UI_MOVEMENT) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_07_00m21s99_before.png) · [`Sesudah`](before_after/v03_step_07_00m23s68_after.png) · [`Kartu Perbandingan`](before_after/v03_step_07_compare.jpg)
42. **V03 Step 08** `[00:23.68 -> 00:25.06]` (UI_MOVEMENT) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_08_00m23s68_before.png) · [`Sesudah`](before_after/v03_step_08_00m25s06_after.png) · [`Kartu Perbandingan`](before_after/v03_step_08_compare.jpg)
43. **V03 Step 09** `[00:25.16 -> 00:26.64]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_09_00m25s16_before.png) · [`Sesudah`](before_after/v03_step_09_00m26s64_after.png) · [`Kartu Perbandingan`](before_after/v03_step_09_compare.jpg)
44. **V03 Step 10** `[00:26.54 -> 00:28.76]` (SCENE_CHANGE) — Navigasi / aksi dari [Lobby / Home Screen] -> [Tutorial / NPC Dialog]  
   - [`Sebelum`](before_after/v03_step_10_00m26s54_before.png) · [`Sesudah`](before_after/v03_step_10_00m28s76_after.png) · [`Kartu Perbandingan`](before_after/v03_step_10_compare.jpg)
45. **V03 Step 11** `[00:30.45 -> 00:32.57]` (POPUP_OPEN) — Popup / dialog baru muncul pada [Tutorial / NPC Dialog]  
   - [`Sebelum`](before_after/v03_step_11_00m30s45_before.png) · [`Sesudah`](before_after/v03_step_11_00m32s57_after.png) · [`Kartu Perbandingan`](before_after/v03_step_11_compare.jpg)
46. **V04 Step 01** `[00:08.33 -> 00:12.08]` (SCENE_CHANGE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_01_00m08s33_before.png) · [`Sesudah`](before_after/v04_step_01_00m12s08_after.png) · [`Kartu Perbandingan`](before_after/v04_step_01_compare.jpg)
47. **V04 Step 02** `[00:12.91 -> 00:16.14]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_02_00m12s91_before.png) · [`Sesudah`](before_after/v04_step_02_00m16s14_after.png) · [`Kartu Perbandingan`](before_after/v04_step_02_compare.jpg)
48. **V04 Step 03** `[00:16.14 -> 00:17.60]` (POPUP_OR_PANEL_UPDATE) — Klik konfirmasi -> loading / menunggu respons server pada [Lobby / Home Screen]  
   - [`Sebelum`](before_after/v04_step_03_00m16s14_before.png) · [`Sesudah`](before_after/v04_step_03_00m17s60_after.png) · [`Kartu Perbandingan`](before_after/v04_step_03_compare.jpg)
49. **V04 Step 04** `[00:17.60 -> 00:18.74]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_04_00m17s60_before.png) · [`Sesudah`](before_after/v04_step_04_00m18s74_after.png) · [`Kartu Perbandingan`](before_after/v04_step_04_compare.jpg)
50. **V05 Step 01** `[00:13.59 -> 00:19.83]` (SCENE_CHANGE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_01_00m13s59_before.png) · [`Sesudah`](before_after/v05_step_01_00m19s83_after.png) · [`Kartu Perbandingan`](before_after/v05_step_01_compare.jpg)
51. **V05 Step 02** `[00:20.13 -> 00:21.15]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_02_00m20s13_before.png) · [`Sesudah`](before_after/v05_step_02_00m21s15_after.png) · [`Kartu Perbandingan`](before_after/v05_step_02_compare.jpg)
52. **V05 Step 03** `[00:21.15 -> 00:22.79]` (UI_MOVEMENT) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_03_00m21s15_before.png) · [`Sesudah`](before_after/v05_step_03_00m22s79_after.png) · [`Kartu Perbandingan`](before_after/v05_step_03_compare.jpg)
53. **V05 Step 04** `[00:22.69 -> 00:24.12]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_04_00m22s69_before.png) · [`Sesudah`](before_after/v05_step_04_00m24s12_after.png) · [`Kartu Perbandingan`](before_after/v05_step_04_compare.jpg)
54. **V05 Step 05** `[00:24.32 -> 00:26.57]` (POPUP_OR_PANEL_UPDATE) — Lobby / Home Screen -> Lobby / Home Screen (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_05_00m24s32_before.png) · [`Sesudah`](before_after/v05_step_05_00m26s57_after.png) · [`Kartu Perbandingan`](before_after/v05_step_05_compare.jpg)
55. **V05 Step 06** `[00:26.47 -> 00:27.18]` (POPUP_OR_PANEL_UPDATE) — Klik konfirmasi -> loading / menunggu respons server pada [Lobby / Home Screen]  
   - [`Sebelum`](before_after/v05_step_06_00m26s47_before.png) · [`Sesudah`](before_after/v05_step_06_00m27s18_after.png) · [`Kartu Perbandingan`](before_after/v05_step_06_compare.jpg)

---

## Templates

- [`btn_auto.png`](templates/cropped/btn_auto.png) — `AUTO` (conf 0.795, perlu-ukur-ulang)
- [`btn_x2.png`](templates/cropped/btn_x2.png) — `x2` (conf 0.556, perlu-ukur-ulang)
- [`btn_ok.png`](templates/cropped/btn_ok.png) — `OK` (conf 0.647, perlu-ukur-ulang)
- [`btn_cancel.png`](templates/cropped/btn_cancel.png) — `CANCEL` (conf 0.853, belum-diukur-di-screenshot-nyata)
- [`btn_retry.png`](templates/cropped/btn_retry.png) — `RETRY` (conf 0.831, belum-diukur-di-screenshot-nyata)
- [`btn_shop.png`](templates/cropped/btn_shop.png) — `SHOP` (conf 0.799, perlu-ukur-ulang)
- [`chk_dont_show_today.png`](templates/cropped/chk_dont_show_today.png) — `Don't show today.` (conf 0.923, belum-diukur-di-screenshot-nyata)
- [`nav_home.png`](templates/cropped/nav_home.png) — `HOME` (conf 0.794, perlu-ukur-ulang)
- [`nav_friends.png`](templates/cropped/nav_friends.png) — `FRIENDS` (conf 0.869, belum-diukur-di-screenshot-nyata)
- [`nav_my_team.png`](templates/cropped/nav_my_team.png) — `MYTEAM` (conf 0.854, belum-diukur-di-screenshot-nyata)
- [`nav_upgrade.png`](templates/cropped/nav_upgrade.png) — `UPGRADE` (conf 0.869, belum-diukur-di-screenshot-nyata)
- [`tab_sidekick.png`](templates/cropped/tab_sidekick.png) — `SIDEKICK` (conf 0.877, belum-diukur-di-screenshot-nyata)
- Sprite atlas `hd/common/common_ui`: 50 file di [`templates/sprites/hd__common__common_ui/`](templates/sprites/hd__common__common_ui/)
- Sprite atlas `hd/common/ml_common_en.16`: 41 file di [`templates/sprites/hd__common__ml_common_en_16/`](templates/sprites/hd__common__ml_common_en_16/)
- Sprite atlas `hd/common/quick_menu`: 99 file di [`templates/sprites/hd__common__quick_menu/`](templates/sprites/hd__common__quick_menu/)
- Sprite atlas `hd/common/popup/common_popup_ui`: 53 file di [`templates/sprites/hd__common__popup__common_popup_ui/`](templates/sprites/hd__common__popup__common_popup_ui/)
- Sprite atlas `hd/common/popup/ml_common_popup_en.16`: 37 file di [`templates/sprites/hd__common__popup__ml_common_popup_en_16/`](templates/sprites/hd__common__popup__ml_common_popup_en_16/)
- Sprite atlas `common_popup_ui/common_popup_ui`: 80 file di [`templates/sprites/common_popup_ui__common_popup_ui/`](templates/sprites/common_popup_ui__common_popup_ui/)
- Sprite atlas `hd/common/balance/fx25-ruby`: 14 file di [`templates/sprites/hd__common__balance__fx25-ruby/`](templates/sprites/hd__common__balance__fx25-ruby/)
- Sprite atlas `hd/common/balance/fx26-coin`: 14 file di [`templates/sprites/hd__common__balance__fx26-coin/`](templates/sprites/hd__common__balance__fx26-coin/)
- Sprite atlas `hd/home/home_ui`: 24 file di [`templates/sprites/hd__home__home_ui/`](templates/sprites/hd__home__home_ui/)
- Sprite atlas `hd/home/main_home_ui`: 35 file di [`templates/sprites/hd__home__main_home_ui/`](templates/sprites/hd__home__main_home_ui/)
- Sprite atlas `hd/home/ml_home_en`: 11 file di [`templates/sprites/hd__home__ml_home_en/`](templates/sprites/hd__home__ml_home_en/)
- Sprite atlas `home_anim_icon/event`: 8 file di [`templates/sprites/home_anim_icon__event/`](templates/sprites/home_anim_icon__event/)
- Sprite atlas `event_attendance/event_attendance`: 5 file di [`templates/sprites/event_attendance__event_attendance/`](templates/sprites/event_attendance__event_attendance/)
- Sprite atlas `hd/battle/battle_icon`: 16 file di [`templates/sprites/hd__battle__battle_icon/`](templates/sprites/hd__battle__battle_icon/)
- [`hd__battle__auto_battle_icon.png`](templates/sprites/_standalone/hd__battle__auto_battle_icon.png) (standalone)
