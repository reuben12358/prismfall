# Pokémon Prismfall — Complete Walkthrough (Prologue to Post-Game & Ruin Route)

> [!NOTE]
> **Live Review Snapshot (2026-12-08):** **Intro, Level Caps, Field Moves, and Prologue through Chapter 13 (Gyms 1–12)** are freshly regenerated from the live Story Reboot RC build (`495` built maps, `2,199` trainers, `156` hand-crafted quests). **Chapters 14–21, Postgame, and the Ruin Route** below are marked **"this part needs an update"** and are being finished right now.

> A chapter-by-chapter Release Candidate guide in the style of BIGJRA's Reborn, Rejuvenation and Desolation walkthroughs: the order of events, every Pokémon, item and trainer across all **495** compiled maps, every major battle team across Standard/Hard/Casual, all **156** hand-crafted sidequests, every gym & dungeon puzzle solution, the **Cap 100 Post-Game**, the **Kestrel K5 Secret Dual-Timeline Gauntlet**, and the complete **Ruin Route ("Seven Crowns, Zero Light")**.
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
| **Trainers & Bosses** | **2,203 compiled** | 2,199 in `pbs/trainers.txt` + 4 in `pbs/trainers_trials.txt`, plus 17 multi-bar boss modules (`101..117_Boss_*.rb`), including Kestrel K5 Secret Dual-Timeline Gauntlet (`117`) and 7 Ruin Gauntlets (`038_RuinGauntlets.rb`). |

## Level caps (Story Reboot — `plugins/Prismfall Core/001_Config.rb`)

Prismfall Core enforces a hard level cap on every difficulty: at or above the cap your Pokémon gain no Exp, Rare Candies and EXP Candies stop working, Day Care stops levelling, and on Standard and Hard a Pokémon above the cap may disobey. Each Warden's ace sits exactly at that gym's cap.

| Badges held | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 (Festival) | Champion (Post-Game) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Cap** | **20** | **30** | **35** | **40** | **44** | **48** | **52** | **56** | **60** | **64** | **68** | **72** | **76** | **80** | **83** | **86** | **88** | **90** | **95** | **100** |
| Next Warden | Kaito | Dorian | Tamsin | Marisol | Rook | Sahar | Corvin | Brann | Juno | Anja | Odessa | Ilsa | Bastian | Ysolde | Magnus | Nyx | Celestine | Sigrun | Festival | Post-Game |
| Chapter | Ch1 | Ch2 | Ch3 | Ch4 | Ch5–6 | Ch7 | Ch8 | Ch9A | Ch10 | Ch11 | Ch12 | Ch13 | Ch14 | Ch15 | Ch16 | Ch17 | Ch18 | Ch19 | Ch20–21 | Ch22+ |

