# Act III/IV Batch 6J — Zenith, Verdigris, Obsidian Barrows & Geode Hollow Grand v2 Map Architecture (`447 → 459` Certified Maps)

**Date:** 2026-12-03  
**Milestone:** `447 → 459` certified Grand v2 maps (leaving ONLY **18** active maps remaining across all of Velmora!)  
**Proof Sheet:** `previews/251_batch6j_zenith_verdigris_geode_proof.png` (`1280×4578px` — 4×3 full-map overviews + 18 crisp 1:1 `512×384` arrival & hero-landmark camera viewports with live sprites)

---

## 1. Complete 12-Map Manifest

| ID | Map Name | Size | TS | Field | Generator Script | Raw Grid | Spec YAML | Key Highlights |
|---:|---|---:|---:|---|---|---|---|---|
| **740** | **Conductors' Causeway** | `72×84` | 60 | `:STORMFRONT` | `batch6j_zenith_verdigris.py` | `data/raw/740.npy` | `740_conductors_causeway.yaml` | Elevated Zenith rail & brass conductor viaduct (`5–6` row piers), iron-grate bridges + overhead cables, hovering airships, Ch12 Cliffhanger Lagging-Reflection Puddle (`S870`), Grounded-Conductor Quiet Sanctuary (`S869`, `AMPHAROS`), 4 PBS trainers (`Coyle`, `Ferro`, `Zia`, `Emeric`) |
| **741** | **The Wired Wood** | `80×84` | 53 | `:SILKWOOD` | `batch6j_zenith_verdigris.py` | `data/raw/741.npy` | `741_the_wired_wood.yaml` | Borderland Zenith/Elowen copper-trellis woodland (`5`-row mossy cliffs, 3–4 row canopy), vine-wrapped pylons & overhead cables, brook & timber bridges, Secret Clockwork Greenhouse-Factory (`S871`, `cv_lantern`, `KLANG`, `VESPIQUEN`), 3 PBS trainers (`Ivy`, `Jasper`, `Hattie`) |
| **742** | **Mirror Mere** | `62×56` | 53 | `:MINDSCAPE` | `batch6j_zenith_verdigris.py` | `data/raw/742.npy` | `742_mirror_mere.yaml` | Frozen-in-summer reflective prism-lake (non-sliding glaze-ice mirror center + Surfable `Still water` coves), Archseer Imre Dask (`DASK`), Eevee Octave 7/8 **Lento** (`OCTAVE_LENTO` + `GLACEON` + reflection under ice), **3 `MERE_CRACK`** events, Postgame **`PG_LAKE_UXIE`** Ripple (Knowledge), 3 PBS trainers (`Lowell`, `Ondine`, `Odilon`) |
| **750** | **Verdigris** | `72×58` | 55 | `:SILKWOOD` | `batch6j_zenith_verdigris.py` | `data/raw/750.npy` | `750_verdigris.yaml` | 3-tier oxidized-copper & brass market/workshop town (`5`-row retaining cliffs), patina canal & 3 arched bridges, staggered 1:2:3 skyline (`gl_hall`, `cv_pc` door `(26,16)` `T750_PC`, `sp_inn`, `sp_pots`, `sp_cloth`, `sp_cafe`, `wh_a`), Patina-Bell Artisan Quest (`S872`), live Poké Mart, `HealingSpot: [750, 26, 17]` |
| **751** | **Verdigris Pokémon Center** | `21×16` | 34 | `:NONE` | `batch6j_zenith_verdigris.py` | `data/raw/751.npy` | `751_verdigris_pc.yaml` | Grand Regional `pckit` PC — bespoke oxidized-copper (`SAGE_MARBLE`, `EMERALD_MOSS_RUG`) & warm brass (`OAK`, `BRASS_LAMP`, `WALL_CLOCK_GOLD`, `WOOD_BENCH`), 7-wide unobstructed `wood` Healing Sanctuary, Copper-Kettle Hearth (free heal), Assay Workbench, `31` shadows, **`0px` black void** at `(10, 10)` |
| **755** | **Widdershins Walk** | `100×56` | 60 | `:INVERSE` | `batch6j_widdershins_kingsmead_barrows.py` | `data/raw/755.npy` | `755_widdershins_walk.yaml` | Counter-clockwise Antumbra sky-colonnade (`5–6` row marble/obsidian cliffs over twilight void), reversed-shadow `nr_col` colonnade, suspended skybridges, Secret Widdershins Sundial Court (`S873`), `CHANDELURE` & `MALAMAR`, 3 PBS trainers (`Umbra`, `Gloam`, `Lucasta`) |
| **756** | **Kingsmead** | `74×90` | 53 | `:MEADOW` | `batch6j_widdershins_kingsmead_barrows.py` | `data/raw/756.npy` | `756_kingsmead.yaml` | Grand Elowen royal meadowland beneath the glittering **Glassfall Scar** (`5`-row Crownwall cliff with crystal seams), ruined royal stud stables (`RAPIDASH`, `PONYTA`), Horse-Fair oval paddock & racing errand (`S875`), Eternal Farrier's Forge secret (`S874`), 4 PBS trainers (`Hugh`, `Jeb`, `Arabella`, `Merrin`) |
| **760** | **The Obsidian Barrows** | `88×58` | 60 | `:INVERSE` | `batch6j_widdershins_kingsmead_barrows.py` | `data/raw/760.npy` | `760_the_obsidian_barrows.yaml` | Volcanic-glass necropolis ridge (`5–6` row basalt cliffs overlooking inverted sky-desert plinths), monumental Obsidian Tomb-Mirrors (`gt_gate4`, `gt_tower`, `gl_graves`), canon **`AN_SHADOWS_UP`** ("Shadows Fall Upward", `S877`, `ELEMENTALSEED ×2`), Secret Mirror-With-No-Tomb (`S876`), `GOLURK`, `HOUNDSTONE`, `RUNERIGUS`, `ABSOL` |
| **761** | **Spinefall Gorge** | `72×90` | 60 | `:DESERT` | `batch6j_widdershins_kingsmead_barrows.py` | `data/raw/761.npy` | `761_spinefall_gorge.yaml` | Towering **`5–6` row sheer Ossarian sandstone canyon cliffs (`sdc6_j6`)**, roaring central river spanned by **3 suspension & stone bridges**, twin multi-tier animated waterfalls plunging over pale fossil rib-arches, Secret Dry Cave Behind the Waterfall (`S878`, `TYRUNT` & `ARCHEN`), Geode Hollow crystal cave mouth, Surveyor free-heal camp |
| **764** | **Geode Hollow 1F** | `54×50` | 57 | `:CRYSTAL_CAVERN` | `batch6j_geode_yesterdays.py` | `data/raw/764.npy` | `764_geode_hollow.yaml` | Crystal-studded subterranean cavern (`4`-row `cvS4_j6`/`cvB4_j6` cliffs), luminous `Cave Pool` basins, **BFS-proven 2-Prism Resonance Puzzle** (`S879` Quartz -> `S880` Tourmaline -> B1F stairwell; honors `S301` Puzzle Skip), Geologist Camp (free heal), `CARBINK`, `SABLEYE`, `MAWILE` |
| **765** | **Geode Hollow B1F** | `54×50` | 57 | `:CRYSTAL_CAVERN` | `batch6j_geode_yesterdays.py` | `data/raw/765.npy` | `765_geode_hollow_b1f.yaml` | Deep amethyst & prism crystal core moat encircling the **Central Amethyst Geode Core Island**, **BFS-proven 3-Node Chromatic Prism Alignment Puzzle** (`S881` Amethyst -> `S882` Sapphire -> `S883` Emerald -> Core Sanctum; honors `S301`), Heart-Crystal Reliquary (`S884`: `EVIOLITE`, `ROCKGEM`, `COMETSHARD`), Quick-Return Warp Crystal, `GLIMMORA`, `METANG`, `AGGRON` |
| **772** | **Yesterday's Road** | `72×64` | 60 | `:INVERSE` | `batch6j_geode_yesterdays.py` | `data/raw/772.npy` | `772_yesterdays_road.yaml` | Eerie time-scarred Antumbra highway (`5–6` row cliffs over twin skybridge chasms), **7 interactive Countdown/Count-Up Milestones** (`III → II → I → 0 → I → II → III`), Twin Synod Double-End Tollbooths (`S886`), Canon Secret **"Earlier You"** (`S885`, `PLAYER_A`, `QUICKCLAW`), `MISMAGIUS`, `LAMPENT`, `ZOROARK` |

