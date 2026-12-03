# Act II/III Batch 6E: Ashkaar Volcano, Mt. Cinder (The Cinderhorn) & Volcanic Waystations

**Date:** 2026-12-02  
**Milestone:** 12 Grand v2 Maps Built & Certified → **399 Certified Maps** (`maps_out/Data/Map*.rxdata`)  
**Architecture Standard:** `prismfall-map-v2` (5-row cliffs, `depthkit` directional cast shadows & wall-base AO, 1:2:3 silhouettes, `21x16` bespoke `pckit` Pokémon Centers with `0px` void & unobstructed 7-wide counters, exact `cx=27` summit symmetry, 1:1 `512x384` visual verification)

---

## 1. Deliverables & Module Inventory

### Layout Modules
| Module | Maps Built | Highlights |
|---|---|---|
| [`mapgen/layouts/batch6e_ashkaar_waystations.py`](../../mapgen/layouts/batch6e_ashkaar_waystations.py) | `650`, `651`, `670`, `671`, `668` | Elowen/Ashkaar steaming hot-springs truce town (`650`), Ashkaar/Ossaria obsidian glassworks town (`670`), twin bespoke `21x16` `pckit` Centers (`651`, `671`), and the `:BLEED` cold-fire cascade sanctuary (`668` Emberfall) |
| [`mapgen/layouts/batch6e_ashkaar_highways.py`](../../mapgen/layouts/batch6e_ashkaar_highways.py) | `652`, `660`, `661`, `673` | Eternal-brazier Oath-Pyre military highway (`652`), sweeping 120-wide legion marching highway (`660` widened for live `240/243` arrival), Nadir ore-rail mountain pass (`661`), and forked black-lava coastal spit (`673` The Wyrmtongue) |
| [`mapgen/layouts/batch6e_cinderhorn_volcano.py`](../../mapgen/layouts/batch6e_cinderhorn_volcano.py) | `664`, `665`, `666` | 3-floor Mt. Cinder / The Cinderhorn volcano dungeon with exhaustive 2-mode BFS-verified multi-floor magma-sluice pressure puzzle (`V556`, `S556..S560`), Boss Druddigon (`664`), and symmetric `cx=27` Summit Caldera with Heatran Lv 70 & TM26 Earthquake (`666`) |

### Visual Proof Sheet
- Master Proof Sheet (`1080×5764`, 4×3 full-map overview grid + 24 clean 1:1 `512×384` live-sprite viewports):  
  `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/233_batch6e_ashkaar_cinderhorn_volcano_proof.png`

---

## 2. Complete 12-Map Certification Table

| ID | Map Name | Size | TS | Field | BGM | `HealingSpot` | Events | BFS Cells | `depthkit` Shadows | Trainers |
|---:|---|---|---:|---|---|---|---:|---:|---:|---:|
| **650** | Scaldwater | `74×56` | 60 | `ASHEN_WASTE` | Lerucean Town | `[650, 24, 16]` | 29 | 2,318 | 228 | 0 |
| **651** | Scaldwater Pokémon Center | `21×16` | 34 | *(none)* | Poke Center | `[650, 24, 16]` | 14 | 155 | 35 (`0px` void) | 0 |
| **670** | Glasswake | `76×56` | 61 | `ASHEN_WASTE` | Lerucean Town | `[670, 22, 16]` | 34 | 2,850 | 259 | 0 |
| **671** | Glasswake Pokémon Center | `21×16` | 34 | *(none)* | Poke Center | `[670, 22, 16]` | 14 | 154 | 35 (`0px` void) | 0 |
| **668** | Emberfall | `68×54` | 61 | `BLEED` | Radio - Lullaby | — | 15 | 2,383 | 151 | 1 |
| **652** | The Pyre Road | `80×56` | 61 | `ASHEN_WASTE` | Route 3 | — | 27 | 3,370 | 177 | 4 |
| **660** | The Ashmarch | `120×58` | 61 | `ASHEN_WASTE` | Route 3 | — | 39 | 5,278 | 214 | 3 |
| **661** | The Ironway | `80×56` | 60 | `MOUNTAIN` | Route 2 | — | 23 | 3,009 | 176 | 3 |
| **673** | The Wyrmtongue | `76×56` | 61 | `VOLCANIC` | Route 3 | — | 24 | 1,543 | 90 | 3 |
| **664** | The Cinderhorn 1F | `55×51` | 61 | `VOLCANIC` | Cave | — | 18 | 1,318 | 46 | 2 |
| **665** | The Cinderhorn 2F | `55×51` | 61 | `VOLCANIC` | Cave | — | 54 | 886 | 32 | 1 |
| **666** | The Cinderhorn Caldera | `55×51` | 61 | `VOLCANIC` | Cave | — | 52 | 1,834 | 31 (`cx=27` exact) | 1 |

