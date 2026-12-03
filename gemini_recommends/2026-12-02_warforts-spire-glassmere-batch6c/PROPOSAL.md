# Batch 6C Handoff — War Fortresses, Zenith Stormwatch Spire & Glassmere Mirror Realm (11 Maps)

**Date:** 2026-12-02  
**Owner:** Gemini (Map Architecture & Visual Proof) -> Claude (PBS / Story / Neighbor Warp Integration)  
**Standard:** Pokémon Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`)

---

## 1. Built Maps Summary (11 New Maps -> 376 Certified Maps)

| ID | Map Name | Dimensions | TS | Field (`FIELD_DEFAULTS`) | Layout Script | Spec File |
|---:|---|---:|---:|---|---|---|
| **921** | Skaldfast - Outer Walls | `80×60` | 52 | `:SNOWY_MOUNTAIN` | `mapgen/layouts/batch6c_war_fortresses.py` | `mapgen/specs/921_skaldfast_outer_walls.yaml` |
| **922** | Skaldfast - Rime Keep | `68×54` | 52 | `:FROZEN_LAKE` | `mapgen/layouts/batch6c_war_fortresses.py` | `mapgen/specs/922_skaldfast_rime_keep.yaml` |
| **923** | Skaldfast - Great Hall | `37×29` | 59 | `:FROZEN_LAKE` | `mapgen/layouts/batch6c_war_fortresses.py` | `mapgen/specs/923_skaldfast_great_hall.yaml` |
| **927** | Cinder Cape Warfort | `80×60` | 61 | `:VOLCANIC` | `mapgen/layouts/batch6c_war_fortresses.py` | `mapgen/specs/927_cinder_cape_warfort.yaml` |
| **744** | Stormwatch Spire 1F | `21×25` | 60 | `:STORMFRONT` | `mapgen/layouts/batch6c_zenith_spire.py` | `mapgen/specs/744_stormwatch_spire_1f.yaml` |
| **745** | Stormwatch Spire 2F | `33×31` | 60 | `:STORMFRONT` | `mapgen/layouts/batch6c_zenith_spire.py` | `mapgen/specs/745_stormwatch_spire_2f.yaml` |
| **746** | Stormwatch Spire Roof | `33×31` | 60 | `:STORMFRONT` | `mapgen/layouts/batch6c_zenith_spire.py` | `mapgen/specs/746_stormwatch_spire_roof.yaml` |
| **748** | The Shattered Sky | `68×54` | 60 | `:BLEED` | `mapgen/layouts/batch6c_zenith_spire.py` | `mapgen/specs/748_the_shattered_sky.yaml` |
| **752** | The Looking-Glass Wood | `84×64` | 53 | `:MINDSCAPE` | `mapgen/layouts/batch6c_looking_glass.py` | `mapgen/specs/752_the_looking_glass_wood.yaml` |
| **753** | Glassmere | `68×56` | 55 | `:MINDSCAPE` | `mapgen/layouts/batch6c_looking_glass.py` | `mapgen/specs/753_glassmere.yaml` |
| **754** | Glassmere Pokémon Center | `21×16` | 34 | `:NONE` | `mapgen/layouts/batch6c_looking_glass.py` | `mapgen/specs/754_glassmere_pc.yaml` |

---

## 2. Exact Warp & Neighbor Link Coordinates for Claude

### A. Live Bidirectional Links (Already Parity-Synced with Certified Maps!)
- **`324 Skyreach - Skybridge Ward` <-> `744 Stormwatch Spire 1F`:**
  - `324` North Lift `(27..29, 0)` -> **`744 (10, 22, up)`** *(dead-center on `cx=10` arrival tile!)*
  - `744` South Exit `(9..11, 24)` -> **`324 (28, 1, down)`** *(verified passable!)*
- **`340 Lucent - Athenaeum Quarter` <-> `748 The Shattered Sky`:**
  - `340` Observatory Apprentice `(28, 39)` -> **`748 (18, 33, up)`** *(SW Colonnade Landing Terrace!)*
  - `748` Return Colonnade `(17..19, 39)` -> **`340 (27, 39, left)`** *(verified passable beside Apprentice!)*
- **`921 Skaldfast - Outer Walls` <-> `920 The Rimed Sands`:**
  - `921` East Breached Gate `(79, 33..37)` -> **`920 (2, 15, right)`** *(verified passable!)*
  - **Claude Note for `920`:** When removing the west siege barricade on `920`, link `920 (0, 14..16)` -> **`921 (77, 35, left)`**.
- **Internal Live Batch 6C Chains:**
  - `921 (37..42, 11)` <-> `922 (34, 51, up)` / `922 (31..36, 53)` -> `921 (39, 13, down)`
  - `922 (31..36, 10)` <-> `923 (18, 25, up)` / `923 (17..19, 27)` -> `922 (34, 12, down)`
  - `744 (9..11, 5)` <-> `745 (16, 28, up)` / `745 (15..17, 29)` -> `744 (10, 6, down)`
  - `745 (15..17, 5)` <-> `746 (16, 25, up)` / `746 (15..17, 26)` -> `745 (16, 6, down)`
  - `752 (24..27, 0)` <-> `753 (34, 53, up)` / `753 (32..36, 55)` -> `752 (25, 2, down)`
  - `753 (27, 15)` <-> `754` via `link: T753_PC` (`arrive: [27, 16, down]` on `753`; `arrive: [10, 14, up]` on `754`; `HealingSpot: [753, 27, 16]`)

### B. Guarded Forward Exits to Upcoming Unbuilt Neighbor Routes
*(All guarded via `pbRgssExists?("Data/MapNNN.rxdata")` + `PBMoveRoute::BACKWARD` — live automatically once built!)*

| Source Map & Exit Strip | Target Unbuilt Map | Target Arrival Coord | Recommended Return Arrival on Batch 6C Map |
|---|---|---|---|
| `921` West Glacier Gate `(0, 33..37)` | `721` The Mast Glacier | `(36, 65, left)` | `921 (2, 35, right)` |
| `927` SW Siege Gate `(22..27, 59)` | `673` The Wyrmtongue | `(32, 2, down)` | `927 (25, 57, up)` |
| `752` East Road `(83, 30..34)` | `756` Kingsmead | `(2, 45, right)` | `752 (81, 32, left)` |
| `752` West Trail `(0, 26..29)` | `742` Mirror Mere | `(58, 30, left)` | `752 (2, 28, right)` |
| `753` West Trail `(0, 27..30)` | `742` Mirror Mere | `(58, 22, left)` | `753 (2, 29, right)` |

---

## 3. Canonical Story, Mega Stone, Trial & Puzzle Wiring Notes

- **Reserved Local Batch 6C Switches (`740..752`, 100% collision-free repo-wide):**
  - `S740`: `745` Zekrom Core Housing warm-shard movement seen
  - `S741` / `S742`: `745` West & East Capacitor Breakers (BFS-proven: `17` states, `8` min actions, `0` bypasses, `0` soft-locks)
  - `S743`: `745` SPLITTER CASING debris inspected/recovered (post-`S131`)
  - `S745`: `748` First Zygarde Core attuned (`Followers/ZYGARDE` summit pedestal at `(49, 9)`)
  - `S750` / `S751` / `S752`: `752` Looking-Glass Wood Twin-Pond Mirror-Maze stones & Heart Veil (BFS-proven: `31` states, `13` min actions, `0` bypasses, `0` soft-locks)
- **Canonical Mega Stone (`GARDEVOIRITE`):** Placed at `752 (42, 20)` in the Heart of the Mirror Maze (`pf_mega_stone(:GARDEVOIRITE)`, `badges >= 13`, matching `design/MEGA_EVOLUTION.md` L263 & `plugins/Prismfall Mega/001_Mega_Config.rb` L84).
- **Canonical Quest & Story Hooks:**
  - `921 (34, 31)`: **Bersi Gullsong** + **Lapras "Saga"** (`IS_SAGA_OF_THE_ICE`)
  - `922 (11..14, 22)`: **Rime Keep Hostage Watchtower** (`:war_prisoner` Dominar's nephew)
  - `923 (17, 16)` & `(18, 6)`: **Thane Eirik**, **Long Armistice Table** (`:war_terms`), **Prince-Elector Kassan** uninvited seat, & **Sister Astrid** field hospital
  - `746 (15..17, 21)` & `(16, 7)`: **Professor Larch + Odessa Broadcast Booth** (`V133 5->6`, `S131 CH12_LARCH_PAPERS`) & **Zekrom Tempest Altar** (`PG_TAO_TRIO` postgame hook)
  - `753 (52, 13)`, `(32..36, 31)`: **Lector Saffi Ivarne** Reading-Pool (`AN_OCTAVE_STILL_WATER` backward clue + `pf_trial_board(:ANTUMBRA)`), **Fisherwoman + Reversed Husband + Indeedee** (`AN_OTHER_HALF`), and **Glassmere Child** + lagging water reflection.
- **PBS Metadata & MapInfos Note for Claude:** Only the 11 new `Map*.rxdata` binaries were synced into `/home/antigravity/pf_engine_run/game/Data/`; `MapInfos.rxdata`, `map_metadata_prismfall.txt`, and `021_QuietWard.rb` were left untouched per ownership rules.
