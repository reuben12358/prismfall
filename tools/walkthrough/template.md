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

- **Field:** {{FIELD:109}} (no battles here).
{{ITEMS:109}}
- **Gifts:** Badge Case and (by choice) Fellowship Card from Voss; Old Chowder from the cook (110).
- **Wild Pokémon:** none.

### Side quests

{{QUESTS:0}}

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

- **Field:** {{FIELD:100}}. Interiors: Pokémon Center (101), Mart (102), Tidewatch Station (103), Tidewater Inn (104), Lighthouse 1F & Lamp Room (105/106), Dockmaster's House (107), Quarantine Customs Hall (108).

{{ENC:100}}

{{ITEMS:100}}
- **Gifts:** Old Rod (Odo, pier end) · Bramble Tart (Wenna) · Miracle Seed (Rowan, 103) · Starter & Pokédex (Larch, 103) · Sharp Beak and Charcoal (town errands).
- **Mart (102):** Potions, Poké Balls and Meridian Synthetic Seeds. Activates an unactivated Fellowship Card.

#### Accord Proving Ring (111) — Gym 1

- **Field:** {{FIELD:111}}. Sunlit coastal cedar dojo above Ferrow's Landing.
- **NPCs & Quests:** Dojo Guide, Dojo Pupils Kenji & Maren (Marrowgate Aura lore), Kaito's Sawk & Riolu, Ball Rack, Warden Kaito Ren (`LEADER_KAITO`), and the sunset bond quest **`CB_KAITO_1` (*Stance of the Belt*)**.

#### The Ferrymen's Mile (520)

- **Field:** {{FIELD:520}}. The Hale Bell marks the Strand Road west; Smuggler's Stair behind the toll booth opens with Cut (after Badge 3) to Ferryman's Rest.

{{ENC:520}}

{{ITEMS:520}}
{{TRAINERS:520}}

#### Windfall Row (521)

- **Field:** {{FIELD:521}}. Every orchard tree is a Headbutt tree (tutor: farmhand in the Hale yard).

{{ENC:521}}

{{ITEMS:521}}
{{TRAINERS:521}}

#### The Glassed Orchard (522)

- **Field:** {{FIELD:522}}. No random encounters. Scripted **Glassed Wurmple** (Lv 6) and an optional catchable **Carbink** (Lv 20) in the back row.
- **Puzzle (D1, "the Chime Rows", 2/10, optional):** examine the wind-chime post at (19,22) to hear low, middle, high; walk past the cracked glass trees in order L (6,8) → M (14,12) → H (22,6) to shatter the glass hedge and claim **Bleed Shard #1**.
{{ITEMS:522}}
- **Additional pickup:** Field Notes (Larch on exit). After Badge 1, glass hoofprints trigger *The Orchard Sings* (Galarian Ponyta, Ch2).

#### Hale Farmhouse (523)

- Free heal bed (before `S105`) and chapter-end bed (after `S105`); yard farmhand teaches **Headbutt**.

### Key battles

**J0 — Juno Hale, Wayfarer Sanctuary** (`RIVAL_JUNO` v0; `can_lose: true`, no field — friendly Lv 5 first battle with her own ace pre-evo, **no starter pick**!)

{{TEAM:RIVAL_JUNO|Juno|0}}

*Tip:* Your Lv 5 starter vs. Juno's Lv 5 **Bounsweet ("Sweetpea")**. Win or lose, Juno heals you back to full right before Kestrel drops from the hayloft.

**K1 — Kestrel Vane, outside Tidewatch Station** (`RIVAL_KESTREL` v10–12; `can_lose: true`, no field; **Novae-1 style Lv 20 6v6 check — enter & win 6v6 to arm the Secret K5 Gauntlet!**)

{{TEAM:RIVAL_KESTREL|Kestrel|10}}

*Tip:* Kestrel fields a serious **Level 18–20 team of six** (`Corvisquire, Mightyena, Sandile, Honedge, Kirlia` + Stage-1 Counter-Starter Lv 20). Tell him to wait, catch and train a full party of 6 up to **Cap 20**, and return to lock in the **K1 6v6 Snapshot (`SW_K1_WON_6V6`)** for Act V's Secret Dual-Timeline Gauntlet (Normal & Ruin)!

**Gym 1 — Warden Kaito Ren** (Fighting, `:COLOSSEUM`, Singles, **Cap 20**, Map 111)

{{TEAM:LEADER_KAITO|Kaito|0}}

*Field note:* `:COLOSSEUM` boosts Fighting ×1.2 (×1.5 once knockouts build a Frenzy), punches/kicks ×1.2, and throws ×1.5; each KO rallies the crowd (+1 Atk or Sp. Atk for the finisher), while special Psychic attacks are booed (×0.8).
*Tip:* Every teammate is neutral into Grass/Fire/Water starters so your starter shines cleanly. **Flying** and **Fairy** (Pidove, Pikipek, Rookidee, Fletchling, Fidough) tear through Tyrogue, Mankey, Riolu and Combusken; watch **Pawmo**'s Spark against birds. **Ace Sawk (Lv 20, Sturdy)** ALWAYS survives the first lethal hit at 1 HP — watch out for **Counter** on physical attackers! Break Sturdy with chip/Fake Out/entry damage or finish it cleanly with a special move.

### Side quests

{{QUESTS:1}}

- **Captain Edda (the Wingull)** (town errand, after `S102`): return the girl's Wingull from the lighthouse rocks for a **Sharp Beak**.
- **The Lamplighter's Last Round** (town errand): light all six old quay lamps with the Lamplighter's Taper for **Charcoal**.

**Event Pokémon this chapter:**

{{EVENTMONS:1}}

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

- **Field:** {{FIELD:527}}. Shell-gatherers' steps lead down to the tide-pool (*The Tide-Pool Feud*).

{{ENC:527}}

{{ITEMS:527}}
{{TRAINERS:527}}

#### Marram Down (528)

- **Field:** {{FIELD:528}}. Free port charter stone by the stile; buried barge holds the Prompter's Box.

{{ENC:528}}

{{ITEMS:528}}
- **Gifts:** Sand Shovel (prop-mistress, 66,46) · Prompter's Script + Normal Gem (Prompter's Box, 22,59).
{{TRAINERS:528}}

#### Saltmere — Promenade & Market (140), Harbour & Breakwater (146), Old Town (147)

- **Field:** Promenade {{FIELD:140}}; Harbour {{FIELD:146}}; Old Town {{FIELD:147}}. Interiors: Pokémon Center (141), Mart (142), Harbour Office (143), Saltwife's House (144), Lantern Theatre (145), Saltmere Lantern House (148).

{{ENC:140}}

*Promenade (140):*
{{ITEMS:140}}

*Harbour & Breakwater (146):*
{{ITEMS:146}}

