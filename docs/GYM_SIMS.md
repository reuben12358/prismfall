# Gym simulations with only the Pokémon available (act floors)

Reuben, 2026-12-14: "using ONLY the pokemon available to you in the availability listed above, run simulations to see whether the teams would make them or not". `tools/harness/run_gym_sims.rb`: real Essentials v21.1 battle code with every Prismfall plugin (fields, Megas, Z-moves), AI on both sides, **Standard**, the real Warden fight (`Prismfall.gym_battle`, its field, single or double) at its level cap. 24 seeded fights per cell.

**The pool** for Gym n: every Pokémon in `design/pokemon_by_badge.csv` the player can have before Gym n, minus legendaries and the other 26 starters, minus any whose band (Smogon peak since Gen 4) isn't open yet: D Act I, C Act II, B Act III, A Act IV, S Act V (one banded too high stays unevolved). Plus one starter of 27 by seed. **Baseline** = the same with no floors (everything the current distribution gives).

**TYPICAL** = a casual player: catches drawn toward stronger species with types spread, 1-2 levels under the cap, level-up moves and the TMs out by then, everyday held items. **PREPARED** = a careful player: the six best answers in the pool to that Warden's real team, all at the cap, good IVs/EVs, moves picked for the fight, role items, and from the Ring (15 badges) a Mega and a Z-crystal. Six Pokémon from Gym 1 on, as in BALANCE.md §9. The AI plays worse than a person, so read these as relative: the floors' effect is the gap to the baseline.

| Gym | Warden | Act | Pool (floors / all) | Typical, floors | Typical, all | Prepared, floors | Prepared, all | With the floors |
|---|---|---|---|---|---|---|---|---|
| 1 | Kaito (Fighting) | I | 88 / 98 | 4% (1/24) | 29% (7/24) | 71% (17/24) | 79% (19/24) | makes it |
| 2 | Dorian (Normal) | I | 88 / 98 | 4% (1/24) | 12% (3/24) | 75% (18/24) | 92% (22/24) | makes it |
| 3 | Tamsin (Bug, double) | I | 253 / 298 | 0% (0/24) | 8% (2/24) | 67% (16/24) | 83% (20/24) | makes it |
| 4 | Marisol (Water) | I | 338 / 422 | 4% (1/24) | 0% (0/24) | 58% (14/24) | 46% (11/24) | makes it with work |
| 5 | Rook (Electric) | I | 393 / 506 | 0% (0/24) | 0% (0/24) | 29% (7/24) | 46% (11/24) | **the floors wall it** (46% without them) |
| 6 | Sahar (Ground) | II | 446 / 549 | 0% (0/24) | 8% (2/24) | 42% (10/24) | 33% (8/24) | makes it with work |
| 7 | Corvin (Poison, double) | II | 472 / 583 | 0% (0/24) | 8% (2/24) | 29% (7/24) | 29% (7/24) | hard with or without the floors |
| 8 | Brann (Fire) | II | 505 / 623 | 0% (0/24) | 0% (0/24) | 25% (6/24) | 58% (14/24) | **the floors wall it** (58% without them) |
| 9 | Juno (Grass) | III | 608 / 686 | 12% (3/24) | 8% (2/24) | 100% (24/24) | 100% (24/24) | makes it |
| 10 | Anja (Ice) | III | 622 / 704 | 0% (0/24) | 0% (0/24) | 38% (9/24) | 50% (12/24) | makes it with work |
| 11 | Odessa (Flying, double) | III | 625 / 709 | 0% (0/24) | 0% (0/24) | 29% (7/24) | 62% (15/24) | **the floors wall it** (62% without them) |
| 12 | Ilsa (Psychic) | III | 639 / 731 | 0% (0/24) | 4% (1/24) | 67% (16/24) | 33% (8/24) | makes it |
| 13 | Bastian (Rock) | IV | 727 / 740 | 12% (3/24) | 8% (2/24) | 75% (18/24) | 88% (21/24) | makes it |
| 14 | Ysolde (Ghost) | IV | 741 / 754 | 0% (0/24) | 4% (1/24) | 38% (9/24) | 42% (10/24) | makes it with work |
| 15 | Magnus (Steel) | IV | 748 / 762 | 0% (0/24) | 0% (0/24) | 17% (4/24) | 21% (5/24) | hard with or without the floors |
| 16 | Nyx (Dark, double) | IV | 755 / 770 | 0% (0/24) | 0% (0/24) | 88% (21/24) | 100% (24/24) | makes it |
| 17 | Celestine (Fairy, double) | V | 775 / 775 | 0% (0/24) | 0% (0/24) | 62% (15/24) | 62% (15/24) | makes it |
| 18 | Sigrun (Dragon) | V | 777 / 777 | 0% (0/24) | 0% (0/24) | 8% (2/24) | 8% (2/24) | hard with or without the floors |

- Typical, floors: 9 of 432 won (2%).
- Prepared, floors: 220 of 432 won (51%).
- Typical, baseline: 22 of 432 won (5%).
- Prepared, baseline: 248 of 432 won (57%).

## Where the floors cost a careful player most

Prepared win rate without the floors -> with them, and the answers to that Warden's type the player could catch by then that the floors keep out (band in brackets):

- **Gym 2 Dorian** (Normal, 92% -> 75%): no answer to its type is held back: the stronger all-round picks are.
- **Gym 3 Tamsin** (Bug, 83% -> 67%): 7 answers held back, e.g. Crobat (A), Shuckle (B), Talonflame (A), Crustle (C), Golbat (C), Pelipper (A), Fletchinder (C).
- **Gym 5 Rook** (Electric, 46% -> 29%): 9 answers held back, e.g. Mamoswine (A), Seismitoad (C), Excadrill (A), Nidoking (B), Nidoqueen (B), Gastrodon (A), Quagsire (A), Dugtrio (A).
- **Gym 8 Brann** (Fire, 58% -> 25%): 39 answers held back, e.g. Gyarados (A), Milotic (A), Mamoswine (A), Aggron (B), Glimmora (A), Cloyster (S), Hippowdon (A), Vaporeon (A).
- **Gym 11 Odessa** (Flying, 62% -> 29%): 15 answers held back, e.g. Tyranitar (A), Baxcalibur (S), Magnezone (A), Mamoswine (A), Glimmora (A), Jolteon (A), Cloyster (S), Aerodactyl (A).

Crashed fights: 0.

Sample teams (the first seed of each cell) are in `docs/gym_sims.json` and `docs/gym_sims_baseline.json`.
