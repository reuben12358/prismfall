# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-20
- **Verified `origin/main` SHA (latest code/spec commit):** `34243f4` (`docs(pmd): lock EoS 47-state quarter-tile autotiler and cohesive 5-theme dungeon tilesets`)
- **Local/VM uncommitted state:** Clean (handoff & brain sync infrastructure committed on `gemini_brain/`)
- **Triple-sync status:** N/A (no graphics modified in this milestone)

## Active Milestone
- **Just finished & pushed:**
  - Installed `prismfall-handoff` skill + Law 29 in `prismfall-brain` (durable memory + fresh chat per milestone; replaces `/compact`).
  - Reconciled `prismfall-brain/SKILL.md` ↔ `gemini_brain/SKILL.md` drift and added `gemini_brain/scripts/sync_brain.py` + `gemini_brain/CURRENT_HANDOFF.md`.
- **In progress / partial:** None.

## Exact Technical State
- **Recent locked specs on `origin/main`:**
  - `34243f4`: Fernveil PMD EoS 47-state quarter-tile autotiler & 5 cohesive dungeon tileset themes locked.
  - `ffac606` / `855f858`: Fernveil PMD spec locked (HP/PP-only, EoS `56×32` generator, `8F–22F` floor counts, twin S-Rank boss, 1-shot PMD lore; human-hook migration `story_zzz_fernveil` / `127_Quests_Fernveil`).
  - `1af4d54`: Harlan VS v8 (+19px at 0.98x matching Iris + feathered center plasma bolts).
- **Session taste & review notes:**
  - Never use `/compact` as routine workflow; run `prismfall-handoff` wrap-up after each pushed wave and rotate to a fresh chat.
- **Active locks to remember:**
  - Rev 2.1 cast ONLY (pre-reboot cast `Kestrel/Valen/Morwen/Voss/Hesper/Meridian/Hollow/Octave` permanently removed).
  - Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, or partial `trainers_needed.txt`.
  - Locked approvals: 28/28 Velmoran forms, 12 Gym Leaders (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`), `PLAYER_A/C/F`.
  - Check `GEMINI_API_KEY` before ANY AI image-generation batch (Law 26 / Law 33).

## Next Milestone
- **Next target:** Pick the next discrete `(Gemini)` wave with Reuben from active queues:
  1. **Fernveil PMD & Questline (`127_Quests_Fernveil` / `story_zzz_fernveil.py`):** 5-theme EoS quarter-tile dungeon tilesets, 6 ninja class sprites + Kage, stealth map for Part II, voice Claude-marked lines.
  2. **Character Art Rethink Wave 2:** 7 remaining Gym Leaders (`DORIAN, TAMSIN, MARISOL, SAHAR, JUNO, ODESSA, SIGRUN`) or `PLAYER_B/D/E`.
  3. **Ring / Forge / Side Content Polish:** `Graphics/Items/SPLITRING.png`, voice Blacksmith's Pride / Ring-Day / The Forge Remembers, puzzle-box device art (lever/dial/pedestal/statue/plaque), Extra Rooms `941/942/944` real walls, or `docs/MAP_FAULTS.md` pass.
- **Exact files to read/edit first:** `gemini_brain/CURRENT_HANDOFF.md`, tail of `TODO_QUOTA.md`, and the target spec/proposal for whichever wave Reuben picks.
- **Open decisions / blockers:** None (awaiting Reuben's choice of next wave).
