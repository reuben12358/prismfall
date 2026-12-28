# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-28 (All 14/14 Main Cast Original Portraits v3.1 + REVIEW 91)
- **`prismfall` `origin/main`:** built atop Claude's `f7f9e013` (`PF-50/64/65/66/67`, `PF-71` name plate, active **`PF-76` hand-drawn maps** in REVIEW 77–90), Gemini's REVIEW 91 (`V8_SPEC.md`, `PF-77`), V7 OWs (`878f14fe`), and **all 14/14 Main Cast Original Portraits (`4e474dba` + Wave 2 v3.1)**.
- **All 14 / 14 Main Cast Original Portraits COMPLETE (`HOLISTIC_CLEAN_PASS` — Zero Desolation Reskins, Zero Same-Face, Zero Mixels):**
  - **Kept Untouched (`3/14`):** **`JUNO`** (locked soul benchmark), **`MILA`** & **`MINA`** (Reuben explicitly preferred their faces + matching expression sets).
  - **Wave 1 Installed (`4/14`, Reuben-approved `4e474dba`):** **`REID`**, **`TESSA`**, **`ROMAN`**, **`ORIN VEY`** (stale clone exprs removed so `014_Portraits.rb` cleanly renders v3 base everywhere).
  - **Wave 2 Installed (`7/14`, v3.1/v3.2 Anti-Same-Face + Greyscale + Mixel Gate — 7-for-7 10/10 `CLEAN_PASS` + `HOLISTIC_CLEAN_PASS`):** **`ILANA`** (cool porcelain `L=236`, high thin arched brows, cat-almond amethyst eyes), **`VEX`** (earthy olive-tan `L=185`, cocked asymmetric brow, moss-green eyes, gaunt diamond jaw, crooked smirk), **`SOLIS`** (clinical ivory `L=226`, thin rectangular glasses w/ diagonal glint, steel-cyan eyes, sealed white coat), **`HARLAN`** (weathered bronze `L=164`, broad square jaw, salt-and-pepper beard, forest-emerald Zygarde eyes), **`ASTRID`** (wind-chapped Nordic fair `L=220`, wheat-blonde ponytail, glacial sapphire eyes, athletic jaw, snow-fur greatcoat), **`MAREN`** (mixel-free 1:1 `64→48`, rich deep umber `L=139`, burgundy undercut, sidelong amber gaze, ochre scarf), **`DARO`** (deep terracotta `L=139`, frontal chin-tucked upward glare under crimson headband shadow, ash-smudges, rebel scowl). All 7/7: `98.1%–99.8%` untouched native grid, `22–24` colors, `DR=255`, `bEdge=0`, `dupRows=0`.
- **REVIEW 91 Deliverables (Gemini):** Frozen `story/V8_SPEC.md` (`51,030`-history bounds), synced `story/00_WORLD_AND_STORY_BIBLE.md` & `docs/STORY_REVIEW_PACKET_V8.md`, and ready-to-wire `PF-77` proposal (`gemini_recommends/2026-12-28_external-feedback-v2/PROPOSAL.md`, 53 verified lines).
- **`prismfall` `gh-pages`:** Live All-14 Main Cast v3.1 Overworld & Portrait Studio (`overworld-redos.html`) + Kanban (`kanban.html`).

## Active Milestone
- **Main Cast Original Portraits v3.1 — 14 / 14 COMPLETE, INSTALLED ON `origin/main`, SYNCED TO `prismfall-play`, & LIVE IN STUDIO.**
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; `PF-77` queued cleanly in backlog.
- **Reuben's lane:** Review the 7 new Main Cast v3.1 portraits (`ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN, DARO`) + full 14-cast Greyscale Same-Face lineup in `overworld-redos.html`; `PF-02` (OW sign-off), `PF-03`/`PF-05` BGMs.

## Exact Technical State
- **Permanent 2026-12-27/28 Art Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.1):**
  1. **Strict Jurisdiction:** OW/Portrait lane edits ONLY `graphics/Characters/` and `graphics/Portraits/` — NEVER touches `graphics/Trainers/` or displays 2D Battle Fronts.
  2. **Strictly 1 Character at a Time (Zero Factories):** Permanently ban multi-character pack scripts, shared doll/walk helpers, and batch artist subagents.
  3. **Original Portraits v3.1:** Study Desolation (`SHIV/NOVA/GARRET`) + `JUNO` craft (`~75%–96%` tight close-up, `#000000`/ink-dark lashes & occlusion + selective colored outlines, `22–30` colors, anti-trace full-body F0 + OW D0 + RGB swatch sheet, exact 1:1 `48×48`–`64×64` native grid, ZERO blind Python face-repainting or median-blur) + **4 QA Gates**: (a) 0.2s appeal, (b) **Greyscale Inner-Face-Only Same-Face Gate**, (c) **HGSS Warm Cream `#f6f0e0` `brightEdge == 0`**, (d) **Periodic-Mixel Gate (`dup_rows_opq == 0`)**.
- **Strict Map / UI Guardrails (`REVIEW 76–91`):** NEVER re-run old layout scripts on maps in `mapgen/natural/done.txt` or `standard.txt`. Always use `Prismfall::InternalUI.font` / `font_to_fit` and `[C]` key hints on UI work.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `endings_v7_audit.py --check` OK, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue — Zero Conflict With Claude's `PF-76` Maps)
1. **Next Original Portrait Wave (Strictly 1-by-1 Base Portraits First, per Reuben):** Gym Leaders & Key Cast (`CALISTA`, `TOVE`, `LARCH`, `HOLLIS`, `AURELIUS`, `KAITO`, `DORIAN`, `TAMSIN`, `MARISOL`, `ROOK`, `SAHAR`, `CORVIN`, `BRANN`, `ANJA`, `ODESSA`, `ILSA`, `BASTIAN`, `YSOLDE`, `MAGNUS`, `NYX`, `CELESTINE`, `SIGRUN`, `ROWAN`) — zero expressions until all base portraits are done.
2. **Other Parallel Backlog (separate chats):** `PF-62` Pass 2 & `PF-52`, `PF-40` (`084_FestivalWeb_Words.rb`), `PF-63` (Altar Floor battle backdrop).
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `story/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
