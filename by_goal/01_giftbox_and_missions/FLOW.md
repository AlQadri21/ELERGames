# Gift Box & Missions (`01_giftbox_and_missions`)

Gift Box (Accept All, unclaimed-gift alert) dan Daily/Event/Comeback Mission beserta popup Received Rewards dari klaimnya.

- **Status cakupan: sebagian** — Hanya dari Video 01; mission yang terekam Comeback/Event, belum ada Daily/Weekly Mission claim yang bersih; Accept All hanya 1 state konfirmasi.
- **States:** `19` (primary: `19`, unik layar+OCR: `16`, duplikat: `3`)
- **Transisi Sebelum -> Sesudah:** `23`
- **Cropped templates:** `6` di `templates/cropped/`
- **Sprite RGBA resmi:** `38` di `templates/sprites/`
- **Sumber video:** `01_screen-20261210-070210`

> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil `git clone` file itu bisa tidak ada (`asset_available: false` di `goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, dan sprite tetap tersedia. Di disk lokal, jalankan ulang `python tools/build_by_goal.py` untuk menyalin PNG-nya.

---

## States

| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |
|---|---|---|---|---|---|
| V01 S27 | `01:13.12` | **Popup: Comeback / Event Mission** | `01_giftbox_and_missions` | [`v01_state_27_01m13s12_popup_comeback_event_mission.png`](keyframes/v01_state_27_01m13s12_popup_comeback_event_mission.png) | 50,497.956 · EVENT · 28 · CumulativeLogin Special Mission · DPuzzleEvent · 120-Day Login Event! |
| V01 S28 | `01:14.56` | **Popup: Comeback / Event Mission** | `01_giftbox_and_missions` | [`v01_state_28_01m14s56_popup_comeback_event_mission.png`](keyframes/v01_state_28_01m14s56_popup_comeback_event_mission.png) | 50,497,956 · EVENT · 28 · CumulativeLogin Special Mission · Rangers&Gear · 120-Day Login Event! |
| V01 S42 | `02:12.29` | **Popup: Comeback / Event Mission** | `01_giftbox_and_missions` | [`v01_state_42_02m12s29_popup_comeback_event_mission.png`](keyframes/v01_state_42_02m12s29_popup_comeback_event_mission.png) | 50,497,956 · 28 · CollectionEvent · TIMELEFT6d15:59:16 · 18d3h · 1d |
| V01 S43 | `02:20.48` | **Popup: Comeback / Event Mission** | `01_giftbox_and_missions` | [`v01_state_43_02m20s48_popup_comeback_event_mission.png`](keyframes/v01_state_43_02m20s48_popup_comeback_event_mission.png) | 50,497,956 · 28 · FreeEventGacha · OTIMELEFT6d15:59:13 · 18d3h · 1d |
| V01 S44 | `02:24.98` | **Popup: Comeback / Event Mission** | `01_giftbox_and_missions` | [`v01_state_44_02m24s98_popup_comeback_event_mission.png`](keyframes/v01_state_44_02m24s98_popup_comeback_event_mission.png) | 50,497,956 · 28 · PuzzleEvent · TIMELEFT6d15:59:04 · 18d3h · 1d |
| V01 S45 | `02:25.71` | **Popup: Received Rewards** | `01_giftbox_and_missions` | [`v01_state_45_02m25s71_popup_received_rewards.png`](keyframes/v01_state_45_02m25s71_popup_received_rewards.png) | You got rewards. · 2d · Check your Gift Box! · Final Reward · Rewards obtained · Clea |
| V01 S46 | `02:27.60` | **Popup: Comeback / Event Mission** | `01_giftbox_and_missions` | [`v01_state_46_02m27s60_popup_comeback_event_mission.png`](keyframes/v01_state_46_02m27s60_popup_comeback_event_mission.png) | 50,497,956 · 28 · Rangers&Gear · TIMELEFT6d15:59:02 · 18d3h · 1d |
| V01 S47 | `02:31.65` | **Popup: Comeback / Event Mission** (duplikat) | `01_giftbox_and_missions` | [`v01_state_47_02m31s65_popup_comeback_event_mission.png`](keyframes/v01_state_47_02m31s65_popup_comeback_event_mission.png) | 50,497,956 · 28 · Rangers&Gear · TIMELEFT6d15:59:01 · 18d3h · 1d |
| V01 S48 | `02:32.82` | **Popup: Comeback / Event Mission** (duplikat) | `01_giftbox_and_missions` | [`v01_state_48_02m32s82_popup_comeback_event_mission.png`](keyframes/v01_state_48_02m32s82_popup_comeback_event_mission.png) | 50,497,956 · 28 · CollectionEvent · @TIMELEFT6d15:58:57 · 18d3h · 1d |
| V01 S49 | `02:34.71` | **Popup: Received Rewards** | `01_giftbox_and_missions` | [`v01_state_49_02m34s71_popup_received_rewards.png`](keyframes/v01_state_49_02m34s71_popup_received_rewards.png) | You got rewards. · 1d · 2d · Check your Gift Box! · Final Reward · Clea |
| V01 S50 | `02:36.33` | **Popup: Comeback / Event Mission** | `01_giftbox_and_missions` | [`v01_state_50_02m36s33_popup_comeback_event_mission.png`](keyframes/v01_state_50_02m36s33_popup_comeback_event_mission.png) | 50,497.956 · 28 · CollectionEvent · @TIMELEFT6d15:58:53 · 18d3h · 1d |
| V01 S51 | `02:37.95` | **Popup: Received Rewards** | `01_giftbox_and_missions` | [`v01_state_51_02m37s95_popup_received_rewards.png`](keyframes/v01_state_51_02m37s95_popup_received_rewards.png) | COMEBACK PLAYERS · You got rewards. · 1d · 2d · Check your Gift Box! · Final Reward |
| V01 S52 | `02:41.55` | **Popup: Comeback / Event Mission** (duplikat) | `01_giftbox_and_missions` | [`v01_state_52_02m41s55_popup_comeback_event_mission.png`](keyframes/v01_state_52_02m41s55_popup_comeback_event_mission.png) | 50,497,956 · 28 · FreeEventGacha · TIMELEFT6d15:58:49 · 18d3h · 2d |
| V01 S54 | `02:48.13` | **Popup: Gift Box** | `01_giftbox_and_missions` | [`v01_state_54_02m48s13_popup_gift_box.png`](keyframes/v01_state_54_02m48s13_popup_gift_box.png) | UMASTER · 50.497.956 · LEVEL · GIFT BOX · 28 · NEWS |
| V01 S56 | `02:54.34` | **Popup: Gift Box Confirm (Accept All?)** | `01_giftbox_and_missions` | [`v01_state_56_02m54s34_popup_gift_box_confirm_accept_all.png`](keyframes/v01_state_56_02m54s34_popup_gift_box_confirm_accept_all.png) | GIFT BOX · NEW · FRIENDSHIP · GIFT · POINTS · 003:58:37 |
| V01 S57 | `02:55.33` | **Popup: Gift Box** | `01_giftbox_and_missions` | [`v01_state_57_02m55s33_popup_gift_box.png`](keyframes/v01_state_57_02m55s33_popup_gift_box.png) | 50.497.956 · GIFT BOX · NEW · FRIENDSHIP · 28 · GIFT |
| V01 S58 | `02:58.57` | **Popup: Unclaimed Gift Alert** | `01_giftbox_and_missions` | [`v01_state_58_02m58s57_popup_unclaimed_gift_alert.png`](keyframes/v01_state_58_02m58s57_popup_unclaimed_gift_alert.png) | GIFT BOX · NEW · FRIENDSHIP · GIFT · POINTS · 003:58:33 |
| V01 S59 | `02:59.02` | **Popup: Gift Box** | `01_giftbox_and_missions` | [`v01_state_59_02m59s02_popup_gift_box.png`](keyframes/v01_state_59_02m59s02_popup_gift_box.png) | GIFT BOX · NEW · FRIENDSHIP · 28 · NEWS · GIFT |
| V01 S60 | `03:03.89` | **Popup: Gift Box** | `01_giftbox_and_missions` | [`v01_state_60_03m03s89_popup_gift_box.png`](keyframes/v01_state_60_03m03s89_popup_gift_box.png) | 50,497.956 · GIFT BOX · NEW · FRIENDSHIP · 28 · NEWS |

---

## Transisi Sebelum -> Sesudah

> `changed_center_*` adalah pusat area piksel yang berubah, **bukan titik tap** yang terverifikasi.

1. **V01 Step 26** `[01:12.04 -> 01:13.12]` (SCENE_CHANGE) — Navigasi / aksi dari [Popup: Event Notice Banner] -> [Popup: Comeback / Event Mission]  
   - [`Sebelum`](before_after/v01_step_26_01m12s04_before.png) · [`Sesudah`](before_after/v01_step_26_01m13s12_after.png) · [`Kartu Perbandingan`](before_after/v01_step_26_compare.jpg)
2. **V01 Step 27** `[01:13.12 -> 01:14.20]` (BUTTON_OR_TOGGLE) — Popup: Comeback / Event Mission -> Popup: Comeback / Event Mission (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_27_01m13s12_before.png) · [`Sesudah`](before_after/v01_step_27_01m14s20_after.png) · [`Kartu Perbandingan`](before_after/v01_step_27_compare.jpg)
3. **V01 Step 28** `[01:16.45 -> 01:17.63]` (SCENE_CHANGE) — Navigasi / aksi dari [Popup: Comeback / Event Mission] -> [Popup: In-Game News / Notice Board]  
   - [`Sebelum`](before_after/v01_step_28_01m16s45_before.png) · [`Sesudah`](before_after/v01_step_28_01m17s63_after.png) · [`Kartu Perbandingan`](before_after/v01_step_28_compare.jpg)
4. **V01 Step 41** `[02:06.70 -> 02:12.29]` (POPUP_OPEN) — Popup terbuka: [Lobby / Home Screen] -> [Popup: Comeback / Event Mission]  
   - [`Sebelum`](before_after/v01_step_41_02m06s70_before.png) · [`Sesudah`](before_after/v01_step_41_02m12s29_after.png) · [`Kartu Perbandingan`](before_after/v01_step_41_compare.jpg)
5. **V01 Step 42** `[02:12.20 -> 02:12.92]` (POPUP_OR_PANEL_UPDATE) — Popup: Comeback / Event Mission -> Popup: Comeback / Event Mission (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_42_02m12s20_before.png) · [`Sesudah`](before_after/v01_step_42_02m12s92_after.png) · [`Kartu Perbandingan`](before_after/v01_step_42_compare.jpg)
6. **V01 Step 43** `[02:24.26 -> 02:24.98]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Comeback / Event Mission]  
   - [`Sebelum`](before_after/v01_step_43_02m24s26_before.png) · [`Sesudah`](before_after/v01_step_43_02m24s98_after.png) · [`Kartu Perbandingan`](before_after/v01_step_43_compare.jpg)
