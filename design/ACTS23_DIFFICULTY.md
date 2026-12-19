# Acts II–III difficulty, measured with every battle fought (Claude, 2026-12-18)

Reuben: "Acts II–III with every battle actually fought ... get to it!" Until today the walks of Acts II–III auto-won
their battles. This page is the reboot's Chapters 5–12 played from the fought Act I's own end save, each battle run
through the real battle code. The Act I page is `design/ACT1_DIFFICULTY.md`; the win-rate tables for every boss are in
`design/DIFFICULTY_ALL_ACTS.md`.

## How it was measured

`RB_REAL=1 ACT1_FROM=act2` (`tools/harness/visual/rb_ch1/020_RealBattles.rb`, legs rb16–rb23 of `030_RebootActs23.rb`).
The engine's AI (skill 100) picks the player's moves; EXP, the level cap, level-up moves, evolutions, prize money and
the blackout fee are the game's own. The player it models, on Standard:

- fights every trainer on the road once (161 trainer fights, the named ones included) and four wild Pokémon on each
  new route;
- heals in every town and before each Warden, and buys Hyper Potions with what it has;
- has no held items and no TMs, and does not plan for a field or a boss;
- after a loss: blacks out, pays, fights six wild Pokémon, tries again. Four losses in a row is a **wall** (passed, so
  the rest can be measured).

Four full playthroughs, about 530 battles each:

| Run | Team | Party at the end (all Lv 70) |
|---|---|---|
| P2 | keeps its six from Act I | Venusaur, Raticate, Noctowl, Greedent, Spidops, Dachsbun |
| Q2 | keeps its six from Act I | Venusaur, Greedent, Woobat, Kingler, Thievul, Ariados |
| P3 | catches a clearly stronger wild species and benches its weakest (5 swaps) | Venusaur, Magmar, Orthworm, Cyclizar, Flamigo, Luxray |
| Q3 | the same (5 swaps) | Venusaur, Greedent, Flamigo, Cyclizar, Kingler, Ursaring |

This is the floor of sensible play, not a typical player: the win-rate test's *typical* team carries berries and
Leftovers and spends potions in battle. Read the two together.

The story's flow held in all four: 0 walk problems, every chapter step reached.

## Two engine bugs the fights found (both fixed before the numbers below)

1. **The AI could not attack a Pokémon with Wonder Guard.** It scored every damaging move as "will fail", so a route
   trainer's Shedinja beat six Pokémon. `~Prismfall Base Fixes/011_AI_WonderGuard.rb`.
2. **208 named trainers never saw the player.** The engine reads a trainer's sight range from the event's name
   (`Trainer(4)`); the builder gave a trainer with a name of its own that name alone. Every named trainer from Act II
   on (158 on the Acts II–III road, 50 in Acts IV–V) could be walked past. `mapgen/build.py` now appends the range to
   the built name; 79 maps rebuilt.

The second one was the level jump. With the trainers walked past, the party met each chapter's first boss 2–4 levels
under it (Daro: 48 against 49–52; Hollis: 55–56 against 56–59). With them fought, the party is at the cap for every
named fight in all four runs. No level or EXP number was changed for that.

## The road's ordinary trainers

First tries lost, the four runs together (before the fixes below):

| Ch | Cap | Road trainers | Lost on the first try | Walls | Blackouts a run |
|---|---|---|---|---|---|
| 5 | 44 | 25 | 1% | 0 | 4 |
| 6 | 48 | 16 | 1% | 0 | 7 |
| 7 | 52 | 15 | 10% | 0 | 9 |
| 8 | 55 | 15 | 1% | 0 | 4 |
| 9 | 59 | 20 | 3% | 1 | 7 |
| **10** | 63 | 18 | **37%** | 13 | 23 |
| **11** | 67 | 9 | **44%** | 6 | 19 |
| 12 | 70 | 24 | 10% | 1 | 7 |

By battle field: **Snowy Mountain 52%** (36 of 68), Stormfront 25%, Frozen Lake 27% (Anja's gym), Swamp 25%, and 0–7%
on the other fields with twenty fights or more. The party was 1–4 levels above these trainers when it lost.

The win-rate test says the same with a typical team (30 fights a cell): Styr 50%, Eskil 57%, Bjarne 67%, Dagny 83% on
the Snowy Mountain roads; road trainers of Chapters 9 and 12 on other fields, 100%. (`RT_*` in `winrates_reboot.rb`.)

**Cause.** On Snowy Mountain, Blizzard was ×1.5 as an Ice move and ×1.3 again as a wind move, and never missed, hail
or not. Every Ice Pokémon past Lv 55 learns it by level-up, so every ordinary trainer on Isenmar's roads carried a
110-power move at ×1.95 that could not miss, on top of same-type bonus. Two trainers also had five heavy hitters.

**Undone on 2026-12-19** (Reuben: "please do not nerf fights, let the trainers be difficult"): the field and both
teams are back as they were, so the first column of the table below is the game again. What was tried:

- Snowy Mountain: the gale's ×1.3 is for wind moves that are not Ice (Blizzard, Icy Wind, Mountain Gale keep the Ice
  ×1.5 alone), and Blizzard no longer never-misses without hail. It still never misses in hail, and hail still lasts
  longer here. `132_Field_SnowyMountain.rb`, `design/FIELDS.md`.
