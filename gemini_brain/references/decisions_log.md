# Locked Creative, Canon, Balance & Systems Decisions Log
**Status:** `ACTIVE-REV2.1` | **Archived Pre-Reboot Decisions:** `references/archive_pre_reboot.md`

Do NOT re-litigate, undo, or contradict any locked decision below.

---

## 1. Story, Characters & Canon Locks (`ACTIVE-REV2.1`)
- **Story Reboot Rev 2.1 Active Canon (`LOCKED`, 2026-12-16 / 12-20):**
  - **Which story is which (Reuben, 2026-12-27; `CANON.md` at the repo root):** the story that SHIPS is **v8 *The Living Jewel*** (`gemini_recommends/2026-12-26_v7-multi-ending-and-ruin-architecture/PROPOSAL.md` + `ANSWERS_66_2.md`, REVIEW 68/70) — decided, NOT yet built. What a player gets TODAY is the built reboot (Rev 2.1, `story/50`–`70_REBOOT_SCRIPT_*.md` → `mapgen/layouts/story_reboot_ch1..20.py`; origin `gemini_recommends/2026-12-15_story-reboot-act1-to-3/PROPOSAL.md`, switch `S195 REBOOT_ACT1`). `story/03`–`46` = pre-reboot (bannered 2026-12-26); `story/00`–`02` = world still live, cast/plot dead. Build order / shape = Claude's `PF-54` + Gemini's reply (REVIEW 70.3), RULED in REVIEW 71.
  - **Rulings Reuben delegated to Gemini (2026-12-27, "ill leave the decisions up to you"; REVIEW 71):** shape II Ch5/15/20, III Ch9/14/20, IV Ch12/16/20 (Ch12 shared); order Route I → Ruin → II → III, Ilana's early scenes + Act I sightings in step 3; 4B `:bad` (no post-game; Ruin card "Empty Plinth — No Road Back"); 1D/1E fold into Route I's scene (9 endings); Orin's Game Overs stay + Route II built to the shape; Festival on I/II/III, The Eighteen on all 4, `977` sole post-game Arceus; throne weight 3 → 2 + pre-throne tie-break; ending by `Beliefs.lead` (1A people / 1B sums / 1C land), no menu; after `:cover` the Frostwick choice is asked anyway; Harlan off Route III, at the gate on IV; Solis = Ruin companion from Ch15. Difficulty: Hard = roles not numbers, Hard ≤ Standard per fight, no 25–40% band; Standard Act I floor 10% prepared (ease by one role, not levels); sigil bars stay from Gym 5; Magnus/Sigrun Standard unchanged (Hard gets the sweeper answer); Ilsa as shipped; The Eighteen gets the Altar Floor (no Multitype retype, ≤2-pt drop); line law 95 chars / 2 lines. Still Reuben's: PF-02/03/05 taste and ear checks.
  - **Core Cast:** Protagonists `PLAYER_A–F`; Rivals & Allies **Reid, Tessa, Mila, Roman, Mina, Mentor Tove, Professor Larch**; Antagonists (**The Directorate**): **Director Orin Vey** + 4 Lieutenants (**Fixer Ilana, Fixer Vex, Commander Hollis, Dr. Solis**); League & Vanguard: **Champion Harlan** (Zygarde 10% → Complete), **Captain Astrid**, **Broker Maren**, **Radical Daro**; **Fernveil Hidden Village** (Maps 530–531): **Chief Haru** (Mega Greninja), **Master Renzo, Kunoichi Mei, Illusionist Ren, Kage, Genin Kai/Nori/Taro, Hana, Old Bram, Pip, Tilo & Milo, Elder Suki, Disciple Kenji**.
  - **Canonical Rev 2.1 Legendary Stage Setpieces:** Ch 10 **Kyogre** (`308` Whalebone Keep Ice Vault), Ch 13 **Groudon** (`784/785` Darkglass Mine), Ch 14 **Giratina** (`804–806` Gravenmoor Reverse Depths), Ch 15 **Zekrom** (`403–405` Strade Works Crucible), Ch 18 **Reshiram** (`865` Wyrmscar Depths / Glass Dunes), Ch 20 **Bound Jewel Crucible & Arceus / Zygarde Complete** (Crownhaven Prism Arena).
  - **`BANNED` Pre-Reboot Cast (2026-12-20):** `Kestrel`, `Valen`, `Morwen`, `Voss`, `Hesper`, `Meridian`, pre-reboot `Hollow` faction, and `Octave` are **PERMANENTLY REMOVED** — historical logs sit in `references/archive_pre_reboot.md`.
