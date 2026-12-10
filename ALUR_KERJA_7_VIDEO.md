# Master Alur Kerja & Katalog Foto Template (7 Video LINE Rangers)

Dokumen ini merangkum ekstraksi foto **State Terbaik (Keyframes)** serta pasangan **Sebelum & Sesudah (`BEFORE -> AFTER`)** untuk setiap popup, tombol, tab, dan pergerakan layar dari seluruh 7 video di `C:\Bots\Template Line Rangers`, lengkap dengan pembacaan teks & koordinat otomatis berbasis **PaddleOCR (PP-OCR ONNX)**, auto-cropped button templates, dan **977 sprite UI resmi** dari `ranger-kiwi.com/res`.

## Ringkasan Ekstraksi

- **Total Video Dianalisis:** `7` video (`19 menit 06 detik`, `65,871` total frames @ ~57 fps)
- **Total Keyframes State UI Bersih (Lossless PNG `2340x1080`):** `273` foto (panel notifikasi Android non-game telah disanitasi otomatis)
- **Total Pasang Transisi Sebelum & Sesudah:** `266` transisi (`532` foto PNG lossless + `266` kartu visual `compare.jpg`)
- **Total Auto-Cropped UI Button & Tab Templates (`cropped_templates/`):** `34` file PNG lossless siap pakai
- **Total Sprite UI Resmi Ter-unpack (`ranger-kiwi.com/res`):** `977` file RGBA PNG transparan + font resmi `linebold.ttf`
- **Interactive Visual Dashboard:** Buka [`INDEX_VIEWER.html`](./INDEX_VIEWER.html) langsung di browser (100% offline).

### Geometri Layar Penting (Redmi Note 8 Pro `begonia`)

| Parameter | Nilai | Catatan Otomasi FinalsLR |
|---|---|---|
| Resolusi Native Video | `2340 x 1080` | FHD+ 19.5:9 Landscape |
| Margin Hitam Kiri (Notch/Cutout) | `x = 0 .. 127` (`128 px`) | Jangan lakukan template match di area hitam ini |
| **Active Game Canvas** | **`x = 128 .. 2287, y = 0 .. 1079` (`2160 x 1080`)** | Rasio tepat `2:1` Cocos2d-x HD viewport |
| Margin Hitam Kanan | `x = 2288 .. 2339` (`52 px`) | Area bar sistem kanan |
| Rumus Konversi ke Profil `1920x1080` | `x_1920 = round((x_2340 - 128) * 1920 / 2160)` | `y_1080 = y_2340` (tinggi identik `1080 px`) |

---

## Indeks 7 Video & Ringkasan Alur Kerja

| No | File Video | Durasi | Tema / Fitur Game | States | Sebelum->Sesudah | Detail Alur |
|---|---|---|---|---|---|---|
| 01 | `screen-20261210-070210.mp4` | `03:45.15` | **Attendance & Login Popups -> Daily/Event Missions -> Special Stage -> Gift Box Claim** | `68` | `67` | [`WORKFLOW.md`](extracted/01_screen-20261210-070210/WORKFLOW.md) |
| 02 | `screen-20261210-070442.mp4` | `02:11.69` | **Main Stage & Battle -> Special Stage** | `25` | `24` | [`WORKFLOW.md`](extracted/02_screen-20261210-070442/WORKFLOW.md) |
| 03 | `screen-20261210-070939.mp4` | `04:30.50` | **Guild & Guild Raid** | `51` | `50` | [`WORKFLOW.md`](extracted/03_screen-20261210-070939/WORKFLOW.md) |
| 04 | `screen-20261210-071247.mp4` | `02:23.94` | **PVP League -> Friend Battle** | `28` | `27` | [`WORKFLOW.md`](extracted/04_screen-20261210-071247/WORKFLOW.md) |
| 05 | `screen-20261210-071531.mp4` | `02:27.38` | **Advent Stage & Battle** | `32` | `31` | [`WORKFLOW.md`](extracted/05_screen-20261210-071531/WORKFLOW.md) |
| 06 | `screen-20261210-071903.mp4` | `02:17.91` | **Gacha Menu (Rangers & Gear)** | `48` | `47` | [`WORKFLOW.md`](extracted/06_screen-20261210-071903/WORKFLOW.md) |
| 07 | `screen-20261210-072044.mp4` | `01:29.97` | **Gacha Summon & Result** | `21` | `20` | [`WORKFLOW.md`](extracted/07_screen-20261210-072044/WORKFLOW.md) |

---

## Katalog Auto-Cropped Button & Tab Templates (`cropped_templates/`)

| Template File | Label OCR | Confidence | Ukuran | Koordinat `2340x1080` | Koordinat `1920x1080` | Sumber Video |
|---|---|---|---|---|---|---|
| [`btn_accept.png`](cropped_templates/btn_accept.png) | `ACCEPT` | `0.848` | `218x76` | `(1711, 512)` | `(1407, 512)` | `01_screen-20261210-070210` |
| [`btn_accept_all.png`](cropped_templates/btn_accept_all.png) | `ACCEPT ALL` | `0.892` | `330x84` | `(1649, 926)` | `(1352, 926)` | `01_screen-20261210-070210` |
| [`btn_auto.png`](cropped_templates/btn_auto.png) | `AUTO` | `0.795` | `145x89` | `(675, 971)` | `(486, 971)` | `03_screen-20261210-070939` |
| [`btn_battle.png`](cropped_templates/btn_battle.png) | `BATTLE` | `0.853` | `274x89` | `(1687, 920)` | `(1386, 920)` | `04_screen-20261210-071247` |
| [`btn_cancel.png`](cropped_templates/btn_cancel.png) | `CANCEL` | `0.853` | `257x90` | `(1058, 813)` | `(827, 813)` | `07_screen-20261210-072044` |
| [`btn_defenders.png`](cropped_templates/btn_defenders.png) | `DEFENDERS` | `0.896` | `249x80` | `(1567, 694)` | `(1279, 694)` | `04_screen-20261210-071247` |
| [`btn_enter.png`](cropped_templates/btn_enter.png) | `ENTER` | `0.831` | `208x79` | `(2174, 779)` | `(1819, 779)` | `05_screen-20261210-071531` |
| [`btn_free.png`](cropped_templates/btn_free.png) | `FREE` | `0.795` | `133x62` | `(602, 999)` | `(421, 999)` | `02_screen-20261210-070442` |
| [`btn_friend_battle.png`](cropped_templates/btn_friend_battle.png) | `FRIENDBATTLE` | `0.875` | `418x85` | `(1687, 805)` | `(1386, 805)` | `04_screen-20261210-071247` |
| [`btn_get.png`](cropped_templates/btn_get.png) | `GET` | `0.745` | `182x88` | `(1425, 622)` | `(1153, 622)` | `01_screen-20261210-070210` |
| [`btn_go.png`](cropped_templates/btn_go.png) | `GO` | `0.607` | `159x65` | `(1425, 786)` | `(1153, 786)` | `01_screen-20261210-070210` |
| [`btn_go_to_team.png`](cropped_templates/btn_go_to_team.png) | `Go to Team` | `0.821` | `329x88` | `(1541, 882)` | `(1256, 882)` | `07_screen-20261210-072044` |
| [`btn_history.png`](cropped_templates/btn_history.png) | `HISTORY` | `0.871` | `199x78` | `(1855, 1023)` | `(1535, 1023)` | `07_screen-20261210-072044` |
| [`btn_next.png`](cropped_templates/btn_next.png) | `NEXT` | `0.797` | `246x106` | `(1205, 949)` | `(957, 949)` | `02_screen-20261210-070442` |
| [`btn_ok.png`](cropped_templates/btn_ok.png) | `OK` | `0.647` | `200x98` | `(864, 877)` | `(654, 877)` | `07_screen-20261210-072044` |
| [`btn_once_more.png`](cropped_templates/btn_once_more.png) | `ONCEMORE` | `0.878` | `321x90` | `(1213, 875)` | `(964, 875)` | `07_screen-20261210-072044` |
| [`btn_record.png`](cropped_templates/btn_record.png) | `RECORD` | `0.851` | `202x81` | `(1687, 556)` | `(1386, 556)` | `04_screen-20261210-071247` |
| [`btn_retry.png`](cropped_templates/btn_retry.png) | `RETRY` | `0.831` | `245x95` | `(903, 917)` | `(689, 917)` | `02_screen-20261210-070442` |
| [`btn_shop.png`](cropped_templates/btn_shop.png) | `SHOP` | `0.799` | `133x69` | `(1900, 57)` | `(1575, 57)` | `06_screen-20261210-071903` |
| [`btn_skip.png`](cropped_templates/btn_skip.png) | `Skip >` | `0.774` | `197x97` | `(2136, 987)` | `(1785, 987)` | `07_screen-20261210-072044` |
| [`btn_start.png`](cropped_templates/btn_start.png) | `START` | `0.825` | `308x108` | `(1752, 952)` | `(1444, 952)` | `02_screen-20261210-070442` |
| [`btn_swap_shop.png`](cropped_templates/btn_swap_shop.png) | `SWAPSHOP` | `0.874` | `263x75` | `(770, 853)` | `(571, 853)` | `03_screen-20261210-070939` |
| [`btn_x2.png`](cropped_templates/btn_x2.png) | `x2` | `0.556` | `119x89` | `(817, 973)` | `(612, 973)` | `03_screen-20261210-070939` |
| [`chk_dont_show_today.png`](cropped_templates/chk_dont_show_today.png) | `Don't show today.` | `0.923` | `517x79` | `(707, 993)` | `(515, 993)` | `01_screen-20261210-070210` |
| [`nav_friends.png`](cropped_templates/nav_friends.png) | `FRIENDS` | `0.869` | `158x141` | `(1397, 963)` | `(1128, 963)` | `01_screen-20261210-070210` |
| [`nav_giftbox.png`](cropped_templates/nav_giftbox.png) | `GIFTBOX` | `0.854` | `176x146` | `(1782, 967)` | `(1470, 967)` | `01_screen-20261210-070210` |
| [`nav_home.png`](cropped_templates/nav_home.png) | `HOME` | `0.794` | `160x158` | `(2177, 221)` | `(1821, 221)` | `01_screen-20261210-070210` |
| [`nav_mission.png`](cropped_templates/nav_mission.png) | `MISSION` | `0.865` | `162x141` | `(1587, 963)` | `(1297, 963)` | `03_screen-20261210-070939` |
| [`nav_my_team.png`](cropped_templates/nav_my_team.png) | `MYTEAM` | `0.854` | `170x141` | `(627, 963)` | `(444, 963)` | `05_screen-20261210-071531` |
| [`nav_upgrade.png`](cropped_templates/nav_upgrade.png) | `UPGRADE` | `0.869` | `168x141` | `(818, 963)` | `(613, 963)` | `05_screen-20261210-071531` |
| [`tab_friends.png`](cropped_templates/tab_friends.png) | `FRIENDS` | `0.871` | `243x77` | `(776, 214)` | `(576, 214)` | `05_screen-20261210-071531` |
| [`tab_gear.png`](cropped_templates/tab_gear.png) | `GEAR` | `0.793` | `164x74` | `(1860, 169)` | `(1540, 169)` | `06_screen-20261210-071903` |
| [`tab_rangers.png`](cropped_templates/tab_rangers.png) | `RANGERS` | `0.867` | `218x71` | `(1639, 169)` | `(1343, 169)` | `06_screen-20261210-071903` |
| [`tab_sidekick.png`](cropped_templates/tab_sidekick.png) | `SIDEKICK` | `0.877` | `259x78` | `(1356, 213)` | `(1092, 213)` | `05_screen-20261210-071531` |

