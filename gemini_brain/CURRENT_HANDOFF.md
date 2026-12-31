# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-31 (**Original Portraits v3.2.1 `35/35` Live — ALL 18/18 GYM LEADERS + DOMINAR HROTHGAR!**: +`HROTHGAR` `100.0%` pure untouched native `10/10 CLEAN_PASS` [`35-CAST HOLISTIC_CLEAN_PASS`, 11 stale `HROTHGAR_*.png` exprs purged]; **REVIEW 94** + **`PF-70` DONE** + **`VS_JUNO.png` locked**)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, active **`PF-76` hand-drawn maps**), Gemini's **REVIEW 92–94** (`PF-77/78/79`), **`PF-70` DONE** (`1a0df016`), **`VS_JUNO.png` locked** (`f8e397d1`), **14/14 Main Cast (`4e474dba` + `709cac1f`)**, **Wave A (`6/6`)**, **Wave B (`6/6`, `244955c3`)**, **Wave C (`6/6`, `49b17bef`)**, and **Wave D (`3/6`: `SAHAR`, `ODESSA` [`9966f32b` — ALL 18/18 Gyms!], `HROTHGAR` [`100.0%` pure untouched native `0px` diff, `35-CAST HOLISTIC_CLEAN_PASS`, 11 stale clone exprs purged])**.
- **Completed Original Portraits v3.2.1 (`35 / 35 HOLISTIC_CLEAN_PASS` — ALL 18/18 GYM LEADERS + HROTHGAR · Zero Reskins · Zero Same-Face · Zero Mixels · Zero Code-Painted Interior Art):**
  - **Kept Untouched (`3`):** `JUNO` (Gym 9), `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A Act I–II (`6`):** `LARCH, TAMSIN` (Gym 2), `DORIAN` (Gym 1), `HOLLIS, MARISOL` (Gym 3), `TOVE`.
  - **Wave B Act I–III Gyms (`6`):** `KAITO` (8), `ROOK` (4), `CORVIN` (6), `BRANN` (7), `ANJA` (10), `ILSA` (12).
  - **Wave C Act III–V Gyms (`6/6`):** `BASTIAN` (13), `YSOLDE` (14), `MAGNUS` (15, `100%` pure native), `NYX` (16), `CELESTINE` (17), `SIGRUN` (18, `99.73%` pure native).
  - **Wave D (`3/6` Live):** **`SAHAR`** (Gym 5 · `100.0%` pure native), **`ODESSA`** (Gym 11 · `99.72%` pure native), **`HROTHGAR`** (Ashkaar Dominar · `100.0%` pure untouched native `0px` diff, bilateral level `#000000` pupils `Y<=4.2` + `y=14..16` amber hawk glare echoing daughter `SIGRUN`, `maxEdgeY=17.0`, `10/10 CLEAN_PASS`).
- **REVIEW 94 External Feedback v3 Upgrades (`gemini_recommends/2026-12-31_external-feedback-v3/`):**
  - **Hard Wiring-First Cap Enacted:** Zero new unwired multi-chapter scriptbooks added to Claude's queue until **Wave 1 (`PF-77`) & Wave 2 (`PF-78`)** are wired & playtested.
  - **Hard Zero-Drift Red Gate:** `gemini_brain/scripts/check_brain.py --check` hard-fails if `v8_spec.py --theirs > 0`. Upgraded `PF-77/78/79`, `PF-57` Blind Voice Audit, and `PF-80` (`TOVE` wiring) logged for Claude.
- **`prismfall` `gh-pages`:** Live **35/35 Cast Original Portrait v3.2.1 (All 18/18 Gyms + Hrothgar) + 84 OW Studio** (`overworld-redos.html`, 35-face Greyscale Audit) + Kanban (`kanban.html`).

