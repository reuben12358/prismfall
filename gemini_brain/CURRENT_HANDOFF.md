# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-20
- **Verified `origin/main` SHA (latest code/spec commit):** `34243f4` (`docs(pmd): lock EoS 47-state quarter-tile autotiler and cohesive 5-theme dungeon tilesets`; brain handoff commit `0542863` + upcoming index/playbooks upgrade)
- **Local/VM uncommitted state:** Clean after brain/GEMINI.md push
- **Triple-sync status:** N/A (no graphics modified in this milestone)

## Active Milestone
- **Just finished & pushed:**
  - Added always-on repo-root `GEMINI.md` (verbatim v2.35 Work Efficiently + Milestone Rotation).
  - Upgraded `prismfall-brain` + `gemini_brain/` with `index.jsonl` manifest, 5 symptom micro-playbooks (`playbooks/*.md`), `references/archive_pre_reboot.md` (0 pre-reboot leaks in active docs), and unified zero-dependency `scripts/check_brain.py`.
  - Installed `prismfall-handoff` skill + `gemini_brain/CURRENT_HANDOFF.md` for 1-turn fresh-chat rotation.
- **In progress / partial:** None.

## Exact Technical State
- **Recent locked specs on `origin/main`:**
  - `34243f4`: Fernveil PMD EoS 47-state quarter-tile autotiler & 5 cohesive dungeon tileset themes locked.
  - `ffac606` / `855f858`: Fernveil PMD spec locked (HP/PP-only, EoS `56×32` generator, `8F–22F` floor counts, twin S-Rank boss, 1-shot PMD lore; human-hook migration `story_zzz_fernveil` / `127_Quests_Fernveil`).
  - `1af4d54`: Harlan VS v8 (+19px at 0.98x matching Iris + feathered center plasma bolts).
- **Session taste & review notes:**
  - Never use `/compact` as routine workflow; read `gemini_brain/index.jsonl` + `CURRENT_HANDOFF.md` on Turn 1, run `check_brain.py --check` at wrap-up, and rotate to a fresh chat per milestone.
- **Active locks to remember:**
  - `BANNED` pre-reboot cast (`Kestrel/Valen/Morwen/Voss/Hesper/Meridian/Hollow/Octave`) & scrapped Rejuv cameos (`Venam/Melia/Alexandra`) are permanently removed — Rev 2.1 cast ONLY.
  - Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, or partial `trainers_needed.txt`.
  - Locked approvals: 28/28 Velmoran forms, 12 Gym Leaders (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`), `PLAYER_A/C/F`, 7 Forefathers cameos.
  - Check `GEMINI_API_KEY` before ANY AI image-generation batch (Law 26 / Law 33).

## Next Milestone
- **Next target:** Pick the next discrete `(Gemini)` wave with Reuben from active queues:
  1. **Fernveil PMD & Questline (`127_Quests_Fernveil` / `story_zzz_fernveil.py`):** 5-theme EoS quarter-tile dungeon tilesets, 6 ninja class sprites + Kage, stealth map for Part II, voice Claude-marked lines.
  2. **Character Art Rethink Wave 2:** 7 remaining Gym Leaders (`DORIAN, TAMSIN, MARISOL, SAHAR, JUNO, ODESSA, SIGRUN`) or `PLAYER_B/D/E`.
  3. **Ring / Forge / Side Content Polish:** `Graphics/Items/SPLITRING.png`, voice Blacksmith's Pride / Ring-Day / The Forge Remembers, puzzle-box device art (lever/dial/pedestal/statue/plaque), Extra Rooms `941/942/944` real walls, or `docs/MAP_FAULTS.md` pass.
- **Exact files to read/edit first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`, tail of `TODO_QUOTA.md`, and target spec for whichever wave Reuben picks.
- **Open decisions / blockers:** None (awaiting Reuben's choice of next wave).
