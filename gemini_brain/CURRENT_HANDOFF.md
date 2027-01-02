# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2027-01-02 (**8 / 13 Reuben Feedback Portraits LIVE — Wave R1 3/3 + Wave R2 3/3 + Wave R3 2/4 (`DARO`, `PLAYER_D` — ALL 6/6 Protagonists Unified!!)** — **45 LOCKED CLEAN!** · Only `5` remaining (`SOREN` [2 calls away!], `ROWE` [ref card ready!], `KAEL`, `YRSA`, `HARU`) queued for `00:35 PST` auto-resume via trigger `ccce14f9`!)
- **`prismfall` `origin/main`:** `9dd3daa0` (`YSOLDE` `58969278` + `DORIAN` `42879c2f` + `HROTHGAR` `10faf3ba` + `DARO` `c736f7ea` + `PLAYER_D` `9dd3daa0`; `check_art_wiring.py`: `0 error(s)`).
- **`prismfall-play` `origin/gh-pages`:** `d2c7da6` (`sha 2554dd92666ca4f8`, `77/77` verified portrait files + `13/13` untouched controls SHA-256 round-trip verified; `0` stale jumping exprs; `JUNO=12, MILA=12, MINA=11` & `demo-ch1/` untouched).
- **`prismfall` `origin/gh-pages` Studio:** Playwright 100% PASS (`overworld-redos.html`, all 8 newly shipped Wave R1/R2/R3 portraits live beside `fa3da503` BEFORE, only `SOREN` & `ROWE` tagged `⏳ Queued 00:35 PST`).
- **Locked Clean Portraits (`45` — DO NOT TOUCH):**
  - **Kept Originals (`5`):** `JUNO, MILA, MINA` + unified `PLAYER_E, PLAYER_F` (`IoU=1.0000` 11-expr packs).
  - **Reuben-Approved V3s (`22`):** `REID, TESSA, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN, MARISOL, TOVE, HOLLIS, KAITO, ROOK, CORVIN, BASTIAN, MAGNUS, SAHAR, ODESSA, AURELIUS, CALISTA, DAX, LYRA`.
  - **Reuben-Restored `fa3da503` (`10`):** `PLAYER_A, PLAYER_B, PLAYER_C (+11 exprs), SIGRUN, BRANN, ILSA, LARCH, TAMSIN, ORIN (+12 exprs), ROMAN (+12 exprs)`.
  - **Wave R1 Sharpens (`3/3` COMPLETE!):** `NYX` (`9.3`), `YSOLDE` P2 (`9.4`, `0px` diff), `CELESTINE` (`9.5`, `IoU=0.9739`).
  - **Wave R2 Hybrids (`3/3` COMPLETE!):** `ANJA` (`9.2`, `0px` diff), `DORIAN` (`9.6`, `0px` diff), `HROTHGAR` (`9.7`, `maxEdgeLum=14.3`).
  - **Wave R3 Redos (`2/4`):** `DARO` (`9.4`, 100% Anti-Rambo), `PLAYER_D` (`9.6`, 6/6 Protagonists Unified!).
- **REVIEW 96 P1 Canon Polish & Map/Voice Cleanup (36 Maps Rebuilt — `PF-19` & `PF-62` DONE; `PF-13/14/15/16/20` Handed Off to Claude):**
  - **Live Gemini Fixes (`36` maps rebuilt via `storylayer._events_chunk`, `road_trainers 441/0`, `map_shape ok (375)`, `reach 0`, `break_hunt 0`):** `PF-19` DONE (Map `204` double-word bug, 24 brand/infra upgrades in `story_zzz_directorate_words.json` + 22 specs keeping `495` `Directorate steel`, 7 legacy lines in `lumen_upper_wards.py` incl. `L1599`); `PF-13` Gemini side DONE (all 7 live Gym-14/Antumbra maps `380/383/384/390/393/804/893` → `Althea Greaves`, preserving internal `393` echo hooks); `PF-16` Gemini side DONE (`Oath Seal`, `Drake Seal`, `Ember-Rider` speakers across `461/472/473/872/892`, `929` Tobin+Rim Ruin-aware & Quent scrub, `499` Larch Stall `/4`); `PF-62` DONE (residual Ch12 folded into `PF-52`).
  - **Consolidated Claude Proposal (`gemini_recommends/2027-01-01_p1-canon-polish-and-rulings/PROPOSAL.md`):** `PF-15` (all 20 remaining `pbs/trainers.txt` `LoseText` lines = 60 blocks), `PF-13` (`LEADER_YSOLDE` + `394` + drop legacy teacher exemption from `new_story_text_allowed:9`), `PF-16` (`Bersi->Halvor`, `Rocker Vex->Jett` + `065_SpirePool:1080`, Ch18 road `LoseText`, `890` `CH17->CH19`), `PF-14` (Travelling Choir ruling + Map `606` twin fix), `PF-20` (keep 1-per-ball; 8 voiced Ch13 road trainers).
