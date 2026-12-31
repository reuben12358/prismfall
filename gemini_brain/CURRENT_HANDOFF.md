# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-31 (**Original Portraits v3.2 `34/34` Live — ALL 18/18 GYM LEADERS 100% COMPLETE!**: +`SAHAR` `100.0%` pure untouched native + `ODESSA` `99.72%` pure native [`34-CAST HOLISTIC_CLEAN_PASS`, 22 stale exprs purged]; **REVIEW 94** + **`PF-70` DONE** + **`VS_JUNO.png` locked**)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, active **`PF-76` hand-drawn maps**), Gemini's **REVIEW 92–94** (`PF-77/78/79`), **`PF-70` DONE** (`1a0df016`), **`VS_JUNO.png` locked** (`f8e397d1`), **14/14 Main Cast (`4e474dba` + `709cac1f`)**, **Wave A (`6/6`)**, **Wave B (`6/6`, `244955c3`)**, **Wave C (`6/6`, `49b17bef`)**, and **Wave D Batch 1 (`2/6`: `SAHAR`, `ODESSA` — completing ALL 18/18 Velmora Gym Leaders!, `34-CAST HOLISTIC_CLEAN_PASS`, 22 stale clone exprs purged)**.
- **Completed Original Portraits v3.2 (`34 / 34 HOLISTIC_CLEAN_PASS` — ALL 18/18 GYM LEADERS DONE · Zero Reskins · Zero Same-Face · Zero Mixels · Zero Code-Painted Interior Art):**
  - **Kept Untouched (`3`):** `JUNO` (Gym 9), `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A Act I–II (`6`):** `LARCH, TAMSIN` (Gym 2), `DORIAN` (Gym 1), `HOLLIS, MARISOL` (Gym 3), `TOVE`.
  - **Wave B Act I–III Gyms (`6`):** `KAITO` (8), `ROOK` (4), `CORVIN` (6), `BRANN` (7), `ANJA` (10), `ILSA` (12).
  - **Wave C Act III–V Gyms (`6/6`):** `BASTIAN` (13), `YSOLDE` (14), `MAGNUS` (15, `100%` pure native), `NYX` (16), `CELESTINE` (17), `SIGRUN` (18, `99.73%` pure native).
  - **Wave D Batch 1 (`2/6` — Completing ALL 18/18 Gyms!):** **`SAHAR`** (Gym 5 · Ground · `100.0%` pure untouched native `0px` code-painted, `oy=-2` uniform mechanical mouth phase, `maxEdgeY=29.1`, `10/10 CLEAN_PASS`), **`ODESSA`** (Gym 11 · Flying · `99.72%` pure native `0px` interior diff, antique brass goggles + 1px brow scar notch, `maxEdgeY=56.7`, `9.6/10 CLEAN_PASS`).
- **REVIEW 94 External Feedback v3 Upgrades (`gemini_recommends/2026-12-31_external-feedback-v3/`):**
  - **Hard Wiring-First Cap Enacted:** Zero new unwired multi-chapter scriptbooks added to Claude's queue until **Wave 1 (`PF-77`) & Wave 2 (`PF-78`)** are wired & playtested.
  - **Hard Zero-Drift Red Gate:** `gemini_brain/scripts/check_brain.py --check` hard-fails if `v8_spec.py --theirs > 0`. Upgraded `PF-77/78/79`, `PF-57` Blind Voice Audit, and `PF-80` (`TOVE` wiring) logged for Claude.
- **`prismfall` `gh-pages`:** Live **34/34 Cast Original Portrait v3.2 (All 18/18 Gyms) + 84 OW Studio** (`overworld-redos.html`, 34-face Greyscale Audit) + Kanban (`kanban.html`).

## Active Milestone
- **Original Portraits v3.2 — `34 / 34` Live (ALL 18 / 18 GYM LEADERS 100% COMPLETE!) on `origin/main`, `prismfall-play`, & Studio!**
- **Auto-Scheduled Post-NB3-Cooldown (`13:35 PST` / `21:35 UTC`, trigger `5890c5ea`):**
  - **Wave D Remaining (`4`):** `HROTHGAR`, `AURELIUS`, `KAEL` (`PF-24` missing base PNG), `YRSA` (`PF-24` missing base PNG).
  - **Wave E Unseen Quorum (`5`):** `CALISTA, DAX, LYRA, ROWE, SOREN` → **Wave F (`6`):** `PLAYER_A..F`.
- **Battleback/QA lane (separate trigger `2e252d87`):** `PF-63` (Altar Floor 3-stage battleback) + `PF-75a` (`field_starlight_hd.png` NanoBanana sky cleanup).
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; Wave 1 (`PF-77`) → Wave 2 (`PF-78`) → Wave 3 (`PF-79`) + `PF-80` ready.

## Exact Technical State
- **Permanent 2026-12-27/31 Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.2):**
  1. **Hard Wiring-First Cap (2026-12-31):** Zero new unwired multi-chapter story scriptbooks queued onto Claude until Wave 1 (`PF-77`) & Wave 2 (`PF-78`) are wired & playtested.
  2. **Zero Code-Generated Pixel Art Law (2026-12-31):** ONLY NanoBanana (`generate_image`) may create/edit interior art pixels (`interior_diff_px == 0` mechanically enforced; `<= 5px` exterior chroma-key wire hygiene only; `dup_rows/cols == 0` on `quant_only_48` directly!).
  3. **Portrait v3.2 Mechanical Gates:** `top0 <= 32/48`, `#000000` eye-lash span `17–23px`, accurate chin-outline `chinY <= 40`, `maxEdgeLum < 75` (skin-outline anchor `Y < 66`), eye-box dark-pupil **`Y < 42 → #000000`**, uniform sub-pixel phase sweep **`oy ∈ [-3..+1]`** (prevents half-cell mouth doubling!), `0` lower-lid sclera spikes, `64×64` pre-crop fill `>= 60.5%`, and Greyscale Inner-Face Same-Face Gate.
  4. **Hard `v8_spec` Red Gate:** `check_brain.py --check` hard-fails on `v8_spec.py --theirs > 0` across `repo` and `pf_wt`.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `v8_spec.py --check` & `--theirs` (`0`/`0`), `endings_v7_audit.py --check` OK, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Auto-Resumes `2026-12-31T13:35:00-08:00` via `5890c5ea`)
1. **Wave D Finale (`HROTHGAR, AURELIUS, KAEL, YRSA`)** → **Wave E Quorum (`CALISTA, DAX, LYRA, ROWE, SOREN`)** → **Wave F (`PLAYER_A..F`)** — base neutral portraits first!
2. **Direct Art / Bug Deliverables (separate chat):** `PF-63` + `PF-75a`; unpark `PF-52` ONLY after `PF-77`/`PF-78` are wired & playtested.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
