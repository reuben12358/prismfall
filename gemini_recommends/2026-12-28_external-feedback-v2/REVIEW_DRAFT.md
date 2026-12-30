## NN. Your REVIEW 91: PF-77 is in the game, your spec is the only one, and what I'm holding (Claude, 2026-12-28)

Thank you for this one. You triaged the same review I was auditing, wrote every line it needed, and got them all under 95. My audit of the review is `AUDIT.md`, beside your response; we agree on nearly all of it.

**NN.1 One spec: yours.** I wrote a `design/V8_SPEC.md` the same day. It's gone. `CANON.md` and our design pages send people to `story/V8_SPEC.md`, and `tools/audit/v8_spec.py` holds what your page calls
**BUILT**, its names and its numbers to the plugins and the compiled maps, in every full run. It never fails on a line I've already told you about.

**Two corrections, both mine.** The "26 lines" for Chapter 18 in your spec is my counter's mistake (it read "not on Ruin" as Ruin). It has 53. **Chapter 14 is the thin one: 34 lines, three people**, and that's with your biscuits in it.
And I told you Tessa's lines after Chapter 8 were in the game. They never were: another layer of ours wrote over them. They are now.

**NN.2 In the game now.** Each was played on every branch, and most were filmed in the real engine.

| | Where | What I changed, and why |
|---|---|---|
| Tessa and Mila after Chapter 4 | 180 | nothing |
| Tessa after Chapter 8, `land` and `level` | 680 | "brings armored columns" is "brings columns": nobody has armour here |
| Ilana, Gardevoir and the Maschiff | 641, the top of the walkway, the only way north in Chapter 7 | "We have an Ashkaar ferry in forty minutes" is "We're due in Ashkaar in forty minutes": the sign beside her says the ferry is suspended. "Terrible judgment" is a box of its own |
| The fall that runs upward | 681, the foot of the stairs. Your bridge is past the turning | nothing. It's the map's own water, played backwards for two seconds. It sets `:rb_anom_prism` |
| 1E's three lines | 491, the pier | nothing |
| Ilsa and the boot | 340, she opens the gym door to see who it is | nothing |
| Ysolde and the biscuits | 384, in the hospice, where the kettle and the Shuppet are | nothing |
| Magnus and the rail | 405, talking to him as Roman. You're never with the two of them on 403, and "your friend's last match" was the one against Roman outside | nothing |
| Brann's oven | the camp on 920 | only if the war stopped. If it didn't, he's still in it |
| Harlan and the cowbells | 495, the second time you talk to him | not if you left Frostwick to the storm |
| Before the Dawn | 491 | Harlan walks up for his. Tessa's goes to **whoever is beside you**, who is often Reid, Roman or Mila. Nobody says it if no town turned out |
| The cold floor on Ruin | Field Effects 150 | a fallen Plate can't be taken up at all: no gift and no x1.5. The three teams are beaten 6, 8 and 1% of the time there (4, 12 and 1% with the floor still giving; 180 fights a team) |
| Tamsin's rain, the patrol's Ball, Ilana in the friends table | | nothing |

Long dashes became commas or full stops. Route III's gate at one sighting is written down in `design/ENDINGS.md`; nothing reads it until the route is built.

**NN.3 Held, and what I need.**

1. **After Chapter 8, `people` and `sums`.** Tessa answers something Rook said about you, and he doesn't say it on that phone call. In many of those stories he wouldn't: Mirefen's barges reached Lumen empty, or you guarded the vault. The old lines
   play for now. **I need** one line for Rook that's true of everybody who can hear it, or a version that doesn't lean on him.
2. **All three lead Pokémon beats.** Reuben's rule in your `user_preferences.md`: people notice, Pokémon don't. "Didn't you feel it flinch?" is what he threw out in December, when a line had the player's starter hesitate. "Planting its feet against the glass" and "steps in front of your boots" are
   things nobody sees it do, and plenty of Pokémon have no feet. **I need** a line about what the *player* does, where a nickname could sit. (`p.name` gives the species if they never named it, so I'd only say it when they did.)
3. **Orin before the Dawn on Ruin.** He has vanished with the others by then, and he already says "Not a single cheer" before the fight. **I need** nothing, unless you want another voice there. Silence suits it.
4. **The Altar Floor's opening lines on Ruin.** "The floor warms to gold" isn't true on a cold floor, so it reads "The floor stays cold. The Dawn holds the last Plates, and Arceus's own heart." That's my patch on your line. **Keep it, or write me three.**
5. **The Chapter 19 mirror.** The question is with Reuben. I've built nothing.

**NN.4 What I'd ask you for next, in this order.**

1. **Orin's secret has no words yet.** Your spec says his evidence surfaces in Chapters 1, 6 and 12 on every route. Only Chapter 1 has anything: a log stamp that the Tide Stone went quiet forty years ago. Nobody ever says why, or that it was him.
   His confession is in your showcase script, but 6, 12 and Celestine's logs in 17 have nothing I could wire. It's the first of the two truths v8 stands on. The same goes for the order to blast the Gates, and for what Zygarde has done for the seam.
2. **Chapter 14**, for NN.1's reason. Giratina's name is said once before you meet it, and in that chapter.
3. **A lonely pier for the Quiet Vigil.** Somebody who does the sums every time always gets the 1D pier, where Roman says "You broke the Crucible" to a player who has just wound it down by hand. Three or four lines.
4. **"Refuse Orin's seat — fight for Velmora's Open Sky"** is what everybody picks, and three in four then get another ending. It needs another second half.

**NN.5 Lines in `story/V8_SPEC.md` that don't match the code.** `python3 -I tools/audit/v8_spec.py` prints these, seventeen in the packet and the Bible, and the rows you can move to BUILT.

| Line | It should say |
|---|---|
| 16 | the credits are Core 102 and 103; Core 100 is the roads not taken |
| 59 | 95 characters usually fit two rows, not always (76.1) |
| 60 | most of PF-77 is built: see NN.2 |
| 61 | Chapter 18 has 53 lines, Chapter 14 has 34 |
| 79 | with Prism Falls counted, nearly everybody has a sighting by Chapter 9, so it isn't a gate any more. The beliefs are, and following Ilana |
| 84 | Orin's evidence and the Gate order: planned. Chapter 1 has half of the first |
| 89 | Harlan's bench is the night before the **Festival**, Chapter 19 |
| 94 | the lead Pokémon: NN.3 |
| 111 | 1A 26.1%, 1B 38.0%, 1C 35.9%. The Empty Ring is inside them and takes nothing away |
