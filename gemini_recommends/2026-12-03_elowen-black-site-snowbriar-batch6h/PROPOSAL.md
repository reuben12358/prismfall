# Act III Batch 6H Proposal — Elowen Royal Frontier, Meridian Black Site, Frostfang Pass & Snowbriar Lodge (`423 -> 435` Certified Maps)

- **Date:** 2026-12-03
- **Role:** Act III Batch 6H Map Architect
- **Target Maps (12 Grand v2 Maps):** `681, 682, 693, 698, 699, 700, 701, 703, 704, 705, 710, 711`
- **Proof Sheet 245:** `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/245_batch6h_elowen_black_site_snowbriar_proof.png` (`1280x4158px`, 4x3 full-map overviews + 16 live 1:1 `512x384` viewports with live sprites)

---

## 1. Delivered Layout Modules, Specs & Raw Tile Arrays

1. [`mapgen/layouts/batch6h_elowen_royal_way.py`](file:///home/antigravity/reuben12358/prismfall/mapgen/layouts/batch6h_elowen_royal_way.py) — `681, 682, 693, 698, 703`
2. [`mapgen/layouts/batch6h_meridian_hart_hoarwood.py`](file:///home/antigravity/reuben12358/prismfall/mapgen/layouts/batch6h_meridian_hart_hoarwood.py) — `699, 700, 701` (includes explicit exhaustive BFS solver `verify_black_site_puzzle_bfs()`)
3. [`mapgen/layouts/batch6h_frostfang_snowbriar.py`](file:///home/antigravity/reuben12358/prismfall/mapgen/layouts/batch6h_frostfang_snowbriar.py) — `704, 705, 710, 711` + Proof Sheet 245 renderer (`--proof`)

- **Specs written (12/12):** `mapgen/specs/{681_prism_falls,682_the_royal_chase,693_the_briarway,698_hollow_sanctuary,699_meridian_black_site,700_the_harts_run,701_the_hoarwood,703_gossamer_heartwood,704_frostfang_pass,705_frostfang_pass_2f,710_snowbriar,711_snowbriar_pc}.yaml`
- **Raw tile arrays saved (12/12):** `mapgen/data/raw/{681,682,693,698,699,700,701,703,704,705,710,711}.npy`
- **Engine Data synced (ONLY 12 new `Map*.rxdata` files, byte-identical SHA-256):** `/home/antigravity/pf_engine_run/game/Data/Map{681,682,693,698,699,700,701,703,704,705,710,711}.rxdata`

---

## 2. Grand v2 Rubric & Build Table (`build.py --strict` — 0 Warnings, 0 Errors, 0 Rubric FAILs)

| Map | Name | Size | TS | Field | Events | L2% (`>=55`) | L3% (`>=20`) | Bare% (`<=35`) | Bare3x3% (`<=13`) | Stacks% (`>=10`) | Mirror% (`<=15`) | Status / Special Gate |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| **681** | Prism Falls | `132x80` | 53 | `:RAINBOW` | 34 | `60.1` | `26.6` | `26.4` | `3.3` | `20.3` | `7.7` | **PASS** (3 animated 5-row cascades, `BLASTOISINITE`, `S826`) |
| **682** | The Royal Chase | `84x64` | 53 | `:MEADOW` | 36 | `56.5` | `28.6` | `29.3` | `8.9` | `29.9` | `6.1` | **PASS** (Melia + Togekiss cameo `S184`, `SCEPTILITE`, `EL_GERALD`) |
| **693** | The Briarway | `72x120` | 55 | `:FAIRY_TALE` | 34 | `55.6` | `33.6` | `28.7` | `8.0` | `24.0` | `6.2` | **PASS** (Kingsgate arch, 4 milestones, Secret Hedge Door `S827`) |
| **698** | Hollow Sanctuary | `56x48` | 53 | `:SILKWOOD` | 20 | `58.9` | `42.0` | `18.8` | `5.7` | `45.5` | `11.5` | **PASS** (Elder Root-Cathedral, Brother Wick Hymn `S829`, `S830`) |
| **699** | Meridian Black Site | `59x55` | 60 | `:FACTORY` | 68 | *int* | *int* | *int* | *int* | *int* | *int* | **PASS** (`GATE ok`, BFS 20 states, 0 bypasses, 0 soft-locks, Type: Null & Genesect) |
| **700** | The Hart's Run | `140x70` | 53 | `:MEADOW` | 37 | `66.5` | `27.6` | `20.3` | `6.1` | `19.6` | `12.9` | **PASS** (Carved Chalk White Hart, Eye Trapdoor `S839`, Juno Rehearsal #1) |
| **701** | The Hoarwood | `80x130` | 52 | `:SNOWY_MOUNTAIN` | 37 | `69.0` | `40.3` | `14.5` | `2.8` | `10.2` | `7.3` | **PASS** (Frost-Giant Pine `ABOMASITE`, Warm Lodge `S840`, White Stag `S842`) |
| **703** | Gossamer Heartwood | `76x68` | 53 | `:SILKWOOD` | 35 | `57.4` | `28.9` | `25.2` | `2.9` | `30.5` | `8.2` | **PASS** (Old Pincer Lv 62 `PINSIRITE` `S832`, `BEEDRILLITE`, Loom `S541..S543`) |
| **704** | Frostfang Pass | `64x64` | 57 | `:SNOWY_MOUNTAIN` | 21 | *cave* | *cave* | *cave* | *cave* | *cave* | *cave* | **PASS** (4-row icy `cvS4_h6` glacier switchbacks, `S843`, Rest Brazier) |
| **705** | Frostfang Pass 2F | `55x51` | 57 | `:SNOWY_MOUNTAIN` | 17 | *cave* | *cave* | *cave* | *cave* | *cave* | *cave* | **PASS** (Exact `cx=27` symmetry, Bryn & Juno Ch11 `:war_warning`, `S844`) |
| **710** | Snowbriar | `76x60` | 52 | `:SNOWY_MOUNTAIN` | 20 | `67.2` | `40.4` | `15.5` | `1.8` | `24.4` | `8.3` | **PASS** (`T710_PC`, `HealingSpot [710, 26, 17]`, `IS_WHITE_STAG` `S841`, Tally Board) |
| **711** | Snowbriar PC | `21x16` | 34 | *interior* | 14 | *pckit* | *pckit* | *pckit* | *pckit* | *pckit* | *pckit* | **PASS** (`BFS=157`, `c80=11`, `shad=31`, `pg=0`, `ot=0`, `void=0px`) |

---

## 3. Map `699` Meridian Black Site — Exhaustive BFS Puzzle Proof & `GATE ok`

- **Mechanic:** 3-Bus Security Catwalk Conservation Puzzle (`S833` Bus A West Cryo Catwalk, `S834` Bus B East Telemetry Catwalk, `S835` Bus C North Secure Catwalks, `S836` Mainframe Override Unlock).
  - Terminal `T1` (Central Hub) toggles `A & B`; `T2` (West Cryo) toggles `B & C`; `T3` (East Telemetry) toggles `A & C`.
  - Conservation invariant `A ^ B ^ C == 0` holds across **100%** of reachable states (exact parity lock: at most 2 buses powered simultaneously).
  - Canonical Puzzle Skip (`S301`) honored for accessibility without breaking normal solve invariants.
- **Exhaustive BFS Verification (`verify_black_site_puzzle_bfs()`):**
  - Reachable states explored: **20**
  - Conservation (`A ^ B ^ C == 0`): **100%**
  - Bypasses to Type: Null Cradle or Genesect Prototype Bay: **0**
  - Soft-locks (every reachable state retains return to Hub & completion): **0**
  - Shortest solution to **Type: Null Cradle**: **3 terminal acts** (`toggle_T1(A,B) -> cross_CatwalkB_to_Telemetry -> toggle_T3(A,C) -> cross_CatwalkB_to_Hub -> authorize_OverrideMainframe -> cross_CatwalkC_to_Cradle`)
  - Shortest solution to **Genesect Prototype Bay**: **2 terminal acts** (`toggle_T1(A,B) -> cross_CatwalkA_to_Cryo -> toggle_T2(B,C) -> cross_CatwalkC_to_PrototypeBay`)
- **Compiler Gate Proof (`build.py --strict`):**
  - `GATE ok   699 Meridian Black Site 3-Bus Security Lock: shut (461 cells reachable from [[29, 49]], none on the sealed side)`

---

## 4. Bidirectional Warp Alignment (`32/32` Compiled Code-201 Landings Verified Passable)

All outgoing code-201 transfers and all pre-existing incoming warps from built maps were verified against raw `.npy` passability:
- **Built incoming warps matched exactly:**
  - `690 Lanternroot (75, 27..30)` <-> **`681 Prism Falls (2, 40, right)`** (`681` -> `690 (73, 28, left)`)
  - `594 Wallshadow Row (0, 21..24)` <-> **`681 Prism Falls (128, 40, left)`** (`681` -> `594 (2, 22, right)`)
  - `284 Verdance Kingsgate Barbican (18..21, 22)` <-> **`693 The Briarway (36, 4, down)`** (`693` -> `284 (19, 20, up)`)
- **Internal Batch 6H & neighboring built links (all `pass=True`):**
  - `681 <-> 693`, `693 <-> 682` (Main Gate + Secret Gardeners' Hedge Door shortcut `(81, 14)`), `682 <-> 700`
  - `698 -> 685 (27, 12)`, `698 <-> 703`, `703 <-> 700`, `703 -> 525 (24, 6)`
  - `699 -> 680 (36, 22)`
  - `700 -> 280 (37, 74)`, `700 <-> 701`
  - `701 <-> 710`, `701 <-> 704`, `704 <-> 705`
  - `710 (26, 16) T710_PC <-> 711 (10, 14)` (`HealingSpot: [710, 26, 17]`)
  - Guarded boundary gates to future unbuilt/locked neighbors: `701` SW Sawyer's Cross Track (`592`), `705` North Summit Exit (`712 The Whalebone Road`).

---

## 5. Fresh Switch Allocations (`S826..S844` — Strictly Above Prior Max `S823`, 0 Collisions)

| Switch | Map | Purpose |
|---|---|---|
| `S826` | 681 | Secret Inverted Rainbow Grotto behind falls (`MYSTICWATER` + `PRISMSCALE`) |
| `S827` | 693 | Secret Gardeners' Door in the Hedge (`MIRACLESEED` + `BIGROOT` + `682` back-fence shortcut) |
| `S828` | 682 | `EL_GERALD` 6-Scatterbug Royal Hunt completion (`SHINYSTONE`) |
| `S829` | 698 | Brother Wick early missing verse of Maren's Hymn (`CLEANSETAG` + `LEFTOVERS`, sets `S171`) |
| `S830` | 698 | Ancient Root Sanctuary Shrine (`BIGROOT` + `MIRACLESEED`) |
| `S831` | 703 | Silk-Loom Resonance Vault Cache (`SILVERPOWDER` + `LEFTOVERS`, unlocked by `S541..S543`) |
| `S832` | 703 | Old Pincer (Lv 62 MOXIE) boss defeated (`PINSIRITE`) |
| `S833` | 699 | Meridian Black Site Security Bus A (West Cryo Catwalk) |
| `S834` | 699 | Meridian Black Site Security Bus B (East Telemetry Catwalk) |
| `S835` | 699 | Meridian Black Site Security Bus C (North Secure Catwalks) |
| `S836` | 699 | Meridian Black Site Mainframe Override (unlocks Type: Null Cradle Bulkhead) |
| `S837` | 699 | Type: Null Cradle Archive claimed (`UPGRADE`, `SACHET`, `MAXREVIVE`; sets canon `S180`) |
| `S838` | 699 | Genesect Prototype Bay Dossier claimed (`DUBIOUSDISC`, `METALCOAT`) |
| `S839` | 700 | Secret Carved White Hart's Eye Trapdoor (`MUSCLEBAND`, `RAREBONE`) |
| `S840` | 701 | Secret Warm-Room Royal Hunting Lodge (`NEVERMELTICE`, `ICYROCK` + free hearth heal) |
| `S841` | 710 | `IS_WHITE_STAG` quest accepted from Snowbriar Lodge-Keeper |
| `S842` | 701 | `IS_WHITE_STAG` clearing encounter resolved (`Followers/SAWSBUCK_3`) |
| `S843` | 704 | Secret Frozen Fang-Cleft Cache (`NEVERMELTICE`, `DRAGONFANG`) |
| `S844` | 705 | Summit Black-Stone Watch-Cairn Relic (`DRAGONSCALE`, `ICESTONE`) |

**Canonical Story/Trial Flags Honored:** `S125`, `S126`, `S160`, `S171`, `S172`, `S180`, `S182`, `S184` (Melia Cameo #4 + postgame v2 rematch), `S270`, `S301` (Puzzle Skip), `S541..S543`, `V131`, `V132` (`:war_warning` in `705`).
**Canonical Mega Stones Wired:** `BLASTOISINITE` (`681`, badges >= 8), `SCEPTILITE` (`682`, badges >= 8), `BEEDRILLITE` (`703`, badges >= 9), `PINSIRITE` (`703`, Old Pincer Lv 62), `ABOMASITE` (`701`, badges >= 13).

---

## 6. Verification Gates & Visual Self-Audit Results (100% PASS)

- **`build.py --strict --no-preview 681..711`:** `12 maps; 0 warnings; 0 errors; 0 rubric FAILs; GATE ok (699)`
- **Ruby `Marshal.load`:** `12/12 OK`
- **Trainer Validation (`validate_map_trainers.py --base-pbs ... --strict`):** `0` errors / `0` warnings across all 12 Batch 6H maps (27 route/dungeon PBS trainers + `FESTIVAL_MELIA` v1 & v2).
- **Case-Sensitive Sprite Audit (`$PRISMFALL_GFX/Characters/`):** `50` unique sprites checked, `0` missing.
- **Walkable-on-Foot Water Audit (`tag in {5,6,7}` off bridges):** `0` tiles.
- **Bidirectional Warp Landing Audit (compiled code-201):** `32/32` built links passable (`bad=0`).
- **Portability & Hygiene Audit:** `12/12` `.npy` saved; `0` hardcoded `/home/antigravity/pf_engine_run` paths; `0` standalone `nt_stump_big` usage.
- **Proof Sheet 245 Strip-by-Strip Visual Audit & Polish Applied:**
  1. `681`: Added water-safe solid shoal rocks (`cs_wrock0..2`, `cs_wrockb0..1`) outside the Surf lane (`bare3x3` `15.3% -> 3.3%`) and preserved `cr_pink_t` crystal base on Behind-the-Falls Shelf.
  2. `698` & `703`: Removed round elder/giant trees from rectangular `building_rects` cast shadows and kept `703`'s sunlit stone dais spotless; boosted `698` lower courtyard ground dressing (`layer2` `54.6% -> 58.9%`).
  3. `700`: Excluded the Carved Chalk White Hart hillside from stray road-verge pebbles and framed White Hart + Juno + deer herd cleanly in Proof 245.
  4. `701` & `710` (TS 52): Replaced opaque white L0 `sn_g0..3` tiles with purely transparent winter frost/crack/track/drift decals, kept `710`'s warm dirt Bonfire Square clear of snow clumps, and disabled heavy east vertical shadow bars on bright snow (`east_shadows=False`) while preserving cliff/wall-base/bridge AO.
  5. `704`: Switched mid-pass terrace cliff kit from brown `cvB4_h6` to cohesive icy purple-blue cavern rock `cvS4_h6` matching `705`.

---

## 7. Compiled `Map*.rxdata` SHA-256 Checksums (Byte-Identical in `maps_out/Data/` & `/home/antigravity/pf_engine_run/game/Data/`)

| File | Bytes | SHA-256 Prefix | Marshal | Engine Sync |
|---|---:|---|---|---|
| `Map681.rxdata` | 81,222 | `a9d4bd969e01` | OK | Byte-identical |
| `Map682.rxdata` | 53,465 | `f557787c06a2` | OK | Byte-identical |
| `Map693.rxdata` | 68,228 | `2426e320a417` | OK | Byte-identical |
| `Map698.rxdata` | 26,313 | `2dd40ff190d0` | OK | Byte-identical |
| `Map699.rxdata` | 64,460 | `eaea63524a27` | OK | Byte-identical |
| `Map700.rxdata` | 76,070 | `33ef0c147228` | OK | Byte-identical |
| `Map701.rxdata` | 85,280 | `c4b3e568b05a` | OK | Byte-identical |
| `Map703.rxdata` | 51,429 | `15f73952988a` | OK | Byte-identical |
| `Map704.rxdata` | 34,893 | `7a9883e503dc` | OK | Byte-identical |
| `Map705.rxdata` | 30,171 | `07d1e3f031b6` | OK | Byte-identical |
| `Map710.rxdata` | 39,857 | `593ccebdb786` | OK | Byte-identical |
| `Map711.rxdata` | 16,060 | `5dc966807fc1` | OK | Byte-identical |

*Scope compliance: zero `git` commands executed; `MapInfos.rxdata`, `021_QuietWard.rb`, Claude-owned paths, and studio HTML untouched.*