- **Gifts:** Saltmere Salt (Sella, 144) · Soothe Bell (*Hound Number Three*) · ₽1,500 (*The Inspector's Text*) · Oran Berry ×2 (J1) · TM10 Work Up & Eevee "Understudy" (Dorian).

#### Pell Playhouse — Lobby (150) and Auditorium (154): Gym 2

- **Field:** {{FIELD:154}}.
{{TRAINERS:154}}

### Key battles

**J1 — Juno Hale, Saltmere Promenade Green** (`:MEADOW`, `can_lose: true`)

{{TEAM:RIVAL_JUNO|Juno|10}}

*Field note:* `:MEADOW` boosts Grass & Bug ×1.2 and her Grassy Terrain pushes toward Flower Garden. *Tip:* Her starter is weak to yours; Fire, Flying, Poison or Bug answers her whole opening trio cleanly.

**The Pageant — Two Hollow Grunts** (Double, `:GRAND_STAGE`, Lantern Theatre 145)

{{TEAM:HOLLOW_GRUNT_M|Grunt|0}}

{{TEAM:HOLLOW_GRUNT_F|Grunt|0}}

**Optional — Vesper and Lyra** (Double, `:GRAND_STAGE`, backstage 145)

- **Vesper:** {{TEAMLINE:OCTAVE_VESPER|Vesper|0}} / **Lyra:** {{TEAMLINE:OCTAVE_SINGER|Lyra|0}}. Win or lose, unlocks the **Eevee Octave** (`CR_OCTAVE`).

**Gym 2 — Warden Dorian Pell** (Normal, `:GRAND_STAGE`, Singles, **Cap 30**)

{{TEAM:LEADER_DORIAN|Dorian|0}}

*Field note:* `:GRAND_STAGE` amplifies Normal ×1.3–1.5 and sound/dance moves ×1.3–1.5 as applause rises (Opening Night → Encore → Standing Ovation); stalling (`Protect`, `Recover`, `Substitute`) drops applause. Talking to Saltmere's named residents fills the house and turns Standing Ovation to *your* favour!
*Tip:* Dorian is now a full **6-Pokémon theatrical boss at Cap 30**! **Smeargle** leads with Spore/Webs — bring a Lum/Chesto Berry or fast taunt/multi-hit breaker. **Zorua (Illusion)** masks itself as another teammate, **Ditto** copies your setup sweepers (don't over-boost before Ditto is gone!), **Kecleon** shifts types, and **Ace Meloetta (Lv 30)** switches between Aria (Normal/Psychic) and Pirouette (Normal/Fighting) via **Relic Song**! Dark, Bug, Ghost (careful of Zorua/Kecleon's Shadow Sneak) and Fighting (now readily caught via Kaito's coastal/Brinecut pool or Mankey/Machop) carry the show.

### Side quests

{{QUESTS:2}}

- **Hound Number Three** (town errand): fetch the actor's Lillipup from the Little Lantern in Old Town (147) for a **Soothe Bell**.
- **The Inspector's Text** (town errand): report on the Meridian customs inspector's notes in Saltmere for **₽1,500**.

**Event Pokémon this chapter:**

{{EVENTMONS:2}}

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

- **Field:** {{FIELD:541}}. Door: Brinewife's Rest (542). Secret: the Drowned Lane at night.

{{ENC:541}}

{{ITEMS:541}}
- **Gifts:** King's Rock (Crabrawler Ring, 45,101).
{{TRAINERS:541}}

#### Brinecut Mine 1F (544) and B1F (545)

- **Field:** {{FIELD:544}}.
- **Puzzle (D4, "points and brine", 3/10):** ride with P1 left to the blind drift → crawl under the chalk X → throw P2 in the points gallery → drop down the rib ledge → throw P1 and ride again to park at the B1F ladder. On B1F, turn the pump wheel while the cart is parked at B to drain the salt lake and claim **Old Amber**.

*1F (544):*
{{ENC:544}}
{{ITEMS:544}}
- **Gift:** TM98 Rock Smash (Salt Miner Ebb, 7,30).
{{TRAINERS:544}}

*B1F (545):*
{{ENC:545}}
{{ITEMS:545}}
{{TRAINERS:545}}

#### The Dyers' Ford (552)

- **Field:** {{FIELD:552}}. Sluice stones at (49,18) red, (51,18) blue, (53,18) yellow.

{{ENC:552}}

{{ITEMS:552}}
{{TRAINERS:552}}

#### Thistledown Lea (540) and Thistledown Manor (546/547)

- **Field:** Lea {{FIELD:540}}; Manor {{FIELD:546}}.
- **Manor Puzzle (D5, "don't turn your back", 3–4/10):** armchairs behind you creep one tile per step. Portrait gallery curtain-call order: **Fool, Laertes, Rosamund, Old King (positions 3, 1, 4, 2)**. Dining room: lure both chairs onto the trapdoors, then pull the cord. Scene lines: *"I will remember you."* · *"...much, methinks."* · *"Alas, poor Yamask. I knew him."*

*Thistledown Lea (540):*
{{ENC:540}}
{{ITEMS:540}}
{{TRAINERS:540}}

*Thistledown Manor (546) & Attic (547):*
{{ENC:546}}
{{ITEMS:546}}
{{ITEMS:547}}
- **Gifts:** Spell Tag & Sinistea Lv 14 (Lady Thistledown on bowing out).
{{TRAINERS:547}}

#### Gossamer Wood (524) and Briarwick (120–126)

- **Field:** {{FIELD:524}}. Briarwick interiors: PC (121), Mart (122), Weavers' Guildhall (123), Treetop House (124), Cutter's House (125), Briarwick Lantern House (126).

*Gossamer Wood (524):*
{{ENC:524}}
{{ITEMS:524}}
{{TRAINERS:524}}

*Briarwick (120):*
{{ITEMS:120}}
- **Gifts:** Bark Mask (Thistle) · Dusk Petal (shrine, post-badge) · Silk Scarf (*Sixteen Sleeves*) · Ledger Key & Big Root (*The Locked Ledger*) · Mother Loom's Shuttle (Tamsin) · HM01 Cut (Cutter, 125).

#### Loomhouse Gym (130, 131, 132, 134)

- **Field:** {{FIELD:131}}.
{{ITEMS:130}}
{{ITEMS:132}}
- **Granny's Knot (134):** chest holds **Telluric Seed ×2** and **Silk Scarf**.
- **Gym Trainers:**
{{TRLIST:130,131,132,134}}

#### Gossamer Deepwood (525) and Cocoonfall Hollow (548)

- **Deepwood Puzzle (D2, 2/10):** touch post **α** (25,7) then **β** (33,9) to flip cocoons 1 & 3 and open the island (Silver Powder + TM19).
- **Cocoonfall Hollow Puzzle (D3, 2/10):** bridges a (TM81 house) and b (Bleed Shard house) start taut — loot both first, then pull an anchor to tighten bridge c to the Matriarch's nest.

*Gossamer Deepwood (525):*
{{ENC:525}}
{{ITEMS:525}}
- **Gifts:** Silver Powder & Bright Powder (Shelly, 15,26); glassed Masquerain (Lv 14) at the dew-pond.
{{TRAINERS:525}}

*Cocoonfall Hollow (548):*
{{ENC:548}}
{{ITEMS:548}}

### Key battles

**Pallbearer Thistle** (`HOLLOW_THISTLE`, Briarwick pylon at night, `:SILKWOOD`, can't flee)

{{TEAM:HOLLOW_THISTLE|Thistle|0}}

*Tip:* `:SILKWOOD` boosts Bug ×1.5, Grass ×1.2 and Fire ×1.2. Flying and Fire slice straight through Dustox, Foongus and Phantump.

**Gym 3 — Warden Tamsin Loom** (Bug, `:SILKWOOD`, **Double Battle**, **Cap 35**)

{{TEAM:LEADER_TAMSIN|Tamsin|0}}

*Field note:* `:SILKWOOD` boosts Bug ×1.5, Grass ×1.2 and Fire ×1.2; Electroweb is ×1.5 and never misses, and Surskit's **Rain Dance** makes Electric attacks ride the wet silk for extra punch. Three Fire moves burn Silkwood into Wildfire (which rain douses).
*Tip:* Focus down **Joltik** first before it spams sure-hit Electroweb, and watch **Dwebble**'s Rock moves against Fire/Flying partners. **Ribombee** adds fast Fairy/Bug pressure alongside **Swadloon "Bobbin"** (`@Telluric Seed`). Rock and Fire spread moves (`Rock Slide`, `Flame Burst`, `Heat Wave`, `Incinerate`) clean house.

**Boss — The Glass Matriarch** (Galvantula, multi-bar, `:BLEED`, Cocoonfall Hollow 548)

- **Standard:** Lv 20, 2 bars (`Electroweb / Bug Bite / String Shot / Screech`); **Hard:** Lv 22, 3 bars (`Bug Buzz / Sticky Web / Thunder Wave`); **Casual:** Lv 18, 2 bars.
- **Bar Break:** raises Defense +1 and shifts `:BLEED` into `:SILKWOOD` for 3 rounds (sure-hit ×1.5 Electroweb). Pivot to a Ground type or Fire/Rock wall across those three turns.

**Optional Cameo — Shelly (Reborn)** (`FESTIVAL_SHELLY` v1, **Double Battle**, `:SILKWOOD`, Gossamer Deepwood dew-pond, `S181`)

{{TEAM:FESTIVAL_SHELLY|Shelly|1}}

*Tip:* Rock spread moves punish Masquerain, Larvesta and Scyther together (Larvesta resists Fire, so Rock is cleaner).

### Side quests

{{QUESTS:3}}

- **Sixteen Sleeves** (town errand): bring three Tiny Mushrooms for a **Silk Scarf**.
- **The Locked Ledger** (town errand, Hett): find the Ledger Key on Mother Loom's first loom in Gym Lobby 130 (6,7) for **₽2,000** and **Big Root** (opens extra lines in Tamsin's confession).
- **The Eevee Octave (Singer 1/8 — Lyra, `EL_OCTAVE_MOSS`):** duel in Gossamer Wood: {{TEAMLINE:OCTAVE_SINGER|Lyra|50}}.

**Event Pokémon this chapter:**

{{EVENTMONS:3}}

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

*Spinners' Rise (566):* {{FIELD:566}}
{{ENC:566}}
{{ITEMS:566}}

*Frostwick Pass (577):* {{FIELD:577}}
{{ENC:577}}
{{ITEMS:577}}
{{TRAINERS:577}}

*Frostwick (570) & Rime-silk Loft (574):* {{FIELD:570}}
{{ENC:570}}
{{ITEMS:570}}
{{ITEMS:574}}

*Frostflat Causeway (560) & The Rehearsal (568):*
{{ENC:560}}
{{ITEMS:560}}
{{TRAINERS:560}}

{{ENC:568}}
{{ITEMS:568}}

*Rimewood Path (578) & Wolfsrime (579):*
{{ENC:578}}
{{ITEMS:578}}
{{TRAINERS:578}}

{{ENC:579}}
{{ITEMS:579}}

*The Rimewood (562) & Rimewood Glade (563):*
{{ENC:562}}
{{ITEMS:562}}
{{TRAINERS:562}}

{{ENC:563}}
{{ITEMS:563}}
{{TRAINERS:563}}

*Gullcry Cliffs (561) & Gullcry Caves 1F (564) / B1F (565):*
{{ENC:561}}
{{ITEMS:561}}
{{TRAINERS:561}}

{{ENC:564}}
{{ITEMS:564}}
{{TRAINERS:564}}

{{AREADETAILS:565}}

*Ebbmouth (160), Mill Quay (167) & Reyes Cellar (166):* {{FIELD:160}}
{{ENC:160}}
{{ITEMS:160}}
{{ITEMS:167}}
{{AREADETAILS:166}}

### Key battles

**K2 — Kestrel Vane, Gullcry Cliffs** (`:MOUNTAIN`)

{{TEAM:RIVAL_KESTREL|Kestrel|20}}

*Tip:* `:MOUNTAIN` boosts Rock ×1.5 and Flying ×1.2. **Honedge "Morwen"** (No Guard) is immune to Normal/Fighting — answer it with Fire, Ground, Ghost or Dark, and don't let **Sandile** snowball Moxie.

**Teo Reyes** (`HOLLOW_TEO`, Ebbmouth Guild Mill race, `:WATER_SURFACE`, can't flee)

{{TEAM:HOLLOW_TEO|Teo|0}}

*Tip:* `:WATER_SURFACE` activates **Swift Swim** automatically for Arrokuda and Chewtle and boosts Water ×1.5. Bring Grass or Electric (careful of Carvanha's Rough Skin on contact).

**Gym 4 — Warden Marisol Reyes** (Water, `:WATER_SURFACE`, Singles, **Cap 40**)

{{TEAM:LEADER_MARISOL|Marisol|0}}

*Field note:* `:WATER_SURFACE` boosts Water ×1.5, boosts Electric ×1.5 against **grounded** targets (Pelipper and Gyarados are airborne, dodging the field bonus, while Chinchou's Volt Absorb heals off Electric!), halves Fire (×0.5), and makes Ground moves and entry hazards fail.
*Tip:* Grass types (`Lilligant`, `Roserade`, `Gogoat`, `Eldegoss`, Grass starters) hit every water threat cleanly; pack Rock or Electric coverage for Pelipper and **Ace Gyarados (Lv 40, Intimidate)** (careful of `Whirlpool` trapping on Water Surface!).

### Side quests

{{QUESTS:4}}

- **The Eevee Octave (Singer 2/8 — Aria, `IS_OCTAVE_DROWNED_NOTE`):** duel at Mill Quay wheel: {{TEAMLINE:OCTAVE_SINGER|Aria|50}}.

**Event Pokémon this chapter:**

{{EVENTMONS:4}}

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring, Badge 15):**

{{STONES:4}}

### Gym 4 — Tidelock Gym (Marisol Reyes)

- **Puzzle (4/10, "the trim"):** Raising the water drifts the raft inland (east) until a wall or shut gate stops it; lowering winds the raft back to berth (never soft-locks!).
  - *Lock Hall (170):* shut gate (14,13) → turn wheel (3,13) to align the raft to the Basin door.
  - *The Basins (171/172/173, 6-move solution from Low):* turn **E** (to Mid) → cross to west pier & **shut gate** → turn **E** (to High: parks at island) → turn **W** (to Mid) → cross to island & turn **C** (to High) → ride **the Race** (14,9) north to Warden's Pool (174). *(Optional: raise twice with gate open to grab Net Ball on east pier at Low.)*
  - *Mastery — Overflow Culvert (175, built!):* enter east pier grate at Mid water behind Rock Smash boulder. Two rafts + seaward snag post: **flush east → raise snag → flush west** → cross raft A to chest (**Elemental Seed ×2** + **Mystic Water**).
- **Gym Trainers:**
{{TRLIST:170,171,172,173,174,175}}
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

{{AREAS:580,592,590,581,595,594,593,582,584,585,588,180,181,185,186,951,952,608}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:580,592,590,581,595,594,593,582,584,585,588,180,181,185,186,951,952,608}}

### Key battles

- **Meridian Spire Tag Clash (`186`):** You + Juno vs Thistle and a Pallbearer on `:NEON_GRID`.
- **Boss — Overcharged Electivire (`952`):** `:NEON_GRID` → `:BLEED` on bar break. Ground types negate Electric STAB on turn 1; watch for Fighting/Ice coverage once `:BLEED` kicks in.
- **Interlude I — Bleed-Touched Haunter (`105/106`):** Controlled as Kestrel on the lighthouse stairs (uncatchable).

### Side quests

{{QUESTS:5}}

- **The Eevee Octave (Singer 3/8 — Cadence, `ZE_OCTAVE_OFF_BEAT`):** duel at Lowlight steps: {{TEAMLINE:OCTAVE_SINGER|Cadence|50}}.

**Event Pokémon this chapter:**

{{EVENTMONS:5}}

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

{{STONES:5}}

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

{{AREAS:180,181,182,608,190,191,192,193,950}}

**Compiled map pickups & gym/area trainers:**

{{AREADETAILS:180,181,182,608,190,191,192,193,950}}

### Key battles

**Gym 5 — Warden Rook Calder** (Electric, `:NEON_GRID`, Singles, **Cap 44**)

{{TEAM:LEADER_ROOK|Rook|0}}

*Field note:* `:NEON_GRID` boosts Electric ×1.5 and Steel ×1.2, turns conductive moves (`Flash Cannon`, `Surf`, `Muddy Water`) into dual Electric hits, and prevents sleep. **Ground moves short out the grid** into blackout (while `Charge` reboots it).
*Tip:* Ground types (`Excadrill`, `Krokorok`, `Dugtrio`, `Quagsire`, `Gastrodon`, `Swampert`/`Torterra`) dismantle Luxio, Electabuzz, Toxtricity and Pawmot — just bring a Grass, Dark or Ghost answer for **Ace Rotom "Camera" (Lv 44, Levitate)** so its immunity to Ground and `Hydro Pump`/`Hex` coverage don't reverse-sweep you!

### Side quests

{{QUESTS:6}}

**Event Pokémon this chapter:**

{{EVENTMONS:6}}

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

{{STONES:6}}

### Gym 5 — Lumen Circuit Gym (Rook Calder)

- **Puzzle (5/10, "route the power, never the alarm"):** Rotate conduit nodes so current reaches the exit lamps without triggering Rook's camera alarm.
  - *Switchroom (190):* turn node 1 and node 3 once.
  - *Breadboard Hall (191):* avoid the middle-row alarm trap; bend north at the generator: **node (1,0) +1, node (2,0) +1, node (0,1) +2** (4 clicks). *(Optional side door to Edit Bay 950: node (0,1) +1, node (1,2) +1.)*
  - *Live Wire Hall (192):* Rook's **Rotom drone** acts as a portable bridge, and latching relays remember their open state. Turn **a ×1, b ×2** → dock drone at **g1** (latch L1 opens) → recall drone → walk east and set **c → 3, d → 1, e → 3** → walk back and dock drone again (L2 opens) → recall drone and walk through to The Core (193).
- **Gym Trainers:**
{{TRLIST:190,191,192,193,950}}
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

{{AREAS:612,602,603,600,610,604,605,601,613,606,200,209,620,624,625,628}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:612,602,603,600,610,604,605,601,613,606,200,209,620,624,625,628}}

### Key battles

**Gym 6 — Warden Sahar Ostrand** (Ground, `:DESERT`, Singles, **Cap 48**)

{{TEAM:LEADER_SAHAR|Sahar|0}}

*Field note:* `:DESERT` boosts Ground & Fire ×1.2, weakens Water (×0.8) and Ice (×0.75), activates sand abilities automatically, and lets Ground types burrow (special attacks deal ×0.67). Rain or three Water moves flip it into a **Superbloom**!
*Tip:* Bring **physical** Grass and Water attackers (`Tsareena`, `Floatzel`, `Gyarados`, `Breloom`, `Golisopod`, `Rillaboom`) to bypass the special-damage burrow penalty. **Hippopotas** sets hazards & sand, **Dugtrio** holds Focus Sash, **Excadrill** hits like a truck under Sand Rush, and **Ace Claydol "Effigy" (Lv 48)** floats above Ground moves.

**K3 — Kestrel Vane, Ossuary Skull Gate** (`:DESERT`)

{{TEAM:RIVAL_KESTREL|Kestrel|30}}

*Tip:* **Scyther** and **Doublade "Morwen"** carry Eviolite, while **Krokorok** snowballs Moxie. Fire and Flying (careful of Rock moves) or strong Fighting/Water coverage shut him down cleanly.

### Side quests

{{QUESTS:7}}

- **The Eevee Octave (Singer 4/8 — Sona, `OS_OCTAVE_NOON_BELL`):** duel at Temple of the Noon Sun (606): {{TEAMLINE:OCTAVE_SINGER|Sona|50}}.

**Event Pokémon this chapter:**

{{EVENTMONS:7}}

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

{{STONES:7}}

### Gym 6 — The Dig (Sahar Ostrand)

- **Puzzle (5/10, "sun hardens, shade sinks"):** Sunlit sand lanes bake into solid crust; shaded lanes drop you to the Under-Dig below (same tile). Falling is intentional!
  - **Verified Solution:** walk lane **a** to T1 → step onto soft lane **c**, drop to Under-Dig, take ladder **(23,12)** up to T2 → turn mirror **M2 twice** (lane c is now crust!) → step onto soft lane **b**, drop, take ladder **(11,20)** up to T0 → walk lane **a** to T1, then sunlit lane **c** to T3 and the arena stairs.
  - *Mastery (Mural Gallery 215, Rock Smash):* rub the mural Sahar sealed.
- **Gym Trainers:**
{{TRLIST:210,211,212,213,215}}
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

{{AREAS:632,621,630,634,633,220,644,645,648,230,231,232,233,234}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:632,621,630,634,633,220,644,645,648,230,231,232,233,234}}

### Key battles

**J2 — Juno Hale, Mirefen Stilt-Walk** (`:CORROSIVE_MIRE`)

{{TEAM:RIVAL_JUNO|Juno|20}}

*Field note:* `:CORROSIVE_MIRE` adds Poison typing to Grass moves and lets Poison hit Steel super effectively, though Juno's Whimsicott may cleanse the mire with `Misty Terrain`. Fire and Flying answer her cleanly.

**Brother Wick** (`HOLLOW_WICK`, Weeping Fen, if not talked down)

{{TEAM:HOLLOW_WICK|Wick|0}}

**Optional — Riot Punk Zara (Original Nadir Muralist, Mirefen Stilt-Walks `220`)**

{{TEAM:PUNK_ZARA|Zara|0}}

**Gym 7 — Warden Dr. Corvin Mott** (Poison, `:CORROSIVE_MIRE`, **Double Battle**, **Cap 52**)

{{TEAM:LEADER_CORVIN|Corvin|0}}

*Field note:* `:CORROSIVE_MIRE` boosts Poison ×1.5 (secondary effects ×1.5 likely), **Poison hits Steel super effectively**, and Grass/mud moves gain Poison typing. **`Misty Terrain` or `Purify` cleanses the mire into `:WATER_SURFACE`!**
*Tip:* Do NOT rely on Steel types to wall him here — bring **Ground** and **Psychic** spread attackers (`Earthquake`, `Bulldoze`, `Psychic`, `Expanding Force`), watch **Crobat**'s `Tailwind`, **Salazzle**'s speed, and **Ace Toxapex "Ward" (Lv 52, Merciless)** punishing poisoned targets with guaranteed crits (`Baneful Bunker`, `Venoshock`). Cleansing the field with `Misty Terrain` guts half his toolkit immediately.

### Side quests

{{QUESTS:8}}

- **The Eevee Octave (Singer 5/8 — Noct, `NA_OCTAVE_LAMPS_OUT`):** duel on the Mirefen marsh at night: {{TEAMLINE:OCTAVE_SINGER|Noct|50}}.

**Event Pokémon this chapter:**

{{EVENTMONS:8}}

### Gym 7 — Mirefen Infirmary Arena (Corvin Mott)

- **Puzzle (5/10, "dose makes the cure"):** Balance corrosive vats with neutralising tincture valves (too little stays lethal, too much crystallises) across the dispensary rooms (230–232) to unlock the Conservatory Floor (233).
- **Gym Trainers:**
{{TRLIST:230,231,232,233,234}}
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

{{AREAS:640,641,650,658,652,240,244,248,664,665,666,660,661,662,670,672,673,260,263,264,265}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:640,641,650,658,652,240,244,248,664,665,666,660,661,662,670,672,673,260,263,264,265}}

