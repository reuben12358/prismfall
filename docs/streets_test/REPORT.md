# Back Alley and City - headless test

30/30 checks passed (tools/harness/run_streets.rb).


## 1. Back Alley: the damage rules, against the same hits with no field
- PASS physical Dark x1.5 (Crunch); special Dark gets nothing (Dark Pulse)
- PASS Bug, Poison and Steel x1.3 (Bug Buzz, Sludge Bomb, Flash Cannon); Fairy x0.5 (Moonblast); Ember untouched
- PASS a knife in the dark x1.5, its own boost only: Night Slash (not x2.25), X-Scissor (not x1.95)
- PASS watch your back x1.5 (Poison Jab, not x1.95)
- PASS First Impression x1.5 (and Dark type: still neutral into a Water type)
- PASS the alley speaks for the Pokemon
- PASS Thief x2 when there is something to take, and the user ends up holding it
- PASS with its hands full the second Thief is an ordinary one (x1)
- PASS Hustle is x1.75 strong here, not x1.5 (x1.167 on top)

## 2. Back Alley: the other rules
- PASS healing is cut by a third: Recover restores 20,000 of 60,000, not 30,000
- PASS Poison Gas leaves its target badly poisoned
- PASS Nasty Plot raises Sp. Atk three stages
- PASS Snarl lowers Sp. Atk two stages
- PASS Pickpocket +1 Attack on entry
- PASS Anticipation +1 Defense and +1 Sp. Def on entry
- PASS Frisk keeps the item it finds
- PASS Synthetic Seed: +1 Attack and +1 accuracy, used up
- PASS a knockout with Pursuit gives +1 Speed

## 3. The City
- PASS physical Normal x1.5 (Body Slam); special Normal gets nothing (Hyper Voice)
- PASS Bug, Poison and Steel x1.3; Fairy and Dark untouched here
- PASS street moves x1.5, their own boost only: Pay Day (not x2.25), First Impression
- PASS Early Bird +1 Attack on entry
- PASS Frisk lowers the foe's Sp. Def one stage
- PASS Work Up raises Attack and Sp. Atk two stages
- PASS Poison Gas leaves its target badly poisoned here too
- PASS healing is not cut on the open street: Recover restores a full half
- PASS Recycle brings the berry back and raises one stat at random

## 4. Each turns into the other
- PASS noise brings the watch: Back Alley -> City
- PASS a thief on the run: City -> Back Alley

## 5. The maps
- PASS the Long Drop and the Lowlight are the Back Alley; the Smokestack Parade and Lower Crownhaven's three street maps are the City; the Tailings and the Concourse keep their own
