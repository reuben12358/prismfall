# Difficulty, all five acts (2026-12-16)

Reuben asked for the Act I analysis (`design/ACT1_DIFFICULTY.md`) to be carried through Acts II–V, with every boss
fight in it and not only the Wardens. This is that: the level ramp, the EXP a player earns on the way, and the win
rate of every Warden, rival, villain, wild boss, Festival and finale fight.

## What could and could not be measured

- **Act I was walked for real** (every battle fought, `RB_REAL=1`). **Acts II–V could not be:** the reboot's Acts
  II–V (`story/54`–`70`) are written but not built, so there is no road to walk. For them this uses three things that
  need no built story: the simulator (the real battle code, an AI on each side), a static audit of every map's levels,
  and an EXP model.
- **The story fights of Acts II–V below are the old story's** (Kestrel, Marchetti, Kroll, Quent, Voss, the legend
  bosses). The Wardens, the Festival and the level caps carry over to the reboot; the villains may not. Their numbers
  are a baseline for when the reboot's versions are built.
- **The simulator's player is an AI.** It does not scout, does not plan a counter-team and wastes turns a person would
  not (the Water starter against Reid is the clear case). Read its win rate as "how often a team wins without a plan",
  not as a person's odds.
- **Two teams.** *Typical*: the starter at the level cap and five catches 1–3 levels under it, picked from that
  stretch's wild tables with no thought for the foe. *Prepared*: six at the cap, chosen against the foe.
  30 fights a cell (10 seeds for each starter), so a cell is good to about ±9 points. The six Arceus rows are 15
  fights a cell (5 seeds). Act I's side fights have no prepared column: they were measured with the team the road gives.
- **Caps.** The old test still fought these with the level caps of 2026-11-26. Each fight is now fought at the cap in
  force (`WRB.rekey` in `tools/harness/winrates_reboot.rb`). The Festival's bracket, final and hijack are fought at 95,
  the Festival's enforced rule, although the foes' aces are 96–100.

## The level ramp

`tools/audit/level_ramp.py` reads every map's wild levels and trainer aces, by badge and by distance from the start.

- 222 maps have wild Pokémon or trainers. After the Chapter 1 fix **no map in any act jumps more than 4 levels over the
  map before it**, and no map's own trainers are spread over more than 8.
- Acts II–V are a staircase: inside one badge's stretch the route trainers share an ace about 4 under the cap and the
  wild Pokémon sit in a narrow band; each new badge lifts both by 3–4.
- Two post-game sea maps (905 Shardfall Isles, 901 Hallow Strait Seabed) have wild Pokémon up to 99 while the cap is
  95. Post-game, not touched.

## The EXP a player earns

`tools/audit/exp_budget.py`: six Pokémon, every route and gym trainer fought once, four wild knockouts a map, the
Exp. All from Larch, no grinding.

| Badges | Cap | Team enters at | Team reaches the gym at | Route trainers' aces | Warden |
|---|---|---|---|---|---|
| 0 | 25 | 5.0 | 17.7 | 5-20 | 22-25 |
| 1 | 30 | 20.2 | 29.0 | 23-29 | 28-30 |
| 2 | 35 | 30.3 | 35.0 | 28-33 | 33-35 |
| 3 | 40 | 35.8 | 40.0 | 34-39 | 38-40 |
| 4 | 44 | 41.0 | 44.0 | 40-42 | 42-45 |
| 5 | 48 | 44.2 | 48.0 | 44-46 | 46-49 |
| 6 | 52 | 48.0 | 52.0 | 48-50 | 50-53 |
| 7 | 55 | 52.0 | 55.0 | 51-52 | 53-56 |
| 8 | 59 | 55.0 | 59.0 | 56-58 | - |
| 9 | 63 | 59.0 | 63.0 | 60-62 | 61-65 |
| 10 | 67 | 63.0 | 67.0 | 63-67 | 65-69 |
| 11 | 70 | 67.0 | 70.0 | 67-69 | 68-72 |
| 12 | 74 | 70.0 | 74.0 | 69-73 | 72-76 |
| 13 | 78 | 74.0 | 78.0 | 73-76 | 76-81 |
| 14 | 82 | 78.0 | 82.0 | 78-81 | 80-85 |
| 15 | 85 | 82.0 | 85.0 | 80-83 | 84-88 |
| 16 | 88 | 85.0 | 88.0 | 83-87 | 87-91 |
| 17 | 90 | 88.0 | 90.0 | 87-90 | 90-94 |
| 18 | 95 | 90.0 | 95.0 | 88-95 | - |
| 19 | 95 | 95.0 | 95.0 | - | - |

