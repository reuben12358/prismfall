# POKEMON_BY_BADGE — which Pokémon you can have at each stretch of the story

> **Generated** by `python3 -I tools/availability/by_badge.py` (don't edit by hand). Layout after the Reborn and
> Rejuvenation community availability guides: one section per badge stretch, each Pokémon with the earliest way to
> get it, and the answers to the next Warden marked. Sortable copy: `design/pokemon_by_badge.csv`.
> **Stages** are maps.json's segments: the badges held there, so stage n leads to Gym n + 1 (Saltmere, stage 0, to
> Dorian's Gym 1; Ironreach, stage 7, to Kaito's Gym 8), with that gym's cap (`tools/availability/stages.py`).
> **Counts:** a wild slot from max(map stage, its method: Rock Smash with 2 badges, Surf with 6, the Good Rod from stage 3, the Super Rod from 10);
> an evolution once its level is under that stretch's cap or its item/Linking Cord can be had; wild and gift
> Pokémon of a Velmoran species are the Velmoran form. **Answers:** `hits` = one of its types is super effective on
> the next Warden's type, `immune` = it ignores that type (typing only, not moves). Legendaries are listed only where
> the game hands one out.

## Summary

| Stage | Act | Badges held | Next Warden | Cap | New Pokémon | Of them evolutions | Total | Answers in total |
|---|---|---|---|---|---|---|---|---|
| 0 | Act I | 0 | Gym 1 Dorian Pell (Normal, Saltmere) | 25 | 123 | 54 | 123 | 3 |
| 1 | Act I | 1 | Gym 2 Tamsin Loom (Bug, Briarwick) | 30 | 79 | 33 | 202 | 42 |
| 2 | Act I | 2 | Gym 3 Marisol Reyes (Water, Ebbmouth) | 35 | 64 | 30 | 266 | 53 |
| 3 | Act I | 3 | Gym 4 Rook Calder (Electric, Lumen City) | 40 | 62 | 39 | 328 | 4 |
| 4 | Act II | 4 | Gym 5 Sahar Ostrand (Ground, Duneholt) | 44 | 90 | 37 | 418 | 199 |
| 5 | Act II | 5 | Gym 6 Corvin Mott (Poison, Mirefen) | 48 | 24 | 8 | 442 | 68 |
| 6 | Act II | 6 | Gym 7 Brann Holloway (Fire, Cindervault) | 52 | 39 | 14 | 481 | 133 |
| 7 | Act II | 7 | Gym 8 Kaito Ren (Fighting, Ironreach) | 55 | 13 | 2 | 494 | 117 |
| 8 | Act III | 8 | Gym 9 Juno Hale (Grass, Verdance) | 59 | 123 | 37 | 617 | 241 |
| 9 | Act III | 9 | Gym 10 Anja Sorrel (Ice, Rimeholt) | 63 | 16 | 4 | 633 | 163 |
| 10 | Act III | 10 | Gym 11 Odessa Gale (Flying, Skyreach) | 67 | 1 | 0 | 634 | 130 |
| 11 | Act III | 11 | Gym 12 Ilsa Marr (Psychic, Lucent) | 70 | 7 | 1 | 641 | 147 |
| 12 | Act IV | 12 | Gym 13 Bastian Ore (Rock, Cragholm) | 74 | 204 | 41 | 845 | 377 |
| 13 | Act IV | 13 | Gym 14 Ysolde Ashgrave (Ghost, Gravenmoor) | 78 | 9 | 4 | 854 | 225 |
| 14 | Act IV | 14 | Gym 15 Magnus Strade (Steel, Cogsworth) | 82 | 9 | 1 | 863 | 173 |
| 15 | Act IV | 15 | Gym 16 Nyx Calloway (Dark, Underveil) | 85 | 6 | 1 | 869 | 191 |
| 16 | Act V | 16 | Gym 17 Celestine Aubade (Fairy, Gloaming) | 88 | 38 | 8 | 907 | 132 |
| 17 | Act V | 17 | Gym 18 Sigrun Ashfall (Dragon, Wyrmrest) | 90 | 4 | 0 | 911 | 154 |
| 18 | Act V | 18 | Festival of Champions | 95 | 7 | 0 | 918 |  |
| 19 | post-game | 18 | post-game | 100 | 75 | 3 | 993 |  |

## Stage 0 (Act I, 0 badges) — before Gym 1: Dorian Pell (Normal), cap 25

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Ariados | Bug/Poison | 400 | event | Marram Down (battle, Lv 7; quest None) |  |  |
| Beedrill | Bug/Poison | 395 | event | Lacecliff Walk (battle, Lv 7; quest None) |  |  |
| Bidoof | Normal | 250 | event | Net-Mender, Saltmere - Promenade & Market (gift, Lv 7; quest None) |  |  |
| Bulbasaur | Grass/Poison | 318 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Buneary | Normal | 350 | wild | Lacecliff Walk (grass, 12%, Lv 7-10) |  |  |
| Burmy | Bug | 224 | wild | Windfall Row (Headbutt, 20%, Lv 5-8) |  |  |
| Carbink | Rock/Fairy | 500 | static | The Glassed Orchard (one-off wild battle) |  |  |
| Castform | Normal | 420 | event | Harbour Forecaster, Saltmere - Harbour & Breakwater (gift, Lv 7; quest None) |  |  |
| Charmander | Fire | 309 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Cherubi | Grass | 275 | wild | Windfall Row (Headbutt, 5%, Lv 5-8) |  |  |
| Chespin | Grass | 313 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Chikorita | Grass | 318 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Chimchar | Fire | 309 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Combee | Bug/Flying | 244 | wild | Windfall Row (Headbutt, 30%, Lv 5-8) |  |  |
| Cyndaquil | Fire | 309 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Dudunsparce | Normal | 520 | event | The Saltmere Sea-Cave Lamps, Saltmere Sea-Cave - Deep Pool (gift, Lv 8; quest None) |  |  |
| Dunsparce | Normal | 415 | event | Ferry Porter, Ferrow's Landing (gift, Lv 7; quest None) |  |  |
| Fennekin | Fire | 307 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Fidough | Fairy | 312 | wild | Windfall Row (grass, 9%, Lv 5-7) |  |  |
| Finneon | Water | 330 | wild | Ferrow's Landing (Old Rod, 50%, Lv 10-15) |  |  |
| Froakie | Water | 314 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Fuecoco | Fire | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Glameow | Normal | 310 | event | Dockside Busker, Ferrow's Landing (trade, Lv 7; quest None) |  |  |
| Gossifleur | Grass | 250 | wild | Windfall Row (grass, 11%, Lv 5-7) |  |  |
| Grookey | Grass | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Hoothoot (Velmoran) | Dark/Psychic | 262 | wild | The Ferrymen's Mile (grass, 6%, Lv 3-6) |  |  |
| Hoppip | Grass/Flying | 250 | wild | Lacecliff Walk (grass, 5%, Lv 7-10) |  |  |
| Illumise | Bug | 430 | wild | Marram Down (grass (night), 11%, Lv 9-12) |  |  |
| Krabby | Water | 325 | wild | Ferrow's Landing (Old Rod, 30%, Lv 11-15) |  |  |
| Kricketot (Velmoran) | Bug/Steel | 194 | wild | Windfall Row (grass, 10%, Lv 5-7) |  |  |
| Kricketune (Velmoran) | Bug/Steel | 384 | event | Windfall Row (battle, Lv 7; quest None) |  |  |
| Lechonk | Normal | 254 | wild | The Ferrymen's Mile (grass, 16%, Lv 3-5) |  |  |
| Lillipup | Normal | 275 | wild | The Ferrymen's Mile (grass, 16%, Lv 3-5) |  |  |
| Litten | Fire | 320 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Meowth | Normal | 290 | wild | Windfall Row (grass (night), 15%, Lv 5-8) |  |  |
| Mudkip | Water | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Nickit | Dark | 245 | wild | The Ferrymen's Mile (grass (night), 16%, Lv 3-5) |  |  |
| Oshawott | Water | 308 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Panpour | Water | 316 | event | The Ferrymen's Mile, the ferryman's daughter (gift, Lv 10; quest None) |  |  |
| Pidgey | Normal/Flying | 251 | wild | Windfall Row (grass, 5%, Lv 5-7) |  |  |
| Pidove | Normal/Flying | 264 | wild | Windfall Row (grass, 19%, Lv 5-7) |  |  |
| Pikipek | Normal/Flying | 265 | wild | The Ferrymen's Mile (grass, 13%, Lv 4-6) |  |  |
| Piplup | Water | 314 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Poochyena | Dark | 220 | wild | Windfall Row (grass (night), 10%, Lv 5-7) |  |  |
| Popplio | Water | 320 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Quaxly | Water | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Rattata | Normal | 253 | wild | The Ferrymen's Mile (grass (night), 8%, Lv 3-5) |  |  |
| Rowlet | Grass/Flying | 320 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Scorbunny | Fire | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Skwovet | Normal | 275 | wild | The Ferrymen's Mile (grass, 21%, Lv 3-5) |  |  |
| Smoliv | Grass/Normal | 260 | wild | Windfall Row (grass, 13%, Lv 5-8) |  |  |
| Snivy | Grass | 308 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Sobble | Water | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Spinarak | Bug/Poison | 250 | wild | The Ferrymen's Mile (grass, 6%, Lv 3-6) |  |  |
| Sprigatito | Grass | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Squawkabilly | Normal/Flying | 417 | wild | Windfall Row (Headbutt, 23%, Lv 5-8) |  |  |
| Squirtle | Water | 314 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Tarountula | Bug | 210 | wild | The Ferrymen's Mile (grass (night), 15%, Lv 3-5) |  |  |
| Tepig | Fire | 308 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Torchic | Fire | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Totodile | Water | 314 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Treecko | Grass | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Turtwig | Grass | 318 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Volbeat | Bug | 430 | wild | Lacecliff Walk (grass (night), 10%, Lv 7-10) |  |  |
| Wiglett | Water | 245 | wild | Ferrow's Landing (Old Rod, 20%, Lv 10-15) |  |  |
| Woobat (Velmoran) | Poison/Psychic | 323 | wild | Saltmere Tidal Sea-Cave 1F (cave, 26%, Lv 12-16) |  |  |
| Wooloo | Normal | 270 | wild | The Ferrymen's Mile (grass, 13%, Lv 4-6) |  |  |
| Wurmple | Bug | 195 | static | The Glassed Orchard (one-off wild battle) |  |  |
| Yungoos | Normal | 253 | wild | The Ferrymen's Mile (grass, 9%, Lv 3-5) |  |  |
| Bayleef | Grass | 405 | evolution | from Chikorita | Lv 16 |  |
| Beautifly | Bug/Flying | 395 | evolution | from Silcoon | Lv 10 |  |
| Bibarel | Normal/Water | 410 | evolution | from Bidoof | Lv 15 |  |
| Braixen | Fire | 409 | evolution | from Fennekin | Lv 16 |  |
| Brionne | Water | 420 | evolution | from Popplio | Lv 17 |  |
| Cascoon | Bug | 205 | evolution | from Wurmple | Lv 7 |  |
| Charmeleon | Fire | 405 | evolution | from Charmander | Lv 16 |  |
| Cherrim | Grass | 450 | evolution | from Cherubi | Lv 25 |  |
| Combusken | Fire/Fighting | 405 | evolution | from Torchic | Lv 16 | hits |
| Crocalor | Fire | 411 | evolution | from Fuecoco | Lv 16 |  |
| Croconaw | Water | 405 | evolution | from Totodile | Lv 18 |  |
| Dartrix | Grass/Flying | 420 | evolution | from Rowlet | Lv 17 |  |
| Dewott | Water | 413 | evolution | from Oshawott | Lv 17 |  |
| Dolliv | Grass/Normal | 354 | evolution | from Smoliv | Lv 25 |  |
| Drizzile | Water | 420 | evolution | from Sobble | Lv 16 |  |
| Dubwool | Normal | 490 | evolution | from Wooloo | Lv 24 |  |
| Dustox | Bug/Poison | 385 | evolution | from Cascoon | Lv 10 |  |
| Eldegoss | Grass | 460 | evolution | from Gossifleur | Lv 20 |  |
| Floragato | Grass | 410 | evolution | from Sprigatito | Lv 16 |  |
| Frogadier | Water | 405 | evolution | from Froakie | Lv 16 |  |
| Greedent | Normal | 460 | evolution | from Skwovet | Lv 24 |  |
| Grotle | Grass | 405 | evolution | from Turtwig | Lv 18 |  |
| Grovyle | Grass | 405 | evolution | from Treecko | Lv 16 |  |
| Gumshoos | Normal | 418 | evolution | from Yungoos | Lv 20 |  |
| Herdier | Normal | 370 | evolution | from Lillipup | Lv 16 |  |
| Ivysaur | Grass/Poison | 405 | evolution | from Bulbasaur | Lv 16 |  |
| Lopunny | Normal | 480 | evolution | from Buneary | Happiness |  |
| Marshtomp | Water/Ground | 405 | evolution | from Mudkip | Lv 16 |  |
| Mightyena | Dark | 420 | evolution | from Poochyena | Lv 18 |  |
| Monferno | Fire/Fighting | 405 | evolution | from Chimchar | Lv 14 | hits |
| Mothim | Bug/Flying | 424 | evolution | from Burmy | Lv 20 |  |
| Noctowl (Velmoran) | Dark/Psychic | 452 | evolution | from Hoothoot (Velmoran) | Lv 20 |  |
| Oinkologne | Normal | 489 | evolution | from Lechonk | Lv 18 |  |
| Pidgeotto | Normal/Flying | 349 | evolution | from Pidgey | Lv 18 |  |
| Pignite | Fire/Fighting | 418 | evolution | from Tepig | Lv 17 | hits |
| Prinplup | Water | 405 | evolution | from Piplup | Lv 16 |  |
| Quaxwell | Water | 410 | evolution | from Quaxly | Lv 16 |  |
| Quilava | Fire | 405 | evolution | from Cyndaquil | Lv 14 |  |
| Quilladin | Grass | 405 | evolution | from Chespin | Lv 16 |  |
| Raboot | Fire | 420 | evolution | from Scorbunny | Lv 16 |  |
| Raticate | Normal | 413 | evolution | from Rattata | Lv 20 |  |
| Servine | Grass | 413 | evolution | from Snivy | Lv 17 |  |
| Silcoon | Bug | 205 | evolution | from Wurmple | Lv 7 |  |
| Skiploom | Grass/Flying | 340 | evolution | from Hoppip | Lv 18 |  |
| Spidops | Bug | 404 | evolution | from Tarountula | Lv 15 |  |
| Swoobat (Velmoran) | Poison/Psychic | 425 | evolution | from Woobat (Velmoran) | Happiness |  |
| Thievul | Dark | 455 | evolution | from Nickit | Lv 18 |  |
| Thwackey | Grass | 420 | evolution | from Grookey | Lv 16 |  |
| Torracat | Fire | 420 | evolution | from Litten | Lv 17 |  |
| Tranquill | Normal/Flying | 358 | evolution | from Pidove | Lv 21 |  |
| Trumbeak | Normal/Flying | 355 | evolution | from Pikipek | Lv 14 |  |
| Vespiquen | Bug/Flying | 474 | evolution | from Combee | Lv 21 |  |
| Wartortle | Water | 405 | evolution | from Squirtle | Lv 16 |  |
| Wormadam | Bug/Grass | 424 | evolution | from Burmy | Lv 20 |  |

