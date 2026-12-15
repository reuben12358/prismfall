# Gym simulations with only the Pokémon available (act floors)

Reuben, 2026-12-14: "using ONLY the pokemon available to you in the availability listed above, run simulations to see whether the teams would make them or not". `tools/harness/run_gym_sims.rb`: real Essentials v21.1 battle code with every Prismfall plugin (fields, Megas, Z-moves), AI on both sides, **Standard**, the real Warden fight (`Prismfall.gym_battle`, its field, single or double) at its level cap. 12 seeded fights per cell.

**The pool** for Gym n: every Pokémon in `design/pokemon_by_badge.csv` the player can have before Gym n, minus legendaries and the other 26 starters, minus any whose band (Smogon peak since Gen 4) isn't open yet: D Act I, C Act II, B Act III (from the 9th seal), A Act IV, S Act V (one banded too high stays unevolved). Plus one starter of 27 by seed. Since 2026-12-14 that IS the game: the strong Pokémon were moved to their acts (wild tables, evolution floors, gifts). **Before** = the distribution as it was before the move, every Pokémon allowed (`docs/gym_sims_baseline.json`).

**TYPICAL** = a casual player: catches drawn toward stronger species with types spread, 1-2 levels under the cap, level-up moves and the TMs out by then, everyday held items. **PREPARED** = a careful player: the six best answers in the pool to that Warden's real team, all at the cap, good IVs/EVs, moves picked for the fight, role items, and from the Ring (15 badges) a Mega and a Z-crystal. Six Pokémon from Gym 1 on, as in BALANCE.md §9. The AI plays worse than a person, so read these as relative: the floors' effect is the gap to the baseline.

| Gym | Warden | Act | Pool (now / before) | Typical, now | Typical, before | Prepared, now | Prepared, before | Now |
|---|---|---|---|---|---|---|---|---|
| 1 | Dorian (Normal) | I | 69 / 98 | 8% (1/12) | 17% (2/12) | 83% (10/12) | 83% (10/12) | makes it |
| 2 | Tamsin (Bug, double) | I | 140 / 298 | 0% (0/12) | 0% (0/12) | 67% (8/12) | 42% (5/12) | makes it |
| 3 | Marisol (Water) | I | 198 / 422 | 0% (0/12) | 0% (0/12) | 42% (5/12) | 67% (8/12) | makes it with work (the floors cost 25 points) |
| 4 | Rook (Electric) | I | 236 / 506 | 0% (0/12) | 0% (0/12) | 25% (3/12) | 83% (10/12) | **the floors wall it** (83% before) |
| 5 | Sahar (Ground) | II | 318 / 549 | 0% (0/12) | 0% (0/12) | 33% (4/12) | 42% (5/12) | makes it with work |
| 6 | Corvin (Poison, double) | II | 341 / 583 | 8% (1/12) | 17% (2/12) | 42% (5/12) | 17% (2/12) | makes it with work |
| 7 | Brann (Fire) | II | 367 / 623 | 8% (1/12) | 0% (0/12) | 25% (3/12) | 8% (1/12) | hard with or without the floors |
| 8 | Kaito (Fighting) | II | 377 / 659 | 0% (0/12) | 0% (0/12) | 0% (0/12) | 0% (0/12) | hard with or without the floors |
| 9 | Juno (Grass) | III | 498 / 686 | 0% (0/12) | 17% (2/12) | 100% (12/12) | 100% (12/12) | makes it |
| 10 | Anja (Ice) | III | 508 / 704 | 0% (0/12) | 0% (0/12) | 33% (4/12) | 58% (7/12) | makes it with work (the floors cost 25 points) |
| 11 | Odessa (Flying, double) | III | 510 / 709 | 0% (0/12) | 0% (0/12) | 67% (8/12) | 75% (9/12) | makes it |
| 12 | Ilsa (Psychic) | III | 520 / 731 | 0% (0/12) | 0% (0/12) | 67% (8/12) | 25% (3/12) | makes it |
| 13 | Bastian (Rock) | IV | 712 / 740 | 8% (1/12) | 8% (1/12) | 92% (11/12) | 92% (11/12) | makes it |
| 14 | Ysolde (Ghost) | IV | 728 / 754 | 8% (1/12) | 8% (1/12) | 58% (7/12) | 50% (6/12) | makes it with work |
| 15 | Magnus (Steel) | IV | 734 / 762 | 0% (0/12) | 0% (0/12) | 8% (1/12) | 25% (3/12) | hard with or without the floors |
| 16 | Nyx (Dark, double) | IV | 741 / 770 | 0% (0/12) | 0% (0/12) | 100% (12/12) | 100% (12/12) | makes it |
| 17 | Celestine (Fairy, double) | V | 775 / 775 | 0% (0/12) | 8% (1/12) | 67% (8/12) | 67% (8/12) | makes it |
| 18 | Sigrun (Dragon) | V | 777 / 777 | 0% (0/12) | 0% (0/12) | 8% (1/12) | 8% (1/12) | hard with or without the floors |

- Typical, now: 5 of 216 won (2%).
- Prepared, now: 110 of 216 won (51%).
- Typical, before: 9 of 216 won (4%).
- Prepared, before: 113 of 216 won (52%).

## Where the floors cost a careful player most

Prepared win rate before -> now, and the answers to that Warden's type the player could catch by then that the floors keep out (band in brackets):

- **Gym 3 Marisol** (Water, 67% -> 42%): 10 answers held back, e.g. Tangrowth (A), Leafeon (B), Tsareena (A), Vikavolt (B), Abomasnow (A), Galvantula (B), Amoonguss (A), Breloom (A).
- **Gym 4 Rook** (Electric, 83% -> 25%): 9 answers held back, e.g. Mamoswine (A), Seismitoad (C), Excadrill (A), Nidoking (B), Nidoqueen (B), Gastrodon (A), Quagsire (A), Dugtrio (A).
- **Gym 10 Anja** (Ice, 58% -> 33%): 28 answers held back, e.g. Metagross (A), Tyranitar (A), Arcanine (A), Volcarona (S), Magnezone (A), Annihilape (S), Glimmora (A), Lucario (A).
- **Gym 15 Magnus** (Steel, 25% -> 8%): 3 answers held back, e.g. Garchomp (S), Volcarona (S), Annihilape (S).

Crashed fights: 0.

Sample teams (the first seed of each cell) are in `docs/gym_sims.json` and `docs/gym_sims_baseline.json`.
