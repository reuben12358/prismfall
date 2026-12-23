# Acts IV–V walked and fought, and one run from New Game to the ending (Claude, 2026-12-19)

Reuben: "do all the 'not done yet' tasks". Three were open after the Acts II–III page (`design/ACTS23_DIFFICULTY.md`):
no single fought run had every fix in it; the auto-won walk of Acts II–III had not been repeated on the merged build;
and Acts IV–V (Chapters 13–20, Gemini's push of 2026-12-18) had not been walked or fought at all. This page is all
three. The Act I page is `design/ACT1_DIFFICULTY.md`.

## How it was measured

Two things, both in the real engine (`tools/harness/visual/rb_ch1/`, legs rb24–rb31 in the new `050_RebootActs45.rb`):

- **The walk** (battles auto-won): New Game → Act I → Acts II–III → Acts IV–V on the merged build, to the ending card.
  It walks the script's own roads, throws the levers a player throws, and talks to whoever starts a scene.
- **The fought run "R"** (`RB_REAL=1`): the same road with every battle run through the battle code by the same model
  player as before (fights every trainer once, four wild Pokémon a route, heals in towns, no held items, no TMs,
  replaces its weakest with a clearly stronger wild catch; after a loss it pays, fights six wild Pokémon and tries
  again; four losses in a row is a **wall**, passed so the rest can be measured). **1,356 battles** from the ferry to
  Arceus, with the blackout-fee cap, the ice-road fixes and the door fixes all in.

Road trainers were then put in front of the win-rate test's *typical* team (`tools/harness/run_winrates.rb`, cells
`RT13_…`–`RT19_…`, 30 fights each), because by Act V the model player's own party is a poor measure (below).

## What the walk found

The first walk of Acts IV–V did not reach the end. In order:

| # | Where | What happened | Whose | Now |
|---|---|---|---|---|
| 1 | Ch16, Underveil Gym | **The walk ended in the Act IV Game Over.** Its own ordinary picks (turn the Tide Stone in, back the strike at Mirefen, save Frostwick) put eight Plates in Orin's hands. Nothing had warned it, six chapters earlier, that Frostwick was the eighth. | system (mine) | A `WARNING:` box before the pick that would be the eighth (`94b10907`). The fought run hit the same Game Over; both were carried on from their Chapter 10 save with the other pick. |
| 2 | Ch16, Midstair | The lift cage down to Underveil did nothing when faced (five tries). It only answers when stood on. Ten doors in the game were like this. | engine (mine) | `055_FacedDoors.rb`: a door in front of the player answers the button. |
| 3 | Ch17, the Gloamwood Verge | The old Chapter 18 checkpoint bars the only road into Gloaming. Its fight ends by setting the chapter to 18, so Chapter 17's number is skipped, and Celestine greets the player as an old friend. | continuity (mine) | Retired on reboot saves; the road is open. |
| 4 | Ch18 Wyrmrest, Ch19 Crownhaven, Ch13 Vigil | Found by looking for more of #3 (`tools/audit/reboot_moves.py`, now a check): the old Last Gate scene and the old Sigrun on the parapet each set the chapter to 19 on a talk; the Hierophant in the Basilica Close started the **old** Festival and set the chapter to 20; the old Festival's altar on the reboot's own Festival floor offered the old Opening Ceremony; the old Chapter 14 scene stopped the player at Vigil's north portal in Chapter 13. | continuity (mine) | All retired on reboot saves. |
| 5 | Ch13, the Lift Galleries | The scene's touch strip lies in the rock under the landing. The scene starts only by talking to Bastian. | Gemini | Reported. The walk talks to him. |
| 6 | Ch18 → Ch19 | Chapter 18 ends with the player on the Rimed Sands in the far north; Chapter 19 starts beyond Wyrmrest. The road is Wyrmrest's north-west arch, the Rainbow Scar, Dominar's Toll, the Pilgrim Pass, Pilgrim's Rest, the three floors of the Sovereign's Ascent, the Coronation Road (the script names three of these nine). | Gemini | Reported. The walk flies back to Wyrmrest and walks it. |

