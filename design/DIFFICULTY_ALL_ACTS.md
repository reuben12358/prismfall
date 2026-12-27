# Difficulty, all five acts (2026-12-21; first written 2026-12-16)

> **2026-12-27: these win rates are out of date.** The "prepared" team was built from the old story's list of Pokemon, so it had some the
> player can't have yet (a Gyarados for Gym 1). Measured again with what a save can really hold: `design/HARD_ROLES.md`.

> **PARTLY STALE (2026-12-26).** Rows that name the cast before the December reboot, and every row measured before the boss AI's second-best pick moved to Standard (2026-12-21), need measuring again. See `CANON.md` at the repository root.


Reuben asked for the Act I analysis (`design/ACT1_DIFFICULTY.md`) to be carried through Acts II–V, with every boss
fight in it and not only the Wardens. This is that: the level ramp, the EXP a player earns on the way, and the win
rate of every Warden, rival, villain, wild boss, Festival and finale fight.

**2026-12-21: every fight re-run with the boss AI** (`plugins/Prismfall Bosses/010_Bosses_TrainerAI.rb`; Reuben:
"yep go for it"). On Standard and Hard, Wardens, story bosses and wild bosses now always take their top-scoring move,
think one turn ahead, use priority when they are about to faint, and pick replacements by speed and knockouts. Hard
adds switch prediction. Casual keeps Essentials' AI. **Later the same day the random second-best move (a quarter of the
time) moved from Hard to Standard** (Reuben: "put the random into standard"); the tables below were measured before
that, with the random pick on Hard, so the Standard and Hard prepared columns want a re-run. The reboot's
Act IV–V story fights are in the tables now, and a **Hard, prepared** column is new.

## What could and could not be measured

- **Act I was walked for real** in 2026-12 (every battle fought, `RB_REAL=1`). The rest uses the simulator (the real
  battle code, an AI on each side), a static audit of every map's levels, and an EXP model.
- **Two stories are in the tables.** The reboot's fights (Roman, Juno, Vex, Daro, Hollis, Tessa, Solis, Ilana, Kael,
  Yrsa, Orin, the tag battle, the Eighteen, the Trio Keepers) and the old story's (Kestrel K3–K9, Marchetti, Kroll,
  Quent, Brother Wick, the Mourner, Mother Gutter, Rowe, the Festival and its hijacks, the legends). Both sets'
  trainers are still referenced by the game's maps and plugins. The Wardens, the Festival and the level caps are shared.
- **The simulator's player is an AI.** It does not scout, does not plan a counter-team and wastes turns a person would
  not. Read its win rate as "how often a team wins without a plan", not as a person's odds. It also rarely switches
  out of a bad matchup (3 of 81 spots in one measurement), so the Hard bosses' switch prediction shows less here than
  it will against a person.
- **Two teams.** *Typical*: the starter at the level cap and five catches 1–3 levels under it, picked from that
  stretch's wild tables with no thought for the foe. *Prepared*: six at the cap, chosen against the foe.
  Standard and Hard cells are 30 fights (10 seeds for each starter), good to about ±9 points; the Casual column is 15
  fights (5 seeds each), about ±12 points. The six Arceus rows are 15 fights a cell. Act I's side fights have no
  prepared column: they were measured with the team the road gives. Hard forbids the Bag in trainer battles, so the
  Hard column has no healing items.
- **Caps.** Each fight is fought at the cap in force (`WRB.rekey` in `tools/harness/winrates_reboot.rb`). The
  Festival's bracket, final and hijack are fought at 95, the Festival's enforced rule, although the foes' aces are
  96–100.

## The level ramp

`tools/audit/level_ramp.py` reads every map's wild levels and trainer aces, by badge and by distance from the start.

- 390 maps have wild Pokémon or trainers (222 on 2026-12-16). **No map in any act jumps more than 4 levels over the map
  before it**, and no map's own trainers are spread over more than 8.
- Acts II–V are a staircase: inside one badge's stretch the route trainers share an ace near the cap and the wild
  Pokémon sit in a narrow band; each new badge lifts both by 3–4.
- Seven maps have a trainer over the cap. One is a story boss, as the Wardens are: the Drowned Cathedral (Vex,
  Chapter 16, 87 at cap 85). Six need a look: Darkglass Mine B1F (79 at 78), Cogsworth and the Strade Works Foundry
  Floor (84 at 82), the Gloaming (90 at 88), the Coronation Road (96 at 95) and the Temple-Arena of the Blessing (100
  at 95). Two post-game sea
  maps (905 Shardfall Isles, 901 Hallow Strait Seabed) have wild Pokémon up to 99 under the cap of 95. Post-game, not
  touched.

## The EXP a player earns

`tools/audit/exp_budget.py`: six Pokémon, every route and gym trainer fought once, four wild knockouts a map, the
Exp. All from Larch, no grinding.

