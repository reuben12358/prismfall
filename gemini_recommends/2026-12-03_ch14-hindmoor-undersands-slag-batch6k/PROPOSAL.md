# Act IV Batch 6K — Ch14 Cragholm, Hindmoor, Duneholt Undersands, Darkglass Mine & Slag Mesa Grand v2 Map Architecture (`459 → 469` Certified Maps)

**Date:** 2026-12-03  
**Milestone:** `459 → 469` certified Grand v2 maps (**`98.3%`** complete — leaving ONLY the final **8** maps of Batch 6L for `477/477` = 100% Velmora completion!)  
**Proof Sheet:** `previews/255_batch6k_ch14_hindmoor_undersands_slag_proof.png` (`1280×4720px` — 5×2 full-map overviews + 20 crisp 1:1 `512×384` arrival & hero-landmark camera viewports with live sprites)

---

## 1. Complete 10-Map Manifest

| ID | Map Name | Size | TS | Field | Generator Script | Raw Grid | Spec YAML | Key Highlights |
|---:|---|---:|---:|---|---|---|---|---|
| **773** | **The Vertebrae** | `64×120` | 60 | `:MOUNTAIN` | `batch6k_ossaria_vertebrae_hindmoor.py` | `data/raw/773.npy` | `773_the_vertebrae.yaml` | 4-tier Ossarian stone-drum switchback causeway (`5–6` row `sdc5_k6`/`sdc6_k6` cliffs), 3 canyon bridges + animated waterfalls, Canon Trial **Third Vertebra** (`THIRD_VERTEBRA` / `OS_TYRANT_HEART`), Canon **Meridian Survey Post** (Drill Nine, sunburst banner, tent, lineman `S888`, free heal), Secret **Hollow Stone Drum** (`S887`), 2 verified PBS trainers (`Brace`, `Anselm`) |
| **780** | **The Jawbone Ridge** | `96×58` | 60 | `:MOUNTAIN` | `batch6k_ossaria_vertebrae_hindmoor.py` | `data/raw/780.npy` | `780_the_jawbone_ridge.yaml` | 3-tier monumental bleached-sandstone toothed skyline (`5–6` row cliffs + bone-teeth spires), boarded **Darkglass Mine Headframe** (Directorate notice + Lantern Hollow lantern), Canon Hidden Z-Crystal **`BUGINIUMZ`** (`badges >= 13`, dead tree resin), Ch15 Glassfall Sliver #1 at Highest-Tooth Cairn (`S890`), Secret **Cave in the Largest Tooth** (`S889`), Telescope Hiker watching Skaldfast war-smoke, 3 verified PBS trainers (`Njal`, `Wilbur`, `Vela`) |
| **781** | **Hindmoor** | `70×64` | 60 | `:INVERSE` | `batch6k_ossaria_vertebrae_hindmoor.py` | `data/raw/781.npy` | `781_hindmoor.yaml` | Atmospheric Antumbra twilight moor (`5–6` row `lmw5_k6`/`lmw6_k6` slate cliffs), Surfable/Fishable Standing Mirror-Pools (Deep Night-Ferry Vision + Shallow Pool Sliver #2 `S893`), **BESPOKE CH14 CLIFFHANGER MERIDIAN SPONSOR AIRSHIP FLYOVER CUTSCENE** (`S891`, wired cleanly to `Pictures/pf_meridian_airship.png` + `Pictures/pf_meridian_airship_shadow.png`, Pip's *"Who'd sponsor a graveyard?"*, `V135=13`, `V102=15`), Canon Hidden Z-Crystal **`PSYCHIUMZ`** (`badges >= 13`, humming standing stone), **Hindmoor Staithe** (Captain Edda & *Dovetail* hold), Secret **Walk-Backwards Cottage** (`S892`), unused PBS **Mirror Reflection** duel (`[REFLECTION, ???]`), 3 verified PBS trainers (`Morgane`, `Baz`, `Gloam`) |
| **783** | **Duneholt Undersands** | `56×54` | 61 | `:DESERT` | `batch6k_ossaria_vertebrae_hindmoor.py` | `data/raw/783.npy` | `783_duneholt_undersands.yaml` | Subterranean primal magma-and-sand Ossuary beneath Duneholt's dry well (`PF Magma` rivers, `4`-row volcanic/sandstone cliffs, iron-grate escort bridge, Sahar's Foreman Rest Camp), **BFS-proven 2-Seal Magma & Glyph Gate Puzzle** (`S894`/`S895`, solid non-Through sprite gates, `GATE ok` + `walk_from`!), **Unown Glyph Chamber** (Sahar reading *"The Year of Two Weathers"*, Ch14 Glassfall Sliver #5 `S896`), **GROUDON `:GROUDON_UNDERSANDS` MULTI-BAR BOSS CHAMBER** (`S140`, `V109=2`, `V135=12`), 2 verified PBS trainers (`Lorimer`, `Halden`) |
| **784** | **Darkglass Mine 1F** | `56×50` | 57 | `:DARK_CRYSTAL` | `batch6k_darkglass_stonesleep.py` | `data/raw/784.npy` | `784_darkglass_mine.yaml` | Obsidian & fused-glass industrial mine shafts (`4`-row `cvS4_k6`/`cvB4_k6` walls, `Cave Pool` mineral sumps, mine tracks, shot-out & amber work-lamps, Lamp-Runner Rest Camp), **BFS-proven 2-Blast-Door Industrial Mine Puzzle** (`S897` West Breaker -> solid sprite Blast Door A; `S898` East Hoist Lever -> solid sprite Blast Door B to B1F; honors `S301`, `GATE ok` + `walk_from`!), verified PBS Directorate Officer `[MERIDIAN_DIRECTORATE, Grane]` |
| **785** | **Darkglass Mine B1F** | `56×50` | 57 | `:DARK_CRYSTAL` | `batch6k_darkglass_stonesleep.py` | `data/raw/785.npy` | `785_darkglass_mine_b1f.yaml` | Deep fused-glass cathedral core (`4`-row walls, black-mirror moat, shot-out work-lamp row, Quick-Return Lift Console), **BFS-proven 2-Circuit Vault Puzzle** (`S899` Relay A -> solid sprite Bulkhead A; `S900` Fuse Box B -> solid sprite Vault Door B; `GATE ok` + `walk_from`!), verified PBS Officer `[MERIDIAN_DIRECTORATE, Tull]`, **CH14 RAID CLIMAX: Director Helene Marchetti** (`TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 1)`, `:DARK_CRYSTAL`, Mega Houndoom, `:ch14_marchetti` choice, `S139`, `V135=10`) + **Professor Larch**, Canon Hidden Z-Crystal **`FAIRIUMZ`** (`badges >= 13`, under shot-out lamps) |
| **788** | **Stonesleep** | `60×50` | 56 | `:BLEED` | `batch6k_darkglass_stonesleep.py` | `data/raw/788.npy` | `788_stonesleep.yaml` | Quiet petrified-basalt amphitheatre beneath a sea-dream Bleed sky (`5`-row `sdc5_k6`/`rw5_k6` cliffs, `Sand shore` seabed + `Ocean` dream-tide pools, fossil ruins & half-buried skeletons), **Canon Postgame `TRIAL_EVENTS.yaml` Braille Monolith (`PG_SAHAR_MONOLITH`) & West Rock Chamber (`PG_REGI_ROCK`)** + 5 Braille Network Steles, Ch14 Dig Lab Intern Rest Camp, Bonewright Fossil Relic (`S901`), wild `[788]` fossil grass |
| **790** | **Downflame Road** | `84×56` | 60 | `:INVERSE` | `batch6k_downflame_slag_mesa.py` | `data/raw/790.npy` | `790_downflame_road.yaml` | Iconic Antumbra **downhill-both-ways** Inverse road (`5`-row `lmw5_k6`/`rw5_k6` cliffs descending from both ends into sunken mirror-candle basin), 8 **Downward-Burning Candle-Posts** (`pf_g14_candle`), **Hilltop Lantern Hospice** (`sp_chand` + `sh_small`, free heal), Secret **Blown-Out Candle Dark Doorway** (`S902`, `REAPERCLOTH`), 2 verified PBS trainers (`Hatta`, `Orla`) |
| **800** | **The Noonless Road** | `88×56` | 60 | `:INVERSE` | `batch6k_downflame_slag_mesa.py` | `data/raw/800.npy` | `800_the_noonless_road.yaml` | Twilight quarter-to-noon barrow-moor highway (`5–6` row slate cliffs, standing mirror-pools & stone bridges), avenue of **Sundials with No Shortest Mark**, Canon **`"NOON, 1 MILE"` Milestone + Ch15 Glassfall Sliver #4** (`S904`), Secret **One-Minute Working Sundial** (`S903`, `WISEGLASSES`), Barrow Watch-Keeper Rest Shelter, 2 verified PBS trainers (`Ione`, `Drusilla`) |
| **801** | **The Slag Mesa** | `84×56` | 61 | `:WASTELAND` | `batch6k_downflame_slag_mesa.py` | `data/raw/801.npy` | `801_the_slag_mesa.yaml` | Towering industrial slag terraces (`5–6` row `cvA5_k6`/`cvA6_k6`/`qy5_k6` basalt-slag cliffs), glowing warm `PF Magma` slag-falls + black-mirror **Slagglass** pour, riveted iron-grate gantries, rusted Meridian Remediation signs, Canon Hidden Mega Stone **`ABSOLITE`** (`badges >= 14`, warning-cairn on mesa lip), **Slagglass** Ch16 Glassfall Sliver #1 (`S905`) + **Static Heatmor "Torch"** Lv 67 (`S906`, Durant mound), Secret **Cooled Slag Silhouette** (`S907`, `METALCOAT` + `IRONBALL`), Nadir Third-Shift Scrap-Picker Rest Camp, 4 verified PBS trainers (`Ferro`, `Lucasta`, `Kade`, `Mallory`) |

---

## 2. Switch Allocation (`S887..S907`, `0` Collisions Repo-Wide)

Previous highest switch in Batch 6J was `S886`. Batch 6K strictly allocates **`S887..S907`** (`21` switches, verified `0` collisions across all specs, layouts, and plugins; plus canonical `S139`, `S140`, `S160`, `S270`, `S301` Puzzle Skip):

| Switch | Map | Purpose |
|---:|---:|---|
| `S887` | `773` | Canon Secret — Hollow 4th Stone Drum (`HARDSTONE`, `STARPIECE`) |
| `S888` | `773` | Meridian Survey Post — Lattice-Drill Nine lineman gift (`PROTECTIVEPADS`) |
| `S889` | `780` | Canon Secret — Cave in the Largest Tooth (`ROCKGEM`, `DUSKBALL`) |
| `S890` | `780` | Ch15 Glassfall Sliver #1 at the Highest-Tooth Cairn |
| `S891` | `781` | **Ch14 Cliffhanger Meridian Sponsor Airship Flyover Cutscene** (`Pictures/pf_meridian_airship.png` + shadow; `V135=13`, `V102=15`) |
| `S892` | `781` | Canon Secret — Walk-Backwards Moor Cottage (`CLEANSETAG`, `SPELLTAG`) |
| `S893` | `781` | Ch15 Glassfall Sliver #2 in Shallow Standing Mirror-Pool |
| `S894` | `783` | West Telluric Unown Seal Obelisk A (opens solid sprite Magma-Boulder Gate A) |
| `S895` | `783` | East Aquifer Valve Seal Obelisk B (opens solid sprite Ancient Glyph Gate B to Groudon) |
| `S896` | `783` | Ch14 Glassfall Sliver #5 inside Unown Glyph Chamber |
| `S897` | `784` | Darkglass Mine 1F West Junction Breaker A (opens solid sprite Blast Door A) |
| `S898` | `784` | Darkglass Mine 1F East Hoist Counterweight Lever B (opens solid sprite Deep-Shaft Blast Door B) |
| `S899` | `785` | Darkglass Mine B1F West Directorate Relay A (opens solid sprite Bulkhead A) |
| `S900` | `785` | Darkglass Mine B1F East Shot-Lamp Fuse Box B (opens solid sprite Vault Door B to Marchetti & Larch) |
| `S901` | `788` | Bonewright Petrified Village Fossil Relic (`OLDAMBER`, `STARPIECE`) |
| `S902` | `790` | Canon Secret — Blown-Out Downflame Candle Dark Doorway (`REAPERCLOTH`) |
| `S903` | `800` | Canon Secret — The One-Minute Working Sundial (`WISEGLASSES`) |
| `S904` | `800` | Ch15 Glassfall Sliver #4 behind `"NOON, 1 MILE"` Milestone |
| `S905` | `801` | Ch16 Glassfall Sliver #1 inside humming Slagglass bubble |
| `S906` | `801` | Static EventMon — Heatmor "Torch" (Lv 67, Flash Fire) at Durant mound |
| `S907` | `801` | Canon Secret — Cooled Slag Flow Shaped Round Something Large (`METALCOAT`, `IRONBALL`) |

---

## 3. Exhaustive BFS Puzzle & Gate Proofs (`783`, `784`, `785`)

All 3 gated dungeons use solid non-Through `'sprite'` graphics on page 1 + `'walk_from'` seeds inside gated sanctuaries + explicit `'gates'` checks in `build.py --strict`:

| Dungeon Map | State Model | Reachable States | Shortest Solution | Bypasses | Soft-Locks | `build.py --strict` Gate Proof |
|---|---|---:|---:|---:|---:|---|
| **`783` Duneholt Undersands** | `(zone ∈ {0,1,2}, seal_a, seal_b)` | `6` | `4` actions | **`0`** | **`0`** | **`GATE ok`** (`405` shut cells from `[27,47]`, `0` leaks into East/Groudon Chamber!) |
| **`784` Darkglass Mine 1F** | `(zone ∈ {0,1,2}, breaker_a, hoist_b)` | `6` | `4` actions | **`0`** | **`0`** | **`GATE ok`** (`316` shut cells from `[22,37]`, `0` leaks into East Seam/B1F Lift!) |
| **`785` Darkglass Mine B1F** | `(zone ∈ {0,1,2}, relay_a, fuse_b)` | `6` | `4` actions | **`0`** | **`0`** | **`GATE ok`** (`259` shut cells from `[27,45]`, `0` leaks into East/Marchetti Gallery!) |

---

## 4. Verified Bidirectional Warp Stitching (`135 / 135` Passable, `0` Failures)

Every inbound transfer from existing built maps AND every outbound transfer across all 10 Batch 6K maps was programmatically verified against exact tile passability flags on BOTH ends:

| Source Map | Source Coords | Target Map | Landing Coords | Dir | Verified |
|---:|---|---:|---|---|---|
| `360` Cragholm | `(43..45, 73)` | **`773`** The Vertebrae | `(32, 2)` | Down | PASS |
| `761` Spinefall Gorge | `(34..38, 0)` | **`773`** The Vertebrae | `(32, 114)` | Up | PASS |
| **`773`** The Vertebrae | `(30..34, 0)` / `(30..34, 119)` / `(0, 56..60)` | `360` / `761` / **`780`** | `(44,72)` / `(36,2)` / `(92,28)` | Up / Down / Left | PASS |
| `770` Vigil | `(75, 32..36)` | **`780`** The Jawbone Ridge | `(4, 28)` | Right | PASS |
| **`780`** The Jawbone Ridge | `(0, 26..30)` / `(95, 26..30)` / `(47..49, 14)` / `(76..80, 57)` | `770` / **`773`** / **`784`** / **`788`** | `(73,34)` / `(4,58)` / `(22,44)` / `(30,4)` | Left / Right / Up / Down | PASS |
| `770` Vigil | `(0, 32..36)` | **`781`** Hindmoor | `(66, 28)` | Left | PASS |
| **`781`** Hindmoor | `(69, 26..30)` / `(0, 28..32)` | `770` / **`790`** | `(2,34)` / `(80,28)` | Right / Left | PASS |
| **`783`** Duneholt Undersands | `(26..28, 49)` / `(52, 24..28)` | `204` / **`788`** | `(11,20)` / `(4,25)` | Down / Right | PASS |
| `363` Cragholm Lift Galleries | `(39, 46)` | **`784`** Darkglass Mine 1F | `(22, 37)` | Up | PASS |
| **`784`** Darkglass Mine 1F | `(14, 36..38)` / `(21..23, 46)` / `(26..28, 9)` | `363` / **`780`** / **`785`** | `(39,45)` / `(48,16)` / `(27,45)` | Up / Down / Up | PASS |
| **`785`** Darkglass Mine B1F | `(26..28, 47)` | **`784`** Darkglass Mine 1F | `(27, 11)` | Down | PASS |
| **`788`** Stonesleep | `(28..32, 0)` / `(0, 23..27)` | **`780`** / **`783`** | `(78,54)` / `(50,26)` | Up / Left | PASS |
| `380` Gravenmoor | `(41..43, 67)` | **`790`** Downflame Road | `(14, 1)` | Down | PASS |
| **`790`** Downflame Road | `(13..15, 0)` / `(83, 26..30)` | `380` / **`781`** | `(42,65)` / `(4,30)` | Up / Right | PASS |
| `380` Gravenmoor | `(83, 23..25)` | **`800`** The Noonless Road | `(1, 12)` | Right | PASS |
| `804` Barrow of the Wardens | `(23..25, 42)` | **`800`** The Noonless Road | `(36, 4)` | Down | PASS |
| **`800`** The Noonless Road | `(0, 11..13)` / `(35..37, 2)` / `(87, 26..30)` | `380` / `804` / **`801`** | `(81,24)` / `(24,40)` / `(4,28)` | Left / Up / Right | PASS |
| `808` The Hush | `(32..36, 0)` | **`801`** The Slag Mesa | `(34, 52)` | Up | PASS |
| **`801`** The Slag Mesa | `(32..36, 55)` / `(0, 26..30)` / `(83, 24..28)` | `808` / **`800`** / `811` (guarded) | `(34,2)` / `(84,28)` / `(4,32)` | Down / Left / Right | PASS |

---

## 5. QA & Visual Self-Audit Summary

- **`mapgen/build.py --strict --no-preview` (all 10 maps):** **`10 maps; 0 warnings`** + **`3/3 GATE ok`** (`783`, `784`, `785`) + **`0` `STANDON` warnings**!
- **Ruby `Marshal.load` binary integrity (`maps_out/Data/Map*.rxdata` & synced `/home/antigravity/pf_engine_run/game/Data/`):** **`10/10 OK`**!
- **`tools/validate_map_trainers.py --strict` (isolated 10 Batch 6K maps):** **`22 battle reference(s) in 10 map(s): 0 error(s), 0 warning(s)`** (plus Boss `:GROUDON_UNDERSANDS`, Z-Crystals `BUGINIUMZ`/`PSYCHIUMZ`/`FAIRIUMZ`, Mega Stone `ABSOLITE`, and Trials `THIRD_VERTEBRA`, `PG_SAHAR_MONOLITH`, `PG_REGI_ROCK`).
- **Case-sensitive sprite & picture audit:** **`68/68` Character sprites + `2/2` bespoke Meridian Airship Pictures verified**, `0` missing.
- **Raw `.npy` grids:** **`10/10` saved** in `mapgen/data/raw/<ID>.npy`.
- **PassGuard / Walkable Water / `nt_stump_big` / Sliding Ice:** **`0` regressions across all 10 maps**.
- **Visual Self-Audit on Proof Sheet 255 (5 sliced horizontal strips inspected via `view_file` before & after polish):**
  - Caught & moved floating south-east brazier (`(31,46) -> (29,46)`) and Dig Foreman (`(29,44) -> (28,44)`) off magma rim onto solid landing in `783 Duneholt Undersands`, and upgraded Groudon's altar from wooden `pf_shrine` to carved stone monolith + twin marble pillars (`nr_col`).
  - Swapped snow-roofed `wb_hut` for warm timber moorland `sh_small` on `781 Hindmoor` & `790 Downflame Road`, trimmed grass pad cleanly away from Pip on `781`, and shifted `790` NW Gate signpost 1 tile east clear of the right brazier flame.
  - Lifted `788 Stonesleep` north chalk-arch 2 tiles north (`(27,16)`) and swapped wooden `pf_shrine` for carved basalt Braille Monolith (`pf_roadstone`) for clean separation.
  - Repositioned `801 The Slag Mesa` Scrap-Picker Shelter (`(25,45)`), Scrap-Picker NPC (`(28,51)`), banner (`(30,48)`), and South Trailhead Sign (`(30,54)`) for wide-open, zero-overlap framing on exact `808` Hush arrival.