Not problems: Darkglass Mine's four breakers and the Barrow's two braziers are working puzzles from before the reboot;
the walk now throws and lights them.

**After the fixes: Chapters 13–20 walk from the end of Act III to the ending card ("The Open Sky") with nothing
blocked.** One step is still done by hand: the flight back to Wyrmrest, because the walker's save never stopped for
Odessa's HM02 after Gym 8. Acts I–III on the merged build: Act I clean (36 battles, 74 maps); Acts II–III reached every step, with one
blocked hop that was the walker's (it took a shared gate's way back, from the door fixes, for a road; the walker is
corrected, that hop has not been run again).
The gym puzzle rooms 13–18 are still not walked (the player is set down in each arena); their proofs are in
`mapgen/puzzles`.

## The fought run, start to finish

| Act | Ordinary trainers | Lost on the first try | Fights lost in all | Money, lowest | Money at the end |
|---|---|---|---|---|---|
| I | 97 | 1 (1%) | 19 | $800 | $30,032 |
| II | 71 | 2 (2%) | 23 | $4,143 | $8,346 |
| III | 71 | 8 (11%) | 41 | $2,666 | $18,981 |
| IV | 21 | 2 (9%) | 41 | $316 | $316 |
| V | 38 | 14 (36%) | 83 | $330 | $421 |

- **The fee cap holds.** Money never reached $0 in 1,356 battles (before the cap it stood at $0 at the end of 19 of 32
  chapters). It is thin in Acts IV–V only because this player loses four times to every boss.
- **The ice roads of Chapters 10–11: 4 of 27 lost on the first try (15%)**, against 52% before their fix.
- **Every Warden and every story boss is a wall for this player**, as in Acts I–III and as intended. Of the 23 named
  fights of Acts IV–V it won seven: the five legendaries (each on the second try), Ilana at the Great Tree (third)
  and Reid in the semifinal (second).
- The run's ending: The Open Sky; Roman backed Orin (it lost to him at the Strade gate), so it also fought Hollis and
  Magnus together.

### The named fights of Acts IV–V (Standard, the model player)

| Ch | Fight | Cap | Party | Foe | Result |
|---|---|---|---|---|---|
| 13 | Bastian (Gym 13) | 74 | 70–72 | 72–76 | wall |
| 13 | Ilana | 78 | 76–78 | 76–79 | wall |
| 13 | Groudon | 78 | 78 | 78 | won, 2nd try |
| 14 | Ysolde (Gym 14) | 78 | 78 | 76–81 | wall |
| 14 | Giratina | 82 | 79–80 | 82 | won, 2nd try |
| 15 | Roman | 82 | 82 | 81–84 | lost (the story goes on) |
| 15 | Hollis + Magnus | 82 | 82 | 81–84 | wall |
| 15 | Zekrom | 82 | 82 | 85 | won, 2nd try |
| 15 | Magnus (Gym 15) | 82 | 82 | 80–85 | wall |
| 16 | Vex | 85 | 82 | 84–87 | wall |
| 16 | Nyx (Gym 16) | 85 | 83–84 | 84–88 | wall |
| 17 | Ilana, with a partner | 88 | 88 | 87–90 | won, 3rd try |
| 17 | Celestine (Gym 17) | 88 | 88 | 87–91 | wall |
| 18 | Sigrun (Gym 18) | 90 | 90 | 90–94 | wall |
| 18 | Reshiram | 95 | 92–94 | 92 | won, 2nd try |
| 19 | Hollis | 95 | 95 | 93–96 | wall |
| 19 | Juno / Mila / Reid (the bracket) | 95 | 95 | 95 | wall / wall / won, 2nd try |
| 19 | Harlan | 95 | 95 | 96–100 | wall |
| 20 | Solis + Ilana, with a partner | 95 | 95 | 98–100, twelve Pokémon | wall |
| 20 | Orin | 95 | 95 | six at 100 | wall |
| 20 | Arceus | 95 | 95 | 100 | won, 2nd try |

Two things in that table are worth a decision, and neither is changed:

