# Imprint Relics

Held items that each make one underused Velmora species better at being itself: our version of Rejuvenation's
crests. Gemini proposed them in the density benchmark (2026-11-22: "15-20 'Imprint Relics' (Crest-style held items)
buffing underused Velmora staples"); DENSITY_STANDARD.md deferred them until after Ch21; Reuben, 2026-12-11:
"u can start work on it right now".

- Code: `plugins/Prismfall Core/040_ImprintRelics.rb`. Items: `pbs/items_relics.txt`. On the map:
  `mapgen/layouts/story_relics.py`. Test: `tools/harness/run_relics.rb` (60 checks, part of `tools/run_checks.sh`).
- Icons: none yet (Gemini, see `gemini_recommends/2026-12-11_claude-imprint-relics/NOTES.md`).

## Lore

A heartstone (a Mega Stone) is an Imprint that pearled *inside* a line of Pokémon. A relic is the other way round: an
ordinary thing *outside* them (a shed antler, a spool of web, an old pendulum) that one line nested in, carried or
fought over for generations, until the Imprint around it learned that one Pokémon's shape. Held by that species, it
remembers what the line can be; held by anything else, it is a feather or a belt. Nobody makes them. They are found
where the line lives, which is why each one sits on a map its species is caught on.

In battle the first time a relic wakes it says so once: "Noctowl's Night-Watch Feather stirred. It remembers what
Noctowl can be!"

## Rules

- Only the species named works its relic (any form, not the pre-evolutions). Transform doesn't copy it.
- A relic can't be knocked off, stolen, tricked away or swapped. Klutz, Embargo and Magic Room still switch it off.
- Price 0: not sold, not bought. One of each, found on the map.
- Why these eighteen: fully evolved species that live on several Velmora maps, have **no Mega** in our data (Megas
  already carry that layer for their lines; DENSITY_STANDARD's objection), and sit at or under about 485 base stats.
  Several read what is special about Prismfall: the field under them, the clock, the weather.

## The eighteen

| Relic | Species | What it does | Found (map, where) |
|---|---|---|---|
| Night-Watch Feather | Noctowl | Sp. Atk x1.5. In the dark (night by the clock, or New Moon, Starlight, Eclipse Finalis, Cave, Deep Earth, Dark Crystal), its moves never miss and crit one stage more easily | 562 The Rimewood (8,34) |
| Imprint Antler | Sawsbuck | Its Normal type becomes the land's type: the field's Camouflage type, or with no field its season's (spring Fairy, summer Fire, autumn Ground, winter Ice). It changes when the field changes. Normal moves turn the same type, x1.2. Attack x1.2 | 682 The Royal Chase (73,49) |
| Spinner's Spool | Ariados | Spins a Sticky Web under the foe the first time it enters (not where webs fail, e.g. Eclipse Finalis). Speed x1.5. A sure critical hit on a poisoned or slowed foe | 566 Spinners' Rise (60,91) |
| Fiddle Bow | Kricketune | Sound moves x1.5. Speed x1.2 | 540 Thistledown Lea (4,34) |
| Star Glove | Ledian | Punching moves strike three times (only the first can add an effect). Under the stars (night, Starlight, New Moon) its Speed doubles | 525 Gossamer Deepwood (3,5) |
| Neon Fin | Lumineon | Water moves x1.3, Sp. Def x1.3. Entering in the dark or Underwater, it lowers each foe's accuracy one stage | 901 Hallow Strait Seabed (24,38), hidden |
| Quake Whisker | Whiscash | Grass moves hit it for normal damage (a quarter of 4x; a half of 2x on the Velmoran form). Attack and Sp. Atk x1.2; Earthquake, Magnitude, Bulldoze, Fissure, Stomping Tantrum, High Horsepower x1.5 | 628 Sinkfield (28,9) |
| Old-World Scale | Relicanth | Attack x1.3, Sp. Def x1.5. Ancient Power always raises its stats | 824 Aurelia, the Drowned Spires (44,46), hidden |
| Falls Horn | Seaking | Horn and drill moves (Megahorn, Horn Attack, Horn Drill, Smart Strike, Drill Run, Horn Leech, Fury Attack) and Waterfall x1.5; Waterfall flinches half the time | 681 Prism Falls (114,63) |
| Glowcap | Shiinotic | Draining moves restore 3/4 of the damage. Sp. Atk x1.3, Sp. Def x1.2 | 860 The Gloamwood (16,48) |
| Sandcastle Shell | Palossand | Defense x1.3. Water moves deal half and raise its Defense two stages. In sand (Sandstorm, Desert, Beach) it heals 1/8 a turn | 528 Marram Down (8,64) |
| Sunscale | Druddigon | Fire and Dragon moves x1.3. In harsh sun or on hot ground (Volcanic, Desert, Wildfire, Eclipse Finalis, Ashen Waste) it heals 1/8 a turn | 666 The Cinderhorn Caldera (16,23) |
| Ember Shell | Magcargo | Shell Smash costs it no Defense or Sp. Def. Fire moves x1.2 | 662 The Cinderglass Barrens (53,32) |
| Old Pendulum | Hypno | Hypnosis hits 90% of the time. Its attacks deal x1.5 to a sleeping foe; Dream Eater restores 3/4. (With the "Into the dream" combo: Hypnosis then Dream Eater on New Moon, Starlight or Fairy Tale makes Mindscape.) | 768 The Dreaming Quarter (19,13), hidden |
| Crystal Silk | Galvantula | Electroweb and Struggle Bug double in power and never miss. Speed x1.2 | 703 Gossamer Heartwood (58,17) |
| Floe Pearl | Dewgong | Defense and Sp. Def x1.3. In snow or hail, or on a Frozen Lake or Snowy Mountain, it heals 1/8 a turn | 565 Gullcry Caves B1F (16,16) |
| Stench Gland | Skuntank | Poison and Dark moves x1.3. A foe that touches it loses one Attack stage | 640 Leechman's Walk (49,41) |
| Sumo Belt | Hariyama | Arm Thrust always strikes five times at double power. The first hit it takes after entering deals half | 684 Grudgestone Quarry (46,33) |

Each relic replaced one ordinary item the map's layout already placed at that spot (a Potion, a spare Poké Ball, a
Max Revive), so it sits where the player can already reach. `story_relics.py` stops with an error if that item ever
moves, so a layout change can't drop a relic silently.

## Measured (run_relics.rb, real engine, fixed rolls)

Every multiplier above is checked against the same Pokémon without its relic (Noctowl's Hyper Voice 137 vs 92, the Velmoran form's 109 vs 73;
Whiscash's Earthquake x1.8; Ledian's Mach Punch three hits; Hariyama's first hit taken half; Shiinotic's Giga Drain
heals 0.75 of the damage), plus: a pre-evolution holding the relic gets nothing, Knock Off and Trick can't take it,
Sawsbuck changes type when the field changes, Ariados's web doesn't appear on Eclipse Finalis.

## Not done yet

- Trainers holding relics (the bosses and aces that use these species): part of the boss pass.
- The AI counts a relic's damage multipliers (its estimate runs the same item handlers) but not its other effects
  (extra hits, the web, healing, the type change).
- Icons (Gemini).