## Active Milestone
- **Original Portraits v3.2.1 — `35 / 35` Live (ALL 18/18 Gyms + Dominar Hrothgar) on `origin/main`, `prismfall-play`, & Studio!**
- **Auto-Scheduled Post-NB3-Cooldown (`18:38 PST` / `2027-01-01T02:38Z`, 1 polish shot each for `AURELIUS` & `CALISTA`!):**
  - **Prepped Ready on Disk:** **`AURELIUS`** (`aurelius_p2_i_1798755836561.jpg` solved `64×64` exact grid, `maxStd<=1.9`, 5 `#fff` sclera px, raw `#000` pupils `Y=17`, `cheekW=22`, `eyeSpan=20`, `maxEdge=18.1` — 1 surgical 4–5px crown-compaction polish away from `10/10`) + **`CALISTA`** (`calista_c4_1024.jpg` `64×64`, `62.45%` fill, wicked alchemist smirk, low female NCC `+0.4765` — 1 polish shot away for pitch-black `#000000` pupils & 5px tighter crown-to-clasp framing).
  - **Remaining Cast Queue:** **Wave E Quorum (`DAX`, `LYRA` [Mireya], `ROWE` [Falk], `SOREN` [Kellen])** → **Wave F Protagonists (`PLAYER_A..F`)** → **Wave D2 Missing Base PNGs (`KAEL`, `YRSA` per `PF-24`, + `HARU` Fernveil Chief)**.
- **Battleback/QA lane (separate trigger):** `PF-63` (Altar Floor 3-stage battleback) + `PF-75a` (`field_starlight_hd.png` NanoBanana sky cleanup).
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; Wave 1 (`PF-77`) → Wave 2 (`PF-78`) → Wave 3 (`PF-79`) + `PF-80` ready.

## Exact Technical State
- **Permanent 2026-12-27/31 Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.2.1):**
  1. **Hard Wiring-First Cap (2026-12-31):** Zero new unwired multi-chapter story scriptbooks queued onto Claude until Wave 1 (`PF-77`) & Wave 2 (`PF-78`) are wired & playtested.
  2. **Zero Code-Generated Pixel Art Law & Coordinate-Free Global Quantization (v3.2.1):** ONLY NanoBanana (`generate_image`) creates/edits interior art (`interior_diff_px == 0` verified directly against **pure coordinate-free global `nearest_perceptual`** — **ZERO `EYE_ROIS` or region-gated color overrides!**; `<= 5px` exterior chroma-key wire hygiene only; `dup_rows/cols == 0` on `quant_only_48`).
  3. **Portrait v3.2.1 Mechanical Gates:** `top0 <= 32/48`, `cheekW >= 21px` (`22–28px`), `#000000` eye-lash span `17–23px`, accurate chin-outline `chinY <= 40`, `maxEdgeLum < 75` (skin-outline anchor `Y < 66`), uniform sub-pixel phase sweep `oy ∈ [-3..+1]`, **`64×64` pre-crop fill `>= 60.5%`**, **Bilateral Eye-Pupil & Lower-Iris Alignment Gate** (`L_lashY == R_lashY`, bilateral raw `#000000` pupils `Y <= 20`, bilateral `#ffffff` sclera `>= 4` total, `L_botIrisY == R_botIrisY == scleraY`, `0` iris overhang, `0` sclera spikes, eye-cell homogeneity `maxStd <= 15`), and Greyscale Inner-Face Same-Face Gate.
  4. **Hard `v8_spec` Red Gate:** `check_brain.py --check` hard-fails on `v8_spec.py --theirs > 0` across `repo` and `pf_wt`.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `v8_spec.py --check` & `--theirs` (`0`/`0`), `endings_v7_audit.py --check` OK, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Auto-Resumes `2026-12-31T18:38:00-08:00`)
1. **Finish `AURELIUS` (`p2_i -> p2_k`) + `CALISTA` (`c4 -> c5`)** → audit & deploy (`37/37` Live!) → **Wave E Quorum (`DAX, LYRA [Mireya], ROWE [Falk], SOREN [Kellen]`)** → **Wave F (`PLAYER_A..F`)** → **Wave D2 (`KAEL, YRSA, HARU`)** — base neutral portraits first!
2. **Direct Art / Bug Deliverables (separate chat):** `PF-63` + `PF-75a`; unpark `PF-52` ONLY after `PF-77`/`PF-78` are wired & playtested.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