*Note on `660` The Ashmarch dimensions:* Widened from `84×58` to `120×58` specifically so pre-existing built neighbors `240` Cindervault Forge and `243` Caldera Gate—both of which transfer directly into `660` at `(118, 36, left)`—land on a spotless East Pass roadway.

---

## 3. Live Bidirectional Transfers & Neighbor Handshakes

### Verified Handshakes with Existing Built Maps (`240`, `243`, `924`, `927`)
| Source Map & Trigger | Destination & Landing | Reverse Link |
|---|---|---|
| `652` The Pyre Road `(63..67, 0)` | `243` Caldera Gate `(19, 21, up)` *(passable)* | `243` → `652 (65, 6, down)` *(spotless)* |
| `660` The Ashmarch `(119, 34..38)` | `243` Caldera Gate `(2, 14, right)` *(passable)* | `240` & `243` → `660 (118, 36, left)` *(spotless)* |
| `673` The Wyrmtongue `(30..35, 0)` | `927` Cinder Cape Warfort `(25, 57, up)` *(passable)* | `927` → `673 (32, 2, down)` *(spotless)* |
| `670` Glasswake `(0, 27..31)` | `924` Ashkaar Siege Camp `(52, 20, left)` *(passable)* | One-way ready for future `924` east gate wiring |

### Internal Live Cross-Links Within Batch 6E
| From | Trigger Coords | To | Landing Coords |
|---|---|---|---|
| `650` Scaldwater | `(24, 15)` `T650_PC` | `651` Scaldwater PC | `(10, 14, up)` ↔ exit `(9..11, 15)` → `650 (24, 16, down)` |
| `650` Scaldwater | `(73, 28..32)` | `652` The Pyre Road | `(2, 46, right)` ↔ `(0, 44..48)` → `650 (71, 30, left)` |
| `660` The Ashmarch | `(0, 34..38)` | `661` The Ironway | `(77, 30, left)` ↔ `(79, 28..32)` → `660 (2, 36, right)` |
| `660` The Ashmarch | `(92..94, 50)` | `664` Cinderhorn 1F | `(27, 46, up)` ↔ `(26..28, 48)` → `660 (93, 52, down)` |
| `660` The Ashmarch | `(104..107, 4)` | `668` Emberfall | `(2, 28, right)` ↔ `(0, 26..30)` → `660 (105, 6, down)` |
| `664` Cinderhorn 1F | `(26..28, 6)` | `665` Cinderhorn 2F | `(27, 44, up)` ↔ `(26..28, 46)` → `664 (27, 8, down)` |
| `665` Cinderhorn 2F | `(26..28, 6)` | `666` Cinderhorn Caldera | `(27, 44, up)` ↔ `(26..28, 46)` → `665 (27, 8, down)` |
| `670` Glasswake | `(22, 15)` `T670_PC` | `671` Glasswake PC | `(10, 14, up)` ↔ exit `(9..11, 15)` → `670 (22, 16, down)` |
| `670` Glasswake | `(75, 26..30)` | `673` The Wyrmtongue | `(2, 46, right)` ↔ `(0, 44..48)` → `670 (73, 28, left)` |

### Frontier Border Stubs (For Future Batches)
- `650` Scaldwater South-West `(14..18, 55)` → Lake Sallow ferry landing (suspended-ferry lore message)
- `660` The Ashmarch North `(58..63, 0)` & `670` Glasswake South `(35..40, 55)` → Cinderglass Barrens (`662/663` unbuilt)
- `661` The Ironway West `(0, 38..42)` → Leach Ford / Wormwood Lea (`640s` Elowen pass)

---

## 4. Cinderhorn Multi-Floor Magma-Sluice Puzzle & BFS Proof (`664`–`666`)

Faithfully implements [`design/DUNGEON_PUZZLES.md`](../../design/DUNGEON_PUZZLES.md) (L461–485) with canonical pressure variable **`V556`** (range `0..5`, blowout at `≥ 5`) and drained-pool switches **`S556..S560`** (`B1`, `B2`, `C1`, `C2`, `C3`), plus two pressure bleeder valves (`S780` 2F Primary Bleeder `-3` behind Pool `B2`, and `S781` 1F Deep-Tube Bleeder `-1` in NW Lava Tube) and `S301` (`PUZZLE_SKIP`) support.

