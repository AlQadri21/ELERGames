"""
Documentation & Interactive Offline Dashboard Generator for:
  C:\\Bots\\Template Line Rangers
Reads:
  - manifest.json (extracted states, before/after transitions, PaddleOCR boxes)
  - game_resources/catalog.json (977 unpacked LINE Rangers UI sprites + linebold.ttf)
Generates:
  - extracted/<video>/WORKFLOW.md (per-video detailed step-by-step workflow)
  - ALUR_KERJA_7_VIDEO.md (master workflow & automation blueprint across all 7 videos)
  - PADDLEOCR_DAN_RANGER_KIWI_GUIDE.md (critical PaddleOCR PP-OCRv4/v5 + ranger-kiwi.com/res engineering guide)
  - by_goal/<00..08>/ (per-goal regrouping, via build_by_goal.py) +
    ALUR_PER_TUJUAN_BY_GOAL.md
  - INDEX_VIEWER.html (self-contained offline visual viewer for Before/After
    pairs, Keyframes, OCR, & Sprites, filterable Per Video Asli or
    Per Tujuan Fitur (by_goal))
"""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

from build_by_goal import build_by_goal_structure


def infer_video_theme(vid: dict[str, Any]) -> str:
    """
    Infer chronological feature flow purely from canonical classified `screen_type`
    labels (never raw notice paragraphs) so themes reflect actual visited features.
    """
    screens = [s["screen_type"].lower() for s in vid.get("states", [])]
    ordered_themes: list[str] = []

    def add_theme(t: str) -> None:
        if t not in ordered_themes:
            ordered_themes.append(t)

    for sc in screens:
        if "attendance" in sc or "login / event bonus" in sc or "event notice" in sc or "notice board" in sc:
            add_theme("Attendance & Login Popups")
        elif "comeback / event mission" in sc or "mission" in sc:
            add_theme("Daily/Event Missions")
        elif "gift box" in sc or "unclaimed gift" in sc:
            add_theme("Gift Box Claim")
        elif "special stage" in sc:
            add_theme("Special Stage")
        elif "advent stage" in sc:
            add_theme("Advent Stage & Battle" if any("battle gameplay" in x for x in screens) else "Advent Stage")
        elif "main stage" in sc or sc.startswith(("stage: tutorial", "stage: team", "stage: select")):
            add_theme("Main Stage & Battle")
        elif "guild raid" in sc or "guild lobby" in sc or "guild:" in sc:
            add_theme("Guild & Guild Raid")
        elif "pvp" in sc:
            add_theme("PVP League")
        elif "friend battle" in sc:
            add_theme("Friend Battle")
        elif "gacha: summon" in sc or "gacha: result" in sc or "gacha confirm" in sc:
            add_theme("Gacha Summon & Result")
        elif "gacha menu (gear)" in sc or "gacha menu (normal gear)" in sc:
            add_theme("Gacha Menu (Rangers & Gear)")
        elif "gacha menu" in sc:
            add_theme("Gacha Menu")
        elif "leonard lab" in sc:
            add_theme("Leonard Lab")

    if "Gacha Menu (Rangers & Gear)" in ordered_themes and "Gacha Menu" in ordered_themes:
        ordered_themes = [t for t in ordered_themes if t != "Gacha Menu"]
    if "Gacha Summon & Result" in ordered_themes:
        ordered_themes = [t for t in ordered_themes if not t.startswith("Gacha Menu")]

    return " -> ".join(ordered_themes[:4]) if ordered_themes else "UI Navigation & Gameplay Flow"


def write_per_video_workflow_md(root: Path, vid: dict[str, Any], theme: str) -> None:
    folder = root / "extracted" / vid["folder"]
    lines: list[str] = [
        f"# Alur Kerja Video {vid['video_index']:02d}: `{vid['video_file']}`",
        "",
        f"- **Tema Utama Alur:** {theme}",
        f"- **Durasi:** `{vid['duration_formatted']}` (`{vid['duration_sec']}s`, `{vid['total_frames']}` frames @ `{vid['fps']} fps`)",
        f"- **Resolusi Rekaman:** `{vid['resolution'][0]}x{vid['resolution'][1]}` (Active Game Viewport: `x={vid['active_viewport'][0]}..{vid['active_viewport'][2]}, y={vid['active_viewport'][1]}..{vid['active_viewport'][3]}`)",
        f"- **State UI Unik (Keyframes):** `{vid['distinct_states_count']}` foto PNG lossless (`keyframes/`)",
        f"- **Transisi Sebelum & Sesudah:** `{vid['transitions_count']}` pasang foto + kartu perbandingan (`before_after/`)",
        "",
        "---",
        "",
        "## 1. Daftar State / Layar / Popup Terbaik (`keyframes/`)",
        "",
        "| # | Waktu | Layar / Popup | Durasi | Tombol Terdeteksi (Koordinat 2340x1080) | Teks Utama (PaddleOCR) | File Foto |",
        "|---|---|---|---|---|---|---|",
    ]

    for st in vid["states"]:
        btns = ", ".join(f"`{b}`" for b in st["visible_buttons"][:5]) or "-"
        txts = " · ".join(st["ocr_summary"][:6]).replace("|", "/") or "-"
        lines.append(
            f"| S{st['state_id']:02d} | `{st['keyframe_time']}` | **{st['screen_type']}** | `{st['duration_sec']}s` | {btns} | {txts[:110]} | [`{Path(st['keyframe_file']).name}`]({st['keyframe_file']}) |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 2. Alur Transisi Popup & Pergerakan Sebelum -> Sesudah (`before_after/`)",
        "",
        "| Step | Jenis | Waktu Sebelum -> Sesudah | Aksi / Pergerakan | Area Berubah (2340x1080 -> 1920x1080) | Foto Sebelum | Foto Sesudah | Kartu Visual |",
        "|---|---|---|---|---|---|---|---|",
    ])

    for tr in vid["transitions"]:
        c23 = tr["changed_center_2340"]
        c19 = tr["changed_center_1920"]
        coord_str = f"`({c23[0]}, {c23[1]})` -> `({c19[0]}, {c19[1]})`"
        b_fn = Path(tr["before_file"]).name
        a_fn = Path(tr["after_file"]).name
        c_fn = Path(tr["compare_file"]).name
        lines.append(
            f"| T{tr['step_id']:02d} | `{tr['transition_kind']}` | `{tr['before_time']}` -> `{tr['after_time']}` | {tr['action_description'].replace('|', '/')} | {coord_str} | [`before`]({tr['before_file']}) | [`after`]({tr['after_file']}) | [`compare`]({tr['compare_file']}) |"
        )

    lines.append("")
    (folder / "WORKFLOW.md").write_text("\n".join(lines), encoding="utf-8")