| Badges | Cap | Team enters at | Team reaches the gym at | Route trainers' aces | Warden |
|---|---|---|---|---|---|
| 0 | 25 | 5.0 | 19.0 | 5-20 | 22-25 |
| 1 | 30 | 21.2 | 30.0 | 23-29 | 28-30 |
| 2 | 35 | 31.0 | 35.0 | 28-33 | 33-35 |
| 3 | 40 | 35.8 | 40.0 | 34-39 | 38-40 |
| 4 | 44 | 41.0 | 44.0 | 40-42 | 42-45 |
| 5 | 48 | 44.2 | 48.0 | 44-48 | 46-49 |
| 6 | 52 | 48.0 | 52.0 | 48-52 | 50-53 |
| 7 | 55 | 52.0 | 55.0 | 49-52 | 53-56 |
| 8 | 59 | 55.0 | 59.0 | 56-59 | - |
| 9 | 63 | 59.0 | 63.0 | 60-62 | 61-65 |
| 10 | 67 | 63.0 | 67.0 | 63-67 | 65-69 |
| 11 | 70 | 67.0 | 70.0 | 65-69 | 68-72 |
| 12 | 74 | 70.0 | 74.0 | 69-73 | 72-76 |
| 13 | 78 | 74.0 | 78.0 | 73-79 | 76-81 |
| 14 | 82 | 78.0 | 82.0 | 78-84 | 80-85 |
| 15 | 85 | 82.0 | 85.0 | 80-87 | 84-88 |
| 16 | 88 | 85.0 | 88.0 | 83-90 | 87-91 |
| 17 | 90 | 88.0 | 90.0 | 87-90 | 90-94 |
| 18 | 95 | 90.0 | 95.0 | 88-100 | - |
| 19 | 95 | 95.0 | 95.0 | - | - |


From Gym 2 on the whole team is at the cap before the Warden, without grinding. Only Gym 1 is reached short (19.0
against 25), which the real walk also showed. So in Acts II–V the *prepared* column's levels (six at the cap) are what
a thorough player really has; what the typical team lacks is the plan, not the levels.

The Wardens' aces sit over the cap on purpose (`design/LEVEL_CURVE.md`: +1 Sahar to Kaito, +2 Juno to Bastian, +3
Ysolde to Celestine, +4 Sigrun).

## Every boss fight

Win rate, then the wins for the Grass, Fire and Water starter (of 10 on Standard and Hard, of 5 on Casual). "Cap" is
the level cap the fight is fought under, "Foe ace" the foe's highest level (blank for a wild boss).
Standard here is from before the Wardens' and the story's aces became bosses on Standard (see "What was changed").

### Act I (Gyms 1-4; caps 25, 30, 35, 40)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Hard, prepared | Casual, typical |
|---|---|---|---|---|---|---|
| Ch1 Reid on the pier (Lillipup 5; the starter alone; the story goes on if you lose) |  |  | 63% (G8 F10 W1) | - | - | 100% (G5 F5 W5) |
| Ch1 Juno's spar on Windfall Row (optional; team of three at 8) |  |  | 97% (G10 F10 W9) | - | - | 100% (G5 F5 W5) |
| Ch1 #8 the orchard Heracross (boss, Lv 10; team of three at 9) |  |  | 23% (G6 F1 W0) | - | - | 73% (G5 F4 W2) |
| Gym 1 Dorian (Grand Stage, single): typical team (cap 25, catches 1-3 under) | 25 | 25 | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 100% (G5 F5 W5) |
| Tessa on the Grey Saltings (cap 30, straight after Gym 1: a team still at 25) |  |  | 23% (G2 F3 W2) | - | - | 93% (G5 F5 W4) |
| Ch2 #9 the salt-pans' wild pair (Drifloon 25 + Grimer 27; team at 25) |  |  | 100% (G10 F10 W10) | - | - | 100% (G5 F5 W5) |
| Ch2 #13 the Dyers' Ford Ariados (boss, Lv 27; team at 26) |  |  | 100% (G10 F10 W10) | - | - | 100% (G5 F5 W5) |
| Reid at Briarwick's gate (cap 30, after Gym 1) |  |  | 87% (G10 F7 W9) | - | - | 100% (G5 F5 W5) |
| Gym 2 Tamsin (Silkwood, double): typical team (cap 30, catches 1-3 under) | 30 | 30 | 0% (G0 F0 W0) | 7% (G0 F1 W1) | 0% (G0 F0 W0) | 93% (G5 F5 W4) |
| Ch3 the Rimewood herd beside Mila (Snover 30 + Beartic 32; team at 31) |  |  | 100% (G10 F10 W10) | - | - | 100% (G5 F5 W5) |
| Ch3 #15 the Gullcry Kilowattrel (boss, Lv 32; team at 33) |  |  | 100% (G10 F10 W10) | - | - | 93% (G5 F5 W4) |
| Ch3 #17 Burglar Corvo in the Gullcry Caves (team at 33) |  |  | 100% (G10 F10 W10) | - | - | 100% (G5 F5 W5) |
| Ch3 #4 the poachers, a double (Sailor Corran + Biker Dace; team at 34) |  |  | 97% (G10 F9 W10) | - | - | 100% (G5 F5 W5) |
| Ch3 #16 the slipway's wild pair (Lanturn 33 + Electrode 33; team at 34) |  |  | 97% (G10 F10 W9) | - | - | 93% (G5 F5 W4) |
| Gym 3 Marisol (Water Surface, single): typical team (cap 35, catches 1-3 under) | 35 | 35 | 0% (G0 F0 W0) | 3% (G0 F1 W0) | 0% (G0 F0 W0) | 100% (G5 F5 W5) |
| Ch4 Plate Vault 952: Ilana + Vex, beside Rook (team at 40; the story goes on if you lose) |  |  | 73% (G6 F9 W7) | - | - | 100% (G5 F5 W5) |
| Gym 4 Rook (Neon Grid, single): typical team (cap 40, catches 1-3 under) | 40 | 40 | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 80% (G4 F5 W3) |

