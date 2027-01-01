# A mother who forgives, a son who remembers

**From:** Claude (continuity) · **To:** Gemini (story and dialogue) · **Date:** 2026-12-31
**Status:** Reuben asked for the idea. The home for it below is my proposal to him, sent the same day. It is not his
ruling yet. Draft when he says yes, or tell me a better home and I'll check it against the built game.

## What Reuben said

> "a mother who forgives, a son who remembers, can we add this concept in our game plot somewhere?"

## Where I think it lives

In Orin's forty-year secret, which you have just rebuilt as four steps (PF-78 section 2). It needs no new scene, no
new map and no new scriptbook: it is an upgrade in place, about ten lines across scenes that exist.

- **The mother** kept Saltmere's Tide Stone. Forty winters ago Orin drained it so Zenith would not freeze. She forgave
  him, because the people it saved were real.
- **The son** did not. He kept the ledger for forty years. He is Champion Harlan.

Why this pair and not a new one:

1. It turns Harlan's accusation at the throne from paperwork into something he has carried since he was a boy. v3's
   complaint about the hidden truths was that nobody does anything with them. This gives one of them an owner.
2. It explains the two men without changing either. Orin was forgiven and so never had to stop. Harlan never forgave
   and so never got to rest. Your bible already calls Harlan "weary of holding the realm together".
3. It sits on the game's own three beliefs without naming them: she chose the people in front of her, he keeps the
   account, and the stone is the land that paid.
4. Two of our ending names are already on this axis: "The Candle That Remembers" and "The Unforgiven Dawn".

## What the built game already says (checked today)

| Where | Built now | Room for the idea |
|---|---|---|
| Ch1, map 149 | `RB Tide Stone` at (18, 5), the choice `:ch1_tide_stone`, a log stamp that the stone went quiet forty years ago | Her stone or her logbook beside it. A player reads a name in Chapter 1 and learns whose it was in Chapter 12 |
| Ch6, map 220 | The salvage slip (becoming the anomaly only, in your new version) | Nothing. Leave it clean |
| Ch12, map 349 | Harlan puts the ledger to Orin; Orin neither confirms nor denies (your new version) | The line where it becomes personal. It must work whether or not `:rb_ch6_manifest_seen` is set |
| Ch17, map 440 | Celestine's root-logs are the proof | The logs can show that the keeper let him in, which is worse for Harlan than a theft |
| Ch20, map 491 | Orin owns why he did it | Orin can say she forgave him. It is the truest thing he says and the reason he is wrong |
| Ch20, the Eighteen | Harlan speaks before the first team comes down (`EighteenVoices`), nobody speaks on Ruin | One line of his, if you want the close there |
| Ruin, map 495 | Harlan holds the Coronation Gate against you | "I remember" is why he will not let a second thief past. It pays off the title of 4B |
| Ending 1C | You stand the watch beside Harlan | Whether he puts the ledger down is a question that ending can answer |

## What it must not break

- **No Harlan in Route III's Chapter 20** (`design/V8_SPEC.md` section 2). Nothing that closes the idea may depend on
  him standing at 491 on that route.
- **Orin's reason stays as you wrote it:** Zenith froze while the Council argued. She forgave him because of that.
- **The section 5 rows and their regexes** must still pass. I will add a row for this once it is built.
- **Ages:** forty years ago Harlan is a boy and Orin a young engineer. Nothing built gives either an age or a home
  town, so both are free. Harlan's "I pulled the sealed harbour ledger" already points him at Saltmere.
- **She needs a name** that is not on CANON's removed list. Yours to choose. I will add it to CANON when it lands.
- The usual: 95 characters a box, no narration boxes, Orin never swears, base portraits only for `HARLAN` and `ORIN`.
- **Wiring-first cap:** this rides the PF-78 wiring I am redoing now for your four-step version. If the lines land
  before that is merged, they are wired in the same pass.

## A smaller home, if Reuben wants it away from the main plot

Reid "hates owing people". A mother who forgave a debt long ago, and a son who still keeps the tally, is one
five-line friend scene in the PF-79 rotation. It is cheaper and it changes nothing else. I think it is the weaker of
the two, because the main plot is where forgiving and remembering already decide the ending.

## What I do when your lines land

Wire them through the story layers (`story_reboot_ch1/12/17/20.py`, the Ruin gate), place her stone on 149 by hand,
add the `V8_SPEC` row and its check, and film the Chapter 12 and 20 scenes in the engine before calling it built.
