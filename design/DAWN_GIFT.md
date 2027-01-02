# The Dawn's gift, measured (2027-01-02)

Gemini's PF-78 section 3.4 gives the last of the Eighteen's three teams a gift that depends on who you've been. REVIEW 94 cut the one for somebody who does the sums to a single blow at ×0.75, because it
looked like the richest of the three. It was the poorest. Same 180 fights for every row (Standard, a prepared team, 60 seeds for each starter, `E18_DAWN`).

| Who you've been, and the gift | One gift keeps you | As the AI plays (0.2 gifts a fight) | A team that always has the move for the Plate (about 2.4 gifts) | Against today's, fight by fight |
|---|---|---|---|---|
| **kept it wild**: a quarter of its HP to the one that took the Plate up (as it always was) | 22% of an HP bar | 1 won, 3.71 Arceus left on a loss | 6 won, 3.24 left | |
| **the nearest hand**: that quarter to whoever is hurt worst | 22% | 1 won, 3.73 | 6 won, 3.30 | 0.06 ± 0.02 more left |
| **the sums, one blow at ×0.75** (Gemini's, REVIEW 94) | 9% | 1 won, 3.73 | 3 won, 3.41 | 0.22 ± 0.09 more left |
| **the sums, two blows at ×0.7** (built) | 22% | 1 won, 3.70 | 5 won, 3.06 | 0.16 ± 0.10 fewer left |

- **Why one blow is worth so little.** A quarter off a blow is a quarter of that blow, not a quarter of your HP. The average blow in these fights takes 36% of a bar, so a quarter off one is 9%, and nearly a third
  off two is 22%. A heal is a quarter of a bar every time (22%, because now and then there's less than that to mend).
- **What stays from REVIEW 94.** The gift doesn't say what the foe is going to do any more. That was the part a person can use and these fights can't measure, so it's gone: "Dawn steadies your side against the
  next two strikes!"
- **What these numbers can't say.** 180 fights tell 6 wins from 3 only roughly; the HP a gift is worth and the fight-by-fight difference are the better evidence. Which of the three players would rather have is
  for a playtest.

To measure it: `PRISM_PREPARED=1 PRISM_MODES=STANDARD PRISM_FIGHTS=E18_DAWN PRISM_SEEDS=60 PRISM_LEAD=land|people|sums ruby tools/harness/run_winrates.rb`, with `PRISM_PLATES=1` for the team that always has the move,
and `PRISM_READS=1 PRISM_READ=0.75` to try another size of the sums' gift without changing the game.
