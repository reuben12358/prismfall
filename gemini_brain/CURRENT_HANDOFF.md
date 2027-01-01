# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-31 (**Original Portraits v3.2.1 `37/37` Live — ALL 18/18 GYM LEADERS + BOTH RULERS `HROTHGAR`/`AURELIUS` + WAVE E #1 `CALISTA`!**: +`AURELIUS` `99.96%` pure native `9.7/10 CLEAN_PASS` [11 stale `AURELIUS_*.png` exprs purged] + `CALISTA` `100.0%` pure untouched native `10/10 CLEAN_PASS` [`37-CAST HOLISTIC_CLEAN_PASS`]; **REVIEW 94** + **`PF-70` DONE** + **`VS_JUNO.png` locked**)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, active **`PF-76` hand-drawn maps**), Gemini's **REVIEW 92–94** (`PF-77/78/79`), **`PF-70` DONE** (`1a0df016`), **`VS_JUNO.png` locked** (`f8e397d1`), **14/14 Main Cast (`4e474dba` + `709cac1f`)**, **Wave A (`6/6`)**, **Wave B (`6/6`, `244955c3`)**, **Wave C (`6/6`, `49b17bef`)**, **Wave D (`4/6`: `SAHAR`, `ODESSA` [`9966f32b` — ALL 18/18 Gyms!], `HROTHGAR` [`59f883d3`], `AURELIUS` [`99.96%` pure native, 11 stale exprs purged])**, and **Wave E Quorum (`1/5`: `CALISTA` [`100.0%` pure untouched native, `10/10 CLEAN_PASS`])**.
- **Completed Original Portraits v3.2.1 (`37 / 37 HOLISTIC_CLEAN_PASS` — Zero Reskins · Zero Same-Face · Zero Mixels · Zero Code-Painted Interior Art):**
  - **Kept Untouched (`3`):** `JUNO` (Gym 9), `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A Act I–II (`6`):** `LARCH, TAMSIN` (Gym 2), `DORIAN` (Gym 1), `HOLLIS, MARISOL` (Gym 3), `TOVE`.
  - **Wave B Act I–III Gyms (`6`):** `KAITO` (8), `ROOK` (4), `CORVIN` (6), `BRANN` (7), `ANJA` (10), `ILSA` (12).
  - **Wave C Act III–V Gyms (`6/6`):** `BASTIAN` (13), `YSOLDE` (14), `MAGNUS` (15, `100%` pure native), `NYX` (16), `CELESTINE` (17), `SIGRUN` (18, `99.73%` pure native).
  - **Wave D Gyms & Rulers (`4/6` Live):** `SAHAR` (Gym 5 · `100%`), `ODESSA` (Gym 11 · `99.72%`), `HROTHGAR` (Ashkaar Dominar · `100%`), **`AURELIUS`** (Gilded King · `99.96%` pure native `0px` interior diff, `ZERO EYE_ROIS`, `cheekW=23`, `eyeSpan=21`, `maxStd=1.54`, `5` bilateral `#fff` sclera + raw `#000` pupils, `maxEdgeLum=0.0`, `9.7/10 CLEAN_PASS`).
  - **Wave E Unseen Quorum (`1/5` Live):** **`CALISTA`** (Rogue Plate-Alchemist · `100.0%` pure untouched native `0px` diff, `ZERO EYE_ROIS`, `maxStd=3.40`, raw `#000` pupils `Y<=2.0`, `7` `#fff` sclera, `maxEdgeLum=54.1`, max female NCC `+0.4627`, `10/10 CLEAN_PASS`).
- **REVIEW 94 External Feedback v3 Upgrades (`gemini_recommends/2026-12-31_external-feedback-v3/`):**
  - **Hard Wiring-First Cap Enacted:** Zero new unwired multi-chapter scriptbooks added to Claude's queue until **Wave 1 (`PF-77`) & Wave 2 (`PF-78`)** are wired & playtested.
  - **Hard Zero-Drift Red Gate:** `gemini_brain/scripts/check_brain.py --check` hard-fails if `v8_spec.py --theirs > 0`. Upgraded `PF-77/78/79`, `PF-57` Blind Voice Audit, and `PF-80` (`TOVE` wiring) logged for Claude.
