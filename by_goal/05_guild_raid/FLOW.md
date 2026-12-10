# Guild & Guild Raid (`05_guild_raid`)

Guild Lobby -> Guardian Intro -> Reward & Team Select -> Raid Battle -> Time Over / RAID COMPLETE / Level Up chest.

- **Status cakupan: sebagian** — Hanya raid dari Video 03; belum ada cari/gabung guild, guild mission, atau shop guild.
- **States:** `37` (primary: `37`, unik layar+OCR: `22`, duplikat: `15`)
- **Transisi Sebelum -> Sesudah:** `39`
- **Cropped templates:** `4` di `templates/cropped/`
- **Sprite RGBA resmi:** `96` di `templates/sprites/`
- **Sumber video:** `03_screen-20261210-070939`

> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil `git clone` file itu bisa tidak ada (`asset_available: false` di `goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, dan sprite tetap tersedia. Di disk lokal, jalankan ulang `python tools/build_by_goal.py` untuk menyalin PNG-nya.

---

## States

| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |
|---|---|---|---|---|---|
| V03 S13 | `00:38.17` | **Guild: Story Intro** | `05_guild_raid` | [`v03_state_13_00m38s17_guild_story_intro.png`](keyframes/v03_state_13_00m38s17_guild_story_intro.png) | Rangers! lt is time for us to fight together. · Let's join the best guild and fight together! · CREEN · TOUCP |
| V03 S14 | `00:40.07` | **Guild: Story Intro** | `05_guild_raid` | [`v03_state_14_00m40s07_guild_story_intro.png`](keyframes/v03_state_14_00m40s07_guild_story_intro.png) | Rangers! lt is time for us to fight together. · Let's join the best guild and fight together! · SCREEN · TOUCR |
| V03 S15 | `00:41.66` | **Guild: Story Intro** | `05_guild_raid` | [`v03_state_15_00m41s66_guild_story_intro.png`](keyframes/v03_state_15_00m41s66_guild_story_intro.png) | Rangers! lt is time for us to fight together. · Let's join the best guild and fight together! |
| V03 S17 | `00:46.84` | **Guild Raid / Guild Lobby** | `05_guild_raid` | [`v03_state_17_00m46s84_guild_raid_guild_lobby.png`](keyframes/v03_state_17_00m46s84_guild_raid_guild_lobby.png) | GUILD · 130 · 559 · 641,160 · 82 · EVENT |
| V03 S18 | `00:49.06` | **Guild Raid / Guild Lobby** (duplikat) | `05_guild_raid` | [`v03_state_18_00m49s06_guild_raid_guild_lobby.png`](keyframes/v03_state_18_00m49s06_guild_raid_guild_lobby.png) | GUILD · 130 · 559 · 641,160 · 82 · EVENT |
| V03 S19 | `00:52.23` | **Guild Raid / Guild Lobby** (duplikat) | `05_guild_raid` | [`v03_state_19_00m52s23_guild_raid_guild_lobby.png`](keyframes/v03_state_19_00m52s23_guild_raid_guild_lobby.png) | GUILD · 130 · 559 · 641,160 · 82 · EVENT |
| V03 S20 | `00:57.62` | **Guild Raid / Guild Lobby** | `05_guild_raid` | [`v03_state_20_00m57s62_guild_raid_guild_lobby.png`](keyframes/v03_state_20_00m57s62_guild_raid_guild_lobby.png) | GUILd · 130 · 559 · 641,160 · 82 · EVENT |
| V03 S21 | `01:00.37` | **Guild Raid / Guild Lobby** (duplikat) | `05_guild_raid` | [`v03_state_21_01m00s37_guild_raid_guild_lobby.png`](keyframes/v03_state_21_01m00s37_guild_raid_guild_lobby.png) | GUILD · 130 · 559 · 641,160 · 82 · EVENT |
| V03 S22 | `01:03.23` | **Guild Raid / Guild Lobby** (duplikat) | `05_guild_raid` | [`v03_state_22_01m03s23_guild_raid_guild_lobby.png`](keyframes/v03_state_22_01m03s23_guild_raid_guild_lobby.png) | GUILd · 130 · 559 · 641,160 · 82 · EVENT |
| V03 S23 | `01:08.62` | **Guild Raid / Guild Lobby** | `05_guild_raid` | [`v03_state_23_01m08s62_guild_raid_guild_lobby.png`](keyframes/v03_state_23_01m08s62_guild_raid_guild_lobby.png) | GUIlD · 130 · 559 · 641,160 · 82 · EVENT |
| V03 S24 | `01:11.79` | **Guild Raid / Guild Lobby** | `05_guild_raid` | [`v03_state_24_01m11s79_guild_raid_guild_lobby.png`](keyframes/v03_state_24_01m11s79_guild_raid_guild_lobby.png) | GUilD · 130 · 559 · 641,160 · 82 · EVENT |
| V03 S25 | `01:15.18` | **Guild Raid / Guild Lobby** | `05_guild_raid` | [`v03_state_25_01m15s18_guild_raid_guild_lobby.png`](keyframes/v03_state_25_01m15s18_guild_raid_guild_lobby.png) | GUILDRAID · 130 · 50,503,236 · 641,160 · Rumor has it that Guardians with · incredible power are hiding out he |
| V03 S26 | `01:22.68` | **Guild Raid / Guild Lobby** (duplikat) | `05_guild_raid` | [`v03_state_26_01m22s68_guild_raid_guild_lobby.png`](keyframes/v03_state_26_01m22s68_guild_raid_guild_lobby.png) | GUILDRAID · 130 · 50,503,236 · 641,160 · Guardians are very powerful. · 53:30 |
| V03 S27 | `01:29.24` | **Guild Raid / Guild Lobby** (duplikat) | `05_guild_raid` | [`v03_state_27_01m29s24_guild_raid_guild_lobby.png`](keyframes/v03_state_27_01m29s24_guild_raid_guild_lobby.png) | GUILDRAID · 130 · 50,503,236 · 641,160 · EVENT · Attack Guardians with your guild |
| V03 S28 | `01:30.29` | **Guild Raid / Guild Lobby** | `05_guild_raid` | [`v03_state_28_01m30s29_guild_raid_guild_lobby.png`](keyframes/v03_state_28_01m30s29_guild_raid_guild_lobby.png) | GUILDRAID · 130 · R · 50,503,236 · 641,160 · EVENT |
| V03 S29 | `01:38.33` | **Guild Raid: Guardian Intro** | `05_guild_raid` | [`v03_state_29_01m38s33_guild_raid_guardian_intro.png`](keyframes/v03_state_29_01m38s33_guild_raid_guardian_intro.png) | GUILD RAID · Guild members who · eatGuardianscangetextrarewards · *GuardianIntroduction: · Tutangki* · Tutangk |
| V03 S30 | `01:43.51` | **Popup: Guild Raid Reward Info** | `05_guild_raid` | [`v03_state_30_01m43s51_popup_guild_raid_reward_info.png`](keyframes/v03_state_30_01m43s51_popup_guild_raid_reward_info.png) | GUILD P · RAIDREWARD · GuildReward · (sent to the winningguild) · GUILD · 15 |
| V03 S31 | `01:49.33` | **Guild Raid: Reward & Team Select** | `05_guild_raid` | [`v03_state_31_01m49s33_guild_raid_reward_team_select.png`](keyframes/v03_state_31_01m49s33_guild_raid_reward_team_select.png) | GUILD RAID · Guild members who defeat Guardians can getextra rewards. · AttackContribution: · ：05/50 · Lv.22 · |
| V03 S32 | `01:54.08` | **Guild Raid: Reward & Team Select** (duplikat) | `05_guild_raid` | [`v03_state_32_01m54s08_guild_raid_reward_team_select.png`](keyframes/v03_state_32_01m54s08_guild_raid_reward_team_select.png) | GUILD RAID · Guild members who defeat Guardians can getextra rewards. · AttackContribution: · ：05/50 · Lv.22 · |
| V03 S33 | `01:58.84` | **Guild Raid: Reward & Team Select** (duplikat) | `05_guild_raid` | [`v03_state_33_01m58s84_guild_raid_reward_team_select.png`](keyframes/v03_state_33_01m58s84_guild_raid_reward_team_select.png) | GUILD RAID · Guild members who defeat Guardians can getextra rewards. · AttackContribution: · ：05/50 · Lv.22 · |
| V03 S34 | `02:00.43` | **Guild Raid: Reward & Team Select** (duplikat) | `05_guild_raid` | [`v03_state_34_02m00s43_guild_raid_reward_team_select.png`](keyframes/v03_state_34_02m00s43_guild_raid_reward_team_select.png) | GUILD RAID · Guild members who defeat Guardians can getextra rewards. · AttackContribution: · :05/50 · Lv.22 · |
| V03 S35 | `02:01.49` | **Guild Raid: Reward & Team Select** | `05_guild_raid` | [`v03_state_35_02m01s49_guild_raid_reward_team_select.png`](keyframes/v03_state_35_02m01s49_guild_raid_reward_team_select.png) | GUILD RAID · Guild members who defeat Guardians can getextra rewards. · :05 /50 · AttackContribution: · Lv.22  |
| V03 S36 | `02:39.13` | **Battle Gameplay HUD** | `05_guild_raid` | [`v03_state_36_02m39s13_battle_gameplay_hud.png`](keyframes/v03_state_36_02m39s13_battle_gameplay_hud.png) | 1558/2500 · 37% · AUTO · ★★ · ★★ · TIMELEFT |
| V03 S37 | `02:43.04` | **Guild Raid: Time Over** | `05_guild_raid` | [`v03_state_37_02m43s04_guild_raid_time_over.png`](keyframes/v03_state_37_02m43s04_guild_raid_time_over.png) | 1155872500 · 37% · AUTO · x2 · TIMEOVER · ★★★ |
| V03 S38 | `02:46.63` | **Guild Raid: Battle Result (RAID COMPLETE)** | `05_guild_raid` | [`v03_state_38_02m46s63_guild_raid_battle_result_raid_comple.png`](keyframes/v03_state_38_02m46s63_guild_raid_battle_result_raid_comple.png) | RAID · COMPLETE · DAMAGE · Tutangki · -638857992 · (62.6%) |
| V03 S39 | `02:50.65` | **Guild Raid: Battle Result (RAID COMPLETE)** (duplikat) | `05_guild_raid` | [`v03_state_39_02m50s65_guild_raid_battle_result_raid_comple.png`](keyframes/v03_state_39_02m50s65_guild_raid_battle_result_raid_comple.png) | RAID · COMPLETE · DAMAGE · Tutangki · -638857992 · (62.6%) |
| V03 S40 | `02:53.29` | **Guild Raid: Reward & Team Select** (duplikat) | `05_guild_raid` | [`v03_state_40_02m53s29_guild_raid_reward_team_select.png`](keyframes/v03_state_40_02m53s29_guild_raid_reward_team_select.png) | GUILD RAID · Guild members who defeat Guardians can getextra rewards. · AttackContribution: · :06/50 · Lv.22 · |
| V03 S41 | `02:56.36` | **Guild Raid: Reward & Team Select** (duplikat) | `05_guild_raid` | [`v03_state_41_02m56s36_guild_raid_reward_team_select.png`](keyframes/v03_state_41_02m56s36_guild_raid_reward_team_select.png) | GUILD RAID · Guild members who defeat Guardians can getextra rewards. · AttackContribution: · :06/50 · Lv.22 · |
| V03 S42 | `03:04.92` | **Guild Raid: Guardian Intro** | `05_guild_raid` | [`v03_state_42_03m04s92_guild_raid_guardian_intro.png`](keyframes/v03_state_42_03m04s92_guild_raid_guardian_intro.png) | GUILDRAID · Guildmemberswho · eatGuardianscangetextrarewards · *GuardianIntroduction: · Poppins* · Poppins |
| V03 S43 | `03:13.17` | **Popup: Guild Raid Reward Info** | `05_guild_raid` | [`v03_state_43_03m13s17_popup_guild_raid_reward_info.png`](keyframes/v03_state_43_03m13s17_popup_guild_raid_reward_info.png) | GUILD P · RAID REWARD · GuildReward · (sent to the winningguild) · GUILD · GUILDGUARDIAN'S |
| V03 S44 | `03:19.09` | **Guild Raid: Reward & Team Select** | `05_guild_raid` | [`v03_state_44_03m19s09_guild_raid_reward_team_select.png`](keyframes/v03_state_44_03m19s09_guild_raid_reward_team_select.png) | GUILD RAID · Guild members who defeat Guardians can getextra rewards. · :08 / 50 · AttackContribution: · Lv.19 |
| V03 S45 | `03:42.67` | **Guild Raid: Level Up / Chest Reward** | `05_guild_raid` | [`v03_state_45_03m42s67_guild_raid_level_up_chest_reward.png`](keyframes/v03_state_45_03m42s67_guild_raid_level_up_chest_reward.png) | LEVEL.UP! · Poppins · 3520000 · (100.0%) · 1500 · Lv.20 |
| V03 S46 | `03:50.50` | **Guild Raid: Level Up / Chest Reward** | `05_guild_raid` | [`v03_state_46_03m50s50_guild_raid_level_up_chest_reward.png`](keyframes/v03_state_46_03m50s50_guild_raid_level_up_chest_reward.png) | RAID · COMPLETE · Poppins · 520000 · 0.0%） · rewards |
| V03 S47 | `03:51.98` | **Guild Raid: Level Up / Chest Reward** | `05_guild_raid` | [`v03_state_47_03m51s98_guild_raid_level_up_chest_reward.png`](keyframes/v03_state_47_03m51s98_guild_raid_level_up_chest_reward.png) | RAID · COMPLETE · Poppin · 6520000 · 2.0%) · rewards |
| V03 S48 | `03:53.56` | **Guild Raid: Level Up / Chest Reward** (duplikat) | `05_guild_raid` | [`v03_state_48_03m53s56_guild_raid_level_up_chest_reward.png`](keyframes/v03_state_48_03m53s56_guild_raid_level_up_chest_reward.png) | RAID · COMPLETE · Poppins · 520000 · 0.0%） · rewards |
| V03 S49 | `04:02.87` | **Guild Raid: Battle Result (RAID COMPLETE)** (duplikat) | `05_guild_raid` | [`v03_state_49_04m02s87_guild_raid_battle_result_raid_comple.png`](keyframes/v03_state_49_04m02s87_guild_raid_battle_result_raid_comple.png) | RAID · COMPLETE · DAMAGE · Poppins · -923520000 · (100.0%) |
| V03 S50 | `04:20.42` | **Guild Raid / Guild Lobby** (duplikat) | `05_guild_raid` | [`v03_state_50_04m20s42_guild_raid_guild_lobby.png`](keyframes/v03_state_50_04m20s42_guild_raid_guild_lobby.png) | GUIlD · 130 · 559 · 644,160 · 82 · EVENT |

---

## Transisi Sebelum -> Sesudah

> `changed_center_*` adalah pusat area piksel yang berubah, **bukan titik tap** yang terverifikasi.

1. **V03 Step 12** `[00:34.05 -> 00:36.16]` (SCENE_CHANGE) — Navigasi / aksi dari [Tutorial / NPC Dialog] -> [Guild: Story Intro]  
   - [`Sebelum`](before_after/v03_step_12_00m34s05_before.png) · [`Sesudah`](before_after/v03_step_12_00m36s16_after.png) · [`Kartu Perbandingan`](before_after/v03_step_12_compare.jpg)
2. **V03 Step 13** `[00:38.70 -> 00:39.97]` (BUTTON_OR_TOGGLE) — Guild: Story Intro -> Guild: Story Intro (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_13_00m38s70_before.png) · [`Sesudah`](before_after/v03_step_13_00m39s97_after.png) · [`Kartu Perbandingan`](before_after/v03_step_13_compare.jpg)
3. **V03 Step 14** `[00:40.71 -> 00:41.66]` (UI_MOVEMENT) — Guild: Story Intro -> Guild: Story Intro (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_14_00m40s71_before.png) · [`Sesudah`](before_after/v03_step_14_00m41s66_after.png) · [`Kartu Perbandingan`](before_after/v03_step_14_compare.jpg)
4. **V03 Step 15** `[00:41.66 -> 00:43.03]` (SCENE_CHANGE) — Navigasi / aksi dari [Guild: Story Intro] -> [Loading Overlay]  
   - [`Sebelum`](before_after/v03_step_15_00m41s66_before.png) · [`Sesudah`](before_after/v03_step_15_00m43s03_after.png) · [`Kartu Perbandingan`](before_after/v03_step_15_compare.jpg)
5. **V03 Step 16** `[00:42.93 -> 00:43.88]` (POPUP_OPEN) — Popup terbuka: [Loading Overlay] -> [Guild Raid / Guild Lobby]  
   - [`Sebelum`](before_after/v03_step_16_00m42s93_before.png) · [`Sesudah`](before_after/v03_step_16_00m43s88_after.png) · [`Kartu Perbandingan`](before_after/v03_step_16_compare.jpg)
6. **V03 Step 17** `[00:46.94 -> 00:48.85]` (SCENE_CHANGE) — Guild Raid / Guild Lobby -> Guild Raid / Guild Lobby (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_17_00m46s94_before.png) · [`Sesudah`](before_after/v03_step_17_00m48s85_after.png) · [`Kartu Perbandingan`](before_after/v03_step_17_compare.jpg)
7. **V03 Step 18** `[00:50.01 -> 00:52.23]` (SCENE_CHANGE) — Guild Raid / Guild Lobby -> Guild Raid / Guild Lobby (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_18_00m50s01_before.png) · [`Sesudah`](before_after/v03_step_18_00m52s23_after.png) · [`Kartu Perbandingan`](before_after/v03_step_18_compare.jpg)
8. **V03 Step 19** `[00:53.61 -> 00:54.98]` (UI_MOVEMENT) — Guild Raid / Guild Lobby -> Guild Raid / Guild Lobby (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_19_00m53s61_before.png) · [`Sesudah`](before_after/v03_step_19_00m54s98_after.png) · [`Kartu Perbandingan`](before_after/v03_step_19_compare.jpg)
9. **V03 Step 20** `[00:57.62 -> 00:58.79]` (UI_MOVEMENT) — Guild Raid / Guild Lobby -> Guild Raid / Guild Lobby (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_20_00m57s62_before.png) · [`Sesudah`](before_after/v03_step_20_00m58s79_after.png) · [`Kartu Perbandingan`](before_after/v03_step_20_compare.jpg)
10. **V03 Step 21** `[01:01.32 -> 01:02.28]` (POPUP_OR_PANEL_UPDATE) — Guild Raid / Guild Lobby -> Guild Raid / Guild Lobby (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_21_01m01s32_before.png) · [`Sesudah`](before_after/v03_step_21_01m02s28_after.png) · [`Kartu Perbandingan`](before_after/v03_step_21_compare.jpg)
11. **V03 Step 22** `[01:04.50 -> 01:05.66]` (SCENE_CHANGE) — Guild Raid / Guild Lobby -> Guild Raid / Guild Lobby (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_22_01m04s50_before.png) · [`Sesudah`](before_after/v03_step_22_01m05s66_after.png) · [`Kartu Perbandingan`](before_after/v03_step_22_compare.jpg)
12. **V03 Step 23** `[01:11.05 -> 01:11.79]` (BUTTON_OR_TOGGLE) — Klik konfirmasi -> loading / menunggu respons server pada [Guild Raid / Guild Lobby]  
   - [`Sebelum`](before_after/v03_step_23_01m11s05_before.png) · [`Sesudah`](before_after/v03_step_23_01m11s79_after.png) · [`Kartu Perbandingan`](before_after/v03_step_23_compare.jpg)
13. **V03 Step 24** `[01:11.69 -> 01:12.85]` (POPUP_CLOSE) — Dismiss lapisan popup pada [Guild Raid / Guild Lobby]  
   - [`Sebelum`](before_after/v03_step_24_01m11s69_before.png) · [`Sesudah`](before_after/v03_step_24_01m12s85_after.png) · [`Kartu Perbandingan`](before_after/v03_step_24_compare.jpg)
14. **V03 Step 25** `[01:18.35 -> 01:19.93]` (POPUP_OPEN) — Popup / dialog baru muncul pada [Guild Raid / Guild Lobby]  
   - [`Sebelum`](before_after/v03_step_25_01m18s35_before.png) · [`Sesudah`](before_after/v03_step_25_01m19s93_after.png) · [`Kartu Perbandingan`](before_after/v03_step_25_compare.jpg)
15. **V03 Step 26** `[01:24.37 -> 01:25.75]` (UI_MOVEMENT) — Guild Raid / Guild Lobby -> Guild Raid / Guild Lobby (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_26_01m24s37_before.png) · [`Sesudah`](before_after/v03_step_26_01m25s75_after.png) · [`Kartu Perbandingan`](before_after/v03_step_26_compare.jpg)
16. **V03 Step 27** `[01:29.34 -> 01:30.29]` (POPUP_CLOSE) — Dismiss lapisan popup pada [Guild Raid / Guild Lobby]  
   - [`Sebelum`](before_after/v03_step_27_01m29s34_before.png) · [`Sesudah`](before_after/v03_step_27_01m30s29_after.png) · [`Kartu Perbandingan`](before_after/v03_step_27_compare.jpg)
17. **V03 Step 28** `[01:30.19 -> 01:37.38]` (POPUP_OPEN) — Popup terbuka: [Guild Raid / Guild Lobby] -> [Guild Raid: Guardian Intro]  
   - [`Sebelum`](before_after/v03_step_28_01m30s19_before.png) · [`Sesudah`](before_after/v03_step_28_01m37s38_after.png) · [`Kartu Perbandingan`](before_after/v03_step_28_compare.jpg)
18. **V03 Step 29** `[01:41.50 -> 01:42.45]` (SCENE_CHANGE) — Navigasi / aksi dari [Guild Raid: Guardian Intro] -> [Popup: Guild Raid Reward Info]  
   - [`Sebelum`](before_after/v03_step_29_01m41s50_before.png) · [`Sesudah`](before_after/v03_step_29_01m42s45_after.png) · [`Kartu Perbandingan`](before_after/v03_step_29_compare.jpg)
19. **V03 Step 30** `[01:46.68 -> 01:47.74]` (SCENE_CHANGE) — Navigasi / aksi dari [Popup: Guild Raid Reward Info] -> [Guild Raid: Reward & Team Select]  
   - [`Sebelum`](before_after/v03_step_30_01m46s68_before.png) · [`Sesudah`](before_after/v03_step_30_01m47s74_after.png) · [`Kartu Perbandingan`](before_after/v03_step_30_compare.jpg)
20. **V03 Step 31** `[01:52.08 -> 01:53.56]` (UI_MOVEMENT) — Guild Raid: Reward & Team Select -> Guild Raid: Reward & Team Select (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_31_01m52s08_before.png) · [`Sesudah`](before_after/v03_step_31_01m53s56_after.png) · [`Kartu Perbandingan`](before_after/v03_step_31_compare.jpg)
21. **V03 Step 32** `[01:55.04 -> 01:55.67]` (POPUP_OR_PANEL_UPDATE) — Guild Raid: Reward & Team Select -> Guild Raid: Reward & Team Select (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_32_01m55s04_before.png) · [`Sesudah`](before_after/v03_step_32_01m55s67_after.png) · [`Kartu Perbandingan`](before_after/v03_step_32_compare.jpg)
22. **V03 Step 33** `[01:58.84 -> 02:00.43]` (BUTTON_OR_TOGGLE) — Guild Raid: Reward & Team Select -> Guild Raid: Reward & Team Select (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_33_01m58s84_before.png) · [`Sesudah`](before_after/v03_step_33_02m00s43_after.png) · [`Kartu Perbandingan`](before_after/v03_step_33_compare.jpg)
23. **V03 Step 34** `[02:00.43 -> 02:01.59]` (UI_MOVEMENT) — Klik konfirmasi -> loading / menunggu respons server pada [Guild Raid: Reward & Team Select]  
   - [`Sebelum`](before_after/v03_step_34_02m00s43_before.png) · [`Sesudah`](before_after/v03_step_34_02m01s59_after.png) · [`Kartu Perbandingan`](before_after/v03_step_34_compare.jpg)
24. **V03 Step 35** `[02:01.49 -> 02:39.23]` (POPUP_CLOSE) — Tutup/dismiss popup [Guild Raid: Reward & Team Select] -> lanjut ke [Battle Gameplay HUD]  
   - [`Sebelum`](before_after/v03_step_35_02m01s49_before.png) · [`Sesudah`](before_after/v03_step_35_02m39s23_after.png) · [`Kartu Perbandingan`](before_after/v03_step_35_compare.jpg)
25. **V03 Step 36** `[02:39.13 -> 02:40.29]` (POPUP_OPEN) — Popup terbuka: [Battle Gameplay HUD] -> [Guild Raid: Time Over]  
   - [`Sebelum`](before_after/v03_step_36_02m39s13_before.png) · [`Sesudah`](before_after/v03_step_36_02m40s29_after.png) · [`Kartu Perbandingan`](before_after/v03_step_36_compare.jpg)
26. **V03 Step 37** `[02:43.88 -> 02:46.21]` (SCENE_CHANGE) — Navigasi / aksi dari [Guild Raid: Time Over] -> [Guild Raid: Battle Result (RAID COMPLETE)]  
   - [`Sebelum`](before_after/v03_step_37_02m43s88_before.png) · [`Sesudah`](before_after/v03_step_37_02m46s21_after.png) · [`Kartu Perbandingan`](before_after/v03_step_37_compare.jpg)
27. **V03 Step 38** `[02:50.12 -> 02:50.76]` (BUTTON_OR_TOGGLE) — Guild Raid: Battle Result (RAID COMPLETE) -> Guild Raid: Battle Result (RAID COMPLETE) (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_38_02m50s12_before.png) · [`Sesudah`](before_after/v03_step_38_02m50s76_after.png) · [`Kartu Perbandingan`](before_after/v03_step_38_compare.jpg)
28. **V03 Step 39** `[02:50.65 -> 02:52.77]` (POPUP_OPEN) — Popup terbuka: [Guild Raid: Battle Result (RAID COMPLETE)] -> [Guild Raid: Reward & Team Select]  
   - [`Sebelum`](before_after/v03_step_39_02m50s65_before.png) · [`Sesudah`](before_after/v03_step_39_02m52s77_after.png) · [`Kartu Perbandingan`](before_after/v03_step_39_compare.jpg)
29. **V03 Step 40** `[02:53.29 -> 02:54.25]` (BUTTON_OR_TOGGLE) — Guild Raid: Reward & Team Select -> Guild Raid: Reward & Team Select (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_40_02m53s29_before.png) · [`Sesudah`](before_after/v03_step_40_02m54s25_after.png) · [`Kartu Perbandingan`](before_after/v03_step_40_compare.jpg)
30. **V03 Step 41** `[02:56.36 -> 03:04.18]` (POPUP_OPEN) — Popup terbuka: [Guild Raid: Reward & Team Select] -> [Guild Raid: Guardian Intro]  
   - [`Sebelum`](before_after/v03_step_41_02m56s36_before.png) · [`Sesudah`](before_after/v03_step_41_03m04s18_after.png) · [`Kartu Perbandingan`](before_after/v03_step_41_compare.jpg)
31. **V03 Step 42** `[03:08.10 -> 03:09.05]` (SCENE_CHANGE) — Navigasi / aksi dari [Guild Raid: Guardian Intro] -> [Popup: Guild Raid Reward Info]  
   - [`Sebelum`](before_after/v03_step_42_03m08s10_before.png) · [`Sesudah`](before_after/v03_step_42_03m09s05_after.png) · [`Kartu Perbandingan`](before_after/v03_step_42_compare.jpg)
32. **V03 Step 43** `[03:13.07 -> 03:19.09]` (SCENE_CHANGE) — Navigasi / aksi dari [Popup: Guild Raid Reward Info] -> [Guild Raid: Reward & Team Select]  
   - [`Sebelum`](before_after/v03_step_43_03m13s07_before.png) · [`Sesudah`](before_after/v03_step_43_03m19s09_after.png) · [`Kartu Perbandingan`](before_after/v03_step_43_compare.jpg)
33. **V03 Step 44** `[03:18.99 -> 03:42.67]` (SCENE_CHANGE) — Navigasi / aksi dari [Guild Raid: Reward & Team Select] -> [Guild Raid: Level Up / Chest Reward]  
   - [`Sebelum`](before_after/v03_step_44_03m18s99_before.png) · [`Sesudah`](before_after/v03_step_44_03m42s67_after.png) · [`Kartu Perbandingan`](before_after/v03_step_44_compare.jpg)
34. **V03 Step 45** `[03:45.31 -> 03:50.50]` (POPUP_OPEN) — Popup / dialog baru muncul pada [Guild Raid: Level Up / Chest Reward]  
   - [`Sebelum`](before_after/v03_step_45_03m45s31_before.png) · [`Sesudah`](before_after/v03_step_45_03m50s50_after.png) · [`Kartu Perbandingan`](before_after/v03_step_45_compare.jpg)
35. **V03 Step 46** `[03:50.28 -> 03:51.98]` (BUTTON_OR_TOGGLE) — Guild Raid: Level Up / Chest Reward -> Guild Raid: Level Up / Chest Reward (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_46_03m50s28_before.png) · [`Sesudah`](before_after/v03_step_46_03m51s98_after.png) · [`Kartu Perbandingan`](before_after/v03_step_46_compare.jpg)
36. **V03 Step 47** `[03:51.98 -> 03:53.56]` (BUTTON_OR_TOGGLE) — Guild Raid: Level Up / Chest Reward -> Guild Raid: Level Up / Chest Reward (aksi persis tidak teridentifikasi dari data)  
   - [`Sebelum`](before_after/v03_step_47_03m51s98_before.png) · [`Sesudah`](before_after/v03_step_47_03m53s56_after.png) · [`Kartu Perbandingan`](before_after/v03_step_47_compare.jpg)
37. **V03 Step 48** `[03:53.46 -> 04:01.28]` (POPUP_CLOSE) — Tutup/dismiss popup [Guild Raid: Level Up / Chest Reward] -> lanjut ke [Guild Raid: Battle Result (RAID COMPLETE)]  
   - [`Sebelum`](before_after/v03_step_48_03m53s46_before.png) · [`Sesudah`](before_after/v03_step_48_04m01s28_after.png) · [`Kartu Perbandingan`](before_after/v03_step_48_compare.jpg)
38. **V03 Step 49** `[04:03.29 -> 04:17.14]` (POPUP_OPEN) — Popup terbuka: [Guild Raid: Battle Result (RAID COMPLETE)] -> [Guild Raid / Guild Lobby]  
   - [`Sebelum`](before_after/v03_step_49_04m03s29_before.png) · [`Sesudah`](before_after/v03_step_49_04m17s14_after.png) · [`Kartu Perbandingan`](before_after/v03_step_49_compare.jpg)
39. **V03 Step 50** `[04:22.21 -> 04:24.44]` (POPUP_CLOSE) — Tutup/dismiss popup [Guild Raid / Guild Lobby] -> lanjut ke [Lobby / Home Screen]  
   - [`Sebelum`](before_after/v03_step_50_04m22s21_before.png) · [`Sesudah`](before_after/v03_step_50_04m24s44_after.png) · [`Kartu Perbandingan`](before_after/v03_step_50_compare.jpg)

---

## Templates

- [`btn_swap_shop.png`](templates/cropped/btn_swap_shop.png) — `SWAPSHOP` (conf 0.874, belum-diukur-di-screenshot-nyata)
- [`btn_auto.png`](templates/cropped/btn_auto.png) — `AUTO` (conf 0.795, perlu-ukur-ulang)
- [`btn_x2.png`](templates/cropped/btn_x2.png) — `x2` (conf 0.556, perlu-ukur-ulang)
- [`nav_mission.png`](templates/cropped/nav_mission.png) — `MISSION` (conf 0.865, belum-diukur-di-screenshot-nyata)
- Sprite atlas `guild_atnd/guild_atnd`: 44 file di [`templates/sprites/guild_atnd__guild_atnd/`](templates/sprites/guild_atnd__guild_atnd/)
- Sprite atlas `guild_mission/guild_mission`: 52 file di [`templates/sprites/guild_mission__guild_mission/`](templates/sprites/guild_mission__guild_mission/)