### Valve Cost & Blowout Rules
- **1F Vent Valves:** `B1` (`S556`, `+1` pressure, drains 2F Center Sluice to Upper Hub), `B2` (`S557`, `+1` pressure, drains 2F East Sluice to the 2F Primary Bleeder Chamber).
- **2F Vent Valves:** `C1` (`S558`, `+1` pressure, drains Caldera West Mastery Bridge to `TM26 Earthquake` + `STARPIECE`), `C2` (`S559`, `+1` pressure, drains Caldera South Rim Bridge), `C3` (`S560`, `+2` pressure, drains Caldera Inner Core Altar Basin to Heatran & Summit Brazier).
- **Blowout (`V556 ≥ 5`):** Screen shake (`$game_screen.start_shake`), flash, vent eruption SFX, and clean state reset of all pools + bleeders to `base_p` (`2` if Cindervault Vented `V110 == 1`, else `0`), guaranteeing zero soft-locks.

### Exhaustive 2-Mode BFS Proof Results (Printed on Every Build)
| Mode | Starting Pressure (`V556`) | Reachable States | Bypasses | Soft-Locks | Summit Min Actions | Mastery (`TM26` + Summit) Min Actions |
|---|---:|---:|---:|---:|---|---|
| **Normal (`V110 != 1`)** | `0` | 215 | **0** | **0** | **5** (`B1 → 2F → C2 → C3(+2) → Caldera`, `p=4`) | **7** (`B1 → bleed_1F(-1) → 2F → C1 → C2 → C3(+2) → Caldera`, `p=4`) |
| **Vented (`V110 == 1`)** | `2` | 114 | **0** | **0** | **7** (`B1 → B2 → 2F → bleed_2F(-3) → C2 → C3(+2) → Caldera`, `p=4`) | **9** (`B1 → B2 → bleed_1F(-1) → 2F → bleed_2F(-3) → C1 → C2 → C3(+2) → Caldera`, `p=4`) |

---

## 5. Canonical Flags, Quests, Static Encounters & Items

### Story Variables & Global Flags Referenced
- `V110` (`CINDERVAULT_STATE`): Raises Cinderhorn base magma pressure from `0` → `2` when `== 1` (Vented) and shifts volcano/waystation NPC dialogue.
- `V122` (`WAR_STATE`): Dynamic legion patrol, border tension, and supply dialogue across `650`, `652`, `660`, `670`, `673`.
- `V129` (`CH8_STEP`): Advances `1 → 2` when speaking with Larch at `650` Scaldwater Truce Bathhouse `(37, 16)`, and `2 → 3` at `652` The Pyre Road Oath-Gate `(39, 28)`.
- `S160` (`POSTGAME`): Unlocks Heatran Lv 70 awakening alongside `≥ 8` badges at `666` `(27, 17)`.
- `S301` (`PUZZLE_SKIP`): Allows pressure gauges to immediately open all Cinderhorn sluices for accessibility.

### Local Batch 6E Switches (`S777..S790`, 100% Collision-Free)
| Switch | Map | Event / Quest / Static Encounter | Reward / Outcome |
|---:|---:|---|---|
| `S777` | `650` | Truce of the Waters brawl (`(35, 30)` / `(37, 30)`) | `SOOTHEBELL` + `LAVACOOKIE` |
| `S778` | `650` | `AS_ASHES` Legion Quartermaster & Urn Houndour (`(58, 16)`) | `CHARCOAL` |
| `S779` | `652` | The Cold Oath-Pyre NW ridge secret (`(13, 9)`) | `SPELLTAG` + `FIREGEM` |
| `S780` | `665` | 2F Primary Bleeder Valve (`(44, 40)`, `-3` pressure) | Resets on blowout |
| `S781` | `664` | 1F Deep-Tube Bleeder Valve (`(12, 11)`, `-1` pressure) | Resets on blowout |
| `S782` | `664` | `AS_DRUDDIGON` Static Boss Druddigon Lv 40 (`(10, 27)`) | `DRAGONFANG` + Hearthguild Smith lore |
| `S783` | `666` | Static **Heatran** Lv 70 at `cx=27` Summit Altar (`(27, 17)`) | `HEATROCK` + `FIRESTONE` (`≥ 8` badges or `S160`) |
| `S784` | `668` | Static Cold-Fire **Alolan Marowak** Lv 42 (`MAROWAK` form 1, `(34, 24)`) | Encounter on `:BLEED` field |
| `S785` | `668` | Cold-Fire Shrine Relic (`(34, 22)`) | `NEVERMELTICE` + `CHARCOAL` |
| `S786`, `S790` | `670` | Glassblower's Apprentice 2-step obsidian-vein lens quest (`(38, 17)` ↔ `(65, 40)`) | `WIDELENS` |
| `S787` | `660` | Sweepers' Under-Road Tunnel secret (`(50, 23)`) | `SAFETYGOGGLES` |
| `S788` | `661` | Closed Spur Brake Lever secret (`(34, 12)`) | `METALCOAT` + `IRONBALL` |
| `S789` | `673` | Left-Fork Sea-Cave Lookout secret (`(13, 20)`) | `DRAGONFANG` |

