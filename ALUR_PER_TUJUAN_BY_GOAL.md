# Alur Kerja Per Tujuan Fitur (`by_goal/`)

Pengelompokan ulang 7 video ekstraksi LINE Rangers menjadi 9 modul per tujuan fitur (Opsi A). Folder `extracted/01..07` tetap utuh; layar kontekstual (Received Rewards, Battle HUD/Clear, Select Friend Support, PVP No-Trophy Confirm, hasil PVP/Friend Battle) mengikuti konteks fitur sebelumnya dalam video yang sama.

| # | Tujuan Fitur | Cakupan | States (unik) | Transisi | Templates | Sprite | Detail |
|---|---|---|---|---|---|---|---|
| `00` | **Common — Lobby, Popups & Battle HUD Umum** — Lobby/Home Screen, Quick Menu, popup login/attendance/notice, loading, dan HUD battle umum (AUTO/x2) yang dipakai semua fitur. | sebagian | `76` (56) | `55` | `12` | `488` | [`FLOW.md`](by_goal/00_common_lobby_and_popups/FLOW.md) · [`goal_workflow.json`](by_goal/00_common_lobby_and_popups/goal_workflow.json) |
| `01` | **Gift Box & Missions** — Gift Box (Accept All, unclaimed-gift alert) dan Daily/Event/Comeback Mission beserta popup Received Rewards dari klaimnya. | sebagian | `19` (16) | `23` | `6` | `38` | [`FLOW.md`](by_goal/01_giftbox_and_missions/FLOW.md) · [`goal_workflow.json`](by_goal/01_giftbox_and_missions/goal_workflow.json) |
| `02` | **Main Stage** — Main Stage Map -> Story/Tutorial -> Team & Item Setup -> Select Friend Support -> Battle -> Clear/Roulette. | sebagian | `21` (17) | `22` | `4` | `137` | [`FLOW.md`](by_goal/02_main_stage/FLOW.md) · [`goal_workflow.json`](by_goal/02_main_stage/goal_workflow.json) |
| `03` | **Special Stage** — Special Stage Tutorial/Map -> Entry -> Team/Support -> Battle -> Clear. | belum lengkap | `7` (6) | `8` | `3` | `86` | [`FLOW.md`](by_goal/03_special_stage/FLOW.md) · [`goal_workflow.json`](by_goal/03_special_stage/goal_workflow.json) |
| `04` | **Advent Stage** — Advent Stage Tutorial/Difficulty -> Map -> Stage Info & Entry -> Select Friend Support -> Battle -> Clear/Roulette. | sebagian | `25` (20) | `25` | `4` | `158` | [`FLOW.md`](by_goal/04_advent_stage/FLOW.md) · [`goal_workflow.json`](by_goal/04_advent_stage/goal_workflow.json) |
| `05` | **Guild & Guild Raid** — Guild Lobby -> Guardian Intro -> Reward & Team Select -> Raid Battle -> Time Over / RAID COMPLETE / Level Up chest. | sebagian | `37` (22) | `39` | `4` | `96` | [`FLOW.md`](by_goal/05_guild_raid/FLOW.md) · [`goal_workflow.json`](by_goal/05_guild_raid/goal_workflow.json) |
| `06` | **PVP Arena** — PVP League Rank/Intro -> Ranker Info -> Battle -> Result (WIN). | belum lengkap | `17` (8) | `19` | `4` | `37` | [`FLOW.md`](by_goal/06_pvp_arena/FLOW.md) · [`goal_workflow.json`](by_goal/06_pvp_arena/goal_workflow.json) |
| `07` | **Friend Battle** — Friend Battle Opponent List -> Team & Item Setup -> Guardian Setup -> No Trophy Confirm -> Battle -> Result (WIN). | sebagian | `10` (7) | `11` | `3` | `34` | [`FLOW.md`](by_goal/07_friend_battle/FLOW.md) · [`goal_workflow.json`](by_goal/07_friend_battle/goal_workflow.json) |
| `08` | **Gacha** — Gabungan Video 06 + 07: Gacha Menu Rangers/Gear/Normal -> Confirm (Play Gacha?) -> Summon Animation (Skip) -> Result. | sebagian | `72` (13) | `71` | `9` | `50` | [`FLOW.md`](by_goal/08_gacha/FLOW.md) · [`goal_workflow.json`](by_goal/08_gacha/goal_workflow.json) |

Regenerasi: `python tools/build_by_goal.py` (atau `python tools/build_viewer_and_docs.py` untuk sekalian memperbarui `INDEX_VIEWER.html`).