7. **V01 Step 44** `[02:24.89 -> 02:25.71]` (POPUP_OPEN) — Popup terbuka: [Popup: Comeback / Event Mission] -> [Popup: Received Rewards]  
   - [`Sebelum`](before_after/v01_step_44_02m24s89_before.png) · [`Sesudah`](before_after/v01_step_44_02m25s71_after.png) · [`Kartu Perbandingan`](before_after/v01_step_44_compare.jpg)
8. **V01 Step 45** `[02:25.62 -> 02:26.43]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Comeback / Event Mission]  
   - [`Sebelum`](before_after/v01_step_45_02m25s62_before.png) · [`Sesudah`](before_after/v01_step_45_02m26s43_after.png) · [`Kartu Perbandingan`](before_after/v01_step_45_compare.jpg)
9. **V01 Step 46** `[02:30.93 -> 02:31.65]` (POPUP_OR_PANEL_UPDATE) — Popup: Comeback / Event Mission -> Popup: Comeback / Event Mission (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_46_02m30s93_before.png) · [`Sesudah`](before_after/v01_step_46_02m31s65_after.png) · [`Kartu Perbandingan`](before_after/v01_step_46_compare.jpg)
10. **V01 Step 47** `[02:31.56 -> 02:32.10]` (BUTTON_OR_TOGGLE) — Toggle / klik kontrol UI [GET, GO] pada [Popup: Comeback / Event Mission]  
   - [`Sebelum`](before_after/v01_step_47_02m31s56_before.png) · [`Sesudah`](before_after/v01_step_47_02m32s10_after.png) · [`Kartu Perbandingan`](before_after/v01_step_47_compare.jpg)
11. **V01 Step 48** `[02:32.82 -> 02:33.90]` (POPUP_OPEN) — Popup terbuka: [Popup: Comeback / Event Mission] -> [Popup: Received Rewards]  
   - [`Sebelum`](before_after/v01_step_48_02m32s82_before.png) · [`Sesudah`](before_after/v01_step_48_02m33s90_after.png) · [`Kartu Perbandingan`](before_after/v01_step_48_compare.jpg)
12. **V01 Step 49** `[02:34.89 -> 02:35.97]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Comeback / Event Mission]  
   - [`Sebelum`](before_after/v01_step_49_02m34s89_before.png) · [`Sesudah`](before_after/v01_step_49_02m35s97_after.png) · [`Kartu Perbandingan`](before_after/v01_step_49_compare.jpg)
