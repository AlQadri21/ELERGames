# Advent Stage (`04_advent_stage`)

Advent Stage Tutorial/Difficulty -> Map -> Stage Info & Entry -> Select Friend Support -> Battle -> Clear/Roulette.

- **Status cakupan: sebagian** — Satu advent dari Video 05; belum ada battle kalah/fail atau entry terkunci.
- **States:** `25` (primary: `25`, unik layar+OCR: `20`, duplikat: `5`)
- **Transisi Sebelum -> Sesudah:** `25`
- **Cropped templates:** `4` di `templates/cropped/`
- **Sprite RGBA resmi:** `158` di `templates/sprites/`
- **Sumber video:** `05_screen-20261210-071531`

> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil `git clone` file itu bisa tidak ada (`asset_available: false` di `goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, dan sprite tetap tersedia. Di disk lokal, jalankan ulang `python tools/build_by_goal.py` untuk menyalin PNG-nya.

---

## States

| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |
|---|---|---|---|---|---|
| V05 S08 | `00:30.15` | **Advent Stage: Tutorial / Difficulty** | `04_advent_stage` | [`v05_state_08_00m30s15_advent_stage_tutorial_difficulty.png`](keyframes/v05_state_08_00m30s15_advent_stage_tutorial_difficulty.png) | New Advent Stage! · Challenge Advent Rangers from another · dimension! |
| V05 S09 | `00:34.54` | **Advent Stage: Tutorial / Difficulty** | `04_advent_stage` | [`v05_state_09_00m34s54_advent_stage_tutorial_difficulty.png`](keyframes/v05_state_09_00m34s54_advent_stage_tutorial_difficulty.png) | Once youhave them onyour side, · you can evolve them · into Rangers with new powers! · Can you feel the power? |
| V05 S10 | `00:36.07` | **Advent Stage: Tutorial / Difficulty** | `04_advent_stage` | [`v05_state_10_00m36s07_advent_stage_tutorial_difficulty.png`](keyframes/v05_state_10_00m36s07_advent_stage_tutorial_difficulty.png) | Once you have them onyour side. · you can evolve them · into Rangers with new powers! · Can you feel the power |
| V05 S11 | `00:39.14` | **Advent Stage Map** | `04_advent_stage` | [`v05_state_11_00m39s14_advent_stage_map.png`](keyframes/v05_state_11_00m39s14_advent_stage_map.png) | ADVENTSTAGE · .321 · 85 · max · 140 · 50,503,236 |
| V05 S12 | `00:42.92` | **Advent Stage Map** | `04_advent_stage` | [`v05_state_12_00m42s92_advent_stage_map.png`](keyframes/v05_state_12_00m42s92_advent_stage_map.png) | ADVENTSTAGE · 1.321/85 · max · 140 · 50,503,236 · Tap Enter to enter an Advent Stage! |
| V05 S13 | `00:48.24` | **Advent Stage: Tutorial / Difficulty** | `04_advent_stage` | [`v05_state_13_00m48s24_advent_stage_tutorial_difficulty.png`](keyframes/v05_state_13_00m48s24_advent_stage_tutorial_difficulty.png) | ADVENTSTAGE · 1.321/85 · max · 140 · 50,503,236 · EVEN |
| V05 S14 | `00:58.45` | **Advent Stage: Tutorial / Difficulty** (duplikat) | `04_advent_stage` | [`v05_state_14_00m58s45_advent_stage_tutorial_difficulty.png`](keyframes/v05_state_14_00m58s45_advent_stage_tutorial_difficulty.png) | ADVENTSTAGE · 1.321/85 · max · 140 · 50,503,236 · EVENT |
| V05 S15 | `00:59.07` | **Advent Stage: Tutorial / Difficulty** | `04_advent_stage` | [`v05_state_15_00m59s07_advent_stage_tutorial_difficulty.png`](keyframes/v05_state_15_00m59s07_advent_stage_tutorial_difficulty.png) | ADVENT STAGE · 1.321/85 · max · 140 · 50.503,236 · EVENT |
| V05 S16 | `01:00.70` | **Advent Stage: Tutorial / Difficulty** | `04_advent_stage` | [`v05_state_16_01m00s70_advent_stage_tutorial_difficulty.png`](keyframes/v05_state_16_01m00s70_advent_stage_tutorial_difficulty.png) | ADVENT STAGE · 50,503,236 · EVENT · Prior to entering the stage, · (you will get some useful Abilities · Drops |
| V05 S17 | `01:06.73` | **Advent Stage: Tutorial / Difficulty** (duplikat) | `04_advent_stage` | [`v05_state_17_01m06s73_advent_stage_tutorial_difficulty.png`](keyframes/v05_state_17_01m06s73_advent_stage_tutorial_difficulty.png) | ADVENT STAGE · 50,503,236 · EVENT · Compare your Ranger team · with the recommendations and · Drops |
| V05 S18 | `01:12.56` | **Advent Stage: Stage Info & Entry** | `04_advent_stage` | [`v05_state_18_01m12s56_advent_stage_stage_info_entry.png`](keyframes/v05_state_18_01m12s56_advent_stage_stage_info_entry.png) | ADVENT STAGE · 1.321/85 · max · 140 · 50,503,236 · EVENT |
| V05 S19 | `01:24.72` | **Advent Stage: Select Friend Support** | `04_advent_stage` | [`v05_state_19_01m24s72_advent_stage_select_friend_support.png`](keyframes/v05_state_19_01m24s72_advent_stage_select_friend_support.png) | ADVENT STAGE · 1.321/85 · max · 140 · 50,503,236 · EVENT |
| V05 S20 | `01:25.94` | **Advent Stage: Select Friend Support** (duplikat) | `04_advent_stage` | [`v05_state_20_01m25s94_advent_stage_select_friend_support.png`](keyframes/v05_state_20_01m25s94_advent_stage_select_friend_support.png) | ADVENT STAGE · 1.321/85 · max · 140 · 50,503,236 · EVENT |
| V05 S21 | `01:27.78` | **Advent Stage: Select Friend Support** | `04_advent_stage` | [`v05_state_21_01m27s78_advent_stage_select_friend_support.png`](keyframes/v05_state_21_01m27s78_advent_stage_select_friend_support.png) | ADVENT STAGE · 1.316/85 · max · 140 · 50,503,236 · EVENT |
| V05 S22 | `01:29.42` | **Advent Stage: Select Friend Support** (duplikat) | `04_advent_stage` | [`v05_state_22_01m29s42_advent_stage_select_friend_support.png`](keyframes/v05_state_22_01m29s42_advent_stage_select_friend_support.png) | ADVENT STAGE · 1.316/85 · max · 140 · 50,503,236 · EVENT |
| V05 S23 | `01:32.28` | **Battle Gameplay HUD** | `04_advent_stage` | [`v05_state_23_01m32s28_battle_gameplay_hud.png`](keyframes/v05_state_23_01m32s28_battle_gameplay_hud.png) | 100% · 71366/2800 · AUTO · 100% · Lv.3 · MISSILE |
| V05 S24 | `01:34.84` | **Battle Gameplay HUD** | `04_advent_stage` | [`v05_state_24_01m34s84_battle_gameplay_hud.png`](keyframes/v05_state_24_01m34s84_battle_gameplay_hud.png) | 100% · 516/2950 · AUTO · 100 % · Lv.4 · MISSILE |
| V05 S25 | `01:49.76` | **Battle Clear / Victory** | `04_advent_stage` | [`v05_state_25_01m49s76_battle_clear_victory.png`](keyframes/v05_state_25_01m49s76_battle_clear_victory.png) | STAGECLEAR · WIN · Level28 · 94% · +10000 · TOUCHSCREEN |
| V05 S26 | `01:57.62` | **Battle Clear Bonus (Roulette)** | `04_advent_stage` | [`v05_state_26_01m57s62_battle_clear_bonus_roulette.png`](keyframes/v05_state_26_01m57s62_battle_clear_bonus_roulette.png) | +AR · CLEAR BONUS! · Ruby · Icano · Crus · Ruby |
| V05 S27 | `02:01.10` | **Battle Clear Bonus: Reward Obtained** | `04_advent_stage` | [`v05_state_27_02m01s10_battle_clear_bonus_reward_obtained.png`](keyframes/v05_state_27_02m01s10_battle_clear_bonus_reward_obtained.png) | ★FAR · Ruby · Chip · x1 · OK |
| V05 S28 | `02:02.53` | **Battle Clear Bonus: Reward Obtained** | `04_advent_stage` | [`v05_state_28_02m02s53_battle_clear_bonus_reward_obtained.png`](keyframes/v05_state_28_02m02s53_battle_clear_bonus_reward_obtained.png) | AR · Chip · OK |
| V05 S29 | `02:09.58` | **Advent Stage Map** | `04_advent_stage` | [`v05_state_29_02m09s58_advent_stage_map.png`](keyframes/v05_state_29_02m09s58_advent_stage_map.png) | ADVENT STAGE · 1.316/85 · max · 140 · 50,513,236 · EVENT |
| V05 S30 | `02:15.41` | **Advent Stage Map** | `04_advent_stage` | [`v05_state_30_02m15s41_advent_stage_map.png`](keyframes/v05_state_30_02m15s41_advent_stage_map.png) | ADVENT STAGE · ? · 1.316/85 · 140 · 50,513,236 · EVENT |
| V05 S31 | `02:18.17` | **Advent Stage Map** (duplikat) | `04_advent_stage` | [`v05_state_31_02m18s17_advent_stage_map.png`](keyframes/v05_state_31_02m18s17_advent_stage_map.png) | ADVENT STAGE · 1.316/85 · max · 140 · 50,513,236 · EVENT |
| V05 S32 | `02:25.22` | **Advent Stage Map** | `04_advent_stage` | [`v05_state_32_02m25s22_advent_stage_map.png`](keyframes/v05_state_32_02m25s22_advent_stage_map.png) | ADVENT STAGE · 1.316/85 · 140 · 50,513,236 · EVENT · MY |

---

## Transisi Sebelum -> Sesudah

> `changed_center_*` adalah pusat area piksel yang berubah, **bukan titik tap** yang terverifikasi.

1. **V05 Step 07** `[00:27.08 -> 00:29.13]` (POPUP_OPEN) — Popup terbuka: [Lobby / Home Screen] -> [Advent Stage: Tutorial / Difficulty]  
   - [`Sebelum`](before_after/v05_step_07_00m27s08_before.png) · [`Sesudah`](before_after/v05_step_07_00m29s13_after.png) · [`Kartu Perbandingan`](before_after/v05_step_07_compare.jpg)
2. **V05 Step 08** `[00:30.45 -> 00:32.60]` (SCENE_CHANGE) — Advent Stage: Tutorial / Difficulty -> Advent Stage: Tutorial / Difficulty (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_08_00m30s45_before.png) · [`Sesudah`](before_after/v05_step_08_00m32s60_after.png) · [`Kartu Perbandingan`](before_after/v05_step_08_compare.jpg)
3. **V05 Step 09** `[00:35.05 -> 00:36.07]` (UI_MOVEMENT) — Advent Stage: Tutorial / Difficulty -> Advent Stage: Tutorial / Difficulty (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_09_00m35s05_before.png) · [`Sesudah`](before_after/v05_step_09_00m36s07_after.png) · [`Kartu Perbandingan`](before_after/v05_step_09_compare.jpg)
4. **V05 Step 10** `[00:36.07 -> 00:38.02]` (SCENE_CHANGE) — Navigasi / aksi dari [Advent Stage: Tutorial / Difficulty] -> [Advent Stage Map]  
   - [`Sebelum`](before_after/v05_step_10_00m36s07_before.png) · [`Sesudah`](before_after/v05_step_10_00m38s02_after.png) · [`Kartu Perbandingan`](before_after/v05_step_10_compare.jpg)
5. **V05 Step 11** `[00:40.47 -> 00:42.31]` (POPUP_CLOSE) — Dismiss lapisan popup pada [Advent Stage Map]  
   - [`Sebelum`](before_after/v05_step_11_00m40s47_before.png) · [`Sesudah`](before_after/v05_step_11_00m42s31_after.png) · [`Kartu Perbandingan`](before_after/v05_step_11_compare.jpg)
6. **V05 Step 12** `[00:47.01 -> 00:48.24]` (SCENE_CHANGE) — Navigasi / aksi dari [Advent Stage Map] -> [Advent Stage: Tutorial / Difficulty]  
   - [`Sebelum`](before_after/v05_step_12_00m47s01_before.png) · [`Sesudah`](before_after/v05_step_12_00m48s24_after.png) · [`Kartu Perbandingan`](before_after/v05_step_12_compare.jpg)
7. **V05 Step 13** `[00:52.83 -> 00:54.06]` (POPUP_OPEN) — Popup / dialog baru muncul pada [Advent Stage: Tutorial / Difficulty]  
   - [`Sebelum`](before_after/v05_step_13_00m52s83_before.png) · [`Sesudah`](before_after/v05_step_13_00m54s06_after.png) · [`Kartu Perbandingan`](before_after/v05_step_13_compare.jpg)
8. **V05 Step 14** `[00:58.45 -> 00:59.07]` (BUTTON_OR_TOGGLE) — Advent Stage: Tutorial / Difficulty -> Advent Stage: Tutorial / Difficulty (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_14_00m58s45_before.png) · [`Sesudah`](before_after/v05_step_14_00m59s07_after.png) · [`Kartu Perbandingan`](before_after/v05_step_14_compare.jpg)
9. **V05 Step 15** `[00:59.07 -> 01:00.29]` (POPUP_CLOSE) — Dismiss lapisan popup pada [Advent Stage: Tutorial / Difficulty]  
   - [`Sebelum`](before_after/v05_step_15_00m59s07_before.png) · [`Sesudah`](before_after/v05_step_15_01m00s29_after.png) · [`Kartu Perbandingan`](before_after/v05_step_15_compare.jpg)
10. **V05 Step 16** `[01:03.56 -> 01:04.48]` (POPUP_OR_PANEL_UPDATE) — Advent Stage: Tutorial / Difficulty -> Advent Stage: Tutorial / Difficulty (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_16_01m03s56_before.png) · [`Sesudah`](before_after/v05_step_16_01m04s48_after.png) · [`Kartu Perbandingan`](before_after/v05_step_16_compare.jpg)
11. **V05 Step 17** `[01:09.49 -> 01:10.10]` (POPUP_CLOSE) — Tutup/dismiss popup [Advent Stage: Tutorial / Difficulty] -> lanjut ke [Advent Stage: Stage Info & Entry]  
   - [`Sebelum`](before_after/v05_step_17_01m09s49_before.png) · [`Sesudah`](before_after/v05_step_17_01m10s10_after.png) · [`Kartu Perbandingan`](before_after/v05_step_17_compare.jpg)
12. **V05 Step 18** `[01:23.39 -> 01:24.62]` (SCENE_CHANGE) — Navigasi / aksi dari [Advent Stage: Stage Info & Entry] -> [Advent Stage: Select Friend Support]  
   - [`Sebelum`](before_after/v05_step_18_01m23s39_before.png) · [`Sesudah`](before_after/v05_step_18_01m24s62_after.png) · [`Kartu Perbandingan`](before_after/v05_step_18_compare.jpg)
13. **V05 Step 19** `[01:24.62 -> 01:25.23]` (BUTTON_OR_TOGGLE) — Toggle / klik kontrol UI [START] pada [Advent Stage: Select Friend Support]  
   - [`Sebelum`](before_after/v05_step_19_01m24s62_before.png) · [`Sesudah`](before_after/v05_step_19_01m25s23_after.png) · [`Kartu Perbandingan`](before_after/v05_step_19_compare.jpg)
14. **V05 Step 20** `[01:26.05 -> 01:27.27]` (SCENE_CHANGE) — Klik konfirmasi -> loading / menunggu respons server pada [Advent Stage: Select Friend Support]  
   - [`Sebelum`](before_after/v05_step_20_01m26s05_before.png) · [`Sesudah`](before_after/v05_step_20_01m27s27_after.png) · [`Kartu Perbandingan`](before_after/v05_step_20_compare.jpg)
15. **V05 Step 21** `[01:28.60 -> 01:29.42]` (BUTTON_OR_TOGGLE) — Advent Stage: Select Friend Support -> Advent Stage: Select Friend Support (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_21_01m28s60_before.png) · [`Sesudah`](before_after/v05_step_21_01m29s42_after.png) · [`Kartu Perbandingan`](before_after/v05_step_21_compare.jpg)
16. **V05 Step 22** `[01:29.32 -> 01:30.24]` (POPUP_CLOSE) — Tutup/dismiss popup [Advent Stage: Select Friend Support] -> lanjut ke [Battle Gameplay HUD]  
   - [`Sebelum`](before_after/v05_step_22_01m29s32_before.png) · [`Sesudah`](before_after/v05_step_22_01m30s24_after.png) · [`Kartu Perbandingan`](before_after/v05_step_22_compare.jpg)
17. **V05 Step 23** `[01:32.28 -> 01:34.84]` (UI_MOVEMENT) — Battle Gameplay HUD -> Battle Gameplay HUD (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_23_01m32s28_before.png) · [`Sesudah`](before_after/v05_step_23_01m34s84_after.png) · [`Kartu Perbandingan`](before_after/v05_step_23_compare.jpg)
18. **V05 Step 24** `[01:34.84 -> 01:44.54]` (POPUP_OPEN) — Popup terbuka: [Battle Gameplay HUD] -> [Battle Clear / Victory]  
   - [`Sebelum`](before_after/v05_step_24_01m34s84_before.png) · [`Sesudah`](before_after/v05_step_24_01m44s54_after.png) · [`Kartu Perbandingan`](before_after/v05_step_24_compare.jpg)
19. **V05 Step 25** `[01:50.88 -> 01:57.73]` (POPUP_OPEN) — Popup terbuka: [Battle Clear / Victory] -> [Battle Clear Bonus (Roulette)]  
   - [`Sebelum`](before_after/v05_step_25_01m50s88_before.png) · [`Sesudah`](before_after/v05_step_25_01m57s73_after.png) · [`Kartu Perbandingan`](before_after/v05_step_25_compare.jpg)
20. **V05 Step 26** `[01:57.62 -> 01:59.57]` (POPUP_OR_PANEL_UPDATE) — Navigasi / aksi dari [Battle Clear Bonus (Roulette)] -> [Battle Clear Bonus: Reward Obtained]  
   - [`Sebelum`](before_after/v05_step_26_01m57s62_before.png) · [`Sesudah`](before_after/v05_step_26_01m59s57_after.png) · [`Kartu Perbandingan`](before_after/v05_step_26_compare.jpg)
21. **V05 Step 27** `[02:01.71 -> 02:02.63]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Battle Clear Bonus: Reward Obtained]  
   - [`Sebelum`](before_after/v05_step_27_02m01s71_before.png) · [`Sesudah`](before_after/v05_step_27_02m02s63_after.png) · [`Kartu Perbandingan`](before_after/v05_step_27_compare.jpg)
