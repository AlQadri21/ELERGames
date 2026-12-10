# Gacha (`08_gacha`)

Gabungan Video 06 + 07: Gacha Menu Rangers/Gear/Normal -> Confirm (Play Gacha?) -> Summon Animation (Skip) -> Result.

- **Status cakupan: sebagian** — Menu sangat terduplikasi karena scroll (33 Gacha Menu + 17 Gear); summon animation hanya 1 state, belum ada multi-pull dan ruby/tiket tidak cukup.
- **States:** `72` (primary: `72`, unik layar+OCR: `13`, duplikat: `59`)
- **Transisi Sebelum -> Sesudah:** `71`
- **Cropped templates:** `9` di `templates/cropped/`
- **Sprite RGBA resmi:** `50` di `templates/sprites/`
- **Sumber video:** `01_screen-20261210-070210`, `06_screen-20261210-071903`, `07_screen-20261210-072044`

> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil `git clone` file itu bisa tidak ada (`asset_available: false` di `goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, dan sprite tetap tersedia. Di disk lokal, jalankan ulang `python tools/build_by_goal.py` untuk menyalin PNG-nya.

---

## States

| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |
|---|---|---|---|---|---|
| V01 S65 | `03:26.31` | **Gacha Menu** | `08_gacha` | [`v01_state_65_03m26s31_gacha_menu.png`](keyframes/v01_state_65_03m26s31_gacha_menu.png) | GACHA · 130 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V01 S66 | `03:30.09` | **Gacha Menu** (duplikat) | `08_gacha` | [`v01_state_66_03m30s09_gacha_menu.png`](keyframes/v01_state_66_03m30s09_gacha_menu.png) | GACHA · 130 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V01 S67 | `03:36.58` | **Gacha Menu** (duplikat) | `08_gacha` | [`v01_state_67_03m36s58_gacha_menu.png`](keyframes/v01_state_67_03m36s58_gacha_menu.png) | GACHA · 130 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V01 S68 | `03:40.54` | **Gacha Menu** (duplikat) | `08_gacha` | [`v01_state_68_03m40s54_gacha_menu.png`](keyframes/v01_state_68_03m40s54_gacha_menu.png) | GACHA · 130 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S02 | `00:08.38` | **Gacha Menu** | `08_gacha` | [`v06_state_02_00m08s38_gacha_menu.png`](keyframes/v06_state_02_00m08s38_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S03 | `00:10.40` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_03_00m10s40_gacha_menu.png`](keyframes/v06_state_03_00m10s40_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S04 | `00:11.91` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_04_00m11s91_gacha_menu.png`](keyframes/v06_state_04_00m11s91_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S05 | `00:18.27` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_05_00m18s27_gacha_menu.png`](keyframes/v06_state_05_00m18s27_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S06 | `00:20.09` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_06_00m20s09_gacha_menu.png`](keyframes/v06_state_06_00m20s09_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S07 | `00:20.49` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_07_00m20s49_gacha_menu.png`](keyframes/v06_state_07_00m20s49_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S08 | `00:22.11` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_08_00m22s11_gacha_menu.png`](keyframes/v06_state_08_00m22s11_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S09 | `00:24.94` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_09_00m24s94_gacha_menu.png`](keyframes/v06_state_09_00m24s94_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S10 | `00:26.35` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_10_00m26s35_gacha_menu.png`](keyframes/v06_state_10_00m26s35_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S11 | `00:27.97` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_11_00m27s97_gacha_menu.png`](keyframes/v06_state_11_00m27s97_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S12 | `00:30.69` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_12_00m30s69_gacha_menu.png`](keyframes/v06_state_12_00m30s69_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S13 | `00:32.00` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_13_00m32s00_gacha_menu.png`](keyframes/v06_state_13_00m32s00_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S14 | `00:34.93` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_14_00m34s93_gacha_menu.png`](keyframes/v06_state_14_00m34s93_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S15 | `00:35.94` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_15_00m35s94_gacha_menu.png`](keyframes/v06_state_15_00m35s94_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S16 | `00:36.45` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_16_00m36s45_gacha_menu.png`](keyframes/v06_state_16_00m36s45_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S17 | `00:37.76` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_17_00m37s76_gacha_menu.png`](keyframes/v06_state_17_00m37s76_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S18 | `00:41.70` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_18_00m41s70_gacha_menu.png`](keyframes/v06_state_18_00m41s70_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S19 | `00:43.21` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_19_00m43s21_gacha_menu.png`](keyframes/v06_state_19_00m43s21_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S20 | `00:45.33` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_20_00m45s33_gacha_menu.png`](keyframes/v06_state_20_00m45s33_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S21 | `00:48.56` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_21_00m48s56_gacha_menu.png`](keyframes/v06_state_21_00m48s56_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S22 | `00:49.87` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_22_00m49s87_gacha_menu.png`](keyframes/v06_state_22_00m49s87_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S23 | `00:54.21` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_23_00m54s21_gacha_menu.png`](keyframes/v06_state_23_00m54s21_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S24 | `01:01.79` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_24_01m01s79_gacha_menu.png`](keyframes/v06_state_24_01m01s79_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · EVENT · OddsUPfortheLatestFire/Water/Wood |
| V06 S25 | `01:09.76` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_25_01m09s76_gacha_menu.png`](keyframes/v06_state_25_01m09s76_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · EVENT · OddsUPfortheLatestFire/Water/Wood |
| V06 S26 | `01:17.33` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_26_01m17s33_gacha_menu.png`](keyframes/v06_state_26_01m17s33_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · EVENT · 9-Star Super Leonard is here! |
| V06 S27 | `01:24.90` | **Gacha Menu (Normal / Friendship)** | `08_gacha` | [`v06_state_27_01m24s90_gacha_menu_normal_friendship.png`](keyframes/v06_state_27_01m24s90_gacha_menu_normal_friendship.png) | GACHA · 140 · 1,040 · SHOP · EVENT · UseFriendshipPoints |
| V06 S28 | `01:29.55` | **Gacha Menu (Gear)** | `08_gacha` | [`v06_state_28_01m29s55_gacha_menu_gear.png`](keyframes/v06_state_28_01m29s55_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1410:59 · EVENT |
| V06 S29 | `01:30.56` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_29_01m30s56_gacha_menu_gear.png`](keyframes/v06_state_29_01m30s56_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1410:59 · EVENT |
| V06 S30 | `01:31.97` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_30_01m31s97_gacha_menu_gear.png`](keyframes/v06_state_30_01m31s97_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S31 | `01:33.18` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_31_01m33s18_gacha_menu_gear.png`](keyframes/v06_state_31_01m33s18_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S32 | `01:34.80` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_32_01m34s80_gacha_menu_gear.png`](keyframes/v06_state_32_01m34s80_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S33 | `01:36.01` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_33_01m36s01_gacha_menu_gear.png`](keyframes/v06_state_33_01m36s01_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S34 | `01:36.82` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_34_01m36s82_gacha_menu_gear.png`](keyframes/v06_state_34_01m36s82_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S35 | `01:37.93` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_35_01m37s93_gacha_menu_gear.png`](keyframes/v06_state_35_01m37s93_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1110:59 · EVENT |
| V06 S36 | `01:40.05` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_36_01m40s05_gacha_menu_gear.png`](keyframes/v06_state_36_01m40s05_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1010:59 · EVENT |
| V06 S37 | `01:41.26` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_37_01m41s26_gacha_menu_gear.png`](keyframes/v06_state_37_01m41s26_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/1010:59 · EVENT |
| V06 S38 | `01:45.20` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_38_01m45s20_gacha_menu_gear.png`](keyframes/v06_state_38_01m45s20_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S39 | `01:46.71` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_39_01m46s71_gacha_menu_gear.png`](keyframes/v06_state_39_01m46s71_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S40 | `01:49.13` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_40_01m49s13_gacha_menu_gear.png`](keyframes/v06_state_40_01m49s13_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S41 | `01:49.44` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_41_01m49s44_gacha_menu_gear.png`](keyframes/v06_state_41_01m49s44_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S42 | `01:49.94` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_42_01m49s94_gacha_menu_gear.png`](keyframes/v06_state_42_01m49s94_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S43 | `01:50.95` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_43_01m50s95_gacha_menu_gear.png`](keyframes/v06_state_43_01m50s95_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S44 | `01:51.96` | **Gacha Menu (Gear)** (duplikat) | `08_gacha` | [`v06_state_44_01m51s96_gacha_menu_gear.png`](keyframes/v06_state_44_01m51s96_gacha_menu_gear.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V06 S45 | `01:55.90` | **Gacha Menu (Normal Gear)** | `08_gacha` | [`v06_state_45_01m55s90_gacha_menu_normal_gear.png`](keyframes/v06_state_45_01m55s90_gacha_menu_normal_gear.png) | GACHA · 140 · 1,040 · SHOP · EVENT · Use Friendship Points |
| V06 S46 | `02:12.86` | **Gacha Menu (Normal / Friendship)** (duplikat) | `08_gacha` | [`v06_state_46_02m12s86_gacha_menu_normal_friendship.png`](keyframes/v06_state_46_02m12s86_gacha_menu_normal_friendship.png) | GACHA · 140 · 1,040 · SHOP · EVENT · UseFriendshipPoints |
| V06 S47 | `02:13.87` | **Gacha Menu (Normal / Friendship)** (duplikat) | `08_gacha` | [`v06_state_47_02m13s87_gacha_menu_normal_friendship.png`](keyframes/v06_state_47_02m13s87_gacha_menu_normal_friendship.png) | GACHA · 140 · 1,040 · SHOP · EVENT · Use Friendship Points |
| V06 S48 | `02:14.88` | **Gacha Menu** (duplikat) | `08_gacha` | [`v06_state_48_02m14s88_gacha_menu.png`](keyframes/v06_state_48_02m14s88_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V07 S01 | `00:01.42` | **Gacha Menu** (duplikat) | `08_gacha` | [`v07_state_01_00m01s42_gacha_menu.png`](keyframes/v07_state_01_00m01s42_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V07 S02 | `00:03.76` | **Gacha Menu** (duplikat) | `08_gacha` | [`v07_state_02_00m03s76_gacha_menu.png`](keyframes/v07_state_02_00m03s76_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V07 S03 | `00:06.61` | **Popup: Gacha Confirm (Play Gacha?)** | `08_gacha` | [`v07_state_03_00m06s61_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_03_00m06s61_popup_gacha_confirm_play_gacha.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |
| V07 S04 | `00:09.55` | **Popup: Gacha Confirm (Play Gacha?)** (duplikat) | `08_gacha` | [`v07_state_04_00m09s55_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_04_00m09s55_popup_gacha_confirm_play_gacha.png) | GACHA · 140 · 1,040 · SHOP · 2026/12/2810:59 · EVENT |
| V07 S05 | `00:12.30` | **Gacha: Summon Animation** | `08_gacha` | [`v07_state_05_00m12s30_gacha_summon_animation.png`](keyframes/v07_state_05_00m12s30_gacha_summon_animation.png) | Skip > |
| V07 S06 | `00:24.60` | **Gacha: Result / Obtained Ranger & Gear** | `08_gacha` | [`v07_state_06_00m24s60_gacha_result_obtained_ranger_gear.png`](keyframes/v07_state_06_00m24s60_gacha_result_obtained_ranger_gear.png) | 140 · EVENT · Balance Ball · BOSS · 1/120 · Water |
| V07 S07 | `00:26.83` | **Gacha: Result / Obtained Ranger & Gear** (duplikat) | `08_gacha` | [`v07_state_07_00m26s83_gacha_result_obtained_ranger_gear.png`](keyframes/v07_state_07_00m26s83_gacha_result_obtained_ranger_gear.png) | 140 · EVENT · Balance Ball · BOSS · 1/120 · Water |
| V07 S08 | `00:27.95` | **Popup: Gacha Confirm (Play Gacha?)** | `08_gacha` | [`v07_state_08_00m27s95_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_08_00m27s95_popup_gacha_confirm_play_gacha.png) | 140 · EVENT · Play the gacha · I times? · COST · CANCEL |
| V07 S09 | `00:30.49` | **Popup: Gacha Confirm (Play Gacha?)** (duplikat) | `08_gacha` | [`v07_state_09_00m30s49_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_09_00m30s49_popup_gacha_confirm_play_gacha.png) | 140 · EVENT · Play the gacha · I times? · CANCEL · OK |
| V07 S10 | `00:39.74` | **Gacha: Result / Obtained Ranger & Gear** | `08_gacha` | [`v07_state_10_00m39s74_gacha_result_obtained_ranger_gear.png`](keyframes/v07_state_10_00m39s74_gacha_result_obtained_ranger_gear.png) | 140 · EVENT · Twins · Cony · 1/120 · Fire |
| V07 S11 | `00:41.27` | **Popup: Gacha Confirm (Play Gacha?)** (duplikat) | `08_gacha` | [`v07_state_11_00m41s27_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_11_00m41s27_popup_gacha_confirm_play_gacha.png) | 140 · EVENT · Play the gacha · I times? · COST · CANCEL |
| V07 S12 | `00:42.79` | **Popup: Gacha Confirm (Play Gacha?)** (duplikat) | `08_gacha` | [`v07_state_12_00m42s79_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_12_00m42s79_popup_gacha_confirm_play_gacha.png) | 140 · EVENT · Play the gacha · I times? · CANCEL · OK |
| V07 S13 | `00:50.62` | **Gacha: Result / Obtained Ranger & Gear** | `08_gacha` | [`v07_state_13_00m50s62_gacha_result_obtained_ranger_gear.png`](keyframes/v07_state_13_00m50s62_gacha_result_obtained_ranger_gear.png) | 140 · EVENT · Mozart · JAMES · 1/120 · Fire |
| V07 S14 | `00:52.14` | **Popup: Gacha Confirm (Play Gacha?)** (duplikat) | `08_gacha` | [`v07_state_14_00m52s14_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_14_00m52s14_popup_gacha_confirm_play_gacha.png) | 140 · EVENT · Play the gacha · I times? · COST · CANCEL |
| V07 S15 | `00:53.36` | **Popup: Gacha Confirm (Play Gacha?)** (duplikat) | `08_gacha` | [`v07_state_15_00m53s36_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_15_00m53s36_popup_gacha_confirm_play_gacha.png) | 140 · EVENT · Play the gacha · I times? · CANCEL · OK |
| V07 S16 | `01:02.71` | **Gacha: Result / Obtained Ranger & Gear** | `08_gacha` | [`v07_state_16_01m02s71_gacha_result_obtained_ranger_gear.png`](keyframes/v07_state_16_01m02s71_gacha_result_obtained_ranger_gear.png) | 140 · EVENT · High Schooler · Brown · LV · 1/140 |
| V07 S17 | `01:05.05` | **Popup: Gacha Confirm (Play Gacha?)** (duplikat) | `08_gacha` | [`v07_state_17_01m05s05_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_17_01m05s05_popup_gacha_confirm_play_gacha.png) | 140 · EVENT · Play the gacha · I times? · COST · CANCEL |
| V07 S18 | `01:06.78` | **Popup: Gacha Confirm (Play Gacha?)** (duplikat) | `08_gacha` | [`v07_state_18_01m06s78_popup_gacha_confirm_play_gacha.png`](keyframes/v07_state_18_01m06s78_popup_gacha_confirm_play_gacha.png) | 140 · EVENT · Play the gacha · I times? · CANCEL · OK |
| V07 S19 | `01:17.75` | **Gacha: Result / Obtained Ranger & Gear** | `08_gacha` | [`v07_state_19_01m17s75_gacha_result_obtained_ranger_gear.png`](keyframes/v07_state_19_01m17s75_gacha_result_obtained_ranger_gear.png) | 140 · EVENT · Wayward Traveler · Moon · LV · 1/120 |
| V07 S20 | `01:19.48` | **Gacha: Result / Obtained Ranger & Gear** (duplikat) | `08_gacha` | [`v07_state_20_01m19s48_gacha_result_obtained_ranger_gear.png`](keyframes/v07_state_20_01m19s48_gacha_result_obtained_ranger_gear.png) | 140 · EVENT · Wayward Traveler · Moon · 1/120 · Fire |
| V07 S21 | `01:27.41` | **Gacha Menu** (duplikat) | `08_gacha` | [`v07_state_21_01m27s41_gacha_menu.png`](keyframes/v07_state_21_01m27s41_gacha_menu.png) | GACHA · 140 · 1,040 · SHOP · ~2026/12/2810:59 · EVENT |

---

## Transisi Sebelum -> Sesudah

> `changed_center_*` adalah pusat area piksel yang berubah, **bukan titik tap** yang terverifikasi.

1. **V01 Step 64** `[03:25.59 -> 03:26.31]` (POPUP_CLOSE) — Tutup/dismiss popup [Lobby / Home Screen] -> lanjut ke [Gacha Menu]  
   - [`Sebelum`](before_after/v01_step_64_03m25s59_before.png) · [`Sesudah`](before_after/v01_step_64_03m26s31_after.png) · [`Kartu Perbandingan`](before_after/v01_step_64_compare.jpg)
2. **V01 Step 65** `[03:29.01 -> 03:30.09]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_65_03m29s01_before.png) · [`Sesudah`](before_after/v01_step_65_03m30s09_after.png) · [`Kartu Perbandingan`](before_after/v01_step_65_compare.jpg)
3. **V01 Step 66** `[03:31.53 -> 03:33.69]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_66_03m31s53_before.png) · [`Sesudah`](before_after/v01_step_66_03m33s69_after.png) · [`Kartu Perbandingan`](before_after/v01_step_66_compare.jpg)
4. **V01 Step 67** `[03:36.49 -> 03:38.47]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_67_03m36s49_before.png) · [`Sesudah`](before_after/v01_step_67_03m38s47_after.png) · [`Kartu Perbandingan`](before_after/v01_step_67_compare.jpg)
5. **V06 Step 01** `[00:00.30 -> 00:08.58]` (POPUP_CLOSE) — Tutup/dismiss popup [Lobby / Home Screen] -> lanjut ke [Gacha Menu]  
   - [`Sebelum`](before_after/v06_step_01_00m00s30_before.png) · [`Sesudah`](before_after/v06_step_01_00m08s58_after.png) · [`Kartu Perbandingan`](before_after/v06_step_01_compare.jpg)
6. **V06 Step 02** `[00:08.38 -> 00:10.50]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_02_00m08s38_before.png) · [`Sesudah`](before_after/v06_step_02_00m10s50_after.png) · [`Kartu Perbandingan`](before_after/v06_step_02_compare.jpg)
7. **V06 Step 03** `[00:10.90 -> 00:11.91]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_03_00m10s90_before.png) · [`Sesudah`](before_after/v06_step_03_00m11s91_after.png) · [`Kartu Perbandingan`](before_after/v06_step_03_compare.jpg)
8. **V06 Step 04** `[00:12.72 -> 00:14.03]` (UI_MOVEMENT) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_04_00m12s72_before.png) · [`Sesudah`](before_after/v06_step_04_00m14s03_after.png) · [`Kartu Perbandingan`](before_after/v06_step_04_compare.jpg)
9. **V06 Step 05** `[00:18.27 -> 00:19.18]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_05_00m18s27_before.png) · [`Sesudah`](before_after/v06_step_05_00m19s18_after.png) · [`Kartu Perbandingan`](before_after/v06_step_05_compare.jpg)
10. **V06 Step 06** `[00:19.89 -> 00:20.60]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_06_00m19s89_before.png) · [`Sesudah`](before_after/v06_step_06_00m20s60_after.png) · [`Kartu Perbandingan`](before_after/v06_step_06_compare.jpg)
11. **V06 Step 07** `[00:20.49 -> 00:21.60]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_07_00m20s49_before.png) · [`Sesudah`](before_after/v06_step_07_00m21s60_after.png) · [`Kartu Perbandingan`](before_after/v06_step_07_compare.jpg)
12. **V06 Step 08** `[00:22.92 -> 00:24.94]` (UI_MOVEMENT) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_08_00m22s92_before.png) · [`Sesudah`](before_after/v06_step_08_00m24s94_after.png) · [`Kartu Perbandingan`](before_after/v06_step_08_compare.jpg)
13. **V06 Step 09** `[00:24.94 -> 00:26.35]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_09_00m24s94_before.png) · [`Sesudah`](before_after/v06_step_09_00m26s35_after.png) · [`Kartu Perbandingan`](before_after/v06_step_09_compare.jpg)
14. **V06 Step 10** `[00:26.96 -> 00:27.97]` (UI_MOVEMENT) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_10_00m26s96_before.png) · [`Sesudah`](before_after/v06_step_10_00m27s97_after.png) · [`Kartu Perbandingan`](before_after/v06_step_10_compare.jpg)
15. **V06 Step 11** `[00:27.97 -> 00:29.18]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_11_00m27s97_before.png) · [`Sesudah`](before_after/v06_step_11_00m29s18_after.png) · [`Kartu Perbandingan`](before_after/v06_step_11_compare.jpg)
16. **V06 Step 12** `[00:30.49 -> 00:31.50]` (UI_MOVEMENT) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_12_00m30s49_before.png) · [`Sesudah`](before_after/v06_step_12_00m31s50_after.png) · [`Kartu Perbandingan`](before_after/v06_step_12_compare.jpg)
17. **V06 Step 13** `[00:33.62 -> 00:34.93]` (BUTTON_OR_TOGGLE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_13_00m33s62_before.png) · [`Sesudah`](before_after/v06_step_13_00m34s93_after.png) · [`Kartu Perbandingan`](before_after/v06_step_13_compare.jpg)
18. **V06 Step 14** `[00:34.93 -> 00:35.94]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_14_00m34s93_before.png) · [`Sesudah`](before_after/v06_step_14_00m35s94_after.png) · [`Kartu Perbandingan`](before_after/v06_step_14_compare.jpg)
19. **V06 Step 15** `[00:35.84 -> 00:36.55]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_15_00m35s84_before.png) · [`Sesudah`](before_after/v06_step_15_00m36s55_after.png) · [`Kartu Perbandingan`](before_after/v06_step_15_compare.jpg)
20. **V06 Step 16** `[00:36.45 -> 00:37.76]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_16_00m36s45_before.png) · [`Sesudah`](before_after/v06_step_16_00m37s76_after.png) · [`Kartu Perbandingan`](before_after/v06_step_16_compare.jpg)
21. **V06 Step 17** `[00:39.27 -> 00:40.28]` (UI_MOVEMENT) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_17_00m39s27_before.png) · [`Sesudah`](before_after/v06_step_17_00m40s28_after.png) · [`Kartu Perbandingan`](before_after/v06_step_17_compare.jpg)
22. **V06 Step 18** `[00:41.70 -> 00:42.70]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_18_00m41s70_before.png) · [`Sesudah`](before_after/v06_step_18_00m42s70_after.png) · [`Kartu Perbandingan`](before_after/v06_step_18_compare.jpg)
23. **V06 Step 19** `[00:43.21 -> 00:45.33]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_19_00m43s21_before.png) · [`Sesudah`](before_after/v06_step_19_00m45s33_after.png) · [`Kartu Perbandingan`](before_after/v06_step_19_compare.jpg)
24. **V06 Step 20** `[00:45.83 -> 00:48.56]` (UI_MOVEMENT) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_20_00m45s83_before.png) · [`Sesudah`](before_after/v06_step_20_00m48s56_after.png) · [`Kartu Perbandingan`](before_after/v06_step_20_compare.jpg)
25. **V06 Step 21** `[00:48.46 -> 00:49.47]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_21_00m48s46_before.png) · [`Sesudah`](before_after/v06_step_21_00m49s47_after.png) · [`Kartu Perbandingan`](before_after/v06_step_21_compare.jpg)
26. **V06 Step 22** `[00:50.28 -> 00:51.59]` (SCENE_CHANGE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_22_00m50s28_before.png) · [`Sesudah`](before_after/v06_step_22_00m51s59_after.png) · [`Kartu Perbandingan`](before_after/v06_step_22_compare.jpg)
27. **V06 Step 23** `[01:00.47 -> 01:01.38]` (SCENE_CHANGE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_23_01m00s47_before.png) · [`Sesudah`](before_after/v06_step_23_01m01s38_after.png) · [`Kartu Perbandingan`](before_after/v06_step_23_compare.jpg)
28. **V06 Step 24** `[01:05.62 -> 01:09.46]` (UI_MOVEMENT) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_24_01m05s62_before.png) · [`Sesudah`](before_after/v06_step_24_01m09s46_after.png) · [`Kartu Perbandingan`](before_after/v06_step_24_compare.jpg)
29. **V06 Step 25** `[01:09.76 -> 01:10.57]` (UI_MOVEMENT) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_25_01m09s76_before.png) · [`Sesudah`](before_after/v06_step_25_01m10s57_after.png) · [`Kartu Perbandingan`](before_after/v06_step_25_compare.jpg)
30. **V06 Step 26** `[01:17.03 -> 01:18.65]` (SCENE_CHANGE) — Navigasi / aksi dari [Gacha Menu] -> [Gacha Menu (Normal / Friendship)]  
   - [`Sebelum`](before_after/v06_step_26_01m17s03_before.png) · [`Sesudah`](before_after/v06_step_26_01m18s65_after.png) · [`Kartu Perbandingan`](before_after/v06_step_26_compare.jpg)
31. **V06 Step 27** `[01:25.31 -> 01:26.92]` (SCENE_CHANGE) — Navigasi / aksi dari [Gacha Menu (Normal / Friendship)] -> [Gacha Menu (Gear)]  
   - [`Sebelum`](before_after/v06_step_27_01m25s31_before.png) · [`Sesudah`](before_after/v06_step_27_01m26s92_after.png) · [`Kartu Perbandingan`](before_after/v06_step_27_compare.jpg)
32. **V06 Step 28** `[01:29.55 -> 01:30.56]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_28_01m29s55_before.png) · [`Sesudah`](before_after/v06_step_28_01m30s56_after.png) · [`Kartu Perbandingan`](before_after/v06_step_28_compare.jpg)
33. **V06 Step 29** `[01:30.56 -> 01:32.07]` (UI_MOVEMENT) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_29_01m30s56_before.png) · [`Sesudah`](before_after/v06_step_29_01m32s07_after.png) · [`Kartu Perbandingan`](before_after/v06_step_29_compare.jpg)
34. **V06 Step 30** `[01:31.97 -> 01:32.98]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_30_01m31s97_before.png) · [`Sesudah`](before_after/v06_step_30_01m32s98_after.png) · [`Kartu Perbandingan`](before_after/v06_step_30_compare.jpg)
35. **V06 Step 31** `[01:33.39 -> 01:34.80]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_31_01m33s39_before.png) · [`Sesudah`](before_after/v06_step_31_01m34s80_after.png) · [`Kartu Perbandingan`](before_after/v06_step_31_compare.jpg)
36. **V06 Step 32** `[01:34.80 -> 01:36.01]` (UI_MOVEMENT) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_32_01m34s80_before.png) · [`Sesudah`](before_after/v06_step_32_01m36s01_after.png) · [`Kartu Perbandingan`](before_after/v06_step_32_compare.jpg)
37. **V06 Step 33** `[01:36.01 -> 01:36.92]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_33_01m36s01_before.png) · [`Sesudah`](before_after/v06_step_33_01m36s92_after.png) · [`Kartu Perbandingan`](before_after/v06_step_33_compare.jpg)
38. **V06 Step 34** `[01:36.82 -> 01:37.93]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_34_01m36s82_before.png) · [`Sesudah`](before_after/v06_step_34_01m37s93_after.png) · [`Kartu Perbandingan`](before_after/v06_step_34_compare.jpg)
39. **V06 Step 35** `[01:38.74 -> 01:40.05]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_35_01m38s74_before.png) · [`Sesudah`](before_after/v06_step_35_01m40s05_after.png) · [`Kartu Perbandingan`](before_after/v06_step_35_compare.jpg)
40. **V06 Step 36** `[01:40.35 -> 01:41.26]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_36_01m40s35_before.png) · [`Sesudah`](before_after/v06_step_36_01m41s26_after.png) · [`Kartu Perbandingan`](before_after/v06_step_36_compare.jpg)
41. **V06 Step 37** `[01:43.38 -> 01:44.89]` (UI_MOVEMENT) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_37_01m43s38_before.png) · [`Sesudah`](before_after/v06_step_37_01m44s89_after.png) · [`Kartu Perbandingan`](before_after/v06_step_37_compare.jpg)
42. **V06 Step 38** `[01:45.20 -> 01:46.01]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_38_01m45s20_before.png) · [`Sesudah`](before_after/v06_step_38_01m46s01_after.png) · [`Kartu Perbandingan`](before_after/v06_step_38_compare.jpg)
43. **V06 Step 39** `[01:47.82 -> 01:49.13]` (BUTTON_OR_TOGGLE) — Toggle / klik kontrol UI [RANGERS, GEAR] pada [Gacha Menu (Gear)]  
   - [`Sebelum`](before_after/v06_step_39_01m47s82_before.png) · [`Sesudah`](before_after/v06_step_39_01m49s13_after.png) · [`Kartu Perbandingan`](before_after/v06_step_39_compare.jpg)
44. **V06 Step 40** `[01:49.03 -> 01:49.44]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_40_01m49s03_before.png) · [`Sesudah`](before_after/v06_step_40_01m49s44_after.png) · [`Kartu Perbandingan`](before_after/v06_step_40_compare.jpg)
45. **V06 Step 41** `[01:49.44 -> 01:50.14]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_41_01m49s44_before.png) · [`Sesudah`](before_after/v06_step_41_01m50s14_after.png) · [`Kartu Perbandingan`](before_after/v06_step_41_compare.jpg)
46. **V06 Step 42** `[01:50.14 -> 01:50.95]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_42_01m50s14_before.png) · [`Sesudah`](before_after/v06_step_42_01m50s95_after.png) · [`Kartu Perbandingan`](before_after/v06_step_42_compare.jpg)
47. **V06 Step 43** `[01:50.95 -> 01:51.96]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu (Gear) -> Gacha Menu (Gear) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_43_01m50s95_before.png) · [`Sesudah`](before_after/v06_step_43_01m51s96_after.png) · [`Kartu Perbandingan`](before_after/v06_step_43_compare.jpg)
48. **V06 Step 44** `[01:51.96 -> 01:52.97]` (SCENE_CHANGE) — Navigasi / aksi dari [Gacha Menu (Gear)] -> [Gacha Menu (Normal Gear)]  
   - [`Sebelum`](before_after/v06_step_44_01m51s96_before.png) · [`Sesudah`](before_after/v06_step_44_01m52s97_after.png) · [`Kartu Perbandingan`](before_after/v06_step_44_compare.jpg)
49. **V06 Step 45** `[02:10.34 -> 02:12.86]` (POPUP_OR_PANEL_UPDATE) — Navigasi / aksi dari [Gacha Menu (Normal Gear)] -> [Gacha Menu (Normal / Friendship)]  
   - [`Sebelum`](before_after/v06_step_45_02m10s34_before.png) · [`Sesudah`](before_after/v06_step_45_02m12s86_after.png) · [`Kartu Perbandingan`](before_after/v06_step_45_compare.jpg)
50. **V06 Step 46** `[02:12.76 -> 02:13.97]` (UI_MOVEMENT) — Gacha Menu (Normal / Friendship) -> Gacha Menu (Normal / Friendship) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v06_step_46_02m12s76_before.png) · [`Sesudah`](before_after/v06_step_46_02m13s97_after.png) · [`Kartu Perbandingan`](before_after/v06_step_46_compare.jpg)
51. **V06 Step 47** `[02:13.87 -> 02:14.98]` (SCENE_CHANGE) — Navigasi / aksi dari [Gacha Menu (Normal / Friendship)] -> [Gacha Menu]  
   - [`Sebelum`](before_after/v06_step_47_02m13s87_before.png) · [`Sesudah`](before_after/v06_step_47_02m14s98_after.png) · [`Kartu Perbandingan`](before_after/v06_step_47_compare.jpg)
52. **V07 Step 01** `[00:02.64 -> 00:03.56]` (POPUP_OR_PANEL_UPDATE) — Gacha Menu -> Gacha Menu (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v07_step_01_00m02s64_before.png) · [`Sesudah`](before_after/v07_step_01_00m03s56_after.png) · [`Kartu Perbandingan`](before_after/v07_step_01_compare.jpg)
53. **V07 Step 02** `[00:03.76 -> 00:05.08]` (POPUP_OPEN) — Popup terbuka: [Gacha Menu] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_02_00m03s76_before.png) · [`Sesudah`](before_after/v07_step_02_00m05s08_after.png) · [`Kartu Perbandingan`](before_after/v07_step_02_compare.jpg)
54. **V07 Step 03** `[00:08.23 -> 00:09.25]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_03_00m08s23_before.png) · [`Sesudah`](before_after/v07_step_03_00m09s25_after.png) · [`Kartu Perbandingan`](before_after/v07_step_03_compare.jpg)
55. **V07 Step 04** `[00:09.86 -> 00:12.40]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Summon Animation]  
   - [`Sebelum`](before_after/v07_step_04_00m09s86_before.png) · [`Sesudah`](before_after/v07_step_04_00m12s40_after.png) · [`Kartu Perbandingan`](before_after/v07_step_04_compare.jpg)
56. **V07 Step 05** `[00:12.30 -> 00:15.75]` (SCENE_CHANGE) — Navigasi / aksi dari [Gacha: Summon Animation] -> [Gacha: Result / Obtained Ranger & Gear]  
   - [`Sebelum`](before_after/v07_step_05_00m12s30_before.png) · [`Sesudah`](before_after/v07_step_05_00m15s75_after.png) · [`Kartu Perbandingan`](before_after/v07_step_05_compare.jpg)
57. **V07 Step 06** `[00:26.02 -> 00:26.83]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Gacha: Result / Obtained Ranger & Gear]  
   - [`Sebelum`](before_after/v07_step_06_00m26s02_before.png) · [`Sesudah`](before_after/v07_step_06_00m26s83_after.png) · [`Kartu Perbandingan`](before_after/v07_step_06_compare.jpg)