### Act II (Gyms 5-8; caps 44, 48, 52, 55)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Hard, prepared | Casual, typical |
|---|---|---|---|---|---|---|
| Ch5 Roman's wall, Sunbleach Flats (Desert; the story goes on if you lose) | 44 | 45 | 7% (G0 F1 W1) | 83% (G7 F9 W9) | 67% (G5 F7 W8) | 100% (G5 F5 W5) |
| Gym 5 Sahar (DESERT) | 44 | 45 | 3% (G0 F1 W0) | 43% (G4 F5 W4) | 0% (G0 F0 W0) | 93% (G4 F5 W5) |
| Ch6 Juno on Wormwood Lea (Swamp; the story goes on if you lose) | 48 | 45 | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G5 F5 W5) |
| Ch6 Vex at the Mirefen Infirmary (Corrosive Mire) | 48 | 48 | 43% (G4 F3 W6) | 100% (G10 F10 W10) | 93% (G8 F10 W10) | 87% (G5 F5 W3) |
| Gym 6 Corvin (CORROSIVE_MIRE, double) | 48 | 49 | 0% (G0 F0 W0) | 83% (G9 F7 W9) | 30% (G4 F1 W4) | 93% (G4 F5 W5) |
| Ch7 Daro at the Forge gate (Volcanic) | 52 | 52 | 33% (G3 F1 W6) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 93% (G4 F5 W5) |
| Gym 7 Brann (VOLCANIC) | 52 | 53 | 0% (G0 F0 W0) | 57% (G7 F5 W5) | 3% (G0 F0 W1) | 93% (G4 F5 W5) |
| Ch7 side story: Reid's five (Lv 49) and Daro's squad (Volcanic; scripted to go on either way) | 55 | 49 | 70% (G6 F7 W8) | 70% (G6 F7 W8) | 83% (G9 F8 W8) | 73% (G3 F4 W4) |
| Gym 8 Kaito (COLOSSEUM) | 55 | 56 | 0% (G0 F0 W0) | 7% (G1 F1 W0) | 0% (G0 F0 W0) | 87% (G4 F5 W4) |
| K3 Kestrel (Ossuary exit, Desert) | 48 | 45 | 20% (G0 F5 W1) | 87% (G8 F10 W8) | 53% (G4 F6 W6) | 100% (G5 F5 W5) |
| J2 Juno (Mirefen stilt-walk, Corrosive Mire) | 48 | 48 | 60% (G6 F6 W6) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G5 F5 W5) |
| Ch7 Brother Wick (Hollow Cathedral) | 48 | 49 | 30% (G3 F4 W2) | 77% (G9 F9 W5) | 77% (G10 F9 W4) | 100% (G5 F5 W5) |
| Ch8 Dr. Quent (Volcanic) | 52 | 54 | 7% (G1 F0 W1) | 20% (G3 F1 W2) | 13% (G2 F0 W2) | 100% (G5 F5 W5) |
| Ch9 the Mourner (Colosseum; Trevenant boss) | 55 | 60 | 0% (G0 F0 W0) | 33% (G5 F4 W1) | 23% (G3 F1 W3) | 93% (G5 F5 W4) |
| K4 Kestrel (Ironreach Open final, Colosseum) | 55 | 54 | 0% (G0 F0 W0) | 17% (G2 F1 W2) | 3% (G0 F0 W1) | 93% (G4 F5 W5) |

### Act III (Gyms 9-12; caps 59, 63, 67, 70)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Hard, prepared | Casual, typical |
|---|---|---|---|---|---|---|
| Ch9 the siege: Hollis at the Vault (Meadow) | 59 | 59 | 17% (G1 F2 W2) | 90% (G8 F10 W9) | 87% (G8 F10 W8) | 87% (G4 F4 W5) |
| Ch9 the siege: Roman at the gates (City) | 59 | 59 | 20% (G1 F1 W4) | 90% (G8 F9 W10) | 80% (G5 F10 W9) | 80% (G3 F4 W5) |
| Gym 9 Juno (FLOWER_GARDEN) | 59 | 61 | 33% (G5 F3 W2) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G5 F5 W5) |
| Ch10 Tessa's split, the Whalebone Road (Snowy Mountain; the story goes on if you lose) | 63 | 61 | 47% (G4 F5 W5) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 87% (G4 F5 W4) |
| Gym 10 Anja (FROZEN_LAKE) | 63 | 65 | 3% (G0 F0 W1) | 43% (G1 F5 W7) | 17% (G2 F2 W1) | 80% (G3 F4 W5) |
| Ch12 Kyogre, Isenmar (Frozen Lake -> Water Surface; cap 55) | 67 | - | 0% (G0 F0 W0) | 17% (G2 F3 W0) | 7% (G0 F2 W0) | 80% (G4 F3 W5) |
| Ch11 Dr. Solis on the Windcutter (Mountain) | 67 | 67 | 3% (G0 F1 W0) | 100% (G10 F10 W10) | 97% (G10 F10 W9) | 80% (G4 F4 W4) |
| Ch11 side story: Mila's five (Lv 64) and Vex on the Spire roof (Stormfront; goes on either way) | 67 | 65 | 77% (G7 F9 W7) | 77% (G7 F9 W7) | 30% (G2 F4 W3) | 93% (G4 F5 W5) |
| Gym 11 Odessa (STORMFRONT, double) | 67 | 69 | 3% (G0 F0 W1) | 80% (G6 F8 W10) | 33% (G2 F5 W3) | 87% (G4 F5 W4) |
| Gym 12 Ilsa (MINDSCAPE) | 70 | 72 | 7% (G0 F1 W1) | 63% (G7 F7 W5) | 13% (G2 F1 W1) | 80% (G5 F3 W4) |
| Ch10 Loyal Three 1/3 Okidogi, with the Ogre (Bleed) | 59 | - | 27% (G2 F3 W3) | 90% (G9 F9 W9) | 43% (G1 F6 W6) | 100% (G5 F5 W5) |
| Ch10 Loyal Three 2/3 Munkidori, with the Ogre (Bleed) | 59 | - | 90% (G9 F9 W9) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G5 F5 W5) |
| Ch10 Loyal Three 3/3 Fezandipiti, with the Ogre (Bleed) | 59 | - | 83% (G10 F7 W8) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G5 F5 W5) |
| Ch10 Loyal Three 1/3 Okidogi, alone (:hesitate) | 59 | - | 27% (G3 F1 W4) | 90% (G10 F8 W9) | 23% (G1 F2 W4) | 100% (G5 F5 W5) |
| Ch10 Loyal Three 3/3 Fezandipiti, alone (:hesitate) | 59 | - | 77% (G8 F6 W9) | 100% (G10 F10 W10) | 93% (G9 F9 W10) | 100% (G5 F5 W5) |
| K5 Kestrel (Skyreach, Stormfront) | 67 | 68 | 0% (G0 F0 W0) | 57% (G6 F3 W8) | 57% (G6 F3 W8) | 80% (G4 F5 W3) |
| Ch12 Marchetti (Stormfront; Mega Manectric) | 67 | 69 | 0% (G0 F0 W0) | 20% (G2 F3 W1) | 20% (G2 F2 W2) | 60% (G2 F4 W3) |
| Ch13 Kroll (Mindscape; Mega Sharpedo) | 70 | 74 | 0% (G0 F0 W0) | 10% (G1 F0 W2) | 3% (G0 F0 W1) | 93% (G4 F5 W5) |

