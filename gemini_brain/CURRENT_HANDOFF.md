# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-30 (Original Portraits v3.1 **26/26 Live**: 14 Main + 6 Wave A + 6 Wave B + `PF-80` + REVIEW 93)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, active **`PF-76` hand-drawn maps**), Gemini's **REVIEW 92 & 93** (`PF-78`, `PF-79`), **14/14 Main Cast (`4e474dba` + `709cac1f`)**, **Wave A Complete (`6/6`: `LARCH, TAMSIN, DORIAN, HOLLIS, MARISOL, TOVE`)**, and **Wave B Complete (`6/6`: `KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA` — 6/6 1st-pass 10/10 `CLEAN_PASS`, 77 stale legacy exprs purged, `26-CAST HOLISTIC_CLEAN_PASS`)**.
- **Completed Original Portraits v3.1 (`26 / 26 HOLISTIC_CLEAN_PASS` — Zero Reskins, Zero Same-Face, Zero Mixels, Zero Sclera Spikes):**
  - **Kept Untouched (`3`):** `JUNO`, `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A Act I–II Complete (`6`):** `LARCH, TAMSIN, DORIAN, HOLLIS, MARISOL` (sun-bronzed `L=154`, seafoam bandana, `98.22%` untouched, `maxEdgeLum=67.4`), `TOVE` (chestnut + silver temple streak, crimson headband tails, `99.38%` untouched, `maxEdgeLum=74.9`).
  - **Wave B Gyms Complete (`6`):** `KAITO` (`99.71%` untouched, bronze `L=157.5`, jaw burn-scar, `maxEdgeLum=68.4`), `ROOK` (`98.65%` untouched, two-tone blonde undercut, neon-cyan collar + cheek boom mic, `maxEdgeLum=22.8`), `CORVIN` (`98.61%` untouched, aged-bone half-face plague beak mask, sage eyes, `maxEdgeLum=63.8`), `BRANN` (`99.74%` untouched, copper-russet + silver temple wing, broad smith nose & full beard, `maxEdgeLum=90.3`), `ANJA` (`97.64%` untouched, silver-streaked slate nape bun, cyan scarf, espresso-sealed shearling), `ILSA` (`98.89%` untouched, pearl-ivory bun + arched acoustic earmuffs, dreamy lavender eyes).
  - **Wave C Ready to Resume (Auto-Scheduled `09:42 PST` / `17:42 UTC`):** `BASTIAN` anti-trace ref card & 74yo miner-helmet canon lock prepped at `/tmp/portraits_v3/bastian/ref_card_bastian.png`!
- **REVIEW 92 & 93 Story Deliverables (`PF-78`, `PF-79`):** Unified onto **`design/V8_SPEC.md`** (`v8_spec.py --theirs` = **0**); Ch 14 + Orin 40-yr secret (`PF-78`); approved Pre-Festival Campfire Mirror (`:ch18_fire`) + Ch 18/19 + 5 companion-rotation beats (`PF-79`). Logged **`PF-80`** (`P1 bug`, Claude): wire `TOVE` OW & `\pf[TOVE,neutral]` in `044b_DojoMentor.rb`.
- **`prismfall` `gh-pages`:** Live **26/26 Cast Original Portrait v3.1 + 84 OW Studio** (`overworld-redos.html`, 26-face Greyscale Audit) + Kanban (`kanban.html`).

## Active Milestone
- **Original Portraits v3.1 — 26 / 26 Live (Wave A & Wave B 100% COMPLETE) on `origin/main`, `prismfall-play`, & Studio; Wave C auto-scheduled after NB3 cooldown.**
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; `PF-77`, `PF-78`, `PF-79`, and `PF-80` queued cleanly.
- **Reuben's lane (Vacation Auto-Pilot Active):** Review the 8 new Wave A+B portraits (`MARISOL, TOVE, KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA`) in `overworld-redos.html` whenever convenient; NB3 cooldown resumes are now **automatically self-scheduled (`retry_after + 5m`)**.

## Exact Technical State
- **Permanent 2026-12-27/30 Art Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.1):**
  1. **Strict Jurisdiction:** OW/Portrait lane edits ONLY `graphics/Characters/` and `graphics/Portraits/` — NEVER touches `graphics/Trainers/` or displays 2D Battle Fronts.
  2. **Strictly 1 Character per Solo Artist (Zero Factories):** Parallelize `<= 2` independent solo artists concurrently, each owning 1 character with non-overlapping facial blueprints + Zero-Bias Critic audit (default `FAIL`).
  3. **Original Portraits v3.1 + Auto-Resume Policy:** Independent X/Y square native grid check (reject non-square grids!), exact 1:1 native crop, `>= 95%` untouched art (`<= 45` px), **4 Hard Gates** (0.2s appeal, **Greyscale Inner-Face Same-Face Gate**, **HGSS Warm Cream `bEdge==0, midEdge==0`**, **Periodic-Mixel `dup_rows_opq==0` + Lower-Lid Sclera Spike Check**). Whenever `gemini-nano-banana-3` hits quota, push verified passes and **automatically call `create_trigger` (`one_off`, `resume_current_conversation=true`, `retry_after + 5m`)**!
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `v8_spec.py --check` & `--theirs` (`0`/`0`), `endings_v7_audit.py --check` OK, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Auto-Resumes `2026-12-30T09:42:00-08:00` After NB3 Reset)
1. **Wave C — Act III–V Gym Leaders (`6`):** **`BASTIAN`** (ref card ready!), **`YSOLDE`**, **`MAGNUS`**, **`NYX`**, **`CELESTINE`**, **`ROWAN`**.
2. **Wave D–F:** Wardens & Rulers (`SAHAR, ODESSA, SIGRUN, AURELIUS, HROTHGAR, KAEL, YRSA` [`PF-24` missing portraits!]) → Unseen Quorum (`CALISTA, DAX, LYRA, ROWE, SOREN`) → `PLAYER_A..F` — base neutral portraits first!
3. **Story / Voice & Art Backlog (separate chats):** `PF-52`, `PF-40`, `PF-57`, `PF-63` (Altar Floor 3-stage battle backdrop).
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