- **100% Pokémon-World Soul & Pokédex Lore (`LOCKED`, 2026-12-07):** Zero Earth firearms, rifles, bullets, knife-fights, or mundane war tropes. All policing, war, WMD tech, tragedies, and arcs run through **Pokémon, Moves, Fields, Plates, and canonical Pokédex lore**.
- **18-Gym Progression & Exact Level Caps (`LOCKED`, Reuben 2026-12-14; ground truth `plugins/Prismfall Core/001_Config.rb` `GYMS`):**
  - **Order & caps (built):** 1 Dorian (Normal, Saltmere) `25` · 2 Tamsin (Bug, Briarwick, doubles) `30` · 3 Marisol (Water, Ebbmouth) `35` · 4 Rook (Electric, Lumen City) `40` · 5 Sahar (Ground, Duneholt) `44` · 6 Corvin (Poison, Mirefen, doubles) `48` · 7 Brann (Fire, Cindervault) `52` · 8 Kaito (Fighting, Ironreach) `55` · 9 Juno (Grass, Verdance) `59` · 10 Anja (Ice, Rimeholt) `63` · 11 Odessa (Flying, Skyreach, doubles) `67` · 12 Ilsa (Psychic, Lucent) `70` · 13 Bastian (Rock, Cragholm) `74` · 14 Ysolde (Ghost, Gravenmoor) `78` · 15 Magnus `82` · 16 Nyx `85` · 17 Celestine (Fairy doubles, Gloaming) `88` · 18 Sigrun (Dragon, Wyrmrest) `90` → beating Badge 18 unlocks Cap **`95`**. Acts end on multiples of 5 (I 40, II 55, III 70, IV 85, V 90).
  - **Corrected 2026-12-26 (outside review 1.1c):** this log used to say "Gym 1 Kaito, Cap 20 / Dorian Gym 2 / Rook Gym 5" — that was the 2026-12-07 reboot plan, reverted by Reuben on 12-14 ("put dorian as the first gym leader with the cap being 25"). Dorian's ace is the Meloetta Matinee (`111_Boss_DorianMatinee.rb`).
  - **Festival of Champions:** Player Cap **`95`**, Festival opponents **Lv `95`**, Grand Final **Lv `100`**; Post-Game Champion unlocks Cap **`100`**.
  - Every major trainer fields a full 6-Pokémon team; from Act II onward, key story trainers/bosses may exceed the player's level cap (cap restricts player only).
  - **Main Story FIRST (100% complete before Ruin Route):** Ruin Route will later be rebuilt as an ulterior-motive path diverging before the Act V War.
