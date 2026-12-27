# Act I difficulty, measured (Claude, 2026-12-16)

> **2026-12-27: these win rates are out of date.** The "prepared" team was built from the old story's list of Pokemon, so it had some the
> player can't have yet (a Gyarados for Gym 1). Measured again with what a save can really hold: `design/HARD_ROLES.md`. A prepared team
> beats Dorian 84%, Tamsin 76%, Marisol 37% and Rook 22% of the time on Standard. The 0 to 3% below is a team that never leaves the
> grass and the caves; the walls it calls walls are walls for that player. Nothing in Act I was eased (Gemini's floor is 10%, `PF-58`).

> 2026-12-18: measured before two engine fixes (the AI against Wonder Guard; the player-side AI's switching) and not
> redone since. Two fresh fought runs of Act I on the current build ended with Dorian, Tamsin, Marisol and Rook all
> walls and the party at the cap (40–41). Acts II–III: `design/ACTS23_DIFFICULTY.md`.

Reuben: "focus on the game balance, start judging the difficulty without skipping battles". Until today the Act I walk
auto-won every battle. This is the first time the reboot's Act I was played with the battles fought.

## How it was measured

**1. The walk, every battle fought** (`RB_REAL=1`, `tools/harness/visual/rb_ch1/020_RealBattles.rb`). The same walker
that plays the story from New Game, but each battle runs through the real battle code with the engine's AI choosing the
player's moves (skill 100). EXP, level-ups, evolutions, the level cap, money and losses are the game's own.
The player it models is a first-time player on Standard:
- fights every sight trainer on the road once, and four wild Pokémon on each new route;
- catches the first new species on each route until it has six, and raises all six (the weakest leads and swaps out);
- heals at every town and before each Gym Leader, buys potions with its prize money;
- after a loss: blacks out, pays, fights 8 wild Pokémon to train, and tries again. Six losses in a row is a **wall**.

**2. The win-rate test** (`tools/harness/run_winrates.rb`, new fights `RG1`–`RG4` in `winrates_reboot.rb`). The yardstick
`BALANCE.md` §9 already uses: 30 fights a cell (10 per starter), a challenger built from what the road has by then.
*Typical* = starter at the cap, catches 1–3 under. *At the cap* = all six at the cap. *Prepared* = all six at the cap
and the best type answers the road has, rare finds included.

## What the walk found (Standard)

| | No Exp. All (the game as it was) | Exp. All on |
|---|---|---|
| Trainer fights lost on the first try | 16 of 100 | 8 of 100 |
| Blackouts to trainers | 36 | 26 |
| Wild battles fought (of them, training after a loss) | 338 (256) | 201 (117) |
| Team at Dorian (cap 25; his team 22–25) | 21/21/20/20/19/19 | 20/20/20/20/19/19 |
| Team at Tamsin (cap 30; hers 28–30) | 29/24/24/23/22/22 | 30/29/29/29/28/26 |
| Team at Marisol (cap 35; hers 33–35) | 35/30/30/30/29/29 | 35/35/35/35/35/33 |
| Team at Rook (cap 40; his 38–40) | 40/34/32/32/32/31 | 40/40/40/40/40/39 |
| Gym Leaders beaten | **0 of 4** (24 tries) | **0 of 4** (24 tries) |

- **Everything between the gyms plays well with an Exp. All**: 92% of trainer fights are won on the first try, the
  rivals are close (Tessa on the Saltings beats a fresh Badge 1 team; Reid at Briarwick loses to one), the Rimewood
  double and the vault tag battle beside Rook are won.
- **Without an Exp. All a team of six can't keep up.** The game never gave one (the `noexpall` password switched off
  something that was never on). One Pokémon reaches the cap; the other five trail by 5–8 levels at every gym.
- **The first rival fight was unwinnable for the Grass starter.** Reid's Lv 5 Litleo used Ember: Bulbasaur fell in one
  or two turns in every run. `BALANCE.md` already says a Standard first rival carries no type move.
- **The road to Saltmere jumped.** Trainers went from Lv 4–5 on the Ferrymen's Mile to Lv 13–15 on Lacecliff Walk.
  That is where most early blackouts were.
- **All four Gym Leaders were walls**, in both walks, with the team at the cap for Gyms 3 and 4.

## What the win-rate test says about the gyms

| Fight | Standard: typical | Standard: all six at the cap | Standard: prepared | Casual: typical |
|---|---|---|---|---|
| Gym 1 Dorian (cap 25) | 0% | 3% | 0% | 100% |
| Gym 2 Tamsin (cap 30, double) | 0% | 0% | 3% | 43% → **73%** after today's change |
| Gym 3 Marisol (cap 35) | 0% | 0% | 3% | 73% → **90%** after today's change |
| Gym 4 Rook (cap 40) | 0% | 0% | 0% | 97% |
| Reid at Briarwick | 90% | | | |
| Tessa on the Grey Saltings (team still at 25) | 27% (the story goes on if you lose) | | | |

`BALANCE.md` §1 and §9 set the targets: Standard typical 35–60%, Standard prepared 70–95%, Casual 82–100%. The last
time Gym 1 was measured (cap 15, a smaller troupe) it was 42% typical and 95% prepared. Since the caps and the teams
were redone on 2026-12-14, the Standard gyms have not been measured. They are now 0–3% in every cell.
Giving the challenger a trained team's EVs changes nothing (0–3%).

Why: the Leaders' teams are six evolved Pokémon at the cap with full sets and items (Dorian's Meloetta; Tamsin's
Quiver Dance and Swords Dance in a double; Marisol's Dragon Dance Gyarados and Swords Dance Crawdaunt; Rook's six with
trained EVs). The road before each gym offers mostly first-stage Pokémon with level-up moves. Dorian's Lv 23 Chatot
alone takes 2.3 of the challenger's six a fight: Round on the Grand Stage is Normal ×1.5, Sound ×1.5 and STAB.

