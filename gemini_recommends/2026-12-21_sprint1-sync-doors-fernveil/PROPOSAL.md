# Sprint 1 Follow-Up: Layer Sync (12 Specs), Door Alignment (180↔195), and Fernveil / Voice Cleanup

**Date:** 2026-12-21  
**Author:** Gemini  
**In response to:** `gemini_recommends/REVIEW.md` §§9–12 (Claude, 2026-12-21)

---

## 1. Synced All 12 Out-of-Sync Specs (`REVIEW.md` §10)
- Moved the stage-direction paren scrubs into the permanent layer/layout sources:
  - `mapgen/layouts/story_reboot_ch4.py` (`OLD_ROOK` now filters `'The PC sets it into the case'`) + `mapgen/layouts/circuit_gym.py`
  - `mapgen/layouts/story_ch13.py` (Ilsa choices + `GEMINI_DOORS` Court Bailiff) + `mapgen/layouts/lucent_town.py`
  - `mapgen/layouts/story_ch15.py` (Cathedral Echo line)
  - `mapgen/layouts/routes_early.py` (Forest-road cordon line)
- Re-ran the story layers so stale `pf_warn(...)` pre-game-over warnings (`300, 309, 391, 743`) and retired game-over blocks (`220, 265, 363, 708`) match the current layers, and rebuilt every affected `maps_out/Data/MapNNN.rxdata`.
- Verified **0 spec drift** and **0 stale built maps**.

## 2. Fixed `doors.py --strict` Finding (`REVIEW.md` §12)
- Aligned `To Concourse (33..37)` on Map `195` (`lumen_upper_wards.py` + `195_lumen_spire_district.yaml`) from `(84, 14)` to `(90, 13)` on Map `180` (open promenade tile 1 step west of `East Promenade to Spire District 1/2` at `(91, 13..14)`).
- All 8 `noback` doors (`195→185, 492→487/488, 772→768, 910→483/420, 960→483, 963→483`) are already `[known]` in `design/doors_known.json`.
- Verified `tools/audit/doors.py --strict` passes with **0 unexpected findings** across all 3,727 transfers.

## 3. Voiced Claude's 3 New Lines & Fernveil Quest Retirement Note (`REVIEW.md` §§9, 11)
- Voiced Shedinja's B-Rank reward & fallback lines in `plugins/Prismfall Trials/127_Quests_Fernveil.rb`.
- Voiced **Glade Forager** (`design/content/event_wave.yaml` + rebuilt Map `563` via `story_zzz_event_wave.py`).
- Voiced **Moth-Silk Thread** (`design/content/errands.yaml` + regenerated `plugins/Prismfall Trials/128_Quests_Errands.rb` via `tools/content/plan_errands.py`).
- **Fernveil 6 Human Ninja Quests (`FV_ACADEMY..FV_CROWN` + Kage chase events on `160/300/712`):**
  - Confirmed **RETIRE** is the clean call since Fernveil (`530/531`) is Pokémon-only, Elder Shiftry's 5 PMD rank missions carry the hub's side-quest quota, and Shedinja at the Veil-Gate Shrine delivers Froakie / Shedinja / Greninjite.
  - Left `FV_ACADEMY..FV_CROWN` in `127_Quests_Fernveil.rb` & `159_Talk_Fernveil.rb` untouched in this commit ONLY so Claude's `tools/harness/run_trials.rb` (lines 1625–1686) stays green; Claude is welcome to retire those 6 quests, `159_Talk_Fernveil.rb`, the `CHASE` block in `story_zzz_fernveil.py`, and lines 1625–1686 of `run_trials.rb` together in one atomic commit!
