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

**His crew** (`[SAILOR,Bob]`, Standard Lv 52-55; Hard +3 levels, 31 IVs; Casual -4, no items):

| Name | Pokémon | Why | Set |
|---|---|---|---|
| SpongeBob | Pyukumuku | cheerful, unkillable, keeps bouncing back | Innards Out; Counter, Mirror Coat, Recover, Soak; Leftovers |
| Patrick | Starmie | a starfish (who mostly sleeps) | Natural Cure; Rest, Sleep Talk, Surf, Thunderbolt; Chesto Berry |
| Squidward | Octillery | the grumpy octopus | Sniper; Octazooka, Ice Beam, Sludge Bomb, Gunk Shot; Scope Lens |
| Sandy | Floatzel | the squirrel in a diving suit, karate | Swift Swim; Liquidation, Brick Break, Aqua Jet, Bulk Up; Mystic Water |
| Plankton | Wishiwashi | tiny, until it schools and has a plan | Schooling; Hydro Pump, Earthquake, Endeavor, Double-Edge; Sitrus Berry |
| Mr. Krabs | Kingler (ace) | the crab, who takes your stuff | Hyper Cutter; Crabhammer, Thief, Swords Dance, X-Scissor; Life Orb |

Underwater suits them: Water x1.5, Thunderbolt never misses, Octazooka and Crabhammer boosted, Swift Swim acts as
rain, and the player's Fire moves fizzle.

**His shop:** Prism Scale (Feebas), Deep Sea Tooth and Deep Sea Scale (Clamperl), Dragon Scale (Seadra), King's
Rock (Poliwhirl, Slowpoke), Water Stone, and the two old water fossils, Helix (Omanyte) and Dome (Kabuto), which
Sahar's Dig Lab in Duneholt revives. Standard prices.

- Code: `plugins/Prismfall Trials/019_Trials_Bob.rb`; map: `mapgen/layouts/story_bob.py` (658 rebuilt);
  test: `tools/harness/run_bob.rb` (10 checks, in run_checks).
- For Gemini, if you want it: a shack sign ("Bob's Bottom-Feeder Bargains"), and a fry-cook trainer sprite for him.
  He's a Sailor for now.
