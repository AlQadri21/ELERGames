# Special Stage (`03_special_stage`)

Special Stage Tutorial/Map -> Entry -> Team/Support -> Battle -> Clear.

- **Status cakupan: belum lengkap** — Hanya tutorial + map (7 state); belum ada entry, team/support, battle, maupun clear. Deskripsi alur penuh belum terbukti data.
- **States:** `7` (primary: `7`, unik layar+OCR: `6`, duplikat: `1`)
- **Transisi Sebelum -> Sesudah:** `8`
- **Cropped templates:** `3` di `templates/cropped/`
- **Sprite RGBA resmi:** `86` di `templates/sprites/`
- **Sumber video:** `01_screen-20261210-070210`, `02_screen-20261210-070442`

> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil `git clone` file itu bisa tidak ada (`asset_available: false` di `goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, dan sprite tetap tersedia. Di disk lokal, jalankan ulang `python tools/build_by_goal.py` untuk menyalin PNG-nya.

---

## States

| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |
|---|---|---|---|---|---|
| V01 S32 | `01:36.90` | **Special Stage: Tutorial** | `03_special_stage` | [`v01_state_32_01m36s90_special_stage_tutorial.png`](keyframes/v01_state_32_01m36s90_special_stage_tutorial.png) | - |
| V01 S33 | `01:37.98` | **Special Stage: Tutorial** | `03_special_stage` | [`v01_state_33_01m37s98_special_stage_tutorial.png`](keyframes/v01_state_33_01m37s98_special_stage_tutorial.png) | There are so many powerful evolution materials · that help Rangers evolve on these planets! |
| V01 S34 | `01:42.30` | **Special Stage: Tutorial** | `03_special_stage` | [`v01_state_34_01m42s30_special_stage_tutorial.png`](keyframes/v01_state_34_01m42s30_special_stage_tutorial.png) | Use them to unleashyour · Rangers'true powers! |
| V01 S35 | `01:48.33` | **Special Stage: Tutorial** (duplikat) | `03_special_stage` | [`v01_state_35_01m48s33_special_stage_tutorial.png`](keyframes/v01_state_35_01m48s33_special_stage_tutorial.png) | Use them to unleashyour · Rangers'true powers! |
| V01 S36 | `01:50.49` | **Special Stage: Tutorial** | `03_special_stage` | [`v01_state_36_01m50s49_special_stage_tutorial.png`](keyframes/v01_state_36_01m50s49_special_stage_tutorial.png) | START |
| V01 S37 | `01:54.01` | **Special Stage Map** | `03_special_stage` | [`v01_state_37_01m54s01_special_stage_map.png`](keyframes/v01_state_37_01m54s01_special_stage_map.png) | SPECIAL STAGE · .322 · /85 · max · 80 · R |
| V02 S25 | `01:59.35` | **Special Stage Map** | `03_special_stage` | [`v02_state_25_01m59s35_special_stage_map.png`](keyframes/v02_state_25_01m59s35_special_stage_map.png) | SPECIAL STAGE · 1.321/85 · max · 130 · R · 50,503,236 |

---

## Transisi Sebelum -> Sesudah

> `changed_center_*` adalah pusat area piksel yang berubah, **bukan titik tap** yang terverifikasi.

1. **V01 Step 31** `[01:35.10 -> 01:36.90]` (POPUP_CLOSE) — Tutup/dismiss popup [Popup: Attendance Event] -> lanjut ke [Special Stage: Tutorial]  
   - [`Sebelum`](before_after/v01_step_31_01m35s10_before.png) · [`Sesudah`](before_after/v01_step_31_01m36s90_after.png) · [`Kartu Perbandingan`](before_after/v01_step_31_compare.jpg)
2. **V01 Step 32** `[01:36.81 -> 01:37.44]` (POPUP_OR_PANEL_UPDATE) — Special Stage: Tutorial -> Special Stage: Tutorial (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_32_01m36s81_before.png) · [`Sesudah`](before_after/v01_step_32_01m37s44_after.png) · [`Kartu Perbandingan`](before_after/v01_step_32_compare.jpg)
3. **V01 Step 33** `[01:39.15 -> 01:41.94]` (SCENE_CHANGE) — Special Stage: Tutorial -> Special Stage: Tutorial (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_33_01m39s15_before.png) · [`Sesudah`](before_after/v01_step_33_01m41s94_after.png) · [`Kartu Perbandingan`](before_after/v01_step_33_compare.jpg)
4. **V01 Step 34** `[01:43.65 -> 01:46.17]` (SCENE_CHANGE) — Special Stage: Tutorial -> Special Stage: Tutorial (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_34_01m43s65_before.png) · [`Sesudah`](before_after/v01_step_34_01m46s17_after.png) · [`Kartu Perbandingan`](before_after/v01_step_34_compare.jpg)
5. **V01 Step 35** `[01:48.96 -> 01:50.04]` (UI_MOVEMENT) — Special Stage: Tutorial -> Special Stage: Tutorial (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v01_step_35_01m48s96_before.png) · [`Sesudah`](before_after/v01_step_35_01m50s04_after.png) · [`Kartu Perbandingan`](before_after/v01_step_35_compare.jpg)
6. **V01 Step 36** `[01:51.12 -> 01:52.66]` (SCENE_CHANGE) — Navigasi / aksi dari [Special Stage: Tutorial] -> [Special Stage Map]  
   - [`Sebelum`](before_after/v01_step_36_01m51s12_before.png) · [`Sesudah`](before_after/v01_step_36_01m52s66_after.png) · [`Kartu Perbandingan`](before_after/v01_step_36_compare.jpg)
7. **V01 Step 37** `[01:54.64 -> 01:55.27]` (UI_MOVEMENT) — Navigasi / aksi dari [Special Stage Map] -> [Overlay: Quick Menu Dropdown]  
   - [`Sebelum`](before_after/v01_step_37_01m54s64_before.png) · [`Sesudah`](before_after/v01_step_37_01m55s27_after.png) · [`Kartu Perbandingan`](before_after/v01_step_37_compare.jpg)
8. **V02 Step 24** `[01:56.74 -> 01:58.20]` (POPUP_OPEN) — Popup terbuka: [Overlay: Quick Menu Dropdown] -> [Special Stage Map]  
   - [`Sebelum`](before_after/v02_step_24_01m56s74_before.png) · [`Sesudah`](before_after/v02_step_24_01m58s20_after.png) · [`Kartu Perbandingan`](before_after/v02_step_24_compare.jpg)

---

## Templates

- [`btn_start.png`](templates/cropped/btn_start.png) — `START` (conf 0.825, belum-diukur-di-screenshot-nyata)
- [`btn_next.png`](templates/cropped/btn_next.png) — `NEXT` (conf 0.797, perlu-ukur-ulang)
- [`btn_free.png`](templates/cropped/btn_free.png) — `FREE` (conf 0.795, perlu-ukur-ulang)
- Sprite atlas `hd/special/special_stage_entry_ui`: 5 file di [`templates/sprites/hd__special__special_stage_entry_ui/`](templates/sprites/hd__special__special_stage_entry_ui/)
- Sprite atlas `hd/special/ml_special_stage_entry_en.16`: 1 file di [`templates/sprites/hd__special__ml_special_stage_entry_en_16/`](templates/sprites/hd__special__ml_special_stage_entry_en_16/)
- Sprite atlas `hd/special_area/special_stage_area_ui`: 23 file di [`templates/sprites/hd__special_area__special_stage_area_ui/`](templates/sprites/hd__special_area__special_stage_area_ui/)
- Sprite atlas `hd/battle/battle_clear`: 16 file di [`templates/sprites/hd__battle__battle_clear/`](templates/sprites/hd__battle__battle_clear/)
- Sprite atlas `hd/battle/battle_clearbonus`: 10 file di [`templates/sprites/hd__battle__battle_clearbonus/`](templates/sprites/hd__battle__battle_clearbonus/)
- Sprite atlas `hd/battle/battle_fail`: 11 file di [`templates/sprites/hd__battle__battle_fail/`](templates/sprites/hd__battle__battle_fail/)
- Sprite atlas `hd/battle/battle_result_ml`: 20 file di [`templates/sprites/hd__battle__battle_result_ml/`](templates/sprites/hd__battle__battle_result_ml/)
