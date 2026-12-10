"""
Per-goal (by_goal/) regrouping builder for the LINE Rangers extraction dataset.

Reads:
  - manifest.json (7 videos, states, before/after transitions, PaddleOCR boxes)
  - cropped_templates/templates_index.json (auto-cropped button templates)
  - game_resources/catalog.json (unpacked official RGBA sprites)

Generates (Opsi A: extracted/01..07 stays untouched):
  - by_goal/<00..08 goal>/FLOW.md + goal_workflow.json
  - by_goal/<goal>/keyframes/      (copies, prefixed vNN_ to avoid collisions)
  - by_goal/<goal>/before_after/   (copies, prefixed vNN_)
  - by_goal/<goal>/templates/cropped/ + templates/sprites/ + templates_manifest.json
  - by_goal/README.md + by_goal/goals_manifest.json
  - ALUR_PER_TUJUAN_BY_GOAL.md (master index at repo root)

Assignment is sequence-aware: contextual screens (Received Rewards, Battle
Gameplay HUD, Battle Clear, Select Friend Support, PVP No-Trophy Confirm,
PVP/Friend Result) inherit the feature context established by the preceding
anchoring screen in the same video instead of being classified in isolation.

The builder tolerates a fresh `git clone`, where full-screen PNG keyframes /
before / after frames are git-ignored: missing assets are recorded as
``asset_available: false`` in goal_workflow.json instead of raising, while
the tracked ``*_compare.jpg`` cards, templates, and sprites are still copied.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

COMMON = "00_common_lobby_and_popups"
GIFTBOX = "01_giftbox_and_missions"
MAIN_STAGE = "02_main_stage"
SPECIAL_STAGE = "03_special_stage"
ADVENT_STAGE = "04_advent_stage"
GUILD_RAID = "05_guild_raid"
PVP_ARENA = "06_pvp_arena"
FRIEND_BATTLE = "07_friend_battle"
GACHA = "08_gacha"

_BATTLE_RESULT_SPRITES = [
    "hd__battle__battle_clear",
    "hd__battle__battle_clearbonus",
    "hd__battle__battle_fail",
    "hd__battle__battle_result_ml",
]

GOAL_SPECS: list[dict[str, Any]] = [
    {
        "slug": COMMON,
        "coverage_status": "sebagian",
        "known_gaps": "Tidak ada login guest/terms/nickname/tap-to-start, loading hanya 1 state, tidak ada network error / insufficient resource, kalender 7D belum terverifikasi (attendance hanya 2 state).",
        "title": "Common — Lobby, Popups & Battle HUD Umum",
        "description": (
            "Lobby/Home Screen, Quick Menu, popup login/attendance/notice, "
            "loading, dan HUD battle umum (AUTO/x2) yang dipakai semua fitur."
        ),
        "cropped_templates": [
            "btn_auto.png", "btn_x2.png", "btn_ok.png", "btn_cancel.png",
            "btn_retry.png", "btn_shop.png", "chk_dont_show_today.png",
            "nav_home.png", "nav_friends.png", "nav_my_team.png",
            "nav_upgrade.png", "tab_sidekick.png",
        ],
        "sprite_atlases": [
            "hd__common__common_ui",
            "hd__common__ml_common_en_16",
            "hd__common__quick_menu",
            "hd__common__popup__common_popup_ui",
            "hd__common__popup__ml_common_popup_en_16",
            "common_popup_ui__common_popup_ui",
            "hd__common__balance__fx25-ruby",
            "hd__common__balance__fx26-coin",
            "hd__home__home_ui",
            "hd__home__main_home_ui",
            "hd__home__ml_home_en",
            "home_anim_icon__event",
            "event_attendance__event_attendance",
            "hd__battle__battle_icon",
        ],
        "standalone_sprites": ["hd__battle__auto_battle_icon.png"],
    },
    {
        "slug": GIFTBOX,
        "coverage_status": "sebagian",
        "known_gaps": "Hanya dari Video 01; mission yang terekam Comeback/Event, belum ada Daily/Weekly Mission claim yang bersih; Accept All hanya 1 state konfirmasi.",
        "title": "Gift Box & Missions",
        "description": (
            "Gift Box (Accept All, unclaimed-gift alert) dan Daily/Event/"
            "Comeback Mission beserta popup Received Rewards dari klaimnya."
        ),
        "cropped_templates": [
            "btn_accept.png", "btn_accept_all.png", "btn_get.png",
            "btn_go.png", "nav_giftbox.png", "nav_mission.png",
        ],
        "sprite_atlases": [
            "rewardbox__rewardbox",
            "rewardbox__ml_rewardbox_en",
            "event_mission_ver2__event_mission_ver2",
            "event_mission_ver2__ml_event_mission_ver2_en",
        ],
        "standalone_sprites": [],
    },
    {
        "slug": MAIN_STAGE,
        "coverage_status": "sebagian",
        "known_gaps": "Hanya Stage 1 dari Video 02; belum ada battle kalah/fail, repeat/multiplier penuh, atau feather tidak cukup.",
        "title": "Main Stage",
        "description": (
            "Main Stage Map -> Story/Tutorial -> Team & Item Setup -> "
            "Select Friend Support -> Battle -> Clear/Roulette."
        ),
        "cropped_templates": [
            "btn_start.png", "btn_next.png", "btn_free.png", "btn_retry.png",
        ],
        "sprite_atlases": [
            "hd__area__area",
            "hd__area__entry",
            "hd__area__ml_area_en_16",
            *_BATTLE_RESULT_SPRITES,
        ],
        "standalone_sprites": [],
    },
    {
        "slug": SPECIAL_STAGE,
        "coverage_status": "belum lengkap",
        "known_gaps": "Hanya tutorial + map (7 state); belum ada entry, team/support, battle, maupun clear. Deskripsi alur penuh belum terbukti data.",
        "title": "Special Stage",
        "description": "Special Stage Tutorial/Map -> Entry -> Team/Support -> Battle -> Clear.",
        "cropped_templates": ["btn_start.png", "btn_next.png", "btn_free.png"],
        "sprite_atlases": [
            "hd__special__special_stage_entry_ui",
            "hd__special__ml_special_stage_entry_en_16",
            "hd__special_area__special_stage_area_ui",
            *_BATTLE_RESULT_SPRITES,
        ],
        "standalone_sprites": [],
    },
    {
        "slug": ADVENT_STAGE,
        "coverage_status": "sebagian",
        "known_gaps": "Satu advent dari Video 05; belum ada battle kalah/fail atau entry terkunci.",
        "title": "Advent Stage",
        "description": (
            "Advent Stage Tutorial/Difficulty -> Map -> Stage Info & Entry -> "
            "Select Friend Support -> Battle -> Clear/Roulette."
        ),
        "cropped_templates": [
            "btn_enter.png", "btn_start.png", "btn_next.png", "btn_free.png",
        ],
        "sprite_atlases": [
            "advent_entry__advent_entry",
            "advent_select__advent",
            "advent_select__ml_advent_en",
            *_BATTLE_RESULT_SPRITES,
        ],
        "standalone_sprites": [],
    },
    {
        "slug": GUILD_RAID,
        "coverage_status": "sebagian",
        "known_gaps": "Hanya raid dari Video 03; belum ada cari/gabung guild, guild mission, atau shop guild.",
        "title": "Guild & Guild Raid",
        "description": (
            "Guild Lobby -> Guardian Intro -> Reward & Team Select -> "
            "Raid Battle -> Time Over / RAID COMPLETE / Level Up chest."
        ),
        "cropped_templates": [
            "btn_swap_shop.png", "btn_auto.png", "btn_x2.png", "nav_mission.png",
        ],
        "sprite_atlases": [
            "guild_atnd__guild_atnd",
            "guild_mission__guild_mission",
        ],
        "standalone_sprites": [],
    },
    {
        "slug": PVP_ARENA,
        "coverage_status": "belum lengkap",
        "known_gaps": "Hanya league intro + ranker info (13 state); belum ada battle PVP sungguhan maupun result PVP murni (battle di Video 04 adalah Friend Battle).",
        "title": "PVP Arena",
        "description": "PVP League Rank/Intro -> Ranker Info -> Battle -> Result (WIN).",
        "cropped_templates": [
            "btn_battle.png", "btn_defenders.png", "btn_record.png",
            "tab_friends.png",
        ],
        "sprite_atlases": [
            "pvp_main__ml_pvp_entry_en",
            "pvp_popup__pvp_popup",
            "pvp_popup__ml_pvp_popup_en",
            "hd__friend__friend_ui",
        ],
        "standalone_sprites": [],
    },
    {
        "slug": FRIEND_BATTLE,
        "coverage_status": "sebagian",
        "known_gaps": "Satu putaran menang dari Video 04; belum ada kalah, refresh lawan, atau help-all.",
        "title": "Friend Battle",
        "description": (
            "Friend Battle Opponent List -> Team & Item Setup -> Guardian "
            "Setup -> No Trophy Confirm -> Battle -> Result (WIN)."
        ),
        "cropped_templates": [
            "btn_friend_battle.png", "btn_battle.png", "tab_friends.png",
        ],
        "sprite_atlases": [
            "hd__friend__friend_ui",
            "hd__friend__ml_friend_locale_en",
            "pvp_popup__pvp_popup",
            "pvp_popup__ml_pvp_popup_en",
        ],
        "standalone_sprites": [],
    },
    {
        "slug": GACHA,
        "coverage_status": "sebagian",
        "known_gaps": "Menu sangat terduplikasi karena scroll (33 Gacha Menu + 17 Gear); summon animation hanya 1 state, belum ada multi-pull dan ruby/tiket tidak cukup.",
        "title": "Gacha",
        "description": (
            "Gabungan Video 06 + 07: Gacha Menu Rangers/Gear/Normal -> "
            "Confirm (Play Gacha?) -> Summon Animation (Skip) -> Result."
        ),
        "cropped_templates": [
            "tab_rangers.png", "tab_gear.png", "btn_skip.png",
            "btn_once_more.png", "btn_go_to_team.png", "btn_history.png",
            "btn_cancel.png", "btn_ok.png", "btn_shop.png",
        ],
        "sprite_atlases": [
            "hd__gacha__gacha_ui",
            "hd__gacha__gacha_play_ui",
            "hd__gacha__gacha_play_ui2",
        ],
        # gachapanel__* standalone sprites belong to the gacha panel.
        "standalone_sprites": ["gachapanel__"],
    },
]

GOAL_BY_SLUG = {g["slug"]: g for g in GOAL_SPECS}


def _direct_goal(screen_type: str) -> str | None:
    """Goal for an anchoring (non-contextual) screen, or None if contextual."""
    sc = screen_type.strip().lower()
    if not sc:
        return None
    # Contextual screens are resolved against the running feature context.
    if (
        "received rewards" in sc
        or "battle gameplay hud" in sc
        or "battle clear" in sc
        or "no trophy confirm" in sc
        or "pvp / friend battle result" in sc
        or sc == "stage: select friend support"
    ):
        return None
    if "gift box" in sc or "unclaimed gift" in sc or "mission" in sc:
        return GIFTBOX
    if "special stage" in sc:
        return SPECIAL_STAGE
    if "advent stage" in sc:
        return ADVENT_STAGE
    if "guild" in sc:
        return GUILD_RAID
    if "friend battle" in sc:
        return FRIEND_BATTLE
    if "pvp" in sc:
        return PVP_ARENA
    if "gacha" in sc:
        return GACHA
    if "main stage" in sc or sc.startswith("stage:"):
        return MAIN_STAGE
    # Lobby, attendance/login/notice popups, quick menu, loading, generic
    # tutorial/NPC dialog, Leonard Lab, and anything unrecognised that is
    # not contextual are common UI.
    return COMMON


def _contextual_assignment(
    screen_type: str, context: str
) -> tuple[str, list[str]]:
    """Resolve a contextual screen against the current feature context."""
    sc = screen_type.strip().lower()
    if "battle gameplay hud" in sc:
        goals = [context]
        if context == FRIEND_BATTLE:
            goals.append(PVP_ARENA)
        if COMMON not in goals:
            goals.append(COMMON)
        return context, goals
    if "pvp / friend battle result" in sc:
        primary = context if context in (PVP_ARENA, FRIEND_BATTLE) else PVP_ARENA
        other = FRIEND_BATTLE if primary == PVP_ARENA else PVP_ARENA
        # A friend-battle result is also a PVP result (and vice versa the
        # shared result screen is documented under both goals), but the
        # primary follows whichever flow actually produced it.
        goals = [primary, other] if primary == FRIEND_BATTLE else [primary]
        return primary, goals
    if "no trophy confirm" in sc:
        primary = context if context in (PVP_ARENA, FRIEND_BATTLE) else PVP_ARENA
        goals = [primary]
        if primary == FRIEND_BATTLE:
            goals.append(PVP_ARENA)
        return primary, goals
    # Received Rewards, Battle Clear/Bonus, Stage: Select Friend Support:
    # they belong to whichever feature flow produced them.
    return context, [context]


def assign_video_states_and_transitions(
    vid: dict[str, Any],
) -> tuple[dict[int, dict[str, Any]], dict[int, list[str]]]:
    """
    Assign every state and transition of one video to goal slug(s).

    Returns ``(state_map, transition_map)`` where ``state_map[state_id]`` is
    ``{"primary_goal": slug, "goals": [slug, ...]}`` and
    ``transition_map[step_id]`` is the list of goal slugs the transition
    belongs to (destination goal first).
    """
    state_map: dict[int, dict[str, Any]] = {}
    context = COMMON
    for st in vid.get("states", []):
        screen_type = str(st.get("screen_type", ""))
        direct = _direct_goal(screen_type)
        if direct is None:
            primary, goals = _contextual_assignment(screen_type, context)
        else:
            primary, goals = direct, [direct]
            # Overlays / loading do not reset the feature context: closing a
            # Quick Menu returns to the feature underneath it.
            sc = screen_type.lower()
            if "quick menu" not in sc and "loading" not in sc:
                context = direct
        state_map[st["state_id"]] = {"primary_goal": primary, "goals": goals}

    transition_map: dict[int, list[str]] = {}
    for tr in vid.get("transitions", []):
        from_assign = state_map.get(tr.get("from_state_id"))
        to_assign = state_map.get(tr.get("to_state_id"))
        if from_assign is None:
            g = _direct_goal(str(tr.get("from_screen", ""))) or COMMON
            from_assign = {"primary_goal": g, "goals": [g]}
        if to_assign is None:
            g = _direct_goal(str(tr.get("to_screen", ""))) or from_assign["primary_goal"]
            to_assign = {"primary_goal": g, "goals": [g]}

        ordered: list[str] = []
        for slug in [to_assign["primary_goal"], *to_assign["goals"],
                     from_assign["primary_goal"], *from_assign["goals"]]:
            if slug not in ordered:
                ordered.append(slug)
        # An entry/exit transition belongs to the feature, not to the common
        # lobby it came from / returns to (Lobby -> Main Stage Map is a
        # Main Stage transition, not a common one).
        if len(ordered) > 1 and COMMON in ordered:
            ordered.remove(COMMON)
        transition_map[tr["step_id"]] = ordered

    return state_map, transition_map


def _copy_if_exists(src: Path, dst: Path) -> bool:
    if not src.is_file():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    # Real byte copy (never a hardlink/symlink) so mutating a by_goal file
    # can never mutate the extracted/ original.
    shutil.copyfile(src, dst)
    return True


def _load_json(path: Path, default: Any) -> Any:
    if path.is_file():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return default
    return default


def _goal_templates(
    root: Path, spec: dict[str, Any],
    crops_meta: list[dict[str, Any]], catalog: dict[str, Any],
    goal_dir: Path,
) -> dict[str, Any]:
    """Copy this goal's cropped templates + sprites; return manifest data."""
    crops_by_file = {c.get("file"): c for c in crops_meta}
    cropped_entries = []
    for fname in spec["cropped_templates"]:
        available = _copy_if_exists(
            root / "cropped_templates" / fname,
            goal_dir / "templates" / "cropped" / fname,
        )
        meta = dict(crops_by_file.get(fname, {"file": fname}))
        meta["by_goal_file"] = f"templates/cropped/{fname}"
        meta["asset_available"] = available
        conf = meta.get("confidence")
        meta["quality"] = (
            "perlu-ukur-ulang" if isinstance(conf, (int, float)) and conf < 0.80
            else "belum-diukur-di-screenshot-nyata"
        )
        cropped_entries.append(meta)

    atlases_by_slug = {
        a.get("slug"): a for a in catalog.get("atlases", []) if a.get("slug")
    }
    sprite_entries = []
    sprites_root = root / "game_resources" / "unpacked_sprites"
    for slug in spec["sprite_atlases"]:
        src_dir = sprites_root / slug
        copied = []
        if src_dir.is_dir():
            for src in sorted(src_dir.glob("*.png")):
                if _copy_if_exists(
                    src, goal_dir / "templates" / "sprites" / slug / src.name
                ):
                    copied.append(src.name)
        atlas_meta = atlases_by_slug.get(slug, {})
        sprite_entries.append({
            "atlas": atlas_meta.get("atlas", slug),
            "slug": slug,
            "by_goal_dir": f"templates/sprites/{slug}",
            "sprite_count": len(copied),
            "sprites": copied,
            "asset_available": bool(copied),
        })

    standalone_entries = []
    standalone_dir = sprites_root / "_standalone"
    if standalone_dir.is_dir():
        for src in sorted(standalone_dir.glob("*.png")):
            wanted = any(
                src.name == pat or src.name.startswith(pat)
                for pat in spec["standalone_sprites"]
            )
            if not wanted:
                continue
            if _copy_if_exists(
                src, goal_dir / "templates" / "sprites" / "_standalone" / src.name
            ):
                standalone_entries.append({
                    "file": src.name,
                    "by_goal_file": f"templates/sprites/_standalone/{src.name}",
                    "asset_available": True,
                })

    manifest = {
        "goal": spec["slug"],
        "cropped_templates": cropped_entries,
        "sprite_atlases": sprite_entries,
        "standalone_sprites": standalone_entries,
        "counts": {
            "cropped_templates": sum(
                1 for e in cropped_entries if e["asset_available"]
            ),
            "sprites": sum(e["sprite_count"] for e in sprite_entries)
            + len(standalone_entries),
        },
    }
    templates_dir = goal_dir / "templates"
    (templates_dir / "cropped").mkdir(parents=True, exist_ok=True)
    (templates_dir / "sprites").mkdir(parents=True, exist_ok=True)
    (templates_dir / "templates_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return manifest


def _write_flow_md(spec: dict[str, Any], workflow: dict[str, Any], goal_dir: Path) -> None:
    lines = [
        f"# {spec['title']} (`{spec['slug']}`)",
        "",
        spec["description"],
        "",
        f"- **Status cakupan: {spec.get('coverage_status', 'belum dinilai')}** "
        f"— {spec.get('known_gaps', '')}",
        f"- **States:** `{workflow['counts']['states']}` "
        f"(primary: `{workflow['counts']['primary_states']}`, "
        f"unik layar+OCR: `{workflow['counts'].get('unique_states', '-')}`, "
        f"duplikat: `{workflow['counts'].get('duplicate_states', '-')}`)",
        f"- **Transisi Sebelum -> Sesudah:** `{workflow['counts']['transitions']}`",
        f"- **Cropped templates:** `{workflow['counts']['cropped_templates']}` "
        f"di `templates/cropped/`",
        f"- **Sprite RGBA resmi:** `{workflow['counts']['sprites']}` "
        f"di `templates/sprites/`",
        f"- **Sumber video:** "
        + (", ".join(f"`{v}`" for v in workflow["source_videos"]) or "-"),
        "",
        "> Keyframe/before/after PNG layar penuh di-ignore git; pada hasil "
        "`git clone` file itu bisa tidak ada (`asset_available: false` di "
        "`goal_workflow.json`) sedangkan kartu `*_compare.jpg`, template, "
        "dan sprite tetap tersedia. Di disk lokal, jalankan ulang "
        "`python tools/build_by_goal.py` untuk menyalin PNG-nya.",
        "",
        "---",
        "",
        "## States",
        "",
        "| Sumber | Waktu | Layar / Popup | Primary | File | Teks Utama (PaddleOCR) |",
        "|---|---|---|---|---|---|",
    ]
    for st in workflow["states"]:
        txts = " · ".join(st.get("ocr_summary", [])[:6]).replace("|", "/") or "-"
        kf = st["by_goal_keyframe_file"]
        kf_cell = (
            f"[`{Path(kf).name}`]({kf})" if st.get("asset_available")
            else f"`{Path(kf).name}` (PNG tidak ada di clone)"
        )
        dup = " (duplikat)" if st.get("is_duplicate") else ""
        lines.append(
            f"| V{st['source_video_index']:02d} S{st['state_id']:02d} "
            f"| `{st.get('keyframe_time', '-')}` | **{st['screen_type']}**{dup} "
            f"| `{st['primary_goal']}` | {kf_cell} | {txts[:110]} |"
        )
    lines.extend([
        "",
        "---",
        "",
        "## Transisi Sebelum -> Sesudah",
        "",
    ])
    lines.append(
        "> `changed_center_*` adalah pusat area piksel yang berubah, "
        "**bukan titik tap** yang terverifikasi."
    )
    lines.append("")
    for tr in workflow["transitions"]:
        def _cell(label: str, kind: str) -> str:
            path = tr[f"by_goal_{kind}_file"]
            return (
                f"[`{label}`]({path})" if tr.get(f"{kind}_asset_available")
                else f"`{label}` (PNG tidak ada di clone)"
            )
        lines.append(
            f"{tr['sequence']}. **V{tr['source_video_index']:02d} "
            f"Step {tr['step_id']:02d}** "
            f"`[{tr.get('before_time', '-')} -> {tr.get('after_time', '-')}]` "
            f"({tr.get('transition_kind', '-')}) — "
            f"{str(tr.get('derived_action', tr.get('action_description', ''))).replace('|', '/')}  \n"
            f"   - {_cell('Sebelum', 'before')} · "
            f"{_cell('Sesudah', 'after')} · "
            f"{_cell('Kartu Perbandingan', 'compare')}"
        )
    lines.extend(["", "---", "", "## Templates", ""])
    for entry in workflow["templates"]["cropped_templates"]:
        lines.append(
            f"- [`{entry['file']}`]({entry['by_goal_file']})"
            + (f" — `{entry['text']}`" if entry.get("text") else "")
            + (f" (conf {entry['confidence']}, {entry.get('quality', '')})"
               if entry.get("confidence") is not None else "")
        )
    for atlas in workflow["templates"]["sprite_atlases"]:
        lines.append(
            f"- Sprite atlas `{atlas['atlas']}`: {atlas['sprite_count']} file "
            f"di [`{atlas['by_goal_dir']}/`]({atlas['by_goal_dir']}/)"
        )
    for entry in workflow["templates"]["standalone_sprites"]:
        lines.append(f"- [`{entry['file']}`]({entry['by_goal_file']}) (standalone)")
    lines.append("")
    (goal_dir / "FLOW.md").write_text("\n".join(lines), encoding="utf-8")


def build_by_goal_structure(
    root: Path, manifest: dict[str, Any] | None = None
) -> dict[str, Any]:
    """
    (Re)build the whole by_goal/ tree under ``root`` from manifest.json.

    Stale by_goal/ content is purged first; extracted/ is never modified.
    Returns the goals manifest dict (also written to
    by_goal/goals_manifest.json), including per-goal states/transitions so
    callers such as the viewer builder do not need to re-read the files.
    """
    root = Path(root)
    if manifest is None:
        manifest = _load_json(root / "manifest.json", {"videos": []})
    crops_meta = _load_json(
        root / "cropped_templates" / "templates_index.json", {}
    ).get("templates", [])
    catalog = _load_json(root / "game_resources" / "catalog.json", {})

    by_goal_root = root / "by_goal"
    if by_goal_root.exists():
        shutil.rmtree(by_goal_root)
    by_goal_root.mkdir(parents=True)

    # Collect per-goal states / transitions across all videos.
    per_goal: dict[str, dict[str, list[dict[str, Any]]]] = {
        spec["slug"]: {"states": [], "transitions": []} for spec in GOAL_SPECS
    }
    for vid in manifest.get("videos", []):
        state_map, transition_map = assign_video_states_and_transitions(vid)
        vprefix = f"v{int(vid.get('video_index', 0)):02d}"
        for st in vid.get("states", []):
            assign = state_map[st["state_id"]]
            kf_name = Path(st.get("keyframe_file", f"state_{st['state_id']:02d}.png")).name
            entry = {
                **st,
                "source_video_index": vid.get("video_index"),
                "source_video_file": vid.get("video_file"),
                "source_folder": vid.get("folder"),
                "primary_goal": assign["primary_goal"],
                "goals": assign["goals"],
                "source_keyframe_file": (
                    f"extracted/{vid.get('folder')}/{st.get('keyframe_file', '')}"
                ),
                "by_goal_keyframe_file": f"keyframes/{vprefix}_{kf_name}",
            }
            for slug in assign["goals"]:
                per_goal[slug]["states"].append(entry)
        for tr in vid.get("transitions", []):
            entry = {
                **tr,
                "source_video_index": vid.get("video_index"),
                "source_video_file": vid.get("video_file"),
                "source_folder": vid.get("folder"),
                "goals": transition_map[tr["step_id"]],
            }
            for kind in ("before", "after", "compare"):
                src_rel = tr.get(f"{kind}_file", "")
                entry[f"source_{kind}_file"] = (
                    f"extracted/{vid.get('folder')}/{src_rel}"
                )
                entry[f"by_goal_{kind}_file"] = (
                    f"before_after/{vprefix}_{Path(src_rel).name}"
                )
            for slug in transition_map[tr["step_id"]]:
                per_goal[slug]["transitions"].append(entry)

    goals_summary: list[dict[str, Any]] = []
    for spec in GOAL_SPECS:
        slug = spec["slug"]
        goal_dir = by_goal_root / slug
        (goal_dir / "keyframes").mkdir(parents=True)
        (goal_dir / "before_after").mkdir(parents=True)

        states = sorted(
            per_goal[slug]["states"],
            key=lambda s: (s["source_video_index"] or 0, s["state_id"]),
        )
        transitions = sorted(
            per_goal[slug]["transitions"],
            key=lambda t: (t["source_video_index"] or 0, t["step_id"]),
        )
        for st in states:
            st["asset_available"] = _copy_if_exists(
                root / st["source_keyframe_file"],
                goal_dir / st["by_goal_keyframe_file"],
            )
        for seq, tr in enumerate(transitions, start=1):
            tr["sequence"] = seq
            for kind in ("before", "after", "compare"):
                tr[f"{kind}_asset_available"] = _copy_if_exists(
                    root / tr[f"source_{kind}_file"],
                    goal_dir / tr[f"by_goal_{kind}_file"],
                )

        seen_keys: set[tuple[Any, ...]] = set()
        for st in states:
            key = (st["screen_type"], tuple(st.get("ocr_summary", [])[:3]))
            st["is_duplicate"] = key in seen_keys
            seen_keys.add(key)
        for tr in transitions:
            desc = str(tr.get("action_description", ""))
            generic = (
                "Perubahan panel" in desc or "Perubahan elemen" in desc
                or not desc
            )
            tr["action_identified"] = not generic
            tr["derived_action"] = (
                f"{tr.get('from_screen', '?')} -> {tr.get('to_screen', '?')} "
                f"(aksi persis tidak teridentifikasi dari data)"
                if generic else desc
            )

        templates = _goal_templates(root, spec, crops_meta, catalog, goal_dir)
        workflow = {
            "slug": slug,
            "title": spec["title"],
            "description": spec["description"],
            "coverage_status": spec.get("coverage_status"),
            "known_gaps": spec.get("known_gaps"),
            "source_videos": sorted(
                {s["source_folder"] for s in states if s["source_folder"]}
                | {t["source_folder"] for t in transitions if t["source_folder"]}
            ),
            "counts": {
                "states": len(states),
                "primary_states": sum(
                    1 for s in states if s["primary_goal"] == slug
                ),
                "unique_states": sum(1 for s in states if not s["is_duplicate"]),
                "duplicate_states": sum(1 for s in states if s["is_duplicate"]),
                "transitions": len(transitions),
                "transitions_action_unidentified": sum(
                    1 for t in transitions if not t["action_identified"]
                ),
                "cropped_templates": templates["counts"]["cropped_templates"],
                "sprites": templates["counts"]["sprites"],
            },
            "states": states,
            "transitions": transitions,
            "templates": templates,
        }
        (goal_dir / "goal_workflow.json").write_text(
            json.dumps(workflow, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        _write_flow_md(spec, workflow, goal_dir)
        goals_summary.append(workflow)

    goals_manifest = {
        "goal_count": len(goals_summary),
        "total_states": sum(g["counts"]["primary_states"] for g in goals_summary),
        "total_transitions": len({
            (t["source_folder"], t["step_id"])
            for g in goals_summary for t in g["transitions"]
        }),
        "goals": [
            {
                "slug": g["slug"],
                "title": g["title"],
                "description": g["description"],
                "coverage_status": g.get("coverage_status"),
                "known_gaps": g.get("known_gaps"),
                "folder": f"by_goal/{g['slug']}",
                "flow_md": f"by_goal/{g['slug']}/FLOW.md",
                "goal_workflow_json": f"by_goal/{g['slug']}/goal_workflow.json",
                "source_videos": g["source_videos"],
                "counts": g["counts"],
            }
            for g in goals_summary
        ],
    }
    (by_goal_root / "goals_manifest.json").write_text(
        json.dumps(goals_manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    def _index_lines(link_prefix: str) -> list[str]:
        lines = [
            "# Alur Kerja Per Tujuan Fitur (`by_goal/`)",
            "",
            "Pengelompokan ulang 7 video ekstraksi LINE Rangers menjadi "
            "9 modul per tujuan fitur (Opsi A). Folder `extracted/01..07` "
            "tetap utuh; layar kontekstual (Received Rewards, Battle HUD/"
            "Clear, Select Friend Support, PVP No-Trophy Confirm, hasil "
            "PVP/Friend Battle) mengikuti konteks fitur sebelumnya dalam "
            "video yang sama.",
            "",
            "| # | Tujuan Fitur | Cakupan | States (unik) | Transisi | Templates | Sprite | Detail |",
            "|---|---|---|---|---|---|---|---|",
        ]
        for g in goals_summary:
            c = g["counts"]
            lines.append(
                f"| `{g['slug'][:2]}` | **{g['title']}** — {g['description']} "
                f"| {g.get('coverage_status', '-')} "
                f"| `{c['states']}` ({c.get('unique_states', '-')}) "
                f"| `{c['transitions']}` "
                f"| `{c['cropped_templates']}` | `{c['sprites']}` "
                f"| [`FLOW.md`]({link_prefix}{g['slug']}/FLOW.md) · "
                f"[`goal_workflow.json`]({link_prefix}{g['slug']}/goal_workflow.json) |"
            )
        lines.extend([
            "",
            "Regenerasi: `python tools/build_by_goal.py` "
            "(atau `python tools/build_viewer_and_docs.py` untuk sekalian "
            "memperbarui `INDEX_VIEWER.html`).",
            "",
        ])
        return lines

    (by_goal_root / "README.md").write_text(
        "\n".join(_index_lines("")), encoding="utf-8"
    )
    (root / "ALUR_PER_TUJUAN_BY_GOAL.md").write_text(
        "\n".join(_index_lines("by_goal/")), encoding="utf-8"
    )

    # Full per-goal detail for in-process callers (viewer builder); the
    # on-disk goals_manifest.json above stays compact.
    return {**goals_manifest, "goal_workflows": goals_summary}


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "root", nargs="?", type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repo root (default: parent of tools/)",
    )
    args = parser.parse_args()
    summary = build_by_goal_structure(args.root)
    print(
        f"by_goal built: {summary['goal_count']} goals, "
        f"{summary['total_states']} primary states, "
        f"{summary['total_transitions']} transitions."
    )
    for g in summary["goals"]:
        c = g["counts"]
        print(
            f"  {g['slug']}: {c['states']} states, {c['transitions']} "
            f"transitions, {c['cropped_templates']} cropped templates, "
            f"{c['sprites']} sprites"
        )


if __name__ == "__main__":
    main()
