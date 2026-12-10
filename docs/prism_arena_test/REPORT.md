# Prism Arena - headless test

29/29 checks passed (tools/harness/run_prism_arena.rb).


## 1. Flare: each Plate answers each side once
- PASS the default mode is :answer, and the arena starts with no borrowed field
- PASS the first Flamethrower is x1.3 of the second (1270 against 977)
- PASS the Flame Plate is lit for the player's side after it, and only once announced
- PASS Surf flares in its turn (x1.3 of the second Surf), lighting the Splash Plate
- PASS a foe that only splashes lights nothing
- PASS a Trainer's side has a ring: its first Body Slam is x1.3 of its second and lights the Blank Plate
- PASS a wild Pokemon's side has none: both Body Slams do the same, nothing lit for it
- PASS the player still has theirs in a wild battle

## 2. Ascend: a knockout makes the Plate of the blow ascend
- PASS a Fire knockout: the Volcanic Field is borrowed at the end of that round, the Flame Plate ascendant
- PASS it is announced at the knockout and again when it ascends
- PASS a Water knockout: the arena moves on to the Water Surface
- PASS a second Fire knockout changes nothing: each Plate ascends once
- PASS a round with no knockout changes nothing: there is no timer
- PASS a Grass knockout: the Flower Garden
- PASS eight rounds without a knockout: the Plates never turn

## 3. Chord: six Plates lit by one side
- PASS five Plates: no chord yet, Attack down five
- PASS the sixth Plate rings the chord: 1/4 HP back (20000 -> 35000)
- PASS and the lowered Attack is cleared (the Growl after it leaves -1, not -6)
- PASS it rings once: a seventh Plate does not heal again
- PASS the other side has not rung
- PASS the fifth Plate says one more rings the chord, once
- PASS FieldEffects.prism_ring gives a HUD the ring: six lit for the player, chord rung, nothing ascendant, a copy

## 4. The timed modes, and a boss forcing the Plates
- PASS :curated runs on the timer as before: three quiet rounds, then the Volcanic Field, then the Water Surface three rounds on
- PASS and announces each turn a round ahead
- PASS :custom cycles its own list on the timer (New Moon, Factory, New Moon)
- PASS [:turn] in :answer mode ascends the next Plate of the tour that has not ascended (Volcanic, then Water Surface)

## 5. The [:prism] contract
- PASS every key the bosses read is still there, with the four new ones
- PASS after a Fire knockout Arceus (Multitype) is Fire and the summary says so
- PASS Judgment took the ascendant Plate's type: after it only the Flame Plate is lit for the player, not the Blank one