22. **V05 Step 28** `[02:02.53 -> 02:04.47]` (POPUP_CLOSE) — Tutup/dismiss popup [Battle Clear Bonus: Reward Obtained] -> lanjut ke [Advent Stage Map]  
   - [`Sebelum`](before_after/v05_step_28_02m02s53_before.png) · [`Sesudah`](before_after/v05_step_28_02m04s47_after.png) · [`Kartu Perbandingan`](before_after/v05_step_28_compare.jpg)
23. **V05 Step 29** `[02:13.67 -> 02:15.41]` (SCENE_CHANGE) — Advent Stage Map -> Advent Stage Map (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_29_02m13s67_before.png) · [`Sesudah`](before_after/v05_step_29_02m15s41_after.png) · [`Kartu Perbandingan`](before_after/v05_step_29_compare.jpg)
24. **V05 Step 30** `[02:15.41 -> 02:18.17]` (UI_MOVEMENT) — Advent Stage Map -> Advent Stage Map (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_30_02m15s41_before.png) · [`Sesudah`](before_after/v05_step_30_02m18s17_after.png) · [`Kartu Perbandingan`](before_after/v05_step_30_compare.jpg)
25. **V05 Step 31** `[02:18.68 -> 02:23.17]` (SCENE_CHANGE) — Advent Stage Map -> Advent Stage Map (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v05_step_31_02m18s68_before.png) · [`Sesudah`](before_after/v05_step_31_02m23s17_after.png) · [`Kartu Perbandingan`](before_after/v05_step_31_compare.jpg)

