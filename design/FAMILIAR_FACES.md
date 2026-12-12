# Familiar Faces (hidden quest, 2026-12-11)

Reuben: "have we thought about cameo-ing certain later characters earlier in the story as some sort of hidden
quest? I dont want it to seem like every chapter is the introduction of a new character that is relevant for that
chapter only".

What we had before: the Act I seed checklist (Celestine's rhyme in Ch3, Wenlow on Ebbmouth's docks a hundred hours
early, Kaito's Riolu at iron gates) and the post-game **sister-game** cameos (`design/CAMEOS.md`). Nothing put our
own later Wardens on the road early.

**Now:** ten Wardens you only meet properly from Gym 6 on are out in the world in Act I, unnamed, doing something
that is them. Talk to one and a hidden quest starts (never on a board). When you walk into that Warden's gym later,
they know you, in one line at the start of the fight, on every difficulty. Meet all ten and beat all ten: ₽10,000,
an Ability Patch, and "Ten Wardens remember you from before you were anyone."

| Act I place (map) | Who you see | Who it is (Gym) | They say | At the gym |
|---|---|---|---|---|
| Ferrow's Landing (100) | Storyteller | Celestine (17) | "Once upon a time, a ferry came in out of the fog with one more passenger than it left with." | "You're the one off the fog-ferry. I told you I'd know the next part. Here it is." |
| Saltmere (140) | Rider | Sigrun (18) | "Saltmere's fish is the only thing worth flying this far south for." | "...You kept my dragon off the gulls. Now keep yourself off her teeth." |
| Saltmere Harbour (146) | Ice-Seller | Anja (10) | "Lake ice from the north. Cut in winter, sailed south, sold in summer." | "Saltmere harbour. You asked why my ice was blue. Now you'll find out." |
| Saltmere Old Town (147) | Veiled Woman | Ysolde (14) | "Every old town keeps one candle lit for someone nobody else remembers." | "You walked past my candle in Saltmere and didn't blow it out. Most people do." |
| Briarwick (120) | Old Miner | Bastian (13) | "Good stone under this wood. Old stone. The roots know it; they grow round it." | "...Let's see if you can get round mine." |
| Ebbmouth (160) | Courier | Odessa (11) | "Gale Post. Letter for... no. Not you. You've got a face like somebody who gets letters." | "...Today's says the wind's against you." |
| Ebbmouth Mill Quay (167) | Scholar | Sahar (6) | "These marks on the mill-stone aren't mason's marks. They're older than the mill." (her sealed murals, Ch7) | "...Now you know why I couldn't stop." |
| Lumen Concourse (180) | Girl in Earmuffs | Ilsa (12) | "It's so loud here. Not the trains. The thinking." | "Lumen. You were the quiet one on the concourse. You're not quiet now." |
| Lumen Lowlight (181) | Woman in a Dark Coat | Nyx (16) | "Lamp oil. Six tins. Lowlight's going to need it, the way things are going." | "...You looked around instead of up. Good. Now look at me." |
| Lumen Spire District (195) | Industrialist | Magnus (15) | "Lumen buys my lampposts by the thousand and calls them art." | "The Spire District. You were the one counting my rivets. Count these." |

Brann is left out (his fight is locked). Juno, Kaito, Dorian, Tamsin, Marisol, Rook and Corvin are already
companions or met in Act I and II.

- Code: `plugins/Prismfall Trials/018_Trials_FamiliarFaces.rb` (the lines live here, once); on the map:
  `mapgen/layouts/story_familiar_faces.py` (reads those lines; each face on an open, reachable tile picked from the
  built map; 10 maps rebuilt, 0 build warnings). Test: `tools/harness/run_familiar_faces.rb` (10 checks).
- For Gemini: the lines are first drafts in voice; polish freely in the plugin (the map reads them from there).
  More faces are easy to add (a CAMEOS entry and a SPOTS entry): the kingdom rulers (Eirik, Maelis, Idris, Imre) are
  the obvious next set.
