# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-31 (**Original Portraits v3.2.2: `35/35` Pushed Live @ `59f883d3` + `4` Newly Critic-Passed Committed Locally in `/home/antigravity/pf_wt` [`AURELIUS` `99.96%`, `CALISTA` `100%`, `DAX` `100%`, `LYRA` `100%` -> `39/39 HOLISTIC_CLEAN_PASS`!]**; **REVIEW 94** + **`PF-70` DONE** + **`VS_JUNO.png` locked**)
- **`prismfall` `origin/main` (pushed live):** `59f883d3` (**35/35 Cast**: ALL 18/18 Gym Leaders + Dominar `HROTHGAR`, `prismfall-play` @ `6247761`, Studio `gh-pages` @ `6a9977b1`).
- **Staged Locally in `/home/antigravity/pf_wt` (Verified `CLEAN_PASS` + `39-CAST HOLISTIC_CLEAN_PASS`, ready to push — scheduled run `git push` returned HTTP 403):**
  - **`AURELIUS`** (Gilded King · `99.96%` pure native `0px` interior diff, `ZERO EYE_ROIS`, `cheekW=23`, `eyeSpan=21`, `maxStd=1.54`, `5` `#fff` sclera + raw `#000` pupils, `maxEdgeLum=0.0`, `9.7/10 CLEAN_PASS`; 11 stale `AURELIUS_*.png` exprs purged).
  - **`CALISTA`** (Wave E #1 Quorum · `100.0%` pure untouched native `0px` diff, `ZERO EYE_ROIS`, `maxStd=3.40`, raw `#000` pupils `Y<=2.0`, `7` `#fff` sclera, `maxEdgeLum=54.1`, max female NCC `+0.4627`, `10/10 CLEAN_PASS`).
  - **`DAX`** (Wave E #2 Quorum · `100.0%` pure untouched native `0px` diff, `ZERO EYE_ROIS`, `maxStd=2.02`, raw `#000` pupils `Y<=1.0`, `6` `#fff` sclera, `cheekW=24`, fearless toothy grin, `maxEdgeLum=50.3`, `9.7/10 CLEAN_PASS`).
  - **`LYRA`** (Wave E #3 Envoy Mireya · `100.0%` pure untouched native `0px` diff, `ZERO EYE_ROIS`, `pre_crop_fill=62.43%`, `chinY=37`, `neck_h=4px`, `lash_ratio=1.60x`, `wht_ratio=1.67x`, `zebra_px=0`, `YSOLDE` NCC `+0.488/+0.513`, `maxEdgeLum=26.2`, `10/10 CLEAN_PASS` + `39-CAST HOLISTIC_CLEAN_PASS`).
- **Completed Original Portraits v3.2.2 (`39 / 39 HOLISTIC_CLEAN_PASS` — Zero Reskins · Zero Same-Face · Zero Mixels · Zero Code-Painted Interior Art):**
  - **Kept Untouched (`3`):** `JUNO` (Gym 9), `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A (`6`):** `LARCH, TAMSIN (2), DORIAN (1), HOLLIS, MARISOL (3), TOVE` · **Wave B (`6`):** `KAITO (8), ROOK (4), CORVIN (6), BRANN (7), ANJA (10), ILSA (12)`.
  - **Wave C (`6/6`):** `BASTIAN (13), YSOLDE (14), MAGNUS (15), NYX (16), CELESTINE (17), SIGRUN (18)`.
  - **Wave D (`4/6`):** `SAHAR (5), ODESSA (11), HROTHGAR` (live) + `AURELIUS` (local) · **Wave E Quorum (`3/5`):** `CALISTA, DAX, LYRA` (local).
- **REVIEW 94 External Feedback v3 Upgrades (`gemini_recommends/2026-12-31_external-feedback-v3/`):**
  - **Hard Wiring-First Cap Enacted:** Zero new unwired multi-chapter scriptbooks added to Claude's queue until **Wave 1 (`PF-77`) & Wave 2 (`PF-78`)** are wired & playtested.
  - **Hard Zero-Drift Red Gate:** `gemini_brain/scripts/check_brain.py --check` hard-fails if `v8_spec.py --theirs > 0`. Upgraded `PF-77/78/79`, `PF-57`, and `PF-80` (`TOVE` wiring) logged for Claude.

## Active Milestone
- **Original Portraits v3.2.2 — `39 / 39` Verified (`35` Live + `4` Locally Committed in `pf_wt` ready to push)!**
- **Auto-Scheduled Post-NB3-Cooldown (`23:35 PST` / `2027-01-01T07:35Z`):**
  - **Wave E Finale (`2/5` left):** **`ROWE` (Arch-Auditor Falk Pass 2)** — prepped `/tmp/portraits_v3/rowe/ref_card_rowe.png` + `rowe_c10_p5` S-tier style master (only needs `1.15×` head `headW@eye=35–36px`, `crown→chin=38–39px`, high broad collar `y=43..63` for `raw64>=68%`, `top0 16–28`, `chinY 36–40`!) + **`SOREN` (Envoy Kellen)** — completing ALL 5/5 Unseen Quorum!
  - **Next Queues:** **Wave F Protagonists (`6`: `PLAYER_A..F`, purging 11 stale exprs each)** → **Wave D2 Missing Base PNGs (`3`: `KAEL`, `YRSA` per `PF-24`, + `HARU` Fernveil Chief)**.
- **Battleback/QA lane (separate chat):** `PF-63` + `PF-75a` · **Claude's lane:** `PF-76` hand-drawn maps; `PF-77/78/79/80` ready.

## Exact Technical State
- **Permanent 2026-12-27/31 Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.2.2):**
  1. **Hard Wiring-First Cap (2026-12-31):** Zero new unwired multi-chapter story scriptbooks queued onto Claude until `PF-77` & `PF-78` are wired & playtested.
  2. **Zero Code-Generated Interior Art & Coordinate-Free Global Quantization (v3.2.2):** `interior_diff_px == 0` verified directly against pure global `nearest_perceptual` (**ZERO `EYE_ROIS`!**); `exterior_diff_px <= 5` (`0` target); `dup_rows/cols == 0` on `quant_only_48`.
  3. **Portrait v3.2.2 Mechanical Gates:** `raw64_fill >= 64%`, `top0 <= 32` (`16–28` ideal), `35 <= chinY <= 40` (`neck_h <= 5px`), `17 <= lashY <= 23`, `cheekW >= 21px`, `eyeSpan 17–23px`, `maxEdgeLum < 75` (`skinOutline < 66`), `oy ∈ [-3..+1]` sweep, **Bilateral Eye Symmetry & Anti-Zebra Gate** (`L_lashY == R_lashY`, `lash_ratio <= 1.75x`, bilateral raw `#000` pupils `Y <= 20`, bilateral `#fff` sclera `>= 4`, `wht_ratio <= 2.50x`, `zebra_px == 0`, `L_botIrisY == R_botIrisY == scleraY`, `0` overhang/spikes, `maxStd <= 15`), and Greyscale Same-Face (`fixed <= 0.55`, `sliding <= 0.65`, check H-flip too!).
  4. **Hard `v8_spec` Red Gate:** `check_brain.py --check` hard-fails on `v8_spec.py --theirs > 0`.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `v8_spec.py` (`0`/`0`), `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Auto-Resumes `2026-12-31T23:35:00-08:00`)
1. Push stacked verified `pf_wt` commits (`AURELIUS, CALISTA, DAX, LYRA`) + sync `prismfall-play` & Studio if GitHub writes succeed, then complete **`ROWE` Pass 2 + `SOREN`** (ALL 5/5 Quorum!) → **Wave F (`PLAYER_A..F`)** → **Wave D2 (`KAEL, YRSA, HARU`)**.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