def write_master_workflow_md(root: Path, manifest: dict[str, Any], catalog: dict[str, Any]) -> None:
    crops_idx_path = root / "cropped_templates" / "templates_index.json"
    crops_meta = (
        json.loads(crops_idx_path.read_text(encoding="utf-8")).get("templates", [])
        if crops_idx_path.exists()
        else []
    )

    vids = manifest.get("videos", [])
    total_sec = sum(float(v.get("duration_sec", 0.0)) for v in vids)
    total_frames = sum(int(v.get("total_frames", 0)) for v in vids)
    avg_fps = int(round(total_frames / total_sec)) if total_sec > 0 and total_frames > 0 else 58
    dur_min = int(total_sec) // 60
    dur_rem_sec = int(total_sec) % 60
    dur_summary = f"{dur_min} menit {dur_rem_sec:02d} detik" if total_sec > 0 else "0 menit 00 detik"

    lines: list[str] = [
        "# Master Alur Kerja & Katalog Foto Template (7 Video LINE Rangers)",
        "",
        "Dokumen ini merangkum ekstraksi foto **State Terbaik (Keyframes)** serta pasangan **Sebelum & Sesudah (`BEFORE -> AFTER`)** untuk setiap popup, tombol, tab, dan pergerakan layar dari seluruh 7 video di `C:\\Bots\\Template Line Rangers`, lengkap dengan pembacaan teks & koordinat otomatis berbasis **PaddleOCR (PP-OCR ONNX)**, auto-cropped button templates, dan **977 sprite UI resmi** dari `ranger-kiwi.com/res`.",
        "",
        "## Ringkasan Ekstraksi",
        "",
        f"- **Total Video Dianalisis:** `{manifest['video_count']}` video (`{dur_summary}`, `{total_frames:,}` total frames @ ~{avg_fps} fps)",
        f"- **Total Keyframes State UI Bersih (Lossless PNG `2340x1080`):** `{manifest['total_distinct_states']}` foto (panel notifikasi Android non-game telah disanitasi otomatis)",
        f"- **Total Pasang Transisi Sebelum & Sesudah:** `{manifest['total_before_after_transitions']}` transisi (`{manifest['total_before_after_transitions'] * 2}` foto PNG lossless + `{manifest['total_before_after_transitions']}` kartu visual `compare.jpg`)",
        f"- **Total Auto-Cropped UI Button & Tab Templates (`cropped_templates/`):** `{len(crops_meta) or len(list((root / 'cropped_templates').glob('*.png')))}` file PNG lossless siap pakai",
        f"- **Total Sprite UI Resmi Ter-unpack (`ranger-kiwi.com/res`):** `{catalog.get('total_unpacked_sprites', 0)}` file RGBA PNG transparan + font resmi `linebold.ttf`",
        "- **Interactive Visual Dashboard:** Buka [`INDEX_VIEWER.html`](./INDEX_VIEWER.html) langsung di browser (100% offline).",
        "",
        "### Geometri Layar Penting (Redmi Note 8 Pro `begonia`)",
        "",
        "| Parameter | Nilai | Catatan Otomasi FinalsLR |",
        "|---|---|---|",
        "| Resolusi Native Video | `2340 x 1080` | FHD+ 19.5:9 Landscape |",
        "| Margin Hitam Kiri (Notch/Cutout) | `x = 0 .. 127` (`128 px`) | Jangan lakukan template match di area hitam ini |",
        "| **Active Game Canvas** | **`x = 128 .. 2287, y = 0 .. 1079` (`2160 x 1080`)** | Rasio tepat `2:1` Cocos2d-x HD viewport |",
        "| Margin Hitam Kanan | `x = 2288 .. 2339` (`52 px`) | Area bar sistem kanan |",
        "| Rumus Konversi ke Profil `1920x1080` | `x_1920 = round((x_2340 - 128) * 1920 / 2160)` | `y_1080 = y_2340` (tinggi identik `1080 px`) |",
        "",
        "---",
        "",
        "## Indeks 7 Video & Ringkasan Alur Kerja",
        "",
        "| No | File Video | Durasi | Tema / Fitur Game | States | Sebelum->Sesudah | Detail Alur |",
        "|---|---|---|---|---|---|---|",
    ]

    video_themes: list[str] = []
    for vid in manifest["videos"]:
        theme = infer_video_theme(vid)
        video_themes.append(theme)
        wf_rel = f"extracted/{vid['folder']}/WORKFLOW.md"
        lines.append(
            f"| {vid['video_index']:02d} | `{vid['video_file']}` | `{vid['duration_formatted']}` | **{theme}** | `{vid['distinct_states_count']}` | `{vid['transitions_count']}` | [`WORKFLOW.md`]({wf_rel}) |"
        )

    if crops_meta:
        lines.extend([
            "",
            "---",
            "",
            "## Katalog Auto-Cropped Button & Tab Templates (`cropped_templates/`)",
            "",
            "| Template File | Label OCR | Confidence | Ukuran | Koordinat `2340x1080` | Koordinat `1920x1080` | Sumber Video |",
            "|---|---|---|---|---|---|---|",
        ])
        for c in crops_meta:
            c23 = c.get("center_2340", [0, 0])
            c19 = c.get("center_1920", [0, 0])
            lines.append(
                f"| [`{c['file']}`](cropped_templates/{c['file']}) | `{c['text']}` | `{c['confidence']}` | `{c.get('width', '-')}x{c.get('height', '-')}` | `({c23[0]}, {c23[1]})` | `({c19[0]}, {c19[1]})` | `{c['source_video']}` |"
            )

    lines.append("")
    for vid, theme in zip(manifest["videos"], video_themes):
        write_per_video_workflow_md(root, vid, theme)
        lines.extend([
            "---",
            "",
            f"## Video {vid['video_index']:02d}: `{vid['video_file']}` — {theme}",
            "",
            f"- **Folder Output:** [`extracted/{vid['folder']}/`](./extracted/{vid['folder']}/) ([Detail Lengkap `WORKFLOW.md`](./extracted/{vid['folder']}/WORKFLOW.md))",
            f"- **Durasi:** `{vid['duration_formatted']}` | **Keyframes:** `{vid['distinct_states_count']}` | **Transisi Sebelum/Sesudah:** `{vid['transitions_count']}`",
            "",
            "### Urutan Alur Kerja (Step-by-Step State Machine)",
            "",
        ])
        for tr in vid["transitions"]:
            c23 = tr["changed_center_2340"]
            c19 = tr["changed_center_1920"]
            lines.append(
                f"{tr['step_id']}. **`[{tr['before_time']} -> {tr['after_time']}]` ({tr['transition_kind']})** — {tr['action_description']}  \n"
                f"   - Pusat area berubah (bukan titik tap): Native `({c23[0]}, {c23[1]})` | Norm-1920 `({c19[0]}, {c19[1]})`  \n"
                f"   - Foto: [`Sebelum`](extracted/{vid['folder']}/{tr['before_file']}) · "
                f"[`Sesudah`](extracted/{vid['folder']}/{tr['after_file']}) · "
                f"[`Kartu Perbandingan`](extracted/{vid['folder']}/{tr['compare_file']})"
            )
        lines.append("")

    (root / "ALUR_KERJA_7_VIDEO.md").write_text("\n".join(lines), encoding="utf-8")