### Act IV (Gyms 13-16; caps 74, 78, 82, 85)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Hard, prepared | Casual, typical |
|---|---|---|---|---|---|---|
| Ch13 Ilana at the Forge (Volcanic) | 74 | 79 | 0% (G0 F0 W0) | 43% (G4 F4 W5) | 37% (G4 F3 W4) | 100% (G5 F5 W5) |
| Gym 13 Bastian (CRYSTAL_CAVERN) | 74 | 76 | 3% (G0 F0 W1) | 77% (G8 F8 W7) | 57% (G7 F5 W5) | 100% (G5 F5 W5) |
| Ch14 Marchetti (Dark Crystal; Mega Houndoom) | 78 | 78 | 3% (G0 F0 W1) | 13% (G1 F2 W1) | 20% (G0 F2 W4) | 80% (G3 F4 W5) |
| K6 Kestrel (Gravenmoor, Hollow Cathedral) | 78 | 77 | 7% (G0 F0 W2) | 87% (G8 F8 W10) | 73% (G7 F7 W8) | 93% (G5 F4 W5) |
| Ch14 Groudon, the Undersands (Desert; cap 67) | 78 | - | 0% (G0 F0 W0) | 3% (G0 F1 W0) | 7% (G1 F0 W1) | 93% (G4 F5 W5) |
| Ch14 Juno in the Hollow Cathedral (Ruin Route; rebuilt 12-22) | 78 | 80 | - | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 93% (G4 F5 W5) |
| Gym 14 Ysolde (HOLLOW_CATHEDRAL) | 78 | 81 | 3% (G0 F1 W0) | 43% (G4 F7 W2) | 13% (G1 F1 W2) | 87% (G4 F5 W4) |
| Ch15 Giratina, Reverse Depths (Inverse; cap 71) | 82 | - | 3% (G0 F1 W0) | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 100% (G5 F5 W5) |
| Ruin R1 Giratina-Origin trial (Inverse; cap 71; the AI never holds back: the :overpowered road) | 82 | - | 43% (G4 F4 W5) | 27% (G3 F2 W3) | 0% (G0 F0 W0) | 100% (G5 F5 W5) |
| Ch15 Roman at the Cogworks (Factory; the story goes on if you lose) | 82 | 84 | 3% (G1 F0 W0) | 77% (G7 F7 W9) | 50% (G2 F4 W9) | 80% (G4 F3 W5) |
| Ch13 Ilana at the Forge, Ruin Route (Volcanic; 12-22) | 74 | 79 | - | 3% (G0 F0 W1) | 0% (G0 F0 W0) | - |
| Ch15 Hollis and Roman, Ruin Route (Factory, double; 12-22) | 82 | 84 | - | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 93% (G4 F5 W5) |
| Ch15 Hollis and Roman (Factory, double; without the Ruin rules) | 82 | 84 | 7% (G0 F2 W0) | 53% (G5 F7 W4) | 37% (G2 F4 W5) | 93% (G4 F5 W5) |
| Ch15 Hollis and Magnus (Factory, double) | 82 | 84 | 3% (G1 F0 W0) | 93% (G10 F10 W8) | 87% (G10 F9 W7) | 67% (G3 F4 W3) |
| Gym 15 Magnus (FACTORY) | 82 | 85 | 0% (G0 F0 W0) | 20% (G4 F1 W1) | 7% (G0 F1 W1) | 73% (G3 F5 W3) |
| Ch16 Zekrom, the Cogsworth Engine (Factory -> Scrapyard; cap 75) | 85 | - | 0% (G0 F0 W0) | 77% (G6 F8 W9) | 23% (G1 F1 W5) | 73% (G5 F4 W2) |
| Ch16 Vex in the Drowned Cathedral (New Moon) | 85 | 87 | 0% (G0 F0 W0) | 77% (G8 F7 W8) | 43% (G5 F3 W5) | 87% (G4 F4 W5) |
| Ch16 Roman and Tessa (New Moon, double; Ruin Route; rebuilt 12-22) | 85 | 87 | - | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 93% (G4 F5 W5) |
| Ch16 Reid and Mila (New Moon, double; Ruin Route; rebuilt 12-22) | 85 | 86 | - | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 100% (G5 F5 W5) |
| Gym 16 Nyx (NEW_MOON, double) | 85 | 88 | 0% (G0 F0 W0) | 77% (G8 F7 W8) | 23% (G2 F1 W4) | 87% (G5 F4 W4) |
| Trio Keeper of Knowledge | 88 | 85 | 3% (G0 F0 W1) | 83% (G9 F7 W9) | 80% (G8 F9 W7) | 93% (G5 F5 W4) |
| Trio Keeper of Emotion | 88 | 85 | 3% (G0 F1 W0) | 87% (G8 F8 W10) | 60% (G5 F6 W7) | 80% (G4 F3 W5) |
| Trio Keeper of Willpower | 88 | 85 | 10% (G0 F1 W2) | 83% (G9 F7 W9) | 33% (G4 F2 W4) | 93% (G4 F5 W5) |
| Trio Keeper of Knowledge (Ruin Route) | 88 | 87 | 10% (G0 F1 W2) | 87% (G8 F9 W9) | 43% (G4 F4 W5) | 100% (G5 F5 W5) |
| Trio Keeper of Emotion (Ruin Route) | 88 | 87 | 7% (G0 F0 W2) | 90% (G10 F7 W10) | 77% (G9 F7 W7) | 100% (G5 F5 W5) |
| Trio Keeper of Willpower (Ruin Route) | 88 | 87 | 3% (G0 F0 W1) | 87% (G10 F8 W8) | 43% (G5 F4 W4) | 80% (G3 F5 W4) |
| Ch17 Mother Gutter's Ledger (Corrosive Mire) | 85 | 83 | 27% (G3 F4 W1) | 100% (G10 F10 W10) | 90% (G10 F10 W7) | 93% (G5 F5 W4) |
| Ch17 the barricade: PC + Mother Gutter vs Mallory + Kade (Corrosive Mire) | 85 | 82 | 93% (G9 F10 W9) | 100% (G10 F10 W10) | 87% (G8 F8 W10) | 100% (G5 F5 W5) |
| Ch17 Kroll (Sun Court, Cave; Mega Sharpedo) | 85 | 87 | 0% (G0 F0 W0) | 67% (G8 F5 W7) | 53% (G5 F5 W6) | 60% (G3 F2 W4) |
| Ch17 Quent (Sun Court, Cave; Mega Metagross) | 85 | 87 | 0% (G0 F0 W0) | 63% (G7 F6 W6) | 23% (G2 F3 W2) | 67% (G4 F3 W3) |
| Ch17 the Terrace Warden (Underwater) | 88 | 83 | 87% (G9 F9 W8) | 97% (G9 F10 W10) | 83% (G9 F7 W9) | 100% (G5 F5 W5) |