13. **V01 Step 50** `[02:36.24 -> 02:37.23]` (POPUP_OPEN) — Popup terbuka: [Popup: Comeback / Event Mission] -> [Popup: Received Rewards]  
   - [`Sebelum`](before_after/v01_step_50_02m36s24_before.png) · [`Sesudah`](before_after/v01_step_50_02m37s23_after.png) · [`Kartu Perbandingan`](before_after/v01_step_50_compare.jpg)
14. **V01 Step 51** `[02:37.95 -> 02:38.85]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Comeback / Event Mission]  
   - [`Sebelum`](before_after/v01_step_51_02m37s95_before.png) · [`Sesudah`](before_after/v01_step_51_02m38s85_after.png) · [`Kartu Perbandingan`](before_after/v01_step_51_compare.jpg)
15. **V01 Step 52** `[02:42.18 -> 02:47.68]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Comeback / Event Mission] -> lanjut ke [Lobby / Home Screen]  
   - [`Sebelum`](before_after/v01_step_52_02m42s18_before.png) · [`Sesudah`](before_after/v01_step_52_02m47s68_after.png) · [`Kartu Perbandingan`](before_after/v01_step_52_compare.jpg)
16. **V01 Step 53** `[02:47.59 -> 02:48.13]` (POPUP_OPEN) — Popup terbuka: [Lobby / Home Screen] -> [Popup: Gift Box]  
   - [`Sebelum`](before_after/v01_step_53_02m47s59_before.png) · [`Sesudah`](before_after/v01_step_53_02m48s13_after.png) · [`Kartu Perbandingan`](before_after/v01_step_53_compare.jpg)
