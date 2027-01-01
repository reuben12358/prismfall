# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2027-01-01 (**3 / 13 Reuben Feedback Portraits LIVE (`NYX` 9.3, `CELESTINE` 9.5, `ANJA` Hybrid 9.2) — 40 LOCKED CLEAN!** · `YSOLDE` Pass 2 [1 NB3 call from 9.5+/10!] & `DORIAN` Hybrid [prepped `dorian_smooth_a.jpg` + resume crops] checkpointed for `19:36 PST` auto-resume!)
- **`prismfall` `origin/main`:** `3e8d1ec2` (`CELESTINE` `5ac998b3` + `ANJA` `3e8d1ec2` on top of `NYX` `e861ba00` & REVIEW 96 `0937ed9b`; `check_art_wiring.py`: `0 error(s)`).
- **`prismfall-play` `origin/gh-pages`:** `a58d77f` (`sha bfb136d1c10aa599`, `77/77` verified portrait files [42 base incl. `NYX`, `CELESTINE`, `ANJA` + 35 pixel-locked `PLAYER_C/ORIN/ROMAN` exprs] + `13/13` untouched controls SHA-256 round-trip verified; `0` stale jumping exprs; `JUNO=12, MILA=12, MINA=11` & `demo-ch1/` untouched).
- **`prismfall` `origin/gh-pages` Studio:** `a9b6ea57` (Playwright 100% PASS: `311` images, `0` broken, `0` 2D battle fronts, `0` JS errors; `NYX`, `CELESTINE`, `ANJA` live beside `fa3da503` BEFORE, remaining 7 feedback items tagged `⏳ Queued 19:36 PST`).
- **Locked Clean Portraits (`40` — DO NOT TOUCH):**
  - **Kept Originals (`5`):** `JUNO, MILA, MINA` + unified `PLAYER_E, PLAYER_F` (`IoU=1.0000` 11-expr packs).
  - **Reuben-Approved V3s (`22`):** `REID, TESSA, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN, MARISOL, TOVE, HOLLIS, KAITO, ROOK, CORVIN, BASTIAN, MAGNUS, SAHAR, ODESSA, AURELIUS, CALISTA, DAX, LYRA`.
  - **Reuben-Restored `fa3da503` (`10`):** `PLAYER_A, PLAYER_B, PLAYER_C (+11 exprs), SIGRUN, BRANN, ILSA, LARCH, TAMSIN, ORIN (+12 exprs), ROMAN (+12 exprs)`.
  - **Wave R1/R2 Shipped (`3/13`):** **`NYX`** (`9.3/10`, `IoU=0.8787`, `maxEdgeLum=23.0`), **`CELESTINE`** (`9.5/10`, `IoU=0.9739`, `maxEdgeLum 233→23.0`), **`ANJA` Hybrid** (`9.2/10`, `100%` untouched `0px` diff, `maxEdgeLum=46.5`).
- **REVIEW 96 P1 Canon Polish & Map/Voice Cleanup (36 Maps Rebuilt — `PF-19` & `PF-62` DONE; `PF-13/14/15/16/20` Handed Off to Claude):**
  - **Live Gemini Fixes (`36` maps rebuilt via `storylayer._events_chunk`, `road_trainers 441/0`, `map_shape ok (375)`, `reach 0`, `break_hunt 0`):** `PF-19` DONE (Map `204` double-word bug, 24 brand/infra upgrades in `story_zzz_directorate_words.json` + 22 specs keeping `495` `Directorate steel`, 7 legacy lines in `lumen_upper_wards.py` incl. `L1599`); `PF-13` Gemini side DONE (all 7 live Gym-14/Antumbra maps `380/383/384/390/393/804/893` → `Althea Greaves`, preserving internal `393` echo hooks); `PF-16` Gemini side DONE (`Oath Seal`, `Drake Seal`, `Ember-Rider` speakers across `461/472/473/872/892`, `929` Tobin+Rim Ruin-aware & Quent scrub, `499` Larch Stall `/4`); `PF-62` DONE (residual Ch12 folded into `PF-52`).
  - **Consolidated Claude Proposal (`gemini_recommends/2027-01-01_p1-canon-polish-and-rulings/PROPOSAL.md`):** `PF-15` (all 20 remaining `pbs/trainers.txt` `LoseText` lines = 60 blocks), `PF-13` (`LEADER_YSOLDE` + `394` + drop legacy teacher exemption from `new_story_text_allowed:9`), `PF-16` (`Bersi->Halvor`, `Rocker Vex->Jett` + `065_SpirePool:1080`, Ch18 road `LoseText`, `890` `CH17->CH19`), `PF-14` (Travelling Choir ruling + Map `606` twin fix), `PF-20` (keep 1-per-ball; 8 voiced Ch13 road trainers).