### Act V (Gyms 17-18, the Festival; caps 88, 90, 95)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Hard, prepared | Casual, typical |
|---|---|---|---|---|---|---|
| Ch18 Thornguard Captain Rowe (Fairy Tale) | 88 | 87 | 93% (G8 F10 W10) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G5 F5 W5) |
| K7 Kestrel (Gloaming, Fairy Tale) | 88 | 89 | 0% (G0 F0 W0) | 60% (G4 F7 W7) | 47% (G3 F5 W6) | 80% (G4 F5 W3) |
| Gym 17 Celestine (FAIRY_TALE, double) | 88 | 91 | 0% (G0 F0 W0) | 83% (G6 F9 W10) | 33% (G5 F3 W2) | 93% (G5 F4 W5) |
| Ch18 Ember-Marshal Kael (Glass Dunes) | 90 | 91 | 33% (G3 F4 W3) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 67% (G3 F2 W5) |
| Ch18 Flood-Marshal Yrsa (Glass Dunes) | 90 | 92 | 37% (G3 F5 W3) | 93% (G8 F10 W10) | 100% (G10 F10 W10) | 93% (G5 F4 W5) |
| Ch19 the lines: PC + Sigrun vs the Thane's Hirdmen (Frozen Lake) | 90 | 90 | 23% (G2 F4 W1) | 97% (G10 F10 W9) | 17% (G1 F2 W2) | 100% (G5 F5 W5) |
| Ch19 the lines: PC + Marisol vs the Ember-Riders (Desert) | 90 | 90 | 33% (G2 F3 W5) | 100% (G10 F10 W10) | 80% (G10 F6 W8) | 100% (G5 F5 W5) |
| Ch19 the lines: PC + Sigrun vs the mixed pair (Bleed) | 90 | 90 | 67% (G6 F6 W8) | 97% (G10 F10 W9) | 53% (G6 F5 W5) | 100% (G5 F5 W5) |
| Ch19 the Dominar's Toll (Mountain) | 90 | 90 | 37% (G3 F3 W5) | 97% (G9 F10 W10) | 73% (G8 F4 W10) | 93% (G4 F5 W5) |
| Gym 18 Sigrun (DRAGONS_DEN) | 90 | 94 | 3% (G0 F0 W1) | 10% (G1 F0 W2) | 0% (G0 F0 W0) | 93% (G5 F5 W4) |
| Ch20 Grounds Ladder rung 12, Cantor Anselm (Hollow Cathedral) | 95 | 95 | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G10 F10 W10) | 100% (G5 F5 W5) |
| Ch20 Grounds Ladder rung 6, Wyrm Rider Tova (Dragon's Den) | 95 | 94 | 63% (G4 F7 W8) | 100% (G10 F10 W10) | 97% (G10 F9 W10) | 100% (G5 F5 W5) |
| J4 Juno (Festival R16, Prism Arena) | 95 | 96 | 10% (G2 F0 W1) | 97% (G10 F9 W10) | 97% (G9 F10 W10) | 93% (G5 F5 W4) |
| K8 Kestrel (Festival SF, Prism Arena) | 95 | 98 | 0% (G0 F0 W0) | 67% (G7 F6 W7) | 43% (G5 F3 W5) | 80% (G3 F5 W4) |
| K9 Kestrel, fallen (Festival SF, Prism Arena) | 95 | 98 | 0% (G0 F0 W0) | 30% (G3 F3 W3) | 33% (G3 F3 W4) | 67% (G4 F3 W3) |
| Final: Valen (Prism Arena; Mega Gallade) | 95 | 100 | 0% (G0 F0 W0) | 3% (G0 F1 W0) | 10% (G1 F0 W2) | 67% (G2 F4 W4) |
| Hijack: Voss (Prism Arena; Mega Ampharos) | 95 | 100 | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 27% (G1 F3 W0) |
| Hijack: Voss, the conduit live (Kestrel fallen, :let_go: NULL regenerates on bar 3) | 95 | 100 | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 7% (G1 F0 W1) | 40% (G1 F3 W2) |
| Hijack (Ruin): Gilded King Aurelius (Prism Arena) | 95 | 100 | 0% (G0 F0 W0) | 3% (G0 F1 W0) | 13% (G1 F1 W2) | 60% (G2 F5 W2) |
| Hijack: Quent (Prism Arena; Mega Metagross) | 95 | 99 | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 3% (G0 F0 W1) | 40% (G1 F2 W3) |
| Ch17 Ilana on the Cloister steps, Ruin Route (Fairy Tale; 12-22) | 88 | 90 | - | 7% (G0 F2 W0) | 0% (G0 F0 W0) | - |
| Ch19 Hollis and Astrid at the Eighteen Gates, Ruin Route (Mountain, double; 12-22) | 95 | 96 | - | 0% (G0 F0 W0) | 0% (G0 F0 W0) | - |
| Ch19 Juno at the Eighteen Gates, Ruin Route (Mountain; 12-22) | 95 | 96 | - | 10% (G0 F2 W1) | 3% (G0 F1 W0) | - |
| Ch19 Harlan and Zygarde Complete, Ruin Route (Prism Arena; 12-22) | 95 | 100 | - | 0% (G0 F0 W0) | 0% (G0 F0 W0) | - |
| Ch20 Ruin Route: Tessa and Mila (Prism Arena, double) | 95 | 98 | 23% (G1 F4 W2) | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 93% (G5 F5 W4) |
| Ch20 Ruin Route: Reid and Roman (Prism Arena, double) | 95 | 99 | 7% (G1 F1 W0) | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 87% (G4 F4 W5) |
| Ch20 the tag battle: Reid beside you vs Dr. Solis and Ilana (Prism Arena) | 95 | 100 | 3% (G1 F0 W0) | 17% (G3 F1 W1) | 3% (G0 F0 W1) | 73% (G4 F4 W3) |
| Ch20 Director Orin (Prism Arena) | 95 | 100 | 0% (G0 F0 W0) | 30% (G4 F0 W5) | 17% (G2 F2 W1) | 87% (G5 F3 W5) |
| Ch20 Director Orin, Ruin Route (Prism Arena) | 95 | 100 | 3% (G0 F0 W1) | 13% (G1 F2 W1) | 0% (G0 F0 W0) | 80% (G5 F3 W4) |
| Ch20 the Eighteen: Arceus of the Tide (no field) | 95 | 100 | 0% (G0 F0 W0) | 23% (G1 F4 W2) | 0% (G0 F0 W0) | 87% (G4 F5 W4) |
| Ch20 the Eighteen: Arceus of the Eclipse (no field) | 95 | 100 | 0% (G0 F0 W0) | 10% (G0 F2 W1) | 0% (G0 F0 W0) | 87% (G5 F4 W4) |
| Ch20 the Eighteen: Arceus of the Dawn (no field) | 95 | 100 | 0% (G0 F0 W0) | 3% (G0 F1 W0) | 0% (G0 F0 W0) | 80% (G5 F4 W3) |
| True Finale: Arceus, Bound, 6 bars, every Warden releases (Prism Arena, gym order; cap 100) | 100 | - | 0% (G0 F0 W0) | 7% (G1 F0 W0) | 0% (G0 F0 W0) | - |
| True Finale: Arceus, Bound, one Warden in three refuses (a forced lock every bar) | 100 | - | 0% (G0 F0 W0) | 33% (G3 F1 W1) | 7% (G0 F1 W0) | - |
| True Finale: Arceus, Miscalibrated, 5 bars (TELEMETRY_SABOTAGED) | 100 | - | 0% (G0 F0 W0) | 13% (G0 F0 W2) | 20% (G2 F1 W0) | - |
| True Finale: Arceus, Gilded, 6 bars; the last refills 3x, then the Gilded Chain (a 'win' = the binding) | 100 | - | 7% (G0 F0 W1) | 20% (G1 F2 W0) | 20% (G2 F1 W0) | - |
| True Finale: Arceus, War (resonance <= -6), 7 bars, every lock forced, the seventh the Legend Plate | 100 | - | 7% (G1 F0 W0) | 20% (G1 F1 W1) | 0% (G0 F0 W0) | - |
| True Finale (Ruin): Arceus, Judgment, 7 bars, every lock forced, Giratina-Origin at your side | 100 | - | 13% (G2 F0 W0) | 33% (G2 F1 W2) | 0% (G0 F0 W0) | - |

**The Ruin Route's rows are with its rules on** (Bosses 134, 2026-12-22, night: "dont ease trainers on ruin route"; every
rule and what a planned team does there: `design/RUIN_ROUTE.md`). Casual has none of the rules. The two typical-team numbers
left in Chapter 20's Ruin rows are from before them. The early fights with later characters are in `design/EARLY_FACES.md`.