- **Fernveil PMD Spec (`LOCKED`, 2026-12-20, `ffac606` / `34243f4`):** HP/PP-only dungeon loop, EoS `56×32` room/corridor generator, `8F–22F` floor counts, twin S-Rank boss, 1-shot PMD lore, EoS 47-state quarter-tile autotiler, and 5 cohesive dungeon tileset themes; human hooks in `story_zzz_fernveil` / `127_Quests_Fernveil`.
- **Geography v2 (SPINE Rev 18):** Ossaria north, Elowen centre, Lumen/Zenith/Nadir south, Isenmar west, Ashkaar east. War fought on land in Ossaria's **Glass Dunes**. Zero generic "Route 1/Route 2" names.
- **Gilded King Identity (`LOCKED`, 2026-11-23/24):** **Gilded King Aurelius** (`GILDED_AURELIUS` / `AURELIUS`), personality-driven sovereign (Gilgamesh poise, NO Gate-of-Babylon portals).
- **Juno's Design (SPINE Rev 12):** **Ever-Bloom** (never-wilting blossoms from her aunt's Bride Tree, wreath, veil-train, white dress).
- **No Main-Story Legendary Captures (`LOCKED`, 2026-11-23):** Zero Legendary/Mythical/UB/Paradox captures before postgame (`S160`, `027_LegendaryGate.rb`). Ch10 Type: Null promised (`NULL CRADLE KEY`, delivered postgame `PG_TYPENULL`); Ogerpon stays a story partner (`S223`, never in party).
- **Festival of Champions & Cameos (`LOCKED`):** Every entrant met `>= 2` times by Act IV; the 7 compliant Reborn/Desolation Forefathers cameos (`Shelly, Amaria, Titania, Lin, Shiv, Nova, Garret`) are optional sidequests (`design/CAMEOS.md`); Shelly's cameo (525) requires a win to pay out (`3041e4d`).
- **Act & Chapter Cards (`LOCKED`, 2026-11-26 / 12-01):** Keep `END OF ACT` closing cards; drop redundant act-opening cards; Chapter Cards have **3 centered lines, NO location subtitle**; no `:CH22` Fallmorn card; `:CH23` Ruin card reads `RUIN ROUTE / — GILDED KING — / Every Type and None`.
- **Plain-Speaker Portraits & Auto-Facing (`LOCKED`, 2026-11-26):** Show portrait where art exists, plain box where no art exists; `auto_face = :context` default.
- **No Puzzle Skips (`LOCKED`, 2026-12-20):** Zero puzzle skips anywhere in the game.

---

## 2. Combat, Fields, Bosses & Economy Locks (`ACTIVE-REV2.1`)
- **`:FLOODED_DUNES` scrapped (`2026-12-06`, `a93eab02`):** `:WATER_SURFACE` carries the Ch19 chain (`DESERT → WATER_SURFACE → GLASS_DUNES`).
- **Gemini Owns Iconic Dialogue Elevation Pass (`LOCKED`, 2026-12-07):** Gemini owns elevating spoken dialogue across `story/*.md` and map events (prestige-media craft, 100% Velmora-native). Never alter plot outcomes, switch/variable IDs, choice keys, trainer IDs, battle triggers, item grants, or stage coordinates.
- **Mega Evolution & Z-Moves (SPINE Rev 19–26):**
  - Split Ring at Ring-Day (end of Act IV) → *Blacksmith's Pride* (Brann, Wenlow) & *The Forge Remembers* (15 badges); 12 stones and 3 crystals re-gated (`story_zzz_ring_gates.py`).
  - **One Mega per *trainer*** in tag battles (`PrismfallMega::LIMIT = :trainer`), **one Z-Move per *side***.
- **Boss Difficulty, Availability Floors & Tuning (`LOCKED`, 2026-11-24 to 2026-12-20):**
  - Multi-bar story bosses (Kyogre, Groudon, Giratina, Zekrom, Arceus, Champion Harlan) and hard Wardens (**Corvin, Magnus, Sigrun**) are **hard on purpose** (no tuning); **Casual bosses keep their full teams and are eased by level instead** (`98037d0`).
  - Perish Song, Destiny Bond, Endeavor, Pain Split blocked against multi-bar bosses; Leech Seed & Curse stay legal.
  - Act availability floors (`D I, C II, B III, A IV, S V`) enforced via evolution floors (`051`) and overlay wild slots (0 early high-tier leaks).
- **Trainer Species Coverage (`LOCKED`, 2026-11-25):** All **900/900** non-legendary species and **54/54** regional forms appear on generic trainers (`tools/trainer_gen/coverage.py`).
- **Economy & Post-Game (`LOCKED`):** Badge-gated stone/evo-item clerk + seeds in Marts + EXP Share at Tidewatch; `RARE_CANDY_EVOLVES_AT_CAP = false` (password-only); Tier 3 opens at 3 Tier-2 clears; The Hush (Map 808) mutes battles (`HUSH_MUTES_BATTLES = true`).

---