## Stage 1 (Act I, 1 badge) — before Gym 2: Tamsin Loom (Bug), cap 30

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Applin | Grass/Dragon | 260 | wild | Windfall Row (grass, 4%, Lv 13-16, after Badge 1) |  |  |
| Audino | Normal | 445 | event | The Brinecut Mine 1F Bells, Brinecut Mine 1F (gift, Lv 22; quest None) |  |  |
| Basculin | Water | 460 | wild | The Dyers' Ford (Old Rod, 35%, Lv 23-26) |  |  |
| Blipbug | Bug | 180 | wild | Gossamer Wood (grass, 8%, Lv 25-28) |  |  |
| Buizel | Water | 330 | event | Ferryhand, The Dyers' Ford (egg, Lv 1; quest None) |  |  |
| Caterpie | Bug | 195 | wild | Gossamer Wood (grass, 13%, Lv 25-27) |  |  |
| Chingling | Psychic | 285 | event | The Gossamer Wood Dials, Gossamer Wood (gift, Lv 22; quest None) |  |  |
| Clamperl | Water | 345 | wild | Saltmere - Promenade & Market (Old Rod, 3%, Lv 13-16, after Badge 1) |  |  |
| Clobbopus | Fighting | 310 | event | The big tide-pool below Lacecliff Walk (after Dorian's badge) (battle, Lv 25; quest EL_TIDE_POOL_FEUD) |  |  |
| Crabrawler | Fighting | 338 | wild | The Grey Saltings (grass, 13%, Lv 23-26) |  |  |
| Cufant | Steel | 330 | event | Circus Hand, Briarwick (egg, Lv 1; quest None) |  |  |
| Delcatty | Normal | 400 | event | Thistledown Manor (battle, Lv 22; quest None) |  |  |
| Doduo | Normal/Flying | 310 | wild | Thistledown Lea (grass, 14%, Lv 24-27) |  | hits |
| Ducklett (Velmoran) | Ice/Fairy | 305 | wild | The Dyers' Ford (grass, 8%, Lv 23-26) |  |  |
| Furret | Normal | 415 | event | Brinecut Mine 1F (battle, Lv 22; quest None) |  |  |
| Girafarig | Normal/Psychic | 455 | event | Gossamer Wood (battle, Lv 22; quest None) |  |  |
| Goldeen (Velmoran) | Water/Ice | 320 | wild | The Dyers' Ford (Old Rod, 50%, Lv 23-26) |  |  |
| Igglybuff | Normal/Fairy | 210 | event | Briarwick square, the lullaby singer (gift, Lv 22; quest None) |  |  |
| Lickitung | Normal | 385 | event | The Dyers' Ford, licking the dye vats (battle, Lv 24; quest None) |  |  |
| Mawile | Steel/Fairy | 380 | wild | Brinecut Mine 1F (cave, 18%, Lv 23-27) |  |  |
| Milcery | Fairy | 270 | event | Confectioner, Briarwick (gift, Lv 22; quest None) |  |  |
| Morelull | Grass/Fairy | 285 | wild | Gossamer Wood (grass (night), 10%, Lv 26-28) |  |  |
| Patrat | Normal | 255 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Phantump | Ghost/Grass | 309 | wild | Gossamer Wood (grass (night), 5%, Lv 27-28) |  |  |
| Pinsir | Bug | 500 | wild | Gossamer Wood (Headbutt, 3%, Lv 27-28) |  |  |
| Ponyta (form 1) | Psychic | 410 | event | The Glassed Orchard, after Badge 1 (battle, Lv 15; quest EL_GLASS_FOAL) |  |  |
| Purrloin | Dark | 281 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Rellor | Bug | 270 | event | Dye-Ford Washer, The Dyers' Ford (gift, Lv 22; quest None) |  |  |
| Remoraid | Water | 300 | wild | The Grey Saltings (Old Rod, 50%, Lv 23-27) |  |  |
| Sandygast | Ghost/Ground | 320 | event | the sand Crown on Marram Down (after dark) (boss, Lv 20; quest EL_SAND_CROWN) |  |  |
| Scatterbug | Bug | 200 | wild | Gossamer Wood (grass, 11%, Lv 25-27) |  |  |
| Seedot | Grass | 220 | wild | Gossamer Wood (grass, 5%, Lv 26-28) |  |  |
| Sentret | Normal | 215 | wild | The Dyers' Ford (grass, 11%, Lv 23-26) |  |  |
| Sewaddle | Bug/Grass | 310 | wild | Gossamer Wood (grass, 8%, Lv 26-28) |  |  |
| Shroodle | Poison/Normal | 290 | event | Herbalist, Thistledown Lea (gift, Lv 22; quest None) |  |  |
| Shuppet | Ghost | 295 | wild | Brinecut Mine 1F (cave, 17%, Lv 23-27) |  |  |
| Skiddo | Grass | 350 | wild | The Dyers' Ford (grass, 8%, Lv 23-26) |  |  |
| Snom | Ice/Bug | 185 | event | Gossamer Wood (gift, Lv 26; quest None) |  |  |
| Spearow | Normal/Flying | 262 | wild | Thistledown Lea (grass, 11%, Lv 24-27) |  | hits |
| Spinda | Normal | 360 | event | Ford Painter, The Dyers' Ford (trade, Lv 22; quest None) |  |  |
| Stunky | Poison/Dark | 329 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Sunkern (Velmoran) | Grass | 180 | wild | Thistledown Lea (grass, 14%, Lv 24-27) |  |  |
| Surskit | Bug/Water | 269 | wild | The Dyers' Ford (grass, 8%, Lv 23-26) |  |  |
| Weedle | Bug/Poison | 195 | wild | Gossamer Wood (grass, 13%, Lv 25-27) |  |  |
| Wyrdeer | Normal/Psychic | 525 | event | The Grey Saltings Lamps, The Grey Saltings (gift, Lv 22; quest None) |  |  |
| Zangoose | Normal | 458 | event | The Grey Saltings, on the salt-flat (battle, Lv 18; quest None) |  |  |
| Butterfree | Bug/Flying | 395 | evolution | from Metapod | Lv 10 | hits |
| Chimecho | Psychic | 455 | evolution | from Chingling | HappinessNight |  |
| Crabominable | Fighting/Ice | 478 | evolution | from Crabrawler | LocationFlag IceRock |  |
| Dachsbun | Fairy | 477 | evolution | from Fidough | Lv 26 |  |
| Dottler | Bug/Psychic | 335 | evolution | from Blipbug | Lv 10 |  |
| Fearow | Normal/Flying | 442 | evolution | from Spearow | Lv 20 | hits |
| Feraligatr | Water | 530 | evolution | from Croconaw | Lv 30 |  |
| Floatzel | Water | 495 | evolution | from Buizel | Lv 26 |  |
| Frosmoth | Ice/Bug | 475 | evolution | from Snom | HappinessNight |  |
| Grafaiai | Poison/Normal | 485 | evolution | from Shroodle | Lv 28 |  |
| Grapploct | Fighting | 480 | evolution | from Clobbopus | HasMove TAUNT |  |
| Jigglypuff | Normal/Fairy | 270 | evolution | from Igglybuff | Happiness |  |
| Jumpluff | Grass/Flying | 460 | evolution | from Skiploom | Lv 27 | hits |
| Kakuna | Bug/Poison | 205 | evolution | from Weedle | Lv 7 |  |
| Kingler | Water | 475 | evolution | from Krabby | Lv 28 |  |
| Leavanny | Bug/Grass | 500 | evolution | from Swadloon | Happiness |  |
| Lickilicky | Normal | 515 | evolution | from Lickitung | HasMove ROLLOUT |  |
| Liepard | Dark | 446 | evolution | from Purrloin | Lv 20 |  |
| Masquerain | Bug/Flying | 454 | evolution | from Surskit | Lv 22 | hits |
| Metapod | Bug | 205 | evolution | from Caterpie | Lv 7 |  |
| Nuzleaf | Grass/Dark | 340 | evolution | from Seedot | Lv 14 |  |
| Octillery | Water | 480 | evolution | from Remoraid | Lv 25 |  |
| Orbeetle | Bug/Psychic | 505 | evolution | from Dottler | Lv 30 |  |
| Persian | Normal | 440 | evolution | from Meowth | Lv 28 |  |
| Shiftry | Grass/Dark | 480 | evolution | from Nuzleaf | Leafstone |  |
| Shiinotic | Grass/Fairy | 405 | evolution | from Morelull | Lv 24 |  |
| Spewpa | Bug | 213 | evolution | from Scatterbug | Lv 9 |  |
| Swadloon | Bug/Grass | 380 | evolution | from Sewaddle | Lv 20 |  |
| Toucannon | Normal/Flying | 485 | evolution | from Trumbeak | Lv 28 | hits |
| Vivillon | Bug/Flying | 411 | evolution | from Spewpa | Lv 12 | hits |
| Watchog | Normal | 420 | evolution | from Patrat | Lv 20 |  |
| Wigglytuff | Normal/Fairy | 435 | evolution | from Jigglypuff | Moonstone |  |
| Wugtrio | Water | 425 | evolution | from Wiglett | Lv 26 |  |

## Stage 2 (Act I, 2 badges) — before Gym 3: Marisol Reyes (Water), cap 35

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Anorith | Rock/Bug | 355 | event | The Rimewood Lamps, The Rimewood (gift, Lv 27; quest None) |  |  |
| Bergmite | Ice | 304 | wild | Frostwick Pass (grass, 10%, Lv 28-32) |  |  |
| Cacnea | Grass | 335 | wild | Marram Down (grass, 3%, Lv 17-20, after Badge 2) |  | hits |
| Chatot | Normal/Flying | 411 | wild | Gullcry Cliffs (grass, 6%, Lv 29-32) |  |  |
| Corsola | Water/Rock | 410 | wild | Gullcry Cliffs (Old Rod, 50%, Lv 28-32) |  |  |
| Cramorant | Flying/Water | 475 | wild | Gullcry Cliffs (grass, 8%, Lv 29-32) |  |  |
| Cubchoo | Ice | 305 | wild | Frostwick Pass (grass, 14%, Lv 28-32) |  |  |
| Deerling | Normal/Grass | 335 | wild | Gossamer Deepwood (grass, 12%, Lv 29-31) |  | hits |
| Delibird | Ice/Flying | 330 | wild | Frostwick Pass (grass, 10%, Lv 28-32) |  |  |
| Ditto | Normal | 288 | wild | The Rehearsal (grass, 12%, Lv 30-33) |  |  |
| Eiscue | Ice | 470 | wild | The Rimewood (grass, 8%, Lv 28-32) |  |  |
| Farfetch'd | Normal/Flying | 377 | wild | The Ferrymen's Mile (grass, 4%, Lv 17-20, after Badge 2) |  |  |
| Furfrou | Normal | 472 | wild | The Rehearsal (grass, 5%, Lv 31-33) |  |  |
| Klawf | Rock | 450 | wild | The Grey Saltings (Rock Smash, 33%, Lv 25-29) |  |  |
| Ledian (Velmoran) | Bug/Fighting | 390 | event | Gossamer Deepwood (battle, Lv 27; quest None) |  |  |
| Ledyba (Velmoran) | Bug/Fighting | 265 | wild | Gossamer Deepwood (grass, 12%, Lv 29-31) |  |  |
| Litleo | Fire/Normal | 369 | event | Legion recruiting barge, Saltmere harbour (after Badge 2, by the Frostflat Causeway) (boss, Lv 21; quest AS_LITTLE_CRUCIBLE) |  |  |
| Luvdisc | Water | 330 | wild | Ferrow's Landing (Old Rod, 3%, Lv 17-20, after Badge 2) |  |  |
| Mime Jr. | Psychic/Fairy | 310 | wild | The Rehearsal (grass, 8%, Lv 30-33) |  |  |
| Nosepass | Rock | 375 | wild | Brinecut Mine B1F (cave, 3%, Lv 17-20, after Badge 2) |  |  |
| Oricorio | Fire/Flying | 476 | wild | Gullcry Cliffs (grass, 8%, Lv 29-32) |  |  |
| Paras | Bug/Grass | 285 | wild | Gossamer Deepwood (grass, 12%, Lv 29-31) |  | hits |
| Psyduck | Water | 320 | event | Ebbmouth Child, Ebbmouth (egg, Lv 1; quest None) |  |  |
| Pyukumuku | Water | 410 | wild | Lacecliff Walk (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Rolycoly | Rock | 240 | wild | Marram Down (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Sealeo | Ice/Water | 410 | wild | Frostwick (Old Rod, 50%, Lv 27-32) |  |  |
| Seel | Water | 325 | wild | Gullcry Caves 1F (cave, 10%, Lv 28-32) |  |  |
| Skitty | Normal | 260 | wild | Frostflat Causeway (grass, 8%, Lv 27-30) |  |  |
| Spheal | Ice/Water | 290 | wild | Frostflat Causeway (grass, 10%, Lv 27-30) |  |  |
| Stantler | Normal | 465 | wild | Frostwick Pass (grass, 6%, Lv 30-32) |  |  |
| Sudowoodo | Rock | 410 | event | Hale orchard, Windfall Row (the scarecrow's rematch, after Badge 2) (battle, Lv 20; quest EL_SCARECROW) |  |  |
| Tauros | Normal | 490 | wild | Spinners' Rise (grass, 5%, Lv 29-31) |  |  |
| Wailmer | Water | 400 | event | Ebbmouth Harbour (gift, Lv 32; quest None) |  |  |
| Wishiwashi | Water | 175 | wild | Gullcry Cliffs (Old Rod, 20%, Lv 28-32) |  |  |
| Arboliva | Grass/Normal | 510 | evolution | from Dolliv | Lv 35 | hits |
| Cacturne | Grass/Dark | 475 | evolution | from Cacnea | Lv 32 | hits |
| Carkol | Rock/Fire | 410 | evolution | from Rolycoly | Lv 18 |  |
| Cinderace | Fire | 530 | evolution | from Raboot | Lv 35 |  |
| Coalossal | Rock/Fire | 510 | evolution | from Carkol | Lv 34 |  |
| Copperajah | Steel | 500 | evolution | from Cufant | Lv 34 |  |
| Decidueye | Grass/Ghost | 530 | evolution | from Dartrix | Lv 34 | hits |
| Dewgong | Water/Ice | 475 | evolution | from Seel | Lv 34 |  |
| Dodrio | Normal/Flying | 470 | evolution | from Doduo | Lv 31 |  |
| Gogoat | Grass | 531 | evolution | from Skiddo | Lv 32 | hits |
| Golduck | Water | 500 | evolution | from Psyduck | Lv 33 |  |
| Incineroar | Fire/Dark | 530 | evolution | from Torracat | Lv 34 |  |
| Inteleon | Water | 530 | evolution | from Drizzile | Lv 35 |  |
| Lumineon | Water | 460 | evolution | from Finneon | Lv 31 |  |
| Meganium | Grass | 525 | evolution | from Bayleef | Lv 32 | hits |
| Mr. Mime | Psychic/Fairy | 460 | evolution | from Mime Jr. | HasMove MIMIC |  |
| Parasect | Bug/Grass | 405 | evolution | from Paras | Lv 24 | hits |
| Primarina | Water/Fairy | 530 | evolution | from Brionne | Lv 34 |  |
| Probopass | Rock/Steel | 525 | evolution | from Nosepass | LocationFlag Magnetic |  |
| Pyroar | Fire/Normal | 507 | evolution | from Litleo | Lv 35 |  |
| Rillaboom | Grass | 530 | evolution | from Thwackey | Lv 35 | hits |
| Sawsbuck | Normal/Grass | 475 | evolution | from Deerling | Lv 34 | hits |
| Seaking (Velmoran) | Water/Ice | 450 | evolution | from Goldeen (Velmoran) | Lv 33 |  |
| Simipour | Water | 498 | evolution | from Panpour | Waterstone |  |
| Skuntank | Poison/Dark | 479 | evolution | from Stunky | Lv 34 |  |
| Stoutland | Normal | 500 | evolution | from Herdier | Lv 32 |  |
| Swanna (Velmoran) | Ice/Fairy | 473 | evolution | from Ducklett (Velmoran) | Lv 35 |  |
| Torterra | Grass/Ground | 525 | evolution | from Grotle | Lv 32 | hits |
| Unfezant | Normal/Flying | 488 | evolution | from Tranquill | Lv 32 |  |
| Venusaur | Grass/Poison | 525 | evolution | from Ivysaur | Lv 32 | hits |

## Stage 3 (Act I, 3 badges) — before Gym 4: Rook Calder (Electric), cap 40

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Bombirdier | Flying/Dark | 485 | event | The egg ledges of the Gullcry Cliffs (boss, Lv 24; quest IS_EGG_THIEF) |  |  |
| Corsola (form 1) | Ghost | 410 | event | Ebb Hollow, over the last boundary stone by the eel-weir (Bleed) (battle, Lv 24; quest IS_EBB_HOLLOW) |  |  |
| Dedenne | Electric/Fairy | 431 | wild | Icefall Locks Burrow (cave, 6%, Lv 34-38) |  |  |
| Espurr | Psychic | 355 | event | Lumen Concourse, the north planters (battle, Lv 34; quest None) |  |  |
| Flamigo | Flying/Fighting | 500 | wild | Gullcry Cliffs (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Fomantis | Grass | 250 | wild | Gossamer Deepwood (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Grimer | Poison | 325 | wild | Voltaic Sluiceworks (cave, 8%, Lv 34-38) |  |  |
| Maractus | Grass | 461 | wild | Marram Down (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Minun | Electric | 405 | wild | Icefall Locks Burrow (cave, 4%, Lv 34-38) |  |  |
| Orthworm | Steel | 480 | wild | Voltaic Sluiceworks (cave, 13%, Lv 34-38) |  |  |
| Pachirisu | Electric | 405 | wild | Icefall Locks Burrow (cave, 6%, Lv 34-38) |  |  |
| Pawmi | Electric | 240 | wild | The Arc-Lamp Mile (grass, 15%, Lv 34-37) |  |  |
| Plusle | Electric | 405 | wild | Icefall Locks Burrow (cave, 4%, Lv 34-38) |  |  |
| Ponyta | Fire | 410 | wild | Spinners' Rise (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Relicanth | Water/Rock | 485 | wild | Gullcry Cliffs (Good Rod, 25%, Lv 30-34) |  |  |
| Shieldon | Rock/Steel | 350 | event | The Lumen City Dials, Lumen City - Lowlight (gift, Lv 32; quest None) |  |  |
| Shinx | Electric | 263 | wild | The Arc-Lamp Mile (grass, 20%, Lv 34-37) |  |  |
| Tadbulb | Electric | 272 | wild | Voltaic Sluiceworks (cave, 11%, Lv 34-38) |  |  |
| Trubbish | Poison | 329 | wild | Voltaic Sluiceworks (cave, 8%, Lv 34-38) |  |  |
| Veluza | Water/Psychic | 478 | wild | The Grey Saltings (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Voltorb | Electric | 330 | wild | The Arc-Lamp Mile (grass, 12%, Lv 34-38) |  |  |
| Wattrel | Electric/Flying | 280 | wild | Icefall Locks Burrow (cave, 10%, Lv 34-37) |  |  |
| Yamper | Electric | 270 | wild | The Arc-Lamp Mile (grass, 20%, Lv 34-37) |  |  |
| Armaldo | Rock/Bug | 495 | evolution | from Anorith | Lv 40 |  |
| Avalugg | Ice | 514 | evolution | from Bergmite | Lv 37 |  |
| Banette | Ghost | 455 | evolution | from Shuppet | Lv 37 |  |
| Bastiodon | Rock/Steel | 495 | evolution | from Shieldon | Lv 30 |  |
| Beartic | Ice | 505 | evolution | from Cubchoo | Lv 37 |  |
| Bellibolt | Electric | 495 | evolution | from Tadbulb | Thunderstone |  |
| Blastoise | Water | 530 | evolution | from Wartortle | Lv 36 |  |
| Blaziken | Fire/Fighting | 530 | evolution | from Combusken | Lv 36 |  |
| Boltund | Electric | 490 | evolution | from Yamper | Lv 25 |  |
| Charizard | Fire/Flying | 534 | evolution | from Charmeleon | Lv 36 |  |
| Chesnaught | Grass/Fighting | 530 | evolution | from Quilladin | Lv 36 |  |
| Cursola | Ghost | 510 | evolution | from Corsola (form 1) | Lv 38 |  |
| Delphox | Fire/Psychic | 534 | evolution | from Braixen | Lv 36 |  |
| Electrode | Electric | 490 | evolution | from Voltorb | Lv 30 |  |
| Emboar | Fire/Fighting | 528 | evolution | from Pignite | Lv 36 |  |
| Empoleon | Water/Steel | 530 | evolution | from Prinplup | Lv 36 |  |
| Garbodor | Poison | 474 | evolution | from Trubbish | Lv 36 |  |
| Greninja | Water/Dark | 530 | evolution | from Frogadier | Lv 36 |  |
| Infernape | Fire/Fighting | 534 | evolution | from Monferno | Lv 36 |  |
| Kilowattrel | Electric/Flying | 490 | evolution | from Wattrel | Lv 25 |  |
| Lurantis | Grass | 480 | evolution | from Fomantis | Lv 34 |  |
| Luxio | Electric | 363 | evolution | from Shinx | Lv 15 |  |
| Luxray | Electric | 523 | evolution | from Luxio | Lv 30 |  |
| Meowscarada | Grass/Dark | 530 | evolution | from Floragato | Lv 36 |  |
| Meowstic | Psychic | 466 | evolution | from Espurr | Lv 25 |  |
| Muk | Poison | 500 | evolution | from Grimer | Lv 38 |  |
| Pawmo | Electric/Fighting | 350 | evolution | from Pawmi | Lv 18 |  |
| Pidgeot | Normal/Flying | 479 | evolution | from Pidgeotto | Lv 36 |  |
| Purugly | Normal | 452 | evolution | from Glameow | Lv 38 |  |
| Quaquaval | Water/Fighting | 530 | evolution | from Quaxwell | Lv 36 |  |
| Rapidash | Fire | 500 | evolution | from Ponyta | Lv 40 |  |
| Rapidash (form 1) | Psychic/Fairy | 500 | evolution | from Ponyta (form 1) | Lv 40 |  |
| Samurott | Water | 528 | evolution | from Dewott | Lv 36 |  |
| Sceptile | Grass | 530 | evolution | from Grovyle | Lv 36 |  |
| Serperior | Grass | 528 | evolution | from Servine | Lv 36 |  |
| Skeledirge | Fire/Ghost | 530 | evolution | from Crocalor | Lv 36 |  |
| Swampert | Water/Ground | 535 | evolution | from Marshtomp | Lv 36 | hits+immune |
| Typhlosion | Fire | 534 | evolution | from Quilava | Lv 36 |  |
| Wailord | Water | 500 | evolution | from Wailmer | Lv 40 |  |

## Stage 4 (Act II, 4 badges) — before Gym 5: Sahar Ostrand (Ground), cap 44

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Accelgor | Bug | 495 | event | The Highwold (battle, Lv 37; quest None) |  |  |
| Archen | Rock/Flying | 401 | event | The Rib Road Lamps, The Rib Road (gift, Lv 37; quest None) |  | immune |
| Baltoy (Velmoran) | Rock/Ghost | 300 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  |  |
| Barboach (Velmoran) | Water/Electric | 288 | wild | Duneholt - Terrace Bazaar (Old Rod, 40%, Lv 35-41) |  | hits |
| Binacle | Rock/Water | 306 | wild | Lacecliff Walk (grass, 3%, Lv 41-44, after Badge 4) |  | hits |
| Bouffalant | Normal | 490 | wild | Candle Down (grass, 10%, Lv 37-39) |  |  |
| Bramblin | Grass/Ghost | 275 | wild | Gossamer Wood (grass, 3%, Lv 25-28, after Badge 4) |  | hits |
| Bronzor (Velmoran) | Ghost/Psychic | 300 | wild | Static Tunnels (cave, 12%, Lv 37-41) |  |  |
| Cetoddle | Ice | 334 | wild | Frostwick Pass (grass, 2%, Lv 25-28, after Badge 4) |  | hits |
| Chewtle | Water | 284 | wild | Ferrow's Landing (Good Rod, 5%, Lv 41-44, after Badge 4) |  | hits |
| Clauncher | Water | 330 | wild | Ferrow's Landing (Good Rod, 4%, Lv 41-44, after Badge 4) |  | hits |
| Claydol (Velmoran) | Rock/Ghost | 500 | event | The Meridian Mainline (battle, Lv 37; quest None) |  |  |
| Cutiefly | Bug/Fairy | 304 | wild | Lacecliff Walk (grass, 4%, Lv 41-44, after Badge 4) |  |  |
| Dhelmise | Ghost/Grass | 517 | wild | Saltmere - Promenade & Market (Good Rod, 2%, Lv 25-28, after Badge 4) |  | hits |
| Drampa | Normal/Dragon | 485 | wild | Gullcry Cliffs (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Drifloon (Velmoran) | Electric/Flying | 348 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  | immune |
| Drowzee | Psychic | 328 | event | Sunbleach Flats, dozing in the temple court (battle, Lv 38; quest None) |  |  |
| Dwebble | Bug/Rock | 325 | wild | Marram Down (grass, 4%, Lv 41-44, after Badge 4) |  |  |
| Electrike | Electric | 295 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  |  |
| Emolga | Electric/Flying | 428 | wild | The Meridian Mainline (grass, 10%, Lv 39-41) |  | immune |
| Flaaffy | Electric | 365 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  |  |
| Golett | Ground/Ghost | 303 | wild | The Rib Road (grass, 12%, Lv 38-42) |  |  |
| Graveler | Rock/Ground | 390 | wild | Candle Down (grass, 15%, Lv 37-39) |  |  |
| Heatmor | Fire | 484 | wild | The Rib Road (grass, 4%, Lv 39-42) |  |  |
| Klink | Steel | 300 | wild | Static Tunnels (cave, 10%, Lv 37-41) |  |  |
| Lycanroc | Rock | 487 | wild | The Meridian Mainline (grass, 10%, Lv 39-41) |  |  |
| Meditite | Fighting/Psychic | 280 | wild | Brinecut Mine 1F (cave, 4%, Lv 41-44, after Badge 4) |  |  |
| Minccino | Normal | 300 | wild | Lacecliff Walk (grass, 4%, Lv 41-44, after Badge 4) |  |  |
| Murkrow (Velmoran) | Steel/Dark | 405 | wild | The Ferrymen's Mile (grass (night), 3%, Lv 41-44, after Badge 4) |  |  |
| Oddish | Grass/Poison | 320 | wild | Windfall Row (grass (night), 5%, Lv 41-44, after Badge 4) |  | hits |
| Pansage | Grass | 316 | event | Duneholt Terrace Bazaar, the spice-seller (gift, Lv 37; quest None) |  | hits |
| Petilil | Grass | 280 | wild | Gossamer Wood (grass, 4%, Lv 41-44, after Badge 4) |  | hits |
| Rockruff | Rock | 280 | wild | The Rib Road (grass, 6%, Lv 38-42) |  |  |
| Rufflet | Normal/Flying | 350 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  | immune |
| Sandshrew | Ground | 300 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  |  |
| Sandslash | Ground | 450 | wild | Sunbleach Flats (grass, 20%, Lv 40-42) |  |  |
| Shelmet | Bug | 305 | wild | Gossamer Wood (Headbutt, 5%, Lv 41-44, after Badge 4) |  |  |
| Sigilyph | Psychic/Flying | 490 | wild | The Rib Road (grass, 6%, Lv 39-42) |  | immune |
| Silicobra | Ground | 315 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  |  |
| Smoochum | Ice/Psychic | 305 | wild | Frostwick Pass (grass (night), 5%, Lv 41-44, after Badge 4) |  | hits |
| Snubbull | Fairy | 300 | wild | Thistledown Lea (grass (night), 5%, Lv 41-44, after Badge 4) |  |  |
| Stonjourner | Rock | 470 | wild | Brinecut Mine 1F (cave, 2%, Lv 25-28, after Badge 4) |  |  |
| Stufful | Normal/Fighting | 340 | wild | The Ferrymen's Mile (grass, 3%, Lv 25-28, after Badge 4) |  |  |
| Sunflora (Velmoran) | Grass/Fire | 425 | event | Static Tunnels (battle, Lv 37; quest None) |  | hits |
| Toxel | Electric/Poison | 242 | wild | Voltaic Sluiceworks (cave, 5%, Lv 41-44, after Badge 4) |  |  |
| Trapinch (Velmoran) | Fire | 290 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  |  |
| Tropius (Velmoran) | Grass/Fairy | 460 | wild | Marram Down (grass, 2%, Lv 25-28, after Badge 4) |  | hits |
| Tympole | Water | 294 | wild | Thistledown Lea (Old Rod, 5%, Lv 41-44, after Badge 4) |  | hits |
| Tynamo | Electric | 275 | wild | Static Tunnels (cave, 8%, Lv 37-41) |  |  |
| Vanillite | Ice | 305 | wild | Frostwick Pass (grass, 5%, Lv 41-44, after Badge 4) |  | hits |
| Whiscash (Velmoran) | Water/Electric | 468 | wild | Duneholt - Terrace Bazaar (Old Rod, 60%, Lv 35-41) |  | hits |
| Whismur | Normal | 240 | wild | Brinecut Mine 1F (cave, 4%, Lv 41-44, after Badge 4) |  |  |
| Wimpod | Bug/Water | 230 | wild | Lacecliff Walk (grass, 3%, Lv 41-44, after Badge 4) |  | hits |
| Ampharos | Electric | 510 | evolution | from Flaaffy | Lv 30 |  |
| Archeops | Rock/Flying | 567 | evolution | from Archen | Lv 37 | immune |
| Barbaracle | Rock/Water | 500 | evolution | from Binacle | Lv 39 | hits |
| Bellossom | Grass | 490 | evolution | from Gloom | Sunstone | hits |
| Bewear | Normal/Fighting | 500 | evolution | from Stufful | Lv 27 |  |
| Bronzong (Velmoran) | Ghost/Psychic | 500 | evolution | from Bronzor (Velmoran) | Lv 33 |  |
| Cetitan | Ice | 521 | evolution | from Cetoddle | Icestone | hits |
| Cinccino | Normal | 470 | evolution | from Minccino | Shinystone |  |
| Clawitzer | Water | 500 | evolution | from Clauncher | Lv 37 | hits |
| Crustle | Bug/Rock | 485 | evolution | from Dwebble | Lv 34 |  |
| Drednaw | Water/Rock | 485 | evolution | from Chewtle | Lv 22 | hits |
| Drifblim (Velmoran) | Electric/Flying | 498 | evolution | from Drifloon (Velmoran) | Lv 28 | immune |
| Eelektrik | Electric | 405 | evolution | from Tynamo | Lv 39 |  |
| Eelektross | Electric | 515 | evolution | from Eelektrik | Thunderstone |  |
| Exploud | Normal | 490 | evolution | from Loudred | Lv 40 |  |
| Gloom | Grass/Poison | 395 | evolution | from Oddish | Lv 21 | hits |
| Golisopod | Bug/Water | 530 | evolution | from Wimpod | Lv 30 | hits |
| Golurk | Ground/Ghost | 483 | evolution | from Golett | Lv 43 |  |
| Granbull | Fairy | 450 | evolution | from Snubbull | Lv 23 |  |
| Hypno | Psychic | 483 | evolution | from Drowzee | Lv 26 |  |
| Jynx | Ice/Psychic | 455 | evolution | from Smoochum | Lv 30 | hits |
| Klang | Steel | 440 | evolution | from Klink | Lv 38 |  |
| Lilligant | Grass | 480 | evolution | from Petilil | Sunstone | hits |
| Loudred | Normal | 360 | evolution | from Whismur | Lv 20 |  |
| Manectric | Electric | 475 | evolution | from Electrike | Lv 26 |  |
| Medicham | Fighting/Psychic | 410 | evolution | from Meditite | Lv 37 |  |
| Palossand | Ghost/Ground | 480 | evolution | from Sandygast | Lv 42 |  |
| Palpitoad | Water/Ground | 384 | evolution | from Tympole | Lv 25 | hits |
| Ribombee | Bug/Fairy | 464 | evolution | from Cutiefly | Lv 25 |  |
| Sandaconda | Ground | 510 | evolution | from Silicobra | Lv 36 |  |
| Seismitoad | Water/Ground | 509 | evolution | from Palpitoad | Lv 36 | hits |
| Simisage | Grass | 498 | evolution | from Pansage | Leafstone | hits |
| Toxtricity | Electric/Poison | 502 | evolution | from Toxel | Lv 30 |  |
| Vanillish | Ice | 395 | evolution | from Vanillite | Lv 35 | hits |
| Vibrava (Velmoran) | Fire/Dragon | 340 | evolution | from Trapinch (Velmoran) | Lv 35 |  |
| Vileplume | Grass/Poison | 490 | evolution | from Gloom | Leafstone | hits |
| Walrein | Ice/Water | 530 | evolution | from Sealeo | Lv 44 | hits |

## Stage 5 (Act II, 5 badges) — before Gym 6: Corvin Mott (Poison), cap 48

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Cubone | Ground | 320 | wild | Ossuary of Dunes (cave, 10%, Lv 41-45) |  | hits |
| Diglett (form 1) | Ground/Steel | 265 | wild | The Marrow Road (grass, 10%, Lv 40-44) |  | hits+immune |
| Ekans | Poison | 288 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Flygon (Velmoran) | Fire/Dragon | 520 | event | The Kneeling Stones (battle, Lv 41; quest None) |  |  |
| Gulpin | Poison | 302 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Kleavor | Bug/Rock | 500 | event | The Kneeling Stones Lamps, The Kneeling Stones (gift, Lv 41; quest None) |  |  |
| Lunatone | Rock/Psychic | 460 | wild | Ossuary of Dunes (cave, 5%, Lv 41-45) |  | hits |
| Maschiff | Dark | 340 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Mudbray | Ground | 385 | wild | The Marrow Road (grass, 10%, Lv 40-44) |  | hits |
| Mudsdale | Ground | 500 | wild | Sinkfield (grass, 5%, Lv 43-47) |  | hits |
| Pincurchin | Electric | 435 | event | The Gutterfall, on the rocks by the plunge pool (battle, Lv 42; quest None) |  |  |
| Solrock | Rock/Psychic | 460 | wild | Ossuary of Dunes (cave, 8%, Lv 41-45) |  | hits |
| Stunfisk | Ground/Electric | 471 | wild | The Gutterfall (grass, 10%, Lv 44-46) |  | hits |
| Stunfisk (form 1) | Ground/Steel | 471 | wild | Sinkfield (grass, 10%, Lv 43-47) |  | hits+immune |
| Unown | Psychic | 336 | wild | Ossuary of Dunes (cave, 5%, Lv 41-45) |  | hits |
| Yamask (form 1) | Ground/Ghost | 303 | event | Duneholt Ruins (gift, Lv 44; quest None) |  | hits |
| Arbok | Poison | 448 | evolution | from Ekans | Lv 22 |  |
| Dugtrio (form 1) | Ground/Steel | 425 | evolution | from Diglett (form 1) | Lv 26 | hits+immune |
| Honchkrow (Velmoran) | Steel/Dark | 505 | evolution | from Murkrow (Velmoran) | Duskstone | immune |
| Mabosstiff | Dark | 505 | evolution | from Maschiff | Lv 30 |  |
| Marowak | Ground | 425 | evolution | from Cubone | Lv 28 | hits |
| Runerigus | Ground/Ghost | 483 | evolution | from Yamask (form 1) | EventAfterDamageTaken 2 | hits |
| Swalot | Poison | 467 | evolution | from Gulpin | Lv 26 |  |
| Vanilluxe | Ice | 535 | evolution | from Vanillish | Lv 47 |  |

## Stage 6 (Act II, 6 badges) — before Gym 7: Brann Holloway (Fire), cap 52

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Amaura | Rock/Ice | 362 | event | The Miasma Caverns B1F Lamps, Miasma Caverns B1F (gift, Lv 45; quest None) |  | hits |
| Bellsprout | Grass/Poison | 300 | wild | Leechman's Walk (grass, 8%, Lv 44-48) |  |  |
| Capsakid | Grass | 304 | wild | Lake Sallow (grass, 8%, Lv 45-49) |  |  |
| Carnivine | Grass | 454 | wild | Leechman's Walk (grass, 5%, Lv 45-48) |  |  |
| Cranidos | Rock | 350 | event | The Leechman's Walk Dials, Leechman's Walk (gift, Lv 45; quest None) |  | hits |
| Elgyem | Psychic | 335 | event | Cindervault Forge Terraces, the slag-sifter (gift, Lv 45; quest None) |  |  |
| Exeggutor (form 1) | Grass/Dragon | 530 | wild | Lantern Isle (grass, 5%, Lv 47-50) |  |  |
| Komala | Normal | 480 | wild | Lantern Isle (grass, 5%, Lv 46-50) |  |  |
| Lapras | Water/Ice | 535 | static | Lantern Isle (one-off wild battle) |  | hits |
| Magmar | Fire | 495 | wild | The Pyre Road (grass, 15%, Lv 48-50) |  |  |
| Mantine | Water/Flying | 485 | wild | Lantern Isle (Good Rod, 22%, Lv 46-51) |  | hits |
| Mantyke | Water/Flying | 345 | wild | The Grey Saltings (surfing, 15%, Lv 29) |  | hits |
| Minior | Rock/Flying | 440 | wild | Lantern Isle (grass, 6%, Lv 46-50) |  | hits |
| Numel | Fire/Ground | 305 | wild | Lake Sallow (grass, 10%, Lv 45-49) |  | hits |
| Pansear | Fire | 316 | wild | Lake Sallow (grass, 8%, Lv 45-49) |  |  |
| Passimian | Fighting | 490 | wild | Lantern Isle (grass, 8%, Lv 46-50) |  |  |
| Salandit | Poison/Fire | 320 | wild | Leechman's Walk (grass, 8%, Lv 44-48) |  |  |
| Salazzle | Poison/Fire | 480 | event | Leechman's Walk (battle, Lv 45; quest None) |  |  |
| Seviper | Poison | 458 | wild | Leechman's Walk (grass, 6%, Lv 44-48) |  |  |
| Slakoth | Normal | 280 | event | Lake Sallow, asleep on the jetty (battle, Lv 46; quest None) |  |  |
| Slugma | Fire | 250 | wild | The Pyre Road (grass, 15%, Lv 48-50) |  |  |
| Tirtouga | Water/Rock | 355 | event | The Pyre Keep Riddle Stone, Pyre Keep - Rampart (gift, Lv 45; quest None) |  | hits |
| Toedscool | Ground/Grass | 335 | wild | Leechman's Walk (grass, 8%, Lv 44-48) |  | hits |
| Turtonator | Fire/Dragon | 485 | wild | Lantern Isle (grass, 3%, Lv 47-50) |  |  |
| Weezing (form 1) | Poison/Fairy | 490 | wild | The Weeping Fen (grass, 6%, Lv 48-51) |  |  |
| Aurorus | Rock/Ice | 521 | evolution | from Amaura | Lv 39 | hits |
| Beheeyem | Psychic | 485 | evolution | from Elgyem | Lv 42 |  |
| Camerupt | Fire/Ground | 460 | evolution | from Numel | Lv 33 | hits |
| Carracosta | Water/Rock | 495 | evolution | from Tirtouga | Lv 37 | hits |
| Klinklang | Steel | 520 | evolution | from Klang | Lv 49 |  |
| Magcargo | Fire/Rock | 430 | evolution | from Slugma | Lv 38 | hits |
| Rampardos | Rock | 495 | evolution | from Cranidos | Lv 30 | hits |
| Scovillain | Grass/Fire | 486 | evolution | from Capsakid | Firestone |  |
| Simisear | Fire | 498 | evolution | from Pansear | Firestone |  |
| Slaking | Normal | 670 | evolution | from Vigoroth | Lv 36 |  |
| Toedscruel | Ground/Grass | 515 | evolution | from Toedscool | Lv 30 | hits |
| Victreebel | Grass/Poison | 490 | evolution | from Weepinbell | Leafstone |  |
| Vigoroth | Normal | 440 | evolution | from Slakoth | Lv 18 |  |
| Weepinbell | Grass/Poison | 390 | evolution | from Bellsprout | Lv 21 |  |

## Stage 7 (Act II, 7 badges) — before Gym 8: Kaito Ren (Fighting), cap 55

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Centiskorch | Fire/Bug | 525 | wild | The Cinderglass Barrens (grass, 6%, Lv 49-53) |  |  |
| Cyclizar | Dragon/Normal | 501 | wild | The Ironway (grass, 6%, Lv 50-54) |  |  |
| Druddigon | Dragon | 485 | wild | The Ashmarch (grass, 8%, Lv 48-52) |  |  |
| Falinks | Fighting | 470 | event | the Iron Pit, Ironreach (boss, Lv 38; quest NA_PIT_RINGER) |  |  |
| Geodude | Rock/Ground | 300 | wild | The Cinderhorn 1F (cave, 8%, Lv 49-53) |  |  |
| Inkay | Dark/Psychic | 288 | event | The Ironway Ore-Bridge, clinging to the planks (battle, Lv 50; quest None) |  | hits |
| Magby | Fire | 365 | wild | The Ashmarch (grass, 6%, Lv 48-52) |  |  |
| Sawk | Fighting | 465 | wild | The Ironway (grass, 6%, Lv 50-54) |  |  |
| Sirfetch'd | Fighting | 507 | event | The Ashmarch (battle, Lv 49; quest None) |  |  |
| Sizzlipede | Fire/Bug | 305 | wild | The Ashmarch (grass, 8%, Lv 48-52) |  |  |
| Throh | Fighting | 465 | wild | The Ironway (grass, 6%, Lv 50-54) |  |  |
| Braviary | Normal/Flying | 510 | evolution | from Rufflet | Lv 54 | hits |
| Malamar | Dark/Psychic | 482 | evolution | from Inkay | Lv 30 | hits |

## Stage 8 (Act III, 8 badges) — before Gym 9: Juno Hale (Grass), cap 59

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Absol | Dark | 465 | wild | Frostflat Causeway (grass, 2%, Lv 54-57, after Badge 8) |  |  |
| Aipom | Normal | 360 | wild | Windfall Row (Headbutt, 5%, Lv 54-57, after Badge 8) |  |  |
| Altaria | Dragon/Flying | 490 | wild | Prism Falls (grass, 8%, Lv 54-58) |  | hits |
| Aron | Steel/Rock | 330 | wild | Static Tunnels Depths (cave, 4%, Lv 54-57, after Badge 8) |  |  |
| Boldore | Rock | 390 | wild | The Rootdeep (cave, 12%, Lv 52-56) |  |  |
| Bruxish | Water/Psychic | 475 | wild | Saltmere - Promenade & Market (Good Rod, 3%, Lv 54-57, after Badge 8) |  |  |
| Carvanha | Water/Dark | 305 | wild | Saltmere - Promenade & Market (Good Rod, 4%, Lv 54-57, after Badge 8) |  |  |
| Charjabug | Bug/Electric | 400 | wild | Cocoonfall Hollow (grass, 2%, Lv 54-57, after Badge 8) |  | hits |
| Chinchou | Water/Electric | 330 | wild | Ferrow's Landing (Old Rod, 5%, Lv 54-57, after Badge 8) |  |  |
| Comfey | Fairy | 485 | wild | Lantern Isle (grass, 5%, Lv 54-57, after Badge 8) |  |  |
| Corphish | Water | 308 | wild | Ebbmouth (Good Rod, 5%, Lv 54-57, after Badge 8) |  |  |
| Darumaka | Fire | 315 | event | Verdance Market Terraces, the brazier keeper (gift, Lv 52; quest None) |  | hits |
| Dewpider | Water/Bug | 269 | wild | Cocoonfall Hollow (grass, 4%, Lv 54-57, after Badge 8) |  | hits |
| Dipplin | Grass/Dragon | 485 | event | The Verdance Lamps, Verdance - Market Terraces (gift, Lv 52; quest None) |  |  |
| Drapion | Poison/Dark | 500 | wild | The Rootdeep (cave, 4%, Lv 53-56) |  | hits |
| Durant | Bug/Steel | 484 | wild | Static Tunnels Depths (cave, 4%, Lv 54-57, after Badge 8) |  | hits |
| Escavalier | Bug/Steel | 495 | event | The Rootdeep (battle, Lv 52; quest None) |  | hits |
| Exeggcute | Grass/Psychic | 325 | wild | Prism Falls (grass, 6%, Lv 54-58) |  |  |
| Farfetch'd (form 1) | Fighting | 377 | wild | The Royal Chase (grass, 6%, Lv 53-58) |  |  |
| Flabébé | Fairy | 303 | wild | Thistledown Lea (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Floette | Fairy | 371 | wild | The Briarway (grass, 15%, Lv 54-56) |  |  |
| Floette (form 4) | Fairy | 371 | event | the Heartgarden, Verdance (gift, Lv 44; quest EL_EVER_BLOOM) |  |  |
| Greavard | Ghost | 290 | wild | Thistledown Manor (cave, 5%, Lv 54-57, after Badge 8) |  |  |
| Grimer (form 1) | Poison/Dark | 325 | wild | Miasma Caverns B1F (cave, 4%, Lv 54-57, after Badge 8) |  | hits |
| Grubbin | Bug | 300 | wild | Gossamer Wood (grass, 4%, Lv 54-57, after Badge 8) |  | hits |
| Hariyama | Fighting | 474 | wild | The Rootdeep (cave, 11%, Lv 52-56) |  |  |
| Helioptile | Electric/Normal | 289 | wild | Marram Down (grass, 3%, Lv 54-57, after Badge 8) |  |  |
| Houndoom | Dark/Fire | 500 | wild | The Cinderhorn Caldera (grass, 5%, Lv 54-57, after Badge 8) |  | hits |
| Houndour | Dark/Fire | 330 | wild | Lake Sallow (grass, 5%, Lv 54-57, after Badge 8) |  | hits |
| Indeedee | Psychic/Normal | 475 | wild | The Rehearsal (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Joltik | Bug/Electric | 319 | wild | Gossamer Wood (grass, 4%, Lv 54-57, after Badge 8) |  | hits |
| Kabuto | Rock/Water | 355 | fossil | Dig Lab, Duneholt (Domefossil: Bob's shack, Lantern Isle) |  |  |
| Kangaskhan | Normal | 490 | wild | Frostflat Causeway (grass, 2%, Lv 54-57, after Badge 8) |  |  |
| Karrablast | Bug | 315 | wild | Gossamer Wood (Headbutt, 5%, Lv 54-57, after Badge 8) |  | hits |
| Kecleon | Normal | 440 | wild | The Rehearsal (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Klefki | Steel/Fairy | 470 | wild | Prism Falls (grass, 6%, Lv 54-58) |  |  |
| Koffing | Poison | 340 | wild | The Weeping Fen (grass, 4%, Lv 54-57, after Badge 8) |  | hits |
| Krokorok | Ground/Dark | 351 | wild | The Marrow Road (grass, 5%, Lv 54-57, after Badge 8) |  |  |
| Lairon | Steel/Rock | 430 | wild | The Cinderhorn Caldera (grass, 5%, Lv 54-57, after Badge 8) |  |  |
| Lanturn | Water/Electric | 460 | wild | Prism Falls (Good Rod, 20%, Lv 53-58) |  |  |
| Lileep | Rock/Grass | 355 | event | The Briar Hall Dials, Briar Hall - Upper Court (gift, Lv 52; quest None) |  |  |
| Linoone | Normal | 420 | wild | The Briarway (grass, 20%, Lv 54-56) |  |  |
| Lokix | Bug/Dark | 450 | wild | The Royal Chase (grass, 6%, Lv 53-58) |  | hits |
| Makuhita | Fighting | 237 | wild | The Leach Canyons (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Mankey | Fighting | 305 | wild | Thistledown Lea (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Marowak (form 1) | Fire/Ghost | 425 | wild | Emberfall (grass, 5%, Lv 54-57, after Badge 8) |  | hits |
| Miltank | Normal | 490 | wild | Frostflat Causeway (grass, 5%, Lv 54-57, after Badge 8) |  |  |
| Mimikyu | Ghost/Fairy | 476 | wild | The Rehearsal (grass, 2%, Lv 54-57, after Badge 8) |  |  |
| Misdreavus | Ghost | 435 | wild | Thistledown Lea (grass (night), 3%, Lv 54-57, after Badge 8) |  |  |
| Munna | Psychic | 292 | event | The Rootdeep, floating over the old flagstones (battle, Lv 54; quest None) |  |  |
| Nidoran♀ | Poison | 275 | wild | Windfall Row (grass, 4%, Lv 54-57, after Badge 8) |  | hits |
| Nidoran♂ | Poison | 273 | wild | Windfall Row (grass, 4%, Lv 54-57, after Badge 8) |  | hits |
| Nidorina | Poison | 365 | wild | Miasma Caverns (cave, 4%, Lv 54-57, after Badge 8) |  | hits |
| Nidorino | Poison | 365 | wild | Miasma Caverns (cave, 4%, Lv 54-57, after Badge 8) |  | hits |
| Noibat | Flying/Dragon | 245 | wild | Static Tunnels Depths (cave, 4%, Lv 54-57, after Badge 8) |  | hits |
| Nymble | Bug | 210 | wild | Windfall Row (grass (night), 4%, Lv 54-57, after Badge 8) |  | hits |
| Omanyte | Rock/Water | 355 | fossil | Dig Lab, Duneholt (Helixfossil: Bob's shack, Lantern Isle) |  |  |
| Onix | Rock/Ground | 385 | wild | The Rootdeep (cave, 11%, Lv 52-56) |  |  |
| Oranguru | Normal/Psychic | 490 | wild | Lantern Isle (grass, 5%, Lv 54-57, after Badge 8) |  |  |
| Pancham | Fighting | 348 | wild | Thistledown Lea (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Pangoro | Fighting/Dark | 495 | wild | Echo Coliseum (grass, 6%, Lv 56-59) |  |  |
| Primeape | Fighting | 455 | wild | The Ironway (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Qwilfish | Water/Poison | 440 | wild | Mirefen (Old Rod, 5%, Lv 54-57, after Badge 8) |  | hits |
| Rhyhorn | Ground/Rock | 345 | wild | Grudgestone Quarry B1F (cave, 4%, Lv 55-58) |  |  |
| Roggenrola | Rock | 280 | wild | Brinecut Mine 1F (cave, 4%, Lv 54-57, after Badge 8) |  |  |
| Rotom | Electric/Ghost | 440 | static | Sluiceworks Turbine Hall (one-off wild battle) |  |  |
| Sandile | Ground/Dark | 292 | wild | The Rib Road (grass, 5%, Lv 54-57, after Badge 8) |  |  |
| Shuckle | Bug/Rock | 505 | wild | Windfall Row (Headbutt, 3%, Lv 54-57, after Badge 8) |  | hits |
| Skorupi | Poison/Bug | 330 | wild | Cocoonfall Hollow (grass, 4%, Lv 54-57, after Badge 8) |  | hits |
| Skrelp | Poison/Water | 320 | wild | The Weeping Fen (grass, 4%, Lv 54-57, after Badge 8) |  | hits |
| Sliggoo | Dragon | 452 | wild | The Weeping Fen (grass, 3%, Lv 41-44, after Badge 8) |  |  |
| Spiritomb | Ghost/Dark | 485 | static | Ossuary of Dunes - Script Vault (one-off wild battle) |  |  |
| Spritzee | Fairy | 341 | wild | Prism Falls (grass, 8%, Lv 54-58) |  |  |
| Swablu | Normal/Flying | 310 | wild | The Ferrymen's Mile (grass, 4%, Lv 54-57, after Badge 8) |  | hits |
| Taillow | Normal/Flying | 270 | wild | Gullcry Cliffs (grass, 5%, Lv 54-57, after Badge 8) |  | hits |
| Tandemaus | Normal | 305 | wild | Marram Down (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Teddiursa | Normal | 330 | wild | The Ferrymen's Mile (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Tinkatink | Fairy/Steel | 297 | wild | Brinecut Mine B1F (cave, 3%, Lv 54-57, after Badge 8) |  |  |
| Togedemaru | Electric/Steel | 435 | wild | Sluiceworks Turbine Hall (cave, 5%, Lv 54-57, after Badge 8) |  |  |
| Varoom | Steel/Poison | 300 | wild | Brinecut Mine 1F (cave, 5%, Lv 54-57, after Badge 8) |  | hits |
| Venonat | Bug/Poison | 305 | wild | Gossamer Wood (grass (night), 5%, Lv 54-57, after Badge 8) |  | hits |
| Vullaby | Dark/Flying | 370 | wild | The Brass Dunes (grass, 5%, Lv 54-57, after Badge 8) |  | hits |
| Weezing | Poison | 490 | wild | Miasma Caverns B1F (cave, 4%, Lv 54-57, after Badge 8) |  | hits |
| Yamask | Ghost | 303 | wild | Ossuary of Dunes (cave, 4%, Lv 54-57, after Badge 8) |  |  |
| Zigzagoon | Normal | 240 | wild | Windfall Row (grass, 4%, Lv 54-57, after Badge 8) |  |  |
| Zorua | Dark | 330 | wild | The Ferrymen's Mile (grass (night), 4%, Lv 54-57, after Badge 8) |  |  |
| Aggron | Steel/Rock | 530 | evolution | from Lairon | Lv 42 |  |
| Ambipom | Normal | 482 | evolution | from Aipom | HasMove DOUBLEHIT |  |
| Araquanid | Water/Bug | 454 | evolution | from Dewpider | Lv 22 | hits |
| Cofagrigus | Ghost | 483 | evolution | from Yamask | Lv 34 |  |
| Cradily | Rock/Grass | 495 | evolution | from Lileep | Lv 40 |  |
| Crawdaunt | Water/Dark | 468 | evolution | from Corphish | Lv 30 |  |
| Darmanitan | Fire | 480 | evolution | from Darumaka | Lv 35 | hits |
| Dragalge | Poison/Dragon | 494 | evolution | from Skrelp | Lv 48 | hits |
| Exeggutor | Grass/Psychic | 530 | evolution | from Exeggcute | Leafstone |  |
| Florges | Fairy | 552 | evolution | from Floette | Shinystone |  |
| Florges (form 4) | Fairy | 552 | evolution | from Floette (form 4) | Shinystone |  |
| Galvantula | Bug/Electric | 472 | evolution | from Joltik | Lv 36 | hits |
| Goodra | Dragon | 600 | evolution | from Sliggoo | Lv 50 |  |
| Heliolisk | Electric/Normal | 481 | evolution | from Helioptile | Sunstone |  |
| Houndstone | Ghost | 488 | evolution | from Greavard | Lv 30 |  |
| Hydrapple | Grass/Dragon | 540 | evolution | from Dipplin | HasMove DRAGONCHEER |  |
| Kabutops | Rock/Water | 495 | evolution | from Kabuto | Lv 40 |  |
| Krookodile | Ground/Dark | 519 | evolution | from Krokorok | Lv 40 |  |
| Mandibuzz | Dark/Flying | 510 | evolution | from Vullaby | Lv 54 | hits |
| Maushold | Normal | 470 | evolution | from Tandemaus | Lv 25 |  |
| Mismagius | Ghost | 495 | evolution | from Misdreavus | Duskstone |  |
| Muk (form 1) | Poison/Dark | 500 | evolution | from Grimer (form 1) | Lv 38 | hits |
| Musharna | Psychic | 487 | evolution | from Munna | Moonstone |  |
| Nidoking | Poison/Ground | 505 | evolution | from Nidorino | Moonstone | hits |
| Nidoqueen | Poison/Ground | 505 | evolution | from Nidorina | Moonstone | hits |
| Noivern | Flying/Dragon | 535 | evolution | from Noibat | Lv 48 | hits |
| Omastar | Rock/Water | 495 | evolution | from Omanyte | Lv 40 |  |
| Revavroom | Steel/Poison | 500 | evolution | from Varoom | Lv 40 | hits |
| Rhydon | Ground/Rock | 485 | evolution | from Rhyhorn | Lv 42 |  |
| Sharpedo | Water/Dark | 460 | evolution | from Carvanha | Lv 30 |  |
| Swellow | Normal/Flying | 455 | evolution | from Taillow | Lv 22 | hits |
| Tinkaton | Fairy/Steel | 506 | evolution | from Tinkatuff | Lv 38 |  |
| Tinkatuff | Fairy/Steel | 380 | evolution | from Tinkatink | Lv 24 |  |
| Ursaring | Normal | 500 | evolution | from Teddiursa | Lv 30 |  |
| Venomoth | Bug/Poison | 450 | evolution | from Venonat | Lv 31 | hits |
| Vikavolt | Bug/Electric | 500 | evolution | from Charjabug | Thunderstone | hits |
| Zoroark | Dark | 510 | evolution | from Zorua | Lv 30 |  |

## Stage 9 (Act III, 9 badges) — before Gym 10: Anja Sorrel (Ice), cap 63

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Arctovish | Water/Ice | 505 | event | The Whalebone Road, thawing out of the road-ice (battle, Lv 58; quest None) |  |  |
| Brambleghast | Grass/Ghost | 480 | wild | The Bride Grove (grass, 4%, Lv 60-63) |  |  |
| Cryogonal | Ice | 515 | wild | Frostfang Pass (cave, 8%, Lv 58-62) |  |  |
| Gourgeist | Ghost/Grass | 494 | wild | The Bride Grove (grass, 6%, Lv 60-63) |  |  |
| Mr. Mime (form 1) | Ice/Psychic | 460 | wild | Frostfang Pass (cave, 10%, Lv 58-62) |  |  |
| Natu | Psychic/Flying | 320 | event | The Gossamer Heartwood Lamps, Gossamer Heartwood (gift, Lv 56; quest None) |  |  |
| Pumpkaboo | Ghost/Grass | 335 | wild | The Hart's Run (grass, 8%, Lv 56-60) |  |  |
| Sandshrew (form 1) | Ice/Steel | 300 | wild | The Hoarwood (grass, 8%, Lv 58-62) |  | hits |
| Sawsbuck (form 3) | Normal/Grass | 475 | event | the Northern Rimewood (battle, Lv 48; quest IS_WHITE_STAG) |  |  |
| Tatsugiri (form 1) | Dragon/Water | 475 | event | the ice-fishing flats, Rimeholt (gift, Lv 48; quest IS_ELEVEN_YEARS) |  |  |
| Trevenant | Ghost/Grass | 474 | wild | The Bride Grove (grass, 6%, Lv 60-63) |  |  |
| Tyrunt | Rock/Dragon | 362 | event | The Snowbriar Dials, Snowbriar (gift, Lv 56; quest None) |  | hits |
| Mr. Rime | Ice/Psychic | 520 | evolution | from Mr. Mime (form 1) | Lv 42 |  |
| Sandslash (form 1) | Ice/Steel | 450 | evolution | from Sandshrew (form 1) | Icestone | hits |
| Tyrantrum | Rock/Dragon | 521 | evolution | from Tyrunt | Lv 39 | hits |
| Xatu | Psychic/Flying | 470 | evolution | from Natu | Lv 25 |  |

## Stage 10 (Act III, 10 badges) — before Gym 11: Odessa Gale (Flying), cap 67

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Shedinja | Bug/Ghost | 236 | event | Fernveil, the Veil-Gate Shrine (after the B-Rank) (gift, Lv 63; quest None) |  |  |

## Stage 11 (Act III, 11 badges) — before Gym 12: Ilsa Marr (Psychic), cap 70

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Aromatisse | Fairy | 462 | event | The Wired Wood (battle, Lv 64; quest None) |  |  |
| Oricorio (form 1) | Electric/Flying | 476 | wild | Conductors' Causeway (grass, 6%, Lv 64-68) |  |  |
| Pawmot | Electric/Fighting | 490 | wild | Stormwatch Spire 2F (cave, 6%, Lv 67-70) |  |  |
| Rabsca | Bug/Psychic | 470 | wild | Mirror Mere (grass, 6%, Lv 66-70) |  | hits |
| Spoink | Psychic | 330 | wild | Antumbra Threshold (grass, 4%, Lv 66-70) |  |  |
| Zebstrika | Electric | 497 | wild | Conductors' Causeway (grass, 6%, Lv 64-68) |  |  |
| Grumpig | Psychic | 470 | evolution | from Spoink | Lv 32 |  |

## Stage 12 (Act IV, 12 badges) — before Gym 13: Bastian Ore (Rock), cap 74

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Abomasnow | Grass/Ice | 494 | wild | Frostfang Pass (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Aerodactyl | Rock/Flying | 515 | wild | Cloudstair - Lower (grass, 2%, Lv 70-73, after Badge 12) |  |  |
| Alakazam | Psychic | 500 | event | Yesterday's Road (battle, Lv 67; quest None) |  |  |
| Alomomola | Water | 470 | wild | Ebb Hollow (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Amoonguss | Grass/Poison | 464 | wild | The Rootdeep (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Arctozolt | Electric/Ice | 505 | wild | Stillwater (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Arrokuda | Water | 280 | wild | Ferrow's Landing (Good Rod, 5%, Lv 70-73, after Badge 12) |  | hits |
| Axew | Dragon | 320 | event | the far roost, the Cinderhorn (egg, Lv 1; quest AS_EGG_RUN) |  |  |
| Azumarill | Water/Fairy | 420 | wild | Spinefall Gorge (surfing, 15%, Lv 68-74) |  | hits |
| Azurill | Normal/Fairy | 190 | wild | The Dyers' Ford (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Barraskewda | Water | 490 | wild | Ferrow's Landing (Super Rod, 4%, Lv 70-73, after Badge 12) |  | hits |
| Beldum | Steel/Psychic | 300 | wild | Frostfang Pass (cave, 2%, Lv 70-73, after Badge 12) |  | hits |
| Bounsweet | Grass | 210 | wild | Windfall Row (grass, 5%, Lv 70-73, after Badge 12) |  | hits |
| Breloom | Grass/Fighting | 460 | wild | The Rootdeep (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Budew | Grass/Poison | 280 | wild | Gossamer Wood (grass, 3%, Lv 70-73, after Badge 12) |  | hits |
| Bunnelby | Normal | 237 | wild | Marram Down (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Chandelure | Ghost/Fire | 520 | wild | Yesterday's Road (grass, 10%, Lv 71-73) |  |  |
| Chansey | Normal | 450 | wild | The Royal Chase (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Charcadet | Fire | 255 | wild | Lake Sallow (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Clefairy | Fairy | 323 | wild | Prism Falls (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Cleffa | Fairy | 218 | event | The Geode Hollow Riddle Stone, Geode Hollow (gift, Lv 67; quest None) |  |  |
| Corvisquire | Flying | 365 | wild | The Mast Glacier (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Cottonee | Grass/Fairy | 280 | wild | Thistledown Lea (grass, 5%, Lv 70-73, after Badge 12) |  | hits |
| Croagunk | Poison/Fighting | 300 | wild | The Leach Canyons (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Deino | Dark/Dragon | 300 | event | The Crucible, Cindervault (egg, Lv 1; quest None) |  |  |
| Diglett | Ground | 265 | wild | Brinecut Mine 1F (cave, 3%, Lv 70-73, after Badge 12) |  | hits |
| Donphan | Ground | 500 | wild | Spinefall Gorge (grass, 10%, Lv 70-74) |  | hits |
| Dragonair | Dragon | 420 | wild | Spinefall Gorge (Super Rod, 15%, Lv 68-74) |  |  |
| Dratini | Dragon | 300 | wild | Spinefall Gorge (Good Rod, 10%, Lv 63-71) |  |  |
| Drilbur | Ground | 328 | wild | Brinecut Mine 1F (cave, 3%, Lv 70-73, after Badge 12) |  | hits |
| Duosion | Psychic | 370 | wild | Antumbra Threshold (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Duraludon | Steel/Dragon | 535 | wild | Geode Hollow B1F (cave, 4%, Lv 71-74) |  | hits |
| Dusclops | Ghost | 455 | wild | The Dreaming Quarter (grass, 8%, Lv 72-73) |  |  |
| Duskull | Ghost | 295 | wild | Thistledown Manor (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Eevee | Normal | 325 | wild | Windfall Row (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Elekid | Electric | 360 | wild | Sluiceworks Turbine Hall (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Excadrill | Ground/Steel | 508 | wild | The Vertebrae (grass, 10%, Lv 72-74) |  | hits |
| Farigiraf | Normal/Psychic | 520 | event | The Dreaming Quarter Lamps, The Dreaming Quarter (gift, Lv 67; quest None) |  |  |
| Feebas | Water | 200 | wild | Ebbmouth (Good Rod, 2%, Lv 70-73, after Badge 12) |  | hits |
| Ferroseed | Grass/Steel | 305 | wild | Voltaic Sluiceworks (cave, 5%, Lv 70-73, after Badge 12) |  | hits |
| Ferrothorn | Grass/Steel | 489 | wild | The Bride Grove (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Fletchinder | Fire/Flying | 382 | wild | The Ashmarch (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Fletchling | Normal/Flying | 278 | wild | The Ferrymen's Mile (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Foongus | Grass/Poison | 294 | wild | Gossamer Wood (grass (night), 5%, Lv 70-73, after Badge 12) |  | hits |
| Forretress | Bug/Steel | 465 | wild | Gossamer Heartwood (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Frillish | Water/Ghost | 335 | wild | Saltmere - Promenade & Market (Good Rod, 3%, Lv 70-73, after Badge 12) |  | hits |
| Froslass | Ice/Ghost | 480 | wild | Stillwater (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Gardevoir | Psychic/Fairy | 518 | wild | The Obsidian Barrows (grass, 4%, Lv 68-72) |  |  |
| Garganacl | Rock | 500 | wild | Spinefall Gorge (grass, 6%, Lv 70-74) |  |  |
| Gastly | Ghost/Poison | 310 | wild | Thistledown Manor (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Gastrodon | Water/Ground | 475 | wild | The Grey Saltings (surfing, 4%, Lv 70-73, after Badge 12) |  | hits |
| Gigalith | Rock | 515 | wild | The Vertebrae (grass, 20%, Lv 72-74) |  |  |
| Gimmighoul | Ghost | 300 | wild | Antumbra Threshold (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Glalie | Ice | 480 | wild | Frostfang Pass 2F (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Gligar | Ground/Flying | 430 | wild | The Ironway (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Glimmet | Rock/Poison | 350 | wild | Brinecut Mine 1F (cave, 2%, Lv 70-73, after Badge 12) |  |  |
| Glimmora | Rock/Poison | 525 | wild | Geode Hollow (cave, 4%, Lv 69-74) |  |  |
| Gliscor | Ground/Flying | 510 | wild | The Vertebrae (grass, 15%, Lv 72-74) |  | hits |
| Golbat | Poison/Flying | 455 | wild | Static Tunnels Depths (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Gothita | Psychic | 290 | event | The Yesterday's Road Dials, Yesterday's Road (gift, Lv 67; quest None) |  |  |
| Gothitelle | Psychic | 490 | wild | The Obsidian Barrows (grass, 6%, Lv 68-72) |  |  |
| Gothorita | Psychic | 390 | wild | Antumbra Threshold (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Grimmsnarl | Dark/Fairy | 510 | wild | The Dreaming Quarter (grass, 4%, Lv 72-73) |  |  |
| Growlithe | Fire | 350 | wild | The Ashmarch (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Gurdurr | Fighting | 405 | wild | The Rootdeep (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Gyarados | Water/Flying | 540 | wild | Spinefall Gorge (surfing, 10%, Lv 68-74) |  | hits |
| Happiny | Normal | 220 | event | The Geode Hollow B1F Statues, Geode Hollow B1F (gift, Lv 67; quest None) |  |  |
| Hatenna | Psychic | 265 | wild | Rimewood Glade (grass, 2%, Lv 70-73, after Badge 12) |  |  |
| Hatterene | Psychic/Fairy | 510 | wild | The Dreaming Quarter (grass, 4%, Lv 72-73) |  |  |
| Hattrem | Psychic | 370 | wild | Antumbra Threshold (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Haunter | Ghost/Poison | 405 | wild | Yesterday's Road (grass, 10%, Lv 71-73) |  |  |
| Hawlucha | Fighting/Flying | 500 | wild | The Ferrymen's Mile (grass, 2%, Lv 70-73, after Badge 12) |  | hits |
| Heracross | Bug/Fighting | 500 | wild | Gossamer Wood (Headbutt, 3%, Lv 70-73, after Badge 12) |  | hits |
| Hippopotas | Ground | 330 | wild | The Brass Dunes (grass, 5%, Lv 70-73, after Badge 12) |  | hits |
| Hippowdon | Ground | 525 | wild | Spinefall Gorge (grass, 8%, Lv 70-74) |  | hits |
| Hitmonchan | Fighting | 455 | wild | Echo Coliseum (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Hitmonlee | Fighting | 455 | wild | Echo Coliseum (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Hitmontop | Fighting | 455 | wild | Echo Coliseum (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Horsea | Water | 295 | wild | Ferrow's Landing (Old Rod, 4%, Lv 70-73, after Badge 12) |  | hits |
| Impidimp | Dark/Fairy | 265 | wild | The Rehearsal (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Indeedee (form 1) | Psychic/Normal | 475 | event | Glassmere (gift, Lv 70; quest AN_OTHER_HALF) |  |  |
| Kadabra | Psychic | 400 | event | Cragholm Lift Galleries, the gallery scholar (gift, Lv 67; quest None) |  |  |
| Kirlia | Psychic/Fairy | 278 | wild | Mirror Mere (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Lampent | Ghost/Fire | 370 | wild | Emberfall (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Litwick | Ghost/Fire | 275 | wild | Thistledown Manor (cave, 3%, Lv 70-73, after Badge 12) |  |  |
| Lombre | Water/Grass | 340 | wild | Mirefen (surfing, 4%, Lv 70-73, after Badge 12) |  | hits |
| Lotad | Water/Grass | 220 | wild | Duneholt - Terrace Bazaar (surfing, 4%, Lv 70-73, after Badge 12) |  | hits |
| Lucario | Fighting/Steel | 525 | wild | Echo Coliseum (grass, 3%, Lv 70-73, after Badge 12) |  | hits |
| Magikarp | Water | 200 | wild | Spinefall Gorge (Old Rod, 60%, Lv 43-53) |  | hits |
| Magnemite | Electric/Steel | 325 | wild | Voltaic Sluiceworks (cave, 5%, Lv 70-73, after Badge 12) |  | hits |
| Magneton | Electric/Steel | 465 | wild | Yesterday's Road (grass, 10%, Lv 71-73) |  | hits |
| Magnezone | Electric/Steel | 535 | wild | Stormwatch Spire 2F (cave, 2%, Lv 70-73, after Badge 12) |  | hits |
| Mareanie | Poison/Water | 305 | wild | Mirefen (surfing, 4%, Lv 70-73, after Badge 12) |  | hits |
| Marill | Water/Fairy | 250 | wild | Thistledown Lea (surfing, 5%, Lv 70-73, after Badge 12) |  | hits |
| Metang | Steel/Psychic | 420 | wild | Geode Hollow (cave, 6%, Lv 69-74) |  | hits |
| Mienfoo | Fighting | 350 | wild | The Ironway (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Mienshao | Fighting | 510 | wild | Echo Coliseum (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Milotic | Water | 540 | wild | Spinefall Gorge (Super Rod, 5%, Lv 68-74) |  | hits |
| Nacli | Rock | 280 | wild | Marram Down (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Naclstack | Rock | 355 | wild | Geode Hollow (cave, 6%, Lv 69-74) |  |  |
| Ninjask | Bug/Flying | 456 | wild | Gossamer Heartwood (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Pawniard | Dark/Steel | 340 | wild | Grudgestone Quarry (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Pelipper | Water/Flying | 440 | wild | Ferrow's Landing (surfing, 4%, Lv 70-73, after Badge 12) |  | hits |
| Phanpy | Ground | 330 | wild | The Brass Dunes (grass, 5%, Lv 70-73, after Badge 12) |  | hits |
| Pichu | Electric | 205 | event | Dex's shrine in the Shattered Lowlight (gift, Lv 25; quest ZE_LOWLIGHT_LAMPS) |  |  |
| Pikachu | Electric | 320 | wild | The Lowlight (Shattered) (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Piloswine | Ice/Ground | 450 | wild | Frostfang Pass (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Pineco | Bug | 290 | wild | Windfall Row (Headbutt, 5%, Lv 70-73, after Badge 12) |  |  |
| Poliwag | Water | 300 | wild | Gossamer Deepwood (Old Rod, 5%, Lv 70-73, after Badge 12) |  | hits |
| Poliwhirl | Water | 385 | wild | Spinefall Gorge (surfing, 20%, Lv 68-74) |  | hits |
| Porygon | Normal | 395 | wild | The Rehearsal (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Porygon2 | Normal | 515 | wild | Stormwatch Spire 1F (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Pupitar | Rock/Ground | 410 | wild | Geode Hollow B1F (cave, 6%, Lv 71-74) |  | hits |
| Quagsire | Water/Ground | 430 | wild | Duneholt - Terrace Bazaar (surfing, 4%, Lv 70-73, after Badge 12) |  | hits |
| Ralts | Psychic/Fairy | 198 | event | End of the Saltmere breakwater, at night (gift, Lv 13; quest EL_SOUND_OF_SALTMERE) |  |  |
| Reuniclus | Psychic | 490 | wild | The Dreaming Quarter (grass, 6%, Lv 72-73) |  |  |
| Riolu | Fighting | 285 | wild | Thistledown Lea (grass, 1%, Lv 70-73, after Badge 12) |  | hits |
| Rookidee | Flying | 245 | wild | The Ferrymen's Mile (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Sableye | Dark/Ghost | 380 | wild | Geode Hollow (cave, 8%, Lv 69-74) |  |  |
| Scolipede | Bug/Poison | 485 | wild | Miasma Caverns B1F (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Scrafty | Dark/Fighting | 488 | wild | Grudgestone Quarry B1F (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Scraggy | Dark/Fighting | 348 | wild | Lake Sallow (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Scyther | Bug/Flying | 500 | wild | Windfall Row (grass, 2%, Lv 70-73, after Badge 12) |  |  |
| Seadra | Water | 440 | wild | Saltmere - Promenade & Market (Super Rod, 5%, Lv 70-73, after Badge 12) |  | hits |
| Shellos | Water | 325 | wild | Lacecliff Walk (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Shroomish | Grass | 295 | wild | Gossamer Wood (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Sinistea | Ghost | 308 | wild | Thistledown Manor (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Skarmory | Steel/Flying | 465 | wild | The Vertebrae (grass, 15%, Lv 72-74) |  | hits |
| Slowking | Water/Psychic | 490 | wild | The Dreaming Quarter (grass, 6%, Lv 72-73) |  | hits |
| Slowpoke | Water/Psychic | 315 | wild | Gullcry Caves 1F (cave, 5%, Lv 70-73, after Badge 12) |  | hits |
| Slowpoke (form 1) | Psychic | 315 | wild | The Dreaming Quarter (grass, 6%, Lv 72-73) |  |  |
| Smeargle | Normal | 250 | wild | The Dyers' Ford (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Sneasel | Dark/Ice | 430 | wild | Frostflat Causeway (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Snorunt | Ice | 300 | wild | Frostflat Causeway (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Snover | Grass/Ice | 334 | wild | The Rimewood (grass, 5%, Lv 70-73, after Badge 12) |  | hits |
| Solosis | Psychic | 290 | event | The Spinefall Gorge Bells, Spinefall Gorge (gift, Lv 67; quest None) |  |  |
| Staraptor | Normal/Flying | 485 | wild | Cloudstair - Summit (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Staravia | Normal/Flying | 340 | wild | The Mast Glacier (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Starly | Normal/Flying | 245 | event | The Vertebrae Pedestals, The Vertebrae (gift, Lv 67; quest None) |  |  |
| Staryu | Water | 340 | wild | Ferrow's Landing (Good Rod, 5%, Lv 70-73, after Badge 12) |  | hits |
| Steelix | Steel/Ground | 510 | wild | Geode Hollow (cave, 4%, Lv 69-74) |  | hits |
| Steenee | Grass | 290 | wild | Lantern Isle (grass, 5%, Lv 70-73, after Badge 12) |  | hits |
| Swinub | Ice/Ground | 250 | wild | Frostflat Causeway (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Swirlix | Fairy | 341 | wild | Prism Falls (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Talonflame | Fire/Flying | 499 | wild | Cloudstair - Summit (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Tangela | Grass | 435 | wild | Gossamer Deepwood (grass, 2%, Lv 70-73, after Badge 12) |  | hits |
| Tentacool | Water/Poison | 335 | wild | Ferrow's Landing (surfing, 4%, Lv 70-73, after Badge 12) |  | hits |
| Tentacruel | Water/Poison | 515 | wild | Ferrow's Landing (surfing, 4%, Lv 70-73, after Badge 12) |  | hits |
| Timburr | Fighting | 305 | wild | Brinecut Mine 1F (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Togepi | Fairy | 245 | wild | The Ferrymen's Mile (grass, 2%, Lv 70-73, after Badge 12) |  |  |
| Torkoal | Fire | 470 | wild | The Ashmarch (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Toxapex | Poison/Water | 495 | wild | Mirefen (Super Rod, 5%, Lv 70-73, after Badge 12) |  | hits |
| Toxicroak | Poison/Fighting | 490 | wild | The Rootdeep (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Tsareena | Grass | 510 | wild | The Hart's Run (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Tyranitar | Rock/Dark | 600 | wild | The Vertebrae (grass, 10%, Lv 72-74) |  |  |
| Tyrogue | Fighting | 210 | event | The Obsidian Barrows Levers, The Obsidian Barrows (gift, Lv 67; quest None) |  | hits |
| Venipede | Bug/Poison | 260 | wild | Gossamer Wood (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Vulpix (form 1) | Ice | 299 | wild | Emberfall (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Whirlipede | Bug/Poison | 360 | wild | Miasma Caverns (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Wingull | Water/Flying | 270 | wild | Ferrow's Landing (surfing, 4%, Lv 70-73, after Badge 12) |  | hits |
| Wooper | Water/Ground | 210 | wild | Ebbmouth (surfing, 5%, Lv 70-73, after Badge 12) |  | hits |
| Yanma | Bug/Flying | 390 | wild | Gossamer Deepwood (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Zubat | Poison/Flying | 245 | wild | Brinecut Mine 1F (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Arcanine | Fire | 555 | evolution | from Growlithe | Firestone |  |
| Bisharp | Dark/Steel | 490 | evolution | from Pawniard | Lv 52 | hits |
| Blissey | Normal | 540 | evolution | from Chansey | Happiness |  |
| Clefable | Fairy | 483 | evolution | from Clefairy | Moonstone |  |
| Corviknight | Flying/Steel | 495 | evolution | from Corvisquire | Lv 38 | hits |
| Crobat | Poison/Flying | 535 | evolution | from Golbat | Happiness |  |
| Diggersby | Normal/Ground | 423 | evolution | from Bunnelby | Lv 20 | hits |
| Dragonite | Dragon/Flying | 600 | evolution | from Dragonair | Lv 55 |  |
| Dugtrio | Ground | 425 | evolution | from Diglett | Lv 26 | hits |
| Electabuzz | Electric | 490 | evolution | from Elekid | Lv 30 |  |
| Espeon | Psychic | 525 | evolution | from Eevee | HappinessDay |  |
| Flareon | Fire | 525 | evolution | from Eevee | Firestone |  |
| Fraxure | Dragon | 410 | evolution | from Axew | Lv 38 |  |
| Gallade | Psychic/Fighting | 518 | evolution | from Kirlia | Dawnstone | hits |
| Gholdengo | Steel/Ghost | 550 | evolution | from Gimmighoul | CollectItems GIMMIGHOULCOIN | hits |
| Glaceon | Ice | 525 | evolution | from Eevee | Icestone |  |
| Haxorus | Dragon | 540 | evolution | from Fraxure | Lv 48 |  |
| Hydreigon | Dark/Dragon | 600 | evolution | from Zweilous | Lv 64 |  |
| Jellicent | Water/Ghost | 480 | evolution | from Frillish | Lv 40 | hits |
| Jolteon | Electric | 525 | evolution | from Eevee | Thunderstone |  |
| Leafeon | Grass | 525 | evolution | from Eevee | Leafstone | hits |
| Ludicolo | Water/Grass | 480 | evolution | from Lombre | Waterstone | hits |
| Mamoswine | Ice/Ground | 530 | evolution | from Piloswine | HasMove ANCIENTPOWER | hits |
| Metagross | Steel/Psychic | 600 | evolution | from Metang | Lv 45 | hits |
| Morgrem | Dark/Fairy | 370 | evolution | from Impidimp | Lv 32 |  |
| Ninetales (form 1) | Ice/Fairy | 505 | evolution | from Vulpix (form 1) | Icestone |  |
| Poliwrath | Water/Fighting | 510 | evolution | from Poliwhirl | Waterstone | hits |
| Raichu | Electric | 485 | evolution | from Pikachu | Thunderstone |  |
| Roselia | Grass/Poison | 400 | evolution | from Budew | HappinessDay | hits |
| Roserade | Grass/Poison | 515 | evolution | from Roselia | Shinystone | hits |
| Slowbro | Water/Psychic | 490 | evolution | from Slowpoke | Lv 37 | hits |
| Starmie | Water/Psychic | 520 | evolution | from Staryu | Waterstone | hits |
| Sylveon | Fairy | 525 | evolution | from Eevee | HappinessMoveType FAIRY |  |
| Tangrowth | Grass | 535 | evolution | from Tangela | HasMove ANCIENTPOWER | hits |
| Togekiss | Fairy/Flying | 545 | evolution | from Togetic | Shinystone |  |
| Togetic | Fairy/Flying | 405 | evolution | from Togepi | Happiness |  |
| Umbreon | Dark | 525 | evolution | from Eevee | HappinessNight |  |
| Vaporeon | Water | 525 | evolution | from Eevee | Waterstone | hits |
| Whimsicott | Grass/Fairy | 480 | evolution | from Cottonee | Sunstone | hits |
| Yanmega | Bug/Flying | 515 | evolution | from Yanma | HasMove ANCIENTPOWER |  |
| Zweilous | Dark/Dragon | 420 | evolution | from Deino | Lv 50 |  |

## Stage 13 (Act IV, 13 badges) — before Gym 14: Ysolde Ashgrave (Ghost), cap 78

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Dondozo | Water | 530 | event | Darkglass Mine B1F, the flooded chamber (battle, Lv 69; quest None) |  |  |
| Jangmo-o | Dragon | 300 | wild | The Jawbone Ridge (grass, 4%, Lv 72-76) |  |  |
| Linoone (form 1) | Dark/Normal | 420 | wild | Hindmoor (grass, 4%, Lv 74-78) |  | hits+immune |
| Sinistea (form 1) | Ghost | 308 | event | Vane Hall's music room (battle, Lv 64; quest None) |  | hits |
| Vulpix | Fire | 299 | event | Gravenmoor, the foxfire lamplighter (gift, Lv 71; quest None) |  |  |
| Hakamo-o | Dragon/Fighting | 420 | evolution | from Jangmo-o | Lv 35 |  |
| Kommo-o | Dragon/Fighting | 600 | evolution | from Hakamo-o | Lv 45 |  |
| Ninetales | Fire | 505 | evolution | from Vulpix | Firestone |  |
| Obstagoon | Dark/Normal | 520 | evolution | from Linoone (form 1) | Lv 35 | hits+immune |

## Stage 14 (Act IV, 14 badges) — before Gym 15: Magnus Strade (Steel), cap 82

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Armarouge | Fire/Psychic | 525 | event | The Noonless Road (battle, Lv 75; quest None) |  | hits |
| Dracozolt | Electric/Dragon | 505 | event | Cogsworth Restorer, Cogsworth (gift, Lv 75; quest None) |  |  |
| Dusknoir | Ghost | 525 | wild | Giratina's Reverse Depths (grass, 6%, Lv 78-80) |  |  |
| Gengar | Ghost/Poison | 500 | wild | Giratina's Reverse Depths (grass, 6%, Lv 78-80) |  |  |
| Meowth (form 2) | Steel | 290 | wild | The Slag Mesa (grass, 6%, Lv 77-81) |  |  |
| Poltchageist | Grass/Ghost | 308 | wild | The Noonless Road (grass, 6%, Lv 75-79) |  |  |
| Polteageist | Ghost | 508 | wild | The Hush (grass, 6%, Lv 79-80) |  |  |
| Sinistcha | Grass/Ghost | 508 | event | The Slag Mesa (battle, Lv 75; quest None) |  |  |
| Perrserker | Steel | 440 | evolution | from Meowth (form 2) | Lv 28 |  |

## Stage 15 (Act IV, 15 badges) — before Gym 16: Nyx Calloway (Dark), cap 85

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Gorebyss | Water | 485 | wild | Under the Drownings (grass, 6%, Lv 79-82) |  |  |
| Huntail | Water | 485 | wild | Under the Drownings (grass, 6%, Lv 79-82) |  |  |
| Kingdra | Water/Dragon | 540 | wild | The Drownings (Super Rod, 5%, Lv 79-82) |  |  |
| Morpeko | Electric/Dark | 436 | gift | Underveil - Moon Market (story gift) |  |  |
| Scizor | Bug/Steel | 500 | wild | The Hanging Stair (grass, 4%, Lv 78-82) |  | hits |
| Weavile | Dark/Ice | 510 | evolution | from Sneasel | Razorclaw |  |

## Stage 16 (Act V, 16 badges) — before Gym 17: Celestine Aubade (Fairy), cap 88

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Aegislash | Steel/Ghost | 500 | wild | The Hush (grass, 4%, Lv 82-85, after Badge 16) |  | hits |
| Alcremie | Fairy | 495 | wild | The Gloamwood Verge (grass, 4%, Lv 81-84) |  |  |
| Annihilape | Fighting/Ghost | 535 | wild | Echo Coliseum (grass, 5%, Lv 82-85, after Badge 16) |  |  |
| Arctibax | Dragon/Ice | 423 | wild | Frostfang Pass 2F (cave, 4%, Lv 82-85, after Badge 16) |  |  |
| Bagon | Dragon | 300 | wild | Frostfang Pass 2F (cave, 4%, Lv 82-85, after Badge 16) |  |  |
| Ceruledge | Fire/Ghost | 525 | event | Lightless Deep (battle, Lv 82; quest None) |  |  |
| Clodsire | Poison/Ground | 430 | event | The Throat (battle, Lv 82; quest None) |  | hits |
| Darumaka (form 2) | Ice | 315 | wild | Emberfall (grass, 5%, Lv 82-85, after Badge 16) |  |  |
| Doublade | Steel/Ghost | 448 | wild | Darkglass Mine (cave, 5%, Lv 82-85, after Badge 16) |  | hits |
| Dracovish | Water/Dragon | 505 | wild | Aurelia - Drowned Spires (grass, 3%, Lv 82-85, after Badge 16) |  |  |
| Dragapult | Dragon/Ghost | 600 | wild | The Hush (grass, 2%, Lv 82-85, after Badge 16) |  |  |
| Drakloak | Dragon/Ghost | 410 | wild | The Noonless Road (grass, 4%, Lv 82-85, after Badge 16) |  |  |
| Espathra | Psychic | 481 | wild | Mirror Mere (grass, 4%, Lv 82-85, after Badge 16) |  |  |
| Finizen | Water | 315 | wild | Ferrow's Landing (surfing, 5%, Lv 82-85, after Badge 16) |  |  |
| Flittle | Psychic | 255 | wild | Mirror Mere (grass, 5%, Lv 82-85, after Badge 16) |  |  |
| Frigibax | Dragon/Ice | 320 | wild | Frostfang Pass (cave, 4%, Lv 82-85, after Badge 16) |  |  |
| Gabite | Dragon/Ground | 410 | wild | The Rib Road (grass, 2%, Lv 82-85, after Badge 16) |  |  |
| Honedge | Steel/Ghost | 325 | wild | Thistledown Manor (cave, 3%, Lv 82-85, after Badge 16) |  | hits |
| Larvesta | Bug/Fire | 360 | wild | Gossamer Wood (grass, 2%, Lv 82-85, after Badge 16) |  |  |
| Machoke | Fighting | 405 | wild | The Rootdeep (cave, 5%, Lv 82-85, after Badge 16) |  |  |
| Machop | Fighting | 305 | wild | Brinecut Mine 1F (cave, 5%, Lv 82-85, after Badge 16) |  |  |
| Munchlax | Normal | 390 | wild | The Ferrymen's Mile (grass, 3%, Lv 82-85, after Badge 16) |  |  |
| Politoed | Water | 500 | event | The Blindwater (battle, Lv 82; quest None) |  |  |
| Shelgon | Dragon | 420 | wild | The Cinderhorn Caldera (grass, 1%, Lv 82-85, after Badge 16) |  |  |
| Shellder | Water | 305 | wild | Ferrow's Landing (Good Rod, 2%, Lv 82-85, after Badge 16) |  |  |
| Slurpuff | Fairy | 480 | wild | The Gloamwood Verge (grass, 6%, Lv 81-84) |  |  |
| Sneasler | Fighting/Poison | 510 | event | The Inverted Ward (battle, Lv 82; quest None) |  | hits |
| Snorlax | Normal | 540 | wild | The Inverted Ward (grass, 4%, Lv 83-84) |  |  |
| Ursaluna | Ground/Normal | 550 | event | The Gloamwood Verge, at the foot of the great stair (battle, Lv 83; quest None) |  |  |
| Wynaut | Psychic | 260 | wild | Antumbra Threshold (grass, 4%, Lv 82-85, after Badge 16) |  |  |
| Baxcalibur | Dragon/Ice | 600 | evolution | from Arctibax | Lv 54 |  |
| Cloyster | Water/Ice | 525 | evolution | from Shellder | Waterstone |  |
| Darmanitan (form 2) | Ice | 480 | evolution | from Darumaka (form 2) | Icestone |  |
| Garchomp | Dragon/Ground | 600 | evolution | from Gabite | Lv 48 |  |
| Palafin | Water | 457 | evolution | from Finizen | Lv 38 |  |
| Salamence | Dragon/Flying | 600 | evolution | from Shelgon | Lv 50 |  |
| Volcarona | Bug/Fire | 550 | evolution | from Larvesta | Lv 59 |  |
| Wobbuffet | Psychic | 405 | evolution | from Wynaut | Lv 15 |  |

## Stage 17 (Act V, 17 badges) — before Gym 18: Sigrun Ashfall (Dragon), cap 90

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Appletun | Grass/Dragon | 485 | wild | Thornwar Marches Hollow (cave, 4%, Lv 85-87) |  | hits |
| Flapple | Grass/Dragon | 485 | wild | Thornwar Marches Hollow (cave, 4%, Lv 85-87) |  | hits |
| Goomy | Dragon | 300 | gift | The Thornwar Marches (story gift) |  | hits |
| Kingambit | Dark/Steel | 550 | event | The Rimed Sands, holding the mine road (battle, Lv 86; quest None) |  |  |

## Stage 18 (Act V, 18 badges) — the Festival of Champions

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Conkeldurr | Fighting | 505 | wild | Sovereign's Ascent 1F (cave, 4%, Lv 86-91) |  |  |
| Electivire | Electric | 540 | wild | The Glassfall Scar (grass, 6%, Lv 89-93) |  |  |
| Golem | Rock/Ground | 495 | wild | Sovereign's Ascent 2F (cave, 6%, Lv 87-92) |  |  |
| Machamp | Fighting | 505 | wild | Sovereign's Ascent 1F (cave, 4%, Lv 86-91) |  |  |
| Magmortar | Fire | 540 | wild | The Glassfall Scar (grass, 6%, Lv 89-93) |  |  |
| Porygon-Z | Normal | 535 | wild | The Glassfall Scar (grass, 6%, Lv 89-93) |  |  |
| Rhyperior | Ground/Rock | 535 | wild | Sovereign's Ascent 2F (cave, 6%, Lv 87-92) |  |  |

## Post-game

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Arceus | Normal | 720 | event | the Prism Arena, on the Ring where Valen held it (boss, Lv 100; quest PG_ARCEUS) |  |  |
| Articuno | Ice/Flying | 580 | event | Odessa: the Hoarwood (boss, Lv 85; quest PG_ROAMERS) |  |  |
| Azelf | Psychic | 580 | event | Lake Sallow (650): Will (boss, Lv 84; quest PG_LAKES) |  |  |
| Calyrex | Psychic/Grass | 500 | event | the Hoarwood's old harvest field (701) (boss, Lv 93; quest PG_CALYREX) |  |  |
| Celebi | Psychic/Grass | 600 | event | Celestine: the oldest tree in the Gloamwood (boss, Lv 84; quest PG_ROAMERS) |  |  |
| Chi-Yu | Dark/Fire | 570 | event | Ashkaar Ruin Shrine (boss, Lv 93; quest PG_RUIN_QUARTET) |  |  |
| Chien-Pao | Dark/Ice | 570 | event | Isenmar Ruin Shrine (boss, Lv 93; quest PG_RUIN_QUARTET) |  |  |
| Cobalion | Steel/Fighting | 580 | event | Kaito: the shafts above the Iron Pit (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Cresselia | Psychic | 580 | event | Ysolde: the Dreaming Quarter (768) (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Darkrai | Dark | 600 | event | Ysolde: Vane Hall, the music room (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Deoxys | Psychic | 600 | event | Bastian: the meteor in the Crystal Cavern (boss, Lv 88; quest PG_ROAMERS) |  |  |
| Dialga | Steel/Dragon | 680 | event | Creation Anomaly (Temporal Rift) (boss, Lv 98; quest PG_BOX_LEGENDS) |  |  |
| Diancie | Rock/Fairy | 600 | event | Celestine: the Gloamwood (boss, Lv 85; quest PG_ROAMERS) |  |  |
| Entei | Fire | 580 | event | Sahar: the Undersands road (boss, Lv 85; quest PG_ROAMERS) |  |  |
| Fezandipiti | Poison/Fairy | 555 | event | Elowen's the south border stone (boss, Lv 84; quest PG_OGERPON) |  |  |
| Genesect | Bug/Steel | 600 | event | the Black Site archive, the prototype bay (boss, Lv 88; quest PG_TYPENULL) |  |  |
| Giratina (form 1) | Ghost/Dragon | 680 | event | the Distortion Core (910) (boss, Lv 98; quest PG_GIRATINA) |  |  |
| Glastrier | Ice | 580 | event | the Hoarwood (701): Anja's half of the song (boss, Lv 93; quest PG_CALYREX) |  |  |
| Groudon | Ground | 670 | event | the Duneholt Undersands (783): Sahar (boss, Lv 95; quest PG_WEATHER_TRIO) |  |  |
| Heatran | Fire/Steel | 600 | event | Brann: the Cinderhorn caldera (664) (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Hoopa | Psychic/Ghost | 600 | event | Nyx: a ring for sale in the Moon Market (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Iron Leaves | Grass/Psychic | 590 | event | Shardfall Deep Crater (Future Echo) (boss, Lv 94; quest PG_PARADOX) |  |  |
| Jirachi | Steel/Psychic | 600 | event | Tamsin: a wish-tag on the Lantern Rope (boss, Lv 84; quest PG_ROAMERS) |  |  |
| Kubfu | Fighting | 385 | event | the Iron Pit (263), after five rounds (gift, Lv 80; quest PG_KUBFU) |  |  |
| Kyogre | Water | 670 | event | the Vault Depths under Whalebone Keep (318): Anja (boss, Lv 95; quest PG_WEATHER_TRIO) |  |  |
| Kyurem | Dragon/Ice | 660 | event | the Frostfang core (boss, Lv 98; quest PG_TAO_TRIO) |  |  |
| Latias | Dragon/Psychic | 600 | event | Marisol: the Hallow Strait (900) (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Latios | Dragon/Psychic | 600 | event | Marisol: the Hallow Strait (901) (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Manaphy | Water | 600 | event | Marisol: the Hallow Strait seabed (boss, Lv 84; quest PG_ROAMERS) |  |  |
| Marshadow | Fighting/Ghost | 600 | event | Corvin: the Quiet Ward's shadows (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Meloetta | Normal/Psychic | 600 | event | the Crownhaven Opera Hall (Opening Night) (boss, Lv 85; quest PG_MELOETTA) |  |  |
| Mesprit | Psychic | 580 | event | Lake Rime (300): Emotion (boss, Lv 84; quest PG_LAKES) |  |  |
| Mew | Psychic | 600 | event | Ilsa: a thought nobody in Lucent is thinking (boss, Lv 84; quest PG_ROAMERS) |  |  |
| Moltres | Fire/Flying | 580 | event | Odessa: the Cinderhorn (boss, Lv 85; quest PG_ROAMERS) |  |  |
| Munkidori | Poison/Psychic | 555 | event | Elowen's the east border stone (boss, Lv 84; quest PG_OGERPON) |  |  |
| Necrozma | Psychic | 600 | event | Light Anomaly (Prism Rift) (boss, Lv 98; quest PG_BOX_LEGENDS) |  |  |
| Nihilego | Rock/Poison | 570 | event | Gravenmoor Rift Core (boss, Lv 92; quest PG_UBS) |  |  |
| Ogerpon | Grass | 550 | event | the Bride Grove (708), under the Bride Tree (boss, Lv 88; quest PG_OGERPON) |  |  |
| Okidogi | Poison/Fighting | 555 | event | Elowen's the north border stone (boss, Lv 84; quest PG_OGERPON) |  |  |
| Palkia | Water/Dragon | 680 | event | Creation Anomaly (Spatial Rift) (boss, Lv 98; quest PG_BOX_LEGENDS) |  |  |
| Pecharunt | Poison/Ghost | 600 | event | the Lightless Deep, under the Moon Market (boss, Lv 86; quest PG_PECHARUNT) |  |  |
| Poipole | Poison | 420 | event | The Eleventh Bleed Rift (boss, Lv 92; quest PG_UBS) |  |  |
| Raikou | Electric | 580 | event | Rook: the Static Tunnels (boss, Lv 85; quest PG_ROAMERS) |  |  |
| Rayquaza | Dragon/Flying | 680 | event | the Skyreach summit (boss, Lv 98; quest PG_WEATHER_TRIO) |  |  |
| Regice | Ice | 580 | event | the Whalebone Vault (308) (boss, Lv 84; quest PG_REGIS) |  |  |
| Regidrago | Dragon | 580 | event | the Wyrmscar, the dragon-fang chamber (boss, Lv 86; quest PG_REGIS) |  |  |
| Regieleki | Electric | 580 | event | the Static Tunnels, the electromagnet chamber (boss, Lv 86; quest PG_REGIS) |  |  |
| Regigigas | Normal | 670 | event | the Aurelia Ruin Vault (boss, Lv 90; quest PG_REGIS) |  |  |
| Regirock | Rock | 580 | event | Stonesleep (788), the west chamber (boss, Lv 84; quest PG_REGIS) |  |  |
| Registeel | Steel | 580 | event | the Cogsworth core (boss, Lv 84; quest PG_REGIS) |  |  |
| Reshiram | Dragon/Fire | 680 | event | the Wyrmscar depths: Sigrun tests you first (boss, Lv 95; quest PG_TAO_TRIO) |  |  |
| Shaymin | Grass | 600 | event | Celestine: the Gloamwood clearing (boss, Lv 84; quest PG_ROAMERS) |  |  |
| Spectrier | Ghost | 580 | event | the Obsidian Barrows (760): Ysolde's half (boss, Lv 93; quest PG_CALYREX) |  |  |
| Suicune | Water | 580 | event | Anja: Lake Rime at dawn (boss, Lv 85; quest PG_ROAMERS) |  |  |
| Tapu Bulu | Grass/Fairy | 570 | event | Shardfall South Monolith (boss, Lv 92; quest PG_TAPUS) |  |  |
| Tapu Fini | Water/Fairy | 570 | event | Shardfall West Monolith (boss, Lv 92; quest PG_TAPUS) |  |  |
| Tapu Koko | Electric/Fairy | 570 | event | Shardfall East Monolith (boss, Lv 92; quest PG_TAPUS) |  |  |
| Tapu Lele | Psychic/Fairy | 570 | event | Shardfall North Monolith (boss, Lv 92; quest PG_TAPUS) |  |  |
| Tatsugiri | Dragon/Water | 475 | wild | Tide-Vault Shoals (surfing, 15%, Lv 90-98) |  |  |
| Terrakion | Rock/Fighting | 580 | event | Kaito: the Long Drop (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Ting-Lu | Dark/Ground | 570 | event | Ossaria Ruin Shrine (boss, Lv 93; quest PG_RUIN_QUARTET) |  |  |
| Type: Null | Normal | 534 | event | the Meridian Black Site (699), the cradle (gift, Lv 82; quest PG_TYPENULL) |  |  |
| Uxie | Psychic | 580 | event | Mirror Mere (Lucent): Knowledge (boss, Lv 84; quest PG_LAKES) |  |  |
| Victini | Psychic/Fire | 600 | event | Dorian: the Lantern Theatre's lucky seat (boss, Lv 84; quest PG_ROAMERS) |  |  |
| Virizion | Grass/Fighting | 580 | event | Juno: the Royal Chase (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Volcanion | Fire/Water | 600 | event | Sigrun: the Scaldwater vents (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Walking Wake | Water/Dragon | 590 | event | Shardfall Deep Crater (Past Echo) (boss, Lv 94; quest PG_PARADOX) |  |  |
| Wo-Chien | Dark/Grass | 570 | event | Elowen Ruin Shrine (boss, Lv 93; quest PG_RUIN_QUARTET) |  |  |
| Zapdos | Electric/Flying | 580 | event | Odessa: the Stormfront (boss, Lv 85; quest PG_ROAMERS) |  |  |
| Zekrom | Dragon/Electric | 680 | event | the Stormwatch Spire roof (746): Rook (boss, Lv 95; quest PG_TAO_TRIO) |  |  |
| Zeraora | Electric | 600 | event | Magnus: the Cogsworth grid at night (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Zygarde (form 2) | Dragon/Ground | 708 | event | Valen's memorial (Crownhaven) (boss, Lv 98; quest PG_ZYGARDE) |  |  |
| Naganadel | Poison/Dragon | 540 | evolution | from Poipole | HasMove DRAGONPULSE |  |
| Silvally | Normal | 570 | evolution | from Type: Null | Happiness |  |
| Urshifu | Fighting/Dark | 550 | evolution | from Kubfu | Event 1 |  |

## Not counted

Encounter versions 1 (Bleed-spread, Act IV+) and 2 (Ruin Route) are written for these maps, but nothing in the game switches `encounter_version` on yet: The Ferrymen's Mile (v1), Windfall Row (v1), Gossamer Wood (v1).
