# PVP Arena (`06_pvp_arena`)

PVP League Rank/Intro -> Ranker Info -> Battle -> Result (WIN).

- **Status cakupan: belum lengkap** — Hanya league intro + ranker info (13 state); belum ada battle PVP sungguhan maupun result PVP murni (battle di Video 04 adalah Friend Battle).
- **States:** `17` (primary: `13`, unik layar+OCR: `8`, duplikat: `9`)
- **Transisi Sebelum -> Sesudah:** `19`
- **Cropped templates:** `4` di `templates/cropped/`
- **Sprite RGBA resmi:** `37` di `templates/sprites/`
- **Sumber video:** `04_screen-20261210-071247`

> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil `git clone` file itu bisa tidak ada (`asset_available: false` di `goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, dan sprite tetap tersedia. Di disk lokal, jalankan ulang `python tools/build_by_goal.py` untuk menyalin PNG-nya.

---

## States

| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |
|---|---|---|---|---|---|
| V04 S06 | `00:22.70` | **PVP: League Rank / Intro** | `06_pvp_arena` | [`v04_state_06_00m22s70_pvp_league_rank_intro.png`](keyframes/v04_state_06_00m22s70_pvp_league_rank_intro.png) | PVP · 10/10 · max · 130 · 50,503,236 · 644,160 |
| V04 S07 | `00:30.10` | **PVP: League Rank / Intro** (duplikat) | `06_pvp_arena` | [`v04_state_07_00m30s10_pvp_league_rank_intro.png`](keyframes/v04_state_07_00m30s10_pvp_league_rank_intro.png) | PVP · 10/10 · max · 130 · 50,503,236 · 644,160 |
| V04 S08 | `00:32.91` | **PVP: League Rank / Intro** | `06_pvp_arena` | [`v04_state_08_00m32s91_pvp_league_rank_intro.png`](keyframes/v04_state_08_00m32s91_pvp_league_rank_intro.png) | PVP · 10/10 · ma · 130 · 50,503,236 · 644.160 |
| V04 S09 | `00:38.01` | **PVP: League Rank / Intro** (duplikat) | `06_pvp_arena` | [`v04_state_09_00m38s01_pvp_league_rank_intro.png`](keyframes/v04_state_09_00m38s01_pvp_league_rank_intro.png) | PVP · 10/10 · max · 130 · 50,503,236 · 644,160 |
| V04 S10 | `00:41.13` | **PVP: League Rank / Intro** (duplikat) | `06_pvp_arena` | [`v04_state_10_00m41s13_pvp_league_rank_intro.png`](keyframes/v04_state_10_00m41s13_pvp_league_rank_intro.png) | PVP · 10/10 · max · 130 · 50,503,236 · 644.160 |
| V04 S11 | `00:48.22` | **PVP: League Rank / Intro** (duplikat) | `06_pvp_arena` | [`v04_state_11_00m48s22_pvp_league_rank_intro.png`](keyframes/v04_state_11_00m48s22_pvp_league_rank_intro.png) | PVP · 10/10 · max · 140 · 50,503,236 · 644,160 |
| V04 S12 | `00:50.71` | **PVP: League Rank / Intro** (duplikat) | `06_pvp_arena` | [`v04_state_12_00m50s71_pvp_league_rank_intro.png`](keyframes/v04_state_12_00m50s71_pvp_league_rank_intro.png) | PVP · 10/10 · max · 140 · 50,503,236 · 644,160 |
| V04 S13 | `00:54.15` | **PVP: League Rank / Intro** (duplikat) | `06_pvp_arena` | [`v04_state_13_00m54s15_pvp_league_rank_intro.png`](keyframes/v04_state_13_00m54s15_pvp_league_rank_intro.png) | PVP · 10/10 · max · 140 · 50,503,236 · 644,160 |
| V04 S14 | `00:57.69` | **PVP: League Rank / Intro** (duplikat) | `06_pvp_arena` | [`v04_state_14_00m57s69_pvp_league_rank_intro.png`](keyframes/v04_state_14_00m57s69_pvp_league_rank_intro.png) | PVP · 10/10 · max · 140 · 50,503,236 · 644.160 |
| V04 S15 | `00:59.25` | **PVP Arena: Ranker Info** | `06_pvp_arena` | [`v04_state_15_00m59s25_pvp_arena_ranker_info.png`](keyframes/v04_state_15_00m59s25_pvp_arena_ranker_info.png) | PVP · 10/10 · max · 140 · 50,503,236 · 644,160 |
| V04 S16 | `01:02.79` | **PVP Arena: Ranker Info** (duplikat) | `06_pvp_arena` | [`v04_state_16_01m02s79_pvp_arena_ranker_info.png`](keyframes/v04_state_16_01m02s79_pvp_arena_ranker_info.png) | PVP · 10/10 · max · 140 · 50,503,236 · 644,160 |
| V04 S22 | `01:26.64` | **PVP: No Trophy Confirm** | `07_friend_battle` | [`v04_state_22_01m26s64_pvp_no_trophy_confirm.png`](keyframes/v04_state_22_01m26s64_pvp_no_trophy_confirm.png) | FRIENDBATTLE · 10/10 · max · 140 · 50,503,236 · 644.160 |
| V04 S24 | `01:34.66` | **Battle Gameplay HUD** | `07_friend_battle` | [`v04_state_24_01m34s66_battle_gameplay_hud.png`](keyframes/v04_state_24_01m34s66_battle_gameplay_hud.png) | 609aa5d2 · 28 · VS · LV.40JAMES · 1388/2800 · AUTO |
| V04 S25 | `01:38.51` | **Battle Gameplay HUD** (duplikat) | `07_friend_battle` | [`v04_state_25_01m38s51_battle_gameplay_hud.png`](keyframes/v04_state_25_01m38s51_battle_gameplay_hud.png) | 609aa5d2 · 28 · VS · LVv.40JAMES · 185/2950 · AUTO |
| V04 S26 | `01:53.82` | **PVP / Friend Battle Result (WIN)** | `07_friend_battle` | [`v04_state_26_01m53s82_pvp_friend_battle_result_win.png`](keyframes/v04_state_26_01m53s82_pvp_friend_battle_result_win.png) | Win · WIZ · Win · Lv.28 · LVv.40 · 609aa5d... |
| V04 S27 | `02:11.32` | **PVP Arena: Ranker Info** | `06_pvp_arena` | [`v04_state_27_02m11s32_pvp_arena_ranker_info.png`](keyframes/v04_state_27_02m11s32_pvp_arena_ranker_info.png) | PVP · 9/10 59:20 · 140 · 50,503,236 · 644,200 · Seasonend:2day(s)15:47:24left |
| V04 S28 | `02:19.54` | **PVP Arena: Ranker Info** | `06_pvp_arena` | [`v04_state_28_02m19s54_pvp_arena_ranker_info.png`](keyframes/v04_state_28_02m19s54_pvp_arena_ranker_info.png) | PVP · 9/10 59:12 · 140 · 50,503,236 · 644,200 · Seasonend:2day(s)15:47:16left |

---

## Transisi Sebelum -> Sesudah

> `changed_center_*` adalah pusat area piksel yang berubah, **bukan titik tap** yang terverifikasi.

1. **V04 Step 05** `[00:18.64 -> 00:20.52]` (POPUP_OPEN) — Popup terbuka: [Lobby / Home Screen] -> [PVP: League Rank / Intro]  
   - [`Sebelum`](before_after/v04_step_05_00m18s64_before.png) · [`Sesudah`](before_after/v04_step_05_00m20s52_after.png) · [`Kartu Perbandingan`](before_after/v04_step_05_compare.jpg)
2. **V04 Step 06** `[00:24.89 -> 00:26.56]` (POPUP_OR_PANEL_UPDATE) — PVP: League Rank / Intro -> PVP: League Rank / Intro (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_06_00m24s89_before.png) · [`Sesudah`](before_after/v04_step_06_00m26s56_after.png) · [`Kartu Perbandingan`](before_after/v04_step_06_compare.jpg)
3. **V04 Step 07** `[00:30.10 -> 00:31.55]` (SCENE_CHANGE) — PVP: League Rank / Intro -> PVP: League Rank / Intro (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_07_00m30s10_before.png) · [`Sesudah`](before_after/v04_step_07_00m31s55_after.png) · [`Kartu Perbandingan`](before_after/v04_step_07_compare.jpg)
4. **V04 Step 08** `[00:35.30 -> 00:36.24]` (UI_MOVEMENT) — Klik konfirmasi -> loading / menunggu respons server pada [PVP: League Rank / Intro]  
   - [`Sebelum`](before_after/v04_step_08_00m35s30_before.png) · [`Sesudah`](before_after/v04_step_08_00m36s24_after.png) · [`Kartu Perbandingan`](before_after/v04_step_08_compare.jpg)
5. **V04 Step 09** `[00:38.84 -> 00:40.09]` (POPUP_OPEN) — Popup / dialog baru muncul pada [PVP: League Rank / Intro]  
   - [`Sebelum`](before_after/v04_step_09_00m38s84_before.png) · [`Sesudah`](before_after/v04_step_09_00m40s09_after.png) · [`Kartu Perbandingan`](before_after/v04_step_09_compare.jpg)
6. **V04 Step 10** `[00:43.95 -> 00:45.09]` (POPUP_OR_PANEL_UPDATE) — PVP: League Rank / Intro -> PVP: League Rank / Intro (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_10_00m43s95_before.png) · [`Sesudah`](before_after/v04_step_10_00m45s09_after.png) · [`Kartu Perbandingan`](before_after/v04_step_10_compare.jpg)
7. **V04 Step 11** `[00:48.22 -> 00:49.26]` (POPUP_OR_PANEL_UPDATE) — PVP: League Rank / Intro -> PVP: League Rank / Intro (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_11_00m48s22_before.png) · [`Sesudah`](before_after/v04_step_11_00m49s26_after.png) · [`Kartu Perbandingan`](before_after/v04_step_11_compare.jpg)
8. **V04 Step 12** `[00:51.03 -> 00:52.28]` (POPUP_OR_PANEL_UPDATE) — PVP: League Rank / Intro -> PVP: League Rank / Intro (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_12_00m51s03_before.png) · [`Sesudah`](before_after/v04_step_12_00m52s28_after.png) · [`Kartu Perbandingan`](before_after/v04_step_12_compare.jpg)
9. **V04 Step 13** `[00:54.98 -> 00:55.92]` (POPUP_OR_PANEL_UPDATE) — PVP: League Rank / Intro -> PVP: League Rank / Intro (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_13_00m54s98_before.png) · [`Sesudah`](before_after/v04_step_13_00m55s92_after.png) · [`Kartu Perbandingan`](before_after/v04_step_13_compare.jpg)
10. **V04 Step 14** `[00:57.69 -> 00:58.63]` (SCENE_CHANGE) — Navigasi / aksi dari [PVP: League Rank / Intro] -> [PVP Arena: Ranker Info]  
   - [`Sebelum`](before_after/v04_step_14_00m57s69_before.png) · [`Sesudah`](before_after/v04_step_14_00m58s63_after.png) · [`Kartu Perbandingan`](before_after/v04_step_14_compare.jpg)
11. **V04 Step 15** `[01:02.17 -> 01:02.79]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [PVP Arena: Ranker Info]  
   - [`Sebelum`](before_after/v04_step_15_01m02s17_before.png) · [`Sesudah`](before_after/v04_step_15_01m02s79_after.png) · [`Kartu Perbandingan`](before_after/v04_step_15_compare.jpg)
12. **V04 Step 16** `[01:02.69 -> 01:04.15]` (POPUP_CLOSE) — Tutup/dismiss popup [PVP Arena: Ranker Info] -> lanjut ke [Friend Battle: Opponent List]  
   - [`Sebelum`](before_after/v04_step_16_01m02s69_before.png) · [`Sesudah`](before_after/v04_step_16_01m04s15_after.png) · [`Kartu Perbandingan`](before_after/v04_step_16_compare.jpg)
13. **V04 Step 21** `[01:22.48 -> 01:25.39]` (POPUP_OPEN) — Popup terbuka: [Friend Battle: Guardian Setup] -> [PVP: No Trophy Confirm]  
   - [`Sebelum`](before_after/v04_step_21_01m22s48_before.png) · [`Sesudah`](before_after/v04_step_21_01m25s39_after.png) · [`Kartu Perbandingan`](before_after/v04_step_21_compare.jpg)
14. **V04 Step 22** `[01:28.73 -> 01:31.33]` (POPUP_CLOSE) — Tutup/dismiss popup [PVP: No Trophy Confirm] -> lanjut ke [Friend Battle: Guardian Setup]  
   - [`Sebelum`](before_after/v04_step_22_01m28s73_before.png) · [`Sesudah`](before_after/v04_step_22_01m31s33_after.png) · [`Kartu Perbandingan`](before_after/v04_step_22_compare.jpg)
15. **V04 Step 23** `[01:31.85 -> 01:34.66]` (SCENE_CHANGE) — Navigasi / aksi dari [Friend Battle: Guardian Setup] -> [Battle Gameplay HUD]  
   - [`Sebelum`](before_after/v04_step_23_01m31s85_before.png) · [`Sesudah`](before_after/v04_step_23_01m34s66_after.png) · [`Kartu Perbandingan`](before_after/v04_step_23_compare.jpg)
16. **V04 Step 24** `[01:34.66 -> 01:38.51]` (UI_MOVEMENT) — Battle Gameplay HUD -> Battle Gameplay HUD (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_24_01m34s66_before.png) · [`Sesudah`](before_after/v04_step_24_01m38s51_after.png) · [`Kartu Perbandingan`](before_after/v04_step_24_compare.jpg)
17. **V04 Step 25** `[01:38.20 -> 01:51.32]` (POPUP_OPEN) — Popup terbuka: [Battle Gameplay HUD] -> [PVP / Friend Battle Result (WIN)]  
   - [`Sebelum`](before_after/v04_step_25_01m38s20_before.png) · [`Sesudah`](before_after/v04_step_25_01m51s32_after.png) · [`Kartu Perbandingan`](before_after/v04_step_25_compare.jpg)
18. **V04 Step 26** `[01:56.74 -> 01:58.09]` (POPUP_OPEN) — Popup terbuka: [PVP / Friend Battle Result (WIN)] -> [PVP Arena: Ranker Info]  
   - [`Sebelum`](before_after/v04_step_26_01m56s74_before.png) · [`Sesudah`](before_after/v04_step_26_01m58s09_after.png) · [`Kartu Perbandingan`](before_after/v04_step_26_compare.jpg)
19. **V04 Step 27** `[02:17.46 -> 02:18.61]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [PVP Arena: Ranker Info]  
   - [`Sebelum`](before_after/v04_step_27_02m17s46_before.png) · [`Sesudah`](before_after/v04_step_27_02m18s61_after.png) · [`Kartu Perbandingan`](before_after/v04_step_27_compare.jpg)

---

## Templates

- [`btn_battle.png`](templates/cropped/btn_battle.png) — `BATTLE` (conf 0.853, belum-diukur-di-screenshot-nyata)
- [`btn_defenders.png`](templates/cropped/btn_defenders.png) — `DEFENDERS` (conf 0.896, belum-diukur-di-screenshot-nyata)
- [`btn_record.png`](templates/cropped/btn_record.png) — `RECORD` (conf 0.851, belum-diukur-di-screenshot-nyata)
- [`tab_friends.png`](templates/cropped/tab_friends.png) — `FRIENDS` (conf 0.871, belum-diukur-di-screenshot-nyata)
- Sprite atlas `pvp_main/ml_pvp_entry_en`: 4 file di [`templates/sprites/pvp_main__ml_pvp_entry_en/`](templates/sprites/pvp_main__ml_pvp_entry_en/)
- Sprite atlas `pvp_popup/pvp_popup`: 9 file di [`templates/sprites/pvp_popup__pvp_popup/`](templates/sprites/pvp_popup__pvp_popup/)
- Sprite atlas `pvp_popup/ml_pvp_popup_en`: 3 file di [`templates/sprites/pvp_popup__ml_pvp_popup_en/`](templates/sprites/pvp_popup__ml_pvp_popup_en/)
- Sprite atlas `hd/friend/friend_ui`: 21 file di [`templates/sprites/hd__friend__friend_ui/`](templates/sprites/hd__friend__friend_ui/)
