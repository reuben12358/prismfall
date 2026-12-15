# Pokémon Prismfall — Complete Walkthrough (Prologue to Post-Game & Ruin Route)

> A chapter-by-chapter Release Candidate guide in the style of BIGJRA's Reborn, Rejuvenation and Desolation walkthroughs: the order of events, every Pokémon, item and trainer across all **495** compiled maps, every major battle team across Standard/Hard/Casual, all **156** hand-crafted sidequests, every gym & dungeon puzzle solution, the **Cap 100 Post-Game**, the **Act V Kestrel Secret Dual-Timeline Gauntlet** (Normal & Ruin), and the complete **Ruin Route ("Seven Crowns, Zero Light")**.
> **Built directly from the live repository files, never from memory.** Story: `story/00_OVERVIEW.md`, `story/04`–`08` (Act docs), `story/10_CHOICES_ENDINGS.md`, `story/11_FINALE_LINES.md`, `story/12_RUIN_ROUTE.md`, `story/14_WAR_AND_BLESSING.md`, `story/16_SIDEQUESTS_AND_BONDS.md`, `story/20_SCRIPT_CH0-2.md` through `story/44_SCRIPT_RUIN_ACT5.md`, `design/CHAPTER_BEATS.md`, `design/NARRATIVE_KEYS.md`. Live data: all **495** compiled maps in `maps_out/Data/`, `pbs/trainers.txt` (2,199 trainers) + `pbs/trainers_trials.txt` (4), `pbs/encounters.txt` + `pbs/encounters_badgetiers.txt`, `plugins/Prismfall Core/` (`001_Config.rb`, `008_Festival_Data.rb`, `012_Narrative_Data.rb`, `016_Ledger.rb`, `033_Finale.rb`, `038_RuinGauntlets.rb`, `039_RuinAtmosphereAndEconomy.rb`), `plugins/Prismfall Bosses/101..117*.rb`, `plugins/Prismfall Trials/110..138*.rb` (**156** live quests, **0** stubs; **137** Event Pokémon), `design/FIELD_DEFAULTS.yaml`, `design/GYM_PUZZLES.md`, `design/DUNGEON_PUZZLES.md`, `design/MEGA_EVOLUTION.md`, `design/Z_MOVES.md`, `design/CAMEOS.md`.
> **Snapshot:** 2026-12-08 (Release Candidate — Story Reboot + Post-Game + Ruin Route, commit `8c256efa`). Every data table below is rendered directly from the live build via `tools/walkthrough/rebuild.sh`.

## How to read this walkthrough

Each chapter follows the same structure, in the order you meet it:

1. **Key events** (bold): the one or two story turns that define the chapter.
2. **Order of events**: a numbered route through maps, scenes, battles and choices.
3. **Areas**: per map, the wild Pokémon (method, levels, rates, badge-tier additions and Act IV Bleed-spread tables), compiled items, hidden items, trainers and the map's default field.
4. **Key battles**: rival, Warden, villain and boss teams on Standard (directly from `pbs/trainers.txt` and `plugins/Prismfall Bosses/`), with Hard and Casual variants, field notes and tactical tips.
5. **Side quests**: all live hand-crafted Trial quests, Event Pokémon, Mega Stones and Z-Crystals opening that chapter.
6. **Gym**: the puzzle and its step-by-step solution, compiled gym trainers, the seal/badge, TM, new level cap and any unlocked field move.

**Marks used throughout**

| Mark | Meaning |
|---|---|
| ⚑ `:key` | a named choice the game remembers (`plugins/Prismfall Core/012_Narrative_Data.rb`; legacy chapter prefixes are preserved in code, so `:ch3_juno_talk` is a Chapter 2 choice and `:ch2_tamsin` is a Chapter 3 choice) |
| ☠ `GO_X` | a story Game Over recorded in the cross-save Ledger (`Prismfall_Ledger.txt`). Each is warned on screen and preceded by `Prismfall.checkpoint`. Canonical Game Overs (23 total) + silent Act I–III Ruin Seeds unlock the two-tier Ruin Route |
| S1xx / V1xx | story switch / variable (`design/FLAGS.md`) |
| (x,y) | tile coordinate of an item or event on the compiled `.rxdata` map |
| "+4" in an After Badge row | rare slot added to the map's table once you hold that badge (weight 4 against ~100, so ≈4%) |
| Reward shorthand | `RES+1` = Resonance toward Harmony, `RES-2` = toward Ruin; `MERIDIAN+1` / `HOLLOW+1` / `ACCORD+1` = Standing; `JUNO+2`, `KESTREL-1` = Bond; `+N pts` = Trial points |

**Build status (2026-12-08 Release Candidate — `8c256efa`)**

| Component | Live Status | Coverage |
|---|---|---|
| **Maps** | **495 / 495 built** | All 479 `maps.json` maps + 16 Story Reboot / Gym / Ruin additions (`Map 111 Accord Proving Ring`, `126/148/168` Trial halls, `264–265`, `315–318`, `374`, `408`, `434 The Ledger`, `931`, `951–952`, `960–963` Ruin maps, `990` Test Arena). **306** maps populated with **922** pickups; **225** maps populated with **595** trainer events. |
| **Story & Scripts** | **100% live** | Prologue through Chapter 21 (`20_SCRIPT_CH0-2.md`–`40_SCRIPT_CH21.md`), Cap 100 Post-Game (`41_SCRIPT_POSTGAME.md`), and two-tier Ruin Route Act IV–V (`43_SCRIPT_RUIN_ACT4.md`, `44_SCRIPT_RUIN_ACT5.md`). 100% Pokémon-world native. |
| **Side Quests** | **156 / 156 live (0 stubs)** | All 156 Trials quests across all 8 institutions + Sovereign's Registry + 6 Ruin Sabotage Contracts (`110..125*.rb`) are hand-crafted and playable. |
| **Game Overs** | **25 / 25 live** | 23 canonical Main-Route Game Overs + 2 Ruin-exclusive Game Overs (`GO_R_WELCOME_BEHIND`, `GO_R_KNEEL`), tracked cross-save in `Prismfall_Ledger.txt`. |
| **Trainers & Bosses** | **2,203 compiled** | 2,199 in `pbs/trainers.txt` + 4 in `pbs/trainers_trials.txt`, plus 17 multi-bar boss modules (`101..117_Boss_*.rb`), including Act V Kestrel Secret Dual-Timeline Gauntlet (`117`) and 7 Ruin Gauntlets (`038_RuinGauntlets.rb`). |

## Level caps (`plugins/Prismfall Core/001_Config.rb`; the order and the curve since 2026-12-14, SPINE Revisions 27–28)

Prismfall Core enforces a hard level cap on every difficulty: at or above the cap your Pokémon gain no Exp, Rare Candies and EXP Candies stop working, Day Care stops levelling, and on Standard and Hard a Pokémon above the cap may disobey. Every act ends on a cap that is a multiple of 5 (Act I 40, II 55, III 70, IV 85, V 90), climbing 15 an act. Dorian's to Rook's aces sit exactly at their gym's cap; from Sahar on the ace sits 1–4 over it (Reborn and Rejuvenation do the same). `design/LEVEL_CURVE.md` has the curve and what moved with it.

| Badges held | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 (Festival) | Champion (Post-Game) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Cap** | **25** | **30** | **35** | **40** | **44** | **48** | **52** | **55** | **59** | **63** | **67** | **70** | **74** | **78** | **82** | **85** | **88** | **90** | **95** | **100** |
| Next Warden | Dorian | Tamsin | Marisol | Rook | Sahar | Corvin | Brann | Kaito | Juno | Anja | Odessa | Ilsa | Bastian | Ysolde | Magnus | Nyx | Celestine | Sigrun | Festival | Post-Game |
| Chapter | Ch1–2 | Ch3 | Ch4 | Ch5 | Ch6 | Ch7 | Ch8 | Ch9 | Ch10 | Ch11 | Ch12 | Ch13 | Ch14 | Ch15 | Ch16 | Ch17 | Ch18 | Ch19 | Ch20–21 | Ch22+ |

- **One Warden per chapter from Chapter 2 on:** Dorian closes Ch2, then Chapter *c* leads to Gym *c* − 1. Rook (Gym 4, cap **40**) is fought in the middle of Ch5, before the Luminescence Gala, so the Gala, the Shatter and Valen are played at Sahar's cap **44**; Ch6 is Duneholt (Sahar), Ch8 the Cindervault (Brann), Ch9 Ironreach (Kaito, cap **55**).
- **Catch-up training (Open Mats, from Act II on):** in any city's Kaito Proving Dojo (its Envoy waits in the Pokémon Center), Mentor Tove offers *Open Mats* (`SQ_OPEN_MATS`): win the Sparring Master's Tactical Spar or Six-Stance Bout in three different cities' dojos. After that she trains every party Pokémon under the cap your last act ended at (40, 55, 70, 85, 90; 95 after the Champion) up to it, free, in any dojo: a real level-up, moves and evolutions included.
- **Optional fights keep pace with your cap (from Act II on):** side-quest fights, cameo fights and Bob of Lantern Isle each have a home cap, the cap of the chapter they first open up in (Bob: Chapter 9, Cap 55). Take one on with a higher cap, first try or a comeback, and the whole team has gained the difference (to Lv 100 at most; `plugins/Prismfall Core/042_CapLock.rb`). Gyms, rivals, story fights and route trainers are never touched, and nor are Act I side quests.
- **Festival of Champions (Ch20–21):** Player Cap stays **95** across the entire tournament (`R16`, `QF`, `SF`, **Grand Final Valen Lv 100**, **Hijack Voss Lv 100**, and **18-Plate Arceus Lv 100**). Becoming Champion (`S160 POSTGAME`) unlocks **Cap 100** for the Post-Game!

## Difficulty modes

Chosen at New Game and changeable at any time (`DIFFICULTY_CHANGE_RULE = :any`). Trainer data uses one team per mode: base version *v* is Standard, *v*+100 Hard, *v*+200 Casual (Core falls back to Standard if a variant is absent).

| | Casual | Standard | Hard |
|---|---|---|---|
| Feel | learn the field, gentler teams | intended experience: use fields, matchups, arrive at cap | Reborn-hard: field turned against you, counter-teaming expected |
| Teams | smaller / lower-level teams, nastiest tool trimmed | ace at cap, full sets and field-synergy core | upgraded rosters (up to 6), higher IVs/EVs, competitive items & hidden abilities |
| Exp | ×1.5 | ×1.0 | ×1.0 |
| Bag in trainer battles | yes | yes | **no** |
| Battle style | your choice | your choice | **Set (forced)** |
| Above-cap disobedience | off | on | on |
| Trainer AI | class default | class default | floor 48 (high skill) |
| Megas / Z-Moves on NPCs | as Standard | story-earned rings from Brann's Camerupt onward | as Standard (+2-bar Warden aces on late Hard gyms) |

Route and gym trainers follow a simpler offset: Hard +1 level, Casual −1 level, no bag items.

## Fields at a glance

Every battle runs on a field (`design/FIELDS.md`). Larch's **Field Notes** (key item, Chapter 1) record each field as you encounter it.

| Field | The short version | How to play it |
|---|---|---|
| **Meadow** | Grass and Bug ×1.2; breeze boosts Fairy Wind, Razor Leaf, Silver Wind; stampede moves ×1.2; Cut ×2 | Fire twice (once in sun) sets it ablaze into Wildfire |
| **Beach** | Water and Ground ×1.2; mud moves ×2; focused minds ignore accuracy drops | Water ×3 or heavy rain floods it into Water Surface |
| **The Bleed** | copies a random other field's full rules every 3 turns; non-STAB coverage moves ×1.2 (type-shifting moves ×1.3) | bring wide coverage; Protean, Libero, Color Change and type-shifting moves shine |
| **Grand Stage** | three applause stages (Opening Night, Encore, Standing Ovation): Normal ×1.3–1.5, sound and dance ×1.3–1.5, crits raise it; stalling lowers it | keep pressing; in Saltmere, townsfolk you spoke to sit in the stalls for you |
| **Silkwood** | Bug ×1.5, Grass and Fire ×1.2; Electroweb ×1.5 and never misses; webs slow the careless | Fire ×3 burns it into Wildfire; rain makes Electric ride the silk |
| **Cave** | Rock ×1.5, sound ×1.5; non-contact Flying ×0.5; Stealth Rock doubled | two quakes cave the ceiling in |
| **Hollow Cathedral** | Ghost ×1.5; Ghost and Normal hit each other; Fire also hits as Ghost | holy moves ×3 consecrate it |
| **Snowy Mountain** | Ice ×1.5, Rock and Flying ×1.2; Ice types take less physical damage; Fire ×0.75 | sun or big Fire melts it to Mountain |
| **Mountain** | Rock ×1.5, Flying ×1.2, wind ×1.3; Tailwind lasts longer | hail or two blizzards bury it in snow |
| **Water Surface** | Water ×1.5; Electric ×1.5 on grounded targets; Fire ×0.5; Ground moves and hazards fail | Dive takes it Underwater; big Ice ×3 freezes it |
| **Neon Grid** | Electric ×1.5, Steel ×1.2; conductors hit as Electric; no sleep | Ground moves and floods black it out |
| **Desert** | Ground and Fire ×1.2; sand abilities always on; Ground types burrow (special ×0.67) | rain wakes a Superbloom; a sea-storm or Origin Pulse drowns the dunes into Water Surface; searing Fire fuses it into Glass Dunes |
| **Corrosive Mire** | Poison ×1.5 and hits Steel; Grass and mud also hit as Poison | Misty Terrain or Purify cleanses it to Water Surface |
| **Volcanic** | Fire ×1.5; Rock comes out superheated; quakes prime eruptions | big Water or Ice ×2, rain or sand quench it into Cinderglass |
| **Colosseum** | Fighting ×1.2 (×1.5 in a Frenzy); knockouts rally the crowd; mind games booed | three quakes collapse the pit to Cave |
| **Flower Garden** | five growth stages: Grass ×1.1 → ×2.0, Bug and Fire grow too | Fire, blades, frost and acid cut it back |
| **Frozen Lake** | Ice ×1.5; skaters build speed; quakes splinter ice into spikes | Fire or quakes ×3 crack it into Water Surface; three rounds of sun thaw it |
| **Stormfront** | Electric ×1.3, Flying ×1.2, wind ×1.2; Hurricane and Thunder never miss; hazards blow away | Sunny Day ×2 opens a Rainbow |
| **Mindscape** | Psychic ×1.5; Dark and Ghost ×1.2; rooms last longer | Dark moves curdle it to Nightmare; Topsy-Turvy flips it Inverse |
| **Crystal Cavern** | Rock ×1.3; glow cycles Fire > Water > Grass > Psychic and Rock moves take its type | Dark moves or sand darken it into Dark Crystal; quakes ×3 make it Cave |
| **Factory** | Steel ×1.5, Electric and Fire ×1.2; Gear Grind ×2 | explosions or quakes ×3 wreck it into Scrapyard |
| **Back Alley** | the Long Drop and the Lowlight: healing restores only 2/3; physical Dark ×1.5; blade and claw moves (Night Slash, X-Scissor, Leaf Blade…) and stingers (Poison Jab, Megahorn…) ×1.5; Bug, Poison, Steel ×1.3; Fairy ×0.5; Thief ×2 when it steals; Smog and Poison Gas never miss and poison badly | don't rely on recovery; leave Fairy attackers out; a loud move (Hyper Voice, Boomburst, Uproar) turns it into the City |
| **City** | the Smokestack Parade and Lower Crownhaven: physical Normal ×1.5; Bug, Poison, Steel ×1.3; Body Slam, Facade, Extreme Speed and Rapid Spin all get the Normal boost; Smog and Poison Gas never miss and poison badly | a Steel or Ghost type shrugs off most of it; Thief, Covet or Pursuit turns it into the Back Alley |
| **Glitch** | the Meridian Black Site: a move is physical or special by its *type* (Fire, Water, Grass, Electric, Ice, Psychic, Dragon, Dark are special; the rest physical); special attacks use the higher of Sp. Atk and Sp. Def on both sides; Dragon is always neutral, Bug and Poison hit each other super effectively, Ghost can't touch Psychic; Fairy moves are typeless; the faster species crits more; no recharge after a knockout | elemental punches and Crunch become special moves, Shadow Ball and Sludge Bomb physical: check your movesets before you walk in. Walls with huge Sp. Def (Blissey, Umbreon) hit hard here |
| **Mirror Arena** | the Mirror Mere, the Hall of Mirrors, the Speculum: every raised stage of accuracy or evasion (and every one the target has lost) is a stage of critical-hit chance; special no-contact moves always hit a target with raised evasion and beams (Ice Beam, Psybeam, Bubble Beam…) are ×2 into it; light moves ×1.5 and never miss; a physical contact move that misses costs its user 1/4 HP | answer Double Team with Ice Beam, not with punches. Earthquake or Hyper Voice shatters the mirrors (1/4 HP to everyone not protecting) and leaves the Inverse field |
| **Chess Board** | the Accord Palace floor (Court of Wardens, Throne Room): every Pokémon is a piece for the whole battle. Last in the party = Queen (+1 Def/Sp. Def, attacks ×1.5); first out = Pawn (survives one hit from full HP); least HP or King's Rock = King (+1 priority on attacks); the rest are Rooks (+1 Def/Sp. Def), Bishops (+1 Atk/Sp. Atk) or Knights (×3 into a Queen) by their best stat. Psychic, Strength, Ancient Power ×1.5 and also Rock; Fake Out, Sucker Punch and other gambits ×1.5 | order your party for it: put the Pokémon you want as Queen last, hand a King's Rock to the one you want moving first, and bring a fast Knight for the foe's last Pokémon. Stomping Tantrum twice clears the board |
| **Deep Earth** | the floor of the Lightless Deep and the Wyrmscar Rift: gravity all battle (nothing flies or floats), every weight doubled; Ground ×1.5, Rock and Psychic ×1.3; Body Slam, Heavy Slam, Hammer Arm, Low Kick, throws ×1.5; Smack Down, Precipice Blades ×2; priority moves ×0.7, slow moves ×1.3. The move Gravity halves every foe's remaining HP | leave Flying types and Levitate at home; slow heavy hitters with Earthquake rule here, and Gravity is the best opening move in the game on this floor |
| **Starlight Arena** | the summits at night (Cloudstair, Sovereign's Ascent, Stormwatch Spire roof, the Observers' Mesa): Psychic and Dark ×1.5, Fairy ×1.3; star and space moves ×2 (Swift, Meteor Mash, Draco Meteor…); light and moonlight ×1.5; Wish and Moonlight heal 3/4; Geomancy in one turn | any weather hides the stars and switches the boosts off, so bring rain or sun if the foe is the one using them; Dark Void or Black Hole Eclipse turns it into the New Moon |
| **New Moon** | Dark ×1.5; non-Dark moves ×0.9 accurate; light and star moves pierce it | Dark Void, or Dark Pulse/Night Daze ×3, deepen it to an Abyss; light moves ×3 relight the lamps |
| **Fairy Tale** | Fairy and Dragon ×1.5, Steel ×1.3; knights, spells and dragonfire | Dragon moves ×3 rouse it into Dragon's Den |
| **Dragon's Den** | Dragon ×1.5, Fire ×1.3, Water/Ice ×0.7; Dragons armoured (×0.83 taken) | Water/Ice ×3 cool it to Cave; Fairy ×3 tames it into Fairy Tale |
| **Inverse** | type chart reversed; Ghost, Psychic, Dark ×1.2 | Topsy-Turvy returns it to its prior field |
| **Prism Arena** | Festival arena: the first damaging move of each type your side lands is ×1.3 and lights that Plate (once per type, per side); a knockout raises the Plate of the blow and the arena becomes that type's gym field until the next knockout; six lit Plates heal your active Pokémon 1/4 HP and clear their lowered stats, once. Against Arceus the Plates turn on its own announced order instead | bring coverage and spread your move types; choose the move you finish with, because it picks the next field |

## Field moves (`FIELD_MOVE_BADGES` in `plugins/Prismfall Core/001_Config.rb`)

All requirements count total badges held (`FIELD_MOVES_COUNT_BADGES = true`).

| Move | Where you obtain it | Usable from |
|---|---|---|
| **Rock Smash (TM98)** | Salt Miner Ebb in Brinecut Mine (544, Ch3) | **2 badges** (Dorian) |
| **Cut (HM01)** | The Cutter's House, Briarwick (125), after Badge 3 Tamsin (Ch3) | **3 badges** (Tamsin) |
| **Flash (TM70)** | Warden Rook Calder, after Badge 5 in Darkened Lumen (Ch6) | **5 badges** (Rook) |
| **Strength (HM04)** | Duneholt's excavators, after Badge 6 Sahar (Ch7) | **6 badges** (Sahar) |
| **Surf (HM03)** | Mirefen's ferrymen, after Badge 7 Corvin (Ch8) | **7 badges** (Corvin) |
| **Fly (HM02)** | Odessa Gale delivers it at the Ironreach Conclave (Ch9B) | **8 badges** (Brann) |
| **Rock Climb (TM100)** | Rimeholt's ice-climbers, after Badge 10 Anja (Ch11) | **10 badges** (Anja) |
| **Waterfall (HM05)** | Skyreach's sky-river guides, after Badge 11 Odessa (Ch12) | **11 badges** (Odessa) |
| **Dive (HM06)** | Cogsworth's bathysphere works, after Badge 15 Magnus (Ch16) | **15 badges** (Magnus) |

- **Fishing Rods:** **Old Rod** from Fisherman Odo (Ferrow's Landing, Ch1); **Good Rod** from the Anglers' Guildmaster (Ebbmouth, Ch4); **Super Rod** from Rimeholt's ice-fisher (Ch11).
- **Mega Evolution & Z-Moves:** Share a single **Warden's Ring (Mega Ring)**. On Ring-Day after Badge 13 in Cragholm (Ch14, `OS_RING_DAY`) Bastian Ore gives you Brann's old ring, and it sings its band in half (the **Split Ring**). In **Blacksmith's Pride** (`AS_BLACKSMITHS_PRIDE`) Brann cuts a new band at the Hearthguild Hall and Wenlow sets the chip at the Mirefen Infirmary (before the Sump Purge; Brann sets it alone after); **The Forge Remembers** (`AS_FORGE_REMEMBERS`) hands you the Mega Ring after Badge 15 Magnus. Mega Stones and Z-Crystals found earlier hum and wait in your Bag until then.

## Chapter index

| Ch | Title | Gym & Seal / Badge | Cap After | Key Events |
|---|---|---|---|---|
| **P** | The Last Ferry | — | 20 | The NULL scan; Voss's Badge Case (`:pro_fellowship`) |
| **1** | The Weight of a Seal | **1 Kaito Ren**, Accord Proving Ring (Promise Seal) | 30 | Glassed Orchard (`:BLEED`); Synchro-Collar debut; Kaito's 5-Ball Veteran-Swap & Riolu reading your silent Aura |
| **2** | Curtain Up, Masks On | **2 Dorian Pell**, Saltmere (Spotlight Seal / Footlight) | 35 | The Mourner hijacks the Pageant; Dorian's banned play *The Gilded King*; 6-mon Meloetta debut |
| **3** | Tangled Threads | **3 Tamsin Loom**, Briarwick (Loom Seal / Weft, Double) | 40 | Tamsin's secret Lattice contract; Glass Matriarch boss; Tamsin joins the traveling crew |
| **4** | The Two-Way Tide | **4 Marisol Reyes**, Ebbmouth (Tide Seal / Tideturn) | 44 | The Night the Ebb Stopped (`:ch4_teo`); Wenlow's Act I debut; Larch's tide-table confession |
| **5** | The Night the Light Broke | *(No Gym — Act I Climax)* | 44 | Zap Plate Shatters *before* Gym 5; Dex & twelve Fixed in Lowlight glass; Valen grants the Mandate; Interlude I |
| **6** | Static in the Dark | **5 Rook Calder**, Darkened Lumen (Volt Seal / Arclight) | 48 | Off-camera Rook heals Rotom; first past-cap Directorate tag fight; Tamsin returns braver & Rook joins crew |
| **7** | What the Sand Kept | **6 Sahar Ostrand**, Duneholt (Dune Seal / Sandglass) | 52 | Aquifer Drill-Site crisis; Ossuary living Unown murals & Sahar's confession; K3 & Groudon tremor |
| **8** | Dose Makes the Cure | **7 Corvin Mott**, Mirefen (Vial Seal / Remedy, Double) | 56 | Wenlow reunion & Quiet Ward; J2 & Rowan's burn ledger; the Ward Night (Ama dreaming); Wenlow joins crew |
| **9** | The Forge & The Broken Mask | **8 Brann Holloway**, Cindervault (Anvil Seal) → *Ironreach Conclave (no gym)* | 60 | Ch9A Caldera Crisis & Light Stone → Ch9B Kaito hosts Ironreach Conclave; K4; **Rowan unmasked**; `:ch9_teo_sable`; Interlude II |
| **10** | The Seat That Blooms | **9 Juno Hale**, Verdance (Bloom Seal, J3) | 64 | Thornguard occupation; **Loyal Three & Ogerpon** break Elowen's founding lie; Juno claims Verdance's seat |
| **11** | The Thaw | **10 Anja Sorrel**, Rimeholt (Rime Seal) | 68 | The Thaw & **Kyogre**; Isenmar–Ashkaar Pokémon War declared; Ebbmouth Strike |
| **12** | Dead Letters | **11 Odessa Gale**, Skyreach (Gale Seal, Double) | 72 | **The Larch Papers** broadcast; Plate Splitter false flag; K5 (Dead-Letter Archive); Interlude III |
| **13** | Behind the Glass | **12 Ilsa Marr**, Lucent (Lucid Seal) | 76 | AF 290 Mindscape memory; Rowan's Tribunal & Kaito's Marrowgate confession; **The Fault** *(Tier 1 Ruin entry at Map 743)* |
| **14** | The Deep Seams | **13 Bastian Ore**, Cragholm (Seam Seal) | 80 | Bastian's AF 290 eyewitness account; **Ring-Day (Split Ring + Aggronite)**; Badge-case telemetry; **Groudon** |
| **15** | The Hollow Cathedral | **14 Ysolde Ashgrave**, Gravenmoor (Candle Seal) | 83 | Morwen's Chandelure echo; K6 shatters; **Giratina** in Reverse Depths |
| **16** | Clear Air | **15 Magnus Strade**, Cogsworth (Gear Seal) | 86 | Arbiter blueprints & **Zekrom freed**; Interlude IV (**Wenlow's Protect sacrifice** in the Sump Raid) |
| **17** | The Drowned Crown | **16 Nyx Calloway**, Underveil (Umbra Seal, Double) | 88 | Nadir independence; **Drowned Aurelia Sun Court** & Legend Plate splinter; Voss's offer *(Tier 2 Hard PONR Ruin lock at Map 826)* |
| **18** | Once Upon a Time | **17 Celestine Aubade**, Gloaming (Oath Seal, Double) | 90 | **Pecharunt** freed in Lightless Deep; full **Hymn of Return**; K7 at Great Tree Roots |
| **19** | The Last Gate | **18 Sigrun Ashfall**, Wyrmrest (Drake Seal) | **95** | Sigrun's Draco oath & **Reshiram**; **Battle of the Glass Dunes** (`WAR-1`) |
| **20** | The Festival of Champions | Crownhaven Prism Arena (`R16`, `QF`, `SF`) | **95** | Opening Ceremony & Arceus vision; Night of Masques; Valen's Audience; Interlude V; K8 |
| **21** | Sovereign | **Final Valen (Lv 100)** → **Hijack Voss (Lv 100)** → **18-Plate Arceus** | **100** | Coronation Hijack; 11-Lamp Allies Montage; Valen's sacrifice; 18-Plate Chord & **11 Endings** (incl. `END_GOLDEN_DAWN`) |
| **PG** | Post-Game — Fallmorn | Sovereign's Registry (19 Cards) · 18-Warden Gauntlet · Spire | **100** | All 7 Kingdom Legendaries + Zygarde 100% + Type: Null + Arceus Convergence; Distortion Core; Concord Zero; Active Cameos (Lin Lv 100 Superboss) |
| **R** | The Ruin Route | *Seven Crowns, Zero Light* (Altered Act IV + Full Act V) | **100** | 8 Silent Seeds + Ledger Game Overs; 7 multi-bout Ruin Gauntlets (`RG1`–`RG7`); 6 Ruin Contracts; Ruin Endings & Superboss |

---

# Act I — The Last Ferry

## Prologue (Ch0) — "The Last Ferry"

*Maps: the Dovetail deck (109) and cabin (110), Ferrow's Landing dock (100). Script: `story/20_SCRIPT_CH0-2.md`.*

### Key events

- **The NULL scan.** Meridian's new customs gate at the dock reads every passenger's Plate tint. Yours comes back `NULL`. Aurelian Voss calls it a faulty unit and waves you through; the technician, Calla Wren, quietly photographs the screen.
- **Voss's gift.** On the deck, Voss hands you the **Badge Case** and offers a Meridian Fellowship (⚑ `:pro_fellowship`). The case will hum a clear harmonic note every time a Seal clicks inside.

### Order of events

1. Title card (*Spring, AF 300... This is the final civilian crossing*). You begin at the port rail of the **Dovetail** carrying **Mum's Letter** (key item: *"Don't let anyone scan you. Don't go to Crownhaven."*).
2. Lean on the rail and **Captain Edda Morrow** marches over ("Do Not Lean", the prologue's comedy scene) — stopping dead mid-shout when she sees your face.
3. *Optional:* talk to the passengers; check the bow for a **hidden Potion** in the coiled rope; step below to the **cabin** (110) where the cook gives **Old Chowder** (restores 20 HP), the bookshelf explains "wilting", and Edda's locked sea-chest is scratched *"I.A. + child, night crossing, 290"*.
4. Return to the rail to meet **Aurelian Voss**. You receive the **Badge Case**. ⚑ **`:pro_fellowship`**: *accept* (Fellowship Card + ₽3,000, `MERIDIAN+2 VOSS+1`) / *decline* (`VOSS+2`: *"Independent. Good."*) / *say nothing* (`MERIDIAN+1`; he leaves the card on the rail for any Mart clerk to activate later). `S101` opens the gangway.
5. **Ferrow's Landing dock (100).** Edda stands at the foot of the gangway. ☠ **`GO_HOMEWARD` "Homeward"**: tell her you want to go back home, and confirm twice — your first Ledger Game Over.
6. Walk through the **customs gate**: the scanner bar stays dark, then flashes `NULL` twice. Voss waves it off (*"Faulty unit. These things hate sea air."*, `S102`). The ferry is chained in; the town crier announces the Hallow Strait quarantine. Title card: **ACT I — THE LAST FERRY**.

### Areas

#### The Dovetail — Deck (109) and Cabin (110)

- **Field:** Water Surface (`:WATER_SURFACE`) (no battles here).
- **Items:** none on the map
- **Hidden items:** Potion (coiled rope, 27,12)
- **Gifts:** Badge Case and (by choice) Fellowship Card from Voss; Old Chowder from the cook (110).
- **Wild Pokémon:** none.

### Side quests

- **Two Unlisted** (`EL_STOWAWAYS`, The Quiet Way · Rec. Lv 5). the woman with the crate, the deck of the Dovetail (the last ferry) (109). Unlock: available on arrival. On the last ferry, a passenger's crate squeaks. Twice. In harmony. She would be grateful if nobody mentioned it to customs. Reward: Oran Berry ×2; +2 pts.
- **Song of the Hallow Strait** (`SQ_LAPRAS_SONG`, The Quiet Way · Rec. Lv 6). Captain Edda, Ferrow's Landing Pier (100). Unlock: Badges ≥ 0. Listen to the fog-guiding Lapras pod beside the Dovetail pier with Captain Edda. Reward: Pearl, Mystic Water; +1 pts.
- **Ines's Travel Trunk** (`SQ_INES_TRUNK`, The Quiet Way · Rec. Lv 8). Professor Larch, Tidewatch Research Station (103). Unlock: Badges ≥ 0. Unpack your mother's travel trunk in Tidewatch's spare bunk and examine the faded Choir ticket inside. Reward: Soothe Bell; +1 pts.

---

## Chapter 1 — "The Weight of a Seal"

*Maps: Ferrow's Landing (100) and interiors (101–108), **Accord Proving Ring (111 — Gym 1)**, Ferrymen's Mile (520), Windfall Row (521), Glassed Orchard (522), Hale Farmhouse (523). Script: `story/20_SCRIPT_CH0-2.md`. **Gym 1 (Cap 20 → 30).** Traveling crew: **PC + Juno**.*

### Key events

- **The Glassed Orchard.** You walk straight through a Bleed Veil that burns Juno's skin, calming a maddened orchard swarm on contact; that night **Professor Larch's journal** records *"Second such reading in my life. The first was in Crownhaven, AF 290. God help us, Ines."*
- **The Synchro-Collar & Kaito's 5-Ball Veteran-Swap.** On Cliffwatch Steps you witness Warden **Kaito Ren** force Meridian surveyors to unclamp a humming **Synchro-Collar** from a trembling Machoke. At the **Accord Proving Ring (111)**, Kaito recalls five of his six veteran titans, keeps his stoic **Sawk** on the chalk, and after your win his young **Riolu** reads your scar as startling, total silence.

### Order of events

1. **Ferrow's Landing (100).** Wenna Hale gives you a **Bramble Tart** at her quay stall; Fisherman Odo hands you the **Old Rod** at the pier end. Quest log: find Professor Imelda Larch at Tidewatch Station.
2. **Tidewatch Station (103).** Larch reads Mum's Letter, pours kelp tea, and introduces **Juno Hale**.
3. **Choose your starter (Lv 5) & J0 — First Battle vs. Juno (`RIVAL_JUNO` v0):** pick **any Gen 1–9 starter** (Grass / Fire / Water) in the Wayfarer Sanctuary and receive the **Pokédex** (`S103`). **Juno does NOT pick a starter** — she introduces her own **Lv 5 Bounsweet ("Sweetpea")** from Uncle Rowan's Verdance garden and challenges you to a friendly 1v1 first battle (`can_lose: true`, full heal afterward). Then **Kestrel Vane** drops out of the hayloft, claims the counter-type starter to complete the 6-Pokémon squad he trained on the cliffs, and dares you to meet him outside.
4. **K1 outside Tidewatch Station** (`can_lose: true`, `S104`).
   > **CRITICAL SECRET ROUTE TIP (Novae-1 Style Lv 20 Skill Check → Act V Kestrel Secret Dual-Timeline Gauntlet & Sole Life Orb):** **K1 is a full 6-Pokémon Level 18–20 team** (`Corvisquire 18, Mightyena 18, Sandile 19, Honedge 19, Kirlia 20, Counter-Starter Stage-1 20` — modeled on Novae Fight 1 in Rejuvenation!). Kestrel explicitly warns you and lets you defer freely (`"Wait — let me catch and train a full team of six first."`) so you can explore, catch 6 Pokémon, and train up to **Cap 20** before fighting him — or take the scripted loss cleanly (`can_lose: true`) if you rush in at Lv 5. Entering **and winning K1 6v6 at Cap 20** captures the K1 6v6 Snapshot (`SW_K1_WON_6V6 = 970`). Combined with **winning every Kestrel fight K1–K7** (and **maximising Kestrel's Bond (`≥ 6`)** on the Normal Route), this unlocks the secret **Act V Dual-Timeline Gauntlet ("The Blades That Remember")** in Chapter 20 on **BOTH Normal & Ruin routes**, the **sole Life Orb in the entire game**, and the true best ending **`END_GOLDEN_DAWN`**!

5. Back inside Tidewatch, **Rowan Ashby** (Juno's uncle, Verdance's Grass Warden) tends a sickly Phantump from the Glasswood and gifts a **Miracle Seed** (103).
6. **Juno's errand ("Biscuit"):** Wenna's Skwovet has bolted toward the old Pruett orchard. Juno joins your side.
7. **Ferrymen's Mile (520).** Juno runs the catching tutorial (**Poké Ball ×5**). Fight the early route trainers and climb toward Cliffwatch Steps: the direct inland forest road to Briarwick is corded off by Glasswood frost-vines, routing challengers to the **Accord Proving Ring**.
8. **Windfall Row (521) & The Glassed Orchard (522, `:BLEED`).** Juno stops at the Veil (*"My skin's burning"*). Step inside alone. ☠ **`GO_ORCHARD` "Two in the Orchard"**: if Juno asks you to pull her through, take her hand. Inside: calm the **Glassed Wurmple** (Lv 6, first `:BLEED` battle and Field Notes pop-up), grab the **Glass Apple**, solve the optional **Chime Rows** puzzle for **Bleed Shard #1**, and rescue Biscuit from the glass branch.
9. Exit the Veil for Larch's comedy scene **"Lecture One"** and receive **Field Notes** (`S105`, `JUNO+1`). *Optional:* **Ferrow Lighthouse (105/106)** unlocks — Hesper Vane drops her lamp-rag on seeing you.
10. **Cliffwatch Steps — Kaito's Debut:** Meridian Lattice surveyors clamp a violet-humming **Synchro-Collar** on a distressed Machoke. Warden **Kaito Ren** steps out of the sea-mist with his black-belted **Sawk** and orders the iron off.
11. **Accord Proving Ring (111, Gym 1).** Talk to the courtyard apprentices (they drop the first Marrowgate foreshadowing: Riolu flinches at clanging iron latches; Sawk guards Kaito's door at dusk). Kestrel storms out wearing the **Promise Seal**, warns you that Sawk doesn't drop on one hit, and heads west toward Saltmere.
12. **Gym 1 — Warden Kaito Ren (`:COLOSSEUM`, Singles, Cap 20):** Kaito performs his signature **5-Ball Veteran-Swap** (recalling Machamp, Conkeldurr, Hawlucha, Mienshao and Breloom for five Dojo rookies while veteran Sturdy **Sawk Lv 20** stays on the chalk). Win for the **Promise Seal (Badge 1)**, **TM08 Bulk Up**, and **Level Cap 20 → 30**! *(TM31 Brick Break is earned later at Act III's Ironreach Pit.)* Your Badge Case emits its first resonant glass note.
13. **Riolu Reads Silence:** Kaito's Riolu presses a paw against your sternum scar and whines in hushed astonishment — it has never read an Aura like total silence. Kaito asks why you fight, tells you he is transferring south to Nadir's Ironreach Pit before summer, and sends you west along the Strand Road to **Saltmere**.
14. Return Biscuit to Wenna at **Hale Farmhouse (523)** (**Oran Berry ×3**) and sleep in Juno's bed. End-of-chapter cutscene: **Larch's journal** (`V102 = 2`).

### Areas

#### Ferrow's Landing (100)

- **Field:** Beach (`:BEACH`). Interiors: Pokémon Center (101), Mart (102), Tidewatch Station (103), Tidewater Inn (104), Lighthouse 1F & Lamp Room (105/106), Dockmaster's House (107), Quarantine Customs Hall (108).

| Method | Pokémon (levels, rate) |
|---|---|
| Surf (from Badge 7) | Tentacool 19 (35%), Wingull 19 (25%), Finizen 19 (15%), Wailmer 19 (15%), Pelipper 19 (5%), Tentacruel 19 (5%) |
| Old Rod | Finneon 10–15 (50%), Tentacool 11–15 (30%), Wiglett 10–15 (20%) |
| Good Rod (Ebbmouth, Ch4) | Krabby 19 (30%), Chewtle 19 (25%), Arrokuda 19 (25%), Wiglett 19 (15%), Staryu 19 (5%) |
| Super Rod (Rimeholt, Ch11) | Kingler 19 (20%), Barraskewda 19 (20%), Lumineon 19 (20%), Staryu 19 (15%), Drednaw 19 (15%), Gyarados 19 (5%), Mantine 19 (5%) |
| **After Badge 1** (added) | Old Rod: Chinchou 13–16 (rare, +5) |
| **After Badge 2** (added) | Old Rod: Horsea 17–20 (rare, +4), Luvdisc 17–20 (rare, +3) |
| **After Badge 3** (added) | Good Rod: Clauncher 21–24 (rare, +4), Skrelp 21–24 (rare, +3) |
| **After Badge 4** (added) | Good Rod: Staryu 25–28 (rare, +3), Shellder 25–28 (rare, +2) |

- **Items:** none on the map
- **Hidden items:** Oran Berry (tart stall, 37,43) · Pearl (breakwater, 52,46)
- **Gifts:** Old Rod (Odo, pier end) · Bramble Tart (Wenna) · Miracle Seed (Rowan, 103) · Starter & Pokédex (Larch, 103) · Sharp Beak and Charcoal (town errands).
- **Mart (102):** Potions, Poké Balls and Meridian Synthetic Seeds. Activates an unactivated Fellowship Card.

#### Accord Proving Ring (111) — Gym 1

- **Field:** Colosseum (`:COLOSSEUM`). Sunlit coastal cedar dojo above Ferrow's Landing.
- **NPCs & Quests:** Dojo Guide, Dojo Pupils Kenji & Maren (Marrowgate Aura lore), Kaito's Sawk & Riolu, Ball Rack, Warden Kaito Ren (`LEADER_KAITO`), and the sunset bond quest **`CB_KAITO_1` (*Stance of the Belt*)**.

#### The Ferrymen's Mile (520)

- **Field:** Meadow (`:MEADOW`). The Hale Bell marks the Strand Road west; Smuggler's Stair behind the toll booth opens with Cut (after Badge 3) to Ferryman's Rest.

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Skwovet 3–5 (20%), Lechonk 3–5 (15%), Lillipup 3–5 (15%), Wooloo 4–6 (13%), Pikipek 4–6 (13%), Yungoos 3–5 (9%), Rookidee 3–5 (8%), Fletchling 4–6 (4%), Rolycoly 4–6 (3%) |
| Grass (night) | Skwovet 3–5 (20%), Hoothoot 3–5 (20%), Nickit 3–5 (15%), Tarountula 3–5 (15%), Lillipup 3–5 (15%), Rattata 3–5 (8%), Spinarak 3–5 (4%), Rolycoly 4–6 (3%) |
| **After Badge 1** (added) | Teddiursa 13–16 (rare, +4), Munchlax 13–16 (rare, +3); night: Zorua 13–16 (rare, +4) |
| **After Badge 2** (added) | Farfetch'd 17–20 (rare, +4), Audino 17–20 (rare, +3); night: Murkrow 17–20 (rare, +3) |
| **After Badge 3** (added) | Swablu 21–24 (rare, +4), Hawlucha 21–24 (rare, +2) |
| **After Badge 4** (added) | Stufful 25–28 (rare, +3), Togepi 25–28 (rare, +2) |
| **Act IV on** (Bleed-spread table, v1) | Greedent, Oinkologne, Stoutland, Talonflame, Dubwool, Toucannon, Carbink, Minior (Lv 55–60) |

- **Items:** Poké Ball (50,12) · Potion (8,50) · Revive (10,97)
- **Hidden items:** Potion (Under the stile, 10,99) · Potion (hedge maze, 12,59) · Big Pearl (Ferryman's Rest, 8,98)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Youngster Pim**: Scatterbug 4, Bidoof 5
    - **Lass Dory**: Fletchling 5
    - **Youngster Pip**: Lillipup 4, Skwovet 5
    - **Lass Wren**: Pikipek 4, Fletchling 5

#### Windfall Row (521)

- **Field:** Meadow (`:MEADOW`). Every orchard tree is a Headbutt tree (tutor: farmhand in the Hale yard).

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Pidove 5–7 (17%), Bounsweet 5–7 (12%), Smoliv 5–8 (12%), Zigzagoon 5–7 (12%), Gossifleur 5–7 (10%), Fidough 5–7 (9%), Nidoran♀ 5–7 (8%), Nidoran♂ 5–7 (8%), Pidgey 5–7 (5%), Shinx 5–7 (4%), Litleo 6–8 (3%) |
| Grass (night) | Meowth 5–8 (15%), Hoothoot 5–7 (15%), Spinarak 5–7 (15%), Oddish 5–7 (15%), Nidoran♀ 5–7 (10%), Nidoran♂ 5–7 (10%), Poochyena 5–7 (10%), Nymble 5–7 (10%) |
| Headbutt (low trees) | Pineco 5–8 (40%), Combee 5–8 (30%), Burmy 5–8 (20%), Aipom 6–8 (5%), Cherubi 5–8 (5%) |
| Headbutt (high trees) | Pineco 5–8 (40%), Combee 5–8 (30%), Squawkabilly 6–8 (20%), Aipom 5–8 (10%) |
| **After Badge 1** (added) | Applin 13–16 (rare, +4), Skiddo 13–16 (rare, +3) |
| **After Badge 2** (added) | Eevee 17–20 (rare, +4), Hoppip 17–20 (rare, +3); Headbutt (high): Shuckle 17–20 (rare, +3) |
| **After Badge 3** (added) | Toedscool 21–24 (rare, +4), Pawmi 21–24 (rare, +3) |
| **After Badge 4** (added) | Fomantis 25–28 (rare, +3), Scyther 25–28 (rare, +2) |
| **Act IV on** (Bleed-spread table, v1) | Carbink, Minior, Glimmora, Boldore, Lilligant, Tsareena, Eldegoss, Arboliva (Lv 55–60) |

- **Items:** Poké Ball (14,36) · Potion (114,46) · Miracle Seed (91,62)
- **Hidden items:** Oran Berry (windfall, 80,20)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Bug Catcher Wim**: Wurmple 6, Spinarak 6, Combee 7
    - **Picnicker Ada**: Oddish 6, Budew 7
    - **Camper Joss**: Zigzagoon 6, Shinx 7
    - **Bug Catcher Dell**: Weedle 6, Caterpie 6, Metapod 7
    - **Picnicker Mae**: Fidough 7, Smoliv 7

#### The Glassed Orchard (522)

- **Field:** The Bleed (`:BLEED`). No random encounters. Scripted **Glassed Wurmple** (Lv 6) and an optional catchable **Carbink** (Lv 20) in the back row.
- **Puzzle (D1, "the Chime Rows", 2/10, optional):** examine the wind-chime post at (19,22) to hear low, middle, high; walk past the cracked glass trees in order L (6,8) → M (14,12) → H (22,6) to shatter the glass hedge and claim **Bleed Shard #1**.
- **Items:** none on the map
- **Hidden items:** none
- **Additional pickup:** Field Notes (Larch on exit). After Badge 1, glass hoofprints trigger *The Orchard Sings* (Galarian Ponyta, Ch2).

#### Hale Farmhouse (523)

- Free heal bed (before `S105`) and chapter-end bed (after `S105`); yard farmhand teaches **Headbutt**.

### Key battles

**J0 — Juno Hale, Wayfarer Sanctuary** (`RIVAL_JUNO` v0; `can_lose: true`, no field — friendly Lv 5 first battle with her own ace pre-evo, **no starter pick**!)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Bounsweet "Sweetpea" | 5 | — | Leaf Guard | Covet, Draining Kiss, Play Nice, Synthesis |

*IV 10.*

- **Hard:** Bounsweet 5 @Oran Berry
- **Casual:** Bounsweet 5

*Tip:* Your Lv 5 starter vs. Juno's Lv 5 **Bounsweet ("Sweetpea")**. Win or lose, Juno heals you back to full right before Kestrel drops from the hayloft.

**K1 — Kestrel Vane, outside Tidewatch Station** (`RIVAL_KESTREL` v10–12; `can_lose: true`, no field; **Novae-1 style Lv 20 6v6 check — enter & win 6v6 to arm the Secret K5 Gauntlet!**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Corvisquire | 18 | Oran Berry | Keen Eye | Pluck, Hone Claws, Fury Attack, Scary Face |
| Mightyena | 18 | Oran Berry | Intimidate | Bite, Swagger, Sand Attack, Howl |
| Sandile | 19 | Oran Berry | Moxie | Bite, Sand Tomb, Assurance, Swagger |
| Pawniard | 19 | Oran Berry | Defiant | Metal Claw, Assurance, Fury Cutter, Sucker Punch |
| Kirlia | 20 | Oran Berry | Trace | Confusion, Disarming Voice, Calm Mind, Magical Leaf |
| **Starter**† | 20 | Sitrus Berry | (slot 0) | (regenerated for the swapped species) |

*Bag: Super Potion; IV 14/15/16/18.*

- **Hard:** Corvisquire 19 @Sitrus Berry, Mightyena 19 @Black Glasses, Sandile 19 @Eviolite, Pawniard 20 @Eviolite, Kirlia 20 @Sitrus Berry, Starter 20 @Sitrus Berry
- **Casual:** Rookidee 16, Poochyena 16, Sandile 16, Pawniard 16, Ralts 17, Starter 18 @Oran Berry

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* Kestrel fields a serious **Level 18–20 team of six** (`Corvisquire, Mightyena, Sandile, Honedge, Kirlia` + Stage-1 Counter-Starter Lv 20). Tell him to wait, catch and train a full party of 6 up to **Cap 20**, and return to lock in the **K1 6v6 Snapshot (`SW_K1_WON_6V6`)** for Act V's Secret Dual-Timeline Gauntlet (Normal & Ruin)!

**Gym 1 — Warden Kaito Ren** (Fighting, `:COLOSSEUM`, Singles, **Cap 20**, Map 111)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Tyrogue | 17 | Oran Berry | Guts | Fake Out, Mach Punch, Work Up, Tackle |
| Mankey | 17 | Oran Berry | Vital Spirit | Low Kick, Rock Tomb, Fury Swipes, Focus Energy |
| Riolu | 18 | Oran Berry | Inner Focus | Counter, Bullet Punch, Quick Attack, Metal Claw |
| Pawmo | 18 | Oran Berry | Iron Fist | Arm Thrust, Thunder Fang, Nuzzle, Mach Punch |
| Combusken | 19 | Oran Berry | Speed Boost | Double Kick, Flame Charge, Rock Tomb, Quick Attack |
| Sawk | 20 | Sitrus Berry | Sturdy | Low Sweep, Rock Tomb, Bulk Up, Double Kick |

*Bag: Potion; IV 16/18.*

- **Hard:** Tyrogue 17 @Oran Berry, Mankey 17 @Oran Berry, Riolu 18 @Oran Berry, Pawmo 18 @Oran Berry, Combusken 19 @Oran Berry, Sawk 20 @Sitrus Berry
- **Casual:** Tyrogue 15 @Oran Berry, Mankey 15 @Oran Berry, Riolu 16 @Oran Berry, Sawk 18 @Sitrus Berry

*Field note:* `:COLOSSEUM` boosts Fighting ×1.2 (×1.5 once knockouts build a Frenzy), punches/kicks ×1.2, and throws ×1.5; each KO rallies the crowd (+1 Atk or Sp. Atk for the finisher), while special Psychic attacks are booed (×0.8).
*Tip:* Every teammate is neutral into Grass/Fire/Water starters so your starter shines cleanly. **Flying** and **Fairy** (Pidove, Pikipek, Rookidee, Fletchling, Fidough) tear through Tyrogue, Mankey, Riolu and Combusken; watch **Pawmo**'s Spark against birds. **Ace Sawk (Lv 20, Sturdy)** ALWAYS survives the first lethal hit at 1 HP — watch out for **Counter** on physical attackers! Break Sturdy with chip/Fake Out/entry damage or finish it cleanly with a special move.

### Side quests

- **The First Lesson** (`EL_FIRST_LESSON`, The Quiet Way · Rec. Lv 5). Brother Teasel, the wayshrine by the Accord plaque (100). Unlock: S103 CH1_STARTER_GOT. Do one kind thing in Ferrow's Landing that nobody asked you to do. Then go back to Brother Teasel. Reward: Oran Berry ×2; silent: RES+1; +2 pts.
- **The Tart Thief** (`EL_TART_THIEF`, The Quiet Way · Rec. Lv 7). Wenna Hale, the tart stall on the quay (100). Unlock: S103 CH1_STARTER_GOT. Someone keeps stealing Wenna Hale's bramble tarts. Brother Teasel's note on the lantern: "The thief is hungry, not wicked." Reward: ₽200, Oran Berry ×3; told: KESTREL-1; +2 pts.
- **The Scarecrow Walks** (`EL_SCARECROW`, The Quiet Way · Rec. Lv 9). Coll Hale, the Hale farmhouse (523). Unlock: S103 CH1_STARTER_GOT. Coll Hale's scarecrow keeps moving to a different field. Coll did not build a scarecrow. Reward: spooked: ₽300; spared: Miracle Seed, RES+1; +2 pts.
- **Master of Nothing** (`EL_MASTER_OF_NOTHING`, The Quiet Way · Rec. Lv 6). the Dockmaster, the Dockmaster's House (107). Unlock: S101 PRO_FERRY_DONE and S103 CH1_STARTER_GOT. The Dockmaster wants to close the Dovetail's ledger properly. Something is still aboard. Reward: Potion ×2; +2 pts.
- **Form 7-B** (`ZE_FORM_7B`, The Prize Exchange · Rec. Lv 5). Grant Kiosk P-3NNY, the Quarantine Customs Hall, Ferrow's Landing (108). Unlock: S103 CH1_STARTER_GOT. CALL FOR PROPOSALS #0001: DISPOSAL OF UNCLAIMED LIVESTOCK, CRATE 7-B. BOUNTY: $500. Reward: disposed: ₽500, MERIDIAN+1; adopted: Potion ×2; +2 pts.
- **Stance of the Belt** (`CB_KAITO_1`, The Quiet Way · Rec. Lv 16). Warden Kaito, Accord Proving Ring (111). Unlock: Badges ≥ 0. Train with Warden Kaito and his veteran Sawk before sunset to learn why Sawk ties its belt tight before every spar. Reward: Exp. Candy S ×3, Black Belt; +2 pts.
- **Orchard Troop** (`PD_MANKEY_ORCHARD`, The Quiet Way · Rec. Lv 14). Orchard Hand, Windfall Row (521). Unlock: Badges ≥ 2. Calm a furious wild Mankey troop agitated by a Meridian Lattice hum along Hale's Bramble. Reward: Pecha Berry ×5, Mankey Lv 14 (Defiant); +2 pts.

- **Captain Edda (the Wingull)** (town errand, after `S102`): return the girl's Wingull from the lighthouse rocks for a **Sharp Beak**.
- **The Lamplighter's Last Round** (town errand): light all six old quay lamps with the Lamplighter's Taper for **Charcoal**.

**Event Pokémon this chapter:**

- **Nickit** Lv 7 (Stakeout): battle, Tidewatch Station loft, after a chase round Ferrow's Landing.
- **Sudowoodo** Lv 10 (Rock Head): battle, Hale orchard, Windfall Row (the 'scarecrow').
- **Tandemaus "Plus-One"** Lv 6 (Pickup): gift, Ferrow's Landing quay (the crate came across on the last ferry; the mice hid by Crate 7-B).
- **Mankey** Lv 14 (Defiant): gift, Hale's Bramble.

### Gym 1 — Accord Proving Ring (Kaito Ren)

- **Puzzle:** None — a pure, honest sunlit cedar dojo introducing Velmora's 6v6 standard and the `:COLOSSEUM` field.
- **Badge / Seal:** **Promise Seal (Badge 1)**.
- **Level cap after:** **30** (a +10 jump giving plenty of breathing room along the Strand Road and Saltmere!).
- **Field moves:** None yet (Rock Smash unlocks after Badge 2).

---

## Chapter 2 — "Curtain Up, Masks On"

*Maps: Hale Farmhouse (523), Ferrymen's Mile (520), Lacecliff Walk (527), Marram Down (528), Saltmere Promenade & Market (140), Harbour & Breakwater (146), Old Town (147), Saltmere Lantern House (148), Lantern Theatre (145), Pell Playhouse (150, 154; Backstage 151–153 opens after Badge 3). Script: `story/20_SCRIPT_CH0-2.md`. **Gym 2 (Cap 30 → 35).** Traveling crew: **PC + Juno**.*

### Key events

- **The Mourner hijacks the Pageant.** Opening night at the Lantern Theatre: a tall ash-cowled figure in a carved Ogerpon bark mask steps out of the painted sky beside a towering **Trevenant** (*"Ask your Warden why nothing in Verdance ever rots... Ask why your noble Loyal Three wore poison on their collars."*). He locks eyes on you and goes dead still: *"...You."*
- **Dorian's banned play & Meloetta's Grand Stage.** Dorian hands you the banned quarto *The Gilded King, Act I* (*"If heaven will not kneel, we'll build a chain."*), then raises the crimson curtain at **Pell Playhouse** with his full 6-Pokémon showman troupe led by **Meloetta (Lv 30)**!

### Order of events

1. **Send-off (Hale Farmhouse 523):** Larch arrives sleepless and gives you the **Town Map**. Juno travels west with you hauling forty of Wenna's bramble tarts for the Saltmere Pageant.
2. **Hale Bell Checkpoint (520/527):** The Accord guard lets you through on a mysterious **white wax seal from Crownhaven**.
3. **Lacecliff Walk (527, `:BEACH`):** Three chalk arches; rest on the **Lacemakers' Bench** with Juno (free heal).
4. **Marram Down (528, `:BEACH`):** Saltmere Beacon keeper heals once. *Optional:* borrow the **Sand Shovel** from the prop-mistress and dig up the **Prompter's Box** in the buried barge (**Prompter's Script** + **Normal Gem**).
5. **Saltmere Free Port (140, 146, 147):** The breakwater boos Queen Maelis's tax-barge away. Meet **Dorian Pell** on the breakwater (146). Talk to named townsfolk before your gym match so they fill the Playhouse stalls!
6. **J1 — Juno on the Promenade Green (140, `:MEADOW`, `can_lose: true`, `S109`):** Rewards **Oran Berry ×2**.
7. **Sunset on the Breakwater (146):** Salt-caramel with Juno as she shares Aunt Elin's story. ⚑ **`:ch3_juno_talk`**: *tell her the scan said NULL* (`JUNO+2`; she keeps it secret forever) / *deflect* (`JUNO-1`) / *say nothing*.
8. **The Hijacked Pageant (Lantern Theatre 145, `S108`):** The Mourner's Trevenant slices the Accord banner; Thistle drops the velvet curtain safely between cast and crowd; fight a **Double Battle vs two Hollow Grunts** (`:GRAND_STAGE`).
9. **Backstage (145):** Meet **Vesper Lindqvist** (*optional double spar vs Vesper & Lyra*, starting the 8-kingdom **Eevee Octave**, `CR_OCTAVE`, `S190`). In Dorian's dressing room, receive **Gilded King Prologue**. Outside in the alley, **Kestrel** hears a voice he recognises in the Mourner's Chimecho-doubled speech and bolts north (`V114 = 1`).
10. **Gym 2 — Pell Playhouse (150 → 154):** Walk up the aisle past three Playhouse performers, pull the curtain rope, and face **Warden Dorian Pell** (`:GRAND_STAGE`, Singles, **Cap 30**, 6-mon with **Meloetta**!). Win for the **Spotlight Seal / Footlight Badge (Badge 2)**, **TM10 Work Up**, and **Level Cap 30 → 35**! The Badge Case chimes a **two-note harmonic interval** — unsettling Dorian (*"Under the Blank Plate, nothing is supposed to do ANYTHING."*).
11. **Playhouse Lobby ("Tree #3"):** Comedy scene as Dorian casts and cuts a little brown **Eevee ("Understudy", Lv 10)**, then gifts it to you.
12. **Next morning (Saltmere North Gate):** Dorian tears Queen Maelis's proclamation cleanly in half. North Gate opens onto the Grey Saltings (`V102 = 3`).

### Areas

#### Lacecliff Walk (527)

- **Field:** Beach (`:BEACH`). Shell-gatherers' steps lead down to the tide-pool (*The Tide-Pool Feud*).

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Wingull 13–16 (15%), Pikipek 13–16 (15%), Skwovet 13–16 (12%), Buneary 13–16 (12%), Cutiefly 13–16 (10%), Squawkabilly 14–16 (9%), Minccino 13–16 (9%), Krabby 13–16 (7%), Shellos 13–16 (6%), Hoppip 13–16 (5%) |
| Grass (night) | Hoothoot 13–16 (20%), Skwovet 13–16 (15%), Spinarak 13–16 (15%), Meowth 13–16 (10%), Volbeat 13–16 (10%), Noibat 13–16 (10%), Wingull 13–16 (10%), Krabby 13–16 (10%) |
| Old Rod | Wiglett 13–17 (40%), Corphish 13–17 (30%), Finneon 13–17 (30%) |
| Good Rod (Ebbmouth, Ch4) | Corphish 19 (35%), Wiglett 19 (25%), Krabby 19 (20%), Shellder 19 (15%), Staryu 19 (5%) |
| **After Badge 1** (added) | Binacle 13–16 (rare, +3), Spearow 13–16 (rare, +3) |
| **After Badge 2** (added) | Pyukumuku 17–20 (rare, +3) |
| **After Badge 3** (added) | Wimpod 21–24 (rare, +3) |
| **After Badge 4** (added) | Cramorant 25–28 (rare, +3), Skarmory 25–28 (rare, +2) |

- **Items:** Potion (121,41) · Poké Ball (12,6) · Super Potion (97,48) · Ether (68,33)
- **Hidden items:** Pearl (third arch, 44,10) · Nugget (high down, 126,8) · Shell Bell (the Lost Thread, 73,46) · Pearl (Sea-cave crate 1, 26,44) · Big Pearl (Sea-cave crate 2, 26,46) · Super Potion (Sea-cave crate 3, 30,44)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Fisherman Bryn**: Magikarp 8, Finneon 10, Wingull 10
    - **Picnicker Moll**: Bunnelby 10, Sandygast 11
    - **Hiker Dunstan**: Rolycoly 10, Nacli 11

#### Marram Down (528)

- **Field:** Beach (`:BEACH`). Free port charter stone by the stile; buried barge holds the Prompter's Box.

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Tandemaus 14–17 (16%), Gossifleur 14–17 (15%), Nymble 14–17 (13%), Wingull 14–17 (12%), Smoliv 14–17 (11%), Kricketot 14–17 (9%), Fidough 14–17 (8%), Nacli 15–17 (4%), Dwebble 15–17 (4%), Bunnelby 14–17 (3%), Silicobra 15–17 (3%), Sandygast 15–17 (2%) |
| Grass (night) | Spinarak 14–17 (18%), Volbeat 14–17 (15%), Nymble 14–17 (12%), Tandemaus 14–17 (12%), Hoothoot 14–17 (12%), Illumise 14–17 (10%), Kricketot 14–17 (10%), Sandygast 15–17 (3%), Silicobra 15–17 (3%), Nacli 15–17 (3%), Dwebble 15–17 (2%) |
| **After Badge 1** (added) | Helioptile 13–16 (rare, +3), Buneary 13–16 (rare, +3) |
| **After Badge 2** (added) | Rolycoly 17–20 (rare, +3), Cacnea 17–20 (rare, +3) |
| **After Badge 3** (added) | Maractus 21–24 (rare, +3) |
| **After Badge 4** (added) | Tropius 25–28 (rare, +2) |

- **Items:** Sandcastle Shell (8,64) · Great Ball (101,18) · Repel (24,24) · Escape Rope (36,15)
- **Hidden items:** Soft Sand (sledge run, 51,64) · Stardust (dune crest, 70,4)
- **Gifts:** Sand Shovel (prop-mistress, 66,46) · Prompter's Script + Normal Gem (Prompter's Box, 22,59).
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Juggler Hounds**: Lillipup 13, Yamper 13
    - **Bird Keeper Lark**: Pikipek 11, Rookidee 13
    - **Pokémon Ranger Sedge**: Dwebble 13, Nacli 13, Wooloo 15

#### Saltmere — Promenade & Market (140), Harbour & Breakwater (146), Old Town (147)

- **Field:** Promenade Beach (`:BEACH`); Harbour Beach (`:BEACH`); Old Town Grand Stage (`:GRAND_STAGE`). Interiors: Pokémon Center (141), Mart (142), Harbour Office (143), Saltwife's House (144), Lantern Theatre (145), Saltmere Lantern House (148).

| Method | Pokémon (levels, rate) |
|---|---|
| Surf (from Badge 7) | Tentacool 19 (40%), Wingull 19 (30%), Wailmer 19 (20%), Pelipper 19 (10%) |
| Old Rod | Finneon 15–19 (50%), Tentacool 15–19 (30%), Horsea 15–19 (20%) |
| Good Rod (Ebbmouth, Ch4) | Horsea 19 (30%), Shellder 19 (30%), Carvanha 19 (25%), Chinchou 19 (15%) |
| Super Rod (Rimeholt, Ch11) | Seadra 19 (30%), Sharpedo 19 (25%), Lanturn 19 (25%), Shellder 19 (20%) |
| **After Badge 1** (added) | Old Rod: Clamperl 13–16 (rare, +3) |
| **After Badge 2** (added) | Old Rod: Finizen 17–20 (rare, +3) |
| **After Badge 3** (added) | Good Rod: Bruxish 21–24 (rare, +3), Mantyke 21–24 (rare, +3) |
| **After Badge 4** (added) | Good Rod: Frillish 25–28 (rare, +3), Dhelmise 25–28 (rare, +2) |

*Promenade (140):*

- **Items:** none on the map
- **Hidden items:** Lemonade (31,39)

*Harbour & Breakwater (146):*

- **Items:** none on the map
- **Hidden items:** Stardust (23,61)

- **Gifts:** Saltmere Salt (Sella, 144) · Soothe Bell (*Hound Number Three*) · ₽1,500 (*The Inspector's Text*) · Oran Berry ×2 (J1) · TM10 Work Up & Eevee "Understudy" (Dorian).

#### Pell Playhouse — Lobby (150) and Auditorium (154): Gym 2

- **Field:** Grand Stage (`:GRAND_STAGE`).
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Juggler Florian**: Minccino 11, Spinda 13
    - **Beauty Rosalind**: Skitty 13, Flabébé 13
    - **Juggler Ambrose**: Aipom 13, Lillipup 15

### Key battles

**J1 — Juno Hale, Saltmere Promenade Green** (`:MEADOW`, `can_lose: true`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Cottonee | 23 | Oran Berry | Prankster | Mega Drain, Fairy Wind, Stun Spore, Protect |
| Petilil | 23 | Oran Berry | Own Tempo | Magical Leaf, Sleep Powder, Growth, Synthesis |
| Roselia | 24 | Oran Berry | Natural Cure | Mega Drain, Poison Sting, Magical Leaf, Leech Seed |
| Bounsweet "Sweetpea" | 25 | Sitrus Berry | Oblivious | Razor Leaf, Magical Leaf, Rapid Spin, Synthesis |

*Bag: Super Potion; IV 14/15/18.*

- **Hard:** Cottonee 23 @Eviolite, Petilil 23 @Sitrus Berry, Fidough 23 @Sitrus Berry, Roselia 24 @Eviolite, Bounsweet 25 @Eviolite
- **Casual:** Roselia 21, Bounsweet 23 @Oran Berry

*Field note:* `:MEADOW` boosts Grass & Bug ×1.2 and her Grassy Terrain pushes toward Flower Garden. *Tip:* Her starter is weak to yours; Fire, Flying, Poison or Bug answers her whole opening trio cleanly.

**The Pageant — Two Hollow Grunts** (Double, `:GRAND_STAGE`, Lantern Theatre 145)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Nickit | 19 | — | Unburden | (level-up moves) |
| Foongus | 22 | — | Effect Spore | (level-up moves) |

*IV 8.*

- **Hard:** Nickit 19, Foongus 22
- **Casual:** Nickit 18, Foongus 19

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Phantump | 19 | — | Natural Cure | (level-up moves) |
| Morelull | 22 | — | Effect Spore | (level-up moves) |

*IV 8.*

- **Hard:** Phantump 19, Morelull 22
- **Casual:** Phantump 18, Morelull 19

**Optional — Vesper and Lyra** (Double, `:GRAND_STAGE`, backstage 145)

- **Vesper:** Eevee 28 @Oran Berry / **Lyra:** Eevee 25 @Oran Berry. Win or lose, unlocks the **Eevee Octave** (`CR_OCTAVE`).

**Gym 2 — Warden Dorian Pell** (Normal, `:GRAND_STAGE`, Singles, **Cap 30**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Smeargle | 27 | Sitrus Berry | Own Tempo | Fake Out, Pay Day, Encore, Parting Shot |
| Chatot | 28 | Sitrus Berry | Tangled Feet | Chatter, Round, Encore, Roost |
| Hisuian Zorua | 28 | Sitrus Berry | Illusion | Shadow Ball, Swift, Shadow Sneak, Snarl |
| Ditto | 28 | Quick Powder | Imposter | Transform |
| Kecleon | 29 | Sitrus Berry | Protean | Sucker Punch, Shadow Sneak, Drain Punch, Fake Out |
| Meloetta | 30 | Sitrus Berry | Serene Grace | Relic Song, Hyper Voice, Psyshock, Dazzling Gleam |

*Bag: Super Potion; IV 18/20.*

*Meloetta's Matinee: one bar on every difficulty, her stats held back for Badge 2 (no shields in Act I).*

- **Hard:** Smeargle 27 @Focus Sash, Chatot 29 @Throat Spray, Hisuian Zorua 29 @Synthetic Seed, Ditto 28 @Quick Powder, Kecleon 29 @Sitrus Berry, Meloetta 30 @Sitrus Berry
- **Casual:** Smeargle 21 @Oran Berry, Chatot 24 @Oran Berry, Hisuian Zorua 24 @Oran Berry, Meloetta 27

*Field note:* `:GRAND_STAGE` amplifies Normal ×1.3–1.5 and sound/dance moves ×1.3–1.5 as applause rises (Opening Night → Encore → Standing Ovation); stalling (`Protect`, `Recover`, `Substitute`) drops applause. Talking to Saltmere's named residents fills the house and turns Standing Ovation to *your* favour!
*Tip:* Dorian is now a full **6-Pokémon theatrical boss at Cap 30**! **Smeargle** leads with Spore/Webs — bring a Lum/Chesto Berry or fast taunt/multi-hit breaker. **Zorua (Illusion)** masks itself as another teammate, **Ditto** copies your setup sweepers (don't over-boost before Ditto is gone!), **Kecleon** shifts types, and **Ace Meloetta (Lv 30)** switches between Aria (Normal/Psychic) and Pirouette (Normal/Fighting) via **Relic Song**! Dark, Bug, Ghost (careful of Zorua/Kecleon's Shadow Sneak) and Fighting (now readily caught via Kaito's coastal/Brinecut pool or Mankey/Machop) carry the show.

### Side quests

- **The Last Plank** (`EL_LAST_PLANK`, The Quiet Way · Rec. Lv 26). the lantern rope (Brother Teasel's hand), the empty ferry berth (100). Unlock: Badges ≥ 2. Every morning a Timburr carries a plank down to the empty berth and nails it in. Every night the tide takes it. Teasel's note: "Help it finish." Reward: Potion ×2; +2 pts.
- **The Tide-Pool Feud** (`EL_TIDE_POOL_FEUD`, The Quiet Way · Rec. Lv 26). Dobbs the shell-gatherer, the shell-gatherers' steps on Lacecliff Walk (527). Unlock: Badges ≥ 2. A Crabrawler and a Clobbopus have been fighting over one rock for three days. The shell-gatherers can't reach the pools. Reward: Super Potion ×2; +2 pts.
- **The Borrowed Lanterns** (`EL_LANTERNS`, The Quiet Way · Rec. Lv 12). Sister Hollin, the Saltmere Lantern House (140). Unlock: S103 CH1_STARTER_GOT. The theatre district keeps 'borrowing' the Lantern House's lanterns as props. Five are missing before the Night of Floating. Reward: Silk Scarf; left_one: ₽400, RES+1; +3 pts.
- **A Hole in the Sky** (`EL_PAINT_LOFT`, The Quiet Way · Rec. Lv 13). Marguerite Fane, the Lantern Theatre paint loft (145). Unlock: Badges ≥ 1 and S108 CH3_PAGEANT_DONE. The Mourner walked straight through the Pageant's painted sky. The scene-painter needs a new backdrop, and a second opinion. Reward: +1 pts.
- **The Sound of Saltmere** (`EL_SOUND_OF_SALTMERE`, The Quiet Way · Rec. Lv 14). Sister Hollin, the Saltmere Lantern House (140). Unlock: Badges ≥ 1; after EL_LANTERNS. A koan: find the sound Saltmere makes when nobody is performing. Reward: +3 pts.
- **The Orchard Sings** (`EL_GLASS_FOAL`, The Quiet Way · Rec. Lv 15). Brother Teasel, the Ferrow's Landing wayshrine (100). Unlock: Badges ≥ 1 and S105 CH1_ORCHARD_DONE. Since your badge, folk on the orchard lane hear chiming at night, like hooves on glass. Reward: Moon Stone; +3 pts.
- **Field Survey: Coastal** (`ZE_FIELD_SURVEY`, The Prize Exchange · Rec. Lv 10). Grant Kiosk P-3NNY, any P-3NNY kiosk (Ferrow's Landing, Saltmere, Ebbmouth) (108). Unlock: S103 CH1_STARTER_GOT. CALL FOR PROPOSALS #0002: RECORD BATTLES ON THREE (3) DIFFERENT FIELDS. DATA IS THE CURRENCY OF THE FUTURE. SO IS CURRENCY. Reward: Exp. Candy S ×3; +2 pts.
- **The Eevee Octave** (`CR_OCTAVE`, The Hall of Petitions · Rec. Lv 90). Vesper Lindqvist, backstage at the Lantern Theatre, Saltmere (asked); the Glassfall Memorial Garden, Crownhaven (489) (145). Unlock: available on arrival. Vesper asked you to look in on the eight singers of the Octave as your road takes you through the kingdoms. Reward: Eevium Z, Eevee Lv 70 (Adaptability); +5 pts.
- **The Crown in the Sand** (`EL_SAND_CROWN`, The Quiet Way · Rec. Lv 18). the sand-sculptor, the sand Crown on Marram Down (528). Unlock: Badges ≥ 1 and S108 CH3_PAGEANT_DONE. Since the Pageant went grey, someone walks out from Saltmere and kicks down the sand Crown on Marram Down every night. Every morning it's back, taller. The sculptor didn't rebuild it. Reward: TM54 False Swipe; centrepiece: Stardust ×2, RES+1; +3 pts.
- **Two Seats on the Breakwater** (`CB_JUNO_KESTREL_1`, The Quiet Way · Rec. Lv 26). Juno, Saltmere Harbour (140). Unlock: Badges ≥ 1. Mediate Juno and Kestrel's first twilight clash over Saltmere's harbor lanterns. Reward: Exp. Candy M ×2, JUNO+1; +2 pts.
- **The Velvet Rag** (`PD_MIMIKYU_CURTAIN`, The Quiet Way · Rec. Lv 28). Playhouse Seamstress, Saltmere Playhouse Lane (140). Unlock: Badges ≥ 1. Help a lonely Thistledown Mimikyu mend a velvet theatre-cloak out of Dorian's scrap curtain. Reward: Spell Tag; +2 pts.

- **Hound Number Three** (town errand): fetch the actor's Lillipup from the Little Lantern in Old Town (147) for a **Soothe Bell**.
- **The Inspector's Text** (town errand): report on the Meridian customs inspector's notes in Saltmere for **₽1,500**.

**Event Pokémon this chapter:**

- **Kecleon** Lv 13 (Protean): battle, Lantern Theatre prop room, Saltmere.
- **Timburr "Plank"** Lv 24 (Guts): gift, The empty ferry berth, Ferrow's Landing (after Badge 2 Dorian).
- **Crabrawler** Lv 25 (Iron Fist): battle, The big tide-pool below Lacecliff Walk (after Badge 2 Dorian).
- **Clobbopus** Lv 25 (Technician): battle, The big tide-pool below Lacecliff Walk (after Badge 2 Dorian).
- **Smeargle "Brush"** Lv 14 (Technician): gift, Lantern Theatre paint loft, Saltmere.
- **Ralts** Lv 13 (Trace): gift, End of the Saltmere breakwater, at night.
- **Galarian Ponyta** Lv 15 (Pastel Veil): battle, The Glassed Orchard, after Badge 1.
- **Sandygast "Crown"** Lv 20 (Water Compaction): boss, the sand Crown on Marram Down (after dark).

### Gym 2 — Pell Playhouse (Dorian Pell)

- **Puzzle ("The Saltmere Audience"):** Speak to named townsfolk around Saltmere before taking the stage — every resident you greet takes a seat in the Playhouse stalls, boosting your crowd support on `:GRAND_STAGE`. Defeat the three Playhouse performers down the centre aisle and pull the curtain rope to start Dorian's show (`DOR-1`).
- **Badge / Seal:** **Spotlight Seal / Footlight Badge (Badge 2)**. **TM42 Facade.**
- **Level cap after:** **35**.
- **Field moves unlocked:** **Rock Smash** (`TM98`, pick it up from Salt Miner Ebb in Brinecut Mine at the start of Ch3; usable immediately with 2 badges!).
- **Optional Backstage Mastery (maps 151–153, unlocks after Badge 3 Cut/revisit):** Enter stage-left in 154. Cue **Shipwreck** at (2,15) → cross gangplank → cue **Forest** at (6,8) → climb to Fly Loft right rail and pull **rope 2, then rope 3** → climb down → cue **Throne** at (18,3) → walk B → centre → rostrum C → A → dais → upstage door (**Magical Seed ×2**, **PP Up**, struck-out prompt-book). Trapdoor in Fly Loft → Trap Room (crank ×3 at (4,5)) for **Magical Seed ×2**, **PP Up**, and the intact old Crown prop.

---

## Chapter 3 — "Tangled Threads"

*Maps: Grey Saltings (541), Brinewife's Rest (542), Brinecut Mine (544/545), Dyers' Ford (552), Thistledown Lea (540) & Thistledown Manor (546/547), Gossamer Wood (524) & Woodward's Hut (526), Briarwick (120–126), Loomhouse Gym (130–134), Gossamer Deepwood (525), Cocoonfall Hollow (548). Script: `story/21_SCRIPT_CH3.md`. **Gym 3 (Cap 35 → 40, Double Battle).** Traveling crew: **PC + Juno → becomes PC + Juno + Tamsin**.*

### Key events

- **Tamsin's secret contract** (⚑ `:ch2_tamsin`): Briarwick's nineteen-year-old Warden signed Meridian's Lattice contract alone at night to keep the village solvent, and the humming copper wire is feeding the Glasswood into the silk-oaks.
- **The Glass Matriarch** (boss) and ⚑ `:ch2_matriarch`: the first time the efficient choice is the Ruin one (and a silent Ruin Seed if combined with keeping Tamsin's secret!). Afterward, **Tamsin joins your traveling crew** on the road north.

### Order of events

1. **Grey Saltings (541).** Salt pans, boiling-house smoke and Brinecut cliff. *Optional:* the **Crabrawler Ring** on the mudflat (three wild Crabrawler bouts) awards a **King's Rock**.
2. **Brinecut Mine (544/545).** Salt Miner Ebb sees your two seals (Kaito & Dorian) and hands over **TM98 Rock Smash** (usable immediately with 2 badges!). Solve the points-and-brine rail puzzle for the **Old Amber** (first fossil) and a hidden **Nugget** on B1F.
3. **Dyers' Ford (552).** The River Selvedge runs red, blue and yellow below the dye vats — and fresh brass Meridian Lattice stakes hum along the bank, frosting a shivering wild Snom's moss. *Optional:* step the sluice stones **red, blue, yellow** to free the white water.
4. **Thistledown Lea (540) & Thistledown Manor (546/547, optional).** Haunted theatre romp: never turn your back on the creeping armchairs; perform three scenes cleanly. In the attic, Lady Thistledown invites you to join the company forever. ☠ **`GO_CURTAIN_CALL` "Curtain Call"**: accept ("Join the company"). Bow out instead for a **Spell Tag** and a **Sinistea** (Lv 14, `S176`).
5. **Gossamer Wood (524, `:SILKWOOD`).** Twins Mo & Jo warn you Briarwick's Warden fights in doubles. **Woodward's Hut (526):** Potion ×3 and a free bed. The Bleed Veil east requires Cut.
6. **Briarwick (120).** Meet **Tamsin Loom** hurrying toward the Meridian pylon, Guildmistress Hett (locked guild ledger), and moth-keeper Alder Finch. At the Loyal Three shrine, an unnamed barefoot woman (Celestine in disguise) sings *"...but who was the thief, when the story was told?"*
7. **Night at the Pylon:** **Pallbearer Thistle** (`HOLLOW_THISTLE`, first Hollow Admin battle, `:SILKWOOD`, can't flee). She drops a **Bark Mask** (`S106`).
8. **Gym 3 — Loomhouse Canopy (130/131):** Tamsin's comedy scene **"The Apology Spiral"** in the lobby, web trampoline puzzle in the Canopy, then **Warden Tamsin Loom** (`:SILKWOOD`, **Double Battle**, **Cap 35**). Win for the **Loom Seal / Weft Badge (Badge 3)**, **TM101 Struggle Bug**, and **Level Cap 35 → 40**! The Badge Case plays a three-note chord.
9. **Tamsin's Confession** in the loft: Briarwick faced bankruptcy; she signed Meridian's wire contract for ₽400,000. ⚑ **`:ch2_tamsin`**: *help her confess* (`ACCORD+1`; guild renegotiates a smaller pylon) / *expose her* (`HOLLOW+1 ACCORD+1 MERIDIAN-1`; contract torn up) / *keep her secret* (`MERIDIAN+1`; pylon finishes, costs Tamsin's Act V Consent and arms part of `:RUIN_SEED_BRIARWICK`). Receive **Mother Loom's Shuttle**.
10. **Cutter's House (125):** Receive **HM01 Cut** (usable immediately with 3 badges!).
11. *Optional:* **Upper Lofts (132, 134)** behind Tamsin's ledge (spools, brass Meridian wire, Granny's Knot).
12. **Gossamer Deepwood (525)** through the Cut tree: lantern cocoons, *The Silkthief*, and optional **Shelly cameo** (`FESTIVAL_SHELLY` v1, Double Battle, `S181`) at the dew-pond.
13. **Cocoonfall Hollow (548, `:BLEED`):** Solve the three crystal-silk anchor bridges and battle the multi-bar **Glass Matriarch** (Galvantula). ⚑ **`:ch2_matriarch`**: *soothe* (`RES+1`; wait until dawn) / *silence* (`RES-2 ACCORD+1`; drain the Imprint yourself — paired with `:ch2_tamsin == :keep_secret` this silently arms **Ruin Seed 1 `:RUIN_SEED_BRIARWICK`**!). `S107`, `V105 = 1`: the Glasswood recedes and the corded forest shortcut back to Windfall Row reopens.
14. **Chapter Close:** Rather than staying frozen in Briarwick, **Tamsin joins you and Juno** on the road north to Ebbmouth to learn how Warden Marisol handles Meridian. North Gate opens to Spinners' Rise (`V102 = 4`).

### Areas

#### The Grey Saltings (541)

- **Field:** Swamp (`:SWAMP`). Door: Brinewife's Rest (542). Secret: the Drowned Lane at night.

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Nymble 23–26 (13%), Buneary 23–26 (13%), Minccino 23–26 (13%), Crabrawler 23–26 (12%), Tandemaus 23–26 (12%), Squawkabilly 23–26 (12%), Surskit 23–26 (9%), Dwebble 23–26 (4%), Nacli 23–26 (4%), Sandygast 23–26 (4%), Bunnelby 23–26 (4%) |
| Grass (night) | Tarountula 23–26 (17%), Volbeat 23–26 (13%), Spinarak 23–26 (13%), Hoothoot 23–26 (13%), Minccino 23–26 (12%), Tandemaus 23–26 (12%), Illumise 23–26 (8%), Nacli 23–26 (4%), Dwebble 23–26 (4%), Sandygast 23–26 (4%) |
| Surf (from Badge 7) | Tentacool 29 (30%), Wingull 29 (25%), Shellos 29 (25%), Mantyke 29 (15%), Gastrodon 29 (5%) |
| Old Rod | Remoraid 23–27 (50%), Finneon 23–27 (35%), Krabby 23–27 (15%) |
| Good Rod (Ebbmouth, Ch4) | Krabby 29 (30%), Corphish 29 (30%), Remoraid 29 (25%), Skrelp 29 (15%) |
| Super Rod (Rimeholt, Ch11) | Kingler 29 (25%), Crawdaunt 29 (25%), Octillery 29 (25%), Dragalge 29 (15%), Sharpedo 29 (10%) |
| Rock Smash (from Badge 2) | Dwebble 25–29 (50%), Nacli 25–29 (30%), Binacle 25–29 (20%) |
| **After Badge 2** (added) | Krabby 17–20 (rare, +4), Ducklett 17–20 (rare, +3) |
| **After Badge 3** (added) | Cramorant 21–24 (rare, +3), Pyukumuku 21–24 (rare, +3) |
| **After Badge 4** (added) | Mareanie 25–28 (rare, +3), Wimpod 25–28 (rare, +2) |

- **Items:** Big Pearl (3,85) · Potion (10,34) · Great Ball (60,12)
- **Hidden items:** Big Pearl (salt-barge wreck, 16,22) · Stardust (the Drowned Lane, 5,82) · Nugget (Brinecut top, 52,6) · Pearl (salt pans, 14,100)
- **Gifts:** King's Rock (Crabrawler Ring, 45,101).
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Sailor Morrow**: Finneon 19, Remoraid 19, Crabrawler 19
    - **Tuber Pip**: Surskit 18, Minccino 19
    - **Camper Ned**: Bunnelby 18, Nacli 19

#### Brinecut Mine 1F (544) and B1F (545)

- **Field:** Cave (`:CAVE`).
- **Puzzle (D4, "points and brine", 3/10):** ride with P1 left to the blind drift → crawl under the chalk X → throw P2 in the points gallery → drop down the rib ledge → throw P1 and ride again to park at the B1F ladder. On B1F, turn the pump wheel while the cart is parked at B to drain the salt lake and claim **Old Amber**.

*1F (544):*
| Method | Pokémon (levels, rate) |
|---|---|
| Cave | Zubat 23–26 (18%), Whismur 23–26 (15%), Woobat 23–26 (13%), Machop 24–27 (13%), Timburr 24–27 (13%), Meditite 24–27 (8%), Varoom 24–27 (8%), Nacli 23–27 (4%), Roggenrola 23–27 (4%), Diglett 23–26 (4%) |
| Rock Smash (from Badge 2) | Nacli 25–29 (45%), Roggenrola 25–29 (30%), Shuckle 26–29 (15%), Klawf 27–29 (5%), Geodude 25–29 (5%) |
| **After Badge 2** (added) | Drilbur 17–20 (rare, +4), Carbink 17–20 (rare, +2) |
| **After Badge 3** (added) | Bronzor 21–24 (rare, +3), Glimmet 21–24 (rare, +3) |
| **After Badge 4** (added) | Stonjourner 25–28 (rare, +2) |

- **Items:** Hard Stone (4,6) · Escape Rope (37,29) · Ether (43,34)
- **Hidden items:** Revive (45,13)
- **Gift:** TM98 Rock Smash (Salt Miner Ebb, 7,30).
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Hiker Bram**: Geodude 18, Roggenrola 19, Nacli 19
    - **Black Belt Taro**: Machop 19, Timburr 22
    - **Black Belt Saul**: Machop 22, Crabrawler 25

*B1F (545):*
| Method | Pokémon (levels, rate) |
|---|---|
| Cave | Zubat 25–28 (14%), Woobat 25–28 (12%), Machop 25–28 (12%), Timburr 25–28 (12%), Sableye 26–28 (12%), Mawile 26–28 (12%), Whismur 25–28 (10%), Meditite 25–28 (8%), Nacli 25–28 (4%), Aron 25–28 (4%) |
| Surf (from Badge 7) | Barboach 29 (50%), Wooper 29 (30%), Quagsire 29 (20%) |
| **After Badge 2** (added) | Onix 17–20 (rare, +3), Tinkatink 17–20 (rare, +3), Nosepass 17–20 (rare, +3) |
| **After Badge 3** (added) | Carkol 21–24 (rare, +3) |
| **After Badge 4** (added) | Naclstack 25–28 (rare, +2) |

- **Items:** Old Amber (32,14) · Super Potion (37,26)
- **Hidden items:** Nugget (31,17)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Hiker Gorse**: Aron 22, Nosepass 25
    - **Hiker Holt**: Roggenrola 22, Nacli 22, Woobat 25

#### The Dyers' Ford (552)

- **Field:** Meadow (`:MEADOW`). Sluice stones at (49,18) red, (51,18) blue, (53,18) yellow.

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Flabébé 23–26 (18%), Cottonee 23–26 (14%), Azurill 23–26 (12%), Sentret 23–26 (10%), Bidoof 23–26 (10%), Surskit 23–26 (8%), Ducklett 23–26 (8%), Skiddo 23–26 (8%), Smoliv 23–26 (8%), Mareep 23–26 (4%) |
| Grass (night) | Volbeat 23–26 (15%), Illumise 23–26 (15%), Oddish 23–26 (15%), Hoothoot 23–26 (12%), Spinarak 23–26 (10%), Kricketot 23–26 (10%), Morelull 23–26 (10%), Bidoof 23–26 (8%), Mareep 23–26 (5%) |
| Surf (from Badge 7) | Marill 29 (40%), Ducklett 29 (30%), Psyduck 29 (20%), Azumarill 29 (10%) |
| Old Rod | Goldeen 23–26 (50%), Basculin 23–26 (35%), Poliwag 23–26 (15%) |
| Good Rod (Ebbmouth, Ch4) | Goldeen 29 (35%), Basculin 29 (35%), Poliwag 29 (20%), Chewtle 29 (5%), Barboach 29 (5%) |
| Super Rod (Rimeholt, Ch11) | Seaking 29 (35%), Basculin 29 (35%), Whiscash 29 (15%), Poliwhirl 29 (15%) |
| **After Badge 2** (added) | Wooper 17–20 (rare, +3), Smeargle 17–20 (rare, +3) |
| **After Badge 3** (added) | Lotad 21–24 (rare, +3), Spritzee 21–24 (rare, +3) |
| **After Badge 4** (added) | Flaaffy 25–28 (rare, +3), Dewpider 25–28 (rare, +2) |

- **Items:** TM44 Rest (57,3) · Potion (10,50) · Super Potion (69,45)
- **Hidden items:** Antidote (base of the third flag, 43,3)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Painter Morwenna**: Ledyba 19, Litleo 22
    - **Painter Ash**: Oddish 19, Marill 22

#### Thistledown Lea (540) and Thistledown Manor (546/547)

- **Field:** Lea Meadow (`:MEADOW`); Manor Hollow Cathedral (`:HOLLOW_CATHEDRAL`).
- **Manor Puzzle (D5, "don't turn your back", 3–4/10):** armchairs behind you creep one tile per step. Portrait gallery curtain-call order: **Fool, Laertes, Rosamund, Old King (positions 3, 1, 4, 2)**. Dining room: lure both chairs onto the trapdoors, then pull the cord. Scene lines: *"I will remember you."* · *"...much, methinks."* · *"Alas, poor Yamask. I knew him."*

*Thistledown Lea (540):*
| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Flabébé 24–27 (12%), Doduo 24–27 (12%), Sentret 24–27 (12%), Sunkern 24–27 (12%), Bidoof 25–27 (10%), Spearow 24–27 (10%), Cottonee 24–27 (10%), Mankey 25–28 (8%), Pancham 25–28 (6%), Ponyta 25–28 (4%), Blitzle 25–28 (4%) |
| Grass (night) | Stunky 24–27 (10%), Purrloin 24–27 (10%), Mankey 25–28 (10%), Hoothoot 24–27 (10%), Oddish 24–27 (10%), Venonat 24–27 (10%), Kricketot 24–27 (10%), Patrat 24–27 (10%), Morelull 24–27 (10%), Snubbull 24–27 (10%) |
| Surf (from Badge 7) | Psyduck 29 (40%), Buizel 29 (25%), Marill 29 (20%), Floatzel 29 (10%), Golduck 29 (5%) |
| Old Rod | Goldeen 24–27 (60%), Poliwag 24–27 (35%), Tympole 24–27 (5%) |
| Good Rod (Ebbmouth, Ch4) | Goldeen 29 (40%), Basculin 29 (25%), Chewtle 29 (20%), Poliwag 29 (10%), Barboach 29 (5%) |
| Super Rod (Rimeholt, Ch11) | Seaking 29 (30%), Whiscash 29 (30%), Drednaw 29 (20%), Gyarados 29 (10%), Basculin 29 (10%) |
| **After Badge 2** (added) | Deerling 17–20 (rare, +4), Hoppip 17–20 (rare, +3); night: Misdreavus 17–20 (rare, +3) |
| **After Badge 3** (added) | Tauros 21–24 (rare, +3), Girafarig 21–24 (rare, +3) |
| **After Badge 4** (added) | Bouffalant 25–28 (rare, +3), Riolu 25–28 (rare, +1) |

- **Items:** Super Potion (118,27) · Fiddle Bow (4,34) · Great Ball (70,52)
- **Hidden items:** Great Ball (under the bridge, 26,59) · Rare Bone (the Ha-ha, 86,3)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Picnicker Edie**: Oddish 22, Budew 22, Smoliv 25
    - **Picnicker Bryony**: Flabébé 19, Cottonee 22, Sunkern 22
    - **Fisherman Hale**: Magikarp 19, Goldeen 22, Tympole 22
    - **Twins Bel & Bea** (double): Mankey 22, Pancham 22
    - **Youngster Corin**: Sentret 19, Bidoof 22, Doduo 25

*Thistledown Manor (546) & Attic (547):*
| Method | Pokémon (levels, rate) |
|---|---|
| Cave | Shuppet 23–26 (20%), Greavard 23–26 (18%), Phantump 23–26 (15%), Duskull 24–27 (15%), Sinistea 24–27 (12%), Gastly 23–26 (12%), Misdreavus 24–27 (8%) |
| **After Badge 2** (added) | Litwick 17–20 (rare, +3) |
| **After Badge 3** (added) | Honedge 21–24 (rare, +3) |
| **After Badge 4** (added) | Drifloon 25–28 (rare, +2) |

- **Items:** Cleanse Tag (16,35)
- **Hidden items:** none
- **Items:** Revive (19,5)
- **Hidden items:** none
- **Gifts:** Spell Tag & Sinistea Lv 14 (Lady Thistledown on bowing out).
- **Trainers:** none on the map

#### Gossamer Wood (524) and Briarwick (120–126)

- **Field:** Silkwood (`:SILKWOOD`). Briarwick interiors: PC (121), Mart (122), Weavers' Guildhall (123), Treetop House (124), Cutter's House (125), Briarwick Lantern House (126).

*Gossamer Wood (524):*
| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Caterpie 25–27 (12%), Weedle 25–27 (12%), Scatterbug 25–27 (10%), Wurmple 25–27 (10%), Blipbug 25–28 (8%), Sewaddle 26–28 (8%), Cutiefly 26–28 (8%), Shroomish 26–28 (8%), Petilil 26–28 (8%), Seedot 26–28 (5%), Budew 26–28 (4%), Grubbin 26–28 (4%), Sizzlipede 26–28 (3%) |
| Grass (night) | Spinarak 25–28 (15%), Venonat 26–28 (15%), Tarountula 25–27 (12%), Hoothoot 26–28 (10%), Morelull 26–28 (10%), Foongus 26–28 (10%), Kricketot 25–27 (10%), Oddish 26–28 (10%), Phantump 27–28 (5%), Sizzlipede 26–28 (3%) |
| Headbutt (low trees) | Pineco 26–28 (40%), Burmy 26–28 (30%), Karrablast 26–28 (15%), Shelmet 26–28 (15%) |
| Headbutt (high trees) | Combee 26–28 (45%), Pineco 26–28 (33%), Burmy 26–28 (16%), Heracross 27–28 (3%), Pinsir 27–28 (3%) |
| **After Badge 2** (added) | Joltik 17–20 (rare, +4), Venipede 17–20 (rare, +3) |
| **After Badge 3** (added) | Scyther 21–24 (rare, +3), Surskit 21–24 (rare, +3) |
| **After Badge 4** (added) | Bramblin 25–28 (rare, +3), Larvesta 25–28 (rare, +2) |
| **Act IV on** (Bleed-spread table, v1) | Galvantula, Leavanny, Vikavolt, Centiskorch, Ribombee, Orbeetle, Lokix, Spidops (Lv 29) |

- **Items:** Miracle Seed (78,14) · Repel (8,82) · Potion (74,50) · Ether (33,36)
- **Hidden items:** Net Ball ×2 (18,12)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Twins Mo & Jo** (double): Karrablast 25, Shelmet 25
    - **Bug Catcher Tobin**: Spewpa 22, Spinarak 25, Venonat 28
    - **Bug Catcher Reed**: Dottler 22, Grubbin 25
    - **Aroma Lady Petra**: Cutiefly 22, Petilil 25, Budew 25
    - **Camper Bram**: Nuzleaf 22, Shroomish 25, Sizzlipede 28

*Briarwick (120):*

- **Items:** none on the map
- **Hidden items:** X Attack (rope bridge, 28,21) · Tiny Mushroom (dye vats, 14,38)
- **Gifts:** Bark Mask (Thistle) · Dusk Petal (shrine, post-badge) · Silk Scarf (*Sixteen Sleeves*) · Ledger Key & Big Root (*The Locked Ledger*) · Mother Loom's Shuttle (Tamsin) · HM01 Cut (Cutter, 125).

#### Loomhouse Gym (130, 131, 132, 134)

- **Field:** Silkwood (`:SILKWOOD`).
- **Items:** Potion (17,7)
- **Hidden items:** none
- **Items:** Silver Powder (11,5)
- **Hidden items:** none
- **Granny's Knot (134):** chest holds **Telluric Seed ×2** and **Silk Scarf**.
- **Gym Trainers:**
- **Gentleman Bram**: Kakuna 19, Venonat 22, Sewaddle 25 *(map 131)*
- **Bug Catcher Nell**: Silcoon 19, Sewaddle 19, Spinarak 22 *(map 131)*
- **Lass Orla**: Cascoon 19, Ledyba 19, Vivillon 22 *(map 131)*
- **Bug Catcher Hollis**: Spidops 31, Spinarak 31 *(map 132)*
- **Pokémon Ranger Ash**: Dottler 31, Beautifly 32 *(map 132)*

#### Gossamer Deepwood (525) and Cocoonfall Hollow (548)

- **Deepwood Puzzle (D2, 2/10):** touch post **α** (25,7) then **β** (33,9) to flip cocoons 1 & 3 and open the island (Silver Powder + TM19).
- **Cocoonfall Hollow Puzzle (D3, 2/10):** bridges a (TM81 house) and b (Bleed Shard house) start taut — loot both first, then pull an anchor to tighten bridge c to the Matriarch's nest.

*Gossamer Deepwood (525):*
| Method | Pokémon (levels, rate) |
|---|---|
| Grass | Yanma 29–31 (12%), Ledyba 29–31 (12%), Deerling 29–31 (12%), Paras 29–31 (12%), Kricketot 29–31 (11%), Rellor 29–31 (11%), Skiddo 29–31 (11%), Scyther 30–32 (5%), Pinsir 30–32 (5%), Eevee 29–31 (5%), Nincada 29–31 (4%) |
| Surf (from Badge 7) | Surskit 34 (40%), Lotad 34 (30%), Lombre 34 (20%), Masquerain 34 (10%) |
| Old Rod | Poliwag 28–32 (50%), Goldeen 28–32 (35%), Surskit 28–32 (15%) |
| Good Rod (Ebbmouth, Ch4) | Poliwag 30–34 (40%), Goldeen 30–34 (30%), Basculin 30–34 (20%), Lotad 30–34 (10%) |
| Super Rod (Rimeholt, Ch11) | Poliwhirl 34 (30%), Seaking 34 (30%), Basculin 34 (25%), Lombre 34 (15%) |
| **After Badge 3** (added) | Tangela 21–24 (rare, +3), Fomantis 21–24 (rare, +3) |
| **After Badge 4** (added) | Phantump 25–28 (rare, +3), Shiinotic 25–28 (rare, +2) |

- **Items:** Silver Powder (35,5) · Star Glove (3,5) · Ether (16,6) · TM19 Giga Drain (31,2)
- **Hidden items:** Super Potion (40,31) · Tiny Mushroom (fern bank, 5,29)
- **Gifts:** Silver Powder & Bright Powder (Shelly, 15,26); glassed Masquerain (Lv 14) at the dew-pond.
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Bug Catcher Linden**: Nincada 30, Ledian 30, Rellor 31
    - **Poké Maniac Ferris**: Paras 30, Nincada 30, Yanma 31
    - **Pokémon Ranger Sorrel**: Deerling 30, Skiddo 31

*Cocoonfall Hollow (548):*
| Method | Pokémon (levels, rate) |
|---|---|
| Grass | Dewpider 29–32 (13%), Snom 29–32 (12%), Volbeat 29–32 (10%), Illumise 29–32 (10%), Skorupi 29–32 (10%), Rellor 29–32 (10%), Nymble 29–32 (10%), Durant 30–32 (8%), Shuckle 30–32 (6%), Joltik 29–32 (5%), Nincada 29–32 (4%), Larvesta 31–32 (2%) |
| **After Badge 3** (added) | Bergmite 21–24 (rare, +3), Carbink 21–24 (rare, +2) |
| **After Badge 4** (added) | Cryogonal 25–28 (rare, +3), Charjabug 25–28 (rare, +2) |

- **Items:** TM81 X-Scissor (25,6)
- **Hidden items:** none

### Key battles

**Pallbearer Thistle** (`HOLLOW_THISTLE`, Briarwick pylon at night, `:SILKWOOD`, can't flee)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Dustox | 28 | Oran Berry | Shield Dust | Gust, Struggle Bug, Poison Powder, Confusion |
| Foongus | 31 | Oran Berry | Effect Spore | Mega Drain, Stun Spore, Growth, Astonish |
| Phantump "Lowmarsh" | 34 | Sitrus Berry | Natural Cure | Branch Poke, Astonish, Leech Seed, Will-O-Wisp |

*Bag: Super Potion; IV 12.*

- **Hard:** Dustox 28 @Oran Berry, Whirlipede 31 @Oran Berry, Foongus 31 @Oran Berry, Phantump 34 @Sitrus Berry
- **Casual:** Dustox 24 @Oran Berry, Phantump 28 @Sitrus Berry

*Tip:* `:SILKWOOD` boosts Bug ×1.5, Grass ×1.2 and Fire ×1.2. Flying and Fire slice straight through Dustox, Foongus and Phantump.

**Gym 3 — Warden Tamsin Loom** (Bug, `:SILKWOOD`, **Double Battle**, **Cap 35**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Masquerain | 33 | Sitrus Berry | Intimidate | Air Cutter, Struggle Bug, Bubble Beam, Quiver Dance |
| Araquanid | 33 | Mystic Water | Water Bubble | Liquidation, Bug Bite, Bite, Aqua Ring |
| Crustle | 34 | Hard Stone | Sturdy | Rock Slide, X-Scissor, Stealth Rock, Protect |
| Ribombee | 34 | Sitrus Berry | Shield Dust | Pollen Puff, Dazzling Gleam, Stun Spore, Calm Mind |
| Lokix | 34 | Silver Powder | Swarm | Lunge, Assurance, Low Kick, U-turn |
| Leavanny "Bobbin" | 35 | Telluric Seed | Chlorophyll | Seed Bomb, X-Scissor, Swords Dance, Protect |

*Bag: Super Potion, Super Potion; IV 18/20.*

- **Hard:** Masquerain 33 @Focus Sash, Araquanid 34 @Sitrus Berry, Crustle 34 @Sitrus Berry, Lokix 34 @Silver Powder, Ribombee 35 @Sitrus Berry, Leavanny 35 @Telluric Seed
- **Casual:** Masquerain 30, Crustle 31, Ribombee 31, Leavanny 32 @Oran Berry

*Field note:* `:SILKWOOD` boosts Bug ×1.5, Grass ×1.2 and Fire ×1.2; Electroweb is ×1.5 and never misses, and Surskit's **Rain Dance** makes Electric attacks ride the wet silk for extra punch. Three Fire moves burn Silkwood into Wildfire (which rain douses).
*Tip:* Focus down **Joltik** first before it spams sure-hit Electroweb, and watch **Dwebble**'s Rock moves against Fire/Flying partners. **Ribombee** adds fast Fairy/Bug pressure alongside **Swadloon "Bobbin"** (`@Telluric Seed`). Rock and Fire spread moves (`Rock Slide`, `Flame Burst`, `Heat Wave`, `Incinerate`) clean house.

**Boss — The Glass Matriarch** (Galvantula, multi-bar, `:BLEED`, Cocoonfall Hollow 548)

- **Standard:** Lv 20, 2 bars (`Electroweb / Bug Bite / String Shot / Screech`); **Hard:** Lv 22, 3 bars (`Bug Buzz / Sticky Web / Thunder Wave`); **Casual:** Lv 18, 2 bars.
- **Bar Break:** raises Defense +1 and shifts `:BLEED` into `:SILKWOOD` for 3 rounds (sure-hit ×1.5 Electroweb). Pivot to a Ground type or Fire/Rock wall across those three turns.

**Optional Cameo — Shelly (Reborn)** (`FESTIVAL_SHELLY` v1, **Double Battle**, `:SILKWOOD`, Gossamer Deepwood dew-pond, `S181`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Masquerain | 33 | Sitrus Berry | Intimidate | Struggle Bug, Bubble Beam, Air Cutter, Sticky Web |
| Joltik | 33 | Eviolite | Compound Eyes | Electroweb, Bug Buzz, Discharge, Thunder Wave |
| Larvesta | 34 | Eviolite | Flame Body | Flame Charge, Struggle Bug, Leech Life, Will-O-Wisp |
| Scyther | 35 | Eviolite | Technician | Wing Attack, Bug Bite, Quick Attack, Swords Dance |

*Bag: Super Potion, Super Potion; IV 20/22.*

- **Hard:** Masquerain 34 @Focus Sash, Joltik 34 @Eviolite, Larvesta 35 @Eviolite, Scyther 35 @Eviolite
- **Casual:** Masquerain 30 @Oran Berry, Joltik 31 @Oran Berry, Scyther 32 @Sitrus Berry

*Tip:* Rock spread moves punish Masquerain, Larvesta and Scyther together (Larvesta resists Fire, so Rock is cleaner).

### Side quests

- **Three Loyal, Three Knots** (`EL_THREE_KNOTS`, The Quiet Way · Rec. Lv 16). Mother Aldreth, the Briarwick Lantern House (120). Unlock: Badges ≥ 1. A pilgrimage: re-tie the silk knots at the three wayshrines of the Loyal Three, and answer what each shrine asks. Reward: Magical Seed ×2; +3 pts.
- **The Horn and the Pincer** (`EL_HORN_AND_PINCER`, The Quiet Way · Rec. Lv 19). the lantern rope (no one signed it), the sap tree on the old trail, Gossamer Wood (524). Unlock: Badges ≥ 2. Two great Bug Pokémon are fighting over the sap tree on the old trail. The trail has been blocked for a week. Reward: Honey ×2; +2 pts.
- **The Silkthief** (`EL_SILKTHIEF`, The Quiet Way · Rec. Lv 20). Hett, the Weavers' Guildhall (123). Unlock: Badges ≥ 2. Somebody is stealing finished silk straight off the drying racks at night. Hett has a theory, and it has eight legs. Reward: ₽800; guardian: Silver Powder, RES+1; +3 pts.
- **The Moss Hymn** (`EL_OCTAVE_MOSS`, The Quiet Way · Rec. Lv 18). Lyra of the Octave, under the Lantern House tree, Briarwick; the moss-stone in Gossamer Wood (524) (120). Unlock: Badges ≥ 1. A singer of the Octave has been singing to her Eevee for three days. It will not come down from the moss-stone in Gossamer Wood. Reward: ₽800, Big Root; +3 pts.
- **The Note Under the Glass** (`EL_MATRIARCH_HUM`, The Quiet Way · Rec. Lv 23). Mother Aldreth, the Briarwick Lantern House (126). Unlock: S107 CH2_MATRIARCH_DONE. Since the Glass Matriarch fell, Mother Aldreth's lantern-loom hums at night. One note, from the direction of Cocoonfall Hollow. Reward: Exp. Candy M ×2; +3 pts.
- **Someone Apologising to Bugs** (`EL_SHELLY`, The Quiet Way · Rec. Lv 21). Mother Aldreth, the Briarwick Lantern House (120). Unlock: Badges ≥ 2. A stranger with pink hair is lost in the Gossamer Deepwood, apologising to the Bug Pokemon. The spirits of the wood are uneasy. Reward: +3 pts.
- **The Moth's Weight** (`CB_TAMSIN_1`, The Quiet Way · Rec. Lv 32). Warden Tamsin, Briarwick (120). Unlock: Badges ≥ 2. Help Warden Tamsin sort her grandmother's heirloom loom patterns without tearing the silk. Reward: Silk Scarf; +2 pts.
- **Frost-Dew Cluster** (`PD_SNOM_FROSTLOOM`, The Quiet Way · Rec. Lv 30). Woodland Forager, Gossamer Wood (524). Unlock: Badges ≥ 2. Rescue a shivering Snom cluster feeding on crystalline frost-dew at the edge of the Glasswood. Reward: Never-Melt Ice, Snom Lv 26 (Ice Scales); +2 pts.

- **Sixteen Sleeves** (town errand): bring three Tiny Mushrooms for a **Silk Scarf**.
- **The Locked Ledger** (town errand, Hett): find the Ledger Key on Mother Loom's first loom in Gym Lobby 130 (6,7) for **₽2,000** and **Big Root** (opens extra lines in Tamsin's confession).
- **The Eevee Octave (Singer 1/8 — Lyra, `EL_OCTAVE_MOSS`):** duel in Gossamer Wood: Skiddo 25 @Oran Berry, Leafeon 28 @Oran Berry.

**Event Pokémon this chapter:**

- **Heracross** Lv 19 (Moxie): battle, The sap tree on the old trail, Gossamer Wood (after Badge 2).
- **Pinsir** Lv 19 (Moxie): battle, The sap tree on the old trail, Gossamer Wood (after Badge 2).
- **Spidops "Silkthief"** Lv 20 (Stakeout): boss, Gossamer Deepwood, the moth nests (Cut, after Tamsin's badge).
- **Joltik** Lv 22 (Compound Eyes): gift, Cocoonfall Hollow, the Matriarch's glass cocoons (after Badge 3).
- **Snom** Lv 26 (Ice Scales): gift, Gossamer Wood.

### Gym 3 — Loomhouse Canopy (Tamsin Loom)

- **Puzzle (3/10, web trampolines):** taut silver webs launch you 3 tiles forward; sagging yellow sticky webs stop you; falling drops harmlessly into Tamsin's safety net.
  - *Teach:* bounce up to ledge 1, then chain two taut webs to ledge 2 (Lass Orla).
  - *Twist:* bounce onto sticky web → step sideways onto taut web → land on next sticky web → climb to ledge 3.
  - *Combine:* **spark both Joltik once each** → Web A taut (up), Web B sticky (stop), Web C taut (across) straight to Tamsin's platform!

- **Mastery (Upper Lofts 132 & Granny's Knot 134):** Pull α → ride s1 to P3 → pull brass wire → ride s3 to P4 → pull γ → ride s4 to P2 → ride s2 to P5 → bridge to P6. On 134, press treadles **P1, P4, P5** (any order) for **Telluric Seed ×2** and **Silk Scarf**.
- **Badge / Seal:** **Loom Seal / Weft Badge (Badge 3)**. **TM89 U-turn.**
- **Level cap after:** **40**.
- **Field move unlocked:** **Cut (HM01)** from the Cutter's House (125), usable immediately with 3 badges!

---

## Chapter 4 — "The Two-Way Tide"

*Maps: Spinners' Rise (566), Frostwick Pass (577), Frostwick (570–576), Rimewood Path (578), Wolfsrime (579), Rimewood (562) & Glade (563), Gullcry Cliffs (561) & Caves (564, 565), Ebbmouth (160–168), Tidelock Gym (170–175). Side road: Frostflat Causeway (560) & The Rehearsal (568). Script: `story/23_SCRIPT_CH4.md`. **Gym 4 (Cap 40 → 44).** Traveling crew: **PC + Juno + Tamsin**.*

### Key events

- **The Night the Ebb Stopped & Wenlow's Act I Debut.** Meridian's night export draw kills the River Ebb dead for an hour; a masked Hollow cell sabotages the intake to restart it recklessly while young Pella's punt drifts toward the Guild Mill race (where the Reyes siblings' father drowned in AF 297). Hauling the race gate down unmasks **Teo Reyes**, Marisol's little brother, right in front of a Meridian guard (⚑ `:ch4_teo`). On Ebbmouth's docks you also befriend young apothecary **Wenlow** (`CB_WENLOW_DOCKS`), anchoring his arc long before Act IV!
- **Professor Larch's Confession.** Over the Ebbmouth tide tables, Larch proves Meridian's draw causes the stutters and the Hollow's reckless sabotage brought the water surging back — and admits aloud: *"It's my design. I lit up this whole region, you know. Eleven cities on my design."*

### Order of events

1. **Spinners' Rise (566).** Optional **Ram Race** (finish within 73 steps for a **Quick Claw**); Shearing Cave holds Soft Sand.
2. **Frostwick Pass (577, `:SNOWY_MOUNTAIN`).** Gust lanes and the **Handfast Arch** border crossing. With Rock Smash (2+ badges), grab the hidden **Icium Z** in the avalanche gully (69,57) — it hums and waits until Ring-Day.
3. **Frostwick (570–576).** Border House scanner reads `NULL`; Two Hearths inn (573) hosts Tally quests; Rime-silk Loft (574) holds a **Silk Scarf**. *Optional side road:* unhook the customs chain down **Frostflat Causeway (560)** to **The Rehearsal (568)** (frame-step puzzle: TM10 Work Up, Bleed Shard #3, Imposter **Ditto**) and Saltmere's Legion barge (*The Little Crucible*).
4. **Rimewood Path (578), Wolfsrime (579), Rimewood (562) & Glade (563).** Lantern Birch gifts **Never-Melt Ice**; blue blaze leads to a wild **Stantler** (Lv 19). Rimewood Frost Loom puzzle: **pull left, then right** for Snowball ×2. Glade ice slide from (6,8): **U R U L D R D L U** for **Never-Melt Ice**.
5. **Gullcry Cliffs (561) & Gullcry Caves (564/565).** Bypass the landslide through **Gullcry Caves (D6, tide toggles every 24 steps; 19-step sandbar shortcut)**. Explore newly built **B1F (565)** for sea-arch pickups.
6. **K2 — Kestrel Vane** in the tor gap on Gullcry Cliffs (`561`, `:MOUNTAIN`, `S111`). *(Win cleanly to keep your K1–K7 win streak alive for Act V's Secret Gauntlet!)* Afterwards, ⚑ **`:ch4_kestrel_mourner`**: *kind* (`KESTREL+1`, leaves a note at chapter close) / *blunt* (`KESTREL-2`) / *silent*.
7. **Ebbmouth (160–168).** River Ebb stalls for forty seconds (`V108 = 1`). Grab the **Good Rod** at the Anglers' Guild (163). Befriend **Wenlow** on the docks (`CB_WENLOW_DOCKS`, receiving his dented bandage tin story thread). Catch Kestrel's eel-barrel comedy scene (**"He Followed You Here"**) with **Marisol Reyes**, then attend the **Strike Vote** on Mill Quay (167) where **Teo** heckles his sister.
8. **The Night the Ebb Stopped (160):** The river stalls completely; Pella's punt drifts toward the Guild Mill race. Defeat the Hollow towpath pair and **Teo Reyes** (`HOLLOW_TEO`), haul the gate chain together, and face the Meridian guard. ⚑ **`:ch4_teo`**: *report* (`MERIDIAN+2 HOLLOW-2 MARISOL-4`, Teo hunted; silently arms **Ruin Seed 2 `:RUIN_SEED_EBBMOUTH`**!) / *keep_secret* (`MARISOL+2 HOLLOW+1`) / *confront* (`MARISOL+3`). Check **Reyes House (164)** & **Reyes Cellar (166)** that night.
9. **Morning After & Gym 4 — Tidelock Gym (170–175):** Beat **Warden Marisol Reyes** (`:WATER_SURFACE`, Singles, **Cap 40**). Win the **Tide Seal / Tideturn Badge (Badge 4)**, **TM03 Water Pulse**, and **Level Cap 40 → 44** (carrying through Chapter 5 and into Ch6!).
10. **Larch's Tide-Table Confession (PC 161):** Larch admits she was Meridian's Chief Engineer and designed the Lattice. Hesper Vane's unsigned note waits at Gale Post (*"Stay away from my grandson."*). East towpath gate opens onto the Lock Road (`V102 = 5`).

### Areas

*Spinners' Rise (566):* Meadow (`:MEADOW`)
| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Wooloo 27–30 (18%), Skiddo 27–30 (15%), Deerling 27–30 (14%), Sewaddle 27–30 (12%), Swablu 27–30 (10%), Flabébé 27–30 (8%), Snom 28–30 (6%), Tauros 29–31 (5%), Mareep 27–30 (4%), Nincada 27–30 (4%), Swinub 28–30 (4%) |
| Grass (night) | Hoothoot 27–30 (20%), Spinarak 27–30 (18%), Wooloo 27–30 (12%), Kricketot 27–30 (10%), Snom 28–30 (10%), Sewaddle 27–30 (8%), Noctowl 32–33 (5%), Kricketune 28–30 (5%), Mareep 27–30 (4%), Nincada 27–30 (4%), Swinub 28–30 (4%) |
| **After Badge 3** (added) | Ponyta 21–24 (rare, +3), Hoppip 21–24 (rare, +3) |
| **After Badge 4** (added) | Dubwool 25–28 (rare, +3), Miltank 25–28 (rare, +2) |

- **Items:** Soft Sand (15,61) · Spinner's Spool (60,91) · Super Potion (24,40) · Repel (70,20)
- **Hidden items:** Stardust (hill fort, 36,10)

*Frostwick Pass (577):* Snowy Mountain (`:SNOWY_MOUNTAIN`)
| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Snorunt 28–31 (16%), Snom 28–31 (14%), Cubchoo 28–32 (14%), Deerling 28–32 (12%), Delibird 28–32 (10%), Vanillite 28–32 (10%), Bergmite 28–32 (10%), Stantler 30–32 (6%), Teddiursa 28–32 (4%), Swinub 28–32 (4%) |
| Grass (night) | Snorunt 28–31 (18%), Smoochum 28–32 (14%), Cubchoo 28–32 (14%), Snom 28–31 (14%), Hoothoot 28–32 (12%), Vanillite 28–32 (10%), Spinarak 28–31 (8%), Delibird 28–32 (6%), Swinub 28–32 (4%) |
| **After Badge 3** (added) | Sneasel 21–24 (rare, +3), Absol 21–24 (rare, +2) |
| **After Badge 4** (added) | Bouffalant 25–28 (rare, +3), Cetoddle 25–28 (rare, +2) |

- **Items:** Soothe Bell (59,20) · Ice Heal (8,56) · Super Potion (64,45)
- **Hidden items:** Never-Melt Ice (tarn, 47,28)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Twins Kari & Kaia** (double): Swinub 25, Snom 28
    - **Pokémon Ranger Liv**: Deerling 28, Cubchoo 28
    - **Camper Eirik**: Snorunt 28, Swinub 30
    - **Black Belt Hrodgar**: Cubchoo 30, Snorunt 30, Stantler 31

*Frostwick (570) & Rime-silk Loft (574):* Snowy Mountain (`:SNOWY_MOUNTAIN`)
| Method | Pokémon (levels, rate) |
|---|---|
| Old Rod | Magikarp 27–32 (50%), Goldeen 27–32 (30%), Basculin 27–32 (20%) |
| Good Rod (Ebbmouth, Ch4) | Goldeen 32–34 (35%), Arrokuda 32–34 (30%), Spheal 32–34 (30%), Barboach 32–34 (5%) |
| Super Rod (Rimeholt, Ch11) | Seaking 34 (30%), Barraskewda 34 (25%), Whiscash 34 (25%), Sealeo 34 (20%) |
| **After Badge 3** (added) | Good Rod: Feebas 21–24 (rare, +3) |
| **After Badge 4** (added) | Good Rod: Veluza 25–28 (rare, +2) |

- **Items:** none on the map
- **Hidden items:** Snowball (40,41) · Never-Melt Ice (22,10)
- **Items:** Silk Scarf (11,10)
- **Hidden items:** none

*Frostflat Causeway (560) & The Rehearsal (568):*
| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Glameow 27–30 (12%), Snorunt 27–30 (10%), Spheal 27–30 (10%), Skitty 27–30 (8%), Spinda 27–30 (8%), Dunsparce 27–30 (8%), Cetoddle 27–30 (8%), Wiglett 27–30 (8%), Snom 27–30 (6%), Delibird 28–31 (6%), Tauros 28–31 (5%), Miltank 28–31 (5%), Swinub 27–30 (4%), Kangaskhan 29–31 (2%) |
| Grass (night) | Snorunt 27–30 (15%), Spheal 27–30 (10%), Glameow 27–30 (10%), Spinda 27–30 (10%), Snom 27–30 (10%), Hoothoot 27–30 (10%), Smoochum 27–30 (10%), Cetoddle 27–30 (10%), Dunsparce 27–30 (10%), Wiglett 27–30 (5%) |
| **After Badge 3** (added) | Eiscue 21–24 (rare, +3), Sneasel 21–24 (rare, +3) |
| **After Badge 4** (added) | Bouffalant 25–28 (rare, +3), Absol 25–28 (rare, +2) |

- **Items:** Super Potion (56,6) · Ice Heal (3,8) · Heal Powder (45,23)
- **Hidden items:** Soft Sand (56,23)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Picnicker Sela**: Skitty 22, Phanpy 25
    - **Hiker Halvor**: Nacli 30, Swinub 31
    - **Lass Tilde**: Swinub 22, Snom 25
    - **Sailor Haakon**: Spheal 25, Cetoddle 28
    - **Bird Keeper Ailsa**: Wingull 25, Delibird 28

| Method | Pokémon (levels, rate) |
|---|---|
| Grass | Ditto 30–33 (12%), Kecleon 30–33 (10%), Smeargle 30–33 (10%), Zorua 30–33 (10%), Minccino 30–33 (10%), Audino 30–33 (10%), Mime Jr. 30–33 (8%), Porygon 31–33 (5%), Furfrou 31–33 (5%), Indeedee 31–33 (5%), Castform 31–33 (5%), Girafarig 31–33 (5%), Tandemaus 30–33 (5%) |
| **After Badge 3** (added) | Impidimp 21–24 (rare, +3) |
| **After Badge 4** (added) | Mimikyu 25–28 (rare, +2) |

- **Items:** TM10 Work Up (31,9)
- **Hidden items:** Stardust (salt flat, 29,4)

*Rimewood Path (578) & Wolfsrime (579):*
| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Snover 28–32 (16%), Cubchoo 28–32 (14%), Teddiursa 28–32 (12%), Deerling 28–32 (12%), Buneary 28–32 (12%), Vanillite 28–32 (10%), Snom 28–31 (8%), Sewaddle 28–31 (6%), Spinarak 28–31 (6%), Swinub 28–32 (4%) |
| Grass (night) | Snorunt 28–32 (18%), Morelull 28–32 (14%), Cubchoo 28–32 (12%), Teddiursa 28–32 (12%), Spinarak 28–31 (12%), Snover 28–32 (10%), Hoothoot 28–32 (10%), Buneary 28–32 (5%), Swinub 28–32 (4%), Sneasel 30–32 (3%) |
| **After Badge 3** (added) | Smoochum 21–24 (rare, +3), Delibird 21–24 (rare, +3) |
| **After Badge 4** (added) | Cryogonal 25–28 (rare, +2), Stantler 25–28 (rare, +2) |

- **Items:** Silk Scarf (70,35) · Revive (17,50) · Ice Heal (70,2) · Charcoal (10,52) · Super Potion (66,73)
- **Hidden items:** Never-Melt Ice (birch hollow, 20,27) · Pearl (fall pool, 3,49)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Hiker Ottar**: Teddiursa 28, Swinub 28
    - **Pokémon Ranger Ketil**: Buneary 30, Cubchoo 30
    - **Camper Brand**: Snover 30, Vanillite 30, Carkol 30
    - **Picnicker Hild**: Combee 30, Teddiursa 30, Deerling 31
    - **Cool Trainer Ragna**: Sneasel 31, Snover 31, Morelull 32

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Snover 28–32 (14%), Cubchoo 28–32 (14%), Deerling 28–32 (12%), Buneary 28–32 (12%), Snom 28–31 (12%), Hoothoot 28–32 (12%), Spinarak 28–31 (8%), Vanillite 28–32 (8%), Swinub 28–32 (4%), Teddiursa 28–32 (4%) |
| Grass (night) | Snorunt 28–32 (20%), Hoothoot 28–32 (18%), Cubchoo 28–32 (14%), Spinarak 28–31 (14%), Morelull 28–32 (12%), Teddiursa 28–32 (12%), Snom 28–31 (10%) |
| **After Badge 3** (added) | Sneasel 21–24 (rare, +3), Delibird 21–24 (rare, +3) |
| **After Badge 4** (added) | Stantler 25–28 (rare, +2), Bergmite 25–28 (rare, +2) |

- **Items:** Snowball (60,16) · Ether (18,48) · Super Potion (66,72)
- **Hidden items:** Big Mushroom (birch hollow, 28,24) · Tiny Mushroom (the den, 64,20)

*The Rimewood (562) & Rimewood Glade (563):*
| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Snover 28–32 (14%), Snom 28–31 (12%), Cubchoo 28–32 (8%), Bergmite 28–32 (8%), Vanillite 28–32 (8%), Deerling 28–32 (8%), Teddiursa 28–32 (8%), Delibird 28–32 (8%), Buneary 28–32 (7%), Tarountula 28–31 (6%), Smoochum 28–32 (6%), Swinub 28–32 (4%), Stantler 30–32 (3%) |
| Grass (night) | Snorunt 28–32 (15%), Snom 28–31 (15%), Snover 28–32 (10%), Cubchoo 28–32 (10%), Hoothoot 28–32 (10%), Spinarak 28–31 (10%), Teddiursa 28–32 (10%), Morelull 28–32 (10%), Sneasel 30–32 (5%), Stantler 30–32 (5%) |
| **After Badge 3** (added) | Absol 21–24 (rare, +2), Eiscue 21–24 (rare, +3) |
| **After Badge 4** (added) | Cryogonal 25–28 (rare, +3), Milcery 25–28 (rare, +2) |

- **Items:** Ice Heal (41,47) · Night-Watch Feather (8,34) · Ice Stone (26,33)
- **Hidden items:** TM07 Hail (37,7)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Bug Catcher Pell**: Snom 28, Tarountula 30
    - **Pokémon Ranger Orla**: Deerling 28, Snover 30, Stantler 31
    - **Hiker Ulf**: Teddiursa 28, Bergmite 30
    - **Camper Rook**: Cubchoo 28, Sneasel 30
    - **Twins Ana & Ida** (double): Morelull 30, Snorunt 30

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Snom 29–32 (18%), Smoochum 29–32 (12%), Vanillite 29–32 (10%), Snover 29–32 (10%), Spritzee 29–32 (8%), Flabébé 29–32 (8%), Cubchoo 29–32 (8%), Deerling 29–32 (8%), Joltik 29–32 (5%), Stantler 30–32 (5%), Eiscue 30–32 (5%), Cryogonal 32 (3%) |
| Grass (night) | Snom 29–32 (18%), Vanillite 29–32 (12%), Snover 29–32 (10%), Cubchoo 29–32 (10%), Smoochum 29–32 (10%), Spritzee 29–32 (8%), Deerling 29–32 (8%), Cryogonal 32 (6%), Stantler 30–32 (5%), Eiscue 30–32 (5%), Emolga 29–31 (5%), Joltik 29–32 (3%) |
| **After Badge 3** (added) | Milcery 21–24 (rare, +3) |
| **After Badge 4** (added) | Hatenna 25–28 (rare, +2) |

- **Items:** Never-Melt Ice (19,13)
- **Hidden items:** Revive (30,2)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Pokémon Ranger Sigurd**: Stantler 30, Cryogonal 31

*Gullcry Cliffs (561) & Gullcry Caves 1F (564) / B1F (565):*
| Method | Pokémon (levels, rate) |
|---|---|
| Grass | Wingull 28–31 (17%), Ducklett 28–31 (12%), Surskit 28–31 (10%), Azurill 28–31 (10%), Bergmite 28–31 (9%), Cramorant 29–32 (8%), Snorunt 28–31 (8%), Taillow 28–31 (8%), Oricorio 29–32 (8%), Chatot 29–32 (6%), Wooper 28–31 (4%) |
| Surf (from Badge 7) | Tentacool 34 (30%), Wingull 34 (30%), Ducklett 34 (20%), Cramorant 34 (10%), Swanna 34 (10%) |
| Old Rod | Magikarp 28–32 (50%), Finneon 28–32 (30%), Wishiwashi 28–32 (20%) |
| Good Rod (Ebbmouth, Ch4) | Staryu 30–34 (30%), Shellder 30–34 (25%), Clauncher 30–34 (25%), Carvanha 30–34 (20%) |
| Super Rod (Rimeholt, Ch11) | Staryu 34 (25%), Clawitzer 34 (25%), Corsola 34 (25%), Sharpedo 34 (15%), Relicanth 34 (10%) |
| **After Badge 3** (added) | Flamigo 21–24 (rare, +3), Wattrel 21–24 (rare, +3) |
| **After Badge 4** (added) | Pelipper 25–28 (rare, +3), Drampa 25–28 (rare, +2) |

- **Items:** Great Ball (5,120) · Mystic Water (52,52) · Ether (40,28)
- **Hidden items:** Never-Melt Ice (tor, 38,6) · Pearl (shingle, 48,116) · Ice Heal (slide toe, 34,84)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Bird Keeper Wren**: Taillow 25, Ducklett 28, Chatot 28
    - **Sailor Haldor**: Wingull 28, Spheal 30
    - **Cool Trainer Astrid**: Oricorio 30, Cramorant 30, Snorunt 30
    - **Fisherman Kjell**: Magikarp 25, Finneon 28, Wooper 28

| Method | Pokémon (levels, rate) |
|---|---|
| Cave | Zubat 28–32 (15%), Spheal 28–32 (12%), Krabby 28–32 (10%), Seel 28–32 (10%), Wimpod 28–32 (10%), Binacle 28–32 (10%), Slowpoke 28–32 (9%), Clobbopus 28–32 (8%), Corsola 28–32 (8%), Dewpider 28–32 (8%) |
| Surf (from Badge 7) | Tentacool 34 (40%), Seel 34 (30%), Spheal 34 (20%), Sealeo 34 (10%) |
| Old Rod | Magikarp 28–33 (60%), Tentacool 28–33 (40%) |
| Good Rod (Ebbmouth, Ch4) | Shellder 32–34 (35%), Clamperl 32–34 (30%), Corsola 32–34 (20%), Qwilfish 32–34 (15%) |
| Super Rod (Rimeholt, Ch11) | Clamperl 34 (30%), Qwilfish 34 (25%), Dewgong 34 (20%), Relicanth 34 (15%), Corsola 34 (10%) |
| **After Badge 3** (added) | Clauncher 21–24 (rare, +3), Eiscue 21–24 (rare, +3) |
| **After Badge 4** (added) | Relicanth 25–28 (rare, +2) |

- **Items:** Revive (44,17) · Big Pearl (27,17) · Potion (36,31) · Heart Scale (26,34)
- **Hidden items:** Pearl (27,33)
- **Trainers** (Standard; Hard +1 level, Casual −1):
    - **Hiker Torvald**: Binacle 30, Clobbopus 31

**Gullcry Caves B1F (565):**

- **Items:** TM55 Brine (3,26) · Shell Bell (28,26) · Floe Pearl (16,16) · Heart Scale (4,15)
- **Hidden items:** Pearl (Hidden Pearl, 24,26)

*Ebbmouth (160), Mill Quay (167) & Reyes Cellar (166):* Water Surface (`:WATER_SURFACE`)
| Method | Pokémon (levels, rate) |
|---|---|
| Surf (from Badge 7) | Psyduck 34 (25%), Tentacool 34 (25%), Buizel 34 (20%), Chewtle 34 (15%), Wooper 34 (10%), Drednaw 34 (5%) |
| Old Rod | Magikarp 29–34 (60%), Goldeen 29–34 (25%), Finneon 29–34 (15%) |
| Good Rod (Ebbmouth, Ch4) | Basculin 32–34 (35%), Corphish 32–34 (30%), Arrokuda 32–34 (30%), Barboach 32–34 (5%) |
| Super Rod (Rimeholt, Ch11) | Whiscash 34 (25%), Crawdaunt 34 (25%), Barraskewda 34 (25%), Gyarados 34 (10%), Seaking 34 (10%), Feebas 34 (5%) |
| **After Badge 4** (added) | Good Rod: Corsola 25–28 (rare, +3), Feebas 25–28 (rare, +2) |

- **Items:** Fresh Water (6,48)
- **Hidden items:** Net Ball (57,43)
- **Items:** Super Potion (37,28)
- **Hidden items:** Heart Scale (2,17)
**Reyes Cellar (Hollow cell) (166):**

- **Items:** Net Ball (3,9)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hollow Acolyte Bereaved**: Croagunk 32, Basculin 34
    - **Hollow Acolyte Bereaved**: Stunky 32, Buizel 34

### Key battles

**K2 — Kestrel Vane, Gullcry Cliffs** (`:MOUNTAIN`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 35 | Telluric Seed | Intimidate | Close Combat, Aerial Ace, Quick Attack, Endeavor |
| Krokorok | 35 | Soft Sand | Moxie | Crunch, Dig, Rock Tomb, Hone Claws |
| Doublade | 36 | Eviolite | No Guard | Iron Head, Shadow Sneak, Aerial Ace, Swords Dance |
| Kirlia | 36 | Sitrus Berry | Trace | Psychic, Draining Kiss, Calm Mind, Magical Leaf |
| **Starter**† | 38 | Sitrus Berry | Blaze | (regenerated for the swapped species) |

*Bag: Super Potion, Super Potion; IV 22/24.*

- **Hard:** Staraptor 37 @Telluric Seed, Krokorok 36 @Soft Sand, Scyther 37 @Eviolite, Doublade 37 @Eviolite, Starter 39 @Expert Belt
- **Casual:** Krokorok 33 @Oran Berry, Doublade 34 @Sitrus Berry, Starter 36 @Sitrus Berry

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* `:MOUNTAIN` boosts Rock ×1.5 and Flying ×1.2. **Honedge "Morwen"** (No Guard) is immune to Normal/Fighting — answer it with Fire, Ground, Ghost or Dark, and don't let **Sandile** snowball Moxie.

**Teo Reyes** (`HOLLOW_TEO`, Ebbmouth Guild Mill race, `:WATER_SURFACE`, can't flee)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Carvanha | 30 | Oran Berry | Rough Skin | Aqua Jet, Bite, Poison Fang, Scary Face |
| Arrokuda | 31 | Oran Berry | Swift Swim | Aqua Jet, Bite, Fury Attack, Agility |
| Chewtle "Snapper" | 32 | Sitrus Berry | Swift Swim | Bite, Headbutt, Water Gun, Protect |

*Bag: Super Potion; IV 12.*

- **Hard:** Carvanha 30 @Focus Sash, Basculin 31 @Sitrus Berry, Arrokuda 31 @Mystic Water, Chewtle 32 @Eviolite
- **Casual:** Arrokuda 28 @Oran Berry, Chewtle 30 @Sitrus Berry

*Tip:* `:WATER_SURFACE` activates **Swift Swim** automatically for Arrokuda and Chewtle and boosts Water ×1.5. Bring Grass or Electric (careful of Carvanha's Rough Skin on contact).

**Gym 4 — Warden Marisol Reyes** (Water, `:WATER_SURFACE`, Singles, **Cap 40**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Pelipper | 38 | Damp Rock | Drizzle | Water Pulse, Air Slash, Roost, Tailwind |
| Lanturn | 38 | Sitrus Berry | Volt Absorb | Water Pulse, Discharge, Confuse Ray, Stockpile |
| Gastrodon | 39 | Leftovers | Storm Drain | Muddy Water, Earth Power, Recover, Yawn |
| Floatzel | 39 | Mystic Water | Swift Swim | Aqua Jet, Liquidation, Ice Punch, Crunch |
| Crawdaunt | 39 | Sitrus Berry | Adaptability | Liquidation, Knock Off, Aqua Jet, Swords Dance |
| Gyarados "Lucky" | 40 | Elemental Seed | Intimidate | Waterfall, Crunch, Ice Fang, Dragon Dance |

*Bag: Super Potion, Super Potion; IV 24/28.*

- **Hard:** Pelipper 38 @Damp Rock, Lanturn 39 @Leftovers, Gastrodon 39 @Sitrus Berry, Floatzel 39 @Mystic Water, Crawdaunt 40 @Focus Sash, Gyarados 40 @Elemental Seed
- **Casual:** Pelipper 35, Lanturn 35, Floatzel 36, Gyarados 37 @Sitrus Berry

*Field note:* `:WATER_SURFACE` boosts Water ×1.5, boosts Electric ×1.5 against **grounded** targets (Pelipper and Gyarados are airborne, dodging the field bonus, while Chinchou's Volt Absorb heals off Electric!), halves Fire (×0.5), and makes Ground moves and entry hazards fail.
*Tip:* Grass types (`Lilligant`, `Roserade`, `Gogoat`, `Eldegoss`, Grass starters) hit every water threat cleanly; pack Rock or Electric coverage for Pelipper and **Ace Gyarados (Lv 40, Intimidate)** (careful of `Whirlpool` trapping on Water Surface!).

### Side quests

- **Two Hearths, One Pot** (`IS_TWO_HEARTHS`, The Tally · Rec. Lv 16). Brenna and Sigvald, the Two Hearths inn, Frostwick (573). Unlock: Badges ≥ 2 and Chapter 4 reached. The Two Hearths has two fireplaces, two cooks and one cooking contest that has lasted nineteen years. Both cooks want you to fetch their secret ingredient. Reward: Honey ×3, Lava Cookie ×2; one_pot: Rare Candy; +2 pts.
- **The Oathbound Parcel** (`IS_OATH_PARCEL`, The Tally · Rec. Lv 17). Ingrith, the Half-Tally, Frostwick (573). Unlock: Badges ≥ 2 and Chapter 4 reached. Carry a sealed oath-parcel from Frostwick to the Net Loft in Ebbmouth. In Isenmar a carried oath is not opened. Not ever. Reward: ₽500; +3 pts.
- **A Deed for the Skald** (`IS_SKALDS_SAGA`, The Tally · Rec. Lv 19). Bersi Gullsong, the Ebbmouth Net Loft (160). Unlock: Badges ≥ 2 and Chapter 4 reached. The Ebb Guild feast is tonight and Bersi has no new saga. He needs a deed. Any deed. He'll handle the exaggerating. Reward: Mystic Water; bully: MARISOL+1; tall_tale: Potion; +2 pts.
- **The Egg Thief of Gullcry** (`IS_EGG_THIEF`, The Tally · Rec. Lv 24). Old Asta, the egg-gatherers' hut on the Gullcry Cliffs (561). Unlock: Badges ≥ 3 and Chapter 4 reached. Something is taking eggs off the Gullcry ledges. Old Asta wants it stopped. Then she wants it stopped harder. Reward: ₽1000; let_go: Exp. Candy M ×2, RES+1; +3 pts.
- **The Rehearsal** (`EL_REHEARSAL`, The Quiet Way · Rec. Lv 20). Sister Maelon, the Half-Tally, Frostwick (573). Unlock: Badges ≥ 2 and Chapter 4 reached. Off the Frostflat Causeway, a stretch of road replays five seconds of a wagon crash, over and over. Something out there is practising a tragedy. Reward: Spell Tag; +3 pts.
- **The Lattice Hums Wrong** (`ZE_LATTICE_HUM`, The Prize Exchange · Rec. Lv 20). Grant Kiosk P-3NNY/2, the tidal Lattice station, Ebbmouth (160). Unlock: Badges ≥ 2 and Chapter 4 reached. CALL FOR PROPOSALS #0003: ACOUSTIC SURVEY OF THE EBBMOUTH TIDAL LATTICE DURING 'STUTTER EVENTS'. RECORDER PROVIDED. Reward: ₽300; meridian: ₽1500, MERIDIAN+1; guild: MARISOL+1; larch: Exp. Candy S ×2; +3 pts.
- **The Little Crucible** (`AS_LITTLE_CRUCIBLE`, The Trial by Flames · Rec. Lv 21). Sergeant Brakka Emberhide, the Legion recruiting barge, Saltmere harbour (146). Unlock: Badges ≥ 2. WRIT OF FLAME: three bouts, back to back, no healing. Then the barge's mascot. Win and the Legion respects you. Lose and the Legion respects you less. Reward: ₽1200, Quick Claw; +3 pts.
- **The Drowned Note** (`IS_OCTAVE_DROWNED_NOTE`, The Tally · Rec. Lv 22). Aria of the Octave, the river steps, Ebbmouth; the Mill Quay wheel (167) (160). Unlock: Badges ≥ 2 and Chapter 4 reached. A singer's Vaporeon melted into the Ebb when the river stuttered and hasn't come out. She can still hear it, sometimes. Reward: ₽1200, Shell Bell; +3 pts.
- **Bracken Comes In** (`EL_DROVERS_BELL`, The Quiet Way · Rec. Lv 21). the old drover, the Wolfsrime, by the cold kiln (579). Unlock: Badges ≥ 2 and Chapter 4 reached. Every autumn the old drover's da rang the bell on the Wolfsrime to call his dog in off the fell. The last autumn, Bracken never came. Something still answers the bell. Reward: TM65 Shadow Claw; +2 pts.
- **The Bandage Tin** (`CB_WENLOW_DOCKS`, The Tally · Rec. Lv 36). Wenlow, Ebbmouth Harbour (160). Unlock: Badges ≥ 3. Help 17-year-old dock-medic Wenlow treat injured Pelipper after the Ebb river stalls. Reward: Hyper Potion ×3, Full Heal ×2; +2 pts.
- **The Stalled Pod** (`PD_WAILMER_TIDE`, The Tally · Rec. Lv 36). Harbour Pilot, Ebbmouth Sluice (160). Unlock: Badges ≥ 3. Guide a stranded playful Wailmer pod back past the stalled Ebbmouth sluice. Reward: Lure Ball ×3, Wailmer Lv 32 (Water Veil); +2 pts.

- **The Eevee Octave (Singer 2/8 — Aria, `IS_OCTAVE_DROWNED_NOTE`):** duel at Mill Quay wheel: Spheal 32 @Oran Berry, Vaporeon 34 @Oran Berry.

**Event Pokémon this chapter:**

- **Litleo "Cinderpaw"** Lv 21 (Moxie): boss, Legion recruiting barge, Saltmere harbour (after Badge 2, by the Frostflat Causeway).
- **Charcadet** Lv 18 (Flame Body): gift, Ferrow Lighthouse lamp room (Hesper keeps it by the lamp until you hold two badges).
- **Sudowoodo** Lv 20 (Rock Head): battle, Hale orchard, Windfall Row (the scarecrow's rematch, after Badge 2).
- **Snom** Lv 15 (Ice Scales): gift, The Ebbmouth Net Loft (the parcel was a Snom all along).
- **Ditto** Lv 20 (Imposter): battle, The Rehearsal (Bleed zone off the Frostflat Causeway).
- **Bombirdier "Postmaster"** Lv 24 (Rocky Payload): boss, The egg ledges of the Gullcry Cliffs.
- **Wattrel "Mast"** Lv 20 (Volt Absorb): gift, Ebbmouth harbour mast (the Dovetail's bird followed the first boat north).
- **Greavard "Bracken"** Lv 20 (Fluffy): battle, the old den on the Wolfsrime.
- **Wailmer** Lv 32 (Water Veil): gift, Ebbmouth Harbour.

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring, Badge 15):**

- **Icium Z** (Z-crystal, from Badge 2): Frostwick Pass, the avalanche gully (Rock Smash) (map 577). hidden; "rings and waits".

### Gym 4 — Tidelock Gym (Marisol Reyes)

- **Puzzle (4/10, "the trim"):** Raising the water drifts the raft inland (east) until a wall or shut gate stops it; lowering winds the raft back to berth (never soft-locks!).
  - *Lock Hall (170):* shut gate (14,13) → turn wheel (3,13) to align the raft to the Basin door.
  - *The Basins (171/172/173, 6-move solution from Low):* turn **E** (to Mid) → cross to west pier & **shut gate** → turn **E** (to High: parks at island) → turn **W** (to Mid) → cross to island & turn **C** (to High) → ride **the Race** (14,9) north to Warden's Pool (174). *(Optional: raise twice with gate open to grab Net Ball on east pier at Low.)*
  - *Mastery — Overflow Culvert (175, built!):* enter east pier grate at Mid water behind Rock Smash boulder. Two rafts + seaward snag post: **flush east → raise snag → flush west** → cross raft A to chest (**Elemental Seed ×2** + **Mystic Water**).

- **Gym Trainers:**
- **Fisherman Gunnar**: Goldeen 28, Barboach 30 *(map 170)*
- **Swimmer Ingrid**: Buizel 30, Chewtle 30 *(map 171)*
- **Swimmer Leif**: Arrokuda 31, Psyduck 31 *(map 172)*
- **Fisherman Oskar**: Barboach 31, Corphish 31 *(map 172)*
- **Sailor Bjorn**: Wingull 31, Chinchou 32 *(map 173)*
- **Badge / Seal:** **Tide Seal / Tideturn Badge (Badge 4)**. **TM03 Water Pulse.**
- **Level cap after:** **44** (holds across Chapter 5 and through Gym 5 in Chapter 6).

---

## Chapter 5 — "The Night the Light Broke"

*Maps: The Lock Road — Reedholms (580), Icecutters' Haul (592), Brassfall (590, 591, 596), Icefall Locks (581), Coppice Ride (595), Wallshadow Row (594), Arc-Lamp Mile (593), Lumen West Gate (582), optional Voltaic Sluiceworks (584/585) & Ebb Hollow (588); Lumen City — Concourse (180), Lowlight (181), Meridian Spire (185/186), Service Lifts (951), Plate Vault (952), Shattered Lowlight (608); Interlude I — Ferrow Lighthouse (105/106). Script: `story/24_SCRIPT_CH5.md`. **ACT I CLIMAX — NO GYM THIS CHAPTER!** (Cap **44** from Badge 4; Gym 5 Rook Calder opens in Chapter 6.) Traveling crew: **PC + Juno + Tamsin**.*

### Key events

- **The Zap Plate Shatters *before* Gym 5.** You arrive in dazzling Lumen City expecting your fifth Seal — instead, at Voss's Tenth Year Gala, Sable clamps a brass **Plate Splitter** straight onto the Zap Plate in Meridian's vault (`952`). Twelve named residents of the Lowlight — **Dex** and his little **Pichu/Yamper** among them — are Fixed in glass mid-motion (`608`). Rook Calder shuts down his cameras in shock and closes the Circuit Gym until Act II.
- **Valen & The Mandate.** Sovereign **Valen Corrigan** peels off his glove at the Bleed Veil (revealing creeping crystal beneath), sees you standing untouched inside the glass, and signs the **Meridian Mandate** (`S115`) that night. Your public testimony to Director Marchetti (⚑ `:ch5_lowlight_testimony`) reshapes Dorian's Act V Consent and arms Ruin Seed 3.

### Order of events

1. **The Lock Road (580 → 582):** Cross **The Reedholms (580)** (Teo waves from a punt if un-reported; access to **Voltaic Sluiceworks 584/585** and **Ebb Hollow 588**), **Icecutters' Haul (592)** (Ice-Bound Satchel), **Brassfall (590/596)** (swap satchel for Heat Contract Draft in Union Hall; restart optional Ice Elevator), **Icefall Locks (581)** (Extraction Lattice No. 4), **Coppice Ride (595)** (first glimpse of Crownwall — your scar aches), **Wallshadow Row (594)**, and **Arc-Lamp Mile (593)** (check Lamp 47!).
2. **Lumen West Gate (582):** Scanner flashes `NULL`; guard calls upstairs and hands you a **Gala Invitation**.
3. **Lumen City Concourse (180) & Lowlight (181):** Meet **Dex** (buy Fizzbolt ×2) and the eleven Lowlight residents whose faces you will remember forever. Rook Calder is filming; Tamsin and Rook share their first quiet spark (`CB_ROOK_TAMSIN_1`).
4. **Tenth Year Gala (Meridian Spire 185 → 186):** Free roam among Voss, Valen, Calla, Quent, Chancellor Hollis, Larch, Rook, Tamsin and Juno. The **Dark Stone core** pulses black in the atrium shaft; Larch whispers that the **Zap Plate** isn't in Rook's gym — it's locked downstairs in Meridian's vault.
5. **The Gala Raid & Plate Vault (`951` → `952`):** Lights snap grey; Hollow cells pour from the service lifts led by Thistle. Fight a tag battle alongside Juno, descend **Meridian Service Lifts (951)** with Rook, and reach **Meridian Plate Vault (952)** (`Prismfall.checkpoint`).
6. **The Shatter (`SH-1`):** The Mourner reaches for the Zap Plate; Sable snaps a **Plate Splitter** onto it and laughs as it cracks. ☠ **`GO_LIVE_WIRE` "Live Wire"**: at the bar-break prompt, choose *"Grab the cracked Plate and run"* (Rook shouts *"Don't touch it with your HANDS!"*).
7. **Boss — "Overcharged" Electivire (952):** Multi-bar Bleed-maddened Electivire on `:NEON_GRID`, flipping to `:BLEED` on bar break.
8. **The Shattered Lowlight (`608`, "Twelve"):** Twelve glass statues stand where Dex and his neighbours stood minutes ago. You step straight inside the Veil untouched; Rook whispers off-camera: *"...Turn it off. Rotom. Turn it off."* Valen sees you through the glass.
9. ⚑ **`:ch5_lowlight_testimony`** (asked by Director Marchetti): *"The Mourner broke the Plate"* (`MERIDIAN+1 HOLLOW-1 VOSS+1`; costs Dorian's Act V Consent and silently arms **Ruin Seed 3 `:RUIN_SEED_LUMEN`**!) / *"Someone else was there. A woman."* (`HOLLOW+1 MERIDIAN-1`) / *"I don't know."* That night Valen signs the Mandate (`S115`).
10. **Larch at 3 a.m. (952):** Her scanner proves the Zap Plate was *already* fracturing before the Splitter touched it: *"Something's been drinking from it for ten years. Something I built."*
11. **Interlude I — "Lamplight" (Play as Kestrel, Ferrow Lighthouse 105/106):** Kestrel finds his mother Morwen's Warden veil in Hesper's sea-chest, fights a Bleed-touched **Haunter** on the lighthouse stairs, packs his coat, and slips the harbour chain on Edda's boat (`S162`). **END OF ACT I.**

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Reedholms (580) | Swamp (`:SWAMP`) | Grass: Lotad 32–36, Psyduck 32–36, Buizel 32–36, Azurill 32–36, Croagunk 33–37, Shellos 32–36, Surskit 32–36, Wiglett 32–36, Tympole 32–36, Wooper 32–36; Surf: Lotad 39, Wooper 39, Surskit 39, Tympole 39, Palpitoad 39; Old Rod: Magikarp 31–36, Goldeen 31–36, Barboach 31–36, Tympole 31–36; Good Rod: Basculin 34–39, Goldeen 34–39, Chewtle 34–39, Stunfisk 34–39, Barboach 34–39 |
| The Icecutters' Haul (592) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | _no wild encounters_ |
| Brassfall (590) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | _no wild encounters_ |
| The Icefall Locks (581) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | Grass: Snover 34–38, Magnemite 34–38, Pawmi 34–37, Wattrel 34–37, Voltorb 34–38, Yamper 34–37, Pachirisu 34–38, Dedenne 34–38, Togedemaru 35–38, Tadbulb 34–38, Bergmite 34–38, Diglett 34–38, Plusle 34–38, Minun 34–38 |
| Coppice Ride (595) | Meadow (`:MEADOW`) | _no wild encounters_ |
| Wallshadow Row (594) | Meadow (`:MEADOW`) | _no wild encounters_ |
| The Arc-Lamp Mile (593) | Neon Grid (`:NEON_GRID`) | Grass: Yamper 34–37, Shinx 34–37, Pawmi 34–37, Rookidee 34–37, Klink 35–38, Magnemite 35–38, Bounsweet 34–37; night: Joltik 34–37, Voltorb 34–37, Shinx 34–37, Yamper 34–37, Klink 35–38, Magnemite 35–38 |
| Lumen West Gate (582) | none | _no wild encounters_ |
| Voltaic Sluiceworks (584) | Scrapyard (`:SCRAPYARD`) | Cave: Magnemite 34–38, Klink 34–38, Tadbulb 34–38, Voltorb 34–38, Joltik 34–38, Ferroseed 34–38, Grimer 34–38, Toxel 34–38, Koffing 34–38, Trubbish 34–38; Surf: Chinchou 39, Tynamo 39, Psyduck 39, Lanturn 39; Old Rod: Magikarp 33–38, Tynamo 33–38; Good Rod: Chinchou 34–39, Tynamo 34–39, Basculin 34–39 |
| Sluiceworks Turbine Hall (585) | Scrapyard (`:SCRAPYARD`) | Cave: Magnemite 36–39, Klink 36–39, Ferroseed 36–39, Toxel 36–39, Cufant 36–39, Togedemaru 36–39, Orthworm 36–39, Varoom 36–39, Porygon 36–39, Elekid 36–39 |
| Ebb Hollow (588) | The Bleed (`:BLEED`) | Grass: Frillish 36–39, Wishiwashi 36–39, Magikarp 36–39, Luvdisc 36–39, Chinchou 36–39, Finneon 36–39, Clamperl 36–39, Feebas 36–39, Alomomola 37–39, Bruxish 37–39, Horsea 36–39, Castform 36–39, Finizen 36–39 |
| Lumen City - Concourse (180) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
| Lumen City - Lowlight (181) | Back Alley (`:BACK_ALLEY`) | _no wild encounters_ |
| Meridian Spire - Lobby (185) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
| Meridian Spire - Gala Hall (186) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
| Meridian Service Lifts (951) | none | _no wild encounters_ |
| Meridian Plate Vault (952) | none | _no wild encounters_ |
| The Lowlight (Shattered) (608) | The Bleed (`:BLEED`) | Grass: Charjabug 39–43, Litwick 39–43, Kilowattrel 39–43, Elekid 39–43, Pikachu 39–43, Luxio 39–43, Flaaffy 39–43, Drifloon 39–43, Shuppet 39–43, Magneton 39–43, Tadbulb 39–43, Porygon 39–43 |

**Compiled map pickups & route trainers:**

**The Reedholms (580):**

- **Items:** Net Ball (73,75) · Damp Rock (46,15) · Super Potion (93,19) · Great Ball (17,68)
- **Hidden items:** Big Pearl (Hidden Big Pearl, 66,75)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Youngster Jorun**: Azurill 32, Paldean Wooper 34, Whismur 35, Furret 36
    - **Pokémon Breeder Solveig**: Oshawott 30, Mudkip 31, Piplup 32, Squirtle 32, Totodile 34
    - **Fisherman Tarjei**: Wiglett 32, Luvdisc 35, Lombre 36
    - **Sailor Aksel**: Lotad 30, Dewpider 35, Shellder 36
    - **Bird Keeper Sunniva**: Zubat 32, Butterfree 35, Mothim 36

**The Icecutters' Haul (592):**

- **Items:** Never-Melt Ice (91,16) · Ice Heal (59,52) · Great Ball (27,15) · Super Repel (74,53)
- **Hidden items:** Revive (Hidden Revive, 83,49)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Camper Nils**: Patrat 32, Slakoth 35, Gumshoos 36
    - **Hiker Bodil**: Snom 34, Mudbray 36
    - **Black Belt Torsten**: Tyrogue 34, Pawmo 36

**Brassfall (590):**

- **Items:** Hyper Potion (17,29)
- **Hidden items:** Star Piece (Hidden Star Piece, 35,29)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Engineer Corwin**: Mareep 31, Pachirisu 36
    - **Pokémon Breeder Ingvild**: Tepig 30, Chimchar 30, Cyndaquil 30, Charmander 31, Torchic 32

**The Icefall Locks (581):**

- **Items:** Super Repel (11,108) · Icy Rock (25,34) · Ultra Ball (59,80) · Revive (13,64)
- **Hidden items:** Magnet (Hidden Magnet, 20,34)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Sailor Brede**: Quaxly 30, Sobble 31, Froakie 32, Popplio 34
    - **Engineer Hartley**: Tinkatink 34, Alolan Geodude 35, Plusle 36
    - **Cool Trainer Ylva**: Poliwag 32, Smoochum 35, Panpour 36
    - **Pokémon Ranger Alwin**: Gossifleur 32, Bellsprout 35, Wormadam 36

**Coppice Ride (595):**

- **Items:** Miracle Seed (87,56) · Great Ball (17,52) · Energy Root (47,18) · Super Potion (88,19)
- **Hidden items:** Tiny Mushroom (Hidden Tiny Mushroom, 72,57)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Gentleman Osric**: Spearow 32, Pidove 35, Watchog 36
    - **Pokémon Ranger Hazel**: Snivy 30, Treecko 31, Bulbasaur 32, Chikorita 32, Turtwig 34
    - **Camper Wat**: Fennekin 30, Fuecoco 31, Scorbunny 32, Litten 34
    - **Bug Catcher Perkin**: Nymble 32, Burmy 35, Venipede 36
    - **Picnicker Tansy**: Seedot 30, Bounsweet 32, Hoppip 35

**Wallshadow Row (594):**

- **Items:** Super Potion (22,65) · Great Ball (76,70) · Miracle Seed (117,19)
- **Hidden items:** Revive (Accord Cave Loose-Brick Revive, 76,18)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Aroma Lady Linnet**: Grookey 30, Sprigatito 31, Chespin 32, Rowlet 34
    - **Youngster Hodge**: Rattata 32, Nidoran♂ 21, Galarian Zigzagoon 34, Linoone 36
    - **Lass Marigold**: Ralts 32, Nidoran♀ 21, Yungoos 35
    - **Tamer Hob**: Poochyena 32, Purrloin 35, Raticate 36
    - **Twins Meg & Peg** (double): Pidgey 34, Hoothoot 36

**The Arc-Lamp Mile (593):**

- **Items:** Super Potion (10,52) · Magnet (85,14)
- **Hidden items:** Paralyze Heal (Scrap-Meadow Paralyze Heal, 65,55)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Rocker Jax**: Lechonk 32, Pikachu 35, Charjabug 36
    - **Juggler Fitch**: Munna 32, Espurr 35, Kadabra 36
    - **Beauty Coralie**: Starly 30, Snubbull 35, Wigglytuff 36
    - **Scientist Morley**: Wynaut 31, Abra 32, Beldum 35

**Voltaic Sluiceworks (584):**

- **Items:** Thunder Stone (3,4) · Elemental Seed (35,27) · Super Potion (27,25)
- **Hidden items:** Quick Ball (Hidden Quick Ball, 15,5)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Super Nerd Elwin**: Tynamo 36, Minun 38
    - **Burglar Nix**: Alolan Rattata 34, Ekans 35, Dustox 36, Beedrill 38

**Sluiceworks Turbine Hall (585):**

- **Items:** Cell Battery (26,4) · Synthetic Seed (8,16)
- **Hidden items:** Ultra Ball (Hidden Ultra Ball, 21,15)

**Ebb Hollow (588):**

- **Items:** TM49 Scald (4,4) · Magical Seed (21,25)
- **Hidden items:** Big Pearl (Hidden Big Pearl, 8,4)

**Lumen City - Concourse (180):**

- **Items:** X Speed (94,61)

**Lumen City - Lowlight (181):**

- **Hidden items:** Cell Battery (55,38)

### Key battles

- **Meridian Spire Tag Clash (`186`):** You + Juno vs Thistle and a Pallbearer on `:NEON_GRID`.
- **Boss — Overcharged Electivire (`952`):** `:NEON_GRID` → `:BLEED` on bar break. Ground types negate Electric STAB on turn 1; watch for Fighting/Ice coverage once `:BLEED` kicks in.
- **Interlude I — Bleed-Touched Haunter (`105/106`):** Controlled as Kestrel on the lighthouse stairs (uncatchable).

### Side quests

- **Off the Beat** (`ZE_OCTAVE_OFF_BEAT`, The Prize Exchange · Rec. Lv 26). Grant Kiosk P-3NNY / Cadence of the Octave, the Lowlight steps, Lumen City (181). Unlock: Badges ≥ 3. CALL FOR PROPOSALS #0031: NOISE COMPLIANCE, LOWLIGHT BLOCK 9. A STREET DRUMMER'S JOLTEON BLACKS OUT THE BLOCK. BOUNTY: $800. Reward: ₽800, Cell Battery ×2; unknown: RES+1; fault: ₽800, MERIDIAN+1; +3 pts.
- **The Humming Lamp** (`EL_LAMP_LENS`, The Quiet Way · Rec. Lv 23). Hesper Vane, the Ferrow Lighthouse lamp room (106). Unlock: Badges ≥ 3. A paper lantern from the lighthouse: 'THE LAMP HUMS. MAKE IT STOP. - H.V.'. Reward: Ampharosite; +1 pts.
- **The Names in Holmsby** (`IS_EBB_HOLLOW`, The Tally · Rec. Lv 25). the fisher at the Veil, the Bleed Veil on the Reedholms' south bank (580). Unlock: Badges ≥ 3. In AF 296 the Ebb lifted itself off its bed over Holmsby and never put itself down. Everyone walked out under it. Their names are still cut on the village's boundary stones, under the Bleed, and the Tally has never counted them. Reward: Exp. Candy M ×2, Big Pearl; +3 pts.
- **The Machine Wants Compliments** (`ZE_FIZZBOLT`, The Prize Exchange · Rec. Lv 24). a Fizzbolt vending machine, Lumen City Concourse (180). Unlock: Badges ≥ 3. A Lumen vending machine has gained sentience from the free current and only sells Fizzbolt to people who compliment it. Reward: Soda Pop ×6, Cell Battery; +2 pts.
- **Customer Support** (`ZE_CUSTOMER_SUPPORT`, The Prize Exchange · Rec. Lv 24). Helpdesk Rotom, Meridian Spire lobby, Lumen City (185). Unlock: Badges ≥ 3. Walk a form through the Spire's three lobby desks. The form is to cancel the form. Reward: Porygon Lv 24 (Download); +3 pts.
- **Product Recall** (`ZE_ROTOM_RECALL`, The Prize Exchange · Rec. Lv 26). the Lumen Arcade floor manager, Lumen Arcade Dept. Store (183). Unlock: Badges ≥ 3. Five display appliances have walked off the shop floor. They were not supposed to be able to walk. Reward: Exp. Candy M ×2; +3 pts.
- **Tape & Lens** (`CB_ROOK_TAMSIN_1`, The Prize Exchange · Rec. Lv 38). Warden Rook, Lumen City Plaza (180). Unlock: Badges ≥ 4. Help Tamsin mend Rook's torn holo-jacket hem before the Lumen Gala while she roasts his camera persona. Reward: Magnet; +2 pts.
- **Static Fetch** (`PD_DEX_YAMPER_SPARK`, The Prize Exchange · Rec. Lv 38). Dex, Lumen Lowlight Steps (180). Unlock: Badges ≥ 4. Play fetch along Lowlight's alley steps with Dex and his energetic Yamper. Reward: Cell Battery ×2, Oran Berry ×5; +2 pts.

- **The Eevee Octave (Singer 3/8 — Cadence, `ZE_OCTAVE_OFF_BEAT`):** duel at Lowlight steps: Klink 38 @Oran Berry, Jolteon 39 @Sitrus Berry.

**Event Pokémon this chapter:**

- **Galarian Corsola** Lv 24 (Cursed Body): battle, Ebb Hollow, over the last boundary stone by the eel-weir (Bleed).
- **Porygon** Lv 24 (Download): gift, the helpdesk in the Meridian Spire lobby.

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

- **Ampharosite** (Mega Stone, from Badge 3): Ferrow Lighthouse lamp room: Hesper's lamp lens (map 106). quest EL_LAMP_LENS.

---

# Act II — Imprints

*The Meridian Mandate (`S115`) is in force across Zenith and spreading outward: Directorate barriers seal Lumen's lifts down to Nadir, while a shrine of soda cans and chalked names grows around Dex's glass figure in the Shattered Lowlight (`608`). Traveling crew evolves across Act II: **PC + Juno + Tamsin** → **PC + Juno + Rook** (after Gym 5) → **PC + Juno + Rook + Wenlow** (after Gym 7)!*

## Chapter 6 — "Static in the Dark"

*Maps: Darkened Lumen Concourse (180), Shattered Lowlight (608), Lowlight Tenement Steps / Safe House (181), Rooftop Lookout (182), Voltaic Sluiceworks (584/585), Lumen Circuit Gym (190–193, Edit Bay 950). Script: `story/25_SCRIPT_CH6.md`. **Gym 5 (Cap 44 → 48).** Traveling crew: **PC + Juno + Tamsin → Rook joins, Tamsin returns to Briarwick braver**.*

### Key events

- **Off-Camera Rook & Voltaic Sluiceworks.** Two weeks after the Shatter, Lumen's neon billboards are dark and Rook's camera drone Rotom is badly shocked. You rally beside Rook and Tamsin, run the Sluiceworks turbines to heal Rotom, and face **Sabine Kroll's Directorate Enforcers** in Act II's first past-cap tag battle before Rook reopens the Circuit Gym under emergency half-light.
- **Crew Shift on Lumen Rooftop.** After earning the **Volt Seal**, **Tamsin** heads home to Briarwick braver (carrying Rook's holo-visor and Rotom-relay), and **Rook Calder** slips into a plain hooded jacket off-camera to travel north with you and Juno!

### Order of events

1. **Darkened Lumen (180) & Shattered Lowlight (608, "Three in the Morning"):** Mandate officers guard every lift down to Nadir. Walk inside the Lowlight Veil — touch Dex's glass shoulder and feel a faint, impossible warmth (`ZE_LOWLIGHT_LAMPS` starts here with Marlo's shrine and Dex's Pichu "Spark").
2. **Lowlight Noodle Counter Safe House (181, "Off Camera"):** Comedy scene as Rook drops his livestreamer persona completely, admitting he can't bear turning the camera back on while his Rotom is hurt.
3. **Voltaic Sluiceworks (584/585, `:SCRAPYARD`):** Navigate the water-and-current puzzle (DUNGEON_PUZZLES 5/10) to restore clean voltage and heal Rook's Rotom (`V126 → 3`).
4. **Shattered Lowlight ("Sanitation Order"):** Sabine Kroll's Directorate Enforcers move to dismantle the Lowlight memorial shrine. Fight a tag clash alongside Rook/Juno against the Directorate squad (`V126 → 4`).
5. **Gym 5 — Lumen Circuit Gym (190–193, `:NEON_GRID` emergency half-light):** Solve the conduit-routing puzzles across Switchroom (190), Breadboard Hall (191) and Live Wire Hall (192) to reach The Core (193), where the Zap Plate's cradle stands cold and empty. Beat **Warden Rook Calder** (Cap 44) for the **Volt Seal / Arclight Badge (Badge 5)**, **TM57 Charge Beam**, **TM70 Flash** (usable immediately with 5 badges!), and **Level Cap 44 → 48**!
6. **Rooftop Lookout (182, `CB_ROOK_TAMSIN_2`):** Quiet farewell: Tamsin returns to Briarwick ready to face her village; Rook pulls on a plain hooded jacket and joins **PC + Juno** for the road north onto the Meridian Mainline (`V102 = 7`).

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| Lumen City - Concourse (180) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
| Lumen City - Lowlight (181) | Back Alley (`:BACK_ALLEY`) | _no wild encounters_ |
| Lumen City Pokémon Center (182) | none | _no wild encounters_ |
| The Lowlight (Shattered) (608) | The Bleed (`:BLEED`) | Grass: Charjabug 39–43, Litwick 39–43, Kilowattrel 39–43, Elekid 39–43, Pikachu 39–43, Luxio 39–43, Flaaffy 39–43, Drifloon 39–43, Shuppet 39–43, Magneton 39–43, Tadbulb 39–43, Porygon 39–43 |
| Circuit Gym - Switchroom (190) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
| Circuit Gym - Breadboard Hall (191) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
| Circuit Gym - Blackout Grid (192) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
| Circuit Gym - Core (193) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
| Map 950 (950) | none | _no wild encounters_ |

**Compiled map pickups & gym/area trainers:**

**Lumen City - Concourse (180):**

- **Items:** X Speed (94,61)

**Lumen City - Lowlight (181):**

- **Hidden items:** Cell Battery (55,38)

**Circuit Gym - Switchroom (190):**

- **Trainers** (Standard; Hard +1, Casual −1):
    - **Engineer Volta**: Magnemite 35, Pawmi 35

**Circuit Gym - Breadboard Hall (191):**

- **Trainers** (Standard; Hard +1, Casual −1):
    - **Super Nerd Ohm**: Voltorb 35, Tadbulb 36
    - **Scientist Faraday**: Elekid 36, Blitzle 36

**Circuit Gym - Blackout Grid (192):**

- **Trainers** (Standard; Hard +1, Casual −1):
    - **Engineer Kirch**: Chinchou 36, Flaaffy 36, Joltik 38
    - **Rocker Amp**: Toxel 36, Pichu 36, Electrike 38
    - **Engineer Tesla**: Magnemite 38, Luxio 38, Wattrel 39

### Key battles

**Gym 5 — Warden Rook Calder** (Electric, `:NEON_GRID`, Singles, **Cap 44**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Kilowattrel | 43 | Focus Sash | Volt Absorb | Discharge, Air Slash, Tailwind, Volt Switch |
| Luxray | 42 | Shuca Berry | Intimidate | Wild Charge, Crunch, Ice Fang, Volt Switch |
| Heliolisk | 43 | Synthetic Seed | Dry Skin | Thunderbolt, Hyper Voice, Grass Knot, Eerie Impulse |
| Toxtricity | 44 | Throat Spray | Punk Rock | Overdrive, Sludge Bomb, Hyper Voice, Eerie Impulse |
| Pawmot | 43 | Air Balloon | Volt Absorb | Thunder Punch, Close Combat, Ice Punch, Fake Out |
| Rotom (Wash Rotom) "Camera" | 44 | Rindo Berry | Levitate | Thunderbolt, Hydro Pump, Hex, Will-O-Wisp |

*Bag: Hyper Potion, Hyper Potion; IV 28.*

- **Hard:** Pincurchin 43 @Terrain Extender, Kilowattrel 43 @Focus Sash, Heliolisk 44 @Synthetic Seed, Toxtricity 44 @Shuca Berry, Pawmot 44 @Focus Sash, Rotom (Wash Rotom) 44 @Rindo Berry
- **Casual:** Luxray 39 @Magnet, Toxtricity 40, Rotom (Wash Rotom) 41 @Sitrus Berry

*Field note:* `:NEON_GRID` boosts Electric ×1.5 and Steel ×1.2, turns conductive moves (`Flash Cannon`, `Surf`, `Muddy Water`) into dual Electric hits, and prevents sleep. **Ground moves short out the grid** into blackout (while `Charge` reboots it).
*Tip:* Ground types (`Excadrill`, `Krokorok`, `Dugtrio`, `Quagsire`, `Gastrodon`, `Swampert`/`Torterra`) dismantle Luxio, Electabuzz, Toxtricity and Pawmot — just bring a Grass, Dark or Ghost answer for **Ace Rotom "Camera" (Lv 44, Levitate)** so its immunity to Ground and `Hydro Pump`/`Hex` coverage don't reverse-sweep you!

### Side quests

- **Ten Years of Light** (`ZE_LOWLIGHT_LAMPS`, The Prize Exchange · Rec. Lv 28). a Lowlight lamp-tender, the Lowlight (Shattered) (608). Unlock: S114 CH5_SHATTER. After the Shatter, someone has been lighting small lamps at the feet of the glassed people. Nobody admits to it. Reward: Pichu "Spark" Lv 25 (Lightning Rod); +3 pts.
- **Off the Air** (`CB_ROOK_TAMSIN_2`, The Prize Exchange · Rec. Lv 42). Warden Rook, Darkened Lumen Rooftop (180). Unlock: Badges ≥ 4. Sit with Rook and Tamsin as Rook powers down his billboards and hands Tamsin his backup Rotom relay. Reward: Wise Glasses; +2 pts.
- **Living Lighthouses** (`SQ_GRID_AMPHAROS`, The Prize Exchange · Rec. Lv 42). Lowlight Warden, Lumen Tenements (180). Unlock: Badges ≥ 4. Restore emergency warmth to Lowlight's darkened tenement blocks using voluntary Ampharos lighthouses. Reward: Light Clay; +2 pts.
- **Tangled Polarity** (`PD_MAGNEMITE_OUTAGE`, The Prize Exchange · Rec. Lv 42). Tram Conductor, Lumen Tramway (180). Unlock: Badges ≥ 4. Untangle a panicked Magnemite swarm magnetized to a stalled Lumen tram. Reward: Metal Coat; +2 pts.
- **The Rainproof Awning** (`SQ_DEX_AWNING`, The Prize Exchange · Rec. Lv 43). Lowlight Carpenter, Lowlight Memorial Step (608). Unlock: Badges ≥ 5. Build a rainproof awning over Dex's memorial step beside his faithful Yamper. Reward: Shell Bell; +2 pts.

**Event Pokémon this chapter:**

- **Pichu "Spark"** Lv 25 (Lightning Rod): gift, Dex's shrine in the Shattered Lowlight.

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

- **Manectite** (Mega Stone, from Badge 2): The Prize Exchange, rank 3 (Fellow) (map 194). Trial rank reward ZENITH.

### Gym 5 — Lumen Circuit Gym (Rook Calder)

- **Puzzle (5/10, "route the power, never the alarm"):** Rotate conduit nodes so current reaches the exit lamps without triggering Rook's camera alarm.
  - *Switchroom (190):* turn node 1 and node 3 once.
  - *Breadboard Hall (191):* avoid the middle-row alarm trap; bend north at the generator: **node (1,0) +1, node (2,0) +1, node (0,1) +2** (4 clicks). *(Optional side door to Edit Bay 950: node (0,1) +1, node (1,2) +1.)*
  - *Live Wire Hall (192):* Rook's **Rotom drone** acts as a portable bridge, and latching relays remember their open state. Turn **a ×1, b ×2** → dock drone at **g1** (latch L1 opens) → recall drone → walk east and set **c → 3, d → 1, e → 3** → walk back and dock drone again (L2 opens) → recall drone and walk through to The Core (193).

- **Gym Trainers:**
- **Engineer Volta**: Magnemite 35, Pawmi 35 *(map 190)*
- **Super Nerd Ohm**: Voltorb 35, Tadbulb 36 *(map 191)*
- **Scientist Faraday**: Elekid 36, Blitzle 36 *(map 191)*
- **Engineer Kirch**: Chinchou 36, Flaaffy 36, Joltik 38 *(map 192)*
- **Rocker Amp**: Toxel 36, Pichu 36, Electrike 38 *(map 192)*
- **Engineer Tesla**: Magnemite 38, Luxio 38, Wattrel 39 *(map 192)*
- **Badge / Seal:** **Volt Seal / Arclight Badge (Badge 5)**. **TM57 Charge Beam** and **TM70 Flash**.
- **Level cap after:** **48**.
- **Field move unlocked:** **Flash (TM70)**, usable immediately with 5 badges!

---

## Chapter 7 — "What the Sand Kept"

*Maps: The Brass Road — Meridian Mainline (612), Candle Down (602), Highwold (603), Brass Dunes (600), Copperdune (610), Static Tunnels (604/605, Flash), Rib Road (601), Sunbleach Flats (613), Temple of the Noon Sun (606); Duneholt (200–209, 214) & Duneholt Dig Gym (210–213, Mural Gallery 215); Marrow Road (620), Ossuary of Dunes (624/625), Sinkfield (628). Script: `story/26_SCRIPT_CH7.md`. **Gym 6 (Cap 48 → 52).** Traveling crew: **PC + Juno + Rook**.*

### Key events

- **The Ossuary Murals & Sahar's Confession.** Beneath the giant fossil skull off Marrow Road, **Sahar Ostrand** shows you the living **Unown** murals she uncovered in AF 281 and resealed on Sovereign Valen's order (*"Seal it, Sahar. For the realm."*): a chiselled golden king, two weather titans tearing the dunes, a chain of eighteen locks around a beast of eighteen lights, and a city sinking into the sea (`S116`). Deep beneath the floor, a faint magma tremor foreshadows Groudon.
- **Drill-Site Crisis (`:ch6_drillsite`) & K3 (`:ch6_kestrel_rumor`).** Meridian's Mandate arrives in Ossaria with Synchro-Collared drills in the Aquifer Quarter; outside the Ossuary, **Kestrel** holds his mother's Warden veil from Gran's trunk and says the rumour aloud — that the Mourner is Morwen Vane — sparking the first fragile truce between Juno and Kestrel!

### Order of events

1. **Meridian Mainline (612) → Sunbleach Flats (613):** Pass the Mandate checkpoint (your `NULL` scan is logged per your Ch5 testimony), cross **Candle Down (602)** (twelve candles on every cairn; glimpse of the Glassfall Scar), **Highwold (603)** (eighteen Wold Stones round a blank centre stone), **Brass Dunes (600)**, **Copperdune (610)** (caravanserai trading in bones), **Static Tunnels (604/605, Flash — hidden Steelium Z!)**, **Rib Road (601)** and **Sunbleach Flats (613)** (side path to **Temple of the Noon Sun 606** for Octave singer Sona).
2. **Duneholt (200–209, 214):** Meet **Sahar Ostrand** in her **Fossil Dig Lab (209)** (fossil revival opens here!) and hear Warning 1 of 3: *"Walk the bones, never the sand."*
3. **The Deep-Works (Aquifer Quarter 204):** A Meridian drill shaft blows, Synchro-Collared Drilbur and an Excadrill scramble free, and Directorate officers grab a caravan child. ⚑ **`:ch6_drillsite`**: *help the Hollow* (`:hollow`, `HOLLOW+2 MERIDIAN-2`, fight a Directorate Sergeant) / *help the Directorate* (`:directorate`, `MERIDIAN+2 VOSS+1`, Mandate Pass — **costs Sahar's Act V Consent!**) / *shout for Sahar* (`:sanctuary`, `ACCORD+2`, Sahar invokes Warden's right of sanctuary).
4. **Gym 6 — The Dig (210–213):** Solve the sunbeam-crust / Under-Dig drop puzzle and defeat **Warden Sahar Ostrand** (`:DESERT`, Singles, **Cap 48**). Win the **Dune Seal / Sandglass Badge (Badge 6)**, **TM83 Bulldoze**, **HM04 Strength** (from the excavators outside, usable immediately with 6 badges!), and **Level Cap 48 → 52**!
5. **Marrow Road (620) & Ossuary of Dunes (624/625):** Use Strength to enter the skull door, walk the four living Unown murals with Sahar (`S116`, receive **Duneholt Rubbing**), and feel Groudon's deep-drill tremor. *Optional:* fight the Unown glyph guardian in Script Vault (625) for an **Unown** & **Unown Report** (Spiritomb & Odd Keystone are here too).
6. **Ossuary Mouth:** Comedy scene **"Lecture, Archaeological"**, then **K3 — Kestrel Vane** (`:DESERT`, `S117`). *(Win cleanly to keep your K1–K7 win streak intact for Act V's Secret Gauntlet!)* Afterwards, ⚑ **`:ch6_kestrel_rumor`**: *encourage* (`KESTREL+2` now, `KESTREL-3` at Ironreach) / *warn* (`KESTREL-1` now, `KESTREL+2` at Ironreach) / *silent*.
7. *Optional:* **Sinkfield (628, `:BLEED`):** Warning 3 is pinned to the first rib. ☠ **`GO_SINKFIELD` "Sinkfield"**: step off the bones for the glint on the sand (confirm three times).
8. **Chapter Close (Duneholt PC 201):** Rowan's message and word from Mirefen point east down the Leach Road (`V102 = 8`).

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Meridian Mainline (612) | Mountain (`:MOUNTAIN`) | _no wild encounters_ |
| Candle Down (602) | Meadow (`:MEADOW`) | _no wild encounters_ |
| The Highwold (603) | Meadow (`:MEADOW`) | _no wild encounters_ |
| The Brass Dunes (600) | Desert (`:DESERT`) | Grass: Sandshrew 36–40, Silicobra 36–40, Rufflet 36–40, Electrike 36–40, Cacnea 36–40, Hippopotas 36–40, Trapinch 36–40, Phanpy 36–40, Vullaby 36–40, Wattrel 36–40, Flamigo 37–40, Orthworm 37–40 |
| Copperdune (610) | Desert (`:DESERT`) | _no wild encounters_ |
| Static Tunnels (604) | Cave (`:CAVE`) | Cave: Zubat 37–41, Noibat 37–41, Magnemite 37–41, Klink 37–41, Durant 37–41, Joltik 37–41, Orthworm 37–41, Golett 37–41, Tynamo 37–41, Pawmi 37–41 |
| Static Tunnels Depths (605) | Cave (`:CAVE`) | Cave: Golbat 39–42, Noibat 39–42, Golett 39–42, Gastly 39–42, Bronzor 39–42, Magneton 39–42, Klink 39–42, Durant 39–42, Pawmo 39–42, Tynamo 39–42, Aron 39–42 |
| The Rib Road (601) | Desert (`:DESERT`) | Grass: Sandile 38–42, Trapinch 38–42, Hippopotas 38–42, Silicobra 38–42, Sandshrew 38–42, Baltoy 38–42, Nacli 38–42, Klawf 38–42, Rockruff 38–42, Sigilyph 39–42, Heatmor 39–42 |
| Sunbleach Flats (613) | Desert (`:DESERT`) | _no wild encounters_ |
| Temple of the Noon Sun (606) | none | _no wild encounters_ |
| Duneholt - Terrace Bazaar (200) | Desert (`:DESERT`) | Surf: Barboach 43, Wooper 43, Quagsire 43, Lotad 43; Old Rod: Magikarp 35–41, Barboach 35–41; Good Rod: Barboach 37–43, Goldeen 37–43, Basculin 37–43 |
| Sahar's Dig Lab (209) | none | _no wild encounters_ |
| The Marrow Road (620) | Desert (`:DESERT`) | Grass: Krokorok 40–44, Hippopotas 40–44, Mudbray 40–44, Silicobra 40–44, Cacnea 40–44, Trapinch 40–44, Sandshrew 40–44, Naclstack 40–44, Sigilyph 41–44, Helioptile 40–44, Klawf 40–44, Maractus 41–44 |
| Ossuary of Dunes (624) | Cave (`:CAVE`) | Cave: Sandygast 41–45, Yamask 41–45, Baltoy 41–45, Golett 41–45, Cubone 41–45, Rolycoly 41–45, Diglett 41–45, Onix 41–45, Bronzor 41–45, Unown 41–45, Greavard 41–45, Lunatone 41–45 |
| Ossuary of Dunes - Script Vault (625) | Cave (`:CAVE`) | Cave: Unown 43–46, Baltoy 43–46, Golett 43–46, Sandygast 43–46, Carkol 43–46, Bronzor 43–46, Honedge 43–46, Onix 43–46, Lunatone 43–46, Solrock 43–46 |
| Sinkfield (628) | The Bleed (`:BLEED`) | Grass: Palpitoad 43–47, Gastrodon 43–47, Quagsire 43–47, Galarian Stunfisk 43–47, Alolan Diglett 43–47, Golett 43–47, Sandygast 43–47, Whiscash 43–47, Nincada 43–47, Sandaconda 45–47, Mudsdale 43–47, Dwebble 43–47 |

**Compiled map pickups & route trainers:**

**The Meridian Mainline (612):**

- **Items:** Magnet (26,12) · Ultra Ball (25,48) · Hyper Potion (86,48) · Super Repel (92,11)
- **Hidden items:** Star Piece (gantry gravel, 46,42) · Rare Bone (cutting shale, 104,44)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Engineer Pryce**: Luxio 39, Manectric 40, Electabuzz 41
    - **Bird Keeper Corbin**: Natu 39, Staravia 40, Drifloon 41
    - **Super Nerd Tobias**: Cufant 39, Porygon 40, Perrserker 41

**Candle Down (602):**

- **Items:** Ultra Ball (37,47) · Sun Stone (66,19) · Super Potion (92,34)
- **Hidden items:** Rare Candy (Hidden 602 RareCandy, 40,17)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Gentleman Aldous**: Trumbeak 39, Squawkabilly 40, Fearow 41
    - **Lass Wynne**: Cleffa 39, Togepi 40, Milcery 41
    - **Camper Garth**: Igglybuff 39, Stufful 40, Munchlax 41

**The Highwold (603):**

- **Items:** Leaf Stone (92,19) · Hyper Potion (115,19) · Timer Ball (45,70)
- **Hidden items:** Star Piece (Hidden 603 StarPiece, 64,21)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Tamer Colm**: Tandemaus 39, Eevee 40, Flaaffy 41
    - **Picnicker Nessa**: Cherubi 39, Hisuian Voltorb 39, Skiploom 40, Sunflora 41
    - **Psychic Iseult**: Hatenna 39, Chingling 40, Drowzee 41

**The Brass Dunes (600):**

- **Items:** Smooth Rock (97,15) · Rare Bone (101,53) · Ultra Ball (24,54) · Hyper Potion (66,20)
- **Hidden items:** Heat Rock (oasis rim, 50,57) · Star Piece (viaduct drift, 85,29)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ruin Maniac Hadrian**: Silicobra 39, Drilbur 40, Mawile 41
    - **Camper Idris**: Diglett 39, Diggersby 40, Sandslash 41
    - **Pokémon Ranger Maren**: Exeggcute 39, Cacnea 40, Swadloon 41

**Copperdune (610):**

- **Items:** Nugget (34,21) · Ultra Ball (4,30)
- **Hidden items:** Heat Rock (smelter cinder pile, 20,29)

**Static Tunnels (604):**

- **Items:** Metal Coat (5,7) · Super Repel (7,7) · Thunder Stone (6,30) · Magnet (38,30) · Cell Battery (20,35) · Ultra Ball (23,35) · Escape Rope (33,27)
- **Hidden items:** Star Piece (cistern rubble, 25,29)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Garrick**: Magnemite 40, Onix 41, Alolan Graveler 41, Boldore 42
    - **Burglar Sly**: Joltik 40, Liepard 41, Magneton 42

**Static Tunnels Depths (605):**

- **Items:** Star Piece (3,18) · Max Ether (2,25) · Hyper Potion (22,7) · Dusk Ball (30,16) · Rare Bone (9,22)
- **Hidden items:** Synthetic Seed (transformer rim, 18,22)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Poké Maniac Otho**: Bagon 41, Dratini 42, Larvitar 43

**The Rib Road (601):**

- **Items:** Hard Stone (15,91) · Hyper Potion (56,95) · Ultra Ball (13,59) · Super Repel (18,17) · Rare Bone (56,25)
- **Hidden items:** Star Piece (rib drift, 23,98) · Soft Sand (missing rib sand, 49,38)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Zahir**: Rockruff 39, Bonsly 40, Sandile 41
    - **Black Belt Kadir**: Trapinch 39, Gible 40, Hippopotas 41
    - **Cool Trainer Rashid**: Sandile 39, Gible 40, Sandshrew 41

**Sunbleach Flats (613):**

- **Items:** Sun Stone (87,14) · Bright Powder (17,48) · Ultra Ball (36,12) · Hyper Potion (96,54) · Rare Bone (68,46)
- **Hidden items:** Stardust (linen frame, 20,18) · Soft Sand (alkali crust, 81,26)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Beauty Samira**: Jigglypuff 39, Meowth 40, Mime Jr. 41
    - **Youngster Nabil**: Happiny 39, Ditto 40, Delcatty 41

**Temple of the Noon Sun (606):**

- **Items:** Sun Stone (6,4)

**Duneholt - Terrace Bazaar (200):**

- **Items:** Soft Sand (43,39)
- **Hidden items:** Rare Bone (bazaar spice crate, 28,19) · Star Piece (upper terrace sand, 19,12)

**The Marrow Road (620):**

- **Items:** Sun Stone (69,54) · Soft Sand (26,15) · Hyper Potion (34,53) · Ultra Ball (88,15) · Dusk Ball (104,53) · Rare Bone (120,42) · Smooth Rock (40,26)
- **Hidden items:** Star Piece (dig pit, 63,55) · Nugget (marrow bone pile, 98,38)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ruin Maniac Cyrus**: Trapinch 43, Silicobra 44, Hippopotas 45
    - **Hiker Tariq**: Naclstack 43, Klawf 44, Sandslash 45
    - **Cool Trainer Soraya**: Hippopotas 43, Krokorok 44, Mudbray 45
    - **Tamer Jamil**: Persian 42, Girafarig 43, Mudsdale 44, Ursaring 45

**Ossuary of Dunes (624):**

- **Items:** Ultra Ball (3,20) · Sun Stone (3,30) · Rare Bone (40,30) · Dusk Ball (40,20) · Hyper Potion (15,8)
- **Hidden items:** Star Piece (pool stone, 19,25)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ruin Maniac Anwar**: Flittle 44, Bronzor 45, Unown 46, Houndstone 47
    - **Channeler Shirin**: Greavard 45, Sableye 46, Cofagrigus 47
    - **Poké Maniac Faisal**: Baltoy 44, Marowak 45, Runerigus 46, Rampardos 47

**Ossuary of Dunes - Script Vault (625):**

- **Items:** Odd Keystone (5,20) · Light Clay (11,7) · Rare Bone (22,7) · Dusk Ball (27,20)
- **Hidden items:** Star Piece (scroll rack, 21,18)

**Sinkfield (628):**

- **Items:** Telluric Seed (7,9) · Quake Whisker (28,9) · Dusk Ball (8,22) · Rare Bone (27,22)
- **Hidden items:** Star Piece (bone rib socket, 18,12)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Pokémon Ranger Edmund**: Palpitoad 43, Marshtomp 44, Quagsire 45, Whiscash 46
    - **Lass Marjory**: Pidgeotto 44, Alolan Diglett 44, Tranquill 45, Vigoroth 46

### Key battles

**Gym 6 — Warden Sahar Ostrand** (Ground, `:DESERT`, Singles, **Cap 48**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Hippowdon | 46 | Rindo Berry | Sand Stream | Stealth Rock, Sand Tomb, Yawn, Slack Off |
| Runerigus | 46 | Colbur Berry | Wandering Spirit | Earthquake, Poltergeist, Will-O-Wisp, Haze |
| Sandaconda | 47 | Telluric Seed | Sand Spit | Coil, Earthquake, Rock Slide, Glare |
| Krookodile | 47 | Yache Berry | Intimidate | Knock Off, Earthquake, Fire Fang, Taunt |
| Excadrill | 48 | Passho Berry | Sand Rush | Drill Run, Iron Head, Rock Slide, Swords Dance |
| Claydol "Effigy" | 49 | Rindo Berry | Levitate | Scorching Sands, Psychic, Ice Beam, Calm Mind |

*Bag: Hyper Potion, Hyper Potion; IV 28.*

- **Hard:** Hippowdon 47 @Rocky Helmet, Dugtrio 48 @Focus Sash, Sandaconda 48 @Telluric Seed, Krookodile 49 @Choice Scarf, Excadrill 49 @Passho Berry, Claydol 50 @Weakness Policy
- **Casual:** Hippowdon 43 @Smooth Rock, Krookodile 44, Claydol 45 @Soft Sand

*Field note:* `:DESERT` boosts Ground & Fire ×1.2, weakens Water (×0.8) and Ice (×0.75), activates sand abilities automatically, and lets Ground types burrow (special attacks deal ×0.67). Rain or three Water moves flip it into a **Superbloom**!
*Tip:* Bring **physical** Grass and Water attackers (`Tsareena`, `Floatzel`, `Gyarados`, `Breloom`, `Golisopod`, `Rillaboom`) to bypass the special-damage burrow penalty. **Hippopotas** sets hazards & sand, **Dugtrio** holds Focus Sash, **Excadrill** hits like a truck under Sand Rush, and **Ace Claydol "Effigy" (Lv 48)** floats above Ground moves.

**K3 — Kestrel Vane, Ossuary Skull Gate** (`:DESERT`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 46 | Sharp Beak | Intimidate | Brave Bird, Close Combat, Quick Attack, U-turn |
| Krookodile | 46 | Yache Berry | Intimidate | Knock Off, Earthquake, Rock Slide, Taunt |
| Scizor | 47 | Occa Berry | Technician | Bullet Punch, U-turn, Dual Wingbeat, Swords Dance |
| Zweilous | 47 | Eviolite | Hustle | Crunch, Dragon Pulse, Body Slam, Taunt |
| Doublade | 48 | Eviolite | No Guard | Iron Head, Shadow Sneak, Sacred Sword, Swords Dance |
| **Starter**† | 49 | Charti Berry | Blaze | (regenerated for the swapped species) |

*Bag: Hyper Potion, Hyper Potion; IV 28.*

- **Hard:** Staraptor 47 @Sharp Beak, Krookodile 47 @Yache Berry, Scizor 48 @Occa Berry, Zweilous 48 @Eviolite, Doublade 49 @Eviolite, Starter 50 @Charti Berry
- **Casual:** Staraptor 44 @Sitrus Berry, Doublade 45 @Eviolite, Starter 46 @Sitrus Berry

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* **Scyther** and **Doublade "Morwen"** carry Eviolite, while **Krokorok** snowballs Moxie. Fire and Flying (careful of Rock moves) or strong Fighting/Water coverage shut him down cleanly.

### Side quests

- **The Noon Bell** (`OS_OCTAVE_NOON_BELL`, The Rolls of Unearthing · Rec. Lv 30). Sona of the Octave, the Temple of the Noon Sun, outside Duneholt (new map 606, off Sunbleach Flats 613; 215 is the Gym 5 Mastery) (606). Unlock: Badges ≥ 4. Clay tablet: the old sun temple's light-shaft has filled with sand. Its keeper needs diggers. Its keeper says she knew you'd read this. Reward: ₽1500, Sun Stone; +3 pts.
- **Kevin** (`OS_KEVIN`, The Rolls of Unearthing · Rec. Lv 29). the Dig Lab interns, the Dig Lab, Duneholt (209). Unlock: Badges ≥ 4. The interns revived a fossil they can't identify. They call it Kevin. Kevin is a rock. Kevin is in the staff photo. Reward: Carbink "Kevin" Lv 28 (Sturdy); +2 pts.
- **The Riddle Trader** (`OS_RIDDLE_CARAVAN`, The Rolls of Unearthing · Rec. Lv 27). a caravan trader, Copperdune caravanserai (610). Unlock: Badges ≥ 4. A caravan trader only barters in riddles. She doesn't know the answers either. She wants you to find them. Reward: Trapinch Lv 27 (Sheer Force); +2 pts.
- **Tomb Freight** (`OS_TOMB_FREIGHT`, The Rolls of Unearthing · Rec. Lv 30). the freight-depot foreman, Copperdune (610). Unlock: Badges ≥ 4. A locked railway car bound for Lumen is heavier than its manifest. Meridian says machine parts. The tomb-guild says grave goods. Reward: ₽3500; +3 pts.
- **The Mural Gallery's Missing Letter** (`OS_UNOWN_MURALS`, The Rolls of Unearthing · Rec. Lv 30). Curator-Elect Nasrin Vael, the Mural Gallery, Duneholt (207). Unlock: S116 CH6_OSSUARY_DONE. One Unown is missing from the gallery's great inscription, and the sentence is wrong without it. Reward: TM28 Dig; +3 pts.
- **Two Ghosts in the Sand** (`CB_JUNO_KESTREL_2`, The Rolls of Unearthing · Rec. Lv 46). Juno, Duneholt Terrace (200). Unlock: Badges ≥ 5. Share a campfire outside Duneholt's Ossuary as Juno and Kestrel talk about Aunt Elin and Morwen. Reward: Exp. Candy L, JUNO+2; +2 pts.
- **The Painted Slab** (`PD_RUNERIGUS_SLAB`, The Rolls of Unearthing · Rec. Lv 46). Ossarian Archivist, Duneholt Ruins (200). Unlock: Badges ≥ 5. Piece together a painted clay tablet in Duneholt's ruins without waking its ancient wrath. Reward: Soft Sand, Galarian Yamask Lv 44 (Wandering Spirit); +2 pts.

- **The Eevee Octave (Singer 4/8 — Sona, `OS_OCTAVE_NOON_BELL`):** duel at Temple of the Noon Sun (606): Baltoy 42 @Oran Berry, Espeon 43 @Sitrus Berry.

**Event Pokémon this chapter:**

- **Carbink "Kevin"** Lv 28 (Sturdy): gift, the Dig Lab, Duneholt.
- **Trapinch** Lv 27 (Sheer Force): gift, Copperdune.
- **Galarian Yamask** Lv 44 (Wandering Spirit): gift, Duneholt Ruins.

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

- **Steelium Z** (Z-crystal, from Badge 4): Static Tunnels Depths, the magnetite seam (Flash) (map 605). hidden; "rings and waits".

### Gym 6 — The Dig (Sahar Ostrand)

- **Puzzle (5/10, "sun hardens, shade sinks"):** Sunlit sand lanes bake into solid crust; shaded lanes drop you to the Under-Dig below (same tile). Falling is intentional!
  - **Verified Solution:** walk lane **a** to T1 → step onto soft lane **c**, drop to Under-Dig, take ladder **(23,12)** up to T2 → turn mirror **M2 twice** (lane c is now crust!) → step onto soft lane **b**, drop, take ladder **(11,20)** up to T0 → walk lane **a** to T1, then sunlit lane **c** to T3 and the arena stairs.
  - *Mastery (Mural Gallery 215, Rock Smash):* rub the mural Sahar sealed.

- **Gym Trainers:**
- **Picnicker Layla**: Pansage 41, Toedscool 42, Mudbray 43 *(map 210)*
- **Hiker Osman**: Archen 41, Corsola 42, Sudowoodo 43 *(map 211)*
- **Ruin Maniac Darius**: Larvitar 41, Tirtouga 42, Gligar 43 *(map 211)*
- **Ruin Maniac Farah**: Cranidos 41, Graveler 42, Dugtrio 43 *(map 212)*
- **Hiker Burak**: Shieldon 41, Graveler 42, Dugtrio 43 *(map 212)*
- **Badge / Seal:** **Dune Seal / Sandglass Badge (Badge 6)**. **TM83 Bulldoze.**
- **Level cap after:** **52**.
- **Field move unlocked:** **Strength (HM04)** from the excavators outside the gym, usable immediately with 6 badges!

---

## Chapter 8 — "Dose Makes the Cure"

*Maps: The Leach Road — Kneeling Stones (632), Leach Canyons (621), Charwell (630), Wormwood Lea (634), The Gutterfall (633); Mirefen (220–223) with Infirmary & Quiet Ward (223), Miasma Caverns (644/645), Weeping Fen (648), Mirefen Infirmary Arena (230–234). Script: `story/29_SCRIPT_CH8.md`. **Gym 7 (Cap 52 → 56, Double Battle).** Traveling crew: **PC + Juno + Rook → Wenlow joins at chapter close!**.*

### Key events

- **Wenlow Reunion, J2 & The Ledger (`:ch7_ledger`).** In Mirefen's Infirmary you joyfully reunite with **Wenlow** (your Ebbmouth friend!) tending forty glass-Fixed patients in the **Quiet Ward** — including nine-year-old **Ama**. While filing Corvin's patient ledgers, Juno discovers an entry from the night of the Lumen Shatter: *"R.A. — Second-degree Bleed-burn, right palm and fingers. Lightning pattern. Discretion."* — triggering the tearful rival duel **J2**!
- **The Ward Night.** Sable's Hammer hijacks Nadir's screens (*"The Mourner's gone soft. The Hammer hasn't. Cindervault's next."*) and cuts the Infirmary's power. As the Quiet Ward's Bleed rises into a lethal Veil, only you can walk inside to carry **Ama** out — and beneath the crystal, **her eyes move**. Corvin whispers: *"They're not dying. They're dreaming."*

### Order of events

1. **The Leach Road (632 → 633):** Pass **Kneeling Stones (632)**, **Leach Canyons (621)** (Directorate ambush if you backed the Hollow in Duneholt), **Charwell (630)**, **Wormwood Lea (634)**, and ride the lift-cage down **The Gutterfall (633)** into **Nadir**.
2. **Mirefen (220–223) & Sweet Market:** Sweetrot pastel mochi stalls line the boardwalk. ☠ **`GO_SWEET_TOOTH` "Sweet Tooth"**: accept Sweetrot three times (`V128 = 3`) despite Wenlow's frantic warnings.
3. **Mirefen Infirmary & Quiet Ward (223):** Reunite with **Wenlow** and meet **Warden Dr. Corvin Mott** and every named patient on the Quiet Ward (Mister Garrod, Old Fen, the Tull twins, **Ama**).
4. **Weeping Fen (648, `:BLEED`, upward rain):** Meet **Brother Wick** blessing dying Lowlight Bereaved (`S119`). If Hollow Standing ≥ 4 or you defended the Hollow in Ch5 testimony, he stands down peacefully; otherwise battle him. He shares the **Wound Doctrine** (*"He doesn't want to break them any more. He wants to carry them home."*).
5. **"Invoice", The Ledger & J2 (223/220):** Corvin's comedy scene (every invoice totals ₽0), then Juno finds `"R.A."` in the dispensary ledger and challenges you on the stilt-walk (**J2**, `S118`). ⚑ **`:ch7_ledger`**: *name Rowan* (`JUNO-3` now, `JUNO+2` at Ironreach; arms **Ruin Seed 4 `:RUIN_SEED_MIREFEN`**!) / *reassure* (`JUNO+2` now, `JUNO-2` at Ironreach) / *ask Corvin*.
6. **Gym 7 — Mirefen Infirmary Arena (230–234):** Solve the dosage/pipe-balancing puzzle and defeat **Warden Dr. Corvin Mott** (`:CORROSIVE_MIRE`, **Double Battle**, **Cap 52**). Win the **Vial Seal / Remedy Badge (Badge 7)**, **TM06 Toxic**, **HM03 Surf** (from the Mirefen ferrymen, usable immediately with 7 badges!), and **Level Cap 52 → 56**!
7. **The Ward Night (223, Strict No-Jokes Zone):** Sable cuts the dampers; Juno and Wenlow rig seed-medicine stills to restart the coils while you step through the Bleed Veil and carry dreaming Ama out.
8. **Chapter Close (220):** Every Hollow Ring in Mirefen is painted over with a hammer — and under one, chalked: *"NOT OURS. — the Hollow."* **Wenlow joins your traveling crew** to escort medicine crates across Lake Sallow to Cindervault and Ironreach (`V102 = 9`).

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Kneeling Stones (632) | Desert (`:DESERT`) | _no wild encounters_ |
| The Leach Canyons (621) | Wasteland (`:WASTELAND`) | Grass: Ekans 42–46, Gulpin 42–46, Shroodle 42–46, Maschiff 42–46, Skorupi 42–46, Croagunk 42–46, Trubbish 42–46, Drilbur 42–46, Krokorok 42–46, Makuhita 42–46, Grimer 42–46, Mudbray 42–46, Glimmet 42–46 |
| Charwell (630) | Wasteland (`:WASTELAND`) | _no wild encounters_ |
| Wormwood Lea (634) | Meadow (`:MEADOW`) | _no wild encounters_ |
| The Gutterfall (633) | Corrosive Mire (`:CORROSIVE_MIRE`) | _no wild encounters_ |
| Mirefen (220) | Corrosive Mire (`:CORROSIVE_MIRE`) | Surf: Wooper 44–47, Lombre 44–47, Skrelp 44–47, Mareanie 44–47, Quagsire 44–47; Old Rod: Magikarp 39–44, Qwilfish 39–44, Barboach 39–44; Good Rod: Qwilfish 40–47, Skrelp 40–47, Barboach 40–47 |
| Miasma Caverns (644) | Corrosive Mire (`:CORROSIVE_MIRE`) | Cave: Golbat 45–50, Grimer 45–50, Koffing 45–50, Trubbish 45–50, Whirlipede 45–50, Skrelp 45–50, Croagunk 45–50, Haunter 45–50, Foongus 45–50, Nidorina 45–50, Nidorino 45–50, Glimmet 45–50; Surf: Grimer 45–50, Skrelp 45–50, Mareanie 45–50 |
| Miasma Caverns B1F (645) | Corrosive Mire (`:CORROSIVE_MIRE`) | Cave: Golbat 47–50, Salandit 47–50, Skorupi 47–50, Toxel 47–50, Alolan Grimer 47–50, Ariados 47–50, Gloom 47–50, Muk 49–50, Weezing 48–50, Garbodor 49–50, Scolipede 47–50, Glimmet 47–50 |
| The Weeping Fen (648) | The Bleed (`:BLEED`) | Grass: Galarian Corsola 47–51, Koffing 47–51, Mareanie 47–51, Shiinotic 47–51, Salandit 47–51, Skuntank 47–51, Gloom 47–51, Toxel 47–51, Skrelp 47–51, Galarian Weezing 48–51 |
| Mirefen Gym - Entrance (230) | Corrosive Mire (`:CORROSIVE_MIRE`) | _no wild encounters_ |
| Mirefen Gym - Puzzle Room 1 (231) | Corrosive Mire (`:CORROSIVE_MIRE`) | _no wild encounters_ |
| Mirefen Gym - Puzzle Room 2 (232) | Corrosive Mire (`:CORROSIVE_MIRE`) | _no wild encounters_ |
| Mirefen Gym - Warden Arena (233) | Corrosive Mire (`:CORROSIVE_MIRE`) | _no wild encounters_ |
| Map 234 (234) | none | _no wild encounters_ |

**Compiled map pickups & route trainers:**

**The Kneeling Stones (632):**

- **Items:** Smooth Rock (15,17) · Twisted Spoon (56,17) · Ultra Ball (47,48)
- **Hidden items:** Nugget (Hidden 632 Nugget, 36,15)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Psychic Ezra**: Gothita 42, Solosis 43, Spoink 44, Wobbuffet 45
    - **Black Belt Navid**: Pancham 43, Machoke 44, Primeape 45
    - **Picnicker Dalia**: Toedscool 43, Bayleef 44, Dartrix 45

**The Leach Canyons (621):**

- **Items:** Ground Gem (10,31) · Dusk Ball (52,43) · Full Heal (32,4)
- **Hidden items:** Rare Bone (Hidden 621 RareBone, 64,44)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Burglar Crake**: Shroodle 43, Glimmet 44, Ivysaur 45
    - **Super Nerd Linus**: Galarian Meowth 42, Gulpin 43, Arbok 44, Grafaiai 45
    - **Fisherman Dunn**: Croconaw 43, Bibarel 44, Brionne 45
    - **Mandate Officer** + **Mandate Officer** (double): Magneton 45, Pawniard 44 / Klefki 45, Electabuzz 46

**Charwell (630):**

- **Items:** Charcoal (63,45) · Black Sludge (10,44) · Revive (12,13)
- **Hidden items:** Rare Bone (Hidden 630 RareBone, 56,37)

**Wormwood Lea (634):**

- **Items:** Leaf Stone (60,38) · Net Ball (61,8) · Antidote (11,27)
- **Hidden items:** Tiny Mushroom (Hidden 634 TinyMushroom, 31,47)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Aroma Lady Melisande**: Applin 42, Kirlia 43, Floette 44, Mr. Mime 45
    - **Bug Catcher Kit**: Wimpod 42, Pineco 43, Rabsca 44, Scyther 45
    - **Fisherman Aylmer**: Horsea 42, Shellos 43, Staryu 44, Wugtrio 45
    - **Twins Tilly & Milly** (double): Dolliv 44, Grotle 45

**The Gutterfall (633):**

- **Items:** Poison Barb (59,10) · Dusk Ball (55,62) · Hyper Potion (11,77)
- **Hidden items:** Balm Mushroom (Hidden 633 BalmMushroom, 58,77)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Biker Rudge**: Zorua 43, Alolan Meowth 43, Maschiff 44, Murkrow 45
    - **Cue Ball Knox**: Riolu 43, Croagunk 44, Hisuian Sneasel 44, Gurdurr 45
    - **Youngster Tad**: Tentacool 43, Whirlipede 44, Venomoth 45

**Mirefen (220):**

- **Items:** Poison Barb (28,26)
- **Hidden items:** Big Mushroom (28,14) · Antidote (26,18)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Riot Punk Zara**: Grafaiai 49, Alolan Grimer 48, Obstagoon 49, Toxtricity 50
    - **Mandate Officer Grane**: Mightyena 73, Houndoom 74, Magnezone 75
    - **Mandate Officer Tull**: Arcanine 73, Corviknight 74, Muk 75

**Miasma Caverns (644):**

- **Items:** Black Sludge (45,31) · TM36 Sludge Bomb (44,9) · Poison Gem (42,11) · Dusk Ball (8,25)
- **Hidden items:** Black Sludge (Hidden 644 BlackSludge, 27,12)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Grubb**: Alolan Grimer 48, Trubbish 49, Glimmet 50, Nidoqueen 51
    - **Scientist Vane**: Mareanie 48, Elgyem 49, Grumpig 50, Garbodor 51

**Miasma Caverns B1F (645):**

- **Items:** Dusk Stone (10,21) · PP Up (44,21) · Max Revive (27,13)
- **Hidden items:** Star Piece (Hidden 645 StarPiece, 27,33)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Burglar Soot**: Morpeko 49, Cacturne 50, Malamar 51
    - **Poké Maniac Quill**: Jangmo-o 48, Golbat 49, Scolipede 50, Muk 51

**The Weeping Fen (648):**

- **Items:** Dusk Stone (67,25) · Revive (7,22) · Antidote (62,45)
- **Hidden items:** Big Mushroom (Hidden 648 BigMushroom, 37,42)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Apostate Wick**: Chimecho 47, Bronzong 48, Musharna 48, Gardevoir 49, Cofagrigus 49, Dusclops 50
    - **Channeler Lenore**: Galarian Corsola 48, Honedge 49, Frillish 50, Dusclops 51

**Mirefen Gym - Entrance (230):**

- **Items:** Hyper Potion (17,11)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Aroma Lady Rue**: Gloom 44, Roselia 45, Floragato 46, Thwackey 47

**Mirefen Gym - Puzzle Room 1 (231):**

- **Items:** Full Heal (22,21)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Scientist Hester**: Stunky 45, Koffing 46, Haunter 47
    - **Burglar Finch**: Salandit 45, Stunky 46, Ariados 47

**Mirefen Gym - Puzzle Room 2 (232):**

- **Trainers** (Standard; Hard +1, Casual −1):
    - **Scientist Lorcan**: Nidorina 45, Nidorino 46, Weepinbell 47
    - **Burglar Mudge**: Impidimp 45, Inkay 46, Mightyena 47

### Key battles

**J2 — Juno Hale, Mirefen Stilt-Walk** (`:CORROSIVE_MIRE`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Whimsicott | 49 | Focus Sash | Prankster | Misty Terrain, Encore, Tailwind, Moonblast |
| Floette | 49 | Eviolite | Flower Veil | Moonblast, Energy Ball, Wish, Protect |
| Lilligant | 50 | Synthetic Seed | Own Tempo | Petal Dance, Quiver Dance, Sleep Powder, Giga Drain |
| Shiinotic | 50 | Glowcap | Effect Spore | Spore, Strength Sap, Moonblast, Giga Drain |
| Roserade | 51 | Occa Berry | Technician | Leaf Storm, Sludge Bomb, Dazzling Gleam, Synthesis |
| Steenee "Sweetpea" | 52 | Eviolite | Oblivious | Seed Bomb, Play Rough, Low Sweep, Rapid Spin |

*Bag: Hyper Potion, Hyper Potion; IV 31.*

- **Hard:** Whimsicott 50 @Focus Sash, Floette 50 @Eviolite, Lilligant 51 @Synthetic Seed, Shiinotic 51 @Glowcap, Roserade 52 @Occa Berry, Steenee 53 @Eviolite
- **Casual:** Whimsicott 47, Roserade 48, Steenee 49 @Sitrus Berry

*Field note:* `:CORROSIVE_MIRE` adds Poison typing to Grass moves and lets Poison hit Steel super effectively, though Juno's Whimsicott may cleanse the mire with `Misty Terrain`. Fire and Flying answer her cleanly.

**Brother Wick** (`HOLLOW_WICK`, Weeping Fen, if not talked down)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Chimecho | 47 | Focus Sash | Levitate | Heal Bell, Hyper Voice, Yawn, Taunt |
| Bronzong | 48 | Mental Herb | Levitate | Trick Room, Stealth Rock, Gyro Ball, Explosion |
| Musharna | 48 | Colbur Berry | Synchronize | Psychic, Dazzling Gleam, Moonlight, Yawn |
| Gardevoir | 49 | Magical Seed | Trace | Psychic, Dazzling Gleam, Mystical Fire, Calm Mind |
| Cofagrigus | 49 | Leftovers | Mummy | Shadow Ball, Body Press, Will-O-Wisp, Pain Split |
| Dusclops "Sexton" | 50 | Eviolite | Frisk | Night Shade, Shadow Sneak, Will-O-Wisp, Pain Split |

*Bag: Hyper Potion, Hyper Potion; IV 31/31,31,31,0,31,31.*

- **Hard:** Chimecho 48 @Focus Sash, Bronzong 49 @Mental Herb, Musharna 49 @Colbur Berry, Gardevoir 50 @Magical Seed, Cofagrigus 50 @Leftovers, Dusclops 51 @Eviolite
- **Casual:** Chimecho 44 @Sitrus Berry, Musharna 45 @Sitrus Berry, Dusclops 46 @Sitrus Berry

**Optional — Riot Punk Zara (Original Nadir Muralist, Mirefen Stilt-Walks `220`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Grafaiai "Stencil" | 49 | Sitrus Berry | Poison Touch | Poison Jab, U-turn, Flatter, Slash |
| Alolan Grimer | 48 | Black Sludge | Poison Touch | Crunch, Poison Fang, Shadow Sneak, Minimize |
| Obstagoon | 49 | Flame Orb | Guts | Facade, Night Slash, Obstruct, Snarl |
| Toxtricity "Voltage" | 50 | Sitrus Berry | Punk Rock | Discharge, Venoshock, Snarl, Screech |

*Bag: Hyper Potion, Hyper Potion; IV 24.*

- **Hard:** Grafaiai 50 @Sitrus Berry, Alolan Grimer 49 @Black Sludge, Obstagoon 50 @Flame Orb, Toxtricity 50 @Throat Spray
- **Casual:** Grafaiai 47 @Sitrus Berry, Alolan Grimer 46 @Black Sludge, Toxtricity 48 @Sitrus Berry

**Gym 7 — Warden Dr. Corvin Mott** (Poison, `:CORROSIVE_MIRE`, **Double Battle**, **Cap 52**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Galarian Weezing | 50 | Shuca Berry | Levitate | Strange Steam, Sludge Bomb, Heat Wave, Protect |
| Amoonguss | 50 | Coba Berry | Regenerator | Rage Powder, Spore, Clear Smog, Protect |
| Crobat | 51 | Synthetic Seed | Inner Focus | Acrobatics, Cross Poison, Tailwind, Taunt |
| Glimmora | 51 | Focus Sash | Toxic Debris | Mortal Spin, Sludge Wave, Earth Power, Spiky Shield |
| Drapion | 52 | Shuca Berry | Sniper | Cross Poison, Knock Off, Stomping Tantrum, Protect |
| Toxapex "Ward" | 53 | Payapa Berry | Merciless | Venoshock, Scald, Baneful Bunker, Wide Guard |

*Bag: Hyper Potion, Hyper Potion; IV 31.*

- **Hard:** Galarian Weezing 51 @Red Card, Amoonguss 52 @Covert Cloak, Crobat 52 @Synthetic Seed, Salazzle 53 @Focus Sash, Galarian Slowking 53 @Assault Vest, Toxapex 54 @Rocky Helmet
- **Casual:** Galarian Weezing 47 @Black Sludge, Amoonguss 48 @Black Sludge, Drapion 48 @Scope Lens, Toxapex 49 @Black Sludge

*Field note:* `:CORROSIVE_MIRE` boosts Poison ×1.5 (secondary effects ×1.5 likely), **Poison hits Steel super effectively**, and Grass/mud moves gain Poison typing. **`Misty Terrain` or `Purify` cleanses the mire into `:WATER_SURFACE`!**
*Tip:* Do NOT rely on Steel types to wall him here — bring **Ground** and **Psychic** spread attackers (`Earthquake`, `Bulldoze`, `Psychic`, `Expanding Force`), watch **Crobat**'s `Tailwind`, **Salazzle**'s speed, and **Ace Toxapex "Ward" (Lv 52, Merciless)** punishing poisoned targets with guaranteed crits (`Baneful Bunker`, `Venoshock`). Cleansing the field with `Misty Terrain` guts half his toolkit immediately.

### Side quests

- **Lamps Out** (`NA_OCTAVE_LAMPS_OUT`, The Gutter Book · Rec. Lv 34). Six-Fingers Ottoline (chalk job) / the marsh ferryman, the ferry steps on the runoff marsh, Mirefen (at night) (220). Unlock: Badges ≥ 5. Chalk job: someone keeps putting out the night-ferry lamps on the marsh. The ferrymen pay a cut to whoever stops it. Reward: ₽1000, Dusk Ball ×5; truth: ₽1000; covered: HOLLOW+1; +3 pts.
- **Clean Water** (`NA_CLEAN_WATER`, The Gutter Book · Rec. Lv 32). a char-burner, Charwell (630). Unlock: Badges ≥ 5. Ossarian bone-char filters clean Nadir's poison. Someone is skimming the filter carts. Find who, then decide who you tell. Reward: ₽3000; +3 pts.
- **A Five Out of Ten** (`NA_NOODLE_SCORE`, The Gutter Book · Rec. Lv 32). the noodle-cart cook, Mirefen (220). Unlock: Badges ≥ 5. Mirefen's noodle cart rates its customers out of ten. Nobody has scored above a four. Corvin has a two and comes daily. Reward: Alolan Grimer Lv 30 (Poison Touch); +2 pts.
- **Something in the Sinkholes** (`OS_SINKFIELD`, The Rolls of Unearthing · Rec. Lv 31). a Sinkwells water-carrier, Sinkfield (628). Unlock: Badges ≥ 5. Something flat and grinning is dragging water-carriers' Pokemon into the Sinkfield sinkholes. Reward: Galarian Stunfisk Lv 31 (Mimicry); +4 pts.
- **Hot Soup on the Desk** (`CB_CORVIN_WENLOW_1`, The Gutter Book · Rec. Lv 50). Wenlow, Mirefen Quiet Ward (223). Unlock: Badges ≥ 6. Help Wenlow sneak a bowl of hot broth onto Dr. Corvin's desk before he collapses from a double shift. Reward: Leftovers; +2 pts.
- **The Gem It Won't Eat** (`PD_SABLEYE_WARD`, The Gutter Book · Rec. Lv 50). Ward Nurse, Mirefen Quiet Ward (223). Unlock: Badges ≥ 6. Befriend the Quiet Ward's faithful Sableye that refuses to eat a single crystal off its sleeping trainer's hand. Reward: Eviolite; +2 pts.

- **The Eevee Octave (Singer 5/8 — Noct, `NA_OCTAVE_LAMPS_OUT`):** duel on the Mirefen marsh at night: Murkrow 46 @Oran Berry, Umbreon 47 @Sitrus Berry.

**Event Pokémon this chapter:**

- **Alolan Grimer** Lv 30 (Poison Touch): gift, the Mirefen noodle cart.
- **Galarian Stunfisk** Lv 31 (Mimicry): boss, Sinkfield.

### Gym 7 — Mirefen Infirmary Arena (Corvin Mott)

- **Puzzle (5/10, "dose makes the cure"):** Balance corrosive vats with neutralising tincture valves (too little stays lethal, too much crystallises) across the dispensary rooms (230–232) to unlock the Conservatory Floor (233).
- **Gym Trainers:**
- **Aroma Lady Rue**: Gloom 44, Roselia 45, Floragato 46, Thwackey 47 *(map 230)*
- **Scientist Hester**: Stunky 45, Koffing 46, Haunter 47 *(map 231)*
- **Burglar Finch**: Salandit 45, Stunky 46, Ariados 47 *(map 231)*
- **Scientist Lorcan**: Nidorina 45, Nidorino 46, Weepinbell 47 *(map 232)*
- **Burglar Mudge**: Impidimp 45, Inkay 46, Mightyena 47 *(map 232)*
- **Badge / Seal:** **Vial Seal / Remedy Badge (Badge 7)**. **TM84 Poison Jab.**
- **Level cap after:** **56**.
- **Field move unlocked:** **Surf (HM03)** from Mirefen's ferrymen, usable immediately with 7 badges!

---

## Chapter 9 — "The Forge & The Broken Mask"

*Maps — **Part A (Ashkaar, Gym 8):** Sulfur Road — Leechman's Walk (640), Lake Sallow (641, Surf), Scaldwater (650/651), Lantern Isle (658), Pyre Road (652); Cindervault (240–249, 254, 255), Cindervault Foundry Gym (250–253), Cinderhorn (664–666). **Part B (Nadir, NO New Gym — Act II Climax!):** Iron Road — Ashmarch (660), Ironway (661), Candle Down (602), Long Drop (672), optional War Road (662, 670, 673); Ironreach (260–265: Pit 263, Reliquary 264, Old Aurel Shafts 265, Pit Puzzle Halls 271–275); Interlude II — Verdance Heartgarden (294). Script: `story/27_SCRIPT_CH9.md`. **Gym 8 (Cap 56 → 60).** Traveling crew: **PC + Juno + Rook + Wenlow (+ Larch through Cindervault)**.*

### Key events

- **Part A — The Caldera Crisis & The Light Stone (`:ch8_caldera`, `:ch8_lightstone`).** Under Cindervault, Meridian's Dr. Percival Quent overdraws the Flame Plate while a Hammer zealot clamps a violet-sparking **Plate Splitter** straight onto the magma conduit (`GO_LET_THEM_LISTEN`). Afterward, **Dominar Hrothgar** closes the eastern passes as war drums sound.
- **Part B — The Ironreach Warden Conclave & The Mourner Unmasked (`IRON-1`).** Gym 1 mentor **Kaito Ren** hosts the Accord Conclave in Nadir's Iron Pit (**no second Kaito gym!**). During the Mandate vote, Sable's obsidian **Plate Splitter** half-shatters the Fist Plate (`GO_PULL_THE_NAIL`); the Mourner throws himself between the crystal and Juno shielding young Nell — his carved bark mask cracks in two, revealing **Rowan Ashby**! Through the smoke you make Act II's defining choice: **save Teo Reyes or chase Sable for her Meridian Special Accounts comm-device** (⚑ `:ch9_teo_sable`).

### Order of events

**Part A — Cindervault & Gym 8 (Brann Holloway)**

1. **Sulfur Road (640, 641, 650, 658, 652):** Surf across **Lake Sallow (641)** with Larch, pass **Scaldwater (650)** truce-baths and **Lantern Isle (658)**, and speak true at the **Pyre Road Oath-Gate (652)**.
   - *Side trip:* **Bob** runs a bait shack on **Lantern Isle (658)**. Beat his crew on the **Underwater** field (Patrick, Squidward, Sandy, Jellyfish, Gary and Mr. Krabs, Lv 53-55; losing is fine) and his shop opens: Prism Scale, Deep Sea Tooth and Scale, Dragon Scale, King's Rock, Water Stone, Helix and Dome Fossils. First Prism Scale free (`SQ_BOB`).
2. **Cindervault (240–249):** Comedy scene **"The Hug"** with **Warden Brann Holloway**; meet **Dominar Hrothgar** and **Sigrun Ashfall** in Hearthguild Hall (244).
3. **The Caldera Crisis (Slag Ward 249 & Tap Chamber 255):** `Prismfall.checkpoint`. Dr. Percival Quent taps the magma pipe while Brother Wick pulls a sluice hose and a Hammer zealot brandishes a **Plate Splitter**. ☠ **`GO_LET_THEM_LISTEN` "Let Them Listen"**: take the zealot's Plate Splitter and trigger it on the conduit! Knock it clear instead, battle **Dr. Quent** (`MERIDIAN_QUENT` v0) and calm the enraged caldera surge. ⚑ **`:ch8_caldera`**: *vent* (`HOLLOW+2 MERIDIAN-1 RES+1`) / *dampers* (`MERIDIAN+2 VOSS+1 RES-1`) / *shutdown* (`ACCORD+2 MERIDIAN-3`). ⚑ **`:ch8_lightstone`**: give the Light Stone to *Hearthguild* / *Wyrmrest* (`SIGRUN+2 ACCORD+1`, helps sway Hrothgar in Ch19!) / *Dominar* (`SIGRUN-2 ACCORD-1`, costs Brann's Consent; combined with `:ch8_caldera == :dampers` this silently arms **Ruin Seed 5 `:RUIN_SEED_CALDERA`**!).
4. **Gym 8 — Cindervault Foundry (250–253):** Solve the pour-and-quench crucible puzzle and defeat **Warden Brann Holloway** (`:VOLCANIC`, Singles, **Cap 56**, **Mega Camerupt**!). Win the **Anvil Seal (Badge 8)**, **TM61 Will-O-Wisp**, and **Act III Level Cap 56 → 60**! Over drinks afterward, Brann lets slip that he reset the Sovereign's Crown stone ten years ago and it was smaller than it should have been.
5. **War Drums & Ashmarch Farewell:** Hrothgar's herald blames Zenith and shuts the eastern passes. Say goodbye to Larch on the **Ashmarch (660)** and follow the **Ironway (661)** → **Candle Down (602)** → **Long Drop (672)** into **Ironreach**.

**Part B — Ironreach Conclave (NO New Gym — Hosted by Kaito Ren!)**

6. **Ironreach (260–265) & Conclave Roll-Call:** Every Warden gathers in Kaito Ren's Iron Pit (263) to vote on the Mandate. **Odessa Gale** lands her skiff on the Pit rim and hands you **HM02 Fly** (usable immediately with 8 badges!).
7. **Ironreach Open ("The Bracket") & K4:** Fight through the tournament bracket to face **Kestrel Vane (K4)** in the Pit final (`:COLOSSEUM`). *(Win cleanly — your 4th straight Kestrel win — to keep the Secret K5 Gauntlet unlocked!)*
8. **Old Aurel Shafts (265) & `GO_PULL_THE_NAIL`:** Wenlow catches up with childhood friend Teo below the Pit. At high Hollow Standing, Sable offers you an obsidian **Plate Splitter** (`Prismfall.checkpoint`). ☠ **`GO_PULL_THE_NAIL` "Pull the Nail"**: plant Sable's Plate Splitter on the Fist Plate reliquary inside the Bleed.
9. **The Attack & Unmasking (`263` → `264 The Reliquary`, `IRON-1`):** During the vote, lights cut; **Tag Battle: PC + Kestrel vs Sable + Hammer Captain Brisk** (`:COLOSSEUM`). Chase Sable into the Reliquary (264) and battle **The Mourner** (`HOLLOW_MOURNER`, 2-bar/3-bar Trevenant boss) trying desperately to stop the Splitter. The Fist Plate half-shatters; Trevenant walls off Juno and Nell, and the Mourner's bark mask splits: **Rowan Ashby**! Only you can walk into the Bleed to pull him out while Valen watches.
10. ⚑ **`:ch9_teo_sable` (MAJOR ACT II CHOICE):** *save Teo* (`TEO_SAVED`, `MARISOL+4 HOLLOW+1 RES+1`, Teo lives with glassed fingers) / *chase Sable* (`IRONREACH_EVIDENCE`, `MARISOL-4 ACCORD+1 RES-1`, chase battle for her Meridian Special Accounts comm-device enabling public exposure of Kroll in Ch13 — **Teo dies in the Bleed** and silently arms **Ruin Seed 2 `:RUIN_SEED_EBBMOUTH`**!).
11. Meridian takes Rowan into Mandate custody. ⚑ **`:ch9_rowan_words`**: *why* / *look after Juno* (`ROWAN+2 JUNO+1`) / *silent* (`ROWAN+1`). Valen crosses the Pit: *"Come to Verdance. There's a seat to fill."*
12. *Optional post-Conclave:* **Garret cameo** (`FESTIVAL_GARRET` v1, *Two Lucarios*, `NA_GARRET`, `S183`) in the lower shafts (263/265) and Kaito's Pit puzzle halls (`271–275`, optional mastery/trainers!).
13. **Interlude II — "The Bride Tree" (Play as Rowan, Heartgarden 294):** Dawn before the Conclave — Rowan waters Aunt Elin, seals his Warden's ring and testament for Valen, and lifts the carved bark mask. **END OF ACT II.**

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| Leechman's Walk (640) | Swamp (`:SWAMP`) | Grass: Ekans 44–48, Gulpin 44–48, Stunky 44–48, Salandit 44–48, Bellsprout 44–48, Foongus 44–48, Shroodle 44–48, Toedscool 44–48, Croagunk 44–48, Seviper 44–48, Zangoose 44–48, Lombre 44–48, Carnivine 45–48; Surf: Wooper 44–49, Lombre 44–49, Skrelp 44–49, Mareanie 44–49, Quagsire 44–49; Old Rod: Magikarp 43–47, Qwilfish 43–47; Good Rod: Qwilfish 44–48, Skrelp 44–48, Corphish 44–48 |
| Lake Sallow (641) | Cinderglass (`:ASHEN_WASTE`) | Grass: Salandit 45–49, Numel 45–49, Scraggy 45–49, Charcadet 45–49, Pansear 45–49, Croagunk 45–49, Maschiff 45–49, Grimer 45–49, Houndour 45–49, Marill 45–49, Capsakid 45–49, Buneary 45–49; Surf: Surskit 45–49, Ducklett 45–49, Buizel 45–49, Marill 45–49, Masquerain 45–49, Psyduck 45–49; Old Rod: Magikarp 43–47, Goldeen 43–47; Good Rod: Goldeen 44–48, Poliwhirl 44–48, Basculin 44–48, Feebas 44–48 |
| Scaldwater (650) | Cinderglass (`:ASHEN_WASTE`) | _no wild encounters_ |
| Lantern Isle (658) | Beach (`:BEACH`) | Grass: Trumbeak 46–50, Steenee 46–50, Rockruff 46–50, Fomantis 46–50, Passimian 46–50, Oranguru 46–50, Comfey 46–50, Stufful 46–50, Minior 46–50, Tropius 46–50, Komala 46–50, Alolan Exeggutor 47–50, Turtonator 47–50, Drampa 47–50; Surf: Tentacool 46–50, Wingull 46–50, Pyukumuku 46–50, Mareanie 46–50, Wishiwashi 46–50, Mantyke 46–50; Old Rod: Magikarp 43–48, Wishiwashi 43–48; Good Rod: Wishiwashi 46–51, Bruxish 46–51, Corsola 46–51, Alomomola 46–51 |
| The Pyre Road (652) | Cinderglass (`:ASHEN_WASTE`) | _no wild encounters_ |
| Cindervault - Forge Terraces (240) | Volcanic (`:VOLCANIC`) | _no wild encounters_ |
| Hearthguild Hall (244) | none | _no wild encounters_ |
| Pyre Keep - Dragon Roosts (248) | Dragon's Den (`:DRAGONS_DEN`) | _no wild encounters_ |
| The Cinderhorn 1F (664) | Volcanic (`:VOLCANIC`) | Cave: Slugma 49–53, Numel 49–53, Carkol 49–53, Torkoal 49–53, Magby 49–53, Heatmor 49–53, Geodude 49–53, Golbat 49–53, Lairon 49–53, Charcadet 49–53, Durant 49–53, Larvesta 49–53 |
| The Cinderhorn 2F (665) | Volcanic (`:VOLCANIC`) | Cave: Magcargo 51–54, Charcadet 51–54, Coalossal 51–54, Camerupt 51–54, Magmar 51–54, Lairon 51–54, Graveler 51–54, Heatmor 51–54, Centiskorch 51–54, Durant 51–54, Turtonator 51–54, Druddigon 51–54, Larvesta 51–54 |
| The Cinderhorn Caldera (666) | Volcanic (`:VOLCANIC`) | Grass: Salandit 52–55, Magmar 52–55, Camerupt 52–55, Torkoal 52–55, Centiskorch 52–55, Magcargo 52–55, Turtonator 52–55, Lairon 52–55, Houndoom 52–55, Druddigon 52–55, Carkol 52–55, Larvesta 52–55 |
| The Ashmarch (660) | Cinderglass (`:ASHEN_WASTE`) | Grass: Slugma 48–52, Numel 48–52, Growlithe 48–52, Houndour 48–52, Fletchinder 48–52, Carkol 48–52, Sizzlipede 48–52, Capsakid 48–52, Torkoal 48–52, Skarmory 49–52, Magby 48–52, Heatmor 48–52, Charcadet 48–52 |
| The Ironway (661) | Mountain (`:MOUNTAIN`) | Grass: Teddiursa 50–54, Mienfoo 50–54, Primeape 50–54, Gligar 50–54, Pancham 50–54, Scraggy 50–54, Salandit 50–54, Torkoal 50–54, Flamigo 50–54, Throh 50–54, Sawk 50–54, Cyclizar 50–54, Noibat 50–54, Druddigon 51–54 |
| The Cinderglass Barrens (662) | Cinderglass (`:ASHEN_WASTE`) | Grass: Numel 49–53, Carkol 49–53, Krokorok 49–53, Torkoal 49–53, Vibrava 49–54, Camerupt 49–54, Heatmor 49–53, Sandaconda 49–54, Hippopotas 49–53, Magcargo 51–54, Naclstack 49–53, Druddigon 50–54, Turtonator 49–54, Larvesta 49–53 |
| Glasswake (670) | Cinderglass (`:ASHEN_WASTE`) | _no wild encounters_ |
| The Long Drop (672) | Back Alley (`:BACK_ALLEY`) | _no wild encounters_ |
| The Wyrmtongue (673) | Volcanic (`:VOLCANIC`) | _no wild encounters_ |
| Ironreach (260) | New Moon (`:NEW_MOON`) | _no wild encounters_ |
| The Iron Pit (263) | Colosseum (`:COLOSSEUM`) | _no wild encounters_ |
| The Reliquary (264) | none | _no wild encounters_ |
| Old Aurel Shafts (265) | none | _no wild encounters_ |

**Compiled map pickups & route trainers:**

**Leechman's Walk (640):**

- **Items:** Black Sludge (17,23) · Stench Gland (49,41) · Full Heal (71,24)
- **Hidden items:** Big Mushroom (Hidden 640 BigMushroom, 45,22)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Fisherman Gil**: Clauncher 46, Clamperl 47, Hisuian Qwilfish 48, Lanturn 49
    - **Pokémon Ranger Fenella**: Quilladin 46, Servine 47, Carnivine 48, Victreebel 49
    - **Cue Ball Brakk**: Croagunk 46, Primeape 47, Crawdaunt 48, Skuntank 49
    - **Bug Catcher Midge**: Lokix 47, Seviper 48, Swalot 49

**Lake Sallow (641):**

- **Items:** Water Stone (69,38) · Damp Rock (28,46) · Ultra Ball (8,34)
- **Hidden items:** Big Pearl (Hidden 641 BigPearl, 46,25)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Swimmer Dale**: Ducklett 47, Slowpoke 48, Poliwhirl 49
    - **Swimmer Nerys**: Azumarill 47, Lumineon 48, Kingler 49
    - **Fisherman Pike**: Seadra 47, Seaking 48, Araquanid 49
    - **Sailor Madoc**: Frogadier 46, Quaxwell 47, Masquerain 48, Swanna 49
    - **Tuber Finn**: Feebas 47, Zangoose 48, Basculin 49

**Scaldwater (650):**

- **Items:** Heat Rock (60,45) · Revival Herb (52,42)
- **Hidden items:** Lava Cookie (Hidden 650 LavaCookie, 14,16)

**Lantern Isle (658):**

- **Items:** Sun Stone (12,24) · Net Ball (58,22) · Shell Bell (50,41)
- **Hidden items:** Pearl String (Hidden 658 PearlString, 28,41)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Tuber Kiki**: Prinplup 47, Pyukumuku 48, Dewott 49
    - **Swimmer Leilani**: Wishiwashi 46, Wartortle 47, Drizzile 48, Sharpedo 49
    - **Beauty Noelani**: Fomantis 46, Steenee 47, Grovyle 48, Tropius 49, Alolan Exeggutor 49
    - **Bird Keeper Keoni**: Swablu 46, Corvisquire 47, Minior 48, Toucannon 49
    - **Fisherman Makoa**: Mantyke 45, Carvanha 47, Seel 48

**The Pyre Road (652):**

- **Items:** Charcoal (58,46) · Heat Rock (24,12)
- **Hidden items:** Hyper Potion (Hidden 652 HyperPotion, 71,28)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Tamer Kael**: Vulpix 46, Pansear 47, Braixen 48, Paldean (Blaze Breed) Tauros 48, Crocalor 49
    - **Burglar Scorch**: Fletchinder 47, Charmeleon 48, Quilava 49
    - **Lass Asha**: Darumaka 47, Magby 48, Litleo 49
    - **Cool Trainer Varro**: Raboot 47, Torracat 48, Camerupt 49

**Cindervault - Forge Terraces (240):**

- **Items:** Heat Rock (39,9)

**Pyre Keep - Dragon Roosts (248):**

- **Items:** Dragon Gem (6,5) · Max Potion (27,11)

**The Cinderhorn 1F (664):**

- **Items:** Fire Stone (47,11) · Hyper Potion (7,29)
- **Hidden items:** Magmarizer (Hidden 664 Magmarizer, 15,12)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Black Belt Ragnar**: Emboar 53, Blaziken 54, Infernape 55
    - **Hiker Magda**: Lairon 53, Magcargo 54, Golem 55

**The Cinderhorn 2F (665):**

- **Items:** Max Potion (47,43) · Flame Orb (11,22)
- **Hidden items:** Heat Rock (Hidden 665 HeatRock, 43,22)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Super Nerd Wendel**: Ponyta 53, Heatmor 54, Ceruledge 55

**The Cinderhorn Caldera (666):**

- **Items:** TM26 Earthquake (16,25) · Sunscale (16,23)
- **Hidden items:** Full Restore (Hidden 666 FullRestore, 27,12)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Cool Trainer Dorn**: Salazzle 53, Simisear 54, Magmortar 55

**The Ashmarch (660):**

- **Items:** Fire Gem (38,12) · Ultra Ball (76,12)
- **Hidden items:** Max Potion (Hidden 660 MaxPotion, 14,12)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Tuff**: Slugma 51, Hisuian Growlithe 51, Charcadet 52, Houndoom 53
    - **Camper Embry**: Growlithe 50, Scovillain 51, Magmar 52, Armarouge 53
    - **Bird Keeper Vesna**: Noctowl 51, Skarmory 52, Talonflame 53

**The Ironway (661):**

- **Items:** Protective Pads (12,13) · Hyper Potion (55,13)
- **Hidden items:** Nugget (Hidden 661 Nugget, 48,34)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Bruna**: Anorith 51, Lileep 52, Bastiodon 53
    - **Engineer Jory**: Klink 50, Ferroseed 51, Pincurchin 52, Togedemaru 53
    - **Crush Girl Kerra**: Scraggy 51, Sawk 52, Throh 53

**The Cinderglass Barrens (662):**

- **Items:** Fire Stone (22,65) · Ground Gem (104,65) · Ember Shell (53,32) · Dusk Ball (112,26)
- **Hidden items:** Stardust (Hidden 662 Stardust, 74,38)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ruin Maniac Varrick**: Solrock 51, Garganacl 52, Hippowdon 53
    - **Biker Slag**: Krokorok 51, Clodsire 52, Nidoking 53
    - **Poké Maniac Gideon**: Axew 50, Vibrava 51, Tyrunt 52, Dipplin 53

**Glasswake (670):**

- **Items:** Sun Stone (69,41) · Fire Gem (14,46)
- **Hidden items:** Star Piece (Hidden 670 StarPiece, 56,39)

**The Long Drop (672):**

- **Items:** Iron Ball (15,96) · Max Potion (49,96) · Ultra Ball (47,37)
- **Hidden items:** Nugget (Hidden 672 Nugget, 32,114)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Burglar Latch**: Varoom 51, Tinkatuff 52, Drapion 53
    - **Cue Ball Dregs**: Meditite 51, Scraggy 52, Toxicroak 53
    - **Gambler Marlow**: Loudred 51, Absol 52, Krookodile 53

**The Wyrmtongue (673):**

- **Items:** Heat Rock (60,17) · Ultra Ball (10,22)
- **Hidden items:** Star Piece (Hidden 673 StarPiece, 56,39)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Sailor Marek**: Kabuto 51, Omanyte 52, Wailmer 53
    - **Fisherman Ostap**: Finizen 51, Wailmer 52, Swanna 53
    - **Cool Trainer Ilka**: Goomy 51, Fraxure 52, Gabite 53

**Ironreach (260):**

- **Items:** Protein (11,32) · Ultra Ball (40,22)

**The Iron Pit (263):**

- **Items:** Muscle Band (4,11) · Max Potion (36,14)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Gym Leader Garret**: Hariyama 96, Scrafty 97, Breloom 98, Pangoro 98, Sirfetch'd 99, Lucario 100
    - **Gym Leader Garret**: Hariyama 42, Scrafty 43, Breloom 44, Pangoro 44, Sirfetch'd 45, Lucario 46

### Key battles

**Dr. Percival Quent** (`MERIDIAN_QUENT` v0, Cindervault Tap Chamber, `:VOLCANIC`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Pelipper | 55 | Damp Rock | Drizzle | Scald, Hurricane, U-turn, Roost |
| Bronzong | 55 | Red Card | Heatproof | Stealth Rock, Gyro Ball, Earthquake, Explosion |
| Magneton | 56 | Eviolite | Sturdy | Thunder, Flash Cannon, Volt Switch, Tri Attack |
| Castform | 56 | Focus Sash | Forecast | Weather Ball, Thunder, Hurricane, Ice Beam |
| Rotom (Wash Rotom) | 57 | Rindo Berry | Levitate | Hydro Pump, Thunder, Will-O-Wisp, Volt Switch |
| Porygon2 "Probe" | 58 | Eviolite | Download | Tri Attack, Ice Beam, Thunder, Recover |

*Bag: Hyper Potion, Hyper Potion; IV 31/31,31,31,0,31,31.*

- **Hard:** Pelipper 56 @Damp Rock, Bronzong 56 @Red Card, Magneton 57 @Eviolite, Castform 57 @Focus Sash, Rotom (Wash Rotom) 58 @Rindo Berry, Porygon2 59 @Eviolite
- **Casual:** Bronzong 54 @Sitrus Berry, Magneton 54 @Sitrus Berry, Porygon2 56 @Sitrus Berry

*Field note:* His Bronzong's Damp Rock Rain Dance acts as "the dampers", quenching `:VOLCANIC` into `:ASHEN_WASTE` (Cinderglass).

**Gym 8 — Warden Brann Holloway** (Fire, `:VOLCANIC`, Singles, **Cap 56**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Torkoal | 54 | Heat Rock | Drought | Lava Plume, Solar Beam, Earth Power, Clear Smog |
| Camerupt | 54 | Cameruptite | Magma Armor | Lava Plume, Earth Power, Rock Slide, Stealth Rock |
| Magmortar | 55 | Shuca Berry | Flame Body | Flamethrower, Thunderbolt, Solar Beam, Scorching Sands |
| Arcanine | 55 | Shuca Berry | Intimidate | Flare Blitz, Wild Charge, Extreme Speed, Roar |
| Ceruledge | 56 | Focus Sash | Flash Fire | Bitter Blade, Shadow Claw, Shadow Sneak, Swords Dance |
| Coalossal "Anvil" | 57 | Passho Berry | Steam Engine | Tar Shot, Heat Crash, Stone Edge, Smack Down |

*Bag: Mega Ring, Hyper Potion, Hyper Potion; IV 31.*

- **Hard:** Torkoal 55 @Eject Pack, Camerupt 56 @Cameruptite, Magmortar 56 @Shuca Berry, Arcanine 57 @Choice Scarf, Ceruledge 57 @Focus Sash, Coalossal 58 @Weakness Policy
- **Casual:** Torkoal 51 @Sitrus Berry, Magmortar 52 @Charcoal, Arcanine 52 @Sitrus Berry, Coalossal 53 @Sitrus Berry

*Field note:* `:VOLCANIC` boosts Fire ×1.5, weakens Ice ×0.5, superheats Rock moves, and lets quakes prime an end-of-round eruption. **Mega Camerupt** (your first NPC Mega Evolution!) primes the volcano when it Mega Evolves. Two big Water/Ice hits, Rain, or Sand quench the floor into **Cinderglass (`:ASHEN_WASTE`)**, where Coalossal "Anvil" still thrives!
*Tip:* Bring Water and Ground (`Surf`, `Scald`, `Earth Power`, `Earthquake`), quench the volcano early so Torkoal/Arcanine/Ceruledge lose their ×1.5 Fire nuke, and don't let **Ace Coalossal (Lv 56)** trigger Steam Engine or Weakness Policy recklessly.

**K4 — Kestrel Vane, Ironreach Open Final** (`:COLOSSEUM`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 54 | Sharp Beak | Intimidate | Brave Bird, Close Combat, Quick Attack, U-turn |
| Krookodile | 55 | Yache Berry | Moxie | Knock Off, Earthquake, Stone Edge, Taunt |
| Scizor | 55 | Occa Berry | Technician | Bullet Punch, U-turn, Dual Wingbeat, Swords Dance |
| Zweilous | 56 | Eviolite | Hustle | Crunch, Dragon Rush, Body Slam, Taunt |
| Doublade | 56 | Eviolite | No Guard | Iron Head, Shadow Sneak, Sacred Sword, Swords Dance |
| **Starter**† | 57 | Charti Berry | Blaze | (regenerated for the swapped species) |

*Bag: Hyper Potion, Hyper Potion; IV 31.*

- **Hard:** Staraptor 55 @Sharp Beak, Krookodile 56 @Yache Berry, Scizor 56 @Occa Berry, Zweilous 57 @Eviolite, Doublade 57 @Eviolite, Starter 58 @Charti Berry
- **Casual:** Staraptor 52 @Sharp Beak, Scizor 52 @Metal Coat, Doublade 53 @Eviolite, Starter 53 @Sitrus Berry

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* Don't feed `:COLOSSEUM` knockouts early to **Staraptor** or **Krookodile**; Fire answers **Scizor** and Eviolite **Doublade** cleanly.

**Sable & Hammer Captain Brisk** (Tag Battle with Kestrel, `:COLOSSEUM`)

- **Sable:** Skuntank 56 @Stench Gland, Toxicroak 57 @Focus Sash, Drapion 58 @Shuca Berry (chase battle uses Drapion 58 @Scope Lens)
- **Brisk:** Ariados 54 @Spinner's Spool, Venomoth 55 @Coba Berry, Scolipede 56 @Shuca Berry

**The Mourner (Rowan Ashby)** (`HOLLOW_MOURNER`, Ironreach Reliquary 264, `:COLOSSEUM` → `:BLEED`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Shiftry | 57 | Focus Sash | Chlorophyll | Fake Out, Leaf Blade, Sucker Punch, Tailwind |
| Cacturne | 57 | Coba Berry | Water Absorb | Spiky Shield, Sucker Punch, Seed Bomb, Destiny Bond |
| Gourgeist | 58 | Occa Berry | Frisk | Poltergeist, Seed Bomb, Will-O-Wisp, Leech Seed |
| Chandelure | 58 | Colbur Berry | Flash Fire | Shadow Ball, Flamethrower, Energy Ball, Will-O-Wisp |
| Dusknoir | 59 | Red Card | Frisk | Poltergeist, Shadow Sneak, Will-O-Wisp, Pain Split |
| Trevenant "Glasswood" | 60 | Sitrus Berry | Harvest | Horn Leech, Poltergeist, Will-O-Wisp, Protect |

*Bag: Hyper Potion, Hyper Potion; IV 31.*

- **Hard:** Shiftry 58 @Focus Sash, Cacturne 58 @Coba Berry, Gourgeist 59 @Occa Berry, Chandelure 59 @Colbur Berry, Dusknoir 60 @Red Card, Trevenant 61 @Sitrus Berry
- **Casual:** Shiftry 53 @Sitrus Berry, Trevenant 54 @Sitrus Berry

*Boss note:* Ace **Trevenant "Glasswood"** (`MOURNER_TREVENANT`) is a **2-bar boss** (Hard: 3 bars) that cures status, clears stat drops, raises Defense and roots itself (`Ingrain`) on every break. Fire, Flying, Ice, Ghost and Dark break through its defensive stall.

**Optional Cameo — Garret (Desolation)** (`FESTIVAL_GARRET` v1, Ironreach shafts 263, `:COLOSSEUM`, `NA_GARRET`, `S183`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Hariyama | 42 | Flame Orb | Guts | Close Combat, Knock Off, Bullet Punch, Heavy Slam |
| Scrafty | 43 | Leftovers | Intimidate | Drain Punch, Knock Off, Bulk Up, Fake Out |
| Breloom | 44 | Life Orb | Technician | Mach Punch, Bullet Seed, Rock Tomb, Spore |
| Pangoro | 44 | Assault Vest | Iron Fist | Drain Punch, Knock Off, Ice Punch, Bullet Punch |
| Sirfetch'd | 45 | Leek | Steadfast | Meteor Assault, Close Combat, Brave Bird, Knock Off |
| Lucario | 46 | Life Orb | Justified | Swords Dance, Close Combat, Meteor Mash, Extreme Speed |

*Bag: Hyper Potion, Hyper Potion; IV 24.*

- **Hard:** Hariyama 43 @Flame Orb, Scrafty 44 @Leftovers, Breloom 45 @Life Orb, Pangoro 45 @Assault Vest, Sirfetch'd 46 @Leek, Lucario 46 @Life Orb
- **Casual:** Hariyama 39 @Sitrus Berry, Scrafty 40 @Leftovers, Breloom 41 @Sitrus Berry, Pangoro 41 @Assault Vest, Sirfetch'd 42 @Leek, Lucario 43 @Life Orb

### Side quests

- **Too Loud for the Choir** (`AS_OCTAVE_TOO_LOUD`, The Trial by Flames · Rec. Lv 38). Forte of the Octave, the Crucible on the caldera rim, Cindervault (240). Unlock: Badges ≥ 6. Writ of Flame: a Choir singer wants a Writ. The Crucible will hear her if she brings a second. Reward: ₽2000, Heat Rock; +3 pts.
- **Pit Ringer** (`NA_PIT_RINGER`, The Gutter Book · Rec. Lv 41). the Iron Pit announcer, the Iron Pit, Ironreach (263). Unlock: Badges ≥ 7. An unlicensed pit in the old mine shafts: six fights, no breaks, and the house brings a brass formation for the last one. Reward: Falinks Lv 38 (Defiant); +4 pts.
- **Lamplighter Kids** (`NA_LAMPLIGHTER_KIDS`, The Gutter Book · Rec. Lv 40). Pip's friend from the lamp-runners, Ironreach (260). Unlock: Badges ≥ 7. Three lamp-runner children went into the old sumps after a rumour of treasure. Their lamps are running out. Reward: Exp. Candy M ×3; +3 pts.
- **Two Lucarios** (`NA_GARRET`, The Gutter Book · Rec. Lv 46). Six-Fingers Ottoline, Ironreach's lower shafts (263). Unlock: S123 CH9_CONCLAVE_DONE. A foreign trainer is asking every pit-fighter in Ironreach the same question about his Lucario. Reward: Black Belt; +3 pts.
- **Seven Bouts** (`AS_SEVEN_BOUTS`, The Trial by Flames · Rec. Lv 38). Legate Varra Kosk, the Crucible, Cindervault (240). Unlock: Badges ≥ 6. The Crucible's entry rite: seven legion fighters, back to back, on the caldera floor. No items. No healing. No complaining. Reward: Charcoal, Fire Stone; +4 pts.
- **The Lava-Tube Terror** (`AS_DRUDDIGON`, The Trial by Flames · Rec. Lv 40). a Hearthguild smith, The Cinderhorn (664). Unlock: Badges ≥ 6. A Druddigon has made the Cinderhorn lava tubes its own. Three smiths' Pokemon came back scorched. The Legion wants it beaten, not killed. Reward: Druddigon Lv 37 (Rough Skin); +4 pts.
- **Adequate Swords** (`AS_ADEQUATE_SWORDS`, The Trial by Flames · Rec. Lv 38). the owner of ADEQUATE SWORDS, Cindervault market, the Forge Terraces (240). Unlock: Badges ≥ 6. A rival shop has opened across the lane: EXCELLENT SWORDS. The owner of ADEQUATE SWORDS suspects a lie. Lying is a crime. Reward: Metal Coat; +2 pts.
- **Afraid of Heights** (`AS_AFRAID_OF_HEIGHTS`, The Trial by Flames · Rec. Lv 40). Recruit Tamm, the Dragon Roosts, Pyre Keep (248). Unlock: Badges ≥ 6. A dragon-rider recruit is afraid of heights and has been assigned a Trapinch 'until he's ready'. He has been not-ready for two years. Reward: Noibat Lv 36 (Infiltrator); +3 pts.
- **Ashes Home** (`AS_ASHES`, The Trial by Flames · Rec. Lv 37). the Legion quartermaster, Scaldwater (650). Unlock: Badges ≥ 6. A Nadir-born legionnaire died at the caldera. His Houndour won't leave his urn. Somebody has to carry both of them home to Scaldwater. Reward: Houndour Lv 34 (Flash Fire); +4 pts.
- **The Egg Run** (`AS_EGG_RUN`, The Trial by Flames · Rec. Lv 42). the Roost-mistress, the Dragon Roosts, Cindervault (248). Unlock: Badges ≥ 7. Carry a warm dragon egg across the Cinderhorn to the far roost. Egg-hunters know the route. The egg must not get cold. Reward: Axew Lv 1; +4 pts.
- **The Trial of Truth** (`AS_TRIAL_OF_TRUTH`, The Trial by Flames · Rec. Lv 41). Herald Pyke, the Hall of Oaths, Pyre Keep (247). Unlock: Badges ≥ 6 and S120 CH8_CALDERA_DONE and var(129) >= 7. Ashkaar judges a lie by combat. A Legion officer swears that on the night of the caldera crisis the Dominion's hands were clean. You were there. Reward: Flame Orb; +4 pts.
- **The Heavy Latch** (`CB_KAITO_2`, The Trial by Flames · Rec. Lv 55). Warden Kaito, Ironreach Conclave (260). Unlock: Badges ≥ 7. Spar with Kaito and Riolu in Ironreach as an iron mine gate clangs shut — awakening Kaito's Marrowgate memory. Reward: Expert Belt; +3 pts.

- **The Eevee Octave (Singer 6/8 — Forte, `AS_OCTAVE_TOO_LOUD`):** duel at Cindervault Crucible (240): Carkol 50 @Oran Berry, Flareon 51 @Sitrus Berry.

**Event Pokémon this chapter:**

- **Deino** Lv 1: egg, The Crucible, Cindervault.
- **Falinks** Lv 38 (Defiant): boss, the Iron Pit, Ironreach.
- **Druddigon** Lv 37 (Rough Skin): boss, The Cinderhorn lava tubes.
- **Noibat** Lv 36 (Infiltrator): gift, the Dragon Roosts, Cindervault.
- **Houndour** Lv 34 (Flash Fire): gift, Scaldwater.
- **Axew** Lv 1: egg, the far roost, the Cinderhorn.
- **Sableye** Lv 40 (Prankster): battle, Ironreach Flooded Sumps.

### Gym 8 — Cindervault Foundry (Brann Holloway)

- **Puzzle (6/10, "pour, then quench"):** Pour crucibles into empty trenches (making molten channels); quench once to forge an iron bridge; unquenched molten channels drain into the mould downstairs when you take the slag chute!
  - **Verified Solution:** pour **K3 → X1, K1 → X2, K2 → X3** (aim spouts first) → **quench X2 only** → take chute **C1** (X1 and X3 drain downstairs as iron bridges M1 and M3) → below, cross **M1** → ladder **H** back up to mid1 → cross iron **X2** → mid2 → chute **C2** → below, cross **M3** → ladder up to north band and Brann's forge!

- **Gym Trainers:**
- **Camper Flint**: Litwick 49, Salazzle 50, Scovillain 51 *(map 250)*
- **Engineer Garran**: Quilava 49, Carkol 50, Ponyta 51 *(map 251)*
- **Black Belt Ivar**: Combusken 49, Monferno 50, Pignite 51 *(map 251)*
- **Engineer Oda**: Monferno 49, Crocalor 50, Pignite 51 *(map 252)*
- **Cool Trainer Dain**: Numel 49, Darmanitan 50, Cinderace 51 *(map 252)*
- **Channeler Thessaly**: Slugma 49, Litwick 50, Talonflame 51 *(map 254)*
- **Badge / Seal:** **Anvil Seal (Badge 8)**. **TM35 Flamethrower.**
- **Level cap after:** **60** (Act III cap).
- **Field move unlocked:** **Fly (HM02)** delivered by Odessa Gale at the Ironreach Conclave (usable immediately with 8 badges!).
- **Optional Iron Pit Puzzle Halls (`271–275`):** Pursuer-step martial arts challenge (*Sparring Floor 271*, *Rope Ring 272*, *Gauntlet 273*, *Marrowgate Door 275*) remains open in Ironreach for bonus trainers & lore!

---

# Act III — Fault Lines

*The Meridian Mandate is now realm-wide: Directorate checkpoints guard every border, and every Pokémon Center scanner flashes `"Fellowship Priority Guest"` at your `NULL` reading. Traveling crew shifts across Act III: **PC + Rook** (Ch10) → **PC + Juno + Rook** (Ch11) → **PC + Larch + Odessa** (Ch12) → **PC + Ilsa + Juno** (Ch13).*

## Chapter 10 — "The Seat That Blooms"

*Maps: The Root Road — Tailings (692), Rootdeep (680), Lanternroot (690), Prism Falls (681), Briarway (693), Grudgestone Quarry (684/685), Echo Coliseum (688); Branch maps — Hollow Sanctuary (698) or Meridian Black Site (699); Verdance (280–297: Market Terraces 280, Briar Hall 285–287, Heartgarden Gym 290–294, Cathedral of the Evergreen 295, Rootward 296, Bride Bower 297), Bride Grove (708), Royal Chase (682). Script: `story/28_SCRIPT_CH10.md`. **Gym 9 (Cap 60 → 64).** Traveling crew: **PC + Rook (+ Tamsin & Juno in Verdance)**.*

### Key events

- **Juno Becomes Warden (`J3`).** Rowan's sealed testament names Juno his heir, and in the Bride Grove the Meadow Plate accepts her against Queen Maelis's Thornguard and Meridian's delegate.
- **The Loyal Three & Ogerpon (`:ch10_ogre`, `GO_LOYAL`).** Multi-bar boss battle against Okidogi, Munkidori and Fezandipiti wearing Sweetrot-pink collars — breaking Elowen's 300-year founding myth open.

### Order of events

1. **The Root Road (692 → 693):** Climb the Tailings and Rootdeep ore-lift to Lanternroot.
2. **Lift Road Standing Branch:** *High Hollow Standing:* visit **Hollow Sanctuary (698)** in Grudgestone Quarry (Wick teaches the missing verse of the Hymn early). *High Meridian Standing:* Calla shows you **Meridian Black Site (699)** and **Project NULL** (`Type: Null` in a cradle; ⚑ **`:ch10_null`**: take or leave, setting `S180` for post-game `PG_TYPENULL`!). *Neither:* Nadir refugees climbing out of the Sump.
3. **Prism Falls (681, `:RAINBOW`, Surf for hidden Blastoisinite!)** → **Briarway (693)** → **Verdance (280–297).**
4. **Verdance & The Bride Tree:** Flowers choke every cobble while nothing rots beneath. Queen Maelis's Thornguard occupy the Heartgarden (`S165`); **Tamsin** arrives from Briarwick to stand with Juno (forming the Greenward bloc, and reuniting warmly with Rook!). Under the **Bride Tree**, if you saw Ama's eyes move in Ch8, tell Juno so she speaks to Aunt Elin.
5. **The Bride Grove (708) & Boss — The Loyal Three:** Guide Juno through the Bleed Veil where **Ogerpon** has guarded Elin's tree since AF 288. **Okidogi, Munkidori and Fezandipiti** attack in Sweetrot collars. ⚑ **`:ch10_ogre`**: *stand with Ogerpon* (`OGERPON_TRUSTED`, `RES+1 JUNO+1`; Ogerpon fights beside you and joins Juno's Festival team!) / *stand with the Loyal Three* (☠ **`GO_LOYAL` "Loyal"**) / *hesitate* (`RES-1`; solo fight, Ogerpon leaves distrustful). `S127`.
6. **Gym 9 — Heartgarden Gym (`290–294`, J3):** Defeat **Warden Juno Hale** (`:FLOWER_GARDEN`, Singles, **Cap 60**, `S125`). Win the **Bloom Seal (Badge 9)**, **TM19 Giga Drain**, and **Level Cap 60 → 64**!
7. **Juno's First Act & Royal Chase (682):** Juno rejects Meridian's Lattice and orders the Thornguard out; under the Bride Tree she opens **`EL_BRIDE_TREE_HEART`** (**Venusaurite**). The **Royal Chase (682)** opens (`S126`, comedy scene *"The Royal We"*). ⚑ **`:ch10_succession_stance`**: press asks who should own the Plates (*Accord* / *Kingdoms* / *Nobody* `HOLLOW+1 VALEN-1 RES+1`). `V102 = 11`.

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Tailings (692) | Scrapyard (`:SCRAPYARD`) | _no wild encounters_ |
| The Rootdeep (680) | Cave (`:CAVE`) | Cave: Machoke 52–56, Gurdurr 52–56, Scraggy 52–56, Foongus 52–56, Parasect 52–56, Shiinotic 52–56, Golbat 52–56, Amoonguss 52–56, Breloom 52–56, Toxicroak 52–56, Liepard 52–56, Toedscruel 52–56, Bramblin 52–56, Drapion 53–56, Mabosstiff 52–56 |
| Lanternroot (690) | Cave (`:CAVE`) | _no wild encounters_ |
| Prism Falls (681) | Rainbow (`:RAINBOW`) | Grass: Swirlix 54–58, Spritzee 54–58, Clefairy 54–58, Jigglypuff 54–58, Impidimp 54–58, Altaria 54–58, Jumpluff 54–58, Milcery 54–58, Chimecho 54–58, Klefki 54–58, Girafarig 54–58, Sawsbuck 54–58, Ribombee 54–58, Togepi 54–58, Munchlax 55–58; Surf: Poliwhirl 54–58, Golduck 54–58, Floatzel 54–58, Azumarill 54–58, Masquerain 54–58; Old Rod: Magikarp 43–53, Goldeen 43–53; Good Rod: Goldeen 53–58, Poliwhirl 53–58, Seaking 53–58, Horsea 53–58 |
| The Briarway (693) | Fairy Tale (`:FAIRY_TALE`) | _no wild encounters_ |
| Grudgestone Quarry (684) | Cave (`:CAVE`) | Cave: Machoke 53–57, Gurdurr 53–57, Scraggy 53–57, Boldore 53–57, Graveler 53–57, Mienfoo 53–57, Pawniard 53–57, Pawmo 53–57, Croagunk 53–57, Glimmet 53–57, Hariyama 53–57, Stonjourner 54–57, Druddigon 53–57 |
| Grudgestone Quarry B1F (685) | Cave (`:CAVE`) | Cave: Pawniard 55–58, Machoke 55–58, Gurdurr 55–58, Graveler 55–58, Scrafty 55–58, Mienfoo 55–58, Toxicroak 55–58, Mabosstiff 55–58, Onix 55–58, Druddigon 55–58, Skuntank 55–58, Boldore 55–58, Rhyhorn 55–58, Glimmora 55–58 |
| Echo Coliseum (688) | The Bleed (`:BLEED`) | Grass: Falinks 56–59, Hitmonlee 56–59, Hitmonchan 56–59, Hitmontop 56–59, Passimian 56–59, Medicham 56–59, Mienshao 58–59, Pangoro 56–59, Crabominable 56–59, Sawk 56–59, Throh 56–59, Grapploct 56–59, Annihilape 56–59, Lucario 56–59, Sirfetch'd 56–59 |
| Hollow Sanctuary (698) | Silkwood (`:SILKWOOD`) | _no wild encounters_ |
| Meridian Black Site (699) | Glitch (`:GLITCH`) | _no wild encounters_ |
| Verdance - Market Terraces (280) | Flower Garden (`:FLOWER_GARDEN`) | _no wild encounters_ |
| The Heartgarden (294) | Flower Garden (`:FLOWER_GARDEN`) | _no wild encounters_ |
| Verdance - Rootward (296) | Flower Garden (`:FLOWER_GARDEN`) | _no wild encounters_ |
| The Royal Chase (682) | Meadow (`:MEADOW`) | Grass: Stantler 53–58, Skiddo 53–58, Galarian Farfetch'd 53–58, Lickitung 53–58, Sawsbuck 53–58, Exeggcute 53–58, Tangela 53–58, Audino 53–58, Lokix 53–58, Spidops 53–58, Dolliv 53–58, Bouffalant 53–58, Oinkologne 53–58, Farfetch'd 53–58, Heracross 53–58, Pinsir 53–58, Scyther 53–58, Chansey 53–58 |
| The Bride Grove (708) | The Bleed (`:BLEED`) | Grass: Amoonguss 60–63, Shiinotic 60–63, Lurantis 60–63, Carnivine 60–63, Eldegoss 60–63, Ferrothorn 60–63, Cacturne 60–63, Trevenant 60–63, Gourgeist 60–63, Victreebel 60–63, Tsareena 60–63, Alolan Exeggutor 60–63, Dhelmise 60–63, Brambleghast 60–63, Sawsbuck 60–63 |

**Compiled map pickups & route trainers:**

**The Tailings (692):**

- **Items:** Steel Gem (84,18) · Full Restore (24,52) · Dusk Ball (55,19)
- **Hidden items:** Rare Bone (Hidden 692 RareBone, 82,54)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Burglar Tully**: Pawniard 54, Weezing 55, Gengar 56, Overqwil 57
    - **Super Nerd Garrod**: Metang 54, Doublade 55, Klefki 56, Revavroom 57
    - **Cue Ball Maul**: Falinks 54, Grapploct 55, Galarian Linoone 55, Scrafty 56, Sneasler 57

**The Rootdeep (680):**

- **Items:** Leaf Stone (59,54) · Big Root (17,74) · Max Potion (52,92) · Grass Gem (15,59)
- **Hidden items:** Balm Mushroom (Hidden 680 BalmMushroom, 36,70)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Corm**: Amoonguss 54, Brambleghast 55, Toedscruel 56, Venusaur 57
    - **Pokémon Ranger Bracken**: Bramblin 54, Shiinotic 55, Breloom 56, Simisage 57
    - **Bug Catcher Emmet**: Skorupi 54, Parasect 55, Amoonguss 56, Armaldo 57

**Lanternroot (690):**

- **Items:** Tiny Mushroom (11,42) · Luminous Moss (64,44)
- **Hidden items:** Big Mushroom (Hidden 690 BigMushroom, 38,37)

**Prism Falls (681):**

- **Items:** Prism Scale (27,17) · Falls Horn (114,63) · Pixie Plate (14,61)
- **Hidden items:** Big Pearl (Hidden 681 BigPearl, 63,62) · Star Piece (Hidden 681 StarPiece, 106,17)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Swimmer Evander**: Octillery 54, Floatzel 55, Toxapex 56, Golduck 57
    - **Fisherman Lachlan**: Dragonair 54, Floatzel 55, Poliwrath 56, Milotic 57
    - **Painter Iris**: Smeargle 54, Swirlix 55, Aromatisse 56, Clefable 57
    - **Beauty Celandine**: Clefairy 54, Spritzee 55, Slurpuff 56, Alcremie 57
    - **Bird Keeper Merle**: Togetic 54, Jumpluff 55, Vespiquen 56, Altaria 57

**The Briarway (693):**

- **Items:** Fairy Feather (52,23) · Shiny Stone (20,46) · Hyper Potion (53,70)
- **Hidden items:** Rare Candy (Hidden 693 RareCandy, 53,92)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Lady Rosamund**: Ribombee 54, Galarian Ponyta 54, Klefki 55, Whimsicott 56, Tinkaton 57
    - **Gentleman Godfrey**: Cinccino 54, Ambipom 55, Unfezant 56, Miltank 57
    - **Twins Hans & Gretl** (double): Whimsicott 55, Comfey 56, Grimmsnarl 57
    - **Cool Trainer Aveline**: Dedenne 54, Granbull 55, Dachsbun 56, Slurpuff 57

**Grudgestone Quarry (684):**

- **Items:** TM80 Rock Slide (10,9) · Hard Stone (8,12) · Sumo Belt (46,33)
- **Hidden items:** Star Piece (Hidden 684 StarPiece, 27,12)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Black Belt Harlan**: Hakamo-o 56, Falinks 57, Stonjourner 58, Machamp 59
    - **Hiker Slate**: Rhydon 56, Golem 57, Excadrill 58, Gigalith 59

**Grudgestone Quarry B1F (685):**

- **Items:** Dusk Stone (11,22) · PP Up (43,22) · Max Revive (27,34)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Crush Girl Rhona**: Mienfoo 56, Conkeldurr 57, Mabosstiff 58, Sirfetch'd 59
    - **Poké Maniac Digby**: Noibat 56, Deino 57, Hisuian Sliggoo 58, Kommo-o 59

**Echo Coliseum (688):**

- **Items:** Fighting Gem (19,32) · Hyper Potion (55,32)
- **Hidden items:** Spell Tag (Hidden 688 SpellTag, 37,29)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Channeler Calliope**: Golurk 56, Spiritomb 57, Passimian 58, Annihilape 59

**Hollow Sanctuary (698):**

- **Items:** Revival Herb (38,19)
- **Hidden items:** Luminous Moss (Hidden 698 LuminousMoss, 21,36)

**Meridian Black Site (699):**

- **Items:** Thunder Stone (8,37) · Magnet (50,38) · Hyper Potion (22,17)
- **Hidden items:** PP Max (Hidden 699 PPMax, 36,17)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Scientist Halloway**: Blissey 56, Porygon2 57, Alakazam 58
    - **Super Nerd Fuse**: Umbreon 56, Rotom 57, Snorlax 58

**The Heartgarden (294):**

- **Items:** Miracle Seed (34,27) · Max Ether (6,13)

**Verdance - Rootward (296):**

- **Items:** Cleanse Tag (9,27) · Full Heal (38,15)
- **Hidden items:** Big Root (24,27)

**The Royal Chase (682):**

- **Items:** Fairy Feather (44,36) · Leaf Stone (12,22) · Silk Scarf (20,51) · Imprint Antler (73,49)
- **Hidden items:** Big Root (Hidden 682 BigRoot, 46,39)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Tamer Gawain**: Farfetch'd 54, Purugly 55, Lopunny 56, Bouffalant 56, Exploud 57
    - **Pokémon Ranger Roderick**: Tangela 54, Kecleon 55, Galarian Farfetch'd 55, Dubwool 56, Lickilicky 57
    - **Pokémon Breeder Odila**: Lickitung 54, Castform 55, Audino 56, Chansey 56, Greedent 57

**The Bride Grove (708):**

- **Items:** Max Revive (14,24) · Leaf Stone (44,38)
- **Hidden items:** Big Mushroom (Hidden BIGMUSHROOM, 35,11)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Channeler Maud**: Trevenant 60, Mimikyu 61, Dhelmise 62, Decidueye 63

### Key battles

**Boss — The Loyal Three** (`LOYAL_THREE_OKIDOGI` Lv 60, `LOYAL_THREE_MUNKIDORI` Lv 61, `LOYAL_THREE_FEZANDIPITI` Lv 62; multi-bar sequence on `:BLEED`, uncatchable; Ogerpon partners with you if `:ch10_ogre == :ogre`). Bring Ground, Psychic and Steel coverage.

**Gym 9 — Warden Juno Hale (`J3`)** (Grass, `:FLOWER_GARDEN`, Singles, **Cap 60**, `LEADER_JUNO` v30–32)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Whimsicott | 58 | Telluric Seed | Prankster | Grassy Terrain, Encore, Tailwind, Moonblast |
| Florges (White Flower) "Everbloom" | 58 | Occa Berry | Flower Veil | Moonblast, Energy Ball, Calm Mind, Synthesis |
| Lilligant | 59 | Occa Berry | Chlorophyll | Quiver Dance, Petal Dance, Pollen Puff, Sleep Powder |
| Shiinotic | 60 | Glowcap | Effect Spore | Spore, Strength Sap, Moonblast, Giga Drain |
| Roserade | 60 | Focus Sash | Technician | Leaf Storm, Sludge Bomb, Weather Ball, Shadow Ball |
| Tsareena "Sweetpea" | 62 | Coba Berry | Queenly Majesty | Power Whip, High Jump Kick, Triple Axel, Knock Off |

*Bag: Hyper Potion, Hyper Potion; IV 31.*

- **Hard:** Whimsicott 59 @Focus Sash, Florges (White Flower) 60 @Telluric Seed, Lilligant 60 @Occa Berry, Shiinotic 61 @Glowcap, Roserade 61 @Focus Sash, Tsareena 63 @Choice Band
- **Casual:** Whimsicott 55, Lilligant 56, Roserade 56, Tsareena 57 @Sitrus Berry

*Field note:* `:FLOWER_GARDEN` starts at **Stage 1 + the number of hedges left standing in your gym puzzle** (max 5: Grass ×1.1 → ×2.0, Bug & Fire scale up too!). Whimsicott's Telluric Seed and Grassy Terrain push growth higher.
*Tip:* Keep your gym puzzle hedge count at **0** (clean solution below!), trim the garden with Fire, blades, Ice or Acid (Acid resets to Stage 1), or ignite Stage 5 with Fire ×2 into Wildfire. Fire, Flying and Poison melt through Whimsicott, Lilligant and **Ace Tsareena "Sweetpea" (Lv 60)** — just cover her swapped starter!

### Side quests

- **Gerald** (`EL_GERALD`, The Quiet Way · Rec. Lv 44). the Queen's Keeper of Small Creatures, the Royal Chase (682). Unlock: Badges ≥ 8 and S126 CH10_ROYAL_CHASE_OPEN. Queen Maelis's named Scatterbugs have escaped into the Royal Chase. Each one has a personality file. Gerald's is four pages long. Reward: Shiny Stone, Scatterbug "Gerald" Lv 40 (Compound Eyes); +3 pts.
- **The Rootward Wake** (`EL_ROOTWARD_WAKE`, The Quiet Way · Rec. Lv 44). a Rootward laundress, the Rootward slums, Verdance (296). Unlock: Badges ≥ 8. In Verdance nothing rots, so nothing is ever properly buried. The Rootward wants one funeral done right. Reward: Cleanse Tag, TM20 Safeguard; +3 pts.
- **What the Bride Tree Hears** (`EL_EVER_BLOOM`, The Quiet Way · Rec. Lv 46). Juno, the Heartgarden, Verdance (294). Unlock: Badges ≥ 8 and S125 CH10_JUNO_WARDEN. Juno wants to know whether her Aunt Elin can still hear her. The Quiet Way says the Root carries voices. Juno says she'd like proof. Reward: Floette (White Flower) "Ever-Bloom" Lv 44 (Flower Veil), JUNO+2; +4 pts.

**Event Pokémon this chapter:**

- **Comfey** Lv 35 (Triage): gift, Hall of the Listening Root, Verdance.
- **Scatterbug "Gerald"** Lv 40 (Compound Eyes): gift, the Royal Chase.
- **Floette (White Flower) "Ever-Bloom"** Lv 44 (Flower Veil): gift, the Heartgarden, Verdance.

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

- **Sceptilite** (Mega Stone, from Badge 8): The Royal Chase, the old hunting lodge's mantel (map 682). item.
- **Blastoisinite** (Mega Stone, from Badge 8): Prism Falls, behind the falls (Surf) (map 681). hidden item.
- **Rockium Z** (Z-crystal, from Badge 8): Grudgestone Quarry B1F, the gem seam (map 685). hidden; "rings and waits".
- **Grassium Z** (Z-crystal, from Badge 8): The Rootdeep, a root-wrapped ledge (Surf) (map 680). hidden; "rings and waits".

### Gym 9 — Heartgarden Gym (Juno Hale)

- **Puzzle (7/10, "water spreads"):** Watering a plot advances it **and its neighbours** by 1 stage (mod 4: bare → sprout → **vine bridge** → **hedge** → bare). Every hedge left standing in 291 & 292 adds +1 starting `:FLOWER_GARDEN` stage against Juno!
  - *290 Gate:* water the single plot once.
  - *291 Hedge Garden (need P1, P3, P5 as bridges):* **Clean (0 hedges, 5 waterings):** P4 ×1, P5 ×2, P6 ×2. *(Cheapest 2 waterings: P2 ×1, P6 ×1 leaves 1 hedge.)*
  - *292 Glasshouse (need J, A2, A3, B2, B3 as bridges):* **Clean (0 hedges, 8 waterings):** J ×2, A1 ×2, A3 ×1, B3 ×2, B4 ×1. *(Fewest 7 waterings: A1 ×2, A3, B1, B3, B4 ×2 leaves 2 hedges.)*
  - *Mastery — Bride Bower (297):* **P2 ×2, P3 ×3, P5 ×1** for **Telluric Seed ×2**, **Miracle Seed** and a pressed Bride Tree petal.

- **Gym Trainers:**
- **Lass Poppy**: Shiftry 56, Ferrothorn 57, Vileplume 58, Meowscarada 59 *(map 290)*
- **Aroma Lady Clover**: Eldegoss 56, Maractus 57, Vileplume 58, Roserade 59 *(map 291)*
- **Picnicker Daisy**: Lilligant 56, Escavalier 57, Leavanny 58, Leafeon 59 *(map 291)*
- **Aroma Lady Lavender**: Cherrim 56, Appletun 57, Ferrothorn 58, Tangrowth 59 *(map 292)*
- **Pokémon Breeder Flora**: Lurantis 56, Flapple 57, Bellossom 58, Victreebel 59 *(map 292)*
- **Badge / Seal:** **Bloom Seal (Badge 9)**. **TM53 Energy Ball.**
- **Level cap after:** **64**.

---

## Chapter 11 — "The Thaw"

*Maps: The Hart Road — Hart's Run (700), Hoarwood (701), Snowbriar (710/711), Gossamer Heartwood (703, revisit), Frostfang Pass (704/705), Whalebone Road (712); Rimeholt & Lake Rime (300–309, Whalebone Keep & Ice Vault 305–308, Ice Vault Depths 318), Lake Hall Gym (310–313, Sounding 315, Under-Ice Grotto 316); Ebbmouth Strike detour (160, 167, Ebbmouth Sea Grotto 723); The Mast Road — Thane's Sled-Road (720), Mast Glacier (721), Anchorhold (730/731), Stillwater (728). Script: `story/30_SCRIPT_CH11.md`. **Gym 10 (Cap 64 → 68).** Traveling crew: **PC + Juno + Rook**.*

### Key events

- **The Thaw & Kyogre (`THAW-1`).** Meridian's overdrawn heat-towers fracture Lake Rime, sinking Rimeholt's lower quarter and waking **Kyogre** beneath the ice (`S128`, `S129`).
- **War Is Declared & Ebbmouth Strike.** Kyogre's Primal rain rolls east into Ashkaar's forward camps on Ossaria's dunes; within three days Isenmar and Ashkaar declare full Pokémon war (Mamoswine/Avalugg sledges and Lapras/Cryogonal storm-weavers vs Ashkaar dragon-hosts). On the detour south, Marisol's Guild cuts Meridian's tidal Lattice in the **Ebbmouth Strike** (`:ch11_strike`).

### Order of events

1. **The Hart Road (700 → 712):** Travel with Juno and hooded Rook through **Hart's Run (700)**, **Hoarwood (701)**, **Snowbriar (710)** and optional **Gossamer Heartwood (703)** (hidden **Beedrillite**!).
2. **Frostfang Pass (704/705):** Spot Ashkaar's dragon-columns camped on Ossaria's leased western sands. ⚑ **`:war_warning`**: *warn Isenmar* / *warn Ashkaar* / *warn both* (`ACCORD+2 SIGRUN+1 MARISOL+1`, War Trust +1!) / *stay silent* (`RES-1`; silently arms **Ruin Seed 7 `:RUIN_SEED_WAR_SPARK`**!).
3. **Rimeholt (300–309):** Comedy scene **"Toes"** with **Warden Anja Sorrel**.
4. **The Thaw & Kyogre (`S128`, `S129`):** Heat-tower fracture alarms scream at night. Fight Directorate officers beside Juno while ice cracks (`:FROZEN_LAKE → :WATER_SURFACE`). ☠ **`GO_THIN_ICE` "Thin Ice"**: go back onto cracking ice for the technician's data core. When Lake Rime breathes, ☠ **`GO_WEATHER` "Weather"**: choose *"Fight it now"* against an unwinnable Lv 92 Kyogre! Sprint to the heat-tower platform instead and battle **Boss Kyogre** (`KYOGRE_ISENMAR`, 3 bars, `:FROZEN_LAKE → :WATER_SURFACE`; calmed on Harmony lean).
5. **Gym 10 — Lake Hall Surviving Glacier Shelf (`310–316`):** Solve the cracked-ice sliding & block-plugging puzzle and defeat **Warden Anja Sorrel** (`:FROZEN_LAKE`, Singles, **Cap 64**, **Mega Glalie**!). Win the **Rime Seal (Badge 10)**, **TM72 Avalanche**, **TM100 Rock Climb** (from the ice-climbers, usable immediately with 10 badges!), the **Super Rod** (from the ice-fisher), and **Level Cap 64 → 68**!
6. **Thane's Seat Court (307):** Anja admits she read the ice-fracture warnings and signed Meridian's contract anyway. ⚑ **`:ch11_anja`**: *expose her* (`ACCORD+1 MERIDIAN-1`; costs Anja's Act V Consent and silently arms **Ruin Seed 6 `:RUIN_SEED_THAW`**!) / *let her confess* (preserves her Act V Consent!).
7. **War Declared & Ebbmouth Strike Detour (`160, 167, 723`):** Rook slips incognito into Zenith to pull Spire logs via Calla Wren. Escort refugees south to Ebbmouth (`S130`); ⚑ **`:ch11_strike`**: *stand with Marisol* (`MARISOL+2 MERIDIAN-1`, tag battle) / *mediate* (`MARISOL-1 MERIDIAN+1`). Grab hidden **Slowbronite** inside **Ebbmouth Sea Grotto (723)**!
8. **Side Thread (`:sq_doctors_cell`, Ch11–13):** Free Dr. Corvin Mott from a Directorate holding barge on Lake Sallow (`CORVIN_FREED` — essential for Corvin's Act V Consent and avoiding Ruin Seed 4!).
9. **The Mast Road (`720 → 730`):** Board the Gale Post mail-ship at **Anchorhold (730)** under the urgent banner **"LARCH SPEAKS TONIGHT"** (`V102 = 12`).

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Hart's Run (700) | Meadow (`:MEADOW`) | Grass: Kricketune 56–60, Pumpkaboo 56–60, Bramblin 56–60, Ariados 56–60, Leavanny 56–60, Lurantis 56–60, Breloom 56–60, Applin 56–60, Combee 56–60, Toedscool 56–60, Capsakid 56–60, Dolliv 56–60, Spidops 56–60, Lokix 56–60, Tsareena 56–60, Vespiquen 56–60 |
| The Hoarwood (701) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | Grass: Snover 58–62, Swinub 58–62, Snorunt 58–62, Cubchoo 58–62, Vanillite 58–62, Bergmite 58–62, Sneasel 58–62, Alolan Sandshrew 58–62, Alolan Vulpix 58–62, Ursaring 58–62, Stantler 58–62, Sawsbuck 58–62 |
| Snowbriar (710) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | _no wild encounters_ |
| Gossamer Heartwood (703) | Silkwood (`:SILKWOOD`) | Grass: Butterfree 57–62, Beedrill 57–62, Vivillon 57–62, Charjabug 57–62, Leavanny 57–62, Scolipede 57–62, Ribombee 57–62, Shiinotic 57–62, Amoonguss 57–62, Forretress 57–62, Galvantula 57–62, Ninjask 57–62, Parasect 57–62, Beautifly 57–62, Dustox 57–62, Orbeetle 57–62, Centiskorch 57–62, Masquerain 57–62 |
| Frostfang Pass (704) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | Cave: Snorunt 58–62, Piloswine 58–62, Bergmite 58–62, Sneasel 58–62, Cryogonal 58–62, Sealeo 58–62, Vanillish 58–62, Golbat 58–62, Jynx 58–62, Galarian Darumaka 58–62, Abomasnow 58–62, Eiscue 58–62, Frigibax 58–62, Beldum 58–62 |
| Frostfang Pass 2F (705) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | Cave: Piloswine 60–63, Sealeo 60–63, Vanillish 60–63, Cryogonal 60–63, Sneasel 60–63, Jynx 60–63, Beartic 60–63, Avalugg 60–63, Glalie 60–63, Frosmoth 60–63, Delibird 60–63, Galarian Mr. Mime 60–63, Bagon 60–63, Arctibax 60–63 |
| The Whalebone Road (712) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | _no wild encounters_ |
| Rimeholt - Thane's Harbour (300) | Frozen Lake (`:FROZEN_LAKE`) | Surf: Seel 58–63, Spheal 58–63, Sealeo 58–63, Dewgong 58–63, Eiscue 58–63, Lapras 58–63; Old Rod: Goldeen 38–43, Magikarp 38–43; Good Rod: Goldeen 53–59, Seel 53–59, Spheal 53–59, Shellder 53–59 |
| Whalebone Keep - Ice Vault (308) | Frozen Lake (`:FROZEN_LAKE`) | _no wild encounters_ |
| Whalebone Keep - Ice Vault Depths (318) | Frozen Lake (`:FROZEN_LAKE`) | _no wild encounters_ |
| Ebbmouth Sea Grotto (723) | Cave (`:CAVE`) | Cave: Sealeo 60–66, Dewgong 60–66, Clawitzer 60–66, Barbaracle 60–66, Quagsire 60–66, Wugtrio 60–66, Cetoddle 60–66, Golbat 60–66, Golisopod 60–66, Araquanid 60–66, Slowbro 60–66, Finizen 60–66, Cryogonal 60–66, Lapras 60–66; Surf: Tentacruel 60–66, Dewgong 60–66, Finizen 60–66, Lapras 60–66, Veluza 60–66, Tatsugiri 60–66 |
| The Thane's Sled-Road (720) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | Grass: Abomasnow 60–64, Piloswine 60–64, Beartic 60–64, Snorunt 60–64, Delibird 60–64, Sneasel 60–64, Cetoddle 60–64, Absol 60–64, Alolan Sandslash 60–64, Noctowl 60–64, Frosmoth 60–64, Honchkrow 60–64, Arctibax 60–64, Frigibax 60–64, Eiscue 60–64; Surf: Seel 60–64, Spheal 60–64, Dewgong 60–64, Sealeo 60–64, Lapras 60–64 |
| The Mast Glacier (721) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | Grass: Cryogonal 62–66, Avalugg 62–66, Beartic 62–66, Piloswine 62–66, Glalie 62–66, Skarmory 62–66, Kilowattrel 62–66, Corvisquire 62–66, Magneton 62–66, Delibird 62–66, Frosmoth 62–66, Staravia 62–66, Braviary 67 |
| Anchorhold (730) | Snowy Mountain (`:SNOWY_MOUNTAIN`) | _no wild encounters_ |
| Stillwater (728) | The Bleed (`:BLEED`) | Grass: Froslass 64–67, Cryogonal 64–67, Sneasel 64–67, Galarian Darumaka 64–67, Vanilluxe 64–67, Avalugg 64–67, Eiscue 64–67, Beartic 64–67, Glalie 64–67, Galarian Mr. Mime 64–67, Absol 64–67, Banette 64–67, Arctozolt 64–67, Arctovish 64–67 |

**Compiled map pickups & route trainers:**

**The Hart's Run (700):**

- **Items:** Expert Belt (45,20) · Quick Claw (97,20) · Max Potion (96,61)
- **Hidden items:** Big Pearl (Hidden 700 BigPearl, 72,17)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Tamer Wystan**: Sawsbuck 58, Stoutland 59, Pyroar 60, Wyrdeer 61
    - **Cool Trainer Gerent**: Dodrio 58, Pidgeot 59, Arboliva 60, Dudunsparce 61
    - **Hiker Oswin**: Donphan 58, Tsareena 59, Toedscruel 60, Torterra 61
    - **Hiker Leofric**: Breloom 58, Crustle 59, Kleavor 60, Shuckle 61

**The Hoarwood (701):**

- **Items:** Ice Stone (65,19) · Full Restore (17,46) · Snowball (41,93)
- **Hidden items:** Rare Candy (Hidden 701 RareCandy, 46,75)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Camper Stig**: Vanillish 58, Beartic 59, Weavile 60, Ursaluna 61
    - **Picnicker Frida**: Abomasnow 58, Alolan Vulpix 58, Beartic 59, Weavile 60, Avalugg 61
    - **Pokémon Ranger Halvar**: Frigibax 58, Alolan Sandshrew 58, Glalie 59, Abomasnow 60, Avalugg 61

**Snowbriar (710):**

- **Items:** Never-Melt Ice (16,46) · Hyper Potion (63,44)
- **Hidden items:** Big Mushroom (Hidden 710 BigMushroom, 44,17)

**Gossamer Heartwood (703):**

- **Items:** Crystal Silk (58,17) · Big Root (12,49) · Honey (64,41)
- **Hidden items:** PP Up (Hidden 703 PPUp, 45,22)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Bug Catcher Silas**: Ninjask 60, Forretress 61, Vikavolt 62, Orbeetle 63
    - **Pokémon Ranger Thea**: Galvantula 60, Vikavolt 61, Orbeetle 62, Centiskorch 63
    - **Aroma Lady Sylvie**: Leavanny 60, Serperior 61, Sceptile 62, Gogoat 63
    - **Poké Maniac Arlo**: Illumise 60, Volbeat 61, Durant 62, Accelgor 63

**Frostfang Pass (704):**

- **Items:** Ice Stone (51,45) · Hyper Potion (16,26) · Max Revive (47,26)
- **Hidden items:** Big Pearl (Hidden 704 BigPearl, 32,22)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Bjarne**: Piloswine 60, Jynx 61, Eiscue 62, Walrein 63
    - **Black Belt Styr**: Poliwrath 60, Sneasler 61, Mamoswine 62, Galarian Standard Mode Darmanitan 62, Vanilluxe 63

**Frostfang Pass 2F (705):**

- **Items:** Never-Melt Ice (8,34) · Full Restore (46,34)
- **Hidden items:** Rare Candy (Hidden 705 RareCandy, 27,18)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Cool Trainer Dagny**: Arctibax 61, Frosmoth 62, Cryogonal 62, Vanilluxe 63
    - **Poké Maniac Yngve**: Shelgon 61, Arctibax 62, Dragalge 62, Goodra 63

**The Whalebone Road (712):**

- **Items:** Ice Stone (23,56) · Max Potion (48,70) · Full Heal (24,17)
- **Hidden items:** Stardust (Hidden STARDUST, 48,90)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Rocker Bragi**: Eiscue 58, Komala 59, Drampa 60, Cloyster 61
    - **Sailor Orm**: Sealeo 58, Alomomola 59, Gorebyss 60, Paldean (Aqua Breed) Tauros 60, Seismitoad 61

**Rimeholt - Thane's Harbour (300):**

- **Items:** Dive Ball (9,32) · Big Pearl (39,25)
- **Hidden items:** Pearl (16,35)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Mandate Officer Ostrander** + **Mandate Officer Vell** (double): Magnezone 63, Kingambit 64, Bronzong 63 / Pelipper 63, Toxapex 63, Dragalge 64

**Whalebone Keep - Ice Vault (308):**

- **Items:** Never-Melt Ice (4,16) · Icy Rock (28,16) · Ice Gem (21,11)
- **Hidden items:** Star Piece (16,20)

**Whalebone Keep - Ice Vault Depths (318):**

- **Items:** Mystic Water (4,15) · Ice Stone (28,15) · Never-Melt Ice (4,25) · Elemental Seed (28,25) · Damp Rock (12,29) · Big Pearl (20,29)
- **Hidden items:** Star Piece (16,14)

**Ebbmouth Sea Grotto (723):**

- **Items:** Water Stone (8,29) · Mystic Water (40,29)
- **Hidden items:** Big Pearl (Hidden BIGPEARL, 30,10)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Swimmer Havard**: Barbaracle 64, Clawitzer 65, Golisopod 66, Swampert 67
    - **Swimmer Marit**: Veluza 64, Slowbro 65, Barbaracle 66, Golisopod 67
    - **Fisherman Aegir**: Veluza 64, Slowking 65, Vaporeon 66, Dondozo 67
    - **Sailor Rolf**: Tatsugiri 64, Tentacruel 65, Feraligatr 66, Inteleon 67
    - **Swimmer Unn**: Palafin 64, Tatsugiri 65, Clawitzer 66, Dracovish 67

**The Thane's Sled-Road (720):**

- **Items:** Never-Melt Ice (126,17) · Hyper Potion (42,49) · Ultra Ball (101,48)
- **Hidden items:** Big Pearl (Hidden BIGPEARL, 72,49)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Fisherman Hrolf**: Samurott 62, Blastoise 63, Walrein 64, Lapras 65
    - **Sailor Ulfar**: Arctibax 62, Dewgong 63, Weavile 64, Cloyster 65
    - **Cool Trainer Eskil**: Dewgong 62, Frosmoth 63, Alolan Sandslash 63, Beartic 64, Cetitan 65
    - **Scientist Thora**: Stunfisk 62, Toxtricity 63, Arctozolt 64, Cetitan 65
    - **Isenmar Soldier Harpooner**: Drednaw 61, Huntail 62, Simipour 63, Lapras 64
    - **Isenmar Soldier Harpooner**: Arctovish 61, Arctozolt 62, Cetitan 63, Empoleon 64

**The Mast Glacier (721):**

- **Items:** Max Revive (52,74) · Icy Rock (24,15) · Dusk Ball (53,112)
- **Hidden items:** Nugget (Hidden NUGGET, 50,34)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Hallvard**: Froslass 62, Avalugg 63, Glaceon 64, Mamoswine 65
    - **Black Belt Egil**: Glalie 62, Cryogonal 63, Chesnaught 64, Quaquaval 65
    - **Ruin Maniac Njal**: Pupitar 62, Froslass 63, Glimmora 64, Rhyperior 65

**Anchorhold (730):**

- **Items:** Quick Ball (14,17)
- **Hidden items:** Stardust (Hidden STARDUST, 57,45)

**Stillwater (728):**

- **Items:** Never-Melt Ice (10,22)
- **Hidden items:** Star Piece (Hidden STARPIECE, 38,15)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Channeler Runa**: Jellicent 64, Galarian Mr. Mime 64, Arctovish 65, Cryogonal 66, Basculegion 67

### Key battles

**Boss — Kyogre (`KYOGRE_ISENMAR`, Lake Rime, `:FROZEN_LAKE`, uncatchable)**

- Lv 78 boss scaling (Casual 2 bars / Standard & Hard 3 bars). **Break 1:** cracks `:FROZEN_LAKE → :WATER_SURFACE`, learns Water Spout, Sp. Atk +1. **Break 2:** Primal Reversion (`Primordial Sea` nullifies Fire!), Origin Pulse. Last bar calms cleanly on Harmony Resonance. *Tip:* Electric and Grass carry the fight cleanly.

**Gym 10 — Warden Anja Sorrel** (Ice, `:FROZEN_LAKE`, Singles, **Cap 64**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Alolan Ninetales | 62 | Light Clay | Snow Warning | Aurora Veil, Blizzard, Moonblast, Encore |
| Cloyster | 62 | White Herb | Skill Link | Shell Smash, Icicle Spear, Rock Blast, Razor Shell |
| Glalie | 63 | Glalitite | Inner Focus | Return, Ice Shard, Crunch, Taunt |
| Cetitan | 64 | Chople Berry | Slush Rush | Ice Spinner, Liquidation, High Horsepower, Ice Shard |
| Avalugg | 64 | Red Card | Sturdy | Avalanche, Body Press, Rapid Spin, Recover |
| Mamoswine "Matriarch" | 66 | Elemental Seed | Thick Fat | High Horsepower, Icicle Crash, Ice Shard, Knock Off |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Alolan Ninetales 63 @Babiri Berry, Cloyster 64 @Focus Sash, Glalie 64 @Glalitite, Cetitan 65 @Sitrus Berry, Avalugg 65 @Rocky Helmet, Mamoswine 67 @Elemental Seed
- **Casual:** Alolan Ninetales 59 @Sitrus Berry, Glalie 60 @Glalitite, Walrein 60 @Sitrus Berry, Avalugg 60 @Sitrus Berry, Mamoswine 61 @Never-Melt Ice

*Field note:* `:FROZEN_LAKE` boosts Ice ×1.5, freezes Rock moves into dual-Ice boulders, boosts skater Speed, and cracks into `:WATER_SURFACE` after 3 Fire/quake hits (or 3 turns of sun). **Mega Glalie** resets the crack counter once when it Mega Evolves!
*Tip:* Hold your third Fire/Earthquake/Body Press hit until *after* Glalie Mega Evolves so the lake shatters cleanly. Watch out for **Cloyster** (`White Herb Shell Smash`) and **Ace Mamoswine (Lv 64, Elemental Seed +2 Speed)**! Fighting, Steel and Fire dominate once Alolan Ninetales's screens are cleared.

### Side quests

- **The Bride Tree's Heart** (`EL_BRIDE_TREE_HEART`, The Quiet Way). Juno Hale, the Heartgarden, Verdance, under the Bride Tree (after J3) (294). Unlock: Badges ≥ 9. Juno is waiting under the Bride Tree. Reward: Venusaurite.
- **The White Stag** (`IS_WHITE_STAG`, The Tally · Rec. Lv 48). the lodge-keeper, Snowbriar (710). Unlock: Badges ≥ 9. A white stag has been seen in the royal hunting woods. Elowen law says it's the Crown's. The trappers say it's nobody's. Reward: ₽4000; +3 pts.
- **The Harpoon Rite** (`IS_HARPOON_RITE`, The Tally · Rec. Lv 50). Old Halla Brinesdottir, the Great Tally, Rimeholt (306). Unlock: Badges ≥ 9 and var(132) >= 7. Every Harpooner earns the rank by facing the Old Bull on the ice. The Old Bull is a Cetitan. It has never once been harpooned. Reward: Never-Melt Ice; +4 pts.
- **Eleven Years at One Hole** (`IS_ELEVEN_YEARS`, The Tally · Rec. Lv 47). Old Torstein, the ice-fishing flats, Rimeholt (300). Unlock: Badges ≥ 9 and var(132) >= 7. Old Torstein has fished one ice-hole for eleven years waiting for a single bite. He has not noticed he is sitting on an Avalugg. Reward: Tatsugiri (Droopy) Lv 48 (Commander); +2 pts.
- **The Sinking Quarter** (`IS_SINKING_QUARTER`, The Tally · Rec. Lv 52). a net-mender of Net Row, the Sinking Quarter, Rimeholt (309). Unlock: S128 CH11_THAW. After the Thaw, the lower town is going under. Three families won't leave without their boat, their grandmother and their Lapras, in that order. Reward: Exp. Candy L ×2; +4 pts.
- **The Hearth in the Whiteout** (`IS_YUKI_HEARTH`, The Tally · Rec. Lv 62). Rimeholt Guide, Rimeholt Snowfield (300). Unlock: Badges ≥ 9. Investigate the Froslass Yuki-onna myth on Lake Rime — discovering a grieving spirit freezing footprints only to steer travellers away from thin crevasses. Reward: Dawn Stone, Icy Rock; +3 pts.

- **The Doctor's Cell (`:sq_doctors_cell`, Ch11–13, `S174`):** Free Corvin Mott from the Directorate barge on Lake Sallow (`CORVIN_FREED`, `HOLLOW+1`).

**Event Pokémon this chapter:**

- **Lapras "Saga"** Lv 45 (Water Absorb): gift, Mead Hall of Rimeholt.
- **Sawsbuck (Winter)** Lv 48 (Sap Sipper): battle, the Northern Rimewood.
- **Cetoddle** Lv 46 (Thick Fat): gift, Lake Rime.
- **Tatsugiri (Droopy)** Lv 48 (Commander): gift, the ice-fishing flats, Rimeholt.
- **Cetitan "the Old Bull"** Lv 52 (Thick Fat): boss, the ice-hole by Tower Two, Rimeholt (at dusk).

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

- **Glalitite** (Mega Stone, from Badge 2): The Tally, rank 3 (Harpooner) (map 306). Trial rank reward ISENMAR.
- **Venusaurite** (Mega Stone, from Badge 9): The Heartgarden, Verdance: Juno, after J3 (map 294). story gift EL_BRIDE_TREE_HEART.
- **Beedrillite** (Mega Stone, from Badge 9): Gossamer Heartwood, inside the old hive (map 703). hidden item.
- **Slowbronite** (Mega Stone, from Badge 10): Ebbmouth Sea Grotto, the tide-pool shelf (map 723). hidden item.

### Gym 10 — Lake Hall (Anja Sorrel)

- **Puzzle (7/10, "ice remembers weight"):** Cracked tiles hold once and break on the second pass (dropping you to **Under-Ice Grotto 316**). Talk to Liv to reset cracks.
  - *310 Boathouse:* slide across (optional Pearl on cracked side line).
  - *311 Ice Hall (17 slides):* `U R U L U L D L D R U L D R U R U`.
  - *312 Crackwalk (16 actions, plug cracks with blocks):* `U L U R D [push R] L D R U [push U] U L U R U`.
  - *Mastery — The Sounding (315, 33 actions):* `U R U R D L [L] D L [L] L U [U] L D R U [U] [L] U L D R U R [R] D R D R U L U` for **Elemental Seed ×2** and **Never-Melt Ice**.

- **Gym Trainers:**
- **Hiker Torkel**: Vanillish 60, Glalie 61, Relicanth 62, Aurorus 63 *(map 310)*
- **Cool Trainer Annika**: Skrelp 60, Bruxish 61, Tentacruel 62, Starmie 63 *(map 311)*
- **Swimmer Rurik**: Barraskewda 60, Golduck 61, Wailord 62, Starmie 63 *(map 311)*
- **Cool Trainer Saga**: Froslass 60, Mr. Rime 61, Aurorus 62, Glaceon 63 *(map 312)*
- **Cool Trainer Jokull**: Jynx 60, Steelix 61, Mr. Rime 62, Mamoswine 63 *(map 312)*
- **Badge / Seal:** **Rime Seal (Badge 10)**. **TM13 Ice Beam.**
- **Level cap after:** **68**.
- **Field moves & tools unlocked:** **Rock Climb (TM100)** (usable immediately with 10 badges!) and **Super Rod**.

---

## Chapter 12 — "Nothing Above the Clouds" (Dead Letters)

*Maps: The Tetherline (732), Cloudstair (724–726, Rock Climb), Skyreach (320–326: Mast Ward, Gale Post Hall 325, Smugglers' Gantry), Gale Post Gym (330–334: Dead-Letter Archive 334), Stormwatch Spire (744–746), Interlude III (Voss's Spire Office). Script: `story/31_SCRIPT_CH12.md`. **Gym 11 (Cap 68 → 72, Double Battle).** Traveling crew: **PC + Professor Larch + Odessa Gale**.*

### Key events

- **The Larch Papers & Plate Splitter False Flag.** At midnight Larch broadcasts her AF 292 report from Stormwatch Spire across every screen in Velmora (*"I designed the Lattice. I was wrong."*). Within the hour, Sabine Kroll's hidden **Plate Splitter core** blasts a jagged violet Bleed arc straight through Stormwatch's relay mast (`S131`, `S132`), framing Larch as a fugitive and leaving a **Splitter Casing** in the wreckage.
- **K5 — Dead-Letter Archive (`332`).** Kestrel — wearing Meridian's Resonance Gauntlet — raids Morwen's dead letters to `"I."` (⚑ `:ch12_letter`, `S133`). *(Win cleanly to preserve your unbeaten K1–K7 streak toward Act V's Secret Dual-Timeline Gauntlet!)*

### Order of events

1. **The Tetherline (732, Altarianite!)** & **Cloudstair (724–726, Rock Climb; hidden Flyinium Z at Summit 726!)** up into **Skyreach (320–326)**.
2. Meet fugitive **Professor Larch** and **Warden Odessa Gale** in Gale Post Hall (325). Comedy scene **"Flight Safety"** before the raid.
3. **Gym 11 — Gale Post Gym (`330–333`):** Solve the wind-vane and mail-sack gust puzzles and defeat **Warden Odessa Gale** (`:STORMFRONT`, **Double Battle**, **Cap 68**, **Mega Pidgeot**!). Win the **Gale Seal (Badge 11)**, **TM51 Roost**, **HM05 Waterfall** (from the sky-river guides, usable immediately with 11 badges!), and **Level Cap 68 → 72**!
4. **The Larch Papers & Stormwatch Raid (`744–746`):** Larch broadcasts her findings; Kroll's hidden **Plate Splitter** shatters the relay mast (grab the **Splitter Casing** from the debris — crucial for turning Commander Marchetti in Ch14!). Battle **Director Helene Marchetti** (`MERIDIAN_MARCHETTI` v0, **Mega Manectric**) on the catwalks (`:STORMFRONT`) while Odessa flies Larch to Cragholm. Your Meridian Fellowship pings `SUSPENDED`.
5. **Dead-Letter Archive (`332`) — K5:** Face Kestrel (`:STORMFRONT`). Afterward, one letter drops from his stolen bundle (*"I. — You must not let the child come back... I'll carry the name. — M."*). ⚑ **`:ch12_letter`**: *keep it* (helps reach Kestrel in Ch21) / *send to Kestrel* (`KESTREL+3 YSOLDE+1`) / *burn it* (`RES-2 YSOLDE-2`; **costs Odessa's Act V Consent!**). `S133`.
6. **Interlude III — "Dead Letters" (Play as Kestrel, Voss's Office):** Voss hands Kestrel an edited AF 290 file and the Festival sponsorship contract. ☠ **`GO_FINE_PRINT` "Read the Fine Print"**: open Voss's private drawer when he steps out (file titled *UNIMPRINTED-01: KEYSTONE*).
7. **Chapter Close:** On Conductors' Causeway, your reflection in a rain puddle moves half a beat late (`V102 = 13`).

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Tetherline (732) | Stormfront (`:STORMFRONT`) | _no wild encounters_ |
| Cloudstair - Lower (724) | Mountain (`:MOUNTAIN`) | Grass: Staravia 62–66, Kilowattrel 62–66, Corvisquire 62–66, Skarmory 62–66, Noibat 62–66, Gligar 62–66, Murkrow 62–66, Braviary 67, Mandibuzz 67, Hawlucha 62–66, Lycanroc 62–66, Bombirdier 62–66, Bagon 62–66, Flamigo 62–66, Aerodactyl 63–66 |
| Cloudstair - Inner (725) | Mountain (`:MOUNTAIN`) | Cave: Noibat 64–67, Swoobat 64–67, Lairon 64–67, Boldore 64–67, Skarmory 64–67, Minior 64–67, Klang 64–67, Magneton 64–67, Orthworm 64–67, Bagon 64–67, Bronzong 64–67, Carbink 64–67, Shelgon 64–67 |
| Cloudstair - Summit (726) | Mountain (`:MOUNTAIN`) | Grass: Altaria 65–67, Staraptor 65–67, Swellow 65–67, Braviary 67, Mandibuzz 67, Sigilyph 65–67, Xatu 65–67, Dodrio 65–67, Corvisquire 65–67, Honchkrow 65–67, Noivern 65–67, Aerodactyl 65–67, Shelgon 65–67, Talonflame 65–67 |
| Skyreach - Mast Ward (320) | Stormfront (`:STORMFRONT`) | _no wild encounters_ |
| Gale Post Hall (325) | none | _no wild encounters_ |
| Stormwatch Spire 1F (744) | Stormfront (`:STORMFRONT`) | Cave: Magneton 65–69, Electrode 65–69, Eelektrik 65–69, Galvantula 65–69, Drifblim 65–69, Klang 65–69, Vikavolt 65–69, Honchkrow 65–69, Bronzong 65–69, Luxray 65–69, Manectric 65–69, Boltund 65–69, Bellibolt 65–69, Porygon2 65–69, Heliolisk 65–69 |
| Stormwatch Spire 2F (745) | Stormfront (`:STORMFRONT`) | Cave: Magneton 67–70, Kilowattrel 67–70, Varoom 67–70, Electrode 67–70, Eelektrik 67–70, Skarmory 67–70, Corvisquire 67–70, Bronzong 67–70, Galvantula 67–70, Zebstrika 67–70, Klinklang 67–70, Pawmot 67–70, Magnezone 67–70 |
| Stormwatch Spire Roof (746) | Stormfront (`:STORMFRONT`) | Grass: Kilowattrel 68–71, Skarmory 68–71, Staraptor 68–71, Braviary 68–71, Emolga 68–71, Oricorio (Pom-Pom Style) 68–71, Drifblim 68–71, Altaria 68–71, Corviknight 68–71, Noivern 68–71, Talonflame 68–71, Pelipper 68–71, Archen 68–71 |

**Compiled map pickups & route trainers:**

**The Tetherline (732):**

- **Items:** Magnet (51,37) · Hyper Potion (117,38)
- **Hidden items:** Nugget (Hidden NUGGET, 72,37)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Engineer Halden**: Klang 62, Boltund 63, Jolteon 64, Magnezone 65
    - **Engineer Brace**: Copperajah 62, Scizor 63, Klinklang 64, Aggron 65
    - **Bird Keeper Swift**: Rufflet 62, Staraptor 63, Gliscor 64, Yanmega 65

**Cloudstair - Lower (724):**

- **Items:** Sharp Beak (55,22) · Revive (14,38)
- **Hidden items:** Star Piece (Hidden STARPIECE, 35,13)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Anselm**: Lycanroc 65, Hawlucha 66, Aerodactyl 66, Archeops 67
    - **Black Belt Baz**: Rufflet 65, Staraptor 66, Flamigo 66, Hawlucha 67

**Cloudstair - Inner (725):**

- **Items:** Metal Coat (7,22) · Dusk Stone (40,22)
- **Hidden items:** Hyper Potion (Hidden HYPERPOTION, 27,11)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Crush Girl Idony**: Carbink 65, Mienshao 66, Aggron 66, Noivern 67
    - **Psychic Sorley**: Swoobat 65, Xatu 66, Bronzong 66, Noivern 67

**Cloudstair - Summit (726):**

- **Items:** Max Elixir (37,29) · Air Balloon (10,25)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Bird Keeper Aquila**: Corviknight 66, Braviary 67, Mandibuzz 67, Aerodactyl 68
    - **Cool Trainer Vela**: Vullaby 66, Honchkrow 67, Noivern 67, Dragonite 68

**Skyreach - Mast Ward (320):**

- **Items:** Air Balloon (32,7) · Max Potion (13,35)
- **Hidden items:** Swift Feather (9,10)

**Gale Post Hall (325):**

- **Items:** PP Up (21,7)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Iron Marshal Helene**: Mabosstiff 68, Kilowattrel 68, Manectric 69, Arcanine 69, Magnezone 70, Corviknight 70

**Stormwatch Spire 1F (744):**

- **Items:** Magnet (3,20) · Thunder Stone (17,20)
- **Hidden items:** Cell Battery (Hidden 744 CellBattery, 7,6)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Super Nerd Nim**: Heliolisk 68, Bellibolt 69, Eelektross 70, Luxray 71

**Stormwatch Spire 2F (745):**

- **Items:** Electric Seed (5,21) · Metal Coat (27,21)
- **Hidden items:** Max Ether (Hidden 745 MaxEther, 19,6)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Bird Keeper Skye**: Electrode 68, Kilowattrel 69, Eelektross 70, Magnezone 71
    - **Cool Trainer Galen**: Eelektrik 69, Galvantula 70, Dracozolt 70, Magnezone 71

**Stormwatch Spire Roof (746):**

- **Items:** Electirizer (7,23) · Light Ball (25,23)
- **Hidden items:** Air Balloon (Hidden 746 AirBalloon, 16,10)

### Key battles

**Gym 11 — Warden Odessa Gale** (Flying, `:STORMFRONT`, **Double Battle**, **Cap 68**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Pelipper | 66 | Wacan Berry | Keen Eye | Tailwind, Wide Guard, Hurricane, Scald |
| Noivern | 66 | Yache Berry | Infiltrator | Hurricane, Draco Meteor, Flamethrower, Taunt |
| Pidgeot "Post" | 67 | Pidgeotite | Big Pecks | Hurricane, Heat Wave, U-turn, Protect |
| Oricorio (Pom-Pom Style) | 68 | Elemental Seed | Dancer | Revelation Dance, Hurricane, Icy Wind, Protect |
| Kilowattrel | 68 | Charti Berry | Wind Power | Thunder, Hurricane, Volt Switch, Protect |
| Corviknight "Taxi" | 70 | Occa Berry | Mirror Armor | Brave Bird, Body Press, Bulk Up, Roost |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Pelipper 67 @Focus Sash, Noivern 68 @Life Orb, Pidgeot 68 @Pidgeotite, Oricorio (Pom-Pom Style) 69 @Elemental Seed, Kilowattrel 69 @Focus Sash, Corviknight 71 @Leftovers
- **Casual:** Pelipper 63 @Sitrus Berry, Noivern 64 @Sitrus Berry, Pidgeot 63 @Pidgeotite, Kilowattrel 64 @Sharp Beak, Corviknight 65 @Leftovers

*Field note:* `:STORMFRONT` boosts Electric ×1.3, Flying ×1.2 and wind moves ×1.2 (making Hurricane & Thunder never miss), extends Tailwind by 2 turns, and blows away entry hazards. Two Sunny Days turn it into `:RAINBOW`.
*Tip:* Electric and Rock (Smack Down is ×2!) crush Pelipper, **Mega Pidgeot "Post"** (`No Guard Hurricane`), Noivern and Oricorio. Pack Fire or Electric for **Ace Corviknight (Lv 68, Leftovers)** and watch out for **Kilowattrel**'s sure-hit Thunder!

**Director Helene Marchetti** (`MERIDIAN_MARCHETTI` v0, Skyreach catwalks, `:STORMFRONT`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Mabosstiff | 68 | Chople Berry | Intimidate | Crunch, Wild Charge, Play Rough, Roar |
| Kilowattrel | 68 | Focus Sash | Wind Power | Thunder, Hurricane, Tailwind, Volt Switch |
| Manectric | 69 | Manectite | Lightning Rod | Thunder, Flamethrower, Snarl, Volt Switch |
| Arcanine | 69 | Shuca Berry | Intimidate | Flare Blitz, Wild Charge, Extreme Speed, Close Combat |
| Magnezone | 70 | Air Balloon | Sturdy | Thunder, Flash Cannon, Body Press, Volt Switch |
| Corviknight | 70 | Occa Berry | Mirror Armor | Brave Bird, Body Press, Tailwind, Roost |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Mabosstiff 69 @Chople Berry, Kilowattrel 69 @Focus Sash, Manectric 70 @Manectite, Arcanine 70 @Shuca Berry, Magnezone 70 @Air Balloon, Corviknight 71 @Occa Berry
- **Casual:** Manectric 65 @Manectite, Arcanine 65 @Sitrus Berry, Corviknight 66 @Leftovers

*Tip:* Ground handles **Mega Manectric** and **Arcanine**; Electric/Fire cover **Corviknight**.

**K5 — Kestrel Vane, Dead-Letter Archive** (`:STORMFRONT`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 66 | Sharp Beak | Reckless | Brave Bird, Close Combat, Double-Edge, U-turn |
| Krookodile | 66 | Yache Berry | Moxie | Knock Off, Earthquake, Stone Edge, Taunt |
| Scizor | 67 | Occa Berry | Technician | Bullet Punch, U-turn, Knock Off, Swords Dance |
| Hydreigon | 68 | Life Orb | Levitate | Draco Meteor, Dark Pulse, Flash Cannon, Earth Power |
| **Starter**† | 68 | Charti Berry | Blaze | (regenerated for the swapped species) |
| Aegislash "Morwen" | 69 | Weakness Policy | Stance Change | King's Shield, Shadow Ball, Close Combat, Shadow Sneak |

*Bag: Full Restore, Full Restore; IV 31/31,31,31,0,31,31.*

- **Hard:** Staraptor 67 @Choice Scarf, Krookodile 67 @Yache Berry, Scizor 68 @Occa Berry, Hydreigon 69 @Life Orb, Starter 69 @Charti Berry, Aegislash 70 @Weakness Policy
- **Casual:** Staraptor 63 @Sitrus Berry, Scizor 64 @Metal Coat, Zweilous 63 @Eviolite, Starter 65 @Sitrus Berry, Aegislash 65 @Leftovers

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

---

### Side quests

- **Cut Loose** (`ZE_COURIER`, The Prize Exchange · Rec. Lv 52). a pilot at the anchor-smithy, Anchorhold (730). Unlock: Badges ≥ 10. Deliver a sealed key-ring to an airship before the embargo inspectors board. The key-ring jingles by itself. Reward: Klefki Lv 50 (Prankster); +4 pts.

**Event Pokémon this chapter:**

- **Klefki** Lv 50 (Prankster): gift, Anchorhold.

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

- **Altarianite** (Mega Stone, from Badge 10): The Tetherline, a cloud-nest on a tether pylon (map 732). item.
- **Flyinium Z** (Z-crystal, from Badge 10): Cloudstair Summit, the wind-scoured ledge (map 726). hidden; "rings and waits".

### Gym 11 — Gale Post Gym (Odessa Gale)

- **Puzzle (8/10, "the wind doesn't care"):** Gust lanes carry you end-to-end with the wind; every weather vane flips **two** lanes.
  - *330 Hangar:* ride lane, flip vane, ride back.
  - *331 Gust Deck (14 actions; V1 on P0, V2 on P3, V3 on P2):* `V1, L5, V3, L5, L1, L6, V2, L6, L2, L5, V1, L1, L6, L4`.
  - *332 Mail Chute:* send sack 1 east into pigeonhole A → turn north vane south and stack sack 2 short of north wall → ride north lane to C and push sack 3 into C → re-aim and send sack 2 into B.
  - *Mastery — Dead-Letter Archive (334):* route five dead letters to their kingdoms (leave Morwen's letter to `"I."` in the carousel) for **Elemental Seed ×2**, **Sharp Beak**, and the undelivered letter.

- **Gym Trainers:**
- **Gambler Rafe**: Rufflet 64, Vullaby 65, Swellow 66, Flamigo 67 *(map 330)*
- **Bird Keeper Piers**: Mantine 64, Gliscor 65, Gyarados 66, Archeops 67 *(map 331)*
- **Cool Trainer Avery**: Pawniard 64, Klinklang 65, Probopass 66, Gyarados 67 *(map 331)*
- **Bird Keeper Robin**: Bombirdier 64, Mantine 65, Sigilyph 66, Togekiss 67 *(map 332)*
- **Cool Trainer Wilbur**: Cramorant 64, Bombirdier 65, Duraludon 66, Archaludon 67 *(map 332)*
- **Cool Trainer Wrenna**: Unfezant 64, Kilowattrel 65, Drifblim 66, Crobat 67 *(map 332)*
- **Badge / Seal:** **Gale Seal (Badge 11)**. **TM51 Roost.**
- **Level cap after:** **72**.
- **Field move unlocked:** **Waterfall (HM05)** from Skyreach's sky-river guides, usable immediately with 11 badges!

---

## Chapter 13 — "The Mirror, The Trial & The Fault"

*Maps: The Glass Road — Conductors' Causeway (740), Wired Wood (741), Verdigris (750/751), Crown Road & Kingsmead (602, 603, 756), Looking-Glass Wood (752), Glassmere (753/754), Mirror Mere (742), Antumbra Threshold (743, `:INVERSE`), Widdershins Walk (755); Lucent (340–347) & Lucent Athenaeum Gym (350–354, Quiet Room 356); optional Shattered Sky (748). Script: `story/32_SCRIPT_CH13.md`. **Gym 12 (Cap 72 → 76).** Act III Climax.*

### Key events

- **The AF 290 Mindscape Memory (`MIND-1`, `:ch13_remember`).** Ilsa opens the sealed memory inside your chest: Lower Crownhaven at the AF 290 Festival, your mother Ines singing in the Choir, brass Meridian dials behind the loft, the Crown cracking, a splinter of colourless light lodging in your five-year-old chest, and Morwen Vane throwing herself over you. You speak your first authored line — and Ilsa reveals Sovereign Valen is her father (starting *Little Owl*, `S175`).
- **Rowan's Tribunal, Kaito's Marrowgate Confession & The Fault.** At the Glass Court, Sabine Kroll can be publicly exposed as Sable (`IRONREACH_EVIDENCE`), **Kaito Ren** decides whether to confess his 80-hour Marrowgate secret (`:ch13_kaito`), and Meridian test-fires the Arbiter Engine beneath Cogsworth — triggering **The Fault (`S137`)**, draining the southern Sump to expose **Drowned Aurelia**, and forcing you to pull either **Rowan or Marchetti** from the flooding undercroft (`:ch13_fault`)!

### Order of events

1. **The Glass Road (`740` → `742`):** Cross **Conductors' Causeway (740)**, **Wired Wood (741)**, **Verdigris (750)**, **Kingsmead (756)** (past the glittering Glassfall Scar), **Looking-Glass Wood (752)**, and **Glassmere (753)** to **Mirror Mere (742)**.
2. **Antumbra Threshold (`743`, `:INVERSE`, `S134`):** **Archseer Imre Dask** warns you of his one rule: *never look back through the Glass*. ☠ **`GO_LOOKING_BACK` "Looking Back"**: when the Mere mirrors Juno calling your name, turn around. *(Essential Ledger grave for unlocking the Ruin Route!)* A wild **Ralts** ("Veil") rides in Juno's veil from here.
3. **Lucent (`340–347`):** Comedy scene **"Thinking Loudly"** with earmuffed **Provost Ilsa Marr**.
4. **Gym 12 — Lucent Athenaeum (`350–356`):** Solve the mirror-reflection desync puzzle and defeat **Warden Ilsa Marr** (`:MINDSCAPE`, Singles, **Cap 72**, **Mega Slowbro**!). Win the **Lucid Seal (Badge 12)**, **TM29 Psychic**, and **Level Cap 72 → 76**!
5. **The Mindscape (`S135`):** ⚑ **`:ch13_remember`**: *"Show me."* (`ILSA+1 RES+1`) / *"I'm scared too."* (`ILSA+2 RES+2`) / *"...Not yet."* (`ILSA+1`; defers the memory to Ch15).
6. **The Glass Court Tribunal (`S136`):** Optional cloister double vs Vesper (`OCTAVE_VESPER` v1).
   - ⚑ **`:ch13_kaito` (MAJOR):** *encourage* (`KAITO_TESTIFIED`, `ACCORD-2 VALEN-2 ILSA+2 HOLLOW+1`; **required for Kaito's Act V Consent!**) / *spare* (`ACCORD+1 VALEN+1`).
   - ⚑ **`:ch13_rowan_testimony` (MAJOR):** *condemn* (`ROWAN-4 JUNO-3 ACCORD+2 HOLLOW-2 VALEN+1`; combined with `:ch13_kaito == :spare` silently arms **Ruin Seed 8 `:RUIN_SEED_TRIBUNAL`**!) / *mercy* (`ROWAN+3 JUNO+3 HOLLOW+2 ACCORD-1`) / *refuse* (`ROWAN-1 ILSA+1`).
   - **Sable Exposed:** With `IRONREACH_EVIDENCE` (Ch9), Ilsa exposes **Sabine Kroll** publicly — fight **`MERIDIAN_KROLL` v0** (`:MINDSCAPE`, Mega Sharpedo)!

7. **The Fault (`S137`):** Meridian test-fires the Arbiter Engine's core; early routes shift to **Act IV Bleed-spread encounter tables (v1)**, and Drowned Aurelia rises from the mud on the south coast. ⚑ **`:ch13_fault` (MAJOR):** pull **Rowan** out (`ROWAN_ALIVE`, `ROWAN+3 JUNO+2 HOLLOW+1`) / pull **Marchetti** out (`MARCHETTI_TURNED`, `JUNO-4 HOLLOW-2 MERIDIAN+1`, Rowan drowns).
8. **★ TIER 1 RUIN ROUTE BRANCH (`Map 743` — Antumbra Threshold, End of Ch13):** If your cross-save Ledger has **`>= 8` canonical Game Overs including `:GO_LOOKING_BACK`** AND **`>= 5/8` silent Act I–III Ruin Seeds** (or full `23/23` Ledger unlock), Archseer Dask hears your dead timelines rattling in your scar and offers the **19th Colorless Splinter** (⚑ **`:ruin_act4_choice`**). Choosing **"Keep the Splinter — walk behind the mask"** activates **Altered Act IV: "The Hollow Mask" (`S194`)**! *(See the complete **Ruin Route** section below for full Altered Act IV & Act V walkthroughs!)*
9. *Optional:* **The Shattered Sky (748, `:BLEED`)** holds the first **Zygarde Core**. Ilsa hands you Valen's sealed **Secret Articles** and sends you to Cragholm to find Bastian Ore (`V102 = 14`). **END OF ACT III.**

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| Conductors' Causeway (740) | Stormfront (`:STORMFRONT`) | Grass: Unfezant 64–68, Emolga 64–68, Pelipper 64–68, Drifblim 64–68, Kilowattrel 64–68, Altaria 64–68, Corvisquire 64–68, Zebstrika 64–68, Ampharos 64–68, Swanna 64–68, Oricorio (Pom-Pom Style) 64–68, Skarmory 64–68, Bombirdier 64–68, Cramorant 64–68 |
| The Wired Wood (741) | Silkwood (`:SILKWOOD`) | Grass: Granbull 66–70, Floette 66–70, Clefairy 66–70, Jigglypuff 66–70, Dachsbun 66–70, Maushold 66–70, Oinkologne 66–70, Tinkatuff 66–70, Luxray 66–70, Manectric 66–70, Boltund 66–70, Heliolisk 66–70, Bronzong 66–70, Klang 66–70, Staraptor 66–70, Herdier 66–70 |
| Verdigris (750) | Silkwood (`:SILKWOOD`) | _no wild encounters_ |
| Kingsmead (756) | Meadow (`:MEADOW`) | _no wild encounters_ |
| The Looking-Glass Wood (752) | Mindscape (`:MINDSCAPE`) | _no wild encounters_ |
| Glassmere (753) | Mindscape (`:MINDSCAPE`) | _no wild encounters_ |
| Mirror Mere (742) | Mirror Arena (`:MIRROR_ARENA`) | Grass: Floette 66–70, Ribombee 66–70, Shiinotic 66–70, Masquerain 66–70, Sawsbuck 66–70, Breloom 66–70, Comfey 66–70, Ledian 66–70, Vivillon 66–70, Kirlia 66–70, Flittle 66–70, Rabsca 66–70, Azumarill 66–70, Dustox 66–70, Espathra 66–70; Surf: Azumarill 66–70, Masquerain 66–70, Lombre 66–70, Golduck 66–70, Swanna 66–70 |
| Antumbra Threshold (743) | Inverse (`:INVERSE`) | Grass: Misdreavus 66–70, Duskull 66–70, Flittle 66–70, Gothorita 66–70, Duosion 66–70, Inkay 66–70, Bramblin 66–70, Hattrem 66–70, Meowstic 66–70, Maschiff 66–70, Liepard 66–70, Banette 66–70, Spoink 66–70, Wynaut 66–70, Gimmighoul 66–70, Espathra 66–70 |
| Widdershins Walk (755) | Inverse (`:INVERSE`) | _no wild encounters_ |
| Lucent - Athenaeum Quarter (340) | Mindscape (`:MINDSCAPE`) | _no wild encounters_ |
| Lucent Athenaeum - Sealed Stacks (345) | Mindscape (`:MINDSCAPE`) | _no wild encounters_ |
| The Shattered Sky (748) | The Bleed (`:BLEED`) | Grass: Minior 68–71, Staraptor 68–71, Kilowattrel 68–71, Beheeyem 68–71, Bronzong 68–71, Drifblim 68–71, Sigilyph 68–71, Altaria 68–71, Carbink 68–71, Noivern 68–71, Clefairy 68–71, Archeops 68–71, Shelgon 68–71, Metang 68–71, Reuniclus 68–71 |

**Compiled map pickups & route trainers:**

**Conductors' Causeway (740):**

- **Items:** Thunder Stone (11,58) · Max Potion (46,44)
- **Hidden items:** Zap Plate (Hidden ZAPPLATE, 28,6)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Engineer Coyle**: Emolga 66, Alolan Raichu 67, Zebstrika 68, Ampharos 69
    - **Engineer Ferro**: Skarmory 66, Orthworm 67, Bisharp 68, Corviknight 69
    - **Crush Girl Zia**: Emolga 66, Zebstrika 67, Drifblim 68, Lucario 69
    - **Scientist Emeric**: Rotom 66, Zebstrika 67, Ampharos 68, Electivire 69

**The Wired Wood (741):**

- **Items:** Miracle Seed (14,60) · Hyper Potion (59,44)
- **Hidden items:** Big Root (Hidden BIGROOT, 69,22)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Pokémon Ranger Ivy**: Luxray 66, Meganium 67, Rillaboom 68, Hydrapple 69
    - **Bug Catcher Jasper**: Boltund 66, Heracross 67, Pinsir 68, Luxray 69
    - **Picnicker Hattie**: Maushold 66, Heliolisk 67, Oinkologne 68, Stoutland 69

**Verdigris (750):**

- **Items:** Thunder Stone (59,46)
- **Hidden items:** Stardust (Hidden STARDUST, 14,48)

**Kingsmead (756):**

- **Items:** Sun Stone (63,76) · Hyper Potion (23,66)
- **Hidden items:** Expert Belt (Hidden EXPERTBELT, 46,17)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Tamer Hugh**: Rapidash 66, Cyclizar 67, Flareon 68, Typhlosion 68, Slaking 69
    - **Gambler Jeb**: Porygon2 66, Obstagoon 67, Wyrdeer 68, Snorlax 69
    - **Lady Arabella**: Larvesta 66, Carbink 67, Sylveon 68, Togekiss 69
    - **Pokémon Breeder Merrin**: Farigiraf 66, Porygon-Z 67, Paldean (Combat Breed) Tauros 67, Blissey 68, Snorlax 69

**The Looking-Glass Wood (752):**

- **Items:** Fairy Gem (11,16) · Dawn Stone (73,13) · Light Clay (42,10)
- **Hidden items:** Star Piece (Hidden 752 StarPiece, 57,41)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Psychic Alys**: Gallade 66, Espeon 67, Exeggutor 68, Delphox 69
    - **Twins Dee & Dum** (double): Hatterene 68, Delphox 69
    - **Gentleman Hatta**: Malamar 66, Oranguru 67, Alakazam 68, Espeon 69

**Glassmere (753):**

- **Items:** Mirror Herb (56,12) · Twisted Spoon (15,31)
- **Hidden items:** Pearl String (Hidden 753 PearlString, 46,50)

**Mirror Mere (742):**

- **Items:** Wise Glasses (10,29) · Never-Melt Ice (29,51)
- **Hidden items:** Mirror Herb (Hidden MIRRORHERB, 45,13)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Fisherman Lowell**: Ludicolo 66, Espathra 67, Gallade 68, Greninja 69
    - **Swimmer Ondine**: Comfey 66, Gardevoir 67, Primarina 68, Florges 69
    - **Painter Odilon**: Espathra 66, Golduck 67, Gardevoir 68, Florges 69

**Antumbra Threshold (743):**

- **Items:** Dusk Stone (10,14) · Twisted Spoon (52,11)
- **Hidden items:** Star Piece (Hidden 743 StarPiece, 24,11)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Psychic Thaddeus**: Meowstic 68, Gothitelle 69, Reuniclus 70, Hatterene 71
    - **Channeler Drusilla**: Banette 68, Mabosstiff 69, Dusknoir 70, Gholdengo 71

**Widdershins Walk (755):**

- **Items:** Cleanse Tag (72,15) · Max Revive (14,24)
- **Hidden items:** Twisted Spoon (Hidden TWISTEDSPOON, 62,34)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Channeler Umbra**: Aegislash 66, Dhelmise 67, Chandelure 68, Dusknoir 69
    - **Burglar Gloam**: Houndoom 66, Zoroark 67, Chandelure 68, Umbreon 69
    - **Cool Trainer Lucasta**: Zweilous 66, Zoroark 67, Incineroar 68, Tyranitar 69

**Lucent - Athenaeum Quarter (340):**

- **Items:** Light Clay (10,7) · PP Up (36,36)
- **Hidden items:** Star Piece (19,28)

**Lucent Athenaeum - Sealed Stacks (345):**

- **Items:** Spell Tag (5,22) · Twisted Spoon (29,22) · Exp. Candy L (25,12)
- **Hidden items:** Star Piece (13,10)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Super Nerd Lorimer**: Drakloak 68, Indeedee 69, Aegislash 70, Claydol 71

**The Shattered Sky (748):**

- **Items:** Comet Shard (58,31) · Dusk Stone (12,17) · Star Piece (41,43)
- **Hidden items:** Psychic Seed (Hidden 748 PsychicSeed, 53,11)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Psychic Astra**: Beheeyem 68, Sigilyph 69, Bronzong 70, Metagross 71

### Key battles

**Gym 12 — Warden Ilsa Marr** (Psychic, `:MINDSCAPE`, Singles, **Cap 72**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Bronzong | 70 | Mental Herb | Levitate | Trick Room, Stealth Rock, Gyro Ball, Explosion |
| Indeedee | 70 | Terrain Extender | Psychic Surge | Expanding Force, Dazzling Gleam, Mystical Fire, Encore |
| Slowbro | 71 | Slowbronite | Own Tempo | Expanding Force, Scald, Flamethrower, Slack Off |
| Gothitelle | 72 | Colbur Berry | Competitive | Expanding Force, Thunderbolt, Trick Room, Taunt |
| Reuniclus | 72 | Life Orb | Magic Guard | Expanding Force, Focus Blast, Shadow Ball, Recover |
| Hatterene "Hush" | 74 | Babiri Berry | Magic Bounce | Psychic Noise, Dazzling Gleam, Mystical Fire, Trick Room |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31,31,31,0,31,31.*

- **Hard:** Bronzong 71 @Mental Herb, Indeedee 72 @Colbur Berry, Slowking 72 @Magical Seed, Slowbro 73 @Slowbronite, Reuniclus 73 @Life Orb, Hatterene 75 @Life Orb
- **Casual:** Bronzong 67 @Mental Herb, Slowbro 67 @Slowbronite, Espeon 68 @Sitrus Berry, Reuniclus 68 @Sitrus Berry, Hatterene 69 @Sitrus Berry

*Field note:* `:MINDSCAPE` boosts Psychic ×1.5 and Dark/Ghost ×1.2, extends Trick Room/Wonder Room/Magic Room, and wakes sleepers fast. Dark attacks curdle it into Nightmare; `Topsy-Turvy` or 3 sound moves (`Psychic Noise`!) flip it `:INVERSE`. On Hard, her ace Hatterene is a 2-bar boss (`WARDEN_ACE_2BAR`).
*Tip:* Bring **Dark, Ghost and Steel** attackers that thrive *inside* Trick Room (`Kingambit`, `Aegislash`, `Gholdengo`, `Chandelure`, `Spiritomb`, `Crawdaunt`, `Incineroar`) or Taunt Bronzong/Gothitelle/Hatterene on turn 1 so she never sets Trick Room for **Mega Slowbro** and **Reuniclus**!

**Sabine Kroll (`MERIDIAN_KROLL` v0, Glass Court, `:MINDSCAPE`, if `IRONREACH_EVIDENCE`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Malamar | 72 | Focus Sash | Contrary | Superpower, Knock Off, Topsy-Turvy, Psycho Cut |
| Sharpedo | 72 | Sharpedonite | Speed Boost | Crunch, Waterfall, Psychic Fangs, Protect |
| Toxicroak | 73 | Focus Sash | Dry Skin | Fake Out, Drain Punch, Gunk Shot, Sucker Punch |
| Crawdaunt | 73 | Life Orb | Adaptability | Crabhammer, Knock Off, Aqua Jet, Swords Dance |
| Honchkrow | 74 | Scope Lens | Super Luck | Night Slash, Brave Bird, Sucker Punch, Tailwind |
| Drapion | 74 | Shuca Berry | Sniper | Knock Off, Cross Poison, Earthquake, Swords Dance |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Malamar 73 @Focus Sash, Sharpedo 73 @Sharpedonite, Toxicroak 74 @Focus Sash, Crawdaunt 74 @Life Orb, Honchkrow 75 @Scope Lens, Drapion 75 @Shuca Berry
- **Casual:** Sharpedo 68 @Sharpedonite, Honchkrow 69 @Scope Lens, Drapion 70 @Black Glasses

*Tip:* **Mega Sharpedo** (`Strong Jaw Crunch/Psychic Fangs`) and **Drapion** hit wickedly hard on `:MINDSCAPE` (Dark ×1.2!). Fighting, Fairy and Ground clean house once you survive Sharpedo's Protect speed boost.

**Optional — Vesper (Cloister Double, `:MINDSCAPE`):** Espeon 69 @Twisted Spoon, Umbreon 69 @Leftovers, Sylveon 70 @Sitrus Berry, Eevee 71 @Eviolite.

### Side quests

- **The Still Water** (`AN_OCTAVE_STILL_WATER`, The Rite of Reflection · Rec. Lv 58). Lento of the Octave (the Rite, read at Glassmere), the frozen Mirror Mere, past Glassmere (753) (742). Unlock: Badges ≥ 11. Mirror-writing in the reading-pool: the Mirror Mere froze in summer. Its singer won't leave the ice. Her reflection is under it. Reward: ₽4000, Mirror Herb; +4 pts.
- **Your Other Half** (`AN_OTHER_HALF`, The Rite of Reflection · Rec. Lv 56). a Glassmere fisherwoman, Glassmere (753). Unlock: Badges ≥ 11. Her husband came back from the Mere reversed: left-handed, kinder, and worse at fishing. She'd like the old one back. Probably. Reward: Indeedee (Female) Lv 55 (Psychic Surge); +3 pts.
- **Better Marks** (`AN_STUDENT`, The Rite of Reflection · Rec. Lv 58). a Lucent student, the Athenaeum, Lucent (344). Unlock: Badges ≥ 11. Her reflection has been attending lectures for her. It gets better marks. She is furious and wants to sit the final herself. Reward: Twisted Spoon; +3 pts.
- **The Echo That Answers First** (`AN_ECHO_HALL`, The Rite of Reflection · Rec. Lv 60). Lector Saffi Ivarne, the Speculum, Lucent (346). Unlock: Badges ≥ 12. An echo in the Speculum answers questions before they're asked. The Lectors would like to ask it one. Reward: TM48 Skill Swap; +4 pts.
- **Shadows Fall Upward** (`AN_SHADOWS_UP`, The Rite of Reflection · Rec. Lv 60). a Vigil medium, the Obsidian Barrows (760). Unlock: Badges ≥ 12. In the Barrows, shadows fall upward. Somebody's shadow has fallen all the way up and got stuck on the inverted desert in the sky. Reward: Elemental Seed ×2; +4 pts.
- **It Keeps the Rain In** (`AN_UMBRELLA`, The Rite of Reflection · Rec. Lv 55). a man with an umbrella, the Antumbra Threshold (743). Unlock: Badges ≥ 11. His umbrella keeps the rain in. He'd like it to keep the rain out. He's tried holding it the other way up. That keeps the rain up. Reward: Hatenna Lv 54 (Magic Bounce); +2 pts.

- **The Eevee Octave (Singer 7/8 — Lento, `AN_OCTAVE_STILL_WATER`):** duel on frozen Mirror Mere (742): Froslass 70 @Sitrus Berry, Glaceon 71 @Leftovers.

**Event Pokémon this chapter:**

- **Indeedee (Female)** Lv 55 (Psychic Surge): gift, Glassmere.
- **Hatenna** Lv 54 (Magic Bounce): gift, the Antumbra Threshold.

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

- **Alakazite** (Mega Stone, from Badge 12): Lucent Athenaeum, the Sealed Stacks: the Unread Shelf (map 345). **puzzle**.

### Gym 12 — Lucent Athenaeum (Ilsa Marr)

- **Puzzle (8/10, "your reflection keeps you honest"):** Mirror-wall reflection copies up/down and mirrors left/right; desync by walking one side into a wall while the other moves freely.
  - *350 Reading Room:* `U U U L`.
  - *351 Mirror Hall (26 steps, 3 desyncs):* `U U R R R R U R R U U U L L L L L L D R R U R U U L`.
  - *352 Swap Atrium:* guide reflection through thought tiles to swap pad near Q → swap → desync reflection onto P → swap back → step next to Q.
  - *Mastery — Quiet Room (356, 5 readers, 2 lie):* **Door 4** for **Magical Seed ×2**, **Twisted Spoon** and Ilsa's unsent letter to Valen.

- **Gym Trainers:**
- **Super Nerd Bede**: Bruxish 68, Beheeyem 69, Armarouge 70, Exeggutor 71 *(map 350)*
- **Psychic Caspian**: Musharna 68, Gothitelle 69, Reuniclus 70, Slowking 71 *(map 351)*
- **Psychic Cassia**: Hypno 68, Slowbro 69, Grimmsnarl 70, Farigiraf 71 *(map 351)*
- **Psychic Leander**: Indeedee 68, Claydol 69, Mandibuzz 70, Umbreon 71 *(map 352)*
- **Psychic Orla**: Hypno 68, Musharna 69, Polteageist 70, Cursola 71 *(map 352)*
- **Channeler Morgane**: Drakloak 68, Mimikyu 69, Golurk 70, Skeledirge 71 *(map 353)*
- **Badge / Seal:** **Lucid Seal (Badge 12)**. **TM29 Psychic.**
- **Level cap after:** **76**.

---

# Act IV — The Drowned Crown

*From Act IV onward, revisited Act I–II maps switch to **Bleed-spread encounter tables** (version 1 in `pbs/encounters.txt`). On the south coast, the sea has pulled back from Zenith's cliffs to expose the mud-caked spires of **Drowned Aurelia**, while the Concert of Regions prepares to vote on **Severance** at the Festival. Note: If you armed **Altered Act IV ("The Hollow Mask", `S194`)** at the Lucent Fault, see the dedicated **Ruin Route** section below alongside these chapters.*

## Chapter 14 — "Under the Mountain" (The Deep Seams)

*Maps: The Grave Road — Yesterday's Road (772), Vigil & Grave Glass (770/771), Obsidian Barrows (760, `:INVERSE`), Spinefall Gorge (761, Waterfall), The Vertebrae (773); Cragholm (360–363: Lift Galleries 363), Cragholm Lamp Galleries Gym (370–374: Bastian's Seam 374), optional Geode Hollow (764/765) & Dreaming Quarter (768), Darkglass Mine (784/785); Duneholt transit (200–209, 214), Duneholt Undersands (783), Stonesleep (788), Hindmoor (781), Dry Tide (810), Bone-Carters' Camp (930). Script: `story/33_SCRIPT_CH14.md`. **Gym 13 (Cap 76 → 80).***

### Key events

- **Bastian's AF 290 Eyewitness Account & Ring-Day (`OS_RING_DAY`, `RD-1`).** Seventy-four-year-old Warden **Bastian Ore** tells you what he saw behind the Choir loft in AF 290 (men in sunburst coats watching dials, *pleased*), then hands you Brann's Warden's Ring — your **Mega Ring** + **Aggronite** — unlocking both **Mega Evolution** and **Z-Moves**! Every Mega Stone and Z-Crystal you collected earlier wakes up immediately.
- **The Badge-Case Transmitter (`:ch14_telemetry`), Darkglass Raid & Primordial Groudon.** Larch cracks your Badge Case open and discovers a Lattice telemetry sliver (*"Voss isn't watching you. He's tuning you."*). Marchetti raids the mine (`:DARK_CRYSTAL`), and Meridian's deep drills wake **Groudon** beneath Duneholt!

### Order of events

1. **The Grave Road (`772` → `773`):** Cross Yesterday's Road, Vigil, **Obsidian Barrows (760, `:INVERSE`)**, **Spinefall Gorge (761, Waterfall)** and **The Vertebrae (773)** up to **Cragholm (360)**.
2. **Cragholm & Deep Seams Refuge (360–363):** Reunite with fugitive Larch, Rimeholt refugees, the Lantern Hollow (Rowan, or Teo/Thistle+Wick), and Corvin's field hospital (or Wenlow alone if Corvin wasn't freed). Comedy scene **"Selectively"** with Bastian vs a Directorate officer.
3. **Gym 13 — Lamp Galleries (`370–374`):** Solve the coloured-beam mirror puzzles and beat **Warden Bastian Ore** (`:CRYSTAL_CAVERN`, Singles, **Cap 76**, **Mega Aerodactyl** — the final Mega you face without your own ring!). Win the **Seam Seal (Badge 13)**, **TM76 Stealth Rock**, and **Level Cap 76 → 80**!
4. **Ring-Day (Lift Galleries 363, `OS_RING_DAY`):** Receive the **Mega Ring** and **Aggronite** (one Mega Evolution and one Z-Move per side per battle!).
5. **The Badge Case Opened (⚑ `:ch14_telemetry`, MAJOR):** *destroy it* (`VOSS-3 MERIDIAN-2`, Engine under-calibrated) / *sabotage it* (`TELEMETRY_SABOTAGED`, counts **double** on Larch's 11-lamp board and cuts Arceus's Bound fight down to 5 bars!) / *leave it* (**costs Bastian's Act V Consent and risks the Bad Ending `END_GILDED_CHAIN`!**).
6. **Darkglass Mine Raid (`784/785`):** ☠ **`GO_WILLING` "Willing"**: accept Dr. Quent's offer to "examine and remove the device painlessly" (Larch warned you never to let them examine you!). Inside the mine, **Commander Marchetti's Mega Houndoom snuffs the cavern lamps one by one with `Dark Pulse`** (`:CRYSTAL_CAVERN → :DARK_CRYSTAL`), launching the game's first dual-Mega showdown (`MERIDIAN_MARCHETTI` v1)! Thistle defects to hold the lift shaft.
7. ⚑ **`:ch14_marchetti`:** Show Marchetti the **Splitter Casing** (Ch12) or **Ironreach comm-device** (Ch9) (*"Your own Special Accounts struck Skyreach with a Plate Splitter."*) to set `MARCHETTI_TURNED` (`MERIDIAN-1`, lighting her lamp in Ch21!).
8. **Duneholt & Duneholt Undersands (`200`, `783`, `788`):** Meet Elector Kassan; descend into **Duneholt Undersands (783)** to battle **Boss Groudon (`:GROUDON_UNDERSANDS`)** among the Unown "Year of Two Weathers" glyphs. Groudon sinks back and Duneholt's aquifer begins to refill; **Stonesleep (788)** opens for rare fossils. On **Hindmoor (781)**, spot Kestrel's Meridian sponsor airship sailing toward Gravenmoor (`V102 = 15`).

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| Yesterday's Road (772) | Inverse (`:INVERSE`) | _no wild encounters_ |
| Vigil (770) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | _no wild encounters_ |
| The Obsidian Barrows (760) | Inverse (`:INVERSE`) | Grass: Xatu 68–72, Inkay 68–72, Claydol 68–72, Liepard 68–72, Mightyena 68–72, Misdreavus 68–72, Palossand 68–72, Bronzong 68–72, Golurk 68–72, Gothitelle 68–72, Musharna 68–72, Absol 68–72, Zoroark 68–72, Houndstone 68–72, Runerigus 68–72, Gardevoir 68–72 |
| Spinefall Gorge (761) | Desert (`:DESERT`) | Grass: Donphan 70–74, Rhydon 70–74, Mudsdale 70–74, Sandslash 70–74, Lycanroc 70–74, Hippowdon 70–74, Krookodile 70–74, Garganacl 70–74, Klawf 70–74, Flygon 70–74, Gogoat 70–74, Ursaring 70–74, Sudowoodo 70–74, Orthworm 70–74; Surf: Poliwhirl 68–74, Golduck 68–74, Floatzel 68–74, Azumarill 68–74, Swanna 68–74, Gyarados 68–74; Old Rod: Magikarp 43–53, Goldeen 43–53; Good Rod: Seaking 63–71, Basculin 63–71, Poliwhirl 63–71, Dratini 63–71 |
| The Vertebrae (773) | Mountain (`:MOUNTAIN`) | _no wild encounters_ |
| Cragholm (360) | Desert (`:DESERT`) | _no wild encounters_ |
| Cragholm - Lift Galleries (363) | Cave (`:CAVE`) | _no wild encounters_ |
| Geode Hollow (764) | Crystal Cavern (`:CRYSTAL_CAVERN`) | Cave: Carbink 69–74, Boldore 69–74, Sableye 69–74, Crustle 69–74, Lairon 69–74, Mawile 69–74, Nosepass 69–74, Minior 69–74, Metang 69–74, Klefki 69–74, Shuckle 69–74, Naclstack 69–74, Probopass 69–74, Steelix 69–74, Glimmora 69–74 |
| Geode Hollow B1F (765) | Crystal Cavern (`:CRYSTAL_CAVERN`) | Cave: Carbink 71–74, Graveler 71–74, Minior 71–74, Crustle 71–74, Pupitar 71–74, Metang 71–74, Aggron 71–74, Bronzong 71–74, Lunatone 71–74, Solrock 71–74, Klefki 71–74, Sableye 71–74, Garganacl 71–74, Duraludon 71–74, Steelix 71–74, Glimmora 71–74 |
| The Dreaming Quarter (768) | The Bleed (`:BLEED`) | Grass: Musharna 72–75, Hypno 72–75, Mr. Mime 72–75, Meowstic 72–75, Dusclops 72–75, Jynx 72–75, Gothitelle 72–75, Reuniclus 72–75, Malamar 72–75, Slowking 72–75, Galarian Slowpoke 72–75, Banette 72–75, Bruxish 72–75, Hatterene 72–75, Grimmsnarl 72–75, Indeedee 72–75 |
| Darkglass Mine (784) | Dark Crystal Cavern (`:DARK_CRYSTAL`) | Cave: Boldore 73–78, Carbink 73–78, Sableye 73–78, Onix 73–78, Lairon 73–78, Golurk 73–78, Krookodile 73–78, Crustle 73–78, Glimmora 73–78, Steelix 73–78, Excadrill 73–78, Doublade 73–78, Deino 73–77, Zweilous 73–78 |
| Darkglass Mine B1F (785) | Dark Crystal Cavern (`:DARK_CRYSTAL`) | Cave: Bisharp 75–79, Steelix 75–79, Golurk 75–79, Carbink 75–79, Krookodile 75–79, Garganacl 75–79, Rhydon 75–79, Boldore 75–79, Pupitar 75–79, Glimmora 75–79, Sableye 75–79, Excadrill 75–79, Zweilous 75–79, Deino 75–76, Dugtrio 75–79, Tyranitar 75–79 |
| Duneholt Undersands (783) | Desert (`:DESERT`) | Cave: Cofagrigus 73–78, Palossand 73–78, Golurk 73–78, Claydol 73–78, Sandaconda 73–78, Hippowdon 73–78, Krookodile 73–78, Dugtrio 73–78, Runerigus 73–78, Flygon 73–78, Gabite 73–78, Unown 73–78, Garganacl 73–78, Marowak 73–78 |
| Stonesleep (788) | The Bleed (`:BLEED`) | Grass: Sudowoodo 76–79, Stonjourner 76–79, Relicanth 76–79, Golurk 76–79, Runerigus 76–79, Cursola 76–79, Gigalith 76–79, Probopass 76–79, Garganacl 76–79, Omastar 76–79, Kabutops 76–79, Cradily 76–79, Armaldo 76–79, Rampardos 76–79, Bastiodon 76–79, Carracosta 76–79, Archeops 76–79, Tyrantrum 76–79, Aurorus 76–79, Aerodactyl 76–79 |
| Hindmoor (781) | Inverse (`:INVERSE`) | Grass: Mightyena 74–78, Liepard 74–78, Misdreavus 74–78, Houndoom 74–78, Honchkrow 74–78, Mandibuzz 74–78, Skuntank 74–78, Dusclops 74–78, Banette 74–78, Gourgeist 74–78, Drifblim 74–78, Thievul 74–78, Houndstone 74–78, Zoroark 74–78, Trevenant 74–78, Sneasel 74–78, Galarian Linoone 74–78; Surf: Tentacruel 73–79, Pelipper 73–79, Wailmer 73–79, Wailord 73–79, Mantine 73–79, Lapras 73–79, Sharpedo 73–79; Old Rod: Magikarp 43–53, Finneon 43–53; Good Rod: Kingler 68–76, Lumineon 68–76, Crawdaunt 68–76, Octillery 68–76 |
| The Dry Tide (810) | Desert (`:DESERT`) | _no wild encounters_ |
| The Bone-Carters' Camp (930) | Desert (`:DESERT`) | _no wild encounters_ |

**Compiled map pickups & route trainers:**

**Yesterday's Road (772):**

- **Items:** Dusk Ball (21,33) · Max Potion (49,53)
- **Hidden items:** Lagging Tail (Hidden LAGGINGTAIL, 47,11)

**Vigil (770):**

- **Items:** Soft Sand (11,34) · Dusk Stone (64,17)
- **Hidden items:** Reaper Cloth (Hidden 770 ReaperCloth, 51,47)

**The Obsidian Barrows (760):**

- **Items:** Spell Tag (23,46) · Full Restore (63,23)
- **Hidden items:** Rare Bone (Hidden RAREBONE, 37,11)

**Spinefall Gorge (761):**

- **Items:** Soft Sand (7,45) · Ultra Ball (64,51)
- **Hidden items:** Rare Bone (Hidden RAREBONE, 24,3)

**The Vertebrae (773):**

- **Items:** Hyper Potion (14,89) · Dusk Ball (47,70)
- **Hidden items:** Rock Gem (Hidden ROCKGEM, 48,8)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Engineer Brace**: Copperajah 62, Scizor 63, Klinklang 64, Aggron 65
    - **Hiker Anselm**: Lycanroc 65, Hawlucha 66, Aerodactyl 66, Archeops 67

**Cragholm (360):**

- **Items:** Hard Stone (79,41) · Revival Herb (77,65)
- **Hidden items:** Star Piece (Hidden Canyon Star Piece, 42,35)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Lady Opaline**: Sableye 70, Mawile 71, Klefki 72, Carbink 73

**Cragholm - Lift Galleries (363):**

- **Items:** Dusk Ball (33,49)
- **Hidden items:** Hard Stone (Lamp-Room Hidden Hard Stone, 17,50)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Mandate Officer Kemp** + **Mandate Officer Sayle** (double): Reuniclus 75, Bronzong 76 / Klefki 75, Dusknoir 76

**Geode Hollow (764):**

- **Items:** Light Clay (14,32) · Dusk Ball (44,33)
- **Hidden items:** Star Piece (Hidden STARPIECE, 19,15)

**Geode Hollow B1F (765):**

- **Items:** Moon Stone (8,39) · Max Elixir (45,39)
- **Hidden items:** Star Piece (Hidden STARPIECE, 34,11)

**The Dreaming Quarter (768):**

- **Items:** Spell Tag (58,30) · Moon Stone (33,47)
- **Hidden items:** Old Pendulum (Relic Old Pendulum, 19,13)

**Darkglass Mine (784):**

- **Items:** Dusk Stone (14,26) · Full Restore (47,30)
- **Hidden items:** Black Glasses (Hidden BLACKGLASSES, 21,13)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Mandate Officer Grane**: Mightyena 73, Houndoom 74, Magnezone 75

**Darkglass Mine B1F (785):**

- **Items:** Max Revive (10,41) · Dusk Ball (46,33)
- **Hidden items:** Comet Shard (Hidden COMETSHARD, 21,13)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Mandate Officer Tull**: Arcanine 73, Corviknight 74, Muk 75

**Duneholt Undersands (783):**

- **Items:** Soft Sand (9,41) · Max Potion (46,43)
- **Hidden items:** Flame Orb (Hidden FLAMEORB, 39,12)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Super Nerd Lorimer**: Drakloak 68, Indeedee 69, Aegislash 70, Claydol 71
    - **Engineer Halden**: Klang 62, Boltund 63, Jolteon 64, Magnezone 65

**Stonesleep (788):**

- **Items:** Hard Stone (8,12) · Rare Bone (49,25)
- **Hidden items:** Star Piece (Hidden STARPIECE, 30,34)

**Hindmoor (781):**

- **Items:** Dusk Ball (59,13) · Max Elixir (42,55)
- **Hidden items:** Nugget (Hidden NUGGET, 17,11)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Reflection ???**: Ditto 79, Ditto 79, Ditto 79
    - **Channeler Morag**: Gourgeist 74, Trevenant 75, Cursola 76, Mismagius 77
    - **Black Belt Ansel**: Sneasler 75, Medicham 76, Hitmontop 77, Lucario 78
    - **Rocker Cassidy**: Malamar 75, Skuntank 76, Houndoom 77, Toxtricity 78

**The Dry Tide (810):**

- **Items:** Smooth Rock (17,15) · Max Revive (78,39)
- **Hidden items:** Stardust (Hidden STARDUST, 32,46)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Well-Keeper Nasim**: Clodsire 93, Palossand 94
    - **Embalmer Thessaly**: Aromatisse 93, Runerigus 94
    - **Ashkaar Soldier**: Ninetales 88, Flygon 88

**The Bone-Carters' Camp (930):**

- **Items:** Full Restore (40,28)
- **Hidden items:** Stardust (dune, 6,5)

### Key battles

**Gym 13 — Warden Bastian Ore** (Rock, `:CRYSTAL_CAVERN`, Singles, **Cap 76**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Carbink | 74 | Light Clay | Sturdy | Stealth Rock, Reflect, Light Screen, Misty Explosion |
| Aurorus | 74 | Chople Berry | Refrigerate | Aurora Veil, Hyper Voice, Ancient Power, Earth Power |
| Cradily | 75 | Rindo Berry | Storm Drain | Giga Drain, Ancient Power, Earth Power, Recover |
| Aerodactyl "Amber" | 76 | Aerodactylite | Unnerve | Stone Edge, Dual Wingbeat, Earthquake, Taunt |
| Rhyperior | 76 | Passho Berry | Solid Rock | Stone Edge, Earthquake, Megahorn, Ice Punch |
| Gigalith "Geode" | 78 | Magical Seed | Sturdy | Power Gem, Earthquake, Body Press, Stone Edge |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Carbink 75 @Light Clay, Aurorus 76 @Light Clay, Garganacl 76 @Leftovers, Aerodactyl 77 @Aerodactylite, Rhyperior 77 @Weakness Policy, Gigalith 79 @Power Herb
- **Casual:** Carbink 71 @Light Clay, Aurorus 72 @Sitrus Berry, Aerodactyl 72 @Aerodactylite, Rhyperior 72 @Assault Vest, Gigalith 73 @Sitrus Berry

*Field note:* `:CRYSTAL_CAVERN` boosts Rock ×1.3, Dragon ×1.2, sound ×1.2 and light moves ×1.5, extends screens by 2 turns, and cycles glow colour Fire → Water → Grass → Psychic (adding that type to Rock moves). `Dark Pulse`, `Night Daze` or Sandstorm darken it to `:DARK_CRYSTAL`; 3 quakes shatter it to `:CAVE`.
*Tip:* Water, Grass, Fighting, Ground and Steel tear through his Rock wall — bring Brick Break/Psychic Fangs to clear Carbink's Light Clay screens, and watch out for **Mega Aerodactyl "Amber"** (`Tough Claws`) and **Ace Gigalith (Lv 76, Magical Seed)**.

**Commander Helene Marchetti, Darkglass Mine** (`MERIDIAN_MARCHETTI` v1, `:DARK_CRYSTAL`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Grimmsnarl | 76 | Light Clay | Prankster | Reflect, Light Screen, Taunt, Spirit Break |
| Houndoom | 76 | Houndoominite | Flash Fire | Dark Pulse, Flamethrower, Sludge Bomb, Nasty Plot |
| Arcanine | 77 | Shuca Berry | Intimidate | Flare Blitz, Wild Charge, Extreme Speed, Close Combat |
| Kingambit | 77 | Chople Berry | Defiant | Kowtow Cleave, Iron Head, Sucker Punch, Swords Dance |
| Corviknight | 78 | Leftovers | Mirror Armor | Brave Bird, Body Press, Iron Defense, Roost |
| Mabosstiff | 78 | Choice Band | Intimidate | Crunch, Jaw Lock, Play Rough, Psychic Fangs |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Grimmsnarl 77 @Light Clay, Houndoom 77 @Houndoominite, Arcanine 78 @Shuca Berry, Kingambit 78 @Chople Berry, Corviknight 79 @Leftovers, Mabosstiff 79 @Choice Band
- **Casual:** Houndoom 72 @Houndoominite, Corviknight 73 @Leftovers, Mabosstiff 74 @Sitrus Berry

*Field note:* `:DARK_CRYSTAL` boosts Dark ×1.5 and Ghost ×1.3 (+1 crit on contact) and drops non-Dark/Ghost/Rock accuracy to ×0.9. Two light moves (`Dazzling Gleam`, `Flash Cannon`) relight `:CRYSTAL_CAVERN`. Fighting and Ground handle **Mega Houndoom** cleanly.

**Boss — Primordial Groudon (`GROUDON_UNDERSANDS`, Undersands 783, `:DESERT`, uncatchable)**

- Lv 66 boss scaling (Casual 2 bars / Standard & Hard 3 bars). Break 1 summons harsh sun; Break 2 triggers Primal Reversion (`Desolate Land` evaporates Water!). Last bar calms on Harmony Resonance. *Tip:* Ground (`Earth Power`, `Earthquake`), Grass and strong special neutral hits (careful of `:DESERT` burrow resistance before sun/Primal shifts).

### Side quests

- **The Ring-Day** (`OS_RING_DAY`, The Rolls of Unearthing). Bastian Ore, Bastian's lamp-room, the lowest of the Cragholm Lift Galleries (after Gym 13) (363). Unlock: Badges ≥ 13 and !mega_ring. Bastian wants you in his lamp-room. Reward: Mega Ring, Aggronite.
- **The Old Pincer** (`EL_OLD_PINCER`, The Quiet Way · Rec. Lv 62). the Woodward, the Woodward's Hut, Gossamer Wood; the fight is in the Gossamer Heartwood (526). Unlock: Badges ≥ 12. A lantern from the Woodward: 'THE OLD PINCER HAS TAKEN THE HEARTWOOD SAP. BRING SOMEONE STRONG.'. Reward: Pinsirite; +3 pts.
- **Amber, Again** (`OS_AMBER_AGAIN`, The Rolls of Unearthing · Rec. Lv 60). Sahar Ostrand, Sahar's Dig Lab, Duneholt (209). Unlock: Badges ≥ 12. TABLET: The Old Amber held two things. The Warden kept one. Bring her the other, alive. Reward: Aerodactylite; +2 pts.
- **The Unquiet Elector** (`OS_UNQUIET_ELECTOR`, The Rolls of Unearthing · Rec. Lv 62). an embalmer of Vigil, Vigil (770). Unlock: Badges ≥ 12. A dead Elector keeps walking out of his tomb-mirror to vote. The Veiled Synod says the dead are theirs. Vigil says the dead are Vigil's. Reward: Galarian Yamask Lv 60 (Wandering Spirit); +4 pts.
- **Where the Well Went** (`OS_UNDERSANDS`, The Rolls of Unearthing · Rec. Lv 62). Sahar's foreman, the Duneholt Undersands (783). Unlock: Badges ≥ 12 and S137 CH13_FAULT. Duneholt's well is dry. The diggers think the water went down. They want someone to follow it. Reward: Telluric Seed ×2, Exp. Candy L ×2; +4 pts.
- **The Bonewright's Rite** (`OS_BONEWRIGHT`, The Rolls of Unearthing · Rec. Lv 64). Curator-Elect Nasrin Vael, Cragholm (360). Unlock: Badges ≥ 13. Reassemble a whole fossil skeleton from the pieces the Rolls have collected across Ossaria, in the right order, in front of the Curators. Reward: Ability Capsule; +5 pts.

**Event Pokémon this chapter:**

- **Galarian Yamask** Lv 60 (Wandering Spirit): gift, Vigil.
- **Pinsir "Old Pincer"** Lv 62 (Moxie): boss, Gossamer Heartwood, the great sap tree.

**Mega Stones and Z-Crystals:**

- **Aggronite** + **Mega Ring** (story gift from Bastian Ore, Cragholm Lift Galleries 363, `OS_RING_DAY`).
- **Aerodactylite** (Mega Stone, from Badge 12): Sahar's Dig Lab, Duneholt: bring her a revived Aerodactyl (map 209). quest OS_AMBER_AGAIN.
- **Pinsirite** (Mega Stone, from Badge 12): Gossamer Heartwood: the Old Pincer (map 703). **boss** EL_OLD_PINCER.
- **Gardevoirite** (Mega Stone, from Badge 13): The Looking-Glass Wood, the heart of the mirror maze (map 752). **puzzle**.
- **Abomasite** (Mega Stone, from Badge 13): The Hoarwood, under the frost-giant pine (map 701). hidden item.
- **Psychium Z** (Z-crystal, from Badge 13): Hindmoor, the humming standing stone (map 781). hidden.
- **Buginium Z** (Z-crystal, from Badge 13): The Jawbone Ridge, in a dead tree's resin (map 780). hidden.
- **Fairium Z** (Z-crystal, from Badge 13): Darkglass Mine B1F, under the shattered lamps (map 785). hidden.

### Gym 13 — Lamp Galleries (Bastian Ore)

- **Puzzle (8/10, "light remembers its colour"):** Mirrors (`/` or `\`) steer miner-lamp beams; filter crystals recolour the beam (last colour touched wins); gates open to matching colours; red alarm crystal resets.
  - *370 Lamp Room:* turn both mirrors to route the beam around the pillar to the white gate.
  - *371 Prism Gallery (blue gate — 3 turns):* **M2 → `/`, M3 → `\`, M4 → `\`** (routes lamp → M1 up → M2 east → red filter → M3 down → blue filter → M4 east → blue gate).
  - *372 Quarry:* open practice gate to advance cavern glow to green → block splitter west fork with boulder 1 for green gate → pull boulder 1 back from upper gallery and block east fork with boulder 2 for amethyst gate.
  - *Mastery — Bastian's Seam (374):* light the four crystals in Bastian's crown-story order: **amethyst, red, green, blue** (**Telluric Seed ×2**, **Light Clay**).

- **Gym Trainers:**
- **Hiker Dolph**: Golem 72, Aggron 73, Tyranitar 74 *(map 371)*
- **Lady Jacinth**: Mawile 71, Minior 72, Gigalith 73 *(map 371)*
- **Hiker Clem**: Lycanroc 70, Crustle 71, Rhyperior 72 *(map 372)*
- **Engineer Ness**: Coalossal 72, Stonjourner 73, Excadrill 74 *(map 372)*
- **Ruin Maniac Petra**: Omastar 72, Cradily 73, Armaldo 74, Archeops 75 *(map 372)*
- **Badge / Seal:** **Seam Seal (Badge 13)**. **TM76 Stealth Rock.**
- **Level cap after:** **80**.

---

## Chapter 15 — "The Hollow Cathedral"

*Maps: The Moor Road — Jawbone Ridge (780), Vigil (770), Hindmoor (781), Downflame Road (790); Gravenmoor (380–389: Vane Hall 383, Lantern Hospice 384), Hollow Cathedral Gym (390–395); Noonless Road (800), Barrow of the Wardens (804/805), Giratina's Reverse Depths (806, `:INVERSE`), The Hush (808, `:BLEED`); War Convoy / Siege Camp detours (925, 928, 930, 931). Script: `story/34_SCRIPT_CH15.md`. **Gym 14 (Cap 80 → 83).***

### Key events

- **The Cathedral Echo (`ECHO-1`) & K6.** Inside the Hollow Cathedral, Kestrel forces the Spooky Plate to replay AF 290 through **Morwen Vane's eyes**: young Voss behind the loft dials, the colourless splinter hitting your five-year-old chest, Morwen throwing herself over you, Valen's *"Find the child"*, and Edda's night ferry. Learning his mother sacrificed her name for *you*, Kestrel explodes into **K6** (⚑ `:ch15_kestrel`).
- **Giratina in the Reverse Depths (`806`).** Wounded by the Fault and Kestrel's Gauntlet, Giratina shifts Altered → Origin across a 3-bar Inverted battle — revealing it has been guarding the tear behind the world for three hundred years.

### Order of events

1. **War Convoy (`:war_convoy`, early Ch15):** Marisol's siege-runners ask you to escort sledges from Duneholt through the Steamline toward besieged Skaldfast: *relief* (food & Hyper Potions: `MARISOL+2 RES+1`, War Trust +1!) / *arms* (crates of resonant **Never-Melt Ice & Frost-Plate Shards** empowering Isenmar's Cryogonal & Lapras storm-weavers: `MARISOL+3 SIGRUN-2 RES-1`) / *refuse* (`MARISOL-2`).
2. **Jawbone Ridge (780) → Vigil (770) → Downflame Road (790) → Gravenmoor (380):** News arrives of the Siege of Skaldfast and Anja's capture (`:war_prisoner`, below). Meet **Archseer Dask** and **Warden Ysolde Ashgrave** (comedy scene *"The Dead Are Bad at This"* before entering Vane Hall).
3. **Vane Hall (383):** Kestrel's dust-sheeted childhood home (clock frozen at 11:40; grab **Scizorite** from Morwen's trophy case!). Grab **Mimikium Z** from Lantern Hospice (384).
4. **Gym 14 — Hollow Cathedral (`390–395`):** Solve the haunted-echo puzzle and defeat **Warden Ysolde Ashgrave** (`:HOLLOW_CATHEDRAL`, Singles, **Cap 80**, **Mega Sableye**!). Win the **Candle Seal (Badge 14)**, **TM30 Shadow Ball**, and **Level Cap 80 → 83**!
5. **The Cathedral Echo (`S141`):** ☠ **`GO_ECHO` "Echo"**: when Ines's echo keeps singing in the loft, choose *"Stay and listen?"* three times.
6. **K6 — Kestrel Vane (`:HOLLOW_CATHEDRAL` flickering to `:BLEED`):** ⚑ **`:ch15_kestrel`** (authored PC line): *"I'm sorry..."* (`KESTREL+1 YSOLDE+1`, +3 delayed if Redeemed) / *"I was five. She chose..."* (`KESTREL-2`; locks out `KESTREL_FALLEN`!) / *"Your mother saved my life. I'm going to make it worth it."* (`KESTREL+2 YSOLDE+2 RES+2`). Ysolde gives Kestrel **Morwen's Mismagius** and holds **Morwen's sealed letter** for the Festival.
7. **Morwen's Grave (384):** Captain **Edda Morrow** hands you **Morwen's Ring** (key item for Kestrel in Ch18!).
8. ⚑ **`:war_prisoner` (War 3, Ashkaar Siege Camp 928 / Caravan Well 931):** Odessa flies you over the lines to captured Anja: *free* her through the Steamline (`RES+1 ACCORD-1`, War Trust +1) / *exchange* at Caravan Well (`ACCORD+2`, War Trust +1) / *leave* (`RES-1`).
9. **Barrow of the Wardens (`804/805`, Sablenite & Gengarite!)** → **Giratina's Reverse Depths (`806`, `:INVERSE`)** → **Boss Giratina (`:GIRATINA_DEPTHS`)** → **The Hush (`808`)** (`V102 = 16`). *(Note: Legacy `:ch15_look_back` mirror prompt also appears here on full 23-GO Ledger saves; the full two-tier P3 Ruin Route branches at Ch13 Map 743 & Ch17 Map 826.)*

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Jawbone Ridge (780) | Mountain (`:MOUNTAIN`) | Grass: Lycanroc 72–76, Rhydon 72–76, Graveler 72–76, Donphan 72–76, Sudowoodo 72–76, Sandslash 72–76, Krookodile 72–76, Coalossal 72–76, Drapion 72–76, Excadrill 72–76, Hippowdon 72–76, Sandaconda 72–76, Garganacl 72–76, Jangmo-o 72–76, Steelix 72–76, Pupitar 72–76, Gligar 72–76, Flygon 72–76 |
| Downflame Road (790) | Inverse (`:INVERSE`) | _no wild encounters_ |
| Gravenmoor (380) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | _no wild encounters_ |
| Vane Hall (383) | none | _no wild encounters_ |
| Lantern Hospice (384) | none | _no wild encounters_ |
| The Noonless Road (800) | Inverse (`:INVERSE`) | Grass: Gourgeist 75–79, Sinistea 75–79, Phantump 75–79, Misdreavus 75–79, Trevenant 75–79, Alolan Marowak 75–79, Mimikyu 75–79, Drifblim 75–79, Banette 75–79, Honchkrow 75–79, Mandibuzz 75–79, Absol 75–79, Houndstone 75–79, Poltchageist 75–79, Lampent 75–79, Drakloak 75–79 |
| Barrow of the Wardens (804) | Cave (`:CAVE`) | Cave: Dusclops 76–81, Golbat 76–81, Golurk 76–81, Banette 76–81, Sableye 76–81, Doublade 76–81, Lampent 76–81, Haunter 76–81, Misdreavus 76–81, Cofagrigus 76–81, Palossand 76–81, Runerigus 76–81, Drakloak 76–81, Mimikyu 76–81 |
| Barrow Sanctum (805) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | Cave: Dusclops 78–82, Doublade 78–82, Lampent 78–82, Golurk 78–82, Banette 78–82, Haunter 78–82, Cofagrigus 78–82, Sableye 78–82, Drakloak 78–82, Sinistea 78–82, Mimikyu 78–82, Palossand 78–82 |
| Giratina's Reverse Depths (806) | Inverse (`:INVERSE`) | Grass: Gothitelle 78–82, Reuniclus 78–82, Malamar 78–82, Bronzong 78–82, Claydol 78–82, Beheeyem 78–82, Dusclops 78–82, Hypno 78–82, Sigilyph 78–82, Espathra 78–82, Houndstone 78–82, Dusknoir 78–82, Gengar 78–82 |
| The Hush (808) | The Bleed (`:BLEED`) | Grass: Mismagius 79–82, Gourgeist 79–82, Trevenant 79–82, Banette 79–82, Gengar 79–82, Dusknoir 79–82, Chandelure 79–82, Jellicent 79–82, Dhelmise 79–82, Polteageist 79–82, Cofagrigus 79–82, Alolan Marowak 79–82, Cursola 79–82, Aegislash 79–82, Drakloak 79–82, Runerigus 79–82, Dragapult 79–82 |
| The Caravan Well (931) | none | _no wild encounters_ |

**Compiled map pickups & route trainers:**

**The Jawbone Ridge (780):**

- **Items:** Full Restore (10,23) · Max Revive (32,51)
- **Hidden items:** Hard Stone (Hidden HARDSTONE, 69,13)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Hiker Gunnar**: Hisuian Avalugg 73, Lycanroc 74, Steelix 75, Garganacl 76
    - **Cool Trainer Rosalind**: Skarmory 74, Mamoswine 75, Kingdra 76, Lucario 77
    - **Cool Trainer Brask**: Turtonator 75, Flygon 76, Salamence 77

**Downflame Road (790):**

- **Items:** Spell Tag (8,15) · Full Restore (72,13)
- **Hidden items:** Dusk Stone (Hidden DUSKSTONE, 32,49)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Gentleman Ashby**: Galarian Slowking 75, Mr. Rime 76, Aegislash 77, Polteageist 78
    - **Psychic Seren**: Musharna 75, Indeedee 76, Bronzong 77, Gardevoir 78

**Gravenmoor (380):**

- **Items:** Reaper Cloth (8,16) · Dusk Stone (74,48)
- **Hidden items:** Spell Tag (56,54)

**The Noonless Road (800):**

- **Items:** Max Elixir (11,35) · Dusk Ball (74,9)
- **Hidden items:** Spell Tag (Hidden SPELLTAG, 31,46)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Channeler Wenna**: Hisuian Typhlosion 77, Froslass 78, Banette 79, Dusknoir 80
    - **Channeler Ilse**: Drakloak 78, Mimikyu 79, Hatterene 80, Gengar 81

**Barrow of the Wardens (804):**

- **Items:** Dusk Stone (12,13) · Reaper Cloth (36,26)
- **Hidden items:** Cleanse Tag (Hidden 804 CleanseTag, 14,26)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Gentleman Faraday**: Hisuian Samurott 78, Golurk 79, Doublade 80, Aegislash 81

**Barrow Sanctum (805):**

- **Items:** Spell Tag (12,24)
- **Hidden items:** Max Revive (Hidden 805 MaxRevive, 26,24)

**Giratina's Reverse Depths (806):**

- **Items:** Dusk Stone (8,28) · Max Elixir (23,10)
- **Hidden items:** PP Max (Hidden 806 PPMax, 31,10)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Reflection ???**: Ditto 79, Ditto 79, Ditto 79

**The Hush (808):**

- **Items:** Spell Tag (14,24) · Cleanse Tag (55,11)
- **Hidden items:** Dusk Stone (Hidden 808 DuskStone, 14,10)

**The Caravan Well (931):**

- **Items:** Soft Sand (14,13)

### Key battles

**Gym 14 — Warden Ysolde Ashgrave** (Ghost, `:HOLLOW_CATHEDRAL`, Singles, **Cap 80**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Sableye | 78 | Sablenite | Prankster | Will-O-Wisp, Foul Play, Recover, Knock Off |
| Spiritomb | 79 | Roseli Berry | Infiltrator | Poltergeist, Sucker Punch, Will-O-Wisp, Curse |
| Dusknoir | 80 | Colbur Berry | Frisk | Poltergeist, Shadow Sneak, Brick Break, Pain Split |
| Cofagrigus | 81 | Magical Seed | Mummy | Shadow Ball, Body Press, Iron Defense, Will-O-Wisp |
| Gengar | 81 | Focus Sash | Cursed Body | Shadow Ball, Sludge Bomb, Focus Blast, Destiny Bond |
| Chandelure "Vigil" | 83 | Colbur Berry | Flash Fire | Shadow Ball, Mystical Fire, Energy Ball, Calm Mind |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Sableye 80 @Focus Sash, Spiritomb 81 @Roseli Berry, Mimikyu 82 @Life Orb, Cofagrigus 82 @Magical Seed, Gengar 83 @Gengarite, Chandelure 84 @Choice Scarf
- **Casual:** Sableye 75 @Sablenite, Dusknoir 76 @Leftovers, Cofagrigus 76 @Sitrus Berry, Gengar 76 @Sitrus Berry, Chandelure 77 @Spell Tag

*Field note:* `:HOLLOW_CATHEDRAL` boosts Ghost ×1.5 and sound ×1.3, lets Ghost & Normal hit each other, adds Ghost typing to Fire, and guarantees `Will-O-Wisp` hits. Three holy moves (`Dazzling Gleam`, `Sacred Sword`, `Heal Bell`) **consecrate** it (Ghost/Dark ×0.8, Fairy ×1.2, Normal hits Ghost super effectively!), though Ghost rites (`Curse`, `Destiny Bond`) undo it. On Hard, she swaps to Mega Gengar (`Shadow Tag` + Perish Song).
*Tip:* Fast Dark types (`Weavile`, `Hydreigon`, `Kingambit`, `Krookodile`, `Tyranitar`) or consecrated Fairy/Normal sweepers dismantle her line. Watch **Cofagrigus** (`Magical Seed`), **Gengar**, and **Ace Chandelure (Lv 80, Spell Tag)**!

**K6 — Kestrel Vane, Hollow Cathedral** (`:HOLLOW_CATHEDRAL` / `:BLEED`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 76 | Choice Scarf | Reckless | Brave Bird, Close Combat, Double-Edge, U-turn |
| Mismagius | 76 | Focus Sash | Levitate | Shadow Ball, Mystical Fire, Thunderbolt, Destiny Bond |
| Scizor | 77 | Occa Berry | Technician | Bullet Punch, U-turn, Knock Off, Swords Dance |
| Hydreigon | 77 | Choice Specs | Levitate | Draco Meteor, Dark Pulse, Flash Cannon, Earth Power |
| **Starter**† | 78 | Charti Berry | Blaze | (regenerated for the swapped species) |
| Aegislash "Morwen" | 79 | Weakness Policy | Stance Change | King's Shield, Shadow Ball, Close Combat, Shadow Sneak |

*Bag: Full Restore, Full Restore; IV 31/31,31,31,0,31,31.*

- **Hard:** Staraptor 77 @Choice Scarf, Mismagius 77 @Focus Sash, Scizor 78 @Occa Berry, Hydreigon 78 @Choice Specs, Starter 79 @Charti Berry, Aegislash 80 @Weakness Policy
- **Casual:** Staraptor 73 @Sitrus Berry, Scizor 74 @Metal Coat, Hydreigon 74 @Sitrus Berry, Starter 75 @Sitrus Berry, Aegislash 75 @Spell Tag

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* **Hydreigon** (`@Choice Specs`) has evolved! Bring Fairy or Fighting to answer Hydreigon and Krookodile, and Fire/Ground/Ghost for **Scizor** and **Aegislash**.

**Boss — Giratina (`GIRATINA_DEPTHS`, Reverse Depths 806, `:INVERSE`, uncatchable)**

- Lv 82 boss scaling (Casual 2 bars / Standard & Hard 3 bars; shifts Altered → Origin on last bar). Remember `:INVERSE` flips the entire type chart — **Normal and Fighting hit Ghost super effectively**, while Dragon/Ghost/Ice/Fairy become *resisted*! Bring Normal/Fighting heavy hitters (`Staraptor`, `Lopunny`, `Snorlax`, `Lucario`, `Machamp`)!

### Side quests

- **The Smile Behind the Glass** (`AN_SMILE_BEHIND_GLASS`, The Rite of Reflection · Rec. Lv 64). Lector Saffi Ivarne, the Speculum, Lucent (346). Unlock: Badges ≥ 13. MIRROR-WRITING: Somebody's reflection in the Speculum is smiling with too many teeth. Reward: Mawilite; +3 pts.
- **The Saga of the Glass Dunes** (`IS_SAGA_OF_THE_ICE`, The Tally · Rec. Lv 70). Bersi Gullsong, Skaldfast (921). Unlock: Badges ≥ 13. Bersi wants to sing the war. Truthfully, for once. He needs a witness who stood on the glass. Reward: Lapras "Saga" Lv 45 (Water Absorb); +5 pts.
- **Nine Hundred and Ninety-Nine** (`AN_GIMMIGHOUL_COINS`, The Rite of Reflection · Rec. Lv 64). a lantern-priest, Gravenmoor (380). Unlock: Badges ≥ 13. Gimmighoul coins keep turning up in the Gravenmoor collection plates. The priests want to know where they're coming from. Reward: Relic Gold, Gimmighoul Coin ×9; +3 pts.
- **Behind the Glass** (`AN_BEHIND_THE_GLASS`, The Rite of Reflection · Rec. Lv 70). Archseer Dask's reflection, the Palace of Glass, Lucent (347). Unlock: Badges ≥ 14 and S143 CH15_GIRATINA_DONE. Antumbra's last rite: spend one night as your own reflection. Reward: Ability Patch; +5 pts.

**Event Pokémon this chapter:**

- **Frigibax "Sledge"** Lv 35 (Thermal Exchange): gift, the Rimed Sands trench-head.
- **Sinistea (Antique)** Lv 64 (Cursed Body): battle, Vane Hall's music room.
- **Bronzong "Six O'Clock"** Lv 66 (Heavy Metal): battle, the Barrow Sanctum.
- **Gimmighoul** Lv 64 (Rattled): battle, the Gravenmoor Synod reliquary.

**Mega Stones and Z-Crystals:**

- **Mawilite** (Mega Stone, from Badge 13): The Speculum, Lucent: the smile behind the glass (Rite of Reflection rank 2) (map 346). quest AN_SMILE_BEHIND_GLASS.
- **Scizorite** (Mega Stone, from Badge 13): Vane Hall, Gravenmoor: Morwen Vane's trophy case (map 383). item.
- **Sablenite** (Mega Stone, from Badge 14): Barrow of the Wardens, a looted grave-niche the Sableye mine for its gems (map 804). hidden item.
- **Gengarite** (Mega Stone, from Badge 14): Barrow Sanctum, the altar of the nameless Warden (map 805). item.
- **Mimikium Z** (Z-crystal, from Badge 13): Lantern Hospice, Gravenmoor: sewn into a Pikachu-shaped rag doll (map 384). item.

### Gym 14 — Hollow Cathedral (Ysolde Ashgrave)

- **Puzzle (8/10, "the dead remember"):** Re-enact the echoing candles and nave plaques across rooms 390–394 to quiet the cathedral choir and open Ysolde's sanctum.
- **Gym Trainers:**
- **Channeler Edwina**: Drifblim 74, Banette 75, Chandelure 76 *(map 391)*
- **Gentleman Mortimer**: Sinistcha 76, Gholdengo 77, Aegislash 78 *(map 391)*
- **Channeler Beatrix**: Jellicent 75, Cofagrigus 76, Dusknoir 77 *(map 392)*
- **Channeler Grizel**: Sableye 75, Mismagius 76, Gengar 77 *(map 392)*
- **Hollow Acolyte**: Trevenant 77, Dusknoir 78, Skeledirge 79 *(map 392)*
- **Lady Ermengarde**: Froslass 76, Polteageist 77, Chandelure 78 *(map 393)*
- **Badge / Seal:** **Candle Seal (Badge 14)**. **TM30 Shadow Ball.**
- **Level cap after:** **83**.

---

## Chapter 16 — "The Machine & The Sump Raid" (Clear Air)

*Maps: Slag Mesa (801), Smokestack Parade (811), Cogsworth (400–402, Workers' Canteen 407, Clock Tower 408), Strade Works Gym (410–414), Strade Works Infiltration (403 Foundry Floor, 404 Casting Floor, 405 Drafting Vault, 406 Engine Core Chamber); Interlude IV — Mirefen Stilt-Walks (220) & Quiet Ward (223). Script: `story/35_SCRIPT_CH16.md`. **Gym 15 (Cap 83 → 86).** Traveling crew: **PC + Rook Calder**.*

### Key events

- **The Arbiter Engine Blueprints & Freeing Zekrom (`ZEK-1`).** Inside Strade Works' Drafting Vault (`405`), you uncover the Arbiter Engine schematics (`Calibration subject: UNIMPRINTED-01`), force Warden **Magnus Strade** to face what his steel tolerances are building (⚑ `:ch16_magnus`), and snap the containment cables binding **Zekrom** (`:ZEKROM_ENGINE`) — costing Voss the Engine's primary core!
- **Interlude IV — "The Sump Raid" (`SUMP-1`, Wenlow's Sacrifice).** Controlling **Wenlow** in Mirefen during Meridian's *"Operation Clear Air"*, you evacuate the Quiet Ward patients and hide Sweetrot addicts among the Fixed. At the end of the stilt-walk, **Wenlow dies shielding nine-year-old Ama's stretcher behind his bruised Chansey's `Protect` barrier against a collar-overclocked `Magnezone`'s overloaded `Hyper Beam / Zap Cannon`** — leaving his dented Ebbmouth bandage tin rolling across the wet planks. *This death cannot be prevented.*

### Order of events

1. **Slag Mesa (801, hidden Absolite!)** → **Smokestack Parade (811, hidden Poisonium Z!)** → **Cogsworth (400–408):** Reunite with off-camera **Rook Calder** in the Workers' Canteen (407, comedy scene *"Chat Has Opinions"*). Visit **Clock Tower (408)** for Magnus's bond scene.
2. **Gym 15 — Strade Works (`410–414`):** Master the tick-driven conveyor/press puzzle and defeat **Warden Magnus Strade** (`:FACTORY`, Singles, **Cap 83**, **Mega Metagross**!). Win the **Gear Seal (Badge 15)**, **TM91 Flash Cannon**, **HM06 Dive** (from Cogsworth's bathysphere works, usable immediately with 15 badges!), and **Level Cap 83 → 86**!
3. **Strade Works Infiltration (`403`–`406`, Strict No-Jokes Zone):** Solve the sorting-line puzzle on Foundry Floor (403) for **Metagrossite**.
   - ⚑ **`:ch16_rook`:** Rook holds Spire footage of Kroll — *leak now* (`MERIDIAN-2 HOLLOW+1`, Rook is fired and loses grid access!) / *hold* (`ROOK_CUTS_GRID` — **essential for Rook's Act V Consent & cutting Lumen's grid in Ch21!**).
   - **Drafting Vault (405):** Copy the Arbiter blueprints. ☠ **`GO_OVERTIME` "Overtime"**: keep copying past the shift whistle!
   - ⚑ **`:ch16_magnus` (MAJOR):** *expose him* (`MAGNUS_EXPOSED`, `ACCORD+1 MERIDIAN-2 VOSS-1`, helps discredit Voss if paired with Rook's leak) / *appeal to his conscience* (`MAGNUS_KEPT_FAITH` — **required for Magnus's Act V Consent AND disabling the Engine's governor in Ch21!**).
   - **Casting Floor (404) Tag Battle:** **PC + Rook (`LEADER_ROOK` v16) vs Commander Marchetti (`v2`) & Dr. Quent (`v1`)** on `:FACTORY → :SCRAPYARD`!
   - **Engine Core Chamber (406):** Free **Boss Zekrom (`:ZEKROM_ENGINE`)** (`:ch16_zekrom`, `ZEKROM_FREED`, `RES+1`).

4. **Interlude IV — "The Sump Raid" (`220`, `223`):** Play as **Wenlow** defending the Quiet Ward against Directorate officers until his Chansey's Protect barrier breaks under an overclocked Magnezone's beam. Dawn: ride the supply-lift down toward smoking Underveil with Rook (`V102 = 17`).

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Slag Mesa (801) | Wasteland (`:WASTELAND`) | Grass: Muk 77–81, Weezing 77–81, Garbodor 77–81, Magneton 77–81, Klang 77–81, Sandaconda 77–81, Hippowdon 77–81, Krookodile 77–81, Galarian Meowth 77–81, Copperajah 77–81, Durant 77–81, Ferrothorn 77–81, Galarian Stunfisk 77–81, Revavroom 77–81, Excadrill 77–81 |
| The Smokestack Parade (811) | City (`:CITY`) | _no wild encounters_ |
| Cogsworth (400) | Factory (`:FACTORY`) | Surf: Tentacruel 75–81, Pelipper 75–81, Sharpedo 75–81, Wailord 75–81, Mantine 75–81; Old Rod: Magikarp 47–57, Remoraid 47–57; Good Rod: Remoraid 72–80, Octillery 72–80, Kingler 72–80, Clawitzer 72–80 |
| Strade Works - Foundry Floor (403) | Factory (`:FACTORY`) | _no wild encounters_ |
| Strade Works - Casting Floor (404) | none | _no wild encounters_ |
| Strade Works - Drafting Vault (405) | none | _no wild encounters_ |
| Strade Works - Engine Core Chamber (406) | none | _no wild encounters_ |
| Cogsworth - Workers' Canteen (407) | none | _no wild encounters_ |
| Cogsworth Clock Tower (408) | none | _no wild encounters_ |

**Compiled map pickups & route trainers:**

**The Slag Mesa (801):**

- **Items:** Black Sludge (14,21) · Max Potion (74,33)
- **Hidden items:** Nugget (Hidden NUGGET, 46,51)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Scientist Hale**: Galarian Stunfisk 78, Ferrothorn 79, Klinklang 80, Magnezone 81
    - **Rocker Vex**: Scolipede 77, Galarian Weezing 78, Alolan Muk 79, Toxtricity 80
    - **Biker Ratchet**: Scrafty 79, Krookodile 80, Revavroom 81
    - **Engineer Doyle**: Perrserker 77, Klefki 78, Copperajah 79, Garbodor 80

**The Smokestack Parade (811):**

- **Items:** Iron Ball (14,17) · Assault Vest (111,31)
- **Hidden items:** Nugget (Hidden NUGGET, 60,39)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Engineer Maeve**: Torkoal 79, Camerupt 80, Coalossal 81
    - **Scientist Ilkley**: Electivire 78, Porygon2 79, Rotom (Fan Rotom) 80, Magnezone 81
    - **Mandate Officer Penrose**: Houndoom 78, Mightyena 79, Corviknight 80, Arcanine 81

**Cogsworth (400):**

- **Items:** Metal Coat (70,44) · Synthetic Seed (7,16) · Ultra Ball (70,62)
- **Hidden items:** Nugget (51,18)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Gentleman Cardew**: Alolan Persian 79, Klinklang 80, Bronzong 81, Aegislash 82
    - **Cool Trainer Delphine**: Hisuian Goodra 79, Metagross 80, Gyarados 81, Volcarona 82

**Strade Works - Foundry Floor (403):**

- **Items:** Metal Coat (4,16) · Synthetic Seed (39,12) · Max Revive (26,7)
- **Hidden items:** Rare Candy (403 RareCandy, 6,29)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Foreman Briggs**: Excadrill 80, Conkeldurr 81, Machamp 82
    - **Scientist Pask**: Klinklang 81, Rotom (Heat Rotom) 82, Magnezone 82
    - **Foreman Oyelaran**: Rhyperior 81, Steelix 82, Copperajah 82

**Strade Works - Casting Floor (404):**

- **Trainers** (Standard; Hard +1, Casual −1):
    - **Iron Marshal Helene** + **Null Architect Percival** (double): Houndoom 84, Corviknight 84, Mabosstiff 85 / Bronzong 84, Magnezone 84, Porygon-Z 85

**Cogsworth Clock Tower (408):**

- **Items:** Metal Coat (14,11)

### Key battles

**Gym 15 — Warden Magnus Strade** (Steel, `:FACTORY`, Singles, **Cap 83**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Ferrothorn | 81 | Occa Berry | Iron Barbs | Stealth Rock, Leech Seed, Power Whip, Gyro Ball |
| Excadrill | 82 | Air Balloon | Mold Breaker | Drill Run, Iron Head, Rock Slide, Swords Dance |
| Kingambit | 83 | Chople Berry | Supreme Overlord | Kowtow Cleave, Iron Head, Sucker Punch, Swords Dance |
| Klinklang "Mark One" | 84 | Synthetic Seed | Clear Body | Shift Gear, Gear Grind, Wild Charge, Magnet Rise |
| Scizor | 84 | Occa Berry | Technician | Bullet Punch, U-turn, Dual Wingbeat, Swords Dance |
| Metagross "Engine" | 86 | Metagrossite | Clear Body | Meteor Mash, Zen Headbutt, Hammer Arm, Bullet Punch |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31/31,31,31,0,31,31.*

- **Hard:** Ferrothorn 83 @Occa Berry, Excadrill 84 @Focus Sash, Magnezone 85 @Air Balloon, Klinklang 85 @Synthetic Seed, Kingambit 86 @Chople Berry, Metagross 87 @Metagrossite
- **Casual:** Ferrothorn 78 @Rocky Helmet, Kingambit 79 @Black Glasses, Klinklang 79 @Sitrus Berry, Scizor 79 @Metal Coat, Metagross 80 @Metagrossite

*Field note:* `:FACTORY` boosts Steel ×1.5, Electric/Fire ×1.2, doubles `Gear Grind`, and lets Fire moves soften Steel plating (30% Def −1). An explosion or **3 Earthquakes** wreck the floor into **`:SCRAPYARD`**, stripping his Steel boost and making **Water super effective on Steel**!
*Tip:* Fire (×4 on **Ferrothorn** & **Scizor**) and Ground (`Earthquake` ×3 to wreck the floor!) crush his line. Watch **Kingambit** (`Supreme Overlord` Sucker Punch late!), **Excadrill** (`Life Orb`), and **Ace Mega Metagross "Engine" (Lv 83, +1 Def on Mega)**!

**Casting Floor Tag Battle — PC + Rook vs Marchetti (`v2`) & Quent (`v1`)** (`:FACTORY → :SCRAPYARD`)

- **Partner Rook:** Rotom (Heat Rotom) 69 @Sitrus Berry, Toxtricity 70 @Throat Spray, Electivire 71 @Life Orb
- **Marchetti (`MERIDIAN_MARCHETTI` v2):** Houndoom 84 @Houndoominite, Corviknight 84 @Occa Berry, Mabosstiff 85 @Chople Berry
- **Quent (`MERIDIAN_QUENT` v1):** Bronzong 84 @Mental Herb, Magnezone 84 @Air Balloon, Porygon-Z 85 @Life Orb

**Boss — Zekrom (`ZEKROM_ENGINE`, Engine Core 406, `:FACTORY → :SCRAPYARD`, uncatchable)**

- Lv 85 boss scaling (Casual 2 / Standard 3 / Hard 4 bars). Each break snaps a containment cable (+1 Atk); Break 2 wrecks the floor to `:SCRAPYARD` and teaches `Bolt Strike`; final bar frees Zekrom (`:freed`). *Tip:* Ground, Fairy, Dragon and Ice (watch Steel types getting paralysed on `:SCRAPYARD`).

### Side quests

- **The Doll Who Waited** (`EL_DOLL_WHO_WAITED`, The Quiet Way · Rec. Lv 68). A doll in the attic, Thistledown Manor attic (547). Unlock: Badges ≥ 14. A lantern with a child's scrawl: 'SOMETHING KNOCKS IN THE THISTLEDOWN ATTIC. IT WANTS ITS BUTTONS.'. Reward: Banettite, Ghostium Z; +2 pts.
- **Return to Sender** (`ZE_RETURN_TO_SENDER`, The Prize Exchange · Rec. Lv 68). Postmaster Halloran, Gale Post Hall, Skyreach (325). Unlock: Badges ≥ 14. CALL FOR PROPOSALS #0412: DEAD LETTERS, THREE (3). DELIVER BY HAND. PRIZE: ONE (1) DRAWER, CLEARED. Reward: Pidgeotite, Electrium Z; +2 pts.
- **The Laureate's Prize** (`ZE_LAUREATE`, The Prize Exchange · Rec. Lv 72). Registrar Odalys Venn, the Prize Exchange, Lumen City (194). Unlock: Badges ≥ 14. The Exchange's highest prize: enter a machine of your own design in the Cogsworth Invention Bout. Your machine is your team. Reward: Ability Patch; +5 pts.
- **The Lift Strike** (`NA_LIFT_STRIKE`, The Gutter Book · Rec. Lv 70). the lift-workers' union, Midstair (830). Unlock: Badges ≥ 14. The cable-lift workers have stopped every lift between Zenith and Nadir. The Directorate wants them moving by morning. Reward: ₽6000; +4 pts.

**Event Pokémon this chapter:**

- **Varoom "Lugnut"** Lv 40 (Overcoat): gift, the Workers' Canteen, Cogsworth.
- **Heatmor "Torch"** Lv 67 (Flash Fire): battle, the Slagglass, on the Slag Mesa.
- **Galarian Weezing "Clear Air"** Lv 67 (Neutralizing Gas): battle, the tallest chimney of the Smokestack Parade.

**Mega Stones and Z-Crystals:**

- **Absolite** (Mega Stone, from Badge 14): The Slag Mesa, under the warning-cairn on the mesa's lip (map 801). hidden item.
- **Banettite** (Mega Stone, from Badge 14): Thistledown Manor attic: the doll who waited (map 547). quest EL_DOLL_WHO_WAITED.
- **Pidgeotite** (Mega Stone, from Badge 14): Gale Post Hall, Skyreach: the dead-letter bag (map 325). quest ZE_RETURN_TO_SENDER.
- **Metagrossite** (Mega Stone, from Badge 14): Strade Works Foundry Floor, the sorting-line puzzle (map 403). **puzzle**.
- **Poisonium Z** (Z-crystal, from Badge 14): The Smokestack Parade, a soot-black vent (map 811). hidden.
- **Ghostium Z** (Z-crystal, from Badge 14): Thistledown Manor attic: the doll who waited (map 547). quest EL_DOLL_WHO_WAITED (with the Banettite).
- **Electrium Z** (Z-crystal, from Badge 14): Gale Post Hall, Skyreach: the dead-letter drawer (map 325). quest ZE_RETURN_TO_SENDER (with the Pidgeotite).

### Gym 15 — Strade Works (Magnus Strade)

- **Puzzle (9/10, "tolerances"):** Every step (or punching the time-clock) advances the conveyor tick by 1; presses slam on beat; a crate slammed by a press jams it permanently open!
  - *410 Gatehouse:* ride belt, punch clock once so beat-2 press lifts.
  - *411 Assembly Line:* pull **A, then B** → ride belt 2 to C platform → pull **C** → punch clock twice before beat-3 press on belt 5.
  - *412 Crane Bay:* drop crate 1 on lane 2 two tiles upstream of press P2 to jam it → reverse lane 3 with lever C and drop crate 2 to jam P4 → time P1 & P3 with the clock.
  - *Mastery — Tolerance Lab (414):* land 3 crates in 3 bays on the same tick (belts 5, 7, 8) for **Synthetic Seed ×2**, **Metal Coat**, and Magnus's gauge.

- **Gym Trainers:**
- **Engineer Brace**: Copperajah 62, Scizor 63, Klinklang 64, Aggron 65 *(map 411)*
- **Super Nerd Garrod**: Metang 54, Doublade 55, Klefki 56, Revavroom 57 *(map 411)*
- **Scientist Thora**: Stunfisk 62, Toxtricity 63, Arctozolt 64, Cetitan 65 *(map 412)*
- **Super Nerd Nim**: Heliolisk 68, Bellibolt 69, Eelektross 70, Luxray 71 *(map 412)*
- **Cool Trainer Galen**: Eelektrik 69, Galvantula 70, Dracozolt 70, Magnezone 71 *(map 412)*
- **Mandate Officer Mallory**: Arcanine 83, Corviknight 84 *(map 412)*
- **Badge / Seal:** **Gear Seal (Badge 15)**. **TM91 Flash Cannon.**
- **Level cap after:** **86**.
- **Field move unlocked:** **Dive (HM06)** from Cogsworth's bathysphere works, usable immediately with 15 badges!

---

## Chapter 17 — "The Drowned Crown"

*Maps: The Drowned Road — Midstair (830), The Brink (832, `:STORMFRONT`), Hanging Stair (820, `:SCRAPYARD`), The Drownings (821, `:WATER_SURFACE`), Under the Drownings (822, Dive); Underveil (420–425: Lantern Tiers, Moon Market 423, Sump Docks 424, Barons' Stair 425), Hall of Whispers Gym (430–434: **The Ledger 434**); optional Accord Archive (838) & Ironbloom (828); Drowned Aurelia (Dive) — Drowned Spires (824), Air Halls (825), Sun Court / Gilded Throne Vault (826). Script: `story/36_SCRIPT_CH17.md`. **Gym 16 (Cap 86 → 88, Double Battle).** Act IV Climax.*

### Key events

- **Nadir Independence & Nyx's Bargain (`:ch17_nyx`).** In the smoking morning after the Sump Raid (`GO_INTO_THE_LINE`), Underveil declares independence from the Moon Market steps. After Gym 16, **Nyx Calloway** admits she sold Voss the entrance to Aurelia two years ago and offers you the Prism Arena schematics in trade for your secret.
- **Drowned Aurelia Sun Court & Voss's True Lineage (`:ch17_voss_offer`).** Diving beneath the drained south coast, you read the true Prismfall murals and stand beside the AF 0 keystone cradle — which blazes with all eighteen colours at your chest: **you carry a splinter of the Legend Plate.** **Aurelian Voss** unveils himself as heir to **House Aurel** and makes his offer (*refuse / feign / accept*).

### Order of events

1. **The Brink (832, hidden Charizardite Y!) → Hanging Stair (820) → The Drownings (821, hidden Swampertite!) → Under the Drownings (822, hidden Waterium Z!) → Underveil (420–425):** On **Barons' Stair (425)**, Meridian's iron **Bastiodon** shield-wall advances backed by collar-overclocked **Magnezone & Inteleon** locking `Flash Cannon` / `Snipe Shot` onto the gap. ☠ **`GO_INTO_THE_LINE` "Into the Line"**: pull free of Nyx's courier and step between the shield wall and the crowd (*"They didn't choose. The collar did."*). Stay back and the Bell Tower halts the advance cleanly.
2. **Moon Market (423):** Nadir declares independence; comedy scene **"The Price"** before the gym. *Optional:* repeatable rematch vs **Riot Punk Zara (`PUNK_ZARA` v1)**!
3. **Gym 16 — Hall of Whispers (`430–434`):** Solve the stealth-lantern and dossier-vault puzzles and beat **Warden Nyx Calloway** (`:NEW_MOON`, **Double Battle**, **Cap 86**, **Mega Absol**!). Win the **Umbra Seal (Badge 16)**, **TM79 Dark Pulse**, and **Act V Level Cap 86 → 88**!
4. ⚑ **`:ch17_nyx`:** *trade your secret* (`NYX_BARGAIN_TAKEN`, `NYX+4`, **ensures Nyx's Act V Consent & surgical comms blackout in Ch21!**) / *refuse* (`NYX-2`).
5. *Optional (high Accord Standing):* **Accord Archive (838)** — read Maren's Secret Articles and receive Brann's confession & Maren's original Hymn page early.
6. **Dive into Drowned Aurelia (`824` → `826`, 30-step breath puzzle below):** *Optional post-Gym 16 cameo:* **Amaria & Titania (Reborn)** (`FESTIVAL_AMARIA` v1 + `FESTIVAL_TITANIA` v1, Double Battle, `S186`) in Aurelia's flooded galleries (**Liquidation TM**, **Assault Vest**, and a calf **Lapras**!).
7. **The Sun Court (`826`):** ☠ **`GO_THE_THRONE` "The Throne"**: ignore Sahar's warning (*"Don't touch anything gold"*) and sit on Gilded King Aurelius's throne!
8. **Voss's Offer (⚑ `:ch17_voss_offer`, MAJOR):** *refuse* (`VOSS-2`) / *feign* (`VOSS_FEIGNED`, `VOSS+2`) / *accept* (`VOSS_ACCEPTED`, `VOSS+3 MERIDIAN+3 NYX-2 RES-1`, opens `END_CONCORD_DAWN` path!).
9. **Sun Court Rear-Guard Battle (`:CAVE`):** Beat **Sabine Kroll (`MERIDIAN_KROLL` v1)** — or **Dr. Quent (`MERIDIAN_QUENT` v2)** if Kroll was publicly exposed in Ch13!
10. **★ TIER 2 HARD POINT OF NO RETURN — FULL ACT V RUIN ROUTE (`Map 826`):** If you are on **Altered Act IV (`S194`)**, cleared all 3 Act IV Ruin Gauntlets (`RG1`–`RG3`), AND hold **`>= 13` canonical Game Overs including `>= 2` Act IV GOs** (or full `23/23` Ledger), **Gilded King Aurelius** speaks through the AF 0 mirror while Juno & Kestrel confront you at the airlock (⚑ **`:ruin_act5_choice`**). Choosing **"Drop the Mask — Break All Seven Crowns"** locks **`S193 RUIN_ROUTE_ACTIVE = true`** permanently (and kneeling triggers Ruin Game Over **`GO_R_KNEEL`**!). *(See the **Ruin Route** section below!)*
11. **Underveil Docks:** Brann confesses that the Crown kills its Sovereign and Valen has weeks left. **END OF ACT IV (`V102 = 18`).**

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| Midstair (830) | Scrapyard (`:SCRAPYARD`) | _no wild encounters_ |
| The Brink (832) | Stormfront (`:STORMFRONT`) | _no wild encounters_ |
| The Hanging Stair (820) | Scrapyard (`:SCRAPYARD`) | Grass: Magneton 78–82, Klinklang 78–82, Klang 78–82, Metang 78–82, Scrafty 78–82, Muk 78–82, Bronzong 78–82, Bisharp 78–82, Excadrill 78–82, Copperajah 78–82, Perrserker 78–82, Duraludon 78–82, Toxicroak 78–82, Garbodor 78–82, Skarmory 78–82, Skuntank 78–82, Scizor 78–82 |
| The Drownings (821) | Water Surface (`:WATER_SURFACE`) | Grass: Skuntank 79–83, Kilowattrel 79–83, Pelipper 79–83, Cramorant 79–83, Wugtrio 79–83, Scrafty 79–83, Honchkrow 79–83, Alolan Muk 79–83, Corviknight 79–83, Pincurchin 79–83; Surf: Tentacruel 79–83, Pelipper 79–83, Wailord 79–83, Sharpedo 79–83, Mantine 79–83, Barraskewda 79–83, Drednaw 79–83, Jellicent 79–83, Staryu 79–83, Dragalge 79–83, Seadra 79–83, Wishiwashi 79–83, Lapras 79–83; Old Rod: Magikarp 51–61, Finneon 51–61; Good Rod: Lumineon 76–83, Seadra 76–83, Kingler 76–83, Clawitzer 76–83 |
| Under the Drownings (822) | Underwater (`:UNDERWATER`) | Grass: Lanturn 79–84, Lumineon 79–84, Relicanth 79–84, Dhelmise 79–84, Mantine 79–84, Octillery 79–84, Huntail 79–84, Gorebyss 79–84, Cursola 79–84, Corsola 79–84, Alomomola 79–84, Bruxish 79–84, Pyukumuku 79–84, Jellicent 79–84, Kingdra 81–84 |
| Underveil - Lantern Tiers (420) | New Moon (`:NEW_MOON`) | _no wild encounters_ |
| Underveil - Moon Market (423) | New Moon (`:NEW_MOON`) | _no wild encounters_ |
| Underveil - Sump Docks (424) | Corrosive Mire (`:CORROSIVE_MIRE`) | _no wild encounters_ |
| Accord Archive (838) | Mindscape (`:MINDSCAPE`) | _no wild encounters_ |
| Ironbloom (828) | The Bleed (`:BLEED`) | Grass: Ferrothorn 82–85, Klefki 82–85, Ferroseed 82–85, Aggron 82–85, Steelix 82–85, Scizor 82–85, Metang 82–85, Corviknight 82–85, Skarmory 82–85, Excadrill 82–85, Duraludon 82–85, Bisharp 82–85, Mawile 82–85, Copperajah 82–85, Magnezone 82–85, Aegislash 82–85, Metagross 83–85 |
| Aurelia - Drowned Spires (824) | Underwater (`:UNDERWATER`) | Grass: Relicanth 80–84, Dhelmise 80–84, Jellicent 80–84, Lanturn 80–84, Clawitzer 80–84, Omastar 80–84, Kabutops 80–84, Carracosta 80–84, Gorebyss 80–84, Huntail 80–84, Mantine 80–84, Bruxish 80–84, Barbaracle 80–84, Dracovish 80–84, Arctovish 80–84 |
| Aurelia - Air Halls (825) | Cave (`:CAVE`) | Cave: Crawdaunt 81–85, Toxapex 81–85, Skuntank 81–85, Drapion 81–85, Scrafty 81–85, Toxicroak 81–85, Bisharp 81–85, Golbat 81–85, Clawitzer 81–85, Barbaracle 81–85, Quagsire 81–85, Seismitoad 81–85, Alolan Muk 81–85, Honchkrow 81–85 |
| Aurelia - Gilded Throne Vault (826) | Cave (`:CAVE`) | Cave: Golurk 82–85, Bronzong 82–85, Claydol 82–85, Sigilyph 82–85, Cofagrigus 82–85, Carbink 82–85, Klefki 82–85, Runerigus 82–85, Doublade 82–85, Metang 82–85, Duraludon 82–85, Aegislash 82–85, Gigalith 82–85, Stonjourner 82–85 |

**Compiled map pickups & route trainers:**

**Midstair (830):**

- **Items:** Dusk Ball (39,7)
- **Hidden items:** Max Potion (Hidden 830 MaxPotion, 39,42)

**The Brink (832):**

- **Items:** Magnet (17,10) · Max Revive (59,45)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Bird Keeper Skye**: Electrode 68, Kilowattrel 69, Eelektross 70, Magnezone 71
    - **Psychic Astra**: Beheeyem 68, Sigilyph 69, Bronzong 70, Metagross 71

**The Hanging Stair (820):**

- **Items:** Metal Coat (59,24) · Full Restore (13,59)
- **Hidden items:** Star Piece (Hidden 820 StarPiece, 52,62)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Black Belt Baz**: Rufflet 65, Staraptor 66, Flamigo 66, Hawlucha 67
    - **Crush Girl Zia**: Emolga 66, Zebstrika 67, Drifblim 68, Lucario 69
    - **Pokémon Ranger Ivy**: Luxray 66, Meganium 67, Rillaboom 68, Hydrapple 69

**The Drownings (821):**

- **Items:** Dive Ball (68,52) · Big Pearl (12,49)
- **Hidden items:** Mystic Water (Hidden 821 MysticWater, 49,53)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Fisherman Aegir**: Veluza 64, Slowking 65, Vaporeon 66, Dondozo 67
    - **Swimmer Ondine**: Comfey 66, Gardevoir 67, Primarina 68, Florges 69
    - **Sailor Rolf**: Tatsugiri 64, Tentacruel 65, Feraligatr 66, Inteleon 67

**Under the Drownings (822):**

- **Items:** Relic Gold (32,9) · Big Pearl (55,42)
- **Hidden items:** Water Stone (Hidden 822 WaterStone, 10,41)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Swimmer Havard**: Barbaracle 64, Clawitzer 65, Golisopod 66, Swampert 67
    - **Swimmer Marit**: Veluza 64, Slowbro 65, Barbaracle 66, Golisopod 67

**Underveil - Lantern Tiers (420):**

- **Items:** Dusk Stone (8,17) · Black Sludge (74,42) · Dusk Ball (55,59)
- **Hidden items:** Magical Seed (420 MagicalSeed, 22,60)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Mandate Officer Mallory** + **Mandate Officer Kade** (double): Arcanine 83, Corviknight 84 / Magnezone 83, Mabosstiff 84

**Underveil - Moon Market (423):**

- **Items:** Magical Seed (7,11) · Dark Gem (40,11)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Sump Baron Mother Gutter**: Alolan Muk 83, Toxapex 84, Skuntank 84, Muk 84
    - **Riot Punk Zara**: Grafaiai 86, Scrafty 86, Obstagoon 86, Alolan Muk 86, Toxtricity 87

**Underveil - Sump Docks (424):**

- **Items:** Dive Ball (7,7) · Max Potion (36,27)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Fisherman Lowell**: Ludicolo 66, Espathra 67, Gallade 68, Greninja 69

**Accord Archive (838):**

- **Items:** Wise Glasses (6,12) · Light Clay (28,12)
- **Hidden items:** Star Piece (Hidden 838 StarPiece, 11,23)

**Ironbloom (828):**

- **Items:** Iron Plate (32,14) · Synthetic Seed (53,37)
- **Hidden items:** Max Revive (Hidden 828 MaxRevive, 14,42)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Painter Odilon**: Espathra 66, Golduck 67, Gardevoir 68, Florges 69

**Aurelia - Drowned Spires (824):**

- **Items:** Relic Crown (22,47) · Splash Plate (68,28)
- **Hidden items:** Old-World Scale (Relic Old-World Scale, 44,46)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Gilder Automaton Terrace Warden**: Bronzong 83, Klinklang 84, Golurk 84
    - **Gym Leader Amaria** + **Gym Leader Titania** (double): Ludicolo 76, Milotic 76, Kingdra 77, Lapras 78 / Corviknight 76, Mawile 76, Kingambit 77, Aegislash 78

**Aurelia - Air Halls (825):**

- **Items:** Relic Gold (8,21) · Full Restore (40,21)
- **Hidden items:** Star Piece (Hidden 825 StarPiece, 35,11)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Gym Leader Amaria** + **Gym Leader Titania** (double): Starmie 97, Golisopod 97, Ludicolo 98, Milotic 98, Kingdra 99, Lapras 100 / Klefki 96, Escavalier 97, Corviknight 98, Mawile 98, Kingambit 99, Aegislash 100
    - **Gym Leader Amaria** + **Gym Leader Titania** (double): Ludicolo 76, Milotic 76, Kingdra 77, Lapras 78 / Corviknight 76, Mawile 76, Kingambit 77, Aegislash 78

**Aurelia - Gilded Throne Vault (826):**

- **Items:** Star Piece (6,31)
- **Hidden items:** Max Revive (Hidden 826 MaxRevive, 22,35)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Null Architect Percival**: Bronzong 86, Magnezone 86, Rotom (Wash Rotom) 87, Aegislash 87, Metagross 88, Porygon-Z 88
    - **Infiltrator Sabine**: Sharpedo 86, Toxicroak 86, Honchkrow 87, Obstagoon 87, Kingambit 88, Drapion 88

### Key battles

**Gym 16 — Warden Nyx Calloway** (Dark, `:NEW_MOON`, **Double Battle**, **Cap 86**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Grimmsnarl | 85 | Light Clay | Prankster | Fake Out, Reflect, Light Screen, Taunt |
| Weavile | 86 | Magical Seed | Pickpocket | Fake Out, Night Slash, Triple Axel, Ice Shard |
| Absol "Omen" | 86 | Absolite | Super Luck | Night Slash, Sucker Punch, Play Rough, Protect |
| Umbreon | 87 | Roseli Berry | Inner Focus | Foul Play, Snarl, Helping Hand, Taunt |
| Zoroark "Nobody" | 87 | Focus Sash | Illusion | Night Daze, Sludge Bomb, Flamethrower, Protect |
| Honchkrow | 89 | Life Orb | Super Luck | Night Slash, Brave Bird, Sucker Punch, Tailwind |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Grimmsnarl 87 @Covert Cloak, Weavile 87 @Magical Seed, Absol 88 @Absolite, Kingambit 88 @Chople Berry, Zoroark 89 @Choice Specs, Honchkrow 90 @Scope Lens
- **Casual:** Grimmsnarl 81 @Light Clay, Weavile 81 @Sitrus Berry, Absol 82 @Absolite, Umbreon 82 @Leftovers, Zoroark 83 @Sitrus Berry

*Field note:* `:NEW_MOON` boosts Dark ×1.5, drops non-Dark/Ghost accuracy to ×0.9, weakens `Moonblast` (×0.75), and lets 3 Dark Pulses/Night Dazes deepen it to an Abyss — while **3 light moves (`Dazzling Gleam`, `Flash Cannon`) relight Lamplight** (restoring accuracy and boosting Fire/Electric ×1.2!).
*Tip:* Use **Fighting, Bug and Dazzling Gleam** (not Moonblast!) to pierce her illusions and relight the lamps. Watch **Grimmsnarl**'s screens, **Mega Absol "Omen"** (`Magic Bounce`), **Zoroark**'s Illusion, and **Ace Honchkrow (Lv 86)**!

**Sun Court Rear-Guard — Sabine Kroll (`MERIDIAN_KROLL` v1, `:CAVE`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Sharpedo | 86 | Sharpedonite | Speed Boost | Crunch, Waterfall, Psychic Fangs, Protect |
| Toxicroak | 86 | Focus Sash | Dry Skin | Fake Out, Drain Punch, Gunk Shot, Sucker Punch |
| Honchkrow | 87 | Scope Lens | Super Luck | Night Slash, Brave Bird, Sucker Punch, Tailwind |
| Obstagoon | 87 | Flame Orb | Guts | Facade, Knock Off, Close Combat, Obstruct |
| Kingambit | 88 | Chople Berry | Supreme Overlord | Kowtow Cleave, Iron Head, Sucker Punch, Swords Dance |
| Drapion | 88 | Shuca Berry | Sniper | Knock Off, Cross Poison, Earthquake, Swords Dance |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Sharpedo 87 @Sharpedonite, Toxicroak 87 @Focus Sash, Honchkrow 88 @Scope Lens, Obstagoon 88 @Flame Orb, Kingambit 89 @Chople Berry, Drapion 89 @Shuca Berry
- **Casual:** Sharpedo 83 @Sharpedonite, Honchkrow 84 @Scope Lens, Obstagoon 84 @Sitrus Berry, Drapion 84 @Scope Lens

- **Or Dr. Quent (`MERIDIAN_QUENT` v2) if Kroll was exposed in Ch13:** Bronzong 86 @Mental Herb, Magnezone 86 @Air Balloon, Rotom (Wash Rotom) 87 @Rindo Berry, Aegislash 87 @Weakness Policy, Metagross 88 @Metagrossite, Porygon-Z 88 @Choice Scarf.

**Optional Cameo — Amaria & Titania (Reborn)** (`FESTIVAL_AMARIA` v1 + `FESTIVAL_TITANIA` v1, Double Battle, `:WATER_SURFACE`, Aurelia, `S186`)

- **Amaria:** Ludicolo 76 @Life Orb, Milotic 76 @Leftovers, Kingdra 77 @Damp Rock, Lapras 78 @Leftovers
- **Titania:** Corviknight 76 @Leftovers, Mawile 76 @Life Orb, Kingambit 77 @Black Glasses, Aegislash 78 @Weakness Policy

**Optional — Riot Punk Zara (`PUNK_ZARA` v1, Underveil Moon Market 423, `:NEW_MOON`, repeatable)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Grafaiai "Stencil" | 86 | Focus Sash | Prankster | Gunk Shot, Knock Off, Parting Shot, Taunt |
| Scrafty | 86 | Leftovers | Intimidate | Drain Punch, Knock Off, Bulk Up, Fake Out |
| Obstagoon | 86 | Flame Orb | Guts | Facade, Knock Off, Obstruct, Close Combat |
| Alolan Muk | 86 | Black Sludge | Poison Touch | Knock Off, Poison Jab, Shadow Sneak, Curse |
| Toxtricity "Voltage" | 87 | Throat Spray | Punk Rock | Overdrive, Sludge Bomb, Boomburst, Snarl |

*Bag: Full Restore, Full Restore; IV 31.*

- **Hard:** Grafaiai 86 @Focus Sash, Scrafty 86 @Leftovers, Obstagoon 87 @Flame Orb, Alolan Muk 87 @Black Sludge, Toxtricity 87 @Throat Spray
- **Casual:** Grafaiai 83 @Sitrus Berry, Obstagoon 84 @Flame Orb, Alolan Muk 84 @Black Sludge, Toxtricity 84 @Sitrus Berry

### Side quests

- **The Forge Remembers** (`AS_FORGE_REMEMBERS`, The Trial by Flames). Brann Holloway, the Hearthguild Hall, Cindervault (after the Ring) (244). Unlock: Badges ≥ 15 and quest_done(:OS_RING_DAY); after OS_RING_DAY. Brann found something in the slag. Reward: Cameruptite.
- **Old Cinder** (`AS_OLD_CINDER`, The Trial by Flames · Rec. Lv 72). Roost-keeper Tarn, Pyre Keep, the Dragon Roosts (248). Unlock: Badges ≥ 15. WRIT: The war-Charizard Old Cinder will not leave the high roost. Its rider fell at the front. Bring it down, honourably. Reward: Charizardite X, Dragonium Z; +3 pts.
- **The Brazier Writ** (`AS_BRAZIER_WRIT`, The Trial by Flames · Rec. Lv 75). Legate Varra Kosk, the Crucible, Cindervault (240). Unlock: Badges ≥ 15. WRIT OF THE BRAZIER: the Crucible keeps one heartstone for one who earns it without being born to a dragon. Reward: Salamencite, Firium Z; +4 pts.
- **Dogs of the Moon Market** (`NA_MOON_MARKET_DOGS`, The Gutter Book · Rec. Lv 74). Six-Fingers Ottoline, the Moon Market, Underveil (423). Unlock: Badges ≥ 15. CHALK: BARONS' KENNEL. THREE CAGES. NOBODY SAW NOTHING. Reward: Houndoominite, Darkinium Z; +3 pts.
- **The Tyrant's Heart** (`OS_TYRANT_HEART`, The Rolls of Unearthing · Rec. Lv 75). Curator-Elect Nasrin Vael, the Cragholm lift-house rack; the dig is on the Vertebrae (360). Unlock: Badges ≥ 15. TABLET: A tyrant's heart lies in the third vertebra. Dig it out whole. Reward: Tyranitarite, Groundium Z; +4 pts.
- **Mother Gutter's Ledger** (`NA_GUTTER_DEBTS`, The Gutter Book · Rec. Lv 72). Mother Gutter, the Moon Market, Underveil (423). Unlock: Badges ≥ 15. Three debtors in the Moon Market owe the oldest sump-baron in Nadir. Collect, pay it yourself, or forgive it. She'll know either way. Reward: +4 pts.

**Event Pokémon this chapter:**

- **Charizard "Old Cinder"** Lv 72 (Solar Power): boss, Pyre Keep, the Dragon Roosts (high roost).

**Mega Stones and Z-Crystals:**

- **Sharpedonite** (Mega Stone, from Badge 15): Underveil Sump Docks, a harpooned Sharpedo jaw in the net-loft (map 424). hidden item.
- **Swampertite** (Mega Stone, from Badge 15): The Drownings, a mud-bank islet (Surf) (map 821). hidden item.
- **Charizardite Y** (Mega Stone, from Badge 15): The Brink, the wind-scoured ledge above the drop (map 832). hidden item.
- **Cameruptite** (Mega Stone, from Badge 15): Hearthguild Hall, Cindervault: Brann's spare (map 244). quest AS_FORGE_REMEMBERS.
- **Charizardite X** (Mega Stone, from Badge 15): Pyre Keep Dragon Roosts: Old Cinder, a retired Legion war-Charizard (map 248). **boss** AS_OLD_CINDER.
- **Gyaradosite** (Mega Stone, from Badge 15): Aurelia - Drowned Spires, the flooded bell (Dive) (map 824). hidden item.
- **Houndoominite** (Mega Stone, from Badge 15): Underveil Moon Market: the Barons' kennel (Gutter Book) (map 423). quest NA_MOON_MARKET_DOGS.
- **Tyranitarite** (Mega Stone, from Badge 15): Cragholm rack: the tyrant's heart (Rolls of Unearthing rank 2) (map 360). quest OS_TYRANT_HEART.
- **Garchompite** (Mega Stone, from Badge 15): The Dry Tide, a sand-sunk caravan (map 810). hidden item.
- **Salamencite** (Mega Stone, from Badge 15): The Crucible, Cindervault: the brazier writ (Trial by Flames rank 2) (map 240). quest AS_BRAZIER_WRIT.
- **Firium Z** (Z-crystal, from Badge 15): The Crucible: the brazier's own sliver (map 240). quest AS_BRAZIER_WRIT (with the Salamencite).
- **Groundium Z** (Z-crystal, from Badge 15): Cragholm rack, the tyrant's heart dig (map 360). quest OS_TYRANT_HEART (with the Tyranitarite).
- **Darkinium Z** (Z-crystal, from Badge 15): Underveil Moon Market, the Barons' kennel (map 423). quest NA_MOON_MARKET_DOGS (with the Houndoominite).
- **Dragonium Z** (Z-crystal, from Badge 15): Pyre Keep: sewn into Old Cinder's harness (map 248). **boss** AS_OLD_CINDER (with the Charizardite X).
- **Waterium Z** (Z-crystal, from Badge 15): Under the Drownings, a drowned shrine (Dive) (map 822). hidden.

### Gym 16 — Hall of Whispers (Nyx Calloway) & Drowned Aurelia

- **Gym Puzzle (9/10, "information is the key"):** Guards patrol on steps (see 3 tiles in dark, 5 in lamplight) and turn to inspect opened shuttered lanterns; alcoves are blind spots.
  - *430 Vestibule:* open lantern → slip behind guard.
  - *431 Gallery of Shadows:* open lantern 2 (turns guard 1 north) → wait in alcove for guard 2 → open lantern 4 at exit → close lantern 2 behind you.
  - *432 The Vault (12 actions; A toggles d1/d5, B d1/d2, C d4/d5):* `d1 → R1, d5 → R3, d3 → R2, take B, d3 → R3, d5 → R1, take A, d1 → H, d2 → R2, d3 → R3, take C, d4 → X`.
  - *Mastery — The Ledger (434, built!):* slip past two guards and sell one dossier back to Nyx for **Magical Seed ×2**, **Black Glasses**, and a strongbox bonus!

- **Gym Trainers:**
- **Burglar Tully**: Pawniard 54, Weezing 55, Gengar 56, Overqwil 57 *(map 431)*
- **Burglar Latch**: Varoom 51, Tinkatuff 52, Drapion 53 *(map 431)*
- **Gambler Jeb**: Porygon2 66, Obstagoon 67, Wyrdeer 68, Snorlax 69 *(map 431)*
- **Rocker Bragi**: Eiscue 58, Komala 59, Drampa 60, Cloyster 61 *(map 432)*
- **Lady Rosamund**: Ribombee 54, Galarian Ponyta 54, Klefki 55, Whimsicott 56, Tinkaton 57 *(map 432)*
- **Cool Trainer Lucasta**: Zweilous 66, Zoroark 67, Incineroar 68, Tyranitar 69 *(map 432)*
- **Badge / Seal:** **Umbra Seal (Badge 16)**. **TM79 Dark Pulse.**
- **Level cap after:** **88**.
- **Drowned Aurelia Dive Puzzle (`824–826`, 30-step breath; sunken bells refill air):**
  - *824 Drowned Spires:* ring west bell rope to tip air to middle spire (splits 41-step swim into 20 + 21).
  - *825 Air Halls:* alternate draining floodgates into 824, diving and surfacing three times.
  - *826 Gilded Throne Vault:* open gates **1 and 3** → climb alcove 3's stair → open gate **2** from inside the alcove!

---

# Act V — Sovereign

## Chapter 18 — "The Hymn of Return" (Once Upon a Time)

*Maps: The Blind Road — The Throat (852, `:NEW_MOON`), Blindwater (840, `:CAVE`), Lightless Deep (844 `:DARK_CRYSTAL` / 845 `:NEW_MOON`), optional Inverted Ward (848, `:INVERSE`), Mothwell (850), Gloamwood Verge (841); Gloaming Duskwood (440–443: Great Tree Roots 443), Storybook Gym (450–455). Script: `story/37_SCRIPT_CH18.md`. **Gym 17 (Cap 88 → 90, Double Battle).***

### Key events

- **Pecharunt in the Lightless Deep (`:PECHARUNT_DEEP`).** Defeating the Binding Mochi legend snaps Sweetrot's hold over Nadir's thralls and reveals the complete truth of Elowen's myth: Pecharunt enthralled the Loyal Three centuries ago and sent them against the Gossamer Ogre.
- **The Full Hymn of Return & K7 (`:ch18_kestrel_ring`, `GO_STAY_OUT`).** Warden **Celestine Aubade** — who cannot tell a lie — teaches you the complete **Hymn of Return** (*"Not chained, not broken, not bought, not crowned: given back, as a gift is found."*). Beneath the Great Tree Roots, 18-badge Kestrel begs you to stay out of Crownhaven.

### Order of events

1. **The Blind Road (`852` → `845`) & Boss Pecharunt (`:PECHARUNT_DEEP`):** Follow Corvin's/Wenlow's Sweetrot trace beneath the drained Sump to **Mother Gutter** and **Boss Pecharunt** (`:DARK_CRYSTAL → :NEW_MOON`). Beating it frees Nadir's Sweetrot victims (and if `OGERPON_TRUSTED`, Ogerpon walks beside you to Gloaming!).
2. *Optional:* **Inverted Ward (848)**, **Mothwell (850, Snorlium Z!)** and **Gloamwood Verge (841, Galladite!)**.
3. **Gloaming Duskwood (`440–443`):** Celestine dissolves Prince Caedmon's Forest Compact checkpoint with one sentence. *Optional:* visit **Queen Maelis** in her dusk-garden for the **Royal Writ** (guarantees Wardguard escort to Crownhaven).
4. **Lantern-Moth Market:** ☠ **`GO_FAIR_BARGAIN` "Fair Bargain"**: accept *"the answer to your mother's last question"* without asking the price first! Comedy scene **"Phrasing"** before the gym.
5. **Gym 17 — Storybook Gym (`450–455`):** Solve the truth-bound logic puzzles and beat **Warden Celestine Aubade** (`:FAIRY_TALE`, **Double Battle**, **Cap 88**, **Mimikium Z**!). Win the **Oath Seal (Badge 17)**, **TM21 Dazzling Gleam**, and **Level Cap 88 → 90**!
6. **The Hymn of Return & K7 (Great Tree Roots 443, `:FAIRY_TALE`):** Hear the full Hymn, then battle **Kestrel (K7)**.
   - ⚑ **`:ch18_kestrel_ring` (MAJOR):** *give Morwen's Ring now* (`KESTREL+3 YSOLDE+2`, **prevents `KESTREL_FALLEN` and unlocks Mega Scizor at K8!**) / *keep*.
   - ☠ **`GO_STAY_OUT` "Somebody Else's Story"**: answer *Yes* when Kestrel begs you to stay out of Crownhaven and let him walk away.

7. ⚑ **`:war_legend` (War 4):** *calm Kyogre* (`RES+2 MARISOL-1`, War Trust +1) / *wake Reshiram* (`SIGRUN+1 RES-2`) / *neither* (War Trust +1; keeps both legends off the Glass Dunes so Reshiram is fought at Wyrmrest instead!).
8. *Optional after Badge 17:* **Shiv cameo (Desolation)** (`FESTIVAL_SHIV` v1, *Dreamwalker*, `AN_SHIV`, `S187`) in Gloaming's dusk-chapels! `V102 = 19`.

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Throat (852) | New Moon (`:NEW_MOON`) | _no wild encounters_ |
| The Blindwater (840) | Cave (`:CAVE`) | Cave: Golbat 83–85, Amoonguss 83–85, Weavile 83–85, Malamar 83–85, Sableye 83–85, Drapion 83–85, Krookodile 83–85, Zweilous 83–85, Honchkrow 83–85, Absol 83–85, Zoroark 83–85, Parasect 83–85, Shiinotic 83–85, Thievul 83–85, Breloom 83–85, Deino 83–85, Obstagoon 83–85; Surf: Whiscash 79–85, Quagsire 79–85, Crawdaunt 79–85, Gyarados 79–85, Seismitoad 79–85; Old Rod: Magikarp 48–58, Barboach 48–58; Good Rod: Barboach 78–84, Whiscash 78–84, Crawdaunt 78–84, Basculin 78–84 |
| Lightless Deep (844) | Dark Crystal Cavern (`:DARK_CRYSTAL`) | Cave: Weavile 83–85, Sableye 83–85, Malamar 83–85, Drapion 83–85, Bisharp 83–85, Zweilous 83–85, Crobat 83–85, Grimmsnarl 83–85, Honchkrow 83–85, Noivern 83–85, Dusclops 83–85, Zoroark 83–85, Deino 83–85, Tyranitar 83–85, Pupitar 83–85, Morpeko 83–85, Hydreigon 83–85 |
| Lightless Deep B1F (845) | Deep Earth (`:DEEP_EARTH`) | Cave: Zweilous 82–86, Weavile 82–86, Honchkrow 82–86, Mandibuzz 82–86, Krookodile 82–86, Absol 82–86, Tyranitar 82–86, Skuntank 82–86, Shiftry 82–86, Cacturne 82–86, Mightyena 82–86, Obstagoon 82–86, Scrafty 82–86, Sableye 82–86, Hydreigon 82–86 |
| The Inverted Ward (848) | Inverse (`:INVERSE`) | Grass: Malamar 83–87, Ditto 83–87, Zoroark 83–87, Kecleon 83–87, Sableye 83–87, Shuckle 83–87, Inkay 83–87, Spinda 83–87, Smeargle 83–87, Mr. Mime 83–87, Castform 83–87, Absol 83–87, Blissey 83–87, Snorlax 83–87, Slaking 83–87, Porygon2 83–87 |
| Mothwell (850) | Cave (`:CAVE`) | _no wild encounters_ |
| The Gloamwood Verge (841) | Silkwood (`:SILKWOOD`) | Grass: Whimsicott 81–86, Floette 81–86, Lilligant 81–86, Aromatisse 81–86, Slurpuff 81–86, Granbull 81–86, Azumarill 81–86, Ribombee 81–86, Shiinotic 81–86, Comfey 81–86, Grimmsnarl 81–86, Alcremie 81–86, Clefable 81–86, Wigglytuff 81–86, Dedenne 81–86, Mimikyu 81–86, Hatterene 81–86, Gardevoir 81–86, Togekiss 81–86; Surf: Tentacruel 81–86, Azumarill 81–86, Swanna 81–86, Pelipper 81–86, Lapras 81–86, Mantine 81–86; Old Rod: Magikarp 48–58, Luvdisc 48–58; Good Rod: Luvdisc 80–86, Alomomola 80–86, Staryu 80–86, Corsola 80–86 |
| Gloaming (440) | Fairy Tale (`:FAIRY_TALE`) | _no wild encounters_ |
| Great Tree Roots (443) | Silkwood (`:SILKWOOD`) | _no wild encounters_ |

**Compiled map pickups & route trainers:**

**The Throat (852):**

- **Items:** Dusk Stone (46,36) · Toxic Orb (14,72)
- **Hidden items:** Max Elixir (Hidden MAXELIXIR, 55,67)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Moon Broker Silas**: Alolan Persian 93, Gholdengo 94
    - **Lantern Acolyte Osric**: Drifblim 93, Houndstone 94

**The Blindwater (840):**

- **Items:** Damp Rock (14,11) · Star Piece (61,53)
- **Hidden items:** Big Pearl (Hidden BIGPEARL, 38,34)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Harpooner Sten**: Dhelmise 92, Overqwil 93
    - **Lamp-Runner Tansy**: Ampharos 93, Glimmora 94
    - **Wardguard Aldous**: Falinks 94, Gallade 95

**Lightless Deep (844):**

- **Items:** Black Sludge (37,27) · Max Revive (29,10)

**Lightless Deep B1F (845):**

- **Items:** Spell Tag (29,28) · Big Pearl (14,10)

**The Inverted Ward (848):**

- **Items:** Twisted Spoon (9,5) · Max Potion (26,5)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Cantor Anselm**: Wigglytuff 94, Noivern 95
    - **Reflection ???**: Ditto 79, Ditto 79, Ditto 79

**Mothwell (850):**

- **Items:** Luminous Moss (60,16)
- **Hidden items:** Honey (Hidden 850 Honey, 12,48)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Bug Catcher Jasper**: Boltund 66, Heracross 67, Pinsir 68, Luxray 69
    - **Picnicker Hattie**: Maushold 66, Heliolisk 67, Oinkologne 68, Stoutland 69

**The Gloamwood Verge (841):**

- **Items:** Miracle Seed (49,34) · Big Root (59,71)
- **Hidden items:** Fairy Gem (Hidden FAIRYGEM, 14,34)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Thornguard Captain Rowe**: Tsareena 86, Trevenant 86, Rillaboom 87
    - **Watch-Captain Brome**: Bronzong 88, Brambleghast 88, Ferrothorn 88, Hydrapple 89
    - **Mandate Officer Mallory**: Arcanine 83, Corviknight 84

**Gloaming (440):**

- **Items:** Fairy Feather (73,63) · Shiny Stone (11,61)
- **Hidden items:** Magical Seed (53,63)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Champion Shiv**: Sableye 96, Liepard 97, Hypno 98, Malamar 98, Cinccino 99, Ambipom 100
    - **Champion Shiv**: Sableye 80, Liepard 81, Hypno 82, Malamar 82, Cinccino 83, Ambipom 84

**Great Tree Roots (443):**

- **Items:** Pixie Plate (32,26) · Big Root (13,21)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Lone Blade Kestrel**: Staraptor 86, Mismagius 86, Scizor 87, Hydreigon 87, Charizard 88, Aegislash 89

### Key battles

**Boss — Pecharunt (`PECHARUNT_DEEP`, Lightless Deep 844/845, `:DARK_CRYSTAL → :NEW_MOON`, uncatchable)**

- Lv 90 boss scaling (Casual 2 / Standard & Hard 3 bars). Break shifts `:DARK_CRYSTAL` into `:NEW_MOON`; final bar frees the thralls (`:freed`). Ground, Ghost and Dark break its Poison/Ghost bulk cleanly (relight lamps if accuracy drops).

**Gym 17 — Warden Celestine Aubade** (Fairy, `:FAIRY_TALE`, **Double Battle**, **Cap 88**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Tinkaton | 87 | Shuca Berry | Mold Breaker | Fake Out, Gigaton Hammer, Play Rough, Knock Off |
| Alcremie | 88 | Magical Seed | Aroma Veil | Decorate, Dazzling Gleam, Recover, Protect |
| Mawile | 88 | Life Orb | Intimidate | Play Rough, Iron Head, Sucker Punch, Protect |
| Mimikyu | 89 | Mimikium Z | Disguise | Play Rough, Shadow Claw, Shadow Sneak, Trick Room |
| Togekiss "Vigilant" | 89 | Babiri Berry | Serene Grace | Follow Me, Air Slash, Tailwind, Aura Sphere |
| Sylveon "Vow" | 91 | Throat Spray | Pixilate | Hyper Voice, Draining Kiss, Psyshock, Protect |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31/31,31,31,0,31,31.*

- **Hard:** Tinkaton 89 @Covert Cloak, Mawile 89 @Life Orb, Mimikyu 90 @Mimikium Z, Azumarill 90 @Kebia Berry, Togekiss 91 @Babiri Berry, Sylveon 92 @Magical Seed
- **Casual:** Tinkaton 84 @Sitrus Berry, Alcremie 83 @Leftovers, Mimikyu 83 @Mimikium Z, Togekiss 84 @Leftovers, Sylveon 85 @Pixie Plate

*Field note:* `:FAIRY_TALE` boosts Fairy & Dragon ×1.5, Steel ×1.3, blade moves ×1.3 (Steel hits Dragons ×1.5), adds Dragon typing to Fire, and doubles `Draining Kiss`. **Three Dragon moves rouse `:DRAGONS_DEN`!** Instead of a Mega, Celestine fires **`Mimikium Z` ("Let's Snuggle Forever")**! On Hard, her ace Sylveon is a 2-bar boss (`WARDEN_ACE_2BAR`).
*Tip:* **Steel and Poison** (`Metagross`, `Scizor`, `Gholdengo`, `Corviknight`, `Toxapex`, `Salazzle`, `Gengar`) crush her Fairy core; break **Mimikyu**'s Disguise before its Z-Move nukes a key ally, and disrupt **Togekiss** (`Follow Me`) + **Alcremie** (`Calm Mind` / `Magical Seed`) early!

**K7 — Kestrel Vane, Great Tree Roots** (`:FAIRY_TALE`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 86 | Choice Scarf | Reckless | Brave Bird, Close Combat, Double-Edge, U-turn |
| Mismagius | 86 | Focus Sash | Levitate | Shadow Ball, Mystical Fire, Thunderbolt, Destiny Bond |
| Scizor | 87 | Occa Berry | Technician | Bullet Punch, U-turn, Knock Off, Swords Dance |
| Hydreigon | 87 | Choice Specs | Levitate | Draco Meteor, Dark Pulse, Flash Cannon, Earth Power |
| **Starter**† | 88 | Charti Berry | Blaze | (regenerated for the swapped species) |
| Aegislash "Morwen" | 89 | Weakness Policy | Stance Change | King's Shield, Shadow Ball, Close Combat, Shadow Sneak |

*Bag: Full Restore, Full Restore; IV 31/31,31,31,0,31,31.*

- **Hard:** Staraptor 87 @Choice Scarf, Mismagius 87 @Focus Sash, Scizor 88 @Occa Berry, Hydreigon 88 @Choice Specs, Starter 89 @Charti Berry, Aegislash 90 @Weakness Policy
- **Casual:** Mismagius 82 @Sitrus Berry, Scizor 83 @Metal Coat, Hydreigon 83 @Sitrus Berry, Starter 84 @Sitrus Berry, Aegislash 84 @Leftovers

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* Morwen's **Mismagius** has joined his squad; Fairy/Ice/Fighting cover Hydreigon & Staraptor while Fire/Ground check Scizor & Aegislash.

**Optional Cameo — Shiv (Desolation)** (`FESTIVAL_SHIV` v1, Gloaming dusk-chapels 440, `AN_SHIV`, `S187`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Sableye | 80 | Leftovers | Prankster | Will-O-Wisp, Foul Play, Recover, Taunt |
| Liepard | 81 | Focus Sash | Prankster | Fake Out, Foul Play, Encore, Thunder Wave |
| Hypno | 82 | Leftovers | Insomnia | Psychic, Focus Blast, Trick Room, Nasty Plot |
| Malamar | 82 | Sitrus Berry | Contrary | Superpower, Knock Off, Psycho Cut, Topsy-Turvy |
| Cinccino | 83 | King's Rock | Skill Link | Tail Slap, Rock Blast, Bullet Seed, U-turn |
| Ambipom "Aipom" | 84 | Silk Scarf | Technician | Fake Out, Double Hit, Knock Off, U-turn |

*Bag: Full Restore, Full Restore; IV 31.*

- **Hard:** Sableye 81 @Leftovers, Liepard 82 @Focus Sash, Hypno 83 @Leftovers, Malamar 83 @Sitrus Berry, Cinccino 84 @King's Rock, Ambipom 84 @Life Orb
- **Casual:** Sableye 76 @Leftovers, Liepard 77 @Focus Sash, Hypno 78 @Leftovers, Malamar 78 @Sitrus Berry, Cinccino 79 @King's Rock, Ambipom 80 @Silk Scarf

*Tip:* Watch **Ambipom**'s custom high-HP pool and trickster `Fake Out / Taunt / Trick` disruption — Fighting STAB and Rocky Helmet punish it hard!

### Side quests

- **Encore** (`EL_ENCORE`, The Quiet Way · Rec. Lv 80). Dorian Pell, the Grand Stage, Pell Playhouse, Saltmere (154). Unlock: Badges ≥ 16. A gilt-edged lantern: 'ONE NIGHT ONLY. THE PLAYHOUSE REQUIRES A STAR. - D.P.'. Reward: Lopunnite, Normalium Z; +2 pts.
- **The Causeway Matriarch** (`IS_CAUSEWAY_MATRIARCH`, The Tally · Rec. Lv 78). the Matriarch, the Frostflat Causeway at low tide (560). Unlock: Badges ≥ 16. A Kangaskhan the size of a hut has taken the Frostflat Causeway. Reward: Kangaskhanite; +3 pts.
- **The Twilight Cloister** (`EL_TWILIGHT_CLOISTER`, The Quiet Way · Rec. Lv 78). the Abbess, the Twilight Cloister, Gloaming (440). Unlock: Badges ≥ 16. The last trial of the Quiet Way: walk the dusk-chapels from end to end without saying anything at all. Reward: Magical Seed ×3; +5 pts.
- **Sweetrot** (`NA_SWEETROT`, The Gutter Book · Rec. Lv 76). a Sweetrot vendor, the Moon Market, Underveil (423). Unlock: S150 CH18_PECHARUNT_DONE. The Sweetrot vendors woke from Pecharunt's spell craving tea. Terrible tea. One cup in particular. Reward: Poltchageist Lv 72 (Hospitality); +4 pts.
- **Dreamwalker** (`AN_SHIV`, The Rite of Reflection · Rec. Lv 82). Lector Saffi Ivarne, the dusk-chapels of Gloaming (440). Unlock: Badges ≥ 17. A stranger has been walking through other people's dreams in Gloaming and leaving them better rested. The Lectors want a word. Reward: Magical Seed; +3 pts.

**Event Pokémon this chapter:**

- **Poltchageist** Lv 72 (Hospitality): gift, the Moon Market, Underveil.
- **Kangaskhan "The Matriarch"** Lv 78 (Scrappy): boss, the Frostflat Causeway, the old cairn (low tide).

**Mega Stones and Z-Crystals:**

- **Galladite** (Mega Stone, from Badge 16): The Gloamwood Verge, the knight's barrow (map 841). item.
- **Medichamite** (Mega Stone, from Badge 16): The Iron Pit, the meditation shelf above the top tier (Rock Climb) (map 263). hidden item.
- **Heracronite** (Mega Stone, from Badge 16): Gossamer Wood, the old sap tree (map 524). hidden item.
- **Lopunnite** (Mega Stone, from Badge 16): Pell Playhouse, the Grand Stage: Dorian's encore (map 154). quest EL_ENCORE.
- **Kangaskhanite** (Mega Stone, from Badge 16): Frostflat Causeway: the Causeway Matriarch (map 560). **boss** IS_CAUSEWAY_MATRIARCH.
- **Normalium Z** (Z-crystal, from Badge 16): Pell Playhouse: Dorian's encore, the Pageant's "prop jewel" (map 154). quest EL_ENCORE (with the Lopunnite).
- **Snorlium Z** (Z-crystal, from Badge 16): Mothwell, the hay barn with a Snorlax-sized dent (map 850). item.

### Gym 17 — Storybook Gym (Celestine Aubade)

- **Puzzle (10/10, "she cannot lie, but she can phrase"):** Every speaker tells the literal truth.
  - *450 Prologue Page:* **take the right door**.
  - *451 The Red Path:* **right, right, then the stone that isn't painted**.
  - *452 Midnight Ballroom:* reach the **silver (west) stair** within 40 steps (60 on Casual) avoiding looping dancers (touch = −3 steps).
  - *453 The Eight Princesses:* defeat all eight Eeveelution princesses; their clues locate the Sylveon key in the **Glaceon alcove** (cold, lit, east).
  - *Mastery — The Ninth Door (455):* ask the Courtier *"Which door would the Knight tell me is the right one?"* for **Magical Seed ×2**, **Fairy Feather**, and Celestine's page of the Hymn.

- **Gym Trainers:**
- **Lady Rosamund**: Ribombee 54, Galarian Ponyta 54, Klefki 55, Whimsicott 56, Tinkaton 57 *(map 451)*
- **Twins Hans & Gretl** (double): Whimsicott 55, Comfey 56, Grimmsnarl 57 *(map 451)*
- **Lady Arabella**: Larvesta 66, Carbink 67, Sylveon 68, Togekiss 69 *(map 452)*
- **Beauty Celandine**: Clefairy 54, Spritzee 55, Slurpuff 56, Alcremie 57 *(map 452)*
- **Chorister Lyra**: Leafeon 92 *(map 453)*
- **Chorister Aria**: Vaporeon 92 *(map 453)*
- **Chorister Cadence**: Jolteon 92 *(map 453)*
- **Chorister Sona**: Espeon 92 *(map 453)*
- **Chorister Forte**: Flareon 92 *(map 453)*
- **Chorister Noct**: Umbreon 92 *(map 453)*
- **Chorister Lento**: Glaceon 92 *(map 453)*
- **Chorister Carol**: Sylveon 92 *(map 453)*
- **Badge / Seal:** **Oath Seal (Badge 17)**. **TM21 Dazzling Gleam.**
- **Level cap after:** **90**.

---

## Chapter 19 — "The Last Gate"

*Maps: The Truce Road — Gloamwood (860), Thornwar Marches (861), Thornwatch (870), Wyrmspine (872), Wyrmrest (460–469), Wyrmscar Rift & Depths (864/865), Weighing Hall Gym (470–475); The War Theatre — Rimed Sands (920), Ashkaar Siege Camp (924) & Command Pavilion (928), Steamline (925), Glass Dunes (926), Observers' Mesa (929), Bone-Carters' Camp (930), Caravan Well (931); The Pilgrim Road — Rainbow Scar (868), Dominar's Toll (892), Pilgrim Pass (880), Pilgrim's Rest (890), Coronation Road (893), Sovereign's Ascent (884–886), Glassfall Scar (888). Script: `story/38_SCRIPT_CH19.md`. **Gym 18 (Cap 90 → 95!).***

### Key events

- **Sigrun's Draco Oath (`:ch19_oath`, `GO_LIARS_PYRE`).** Warden **Sigrun Ashfall** keeps Wyrmrest open against her father Dominar Hrothgar and walks you into the Wyrmscar Rift to swear aloud what you intend to do at Crownhaven's Festival before earning the final Seal.
- **The Battle of the Glass Dunes (`WAR-1`, `:war_climax`).** Kyogre drags an ocean surge across Ossaria's dunes (`:DESERT → :WATER_SURFACE`) as Reshiram wakes in the Dominar's hand, fusing the flooded sand into **`:GLASS_DUNES`**! Your cumulative `WAR_TRUST` tally (`≥ 4/6`) decides whether both armies hold fire (`WAR_STOPPED`) or shatter on the glass.

### Order of events

1. **Gloamwood (860) → Thornwar Marches (861) → Thornwatch (870, hidden Blazikenite!) → Wyrmspine (872) → Wyrmrest (460):** Sigrun holds the gate open with her Salamence (*"I do the weighing, Father. Not you."*). Comedy scene **"Weighed"** the night before the oath.
2. **Wyrmscar Rift (864/865, hidden Steelixite!) & ⚑ `:ch19_oath` (`S153`, MAJOR):** Speak your oath at the Draco brazier: *Return* (`SIGRUN+3 RES+2`) / *Keep* (`SIGRUN-1 VALEN+3 ACCORD+1`, **costs Sigrun's Act V Consent!**) / *Open* (`SIGRUN+2 RES+1`) / *Ruin* (Resonance ≤ −2 only: `SIGRUN-3 RES-3`, **costs Sigrun's Consent!**). ☠ **`GO_LIARS_PYRE` "Liar's Pyre"**: pick *"Whatever you want to hear"* and refuse to take it back!
3. **Gym 18 — Weighing Hall (`470–475`):** Solve the hoard-scale, chained-statue and magma-tide puzzles and defeat **Warden Sigrun Ashfall** (`:DRAGONS_DEN`, Singles, **Cap 90**, **Mega Salamence**!). Win the **Drake Seal (Badge 18)**, **TM59 Dragon Pulse**, and unlock **Festival Level Cap 95**! All eighteen tones chime together in your Badge Case.
4. **Overnight Flight to the Dry Tide (`930` → `926`):** Cross the trenches (`920` Rimed Sands / `924` Siege Camp / `925` Steamline) to **The Glass Dunes (`926`)**.
5. ⚑ **`:war_climax` (MAJOR):** *stand between* (`WAR_STOPPED` if `WAR_TRUST >= 4`, else `WAR_BOTH_BROKEN`!) / *back Ashkaar* (`WAR_ASHKAAR_WON`) / *back Isenmar* (`WAR_ISENMAR_WON`). Fight the **Partner Double Battle** alongside Sigrun or Marisol, then confront **Boss Reshiram (`:RESHIRAM_GLASS_DUNES`)** (or **Boss Kyogre (`:KYOGRE_GLASS_DUNES`)** if backing Ashkaar; or **`:RESHIRAM_WYRMREST`** back at Wyrmrest if `:war_legend == :neither`!). `WAR-1` cutscene fires (`S154`).
6. ⚑ **`:war_terms`** (if one side won): argue *mercy* (`RES+2`, prevents kingdom embitterment & protects Good Ending!) / *reparations* / *occupation* (`WAR_OCCUPATION` — **poisons Homecoming unless undone by `:ch21_boon == :end_reparations`!**).
7. *Optional:* Petition the Dominar in Command Pavilion (`928`, ⚑ **`:ch19_dominar`**): wins `DOMINAR_SWAYED` if you sent the Light Stone to Wyrmrest + show proof, or Sigrun Bond ≥ 4 (unless Isenmar won without mercy).
8. **The Rainbow Scar (`868`) & Pilgrim Road (`892` → `890` → `884–886` / `888`):** Ascend to Crownhaven's Eighteen Gates (`V102 = 20`).

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Gloamwood (860) | Fairy Tale (`:FAIRY_TALE`) | Grass: Florges 85–87, Whimsicott 85–87, Gardevoir 85–87, Hatterene 85–87, Grimmsnarl 85–87, Alcremie 85–87, Shiinotic 85–87, Amoonguss 85–87, Breloom 85–87, Trevenant 85–87, Leavanny 85–87, Ribombee 85–87, Klefki 85–87, Comfey 85–87, Togekiss 85–87, Gallade 85–87, Vespiquen 85–87, Mimikyu 85–87 |
| The Thornwar Marches (861) | Mountain (`:MOUNTAIN`) | Grass: Flygon 85–87, Fraxure 85–87, Talonflame 85–87, Dragonair 85–87, Shelgon 85–87, Gabite 85–87, Hakamo-o 85–87, Scovillain 85–87, Leavanny 85–87, Centiskorch 85–87, Noivern 85–87, Drampa 85–87, Druddigon 85–87, Cyclizar 85–87, Volcarona 85–87, Flapple 85–87, Appletun 85–87 |
| Thornwatch (870) | Mountain (`:MOUNTAIN`) | _no wild encounters_ |
| The Wyrmspine (872) | Dragon's Den (`:DRAGONS_DEN`) | _no wild encounters_ |
| Wyrmrest (460) | Cinderglass (`:ASHEN_WASTE`) | _no wild encounters_ |
| Wyrmscar Rift (864) | Deep Earth (`:DEEP_EARTH`) | Cave: Fraxure 85–88, Gabite 85–88, Druddigon 85–88, Shelgon 85–88, Zweilous 85–88, Hakamo-o 85–88, Dragonair 85–88, Sliggoo 85–88, Drakloak 85–88, Turtonator 85–88, Duraludon 85–88, Noivern 85–88, Camerupt 85–88, Dracozolt 85–88, Dracovish 85–88, Garchomp 85–88, Dragonite 85–88, Flygon 85–88 |
| Wyrmscar Depths (865) | Dragon's Den (`:DRAGONS_DEN`) | Cave: Fraxure 84–88, Gabite 84–88, Shelgon 84–88, Dragonair 84–88, Haxorus 84–88, Zweilous 84–88, Hakamo-o 84–88, Sliggoo 84–88, Drakloak 84–88, Duraludon 84–88, Garchomp 84–88, Salamence 84–88, Dragonite 84–88, Hydreigon 84–88, Kommo-o 84–88, Goodra 84–88, Dragapult 84–88, Flygon 84–88 |
| The Bone-Carters' Camp (930) | Desert (`:DESERT`) | _no wild encounters_ |
| The Rimed Sands (920) | Desert (`:DESERT`) | _no wild encounters_ |
| Ashkaar Siege Camp (924) | Cinderglass (`:ASHEN_WASTE`) | _no wild encounters_ |
| The Steamline (925) | The Bleed (`:BLEED`) | _no wild encounters_ |
| The Glass Dunes (926) | Desert (`:DESERT`) | _no wild encounters_ |
| Ashkaar Siege Camp - Command Pavilion (928) | none | _no wild encounters_ |
| The Observers' Mesa (929) | Desert (`:DESERT`) | _no wild encounters_ |
| The Rainbow Scar (868) | Rainbow (`:RAINBOW`) | Grass: Sylveon 84–88, Clefable 84–88, Florges 84–88, Togekiss 84–88, Aromatisse 84–88, Slurpuff 84–88, Alcremie 84–88, Gardevoir 84–88, Azumarill 84–88, Wigglytuff 84–88, Granbull 84–88, Mr. Mime 84–88, Ribombee 84–88, Comfey 84–88, Mimikyu 84–88, Hatterene 84–88, Dedenne 84–88 |
| Dominar's Toll (892) | Mountain (`:MOUNTAIN`) | _no wild encounters_ |
| The Pilgrim Pass (880) | Mountain (`:MOUNTAIN`) | Grass: Ursaring 85–90, Braviary 85–90, Mandibuzz 85–90, Staraptor 85–90, Honchkrow 85–90, Rhydon 85–90, Aggron 85–90, Zoroark 85–90, Donphan 85–90, Hippowdon 85–90, Gogoat 85–90, Steelix 85–90, Piloswine 85–90, Lucario 85–90, Gliscor 85–90, Tyranitar 85–90, Garchomp 85–90, Metagross 85–90, Dragonite 85–90 |
| Pilgrim's Rest (890) | Mountain (`:MOUNTAIN`) | _no wild encounters_ |
| The Coronation Road (893) | Grand Stage (`:GRAND_STAGE`) | _no wild encounters_ |
| Sovereign's Ascent 1F (884) | Cave (`:CAVE`) | Cave: Excadrill 86–91, Steelix 86–91, Gigalith 86–91, Hariyama 86–91, Lucario 86–91, Aggron 86–91, Noivern 86–91, Duraludon 86–91, Claydol 86–91, Bronzong 86–91, Lycanroc 86–91, Crobat 86–91, Rhydon 86–91, Conkeldurr 86–91, Machamp 86–91, Tyranitar 86–91, Metagross 86–91, Garchomp 86–91 |
| Sovereign's Ascent 2F (885) | Cave (`:CAVE`) | Cave: Rhyperior 87–92, Mamoswine 87–92, Golem 87–92, Machamp 87–92, Conkeldurr 87–92, Gigalith 87–92, Tyranitar 87–92, Metagross 87–92, Garchomp 87–92, Steelix 87–92, Excadrill 87–92, Crobat 87–92, Aggron 87–92, Lucario 87–92, Salamence 87–92, Dragonite 87–92, Hydreigon 87–92, Kommo-o 87–92 |
| Sovereign's Ascent Summit (886) | Mountain (`:MOUNTAIN`) | Grass: Braviary 89–93, Staraptor 89–93, Corviknight 89–93, Talonflame 89–93, Skarmory 89–93, Altaria 89–93, Dragonite 89–93, Salamence 89–93, Noivern 89–93, Aerodactyl 89–93, Honchkrow 89–93, Mandibuzz 89–93, Pidgeot 89–93, Togekiss 89–93, Xatu 89–93, Archeops 89–93 |
| The Glassfall Scar (888) | The Bleed (`:BLEED`) | Grass: Kingdra 89–93, Slaking 89–93, Milotic 89–93, Magnezone 89–93, Electivire 89–93, Magmortar 89–93, Rhyperior 89–93, Tangrowth 89–93, Togekiss 89–93, Yanmega 89–93, Gliscor 89–93, Mamoswine 89–93, Porygon-Z 89–93, Rotom 89–93, Gallade 89–93, Froslass 89–93, Probopass 89–93, Dusknoir 89–93 |

**Compiled map pickups & route/war-theatre trainers:**

**The Gloamwood (860):**

- **Items:** Pixie Plate (15,19) · Fairy Feather (85,32) · Glowcap (16,48)
- **Hidden items:** Shiny Stone (Hidden Shiny Stone, 24,33) · Magical Seed (Hidden Magical Seed, 97,18)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Thornguard Captain Rowe**: Tsareena 86, Trevenant 86, Rillaboom 87
    - **Cool Trainer Isolde**: Kingambit 88, Volcarona 88, Hydreigon 88
    - **Isenmar Soldier**: Pelipper 88, Ludicolo 88

**The Thornwar Marches (861):**

- **Items:** Charcoal (60,84) · Dragon Fang (10,52) · Full Restore (60,32)
- **Hidden items:** Heat Rock (Hidden Heat Rock, 14,15) · PP Up (Hidden PP Up, 60,15)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ashkaar Soldier**: Camerupt 88, Tyrantrum 88
    - **Isenmar Soldier**: Walrein 88, Gastrodon 88
    - **Ashkaar Soldier**: Talonflame 88, Turtonator 88
    - **Ashkaar Soldier Garrok**: Darmanitan 89, Gigalith 89, Salazzle 89

**Thornwatch (870):**

- **Items:** Dragon Fang (11,10)
- **Hidden items:** Big Nugget (Hidden Big Nugget, 36,10)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Watch-Captain Brome**: Bronzong 88, Brambleghast 88, Ferrothorn 88, Hydrapple 89
    - **Ashkaar Soldier**: Magcargo 88, Druddigon 88

**The Wyrmspine (872):**

- **Items:** Clear Amulet (94,46) · Dragon Fang (16,15) · Max Revive (95,29)
- **Hidden items:** Elemental Seed (Hidden Elemental Seed, 34,46) · Star Piece (Hidden Star Piece, 88,15)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ember-Rider Vharn**: Cyclizar 89, Centiskorch 89, Tyranitar 90
    - **Ember-Rider Ashild**: Dracozolt 89, Ceruledge 89, Hisuian Arcanine 90
    - **Ember-Rider Kessa**: Rapidash 89, Altaria 89, Goodra 90
    - **Ashkaar Officer Captain**: Torkoal 89, Coalossal 89, Arcanine 89, Garchomp 90

**Wyrmrest (460):**

- **Items:** Dragon Fang (9,63) · Dragon Scale (73,62)
- **Hidden items:** Elemental Seed (54,63)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ashkaar Officer Captain**: Torkoal 89, Coalossal 89, Arcanine 89, Garchomp 90

**Wyrmscar Rift (864):**

- **Items:** Dragon Fang (31,10) · Full Restore (37,29)
- **Hidden items:** Steelixite (Hidden Steelixite (Shed Iron-Snake Skin, 13,10) · Max Revive (Hidden Max Revive, 27,22)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Cool Couple Hjal & Ama** (double): Altaria 89, Baxcalibur 89, Dragapult 89, Salamence 89
    - **Ashkaar Soldier**: Charizard 88, Haxorus 89

**Wyrmscar Depths (865):**

- **Items:** Choice Specs (5,25) · Max Revive (33,25)
- **Hidden items:** Ability Capsule (Hidden Ability Capsule, 19,25)

**The Bone-Carters' Camp (930):**

- **Items:** Full Restore (40,28)
- **Hidden items:** Stardust (dune, 6,5)

**The Rimed Sands (920):**

- **Items:** Never-Melt Ice (51,9) · Full Restore (5,28)
- **Hidden items:** Stardust (rimed dune, 26,30)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Isenmar Trencher Ulfa**: Alolan Sandslash 89, Crabominable 89, Cetitan 89
    - **Isenmar Trencher Bersi**: Barbaracle 89, Beartic 89, Abomasnow 89
    - **Thane's Hirdman Hjalmar** + **Thane's Hirdman Torunn** (double): Vanilluxe 89, Frosmoth 89, Baxcalibur 90 / Milotic 89, Weavile 90

**Ashkaar Siege Camp (924):**

- **Items:** Charcoal (52,36) · Hyper Potion (3,36)
- **Hidden items:** Stardust (dune, 30,5)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ashkaar Soldier Garrok**: Darmanitan 89, Gigalith 89, Salazzle 89
    - **Ashkaar Soldier Senna**: Houndoom 89, Lycanroc 89, Armarouge 89
    - **Ember-Rider Vharn** + **Ember-Rider Ashild** (double): Cyclizar 89, Centiskorch 89, Tyranitar 90 / Dracozolt 89, Ceruledge 89, Hisuian Arcanine 90

**The Steamline (925):**

- **Items:** Ice Stone (2,24) · Fire Stone (60,28)
- **Hidden items:** Stardust (the glass, 33,3)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Isenmar Trencher Ulfa**: Alolan Sandslash 89, Crabominable 89, Cetitan 89
    - **Ashkaar Soldier Garrok**: Darmanitan 89, Gigalith 89, Salazzle 89
    - **Thane's Hirdman Styr** + **Ember-Rider Kessa** (double): Starmie 89, Froslass 89, Basculegion 90 / Rapidash 89, Altaria 89, Goodra 90

**The Glass Dunes (926):**

- **Items:** Full Restore (22,35) · Hyper Potion (55,18) · Max Revive (58,46)
- **Hidden items:** Stardust (dunes, 2,43) · Big Nugget (the crest, 38,4) · Never-Melt Ice (behind the wave, 7,14)

**The Observers' Mesa (929):**

- **Items:** Rare Candy (30,20)
- **Hidden items:** Stardust (mesa, 5,20)

**The Rainbow Scar (868):**

- **Items:** Rare Candy (10,8) · Expert Belt (36,18)
- **Hidden items:** Shiny Stone (Hidden Shiny Stone, 35,8) · Magical Seed (Hidden Magical Seed, 10,23)

**Dominar's Toll (892):**

- **Items:** Expert Belt (13,50) · Dragon Fang (75,16) · Max Revive (82,36)
- **Hidden items:** Elemental Seed (Hidden Elemental Seed, 15,29) · Star Piece (Hidden Star Piece, 60,55)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ashkaar Officer Orrin**: Pyroar 89, Tyrantrum 89, Archaludon 89, Charizard 90
    - **Ashkaar Soldier Garrok**: Darmanitan 89, Gigalith 89, Salazzle 89
    - **Ashkaar Soldier Senna**: Houndoom 89, Lycanroc 89, Armarouge 89
    - **Ember-Rider Vharn**: Cyclizar 89, Centiskorch 89, Tyranitar 90
    - **Ember-Rider Ashild**: Dracozolt 89, Ceruledge 89, Hisuian Arcanine 90

**The Pilgrim Pass (880):**

- **Items:** Magical Seed (27,4) · Choice Scarf (72,24) · Full Restore (22,58) · Max Elixir (92,59)
- **Hidden items:** Ability Patch (Hidden Ability Patch, 18,3) · Comet Shard (Hidden Comet Shard, 63,59)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Ashkaar Soldier**: Camerupt 88, Tyrantrum 88
    - **Ashkaar Soldier**: Talonflame 88, Turtonator 88
    - **Lantern Acolyte Osric**: Drifblim 93, Houndstone 94
    - **Ember-Rider Kessa**: Rapidash 89, Altaria 89, Goodra 90
    - **Well-Keeper Nasim**: Clodsire 93, Palossand 94

**Pilgrim's Rest (890):**

- **Items:** Rare Candy (10,9)
- **Hidden items:** PP Max (Hidden PP Max, 37,9)

**The Coronation Road (893):**

- **Items:** Rare Candy (13,32) · Magical Seed (92,26)
- **Hidden items:** Comet Shard (Hidden Comet Shard, 30,48) · Big Nugget (Hidden Big Nugget, 74,48)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Streamer Kiri**: Bellibolt 92, Pawmot 93

**Sovereign's Ascent 1F (884):**

- **Items:** Choice Band (5,8) · Max Revive (39,12) · Full Restore (7,30)
- **Hidden items:** Big Nugget (Hidden Big Nugget, 38,30) · PP Up (Hidden PP Up, 12,9)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Cool Trainer Isolde**: Kingambit 88, Volcarona 88, Hydreigon 88
    - **Wyrm Rider Tova**: Flygon 93, Garchomp 94
    - **Foreman Dunmore**: Revavroom 92, Copperajah 93
    - **Wardguard Aldous**: Falinks 94, Gallade 95

**Sovereign's Ascent 2F (885):**

- **Items:** Choice Specs (38,28) · Assault Vest (14,10) · Max Elixir (30,10)
- **Hidden items:** Rare Candy (Hidden Rare Candy, 6,28) · Star Piece (Hidden Star Piece, 38,14)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Cantor Anselm**: Wigglytuff 94, Noivern 95
    - **Moon Broker Silas**: Alolan Persian 93, Gholdengo 94
    - **Embalmer Thessaly**: Aromatisse 93, Runerigus 94

**Sovereign's Ascent Summit (886):**

- **Items:** Leftovers (9,10) · Focus Sash (28,29)
- **Hidden items:** Sacred Ash (Hidden Sacred Ash, 29,10)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Lamp-Runner Tansy**: Ampharos 93, Glimmora 94
    - **Cool Couple Hjal & Ama** (double): Altaria 89, Baxcalibur 89, Dragapult 89, Salamence 89

**The Glassfall Scar (888):**

- **Items:** Sacred Ash (7,14) · Expert Belt (5,11) · Dusk Stone (32,26)
- **Hidden items:** Ability Patch (Hidden Ability Patch, 19,32) · Comet Shard (Hidden Comet Shard, 10,14)

### Key battles

**Gym 18 — Warden Sigrun Ashfall** (Dragon, `:DRAGONS_DEN`, Singles, **Cap 90**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Flygon | 90 | Choice Scarf | Levitate | Earthquake, Dragon Claw, U-turn, Stone Edge |
| Kommo-o | 91 | Throat Spray | Bulletproof | Clangorous Soul, Clanging Scales, Aura Sphere, Flash Cannon |
| Dragonite | 91 | Lum Berry | Multiscale | Dragon Dance, Dragon Claw, Extreme Speed, Fire Punch |
| Haxorus | 92 | Elemental Seed | Mold Breaker | Dragon Dance, Dragon Claw, Poison Jab, Earthquake |
| Dragapult | 92 | Life Orb | Clear Body | Dragon Darts, Draco Meteor, Flamethrower, U-turn |
| Salamence "Dreamwing" | 94 | Salamencite | Intimidate | Dragon Dance, Double-Edge, Earthquake, Roost |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Garchomp 92 @Focus Sash, Kommo-o 92 @Throat Spray, Dragonite 93 @Lum Berry, Haxorus 93 @Elemental Seed, Dragapult 94 @Choice Specs, Salamence 95 @Salamencite
- **Casual:** Flygon 85 @Soft Sand, Kommo-o 85 @Sitrus Berry, Haxorus 86 @Sitrus Berry, Dragapult 86 @Sitrus Berry, Salamence 87 @Salamencite

*Field note:* `:DRAGONS_DEN` boosts Dragon ×1.5 and Fire ×1.3, cuts Water/Ice to ×0.7, gives Dragons ×0.83 lair armour, and prevents Freeze. Four Dragon hits ignite **Wyrmfire** (Dragon ×2!). **Three Fairy attacks tame it into `:FAIRY_TALE`** (3 Water/Ice cool it to `:CAVE`).
*Tip:* **Fairy is the master key twice over** — it ignores Dragon STAB, crushes Kommo-o/Flygon/Dragonite/Haxorus/Dragapult/**Ace Mega Salamence "Dreamwing" (Lv 90)**, and flips the field into `:FAIRY_TALE` after three hits! Watch out for Haxorus's `Poison Jab` and Kommo-o's `Flash Cannon`.

**Glass Dunes Partner Battle (`926`, Double) & War Legends**

- **Partners:** Sigrun (`Flygon 83, Dragonite 84, Salamence 85`) or Marisol (`Pelipper 83, Lanturn 84, Gyarados 85`).
- **Boss Reshiram (`RESHIRAM_GLASS_DUNES`, Lv 92, 2/3/3 bars, `:DESERT → :WATER_SURFACE → :GLASS_DUNES`):** Break 1 floods the dunes into **`:WATER_SURFACE`** (Rain) and teaches `Blue Flare` — which fuses the sea into **`:GLASS_DUNES`**! Break 2 adds `Fusion Flare` (+1 Sp. Def); turns back on final bar. *(If `:war_legend == :neither`, fight `RESHIRAM_WYRMREST`, Lv 92, 2/3/3 bars on `:DRAGONS_DEN`.)*
- **Boss Kyogre (`KYOGRE_GLASS_DUNES`, Lv 92, 2/3/3 bars, if backing Ashkaar):** Drizzle → Break 1 floods to **`:WATER_SURFACE`** (rain clears so water/rain don't stack) and adds `Origin Pulse` + `Calm Mind` → turns back on final bar. Electric & Grass shine!

### Side quests

- **The Memory Kata** (`NA_MEMORY_KATA`, The Gutter Book · Rec. Lv 82). Six-Fingers Ottoline, the Last Rung, Ironreach (260). Unlock: Badges ≥ 17. CHALK: PAWN SHELF, TOP ROW. A WARDGUARD STONE. THE OWNER WANTS IT GONE TO SOMEONE WHO'LL USE IT. Reward: Lucarionite, Fightinium Z; +4 pts.
- **Dragonsworn** (`AS_DRAGONSWORN`, The Trial by Flames · Rec. Lv 83). Legate Varra Kosk, the Wyrmrest proving ground (460). Unlock: Badges ≥ 17. The highest brand in Ashkaar. Stand in the Dragon's Den and fight the Legate's own dragon while the legions watch. Reward: Muscle Band; +5 pts.

**Event Pokémon this chapter:**

- **Haxorus** Lv 83 (Mold Breaker): boss, Wyrmrest Proving Ground.

**Mega Stones and Z-Crystals:**

- **Steelixite** (Mega Stone, from Badge 17): Wyrmscar Rift, an iron-snake's shed skin in the rift wall (map 864). hidden item.
- **Blazikenite** (Mega Stone, from Badge 17): Thornwatch, the war-brazier on the gate tower (map 870). hidden item.
- **Lucarionite** (Mega Stone, from Badge 17): The Last Rung, Ironreach: the Memory Kata (Gutter Book rank 2) (map 260). quest NA_MEMORY_KATA.
- **Fightinium Z** (Z-crystal, from Badge 17): The Last Rung, Ironreach: in Kaito's unit's armband (map 260). quest NA_MEMORY_KATA (with the Lucarionite).

### Gym 18 — Weighing Hall (Sigrun Ashfall)

- **Puzzle (10/10, "nothing passes unweighed"):** Balance hoard scales, rotate chained statues (each chain drags its two neighbours), and cross magma-tide crusts (rises/falls every 10 steps; brazier flares at steps 7–9).
  - *470 Gate:* push 2-pile and 3-pile onto the 5-pan.
  - *471 Wyrm's Spine:* Rock Smash, Strength, Rock Climb & Waterfall timed with low tide.
  - *472 Statue Court (9 turns):* **S1 ×2, S3 ×2, S4 ×2, S5 ×3** (leave S2 untouched).
  - *473 Hoard Scales (A needs 9, B needs 10; piles 1, 2, 3, 5, 8):* **B = 2 + 8** (ferry over two low tides), **A = 1 + 3 + 5**.
  - *Mastery — Weighing of the Heir (475):* push 3-pile onto the great pan and stand on it yourself (reads 5) with all three chained statues facing the pan in one low tide (**Elemental Seed ×2**, **Dragon Fang**).

- **Gym Trainers:**
- **Cool Trainer Isolde**: Kingambit 88, Volcarona 88, Hydreigon 88 *(map 471)*
- **Ember-Rider Vharn**: Cyclizar 89, Centiskorch 89, Tyranitar 90 *(map 471)*
- **Ember-Rider Ashild**: Dracozolt 89, Ceruledge 89, Hisuian Arcanine 90 *(map 472)*
- **Ember-Rider Kessa**: Rapidash 89, Altaria 89, Goodra 90 *(map 472)*
- **Ashkaar Soldier**: Charizard 88, Haxorus 89 *(map 473)*
- **Cool Couple Hjal & Ama** (double): Altaria 89, Baxcalibur 89, Dragapult 89, Salamence 89 *(map 473)*
- **Badge / Seal:** **Drake Seal (Badge 18)**. **TM59 Dragon Pulse.**
- **Level cap after:** **95** (Festival of Champions cap!).

---
## Chapter 20 — "The Festival of Champions"

*Maps: Lower Crownhaven (480), Market Ring (496), Pilgrims' Quarter (497), The Eighteen Gates (482), Upper Crownhaven — Basilica Close (483), Basilica of First Light (484), Basilica Crypts (485), Accord Palace — Court of Wardens (486), Sovereign's Throne Room (487), Gallery of Plates (488), Glassfall Memorial Garden (489), Festival Grounds — Court of Eight Pavilions (499), Concordance Spire Lobby (493), Spire Arena (494), Spire Exterior (498), Processional Plaza (495), Temple-Arena — Hall of Eighteen Doors (490), Altar Stage (491). Script: `story/39_SCRIPT_CH20.md`. **No Gym. Festival Level Cap: 95 across the entire bracket!***

### Key events

- **Sixteen Seats, Seven Kingdoms (`008_Festival_Data.rb`).** The Festival chooses who receives Arceus's Blessing — 16 seats filled purely by **you + 15 Velmora delegates** (two per kingdom plus Sovereign Valen; zero outside cameos). Who represents each kingdom and who you face in R16, Quarterfinals, Semifinals and Exhibitions all bend dynamically around your Act I–V choices!
- **All Bracket Rounds Lock at Cap 95 (`noBagItems`).** Losing a Festival bout never blacks you out — you heal automatically and can adjust your team before retrying.
- **Night of Masques (`:ch20_calla`, `GO_EARLY_CROWN`) & Valen's Confession (`:ch20_audience`).** Calla Wren defects with Meridian's Engine schematics, Larch unveils her **11-Lamp Engine Board**, and Sovereign Valen asks you privately what should become of the Plates.
- **Ilsa's Reconciliation (`sq_little_owl`, `ILSA_RECONCILED`).** Complete Ilsa's culmination scene in the Basilica Close (`483`) before Day 7 — reconciling Ilsa with her dying father Valen is one of the two hidden keys for **`END_GOLDEN_DAWN` ("Golden Dawn — True Homecoming")**!
- **The Eevee Octave Finale (`489`).** Complete the eighth singer's quest (`CR_OCTAVE_NINTH_VERSE`) and clear Vesper Lindqvist's 9-trainer Octave Gauntlet to earn **Eevium Z** (`Extreme Evoboost`)!

### Order of events (Days 0–6)

1. **Day 0 — Arrival at The Eighteen Gates (`482`, `S155`):** Register your delegation colors (⚑ **`:ch20_colors`**: *Elowen* `ACCORD-1` / *Zenith* `MERIDIAN+1` / *Nadir* `HOLLOW+1` / *Unsworn* `RES+1`). Visit the **Court of Eight Pavilions (`499`)** and **Hall of Petitions (`496`)** to pick up Crownhaven's Festival sidequests.
2. **Day 1 — Opening Ceremony (`483`, `S156`) & Envoy Okoro (⚑ `:ch20_envoy`):** Present *proof* (`ENVOY_PERSUADED`) or a *plea* before the foreign envoy.
3. **Day 2 — Round of 16 (`490/491`, Cap 95):** Fight your drawn R16 opponent (default **Juno Hale J4**, or alternate Grievance/Mercy draws **Marisol**, **Anja**, or **Rowan**).
4. **Day 3 — Quarterfinals (`490/491`, Cap 95) & Exhibitions Open:** Fight your drawn QF opponent (default **Warden Celestine**, or alternate draws **Sigrun**, **Kaito**, **Ysolde**, **Odessa**, or **Archseer Dask**). Between rounds from Day 3 onward, enter optional **Exhibitions** (`PAGEANT_BOUT` Dorian & Rook Double; Garden Match vs Juno if she wasn't your R16 draw; Marisol exhibition if `TEO_SAVED` and `MARISOL >= 5`; and from Day 5 **Morwen's Echo** if `KESTREL_YSOLDE_RECONCILED` and `:ch15_kestrel == :resolve`!).
5. **Day 4 — Night of Masques (`486`, `S157`):**
   - ⚑ **`:ch20_calla` (MAJOR):** Meridian analyst **Calla Wren** slips you the Engine schematics. *Shelter* (`RES+1`, `CALLA_ALIVE`, lights **1 lamp** on Larch's board and unlocks Calla's help in post-game `PG_TYPENULL`!) / *Send back* (`RES-2`, she retrieves the full set and dies, lighting **2 lamps**) / *Turn away* (`MERIDIAN+1`).
   - ☠ **`GO_EARLY_CROWN` "Early Crown":** Accept Voss's private toast and let him hand you the Sovereign's circlet tonight before the Final.

6. **Day 5 — Semifinals (`490/491`, Cap 95) & Private Audience (`487`, `S158`):**
   - Defeat **Kestrel Vane** (**K8 Redeemed** — wielding Mega Scizor if you gave Morwen's Ring in Ch18 — or **K9 Fallen** leading Genesect!).
   - **Valen's Private Audience (`487`, ⚑ `:ch20_audience`, MAJOR):** Valen reveals his crystallizing arm and asks what you will do with the eighteen Plates: *Return* (`VALEN+2 RES+1`) / *Keep* (`VALEN+3`) / *Refuse* (`VALEN+1` — note that refusing without `ILSA_RECONCILED`, with `VALEN <= -2` and `:ch14_telemetry == :leave`, causes `VALEN_COLLAPSED`, forcing Brann to stand in for Valen in the Final!).

7. **Day 6 — Eve of the Final:**
   - Complete **`sq_little_owl`** (⚑ **`:sq_little_owl` = `:reconciled`** → `ILSA+3 VALEN+3`, **`ILSA_RECONCILED`** — essential for `END_GOLDEN_DAWN` and `ZYGARDE_CHOOSES`!).
   - Inspect **Professor Larch's 11-Lamp Board** to see how many `ENGINE_BREAKS` you have armed (`<= 3` with untouched telemetry + Magnus unswayed risks Bad Ending `END_GILDED_CHAIN`!).
   - Finish **The Ninth Verse (`CR_OCTAVE_NINTH_VERSE`)** and clear the **Eevee Octave Final Gauntlet** in the Glassfall Memorial Garden (`489`) for **Eevium Z** (`V102 = 21`).

### Festival delegations & choice-driven draw (`008_Festival_Data.rb`, `015_Festival_Draw.rb`)

| Round | Default Opponent | Choice-Driven Alternate Draws (First Match Wins) |
|---|---|---|
| **Round of 16** | **Juno** (`J4`, v40–42) | **Marisol** (`v90`: `!TEO_SAVED && MARISOL <= 2`) → **Anja** (`v90`: `ANJA_EXPOSED`) → **Rowan** (`v90`: `ROWAN_ALIVE && :ch13_rowan_testimony == :mercy && HOLLOW >= 4`) |
| **Quarterfinal** | **Celestine** (`v92`) | **Dask** (`v92`: Ruin Route) → **Sigrun** (`v92`: `Resonance <= -3 || WAR_ISENMAR_WON`) → **Kaito** (`v92`: `:ch19_oath == :keep`) → **Ysolde** (`v92`: `KESTREL_FALLEN`) → **Odessa** (`v92`: seated + `WARM_BONDS >= 5 && Resonance >= 2`) |
| **Semifinal** | **Kestrel** (`K8`, v80–82) | **Kestrel (Fallen)** (`K9`, v90–92: `KESTREL_FALLEN`) |
| **Grand Final** | **Sovereign Valen** (`v0`) | **Valen (Ruin)** (`v1`: Ruin Route) → **Brann** (`v96`: `VALEN_COLLAPSED`) |
| **The Hijack** | **Aurelian Voss** (`v0`) | **Gilded King Aurelius** (`v0`: Ruin Route) → **Dr. Percival Quent** (`v99`: `VOSS_DISCREDITED`) |

*(Delegation swaps: `KESTREL_FOR_ANTUMBRA` seats Kestrel for Antumbra instead of Meridian/Zenith; fired Rook yields Zenith's seat to Odessa; war losses cut Isenmar or Ashkaar down to one seat filled from the Accord Forfeit Pool.)*

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| Lower Crownhaven (480) | City (`:CITY`) | _no wild encounters_ |
| Lower Crownhaven - Market Ring (496) | City (`:CITY`) | _no wild encounters_ |
| Lower Crownhaven - Pilgrims' Quarter (497) | City (`:CITY`) | _no wild encounters_ |
| Crownhaven - The Eighteen Gates (482) | Grand Stage (`:GRAND_STAGE`) | _no wild encounters_ |
| Upper Crownhaven - Basilica Close (483) | Grand Stage (`:GRAND_STAGE`) | _no wild encounters_ |
| Basilica of First Light (484) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | _no wild encounters_ |
| Basilica Crypts (485) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | _no wild encounters_ |
| Accord Palace - Court of Wardens (486) | Chess Board (`:CHESS_BOARD`) | _no wild encounters_ |
| Accord Palace - Sovereign's Throne Room (487) | Chess Board (`:CHESS_BOARD`) | _no wild encounters_ |
| Accord Palace - Gallery of Plates (488) | Grand Stage (`:GRAND_STAGE`) | _no wild encounters_ |
| Glassfall Memorial Garden (489) | Flower Garden (`:FLOWER_GARDEN`) | _no wild encounters_ |
| Festival Grounds - Court of Eight Pavilions (499) | Grand Stage (`:GRAND_STAGE`) | _no wild encounters_ |
| Concordance Spire - Lobby (Battle Tower) (493) | none | _no wild encounters_ |
| Concordance Spire - Arena (494) | Grand Stage (`:GRAND_STAGE`) | _no wild encounters_ |
| Concordance Spire - Exterior (498) | Grand Stage (`:GRAND_STAGE`) | _no wild encounters_ |
| Temple-Arena of the Blessing - Processional Plaza (495) | Grand Stage (`:GRAND_STAGE`) | _no wild encounters_ |
| Temple-Arena of the Blessing - Hall of Eighteen Doors (490) | Grand Stage (`:GRAND_STAGE`) | _no wild encounters_ |
| Temple-Arena of the Blessing - Altar Stage (491) | Prism Arena (`:PRISM_ARENA`) | _no wild encounters_ |

**Compiled map pickups & route trainers:**

**Lower Crownhaven (480):**

- **Items:** Max Revive (14,17) · PP Max (78,17) · Rare Candy (78,60)
- **Hidden items:** Star Piece (Hidden StarPiece, 19,44) · Nugget (Hidden Nugget, 66,44)

**Lower Crownhaven - Market Ring (496):**

- **Items:** Leftovers (9,12)
- **Hidden items:** Big Nugget (Hidden BigNugget, 24,28)

**Lower Crownhaven - Pilgrims' Quarter (497):**

- **Items:** Soothe Bell (13,28) · Max Revive (37,26)
- **Hidden items:** Star Piece (Hidden StarPiece, 18,21)

**Crownhaven - The Eighteen Gates (482):**

- **Items:** Max Elixir (12,20)
- **Hidden items:** Pearl String (Hidden PearlString, 50,12)

**Upper Crownhaven - Basilica Close (483):**

- **Items:** Sacred Ash (17,15) · Max Potion (54,17)
- **Hidden items:** Light Clay (Hidden LightClay, 14,43)

**Basilica of First Light (484):**

- **Items:** Light Clay (5,23)
- **Hidden items:** Sacred Ash (Hidden SacredAsh, 24,32)

**Basilica Crypts (485):**

- **Items:** Spell Tag (7,17) · Dawn Stone (30,21) · Dusk Stone (15,29)
- **Hidden items:** Max Revive (Hidden MaxRevive, 21,19)

**Accord Palace - Court of Wardens (486):**

- **Items:** Max Revive (47,18)
- **Hidden items:** Rare Candy (Hidden RareCandy, 12,37)

**Accord Palace - Sovereign's Throne Room (487):**

- **Items:** Nugget (10,27)

**Accord Palace - Gallery of Plates (488):**

- **Items:** Prism Scale (43,12)
- **Hidden items:** Star Piece (Hidden StarPiece, 8,12)

**Glassfall Memorial Garden (489):**

- **Items:** Shiny Stone (42,12)
- **Hidden items:** Big Root (Hidden BigRoot, 35,36)

**Festival Grounds - Court of Eight Pavilions (499):**

- **Items:** Rare Candy (53,10) · Choice Band (8,10)
- **Hidden items:** PP Max (Hidden PPMax, 30,28)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Pit Champion Kaito**: Tyrogue 17, Mankey 17, Riolu 18, Pawmo 18, Combusken 19, Sawk 20

**Concordance Spire - Arena (494):**

- **Items:** PP Max (3,15)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Pageant Master Dorian**: Smeargle 97, Chatot 98, Hisuian Zoroark 98, Lopunny 99, Exploud 99, Meloetta 100
    - **Valkyrie Sigrun**: Flygon 97, Kommo-o 98, Dragonite 98, Haxorus 99, Dragapult 99, Salamence 100

**Concordance Spire - Exterior (498):**

- **Items:** Upgrade (10,32)
- **Hidden items:** Comet Shard (Hidden CometShard, 26,30)

**Temple-Arena of the Blessing - Processional Plaza (495):**

- **Items:** Max Elixir (43,14)
- **Hidden items:** Sacred Ash (Hidden SacredAsh, 13,33)

### Key battles

*(All Festival bracket rounds enforce **Level Cap 95** and `noBagItems`.)*

**Round of 16 (Default) — Juno Hale (`J4`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Whimsicott | 93 | Focus Sash | Prankster | Encore, Leech Seed, Tailwind, Moonblast |
| Florges (White Flower) "Everbloom" | 94 | Magical Seed | Flower Veil | Moonblast, Energy Ball, Calm Mind, Synthesis |
| Lilligant | 94 | Occa Berry | Own Tempo | Petal Dance, Pollen Puff, Sleep Powder, Quiver Dance |
| Gardevoir "Veil" | 95 | Gardevoirite | Trace | Hyper Voice, Psychic, Mystical Fire, Calm Mind |
| Roserade | 95 | Life Orb | Technician | Leaf Storm, Sludge Bomb, Shadow Ball, Weather Ball |
| Tsareena "Sweetpea" | 96 | Choice Band | Queenly Majesty | Power Whip, High Jump Kick, Triple Axel, U-turn |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Whimsicott 94 @Focus Sash, Florges (White Flower) 95 @Magical Seed, Lilligant 95 @Occa Berry, Gardevoir 96 @Gardevoirite, Roserade 96 @Life Orb, Tsareena 96 @Choice Band
- **Casual:** Florges (White Flower) 85 @Leftovers, Whimsicott 86 @Leftovers, Lilligant 86 @Miracle Seed, Gardevoir 87 @Gardevoirite, Roserade 88 @Black Sludge, Tsareena 89 @Sitrus Berry

- **`OGERPON_TRUSTED` Swap (`034_JunoOgerpon.rb`):** If you stood with the Gossamer Ogre in Ch10 (`:ch10_ogre == :ogre`), **Teal Mask Ogerpon** (`Jolly`, `Defiant`, `Ivy Cudgel / Play Rough / Knock Off / Spiky Shield` on Standard; `Swords Dance` on Hard; +1 level over Lilligant's slot on Standard/Hard) replaces Lilligant on Juno's team!
- **Alternate R16 Draws:**
  - **Marisol (`v90`):** Pelipper 92 @Damp Rock, Floatzel 92 @Life Orb, Lanturn 93 @Leftovers, Araquanid 93 @Sitrus Berry, Barraskewda 94 @Choice Band, Gyarados 95 @Gyaradosite
  - **Anja (`v90`):** Alolan Ninetales 91 @Light Clay, Cloyster 92 @White Herb, Glalie 93 @Glalitite, Walrein 93 @Leftovers, Avalugg 94 @Rocky Helmet, Mamoswine 95 @Life Orb
  - **The Gardener / Rowan (`v90`):** Sunflora 91 @Heat Rock, Leavanny 92 @Life Orb, Roserade 93 @Focus Sash, Breloom 93 @Life Orb, Shiftry 94 @Life Orb, Trevenant 95 @Sitrus Berry

**Quarterfinal (Default) — Warden Celestine Aubade (`v92`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Tinkaton | 93 | Sitrus Berry | Mold Breaker | Fake Out, Gigaton Hammer, Play Rough, Knock Off |
| Alcremie | 94 | Magical Seed | Aroma Veil | Calm Mind, Draining Kiss, Mystical Fire, Recover |
| Mimikyu | 95 | Mimikium Z | Disguise | Play Rough, Shadow Claw, Shadow Sneak, Swords Dance |
| Azumarill | 95 | Sitrus Berry | Huge Power | Aqua Jet, Play Rough, Superpower, Belly Drum |
| Togekiss "Vigilant" | 96 | Leftovers | Serene Grace | Follow Me, Air Slash, Dazzling Gleam, Aura Sphere |
| Sylveon "Vow" | 97 | Leftovers | Pixilate | Hyper Voice, Draining Kiss, Psyshock, Calm Mind |

*Bag: Full Restore, Full Restore; IV 31.*

- **Hard:** Tinkaton 94 @Sitrus Berry, Alcremie 95 @Magical Seed, Mimikyu 96 @Mimikium Z, Azumarill 96 @Sitrus Berry, Togekiss 97 @Leftovers, Sylveon 97 @Leftovers
- **Casual:** Tinkaton 86 @Sitrus Berry, Alcremie 87 @Leftovers, Mimikyu 88 @Mimikium Z, Azumarill 88 @Sitrus Berry, Togekiss 89 @Leftovers, Sylveon 90 @Leftovers

- **Alternate QF Draws:**
  - **Sigrun (`v92`):** Flygon 93 @Choice Scarf, Kommo-o 94 @Throat Spray, Dragonite 95 @Lum Berry, Haxorus 95 @Lum Berry, Dragapult 96 @Life Orb, Salamence 97 @Salamencite
  - **Kaito (`v92`):** Hawlucha 93 @Synthetic Seed, Machamp 94 @Sitrus Berry, Hitmontop 95 @Assault Vest, Conkeldurr 95 @Flame Orb, Medicham 96 @Choice Band, Lucario 97 @Lucarionite
  - **Ysolde (`v92`):** Sableye 93 @Sablenite, Spiritomb 94 @Sitrus Berry, Dusknoir 95 @Leftovers, Cofagrigus 95 @Magical Seed, Gengar 96 @Life Orb, Chandelure 97 @Choice Specs
  - **Odessa (`v92`):** Pelipper 93 @Sitrus Berry, Noivern 94 @Life Orb, Pidgeot 95 @Pidgeotite, Oricorio (Pom-Pom Style) 95 @Elemental Seed, Kilowattrel 96 @Magnet, Corviknight 97 @Leftovers
  - **Archseer Dask (`v92`):** Bronzong 93 @Mental Herb, Sableye 94 @Eject Button, Porygon2 94 @Eviolite, Ursaluna 95 @Flame Orb, Gothitelle 95 @Magical Seed, Malamar 96 @Leftovers

**Semifinal (Default) — K8: Kestrel Vane (`v80`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 94 | Choice Scarf | Reckless | Brave Bird, Close Combat, Double-Edge, U-turn |
| Mismagius | 95 | Focus Sash | Levitate | Shadow Ball, Mystical Fire, Thunderbolt, Destiny Bond |
| Scizor | 96 | Occa Berry | Technician | Bullet Punch, U-turn, Knock Off, Swords Dance |
| Hydreigon | 96 | Choice Specs | Levitate | Draco Meteor, Dark Pulse, Flash Cannon, Earth Power |
| **Starter**† | 97 | Charti Berry | Blaze | (regenerated for the swapped species) |
| Aegislash "Morwen" | 98 | Weakness Policy | Stance Change | King's Shield, Shadow Ball, Close Combat, Shadow Sneak |

*Bag: Full Restore, Full Restore; IV 31/31,31,31,0,31,31.*

- **Hard:** Staraptor 95 @Choice Scarf, Mismagius 96 @Focus Sash, Scizor 97 @Occa Berry, Hydreigon 97 @Choice Specs, Starter 98 @Charti Berry, Aegislash 98 @Weakness Policy
- **Casual:** Mismagius 88 @Sitrus Berry, Scizor 89 @Metal Coat, Hydreigon 89 @Sitrus Berry, Starter 90 @Sitrus Berry, Aegislash 91 @Magical Seed

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Morwen's Ring note:* If you gave Kestrel Morwen's Ring in Ch18, **Scizor** equips **Scizorite** and Mega Evolves here!

- **Alternate SF — K9: Fallen Kestrel (`v90`, if `KESTREL_FALLEN`):**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Genesect "Gauntlet" | 96 | Burn Drive | Download | Techno Blast, U-turn, Ice Beam, Iron Head |
| Mismagius | 96 | Focus Sash | Levitate | Shadow Ball, Mystical Fire, Thunderbolt, Destiny Bond |
| Scizor | 97 | Occa Berry | Technician | Bullet Punch, U-turn, Knock Off, Swords Dance |
| Hydreigon | 97 | Choice Specs | Levitate | Draco Meteor, Dark Pulse, Flash Cannon, Earth Power |
| **Starter**† | 98 | Charti Berry | Blaze | (regenerated for the swapped species) |
| Aegislash "Morwen" | 98 | Weakness Policy | Stance Change | King's Shield, Shadow Ball, Close Combat, Shadow Sneak |

*Bag: Full Restore, Full Restore; IV 31/31,31,31,0,31,31.*

- **Hard:** Genesect 97 @Burn Drive, Mismagius 97 @Focus Sash, Scizor 98 @Occa Berry, Hydreigon 98 @Choice Specs, Starter 98 @Charti Berry, Aegislash 98 @Weakness Policy
- **Casual:** Genesect 88 @Sitrus Berry, Mismagius 88 @Sitrus Berry, Scizor 89 @Metal Coat, Hydreigon 89 @Sitrus Berry, Starter 90 @Sitrus Berry, Aegislash 91 @Weakness Policy

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

---

#### ★ ACT V HIDDEN PRE-FESTIVAL SUPERBOSS — Kestrel Dual-Timeline Gauntlet ("The Blades That Remember") ★
*(Source: `plugins/Prismfall Bosses/117_Boss_KestrelK5Memory.rb` — **HIDDEN** in the **Basilica Crypts (`Map 485`, `[18, 32]`)** on the secluded southern stone catwalk behind Princess Maren's Tomb, reached via `Map 483` → Basilica of First Light (`Map 484`) → Crypt stairs `[6, 15]`! Having read the unredacted **AF 290 Morwen Vane inquest ledger** in the Crypts (`[31, 18]`), Kestrel refuses to stand on Voss's opening-day Festival dais in Meridian's colors and slips away from the Close the moment the opening bells ring (**vanishes permanently once Festival Day 1 starts, `S156` / `V141 >= 2`**). Discovering and defeating him in the Crypts beforehand awards Morwen's **Life Orb** for the Festival and arms `END_GOLDEN_DAWN`! On the **Ruin Route** where the Festival is cancelled, it triggers during **Gauntlet 6 Bout 4/4 "Kestrel Vane — Hero's Last Stand"** on `Map 482` before the Final Crown!)*

**Exact Unlock Prerequisites:**

1. **Won K1 in Chapter 1 as a full 6v6 battle** (`SW_K1_WON_6V6 = 970`, saving both exact 6-Pokémon K1 teams to `$PokemonGlobal.pf_kestrel_k1_snapshot`).
2. **Unbeaten against Kestrel across K1–K7** (`$PokemonGlobal.pf_kestrel_lost_bout == false`).
3. **Normal Route only:**
   - Maxed Kestrel Bond (`bond(:KESTREL) >= 6`).
   - **MUST be found in Basilica Crypts (`Map 485`, `[18, 32]`) BEFORE Festival Day 1 starts** (`!S156 && V141 < 2 && V103 < 1`). Once you trigger the Day 1 Opening Ceremony on Map 499, Kestrel is gone from the alcove (leaving only six scorch-rings and a torn strip of Meridian black cloth beside the water). *(On the **Ruin Route**, it triggers regardless of Act IV–V bond drops.)*

**Power Tuning & Rules:** **ALL of Kestrel's Present Pokémon are Level 100** against your **Act V Pre-Festival / Festival Level Cap of 90–95**, **FORCED SET MODE** across the entire gauntlet (your Switch/Set option is automatically restored afterward), fought on the bespoke **`Eclipse Finalis` (`:ECLIPSE_FINALIS`)** field: **a black sun**, a total eclipse that never ends. **Harsh sunlight is up for the whole fight** and no other weather can form (Fire ×1.5, Water ×0.5, Solar Beam needs no charge, Thunder and Hurricane 50% accurate), but its light never reaches the ground. **The eclipse's toll:** at the end of every turn, every Pokémon that is not a Mega loses one stage of its highest stat among Attack, Defense, Sp. Atk and Sp. Def, and again the next turn for as long as it stays out (like the Swamp's Speed drain; switching out resets it); Mega Evolving gives all of it back, and a sound move (Hyper Voice, Bug Buzz, Snarl...) wins one stage back, the way people banged pots and drums to scare off whatever was eating the sun. Clear Body, White Smoke, Full Metal Body, Hyper Cutter, Big Pecks and Mist stop it, Contrary turns it into a raise, Defiant and Competitive answer it every turn, and Dark and Ghost types, Pokémon with Illuminate and Pokémon holding Black Glasses are spared. A turn in which nobody uses a damaging move is a truce: the eclipse takes nothing and everyone heals 1/8. **Dark- and Ghost-type moves ×1.3**; Fire-type moves burn twice as often; biting moves (Crunch, the Fangs) ×1.2. **Light moves never miss and blind:** Dazzling Gleam, Flash Cannon, Power Gem, Signal Beam and the other light moves lower the target's accuracy by a stage when they land (Flash by two; Keen Eye and Black Glasses keep the eyes clear), and Tail Glow blinds both foes. Black Hole Eclipse, Moongeist Beam and Sunsteel Strike ×1.5; Phantom Force and Shadow Force strike in one turn; Will-O-Wisp never misses; Roost heals two thirds. Daylight moves find none: Solar Beam and Solar Blade are halved, Morning Sun, Synthesis and Moonlight heal only a quarter, Growth raises one stage. The air is cold and still: Pokémon can be frozen despite the sun, Tailwind lasts two turns, and Sticky Web fails (the spiders take their webs down). Flash Fire is lit on entry and Rattled raises Speed; Dark Aura is stronger and Fairy Aura weaker; Chlorophyll, Leaf Guard, Flower Gift, Cloud Nine and Air Lock do nothing. A **Heat Rock** adds ×1.2 to its holder's Fire moves, and a **Magical Seed** gives +1 Sp. Def and a corona: the toll given back, none taken while it stays in, and never blinded. Kestrel's Gauntlet wraps his own Pokémon in the same corona, and his Phase 2 Megas never pay the toll at all, so every turn you stay in costs you a stage he does not pay: hit fast, or switch to start clean.

**How the 3-Phase Act V Gauntlet Plays:**

- **Phase 1 — 5-Stage Seamless Present Doubles (ALL Lv 100) ↔ Past K1 3v3 Flashback (`:ECLIPSE_FINALIS` ↔ `:MEADOW`):**
  - **Stage 1A (Present Doubles, `:ECLIPSE_FINALIS`, 6-Poké Ball preview lineup, 1 Rift Shield each w/ prism-shatter VFX):** Opens with Kestrel's real Poké Ball throw and full 9-beat sequence (*"Kestrel wants to settle the score once and for all!"* → Kestrel throws Poké Balls for **Absol Lv 100** `@Scope Lens` + **Scizor Lv 100** `@Occa Berry` → player send-out → `:ECLIPSE_FINALIS` Field Effect → Entry Abilities → Kestrel opening line → **Resonance Guard** battle-start aura VFX raising his openers' **Defense & Sp. Def +1**). Zero post-KO chatter — snaps directly into Past 1B!
  - **Live Timeline Conversion #1 (`1A → 1B`, textless visual glass-shear — zero explanatory banner!) → Stage 1B (Past K1 Flashback — 3v3 Singles, `:MEADOW`, `canLose`):** **Pokémon 1, 3, and 5** from BOTH saved K1 parties face off against **Past Kestrel** (`0` post-stage chatter — snaps straight back to Present!).
  - **Live Timeline Conversion #2 (`1B → 1C`) → Stage 1C (Present Doubles, `:ECLIPSE_FINALIS`, 1 Rift Shield each; resumes Present HP/PP & active leads):** Kestrel **throws his Poké Balls** for **Salamence Lv 100** (`@Yache Berry`) + **Alakazam Lv 100** (`@Focus Sash`) — `0` post-stage chatter into Past 1D!
  - **Live Timeline Conversion #3 (`1C → 1D`) → Stage 1D (Past K1 Flashback — 3v3 Singles, `:MEADOW`, `canLose`):** **Pokémon 2, 4, and 6** from BOTH saved K1 parties against **Past Kestrel** (`0` post-stage chatter — snaps straight back to Present!).
  - **Live Timeline Conversion #4 (`1D → 1E`) → Stage 1E (Present Doubles, `:ECLIPSE_FINALIS`, 1 Rift Shield each):** Kestrel **throws his Poké Balls** for **Mawile Lv 100** (`@Fairium Z`) + **Ace Mega Gallade Lv 100** (`@Galladite`).

- **First-Fight End → Overworld Dialogue → 3-Act Damien/Nym-Style Intermission → Retriggered B2W2 Battle VS Cut-In (`0` narration):**
  1. **Clean Return to Overworld (`Map 485` Crypts / `Map 482` Gate) + Spoken Dialogue:** After Stage 1E falls, the `2-3-2-3-2` battle ends cleanly back to the map where Kestrel speaks face-to-face (Desolation portraits) as Voss's iron gauntlet burns red-hot around his wrist.
  2. **Advanced Animation #1 (`kestrel_overdrive_anim_1`):** Crossfades straight out of Map 485 into `:ECLIPSE_FINALIS` overload — floor lightning, crimson-gold fissures, and a 3D orbital vortex of all six prismatic Mega Orbs.
  3. **Pic Text Full-Screen Shatter CG (`kestrel_gauntlet_shatter`):** Dialogue plays directly over full-screen CG art (ZERO portrait, ZERO black cut) while the 6 Orbs ignite in beam formation and shatter Voss's iron gauntlet.
  4. **Advanced Animation #2 (`kestrel_overdrive_anim_2`):** Iron shards scatter across the arena as bare-wristed Kestrel awakens beneath a rotating **6-Point Mega-Resonance Hexagram** and colossal Eclipse Beam (**your party receives a FULL HEAL**).
  5. **REAL Retriggered B2W2 Battle VS Cut-In (`:RIVAL_KESTREL_OVERDRIVE`, `UNBOUND BLADE` / `Kestrel`):** Full twin-lightning crimson VS Cut-In with intense battle-damaged Overdrive artwork (`KESTREL_OVERDRIVE.png`), igniting Kestrel's GlitchxCity/CatchDalgo/Zumi-style custom battle theme **`Battle - Kestrel Unbound.ogg`** (v10: one theme for both fights)!

- **Phase 2 — Unbound Blade Overdrive 6v6 SINGLES (`:ECLIPSE_FINALIS`, ALL Lv 100, Set Mode, `Battle - Kestrel Unbound`):** Kestrel throws his real Poké Ball for each battler — every Pokémon emerges in base form and **immediately Mega Evolves LIVE + triggers a bespoke Stat Boost**, while holding its own **Z-Crystal**!

| Pokémon (Live Mega on Entry!) | Lv | Held Z-Crystal | Entry Overdrive Stat Boost | Rift Shield |
|---|---|---|---|---|
| **Mega Absol** | 100 | Darkinium Z | **Attack +1, Speed +1** | No |
| **Mega Scizor** | 100 | Steelium Z | **Attack +1, Defense +1** | No |
| **Mega Salamence** | 100 | Dragonium Z | **Attack +1, Speed +1** | No |
| **Mega Alakazam** | 100 | Psychium Z | **Sp. Atk +1, Speed +1** | No |
| **Mega Mawile** | 100 | Fairium Z | **Defense +1, Sp. Def +1** | No |
| **Mega Gallade (Ace)** | 100 | Fightinium Z | **Atk/Def/SpD/Spe +1** | **Yes (1 Shield + Break Surge)** |

- **Phase 3 — Seamless Battle Continuation (`"Morwen Returns"` — NO literal clockwork time rewind!) → 2-Shield-Pip Aegislash Live Mid-Battle Mega Evolution (`:ECLIPSE_FINALIS`, Lv 100, ZERO Heal!):**
  - The instant Phase 2 Mega Gallade falls, the full-color live arena **refuses to end** (`"Kestrel: ...No. Not like this."`) → **Standard Aegislash ("Morwen")** flies back to Kestrel's side on its own in a glowing golden trail (`kestrel_aegislash_return_anim`) and **immediately continues the battle** against your exact surviving Pokémon!
  - **Aegislash → Mega Eclipse Sovereign Aegislash "Morwen" (Lv 100, `@Spooky Plate`, `Stance Change`, `2 Shield Pips / bars: 2`):** `King's Shield`, `Shadow Claw`, `Sacred Sword`, `Shadow Sneak`. Starts Bar 1 as **Standard Aegislash** (zero entry stat-buff spam!) — the instant **Shield Bar #1 breaks**, Morwen **Mega Evolves LIVE (`:MEGAEVOLUTION2`)** into **Custom Eclipse Sovereign Aegislash** (`PF_AEGISLASH_ECLIPSE_SHIELD` / `PF_AEGISLASH_ECLIPSE_BLADE`) with one unified stat surge (`+1 Atk/Def/SpD/Spe`, ~2.5s total) for Final Bar 2! *(Tip: she is a Ghost, so the eclipse takes nothing from her. Fire is ×1.5 in the sun and hits her Steel half hard; Ground, Ghost and Dark also do. Her Shadow Claw and Shadow Sneak are ×1.3 here. A light move (Dazzling Gleam, Flash Cannon) blinds her, and King's Shield still stops everything that is not a Z-move. Her Mega surge cannot be taken back by the eclipse.)*

- **Rewards (Unique & Unmissable — Usable Throughout the Festival!):**
  - **LIFE ORB** — the **sole Life Orb obtainable in the entire game**, passed to you in the Crypts **before Festival Day 1** so you can wield it across R16, QF, SF, Grand Final Valen, and Ch21!
  - Sets **`SW_KESTREL_MEMORY_CLEAR` (`S971 = ON`)**, required alongside `ILSA_RECONCILED` and `:ch21_final == :return` to unlock the true best ending **`END_GOLDEN_DAWN` ("Golden Dawn — True Homecoming")**!

---

**Optional Exhibitions (Days 3–6):**

- **Pageant Bout (Double, Day 3+):** Dorian (Lopunny 93 @Lopunnite, Exploud 94 @Throat Spray, Meloetta 95 @Throat Spray) + Rook (Toxtricity 93 @Throat Spray, Electivire 94 @Life Orb, Rotom (Wash Rotom) 95 @Leftovers).
- **Morwen's Echo (Day 5+, if `KESTREL_YSOLDE_RECONCILED` & `:ch15_kestrel == :resolve`):** Spiritomb 92 @Roseli Berry, Dusknoir 92 @Mental Herb, Jellicent 93 @Colbur Berry, Houndstone 94 @Magical Seed, Gengar 94 @Focus Sash, Chandelure 95 @Choice Specs.

**Eevee Octave Final Gauntlet (`489`, after `CR_OCTAVE_NINTH_VERSE`):**

- Eight back-to-back Lv 92 Eeveelutions — **Lyra** (Leafeon 92 @Grassium Z), **Aria** (Vaporeon 92 @Waterium Z), **Cadence** (Jolteon 92 @Electrium Z), **Sona** (Espeon 92 @Psychium Z), **Noct** (Umbreon 92 @Darkinium Z), **Forte** (Flareon 92 @Firium Z), **Lento** (Glaceon 92 @Icium Z), **Carol** (Sylveon 92 @Fairium Z) — culminating in **Vesper Lindqvist** (Eevee 94 @Eevium Z, Eevee Lv 94) to win **Eevium Z**!

### Side quests

- **The Ninth Verse** (`CR_OCTAVE_NINTH_VERSE`, The Hall of Petitions · Rec. Lv 88). Carol of the Octave, the Glassfall Memorial Garden, Crownhaven (489). Unlock: S155 CH20_VEIL_GATE_OPEN and octave_helped >= 7. Petition, sealed in eight waxes: a singer is writing the Octave's Festival song and needs someone who has met them all. Reward: ₽6000, PP Up ×3; +4 pts.
- **Eighteen Shrines** (`CR_EIGHTEEN_SHRINES`, The Hall of Petitions · Rec. Lv 85). the Pilgrim's Rest keeper, Pilgrim's Rest (890). Unlock: Badges ≥ 18. Eighteen roadside shrines on the Pilgrim Pass, one per Plate. Ashkaar charges a toll at six of them. Reward: Fire Stone, Water Stone, Thunder Stone, Leaf Stone, Ice Stone; +4 pts.
- **Lost Property** (`CR_LOST_PROPERTY`, The Hall of Petitions · Rec. Lv 88). the lost-property clerk, the Court of Eight Pavilions (499). Unlock: S155 CH20_VEIL_GATE_OPEN. The Festival lost-property tent has one item. Every day. It's an eel receipt. Reward: Rare Candy ×2; +2 pts.
- **The Pavilion Line** (`CR_DELEGATION_DISPUTE`, The Hall of Petitions · Rec. Lv 88). Clerk-Superior Amadeus Fenwright, the Court of Eight Pavilions (499). Unlock: S155 CH20_VEIL_GATE_OPEN. Ashkaar's pavilion is four inches over the line into Isenmar's. Neither delegation will speak to the other. Both will speak to you. Reward: PP Max; +3 pts.
- **Invitations to the Masque** (`CR_MASQUE_INVITES`, The Hall of Petitions · Rec. Lv 88). the Basilica steward, the Basilica Close (483). Unlock: S156 CH20_CEREMONY_DONE. Deliver eight invitations to the Night of Masques. One recipient doesn't exist. One is dead. One is you. Reward: Rare Candy ×2; +3 pts.
- **The Chancellor's Other Ledger** (`CR_HOLLIS_LEDGER`, The Hall of Petitions · Rec. Lv 90). an anonymous petition, the Accord Palace (486). Unlock: S155 CH20_VEIL_GATE_OPEN. An unsigned petition, sealed with all eighteen kingdom seals: Chancellor Hollis keeps a second ledger. Reward: ₽12000; +4 pts.
- **An Old Man's Errand** (`CR_VALENS_ERRAND`, The Hall of Petitions · Rec. Lv 90). Valen Corrigan, the Memorial Garden (489). Unlock: S158 CH20_AUDIENCE_DONE. Valen asks you, not as Sovereign, to fetch something from the Memorial Garden that he can't bend down to pick up any more. Reward: PP Max, VALEN+2; +4 pts.

**Event Pokémon this chapter:**

- **Eevee** Lv 70 (Adaptability): gift, the Glassfall Memorial Garden, Crownhaven.

**Z-Crystals:**

- **Eevium Z:** Win the Eevee Octave Final Gauntlet in the Glassfall Memorial Garden (`489`) after helping all 8 regional singers (`CR_OCTAVE_NINTH_VERSE`).

---

## Chapter 21 — "Sovereign"

*Maps: Temple-Arena of the Blessing — Altar Stage (491, `:PRISM_ARENA`). Script: `story/40_SCRIPT_CH21.md`, `033_Finale.rb`, `103_Boss_Arceus.rb`. **Grand Final & True Finale (Player Cap 95 vs Lv 100 Bosses → Becoming Champion unlocks Post-Game Cap 100!).***

### Key events

- **The Grand Final (Cap 95 vs Lv 100 Sovereign Valen).** You face **Sovereign Valen** (and his Lv 100 **Zygarde**) — or **Brann Holloway (`v96`)** if `VALEN_COLLAPSED` — under Festival `noBagItems` rules, then step onto the Coronation Ring (⚑ **`:ch21_crown`**: *kneel* `VALEN+1` / *stand* / *step back* `RES+1`).
- **The Hijack & His Hand (`033_Finale.rb`).** As the eighteen Plates lift, the Meridian Arbiter Engine drops through the dome under **Aurelian Voss** (or **Dr. Percival Quent** if `VOSS_DISCREDITED`). When Voss offers his hand:
  - If `VOSS_ACCEPTED` (Ch17): *Take it* triggers **`END_CONCORD_DAWN`** immediately; *Refuse* (`VOSS-4`) continues into the finale!
  - If you did **NOT** accept Voss in Ch17: *Take it* triggers ☠ **`GO_HIS_HAND` "His Hand"**! Choose **"Don't."**

- **Larch's 11-Lamp Allies Montage & Tag Battle.** Every ally whose trust you earned across Velmora strikes simultaneously to shatter the Arbiter Engine's defenses (lighting up to **11 lamps** on Larch's board):
  - **Rook** cuts Lumen's power grid (`ROOK_CUTS_GRID`, Lamp 5); **Nyx** flips one surgical switch to silence Meridian's comms (`NYX_PRECISE`, Lamp 6 — otherwise Nyx storms in with her Underveil crew and takes heavy losses); **Magnus** pulls the Engine's governor (`MAGNUS_KEPT_FAITH`, Lamp 4); **Marchetti** orders all Directorate units to stand down (`MARCHETTI_TURNED`, Lamp 9); **Larch** triggers the sabotaged badge telemetry (`TELEMETRY_SABOTAGED`, Lamps 1–2); **Calla's schematics** light Lamp 7 (and Lamp 8 if sent back); **Zekrom** already flies free (Lamp 3); **the Lantern Hollow** guard the pylons under Rowan, Teo, or Thistle & Wick (`LANTERN_HOLDS`, Lamp 10); **Kestrel** stands beside you if not lost (Lamp 11); while **Sigrun** (with Reshiram & Ashkaar if swayed), **Marisol** (evacuating Lower Crownhaven with Edda), **Tamsin** (silk nets), and **Kaito** (holding the arena gate) defend the city!
  - If `KESTREL_FALLEN`, choose ⚑ **`:ch21_reach_kestrel`** before the Engine burns him out: *Reach* (requires `CAN_REACH_KESTREL`: kept/sent Morwen's letter or `KESTREL >= 0`; `KESTREL+3 YSOLDE+2 RES+1`, saves him!) / *Burn* (`KESTREL+1 RES-3`) / *Let go* (`YSOLDE-5`, sets **`KESTREL_LOST`**!).

- **The Eighteen Locks & True Finale: Arceus (`Lv 100`, 5–7 Bars, `:PRISM_ARENA`).** Fight the Hijacker, then endure Arceus's Plates as all eighteen Wardens kneel three at a time in **exact Reboot Gym 1–18 order** to release — or refuse — their Plates!
- **Judgment, The Spoken Decision & The Sovereign's Boon:**
  - ⚑ **`:ch21_spare_voss`:** When Arceus's Judgment falls on Voss, *Shield him* (`RES+2`, sets **`PC_SPARED_VOSS`** for `PG_VOSS_SUNRISE`!) or *Let Judgment fall* (`RES-1`).
  - ⚑ **`:ch21_final`:** Speak Velmora's fate aloud: **Return** (`:return`), **Keep** (`:keep`), **Borrowed Crown** (`:borrowed`, requires `KESTREL_BEARS` or `SIGRUN_BEARS`), **Unmake** (`:unmake`, requires `UNMAKE_OPEN`), or **Concord** (`:concord`, requires `CONCORD_OPEN`).
  - ⚑ **`:ch21_boon`** (asked after `:return`, `:keep`, or `:borrowed` before triggering the ending!): Your one binding decree as the Blessed — **End Reparations** (`BOON_LIFTS_OCCUPATION`, rescues Homecoming even if `WAR_OCCUPATION` was signed!) / **Seat Nadir** / **Dissolve the Seat**.

### Key battles

**Grand Final — Sovereign Valen (`CHAMPION_VALEN` v0, Cap 95 vs Lv 100, `noBagItems`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Bronzong | 96 | Red Card | Levitate | Stealth Rock, Gyro Ball, Earthquake, Explosion |
| Volcarona | 98 | Magical Seed | Flame Body | Quiver Dance, Fiery Dance, Bug Buzz, Giga Drain |
| Kingdra | 98 | Life Orb | Swift Swim | Draco Meteor, Hydro Pump, Ice Beam, Rain Dance |
| Gallade | 99 | Galladite | Justified | Close Combat, Psycho Cut, Leaf Blade, Shadow Sneak |
| Lapras "Ferry" | 99 | Assault Vest | Water Absorb | Freeze-Dry, Sparkling Aria, Thunderbolt, Ice Shard |
| Zygarde "Order" | 100 | Leftovers | Power Construct | Thousand Arrows, Outrage, Coil, Glare |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Bronzong 98 @Red Card, Volcarona 99 @Magical Seed, Kingdra 99 @Life Orb, Gallade 99 @Galladite, Lapras 99 @Assault Vest, Zygarde 100 @Leftovers
- **Casual:** Bronzong 85 @Leftovers, Volcarona 87 @Sitrus Berry, Kingdra 87 @Scope Lens, Gallade 87 @Galladite, Lapras 86 @Assault Vest, Zygarde 89 @Leftovers

- **Alternate Final — Brann Holloway (`v96`, if `VALEN_COLLAPSED`):** Torkoal 94 @Heat Rock, Camerupt 95 @Cameruptite, Magmortar 96 @Elemental Seed, Arcanine 96 @Sitrus Berry, Centiskorch 97 @Charcoal, Coalossal 98 @Weakness Policy.
*Tip:* You are capped at **Lv 95** against Valen's Lv 97–100 squad! Bring **Ice/Fairy** for **Zygarde (Lv 100)** & **Kingdra**, **Rock/Water** for **Volcarona**, and **Electric/Fighting** for **Lapras** (`Perish Song` / bulk). Watch **Gallade** (`Sharpness` Mega/crit threat) and **Bronzong** (`Trick Room` / screens).

**Arena Floor Tag Battle (`:PRISM_ARENA`, `033_Finale.rb`)**

- **Your Partner:** **Redeemed Kestrel** (Scizor 95 @Life Orb, Starter 96 @Sitrus Berry, Aegislash 97 @Leftovers) — or **Juno (`J7`)** (Whimsicott 95 @Leftovers, Roserade 96 @Black Sludge, Tsareena 97 @Life Orb) if Kestrel Fell.
- **Foes (up to two who haven't turned or hijacked):**
  - **Helene Marchetti (`v21`, if `!MARCHETTI_TURNED`):** Mabosstiff 95 @Chople Berry, Manectric 95 @Manectite, Corviknight 96 @Occa Berry
  - **Percival Quent (`v21`, if `!VOSS_DISCREDITED`):** Bronzong 95 @Mental Herb, Metagross 95 @Metagrossite, Porygon-Z 96 @Life Orb
  - **Sabine Kroll (`v21`):** Obstagoon 95 @Flame Orb, Sharpedo 95 @Sharpedonite, Kingambit 96 @Chople Berry

**The Hijack — Aurelian Voss (`MERIDIAN_VOSS` v0, `:PRISM_ARENA`, Cap 95 vs Lv 100)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Golurk "Gilder" | 96 | Focus Sash | No Guard | Stealth Rock, Dynamic Punch, Earthquake, Poltergeist |
| Ampharos "Lumen" | 97 | Ampharosite | Static | Thunderbolt, Dragon Pulse, Focus Blast, Volt Switch |
| Archaludon | 97 | Power Herb | Stamina | Electro Shot, Flash Cannon, Draco Meteor, Body Press |
| Magnezone | 98 | Magical Seed | Magnet Pull | Thunderbolt, Flash Cannon, Body Press, Volt Switch |
| Porygon-Z | 99 | Choice Scarf | Adaptability | Tri Attack, Dark Pulse, Ice Beam, Thunderbolt |
| Silvally (Type: Steel) "NULL" | 100 | Steel Memory | RKS System | Multi-Attack, Parting Shot, Flame Charge, Swords Dance |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Golurk 97 @Focus Sash, Ampharos 98 @Ampharosite, Archaludon 98 @Power Herb, Magnezone 98 @Choice Specs, Porygon-Z 99 @Choice Scarf, Silvally (Type: Steel) 100 @Steel Memory
- **Casual:** Ampharos 89 @Ampharosite, Archaludon 90 @Sitrus Berry, Magnezone 89 @Sitrus Berry, Golurk 90 @Sitrus Berry, Porygon-Z 92 @Sitrus Berry, Silvally (Type: Steel) 93 @Steel Memory

- **Alternate Hijacker — Dr. Percival Quent (`v99`, if `VOSS_DISCREDITED`):** Bronzong 97 @Mental Herb, Metagross 97 @Metagrossite, Archaludon 98 @Power Herb, Porygon-Z 98 @Choice Specs, Magnezone 98 @Magical Seed, Silvally (Type: Steel) 99 @Steel Memory *(and Voss descends from the gallery if `VOSS >= 0`, setting `VOSS_REDEEMED`!)*.
*Field note:* `:PRISM_ARENA` shifts automatically through Velmora's gym fields every few turns (telegraphed 1 round ahead on Standard/Hard, 2 rounds on Casual). Watch **Mega Ampharos**, **Archaludon**, **Porygon-Z** (`Lv 99`), and **Ace Silvally (Lv 100)**!

**True Finale — Arceus (`ARCEUS_FINALE`, Lv 100, `:PRISM_ARENA`, uncatchable)**

| Story Variant (`015_Festival_Draw.rb`) | Trigger Condition | Bars & Mechanics |
|---|---|---|
| **`ARCEUS_JUDGMENT`** | Full Act V Ruin Route (`S193`) | **7 bars** (2v1 with **Giratina-Origin** partner; all 18 locks forced; Bar 7 = `:INVERSE` Legend Plate) |
| **`ARCEUS_GILDED`** | `ENGINE_CALIBRATED` (telemetry untouched + Magnus unswayed + `ENGINE_BREAKS <= 3`) | **6 bars** — final bar refills 3× and locks into Bad Ending **`END_GILDED_CHAIN`**! |
| **`ARCEUS_WAR`** | `Resonance <= -6` (non-Ruin) | **7 bars** (all 18 locks forced; Bar 7 Legend Plate settles by Resonance) |
| **`ARCEUS_MISCALIBRATED`** | `TELEMETRY_SABOTAGED` (Ch14) | **5 bars** (Bar 5 merges Gyms 13–18; bar HP ×0.85 — easiest good-route clear!) |
| **`ARCEUS_BOUND`** *(default)* | None of the above | **6 bars** (standard three-Warden-per-bar sequence) |

- **Reboot Gym 1–18 Lock Order (`033_Finale.rb` & `103_Boss_Arceus.rb`):**
  - **Bar 1 (Gyms 1–3):** **Kaito** (`:COLOSSEUM`, Fighting) · **Dorian** (`:GRAND_STAGE`, Normal) · **Tamsin** (`:SILKWOOD`, Bug)
  - **Bar 2 (Gyms 4–6):** **Marisol** (`:WATER_SURFACE`, Water) · **Rook** (`:ELECTRIC_TERRAIN`, Electric) · **Sahar** (`:DESERT`, Ground)
  - **Bar 3 (Gyms 7–9):** **Corvin** (`:CORROSIVE_MIRE`, Poison) · **Brann** (`:VOLCANIC`, Fire) · **Juno** (`:FLOWER_GARDEN`, Grass — always kneels first!)
  - **Bar 4 (Gyms 10–12):** **Anja** (`:FROZEN_LAKE`, Ice) · **Odessa** (`:STORMFRONT`, Flying) · **Ilsa** (`:PSYCHIC_TERRAIN`, Psychic)
  - **Bar 5 (Gyms 13–15):** **Bastian** (`:CRYSTAL_CAVERN`, Rock) · **Ysolde** (`:HOLLOW_CATHEDRAL`, Ghost) · **Magnus** (`:FACTORY`, Steel) *(on `ARCEUS_MISCALIBRATED`, Bar 5 combines Gyms 13–18!)*
  - **Bar 6 (Gyms 16–18):** **Nyx** (`:NEW_MOON`, Dark) · **Celestine** (`:FAIRY_TALE`, Fairy — triggers the 40,000-voice Hymn choir!) · **Sigrun** (`:DRAGONS_DEN`, Dragon)

- **Mechanics & Tips:** Every Warden who **refuses** forces their lock (+1 to that Plate's linked stat on Standard/Hard; +Def/+SpD on Casual). If `HARMONY_BUFF` (`Resonance >= 6`), your active Pokémon heals **25% HP** and clears stat drops on every bar break! On Standard, Arceus can use `Recover` at most twice per bar; on Casual, slot 4 is `Safeguard` (no `Recover`/`Calm Mind`); on Hard, Mind Plate sets `Trick Room`. Bring a **Haze / Clear Smog / Unaware** answer for forced-lock boosts, a sturdy **Pivot/Wish** wall, and broad coverage across the telegraphed Plate swaps!

### Complete 18-Warden Consent Checklist (`WARDEN_CONSENT`, `012_Narrative_Data.rb`)

*(Need **`CONSENT >= 12`** for `END_HOMECOMING` and `END_GOLDEN_DAWN`!)*

| # | Warden | Exact Live Consent Condition |
|---|---|---|
| 1 | **Kaito** | `KAITO_TESTIFIED` (Ch13 `:ch13_kaito == :encourage`) |
| 2 | **Dorian** | `:ch5_lowlight_testimony != :mourner` (Ch5) |
| 3 | **Tamsin** | `:ch2_tamsin != :keep_secret` (Ch3) |
| 4 | **Marisol** | `(TEO_SAVED || MARISOL >= 3) && !ISENMAR_EMBITTERED` |
| 5 | **Rook** | `ROOK_CUTS_GRID` (Ch16 `:hold`) OR `MARCHETTI_TURNED` |
| 6 | **Sahar** | `:ch6_drillsite != :directorate` (Ch7) |
| 7 | **Corvin** | `CORVIN_FREED` (sidequest `sq_doctors_cell` Ch11–13) |
| 8 | **Brann** | `:ch8_lightstone != :dominar && !ASHKAAR_EMBITTERED` |
| 9 | **Juno** | `JUNO >= 0` |
| 10 | **Anja** | `:ch11_anja == :let_confess && !ISENMAR_EMBITTERED` |
| 11 | **Odessa** | `:ch12_letter != :burn` (Ch12) |
| 12 | **Ilsa** | `ILSA_RECONCILED` (`sq_little_owl`) OR `ILSA >= 5` |
| 13 | **Bastian** | `:ch14_telemetry != :leave` (Ch14) |
| 14 | **Ysolde** | `!KESTREL_FALLEN || :ch21_reach_kestrel == :reach` |
| 15 | **Magnus** | `MAGNUS_KEPT_FAITH` (Ch16 `:ch16_magnus == :conscience`) |
| 16 | **Nyx** | `NYX_BARGAIN_TAKEN` (Ch17 `:trade`) OR `NYX >= 4` |
| 17 | **Celestine** | `Resonance >= 2` |
| 18 | **Sigrun** | `:ch19_oath != :keep && :ch19_oath != :ruin && !ASHKAAR_EMBITTERED` |

### All 11 Endings (`012_Narrative_Data.rb` — Evaluated in Exact Priority Order!)

| Priority | Ending ID | Title & Tier | Exact Live Unlock Condition | Post-Game Scope (`S263–S269`) |
|---|---|---|---|---|
| 1 | **`END_REFLECTION`** | *The One Who Came Back* (Ruin) | `ruin_route && :ruin_walk == :reflection` | Ruin World (`S265`, Spire, Gauntlet, Distortion, Ruin Superboss; `PG_ARCEUS` sealed) |
| 2 | **`END_UNMAKING`** | *The Unmaking (Zero Light)* (Ruin) | `ruin_route` (default `:ruin_walk == :me`) | Ruin World (`S265`, Spire, Gauntlet, Distortion, Ruin Superboss; `PG_ARCEUS` sealed) |
| 3 | **`END_CONCORD_DAWN`** | *Concord Dawn* (Grey) | `:ch21_hand == :take \|\| :ch21_final == :concord` | Partial (`S266` Spire + `S269` Concord Zero) |
| 4 | **`END_GILDED_CHAIN`** | *The Gilded Chain* (Bad) | `ENGINE_CALIBRATED` (telemetry `:leave`, Magnus not `:conscience`, `ENGINE_BREAKS <= 3`) | **None** (credits → title) |
| 5 | **`END_HOLLOW_SPRING`** | *The Hollow Spring* (Grey) | `:ch21_final == :unmake` | Partial (`S266` Spire + `S267` Gauntlet) |
| 6 | **`END_BORROWED_CROWN`** | *The Borrowed Crown* (Grey) | `:ch21_final == :borrowed` (`KESTREL_BEARS` or `SIGRUN_BEARS`) | Full Vigil (`S264`, Spire, Gauntlet, Distortion) |
| 7 | **`END_LONG_VIGIL`** | *The Long Vigil* (Grey) | `:ch21_final == :keep` | Full Vigil (`S264`, Spire, Gauntlet, Distortion) |
| 8 | **`END_UNFINISHED`** | *Homecoming, Unfinished* (Grey) | `:ch21_final == :return` AND (`CONSENT < 12` OR `Resonance < 2` OR unlifted `WAR_OCCUPATION`) | Full Homecoming (`S263`, Spire, Gauntlet, Distortion, Concord Zero; empty pedestals for refusers) |
| 9 | **`END_EMPTY_LIGHTHOUSE`** | *The Empty Lighthouse* (Grey) | `:ch21_final == :return && KESTREL_LOST` | Full Homecoming (`S263`, Spire, Gauntlet, Distortion, Concord Zero) |
| **10** | **`END_GOLDEN_DAWN`** | **★ *Golden Dawn (True Homecoming)* (True Best)** | **`:ch21_final == :return` + passes #8–#9 (`CONSENT >= 12`, `Resonance >= 2`, no unlifted `WAR_OCCUPATION`, `!KESTREL_LOST`) + `S971` (`Act V Kestrel Secret Dual-Timeline Gauntlet` clear in Ch20!) + `ILSA_RECONCILED` (`sq_little_owl`)!** | **Full Homecoming (`S263`, all post-game content!)** |
| 11 | **`END_HOMECOMING`** | *Homecoming* (Good) | `:ch21_final == :return` (passes #8–#9, without both `S971` & `ILSA_RECONCILED`) | Full Homecoming (`S263`, all post-game content!) |

> **Becoming Champion unlocks `S160 POSTGAME = ON` and raises your Player Level Cap from 95 to 100!**

---

# Post-Game (Cap 100) — "Fallmorn: The Sovereign's Registry & Endgame Suite"

*Maps: Crownhaven Concordance Spire Lobby & Arena (493, 494), Basilica Garden (483), Ferrow's Landing Lighthouse (105, 106), Shardfall Isles (905, `:BEACH`), Antumbra Distortion Core (910, `:INVERSE`), plus all seven kingdoms reopened at **Cap 100**. Script: `story/41_SCRIPT_POSTGAME.md`, `115_Quests_Postgame.rb`, `design/CAMEOS.md`.*

### Unlock & capture rules

- Clearing Chapter 21 on any ending except **`END_GILDED_CHAIN`** sets **`S160 POSTGAME = ON`**, lifts the Level Cap to **100**, and sets world-state switches `S263–S269` according to your ending.
- **Legendary Capture Rule (`027_LegendaryGate.rb`):** Every post-game legendary boss uses `Prismfall::Bosses` multi-bar shields with **`:catch => :last_bar`** — shatter every bar until the final bar before throwing Poké Balls! Gift legendaries (**Type: Null**, **Kubfu**, **Zygarde Cube**) are awarded directly through their quests.

### 1. Professor Larch's Sovereign's Registry (`Map 493`, 19 Cards + 3 Post-Game Petitions)

Speak to **Professor Larch** in the finished Concordance Spire Lobby (`493`) to open **`S270 PG_LEGENDS_BOARD_OPEN`**.

**Tier 1 — Regional Encores, Companion Closures & Mythicals (`S271–S278`, available immediately on `S270`):**

- **Crownhaven Encore** (`PG_MELOETTA`, The Registry · Rec. Lv 85). Dorian Pell, the Pell Playhouse stage door (Saltmere) (154). Unlock: S160 POSTGAME and S270 PG_LEGENDS_BOARD_OPEN. A gold playbill, in Dorian's hand: "She held back in Act One so you could shine, darling. Opening Night is hers." Reward: Magical Seed ×3; +3 pts.
- **The Masks of Gloamwood** (`PG_OGERPON`, The Registry · Rec. Lv 88). Juno, the Bride Tree (the Bride Grove) (708). Unlock: S160 POSTGAME and S270 PG_LEGENDS_BOARD_OPEN. Juno, at the Bride Tree: three shapes at the border stones, and a small one that still watches the road. Reward: PP Max, JUNO+1; +3 pts.
- **The Bitter Mochi Seal** (`PG_PECHARUNT`, The Registry · Rec. Lv 86). Corvin (or Mother Gutter), the Moon Market (Underveil) (423). Unlock: S160 POSTGAME and S270 PG_LEGENDS_BOARD_OPEN. A Sweetrot echo under the Moon Market. Wenlow's notes are the lead: his handwriting, all the way down the margin. Reward: Black Sludge, Exp. Candy XL ×2; +3 pts.
- **The Stonesleep Braille** (`PG_REGIS`, The Registry · Rec. Lv 90). Sahar, the Stonesleep monolith (788). Unlock: S160 POSTGAME and S270 PG_LEGENDS_BOARD_OPEN. Sahar has read the whole monolith under Stonesleep. It isn't a warning. Reward: Ability Patch; +4 pts.
- **The Three Mirror Lakes** (`PG_LAKES`, The Registry · Rec. Lv 84). Archseer Dask and Ilsa, the Speculum (Lucent) (346). Unlock: S160 POSTGAME and S270 PG_LEGENDS_BOARD_OPEN. Three ripples on three lakes, with nothing under them. Dask and Ilsa heard them the same night. Reward: Elemental Seed ×3, ILSA+1; +3 pts.
- **Project NULL, Unmasked** (`PG_TYPENULL`, The Registry · Rec. Lv 88). Calla Wren (or the NULL CRADLE KEY), the Meridian Black Site (699). Unlock: S160 POSTGAME and S270 PG_LEGENDS_BOARD_OPEN and (S180 TYPE_NULL_GIFT || flag(:CALLA_ALIVE)). The Black Site's cradle is still sealed, and still powered. Something in it has been waiting since Chapter 10. Reward: Ability Capsule; +4 pts.
- **The Pit-Dojo Scrolls** (`PG_KUBFU`, The Registry · Rec. Lv 90). Kaito, the Iron Pit (Ironreach) (263). Unlock: S160 POSTGAME and S270 PG_LEGENDS_BOARD_OPEN. Kaito: "Five rounds. No items. You're the Champion; you can afford to lose." Reward: PP Max; +3 pts.
- **Roamers, Guardians and Encores** (`PG_ROAMERS`, The Registry · Rec. Lv 86). the Wardens' pinned rumours, the Registry board (493). Unlock: S160 POSTGAME and S270 PG_LEGENDS_BOARD_OPEN. Eighteen columns of rumours, one legend or mythical tied to each Warden's kingdom. Settle eight and Larch will call the column filled. Reward: Master Ball; +4 pts.

- *Encore battle note:* In **`PG_MELOETTA`**, Dorian opens the Crownhaven Opera Hall with `LEADER_DORIAN|Dorian|91` (Chatot 84 @Focus Sash, Sylveon 85 @Throat Spray, Primarina 85 @Leftovers, Exploud 86 @Choice Specs, Lopunny 88 @Lopunnite) on `:GRAND_STAGE` Stage 3 before **Meloetta** steps onto center stage!

**Tier 2 — Hairline Rifts & Shardfall Isles (`S279` unlocks after 4 Tier-1 clears + `S268`; `S280–S284`):**
*(Captain Edda's ferry now sails directly to the outer **Shardfall Isles (905)**!)*

- **The Eleven Bleed Rifts** (`PG_UBS`, The Registry · Rec. Lv 92). Ysolde, Gravenmoor (380). Unlock: S279 PG_TIER2_RIFTS_OPEN. Ysolde: "The Glass is mending. Slowly. Things are getting through while it does." Reward: Beast Ball ×5, Exp. Candy XL ×3; +4 pts.
- **Guardians of the Shardfall** (`PG_TAPUS`, The Registry · Rec. Lv 92). Edda, the Shardfall Isles ferry (905). Unlock: S279 PG_TIER2_RIFTS_OPEN. The quarantine's first islands. Edda's ferry runs there now. Reward: Terrain Extender, PP Max; +4 pts.
- **The Four Cursed Stakes of Aurelius** (`PG_RUIN_QUARTET`, The Registry · Rec. Lv 93). Sahar and Celestine, the Hall of Unearthing (Duneholt) (200). Unlock: S279 PG_TIER2_RIFTS_OPEN. The Gilded King's four curses, buried in four kingdoms' shrines under sixteen stakes. Reward: Ability Patch, Exp. Candy XL ×3; +4 pts.
- **Prism Echoes** (`PG_PARADOX`, The Registry · Rec. Lv 94). Larch, the Shardfall deep crater (905). Unlock: S279 PG_TIER2_RIFTS_OPEN. Where the Bleed made echoes of the past and the future. Reward: Booster Energy ×2, Exp. Candy XL ×3; +4 pts.
- **Crown of the Hoarwood** (`PG_CALYREX`, The Registry · Rec. Lv 93). Anja and Ysolde, the Great Tally (Rimeholt) (306). Unlock: S279 PG_TIER2_RIFTS_OPEN and map_built(701) and map_built(760). Anja and Ysolde's winter legend: two steeds and a king who lost his harvest. Reward: Reins of Unity; +4 pts.

**Tier 3 — The 7 Kingdom Legendaries & The 18-Plate Convergence (`S285`, `S286–S294`):**
*(Together with Tier 1's **Ogerpon** & **Pecharunt**, all 7 Kingdom Legendaries plus **Zygarde 100%** and **Arceus** are catchable! Note: **`PG_ARCEUS`** is permanently sealed on `S265 RUIN_WORLD` — Ruin saves unlock `RUIN_CT_VEIL_REMNANT` instead.)*

- **The Thawed Sea and the Deep Seams** (`PG_WEATHER_TRIO`, The Registry · Rec. Lv 98). Anja and Sahar, the Whalebone Keep ice vault (308). Unlock: S160 POSTGAME and S285 PG_TIER3_APEX_OPEN. Kyogre and Groudon, awake and unbound. Anja and Sahar were there the first time. Reward: +5 pts.
- **Ideals, Truth and the Husk** (`PG_TAO_TRIO`, The Registry · Rec. Lv 98). Rook and Sigrun, the Stormwatch Spire roof (746). Unlock: S285 PG_TIER3_APEX_OPEN. Zekrom over Zenith. Reshiram chose Sigrun, so Sigrun tests you first. Reward: DNA Splicers, PP Max ×2; +5 pts.
- **The Distortion Core** (`PG_GIRATINA`, The Registry · Rec. Lv 98). Archseer Dask, Vigil's Grave Glass (910). Unlock: S285 PG_TIER3_APEX_OPEN and S268 PG_DISTORTION_OPEN. Dask: "The wound in its side. It never closed. Go and see it. Don't look back on the way in." Reward: Griseous Core, Ability Patch; +5 pts.
- **Valen's Order** (`PG_ZYGARDE`, The Registry · Rec. Lv 98). Ilsa, Valen's memorial (the Basilica garden) (483). Unlock: S285 PG_TIER3_APEX_OPEN. The Cell on the plinth, and every other Cell in Velmora. Reward: Ability Patch, Exp. Candy XL ×4; +5 pts.
- **Echoes of Distant Worlds** (`PG_BOX_LEGENDS`, The Registry · Rec. Lv 98). Larch, the Registry board (493). Unlock: S285 PG_TIER3_APEX_OPEN. Three sets of things that were never Velmora's: Creation and Life, Light and Crown, Tera and Apex. Reward: Adamant Crystal, Lustrous Globe, PP Max ×2; +5 pts.
- **The 18-Plate Convergence** (`PG_ARCEUS`, The Registry · Rec. Lv 100). the eighteen Wardens, the Prism Arena (491). Unlock: S285 PG_TIER3_APEX_OPEN and S267 PG_GAUNTLET_OPEN and !S265 PG_RUIN_WORLD; after PG_WEATHER_TRIO, PG_TAO_TRIO, PG_GIRATINA, PG_ZYGARDE. On the Ring where Valen held it, the eighteen Wardens kneel at the pylons again, empty-handed this time, because they want to see. Reward: Master Ball, Ability Patch ×2; +5 pts.

**Additional Crownhaven & Mirefen Post-Game Quests:**

- **Bedside Manner** (`NA_BEDSIDE_MANNER`, The Gutter Book · Rec. Lv 86). Corvin, Corvin Mott's Infirmary, Mirefen (223). Unlock: Badges ≥ 18. CHALK, IN A ROUND HAND THAT NOBODY HAS RUBBED OUT: INFIRMARY NEEDS VISITORS. NOT DOCTORS. JUST VISITORS. - W. Reward: Audinite; +2 pts.
- **Hand of the Accord** (`CR_ACCORD_CHAMPIONS`, The Hall of Petitions · Rec. Lv 95). Clerk-Superior Amadeus Fenwright, the Hall of Petitions (496). Unlock: S160 POSTGAME. Answer one petition from every kingdom in a single day. Each is a battle. Each Warden who still speaks to you sends one. Reward: Master Ball; +5 pts.
- **The Meteor Champion** (`CR_LIN`, The Hall of Petitions · Rec. Lv 100). a petition in a hand nobody recognises, Ferrow Lighthouse (105). Unlock: S160 POSTGAME. A petition arrives from nowhere: 'Come back to where you landed.'. Reward: Ability Patch; +5 pts.

### 2. Companion closures & character epilogues

- **Ferrow's Landing Lighthouse (`105/106`) — Hesper Vane & Kestrel's Ghost Seat:** Tell Hesper about Morwen's last night (`S141`) so she finally takes the ferry to Gravenmoor to apologize. If `!KESTREL_LOST`, Hesper proudly shows off Kestrel's terrible-handwriting letters from Gravenmoor, where Ysolde offered him the Ghost seat!
- **Rook & Tamsin's Loom & Sound Studio (`Briarwick / Lumen`):** Visit their un-sponsored joint acoustic-and-silk workshop.
- **`PG_VOSS_SUNRISE` (if `PC_SPARED_VOSS`):** Visit the Basilica Detention Terrace at dawn to watch Aurelian Voss and Professor Larch share kelp tea facing a clear eastern sunrise.
- **Valen's Memorial (`483`, `PG_ZYGARDE`):** Brann forged Valen's memorial from the empty Crown's iron ring. If `ZYGARDE_CHOOSES` (`VALEN >= 3 || ILSA_RECONCILED`), the glowing emerald Cell floats off the granite into your palm — granting the **Zygarde Cube** to gather Velmora's Cells for **Zygarde 100% Complete**!

### 3. Concordance Spire (`493/494`) & the 18-Warden Gauntlet (`S266`, `S267`)

- **Concordance Spire (`S266`):** Crownhaven's premier Battle Tower (Singles, Doubles, and Multi-Partner streaks with any Close-Bond ally).
- **The 18-Warden Gauntlet (`S267`):** Challenge all **18 Wardens back-to-back in exact Reboot Gym 1–18 order** (fieldless on *Homecoming*; refusing Wardens on *Homecoming, Unfinished* leave empty pedestals bearing their `11_FINALE_LINES.md` slides). *(Live `pbs/trainers.txt` Gauntlet entries `v98` — and Juno `v60–62` — run Lv 97–100 on Standard, with Hard/Casual offsets.)*

| # | Warden | Type | Standard Team (from `pbs/trainers.txt`, v98 / Juno v60–62) |
|---|---|---|---|
| 1 | **Kaito Ren** | Fighting | Hawlucha 97 @Synthetic Seed, Medicham 98 @Choice Band, Machamp 98 @Sitrus Berry, Hitmontop 99 @Assault Vest, Conkeldurr 99 @Flame Orb, Lucario 100 @Lucarionite |
| 2 | **Dorian Pell** | Normal | Smeargle 97 @Focus Sash, Chatot 98 @Throat Spray, Hisuian Zoroark 98 @Life Orb, Lopunny 99 @Lopunnite, Exploud 99 @Throat Spray, Meloetta 100 @Throat Spray |
| 3 | **Tamsin Loom** | Bug | Galvantula 97 @Focus Sash, Masquerain 98 @Sitrus Berry, Heracross 98 @Heracronite, Crustle 99 @Sitrus Berry, Ribombee 99 @Sitrus Berry, Leavanny 100 @Life Orb |
| 4 | **Marisol Reyes** | Water | Pelipper 97 @Damp Rock, Floatzel 98 @Life Orb, Lanturn 98 @Leftovers, Araquanid 99 @Sitrus Berry, Barraskewda 99 @Choice Band, Gyarados 100 @Gyaradosite |
| 5 | **Rook Calder** | Electric | Luxray 97 @Magnet, Manectric 98 @Manectite, Heliolisk 98 @Life Orb, Electivire 99 @Expert Belt, Toxtricity 99 @Throat Spray, Rotom (Wash Rotom) 100 @Leftovers |
| 6 | **Sahar Ostrand** | Ground | Hippowdon 97 @Smooth Rock, Garchomp 98 @Garchompite, Sandaconda 98 @Leftovers, Krookodile 99 @Sitrus Berry, Golurk 99 @Sitrus Berry, Claydol 100 @Soft Sand |
| 7 | **Corvin Mott** | Poison | Galarian Weezing 97 @Black Sludge, Amoonguss 98 @Black Sludge, Crobat 98 @Synthetic Seed, Beedrill 99 @Beedrillite, Drapion 99 @Life Orb, Toxapex 100 @Rocky Helmet |
| 8 | **Brann Holloway** | Fire | Torkoal 97 @Heat Rock, Camerupt 98 @Cameruptite, Centiskorch 98 @Charcoal, Magmortar 99 @Elemental Seed, Arcanine 99 @Sitrus Berry, Coalossal 100 @Weakness Policy |
| 9 | **Juno Hale** | Grass | Florges (White Flower) 97 @Leftovers, Whimsicott 98 @Leftovers, Lilligant 98 @Magical Seed, Gardevoir 99 @Gardevoirite, Roserade 99 @Black Sludge, Tsareena 100 @Life Orb |
| 10 | **Anja Sorrel** | Ice | Alolan Ninetales 97 @Light Clay, Cloyster 98 @White Herb, Glalie 98 @Glalitite, Walrein 99 @Leftovers, Avalugg 99 @Rocky Helmet, Mamoswine 100 @Life Orb |
| 11 | **Odessa Gale** | Flying | Pelipper 97 @Sitrus Berry, Noivern 98 @Life Orb, Pidgeot 98 @Pidgeotite, Oricorio (Pom-Pom Style) 99 @Elemental Seed, Kilowattrel 99 @Magnet, Corviknight 100 @Leftovers |
| 12 | **Ilsa Marr** | Psychic | Bronzong 97 @Mental Herb, Slowbro 98 @Slowbronite, Espeon 98 @Life Orb, Gothitelle 99 @Leftovers, Reuniclus 99 @Life Orb, Hatterene 100 @Life Orb |
| 13 | **Bastian Ore** | Rock | Carbink 97 @Light Clay, Alolan Golem 98 @Sitrus Berry, Aurorus 98 @Choice Specs, Aerodactyl 99 @Aerodactylite, Rhyperior 99 @Assault Vest, Gigalith 100 @Weakness Policy |
| 14 | **Ysolde Ashgrave** | Ghost | Sableye 97 @Sablenite, Spiritomb 98 @Sitrus Berry, Dusknoir 98 @Leftovers, Cofagrigus 99 @Magical Seed, Gengar 99 @Life Orb, Chandelure 100 @Choice Specs |
| 15 | **Magnus Strade** | Steel | Ferrothorn 97 @Rocky Helmet, Excadrill 98 @Focus Sash, Kingambit 98 @Leftovers, Klinklang 99 @Sitrus Berry, Scizor 99 @Life Orb, Metagross 100 @Metagrossite |
| 16 | **Nyx Calloway** | Dark | Grimmsnarl 97 @Light Clay, Weavile 98 @Magical Seed, Absol 98 @Absolite, Umbreon 99 @Leftovers, Zoroark 99 @Choice Specs, Honchkrow 100 @Life Orb |
| 17 | **Celestine Aubade** | Fairy | Tinkaton 97 @Sitrus Berry, Alcremie 98 @Magical Seed, Mimikyu 98 @Mimikium Z, Azumarill 99 @Sitrus Berry, Togekiss 99 @Leftovers, Sylveon 100 @Leftovers |
| 18 | **Sigrun Ashfall** | Dragon | Flygon 97 @Choice Scarf, Kommo-o 98 @Throat Spray, Dragonite 98 @Lum Berry, Haxorus 99 @Lum Berry, Dragapult 99 @Life Orb, Salamence 100 @Salamencite |

- **Eevee Octave Rematch (`489`):** Vesper Lindqvist and the 8 singers host repeatable endgame Z-Move exhibition runs.

### 4. Antumbra Distortion Core (`910`, `S268`) & Concord Zero (`S269`)

- **Antumbra Distortion Core (`910`, `S268`):** Meet Archseer Dask by Vigil's Grave Glass (*"Don't look back on the way in — habit by now, isn't it?"*), traverse the `:INVERSE` labyrinth, and battle/catch **Giratina Origin** (`Lv 98`, Griseous Core, `:catch => :last_bar`) to seal Velmora's lingering Bleed rifts.
- **Concord Zero (`S269`):** Opens after clearing the 18-Warden Gauntlet (`S267`) — or immediately on *Concord Dawn*. A stark black card from Dr. Percival Quent appears on Larch's board (*"Your resonance readings were the loveliest thing I ever measured. I kept a copy. — P.Q."*). Follow Calla (`CALLA_ALIVE`) or Larch into a sealed Lumen Spire sub-basement to defeat Quent's typeless Resonance Echo and Quent's endgame team!

### 5. Active sister-game forefathers cameos (`design/CAMEOS.md`)

*(Per the active cameo roster, ONLY **Shelly, Garret, Amaria & Titania, Shiv, Lin** [plus Ruin-only **Nova** and original Nadir muralist **Riot Punk Zara**] appear — never inside the main story or Festival.)*

**Post-Game Superboss — Lin (Reborn) (`CR_LIN`, `FESTIVAL_LIN` v1, Lv 100, `S188`)**

- **How to find:** After `S160`, visit **Ferrow's Landing Lighthouse Lamp Room (`106`)** at night where Hesper reports *"a green-haired woman who speaks without capital letters"*, then meet Lin inside the **Distortion Core antechamber (`910`)**.
- **Reward:** **Ledger Lens** Key Item (enables in-game Ledger Game Over hints on this save), **Ability Patch**, and a lowercase note at the lighthouse: `"see you in the next one."`

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Ferrothorn | 100 | Leftovers | Iron Barbs | Stealth Rock, Leech Seed, Power Whip, Gyro Ball |
| Volcarona | 100 | Heavy-Duty Boots | Flame Body | Quiver Dance, Fiery Dance, Bug Buzz, Giga Drain |
| Gardevoir | 100 | Choice Specs | Trace | Moonblast, Psychic, Focus Blast, Trick |
| Garchomp | 100 | Life Orb | Rough Skin | Earthquake, Outrage, Stone Edge, Swords Dance |
| Hydreigon | 100 | Choice Scarf | Levitate | Draco Meteor, Dark Pulse, Flamethrower, U-turn |
| Togekiss | 100 | Leftovers | Serene Grace | Oblivion Wing, Dazzling Gleam, Nasty Plot, Roost |

*Bag: Full Restore, Full Restore; IV 31.*

- **Hard:** Ferrothorn 100 @Leftovers, Volcarona 100 @Heavy-Duty Boots, Gardevoir 100 @Gardevoirite, Garchomp 100 @Life Orb, Hydreigon 100 @Choice Scarf, Togekiss 100 @Leftovers
- **Casual:** Ferrothorn 96 @Leftovers, Volcarona 96 @Heavy-Duty Boots, Gardevoir 96 @Sitrus Berry, Garchomp 96 @Sitrus Berry, Hydreigon 96 @Sitrus Berry, Togekiss 96 @Leftovers

*Tip:* The single hardest optional fight in Prismfall — all six Pokémon sit at **Lv 100**, capped by Lin's signature **Togekiss carrying `Oblivion Wing`**! Bring Steel/Electric/Ice checks for Togekiss, Fire/Ground for Ferrothorn & Volcarona, and a Fairy/Ice answer for Garchomp & Hydreigon.

**Post-Game Lv 100 Cameo Rematches (`v2` — revisit each cameo's original location after `S160`):**

- **Shelly (Reborn, Double, Gossamer Deepwood `525`):** Masquerain 97 @Focus Sash, Galvantula 98 @Life Orb, Araquanid 98 @Sitrus Berry, Frosmoth 99 @Leftovers, Scizor 99 @Life Orb, Volcarona 100 @Heavy-Duty Boots
- **Garret (Desolation, Ironreach Lower Shafts `263`, includes Marrowgate Eden rumor):** Hariyama 96 @Flame Orb, Scrafty 97 @Leftovers, Breloom 98 @Life Orb, Pangoro 98 @Assault Vest, Sirfetch'd 99 @Leek, Lucario 100 @Lucarionite
- **Amaria & Titania (Reborn, Double, Drowned Aurelia `824–826`):**
  - Amaria: Starmie 97 @Life Orb, Golisopod 97 @Assault Vest, Ludicolo 98 @Life Orb, Milotic 98 @Leftovers, Kingdra 99 @Damp Rock, Lapras 100 @Leftovers
  - Titania: Klefki 96 @Light Clay, Escavalier 97 @Assault Vest, Corviknight 98 @Leftovers, Mawile 98 @Life Orb, Kingambit 99 @Black Glasses, Aegislash 100 @Weakness Policy

- **Shiv (Desolation, Gloaming dusk-chapels `440`):** Sableye 96 @Leftovers, Liepard 97 @Focus Sash, Hypno 98 @Leftovers, Malamar 98 @Sitrus Berry, Cinccino 99 @King's Rock, Ambipom 100 @Silk Scarf
- **Riot Punk Zara (Original Nadir Muralist, Underveil Moon Market `423`):** Repeatable `PUNK_ZARA` v1 rematch!

### Post-game maps, Mega Stones & all 71 post-game Event Pokémon

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| Shardfall Isles (905) | Beach (`:BEACH`) | Grass: Iron Valiant 92–99, Great Tusk 92–99, Scream Tail 92–99, Brute Bonnet 92–99, Flutter Mane 92–99, Slither Wing 92–99, Sandy Shocks 92–99, Roaring Moon 92–99, Iron Treads 92–99, Iron Bundle 92–99, Iron Hands 92–99, Iron Jugulis 92–99, Iron Moth 92–99, Iron Thorns 92–99 |
| Antumbra - Distortion Core (910) | Inverse (`:INVERSE`) | _no wild encounters_ |

**Compiled map pickups & trainers:**

**Shardfall Isles (905):**

- **Items:** Star Piece (7,27) · PP Max (43,27)
- **Hidden items:** Max Revive (Hidden Max Revive, 35,43)

**Antumbra - Distortion Core (910):**

- **Items:** Dusk Stone (8,28) · Spell Tag (35,28) · Max Elixir (18,10)
- **Hidden items:** PP Max (Hidden PP Max, 25,10)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Veiled Seer Imre**: Bronzong 93, Sableye 94, Porygon2 94, Ursaluna 95, Gothitelle 95, Malamar 96
    - **Reflection ???**: Ditto 79, Ditto 79, Ditto 79
    - **Champion Lin**: Ferrothorn 100, Volcarona 100, Gardevoir 100, Garchomp 100, Hydreigon 100, Togekiss 100
    - **Team Crescent Nova**: Banette 86, Farigiraf 87, Musharna 88, Reuniclus 88, Espathra 89, Gothitelle 90

**Post-game Mega Stones:**

- **Audinite** (Mega Stone, from Badge 18): Corvin Mott's Infirmary, Mirefen: Corvin (post-game) (map 223). quest NA_BEDSIDE_MANNER.
- **Latiasite** (Mega Stone, from Badge 18): Shardfall Isles, the eon nest (post-game) (map 905). item.
- **Latiosite** (Mega Stone, from Badge 18): Shardfall Isles, the eon nest (post-game) (map 905). item.

**Post-game Event Pokémon & Catchable Legendaries (`134_EventMons_Postgame.rb`):**

- **Meloetta "Prima Donna"** Lv 85: boss, the Crownhaven Opera Hall (Opening Night).
- **Okidogi** Lv 84: boss, Elowen's the north border stone.
- **Munkidori** Lv 84: boss, Elowen's the east border stone.
- **Fezandipiti** Lv 84: boss, Elowen's the south border stone.
- **Ogerpon** Lv 88: boss, the Bride Grove (708), under the Bride Tree.
- **Pecharunt** Lv 86: boss, the Lightless Deep, under the Moon Market.
- **Regirock** Lv 84: boss, Stonesleep (788), the west chamber.
- **Regice** Lv 84: boss, the Whalebone Vault (308).
- **Registeel** Lv 84: boss, the Cogsworth core.
- **Regieleki** Lv 86: boss, the Static Tunnels, the electromagnet chamber.
- **Regidrago** Lv 86: boss, the Wyrmscar, the dragon-fang chamber.
- **Regigigas** Lv 90: boss, the Aurelia Ruin Vault.
- **Uxie** Lv 84: boss, Mirror Mere (Lucent): Knowledge.
- **Mesprit** Lv 84: boss, Lake Rime (300): Emotion.
- **Azelf** Lv 84: boss, Lake Sallow (650): Will.
- **Type: Null "Null"** Lv 82: gift, the Meridian Black Site (699), the cradle.
- **Genesect** Lv 88: boss, the Black Site archive, the prototype bay.
- **Kubfu** Lv 80: gift, the Iron Pit (263), after five rounds.
- **Heatran** Lv 86: boss, Brann: the Cinderhorn caldera (664).
- **Darkrai** Lv 86: boss, Ysolde: Vane Hall, the music room.
- **Cresselia** Lv 86: boss, Ysolde: the Dreaming Quarter (768).
- **Articuno** Lv 85: boss, Odessa: the Hoarwood.
- **Zapdos** Lv 85: boss, Odessa: the Stormfront.
- **Moltres** Lv 85: boss, Odessa: the Cinderhorn.
- **Latias** Lv 86: boss, Marisol: the Hallow Strait (900).
- **Latios** Lv 86: boss, Marisol: the Hallow Strait (901).
- **Manaphy** Lv 84: boss, Marisol: the Hallow Strait seabed.
- **Diancie** Lv 85: boss, Celestine: the Gloamwood.
- **Shaymin** Lv 84: boss, Celestine: the Gloamwood clearing.
- **Celebi** Lv 84: boss, Celestine: the oldest tree in the Gloamwood.
- **Deoxys** Lv 88: boss, Bastian: the meteor in the Crystal Cavern.
- **Raikou** Lv 85: boss, Rook: the Static Tunnels.
- **Entei** Lv 85: boss, Sahar: the Undersands road.
- **Suicune** Lv 85: boss, Anja: Lake Rime at dawn.
- **Cobalion** Lv 86: boss, Kaito: the shafts above the Iron Pit.
- **Terrakion** Lv 86: boss, Kaito: the Long Drop.
- **Virizion** Lv 86: boss, Juno: the Royal Chase.
- **Victini** Lv 84: boss, Dorian: the Lantern Theatre's lucky seat.
- **Jirachi** Lv 84: boss, Tamsin: a wish-tag on the Lantern Rope.
- **Zeraora** Lv 86: boss, Magnus: the Cogsworth grid at night.
- **Hoopa** Lv 86: boss, Nyx: a ring for sale in the Moon Market.
- **Volcanion** Lv 86: boss, Sigrun: the Scaldwater vents.
- **Marshadow** Lv 86: boss, Corvin: the Quiet Ward's shadows.
- **Mew** Lv 84: boss, Ilsa: a thought nobody in Lucent is thinking.
- **Kyogre** Lv 95: boss, the Vault Depths under Whalebone Keep (318): Anja.
- **Groudon** Lv 95: boss, the Duneholt Undersands (783): Sahar.
- **Rayquaza** Lv 98: boss, the Skyreach summit.
- **Zekrom** Lv 95: boss, the Stormwatch Spire roof (746): Rook.
- **Reshiram** Lv 95: boss, the Wyrmscar depths: Sigrun tests you first.
- **Kyurem** Lv 98: boss, the Frostfang core.
- **Giratina (Origin)** Lv 98: boss, the Distortion Core (910).
- **Zygarde (Complete)** Lv 98 (Power Construct): boss, Valen's memorial (Crownhaven).
- **Arceus** Lv 100: boss, the Prism Arena, on the Ring where Valen held it.
- **Glastrier** Lv 93: boss, the Hoarwood (701): Anja's half of the song.
- **Spectrier** Lv 93: boss, the Obsidian Barrows (760): Ysolde's half.
- **Calyrex** Lv 93: boss, the Hoarwood's old harvest field (701).
- **Nihilego** Lv 92: boss, Gravenmoor Rift Core.
- **Poipole** Lv 92: boss, The Eleventh Bleed Rift.
- **Tapu Koko** Lv 92: boss, Shardfall East Monolith.
- **Tapu Lele** Lv 92: boss, Shardfall North Monolith.
- **Tapu Bulu** Lv 92: boss, Shardfall South Monolith.
- **Tapu Fini** Lv 92: boss, Shardfall West Monolith.
- **Wo-Chien** Lv 93: boss, Elowen Ruin Shrine.
- **Chien-Pao** Lv 93: boss, Isenmar Ruin Shrine.
- **Ting-Lu** Lv 93: boss, Ossaria Ruin Shrine.
- **Chi-Yu** Lv 93: boss, Ashkaar Ruin Shrine.
- **Walking Wake** Lv 94: boss, Shardfall Deep Crater (Past Echo).
- **Iron Leaves** Lv 94: boss, Shardfall Deep Crater (Future Echo).
- **Dialga** Lv 98: boss, Creation Anomaly (Temporal Rift).
- **Palkia** Lv 98: boss, Creation Anomaly (Spatial Rift).
- **Necrozma** Lv 98: boss, Light Anomaly (Prism Rift).

---

# The Ruin Route — "Seven Crowns, Zero Light" (Complete Act IV–V Walkthrough)

*Dedicated Ruin Maps: The Ledger Hall (960, `:BLEED`), Glassed Orchard — Ruin (961, `:BLEED`), Aurelia — Gilded Chain Foundry (962, `:BLEED`), Crownhaven — Ruined Crown (963, `:BLEED`), plus Ruin overrides across Ch13–21 (`743, 360, 380, 400, 420, 826, 440, 926, 482, 491`). Scripts & Plugins: `story/12_RUIN_ROUTE.md`, `016_Ledger.rb`, `038_RuinGauntlets.rb`, `039_RuinAtmosphereAndEconomy.rb`, `024_Scenes_RuinAct4_5.rb`, `125_Quests_RuinContracts.rb`.*

### Premise & two-tier unlock rules (`016_Ledger.rb`)

The **Prismfall Ledger** (`Prismfall_Ledger.txt`, saved beside your game file so it persists across new saves and save deletions!) records every story **Game Over** you die to. Rather than locking everything behind all 23 deaths at once, the live build uses a **two-tier divergence**:

1. **Tier 1 — Altered Act IV: "The Hollow Mask" (`S194 RUIN_ACT4_ACTIVE`):**
   - **Where:** End of **Chapter 13 — Antumbra / Lucent Fault (`Map 743`)**, choice ⚑ **`:ruin_act4_choice`** (`:widen` vs `:seal`, cutscene `:RUIN_CH13_SPLINTER`).
   - **Live Unlock Condition (`016_Ledger.rb`):**
     - **Path A (Natural):** **`>= 8` canonical Game Overs** in your cross-save Ledger **including `GO_LOOKING_BACK`** (Ch13 Mirrorwalk) **AND `>= 5` of the 8 Silent Act I–III Ruin Seeds** below; **OR**
     - **Path B (Full Ledger):** All **`23/23`** canonical Game Overs recorded in `Prismfall_Ledger.txt` (bypasses the Seed count!).
   - *Result:* You pocket the **19th colorless Fault Splinter** and march into Act IV playing double-agent — smiling for every Warden while sabotaging Cragholm, Gravenmoor, Cogsworth and Underveil behind their backs!

2. **Tier 2 — Full Act V Ruin Route: "Seven Crowns, Zero Light" (`S193 RUIN_ROUTE_ACTIVE` — HARD POINT OF NO RETURN!):**
   - **Where:** End of **Chapter 17 — Drowned Aurelia Sun Court (`Map 826`)**, choice ⚑ **`:ruin_act5_choice`** (`:drop_mask` vs `:turn_back`, cutscene `:RUIN_CH17_DROP_MASK`).
   - **Live Unlock Condition (`016_Ledger.rb`):**
     - **Path A (Natural):** Already on Altered Act IV (`S194`), all 3 Act IV Ruin Gauntlets (`RG1`–`RG3`) cleared, AND **`>= 13` canonical Game Overs** including `GO_LOOKING_BACK` AND **`>= 2` Act IV Game Overs** (`GO_WILLING`, `GO_ECHO`, `GO_OVERTIME`, `GO_INTO_THE_LINE`, `GO_THE_THRONE`); **OR**
     - **Path B (Full Ledger):** All **`23/23`** canonical Game Overs recorded in `Prismfall_Ledger.txt`!
   - *Result:* Juno and Kestrel confront you at the airlock. Choosing **"Drop the Mask"** shatters the Hollow Mask permanently (`S193 = ON`), cancels the Festival of Champions, and locks you onto the Act V Ruin march! *(Kneeling when Aurelius asks triggers Ruin Game Over **`GO_R_KNEEL`**.)*

- **In-World Progress Hints (`pf_grave_reader`):** Speak to **Grave-Reader** / Archive Whisperer NPCs (such as in the Ledger Hall `960` or Antumbra) to check your exact Ledger grave tally, armed Ruin Seeds (`X/5`), Act IV grave tally (`X/2`), and a clue for your next unfound Game Over! *(You can also enter the password `ledgerhints` at New Game or win Lin's **Ledger Lens** in post-game.)*

### All 8 silent Act I–III Ruin Seeds (`012_Narrative_Data.rb`)

*(Need **`>= 5/8`** on non-23-GO saves to arm Tier 1 Altered Act IV at Map 743! Exact live engine conditions from `012_Narrative_Data.rb` L346–353:)*

| # | Seed Flag | Chapter (Reboot) | Exact Live Code Condition |
|---|---|---|---|
| 1 | `:RUIN_SEED_BRIARWICK` | Ch3 Briarwick | `:ch2_matriarch == :silence && :ch2_tamsin == :keep_secret` |
| 2 | `:RUIN_SEED_EBBMOUTH` | Ch4 / Ch9 | `:ch4_teo == :report \|\| !flag(:TEO_SAVED)` |
| 3 | `:RUIN_SEED_LUMEN` | Ch5 Lumen | `:ch5_lowlight_testimony == :mourner` |
| 4 | `:RUIN_SEED_MIREFEN` | Ch8 / Ch11–13 | `:ch7_ledger == :name_him \|\| !flag(:CORVIN_FREED)` |
| 5 | `:RUIN_SEED_CALDERA` | Ch9A Cindervault | `:ch8_caldera == :dampers && :ch8_lightstone == :dominar` |
| 6 | `:RUIN_SEED_THAW` | Ch11 Rimeholt | `:ch11_anja == :expose` |
| 7 | `:RUIN_SEED_WAR_SPARK` | Ch11 Frostfang | `:war_warning == :silent` |
| 8 | `:RUIN_SEED_TRIBUNAL` | Ch13 Lucent | `:ch13_rowan_testimony == :condemn && :ch13_kaito == :spare` |

### Ruin world mechanics, hostile economy & dedicated maps (`039_RuinAtmosphereAndEconomy.rb`)

- **Dynamic Collapsing Atmosphere:** As each Ruin Gauntlet falls (`Ossaria → Antumbra → Zenith & Nadir → Elowen → Ashkaar & Isenmar → Crownhaven`), map screen tones permanently shift toward crimson magma, violet Dead Phase, black foundry smog, and colorless ash.
- **2× Hostile Accord Mart Markup (`S193`):** Once you drop the mask in Act V, every regular Accord Mart across Velmora **doubles all buy prices (`2.0×`)**!
- **3 Black-Market Fences (`pf_ruin_fence`, exempt from markup — strictly ZERO `LIFEORB`, which stays 100% exclusive to Kestrel K5!):**
  - **Cragholm Fence (`:CRAGHOLM`):** Hyper Potion, Full Heal, Revive, Black Sludge, Toxic Orb, Flame Orb, Eviolite, Focus Sash.
  - **Underveil Fence (`:UNDERVEIL`):** Max Potion, Full Restore, Max Revive, Weakness Policy, Assault Vest, Choice Band, Choice Specs, Choice Scarf.
  - **Crownhaven Fence (`:CROWNHAVEN`):** Full Restore, Max Revive, PP Max, Weakness Policy, Assault Vest, Choice Band, Choice Specs, Choice Scarf, Focus Sash, Booster Energy, Ability Patch.

- **Dedicated Ruin Maps (`960–963`):**

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Ledger Hall (960) | The Bleed (`:BLEED`) | _no wild encounters_ |
| Glassed Orchard - Ruin (961) | The Bleed (`:BLEED`) | _no wild encounters_ |
| Aurelia - Gilded Chain Foundry (962) | The Bleed (`:BLEED`) | _no wild encounters_ |
| Crownhaven - Ruined Crown (963) | The Bleed (`:BLEED`) | _no wild encounters_ |

**The Ledger Hall (960):**

- **Items:** Spell Tag (8,17) · Dusk Stone (26,17)
- **Hidden items:** Max Elixir (Hidden Max Elixir, 23,29)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Reflection ???**: Ditto 79, Ditto 79, Ditto 79

**Glassed Orchard - Ruin (961):**

- **Items:** Icy Rock (11,20) · Star Piece (31,12)
- **Hidden items:** Max Revive (Hidden Max Revive, 7,27)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Team Crescent Nova**: Banette 86, Farigiraf 87, Musharna 88, Reuniclus 88, Espathra 89, Gothitelle 90

**Aurelia - Gilded Chain Foundry (962):**

- **Items:** Big Nugget (6,22) · Charcoal (29,21)
- **Hidden items:** PP Max (Hidden PP Max, 22,29)

**Crownhaven - Ruined Crown (963):**

- **Items:** Max Revive (14,27) · Sacred Ash (33,27)
- **Hidden items:** Star Piece (Hidden Star Piece, 31,15)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Gilded King Aurelius**: Golurk 97, Aegislash 97, Kyogre 98, Groudon 98, Regigigas 99, Gholdengo 100

---

### Altered Act IV ("The Hollow Mask", `S194`) — Chapter-by-Chapter

- **Ch13 — The 19th Fault Splinter (`Map 743`, `:RUIN_CH13_SPLINTER`):** Archseer Dask hears the dead timelines rattling inside your scar. Choose **`:widen`** to pocket the colorless Splinter (`S194 = ON`). *(Accepting Dask's gentle offer to stay behind the Glass triggers Ruin-only Game Over **`GO_R_WELCOME_BEHIND`**!)*
- **Ch14 — Ossaria: Cragholm Deep-Seam Collapse (`:RG1_CRAGHOLM`, `noBagItems`):** Strike a secret deal with Elector Kassan and sabotage Cragholm's lift anchors (`RUIN_CT_SEAM_CHARGES`), triggering a 4-bout gauntlet ending in **Warden Bastian's Last Stand** and an **Unleashed Primordial Groudon**!

| Bout | Field / Rules (`noBagItems`) | Team (from `pbs/trainers.txt`) |
|---|---|---|
| Bout 1/4: Miners' Vanguard (Foreman Garrett) | `:CRYSTAL_CAVERN` | Gigalith 75, Excadrill 76, Garganacl 76, Rhyperior 77 |
| Bout 2/4: Deep-Seam Foremen (Foreman Maren) | `:CRYSTAL_CAVERN` | Hippowdon 76, Coalossal 76, Steelix 77, Tyranitar 78 |
| Bout 3/4: Warden Bastian Ore (Last Stand) | `:DARK_CRYSTAL` | Glimmora 78 @Focus Sash, Tyranitar 78 @Leftovers, Garganacl 79 @Leftovers, Excadrill 79 @Air Balloon, Kleavor 79 @Choice Band, Aggron 80 @Aggronite |
| Bout 4/4: Unleashed Primordial Groudon *(50% HP/PP heal before)* | `:DESERT` | Boss `:GROUDON_UNDERSANDS` (3 Bars, Lv 66 boss scaling) |

- **Ch15 — Antumbra: Gravenmoor Requiem Choir (`:RG2_GRAVENMOOR`, `noBagItems`):** Crack the outer chapel clappers (`RUIN_CT_DEAD_BELLS`) to let the Dead Phase flood Gravenmoor, culminating in **Warden Ysolde (Broken Vow)** on **`:HOLLOW_CATHEDRAL` + Inverse**!

| Bout | Field / Rules (`noBagItems`) | Team (from `pbs/trainers.txt`) |
|---|---|---|
| Bout 1/3: Synod Bell-Ringers (Cantor Sera) | `:HOLLOW_CATHEDRAL` | Chandelure 78, Mismagius 79, Runerigus 79, Dusknoir 80 |
| Bout 2/3: Mourner's Choir (Embalmer Vane) | `:HOLLOW_CATHEDRAL` | Cofagrigus 79, Golurk 80, Trevenant 80, Ceruledge 81 |
| Bout 3/3: Warden Ysolde (Broken Vow) | `:HOLLOW_CATHEDRAL + Inverse` | Mimikyu 81 @Focus Sash, Skeledirge 82 @Leftovers, Annihilape 82 @Leftovers, Dragapult 83 @Choice Band, Gholdengo 83 @Air Balloon, Gengar 84 @Gengarite |

- **Ch16–17 — Zenith & Nadir: Crossfire (`:RG3_CROSSFIRE`, `noBagItems`):** Smuggle Magnus's Lattice ciphers straight down to the Sump Barons (`RUIN_CT_GRID_LEAK`), setting Cogsworth and Underveil ablaze simultaneously so **Warden Magnus** and **Warden Nyx (`:NEW_MOON` + Inverse)** both come for your head!

| Bout | Field / Rules (`noBagItems`) | Team (from `pbs/trainers.txt`) |
|---|---|---|
| Bout 1/4: Meridian Directorate Strike Squad (Drax) | `:FACTORY` | Magnezone 81, Metagross 82, Porygon-Z 82, Electivire 83 |
| Bout 2/4: Sump Baron Enforcers (Mirella, Double) | `:CORROSIVE_MIRE (Double)` | Toxapex 82, Clodsire 82, Overqwil 83, Sneasler 84 |
| Bout 3/4: Warden Magnus (Grid Lock) *(50% HP/PP heal before)* | `:FACTORY` | Ferrothorn 81 @Occa Berry, Excadrill 82 @Air Balloon, Kingambit 83 @Chople Berry, Klinklang 84 @Synthetic Seed, Scizor 84 @Occa Berry, Metagross 86 @Metagrossite |
| Bout 4/4: Warden Nyx (Inverse Assassination) | `:NEW_MOON + Inverse` | Grimmsnarl 85 @Light Clay, Weavile 86 @Magical Seed, Absol 86 @Absolite, Umbreon 87 @Roseli Berry, Zoroark 87 @Focus Sash, Honchkrow 89 @Life Orb |

- **Ch17 — Drowned Aurelia Sun Court (`Map 826`, `:RUIN_CH17_DROP_MASK` — HARD PONR):** Gilded King Aurelius applauds your burning trail while Juno and Kestrel confront you at the airlock.
  - **Drop the Mask (`:drop_mask`):** Permanently locks **`S193 RUIN_ROUTE_ACTIVE = ON`**!
  - **Turn Back (`:turn_back`):** Returns to the normal Act V track (though your broken Act IV bridges still haunt your Consent tally!).
  - **Kneel to Aurelius:** Triggers Ruin-only Game Over ☠ **`GO_R_KNEEL` "Long Live the King"**!

---

### Full Act V Ruin Route ("Seven Crowns, Zero Light", `S193`) — Chapter-by-Chapter

*(The Festival of Champions is **cancelled**. Every remaining kingdom seals its gates and throws its Wardens directly in your path. All gauntlets enforce `noBagItems`; wiping heals you cleanly so you can re-tool and retry without soft-locking.)*

- **Ch18 — Elowen: The Dying Fairy Tale (`:RG4_GLOAMWOOD`):** Snuff Gloaming's dusk ward-lanterns (`RUIN_CT_MOTH_ASH`) and break through Elowen's last line — **Tamsin**, a heartbroken **Juno & Ogerpon**, and **Warden Celestine** on **`:FAIRY_TALE` + Inverse**!

| Bout | Field / Rules (`noBagItems`) | Team (from `pbs/trainers.txt`) |
|---|---|---|
| Bout 1/4: Thornguard Phalanx (Rowe, Double) | `:SILKWOOD (Double)` | Roserade 85, Florges 85, Gallade 86, Grimmsnarl 87 |
| Bout 2/4: Warden Tamsin (Last Silk) | `:SILKWOOD` | Galvantula 86 @Focus Sash, Ribombee 87 @Heavy-Duty Boots, Volcarona 87 @Heavy-Duty Boots, Lokix 88 @Choice Band, Slither Wing 88 @Leftovers, Scizor 89 @Scizorite |
| Bout 3/4: Juno & Ogerpon (Heartbreak Ambush) *(50% HP/PP heal before)* | `:FLOWER_GARDEN` | Whimsicott 87 @Focus Sash, Lilligant 88 @Magical Seed, Gardevoir 88 @Gardevoirite, Sinistcha 89 @Leftovers, Ogerpon 90 @Expert Belt, Tsareena 90 @Sitrus Berry |
| Bout 4/4: Warden Celestine (Inverted Fairy Tale) | `:FAIRY_TALE + Inverse` | Tinkaton 87 @Shuca Berry, Alcremie 88 @Magical Seed, Mawile 88 @Life Orb, Mimikyu 89 @Mimikium Z, Togekiss 89 @Babiri Berry, Sylveon 91 @Throat Spray |

- **Optional Ruin-Only Cameo — Nova (Desolation) (`FESTIVAL_NOVA` v1, Mirrorwalk dream-road, `S189`):** Drawn by your Ruin-locked Resonance, Team Crescent's leader offers a gentler unmaking where everyone sleeps forever. Refuse to battle her Lv 90 Psychic/Ghost team (Ace **Gothitelle**) and earn the **Crescent Charm** Key Item (unlocks one extra Reflection line in Ch21!).

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Banette | 86 | Sitrus Berry | Cursed Body | Shadow Claw, Shadow Sneak, Gunk Shot, Will-O-Wisp |
| Farigiraf | 87 | Leftovers | Armor Tail | Twin Beam, Hyper Voice, Nasty Plot, Thunderbolt |
| Musharna | 88 | Leftovers | Telepathy | Moonblast, Psychic, Yawn, Calm Mind |
| Reuniclus | 88 | Life Orb | Magic Guard | Psychic, Focus Blast, Shadow Ball, Trick Room |
| Espathra | 89 | Life Orb | Opportunist | Lumina Crash, Dazzling Gleam, Shadow Ball, Calm Mind |
| Gothitelle | 90 | Leftovers | Shadow Tag | Psychic, Thunderbolt, Calm Mind, Rest |

*Bag: Full Restore, Full Restore; IV 31.*

- **Hard:** Banette 87 @Banettite, Farigiraf 88 @Leftovers, Musharna 89 @Leftovers, Reuniclus 89 @Life Orb, Espathra 90 @Life Orb, Gothitelle 90 @Leftovers
- **Casual:** Banette 82 @Sitrus Berry, Farigiraf 83 @Leftovers, Musharna 84 @Leftovers, Reuniclus 84 @Sitrus Berry, Espathra 85 @Sitrus Berry, Gothitelle 86 @Leftovers

- **Ch19 — Ashkaar & Isenmar: Dry Tide Collision (`:RG5_GLASS_DUNES`):** Plant forged fleet counts on Hrothgar's table (`RUIN_CT_FORGED_DISPATCH`) so both nations collide without truce — forcing **Sigrun & Marisol** into an emergency Double Battle alliance before **Primal Kyogre** surges out of the `:BLEED`!

| Bout | Field / Rules (`noBagItems`) | Team (from `pbs/trainers.txt`) |
|---|---|---|
| Bout 1/4: Ashkaar Pyre Vanguard (Officer Bram) | `:VOLCANIC` | Arcanine 88, Torkoal 88, Charizard 89, Cinderace 90 |
| Bout 2/4: Isenmar Frost Wall (Officer Soren) | `:FROZEN_LAKE` | Mamoswine 88, Weavile 89, Baxcalibur 89, Walrein 90 |
| Bout 3/4: Sigrun & Marisol Emergency Alliance (Double) *(50% HP/PP heal before)* | `:GLASS_DUNES (Double)` | **Sigrun:** Flygon 90 @Choice Scarf, Kommo-o 91 @Throat Spray, Dragonite 91 @Lum Berry, Haxorus 92 @Elemental Seed, Dragapult 92 @Life Orb, Salamence 94 @Salamencite / **Marisol:** Pelipper 91 @Damp Rock, Kingdra 92 @Choice Specs, Swampert 93 @Swampertite |
| Bout 4/4: Dual-Legend Bleed Clash *(50% HP/PP heal before)* | `:BLEED` | Boss `:KYOGRE_GLASS_DUNES` (3 Bars, Lv 85 boss scaling) |

- **Ch20 — Crownhaven Siege: The Gate of Heroes (`Map 482`, `:RUIN_CH20_KESTREL_STAND`, `:RG6_EIGHTEEN_GATES`):** Martial horns replace the Festival fanfare. Break the **Wardguard**, **Dorian's Defiant Encore (`:GRAND_STAGE` Stage 3)**, **Veteran Kaito unleashing his true Mega Lucario squad**, and **Kestrel Vane's Hero's Last Stand** (`KESTREL >= 6` triggers devastating high-bond dialogue)!

| Bout | Field / Rules (`noBagItems`) | Team (from `pbs/trainers.txt`) |
|---|---|---|
| Bout 1/4: Crownhaven Wardguard Line (Vanguard, Double) | `:COLOSSEUM (Double)` | Corviknight 91, Archaludon 92, Gardevoir 92, Aegislash 93 |
| Bout 2/4: Pageant Master Dorian (Defiant Encore) | `:GRAND_STAGE (Stage 3)` | Chatot 92 @Focus Sash, Sylveon 93 @Throat Spray, Primarina 93 @Leftovers, Exploud 94 @Choice Specs, Meloetta 95 @Leftovers, Lopunny 95 @Lopunnite |
| Bout 3/4: Veteran Kaito (No Mercy) *(50% HP/PP heal before)* | `:COLOSSEUM` | Sawk 93 @Choice Band, Pawmot 94 @Focus Sash, Blaziken 94 @Leftovers, Annihilape 95 @Leftovers, Iron Valiant 95 @Booster Energy, Lucario 96 @Lucarionite |
| Bout 4/4: Kestrel Vane — Hero's Last Stand *(50% HP/PP heal before)* | `:PRISM_ARENA` | Staraptor 94 @Choice Scarf, Hydreigon 95 @Dragonium Z, Aegislash 95 @Weakness Policy, Kingambit 96 @Black Glasses, Garchomp 96 @Rocky Helmet, Salamence 97 @Lum Berry |

- **Ch21 — Temple-Arena: Throne of Zero Light (`Map 491`, `:RUIN_CH21_ZERO_LIGHT`, `:RG7_FINAL_CROWN`):**
  - Before the final sequence, face **Aurelian Voss** kneeling before Aurelius's reflection (⚑ **`:ruin_voss`**: *spare* `VOSS+3` / *abandon* `VOSS-3`), and decide **who walks out of the Glass** (⚑ **`:ruin_walk`**: `:me` → **`END_UNMAKING`** vs `:reflection` → **`END_REFLECTION`**, which skips Stage 2's duel against Aurelius!).
  - Clear the 3-stage finale: **Broken Sovereign Valen (`v1`)**, **Gilded King Aurelius (`v0`, `:PRISM_ARENA` + Inverse)**, and **7-Bar Judgment Arceus** fighting 2v1 alongside **Giratina-Origin**!

| Bout | Field / Rules (`noBagItems`) | Team (from `pbs/trainers.txt`) |
|---|---|---|
| Stage 1/3: Broken Sovereign Valen | `:PRISM_ARENA` | Bronzong 96 @Red Card, Volcarona 98 @Magical Seed, Kingdra 98 @Life Orb, Gallade 99 @Galladite, Lapras 99 @Assault Vest, Zygarde (Complete) 100 @Leftovers |
| Stage 2/3: Gilded King Aurelius *(Full heal before; skipped if `:ruin_walk == :reflection`)* | `:PRISM_ARENA + Inverse` | Golurk 97 @Focus Sash, Aegislash 97 @Weakness Policy, Kyogre 98 @Choice Scarf, Groudon 98 @Life Orb, Regigigas 99 @Red Card, Gholdengo 100 @Magical Seed |
| Stage 3/3: Judgment Arceus *(50% HP/PP heal before)* | `:PRISM_ARENA → :INVERSE` | 7-Bar Boss `:ARCEUS_JUDGMENT` (Lv 100, with Giratina-Origin partner) |

**Stage 1/3 — Broken Sovereign Valen (`CHAMPION_VALEN` v1, `:PRISM_ARENA`, `noBagItems`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Bronzong | 96 | Red Card | Levitate | Stealth Rock, Gyro Ball, Earthquake, Explosion |
| Volcarona | 98 | Magical Seed | Flame Body | Quiver Dance, Fiery Dance, Bug Buzz, Giga Drain |
| Kingdra | 98 | Life Orb | Swift Swim | Draco Meteor, Hydro Pump, Ice Beam, Rain Dance |
| Gallade | 99 | Galladite | Justified | Close Combat, Psycho Cut, Leaf Blade, Shadow Sneak |
| Lapras "Ferry" | 99 | Assault Vest | Water Absorb | Freeze-Dry, Sparkling Aria, Thunderbolt, Ice Shard |
| Zygarde (Complete) "Order" | 100 | Leftovers | Power Construct | Thousand Arrows, Outrage, Coil, Glare |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Bronzong 98 @Red Card, Volcarona 99 @Magical Seed, Kingdra 99 @Life Orb, Gallade 99 @Galladite, Lapras 99 @Assault Vest, Zygarde (Complete) 100 @Leftovers
- **Casual:** Bronzong 85 @Leftovers, Volcarona 88 @Sitrus Berry, Kingdra 87 @Scope Lens, Gallade 87 @Galladite, Lapras 86 @Assault Vest, Zygarde (Complete) 89 @Leftovers

**Stage 2/3 — Gilded King Aurelius (`GILDED_AURELIUS` v0, `:PRISM_ARENA` + Inverse, `noBagItems`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Golurk "Sunguard" | 97 | Focus Sash | No Guard | Stealth Rock, Dynamic Punch, Poltergeist, Earthquake |
| Aegislash "Regalia" | 97 | Weakness Policy | Stance Change | King's Shield, Shadow Ball, Close Combat, Shadow Sneak |
| Kyogre "Deluge" | 98 | Choice Scarf | Drizzle | Water Spout, Origin Pulse, Ice Beam, Thunder |
| Groudon "Sunder" | 98 | Life Orb | Drought | Precipice Blades, Heat Crash, Stone Edge, Swords Dance |
| Regigigas "Colossus" | 99 | Red Card | Slow Start | Thunder Wave, Knock Off, Drain Punch, Body Slam |
| Gholdengo "Gilt" | 100 | Magical Seed | Good as Gold | Make It Rain, Shadow Ball, Focus Blast, Nasty Plot |

*Bag: Full Restore, Full Restore; IV 31/31,31,31,0,31,31.*

- **Hard:** Golurk 98 @Focus Sash, Aegislash 98 @Weakness Policy, Kyogre 99 @Choice Scarf, Groudon 99 @Life Orb, Regigigas 100 @Red Card, Gholdengo 100 @Magical Seed
- **Casual:** Golurk 90 @Sitrus Berry, Aegislash 90 @Weakness Policy, Kyogre 91 @Leftovers, Groudon 91 @Leftovers, Regigigas 92 @Leftovers, Gholdengo 93 @Leftovers

*(Skipped if `:ruin_walk == :reflection`! Remember `:INVERSE` flips weaknesses — Normal/Fighting/Poison/Bug shred his Ghost/Steel/Gold walls!)*

### All 6 live Ruin Sabotage Contracts & Ruin Post-Game Superboss (`125_Quests_RuinContracts.rb`)

- **Ruin Contract: Resonant Wedges** (`RUIN_CT_SEAM_CHARGES`, The Rolls of Unearthing · Rec. Lv 77). Black-Market Broker, Cragholm Deep Seams (Altered Act IV) (360). Unlock: Altered Act IV (`S194`). Kassan's fixer pays well to loosen the lift-shaft anchors before Bastian's miners notice. Reward: ₽15000, Assault Vest; +4 pts.
- **Ruin Contract: Silence the Outer Chapels** (`RUIN_CT_DEAD_BELLS`, The Rite of Reflection · Rec. Lv 80). Hollow Whisperer, Gravenmoor Nave Steps (Altered Act IV) (380). Unlock: Altered Act IV (`S194`). Silence the outer Synod bell-wardens so Gravenmoor's Dead Phase spills across the valley. Reward: ₽16000, Weakness Policy, Dusk Stone; +4 pts.
- **Ruin Contract: Cross-Wire the Lattice** (`RUIN_CT_GRID_LEAK`, The Prize Exchange · Rec. Lv 83). Sump Courier, Cogsworth Back-Alley Conduit (Altered Act IV) (400). Unlock: Altered Act IV (`S194`). Smuggle Meridian's substation ciphers straight into the Sump Barons' hands. Reward: ₽20000, Choice Specs; +4 pts.
- **Ruin Contract: Snuff the Dusk Lanterns** (`RUIN_CT_MOTH_ASH`, The Quiet Way · Rec. Lv 87). Ash Broker, Gloaming Shadow Arch (Act V Ruin) (440). Unlock: Full Act V Ruin Route (`S193`). Snuff the ward-lanterns protecting Gloaming's perimeter so Bleed floods the canopy. Reward: ₽22000, Choice Scarf, Silver Powder; +5 pts.
- **Ruin Contract: The Forged Sea-Chart** (`RUIN_CT_FORGED_DISPATCH`, The Trial by Flames · Rec. Lv 90). Smuggler Captain, Wyrmrest Wall Cistern (Act V Ruin) (460). Unlock: Full Act V Ruin Route (`S193`). Plant falsified Isenmar fleet counts in Ashkaar's war tent to guarantee total Dry Tide collision. Reward: ₽25000, Choice Band, Dragon Gem; +5 pts.
- **Ruin Post-Game: The Unimprinted Remnant** (`RUIN_CT_VEIL_REMNANT`, The Hall of Petitions · Rec. Lv 100). Your Reflection, Upper Crownhaven Cracked Mirror (Ruin Post-Game) (483). Unlock: S160 POSTGAME and S265 PG_RUIN_WORLD. With Arceus's Ring shattered, something colorless still waits inside Crownhaven's cracked mirror. Reward: ₽50000, Master Ball, Ability Patch ×2; +6 pts.

**Ruin Post-Game Superboss — Your Shadow Reflection (`REFLECTION|???|96`, Map 483 Cracked Mirror, `:PRISM_ARENA` + Inverse → Distorted Giratina on `:INVERSE`):**
*(Replaces the sealed `PG_ARCEUS` on `S265 RUIN_WORLD` saves! Rewards **Master Ball**, **Ability Patch ×2**, and **₽50,000**!)*

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Zoroark | 98 | Focus Sash | Illusion | Night Daze, Flamethrower, Focus Blast, Nasty Plot |
| Aegislash | 99 | Weakness Policy | Stance Change | King's Shield, Shadow Ball, Flash Cannon, Sacred Sword |
| Dragapult | 99 | Choice Scarf | Infiltrator | Dragon Darts, Phantom Force, U-turn, Flamethrower |
| Kingambit | 99 | Black Glasses | Supreme Overlord | Kowtow Cleave, Sucker Punch, Iron Head, Swords Dance |
| Hydreigon | 100 | Choice Specs | Levitate | Draco Meteor, Dark Pulse, Earth Power, Flash Cannon |
| Lucario | 100 | Lucarionite | Inner Focus | Close Combat, Meteor Mash, Bullet Punch, Swords Dance |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Zoroark 99 @Focus Sash, Aegislash 100 @Weakness Policy, Dragapult 100 @Choice Scarf, Kingambit 100 @Black Glasses, Hydreigon 100 @Choice Specs, Lucario 100 @Lucarionite
- **Casual:** Zoroark 96 @Focus Sash, Aegislash 97 @Weakness Policy, Dragapult 97 @Choice Scarf, Kingambit 97 @Black Glasses, Hydreigon 98 @Choice Specs, Lucario 98 @Lucarionite

### The two Ruin Endings & both Ruin-only Game Overs

- **`END_UNMAKING` — *The Unmaking (Zero Light)* (`:ruin_walk == :me`):** You refuse even Aurelius's gilded throne, shattering all eighteen Plates into colorless silence. Sets `S265 RUIN_WORLD` (Spire, Gauntlet, Distortion, and `RUIN_CT_VEIL_REMNANT`; `PG_ARCEUS` permanently sealed).
- **`END_REFLECTION` — *The One Who Came Back (The Gilded Throne)* (`:ruin_walk == :reflection`):** You take Aurelius's hand and step out wearing Velmora's unbreakable gold. Sets `S265 RUIN_WORLD` with the same Ruin Post-Game suite.
- **Ruin-Only Game Overs (`:ruin_exempt => true` — NOT needed for the 23-GO Ledger unlock):**
  - ☠ **`GO_R_WELCOME_BEHIND` ("Welcome, Behind"):** Accept Archseer Dask's kindness and agree to stay behind the Glass forever.
  - ☠ **`GO_R_KNEEL` ("Long Live the King"):** Kneel when Gilded King Aurelius commands it in Drowned Aurelia's Sun Court (`Map 826`).

---

# Appendix — All 25 Story Game Overs (`23` Canonical + `2` Ruin-Only)

*Every story Game Over is recorded permanently in your cross-save **Prismfall Ledger** (`Prismfall_Ledger.txt`, `016_Ledger.rb`). The **23 canonical Game Overs** power the two-tier Ruin Route unlock (`8+` incl. `GO_LOOKING_BACK` + `5+` Seeds for Tier 1; `13+` incl. `2+` Act IV GOs for Tier 2; or all `23/23` to bypass Seeds!). The **2 Ruin-only Game Overs** are `:ruin_exempt` bonus entries. Exact titles, Ledger hints and epitaphs verified from `012_Narrative_Data.rb`.*

| # | ID | Title | Ch (Reboot) | How to Trigger (100% Pokémon-World Native) | Ledger Hint (`012_Narrative_Data.rb`) |
|---|---|---|---|---|---|
| 1 | `GO_HOMEWARD` | **Homeward** | Ch0 | Tell Captain Edda *"Yes"* twice to board the last ferry home instead of starting your journey. | *Prologue. Edda asks twice.* |
| 2 | `GO_ORCHARD` | **Two in the Orchard** | Ch1 | Pull Juno through the Orchard Bleed Veil (`515`) by the hand instead of going alone. | *Ch1. Some hands shouldn't be held through a Veil.* |
| 3 | `GO_CURTAIN_CALL` | **Curtain Call** | Ch3 | Accept the Glass-masked host's invitation to stay on stage at Thistledown Manor (`547`) despite the butler mouthing *"RUN"*. | *Ch3. The butler mouths a word.* |
| 4 | `GO_LIVE_WIRE` | **Live Wire** | Ch5 | Grab the live overloaded Zap-Plate pylon with your bare hands in Lumen Spire instead of stepping back when Rook yells. | *Ch5. Rook shouts about hands.* |
| 5 | `GO_SINKFIELD` | **Sinkfield** | Ch7 | Walk onto the live shifting dunes of Sinkfield Flats (`623`) instead of staying on the fossilized bone-walk. | *Ch6. Walk the bones, never the sand.* |
| 6 | `GO_SWEET_TOOTH` | **Sweet Tooth** | Ch8 | Accept the Sweetrot vendor's glowing purple mochi three times in Mirefen's stilt-markets (`220`). | *Ch7. The third offer is the sweetest.* |
| 7 | `GO_LET_THEM_LISTEN` | **Let Them Listen** | Ch9A | Accept the Cinderhorn Hammer's offer to stay and broadcast the last word from the venting Caldera floor. | *Ch8. A Hammer offers you the last word.* |
| 8 | `GO_PULL_THE_NAIL` | **Pull the Nail** | Ch9B | With high Hollow Standing (`>= 3`), accept Rowan's desperate offer to rip the Accord keystone out of Ironreach's shaft. | *Ch9. Only the Hollow's friends are asked.* |
| 9 | `GO_LOYAL` | **Loyal** | Ch10 | In the Bride Grove (`708`), side with the Loyal Three (`:three`) against the Gossamer Ogre. | *Ch10. Side with the heroes of the pageant.* |
| 10 | `GO_WEATHER` | **Weather** | Ch11 | Stand your ground on Lake Rime (`721`) when Primal Kyogre's Thaw surges instead of running for high ground. | *Ch11. When the lake breathes, run.* |
| 11 | `GO_THIN_ICE` | **Thin Ice** | Ch11 | Run back onto the cracking ice shelf of Lake Rime to rescue Anja's dropped ledger after the melt starts. | *Ch11. Ice remembers every weight.* |
| 12 | `GO_FINE_PRINT` | **Read the Fine Print** | Ch12 (Int. III) | Playing as Kestrel during Interlude III, ignore Calla's glance at the drawer and sign Meridian's full sponsorship rider. | *Interlude III. Calla glances at a drawer.* |
| 13 | `GO_LOOKING_BACK` | **Looking Back** ★ | Ch13 | Break Archseer Dask's one rule on the Mirrorwalk (`750`) and turn around when your reflection calls your name. *(Required for Ruin Tiers 1 & 2!)* | *Ch13. Dask's one rule.* |
| 14 | `GO_WILLING` | **Willing** *(Act IV)* | Ch14 | Accept Dr. Quent's offer in Darkglass Mine (`784/785`) to "examine and remove the telemetry device painlessly." | *Ch14. Never, ever let them examine you.* |
| 15 | `GO_ECHO` | **Echo** *(Act IV)* | Ch15 | Choose *"Stay and listen?"* three times while Ines's Cathedral Echo sings in the loft (`390–395`). | *Ch15. Echoes are a door that opens one way.* |
| 16 | `GO_OVERTIME` | **Overtime** *(Act IV)* | Ch16 | Keep copying blueprints in Strade Works' Drafting Vault (`405`) past the shift whistle. | *Ch16. We go when the whistle goes.* |
| 17 | `GO_INTO_THE_LINE` | **Into the Line** *(Act IV)* | Ch17 | On Underveil's Barons' Stair (`425`), break free of Nyx's courier and step directly in front of Meridian's collar-overclocked Bastiodon/Magnezone/Inteleon advance. | *Ch17. Don't make them choose.* |
| 18 | `GO_THE_THRONE` | **The Throne** *(Act IV)* | Ch17 | Ignore Sahar's warning in Drowned Aurelia's Sun Court (`826`) and sit on Gilded King Aurelius's golden throne. | *Ch17. Don't touch anything gold.* |
| 19 | `GO_FAIR_BARGAIN` | **Fair Bargain** | Ch18 | In Gloaming's Lantern-Moth Market (`440`), accept *"the answer to your mother's last question"* without asking the price first. | *Ch18. Ask what it costs before you say yes.* |
| 20 | `GO_STAY_OUT` | **Somebody Else's Story** | Ch18 | After K7 beneath the Great Tree Roots (`443`), answer *Yes* when Kestrel begs you to stay out of Crownhaven. | *Ch18. Do what Kestrel asks.* |
| 21 | `GO_LIARS_PYRE` | **Liar's Pyre** | Ch19 | At Wyrmscar Rift's Draco brazier (`864/865`), answer *"Whatever you want to hear"* and refuse to take it back. | *Ch19. Say true or say nothing.* |
| 22 | `GO_EARLY_CROWN` | **Early Crown** | Ch20 | During the Night of Masques (`486`), let Aurelian Voss place the Sovereign's circlet in your hands early. | *Ch20. Don't let him hand you anything tonight.* |
| 23 | `GO_HIS_HAND` | **His Hand** | Ch21 | Take Voss's outstretched hand during the Ch21 Hijack (`491`) when you did **not** accept his offer in Ch17. | *Ch21. Not chained, not bought.* |
| 24 | `GO_R_WELCOME_BEHIND` | **Welcome, Behind** *(Ruin-only)* | Ruin | Accept Archseer Dask's gentle offer to stay behind the Glass forever (`:ruin_exempt`). | *Ruin. The Archseer's kindness.* |
| 25 | `GO_R_KNEEL` | **Long Live the King** *(Ruin-only)* | Ruin | Kneel to Gilded King Aurelius in Drowned Aurelia's Sun Court (`826`, `:ruin_exempt`). | *Ruin. A king asks you to kneel.* |