- **The finale is three fights in a row five levels over the cap.** The cap stays 95 after the Festival; Solis and
  Ilana are 98–100, Orin is six at 100, Arceus is 100, and all three start from one event with a heal between and no
  chance to level. The old Festival final was built the same way (cap 95 against a Champion at 100), so this is the
  game's own idea of a last fight. It is now that idea three times running.
- **The road is thin where two gyms sit close.** The party reached Bastian two to four levels under the cap: there
  are three trainers between Lucent and his gym. Chapter 16 has **no** trainer at all between
  Gym 15 and Gym 16 (two lift cages), and the party fought Vex and Nyx two to three under. The EXP is in the kingdoms'
  side maps (`tools/audit/exp_budget.py` reaches every gym at the cap by walking all of them); it is not on the road
  the story sends you down. Trainers on a map are Gemini's to place; it is in the review.

## 2026-12-23: the same run with what the road hands out (run G), and what that gear is worth

Run G (`RB_REAL=1 RB_KIT=1`, New Game to the ending on that day's build, 1,652 battles, 0 script errors) plays as run R does, and also picks up
and uses every held item and TM on the road (`020_RealBattles.rb`): something on 109 maps, nearly all of it type boosters and berries, with five Expert
Belts, four Assault Vests, one Leftovers, the Choice items and a Focus Sash near the end, and ten TMs.

| Act | Ordinary trainers | Lost on the first try | Fights lost in all | Money, lowest | Money at the end |
|---|---|---|---|---|---|
| I | 97 | 2 (2%) | 19 | $800 | $27,635 |
| II | 71 | 1 (1%) | 26 | $1,695 | $9,451 |
| III | 71 | 15 (21%) | 58 | $990 | $14,361 |
| IV | 26 | 4 (15%) | 42 | $579 | $6,389 |
| V | 48 | 12 (25%) | 72 | $1,224 | $2,176 |

**R and G can't be compared directly.** Four days lie between them, and the bosses and the trainers' thinking both got harder in those days (of the
five legendaries only Giratina fell in run G; in R each fell on the second try). So the gear was measured on its own: `tools/harness/run_gear_compare.rb` takes
the 365 trainers run G met, with the party it had walking in, and fights each again four times, same field, same seeds, in four ways.

| First-try wins | Trainers | Nothing held, no TMs | The road's gear | + the four attacks that cover the most | + side maps, quests, shops |
|---|---|---|---|---|---|
| Act I | 97 | 99% | 99% | 98% | 99% |
| Act II | 71 | 97% | 99% | 99% | 98% |
| Act III | 71 | 75% | 75% | 80% | 76% |
| Act IV | 26 | 83% | 79% | 94% | 92% |
| Act V | 48 | 68% | 68% | 73% | 77% |
| **All ordinary** | **313** | **87%** | **87%** | **90%** | **90%** |
| **Named fights** | **52** | **5%** | **6%** | **5%** | **4%** |

- **The road's gear is worth nothing you can measure**, and a full set of Leftovers and Life Orbs from the side maps is worth three points in a hundred.
- **Nobody with a name falls to better equipment.** The three this party can beat (Reid twice, Juno once) it beats with nothing in its hands.
- **What decides it is which six.** The trainers that still win are the ones that suit this party badly: Isenmar's ice against four Grass, Flying and Ground
  types, Ashkaar's fire and dragons after that. The walker keeps the six with the highest base stats and never asks what comes next. A person does.
- So the measure for a Warden stays a team built for the fight (`PRISM_PREPARED=1`, `PRISM_PLANNED=1`), and a walked run is the floor under it.

Nothing was changed for this. The walls are meant to be walls.

## The road trainers, against the typical team

The model player's party by Act V was Vanilluxe, Cryogonal, Pyroar, Florges, Ampharos, Venusaur: three Ice types
picked up in Isenmar, walking into Ashkaar's fire and dragons. Its 36% in Act V says more about that than about the
road. So every ordinary trainer the run met from Chapter 13 on was fought 30 times by the win-rate test's typical
team at the cap, on the road's own field (45 cells; the two Marshals on the Rimed Sands, 76% and 66%, are the front's
story fights and are left out below, as is one soldier in the Rift at 100%):