From Gym 2 on the whole team is at the cap before the Warden, without grinding. Only Gym 1 is reached short (17.7
against 25), which the real walk also showed. So in Acts II–V the *prepared* column's levels (six at the cap) are what
a thorough player really has; what the typical team lacks is the plan, not the levels.

The Wardens' aces sit over the cap on purpose (`design/LEVEL_CURVE.md`: +1 Sahar to Kaito, +2 Juno to Bastian, +3
Ysolde to Celestine, +4 Sigrun).

## Every boss fight

Win rate, then the wins of 10 for the Grass, Fire and Water starter. "Cap" is the level cap the fight is fought under,
"Foe ace" the foe's highest level (blank for a wild boss).

### Act I (Gyms 1-4; caps 25, 30, 35, 40)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Casual, typical |
|---|---|---|---|---|---|
| Ch1 Reid on the pier (Lillipup 5; the starter alone; the story goes on if you lose) |  |  | 67% (G9 F9 W2) | - | 100% (G10 F10 W10) |
| Ch1 Juno's spar on Windfall Row (optional; team of three at 8) |  |  | 93% (G10 F10 W8) | - | 100% (G10 F10 W10) |
| Ch1 #8 the orchard Heracross (boss, Lv 10; team of three at 9) |  |  | 7% (G0 F2 W0) | - | 77% (G9 F9 W5) |
| Gym 1 Dorian (Grand Stage, single): typical team (cap 25, catches 1-3 under) | 25 | 25 | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 100% (G10 F10 W10) |
| Tessa on the Grey Saltings (cap 30, straight after Gym 1: a team still at 25) |  |  | 27% (G3 F3 W2) | - | 90% (G8 F10 W9) |
| Ch2 #9 the salt-pans' wild pair (Drifloon 25 + Grimer 27; team at 25) |  |  | 100% (G10 F10 W10) | - | 100% (G10 F10 W10) |
| Ch2 #13 the Dyers' Ford Ariados (boss, Lv 27; team at 26) |  |  | 90% (G8 F10 W9) | - | 97% (G9 F10 W10) |
| Reid at Briarwick's gate (cap 30, after Gym 1) |  |  | 80% (G9 F6 W9) | - | 100% (G10 F10 W10) |
| Gym 2 Tamsin (Silkwood, double): typical team (cap 30, catches 1-3 under) | 30 | 30 | 0% (G0 F0 W0) | 3% (G0 F0 W1) | 73% (G4 F9 W9) |
| Ch3 the Rimewood herd beside Mila (Snover 30 + Beartic 32; team at 31) |  |  | 100% (G10 F10 W10) | - | 100% (G10 F10 W10) |
| Ch3 #15 the Gullcry Kilowattrel (boss, Lv 32; team at 33) |  |  | 90% (G9 F10 W8) | - | 97% (G10 F10 W9) |
| Ch3 #17 Burglar Corvo in the Gullcry Caves (team at 33) |  |  | 97% (G10 F10 W9) | - | 100% (G10 F10 W10) |
| Ch3 #4 the poachers, a double (Sailor Corran + Biker Dace; team at 34) |  |  | 97% (G10 F9 W10) | - | 100% (G10 F10 W10) |
| Ch3 #16 the slipway's wild pair (Lanturn 33 + Electrode 33; team at 34) |  |  | 97% (G10 F10 W9) | - | 97% (G10 F10 W9) |
| Gym 3 Marisol (Water Surface, single): typical team (cap 35, catches 1-3 under) | 35 | 35 | 0% (G0 F0 W0) | 3% (G1 F0 W0) | 90% (G10 F8 W9) |
| Ch4 Plate Vault 952: Ilana + Vex, beside Rook (team at 40; the story goes on if you lose) |  |  | 70% (G7 F6 W8) | - | 97% (G9 F10 W10) |
| Gym 4 Rook (Neon Grid, single): typical team (cap 40, catches 1-3 under) | 40 | 40 | 0% (G0 F0 W0) | 0% (G0 F0 W0) | 97% (G10 F9 W10) |