### Key battles

**Dr. Percival Quent** (`MERIDIAN_QUENT` v0, Cindervault Tap Chamber, `:VOLCANIC`)

{{TEAM:MERIDIAN_QUENT|Percival|0}}

*Field note:* His Bronzong's Damp Rock Rain Dance acts as "the dampers", quenching `:VOLCANIC` into `:ASHEN_WASTE` (Cinderglass).

**Gym 8 — Warden Brann Holloway** (Fire, `:VOLCANIC`, Singles, **Cap 56**)

{{TEAM:LEADER_BRANN|Brann|0}}

*Field note:* `:VOLCANIC` boosts Fire ×1.5, weakens Ice ×0.5, superheats Rock moves, and lets quakes prime an end-of-round eruption. **Mega Camerupt** (your first NPC Mega Evolution!) primes the volcano when it Mega Evolves. Two big Water/Ice hits, Rain, or Sand quench the floor into **Cinderglass (`:ASHEN_WASTE`)**, where Coalossal "Anvil" still thrives!
*Tip:* Bring Water and Ground (`Surf`, `Scald`, `Earth Power`, `Earthquake`), quench the volcano early so Torkoal/Arcanine/Ceruledge lose their ×1.5 Fire nuke, and don't let **Ace Coalossal (Lv 56)** trigger Steam Engine or Weakness Policy recklessly.

**K4 — Kestrel Vane, Ironreach Open Final** (`:COLOSSEUM`)

{{TEAM:RIVAL_KESTREL|Kestrel|40}}

*Tip:* Don't feed `:COLOSSEUM` knockouts early to **Staraptor** or **Krookodile**; Fire answers **Scizor** and Eviolite **Doublade** cleanly.

**Sable & Hammer Captain Brisk** (Tag Battle with Kestrel, `:COLOSSEUM`)

- **Sable:** {{TEAMLINE:HOLLOW_SABLE|Sable|0}} (chase battle uses {{TEAMLINE:HOLLOW_SABLE|Sable|1}})
- **Brisk:** {{TEAMLINE:HOLLOW_ADMIN|Brisk|0}}