58. **V07 Step 07** `[00:26.83 -> 00:27.34]` (POPUP_OPEN) — Popup terbuka: [Gacha: Result / Obtained Ranger & Gear] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_07_00m26s83_before.png) · [`Sesudah`](before_after/v07_step_07_00m27s34_after.png) · [`Kartu Perbandingan`](before_after/v07_step_07_compare.jpg)
59. **V07 Step 08** `[00:29.48 -> 00:30.49]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_08_00m29s48_before.png) · [`Sesudah`](before_after/v07_step_08_00m30s49_after.png) · [`Kartu Perbandingan`](before_after/v07_step_08_compare.jpg)
60. **V07 Step 09** `[00:31.31 -> 00:37.00]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Result / Obtained Ranger & Gear]  
   - [`Sebelum`](before_after/v07_step_09_00m31s31_before.png) · [`Sesudah`](before_after/v07_step_09_00m37s00_after.png) · [`Kartu Perbandingan`](before_after/v07_step_09_compare.jpg)
61. **V07 Step 10** `[00:39.74 -> 00:40.55]` (POPUP_OPEN) — Popup terbuka: [Gacha: Result / Obtained Ranger & Gear] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_10_00m39s74_before.png) · [`Sesudah`](before_after/v07_step_10_00m40s55_after.png) · [`Kartu Perbandingan`](before_after/v07_step_10_compare.jpg)
62. **V07 Step 11** `[00:41.98 -> 00:42.79]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_11_00m41s98_before.png) · [`Sesudah`](before_after/v07_step_11_00m42s79_after.png) · [`Kartu Perbandingan`](before_after/v07_step_11_compare.jpg)
63. **V07 Step 12** `[00:43.81 -> 00:49.09]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Result / Obtained Ranger & Gear]  
   - [`Sebelum`](before_after/v07_step_12_00m43s81_before.png) · [`Sesudah`](before_after/v07_step_12_00m49s09_after.png) · [`Kartu Perbandingan`](before_after/v07_step_12_compare.jpg)
