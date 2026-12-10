# Audit Cakupan ELERGames — Jujur-jujuran

Audit 2026-12-11 atas `manifest.json`, `by_goal/`, `cropped_templates/`,
dan `game_resources/` (7 video, 1 akun, 1 hari rekaman, 2340x1080).

## Kesimpulan

**Belum mewakili keseluruhan game, dan alur per tugas belum sempurna.**
Dataset ini kuat sebagai bahan awal per fitur, bukan peta lengkap.
Angka besar di README perlu dibaca dengan catatan di bawah.

## Angka yang menggelembung

- 273 states, tetapi hanya **50 tipe layar** dan **156 kombinasi unik
  layar+OCR**. Sisanya duplikat scroll/animasi: Gacha Menu 33 state
  (29 dengan OCR sama), Gacha Menu (Gear) 17, Lobby 34, Event Notice
  Banner 17, Guild Lobby 13, PVP League Intro 9.
- 56 state berdurasi <0,5 detik (transien/animasi), 61 state tanpa
  tombol terdeteksi, 3 state OCR kosong.
- 266 transisi, tetapi **120 (45%) deskripsi aksinya generik**
  ("perubahan panel/elemen") — aksi persisnya tidak teridentifikasi.
  Sekarang ditandai `action_identified: false` + `derived_action`
  di `goal_workflow.json`.
- `changed_center_*` adalah pusat area piksel yang berubah,
  **bukan titik tap** terverifikasi. Label di dokumen/viewer sudah
  diperbaiki.

## Bolong per goal

| Goal | Status | Bolong utama |
|---|---|---|
| 00 Common/Lobby/Popups | sebagian | Tidak ada login guest, terms, nickname, tap-to-start (awal reroll justru tidak ada); loading hanya 1 state; tidak ada network error/insufficient; kalender 7D belum terverifikasi (attendance 2 state) |
| 01 Giftbox & Missions | sebagian | Hanya Video 01; mission = Comeback/Event, belum ada Daily/Weekly Mission claim bersih; Accept All 1 state konfirmasi |
| 02 Main Stage | sebagian | Hanya Stage 1; belum ada kalah/fail, feather tidak cukup |
| 03 Special Stage | **belum lengkap** | Hanya tutorial + map (7 state); entry/team/battle/clear tidak ada |
| 04 Advent Stage | sebagian | Satu advent; belum ada kalah/fail/entry terkunci |
| 05 Guild Raid | sebagian | Belum ada cari/gabung guild, guild mission, shop |
| 06 PVP Arena | **belum lengkap** | Hanya intro + ranker; battle/result PVP murni tidak ada (battle Video 04 = Friend Battle) |
| 07 Friend Battle | sebagian | Satu putaran menang; belum ada kalah/refresh/help-all |
| 08 Gacha | sebagian | Menu terduplikasi scroll; summon animation 1 state; belum ada multi-pull, ruby/tiket tidak cukup |

Status dan bolong ini sekarang ikut di `FLOW.md`, `goal_workflow.json`,
`goals_manifest.json`, dan `ALUR_PER_TUJUAN_BY_GOAL.md`
(`coverage_status` + `known_gaps`).

## Template

- Cropped template hanya **34**, dan **11 di antaranya confidence
  OCR <0,80** (`btn_x2` 0,556, `btn_go` 0,607, `btn_ok` 0,647, dst.).
  Sekarang ditandai `quality: perlu-ukur-ulang` di
  `templates_manifest.json`. Semua template juga belum diukur skor
  match-nya di screenshot HP nyata di luar video sumber.
- Tidak ada cropped template untuk: close X popup, checkbox keadaan
  tercentang, ikon 7D, pause/missile battle, tombol raid start,
  entry special stage, dan sebagian besar layar di atas.
- Sprite 977 file dari 41 atlas memang lengkap sebagai katalog,
  tetapi belum dipetakan satu-satu ke elemen UI/aksi dan belum
  diukur skornya; nilai alpha-mask-nya baru terasa bila matcher
  FinalsLR mendukung mask.

## Clone GitHub tidak utuh secara visual

Keyframe dan before/after PNG layar penuh di-ignore git:
di clone, **0/273 keyframe dan 0/266 before/after PNG ada**; yang ada
hanya 266 kartu `*_compare.jpg`, template, dan sprite. `FLOW.md`
sekarang tidak lagi menautkan PNG yang tidak ada, dan viewer
menampilkan catatan pengganti alih-alih gambar rusak. Di disk lokal
James PNG-nya ada dan build ulang menyalinnya ke `by_goal/`.

## Klasifikasi

Tipe layar hasil heuristik + OCR, bukan label manual. Contoh
mencurigakan: Video 03 state 46–48 berlabel "Level Up / Chest
Reward" tetapi OCR-nya "RAID COMPLETE". Perlu peninjauan manual
sebelum dipakai sebagai kebenaran mutlak untuk training/state machine.

## Rekaman yang dibutuhkan untuk menutup bolong

Prioritas untuk FinalsLR (NEW/REROLL dulu):

1. Awal reroll penuh: tap-to-start → guest login → terms → nickname
   → tutorial awal → lobby, termasuk loading dan network error.
2. Kalender 7D: buka, klaim tiket, keadaan sudah terklaim, terkunci.
3. Daily/Weekly Mission claim bersih + Gift Box Accept All sampai
   rewards diterima.
4. Gacha multi-pull + ruby/tiket tidak cukup.
5. Special Stage penuh: entry → team/support → battle → clear/fail.
6. PVP battle sungguhan sampai result menang dan kalah.
7. Main/Advent battle kalah, feather/ruby tidak cukup.
8. Guild: cari/gabung, guild mission, shop.

Sampai rekaman itu ada, klaim yang jujur: ELERGames = fondasi
per-fitur yang terstruktur dan terverifikasi pipeline-nya
(25/25 unit test), **bukan** cakupan lengkap LINE Rangers.