17. **V01 Step 54** `[02:48.13 -> 02:48.85]` (SCENE_CHANGE) — Navigasi / aksi dari [Popup: Gift Box] -> [Lobby / Home Screen]  
   - [`Sebelum`](before_after/v01_step_54_02m48s13_before.png) · [`Sesudah`](before_after/v01_step_54_02m48s85_after.png) · [`Kartu Perbandingan`](before_after/v01_step_54_compare.jpg)
18. **V01 Step 55** `[02:50.74 -> 02:51.55]` (POPUP_OPEN) — Popup terbuka: [Lobby / Home Screen] -> [Popup: Gift Box Confirm (Accept All?)]  
   - [`Sebelum`](before_after/v01_step_55_02m50s74_before.png) · [`Sesudah`](before_after/v01_step_55_02m51s55_after.png) · [`Kartu Perbandingan`](before_after/v01_step_55_compare.jpg)
19. **V01 Step 56** `[02:54.34 -> 02:55.33]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Gift Box Confirm (Accept All?)] -> lanjut ke [Popup: Gift Box]  
   - [`Sebelum`](before_after/v01_step_56_02m54s34_before.png) · [`Sesudah`](before_after/v01_step_56_02m55s33_after.png) · [`Kartu Perbandingan`](before_after/v01_step_56_compare.jpg)
20. **V01 Step 57** `[02:55.24 -> 02:56.23]` (POPUP_OPEN) — Popup terbuka: [Popup: Gift Box] -> [Popup: Unclaimed Gift Alert]  
   - [`Sebelum`](before_after/v01_step_57_02m55s24_before.png) · [`Sesudah`](before_after/v01_step_57_02m56s23_after.png) · [`Kartu Perbandingan`](before_after/v01_step_57_compare.jpg)
21. **V01 Step 58** `[02:58.39 -> 02:59.02]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Unclaimed Gift Alert] -> lanjut ke [Popup: Gift Box]  
   - [`Sebelum`](before_after/v01_step_58_02m58s39_before.png) · [`Sesudah`](before_after/v01_step_58_02m59s02_after.png) · [`Kartu Perbandingan`](before_after/v01_step_58_compare.jpg)
