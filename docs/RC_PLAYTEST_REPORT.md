# Pokémon Prismfall — Release Candidate Playtest & Verification Report (2026-12-08)

> **Build Verified:** `main` (`8c256efa` + Task 2 full `design/WALKTHROUGH.md` refresh + `033_Finale.rb` / `design/Z_MOVES.md` legacy wording scrub)
> **Engine:** Pokémon Essentials v21.1 + Elite Battle: DX (v1.4.7.1) + Generation 9 Pack (v3.2.5) + all 18 Prismfall Plugins (`mkxp-z` Linux x86_64)

---

## 1. Automated Headless Ruby Harness Suite (`12 / 12` Suites PASS, `0` Errors)

All 12 test suites executed against the real Essentials v21.1 engine + compiled `Prismfall_DevKit` PBS + all 17 runtime Prismfall plugins:

| Suite | Scope | Result |
| :--- | :--- | :--- |
| `tools/harness/run_kestrel_k5.rb` | `225/225` plugin Ruby `ISeq`, reboot Gym 1–18 caps (`20..90 → 95 → 100`), `LIFEORB` exclusivity, Kestrel `K5` Dual-Timeline Gauntlet, `END_GOLDEN_DAWN`, Dynamic Titles, Panoramas | **PASS (`27/27`, `0` errors)** |
| `tools/harness/run_ruin_route.rb` | 8 silent Ruin Seeds, two-tier Ledger unlock (`S194` → `S193`), all 7 Ruin Gauntlets (`24` trainer specs), Inverse/Double Alliance battles, 2× hostile Accord economy, 3 Black-Market Fences, 6 Ruin Contracts, Shadow Reflection superboss, 4 Ruin cutscenes, Hard Mode 18/18 6-mon Wardens | **PASS (`100%`, `0` errors)** |
| `tools/harness/run_trials.rb` | All Trials quests, EventMons, chase/gift/boss/gauntlet mechanics, badge-tier encounter swaps, Z-Power AI/rules, Eevee Octave 9-bout gauntlet, early/late side content, save round-trip | **PASS (`263/263`, `0` errors)** |
| `tools/harness/run_story_hooks.rb` | Ch15–21 Interludes, timed prompts & `GO_OVERTIME`, `pf_echo_follow`, Grounds Ladder, Ch21 Finale montage/lamps/kneels, story battle field hooks, Sovereign's Registry tiers & boss cards | **PASS (`0` failed)** |
| `tools/harness/run_finale_bosses.rb` | Ch21 multi-bar Finale & Restraint trial bosses (Casual/Standard/Hard bars, `:INVERSE` Origin Forme, break arming & restraint win condition) | **PASS (`98/98`, `0` errors)** |
| `tools/harness/run_mega.rb` | Mega Evolution Ring, Mega Stones, Z-Move/Mega trainer speech rules, Brazier Writ truth/lie outcomes | **PASS (`79/79`, `0` errors)** |
| `tools/harness/run_trainers.rb` | Full trainer roster simulation across early/mid/late trainers, Rivals (`K2`–`K7`), and Wardens | **PASS (`0` errors)** |
| `tools/harness/run_glass_dunes.rb` | Ch19 Glass Dunes field transitions (`:DESERT` ↔ `:WATER_SURFACE` ↔ `:SUPERBLOOM` ↔ `:GLASS_DUNES` ↔ `:BLEED`), Primal Kyogre & Reshiram war battles | **PASS (`14/14` scenarios, `0` failed)** |
| `tools/harness/run_war_legends.rb` | Ch19 War Legends boss AI & multi-stage field transitions (Standard & Hard) | **PASS (`0` errors)** |
| `tools/harness/run_weather_cells.rb` | Weather cell field transitions (`:CRYSTAL_CAVERN` → `:CAVE`, `:FACTORY`) | **PASS (`10/10` G13, `10/10` G15)** |
| `tools/harness/run_all.rb` | Master field effects, probes, and regression checks across all 30+ fields | **PASS (`0` errors)** |
| `tools/harness/mainquest/selftest.rb` | `242` main-quest objectives, `221` `FLAGS.md` step values, UI text width bounds | **PASS (`2,548/2,548`, `0` failed)** |

---

## 2. Real Live `mkxp-z` Engine Playtest Sweep (`495 / 495` Maps, Live EBDX Battles, Save/Load)

Executed in real `mkxp-z` (`ALSOFT_DRIVERS=null ./mkxp-z.x86_64 debug`) under Xvfb with compiled `Data/PluginScripts.rxdata` and compiled EBDX cache:

- **Maps & Instantiation:** All **`495 / 495`** built maps instantiated cleanly via real `$map_factory.getMapNoAdd(id)` (`12,009` events, `0` crashes, `0` `[TODO]` / `FIXME` / `TBD` strings across all `495` compiled `.rxdata` files).
- **Transfers & Connections:** All **`2,540 / 2,540`** direct transfer commands target existing built maps, land strictly in-bounds, and land on passable tiles (`0` wall-trap landing tiles, `0` unguarded blocking events); all `32` `map_connections_prismfall.txt` links valid.
- **Map Trainers & Events:** `tools/validate_map_trainers.py --base-pbs`: **`622` battle refs across `495` maps — `0` errors, `0` warnings**. `tools/check_map_events.py --base`: **`0`** flag, graphic, item, move, registry, script, species, trainer, or transfer errors; **`0` warnings**.
- **Assets & Audio:** **`0`** missing tilesets, **`0`** missing event character graphics, **`0`** missing panoramas (`5/5` Parallax Panoramas verified), **`0`** missing Dynamic Title Screens (`7/7` verified), **`0`** missing Story CGs (`153` PNGs under `Graphics/Pictures`), **`0`** missing resolved BGM/BGS tracks across all `495` maps (`013_MapAudio.rb` + `136/136` audio tracks installed).
- **Live Systems:** **`156 / 156`** Trials quests hand-crafted (`0` stubs), **`137 / 137`** EventMons valid in live `GameData`, **`25 / 25`** Ledger Game Overs registered, all **`19`** level-cap tiers (`0..18` badges: `20 → 30 → 35 → 40 → 44 → 48 → 52 → 56 → 60 → 64 → 68 → 72 → 76 → 80 → 83 → 86 → 88 → 90 → 95`) verified live.
- **Live Overworld Warps & 1-Turn EBDX Battles:** Verified live warps (`109` Ferry, `108` scrubbed Customs Hall, `111` Gym 1 Accord Proving Ring, `320` Skyreach + Panorama, `480` Crownhaven + Panorama, `963` Ruin Crown) and full 1-turn live EBDX battles with VS cut-ins, animated sprites, and fields:
  - Gym 1 **Kaito** (`Cap 20`, `:COLOSSEUM`) — PASS (`24` frames)
  - Gym 2 **Dorian** (`Cap 30`, `:GRAND_STAGE`) — PASS (`24` frames)
  - Festival Grand Final **Valen** (`Lv 100`, `:COLOSSEUM`) — PASS (`24` frames)
  - Ruin Hijack **Gilded King Aurelius** (`:GILDED_AURELIUS`, Inverse) — PASS (`24` frames)
- **Live Save:** `Game.save` executed cleanly (`ok = true`).

---

## 3. Fixes & Final Implementation Applied During RC Pass

1. **Scrubbed final 19 player-visible `[TODO]` NPC dialogue tags** (`8c256efa`) across 11 built maps (`101`, `108`, `146`, `147`, `161`, `164`, `280`, `281`, `285`–`287`, `295`) and updated `README.md`.
2. **Sanitized last 2 legacy Earth-weapon prose strings** (`plugins/Prismfall Core/033_Finale.rb` `:NYX_KNIVES` montage fallback line and `design/Z_MOVES.md` Fairium Z description) for 100% Pokémon-native consistency.
3. **100% Story-Reboot Level Alignment Across Every Remaining Story Boss, Rival, Admin, Festival Round & Post-Game Warden:**
   - **Multi-Bar Legendary Boss Plugins (`9` files):** Scaled `Loyal Three` (`48–50 → 60–62`), `Kyogre` (`55 → 66`, `GO_WEATHER` `80 → 92`), `Groudon` (`66 → 78`), `Giratina` (`70/72 → 82`), `Zekrom` (`72 → 85`), `Pecharunt` (`77 → 90`), `Reshiram Wyrmrest` (`84 → 92`), and `Glass Dunes War Legends` (`85 → 92`) to match Act III–V Reboot chapter caps (`+2` past-cap climax rule).
   - **Rivals, Admins, Festival & Post-Game Wardens (`231` trainer blocks / `1,166` Pokémon in `pbs/trainers.txt`):** Scaled `RIVAL_JUNO` (`J1 23–25`, `J2 49–51`, Festival `J4 92–96`), `RIVAL_KESTREL` (`K2 35–37`, `K3 46–48`, `K4 56–57`, `K5 67–69`, `K6 77–79`, `K7 87–89`, Festival `K8/K9 94–98`), Hollow/Meridian Admins (`Thistle`, `Quent`, `Sable`, `Mourner`, `Marchetti`, `Kroll`), Festival Wardens (`93–98`), and all **18 Post-Game Warden Rematches (`v98` / Juno `v60`: `92–95 → 97–100`)** — verified `0` legality errors in `validate_trainers.py`.
