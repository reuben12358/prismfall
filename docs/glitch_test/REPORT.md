# Glitch - headless test

18/18 checks passed (tools/harness/run_glitch.rb).


## 1. Category by type, and one Special stat
- PASS Fire Punch (a Fire move) is special and Shadow Ball (a Ghost move) is physical
- PASS a Fairy move keeps its own category, and a status move stays a status move
- PASS (with no field Fire Punch is physical and Shadow Ball is not)
- PASS a frail special attacker's Ghost move hits with its Attack (533 against 1126, x0.472 by the stats)
- PASS one Special stat on both sides: the higher of Sp. Atk and Sp. Def attacks, the higher defends (x1.316 by the stats)

## 2. The old chart
- PASS Dragon is always neutral: Dragon Pulse into a Dragon is x0.5 of what it was
- PASS Bug is super effective on Poison (x4 of the resisted hit)
- PASS Poison is super effective on Bug (x2)
- PASS Ice is neutral on Fire (x2 of the resisted hit)
- PASS Ghost moves do nothing to a Psychic type
- PASS a Fairy move is ??? type: neutral into a Dragon (x0.5 of the super-effective hit), and the Lattice says so

## 3. The rest
- PASS Psychic x1.2
- PASS the faster species lands critical hits one stage more easily (Mew on Snorlax +1, Snorlax on Mew +0)
- PASS no recharge after a knockout, and the usual recharge after a hit that is not one
- PASS Explosion halves the target's Defense (x2)
- PASS Roar is not found
- PASS Synthetic Seed: +1 Defense, +1 Sp. Def, the holder is ??? type

## 4. The map
- PASS the Meridian Black Site is the Glitch; the Dark Stone Core keeps the Factory
