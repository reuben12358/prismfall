# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-29 (REVIEW 92: Unified `design/V8_SPEC.md` + Ch 14 & Hidden Truths Scriptbook)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, `tools/audit/v8_spec.py`, fixed `story_by_chapter.py` + 5-friend counts, `endings_reach.py --player`, `FEEDBACK_V2` `AUDIT.md`, active **`PF-76` hand-drawn maps**), All 14/14 Main Cast Original Portraits (`709cac1f`), and Gemini's **REVIEW 92** (`v8_spec.py --theirs` = **0**; Ch 14 & Hidden Truths Scriptbook `PF-78`).
- **All 14 / 14 Main Cast Original Portraits COMPLETE (`HOLISTIC_CLEAN_PASS` — Zero Desolation Reskins, Zero Same-Face, Zero Mixels):**
  - **Kept Untouched (`3/14`):** `JUNO` (locked soul benchmark), `MILA`, `MINA`.
  - **Wave 1 (`4/14`, `4e474dba`) + Wave 2 (`7/14`, `709cac1f`):** `REID, TESSA, ROMAN, ORIN VEY` + `ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN, DARO` (`98.1%–99.8%` untouched native grid, `22–24` colors, `DR=255`, `bEdge=0`, `dupRows=0`).
- **REVIEW 92 Deliverables (Gemini):**
  - Retired duplicate `story/V8_SPEC.md`; unified all Gemini docs (`00_WORLD_AND_STORY_BIBLE.md`, `STORY_REVIEW_PACKET_V8.md`, `ANSWERS_66_2.md`, `PROPOSAL.md`s) onto Claude's code-verified **`design/V8_SPEC.md`** (`v8_spec.py --theirs` = **0**; `endings_v7_audit.py --check` OK).
  - Delivered machine-verified **`gemini_recommends/2026-12-29_ch14-and-hidden-truths-scriptbook/SCRIPTBOOK.md`** (`PF-78`, queued behind `PF-76`): Ch 14 full expansion (`32` → **96** Canon lines, **6** scenes, **8** speakers, **2** friends closing Juno's Ch 10–15 gap, Aunt Mara, Shuppet heist, Giratina/seam/Gate-order lore), Orin's 40-year secret across Ch 6/12/17/20 (`10/10` `v8_spec.py` §5 regexes), Lonely Quiet Vigil pier (`1D`+`1C`), Ch 20 refusal label, Ch 18 camp Pokémon line, Ruin cold Altar Floor + 3 belief Dawn gifts + 3 pre-wave Altar voices, and complete Ch 1–20 Companion Rotation Table.
- **`prismfall` `gh-pages`:** Live All-14 Main Cast v3.1 Overworld & Portrait Studio (`overworld-redos.html`) + Kanban (`kanban.html`).

## Active Milestone
- **Feedback v2 Alignment + Ch 14 & Hidden Truths Scriptbook COMPLETE & PUSHED (`REVIEW 92`).**
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; `PF-77` & `PF-78` queued cleanly in backlog.
- **Reuben's lane:** One open story question from Claude's `AUDIT.md` §3 / `REVIEW_DRAFT` NN.5 (whether to add the pre-Festival campfire friend mirror beat at `+2` weight); plus `overworld-redos.html` Wave 2 portrait review, `PF-02` (OW sign-off), `PF-03`/`PF-05` BGMs.

## Exact Technical State
- **Permanent 2026-12-27/28 Art Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.1):**
  1. **Strict Jurisdiction:** OW/Portrait lane edits ONLY `graphics/Characters/` and `graphics/Portraits/` — NEVER touches `graphics/Trainers/` or displays 2D Battle Fronts.
  2. **Strictly 1 Character at a Time (Zero Factories):** Permanently ban multi-character pack scripts, shared doll/walk helpers, and batch artist subagents.
  3. **Original Portraits v3.1:** Study Desolation (`SHIV/NOVA/GARRET`) + `JUNO` craft (`~75%–96%` tight close-up, `#000000`/ink-dark lashes & occlusion + selective colored outlines, `22–30` colors, anti-trace full-body F0 + OW D0 + RGB swatch sheet, exact 1:1 `48×48`–`64×64` native grid, ZERO blind Python face-repainting or median-blur) + **4 QA Gates**: (a) 0.2s appeal, (b) **Greyscale Inner-Face-Only Same-Face Gate**, (c) **HGSS Warm Cream `#f6f0e0` `brightEdge == 0`**, (d) **Periodic-Mixel Gate (`dup_rows_opq == 0`)**.
- **Strict Map / UI Guardrails (`REVIEW 76–92`):** NEVER re-run old layout scripts on maps in `mapgen/natural/done.txt` or `standard.txt`. Always use `Prismfall::InternalUI.font` / `font_to_fit` and `[C]` key hints on UI work.
- **Checks green:** `v8_spec.py --check` & `--theirs` (`0` ours / `0` theirs), `endings_v7_audit.py --check` OK, `line_length.py --check`, `banned_words.py`, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue — Zero Conflict With Claude's `PF-76` Maps)
1. **Story / Voice (`PF-52`, `PF-62`, `PF-40`, `PF-57`):** Expand next-thinnest chapters — **Ch 19** (`39` lines), **Ch 18** (`51` lines), plus the 6 remaining compact companion-rotation beats from `SCRIPTBOOK.md` §3.5 (`Ch 3, 7, 12, 13, 15, 19`), `PF-40` Festival Web voice overhaul, and `PF-57` blind voice-attribution pass.
2. **Art (`PF-63` + Gym Leader Base Portraits 1-by-1):** Altar Floor 3-stage battle backdrop (`PF-63`) and next 1-by-1 Base Portrait wave (`CALISTA, TOVE, LARCH, HOLLIS, AURELIUS, ...` — zero expressions until all base portraits are done).
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
