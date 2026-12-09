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
- **Map Trainers & Events:** `tools/validate_map_trainers.py --base-pbs`: **`623` battle refs across `495` maps — `0` errors, `0` warnings**. `tools/check_map_events.py --base`: **`0`** errors, **`0`** warnings across `11,728` events and `9,898` script blocks.
- **Assets & Audio:** **`0`** missing tilesets, **`0`** missing event character graphics, **`0`** missing panoramas (`17/17` Regional Parallax Panoramas across `66` outdoor maps verified), **`0`** missing Dynamic Title Screens (`7/7` verified), **`0`** missing Story CGs (`153` PNGs under `Graphics/Pictures`), **`0`** missing resolved BGM/BGS tracks across all `495` maps (`013_MapAudio.rb` + `136/136` audio tracks installed).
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
8. **Nano Banana 3 Wave 1 Prestige Art Upgrade Pass (`ea9a4179`):**
   - **10 Regional Parallax Panoramas (`512×384 exact2x`, 8 new + 2 upgraded):** Added `pano_ferrow_coast`, `pano_briarwick_canopy`, `pano_duneholt_dunes`, `pano_cindervault_caldera`, `pano_verdance_canopy`, `pano_rimeholt_fjord`, `pano_wyrmrest_crater`, `pano_ruin_eclipse`, upgraded `pano_lumen_harbor_night` & `pano_lucent_spires`, and wired all 13 regional panoramas across 55 iconic outdoor maps in `037_ParallaxPanoramas.rb`.
   - **7 Climax Story CG Pairs (`13` pixel-locked `_a → _b` frames):** Upgraded `ch05_valen_glove_off`, `ch13_five_year_old_self`, `ch15_morwen_nursery_echo`, added missing `ch16_wenlow_doorway_b`, replaced duplicate `ch20_valen_audience` with clean-shaven balcony audience, and elevated `ch21_arceus_eighteen_plates` & `ruin_gilded_king_throne`.
   - **5 Upgraded Field Battlebacks (`SD + HD`):** Padless `field_bleed` & `field_wasteland`, platform-locked cathedral `field_prism_arena`, and dramatic dormant-marble/obsidian vs. awakened-flame/lightning `field_dragons_den` ↔ `field_dragons_den_wyrmfire`.
   - **5 Upgraded Unlocked Trainer 16f B2W2 Strips:** Brand-new distinct `RIVAL_KESTREL_YOUNG` (for K5 Dual-Timeline) plus upgraded `LEADER_ROOK`, `LEADER_CORVIN`, `LEADER_TAMSIN`, and `PARTNER_OGRE` (strictly preserving all 49 locked/approved sprites untouched). All affected Permanent Studios (Channels 1, 3, 4) Playwright-verified & republished live to `gh-pages`.
9. **Reborn (E19) & Rejuvenation (V13.5) Difficulty Parity & Post-Reboot Bug-Fix Pass:**
   - **4 Critical Post-Reboot Sync Bugs Fixed:** Bumped Hard Ruin Wardens `v101` (`Magnus 85–87`, `Nyx 87–89`, `Celestine 90–92`, `Sigrun 93–95`); rebuilt Hard Gym 2 Dorian `v100` for Cap 30 & softened Standard Chatot (`Hyper Voice → Round`); eliminated all 45+ Hard opponent EV underflows & Hard Kaito ace Sawk `EV=None`; fixed Casual Kaito `v200` (4 mons, IV 4, EV 0), bumped `FESTIVAL_SHELLY v01` to Cap 35, and replaced Valen/Aurelius blind `126,128` EVs with bespoke role-specific `508` EVs (`0` Spe IV Bronzong/Aegislash).
   - **Reborn/Rejuv Standard & Hard Escalation:** Ramped Standard IVs (`G1–3 16–20 → G4–5 24–28 → G6–18 31` + `0` Spe TR IVs on Ilsa/Ferrothorn), competitive `252/252/4` EVs (`G6–8` aces → `G9–18` all 6 mons), and Over-Cap Gym Aces (`+1` G6–8, `+2` G9–13, `+3` G14–17, `+4` G18 Sigrun Standard; `+2..+5` Hard), upgraded Bastian w/ Storm Drain Cradily, gave Kaito anti-Flying/Fairy coverage, and fully evolved Kestrel `K2`/`K3`.
   - **Player Gating, Fairness & Competitive QoL:** Sealed Badge-0/1/2 `OldRod` Magikarp & `m521` Munchlax leaks, pushed Badge-8 wild pseudos (`Dratini`, `Jangmo-o`, `Pupitar`) to Badges 12–13, shifted post-Dorian Fighting EventMons (`EL_TIMBURR`, `EL_TIDE_CRABRAWLER/CLOBBOPUS`) to `badges >= 2`, tuned Dorian Matinee (`×0.92`) & Ch11 Standard Kyogre Bar-1 (`Ancient Power`), added all **6 Power EV Items** to Lumen Arcade 2F (`Map 184`) and **Ability Capsule + 8 Competitive Mints** to Rimeholt Mart (`Map 302`), added `noitems` & `setmode` new-game passwords, and enforced **Standard Matched Bag Cap** on major battles.
