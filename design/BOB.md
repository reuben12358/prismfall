# Bob of Lantern Isle (sidequest `SQ_BOB`, 2026-12-11)

Reuben: "why dont we make a sidequest trainer named bob who has pokemon themed around spongebob / this trainer
sells evolution items for specific water types in the game like prism scale, deepseatooth/scale and some weak
fossils / make his fight happen in underwater field and make the pokemon named after the correct spongebob
characters".

**Where:** a bait shack on **Lantern Isle (658)**, Lake Sallow, on the Sulfur Road (Ch9, before Gym 8; cap 56). A
sailor (`trainer_SAILOR`) at (31,28). Not on any board.

**The deal:** Bob won't sell to anyone his crew hasn't met, and his crew only meets people at the bottom of the
lake. "I'm ready! Are you ready?" The fight is on the **Underwater** field (his diving bell), and losing just sends
you back up (no white-out). Win, and the shop is open for good; the first Prism Scale is on the house.

**His crew** (`[SAILOR,Bob]`, Standard Lv 52-55; Hard +3 levels, 31 IVs; Casual -4, no items). Each is the Pokémon
that looks most like the character, whatever its type; no SpongeBob, because the trainer is Bob (Reuben, same
evening: "aside from patrick, everyone else can be a different pokemon, it doesnt have to be a water type ... u can
skip spongebob coz u know... the trainer is named bob").

| Name | Pokémon | Why | Set |
|---|---|---|---|
| Patrick | Starmie | the starfish (who mostly sleeps) | Natural Cure; Rest, Sleep Talk, Surf, Thunderbolt; Chesto Berry |
| Squidward | Grapploct | an upright blue octopus with a permanent scowl | Technician; Octolock, Liquidation, Drain Punch, Taunt; Mystic Water |
| Sandy | Greedent | the squirrel (Cheek Pouch, for Sandy *Cheeks*), and Superpower for her karate | Cheek Pouch; Superpower, Body Slam, Super Fang, Crunch; Sitrus Berry |
| Jellyfish | Jellicent (female) | the jellyfish | Water Absorb; Water Spout, Shadow Ball, Recover, Toxic; Leftovers |
| Gary | Magcargo | the snail in a shell (Bob's pet) | Weak Armor; Earth Power, Power Gem, Shell Smash, Recover; **Elemental Seed**: on the Underwater field it gives him +1 Speed and Aqua Ring and makes him pure Water, so the deep stops slowing him |
| Mr. Krabs | Kingler (ace) | the red crab, who takes your stuff | Hyper Cutter; Crabhammer, Thief, Swords Dance, X-Scissor; Life Orb |

Underwater suits Patrick, Jellyfish (Water Absorb drinks the sea) and Mr. Krabs, and Gary once his seed turns him
Water. Squidward and Sandy are land Pokémon in a diving bell: half Speed, and their physical non-Water hits are
halved (Squidward has Liquidation for that). Fire would fizzle, so Gary uses none. (Plankton, a Duosion, was in the
crew for an hour; Reuben swapped him for Jellyfish.)

**His shop:** Prism Scale (Feebas), Deep Sea Tooth and Deep Sea Scale (Clamperl), Dragon Scale (Seadra), King's
Rock (Poliwhirl, Slowpoke), Water Stone, and the two old water fossils, Helix (Omanyte) and Dome (Kabuto), which
Sahar's Dig Lab in Duneholt revives. Standard prices.

**No coming back stronger:** he's an optional fight, so the Cap Lock keeps his crew level with you
(`plugins/Prismfall Core/042_CapLock.rb`). His home is SQ_BOB's Chapter 9 cap, 56: take him on with a higher cap
and his crew has gained the difference (at Cap 72 they're Lv 69-71). At 56 or below they're as built.

- Code: `plugins/Prismfall Trials/019_Trials_Bob.rb`; map: `mapgen/layouts/story_bob.py` (658 rebuilt);
  test: `tools/harness/run_bob.rb` (14 checks, in run_checks); the pin: `tools/harness/run_cap_lock.rb`.
- For Gemini, if you want it: a shack sign ("Bob's Bottom-Feeder Bargains"), and a fry-cook trainer sprite for him.
  He's a Sailor for now.