The engine's AI plays the challenger worse than a person would. A person plans leads, uses status and stat items, and
would do better than 0%. But the same pilot scored 42–98% on this yardstick before, so the gap is real.

## What was changed today (all on the player's side or on Casual)

- **Prof. Larch gives the Exp. All's effect with the starter kit** (`story_reboot_ch1.py`). The `noexpall` password
  still turns it off.
- **Reid's partner is a Normal type** (Reuben, 2026-12-16: "give him a neutral pokemon as his first pokemon"). Lillipup
  at Lv 5 on the pier, Herdier at Briarwick, Stoutland by Lumen, in place of the Litleo line. No starter is at a type
  disadvantage in the first fight. His lines and the Act I scripts use the new names; the Act II+ scripts and the
  proposal still say Pyroar (Gemini's to change).
- **Chapter 1's road is a ramp** (Reuben: "please address level jump for smoother transitions"). Before, the foes
  climbed faster than a team that doesn't grind: Lv 4–5 on the Mile, then 13–15, then 19–22 in the sea-cave.
  Now each step is 1–3 levels, measured against the level a thorough player really arrives with:

  | Place | Wild | Trainers (aces) | A thorough player arrives at |
  |---|---|---|---|
  | The Ferrymen's Mile | 3–6 | 5 | 5 |
  | Windfall Row (the north spur) | 5–8 | 7 (Juno 9) | 7 |
  | Lacecliff Walk | 7–10 (was 13–16) | 8, 10, 11 (was 15) | 9–10 |
  | Marram Down | 9–12 (was 14–17) | 11, 12, 13 (was 15–16) | 11–12 |
  | Saltmere's sea-cave | 12–16 (was 18–21) | 15, 16, 17 (was 21–22) | 12–14 |
  | The Playhouse's troupe | | 18, 19, 20 (was 21–22) | 15–16 |
  | Dorian (unchanged) | | 22–25 | 16–17 without training |

  Two walks without any retries or grinding: no wild Pokémon beat the team, and two or three trainers did (Sedge on
  Marram Down, Florian and Ambrose in the Playhouse). The one deliberate step left is Dorian himself.
  The Playhouse's troupe sits under the "gym floor" band of `LEVEL_CURVE.md` (cap −4 to −2) on purpose: there is no
  earlier cap, so Gym 1's floor follows the road.
- **Casual Tamsin and Marisol**: one level lower each; Casual Tamsin's team keeps one Struggle Bug where it had three.
  Casual Tamsin is 73% (the Grass starter 40%), Casual Marisol 90%.

## What was not changed, and why

**The Standard and Hard gym teams.** Reuben's rulings: Dorian's six with a Meloetta ace is intended, bosses are meant to
be hard, and they are not nerfed except on Casual. The numbers above are for his decision.

## 2026-12-19: Act I fought again, as the first leg of a run to the ending

Run R (`design/ACTS45_DIFFICULTY.md`) fought Act I on the merged build with the blackout-fee cap, Reid's Normal-type
partner and the door fixes in: 97 ordinary trainers, one lost on the first try (a Juggler, won on the
fourth), 19 fights lost in all. Dorian, Tamsin, Marisol and Rook were each a wall for the model player, as
before; Reid twice and the Ilana and Vex pair were won on the first try; Tessa's fight was lost and the story went on.
Money never fell under $800 and stood at $30,032 leaving Lumen. The party left Act I at 40 against a cap of 40.

## 2026-12-22: Act I fought with what the road hands out (RB_KIT=1)

A third model player (`RB_KIT=1`, `020_RealBattles.rb`) plays as run R does, and also takes what the road hands out:
- the item balls and gifts on each map it walks (`design/benchmarks/road_kit.json`);
- two berries from each berry plant;
- a held item from a Mart when the money is spare.

Before each battle, every Pokémon without an item gets the best one it has, and each TM goes to the strongest member
it helps (TMs were still used up then; since Core 067 they are not). This run was on the build of the afternoon,
before the road rooms were built.
- **It picked up** 9 Oran, 6 Pecha, 4 Cheri and 4 Aspear Berries; type boosters (Mystic Water, Silk Scarf, Miracle
  Seed, Soft Sand, Never-Melt Ice, Charcoal, Magnet, Silver Powder, Black Glasses); a Shell Bell, a Quick Claw, a
  Black Sludge, Heavy-Duty Boots and three weather and screen items; an Icium Z; and six TMs. It taught U-turn,
  Struggle Bug, Water Pulse, Volt Switch and Charge Beam.
- **The result** was 105 trainer fights, 9 lost on the first try and 20 blackouts. **Dorian, Tamsin, Marisol and Rook
  were still walls**, each lost four times. Reid, the Rimewood herd, and Ilana and Vex were won on the first try;
  Tessa was lost and the story went on. The party left Act I at 39.7 on average against a cap of 40, with $25,763.

The road's items don't move the Leaders for a player without a plan: the four Gyms are walls with or without them,
as in run R. The win-rate test (`design/KIT_WINRATES.md`) says the same: typical teams win as often with the game's
items as with the assumed ones.

**The whole game has been fought this way since** (2026-12-23, run G): `design/ACTS45_DIFFICULTY.md`, with a test of what the
gear alone is worth. (The two road rooms that stopped the walk in Chapter 1 after this run were turned the same day.)

## Running it again

    RB_REAL=1 RB_RUN=A ACT1_FAST=300 RUN_TIMEOUT=6600 bash tools/harness/visual/intro/run_intro.sh \
      --capture $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk       # about 40 minutes
    python3 -I tools/audit/act1_difficulty.py <game>/Captures/real_battles.jsonl
    PRISM_FIGHTS=RG1,RG1C,RG2,RG2C,RG3,RG3C,RG4,RG4C PRISM_MODES=STANDARD,CASUAL PRISM_SEEDS=10 ruby tools/harness/run_winrates.rb
    PRISM_PREPARED=1 PRISM_FIGHTS=RG1,RG2,RG3,RG4 PRISM_MODES=STANDARD PRISM_SEEDS=10 ruby tools/harness/run_winrates.rb

Options: `RB_KIT=1` (take and use the road's items and TMs), `RB_HANG` (seconds before a battle counts as hung,
40), `RB_ROAD=0` (don't play the road rooms), `RB_EXPALL=1` (force the Exp. All's effect), `RB_STYLE=carry` (the
strongest always leads), `RB_WILDS`,
`RB_TRIES`, `RB_GRIND`, `RB_SKILL`. Real-battle walks keep their saves apart from the story chain's
(`/home/claude/prismfall_chain/real<RB_RUN>/`).
