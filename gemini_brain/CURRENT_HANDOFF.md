# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-31 (**Original Portraits v3.1 `32/32` Live — WAVE C 100% COMPLETE**: +`MAGNUS` `100.0%` pure untouched native + `SIGRUN` `99.73%` pure native [`32-CAST HOLISTIC_CLEAN_PASS`, 22 stale exprs purged]; **REVIEW 94** + **`PF-70` DONE** + **`VS_JUNO.png` locked**)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, active **`PF-76` hand-drawn maps**), Gemini's **REVIEW 92–94** (`PF-77/78/79`), **`PF-70` DONE** (`1a0df016`), **`VS_JUNO.png` locked** (`f8e397d1`), **14/14 Main Cast (`4e474dba` + `709cac1f`)**, **Wave A (`6/6`)**, **Wave B (`6/6`, `244955c3`)**, and **Wave C 100% Complete (`6/6` Act III–V Gyms: `BASTIAN, YSOLDE, NYX, CELESTINE` [`8f272855`] + `MAGNUS, SIGRUN` — 6/6 10/10 `CLEAN_PASS`, `32-CAST HOLISTIC_CLEAN_PASS`, 66 stale clone exprs purged)**.
- **Completed Original Portraits v3.1 (`32 / 32 HOLISTIC_CLEAN_PASS` — Zero Reskins, Zero Same-Face, Zero Mixels, Zero Sclera Spikes, Zero Code-Painted Interior Art):**
  - **Kept Untouched (`3`):** `JUNO`, `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A Act I–II Complete (`6`):** `LARCH, TAMSIN, DORIAN, HOLLIS, MARISOL, TOVE`.
  - **Wave B Act I–III Gyms Complete (`6`):** `KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA`.
  - **Wave C Act III–V Gyms Complete (`6/6`):** `BASTIAN` (`99.83%`), `YSOLDE` (`98.51%`, `maxEdgeY=17.2`), `NYX` (`97.50%`, `maxEdgeY=33.2`), `CELESTINE` (`98.09%`, `maxEdgeY=75.2`), **`MAGNUS`** (`100.0%` pure untouched native `0px` diff, piercing `#000000` pupils, native brass cravat pin `y=45..46`, `lashSpan=19px`, `maxEdgeY=64.2`), **`SIGRUN`** (`99.73%` pure native, `0px` interior diff, native beveled gold medallion, `fill=80.30%`, `chinY=33`, `maxEdgeY=19.4`).
- **REVIEW 94 External Feedback v3 Upgrades (`gemini_recommends/2026-12-31_external-feedback-v3/`):**
  - **Hard Wiring-First Cap Enacted:** Zero new unwired multi-chapter scriptbooks added to Claude's queue until **Wave 1 (`PF-77`) & Wave 2 (`PF-78`)** are wired & playtested.
  - **Hard Zero-Drift Red Gate:** `gemini_brain/scripts/check_brain.py --check` hard-fails if `v8_spec.py --theirs > 0`. Upgraded `PF-77/78/79`, `PF-57` Blind Voice Audit, and `PF-80` (`TOVE` wiring) logged for Claude.
- **`prismfall` `gh-pages`:** Live **32/32 Cast Original Portrait v3.1 + 84 OW Studio** (`overworld-redos.html`, 32-face Greyscale Audit) + Kanban (`kanban.html`).

## Active Milestone
- **Original Portraits v3.1 — `32 / 32` Live (Main 14 + Wave A 6 + Wave B 6 + Wave C 6/6 COMPLETE) on `origin/main`, `prismfall-play`, & Studio; Wave D (`SAHAR, ODESSA` active now) rolling immediately!**
- **Remaining Active Reboot Rev 2.1 Base Portraits:**
  - **Wave D (`6`):** **`SAHAR`** (in progress), **`ODESSA`** (in progress), `HROTHGAR`, `AURELIUS`, `KAEL` (`PF-24`), `YRSA` (`PF-24`).
  - **Wave E Unseen Quorum (`5`):** `CALISTA, DAX, LYRA, ROWE, SOREN` → **Wave F (`6`):** `PLAYER_A..F`.
- **Battleback/QA lane (separate trigger `2e252d87`):** `PF-63` (Altar Floor 3-stage battleback) + `PF-75a` (`field_starlight_hd.png` NanoBanana sky cleanup).
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; Wave 1 (`PF-77`) → Wave 2 (`PF-78`) → Wave 3 (`PF-79`) + `PF-80` ready.

## Exact Technical State
- **Permanent 2026-12-27/31 Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.1+):**
  1. **Hard Wiring-First Cap (2026-12-31):** Zero new unwired multi-chapter story scriptbooks queued onto Claude until Wave 1 (`PF-77`) & Wave 2 (`PF-78`) are wired & playtested.
  2. **Zero Code-Generated Pixel Art Law (2026-12-31):** ONLY NanoBanana (`generate_image`) may create/edit/clean up interior art pixels (`interior_diff_px == 0` mechanically enforced; `<= 5px` exterior chroma-key wire hygiene only; `dup_rows/cols == 0` on `quant_only_48` directly!).
  3. **Portrait v3.1+ Gates:** `top0 <= 32/48`, `#000000` eye-lash span `17–23px`, accurate `chinY <= 40` (chin outline, not neck bottom), `maxEdgeLum < 75` (skin-outline anchor `Y < 66`), eye-box dark-pupil threshold **`Y < 42 → #000000`**, `0` lower-lid sclera spikes, `64×64` pre-crop fill `>= 60.5%` (`y40 >= 32px, y48 >= 42px`), and Greyscale Inner-Face Same-Face Gate.
  4. **Hard `v8_spec` Red Gate:** `check_brain.py --check` hard-fails on `v8_spec.py --theirs > 0` across `repo` and `pf_wt`.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `v8_spec.py --check` & `--theirs` (`0`/`0`), `endings_v7_audit.py --check` OK, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone
1. **Wave D (`SAHAR, ODESSA, HROTHGAR, AURELIUS, KAEL, YRSA`)** → **Wave E Quorum (`CALISTA, DAX, LYRA, ROWE, SOREN`)** → **Wave F (`PLAYER_A..F`)** — base neutral portraits first, auto-scheduling `create_trigger` (`retry_after + 8m`) whenever NB3 hits cooldown!
2. **Direct Art / Bug Deliverables (separate trigger):** `PF-63` + `PF-75a`; unpark `PF-52` ONLY after `PF-77`/`PF-78` are wired & playtested.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