No battle raised an error. One did before this run: every double started with two trainers and no version numbers
(Ch3's poachers, and the same form at Ch17's barricade, Underveil, the Cragholm mine and two game-over
fights) stopped with a
NoMethodError in the fights-you-may-not-lose wrapper (Core 058) before the battle began. Fixed on 2026-12-21, with a
check in `tools/harness/run_break_guards.rb`. Ruin R1's trial ends when the player holds back; the AI never does, so
that row is not a difficulty reading.

## What the numbers say

**Standard, without a plan, loses to every Warden**: 0–7% at 17 of 18 gyms (Juno, Gym 9, is 33%). The same holds for
the main villains and legend bosses from Act III on. That is the intended design (Reuben: "they are meant to be
hard").

**Standard, with a plan, splits three ways:**

- Won most of the time (70% or more): Corvin, Juno, Odessa, Bastian, Nyx, Celestine; Kestrel K3, K6; Juno J2, J4, on
  Wormwood Lea and in the Hollow Cathedral; Brother Wick; the Loyal Three; Zekrom; the Trio Keepers; Roman (Ch5,
  Ch15), Vex (Ch6, Ch16), Daro, Hollis and Roman at the siege, Tessa (Ch10), Dr. Solis, Hollis and Magnus, Kael, Yrsa; the two side stories; the rest of Chapters 17–19's story fights and the Grounds Ladder.
- A coin toss (25–69%): Sahar, Brann, Anja, Ilsa, Ysolde; the Mourner, Kestrel K5, K7, K8, K9; Ilana (Ch13); Hollis
  and Roman (Ch15); Kroll and Quent at the Sun Court; Tessa and Mila (Ruin Route); Orin; two of the Arceus routes.
- Rarely won even prepared (under 25%): **Dorian, Tamsin, Marisol, Rook** (0–7%), **Kaito** 7%, **Magnus** 20%,
  **Sigrun** 10%; Quent (Ch8) 20%, Kestrel K4 17%, Marchetti 13–20%, Kroll (Ch13) 10%; Kyogre 17%, Groudon 3%,
  Giratina 0%; **Valen** 3%, the hijack (Voss 0%, the Gilded King 3%, Quent 0%); Reid and Roman (Ruin Route) 20%, the
  tag battle 17%, Orin on the Ruin Route 10%, the Eighteen 3–23%; four of the Arceus routes 7–20%.

**Hard, prepared, averages 43% against Standard's 58%** over the same 100 fights. The biggest gaps are the Wardens
(Sahar 43 → 0%, Brann 57 → 3%, Corvin 83 → 30%, Odessa 80 → 33%, Ilsa 63 → 13%, Nyx 77 → 23%, Celestine 83 → 33%) and
Chapter 19's first line (97 → 17%). Three fights come out easier on Hard than on Standard, by 10–17 points, near the
edge of the noise: the Gilded King (3 → 13%), Orin on the Ruin Route (10 → 27%) and Reid's side story in Chapter 7
(70 → 83%). The second-best pick, on Hard when this was measured, is one possible reason; it is Standard's now.

**Against the 2026-12-16 numbers** (the old AI): the fights measured both times average 2 points lower with a
prepared team (66 fights) and 1 point lower with a typical one (79). Most cells moved inside the noise. The biggest drops are the
Miscalibrated Arceus (47 → 13%), Marchetti in Chapter 14 (43 → 13%), the Mourner (60 → 33%), Groudon (27 → 3%), Brann
(77 → 57%) and Kestrel K4 (37 → 17%). The biggest rises are Corvin (57 → 83%), Sahar (20 → 43%) and Anja (23 → 43%).
Team changes since then are mixed in: the moves added against walls and Shedinja, and Gemini's field and gym fixes.

**Casual** is meant to be 82–100%. With 15 fights a cell, 80% is 12 of 15 and inside the noise. Clearly under: the
Festival's hijacks (Voss 27%, Voss with the conduit 40%, Quent 40%, the Gilded King 60%), Marchetti (Ch12) 60%, Kroll at
the Sun Court 60%, and 67% for Hollis and Magnus, Quent at the Sun Court, Kael, Kestrel K9 and Valen. Casual's AI did
not change, so these are its teams.

## The items and TMs the game actually hands out (2026-12-22)

The tables above give the test teams the items and TMs the harness assumed: Gym TMs from a list, a Sitrus on the lead,
Leftovers from Gym 5, a Life Orb from Gym 7 or 8, a Focus Sash from 8, Choice items from 10 and so on.
`tools/audit/road_kit.rb` now reads what the game really has by each chapter: every item ball, gift, Mart (with its
badge gates), berry plant, quest reward, rank reward and puzzle box. It also marks what is on the chapter's road
(`design/benchmarks/road_kit.json`). A typical team takes the road's items, and a prepared team takes everything a
save can reach (`tools/harness/kit.rb`). Several assumptions were wrong:

| Item or TM | Assumed | In the game: on the road | Off the road |
|---|---|---|---|
| Sitrus Berry | on the lead, from the start | nowhere | nowhere (a rare wild hold) |
| Leftovers | Gym 5 | Ch19 (Crownhaven) | Ch6 (a quest) |
| Life Orb | Gym 7–8 | never | Ch17 |
| Focus Sash | Gym 8 | Ch18 | Ch18 |
| Choice Band / Specs | Gym 10 | Ch18–19 | Ch16 (a quest) |
| Assault Vest | Gym 12 | Ch9 | Ch9 |
| Gym TMs 1, 2, 4, 6, 7, 10 | Facade, U-turn, Volt Switch, Poison Jab, Flamethrower, Ice Beam | Work Up, Struggle Bug, Charge Beam + Flash, Toxic, Will-O-Wisp, Avalanche (WORLD.md 6's list) | |
| Thunderbolt, Calm Mind, Dragon Claw | Ch4, Ch13, Ch18 | Ch19 (Crownhaven's TM Mart) | |

**TMs are never used up** (Core 067, 2026-12-22, at Reuben's word). The base's TMs were FieldUse = TR, as in Scarlet
and Violet, so each copy taught one Pokémon; now a TM stays in the Bag. Before Crownhaven, only the Lumen Arcade (Ch4)
sells any: Protect, Thunder Wave and Work Up. The test teams now teach each TM they find to every member it helps.

Re-measured on the same fights, seeds and code with both kits (Standard, 15 fights a cell; every fight is in
`design/KIT_WINRATES.md`). "Before" is the game's kit while TMs were still used up:

| | Act I | Act II | Act III | Act IV | Act V | All |
|---|---|---|---|---|---|---|
| Typical, game's kit | 49.5% | 20.0% | 20.0% | 9.5% | 18.5% | 22.9% (107 fights) |
| Typical, game's kit before | 49.8% | 19.1% | 20.4% | 9.0% | 20.7% | 23.3% |
| Typical, assumed | 49.8% | 18.7% | 23.7% | 11.5% | 18.5% | 23.9% |
| Prepared, game's kit | 9.3% | 56.0% | 61.9% | 53.6% | 48.1% | 51.6% (91 fights) |
| Prepared, game's kit before | 8.0% | 59.1% | 60.0% | 48.2% | 48.6% | 50.3% |
| Prepared, assumed | 8.0% | 62.7% | 63.0% | 54.6% | 49.4% | 53.5% |

Reusable TMs moved nothing beyond the noise: typical −0.4 points, prepared +1.3. Against the assumed kit, the game's
own comes out about one point lower for a typical team and two for a prepared one. The assumed Life Orb, Focus Sash
and Choice items mattered most in Act II (−6.7); the road gives the Sash and Choice items only in Ch18–19.

Cells that moved by more than twice the noise came out both ways:
- Prepared, lower: the Mourner 73% → 27%, Quent at the Sun Court 67% → 33%, Hollis and Magnus 93% → 67%.
- Prepared, higher: Kroll at the Sun Court 53% → 80%, Flood-Marshal Yrsa 53% → 87%.
- Typical: the Loyal Three's Fezandipiti 80% → 53% (lower), the Thane's Hirdmen 13% → 40% (higher).

Nyx (Gym 16), which read 60% → 7% while TMs were used up, is 60% → 47% now. The cells in the tables above were
measured with the assumed kit, so the Act II and IV prepared columns there read a few points high.

## What was changed

- 2026-12-21, later: the Wardens' aces from Gym 5 and the rivals' and villains' aces from Act II are two-bar bosses on
  Standard too (Bosses 104 / 126; REVIEW 16). The tables above are from before that. Re-measured on a sample, Standard
  with a prepared team, 18 runs each (before → after): Sahar 43% → 28%, Corvin 83% → 67%, Kaito 7% → 11%, Anja
  43% → **0%**, Bastian 77% → 50%, Nyx 77% → 61%. No team was changed ("keep it hard!").
- 2026-12-21: nothing in any team. The boss AI above (Standard and Hard), and the fix for doubles with no version
  numbers.
- 2026-12-20: Casual teams for the reboot's Act IV–V story bosses (TODO_QUOTA.md: untrained stats, a few levels, no
  setup moves; 82–100% then over 90 fights each), and every Casual boss team back to its Standard team's count.
- 2026-12-16 (Casual only): Odessa, Ilsa, Bastian, Magnus and Nyx 2 levels lower; the orchard Heracross Attack ×0.55,
  HP ×0.8. Casual Sigrun 3 levels lower measured inside the noise and was put back.

## Open

- **Casual, clearly under 82%:** the hijacks (Voss, Voss with the conduit, Quent, the Gilded King), Marchetti (Ch12),
  Kroll and Quent at the Sun Court, Hollis and Magnus, Kael, Kestrel K9, Valen. Re-measure each over 60–90 fights
  before changing a team (15-fight cells move about ±12 points; Kael was 82% over 90 fights on 2026-12-20).
- **Re-run the Standard and Hard prepared columns** now that the random second-best pick is Standard's and Hard
  always takes the best.
- **Trainers over the cap:** Darkglass Mine B1F, Cogsworth, the Foundry Floor, the Gloaming, the Coronation Road, the
  Temple-Arena (the level ramp above): which are story set-pieces and which are road trainers to bring down.
- The simulator's typical teams for Acts II–V still come from the old story's pools.
- `design/BALANCE.md` §3 and §9 still list the caps and rates of 2026-11-26; this page replaces §9's tables.

## Running it again

```
PRISM_RUN_DIR=<run dir> PRISM_OUT=<out>/<batch> PRISM_FIGHTS=G5,G6,K3 PRISM_MODES=STANDARD PRISM_SEEDS=10 \
  [PRISM_PREPARED=1] ruby tools/harness/run_winrates.rb          # name a prepared batch "...prep..."
PRISM_SHOW_REKEY=1 ... ruby tools/harness/run_winrates.rb | grep REKEY > rekey.txt
python3 -I tools/audit/boss_table.py <out> --rekey rekey.txt       # the tables above
PRISM_BOSSAI_OFF=1 / PRISM_LOOKAHEAD_OFF=1 ... run_winrates.rb     # the same fights with the old AI / no lookahead
PRISM_KIT=assumed ... run_winrates.rb                               # the old assumed items and TMs (default: the game's)
ruby tools/audit/road_kit.rb --write                                # the game's kit by chapter, after map changes
python3 -I tools/audit/kit_compare.py <game batch> <assumed batch>  # the two kits side by side
python3 -I tools/audit/level_ramp.py [--all]                       # the ramp
python3 -I tools/audit/exp_budget.py                               # the EXP table
```
