# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-27 (Overworld V7 Live-Extraction Overhaul + REVIEW 75)
- **`prismfall` `origin/main`:** **`878f14fe`** (built cleanly atop `1ed9fb4d` / REVIEW 75 & Claude's `PF-71` name plate!).
- **Overworld V7 Feedback Overhaul (`878f14fe`, `60/60 CLEAN_PASS` — Gemini Art Session):**
  - **Special Redraws (`2/2 CLEAN_PASS`):** Redrew 16-frame animated `Trainers/LEADER_TAMSIN.png` (triple-synced `graphics/`, `art/out/`, `maps_out/`, `16` colors, `0px` foot drift, `comps4==1` all 16/16 frames — matching `Portraits/TAMSIN.png` weaver dress + messy bun w/ crossed golden needles, zero kimono/horns) and bespoke 3/4-LEFT `Portraits/CALISTA.png` (`96×96`, `24` colors, `82%` fill, dual-synced, zero `SHIV` clone).
  - **58 Updated OWs (`91` charsets / `182` dual-tree PNGs, `187` synced PNGs total):** **13 surgical tweaks** (`ORIN, DARO, ROOK, ILSA, YSOLDE, MAGNUS, NYX, MARISOL, SIGRUN, STREAMER, NINJA_PHANTOM, NINJA_ROGUE, REFLECTION`) + **45 full Live-Extraction Image-First redesigns** (Vertical Slice `KAITO, DORIAN, MERIDIAN_AGENT_M` + Packs R1–R7b across Main Cast, Gym Leaders, Players/Wardens, Mentors/Quorum, Meridian/Ashkaar, Isenmar, Hollow/Guild, and Guild/Ninja). All **25 Reuben-Approved sprites**, `GILDER_AUTOMATON`, all **7 Forefather cameos**, and `PLAYER_A/C/F` stayed 100% untouched byte-for-byte. `tools/check_art_wiring.py`: `0 error(s)`.
- **Parallel REVIEW 75 / Claude Deliverables (Preserved on `origin/main`):** `PF-71` speech name plate (`1ed9fb4d`), `PF-11` Celestine `:mega`, `PF-18` 56/56 `event_wave.yaml` gift lines, `PF-19` 26 corporate-brand maps, `PF-15`/`PF-23` patrol & Ruin lines, `Core 101` Trainer Card/Mart QoL + `098` SpeedHud fix.
- **`prismfall-play` `gh-pages`:** **`567c518`** (`sha 771b5647eec384e5`) — patched `131/131` verified round-trip RGSS3A assets (`129` charsets + `LEADER_TAMSIN.png` BF + `CALISTA.png` Portrait, `7/7` controls intact), preserving `33dd07c` `demo-ch1/` untouched.
- **`prismfall` `gh-pages`:** **`9fde9a10`** — Live **Overworld v7 Live-Extraction Art & Walk Studio** at https://reuben12358.github.io/prismfall/overworld-redos.html (`Playwright 0 errors, 84/84 OWs + 2 Special Redraws, 258 canvases, 8 tabs, STUDIO_QA_PASS`) + Kanban at https://reuben12358.github.io/prismfall/kanban.html.

## Active Milestone
- **Overworld V7 (`60/60`) — VERIFIED, PUSHED, REPACKED & PUBLISHED.** Ready for Reuben's Overworld v7 Studio review (`overworld-redos.html`).
- **Claude's immediate solo queue (`PF-50`, `PF-64`, `PF-65`, `PF-66`, `PF-67`):** wire Step-3 Scriptbook §A–§E, wire 15 `STORY_ACE_BREAKS` + strip 9 Ch19 narration boxes, credits roll + Electivire Egg-Move tutor, and review `Core 101` / `098` battle hook.
- **Reuben's lane:** Review Overworld v7 Studio (`overworld-redos.html`), `PF-03` 12 Cast BGMs, `PF-05` remaining BGMs.

## Exact Technical State
- **V7 Art Standards Locked (`research_log.md` #10):** Live-Extraction Survival Law (`>=75%` untouched pixels loaded via `PIL.Image.open` from `ext_{0,1,2}.png`, zero smooth-dome ASCII rewrites, zero bolted-on `1×2` exterior pegs), `Lw >= 10` sleek side profiles, `0` exact & shift-invariant boot clones per pack, exact `0.00` `D0↔U0` centering, true 3D `r_frames` on all asymmetric sprites (`ROWAN` added to `ASYM_CLASSES`), and `nb4_1 == []` with intact lifted `y=22` boots & swinging hands.
- **Checks green:** `check_art_wiring.py` `0 error(s)`; `verify_ow_v7.py` `58/58 PASS`; `prismfall-play` RGSS3A `131/131` + `7/7` controls SHA-256 MATCH; Studio Playwright `0` errors + `STUDIO_QA_PASS`; `check_brain.py --check` PASSED.
- **Locked Canon & Rules:** `CANON.md` + `story/00_WORLD_AND_STORY_BIBLE.md`. Line law: `<= 95` rendered chars / `<= 2` lines (`tools/audit/line_length.py`). Zero narration boxes (`WARNING:`-only). SPINE Rev 30: enemy Mega + Z allowed together. Active Antumbra faction: **The Veiled Synod** (`PF-12`).
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue)
1. **Overworld v7 Feedback Follow-up (if any):** Address any remaining tweaks Reuben flags in `overworld-redos.html`.
2. **`PF-62` Pass 2 & `PF-52`:** Route I Ch12 & Ch19 full scenes, then Ch18 & Ch14 per `REVIEW 73.7` story floor.
3. **`PF-40` & `PF-63`:** Voice `084_FestivalWeb_Words.rb` (~400 lines) & draw 3-stage Altar Floor battle backdrop (`field_altar_floor`, `_2`, `_3`).
4. **`PF-13`–`PF-17`, remaining `PF-19`/`PF-23`:** Finish remaining voice/map continuity cleanup.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