---

## Video 01: `screen-20261210-070210.mp4` — Attendance & Login Popups -> Daily/Event Missions -> Special Stage -> Gift Box Claim

- **Folder Output:** [`extracted/01_screen-20261210-070210/`](./extracted/01_screen-20261210-070210/) ([Detail Lengkap `WORKFLOW.md`](./extracted/01_screen-20261210-070210/WORKFLOW.md))
- **Durasi:** `03:45.15` | **Keyframes:** `68` | **Transisi Sebelum/Sesudah:** `67`

### Urutan Alur Kerja (Step-by-Step State Machine)

1. **`[00:06.39 -> 00:07.56]` (SCENE_CHANGE)** — Navigasi / aksi dari [Popup: Attendance Event] -> [Popup: Login / Event Bonus]  
   - Pusat area berubah (bukan titik tap): Native `(1220, 530)` | Norm-1920 `(971, 530)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_01_00m06s39_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_01_00m07s56_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_01_compare.jpg)
2. **`[00:09.64 -> 00:10.18]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Login / Event Bonus]  
   - Pusat area berubah (bukan titik tap): Native `(1424, 372)` | Norm-1920 `(1152, 372)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_02_00m09s64_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_02_00m10s18_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_02_compare.jpg)
3. **`[00:10.09 -> 00:10.81]` (POPUP_OPEN)** — Popup terbuka: [Popup: Login / Event Bonus] -> [Popup: Received Rewards]  
   - Pusat area berubah (bukan titik tap): Native `(1172, 444)` | Norm-1920 `(928, 444)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_03_00m10s09_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_03_00m10s81_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_03_compare.jpg)
4. **`[00:12.70 -> 00:13.42]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Login / Event Bonus]  
   - Pusat area berubah (bukan titik tap): Native `(1172, 444)` | Norm-1920 `(928, 444)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_04_00m12s70_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_04_00m13s42_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_04_compare.jpg)
5. **`[00:15.40 -> 00:16.57]` (POPUP_OPEN)** — Popup terbuka: [Popup: Login / Event Bonus] -> [Popup: Received Rewards]  
   - Pusat area berubah (bukan titik tap): Native `(1172, 444)` | Norm-1920 `(928, 444)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_05_00m15s40_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_05_00m16s57_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_05_compare.jpg)
6. **`[00:17.92 -> 00:19.00]` (POPUP_CLOSE)** — Dismiss lapisan popup pada [Popup: Received Rewards]  
   - Pusat area berubah (bukan titik tap): Native `(1172, 438)` | Norm-1920 `(928, 438)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_06_00m17s92_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_06_00m19s00_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_06_compare.jpg)
7. **`[00:20.44 -> 00:21.61]` (POPUP_OPEN)** — Popup / dialog baru muncul pada [Popup: Received Rewards]  
   - Pusat area berubah (bukan titik tap): Native `(1172, 438)` | Norm-1920 `(928, 438)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_07_00m20s44_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_07_00m21s61_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_07_compare.jpg)
8. **`[00:24.31 -> 00:25.57]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1220, 534)` | Norm-1920 `(971, 534)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_08_00m24s31_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_08_00m25s57_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_08_compare.jpg)
9. **`[00:29.27 -> 00:30.98]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1190, 558)` | Norm-1920 `(944, 558)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_09_00m29s27_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_09_00m30s98_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_09_compare.jpg)
10. **`[00:33.50 -> 00:34.67]` (SCENE_CHANGE)** — Navigasi / aksi dari [Popup: Event Notice Banner] -> [Popup: Received Rewards]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 558)` | Norm-1920 `(955, 558)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_10_00m33s50_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_10_00m34s67_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_10_compare.jpg)
11. **`[00:35.66 -> 00:36.83]` (SCENE_CHANGE)** — Navigasi / aksi dari [Popup: Received Rewards] -> [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1220, 486)` | Norm-1920 `(971, 486)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_11_00m35s66_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_11_00m36s83_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_11_compare.jpg)
12. **`[00:40.79 -> 00:41.78]` (BUTTON_OR_TOGGLE)** — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(488, 996)` | Norm-1920 `(320, 996)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_12_00m40s79_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_12_00m41s78_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_12_compare.jpg)
13. **`[00:43.50 -> 00:44.76]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 558)` | Norm-1920 `(955, 558)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_13_00m43s50_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_13_00m44s76_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_13_compare.jpg)
14. **`[00:44.85 -> 00:46.02]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 558)` | Norm-1920 `(955, 558)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_14_00m44s85_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_14_00m46s02_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_14_compare.jpg)
15. **`[00:49.08 -> 00:49.71]` (BUTTON_OR_TOGGLE)** — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(488, 996)` | Norm-1920 `(320, 996)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_15_00m49s08_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_15_00m49s71_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_15_compare.jpg)
16. **`[00:52.59 -> 00:53.40]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1184, 570)` | Norm-1920 `(939, 570)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_16_00m52s59_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_16_00m53s40_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_16_compare.jpg)
17. **`[00:53.40 -> 00:54.57]` (BUTTON_OR_TOGGLE)** — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(488, 996)` | Norm-1920 `(320, 996)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_17_00m53s40_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_17_00m54s57_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_17_compare.jpg)
18. **`[00:56.37 -> 00:57.45]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 570)` | Norm-1920 `(955, 570)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_18_00m56s37_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_18_00m57s45_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_18_compare.jpg)
19. **`[00:57.45 -> 00:58.17]` (BUTTON_OR_TOGGLE)** — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(488, 996)` | Norm-1920 `(320, 996)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_19_00m57s45_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_19_00m58s17_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_19_compare.jpg)
20. **`[01:00.88 -> 01:01.78]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 564)` | Norm-1920 `(955, 564)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_20_01m00s88_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_20_01m01s78_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_20_compare.jpg)
21. **`[01:01.78 -> 01:02.77]` (BUTTON_OR_TOGGLE)** — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(488, 996)` | Norm-1920 `(320, 996)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_21_01m01s78_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_21_01m02s77_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_21_compare.jpg)
22. **`[01:04.75 -> 01:05.92]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 564)` | Norm-1920 `(955, 564)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_22_01m04s75_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_22_01m05s92_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_22_compare.jpg)
23. **`[01:05.74 -> 01:06.37]` (BUTTON_OR_TOGGLE)** — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(488, 996)` | Norm-1920 `(320, 996)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_23_01m05s74_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_23_01m06s37_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_23_compare.jpg)
24. **`[01:08.44 -> 01:09.61]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 564)` | Norm-1920 `(955, 564)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_24_01m08s44_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_24_01m09s61_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_24_compare.jpg)
25. **`[01:09.61 -> 01:10.51]` (BUTTON_OR_TOGGLE)** — Centang checkbox [Don't show today.] pada [Popup: Event Notice Banner]  
   - Pusat area berubah (bukan titik tap): Native `(488, 996)` | Norm-1920 `(320, 996)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_25_01m09s61_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_25_01m10s51_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_25_compare.jpg)
26. **`[01:12.04 -> 01:13.12]` (SCENE_CHANGE)** — Navigasi / aksi dari [Popup: Event Notice Banner] -> [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 558)` | Norm-1920 `(955, 558)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_26_01m12s04_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_26_01m13s12_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_26_compare.jpg)
27. **`[01:13.12 -> 01:14.20]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (488, 996) di [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(488, 996)` | Norm-1920 `(320, 996)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_27_01m13s12_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_27_01m14s20_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_27_compare.jpg)
28. **`[01:16.45 -> 01:17.63]` (SCENE_CHANGE)** — Navigasi / aksi dari [Popup: Comeback / Event Mission] -> [Popup: In-Game News / Notice Board]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 558)` | Norm-1920 `(955, 558)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_28_01m16s45_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_28_01m17s63_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_28_compare.jpg)
29. **`[01:21.59 -> 01:25.55]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: In-Game News / Notice Board] -> lanjut ke [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1220, 534)` | Norm-1920 `(971, 534)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_29_01m21s59_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_29_01m25s55_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_29_compare.jpg)
30. **`[01:28.79 -> 01:30.86]` (POPUP_OPEN)** — Popup terbuka: [Lobby / Home Screen] -> [Popup: Attendance Event]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_30_01m28s79_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_30_01m30s86_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_30_compare.jpg)
31. **`[01:35.10 -> 01:36.90]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Attendance Event] -> lanjut ke [Special Stage: Tutorial]  
   - Pusat area berubah (bukan titik tap): Native `(1130, 540)` | Norm-1920 `(891, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_31_01m35s10_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_31_01m36s90_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_31_compare.jpg)
32. **`[01:36.81 -> 01:37.44]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Special Stage: Tutorial]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 186)` | Norm-1920 `(960, 186)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_32_01m36s81_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_32_01m37s44_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_32_compare.jpg)
33. **`[01:39.15 -> 01:41.94]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Special Stage: Tutorial]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_33_01m39s15_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_33_01m41s94_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_33_compare.jpg)
34. **`[01:43.65 -> 01:46.17]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Special Stage: Tutorial]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 540)` | Norm-1920 `(955, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_34_01m43s65_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_34_01m46s17_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_34_compare.jpg)
35. **`[01:48.96 -> 01:50.04]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Special Stage: Tutorial]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_35_01m48s96_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_35_01m50s04_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_35_compare.jpg)
36. **`[01:51.12 -> 01:52.66]` (SCENE_CHANGE)** — Navigasi / aksi dari [Special Stage: Tutorial] -> [Special Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_36_01m51s12_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_36_01m52s66_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_36_compare.jpg)
37. **`[01:54.64 -> 01:55.27]` (UI_MOVEMENT)** — Navigasi / aksi dari [Special Stage Map] -> [Overlay: Quick Menu Dropdown]  
   - Pusat area berubah (bukan titik tap): Native `(1314, 492)` | Norm-1920 `(1054, 492)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_37_01m54s64_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_37_01m55s27_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_37_compare.jpg)
