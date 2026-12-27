# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-27 (REVIEW 75)
- **`prismfall` `origin/main`:** built atop `472e4423` (REVIEW 74: canonical `story/00_WORLD_AND_STORY_BIBLE.md`, v9 Step-3 Scriptbook `SCRIPTBOOK.md`, `CHARACTER_INTERACTION_CRAFT_STUDY.md`, `Core 099_EarnedEnding.rb`, `Core 100_RoadsNotTaken.rb`, `Field Effects 150_Field_AltarFloor.rb`).
- **REVIEW 75 Deliverables (Gemini, pushed on top of `472e4423`):**
  - **`PF-11` DONE:** Added Celestine's `:mega` speech line in `plugins/Prismfall Z-Power/005_ZPower_TrainerSpeech.rb` + recorded SPINE Rev 30 (enemy Mega + Z allowed together) in `gemini_brain/references/decisions_log.md` (synced to `prismfall-brain`).
  - **`PF-18` DONE:** Voiced all **56/56** unique gift `cost_line`s in `design/content/event_wave.yaml` (preserving `EW_C15_STATIC_3`'s `quiet: true`), re-ran `story_zzz_event_wave.py`, and rebuilt all affected specs & `.rxdata` (incl. Map `100` cleanly atop Claude's epilogue porch).
  - **`PF-19` Advanced:** Upgraded all **26 corporate-brand maps** in `mapgen/layouts/story_zzz_directorate_words.json` + rebuilt specs/maps, and scrubbed all 3 pre-reboot `Chair Voss` / `Meridian Concord` / `Voss` source lines in `mapgen/layouts/lumen_upper_wards.py:388,404,412`.
  - **`PF-15` & `PF-23` Advanced:** Voiced Bersi Gullsong's Throat Spray handover (`123a_Quests_Cat_Elowen_Isenmar_Zenith.rb`), all 7 chapters' patrol banter + gender-neutral retreat line (`088_RuinPatrols.rb`), and all Ruin Route boss mechanic lines (`134_Boss_RuinRoute.rb`).
  - **Internal UX/QoL (`Core 101` + `Core 098` Fix):** Shipped `plugins/Prismfall Core/101_TrainerCardAndMartQoL.rb` (2-page Midnight-Glass Velmora Accord Dossier Trainer Card back page + Poké Mart Shopper Card + `[Q]` Max / `[D]` x10 bulk buy) and fixed `098_HudAndVisualQoL.rb`'s `SpeedHud` via `Graphics.update` so mid-battle `[W]` toggles update immediately (`REVIEW 65.2`).
- **`prismfall-play` `gh-pages`:** `be108b2` (unchanged; repack `PF-42` waits on `PF-02/03/05`).
- **`prismfall` `gh-pages`:** Live Kanban at https://reuben12358.github.io/prismfall/kanban.html (synced to REVIEW 75).

## Active Milestone
- **REVIEW 75 — VERIFIED & PUSHED.** `PF-11` and `PF-18` archived to `done`; `PF-19`, `PF-15`, `PF-23` updated with exact remaining scope.
- **Claude's immediate solo queue (`PF-50`, `PF-64`, `PF-65`, `PF-66`, `PF-67`):** wire Step-3 Scriptbook §A–§E, wire 15 `STORY_ACE_BREAKS` + strip 9 Ch19 narration boxes, credits roll + Electivire Egg-Move tutor, and review `Core 101` / `098` battle hook.
- **Reuben's lane:** `PF-02` Overworld v6, `PF-03` 12 Cast BGMs, `PF-05` remaining BGMs, plus optional Google Cloud Starter Tier (`prismfall.cloud.run`) connection if he wants a live Firestore-backed Prismfall Hub / Kanban & Feedback Studio.

## Exact Technical State
- **Checks green:** `RubyVM::InstructionSequence.compile_file` PASS (`088`, `098`, `101`, `123a`, `005`, `134`) + `098` battle-toggle test PASS; `mapgen/reach.py` 0 issues/0 warnings; `banned_words.py` 0 hits; `break_hunt.py` 0 findings (682 maps); `hub_spots.py --check` up to date (157 maps); `check_script_trainers.py` 0 missing; `story_zzz_new_story_lines.py` 0 changed; `line_length.py --check` 0 new; `kanban.py check` OK (42 active, 30 done); `check_brain.py --check` PASSED.
- **Locked Canon & Rules:** `CANON.md` + `story/00_WORLD_AND_STORY_BIBLE.md`. Line law: `<= 95` rendered chars / `<= 2` lines (`tools/audit/line_length.py`). Zero narration boxes (`WARNING:`-only). Sparing profanity tiers in World Bible §4. SPINE Rev 30: enemy Mega + Z allowed together. Active Antumbra faction: **The Veiled Synod** (`PF-12`).
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue)
1. **`PF-62` Pass 2 & `PF-52`:** Route I Ch12 & Ch19 full scenes, then Ch18 (26 lines + Rimed Sands camp breather `EX-17`) and Ch14 (31 lines) per `REVIEW 73.7` story floor, applying `CHARACTER_INTERACTION_CRAFT_STUDY.md` & `PF-57`.
2. **`PF-40`:** Voice `084_FestivalWeb_Words.rb` (~400 lines) with 2-speaker banter (`EX-07..12`), `<= 95` chars, stating fondness/anger rule aloud, and cleaning `:octave_four`/`:octave_all`.
3. **`PF-63`:** Draw 3-stage Altar Floor battle backdrop (`field_altar_floor`, `_2`, `_3`).
4. **`PF-13`–`PF-17`, remaining `PF-19`/`PF-23`:** Finish remaining voice/map continuity cleanup (Gym 14 Althea Greaves rename, non-brand Directorate spoken lines, `089_RuinReturns.rb`, Rask/Krell PBS proposal).
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