| Chapters | Trainers | Typical team wins |
|---|---|---|
| 13–15 (Cragholm, Gravenmoor, Cogsworth) | 21 | 93–100%, 18 of them 100% |
| 17 (the Throat, Blindwater, Mothwell, the Verge) | 9 | 83–100% |
| 18, the Gloamwood and the Thornwar Marches | 6 | 93–100% |
| **18, the Wyrmspine and the Wyrmscar Rift** | **5** | **16%, 63%, 73%, 76%, 80%** |
| 19, the Coronation Road | 1 | 96% |

One road is out of line: the last one before Gym 18. Three causes together. Its five teams are shared families that
are also Gym 18's floor trainers and the old war lines, at the cap (89–90 at a cap of 90, where every earlier road
sits two to eight under) with three and four fully evolved dragons. And the Wyrmspine fights in the **Dragon's Den**,
the gym's own field (Dragon ×1.5, Fire ×1.3, Dragons take ×0.83). The Ashkaar Officer on that road, a Drought Torkoal
in front of Coalossal, Arcanine and Garchomp, beat the typical team 25 times in 30. That is a harder fight than most
Wardens, from a trainer with no name.

**Undone on 2026-12-19** (Reuben: "please do not nerf fights, let the trainers be difficult"). The road versions
below were removed the same day; the Wyrmspine and the Rift fight the families' own teams again, as measured in the
first column. The rest of this section is the record of what was tried.

**Tried and removed:** the two maps got their own version of the five teams, as other shared families do
(`story_zzz_trainer_bands.py`, v81). Standard is two levels down; the Captain is three Pokémon (Camerupt, Arcanine,
Garchomp) with no Drought and no Dragon attack on the Garchomp. Hard and Casual keep the family's teams. The family
itself, and so Gym 18's floors and Sigrun, is untouched.

| Road trainer | Before | After |
|---|---|---|
| Officer "Captain" (the Wyrmspine) | 16% | 100% |
| Ember-Rider Ashild | 63% | 87% |
| Ember-Rider Vharn | 73% | 83% |
| Ember-Rider Kessa | 80% | 80% |
| Hjal & Ama (the Wyrmscar Rift) | 76% | 87% |

The field is the bigger half of it. The Captain's road team with the Dragon Claw back on its Garchomp wins 53% in the
den and 90% on a Mountain field; the three riders' road versions win 83–100% on a Mountain field. The request to Gemini
for a Mountain field there is withdrawn with the rest: the road stays as hard as it was built.

## Megas

Fifteen of the new rival teams with an ace of 63 or more had no Mega (45 with their Hard and Casual versions), which
failed `run_mega`. Done (`8dd196b7`): Roman has a Mega Tyranitar (v3, v4, v5, v95), Juno v7 her Gardevoir, Reid v4 his
Heracross, Tessa v95 an Ampharosite, Magnus v50 a Scizorite. Seven go without by rule and say why in
`run_mega.rb`: one Mega to a side in a double, and partners who fight on the player's side. `run_mega` 93/93.

## What was not changed

- No Warden, rival or story boss on Standard or Hard (Reuben: "they are meant to be hard"), and since 2026-12-19
  no road trainer either ("please do not nerf fights").
- The finale's levels, and the cap of 95 through it (above).
- The Wyrmspine's field, the trainers on the road, the scenes: Gemini's.

## Running it again

    # the walk, Acts II-V from the Act I chain save (about 100 minutes; RB_PICK keeps the Icicle Plate)
    RB_PICK="Stay in the Vault" RB_ACTS45=1 RUN_TIMEOUT=12000 ACT1_FROM=act2 ACT1_FAST=300 \
      bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
    # one leg: ACT1_FROM=rb24 … rb31 (Chapter 13 … 20).  Fought: add RB_REAL=1 RB_RUN=<letter>.
    # the road trainers:
    PRISM_FIGHTS=RT18_CAPTAIN,RT18_ASHILD PRISM_MODES=STANDARD PRISM_SEEDS=10 ruby tools/harness/run_winrates.rb
    # old scenes that still move the chapter on a reboot save:
    python3 -I tools/audit/reboot_moves.py