### Act II (Gyms 5-8; caps 44, 48, 52, 55)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Casual, typical |
|---|---|---|---|---|---|
| K3 Kestrel (Ossuary exit, Desert) | 48 | 45 | 27% (G0 F4 W4) | 97% (G9 F10 W10) | 100% (G10 F10 W10) |
| Gym 5 Sahar (DESERT) | 44 | 45 | 0% (G0 F0 W0) | 20% (G0 F3 W3) | 100% (G10 F10 W10) |
| J2 Juno (Mirefen stilt-walk, Corrosive Mire) | 48 | 48 | 43% (G3 F6 W4) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| Gym 6 Corvin (CORROSIVE_MIRE, double) | 48 | 49 | 3% (G0 F1 W0) | 57% (G7 F6 W4) | 97% (G10 F10 W9) |
| Ch7 Brother Wick (Hollow Cathedral) | 48 | 49 | 47% (G6 F3 W5) | 93% (G10 F9 W9) | 100% (G10 F10 W10) |
| Ch8 Dr. Quent (Volcanic) | 52 | 54 | 3% (G0 F0 W1) | 27% (G4 F2 W2) | 100% (G10 F10 W10) |
| Gym 7 Brann (VOLCANIC) | 52 | 53 | 3% (G0 F0 W1) | 77% (G7 F7 W9) | 80% (G6 F8 W10) |
| Ch9 the Mourner (Colosseum; Trevenant boss) | 55 | 60 | 3% (G0 F1 W0) | 60% (G8 F5 W5) | 93% (G10 F10 W8) |
| K4 Kestrel (Ironreach Open final, Colosseum) | 55 | 54 | 10% (G0 F3 W0) | 37% (G6 F1 W4) | 97% (G10 F10 W9) |
| Gym 8 Kaito (COLOSSEUM) | 55 | 56 | 0% (G0 F0 W0) | 3% (G1 F0 W0) | 90% (G8 F9 W10) |

### Act III (Gyms 9-12; caps 59, 63, 67, 70)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Casual, typical |
|---|---|---|---|---|---|
| Ch10 Loyal Three 1/3 Okidogi, with the Ogre (Bleed) | 59 | - | 37% (G3 F4 W4) | 90% (G9 F9 W9) | 100% (G10 F10 W10) |
| Ch10 Loyal Three 2/3 Munkidori, with the Ogre (Bleed) | 59 | - | 83% (G7 F8 W10) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| Ch10 Loyal Three 3/3 Fezandipiti, with the Ogre (Bleed) | 59 | - | 93% (G10 F8 W10) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| Ch10 Loyal Three 1/3 Okidogi, alone (:hesitate) | 59 | - | 30% (G2 F4 W3) | 83% (G8 F10 W7) | - |
| Ch10 Loyal Three 3/3 Fezandipiti, alone (:hesitate) | 59 | - | 77% (G7 F6 W10) | 100% (G10 F10 W10) | - |
| Gym 9 Juno (FLOWER_GARDEN) | 59 | 61 | 20% (G1 F3 W2) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| Gym 10 Anja (FROZEN_LAKE) | 63 | 65 | 3% (G0 F0 W1) | 23% (G1 F3 W3) | 87% (G7 F9 W10) |
| K5 Kestrel (Skyreach, Stormfront) | 67 | 68 | 0% (G0 F0 W0) | 53% (G3 F4 W9) | 97% (G9 F10 W10) |
| Ch12 Marchetti (Stormfront; Mega Manectric) | 67 | 69 | 0% (G0 F0 W0) | 23% (G1 F2 W4) | 100% (G10 F10 W10) |
| Ch12 Kyogre, Isenmar (Frozen Lake -> Water Surface; cap 55) | 67 | - | 0% (G0 F0 W0) | 30% (G4 F4 W1) | 77% (G9 F6 W8) |
| Gym 11 Odessa (STORMFRONT, double) | 67 | 69 | 0% (G0 F0 W0) | 73% (G5 F10 W7) | 90% (G8 F10 W9) |
| Ch13 Kroll (Mindscape; Mega Sharpedo) | 70 | 74 | 0% (G0 F0 W0) | 7% (G0 F1 W1) | 97% (G10 F9 W10) |
| Gym 12 Ilsa (MINDSCAPE) | 70 | 72 | 7% (G1 F0 W1) | 60% (G4 F8 W6) | 83% (G8 F8 W9) |