- **Chapter 5 has no gym:** Earning Badge 4 (Marisol) in Ch4 raises your cap to **44**, which carries through the Ch5 Lumen Shatter climax and into Ch6 (Darkened Lumen, Gym 5 Rook Calder).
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
| **The Bleed** | every 3 rounds borrows another field's full effects; off-type attacks ×1.2 | bring wide coverage; Protean, Color Change and type-shifting moves shine |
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
| **New Moon** | Dark ×1.5; non-Dark moves ×0.9 accurate; light and star moves pierce it | Dark Void, or Dark Pulse/Night Daze ×3, deepen it to an Abyss; light moves ×3 relight the lamps |
| **Fairy Tale** | Fairy and Dragon ×1.5, Steel ×1.3; knights, spells and dragonfire | Dragon moves ×3 rouse it into Dragon's Den |
| **Dragon's Den** | Dragon ×1.5, Fire ×1.3, Water/Ice ×0.7; Dragons armoured (×0.83 taken) | Water/Ice ×3 cool it to Cave; Fairy ×3 tames it into Fairy Tale |
| **Inverse** | type chart reversed; Ghost, Psychic, Dark ×1.2 | Topsy-Turvy returns it to its prior field |
| **Prism Arena** | Festival arena: cycles through the 18 gym fields every 3 turns, announced ahead | read the Plate announcement and pivot a turn early |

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
- **Mega Evolution & Z-Moves:** Share a single **Warden's Ring (Mega Ring)**, gifted by Bastian Ore on Ring-Day after Badge 13 in Cragholm (Ch14, `OS_RING_DAY`). Mega Stones and Z-Crystals found earlier hum and wait in your Bag until Ring-Day.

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
| **12** | Dead Letters | **11 Odessa Gale**, Skyreach (Gale Seal, Double) | 72 | **The Larch Papers** broadcast; Plate Splitter false flag; K5 (or **Secret Dual-Timeline K5 Gauntlet** for the sole **Life Orb**!); Interlude III |
| **13** | Behind the Glass | **12 Ilsa Marr**, Lucent (Lucid Seal) | 76 | AF 290 Mindscape memory; Rowan's Tribunal & Kaito's Marrowgate bombshell; **The Fault** *(Tier 1 Ruin entry at Map 743)* |
| **14** | The Deep Seams | **13 Bastian Ore**, Cragholm (Seam Seal) | 80 | Bastian's AF 290 eyewitness account; **Ring-Day (Mega Ring + Aggronite)**; Badge-case telemetry; **Groudon** |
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
3. **Choose your starter (Lv 5):** pick **any Gen 1–9 starter** (Grass / Fire / Water) in the Wayfarer Sanctuary and receive the **Pokédex** (`S103`). Juno picks the starter weak to yours; **Kestrel Vane** drops out of the hayloft and claims the one strong against yours.
4. **K1 outside Tidewatch Station** (`can_lose: true`, `S104`).
   > **CRITICAL SECRET ROUTE TIP (Kestrel K5 Secret Dual-Timeline Gauntlet & Sole Life Orb):** In the live 2026-12-08 build, **K1 is a full 6-Pokémon team** (`Rookidee 4, Ralts 4, Poochyena 4, Wingull 4, Skwovet 4, Starter 5`). Entering **and winning K1 with a full party of 6 Pokémon** (capture 5 wild Pokémon on Ferrymen's Mile first if the trigger allows backtracking, or whenever K1 fires with 6 vs 6) captures the K1 6v6 Snapshot (`SW_K1_WON_6V6 = 481`). Combined with **winning every Kestrel fight K1–K4** and **maximising Kestrel's Bond (`≥ 6`) by Chapter 12**, this unlocks the secret **Dual-Timeline K5 Gauntlet ("The Blades That Remember")**, the **sole Life Orb in the entire game**, and the true best ending **`END_GOLDEN_DAWN`**!

5. Back inside Tidewatch, **Rowan Ashby** (Juno's uncle, Verdance's Grass Warden) tends a sickly Phantump from the Glasswood and gifts a **Miracle Seed** (103).
6. **Juno's errand ("Biscuit"):** Wenna's Skwovet has bolted toward the old Pruett orchard. Juno joins your side.
7. **Ferrymen's Mile (520).** Juno runs the catching tutorial (**Poké Ball ×5**). Fight the early route trainers and climb toward Cliffwatch Steps: the direct inland forest road to Briarwick is corded off by Glasswood frost-vines, routing challengers to the **Accord Proving Ring**.
8. **Windfall Row (521) & The Glassed Orchard (522, `:BLEED`).** Juno stops at the Veil (*"My skin's burning"*). Step inside alone. ☠ **`GO_ORCHARD` "Two in the Orchard"**: if Juno asks you to pull her through, take her hand. Inside: calm the **Glassed Wurmple** (Lv 6, first `:BLEED` battle and Field Notes pop-up), grab the **Glass Apple**, solve the optional **Chime Rows** puzzle for **Bleed Shard #1**, and rescue Biscuit from the glass branch.
9. Exit the Veil for Larch's comedy scene **"Lecture One"** and receive **Field Notes** (`S105`, `JUNO+1`). *Optional:* **Ferrow Lighthouse (105/106)** unlocks — Hesper Vane drops her lamp-rag on seeing you.
10. **Cliffwatch Steps — Kaito's Debut:** Meridian Lattice surveyors clamp a violet-humming **Synchro-Collar** on a distressed Machoke. Warden **Kaito Ren** steps out of the sea-mist with his black-belted **Sawk** and orders the iron off.
11. **Accord Proving Ring (111, Gym 1).** Talk to the courtyard apprentices (they drop the first Marrowgate foreshadowing: Riolu flinches at clanging iron latches; Sawk guards Kaito's door at dusk). Kestrel storms out wearing the **Promise Seal**, warns you that Sawk doesn't drop on one hit, and heads west toward Saltmere.
12. **Gym 1 — Warden Kaito Ren (`:COLOSSEUM`, Singles, Cap 20):** Kaito performs his signature **5-Ball Veteran-Swap** (recalling Machamp, Conkeldurr, Hawlucha, Mienshao and Breloom for five Dojo rookies while veteran Sturdy **Sawk Lv 20** stays on the chalk). Win for the **Promise Seal (Badge 1)**, **TM31 Brick Break / Dojo reward**, and **Level Cap 20 → 30**! Your Badge Case emits its first resonant glass note.
13. **Riolu Reads Silence:** Kaito's Riolu presses a paw against your sternum scar and whines in hushed astonishment — it has never read an Aura like total silence. Kaito asks why you fight, tells you he is transferring south to Nadir's Ironreach Pit before summer, and sends you west along the Strand Road to **Saltmere**.
14. Return Biscuit to Wenna at **Hale Farmhouse (523)** (**Oran Berry ×3**) and sleep in Juno's bed. End-of-chapter cutscene: **Larch's journal** (`V102 = 2`).

### Areas

#### Ferrow's Landing (100)

- **Field:** Beach (`:BEACH`). Interiors: Pokémon Center (101), Mart (102), Tidewatch Station (103), Tidewater Inn (104), Lighthouse 1F & Lamp Room (105/106), Dockmaster's House (107), Quarantine Customs Hall (108).

| Method | Pokémon (levels, rate) |
|---|---|
| Surf (from Badge 7) | Tentacool 19 (35%), Wingull 19 (25%), Finizen 19 (15%), Wailmer 19 (15%), Pelipper 19 (5%), Tentacruel 19 (5%) |
| Old Rod | Magikarp 10–15 (60%), Finneon 10–15 (25%), Tentacool 11–15 (15%) |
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
| Headbutt (low trees) | Pineco 5–8 (40%), Combee 5–8 (30%), Burmy 5–8 (20%), Munchlax 6–8 (5%), Cherubi 5–8 (5%) |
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

**K1 — Kestrel Vane, outside Tidewatch Station** (`RIVAL_KESTREL` v10–12; `can_lose: true`, no field; **enter & win 6v6 to arm the Secret K5 Gauntlet!**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Rookidee | 4 | — | (slot 0) | Peck, Leer |
| Ralts | 4 | — | (slot 0) | Growl, Disarming Voice |
| Poochyena | 4 | — | (slot 0) | Tackle, Howl |
| Wingull | 4 | — | (slot 0) | Growl, Water Gun |
| Skwovet | 4 | — | (slot 0) | Tackle, Tail Whip |
| **Starter**† | 5 | — | (slot 0) | (regenerated for the swapped species) |

*Bag: Potion; IV 10/12.*

- **Hard:** Starly 5, Starter 5 @Oran Berry
- **Casual:** Starter 3

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* Kestrel fields a full 6-Pokémon rookie roster with his starter at Lv 5 and five Lv 4 teammates (`Rookidee, Ralts, Poochyena, Wingull, Skwovet`). Bring a full party of 6 if you want to lock in the **K1 6v6 Snapshot (`SW_K1_WON_6V6`)** for Chapter 12's Secret Dual-Timeline K5 Gauntlet!

**Gym 1 — Warden Kaito Ren** (Fighting, `:COLOSSEUM`, Singles, **Cap 20**, Map 111)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Tyrogue | 17 | Oran Berry | Guts | Fake Out, Mach Punch, Work Up, Tackle |
| Mankey | 17 | Oran Berry | Vital Spirit | Low Kick, Fury Swipes, Leer, Focus Energy |
| Riolu | 18 | Oran Berry | Inner Focus | Counter, Quick Attack, Feint, Metal Claw |
| Pawmo | 18 | Oran Berry | Iron Fist | Arm Thrust, Nuzzle, Mach Punch, Dig |
| Combusken | 19 | Oran Berry | Speed Boost | Double Kick, Flame Charge, Peck, Quick Attack |
| Sawk | 20 | Sitrus Berry | Sturdy | Low Sweep, Rock Tomb, Bulk Up, Double Kick |

*Bag: Potion; IV 14/16/18.*

- **Hard:** Tyrogue 17 @Oran Berry, Mankey 17 @Oran Berry, Riolu 18 @Oran Berry, Pawmo 18 @Oran Berry, Combusken 19 @Oran Berry, Sawk 20 @Sitrus Berry
- **Casual:** Tyrogue 15 @Oran Berry, Mankey 15 @Oran Berry, Riolu 16 @Oran Berry, Pawmo 16 @Oran Berry, Combusken 17 @Oran Berry, Sawk 18 @Sitrus Berry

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
10. **Gym 2 — Pell Playhouse (150 → 154):** Walk up the aisle past three Playhouse performers, pull the curtain rope, and face **Warden Dorian Pell** (`:GRAND_STAGE`, Singles, **Cap 30**, 6-mon with **Meloetta**!). Win for the **Spotlight Seal / Footlight Badge (Badge 2)**, **TM42 Facade**, and **Level Cap 30 → 35**! The Badge Case chimes a **two-note harmonic interval** — unsettling Dorian (*"Under the Blank Plate, nothing is supposed to do ANYTHING."*).
11. **Playhouse Lobby ("Tree #3"):** Comedy scene as Dorian casts and cuts a little brown **Eevee ("Understudy", Lv 10)**, then gifts it to you.
12. **Next morning (Saltmere North Gate):** Dorian tears Queen Maelis's proclamation cleanly in half. North Gate opens onto the Grey Saltings (`V102 = 3`).

### Areas

#### Lacecliff Walk (527)

- **Field:** Beach (`:BEACH`). Shell-gatherers' steps lead down to the tide-pool (*The Tide-Pool Feud*).

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Wingull 13–16 (15%), Pikipek 13–16 (15%), Skwovet 13–16 (12%), Buneary 13–16 (12%), Cutiefly 13–16 (10%), Squawkabilly 14–16 (9%), Minccino 13–16 (9%), Krabby 13–16 (7%), Shellos 13–16 (6%), Hoppip 13–16 (5%) |
| Grass (night) | Hoothoot 13–16 (20%), Skwovet 13–16 (15%), Spinarak 13–16 (15%), Meowth 13–16 (10%), Volbeat 13–16 (10%), Noibat 13–16 (10%), Wingull 13–16 (10%), Krabby 13–16 (10%) |
| Old Rod | Magikarp 13–17 (50%), Wiglett 13–17 (20%), Corphish 13–17 (20%), Finneon 13–17 (10%) |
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

- **Items:** Potion (8,64) · Great Ball (101,18) · Repel (24,24) · Escape Rope (36,15)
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
| Old Rod | Magikarp 15–19 (60%), Finneon 15–19 (25%), Horsea 15–19 (15%) |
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

- **Gifts:** Saltmere Salt (Sella, 144) · Soothe Bell (*Hound Number Three*) · ₽1,500 (*The Inspector's Text*) · Oran Berry ×2 (J1) · TM42 Facade & Eevee "Understudy" (Dorian).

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
| Cottonee | 13 | Oran Berry | Prankster | Fairy Wind, Mega Drain, Grassy Terrain, Stun Spore |
| Petilil | 13 | Oran Berry | Own Tempo | Mega Drain, Growth, Aromatherapy, Stun Spore |
| Bounsweet "Sweetpea" | 13 | Oran Berry | Leaf Guard | Razor Leaf, Rapid Spin, Play Nice, Splash |
| **Starter**† | 15 | Oran Berry | (slot 0) | (regenerated for the swapped species) |

*Bag: Potion; IV 12.*

- **Hard:** Cottonee 13 @Oran Berry, Petilil 13 @Oran Berry, Bounsweet 13 @Eviolite, Fidough 13 @Oran Berry, Starter 15 @Oran Berry
- **Casual:** Bounsweet 11 @Oran Berry, Starter 13 @Oran Berry

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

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
| Chatot | 28 | Sitrus Berry | Tangled Feet | Chatter, Hyper Voice, Encore, Roost |
| Hisuian Zorua | 28 | Sitrus Berry | Illusion | Shadow Ball, Swift, Shadow Sneak, Snarl |
| Ditto | 28 | Quick Powder | Imposter | Transform |
| Kecleon | 29 | Sitrus Berry | Protean | Sucker Punch, Shadow Sneak, Drain Punch, Fake Out |
| Meloetta | 30 | Sitrus Berry | Serene Grace | Relic Song, Hyper Voice, Psyshock, Dazzling Gleam |

*Bag: Super Potion; IV 18/20.*

- **Hard:** Smeargle 26 @Focus Sash, Chatot 29 @Oran Berry, Hisuian Zorua 28 @Synthetic Seed, Ditto 27 @Sitrus Berry, Kecleon 29 @Sitrus Berry, Meloetta 30 @Silk Scarf
- **Casual:** Smeargle 21 @Oran Berry, Chatot 24 @Oran Berry, Hisuian Zorua 24 @Oran Berry, Meloetta 27

*Field note:* `:GRAND_STAGE` amplifies Normal ×1.3–1.5 and sound/dance moves ×1.3–1.5 as applause rises (Opening Night → Encore → Standing Ovation); stalling (`Protect`, `Recover`, `Substitute`) drops applause. Talking to Saltmere's named residents fills the house and turns Standing Ovation to *your* favour!
*Tip:* Dorian is now a full **6-Pokémon theatrical boss at Cap 30**! **Smeargle** leads with Spore/Webs — bring a Lum/Chesto Berry or fast taunt/multi-hit breaker. **Zorua (Illusion)** masks itself as another teammate, **Ditto** copies your setup sweepers (don't over-boost before Ditto is gone!), **Kecleon** shifts types, and **Ace Meloetta (Lv 30)** switches between Aria (Normal/Psychic) and Pirouette (Normal/Fighting) via **Relic Song**! Dark, Bug, Ghost (careful of Zorua/Kecleon's Shadow Sneak) and Fighting (now readily caught via Kaito's coastal/Brinecut pool or Mankey/Machop) carry the show.

### Side quests

- **The Last Plank** (`EL_LAST_PLANK`, The Quiet Way · Rec. Lv 13). the lantern rope (Brother Teasel's hand), the empty ferry berth (100). Unlock: Badges ≥ 1. Every morning a Timburr carries a plank down to the empty berth and nails it in. Every night the tide takes it. Teasel's note: "Help it finish." Reward: Potion ×2; +2 pts.
- **The Tide-Pool Feud** (`EL_TIDE_POOL_FEUD`, The Quiet Way · Rec. Lv 14). Dobbs the shell-gatherer, the shell-gatherers' steps on Lacecliff Walk (527). Unlock: Badges ≥ 1. A Crabrawler and a Clobbopus have been fighting over one rock for three days. The shell-gatherers can't reach the pools. Reward: Super Potion ×2; +2 pts.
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
- **Timburr "Plank"** Lv 13 (Guts): gift, The empty ferry berth, Ferrow's Landing (after Badge 1).
- **Crabrawler** Lv 14 (Iron Fist): battle, The big tide-pool below Lacecliff Walk (after Badge 1).
- **Clobbopus** Lv 14 (Technician): battle, The big tide-pool below Lacecliff Walk (after Badge 1).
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
8. **Gym 3 — Loomhouse Canopy (130/131):** Tamsin's comedy scene **"The Apology Spiral"** in the lobby, web trampoline puzzle in the Canopy, then **Warden Tamsin Loom** (`:SILKWOOD`, **Double Battle**, **Cap 35**). Win for the **Loom Seal / Weft Badge (Badge 3)**, **TM89 U-turn**, and **Level Cap 35 → 40**! The Badge Case plays a three-note chord.
9. **Tamsin's Confession** in the loft: Briarwick faced bankruptcy; she signed Meridian's wire contract for ₽400,000. ⚑ **`:ch2_tamsin`**: *help her confess* (`ACCORD+1`; guild renegotiates a smaller pylon) / *expose her* (`HOLLOW+1 ACCORD+1 MERIDIAN-1`; contract torn up) / *keep her secret* (`MERIDIAN+1`; pylon finishes, costs Tamsin's Act V Consent and arms part of `:RUIN_SEED_BRIARWICK`). Receive **Mother Loom's Shuttle**.
10. **Cutter's House (125):** Receive **HM01 Cut** (usable immediately with 3 badges!).
11. *Optional:* **Upper Lofts (132, 134)** behind Tamsin's ledge (spools, brass Meridian wire, Granny's Knot).
12. **Gossamer Deepwood (525)** through the Cut tree: lantern cocoons, *The Silkthief*, and optional **Shelly cameo** (`FESTIVAL_SHELLY` v1, Double Battle, `S181`) at the dew-pond.
13. **Cocoonfall Hollow (548, `:BLEED`):** Solve the three crystal-silk anchor bridges and battle the multi-bar **Glass Matriarch** (Galvantula). ⚑ **`:ch2_matriarch`**: *soothe* (`RES+1`; wait until dawn) / *silence* (`RES-2 ACCORD+1`; drain the Imprint yourself — paired with `:ch2_tamsin == :keep_secret` this silently arms **Ruin Seed 1 `:RUIN_SEED_BRIARWICK`**!). `S107`, `V105 = 1`: the Glasswood recedes and the corded forest shortcut back to Windfall Row reopens.
14. **Chapter Close:** Rather than staying frozen in Briarwick, **Tamsin joins you and Juno** on the road north to Ebbmouth to learn how Warden Marisol handles Meridian. North Gate opens to Spinners' Rise (`V102 = 4`).

### Areas

#### The Grey Saltings (541)

- **Field:** Beach (`:BEACH`). Door: Brinewife's Rest (542). Secret: the Drowned Lane at night.

| Method | Pokémon (levels, rate) |
|---|---|
| Grass (morning / day) | Nymble 23–26 (13%), Buneary 23–26 (13%), Minccino 23–26 (13%), Crabrawler 23–26 (12%), Tandemaus 23–26 (12%), Squawkabilly 23–26 (12%), Surskit 23–26 (9%), Dwebble 23–26 (4%), Nacli 23–26 (4%), Sandygast 23–26 (4%), Bunnelby 23–26 (4%) |
| Grass (night) | Tarountula 23–26 (17%), Volbeat 23–26 (13%), Spinarak 23–26 (13%), Hoothoot 23–26 (13%), Minccino 23–26 (12%), Tandemaus 23–26 (12%), Illumise 23–26 (8%), Nacli 23–26 (4%), Dwebble 23–26 (4%), Sandygast 23–26 (4%) |
| Surf (from Badge 7) | Tentacool 29 (30%), Wingull 29 (25%), Shellos 29 (25%), Mantyke 29 (15%), Gastrodon 29 (5%) |
| Old Rod | Magikarp 23–27 (50%), Remoraid 23–27 (30%), Finneon 23–27 (20%) |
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
| Old Rod | Magikarp 23–26 (45%), Goldeen 23–26 (30%), Basculin 23–26 (25%) |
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
| Old Rod | Magikarp 24–27 (60%), Goldeen 24–27 (35%), Tympole 24–27 (5%) |
| Good Rod (Ebbmouth, Ch4) | Goldeen 29 (40%), Basculin 29 (25%), Chewtle 29 (20%), Poliwag 29 (10%), Barboach 29 (5%) |
| Super Rod (Rimeholt, Ch11) | Seaking 29 (30%), Whiscash 29 (30%), Drednaw 29 (20%), Gyarados 29 (10%), Basculin 29 (10%) |
| **After Badge 2** (added) | Deerling 17–20 (rare, +4), Hoppip 17–20 (rare, +3); night: Misdreavus 17–20 (rare, +3) |
| **After Badge 3** (added) | Tauros 21–24 (rare, +3), Girafarig 21–24 (rare, +3) |
| **After Badge 4** (added) | Bouffalant 25–28 (rare, +3), Riolu 25–28 (rare, +1) |

- **Items:** Super Potion (118,27) · Poké Ball (4,34) · Great Ball (70,52)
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
| Old Rod | Magikarp 28–32 (50%), Poliwag 28–32 (30%), Goldeen 28–32 (20%) |
| Good Rod (Ebbmouth, Ch4) | Poliwag 30–34 (40%), Goldeen 30–34 (30%), Basculin 30–34 (20%), Lotad 30–34 (10%) |
| Super Rod (Rimeholt, Ch11) | Poliwhirl 34 (30%), Seaking 34 (30%), Basculin 34 (25%), Lombre 34 (15%) |
| **After Badge 3** (added) | Tangela 21–24 (rare, +3), Fomantis 21–24 (rare, +3) |
| **After Badge 4** (added) | Phantump 25–28 (rare, +3), Shiinotic 25–28 (rare, +2) |

- **Items:** Silver Powder (35,5) · Great Ball (3,5) · Ether (16,6) · TM19 Giga Drain (31,2)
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
| Dustox | 22 | Oran Berry | Shield Dust | Gust, Struggle Bug, Poison Powder, Confusion |
| Foongus | 25 | Oran Berry | Effect Spore | Mega Drain, Stun Spore, Growth, Astonish |
| Phantump "Lowmarsh" | 28 | Sitrus Berry | Natural Cure | Branch Poke, Astonish, Leech Seed, Will-O-Wisp |

*Bag: Super Potion; IV 12.*

- **Hard:** Dustox 22 @Oran Berry, Whirlipede 25 @Oran Berry, Foongus 25 @Oran Berry, Phantump 28 @Sitrus Berry
- **Casual:** Dustox 18 @Oran Berry, Phantump 22 @Sitrus Berry

*Tip:* `:SILKWOOD` boosts Bug ×1.5, Grass ×1.2 and Fire ×1.2. Flying and Fire slice straight through Dustox, Foongus and Phantump.

**Gym 3 — Warden Tamsin Loom** (Bug, `:SILKWOOD`, **Double Battle**, **Cap 35**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Joltik | 33 | Oran Berry | Compound Eyes | Electroweb, Absorb, String Shot, Fury Cutter |
| Surskit | 33 | Oran Berry | Swift Swim | Rain Dance, Water Gun, Struggle Bug, Quick Attack |
| Dwebble | 34 | Oran Berry | Sturdy | Smack Down, Rock Tomb, Bug Bite, Fury Cutter |
| Ribombee | 34 | Sitrus Berry | Shield Dust | Pollen Puff, Dazzling Gleam, Stun Spore, Calm Mind |
| Swadloon "Bobbin" | 35 | Telluric Seed | Overcoat | Razor Leaf, Bug Bite, Struggle Bug, Protect |

*Bag: Super Potion; IV 12/20.*

- **Hard:** Joltik 30 @Focus Sash, Surskit 31 @Damp Rock, Vivillon 34 @Silver Powder, Dwebble 32 @Sitrus Berry, Swadloon 35 @Eviolite, Ribombee 35 @Sitrus Berry
- **Casual:** Joltik 27 @Oran Berry, Surskit 28 @Oran Berry, Swadloon 32 @Oran Berry

*Field note:* `:SILKWOOD` boosts Bug ×1.5, Grass ×1.2 and Fire ×1.2; Electroweb is ×1.5 and never misses, and Surskit's **Rain Dance** makes Electric attacks ride the wet silk for extra punch. Three Fire moves burn Silkwood into Wildfire (which rain douses).
*Tip:* Focus down **Joltik** first before it spams sure-hit Electroweb, and watch **Dwebble**'s Rock moves against Fire/Flying partners. **Ribombee** adds fast Fairy/Bug pressure alongside **Swadloon "Bobbin"** (`@Telluric Seed`). Rock and Fire spread moves (`Rock Slide`, `Flame Burst`, `Heat Wave`, `Incinerate`) clean house.

**Boss — The Glass Matriarch** (Galvantula, multi-bar, `:BLEED`, Cocoonfall Hollow 548)

- **Standard:** Lv 20, 2 bars (`Electroweb / Bug Bite / String Shot / Screech`); **Hard:** Lv 22, 3 bars (`Bug Buzz / Sticky Web / Thunder Wave`); **Casual:** Lv 18, 2 bars.
- **Bar Break:** raises Defense +1 and shifts `:BLEED` into `:SILKWOOD` for 3 rounds (sure-hit ×1.5 Electroweb). Pivot to a Ground type or Fire/Rock wall across those three turns.

**Optional Cameo — Shelly (Reborn)** (`FESTIVAL_SHELLY` v1, **Double Battle**, `:SILKWOOD`, Gossamer Deepwood dew-pond, `S181`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Masquerain | 20 | Sitrus Berry | Intimidate | Struggle Bug, Bubble Beam, Quick Attack, Sticky Web |
| Joltik | 20 | Oran Berry | Compound Eyes | Electroweb, Struggle Bug, Bug Bite, Thunder Wave |
| Larvesta | 21 | Oran Berry | Flame Body | Flame Charge, Struggle Bug, Leech Life, String Shot |
| Scyther | 21 | Eviolite | Technician | Fury Cutter, Wing Attack, Quick Attack, Focus Energy |

*Bag: Super Potion; IV 12.*

- **Hard:** Masquerain 20 @Sitrus Berry, Joltik 20 @Oran Berry, Araquanid 21 @Sitrus Berry, Larvesta 21 @Oran Berry, Scyther 21 @Eviolite
- **Casual:** Masquerain 18 @Sitrus Berry, Larvesta 19 @Oran Berry, Scyther 19 @Eviolite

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
6. **K2 — Kestrel Vane** in the tor gap on Gullcry Cliffs (`561`, `:MOUNTAIN`, `S111`). *(Win cleanly to keep your K1–K4 win streak alive for Secret K5!)* Afterwards, ⚑ **`:ch4_kestrel_mourner`**: *kind* (`KESTREL+1`, leaves a note at chapter close) / *blunt* (`KESTREL-2`) / *silent*.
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

- **Items:** Soft Sand (15,61) · Potion (60,91) · Super Potion (24,40) · Repel (70,20)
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

- **Items:** Ice Heal (41,47) · Great Ball (8,34) · Ice Stone (26,33)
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

- **Items:** TM55 Brine (3,26) · Shell Bell (28,26) · Dive Ball (16,16) · Heart Scale (4,15)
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
| Staravia | 21 | Telluric Seed | Intimidate | Wing Attack, Quick Attack, Aerial Ace, Endeavor |
| Sandile | 21 | Oran Berry | Moxie | Bite, Rock Tomb, Sand Tomb, Hone Claws |
| Honedge "Morwen" | 21 | Oran Berry | No Guard | Slash, Shadow Sneak, Aerial Ace, Fury Cutter |
| **Starter**† | 23 | Oran Berry | (slot 0) | (regenerated for the swapped species) |

*Bag: Super Potion; IV 12.*

- **Hard:** Staravia 21 @Telluric Seed, Sandile 21 @Oran Berry, Deino 21 @Oran Berry, Honedge 21 @Eviolite, Starter 23 @Sitrus Berry
- **Casual:** Honedge 19 @Oran Berry, Starter 21 @Oran Berry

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
| Pelipper | 38 | Oran Berry | Keen Eye | Water Gun, Wing Attack, Supersonic, Protect |
| Chinchou | 38 | Oran Berry | Volt Absorb | Water Gun, Spark, Confuse Ray, Supersonic |
| Buizel | 39 | Oran Berry | Swift Swim | Water Pulse, Bite, Quick Attack, Swift |
| Floatzel | 39 | Sitrus Berry | Swift Swim | Aqua Jet, Liquidation, Ice Punch, Crunch |
| Gyarados "Lucky" | 40 | Oran Berry | Intimidate | Whirlpool, Brine, Twister, Bite |

*Bag: Super Potion; IV 12/22.*

- **Hard:** Pelipper 36 @Sitrus Berry, Lanturn 37 @Sitrus Berry, Dewpider 38 @Oran Berry, Floatzel 37 @Oran Berry, Gyarados 40 @Sitrus Berry, Araquanid 39 @Mystic Water
- **Casual:** Pelipper 33 @Oran Berry, Buizel 34 @Oran Berry, Gyarados 37 @Oran Berry

*Field note:* `:WATER_SURFACE` boosts Water ×1.5, boosts Electric ×1.5 against **grounded** targets (Pelipper and Gyarados are airborne, dodging the field bonus, while Chinchou's Volt Absorb heals off Electric!), halves Fire (×0.5), and makes Ground moves and entry hazards fail.
*Tip:* Grass types (`Lilligant`, `Roserade`, `Gogoat`, `Eldegoss`, Grass starters) hit every water threat cleanly; pack Rock or Electric coverage for Pelipper and **Ace Gyarados (Lv 40, Intimidate)** (careful of `Whirlpool` trapping on Water Surface!).

### Side quests

- **Two Hearths, One Pot** (`IS_TWO_HEARTHS`, The Tally · Rec. Lv 16). Brenna and Sigvald, the Two Hearths inn, Frostwick (573). Unlock: Badges ≥ 2. The Two Hearths has two fireplaces, two cooks and one cooking contest that has lasted nineteen years. Both cooks want you to fetch their secret ingredient. Reward: Honey ×3, Lava Cookie ×2; one_pot: Rare Candy; +2 pts.
- **The Oathbound Parcel** (`IS_OATH_PARCEL`, The Tally · Rec. Lv 17). Ingrith, the Half-Tally, Frostwick (573). Unlock: Badges ≥ 2. Carry a sealed oath-parcel from Frostwick to the Net Loft in Ebbmouth. In Isenmar a carried oath is not opened. Not ever. Reward: ₽500; +3 pts.
- **A Deed for the Skald** (`IS_SKALDS_SAGA`, The Tally · Rec. Lv 19). Bersi Gullsong, the Ebbmouth Net Loft (160). Unlock: Badges ≥ 2. The Ebb Guild feast is tonight and Bersi has no new saga. He needs a deed. Any deed. He'll handle the exaggerating. Reward: Mystic Water; bully: MARISOL+1; tall_tale: Potion; +2 pts.
- **The Egg Thief of Gullcry** (`IS_EGG_THIEF`, The Tally · Rec. Lv 24). Old Asta, the egg-gatherers' hut on the Gullcry Cliffs (561). Unlock: Badges ≥ 3. Something is taking eggs off the Gullcry ledges. Old Asta wants it stopped. Then she wants it stopped harder. Reward: ₽1000; let_go: Exp. Candy M ×2, RES+1; +3 pts.
- **The Rehearsal** (`EL_REHEARSAL`, The Quiet Way · Rec. Lv 20). Sister Maelon, the Half-Tally, Frostwick (573). Unlock: Badges ≥ 2. Off the Frostflat Causeway, a stretch of road replays five seconds of a wagon crash, over and over. Something out there is practising a tragedy. Reward: Spell Tag; +3 pts.
- **The Lattice Hums Wrong** (`ZE_LATTICE_HUM`, The Prize Exchange · Rec. Lv 20). Grant Kiosk P-3NNY/2, the tidal Lattice station, Ebbmouth (160). Unlock: Badges ≥ 2. CALL FOR PROPOSALS #0003: ACOUSTIC SURVEY OF THE EBBMOUTH TIDAL LATTICE DURING 'STUTTER EVENTS'. RECORDER PROVIDED. Reward: ₽300; meridian: ₽1500, MERIDIAN+1; guild: MARISOL+1; larch: Exp. Candy S ×2; +3 pts.
- **The Little Crucible** (`AS_LITTLE_CRUCIBLE`, The Trial by Flames · Rec. Lv 21). Sergeant Brakka Emberhide, the Legion recruiting barge, Saltmere harbour (146). Unlock: Badges ≥ 2. WRIT OF FLAME: three bouts, back to back, no healing. Then the barge's mascot. Win and the Legion respects you. Lose and the Legion respects you less. Reward: ₽1200, Quick Claw; +3 pts.
- **The Drowned Note** (`IS_OCTAVE_DROWNED_NOTE`, The Tally · Rec. Lv 22). Aria of the Octave, the river steps, Ebbmouth; the Mill Quay wheel (167) (160). Unlock: Badges ≥ 2. A singer's Vaporeon melted into the Ebb when the river stuttered and hasn't come out. She can still hear it, sometimes. Reward: ₽1200, Shell Bell; +3 pts.
- **Bracken Comes In** (`EL_DROVERS_BELL`, The Quiet Way · Rec. Lv 21). the old drover, the Wolfsrime, by the cold kiln (579). Unlock: Badges ≥ 2. Every autumn the old drover's da rang the bell on the Wolfsrime to call his dog in off the fell. The last autumn, Bracken never came. Something still answers the bell. Reward: TM65 Shadow Claw; +2 pts.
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

**Mega Stones and Z-Crystals (hum and wait until Badge 13 Ring-Day):**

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
| The Reedholms (580) | Water Surface (`:WATER_SURFACE`) | Grass: Lotad 32–36, Psyduck 32–36, Buizel 32–36, Azurill 32–36, Croagunk 33–37, Shellos 32–36, Surskit 32–36, Wiglett 32–36, Tympole 32–36, Wooper 32–36; Surf: Lotad 39, Wooper 39, Surskit 39, Tympole 39, Palpitoad 39; Old Rod: Magikarp 31–36, Goldeen 31–36, Barboach 31–36, Tympole 31–36; Good Rod: Basculin 34–39, Goldeen 34–39, Chewtle 34–39, Stunfisk 34–39, Barboach 34–39 |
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
| Lumen City - Lowlight (181) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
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

**Mega Stones and Z-Crystals (hum and wait until Ring-Day):**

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
5. **Gym 5 — Lumen Circuit Gym (190–193, `:NEON_GRID` emergency half-light):** Solve the conduit-routing puzzles across Switchroom (190), Breadboard Hall (191) and Live Wire Hall (192) to reach The Core (193), where the Zap Plate's cradle stands cold and empty. Beat **Warden Rook Calder** (Cap 44) for the **Volt Seal / Arclight Badge (Badge 5)**, **TM43 Volt Switch**, **TM70 Flash** (usable immediately with 5 badges!), and **Level Cap 44 → 48**!
6. **Rooftop Lookout (182, `CB_ROOK_TAMSIN_2`):** Quiet farewell: Tamsin returns to Briarwick ready to face her village; Rook pulls on a plain hooded jacket and joins **PC + Juno** for the road north onto the Meridian Mainline (`V102 = 7`).

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| Lumen City - Concourse (180) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
| Lumen City - Lowlight (181) | Neon Grid (`:NEON_GRID`) | _no wild encounters_ |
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
| Luxio | 42 | Magnet | Intimidate | Spark, Bite, Charge, Roar |
| Electabuzz | 42 | Synthetic Seed | Static | Shock Wave, Low Sweep, Quick Attack, Charge |
| Toxtricity | 43 | Oran Berry | Punk Rock | Shock Wave, Venoshock, Eerie Impulse, Charge |
| Pawmot | 43 | Sitrus Berry | Volt Absorb | Thunder Punch, Close Combat, Ice Punch, Fake Out |
| Rotom (Wash Rotom) "Camera" | 44 | Sitrus Berry | Levitate | Shock Wave, Hex, Hydro Pump, Thunder Wave |

*Bag: Super Potion, Super Potion; IV 18/22.*

- **Hard:** Luxio 43 @Sitrus Berry, Electabuzz 43 @Synthetic Seed, Heliolisk 43 @Sitrus Berry, Toxtricity 44 @Throat Spray, Rotom (Wash Rotom) 44 @Sitrus Berry, Pawmot 44 @Focus Sash
- **Casual:** Luxio 39 @Magnet, Toxtricity 40 @Oran Berry, Rotom (Wash Rotom) 41 @Sitrus Berry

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

**Mega Stones and Z-Crystals (hum and wait until Ring-Day):**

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
- **Badge / Seal:** **Volt Seal / Arclight Badge (Badge 5)**. **TM43 Volt Switch** and **TM70 Flash**.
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
6. **Ossuary Mouth:** Comedy scene **"Lecture, Archaeological"**, then **K3 — Kestrel Vane** (`:DESERT`, `S117`). *(Win cleanly to keep your K1–K4 win streak intact for Secret K5!)* Afterwards, ⚑ **`:ch6_kestrel_rumor`**: *encourage* (`KESTREL+2` now, `KESTREL-3` at Ironreach) / *warn* (`KESTREL-1` now, `KESTREL+2` at Ironreach) / *silent*.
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

- **Items:** Telluric Seed (7,9) · Soft Sand (28,9) · Dusk Ball (8,22) · Rare Bone (27,22)
- **Hidden items:** Star Piece (bone rib socket, 18,12)
- **Trainers** (Standard; Hard +1, Casual −1):
    - **Pokémon Ranger Edmund**: Palpitoad 43, Marshtomp 44, Quagsire 45, Whiscash 46
    - **Lass Marjory**: Pidgeotto 44, Alolan Diglett 44, Tranquill 45, Vigoroth 46

### Key battles

**Gym 6 — Warden Sahar Ostrand** (Ground, `:DESERT`, Singles, **Cap 48**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Hippopotas | 46 | Smooth Rock | Sand Stream | Sand Tomb, Bite, Yawn, Stealth Rock |
| Dugtrio | 46 | Focus Sash | Sand Veil | Dig, Sucker Punch, Rock Slide, Bulldoze |
| Sandaconda | 46 | Telluric Seed | Sand Spit | Bulldoze, Brutal Swing, Glare, Rock Tomb |
| Krokorok | 47 | Eviolite | Moxie | Crunch, Dig, Sand Tomb, Fire Fang |
| Excadrill | 47 | Sitrus Berry | Sand Rush | Drill Run, Iron Head, Rock Slide, Rapid Spin |
| Claydol "Effigy" | 48 | Soft Sand | Levitate | Earth Power, Extrasensory, Ancient Power, Rapid Spin |

*Bag: Super Potion, Super Potion; IV 18/20.*

- **Hard:** Hippopotas 47 @Smooth Rock, Dugtrio 46 @Focus Sash, Sandaconda 48 @Telluric Seed, Krokorok 48 @Eviolite, Claydol 48 @Sitrus Berry, Excadrill 48 @Soft Sand
- **Casual:** Hippopotas 43 @Smooth Rock, Krokorok 44 @Eviolite, Claydol 45 @Soft Sand

*Field note:* `:DESERT` boosts Ground & Fire ×1.2, weakens Water (×0.8) and Ice (×0.75), activates sand abilities automatically, and lets Ground types burrow (special attacks deal ×0.67). Rain or three Water moves flip it into a **Superbloom**!
*Tip:* Bring **physical** Grass and Water attackers (`Tsareena`, `Floatzel`, `Gyarados`, `Breloom`, `Golisopod`, `Rillaboom`) to bypass the special-damage burrow penalty. **Hippopotas** sets hazards & sand, **Dugtrio** holds Focus Sash, **Excadrill** hits like a truck under Sand Rush, and **Ace Claydol "Effigy" (Lv 48)** floats above Ground moves.

**K3 — Kestrel Vane, Ossuary Skull Gate** (`:DESERT`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staravia | 33 | Sharp Beak | Intimidate | Aerial Ace, Quick Attack, Take Down, Double Team |
| Scyther | 33 | Eviolite | Technician | Aerial Ace, Bug Bite, Quick Attack, Swords Dance |
| Krokorok | 33 | Soft Sand | Moxie | Crunch, Dig, Sand Tomb, Swagger |
| Doublade "Morwen" | 34 | Eviolite | No Guard | Slash, Shadow Sneak, Iron Head, Aerial Ace |
| **Starter**† | 35 | Oran Berry | (slot 0) | (regenerated for the swapped species) |

*Bag: Hyper Potion, Hyper Potion; IV 18.*

- **Hard:** Staravia 34 @Sharp Beak, Scyther 34 @Eviolite, Krokorok 34 @Eviolite, Doublade 35 @Eviolite, Starter 35 @Sitrus Berry
- **Casual:** Staravia 31 @Sharp Beak, Doublade 32 @Eviolite, Starter 33 @Oran Berry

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

**Mega Stones and Z-Crystals (hum and wait until Ring-Day):**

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
6. **Gym 7 — Mirefen Infirmary Arena (230–234):** Solve the dosage/pipe-balancing puzzle and defeat **Warden Dr. Corvin Mott** (`:CORROSIVE_MIRE`, **Double Battle**, **Cap 52**). Win the **Vial Seal / Remedy Badge (Badge 7)**, **TM84 Poison Jab**, **HM03 Surf** (from the Mirefen ferrymen, usable immediately with 7 badges!), and **Level Cap 52 → 56**!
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
    - **Apostate Wick**: Chimecho 46, Bronzong 46, Musharna 47, Gardevoir 47, Dusclops 48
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
| Whimsicott | 33 | Sitrus Berry | Prankster | Leech Seed, Energy Ball, Misty Terrain, Moonblast |
| Floette (White Flower) "Everbloom" | 33 | Sitrus Berry | Flower Veil | Petal Blizzard, Magical Leaf, Wish, Fairy Wind |
| Lilligant | 33 | Miracle Seed | Own Tempo | Energy Ball, Teeter Dance, Sleep Powder, Quiver Dance |
| Steenee "Sweetpea" | 34 | Eviolite | Leaf Guard | Razor Leaf, Stomp, Rapid Spin, Play Nice |
| **Starter**† | 35 | Oran Berry | (slot 0) | (regenerated for the swapped species) |

*Bag: Hyper Potion, Hyper Potion; IV 18.*

- **Hard:** Whimsicott 34 @Sitrus Berry, Floette (White Flower) 34 @Sitrus Berry, Lilligant 34 @Miracle Seed, Steenee 35 @Eviolite, Starter 35 @Sitrus Berry
- **Casual:** Whimsicott 31 @Sitrus Berry, Steenee 32 @Eviolite, Starter 33 @Oran Berry

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Field note:* `:CORROSIVE_MIRE` adds Poison typing to Grass moves and lets Poison hit Steel super effectively, though Juno's Whimsicott may cleanse the mire with `Misty Terrain`. Fire and Flying answer her cleanly.

**Brother Wick** (`HOLLOW_WICK`, Weeping Fen, if not talked down)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Chimecho | 46 | Sitrus Berry | Levitate | Heal Bell, Echoed Voice, Extrasensory, Yawn |
| Bronzong | 46 | Sitrus Berry | Levitate | Gyro Ball, Extrasensory, Confuse Ray, Safeguard |
| Musharna | 47 | Sitrus Berry | Forewarn | Dazzling Gleam, Psybeam, Moonlight, Yawn |
| Gardevoir | 47 | Sitrus Berry | Synchronize | Dazzling Gleam, Psychic, Heal Pulse, Calm Mind |
| Dusclops "Sexton" | 48 | Eviolite | Pressure | Night Shade, Shadow Sneak, Will-O-Wisp, Pain Split |

*Bag: Hyper Potion, Hyper Potion; IV 18.*

- **Hard:** Chimecho 47 @Sitrus Berry, Bronzong 47 @Sitrus Berry, Musharna 48 @Sitrus Berry, Gardevoir 48 @Sitrus Berry, Dusclops 48 @Eviolite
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
| Galarian Weezing | 49 | Black Sludge | Levitate | Strange Steam, Sludge, Heat Wave, Protect |
| Amoonguss | 50 | Black Sludge | Effect Spore | Giga Drain, Clear Smog, Stun Spore, Protect |
| Crobat | 50 | Synthetic Seed | Inner Focus | Cross Poison, Wing Attack, Bite, Tailwind |
| Salazzle | 50 | Black Sludge | Corrosion | Fake Out, Venoshock, Heat Wave, Protect |
| Drapion | 51 | Sitrus Berry | Battle Armor | Cross Poison, Knock Off, Earthquake, Protect |
| Toxapex "Ward" | 52 | Black Sludge | Merciless | Venoshock, Scald, Baneful Bunker, Recover |

*Bag: Hyper Potion, Hyper Potion; IV 18/24.*

- **Hard:** Galarian Weezing 51 @Black Sludge, Amoonguss 52 @Black Sludge, Crobat 51 @Synthetic Seed, Salazzle 51 @Black Sludge, Drapion 52 @Life Orb, Toxapex 52 @Rocky Helmet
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
2. **Cindervault (240–249):** Comedy scene **"The Hug"** with **Warden Brann Holloway**; meet **Dominar Hrothgar** and **Sigrun Ashfall** in Hearthguild Hall (244).
3. **The Caldera Crisis (Slag Ward 249 & Tap Chamber 255):** `Prismfall.checkpoint`. Dr. Percival Quent taps the magma pipe while Brother Wick pulls a sluice hose and a Hammer zealot brandishes a **Plate Splitter**. ☠ **`GO_LET_THEM_LISTEN` "Let Them Listen"**: take the zealot's Plate Splitter and trigger it on the conduit! Knock it clear instead, battle **Dr. Quent** (`MERIDIAN_QUENT` v0) and calm the enraged caldera surge. ⚑ **`:ch8_caldera`**: *vent* (`HOLLOW+2 MERIDIAN-1 RES+1`) / *dampers* (`MERIDIAN+2 VOSS+1 RES-1`) / *shutdown* (`ACCORD+2 MERIDIAN-3`). ⚑ **`:ch8_lightstone`**: give the Light Stone to *Hearthguild* / *Wyrmrest* (`SIGRUN+2 ACCORD+1`, helps sway Hrothgar in Ch19!) / *Dominar* (`SIGRUN-2 ACCORD-1`, costs Brann's Consent; combined with `:ch8_caldera == :dampers` this silently arms **Ruin Seed 5 `:RUIN_SEED_CALDERA`**!).
4. **Gym 8 — Cindervault Foundry (250–253):** Solve the pour-and-quench crucible puzzle and defeat **Warden Brann Holloway** (`:VOLCANIC`, Singles, **Cap 56**, **Mega Camerupt**!). Win the **Anvil Seal (Badge 8)**, **TM35 Flamethrower**, and **Act III Level Cap 56 → 60**! Over drinks afterward, Brann lets slip that he reset the Sovereign's Crown stone ten years ago and it was smaller than it should have been.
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
| Leechman's Walk (640) | Corrosive Mire (`:CORROSIVE_MIRE`) | Grass: Ekans 44–48, Gulpin 44–48, Stunky 44–48, Salandit 44–48, Bellsprout 44–48, Foongus 44–48, Shroodle 44–48, Toedscool 44–48, Croagunk 44–48, Seviper 44–48, Zangoose 44–48, Lombre 44–48, Carnivine 45–48; Surf: Wooper 44–49, Lombre 44–49, Skrelp 44–49, Mareanie 44–49, Quagsire 44–49; Old Rod: Magikarp 43–47, Qwilfish 43–47; Good Rod: Qwilfish 44–48, Skrelp 44–48, Corphish 44–48 |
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
| The Long Drop (672) | Scrapyard (`:SCRAPYARD`) | _no wild encounters_ |
| The Wyrmtongue (673) | Volcanic (`:VOLCANIC`) | _no wild encounters_ |
| Ironreach (260) | New Moon (`:NEW_MOON`) | _no wild encounters_ |
| The Iron Pit (263) | Colosseum (`:COLOSSEUM`) | _no wild encounters_ |
| The Reliquary (264) | none | _no wild encounters_ |
| Old Aurel Shafts (265) | none | _no wild encounters_ |

**Compiled map pickups & route trainers:**

**Leechman's Walk (640):**

- **Items:** Black Sludge (17,23) · Net Ball (49,41) · Full Heal (71,24)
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

- **Items:** TM26 Earthquake (16,25) · Star Piece (16,23)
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

- **Items:** Fire Stone (22,65) · Ground Gem (104,65) · Hyper Potion (53,32) · Dusk Ball (112,26)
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
| Bronzong | 50 | Damp Rock | Heatproof | Rain Dance, Gyro Ball, Extrasensory, Confuse Ray |
| Magneton | 50 | Eviolite | Sturdy | Thunder, Flash Cannon, Thunder Wave, Rain Dance |
| Castform | 51 | Sitrus Berry | Forecast | Rain Dance, Weather Ball, Thunder, Ice Beam |
| Rotom (Wash Rotom) | 51 | Sitrus Berry | Levitate | Hydro Pump, Thunder, Rain Dance, Hex |
| Porygon2 "Probe" | 52 | Eviolite | Download | Tri Attack, Ice Beam, Thunderbolt, Recover |

*Bag: Hyper Potion, Hyper Potion; IV 24.*

- **Hard:** Bronzong 51 @Damp Rock, Magneton 51 @Eviolite, Castform 52 @Sitrus Berry, Rotom (Wash Rotom) 52 @Sitrus Berry, Porygon2 52 @Eviolite
- **Casual:** Bronzong 48 @Sitrus Berry, Magneton 48 @Sitrus Berry, Porygon2 50 @Sitrus Berry

*Field note:* His Bronzong's Damp Rock Rain Dance acts as "the dampers", quenching `:VOLCANIC` into `:ASHEN_WASTE` (Cinderglass).

**Gym 8 — Warden Brann Holloway** (Fire, `:VOLCANIC`, Singles, **Cap 56**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Torkoal | 53 | Sitrus Berry | Drought | Lava Plume, Earth Power, Will-O-Wisp, Clear Smog |
| Camerupt | 54 | Cameruptite | Magma Armor | Lava Plume, Earth Power, Rock Slide, Amnesia |
| Magmortar | 54 | Charcoal | Flame Body | Flamethrower, Thunderbolt, Clear Smog, Confuse Ray |
| Arcanine | 55 | Sitrus Berry | Intimidate | Flare Blitz, Crunch, Extreme Speed, Roar |
| Ceruledge | 55 | Sitrus Berry | Flash Fire | Bitter Blade, Shadow Claw, Shadow Sneak, Swords Dance |
| Coalossal "Anvil" | 56 | Sitrus Berry | Steam Engine | Tar Shot, Heat Crash, Smack Down, Rock Slide |

*Bag: Mega Ring, Hyper Potion, Hyper Potion; IV 24/26.*

- **Hard:** Torkoal 55 @Heat Rock, Camerupt 55 @Cameruptite, Centiskorch 55 @Charcoal, Magmortar 56 @Elemental Seed, Arcanine 56 @Sitrus Berry, Coalossal 56 @Weakness Policy
- **Casual:** Torkoal 51 @Sitrus Berry, Magmortar 52 @Charcoal, Arcanine 52 @Sitrus Berry, Coalossal 53 @Sitrus Berry

*Field note:* `:VOLCANIC` boosts Fire ×1.5, weakens Ice ×0.5, superheats Rock moves, and lets quakes prime an end-of-round eruption. **Mega Camerupt** (your first NPC Mega Evolution!) primes the volcano when it Mega Evolves. Two big Water/Ice hits, Rain, or Sand quench the floor into **Cinderglass (`:ASHEN_WASTE`)**, where Coalossal "Anvil" still thrives!
*Tip:* Bring Water and Ground (`Surf`, `Scald`, `Earth Power`, `Earthquake`), quench the volcano early so Torkoal/Arcanine/Ceruledge lose their ×1.5 Fire nuke, and don't let **Ace Coalossal (Lv 56)** trigger Steam Engine or Weakness Policy recklessly.

**K4 — Kestrel Vane, Ironreach Open Final** (`:COLOSSEUM`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 41 | Sharp Beak | Intimidate | Close Combat, Aerial Ace, Retaliate, Quick Attack |
| Krookodile | 41 | Sitrus Berry | Intimidate | Crunch, Earthquake, Rock Slide, Swagger |
| Scizor | 41 | Metal Coat | Technician | Bullet Punch, X-Scissor, Aerial Ace, Swords Dance |
| Doublade "Morwen" | 42 | Eviolite | No Guard | Night Slash, Shadow Claw, Iron Head, Swords Dance |
| **Starter**† | 42 | Sitrus Berry | (slot 0) | (regenerated for the swapped species) |

*Bag: Hyper Potion, Hyper Potion; IV 24.*

- **Hard:** Staraptor 42 @Choice Band, Zweilous 41 @Eviolite, Krookodile 42 @Life Orb, Scizor 42 @Life Orb, Doublade 43 @Eviolite, Starter 43 @Life Orb
- **Casual:** Staraptor 37 @Sharp Beak, Scizor 37 @Metal Coat, Doublade 38 @Eviolite, Starter 38 @Sitrus Berry

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* Don't feed `:COLOSSEUM` knockouts early to **Staraptor** or **Krookodile**; Fire answers **Scizor** and Eviolite **Doublade** cleanly.

**Sable & Hammer Captain Brisk** (Tag Battle with Kestrel, `:COLOSSEUM`)

- **Sable:** Skuntank 54 @Sitrus Berry, Toxicroak 55 @Black Sludge, Drapion 56 @Scope Lens (chase battle uses Drapion 56 @Scope Lens)
- **Brisk:** Mightyena 53 @Sitrus Berry, Banette 54 @Spell Tag, Scolipede 55 @Sitrus Berry

**The Mourner (Rowan Ashby)** (`HOLLOW_MOURNER`, Ironreach Reliquary 264, `:COLOSSEUM` → `:BLEED`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Shiftry | 55 | Sitrus Berry | Chlorophyll | Fake Out, Leaf Blade, Sucker Punch, Protect |
| Cacturne | 55 | Sitrus Berry | Water Absorb | Spiky Shield, Payback, Seed Bomb, Leech Seed |
| Gourgeist | 55 | Leftovers | Frisk | Seed Bomb, Shadow Sneak, Will-O-Wisp, Leech Seed |
| Trevenant "Glasswood" | 56 | Sitrus Berry | Harvest | Horn Leech, Shadow Claw, Will-O-Wisp, Protect |

*Bag: Hyper Potion, Hyper Potion; IV 24.*

- **Hard:** Shiftry 56 @Focus Sash, Cacturne 56 @Sitrus Berry, Gourgeist 56 @Leftovers, Trevenant 56 @Sitrus Berry
- **Casual:** Shiftry 51 @Sitrus Berry, Trevenant 52 @Sitrus Berry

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
6. **Gym 9 — Heartgarden Gym (`290–294`, J3):** Defeat **Warden Juno Hale** (`:FLOWER_GARDEN`, Singles, **Cap 60**, `S125`). Win the **Bloom Seal (Badge 9)**, **TM53 Energy Ball**, and **Level Cap 60 → 64**!
7. **Juno's First Act & Royal Chase (682):** Juno rejects Meridian's Lattice and orders the Thornguard out; under the Bride Tree she opens **`EL_BRIDE_TREE_HEART`** (**Venusaurite**). The **Royal Chase (682)** opens (`S126`, comedy scene *"The Royal We"*). ⚑ **`:ch10_succession_stance`**: press asks who should own the Plates (*Accord* / *Kingdoms* / *Nobody* `HOLLOW+1 VALEN-1 RES+1`). `V102 = 11`.

### Areas

| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|
| The Tailings (692) | Scrapyard (`:SCRAPYARD`) | _no wild encounters_ |
| The Rootdeep (680) | Cave (`:CAVE`) | Cave: Machoke 52–56, Gurdurr 52–56, Scraggy 52–56, Foongus 52–56, Parasect 52–56, Shiinotic 52–56, Golbat 52–56, Amoonguss 52–56, Breloom 52–56, Toxicroak 52–56, Liepard 52–56, Toedscruel 52–56, Bramblin 52–56, Drapion 53–56, Mabosstiff 52–56 |
| Lanternroot (690) | Cave (`:CAVE`) | _no wild encounters_ |
| Prism Falls (681) | Rainbow (`:RAINBOW`) | Grass: Swirlix 54–58, Spritzee 54–58, Clefairy 54–58, Jigglypuff 54–58, Impidimp 54–58, Altaria 54–58, Jumpluff 54–58, Milcery 54–58, Chimecho 54–58, Klefki 54–58, Girafarig 54–58, Sawsbuck 54–58, Ribombee 54–58, Togepi 54–58, Snorlax 55–58; Surf: Poliwhirl 54–58, Golduck 54–58, Floatzel 54–58, Azumarill 54–58, Masquerain 54–58; Old Rod: Magikarp 43–53, Goldeen 43–53; Good Rod: Goldeen 53–58, Poliwhirl 53–58, Seaking 53–58, Dratini 53–58 |
| The Briarway (693) | Fairy Tale (`:FAIRY_TALE`) | _no wild encounters_ |
| Grudgestone Quarry (684) | Cave (`:CAVE`) | Cave: Machoke 53–57, Gurdurr 53–57, Scraggy 53–57, Boldore 53–57, Graveler 53–57, Mienfoo 53–57, Pawniard 53–57, Pawmo 53–57, Croagunk 53–57, Glimmet 53–57, Hariyama 53–57, Stonjourner 54–57, Jangmo-o 53–57 |
| Grudgestone Quarry B1F (685) | Cave (`:CAVE`) | Cave: Pawniard 55–58, Machoke 55–58, Gurdurr 55–58, Graveler 55–58, Scrafty 55–58, Mienfoo 55–58, Toxicroak 55–58, Mabosstiff 55–58, Onix 55–58, Jangmo-o 55–58, Pupitar 55–58, Skuntank 55–58, Glimmora 55–58, Hakamo-o 55–58 |
| Echo Coliseum (688) | The Bleed (`:BLEED`) | Grass: Falinks 56–59, Hitmonlee 56–59, Hitmonchan 56–59, Hitmontop 56–59, Passimian 56–59, Medicham 56–59, Mienshao 58–59, Pangoro 56–59, Crabominable 56–59, Sawk 56–59, Throh 56–59, Grapploct 56–59, Annihilape 56–59, Lucario 56–59, Sirfetch'd 56–59 |
| Hollow Sanctuary (698) | Silkwood (`:SILKWOOD`) | _no wild encounters_ |
| Meridian Black Site (699) | Factory (`:FACTORY`) | _no wild encounters_ |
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

- **Items:** Prism Scale (27,17) · Max Potion (114,63) · Pixie Plate (14,61)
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

- **Items:** TM80 Rock Slide (10,9) · Hard Stone (8,12) · Dusk Ball (46,33)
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

**The Heartgarden (294):**

- **Items:** Miracle Seed (34,27) · Max Ether (6,13)

**Verdance - Rootward (296):**

- **Items:** Cleanse Tag (9,27) · Full Heal (38,15)
- **Hidden items:** Big Root (24,27)

**The Royal Chase (682):**

- **Items:** Fairy Feather (44,36) · Leaf Stone (12,22) · Silk Scarf (20,51) · Ultra Ball (73,49)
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

**Boss — The Loyal Three** (`LOYAL_THREE_OKIDOGI` Lv 48, `LOYAL_THREE_MUNKIDORI` Lv 49, `LOYAL_THREE_FEZANDIPITI` Lv 50; multi-bar sequence on `:BLEED`, uncatchable; Ogerpon partners with you if `:ch10_ogre == :ogre`). Bring Ground, Psychic and Steel coverage.

**Gym 9 — Warden Juno Hale (`J3`)** (Grass, `:FLOWER_GARDEN`, Singles, **Cap 60**, `LEADER_JUNO` v30–32)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Whimsicott | 58 | Telluric Seed | Prankster | Leech Seed, Growth, Energy Ball, Moonblast |
| Florges (White Flower) "Everbloom" | 58 | Sitrus Berry | Flower Veil | Moonblast, Petal Blizzard, Grassy Terrain, Wish |
| Lilligant | 59 | Miracle Seed | Own Tempo | Petal Dance, Giga Drain, Aromatherapy, Quiver Dance |
| **Starter**† | 59 | Sitrus Berry | (slot 0) | (regenerated for the swapped species) |
| Tsareena "Sweetpea" | 60 | Sitrus Berry | Queenly Majesty | Trop Kick, Play Rough, Acrobatics, U-turn |

*Bag: Hyper Potion, Hyper Potion; IV 24.*

- **Hard:** Whimsicott 59 @Telluric Seed, Florges (White Flower) 59 @Sitrus Berry, Roserade 59 @Miracle Seed, Lilligant 60 @Miracle Seed, Starter 60 @White Herb, Tsareena 60 @Life Orb
- **Casual:** Whimsicott 55 @Leftovers, Lilligant 56 @Miracle Seed, Starter 56 @Sitrus Berry, Tsareena 57 @Sitrus Berry

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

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

**Mega Stones and Z-Crystals (hum and wait until Ring-Day):**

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
4. **The Thaw & Kyogre (`S128`, `S129`):** Heat-tower fracture alarms scream at night. Fight Directorate officers beside Juno while ice cracks (`:FROZEN_LAKE → :WATER_SURFACE`). ☠ **`GO_THIN_ICE` "Thin Ice"**: go back onto cracking ice for the technician's data core. When Lake Rime breathes, ☠ **`GO_WEATHER` "Weather"**: choose *"Fight it now"* against an unwinnable Lv 80 Kyogre! Sprint to the heat-tower platform instead and battle **Boss Kyogre** (`KYOGRE_ISENMAR`, 3 bars, `:FROZEN_LAKE → :WATER_SURFACE`; calmed on Harmony lean).
5. **Gym 10 — Lake Hall Surviving Glacier Shelf (`310–316`):** Solve the cracked-ice sliding & block-plugging puzzle and defeat **Warden Anja Sorrel** (`:FROZEN_LAKE`, Singles, **Cap 64**, **Mega Glalie**!). Win the **Rime Seal (Badge 10)**, **TM13 Ice Beam**, **TM100 Rock Climb** (from the ice-climbers, usable immediately with 10 badges!), the **Super Rod** (from the ice-fisher), and **Level Cap 64 → 68**!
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

- **Items:** Net Ball (58,17) · Big Root (12,49) · Honey (64,41)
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

- Lv 55 boss scaling (Casual 2 bars / Standard & Hard 3 bars). **Break 1:** cracks `:FROZEN_LAKE → :WATER_SURFACE`, learns Water Spout, Sp. Atk +1. **Break 2:** Primal Reversion (`Primordial Sea` nullifies Fire!), Origin Pulse. Last bar calms cleanly on Harmony Resonance. *Tip:* Electric and Grass carry the fight cleanly.

**Gym 10 — Warden Anja Sorrel** (Ice, `:FROZEN_LAKE`, Singles, **Cap 64**)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Alolan Ninetales | 61 | Sitrus Berry | Snow Warning | Aurora Veil, Ice Beam, Moonblast, Freeze-Dry |
| Cloyster | 62 | White Herb | Skill Link | Shell Smash, Icicle Spear, Razor Shell, Ice Shard |
| Glalie | 62 | Glalitite | Inner Focus | Double-Edge, Ice Shard, Crunch, Taunt |
| Walrein | 63 | Sitrus Berry | Thick Fat | Ice Beam, Brine, Encore, Protect |
| Avalugg | 63 | Sitrus Berry | Sturdy | Avalanche, Body Press, Rapid Spin, Recover |
| Mamoswine "Matriarch" | 64 | Elemental Seed | Thick Fat | High Horsepower, Icicle Crash, Ice Shard, Knock Off |

*Bag: Mega Ring, Full Restore, Full Restore; IV 24.*

- **Hard:** Alolan Ninetales 63 @Light Clay, Cloyster 63 @White Herb, Glalie 64 @Glalitite, Walrein 64 @Leftovers, Avalugg 64 @Rocky Helmet, Mamoswine 64 @Life Orb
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

**Mega Stones and Z-Crystals (hum and wait until Ring-Day):**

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
- **K5 & The Secret Dual-Timeline Gauntlet ("The Blades That Remember").** In the Dead-Letter Archive (`334`), Kestrel — wearing Meridian's Resonance Gauntlet — raids Morwen's dead letters to `"I."` (⚑ `:ch12_letter`, `S133`). **If you met the three secret prerequisites, Standard K5 transforms into the iconic 2-Phase Dual-Timeline Gauntlet (`117_Boss_KestrelK5Memory.rb`), rewarding the SOLE Life Orb in Prismfall and unlocking the true best ending `END_GOLDEN_DAWN`!**

### Order of events

1. **The Tetherline (732, Altarianite!)** & **Cloudstair (724–726, Rock Climb; hidden Flyinium Z at Summit 726!)** up into **Skyreach (320–326)**.
2. Meet fugitive **Professor Larch** and **Warden Odessa Gale** in Gale Post Hall (325). Comedy scene **"Flight Safety"** before the raid.
3. **Gym 11 — Gale Post Gym (`330–334`):** Solve the wind-vane and mail-sack gust puzzles and defeat **Warden Odessa Gale** (`:STORMFRONT`, **Double Battle**, **Cap 68**, **Mega Pidgeot**!). Win the **Gale Seal (Badge 11)**, **TM51 Roost**, **HM05 Waterfall** (from the sky-river guides, usable immediately with 11 badges!), and **Level Cap 68 → 72**!
4. **The Larch Papers & Stormwatch Raid (`744–746`):** Larch broadcasts her findings; Kroll's hidden **Plate Splitter** shatters the relay mast (grab the **Splitter Casing** from the debris — crucial for turning Commander Marchetti in Ch14!). Battle **Director Helene Marchetti** (`MERIDIAN_MARCHETTI` v0, **Mega Manectric**) on the catwalks (`:STORMFRONT`) while Odessa flies Larch to Cragholm. Your Meridian Fellowship pings `SUSPENDED`.
5. **Dead-Letter Archive (`334`) — K5 (or Secret Dual-Timeline K5 Gauntlet!):** Face Kestrel (`:STORMFRONT`). Afterward, one letter drops from his stolen bundle (*"I. — You must not let the child come back... I'll carry the name. — M."*). ⚑ **`:ch12_letter`**: *keep it* (helps reach Kestrel in Ch21) / *send to Kestrel* (`KESTREL+3 YSOLDE+1`) / *burn it* (`RES-2 YSOLDE-2`; **costs Odessa's Act V Consent!**). `S133`.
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
    - **Iron Marshal Helene**: Mabosstiff 66, Manectric 67, Arcanine 67, Corviknight 68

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
| Pelipper | 65 | Sitrus Berry | Keen Eye | Tailwind, Wide Guard, Air Slash, Scald |
| Noivern | 66 | Life Orb | Infiltrator | Hurricane, Hyper Voice, Air Slash, Sunny Day |
| Pidgeot "Post" | 66 | Pidgeotite | Big Pecks | Hurricane, Heat Wave, Roost, Protect |
| Oricorio (Pom-Pom Style) | 67 | Elemental Seed | Dancer | Revelation Dance, Air Slash, Helping Hand, Roost |
| Kilowattrel | 67 | Sharp Beak | Wind Power | Thunderbolt, Air Slash, Volt Switch, Protect |
| Corviknight "Taxi" | 68 | Leftovers | Mirror Armor | Brave Bird, Iron Head, Bulk Up, Roost |

*Bag: Mega Ring, Full Restore, Full Restore; IV 28.*

- **Hard:** Pelipper 67 @Sitrus Berry, Noivern 68 @Life Orb, Pidgeot 67 @Pidgeotite, Oricorio (Pom-Pom Style) 68 @Elemental Seed, Kilowattrel 68 @Magnet, Corviknight 68 @Leftovers
- **Casual:** Pelipper 63 @Sitrus Berry, Noivern 64 @Sitrus Berry, Pidgeot 63 @Pidgeotite, Kilowattrel 64 @Sharp Beak, Corviknight 65 @Leftovers

*Field note:* `:STORMFRONT` boosts Electric ×1.3, Flying ×1.2 and wind moves ×1.2 (making Hurricane & Thunder never miss), extends Tailwind by 2 turns, and blows away entry hazards. Two Sunny Days turn it into `:RAINBOW`.
*Tip:* Electric and Rock (Smack Down is ×2!) crush Pelipper, **Mega Pidgeot "Post"** (`No Guard Hurricane`), Noivern and Oricorio. Pack Fire or Electric for **Ace Corviknight (Lv 68, Leftovers)** and watch out for **Kilowattrel**'s sure-hit Thunder!

**Director Helene Marchetti** (`MERIDIAN_MARCHETTI` v0, Skyreach catwalks, `:STORMFRONT`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Mabosstiff | 66 | Sitrus Berry | Intimidate | Crunch, Wild Charge, Play Rough, Roar |
| Manectric | 67 | Manectite | Lightning Rod | Thunderbolt, Flamethrower, Snarl, Volt Switch |
| Arcanine | 67 | Sitrus Berry | Intimidate | Flare Blitz, Wild Charge, Extreme Speed, Crunch |
| Corviknight | 68 | Leftovers | Mirror Armor | Brave Bird, Iron Head, Tailwind, Roost |

*Bag: Mega Ring, Full Restore, Full Restore; IV 28.*

- **Hard:** Mabosstiff 67 @Sitrus Berry, Manectric 68 @Manectite, Arcanine 68 @Sitrus Berry, Magnezone 67 @Air Balloon, Corviknight 68 @Leftovers
- **Casual:** Manectric 63 @Manectite, Arcanine 63 @Sitrus Berry, Corviknight 64 @Leftovers

*Tip:* Ground handles **Mega Manectric** and **Arcanine**; Electric/Fire cover **Corviknight**.

**Standard K5 — Kestrel Vane, Dead-Letter Archive** (`:STORMFRONT`, when Secret Gauntlet prerequisites aren't met)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 52 | Sharp Beak | Intimidate | Brave Bird, Close Combat, Double-Edge, U-turn |
| Krookodile | 52 | Life Orb | Moxie | Knock Off, Earthquake, Smack Down, Close Combat |
| Scizor | 53 | Life Orb | Technician | Bullet Punch, U-turn, Dual Wingbeat, Swords Dance |
| Zweilous | 52 | Eviolite | Hustle | Dragon Rush, Crunch, Body Slam, Work Up |
| **Starter**† | 54 | Sitrus Berry | (slot 0) | (regenerated for the swapped species) |
| Aegislash "Morwen" | 54 | Leftovers | Stance Change | King's Shield, Shadow Ball, Sacred Sword, Shadow Sneak |

*Bag: Full Restore, Full Restore; IV 28.*

- **Hard:** Staraptor 53 @Choice Band, Krookodile 53 @Life Orb, Scizor 54 @Life Orb, Zweilous 53 @Eviolite, Starter 55 @Life Orb, Aegislash 55 @Weakness Policy
- **Casual:** Staraptor 48 @Sitrus Berry, Scizor 49 @Metal Coat, Zweilous 48 @Eviolite, Starter 50 @Sitrus Berry, Aegislash 50 @Leftovers

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

---

#### ★ SECRET BOSS GAUNTLET — Kestrel K5 Dual-Timeline Gauntlet ("The Blades That Remember") ★
*(Source: `plugins/Prismfall Bosses/117_Boss_KestrelK5Memory.rb` — replaces Standard K5 in Map 334!)*

**Exact Unlock Prerequisites (ALL THREE required):**

1. **Won K1 in Chapter 1 as a full 6v6 battle** (entered and won K1 with 6 non-egg Pokémon against Kestrel's 6-Pokémon K1 team, setting `SW_K1_WON_6V6 = 481` and saving both exact parties to `$PokemonGlobal.pf_kestrel_k1_snapshot`).
2. **Unbeaten against Kestrel across K1–K4** (`$PokemonGlobal.pf_kestrel_lost_bout` is `false` — zero losses in any prior Kestrel battle).
3. **Maxed Kestrel Bond through Ch12** (`bond(:KESTREL) >= 6`).

**How the 2-Phase Gauntlet Plays (Zero Return to Overworld!):**

- **Phase 1 — 5-Stage Seamless Present Doubles ↔ Past K1 3v3 Flashback (`:STORMFRONT` / `:MEADOW`):**
  - **Stage 1A (Present Doubles, `:STORMFRONT`, 1 Rift Shield each):** **Absol Lv 70** (`@Scope Lens`: Night Slash, Psycho Cut, Play Rough, Protect) + **Scizor Lv 70** (`@Metal Coat`: Bullet Punch, X-Scissor, Close Combat, Protect).
  - **Stage 1B (Past K1 Flashback — 3v3 Singles, `:MEADOW`, `canLose`):** Memory fracture flash! Your party temporarily swaps to 3 randomly chosen Pokémon from your **saved Ch1 K1 party** vs 3 of **Young Kestrel's saved K1 Pokémon**! (Either side losing snaps cleanly back to the present.)
  - **Stage 1C (Present Doubles, `:STORMFRONT`, 1 Rift Shield each; resumes your Present HP/PP):** **Salamence Lv 71** (`@Yache Berry`: Dragon Claw, Dual Wingbeat, Earthquake, Protect) + **Alakazam Lv 71** (`@Twisted Spoon`: Psychic, Dazzling Gleam, Shadow Ball, Protect).
  - **Stage 1D (Past K1 Flashback — 3v3 Singles, `:MEADOW`, `canLose`):** The other 3 Pokémon from your saved K1 party vs Young Kestrel's other 3 K1 Pokémon!
  - **Stage 1E (Present Doubles, `:STORMFRONT`, 1 Rift Shield each):** **Mawile Lv 72** (`@Fairium Z`: Play Rough, Iron Head, Sucker Punch, Protect) + **Ace Mega Gallade Lv 73** (`@Galladite`: Close Combat, Psycho Cut, Leaf Blade, Protect).

- **Mid-Gauntlet Cutscene (`kestrel_gauntlet_shatter`):** Kestrel's Resonance Gauntlet shatters in prism light — **your party receives a FULL HEAL before Phase 2!**
- **Phase 2 — Overdrive Rematch (Doubles, `:STORMFRONT`, All 6 Pre-Mega Evolved + 1 Z-Move EACH; ONLY Ace Mega Gallade has 1 Rift Shield!):**

| Pokémon (Pre-Mega Evolved!) | Lv | Held Z-Crystal | Moves | Rift Shield |
|---|---|---|---|---|
| **Mega Absol** | 73 | Darkinium Z | Night Slash, Psycho Cut, Play Rough, Sucker Punch | No |
| **Mega Scizor** | 73 | Steelium Z | Iron Head, Bullet Punch, X-Scissor, Close Combat | No |
| **Mega Salamence** | 74 | Dragonium Z | Dragon Claw, Double-Edge, Earthquake, Dragon Dance | No |
| **Mega Alakazam** | 74 | Psychium Z | Psychic, Dazzling Gleam, Focus Blast, Shadow Ball | No |
| **Mega Mawile** | 75 | Fairium Z | Play Rough, Iron Head, Sucker Punch, Swords Dance | No |
| **Mega Gallade (Ace)** | 76 | Fightinium Z | Close Combat, Psycho Cut, Night Slash, Swords Dance | **Yes (1 Shield, status immune)** |

- **Rewards (Unique & Unmissable!):**
  - **LIFE ORB** — the **sole Life Orb obtainable in the entire game**!
  - Sets **`SW_KESTREL_MEMORY_CLEAR` (`S482 = ON`)**, required alongside `ILSA_RECONCILED` and `:ch21_final == :return` to unlock the true best ending **`END_GOLDEN_DAWN` ("Golden Dawn — True Homecoming")**!
  - *Tactical tip:* Prepare a Doubles core that survives burst Z-Moves (`Protect`, `Intimidate`, `Fake Out`, `Wide Guard`, `Tailwind` or `Trick Room` to outspeed Mega Alakazam/Salamence/Gallade on `:STORMFRONT`), and save a fast Ghost/Flying/Fairy nuke to shatter Mega Gallade's single shield and finish it cleanly.

---

### Side quests

- **Cut Loose** (`ZE_COURIER`, The Prize Exchange · Rec. Lv 52). a pilot at the anchor-smithy, Anchorhold (730). Unlock: Badges ≥ 10. Deliver a sealed key-ring to an airship before the embargo inspectors board. The key-ring jingles by itself. Reward: Klefki Lv 50 (Prankster); +4 pts.

**Event Pokémon this chapter:**

- **Klefki** Lv 50 (Prankster): gift, Anchorhold.

**Mega Stones and Z-Crystals (hum and wait until Ring-Day):**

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
- **Rowan's Tribunal, Kaito's Marrowgate Bombshell & The Fault.** At the Glass Court, Sabine Kroll can be publicly exposed as Sable (`IRONREACH_EVIDENCE`), **Kaito Ren** decides whether to confess his 80-hour Marrowgate secret (`:ch13_kaito`), and Meridian test-fires the Arbiter Engine beneath Cogsworth — triggering **The Fault (`S137`)**, draining the southern Sump to expose **Drowned Aurelia**, and forcing you to pull either **Rowan or Marchetti** from the flooding undercroft (`:ch13_fault`)!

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
| Mirror Mere (742) | Mindscape (`:MINDSCAPE`) | Grass: Floette 66–70, Ribombee 66–70, Shiinotic 66–70, Masquerain 66–70, Sawsbuck 66–70, Breloom 66–70, Comfey 66–70, Ledian 66–70, Vivillon 66–70, Kirlia 66–70, Flittle 66–70, Rabsca 66–70, Azumarill 66–70, Dustox 66–70, Espathra 66–70; Surf: Azumarill 66–70, Masquerain 66–70, Lombre 66–70, Golduck 66–70, Swanna 66–70 |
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
| Bronzong | 69 | Mental Herb | Levitate | Trick Room, Gyro Ball, Payback, Stealth Rock |
| Slowbro | 70 | Slowbronite | Regenerator | Psychic, Scald, Calm Mind, Slack Off |
| Espeon | 70 | Life Orb | Magic Bounce | Psychic, Shadow Ball, Dazzling Gleam, Calm Mind |
| Gothitelle | 71 | Leftovers | Competitive | Psychic, Thunderbolt, Trick Room, Calm Mind |
| Reuniclus | 71 | Leftovers | Magic Guard | Psychic, Focus Blast, Shadow Ball, Recover |
| Hatterene "Hush" | 72 | Sitrus Berry | Magic Bounce | Psychic Noise, Dazzling Gleam, Mystical Fire, Trick Room |

*Bag: Mega Ring, Full Restore, Full Restore; IV 28.*

- **Hard:** Bronzong 71 @Mental Herb, Slowbro 71 @Slowbronite, Espeon 72 @Life Orb, Gothitelle 72 @Leftovers, Reuniclus 72 @Life Orb, Hatterene 72 @Life Orb
- **Casual:** Bronzong 67 @Mental Herb, Slowbro 67 @Slowbronite, Espeon 68 @Sitrus Berry, Reuniclus 68 @Sitrus Berry, Hatterene 69 @Sitrus Berry

*Field note:* `:MINDSCAPE` boosts Psychic ×1.5 and Dark/Ghost ×1.2, extends Trick Room/Wonder Room/Magic Room, and wakes sleepers fast. Dark attacks curdle it into Nightmare; `Topsy-Turvy` or 3 sound moves (`Psychic Noise`!) flip it `:INVERSE`. On Hard, her ace Hatterene is a 2-bar boss (`WARDEN_ACE_2BAR`).
*Tip:* Bring **Dark, Ghost and Steel** attackers that thrive *inside* Trick Room (`Kingambit`, `Aegislash`, `Gholdengo`, `Chandelure`, `Spiritomb`, `Crawdaunt`, `Incineroar`) or Taunt Bronzong/Gothitelle/Hatterene on turn 1 so she never sets Trick Room for **Mega Slowbro** and **Reuniclus**!

**Sabine Kroll (`MERIDIAN_KROLL` v0, Glass Court, `:MINDSCAPE`, if `IRONREACH_EVIDENCE`)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Sharpedo | 70 | Sharpedonite | Speed Boost | Crunch, Waterfall, Ice Fang, Protect |
| Toxicroak | 70 | Life Orb | Dry Skin | Drain Punch, Gunk Shot, Sucker Punch, Swords Dance |
| Honchkrow | 71 | Scope Lens | Super Luck | Night Slash, Brave Bird, Sucker Punch, Roost |
| Drapion | 72 | Black Glasses | Sniper | Knock Off, Cross Poison, Earthquake, Swords Dance |

*Bag: Mega Ring, Full Restore, Full Restore; IV 28.*

- **Hard:** Sharpedo 71 @Sharpedonite, Toxicroak 71 @Life Orb, Crawdaunt 71 @Sitrus Berry, Honchkrow 72 @Scope Lens, Drapion 72 @Black Glasses
- **Casual:** Sharpedo 66 @Sharpedonite, Honchkrow 67 @Scope Lens, Drapion 68 @Black Glasses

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

**Mega Stones and Z-Crystals (hum and wait until Ring-Day):**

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


> [!WARNING]
> **This part needs an update:** Chapters 14–21, Postgame, the 25 Game Overs table, and the Ruin Route below are still from the pre-reboot snapshot and are actively being refreshed to match the live Story Reboot RC build. Everything above (**Prologue through Chapter 13 / Gym 12**) is 100% up to date.

## Chapter 14 — "The Deep Seams" *(this part needs an update)*

*The Grave Road out of Antumbra: Yesterday's Road (772), Vigil and the Grave Glass, the Obsidian Barrows (760, `:INVERSE`), Spinefall Gorge (761, Waterfall), the Vertebrae (773) up to Cragholm (360–374, Ossaria) and its Lift Galleries (363). Optional: Geode Hollow (764/765), the Dreaming Quarter (768). Transit: Duneholt at the war's edge, the Duneholt Undersands (783, Groudon), Stonesleep (788), the Dry Tide (810) and the bone-carters' camp (930). Design only. Gym 13. One of the densest chapters: keep side content short.*

### Key events

- **Bastian's account** of AF 290 (brass behind the Choir loft, men in white coats with little gold suns on their pockets watching dials, "They weren't surprised. They were *pleased*.") and **the Ring-Day**: Bastian gives you a Warden's ring (the Mega Ring) cut by Brann ten years ago, and it *sings* in your palm.
- **The badge case opened.** Larch finds a sliver of Lattice-glass and a transmitter in its lining: "Voss isn't watching you. He's **tuning** you." (⚑ `:ch14_telemetry`), then the raid, and **Groudon** under Duneholt.

### Order of events

1. **The Grave Road:** Yesterday's Road (milestones that count down, then up), out through the Grave Glass at Vigil, the **Obsidian Barrows** (`:INVERSE`; tomb-mirrors and a desert hanging in the sky), **Spinefall Gorge** (Waterfall) and **the Vertebrae** up to Cragholm's lift towers.
2. **Cragholm:** a canyon wall of lamplit galleries and lift-cages. Kassan has sold the seams to Meridian, whose new Lattice-drill chews into the Stone Plate's crystal halls; the miners are refugees from the Thaw, the western dunes and the Mandate raids. Warden **Bastian Ore** (74, a miner's lamp on his hat, deaf to Directorate questions): "Ilsa sent you? Sit down, I'm telling you about the crown." His granddaughter **Pip** (14) guides you through the deep seams.
3. **The deep seams** (the hidden refuge): Larch (smuggled in by Odessa), Rimeholt refugees, the Lantern Hollow (Rowan, gaunt, with Wick and Thistle, or their new leader), and **Corvin's field hospital** if you freed him in *The Doctor's Cell* (otherwise a frightened Wenlow runs it alone). On screens: **the Steamline**, steam-glass across Ossaria's western dunes between the two armies; a Meridian convoy carries identical Prism lances for both sides (the manifests are evidence for later, not a choice).
4. **Anja** arrives on day two with Rimeholt refugees under the bone-carters' white banner (she won't meet your eyes if you exposed her; she shakes your hand if she confessed). She leaves west for Skaldfast. Warm scene: date-bread and miners' stew at one table.
5. **Bastian's account** (above). Comedy scene "Selectively" (Bastian vs a Directorate officer, before the raid).
6. **Gym 13, the Lamp Galleries:** Bastian. Badge 13, **TM76 Stealth Rock**. His Aerodactyl "Amber" Mega Evolves: the last Mega you face without a ring.
7. **The Ring-Day** (Bastian's lamp-room in the Lift Galleries, 363; the hidden Trials quest `OS_RING_DAY`, no gong): **Mega Ring** and **Aggronite**. The ring opens Mega Evolution *and* Z-moves (one Mega per trainer, one Z-move per side); any stones already in your Bag "stop waiting". Brann cut it and posted it to Bastian "in a sock" because it sulked on every hand; it sings for you. (Nobody says why until Ch17.)
8. **Larch and the badge case.** ⚑ **`:ch14_telemetry`** (major; feeds the endings): *destroy it* (Voss loses the stream, the Engine is under-calibrated, but he moves faster) / *feed it false data* (`TELEMETRY_SABOTAGED`: the strongest single weakening of the finale; every later badge has a "did he notice?" beat) / *leave it* (the road to the Bad ending if other safeguards fail too).
9. **The raid:** Marchetti's Directorate comes down the lifts for Larch and Rowan. ☠ **`GO_WILLING` "Willing"**: let Dr Quent "remove the faulty device painlessly" (Larch warned you a scene earlier: "Never, ever let them examine you"). **Admin battle: Marchetti** in the Darkglass gallery (she shoots the lamps out: `:DARK_CRYSTAL`), the first fight where both sides can Mega Evolve. **Thistle defects openly** and holds the lift-shaft (earlier and warmer at high Hollow Standing).
10. ⚑ **`:ch14_marchetti`**: show her the **Splitter Casing** (Ch12) or the Ironreach comm-device (Ch9): "Your own Special Accounts bombed Skyreach." With either, `MARCHETTI_TURNED` becomes possible: she goes very still now and stands down at the hijack. Without evidence she stays loyal.
11. **Transit through Duneholt** at the war's edge: the great well is a dry shaft, and the drill has punched into something hot. **Kassan** receives you in the Hall of Audience between a Meridian paymaster and two quartermasters who aren't speaking, and shows you **the Elector's Lease** ("The Bone Sands have buried every army that ever marched into them. I only charge for the plot."). The bone-carters' elder asks you to bring out the dead in the steam-glass (optional, from their camp on the Dry Tide).
12. ⚑ **`:war_convoy`** (War 2; offered by Gale Post from Marisol): the caravan-mothers lead her sledges west to the Steamline and you walk point through the glass into Isenmar's lines: *relief* (food) / *arms* (harpoon-guns) / *refuse* (the food goes to Duneholt's refugees).
13. **The Duneholt Undersands** (783): **boss: Groudon**, woken by the drills, in a chamber of Unown glyphs recording the "Year of Two Weathers". Sahar reads them between bars: *"The King woke the red one and the blue one to remake the land. When they would not obey, he turned his eyes to heaven."* Groudon sinks back and the aquifer starts, slowly, to refill (the first good news in an act). **Stonesleep** (788, `:BLEED`) opens: rare fossils for the Dig Lab.
14. **Cliffhanger:** on Hindmoor, Kestrel's Meridian sponsor airship passes overhead toward Gravenmoor. Pip: "Who'd sponsor a *graveyard*?"

### Areas *(design only; maps not built except the bone-carters' camp)*

| Map (ID) | Field | Built? | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|---|
| Yesterday's Road (772) | Inverse (`:INVERSE`) | no | _no wild table yet_ |
| The Obsidian Barrows (760) | Inverse (`:INVERSE`) | no | Grass: Xatu 55–59, Inkay 55–59, Claydol 55–59, Liepard 55–59, Mightyena 55–59, Misdreavus 55–59, Palossand 55–59, Bronzong 55–59, Golurk 55–59, Gothitelle 55–59, Musharna 55–59, Absol 55–59, Zoroark 55–59, Houndstone 55–59, Runerigus 55–59, Gardevoir 55–59 |
| Spinefall Gorge (761) | Desert (`:DESERT`) | no | Grass: Donphan 57–61, Rhydon 57–61, Mudsdale 57–61, Sandslash 57–61, Lycanroc 57–61, Hippowdon 57–61, Krookodile 57–61, Garganacl 57–61, Klawf 57–61, Flygon 57–61, Gogoat 57–61, Ursaring 57–61, Sudowoodo 57–61, Orthworm 57–61; Surf: Poliwhirl 55–61, Golduck 55–61, Floatzel 55–61, Azumarill 55–61, Swanna 55–61, Gyarados 55–61; Old Rod: Magikarp 30–40, Goldeen 30–40; Good Rod: Seaking 50–58, Poliwhirl 50–58, Basculin 50–58 |
| The Vertebrae (773) | Mountain (`:MOUNTAIN`) | no | _no wild table yet_ |
| Cragholm (360) | Desert (`:DESERT`) | no | _no wild table yet_ |
| Cragholm - Lift Galleries (363) | Cave (`:CAVE`) | no | _no wild table yet_ |
| Geode Hollow (764) | Crystal Cavern (`:CRYSTAL_CAVERN`) | no | Cave: Carbink 56–61, Boldore 56–61, Sableye 56–61, Crustle 56–61, Lairon 56–61, Mawile 56–61, Nosepass 56–61, Minior 56–61, Metang 56–61, Klefki 56–61, Shuckle 56–61, Naclstack 56–61, Probopass 56–61, Steelix 56–61, Glimmora 56–61 |
| Geode Hollow B1F (765) | Crystal Cavern (`:CRYSTAL_CAVERN`) | no | Cave: Carbink 58–61, Graveler 58–61, Minior 58–61, Crustle 58–61, Pupitar 58–61, Metang 58–61, Aggron 58–61, Bronzong 58–61, Lunatone 58–61, Solrock 58–61, Klefki 58–61, Sableye 58–61, Garganacl 58–61, Duraludon 58–61, Steelix 58–61, Glimmora 58–61 |
| The Dreaming Quarter (768) | The Bleed (`:BLEED`) | no | Grass: Musharna 59–62, Hypno 59–62, Mr. Mime 59–62, Meowstic 59–62, Dusclops 59–62, Jynx 59–62, Gothitelle 59–62, Reuniclus 59–62, Malamar 59–62, Slowking 59–62, Galarian Slowpoke 59–62, Banette 59–62, Bruxish 59–62, Hatterene 59–62, Grimmsnarl 59–62, Indeedee 59–62 |
| Duneholt Undersands (783) | Desert (`:DESERT`) | no | Cave: Cofagrigus 60–65, Palossand 60–65, Golurk 60–65, Claydol 60–65, Sandaconda 60–65, Hippowdon 60–65, Krookodile 60–65, Dugtrio 60–65, Runerigus 60–65, Flygon 60–65, Gabite 60–65, Unown 60–65, Garganacl 60–65, Marowak 60–65 |
| Stonesleep (788) | The Bleed (`:BLEED`) | no | Grass: Sudowoodo 63–66, Stonjourner 63–66, Relicanth 63–66, Golurk 63–66, Runerigus 63–66, Cursola 63–66, Gigalith 63–66, Probopass 63–66, Garganacl 63–66, Omastar 63–66, Kabutops 63–66, Cradily 63–66, Armaldo 63–66, Rampardos 63–66, Bastiodon 63–66, Carracosta 63–66, Archeops 63–66, Tyrantrum 63–66, Aurorus 63–66, Aerodactyl 63–66 |
| The Dry Tide (810) | Desert (`:DESERT`) | no | _no wild table yet_ |
| The Bone-Carters' Camp (930) | Desert (`:DESERT`) | yes | _no wild table yet_ |

### Key battles

**Gym 13 — Warden Bastian Ore** (Rock, `:CRYSTAL_CAVERN`, single battle, cap 63)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Carbink | 61 | Light Clay | Sturdy | Stealth Rock, Power Gem, Dazzling Gleam, Reflect |
| Golem | 61 | Sitrus Berry | Galvanize | Double-Edge, Stone Edge, Earthquake, Explosion |
| Aurorus | 62 | Sitrus Berry | Refrigerate | Hyper Voice, Ancient Power, Earth Power, Flash Cannon |
| Aerodactyl "Amber" | 62 | Aerodactylite | Pressure | Rock Slide, Dual Wingbeat, Crunch, Ice Fang |
| Rhyperior | 62 | Assault Vest | Solid Rock | Stone Edge, Earthquake, Megahorn, Ice Punch |
| Gigalith "Geode" | 63 | Magical Seed | Sturdy | Stone Edge, Earthquake, Body Press, Power Gem |

*Bag: Mega Ring, Full Restore, Full Restore; IV 28.*

- **Hard:** Carbink 62 @Light Clay, Golem 62 @Sitrus Berry, Aurorus 63 @Choice Specs, Aerodactyl 63 @Aerodactylite, Rhyperior 63 @Assault Vest, Gigalith 63 @Weakness Policy
- **Casual:** Carbink 57 @Light Clay, Aurorus 58 @Sitrus Berry, Aerodactyl 58 @Aerodactylite, Rhyperior 58 @Assault Vest, Gigalith 59 @Sitrus Berry

*Field note:* "light through crystal; darken it and the whole field turns." Rock ×1.3, Dragon ×1.2, sound ×1.2; the glow cycles red → blue → green → amethyst each round (Fire, Water, Grass, Psychic) and Rock moves hit as the glow's type too; light moves (Power Gem, Flash Cannon, Dazzling Gleam, Ancient Power...) ×1.5; screens last two turns longer. Dark Pulse, Night Daze or a sandstorm darken it to the **Dark Crystal Cavern**; an explosion or three quakes shatter it to a plain Cave. **Mega Aerodactyl "Amber"** (Tough Claws; no sand, so his crystals stay lit). *Tip:* Water, Grass, Fighting, Ground and Steel; Dark Pulse turns his light-move field into one that favours Dark and Ghost.

**Director Marchetti, the Darkglass gallery** (`MERIDIAN_MARCHETTI` v1, `:DARK_CRYSTAL`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Houndoom | 61 | Houndoominite | Flash Fire | Dark Pulse, Flamethrower, Sludge Bomb, Nasty Plot |
| Arcanine | 62 | Sitrus Berry | Intimidate | Flare Blitz, Crunch, Extreme Speed, Wild Charge |
| Corviknight | 62 | Leftovers | Mirror Armor | Brave Bird, Body Press, Bulk Up, Roost |
| Mabosstiff | 63 | Black Glasses | Intimidate | Crunch, Jaw Lock, Play Rough, Psychic Fangs |

*Bag: Mega Ring, Full Restore, Full Restore; IV 28.*

- **Hard:** Houndoom 62 @Houndoominite, Arcanine 63 @Sitrus Berry, Kingambit 62 @Black Glasses, Corviknight 63 @Leftovers, Mabosstiff 63 @Black Glasses
- **Casual:** Houndoom 57 @Houndoominite, Corviknight 58 @Leftovers, Mabosstiff 59 @Sitrus Berry

*Field note:* Dark ×1.5, Ghost ×1.3; Dark and Ghost contact moves +1 crit; your non-Dark/Ghost/Rock moves are ×0.9 accurate. Two light moves (Flash Cannon, Dazzling Gleam...) relight the crystals (no weather can start underground), and one Dark Pulse darkens them again. *Tip:* Fighting and Ground for Mega Houndoom; relight the cavern if your team isn't Dark.

**Boss — Groudon** (Duneholt Undersands, `:DESERT`) *(planned multi-bar boss; not registered in Prismfall Bosses yet; the plugin already knows Groudon's Red Orb for a Primal form).*

### Side quests

- **The Old Pincer** (`EL_OLD_PINCER`, The Quiet Way; wired (playable)). the Woodward, the Woodward's Hut, Gossamer Wood; the fight is in the Gossamer Heartwood (526). Unlock: Badges ≥ 12. A lantern from the Woodward: 'THE OLD PINCER HAS TAKEN THE HEARTWOOD SAP. BRING SOMEONE STRONG.'. Reward: Pinsirite; +3 pts.
- **The Ring-Day** (`OS_RING_DAY`, The Rolls of Unearthing; wired (playable)). Bastian Ore, Bastian's lamp-room, the lowest of the Cragholm Lift Galleries (after Gym 13) (363). Unlock: Badges ≥ 13 and !mega_ring. Bastian wants you in his lamp-room. Reward: Mega Ring, Aggronite; +0 pts.
- **Amber, Again** (`OS_AMBER_AGAIN`, The Rolls of Unearthing; wired (playable)). Sahar Ostrand, Sahar's Dig Lab, Duneholt (209). Unlock: Badges ≥ 12. TABLET: The Old Amber held two things. The Warden kept one. Bring her the other, alive. Reward: Aerodactylite; +2 pts.
- **The Unquiet Elector** (`OS_UNQUIET_ELECTOR`, The Rolls of Unearthing; designed (not wired yet)). an embalmer of Vigil, Vigil (770). Unlock: Badges ≥ 12. A dead Elector keeps walking out of his tomb-mirror to vote. The Veiled Synod says the dead are theirs. Vigil says the dead are Vigil's. Reward: Galarian Yamask Lv 60 (WANDERINGSPIRIT); +4 pts.
- **Where the Well Went** (`OS_UNDERSANDS`, The Rolls of Unearthing; designed (not wired yet)). Sahar's foreman, the Duneholt Undersands (783). Unlock: Badges ≥ 12 and S137 CH13_FAULT. Duneholt's well is dry. The diggers think the water went down. They want someone to follow it. Reward: Telluric Seed x2, Exp. Candy L x2; +4 pts.
- **The Bonewright's Rite** (`OS_BONEWRIGHT`, The Rolls of Unearthing; designed (not wired yet)). Curator-Elect Nasrin Vael, Cragholm (360). Unlock: Badges ≥ 13. Reassemble a whole fossil skeleton from the pieces the Rolls have collected across Ossaria, in the right order, in front of the Curators. Reward: Ability Capsule; +5 pts.
- **The bone-carters' dead** (optional, 14_WAR_AND_BLESSING): from their camp on the Dry Tide, bring out the dead the carts can't reach inside the steam-glass. *(No quest entry yet.)*

**Event Pokémon:**

- **Galarian Yamask Lv 60 (WANDERINGSPIRIT)**: gift, Vigil. Hold the dead Elector's last election. *(designed, not implemented)*
- **Pinsir "Old Pincer" Lv 62 (MOXIE)**: boss battle (guards a reward; doesn't join), Gossamer Heartwood, the great sap tree. Free the Heartwood's sap tree (the Woodward's request).

**Mega Stones and Z-crystals:**

- **Aggronite** (Mega Stone): the Ring-Day, with the Mega Ring (Bastian's lamp-room, `OS_RING_DAY`).

- **Alakazite** (Mega Stone, from Badge 12): Lucent Athenaeum, the Sealed Stacks: the Unread Shelf. **puzzle**. *(planned: map not built)*
- **Aerodactylite** (Mega Stone, from Badge 12): Sahar's Dig Lab, Duneholt: bring her a revived Aerodactyl. quest OS_AMBER_AGAIN. *(planned: map not built)*
- **Pinsirite** (Mega Stone, from Badge 12): Gossamer Heartwood: the Old Pincer. **boss** EL_OLD_PINCER. *(planned: map not built)*

### Gym 13 — the Lamp Galleries (Bastian Ore) *(design only)*

- **Puzzle (8/10, about 30 minutes): "light remembers its colour."** A miner's lamp throws a beam; mirrors (`/` or `\`) turn it; filter crystals recolour it, and a crystal takes the **last** colour that touched it; gates open only to their colour; the red alarm crystal resets the board.
    - **370 Lamp Room:** turn both mirrors to bend the beam round the pillar into the white gate.
    - **371 Prism Gallery** (blue gate): **3 turns: M2 → `/`, M3 → `\`, M4 → `\`.** The beam goes lamp → M1 up → M2 east → red filter → M3 down → blue filter → M4 east → gate (the last filter wins). The path along row 5 looks shorter and never meets the blue filter. Hints: lamp boy Pell.
    - **372 Quarry:** two lamps, a splitter, Strength boulders and a Rock Climb wall; the lamps shine in the cavern's current glow, which advances one step each time a gate opens. Open the practice gate to bring the glow to green, block the splitter's west fork with boulder 1 for the green gate, then (glow now amethyst) pull boulder 1 back from the upper gallery and block the east fork with boulder 2 for the amethyst gate. *(To be verified by the builder.)*
- **Badge:** Badge 13. **TM76 Stealth Rock.** **Level cap after: 67.** Then the Mega Ring (above).
- **Mastery (optional):** Bastian's Seam (374): light the four colour crystals in the order his crown story names them, **amethyst, red, green, blue**. Reward: Telluric Seed ×2, Light Clay and a fugitive's thank-you.
- **Gym trainers:** 5 (Hiker ×2, Ruin Maniac, Worker, Gemcutter), Lv 59–62. *(Not in PBS yet.)*

---

## Chapter 15 — "The Hollow Cathedral" *(this part needs an update)*

*The Moor Road back along the ridge: the Jawbone Ridge (780, the Darkglass Mine headframe 784/785), Vigil, Hindmoor (781, fog), the Downflame Road (790) to Gravenmoor (380–395, Antumbra) with Vane Hall (383) and the Lantern Hospice (384). On the way out: the Noonless Road (800) with the Barrow of the Wardens (804/805), Giratina's Reverse Depths (806, `:INVERSE`) and the Hush (808). Design only. Gym 14.*

### Key events

- **The Cathedral echo.** Kestrel forces the Spooky Plate to replay AF 290 through **Morwen's eyes**: Voss young at the dials behind the Choir loft, a splinter of colourless light flying from the Crown into a five-year-old's chest, Morwen throwing herself over the child as the Glassfall turns forty people to glass, Valen's "**Find the child.** Whatever it costs.", and Morwen sending the child away on **Edda's** night ferry. Then her echo looks at you: *"Little one. You came back. I told her not to let you."*
- **K6.** Kestrel learns his mother ruined her own name to save you (⚑ `:ch15_kestrel`), then **Giratina** in the Reverse Depths.

### Order of events

1. **The Jawbone Ridge:** the war's smoke on the western sky. At Vigil a Gale Post courier brings news of **the Siege of Skaldfast**, with Anja's name on the list of the taken (⚑ `:war_prisoner`, below).
2. **Hindmoor** (standing pools that show what is behind you) and the **Downflame Road** to Gravenmoor: fog, barrows, lanterns, and echoes of the dead (a woman sweeping a step that isn't there). **Archseer Dask** has come himself ("The echoes are louder. Louder, the echoes."; his second encounter, needed for the Ruin Route). Warden **Ysolde Ashgrave**: "The dead aren't gone here. They're just very bad at conversation." She has been waiting for you, and for Kestrel. Comedy scene "The Dead Are Bad at This" (before the Cathedral; nothing after).
3. **Vane Hall** (the sad haunted house): Kestrel's childhood home, dust-sheeted, with echoes of his family; a puzzle path through rooms replaying AF 290 from the household's side (a clock stopped at 11:40). "That's my room. That's — don't touch that."
4. **Gym 14, the Hollow Cathedral:** Ysolde. Badge 14, **TM30 Shadow Ball**.
5. **The Cathedral echo** (above). If you chose "Not yet" in Ch13 this is your first time, and it's harder. ☠ **`GO_ECHO` "Echo"**: afterwards an echo of Ines keeps singing in the loft; choose "Stay and listen?" three times (your hand turns translucent on the second).
6. **K6** (raw and furious; the Gauntlet overloads and the field flickers to `:BLEED` for a turn). If you sent him the letter in Ch12: "You sent me her *letter*, and you still came here."
7. ⚑ **`:ch15_kestrel`** (an authored PC line): *"I'm sorry. I didn't know. I'd give it back if I could."* (Bond up a lot, delayed) / *"I was five. She chose. Don't you dare make her choice my crime."* (Bond down now; unlocks his Redeemed path at K8) / *"...Your mother saved my life. I'm going to make it worth it."* (Bond up; Resonance toward Harmony). Ysolde follows him to the moor and gives him **Morwen's Mismagius**; he refuses **Morwen's sealed letter**, and she keeps it for the Festival semifinal.
8. **Edda at Morwen's grave** (the barrows below the Lantern Hospice): "I took you out on the night ferry. Brought you back on the last one. Tide's got a sense of humour. ... She paid me in her Warden's ring. I never sold it." Key item **Morwen's Ring** (for Kestrel in Act V).
9. ⚑ **`:war_prisoner`** (War 3, Ch15–16): Odessa flies you over the lines by Gale Post to Anja in the Ashkaar Siege Camp. *Free* her through the Steamline / broker an *exchange* at a caravan well under the bone-carters' banner (the Thane holds the Dominar's nephew) / *leave* it. In the cage: "Tell my brother I'd have signed for the heaters again."
10. **The Barrow of the Wardens** (804/805, off the Noonless Road): Wardens buried with replica Plates, and a barrow-door that opens *downward into the sky*.
11. **Giratina's Reverse Depths** (806, `:INVERSE`): **boss: Giratina** (Altered, then Origin on the last bar), furious and wounded by the Fault and the Gauntlet. Afterwards it looks at you the way Kyogre did (*it has been guarding the hole your god left for three hundred years*) and closes the tear. Its wound is why other-world visitors keep slipping into Velmora (the cameo quests).
12. ⚑ **`:ch15_look_back`** (only with a full Ledger, `ruin_unlocked`): a black pane shows Juno calling your name, the exact image of `GO_LOOKING_BACK`. *Yes:* the reflection steps aside and you walk into **the Ruin Route** (`story/12_RUIN_ROUTE.md`). *No:* the door never reopens on that save.
13. **The Hush** (808, `:BLEED`): no sound at all; your footsteps show as ripples.

### Areas *(design only; maps not built except the Siege Camp pavilion)*

| Map (ID) | Field | Built? | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|---|
| The Jawbone Ridge (780) | Mountain (`:MOUNTAIN`) | no | Grass: Rhydon 59–63, Graveler 59–63, Lycanroc 59–63, Donphan 59–63, Sudowoodo 59–63, Sandslash 59–63, Krookodile 59–63, Coalossal 59–63, Drapion 59–63, Excadrill 59–63, Hippowdon 59–63, Sandaconda 59–63, Garganacl 59–63, Steelix 59–63, Pupitar 59–63, Gligar 59–63, Flygon 59–63 |
| Darkglass Mine (784) | Dark Crystal Cavern (`:DARK_CRYSTAL`) | no | Cave: Boldore 60–65, Carbink 60–65, Sableye 60–65, Onix 60–65, Lairon 60–65, Golurk 60–65, Krookodile 60–65, Crustle 60–65, Glimmora 60–65, Steelix 60–65, Excadrill 60–65, Doublade 60–65, Deino 60–64, Zweilous 60–65 |
| Darkglass Mine B1F (785) | Dark Crystal Cavern (`:DARK_CRYSTAL`) | no | Cave: Bisharp 62–66, Steelix 62–66, Golurk 62–66, Carbink 62–66, Krookodile 62–66, Garganacl 62–66, Rhydon 62–66, Boldore 62–66, Pupitar 62–66, Glimmora 62–66, Sableye 62–66, Excadrill 62–66, Zweilous 62–66, Deino 62–63, Dugtrio 62–66, Tyranitar 62–66 |
| Hindmoor (781) | Inverse (`:INVERSE`) | no | Grass: Mightyena 61–65, Liepard 61–65, Misdreavus 61–65, Houndoom 61–65, Honchkrow 61–65, Mandibuzz 61–65, Skuntank 61–65, Dusclops 61–65, Banette 61–65, Gourgeist 61–65, Drifblim 61–65, Thievul 61–65, Houndstone 61–65, Zoroark 61–65, Trevenant 61–65, Sneasel 61–65, Galarian Linoone 61–65; Surf: Tentacruel 60–66, Pelipper 60–66, Wailmer 60–66, Wailord 60–66, Mantine 60–66, Lapras 60–66, Sharpedo 60–66; Old Rod: Magikarp 30–40, Finneon 30–40; Good Rod: Kingler 55–63, Lumineon 55–63, Crawdaunt 55–63, Octillery 55–63 |
| Downflame Road (790) | Inverse (`:INVERSE`) | no | _no wild table yet_ |
| Gravenmoor (380) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | no | _no wild table yet_ |
| Vane Hall (383) | none | no | _no wild table yet_ |
| Lantern Hospice (384) | none | no | _no wild table yet_ |
| The Noonless Road (800) | Inverse (`:INVERSE`) | no | Grass: Gourgeist 63–67, Sinistea 63–67, Phantump 63–67, Misdreavus 63–67, Trevenant 63–67, Alolan Marowak 63–67, Mimikyu 63–67, Drifblim 63–67, Banette 63–67, Honchkrow 63–67, Mandibuzz 63–67, Absol 63–67, Houndstone 63–67, Poltchageist 63–67, Lampent 63–67, Drakloak 63–67 |
| Barrow of the Wardens (804) | Cave (`:CAVE`) | no | Cave: Dusclops 64–69, Golbat 64–69, Golurk 64–69, Banette 64–69, Sableye 64–69, Doublade 64–69, Lampent 64–69, Haunter 64–69, Misdreavus 64–69, Cofagrigus 64–69, Palossand 64–69, Runerigus 64–69, Drakloak 64–69, Mimikyu 64–69 |
| Barrow Sanctum (805) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | no | Cave: Dusclops 66–70, Doublade 66–70, Lampent 66–70, Golurk 66–70, Banette 66–70, Haunter 66–70, Cofagrigus 66–70, Sableye 66–70, Drakloak 66–70, Sinistea 66–70, Mimikyu 66–70, Palossand 66–70 |
| Giratina's Reverse Depths (806) | Inverse (`:INVERSE`) | no | Grass: Gothitelle 66–70, Reuniclus 66–70, Malamar 66–70, Bronzong 66–70, Claydol 66–70, Beheeyem 66–70, Dusclops 66–70, Hypno 66–70, Sigilyph 66–70, Espathra 66–70, Houndstone 66–70, Dusknoir 66–70, Gengar 66–70 |
| The Hush (808) | The Bleed (`:BLEED`) | no | Grass: Mismagius 67–70, Gourgeist 67–70, Trevenant 67–70, Banette 67–70, Gengar 67–70, Dusknoir 67–70, Chandelure 67–70, Jellicent 67–70, Dhelmise 67–70, Polteageist 67–70, Cofagrigus 67–70, Alolan Marowak 67–70, Cursola 67–70, Aegislash 67–70, Drakloak 67–70, Runerigus 67–70, Dragapult 67–70 |
| Ashkaar Siege Camp - Command Pavilion (928) | none | yes | _no wild table yet_ |

### Key battles

**Gym 14 — Warden Ysolde Ashgrave** (Ghost, `:HOLLOW_CATHEDRAL`, cap 67; GYM_PUZZLES says double battle, Core's gym table sets no double rule)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Sableye | 65 | Sablenite | Prankster | Will-O-Wisp, Foul Play, Recover, Shadow Sneak |
| Spiritomb | 65 | Sitrus Berry | Infiltrator | Sucker Punch, Shadow Sneak, Will-O-Wisp, Curse |
| Dusknoir | 66 | Leftovers | Pressure | Shadow Sneak, Shadow Punch, Brick Break, Pain Split |
| Cofagrigus | 66 | Magical Seed | Mummy | Shadow Ball, Will-O-Wisp, Body Press, Pain Split |
| Gengar | 66 | Sitrus Berry | Cursed Body | Shadow Ball, Sludge Bomb, Focus Blast, Destiny Bond |
| Chandelure "Vigil" | 67 | Spell Tag | Flash Fire | Shadow Ball, Mystical Fire, Energy Ball, Calm Mind |

*Bag: Mega Ring, Full Restore, Full Restore; IV 28.*

- **Hard:** Sableye 66 @Leftovers, Spiritomb 66 @Sitrus Berry, Dusknoir 67 @Leftovers, Cofagrigus 67 @Magical Seed, Gengar 67 @Gengarite, Chandelure 67 @Choice Specs
- **Casual:** Sableye 61 @Sablenite, Dusknoir 62 @Leftovers, Cofagrigus 62 @Sitrus Berry, Gengar 62 @Sitrus Berry, Chandelure 63 @Spell Tag

*Field note:* "echoes of earlier turns replay; the dead fight beside the living." Haunted: Ghost ×1.5, sound ×1.3; Ghost and Normal hit each other; Fire also hits as Ghost and Will-O-Wisp never misses. Three holy moves (Sacred Sword, Dazzling Gleam, Heal Bell...) **consecrate** it: Ghost and Dark ×0.8, Fairy ×1.2, and Normal moves strike Ghosts super effectively; two Ghost rites (Curse, Spite, Grudge, Destiny Bond...) bring the spirits back. *Tip:* Dark and Ghost hit her hard on the Haunted field. If your team is Normal or Fairy instead, consecrate it (three of Dazzling Gleam, Heal Bell or Sacred Sword), which also weakens her Ghost moves; Spiritomb's Curse is a Ghost rite and can undo it. On Hard her Mega is Gengar (Shadow Tag) instead of Sableye, and BALANCE gives the Perish Song trap to Hard only.

**K6 — Kestrel, the Hollow Cathedral** (`:HOLLOW_CATHEDRAL`; flickers to `:BLEED` for a turn)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 64 | Sharp Beak | Intimidate | Brave Bird, Close Combat, Double-Edge, U-turn |
| Krookodile | 64 | Life Orb | Moxie | Knock Off, Earthquake, Stone Edge, Close Combat |
| Scizor | 65 | Life Orb | Technician | Bullet Punch, U-turn, Knock Off, Swords Dance |
| Hydreigon | 65 | Choice Specs | Levitate | Draco Meteor, Dark Pulse, Flamethrower, U-turn |
| **Starter**† | 66 | Sitrus Berry | (slot 0) | (regenerated for the swapped species) |
| Aegislash "Morwen" | 66 | Spell Tag | Stance Change | King's Shield, Shadow Ball, Sacred Sword, Shadow Sneak |

*Bag: Full Restore, Full Restore; IV 28.*

- **Hard:** Staraptor 65 @Choice Band, Krookodile 65 @Life Orb, Scizor 66 @Life Orb, Hydreigon 66 @Choice Specs, Starter 67 @Life Orb, Aegislash 67 @Weakness Policy
- **Casual:** Staraptor 60 @Sitrus Berry, Scizor 61 @Metal Coat, Hydreigon 61 @Sitrus Berry, Starter 62 @Sitrus Berry, Aegislash 62 @Spell Tag

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* no Mega (no ring of his own). Hydreigon has replaced Zweilous; Aegislash is still the ace.

**Boss — Giratina** (Reverse Depths, `:INVERSE`) *(planned multi-bar boss, Altered then Origin; not registered in Prismfall Bosses yet).*

### Side quests

- **The Saga of the Glass Dunes** (`IS_SAGA_OF_THE_ICE`, The Tally; designed (not wired yet)). Bersi Gullsong, Skaldfast (921). Unlock: Badges ≥ 13. Bersi wants to sing the war. Truthfully, for once. He needs a witness who stood on the glass. Reward: Lapras "Saga" Lv 45 (WATERABSORB); +5 pts.
- **The Smile Behind the Glass** (`AN_SMILE_BEHIND_GLASS`, The Rite of Reflection; wired (playable)). Lector Saffi Ivarne, the Speculum, Lucent (346). Unlock: Badges ≥ 13. MIRROR-WRITING: Somebody's reflection in the Speculum is smiling with too many teeth. Reward: Mawilite; +3 pts.
- **Nine Hundred and Ninety-Nine** (`AN_GIMMIGHOUL_COINS`, The Rite of Reflection; designed (not wired yet)). a lantern-priest, Gravenmoor (380). Unlock: Badges ≥ 13. Gimmighoul coins keep turning up in the Gravenmoor collection plates. The priests want to know where they're coming from. Reward: Relic Gold; +3 pts.
- **Behind the Glass** (`AN_BEHIND_THE_GLASS`, The Rite of Reflection; designed (not wired yet)). Archseer Dask's reflection, the Palace of Glass, Lucent (347). Unlock: Badges ≥ 14 and S143 CH15_GIRATINA_DONE. Antumbra's last rite: spend one night as your own reflection. Reward: Ability Patch; +5 pts.

**Event Pokémon:**

_None this chapter._

**Mega Stones and Z-crystals:**

- **Gardevoirite** (Mega Stone, from Badge 13): The Looking-Glass Wood, the heart of the mirror maze. **puzzle**. *(planned: map not built)*
- **Mawilite** (Mega Stone, from Badge 13): The Speculum, Lucent: the smile behind the glass (Rite of Reflection rank 2). quest AN_SMILE_BEHIND_GLASS. *(planned: map not built)*
- **Scizorite** (Mega Stone, from Badge 13): Vane Hall, Gravenmoor: Morwen Vane's trophy case. item. *(planned: map not built)*
- **Abomasite** (Mega Stone, from Badge 13): The Hoarwood, under the frost-giant pine. hidden item. *(planned: map not built)*
- **Psychium Z** (Z-crystal, from Badge 13): Hindmoor, the humming standing stone. hidden. *(planned: map not built)*
- **Buginium Z** (Z-crystal, from Badge 13): The Jawbone Ridge, in a dead tree's resin. hidden. *(planned: map not built)*
- **Fairium Z** (Z-crystal, from Badge 13): Darkglass Mine B1F, under the shot-out lamps. hidden. *(planned: map not built)*
- **Mimikium Z** (Z-crystal, from Badge 13): Lantern Hospice, Gravenmoor: sewn into a Pikachu-shaped rag doll. item. *(planned: map not built)*

### Gym 14 — the Hollow Cathedral (Ysolde Ashgrave) *(design only)*

- **Puzzle (9/10, about 35 minutes): "the dead walk where you walked."** Ringing the nave bell moves you between the **Living Nave** (391) and the **Dead Nave** (392), same tile. Pews are real in both worlds: push one among the living (you can't move wood among the dead) and it bridges an open crypt in the Dead Nave.
    - **390 Narthex:** push the pew one tile over the crack; in the dead room it spans the grave.
    - **391/392 Naves:** push pews 2 and 5 into the central aisle over the crypt marks, push pew 3 *out* of the aisle, ring, and cross the dead nave on the pew bridges to the altar door. A pew in the wrong orientation blocks both worlds: ask the apprentice to reset. *(To be verified by the builder.)*
    - **393 Requiem Crypt:** ring the hand-bell to record up to 12 steps; Morwen's echo walks them and stays (and holds a plate). Record the walk through the ghost wall onto plate C, ring back to the living nave (the echo stays), push the last pew onto plate B and stand on A.
- **Badge:** Badge 14. **TM30 Shadow Ball.** **Level cap after: 71.**
- **Mastery (optional):** Morwen's Chapel (395): the echo lights six candles in the order you lit them last time; use it to light the last one while you stand at the lectern. Reward: Magical Seed ×2, Spell Tag and **Morwen's sealed letter** (the Act IV outline has Ysolde keeping that letter for Kestrel instead).
- **Gym trainers:** 6 (Channeler ×3, Gentleman, Lady, Mourner-acolyte), Lv 63–66; the ghost trainers stand only in the Dead Nave. *(Not in PBS yet.)*

---

## Chapter 16 — "Clear Air" *(this part needs an update)*

*The Slag Road: the Slag Mesa (801, `:WASTELAND`) and the Slagglass, the Smokestack Parade (811) into Cogsworth (400–414, Zenith's foundry district), Strade Works (403) and the Engine core chamber. Design only. Gym 15.*

### Key events

- **The Arbiter blueprints and Zekrom freed.** In Strade Works' drafting vault: a ring of eighteen locks built *into the new Festival arena*, a keystone cradle "to be recovered from site AURELIA", and **"Calibration subject: UNIMPRINTED-01. Retention: indefinite."** In the core chamber the Dark Stone has cracked open around a half-emerged **Zekrom** in golden cable.
- **The Sump Purge begins, and Wenlow dies** (Interlude IV): "Operation Clear Air" sends the Directorate down into Nadir.

### Order of events

1. **Cogsworth** runs three shifts under Directorate banners; "Unity Rallies" in the plazas ("Order. Light. Unity."). Nadir workers commute up the lifts to build something they can't name.
2. **Rook** in a workers' canteen, off camera and unshaven: "I've got Sable on tape. With a Meridian keycard. I've had it for months. I was scared." Comedy scene "Off Camera" (before the infiltration). ⚑ **`:ch16_rook`**: *leak it now* (Kroll exposed realm-wide even without Ch13 evidence; Rook is fired and blacklisted, so he can't cut the grid in Ch21 or release the Zap Plate unless Marchetti turns) / *hold it for the Festival* (he leaks it at the Ch20 opening ceremony and stays in position: `ROOK_CUTS_GRID`).
3. **Gym 15, Strade Works:** **Magnus Strade** (prosthetic hand, pocket watch): "Faith gave us three hundred years of the Bleed. Engineering will give us the next three hundred without it." Badge 15, **TM91 Flash Cannon**; **Dive** suits from the bathysphere works.
4. **Infiltration** with Rook's keycards: **partner battle, you + Rook vs Marchetti + Quent** on the casting floor (`:FACTORY` → `:SCRAPYARD` as the floor is wrecked). Key item **Arbiter Blueprints** (above).
5. **The core chamber:** **boss: Zekrom.** Each bar snaps a containment cable: you are freeing it, not beating it. It tears out through the foundry roof into the Stormfront (`ZEKROM_FREED`): the Engine's original core is lost, and Voss must reroute through Lumen's grid. ☠ **`GO_OVERTIME` "Overtime"**: stay to "finish copying the blueprints" while the klaxon counts down from 3 (Rook warns you twice: "We go when the whistle goes, no heroics").
6. **Magnus** finds you in the vault and doesn't call security: "I don't build weapons. I build tolerances." ⚑ **`:ch16_magnus`**: *expose him* to the Zenith Council through Councillor Sallow (`MAGNUS_EXPOSED`: a board vote lost, the design leaks, but nobody is left inside) / *appeal to his conscience*, "Will you let it take a child?" (`MAGNUS_KEPT_FAITH`: in the finale he disables the Engine's safety governor: "No machine I have built will kill a child.").
7. **The Sump Purge:** every screen shows "Operation Clear Air". A worker beside you: "My mum lives down there."
8. **Interlude IV, "Clear Air"** (play as **Wenlow**, Corvin's apprentice): the Directorate comes up Mirefen's stilt-walks; move patients, hide the Sweetrot addicts among the glass patients ("Nobody ever looks at the glass ones."), and fight two officers with Corvin's spare Pokémon. The last scene ends on a single gunshot. **This death cannot be prevented.**
9. **Cliffhanger:** dawn, you, Rook and the blueprints on a supply-lift down into Nadir; smoke rises from Underveil.
10. *Optional, from 15 badges until the Festival:* **Brann's forge** (Cindervault's Hearthguild anvil, 244; most players find him on the way to Wyrmrest in Ch19): he knows his ring on your hand, says so if you told him the Light Stone was the Dominar's, and gives the **Cameruptite** (hidden Trials quest `AS_FORGE_REMEMBERS`).

### Areas *(design only; maps not built)*

| Map (ID) | Field | Built? | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|---|
| The Slag Mesa (801) | Wasteland (`:WASTELAND`) | no | Grass: Muk 65–69, Weezing 65–69, Garbodor 65–69, Magneton 65–69, Klang 65–69, Sandaconda 65–69, Hippowdon 65–69, Krookodile 65–69, Galarian Meowth 65–69, Copperajah 65–69, Durant 65–69, Ferrothorn 65–69, Galarian Stunfisk 65–69, Revavroom 65–69, Excadrill 65–69 |
| The Smokestack Parade (811) | Factory (`:FACTORY`) | no | _no wild table yet_ |
| Cogsworth (400) | Factory (`:FACTORY`) | no | Surf: Tentacruel 63–69, Pelipper 63–69, Sharpedo 63–69, Wailord 63–69, Mantine 63–69; Old Rod: Magikarp 35–45, Remoraid 35–45; Good Rod: Remoraid 60–68, Octillery 60–68, Kingler 60–68, Clawitzer 60–68 |
| Strade Works - Foundry Floor (403) | Factory (`:FACTORY`) | no | _no wild table yet_ |

### Key battles

**Gym 15 — Warden Magnus Strade** (Steel, `:FACTORY`, single battle, cap 71)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Ferrothorn | 69 | Rocky Helmet | Iron Barbs | Stealth Rock, Leech Seed, Power Whip, Gyro Ball |
| Excadrill | 69 | Life Orb | Mold Breaker | Drill Run, Iron Head, Rock Slide, Swords Dance |
| Kingambit | 70 | Black Glasses | Defiant | Kowtow Cleave, Iron Head, Sucker Punch, Swords Dance |
| Klinklang "Mark One" | 70 | Sitrus Berry | Clear Body | Shift Gear, Gear Grind, Wild Charge, Magnet Rise |
| Scizor | 70 | Metal Coat | Technician | Bullet Punch, U-turn, Knock Off, Swords Dance |
| Metagross "Engine" | 71 | Metagrossite | Clear Body | Meteor Mash, Zen Headbutt, Hammer Arm, Bullet Punch |

*Bag: Mega Ring, Full Restore, Full Restore; IV 28.*

- **Hard:** Ferrothorn 70 @Rocky Helmet, Excadrill 70 @Focus Sash, Kingambit 71 @Leftovers, Klinklang 71 @Sitrus Berry, Scizor 71 @Life Orb, Metagross 71 @Metagrossite
- **Casual:** Ferrothorn 64 @Rocky Helmet, Kingambit 65 @Black Glasses, Klinklang 65 @Sitrus Berry, Scizor 65 @Metal Coat, Metagross 66 @Metagrossite

*Field note:* "conveyor-belt arena; machines you can jam or overdrive." Steel ×1.5, Electric and Fire ×1.2; Fire may soften a Steel target's plating (30%, Def −1); no weather can start indoors. An explosion, or three quakes, wreck it into a **Scrapyard** (rust makes Water super effective on Steel; three charging moves restart the line). **Mega Metagross "Engine"**: the foundry hammers its plating home (+1 Def). *Tip:* Fire (Ferrothorn and Scizor take it ×4) and Ground; three Earthquakes wreck the floor into a Scrapyard, where rust makes Water super effective against his Steel types and takes away his ×1.5.

**You + Rook vs Marchetti and Quent** (tag double, casting floor, `:FACTORY` → `:SCRAPYARD`; Rook's partner team isn't in PBS yet)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Houndoom | 69 | Houndoominite | Flash Fire | Dark Pulse, Flamethrower, Sludge Bomb, Protect |
| Corviknight | 70 | Leftovers | Mirror Armor | Brave Bird, Iron Head, Tailwind, Roost |
| Mabosstiff | 71 | Sitrus Berry | Intimidate | Crunch, Play Rough, Wild Charge, Protect |

*Bag: Mega Ring, Full Restore, Full Restore; IV 28.*

- **Hard:** Houndoom 70 @Houndoominite, Corviknight 71 @Leftovers, Mabosstiff 71 @Sitrus Berry
- **Casual:** Houndoom 64 @Houndoominite, Corviknight 65 @Leftovers, Mabosstiff 66 @Sitrus Berry

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Bronzong | 69 | Sitrus Berry | Heatproof | Gyro Ball, Trick Room, Protect, Explosion |
| Magnezone | 70 | Sitrus Berry | Magnet Pull | Thunderbolt, Flash Cannon, Protect, Volt Switch |
| Porygon-Z | 71 | Life Orb | Download | Tri Attack, Discharge, Ice Beam, Protect |

*Bag: Full Restore, Full Restore; IV 28.*

- **Hard:** Bronzong 70 @Sitrus Berry, Magnezone 71 @Sitrus Berry, Porygon-Z 71 @Life Orb
- **Casual:** Bronzong 64 @Sitrus Berry, Magnezone 65 @Sitrus Berry, Porygon-Z 66 @Sitrus Berry

*Tip:* Mega Houndoom is the pair's one Mega. Quent's Bronzong may Explode and wreck the floor; three of Porygon-Z's Discharges restart the line.

**Boss — Zekrom** (`ZEKROM_ENGINE`, Prismfall Bosses, on `:FACTORY`)

- Lv 72; bars Casual 2 / Standard 3 / Hard 4. Opens with Hone Claws.
- Each break "snaps a containment cable" and gives Atk +1; break 2 wrecks the floor (`:FACTORY` → `:SCRAPYARD`) and it learns Bolt Strike.
- Last bar: it **breaks free** (result `:freed`), no faint and no catch.
- *Tip:* Ground, Ice, Dragon and Fairy; on the Scrapyard its Electric moves may paralyse your Steel types.

### Side quests

- **The Doll Who Waited** (`EL_DOLL_WHO_WAITED`, The Quiet Way; wired (playable)). A doll in the attic, Thistledown Manor attic (547). Unlock: Badges ≥ 14. A lantern with a child's scrawl: 'SOMETHING KNOCKS IN THE THISTLEDOWN ATTIC. IT WANTS ITS BUTTONS.'. Reward: Banettite, Ghostium Z; +2 pts.
- **Return to Sender** (`ZE_RETURN_TO_SENDER`, The Prize Exchange; wired (playable)). Postmaster Halloran, Gale Post Hall, Skyreach (325). Unlock: Badges ≥ 14. CALL FOR PROPOSALS #0412: DEAD LETTERS, THREE (3). DELIVER BY HAND. PRIZE: ONE (1) DRAWER, CLEARED. Reward: Pidgeotite, Electrium Z; +2 pts.
- **The Laureate's Prize** (`ZE_LAUREATE`, The Prize Exchange; designed (not wired yet)). Registrar Odalys Venn, the Prize Exchange, Lumen City (194). Unlock: Badges ≥ 14. The Exchange's highest prize: enter a machine of your own design in the Cogsworth Invention Bout. Your machine is your team. Reward: Ability Patch; +5 pts.
- **The Lift Strike** (`NA_LIFT_STRIKE`, The Gutter Book; designed (not wired yet)). the lift-workers' union, Midstair (830). Unlock: Badges ≥ 14. The cable-lift workers have stopped every lift between Zenith and Nadir. The Directorate wants them moving by morning. Reward: $6000; +4 pts.

**Event Pokémon:**

_None this chapter._

**Mega Stones and Z-crystals:**

- **Cameruptite** (Mega Stone): Brann, the Hearthguild anvil in Cindervault (`AS_FORGE_REMEMBERS`, from 15 badges).

- **Absolite** (Mega Stone, from Badge 14): The Slag Mesa, under the warning-cairn on the mesa's lip. hidden item. *(planned: map not built)*
- **Sablenite** (Mega Stone, from Badge 14): Barrow of the Wardens, a looted grave-niche the Sableye mine for its gems. hidden item. *(planned: map not built)*
- **Banettite** (Mega Stone, from Badge 14): Thistledown Manor attic: the doll who waited. quest EL_DOLL_WHO_WAITED.
- **Pidgeotite** (Mega Stone, from Badge 14): Gale Post Hall, Skyreach: the dead-letter bag. quest ZE_RETURN_TO_SENDER. *(planned: map not built)*
- **Metagrossite** (Mega Stone, from Badge 14): Strade Works Foundry Floor, the sorting-line puzzle. **puzzle**. *(planned: map not built)*
- **Gengarite** (Mega Stone, from Badge 14): Barrow Sanctum, the altar of the nameless Warden. item. *(planned: map not built)*
- **Poisonium Z** (Z-crystal, from Badge 14): The Smokestack Parade, a soot-black vent. hidden. *(planned: map not built)*
- **Ghostium Z** (Z-crystal, from Badge 14): Thistledown Manor attic: the doll who waited. quest EL_DOLL_WHO_WAITED (with the Banettite).
- **Electrium Z** (Z-crystal, from Badge 14): Gale Post Hall, Skyreach: the dead-letter drawer. quest ZE_RETURN_TO_SENDER (with the Pidgeotite). *(planned: map not built)*

### Gym 15 — Strade Works (Magnus Strade) *(design only)*

- **Puzzle (9/10, about 35 minutes): "tolerances."** One clock ticks when you step (or punch a time-clock to spend a tick standing still). Belts move whatever stands on them a tile per tick; presses slam on their beat (being under one = "Line stop!", back to the room start); lever groups reverse sets of belts; a crate under a press when it slams **jams it open for good**.
    - **410 Gatehouse:** ride the belt and punch the clock once so the beat-2 press lifts before you arrive.
    - **411 Assembly Line:** belt 3 is in two lever groups. Pull **A, then B** (belt 3 forward, belts 1 and 2 backward), ride belt 2 to the C platform, pull **C**, then punch the clock twice before the beat-3 press on belt 5. *(To be verified by the builder.)*
    - **412 Crane Bay:** you don't beat the machine, you *feed* it. Drop crate 1 on lane 2 two tiles upstream of press P2 so it arrives on P2's beat and jams it; reverse lane 3 with lever C and drop crate 2 for P4; time P1 and P3 with the clock. A crate a tick late is scrap ("Tolerance exceeded.").
- **Badge:** Badge 15. **TM91 Flash Cannon.** **Level cap after: 75.** **Field move:** Dive (HM06, the bathysphere works; 15 badges).
- **Mastery (optional):** the Tolerance Lab (414): three crates into three bays on the same tick, belts of 5, 7 and 8. Reward: Synthetic Seed ×2, Metal Coat and Magnus's tolerance gauge ("±0. No exceptions.").
- **Gym trainers:** 6 (Engineer ×2, Worker ×2, Scientist, Meridian Foreman), Lv 67–70. *(Not in PBS yet.)* GYM_PUZZLES also puts a partner battle with Magnus's apprentice just before the gym; the Act IV outline has none (its partner battle is the one with Rook, after the gym).

---

## Chapter 17 — "The Drowned Crown" *(this part needs an update)*

*The Drowned Road: the Brink (832) on the plateau's south-east rim, the Hanging Stair (820, `:SCRAPYARD`), the Drownings (821, the drained south coast) and Under the Drownings (822, Dive), to Underveil (420–433, Nadir's heart in drowned Aurelia's towers) with the Moon Market (423), Midstair (830), and Aurelia below: the Drowned Spires (824, `:UNDERWATER`), the Air Halls (825) and the Gilded Throne Vault with the Sun Court (826). Optional: Ironbloom (828, `:BLEED`); branch map: the Accord Archive (838, high Accord Standing). Design only. Gym 16.*

### Key events

- **Aurelia.** The Sun Court murals tell the real Prismfall (the Blight, the Two Weathers, the Chain, the Calling, the god breaking itself, the city falling, Princess Maren pulling a colourless shard from the cradle's wreck). At the keystone cradle your chest glows with eighteen colours. Nyx: **"Oh. Oh, darling. You're the missing piece."** Sahar reads: *"Here rests the One that is every color and none."* You carry a splinter of the Legend Plate.
- **Voss names himself.** House Aurel: "We changed the name and kept the grudge." He admits AF 290 ("My array. My dials."), calls the Lowlight's twelve dead *meaningful*, and makes his offer (⚑ `:ch17_voss_offer`).

### Order of events

1. **The Brink**, **the Hanging Stair** and **the Drownings** down to Underveil the morning after the Purge: smoke, broken lanterns, Directorate barricades, dozens dead; Mother Gutter's Muk holds one barricade. ☠ **`GO_INTO_THE_LINE` "Into the Line"**: walk to the front of the lantern crowd as the shield wall advances; Nyx's courier grabs your sleeve ("You're the one thing they want alive. Don't make them choose."). *Stay back* and the line stops a yard short, the Bell Tower rings and it steps back. *Pull free*, a WARNING about the rifles, then *Stand between them*: a fight against two officers ordered to take you alive, and one rifle in the second rank whether you win it or not.
2. **Nyx Calloway** in the Moon Market, who has been carrying bodies: "Underveil isn't on the Accord's maps, sweetheart. That's the point of Underveil." That afternoon **Nadir declares independence** from the Moon Market steps (legally meaningless; everyone cheers). Comedy scene "The Price" (before the gym).
3. **Gym 16, the Hall of Whispers:** Nyx, an illusion double battle. Badge 16, **TM79 Dark Pulse**. Afterwards, unprompted: "Two years ago I sold Voss the way into the Sun Court. ... I'm the one who opened it."
4. ⚑ **`:ch17_nyx`**: she has the Engine's arena schematics. *Trade your own secret* (`NYX_BARGAIN_TAKEN`: in Ch21 she cuts Meridian's comms precisely) / *refuse* (she helps anyway, sloppily, and is injured).
5. *Branch (high Accord Standing):* **the Accord Archive** (838), a sealed Coastwatch vault on the Drownings: the Concordance's Secret Articles in Maren's hand (the Tuning, the Hymn of Return). Brann confesses here, early and gently, and gives you Maren's original Hymn page.
6. **The dive into Aurelia** (Dive): Sahar leads ("Three hundred years. I've waited my whole *life*."), Edda pilots the support boat. Golden terraces under green water, Gilder machines in coral, the Gilded King's statues with their faces chiselled off.
7. **The Sun Court** (above). ☠ **`GO_THE_THRONE` "The Throne"**: sit on the Gilded King's throne (Sahar: "Don't touch anything gold. *Anything*."; the armrests are open hands).
8. **Voss in the Sun Court**, helmet off in an air pocket, come for the cradle: "Gods are absentee landlords. ... I'm trying to make sure we never need one again." ⚑ **`:ch17_voss_offer`**: *refuse* / *feign agreement* (`VOSS_FEIGNED`: he lets you close in the finale; risky with high Meridian Standing and live telemetry) / *accept* (`VOSS_ACCEPTED`: opens the Concord Dawn ending path).
9. **Admin battle: Kroll** holds the Sun Court (`:CAVE`), or **Quent** if Kroll was beaten publicly in Ch13, while Voss's team lifts the cradle out through the wall. He leaves by submarine: "Win your badges. I'll see you at the coronation."
10. **Ysolde in Underveil** lights a Gravenmoor lantern for each of the Purge's dead: "Is he eating? Kestrel. You'd know better than I would."
11. **Brann's confession** at the Underveil docks (if not given in the Archive): the Tuning is real; the Crown kills Sovereigns; he reset the Crown's stone after the Fracture, knew it was short and never asked where the rest went; Valen's arm is crystal to the shoulder: "He has weeks. Maybe the Festival." Valen's message: "Win your last two badges. Then come to me, and I'll tell you everything."
12. **Cliffhanger** on the docks: Nyx counts on her fingers every power that wants you in that arena. "Thirty days, sweetheart." Edda: "Then we'd best make sure you walk in on your own feet." **END OF ACT IV.**

### Areas *(design only; maps not built)*

| Map (ID) | Field | Built? | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|---|
| The Brink (832) | Stormfront (`:STORMFRONT`) | no | _no wild table yet_ |
| The Hanging Stair (820) | Scrapyard (`:SCRAPYARD`) | no | Grass: Magneton 67–71, Klinklang 67–71, Klang 67–71, Metang 67–71, Scrafty 67–71, Muk 67–71, Bronzong 67–71, Bisharp 67–71, Excadrill 67–71, Copperajah 67–71, Perrserker 67–71, Duraludon 67–71, Toxicroak 67–71, Garbodor 67–71, Skarmory 67–71, Skuntank 67–71, Scizor 67–71 |
| The Drownings (821) | Water Surface (`:WATER_SURFACE`) | no | Grass: Skuntank 68–72, Kilowattrel 68–72, Pelipper 68–72, Cramorant 68–72, Wugtrio 68–72, Scrafty 68–72, Honchkrow 68–72, Alolan Muk 68–72, Corviknight 68–72, Pincurchin 68–72; Surf: Tentacruel 68–72, Pelipper 68–72, Wailord 68–72, Sharpedo 68–72, Mantine 68–72, Barraskewda 68–72, Drednaw 68–72, Jellicent 68–72, Staryu 68–72, Dragalge 68–72, Seadra 68–72, Wishiwashi 68–72, Lapras 68–72; Old Rod: Magikarp 40–50, Finneon 40–50; Good Rod: Lumineon 65–72, Seadra 65–72, Kingler 65–72, Clawitzer 65–72 |
| Under the Drownings (822) | Underwater (`:UNDERWATER`) | no | Grass: Lanturn 68–73, Lumineon 68–73, Relicanth 68–73, Dhelmise 68–73, Mantine 68–73, Octillery 68–73, Huntail 68–73, Gorebyss 68–73, Cursola 68–73, Corsola 68–73, Alomomola 68–73, Bruxish 68–73, Pyukumuku 68–73, Jellicent 68–73, Kingdra 70–73 |
| Underveil - Lantern Tiers (420) | New Moon (`:NEW_MOON`) | no | _no wild table yet_ |
| Underveil - Moon Market (423) | New Moon (`:NEW_MOON`) | no | _no wild table yet_ |
| Underveil - Sump Docks (424) | Corrosive Mire (`:CORROSIVE_MIRE`) | no | _no wild table yet_ |
| Underveil - Barons' Stair (425) | New Moon (`:NEW_MOON`) | no | _no wild table yet_ |
| Underveil - Bell Tower of Aurel (426) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | no | _no wild table yet_ |
| Drowned Cathedral of Aurel (429) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | no | _no wild table yet_ |
| Midstair (830) | Scrapyard (`:SCRAPYARD`) | no | _no wild table yet_ |
| Aurelia - Drowned Spires (824) | Underwater (`:UNDERWATER`) | no | Grass: Relicanth 69–73, Dhelmise 69–73, Jellicent 69–73, Lanturn 69–73, Clawitzer 69–73, Omastar 69–73, Kabutops 69–73, Carracosta 69–73, Gorebyss 69–73, Huntail 69–73, Mantine 69–73, Bruxish 69–73, Barbaracle 69–73, Dracovish 69–73, Arctovish 69–73 |
| Aurelia - Air Halls (825) | Cave (`:CAVE`) | no | Cave: Crawdaunt 70–74, Toxapex 70–74, Skuntank 70–74, Drapion 70–74, Scrafty 70–74, Toxicroak 70–74, Bisharp 70–74, Golbat 70–74, Clawitzer 70–74, Barbaracle 70–74, Quagsire 70–74, Seismitoad 70–74, Alolan Muk 70–74, Honchkrow 70–74 |
| Aurelia - Gilded Throne Vault (826) | Cave (`:CAVE`) | no | Cave: Golurk 71–74, Bronzong 71–74, Claydol 71–74, Sigilyph 71–74, Cofagrigus 71–74, Carbink 71–74, Klefki 71–74, Runerigus 71–74, Doublade 71–74, Metang 71–74, Duraludon 71–74, Aegislash 71–74, Gigalith 71–74, Stonjourner 71–74 |
| Ironbloom (828) | The Bleed (`:BLEED`) | no | Grass: Ferrothorn 71–74, Klefki 71–74, Ferroseed 71–74, Aggron 71–74, Steelix 71–74, Scizor 71–74, Metang 71–74, Corviknight 71–74, Skarmory 71–74, Excadrill 71–74, Duraludon 71–74, Bisharp 71–74, Mawile 71–74, Copperajah 71–74, Magnezone 71–74, Aegislash 71–74, Metagross 72–74 |
| Accord Archive (838) | Mindscape (`:MINDSCAPE`) | no | _no wild table yet_ |

### Key battles

**Gym 16 — Warden Nyx Calloway** (Dark, `:NEW_MOON`, **double battle**, cap 75)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Grimmsnarl | 73 | Light Clay | Prankster | Reflect, Light Screen, Spirit Break, Fake Out |
| Weavile | 73 | Magical Seed | Pressure | Fake Out, Night Slash, Knock Off, Ice Shard |
| Absol "Omen" | 74 | Absolite | Super Luck | Night Slash, Sucker Punch, Play Rough, Protect |
| Umbreon | 74 | Leftovers | Inner Focus | Foul Play, Snarl, Helping Hand, Wish |
| Zoroark "Nobody" | 75 | Life Orb | Illusion | Night Daze, Flamethrower, Sludge Bomb, Nasty Plot |
| Honchkrow | 74 | Sitrus Berry | Super Luck | Night Slash, Brave Bird, Sucker Punch, Heat Wave |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Grimmsnarl 74 @Light Clay, Weavile 74 @Magical Seed, Absol 75 @Absolite, Umbreon 75 @Leftovers, Zoroark 75 @Choice Specs, Honchkrow 75 @Life Orb
- **Casual:** Grimmsnarl 68 @Light Clay, Weavile 68 @Sitrus Berry, Absol 69 @Absolite, Umbreon 69 @Leftovers, Zoroark 70 @Sitrus Berry

*Field note:* "nothing on the field is what it looks like; illusions mask both sides." Dark ×1.5, shadow moves ×1.2; non-Dark/Ghost moves are ×0.9 accurate; Swift ×1.5 and light moves ×1.3 pierce it; Moonblast is ×0.75. Three Dark Pulses (or Dark Void) deepen it to the **Abyss**; three light moves relight Nadir's gaslamps (**Lamplight**: normal accuracy, Fire and Electric ×1.2). **Mega Absol "Omen"** (Magic Bounce guards the Illusion games). *Tip:* Fighting, Bug and Fairy (but not Moonblast); three Dazzling Gleams or Flash Cannons give you Lamplight. Zoroark's Illusion can hide as any of her team.

**Sabine Kroll, the Sun Court** (`MERIDIAN_KROLL` v1, `:CAVE`), or **Dr Quent** (v2) if Kroll was beaten publicly in Ch13

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Sharpedo | 73 | Sharpedonite | Speed Boost | Crunch, Liquidation, Ice Fang, Protect |
| Toxicroak | 73 | Life Orb | Dry Skin | Drain Punch, Gunk Shot, Sucker Punch, Earthquake |
| Honchkrow | 74 | Scope Lens | Super Luck | Night Slash, Brave Bird, Sucker Punch, Roost |
| Obstagoon | 74 | Flame Orb | Guts | Obstruct, Knock Off, Facade, Close Combat |
| Drapion | 75 | Scope Lens | Battle Armor | Knock Off, Cross Poison, Earthquake, Rock Slide |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Sharpedo 74 @Sharpedonite, Toxicroak 74 @Life Orb, Honchkrow 75 @Scope Lens, Obstagoon 75 @Flame Orb, Kingambit 74 @Black Glasses, Drapion 75 @Scope Lens
- **Casual:** Sharpedo 68 @Sharpedonite, Honchkrow 69 @Scope Lens, Obstagoon 69 @Sitrus Berry, Drapion 70 @Scope Lens

- **Quent instead:** Bronzong 73 @Leftovers, Magnezone 73 @Air Balloon, Metagross 74 @Metagrossite, Porygon-Z 75 @Life Orb.
- *Field note:* Cave: Rock ×1.5 and sound ×1.5; the low ceiling halves non-contact Flying moves and lets Ground hit fliers (Honchkrow). Kroll's play (the Hammer's) is the cave-in: one quake cracks the ceiling and the next brings it down on everyone (1/8, Rock-type; Rock Head, Bulletproof and Overcoat are safe). Two Power Gems turn it into a Crystal Cavern.

### Side quests

- **Dogs of the Moon Market** (`NA_MOON_MARKET_DOGS`, The Gutter Book; wired (playable)). Six-Fingers Ottoline, the Moon Market, Underveil (423). Unlock: Badges ≥ 15. CHALK: BARONS' KENNEL. THREE CAGES. NOBODY SAW NOTHING. Reward: Houndoominite, Darkinium Z; +3 pts.
- **Mother Gutter's Ledger** (`NA_GUTTER_DEBTS`, The Gutter Book; wired (playable), given in person, not on the board). Mother Gutter, the Moon Market, Underveil (423). Unlock: Badges ≥ 15. Three debtors in the market owe her: the Bandage Peddler, the Lantern Smith and the Sump Broker. Collect, pay it yourself, or forgive it; then she fights you (Corrosive Mire, Lv 71-73). Reward: $8000 and Black Sludge, from her; +4 pts.
- **The Forge Remembers** (`AS_FORGE_REMEMBERS`, The Trial by Flames; wired (playable)). Brann Holloway, the Hearthguild Hall, Cindervault (after the Ring) (244). Unlock: Badges ≥ 15 and quest_done(:OS_RING_DAY); after OS_RING_DAY. Brann found something in the slag. Reward: Cameruptite; +0 pts.
- **Old Cinder** (`AS_OLD_CINDER`, The Trial by Flames; wired (playable)). Roost-keeper Tarn, Pyre Keep, the Dragon Roosts (248). Unlock: Badges ≥ 15. WRIT: The war-Charizard Old Cinder will not leave the high roost. Its rider fell at the front. Bring it down, honourably. Reward: Charizardite X, Dragonium Z; +3 pts.
- **The Brazier Writ** (`AS_BRAZIER_WRIT`, The Trial by Flames; wired (playable)). Legate Varra Kosk, the Crucible, Cindervault (240). Unlock: Badges ≥ 15. WRIT OF THE BRAZIER: the Crucible keeps one heartstone for one who earns it without being born to a dragon. Reward: Salamencite, Firium Z; +4 pts.
- **The Tyrant's Heart** (`OS_TYRANT_HEART`, The Rolls of Unearthing; wired (playable)). Curator-Elect Nasrin Vael, the Cragholm lift-house rack; the dig is on the Vertebrae (360). Unlock: Badges ≥ 15. TABLET: A tyrant's heart lies in the third vertebra. Dig it out whole. Reward: Tyranitarite, Groundium Z; +4 pts.
- **Deliverer** (cameo, Amaria and Titania; CAMEOS §6): after Gym 16, Edda's divers report a woman swimming without a suit in Aurelia's lower galleries, singing to a Lapras, and a knight pacing the drained shallows. Dive a short maze to Amaria in a flooded Gilder hall ("it isn't dead, it's *waiting*": a Ruin Route hint). **Double battle** on `:WATER_SURFACE`: Ludicolo 76 @Life Orb, Milotic 76 @Leftovers, Kingdra 77 @Damp Rock, Lapras 78 @Leftovers and Corviknight 76 @Leftovers, Mawile 76 @Life Orb, Kingambit 77 @Black Glasses, Aegislash 78 @Weakness Policy. Reward: a Liquidation TM, an Assault Vest and a Lapras of your own (Deliverer's calf).

**Event Pokémon:**

- **Charizard "Old Cinder" Lv 72 (SOLARPOWER)**: boss battle (guards a reward; doesn't join), Pyre Keep, the Dragon Roosts (high roost). Climb to the high roost and fight the grieving war-Charizard.

**Mega Stones and Z-crystals:**

- **Sharpedonite** (Mega Stone, from Badge 15): Underveil Sump Docks, a harpooned Sharpedo jaw in the net-loft. hidden item. *(planned: map not built)*
- **Swampertite** (Mega Stone, from Badge 15): The Drownings, a mud-bank islet (Surf). hidden item. *(planned: map not built)*
- **Charizardite Y** (Mega Stone, from Badge 15): The Brink, the wind-scoured ledge above the drop. hidden item. *(planned: map not built)*
- **Cameruptite** (Mega Stone, from Badge 15): Hearthguild Hall, Cindervault: Brann's spare. quest AS_FORGE_REMEMBERS. *(planned: map not built)*
- **Charizardite X** (Mega Stone, from Badge 15): Pyre Keep Dragon Roosts: Old Cinder, a retired Legion war-Charizard. **boss** AS_OLD_CINDER. *(planned: map not built)*
- **Gyaradosite** (Mega Stone, from Badge 15): Aurelia - Drowned Spires, the flooded bell (Dive). hidden item. *(planned: map not built)*
- **Houndoominite** (Mega Stone, from Badge 15): Underveil Moon Market: the Barons' kennel (Gutter Book). quest NA_MOON_MARKET_DOGS. *(planned: map not built)*
- **Tyranitarite** (Mega Stone, from Badge 15): Cragholm rack: the tyrant's heart (Rolls of Unearthing rank 2). quest OS_TYRANT_HEART. *(planned: map not built)*
- **Garchompite** (Mega Stone, from Badge 15): The Dry Tide, a sand-sunk caravan. hidden item. *(planned: map not built)*
- **Salamencite** (Mega Stone, from Badge 15): The Crucible, Cindervault: the brazier writ (Trial by Flames rank 2). quest AS_BRAZIER_WRIT. *(planned: map not built)*
- **Firium Z** (Z-crystal, from Badge 15): The Crucible: the brazier's own sliver. quest AS_BRAZIER_WRIT (with the Salamencite). *(planned: map not built)*
- **Groundium Z** (Z-crystal, from Badge 15): Cragholm rack, the tyrant's heart dig. quest OS_TYRANT_HEART (with the Tyranitarite). *(planned: map not built)*
- **Darkinium Z** (Z-crystal, from Badge 15): Underveil Moon Market, the Barons' kennel. quest NA_MOON_MARKET_DOGS (with the Houndoominite). *(planned: map not built)*
- **Dragonium Z** (Z-crystal, from Badge 15): Pyre Keep: sewn into Old Cinder's harness. **boss** AS_OLD_CINDER (with the Charizardite X). *(planned: map not built)*
- **Waterium Z** (Z-crystal, from Badge 15): Under the Drownings, a drowned shrine (Dive). hidden. *(planned: map not built)*

### Gym 16 — the Hall of Whispers (Nyx Calloway) *(design only)*

- **Puzzle (9/10, about 40 minutes): "information is the key."** Guards walk fixed, step-driven patrols and see 3 tiles in the dark, 5 in lamplight (caught = back to the room start). A guard who sees a shuttered lantern open **turns to face it**.
    - **430 Vestibule:** open the lantern; the guard turns to look and you slip past behind him.
    - **431 Gallery of Shadows:** open lantern 2 to turn guard 1 north; wait in the alcove (guards never look into alcoves) for guard 2's loop to reach its far end; open lantern 4 at the exit to turn guard 3 away from you; close lantern 2 behind you. *(To be verified by the builder.)*
    - **432 The Vault** ("knowledge moves the walls"): taking or returning a dossier toggles two doors (A: d1 and d5; B: d1 and d2; C: d4 and d5). **12 actions:** d1 → R1, d5 → R3, d3 → R2, **take B**, d3 → R3, d5 → R1, **take A**, d1 → H, d2 → R2, d3 → R3, **take C**, d4 → X. Taking A first seals you in: put it back.
- **Badge:** Badge 16. **TM79 Dark Pulse.** **Level cap after: 80.**
- **Mastery (optional):** the Ledger (434): past two guards, sell one dossier back to Nyx; each opens a different strongbox (TMs, seeds, or the Gilded Chain bill of sale). Reward: Magical Seed ×2, Black Glasses and the box's extra.
- **Gym trainers:** 6 (Burglar ×2, Gambler, Rocker, Hollow Defector, Informant), Lv 71–74. *(Not in PBS yet.)*

### Aurelia (Dive) *(design only; DUNGEON_PUZZLES 9/10, about 40 minutes)*

- **Breath:** 30 steps underwater; at 0 you surface where you dived. Sunken air bells refill it.
- **824 Drowned Spires:** the route to the Air Halls is 41 steps; ring the west bell's rope to tip its air to the middle spire and split the swim 20 + 21.
- **825 Air Halls:** each floodgate you open drains a hall into 824 (a new air pocket appears there) and opens a dry path; alternate drain, dive, surface three times to reach the vault.
- **826 Gilded Throne Vault:** the three alcoves need light at once, but floodgate 2 floods alcove 3's stair. Open gates 1 and 3, walk up alcove 3's stair, then open gate 2 from inside the alcove. Nyx's hints.

# Act V — Sovereign

*Design only (outline: `story/08_ACT_V.md`; the Festival draw and endings: `story/10_CHOICES_ENDINGS.md` and `design/NARRATIVE_KEYS.md`; the war: `14_WAR_AND_BLESSING.md`). The only built Act V maps are the Ch19 war theatre (920, 924–926, 928–930), with its soldiers, partner battle and legendary boss event wired. Every Festival team is in `pbs/trainers.txt`; Crownhaven is not built.*

## Chapter 18 — "Once Upon a Time" *(this part needs an update)*

*The Blind Road out of Underveil: the Throat (852, `:NEW_MOON`), the Blindwater (840, `:CAVE`), the Lightless Deep (844 `:DARK_CRYSTAL` / 845 `:NEW_MOON`), the Inverted Ward (848, `:INVERSE`), Mothwell (850), the Gloamwood Verge (841) to Gloaming (440–455, Elowen's twilight corner) and the Great Tree Roots (443). Design only. Gym 17.*

### Key events

- **Pecharunt** in the Lightless Deep: the source of Sweetrot. Beating it frees the thralls across Nadir, and the old story turns over: Pecharunt enthralled the **Loyal Three** centuries ago and sent them to steal Elowen's Plates, and the "Gossamer Ogre" drove them off.
- **The Hymn of Return and K7.** Celestine has the choir sing you the whole Hymn ("It says *walker*."), then Kestrel begs you to stay out of Crownhaven (⚑ `:ch18_kestrel_ring`; ☠ `GO_STAY_OUT`).

### Order of events

1. **Down, not up:** below the drained Sump into **the Lightless Deep**, following Corvin's trace of Sweetrot (or Wenlow's notes if Corvin was never freed): pink crystal, smiling thralls tending peach-shaped growths, and **Mother Gutter**, the first thrall.
2. **Boss: Pecharunt** (its "mochi" poison spreads Sweetrot across the field). The Sweet Market's vendors blink awake in the street. If `OGERPON_TRUSTED`, Ogerpon waits at the Deep's mouth and walks with you to Gloaming.
3. *Optional:* **the Inverted Ward** (848), an abandoned Choir hospital turned upside down by the thinning Glass.
4. **The Gloamwood Verge:** Prince Caedmon has signed the **Forest Compact**, Meridian survey-flags line the wood, and the Thornguard turns you back "by royal order". The dusk is spreading west (Briarwick's looms work by lamplight at noon). **Celestine**, in her true form (you met her disguised at Briarwick's shrine in Ch3), dissolves the checkpoint with one sentence: "If you stop this child, the forest will remember your name, and it will say it wrong forever."
5. *Optional:* **Queen Maelis**, "resting" under polite guard in a dusk-garden: "The forest is the *sovereign*. I'm just the gardener it tolerates." She gives you a **Royal Writ** (key item: the Wardguard escort to Crownhaven even at low Accord Standing).
6. ☠ **`GO_FAIR_BARGAIN` "Fair Bargain"**: at the lantern-moth market, accept "the answer to your mother's last question" without asking the price (Celestine warned you on arrival: "always ask what it costs *before* you say yes").
7. Comedy scene "Phrasing" (Celestine, who cannot lie, asked about Juno's cooking).
8. **Gym 17, the Storybook Gym:** Celestine. Badge 17, **TM21 Dazzling Gleam**. Her one power play is a **Z-move, not a Mega**: Mimikyu with the Mimikium Z ("This is the part where it hugs you. Hold still. It's worse if you don't.").
9. **The Hymn of Return** in the dusk-chapel at the Great Tree's roots. If you have Wick's verse (Ch10) or Maren's page (the Accord Archive, Ch17), the last verse visibly completes in the key item.
10. **K7** at the Great Tree's roots on `:FAIRY_TALE`: Kestrel, Meridian's sponsored entrant with 18 badges, insists he's the knight and you're the dragon (at high Bond he flinches mid-battle). "Valen wants a lock. Voss wants a key. Your Hollow friends want a crowbar."
11. ⚑ **`:ch18_kestrel_ring`** (if you have Morwen's Ring): *give it now* (Bond up, Redeemed path more likely; it answers him at the semifinal as his Scizor's first Mega) / *keep it* (give it at the semifinal instead).
12. ☠ **`GO_STAY_OUT` "Somebody Else's Story"**: answer *Yes* to "Stay out of Crownhaven?" and then let him walk away. On *No*: "You're going to come. Fine. Then don't lose before you reach me."
13. ⚑ **`:war_legend`** (Ch17–18, 14_WAR_AND_BLESSING): Isenmar asks you to *calm Kyogre* in the Ice Vault, Ashkaar to *wake Reshiram* early with the oath; or *neither* (the only answer that keeps both legends off the Glass Dunes).

### Areas *(design only; maps not built)*

| Map (ID) | Field | Built? | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|---|
| The Throat (852) | New Moon (`:NEW_MOON`) | no | _no wild table yet_ |
| The Blindwater (840) | Cave (`:CAVE`) | no | Cave: Golbat 71–76, Amoonguss 71–76, Weavile 71–76, Malamar 71–76, Sableye 71–76, Drapion 71–76, Krookodile 71–76, Zweilous 71–76, Honchkrow 71–76, Absol 71–76, Zoroark 71–76, Parasect 71–76, Shiinotic 71–76, Thievul 71–76, Breloom 71–76, Deino 71–76, Obstagoon 71–76; Surf: Whiscash 71–77, Quagsire 71–77, Crawdaunt 71–77, Gyarados 71–77, Seismitoad 71–77; Old Rod: Magikarp 40–50, Barboach 40–50; Good Rod: Barboach 70–76, Whiscash 70–76, Crawdaunt 70–76, Basculin 70–76 |
| Lightless Deep (844) | Dark Crystal Cavern (`:DARK_CRYSTAL`) | no | Cave: Weavile 72–77, Sableye 72–77, Malamar 72–77, Drapion 72–77, Bisharp 72–77, Zweilous 72–77, Crobat 72–77, Grimmsnarl 72–77, Honchkrow 72–77, Noivern 72–77, Dusclops 72–77, Zoroark 72–77, Deino 72–77, Tyranitar 72–77, Pupitar 72–77, Morpeko 72–77, Hydreigon 72–77 |
| Lightless Deep B1F (845) | New Moon (`:NEW_MOON`) | no | Cave: Zweilous 74–78, Weavile 74–78, Honchkrow 74–78, Mandibuzz 74–78, Krookodile 74–78, Absol 74–78, Tyranitar 74–78, Skuntank 74–78, Shiftry 74–78, Cacturne 74–78, Mightyena 74–78, Obstagoon 74–78, Scrafty 74–78, Sableye 74–78, Hydreigon 74–78 |
| The Inverted Ward (848) | Inverse (`:INVERSE`) | no | Grass: Malamar 75–79, Ditto 75–79, Zoroark 75–79, Kecleon 75–79, Sableye 75–79, Shuckle 75–79, Inkay 75–79, Spinda 75–79, Smeargle 75–79, Mr. Mime 75–79, Castform 75–79, Absol 75–79, Blissey 75–79, Snorlax 75–79, Slaking 75–79, Porygon2 75–79 |
| Mothwell (850) | Cave (`:CAVE`) | no | _no wild table yet_ |
| The Gloamwood Verge (841) | Silkwood (`:SILKWOOD`) | no | Grass: Whimsicott 73–78, Floette 73–78, Lilligant 73–78, Aromatisse 73–78, Slurpuff 73–78, Granbull 73–78, Azumarill 73–78, Ribombee 73–78, Shiinotic 73–78, Comfey 73–78, Grimmsnarl 73–78, Alcremie 73–78, Clefable 73–78, Wigglytuff 73–78, Dedenne 73–78, Mimikyu 73–78, Hatterene 73–78, Gardevoir 73–78, Togekiss 73–78; Surf: Tentacruel 73–78, Azumarill 73–78, Swanna 73–78, Pelipper 73–78, Lapras 73–78, Mantine 73–78; Old Rod: Magikarp 40–50, Luvdisc 40–50; Good Rod: Luvdisc 72–78, Alomomola 72–78, Staryu 72–78, Corsola 72–78 |
| Gloaming (440) | Fairy Tale (`:FAIRY_TALE`) | no | _no wild table yet_ |
| Great Tree Roots (443) | Silkwood (`:SILKWOOD`) | no | _no wild table yet_ |

### Key battles

**Gym 17 — Warden Celestine Aubade** (Fairy, `:FAIRY_TALE`, cap 80; Core and the Act V outline make it a double battle, GYM_PUZZLES a single)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Tinkaton | 79 | Sitrus Berry | Mold Breaker | Fake Out, Gigaton Hammer, Play Rough, Knock Off |
| Alcremie | 78 | Magical Seed | Aroma Veil | Helping Hand, Dazzling Gleam, Protect, Recover |
| Mimikyu | 78 | Mimikium Z | Disguise | Play Rough, Shadow Claw, Shadow Sneak, Swords Dance |
| Azumarill | 79 | Sitrus Berry | Thick Fat | Aqua Jet, Play Rough, Liquidation, Superpower |
| Togekiss "Vigilant" | 79 | Leftovers | Serene Grace | Follow Me, Air Slash, Dazzling Gleam, Aura Sphere |
| Sylveon "Vow" | 80 | Pixie Plate | Pixilate | Hyper Voice, Draining Kiss, Psyshock, Calm Mind |

*Bag: Full Restore, Full Restore; IV 31.*

- **Hard:** Tinkaton 80 @Sitrus Berry, Alcremie 79 @Magical Seed, Mimikyu 79 @Mimikium Z, Azumarill 80 @Sitrus Berry, Togekiss 80 @Leftovers, Sylveon 80 @Leftovers
- **Casual:** Tinkaton 73 @Sitrus Berry, Alcremie 72 @Leftovers, Mimikyu 72 @Mimikium Z, Togekiss 73 @Leftovers, Sylveon 74 @Pixie Plate

*Field note:* "the arena is a storybook: choose your role (knight, dragon or thief), and the story's rules change who's strong." Fairy, Dragon ×1.5, Steel ×1.3; blade moves ×1.3 (and Steel strikes Dragons ×1.5, like a dragonslayer); Fire also hits as Dragon; Draining Kiss ×2 and wakes a sleeper; Magic Bounce, Mirror Armor and Pastel Veil +1 Sp. Def on entry. Three Dragon attacks wake the dragon under the castle: **Dragon's Den**. *Tip:* Steel and Poison; three Dragon moves turn her Fairy field into one that favours Dragons and Fire. On Hard her last Pokémon is a 2-bar boss (`WARDEN_ACE_2BAR`).

**K7 — Kestrel, the Great Tree's roots** (`:FAIRY_TALE`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 77 | Sharp Beak | Intimidate | Brave Bird, Close Combat, Double-Edge, U-turn |
| Mismagius | 77 | Life Orb | Levitate | Shadow Ball, Mystical Fire, Thunderbolt, Nasty Plot |
| Scizor | 78 | Life Orb | Technician | Bullet Punch, U-turn, Knock Off, Swords Dance |
| Hydreigon | 78 | Life Orb | Levitate | Dragon Pulse, Dark Pulse, Flash Cannon, Flamethrower |
| **Starter**† | 79 | Sitrus Berry | (slot 0) | (regenerated for the swapped species) |
| Aegislash "Morwen" | 79 | Leftovers | Stance Change | King's Shield, Shadow Ball, Sacred Sword, Shadow Sneak |

*Bag: Full Restore, Full Restore; IV 31.*

- **Hard:** Staraptor 78 @Choice Band, Mismagius 78 @Life Orb, Scizor 79 @Life Orb, Hydreigon 79 @Life Orb, Starter 80 @Life Orb, Aegislash 80 @Weakness Policy
- **Casual:** Mismagius 72 @Sitrus Berry, Scizor 73 @Metal Coat, Hydreigon 73 @Sitrus Berry, Starter 74 @Sitrus Berry, Aegislash 74 @Leftovers

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* still no Mega. Morwen's Mismagius (from Ysolde, Ch15) has taken Krookodile's place.

**Boss — Pecharunt** (the Lightless Deep) *(planned multi-bar boss; not registered in Prismfall Bosses yet).*

### Side quests

- **Encore** (`EL_ENCORE`, The Quiet Way; wired (playable)). Dorian Pell, the Grand Stage, Pell Playhouse, Saltmere (154). Unlock: Badges ≥ 16. A gilt-edged lantern: 'ONE NIGHT ONLY. THE PLAYHOUSE REQUIRES A STAR. - D.P.'. Reward: Lopunnite, Normalium Z; +2 pts.
- **The Twilight Cloister** (`EL_TWILIGHT_CLOISTER`, The Quiet Way; designed (not wired yet)). the Abbess, the Twilight Cloister, Gloaming (440). Unlock: Badges ≥ 16. The last trial of the Quiet Way: walk the dusk-chapels from end to end without saying anything at all. Reward: Magical Seed x3; +5 pts.
- **The Causeway Matriarch** (`IS_CAUSEWAY_MATRIARCH`, The Tally; wired (playable)). the Matriarch, the Frostflat Causeway at low tide (560). Unlock: Badges ≥ 16. A Kangaskhan the size of a hut has taken the Frostflat Causeway. Reward: Kangaskhanite; +3 pts.
- **Sweetrot** (`NA_SWEETROT`, The Gutter Book; designed (not wired yet)). a Sweetrot vendor, the Moon Market, Underveil (423). Unlock: S150 CH18_PECHARUNT_DONE. The Sweetrot vendors woke from Pecharunt's spell craving tea. Terrible tea. One cup in particular. Reward: Poltchageist Lv 72 (HOSPITALITY); +4 pts.
- **Dreamwalker** (`AN_SHIV`, The Rite of Reflection; designed (not wired yet)). Lector Saffi Ivarne, the dusk-chapels of Gloaming (440). Unlock: Badges ≥ 17. A stranger has been walking through other people's dreams in Gloaming and leaving them better rested. The Lectors want a word. Reward: Magical Seed; +3 pts.
- **Dreamwalker, the cameo fight** (Shiv; CAMEOS): in Gloaming's dusk-chapels a grinning stranger keeps appearing in the townsfolk's dreams; he says he's met you before, on a ferry. Fight: Sableye 80 @Leftovers, Liepard 81 @Focus Sash, Hypno 82 @Leftovers, Malamar 82 @Sitrus Berry, Cinccino 83 @King's Rock, Ambipom 84 @Silk Scarf.

**Event Pokémon:**

- **Poltchageist Lv 72 (HOSPITALITY)**: gift, the Moon Market, Underveil. Brew Larch's kelp tea for the Sweetrot vendors. *(designed, not implemented)*
- **Kangaskhan "The Matriarch" Lv 78 (SCRAPPY)**: boss battle (guards a reward; doesn't join), the Frostflat Causeway, the old cairn (low tide). Talk to her on the causeway's crown and prove you're worth the road.

**Mega Stones and Z-crystals:**

- **Galladite** (Mega Stone, from Badge 16): The Gloamwood Verge, the knight's barrow. item. *(planned: map not built)*
- **Medichamite** (Mega Stone, from Badge 16): The Iron Pit, the meditation shelf above the top tier (Rock Climb). hidden item. *(planned: map not built)*
- **Heracronite** (Mega Stone, from Badge 16): Gossamer Wood, the old sap tree. hidden item.
- **Lopunnite** (Mega Stone, from Badge 16): Pell Playhouse, the Grand Stage: Dorian's encore. quest EL_ENCORE.
- **Kangaskhanite** (Mega Stone, from Badge 16): Frostflat Causeway: the Causeway Matriarch. **boss** IS_CAUSEWAY_MATRIARCH.
- **Normalium Z** (Z-crystal, from Badge 16): Pell Playhouse: Dorian's encore, the Pageant's "prop jewel". quest EL_ENCORE (with the Lopunnite).
- **Snorlium Z** (Z-crystal, from Badge 16): Mothwell, the hay barn with a Snorlax-sized dent. item. *(planned: map not built)*

### Gym 17 — the Storybook Gym (Celestine Aubade) *(design only)*

- **Puzzle (10/10, about 40 minutes): "she cannot lie, but she can phrase."** Everyone in the storybook is truth-bound; every statement is literally true, and the puzzles are about what the statements *don't* say.
    - **450 Prologue Page:** the sign says at least one door leads on; the left door's plaque says the right door leads on. If the plaque were false the sign would be false too, so **take the right door**.
    - **451 The Red Path** (stepping off the path calls the wolf): **right, right, then the stone that isn't painted.** "The left way is shorter" is true, and it ends at the wolf's den.
    - **452 Midnight Ballroom:** reach a stair within 40 steps (60 on Casual) past six looping dancers (touching one costs 3 steps). Only the **silver (west) stair** leads on, though nobody has ever been seen leaving by it; the intended route is 32 steps. *(To be verified by the builder.)*
    - **453 The Eight Princesses:** beat the eight princess trainers (one Eeveelution each) in any order; their eight true statements locate the Sylveon key in the **Glaceon alcove** (cold, lit, east).
- **Badge:** Badge 17. **TM21 Dazzling Gleam.** **Level cap after: 85.**
- **Mastery (optional):** the Ninth Door (455): ask the Courtier "Which door would the Knight tell me is the right one?" Reward: Magical Seed ×2, Fairy Feather and a page of the Hymn in Celestine's hand.
- **Gym trainers:** 8 princesses, a Lady and a Beauty, Lv 76–79. *(Not in PBS yet.)*

---

## Chapter 19 — "The Last Gate" *(this part needs an update)*

*The Truce Road: the Gloamwood (860, `:FAIRY_TALE`), the Thornwar Marches (861) with Thornwatch (870), the Wyrmspine (872) to Wyrmrest (460–475, Ashkaar), the Wyrmscar Rift (864 `:CAVE` / 865 `:DRAGONS_DEN`). The war theatre on Ossaria's western dunes (**built**): the Rimed Sands (920), the Ashkaar Siege Camp (924) and its Command Pavilion (928), the Steamline (925), the Glass Dunes (926), the Observers' Mesa (929) and the bone-carters' camp (930). Then the Rainbow Scar (868) and the Pilgrim Road: Dominar's Toll (892), the Pilgrim Pass (880), Pilgrim's Rest (890), the Coronation Road (893), the Sovereign's Ascent (884–886) or the Glassfall Scar (888). Gym 18.*

### Key events

- **Sigrun's trial and oath.** She won't let you challenge her until you walk the Wyrmscar Rift to the Draco Plate with her and say aloud what you mean to do at the Festival (⚑ `:ch19_oath`). On the walk, her confession: "He told me I'd never survive the Crown, and I was relieved. ... For two years I knew, and I let it happen, because it meant it wasn't me."
- **The Battle of the Glass Dunes** (WAR-1, ⚑ `:war_climax`): Kyogre drags a flood-sea across the desert, Reshiram wakes in the Dominar's hand, and their beams meet over the flooded dunes.

### Order of events

1. **The Gloamwood**, **the Thornwar Marches** and **the Wyrmspine** to Wyrmrest. The Dominar is at the front; he has ordered the pass closed to everything Zenith-tainted (your Fellowship, your badge case). **Sigrun Ashfall** keeps it open anyway, standing on the gate with her Salamence: "*I* do the weighing, Father. Not you."
2. **Sigrun's trial** in the Wyrmscar Rift, and her confession (above).
3. ⚑ **`:ch19_oath`** at the brazier over the Draco Plate (an authored PC line): *"I'm going to give them back."* (Return) / *"I'm going to keep them safe. Whatever it costs me."* (Keep) / *"I don't know yet. I'm going to find out with my eyes open."* (Open) / *(only at Resonance ≤ −2)* *"I'm going to end it. All of it."* ☠ **`GO_LIARS_PYRE` "Liar's Pyre"**: the last option, "Whatever you want to hear." The white fire turns red, Sigrun tells you to take it back, a WARNING; *Take it back* returns you to the oath, *I said what I said.* burns. Comedy scene "Weighed" (the night before the oath; the only joke in the chapter).
4. **To the front:** word comes that Kyogre has risen and the Dominar has carried the Light Stone to the dunes. Sigrun flies you there overnight and sets you down at dawn on the Dry Tide by the bone-carters' camp (930).
5. **The lines** (the side you didn't choose; both, by way of the Steamline, if you stand between): Isenmar's trench-lines on **the Rimed Sands** (920) or the Siege Camp's earthworks (**924**), and **the Steamline** (925).
6. ⚑ **`:war_climax`** (MAJOR) on **the Glass Dunes** (926): *stand between* (switch 607) / *back Ashkaar* (605) / *back Isenmar* (606).
7. **Partner battle** on the crest of the Glass Dunes (by your choice; see Key battles).
8. **The legend:** you fight whichever legendary is about to fire on the other army: **Reshiram** by default, **Kyogre** if you back Ashkaar. Then the cutscene **WAR-1 "The Beam Clash on the Glass Dunes"**. If `:war_legend` was *neither*, no legend comes (the clash is between the Wardens' aces) and Reshiram's fight happens at Wyrmrest after the truce, as below.
9. **The outcome:** `WAR_STOPPED` (stood between with War Trust ≥ 4: the beams part over you) / `WAR_BOTH_BROKEN` (stood between without that trust: both front lines are glassed, both kingdoms lose a Festival seat) / `WAR_ASHKAAR_WON` or `WAR_ISENMAR_WON` (the loser forfeits a seat). Meridian observers on **the Observers' Mesa** (929) pack up before the steam clears; Larch by radio: "That wasn't a battle to them. That was a *reading*." The Glass Dunes stay glass: Ossaria's newest necropolis.
10. ⚑ **`:war_terms`** (only if one side won), at the armistice table in Skaldfast's great hall with Kassan uninvited at the end of it: *mercy* / *reparations* / *occupation* (occupation poisons the Good ending).
11. *Optional:* **the Dominar's petition** in the Command Pavilion (928; lies are a capital crime, the oath-brazier is lit). ⚑ **`:ch19_dominar`**: he flies *for* Crownhaven (`DOMINAR_SWAYED`) if you sent the Light Stone to Wyrmrest in Ch8 **and** bring proof (the Arbiter Blueprints or the Larch Papers), or if Sigrun's Bond is ≥ 4 and she speaks for you. Not possible if Isenmar won without mercy terms.
12. **Reshiram** (when the fight happens at Wyrmrest): any true oath wakes the Light Stone in the Rift-shrine (or a Hearthguild runner brings it). Its fire is the truth of your oath: Return and Open lean Harmony, Keep is neutral, Ruin makes the fight savage. It bows to **Sigrun**, not to you, and flies to Crownhaven ahead of you.
13. **Gym 18, the Weighing Hall:** Sigrun at her absolute best ("If you can't beat me, you can't survive him."). The **18th badge**, **TM59 Dragon Pulse**, and the badge case sings all eighteen tones together. With the telemetry intact a Meridian airship turns toward Crownhaven within the minute; sabotaged, Larch on the radio: "He bought it. God help us, he bought it."
14. **The Rainbow Scar** (868, `:RAINBOW`; all eighteen Imprints bleeding together into light) and the Pilgrim Road. At high Accord Standing or with the Royal Writ the Wardguard escort takes you up the **Sovereign's Ascent**; otherwise Edda's smugglers take you through **the Glassfall Scar** (888), among the forty Fixed of AF 290, to the place where you stood at five.

### Areas

| Map (ID) | Field | Built? | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|---|
| The Gloamwood (860) | Fairy Tale (`:FAIRY_TALE`) | no | Grass: Florges 76–80, Whimsicott 76–80, Gardevoir 76–80, Hatterene 76–80, Grimmsnarl 76–80, Alcremie 76–80, Shiinotic 76–80, Amoonguss 76–80, Breloom 76–80, Trevenant 76–80, Leavanny 76–80, Ribombee 76–80, Klefki 76–80, Comfey 76–80, Togekiss 76–80, Gallade 76–80, Vespiquen 76–80, Mimikyu 76–80 |
| The Thornwar Marches (861) | Mountain (`:MOUNTAIN`) | no | Grass: Flygon 77–82, Fraxure 77–82, Talonflame 77–82, Dragonair 77–82, Shelgon 77–82, Gabite 77–82, Hakamo-o 77–82, Scovillain 77–82, Leavanny 77–82, Centiskorch 77–82, Noivern 77–82, Drampa 77–82, Druddigon 77–82, Cyclizar 77–82, Volcarona 77–82, Flapple 77–82, Appletun 77–82 |
| Thornwatch (870) | Mountain (`:MOUNTAIN`) | no | _no wild table yet_ |
| The Wyrmspine (872) | Dragon's Den (`:DRAGONS_DEN`) | no | _no wild table yet_ |
| Wyrmrest (460) | Cinderglass (`:ASHEN_WASTE`) | no | _no wild table yet_ |
| Wyrmscar Rift (864) | Cave (`:CAVE`) | no | Cave: Fraxure 77–83, Gabite 77–83, Druddigon 77–83, Shelgon 77–83, Zweilous 77–83, Hakamo-o 77–83, Dragonair 77–83, Sliggoo 77–83, Drakloak 77–83, Turtonator 77–83, Duraludon 77–83, Noivern 77–83, Camerupt 77–83, Dracozolt 77–83, Dracovish 77–83, Garchomp 78–83, Dragonite 78–83, Flygon 77–83 |
| Wyrmscar Depths (865) | Dragon's Den (`:DRAGONS_DEN`) | no | Cave: Fraxure 79–83, Gabite 79–83, Shelgon 79–83, Dragonair 79–83, Haxorus 79–83, Zweilous 79–83, Hakamo-o 79–83, Sliggoo 79–83, Drakloak 79–83, Duraludon 79–83, Garchomp 79–83, Salamence 79–83, Dragonite 79–83, Hydreigon 79–83, Kommo-o 79–83, Goodra 79–83, Dragapult 79–83, Flygon 79–83 |
| The Bone-Carters' Camp (930) | Desert (`:DESERT`) | yes | _no wild table yet_ |
| The Rimed Sands (920) | Desert (`:DESERT`) | yes | _no wild table yet_ |
| Ashkaar Siege Camp (924) | Cinderglass (`:ASHEN_WASTE`) | yes | _no wild table yet_ |
| The Steamline (925) | The Bleed (`:BLEED`) | yes | _no wild table yet_ |
| The Glass Dunes (926) | Desert (`:DESERT`) | yes | _no wild table yet_ |
| Ashkaar Siege Camp - Command Pavilion (928) | none | yes | _no wild table yet_ |
| The Observers' Mesa (929) | Desert (`:DESERT`) | yes | _no wild table yet_ |
| The Rainbow Scar (868) | Rainbow (`:RAINBOW`) | no | Grass: Sylveon 79–83, Clefable 79–83, Florges 79–83, Togekiss 79–83, Aromatisse 79–83, Slurpuff 79–83, Alcremie 79–83, Gardevoir 79–83, Azumarill 79–83, Wigglytuff 79–83, Granbull 79–83, Mr. Mime 79–83, Ribombee 79–83, Comfey 79–83, Mimikyu 79–83, Hatterene 79–83, Dedenne 79–83 |
| Dominar's Toll (892) | Mountain (`:MOUNTAIN`) | no | _no wild table yet_ |
| The Pilgrim Pass (880) | Mountain (`:MOUNTAIN`) | no | Grass: Ursaring 80–85, Braviary 80–85, Mandibuzz 80–85, Staraptor 80–85, Honchkrow 80–85, Rhydon 80–85, Aggron 80–85, Zoroark 80–85, Donphan 80–85, Hippowdon 80–85, Gogoat 80–85, Steelix 80–85, Piloswine 80–85, Lucario 80–85, Gliscor 80–85, Tyranitar 80–85, Garchomp 80–85, Metagross 80–85, Dragonite 80–85 |
| Pilgrim's Rest (890) | Mountain (`:MOUNTAIN`) | no | _no wild table yet_ |
| The Coronation Road (893) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Sovereign's Ascent 1F (884) | Cave (`:CAVE`) | no | Cave: Excadrill 81–86, Steelix 81–86, Gigalith 81–86, Hariyama 81–86, Lucario 81–86, Aggron 81–86, Noivern 81–86, Duraludon 81–86, Claydol 81–86, Bronzong 81–86, Lycanroc 81–86, Crobat 81–86, Rhydon 81–86, Conkeldurr 81–86, Machamp 81–86, Tyranitar 81–86, Metagross 81–86, Garchomp 81–86 |
| Sovereign's Ascent 2F (885) | Cave (`:CAVE`) | no | Cave: Rhyperior 82–87, Mamoswine 82–87, Golem 82–87, Machamp 82–87, Conkeldurr 82–87, Gigalith 82–87, Tyranitar 82–87, Metagross 82–87, Garchomp 82–87, Steelix 82–87, Excadrill 82–87, Crobat 82–87, Aggron 82–87, Lucario 82–87, Salamence 82–87, Dragonite 82–87, Hydreigon 82–87, Kommo-o 82–87 |
| Sovereign's Ascent Summit (886) | Mountain (`:MOUNTAIN`) | no | Grass: Braviary 84–88, Staraptor 84–88, Corviknight 84–88, Talonflame 84–88, Skarmory 84–88, Altaria 84–88, Dragonite 84–88, Salamence 84–88, Noivern 84–88, Aerodactyl 84–88, Honchkrow 84–88, Mandibuzz 84–88, Pidgeot 84–88, Togekiss 84–88, Xatu 84–88, Archeops 84–88 |
| The Glassfall Scar (888) | The Bleed (`:BLEED`) | no | Grass: Kingdra 84–88, Slaking 84–88, Milotic 84–88, Magnezone 84–88, Electivire 84–88, Magmortar 84–88, Rhyperior 84–88, Tangrowth 84–88, Togekiss 84–88, Yanmega 84–88, Gliscor 84–88, Mamoswine 84–88, Porygon-Z 84–88, Rotom 84–88, Gallade 84–88, Froslass 84–88, Probopass 84–88, Dusknoir 84–88 |

**The war theatre (built maps):** items, and the soldiers who stand on them.

**The Rimed Sands (920)**

- **Items:** Never-Melt Ice (51,9) · Full Restore (5,28)
- **Hidden items:** Stardust (rimed dune, 26,30)

**The Ashkaar Siege Camp (924)**

- **Items:** Charcoal (52,36) · Hyper Potion (3,36)
- **Hidden items:** Stardust (dune, 30,5)

**The Steamline (925)**

- **Items:** Ice Stone (2,24) · Fire Stone (60,28)
- **Hidden items:** Stardust (the glass, 33,3)

**The Glass Dunes (926)**

- **Items:** Full Restore (22,35) · Hyper Potion (55,18) · Max Revive (58,46)
- **Hidden items:** Stardust (dunes, 2,43) · Big Nugget (the crest, 38,4) · Never-Melt Ice (behind the wave, 7,14)

**The Observers' Mesa (929)**

- **Items:** Rare Candy (30,20)
- **Hidden items:** Stardust (mesa, 5,20)

**The Bone-Carters' Camp (930)**

- **Items:** Full Restore (40,28)
- **Hidden items:** Stardust (dune, 6,5)

**The Command Pavilion (928):** no items; the Dominar, Anja's cage (the `:war_prisoner` scene of Ch15–16), the map table and the oath-brazier.

**Soldiers** (Standard; Hard +1 level; Casual is about 4–5 levels lower with one Pokémon fewer). The last three lines are the Glass Dunes partner battle's three variants.

- **Isenmar Soldier**: Mamoswine 79, Seismitoad 80 *(map 920)*
- **Isenmar Soldier**: Pelipper 79, Ludicolo 80 *(map 920)*
- **Isenmar Officer Captain**: Politoed 82, Ludicolo 83, Mamoswine 83, Lapras 84 *(map 920)*
- **Ashkaar Soldier**: Magcargo 79, Druddigon 80 *(map 924)*
- **Ashkaar Soldier**: Ninetales 79, Flygon 80 *(map 924)*
- **Ashkaar Officer Captain**: Torkoal 82, Coalossal 82, Arcanine 83, Garchomp 84 *(map 924)*
- **Isenmar Soldier**: Walrein 80, Gastrodon 81 *(map 925)*
- **Ashkaar Soldier**: Camerupt 80, Tyrantrum 81 *(map 925)*
- **Ashkaar Soldier**: Talonflame 80, Turtonator 81 *(map 926)*
- **Isenmar Soldier**: Politoed 80, Kingdra 81 *(map 926)*
- **Isenmar Officer Captain** + **Ashkaar Officer Captain** (double): Pelipper 82, Kingdra 83, Lapras 83, Arctovish 84 / Torkoal 82, Coalossal 83, Arcanine 83, Garchomp 84 *(map 926)*
- **Isenmar Officer Captain** + **Isenmar Soldier** (double): Pelipper 82, Kingdra 83, Lapras 83, Arctovish 84 / Mamoswine 81, Seismitoad 82 *(map 926)*
- **Ashkaar Officer Captain** + **Ashkaar Soldier** (double): Torkoal 82, Coalossal 83, Arcanine 83, Garchomp 84 / Charizard 81, Haxorus 82 *(map 926)*

### Key battles

**Partner battle on the Glass Dunes** (double; your partner by `:war_climax`):

- *Stand between* (S607): you + **Sigrun** vs an Isenmar Captain and an Ashkaar Captain ("Both captains are coming. Back to back.").
- *Back Ashkaar* (S605): you + **Sigrun** vs an Isenmar Captain and Soldier ("The Isenmar line breaks here or nowhere.").
- *Back Isenmar* (S606): you + **Marisol** vs an Ashkaar Captain and Soldier ("Stand on my left; the sea's on my right.").
- Partners: Sigrun Flygon 83 @Soft Sand, Dragonite 84 @Lum Berry, Salamence 85 @Sitrus Berry; Marisol Pelipper 83 @Damp Rock, Lanturn 84 @Sitrus Berry, Gyarados 85 @Sitrus Berry.

**Boss — Reshiram** (`RESHIRAM_GLASS_DUNES`, Prismfall Bosses; map 926 on its default Desert field)

- Lv 85 Calm; bars Casual 2 / Standard 3 / Hard 3. Bar 1: Flamethrower, Dragon Pulse, Earth Power, Extrasensory.
- **Break 1:** Kyogre's flood-sea pours in (`:WATER_SURFACE` over the dunes, rain) and it learns **Blue Flare**, which glasses the flood in one (`:GLASS_DUNES`). **Break 2:** Fusion Flare, Sp. Def +1.
- **Last bar:** it **turns back** (result `:turned_back`): no faint, no catch.
- *Tip:* Ground, Rock and Dragon. On the flood-sea (Water Surface) every Fire move is hissed down to ×0.5 against grounded Pokémon, and Ground moves sink without hitting, but one Blue Flare turns the flood to glass, where Fire is ×1.2: switch to Water-resistant, Fire-resistant Pokémon once it learns Blue Flare.

**Boss — Kyogre** (`KYOGRE_GLASS_DUNES`, if you back Ashkaar)

- Lv 85 Calm, Drizzle (the dunes bloom); Surf, Ice Beam, Thunder, Aqua Ring; bars Casual 2 / Standard 3 / Hard 3.
- **Break 1:** the flood-sea (`:WATER_SURFACE` over the dunes: Water ×1.5, Ground moves fail); the rain passes (so rain and flood don't stack); Origin Pulse and Calm Mind. **Break 2:** Def and Sp. Def +1 (Hard: Sp. Atk +1 too). No Primal Reversion in this fight.
- **Last bar:** it turns back (`:turned_back`).
- *Tip:* Electric (×1.3 against grounded targets in the flood) and Grass; Blue Flare or Fusion Flare (or two other searing moves) fuse the flood into the Glass Dunes.

**Boss — Reshiram at Wyrmrest** (`:DRAGONS_DEN`; only when `:war_legend` is *neither*) *(planned; only the Glass Dunes version is registered).*

**Gym 18 — Warden Sigrun Ashfall** (Dragon, `:DRAGONS_DEN`, single battle, cap 85)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Flygon | 83 | Soft Sand | Levitate | Earthquake, Dragon Claw, U-turn, Stone Edge |
| Kommo-o | 83 | Sitrus Berry | Bulletproof | Clanging Scales, Aura Sphere, Flash Cannon, Flamethrower |
| Dragonite | 84 | Lum Berry | Inner Focus | Roost, Dragon Claw, Extreme Speed, Fire Punch |
| Haxorus | 84 | Lum Berry | Mold Breaker | Protect, Dragon Claw, Earthquake, Poison Jab |
| Dragapult | 84 | Dragon Fang | Clear Body | Dragon Darts, Draco Meteor, Flamethrower, U-turn |
| Salamence "Dreamwing" | 85 | Salamencite | Intimidate | Dragon Dance, Double-Edge, Earthquake, Dragon Claw |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Flygon 84 @Choice Scarf, Kommo-o 84 @Throat Spray, Dragonite 85 @Lum Berry, Haxorus 85 @Lum Berry, Dragapult 85 @Life Orb, Salamence 85 @Salamencite
- **Casual:** Flygon 77 @Soft Sand, Kommo-o 77 @Sitrus Berry, Haxorus 78 @Sitrus Berry, Dragapult 78 @Sitrus Berry, Salamence 79 @Salamencite

*Field note:* "the den's heat rises each turn, and the dragons grow stronger the longer you hesitate." Dragon ×1.5, Fire ×1.3, Water and Ice ×0.7; Dragon types take ×0.83 (lair armour); nothing can be frozen. Four Dragon attacks wake **Wyrmfire** (Dragon ×2, Fire ×1.5, Water and Ice ×0.5); three Water or Ice attacks cool it to a Cave; three Fairy attacks tame it into a **Fairy Tale**. **Mega Salamence "Dreamwing"**. *Tip:* Fairy is the plan twice over: it hits her whole team and three Fairy moves take the den away from her.

### Side quests

- **The Memory Kata** (`NA_MEMORY_KATA`, The Gutter Book; wired (playable)). Six-Fingers Ottoline, the Last Rung, Ironreach (260). Unlock: Badges ≥ 17. CHALK: PAWN SHELF, TOP ROW. A WARDGUARD STONE. THE OWNER WANTS IT GONE TO SOMEONE WHO'LL USE IT. Reward: Lucarionite, Fightinium Z; +4 pts.
- **Dragonsworn** (`AS_DRAGONSWORN`, The Trial by Flames; designed (not wired yet)). Legate Varra Kosk, the Wyrmrest proving ground (460). Unlock: Badges ≥ 17. The highest brand in Ashkaar. Stand in the Dragon's Den and fight the Legate's own dragon while the legions watch. Reward: Life Orb; +5 pts.

**Event Pokémon:**

_None this chapter._

**Mega Stones and Z-crystals:**

- **Steelixite** (Mega Stone, from Badge 17): Wyrmscar Rift, an iron-snake's shed skin in the rift wall. hidden item. *(planned: map not built)*
- **Blazikenite** (Mega Stone, from Badge 17): Thornwatch, the war-brazier on the gate tower. hidden item. *(planned: map not built)*
- **Lucarionite** (Mega Stone, from Badge 17): The Last Rung, Ironreach: the Memory Kata (Gutter Book rank 2). quest NA_MEMORY_KATA. *(planned: map not built)*
- **Fightinium Z** (Z-crystal, from Badge 17): The Last Rung, Ironreach: in Kaito's unit's armband. quest NA_MEMORY_KATA (with the Lucarionite). *(planned: map not built)*

### Gym 18 — the Weighing Hall (Sigrun Ashfall) *(design only)*

- **Puzzle (10/10, about 45 minutes): "nothing passes unweighed."** Scales lower bridges when balanced; statues turn on chains, and each chain drags its two neighbours; the **magma tide** rises and falls every 10 steps, and crust paths exist only at low tide.
    - **470 Gate:** push both hoard piles (2 and 3) onto the pan that needs 5.
    - **471 Wyrm's Spine** (recall): Rock Smash, one Strength push, Rock Climb and Waterfall, timing the tide (a brazier flares at steps 7, 8, 9); two dragon-tamer battles.
    - **472 Statue Court:** follow the chains, not the compass. **9 turns: S1 ×2, S3 ×2, S4 ×2, S5 ×3** (S2 needs no turn of its own).
    - **473 Hoard Scales** (A needs 9, B needs 10; piles 1, 2, 3, 5, 8): the 8 can only reach B, so **A = 1 + 3 + 5, B = 2 + 8**. Push the 2 and the 8 to B over two low tides (the 8 needs both windows), then ferry 1, 3 and 5 to A across the short crust.
- **Badge:** Badge 18. **TM59 Dragon Pulse.** **Level cap after: 90** (the Festival cap).
- **Mastery (optional):** the Weighing of the Heir (475): push the 3-pile onto the great pan and stand on it yourself (the scale reads you as 5), with the three chained statues facing the pan, all within one low tide. Reward: Elemental Seed ×2 and Dragon Fang ("It weighed you and let you pass. It never let me.").
- **Gym trainers:** 6 (Cool Trainer ×4, Ace Trainer ×2), Lv 81–84. *(Not in PBS yet.)*

---

## Chapter 20 — "The Festival of Champions" *(this part needs an update)*

*Crownhaven (480–499) in its caldera: Lower Crownhaven and its Market Ring and Pilgrims' Quarter, the Eighteen Gates, Upper Crownhaven's Basilica Close, the Basilica of First Light and its crypts, the Accord Palace (Court of Wardens, Throne Room, Gallery of Plates), the Glassfall Memorial Garden (489), the Festival Grounds' Court of Eight Pavilions (499), the Concordance Spire (493/494/498, a teaser), and the Temple-Arena of the Blessing, the Meridian Prism Arena (490/491/495, `:PRISM_ARENA`). Design only. Festival week, Days 0–6. Caps: R16 90, QF 92, SF 94.*

### Key events

- **The opening ceremony.** Eighteen Wardens carry their Plates down the Sovereign's Stair into the Concordance Ring; Valen performs the Tuning with his crystal arm bare; and your shard sees **Arceus**: *"...Little light. You have carried me far."*
- **Valen's audience** (⚑ `:ch20_audience`): "I chose a country over a woman's name. I'd do it again. I hate that I'd do it again." Then the Night of Masques and **K8**.

### How the Festival works

- **Sixteen stand in the arena:** you and fifteen **kingdom delegates**, two per kingdom and the Sovereign; every possible opponent is someone you have met at least twice. A kingdom that lost the war (or both, if the clash broke both armies) forfeits its second seat, and the Accord lends it to a seatless Warden (Dorian first, then Tamsin, Rook, Odessa, Ilsa, Nyx, Corvin).

| Kingdom | Seat A | Seat B (what decides it) |
|---|---|---|
| Elowen | Juno | Celestine (Juno gives *her* seat to "the Gardener" if you earned it) |
| Antumbra | Ysolde | Kestrel if Gravenmoor names him (Redeemed, and the ring given or Ysolde's Bond ≥ 4), else Ilsa |
| Zenith | Rook if he held the footage and is still Meridian's face, else Odessa | Kestrel under Meridian's sunburst if Gravenmoor didn't claim him; else Magnus unless exposed; else Odessa or Rook |
| Nadir | Kaito | Nyx, or Corvin if you freed him and refused Nyx's bargain |
| Ossaria | Sahar | Bastian, unless the raid came in on your beacon (telemetry left) |
| Isenmar | Marisol (or Anja) | Anja, or forfeit (the war) |
| Ashkaar | Sigrun | Brann, or forfeit (the war) |
| The Accord | Valen | — |

- **Your opponent at each stage** is the first matching name (the last line is the fallback). The bowl is honest; the Accord's customs (the Right of Grievance, yielded invitations) bend it on screen.

| Stage (cap) | Opponent | When |
|---|---|---|
| **R16** (90) | Marisol, by Right of Grievance | she holds a seat, Teo died, her Bond ≤ 2 |
| | Anja | she holds a seat and you exposed her in Ch11 |
| | Rowan, "the Gardener" | Rowan lived, you pleaded mercy, Hollow Standing ≥ 4 |
| | **Juno (J4)** | fallback |
| **QF** (92) | Archseer Dask | Ruin Route |
| | Sigrun | Resonance ≤ −3, or you helped Isenmar break her father's legions |
| | Kaito | your oath was Keep |
| | Ysolde | Kestrel has fallen |
| | Odessa | she holds a seat, five close Bonds, Harmony-leaning |
| | **Celestine** | fallback |
| **SF** (94) | Kestrel (Fallen, K9) | `KESTREL_FALLEN` |
| | **Kestrel (Redeemed, K8)** | fallback |
| **Final** (96, Day 7) | Valen, the Last Tuning / Brann | Ruin Route / Valen collapsed |
| | **Valen** | fallback |

- **Your colours** (⚑ `:ch20_colors`, Day 0): Queen Maelis, the Zenith Council and Nyx each offer theirs; Larch offers none (the old clause for "the Unsworn").
- Matches between other entrants resolve by rule, and you can watch the notable ones as highlight cutscenes (e.g. Kestrel beats Kaito: "That isn't him fighting.").

### Order of events

1. **Day 0, arrival:** white stone and bells; **Tamsin's eighteen banners** in Upper Crownhaven, hanging **white** (that Warden would let go of their Plate) or **grey** (won't) by Day 1: the Consent count, made visible. Meridian runs security; the Lantern Hollow are disguised as Choir porters; the kings are in the observers' gallery; **Envoy Delphine Okoro** of the Concert is deciding on Severance. Dask refuses to reopen the Veil Gate: "I won't open a door in a wall that's falling down." In the Glassfall Memorial Garden you meet **Carol**, the Octave's Crownhaven singer. **The Draw** at the Basilica steps.
2. **Day 1, the opening ceremony** (above), in gym order to the Choir's counting rhyme (Rook's cracked Zap Plate in a cradle, or carried by a Meridian officer if he was fired; Corvin's by a porter unless freed; Magnus under guard if exposed; Bastian leaning on Pip). The whole arena sees Valen's crystal arm. You collapse in the stands; Ilsa takes off her earmuffs and flinches. **Rook's leak** if he held the footage (`:ch16_rook` = hold): Kroll with a Meridian keycard on the arena's own screens; Voss doesn't blink.
3. **Day 2, Round of 16** ("someone from your past"; see the draw). After the match, **the garden court**: if Rowan lives, Juno and Rowan on the same bench; Teo, if he lived: *"I could hear everything while it had me."* Rowan cries, and Juno takes his good hand.
4. **Day 3, exhibitions and the Festival Grounds:** the **Eevee Octave** gauntlet (once all eight singers are helped), the **Pageant Bout** (Dorian and Rook, "a duet for the cameras"), **Juno's Garden Match** (if she wasn't your R16), the **Ebb Guild match** with Marisol (Teo saved and close). The Concordance Spire teaser, street food from every kingdom, Dorian rehearsing in secret with Celestine.
5. ⚑ **`:ch20_envoy`**: *proof* needs two of three, the **Larch Papers**, the **Arbiter Blueprints**, and testimony that the Fixed still dream (Teo's, or Corvin's Quiet Ward records): Okoro recommends against Severance (`ENVOY_PERSUADED`). A *plea* alone: she drafts Severance "with regret".
6. **Day 4, Quarterfinal** ("the honest view"). Default: **Celestine** confirms the Return as an oath: *"Give them back. I've waited forty years to say that to someone who could."*
7. **Day 5:** Corvin, after treating Valen: "He's holding the Plates quiet *right now*, with his body." **The Night of Masques:** Dorian stages Ansel Crewe's banned play *The Gilded King* for the first time in 248 years, Celestine voices Maren's lament, the Wardguard won't push past Kaito, and when the King says *"If heaven will not kneel, we'll build a chain"* every head turns to the Meridian box. Voss stands and applauds, alone: "Bravo. They finally cast the king correctly." Comedy scene "The Good Tea" (before the audience).
8. ⚑ **`:ch20_calla`** (only if someone inside is already moving: Rook holding the footage, or `MAGNUS_KEPT_FAITH`): Calla Wren, shaking in her lanyard ("I scanned you on the dock."). *Shelter her* on Edda's boat (one crack in the Engine; she lives) / *send her back* for the full schematics (two cracks; Kroll finds her in the Spire stairwell) / *turn her away*.
9. **Valen's audience** in the Sovereign's Sanctum. ⚑ **`:ch20_audience`** (authored PC line): *"There's another door. The Hymn. We give them back."* (Return; answer with the Hymn if you hold it complete: "...Maren wrote that. I thought it was a poem.") / *"Then I'll wear it. Somebody has to."* (Keep) / *"You don't get to decide that for me. Nobody does."* (Refuse; with a cold Bond, no Little Owl and live telemetry this sets `VALEN_COLLAPSED`). ☠ **`GO_EARLY_CROWN` "Early Crown"**: accept his desperate offer to crown you tonight (Ilsa warned you: "Don't let him hand you anything tonight.").
10. **Little Owl** (`:sq_little_owl`, Ilsa's quest culmination): if you carried her messages through Acts III–V, she comes to the Sanctum: "Then save the country, Father. Don't make a child pay for it." "...Little owl." (`ILSA_RECONCILED`.)
11. **Morwen's Echo** (exhibition: Kestrel and Ysolde reconciled and the K6 line was Resolve): after midnight Ysolde lights the Cathedral's lantern in a Crownhaven chapel, and Morwen fights you once, gently, "to see what I bought".
12. **Interlude V, "The Last Night"** (play as **Valen**): three letters (to Ilsa, to Morwen's son, to "whoever wears it next"), and a question to a single Zygarde Cell on the sill: "Order, not justice. I chose order. Was I wrong?"
13. **Day 6, Semifinal: K8.** *Redeemed* (fallback): at the first field cycle he tears the Gauntlet off ("If I beat you, I beat *you*."); with Morwen's Ring his Scizor Mega Evolves ("Mum. Just this once. Answer me."). *Fallen:* he keeps the Gauntlet on, it burns his hand, and Voss's men carry him off. Afterwards Ysolde gives him **Morwen's sealed letter** on the arena floor (*"I didn't fail. I chose."*). Other semifinal: Valen beats Sigrun to protect her.

### Areas *(design only; maps not built)*

| Map (ID) | Field | Built? | Wild Pokémon (from `pbs/encounters.txt`) |
|---|---|---|---|
| Lower Crownhaven (480) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Lower Crownhaven - Market Ring (496) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Lower Crownhaven - Pilgrims' Quarter (497) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Crownhaven - The Eighteen Gates (482) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Upper Crownhaven - Basilica Close (483) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Basilica of First Light (484) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | no | _no wild table yet_ |
| Basilica Crypts (485) | Hollow Cathedral (`:HOLLOW_CATHEDRAL`) | no | _no wild table yet_ |
| Accord Palace - Court of Wardens (486) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Accord Palace - Sovereign's Throne Room (487) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Accord Palace - Gallery of Plates (488) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Glassfall Memorial Garden (489) | Flower Garden (`:FLOWER_GARDEN`) | no | _no wild table yet_ |
| Festival Grounds - Court of Eight Pavilions (499) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Concordance Spire - Lobby (Battle Tower) (493) | none | no | _no wild table yet_ |
| Concordance Spire - Arena (494) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Concordance Spire - Exterior (498) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Temple-Arena of the Blessing - Processional Plaza (495) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Temple-Arena of the Blessing - Hall of Eighteen Doors (490) | Grand Stage (`:GRAND_STAGE`) | no | _no wild table yet_ |
| Temple-Arena of the Blessing - Altar Stage (491) | Prism Arena (`:PRISM_ARENA`) | no | _no wild table yet_ |

### Key battles

**R16 fallback — J4, Juno** (`:PRISM_ARENA`; with **Ogerpon** in her party if `OGERPON_TRUSTED`)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Florges "Everbloom" | 86 | Leftovers | Flower Veil | Moonblast, Giga Drain, Wish, Synthesis |
| Whimsicott | 87 | Leftovers | Prankster | Leech Seed, Energy Ball, Moonblast, Tailwind |
| Lilligant | 87 | Magical Seed | Own Tempo | Petal Dance, Giga Drain, Sleep Powder, Quiver Dance |
| Gardevoir "Veil" | 88 | Gardevoirite | Trace | Hyper Voice, Psychic, Mystical Fire, Calm Mind |
| **Starter**† | 89 | Sitrus Berry | (slot 0) | (regenerated for the swapped species) |
| Tsareena "Sweetpea" | 90 | Life Orb | Queenly Majesty | Power Whip, High Jump Kick, Knock Off, U-turn |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Florges 87 @Leftovers, Whimsicott 88 @Leftovers, Lilligant 88 @Life Orb, Gardevoir 89 @Gardevoirite, Starter 90 @White Herb, Tsareena 90 @Choice Band
- **Casual:** Florges 79 @Leftovers, Whimsicott 80 @Leftovers, Lilligant 80 @Miracle Seed, Gardevoir 81 @Gardevoirite, Starter 82 @Sitrus Berry, Tsareena 83 @Sitrus Berry

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

*Tip:* her Gardevoir "Veil" Mega Evolves the first time she fights at the Festival ("...Oh. There you are."): Rowan's ring answers her at last.

**Other R16 draws:**

- **Marisol** (Grievance; also the Ebb Guild match): Pelipper 87 @Damp Rock, Floatzel 87 @Life Orb, Lanturn 88 @Leftovers, Araquanid 88 @Sitrus Berry, Barraskewda 89 @Choice Band, Gyarados 90 @Gyaradosite.
- **Anja** (exposed): Ninetales 86 @Light Clay, Cloyster 87 @White Herb, Glalie 88 @Glalitite, Walrein 88 @Leftovers, Avalugg 89 @Rocky Helmet, Mamoswine 90 @Life Orb.
- **Rowan, "the Gardener"** (a sun team): Sunflora 86 @Heat Rock, Leavanny 87 @Life Orb, Roserade 88 @Focus Sash, Breloom 88 @Life Orb, Shiftry 89 @Life Orb, Trevenant 90 @Sitrus Berry.

**QF fallback — Celestine** ("the wrong key")

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Tinkaton | 88 | Sitrus Berry | Mold Breaker | Fake Out, Gigaton Hammer, Play Rough, Knock Off |
| Alcremie | 89 | Magical Seed | Aroma Veil | Calm Mind, Draining Kiss, Mystical Fire, Recover |
| Mimikyu | 90 | Mimikium Z | Disguise | Play Rough, Shadow Claw, Shadow Sneak, Swords Dance |
| Azumarill | 90 | Sitrus Berry | Huge Power | Aqua Jet, Play Rough, Superpower, Belly Drum |
| Togekiss "Vigilant" | 91 | Leftovers | Serene Grace | Follow Me, Air Slash, Dazzling Gleam, Aura Sphere |
| Sylveon "Vow" | 92 | Leftovers | Pixilate | Hyper Voice, Draining Kiss, Psyshock, Calm Mind |

*Bag: Full Restore, Full Restore; IV 31.*

- **Hard:** Tinkaton 89 @Sitrus Berry, Alcremie 90 @Magical Seed, Mimikyu 91 @Mimikium Z, Azumarill 91 @Sitrus Berry, Togekiss 92 @Leftovers, Sylveon 92 @Leftovers
- **Casual:** Tinkaton 81 @Sitrus Berry, Alcremie 82 @Leftovers, Mimikyu 83 @Mimikium Z, Azumarill 83 @Sitrus Berry, Togekiss 84 @Leftovers, Sylveon 85 @Leftovers

**Other QF draws:**

- **Sigrun:** Flygon 88 @Choice Scarf, Kommo-o 89 @Throat Spray, Dragonite 90 @Lum Berry, Haxorus 90 @Lum Berry, Dragapult 91 @Life Orb, Salamence 92 @Salamencite.
- **Kaito:** Hawlucha 88 @Synthetic Seed, Machamp 89 @Sitrus Berry, Hitmontop 90 @Assault Vest, Conkeldurr 90 @Flame Orb, Lucario 91 @Lucarionite, Medicham 92 @Choice Band.
- **Ysolde:** Sableye 88 @Sablenite, Spiritomb 89 @Sitrus Berry, Dusknoir 90 @Leftovers, Cofagrigus 90 @Magical Seed, Gengar 91 @Life Orb, Chandelure 92 @Choice Specs.
- **Odessa:** Pelipper 88 @Sitrus Berry, Noivern 89 @Life Orb, Pidgeot 90 @Pidgeotite, Oricorio 90 @Elemental Seed, Kilowattrel 91 @Magnet, Corviknight 92 @Leftovers.
- **Archseer Dask** (Ruin Route; suggested field `:INVERSE`): Bronzong 88 @Light Clay, Sableye 89 @Leftovers, Espeon 90 @Life Orb, Umbreon 90 @Leftovers, Gothitelle 91 @Magical Seed, Malamar 92 @Leftovers.

**SF — K8, Kestrel (Redeemed)**

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Staraptor | 90 | Sharp Beak | Intimidate | Brave Bird, Close Combat, Double-Edge, U-turn |
| Mismagius | 91 | Life Orb | Levitate | Shadow Ball, Mystical Fire, Thunderbolt, Nasty Plot |
| Scizor | 92 | Life Orb | Technician | Bullet Punch, U-turn, Knock Off, Swords Dance |
| Hydreigon | 92 | Life Orb | Levitate | Draco Meteor, Dark Pulse, Flamethrower, Earth Power |
| **Starter**† | 93 | Sitrus Berry | (slot 0) | (regenerated for the swapped species) |
| Aegislash "Morwen" | 94 | Magical Seed | Stance Change | King's Shield, Shadow Ball, Sacred Sword, Shadow Sneak |

*Bag: Full Restore, Full Restore; IV 31.*

- **Hard:** Staraptor 91 @Choice Band, Mismagius 92 @Life Orb, Scizor 93 @Life Orb, Hydreigon 93 @Life Orb, Starter 94 @Life Orb, Aegislash 94 @Weakness Policy
- **Casual:** Mismagius 84 @Sitrus Berry, Scizor 85 @Metal Coat, Hydreigon 85 @Sitrus Berry, Starter 86 @Sitrus Berry, Aegislash 87 @Magical Seed

† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).

- **With Morwen's Ring** (given in Ch18, `:ch18_kestrel_ring` = give_now): Core adds the ring and a Scizorite at battle start, and his Scizor Mega Evolves: his only Mega. If you kept the ring, no Mega.
- **K9, Kestrel (Fallen):** Genesect 91 @Burn Drive, Mismagius 91 @Life Orb, Scizor 92 @Life Orb, Hydreigon 92 @Life Orb, Starter 93 @Life Orb, Aegislash 94 @Weakness Policy. No Mega: Genesect "Gauntlet" replaces Staraptor.
- *Tip:* the Prism Arena rests for 3 turns, then every 3 turns the Plates turn and the arena takes on the next gym field, announced a turn ahead, in a fixed order: Fire, Water, Grass, Electric, Ice, Fighting, Ground, Poison, Flying, Psychic, Bug, Rock, Ghost, Dark, Fairy, Steel, Dragon, Normal. Super-effective hits on Pokémon of the ascendant type are ×1.2.

**Exhibitions:**

- **The Pageant Bout** (2-vs-1 double): Dorian Lopunny 88 @Lopunnite, Exploud 89 @Throat Spray, Kecleon 90 @Synthetic Seed; Rook Toxtricity 88 @Throat Spray, Electivire 89 @Life Orb, Rotom 90 @Leftovers.
- **Morwen's Echo:** Spiritomb 86 @Leftovers, Dusknoir 87 @Leftovers, Jellicent 88 @Leftovers, Houndstone 88 @Life Orb, Gengar 89 @Life Orb, Chandelure 90 @Choice Specs.
- **Juno's Garden Match** uses her J4 team; **the Ebb Guild match** uses Marisol's Festival team.

### Side quests

- **The Ninth Verse** (`CR_OCTAVE_NINTH_VERSE`, The Hall of Petitions; wired (playable)). Carol of the Octave, the Glassfall Memorial Garden, Crownhaven (489). Unlock: S155 CH20_VEIL_GATE_OPEN and octave_helped >= 7. Petition, sealed in eight waxes: a singer is writing the Octave's Festival song and needs someone who has met them all. Reward: $6000, PP Up x3; +4 pts.
- **Eighteen Shrines** (`CR_EIGHTEEN_SHRINES`, The Hall of Petitions; designed (not wired yet)). the Pilgrim's Rest keeper, Pilgrim's Rest (890). Unlock: Badges ≥ 18. Eighteen roadside shrines on the Pilgrim Pass, one per Plate. Ashkaar charges a toll at six of them. Reward: Fire Stone, Water Stone, Thunder Stone, Leaf Stone, Ice Stone; +4 pts.
- **Lost Property** (`CR_LOST_PROPERTY`, The Hall of Petitions; designed (not wired yet)). the lost-property clerk, the Court of Eight Pavilions (499). Unlock: S155 CH20_VEIL_GATE_OPEN. The Festival lost-property tent has one item. Every day. It's an eel receipt. Reward: Rare Candy x2; +2 pts.
- **The Pavilion Line** (`CR_DELEGATION_DISPUTE`, The Hall of Petitions; designed (not wired yet)). Clerk-Superior Amadeus Fenwright, the Court of Eight Pavilions (499). Unlock: S155 CH20_VEIL_GATE_OPEN. Ashkaar's pavilion is four inches over the line into Isenmar's. Neither delegation will speak to the other. Both will speak to you. Reward: PP Max; +3 pts.
- **Invitations to the Masque** (`CR_MASQUE_INVITES`, The Hall of Petitions; designed (not wired yet)). the Basilica steward, the Basilica Close (483). Unlock: S156 CH20_CEREMONY_DONE. Deliver eight invitations to the Night of Masques. One recipient doesn't exist. One is dead. One is you. Reward: Rare Candy x2; +3 pts.
- **The Chancellor's Other Ledger** (`CR_HOLLIS_LEDGER`, The Hall of Petitions; designed (not wired yet)). an anonymous petition, the Accord Palace (486). Unlock: S155 CH20_VEIL_GATE_OPEN. An unsigned petition, sealed with all eighteen kingdom seals: Chancellor Hollis keeps a second ledger. Reward: $12000; +4 pts.
- **An Old Man's Errand** (`CR_VALENS_ERRAND`, The Hall of Petitions; designed (not wired yet)). Valen Corrigan, the Memorial Garden (489). Unlock: S158 CH20_AUDIENCE_DONE. Valen asks you, not as Sovereign, to fetch something from the Memorial Garden that he can't bend down to pick up any more. Reward: PP Max, VALEN+2; +4 pts.
- **The Eevee Octave gauntlet** (`design/EEVEE_OCTAVE.md`; opens in the Glassfall Memorial Garden once Carol is helped, and stays open into the post-game): nine battles back to back with **no healing**, the eight singers **in the order you helped them**, each with one Eeveelution and its type's Z-crystal on its home field, then Vesper on the Grand Stage. Reward: an **Eevee** and the **Eevium Z** (your Warden's ring wakes it).
    - Lyra (Flower Garden stage 3): Leafeon 87 @Grassium Z · Aria (Water Surface): Vaporeon 87 @Waterium Z · Cadence (Neon Grid): Jolteon 87 @Electrium Z · Sona (Mindscape): Espeon 87 @Psychium Z
    - Noct (New Moon): Umbreon 87 @Darkinium Z · Forte (Volcanic): Flareon 87 @Firium Z · Lento (Frozen Lake): Glaceon 87 @Icium Z · Carol (Fairy Tale): Sylveon 87 @Fairium Z
    - **Vesper**, Eevee "Amen" (Extreme Evoboost opens): Eevee 89 @Eevium Z.
    - Carol's own duet first (*The Ninth Verse*: tell her the seven verses in the order you helped the singers): Florges 87 @Leftovers, Sylveon 88 @Sitrus Berry.

**Event Pokémon:**

- **Eevee Lv 70 (ADAPTABILITY)**: gift, the Glassfall Memorial Garden, Crownhaven. Win the Octave's gauntlet: all eight singers in the order you helped them, then Vesper's Eevee.

**Mega Stones and Z-crystals:**

- **Audinite** (Mega Stone, from Badge 18): Corvin Mott's Infirmary, Mirefen: Wenlow (post-game). quest NA_BEDSIDE_MANNER. *(planned: map not built)*

---

## Chapter 21 — "Sovereign" *(this part needs an update)*

*Day 7 in the Prism Arena (491, `:PRISM_ARENA`). Design only. Caps: Final 96, hijack 100, Arceus 100.*

### Key events

- **The hijack.** As Valen raises the Crown over you, the Meridian Prism Arena wakes: it *is* the **Arbiter Engine**. The keystone cradle rises in a golden hand, the Concordance Ring sprouts eighteen golden locks, the Crown is torn into the cradle, and Voss descends in an Engine-harness: *"You carried my key through eighteen doors. Let me show you what it opens."*
- **Arceus**, Valen's death and the final choice (⚑ `:ch21_final`).

### Order of events

1. **The Final: Valen Corrigan** ("Come on, then. Show me there's another door."). His crystal spreads from shoulder to throat each time the field cycles. If `VALEN_COLLAPSED`, you fight his successor instead: **Sigrun** (Bond ≥ 5) or **Brann**, in tears ("He asked me to. Last thing he asked."). "Velmora has a new champion."
2. **The Coronation.** ⚑ **`:ch21_crown`**: *kneel* / *stand* / *step back* (flavour the endings may read). The eighteen Plates *scream*.
3. **The hijack** (above). The hijacker is **Voss**, or **Dr Quent** if Voss was discredited (`MAGNUS_EXPOSED` + Rook's leak + the Night of Masques), or Aurelius on the Ruin Route.
4. **His hand** (Larch warned you that morning: "Don't let him make you a part."). ⚑ **`:ch21_hand`** with `VOSS_ACCEPTED`: *take* it (**Concord Dawn** begins here; Arceus is never fought) / *refuse* ("You promised."). Without it, ☠ **`GO_HIS_HAND` "His Hand"**: take his hand.
5. **The allies move** (one line each, only if earned: Larch's eleven lamps): Rook cuts Lumen's grid (`ROOK_CUTS_GRID`); Nyx blacks out Meridian's comms (surgical with her bargain); Magnus disables the governor (`MAGNUS_KEPT_FAITH`); Marchetti stands the Directorate down (`MARCHETTI_TURNED`); Larch reads the miscalibration (`TELEMETRY_SABOTAGED`); Calla's schematics (one lamp or two); Sigrun and Reshiram hold the sky (with the Ashkaar legions if `DOMINAR_SWAYED`); Marisol's fleet and Edda evacuate Lower Crownhaven; Tamsin's silk nets catch the debris; the Lantern Hollow guard the pylons (`LANTERN_HOLDS`); Kaito holds the gate.
6. **Tag battle** on the cracking arena floor: you + **Kestrel** (Redeemed) or **Juno** (J7) vs two of Marchetti, Quent and Kroll (whichever aren't turned, dead or hijacking).
7. **Voss** (multi-bar for his ace, Silvally "Project NULL", whose type follows the active field). "I'm the only adult in this arena who'll say the true thing out loud: *we don't need it*." Between bars 2 and 3, if `KESTREL_FALLEN`, Kestrel is revealed harnessed into the Engine: ⚑ **`:ch21_reach_kestrel`**: *reach* him (needs Morwen's Ring or her words from a kept letter: *"Be the kind that's nearest when it matters."*) / *burn* the Gauntlet off (he lives, scarred; Ruin −3) / *let go* (`KESTREL_LOST`: the road to *The Empty Lighthouse*). On defeat Voss drives his harness-spike into the cradle: "Then *I'll* hold it."
8. **Arceus descends,** dragged into the golden chains; the arena turns to `:BLEED` across the caldera. Its Judgment strikes the harness: ⚑ **`:ch21_spare_voss`**: *shield* him with the shard (`PC_SPARED_VOSS`) / *let it judge*.
9. **Valen holds the Ring:** he puts the cracked Crown back on and holds the surge with his bare hands on two pylons (Ilsa at his back if reconciled: "Little owl's got you."). *"Go. Free it. I'll hold the door — I've had thirty years of practice."*
10. **The True Finale: Arceus** (below). Between bars the three Wardens of that bar's gyms kneel at their pylons and **release** their Plate or **refuse** (every refusal makes the next lock forced: +1 to all Arceus's stats for that bar). All 36 lines are in `story/11_FINALE_LINES.md`. Celestine sings the Hymn's last verse as her lock breaks, and the arena picks it up.
11. **Valen's death** (every main-route path except Gilded): as the last lock breaks his crystal burns through to light; he says your name (or "Little owl").
12. **Arceus speaks** (through Ilsa if reconciled): *"I will not take what is not given. I learned that here."* ⚑ **`:ch21_final`**: **Return** "Go home. Take them with you." (always) / **Keep** "I'll keep them. I'll keep everyone safe." (always) / **Borrowed** (Kestrel Redeemed and devoted, or Sigrun's Bond ≥ 6: they take the Crown instead: "Not you. Let me be nearest.") / **Concord** (`VOSS_ACCEPTED`, or the governor never switched off) / **Unmake** (Resonance ≤ −6, or Hollow Standing ≥ 4 with Rowan radicalised or Kroll never publicly exposed). Comedy scene "Lecture Forty" belongs to the epilogue only.

### Key battles

**The Final — Sovereign Valen Corrigan** (`CHAMPION_VALEN`, `:PRISM_ARENA`, cap 96)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Bronzong | 92 | Leftovers | Levitate | Stealth Rock, Gyro Ball, Psychic, Trick Room |
| Volcarona | 94 | Sitrus Berry | Flame Body | Quiver Dance, Fiery Dance, Bug Buzz, Giga Drain |
| Kingdra | 94 | Mystic Water | Swift Swim | Draco Meteor, Hydro Pump, Ice Beam, Rain Dance |
| Gallade | 94 | Galladite | Justified | Close Combat, Psycho Cut, Leaf Blade, Swords Dance |
| Lapras "Ferry" | 93 | Assault Vest | Water Absorb | Freeze-Dry, Hydro Pump, Thunderbolt, Sparkling Aria |
| Zygarde | 96 | Leftovers | Power Construct | Thousand Arrows, Dragon Tail, Dragon Dance, Stone Edge |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Bronzong 93 @Leftovers, Volcarona 95 @Heavy-Duty Boots, Kingdra 95 @Life Orb, Gallade 95 @Galladite, Lapras 94 @Assault Vest, Zygarde 96 @Leftovers
- **Casual:** Bronzong 85 @Leftovers, Volcarona 87 @Sitrus Berry, Kingdra 87 @Scope Lens, Gallade 87 @Galladite, Lapras 86 @Assault Vest, Zygarde 89 @Leftovers

*Tip:* Zygarde reaches Complete Forme on its last bar ("Order, not justice. I chose order."); on the Ruin Route's Last Tuning (v1) it is Complete from bar 1. Mega Gallade is his one Mega.

- **Brann, stand-in** (if Valen collapsed): Torkoal 92 @Heat Rock, Camerupt 93 @Cameruptite, Magmortar 94 @Elemental Seed, Arcanine 94 @Sitrus Berry, Coalossal 95 @Weakness Policy, Centiskorch 96 @Charcoal.

**Tag battle — the arena floor** (partner: Kestrel if Redeemed, else Juno J7: Whimsicott 95 @Leftovers, Starter 96 @Sitrus Berry, Tsareena 97 @Life Orb)

- Marchetti: Mabosstiff 95 @Sitrus Berry, Manectric 96 @Manectite, Corviknight 97 @Leftovers
- Quent: Bronzong 95 @Leftovers, Metagross 96 @Metagrossite, Porygon-Z 97 @Life Orb
- Kroll: Obstagoon 95 @Flame Orb, Sharpedo 96 @Sharpedonite, Kingambit 97 @Black Glasses

**The hijack — Aurelian Voss** (`MERIDIAN_VOSS`, `:PRISM_ARENA`, cap 100)

| Pokémon | Lv | Item | Ability | Moves |
|---|---|---|---|---|
| Ampharos "Lumen" | 96 | Ampharosite | Static | Thunderbolt, Dragon Pulse, Focus Blast, Agility |
| Archaludon | 97 | Power Herb | Stamina | Electro Shot, Flash Cannon, Draco Meteor, Body Press |
| Magnezone | 96 | Magical Seed | Magnet Pull | Thunderbolt, Flash Cannon, Volt Switch, Body Press |
| Golurk "Gilder" | 97 | Life Orb | No Guard | Dynamic Punch, Earthquake, Poltergeist, Stone Edge |
| Porygon-Z | 99 | Choice Scarf | Adaptability | Tri Attack, Dark Pulse, Ice Beam, Thunderbolt |
| Silvally "NULL" | 100 | Steel Memory | RKS System | Multi-Attack, Crush Claw, Flame Charge, Swords Dance |

*Bag: Mega Ring, Full Restore, Full Restore; IV 31.*

- **Hard:** Ampharos 97 @Ampharosite, Archaludon 98 @Power Herb, Magnezone 97 @Choice Specs, Golurk 98 @Life Orb, Porygon-Z 100 @Choice Specs, Silvally 100 @Steel Memory
- **Casual:** Ampharos 89 @Ampharosite, Archaludon 90 @Sitrus Berry, Magnezone 89 @Sitrus Berry, Golurk 90 @Sitrus Berry, Porygon-Z 92 @Sitrus Berry, Silvally 93 @Steel Memory

*Tip:* Mega Ampharos "Lumen" ("light for everyone"); Silvally's type follows the active field, so watch the Plate announcements and switch a turn early.

- **Dr Quent instead** (Voss discredited): Bronzong 96 @Leftovers, Metagross 97 @Metagrossite, Jirachi 97 @Leftovers, Porygon-Z 98 @Choice Specs, Magnezone 99 @Magical Seed, Silvally 100 @Steel Memory.

**True Finale — Arceus** (`ARCEUS_FINALE`, Prismfall Bosses, Lv 100 on `:PRISM_ARENA`; BALANCE §7)

- Multitype, Timid, IV 31, 252 Sp. Atk / 252 Speed; uncatchable, status immunities. Boss boost (HP / other stats): Casual 1.5 / 1.1, Standard 2.0 / 1.25, Hard 2.5 / 1.3.
- **Bars by story variant** (NARRATIVE_KEYS §6.6, BALANCE §7): **Bound** (default) 6 bars, bar *k* holding the Plates of gyms 3k−2 to 3k (bar 1 Dorian, Tamsin, Marisol ... bar 6 Nyx, Celestine, Sigrun), and Arceus cycles only among those three Plates and fields; **Miscalibrated** (telemetry sabotaged) 5 bars; **Gilded** (Engine calibrated) 6 bars, the last refilling three times (the Bad ending); **War** (Resonance ≤ −6) 7 bars with every lock forced; **Judgment** (Ruin Route) 7 bars with Giratina-Origin as your partner. BOSSES.md still lists the registered boss as 3/3/4 bars by difficulty.
- Every break: "The Plates answer their god!", a forced Plate turn to the field best against your active Pokémon, negative stages reset, status cured, and a new moveset. The Plate is telegraphed 2 turns ahead on Casual, 1 on Standard and Hard; Recover is off on Casual.
- **The last phase, the Legend Plate:** Arceus becomes ??? type, Judgment turns typeless, the field stops cycling and settles by your Resonance: Harmony `:RAINBOW`, Ruin `:BLEED`, otherwise none.

### The endings *(conditions matrix: `10_CHOICES_ENDINGS.md` §6.3; scenes: `08_ACT_V.md`)*

- **Good, "Homecoming"** (Return with enough Consent and Harmony): Arceus ascends with the Plates; the Bleed recedes; the Fixed who still dream wake (Elin under Verdance's first falling leaves, Dex finishing his wave, the Quiet Ward, the forty of the Glassfall Scar); the land imprints you at last. Epilogue: "One Year Later", the first Festival of Seasons.
- **Bad, "The Gilded Chain"** (Engine calibrated): Arceus bound above Crownhaven as a second sun, and you asleep in the cradle as "the Sovereign Who Sleeps". No post-game.
- **Grey:** "The Long Vigil" (Keep), "Homecoming, Unfinished" (Return with Consent < 12 or Resonance < 2: the refusing Wardens' cities suffer a Last Shatter), "The Empty Lighthouse" (Return, but `KESTREL_LOST`), "The Hollow Spring" (Unmake), "Concord Dawn", "The Borrowed Crown" (Kestrel or Sigrun).
- **Ruin:** "The Unmaking" / "The One Who Came Back" (`story/12_RUIN_ROUTE.md`).
- **Post-game** (full after most endings, partial after the Hollow Spring and Concord Dawn, none after the Gilded Chain): the Concordance Spire and the Warden's Gauntlet (all eighteen at Lv 100), Zygarde at Valen's memorial, the Distortion Core (Giratina), legendary rematches and captures, the Shardfall Isles and the Hallow Strait, Concord Zero (Quent), the cameo superbosses (Lin; Garret's Eden rumour), and Hesper Vane at the lighthouse.

- **Bedside Manner** (`NA_BEDSIDE_MANNER`, The Gutter Book; wired (playable)). Wenlow, Corvin Mott's Infirmary, Mirefen (223). Unlock: Badges ≥ 18. CHALK: INFIRMARY NEEDS VISITORS. NOT DOCTORS. JUST VISITORS. - W. Reward: Audinite; +2 pts.
- **Hand of the Accord** (`CR_ACCORD_CHAMPIONS`, The Hall of Petitions; designed (not wired yet)). Clerk-Superior Amadeus Fenwright, the Hall of Petitions (496). Unlock: S160 POSTGAME. Answer one petition from every kingdom in a single day. Each is a battle. Each Warden who still speaks to you sends one. Reward: Master Ball; +5 pts.

---

# Appendix

## The 23 game overs (the Ledger) *(this part needs an update)*

Every game over is a deliberate choice, warned at least once on screen in the same chapter, with `Prismfall.checkpoint` directly before it, and each epitaph is written to a Ledger that survives new games. All 23 unlock the Ruin Route (`10_CHOICES_ENDINGS.md` §4–5).

| # | Ch | Game over | Trigger |
|---|---|---|---|
| 1 | 0 | Homeward | go back on the ferry |
| 2 | 1 | Two in the Orchard | pull Juno through the Veil |
| 3 | 3 | Curtain Call | join the ghost company "forever" |
| 4 | 5 | Live Wire | grab the cracked Zap Plate barehanded |
| 5 | 6 | Sinkfield | step off the bones for the glint |
| 6 | 7 | Sweet Tooth | take the Sweetrot a third time |
| 7 | 8 | Let Them Listen | take the Hammer's detonator |
| 8 | 9 | Pull the Nail | plant Sable's charge where only you can walk |
| 9 | 10 | Loyal | stand with the Loyal Three |
| 10 | 11 | Weather | fight Kyogre the moment it wakes |
| 11 | 11 | Thin Ice | go back for the data core |
| 12 | 12 | Read the Fine Print | (as Kestrel) open Voss's drawer |
| 13 | 13 | Looking Back | look back through the Glass |
| 14 | 14 | Willing | let Quent "examine" you |
| 15 | 15 | Echo | stay for your mother's echo three times |
| 16 | 16 | Overtime | keep copying past the klaxon |
| 17 | 17 | Into the Line | pull free of the courier and stand between the shield wall and the lantern crowd |
| 18 | 17 | The Throne | sit on the Gilded King's throne |
| 19 | 18 | Fair Bargain | buy an answer without asking the price |
| 20 | 18 | Somebody Else's Story | agree to stay out of Crownhaven |
| 21 | 19 | Liar's Pyre | tell the brazier "Whatever you want to hear.", and refuse to take it back |
| 22 | 20 | Early Crown | accept the Crown the night before the Final |
| 23 | 21 | His Hand | take his hand at the hijack |
| R1 | Ruin | Welcome, Behind | accept Dask's offer to stay behind the Glass |
| R2 | Ruin | Long Live the King | kneel to Aurelius |


## The Ruin Route *(this part needs an update)*

With all 23 game overs in the Ledger (`ruin_unlocked`), the black pane in Giratina's Reverse Depths (Ch15) offers *Look back?* once more, and *Yes* walks you into the Ruin Route ("Every Type and None", `story/12_RUIN_ROUTE.md`): it replaces the rest of Ch15 through Ch21, with the Ferrymen's Mile, Archseer Dask in the quarterfinal, Valen's Last Tuning in the final, Aurelius the Gilded Reflection as the hijacker, and Arceus's Judgment variant. This walkthrough doesn't cover it chapter by chapter yet.