def write_paddleocr_and_kiwi_guide(root: Path, catalog: dict[str, Any]) -> None:
    content = f"""# Panduan Teknis Krusial: PaddleOCR (`PP-OCRv4`/`PP-OCRv5`) & Game Resources (`ranger-kiwi.com/res`)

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
  paddle2onnx --model_dir ./PP-OCRv5_mobile_det_infer \\
    --model_filename inference.json \\
    --params_filename inference.pdiparams \\
    --save_file ppocrv5_mobile_det.onnx \\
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

Semua resource penting tersebut telah otomatis diunduh dan di-unpack (mendukung penuh format Cocos2d-x TexturePacker `.plist` + rotasi frame) oleh [`tools/harvest_game_resources.py`](./tools/harvest_game_resources.py) ke dalam folder [`game_resources/`](./game_resources/) (**`{catalog.get('total_unpacked_sprites', 0)}` sprite RGBA transparan**).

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
"""
    (root / "PADDLEOCR_DAN_RANGER_KIWI_GUIDE.md").write_text(content.strip() + "\n", encoding="utf-8")


def _compact_goals(
    root: Path, goals_summary: dict[str, Any] | None
) -> list[dict[str, Any]]:
    """Goal collections shaped like compact videos for the viewer JS."""
    workflows: list[dict[str, Any]] = []
    if goals_summary and goals_summary.get("goal_workflows"):
        workflows = goals_summary["goal_workflows"]
    else:
        # Fall back to whatever a previous build_by_goal.py run left on disk.
        for wf_path in sorted((root / "by_goal").glob("*/goal_workflow.json")):
            try:
                workflows.append(json.loads(wf_path.read_text(encoding="utf-8")))
            except (OSError, json.JSONDecodeError):
                continue
    compact = []
    for g in workflows:
        slug = g["slug"]
        compact.append({
            "slug": slug,
            "title": g.get("title", slug),
            "description": g.get("description", ""),
            "display_title": f"{slug} — {g.get('title', slug)}",
            "counts": g.get("counts", {}),
            "states": [
                {
                    "state_id": s["state_id"],
                    "screen_type": s["screen_type"],
                    "keyframe_time": s.get("keyframe_time", "-"),
                    "duration_sec": s.get("duration_sec", 0),
                    "sharpness": s.get("sharpness", 0),
                    "keyframe_file": f"by_goal/{slug}/{s['by_goal_keyframe_file']}",
                    "visible_buttons": s.get("visible_buttons", []),
                    "ocr_summary": s.get("ocr_summary", []),
                    "source_label": (
                        f"V{s.get('source_video_index', 0):02d} "
                        f"S{s['state_id']:02d}"
                    ),
                }
                for s in g.get("states", [])
            ],
            "transitions": [
                {
                    "step_id": t["step_id"],
                    "transition_kind": t.get("transition_kind", "-"),
                    "before_time": t.get("before_time", "-"),
                    "after_time": t.get("after_time", "-"),
                    "from_screen": t.get("from_screen", ""),
                    "to_screen": t.get("to_screen", ""),
                    "action_description": t.get("action_description", ""),
                    "changed_center_2340": t.get("changed_center_2340", [0, 0]),
                    "changed_center_1920": t.get("changed_center_1920", [0, 0]),
                    "before_file": f"by_goal/{slug}/{t['by_goal_before_file']}",
                    "after_file": f"by_goal/{slug}/{t['by_goal_after_file']}",
                    "compare_file": f"by_goal/{slug}/{t['by_goal_compare_file']}",
                    "source_label": (
                        f"V{t.get('source_video_index', 0):02d} "
                        f"Step {t['step_id']:02d}"
                    ),
                }
                for t in g.get("transitions", [])
            ],
        })
    return compact


