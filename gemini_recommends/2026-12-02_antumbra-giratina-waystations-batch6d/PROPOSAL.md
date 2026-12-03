# Batch 6D — Antumbra Crypts, Giratina's Reverse Depths, Waystation Towns & Accord Archive (11 Certified Maps → 387 Total)

**Date:** 2026-12-02  
**Standard:** Pokémon Prismfall v2 Grand Map Architecture (`prismfall-map-v2`)  
**Visual Proof:** `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/231_batch6d_antumbra_giratina_waystations_proof.png` (`1280×3414px`, all 11 full-map overviews + 14 crisp 1:1 `512×384` live-sprite arrival & hero-landmark viewports)

---

## 1. Certified Map Roster & QA Table

| Map ID | Name | Dimensions | Tileset | Field | Key Canon Features, Puzzles & Live Links | Strict QA |
| :---: | :--- | :---: | :---: | :---: | :--- | :---: |
| **743** | **Antumbra Threshold** | `76×56` | TS 53 (`PF Rejuv Wild`) | `:INVERSE` | 5-row stepped dusk cliffs (`sh5_d6`/`rw5_d6`), centered monolith gateway (`cx=38`), flanking uphill waterfalls, `depthkit.py` cast shadows (122), Ch13 *"Don't Look Back"* (`V134 2→3`, `S134`, `GO_LOOKING_BACK`), Archseer Dask, mirror-writing signpost, `AN_UMBRELLA` + `HATENNA` pavilion, PBS `[PSYCHIC_M, Thaddeus]` & `[CHANNELER, Drusilla]`, **live East trail → 752** `(1, 28)` | PASS (`0` warn, `pg=0`, BFS `2673`) |
| **768** | **The Dreaming Quarter** | `68×52` | TS 60 (`PF Rejuv Lumen`) | `:BLEED` | **Live warp synced** from `360` Cragholm at exact `(34, 15)` facing `left` (+ live return to `360` `(1, 36)`), 5-row canyon cliffs, `depthkit.py` shadows (101), drifting lantern walkways over moonlit pools, Fixed sleepers' dream mirages (Wedding, Cave-In, Old Hound), static `Komala` (Lv 60, Comatose), Glassfall Sliver (Ch14 #4) | PASS (`0` warn, `pg=0`, BFS `2264`) |
| **804** | **Barrow of the Wardens** | `49×45` | TS 59 (`PF Rejuv Manor`) | `:CAVE` | Exact `cx=24` sunken necropolis, all **18 Replica-Plate Warden Alcoves** with canon inscriptions, **BFS-proven** Twin Vigil Brazier exploration loop (`25` states, `0` bypasses, `0` soft-locks) unsealing **live north stairs → 805** `(19, 29)`, NW Sableye gem-niche hidden **`SABLENITE`** (`badges >= 14`), Aldous's gravestone, Revenant Lord Faraday, PBS `[CHANNELER, Umbra]` | PASS (`0` warn, `pg=0`, BFS `1044`) |
| **805** | **Barrow Sanctum** | `39×33` | TS 59 (`PF Rejuv Manor`) | `:HOLLOW_CATHEDRAL` | Exact `cx=19` candlelit royal crypt sanctum, elevated Nameless Warden Altar with centered visible **`GENGARITE`** (`badges >= 14`), West Bell of AF 211 + static **`Bronzong "Six O'Clock"`** (Lv 66, Heavy Metal), East Ysolde vigil heal flame, centered `lm_sun` **Barrow-Door Into the Sky** (`V136 9→10`) → **live warp to 806** `(27, 46)`, **live return → 804** `(24, 8)` | PASS (`0` warn, `pg=0`, BFS `406`) |
| **806** | **Giratina's Reverse Depths** | `55×51` | TS 60 (`PF Rejuv Lumen`) | `:INVERSE` | Exact `cx=27` 3-tier crystal-void floating boss sanctuary (>18% value separation: dark obsidian Tier 1/2 vs luminous marble Tier 3), **BFS-proven** Reversal Bell & Twin Mirror-Stone Distortion Seal puzzle (`34` states, `S566..S569` → `GRISEOUSORB` + postgame portal to `910`), optional `[REFLECTION, ???]` Inverse duel, centered **Giratina Origin Trial Arena** (`Followers/GIRATINA_1` → `Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)`, `S143`, `V136=11`), NW Ruin Route Black Glass Pane (`:ch15_look_back`), **live return → 805** `(19, 21)`, **live NE rift → 808** `(34, 51)` | PASS (`0` warn, `pg=0`, BFS `820`) |
| **808** | **The Hush** | `68×54` | TS 53 (`PF Rejuv Wild`) | `:BLEED` | Silent audio (`bgm: ''`, `map_audio: {bgm: '', bgs: ''}`), 5-row dusk bluffs, `depthkit.py` shadows (56), dense 3–4 row dark pine canopy, serene central mirror pond + pier with Glassfall Sliver (Ch15 #5), Hidden West Exploration Alcove (`SPELLTAG`, hidden `DUSKSTONE`, silent echo), Ch15 close trigger (`V136 11→12`, `V102=16`), **live south rift → 806** `(36, 11)` | PASS (`0` warn, `pg=0`, BFS `2384`) |
| **770** | **Vigil** | `76×58` | TS 60 (`PF Rejuv Lumen`) | `None` | Antumbra/Ossaria border watch-town, 5-row retaining cliffs, `depthkit.py` shadows (199), centered **Grave Glass** monument (`cx=38`, `gt_gate6` + twin watchtowers + Ch14 Embalmer `V135 0→1`), West PC Terrace (**live `T770_PC` → 771**, `HealingSpot: [770, 22, 16]`, Ch15 Siege News Courier `V136 1→2`), East **House of Echoes** (`gl_hall` + `OS_UNQUIET_ELECTOR` + `YAMASK_1`), SE Odessa Gale Post Skiff Mooring | PASS (`0` warn, `pg=0`, BFS `2948`) |
| **771** | **Vigil Pokémon Center** | `21×16` | TS 34 (`Prismfall Interior`) | `None` | Built via `pckit.py` primitives: bespoke Antumbra-slate / Ossaria-ochre Vigil-Lantern skin, 3-tile vaulted slate back wall, 7-wide unobstructed carved `sandstone` Healing Sanctuary (`c80=11`), canonical Ch14/Ch15 Wardens' Circular screen, 29 automatic TS 34 shadows, **0px black void** in `512×384` arrival viewport | PASS (`0` warn, `pg=0`, `ot=0`, `0px` void) |
| **850** | **Mothwell** | `74×56` | TS 55 (`PF Rejuv City`) | `None` | Nadir/Elowen amber-lantern canal hamlet, 5-row terraced village & 3 timber bridges over root-river canal, `depthkit.py` shadows (224), fluttering `VOLCARONA`/`FROSMOTH`/`MOTHIM`, **live `T850_PC` → 851** (`HealingSpot: [850, 26, 16]`), SW Hay Barn visible **`SNORLIUMZ`** (`badges >= 16`), SE Lantern-Pool static **`Morelull "Lamp"`** (Lv 74) + Glassfall Sliver (Ch18 #4), 3-lamp *"Lantern Moths"* sidequest (`S769..S771`), Fen & Posy, verified PBS `[BUGCATCHER, Jasper]` & `[PICNICKER, Hattie]` | PASS (`0` warn, `pg=0`, BFS `2464`) |
| **851** | **Mothwell Pokémon Center** | `21×16` | TS 34 (`Prismfall Interior`) | `None` | Built via `pckit.py` primitives: bespoke warm Nadir-amber / Elowen-timber Lantern-Moth skin, 3-tile vaulted Sheridan cedar wall, 7-wide unobstructed `wood` Healing Sanctuary (`c80=11`), emerald-moss & amber rugs, West lantern-moth tea hearth, East river-chart desk, 30 automatic TS 34 shadows, **0px black void** in `512×384` arrival viewport | PASS (`0` warn, `pg=0`, `ot=0`, `0px` void) |
| **838** | **Accord Archive** | `35×30` | TS 59 (`PF Rejuv Manor`) | `:MINDSCAPE` | **Live warp synced** from `821` The Drownings at exact `(17, 27)` facing `up` (+ **live return → 821** `(71, 19)`), exact `cx=17` vaulted ivory-marble & mahogany library, rose oculus, Secret Articles original vitrine, centered **Warden Brann Holloway** (`BRANN.png`) delivering his gentle Ch17 confession & **Maren's Hymn Page** (`V138 5→6`), twin oilskin-case reading galleries & sealed NW/NE relic alcoves | PASS (`0` warn, `pg=0`, BFS `439`) |

---

## 2. Layout Modules & Verification Gates

- **Generators Added (Gemini-owned `mapgen/layouts/` only):**
  - `mapgen/layouts/batch6d_antumbra_crypts.py` (`743`, `768`, `804`, `805`, `806`)
  - `mapgen/layouts/batch6d_waystations.py` (`808`, `770`, `771`, `850`, `851`)
  - `mapgen/layouts/batch6d_accord_archive.py` (`838` + Proof Sheet `231` renderer)
- **Verification Results:**
  - `python3 -I mapgen/build.py --strict --no-preview 743 768 770 771 804 805 806 808 838 850 851`: **11 maps; 0 warnings, 0 errors.**
  - Ruby `Marshal.load` check: **11/11 OK.**
  - `python3 -I mapgen/verify.py`: **11/11 byte-identical roundtrip PASS.**
  - `python3 -I tools/validate_map_trainers.py --base-pbs /home/antigravity/pf_engine_run/game/PBS --strict` (Batch 6D maps): **6 battle references in 11 maps: 0 errors, 0 warnings.**
  - Character sprite file audit against `/home/antigravity/pf_engine_run/game/Graphics/Characters/`: **93 sprite references checked, 0 missing.**
  - Clean engine sync: copied **only** the 11 new `Map*.rxdata` files to `/home/antigravity/pf_engine_run/game/Data/`; `MapInfos.rxdata`, `021_QuietWard.rb`, and all Claude-owned paths untouched.
- **Visual QA Fixes Applied During Proof 231 Review:**
  - Audited and fixed multi-page event condition schema from `'if'` → exact `build.py` `'cond': {'switch': ...}` / `'cond': {'self': 'A'}` so Giratina Origin (`806`), Gengarite & Bronzong (`805`), Komala (`768`), Snorlium Z & Morelull (`850`), and all Glassfall Slivers render live and activate properly in Essentials.
  - Eliminated phantom cliff-foot shadow bar inside flat `808` Silent Mirror Pond while preserving all 5-row bluffs.
  - Upgraded `806` Tier 2 to darker obsidian-slate cliffs/floors (`cvZ5_d6`) for >18% luminance separation below Giratina's pale marble Tier 3 sanctuary.
  - Framed `743` twin uphill waterfalls inside the central monolith gateway viewport, stamped `lm_sun` cleanly onto `805` Layer 0, and opened clean 1-tile spacing between `CHART_TABLE` and `TIMBER_SIDEBOARD` on `851`.