10. **Nano Banana 3 Wave 2 (`e9d320f2`) & Wave 3A Prestige Art Passes:**
    - **17 / 17 Regional Parallax Panoramas (`66` outdoor maps):** Added final 4 regional skies (`pano_saltmere_cliffs`, `pano_gravenmoor_twilight`, `pano_gloaming_canopy`, `pano_shardfall_isles`) in `037_ParallaxPanoramas.rb`.
    - **25 / 25 Story CG Scenes (`50/50` pixel-locked `_a → _b` frames):** Upgraded all 17 remaining Act I–VI Story CG pairs (`ch01–04`, `ch06–12`, `ch14`, `ch17–20`, `pg_zygarde`) with zero background drift (`exact2x` `512×384`).
    - **18 / 18 Gym Leaders & 100% Named Story/Meridian Cast Complete (`17` Wave 3A 16f B2W2 strips):** Upgraded all 6 remaining unlocked Gym Leaders (`SAHAR`, `ANJA`, `ILSA`, `MAGNUS`, `NYX`, `SIGRUN`), Main Rival (`RIVAL_KESTREL`), Final Boss & Meridian Executives (`VOSS`, `ASHE`, `QUENT`, `MARCHETTI`, `KROLL`), and major story cast (`ARCHSEER_DASK`, `LARCH`, `WENLOW`, `OCTAVE_VESPER`, `HROTHGAR`) using head-boosted `FASTOCTREE` outline-preserving extraction (`foot=0px`, `chop 0.16–1.13`, `<= 16–20` colors, strictly `0` touches to all 49 🔒 locked sprites). All studios (Channels 1, 3, 4a/b/c) Playwright-verified (`0` errors) and live on `gh-pages`.
11. **Double-Blind Gen-5 B2W2 Trainer Audit & Surgical Pixel-Art Polish Pass:**
    - **Independent Blind A/B Critique (`OLD` vs. `NEW`, 22 Wave 1 + Wave 3A trainers vs. official B2W2 references):** Proved crisp `1px`-outline tall B2W2 sprites beat downscaled NB3 illustrations **`15–6` (1 tie)** on `80×80` DS sprites (while NB3 won cleanly on `PARTNER_OGRE` and on faces/poses where older sprites had pale faces or stiff postures).
    - **Unified Flagship B2W2 Roster (`22/22`):** Reverted all **11** crisp `1px`-outline OLD winners (`LARCH`, `RIVAL_KESTREL`, `MERIDIAN_ASHE/QUENT/MARCHETTI/KROLL`, `LEADER_ANJA/NYX/ROOK/CORVIN`, `RIVAL_KESTREL_YOUNG`), kept **`PARTNER_OGRE`** NB3 (`16c`), and executed surgical native `80×80` pixel fixes across all **10** remaining sprites (`ARCHSEER_DASK`, `LEADER_ILSA`, `LEADER_TAMSIN`, `LEADER_SAHAR`, `MERIDIAN_VOSS`, `WENLOW` — warm living skin, aligned forward-left anime eyes, glowing cyan crystal; `LEADER_SIGRUN`, `OCTAVE_VESPER`, `HROTHGAR`, `LEADER_MAGNUS` — crisp `1px` dark B2W2 outer ink, smooth trouser cel ramp, strict `<= 16` colors, `foot_drift=0px`, `semi=0`; proofs `321a`/`321b`).
    - **NB3 Scope Refined (Law 27):** Protected all `27` already-crisp `EBDX/VS/*.png` busts and `18` faction strips from soft NB3 downscales; reserved upcoming NB3 quota strictly for high-resolution illustrated layers (**Wave 4:** 48 Field Battlebacks + **Wave 5:** 26 full-bleed Epilogue/Montage/Throne Eye plates, preserving 5 alpha-cutout Game Over VFX overlay frames).

---

## 4. Human RC Playtest Checklist (Windows `Game.exe` & Linux `mkxp-z`)

Because automated runs validate stability, data integrity, and battle mechanics but cannot judge human game-feel, verify these during your hands-on RC playthrough:

- [ ] **Windows `Game.exe` / Linux `./play_linux.sh` Click-and-Play Smoke:** Unzip `dist/Pokemon_Prismfall_RC1_Standalone.zip`, double-click `Game.exe` (Windows) or run `./play_linux.sh` (Linux), confirm `Title - Prismfall.ogg` + Dynamic Title Screen + `PLAYER_A–F` selection (especially `PLAYER_B` v13 ponytail & running animation).
- [ ] **Prologue → Act I Feel (Ch0–Ch5):** Ferry intro pacing, Customs Hall NULL scan (verify clean dialogue), Kaito Gym 1 Veteran-Swap & Sturdy Sawk pacing, Dorian Gym 2 `Meloetta` difficulty feel, Lumen City Shatter climax pacing.
- [ ] **Mid-Game & Puzzle Feel (Ch6–Ch17):** Check encounter rates, Gym 5–16 puzzle readability & reset clarity, Mega Ring unlock (Ch14 Cragholm), and Parallax Panoramas in Skyreach/Lucent/Underveil/Lumen/Crownhaven.
- [ ] **Endgame & Secret Routes (Ch18–Ch21 + Post-Game + Ruin):** Festival of Champions `Cap 95` vs `Lv 100` Grand Final tension, Kestrel `K5` Dual-Timeline Gauntlet (`LIFEORB` / `END_GOLDEN_DAWN`), 18-Plate Arceus finale, Sovereign's Registry post-game loop, and Ruin Route hostile atmosphere & Aurelius finale.
- [ ] **Audio Mix & Personal Picks:** Confirm BGM/BGS/SE volume balance on real speakers/headphones and lock any custom OST swaps from Channel 5 Audio Studio.
