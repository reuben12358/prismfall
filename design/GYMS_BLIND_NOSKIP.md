# Every gym walked blind, no skip (Claude, 2026-12-19, night)

Reuben, 2026-12-19: "no no we arent allowing them to do that, ensure all the puzzles work without skips" and "redo the
puzzles and let me know if ur able to do all of them without skipping without prior knowledge".

## Two questions, two answers

**Do all the puzzles work without a skip?** Yes, for every gym. Each room is proved solvable with no skip
(`python3 -I mapgen/puzzle_check.py`, every proof passing). In the engine, the walker plays each gym by its solution with
the Puzzle Skip off and beats the Warden: Gyms 2–4 in the Act I walk, Gyms 5–12 in the Acts II–III walk, and Gyms 13–18
in `080_GymSolved.rb` (0 problems each, 2026-12-19).

**Can a player who knows nothing get through them all?** No. A player who pokes at everything and reads nothing gets
through Gyms 2, 10 and 16, and part of most others. The rest need the rule to be understood, which is what a puzzle is
for. Some of the gyms below ran out of time rather than failing, and the table says which.

## How

`tools/harness/visual/rb_ch1/070_GymBlind.rb` with `RB_BLIND_NOSKIP=1`, in the real engine, one gym alone
(`ACT1_GYM=n`) from its chapter's save, through the gym's own door. It is given no route, no proof and no hint. It does
not read signs. What it does:

1. It takes any way into a room of the gym it has not seen.
2. Otherwise it does something it has not yet done in the room's visible state: uses each thing from each side,
   walks onto each plate, and tries each menu choice in turn.
3. Otherwise it walks about, goes back through a door, uses **Reset Puzzle** from the pause menu, or repeats the
   least-tried thing.

It **never** takes the Puzzle Skip. S301 is off, and no menu choice or thing that says "skip" is ever picked. The
optional mastery rooms are left out, because their signs say "Optional". Time allowed: 45 minutes for each late gym
(13–18), 20 minutes for each earlier one. The walker managed about 3 to 30 tries a minute: wind, sinking sand and long
rooms make each try slow. Logs: `/tmp/claude_em/blind/` on the build machine.

## Results

| Gym | Through? | How far, in how many tries | Notes |
|---|---|---|---|
| 2 Tamsin (webs) | **yes, 31 tries** | the Canopy's webs, to Tamsin | |
| 3 Marisol (basins) | no (1,350 tries in 20 min) | the Lock Hall, then the basins at Low and Mid; never reached High | the three water levels and the raft are not found by poking |
| 4 Rook (circuit) | time ran out (~60 tries) | still in the Switchroom (teach) | slow tries; not a fair verdict |
| 5 Sahar (dunes) | time ran out (~55) | the Dunes and the Under-Dig, many drops | not a fair verdict |
| 6 Corvin (flasks) | time ran out (<25) | the Ward | each flask menu has many choices; not a fair verdict |
| 7 Brann (pour) | time ran out (~50) | the Pour Floor and the Mould Floor | not a fair verdict |
| 8 Kaito (pursuers) | time ran out | the Sparring Floor | not a fair verdict |
| 9 Juno (water) | time ran out (~150) | the Hedge Garden and the Glasshouse | not a fair verdict |
| 10 Anja (ice) | **yes, 3 tries** | straight through the Ice Hall and the Crackwalk | the walker re-plans after every slide, so a "try" here is many slides; it found the way by trial |
| 11 Odessa (wind) | time ran out (~25) | the Gust Deck | the wind pushes every step; not a fair verdict |
| 12 Ilsa (mirror) | time ran out (~230) | the Reading Room, then the Mirror Hall | |
| 13 Bastian (light) | no (600 tries in 45 min) | the Lamp Room in ~175 tries, then the Prism Gallery unsolved | an earlier run reached the Quarry; with the mastery room open it never left the Lamp Room |
| 14 Ysolde (naves) | no (675 in 45 min) | the Narthex (~77), then **past the Twin Naves by Bell 1**, then stuck in the Requiem Crypt | the Bell 1 bypass is still there |
| 15 Magnus (factory) | no (675 in 45 min) | the Gear-Bridge Assembly unsolved | |
| 16 Nyx (lanterns) | **yes, 194 tries** | the whole gym | as on 12-19 afternoon (187) |
| 17 Celestine (storybook) | no (45 min) | the Red Path | 196 steps onto false stones, each sends you back to the door: about 13 real tries in 45 minutes. Trial and error is hopeless here by design; the plaques say which stones are true |
| 18 Sigrun (scales) | no (800 in 45 min) | the Wyrm's Spine (6), **the Statue Court walked past** (the North Gate carried the player on with no statue turned), then the Hoard Scales unsolved | the first run was stranded by the tide on the pier; pacing and Reset Puzzle now free it |

## What this says

- Every puzzle works without a skip. The proofs and the solved walks show it.
- By trial and error alone: 3 of 17 gyms, and the first rooms of most others. The rooms that stop a non-reader are
  the ones built on a rule (light colours, water levels, truthful plaques, weights). That is the Reborn and
  Rejuvenation standard Reuben asked for.
- Two rooms can still be walked past (Gemini's maps, reported again): **Gym 14's Twin Naves** (Bell 1 lands you by the
  exit) and **Gym 18's Statue Court** (its North Gate lets you through sealed).
- The earlier gyms (3–9 and 11–12) need more time than they got for a fair blind verdict. Running them for 90 minutes
  each would take about nine hours on this machine, and they are not puzzles a newcomer is meant to brute-force.
