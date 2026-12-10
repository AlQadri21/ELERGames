# Panduan Teknis Krusial: PaddleOCR (`PP-OCRv4`/`PP-OCRv5`) & Game Resources (`ranger-kiwi.com/res`)

Dokumen ini merangkum **hal-hal penting yang wajib diketahui** dari ekosistem **[PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)** serta cara memadukannya dengan **aset sprite asli LINE Rangers dari [`https://ranger-kiwi.com/res`](https://ranger-kiwi.com/res)** untuk mendukung otomasi **FinalsLR** agar jauh lebih cepat, presisi, dan tahan terhadap perubahan background/animasi.

---

## Bagian 1 — Hal Penting yang Wajib Diketahui tentang PaddleOCR untuk Otomasi Game

### 1. Mengapa PaddleOCR Jauh Lebih Unggul dari Google ML Kit pada UI LINE Rangers?
LINE Rangers merender seluruh teks UI menggunakan Cocos2d-x dengan font tebal ber-outline hitam (**`linebold.ttf`**) di atas tombol berwarna kontras tinggi (kuning, hijau, ungu, biru) dan background partikel bergerak:
- **ML Kit Text Recognition** dirancang untuk dokumen/foto kamera umum; pada kata pendek ber-stroke tebal seperti `OK`, `x2`, `AUTO`, `Skip >`, `0/200`, `NEXT`, atau angka mineral `935/2500`, ML Kit sering gagal mendeteksi teks pendek atau menghasilkan status `AMBIGUOUS`.
- **PaddleOCR (`PP-OCRv4` & `PP-OCRv5`)** memisahkan pipeline menjadi **DBNet Text Detection (`det`)** + **SVTR Text Recognition (`rec`)**, menghasilkan **4 titik koordinat poligon presisi `[[x1,y1], [x2,y2], [x3,y3], [x4,y4]]`** beserta skor confidence untuk setiap tombol/label, sehingga bot bisa langsung menghitung titik klik `center = ((x1+x3)/2, (y1+y3)/2)` sekalipun posisi tombol bergeser antar rasio layar (`1920x1080` vs `2340x1080`).

### 2. Breaking Change Penting di PaddleOCR 3.0 / `PP-OCRv5` (`inference.json`)
> **PERINGATAN KRUSIAL:** Mulai PaddleOCR 3.0 / PaddlePaddle 3.0 (`PP-OCRv5`), format model inference resmi **berubah dari `inference.pdmodel` menjadi `inference.json` + `inference.pdiparams`** (PIR / New IR format).
- Jika mengekspor model `PP-OCRv5` ke ONNX menggunakan `paddle2onnx`, **jangan** lagi memakai `--model_filename inference.pdmodel`, melainkan:
  ```bash
  paddle2onnx --model_dir ./PP-OCRv5_mobile_det_infer \
    --model_filename inference.json \
    --params_filename inference.pdiparams \
    --save_file ppocrv5_mobile_det.onnx \
    --opset_version 11
  ```
- **`PP-OCRv5` Unified Multilingual Mobile (~5M params):** Satu model ringan `PP-OCRv5_mobile_rec` kini mengenali **English + angka/simbol + Japanese + Simplified/Traditional Chinese** sekaligus tanpa perlu berganti model saat akun/server menampilkan pengumuman multi-bahasa. (Untuk Bahasa Thailand di LINE Rangers, gunakan dictionary/model `thai_PP-OCRv4` atau `latin_PP-OCRv4` untuk Indonesia/Inggris).

### 3. 5 Parameter Tuning Wajib untuk Kecepatan & Akurasi Bot Real-Time
1. **Matikan Angle Classification (`use_angle_cls=False` / `use_cls=False` / `use_textline_orientation=False`):**
   - Teks UI LINE Rangers selalu horizontal (`0°`), baik saat Landscape (`2340x1080`) maupun saat halaman portrait `LINE GAME Terms of Use` (`1080x1920`). Mematikan tahap `cls` memangkas waktu inferensi CPU sebesar **25%–35%** tanpa mengurangi akurasi.
2. **Crop ROI Terlebih Dahulu Sebelum OCR (Jangan Lempar Full `2340x1080` Mentah di Loop Cepat):**
   - Parameter default `det_limit_side_len=736` atau `960` akan mengecilkan gambar `2340x1080` hingga ~2.5x–3.2x sehingga badge angka kecil (`10/10`, `0/200`, `Lv.140`) kehilangan piksel.
   - **Best Practice:** Untuk pengecekan spesifik (misal judul popup `Rect(650, 40, 1690, 220)`, area modal tengah, atau tombol bawah), **crop ROI dulu** pada resolusi asli lalu jalankan `rec`-only (jika kotak tombol sudah pasti) atau `det+rec` dengan `det_limit_side_len=960` -> waktu inferensi turun ke **< 15–25 ms**!
3. **Naikkan `det_db_unclip_ratio` ke `1.7 – 2.0` untuk Font Ber-Outline Tebal (`linebold.ttf`):**
   - Outline hitam tebal di sekeliling huruf putih kadang membuat kotak DBNet default (`1.5`) terlalu rapat dan memotong huruf pertama/terakhir (`ACCEPT ALL` terbaca `CCEPT AL`). Menaikkan `unclip_ratio` ke `1.8` memastikan seluruh kata terbungkus utuh.
4. **Custom Dictionary / Allowlist + Fine-Tuning Sintetis dengan `linebold.ttf`:**
   - Karena kita sudah mengunduh font resmi game di [`game_resources/fonts/linebold.ttf`](./game_resources/fonts/linebold.ttf), kita dapat men-generate ribuan gambar kata sintetis identik 1:1 dengan render Cocos2d-x atau membatasi `character_dict_path` untuk menghilangkan salah baca (`0` vs `O`, `1` vs `I`, `/200`).
5. **Cara Integrasi ke APK Android Native FinalsLR (`arm64-v8a`, Tanpa Python!):**
   - Di Android Kotlin (`com.finals.lr`), **jangan** memaketkan framework Python PaddlePaddle. Gunakan **[RapidOCR-Android](https://github.com/RapidAI/RapidOCR)** berbasis **ONNX Runtime Mobile** atau **NCNN Vulkan/CPU** (`arm64-v8a`), yang menjalankan file `.onnx` / `.param+.bin` dari `PP-OCRv4` / `PP-OCRv5` secara native C++/JNI:
     - Ukuran model `mobile_det` + `mobile_rec` hanya **~10–14 MB** total.
     - Lisensi **Apache-2.0**, 100% offline, dan tidak bergantung pada Google Play Services.
     - Dapat menggantikan atau mendampingi `OcrEngine` (`MlKitOcrEngine.kt`) melalui interface `OcrEngine` yang sudah ada di FinalsLR!

---

## Bagian 2 — Pemanfaatan Game Resources Resmi (`https://ranger-kiwi.com/res`)

### 1. Arsitektur Resource di Balik `ranger-kiwi.com/res`
Dari hasil inspeksi `game-res.js` dan `/gameres/res/_list.js` pada `ranger-kiwi.com/res`:
1. **Mirror Lokal Cepat Tanpa Kuota Worker:** `https://ranger-kiwi.com/gameres/res/<path>` (memuat 1.424 file populer + font resmi `https://ranger-kiwi.com/fonts/linebold.ttf?v=2`).
2. **Upstream Full Unpacked Asset Index (4.126 Folder Game):** `https://rangers.lerico.net/res/` — khususnya direktori **`hd/`** (`hd/common/`, `hd/home/`, `hd/battle/`, `hd/area/`, `hd/special/`, `hd/gacha/`, `hd/friend/`, `hd/popup/`, `hd/laboratory/`) serta folder event (`event_attendance/`, `event_mission_ver2/`, `advent_select/`, `rewardbox/`).

Semua resource penting tersebut telah otomatis diunduh dan di-unpack (mendukung penuh format Cocos2d-x TexturePacker `.plist` + rotasi frame) oleh [`tools/harvest_game_resources.py`](./tools/harvest_game_resources.py) ke dalam folder [`game_resources/`](./game_resources/) (**`977` sprite RGBA transparan**).

### 2. Mengapa Sprite RGBA Murni Mengatasi Kelemahan Screenshot Template Matching?
Ketika kita memotong template dari screenshot/video (misal tombol `Close X`, ikon `Gift Box`, atau tombol `AUTO`), piksel di sudut luar tombol ikut merekam **background lobby/salju/efek cahaya di belakangnya**. Akibatnya, saat tema lobby berubah (misal event musim dingin -> kolaborasi baru) atau ada ledakan di battle, skor OpenCV `TM_CCOEFF_NORMED` bisa anjlok di bawah threshold `0.80`!

Dengan sprite RGBA asli dari `game_resources/unpacked_sprites/`:
- Setiap tombol dan ikon memiliki **Alpha Channel (`A = 0` pada area luar tombol, `A = 255` hanya pada piksel tombol murni)**.
- Di OpenCV (`cv2.matchTemplate(screen, rgb_template, cv2.TM_CCORR_NORMED, mask=alpha_channel)`), piksel background di luar siluet tombol **diabaikan 100%**!

### 3. Peta Folder Sprite Penting untuk Alur Bot FinalsLR

| Alur Otomasi | Folder Sprite Unpacked (`game_resources/unpacked_sprites/`) | Kegunaan Utama |
|---|---|---|
| **Popup Umum & Tombol Standar** | `hd__common__common_ui`, `common_popup_ui__common_popup_ui`, `hd__common__ml_common_en_16` | Frame tombol hijau/kuning/biru (`com_btn_*`), tombol close `X`, checkbox, tab popup, teks `OK`/`CANCEL`/`CONFIRM` |
| **Lobby / Home Screen & Quick Menu** | `hd__home__home_ui`, `hd__home__main_home_ui`, `hd__home__ml_home_en`, `hd__common__quick_menu` | Ikon `GIFT BOX`, `MISSION`, `GACHA`, `STAGE`, `FRIENDS`, `MY TEAM`, menu dropdown kanan atas |
| **Daily Login & Attendance** | `event_attendance__event_attendance`, `rewardbox__rewardbox`, `rewardbox__ml_rewardbox_en` | Stempel `REWARD EARNED`, kotak hadiah harian, Gift Box `ACCEPT ALL` |
| **Daily / Event Missions** | `event_mission_ver2__event_mission_ver2`, `event_mission_ver2__ml_event_mission_ver2_en`, `guild_mission__guild_mission` | Tab Daily/Weekly/Special Mission, tombol `Claim` / `Claim All`, indikator selesai |
| **Battle HUD & Hasil Stage** | `hd__battle__battle_icon`, `_standalone/hd__battle__auto_battle_icon.png`, `hd__battle__battle_clear`, `hd__battle__battle_clearbonus`, `hd__battle__battle_fail` | Tombol `AUTO`, `x2`, `Pause (||)`, `MISSILE`, layar `CLEAR`, peti bonus roulette, `LOSE`/`RETRY` |
| **Main / Special / Advent Stage** | `hd__area__entry`, `hd__special__special_stage_entry_ui`, `advent_entry__advent_entry`, `advent_select__advent` | Layar pilih tim, toggle item `Free`, tombol `NEXT` & `START` |
| **Friend Battle & PVP** | `hd__friend__friend_ui`, `pvp_main__ml_pvp_entry_en`, `pvp_popup__pvp_popup` | Navigasi daftar teman, tombol `Battle` / `Help All`, hasil PVP |
| **Gacha & Summon** | `hd__gacha__gacha_ui`, `hd__gacha__gacha_play_ui`, `hd__gacha__gacha_play_ui2` | Tab `RANGERS` / `GEAR`, tombol `Skip >`, `ONCE MORE`, `Go to Team`, banner `NORMAL` Friendship Gacha |

---

## Bagian 3 — Strategi Hybrid Terbaik ("Triple-Lock Automation") untuk FinalsLR

Untuk keandalan maksimal tanpa *blind tap* (sesuai aturan `AGENTS.md`):
1. **Lock 1 (ROI Geometry dari 7 Video):** Gunakan koordinat viewport aktif (`2160x1080` di dalam `2340x1080`, atau dipetakan ke `1920x1080`) dari `manifest.json` sehingga pencarian template hanya memindai `< 15%` area layar (4x–6x lebih cepat).
2. **Lock 2 (Alpha-Masked Sprite / Clean Keyframe Crop):** Cocokkan ikon/tombol menggunakan template bersih dari `keyframes/` atau sprite ber-mask alpha dari `game_resources/unpacked_sprites/` + cek saturasi piksel aktif (`isVividButtonPixel` untuk membedakan tombol kuning/hijau aktif vs abu-abu nonaktif).
3. **Lock 3 (PaddleOCR Bounding-Box Verification):** Verifikasi teks konfirmasi (`ATTENDANCE`, `0/200`, `Skip >`, `VICTORY`, `Select a team`, atau dialog `Network Error`) menggunakan PaddleOCR dengan `use_cls=False` pada ROI terkait sebelum melakukan tap atau menandai task selesai di `RunLedger`.