---

## Templates

- [`btn_enter.png`](templates/cropped/btn_enter.png) — `ENTER` (conf 0.831, belum-diukur-di-screenshot-nyata)
- [`btn_start.png`](templates/cropped/btn_start.png) — `START` (conf 0.825, belum-diukur-di-screenshot-nyata)
- [`btn_next.png`](templates/cropped/btn_next.png) — `NEXT` (conf 0.797, perlu-ukur-ulang)
- [`btn_free.png`](templates/cropped/btn_free.png) — `FREE` (conf 0.795, perlu-ukur-ulang)
- Sprite atlas `advent_entry/advent_entry`: 36 file di [`templates/sprites/advent_entry__advent_entry/`](templates/sprites/advent_entry__advent_entry/)
- Sprite atlas `advent_select/advent`: 26 file di [`templates/sprites/advent_select__advent/`](templates/sprites/advent_select__advent/)
- Sprite atlas `advent_select/ml_advent_en`: 39 file di [`templates/sprites/advent_select__ml_advent_en/`](templates/sprites/advent_select__ml_advent_en/)
- Sprite atlas `hd/battle/battle_clear`: 16 file di [`templates/sprites/hd__battle__battle_clear/`](templates/sprites/hd__battle__battle_clear/)
- Sprite atlas `hd/battle/battle_clearbonus`: 10 file di [`templates/sprites/hd__battle__battle_clearbonus/`](templates/sprites/hd__battle__battle_clearbonus/)
- Sprite atlas `hd/battle/battle_fail`: 11 file di [`templates/sprites/hd__battle__battle_fail/`](templates/sprites/hd__battle__battle_fail/)
- Sprite atlas `hd/battle/battle_result_ml`: 20 file di [`templates/sprites/hd__battle__battle_result_ml/`](templates/sprites/hd__battle__battle_result_ml/)
