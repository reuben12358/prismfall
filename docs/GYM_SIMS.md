# Gym simulations with only the Pokémon available (act floors)

Reuben, 2026-12-14: "using ONLY the pokemon available to you in the availability listed above, run simulations to see whether the teams would make them or not". `tools/harness/run_gym_sims.rb`: real Essentials v21.1 battle code with every Prismfall plugin (fields, Megas, Z-moves), AI on both sides, **Standard**, the real Warden fight (`Prismfall.gym_battle`, its field, single or double) at its level cap. 24 seeded fights per cell.

**The pool** for Gym n: every Pokémon in `design/pokemon_by_badge.csv` the player can have before Gym n, minus legendaries and the other 26 starters, minus any whose band (Smogon peak since Gen 4) isn't open yet: D Act I, C Act II, B Act III (from the 9th seal), A Act IV, S Act V (one banded too high stays unevolved). Plus one starter of 27 by seed. Since 2026-12-14 that IS the game: the strong Pokémon were moved to their acts (wild tables, evolution floors, gifts). **Before** = the distribution as it was before the move, every Pokémon allowed (`docs/gym_sims_baseline.json`).

**TYPICAL** = a casual player: catches drawn toward stronger species with types spread, 1-2 levels under the cap, level-up moves and the TMs out by then, everyday held items. **PREPARED** = a careful player: the six best answers in the pool to that Warden's real team, all at the cap, good IVs/EVs, moves picked for the fight, role items, and from the Ring (15 badges) a Mega and a Z-crystal. Six Pokémon from Gym 1 on, as in BALANCE.md §9. The AI plays worse than a person, so read these as relative: the floors' effect is the gap to the baseline.

| Gym | Warden | Act | Pool (now / before) | Typical, now | Typical, before | Prepared, now | Prepared, before | Now |
|---|---|---|---|---|---|---|---|---|
| 1 | Kaito (Fighting) | I | 87 / 98 | 0% (0/24) | 29% (7/24) | 71% (17/24) | 79% (19/24) | makes it |
| 2 | Dorian (Normal) | I | 87 / 98 | 17% (4/24) | 12% (3/24) | 79% (19/24) | 92% (22/24) | makes it |
| 3 | Tamsin (Bug, double) | I | 252 / 298 | 0% (0/24) | 8% (2/24) | 67% (16/24) | 83% (20/24) | makes it |
| 4 | Marisol (Water) | I | 338 / 422 | 8% (2/24) | 0% (0/24) | 58% (14/24) | 46% (11/24) | makes it with work |
| 5 | Rook (Electric) | I | 393 / 506 | 0% (0/24) | 0% (0/24) | 29% (7/24) | 46% (11/24) | **the floors wall it** (46% before) |
| 6 | Sahar (Ground) | II | 446 / 549 | 4% (1/24) | 8% (2/24) | 42% (10/24) | 33% (8/24) | makes it with work |
| 7 | Corvin (Poison, double) | II | 472 / 583 | 4% (1/24) | 8% (2/24) | 29% (7/24) | 29% (7/24) | hard with or without the floors |
| 8 | Brann (Fire) | II | 505 / 623 | 0% (0/24) | 0% (0/24) | 25% (6/24) | 58% (14/24) | **the floors wall it** (58% before) |
| 9 | Juno (Grass) | III | 542 / 686 | 0% (0/24) | 8% (2/24) | 92% (22/24) | 100% (24/24) | makes it |
| 10 | Anja (Ice) | III | 622 / 704 | 0% (0/24) | 0% (0/24) | 25% (6/24) | 50% (12/24) | **the floors wall it** (50% before) |
| 11 | Odessa (Flying, double) | III | 625 / 709 | 0% (0/24) | 0% (0/24) | 29% (7/24) | 62% (15/24) | **the floors wall it** (62% before) |
| 12 | Ilsa (Psychic) | III | 639 / 731 | 8% (2/24) | 4% (1/24) | 67% (16/24) | 33% (8/24) | makes it |
| 13 | Bastian (Rock) | IV | 727 / 740 | 4% (1/24) | 8% (2/24) | 75% (18/24) | 88% (21/24) | makes it |
| 14 | Ysolde (Ghost) | IV | 741 / 754 | 0% (0/24) | 4% (1/24) | 38% (9/24) | 42% (10/24) | makes it with work |
| 15 | Magnus (Steel) | IV | 748 / 762 | 0% (0/24) | 0% (0/24) | 17% (4/24) | 21% (5/24) | hard with or without the floors |
| 16 | Nyx (Dark, double) | IV | 755 / 770 | 4% (1/24) | 0% (0/24) | 92% (22/24) | 100% (24/24) | makes it |
| 17 | Celestine (Fairy, double) | V | 775 / 775 | 0% (0/24) | 0% (0/24) | 62% (15/24) | 62% (15/24) | makes it |
| 18 | Sigrun (Dragon) | V | 777 / 777 | 0% (0/24) | 0% (0/24) | 8% (2/24) | 8% (2/24) | hard with or without the floors |

- Typical, now: 12 of 432 won (3%).
- Prepared, now: 217 of 432 won (50%).
- Typical, before: 22 of 432 won (5%).
- Prepared, before: 248 of 432 won (57%).

## Where the floors cost a careful player most

Prepared win rate before -> now, and the answers to that Warden's type the player could catch by then that the floors keep out (band in brackets):

- **Gym 3 Tamsin** (Bug, 83% -> 67%): 7 answers held back, e.g. Crobat (A), Shuckle (B), Talonflame (A), Crustle (C), Golbat (C), Pelipper (A), Fletchinder (C).
- **Gym 5 Rook** (Electric, 46% -> 29%): 9 answers held back, e.g. Mamoswine (A), Seismitoad (C), Excadrill (A), Nidoking (B), Nidoqueen (B), Gastrodon (A), Quagsire (A), Dugtrio (A).
- **Gym 8 Brann** (Fire, 58% -> 25%): 39 answers held back, e.g. Gyarados (A), Milotic (A), Mamoswine (A), Aggron (B), Glimmora (A), Cloyster (S), Hippowdon (A), Vaporeon (A).
- **Gym 10 Anja** (Ice, 50% -> 25%): 28 answers held back, e.g. Metagross (A), Tyranitar (A), Arcanine (A), Volcarona (S), Magnezone (A), Annihilape (S), Glimmora (A), Lucario (A).
- **Gym 11 Odessa** (Flying, 62% -> 29%): 15 answers held back, e.g. Tyranitar (A), Baxcalibur (S), Magnezone (A), Mamoswine (A), Glimmora (A), Jolteon (A), Cloyster (S), Aerodactyl (A).

Crashed fights: 0.

Sample teams (the first seed of each cell) are in `docs/gym_sims.json` and `docs/gym_sims_baseline.json`.
