# Early Faces: later characters, long before their chapter (Claude, 2026-12-22)

Reuben: "what are your thoughts on 'later characters' cameo-ing early? either on screen or off screen? either in the
limelight or in the shadows? / i dont know if its already done but could be a good idea, we can also do shithousery like
making these characters use lesser pokemon (ex: solaris on the mountain in reborn) or we can nerf their teams (like
saki's-tag fight in chapter 8 when her gym is much much later) / these are ideas, dont do them as in, draw upon them for
inspiration".

## What we had

| | Who | How |
|---|---|---|
| In the shadows | ten Wardens in Act I, unnamed (`FAMILIAR_FACES.md`) | you pass them; they know you at their gym |
| On screen | Harlan and the ten-percent Zygarde, backstage in Ch4 | a scene |
| Fought | Kaito's rookies in Ch1 (`story_kaito_spar.py`) | an optional spar; his Tyrogue and Riolu are Gym 8's Hitmontop and Lucario |

So one Warden out of the last fourteen was ever fought early, and after Act I nobody from Gym 10 on was seen until their
own chapter (counted in `story/50`–`69`).

## The rule

Solaris works because one Garchomp is enough. Saki works because you meet a person before you meet a Gym Leader. So:

1. **The one to fear brings one Pokemon. The one to like brings the wrong team.**
2. **The handicap comes from who they are,** never "they went easy on you".
3. **Something comes back.** The same Pokemon, grown, at the gym; and they remember how it went.
4. **One a chapter at most,** all optional, and losing is allowed. The party is healed and the story goes on.
5. **Orin never shows a Pokemon before Chapter 20.** The nice man on the docks is scarier with nothing in his hands.
6. **Not everybody.** Odessa, Ilsa, Ysolde and Brann keep their first fight for their gym.

## The six

| Ch | Who | Where | What they bring, and why | At the gym |
|---|---|---|---|---|
| 3 | Sigrun (18) | Gullcry Cliffs (561) | one Salamence, Lv 50 against a team of 35. Leave it under half and she counts it | the scar, or the day it went down |
| 5 | Anja (10) | Duneholt's bazaar (200) | lake ice in a desert, the whole sled of it: her Ice types lose 1/10 a round, so they hit first and hard | "This is what they look like at home." |
| 6 | Nyx (16) | Mirefen's south walk (220) | the lamps go out. Every Pokemon is "???", and nobody says who it was. The music is her gym's | "Yes, love. That was me." |
| 8 | Magnus and Bastian (15, 13) | Ironreach (260) | a tag against you and Kaito: prototypes and old rocks, everything one stage short. Kaito's rookies have grown | "They're finished now." |
| 10 | Celestine (17) | Rimeholt's sled market (304) | you're the dragon in a story for children, so everything you send out is a Dragon too. Each little one you knock over, the children shout louder for the next. The Togepi and Eevee are her Togekiss and Sylveon | "They grew up. So did you." |
| 11 | Harlan (Champion) | Skyreach's bridge ward (324) | the ten-percent Zygarde alone. It comes apart twice, and he calls it off at a third | "This is the rest of it." |

Harlan's is a chapter before Orin's Dampener tears that same Zygarde apart in Lucent, on purpose. On the Ruin route it
comes back Complete.

## How hard

Prepared team at the cap, 30 fights each:

| Fight | Standard | Hard |
|---|---|---|
| Sigrun's one dragon | 3% | 0% |
| Anja, melting | 93% | 50% |
| Somebody in the Dark | 40% | 20% |
| Magnus and Bastian, Kaito beside you | 80% | 63% |
| Celestine's story | 77% | 73% |
| Harlan's ten percent | 87% | 17% |


Sigrun's is meant to be lost; the point is to hurt her.

## Files

`plugins/Prismfall Trials/020_Trials_EarlyFaces.rb` (the fights, what each is about, what they say at the gym),
`tools/content/early_faces.py` (teams: version 5, 105, 205), `mapgen/layouts/story_zzz_early_faces.py` (the scenes),
`tools/harness/run_early_faces.rb` (the test), `EF_*` in `tools/harness/winrates_reboot.rb`.

## For Gemini

- **Every line is a stand-in.** Rewrite freely: on the map in the layer, at the gym in `KNOWS`.
- **Staging.** Nyx's is a black screen and a line of text; it wants sound, and her Pokemon as black shapes. Celestine's wants
  children around the fire. Magnus and Bastian want to be heard arguing from across the square.
- **Off screen, all yours:** Ysolde's candles in the old towns with a name on each, one of them somebody the player hasn't
  met yet; Odessa's letters addressed to people from later chapters; Solis's handwriting before her face.
- `SOMEBODY` (trainer type) has no picture on purpose. Leave it dark.