- **`prismfall` `gh-pages`:** Live **37/37 Cast Original Portrait v3.2.1 + 84 OW Studio** (`overworld-redos.html`, 37-face Greyscale Audit, `Wave E Quorum` tab) + Kanban (`kanban.html`).

## Active Milestone
- **Original Portraits v3.2.1 — `37 / 37` Live (ALL 18/18 Gyms + Both Rulers + Calista) on `origin/main`, `prismfall-play`, & Studio!**
- **In Active Solo Crafting (`<= 2` concurrent):** Wave E #2 **`DAX`** + Wave E #3 **`LYRA` (Envoy Mireya)**.
- **Remaining Cast Queue:** Wave E #4–5 **`ROWE` (Arch-Auditor Falk)**, **`SOREN` (Envoy Kellen)** → Wave F Protagonists **`PLAYER_A..F`** (`6`, purging 11 stale exprs each) → Wave D2 Missing Base PNGs **`KAEL`**, **`YRSA`** (`PF-24`), + **`HARU`** (Fernveil Chief).
- **Battleback/QA lane (separate chat):** `PF-63` (Altar Floor 3-stage battleback) + `PF-75a` (`field_starlight_hd.png` NanoBanana sky cleanup).
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; Wave 1 (`PF-77`) → Wave 2 (`PF-78`) → Wave 3 (`PF-79`) + `PF-80` ready.

## Exact Technical State
- **Permanent 2026-12-27/31 Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.2.1):**
  1. **Hard Wiring-First Cap (2026-12-31):** Zero new unwired multi-chapter story scriptbooks queued onto Claude until Wave 1 (`PF-77`) & Wave 2 (`PF-78`) are wired & playtested.
  2. **Zero Code-Generated Pixel Art Law & Coordinate-Free Global Quantization (v3.2.1):** ONLY NanoBanana (`generate_image`) creates/edits interior art (`interior_diff_px == 0` verified directly against **pure coordinate-free global `nearest_perceptual`** — **ZERO `EYE_ROIS` or region-gated color overrides!**; `<= 5px` exterior chroma-key wire hygiene only; `dup_rows/cols == 0` on `quant_only_48`).
  3. **Portrait v3.2.1 Mechanical Gates:** `top0 <= 32/48`, `cheekW >= 21px` (`22–28px`), `#000000` eye-lash span `17–23px`, accurate chin-outline `chinY <= 40`, `maxEdgeLum < 75` (skin-outline anchor `Y < 66`), uniform sub-pixel phase sweep `oy ∈ [-3..+1]`, **`64×64` pre-crop fill `>= 60.5%`**, **Bilateral Eye-Pupil & Lower-Iris Alignment Gate** (`L_lashY == R_lashY`, bilateral raw `#000000` pupils `Y <= 20`, bilateral `#ffffff` sclera `>= 4` total, `L_botIrisY == R_botIrisY == scleraY`, `0` iris overhang, `0` sclera spikes, eye-cell `maxStd <= 15`), and Greyscale Inner-Face Same-Face Gate.
  4. **Hard `v8_spec` Red Gate:** `check_brain.py --check` hard-fails on `v8_spec.py --theirs > 0` across `repo` and `pf_wt`.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `v8_spec.py --check` & `--theirs` (`0`/`0`), `endings_v7_audit.py --check` OK, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone
1. **Finish Wave E Quorum (`DAX, LYRA [Mireya], ROWE [Falk], SOREN [Kellen]`)** → **Wave F (`PLAYER_A..F`)** → **Wave D2 (`KAEL, YRSA, HARU`)** — base neutral portraits first, auto-scheduling on any NB3 cooldown!
2. **Direct Art / Bug Deliverables (separate chat):** `PF-63` + `PF-75a`; unpark `PF-52` ONLY after `PF-77`/`PF-78` are wired & playtested.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
