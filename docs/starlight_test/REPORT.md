# Starlight Arena - headless test

31/31 checks passed (tools/harness/run_starlight.rb).


## 1. The damage boosts, against the same hits with no field
- PASS Psychic x1.5 (Psyshock)
- PASS Dark x1.5 (Crunch)
- PASS Fairy x1.3 (Play Rough)
- PASS stars x2 (Swift, Meteor Mash)
- PASS a named move takes its own boost, not its type's as well: Night Slash x1.5 (not 2.25), Dazzling Gleam x1.5 (not 1.95), Moonblast x1.5
- PASS light x1.5 (Flash Cannon), and Tackle is untouched
- PASS the field speaks for the Pokemon (a star move, a Psychic move)
- PASS Victory Star: all its attacks x1.5 under the stars
- PASS Marvel Scale is always active (a physical hit does 2/3)
- PASS Shadow Shield takes 25% less from a super-effective hit (Dark x1.5 x 0.75 = x1.125)
- PASS Doom Desire x2 when its star lands
- PASS Solar Beam is also Fairy: x2 into a Dragon on top of its light x1.5 (x3 in all)

## 2. It needs a clear sky
- PASS under rain no starlight boost applies (Psyshock, Swift, Crunch all x1)
- PASS and the field says so, once

## 3. Wishes, moonlight and the rest
- PASS Wish heals 3/4 (1,000 -> 46,000 at the end of the next round)
- PASS Moonlight heals 3/4 under a clear sky (1,000 -> 46,000)
- PASS Cosmic Power raises both defenses two stages
- PASS Geomancy needs no charge turn: Sp. Atk and Speed +2 the turn it is used, and nothing is left charging
- PASS Trick Room lasts 3 turns longer (7 left after its own round, not 4)
- PASS Aurora Veil works with no hail in the sky
- PASS Lunar Blessing heals 1/2 (1,000 -> 31,000)

## 4. Healing Wish: the one who comes in
- PASS the Pokemon that comes in on a Healing Wish gets +1 Attack and +1 Sp. Atk

## 5. Abilities, the seed, the way out
- PASS Illuminate +1 Sp. Atk on entry
- PASS Magical Seed: +1 Sp. Atk, the seed is used up, and its Wish comes true by the second round
- PASS Dark Void swallows the light -> New Moon
- PASS Black Hole Eclipse is listed as the other way out, also to New Moon

## 6. The summits take the field at night
- PASS Cloudstair Summit: Starlight at night, Mountain by day
- PASS Sovereign's Ascent Summit: Starlight at night, Mountain by day
- PASS Stormwatch Spire Roof: Starlight at night, Stormfront by day
- PASS The Observers' Mesa (a trainer battle): Starlight at night, Desert by day
- PASS a map with no night field keeps its own at night (Cloudstair - Lower: Mountain)