**The Mourner (Rowan Ashby)** (`HOLLOW_MOURNER`, Ironreach Reliquary 264, `:COLOSSEUM` → `:BLEED`)

{{TEAM:HOLLOW_MOURNER|Mourner|0}}

*Boss note:* Ace **Trevenant "Glasswood"** (`MOURNER_TREVENANT`) is a **2-bar boss** (Hard: 3 bars) that cures status, clears stat drops, raises Defense and roots itself (`Ingrain`) on every break. Fire, Flying, Ice, Ghost and Dark break through its defensive stall.

**Optional Cameo — Garret (Desolation)** (`FESTIVAL_GARRET` v1, Ironreach shafts 263, `:COLOSSEUM`, `NA_GARRET`, `S183`)

{{TEAM:FESTIVAL_GARRET|Garret|1}}

### Side quests

{{QUESTS:9}}

- **The Eevee Octave (Singer 6/8 — Forte, `AS_OCTAVE_TOO_LOUD`):** duel at Cindervault Crucible (240): {{TEAMLINE:OCTAVE_SINGER|Forte|50}}.

**Event Pokémon this chapter:**

{{EVENTMONS:9}}

### Gym 8 — Cindervault Foundry (Brann Holloway)

- **Puzzle (6/10, "pour, then quench"):** Pour crucibles into empty trenches (making molten channels); quench once to forge an iron bridge; unquenched molten channels drain into the mould downstairs when you take the slag chute!
  - **Verified Solution:** pour **K3 → X1, K1 → X2, K2 → X3** (aim spouts first) → **quench X2 only** → take chute **C1** (X1 and X3 drain downstairs as iron bridges M1 and M3) → below, cross **M1** → ladder **H** back up to mid1 → cross iron **X2** → mid2 → chute **C2** → below, cross **M3** → ladder up to north band and Brann's forge!
- **Gym Trainers:**
{{TRLIST:250,251,252,253,254}}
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

{{AREAS:692,680,690,681,693,684,685,688,698,699,280,294,296,682,708}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:692,680,690,681,693,684,685,688,698,699,280,294,296,682,708}}

### Key battles

**Boss — The Loyal Three** (`LOYAL_THREE_OKIDOGI` Lv 60, `LOYAL_THREE_MUNKIDORI` Lv 61, `LOYAL_THREE_FEZANDIPITI` Lv 62; multi-bar sequence on `:BLEED`, uncatchable; Ogerpon partners with you if `:ch10_ogre == :ogre`). Bring Ground, Psychic and Steel coverage.

**Gym 9 — Warden Juno Hale (`J3`)** (Grass, `:FLOWER_GARDEN`, Singles, **Cap 60**, `LEADER_JUNO` v30–32)

{{TEAM:LEADER_JUNO|Juno|30}}

*Field note:* `:FLOWER_GARDEN` starts at **Stage 1 + the number of hedges left standing in your gym puzzle** (max 5: Grass ×1.1 → ×2.0, Bug & Fire scale up too!). Whimsicott's Telluric Seed and Grassy Terrain push growth higher.
*Tip:* Keep your gym puzzle hedge count at **0** (clean solution below!), trim the garden with Fire, blades, Ice or Acid (Acid resets to Stage 1), or ignite Stage 5 with Fire ×2 into Wildfire. Fire, Flying and Poison melt through Whimsicott, Lilligant and **Ace Tsareena "Sweetpea" (Lv 60)** — just cover her swapped starter!

### Side quests

{{QUESTS:10}}

**Event Pokémon this chapter:**

{{EVENTMONS:10}}

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

{{STONES:10}}

### Gym 9 — Heartgarden Gym (Juno Hale)

- **Puzzle (7/10, "water spreads"):** Watering a plot advances it **and its neighbours** by 1 stage (mod 4: bare → sprout → **vine bridge** → **hedge** → bare). Every hedge left standing in 291 & 292 adds +1 starting `:FLOWER_GARDEN` stage against Juno!
  - *290 Gate:* water the single plot once.
  - *291 Hedge Garden (need P1, P3, P5 as bridges):* **Clean (0 hedges, 5 waterings):** P4 ×1, P5 ×2, P6 ×2. *(Cheapest 2 waterings: P2 ×1, P6 ×1 leaves 1 hedge.)*
  - *292 Glasshouse (need J, A2, A3, B2, B3 as bridges):* **Clean (0 hedges, 8 waterings):** J ×2, A1 ×2, A3 ×1, B3 ×2, B4 ×1. *(Fewest 7 waterings: A1 ×2, A3, B1, B3, B4 ×2 leaves 2 hedges.)*
  - *Mastery — Bride Bower (297):* **P2 ×2, P3 ×3, P5 ×1** for **Telluric Seed ×2**, **Miracle Seed** and a pressed Bride Tree petal.
- **Gym Trainers:**
{{TRLIST:290,291,292,293,294}}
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

{{AREAS:700,701,710,703,704,705,712,300,308,318,723,720,721,730,728}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:700,701,710,703,704,705,712,300,308,318,723,720,721,730,728}}

### Key battles

**Boss — Kyogre (`KYOGRE_ISENMAR`, Lake Rime, `:FROZEN_LAKE`, uncatchable)**

- Lv 78 boss scaling (Casual 2 bars / Standard & Hard 3 bars). **Break 1:** cracks `:FROZEN_LAKE → :WATER_SURFACE`, learns Water Spout, Sp. Atk +1. **Break 2:** Primal Reversion (`Primordial Sea` nullifies Fire!), Origin Pulse. Last bar calms cleanly on Harmony Resonance. *Tip:* Electric and Grass carry the fight cleanly.

**Gym 10 — Warden Anja Sorrel** (Ice, `:FROZEN_LAKE`, Singles, **Cap 64**)

{{TEAM:LEADER_ANJA|Anja|0}}

*Field note:* `:FROZEN_LAKE` boosts Ice ×1.5, freezes Rock moves into dual-Ice boulders, boosts skater Speed, and cracks into `:WATER_SURFACE` after 3 Fire/quake hits (or 3 turns of sun). **Mega Glalie** resets the crack counter once when it Mega Evolves!
*Tip:* Hold your third Fire/Earthquake/Body Press hit until *after* Glalie Mega Evolves so the lake shatters cleanly. Watch out for **Cloyster** (`White Herb Shell Smash`) and **Ace Mamoswine (Lv 64, Elemental Seed +2 Speed)**! Fighting, Steel and Fire dominate once Alolan Ninetales's screens are cleared.

### Side quests

{{QUESTS:11}}

- **The Doctor's Cell (`:sq_doctors_cell`, Ch11–13, `S174`):** Free Corvin Mott from the Directorate barge on Lake Sallow (`CORVIN_FREED`, `HOLLOW+1`).

**Event Pokémon this chapter:**

{{EVENTMONS:11}}

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

{{STONES:11}}

### Gym 10 — Lake Hall (Anja Sorrel)

- **Puzzle (7/10, "ice remembers weight"):** Cracked tiles hold once and break on the second pass (dropping you to **Under-Ice Grotto 316**). Talk to Liv to reset cracks.
  - *310 Boathouse:* slide across (optional Pearl on cracked side line).
  - *311 Ice Hall (17 slides):* `U R U L U L D L D R U L D R U R U`.
  - *312 Crackwalk (16 actions, plug cracks with blocks):* `U L U R D [push R] L D R U [push U] U L U R U`.
  - *Mastery — The Sounding (315, 33 actions):* `U R U R D L [L] D L [L] L U [U] L D R U [U] [L] U L D R U R [R] D R D R U L U` for **Elemental Seed ×2** and **Never-Melt Ice**.
- **Gym Trainers:**
{{TRLIST:310,311,312,313,315,316}}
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

{{AREAS:732,724,725,726,320,325,744,745,746}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:732,724,725,726,320,325,744,745,746}}

### Key battles

**Gym 11 — Warden Odessa Gale** (Flying, `:STORMFRONT`, **Double Battle**, **Cap 68**)

{{TEAM:LEADER_ODESSA|Odessa|0}}

*Field note:* `:STORMFRONT` boosts Electric ×1.3, Flying ×1.2 and wind moves ×1.2 (making Hurricane & Thunder never miss), extends Tailwind by 2 turns, and blows away entry hazards. Two Sunny Days turn it into `:RAINBOW`.
*Tip:* Electric and Rock (Smack Down is ×2!) crush Pelipper, **Mega Pidgeot "Post"** (`No Guard Hurricane`), Noivern and Oricorio. Pack Fire or Electric for **Ace Corviknight (Lv 68, Leftovers)** and watch out for **Kilowattrel**'s sure-hit Thunder!

**Director Helene Marchetti** (`MERIDIAN_MARCHETTI` v0, Skyreach catwalks, `:STORMFRONT`)

{{TEAM:MERIDIAN_MARCHETTI|Helene|0}}

*Tip:* Ground handles **Mega Manectric** and **Arcanine**; Electric/Fire cover **Corviknight**.

**K5 — Kestrel Vane, Dead-Letter Archive** (`:STORMFRONT`)

{{TEAM:RIVAL_KESTREL|Kestrel|50}}

---

### Side quests

{{QUESTS:12}}

**Event Pokémon this chapter:**

{{EVENTMONS:12}}

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

{{STONES:12}}

### Gym 11 — Gale Post Gym (Odessa Gale)

- **Puzzle (8/10, "the wind doesn't care"):** Gust lanes carry you end-to-end with the wind; every weather vane flips **two** lanes.
  - *330 Hangar:* ride lane, flip vane, ride back.
  - *331 Gust Deck (14 actions; V1 on P0, V2 on P3, V3 on P2):* `V1, L5, V3, L5, L1, L6, V2, L6, L2, L5, V1, L1, L6, L4`.
  - *332 Mail Chute:* send sack 1 east into pigeonhole A → turn north vane south and stack sack 2 short of north wall → ride north lane to C and push sack 3 into C → re-aim and send sack 2 into B.
  - *Mastery — Dead-Letter Archive (334):* route five dead letters to their kingdoms (leave Morwen's letter to `"I."` in the carousel) for **Elemental Seed ×2**, **Sharp Beak**, and the undelivered letter.
- **Gym Trainers:**
{{TRLIST:330,331,332,333,334}}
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

{{AREAS:740,741,750,756,752,753,742,743,755,340,345,748}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:740,741,750,756,752,753,742,743,755,340,345,748}}

### Key battles

**Gym 12 — Warden Ilsa Marr** (Psychic, `:MINDSCAPE`, Singles, **Cap 72**)

{{TEAM:LEADER_ILSA|Ilsa|0}}

