# P0 Tileset Invisible-Wall Clearance & Reach / Gameplay Bug Fixes (M-1 + M-4)

- **Date:** 2026-12-05
- **Scope:** Gemini P0 items **M-1** & **M-4** from `PRISMFALL_COMPLETION_PLAN.md`

## 1. M-1 — Tileset Invisible Walls + Tile `19422` (`maps_out/tilesets_prismfall.json`, `maps_out/Data/Tilesets_prismfall.rxdata`)
- Across all 11 `PF Rejuv` tilesets (`50, 51, 52, 53, 55, 56, 57, 58, 59, 60, 61`):
  - Cleared `passages[t] = 0` on all **113** fully transparent (`opaque == 0`) Wave 3–13 tiles that had accidental `0x0f` blocking flags (preserved intentional invisible blocker tile `505` and Map 360 tiles `3157`/`3159`).
  - Set `priorities[19422] = 2` (matching its roof-peak twin `19421`) so players walk cleanly behind roof gables on Maps `249, 520, 521, 658, 900`.
- Rebuilt `maps_out/Data/Tilesets_prismfall.rxdata` (`export_tilesets_rxdata.py --check` passed) and verified `puzzle_check.py` (100% pass across Gyms 1–13 + dungeons).

## 2. M-4 — `reach.py` / `STANDON` Warnings & Gameplay Bugs
- **Tileset passage fixes (8 solid decor/crest tiles → `0x0f` across all 11 `PF Rejuv` tilesets):**
  - `[17911, 17912, 17758, 19313, 22928, 19290, 19291, 19292]` — fixes 6 Quay lamps on `100`, Silk seam/wall & Fallen log on `524`, 34 Frozen gusts on `568`, and waterfall crest lip on `360 (11..13, 45)` (+ 13 other maps).
- **Map layout & spec REACH/gameplay fixes (rebuilt with `--strict`, verified visually):**
  - **Map `145` (`halls_craft.py`, `145.npy`, `Map145.rxdata`):** Stopped stage curtains at `y=4..6` above wing doors `y=7..8`, cleared mid-side-aisle bouquets and rear-aisle urn blockers — both wing doors and rear cross-aisle now open.
  - **Map `249` (`cindervault_town.py`, `249.npy`, `Map249.rxdata`):** Removed blocking `hb_barrels` `(32,9)` and `wr_sacks` `(9,26)` unblocking East tenement forecourt & West lane (zero story-event disturbance).
  - **Map `390` (`gravenmoor_gym.py`, `390_gravenmoor_gym_entrance.yaml`, `Map390.rxdata`):** Moved the 4 Chapel Candles 1 tile outward so `Morwens Prayer Lectern` at `(19,15)` is reachable from all 4 sides.
  - **Maps `394` & `454` (`gravenmoor_gym.py`, `gloaming_gym.py`, `454_gloaming_gym_arena.yaml`):** Dropped nonexistent `pfm_gym_win`, duplicate `pbMEPlay("Badge get")`, and stale `double: true` in `394` layout generator.
  - **Map `521` (`521_windfall_row.yaml`):** Fixed `pbMoveTutorChoice(:HEADBUTT)` → `pbMoveTutorChoose(:HEADBUTT)`.
  - **Map `541` (`routes_craft.py`, `541_grey_saltings.yaml`):** Added `setBattleRule("cannotRun")` before all 3 Crabrawler bouts on `Ring Boss`.
  - **Maps `522` & `525` (`orchard.py`, `522_glassed_orchard.yaml`, `525_gossamer_deepwood.yaml`):** Removed `through: true` on sleeping page 2 of `Glassed Wurmple` & `Glassed Masquerain`; added `setBattleRule("cannotRun")` to `Glassed Masquerain`.

## 3. Verification & Claude Follow-Up
- **Full `mapgen/reach.py` (all 484 maps):** **`0 REACH problem(s) on exact maps; 6 warnings`** (down from 30 warnings — only Map `154`'s 5 approximate puzzle events and Map `100`'s 3 `story_early.py` pier NPCs remain).
- **For Claude:**
  - `mapgen/reach.py` `KNOWN` table can now remove Maps `145` and `249` (both clean with 0 REACH issues).
  - Map `100`'s 3 pier NPCs (`Boy (pier)`, `Boy's Mother (pier)`, `Woman with crate (pier)`) are set `through=True` in `story_early.py:408` — left untouched since `story_early.py` is Claude-owned.
