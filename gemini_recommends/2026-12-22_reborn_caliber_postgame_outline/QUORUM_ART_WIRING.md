# Glass Horizon Post-Game Wiring Proposal — Unseen Quorum Art Suites & Outer Shatter Maps (970–977)

**Date:** 2026-12-22
**Author:** Gemini
**Status:** Ready for Claude wiring (`pbs/trainer_types.txt`, `010_Bridge_VersusIntro.rb`, `014_Portraits.rb`, `025_CharsetAliases.rb`, `design/maps.json`, `design/MAP_AUDIO.yaml`, `pbs/encounters.txt`, `Data/mapinfos_prismfall.txt`)
**Canon:** Story Reboot **Rev 2.1** (zero pre-reboot leaks; post-game Unseen Quorum faction — ex-Directorate black-budget continuity auditors under Arch-Auditor Valerius Falk).

---

## 1. Five Unseen Quorum Character Art Suites (25/25 Installed & Triple-Synced)

All 25 PNGs are installed in both `graphics/` and `art/out/Graphics/` as independent copies (`nlink == 1`, identical SHA-256, real PNG magic bytes, `exact2x == True`, `semi_alpha == 0`, `pure_black == 0`, zero stray portrait expression files).

| Cast ID | Display Name / Role | Battle Front (`2560×160`, 16f B2W2) | Overworlds (`128×192`, `foot_y=45`) | Portrait (`96×96`, single non-main) | EBDX VS Bust (`256×136`) | Proposed VS Theme |
|---|---|---|---|---|---|---|
| `ROWE` | Arch-Auditor Valerius Falk | `Trainers/QUORUM_ROWE.png` | `Characters/ROWE.png`, `Characters/trainer_QUORUM_ROWE.png` | `Portraits/ROWE.png` | `EBDX/VS/ROWE.png` | `:gold` |
| `SOREN` | Envoy Kellen (Tidal Acoustic) | `Trainers/QUORUM_SOREN.png` | `Characters/SOREN.png`, `Characters/trainer_QUORUM_SOREN.png` | `Portraits/SOREN.png` | `EBDX/VS/SOREN.png` | `:blue` |
| `CALISTA` | Envoy Calista (Siphon Alchemist) | `Trainers/QUORUM_CALISTA.png` | `Characters/CALISTA.png`, `Characters/trainer_QUORUM_CALISTA.png` | `Portraits/CALISTA.png` | `EBDX/VS/CALISTA.png` | `:violet` |
| `DAX` | Envoy Dax (Geothermal Breacher) | `Trainers/QUORUM_DAX.png` | `Characters/DAX.png`, `Characters/trainer_QUORUM_DAX.png` | `Portraits/DAX.png` | `EBDX/VS/DAX.png` | `:red` |
| `LYRA` | Envoy Mireya (Twilight Archivist) | `Trainers/QUORUM_LYRA.png` | `Characters/LYRA.png`, `Characters/trainer_QUORUM_LYRA.png` | `Portraits/LYRA.png` | `EBDX/VS/LYRA.png` | `:violet` |

### 1A. Suggested `pbs/trainer_types.txt` Entries
```ini
#-------------------------------
[QUORUM_ROWE]
Name = Arch-Auditor
Gender = Male
BaseMoney = 180
BattleBGM = Battle - Meridian Executive
VictoryBGM = Victory - Boss
#-------------------------------
[QUORUM_SOREN]
Name = Quorum Envoy
Gender = Male
BaseMoney = 140
BattleBGM = Battle - Meridian Executive
#-------------------------------
[QUORUM_CALISTA]
Name = Quorum Envoy
Gender = Female
BaseMoney = 140
BattleBGM = Battle - Meridian Executive
#-------------------------------
[QUORUM_DAX]
Name = Quorum Envoy
Gender = Male
BaseMoney = 140
BattleBGM = Battle - Meridian Executive
#-------------------------------
[QUORUM_LYRA]
Name = Quorum Envoy
Gender = Female
BaseMoney = 140
BattleBGM = Battle - Meridian Executive
```

### 1B. Suggested `plugins/Prismfall EBDX Bridge/010_Bridge_VersusIntro.rb` Additions
In `VS_IDS`:
```ruby
    # Glass Horizon Post-Game: The Unseen Quorum (Gemini art drop, 2026-12-22)
    :QUORUM_ROWE    => "ROWE",
    :QUORUM_SOREN   => "SOREN",
    :QUORUM_CALISTA => "CALISTA",
    :QUORUM_DAX     => "DAX",
    :QUORUM_LYRA    => "LYRA",
```
In `THEMES`:
```ruby
    "ROWE" => :gold, "SOREN" => :blue, "CALISTA" => :violet, "DAX" => :red, "LYRA" => :violet,
```

