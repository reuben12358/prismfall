# Act III Batch 6I Proposal — Isenmar, Cloudstair & Anchorhold (`435 -> 447` Certified Maps)

- **Date:** 2026-12-03
- **Role:** Act III Batch 6I Map Architect
- **Target Maps (12 Grand v2 Maps):** `708, 712, 720, 721, 723, 724, 725, 726, 728, 730, 731, 732` (advances Prismfall to **447 certified maps**, leaving only 30 active maps across the entire game!)
- **Proof Sheet 247:** `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/247_batch6i_isenmar_cloudstair_anchorhold_proof.png` (`1280x4578px`, 4x3 full-map overviews + 18 live 1:1 `512x384` arrival & hero-landmark viewports with live sprites)

---

## 1. Delivered Layout Modules, Specs & Raw Tile Arrays

1. [`mapgen/layouts/batch6i_isenmar_bride_whalebone.py`](file:///home/antigravity/reuben12358/prismfall/mapgen/layouts/batch6i_isenmar_bride_whalebone.py) — `708, 712, 720, 721` (includes explicit exhaustive BFS solver `verify_bride_grove_bfs()`)
2. [`mapgen/layouts/batch6i_cloudstair_grotto.py`](file:///home/antigravity/reuben12358/prismfall/mapgen/layouts/batch6i_cloudstair_grotto.py) — `723, 724, 725, 726` (includes explicit exhaustive BFS solvers `verify_ebbmouth_grotto_bfs()`, `verify_cloudstair_inner_bfs()`, and `verify_cloudstair_vertical_bfs()`)
3. [`mapgen/layouts/batch6i_stillwater_anchorhold.py`](file:///home/antigravity/reuben12358/prismfall/mapgen/layouts/batch6i_stillwater_anchorhold.py) — `728, 730, 731, 732` + Proof Sheet 247 renderer (`--proof`)

- **Specs written (12/12):** `mapgen/specs/{708_the_bride_grove,712_the_whalebone_road,720_the_thanes_sled_road,721_the_mast_glacier,723_ebbmouth_sea_grotto,724_cloudstair_lower,725_cloudstair_inner,726_cloudstair_summit,728_stillwater,730_anchorhold,731_anchorhold_pc,732_the_tetherline}.yaml`
- **Raw tile arrays saved (12/12):** `mapgen/data/raw/{708,712,720,721,723,724,725,726,728,730,731,732}.npy`
- **Compiled & synced engine Data (12/12 Ruby `Marshal.load` OK):** `maps_out/Data/Map{708,712,720,721,723,724,725,726,728,730,731,732}.rxdata` synced to `/home/antigravity/pf_engine_run/game/Data/`

---

## 2. Grand v2 Rubric & Build Table (`build.py --strict` — 0 Warnings, 0 Errors, 0 Rubric FAILs)

| Map | Name | Size | TS | Field | Events | L2% (`>=55`) | L3% (`>=20`) | Bare% (`<=35`) | Bare3x3% (`<=13`) | Stacks% (`>=10`) | Mirror% (`<=15`) | Status / Special Gate |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| **708** | The Bride Grove | `56x52` | 53 | `:BLEED` | 31 | `55.9` | `30.4` | `25.3` | `4.5` | `38.3` | `10.1` | **PASS** (`GATE ok` 1136 cells, BFS 65 states, Ch10 Ogerpon & Loyal Three, Postgame Shrine) |
| **712** | The Whalebone Road | `72x120` | 52 | `:SNOWY_MOUNTAIN` | 25 | `75.1` | `32.7` | `22.2` | `9.9` | `15.4` | `12.2` | **PASS** (9 whalebone arches, Blank 9th Arch `S853`, Juno Speech #3 `S854`, 4 PBS trainers) |
| **720** | The Thane's Sled-Road | `140x72` | 52 | `:SNOWY_MOUNTAIN` | 33 | `69.9` | `31.8` | `26.5` | `11.5` | `12.7` | `13.2` | **PASS** (War-sled convoy, Harpooner beat, Ice-Locked Shipwreck `S855`, 4 PBS trainers) |
| **721** | The Mast Glacier | `72x130` | 52 | `:SNOWY_MOUNTAIN` | 28 | `84.3` | `35.3` | `15.1` | `3.7` | `13.6` | `9.9` | **PASS** (Ice-anchored airship forest, Crevasse Wreck `S856`, exact `921` crossroads, 3 PBS trainers) |
| **723** | Ebbmouth Sea Grotto | `48x46` | 57 | `:WATER_SURFACE` | 27 | *cave* | *cave* | *cave* | *cave* | *cave* | *cave* | **PASS** (`2x GATE ok` Weir A 238 / Weir B 216, BFS 6 states, `SLOWBRONITE`, 5 PBS trainers) |
| **724** | Cloudstair - Lower | `60x58` | 60 | `:STORMFRONT` | 22 | *sky* | *sky* | *sky* | *sky* | *sky* | *sky* | **PASS** (4 stacked 5-6 row sky terraces, `RockClimb(6)`, Supply Winch `S860`, 2 PBS trainers) |
| **725** | Cloudstair - Inner | `48x46` | 57 | `:CAVE` | 20 | *cave* | *cave* | *cave* | *cave* | *cave* | *cave* | **PASS** (`GATE ok` 551 cells, BFS 13 states, 2-Damper Wind-Shutter, `cvS4_i6` rock, 2 PBS trainers) |
| **726** | Cloudstair - Summit | `48x46` | 60 | `:STORMFRONT` | 21 | *sky* | *sky* | *sky* | *sky* | *sky* | *sky* | **PASS** (Exact `320` gate, `RockClimb(6)`, `FLYINIUMZ` + Braviary, Relay Box `S863`, 2 PBS trainers) |
| **728** | Stillwater | `48x46` | 52 | `:BLEED` | 13 | `76.9` | `36.9` | `19.8` | `4.8` | `34.2` | `9.0` | **PASS** (Stopped Waterfall `fw_fall`, Mirror-Lake, Cryogonal, Echo Relic `S864`, Trainer Runa) |
| **730** | Anchorhold | `68x60` | 52 | `:SNOWY_MOUNTAIN` | 22 | `72.2` | `40.9` | `21.7` | `6.5` | `30.8` | `14.0` | **PASS** (`T730_PC`, `HealingSpot [730,18,35]`, `ZE_COURIER` Klefki `S865..866`, Larch Boarding `S867`) |
| **731** | Anchorhold PC | `21x16` | 34 | *interior* | 14 | *pckit* | *pckit* | *pckit* | *pckit* | *pckit* | *pckit* | **PASS** (`BFS=157`, `c80=11`, `shad=31`, `pg=0`, `ot=0`, `void=0px` at `(10, 10)`) |
| **732** | The Tetherline | `130x64` | 60 | `:STORMFRONT` | 24 | *sky* | *sky* | *sky* | *sky* | *sky* | *sky* | **PASS** (Exact `323` Cable Lift, suspended grate sky-bridges, `ALTARIANITE`, Unused Mast `S868`, 3 PBS trainers) |

---

## 3. Exhaustive BFS Puzzle & Verticality Proofs (`0` Bypasses, `0` Soft-Locks)

1. **`708` The Bride Grove — 6-Node Root-Resonance Safe Corridor (`verify_bride_grove_bfs()`):**
   - **Mechanic:** Six runaway Bleed Root-Nodes (`S846..S851`) in the outer Petal-Ring calm the Sweetrot-Pink Veil Barrier (`S845`) sealing the Central Root-Hollow & 12x12 Bride Tree Sanctuary. Honors canon Puzzle Skip (`S301`).
   - **BFS Proof:** `65` reachable states explored (`2^6` outer bitmasks + unlocked hollow), shortest solution `7` actions (6 nodes + entry), `0` bypasses, `0` soft-locks.
   - **Compiler Gate:** `GATE ok   708 708 Bride Grove 6-Node Bleed Veil Gate: shut (1136 cells reachable from [[14, 3]], none on the sealed side)`.
2. **`723` Ebbmouth Sea Grotto — 2-Valve Tidal Sluice (`verify_ebbmouth_grotto_bfs()`):**
   - **Mechanic:** West Ebb-Valve (`S857`) lowers Tidal Weir A (West -> East Gallery); East Flood-Valve (`S858`) lowers Tidal Weir B (draining the North Tide-Pool Sanctuary to expose hidden Mega Stone `SLOWBRONITE` + Slowbro). Honors `S301`.
   - **BFS Proof:** `6` reachable states, shortest solution `4` actions, `0` bypasses, `0` soft-locks.
   - **Compiler Gates:** `GATE ok   723 Tidal Weir A: shut (238 cells from [[24, 42]])` & `GATE ok   723 Tidal Weir B: shut (216 cells from [[35, 23]])`.
3. **`725` Cloudstair - Inner — 2-Damper Wind-Shaft Puzzle (`verify_cloudstair_inner_bfs()`):**
   - **Mechanic:** West Chimney Damper (`S861`) + East Chimney Damper (`S862`) unlatch the North Summit Wind-Shutter guarding the stair up to `726 Cloudstair Summit`. Honors `S301`.
   - **BFS Proof:** `13` reachable states, shortest solution `7` actions, `0` bypasses, `0` soft-locks.
   - **Compiler Gate:** `GATE ok   725 Cloudstair Inner 2-Damper Wind-Shutter: shut (551 cells reachable from [[23, 40]], none on the sealed side)`.
4. **`724` & `726` Cloudstair Vertical Ascent (`verify_cloudstair_vertical_bfs()`):**
   - **Mechanic:** 4 stacked 5–6 row sky terraces on `724` with switchback stairs, Supply Winch shortcut (`S860`), and `RockClimb(6)` piton faces (`022_RockClimb.rb`); `726` links South Spire Door -> West RockClimb / Main Ascent -> exact `320` Mast Ward Gate + NE Wind-Scoured Ledge (`FLYINIUMZ` + Braviary) + Searchlight Relay Box (`S863`).
   - **BFS Proof:** `724` `4/4` vertical tiers reachable + `726` `10` reachable route/collectible states, `0` soft-locks.

---

## 4. Bidirectional Warp Alignment (`32/32` Landings Verified Passable)

- **All 7 pre-existing incoming warps from built maps matched to the exact tile & direction (+ `160` Ebbmouth):**
  - `294 (19..20, 35)` <-> **`708 The Bride Grove (14, 3, down)`** (`708` `(13..15, 1)` -> `294 (19, 34, up)`)
  - `303 (16..19, 22)` <-> **`712 The Whalebone Road (36, 4, down)`** (`712` `(34..38, 1)` -> `303 (17, 21, up)`)
  - `705 (26..28, 5)` <-> **`712 The Whalebone Road (36, 116, up)`** (`712` `(34..38, 119)` -> `705 (27, 6, down)`)
  - `304 (45, 18..22)` <-> **`720 The Thane's Sled-Road (2, 36, right)`** (`720` `(0, 34..38)` -> `304 (44, 20, left)`)
  - `921 (0, 33..37)` <-> **`721 The Mast Glacier (36, 65, left)`** (`721` `(71, 63..67)` -> `921 (2, 35, right)`)
  - `320 (18..21, 47)` <-> **`726 Cloudstair Summit (14, 3, down)`** (`726` `(13..15, 1)` -> `320 (19, 46, up)`)
  - `323 (13..16, 47)` <-> **`732 The Tetherline (60, 4, down)`** (`732` `(58..62, 1)` -> `323 (14, 46, up)`)
  - `160 Ebbmouth` <-> **`723 Ebbmouth Sea Grotto (24, 42, up)`** (`723` `(23..25, 44)` -> `160 (50, 37, up)`)
- **All internal Batch 6I bidirectional links (`100%` passable):**
  - `720 (32..36, 1)` <-> `728 (24, 41)` & `728 (22..26, 45)` -> `720 (34, 3)`
  - `720 (139, 34..38)` <-> `721 (2, 98)` & `721 (0, 96..100)` -> `720 (137, 36)`
  - `721 (34..38, 1)` <-> `730 (32, 55)` & `730 (30..34, 59)` -> `721 (36, 3)`
  - `730 (18, 34) T730_PC` <-> `731 (10, 14)` (`HealingSpot: [730, 18, 35]`)
  - `730 (28, 12)` Gale Post Airship <-> `732 (8, 34)` & `732 (7, 33)` Loader Shuttle -> `730 (28, 13)`
  - `732 (129, 30..34)` <-> `724 (3, 48)` & `724 (1, 46..50)` -> `732 (126, 32)`
  - `724 (28..30, 5)` <-> `725 (23, 39)` & `725 (22..24, 42)` -> `724 (29, 7)`
  - `725 (22..24, 7)` <-> `726 (23, 40)` & `726 (22..24, 43)` -> `725 (23, 9)`

---

## 5. Fresh Switch Allocations (`S845..S868` — Strictly Above Prior Max `S844`, 0 Collisions)

| Switch | Map | Purpose |
|---|---|---|
| `S845` | 708 | Bride Grove Central Root-Hollow Veil Barrier lowered (unlocked when `S846..S851` all ON) |
| `S846..S851` | 708 | Six Bleed Root-Resonance Nodes N0..N5 calmed in outer Petal-Ring |
| `S852` | 708 | Secret Ogerpon Biscuit-Hollow relic cache (`MIRACLESEED` + `BIGROOT`) |
| `S853` | 712 | Secret Blank 9th Arch inner carving (`NEVERMELTICE` + `PEARLSTRING`) |
| `S854` | 712 | Juno's 3rd Thane-Speech Rehearsal completed |
| `S855` | 720 | Secret Ice-Locked Shipwreck cache (`MYSTICWATER` + `ICESTONE`) |
| `S856` | 721 | Secret Crevasse Airship-That-Never-Left cache (`METALCOAT` + `STARPIECE`) |
| `S857` | 723 | Ebbmouth Sea Grotto West Ebb-Valve (drains Tidal Weir A) |
| `S858` | 723 | Ebbmouth Sea Grotto East Flood-Valve (drains Tidal Weir B -> North Tide-Pool `SLOWBRONITE`) |
| `S859` | 723 | Deep Grotto Sea-Glass Coffer (`DEEPSEATOOTH` + `DEEPSEASCALE`) |
| `S860` | 724 | Cloudstair Lower Piton Supply Winch shortcut latched |
| `S861` | 725 | Cloudstair Inner West Chimney Damper closed |
| `S862` | 725 | Cloudstair Inner East Chimney Damper closed (with `S861`, unlatches Summit Wind-Shutter) |
| `S863` | 726 | Cloudstair Summit Directorate Searchlight Relay Box jammed |
| `S864` | 728 | Stillwater Hanging Waterfall Suspended-Moment Echo Shrine (`PRISMSCALE` + `ICESTONE`) |
| `S865` | 730 | `ZE_COURIER` ("Cut Loose") quest accepted from Anchor-Smithy Pilot |
| `S866` | 730 | `ZE_COURIER` resolved -> EventMon **Klefki Lv 50 `PRANKSTER`** (`ZE_KLEFKI`) or Meridian branch |
| `S867` | 730 | Ch11 Close **"LARCH SPEAKS TONIGHT"** boarding triggered (`V132: 9 -> 10`, `V102 = 12`) |
| `S868` | 732 | Secret Unused Tether-Mast Maintenance Cradle cache (`SHARPBEAK` + `AIRBALLOON`) |

- **Canonical Story/Trial/Boss Hooks Wired:** `pf_choose(:ch10_ogre, :ogre/:hesitate)`, `Prismfall.game_over(:GO_LOYAL)`, `Prismfall::Bosses.loyal_three`, `S125`, `S127`, `S165`, `S223`, `S301`, `V102`, `V106`, `V131`, `V132`, Postgame `pf_trial_talk(:PG_JUNO_BRIDE_TREE / :PG_BRIDE_TREE_OGRE / :PG_STONE_NORTH / :PG_STONE_EAST / :PG_STONE_SOUTH)`.
- **Canonical Collectibles & EventMons Wired:** Hidden Mega Stone `SLOWBRONITE` (`723`, badges >= 10, `L2 == 0`), Hidden Z-Crystal `FLYINIUMZ` (`726`, badges >= 10, `L2 == 0`), Visible Mega Stone `ALTARIANITE` (`732`, badges >= 10, `Object ball`), EventMon **Klefki Lv 50 `PRANKSTER`** (`730`, `ZE_COURIER`).

---

## 6. Verification Gates & Visual Self-Audit Results (100% PASS)

- **`build.py --strict --no-preview 708..732`:** `12 maps; 0 warnings; 0 errors; 0 rubric FAILs; 4/4 GATE ok (708, 723 Weir A & B, 725)`
- **Ruby `Marshal.load`:** `12/12 OK` (all 12 compiled `.rxdata` synced to `/home/antigravity/pf_engine_run/game/Data/`)
- **Trainer Validation (`validate_map_trainers.py --base-pbs /home/antigravity/pf_engine_run/game/PBS --strict`):** `0` errors across all 12 Batch 6I maps (`27/27` PBS trainers verified valid + `Prismfall::Bosses.loyal_three`)
- **Case-Sensitive Sprite Audit (`$PRISMFALL_GFX/Characters/`):** `46` unique sprites checked, `0` missing
- **Walkable-on-Foot Water Audit (`tag in {5,6,7}` off bridges):** `0` tiles across all 12 maps
- **Bidirectional Warp Landing Audit:** `32/32` landings verified passable (`0` bad)
- **Portability & Hygiene Audit:** `12/12` `.npy` saved; `0` hardcoded `/home/antigravity/pf_engine_run` outside `PRISMFALL_GFX`; `0` standalone `nt_stump_big`; `0` switch collisions across `S845..S868`
- **Proof Sheet 247 Strip-by-Strip Visual Audit & Polish Applied:**
  1. Replaced `P6HC._assert_braziers_intact` with `_restore_brazier_flames(Lr, coords)` across all 3 scripts so every single `fw_brazier` displays roaring orange flame (`19229` on `L[2]`, `19230` on `L[1]`) rather than decapitated grey pedestals.
  2. Switched `725 Cloudstair Inner` `wall_kit` from brown wood `cvB4_i6` to cohesive purple-slate mountain rock `cvS4_i6`.
  3. Removed autumn orange leaf decals (`lm_wear0`) and black storm drains (`lm_wear2`) from TS 60 sky-marble routes `724`, `726`, and `732`, keeping subtle stone hairline wear (`lm_wear1`) with `east_shadows=False`.
  4. Added asymmetric coves, sea-ice stacks (`pf_seastack`/`pf_seastack2`/`pf_seaarch`), glacial crystal clusters (`cr_blue_t`/`cr_clear_t`/`cr_teal_t`), and full 10-tile transparent snow-decal canopy stacking across `712`, `720`, `721`, `728`, and `730`, bringing all 6 rubric-enabled outdoor maps cleanly to `0` rubric FAILs (`728` `mirror` dropped `20.4% -> 9.0%`, `730` `mirror` `17.5% -> 14.0%`, `720`/`721` `stacks` `8.2–8.6% -> 12.7–13.6%`).
  5. Separated `730` PC sign (`pf_pcsign` at `(23, 33..34)`) and flanking brazier (`(24, 35)`), centered `732` `ALTARIANITE` Pokéball cleanly at `(108, 22)` beside Altaria, and framed `728` Stopped Waterfall + Mirror-Lake + Reflection Islet together in Proof Sheet 247 (`strip_00..04` + `strip_03_final` visually inspected 100% clean).
