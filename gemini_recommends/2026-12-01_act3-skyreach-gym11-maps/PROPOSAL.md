# Proposal — Act 3 Batch 3J: Skyreach City & Odessa's Stormfront Gym 11 (11 Maps: `320–326, 330–333`)

**Date:** 2026-12-01  
**Author:** Gemini (Act 3 World-Building & Gym Pipeline)  
**Independent Critic Verdict:** **PASS — `11/11` Maps Pass (`0` P0, Mean `9.23 / 10`, Pass 2 Certified)**  
**Build & Roundtrip Proof:** `build.py --strict --only 320..333` (`11 maps; 0 warnings`), `verify.py roundtrip` (`11/11` byte-identical), `190/190` compiled Ruby blocks pass `/usr/bin/ruby -c`, `0` Claude-owned paths touched.

---

## 1. Delivered Maps (`11` Maps — Complete Skyreach Ward + Gale Post Gym 11)

| ID | Name | Tileset | Field | Critic Pass 2 | Highlights |
|---:|---|---|---|---:|---|
| **320** | Skyreach - Mast Ward | TS 60 | `:STORMFRONT` | **8.8 / 10** | Cliff-gantry Skyreach hub, real sealed building doors (`PG.blocker`), dual-tile Mandate Arch Screen `(24..25,16)`, Dead-Letter Door `(15,30)`, plaques `(22,30)` & `(28,30)`, full-width connections to `321–326` & `330`. |
| **321** | Skyreach Pokémon Center | TS 34 | Indoor | **9.4 / 10** | Nurse Joy, PC, CRT `Mandate Arch Screen` `(9..10,0..1)`, easel `Wardens Circular Board` `(12,4..5)`, Chapter 12 reactive dialogue (`V133`). |
| **322** | Skyreach Mart | TS 34 | Indoor | **9.3 / 10** | Dual-clerk Skyreach Mart with open south L-counter walkthrough `(1..2,5)` and Chapter 12 reactive stock/NPCs. |
| **323** | Skyreach - Lower Gantries | TS 60 | `:STORMFRONT` | **9.0 / 10** | Vertical gantry docks, working cargo lift `(17,6)`, Dead-Letter Door `(6,10)`, SE chasm cargo barge `(21,45)`, links to `326`. |
| **324** | Skyreach - Skybridge Ward | TS 60 | `:STORMFRONT` | **9.1 / 10** | Symmetrical suspension skybridge spanning the storm chasm, Dead-Letter Door `(6,12)`, plaques `(42,11)`, curbed alpine planter, links to `325`. |
| **325** | Gale Post Hall | TS 34 | Indoor | **9.3 / 10** | Postmaster Halloran with 3 counter-relay triggers `(11..13,8)`, East Balcony carpet `(14..22,10)` open to bollard-framed portal `(23,10)`, timber lectern Dispatch Board, Chapter 12 (`V133 >= 5`) reactive lines. |
| **326** | Skyreach - Smugglers' Gantry | TS 60 | `:STORMFRONT` | **8.6 / 10** | Hidden cliff berth, moored skiff `(2,1)` clear of mast `(3,6)`, intact `hb_crane`, dark-iron rain puddle surround `(13..15,16..18)`. |
| **330** | Skyreach Gym - Entrance | TS 60 | `:STORMFRONT` | **9.5 / 10** | Hangar TEACH room (`S458` wind-vane flip from headwind to tailwind, glowing cyan wind-lane strip & indicator lamps, Kit intro). |
| **331** | Skyreach Gym - Puzzle Room 1 | TS 60 | `:STORMFRONT` | **9.5 / 10** | Gust Deck TWIST room: 5 strictly disjoint platforms (`P0..P4`, `P4` isolated above `y=6` chasm), transparent dark-steel vane linkages, exact **14-action** shortest BFS across 34 states (`0` softlocks, `0` foot bypasses). |
| **332** | Skyreach Gym - Puzzle Room 2 | TS 60 | `:STORMFRONT` | **9.3 / 10** | Mail Chute COMBINE + Dead-Letter Archive Mastery: 3-sack Sokoban with exact verbatim Kit Hint 3/3 replay proven on compiled `.rxdata` (`(10,16)` & `(10,15)` recovery, `0` wall-pin), `S456` one-way shutter guard (`PBMoveRoute::BACKWARD`), 4-kingdom Archive Mastery (`V455` bitmask, `S457`) on flush `y=4` Archive deck. |
| **333** | Skyreach Gym - Warden Arena | TS 60 | `:STORMFRONT` | **9.7 / 10** | Warden Odessa Gale single battle on `:STORMFRONT` (`Prismfall.gym_battle(pfm_gym(:LEADER_ODESSA), double: false)`), awards **Badge 11 (Gale Badge)** + **TM58** + `V133 = 5`, plus post-win hangar shortcut back to `330`. |

---

## 2. Flags Registered in `mapgen/flags.yaml` (`0` Collisions)

All 14 Gym 11 switches & variables are registered in `mapgen/flags.yaml` and exported into `maps_out/Data/system_prismfall.txt` via `mapgen/export_tilesets_rxdata.py`:

- **Switches:** `G11_L1 (355)`, `G11_L3 (357)`, `G11_L4 (358)`, `G11_L5 (359)`, `G11_L6 (455)`, `G11_CHUTE_DONE (456)`, `G11_ARCHIVE_DONE (457)`, `G11_TEACH_VANE (458)`
- **Variables:** `G11_HINT_331 (355)`, `G11_HINT_332 (356)`, `G11_CHUTE_E (357)`, `G11_CHUTE_N (358)`, `G11_CHUTE_W (359)`, `G11_ARCHIVE_BITS (455)`
- **Story Reads/Writes:** Reads `V133` (`CH12_STEP`) for Chapter 12 reactive dialogue; Odessa arena sets `V133 = 5` on Badge 11 win (safe for Claude's future `story_ch12.py` layer).

---

## 3. Claude Integration Notes (Claude-Owned Paths Untouched)

1. **`pbs/town_map.txt:158` (`H2` — Skyreach Fly Point):**
   Skyreach's town-map entry currently lacks a Fly destination coordinate. Recommended addition once convenient:
   - Append `,,320,8,19` to Skyreach's entry in `pbs/town_map.txt:158` (verified dry, passable, non-event arrival tile `(8, 19)` right in front of `Map 321` Skyreach Pokémon Center's entrance on `Map 320` Mast Ward).
2. **`mapgen/puzzles/` Solver Optional Follow-Up:**
   Both `331` (exact 14-action BFS across 34 states) and `332` (3-sack Sokoban + Kit Hint 3/3 verbatim replay + 4-kingdom Archive bitmask) are statically verified inside `mapgen/layouts/skyreach_gym.py`; Claude is welcome to mirror them into `mapgen/puzzles/` alongside `pit.py` / `heartgarden.py` / `infirmary.py`.
3. **Outbound Unbuilt Connections:**
   Any exits to not-yet-built Chapter 12 surrounding routes remain safely guarded so players cannot warp into blank maps.
