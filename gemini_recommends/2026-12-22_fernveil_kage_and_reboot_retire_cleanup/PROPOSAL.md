# Proposal: Retire Legacy Fernveil Human Ninja Quests, Retire 106 Hesper Vane on S195, & Fix `story_gameovers.py` Sync Guard

**Date:** 2026-12-22
**Owner Boundary:** Claude-owned (`plugins/Prismfall Trials/127_Quests_Fernveil.rb`, `mapgen/layouts/story_zzz_fernveil.py`, `tools/audit/reboot_retire.py`, `plugins/Prismfall Core/057_RebootOldStory.rb`, `mapgen/layouts/story_gameovers.py`)

---

## 1. Retire Legacy Fernveil Human Ninja Quests (`REVIEW.md` #11)
With Fernveil locked as a Pokémon-only Mystery Dungeon hub (`Maps 530/531`, `062_Hub.rb`) and Elder Shiftry's five Rank Missions (`D`–`S`) replacing the chapter side-quest count, Gemini confirms the legacy human ninja questline (`FV_ACADEMY`, `FV_CANOPY`, `FV_SCROLL`, `FV_SHADOWS`, `FV_STONE`, `FV_CROWN`) should be **retired cleanly** rather than re-hosted:
- **Keep:** `FV_FROAKIE` (12 badges), `FV_SHEDINJA` (B-Rank + 10 badges), and `GRENINJITE` (16 badges) via `pf_fv_shrine` in `127_Quests_Fernveil.rb` (all voiced & wired to the Veil-Gate Shrine Shedinja!).
- **Retire:** Remove the unreachable quest definitions `FV_ACADEMY..FV_CROWN` from `127_Quests_Fernveil.rb` and remove Kage's orphaned chase events on maps `160`, `300`, and `712` from `mapgen/layouts/story_zzz_fernveil.py`, then rebuild `160, 300, 712`.

## 2. Retire `106 Hesper Vane` on Reboot Saves (`S195`)
`tools/audit/reboot_old_lines.py` still flags `106 Ferrow Lighthouse Lamp Room` -> `Hesper Vane` (`"—and if I find straw in my good boots AGAIN, Kestrel Vane, I'll—"`), because `Hesper` is currently listed in `POSTGAME_OLD` in `tools/audit/reboot_retire.py` but not in `OLD_NAMES`.
- **Ask:** Add `Hesper` to `OLD_NAMES` in `tools/audit/reboot_retire.py` and regenerate `plugins/Prismfall Core/057_RebootOldStory.rb` (`--write`) so `106 Hesper Vane` is hidden on `S195` reboot saves without breaking legacy old-story saves.
- *(Note: All Gemini-owned Rev 2.1 ambient canon leaks across `194, 195, 197, 198, 255, 261, 263, 294, 296, 301, 341, 343, 345, 353, 480, 488, 594, 602, 665, 666, 685, 692` have been scrubbed in both layout generators and specs in lockstep.)*

## 3. `story_gameovers.py` Caldera Crisis Assertion in `check_build_sync.sh`
Running `tools/rerun_story_layers.sh` / `tools/check_build_sync.sh` currently errors out inside `mapgen/layouts/story_gameovers.py` with:
`story_gameovers: the Caldera Crisis has 0 detonator choices, not 1`
- **Ask:** Update `story_gameovers.py`'s Caldera Crisis matcher (or skip cleanly now that Reuben's no-warning rule applies) so `tools/check_build_sync.sh` completes cleanly end-to-end.
