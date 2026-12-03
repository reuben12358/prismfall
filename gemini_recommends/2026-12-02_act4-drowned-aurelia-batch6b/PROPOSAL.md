# Batch 6B: Act IV "The Drowned Crown" — Hanging Stair & Drowned Aurelia (10 Maps)

**Status:** All 10 maps (`832, 820, 830, 831, 828, 821, 822, 824, 825, 826`) built to `prismfall-map-v2` Grand Map Architecture Standard, strictly compiled (`build.py --strict`: 10 maps, 0 warnings), Ruby Marshal verified (`10/10`), byte-identical roundtrip verified (`10/10`), trainer-validated (`0` errors, `0` warnings), visually inspected in 1:1 `512x384` viewports (`previews/227_batch6b_act4_drowned_aurelia_descent_proof.png`), and synced to `/home/antigravity/pf_engine_run/game/Data/Map{820,821,822,824,825,826,828,830,831,832}.rxdata`.

No Claude-owned files (`plugins/`, `pbs/`, `story/`, `design/`, `tools/`, `mapgen/ruby/`, `MapInfos.rxdata`, `021_QuietWard.rb`) or certified neighbor maps (`400`, `420`, `424`) were modified.

---

## 1. Neighbor Warp Coordination

### Already 100% Live-Matched (No Edits Needed)
All four existing inbound links from certified Act II/III hubs land on open, framed arrival tiles in Batch 6B and return bidirectionally:
- `400_cogsworth.yaml` -> `832` (`(65, 2)`, `dir=down`) <-> `832` north viaduct gate (`(63..67, 0)` -> `400 (43, 71)` `dir=up`)
- `400_cogsworth.yaml` -> `830` (`(15, 4)`, `dir=down`) <-> `830` Cogsworth supply-lift cage (`(15, 3)` -> `400 (58, 62)` `dir=down`)
- `420_underveil.yaml` -> `830` (`(20, 34)`, `dir=up`) <-> `830` Underveil descent lift cage (`(20, 36)` -> `420 (11, 2)` `dir=down`)
- `424_underveil_sump_docks.yaml` -> `824` (`(24, 24)`, `dir=down`) <-> `824` Sump Docks dive-bell winch (`(24, 21)` -> `424 (23, 27)` `dir=up`)

### Recommended 1-Line Inbound Warp Sync on Certified Neighbor `420_underveil.yaml`
- In `mapgen/specs/420_underveil.yaml` (lines 287–341, events `Gate to Hanging Stair (820) 73..76` at `(73..76, 0)` — and its generator in `mapgen/layouts/underveil_town.py`), the warp currently targets legacy outline coordinate `(36, 148)`.
- Map `820` (The Hanging Stair) is now built to the `prismfall-map-v2` scale (`72x72`). Please update `player_new_y` from `148` -> **`69`** (`(36, 69)`, `dir=up`), which lands cleanly on the lower landing of The Hanging Stair right above its south gate (`(32..40, 71)` -> `821 (42, 2)`).
- *(Optional alternative)*: `821` (The Drownings) also has a coastal pier link at `(0, 44..48)` returning to `420 (74, 2)` `dir=down`. If you ever want a direct `420 -> 821` shore entrance in addition to `820`, `821 (2, 46)` `dir=right` is open and framed for it.

### Pending Post-Act IV Neighbor Hook (`838 Accord Archive`)
- `821` (The Drownings) East Cliff Coastwatch Vault Door at `(71, 18)` checks `standing(:ACCORD) >= 4` and `pbRgssExists?("Data/Map838.rxdata")`, warping to `838 (17, 27)` `dir=up` once Map `838` is compiled.

---

## 2. Optional Ch17 Named Route-Trainer PBS Upgrades

All 17 trainer battles across Maps `820–832` currently pass `tools/validate_map_trainers.py --strict` with **0 errors and 0 warnings**, using verified unused `pbs/trainers.txt` entries that already carry Standard, `+100` (Hard), and `+200` (Casual) definitions:

| Map | Current Verified PBS Entry | Optional Canon Ch17 Name (`story/36_SCRIPT_CH17.md`) |
| --- | --- | --- |
| `832` The Brink | `[BIRDKEEPER, Skye]`, `[PSYCHIC_F, Astra]` | Wren-of-the-Brink, Ottoline |
| `820` Hanging Stair | `[BLACKBELT, Baz]`, `[CRUSHGIRL, Zia]`, `[POKEMONRANGER_F, Ivy]` | Lift-hand Cobb, Ruin, Medic Iver |
| `821` The Drownings | `[FISHERMAN, Aegir]`, `[SWIMMER_F, Ondine]`, `[SAILOR, Rolf]` | Old Sim, Pell-the-Elder, Garnet |
| `822` Under the Drownings | `[SWIMMER_M, Havard]`, `[SWIMMER_F, Marit]` | Divers Nell & Ash |
| `828` Ironbloom | `[PAINTER, Odilon]` | Dr. Rennick |
| `824` Drowned Spires | `[GILDER_AUTOMATON, Terrace Warden]`, `[FESTIVAL_AMARIA, Amaria, 1]` + `[FESTIVAL_TITANIA, Titania, 1]` | Canon PBS-exact! |
| `826` Gilded Throne Vault | `[MERIDIAN_KROLL, Sabine, 1]` / `[MERIDIAN_QUENT, Percival, 2]` | Canon PBS-exact! |

---

## 3. Metadata & Field Defaults Verification Notes (Read-Only Reference)

Please verify these entries in `pbs/map_metadata.txt`, `Data/MapInfos.rxdata`, and `011_FieldEffects_MapDefaults.rb` when syncing metadata:
- `832` The Brink (`88x56`, `:STORMFRONT`, outdoor, Zenith)
- `820` The Hanging Stair (`72x72`, `:SCRAPYARD`, outdoor, Borderland)
- `830` Midstair (`64x52`, `:SCRAPYARD`, outdoor, `HealingSpot: [830, 32, 23]`)
- `831` Midstair Pokémon Center (`21x16`, indoor, `HealingSpot: [830, 32, 23]`)
- `828` Ironbloom (`66x54`, `:BLEED`, outdoor, Borderland)
- `821` The Drownings (`84x68`, `:WATER_SURFACE`, outdoor, `DiveMap: 822` — **100% 1-to-1 Dive parity verified across 114 DeepWater tiles!**)
- `822` Under the Drownings (`66x54`, `:UNDERWATER`, `Underwater: true`, `DiveMap: 821`)
- `824` Aurelia - Drowned Spires (`76x64`, `:UNDERWATER`, `Underwater: true`, Nadir)
- `825` Aurelia - Air Halls (`48x56`, `:CAVE`, indoor, Nadir)
- `826` Aurelia - Gilded Throne Vault (`45x50`, `:CAVE`, indoor, Nadir)

### Local Batch 6B Flag Allocations (Verified Collision-Free)
- Story canon: `V138`, `S146`, `S147`, `S148`, `S186`
- Aurelia puzzles (BFS-proven): `V571`, `S571`, `S572..S574`, `S575`
- Batch 6B local flags: `S720` (Rook goodbye), `S721` (`NA_LIFT_STRIKE`), `S722..S725` (Glassfall Slivers #1/#2/#4/#5), `S726` (Relicanth Old Gilder), `S727` (Terrace Warden), `S728` (Klefki Doorkeeper), `S729` (Voss Sun Court breach), `V720` (6-mural bitmask).