def write_interactive_viewer_html(
    root: Path,
    manifest: dict[str, Any],
    catalog: dict[str, Any],
    goals_summary: dict[str, Any] | None = None,
) -> None:
    # Compact JSON payloads embedded directly so INDEX_VIEWER.html works 100% offline via file:// without CORS errors!
    compact_videos = []
    for v in manifest["videos"]:
        theme = infer_video_theme(v)
        compact_videos.append({
            "video_index": v["video_index"],
            "video_file": v["video_file"],
            "display_title": f"Video #{v['video_index']}: {v['video_file']}",
            "folder": v["folder"],
            "theme": theme,
            "duration_formatted": v["duration_formatted"],
            "fps": v["fps"],
            "resolution": v["resolution"],
            "active_viewport": v["active_viewport"],
            "distinct_states_count": v["distinct_states_count"],
            "transitions_count": v["transitions_count"],
            "states": [
                {
                    "state_id": s["state_id"],
                    "screen_type": s["screen_type"],
                    "keyframe_time": s["keyframe_time"],
                    "duration_sec": s["duration_sec"],
                    "sharpness": s["sharpness"],
                    "keyframe_file": f"extracted/{v['folder']}/{s['keyframe_file']}",
                    "visible_buttons": s["visible_buttons"],
                    "ocr_summary": s["ocr_summary"],
                }
                for s in v["states"]
            ],
            "transitions": [
                {
                    "step_id": t["step_id"],
                    "transition_kind": t["transition_kind"],
                    "before_time": t["before_time"],
                    "after_time": t["after_time"],
                    "from_screen": t["from_screen"],
                    "to_screen": t["to_screen"],
                    "action_description": t["action_description"],
                    "changed_center_2340": t["changed_center_2340"],
                    "changed_center_1920": t["changed_center_1920"],
                    "before_file": f"extracted/{v['folder']}/{t['before_file']}",
                    "after_file": f"extracted/{v['folder']}/{t['after_file']}",
                    "compare_file": f"extracted/{v['folder']}/{t['compare_file']}",
                }
                for t in v["transitions"]
            ],
        })

    sprite_samples = []
    for sp in catalog.get("standalone_sprites", []):
        if sp.get("width", 0) >= 24 and sp.get("height", 0) >= 20:
            sprite_samples.append({
                "atlas": "_standalone",
                "name": Path(sp["rel_path"]).name,
                "w": sp["width"],
                "h": sp["height"],
                "path": f"game_resources/{sp['rel_path']}",
            })
    for atl in catalog.get("atlases", []):
        if "sprites" not in atl:
            continue
        for sp in atl["sprites"]:
            if sp["width"] >= 24 and sp["height"] >= 20:
                sprite_samples.append({
                    "atlas": atl["atlas"],
                    "name": sp["name"],
                    "w": sp["width"],
                    "h": sp["height"],
                    "path": f"game_resources/{sp['rel_path']}",
                })

    crops_idx_path = root / "cropped_templates" / "templates_index.json"
    if crops_idx_path.exists():
        raw_crops = json.loads(crops_idx_path.read_text(encoding="utf-8")).get("templates", [])
        crop_list = [
            {
                "name": c["file"],
                "text": c.get("text", ""),
                "conf": c.get("confidence", 0),
                "w": c.get("width", 0),
                "h": c.get("height", 0),
                "c23": c.get("center_2340", [0, 0]),
                "c19": c.get("center_1920", [0, 0]),
                "path": f"cropped_templates/{c['file']}",
            }
            for c in raw_crops
        ]
    else:
        crops = sorted((root / "cropped_templates").glob("*.png"))
        crop_list = [{"name": p.name, "text": p.stem, "path": f"cropped_templates/{p.name}"} for p in crops]

    compact_goals = _compact_goals(root, goals_summary)
    data_js = json.dumps(
        {
            "videos": compact_videos,
            "goals": compact_goals,
            "sprites": sprite_samples,
            "crops": crop_list,
            "totals": {
                "videos": manifest["video_count"],
                "goals": len(compact_goals),
                "states": manifest["total_distinct_states"],
                "transitions": manifest["total_before_after_transitions"],
                "crops": len(crop_list),
                "sprites": catalog.get("total_unpacked_sprites", 0),
            },
        },
        ensure_ascii=False,
    ).replace("</", "<\\/")

    html_doc = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>LINE Rangers — Workflow, Before/After & Template Explorer</title>