### Verified PBS Trainers (18/18 Strict Pass)
- **`652` The Pyre Road (4):** `[TAMER, Kael]`, `[BURGLAR, Scorch]`, `[LASS, Asha]`, `[COOLTRAINER_M, Varro]`
- **`660` The Ashmarch (3):** `[HIKER, Tuff]`, `[CAMPER, Embry]`, `[BIRDKEEPER, Vesna]`
- **`661` The Ironway (3):** `[HIKER, Bruna]`, `[ENGINEER, Jory]`, `[CRUSHGIRL, Kerra]`
- **`673` The Wyrmtongue (3):** `[SAILOR, Marek]`, `[FISHERMAN, Ostap]`, `[COOLTRAINER_F, Ilka]`
- **`664` The Cinderhorn 1F (2):** `[BLACKBELT, Ragnar]`, `[HIKER, Magda]`
- **`665` The Cinderhorn 2F (1):** `[SUPERNERD, Wendel]`
- **`666` The Cinderhorn Caldera (1):** `[COOLTRAINER_M, Dorn]`
- **`668` Emberfall (1):** `[CHANNELER, Isaura]`

---

## 6. QA Verification & Visual Audit Record

1. **Strict Build:** `/usr/bin/python3 mapgen/build.py --strict --no-preview 650 651 652 660 661 664 665 666 668 670 671 673` → **`12 maps; 0 warnings`**.
2. **Engine Sync & Integrity:** Only the 12 new `Map*.rxdata` files synced to `/home/antigravity/pf_engine_run/game/Data/` (`MapInfos.rxdata` and `021_QuietWard.rb` untouched). SHA-256 **12/12 byte-identical**; Ruby `Marshal.load` **12/12 OK**.
3. **Trainer Audit:** `/usr/bin/python3 tools/validate_map_trainers.py --base-pbs /home/antigravity/pf_engine_run/game/PBS --strict` on the 12 maps → **`18 battle reference(s) in 12 map(s): 0 error(s), 0 warning(s)`**.
4. **Sprite Audit:** All **343 events / 561 pages / 121 sprite placements / 41 unique `character_name` keys** (including all 12 `Followers/*` species) verified exact case-sensitive match in `/home/antigravity/pf_engine_run/game/Graphics/Characters/` → **0 missing sprites**.
5. **1:1 Visual Polish Pass:** Inspected all 7 sliced strips of `233_batch6e_ashkaar_cinderhorn_volcano_proof.png`; resolved 5 subtle defects caught in Round 1 (replaced pink `gs_crust` salt patches on `650`/`661` with volcanic stone/steam, eliminated waterfall bottom dark bars on `650`/`661`, replaced Zenith circuit `cvZ5_e6` cliffs with natural basalt `cvA5_e6` across `668/652/660/673/666`, removed cyan neon `inlay_box` from `664`/`665`, exposed the glowing lava fissure under `673`'s north grate bridge) and re-verified every panel cleanly at 1:1 resolution.

### Suggested Claude Follow-Ups (Claude-Owned Paths Not Touched Here)
- Stage `Dungeon - The Cinderhorn` and `Radio - Lullaby` audio entries in `audio/manifest.tsv` (currently harmlessly fallback to spec BGM).
- Wire reverse east exit on `924` Ashkaar Siege Camp → `670` Glasswake `(2, 29, right)` if desired, plus future connections to Lake Sallow (`650` SW), Cinderglass Barrens (`660` N / `670` S), and Leach Ford (`661` W).
- Register Batch 6E maps in `MapInfos.rxdata` / `PBS/map_metadata.txt` / `021_QuietWard.rb` during parent commit integration.