- **REVIEW 97 `PF-40` DONE (Festival Web `084_FestivalWeb_Words.rb` & Arena Crowd Stands `087_FestivalStands.rb` Fully Voiced):** Rewrote all 29 entrants (`947` strings, `176 -> 0` non-hearsay spoken lines >95 chars, max `95`; reachable hearsay max `173 -> 126`) + all 19 crowd stand spectators (max `84` chars), stated the Festival Web rule aloud in `ROUND[1]` & `HARLAN_AT`, scrubbed all player-facing legacy choir-name leaks (`"Chorister"` / `"Travelling Choir"`), cut boilerplate (`16 -> 1`), added 6 sparing earned grudge profanity lines (`7` total w/ existing Daro chatter; `0` Tier-0), `26/26` standalone harness checks + `compile_file` + `banned_words` (`0`) + `v8_spec` (`0/0`) PASS.
- **REVIEW 98 `PF-23` DONE (Ruin Returning Trainers `089_RuinReturns.rb` Fully Voiced):** Voiced all `84` lines across all `9` dialogue banks (`AGAIN/FIRST/HOME/TOOK/JUNK/LOSE/LOSE_KID/HOMEWARD/HOMEWARD_KID`, all 7 robbed Plates grounded in Velmoran fallout, haunting `HOMEWARD_KID`, UK spelling harmonized, max `89` chars <= `95`, `0` em-dashes/`--`, `0` banned/anachronistic leaks); `compile_file` + standalone harness parity + `banned_words` (`0`) + `v8_spec` (`0/0`) PASS.

## Active Milestone
- **Original Portraits v3.3 — FINAL `5 / 13` Remaining (Auto-Resumes `2027-01-02T00:35:00-08:00` via `ccce14f9`):**
  - **Wave R3 Finale (`2/4` prepped & ready to resume in parallel):**
    - **`SOREN`** (`b2b42c2c` — **2 NB3 calls from finish!** Preserved `/tmp/portraits_v3/soren_redo/soren_pol4_a.jpg` on `#FF00FF` magenta key: `eye_maxStd8=1.83`, 100% clean-shaven aristocratic side-parted teal hair, 99-base NCC ALREADY PASS `0.523/0.632`; just raise navy shoulders `63.8% -> 72-76%` + open eyes +1 row downward!)
    - **`ROWE`** (`dbdb8b65` — prepped verified anti-trace `/tmp/portraits_v3/rowe_redo/ref_card_rowe.png` using `TR QUORUM_ROWE` F07 3/4 viewer-left + Valerius Falk dialogue study; dark antique-brass half-rim spectacles framing luminous topaz-amber eyes!)
  - **Wave D2 Final Missing Named Base PNGs (`3` -> `13/13` 100% COMPLETE!!):** **`KAEL`** (`PF-24`, `TR ASHKAAR_OFFICER` F8 + `OW`), **`YRSA`** (`PF-24`, `TR ISENMAR_OFFICER` F0 + `OW`), **`HARU`** (`TR NINJA_CHIEF` F6 + `OW`, `#FF00FF` magenta key) + log concise Claude wiring Kanban card (`014_Portraits.rb` `CAST` & `083_FestivalWeb_People.rb` `:tag`).

## Exact Technical State
- **Permanent Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.3):**
  1. **Character Soul & True 3/4 Anime Poise > Boxy Frontal Mugshots (v3.3):** `64–88%` fill, natural 3/4 eye perspective (`lash_ratio <= 2.25x`), `assert cheekW_face >= 18`, `8×8` interior median, `22–30` ALL-ACTIVE colors, `px==(0,0,0,255)` eye black check, vivid-only `IRIS_SET`, `#FF00FF` magenta chroma-key for teal/green-costumed cast!
  2. **Zero Guide Laundering & Coordinate-Free Global Quantization (`interior_diff_px == 0`, `exterior_diff_px <= 5`):** ZERO `EYE_ROIS`, ZERO Python-painted `*_guide.png`, Warm Cream dark seal `maxEdgeLum < 75`, `DR == 255`, `0/0` mixels on `quant_only_48`, complete ~100-base Greyscale Same-Face Gate (`fixed <= 0.55`, sliding `<= 0.65`), `uniq_rgba >= 8` TR standing-frame filter.
  3. **Hard `v8_spec` Red Gate & Wiring-First Cap:** `check_brain.py` green (`0`/`0`).
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Auto-Resumes `2027-01-02T00:35:00-08:00` via `ccce14f9`)
1. Complete **FINAL 5 (`SOREN, ROWE` + `KAEL, YRSA, HARU`) -> `13 / 13` 100% COMPLETE!**
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