38. **`[02:02.11 -> 02:03.10]` (POPUP_OR_PANEL_UPDATE)** — Klik konfirmasi -> loading / menunggu respons server pada [Overlay: Quick Menu Dropdown]  
   - Pusat area berubah (bukan titik tap): Native `(1238, 714)` | Norm-1920 `(987, 714)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_38_02m02s11_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_38_02m03s10_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_38_compare.jpg)
39. **`[02:04.63 -> 02:05.71]` (POPUP_CLOSE)** — Tutup/dismiss popup [Overlay: Quick Menu Dropdown] -> lanjut ke [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_39_02m04s63_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_39_02m05s71_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_39_compare.jpg)
40. **`[02:05.62 -> 02:06.70]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1142, 390)` | Norm-1920 `(901, 390)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_40_02m05s62_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_40_02m06s70_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_40_compare.jpg)
41. **`[02:06.70 -> 02:12.29]` (POPUP_OPEN)** — Popup terbuka: [Lobby / Home Screen] -> [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_41_02m06s70_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_41_02m12s29_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_41_compare.jpg)
42. **`[02:12.20 -> 02:12.92]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 348)` | Norm-1920 `(960, 348)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_42_02m12s20_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_42_02m12s92_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_42_compare.jpg)
43. **`[02:24.26 -> 02:24.98]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 558)` | Norm-1920 `(955, 558)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_43_02m24s26_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_43_02m24s98_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_43_compare.jpg)
44. **`[02:24.89 -> 02:25.71]` (POPUP_OPEN)** — Popup terbuka: [Popup: Comeback / Event Mission] -> [Popup: Received Rewards]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 540)` | Norm-1920 `(965, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_44_02m24s89_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_44_02m25s71_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_44_compare.jpg)
45. **`[02:25.62 -> 02:26.43]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 540)` | Norm-1920 `(965, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_45_02m25s62_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_45_02m26s43_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_45_compare.jpg)
46. **`[02:30.93 -> 02:31.65]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(1052, 540)` | Norm-1920 `(821, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_46_02m30s93_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_46_02m31s65_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_46_compare.jpg)
47. **`[02:31.56 -> 02:32.10]` (BUTTON_OR_TOGGLE)** — Toggle / klik kontrol UI [GET, GO] pada [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(1136, 450)` | Norm-1920 `(896, 450)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_47_02m31s56_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_47_02m32s10_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_47_compare.jpg)
48. **`[02:32.82 -> 02:33.90]` (POPUP_OPEN)** — Popup terbuka: [Popup: Comeback / Event Mission] -> [Popup: Received Rewards]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 540)` | Norm-1920 `(965, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_48_02m32s82_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_48_02m33s90_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_48_compare.jpg)
49. **`[02:34.89 -> 02:35.97]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 540)` | Norm-1920 `(965, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_49_02m34s89_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_49_02m35s97_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_49_compare.jpg)
50. **`[02:36.24 -> 02:37.23]` (POPUP_OPEN)** — Popup terbuka: [Popup: Comeback / Event Mission] -> [Popup: Received Rewards]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 540)` | Norm-1920 `(965, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_50_02m36s24_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_50_02m37s23_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_50_compare.jpg)
51. **`[02:37.95 -> 02:38.85]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Received Rewards] -> lanjut ke [Popup: Comeback / Event Mission]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 540)` | Norm-1920 `(965, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_51_02m37s95_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_51_02m38s85_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_51_compare.jpg)
52. **`[02:42.18 -> 02:47.68]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Comeback / Event Mission] -> lanjut ke [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_52_02m42s18_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_52_02m47s68_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_52_compare.jpg)
53. **`[02:47.59 -> 02:48.13]` (POPUP_OPEN)** — Popup terbuka: [Lobby / Home Screen] -> [Popup: Gift Box]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_53_02m47s59_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_53_02m48s13_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_53_compare.jpg)
54. **`[02:48.13 -> 02:48.85]` (SCENE_CHANGE)** — Navigasi / aksi dari [Popup: Gift Box] -> [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 574)` | Norm-1920 `(960, 574)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_54_02m48s13_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_54_02m48s85_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_54_compare.jpg)
55. **`[02:50.74 -> 02:51.55]` (POPUP_OPEN)** — Popup terbuka: [Lobby / Home Screen] -> [Popup: Gift Box Confirm (Accept All?)]  
   - Pusat area berubah (bukan titik tap): Native `(1220, 540)` | Norm-1920 `(971, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_55_02m50s74_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_55_02m51s55_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_55_compare.jpg)
56. **`[02:54.34 -> 02:55.33]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Gift Box Confirm (Accept All?)] -> lanjut ke [Popup: Gift Box]  
   - Pusat area berubah (bukan titik tap): Native `(1226, 540)` | Norm-1920 `(976, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_56_02m54s34_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_56_02m55s33_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_56_compare.jpg)
57. **`[02:55.24 -> 02:56.23]` (POPUP_OPEN)** — Popup terbuka: [Popup: Gift Box] -> [Popup: Unclaimed Gift Alert]  
   - Pusat area berubah (bukan titik tap): Native `(1226, 540)` | Norm-1920 `(976, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_57_02m55s24_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_57_02m56s23_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_57_compare.jpg)
58. **`[02:58.39 -> 02:59.02]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Unclaimed Gift Alert] -> lanjut ke [Popup: Gift Box]  
   - Pusat area berubah (bukan titik tap): Native `(1220, 540)` | Norm-1920 `(971, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_58_02m58s39_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_58_02m59s02_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_58_compare.jpg)
59. **`[02:58.93 -> 02:59.38]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (752, 522) di [Popup: Gift Box]  
   - Pusat area berubah (bukan titik tap): Native `(752, 522)` | Norm-1920 `(555, 522)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_59_02m58s93_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_59_02m59s38_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_59_compare.jpg)
60. **`[03:03.80 -> 03:05.78]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Gift Box] -> lanjut ke [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_60_03m03s80_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_60_03m05s78_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_60_compare.jpg)
61. **`[03:05.60 -> 03:10.19]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1316, 344)` | Norm-1920 `(1056, 344)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_61_03m05s60_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_61_03m10s19_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_61_compare.jpg)
62. **`[03:12.44 -> 03:13.16]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(938, 432)` | Norm-1920 `(720, 432)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_62_03m12s44_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_62_03m13s16_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_62_compare.jpg)
63. **`[03:13.16 -> 03:25.68]` (UI_MOVEMENT)** — Klik konfirmasi -> loading / menunggu respons server pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1232, 410)` | Norm-1920 `(981, 410)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_63_03m13s16_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_63_03m25s68_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_63_compare.jpg)
64. **`[03:25.59 -> 03:26.31]` (POPUP_CLOSE)** — Tutup/dismiss popup [Lobby / Home Screen] -> lanjut ke [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_64_03m25s59_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_64_03m26s31_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_64_compare.jpg)
65. **`[03:29.01 -> 03:30.09]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 630)` | Norm-1920 `(960, 630)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_65_03m29s01_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_65_03m30s09_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_65_compare.jpg)
66. **`[03:31.53 -> 03:33.69]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 618)` | Norm-1920 `(960, 618)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_66_03m31s53_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_66_03m33s69_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_66_compare.jpg)
67. **`[03:36.49 -> 03:38.47]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 546)` | Norm-1920 `(960, 546)`  
   - Foto: [`Sebelum`](extracted/01_screen-20261210-070210/before_after/step_67_03m36s49_before.png) · [`Sesudah`](extracted/01_screen-20261210-070210/before_after/step_67_03m38s47_after.png) · [`Kartu Perbandingan`](extracted/01_screen-20261210-070210/before_after/step_67_compare.jpg)

---

## Video 02: `screen-20261210-070442.mp4` — Main Stage & Battle -> Special Stage

- **Folder Output:** [`extracted/02_screen-20261210-070442/`](./extracted/02_screen-20261210-070442/) ([Detail Lengkap `WORKFLOW.md`](./extracted/02_screen-20261210-070442/WORKFLOW.md))
- **Durasi:** `02:11.69` | **Keyframes:** `25` | **Transisi Sebelum/Sesudah:** `24`

### Urutan Alur Kerja (Step-by-Step State Machine)

