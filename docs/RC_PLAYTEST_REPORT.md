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

## 3. Fixes Applied During RC Playtest & Walkthrough Refresh

1. **Scrubbed final 19 player-visible `[TODO]` NPC dialogue tags** (`8c256efa`) across 11 built maps (`101`, `108`, `146`, `147`, `161`, `164`, `280`, `281`, `285`–`287`, `295`) and updated `README.md`.
2. **Sanitized last 2 legacy Earth-weapon prose strings** (`plugins/Prismfall Core/033_Finale.rb` `:NYX_KNIVES` montage fallback line and `design/Z_MOVES.md` Fairium Z description) for 100% Pokémon-native consistency.
3. **Refreshed `design/WALKTHROUGH.md` end-to-end (`5,442` lines)** from live built maps, PBS trainers, encounters, Trials quests, Post-Game, Kestrel `K5`, and Ruin Route (`tools/walkthrough/verify.py`: `0` errors).

---

## 4. Non-Blocking Balance / Polish Items Noted for Optional Follow-Up

During the walkthrough + playtest audit, these non-crashing design-vs-data discrepancies were logged (none block playtesting or crash the game):

1. **Pre-reboot levels on some non-Warden PBS/Boss entries:** All 18 Gym Wardens, Valen/Voss (`Lv 96–100`), Kestrel `K1`, and Ruin Gauntlets match the Story Reboot curve, while some mid-game Rival/Admin teams (`RIVAL_KESTREL` v20–70, `RIVAL_JUNO` v20, `MERIDIAN_MARCHETTI`, `MERIDIAN_KROLL`), multi-bar Boss plugins (`101`, `102`, `106`–`110`, `112`), Festival bracket opponents (`Lv 86–95`), and Post-Game 18-Warden Rematches (`Lv 92–95` vs `story/41_SCRIPT_POSTGAME.md`'s `Lv 100` description) still hold pre-reboot levels.
2. **Minor doc drift in two older source docs:** `story/20_SCRIPT_CH0-2.md` refers to Accord Proving Ring as `Map 112` (actual compiled map is `Map 111`), and `story/12_RUIN_ROUTE.md` summarizes Seeds 1/4/5 loosely compared to live `012_Narrative_Data.rb` (`design/WALKTHROUGH.md` documents the exact live behavior).
3. **Raw fallback `bgm:` on 18 map specs:** Maps `240/243–249`, `363`, `408`, and `920/924–926/928–931` are cleanly overridden at runtime by `013_MapAudio.rb` (`0` silence in-game), though their underlying spec headers still name stock placeholder tracks (`Lava Town`, `Cave - Deep`, `Silph Co`, `Route 9`).

---

## 5. Human RC Playtest Checklist (Windows `Game.exe` & Linux `mkxp-z`)

Because automated runs validate stability, data integrity, and battle mechanics but cannot judge human game-feel, verify these during your hands-on RC playthrough:

- [ ] **Windows `Game.exe` Fresh Install Smoke:** Apply `dist/Prismfall_DevKit.zip` over Essentials v21.1 + EBDX Renovation, boot cleanly, confirm `Title - Prismfall.ogg` + Dynamic Title Screen + `PLAYER_A–F` selection (especially `PLAYER_B` v13 ponytail & running animation).
- [ ] **Prologue → Act I Feel (Ch0–Ch5):** Ferry intro pacing, Customs Hall NULL scan (verify clean dialogue), Kaito Gym 1 Veteran-Swap & Sturdy Sawk pacing, Dorian Gym 2 `Meloetta` difficulty feel, Lumen City Shatter climax pacing.
- [ ] **Mid-Game & Puzzle Feel (Ch6–Ch17):** Check encounter rates, Gym 5–16 puzzle readability & reset clarity, Mega Ring unlock (Ch14 Cragholm), and Parallax Panoramas in Skyreach/Lucent/Underveil/Lumen/Crownhaven.
- [ ] **Endgame & Secret Routes (Ch18–Ch21 + Post-Game + Ruin):** Festival of Champions `Cap 95` vs `Lv 100` Grand Final tension, Kestrel `K5` Dual-Timeline Gauntlet (`LIFEORB` / `END_GOLDEN_DAWN`), 18-Plate Arceus finale, Sovereign's Registry post-game loop, and Ruin Route hostile atmosphere & Aurelius finale.
- [ ] **Audio Mix & Personal Picks:** Confirm BGM/BGS/SE volume balance on real speakers/headphones and lock any custom OST swaps from Channel 5 Audio Studio.
