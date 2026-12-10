# Main Stage (`02_main_stage`)

Main Stage Map -> Story/Tutorial -> Team & Item Setup -> Select Friend Support -> Battle -> Clear/Roulette.

- **Status cakupan: sebagian** — Hanya Stage 1 dari Video 02; belum ada battle kalah/fail, repeat/multiplier penuh, atau feather tidak cukup.
- **States:** `21` (primary: `21`, unik layar+OCR: `17`, duplikat: `4`)
- **Transisi Sebelum -> Sesudah:** `22`
- **Cropped templates:** `4` di `templates/cropped/`
- **Sprite RGBA resmi:** `137` di `templates/sprites/`
- **Sumber video:** `02_screen-20261210-070442`

> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil `git clone` file itu bisa tidak ada (`asset_available: false` di `goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, dan sprite tetap tersedia. Di disk lokal, jalankan ulang `python tools/build_by_goal.py` untuk menyalin PNG-nya.

---

## States

| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |
|---|---|---|---|---|---|
| V02 S02 | `00:26.73` | **Main Stage Map** | `02_main_stage` | [`v02_state_02_00m26s73_main_stage_map.png`](keyframes/v02_state_02_00m26s73_main_stage_map.png) | MAIN STAGE · 1.322/85 · 100% · max · 130 · 50,497,956 |
| V02 S03 | `00:28.40` | **Main Stage: Story Intro** | `02_main_stage` | [`v02_state_03_00m28s40_main_stage_story_intro.png`](keyframes/v02_state_03_00m28s40_main_stage_story_intro.png) | - |
| V02 S04 | `00:30.60` | **Main Stage: Story Intro** | `02_main_stage` | [`v02_state_04_00m30s60_main_stage_story_intro.png`](keyframes/v02_state_04_00m30s60_main_stage_story_intro.png) | The Valley of Wind is right over there! · That must be where Sally is trapped. · Alright! Time to go save Sall |
| V02 S05 | `00:32.58` | **Stage: Tutorial (Repeat / Multiplier / Shortcut)** | `02_main_stage` | [`v02_state_05_00m32s58_stage_tutorial_repeat_multiplier_sho.png`](keyframes/v02_state_05_00m32s58_stage_tutorial_repeat_multiplier_sho.png) | STAGE1 · .322/85 · max · 130 · R · 50,497,956 |
| V02 S06 | `00:34.77` | **Stage: Tutorial (Repeat / Multiplier / Shortcut)** | `02_main_stage` | [`v02_state_06_00m34s77_stage_tutorial_repeat_multiplier_sho.png`](keyframes/v02_state_06_00m34s77_stage_tutorial_repeat_multiplier_sho.png) | STAGE1 · +130+50.497.956+ · 71,322/85ma · Valleyofy · Repeat play · setting |
| V02 S07 | `00:41.14` | **Stage: Tutorial (Repeat / Multiplier / Shortcut)** (duplikat) | `02_main_stage` | [`v02_state_07_00m41s14_stage_tutorial_repeat_multiplier_sho.png`](keyframes/v02_state_07_00m41s14_stage_tutorial_repeat_multiplier_sho.png) | STAGE1 · .322/85 · max · 130 · 50,497,956 · EVENT |
| V02 S08 | `00:43.44` | **Stage: Tutorial (Repeat / Multiplier / Shortcut)** | `02_main_stage` | [`v02_state_08_00m43s44_stage_tutorial_repeat_multiplier_sho.png`](keyframes/v02_state_08_00m43s44_stage_tutorial_repeat_multiplier_sho.png) | STAGE 1 · .322/85 · max · 130 · 50,497,956 · EVENT |
| V02 S09 | `00:45.42` | **Stage: Tutorial (Repeat / Multiplier / Shortcut)** (duplikat) | `02_main_stage` | [`v02_state_09_00m45s42_stage_tutorial_repeat_multiplier_sho.png`](keyframes/v02_state_09_00m45s42_stage_tutorial_repeat_multiplier_sho.png) | STAGE1 · .322/85 · max · 130 · 50,497,956 · EVENT |
| V02 S10 | `00:49.29` | **Stage: Team & Item Setup** | `02_main_stage` | [`v02_state_10_00m49s29_stage_team_item_setup.png`](keyframes/v02_state_10_00m49s29_stage_team_item_setup.png) | STAGE 1 · .322/ · /85 · 130 · 50,497,956 · EVENT |
| V02 S11 | `00:51.69` | **Stage: Team & Item Setup** (duplikat) | `02_main_stage` | [`v02_state_11_00m51s69_stage_team_item_setup.png`](keyframes/v02_state_11_00m51s69_stage_team_item_setup.png) | STAGE 1 · .322/ · /85 · 130 · 50,497,956 · EVENT |
| V02 S12 | `00:54.72` | **Stage: Select Friend Support** | `02_main_stage` | [`v02_state_12_00m54s72_stage_select_friend_support.png`](keyframes/v02_state_12_00m54s72_stage_select_friend_support.png) | STAGE 1 · 1.322/85 · max · 130 · 50,497,956 · EVENT |
| V02 S13 | `00:55.66` | **Stage: Select Friend Support** (duplikat) | `02_main_stage` | [`v02_state_13_00m55s66_stage_select_friend_support.png`](keyframes/v02_state_13_00m55s66_stage_select_friend_support.png) | STAGE 1 · 1.322/85 · max · 130 · 50,497,956 · EVENT |
| V02 S14 | `00:58.06` | **Stage: Select Friend Support** | `02_main_stage` | [`v02_state_14_00m58s06_stage_select_friend_support.png`](keyframes/v02_state_14_00m58s06_stage_select_friend_support.png) | STAGE1 · 1.321/85 · max · 130 · 50,497,956 · EVENT |
| V02 S15 | `01:01.19` | **Battle Gameplay HUD** | `02_main_stage` | [`v02_state_15_01m01s19_battle_gameplay_hud.png`](keyframes/v02_state_15_01m01s19_battle_gameplay_hud.png) | 72500/2500 · AUTO · 100% · X2 · Tap Rangers to dispatch them. · Lv.1 |
| V02 S16 | `01:04.53` | **Battle Gameplay HUD** | `02_main_stage` | [`v02_state_16_01m04s53_battle_gameplay_hud.png`](keyframes/v02_state_16_01m04s53_battle_gameplay_hud.png) | 72317/2500 · AUTO · 100% · x2 · Lv.1 · MISSILE |
| V02 S17 | `01:19.36` | **Battle Clear / Victory** | `02_main_stage` | [`v02_state_17_01m19s36_battle_clear_victory.png`](keyframes/v02_state_17_01m19s36_battle_clear_victory.png) | Win · STAGECLEAR · Win · Level28 · 94% · +3780（Bonus+128 |
| V02 S18 | `01:30.95` | **Battle Clear Bonus (Roulette)** | `02_main_stage` | [`v02_state_18_01m30s95_battle_clear_bonus_roulette.png`](keyframes/v02_state_18_01m30s95_battle_clear_bonus_roulette.png) | FAR · CLEAR BONUS! · Super · Thunderstorm · Invincibility · STOP |
| V02 S19 | `01:32.52` | **Battle Clear Bonus (Roulette)** | `02_main_stage` | [`v02_state_19_01m32s52_battle_clear_bonus_roulette.png`](keyframes/v02_state_19_01m32s52_battle_clear_bonus_roulette.png) | CLEARBONUS! · L1500 · A play again feature has been added! · Youcannow playthe same stage again · right after  |
| V02 S20 | `01:37.53` | **Battle Clear Bonus (Roulette)** | `02_main_stage` | [`v02_state_20_01m37s53_battle_clear_bonus_roulette.png`](keyframes/v02_state_20_01m37s53_battle_clear_bonus_roulette.png) | CLEAR BONUS! · You can also move to the next stage · fasterthanusual · by using the new shortcut feature! · RE |
| V02 S21 | `01:43.06` | **Battle Clear Bonus (Roulette)** | `02_main_stage` | [`v02_state_21_01m43s06_battle_clear_bonus_roulette.png`](keyframes/v02_state_21_01m43s06_battle_clear_bonus_roulette.png) | ★*+EAR · CLEARBONUS! · +1500 · izzard · Coin · LEONA |
| V02 S22 | `01:47.97` | **Main Stage Map** | `02_main_stage` | [`v02_state_22_01m47s97_main_stage_map.png`](keyframes/v02_state_22_01m47s97_main_stage_map.png) | MAIN STAGE · 1.321/85 · 100% · max · 130 · 50,503,236 |

---

## Transisi Sebelum -> Sesudah

> `changed_center_*` adalah pusat area piksel yang berubah, **bukan titik tap** yang terverifikasi.

1. **V02 Step 01** `[00:03.86 -> 00:21.09]` (SCENE_CHANGE) — Navigasi / aksi dari [Lobby / Home Screen] -> [Main Stage Map]  
   - [`Sebelum`](before_after/v02_step_01_00m03s86_before.png) · [`Sesudah`](before_after/v02_step_01_00m21s09_after.png) · [`Kartu Perbandingan`](before_after/v02_step_01_compare.jpg)
2. **V02 Step 02** `[00:26.73 -> 00:28.40]` (SCENE_CHANGE) — Navigasi / aksi dari [Main Stage Map] -> [Main Stage: Story Intro]  
   - [`Sebelum`](before_after/v02_step_02_00m26s73_before.png) · [`Sesudah`](before_after/v02_step_02_00m28s40_after.png) · [`Kartu Perbandingan`](before_after/v02_step_02_compare.jpg)
3. **V02 Step 03** `[00:28.40 -> 00:29.86]` (POPUP_OR_PANEL_UPDATE) — Main Stage: Story Intro -> Main Stage: Story Intro (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v02_step_03_00m28s40_before.png) · [`Sesudah`](before_after/v02_step_03_00m29s86_after.png) · [`Kartu Perbandingan`](before_after/v02_step_03_compare.jpg)
4. **V02 Step 04** `[00:31.22 -> 00:32.58]` (POPUP_OPEN) — Popup terbuka: [Main Stage: Story Intro] -> [Stage: Tutorial (Repeat / Multiplier / Shortcut)]  
   - [`Sebelum`](before_after/v02_step_04_00m31s22_before.png) · [`Sesudah`](before_after/v02_step_04_00m32s58_after.png) · [`Kartu Perbandingan`](before_after/v02_step_04_compare.jpg)
5. **V02 Step 05** `[00:33.52 -> 00:34.77]` (POPUP_OPEN) — Popup / dialog baru muncul pada [Stage: Tutorial (Repeat / Multiplier / Shortcut)]  
   - [`Sebelum`](before_after/v02_step_05_00m33s52_before.png) · [`Sesudah`](before_after/v02_step_05_00m34s77_after.png) · [`Kartu Perbandingan`](before_after/v02_step_05_compare.jpg)
6. **V02 Step 06** `[00:36.65 -> 00:38.22]` (POPUP_CLOSE) — Dismiss lapisan popup pada [Stage: Tutorial (Repeat / Multiplier / Shortcut)]  
   - [`Sebelum`](before_after/v02_step_06_00m36s65_before.png) · [`Sesudah`](before_after/v02_step_06_00m38s22_after.png) · [`Kartu Perbandingan`](before_after/v02_step_06_compare.jpg)
7. **V02 Step 07** `[00:41.04 -> 00:41.87]` (SCENE_CHANGE) — Stage: Tutorial (Repeat / Multiplier / Shortcut) -> Stage: Tutorial (Repeat / Multiplier / Shortcut) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v02_step_07_00m41s04_before.png) · [`Sesudah`](before_after/v02_step_07_00m41s87_after.png) · [`Kartu Perbandingan`](before_after/v02_step_07_compare.jpg)
8. **V02 Step 08** `[00:43.44 -> 00:44.90]` (SCENE_CHANGE) — Stage: Tutorial (Repeat / Multiplier / Shortcut) -> Stage: Tutorial (Repeat / Multiplier / Shortcut) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v02_step_08_00m43s44_before.png) · [`Sesudah`](before_after/v02_step_08_00m44s90_after.png) · [`Kartu Perbandingan`](before_after/v02_step_08_compare.jpg)
9. **V02 Step 09** `[00:47.93 -> 00:48.97]` (POPUP_CLOSE) — Tutup/dismiss popup [Stage: Tutorial (Repeat / Multiplier / Shortcut)] -> lanjut ke [Stage: Team & Item Setup]  
   - [`Sebelum`](before_after/v02_step_09_00m47s93_before.png) · [`Sesudah`](before_after/v02_step_09_00m48s97_after.png) · [`Kartu Perbandingan`](before_after/v02_step_09_compare.jpg)
10. **V02 Step 10** `[00:50.64 -> 00:51.58]` (BUTTON_OR_TOGGLE) — Toggle / klik kontrol UI [NEXT] pada [Stage: Team & Item Setup]  
   - [`Sebelum`](before_after/v02_step_10_00m50s64_before.png) · [`Sesudah`](before_after/v02_step_10_00m51s58_after.png) · [`Kartu Perbandingan`](before_after/v02_step_10_compare.jpg)
11. **V02 Step 11** `[00:51.69 -> 00:52.84]` (SCENE_CHANGE) — Navigasi / aksi dari [Stage: Team & Item Setup] -> [Stage: Select Friend Support]  
   - [`Sebelum`](before_after/v02_step_11_00m51s69_before.png) · [`Sesudah`](before_after/v02_step_11_00m52s84_after.png) · [`Kartu Perbandingan`](before_after/v02_step_11_compare.jpg)
12. **V02 Step 12** `[00:54.72 -> 00:55.66]` (BUTTON_OR_TOGGLE) — Toggle / klik kontrol UI [START] pada [Stage: Select Friend Support]  
   - [`Sebelum`](before_after/v02_step_12_00m54s72_before.png) · [`Sesudah`](before_after/v02_step_12_00m55s66_after.png) · [`Kartu Perbandingan`](before_after/v02_step_12_compare.jpg)
13. **V02 Step 13** `[00:55.66 -> 00:58.06]` (SCENE_CHANGE) — Klik konfirmasi -> loading / menunggu respons server pada [Stage: Select Friend Support]  
   - [`Sebelum`](before_after/v02_step_13_00m55s66_before.png) · [`Sesudah`](before_after/v02_step_13_00m58s06_after.png) · [`Kartu Perbandingan`](before_after/v02_step_13_compare.jpg)
14. **V02 Step 14** `[00:58.37 -> 01:00.15]` (POPUP_CLOSE) — Tutup/dismiss popup [Stage: Select Friend Support] -> lanjut ke [Battle Gameplay HUD]  
   - [`Sebelum`](before_after/v02_step_14_00m58s37_before.png) · [`Sesudah`](before_after/v02_step_14_01m00s15_after.png) · [`Kartu Perbandingan`](before_after/v02_step_14_compare.jpg)
15. **V02 Step 15** `[01:01.50 -> 01:04.53]` (UI_MOVEMENT) — Battle Gameplay HUD -> Battle Gameplay HUD (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v02_step_15_01m01s50_before.png) · [`Sesudah`](before_after/v02_step_15_01m04s53_after.png) · [`Kartu Perbandingan`](before_after/v02_step_15_compare.jpg)
16. **V02 Step 16** `[01:04.53 -> 01:19.46]` (POPUP_OPEN) — Popup terbuka: [Battle Gameplay HUD] -> [Battle Clear / Victory]  
   - [`Sebelum`](before_after/v02_step_16_01m04s53_before.png) · [`Sesudah`](before_after/v02_step_16_01m19s46_after.png) · [`Kartu Perbandingan`](before_after/v02_step_16_compare.jpg)
17. **V02 Step 17** `[01:25.00 -> 01:30.95]` (POPUP_OPEN) — Popup terbuka: [Battle Clear / Victory] -> [Battle Clear Bonus (Roulette)]  
   - [`Sebelum`](before_after/v02_step_17_01m25s00_before.png) · [`Sesudah`](before_after/v02_step_17_01m30s95_after.png) · [`Kartu Perbandingan`](before_after/v02_step_17_compare.jpg)
18. **V02 Step 18** `[01:30.95 -> 01:32.31]` (UI_MOVEMENT) — Battle Clear Bonus (Roulette) -> Battle Clear Bonus (Roulette) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v02_step_18_01m30s95_before.png) · [`Sesudah`](before_after/v02_step_18_01m32s31_after.png) · [`Kartu Perbandingan`](before_after/v02_step_18_compare.jpg)
19. **V02 Step 19** `[01:35.23 -> 01:37.53]` (POPUP_OR_PANEL_UPDATE) — Battle Clear Bonus (Roulette) -> Battle Clear Bonus (Roulette) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v02_step_19_01m35s23_before.png) · [`Sesudah`](before_after/v02_step_19_01m37s53_after.png) · [`Kartu Perbandingan`](before_after/v02_step_19_compare.jpg)
20. **V02 Step 20** `[01:40.14 -> 01:43.17]` (POPUP_CLOSE) — Dismiss lapisan popup pada [Battle Clear Bonus (Roulette)]  
   - [`Sebelum`](before_after/v02_step_20_01m40s14_before.png) · [`Sesudah`](before_after/v02_step_20_01m43s17_after.png) · [`Kartu Perbandingan`](before_after/v02_step_20_compare.jpg)
21. **V02 Step 21** `[01:42.96 -> 01:45.36]` (POPUP_CLOSE) — Tutup/dismiss popup [Battle Clear Bonus (Roulette)] -> lanjut ke [Main Stage Map]  
   - [`Sebelum`](before_after/v02_step_21_01m42s96_before.png) · [`Sesudah`](before_after/v02_step_21_01m45s36_after.png) · [`Kartu Perbandingan`](before_after/v02_step_21_compare.jpg)
22. **V02 Step 22** `[01:48.49 -> 01:49.43]` (UI_MOVEMENT) — Navigasi / aksi dari [Main Stage Map] -> [Overlay: Quick Menu Dropdown]  
   - [`Sebelum`](before_after/v02_step_22_01m48s49_before.png) · [`Sesudah`](before_after/v02_step_22_01m49s43_after.png) · [`Kartu Perbandingan`](before_after/v02_step_22_compare.jpg)

---

## Templates

- [`btn_start.png`](templates/cropped/btn_start.png) — `START` (conf 0.825, belum-diukur-di-screenshot-nyata)
- [`btn_next.png`](templates/cropped/btn_next.png) — `NEXT` (conf 0.797, perlu-ukur-ulang)
- [`btn_free.png`](templates/cropped/btn_free.png) — `FREE` (conf 0.795, perlu-ukur-ulang)
- [`btn_retry.png`](templates/cropped/btn_retry.png) — `RETRY` (conf 0.831, belum-diukur-di-screenshot-nyata)
- Sprite atlas `hd/area/area`: 41 file di [`templates/sprites/hd__area__area/`](templates/sprites/hd__area__area/)
- Sprite atlas `hd/area/entry`: 33 file di [`templates/sprites/hd__area__entry/`](templates/sprites/hd__area__entry/)
- Sprite atlas `hd/area/ml_area_en.16`: 6 file di [`templates/sprites/hd__area__ml_area_en_16/`](templates/sprites/hd__area__ml_area_en_16/)
- Sprite atlas `hd/battle/battle_clear`: 16 file di [`templates/sprites/hd__battle__battle_clear/`](templates/sprites/hd__battle__battle_clear/)
- Sprite atlas `hd/battle/battle_clearbonus`: 10 file di [`templates/sprites/hd__battle__battle_clearbonus/`](templates/sprites/hd__battle__battle_clearbonus/)
- Sprite atlas `hd/battle/battle_fail`: 11 file di [`templates/sprites/hd__battle__battle_fail/`](templates/sprites/hd__battle__battle_fail/)
- Sprite atlas `hd/battle/battle_result_ml`: 20 file di [`templates/sprites/hd__battle__battle_result_ml/`](templates/sprites/hd__battle__battle_result_ml/)