1. **`[00:03.86 -> 00:21.09]` (SCENE_CHANGE)** — Navigasi / aksi dari [Lobby / Home Screen] -> [Main Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_01_00m03s86_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_01_00m21s09_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_01_compare.jpg)
2. **`[00:26.73 -> 00:28.40]` (SCENE_CHANGE)** — Navigasi / aksi dari [Main Stage Map] -> [Main Stage: Story Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_02_00m26s73_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_02_00m28s40_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_02_compare.jpg)
3. **`[00:28.40 -> 00:29.86]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Main Stage: Story Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 186)` | Norm-1920 `(960, 186)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_03_00m28s40_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_03_00m29s86_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_03_compare.jpg)
4. **`[00:31.22 -> 00:32.58]` (POPUP_OPEN)** — Popup terbuka: [Main Stage: Story Intro] -> [Stage: Tutorial (Repeat / Multiplier / Shortcut)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_04_00m31s22_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_04_00m32s58_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_04_compare.jpg)
5. **`[00:33.52 -> 00:34.77]` (POPUP_OPEN)** — Popup / dialog baru muncul pada [Stage: Tutorial (Repeat / Multiplier / Shortcut)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 660)` | Norm-1920 `(960, 660)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_05_00m33s52_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_05_00m34s77_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_05_compare.jpg)
6. **`[00:36.65 -> 00:38.22]` (POPUP_CLOSE)** — Dismiss lapisan popup pada [Stage: Tutorial (Repeat / Multiplier / Shortcut)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 654)` | Norm-1920 `(960, 654)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_06_00m36s65_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_06_00m38s22_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_06_compare.jpg)
7. **`[00:41.04 -> 00:41.87]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Stage: Tutorial (Repeat / Multiplier / Shortcut)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 654)` | Norm-1920 `(960, 654)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_07_00m41s04_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_07_00m41s87_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_07_compare.jpg)
8. **`[00:43.44 -> 00:44.90]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Stage: Tutorial (Repeat / Multiplier / Shortcut)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 654)` | Norm-1920 `(960, 654)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_08_00m43s44_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_08_00m44s90_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_08_compare.jpg)
9. **`[00:47.93 -> 00:48.97]` (POPUP_CLOSE)** — Tutup/dismiss popup [Stage: Tutorial (Repeat / Multiplier / Shortcut)] -> lanjut ke [Stage: Team & Item Setup]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 512)` | Norm-1920 `(960, 512)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_09_00m47s93_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_09_00m48s97_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_09_compare.jpg)
10. **`[00:50.64 -> 00:51.58]` (BUTTON_OR_TOGGLE)** — Toggle / klik kontrol UI [NEXT] pada [Stage: Team & Item Setup]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 966)` | Norm-1920 `(960, 966)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_10_00m50s64_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_10_00m51s58_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_10_compare.jpg)
11. **`[00:51.69 -> 00:52.84]` (SCENE_CHANGE)** — Navigasi / aksi dari [Stage: Team & Item Setup] -> [Stage: Select Friend Support]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 576)` | Norm-1920 `(960, 576)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_11_00m51s69_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_11_00m52s84_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_11_compare.jpg)
12. **`[00:54.72 -> 00:55.66]` (BUTTON_OR_TOGGLE)** — Toggle / klik kontrol UI [START] pada [Stage: Select Friend Support]  
   - Pusat area berubah (bukan titik tap): Native `(1640, 954)` | Norm-1920 `(1344, 954)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_12_00m54s72_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_12_00m55s66_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_12_compare.jpg)
13. **`[00:55.66 -> 00:58.06]` (SCENE_CHANGE)** — Klik konfirmasi -> loading / menunggu respons server pada [Stage: Select Friend Support]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 518)` | Norm-1920 `(960, 518)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_13_00m55s66_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_13_00m58s06_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_13_compare.jpg)
14. **`[00:58.37 -> 01:00.15]` (POPUP_CLOSE)** — Tutup/dismiss popup [Stage: Select Friend Support] -> lanjut ke [Battle Gameplay HUD]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_14_00m58s37_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_14_01m00s15_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_14_compare.jpg)
15. **`[01:01.50 -> 01:04.53]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Battle Gameplay HUD]  
   - Pusat area berubah (bukan titik tap): Native `(1052, 568)` | Norm-1920 `(821, 568)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_15_01m01s50_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_15_01m04s53_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_15_compare.jpg)
16. **`[01:04.53 -> 01:19.46]` (POPUP_OPEN)** — Popup terbuka: [Battle Gameplay HUD] -> [Battle Clear / Victory]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_16_01m04s53_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_16_01m19s46_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_16_compare.jpg)
17. **`[01:25.00 -> 01:30.95]` (POPUP_OPEN)** — Popup terbuka: [Battle Clear / Victory] -> [Battle Clear Bonus (Roulette)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_17_01m25s00_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_17_01m30s95_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_17_compare.jpg)
18. **`[01:30.95 -> 01:32.31]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Battle Clear Bonus (Roulette)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 528)` | Norm-1920 `(960, 528)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_18_01m30s95_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_18_01m32s31_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_18_compare.jpg)
19. **`[01:35.23 -> 01:37.53]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Battle Clear Bonus (Roulette)]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 696)` | Norm-1920 `(955, 696)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_19_01m35s23_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_19_01m37s53_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_19_compare.jpg)
20. **`[01:40.14 -> 01:43.17]` (POPUP_CLOSE)** — Dismiss lapisan popup pada [Battle Clear Bonus (Roulette)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 510)` | Norm-1920 `(960, 510)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_20_01m40s14_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_20_01m43s17_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_20_compare.jpg)
21. **`[01:42.96 -> 01:45.36]` (POPUP_CLOSE)** — Tutup/dismiss popup [Battle Clear Bonus (Roulette)] -> lanjut ke [Main Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 530)` | Norm-1920 `(960, 530)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_21_01m42s96_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_21_01m45s36_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_21_compare.jpg)
22. **`[01:48.49 -> 01:49.43]` (UI_MOVEMENT)** — Navigasi / aksi dari [Main Stage Map] -> [Overlay: Quick Menu Dropdown]  
   - Pusat area berubah (bukan titik tap): Native `(1554, 440)` | Norm-1920 `(1268, 440)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_22_01m48s49_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_22_01m49s43_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_22_compare.jpg)
23. **`[01:56.01 -> 01:56.85]` (POPUP_OR_PANEL_UPDATE)** — Klik konfirmasi -> loading / menunggu respons server pada [Overlay: Quick Menu Dropdown]  
   - Pusat area berubah (bukan titik tap): Native `(1520, 336)` | Norm-1920 `(1237, 336)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_23_01m56s01_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_23_01m56s85_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_23_compare.jpg)
24. **`[01:56.74 -> 01:58.20]` (POPUP_OPEN)** — Popup terbuka: [Overlay: Quick Menu Dropdown] -> [Special Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 530)` | Norm-1920 `(960, 530)`  
   - Foto: [`Sebelum`](extracted/02_screen-20261210-070442/before_after/step_24_01m56s74_before.png) · [`Sesudah`](extracted/02_screen-20261210-070442/before_after/step_24_01m58s20_after.png) · [`Kartu Perbandingan`](extracted/02_screen-20261210-070442/before_after/step_24_compare.jpg)

---

## Video 03: `screen-20261210-070939.mp4` — Guild & Guild Raid

- **Folder Output:** [`extracted/03_screen-20261210-070939/`](./extracted/03_screen-20261210-070939/) ([Detail Lengkap `WORKFLOW.md`](./extracted/03_screen-20261210-070939/WORKFLOW.md))
- **Durasi:** `04:30.50` | **Keyframes:** `51` | **Transisi Sebelum/Sesudah:** `50`

### Urutan Alur Kerja (Step-by-Step State Machine)

1. **`[00:08.67 -> 00:11.00]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_01_00m08s67_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_01_00m11s00_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_01_compare.jpg)
2. **`[00:11.00 -> 00:12.26]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1376, 410)` | Norm-1920 `(1109, 410)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_02_00m11s00_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_02_00m12s26_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_02_compare.jpg)
3. **`[00:12.05 -> 00:17.13]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_03_00m12s05_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_03_00m17s13_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_03_compare.jpg)
4. **`[00:16.92 -> 00:18.40]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1370, 402)` | Norm-1920 `(1104, 402)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_04_00m16s92_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_04_00m18s40_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_04_compare.jpg)
5. **`[00:18.82 -> 00:20.62]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1380, 410)` | Norm-1920 `(1113, 410)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_05_00m18s82_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_05_00m20s62_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_05_compare.jpg)
6. **`[00:20.51 -> 00:21.15]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1292, 194)` | Norm-1920 `(1035, 194)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_06_00m20s51_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_06_00m21s15_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_06_compare.jpg)
7. **`[00:21.99 -> 00:23.68]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1304, 426)` | Norm-1920 `(1045, 426)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_07_00m21s99_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_07_00m23s68_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_07_compare.jpg)
8. **`[00:23.68 -> 00:25.06]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1352, 410)` | Norm-1920 `(1088, 410)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_08_00m23s68_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_08_00m25s06_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_08_compare.jpg)
9. **`[00:25.16 -> 00:26.64]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1328, 282)` | Norm-1920 `(1067, 282)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_09_00m25s16_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_09_00m26s64_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_09_compare.jpg)
10. **`[00:26.54 -> 00:28.76]` (SCENE_CHANGE)** — Navigasi / aksi dari [Lobby / Home Screen] -> [Tutorial / NPC Dialog]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_10_00m26s54_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_10_00m28s76_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_10_compare.jpg)
11. **`[00:30.45 -> 00:32.57]` (POPUP_OPEN)** — Popup / dialog baru muncul pada [Tutorial / NPC Dialog]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_11_00m30s45_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_11_00m32s57_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_11_compare.jpg)
12. **`[00:34.05 -> 00:36.16]` (SCENE_CHANGE)** — Navigasi / aksi dari [Tutorial / NPC Dialog] -> [Guild: Story Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_12_00m34s05_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_12_00m36s16_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_12_compare.jpg)
13. **`[00:38.70 -> 00:39.97]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (1196, 960) di [Guild: Story Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1196, 960)` | Norm-1920 `(949, 960)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_13_00m38s70_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_13_00m39s97_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_13_compare.jpg)
14. **`[00:40.71 -> 00:41.66]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Guild: Story Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_14_00m40s71_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_14_00m41s66_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_14_compare.jpg)
15. **`[00:41.66 -> 00:43.03]` (SCENE_CHANGE)** — Navigasi / aksi dari [Guild: Story Intro] -> [Loading Overlay]  
   - Pusat area berubah (bukan titik tap): Native `(1154, 562)` | Norm-1920 `(912, 562)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_15_00m41s66_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_15_00m43s03_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_15_compare.jpg)
16. **`[00:42.93 -> 00:43.88]` (POPUP_OPEN)** — Popup terbuka: [Loading Overlay] -> [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 362)` | Norm-1920 `(960, 362)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_16_00m42s93_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_16_00m43s88_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_16_compare.jpg)
17. **`[00:46.94 -> 00:48.85]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1232, 604)` | Norm-1920 `(981, 604)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_17_00m46s94_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_17_00m48s85_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_17_compare.jpg)
18. **`[00:50.01 -> 00:52.23]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1226, 604)` | Norm-1920 `(976, 604)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_18_00m50s01_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_18_00m52s23_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_18_compare.jpg)
19. **`[00:53.61 -> 00:54.98]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1280, 428)` | Norm-1920 `(1024, 428)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_19_00m53s61_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_19_00m54s98_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_19_compare.jpg)
20. **`[00:57.62 -> 00:58.79]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1262, 428)` | Norm-1920 `(1008, 428)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_20_00m57s62_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_20_00m58s79_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_20_compare.jpg)
21. **`[01:01.32 -> 01:02.28]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1232, 564)` | Norm-1920 `(981, 564)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_21_01m01s32_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_21_01m02s28_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_21_compare.jpg)
22. **`[01:04.50 -> 01:05.66]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1250, 582)` | Norm-1920 `(997, 582)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_22_01m04s50_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_22_01m05s66_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_22_compare.jpg)
23. **`[01:11.05 -> 01:11.79]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1466, 708)` | Norm-1920 `(1189, 708)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_23_01m11s05_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_23_01m11s79_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_23_compare.jpg)
24. **`[01:11.69 -> 01:12.85]` (POPUP_CLOSE)** — Dismiss lapisan popup pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 512)` | Norm-1920 `(960, 512)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_24_01m11s69_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_24_01m12s85_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_24_compare.jpg)
25. **`[01:18.35 -> 01:19.93]` (POPUP_OPEN)** — Popup / dialog baru muncul pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1196, 558)` | Norm-1920 `(949, 558)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_25_01m18s35_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_25_01m19s93_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_25_compare.jpg)
26. **`[01:24.37 -> 01:25.75]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 582)` | Norm-1920 `(965, 582)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_26_01m24s37_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_26_01m25s75_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_26_compare.jpg)
27. **`[01:29.34 -> 01:30.29]` (POPUP_CLOSE)** — Dismiss lapisan popup pada [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 524)` | Norm-1920 `(960, 524)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_27_01m29s34_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_27_01m30s29_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_27_compare.jpg)
28. **`[01:30.19 -> 01:37.38]` (POPUP_OPEN)** — Popup terbuka: [Guild Raid / Guild Lobby] -> [Guild Raid: Guardian Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 524)` | Norm-1920 `(960, 524)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_28_01m30s19_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_28_01m37s38_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_28_compare.jpg)
29. **`[01:41.50 -> 01:42.45]` (SCENE_CHANGE)** — Navigasi / aksi dari [Guild Raid: Guardian Intro] -> [Popup: Guild Raid Reward Info]  
   - Pusat area berubah (bukan titik tap): Native `(1220, 494)` | Norm-1920 `(971, 494)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_29_01m41s50_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_29_01m42s45_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_29_compare.jpg)