---

## 2. Switch Allocation (`S869..S886`, 0 Collisions Repo-Wide)

Previous highest switch in Batch 6I was `S868`. Batch 6J strictly allocates **`S869..S886`** (`18` switches, verified `0` collisions across all specs, layouts, and plugins; plus canonical `S301` Puzzle Skip):

| Switch | Map | Purpose |
|---:|---:|---|
| `S869` | `740` | Grounded-Conductor Quiet Sanctuary cache (`MAGNET`, `CELLBATTERY`) |
| `S870` | `740` | Ch12 Cliffhanger Lagging-Reflection Puddle observed |
| `S871` | `741` | Clockwork Greenhouse-Factory cache (`ELECTIRIZER`, `HONEY ×3`) |
| `S872` | `750` | Verdigris Rain-Copper Patina Bell artisan keepsake (`METALCOAT`, `LIGHTCLAY`) |
| `S873` | `755` | Widdershins Sunwise-Three-Times Sundial secret (`SPELLTAG`, `DUSKSTONE`) |
| `S874` | `756` | Eternal Farrier's Forge untended fire secret (`FLAMEORB`, `IRONBALL`) |
| `S875` | `756` | Horse-Fair Paddock Exhibition Lap racing errand (`SILKSCARF`, `CHARCOAL`) |
| `S876` | `760` | Freestanding Mirror-With-No-Tomb secret (`REAPERCLOTH`, `DUSKSTONE`) |
| `S877` | `760` | `AN_SHADOWS_UP` ("Shadows Fall Upward") Vigil Medium sidequest (`ELEMENTALSEED ×2`) |
| `S878` | `761` | Dry Cave Behind the Spinefall Waterfall fossil nest (`OLDAMBER`, `HARDSTONE`) |
| `S879` | `764` | Geode Hollow 1F West Quartz Resonance Prism attuned (opens East Bridge) |
| `S880` | `764` | Geode Hollow 1F East Tourmaline Resonance Prism attuned (opens B1F Stairwell) |
| `S881` | `765` | Geode Hollow B1F West Amethyst Prism Node aligned (opens SE Bridge) |
| `S882` | `765` | Geode Hollow B1F East Sapphire Prism Node aligned (opens North Emerald Gallery) |
| `S883` | `765` | Geode Hollow B1F North Emerald Prism Node aligned (opens Central Amethyst Core) |
| `S884` | `765` | Geode Hollow B1F Amethyst Heart-Crystal Reliquary (`EVIOLITE`, `ROCKGEM`, `COMETSHARD`) |
| `S885` | `772` | Secret "Earlier You" traveller encounter at Milestone 0 (`QUICKCLAW`) |
| `S886` | `772` | Twin Veiled Synod Double-End Toll receipt (`PEARL`) |

