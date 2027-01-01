# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2027-01-01 (**Reuben 42-Portrait Review Processed & Standard Upgraded to v3.3!** — **22 V3 Approved** + **3 Kept (`JUNO/MILA/MINA`)** + **10 Restored `fa3da503` Favorites** (`PLAYER_A/B/C, SIGRUN, BRANN, ILSA, LARCH, TAMSIN, ORIN, ROMAN`, with pixel-locked `IoU=1.0000` expr packs restored for `PLAYER_C [11], ORIN [12], ROMAN [12]` and jumping legacy exprs purged elsewhere!) + **2 Kept Unified `PLAYER_E/F`** = **37 LOCKED CLEAN!**)
- **`prismfall` `origin/main`:** `547ec7fe` (rebased cleanly on top of `e039bdc9` Altar Floor / Starlight battlebacks `PF-63/PF-75`; `check_art_wiring.py`: `0 error(s)`).
- **`prismfall-play` `origin/gh-pages`:** `8023c38` (`sha 164837c42af2982e`, `77/77` verified portrait files [42 base + 35 pixel-locked `PLAYER_C/ORIN/ROMAN` exprs] + `13/13` untouched controls SHA-256 round-trip verified; `0` stale jumping exprs; `JUNO=12, MILA=12, MINA=11` & `demo-ch1/` untouched).
- **`prismfall` `origin/gh-pages` Studio:** Playwright 100% PASS (`overworld-redos.html`, updated with exact ✅ Approved / ⏪ Restored / ⏳ Queued 09:35 PST badges).
- **Locked Clean Portraits (`37` — DO NOT TOUCH):**
  - **Kept Originals (`5`):** `JUNO, MILA, MINA` + unified `PLAYER_E, PLAYER_F` (same `fa3da503` crisp dark-outlined family as Reuben-preferred `PLAYER_A/B/C`, `IoU=1.0000` 11-expr packs!).
  - **Reuben-Approved V3s (`22`):** `REID, TESSA, ILANA, VEX, SOLIS, HARLAN, ASTRID, MAREN, MARISOL, TOVE, HOLLIS, KAITO, ROOK, CORVIN, BASTIAN, MAGNUS, SAHAR, ODESSA, AURELIUS, CALISTA, DAX, LYRA`.
  - **Reuben-Restored `fa3da503` (`10`):** `PLAYER_A, PLAYER_B, PLAYER_C (+11 exprs), SIGRUN, BRANN, ILSA, LARCH, TAMSIN, ORIN (+12 exprs), ROMAN (+12 exprs)`.
- **REVIEW 96 P1 Canon Polish & Map/Voice Cleanup (36 Maps Rebuilt — `PF-19` & `PF-62` DONE; `PF-13/14/15/16/20` Handed Off to Claude):**
  - **Live Gemini Fixes (`36` maps rebuilt via `storylayer._events_chunk`, `road_trainers 441/0`, `map_shape ok (375)`, `reach 0`, `break_hunt 0`):** `PF-19` DONE (Map `204` double-word bug, 24 brand/infra upgrades in `story_zzz_directorate_words.json` + 22 specs keeping `495` `Directorate steel`, 7 legacy lines in `lumen_upper_wards.py` incl. `L1599`); `PF-13` Gemini side DONE (all 7 live Gym-14/Antumbra maps `380/383/384/390/393/804/893` → `Althea Greaves`, preserving internal `393` echo hooks); `PF-16` Gemini side DONE (`Oath Seal`, `Drake Seal`, `Ember-Rider` speakers across `461/472/473/872/892`, `929` Tobin+Rim Ruin-aware & Quent scrub, `499` Larch Stall `/4`); `PF-62` DONE (residual Ch12 folded into `PF-52`).
  - **Consolidated Claude Proposal (`gemini_recommends/2027-01-01_p1-canon-polish-and-rulings/PROPOSAL.md`):** `PF-15` (all 20 remaining `pbs/trainers.txt` `LoseText` lines = 60 blocks), `PF-13` (`LEADER_YSOLDE` + `394` + drop legacy teacher exemption from `new_story_text_allowed:9`), `PF-16` (`Bersi->Halvor`, `Rocker Vex->Jett` + `065_SpirePool:1080`, Ch18 road `LoseText`, `890` `CH17->CH19`), `PF-14` (Travelling Choir ruling + Map `606` twin fix), `PF-20` (keep 1-per-ball; 8 voiced Ch13 road trainers).