64. **V07 Step 13** `[00:50.62 -> 00:51.63]` (POPUP_OPEN) — Popup terbuka: [Gacha: Result / Obtained Ranger & Gear] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_13_00m50s62_before.png) · [`Sesudah`](before_after/v07_step_13_00m51s63_after.png) · [`Kartu Perbandingan`](before_after/v07_step_13_compare.jpg)
65. **V07 Step 14** `[00:52.85 -> 00:53.56]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_14_00m52s85_before.png) · [`Sesudah`](before_after/v07_step_14_00m53s56_after.png) · [`Kartu Perbandingan`](before_after/v07_step_14_compare.jpg)
66. **V07 Step 15** `[00:54.89 -> 01:00.48]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Result / Obtained Ranger & Gear]  
   - [`Sebelum`](before_after/v07_step_15_00m54s89_before.png) · [`Sesudah`](before_after/v07_step_15_01m00s48_after.png) · [`Kartu Perbandingan`](before_after/v07_step_15_compare.jpg)
67. **V07 Step 16** `[01:03.73 -> 01:04.64]` (POPUP_OPEN) — Popup terbuka: [Gacha: Result / Obtained Ranger & Gear] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_16_01m03s73_before.png) · [`Sesudah`](before_after/v07_step_16_01m04s64_after.png) · [`Kartu Perbandingan`](before_after/v07_step_16_compare.jpg)
68. **V07 Step 17** `[01:06.07 -> 01:06.78]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - [`Sebelum`](before_after/v07_step_17_01m06s07_before.png) · [`Sesudah`](before_after/v07_step_17_01m06s78_after.png) · [`Kartu Perbandingan`](before_after/v07_step_17_compare.jpg)
69. **V07 Step 18** `[01:07.59 -> 01:13.28]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Result / Obtained Ranger & Gear]  
   - [`Sebelum`](before_after/v07_step_18_01m07s59_before.png) · [`Sesudah`](before_after/v07_step_18_01m13s28_after.png) · [`Kartu Perbandingan`](before_after/v07_step_18_compare.jpg)
