# Friend Battle (`07_friend_battle`)

Friend Battle Opponent List -> Team & Item Setup -> Guardian Setup -> No Trophy Confirm -> Battle -> Result (WIN).

- **Status cakupan: sebagian** — Satu putaran menang dari Video 04; belum ada kalah, refresh lawan, atau help-all.
- **States:** `10` (primary: `10`, unik layar+OCR: `7`, duplikat: `3`)
- **Transisi Sebelum -> Sesudah:** `11`
- **Cropped templates:** `3` di `templates/cropped/`
- **Sprite RGBA resmi:** `34` di `templates/sprites/`
- **Sumber video:** `04_screen-20261210-071247`

> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil `git clone` file itu bisa tidak ada (`asset_available: false` di `goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, dan sprite tetap tersedia. Di disk lokal, jalankan ulang `python tools/build_by_goal.py` untuk menyalin PNG-nya.

---

## States

| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |
|---|---|---|---|---|---|
| V04 S17 | `01:05.09` | **Friend Battle: Opponent List** | `07_friend_battle` | [`v04_state_17_01m05s09_friend_battle_opponent_list.png`](keyframes/v04_state_17_01m05s09_friend_battle_opponent_list.png) | FRIEND BATTLE · 10/10 · max · 140 · 50,503,236 · 644.160 |
| V04 S18 | `01:10.19` | **Friend Battle: Opponent List** (duplikat) | `07_friend_battle` | [`v04_state_18_01m10s19_friend_battle_opponent_list.png`](keyframes/v04_state_18_01m10s19_friend_battle_opponent_list.png) | FRIEND BATTLE · 10/10 · max · 140 · 50,503,236 · 644,160 |
| V04 S19 | `01:12.58` | **Friend Battle: Team & Item Setup** | `07_friend_battle` | [`v04_state_19_01m12s58_friend_battle_team_item_setup.png`](keyframes/v04_state_19_01m12s58_friend_battle_team_item_setup.png) | FRIENDBATTLE · 10/10 · max · 140 · R · 50,503,236 |
| V04 S20 | `01:16.54` | **Friend Battle: Team & Item Setup** (duplikat) | `07_friend_battle` | [`v04_state_20_01m16s54_friend_battle_team_item_setup.png`](keyframes/v04_state_20_01m16s54_friend_battle_team_item_setup.png) | FRIENDBATTLE · 10/10 · max · 140 · 50,503,236 · 644,160 |
| V04 S21 | `01:20.81` | **Friend Battle: Guardian Setup** | `07_friend_battle` | [`v04_state_21_01m20s81_friend_battle_guardian_setup.png`](keyframes/v04_state_21_01m20s81_friend_battle_guardian_setup.png) | FRIENDBATTLE · 10/10 · max · 140 · 50,503,236 · 644.160 |
| V04 S22 | `01:26.64` | **PVP: No Trophy Confirm** | `07_friend_battle` | [`v04_state_22_01m26s64_pvp_no_trophy_confirm.png`](keyframes/v04_state_22_01m26s64_pvp_no_trophy_confirm.png) | FRIENDBATTLE · 10/10 · max · 140 · 50,503,236 · 644.160 |
| V04 S23 | `01:31.33` | **Friend Battle: Guardian Setup** | `07_friend_battle` | [`v04_state_23_01m31s33_friend_battle_guardian_setup.png`](keyframes/v04_state_23_01m31s33_friend_battle_guardian_setup.png) | FRIEND BATTLE · 9/10 60:00 · 140 · R · 50,503,236 · 644.160 |
| V04 S24 | `01:34.66` | **Battle Gameplay HUD** | `07_friend_battle` | [`v04_state_24_01m34s66_battle_gameplay_hud.png`](keyframes/v04_state_24_01m34s66_battle_gameplay_hud.png) | 609aa5d2 · 28 · VS · LV.40JAMES · 1388/2800 · AUTO |
| V04 S25 | `01:38.51` | **Battle Gameplay HUD** (duplikat) | `07_friend_battle` | [`v04_state_25_01m38s51_battle_gameplay_hud.png`](keyframes/v04_state_25_01m38s51_battle_gameplay_hud.png) | 609aa5d2 · 28 · VS · LVv.40JAMES · 185/2950 · AUTO |
| V04 S26 | `01:53.82` | **PVP / Friend Battle Result (WIN)** | `07_friend_battle` | [`v04_state_26_01m53s82_pvp_friend_battle_result_win.png`](keyframes/v04_state_26_01m53s82_pvp_friend_battle_result_win.png) | Win · WIZ · Win · Lv.28 · LVv.40 · 609aa5d... |

---

## Transisi Sebelum -> Sesudah

> `changed_center_*` adalah pusat area piksel yang berubah, **bukan titik tap** yang terverifikasi.

1. **V04 Step 16** `[01:02.69 -> 01:04.15]` (POPUP_CLOSE) — Tutup/dismiss popup [PVP Arena: Ranker Info] -> lanjut ke [Friend Battle: Opponent List]  
   - [`Sebelum`](before_after/v04_step_16_01m02s69_before.png) · [`Sesudah`](before_after/v04_step_16_01m04s15_after.png) · [`Kartu Perbandingan`](before_after/v04_step_16_compare.jpg)
2. **V04 Step 17** `[01:05.81 -> 01:06.75]` (BUTTON_OR_TOGGLE) — Friend Battle: Opponent List -> Friend Battle: Opponent List (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_17_01m05s81_before.png) · [`Sesudah`](before_after/v04_step_17_01m06s75_after.png) · [`Kartu Perbandingan`](before_after/v04_step_17_compare.jpg)
3. **V04 Step 18** `[01:10.40 -> 01:11.54]` (SCENE_CHANGE) — Navigasi / aksi dari [Friend Battle: Opponent List] -> [Friend Battle: Team & Item Setup]  
   - [`Sebelum`](before_after/v04_step_18_01m10s40_before.png) · [`Sesudah`](before_after/v04_step_18_01m11s54_after.png) · [`Kartu Perbandingan`](before_after/v04_step_18_compare.jpg)
4. **V04 Step 19** `[01:15.19 -> 01:16.54]` (BUTTON_OR_TOGGLE) — Friend Battle: Team & Item Setup -> Friend Battle: Team & Item Setup (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_19_01m15s19_before.png) · [`Sesudah`](before_after/v04_step_19_01m16s54_after.png) · [`Kartu Perbandingan`](before_after/v04_step_19_compare.jpg)
5. **V04 Step 20** `[01:17.69 -> 01:18.31]` (SCENE_CHANGE) — Navigasi / aksi dari [Friend Battle: Team & Item Setup] -> [Friend Battle: Guardian Setup]  
   - [`Sebelum`](before_after/v04_step_20_01m17s69_before.png) · [`Sesudah`](before_after/v04_step_20_01m18s31_after.png) · [`Kartu Perbandingan`](before_after/v04_step_20_compare.jpg)
6. **V04 Step 21** `[01:22.48 -> 01:25.39]` (POPUP_OPEN) — Popup terbuka: [Friend Battle: Guardian Setup] -> [PVP: No Trophy Confirm]  
   - [`Sebelum`](before_after/v04_step_21_01m22s48_before.png) · [`Sesudah`](before_after/v04_step_21_01m25s39_after.png) · [`Kartu Perbandingan`](before_after/v04_step_21_compare.jpg)
7. **V04 Step 22** `[01:28.73 -> 01:31.33]` (POPUP_CLOSE) — Tutup/dismiss popup [PVP: No Trophy Confirm] -> lanjut ke [Friend Battle: Guardian Setup]  
   - [`Sebelum`](before_after/v04_step_22_01m28s73_before.png) · [`Sesudah`](before_after/v04_step_22_01m31s33_after.png) · [`Kartu Perbandingan`](before_after/v04_step_22_compare.jpg)
8. **V04 Step 23** `[01:31.85 -> 01:34.66]` (SCENE_CHANGE) — Navigasi / aksi dari [Friend Battle: Guardian Setup] -> [Battle Gameplay HUD]  
   - [`Sebelum`](before_after/v04_step_23_01m31s85_before.png) · [`Sesudah`](before_after/v04_step_23_01m34s66_after.png) · [`Kartu Perbandingan`](before_after/v04_step_23_compare.jpg)
9. **V04 Step 24** `[01:34.66 -> 01:38.51]` (UI_MOVEMENT) — Battle Gameplay HUD -> Battle Gameplay HUD (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v04_step_24_01m34s66_before.png) · [`Sesudah`](before_after/v04_step_24_01m38s51_after.png) · [`Kartu Perbandingan`](before_after/v04_step_24_compare.jpg)
10. **V04 Step 25** `[01:38.20 -> 01:51.32]` (POPUP_OPEN) — Popup terbuka: [Battle Gameplay HUD] -> [PVP / Friend Battle Result (WIN)]  
   - [`Sebelum`](before_after/v04_step_25_01m38s20_before.png) · [`Sesudah`](before_after/v04_step_25_01m51s32_after.png) · [`Kartu Perbandingan`](before_after/v04_step_25_compare.jpg)
11. **V04 Step 26** `[01:56.74 -> 01:58.09]` (POPUP_OPEN) — Popup terbuka: [PVP / Friend Battle Result (WIN)] -> [PVP Arena: Ranker Info]  
   - [`Sebelum`](before_after/v04_step_26_01m56s74_before.png) · [`Sesudah`](before_after/v04_step_26_01m58s09_after.png) · [`Kartu Perbandingan`](before_after/v04_step_26_compare.jpg)

---

## Templates

- [`btn_friend_battle.png`](templates/cropped/btn_friend_battle.png) — `FRIENDBATTLE` (conf 0.875, belum-diukur-di-screenshot-nyata)
- [`btn_battle.png`](templates/cropped/btn_battle.png) — `BATTLE` (conf 0.853, belum-diukur-di-screenshot-nyata)
- [`tab_friends.png`](templates/cropped/tab_friends.png) — `FRIENDS` (conf 0.871, belum-diukur-di-screenshot-nyata)
- Sprite atlas `hd/friend/friend_ui`: 21 file di [`templates/sprites/hd__friend__friend_ui/`](templates/sprites/hd__friend__friend_ui/)
- Sprite atlas `hd/friend/ml_friend_locale_en`: 1 file di [`templates/sprites/hd__friend__ml_friend_locale_en/`](templates/sprites/hd__friend__ml_friend_locale_en/)
- Sprite atlas `pvp_popup/pvp_popup`: 9 file di [`templates/sprites/pvp_popup__pvp_popup/`](templates/sprites/pvp_popup__pvp_popup/)
- Sprite atlas `pvp_popup/ml_pvp_popup_en`: 3 file di [`templates/sprites/pvp_popup__ml_pvp_popup_en/`](templates/sprites/pvp_popup__ml_pvp_popup_en/)