---

## 3. Exhaustive BFS Puzzle & Connectivity Proofs (`764` & `765` Geode Hollow)

| Dungeon Map | State Model | Reachable States | Shortest Solution | Bypasses | Soft-Locks | Puzzle Skip (`S301`) |
|---|---|---:|---:|---:|---:|---|
| **`764` Geode Hollow 1F** | `(zone ∈ {0,1,2}, prism_a, prism_b)` | `6` | `4` actions (`Tune Quartz A → Cross Bridge → Tune Tourmaline B → Ascend to B1F`) | **`0`** | **`0`** (every reachable state reaches both Exit & B1F!) | Honored on all gate events |
| **`765` Geode Hollow B1F** | `(zone ∈ {0,1,2,3}, n1, n2, n3)` | `10` | `6` actions (`Align Amethyst → Cross SE Bridge → Align Sapphire → Enter North Gallery → Align Emerald → Cross Core Bridge`) | **`0`** | **`0`** (every reachable state reaches both Exit & Heart-Crystal + Quick-Return Crystal!) | Honored on all gate events |

---

## 4. Verified Bidirectional Warp Stitching (`169 / 169` Passable, `0` Failures)

Every existing adjacent spec's inbound transfer AND every outbound Batch 6J transfer was programmatically verified against exact tile passability flags on BOTH maps:

| Source Map | Source Coords | Target Map | Landing Coords | Dir | Verified |
|---:|---|---:|---|---|---|
| `324` Skybridge Ward | `(47, 14..16)` | **`740`** Conductors' Causeway | `(2, 65)` | Right | PASS (100% passable) |
| **`740`** Conductors' Causeway | `(0, 63..67)` | `324` Skybridge Ward | `(46, 15)` | Left | PASS |
| **`740`** Conductors' Causeway | `(34..38, 0)` | **`741`** The Wired Wood | `(38, 80)` | Up | PASS |
| **`740`** Conductors' Causeway | `(71, 28..32)` | `744` Stormwatch Spire 1F | `(10, 23)` | Up | PASS |
| **`741`** The Wired Wood | `(36..40, 83)` | **`740`** Conductors' Causeway | `(36, 2)` | Down | PASS |
| **`741`** The Wired Wood | `(0, 16..20)` | **`750`** Verdigris | `(69, 28)` | Left | PASS |
| `602` Candle Down | `(109, 22..26)` | **`750`** Verdigris | `(2, 28)` | Right | PASS |
| **`750`** Verdigris | `(0, 26..30)` | `602` Candle Down | `(107, 24)` | Left | PASS |
| **`750`** Verdigris | `(71, 26..30)` | **`741`** The Wired Wood | `(3, 18)` | Right | PASS |
| **`750`** Verdigris | `(26, 16)` `T750_PC` | **`751`** Verdigris PC | `(10, 14)` | Up | PASS (bidirectional door/exit) |
| `743` Antumbra Threshold | `(36..40, 55)` | **`742`** Mirror Mere | `(34, 4)` | Down | PASS |
| `753` Glassmere | `(0, 27..30)` | **`742`** Mirror Mere | `(58, 22)` | Left | PASS |
| `752` Looking-Glass Wood | `(0, 26..29)` | **`742`** Mirror Mere | `(58, 30)` | Left | PASS |
| **`742`** Mirror Mere | `(32..36, 0)` / `(61, 20..24)` / `(61, 28..32)` | `743` / `753` / `752` | `(38,53)` / `(2,28)` / `(2,28)` | Up / Right / Right | PASS |
| `743` Antumbra Threshold | `(36..40, 0)` | **`755`** Widdershins Walk | `(34, 52)` | Up | PASS |
| `340` Lucent Athenaeum | `(0, 23..25)` | **`755`** Widdershins Walk | `(97, 40)` | Left | PASS |
| **`755`** Widdershins Walk | `(32..36, 55)` / `(99, 38..42)` | `743` / `340` | `(38, 2)` / `(2, 24)` | Down / Right | PASS |
| `594` Wallshadow Row | `(42..45, 1)` | **`756`** Kingsmead | `(55, 86)` | Up | PASS |
| `603` The Highwold | `(0, 38..42)` | **`756`** Kingsmead | `(70, 28)` | Left | PASS |
| `752` Looking-Glass Wood | `(83, 30..34)` | **`756`** Kingsmead | `(2, 45)` | Right | PASS |
| **`756`** Kingsmead | `(53..57, 89)` / `(73, 26..30)` / `(0, 43..47)` | `594` / `603` / `752` | `(43,3)` / `(2,40)` / `(81,32)` | Down / Right / Left | PASS |
| `770` Vigil | `(36..39, 11)` | **`760`** The Obsidian Barrows | `(34, 52)` | Up | PASS |
| **`760`** The Obsidian Barrows | `(32..36, 57)` / `(87, 26..30)` | `770` / **`761`** | `(37, 13)` / `(3, 76)` | Down / Right | PASS |
| **`761`** Spinefall Gorge | `(0, 74..78)` / `(58..60, 40)` / `(34..38, 0)` | **`760`** / **`764`** / `773` (guarded) | `(84,28)` / `(24,44)` / `(32,114)` | Left / Up / Up | PASS |
| **`764`** Geode Hollow 1F | `(23..25, 46)` / `(25..27, 9)` | **`761`** / **`765`** | `(59, 42)` / `(26, 44)` | Down / Up | PASS |
| **`765`** Geode Hollow B1F | `(25..27, 46)` | **`764`** Geode Hollow 1F | `(26, 10)` | Down | PASS |
| `770` Vigil | `(36..40, 57)` | **`772`** Yesterday's Road | `(34, 4)` | Down | PASS |
| **`772`** Yesterday's Road | `(32..36, 0)` / `(32..36, 63)` / `(71, 28..32)` | `770` / `340` / `768` | `(38,55)` / `(23,38)` / `(34,45)` | Up / Up / Up | PASS |