70. **V07 Step 19** `[01:18.97 -> 01:19.58]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Gacha: Result / Obtained Ranger & Gear]  
   - [`Sebelum`](before_after/v07_step_19_01m18s97_before.png) · [`Sesudah`](before_after/v07_step_19_01m19s58_after.png) · [`Kartu Perbandingan`](before_after/v07_step_19_compare.jpg)
71. **V07 Step 20** `[01:19.38 -> 01:20.80]` (SCENE_CHANGE) — Navigasi / aksi dari [Gacha: Result / Obtained Ranger & Gear] -> [Gacha Menu]  
   - [`Sebelum`](before_after/v07_step_20_01m19s38_before.png) · [`Sesudah`](before_after/v07_step_20_01m20s80_after.png) · [`Kartu Perbandingan`](before_after/v07_step_20_compare.jpg)

---

## Templates

- [`tab_rangers.png`](templates/cropped/tab_rangers.png) — `RANGERS` (conf 0.867, belum-diukur-di-screenshot-nyata)
- [`tab_gear.png`](templates/cropped/tab_gear.png) — `GEAR` (conf 0.793, perlu-ukur-ulang)
- [`btn_skip.png`](templates/cropped/btn_skip.png) — `Skip >` (conf 0.774, perlu-ukur-ulang)
- [`btn_once_more.png`](templates/cropped/btn_once_more.png) — `ONCEMORE` (conf 0.878, belum-diukur-di-screenshot-nyata)
- [`btn_go_to_team.png`](templates/cropped/btn_go_to_team.png) — `Go to Team` (conf 0.821, belum-diukur-di-screenshot-nyata)
- [`btn_history.png`](templates/cropped/btn_history.png) — `HISTORY` (conf 0.871, belum-diukur-di-screenshot-nyata)
- [`btn_cancel.png`](templates/cropped/btn_cancel.png) — `CANCEL` (conf 0.853, belum-diukur-di-screenshot-nyata)
- [`btn_ok.png`](templates/cropped/btn_ok.png) — `OK` (conf 0.647, perlu-ukur-ulang)
- [`btn_shop.png`](templates/cropped/btn_shop.png) — `SHOP` (conf 0.799, perlu-ukur-ulang)
- Sprite atlas `hd/gacha/gacha_ui`: 16 file di [`templates/sprites/hd__gacha__gacha_ui/`](templates/sprites/hd__gacha__gacha_ui/)
- Sprite atlas `hd/gacha/gacha_play_ui`: 28 file di [`templates/sprites/hd__gacha__gacha_play_ui/`](templates/sprites/hd__gacha__gacha_play_ui/)
- Sprite atlas `hd/gacha/gacha_play_ui2`: 4 file di [`templates/sprites/hd__gacha__gacha_play_ui2/`](templates/sprites/hd__gacha__gacha_play_ui2/)
- [`gachapanel__com_btn_bl01.png`](templates/sprites/_standalone/gachapanel__com_btn_bl01.png) (standalone)
- [`gachapanel__com_btn_purple.png`](templates/sprites/_standalone/gachapanel__com_btn_purple.png) (standalone)
