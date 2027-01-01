# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2027-01-01 (**Original Portraits v3.2.3 `43/43` COMPLETE — ALL 18/18 GYM LEADERS + BOTH RULERS + ALL 5/5 UNSEEN QUORUM + `PLAYER_A` (`9.9/10`) + `PLAYER_B` (`10/10`)!**: +`ROWE` `100%` `9.8/10`, `SOREN` `99.96%` `10/10`, `PLAYER_A` `100%` `9.9/10`, `PLAYER_B` `100%` `10/10` [`43-CAST HOLISTIC_CLEAN_PASS`, 22 stale `PLAYER_A/B_*.png` exprs purged]; **REVIEW 94** + **`PF-70` DONE** + **`VS_JUNO.png` locked**)
- **`prismfall` `origin/main`:** Built atop `4ad082ff` (`39/39` live) + `ROWE` (`3c45239e`), `SOREN` (`ace8e614` — ALL 5/5 Unseen Quorum!), `PLAYER_A` (`89bf4644`), and `PLAYER_B` (`10/10`, 11 stale exprs purged).
- **Completed Original Portraits v3.2.3 (`43 / 43 HOLISTIC_CLEAN_PASS` — Zero Reskins · Zero Same-Face · Zero Mixels · Zero Code-Painted Interior Art · Zero Guide Laundering):**
  - **Kept Untouched (`3`):** `JUNO` (Gym 9), `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A (`6`):** `LARCH, TAMSIN (2), DORIAN (1), HOLLIS, MARISOL (3), TOVE` · **Wave B (`6`):** `KAITO (8), ROOK (4), CORVIN (6), BRANN (7), ANJA (10), ILSA (12)`.
  - **Wave C (`6/6`):** `BASTIAN (13), YSOLDE (14), MAGNUS (15), NYX (16), CELESTINE (17), SIGRUN (18)`.
  - **Wave D Gyms & Rulers (`4/6`):** `SAHAR (5), ODESSA (11), HROTHGAR` (`100%`), `AURELIUS` (`99.96%`).
  - **Wave E Unseen Quorum (`5/5` COMPLETE!):** `CALISTA` (`100%`, `10/10`), `DAX` (`100%`, `9.7/10`), `LYRA` (Mireya · `100%`, `10/10`), `ROWE` (Falk · `100%`, `9.8/10`), `SOREN` (Kellen · `99.96%`, `10/10`).
  - **Wave F Playable Protagonists (`2/6`):** **`PLAYER_A`** (Cobalt Jacket · `100%` pure native, **`9.9/10 CLEAN_PASS`**), **`PLAYER_B`** (Coral Sailor Collar · `100%` pure organic native `0px` diff, `ZERO` Python guides, `9/8px` amber-gold irises, `21px` crisp thin lashes, continuous `6px` smile, `maxEdgeLum=38.7`, max female NCC `+0.409/+0.469/+0.476`, **`10/10 CLEAN_PASS`**; 11 stale exprs purged).
- **REVIEW 94 External Feedback v3 Upgrades (`gemini_recommends/2026-12-31_external-feedback-v3/`):**
  - **Hard Wiring-First Cap:** Zero new unwired multi-chapter scriptbooks added to Claude's queue until **Wave 1 (`PF-77`) & Wave 2 (`PF-78`)** are wired & playtested.
  - **Hard Zero-Drift Red Gate:** `check_brain.py --check` hard-fails if `v8_spec.py --theirs > 0`. Upgraded `PF-77/78/79`, `PF-57`, and `PF-80` (`TOVE` wiring) logged for Claude.

## Active Milestone
- **Original Portraits v3.2.3 — `43 / 43` Verified (ALL 18/18 Gyms + Both Rulers + ALL 5/5 Quorum + `PLAYER_A` & `PLAYER_B`!)**
- **In Active Solo Crafting (`<= 2` concurrent):** **Wave F Protagonists (`PLAYER_C` Pass 2 [deep-teal beret, `3/4-LEFT`, pure NB3] + `PLAYER_D` [crimson track jacket] active now; next `PLAYER_E, PLAYER_F`, purging 11 stale exprs each!)**.
- **Final Queue After Wave F:** **Wave D2 Missing Base PNGs (`3`: `KAEL`, `YRSA` per `PF-24`, + `HARU` Fernveil Chief)**.
- **Battleback/QA lane (separate chat):** `PF-63` + `PF-75a` · **Claude's lane:** `PF-76` hand-drawn maps; `PF-77/78/79/80` ready.

## Exact Technical State
- **Permanent 2026-12-27/31/2027-01-01 Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.2.3):**
  1. **Hard Wiring-First Cap:** Zero new unwired multi-chapter story scriptbooks queued onto Claude until `PF-77` & `PF-78` are wired & playtested.
  2. **Zero Code-Generated Interior Art, Coordinate-Free Global Quantization & ANTI-LAUNDERING BAN (v3.2.3):** ZERO post-gen `EYE_ROIS` / interior painting AND **ZERO pre-gen Python-painted `*_guide.png` intermediates** (`interior_diff_px == 0`, `exterior_diff_px <= 5`, `dup_rows/cols == 0` on `quant_only_48`).
  3. **Portrait v3.2.3 Mechanical Gates:** `raw64_fill >= 64%`, `top0 <= 32`, `35 <= chinY <= 40` (`neck_h <= 5px`), `17 <= lashY <= 23`, `cheekW >= 21px`, `eyeSpan 17–23px`, `maxEdgeLum < 75` (`skinOutline < 66`), `oy ∈ [-3..+1]` sweep, **Bilateral Eye Symmetry, Luminous-Iris Floor & Anti-Zebra Gate** (`L_lashY == R_lashY`, `lash_ratio <= 1.75x`, `colored_iris_L/R >= 7`, `blk/iris <= 1.35`, `eye_black_total <= 23`, bilateral raw `#000` pupils `Y <= 20`, bilateral `#fff` sclera `>= 4`, `wht_ratio <= 2.50x`, `zebra_px == 0`, `L_botIrisY == R_botIrisY == scleraY`, `0` overhang/spikes, `maxStd <= 15`, `mouth_gaps == 0`), and Greyscale Same-Face (`fixed <= 0.55`, `sliding unflipped & H-flipped <= 0.65`).
  4. **Hard `v8_spec` Red Gate:** `check_brain.py --check` hard-fails on `v8_spec.py --theirs > 0`.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `v8_spec.py` (`0`/`0`), `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone
1. Complete **Wave F (`PLAYER_C..F`)** → **Wave D2 (`KAEL, YRSA, HARU`)**, syncing all verified portraits live to `prismfall`, `prismfall-play`, and Studio (auto-scheduling on any NB3 cooldown)!
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