30. **`[01:46.68 -> 01:47.74]` (SCENE_CHANGE)** — Navigasi / aksi dari [Popup: Guild Raid Reward Info] -> [Guild Raid: Reward & Team Select]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 506)` | Norm-1920 `(955, 506)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_30_01m46s68_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_30_01m47s74_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_30_compare.jpg)
31. **`[01:52.08 -> 01:53.56]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Guild Raid: Reward & Team Select]  
   - Pusat area berubah (bukan titik tap): Native `(1434, 552)` | Norm-1920 `(1161, 552)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_31_01m52s08_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_31_01m53s56_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_31_compare.jpg)
32. **`[01:55.04 -> 01:55.67]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Guild Raid: Reward & Team Select]  
   - Pusat area berubah (bukan titik tap): Native `(1328, 666)` | Norm-1920 `(1067, 666)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_32_01m55s04_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_32_01m55s67_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_32_compare.jpg)
33. **`[01:58.84 -> 02:00.43]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (1226, 966) di [Guild Raid: Reward & Team Select]  
   - Pusat area berubah (bukan titik tap): Native `(1226, 966)` | Norm-1920 `(976, 966)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_33_01m58s84_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_33_02m00s43_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_33_compare.jpg)
34. **`[02:00.43 -> 02:01.59]` (UI_MOVEMENT)** — Klik konfirmasi -> loading / menunggu respons server pada [Guild Raid: Reward & Team Select]  
   - Pusat area berubah (bukan titik tap): Native `(1680, 500)` | Norm-1920 `(1380, 500)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_34_02m00s43_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_34_02m01s59_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_34_compare.jpg)
35. **`[02:01.49 -> 02:39.23]` (POPUP_CLOSE)** — Tutup/dismiss popup [Guild Raid: Reward & Team Select] -> lanjut ke [Battle Gameplay HUD]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_35_02m01s49_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_35_02m39s23_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_35_compare.jpg)
36. **`[02:39.13 -> 02:40.29]` (POPUP_OPEN)** — Popup terbuka: [Battle Gameplay HUD] -> [Guild Raid: Time Over]  
   - Pusat area berubah (bukan titik tap): Native `(1224, 556)` | Norm-1920 `(974, 556)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_36_02m39s13_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_36_02m40s29_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_36_compare.jpg)
37. **`[02:43.88 -> 02:46.21]` (SCENE_CHANGE)** — Navigasi / aksi dari [Guild Raid: Time Over] -> [Guild Raid: Battle Result (RAID COMPLETE)]  
   - Pusat area berubah (bukan titik tap): Native `(1076, 492)` | Norm-1920 `(843, 492)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_37_02m43s88_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_37_02m46s21_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_37_compare.jpg)
38. **`[02:50.12 -> 02:50.76]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (938, 600) di [Guild Raid: Battle Result (RAID COMPLETE)]  
   - Pusat area berubah (bukan titik tap): Native `(938, 600)` | Norm-1920 `(720, 600)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_38_02m50s12_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_38_02m50s76_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_38_compare.jpg)
39. **`[02:50.65 -> 02:52.77]` (POPUP_OPEN)** — Popup terbuka: [Guild Raid: Battle Result (RAID COMPLETE)] -> [Guild Raid: Reward & Team Select]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 530)` | Norm-1920 `(960, 530)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_39_02m50s65_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_39_02m52s77_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_39_compare.jpg)
40. **`[02:53.29 -> 02:54.25]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (1760, 450) di [Guild Raid: Reward & Team Select]  
   - Pusat area berubah (bukan titik tap): Native `(1760, 450)` | Norm-1920 `(1451, 450)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_40_02m53s29_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_40_02m54s25_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_40_compare.jpg)
41. **`[02:56.36 -> 03:04.18]` (POPUP_OPEN)** — Popup terbuka: [Guild Raid: Reward & Team Select] -> [Guild Raid: Guardian Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1198, 530)` | Norm-1920 `(951, 530)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_41_02m56s36_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_41_03m04s18_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_41_compare.jpg)
42. **`[03:08.10 -> 03:09.05]` (SCENE_CHANGE)** — Navigasi / aksi dari [Guild Raid: Guardian Intro] -> [Popup: Guild Raid Reward Info]  
   - Pusat area berubah (bukan titik tap): Native `(1220, 494)` | Norm-1920 `(971, 494)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_42_03m08s10_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_42_03m09s05_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_42_compare.jpg)
43. **`[03:13.07 -> 03:19.09]` (SCENE_CHANGE)** — Navigasi / aksi dari [Popup: Guild Raid Reward Info] -> [Guild Raid: Reward & Team Select]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 524)` | Norm-1920 `(955, 524)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_43_03m13s07_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_43_03m19s09_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_43_compare.jpg)
44. **`[03:18.99 -> 03:42.67]` (SCENE_CHANGE)** — Navigasi / aksi dari [Guild Raid: Reward & Team Select] -> [Guild Raid: Level Up / Chest Reward]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 530)` | Norm-1920 `(960, 530)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_44_03m18s99_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_44_03m42s67_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_44_compare.jpg)
45. **`[03:45.31 -> 03:50.50]` (POPUP_OPEN)** — Popup / dialog baru muncul pada [Guild Raid: Level Up / Chest Reward]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 534)` | Norm-1920 `(960, 534)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_45_03m45s31_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_45_03m50s50_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_45_compare.jpg)
46. **`[03:50.28 -> 03:51.98]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (1202, 486) di [Guild Raid: Level Up / Chest Reward]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 486)` | Norm-1920 `(955, 486)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_46_03m50s28_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_46_03m51s98_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_46_compare.jpg)
47. **`[03:51.98 -> 03:53.56]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (1202, 486) di [Guild Raid: Level Up / Chest Reward]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 486)` | Norm-1920 `(955, 486)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_47_03m51s98_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_47_03m53s56_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_47_compare.jpg)
48. **`[03:53.46 -> 04:01.28]` (POPUP_CLOSE)** — Tutup/dismiss popup [Guild Raid: Level Up / Chest Reward] -> lanjut ke [Guild Raid: Battle Result (RAID COMPLETE)]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 492)` | Norm-1920 `(955, 492)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_48_03m53s46_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_48_04m01s28_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_48_compare.jpg)
49. **`[04:03.29 -> 04:17.14]` (POPUP_OPEN)** — Popup terbuka: [Guild Raid: Battle Result (RAID COMPLETE)] -> [Guild Raid / Guild Lobby]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 506)` | Norm-1920 `(960, 506)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_49_04m03s29_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_49_04m17s14_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_49_compare.jpg)
50. **`[04:22.21 -> 04:24.44]` (POPUP_CLOSE)** — Tutup/dismiss popup [Guild Raid / Guild Lobby] -> lanjut ke [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/03_screen-20261210-070939/before_after/step_50_04m22s21_before.png) · [`Sesudah`](extracted/03_screen-20261210-070939/before_after/step_50_04m24s44_after.png) · [`Kartu Perbandingan`](extracted/03_screen-20261210-070939/before_after/step_50_compare.jpg)

---

## Video 04: `screen-20261210-071247.mp4` — PVP League -> Friend Battle

- **Folder Output:** [`extracted/04_screen-20261210-071247/`](./extracted/04_screen-20261210-071247/) ([Detail Lengkap `WORKFLOW.md`](./extracted/04_screen-20261210-071247/WORKFLOW.md))
- **Durasi:** `02:23.94` | **Keyframes:** `28` | **Transisi Sebelum/Sesudah:** `27`

### Urutan Alur Kerja (Step-by-Step State Machine)

