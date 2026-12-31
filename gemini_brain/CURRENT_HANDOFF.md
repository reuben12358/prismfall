# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-31 (**REVIEW 94 External Feedback v3 Triaged**: Hard Wiring-First Cap + `PF-77/78/79` upgraded in place + hard `check_brain.py` `v8_spec --theirs` red gate + `PF-57` Blind Voice Audit; Original Portraits v3.1 **26/26 Live**)
- **`prismfall` `origin/main`:** Built atop Claude's `b70aebf1` / `3fce3471` / `5575100a` (`design/V8_SPEC.md`, active **`PF-76` hand-drawn maps**), Gemini's **REVIEW 92–94** (`PF-77/78/79`, zero Claude-owned paths touched), **14/14 Main Cast (`4e474dba` + `709cac1f`)**, **Wave A (`6/6`: `LARCH, TAMSIN, DORIAN, HOLLIS, MARISOL, TOVE`)**, and **Wave B (`6/6`: `KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA` — 26-CAST `HOLISTIC_CLEAN_PASS`, 77 stale clone exprs purged, `PF-80` logged)**.
- **Completed Original Portraits v3.1 (`26 / 26 HOLISTIC_CLEAN_PASS` — Zero Reskins, Zero Same-Face, Zero Mixels, Zero Sclera Spikes):**
  - **Kept Untouched (`3`):** `JUNO`, `MILA`, `MINA` (+ matching expression sets, Reuben lock).
  - **Main Cast (`11`):** `REID, TESSA, ROMAN, ORIN VEY, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN (v3.2), DARO`.
  - **Wave A Act I–II Complete (`6`):** `LARCH, TAMSIN, DORIAN, HOLLIS, MARISOL, TOVE`.
  - **Wave B Gyms Complete (`6`):** `KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA`.
  - **Wave C Ready (`BASTIAN` ref card prepped at `/tmp/portraits_v3/bastian/ref_card_bastian.png`):** `BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`.
- **REVIEW 94 External Feedback v3 Upgrades (`gemini_recommends/2026-12-31_external-feedback-v3/`):**
  - **Hard Wiring-First Cap Enacted:** Zero new unwired multi-chapter scriptbooks added to Claude's queue until **Wave 1 (`PF-77`) & Wave 2 (`PF-78`)** are wired & playtested (`Ch 5/7/12/15/16/17` density draft parked locally in scratch).
  - **Hard Zero-Drift Red Gate:** `gemini_brain/scripts/check_brain.py --check` now **fails (exit 1)** if `tools/audit/v8_spec.py --theirs` reports `> 0` drift in Bible or Review Packet; Packet §3 now headlines `--player` (`88–95%`).
  - **Upgraded In Place:** `PF-77` (Mila pushes back on player in Ch 4 drift; 7 stale `'serious'` scrubbed; Wave 1 locked before Ch 14 Mara), `PF-78` (4-stage Orin escalation Ch 6→12→17→20; Ch 14 trimmed `96->74` new / `87` total w/ active `:ch14_gate_order` choice, Bell-Steps halved, unweighed Echo choice cut, Sallow→Mara callback; balanced `:sums` `READ_MULT=0.75` Dawn gift), `PF-79` (felt diegetic defiance cost at `:ch18_fire` + Ch 19 `893`/`495` payoffs + recognition-only toggle), and zero-wiring-debt `PF-57` Blind Voice-Attribution Audit (`BLIND_VOICE_AUDIT_PF57.md`, 24 verbatim lines).
- **`prismfall` `gh-pages`:** Live **26/26 Cast Original Portrait v3.1 + 84 OW Studio** (`overworld-redos.html`) + Kanban (`kanban.html`).

## Active Milestone
- **REVIEW 94 Shipped:** All genuine Feedback v3 fixes applied cleanly inside Gemini's jurisdiction with zero Claude toe-stepping (`PF-77/78/79` ordered Wave 1 → Wave 2 → Wave 3 behind `PF-76`).
- **Claude's lane:** Continuing **`PF-76` hand-drawn maps** uninterrupted; explicit Wave 1 (`PF-77`) → Wave 2 (`PF-78`) → Wave 3 (`PF-79`) + `PF-80` ready when Claude picks up wiring.
- **Reuben's lane:** 5 crisp open rulings from Feedback v3 §4 surfaced (Campfire `+2` vs recognition-only, `PF-76` vs Wave 1 interleave, Orin 4-stage escalation, `:ch14_gate_order` weighed in `085` vs world-only, `v8_spec.py --check` failing on `--theirs`).

## Exact Technical State
- **Permanent 2026-12-27/31 Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.1):**
  1. **Hard Wiring-First Cap (2026-12-31):** Zero new unwired multi-chapter story scriptbooks queued onto Claude until Wave 1 (`PF-77`) & Wave 2 (`PF-78`) are wired & playtested.
  2. **Strict OW/Portrait Jurisdiction + 1-by-1 Solo Craft + Original Portraits v3.1:** Edits ONLY `graphics/Characters/` and `graphics/Portraits/`; 4 Hard Gates; auto-schedule `create_trigger` on NB3 quota cooldown.
  3. **Hard `v8_spec` Red Gate:** `check_brain.py --check` hard-fails on `v8_spec.py --theirs > 0` across `repo` and `pf_wt`.
- **Checks green:** `check_ch14_scriptbook.py` OK, `check_ch18_19_scriptbook.py` OK, `v8_spec.py --check` & `--theirs` (`0`/`0`), `endings_v7_audit.py --check` OK, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Zero-Claude-Wiring Direct Gemini Deliverables)
1. **Direct Art / Bug Deliverables (Zero Wiring Debt):** **`PF-63`** (Altar Floor 3-stage battleback `field_altar_floor_{tide,eclipse,dawn}.png` — `V8_SPEC` §5 paper item!), **`PF-75`/`PF-70`** (`field_starlight_hd.png` purple disc, `LEADER_DORIAN.png` stray white halo, corrupted `33_gemini_dorian/tamsin.gif`), and **Wave C Original Portraits v3.1** (`BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`).
2. **Unpark Ch 5/7/12/15/16/17 density draft (`PF-52`) ONLY after** Waves 1–2 (`PF-77`, `PF-78`) are wired into maps and playtested!
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
