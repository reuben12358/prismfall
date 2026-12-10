# Mirror Arena - headless test

22/22 checks passed (tools/harness/run_mirror_arena.rb).


## 1. Hiding and finding
- PASS Double Team raises evasion two stages a time
- PASS each raised stage is a stage of critical-hit chance for the one hiding, up to three (2 after one Double Team, 3 after two)
- PASS a reflected beam is x2 into a hidden target
- PASS and a special beam finds a target at +6 evasion (Ice Beam lands)
- PASS a physical contact move that misses goes through a mirror: the user loses 1/4 max HP (60,000 -> 45,000)
- PASS and the target it missed loses one of its reflections (a stage of raised evasion; it Double Teams again after)
- PASS with nobody hiding a beam is an ordinary beam and there is no extra critical-hit chance

## 2. Light, Mirror Shot, screens, Mirror Coat
- PASS light x1.5 (Flash Cannon), Mirror Shot x2, Tackle untouched
- PASS Mirror Shot always lowers accuracy
- PASS Reflect lasts 3 turns longer (7 left after its own round) and gives the user +1 evasion
- PASS Flash lowers accuracy two stages (-1 -> -3)
- PASS a Mirror Coat that lands: +1 evasion, +1 Defense, +1 Sp. Def

## 3. What comes in
- PASS Sand Veil +1 evasion on entry
- PASS a held Bright Powder +1 evasion on entry
- PASS Keen Eye +1 accuracy and Laser Focus on entry
- PASS Illuminate lowers the foe's accuracy one stage
- PASS Synthetic Seed: +1 evasion, used up

## 4. The shatter
- PASS a quake shatters every mirror -> Inverse, and the user loses 1/4 max HP to the glass (60,000 -> 45,000)
- PASS Shell Armor is behind cover
- PASS Topsy-Turvy (on a foe with a stat to turn over) rights the world and the mirrors with it -> Mirror Arena
- PASS a second quake on the Inverse field cuts nobody

## 5. The maps
- PASS the Mirror Mere, the Hall of Mirrors and the Speculum are the Mirror Arena; the Looking-Glass Wood and the Undercroft keep their own