22. **V01 Step 59** `[02:58.93 -> 02:59.38]` (BUTTON_OR_TOGGLE) — Popup: Gift Box -> Popup: Gift Box (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_59_02m58s93_before.png) · [`Sesudah`](before_after/v01_step_59_02m59s38_after.png) · [`Kartu Perbandingan`](before_after/v01_step_59_compare.jpg)
23. **V01 Step 60** `[03:03.80 -> 03:05.78]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Gift Box] -> lanjut ke [Lobby / Home Screen]  
   - [`Sebelum`](before_after/v01_step_60_03m03s80_before.png) · [`Sesudah`](before_after/v01_step_60_03m05s78_after.png) · [`Kartu Perbandingan`](before_after/v01_step_60_compare.jpg)

---

## Templates

- [`btn_accept.png`](templates/cropped/btn_accept.png) — `ACCEPT` (conf 0.848, belum-diukur-di-screenshot-nyata)
- [`btn_accept_all.png`](templates/cropped/btn_accept_all.png) — `ACCEPT ALL` (conf 0.892, belum-diukur-di-screenshot-nyata)
- [`btn_get.png`](templates/cropped/btn_get.png) — `GET` (conf 0.745, perlu-ukur-ulang)
- [`btn_go.png`](templates/cropped/btn_go.png) — `GO` (conf 0.607, perlu-ukur-ulang)
- [`nav_giftbox.png`](templates/cropped/nav_giftbox.png) — `GIFTBOX` (conf 0.854, belum-diukur-di-screenshot-nyata)
- [`nav_mission.png`](templates/cropped/nav_mission.png) — `MISSION` (conf 0.865, belum-diukur-di-screenshot-nyata)
- Sprite atlas `rewardbox/rewardbox`: 27 file di [`templates/sprites/rewardbox__rewardbox/`](templates/sprites/rewardbox__rewardbox/)
- Sprite atlas `rewardbox/ml_rewardbox_en`: 8 file di [`templates/sprites/rewardbox__ml_rewardbox_en/`](templates/sprites/rewardbox__ml_rewardbox_en/)
- Sprite atlas `event_mission_ver2/event_mission_ver2`: 2 file di [`templates/sprites/event_mission_ver2__event_mission_ver2/`](templates/sprites/event_mission_ver2__event_mission_ver2/)
- Sprite atlas `event_mission_ver2/ml_event_mission_ver2_en`: 1 file di [`templates/sprites/event_mission_ver2__ml_event_mission_ver2_en/`](templates/sprites/event_mission_ver2__ml_event_mission_ver2_en/)
