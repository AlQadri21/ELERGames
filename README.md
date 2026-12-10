# ELERGames — LINE Rangers UI Workflows, Templates, PaddleOCR & Official Sprites

Repositori ini berisi hasil ekstraksi **alur kerja UI (State Machine)**, pasangan visual **Sebelum -> Sesudah (`BEFORE -> AFTER`)**, **34 template tombol/tab lossless**, **977 sprite RGBA resmi** (`ranger-kiwi.com/res` + font `linebold.ttf`), serta pipeline otomasi berbasis **PaddleOCR (`PP-OCRv4`/`PP-OCRv5` ONNX)** dari 7 rekaman layar LINE Rangers (`2340x1080`, Redmi Note 8 Pro `begonia`).

Repositori ini disiapkan agar **AI coding agent berikutnya** (Claude Code, Codex, Cursor, Antigravity, dll.) dapat langsung melanjutkan pengembangan modul otomasi tanpa harus memproses ulang video mentah.

---

## 1. Isi Repositori

> **Catatan cakupan (audit 2026-12-11):** dataset ini fondasi per-fitur
> dari 7 video, **belum mewakili keseluruhan game** dan alur per tugas
> belum sempurna (mis. Special Stage dan PVP belum ada battle-nya,
> awal reroll login/terms/nickname tidak terekam, 120/266 deskripsi
> transisi generik, keyframe PNG tidak ikut di clone). Rinciannya di
> [`AUDIT_CAKUPAN.md`](./AUDIT_CAKUPAN.md).