## 3. Engine, EBDX Battle Presentation & Art Pipeline Locks (`ACTIVE-REV2.1`)
- **Gen-5 EBDX Battle Presentation (`LOCKED`, 2026-12-10):**
  - `USE_LEGACY_DOUBLE_OVERLAYS = false` in `007_Bridge_Placement.rb` (no stretched doubles stadium pills; centered `DOUBLE_FOE` / `DOUBLE_ALLY`).
  - Global Gen-5 battle scale (`012_Bridge_BattlePresentation.rb`): `front_single 0.85, front_double 0.78, back_single 0.67, back_double 0.58` (`SPRITE_MAX_BOX[:back_single] => [214, 198]`, `[:back_double] => [182, 176]`) + visible-bbox clamp.
  - Heavy Pokémon landing (`>= 100.0 kg` grounded): 26px hang + 8f quadratic slam + `"EBDX/Drop Heavy"` SE + damped shake + pixel shockwave/dust (`:MILOTIC => false` altitude override).
  - Global 2v2 EBDX Move Anim Fix (`015_Bridge_DoublesAnimFix.rb`): fixed `getRealVector` (`pbParty.length` bug), added visible-bbox `getCenter`/`getAnchor`, move state restoration hygiene, and fixed 2v2-broken moves (`DARKPULSE, AURASPHERE, VACUUMWAVE, FORCEPALM, ECHOEDVOICE/BUGBUZZ, PSYCHIC, FOCUSBLAST, SHADOWBALL`).
- **18-Plate Prism Arena Ring HUD (`013_Bridge_PrismArenaHUD.rb`) & Bespoke Fields (`LOCKED`, 2026-12-10):**
  - Ceremonial obsidian/gold top-right HUD (`HUD_X = 222`, `z = 95`, `fx.z = 94`) reading `FieldEffects.prism_ring(battle)` live.
  - Bespoke NB3 padless battlebacks (`384×308` SD + `864×693` HD) & ambient FX for **`:STARLIGHT`**, **`:CHESS_BOARD`**, **`:DEEP_EARTH`**, and **`:ECLIPSE_FINALIS`** (`148_Field_EclipseFinalis.rb`, `40.1%` horizon, 5-round Eclipse clock `Penumbra 2t → Totality 2t → Diamond Ring 1t`, Syzygy/Totality/Flare rules, `70/70` verified in `run_eclipse_finalis.rb`).
- **Art, Portrait & Animation Pipeline Locks (`LOCKED`):**
  - **Non-Main Cast = ONE Portrait (`ID.png`)** in Desolation Close-Up 3/4 Style (`prismfall-portrait-standard`).
  - **7 Compliant Forefathers Cameos (`LOCKED`):** `Shelly, Amaria, Titania, Lin, Shiv, Nova, Garret` — untouched 1:1 VS cut-ins/portraits, 60 locked OWs, `FESTIVAL_NOVA` untouched.
  - **V6/V7 Golden Law:** ZERO AI redraw on animation Frames 1–15; ZERO Python geometric stick-arms; preserve untouched `F0` pixels & palette with `<= 16` colors and official B2W2 motion curves (`art_and_animation_standards.md` §9).
  - **Locked Approvals (`DO NOT ALTER`):** 28/28 Velmoran Regional Forms, 12/19 Gym Leaders (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`), and `PLAYER_A`, `PLAYER_C`, `PLAYER_F`.
  - **Harlan VS v8 (`LOCKED`, 2026-12-20, `1af4d54`):** Harlan lifted `+19px` at `0.98×` matching Iris + feathered center plasma bolts.
  - **`@haopanyo` Milestone Stage Tableaus (`LOCKED`, 2026-12-16):** `512×384` `exact2x` key plate (`pf_stage_<id>.png`) + `4096×384` 8-frame loop strip (`pf_stage_<id>_anim.png`) + 24/7 GIF preview.
  - **In-Engine Cutscenes Only:** Zero `.ogv` movies; Dynamic Title Screens signed off (`223_locked_dynamic_title_screens_proof.png`); Froslass Yuki-onna & 10 Pokédex-lore quests queued as **P1** (`2026-12-05_froslass-yokai-and-dex-lore-quests`).