1. **`[00:08.33 -> 00:12.08]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_01_00m08s33_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_01_00m12s08_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_01_compare.jpg)
2. **`[00:12.91 -> 00:16.14]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1102, 300)` | Norm-1920 `(866, 300)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_02_00m12s91_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_02_00m16s14_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_02_compare.jpg)
3. **`[00:16.14 -> 00:17.60]` (POPUP_OR_PANEL_UPDATE)** — Klik konfirmasi -> loading / menunggu respons server pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(872, 348)` | Norm-1920 `(661, 348)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_03_00m16s14_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_03_00m17s60_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_03_compare.jpg)
4. **`[00:17.60 -> 00:18.74]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(668, 342)` | Norm-1920 `(480, 342)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_04_00m17s60_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_04_00m18s74_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_04_compare.jpg)
5. **`[00:18.64 -> 00:20.52]` (POPUP_OPEN)** — Popup terbuka: [Lobby / Home Screen] -> [PVP: League Rank / Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_05_00m18s64_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_05_00m20s52_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_05_compare.jpg)
6. **`[00:24.89 -> 00:26.56]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [PVP: League Rank / Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1226, 558)` | Norm-1920 `(976, 558)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_06_00m24s89_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_06_00m26s56_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_06_compare.jpg)
7. **`[00:30.10 -> 00:31.55]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [PVP: League Rank / Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 540)` | Norm-1920 `(965, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_07_00m30s10_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_07_00m31s55_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_07_compare.jpg)
8. **`[00:35.30 -> 00:36.24]` (UI_MOVEMENT)** — Klik konfirmasi -> loading / menunggu respons server pada [PVP: League Rank / Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 564)` | Norm-1920 `(955, 564)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_08_00m35s30_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_08_00m36s24_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_08_compare.jpg)
9. **`[00:38.84 -> 00:40.09]` (POPUP_OPEN)** — Popup / dialog baru muncul pada [PVP: League Rank / Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 474)` | Norm-1920 `(955, 474)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_09_00m38s84_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_09_00m40s09_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_09_compare.jpg)
10. **`[00:43.95 -> 00:45.09]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [PVP: League Rank / Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1232, 474)` | Norm-1920 `(981, 474)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_10_00m43s95_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_10_00m45s09_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_10_compare.jpg)
11. **`[00:48.22 -> 00:49.26]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [PVP: League Rank / Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 552)` | Norm-1920 `(955, 552)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_11_00m48s22_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_11_00m49s26_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_11_compare.jpg)
12. **`[00:51.03 -> 00:52.28]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [PVP: League Rank / Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1190, 408)` | Norm-1920 `(944, 408)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_12_00m51s03_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_12_00m52s28_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_12_compare.jpg)
13. **`[00:54.98 -> 00:55.92]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [PVP: League Rank / Intro]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 408)` | Norm-1920 `(965, 408)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_13_00m54s98_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_13_00m55s92_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_13_compare.jpg)
14. **`[00:57.69 -> 00:58.63]` (SCENE_CHANGE)** — Navigasi / aksi dari [PVP: League Rank / Intro] -> [PVP Arena: Ranker Info]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_14_00m57s69_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_14_00m58s63_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_14_compare.jpg)
15. **`[01:02.17 -> 01:02.79]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [PVP Arena: Ranker Info]  
   - Pusat area berubah (bukan titik tap): Native `(1526, 648)` | Norm-1920 `(1243, 648)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_15_01m02s17_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_15_01m02s79_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_15_compare.jpg)
16. **`[01:02.69 -> 01:04.15]` (POPUP_CLOSE)** — Tutup/dismiss popup [PVP Arena: Ranker Info] -> lanjut ke [Friend Battle: Opponent List]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_16_01m02s69_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_16_01m04s15_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_16_compare.jpg)
17. **`[01:05.81 -> 01:06.75]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (842, 594) di [Friend Battle: Opponent List]  
   - Pusat area berubah (bukan titik tap): Native `(842, 594)` | Norm-1920 `(635, 594)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_17_01m05s81_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_17_01m06s75_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_17_compare.jpg)
18. **`[01:10.40 -> 01:11.54]` (SCENE_CHANGE)** — Navigasi / aksi dari [Friend Battle: Opponent List] -> [Friend Battle: Team & Item Setup]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 438)` | Norm-1920 `(960, 438)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_18_01m10s40_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_18_01m11s54_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_18_compare.jpg)
19. **`[01:15.19 -> 01:16.54]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (620, 528) di [Friend Battle: Team & Item Setup]  
   - Pusat area berubah (bukan titik tap): Native `(620, 528)` | Norm-1920 `(437, 528)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_19_01m15s19_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_19_01m16s54_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_19_compare.jpg)
20. **`[01:17.69 -> 01:18.31]` (SCENE_CHANGE)** — Navigasi / aksi dari [Friend Battle: Team & Item Setup] -> [Friend Battle: Guardian Setup]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_20_01m17s69_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_20_01m18s31_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_20_compare.jpg)
21. **`[01:22.48 -> 01:25.39]` (POPUP_OPEN)** — Popup terbuka: [Friend Battle: Guardian Setup] -> [PVP: No Trophy Confirm]  
   - Pusat area berubah (bukan titik tap): Native `(1118, 528)` | Norm-1920 `(880, 528)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_21_01m22s48_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_21_01m25s39_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_21_compare.jpg)
22. **`[01:28.73 -> 01:31.33]` (POPUP_CLOSE)** — Tutup/dismiss popup [PVP: No Trophy Confirm] -> lanjut ke [Friend Battle: Guardian Setup]  
   - Pusat area berubah (bukan titik tap): Native `(962, 534)` | Norm-1920 `(741, 534)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_22_01m28s73_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_22_01m31s33_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_22_compare.jpg)
23. **`[01:31.85 -> 01:34.66]` (SCENE_CHANGE)** — Navigasi / aksi dari [Friend Battle: Guardian Setup] -> [Battle Gameplay HUD]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_23_01m31s85_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_23_01m34s66_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_23_compare.jpg)
24. **`[01:34.66 -> 01:38.51]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Battle Gameplay HUD]  
   - Pusat area berubah (bukan titik tap): Native `(1226, 588)` | Norm-1920 `(976, 588)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_24_01m34s66_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_24_01m38s51_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_24_compare.jpg)
25. **`[01:38.20 -> 01:51.32]` (POPUP_OPEN)** — Popup terbuka: [Battle Gameplay HUD] -> [PVP / Friend Battle Result (WIN)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_25_01m38s20_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_25_01m51s32_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_25_compare.jpg)
26. **`[01:56.74 -> 01:58.09]` (POPUP_OPEN)** — Popup terbuka: [PVP / Friend Battle Result (WIN)] -> [PVP Arena: Ranker Info]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 540)` | Norm-1920 `(955, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_26_01m56s74_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_26_01m58s09_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_26_compare.jpg)
27. **`[02:17.46 -> 02:18.61]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [PVP Arena: Ranker Info]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/04_screen-20261210-071247/before_after/step_27_02m17s46_before.png) · [`Sesudah`](extracted/04_screen-20261210-071247/before_after/step_27_02m18s61_after.png) · [`Kartu Perbandingan`](extracted/04_screen-20261210-071247/before_after/step_27_compare.jpg)

---

## Video 05: `screen-20261210-071531.mp4` — Advent Stage & Battle

- **Folder Output:** [`extracted/05_screen-20261210-071531/`](./extracted/05_screen-20261210-071531/) ([Detail Lengkap `WORKFLOW.md`](./extracted/05_screen-20261210-071531/WORKFLOW.md))
- **Durasi:** `02:27.38` | **Keyframes:** `32` | **Transisi Sebelum/Sesudah:** `31`

### Urutan Alur Kerja (Step-by-Step State Machine)

1. **`[00:13.59 -> 00:19.83]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_01_00m13s59_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_01_00m19s83_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_01_compare.jpg)
2. **`[00:20.13 -> 00:21.15]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1114, 312)` | Norm-1920 `(876, 312)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_02_00m20s13_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_02_00m21s15_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_02_compare.jpg)
3. **`[00:21.15 -> 00:22.79]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 556)` | Norm-1920 `(960, 556)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_03_00m21s15_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_03_00m22s79_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_03_compare.jpg)
4. **`[00:22.69 -> 00:24.12]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(878, 348)` | Norm-1920 `(667, 348)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_04_00m22s69_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_04_00m24s12_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_04_compare.jpg)
5. **`[00:24.32 -> 00:26.57]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(1346, 306)` | Norm-1920 `(1083, 306)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_05_00m24s32_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_05_00m26s57_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_05_compare.jpg)
6. **`[00:26.47 -> 00:27.18]` (POPUP_OR_PANEL_UPDATE)** — Klik konfirmasi -> loading / menunggu respons server pada [Lobby / Home Screen]  
   - Pusat area berubah (bukan titik tap): Native `(946, 342)` | Norm-1920 `(727, 342)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_06_00m26s47_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_06_00m27s18_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_06_compare.jpg)
7. **`[00:27.08 -> 00:29.13]` (POPUP_OPEN)** — Popup terbuka: [Lobby / Home Screen] -> [Advent Stage: Tutorial / Difficulty]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_07_00m27s08_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_07_00m29s13_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_07_compare.jpg)
8. **`[00:30.45 -> 00:32.60]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Advent Stage: Tutorial / Difficulty]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_08_00m30s45_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_08_00m32s60_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_08_compare.jpg)
9. **`[00:35.05 -> 00:36.07]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Advent Stage: Tutorial / Difficulty]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_09_00m35s05_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_09_00m36s07_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_09_compare.jpg)
10. **`[00:36.07 -> 00:38.02]` (SCENE_CHANGE)** — Navigasi / aksi dari [Advent Stage: Tutorial / Difficulty] -> [Advent Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_10_00m36s07_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_10_00m38s02_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_10_compare.jpg)
11. **`[00:40.47 -> 00:42.31]` (POPUP_CLOSE)** — Dismiss lapisan popup pada [Advent Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 568)` | Norm-1920 `(960, 568)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_11_00m40s47_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_11_00m42s31_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_11_compare.jpg)
12. **`[00:47.01 -> 00:48.24]` (SCENE_CHANGE)** — Navigasi / aksi dari [Advent Stage Map] -> [Advent Stage: Tutorial / Difficulty]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 592)` | Norm-1920 `(960, 592)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_12_00m47s01_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_12_00m48s24_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_12_compare.jpg)
13. **`[00:52.83 -> 00:54.06]` (POPUP_OPEN)** — Popup / dialog baru muncul pada [Advent Stage: Tutorial / Difficulty]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 252)` | Norm-1920 `(960, 252)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_13_00m52s83_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_13_00m54s06_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_13_compare.jpg)
14. **`[00:58.45 -> 00:59.07]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (962, 564) di [Advent Stage: Tutorial / Difficulty]  
   - Pusat area berubah (bukan titik tap): Native `(962, 564)` | Norm-1920 `(741, 564)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_14_00m58s45_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_14_00m59s07_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_14_compare.jpg)