### Act IV (Gyms 13-16; caps 74, 78, 82, 85)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Casual, typical |
|---|---|---|---|---|---|
| Gym 13 Bastian (CRYSTAL_CAVERN) | 74 | 76 | 3% (G0 F1 W0) | 83% (G9 F8 W8) | 83% (G7 F8 W10) |
| Ch14 Marchetti (Dark Crystal; Mega Houndoom) | 78 | 78 | 0% (G0 F0 W0) | 43% (G3 F4 W6) | 90% (G9 F9 W9) |
| K6 Kestrel (Gravenmoor, Hollow Cathedral) | 78 | 77 | 7% (G0 F1 W1) | 93% (G10 F8 W10) | 100% (G10 F10 W10) |
| Ch14 Groudon, the Undersands (Desert; cap 67) | 78 | - | 0% (G0 F0 W0) | 27% (G2 F3 W3) | 63% (G6 F6 W7) |
| Gym 14 Ysolde (HOLLOW_CATHEDRAL) | 78 | 81 | 0% (G0 F0 W0) | 30% (G1 F7 W1) | 90% (G9 F9 W9) |
| Ch15 Giratina, Reverse Depths (Inverse; cap 71) | 82 | - | 3% (G1 F0 W0) | 7% (G1 F1 W0) | 100% (G10 F10 W10) |
| Ruin R1 Giratina-Origin trial (Inverse; cap 71; the AI never holds back: the :overpowered road) | 82 | - | 43% (G4 F4 W5) | 20% (G3 F2 W1) | - |
| Gym 15 Magnus (FACTORY) | 82 | 85 | 0% (G0 F0 W0) | 10% (G0 F2 W1) | 73% (G7 F10 W5) |
| Ch16 Zekrom, the Cogsworth Engine (Factory -> Scrapyard; cap 75) | 85 | - | 0% (G0 F0 W0) | 83% (G7 F8 W10) | 77% (G9 F8 W6) |
| Gym 16 Nyx (NEW_MOON, double) | 85 | 88 | 0% (G0 F0 W0) | 93% (G9 F10 W9) | 73% (G6 F7 W9) |
| Ch17 Mother Gutter's Ledger (Corrosive Mire) | 85 | 83 | 33% (G2 F6 W2) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| Ch17 the barricade: PC + Mother Gutter vs Mallory + Kade (Corrosive Mire) | 85 | 82 | 90% (G10 F8 W9) | 100% (G10 F10 W10) | - |
| Ch17 Kroll (Sun Court, Cave; Mega Sharpedo) | 85 | 87 | 0% (G0 F0 W0) | 83% (G8 F8 W9) | 100% (G10 F10 W10) |
| Ch17 Quent (Sun Court, Cave; Mega Metagross) | 85 | 87 | 0% (G0 F0 W0) | 50% (G4 F7 W4) | 93% (G10 F9 W9) |
| Ch17 the Terrace Warden (Underwater) | 88 | 83 | 87% (G9 F9 W8) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |

### Act V (Gyms 17-18, the Festival; caps 88, 90, 95)

| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Casual, typical |
|---|---|---|---|---|---|
| Ch18 Thornguard Captain Rowe (Fairy Tale) | 88 | 87 | 93% (G9 F10 W9) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| K7 Kestrel (Gloaming, Fairy Tale) | 88 | 89 | 3% (G1 F0 W0) | 70% (G8 F7 W6) | 83% (G5 F10 W10) |
| Gym 17 Celestine (FAIRY_TALE, double) | 88 | 91 | 0% (G0 F0 W0) | 80% (G6 F8 W10) | 83% (G8 F9 W8) |
| Ch19 the lines: PC + Sigrun vs the Thane's Hirdmen (Frozen Lake) | 90 | 90 | 27% (G3 F3 W2) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| Ch19 the lines: PC + Marisol vs the Ember-Riders (Desert) | 90 | 90 | 70% (G9 F4 W8) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| Ch19 the lines: PC + Sigrun vs the mixed pair (Bleed) | 90 | 90 | 87% (G7 F9 W10) | 83% (G9 F6 W10) | - |
| Ch19 the Dominar's Toll (Mountain) | 90 | 90 | 23% (G2 F3 W2) | 100% (G10 F10 W10) | 93% (G9 F9 W10) |
| Gym 18 Sigrun (DRAGONS_DEN) | 90 | 94 | 0% (G0 F0 W0) | 7% (G1 F0 W1) | 53% (G5 F5 W6) |
| Ch20 Grounds Ladder rung 12, Cantor Anselm (Hollow Cathedral) | 95 | 95 | 100% (G10 F10 W10) | 100% (G10 F10 W10) | - |
| Ch20 Grounds Ladder rung 6, Wyrm Rider Tova (Dragon's Den) | 95 | 94 | 57% (G4 F5 W8) | 100% (G10 F10 W10) | 100% (G10 F10 W10) |
| J4 Juno (Festival R16, Prism Arena) | 95 | 96 | 3% (G1 F0 W0) | 90% (G8 F10 W9) | 93% (G10 F10 W8) |
| K8 Kestrel (Festival SF, Prism Arena) | 95 | 98 | 0% (G0 F0 W0) | 70% (G7 F6 W8) | 77% (G5 F9 W9) |
| K9 Kestrel, fallen (Festival SF, Prism Arena) | 95 | 98 | 0% (G0 F0 W0) | 40% (G3 F3 W6) | 60% (G6 F6 W6) |
| Final: Valen (Prism Arena; Mega Gallade) | 95 | 100 | 0% (G0 F0 W0) | 3% (G0 F1 W0) | 67% (G4 F9 W7) |
| Hijack: Voss (Prism Arena; Mega Ampharos) | 95 | 100 | 0% (G0 F0 W0) | 7% (G1 F1 W0) | 40% (G4 F5 W3) |
| Hijack: Voss, the conduit live (Kestrel fallen, :let_go: NULL regenerates on bar 3) | 95 | 100 | 0% (G0 F0 W0) | 10% (G1 F0 W2) | 40% (G3 F5 W4) |
| Hijack (Ruin): Gilded King Aurelius (Prism Arena) | 95 | 100 | 3% (G0 F0 W1) | 0% (G0 F0 W0) | 53% (G3 F8 W5) |
| Hijack: Quent (Prism Arena; Mega Metagross) | 95 | 99 | 0% (G0 F0 W0) | 3% (G0 F0 W1) | 27% (G1 F3 W4) |
| True Finale: Arceus, Bound, 6 bars, every Warden releases (Prism Arena, gym order; cap 100) | 100 | - | 7% (G1 F0 W0) | 13% (G2 F0 W0) | - |
| True Finale: Arceus, Bound, one Warden in three refuses (a forced lock every bar) | 100 | - | 7% (G0 F1 W0) | 20% (G3 F0 W0) | - |
| True Finale: Arceus, Miscalibrated, 5 bars (TELEMETRY_SABOTAGED) | 100 | - | 0% (G0 F0 W0) | 47% (G1 F2 W4) | - |
| True Finale: Arceus, Gilded, 6 bars; the last refills 3x, then the Gilded Chain (a 'win' = the binding) | 100 | - | 7% (G0 F1 W0) | 27% (G3 F1 W0) | - |
| True Finale: Arceus, War (resonance <= -6), 7 bars, every lock forced, the seventh the Legend Plate | 100 | - | 27% (G2 F0 W2) | 20% (G1 F1 W1) | - |
| True Finale (Ruin): Arceus, Judgment, 7 bars, every lock forced, Giratina-Origin at your side | 100 | - | 7% (G0 F1 W0) | 20% (G0 F1 W2) | - |


No battle raised an error. Ruin R1's trial ends when the player holds back; the AI never does, so that row is not a
difficulty reading.

## What the numbers say

**Standard, without a plan, loses to every Warden**: 0–7% at 17 of 18 gyms (Juno, Gym 9, is 20%). The same holds for
the main villains and legend bosses from Act III on (Kestrel K5–K8, Marchetti, Kroll, Quent, Kyogre, Groudon, Giratina,
Zekrom, Valen, Voss). That is the intended design (Reuben: "they are meant to be hard"); no Standard or Hard team was
changed.

**Standard, with a plan, splits three ways:**

- Won most of the time (70% or more): Brann, Juno, Odessa, Bastian, Nyx, Celestine; Kestrel K3, K6, K7, K8; Juno J2,
  J4; Brother Wick; the Loyal Three; Zekrom; Kroll at the Sun Court; the rest of Chapters 17–19's story fights.
- A coin toss (25–65%): Corvin, Ilsa, Ysolde; Quent (Ch8), the Mourner, Kestrel K4, K5, K9; Marchetti (Ch14); Kyogre,
  Groudon; Quent at the Sun Court.
- Rarely won even prepared (under 25%): **Dorian, Tamsin, Marisol, Rook** (0–3%), **Sahar** 20%, **Kaito** 3%,
  **Anja** 23%, Marchetti (Ch12) 23%, Kroll (Ch13) 7%, Giratina 7%, **Magnus** 10%, **Sigrun** 7%, **Valen** 3%, the
  hijack (Voss 7–10%, the Gilded King 0%, Quent 3%) and Arceus (13–47% by route).

The difficulty is uneven rather than rising: Gyms 1–4 and 8 are harder for a prepared team than Gyms 9, 11, 13, 16 and
17. Kaito (3%) sits between Brann (77%) and Juno (100%); Sigrun (7%) follows Celestine (80%).

**Fights that are easier than their neighbours on Standard** (typical team): Captain Rowe 93%, the Terrace Warden 87%,
the barricade 90%, Ladder rung 12 100%, the Loyal Three's second and third 83–93%. All are mid-chapter fights, not
chapter ends.

**Act I's side bosses** are in band except the orchard Heracross: 7% for three Pokémon at 9 (it is optional, and the
quest goes on if you lose). Tessa on the Saltings is 27% for a team that has not levelled since Gym 1.