<style>
  :root {{
    --bg: #121417;
    --bar: #181C21;
    --card: #1B1F24;
    --pill: #232830;
    --line: #282E36;
    --text: #F1F5F9;
    --muted: #94A3B8;
    --accent: #22D47F;
    --amber: #F59E0B;
    --blue: #38BDF8;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    background: var(--bg); color: var(--text); line-height: 1.45;
  }}
  header {{
    position: sticky; top: 0; z-index: 20;
    background: rgba(24, 28, 33, 0.95); backdrop-filter: blur(8px);
    border-bottom: 1px solid var(--line); padding: 14px 22px;
    display: flex; flex-wrap: wrap; gap: 14px; align-items: center; justify-content: space-between;
  }}
  .brand h1 {{ margin: 0; font-size: 18px; font-weight: 700; letter-spacing: -0.01em; }}
  .brand p {{ margin: 2px 0 0; font-size: 12px; color: var(--muted); }}
  .kpis {{ display: flex; gap: 10px; flex-wrap: wrap; }}
  .kpi {{
    background: var(--pill); border: 1px solid var(--line); border-radius: 8px;
    padding: 6px 12px; font-size: 12px; color: var(--muted);
  }}
  .kpi strong {{ color: var(--accent); font-size: 14px; margin-right: 4px; }}
  .layout {{ display: grid; grid-template-columns: 290px 1fr; min-height: calc(100vh - 68px); }}
  aside {{
    background: var(--bar); border-right: 1px solid var(--line); padding: 14px;
    overflow-y: auto;
  }}
  .nav-title {{ font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); margin: 8px 4px; }}
  .vid-btn {{
    width: 100%; text-align: left; background: transparent; color: var(--text);
    border: 1px solid transparent; border-radius: 10px; padding: 10px 12px; margin-bottom: 6px;
    cursor: pointer; transition: 0.15s;
  }}
  .vid-btn:hover {{ background: var(--pill); }}
  .vid-btn.active {{ background: var(--pill); border-color: var(--accent); }}
  .vid-btn .vt {{ font-weight: 600; font-size: 13px; display: flex; justify-content: space-between; }}
  .vid-btn .vs {{ font-size: 11px; color: var(--accent); margin-top: 3px; }}
  .vid-btn .vm {{ font-size: 11px; color: var(--muted); margin-top: 3px; }}
  main {{ padding: 18px 24px; overflow-y: auto; }}
  .toolbar {{
    display: flex; flex-wrap: wrap; gap: 10px; align-items: center; justify-content: space-between;
    margin-bottom: 16px; background: var(--card); border: 1px solid var(--line);
    padding: 12px 14px; border-radius: 12px;
  }}
  .tabs {{ display: flex; gap: 6px; flex-wrap: wrap; }}
  .tab {{
    background: var(--pill); color: var(--muted); border: 1px solid var(--line);
    padding: 7px 14px; border-radius: 8px; font-size: 13px; font-weight: 600; cursor: pointer;
  }}
  .tab.active {{ background: var(--accent); color: #081c12; border-color: var(--accent); }}
  input[type="search"] {{
    background: var(--bg); color: var(--text); border: 1px solid var(--line);
    border-radius: 8px; padding: 7px 12px; min-width: 240px; font-size: 13px;
  }}
  .step-card {{
    background: var(--card); border: 1px solid var(--line); border-radius: 12px;
    padding: 14px; margin-bottom: 16px;
  }}
  .step-head {{
    display: flex; flex-wrap: wrap; gap: 8px; align-items: center; justify-content: space-between;
    margin-bottom: 10px;
  }}
  .badge {{
    font-size: 11px; font-weight: 700; padding: 3px 8px; border-radius: 6px;
    background: var(--pill); color: var(--accent); border: 1px solid var(--line);
  }}
  .badge.popup {{ color: var(--amber); }}
  .badge.toggle {{ color: var(--blue); }}
  .pair-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
  .img-box {{
    background: #0b0d10; border: 1px solid var(--line); border-radius: 8px; overflow: hidden;
  }}
  .img-box .cap {{
    padding: 6px 10px; font-size: 12px; font-weight: 600; background: var(--bar);
    display: flex; justify-content: space-between; color: var(--muted);
  }}
  .img-box img {{ width: 100%; display: block; cursor: zoom-in; }}
  .kf-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(360px, 1fr)); gap: 14px; }}
  .ocr-chips {{ display: flex; flex-wrap: wrap; gap: 5px; margin-top: 8px; }}
  .chip {{
    font-size: 11px; background: var(--pill); color: var(--text);
    padding: 2px 7px; border-radius: 5px; border: 1px solid var(--line);
  }}
  .chip.btn-chip {{ border-color: rgba(34,212,127,0.5); color: var(--accent); }}
  .sprite-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px; }}
  .sprite-card {{
    background: var(--card); border: 1px solid var(--line); border-radius: 10px;
    padding: 10px; text-align: center;
  }}
  .sprite-preview {{
    height: 84px; display: flex; align-items: center; justify-content: center;
    background-image: linear-gradient(45deg, #181c21 25%, transparent 25%),
                      linear-gradient(-45deg, #181c21 25%, transparent 25%),
                      linear-gradient(45deg, transparent 75%, #181c21 75%),
                      linear-gradient(-45deg, transparent 75%, #181c21 75%);
    background-size: 16px 16px; background-position: 0 0, 0 8px, 8px -8px, -8px 0;
    border-radius: 6px; margin-bottom: 6px; overflow: hidden;
  }}
  .sprite-preview img {{ max-width: 100%; max-height: 78px; cursor: zoom-in; }}
  .sprite-name {{ font-size: 11px; word-break: break-all; color: var(--text); font-weight: 600; }}
  .sprite-meta {{ font-size: 10px; color: var(--muted); margin-top: 2px; }}
  #lightbox {{
    position: fixed; inset: 0; background: rgba(0,0,0,0.9); z-index: 100;
    display: none; align-items: center; justify-content: center; flex-direction: column; padding: 20px;
  }}
  #lightbox img {{ max-width: 96vw; max-height: 88vh; border: 1px solid var(--line); border-radius: 6px; }}
  #lightbox p {{ color: var(--text); font-size: 13px; margin-top: 10px; }}
  @media (max-width: 900px) {{
    .layout {{ grid-template-columns: 1fr; }}
    .pair-grid {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body>
<header>
  <div class="brand">
    <h1>LINE Rangers — Video Workflow, Before/After & Game Resource Suite</h1>
    <p>PaddleOCR (PP-OCR ONNX) + Multi-Signal Transition Detector + ranger-kiwi.com/res Unpacked Sprites</p>
  </div>
  <div class="kpis" id="kpis"></div>
</header>
<div class="layout">
  <aside>
    <div class="nav-title">Mode Filter</div>
    <div class="tabs" id="browseModeTabs" style="margin-bottom:12px;">
      <button class="tab active" data-browse="video" onclick="selectBrowseMode('video')">Per Video Asli</button>
      <button class="tab" data-browse="by_goal" onclick="selectBrowseMode('by_goal')">Per Tujuan Fitur (by_goal)</button>
    </div>
    <div class="nav-title" id="collectionTitle">Daftar 7 Video Rekaman</div>
    <div id="videoList"></div>
    <div class="nav-title" style="margin-top:18px;">Aset Global</div>
    <button class="vid-btn" id="btnCrops" onclick="selectGlobal('crops')">
      <div class="vt"><span>Auto-Cropped Templates</span></div>
      <div class="vm">Tombol bersih hasil crop PaddleOCR</div>
    </button>
    <button class="vid-btn" id="btnSprites" onclick="selectGlobal('sprites')">
      <div class="vt"><span>Game Resources (Kiwi/Lerico)</span></div>
      <div class="vm">Sprite RGBA murni (.plist unpacked)</div>
    </button>
  </aside>
  <main>
    <div class="toolbar">
      <div class="tabs" id="modeTabs">
        <button class="tab active" data-mode="transitions" onclick="setMode('transitions')">Sebelum & Sesudah (Before -> After)</button>
        <button class="tab" data-mode="compare" onclick="setMode('compare')">Kartu Storyboard</button>
        <button class="tab" data-mode="keyframes" onclick="setMode('keyframes')">Foto Terbaik (Keyframes + OCR)</button>
      </div>
      <input type="search" id="searchBox" placeholder="Filter teks OCR / tombol / nama sprite..." oninput="render()"/>
    </div>
    <div id="content"></div>
  </main>
</div>
<div id="lightbox" onclick="this.style.display='none'">
  <img id="lbImg" src="" alt="Preview"/>
  <p id="lbCap"></p>
</div>
<script>
const DATA = {data_js};
let browseMode = 'video'; // 'video' (Per Video Asli) | 'by_goal' (Per Tujuan Fitur)
let currentVideoIdx = 0;
let currentGoalIdx = 0;
let globalView = null; // null | 'crops' | 'sprites'
let currentMode = 'transitions';

function esc(val) {{
  return String(val ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}}

function openLightbox(src, cap) {{
  document.getElementById('lbImg').src = src;
  document.getElementById('lbCap').textContent = cap || src;
  document.getElementById('lightbox').style.display = 'flex';
}}

document.addEventListener('error', (ev) => {{
  const img = ev.target;
  if (img && img.tagName === 'IMG' && !img.dataset.missing) {{
    img.dataset.missing = '1';
    const note = document.createElement('div');
    note.style.cssText = 'padding:18px 12px;color:var(--muted);font-size:12px;text-align:center';
    note.textContent = 'PNG tidak ada di clone (di-ignore git) — kartu compare tetap tersedia, atau jalankan build di disk lokal.';
    img.replaceWith(note);
  }}
}}, true);

document.addEventListener('click', (ev) => {{
  const img = ev.target.closest('img[data-lb-src]');
  if (img) {{
    openLightbox(img.getAttribute('data-lb-src'), img.getAttribute('data-lb-cap'));
  }}
}});

function init() {{
  const t = DATA.totals;
  document.getElementById('kpis').innerHTML = `
    <div class="kpi"><strong>${{t.videos}}</strong>Video</div>
    <div class="kpi"><strong>${{t.goals || (DATA.goals || []).length}}</strong>Tujuan Fitur (by_goal)</div>
    <div class="kpi"><strong>${{t.states}}</strong>Keyframes Bersih</div>
    <div class="kpi"><strong>${{t.transitions}}</strong>Pasang Sebelum/Sesudah</div>
    <div class="kpi"><strong>${{t.crops || DATA.crops.length}}</strong>Cropped Buttons</div>
    <div class="kpi"><strong>${{t.sprites}}</strong>Sprite Game Resmi</div>
  `;
  renderSidebar();
  render();
}}

function renderSidebar() {{
  const el = document.getElementById('videoList');
  document.querySelectorAll('#browseModeTabs .tab').forEach(b => b.classList.toggle('active', b.dataset.browse === browseMode));
  if (browseMode === 'by_goal') {{
    document.getElementById('collectionTitle').textContent = 'Daftar 9 Tujuan Fitur (by_goal)';
    el.innerHTML = (DATA.goals || []).map((g, idx) => `
      <button class="vid-btn ${{globalView === null && currentGoalIdx === idx ? 'active' : ''}}" onclick="selectGoal(${{idx}})">
        <div class="vt"><span>${{esc(g.slug)}}</span></div>
        <div class="vs">${{esc(g.title)}}</div>
        <div class="vm">${{g.states.length}} states · ${{g.transitions.length}} sebelum/sesudah</div>
      </button>
    `).join('');
  }} else {{
    document.getElementById('collectionTitle').textContent = 'Daftar 7 Video Rekaman';
    el.innerHTML = DATA.videos.map((v, idx) => `
      <button class="vid-btn ${{globalView === null && currentVideoIdx === idx ? 'active' : ''}}" onclick="selectVideo(${{idx}})">
        <div class="vt"><span>#${{String(v.video_index).padStart(2,'0')}} · ${{esc(v.video_file.replace('screen-20261210-',''))}}</span><span>${{esc(v.duration_formatted)}}</span></div>
        <div class="vs">${{esc(v.theme)}}</div>
        <div class="vm">${{v.distinct_states_count}} states · ${{v.transitions_count}} sebelum/sesudah</div>
      </button>
    `).join('');
  }}
  document.getElementById('btnCrops').classList.toggle('active', globalView === 'crops');
  document.getElementById('btnSprites').classList.toggle('active', globalView === 'sprites');
  document.getElementById('modeTabs').style.display = globalView === null ? 'flex' : 'none';
}}

function selectBrowseMode(mode) {{
  browseMode = mode;
  globalView = null;
  renderSidebar();
  render();
}}

function selectVideo(idx) {{
  globalView = null;
  currentVideoIdx = idx;
  renderSidebar();
  render();
}}

function selectGoal(idx) {{
  globalView = null;
  currentGoalIdx = idx;
  renderSidebar();
  render();
}}

function selectGlobal(view) {{
  globalView = view;
  renderSidebar();
  render();
}}

function setMode(m) {{
  currentMode = m;
  document.querySelectorAll('#modeTabs .tab').forEach(b => b.classList.toggle('active', b.dataset.mode === m));
  render();
}}

function render() {{
  const q = document.getElementById('searchBox').value.trim().toLowerCase();
  const box = document.getElementById('content');

  if (globalView === 'crops') {{
    const list = DATA.crops.filter(c => !q || c.name.toLowerCase().includes(q) || (c.text || '').toLowerCase().includes(q));
    box.innerHTML = `<h2 style="margin-top:0">Auto-Cropped Clean UI Buttons & Tabs (${{list.length}})</h2>
      <div class="sprite-grid">${{list.map(c => `
        <div class="sprite-card">
          <div class="sprite-preview"><img src="${{esc(c.path)}}" loading="lazy" data-lb-src="${{esc(c.path)}}" data-lb-cap="${{esc(c.name + (c.text ? ' — ' + c.text : ''))}}"/></div>
          <div class="sprite-name">${{esc(c.name)}}</div>
          <div class="sprite-meta">${{c.text ? esc(c.text) + ' · ' : ''}}${{c.c23 ? '2340:(' + c.c23[0] + ',' + c.c23[1] + ')' : ''}}</div>
        </div>`).join('')}}</div>`;
    return;
  }}

  if (globalView === 'sprites') {{
    const list = DATA.sprites.filter(s => !q || s.name.toLowerCase().includes(q) || s.atlas.toLowerCase().includes(q)).slice(0, 320);
    box.innerHTML = `<h2 style="margin-top:0">Unpacked Official Sprites — ranger-kiwi.com/res (menampilkan ${{list.length}} dari ${{DATA.sprites.length}})</h2>
      <div class="sprite-grid">${{list.map(s => `
        <div class="sprite-card">
          <div class="sprite-preview"><img src="${{esc(s.path)}}" loading="lazy" data-lb-src="${{esc(s.path)}}" data-lb-cap="${{esc(s.atlas + ' / ' + s.name + ' (' + s.w + 'x' + s.h + ')')}}"/></div>
          <div class="sprite-name">${{esc(s.name)}}</div>
          <div class="sprite-meta">${{esc(s.atlas)}} · ${{s.w}}x${{s.h}}</div>
        </div>`).join('')}}</div>`;
    return;
  }}

  const v = browseMode === 'by_goal' ? (DATA.goals || [])[currentGoalIdx] : DATA.videos[currentVideoIdx];
  if (!v) return;

  if (currentMode === 'keyframes') {{
    const states = v.states.filter(s => !q || s.screen_type.toLowerCase().includes(q) || s.ocr_summary.join(' ').toLowerCase().includes(q) || s.visible_buttons.join(' ').toLowerCase().includes(q));
    box.innerHTML = `<h2 style="margin-top:0">${{esc(v.display_title)}} — ${{states.length}} Keyframes Terbaik (Lossless PNG)</h2>
      <div class="kf-grid">${{states.map(s => `
        <div class="step-card" style="margin-bottom:0">
          <div class="step-head">
            <strong>${{esc(s.source_label || ('S' + String(s.state_id).padStart(2,'0')))}} · ${{esc(s.screen_type)}}</strong>
            <span class="badge">${{esc(s.keyframe_time)}} (${{s.duration_sec}}s)</span>
          </div>
          <div class="img-box">
            <img src="${{esc(s.keyframe_file)}}" loading="lazy" data-lb-src="${{esc(s.keyframe_file)}}" data-lb-cap="${{esc('S' + s.state_id + ' ' + s.screen_type + ' @ ' + s.keyframe_time)}}"/>
          </div>
          <div class="ocr-chips">
            ${{s.visible_buttons.map(b => `<span class="chip btn-chip">${{esc(b)}}</span>`).join('')}}
            ${{s.ocr_summary.slice(0,8).map(t => `<span class="chip">${{esc(t)}}</span>`).join('')}}
          </div>
        </div>`).join('')}}</div>`;
    return;
  }}

  const trans = v.transitions.filter(t => !q || t.action_description.toLowerCase().includes(q) || t.from_screen.toLowerCase().includes(q) || t.to_screen.toLowerCase().includes(q) || t.transition_kind.toLowerCase().includes(q));
  if (currentMode === 'compare') {{
    box.innerHTML = `<h2 style="margin-top:0">${{esc(v.display_title)}} — ${{trans.length}} Kartu Storyboard</h2>` +
      trans.map(t => `
        <div class="step-card">
          <div class="step-head">
            <div><strong>${{esc(t.source_label || ('Step ' + String(t.step_id).padStart(2,'0')))}}</strong> · ${{esc(t.action_description)}}</div>
            <span class="badge">${{esc(t.transition_kind)}} · 2340:(${{t.changed_center_2340[0]}},${{t.changed_center_2340[1]}}) | 1920:(${{t.changed_center_1920[0]}},${{t.changed_center_1920[1]}})</span>
          </div>
          <div class="img-box"><img src="${{esc(t.compare_file)}}" loading="lazy" data-lb-src="${{esc(t.compare_file)}}" data-lb-cap="${{esc('Step ' + t.step_id + ': ' + t.action_description)}}"/></div>
        </div>`).join('');
    return;
  }}

  box.innerHTML = `<h2 style="margin-top:0">${{esc(v.display_title)}} — ${{trans.length}} Pasang Foto Sebelum & Sesudah (Lossless PNG)</h2>` +
    trans.map(t => {{
      const cls = t.transition_kind.includes('POPUP') ? 'popup' : (t.transition_kind.includes('TOGGLE') ? 'toggle' : '');
      return `
      <div class="step-card">
        <div class="step-head">
          <div><strong>${{esc(t.source_label || ('Step ' + String(t.step_id).padStart(2,'0')))}}</strong> — ${{esc(t.action_description)}}</div>
          <span class="badge ${{cls}}">${{esc(t.transition_kind)}} · Pusat berubah, bukan titik tap (${{t.changed_center_2340[0]}}, ${{t.changed_center_2340[1]}})</span>
        </div>
        <div class="pair-grid">
          <div class="img-box">
            <div class="cap"><span style="color:#F59E0B">SEBELUM · ${{esc(t.before_time)}}</span><span>${{esc(t.from_screen)}}</span></div>
            <img src="${{esc(t.before_file)}}" loading="lazy" data-lb-src="${{esc(t.before_file)}}" data-lb-cap="${{esc('SEBELUM Step ' + t.step_id + ' (' + t.before_time + ') — ' + t.from_screen)}}"/>
          </div>
          <div class="img-box">
            <div class="cap"><span style="color:#22D47F">SESUDAH · ${{esc(t.after_time)}}</span><span>${{esc(t.to_screen)}}</span></div>
            <img src="${{esc(t.after_file)}}" loading="lazy" data-lb-src="${{esc(t.after_file)}}" data-lb-cap="${{esc('SESUDAH Step ' + t.step_id + ' (' + t.after_time + ') — ' + t.to_screen)}}"/>
          </div>
        </div>
      </div>`;
    }}).join('');
}}

init();
</script>
</body>
</html>
"""
    (root / "INDEX_VIEWER.html").write_text(html_doc, encoding="utf-8")


def build_all(root: Path) -> None:
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    catalog_path = root / "game_resources" / "catalog.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8")) if catalog_path.exists() else {}

    write_master_workflow_md(root, manifest, catalog)
    write_paddleocr_and_kiwi_guide(root, catalog)
    goals_summary = build_by_goal_structure(root, manifest)
    write_interactive_viewer_html(root, manifest, catalog, goals_summary)
    print(
        f"Documentation & Viewer built successfully: "
        f"{manifest['video_count']} videos, "
        f"{manifest['total_distinct_states']} keyframes, "
        f"{manifest['total_before_after_transitions']} before/after pairs, "
        f"{goals_summary['goal_count']} by_goal goals."
    )


if __name__ == "__main__":
    import sys

    build_all(
        Path(sys.argv[1]) if len(sys.argv) > 1
        else Path(__file__).resolve().parent.parent
    )
