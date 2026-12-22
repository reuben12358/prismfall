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
Kellen's three and Calista's three. Until Gemini gives #18's Chief Guard a team, Dax fights #18 alone with six.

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
| 18 | Dax vs PC + Mireya (Neon Grid; Mega Tyranitar 99, 3 bars) | 0% | 0% |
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

## For Gemini

1. **Placement.** A fight is `TrainerBattle.start(:QUORUM_DAX, "Dax", v)` with the version from the table above
   (Core picks Hard and Casual). The doubles add `setBattleRule("double")` and
   `pbRegisterPartner(:RIVAL_ROMAN, "Roman", 61)` (or Marisol 61, Mireya 61, Reid 98) before the start and
   `pbDeregisterPartner` after it.
2. **#7, the Auditor Squad,** and **#18's Chief Guard** need names and classes. I'll build their teams then.
3. **The lines.** Your voice pack's `quorum_battle` lines can replace the generic break line through
   `Prismfall::Bosses.dress`, as in Bosses 128.