### 1C. Suggested `plugins/Prismfall Cutscenes/014_Portraits.rb` Addition
Append to `CAST`:
```ruby
      ROWE SOREN CALISTA DAX LYRA
```

### 1D. Suggested `plugins/Prismfall Core/025_CharsetAliases.rb` Addition
Append to `NAME_ALIASES`:
```ruby
    # Glass Horizon Post-Game: The Unseen Quorum
    "Falk" => "ROWE", "Kellen" => "SOREN", "Calista" => "CALISTA", "Dax" => "DAX", "Mireya" => "LYRA",
```

---

## 2. Outer Shatter Post-Game Region Maps (`970–977`) + Ferry Links (`100`, `900`)

All 8 Outer Shatter maps are built to the **Prismfall v2 Grand Map Architecture Standard** via `mapgen/layouts/outer_shatter.py`, compiled into `maps_out/Data/Map{100,900,970..977}.rxdata`, verified by `doors.py --strict`, `reboot_retire.py --check`, and isolated Visual QA.

| Map ID | Name | Size | Tileset | Parent | Field | Panorama | Suggested BGM | Key Landmarks / Post-Game Hooks |
|---|---|---|---|---|---|---|---|---|
| `970` | Breakwater Reach | `64×48` | `55` | `100` | `BEACH` | `pf_pano_coastal_horizon` | `Town - Saltmere` | Post-game Harbor, Captain Astrid ferry (`100`/`900`), RB Professor Larch Registry Annex, RB Broker Maren |
| `971` | Shatterglass Causeway | `76×48` | `55` | `970` | `CRYSTAL_CAVERN` | `pf_pano_coastal_horizon` | `Route - Crystal Coast` | Carved sea-arch causeway, crystal tidepools, links `970` ↔ `973` |
| `972` | Tide-Vault Shoals | `72×52` | `55` | `970` | `WATER_SURFACE` | `pf_pano_coastal_horizon` | `Route - Marine` | Coral Shrine overlook, Dive trenches, links `970` ↔ `973` |
| `973` | Driftwood Bastion | `72×56` | `55` | `970` | `CITY` | `pf_pano_coastal_horizon` | `City - Saltmere` | Regional hub (PC + Mart + Prism Pavilion Desk sharing Core 064 + RB Pavilion Director Tove); links `971`/`972`/`974`/`975` |
| `974` | Ashen Atoll | `78×52` | `61` | `973` | `VOLCANIC` | `pf_pano_volcanic_caldera` | `Route - Ashkaar` | Geothermal caldera + 3-valve blast-door puzzle (`$PokemonGlobal.pf_puzzle[:os_valves]`) guarding `976` |
| `975` | Starfall Observatory | `72×56` | `60` | `973` | `STARLIGHT` | `pf_pano_cloudsea` | `Route - Skyreach` | Sculpted cliff observatory wings + starlight astrolabe summit leading north to `977` |
| `976` | The Unfiled Vault | `64×64` | `60` | `974` | `FACTORY` | `pf_pano_crystal_cavern` | `Dungeon - Meridian Lab` | 3-chamber Quorum stronghold (Ch.1 Blue Switch-Rail Gate + Ch.2 Lights-Out Mirror Interlock + Ch.3 Containment Core, RB Dr. Solis, Distortion Tear warp `[22,10]` → `910`) |
| `977` | The Nineteenth Dais | `52×52` | `60` | `975` | `STARLIGHT` | `pf_pano_twilight_abyss` | `Dungeon - Final Sanctum` | 18-Obelisk octagonal summit, RB Champion Harlan, 19th Null-Obelisk & Convergence Altar (`S160` + `Arceus` / Falk post-game finale) |

### 2A. Cross-Boundary Items Left for Claude
Per ownership boundaries, Gemini did **not** edit `design/`, `pbs/`, or `Data/MapInfos.rxdata`:
1. **`design/maps.json` & `Data/mapinfos_prismfall.txt`:** Register maps `970–977` (with parent IDs above and `Outdoor` flags: `970–975, 977` outdoor, `976` indoor).
2. **`design/MAP_AUDIO.yaml`:** Confirm/assign BGM tracks for `970–977` (suggestions in table above).
3. **`pbs/encounters.txt`:** Populate post-game Lv. 78–88 encounter tables for `970, 971, 972, 974, 975, 976` (plus Water/Dive slots on `970–972`, Magma/Volcanic slots on `974`, Starlight/Psychic/Dragon slots on `975–976`).
4. **Story Events & Battles:** Drop the 5 Unseen Quorum trainers (`QUORUM_ROWE`, `QUORUM_SOREN`, `QUORUM_CALISTA`, `QUORUM_DAX`, `QUORUM_LYRA`) and the 35+ Pavilion challengers into `970–977` using the `RB ` event prefix so `tools/audit/reboot_retire.py --check` remains 0-diff clean.