15. **`[00:59.07 -> 01:00.29]` (POPUP_CLOSE)** — Dismiss lapisan popup pada [Advent Stage: Tutorial / Difficulty]  
   - Pusat area berubah (bukan titik tap): Native `(1172, 474)` | Norm-1920 `(928, 474)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_15_00m59s07_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_15_01m00s29_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_15_compare.jpg)
16. **`[01:03.56 -> 01:04.48]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Advent Stage: Tutorial / Difficulty]  
   - Pusat area berubah (bukan titik tap): Native `(1202, 522)` | Norm-1920 `(955, 522)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_16_01m03s56_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_16_01m04s48_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_16_compare.jpg)
17. **`[01:09.49 -> 01:10.10]` (POPUP_CLOSE)** — Tutup/dismiss popup [Advent Stage: Tutorial / Difficulty] -> lanjut ke [Advent Stage: Stage Info & Entry]  
   - Pusat area berubah (bukan titik tap): Native `(1198, 540)` | Norm-1920 `(951, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_17_01m09s49_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_17_01m10s10_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_17_compare.jpg)
18. **`[01:23.39 -> 01:24.62]` (SCENE_CHANGE)** — Navigasi / aksi dari [Advent Stage: Stage Info & Entry] -> [Advent Stage: Select Friend Support]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 604)` | Norm-1920 `(960, 604)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_18_01m23s39_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_18_01m24s62_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_18_compare.jpg)
19. **`[01:24.62 -> 01:25.23]` (BUTTON_OR_TOGGLE)** — Toggle / klik kontrol UI [START] pada [Advent Stage: Select Friend Support]  
   - Pusat area berubah (bukan titik tap): Native `(1388, 936)` | Norm-1920 `(1120, 936)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_19_01m24s62_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_19_01m25s23_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_19_compare.jpg)
20. **`[01:26.05 -> 01:27.27]` (SCENE_CHANGE)** — Klik konfirmasi -> loading / menunggu respons server pada [Advent Stage: Select Friend Support]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 524)` | Norm-1920 `(960, 524)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_20_01m26s05_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_20_01m27s27_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_20_compare.jpg)
21. **`[01:28.60 -> 01:29.42]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (1166, 540) di [Advent Stage: Select Friend Support]  
   - Pusat area berubah (bukan titik tap): Native `(1166, 540)` | Norm-1920 `(923, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_21_01m28s60_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_21_01m29s42_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_21_compare.jpg)
22. **`[01:29.32 -> 01:30.24]` (POPUP_CLOSE)** — Tutup/dismiss popup [Advent Stage: Select Friend Support] -> lanjut ke [Battle Gameplay HUD]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_22_01m29s32_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_22_01m30s24_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_22_compare.jpg)
23. **`[01:32.28 -> 01:34.84]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Battle Gameplay HUD]  
   - Pusat area berubah (bukan titik tap): Native `(1256, 558)` | Norm-1920 `(1003, 558)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_23_01m32s28_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_23_01m34s84_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_23_compare.jpg)
24. **`[01:34.84 -> 01:44.54]` (POPUP_OPEN)** — Popup terbuka: [Battle Gameplay HUD] -> [Battle Clear / Victory]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_24_01m34s84_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_24_01m44s54_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_24_compare.jpg)
25. **`[01:50.88 -> 01:57.73]` (POPUP_OPEN)** — Popup terbuka: [Battle Clear / Victory] -> [Battle Clear Bonus (Roulette)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_25_01m50s88_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_25_01m57s73_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_25_compare.jpg)
26. **`[01:57.62 -> 01:59.57]` (POPUP_OR_PANEL_UPDATE)** — Navigasi / aksi dari [Battle Clear Bonus (Roulette)] -> [Battle Clear Bonus: Reward Obtained]  
   - Pusat area berubah (bukan titik tap): Native `(1220, 498)` | Norm-1920 `(971, 498)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_26_01m57s62_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_26_01m59s57_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_26_compare.jpg)
27. **`[02:01.71 -> 02:02.63]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Battle Clear Bonus: Reward Obtained]  
   - Pusat area berubah (bukan titik tap): Native `(1160, 510)` | Norm-1920 `(917, 510)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_27_02m01s71_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_27_02m02s63_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_27_compare.jpg)
28. **`[02:02.53 -> 02:04.47]` (POPUP_CLOSE)** — Tutup/dismiss popup [Battle Clear Bonus: Reward Obtained] -> lanjut ke [Advent Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_28_02m02s53_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_28_02m04s47_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_28_compare.jpg)
29. **`[02:13.67 -> 02:15.41]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Advent Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1236, 558)` | Norm-1920 `(985, 558)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_29_02m13s67_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_29_02m15s41_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_29_compare.jpg)
30. **`[02:15.41 -> 02:18.17]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Advent Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1254, 458)` | Norm-1920 `(1001, 458)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_30_02m15s41_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_30_02m18s17_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_30_compare.jpg)
31. **`[02:18.68 -> 02:23.17]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Advent Stage Map]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 558)` | Norm-1920 `(960, 558)`  
   - Foto: [`Sebelum`](extracted/05_screen-20261210-071531/before_after/step_31_02m18s68_before.png) · [`Sesudah`](extracted/05_screen-20261210-071531/before_after/step_31_02m23s17_after.png) · [`Kartu Perbandingan`](extracted/05_screen-20261210-071531/before_after/step_31_compare.jpg)

---

## Video 06: `screen-20261210-071903.mp4` — Gacha Menu (Rangers & Gear)

- **Folder Output:** [`extracted/06_screen-20261210-071903/`](./extracted/06_screen-20261210-071903/) ([Detail Lengkap `WORKFLOW.md`](./extracted/06_screen-20261210-071903/WORKFLOW.md))
- **Durasi:** `02:17.91` | **Keyframes:** `48` | **Transisi Sebelum/Sesudah:** `47`

### Urutan Alur Kerja (Step-by-Step State Machine)

1. **`[00:00.30 -> 00:08.58]` (POPUP_CLOSE)** — Tutup/dismiss popup [Lobby / Home Screen] -> lanjut ke [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_01_00m00s30_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_01_00m08s58_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_01_compare.jpg)
2. **`[00:08.38 -> 00:10.50]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1244, 636)` | Norm-1920 `(992, 636)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_02_00m08s38_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_02_00m10s50_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_02_compare.jpg)
3. **`[00:10.90 -> 00:11.91]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1226, 624)` | Norm-1920 `(976, 624)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_03_00m10s90_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_03_00m11s91_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_03_compare.jpg)
4. **`[00:12.72 -> 00:14.03]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 558)` | Norm-1920 `(960, 558)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_04_00m12s72_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_04_00m14s03_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_04_compare.jpg)
5. **`[00:18.27 -> 00:19.18]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 498)` | Norm-1920 `(960, 498)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_05_00m18s27_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_05_00m19s18_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_05_compare.jpg)
6. **`[00:19.89 -> 00:20.60]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 504)` | Norm-1920 `(960, 504)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_06_00m19s89_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_06_00m20s60_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_06_compare.jpg)
7. **`[00:20.49 -> 00:21.60]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 504)` | Norm-1920 `(960, 504)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_07_00m20s49_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_07_00m21s60_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_07_compare.jpg)
8. **`[00:22.92 -> 00:24.94]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 564)` | Norm-1920 `(960, 564)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_08_00m22s92_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_08_00m24s94_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_08_compare.jpg)
9. **`[00:24.94 -> 00:26.35]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 624)` | Norm-1920 `(960, 624)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_09_00m24s94_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_09_00m26s35_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_09_compare.jpg)
10. **`[00:26.96 -> 00:27.97]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 570)` | Norm-1920 `(960, 570)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_10_00m26s96_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_10_00m27s97_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_10_compare.jpg)
11. **`[00:27.97 -> 00:29.18]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 456)` | Norm-1920 `(960, 456)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_11_00m27s97_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_11_00m29s18_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_11_compare.jpg)
12. **`[00:30.49 -> 00:31.50]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1290, 374)` | Norm-1920 `(1033, 374)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_12_00m30s49_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_12_00m31s50_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_12_compare.jpg)
13. **`[00:33.62 -> 00:34.93]` (BUTTON_OR_TOGGLE)** — Perubahan elemen UI lokal pada area (962, 408) di [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(962, 408)` | Norm-1920 `(741, 408)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_13_00m33s62_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_13_00m34s93_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_13_compare.jpg)
14. **`[00:34.93 -> 00:35.94]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 504)` | Norm-1920 `(960, 504)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_14_00m34s93_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_14_00m35s94_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_14_compare.jpg)
15. **`[00:35.84 -> 00:36.55]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 480)` | Norm-1920 `(960, 480)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_15_00m35s84_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_15_00m36s55_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_15_compare.jpg)
16. **`[00:36.45 -> 00:37.76]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1196, 540)` | Norm-1920 `(949, 540)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_16_00m36s45_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_16_00m37s76_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_16_compare.jpg)
17. **`[00:39.27 -> 00:40.28]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1260, 380)` | Norm-1920 `(1006, 380)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_17_00m39s27_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_17_00m40s28_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_17_compare.jpg)
18. **`[00:41.70 -> 00:42.70]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 480)` | Norm-1920 `(960, 480)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_18_00m41s70_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_18_00m42s70_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_18_compare.jpg)
19. **`[00:43.21 -> 00:45.33]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1388, 594)` | Norm-1920 `(1120, 594)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_19_00m43s21_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_19_00m45s33_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_19_compare.jpg)
20. **`[00:45.83 -> 00:48.56]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 570)` | Norm-1920 `(960, 570)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_20_00m45s83_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_20_00m48s56_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_20_compare.jpg)
21. **`[00:48.46 -> 00:49.47]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1298, 624)` | Norm-1920 `(1040, 624)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_21_00m48s46_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_21_00m49s47_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_21_compare.jpg)
22. **`[00:50.28 -> 00:51.59]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1280, 498)` | Norm-1920 `(1024, 498)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_22_00m50s28_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_22_00m51s59_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_22_compare.jpg)
23. **`[01:00.47 -> 01:01.38]` (SCENE_CHANGE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 528)` | Norm-1920 `(960, 528)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_23_01m00s47_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_23_01m01s38_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_23_compare.jpg)
24. **`[01:05.62 -> 01:09.46]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 546)` | Norm-1920 `(960, 546)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_24_01m05s62_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_24_01m09s46_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_24_compare.jpg)
25. **`[01:09.76 -> 01:10.57]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1232, 570)` | Norm-1920 `(981, 570)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_25_01m09s76_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_25_01m10s57_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_25_compare.jpg)
26. **`[01:17.03 -> 01:18.65]` (SCENE_CHANGE)** — Navigasi / aksi dari [Gacha Menu] -> [Gacha Menu (Normal / Friendship)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 570)` | Norm-1920 `(960, 570)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_26_01m17s03_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_26_01m18s65_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_26_compare.jpg)
27. **`[01:25.31 -> 01:26.92]` (SCENE_CHANGE)** — Navigasi / aksi dari [Gacha Menu (Normal / Friendship)] -> [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1214, 528)` | Norm-1920 `(965, 528)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_27_01m25s31_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_27_01m26s92_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_27_compare.jpg)
28. **`[01:29.55 -> 01:30.56]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1082, 666)` | Norm-1920 `(848, 666)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_28_01m29s55_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_28_01m30s56_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_28_compare.jpg)
29. **`[01:30.56 -> 01:32.07]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 582)` | Norm-1920 `(960, 582)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_29_01m30s56_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_29_01m32s07_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_29_compare.jpg)
30. **`[01:31.97 -> 01:32.98]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 462)` | Norm-1920 `(960, 462)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_30_01m31s97_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_30_01m32s98_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_30_compare.jpg)
31. **`[01:33.39 -> 01:34.80]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 684)` | Norm-1920 `(960, 684)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_31_01m33s39_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_31_01m34s80_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_31_compare.jpg)
32. **`[01:34.80 -> 01:36.01]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 588)` | Norm-1920 `(960, 588)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_32_01m34s80_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_32_01m36s01_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_32_compare.jpg)
33. **`[01:36.01 -> 01:36.92]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 528)` | Norm-1920 `(960, 528)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_33_01m36s01_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_33_01m36s92_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_33_compare.jpg)
34. **`[01:36.82 -> 01:37.93]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 504)` | Norm-1920 `(960, 504)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_34_01m36s82_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_34_01m37s93_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_34_compare.jpg)
35. **`[01:38.74 -> 01:40.05]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1274, 600)` | Norm-1920 `(1019, 600)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_35_01m38s74_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_35_01m40s05_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_35_compare.jpg)
36. **`[01:40.35 -> 01:41.26]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 510)` | Norm-1920 `(960, 510)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_36_01m40s35_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_36_01m41s26_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_36_compare.jpg)
37. **`[01:43.38 -> 01:44.89]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1260, 468)` | Norm-1920 `(1006, 468)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_37_01m43s38_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_37_01m44s89_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_37_compare.jpg)
38. **`[01:45.20 -> 01:46.01]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 582)` | Norm-1920 `(960, 582)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_38_01m45s20_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_38_01m46s01_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_38_compare.jpg)
39. **`[01:47.82 -> 01:49.13]` (BUTTON_OR_TOGGLE)** — Toggle / klik kontrol UI [RANGERS, GEAR] pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1748, 582)` | Norm-1920 `(1440, 582)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_39_01m47s82_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_39_01m49s13_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_39_compare.jpg)
40. **`[01:49.03 -> 01:49.44]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 510)` | Norm-1920 `(960, 510)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_40_01m49s03_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_40_01m49s44_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_40_compare.jpg)
41. **`[01:49.44 -> 01:50.14]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 504)` | Norm-1920 `(960, 504)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_41_01m49s44_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_41_01m50s14_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_41_compare.jpg)
42. **`[01:50.14 -> 01:50.95]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 672)` | Norm-1920 `(960, 672)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_42_01m50s14_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_42_01m50s95_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_42_compare.jpg)
43. **`[01:50.95 -> 01:51.96]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 510)` | Norm-1920 `(960, 510)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_43_01m50s95_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_43_01m51s96_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_43_compare.jpg)
44. **`[01:51.96 -> 01:52.97]` (SCENE_CHANGE)** — Navigasi / aksi dari [Gacha Menu (Gear)] -> [Gacha Menu (Normal Gear)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 528)` | Norm-1920 `(960, 528)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_44_01m51s96_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_44_01m52s97_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_44_compare.jpg)
45. **`[02:10.34 -> 02:12.86]` (POPUP_OR_PANEL_UPDATE)** — Navigasi / aksi dari [Gacha Menu (Normal Gear)] -> [Gacha Menu (Normal / Friendship)]  
   - Pusat area berubah (bukan titik tap): Native `(1268, 576)` | Norm-1920 `(1013, 576)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_45_02m10s34_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_45_02m12s86_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_45_compare.jpg)