---

## 5. QA & Visual Self-Audit Summary

- **`mapgen/build.py --strict --no-preview` (all 12 maps):** **`12 maps; 0 warnings`**!
- **Ruby `Marshal.load` binary integrity (`maps_out/Data/Map*.rxdata`):** **`12/12 OK`** (all 12 synced to `/home/antigravity/pf_engine_run/game/Data/`).
- **`tools/validate_map_trainers.py --strict` (isolated Batch 6J maps):** **`17 battle reference(s) in 12 map(s): 0 error(s), 0 warning(s)`** (plus Trials plugin hooks `OCTAVE_LENTO`, `MERE_CRACK` ×3, `PG_LAKE_UXIE` on `742`).
- **Case-sensitive sprite audit:** **`73/73` verified**, `0` missing.
- **Item symbol audit (`pbs/items.txt`):** **`55/55` verified**, `0` invalid.
- **PassGuard / Walkable Water / `nt_stump_big` / Sliding Ice:** **`0` regressions across all 12 maps**.
- **751 Verdigris PC (`21×16`):** `BFS=157`, `c80=11`, `shad=31`, `pg=0`, `ot=0`, **`void=0px`**!
- **Visual Self-Audit on Proof Sheet 251 (5 sliced horizontal strips inspected via `view_file`):**
  - Caught & eliminated orange autumn-leaf `lm_wear1` flecks on steel/Antumbra/crystal maps (`740`, `755`, `760`, `761`, `764`, `765`, `772`).
  - Upgraded `741` Clockwork Greenhouse from tavern `gl_hall` + adjacent `gl_shed` to standalone glowing conservatory `cv_lantern` (`12×9`) and shifted brook-side arclamps cleanly onto dry ground.
  - Shifted `750` canal-bank `pf_lantern` posts 2 tiles north onto dry cobblestone banks so zero posts stand in canal water.
  - Replaced double-stamped `fw_fall` on `761` Spinefall Gorge lower cliff with pure seamless animated `RJ Waterfall` cascades blending directly into the canyon river.
