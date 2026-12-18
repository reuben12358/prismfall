# The reboot's Acts II–III, played in the engine (2026-12-17)

Gemini built Chapters 5–12 of the story reboot as playable (`cbf52d6c`: eight story layers, 26 maps, Core 053,
Trials 142, Interludes 7 and 8, 27 rosters). This is what happened when they were walked on a reboot save, what was
fixed, and what is left.

## How it was checked

- **Static:** `tools/check_map_events.py`, the trainer and encounter validators, and two new audits:
  `tools/audit/reboot_leftovers.py` (old-story events still live on a reboot save) and
  `tools/audit/reboot_reach.py` (where a reboot save can walk on one map, and which exits it can use).
- **In the engine:** `tools/harness/visual/rb_ch1/030_RebootActs23.rb`, legs rb16–rb23 of the walker, from Act I's
  end save. It walks the road between the scenes map to map through live exits, steps on each scene's trigger, makes
  each choice (the first option), fights each battle (auto-won), plays both side stories and talks to each Warden.
  It does not stop at the first problem: every break is logged as BLOCKED or FORCED and the walk goes on.
- **Not walked (12-17; the puzzles were played on 12-18, below):** the eight gym puzzles (the player is set down in
  the Warden's arena; the puzzles are the old game's and have their own proofs), and the choices' other branches (option 0 only: the dock strike, turning Reid
  in, the Vault, Astrid's line, Frostwick, the canon ending).

## What the first walk found

Acts II–III could not be finished. In order of the road:

| Where | What was wrong | Fix |
|---|---|---|
| Lumen → the Meridian Mainline (612) | The west exit set you down at 57,61, a strip under the sand ridge that joins nothing but the way back. No reboot save could leave Lumen. (The link is an old story layer's, not the map's: the map's own entrances are on the road.) | The exit lands on the station plaza (55,36); you go back by walking into the plaza's south edge and keeping at it for a moment (`story_reboot_roads.py`, `Reboot.pushing?`). |
| Elector's Palace (206) | The Mural Gallery's doors are "closed for restoration" until `STORY_CHAPTER` 7. Chapter 5's second scene is inside. | Reboot doors, open. |
| Gym 5, Sahar (213) | She only fights at old `CH6_STEP` 4. | A reboot Warden (below). |
| The Marrow Road (620) | The Ossuary's door opens at old `CH6_STEP` 6. | Reboot door, open at `RB_CH5_STEP` 3. |
| The Gutterfall lift (633) | From chapter 7 it plays the old Mirefen arrival and sets old `CH7_STEP`. | Reboot lift. |
| Gyms 6, 7, 10, 11 | They fight, then set an old step variable, which wakes their town's old chapter. | Reboot Wardens. |
| Gym 8, Kaito (274) | "Not yet. The Open comes first." He fights at old `CH9_STEP` 5. | A reboot Warden. |
| Verdance (283) | Gym 9's doors are shut until old `CH10_STEP` 8. | Reboot doors, open after the siege (`RB_CH9_STEP` 2). |
| Rimeholt (300) | The Lake Hall door, the way into Gym 10, opens at old `CH11_STEP` 3. | Reboot door, open after the standoff. |
| Gym 12, Ilsa (354) | "You're thinking very loudly. Please stop." She fights at old `CH13_STEP` 4. | A reboot Warden. |
| Ten maps | Old cutscenes start by themselves from `STORY_CHAPTER` alone, so they would play in the reboot's chapter of the same number: the old Act II opener (608), Larch on Leechman's Walk (640), the Cage (672), Juno's road to Rimeholt (700, 701, 705), the mail-ship (732), Walking Papers (281), the Kingsgate send-off (284). | Retired on reboot saves (053 `RETIRED`). |
| Core 053 `StageTableau` | It looked for `pbShowPicture`, an Interpreter method, found none and returned: no plate was ever shown. Had it shown one, `pbWait(hold * 20)` would have held it 48 seconds. | Shows the plate; the hold is in seconds. |
| Chapter 12's Ruin choice | `Prismfall.set_ruin_route(true) rescue ...`: no such method. | `Prismfall.start_ruin_route(true)`. |
| Five battles and three wild tests | Fields `:SUPERHEATED`, `:FOREST`, `:ICY`, `:WINDY`, `:PSYCHIC` are not registered: the battle had no field. | `:VOLCANIC`, `:MEADOW`, `:SNOWY_MOUNTAIN`, `:STORMFRONT`, `:MINDSCAPE`; the event checker now tests field names. |
| Four Octave singers | Charset `OCTAVE_SINGER` does not exist. | `trainer_OCTAVE_SINGER`. |
| Ten choice labels | Out-of-world notes: "(Save Fist Plate)", "(Canon Path)", "(RUIN ROUTE)". | Removed (the Ruin choice keeps its WARNING box). |
| Badge hooks | A badge won before its scene left the chapter stuck for good. | `Reboot.sync_badges`: the badge counts once the scene is played. |

## The Wardens of Gyms 5–12 on a reboot save

`mapgen/layouts/story_reboot_gyms.py` builds an "RB ..." Warden on the old one's tile and 053 retires the old one.
Each keeps the Warden's own lines before and after the battle, less the old story's (the singing badge case, the Open,
the drill site, the old side quests, the old level caps), the same battle, badge and TM, and then the lines Gemini
wrote for after each gym in `story/54`–`61`, read from the scripts at build time. Spoken to again, the Warden repeats
where to go next.

## The second walk

Chapter 5 through the end of Act III, with **no BLOCKED and no FORCED** once the walker knew the two dungeon puzzles
on the way (the Ossuary's Sundial Capstone, four turns; the Stormwatch Spire's two capacitor breakers):

- every step variable reached its end (`RB_CH5_STEP` 4 … `RB_CH12_STEP` 2), `STORY_ACT` 4, `STORY_CHAPTER` 13;
- badges 5–12 through the reboot Wardens, each moving its chapter;
- Reid's side story (Stoutland, Luxray, Floatzel, Mudsdale, Lycanroc at 49) and Mila's (five at 64) start, end and
  hand the player's own party back;
- Kyogre is fought and not caught.

## The road as built, against the scripts

The scripts' "Exact Built Route" lines do not all match the maps:

- **Chapter 5:** the Mainline's Mandate barrier (S576) shuts the east road, so the road to Duneholt is west:
  612 → 602 → 603 → 600 → 610 → 613 → 203 → 200 (not 600 → 601 → 613 → 200).
- **Chapter 12:** the Wired Wood (741) has no exit to the Looking-Glass Wood (752). From Skyreach the only way into
  Antumbra is 741 → 750 Verdigris → 602 Candle Down → 594 Wallshadow Row → 756 Kingsmead → 752 → 742 → 743 → 755 →
  340: back past Lumen. Odessa sends the player "through Conductors' Causeway and Looking-Glass Wood".
- 621 Leach Canyons reaches 634 Wormwood Lea through 630.

## The new fights

30 fights a cell, an AI on each side (see `design/DIFFICULTY_ALL_ACTS.md` for how to read these). The two side
stories are fought with their own five.

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Casual, typical |
|---|---|---|---|---|---|
| Ch5 Roman's wall, Sunbleach Flats | 44 | 45 | 7% (G1 F0 W1) | 87% (G6 F10 W10) | 30% (G0 F7 W2) |
| Ch6 Juno on Wormwood Lea | 48 | 45 | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| Ch6 Vex at the Mirefen Infirmary | 48 | 48 | 57% (G7 F2 W8) | 100% (G10 F10 W10) | 80% (G10 F8 W6) |
| Ch7 Daro at the Forge gate | 52 | 52 | 33% (G1 F2 W7) | 100% (G10 F10 W10) | 80% (G5 F9 W10) |
| Ch7 side story: Reid's five (Lv 49) and Daro's squad | 55 | 49 | 73% (G8 F6 W8) | - | 70% (G8 F6 W7) |
| Ch9 the siege: Hollis at the Vault | 59 | 59 | 27% (G0 F4 W4) | 93% (G8 F10 W10) | 97% (G10 F9 W10) |
| Ch9 the siege: Roman at the gates | 59 | 59 | 20% (G0 F2 W4) | 93% (G8 F10 W10) | 83% (G8 F8 W9) |
| Ch10 Tessa's split, the Whalebone Road | 63 | 61 | 53% (G4 F6 W6) | 97% (G9 F10 W10) | 67% (G6 F7 W7) |
| Ch11 Dr. Solis on the Windcutter | 67 | 67 | 0% (G0 F0 W0) | 97% (G9 F10 W10) | 80% (G7 F10 W7) |
| Ch11 side story: Mila's five (Lv 64) and Vex on the Spire roof | 67 | 65 | 80% (G8 F8 W8) | - | 80% (G7 F9 W8) |

- Standard: in line with the rest of the game's story fights. Dr. Solis is the wall (0% without a plan, 97% with).
- Casual: Daro, Hollis, Roman's second team and Dr. Solis were 53%, 63%, 53% and 27%. Their Casual teams are now
  3, 2, 2 and 5 levels lower: 80%, 97%, 83%, 80%. Roman's wall (30%) and Tessa's split (67%) go on if you lose and
  were left.

## Left for Gemini (in `gemini_recommends/REVIEW.md`)

The Wardens' kept lines, the road and Odessa's directions, the Mainline plaza's south side, old flavour that still
shows (the Mandate scanner arches in two Pokémon Centers, Thane Eirik's Mead Hall scene), and that Chapters 8 and 12
end without a battle.

## 2026-12-18: the gym puzzles played, and a blind read of Acts I–III

Reuben: "playtest all the necessary puzzles in act 1 and 2 and 3 ... after that a blind playtest of act 1 and 2 and
3 and fix the bugs".

### The puzzles

The walk of 12-17 set the player down in each Warden's arena. Gyms 5–12 are now played from the town to the Warden
and out again (`040_GymPuzzles.rb`): through the gym's own door, on the route the proof gives
(`python3 -I mapgen/puzzle_check.py`), with the real bench, funnel, crucible, bell, spigot, ice, vane and mirror
menus. Act I's walker already plays Gyms 1–4 and the rooms on Act I's road.

Playing them from the door found what the arena shortcut had hidden. Four of the eight gyms could not be entered:

| Gym | The door | Fix |
|---|---|---|
| 5, the Dig (200) | opens on old `CH6_STEP` 4 | "RB The Dig door", open at `RB_CH5_STEP` 2 |
| 7, the Foundry (240) | opens on old `:gym7_open` or `CH8_STEP` 5 | "RB Foundry door 20/21/22", open at `RB_CH7_STEP` 1 |
| 8, the Pit (260) | locked until old S122, with Kaito's note "GONE TO THE CONCLAVE" | "RB The Pit door", open at `RB_CH8_STEP` 1 |
| 12, the Mind Hall (340) | turns you back until old `CH13_STEP` 4 ("see the Provost first") | "RB Mind Hall door", open |

All are in `story_reboot_roads.py`, built from the old doors' own commands; the old doors are retired on reboot
saves. HM02 Fly was in the same state (old `CH9_STEP` 6): the reboot had no Fly. Odessa now hands it over in the
Pit's foyer after Kaito (`story_reboot_gyms.py`).

Result on the finished build, each gym alone and then in one walk of Acts II–III: every puzzle solves on its
proof's route, 0 problems, 50 battles, 17 choices, Chapter 5 to END OF ACT III. Act I: new game to the end of
Chapter 4 with no failure (36 battles, 22 choices, 74 maps). Break guards 123/123, full checks 51/51.

Not done by the walk: it pushes Gym 8's boulders without teaching Strength (HM04 is the Excavator Foreman's, in the
Dig's foyer; Sahar points to him after her fight). Surf and Fly are not needed on the road.

### The blind read

Both walks were run with `RB_BLIND=1`, which logs every line as the player is shown it, and read as someone who has
never seen the game. What that found, and what was done:

| What a new player meets | Fix |
|---|---|
| **Reid's side story can be walked out of.** He starts on the Ashmarch's east edge; one step east is Cindervault, with Reid's team, and back on the Forge Terraces the "cut to Reid" autorun never ends while a side story runs: a frozen game. Mila starts inside the Spire's front door, same hole. | A side story stays on its own maps (`:stay` in `028_Interludes.rb`): a transfer off them is refused, the character says why and steps back. Tested in the engine. |
| After a gym the next town is named but not the road. Each chapter's last objective line carried the road, but the scene that ends a chapter sets `STORY_CHAPTER` in the same breath, so that line was never shown. After Gym 11 the player stands in Skyreach with "earn Ilsa's badge" and nothing about the eleven maps to Lucent. | The road is in the first line of the chapter it leads into, by the names on the maps (`142_MainQuest_Reboot.rb`). |
| Brann says "a miner just ran in from the Ashmarch" in the arena, walks you outside, and says it again. Afterwards he says it for ever. | The arena copy is dropped; his second-visit page is his old one. |
| Juno hands over the Meadow badge twice (her old line, then the script's). | Old line dropped. |
| Corvin gives TM06 Toxic and describes Poison Jab. | He describes Toxic. |
| A second Kaito stands in Ironreach (with Conclave lines) while the reboot's faces Hollis at the Pit Arch; townsfolk announce a Conclave and an Ironreach Open. Juno stands on every map of the road north after staying behind as Verdance's Warden, the reboot's standoff map included. The Great Reading Hall holds the old Chapter 13's tableau, and its Ilsa starts that chapter's scene. Larch hides in Skyreach. A salt raker asks about the Pageant and the Mourner. | Retired on reboot saves (Core 053). |
| Cast members built as side-quest givers stand on their marks from the first frame: Rook and Tamsin on the Concourse while Rook is "up the Spire" and his gym is shut, Rook on the Spire roof all through Mila's fight, Juno in Saltmere before you have met her, Dorian in the square with a post-game quest. | On a reboot save a named giver waits for the quest: its unlock and its own chapter (`Reboot.giver_waiting?`). Townsfolk givers are untouched. |

The walker gained three habits a player has: it walks round a ladder it does not want, it waits for an ice slide to
really end, and it steps onto a wind lane one tile at a time.

Left for Gemini (REVIEW.md, 2026-12-18): Odessa gives the "branded fugitives" news before and after her gym; no
spoken line points from Skyreach to Lucent; old flavour on the road (the Sovereign on Wallshadow Row and Candle
Down, the Pageant cards on Saltmere's doors, the Bleed, the Conclave notice on the Tailings); Ironreach needs
townsfolk for the reboot's Chapter 8; the Wardens repeat their directive on every later visit.

## 2026-12-18, later: the other branches

The walk had only ever taken the first option of each choice. `RB_PICK` (a regexp over the option text) picks
another, and `RB_NOSAVE=1` keeps a branch walk from writing over the chain's saves. Every option of every choice in
Acts II–III has now been played in the engine, from the leg saves:

| Choice | Options played | What happens |
|---|---|---|
| Ch6 Mirefen docks | strike, convoy, the Third Road (all three filter towers cleared first, two wild pairs in Mirefen and one up the Gutterfall) | all reach Gym 6 |
| Ch8 Reid's bridge | turn in, cover, let cross | all end Act II |
| Ch9 the siege | the Vault (Hollis), the Gates (Roman's second team) | both reach Gym 9 |
| Ch10 the standoff | Astrid, arbitration, Hollis | all reach Gym 10 |
| Ch10 Tessa's split | fires after covering for Reid, and after the tide stone in Ch1 plus the convoy in Ch6; not otherwise | her fight can be lost; she leaves either way |
| Ch10 the Ice Vault | Frostwick, stay for Solis, and Reid's return (no choice, after covering for him) | all fight Kyogre and end the chapter |
| Ch12 the Throne | retreat, seize the Mind Plate (the Ruin route's flag is set) | both end Act III |

No branch broke. Three things were fixed on the way:

- **The filter towers outlived the choice.** After the docks were called, a tower could still be cleared and its
  gauge said "talk to Corvin to broker the Third Road". They are gone once the choice is made.
- **The end of the built story was a silent wall.** Harlan sends you "south into Cragholm"; the South Coachway out
  of Lucent bumped you back without a word until `STORY_CHAPTER` 14. A Coachway Warden now says the Mandate has the
  road shut, and the objective says the same. Act IV's first layer gives the strips their open page.
- **A blackout during a side story** would have sent Reid to the PC's last Pokémon Center (his road has wild
  Pokémon). It comes back to where the side story began, healed.

Losing a story fight was read through for every fight in Acts II–III: Juno, Reid's and Mila's fights and Tessa's
split go on after a loss; Vex, Daro, Hollis, Roman, Dr. Solis and Kyogre black you out, and the scene (with its
choice, where it has one) plays again when you come back.

`design/REBOOT_ACTS45_PREFLIGHT.md` is the same hunt done ahead of time for Acts IV–V.

## Running it again

```
cp maps_out/Data/Map*.rxdata maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt "$RUN/game/Data/"
RUN_TIMEOUT=5400 ACT1_FROM=act2 ACT1_FAST=300 bash tools/harness/visual/intro/run_intro.sh --capture \
  $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk       # ACT1_FROM=rb16..rb23 resumes a leg
ACT1_GYM=7 ACT1_FROM=rb18 ...same command...        # one gym's puzzle rooms alone: ACT1_GYM=n with ACT1_FROM=rb(11+n)
RB_BLIND=1 ...same command...                       # log every line as shown (SAY ...), a screenshot per scene
RB_PICK="Cover for Reid|Market Gates" RB_NOSAVE=1 ACT1_FROM=rb19 ACT1_UNTIL=rb21 ...   # other branches (RB_THIRD=1: the Third Road)
python3 -I tools/audit/reboot_leftovers.py [--talk] [--maps 220,240]
python3 -I tools/audit/reboot_reach.py 612 55 36 --ch 5
```