*Field note:* `:MINDSCAPE` boosts Psychic ×1.5 and Dark/Ghost ×1.2, extends Trick Room/Wonder Room/Magic Room, and wakes sleepers fast. Dark attacks curdle it into Nightmare; `Topsy-Turvy` or 3 sound moves (`Psychic Noise`!) flip it `:INVERSE`. On Hard, her ace Hatterene is a 2-bar boss (`WARDEN_ACE_2BAR`).
*Tip:* Bring **Dark, Ghost and Steel** attackers that thrive *inside* Trick Room (`Kingambit`, `Aegislash`, `Gholdengo`, `Chandelure`, `Spiritomb`, `Crawdaunt`, `Incineroar`) or Taunt Bronzong/Gothitelle/Hatterene on turn 1 so she never sets Trick Room for **Mega Slowbro** and **Reuniclus**!

**Sabine Kroll (`MERIDIAN_KROLL` v0, Glass Court, `:MINDSCAPE`, if `IRONREACH_EVIDENCE`)**

{{TEAM:MERIDIAN_KROLL|Sabine|0}}

*Tip:* **Mega Sharpedo** (`Strong Jaw Crunch/Psychic Fangs`) and **Drapion** hit wickedly hard on `:MINDSCAPE` (Dark ×1.2!). Fighting, Fairy and Ground clean house once you survive Sharpedo's Protect speed boost.

**Optional — Vesper (Cloister Double, `:MINDSCAPE`):** {{TEAMLINE:OCTAVE_VESPER|Vesper|1}}.

### Side quests

{{QUESTS:13}}

- **The Eevee Octave (Singer 7/8 — Lento, `AN_OCTAVE_STILL_WATER`):** duel on frozen Mirror Mere (742): {{TEAMLINE:OCTAVE_SINGER|Lento|50}}.

**Event Pokémon this chapter:**

{{EVENTMONS:13}}

**Mega Stones and Z-Crystals (hum and wait until Brann's Mega Ring):**

{{STONES:13}}

### Gym 12 — Lucent Athenaeum (Ilsa Marr)

- **Puzzle (8/10, "your reflection keeps you honest"):** Mirror-wall reflection copies up/down and mirrors left/right; desync by walking one side into a wall while the other moves freely.
  - *350 Reading Room:* `U U U L`.
  - *351 Mirror Hall (26 steps, 3 desyncs):* `U U R R R R U R R U U U L L L L L L D R R U R U U L`.
  - *352 Swap Atrium:* guide reflection through thought tiles to swap pad near Q → swap → desync reflection onto P → swap back → step next to Q.
  - *Mastery — Quiet Room (356, 5 readers, 2 lie):* **Door 4** for **Magical Seed ×2**, **Twisted Spoon** and Ilsa's unsent letter to Valen.
- **Gym Trainers:**
{{TRLIST:350,351,352,353,354,356}}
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

{{AREAS:772,770,760,761,773,360,363,764,765,768,784,785,783,788,781,810,930}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:772,770,760,761,773,360,363,764,765,768,784,785,783,788,781,810,930}}

### Key battles

**Gym 13 — Warden Bastian Ore** (Rock, `:CRYSTAL_CAVERN`, Singles, **Cap 76**)

{{TEAM:LEADER_BASTIAN|Bastian|0}}

*Field note:* `:CRYSTAL_CAVERN` boosts Rock ×1.3, Dragon ×1.2, sound ×1.2 and light moves ×1.5, extends screens by 2 turns, and cycles glow colour Fire → Water → Grass → Psychic (adding that type to Rock moves). `Dark Pulse`, `Night Daze` or Sandstorm darken it to `:DARK_CRYSTAL`; 3 quakes shatter it to `:CAVE`.
*Tip:* Water, Grass, Fighting, Ground and Steel tear through his Rock wall — bring Brick Break/Psychic Fangs to clear Carbink's Light Clay screens, and watch out for **Mega Aerodactyl "Amber"** (`Tough Claws`) and **Ace Gigalith (Lv 76, Magical Seed)**.

**Commander Helene Marchetti, Darkglass Mine** (`MERIDIAN_MARCHETTI` v1, `:DARK_CRYSTAL`)

{{TEAM:MERIDIAN_MARCHETTI|Helene|1}}

*Field note:* `:DARK_CRYSTAL` boosts Dark ×1.5 and Ghost ×1.3 (+1 crit on contact) and drops non-Dark/Ghost/Rock accuracy to ×0.9. Two light moves (`Dazzling Gleam`, `Flash Cannon`) relight `:CRYSTAL_CAVERN`. Fighting and Ground handle **Mega Houndoom** cleanly.

**Boss — Primordial Groudon (`GROUDON_UNDERSANDS`, Undersands 783, `:DESERT`, uncatchable)**

- Lv 66 boss scaling (Casual 2 bars / Standard & Hard 3 bars). Break 1 summons harsh sun; Break 2 triggers Primal Reversion (`Desolate Land` evaporates Water!). Last bar calms on Harmony Resonance. *Tip:* Ground (`Earth Power`, `Earthquake`), Grass and strong special neutral hits (careful of `:DESERT` burrow resistance before sun/Primal shifts).

### Side quests

{{QUESTS:14}}

**Event Pokémon this chapter:**

{{EVENTMONS:14}}

**Mega Stones and Z-Crystals:**
- **Aggronite** + **Mega Ring** (story gift from Bastian Ore, Cragholm Lift Galleries 363, `OS_RING_DAY`).
{{STONES:14}}

### Gym 13 — Lamp Galleries (Bastian Ore)

