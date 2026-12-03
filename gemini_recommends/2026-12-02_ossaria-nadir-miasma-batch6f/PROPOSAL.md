# Act II Batch 6F — Ossaria, Nadir & Miasma Frontier (12 Grand v2 Maps -> 411 Certified Maps!)

**Date:** 2026-12-02  
**Milestone:** **411 Certified Maps** (crossing the **400-Map Milestone**!)  
**Standard:** Pokémon Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`)  
**Proof Sheet:** `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/237_batch6f_ossaria_nadir_miasma_proof.png` (`1280×3738px`: 4×3 full-map overview + 14 live 1:1 `512×384` camera viewports with live character & `Followers/*` sprites)

---

## 1. Summary of 12 Certified Maps (3 Layout Modules)

| ID | Map Name | Size | Tileset | Field | Module | Highlights & Key Features |
|---:|---|---|---:|---|---|---|
| **602** | **Candle Down** | `110×64`* | TS 53 (`PF Rejuv Wild`) | `MEADOW` | `batch6f_ossaria_highlands.py` | 5-row Crownwall Gap Overlook framing the Scar, Chalk Hill-Figure Crown, 5 flickering candle-cairns, East Junction Coaching Inn (`sh_inn`, free heal, polite Ashkaar Envoy, Skiddo), Secret Eternal-Flame Cairn (`S791` → `SPELLTAG` + `CLEANSETAG`), 3 PBS trainers (`Aldous`, `Wynne`, `Garth`). |
| **603** | **The Highwold** | `130×80`* | TS 53 (`PF Rejuv Wild`) | `MEADOW` | `batch6f_ossaria_highlands.py` | 5-row highland mesa plateau transitioning Elowen chalk → Ossaria red gravel, mathematically symmetrical **18-pillar Wold Stones sanctuary** (`cx=64`, centered monolith), grazing Mareep/Skiddo flock, Eternal Dew-Pond (`S792` → `WATERSTONE` + `BIGPEARL`), East Ossaria Caravan Yard, 3 PBS trainers (`Colm`, `Nessa`, `Iseult`). |
| **621** | **The Leach Canyons** | `80×56` | TS 60 (`PF Rejuv Lumen`) | `WASTELAND` | `batch6f_ossaria_highlands.py` | 5-row ochre/quarry switchback gorge, glowing `PF Cave Pool` blue foundry runoff + animated `RJ Waterfall`, iron-grate viaduct, embedded `pf_minemouth` drainage adits, Bone-Char Filter Tower & ore-cart rail spur, Secret Clean Side-Canyon Spring (`S793` → `DAMPROCK` + `SOFTSAND`), 3 PBS trainers (`Crake`, `Linus`, `Dunn`). |
| **632** | **The Kneeling Stones** | `72×54` | TS 56 (`PF Rejuv Shore`) | `DESERT` | `batch6f_ossaria_highlands.py` | Exact `cx=36` symmetrical **9-monolith bowed standing-stone sanctuary** + Sigilyph + Lore Plaque, iconic Ossaria Crossroads Post (`Duneholt / Charwell / Vigil` closed by Embalmers), Secret Dusk-Shadow Buried Door (`S794` → `LIGHTCLAY` + `RAREBONE`), SW Caravan Rest Camp, 3 PBS trainers (`Ezra`, `Navid`, `Dalia`). |
| **630** | **Charwell** | `74×56` | TS 60 (`PF Rejuv Lumen`) | `WASTELAND` | `batch6f_nadir_charwell.py` | 3-tier bone-char filter town: raw blue intake cisterns (`PF Cave Pool`) pouring via twin animated `RJ Waterfall`s through iron-grate weirs into clean lower basins (`RJ Still water`), 1:2:3 skyline (`cv_pc` door `(22,15)` → live `T630_PC`, `HealingSpot [630, 22, 16]`, Grand Bone-Char Kiln `cv_lantern` + twin `gt_tower`s, `gl_hall`), live Chalk Wall Trials Board (`pf_trial_board(:NADIR)`), 2-step canon **"Clean Water"** quest (`S795`→`S796`→`EXPERTBELT` + `FULLHEAL`), Sump-Folk Woman & followers (`TRAPINCH`, `GRIMER_1`, `SKIDDO`). |
| **631** | **Charwell Pokémon Center** | `21×16` | TS 34 (`pckit.py`) | Interior | `batch6f_nadir_charwell.py` | Bespoke Ossaria ochre-sandstone + Nadir wrought-iron sanctuary: **0px black void**, 3-tile vaulted back wall with stained glass & gold clock, value-separated warm ashlar wings + dark slate apothecary bay + travertine diamond dais, unobstructed **7-wide `sandstone` Healing Sanctuary** (`c80=11`), West Kiln Hearth Lounge (free heal!), East Frontier Apothecary & filtered-water `FOUNTAIN_3X3`, 31 auto cast shadows. |
| **633** | **The Gutterfall** | `74×96`* | TS 58 (`PF Rejuv Locks`) | `CORROSIVE_MIRE` | `batch6f_nadir_charwell.py` | Colossal 4-tier descending blue waterfall ravine & clinging ladder-town (`gl_flat1/2`, `hb_crane`, `hb_wheelhouse`), 3 animated waterfall plunges + mist plumes, 3 timber/iron-grate sluice bridges, live Mirefen Lift Cage + canon Ch7 **"Down"** Lift-Keeper beat (`V127 0→1`), Secret Behind-the-Falls Memorial Ledge (`S797` → `DUSKSTONE` + `CLEANSETAG`), 3 PBS trainers (`Rudge`, `Knox`, `Tad`). |
| **634** | **Wormwood Lea** | `76×54` | TS 53 (`PF Rejuv Wild`) | `MEADOW` | `batch6f_nadir_charwell.py` | Elowen bitter-herb water-meadows along the clean River Leach: willow/oak groves, lily-pad reed pools, NW Copper Wormwood Still-House (free tonic heal!), famed **Ironway Ford** timber bridge, Secret Warm Blue Outfall Pipe (`S798` → `BIGROOT` + `MIRACLESEED`), 4 PBS trainers (`Melisande`, `Kit`, `Aylmer`, double battle `TWINS Tilly & Milly`). |
| **640** | **Leechman's Walk** | `78×56` | TS 58 (`PF Rejuv Locks`) | `CORROSIVE_MIRE` | `batch6f_miasma_fen_caverns.py` | Atmospheric Nadir peat-marsh timber boardwalk causeways over dark Surfable `PF Sea Cave` & glowing `PF Cave Pool` sumps, lantern poles, weathered pilings, lotus/lily pads & rising marsh mist, canon Ch8 **Larch** thermos beat (`V129 0→1`), live NE Sump Mouth → `644`, Secret Sunk Plank Gas-Burner (`S799` → `POISONBARB` + `TOXICORB`), 4 PBS trainers (`Gil`, `Fenella`, `Brakk`, `Midge`). |
| **641** | **Lake Sallow** | `80×56` | TS 60 (`PF Rejuv Lumen`) | `ASHEN_WASTE` | `batch6f_miasma_fen_caverns.py` | Sweeping steaming sulfur-rimmed lake bridging Nadir to Ashkaar: timber fishing piers, centered Rocky Islet Shrine, thermal reef islets, Surfable hot-spring lanes with `lm_steam` plumes & buoys, live SW Cave Mouth → `644`, Larch ferry-stage dialogue, Secret NW Thermal Geyser Shelf (`S800` → `HEATROCK` + `CHARCOAL`), 5 PBS trainers (`Dale`, `Nerys`, `Pike`, `Madoc`, `Finn`). |
| **644** | **Miasma Caverns 1F** | `55×51` | TS 57 (`PF Rejuv Cave`) | `CORROSIVE_MIRE` | `batch6f_miasma_fen_caverns.py` | Toxic-crystal subterranean runoff caverns hosting an **exhaustive BFS-verified Gas-Vent & Stone-Dam Conservation Puzzle** (`A ^ B ^ C == 0`), **Canon Cameo #2 "Sewer Royalty" — VENAM (Rejuvenation)** + `Followers/SEVIPER` (`S182`, `BLACKSLUDGE` + postgame Lv 100 rematch), NE Mastery Crystal Vault (`TM36 SLUDGEBOMB` + `POISONGEM`), `S301` Puzzle Skip console, 2 PBS trainers (`Grubb`, `Vane`). |
| **645** | **Miasma Caverns B1F** | `55×51` | TS 57 (`PF Rejuv Cave`) | `CORROSIVE_MIRE` | `batch6f_miasma_fen_caverns.py` | Exact `cx=27` ceremonial symmetry deep luminescent spore-crystal grotto: mirrored emerald/purple/cyan crystal colonnade, iron-grate sanctuary causeway, static guardian **Toxtricity (Low Key Lv 42)** (`S805`, `Followers/TOXTRICITY_1` at `(27,17)`), Spore-Crystal Relic Shrine (`S806` → `TM06 TOXIC` + `TOXICORB` at `(27,21)`), 2 PBS trainers (`Soot`, `Quill`). |

> **\*Dimension Alignment Note (Bidirectional Integrity with Already-Built Neighbors):**
> - **602 Candle Down (`110×64`)** accommodates live built incoming warps from `594_wallshadow_row.yaml` → `(2, 55, dir=6)` and `612_meridian_mainline.yaml` → `(108, 55, dir=4)`.
> - **603 The Highwold (`130×80`)** accommodates live built incoming warps from `600_the_brass_dunes.yaml` → `(65, 78, dir=8)` and `601_the_rib_road.yaml` → `(128, 40, dir=4)`.
> - **633 The Gutterfall (`74×96`)** accommodates the live built incoming Gutterfall Lift warp from `220_mirefen.yaml` → `(40, 90, dir=8)`.

---

## 2. Explicit Bidirectional Transfer Map (40/40 Landings Verified Passable)

| From Map | Exit / Portal | To Map | Landing `(x, y, dir)` | Return Verified |
|---|---|---|---|---|
| `602` Candle Down | SW `(0, 53..57)` | `594` Wallshadow Row | `(147, 22, left)` | `594` → `602 (2, 55, right)` ✅ |
| `602` Candle Down | SE `(109, 53..57)` | `612` Meridian Mainline | `(2, 35, right)` | `612` → `602 (108, 55, left)` ✅ |
| `602` Candle Down | North `(52..56, 0)` | `603` The Highwold | `(24, 77, up)` | `603` → `602 (54, 2, down)` ✅ |
| `603` The Highwold | South-Center `(63..67, 79)` | `600` The Brass Dunes | `(53, 2, down)` | `600` → `603 (65, 78, up)` ✅ |
| `603` The Highwold | East `(129, 38..42)` | `601` The Rib Road | `(2, 49, right)` | `601` → `603 (128, 40, left)` ✅ |
| `621` Leach Canyons | SW `(0, 48..52)` | `601` The Rib Road | `(69, 77, left)` | `601` → `621 (2, 50, right)` ✅ |
| `621` Leach Canyons | North `(38..42, 0)` | `632` Kneeling Stones | `(36, 51, up)` | `632` → `621 (40, 2, down)` ✅ |
| `621` Leach Canyons | SE `(56..60, 55)` | `630` Charwell | `(37, 2, down)` | `630` → `621 (58, 53, up)` ✅ |
| `632` Kneeling Stones | West `(0, 38..42)` | `620` The Marrow Road | `(127, 35, left)` | `620` → `632 (2, 40, right)` ✅ |
| `630` Charwell | PC Door `(22, 15)` (`T630_PC`) | `631` Charwell PC | `(10, 14, up)` | `631` → `630 (22, 16, down)` ✅ |
| `630` Charwell | South `(35..39, 55)` | `634` Wormwood Lea | `(38, 2, down)` | `634` → `630 (37, 53, up)` ✅ |
| `634` Wormwood Lea | East `(75, 18..22)` | `661` The Ironway | `(2, 40, right)` | `661` → `634 (58, 20, left)` ✅ |
| `634` Wormwood Lea | South `(36..40, 53)` | `633` The Gutterfall | `(37, 2, down)` | `633` → `634 (38, 51, up)` ✅ |
| `633` The Gutterfall | Lift Cage `(38..42, 93..94)` | `220` Mirefen | `(15, 6, down)` | `220` → `633 (40, 90, up)` ✅ |
| `640` Leechman's Walk | West `(0, 34..38)` | `220` Mirefen | `(41, 17, left)` | `220` → `640 (2, 36, right)` ✅ |
| `640` Leechman's Walk | East `(77, 26..30)` | `641` Lake Sallow | `(2, 28, right)` | `641` → `640 (75, 28, left)` ✅ |
| `640` Leechman's Walk | NE Sump `(56, 18)` | `644` Miasma Caverns 1F | `(6, 42, right)` | `644` → `640 (56, 19, down)` ✅ |
| `641` Lake Sallow | NE Ferry `(58..62, 0)` | `650` Scaldwater | `(16, 53, up)` | `650` → `641 (60, 4, down)` ✅ |
| `641` Lake Sallow | SW Cave `(22, 43)` | `644` Miasma Caverns 1F | `(27, 46, up)` | `644` → `641 (22, 45, down)` ✅ |
| `644` Miasma Caverns 1F | North Stairs `(26..28, 6)` | `645` Miasma Caverns B1F | `(27, 44, up)` | `645` → `644 (27, 8, down)` ✅ |

---

## 3. Switch & Variable Allocations (Zero Collisions Repo-Wide)

All new local switches cleanly occupy **`S791..S806`** (immediately following Batch 6E's `S777..S790`):

- **`S791`** (`602`): Eternal-Flame Cairn & Crownwall Foot Stair secret (`SPELLTAG` + `CLEANSETAG`)
- **`S792`** (`603`): Eternal Dew-Pond night shimmer cache (`WATERSTONE` + `BIGPEARL`)
- **`S793`** (`621`): Hidden Clean Side-Canyon Spring (`DAMPROCK` + `SOFTSAND`)
- **`S794`** (`632`): Dusk-Shadow Buried Door cache (`LIGHTCLAY` + `RAREBONE`)
- **`S795`** (`630`): `"Clean Water"` Step 1 — skimmed East Bone-Char Cart / Granny Mara
- **`S796`** (`630`): `"Clean Water"` Step 2 — Master Char-Burner weir packed (`EXPERTBELT` + `FULLHEAL`)
- **`S797`** (`633`): Behind-the-Falls Memorial Lantern Ledge (`DUSKSTONE` + `CLEANSETAG`)
- **`S798`** (`634`): Warm Blue Outfall Pipe secret (`BIGROOT` + `MIRACLESEED`)
- **`S799`** (`640`): Marsh-Gas Sunk Plank Stash (`POISONBARB` + `TOXICORB`)
- **`S800`** (`641`): NW Thermal Geyser Shelf (`HEATROCK` + `CHARCOAL`)
- **`S801..S804`** (`644`): Miasma Caverns 1F Stone-Dam A (`S801`), Dam B (`S802`), Dam C (`S803`), North Gas-Vent Purge (`S804`)
- **`S805..S806`** (`645`): Static Toxtricity Lv 42 settled (`S805`) & Spore-Crystal Relic Shrine (`S806` → `TM06` + `TOXICORB`)
- **Canonical Flags Used:** `V127` (Ch7 Gutterfall `"Down"` beat), `V129` (Ch8 Leechman's Walk Larch beat), `S160` (`POSTGAME`), `S182` (`CAMEO_VENAM_DONE`), `S301` (`PUZZLE_SKIP`).

---

## 4. Explicit BFS Puzzle Proof (`644 Miasma Caverns 1F`)

`verify_miasma_puzzle_bfs()` exhaustively explores every reachable joint state `(zone, A, B, C, gas_purged)` of the coupled Stone-Dam & Gas-Vent Conservation Puzzle (`W1` flips `A,B` in Zone 0; `W2` flips `B,C` in West Gallery; `W3` flips `A,C` in East Terrace; Central Gas-Vent Purge requires `(A=1, B=0, C=1)`):

- **Reachable joint states:** `20`
- **Conservation invariant `(A ^ B ^ C == 0)`:** `100%` (never allows `(1, 1, 1)`)
- **Bypasses detected:** `0` (`GATE ok 644` confirms `549` cells reachable from `[27, 46]`, `0` on sealed side!)
- **Soft-locks detected:** `0` (Hub `0`, B1F `3`, and Mastery Vault `4` remain reachable from all `20` states!)
- **Minimum actions to B1F (`645`):** `3` (`pull_W1(A,B)` → `pull_W2(B,C)` → `purge_GasVent`)
- **Minimum actions to NE Mastery Vault (`TM36 SLUDGEBOMB`):** `2` (`pull_W1(A,B)` → `pull_W3(A,C)`)

---

## 5. Automated QA & Rubric Verification Matrix

All checks executed against the final compiled artifacts:

- **`build.py --strict --no-preview 602 603 621 630 631 632 633 634 640 641 644 645`:** **12 maps; 0 warnings; 0 errors; 0 rubric FAILs**
- **Ruby `Marshal.load`:** **12/12 OK**
- **Engine Sync (`/home/antigravity/pf_engine_run/game/Data/Map*.rxdata` ONLY — `MapInfos.rxdata` and `021_QuietWard.rb` untouched):** **12/12 SHA-256 byte-identical**
- **`validate_map_trainers.py --strict` (isolated 12 maps):** **34 battle references (32 PBS trainers + Venam v1/v2); 0 errors; 0 warnings**
- **Case-Sensitive Sprite Audit:** **157 event graphics checked; 0 missing**
- **Walkable-on-Foot Water Audit (`tag == 7` on L0):** **0 bugs across all 12 maps**
- **Bidirectional Transfer Landings Audit:** **40/40 passable**

| Map | `layer2` (≥55) | `layer3` (≥20) | `bare` (≤35) | `bare3x3` (≤13) | `stacks` (≥10) | `mirror` (≤15) | Status | SHA-256 (`maps_out/Data` = `pf_engine_run/game/Data`) |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **602** Candle Down | 56.2 | 30.7 | 29.3 | 8.7 | 22.7 | 7.4 | **PASS** | `212479b697d66e87...` |
| **603** The Highwold | 61.9 | 31.9 | 24.9 | 6.0 | 20.3 | 5.4 | **PASS** | `df13b10d5dc3d1af...` |
| **621** Leach Canyons | 56.2 | 28.4 | 29.0 | 9.4 | 23.1 | 5.7 | **PASS** | `296bdb4142c76cf6...` |
| **630** Charwell | 58.3 | 24.9 | 26.1 | 5.7 | 28.0 | 7.7 | **PASS** | `90e9972b2bb02acc...` |
| **631** Charwell PC | `21×16` | `c80=11` | `shad=31` | `pg=0` | `ot=0` | `void=0px` | **PASS** | `74c923c18278f41c...` |
| **632** Kneeling Stones | 60.7 | 27.7 | 27.0 | 8.3 | 24.2 | 11.7 | **PASS** | `100a15ce87df4e74...` |
| **633** The Gutterfall | 55.9 | 26.8 | 30.5 | 9.1 | 23.2 | 11.7 | **PASS** | `b25b1a3107145752...` |
| **634** Wormwood Lea | 55.6 | 28.7 | 28.3 | 6.1 | 30.4 | 2.8 | **PASS** | `6ec6d99292dc02b0...` |
| **640** Leechman's Walk | 56.5 | 34.6 | 26.2 | 3.6 | 30.5 | 3.5 | **PASS** | `be917dbbe6c30d0d...` |
| **641** Lake Sallow | 56.0 | 35.2 | 26.3 | 4.1 | 21.3 | 3.9 | **PASS** | `399b3e2da1237622...` |
| **644** Miasma Caverns 1F | `55×51` | `GATE ok` | `states=20` | `byp=0` | `soft=0` | `ev=72` | **PASS** | `c107a5eb5fec77ff...` |
| **645** Miasma Caverns B1F | `55×51` | `cx=27` | `BFS=1049` | `pg=0` | `shad=53` | `ev=12` | **PASS** | `15d9473b5544e509...` |

---

## 6. Files Created (Zero Claude-Owned Paths Modified)

- **Layout Modules (3):**
  - `/home/antigravity/reuben12358/prismfall/mapgen/layouts/batch6f_ossaria_highlands.py`
  - `/home/antigravity/reuben12358/prismfall/mapgen/layouts/batch6f_nadir_charwell.py`
  - `/home/antigravity/reuben12358/prismfall/mapgen/layouts/batch6f_miasma_fen_caverns.py`
- **Specs & Raw Tile Grids (12 each):**
  - `mapgen/specs/{602_candle_down,603_the_highwold,621_the_leach_canyons,630_charwell,631_charwell_pc,632_the_kneeling_stones,633_the_gutterfall,634_wormwood_lea,640_leechmans_walk,641_lake_sallow,644_miasma_caverns,645_miasma_caverns_b1f}.yaml`
  - `mapgen/data/raw/{602,603,621,630,631,632,633,634,640,641,644,645}.npy`
- **Compiled Engine Maps (12, synced byte-identically to `/home/antigravity/pf_engine_run/game/Data/`):**
  - `maps_out/Data/Map{602,603,621,630,631,632,633,634,640,641,644,645}.rxdata`
- **Proof Sheet 237:**
  - `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/237_batch6f_ossaria_nadir_miasma_proof.png`
- **Handoff Proposal:**
  - `/home/antigravity/reuben12358/prismfall/gemini_recommends/2026-12-02_ossaria-nadir-miasma-batch6f/PROPOSAL.md`