**Casual** is meant to be 82–100%. Acts I–II meet it apart from Tamsin (73%, Grass starter 40%) and Brann (80%,
locked). From Act III it slips.

## What was changed (Casual only)

- **Casual Odessa, Ilsa, Bastian, Magnus and Nyx: every Pokémon 2 levels lower.** Odessa 73 → 90%, Ilsa 70 → 83%,
  Bastian 67 → 83%, Magnus 67 → 73%, Nyx 70 → 73%.
- **Casual orchard Heracross: Attack ×0.55, HP ×0.8** (it was the Standard boss with less HP). 17 → 77%.
- Casual Sigrun was tried 3 levels lower: 53 → 57%, inside the noise, so it was put back. Her Casual problem is the
  matchup (a typical team has no answer to five Dragons), not her levels.

Standard and Hard: nothing.

## Open

- **Tamsin re-measured 2026-12-18 over 180 fights (60 a starter): 86% (Grass 72%, Fire 93%, Water 93%).** The 73%
  below was 30 fights, and at that size one cell moves about ±15 points; she meets the target and her Casual team
  is unchanged (a gentler Masquerain measured no better, 74% over 90 fights, and was not kept). Read the other 73s the same way
  before changing a team.
- Casual, still under 82%: Tamsin 73, Magnus 73, Nyx 73, Sigrun 53; Kyogre 77, Groudon 63, Zekrom 77; the Festival's
  Kestrel K8 77 and K9 60, Valen 67, Voss 40, the Gilded King 53, Quent 27. The Festival and hijack are fought at 95
  with no bag items. The old story's bosses are best retuned when the reboot's Acts II–V are built.
- The simulator's typical teams for Acts II–V still come from the old story's pools.
- `design/BALANCE.md` §3 and §9 still list the caps and rates of 2026-11-26; this page replaces §9's tables.

## Running it again

```
PRISM_RUN_DIR=<run dir> PRISM_OUT=<out>/<batch> PRISM_FIGHTS=G5,G6,K3 PRISM_MODES=STANDARD PRISM_SEEDS=10 \
  [PRISM_PREPARED=1] ruby tools/harness/run_winrates.rb          # name a prepared batch "...prep..."
PRISM_SHOW_REKEY=1 ... ruby tools/harness/run_winrates.rb | grep REKEY > rekey.txt
python3 -I tools/audit/boss_table.py <out> --rekey rekey.txt       # the tables above
python3 -I tools/audit/level_ramp.py [--all]                       # the ramp
python3 -I tools/audit/exp_budget.py                               # the EXP table
```