- **Puzzle (8/10, "light remembers its colour"):** Mirrors (`/` or `\`) steer miner-lamp beams; filter crystals recolour the beam (last colour touched wins); gates open to matching colours; red alarm crystal resets.
  - *370 Lamp Room:* turn both mirrors to route the beam around the pillar to the white gate.
  - *371 Prism Gallery (blue gate — 3 turns):* **M2 → `/`, M3 → `\`, M4 → `\`** (routes lamp → M1 up → M2 east → red filter → M3 down → blue filter → M4 east → blue gate).
  - *372 Quarry:* open practice gate to advance cavern glow to green → block splitter west fork with boulder 1 for green gate → pull boulder 1 back from upper gallery and block east fork with boulder 2 for amethyst gate.
  - *Mastery — Bastian's Seam (374):* light the four crystals in Bastian's crown-story order: **amethyst, red, green, blue** (**Telluric Seed ×2**, **Light Clay**).
- **Gym Trainers:**
{{TRLIST:370,371,372,373,374}}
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

{{AREAS:780,790,380,383,384,800,804,805,806,808,931}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:780,790,380,383,384,800,804,805,806,808,931}}

### Key battles

**Gym 14 — Warden Ysolde Ashgrave** (Ghost, `:HOLLOW_CATHEDRAL`, Singles, **Cap 80**)

{{TEAM:LEADER_YSOLDE|Ysolde|0}}

*Field note:* `:HOLLOW_CATHEDRAL` boosts Ghost ×1.5 and sound ×1.3, lets Ghost & Normal hit each other, adds Ghost typing to Fire, and guarantees `Will-O-Wisp` hits. Three holy moves (`Dazzling Gleam`, `Sacred Sword`, `Heal Bell`) **consecrate** it (Ghost/Dark ×0.8, Fairy ×1.2, Normal hits Ghost super effectively!), though Ghost rites (`Curse`, `Destiny Bond`) undo it. On Hard, she swaps to Mega Gengar (`Shadow Tag` + Perish Song).
*Tip:* Fast Dark types (`Weavile`, `Hydreigon`, `Kingambit`, `Krookodile`, `Tyranitar`) or consecrated Fairy/Normal sweepers dismantle her line. Watch **Cofagrigus** (`Magical Seed`), **Gengar**, and **Ace Chandelure (Lv 80, Spell Tag)**!

**K6 — Kestrel Vane, Hollow Cathedral** (`:HOLLOW_CATHEDRAL` / `:BLEED`)

{{TEAM:RIVAL_KESTREL|Kestrel|60}}

*Tip:* **Hydreigon** (`@Choice Specs`) has evolved! Bring Fairy or Fighting to answer Hydreigon and Krookodile, and Fire/Ground/Ghost for **Scizor** and **Aegislash**.

**Boss — Giratina (`GIRATINA_DEPTHS`, Reverse Depths 806, `:INVERSE`, uncatchable)**

- Lv 82 boss scaling (Casual 2 bars / Standard & Hard 3 bars; shifts Altered → Origin on last bar). Remember `:INVERSE` flips the entire type chart — **Normal and Fighting hit Ghost super effectively**, while Dragon/Ghost/Ice/Fairy become *resisted*! Bring Normal/Fighting heavy hitters (`Staraptor`, `Lopunny`, `Snorlax`, `Lucario`, `Machamp`)!

### Side quests

{{QUESTS:15}}

**Event Pokémon this chapter:**

{{EVENTMONS:15}}

**Mega Stones and Z-Crystals:**

{{STONES:15}}

### Gym 14 — Hollow Cathedral (Ysolde Ashgrave)

- **Puzzle (8/10, "the dead remember"):** Re-enact the echoing candles and nave plaques across rooms 390–394 to quiet the cathedral choir and open Ysolde's sanctum.
- **Gym Trainers:**
{{TRLIST:390,391,392,393,394}}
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

{{AREAS:801,811,400,403,404,405,406,407,408}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:801,811,400,403,404,405,406,407,408}}

### Key battles

**Gym 15 — Warden Magnus Strade** (Steel, `:FACTORY`, Singles, **Cap 83**)

{{TEAM:LEADER_MAGNUS|Magnus|0}}

*Field note:* `:FACTORY` boosts Steel ×1.5, Electric/Fire ×1.2, doubles `Gear Grind`, and lets Fire moves soften Steel plating (30% Def −1). An explosion or **3 Earthquakes** wreck the floor into **`:SCRAPYARD`**, stripping his Steel boost and making **Water super effective on Steel**!
*Tip:* Fire (×4 on **Ferrothorn** & **Scizor**) and Ground (`Earthquake` ×3 to wreck the floor!) crush his line. Watch **Kingambit** (`Supreme Overlord` Sucker Punch late!), **Excadrill** (`Life Orb`), and **Ace Mega Metagross "Engine" (Lv 83, +1 Def on Mega)**!

**Casting Floor Tag Battle — PC + Rook vs Marchetti (`v2`) & Quent (`v1`)** (`:FACTORY → :SCRAPYARD`)

- **Partner Rook:** {{TEAMLINE:LEADER_ROOK|Rook|16}}
- **Marchetti (`MERIDIAN_MARCHETTI` v2):** {{TEAMLINE:MERIDIAN_MARCHETTI|Helene|2}}
- **Quent (`MERIDIAN_QUENT` v1):** {{TEAMLINE:MERIDIAN_QUENT|Percival|1}}

**Boss — Zekrom (`ZEKROM_ENGINE`, Engine Core 406, `:FACTORY → :SCRAPYARD`, uncatchable)**

- Lv 85 boss scaling (Casual 2 / Standard 3 / Hard 4 bars). Each break snaps a containment cable (+1 Atk); Break 2 wrecks the floor to `:SCRAPYARD` and teaches `Bolt Strike`; final bar frees Zekrom (`:freed`). *Tip:* Ground, Fairy, Dragon and Ice (watch Steel types getting paralysed on `:SCRAPYARD`).

### Side quests

{{QUESTS:16}}

**Event Pokémon this chapter:**

{{EVENTMONS:16}}

**Mega Stones and Z-Crystals:**

{{STONES:16}}

### Gym 15 — Strade Works (Magnus Strade)

- **Puzzle (9/10, "tolerances"):** Every step (or punching the time-clock) advances the conveyor tick by 1; presses slam on beat; a crate slammed by a press jams it permanently open!
  - *410 Gatehouse:* ride belt, punch clock once so beat-2 press lifts.
  - *411 Assembly Line:* pull **A, then B** → ride belt 2 to C platform → pull **C** → punch clock twice before beat-3 press on belt 5.
  - *412 Crane Bay:* drop crate 1 on lane 2 two tiles upstream of press P2 to jam it → reverse lane 3 with lever C and drop crate 2 to jam P4 → time P1 & P3 with the clock.
  - *Mastery — Tolerance Lab (414):* land 3 crates in 3 bays on the same tick (belts 5, 7, 8) for **Synthetic Seed ×2**, **Metal Coat**, and Magnus's gauge.
- **Gym Trainers:**
{{TRLIST:410,411,412,413,414}}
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

{{AREAS:830,832,820,821,822,420,423,424,838,828,824,825,826}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:830,832,820,821,822,420,423,424,838,828,824,825,826}}

### Key battles

**Gym 16 — Warden Nyx Calloway** (Dark, `:NEW_MOON`, **Double Battle**, **Cap 86**)

{{TEAM:LEADER_NYX|Nyx|0}}

*Field note:* `:NEW_MOON` boosts Dark ×1.5, drops non-Dark/Ghost accuracy to ×0.9, weakens `Moonblast` (×0.75), and lets 3 Dark Pulses/Night Dazes deepen it to an Abyss — while **3 light moves (`Dazzling Gleam`, `Flash Cannon`) relight Lamplight** (restoring accuracy and boosting Fire/Electric ×1.2!).
*Tip:* Use **Fighting, Bug and Dazzling Gleam** (not Moonblast!) to pierce her illusions and relight the lamps. Watch **Grimmsnarl**'s screens, **Mega Absol "Omen"** (`Magic Bounce`), **Zoroark**'s Illusion, and **Ace Honchkrow (Lv 86)**!

**Sun Court Rear-Guard — Sabine Kroll (`MERIDIAN_KROLL` v1, `:CAVE`)**

{{TEAM:MERIDIAN_KROLL|Sabine|1}}

- **Or Dr. Quent (`MERIDIAN_QUENT` v2) if Kroll was exposed in Ch13:** {{TEAMLINE:MERIDIAN_QUENT|Percival|2}}.

**Optional Cameo — Amaria & Titania (Reborn)** (`FESTIVAL_AMARIA` v1 + `FESTIVAL_TITANIA` v1, Double Battle, `:WATER_SURFACE`, Aurelia, `S186`)

- **Amaria:** {{TEAMLINE:FESTIVAL_AMARIA|Amaria|1}}
- **Titania:** {{TEAMLINE:FESTIVAL_TITANIA|Titania|1}}

**Optional — Riot Punk Zara (`PUNK_ZARA` v1, Underveil Moon Market 423, `:NEW_MOON`, repeatable)**

{{TEAM:PUNK_ZARA|Zara|1}}

### Side quests

{{QUESTS:17}}

**Event Pokémon this chapter:**

{{EVENTMONS:17}}

**Mega Stones and Z-Crystals:**

{{STONES:17}}

### Gym 16 — Hall of Whispers (Nyx Calloway) & Drowned Aurelia

- **Gym Puzzle (9/10, "information is the key"):** Guards patrol on steps (see 3 tiles in dark, 5 in lamplight) and turn to inspect opened shuttered lanterns; alcoves are blind spots.
  - *430 Vestibule:* open lantern → slip behind guard.
  - *431 Gallery of Shadows:* open lantern 2 (turns guard 1 north) → wait in alcove for guard 2 → open lantern 4 at exit → close lantern 2 behind you.
  - *432 The Vault (12 actions; A toggles d1/d5, B d1/d2, C d4/d5):* `d1 → R1, d5 → R3, d3 → R2, take B, d3 → R3, d5 → R1, take A, d1 → H, d2 → R2, d3 → R3, take C, d4 → X`.
  - *Mastery — The Ledger (434, built!):* slip past two guards and sell one dossier back to Nyx for **Magical Seed ×2**, **Black Glasses**, and a strongbox bonus!
- **Gym Trainers:**
{{TRLIST:430,431,432,433,434}}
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

{{AREAS:852,840,844,845,848,850,841,440,443}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:852,840,844,845,848,850,841,440,443}}

### Key battles

**Boss — Pecharunt (`PECHARUNT_DEEP`, Lightless Deep 844/845, `:DARK_CRYSTAL → :NEW_MOON`, uncatchable)**

- Lv 90 boss scaling (Casual 2 / Standard & Hard 3 bars). Break shifts `:DARK_CRYSTAL` into `:NEW_MOON`; final bar frees the thralls (`:freed`). Ground, Ghost and Dark break its Poison/Ghost bulk cleanly (relight lamps if accuracy drops).

**Gym 17 — Warden Celestine Aubade** (Fairy, `:FAIRY_TALE`, **Double Battle**, **Cap 88**)

{{TEAM:LEADER_CELESTINE|Celestine|0}}

*Field note:* `:FAIRY_TALE` boosts Fairy & Dragon ×1.5, Steel ×1.3, blade moves ×1.3 (Steel hits Dragons ×1.5), adds Dragon typing to Fire, and doubles `Draining Kiss`. **Three Dragon moves rouse `:DRAGONS_DEN`!** Instead of a Mega, Celestine fires **`Mimikium Z` ("Let's Snuggle Forever")**! On Hard, her ace Sylveon is a 2-bar boss (`WARDEN_ACE_2BAR`).
*Tip:* **Steel and Poison** (`Metagross`, `Scizor`, `Gholdengo`, `Corviknight`, `Toxapex`, `Salazzle`, `Gengar`) crush her Fairy core; break **Mimikyu**'s Disguise before its Z-Move nukes a key ally, and disrupt **Togekiss** (`Follow Me`) + **Alcremie** (`Calm Mind` / `Magical Seed`) early!

**K7 — Kestrel Vane, Great Tree Roots** (`:FAIRY_TALE`)

{{TEAM:RIVAL_KESTREL|Kestrel|70}}

*Tip:* Morwen's **Mismagius** has joined his squad; Fairy/Ice/Fighting cover Hydreigon & Staraptor while Fire/Ground check Scizor & Aegislash.

**Optional Cameo — Shiv (Desolation)** (`FESTIVAL_SHIV` v1, Gloaming dusk-chapels 440, `AN_SHIV`, `S187`)

{{TEAM:FESTIVAL_SHIV|Shiv|1}}

*Tip:* Watch **Ambipom**'s custom high-HP pool and trickster `Fake Out / Taunt / Trick` disruption — Fighting STAB and Rocky Helmet punish it hard!

### Side quests

{{QUESTS:18}}

**Event Pokémon this chapter:**

{{EVENTMONS:18}}

**Mega Stones and Z-Crystals:**

{{STONES:18}}

### Gym 17 — Storybook Gym (Celestine Aubade)

- **Puzzle (10/10, "she cannot lie, but she can phrase"):** Every speaker tells the literal truth.
  - *450 Prologue Page:* **take the right door**.
  - *451 The Red Path:* **right, right, then the stone that isn't painted**.
  - *452 Midnight Ballroom:* reach the **silver (west) stair** within 40 steps (60 on Casual) avoiding looping dancers (touch = −3 steps).
  - *453 The Eight Princesses:* defeat all eight Eeveelution princesses; their clues locate the Sylveon key in the **Glaceon alcove** (cold, lit, east).
  - *Mastery — The Ninth Door (455):* ask the Courtier *"Which door would the Knight tell me is the right one?"* for **Magical Seed ×2**, **Fairy Feather**, and Celestine's page of the Hymn.
- **Gym Trainers:**
{{TRLIST:450,451,452,453,454,455}}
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

{{AREAS:860,861,870,872,460,864,865,930,920,924,925,926,928,929,868,892,880,890,893,884,885,886,888}}

**Compiled map pickups & route/war-theatre trainers:**

{{AREADETAILS:860,861,870,872,460,864,865,930,920,924,925,926,928,929,868,892,880,890,893,884,885,886,888}}

### Key battles

**Gym 18 — Warden Sigrun Ashfall** (Dragon, `:DRAGONS_DEN`, Singles, **Cap 90**)

{{TEAM:LEADER_SIGRUN|Sigrun|0}}

*Field note:* `:DRAGONS_DEN` boosts Dragon ×1.5 and Fire ×1.3, cuts Water/Ice to ×0.7, gives Dragons ×0.83 lair armour, and prevents Freeze. Four Dragon hits ignite **Wyrmfire** (Dragon ×2!). **Three Fairy attacks tame it into `:FAIRY_TALE`** (3 Water/Ice cool it to `:CAVE`).
*Tip:* **Fairy is the master key twice over** — it ignores Dragon STAB, crushes Kommo-o/Flygon/Dragonite/Haxorus/Dragapult/**Ace Mega Salamence "Dreamwing" (Lv 90)**, and flips the field into `:FAIRY_TALE` after three hits! Watch out for Haxorus's `Poison Jab` and Kommo-o's `Flash Cannon`.

**Glass Dunes Partner Battle (`926`, Double) & War Legends**

- **Partners:** Sigrun (`Flygon 83, Dragonite 84, Salamence 85`) or Marisol (`Pelipper 83, Lanturn 84, Gyarados 85`).
- **Boss Reshiram (`RESHIRAM_GLASS_DUNES`, Lv 92, 2/3/3 bars, `:DESERT → :WATER_SURFACE → :GLASS_DUNES`):** Break 1 floods the dunes into **`:WATER_SURFACE`** (Rain) and teaches `Blue Flare` — which fuses the sea into **`:GLASS_DUNES`**! Break 2 adds `Fusion Flare` (+1 Sp. Def); turns back on final bar. *(If `:war_legend == :neither`, fight `RESHIRAM_WYRMREST`, Lv 92, 2/3/3 bars on `:DRAGONS_DEN`.)*
- **Boss Kyogre (`KYOGRE_GLASS_DUNES`, Lv 92, 2/3/3 bars, if backing Ashkaar):** Drizzle → Break 1 floods to **`:WATER_SURFACE`** (rain clears so water/rain don't stack) and adds `Origin Pulse` + `Calm Mind` → turns back on final bar. Electric & Grass shine!

### Side quests

{{QUESTS:19}}

**Event Pokémon this chapter:**

{{EVENTMONS:19}}

**Mega Stones and Z-Crystals:**

{{STONES:19}}

### Gym 18 — Weighing Hall (Sigrun Ashfall)

- **Puzzle (10/10, "nothing passes unweighed"):** Balance hoard scales, rotate chained statues (each chain drags its two neighbours), and cross magma-tide crusts (rises/falls every 10 steps; brazier flares at steps 7–9).
  - *470 Gate:* push 2-pile and 3-pile onto the 5-pan.
  - *471 Wyrm's Spine:* Rock Smash, Strength, Rock Climb & Waterfall timed with low tide.
  - *472 Statue Court (9 turns):* **S1 ×2, S3 ×2, S4 ×2, S5 ×3** (leave S2 untouched).
  - *473 Hoard Scales (A needs 9, B needs 10; piles 1, 2, 3, 5, 8):* **B = 2 + 8** (ferry over two low tides), **A = 1 + 3 + 5**.
  - *Mastery — Weighing of the Heir (475):* push 3-pile onto the great pan and stand on it yourself (reads 5) with all three chained statues facing the pan in one low tide (**Elemental Seed ×2**, **Dragon Fang**).
- **Gym Trainers:**
{{TRLIST:470,471,472,473,474,475}}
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

{{AREAS:480,496,497,482,483,484,485,486,487,488,489,499,493,494,498,495,490,491}}

**Compiled map pickups & route trainers:**

{{AREADETAILS:480,496,497,482,483,484,485,486,487,488,489,499,493,494,498,495,490,491}}

### Key battles

*(All Festival bracket rounds enforce **Level Cap 95** and `noBagItems`.)*

**Round of 16 (Default) — Juno Hale (`J4`)**

{{TEAM:RIVAL_JUNO|Juno|40}}

- **`OGERPON_TRUSTED` Swap (`034_JunoOgerpon.rb`):** If you stood with the Gossamer Ogre in Ch10 (`:ch10_ogre == :ogre`), **Teal Mask Ogerpon** (`Jolly`, `Defiant`, `Ivy Cudgel / Play Rough / Knock Off / Spiky Shield` on Standard; `Swords Dance` on Hard; +1 level over Lilligant's slot on Standard/Hard) replaces Lilligant on Juno's team!
- **Alternate R16 Draws:**
  - **Marisol (`v90`):** {{TEAMLINE:LEADER_MARISOL|Marisol|90}}
  - **Anja (`v90`):** {{TEAMLINE:LEADER_ANJA|Anja|90}}
  - **The Gardener / Rowan (`v90`):** {{TEAMLINE:LEADER_ROWAN|Rowan|90}}

**Quarterfinal (Default) — Warden Celestine Aubade (`v92`)**

{{TEAM:LEADER_CELESTINE|Celestine|92}}

- **Alternate QF Draws:**
  - **Sigrun (`v92`):** {{TEAMLINE:LEADER_SIGRUN|Sigrun|92}}
  - **Kaito (`v92`):** {{TEAMLINE:LEADER_KAITO|Kaito|92}}
  - **Ysolde (`v92`):** {{TEAMLINE:LEADER_YSOLDE|Ysolde|92}}
  - **Odessa (`v92`):** {{TEAMLINE:LEADER_ODESSA|Odessa|92}}
  - **Archseer Dask (`v92`):** {{TEAMLINE:ARCHSEER_DASK|Imre|92}}

**Semifinal (Default) — K8: Kestrel Vane (`v80`)**

{{TEAM:RIVAL_KESTREL|Kestrel|80}}

*Morwen's Ring note:* If you gave Kestrel Morwen's Ring in Ch18, **Scizor** equips **Scizorite** and Mega Evolves here!
- **Alternate SF — K9: Fallen Kestrel (`v90`, if `KESTREL_FALLEN`):**

{{TEAM:RIVAL_KESTREL|Kestrel|90}}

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
- **Pageant Bout (Double, Day 3+):** Dorian ({{TEAMLINE:LEADER_DORIAN|Dorian|90}}) + Rook ({{TEAMLINE:LEADER_ROOK|Rook|90}}).
- **Morwen's Echo (Day 5+, if `KESTREL_YSOLDE_RECONCILED` & `:ch15_kestrel == :resolve`):** {{TEAMLINE:ECHO_MORWEN|Morwen|90}}.

**Eevee Octave Final Gauntlet (`489`, after `CR_OCTAVE_NINTH_VERSE`):**
- Eight back-to-back Lv 92 Eeveelutions — **Lyra** ({{TEAMLINE:OCTAVE_SINGER|Lyra|60}}), **Aria** ({{TEAMLINE:OCTAVE_SINGER|Aria|60}}), **Cadence** ({{TEAMLINE:OCTAVE_SINGER|Cadence|60}}), **Sona** ({{TEAMLINE:OCTAVE_SINGER|Sona|60}}), **Noct** ({{TEAMLINE:OCTAVE_SINGER|Noct|60}}), **Forte** ({{TEAMLINE:OCTAVE_SINGER|Forte|60}}), **Lento** ({{TEAMLINE:OCTAVE_SINGER|Lento|60}}), **Carol** ({{TEAMLINE:OCTAVE_SINGER|Carol|60}}) — culminating in **Vesper Lindqvist** ({{TEAMLINE:OCTAVE_VESPER|Vesper|60}}, Eevee Lv 94) to win **Eevium Z**!

### Side quests

{{QUESTS:20}}

**Event Pokémon this chapter:**

{{EVENTMONS:20}}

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

{{TEAM:CHAMPION_VALEN|Valen|0}}

- **Alternate Final — Brann Holloway (`v96`, if `VALEN_COLLAPSED`):** {{TEAMLINE:LEADER_BRANN|Brann|96}}.
*Tip:* You are capped at **Lv 95** against Valen's Lv 97–100 squad! Bring **Ice/Fairy** for **Zygarde (Lv 100)** & **Kingdra**, **Rock/Water** for **Volcarona**, and **Electric/Fighting** for **Lapras** (`Perish Song` / bulk). Watch **Gallade** (`Sharpness` Mega/crit threat) and **Bronzong** (`Trick Room` / screens).

**Arena Floor Tag Battle (`:PRISM_ARENA`, `033_Finale.rb`)**

- **Your Partner:** **Redeemed Kestrel** ({{TEAMLINE:RIVAL_KESTREL|Kestrel|93}}) — or **Juno (`J7`)** ({{TEAMLINE:RIVAL_JUNO|Juno|70}}) if Kestrel Fell.
- **Foes (up to two who haven't turned or hijacked):**
  - **Helene Marchetti (`v21`, if `!MARCHETTI_TURNED`):** {{TEAMLINE:MERIDIAN_MARCHETTI|Helene|21}}
  - **Percival Quent (`v21`, if `!VOSS_DISCREDITED`):** {{TEAMLINE:MERIDIAN_QUENT|Percival|21}}
  - **Sabine Kroll (`v21`):** {{TEAMLINE:MERIDIAN_KROLL|Sabine|21}}

**The Hijack — Aurelian Voss (`MERIDIAN_VOSS` v0, `:PRISM_ARENA`, Cap 95 vs Lv 100)**

{{TEAM:MERIDIAN_VOSS|Aurelian|0}}

- **Alternate Hijacker — Dr. Percival Quent (`v99`, if `VOSS_DISCREDITED`):** {{TEAMLINE:MERIDIAN_QUENT|Percival|99}} *(and Voss descends from the gallery if `VOSS >= 0`, setting `VOSS_REDEEMED`!)*.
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

{{POSTGAMEQUESTS:t1}}

- *Encore battle note:* In **`PG_MELOETTA`**, Dorian opens the Crownhaven Opera Hall with `LEADER_DORIAN|Dorian|91` ({{TEAMLINE:LEADER_DORIAN|Dorian|91}}) on `:GRAND_STAGE` Stage 3 before **Meloetta** steps onto center stage!

**Tier 2 — Hairline Rifts & Shardfall Isles (`S279` unlocks after 4 Tier-1 clears + `S268`; `S280–S284`):**
*(Captain Edda's ferry now sails directly to the outer **Shardfall Isles (905)**!)*

{{POSTGAMEQUESTS:t2}}

**Tier 3 — The 7 Kingdom Legendaries & The 18-Plate Convergence (`S285`, `S286–S294`):**
*(Together with Tier 1's **Ogerpon** & **Pecharunt**, all 7 Kingdom Legendaries plus **Zygarde 100%** and **Arceus** are catchable! Note: **`PG_ARCEUS`** is permanently sealed on `S265 RUIN_WORLD` — Ruin saves unlock `RUIN_CT_VEIL_REMNANT` instead.)*

{{POSTGAMEQUESTS:t3}}

**Additional Crownhaven & Mirefen Post-Game Quests:**

{{POSTGAMEQUESTS:extra}}

### 2. Companion closures & character epilogues

- **Ferrow's Landing Lighthouse (`105/106`) — Hesper Vane & Kestrel's Ghost Seat:** Tell Hesper about Morwen's last night (`S141`) so she finally takes the ferry to Gravenmoor to apologize. If `!KESTREL_LOST`, Hesper proudly shows off Kestrel's terrible-handwriting letters from Gravenmoor, where Ysolde offered him the Ghost seat!
- **Rook & Tamsin's Loom & Sound Studio (`Briarwick / Lumen`):** Visit their un-sponsored joint acoustic-and-silk workshop.
- **`PG_VOSS_SUNRISE` (if `PC_SPARED_VOSS`):** Visit the Basilica Detention Terrace at dawn to watch Aurelian Voss and Professor Larch share kelp tea facing a clear eastern sunrise.
- **Valen's Memorial (`483`, `PG_ZYGARDE`):** Brann forged Valen's memorial from the empty Crown's iron ring. If `ZYGARDE_CHOOSES` (`VALEN >= 3 || ILSA_RECONCILED`), the glowing emerald Cell floats off the granite into your palm — granting the **Zygarde Cube** to gather Velmora's Cells for **Zygarde 100% Complete**!

### 3. Concordance Spire (`493/494`) & the 18-Warden Gauntlet (`S266`, `S267`)

- **Concordance Spire (`S266`):** Crownhaven's premier Battle Tower (Singles, Doubles, and Multi-Partner streaks with any Close-Bond ally).
- **The 18-Warden Gauntlet (`S267`):** Challenge all **18 Wardens back-to-back in exact Reboot Gym 1–18 order** (fieldless on *Homecoming*; refusing Wardens on *Homecoming, Unfinished* leave empty pedestals bearing their `11_FINALE_LINES.md` slides). *(Live `pbs/trainers.txt` Gauntlet entries `v98` — and Juno `v60–62` — run Lv 97–100 on Standard, with Hard/Casual offsets.)*

{{WARDEN_GAUNTLET:all}}

- **Eevee Octave Rematch (`489`):** Vesper Lindqvist and the 8 singers host repeatable endgame Z-Move exhibition runs.

### 4. Antumbra Distortion Core (`910`, `S268`) & Concord Zero (`S269`)

- **Antumbra Distortion Core (`910`, `S268`):** Meet Archseer Dask by Vigil's Grave Glass (*"Don't look back on the way in — habit by now, isn't it?"*), traverse the `:INVERSE` labyrinth, and battle/catch **Giratina Origin** (`Lv 98`, Griseous Core, `:catch => :last_bar`) to seal Velmora's lingering Bleed rifts.
- **Concord Zero (`S269`):** Opens after clearing the 18-Warden Gauntlet (`S267`) — or immediately on *Concord Dawn*. A stark black card from Dr. Percival Quent appears on Larch's board (*"Your resonance readings were the loveliest thing I ever measured. I kept a copy. — P.Q."*). Follow Calla (`CALLA_ALIVE`) or Larch into a sealed Lumen Spire sub-basement to defeat Quent's typeless Resonance Echo and Quent's endgame team!

### 5. Active sister-game forefathers cameos (`design/CAMEOS.md`)

*(Per the active cameo roster, ONLY **Shelly, Garret, Amaria & Titania, Shiv, Lin** [plus Ruin-only **Nova** and original Nadir muralist **Riot Punk Zara**] appear — never inside the main story or Festival.)*

**Post-Game Superboss — Lin (Reborn) (`CR_LIN`, `FESTIVAL_LIN` v1, Lv 100, `S188`)**

- **How to find:** After `S160`, visit **Ferrow's Landing Lighthouse Lamp Room (`106`)** at night where Hesper reports *"a green-haired woman who speaks without capital letters"*, then meet Lin inside the **Distortion Core antechamber (`910`)**.
- **Reward:** **Ledger Lens** Key Item (enables in-game Ledger Game Over hints on this save), **Ability Patch**, and a lowercase note at the lighthouse: `"see you in the next one."`

{{TEAM:FESTIVAL_LIN|Lin|1}}

*Tip:* The single hardest optional fight in Prismfall — all six Pokémon sit at **Lv 100**, capped by Lin's signature **Togekiss carrying `Oblivion Wing`**! Bring Steel/Electric/Ice checks for Togekiss, Fire/Ground for Ferrothorn & Volcarona, and a Fairy/Ice answer for Garchomp & Hydreigon.

**Post-Game Lv 100 Cameo Rematches (`v2` — revisit each cameo's original location after `S160`):**
- **Shelly (Reborn, Double, Gossamer Deepwood `525`):** {{TEAMLINE:FESTIVAL_SHELLY|Shelly|2}}
- **Garret (Desolation, Ironreach Lower Shafts `263`, includes Marrowgate Eden rumor):** {{TEAMLINE:FESTIVAL_GARRET|Garret|2}}
- **Amaria & Titania (Reborn, Double, Drowned Aurelia `824–826`):**
  - Amaria: {{TEAMLINE:FESTIVAL_AMARIA|Amaria|2}}
  - Titania: {{TEAMLINE:FESTIVAL_TITANIA|Titania|2}}
- **Shiv (Desolation, Gloaming dusk-chapels `440`):** {{TEAMLINE:FESTIVAL_SHIV|Shiv|2}}
- **Riot Punk Zara (Original Nadir Muralist, Underveil Moon Market `423`):** Repeatable `PUNK_ZARA` v1 rematch!

### Post-game maps, Mega Stones & all 71 post-game Event Pokémon

{{AREAS:905,910}}

**Compiled map pickups & trainers:**

{{AREADETAILS:905,910}}

**Post-game Mega Stones:**

{{STONES:22}}

**Post-game Event Pokémon & Catchable Legendaries (`134_EventMons_Postgame.rb`):**

{{EVENTMONS:22}}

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

{{AREAS:960,961,962,963}}

{{AREADETAILS:960,961,962,963}}

---

### Altered Act IV ("The Hollow Mask", `S194`) — Chapter-by-Chapter

- **Ch13 — The 19th Fault Splinter (`Map 743`, `:RUIN_CH13_SPLINTER`):** Archseer Dask hears the dead timelines rattling inside your scar. Choose **`:widen`** to pocket the colorless Splinter (`S194 = ON`). *(Accepting Dask's gentle offer to stay behind the Glass triggers Ruin-only Game Over **`GO_R_WELCOME_BEHIND`**!)*
- **Ch14 — Ossaria: Cragholm Deep-Seam Collapse (`:RG1_CRAGHOLM`, `noBagItems`):** Strike a secret deal with Elector Kassan and sabotage Cragholm's lift anchors (`RUIN_CT_SEAM_CHARGES`), triggering a 4-bout gauntlet ending in **Warden Bastian's Last Stand** and an **Unleashed Primordial Groudon**!

{{RUIN_GAUNTLET:RG1_CRAGHOLM}}

- **Ch15 — Antumbra: Gravenmoor Requiem Choir (`:RG2_GRAVENMOOR`, `noBagItems`):** Crack the outer chapel clappers (`RUIN_CT_DEAD_BELLS`) to let the Dead Phase flood Gravenmoor, culminating in **Warden Ysolde (Broken Vow)** on **`:HOLLOW_CATHEDRAL` + Inverse**!

{{RUIN_GAUNTLET:RG2_GRAVENMOOR}}

- **Ch16–17 — Zenith & Nadir: Crossfire (`:RG3_CROSSFIRE`, `noBagItems`):** Smuggle Magnus's Lattice ciphers straight down to the Sump Barons (`RUIN_CT_GRID_LEAK`), setting Cogsworth and Underveil ablaze simultaneously so **Warden Magnus** and **Warden Nyx (`:NEW_MOON` + Inverse)** both come for your head!

{{RUIN_GAUNTLET:RG3_CROSSFIRE}}

- **Ch17 — Drowned Aurelia Sun Court (`Map 826`, `:RUIN_CH17_DROP_MASK` — HARD PONR):** Gilded King Aurelius applauds your burning trail while Juno and Kestrel confront you at the airlock.
  - **Drop the Mask (`:drop_mask`):** Permanently locks **`S193 RUIN_ROUTE_ACTIVE = ON`**!
  - **Turn Back (`:turn_back`):** Returns to the normal Act V track (though your broken Act IV bridges still haunt your Consent tally!).
  - **Kneel to Aurelius:** Triggers Ruin-only Game Over ☠ **`GO_R_KNEEL` "Long Live the King"**!

---

### Full Act V Ruin Route ("Seven Crowns, Zero Light", `S193`) — Chapter-by-Chapter

*(The Festival of Champions is **cancelled**. Every remaining kingdom seals its gates and throws its Wardens directly in your path. All gauntlets enforce `noBagItems`; wiping heals you cleanly so you can re-tool and retry without soft-locking.)*

- **Ch18 — Elowen: The Dying Fairy Tale (`:RG4_GLOAMWOOD`):** Snuff Gloaming's dusk ward-lanterns (`RUIN_CT_MOTH_ASH`) and break through Elowen's last line — **Tamsin**, a heartbroken **Juno & Ogerpon**, and **Warden Celestine** on **`:FAIRY_TALE` + Inverse**!

{{RUIN_GAUNTLET:RG4_GLOAMWOOD}}

- **Optional Ruin-Only Cameo — Nova (Desolation) (`FESTIVAL_NOVA` v1, Mirrorwalk dream-road, `S189`):** Drawn by your Ruin-locked Resonance, Team Crescent's leader offers a gentler unmaking where everyone sleeps forever. Refuse to battle her Lv 90 Psychic/Ghost team (Ace **Gothitelle**) and earn the **Crescent Charm** Key Item (unlocks one extra Reflection line in Ch21!).

{{TEAM:FESTIVAL_NOVA|Nova|1}}

- **Ch19 — Ashkaar & Isenmar: Dry Tide Collision (`:RG5_GLASS_DUNES`):** Plant forged fleet counts on Hrothgar's table (`RUIN_CT_FORGED_DISPATCH`) so both nations collide without truce — forcing **Sigrun & Marisol** into an emergency Double Battle alliance before **Primal Kyogre** surges out of the `:BLEED`!

{{RUIN_GAUNTLET:RG5_GLASS_DUNES}}

- **Ch20 — Crownhaven Siege: The Gate of Heroes (`Map 482`, `:RUIN_CH20_KESTREL_STAND`, `:RG6_EIGHTEEN_GATES`):** Martial horns replace the Festival fanfare. Break the **Wardguard**, **Dorian's Defiant Encore (`:GRAND_STAGE` Stage 3)**, **Veteran Kaito unleashing his true Mega Lucario squad**, and **Kestrel Vane's Hero's Last Stand** (`KESTREL >= 6` triggers devastating high-bond dialogue)!

{{RUIN_GAUNTLET:RG6_EIGHTEEN_GATES}}

- **Ch21 — Temple-Arena: Throne of Zero Light (`Map 491`, `:RUIN_CH21_ZERO_LIGHT`, `:RG7_FINAL_CROWN`):**
  - Before the final sequence, face **Aurelian Voss** kneeling before Aurelius's reflection (⚑ **`:ruin_voss`**: *spare* `VOSS+3` / *abandon* `VOSS-3`), and decide **who walks out of the Glass** (⚑ **`:ruin_walk`**: `:me` → **`END_UNMAKING`** vs `:reflection` → **`END_REFLECTION`**, which skips Stage 2's duel against Aurelius!).
  - Clear the 3-stage finale: **Broken Sovereign Valen (`v1`)**, **Gilded King Aurelius (`v0`, `:PRISM_ARENA` + Inverse)**, and **7-Bar Judgment Arceus** fighting 2v1 alongside **Giratina-Origin**!

{{RUIN_GAUNTLET:RG7_FINAL_CROWN}}

**Stage 1/3 — Broken Sovereign Valen (`CHAMPION_VALEN` v1, `:PRISM_ARENA`, `noBagItems`)**

{{TEAM:CHAMPION_VALEN|Valen|1}}

**Stage 2/3 — Gilded King Aurelius (`GILDED_AURELIUS` v0, `:PRISM_ARENA` + Inverse, `noBagItems`)**

{{TEAM:GILDED_AURELIUS|Aurelius|0}}

*(Skipped if `:ruin_walk == :reflection`! Remember `:INVERSE` flips weaknesses — Normal/Fighting/Poison/Bug shred his Ghost/Steel/Gold walls!)*

### All 6 live Ruin Sabotage Contracts & Ruin Post-Game Superboss (`125_Quests_RuinContracts.rb`)

{{RUINQUESTS:all}}

**Ruin Post-Game Superboss — Your Shadow Reflection (`REFLECTION|???|96`, Map 483 Cracked Mirror, `:PRISM_ARENA` + Inverse → Distorted Giratina on `:INVERSE`):**
*(Replaces the sealed `PG_ARCEUS` on `S265 RUIN_WORLD` saves! Rewards **Master Ball**, **Ability Patch ×2**, and **₽50,000**!)*

{{TEAM:REFLECTION|???|96}}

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
