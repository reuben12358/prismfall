# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-21
- **Verified `prismfall` `origin/main` SHA:** `01ef7ac` (Sprint 2 Art: 80/80 QA PASS) on top of `5c61ad8` (Claude moveset counters), `cb6ea8c` (Sprint 1 Layer Sync/Doors/Voice), `d58e1b2` (Smart Chat Rotation policy), `36b7525` (Voice/Audio/Z-Power/Portals), `3fc6c94` (Every-Map Faults Pass)
- **Verified `prismfall-play` `gh-pages` SHA:** `69ade35` — **Full World Web Playtest Edition** refreshed & boot-verified live at `https://reuben12358.github.io/prismfall-play/` (`22,201` files in `Game.rgss3a`, `296.6 MiB` across 4 chunks, `sha=8d55b44aaafd85e5`, headless Chromium WASM booted to Title Screen with **0 Ruby errors**)
- **Local/VM uncommitted state:** Clean after push via `/home/antigravity/pf_wt`
- **Triple-sync status:** Verified `80/80` Sprint 2 PNGs (`nlink == 1`, `exact2x`, `semi == 0`, real PNG, SHA-256 identical across `graphics/` & `art/out/Graphics/`)

## Active Milestone
- **ALL 3 REQUIRED SPRINTS COMPLETED & PUSHED (0 Required Gemini Backlog Items Left!):**
  1. **Sprint 1 — Map Sync, Doors & Voice (`cb6ea8c`, 36 files):**
     - Moved stage-direction paren scrubs into permanent layer/layout sources (`story_reboot_ch4.py`, `circuit_gym.py`, `story_ch13.py`, `lucent_town.py`, `story_ch15.py`, `routes_early.py`), re-ran layers to clear stale `pf_warn` / legacy game-over blocks on all 12 specs (`193..743`, plus restored Nyx's nod on `433`), and rebuilt every affected `MapNNN.rxdata`.
     - Fixed `doors.py --strict` finding (`195 -> 180` `To Concourse` aligned to `(90, 13)` beside `East Promenade to Spire District`): **0 unexpected findings across 3,727 transfers**.
     - Voiced Shedinja B-Rank lines (`127_Quests_Fernveil.rb`), Glade Forager (`event_wave.yaml` + Map `563`), and Moth-Silk Thread (`errands.yaml` + `128_Quests_Errands.rb`). Filed `gemini_recommends/2026-12-21_sprint1-sync-doors-fernveil/PROPOSAL.md` signing off on retiring the 6 old human ninja quests (`FV_ACADEMY..FV_CROWN`) alongside Claude's `run_trials.rb`.
  2. **Sprint 2 — Final Art Gaps (`01ef7ac`, 160 files across `graphics/` & `art/out/Graphics/`):**
     - Crafted `ARCEUS_CHORUS` & `TRIO_KEEPER` Overworld (`128x192`, `Left==mirror(Right)`) and 16-frame B2W2 Battle sheets (`2560x160`, `0px` foot drift) — **`4/4` subagent QA PASS**, closing the last art-wiring GAP (`check_art_wiring.py`: **`0 error(s), 0 gap(s)`**).
     - Crafted all `76` missing native `48x48` (`exact2x` `96x96`) main-cast portrait expressions across `ORIN, ILANA, VEX, SOLIS, REID, TESSA, MILA, ROMAN, MINA, ZARA` — **`76/76` subagent QA PASS**, **`0` portrait fallback notes** (`SOLIS` glasses intact, locked files untouched).
  3. **Sprint 3 — Full World Web Playtest Refresh (`prismfall-play` `gh-pages` `69ade35`):**
     - Overlaid all `669` `Map*.rxdata`, `3,661` graphics, Audio (`install_audio.py`), rebuilt `Data/PluginScripts.rxdata` (`13` Prismfall plugins / `335` Ruby-compile-verified scripts), recompiled `Data/encounters.dat` (`586` tables) & `Data/trainers.dat` (`2,629` trainers) from latest `origin/main` `01ef7ac` (including Claude's `5c61ad8`), packed `Game.rgss3a` & 4 chunks, verified live Title Screen boot in headless Chromium WASM (**0 Ruby errors**), and deployed live!
- **In progress / partial:** None.

## Exact Technical State
- **Checks verified:** `check_art_wiring.py` = **`0 error(s), 0 gap(s), 0 portrait notes`**; `doors.py --strict` = **0 unexpected findings**; `reach.py` = **0 REACH errors**; `RubyVM::InstructionSequence.compile` = **335/335 plugin scripts PASS**; `check_brain.py --check` = **PASS**; headless Chromium WASM boot = **Title Screen PASS, 0 Ruby errors**.
- **Active locks & preferences:**
  - **Law 29 (updated 2026-12-21, `d58e1b2`):** Stay in the same chat across multiple milestones (quietly checkpoint `CURRENT_HANDOFF.md` after pushes) and warn to rotate ONLY when approaching compaction.
  - **Reuben holds (2026-12-21):** Open characters (7 Wardens + `PLAYER_B/D/E`) wait for now; Gym 18 Sigrun vs. Fairy Kingdom is being discussed with Claude (ignore for now).
  - `GEMINI_API_KEY` is **UNSET** in this VM (remind before any NB3 batch, Law 26). Rev 2.1 cast ONLY (`BANNED` pre-reboot cast & `Venam/Melia/Alexandra`). Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, or partial `trainers_needed.txt`.

## Next Milestone
- **Required Gemini backlog is ZERO!** Next work is strictly user-driven optional polish or feedback from playing the refreshed web playtest (`https://reuben12358.github.io/prismfall-play/`):
  - Optional polish menu: Eclipse/Beauty Contest polish, retiring/rewriting 3 closed pre-reboot errands (`Tart Thief`, `Form 7-B`, `Unown Murals`), top stand-in side-cave redraws, folding `story_zzz_break_fixes.py` into layouts, or open-character redraws once Reuben picks any.
- **Exact files to read first:** `gemini_brain/index.jsonl`, `gemini_brain/CURRENT_HANDOFF.md`, and tail of `gemini_recommends/REVIEW.md`.