46. **`[02:12.76 -> 02:13.97]` (UI_MOVEMENT)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu (Normal / Friendship)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 576)` | Norm-1920 `(960, 576)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_46_02m12s76_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_46_02m13s97_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_46_compare.jpg)
47. **`[02:13.87 -> 02:14.98]` (SCENE_CHANGE)** — Navigasi / aksi dari [Gacha Menu (Normal / Friendship)] -> [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1190, 510)` | Norm-1920 `(944, 510)`  
   - Foto: [`Sebelum`](extracted/06_screen-20261210-071903/before_after/step_47_02m13s87_before.png) · [`Sesudah`](extracted/06_screen-20261210-071903/before_after/step_47_02m14s98_after.png) · [`Kartu Perbandingan`](extracted/06_screen-20261210-071903/before_after/step_47_compare.jpg)

---

## Video 07: `screen-20261210-072044.mp4` — Gacha Summon & Result

- **Folder Output:** [`extracted/07_screen-20261210-072044/`](./extracted/07_screen-20261210-072044/) ([Detail Lengkap `WORKFLOW.md`](./extracted/07_screen-20261210-072044/WORKFLOW.md))
- **Durasi:** `01:29.97` | **Keyframes:** `21` | **Transisi Sebelum/Sesudah:** `20`

### Urutan Alur Kerja (Step-by-Step State Machine)

1. **`[00:02.64 -> 00:03.56]` (POPUP_OR_PANEL_UPDATE)** — Perubahan panel / scroll / pilih banner pada [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 486)` | Norm-1920 `(960, 486)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_01_00m02s64_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_01_00m03s56_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_01_compare.jpg)
2. **`[00:03.76 -> 00:05.08]` (POPUP_OPEN)** — Popup terbuka: [Gacha Menu] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_02_00m03s76_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_02_00m05s08_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_02_compare.jpg)
3. **`[00:08.23 -> 00:09.25]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_03_00m08s23_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_03_00m09s25_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_03_compare.jpg)
4. **`[00:09.86 -> 00:12.40]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Summon Animation]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_04_00m09s86_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_04_00m12s40_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_04_compare.jpg)
5. **`[00:12.30 -> 00:15.75]` (SCENE_CHANGE)** — Navigasi / aksi dari [Gacha: Summon Animation] -> [Gacha: Result / Obtained Ranger & Gear]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_05_00m12s30_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_05_00m15s75_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_05_compare.jpg)
6. **`[00:26.02 -> 00:26.83]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Gacha: Result / Obtained Ranger & Gear]  
   - Pusat area berubah (bukan titik tap): Native `(1238, 666)` | Norm-1920 `(987, 666)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_06_00m26s02_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_06_00m26s83_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_06_compare.jpg)
7. **`[00:26.83 -> 00:27.34]` (POPUP_OPEN)** — Popup terbuka: [Gacha: Result / Obtained Ranger & Gear] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_07_00m26s83_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_07_00m27s34_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_07_compare.jpg)
8. **`[00:29.48 -> 00:30.49]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_08_00m29s48_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_08_00m30s49_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_08_compare.jpg)
9. **`[00:31.31 -> 00:37.00]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Result / Obtained Ranger & Gear]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_09_00m31s31_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_09_00m37s00_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_09_compare.jpg)
10. **`[00:39.74 -> 00:40.55]` (POPUP_OPEN)** — Popup terbuka: [Gacha: Result / Obtained Ranger & Gear] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_10_00m39s74_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_10_00m40s55_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_10_compare.jpg)
11. **`[00:41.98 -> 00:42.79]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_11_00m41s98_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_11_00m42s79_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_11_compare.jpg)
12. **`[00:43.81 -> 00:49.09]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Result / Obtained Ranger & Gear]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_12_00m43s81_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_12_00m49s09_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_12_compare.jpg)
13. **`[00:50.62 -> 00:51.63]` (POPUP_OPEN)** — Popup terbuka: [Gacha: Result / Obtained Ranger & Gear] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_13_00m50s62_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_13_00m51s63_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_13_compare.jpg)
14. **`[00:52.85 -> 00:53.56]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_14_00m52s85_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_14_00m53s56_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_14_compare.jpg)
15. **`[00:54.89 -> 01:00.48]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Result / Obtained Ranger & Gear]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_15_00m54s89_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_15_01m00s48_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_15_compare.jpg)
16. **`[01:03.73 -> 01:04.64]` (POPUP_OPEN)** — Popup terbuka: [Gacha: Result / Obtained Ranger & Gear] -> [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_16_01m03s73_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_16_01m04s64_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_16_compare.jpg)
17. **`[01:06.07 -> 01:06.78]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Popup: Gacha Confirm (Play Gacha?)]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_17_01m06s07_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_17_01m06s78_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_17_compare.jpg)
18. **`[01:07.59 -> 01:13.28]` (POPUP_CLOSE)** — Tutup/dismiss popup [Popup: Gacha Confirm (Play Gacha?)] -> lanjut ke [Gacha: Result / Obtained Ranger & Gear]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_18_01m07s59_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_18_01m13s28_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_18_compare.jpg)
19. **`[01:18.97 -> 01:19.58]` (BUTTON_OR_TOGGLE)** — Klik konfirmasi -> loading / menunggu respons server pada [Gacha: Result / Obtained Ranger & Gear]  
   - Pusat area berubah (bukan titik tap): Native `(1094, 666)` | Norm-1920 `(859, 666)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_19_01m18s97_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_19_01m19s58_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_19_compare.jpg)
20. **`[01:19.38 -> 01:20.80]` (SCENE_CHANGE)** — Navigasi / aksi dari [Gacha: Result / Obtained Ranger & Gear] -> [Gacha Menu]  
   - Pusat area berubah (bukan titik tap): Native `(1208, 540)` | Norm-1920 `(960, 540)`  
   - Foto: [`Sebelum`](extracted/07_screen-20261210-072044/before_after/step_20_01m19s38_before.png) · [`Sesudah`](extracted/07_screen-20261210-072044/before_after/step_20_01m20s80_after.png) · [`Kartu Perbandingan`](extracted/07_screen-20261210-072044/before_after/step_20_compare.jpg)