4. **Cleaned all 18 raw map fallback `bgm:` specs/layouts** (`240/243–249`, `363`, `408`, `920/924–926/928–931`) to reference real installed BGM tracks (`0` missing raw or runtime BGMs across all `495` maps).
5. **Synced minor doc references** (`story/20_SCRIPT_CH0-2.md` Map `111`, `story/12_RUIN_ROUTE.md` Seeds `1/4/5`, `story/41_SCRIPT_POSTGAME.md` Nova Ruin note, `design/MEGA_EVOLUTION.md` Corvin Audinite note, plain-English `:BLEED` summary in `design/WALKTHROUGH.md`) and rebuilt `design/WALKTHROUGH.md` (`0` errors).
6. **Added Click-and-Play Standalone Release Bundler (`tools/build_standalone.sh`):** Builds a pre-compiled Windows (`Game.exe`) + Linux (`mkxp-z.x86_64`) standalone zip (`dist/Pokemon_Prismfall_RC1_Standalone.zip`) with pre-installed `Tilesets.rxdata`/`MapInfos.rxdata`/`System.rxdata`, pre-compiled `Data/*.dat`, `Data/PluginScripts.rxdata` (`17` clean plugins), `7` `Data/*.ebdx` caches, `136/136` audio tracks, `495` Prismfall maps (`566` total), and strictly `0` dev/test plugins.
7. **Reborn/Rejuvenation Balance & Early-Rival Overhaul:**
   - **18-Gym TM Power Curve:** Rebalanced all early/mid Gym TMs (`G1 TM08 Bulk Up`, `G2 TM10 Work Up`, `G3 TM101 Struggle Bug`, `G4 TM03 Water Pulse`, `G5 TM57 Charge Beam`, `G6 TM83 Bulldoze`, `G7 TM06 Toxic`, `G8 TM61 Will-O-Wisp`, `G9 TM19 Giga Drain`, `G10 TM72 Avalanche`, `G11–18 Roost / Psychic / Stealth Rock / Shadow Ball / Flash Cannon / Dark Pulse / Dazzling Gleam / Dragon Pulse`) and relocated displaced strong TMs (`Brick Break`, `Facade`, `U-turn`, `Volt Switch`, `Poison Jab`, `Flamethrower`, `Energy Ball`, `Ice Beam`) to Acts III–V (Ironreach Pit, Miasma Caverns B1F, Trial Hall Ranks 3–5, Crownhaven Market).
   - **Kestrel `K1` (Novae-1 Style Lv 20 6v6):** Upgraded `[RIVAL_KESTREL, Kestrel, 10–12]` (plus Hard/Casual) from Lv 4–5 to a full **6-Pokémon Level 18–20** early skill check (`Corvisquire`, `Mightyena`, `Sandile`, `Honedge`, `Kirlia`, Stage-1 Counter-Starter Lv 20) with explicit Lv 20 warning & free training deferral in `Map 100`.
   - **Juno (`J0` Lv 5 Ace — No Starter):** Removed starter-picking from Juno across `Map 103` (`101_ferrows_landing_interiors.yaml`), `001_Config.rb`, `validate_trainers.py`, and every Juno roster in `pbs/trainers.txt`; added friendly Lv 5 1v1 **`J0`** vs. Juno's own **Bounsweet (`"Sweetpea"`)** right inside Larch's Sanctuary (+ Larch's 10 Poké Balls gift so players deferring K1 can build a full team of six immediately).
   - **Gyms 3–6 Evolved & Scaled Rosters:** Upgraded `Tamsin` (Cap 35), `Marisol` (Cap 40), `Rook` (Cap 44), and `Sahar` (Cap 48) to full 6-mon evolved Reboot teams with proper items & legal moves (`0` errors in `validate_trainers.py`).

---

## 4. Human RC Playtest Checklist (Windows `Game.exe` & Linux `mkxp-z`)

Because automated runs validate stability, data integrity, and battle mechanics but cannot judge human game-feel, verify these during your hands-on RC playthrough:

- [ ] **Windows `Game.exe` / Linux `./play_linux.sh` Click-and-Play Smoke:** Unzip `dist/Pokemon_Prismfall_RC1_Standalone.zip`, double-click `Game.exe` (Windows) or run `./play_linux.sh` (Linux), confirm `Title - Prismfall.ogg` + Dynamic Title Screen + `PLAYER_A–F` selection (especially `PLAYER_B` v13 ponytail & running animation).
- [ ] **Prologue → Act I Feel (Ch0–Ch5):** Ferry intro pacing, Customs Hall NULL scan (verify clean dialogue), Kaito Gym 1 Veteran-Swap & Sturdy Sawk pacing, Dorian Gym 2 `Meloetta` difficulty feel, Lumen City Shatter climax pacing.
- [ ] **Mid-Game & Puzzle Feel (Ch6–Ch17):** Check encounter rates, Gym 5–16 puzzle readability & reset clarity, Mega Ring unlock (Ch14 Cragholm), and Parallax Panoramas in Skyreach/Lucent/Underveil/Lumen/Crownhaven.
- [ ] **Endgame & Secret Routes (Ch18–Ch21 + Post-Game + Ruin):** Festival of Champions `Cap 95` vs `Lv 100` Grand Final tension, Kestrel `K5` Dual-Timeline Gauntlet (`LIFEORB` / `END_GOLDEN_DAWN`), 18-Plate Arceus finale, Sovereign's Registry post-game loop, and Ruin Route hostile atmosphere & Aurelius finale.
- [ ] **Audio Mix & Personal Picks:** Confirm BGM/BGS/SE volume balance on real speakers/headphones and lock any custom OST swaps from Channel 5 Audio Studio.
