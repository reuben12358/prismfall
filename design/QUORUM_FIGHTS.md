# The Unseen Quorum's fights (post-game, 2026-12-22)

These are the battle side of Gemini's blueprint (`gemini_recommends/2026-12-22_reborn_caliber_postgame_outline/PROPOSAL.md`,
section 2). The names are Gemini's after REVIEW 24: Arch-Auditor Falk and the Envoys Kellen, Calista, Dax and Mireya.

- Teams: `pbs/trainers.txt`, written by `tools/content/quorum_teams.py` (edit there; `--check` is in the full checks).
- Bosses: `plugins/Prismfall Bosses/131_Boss_Quorum.rb`.
- Win rates: `PGQ1`–`PGQ20` in `tools/harness/winrates_r4.rb`.

## How they're built

Every fight comes in three versions:
- **Standard** (version v): full competitive sets.
- **Hard** (v + 100): two levels up, to 100 at most, and a third Full Restore.
- **Casual** (v + 200): eight levels down, untrained (IV 16, no EVs), one Hyper Potion. It keeps all six, as every
  Casual boss fight does.

**Levels.** Each ace runs from 93 (Episode 1) to 100 (Falk's last fight). The blueprint had 84–100, but the player
reaches the post-game at the Festival's 95 and the cap is 100; the wild Pokémon out there are 92–99. At 84 the
prepared teams won 80–100% of the first six fights.

**Bosses.** The ace has the blueprint's bars on Standard and Hard: two, three for #14 and #16–19, four for #20. On
Casual it has none. At each break the ace shakes off status and lowered stats, and its stronger attacking stat and
its Speed rise one stage. Falk's last fight drops to three bars once the Ledger chain is done: set the flag
`:pg_chain_ledger_done`.

**Shedinja.** Every team has at least two Pokémon that can beat a Shedinja. `run_shedinja.rb` checks all of them,
placed or not.

**Two against one.** In #6, #9 and #18 the player has a partner, and the Quorum has one trainer. Each partner brings
three Pokémon (version 61: Roman, Marisol, Mireya), so the Quorum's six face six, not twelve. With Roman's Festival
six beside them, prepared teams won #6 93% of the time. In #17, Reid brings his own three (version 98) against
Kellen's three and Calista's three. #7's Auditor Squad is Mercer and Varro from Gemini's roster, three each, with Captain
Astrid (three) beside the player. #18 is Dax with three and the Vault's Chief Guard, Rennick, with three.

## Win rates

Standard, 5 seeds per starter (15 fights per cell, about ±13 points). The player's team is at the cap, 100.

| # | Fight | Typical | Prepared |
|---|---|---|---|
| 1 | Calista (Flower Garden; Glimmora 93) | 7% | 47% |
| 2 | Kellen (Beach; Basculegion 93) | 0% | 20% |
| 3 | Calista (Cave, Trick Room; Hatterene 94) | 7% | 67% |
| 4 | Mireya (Glass Dunes; Dragapult 94) | 0% | 27% |
| 5 | Dax (Glitch; Magnezone 94) | 7% | 67% |
| 6 | Dax vs PC + Roman (Factory; Excadrill 95) | 13% | 53% |
| 7 | Mercer and Varro vs PC + Astrid (Water Surface; Pelipper and Archaludon 95, 2 bars each) | 0% | 13% |
| 8 | Kellen (Underwater; Palafin 95) | 0% | 0% |
| 9 | Kellen vs PC + Marisol (Stormfront; Iron Bundle 96) | 0% | 13% |
| 10 | Calista (Mindscape; Mega Gardevoir 96) | 0% | 7% |
| 11 | Mireya (New Moon; Kingambit 96) | 0% | 20% |
| 12 | Kellen (Frozen Lake; Baxcalibur 97) | 0% | 20% |
| 13 | Dax (Desert; Mega Tyranitar 97) | 0% | 33% |
| 14 | Falk (Volcanic; Mega Metagross 98, 3 bars) | 7% | 0% |
| 15 | Dax (Stormfront; Mega Aggron 97) | 0% | 13% |
| 16 | Mireya (Starlight; Mega Salamence 98, 3 bars) | 0% | 0% |
| 17 | Kellen and Calista vs PC + Reid (Factory; 3 bars each) | 0% | 0% |
| 18 | Dax and Rennick vs PC + Mireya (Neon Grid; Mega Tyranitar 99, 3 bars; Metagross 99, 2 bars) | 0% | 0% |
| 19 | Falk (Glitch; Silvally 99, 3 bars) | 0% | 13% |
| 20 | Falk, the last (Prism Arena; Mega Metagross 100, 4 bars) | 0% | 0% |

For comparison, the story's end with a prepared team: Valen 13%, Voss 7%, Orin 0%, Sigrun 0%
(`design/KIT_WINRATES.md`).

The episodes climb from about half (Episodes 1–3) to the end-game's few-in-ten from Episode 4 on. "Keep it hard": no
fight was made easier. The only cuts were the partners' teams in the two-against-one doubles.

Kellen's #8 is 0% even for a prepared team. The Underwater field puts out the prepared team's Fire moves, and
Sharpedo's Speed Boost and Life Orb Close Combat cleans up. It's the fight where a player has to bring Electric and
Grass. Dax's #5 started at 87%: the prepared team's Garchomp and Houndoom had nothing to fear. Arctozolt (Bolt Beak,
Icicle Crash, Blizzard, with a Scarf) and an Air Balloon on Magnezone bring it to 67%.

## The story trainers (the roster's 96)

`tools/content/postgame_trainers.py` writes them, all version 62 (Hard 162, Casual 262): six Pokémon each, the roster's
own first and the rest filled in, with sets the game already uses. Levels climb from 92 to 99. The Champion Defence's five
rounds are the Festival's teams at 98–100. Nine more fights that the roster doesn't have sit beside them: the four siphon
caches' guards, Larch's exhibition, and four Pavilion Bosses.

A sample of twenty, Standard, 15 fights a cell:

| Trainer | Typical | Prepared |
|---|---|---|
| 1 Mireille (1.1) | 0% | 80% |
| 5 Briar (1.2) | 33% | 100% |
| 10 Varro (1.5) | 13% | 87% |
| 17 Draven (2.3) | 0% | 93% |
| 21 Mercer (2.5) | 0% | 60% |
| 29 Sato & Ren (3.3, double) | 7% | 93% |
| 33 Bram (3.5) | 7% | 80% |
| 43 Vespera (4.3, Underwater) | 0% | 13% |
| 54 Caspian (5.5) | 0% | 33% |
| 62 Ignis (6.6) | 7% | 67% |
| 74 Draco (7.4) | 0% | 67% |
| 75 Lyris & Castor (7.4, double) | 0% | 13% |
| 78 Sterling (8.1) | 7% | 47% |
| 88 Rennick (8.3) | 0% | 87% |
| 89 Reid (9.1) | 7% | 40% |
| 90 Tessa (9.1) | 7% | 80% |
| 91 Mila (9.1) | 0% | 93% |
| 92 Roman (9.1) | 0% | 60% |
| 93 Harlan (9.1) | 0% | 33% |
| 96 Halden (9.2) | 0% | 87% |

A trainer on the road should be beatable by a team that came ready, and is: about two in three. A team that wandered in
loses to nearly all of them. I left them as they are.

## For Gemini

The runner starts all of these: `design/GLASS_HORIZON.md` lists what to place. Your voice pack's shield-break and defeat lines
play inside the fights.
