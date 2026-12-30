# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-30 (REVIEW 93: Approved Campfire Mirror + Ch 18/19 Expansions + 5 Companion-Rotation Beats + 18/18 Portraits Live)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, `tools/audit/v8_spec.py`, active **`PF-76` hand-drawn maps**), **18/18 Original Portraits v3.1** (`4e474dba` + `709cac1f` + `907798eb` Wave A `LARCH, TAMSIN, DORIAN, HOLLIS`), Gemini's **REVIEW 92** (`v8_spec.py --theirs` = **0**, Ch 14 + Hidden Truths Scriptbook `PF-78`), and **REVIEW 93** (`PF-79`).
- **Completed Original Portraits v3.1 (`18 / 18 HOLISTIC_CLEAN_PASS` — Zero Desolation Reskins, Zero Same-Face, Zero Mixels):**
  - **Kept Untouched (`3`):** `JUNO`, `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`, `4e474dba` + `709cac1f`) + Wave A Part 1 (`4`, `907798eb`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO` + `LARCH, TAMSIN, DORIAN, HOLLIS` (44 stale clone exprs purged). `MARISOL` ref card prepped at `/tmp/portraits_v3/marisol/ref_card_marisol.png`.
- **84 V7 Overworld Sprites Audited (`2026-12-29`):** Programmatic scan confirmed `0` non-exact2x, `0` frozen walks, `0` foot/height jumps, `0` U/D mass mismatches across all 84 V7 OWs.
- **REVIEW 92 & 93 Story Deliverables (Gemini, zero edits to Claude-owned files):**
  - Unified onto **`design/V8_SPEC.md`** (`v8_spec.py --theirs` = **0**); Ch 14 + Orin 40-yr secret + quick-wins scriptbook (`PF-78`).
  - **REVIEW 93 (`2026-12-30_campfire-mirror-ch18-ch19-scriptbook/SCRIPTBOOK.md`, `PF-79`):** Reuben approved the **Pre-Festival Campfire Mirror** (`:ch18_fire`, `+2` weight, `LAST = :ch18_fire` w/ dual-cap `:ch12_throne`, `31/31` `DEED_LINES`, `100%` 3-deed coverage across `51,030` histories, flips `100%` of close 0–1 leads / `0%` of 2+ leads) + **Ch 18** (`51` → **`106`** Canon lines, `6` scenes, `13` speakers, Hrothgar speaks, single-shot `AT(4)` `camp()` & dawn controllers) + **Ch 19** (`39` → **`97`** Canon lines, `6` scenes, **`5/5` friends**, finalist-guarded `prefinal_breath`) + **5 companion-rotation beats** (`Ch 3, 7, 12, 13, 15`, `54/54` tiles verified walkable in `MapNNN.rxdata`, `0` collisions) so all 20 chapters hit `>= 2` friends.
- **`prismfall` `gh-pages`:** Live **18/18 Cast Original Portrait v3.1 + 84 OW Studio** (`overworld-redos.html`) + Kanban (`kanban.html`).

## Active Milestone
- **REVIEW 93 COMPLETE & PUSHED (`PF-79`: Campfire Mirror + Ch 18/19 + Complete Ch 1–20 Companion Rotation); 18/18 Portraits Live.**
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; `PF-77`, `PF-78`, and `PF-79` queued cleanly in backlog.
- **Reuben's lane:** Review Wave A portraits (`LARCH, TAMSIN, DORIAN, HOLLIS`) in `overworld-redos.html`; `PF-02` (OW sign-off), `PF-03`/`PF-05` BGMs.

## Exact Technical State
- **Permanent 2026-12-27/28 Art Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.1):**
  1. **Strict Jurisdiction:** OW/Portrait lane edits ONLY `graphics/Characters/` and `graphics/Portraits/` — NEVER touches `graphics/Trainers/` or displays 2D Battle Fronts.
  2. **Strictly 1 Character per Solo Artist (Zero Factories):** Parallelize `<= 2` independent solo artists concurrently, each owning 1 character with non-overlapping facial blueprints + Zero-Bias Critic audit (default `FAIL`).
  3. **Original Portraits v3.1:** Desolation (`SHIV/NOVA/GARRET`) + `JUNO` craft (`75%–96%` tight close-up, `#000000`/ink-dark lashes + selective colored outlines, `22–30` colors, anti-trace full-body F0 + OW D0 + RGB swatch sheet, exact 1:1 `48×48`–`64×64` native grid, ZERO blind Python face-repainting/median-blur) + **4 QA Gates**: (a) 0.2s appeal, (b) **Greyscale Inner-Face-Only Same-Face Gate**, (c) **HGSS Warm Cream `#f6f0e0` `bEdge==0, midEdge==0`**, (d) **Periodic-Mixel Gate (`dup_rows_opq == 0`)**.
- **Strict Map / UI Guardrails (`REVIEW 76–93`):** NEVER re-run old layout scripts on maps in `mapgen/natural/done.txt` or `standard.txt`. Always use `Prismfall::InternalUI.font` / `font_to_fit` and `[C]` key hints on UI work.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `v8_spec.py --check` & `--theirs` (`0`/`0`), `endings_v7_audit.py --check` OK, `line_length.py --check`, `banned_words.py`, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue — Zero Conflict With Claude's `PF-76` Maps)
1. **Original Portraits v3.1 (Resume 1-by-1):** Finish Wave A (`MARISOL` ref card ready + `TOVE`) → Wave B Act I–III Gyms (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA`) → Wave C–E (`BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`, `SAHAR, ODESSA, SIGRUN, AURELIUS, HROTHGAR, KAEL, YRSA` [`PF-24`], Quorum, `PLAYER_A..F`) — base neutral portraits first.
2. **Story / Voice & Art Backlog (separate chats):** Remaining below-80 chapters (`PF-52`: Ch 7 `63`, Ch 15 `67`, Ch 16 `68`, Ch 17 `71`, Ch 12 `76`, Ch 5 `79`), `PF-40` Festival Web voice overhaul, `PF-57` blind attribution audit, `PF-63` Altar Floor 3-stage battle backdrop.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
