# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2027-01-01 (**Original Portraits v3.2.3 `43/43` LIVE — ALL 18/18 GYM LEADERS + BOTH RULERS + ALL 5/5 UNSEEN QUORUM + `PLAYER_A` (`9.9/10`) + `PLAYER_B` (`10/10`)!**: +`ROWE` `100%` `9.8/10`, `SOREN` `99.96%` `10/10`, `PLAYER_A` `100%` `9.9/10`, `PLAYER_B` `100%` `10/10` [`43-CAST HOLISTIC_CLEAN_PASS`, 22 stale `PLAYER_A/B_*.png` exprs purged]; logged `PF-81` P2 Town Map `player_PLAYER_D.png` icon bug)
- **`prismfall` `origin/main`:** `79067d67` (**43/43 Cast Live!** ALL 18/18 Gyms, Both Rulers `HROTHGAR`/`AURELIUS`, ALL 5/5 Unseen Quorum `CALISTA`/`DAX`/`LYRA`/`ROWE`/`SOREN`, and Wave F `PLAYER_A`/`PLAYER_B`).
- **`prismfall-play` `origin/gh-pages`:** `b85b45c` (`sha c6821a486d6d5f52`, `40/40` updated portraits + `22` pruned stale `PLAYER_A/B_*.png` + `13/13` untouched controls SHA-256 round-trip verified; `JUNO/MILA/MINA` exprs & `demo-ch1/` untouched).
- **`prismfall` `origin/gh-pages` Studio:** Playwright 100% PASS **43/43 Cast + 84 OW Studio** (`overworld-redos.html`, `46`-portrait `1×` bar, `43`-face Greyscale Audit, `40` portrait cards + `84` OWs, `🆕 Wave F Protagonists (2)` & `✨ Wave E Quorum (5/5!)` tabs) + synced `kanban.html` (incl. `PF-81`).
- **Completed Original Portraits v3.2.3 (`43 / 43 HOLISTIC_CLEAN_PASS` — Zero Reskins · Zero Same-Face · Zero Mixels · Zero Code-Painted Interior Art · Zero Guide Laundering):**
  - **Kept Untouched (`3`):** `JUNO` (Gym 9), `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A (`6`):** `LARCH, TAMSIN (2), DORIAN (1), HOLLIS, MARISOL (3), TOVE` · **Wave B (`6`):** `KAITO (8), ROOK (4), CORVIN (6), BRANN (7), ANJA (10), ILSA (12)`.
  - **Wave C (`6/6`):** `BASTIAN (13), YSOLDE (14), MAGNUS (15), NYX (16), CELESTINE (17), SIGRUN (18)`.
  - **Wave D Gyms & Rulers (`4/6`):** `SAHAR (5), ODESSA (11), HROTHGAR` (`100%`), `AURELIUS` (`99.96%`).
  - **Wave E Unseen Quorum (`5/5` COMPLETE!):** `CALISTA` (`100%`, `10/10`), `DAX` (`100%`, `9.7/10`), `LYRA` (`100%`, `10/10`), `ROWE` (`100%`, `9.8/10`), `SOREN` (`99.96%`, `10/10`).
  - **Wave F Protagonists (`2/6`):** **`PLAYER_A`** (`100%`, `9.9/10`), **`PLAYER_B`** (`100%` pure organic NB3, `10/10`).
- **REVIEW 94 External Feedback v3 Upgrades (`gemini_recommends/2026-12-31_external-feedback-v3/`):**
  - **Hard Wiring-First Cap:** Zero new unwired multi-chapter scriptbooks queued onto Claude until `PF-77` & `PF-78` are wired & playtested.
  - **Hard Zero-Drift Red Gate:** `check_brain.py --check` hard-fails if `v8_spec.py --theirs > 0`.

## Active Milestone
- **Original Portraits v3.2.3 — `43 / 43` Live on `origin/main`, `prismfall-play`, & Studio (only `7` active cast left -> `50/50`!)**
- **Auto-Scheduled Post-NB3-Cooldown (`04:35 PST` / `2027-01-01T12:35Z`, trigger `c7c33522`):**
  - **Wave F Remaining (`4/6`):** **`PLAYER_C` Pass 2** (deep-teal beret — proven `3/4-LEFT` + viewer-left part + diagonal right-swept bangs breaks ALL 48 peers to `max f25=+0.453` / `PLAYER_A +0.285`!), **`PLAYER_D`** (crimson track jacket + cap + ponytail, clean `ref_card_player_d.png`), **`PLAYER_E`** (indigo capelet), **`PLAYER_F`** (emerald field jacket, `#FF00FF` key) — purge 11 stale exprs each!
  - **Wave D2 Missing Base PNGs (`3`):** **`KAEL`** (`PF-24`), **`YRSA`** (`PF-24`), **`HARU`** (Fernveil Chief, plus concise Claude wiring notes for `014_Portraits.rb` `CAST`).
- **Battleback/QA lane (separate chat):** `PF-63` + `PF-75a` · **Claude's lane:** `PF-76` hand-drawn maps; `PF-77/78/79/80` ready.

## Exact Technical State
- **Permanent Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.2.3):**
  1. **Zero Code-Generated Interior Art, Coordinate-Free Global Quantization & ANTI-LAUNDERING BAN (v3.2.3):** ZERO post-gen `EYE_ROIS` / interior painting AND **ZERO pre-gen Python-painted `*_guide.png` intermediates** (`interior_diff_px == 0`, `exterior_diff_px <= 5`, `dup_rows/cols == 0` on `quant_only_48`).
  2. **Portrait v3.2.3 Mechanical Gates:** `raw64_fill >= 64%`, `top0 <= 32`, `35 <= chinY <= 40` (`neck_h <= 5px`), `17 <= lashY <= 23`, `cheekW >= 21px`, `eyeSpan 17–23px`, `maxEdgeLum < 75`, `oy ∈ [-3..+1]`, **Bilateral Eye Symmetry, Luminous-Iris Floor & Anti-Zebra Gate** (`L_lashY == R_lashY`, `lash_ratio <= 1.75x`, `colored_iris_L/R >= 7`, `blk/iris <= 1.35`, `eye_black_total <= 23`, raw `#000` pupils `Y <= 20`, `#fff` sclera `>= 4`, `wht_ratio <= 2.50x`, `zebra_px == 0`, `botIrisY == scleraY`, `0` overhang/spikes, `maxStd <= 15`, `mouth_gaps == 0`), Greyscale Same-Face (`fixed <= 0.55`, `21×21`/`22×22` unflipped & H-flipped `<= 0.65`).
  3. **Hard `v8_spec` Red Gate & Wiring-First Cap:** `check_brain.py --check` green (`0`/`0`).
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Auto-Resumes `2027-01-01T04:35:00-08:00` via `c7c33522`)
1. Complete **`PLAYER_C..F` + `KAEL, YRSA, HARU` (`43 -> 50/50`)** — completing 100% of ALL active Story Reboot Rev 2.1 base portraits!
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
