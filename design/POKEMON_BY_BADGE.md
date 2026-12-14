# POKEMON_BY_BADGE — which Pokémon you can have at each stretch of the story

> **Generated** by `python3 -I tools/availability/by_badge.py` (don't edit by hand). Layout after the Reborn and
> Rejuvenation community availability guides: one section per badge stretch, each Pokémon with the earliest way to
> get it, and the answers to the next Warden marked. Sortable copy: `design/pokemon_by_badge.csv`.
> **Stages** are maps.json's segments: since the 2026-12-07 reboot a stage leads to the gym `tools/availability/stages.py`
> names (Kaito's Gym 1 sits in Ferrow's Landing, so Briarwick, stage 1, leads to Tamsin's Gym 3), with that gym's cap.
> **Counts:** a wild slot from max(map stage, its method: Rock Smash with 2 badges, Surf with 7, the Good Rod from stage 3, the Super Rod from 10);
> an evolution once its level is under that stretch's cap or its item/Linking Cord can be had; wild and gift
> Pokémon of a Velmoran species are the Velmoran form. **Answers:** `hits` = one of its types is super effective on
> the next Warden's type, `immune` = it ignores that type (typing only, not moves). Legendaries are listed only where
> the game hands one out.

## Summary

| Stage | Act | Badges held | Next Warden | Cap | New Pokémon | Of them evolutions | Total | Answers in total |
|---|---|---|---|---|---|---|---|---|
| 0 | Act I | 0 | Gym 1 Kaito Ren (Fighting, Ferrow's Landing) | 20 | 141 | 54 | 141 | 24 |
| 1 | Act I | 2 | Gym 3 Tamsin Loom (Bug, Briarwick) | 35 | 175 | 84 | 316 | 82 |
| 2 | Act I | 3 | Gym 4 Marisol Reyes (Water, Ebbmouth) | 40 | 103 | 42 | 419 | 91 |
| 3 | Act I | 4 | Gym 5 Rook Calder (Electric, Lumen City) | 44 | 55 | 17 | 474 | 22 |
| 4 | Act II | 5 | Gym 6 Sahar Ostrand (Ground, Duneholt) | 48 | 53 | 32 | 527 | 252 |
| 5 | Act II | 6 | Gym 7 Corvin Mott (Poison, Mirefen) | 52 | 26 | 9 | 553 | 87 |
| 6 | Act II | 7 | Gym 8 Brann Holloway (Fire, Cindervault) | 56 | 33 | 9 | 586 | 165 |
| 7 | Act II | 8 | Gym 9 Juno Hale (Grass, Verdance) | 60 | 22 | 2 | 608 | 248 |
| 8 | Act III | 8 | Gym 9 Juno Hale (Grass, Verdance) | 60 | 15 | 3 | 623 | 248 |
| 9 | Act III | 9 | Gym 10 Anja Sorrel (Ice, Rimeholt) | 64 | 80 | 37 | 703 | 172 |
| 10 | Act III | 10 | Gym 11 Odessa Gale (Flying, Skyreach) | 68 | 3 | 0 | 706 | 128 |
| 11 | Act III | 11 | Gym 12 Ilsa Marr (Psychic, Lucent) | 72 | 14 | 2 | 720 | 165 |
| 12 | Act IV | 12 | Gym 13 Bastian Ore (Rock, Cragholm) | 76 | 88 | 34 | 808 | 372 |
| 13 | Act IV | 13 | Gym 14 Ysolde Ashgrave (Ghost, Gravenmoor) | 80 | 14 | 3 | 822 | 219 |
| 14 | Act IV | 14 | Gym 15 Magnus Strade (Steel, Cogsworth) | 83 | 7 | 1 | 829 | 172 |
| 15 | Act IV | 15 | Gym 16 Nyx Calloway (Dark, Underveil) | 86 | 7 | 1 | 836 | 184 |
| 16 | Act V | 16 | Gym 17 Celestine Aubade (Fairy, Gloaming) | 88 | 20 | 8 | 856 | 126 |
| 17 | Act V | 17 | Gym 18 Sigrun Ashfall (Dragon, Wyrmrest) | 90 | 2 | 0 | 858 | 144 |
| 18 | Act V | 18 | Festival of Champions | 95 | 10 | 2 | 868 |  |
| 19 | post-game | 18 | post-game | 100 | 74 | 3 | 942 |  |

## Stage 0 (Act I, 0 badges) — before Gym 1: Kaito Ren (Fighting), cap 20

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Aipom | Normal | 360 | wild | Windfall Row (Headbutt, 5%, Lv 6-8) |  |  |
| Bounsweet | Grass | 210 | wild | Windfall Row (grass, 12%, Lv 5-7) |  |  |
| Bulbasaur | Grass/Poison | 318 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Buneary | Normal | 350 | wild | Lacecliff Walk (grass, 12%, Lv 13-16) |  |  |
| Bunnelby | Normal | 237 | wild | Marram Down (grass, 3%, Lv 14-17) |  |  |
| Burmy | Bug | 224 | wild | Windfall Row (Headbutt, 20%, Lv 5-8) |  |  |
| Carbink | Rock/Fairy | 500 | static | The Glassed Orchard (one-off wild battle) |  | hits |
| Charmander | Fire | 309 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Cherubi | Grass | 275 | wild | Windfall Row (Headbutt, 5%, Lv 5-8) |  |  |
| Chespin | Grass | 313 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Chikorita | Grass | 318 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Chimchar | Fire | 309 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Combee | Bug/Flying | 244 | wild | Windfall Row (Headbutt, 30%, Lv 5-8) |  | hits |
| Corphish | Water | 308 | wild | Lacecliff Walk (Old Rod, 30%, Lv 13-17) |  |  |
| Cutiefly | Bug/Fairy | 304 | wild | Lacecliff Walk (grass, 10%, Lv 13-16) |  | hits |
| Cyndaquil | Fire | 309 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Dwebble | Bug/Rock | 325 | wild | Marram Down (grass, 4%, Lv 15-17) |  |  |
| Eevee | Normal | 325 | gift | Pell Playhouse - Auditorium (story gift) |  |  |
| Fennekin | Fire | 307 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Fidough | Fairy | 312 | wild | Windfall Row (grass, 9%, Lv 5-7) |  | hits |
| Finneon | Water | 330 | wild | Ferrow's Landing (Old Rod, 50%, Lv 10-15) |  |  |
| Fletchling | Normal/Flying | 278 | wild | The Ferrymen's Mile (grass, 4%, Lv 4-6) |  | hits |
| Froakie | Water | 314 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Fuecoco | Fire | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Gossifleur | Grass | 250 | wild | Windfall Row (grass, 10%, Lv 5-7) |  |  |
| Grookey | Grass | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Hoothoot | Normal/Flying | 262 | wild | The Ferrymen's Mile (grass (night), 20%, Lv 3-5) |  | hits |
| Hoppip | Grass/Flying | 250 | wild | Lacecliff Walk (grass, 5%, Lv 13-16) |  | hits |
| Horsea | Water | 295 | wild | Saltmere - Promenade & Market (Old Rod, 20%, Lv 15-19) |  |  |
| Illumise | Bug | 430 | wild | Marram Down (grass (night), 10%, Lv 14-17) |  |  |
| Krabby | Water | 325 | wild | Lacecliff Walk (grass, 7%, Lv 13-16) |  |  |
| Kricketot (Velmoran) | Bug/Steel | 194 | wild | Marram Down (grass, 9%, Lv 14-17) |  |  |
| Lechonk | Normal | 254 | wild | The Ferrymen's Mile (grass, 15%, Lv 3-5) |  |  |
| Lillipup | Normal | 275 | wild | The Ferrymen's Mile (grass, 15%, Lv 3-5) |  |  |
| Litleo | Fire/Normal | 369 | wild | Windfall Row (grass, 3%, Lv 6-8) |  |  |
| Litten | Fire | 320 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Meowth | Normal | 290 | wild | Windfall Row (grass (night), 15%, Lv 5-8) |  |  |
| Minccino | Normal | 300 | wild | Lacecliff Walk (grass, 9%, Lv 13-16) |  |  |
| Mudkip | Water | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Nacli | Rock | 280 | wild | Marram Down (grass, 4%, Lv 15-17) |  |  |
| Nickit | Dark | 245 | wild | The Ferrymen's Mile (grass (night), 15%, Lv 3-5) |  |  |
| Nidoran♀ | Poison | 275 | wild | Windfall Row (grass, 8%, Lv 5-7) |  |  |
| Nidoran♂ | Poison | 273 | wild | Windfall Row (grass, 8%, Lv 5-7) |  |  |
| Noibat | Flying/Dragon | 245 | wild | Lacecliff Walk (grass (night), 10%, Lv 13-16) |  | hits |
| Nymble | Bug | 210 | wild | Windfall Row (grass (night), 10%, Lv 5-7) |  |  |
| Oddish | Grass/Poison | 320 | wild | Windfall Row (grass (night), 15%, Lv 5-7) |  |  |
| Oshawott | Water | 308 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Pidgey | Normal/Flying | 251 | wild | Windfall Row (grass, 5%, Lv 5-7) |  | hits |
| Pidove | Normal/Flying | 264 | wild | Windfall Row (grass, 17%, Lv 5-7) |  | hits |
| Pikipek | Normal/Flying | 265 | wild | The Ferrymen's Mile (grass, 13%, Lv 4-6) |  | hits |
| Pineco | Bug | 290 | wild | Windfall Row (Headbutt, 40%, Lv 5-8) |  |  |
| Piplup | Water | 314 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Poochyena | Dark | 220 | wild | Windfall Row (grass (night), 10%, Lv 5-7) |  |  |
| Popplio | Water | 320 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Quaxly | Water | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Rattata | Normal | 253 | wild | The Ferrymen's Mile (grass (night), 8%, Lv 3-5) |  |  |
| Rolycoly | Rock | 240 | wild | The Ferrymen's Mile (grass, 3%, Lv 4-6) |  |  |
| Rookidee | Flying | 245 | wild | The Ferrymen's Mile (grass, 8%, Lv 3-5) |  | hits |
| Rowlet | Grass/Flying | 320 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  | hits |
| Sandygast | Ghost/Ground | 320 | wild | Marram Down (grass, 2%, Lv 15-17) |  | immune |
| Scorbunny | Fire | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Shellos | Water | 325 | wild | Lacecliff Walk (grass, 6%, Lv 13-16) |  |  |
| Shinx | Electric | 263 | wild | Windfall Row (grass, 4%, Lv 5-7) |  |  |
| Silicobra | Ground | 315 | wild | Marram Down (grass, 3%, Lv 15-17) |  |  |
| Skwovet | Normal | 275 | wild | The Ferrymen's Mile (grass, 20%, Lv 3-5) |  |  |
| Smoliv | Grass/Normal | 260 | wild | Windfall Row (grass, 12%, Lv 5-8) |  |  |
| Snivy | Grass | 308 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Sobble | Water | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Spinarak | Bug/Poison | 250 | wild | The Ferrymen's Mile (grass (night), 4%, Lv 3-5) |  |  |
| Sprigatito | Grass | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Squawkabilly | Normal/Flying | 417 | wild | Windfall Row (Headbutt, 20%, Lv 6-8) |  | hits |
| Squirtle | Water | 314 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Tandemaus | Normal | 305 | wild | Marram Down (grass, 16%, Lv 14-17) |  |  |
| Tarountula | Bug | 210 | wild | The Ferrymen's Mile (grass (night), 15%, Lv 3-5) |  |  |
| Tentacool | Water/Poison | 335 | wild | Ferrow's Landing (Old Rod, 30%, Lv 11-15) |  |  |
| Tepig | Fire | 308 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Torchic | Fire | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Totodile | Water | 314 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Treecko | Grass | 310 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Turtwig | Grass | 318 | starter | Larch's Wayfarer Sanctuary (one of 27, Lv 5) |  |  |
| Volbeat | Bug | 430 | wild | Lacecliff Walk (grass (night), 10%, Lv 13-16) |  |  |
| Wiglett | Water | 245 | wild | Ferrow's Landing (Old Rod, 20%, Lv 10-15) |  |  |
| Wingull | Water/Flying | 270 | wild | Lacecliff Walk (grass, 15%, Lv 13-16) |  | hits |
| Wooloo | Normal | 270 | wild | The Ferrymen's Mile (grass, 13%, Lv 4-6) |  |  |
| Wurmple | Bug | 195 | static | The Glassed Orchard (one-off wild battle) |  |  |
| Yungoos | Normal | 253 | wild | The Ferrymen's Mile (grass, 9%, Lv 3-5) |  |  |
| Zigzagoon | Normal | 240 | wild | Windfall Row (grass, 12%, Lv 5-7) |  |  |
| Bayleef | Grass | 405 | evolution | from Chikorita | Lv 16 |  |
| Beautifly | Bug/Flying | 395 | evolution | from Silcoon | Lv 10 | hits |
| Braixen | Fire | 409 | evolution | from Fennekin | Lv 16 |  |
| Brionne | Water | 420 | evolution | from Popplio | Lv 17 |  |
| Carkol | Rock/Fire | 410 | evolution | from Rolycoly | Lv 18 |  |
| Cascoon | Bug | 205 | evolution | from Wurmple | Lv 7 |  |
| Charmeleon | Fire | 405 | evolution | from Charmander | Lv 16 |  |
| Combusken | Fire/Fighting | 405 | evolution | from Torchic | Lv 16 |  |
| Corvisquire | Flying | 365 | evolution | from Rookidee | Lv 18 | hits |
| Crocalor | Fire | 411 | evolution | from Fuecoco | Lv 16 |  |
| Croconaw | Water | 405 | evolution | from Totodile | Lv 18 |  |
| Dartrix | Grass/Flying | 420 | evolution | from Rowlet | Lv 17 | hits |
| Dewott | Water | 413 | evolution | from Oshawott | Lv 17 |  |
| Drizzile | Water | 420 | evolution | from Sobble | Lv 16 |  |
| Dustox | Bug/Poison | 385 | evolution | from Cascoon | Lv 10 |  |
| Eldegoss | Grass | 460 | evolution | from Gossifleur | Lv 20 |  |
| Floragato | Grass | 410 | evolution | from Sprigatito | Lv 16 |  |
| Frogadier | Water | 405 | evolution | from Froakie | Lv 16 |  |
| Glaceon | Ice | 525 | evolution | from Eevee | LocationFlag IceRock |  |
| Grotle | Grass | 405 | evolution | from Turtwig | Lv 18 |  |
| Grovyle | Grass | 405 | evolution | from Treecko | Lv 16 |  |
| Gumshoos | Normal | 418 | evolution | from Yungoos | Lv 20 |  |
| Herdier | Normal | 370 | evolution | from Lillipup | Lv 16 |  |
| Ivysaur | Grass/Poison | 405 | evolution | from Bulbasaur | Lv 16 |  |
| Kricketune (Velmoran) | Bug/Steel | 384 | evolution | from Kricketot (Velmoran) | Lv 10 |  |
| Lopunny | Normal | 480 | evolution | from Buneary | Happiness |  |
| Luxio | Electric | 363 | evolution | from Shinx | Lv 15 |  |
| Marshtomp | Water/Ground | 405 | evolution | from Mudkip | Lv 16 |  |
| Mightyena | Dark | 420 | evolution | from Poochyena | Lv 18 |  |
| Monferno | Fire/Fighting | 405 | evolution | from Chimchar | Lv 14 |  |
| Mothim | Bug/Flying | 424 | evolution | from Burmy | Lv 20 | hits |
| Nidorina | Poison | 365 | evolution | from Nidoran♀ | Lv 16 |  |
| Nidorino | Poison | 365 | evolution | from Nidoran♂ | Lv 16 |  |
| Noctowl | Normal/Flying | 452 | evolution | from Hoothoot | Lv 20 | hits |
| Oinkologne | Normal | 489 | evolution | from Lechonk | Lv 18 |  |
| Pidgeotto | Normal/Flying | 349 | evolution | from Pidgey | Lv 18 | hits |
| Pignite | Fire/Fighting | 418 | evolution | from Tepig | Lv 17 |  |
| Prinplup | Water | 405 | evolution | from Piplup | Lv 16 |  |
| Quaxwell | Water | 410 | evolution | from Quaxly | Lv 16 |  |
| Quilava | Fire | 405 | evolution | from Cyndaquil | Lv 14 |  |
| Quilladin | Grass | 405 | evolution | from Chespin | Lv 16 |  |
| Raboot | Fire | 420 | evolution | from Scorbunny | Lv 16 |  |
| Raticate | Normal | 413 | evolution | from Rattata | Lv 20 |  |
| Servine | Grass | 413 | evolution | from Snivy | Lv 17 |  |
| Silcoon | Bug | 205 | evolution | from Wurmple | Lv 7 |  |
| Skiploom | Grass/Flying | 340 | evolution | from Hoppip | Lv 18 | hits |
| Spidops | Bug | 404 | evolution | from Tarountula | Lv 15 |  |
| Steenee | Grass | 290 | evolution | from Bounsweet | Lv 18 |  |
| Thievul | Dark | 455 | evolution | from Nickit | Lv 18 |  |
| Thwackey | Grass | 420 | evolution | from Grookey | Lv 16 |  |
| Torracat | Fire | 420 | evolution | from Litten | Lv 17 |  |
| Trumbeak | Normal/Flying | 355 | evolution | from Pikipek | Lv 14 | hits |
| Wartortle | Water | 405 | evolution | from Squirtle | Lv 16 |  |
| Wormadam | Bug/Grass | 424 | evolution | from Burmy | Lv 20 |  |

## Stage 1 (Act I, 2 badges) — before Gym 3: Tamsin Loom (Bug), cap 35

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Applin | Grass/Dragon | 260 | wild | Windfall Row (grass, 4%, Lv 13-16, after Badge 1) |  |  |
| Aron | Steel/Rock | 330 | wild | Brinecut Mine B1F (cave, 4%, Lv 25-28) |  | hits |
| Audino | Normal | 445 | wild | The Ferrymen's Mile (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Azurill | Normal/Fairy | 190 | wild | The Dyers' Ford (grass, 12%, Lv 23-26) |  |  |
| Basculin | Water | 460 | wild | The Dyers' Ford (Old Rod, 35%, Lv 23-26) |  |  |
| Bidoof | Normal | 250 | wild | The Dyers' Ford (grass, 10%, Lv 23-26) |  |  |
| Binacle | Rock/Water | 306 | wild | The Grey Saltings (Rock Smash, 20%, Lv 25-29) |  | hits |
| Blipbug | Bug | 180 | wild | Gossamer Wood (grass, 8%, Lv 25-28) |  |  |
| Blitzle | Electric | 295 | wild | Thistledown Lea (grass, 4%, Lv 25-28) |  |  |
| Budew | Grass/Poison | 280 | wild | Gossamer Wood (grass, 4%, Lv 26-28) |  |  |
| Cacnea | Grass | 335 | wild | Marram Down (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Caterpie | Bug | 195 | wild | Gossamer Wood (grass, 12%, Lv 25-27) |  |  |
| Chinchou | Water/Electric | 330 | wild | Ferrow's Landing (Old Rod, 5%, Lv 13-16, after Badge 1) |  |  |
| Clamperl | Water | 345 | wild | Saltmere - Promenade & Market (Old Rod, 3%, Lv 13-16, after Badge 1) |  |  |
| Clobbopus | Fighting | 310 | event | The big tide-pool below Lacecliff Walk (after Badge 2 Dorian) (battle, Lv 25; quest EL_TIDE_POOL_FEUD) |  |  |
| Cottonee | Grass/Fairy | 280 | wild | The Dyers' Ford (grass, 14%, Lv 23-26) |  |  |
| Crabrawler | Fighting | 338 | wild | The Grey Saltings (grass, 12%, Lv 23-26) |  |  |
| Deerling | Normal/Grass | 335 | wild | Thistledown Lea (grass, 4%, Lv 17-20, after Badge 2) |  |  |
| Diglett | Ground | 265 | wild | Brinecut Mine 1F (cave, 4%, Lv 23-26) |  |  |
| Doduo | Normal/Flying | 310 | wild | Thistledown Lea (grass, 12%, Lv 24-27) |  | hits |
| Drilbur | Ground | 328 | wild | Brinecut Mine 1F (cave, 4%, Lv 17-20, after Badge 2) |  |  |
| Ducklett | Water/Flying | 305 | wild | The Dyers' Ford (grass, 8%, Lv 23-26) |  | hits |
| Duskull | Ghost | 295 | wild | Thistledown Manor (cave, 15%, Lv 24-27) |  |  |
| Farfetch'd | Normal/Flying | 377 | wild | The Ferrymen's Mile (grass, 4%, Lv 17-20, after Badge 2) |  | hits |
| Finizen | Water | 315 | wild | Saltmere - Promenade & Market (Old Rod, 3%, Lv 17-20, after Badge 2) |  |  |
| Flabébé | Fairy | 303 | wild | The Dyers' Ford (grass, 18%, Lv 23-26) |  |  |
| Foongus | Grass/Poison | 294 | wild | Gossamer Wood (grass (night), 10%, Lv 26-28) |  |  |
| Gastly | Ghost/Poison | 310 | wild | Thistledown Manor (cave, 12%, Lv 23-26) |  |  |
| Geodude | Rock/Ground | 300 | wild | Brinecut Mine 1F (Rock Smash, 5%, Lv 25-29) |  | hits |
| Goldeen (Velmoran) | Water/Ice | 320 | wild | The Dyers' Ford (Old Rod, 50%, Lv 23-26) |  |  |
| Greavard | Ghost | 290 | wild | Thistledown Manor (cave, 18%, Lv 23-26) |  |  |
| Grubbin | Bug | 300 | wild | Gossamer Wood (grass, 4%, Lv 26-28) |  |  |
| Helioptile | Electric/Normal | 289 | wild | Marram Down (grass, 3%, Lv 13-16, after Badge 1) |  |  |
| Joltik | Bug/Electric | 319 | wild | Gossamer Wood (grass, 4%, Lv 17-20, after Badge 2) |  |  |
| Karrablast | Bug | 315 | wild | Gossamer Wood (Headbutt, 15%, Lv 26-28) |  |  |
| Klawf | Rock | 450 | wild | Brinecut Mine 1F (Rock Smash, 6%, Lv 27-29) |  | hits |
| Litwick | Ghost/Fire | 275 | wild | Thistledown Manor (cave, 3%, Lv 17-20, after Badge 2) |  | hits |
| Luvdisc | Water | 330 | wild | Ferrow's Landing (Old Rod, 3%, Lv 17-20, after Badge 2) |  |  |
| Machop | Fighting | 305 | wild | Brinecut Mine 1F (cave, 13%, Lv 24-27) |  |  |
| Mankey | Fighting | 305 | wild | Thistledown Lea (grass, 8%, Lv 25-28) |  |  |
| Mareep | Electric | 280 | wild | The Dyers' Ford (grass, 4%, Lv 23-26) |  |  |
| Mawile | Steel/Fairy | 380 | wild | Brinecut Mine B1F (cave, 14%, Lv 26-28) |  |  |
| Meditite | Fighting/Psychic | 280 | wild | Brinecut Mine 1F (cave, 8%, Lv 24-27) |  |  |
| Misdreavus | Ghost | 435 | wild | Thistledown Manor (cave, 8%, Lv 24-27) |  |  |
| Morelull | Grass/Fairy | 285 | wild | Gossamer Wood (grass (night), 10%, Lv 26-28) |  |  |
| Munchlax | Normal | 390 | wild | The Ferrymen's Mile (grass, 3%, Lv 13-16, after Badge 1) |  |  |
| Murkrow (Velmoran) | Steel/Dark | 405 | wild | The Ferrymen's Mile (grass (night), 3%, Lv 17-20, after Badge 2) |  |  |
| Nosepass | Rock | 375 | wild | Brinecut Mine B1F (cave, 3%, Lv 17-20, after Badge 2) |  | hits |
| Onix | Rock/Ground | 385 | wild | Brinecut Mine B1F (cave, 3%, Lv 17-20, after Badge 2) |  | hits |
| Pancham | Fighting | 348 | wild | Thistledown Lea (grass, 6%, Lv 25-28) |  |  |
| Patrat | Normal | 255 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Petilil | Grass | 280 | wild | Gossamer Wood (grass, 8%, Lv 26-28) |  |  |
| Phantump | Ghost/Grass | 309 | wild | Gossamer Wood (grass (night), 5%, Lv 27-28) |  |  |
| Pinsir | Bug | 500 | wild | Gossamer Wood (Headbutt, 3%, Lv 27-28) |  |  |
| Poliwag | Water | 300 | wild | The Dyers' Ford (Old Rod, 15%, Lv 23-26) |  |  |
| Ponyta | Fire | 410 | wild | Thistledown Lea (grass, 4%, Lv 25-28) |  | hits |
| Ponyta (form 1) | Psychic | 410 | event | The Glassed Orchard, after Badge 1 (battle, Lv 15; quest EL_GLASS_FOAL) |  |  |
| Purrloin | Dark | 281 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Pyukumuku | Water | 410 | wild | Lacecliff Walk (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Ralts | Psychic/Fairy | 198 | event | End of the Saltmere breakwater, at night (gift, Lv 13; quest EL_SOUND_OF_SALTMERE) |  |  |
| Remoraid | Water | 300 | wild | The Grey Saltings (Old Rod, 50%, Lv 23-27) |  |  |
| Roggenrola | Rock | 280 | wild | Brinecut Mine 1F (cave, 4%, Lv 23-27) |  | hits |
| Scatterbug | Bug | 200 | wild | Gossamer Wood (grass, 10%, Lv 25-27) |  |  |
| Seedot | Grass | 220 | wild | Gossamer Wood (grass, 5%, Lv 26-28) |  |  |
| Sentret | Normal | 215 | wild | The Dyers' Ford (grass, 10%, Lv 23-26) |  |  |
| Sewaddle | Bug/Grass | 310 | wild | Gossamer Wood (grass, 8%, Lv 26-28) |  |  |
| Shelmet | Bug | 305 | wild | Gossamer Wood (Headbutt, 15%, Lv 26-28) |  |  |
| Shroomish | Grass | 295 | wild | Gossamer Wood (grass, 8%, Lv 26-28) |  |  |
| Shuppet | Ghost | 295 | wild | Thistledown Manor (cave, 20%, Lv 23-26) |  |  |
| Sinistea | Ghost | 308 | wild | Thistledown Manor (cave, 12%, Lv 24-27) |  |  |
| Sizzlipede | Fire/Bug | 305 | wild | Gossamer Wood (grass, 3%, Lv 26-28) |  | hits |
| Skiddo | Grass | 350 | wild | The Dyers' Ford (grass, 8%, Lv 23-26) |  |  |
| Snom | Ice/Bug | 185 | event | Gossamer Wood (gift, Lv 26; quest None) |  |  |
| Snubbull | Fairy | 300 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Spearow | Normal/Flying | 262 | wild | Thistledown Lea (grass, 10%, Lv 24-27) |  | hits |
| Stunky | Poison/Dark | 329 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Sunkern | Grass | 180 | wild | Thistledown Lea (grass, 12%, Lv 24-27) |  |  |
| Surskit | Bug/Water | 269 | wild | The Dyers' Ford (grass, 8%, Lv 23-26) |  |  |
| Teddiursa | Normal | 330 | wild | The Ferrymen's Mile (grass, 4%, Lv 13-16, after Badge 1) |  |  |
| Timburr | Fighting | 305 | wild | Brinecut Mine 1F (cave, 13%, Lv 24-27) |  |  |
| Tinkatink | Fairy/Steel | 297 | wild | Brinecut Mine B1F (cave, 3%, Lv 17-20, after Badge 2) |  |  |
| Tympole | Water | 294 | wild | Thistledown Lea (Old Rod, 5%, Lv 24-27) |  |  |
| Varoom | Steel/Poison | 300 | wild | Brinecut Mine 1F (cave, 8%, Lv 24-27) |  |  |
| Venipede | Bug/Poison | 260 | wild | Gossamer Wood (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Venonat | Bug/Poison | 305 | wild | Gossamer Wood (grass (night), 15%, Lv 26-28) |  |  |
| Weedle | Bug/Poison | 195 | wild | Gossamer Wood (grass, 12%, Lv 25-27) |  |  |
| Whismur | Normal | 240 | wild | Brinecut Mine 1F (cave, 15%, Lv 23-26) |  |  |
| Woobat | Psychic/Flying | 323 | wild | Brinecut Mine 1F (cave, 13%, Lv 23-26) |  | hits |
| Wooper | Water/Ground | 210 | wild | The Dyers' Ford (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Zorua | Dark | 330 | wild | The Ferrymen's Mile (grass (night), 4%, Lv 13-16, after Badge 1) |  |  |
| Zubat | Poison/Flying | 245 | wild | Brinecut Mine 1F (cave, 18%, Lv 23-26) |  | hits |
| Ampharos | Electric | 510 | evolution | from Flaaffy | Lv 30 |  |
| Arboliva | Grass/Normal | 510 | evolution | from Dolliv | Lv 35 |  |
| Ariados | Bug/Poison | 400 | evolution | from Spinarak | Lv 22 |  |
| Beedrill | Bug/Poison | 395 | evolution | from Kakuna | Lv 10 |  |
| Bibarel | Normal/Water | 410 | evolution | from Bidoof | Lv 15 |  |
| Boldore | Rock | 390 | evolution | from Roggenrola | Lv 25 | hits |
| Butterfree | Bug/Flying | 395 | evolution | from Metapod | Lv 10 | hits |
| Cacturne | Grass/Dark | 475 | evolution | from Cacnea | Lv 32 |  |
| Centiskorch | Fire/Bug | 525 | evolution | from Sizzlipede | Lv 28 | hits |
| Charjabug | Bug/Electric | 400 | evolution | from Grubbin | Lv 20 |  |
| Cherrim | Grass | 450 | evolution | from Cherubi | Lv 25 |  |
| Cinderace | Fire | 530 | evolution | from Raboot | Lv 35 | hits |
| Coalossal | Rock/Fire | 510 | evolution | from Carkol | Lv 34 | hits |
| Crabominable | Fighting/Ice | 478 | evolution | from Crabrawler | LocationFlag IceRock |  |
| Dachsbun | Fairy | 477 | evolution | from Fidough | Lv 26 |  |
| Decidueye | Grass/Ghost | 530 | evolution | from Dartrix | Lv 34 |  |
| Dodrio | Normal/Flying | 470 | evolution | from Doduo | Lv 31 | hits |
| Dolliv | Grass/Normal | 354 | evolution | from Smoliv | Lv 25 |  |
| Dottler | Bug/Psychic | 335 | evolution | from Blipbug | Lv 10 |  |
| Dubwool | Normal | 490 | evolution | from Wooloo | Lv 24 |  |
| Fearow | Normal/Flying | 442 | evolution | from Spearow | Lv 20 | hits |
| Feraligatr | Water | 530 | evolution | from Croconaw | Lv 30 |  |
| Flaaffy | Electric | 365 | evolution | from Mareep | Lv 15 |  |
| Floette | Fairy | 371 | evolution | from Flabébé | Lv 19 |  |
| Frosmoth | Ice/Bug | 475 | evolution | from Snom | HappinessNight |  |
| Furret | Normal | 415 | evolution | from Sentret | Lv 15 |  |
| Gloom | Grass/Poison | 395 | evolution | from Oddish | Lv 21 |  |
| Gogoat | Grass | 531 | evolution | from Skiddo | Lv 32 |  |
| Grapploct | Fighting | 480 | evolution | from Clobbopus | HasMove TAUNT |  |
| Graveler | Rock/Ground | 390 | evolution | from Geodude | Lv 25 | hits |
| Greedent | Normal | 460 | evolution | from Skwovet | Lv 24 |  |
| Gurdurr | Fighting | 405 | evolution | from Timburr | Lv 25 |  |
| Haunter | Ghost/Poison | 405 | evolution | from Gastly | Lv 25 |  |
| Incineroar | Fire/Dark | 530 | evolution | from Torracat | Lv 34 | hits |
| Inteleon | Water | 530 | evolution | from Drizzile | Lv 35 |  |
| Jumpluff | Grass/Flying | 460 | evolution | from Skiploom | Lv 27 | hits |
| Kakuna | Bug/Poison | 205 | evolution | from Weedle | Lv 7 |  |
| Kingler | Water | 475 | evolution | from Krabby | Lv 28 |  |
| Kirlia | Psychic/Fairy | 278 | evolution | from Ralts | Lv 20 |  |
| Lairon | Steel/Rock | 430 | evolution | from Aron | Lv 32 | hits |
| Leavanny | Bug/Grass | 500 | evolution | from Swadloon | Happiness |  |
| Liepard | Dark | 446 | evolution | from Purrloin | Lv 20 |  |
| Loudred | Normal | 360 | evolution | from Whismur | Lv 20 |  |
| Lumineon | Water | 460 | evolution | from Finneon | Lv 31 |  |
| Luxray | Electric | 523 | evolution | from Luxio | Lv 30 |  |
| Machoke | Fighting | 405 | evolution | from Machop | Lv 28 |  |
| Marill | Water/Fairy | 250 | evolution | from Azurill | Happiness |  |
| Masquerain | Bug/Flying | 454 | evolution | from Surskit | Lv 22 | hits |
| Meganium | Grass | 525 | evolution | from Bayleef | Lv 32 |  |
| Metapod | Bug | 205 | evolution | from Caterpie | Lv 7 |  |
| Naclstack | Rock | 355 | evolution | from Nacli | Lv 24 | hits |
| Nuzleaf | Grass/Dark | 340 | evolution | from Seedot | Lv 14 |  |
| Octillery | Water | 480 | evolution | from Remoraid | Lv 25 |  |
| Orbeetle | Bug/Psychic | 505 | evolution | from Dottler | Lv 30 |  |
| Palpitoad | Water/Ground | 384 | evolution | from Tympole | Lv 25 |  |
| Persian | Normal | 440 | evolution | from Meowth | Lv 28 |  |
| Poliwhirl | Water | 385 | evolution | from Poliwag | Lv 25 |  |
| Primarina | Water/Fairy | 530 | evolution | from Brionne | Lv 34 |  |
| Probopass | Rock/Steel | 525 | evolution | from Nosepass | LocationFlag Magnetic | hits |
| Pyroar | Fire/Normal | 507 | evolution | from Litleo | Lv 35 | hits |
| Rillaboom | Grass | 530 | evolution | from Thwackey | Lv 35 |  |
| Roselia | Grass/Poison | 400 | evolution | from Budew | HappinessDay |  |
| Sawsbuck | Normal/Grass | 475 | evolution | from Deerling | Lv 34 |  |
| Seadra | Water | 440 | evolution | from Horsea | Lv 32 |  |
| Seaking (Velmoran) | Water/Ice | 450 | evolution | from Goldeen (Velmoran) | Lv 33 |  |
| Shiinotic | Grass/Fairy | 405 | evolution | from Morelull | Lv 24 |  |
| Skuntank | Poison/Dark | 479 | evolution | from Stunky | Lv 34 |  |
| Spewpa | Bug | 213 | evolution | from Scatterbug | Lv 9 |  |
| Stoutland | Normal | 500 | evolution | from Herdier | Lv 32 |  |
| Swadloon | Bug/Grass | 380 | evolution | from Sewaddle | Lv 20 |  |
| Swanna | Water/Flying | 473 | evolution | from Ducklett | Lv 35 | hits |
| Swoobat | Psychic/Flying | 425 | evolution | from Woobat | Happiness | hits |
| Tinkatuff | Fairy/Steel | 380 | evolution | from Tinkatink | Lv 24 |  |
| Torterra | Grass/Ground | 525 | evolution | from Grotle | Lv 32 |  |
| Toucannon | Normal/Flying | 485 | evolution | from Trumbeak | Lv 28 | hits |
| Tranquill | Normal/Flying | 358 | evolution | from Pidove | Lv 21 | hits |
| Unfezant | Normal/Flying | 488 | evolution | from Tranquill | Lv 32 | hits |
| Venusaur | Grass/Poison | 525 | evolution | from Ivysaur | Lv 32 |  |
| Vespiquen | Bug/Flying | 474 | evolution | from Combee | Lv 21 | hits |
| Vivillon | Bug/Flying | 411 | evolution | from Spewpa | Lv 12 | hits |
| Watchog | Normal | 420 | evolution | from Patrat | Lv 20 |  |
| Whirlipede | Bug/Poison | 360 | evolution | from Venipede | Lv 22 |  |
| Wugtrio | Water | 425 | evolution | from Wiglett | Lv 26 |  |
| Zebstrika | Electric | 497 | evolution | from Blitzle | Lv 27 |  |

## Stage 2 (Act I, 3 badges) — before Gym 4: Marisol Reyes (Water), cap 40

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Bergmite | Ice | 304 | wild | Frostwick Pass (grass, 10%, Lv 28-32) |  |  |
| Bombirdier | Flying/Dark | 485 | event | The egg ledges of the Gullcry Cliffs (boss, Lv 24; quest IS_EGG_THIEF) |  |  |
| Bronzor (Velmoran) | Ghost/Psychic | 300 | wild | Brinecut Mine 1F (cave, 3%, Lv 21-24, after Badge 3) |  |  |
| Castform | Normal | 420 | wild | The Rehearsal (grass, 7%, Lv 31-33) |  |  |
| Cetoddle | Ice | 334 | wild | Frostflat Causeway (grass, 8%, Lv 27-30) |  |  |
| Charcadet | Fire | 255 | event | Ferrow Lighthouse lamp room (Hesper keeps it by the lamp until you hold two badges) (gift, Lv 18; quest ZE_FORM_7B) |  |  |
| Chatot | Normal/Flying | 411 | wild | Gullcry Cliffs (grass, 6%, Lv 29-32) |  |  |
| Clauncher | Water | 330 | wild | Gullcry Caves 1F (cave, 3%, Lv 21-24, after Badge 3) |  |  |
| Corsola | Water/Rock | 410 | wild | Gullcry Caves 1F (cave, 8%, Lv 28-32) |  |  |
| Cramorant | Flying/Water | 475 | wild | Gullcry Cliffs (grass, 8%, Lv 29-32) |  |  |
| Cubchoo | Ice | 305 | wild | Frostwick Pass (grass, 14%, Lv 28-32) |  |  |
| Delibird | Ice/Flying | 330 | wild | Frostwick Pass (grass, 10%, Lv 28-32) |  |  |
| Dewpider | Water/Bug | 269 | wild | Cocoonfall Hollow (grass, 15%, Lv 29-32) |  |  |
| Ditto | Normal | 288 | wild | The Rehearsal (grass, 15%, Lv 30-33) |  |  |
| Dunsparce | Normal | 415 | wild | Frostflat Causeway (grass, 8%, Lv 27-30) |  |  |
| Eiscue | Ice | 470 | wild | Rimewood Glade (grass, 5%, Lv 30-32) |  |  |
| Emolga | Electric/Flying | 428 | wild | Rimewood Glade (grass (night), 5%, Lv 29-31) |  | hits |
| Flamigo | Flying/Fighting | 500 | wild | Gullcry Cliffs (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Fomantis | Grass | 250 | wild | Gossamer Deepwood (grass, 3%, Lv 21-24, after Badge 3) |  | hits |
| Furfrou | Normal | 472 | wild | The Rehearsal (grass, 8%, Lv 31-33) |  |  |
| Girafarig | Normal/Psychic | 455 | wild | The Rehearsal (grass, 6%, Lv 31-33) |  |  |
| Glameow | Normal | 310 | wild | Frostflat Causeway (grass, 14%, Lv 27-30) |  |  |
| Glimmet | Rock/Poison | 350 | wild | Brinecut Mine 1F (cave, 3%, Lv 21-24, after Badge 3) |  |  |
| Honedge | Steel/Ghost | 325 | wild | Thistledown Manor (cave, 3%, Lv 21-24, after Badge 3) |  |  |
| Impidimp | Dark/Fairy | 265 | wild | The Rehearsal (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Larvesta | Bug/Fire | 360 | wild | Cocoonfall Hollow (grass, 2%, Lv 31-32) |  |  |
| Ledyba (Velmoran) | Bug/Fighting | 265 | wild | Gossamer Deepwood (grass, 13%, Lv 29-31) |  |  |
| Lotad | Water/Grass | 220 | wild | The Dyers' Ford (grass, 3%, Lv 21-24, after Badge 3) |  | hits |
| Magikarp | Water | 200 | wild | Frostwick (Old Rod, 50%, Lv 27-32) |  |  |
| Maractus | Grass | 461 | wild | Marram Down (grass, 3%, Lv 21-24, after Badge 3) |  | hits |
| Milcery | Fairy | 270 | wild | Rimewood Glade (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Mime Jr. | Psychic/Fairy | 310 | wild | The Rehearsal (grass, 11%, Lv 30-33) |  |  |
| Nincada | Bug/Ground | 266 | wild | Gossamer Deepwood (grass, 4%, Lv 29-31) |  |  |
| Oricorio | Fire/Flying | 476 | wild | Gullcry Cliffs (grass, 8%, Lv 29-32) |  |  |
| Paras | Bug/Grass | 285 | wild | Gossamer Deepwood (grass, 13%, Lv 29-31) |  | hits |
| Pawmi | Electric | 240 | wild | Windfall Row (grass, 3%, Lv 21-24, after Badge 3) |  | hits |
| Porygon | Normal | 395 | wild | The Rehearsal (grass, 8%, Lv 31-33) |  |  |
| Rellor | Bug | 270 | wild | Gossamer Deepwood (grass, 11%, Lv 29-31) |  |  |
| Seel | Water | 325 | wild | Gullcry Caves 1F (cave, 10%, Lv 28-32) |  |  |
| Skitty | Normal | 260 | wild | Frostflat Causeway (grass, 9%, Lv 27-30) |  |  |
| Skorupi | Poison/Bug | 330 | wild | Cocoonfall Hollow (grass, 12%, Lv 29-32) |  |  |
| Slowpoke | Water/Psychic | 315 | wild | Gullcry Caves 1F (cave, 9%, Lv 28-32) |  |  |
| Smoochum | Ice/Psychic | 305 | wild | Frostwick Pass (grass (night), 14%, Lv 28-32) |  |  |
| Snorunt | Ice | 300 | wild | Frostwick Pass (grass, 16%, Lv 28-31) |  |  |
| Spheal | Ice/Water | 290 | wild | Frostflat Causeway (grass, 11%, Lv 27-30) |  |  |
| Spinda | Normal | 360 | wild | Frostflat Causeway (grass, 9%, Lv 27-30) |  |  |
| Spritzee | Fairy | 341 | wild | Rimewood Glade (grass, 9%, Lv 29-32) |  |  |
| Stantler | Normal | 465 | wild | Frostwick Pass (grass, 6%, Lv 30-32) |  |  |
| Sudowoodo | Rock | 410 | event | Hale orchard, Windfall Row (the scarecrow's rematch, after Badge 2) (battle, Lv 20; quest EL_SCARECROW) |  |  |
| Swablu | Normal/Flying | 310 | wild | Spinners' Rise (grass, 10%, Lv 27-30) |  |  |
| Swinub | Ice/Ground | 250 | wild | Spinners' Rise (grass, 4%, Lv 28-30) |  |  |
| Taillow | Normal/Flying | 270 | wild | Gullcry Cliffs (grass, 8%, Lv 28-31) |  |  |
| Tangela | Grass | 435 | wild | Gossamer Deepwood (grass, 3%, Lv 21-24, after Badge 3) |  | hits |
| Tauros | Normal | 490 | wild | Spinners' Rise (grass, 5%, Lv 29-31) |  |  |
| Toedscool | Ground/Grass | 335 | wild | Windfall Row (grass, 4%, Lv 21-24, after Badge 3) |  | hits |
| Vanillite | Ice | 305 | wild | Frostwick Pass (grass, 10%, Lv 28-32) |  |  |
| Wailmer | Water | 400 | event | Ebbmouth Harbour (gift, Lv 32; quest None) |  |  |
| Wattrel | Electric/Flying | 280 | wild | Gullcry Cliffs (grass, 3%, Lv 21-24, after Badge 3) |  | hits |
| Wimpod | Bug/Water | 230 | wild | Gullcry Caves 1F (cave, 10%, Lv 28-32) |  |  |
| Wishiwashi | Water | 175 | wild | Gullcry Cliffs (Old Rod, 20%, Lv 28-32) |  |  |
| Yanma | Bug/Flying | 390 | wild | Gossamer Deepwood (grass, 13%, Lv 29-31) |  |  |
| Avalugg | Ice | 514 | evolution | from Bergmite | Lv 37 |  |
| Banette | Ghost | 455 | evolution | from Shuppet | Lv 37 |  |
| Beartic | Ice | 505 | evolution | from Cubchoo | Lv 37 |  |
| Blastoise | Water | 530 | evolution | from Wartortle | Lv 36 |  |
| Blaziken | Fire/Fighting | 530 | evolution | from Combusken | Lv 36 |  |
| Bronzong (Velmoran) | Ghost/Psychic | 500 | evolution | from Bronzor (Velmoran) | Lv 33 |  |
| Charizard | Fire/Flying | 534 | evolution | from Charmeleon | Lv 36 |  |
| Chesnaught | Grass/Fighting | 530 | evolution | from Quilladin | Lv 36 | hits |
| Delcatty | Normal | 400 | evolution | from Skitty | Moonstone |  |
| Delphox | Fire/Psychic | 534 | evolution | from Braixen | Lv 36 |  |
| Dewgong | Water/Ice | 475 | evolution | from Seel | Lv 34 |  |
| Emboar | Fire/Fighting | 528 | evolution | from Pignite | Lv 36 |  |
| Empoleon | Water/Steel | 530 | evolution | from Prinplup | Lv 36 |  |
| Greninja | Water/Dark | 530 | evolution | from Frogadier | Lv 36 |  |
| Infernape | Fire/Fighting | 534 | evolution | from Monferno | Lv 36 |  |
| Kilowattrel | Electric/Flying | 490 | evolution | from Wattrel | Lv 25 | hits |
| Ledian (Velmoran) | Bug/Fighting | 390 | evolution | from Ledyba (Velmoran) | Lv 18 |  |
| Lombre | Water/Grass | 340 | evolution | from Lotad | Lv 14 | hits |
| Lurantis | Grass | 480 | evolution | from Fomantis | Lv 34 | hits |
| Meowscarada | Grass/Dark | 530 | evolution | from Floragato | Lv 36 | hits |
| Morgrem | Dark/Fairy | 370 | evolution | from Impidimp | Lv 32 |  |
| Mr. Mime | Psychic/Fairy | 460 | evolution | from Mime Jr. | HasMove MIMIC |  |
| Parasect | Bug/Grass | 405 | evolution | from Paras | Lv 24 | hits |
| Pawmo | Electric/Fighting | 350 | evolution | from Pawmi | Lv 18 | hits |
| Pidgeot | Normal/Flying | 479 | evolution | from Pidgeotto | Lv 36 |  |
| Piloswine | Ice/Ground | 450 | evolution | from Swinub | Lv 33 |  |
| Purugly | Normal | 452 | evolution | from Glameow | Lv 38 |  |
| Quaquaval | Water/Fighting | 530 | evolution | from Quaxwell | Lv 36 |  |
| Rapidash | Fire | 500 | evolution | from Ponyta | Lv 40 |  |
| Rapidash (form 1) | Psychic/Fairy | 500 | evolution | from Ponyta (form 1) | Lv 40 |  |
| Samurott | Water | 528 | evolution | from Dewott | Lv 36 |  |
| Sandaconda | Ground | 510 | evolution | from Silicobra | Lv 36 |  |
| Sceptile | Grass | 530 | evolution | from Grovyle | Lv 36 | hits |
| Sealeo | Ice/Water | 410 | evolution | from Spheal | Lv 32 |  |
| Serperior | Grass | 528 | evolution | from Servine | Lv 36 | hits |
| Shedinja | Bug/Ghost | 236 | evolution | from Nincada | Lv 20 |  |
| Skeledirge | Fire/Ghost | 530 | evolution | from Crocalor | Lv 36 |  |
| Swampert | Water/Ground | 535 | evolution | from Marshtomp | Lv 36 |  |
| Toedscruel | Ground/Grass | 515 | evolution | from Toedscool | Lv 30 | hits |
| Typhlosion | Fire | 534 | evolution | from Quilava | Lv 36 |  |
| Vanillish | Ice | 395 | evolution | from Vanillite | Lv 35 |  |
| Wailord | Water | 500 | evolution | from Wailmer | Lv 40 |  |

## Stage 3 (Act I, 4 badges) — before Gym 5: Rook Calder (Electric), cap 44

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Arrokuda | Water | 280 | wild | Ferrow's Landing (Good Rod, 25%, Lv 19) |  |  |
| Barboach | Water/Ground | 288 | wild | The Dyers' Ford (Good Rod, 5%, Lv 29) |  | hits+immune |
| Bramblin | Grass/Ghost | 275 | wild | Gossamer Wood (grass, 3%, Lv 25-28, after Badge 4) |  |  |
| Carvanha | Water/Dark | 305 | wild | Saltmere - Promenade & Market (Good Rod, 25%, Lv 19) |  |  |
| Chewtle | Water | 284 | wild | Ferrow's Landing (Good Rod, 25%, Lv 19) |  |  |
| Corsola (form 1) | Ghost | 410 | event | Ebb Hollow, over the last boundary stone by the eel-weir (Bleed) (battle, Lv 24; quest IS_EBB_HOLLOW) |  |  |
| Cufant | Steel | 330 | wild | Sluiceworks Turbine Hall (cave, 12%, Lv 36-39) |  |  |
| Dhelmise | Ghost/Grass | 517 | wild | Saltmere - Promenade & Market (Good Rod, 2%, Lv 25-28, after Badge 4) |  |  |
| Drampa | Normal/Dragon | 485 | wild | Gullcry Cliffs (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Drifloon (Velmoran) | Electric/Flying | 348 | wild | Thistledown Manor (cave, 2%, Lv 25-28, after Badge 4) |  |  |
| Elekid | Electric | 360 | wild | Sluiceworks Turbine Hall (cave, 6%, Lv 36-39) |  |  |
| Feebas | Water | 200 | wild | Ebb Hollow (grass, 5%, Lv 36-39) |  |  |
| Frillish | Water/Ghost | 335 | wild | Ebb Hollow (grass, 12%, Lv 36-39) |  |  |
| Grimer | Poison | 325 | wild | Voltaic Sluiceworks (cave, 9%, Lv 34-38) |  |  |
| Hatenna | Psychic | 265 | wild | Rimewood Glade (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Klink | Steel | 300 | wild | The Arc-Lamp Mile (grass, 10%, Lv 35-38) |  |  |
| Koffing | Poison | 340 | wild | Voltaic Sluiceworks (cave, 9%, Lv 34-38) |  |  |
| Magnemite | Electric/Steel | 325 | wild | The Arc-Lamp Mile (grass, 10%, Lv 35-38) |  |  |
| Mantyke | Water/Flying | 345 | wild | Saltmere - Promenade & Market (Good Rod, 3%, Lv 21-24, after Badge 3) |  |  |
| Mareanie | Poison/Water | 305 | wild | The Grey Saltings (grass, 3%, Lv 25-28, after Badge 4) |  |  |
| Orthworm | Steel | 480 | wild | Sluiceworks Turbine Hall (cave, 12%, Lv 36-39) |  |  |
| Relicanth | Water/Rock | 485 | wild | Gullcry Caves 1F (cave, 2%, Lv 25-28, after Badge 4) |  |  |
| Riolu | Fighting | 285 | wild | Thistledown Lea (grass, 1%, Lv 25-28, after Badge 4) |  |  |
| Shellder | Water | 305 | wild | Lacecliff Walk (Good Rod, 15%, Lv 19) |  |  |
| Skrelp | Poison/Water | 320 | wild | The Grey Saltings (Good Rod, 15%, Lv 29) |  |  |
| Staryu | Water | 340 | wild | Ferrow's Landing (Good Rod, 5%, Lv 19) |  |  |
| Stonjourner | Rock | 470 | wild | Brinecut Mine 1F (cave, 2%, Lv 25-28, after Badge 4) |  |  |
| Stufful | Normal/Fighting | 340 | wild | The Ferrymen's Mile (grass, 3%, Lv 25-28, after Badge 4) |  |  |
| Stunfisk | Ground/Electric | 471 | wild | The Reedholms (Good Rod, 5%, Lv 34-39) |  | hits+immune |
| Tadbulb | Electric | 272 | wild | Voltaic Sluiceworks (cave, 12%, Lv 34-38) |  |  |
| Togepi | Fairy | 245 | wild | The Ferrymen's Mile (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Toxel | Electric/Poison | 242 | wild | Voltaic Sluiceworks (cave, 9%, Lv 34-38) |  |  |
| Tropius (Velmoran) | Grass/Fairy | 460 | wild | Marram Down (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Trubbish | Poison | 329 | wild | Voltaic Sluiceworks (cave, 9%, Lv 34-38) |  |  |
| Tynamo | Electric | 275 | wild | Voltaic Sluiceworks (Old Rod, 30%, Lv 33-38) |  |  |
| Veluza | Water/Psychic | 478 | wild | Frostwick (Good Rod, 2%, Lv 25-28, after Badge 4) |  |  |
| Voltorb | Electric | 330 | wild | The Arc-Lamp Mile (grass (night), 20%, Lv 34-37) |  |  |
| Yamper | Electric | 270 | wild | The Arc-Lamp Mile (grass, 20%, Lv 34-37) |  |  |
| Bellibolt | Electric | 495 | evolution | from Tadbulb | Thunderstone |  |
| Boltund | Electric | 490 | evolution | from Yamper | Lv 25 |  |
| Copperajah | Steel | 500 | evolution | from Cufant | Lv 34 |  |
| Cursola | Ghost | 510 | evolution | from Corsola (form 1) | Lv 38 |  |
| Drifblim (Velmoran) | Electric/Flying | 498 | evolution | from Drifloon (Velmoran) | Lv 28 |  |
| Eelektrik | Electric | 405 | evolution | from Tynamo | Lv 39 |  |
| Electabuzz | Electric | 490 | evolution | from Elekid | Lv 30 |  |
| Electrode | Electric | 490 | evolution | from Voltorb | Lv 30 |  |
| Garbodor | Poison | 474 | evolution | from Trubbish | Lv 36 |  |
| Glalie | Ice | 480 | evolution | from Snorunt | Lv 42 |  |
| Hattrem | Psychic | 370 | evolution | from Hatenna | Lv 32 |  |
| Klang | Steel | 440 | evolution | from Klink | Lv 38 |  |
| Lampent | Ghost/Fire | 370 | evolution | from Litwick | Lv 41 |  |
| Muk | Poison | 500 | evolution | from Grimer | Lv 38 |  |
| Palossand | Ghost/Ground | 480 | evolution | from Sandygast | Lv 42 | hits+immune |
| Walrein | Ice/Water | 530 | evolution | from Sealeo | Lv 44 |  |
| Whiscash | Water/Ground | 468 | evolution | from Barboach | Lv 30 | hits+immune |

## Stage 4 (Act II, 5 badges) — before Gym 6: Sahar Ostrand (Ground), cap 48

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Baltoy (Velmoran) | Rock/Ghost | 300 | wild | The Rib Road (grass, 10%, Lv 38-42) |  |  |
| Bouffalant | Normal | 490 | wild | Thistledown Lea (grass, 3%, Lv 42-45, after Badge 5) |  |  |
| Cryogonal | Ice | 515 | wild | Cocoonfall Hollow (grass, 3%, Lv 42-45, after Badge 5) |  | hits |
| Electrike | Electric | 295 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  |  |
| Ferroseed | Grass/Steel | 305 | wild | Voltaic Sluiceworks (cave, 5%, Lv 42-45, after Badge 5) |  | hits |
| Golbat | Poison/Flying | 455 | wild | Static Tunnels Depths (cave, 20%, Lv 39-42) |  | immune |
| Golett | Ground/Ghost | 303 | wild | Static Tunnels (cave, 9%, Lv 37-41) |  |  |
| Heatmor | Fire | 484 | wild | The Rib Road (grass, 4%, Lv 39-42) |  |  |
| Hippopotas | Ground | 330 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  |  |
| Phanpy | Ground | 330 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  |  |
| Pichu | Electric | 205 | event | Dex's shrine in the Shattered Lowlight (gift, Lv 25; quest ZE_LOWLIGHT_LAMPS) |  |  |
| Pikachu | Electric | 320 | wild | The Lowlight (Shattered) (grass, 9%, Lv 39-43) |  |  |
| Rockruff | Rock | 280 | wild | The Rib Road (grass, 6%, Lv 38-42) |  |  |
| Rufflet | Normal/Flying | 350 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  | immune |
| Sandile | Ground/Dark | 292 | wild | The Rib Road (grass, 18%, Lv 38-42) |  |  |
| Sandshrew | Ground | 300 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  |  |
| Sigilyph | Psychic/Flying | 490 | wild | The Rib Road (grass, 6%, Lv 39-42) |  | immune |
| Sneasel | Dark/Ice | 430 | wild | Frostflat Causeway (grass, 3%, Lv 42-45, after Badge 5) |  | hits |
| Snover | Grass/Ice | 334 | wild | The Rimewood (grass, 5%, Lv 42-45, after Badge 5) |  | hits |
| Trapinch (Velmoran) | Fire | 290 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  |  |
| Vullaby | Dark/Flying | 370 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  | immune |
| Barbaracle | Rock/Water | 500 | evolution | from Binacle | Lv 39 (not before 5 Warden Seals) | hits |
| Bellossom | Grass | 490 | evolution | from Gloom | Sunstone | hits |
| Bewear | Normal/Fighting | 500 | evolution | from Stufful | Lv 27 (not before 5 Warden Seals) |  |
| Cetitan | Ice | 521 | evolution | from Cetoddle | Icestone (not before 5 Warden Seals) | hits |
| Clawitzer | Water | 500 | evolution | from Clauncher | Lv 37 (not before 5 Warden Seals) | hits |
| Claydol (Velmoran) | Rock/Ghost | 500 | evolution | from Baltoy (Velmoran) | Lv 36 |  |
| Crustle | Bug/Rock | 485 | evolution | from Dwebble | Lv 34 (not before 5 Warden Seals) |  |
| Drednaw | Water/Rock | 485 | evolution | from Chewtle | Lv 22 (not before 5 Warden Seals) | hits |
| Eelektross | Electric | 515 | evolution | from Eelektrik | Thunderstone (not before 5 Warden Seals) |  |
| Exploud | Normal | 490 | evolution | from Loudred | Lv 40 (not before 5 Warden Seals) |  |
| Fletchinder | Fire/Flying | 382 | evolution | from Fletchling | Lv 17 (not before 5 Warden Seals) | immune |
| Flygon (Velmoran) | Fire/Dragon | 520 | evolution | from Vibrava (Velmoran) | Lv 45 |  |
| Golisopod | Bug/Water | 530 | evolution | from Wimpod | Lv 30 (not before 5 Warden Seals) | hits |
| Golurk | Ground/Ghost | 483 | evolution | from Golett | Lv 43 |  |
| Granbull | Fairy | 450 | evolution | from Snubbull | Lv 23 (not before 5 Warden Seals) |  |
| Jynx | Ice/Psychic | 455 | evolution | from Smoochum | Lv 30 (not before 5 Warden Seals) | hits |
| Krokorok | Ground/Dark | 351 | evolution | from Sandile | Lv 29 |  |
| Lilligant | Grass | 480 | evolution | from Petilil | Sunstone | hits |
| Lycanroc | Rock | 487 | evolution | from Rockruff | Lv 25 |  |
| Manectric | Electric | 475 | evolution | from Electrike | Lv 26 |  |
| Mantine | Water/Flying | 485 | evolution | from Mantyke | HasInParty REMORAID (not before 5 Warden Seals) | hits+immune |
| Medicham | Fighting/Psychic | 410 | evolution | from Meditite | Lv 37 (not before 5 Warden Seals) |  |
| Poliwrath | Water/Fighting | 510 | evolution | from Poliwhirl | Waterstone | hits |
| Ribombee | Bug/Fairy | 464 | evolution | from Cutiefly | Lv 25 (not before 5 Warden Seals) |  |
| Sandslash | Ground | 450 | evolution | from Sandshrew | Lv 22 |  |
| Seismitoad | Water/Ground | 509 | evolution | from Palpitoad | Lv 36 (not before 5 Warden Seals) | hits |
| Shiftry | Grass/Dark | 480 | evolution | from Nuzleaf | Leafstone | hits |
| Sunflora | Grass | 425 | evolution | from Sunkern | Sunstone | hits |
| Toxtricity | Electric/Poison | 502 | evolution | from Toxel | Lv 30 (not before 5 Warden Seals) |  |
| Vanilluxe | Ice | 535 | evolution | from Vanillish | Lv 47 | hits |
| Vibrava (Velmoran) | Fire/Dragon | 340 | evolution | from Trapinch (Velmoran) | Lv 35 |  |
| Vileplume | Grass/Poison | 490 | evolution | from Gloom | Leafstone | hits |

## Stage 5 (Act II, 6 badges) — before Gym 7: Corvin Mott (Poison), cap 52

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Croagunk | Poison/Fighting | 300 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Cubone | Ground | 320 | wild | Ossuary of Dunes (cave, 10%, Lv 41-45) |  | hits |
| Diglett (form 1) | Ground/Steel | 265 | wild | Sinkfield (grass, 12%, Lv 43-47) |  | hits+immune |
| Ekans | Poison | 288 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Grimer (form 1) | Poison/Dark | 325 | event | the Mirefen noodle cart (gift, Lv 30; quest NA_NOODLE_SCORE) |  |  |
| Gulpin | Poison | 302 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Lunatone | Rock/Psychic | 460 | wild | Ossuary of Dunes (cave, 5%, Lv 41-45) |  | hits |
| Makuhita | Fighting | 237 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Maschiff | Dark | 340 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Mudbray | Ground | 385 | wild | The Marrow Road (grass, 10%, Lv 40-44) |  | hits |
| Mudsdale | Ground | 500 | wild | Sinkfield (grass, 7%, Lv 43-47) |  | hits |
| Shroodle | Poison/Normal | 290 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Solrock | Rock/Psychic | 460 | wild | Ossuary of Dunes - Script Vault (cave, 6%, Lv 43-46) |  | hits |
| Stunfisk (form 1) | Ground/Steel | 471 | wild | Sinkfield (grass, 12%, Lv 43-47) |  | hits+immune |
| Unown | Psychic | 336 | wild | Ossuary of Dunes (cave, 5%, Lv 41-45) |  | hits |
| Yamask | Ghost | 303 | wild | Ossuary of Dunes (cave, 10%, Lv 41-45) |  |  |
| Yamask (form 1) | Ground/Ghost | 303 | event | Duneholt Ruins (gift, Lv 44; quest None) |  | hits |
| Arbok | Poison | 448 | evolution | from Ekans | Lv 22 |  |
| Dugtrio (form 1) | Ground/Steel | 425 | evolution | from Diglett (form 1) | Lv 26 | hits+immune |
| Grafaiai | Poison/Normal | 485 | evolution | from Shroodle | Lv 28 |  |
| Honchkrow (Velmoran) | Steel/Dark | 505 | evolution | from Murkrow (Velmoran) | Duskstone | immune |
| Klinklang | Steel | 520 | evolution | from Klang | Lv 49 | immune |
| Mabosstiff | Dark | 505 | evolution | from Maschiff | Lv 30 |  |
| Marowak | Ground | 425 | evolution | from Cubone | Lv 28 | hits |
| Runerigus | Ground/Ghost | 483 | evolution | from Yamask (form 1) | EventAfterDamageTaken 2 | hits |
| Swalot | Poison | 467 | evolution | from Gulpin | Lv 26 |  |

## Stage 6 (Act II, 7 badges) — before Gym 8: Brann Holloway (Fire), cap 56

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Bellsprout | Grass/Poison | 300 | wild | Leechman's Walk (grass, 8%, Lv 44-48) |  |  |
| Buizel | Water | 330 | wild | Thistledown Lea (surfing, 25%, Lv 29) |  | hits |
| Capsakid | Grass | 304 | wild | Lake Sallow (grass, 8%, Lv 45-49) |  |  |
| Carnivine | Grass | 454 | wild | Leechman's Walk (grass, 5%, Lv 45-48) |  |  |
| Deino | Dark/Dragon | 300 | event | The Crucible, Cindervault (egg, Lv 1; quest None) |  |  |
| Exeggutor (form 1) | Grass/Dragon | 530 | wild | Lantern Isle (grass, 5%, Lv 47-50) |  |  |
| Floatzel | Water | 495 | wild | Thistledown Lea (surfing, 10%, Lv 29) |  | hits |
| Golduck | Water | 500 | wild | Thistledown Lea (surfing, 5%, Lv 29) |  | hits |
| Houndour | Dark/Fire | 330 | wild | Lake Sallow (grass, 8%, Lv 45-49) |  |  |
| Kabuto | Rock/Water | 355 | fossil | Dig Lab, Duneholt (Domefossil: Bob's shack, Lantern Isle) |  | hits |
| Komala | Normal | 480 | wild | Lantern Isle (grass, 6%, Lv 46-50) |  |  |
| Lapras | Water/Ice | 535 | static | Lantern Isle (one-off wild battle) |  | hits |
| Minior | Rock/Flying | 440 | wild | Lantern Isle (grass, 8%, Lv 46-50) |  | hits |
| Numel | Fire/Ground | 305 | wild | Lake Sallow (grass, 10%, Lv 45-49) |  | hits |
| Omanyte | Rock/Water | 355 | fossil | Dig Lab, Duneholt (Helixfossil: Bob's shack, Lantern Isle) |  | hits |
| Pansear | Fire | 316 | wild | Lake Sallow (grass, 8%, Lv 45-49) |  |  |
| Passimian | Fighting | 490 | wild | Lantern Isle (grass, 10%, Lv 46-50) |  |  |
| Psyduck | Water | 320 | wild | The Dyers' Ford (surfing, 22%, Lv 29) |  | hits |
| Salandit | Poison/Fire | 320 | wild | Leechman's Walk (grass, 8%, Lv 44-48) |  |  |
| Scraggy | Dark/Fighting | 348 | wild | Lake Sallow (grass, 10%, Lv 45-49) |  |  |
| Seviper | Poison | 458 | wild | Leechman's Walk (grass, 6%, Lv 44-48) |  |  |
| Turtonator | Fire/Dragon | 485 | wild | Lantern Isle (grass, 3%, Lv 47-50) |  |  |
| Weezing (form 1) | Poison/Fairy | 490 | wild | The Weeping Fen (grass, 6%, Lv 48-51) |  |  |
| Zangoose | Normal | 458 | wild | Leechman's Walk (grass, 6%, Lv 44-48) |  |  |
| Braviary | Normal/Flying | 510 | evolution | from Rufflet | Lv 54 |  |
| Camerupt | Fire/Ground | 460 | evolution | from Numel | Lv 33 | hits |
| Flareon | Fire | 525 | evolution | from Eevee | Firestone |  |
| Salazzle | Poison/Fire | 480 | evolution | from Salandit | Lv 33 |  |
| Scovillain | Grass/Fire | 486 | evolution | from Capsakid | Firestone |  |
| Simisear | Fire | 498 | evolution | from Pansear | Firestone |  |
| Victreebel | Grass/Poison | 490 | evolution | from Weepinbell | Leafstone |  |
| Weepinbell | Grass/Poison | 390 | evolution | from Bellsprout | Lv 21 |  |
| Zweilous | Dark/Dragon | 420 | evolution | from Deino | Lv 50 |  |

## Stage 7 (Act II, 8 badges) — before Gym 9: Juno Hale (Grass), cap 60

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Axew | Dragon | 320 | event | the far roost, the Cinderhorn (egg, Lv 1; quest AS_EGG_RUN) |  |  |
| Cyclizar | Dragon/Normal | 501 | wild | The Ironway (grass, 7%, Lv 50-54) |  |  |
| Darumaka (form 2) | Ice | 315 | wild | Emberfall (grass, 11%, Lv 52-55) |  | hits |
| Druddigon | Dragon | 485 | wild | The Ironway (grass, 4%, Lv 51-54) |  |  |
| Falinks | Fighting | 470 | event | the Iron Pit, Ironreach (boss, Lv 38; quest NA_PIT_RINGER) |  |  |
| Gabite | Dragon/Ground | 410 | wild | The Rib Road (grass, 2%, Lv 41-44, after Badge 8) |  |  |
| Growlithe | Fire | 350 | wild | The Ashmarch (grass, 10%, Lv 48-52) |  | hits |
| Magby | Fire | 365 | wild | The Ashmarch (grass, 6%, Lv 48-52) |  | hits |
| Magcargo | Fire/Rock | 430 | wild | The Cinderglass Barrens (grass, 6%, Lv 51-54) |  | hits |
| Magmar | Fire | 495 | wild | The Cinderhorn 2F (cave, 9%, Lv 51-54) |  | hits |
| Metang | Steel/Psychic | 420 | wild | Static Tunnels Depths (cave, 1%, Lv 41-44, after Badge 8) |  |  |
| Mienfoo | Fighting | 350 | wild | The Ironway (grass, 11%, Lv 50-54) |  |  |
| Pupitar | Rock/Ground | 410 | wild | Static Tunnels Depths (cave, 2%, Lv 41-44, after Badge 8) |  |  |
| Rhyhorn | Ground/Rock | 345 | wild | The Petrified Ashwood (grass, 10%, Lv 50-54) |  |  |
| Sawk | Fighting | 465 | wild | The Ironway (grass, 8%, Lv 50-54) |  |  |
| Shelgon | Dragon | 420 | wild | The Cinderhorn Caldera (grass, 1%, Lv 41-44, after Badge 8) |  |  |
| Sliggoo | Dragon | 452 | wild | The Weeping Fen (grass, 3%, Lv 41-44, after Badge 8) |  |  |
| Slugma | Fire | 250 | wild | The Ashmarch (grass, 14%, Lv 48-52) |  | hits |
| Throh | Fighting | 465 | wild | The Ironway (grass, 8%, Lv 50-54) |  |  |
| Vulpix (form 1) | Ice | 299 | wild | Emberfall (grass, 11%, Lv 52-55) |  | hits |
| Fraxure | Dragon | 410 | evolution | from Axew | Lv 38 |  |
| Rhydon | Ground/Rock | 485 | evolution | from Rhyhorn | Lv 42 |  |

## Stage 8 (Act III, 8 badges) — before Gym 9: Juno Hale (Grass), cap 60

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Chimecho | Psychic | 455 | wild | Prism Falls (grass, 7%, Lv 54-58) |  |  |
| Clefairy | Fairy | 323 | wild | Prism Falls (grass, 10%, Lv 54-58) |  |  |
| Comfey | Fairy | 485 | event | Hall of the Listening Root, Verdance (gift, Lv 35; quest None) |  |  |
| Exeggcute | Grass/Psychic | 325 | wild | The Royal Chase (grass, 7%, Lv 53-58) |  |  |
| Farfetch'd (form 1) | Fighting | 377 | wild | The Royal Chase (grass, 10%, Lv 53-58) |  |  |
| Floette (form 4) | Fairy | 371 | event | the Heartgarden, Verdance (gift, Lv 44; quest EL_EVER_BLOOM) |  |  |
| Hitmonchan | Fighting | 455 | wild | Echo Coliseum (grass, 14%, Lv 56-59) |  |  |
| Jigglypuff | Normal/Fairy | 270 | wild | Prism Falls (grass, 10%, Lv 54-58) |  |  |
| Lickitung | Normal | 385 | wild | The Royal Chase (grass, 9%, Lv 53-58) |  |  |
| Pawniard | Dark/Steel | 340 | wild | Grudgestone Quarry (cave, 8%, Lv 53-57) |  |  |
| Sirfetch'd | Fighting | 507 | wild | Echo Coliseum (grass, 4%, Lv 56-59) |  |  |
| Swirlix | Fairy | 341 | wild | Prism Falls (grass, 10%, Lv 54-58) |  |  |
| Cinccino | Normal | 470 | evolution | from Minccino | Shinystone |  |
| Lickilicky | Normal | 515 | evolution | from Lickitung | HasMove ROLLOUT |  |
| Wigglytuff | Normal/Fairy | 435 | evolution | from Jigglypuff | Moonstone |  |

## Stage 9 (Act III, 9 badges) — before Gym 10: Anja Sorrel (Ice), cap 64

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Absol | Dark | 465 | wild | Frostflat Causeway (grass, 2%, Lv 58-61, after Badge 9) |  |  |
| Altaria | Dragon/Flying | 490 | wild | Prism Falls (grass, 5%, Lv 58-61, after Badge 9) |  |  |
| Arctibax | Dragon/Ice | 423 | wild | Frostfang Pass 2F (cave, 4%, Lv 60-63) |  |  |
| Bagon | Dragon | 300 | wild | Frostfang Pass 2F (cave, 4%, Lv 60-63) |  |  |
| Beldum | Steel/Psychic | 300 | wild | Frostfang Pass (cave, 2%, Lv 58-62) |  | hits |
| Brambleghast | Grass/Ghost | 480 | wild | The Bride Grove (grass, 4%, Lv 60-63) |  |  |
| Bruxish | Water/Psychic | 475 | wild | Saltmere - Promenade & Market (Good Rod, 3%, Lv 58-61, after Badge 9) |  |  |
| Drapion | Poison/Dark | 500 | wild | The Rootdeep (cave, 4%, Lv 58-61, after Badge 9) |  |  |
| Durant | Bug/Steel | 484 | wild | Cocoonfall Hollow (grass, 5%, Lv 58-61, after Badge 9) |  | hits |
| Frigibax | Dragon/Ice | 320 | wild | Frostfang Pass (cave, 4%, Lv 58-62) |  |  |
| Galvantula | Bug/Electric | 472 | wild | Gossamer Heartwood (grass, 6%, Lv 57-62) |  |  |
| Gligar | Ground/Flying | 430 | wild | The Ironway (grass, 5%, Lv 58-61, after Badge 9) |  |  |
| Gourgeist | Ghost/Grass | 494 | wild | The Bride Grove (grass, 8%, Lv 60-63) |  |  |
| Hariyama | Fighting | 474 | wild | Grudgestone Quarry (cave, 5%, Lv 58-61, after Badge 9) |  | hits |
| Hitmonlee | Fighting | 455 | wild | Echo Coliseum (grass, 5%, Lv 58-61, after Badge 9) |  | hits |
| Houndoom | Dark/Fire | 500 | wild | The Cinderhorn Caldera (grass, 5%, Lv 58-61, after Badge 9) |  | hits |
| Indeedee | Psychic/Normal | 475 | wild | The Rehearsal (grass, 4%, Lv 58-61, after Badge 9) |  |  |
| Kangaskhan | Normal | 490 | wild | Frostflat Causeway (grass, 2%, Lv 58-61, after Badge 9) |  |  |
| Kecleon | Normal | 440 | wild | The Rehearsal (grass, 4%, Lv 58-61, after Badge 9) |  |  |
| Klefki | Steel/Fairy | 470 | wild | Prism Falls (grass, 5%, Lv 58-61, after Badge 9) |  | hits |
| Lanturn | Water/Electric | 460 | wild | Voltaic Sluiceworks (surfing, 5%, Lv 58-61, after Badge 9) |  |  |
| Lokix | Bug/Dark | 450 | wild | The Hart's Run (grass, 6%, Lv 56-60) |  |  |
| Magneton | Electric/Steel | 465 | wild | Static Tunnels Depths (cave, 5%, Lv 58-61, after Badge 9) |  | hits |
| Marowak (form 1) | Fire/Ghost | 425 | wild | Emberfall (grass, 5%, Lv 58-61, after Badge 9) |  | hits |
| Miltank | Normal | 490 | wild | Frostflat Causeway (grass, 5%, Lv 58-61, after Badge 9) |  |  |
| Mimikyu | Ghost/Fairy | 476 | wild | The Rehearsal (grass, 2%, Lv 58-61, after Badge 9) |  |  |
| Mr. Mime (form 1) | Ice/Psychic | 460 | wild | Frostfang Pass 2F (cave, 4%, Lv 60-63) |  |  |
| Oranguru | Normal/Psychic | 490 | wild | Lantern Isle (grass, 5%, Lv 58-61, after Badge 9) |  |  |
| Pangoro | Fighting/Dark | 495 | wild | Echo Coliseum (grass, 5%, Lv 58-61, after Badge 9) |  | hits |
| Primeape | Fighting | 455 | wild | The Ironway (grass, 5%, Lv 58-61, after Badge 9) |  | hits |
| Pumpkaboo | Ghost/Grass | 335 | wild | The Hart's Run (grass, 10%, Lv 56-60) |  |  |
| Qwilfish | Water/Poison | 440 | wild | Mirefen (Old Rod, 5%, Lv 58-61, after Badge 9) |  |  |
| Rotom | Electric/Ghost | 440 | static | Sluiceworks Turbine Hall (one-off wild battle) |  |  |
| Sandshrew (form 1) | Ice/Steel | 300 | wild | The Hoarwood (grass, 8%, Lv 58-62) |  | hits |
| Sawsbuck (form 3) | Normal/Grass | 475 | event | the Northern Rimewood (battle, Lv 48; quest IS_WHITE_STAG) |  |  |
| Scyther | Bug/Flying | 500 | wild | Windfall Row (grass, 2%, Lv 58-61, after Badge 9) |  |  |
| Shuckle | Bug/Rock | 505 | wild | Windfall Row (Headbutt, 3%, Lv 58-61, after Badge 9) |  | hits |
| Spiritomb | Ghost/Dark | 485 | static | Ossuary of Dunes - Script Vault (one-off wild battle) |  |  |
| Tatsugiri (form 1) | Dragon/Water | 475 | event | the ice-fishing flats, Rimeholt (gift, Lv 48; quest IS_ELEVEN_YEARS) |  |  |
| Togedemaru | Electric/Steel | 435 | wild | Sluiceworks Turbine Hall (cave, 5%, Lv 58-61, after Badge 9) |  | hits |
| Trevenant | Ghost/Grass | 474 | wild | The Bride Grove (grass, 9%, Lv 60-63) |  |  |
| Ursaring | Normal | 500 | wild | The Hoarwood (grass, 6%, Lv 58-62) |  |  |
| Weezing | Poison | 490 | wild | Miasma Caverns B1F (cave, 5%, Lv 58-61, after Badge 9) |  |  |
| Aggron | Steel/Rock | 530 | evolution | from Lairon | Lv 42 (not before 9 Warden Seals) | hits |
| Ambipom | Normal | 482 | evolution | from Aipom | HasMove DOUBLEHIT (not before 9 Warden Seals) |  |
| Araquanid | Water/Bug | 454 | evolution | from Dewpider | Lv 22 (not before 9 Warden Seals) |  |
| Cofagrigus | Ghost | 483 | evolution | from Yamask | Lv 34 (not before 9 Warden Seals) |  |
| Crawdaunt | Water/Dark | 468 | evolution | from Corphish | Lv 30 (not before 9 Warden Seals) |  |
| Doublade | Steel/Ghost | 448 | evolution | from Honedge | Lv 35 (not before 9 Warden Seals) | hits |
| Dragalge | Poison/Dragon | 494 | evolution | from Skrelp | Lv 48 (not before 9 Warden Seals) |  |
| Dusclops | Ghost | 455 | evolution | from Duskull | Lv 37 (not before 9 Warden Seals) |  |
| Exeggutor | Grass/Psychic | 530 | evolution | from Exeggcute | Leafstone (not before 9 Warden Seals) |  |
| Florges | Fairy | 552 | evolution | from Floette | Shinystone (not before 9 Warden Seals) |  |
| Florges (form 4) | Fairy | 552 | evolution | from Floette (form 4) | Shinystone (not before 9 Warden Seals) |  |
| Gardevoir | Psychic/Fairy | 518 | evolution | from Kirlia | Lv 30 (not before 9 Warden Seals) |  |
| Goodra | Dragon | 600 | evolution | from Sliggoo | Lv 50 (not before 9 Warden Seals) |  |
| Heliolisk | Electric/Normal | 481 | evolution | from Helioptile | Sunstone (not before 9 Warden Seals) |  |
| Houndstone | Ghost | 488 | evolution | from Greavard | Lv 30 (not before 9 Warden Seals) |  |
| Kabutops | Rock/Water | 495 | evolution | from Kabuto | Lv 40 (not before 9 Warden Seals) | hits |
| Krookodile | Ground/Dark | 519 | evolution | from Krokorok | Lv 40 (not before 9 Warden Seals) |  |
| Leafeon | Grass | 525 | evolution | from Eevee | Leafstone (not before 9 Warden Seals) |  |
| Linoone | Normal | 420 | evolution | from Zigzagoon | Lv 20 (not before 9 Warden Seals) |  |
| Mandibuzz | Dark/Flying | 510 | evolution | from Vullaby | Lv 54 (not before 9 Warden Seals) |  |
| Maushold | Normal | 470 | evolution | from Tandemaus | Lv 25 (not before 9 Warden Seals) |  |
| Mismagius | Ghost | 495 | evolution | from Misdreavus | Duskstone (not before 9 Warden Seals) |  |
| Mr. Rime | Ice/Psychic | 520 | evolution | from Mr. Mime (form 1) | Lv 42 |  |
| Muk (form 1) | Poison/Dark | 500 | evolution | from Grimer (form 1) | Lv 38 (not before 9 Warden Seals) |  |
| Nidoking | Poison/Ground | 505 | evolution | from Nidorino | Moonstone (not before 9 Warden Seals) |  |
| Nidoqueen | Poison/Ground | 505 | evolution | from Nidorina | Moonstone (not before 9 Warden Seals) |  |
| Noivern | Flying/Dragon | 535 | evolution | from Noibat | Lv 48 (not before 9 Warden Seals) |  |
| Omastar | Rock/Water | 495 | evolution | from Omanyte | Lv 40 (not before 9 Warden Seals) | hits |
| Revavroom | Steel/Poison | 500 | evolution | from Varoom | Lv 40 (not before 9 Warden Seals) | hits |
| Sandslash (form 1) | Ice/Steel | 450 | evolution | from Sandshrew (form 1) | Icestone | hits |
| Sharpedo | Water/Dark | 460 | evolution | from Carvanha | Lv 30 (not before 9 Warden Seals) |  |
| Swellow | Normal/Flying | 455 | evolution | from Taillow | Lv 22 (not before 9 Warden Seals) |  |
| Tinkaton | Fairy/Steel | 506 | evolution | from Tinkatuff | Lv 38 (not before 9 Warden Seals) | hits |
| Togetic | Fairy/Flying | 405 | evolution | from Togepi | Happiness (not before 9 Warden Seals) |  |
| Venomoth | Bug/Poison | 450 | evolution | from Venonat | Lv 31 (not before 9 Warden Seals) |  |
| Vikavolt | Bug/Electric | 500 | evolution | from Charjabug | Thunderstone (not before 9 Warden Seals) |  |
| Zoroark | Dark | 510 | evolution | from Zorua | Lv 30 (not before 9 Warden Seals) |  |

## Stage 10 (Act III, 10 badges) — before Gym 11: Odessa Gale (Flying), cap 68

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Arctovish | Water/Ice | 505 | wild | Stillwater (grass, 3%, Lv 64-67) |  | hits |
| Staravia | Normal/Flying | 340 | wild | The Mast Glacier (grass, 6%, Lv 62-66) |  |  |
| Xatu | Psychic/Flying | 470 | wild | Cloudstair - Summit (grass, 9%, Lv 65-67) |  |  |

## Stage 11 (Act III, 11 badges) — before Gym 12: Ilsa Marr (Psychic), cap 72

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Archeops | Rock/Flying | 567 | wild | The Shattered Sky (grass, 4%, Lv 68-71) |  |  |
| Beheeyem | Psychic | 485 | wild | The Shattered Sky (grass, 10%, Lv 68-71) |  |  |
| Duosion | Psychic | 370 | wild | Antumbra Threshold (grass, 8%, Lv 66-70) |  |  |
| Flittle | Psychic | 255 | wild | Mirror Mere (grass, 6%, Lv 66-70) |  |  |
| Gimmighoul | Ghost | 300 | wild | Antumbra Threshold (grass, 4%, Lv 66-70) |  | hits |
| Gothorita | Psychic | 390 | wild | Antumbra Threshold (grass, 10%, Lv 66-70) |  |  |
| Inkay | Dark/Psychic | 288 | wild | Antumbra Threshold (grass, 8%, Lv 66-70) |  | hits+immune |
| Meowstic | Psychic | 466 | wild | Antumbra Threshold (grass, 6%, Lv 66-70) |  |  |
| Oricorio (form 1) | Electric/Flying | 476 | wild | Conductors' Causeway (grass, 6%, Lv 64-68) |  |  |
| Pawmot | Electric/Fighting | 490 | wild | Stormwatch Spire 2F (cave, 6%, Lv 67-70) |  |  |
| Rabsca | Bug/Psychic | 470 | wild | Mirror Mere (grass, 6%, Lv 66-70) |  | hits |
| Spoink | Psychic | 330 | wild | Antumbra Threshold (grass, 4%, Lv 66-70) |  |  |
| Grumpig | Psychic | 470 | evolution | from Spoink | Lv 32 |  |
| Malamar | Dark/Psychic | 482 | evolution | from Inkay | Lv 30 | hits+immune |

## Stage 12 (Act IV, 12 badges) — before Gym 13: Bastian Ore (Rock), cap 76

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Abomasnow | Grass/Ice | 494 | wild | Frostfang Pass (cave, 5%, Lv 70-73, after Badge 12) |  | hits |
| Aerodactyl | Rock/Flying | 515 | wild | Cloudstair - Lower (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Alomomola | Water | 470 | wild | Ebb Hollow (grass, 5%, Lv 70-73, after Badge 12) |  | hits |
| Amoonguss | Grass/Poison | 464 | wild | The Rootdeep (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Arctozolt | Electric/Ice | 505 | wild | Stillwater (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Azumarill | Water/Fairy | 420 | wild | Spinefall Gorge (surfing, 15%, Lv 68-74) |  | hits |
| Barraskewda | Water | 490 | wild | Ferrow's Landing (Super Rod, 5%, Lv 70-73, after Badge 12) |  | hits |
| Breloom | Grass/Fighting | 460 | wild | The Rootdeep (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Chansey | Normal | 450 | wild | The Royal Chase (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Donphan | Ground | 500 | wild | Spinefall Gorge (grass, 10%, Lv 70-74) |  | hits |
| Dragonair | Dragon | 420 | wild | Spinefall Gorge (Super Rod, 15%, Lv 68-74) |  |  |
| Dratini | Dragon | 300 | wild | Spinefall Gorge (Good Rod, 10%, Lv 63-71) |  |  |
| Duraludon | Steel/Dragon | 535 | wild | Geode Hollow B1F (cave, 4%, Lv 71-74) |  | hits |
| Ferrothorn | Grass/Steel | 489 | wild | The Bride Grove (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Forretress | Bug/Steel | 465 | wild | Gossamer Heartwood (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Froslass | Ice/Ghost | 480 | wild | Stillwater (grass, 5%, Lv 70-73, after Badge 12) |  |  |
| Garganacl | Rock | 500 | wild | Spinefall Gorge (grass, 6%, Lv 70-74) |  |  |
| Gastrodon | Water/Ground | 475 | wild | The Grey Saltings (surfing, 5%, Lv 70-73, after Badge 12) |  | hits |
| Glimmora | Rock/Poison | 525 | wild | Geode Hollow (cave, 4%, Lv 69-74) |  |  |
| Gothitelle | Psychic | 490 | wild | The Obsidian Barrows (grass, 6%, Lv 68-72) |  |  |
| Grimmsnarl | Dark/Fairy | 510 | wild | The Dreaming Quarter (grass, 4%, Lv 72-75) |  |  |
| Gyarados | Water/Flying | 540 | wild | Spinefall Gorge (surfing, 10%, Lv 68-74) |  | hits |
| Hatterene | Psychic/Fairy | 510 | wild | The Dreaming Quarter (grass, 4%, Lv 72-75) |  |  |
| Hawlucha | Fighting/Flying | 500 | wild | The Ferrymen's Mile (grass, 2%, Lv 70-73, after Badge 12) |  | hits |
| Heracross | Bug/Fighting | 500 | wild | Gossamer Wood (Headbutt, 3%, Lv 70-73, after Badge 12) |  | hits |
| Hippowdon | Ground | 525 | wild | Spinefall Gorge (grass, 8%, Lv 70-74) |  | hits |
| Hitmontop | Fighting | 455 | wild | Echo Coliseum (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Hypno | Psychic | 483 | wild | The Dreaming Quarter (grass, 8%, Lv 72-75) |  |  |
| Indeedee (form 1) | Psychic/Normal | 475 | event | Glassmere (gift, Lv 70; quest AN_OTHER_HALF) |  |  |
| Lucario | Fighting/Steel | 525 | wild | Echo Coliseum (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Magnezone | Electric/Steel | 535 | wild | Stormwatch Spire 2F (cave, 2%, Lv 70-73, after Badge 12) |  | hits |
| Mienshao | Fighting | 510 | wild | Echo Coliseum (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Milotic | Water | 540 | wild | Spinefall Gorge (Super Rod, 5%, Lv 68-74) |  | hits |
| Musharna | Psychic | 487 | wild | The Obsidian Barrows (grass, 6%, Lv 68-72) |  |  |
| Ninjask | Bug/Flying | 456 | wild | Gossamer Heartwood (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Pelipper | Water/Flying | 440 | wild | Ferrow's Landing (surfing, 5%, Lv 70-73, after Badge 12) |  | hits |
| Porygon2 | Normal | 515 | wild | Stormwatch Spire 1F (cave, 4%, Lv 70-73, after Badge 12) |  |  |
| Quagsire | Water/Ground | 430 | wild | Duneholt - Terrace Bazaar (surfing, 5%, Lv 70-73, after Badge 12) |  | hits |
| Reuniclus | Psychic | 490 | wild | The Dreaming Quarter (grass, 6%, Lv 72-75) |  |  |
| Sableye | Dark/Ghost | 380 | wild | Geode Hollow (cave, 8%, Lv 69-74) |  |  |
| Scolipede | Bug/Poison | 485 | wild | Miasma Caverns B1F (cave, 5%, Lv 70-73, after Badge 12) |  |  |
| Scrafty | Dark/Fighting | 488 | wild | Grudgestone Quarry B1F (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Skarmory | Steel/Flying | 465 | wild | Lacecliff Walk (grass, 2%, Lv 70-73, after Badge 12) |  | hits |
| Slowking | Water/Psychic | 490 | wild | The Dreaming Quarter (grass, 6%, Lv 72-75) |  | hits |
| Slowpoke (form 1) | Psychic | 315 | wild | The Dreaming Quarter (grass, 6%, Lv 72-75) |  |  |
| Smeargle | Normal | 250 | wild | The Dyers' Ford (grass, 3%, Lv 70-73, after Badge 12) |  |  |
| Staraptor | Normal/Flying | 485 | wild | Cloudstair - Summit (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Steelix | Steel/Ground | 510 | wild | Geode Hollow (cave, 4%, Lv 69-74) |  | hits |
| Talonflame | Fire/Flying | 499 | wild | Cloudstair - Summit (grass, 4%, Lv 70-73, after Badge 12) |  |  |
| Tentacruel | Water/Poison | 515 | wild | Ferrow's Landing (surfing, 5%, Lv 70-73, after Badge 12) |  | hits |
| Torkoal | Fire | 470 | wild | The Ashmarch (grass, 5%, Lv 70-73, after Badge 12) |  |  |
| Toxapex | Poison/Water | 495 | wild | Mirefen (Super Rod, 5%, Lv 70-73, after Badge 12) |  | hits |
| Toxicroak | Poison/Fighting | 490 | wild | The Rootdeep (cave, 4%, Lv 70-73, after Badge 12) |  | hits |
| Tsareena | Grass | 510 | wild | The Hart's Run (grass, 4%, Lv 70-73, after Badge 12) |  | hits |
| Arcanine | Fire | 555 | evolution | from Growlithe | Firestone (not before 12 Warden Seals) |  |
| Bisharp | Dark/Steel | 490 | evolution | from Pawniard | Lv 52 (not before 12 Warden Seals) | hits |
| Blissey | Normal | 540 | evolution | from Chansey | Happiness |  |
| Chandelure | Ghost/Fire | 520 | evolution | from Lampent | Duskstone (not before 12 Warden Seals) |  |
| Clefable | Fairy | 483 | evolution | from Clefairy | Moonstone (not before 12 Warden Seals) |  |
| Corviknight | Flying/Steel | 495 | evolution | from Corvisquire | Lv 38 (not before 12 Warden Seals) | hits |
| Crobat | Poison/Flying | 535 | evolution | from Golbat | Happiness (not before 12 Warden Seals) |  |
| Diggersby | Normal/Ground | 423 | evolution | from Bunnelby | Lv 20 (not before 12 Warden Seals) | hits |
| Dragonite | Dragon/Flying | 600 | evolution | from Dragonair | Lv 55 |  |
| Dugtrio | Ground | 425 | evolution | from Diglett | Lv 26 (not before 12 Warden Seals) | hits |
| Espeon | Psychic | 525 | evolution | from Eevee | HappinessDay (not before 12 Warden Seals) |  |
| Excadrill | Ground/Steel | 508 | evolution | from Drilbur | Lv 31 (not before 12 Warden Seals) | hits |
| Gallade | Psychic/Fighting | 518 | evolution | from Kirlia | Dawnstone (not before 12 Warden Seals) | hits |
| Gholdengo | Steel/Ghost | 550 | evolution | from Gimmighoul | CollectItems GIMMIGHOULCOIN (not before 12 Warden Seals) | hits |
| Haxorus | Dragon | 540 | evolution | from Fraxure | Lv 48 (not before 12 Warden Seals) |  |
| Hydreigon | Dark/Dragon | 600 | evolution | from Zweilous | Lv 64 (not before 12 Warden Seals) |  |
| Jellicent | Water/Ghost | 480 | evolution | from Frillish | Lv 40 (not before 12 Warden Seals) | hits |
| Jolteon | Electric | 525 | evolution | from Eevee | Thunderstone (not before 12 Warden Seals) |  |
| Ludicolo | Water/Grass | 480 | evolution | from Lombre | Waterstone (not before 12 Warden Seals) | hits |
| Mamoswine | Ice/Ground | 530 | evolution | from Piloswine | HasMove ANCIENTPOWER (not before 12 Warden Seals) | hits |
| Metagross | Steel/Psychic | 600 | evolution | from Metang | Lv 45 (not before 12 Warden Seals) | hits |
| Ninetales (form 1) | Ice/Fairy | 505 | evolution | from Vulpix (form 1) | Icestone (not before 12 Warden Seals) |  |
| Raichu | Electric | 485 | evolution | from Pikachu | Thunderstone (not before 12 Warden Seals) |  |
| Roserade | Grass/Poison | 515 | evolution | from Roselia | Shinystone (not before 12 Warden Seals) | hits |
| Slowbro | Water/Psychic | 490 | evolution | from Slowpoke | Lv 37 (not before 12 Warden Seals) | hits |
| Starmie | Water/Psychic | 520 | evolution | from Staryu | Waterstone (not before 12 Warden Seals) | hits |
| Sylveon | Fairy | 525 | evolution | from Eevee | HappinessMoveType FAIRY (not before 12 Warden Seals) |  |
| Tangrowth | Grass | 535 | evolution | from Tangela | HasMove ANCIENTPOWER (not before 12 Warden Seals) | hits |
| Togekiss | Fairy/Flying | 545 | evolution | from Togetic | Shinystone (not before 12 Warden Seals) |  |
| Tyranitar | Rock/Dark | 600 | evolution | from Pupitar | Lv 55 (not before 12 Warden Seals) |  |
| Umbreon | Dark | 525 | evolution | from Eevee | HappinessNight (not before 12 Warden Seals) |  |
| Vaporeon | Water | 525 | evolution | from Eevee | Waterstone (not before 12 Warden Seals) | hits |
| Whimsicott | Grass/Fairy | 480 | evolution | from Cottonee | Sunstone (not before 12 Warden Seals) | hits |
| Yanmega | Bug/Flying | 515 | evolution | from Yanma | HasMove ANCIENTPOWER (not before 12 Warden Seals) |  |

## Stage 13 (Act IV, 13 badges) — before Gym 14: Ysolde Ashgrave (Ghost), cap 80

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Armaldo | Rock/Bug | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Aurorus | Rock/Ice | 521 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Bastiodon | Rock/Steel | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Carracosta | Water/Rock | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Cradily | Rock/Grass | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Gigalith | Rock | 515 | wild | Stonesleep (grass, 6%, Lv 76-79) |  |  |
| Jangmo-o | Dragon | 300 | wild | The Jawbone Ridge (grass, 4%, Lv 72-76) |  |  |
| Linoone (form 1) | Dark/Normal | 420 | wild | Hindmoor (grass, 4%, Lv 74-78) |  | hits+immune |
| Rampardos | Rock | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Sinistea (form 1) | Ghost | 308 | event | Vane Hall's music room (battle, Lv 64; quest None) |  | hits |
| Tyrantrum | Rock/Dragon | 521 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Hakamo-o | Dragon/Fighting | 420 | evolution | from Jangmo-o | Lv 35 |  |
| Kommo-o | Dragon/Fighting | 600 | evolution | from Hakamo-o | Lv 45 |  |
| Obstagoon | Dark/Normal | 520 | evolution | from Linoone (form 1) | Lv 35 | hits+immune |

## Stage 14 (Act IV, 14 badges) — before Gym 15: Magnus Strade (Steel), cap 83

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Drakloak | Dragon/Ghost | 410 | wild | The Noonless Road (grass, 4%, Lv 75-79) |  |  |
| Dusknoir | Ghost | 525 | wild | Giratina's Reverse Depths (grass, 6%, Lv 78-82) |  |  |
| Gengar | Ghost/Poison | 500 | wild | Giratina's Reverse Depths (grass, 6%, Lv 78-82) |  |  |
| Meowth (form 2) | Steel | 290 | wild | The Slag Mesa (grass, 6%, Lv 77-81) |  |  |
| Poltchageist | Grass/Ghost | 308 | wild | The Noonless Road (grass, 6%, Lv 75-79) |  |  |
| Polteageist | Ghost | 508 | wild | The Hush (grass, 6%, Lv 79-82) |  |  |
| Perrserker | Steel | 440 | evolution | from Meowth (form 2) | Lv 28 |  |

## Stage 15 (Act IV, 15 badges) — before Gym 16: Nyx Calloway (Dark), cap 86

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Gorebyss | Water | 485 | wild | Under the Drownings (grass, 6%, Lv 79-84) |  |  |
| Huntail | Water | 485 | wild | Under the Drownings (grass, 6%, Lv 79-84) |  |  |
| Kingdra | Water/Dragon | 540 | wild | The Drownings (Super Rod, 5%, Lv 79-85) |  |  |
| Morpeko | Electric/Dark | 436 | gift | Underveil - Moon Market (story gift) |  |  |
| Pincurchin | Electric | 435 | wild | The Drownings (grass, 10%, Lv 79-83) |  |  |
| Scizor | Bug/Steel | 500 | wild | The Hanging Stair (grass, 4%, Lv 78-82) |  | hits |
| Weavile | Dark/Ice | 510 | evolution | from Sneasel | Razorclaw |  |

## Stage 16 (Act V, 16 badges) — before Gym 17: Celestine Aubade (Fairy), cap 88

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Aegislash | Steel/Ghost | 500 | wild | The Hush (grass, 4%, Lv 82-85, after Badge 16) |  | hits |
| Alcremie | Fairy | 495 | wild | The Gloamwood Verge (grass, 4%, Lv 81-86) |  |  |
| Annihilape | Fighting/Ghost | 535 | wild | Echo Coliseum (grass, 5%, Lv 82-85, after Badge 16) |  |  |
| Aromatisse | Fairy | 462 | wild | The Gloamwood Verge (grass, 6%, Lv 81-86) |  |  |
| Dedenne | Electric/Fairy | 431 | wild | The Gloamwood Verge (grass, 4%, Lv 81-86) |  |  |
| Dracovish | Water/Dragon | 505 | wild | Aurelia - Drowned Spires (grass, 3%, Lv 82-85, after Badge 16) |  |  |
| Dragapult | Dragon/Ghost | 600 | wild | The Hush (grass, 2%, Lv 82-85, after Badge 16) |  |  |
| Espathra | Psychic | 481 | wild | Mirror Mere (grass, 4%, Lv 82-85, after Badge 16) |  |  |
| Slaking | Normal | 670 | wild | The Inverted Ward (grass, 4%, Lv 83-87) |  |  |
| Slurpuff | Fairy | 480 | wild | The Gloamwood Verge (grass, 6%, Lv 81-86) |  |  |
| Snorlax | Normal | 540 | wild | The Inverted Ward (grass, 4%, Lv 83-87) |  |  |
| Wynaut | Psychic | 260 | wild | Antumbra Threshold (grass, 4%, Lv 82-85, after Badge 16) |  |  |
| Baxcalibur | Dragon/Ice | 600 | evolution | from Arctibax | Lv 54 (not before 16 Warden Seals) |  |
| Cloyster | Water/Ice | 525 | evolution | from Shellder | Waterstone (not before 16 Warden Seals) |  |
| Darmanitan (form 2) | Ice | 480 | evolution | from Darumaka (form 2) | Icestone (not before 16 Warden Seals) |  |
| Garchomp | Dragon/Ground | 600 | evolution | from Gabite | Lv 48 (not before 16 Warden Seals) |  |
| Palafin | Water | 457 | evolution | from Finizen | Lv 38 (not before 16 Warden Seals) |  |
| Salamence | Dragon/Flying | 600 | evolution | from Shelgon | Lv 50 (not before 16 Warden Seals) |  |
| Volcarona | Bug/Fire | 550 | evolution | from Larvesta | Lv 59 (not before 16 Warden Seals) |  |
| Wobbuffet | Psychic | 405 | evolution | from Wynaut | Lv 15 |  |

## Stage 17 (Act V, 17 badges) — before Gym 18: Sigrun Ashfall (Dragon), cap 90

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Dracozolt | Electric/Dragon | 505 | wild | Wyrmscar Rift (cave, 4%, Lv 85-88) |  | hits |
| Goomy | Dragon | 300 | gift | The Thornwar Marches (story gift) |  | hits |

## Stage 18 (Act V, 18 badges) — the Festival of Champions

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Conkeldurr | Fighting | 505 | wild | Sovereign's Ascent 1F (cave, 4%, Lv 86-91) |  |  |
| Electivire | Electric | 540 | wild | The Glassfall Scar (grass, 6%, Lv 89-93) |  |  |
| Gliscor | Ground/Flying | 510 | wild | The Glassfall Scar (grass, 6%, Lv 89-93) |  |  |
| Golem | Rock/Ground | 495 | wild | Sovereign's Ascent 2F (cave, 6%, Lv 87-92) |  |  |
| Machamp | Fighting | 505 | wild | Sovereign's Ascent 1F (cave, 4%, Lv 86-91) |  |  |
| Magmortar | Fire | 540 | wild | The Glassfall Scar (grass, 6%, Lv 89-93) |  |  |
| Porygon-Z | Normal | 535 | wild | The Glassfall Scar (grass, 6%, Lv 89-93) |  |  |
| Rhyperior | Ground/Rock | 535 | wild | Sovereign's Ascent 2F (cave, 6%, Lv 87-92) |  |  |
| Appletun | Grass/Dragon | 485 | evolution | from Applin | Sweetapple |  |
| Flapple | Grass/Dragon | 485 | evolution | from Applin | Tartapple |  |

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