- **[`AUDIT_CAKUPAN.md`](./AUDIT_CAKUPAN.md)** — Audit jujur cakupan: bolong per goal, angka duplikat, kualitas template, dan rekaman yang masih dibutuhkan.
- **[`ALUR_KERJA_7_VIDEO.md`](./ALUR_KERJA_7_VIDEO.md)** — Katalog master alur kerja langkah demi langkah untuk seluruh 7 video (`273` state UI bersih & `266` transisi `SEBELUM -> SESUDAH`), lengkap dengan tabel geometri layar (`2340x1080` -> active Cocos2d-x `2:1` canvas `2160x1080` di `x=128..2287` -> konversi `1920x1080`).
- **[`PADDLEOCR_DAN_RANGER_KIWI_GUIDE.md`](./PADDLEOCR_DAN_RANGER_KIWI_GUIDE.md)** — Panduan teknis krusial penggunaan **PaddleOCR** (termasuk breaking change `PP-OCRv5` `inference.json`, tuning `use_cls=False` & `det_db_unclip_ratio=1.8`, serta integrasi native Android `arm64-v8a` via RapidOCR ONNX/NCNN) dan strategi *alpha-masked template matching* memakai sprite resmi.
- **[`manifest.json`](./manifest.json)** — Dataset JSON terstruktur berisi seluruh metadata 7 video, 273 state, seluruh hasil pembacaan bounding-box PaddleOCR `1440px` (`ocr_full_res: true`), deteksi `has_loading_spinner` (`192x192`), tombol terlihat, serta 266 transisi.
- **[`INDEX_VIEWER.html`](./INDEX_VIEWER.html)** — Dashboard visual interaktif offline dengan mode filter **Per Video Asli** dan **Per Tujuan Fitur (by_goal)**.
- **[`by_goal/`](./by_goal/)** + **[`ALUR_PER_TUJUAN_BY_GOAL.md`](./ALUR_PER_TUJUAN_BY_GOAL.md)** — Pengelompokan ulang per tujuan fitur (Opsi A, `extracted/01..07` tetap utuh): 9 folder `00_common_lobby_and_popups` s/d `08_gacha`, masing-masing berisi `FLOW.md`, `goal_workflow.json`, `keyframes/`, `before_after/`, dan `templates/` (`cropped/` + `sprites/` + `templates_manifest.json`), plus `by_goal/goals_manifest.json`. Pemetaan layar kontekstual bersifat *sequence-aware*; PNG layar penuh yang di-ignore git dicatat sebagai `asset_available: false` bila belum ada di disk.
- **[`cropped_templates/`](./cropped_templates/)** — **34 file PNG lossless** tombol, checkbox, tab, dan ikon navigasi (`btn_accept_all.png`, `btn_start.png`, `btn_battle.png`, `btn_skip.png`, `btn_once_more.png`, `chk_dont_show_today.png`, `nav_giftbox.png`, `tab_rangers.png`, dll.) beserta koordinat di [`templates_index.json`](./cropped_templates/templates_index.json).
- **[`game_resources/`](./game_resources/)** — **977 sprite UI resmi (`RGBA PNG` transparan)** hasil unpack Cocos2d-x TexturePacker `.plist` dari `ranger-kiwi.com/res` + font resmi [`fonts/linebold.ttf`](./game_resources/fonts/linebold.ttf) + [`catalog.json`](./game_resources/catalog.json).
- **[`extracted/01..07/`](./extracted/)** — Masing-masing folder video memuat:
  - `WORKFLOW.md` & `workflow.json`
  - `before_after/step_*_compare.jpg` (**266 kartu visual berdampingan `SEBELUM -> SESUDAH`** lengkap dengan bounding box area perubahan).
  - *(Catatan: Video mentah `*.mp4` ~7.26 GB dan tangkapan layar penuh `*.png` ~1.98 GB di-ignore di `.gitignore` agar ukuran repo tetap ~100 MB; file PNG penuh tetap tersedia di disk lokal `C:\Bots\Template Line Rangers\extracted\` atau dapat diregenerasi dari `.mp4` dengan `python tools/extract_workflows.py`).*
- **[`tools/`](./tools/)** — Skrip pipeline Python:
  - [`extract_workflows.py`](./tools/extract_workflows.py) — Deteksi state/transisi video, sanitasi frame Android SystemUI, PaddleOCR analyzer, deteksi loading spinner `192x192`, deduplikasi animasi idle, dan auto-crop 34 template.
  - [`harvest_game_resources.py`](./tools/harvest_game_resources.py) — Pengunduh & unpacker sprite Cocos2d-x `.plist` (format 2 & 3 termasuk rotasi frame) dari `ranger-kiwi.com/res`.
  - [`build_by_goal.py`](./tools/build_by_goal.py) — Builder pengelompokan `by_goal/` 9 tujuan fitur (`GOAL_SPECS`, `assign_video_states_and_transitions`, `build_by_goal_structure`).
  - [`build_viewer_and_docs.py`](./tools/build_viewer_and_docs.py) — Generator `ALUR_KERJA_7_VIDEO.md`, per-video `WORKFLOW.md`, `by_goal/`, dan `INDEX_VIEWER.html` (mode Per Video Asli + Per Tujuan Fitur).
  - [`test_pipeline.py`](./tools/test_pipeline.py) — Suite pengujian `unittest` (25 tes, termasuk `TestByGoalBuilderAndViewer`; seluruhnya lulus `OK`).

---

## 2. Pengelompokan Per Tujuan Fitur (`by_goal/`) — Selesai (Opsi A)

Pengguna memilih **Opsi A**: mempertahankan `extracted/01..07` tetap utuh dan membangun pengelompokan **Per Tujuan Fitur (`by_goal/`)** ke dalam 9 modul berikut. Sisa pekerjaan checkpoint 50% sudah diimplementasikan dan terverifikasi:

```text
by_goal/
├── 00_common_lobby_and_popups/   # Lobby, Quick Menu, Login/Attendance/Notice, Battle HUD umum (AUTO/x2)
├── 01_giftbox_and_missions/      # Gift Box (Accept All) & Daily/Event/Comeback Mission
├── 02_main_stage/                # Map -> Team/Item -> Support -> Battle -> Clear/Roulette
├── 03_special_stage/             # Planet Map -> Entry -> Team/Support
├── 04_advent_stage/              # Advent Map -> Difficulty/Entry -> Support -> Battle -> Clear
├── 05_guild_raid/                # Guild Lobby -> Guardian -> Raid Team -> Raid Complete
├── 06_pvp_arena/                 # PVP League Intro/Ranker -> Battle
├── 07_friend_battle/             # Friend List -> Guardian/Team Setup -> Battle
└── 08_gacha/                     # Gabungan Video 06 + 07 (Rangers/Gear/Normal -> Confirm -> Skip -> Result)
```

### Regenerasi & Verifikasi

```bash
python tools/build_by_goal.py          # bangun ulang by_goal/ + ALUR_PER_TUJUAN_BY_GOAL.md
python tools/build_viewer_and_docs.py  # sekalian ALUR_KERJA_7_VIDEO.md + INDEX_VIEWER.html
cd tools && python -m unittest test_pipeline -v   # 25 tes, OK
```

Catatan: `PaddleOcrAnalyzer` kini mendukung kedua nama API RapidOCR (`text_detector`/`text_recognizer` dan `text_det`/`text_rec` pada `rapidocr-onnxruntime` yang lebih baru).