- Black Belt Styr (Frostfang Pass): four fighters, not five, and a Crabominable where the Galarian Darmanitan was
  (it took 65 of 145 knock-outs). Cool Trainer Eskil (the Thane's Sled-Road): four, not five (Beartic out). All three
  difficulty versions of each.

| Snowy Mountain road trainers | Before | After |
|---|---|---|
| Win-rate test, typical team (Styr / Eskil / Bjarne / Dagny / Hallvard / Thora / Halvar) | 50 / 57 / 67 / 83 / 87 / 90 / 97% | 95 / 93 / 93 / 93 / 92 / 98 / 98% (60 fights each) |
| Fought walk, first tries lost | 52% (68 fights) | 30% (30 fights: Chapters 10–11 fought again from the saves) |
| Fought walk, walls | 17 | 1 |

That put the ice roads level with the other themed roads. It is reverted: the ice roads are meant to bite.

## The named fights

Party at the cap in every case. "lost 4" = a wall. Runs in order P2 · Q2 · P3 · Q3.

| Ch | Fight | Cap | Their levels | Result |
|---|---|---|---|---|
| 5 | Roman, Sunbleach Flats (the story goes on) | 44 | 43–45 | lost · lost · lost · lost |
| 5 | **Warden Sahar** | 44 | 42–45 | lost 4 · lost 4 · lost 4 · lost 4 |
| 6 | Juno, Wormwood Lea | 48 | 43–45 | won · won · won · won (first try) |
| 6 | Vex, Mirefen Infirmary | 48 | 46–48 | lost 4 · won on try 3 · lost 4 · lost 4 |
| 6 | **Warden Corvin** | 48 | 46–49 | lost 4 · lost 4 · lost 4 · lost 4 |
| 7 | Daro, the Forge gate | 52 | 49–52 | lost 4 · lost 4 · lost 4 · lost 4 |
| 7 | **Warden Brann** | 52 | 50–53 | lost 4 · lost 4 · lost 4 · lost 4 |
| 7 | Reid's side story (goes on either way) | – | 47–49 | lost · won · won · lost |
| 8 | **Warden Kaito** | 55 | 53–56 | lost 4 · lost 4 · lost 4 · lost 4 |
| 9 | Hollis, the Vault | 59 | 56–59 | lost 4 · lost 4 · lost 4 · lost 4 |
| 9 | **Warden Juno** | 59 | 57–61 | won first try · lost 4 · won first try · lost 4 |
| 10 | **Warden Anja** | 63 | 61–65 | lost 4 · lost 4 · lost 4 · lost 4 |
| 10 | Kyogre, the Ice Vault (Lv 66) | 67 | 66 | won on try 2 in all four |
| 11 | Dr. Solis, the Windcutter | 67 | 64–67 | lost 4 · lost 4 · lost 4 · lost 4 |
| 11 | Mila's side story (goes on either way) | – | 62–65 | won · lost · won · lost |
| 11 | **Warden Odessa** | 67 | 65–69 | lost 4 · lost 4 · lost 4 · lost 4 (3–6 turns each) |
| 12 | **Warden Ilsa** | 70 | 68–72 | lost 4 · lost 4 · lost 4 · lost 4 |

Seven of eight Wardens were never beaten: 0 wins in 112 fights. That matches the win-rate test, where a typical team
on Standard beats a Warden 0–7% of the time and a prepared one 57–100% (Sahar 20%, Kaito 3%, Anja 23%:
`DIFFICULTY_ALL_ACTS.md`). A stronger species list did not change it (P3 and Q3 against P2 and Q2): the Wardens are
beaten by a plan for their field, not by levels. **Nothing was changed on any boss** ("they are meant to be hard").

Daro, Hollis and Dr. Solis are the same: story bosses with six, Warden-grade, 0 wins in 48 fights. They are not
optional and the story does not go on if they are lost. They stay as they are; they are listed here so it is a known
choice and not a surprise.

## Money

The engine's blackout fee is the highest level × a badge multiplier that stops growing at eight badges: about $7,500
a loss at Lv 63, as much as four road trainers pay. The Wardens are built to be lost to, so the fee emptied the
wallet: every run left Scaldwater's Mart (Chapter 7) with $1,700–$15,800 after having $29,000–$42,000 in Mirefen, had
under $6,800 in 31 of its 36 town visits from there to Verdigris, and ended 19 of the 32 chapters played at $0.

**Changed:** a blackout now takes the engine's fee or a share of the money carried, whichever is less: Casual 5%,
Standard 10%, Hard the engine's fee as it was. Four losses in a row leave two thirds of the wallet on Standard.
`Prismfall Core/054_BlackoutFee.rb`, `DIFFICULTIES[...][:blackout_share]`.

## What was not changed, and what is still open

- Wardens and story bosses on Standard and Hard: untouched.
- The fought walk has not been run end to end again with the fee cap and the ice-road fixes together; Chapters 10–11
  were fought again (twice, two runs each) for the ice roads.
- Act I's page (12-16) was measured before the two engine fixes above and with the AI's own switching. Two fresh
  fought runs of Act I on the current build ended with all four Leaders as walls and the party at the cap; that page's
  road numbers have not been redone.
- Acts IV–V are not built for the reboot, so they have no fought walk.
- The model player now catches upgrades (`RB_UPGRADE`, on by default); `RB_UPGRADE=0` is the fixed six.
