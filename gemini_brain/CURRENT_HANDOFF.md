# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-31 (**Original Portraits v3.1 `30/30` Live**: +4 Wave C Act III–V Gyms `BASTIAN, YSOLDE, NYX, CELESTINE` [`30-CAST HOLISTIC_CLEAN_PASS`, 44 stale exprs purged]; **REVIEW 94** + **`PF-70` DONE**)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, active **`PF-76` hand-drawn maps**), Gemini's **REVIEW 92–94** (`PF-77/78/79`, zero Claude-owned paths touched), **`PF-70` DONE** (`1a0df016`), **14/14 Main Cast (`4e474dba` + `709cac1f`)**, **Wave A (`6/6`)**, **Wave B (`6/6`, `244955c3`)**, and **Wave C Batch 1 (`4/6`: `BASTIAN, YSOLDE, NYX, CELESTINE` — 4/4 1st-pass 10/10 `CLEAN_PASS`, `30-CAST HOLISTIC_CLEAN_PASS`, 44 stale clone exprs purged)**.
- **Completed Original Portraits v3.1 (`30 / 30 HOLISTIC_CLEAN_PASS` — Zero Reskins, Zero Same-Face, Zero Mixels, Zero Sclera Spikes):**
  - **Kept Untouched (`3`):** `JUNO`, `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A Act I–II Complete (`6`):** `LARCH, TAMSIN, DORIAN, HOLLIS, MARISOL, TOVE`.
  - **Wave B Gyms Complete (`6`):** `KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA`.
  - **Wave C Batch 1 Live (`4/6` Act III–V Gyms):** `BASTIAN` (`99.83%` untouched, 74yo miner helmet + headlamp, `maxEdgeY=69.8`), `YSOLDE` (`98.51%`, obsidian spire tiara + alabaster `L=240`, `maxEdgeY=17.2`), `NYX` (`97.50%`, olive-champagne + midnight-plum + honey-amber feline eyes, `maxEdgeY=33.2`), `CELESTINE` (`98.09%`, silver-wisteria + twin wine-sealed rose blossoms, `maxEdgeY=75.2`).
  - **Wave C Batch 2 Prepped (`08:35 PST` auto-resume, trigger `2ac1e614`):** `MAGNUS` Pass 2 (`/tmp/portraits_v3/magnus/ref_card_magnus.png`, applying empirical `64×64` pre-crop fill predictor `>= 60.5%` for cast-scale head parity) + `SIGRUN` (`/tmp/portraits_v3/sigrun/ref_card_sigrun.png`, Gym 18 Dragon Warden `3/4-RIGHT` — note Reboot Rev 2.1 stripped `ROWAN` from active gym scripts, so `SIGRUN` completes Act III–V Gyms!).
- **REVIEW 94 External Feedback v3 Upgrades (`gemini_recommends/2026-12-31_external-feedback-v3/`):**
  - **Hard Wiring-First Cap Enacted:** Zero new unwired multi-chapter scriptbooks added to Claude's queue until **Wave 1 (`PF-77`) & Wave 2 (`PF-78`)** are wired & playtested (`Ch 5/7/12/15/16/17` density draft parked locally in scratch).
  - **Hard Zero-Drift Red Gate:** `gemini_brain/scripts/check_brain.py --check` now **fails (exit 1)** if `tools/audit/v8_spec.py --theirs` reports `> 0` drift in Bible or Review Packet; Packet §3 now headlines `--player` (`88–95%`).
  - **Upgraded In Place:** `PF-77`, `PF-78`, `PF-79`, and zero-wiring-debt `PF-57` Blind Voice-Attribution Audit (`BLIND_VOICE_AUDIT_PF57.md`, 24 verbatim lines); `PF-80` logged for Claude (`TOVE` wiring).
- **`prismfall` `gh-pages`:** Live **30/30 Cast Original Portrait v3.1 + 84 OW Studio** (`overworld-redos.html`, 30-face Greyscale Audit) + Kanban (`kanban.html`).

## Active Milestone
- **Original Portraits v3.1 — `30 / 30` Live (Main 14 + Wave A 6 + Wave B 6 + Wave C Batch 1 `BASTIAN, YSOLDE, NYX, CELESTINE`) on `origin/main`, `prismfall-play`, & Studio; `PF-70` DONE & REVIEW 94 shipped.**
- **Auto-Scheduled Post-NB3-Cooldown (`08:35 PST` / `16:35 UTC`):**
  - Portrait lane (trigger `2ac1e614`): **`MAGNUS` Pass 2** + **`SIGRUN`** (completing Wave C → `32/32`) → **Wave D** (`SAHAR, ODESSA, HROTHGAR, AURELIUS, KAEL, YRSA` [`PF-24`]) → **Wave E Quorum** (`CALISTA, DAX, LYRA, ROWE, SOREN`) → **Wave F** (`PLAYER_A..F`).
  - Battleback/QA lane (trigger `2e252d87`): **`PF-63`** (Altar Floor 3-stage battleback) + **`PF-75a`** (`field_starlight_hd.png` NanoBanana sky cleanup); `PF-75b` deferred honestly to `PF-25`.
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; Wave 1 (`PF-77`) → Wave 2 (`PF-78`) → Wave 3 (`PF-79`) + `PF-80` ready.

## Exact Technical State
- **Permanent 2026-12-27/31 Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.1):**
  1. **Hard Wiring-First Cap (2026-12-31):** Zero new unwired multi-chapter story scriptbooks queued onto Claude until Wave 1 (`PF-77`) & Wave 2 (`PF-78`) are wired & playtested.
  2. **Zero Code-Generated Pixel Art Law (2026-12-31):** ONLY NanoBanana (`generate_image`) may create/edit/clean up any sprite or battleback art pixels; zero Python pixel painting/cleanup.
  3. **Portrait v3.1 Head-Scale Parity & Pre-Crop Fill Gates:** Enforce `top0 <= 32/48` (no flat-scalped crowns), `#000000` eye-lash horizontal span `17–23px` matching cast peers, `chinY <= 40` (intact collar/cravat/clasp), `maxEdgeLum < 75`, `0` lower-lid sclera spikes, `0/0` mixel dups, and `64×64` pre-crop fill `>= 60.5%` (`y40 >= 32px, y48 >= 42px`) before 1:1 `48×48` crop.
  4. **Hard `v8_spec` Red Gate:** `check_brain.py --check` hard-fails on `v8_spec.py --theirs > 0` across `repo` and `pf_wt`.
- **Checks green:** `check_art_wiring.py` `0 error(s)`, `check_ch14_scriptbook.py` OK, `check_ch18_19_scriptbook.py` OK, `v8_spec.py --check` & `--theirs` (`0`/`0`), `endings_v7_audit.py --check` OK, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Auto-Resumes `2026-12-31T08:35:00-08:00` After NB3 Reset)
1. **Wave C Finale (`MAGNUS` Pass 2 + `SIGRUN` → `32/32` Live)** → **Wave D** (`SAHAR, ODESSA, HROTHGAR, AURELIUS, KAEL, YRSA`) → **Wave E Quorum** (`CALISTA, DAX, LYRA, ROWE, SOREN`) → **Wave F** (`PLAYER_A..F`) — base neutral portraits first!
2. **Direct Art / Bug Deliverables (separate trigger):** **`PF-63`** + **`PF-75a`**; unpark `PF-52` ONLY after `PF-77`/`PF-78` are wired & playtested.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