## Active Milestone
- **Original Portraits v3.3 — Reuben Feedback Polish & Final Missing Cast (`13` targets queued for `09:35 PST` auto-resume via trigger `3b6544eb`):**
  - **Wave R1 — Faithful 1:1 Sharpen `fa3da503` (`3`):** **`YSOLDE`** (13-col blur + `maxEL=122` veil bleed), **`NYX`** (`blk=0/wht=0` muddy feline eyes; use `TR` F12 standing, NOT shadow F0–F4!), **`CELESTINE`** (`Y_min=23.6, bE=35, mE=31, maxEL=233` pastel washout).
  - **Wave R2 — Hybrids Old + New (`3`):** **`ANJA`** (fa3da503 3/4 Nordic tan & stoic dry wit + V3 crisp ice-blue eyes & scale), **`DORIAN`** (fa3da503 age-56 silver fox & cravat + V3 canonical top hat & crispness), **`HROTHGAR`** (fa3da503 fierce 3/4 Dragon-Lord scar/wings + V3 clean cel-shaded planes & amber eyes).
  - **Wave R3 — Full Canon-True Redos (`4`):** **`DARO`** (lean young-20s Ashkaar firebrand, ZERO Rambo war-paint/bandana/Stallone jaw!), **`PLAYER_D`** (sporty 3/4 trainer harmonized to `PLAYER_A/B/C/E/F`, dark-sealed cap!), **`SOREN`** (100% clean-shaven sleek mid-20s maritime tactician, ZERO cyan zig-zags!), **`ROWE`** (razor-sharp aristocratic 3/4 mastermind, thin dark-sealed gold spectacles!).
  - **Wave D2 — Missing Base PNGs (`3`):** **`KAEL`** (`PF-24`), **`YRSA`** (`PF-24`), **`HARU`** (Fernveil Chief, `#FF00FF` key) + concise Claude wiring note for `014_Portraits.rb` `CAST` & `083_FestivalWeb_People.rb`.
- **Full Visual Audit Notes:** `/tmp/portraits_v3/feedback_study/audit_report.txt`.

## Exact Technical State
- **Permanent Craft & Governance Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3.3):**
  1. **Character Soul & True 3/4 Anime Poise > Boxy Frontal Mugshots (v3.3):** Loosen fill to `64–88%` (`raw64 >= 58%` when hats/veils/braids need silhouette room) and allow natural 3/4 far-eye perspective (`lash_ratio <= 2.25x`, `colored_iris >= 5` far / `>= 7` near) — stop manufacturing dead-frontal wide-cheek mugshots! Preserve exact canon age, silhouette, and attitude!
  2. **Zero Guide Laundering & Coordinate-Free Global Quantization (`interior_diff_px == 0`, `exterior_diff_px <= 5`):** ZERO post-gen `EYE_ROIS` AND ZERO pre-gen Python-painted `*_guide.png` intermediates. Warm Cream dark seal `maxEdgeLum < 75`, `DR == 255`, `0/0` mixels on `quant_only_48`, Greyscale Same-Face Gate (`fixed <= 0.55`, sliding `<= 0.65`), `uniq_rgba >= 8` TR standing-frame filter.
  3. **Hard `v8_spec` Red Gate & Wiring-First Cap:** `check_brain.py --check` green (`0`/`0`).
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Auto-Resumes `2027-01-01T09:35:00-08:00` via `3b6544eb`)
1. Execute **Wave R1 Sharpen (3) -> Wave R2 Hybrid (3) -> Wave R3 Redo (4) -> Wave D2 Missing (3)** under **v3.3** (`<= 2` concurrent solo artists, adversarial Critics, triple-deploy)!
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `design/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