## Active Milestone
- **Original Portraits v3.3 — Reuben Feedback Polish & Final Missing Cast (`3 / 13` DONE, `10` remaining queued for `19:36 PST` auto-resume):**
  - **Instant Resume Slot #1 — `YSOLDE` Sharpen Pass 2 (`bf8d1b68`, 1 NB3 call from 9.5+/10!):** `/tmp/portraits_v3/ysolde_sharpen_p2/ysolde_pol6.jpg` passes `lashY=22/22, cheekW_face=19, fill=81.1%, IoU=0.8793, 53-cast + WENNA NCC`; needs 1 `ysolde_pol7` call opening almond eyes 1 row deeper (`y64=31..34`, `NYX` 4-row almond layout)!
  - **Instant Resume Slot #2 — `DORIAN` Hybrid (`d281e083`, ~3–4 NB3 calls!):** `/tmp/portraits_v3/dorian_hybrid/dorian_smooth_a.jpg` (10/10 Age-56 silver fox + top hat + cravat + crimson rose) + prepped pure uniform crops `dorian_smooth_a_c872_s688.png` & `dorian_smooth_a_c872_s560.png`!
  - **Remaining `8`:** Wave R2 Finale **`HROTHGAR`** Hybrid (staged in `/tmp/portraits_v3/hrothgar_hybrid/`) → Wave R3 Redos **`DARO, PLAYER_D, SOREN, ROWE`** → Wave D2 Missing **`KAEL, YRSA, HARU`** (`#FF00FF` key) + Claude wiring Kanban card (`014_Portraits.rb` `CAST` & `083_FestivalWeb_People.rb`).

## Exact Technical State
- **Permanent Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.3):**
  1. **Character Soul & True 3/4 Anime Poise > Boxy Frontal Mugshots (v3.3):** `64–88%` fill, natural 3/4 far-eye perspective (`lash_ratio <= 2.25x`), `assert cheekW_face >= 18`, `8×8` interior median sampling, `22–30` ALL-ACTIVE colors, `px==(0,0,0,255)` eye black check, vivid-only `IRIS_SET`, `NYX` 4-row horizontal almond structure & `cheekW/(top->lash) >= 0.84` for veiled/hatted cast!
  2. **Zero Guide Laundering & Coordinate-Free Global Quantization (`interior_diff_px == 0`, `exterior_diff_px <= 5`):** ZERO `EYE_ROIS`, ZERO Python-painted `*_guide.png`, Warm Cream dark seal `maxEdgeLum < 75`, `DR == 255`, `0/0` mixels on `quant_only_48`, complete ~100-base Greyscale Same-Face Gate (`fixed <= 0.55`, sliding `<= 0.65`), `uniq_rgba >= 8` TR standing-frame filter.
  3. **Hard `v8_spec` Red Gate & Wiring-First Cap:** `check_brain.py` green (`0`/`0`).
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Auto-Resumes `2027-01-01T19:36:00-08:00`)
1. Finish **`YSOLDE` P2 + `DORIAN` Hybrid** -> **`HROTHGAR` Hybrid** -> **`DARO, PLAYER_D, SOREN, ROWE`** -> **`KAEL, YRSA, HARU`** (`3 -> 13/13`) under **v3.3**!
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
