# Deep Earth - headless test

26/26 checks passed (tools/harness/run_deep_earth.rb).


## 1. The pull
- PASS gravity is on for the whole battle (nine rounds) and never 'returns to normal'
- PASS the field says so when it starts
- PASS every Pokemon weighs twice as much
- PASS a Flying type is on the floor, and Fly can't be chosen
- PASS Ground moves reach a Flying type down here (and not above)
- PASS Contrary stays off the floor all the same, and says so

## 2. The damage rules, against the same hits with no field
- PASS crashing, hammer and throwing moves x1.5 (Body Slam, Hammer Arm, Storm Throw)
- PASS Ground x1.5, Rock x1.3, Psychic x1.3 (Earthquake, Rock Slide, Psyshock)
- PASS Smack Down x2, its own boost and not Rock's as well
- PASS a quick move x0.7 (Quick Attack), a slow one x1.3 (Avalanche), Tackle untouched
- PASS Low Kick: x1.5, and the wall weighs twice as much (85.5 kg -> 171 kg: power 80 -> 100), x1.875 in all
- PASS Seismic Toss deals 1.5x the user's level (150 against 100)
- PASS the deep speaks for the Pokemon
- PASS Ground gets no boost into a Ground type

## 3. The move Gravity
- PASS Gravity does not fail: the deep answers and the foe loses half the HP it has left (60,000 -> 30,000 -> 15,000)
- PASS a boss Pokemon holds against it (its HP is untouched)

## 4. Abilities, items, the seed, the weather
- PASS Heavy Metal: +1 Defense and -1 Speed on entry
- PASS Light Metal: +1 Speed on entry
- PASS a held Magnet: +1 Sp. Atk and -1 Speed on entry
- PASS Telluric Seed: +1 Defense, used up, and the holder weighs four times its weight above (doubled, and doubled again)
- PASS a Float Stone's holder is x1.2 as fast
- PASS Autotomize raises Speed three stages
- PASS Eerie Impulse lowers Sp. Atk three stages
- PASS rain can't reach this far down
- PASS a sandstorm lasts 3 turns longer (7 left after its own round, not 4)

## 5. The two maps
- PASS the floor of the Lightless Deep and the Wyrmscar Rift are Deep Earth; the level above and The Throat keep their own
