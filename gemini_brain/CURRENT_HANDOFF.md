# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-29 (Original Portraits v3.1 **18/18 Live**: 14 Main Cast + Wave A `LARCH, TAMSIN, DORIAN, HOLLIS` + REVIEW 92)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, `tools/audit/v8_spec.py`, active **`PF-76` hand-drawn maps**), Gemini's **REVIEW 92** (`v8_spec.py --theirs` = **0**; Ch 14 & Hidden Truths Scriptbook `PF-78`), **14/14 Main Cast Original Portraits (`4e474dba` + `709cac1f`)**, and **Wave A Act I–II Part 1 (`LARCH, TAMSIN, DORIAN, HOLLIS` — 4-for-4 1st-pass 10/10 `CLEAN_PASS`, 44 stale clone exprs purged, `18-CAST HOLISTIC_CLEAN_PASS`)**.
- **Completed Original Portraits v3.1 (`18 / 18 HOLISTIC_CLEAN_PASS` — Zero Desolation Reskins, Zero Same-Face, Zero Mixels):**
  - **Kept Untouched (`3`):** `JUNO`, `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast Wave 1 (`4`, `4e474dba`) + Wave 2 (`7`, `709cac1f`):** `REID, TESSA, ROMAN, ORIN VEY` + `ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO` (`98.1%–99.8%` untouched native grid, `DR=255`, `bEdge=0`, `dupRows=0`).
  - **Wave A Act I–II Part 1 (`4`, 2026-12-29):** `LARCH` (silver swept hair + braid, coral-red spectacles on head, sea-teal eyes, `99.56%` untouched, `maxEdgeLum=84.1`), `TAMSIN` (warm ivory `L=231`, golden weaver-spindle hairpin, canon violet eyes, dark-ink-sealed cream silk, `99.66%` untouched, `maxEdgeLum=63.3`), `DORIAN` (iconic tilted dark velvet top hat + burgundy band, amber eyes, showman grin, inset ivory cravat, `98.25%` untouched), `HOLLIS` (gold half-rim spectacles, weary slate-blue eyes, clipped silver mustache, crimson-gold collar, `99.2%` untouched, `maxEdgeLum=75.3`).
  - **Prepped for NB3 Reset (~`17:33 UTC` 2026-12-29):** `MARISOL` anti-trace ref card & canon palette locked at `/tmp/portraits_v3/marisol/ref_card_marisol.png` (sun-bronzed copper-tan `L=155–175`, espresso topknot + seafoam bandana, chestnut-amber eyes).
- **84 V7 Overworld Sprites Audited (`2026-12-29`):** Programmatic stride/foot-anchor/mass scan confirmed `0` non-exact2x, `0` frozen walks, `0` foot/height jumps, `0` U/D mass mismatches across all 84 V7 OWs.
- **REVIEW 92 Deliverables (Gemini):** Unified docs onto **`design/V8_SPEC.md`** (`v8_spec.py --theirs` = **0**); delivered **`gemini_recommends/2026-12-29_ch14-and-hidden-truths-scriptbook/SCRIPTBOOK.md`** (`PF-78`, queued behind `PF-76`).
- **`prismfall` `gh-pages`:** Live **18/18 Cast Original Portrait v3.1 + 84 OW Studio** (`overworld-redos.html`, 18-face Greyscale Audit) + Kanban (`kanban.html`).

## Active Milestone
- **Original Portraits v3.1 — 18 / 18 Live (`14 Main Cast + LARCH, TAMSIN, DORIAN, HOLLIS`) on `origin/main`, `prismfall-play`, & Studio; REVIEW 92 complete.**
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; `PF-77` & `PF-78` queued cleanly in backlog.
- **Reuben's lane:** Review the 4 new Act I–II portraits (`LARCH, TAMSIN, DORIAN, HOLLIS`) + 18-face Greyscale Same-Face audit in `overworld-redos.html`; open story question from `AUDIT.md` §3 / `REVIEW_DRAFT` NN.5; `PF-02` (OW sign-off), `PF-03`/`PF-05` BGMs.

## Exact Technical State
- **Permanent 2026-12-27/28 Art Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.1):**
  1. **Strict Jurisdiction:** OW/Portrait lane edits ONLY `graphics/Characters/` and `graphics/Portraits/` — NEVER touches `graphics/Trainers/` or displays 2D Battle Fronts.
  2. **Strictly 1 Character per Solo Artist (Zero Factories):** Parallelize `<= 2` independent solo artists concurrently, each owning 1 character with non-overlapping facial blueprints + Zero-Bias Critic audit (default `FAIL`).
  3. **Original Portraits v3.1:** Desolation (`SHIV/NOVA/GARRET`) + `JUNO` craft (`75%–96%` tight close-up, `#000000`/ink-dark lashes + selective colored outlines, `22–30` colors, anti-trace full-body F0 + OW D0 + RGB swatch sheet, exact 1:1 `48×48`–`64×64` native grid, ZERO blind Python face-repainting/median-blur) + **4 QA Gates**: (a) 0.2s appeal, (b) **Greyscale Inner-Face-Only Same-Face Gate**, (c) **HGSS Warm Cream `#f6f0e0` `bEdge==0, midEdge==0`**, (d) **Periodic-Mixel Gate (`dup_rows_opq == 0`)**.
- **Strict Map / UI Guardrails (`REVIEW 76–92`):** NEVER re-run old layout scripts on maps in `mapgen/natural/done.txt` or `standard.txt`. Always use `Prismfall::InternalUI.font` / `font_to_fit` and `[C]` key hints on UI work.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `v8_spec.py --check` & `--theirs` (`0`/`0`), `endings_v7_audit.py --check` OK, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue — Zero Conflict With Claude's `PF-76` Maps)
1. **Original Portraits v3.1 (Resume 1-by-1 Once `gemini-nano-banana-3` Resets ~`17:33 UTC`):** Finish Wave A (`MARISOL` ref card ready + `TOVE`) → Wave B Act I–III Gyms (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA`; lean into diverse non-silver hair & deep skin tones `L=125–175` per Critic note!) → Wave C–E (`BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`, `SAHAR, ODESSA, SIGRUN, AURELIUS, HROTHGAR, KAEL, YRSA` [`PF-24`], Quorum, `PLAYER_A..F`) — base neutral portraits first!
2. **Story / Voice & Art Backlog (separate chats):** `PF-52`, `PF-62`, `PF-40`, `PF-57`, `PF-63` (Altar Floor 3-stage battle backdrop).
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
