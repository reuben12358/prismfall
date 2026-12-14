# POKEMON_BY_BADGE — which Pokémon you can have with how many badges

> **Generated** by `python3 -I tools/availability/by_badge.py` (don't edit by hand). Layout after the Reborn and
> Rejuvenation community availability guides: one section per badge stretch, each Pokémon with the earliest way to
> get it, and the answers to the next Warden marked. Sortable copy: `design/pokemon_by_badge.csv`.
> **Counts:** a wild slot from max(map segment, its method: Good Rod 3, Rock Smash 2, Surf 6, Super Rod 10 badges);
> an evolution once its level is under that stretch's cap or its item/Linking Cord can be had; wild and gift
> Pokémon of a Velmoran species are the Velmoran form. **Answers:** `hits` = one of its types is super effective on
> the next Warden's type, `immune` = it ignores that type (typing only, not moves). Legendaries are listed only where
> the game hands one out.

## Summary

| Badges held | Next Warden | Cap | New Pokémon | Of them evolutions | Total | Answers in total |
|---|---|---|---|---|---|---|
| 0 | Gym 1 Kaito Ren (Fighting, Ferrow's Landing) | 20 | 154 | 65 | 154 | 27 |
| 1 | Gym 2 Dorian Pell (Normal, Saltmere) | 30 | 152 | 78 | 306 | 27 |
| 2 | Gym 3 Tamsin Loom (Bug, Briarwick) | 35 | 137 | 62 | 443 | 107 |
| 3 | Gym 4 Marisol Reyes (Water, Ebbmouth) | 40 | 153 | 98 | 596 | 131 |
| 4 | Gym 5 Rook Calder (Electric, Lumen City) | 44 | 61 | 30 | 657 | 45 |
| 5 | Gym 6 Sahar Ostrand (Ground, Duneholt) | 48 | 35 | 18 | 692 | 306 |
| 6 | Gym 7 Corvin Mott (Poison, Mirefen) | 52 | 37 | 15 | 729 | 130 |
| 7 | Gym 8 Brann Holloway (Fire, Cindervault) | 56 | 28 | 10 | 757 | 218 |
| 8 | Gym 9 Juno Hale (Grass, Verdance) | 60 | 40 | 20 | 797 | 311 |
| 9 | Gym 10 Anja Sorrel (Ice, Rimeholt) | 64 | 16 | 5 | 813 | 210 |
| 10 | Gym 11 Odessa Gale (Flying, Skyreach) | 68 | 6 | 0 | 819 | 149 |
| 11 | Gym 12 Ilsa Marr (Psychic, Lucent) | 72 | 23 | 6 | 842 | 191 |
| 12 | Gym 13 Bastian Ore (Rock, Cragholm) | 76 | 8 | 2 | 850 | 391 |
| 13 | Gym 14 Ysolde Ashgrave (Ghost, Gravenmoor) | 80 | 12 | 2 | 862 | 227 |
| 14 | Gym 15 Magnus Strade (Steel, Cogsworth) | 83 | 5 | 0 | 867 | 181 |
| 15 | Gym 16 Nyx Calloway (Dark, Underveil) | 86 | 4 | 1 | 871 | 193 |
| 16 | Gym 17 Celestine Aubade (Fairy, Gloaming) | 88 | 3 | 0 | 874 | 130 |
| 17 | Gym 18 Sigrun Ashfall (Dragon, Wyrmrest) | 90 | 4 | 0 | 878 | 147 |
| 18 | Festival of Champions | 95 | 2 | 0 | 880 |  |
| 19 | post-game | 100 | 89 | 3 | 969 |  |

## 0 badges — before Gym 1: Kaito Ren (Fighting), cap 20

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
| Kecleon | Normal | 440 | event | Lantern Theatre prop room, Saltmere (battle, Lv 13; quest EL_LANTERNS) |  |  |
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
| Sudowoodo | Rock | 410 | event | Hale orchard, Windfall Row (the 'scarecrow') (battle, Lv 10; quest EL_SCARECROW) |  |  |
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
| Ambipom | Normal | 482 | evolution | from Aipom | HasMove DOUBLEHIT |  |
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
| Diggersby | Normal/Ground | 423 | evolution | from Bunnelby | Lv 20 |  |
| Drizzile | Water | 420 | evolution | from Sobble | Lv 16 |  |
| Dustox | Bug/Poison | 385 | evolution | from Cascoon | Lv 10 |  |
| Eldegoss | Grass | 460 | evolution | from Gossifleur | Lv 20 |  |
| Espeon | Psychic | 525 | evolution | from Eevee | HappinessDay | hits |
| Fletchinder | Fire/Flying | 382 | evolution | from Fletchling | Lv 17 | hits |
| Floragato | Grass | 410 | evolution | from Sprigatito | Lv 16 |  |
| Frogadier | Water | 405 | evolution | from Froakie | Lv 16 |  |
| Glaceon | Ice | 525 | evolution | from Eevee | LocationFlag IceRock |  |
| Grotle | Grass | 405 | evolution | from Turtwig | Lv 18 |  |
| Grovyle | Grass | 405 | evolution | from Treecko | Lv 16 |  |
| Gumshoos | Normal | 418 | evolution | from Yungoos | Lv 20 |  |
| Herdier | Normal | 370 | evolution | from Lillipup | Lv 16 |  |
| Ivysaur | Grass/Poison | 405 | evolution | from Bulbasaur | Lv 16 |  |
| Kricketune (Velmoran) | Bug/Steel | 384 | evolution | from Kricketot (Velmoran) | Lv 10 |  |
| Leafeon | Grass | 525 | evolution | from Eevee | LocationFlag MossRock |  |
| Linoone | Normal | 420 | evolution | from Zigzagoon | Lv 20 |  |
| Lopunny | Normal | 480 | evolution | from Buneary | Happiness |  |
| Luxio | Electric | 363 | evolution | from Shinx | Lv 15 |  |
| Marshtomp | Water/Ground | 405 | evolution | from Mudkip | Lv 16 |  |
| Mightyena | Dark | 420 | evolution | from Poochyena | Lv 18 |  |
| Monferno | Fire/Fighting | 405 | evolution | from Chimchar | Lv 14 |  |
| Mothim | Bug/Flying | 424 | evolution | from Burmy | Lv 20 | hits |
| Nidorina | Poison | 365 | evolution | from Nidoran♀ | Lv 16 |  |
| Nidorino | Poison | 365 | evolution | from Nidoran♂ | Lv 16 |  |
| Noctowl | Normal/Flying | 452 | evolution | from Hoothoot | Lv 20 | hits |
| Obstagoon | Dark/Normal | 520 | evolution | from Linoone | None |  |
| Oinkologne | Normal | 489 | evolution | from Lechonk | Lv 18 |  |
| Perrserker | Steel | 440 | evolution | from Meowth | None |  |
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
| Sylveon | Fairy | 525 | evolution | from Eevee | HappinessMoveType FAIRY | hits |
| Thievul | Dark | 455 | evolution | from Nickit | Lv 18 |  |
| Thwackey | Grass | 420 | evolution | from Grookey | Lv 16 |  |
| Torracat | Fire | 420 | evolution | from Litten | Lv 17 |  |
| Trumbeak | Normal/Flying | 355 | evolution | from Pikipek | Lv 14 | hits |
| Tsareena | Grass | 510 | evolution | from Steenee | HasMove STOMP |  |
| Umbreon | Dark | 525 | evolution | from Eevee | HappinessNight |  |
| Wartortle | Water | 405 | evolution | from Squirtle | Lv 16 |  |
| Wormadam | Bug/Grass | 424 | evolution | from Burmy | Lv 20 |  |

## 1 badge — before Gym 2: Dorian Pell (Normal), cap 30

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Applin | Grass/Dragon | 260 | wild | Windfall Row (grass, 4%, Lv 13-16, after Badge 1) |  |  |
| Aron | Steel/Rock | 330 | wild | Brinecut Mine B1F (cave, 4%, Lv 25-28) |  |  |
| Azurill | Normal/Fairy | 190 | wild | The Dyers' Ford (grass, 12%, Lv 23-26) |  |  |
| Basculin | Water | 460 | wild | The Dyers' Ford (Old Rod, 35%, Lv 23-26) |  |  |
| Bidoof | Normal | 250 | wild | The Dyers' Ford (grass, 10%, Lv 23-26) |  |  |
| Binacle | Rock/Water | 306 | wild | Lacecliff Walk (grass, 3%, Lv 13-16, after Badge 1) |  |  |
| Blipbug | Bug | 180 | wild | Gossamer Wood (grass, 8%, Lv 25-28) |  |  |
| Blitzle | Electric | 295 | wild | Thistledown Lea (grass, 4%, Lv 25-28) |  |  |
| Budew | Grass/Poison | 280 | wild | Gossamer Wood (grass, 4%, Lv 26-28) |  |  |
| Caterpie | Bug | 195 | wild | Gossamer Wood (grass, 12%, Lv 25-27) |  |  |
| Chinchou | Water/Electric | 330 | wild | Ferrow's Landing (Old Rod, 5%, Lv 13-16, after Badge 1) |  |  |
| Clamperl | Water | 345 | wild | Saltmere - Promenade & Market (Old Rod, 3%, Lv 13-16, after Badge 1) |  |  |
| Cottonee | Grass/Fairy | 280 | wild | The Dyers' Ford (grass, 14%, Lv 23-26) |  |  |
| Crabrawler | Fighting | 338 | wild | The Grey Saltings (grass, 12%, Lv 23-26) |  | hits |
| Diglett | Ground | 265 | wild | Brinecut Mine 1F (cave, 4%, Lv 23-26) |  |  |
| Doduo | Normal/Flying | 310 | wild | Thistledown Lea (grass, 12%, Lv 24-27) |  |  |
| Ducklett | Water/Flying | 305 | wild | The Dyers' Ford (grass, 8%, Lv 23-26) |  |  |
| Duskull | Ghost | 295 | wild | Thistledown Manor (cave, 15%, Lv 24-27) |  | immune |
| Flabébé | Fairy | 303 | wild | The Dyers' Ford (grass, 18%, Lv 23-26) |  |  |
| Foongus | Grass/Poison | 294 | wild | Gossamer Wood (grass (night), 10%, Lv 26-28) |  |  |
| Gastly | Ghost/Poison | 310 | wild | Thistledown Manor (cave, 12%, Lv 23-26) |  | immune |
| Goldeen (Velmoran) | Water/Ice | 320 | wild | The Dyers' Ford (Old Rod, 50%, Lv 23-26) |  |  |
| Greavard | Ghost | 290 | wild | Thistledown Manor (cave, 18%, Lv 23-26) |  | immune |
| Grubbin | Bug | 300 | wild | Gossamer Wood (grass, 4%, Lv 26-28) |  |  |
| Helioptile | Electric/Normal | 289 | wild | Marram Down (grass, 3%, Lv 13-16, after Badge 1) |  |  |
| Heracross | Bug/Fighting | 500 | wild | Gossamer Wood (Headbutt, 3%, Lv 27-28) |  | hits |
| Karrablast | Bug | 315 | wild | Gossamer Wood (Headbutt, 15%, Lv 26-28) |  |  |
| Machop | Fighting | 305 | wild | Brinecut Mine 1F (cave, 13%, Lv 24-27) |  | hits |
| Mankey | Fighting | 305 | wild | Thistledown Lea (grass, 8%, Lv 25-28) |  | hits |
| Mareep | Electric | 280 | wild | The Dyers' Ford (grass, 4%, Lv 23-26) |  |  |
| Mawile | Steel/Fairy | 380 | wild | Brinecut Mine B1F (cave, 12%, Lv 26-28) |  |  |
| Meditite | Fighting/Psychic | 280 | wild | Brinecut Mine 1F (cave, 8%, Lv 24-27) |  | hits |
| Misdreavus | Ghost | 435 | wild | Thistledown Manor (cave, 8%, Lv 24-27) |  | immune |
| Morelull | Grass/Fairy | 285 | wild | Gossamer Wood (grass (night), 10%, Lv 26-28) |  |  |
| Munchlax | Normal | 390 | wild | The Ferrymen's Mile (grass, 3%, Lv 13-16, after Badge 1) |  |  |
| Pancham | Fighting | 348 | wild | Thistledown Lea (grass, 6%, Lv 25-28) |  | hits |
| Patrat | Normal | 255 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Petilil | Grass | 280 | wild | Gossamer Wood (grass, 8%, Lv 26-28) |  |  |
| Phantump | Ghost/Grass | 309 | wild | Gossamer Wood (grass (night), 5%, Lv 27-28) |  | immune |
| Pinsir | Bug | 500 | wild | Gossamer Wood (Headbutt, 3%, Lv 27-28) |  |  |
| Poliwag | Water | 300 | wild | The Dyers' Ford (Old Rod, 15%, Lv 23-26) |  |  |
| Ponyta | Fire | 410 | wild | Thistledown Lea (grass, 4%, Lv 25-28) |  |  |
| Ponyta (form 1) | Psychic | 410 | event | The Glassed Orchard, after Badge 1 (battle, Lv 15; quest EL_GLASS_FOAL) |  |  |
| Purrloin | Dark | 281 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Ralts | Psychic/Fairy | 198 | event | End of the Saltmere breakwater, at night (gift, Lv 13; quest EL_SOUND_OF_SALTMERE) |  |  |
| Remoraid | Water | 300 | wild | The Grey Saltings (Old Rod, 50%, Lv 23-27) |  |  |
| Roggenrola | Rock | 280 | wild | Brinecut Mine 1F (cave, 4%, Lv 23-27) |  |  |
| Sableye | Dark/Ghost | 380 | wild | Brinecut Mine B1F (cave, 12%, Lv 26-28) |  | immune |
| Scatterbug | Bug | 200 | wild | Gossamer Wood (grass, 10%, Lv 25-27) |  |  |
| Seedot | Grass | 220 | wild | Gossamer Wood (grass, 5%, Lv 26-28) |  |  |
| Sentret | Normal | 215 | wild | The Dyers' Ford (grass, 10%, Lv 23-26) |  |  |
| Sewaddle | Bug/Grass | 310 | wild | Gossamer Wood (grass, 8%, Lv 26-28) |  |  |
| Shelmet | Bug | 305 | wild | Gossamer Wood (Headbutt, 15%, Lv 26-28) |  |  |
| Shroomish | Grass | 295 | wild | Gossamer Wood (grass, 8%, Lv 26-28) |  |  |
| Shuppet | Ghost | 295 | wild | Thistledown Manor (cave, 20%, Lv 23-26) |  | immune |
| Sinistea | Ghost | 308 | wild | Thistledown Manor (cave, 12%, Lv 24-27) |  | immune |
| Sizzlipede | Fire/Bug | 305 | wild | Gossamer Wood (grass, 3%, Lv 26-28) |  |  |
| Skiddo | Grass | 350 | wild | The Dyers' Ford (grass, 8%, Lv 23-26) |  |  |
| Smeargle | Normal | 250 | event | Lantern Theatre paint loft, Saltmere (gift, Lv 14; quest EL_PAINT_LOFT) |  |  |
| Snubbull | Fairy | 300 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Spearow | Normal/Flying | 262 | wild | Thistledown Lea (grass, 10%, Lv 24-27) |  |  |
| Stunky | Poison/Dark | 329 | wild | Thistledown Lea (grass (night), 10%, Lv 24-27) |  |  |
| Sunkern | Grass | 180 | wild | Thistledown Lea (grass, 12%, Lv 24-27) |  |  |
| Surskit | Bug/Water | 269 | wild | The Dyers' Ford (grass, 8%, Lv 23-26) |  |  |
| Teddiursa | Normal | 330 | wild | The Ferrymen's Mile (grass, 4%, Lv 13-16, after Badge 1) |  |  |
| Timburr | Fighting | 305 | wild | Brinecut Mine 1F (cave, 13%, Lv 24-27) |  | hits |
| Tympole | Water | 294 | wild | Thistledown Lea (Old Rod, 5%, Lv 24-27) |  |  |
| Varoom | Steel/Poison | 300 | wild | Brinecut Mine 1F (cave, 8%, Lv 24-27) |  |  |
| Venonat | Bug/Poison | 305 | wild | Gossamer Wood (grass (night), 15%, Lv 26-28) |  |  |
| Weedle | Bug/Poison | 195 | wild | Gossamer Wood (grass, 12%, Lv 25-27) |  |  |
| Whismur | Normal | 240 | wild | Brinecut Mine 1F (cave, 15%, Lv 23-26) |  |  |
| Woobat | Psychic/Flying | 323 | wild | Brinecut Mine 1F (cave, 13%, Lv 23-26) |  |  |
| Zorua | Dark | 330 | wild | The Ferrymen's Mile (grass (night), 4%, Lv 13-16, after Badge 1) |  |  |
| Zubat | Poison/Flying | 245 | wild | Brinecut Mine 1F (cave, 18%, Lv 23-26) |  |  |
| Ampharos | Electric | 510 | evolution | from Flaaffy | Lv 30 |  |
| Ariados | Bug/Poison | 400 | evolution | from Spinarak | Lv 22 |  |
| Azumarill | Water/Fairy | 420 | evolution | from Marill | Lv 18 |  |
| Basculegion | Water/Ghost | 530 | evolution | from Basculin | None | immune |
| Beedrill | Bug/Poison | 395 | evolution | from Kakuna | Lv 10 |  |
| Bibarel | Normal/Water | 410 | evolution | from Bidoof | Lv 15 |  |
| Boldore | Rock | 390 | evolution | from Roggenrola | Lv 25 |  |
| Breloom | Grass/Fighting | 460 | evolution | from Shroomish | Lv 23 | hits |
| Butterfree | Bug/Flying | 395 | evolution | from Metapod | Lv 10 |  |
| Centiskorch | Fire/Bug | 525 | evolution | from Sizzlipede | Lv 28 |  |
| Charjabug | Bug/Electric | 400 | evolution | from Grubbin | Lv 20 |  |
| Cherrim | Grass | 450 | evolution | from Cherubi | Lv 25 |  |
| Crabominable | Fighting/Ice | 478 | evolution | from Crabrawler | LocationFlag IceRock | hits |
| Crawdaunt | Water/Dark | 468 | evolution | from Corphish | Lv 30 |  |
| Crobat | Poison/Flying | 535 | evolution | from Golbat | Happiness |  |
| Dachsbun | Fairy | 477 | evolution | from Fidough | Lv 26 |  |
| Dolliv | Grass/Normal | 354 | evolution | from Smoliv | Lv 25 |  |
| Dottler | Bug/Psychic | 335 | evolution | from Blipbug | Lv 10 |  |
| Dubwool | Normal | 490 | evolution | from Wooloo | Lv 24 |  |
| Dugtrio | Ground | 425 | evolution | from Diglett | Lv 26 |  |
| Fearow | Normal/Flying | 442 | evolution | from Spearow | Lv 20 |  |
| Feraligatr | Water | 530 | evolution | from Croconaw | Lv 30 |  |
| Flaaffy | Electric | 365 | evolution | from Mareep | Lv 15 |  |
| Floette | Fairy | 371 | evolution | from Flabébé | Lv 19 |  |
| Furret | Normal | 415 | evolution | from Sentret | Lv 15 |  |
| Gardevoir | Psychic/Fairy | 518 | evolution | from Kirlia | Lv 30 |  |
| Gastrodon | Water/Ground | 475 | evolution | from Shellos | Lv 30 |  |
| Gloom | Grass/Poison | 395 | evolution | from Oddish | Lv 21 |  |
| Golbat | Poison/Flying | 455 | evolution | from Zubat | Lv 22 |  |
| Granbull | Fairy | 450 | evolution | from Snubbull | Lv 23 |  |
| Greedent | Normal | 460 | evolution | from Skwovet | Lv 24 |  |
| Gurdurr | Fighting | 405 | evolution | from Timburr | Lv 25 | hits |
| Haunter | Ghost/Poison | 405 | evolution | from Gastly | Lv 25 | immune |
| Houndstone | Ghost | 488 | evolution | from Greavard | Lv 30 | immune |
| Jumpluff | Grass/Flying | 460 | evolution | from Skiploom | Lv 27 |  |
| Kakuna | Bug/Poison | 205 | evolution | from Weedle | Lv 7 |  |
| Kingler | Water | 475 | evolution | from Krabby | Lv 28 |  |
| Kirlia | Psychic/Fairy | 278 | evolution | from Ralts | Lv 20 |  |
| Lanturn | Water/Electric | 460 | evolution | from Chinchou | Lv 27 |  |
| Leavanny | Bug/Grass | 500 | evolution | from Swadloon | Happiness |  |
| Liepard | Dark | 446 | evolution | from Purrloin | Lv 20 |  |
| Lokix | Bug/Dark | 450 | evolution | from Nymble | Lv 24 |  |
| Loudred | Normal | 360 | evolution | from Whismur | Lv 20 |  |
| Luxray | Electric | 523 | evolution | from Luxio | Lv 30 |  |
| Machoke | Fighting | 405 | evolution | from Machop | Lv 28 | hits |
| Marill | Water/Fairy | 250 | evolution | from Azurill | Happiness |  |
| Masquerain | Bug/Flying | 454 | evolution | from Surskit | Lv 22 |  |
| Maushold | Normal | 470 | evolution | from Tandemaus | Lv 25 |  |
| Metapod | Bug | 205 | evolution | from Caterpie | Lv 7 |  |
| Naclstack | Rock | 355 | evolution | from Nacli | Lv 24 |  |
| Nidoking | Poison/Ground | 505 | evolution | from Nidorino | Moonstone |  |
| Nidoqueen | Poison/Ground | 505 | evolution | from Nidorina | Moonstone |  |
| Nuzleaf | Grass/Dark | 340 | evolution | from Seedot | Lv 14 |  |
| Octillery | Water | 480 | evolution | from Remoraid | Lv 25 |  |
| Orbeetle | Bug/Psychic | 505 | evolution | from Dottler | Lv 30 |  |
| Palpitoad | Water/Ground | 384 | evolution | from Tympole | Lv 25 |  |
| Pelipper | Water/Flying | 440 | evolution | from Wingull | Lv 25 |  |
| Persian | Normal | 440 | evolution | from Meowth | Lv 28 |  |
| Poliwhirl | Water | 385 | evolution | from Poliwag | Lv 25 |  |
| Primeape | Fighting | 455 | evolution | from Mankey | Lv 28 | hits |
| Ribombee | Bug/Fairy | 464 | evolution | from Cutiefly | Lv 25 |  |
| Roselia | Grass/Poison | 400 | evolution | from Budew | HappinessDay |  |
| Shiinotic | Grass/Fairy | 405 | evolution | from Morelull | Lv 24 |  |
| Snorlax | Normal | 540 | evolution | from Munchlax | Happiness |  |
| Spewpa | Bug | 213 | evolution | from Scatterbug | Lv 9 |  |
| Swadloon | Bug/Grass | 380 | evolution | from Sewaddle | Lv 20 |  |
| Swoobat | Psychic/Flying | 425 | evolution | from Woobat | Happiness |  |
| Tentacruel | Water/Poison | 515 | evolution | from Tentacool | Lv 30 |  |
| Toucannon | Normal/Flying | 485 | evolution | from Trumbeak | Lv 28 |  |
| Tranquill | Normal/Flying | 358 | evolution | from Pidove | Lv 21 |  |
| Ursaring | Normal | 500 | evolution | from Teddiursa | Lv 30 |  |
| Vespiquen | Bug/Flying | 474 | evolution | from Combee | Lv 21 |  |
| Vikavolt | Bug/Electric | 500 | evolution | from Charjabug | LocationFlag Magnetic |  |
| Vivillon | Bug/Flying | 411 | evolution | from Spewpa | Lv 12 |  |
| Watchog | Normal | 420 | evolution | from Patrat | Lv 20 |  |
| Wugtrio | Water | 425 | evolution | from Wiglett | Lv 26 |  |
| Zebstrika | Electric | 497 | evolution | from Blitzle | Lv 27 |  |
| Zoroark | Dark | 510 | evolution | from Zorua | Lv 30 |  |

## 2 badges — before Gym 3: Tamsin Loom (Bug), cap 35

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Audino | Normal | 445 | wild | The Rehearsal (grass, 10%, Lv 30-33) |  |  |
| Bergmite | Ice | 304 | wild | Frostwick Pass (grass, 10%, Lv 28-32) |  |  |
| Cacnea | Grass | 335 | wild | Marram Down (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Castform | Normal | 420 | wild | The Rehearsal (grass, 5%, Lv 31-33) |  |  |
| Cetoddle | Ice | 334 | wild | Frostflat Causeway (grass, 8%, Lv 27-30) |  |  |
| Charcadet | Fire | 255 | event | Ferrow Lighthouse lamp room (Hesper keeps it by the lamp until you hold two badges) (gift, Lv 18; quest ZE_FORM_7B) |  | hits |
| Chatot | Normal/Flying | 411 | wild | Gullcry Cliffs (grass, 6%, Lv 29-32) |  | hits |
| Clobbopus | Fighting | 310 | wild | Gullcry Caves 1F (cave, 8%, Lv 28-32) |  |  |
| Corsola | Water/Rock | 410 | wild | Gullcry Caves 1F (cave, 8%, Lv 28-32) |  | hits |
| Cramorant | Flying/Water | 475 | wild | Gullcry Cliffs (grass, 8%, Lv 29-32) |  | hits |
| Cryogonal | Ice | 515 | wild | Rimewood Glade (grass, 3%, Lv 32) |  |  |
| Cubchoo | Ice | 305 | wild | Frostwick Pass (grass, 14%, Lv 28-32) |  |  |
| Deerling | Normal/Grass | 335 | wild | Gossamer Deepwood (grass, 12%, Lv 29-31) |  |  |
| Delibird | Ice/Flying | 330 | wild | Frostwick Pass (grass, 10%, Lv 28-32) |  | hits |
| Dewpider | Water/Bug | 269 | wild | Cocoonfall Hollow (grass, 13%, Lv 29-32) |  |  |
| Ditto | Normal | 288 | wild | The Rehearsal (grass, 12%, Lv 30-33) |  |  |
| Drilbur | Ground | 328 | wild | Brinecut Mine 1F (cave, 4%, Lv 17-20, after Badge 2) |  |  |
| Dunsparce | Normal | 415 | wild | Frostflat Causeway (grass, 8%, Lv 27-30) |  |  |
| Durant | Bug/Steel | 484 | wild | Cocoonfall Hollow (grass, 8%, Lv 30-32) |  |  |
| Eiscue | Ice | 470 | wild | Rimewood Glade (grass, 5%, Lv 30-32) |  |  |
| Emolga | Electric/Flying | 428 | wild | Rimewood Glade (grass (night), 5%, Lv 29-31) |  | hits |
| Farfetch'd | Normal/Flying | 377 | wild | The Ferrymen's Mile (grass, 4%, Lv 17-20, after Badge 2) |  | hits |
| Finizen | Water | 315 | wild | Saltmere - Promenade & Market (Old Rod, 3%, Lv 17-20, after Badge 2) |  |  |
| Furfrou | Normal | 472 | wild | The Rehearsal (grass, 5%, Lv 31-33) |  |  |
| Geodude | Rock/Ground | 300 | wild | Brinecut Mine 1F (Rock Smash, 5%, Lv 25-29) |  | hits |
| Girafarig | Normal/Psychic | 455 | wild | The Rehearsal (grass, 5%, Lv 31-33) |  |  |
| Glameow | Normal | 310 | wild | Frostflat Causeway (grass, 12%, Lv 27-30) |  |  |
| Indeedee | Psychic/Normal | 475 | wild | The Rehearsal (grass, 5%, Lv 31-33) |  |  |
| Joltik | Bug/Electric | 319 | wild | Cocoonfall Hollow (grass, 5%, Lv 29-32) |  |  |
| Kangaskhan | Normal | 490 | wild | Frostflat Causeway (grass, 2%, Lv 29-31) |  |  |
| Klawf | Rock | 450 | wild | Brinecut Mine 1F (Rock Smash, 5%, Lv 27-29) |  | hits |
| Larvesta | Bug/Fire | 360 | wild | Cocoonfall Hollow (grass, 2%, Lv 31-32) |  | hits |
| Ledyba (Velmoran) | Bug/Fighting | 265 | wild | Gossamer Deepwood (grass, 12%, Lv 29-31) |  |  |
| Litwick | Ghost/Fire | 275 | wild | Thistledown Manor (cave, 3%, Lv 17-20, after Badge 2) |  | hits |
| Luvdisc | Water | 330 | wild | Ferrow's Landing (Old Rod, 3%, Lv 17-20, after Badge 2) |  |  |
| Magikarp | Water | 200 | wild | Frostwick (Old Rod, 50%, Lv 27-32) |  |  |
| Mareanie | Poison/Water | 305 | wild | Gullcry Caves B1F (cave, 10%, Lv 30-33) |  |  |
| Miltank | Normal | 490 | wild | Frostflat Causeway (grass, 5%, Lv 28-31) |  |  |
| Mime Jr. | Psychic/Fairy | 310 | wild | The Rehearsal (grass, 8%, Lv 30-33) |  |  |
| Murkrow (Velmoran) | Steel/Dark | 405 | wild | The Ferrymen's Mile (grass (night), 3%, Lv 17-20, after Badge 2) |  |  |
| Nincada | Bug/Ground | 266 | wild | Gossamer Deepwood (grass, 4%, Lv 29-31) |  |  |
| Nosepass | Rock | 375 | wild | Brinecut Mine B1F (cave, 3%, Lv 17-20, after Badge 2) |  | hits |
| Onix | Rock/Ground | 385 | wild | Brinecut Mine B1F (cave, 3%, Lv 17-20, after Badge 2) |  | hits |
| Oricorio | Fire/Flying | 476 | wild | Gullcry Cliffs (grass, 8%, Lv 29-32) |  | hits |
| Paras | Bug/Grass | 285 | wild | Gossamer Deepwood (grass, 12%, Lv 29-31) |  |  |
| Porygon | Normal | 395 | wild | The Rehearsal (grass, 5%, Lv 31-33) |  |  |
| Pyukumuku | Water | 410 | wild | Lacecliff Walk (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Rellor | Bug | 270 | wild | Gossamer Deepwood (grass, 11%, Lv 29-31) |  |  |
| Scyther | Bug/Flying | 500 | wild | Gossamer Deepwood (grass, 5%, Lv 30-32) |  | hits |
| Seel | Water | 325 | wild | Gullcry Caves 1F (cave, 10%, Lv 28-32) |  |  |
| Shuckle | Bug/Rock | 505 | wild | Brinecut Mine 1F (Rock Smash, 15%, Lv 26-29) |  | hits |
| Skitty | Normal | 260 | wild | Frostflat Causeway (grass, 8%, Lv 27-30) |  |  |
| Skorupi | Poison/Bug | 330 | wild | Cocoonfall Hollow (grass, 10%, Lv 29-32) |  |  |
| Slowpoke | Water/Psychic | 315 | wild | Gullcry Caves 1F (cave, 9%, Lv 28-32) |  |  |
| Smoochum | Ice/Psychic | 305 | wild | Frostwick Pass (grass (night), 14%, Lv 28-32) |  |  |
| Sneasel | Dark/Ice | 430 | wild | Rimewood Path (grass (night), 3%, Lv 30-32) |  |  |
| Snom | Ice/Bug | 185 | wild | Cocoonfall Hollow (grass, 12%, Lv 29-32) |  |  |
| Snorunt | Ice | 300 | wild | Frostwick Pass (grass, 16%, Lv 28-31) |  |  |
| Snover | Grass/Ice | 334 | wild | The Wolfsrime (grass, 14%, Lv 28-32) |  |  |
| Spheal | Ice/Water | 290 | wild | Frostflat Causeway (grass, 10%, Lv 27-30) |  |  |
| Spinda | Normal | 360 | wild | Frostflat Causeway (grass, 8%, Lv 27-30) |  |  |
| Spritzee | Fairy | 341 | wild | Rimewood Glade (grass, 8%, Lv 29-32) |  |  |
| Stantler | Normal | 465 | wild | Frostwick Pass (grass, 6%, Lv 30-32) |  |  |
| Swablu | Normal/Flying | 310 | wild | Spinners' Rise (grass, 10%, Lv 27-30) |  | hits |
| Swinub | Ice/Ground | 250 | wild | Spinners' Rise (grass, 4%, Lv 28-30) |  |  |
| Taillow | Normal/Flying | 270 | wild | Gullcry Cliffs (grass, 8%, Lv 28-31) |  | hits |
| Tauros | Normal | 490 | wild | Spinners' Rise (grass, 5%, Lv 29-31) |  |  |
| Tinkatink | Fairy/Steel | 297 | wild | Brinecut Mine B1F (cave, 3%, Lv 17-20, after Badge 2) |  |  |
| Tynamo | Electric | 275 | wild | Gullcry Caves B1F (cave, 4%, Lv 30-33) |  |  |
| Vanillite | Ice | 305 | wild | Frostwick Pass (grass, 10%, Lv 28-32) |  |  |
| Venipede | Bug/Poison | 260 | wild | Gossamer Wood (grass, 3%, Lv 17-20, after Badge 2) |  |  |
| Wimpod | Bug/Water | 230 | wild | Gullcry Caves 1F (cave, 10%, Lv 28-32) |  |  |
| Wishiwashi | Water | 175 | wild | Gullcry Cliffs (Old Rod, 20%, Lv 28-32) |  |  |
| Wooper | Water/Ground | 210 | wild | Gullcry Cliffs (grass, 4%, Lv 28-31) |  |  |
| Yanma | Bug/Flying | 390 | wild | Gossamer Deepwood (grass, 12%, Lv 29-31) |  | hits |
| Altaria | Dragon/Flying | 490 | evolution | from Swablu | Lv 35 | hits |
| Araquanid | Water/Bug | 454 | evolution | from Dewpider | Lv 22 |  |
| Arboliva | Grass/Normal | 510 | evolution | from Dolliv | Lv 35 |  |
| Cacturne | Grass/Dark | 475 | evolution | from Cacnea | Lv 32 |  |
| Cetitan | Ice | 521 | evolution | from Cetoddle | Icestone |  |
| Cinderace | Fire | 530 | evolution | from Raboot | Lv 35 | hits |
| Clodsire | Poison/Ground | 430 | evolution | from Wooper | None |  |
| Coalossal | Rock/Fire | 510 | evolution | from Carkol | Lv 34 | hits |
| Crustle | Bug/Rock | 485 | evolution | from Dwebble | Lv 34 | hits |
| Cursola | Ghost | 510 | evolution | from Corsola | None |  |
| Decidueye | Grass/Ghost | 530 | evolution | from Dartrix | Lv 34 |  |
| Delcatty | Normal | 400 | evolution | from Skitty | Moonstone |  |
| Dewgong | Water/Ice | 475 | evolution | from Seel | Lv 34 |  |
| Dodrio | Normal/Flying | 470 | evolution | from Doduo | Lv 31 | hits |
| Excadrill | Ground/Steel | 508 | evolution | from Drilbur | Lv 31 |  |
| Forretress | Bug/Steel | 465 | evolution | from Pineco | Lv 31 |  |
| Frosmoth | Ice/Bug | 475 | evolution | from Snom | HappinessNight |  |
| Gogoat | Grass | 531 | evolution | from Skiddo | Lv 32 |  |
| Golisopod | Bug/Water | 530 | evolution | from Wimpod | Lv 30 |  |
| Grapploct | Fighting | 480 | evolution | from Clobbopus | HasMove TAUNT |  |
| Graveler | Rock/Ground | 390 | evolution | from Geodude | Lv 25 | hits |
| Gyarados | Water/Flying | 540 | evolution | from Magikarp | Lv 20 | hits |
| Incineroar | Fire/Dark | 530 | evolution | from Torracat | Lv 34 | hits |
| Inteleon | Water | 530 | evolution | from Drizzile | Lv 35 |  |
| Jynx | Ice/Psychic | 455 | evolution | from Smoochum | Lv 30 |  |
| Lairon | Steel/Rock | 430 | evolution | from Aron | Lv 32 | hits |
| Ledian (Velmoran) | Bug/Fighting | 390 | evolution | from Ledyba (Velmoran) | Lv 18 |  |
| Lumineon | Water | 460 | evolution | from Finneon | Lv 31 |  |
| Mamoswine | Ice/Ground | 530 | evolution | from Piloswine | HasMove ANCIENTPOWER |  |
| Meganium | Grass | 525 | evolution | from Bayleef | Lv 32 |  |
| Mr. Mime | Psychic/Fairy | 460 | evolution | from Mime Jr. | HasMove MIMIC |  |
| Mr. Rime | Ice/Psychic | 520 | evolution | from Mr. Mime | None |  |
| Ninjask | Bug/Flying | 456 | evolution | from Nincada | Lv 20 | hits |
| Pangoro | Fighting/Dark | 495 | evolution | from Pancham | Lv 32 |  |
| Parasect | Bug/Grass | 405 | evolution | from Paras | Lv 24 |  |
| Piloswine | Ice/Ground | 450 | evolution | from Swinub | Lv 33 |  |
| Primarina | Water/Fairy | 530 | evolution | from Brionne | Lv 34 |  |
| Probopass | Rock/Steel | 525 | evolution | from Nosepass | LocationFlag Magnetic | hits |
| Pyroar | Fire/Normal | 507 | evolution | from Litleo | Lv 35 | hits |
| Quagsire | Water/Ground | 430 | evolution | from Wooper | Lv 20 |  |
| Rillaboom | Grass | 530 | evolution | from Thwackey | Lv 35 |  |
| Sawsbuck | Normal/Grass | 475 | evolution | from Deerling | Lv 34 |  |
| Scolipede | Bug/Poison | 485 | evolution | from Whirlipede | Lv 30 |  |
| Seadra | Water | 440 | evolution | from Horsea | Lv 32 |  |
| Seaking (Velmoran) | Water/Ice | 450 | evolution | from Goldeen (Velmoran) | Lv 33 |  |
| Sealeo | Ice/Water | 410 | evolution | from Spheal | Lv 32 |  |
| Shedinja | Bug/Ghost | 236 | evolution | from Nincada | Lv 20 |  |
| Sirfetch'd | Fighting | 507 | evolution | from Farfetch'd | None |  |
| Skuntank | Poison/Dark | 479 | evolution | from Stunky | Lv 34 |  |
| Sneasler | Fighting/Poison | 510 | evolution | from Sneasel | None |  |
| Stoutland | Normal | 500 | evolution | from Herdier | Lv 32 |  |
| Swanna | Water/Flying | 473 | evolution | from Ducklett | Lv 35 | hits |
| Swellow | Normal/Flying | 455 | evolution | from Taillow | Lv 22 | hits |
| Talonflame | Fire/Flying | 499 | evolution | from Fletchinder | Lv 35 | hits |
| Tinkatuff | Fairy/Steel | 380 | evolution | from Tinkatink | Lv 24 |  |
| Torterra | Grass/Ground | 525 | evolution | from Grotle | Lv 32 |  |
| Unfezant | Normal/Flying | 488 | evolution | from Tranquill | Lv 32 | hits |
| Vanillish | Ice | 395 | evolution | from Vanillite | Lv 35 |  |
| Venomoth | Bug/Poison | 450 | evolution | from Venonat | Lv 31 |  |
| Venusaur | Grass/Poison | 525 | evolution | from Ivysaur | Lv 32 |  |
| Whirlipede | Bug/Poison | 360 | evolution | from Venipede | Lv 22 |  |
| Yanmega | Bug/Flying | 515 | evolution | from Yanma | HasMove ANCIENTPOWER | hits |

## 3 badges — before Gym 4: Marisol Reyes (Water), cap 40

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Absol | Dark | 465 | wild | Frostwick Pass (grass, 2%, Lv 21-24, after Badge 3) |  |  |
| Alomomola | Water | 470 | wild | Ebb Hollow (grass, 5%, Lv 37-39) |  |  |
| Arrokuda | Water | 280 | wild | Ferrow's Landing (Good Rod, 25%, Lv 19) |  |  |
| Barboach | Water/Ground | 288 | wild | The Dyers' Ford (Good Rod, 5%, Lv 29) |  |  |
| Bombirdier | Flying/Dark | 485 | event | The egg ledges of the Gullcry Cliffs (boss, Lv 24; quest IS_EGG_THIEF) |  |  |
| Bronzor (Velmoran) | Ghost/Psychic | 300 | wild | Brinecut Mine 1F (cave, 3%, Lv 21-24, after Badge 3) |  |  |
| Bruxish | Water/Psychic | 475 | wild | Ebb Hollow (grass, 5%, Lv 37-39) |  |  |
| Buizel | Water | 330 | wild | The Reedholms (grass, 12%, Lv 32-36) |  |  |
| Carvanha | Water/Dark | 305 | wild | Saltmere - Promenade & Market (Good Rod, 25%, Lv 19) |  |  |
| Chewtle | Water | 284 | wild | Ferrow's Landing (Good Rod, 25%, Lv 19) |  |  |
| Clauncher | Water | 330 | wild | Gullcry Cliffs (Good Rod, 25%, Lv 30-34) |  |  |
| Corsola (form 1) | Ghost | 410 | event | Ebb Hollow, over the last boundary stone by the eel-weir (Bleed) (battle, Lv 24; quest IS_EBB_HOLLOW) |  |  |
| Croagunk | Poison/Fighting | 300 | wild | The Reedholms (grass, 10%, Lv 33-37) |  |  |
| Cufant | Steel | 330 | wild | Sluiceworks Turbine Hall (cave, 10%, Lv 36-39) |  |  |
| Dedenne | Electric/Fairy | 431 | wild | The Icefall Locks (grass, 6%, Lv 34-38) |  | hits |
| Elekid | Electric | 360 | wild | Sluiceworks Turbine Hall (cave, 5%, Lv 36-39) |  | hits |
| Feebas | Water | 200 | wild | Ebb Hollow (grass, 5%, Lv 36-39) |  |  |
| Ferroseed | Grass/Steel | 305 | wild | Voltaic Sluiceworks (cave, 10%, Lv 34-38) |  | hits |
| Flamigo | Flying/Fighting | 500 | wild | Gullcry Cliffs (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Fomantis | Grass | 250 | wild | Gossamer Deepwood (grass, 3%, Lv 21-24, after Badge 3) |  | hits |
| Frillish | Water/Ghost | 335 | wild | Ebb Hollow (grass, 10%, Lv 36-39) |  |  |
| Glimmet | Rock/Poison | 350 | wild | Brinecut Mine 1F (cave, 3%, Lv 21-24, after Badge 3) |  |  |
| Grimer | Poison | 325 | wild | Voltaic Sluiceworks (cave, 8%, Lv 34-38) |  |  |
| Hawlucha | Fighting/Flying | 500 | wild | The Ferrymen's Mile (grass, 2%, Lv 21-24, after Badge 3) |  |  |
| Honedge | Steel/Ghost | 325 | wild | Thistledown Manor (cave, 3%, Lv 21-24, after Badge 3) |  |  |
| Impidimp | Dark/Fairy | 265 | wild | The Rehearsal (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Klink | Steel | 300 | wild | The Arc-Lamp Mile (grass, 10%, Lv 35-38) |  |  |
| Koffing | Poison | 340 | wild | Voltaic Sluiceworks (cave, 8%, Lv 34-38) |  |  |
| Lotad | Water/Grass | 220 | wild | Gossamer Deepwood (Good Rod, 10%, Lv 30-34) |  | hits |
| Magnemite | Electric/Steel | 325 | wild | The Icefall Locks (grass, 10%, Lv 34-38) |  | hits |
| Mantyke | Water/Flying | 345 | wild | Saltmere - Promenade & Market (Good Rod, 3%, Lv 21-24, after Badge 3) |  |  |
| Maractus | Grass | 461 | wild | Marram Down (grass, 3%, Lv 21-24, after Badge 3) |  | hits |
| Milcery | Fairy | 270 | wild | Rimewood Glade (grass, 3%, Lv 21-24, after Badge 3) |  |  |
| Minun | Electric | 405 | wild | The Icefall Locks (grass, 4%, Lv 34-38) |  | hits |
| Orthworm | Steel | 480 | wild | Sluiceworks Turbine Hall (cave, 10%, Lv 36-39) |  |  |
| Pachirisu | Electric | 405 | wild | The Icefall Locks (grass, 6%, Lv 34-38) |  | hits |
| Pawmi | Electric | 240 | wild | The Icefall Locks (grass, 10%, Lv 34-37) |  | hits |
| Plusle | Electric | 405 | wild | The Icefall Locks (grass, 4%, Lv 34-38) |  | hits |
| Psyduck | Water | 320 | wild | The Reedholms (grass, 14%, Lv 32-36) |  |  |
| Qwilfish | Water/Poison | 440 | wild | Gullcry Caves 1F (Good Rod, 15%, Lv 32-34) |  |  |
| Rotom | Electric/Ghost | 440 | static | Sluiceworks Turbine Hall (one-off wild battle) |  | hits |
| Shellder | Water | 305 | wild | Lacecliff Walk (Good Rod, 15%, Lv 19) |  |  |
| Skrelp | Poison/Water | 320 | wild | The Grey Saltings (Good Rod, 15%, Lv 29) |  |  |
| Staryu | Water | 340 | wild | Ferrow's Landing (Good Rod, 5%, Lv 19) |  |  |
| Stunfisk | Ground/Electric | 471 | wild | The Reedholms (Good Rod, 5%, Lv 34-39) |  | hits |
| Tadbulb | Electric | 272 | wild | The Icefall Locks (grass, 6%, Lv 34-38) |  | hits |
| Tangela | Grass | 435 | wild | Gossamer Deepwood (grass, 3%, Lv 21-24, after Badge 3) |  | hits |
| Toedscool | Ground/Grass | 335 | wild | Windfall Row (grass, 4%, Lv 21-24, after Badge 3) |  | hits |
| Togedemaru | Electric/Steel | 435 | wild | The Icefall Locks (grass, 6%, Lv 35-38) |  | hits |
| Toxel | Electric/Poison | 242 | wild | Voltaic Sluiceworks (cave, 8%, Lv 34-38) |  | hits |
| Trubbish | Poison | 329 | wild | Voltaic Sluiceworks (cave, 8%, Lv 34-38) |  |  |
| Voltorb | Electric | 330 | wild | The Icefall Locks (grass, 8%, Lv 34-38) |  | hits |
| Wailmer | Water | 400 | event | Ebbmouth Harbour (gift, Lv 32; quest None) |  |  |
| Wattrel | Electric/Flying | 280 | wild | The Icefall Locks (grass, 10%, Lv 34-37) |  | hits |
| Yamper | Electric | 270 | wild | The Icefall Locks (grass, 8%, Lv 34-37) |  | hits |
| Abomasnow | Grass/Ice | 494 | evolution | from Snover | Lv 40 | hits |
| Accelgor | Bug | 495 | evolution | from Shelmet | Linking Cord |  |
| Amoonguss | Grass/Poison | 464 | evolution | from Foongus | Lv 39 | hits |
| Avalugg | Ice | 514 | evolution | from Bergmite | Lv 37 |  |
| Banette | Ghost | 455 | evolution | from Shuppet | Lv 37 |  |
| Barbaracle | Rock/Water | 500 | evolution | from Binacle | Lv 39 |  |
| Barraskewda | Water | 490 | evolution | from Arrokuda | Lv 26 |  |
| Beartic | Ice | 505 | evolution | from Cubchoo | Lv 37 |  |
| Bellibolt | Electric | 495 | evolution | from Tadbulb | Thunderstone | hits |
| Blastoise | Water | 530 | evolution | from Wartortle | Lv 36 |  |
| Blaziken | Fire/Fighting | 530 | evolution | from Combusken | Lv 36 |  |
| Boltund | Electric | 490 | evolution | from Yamper | Lv 25 | hits |
| Bronzong (Velmoran) | Ghost/Psychic | 500 | evolution | from Bronzor (Velmoran) | Lv 33 |  |
| Charizard | Fire/Flying | 534 | evolution | from Charmeleon | Lv 36 |  |
| Chesnaught | Grass/Fighting | 530 | evolution | from Quilladin | Lv 36 | hits |
| Clawitzer | Water | 500 | evolution | from Clauncher | Lv 37 |  |
| Cloyster | Water/Ice | 525 | evolution | from Shellder | Waterstone |  |
| Conkeldurr | Fighting | 505 | evolution | from Gurdurr | Linking Cord |  |
| Copperajah | Steel | 500 | evolution | from Cufant | Lv 34 |  |
| Corviknight | Flying/Steel | 495 | evolution | from Corvisquire | Lv 38 |  |
| Delphox | Fire/Psychic | 534 | evolution | from Braixen | Lv 36 |  |
| Doublade | Steel/Ghost | 448 | evolution | from Honedge | Lv 35 |  |
| Drapion | Poison/Dark | 500 | evolution | from Skorupi | Lv 40 |  |
| Drednaw | Water/Rock | 485 | evolution | from Chewtle | Lv 22 |  |
| Dusclops | Ghost | 455 | evolution | from Duskull | Lv 37 |  |
| Eelektrik | Electric | 405 | evolution | from Tynamo | Lv 39 | hits |
| Eelektross | Electric | 515 | evolution | from Eelektrik | Thunderstone | hits |
| Electabuzz | Electric | 490 | evolution | from Elekid | Lv 30 | hits |
| Electrode | Electric | 490 | evolution | from Voltorb | Lv 30 | hits |
| Emboar | Fire/Fighting | 528 | evolution | from Pignite | Lv 36 |  |
| Empoleon | Water/Steel | 530 | evolution | from Prinplup | Lv 36 |  |
| Escavalier | Bug/Steel | 495 | evolution | from Karrablast | Linking Cord |  |
| Exploud | Normal | 490 | evolution | from Loudred | Lv 40 |  |
| Ferrothorn | Grass/Steel | 489 | evolution | from Ferroseed | Lv 40 | hits |
| Flareon | Fire | 525 | evolution | from Eevee | Firestone |  |
| Floatzel | Water | 495 | evolution | from Buizel | Lv 26 |  |
| Galvantula | Bug/Electric | 472 | evolution | from Joltik | Lv 36 | hits |
| Garbodor | Poison | 474 | evolution | from Trubbish | Lv 36 |  |
| Garganacl | Rock | 500 | evolution | from Naclstack | Lv 38 |  |
| Gengar | Ghost/Poison | 500 | evolution | from Haunter | Linking Cord |  |
| Gigalith | Rock | 515 | evolution | from Boldore | Linking Cord |  |
| Glimmora | Rock/Poison | 525 | evolution | from Glimmet | Lv 35 |  |
| Golduck | Water | 500 | evolution | from Psyduck | Lv 33 |  |
| Golem | Rock/Ground | 495 | evolution | from Graveler | Linking Cord |  |
| Greninja | Water/Dark | 530 | evolution | from Frogadier | Lv 36 |  |
| Infernape | Fire/Fighting | 534 | evolution | from Monferno | Lv 36 |  |
| Jellicent | Water/Ghost | 480 | evolution | from Frillish | Lv 40 |  |
| Jolteon | Electric | 525 | evolution | from Eevee | Thunderstone | hits |
| Kilowattrel | Electric/Flying | 490 | evolution | from Wattrel | Lv 25 | hits |
| Klang | Steel | 440 | evolution | from Klink | Lv 38 |  |
| Lombre | Water/Grass | 340 | evolution | from Lotad | Lv 14 | hits |
| Ludicolo | Water/Grass | 480 | evolution | from Lombre | Waterstone | hits |
| Lurantis | Grass | 480 | evolution | from Fomantis | Lv 34 | hits |
| Machamp | Fighting | 505 | evolution | from Machoke | Linking Cord |  |
| Magneton | Electric/Steel | 465 | evolution | from Magnemite | Lv 30 | hits |
| Magnezone | Electric/Steel | 535 | evolution | from Magneton | Thunderstone | hits |
| Mantine | Water/Flying | 485 | evolution | from Mantyke | HasInParty REMORAID |  |
| Medicham | Fighting/Psychic | 410 | evolution | from Meditite | Lv 37 |  |
| Meowscarada | Grass/Dark | 530 | evolution | from Floragato | Lv 36 | hits |
| Milotic | Water | 540 | evolution | from Feebas | Beauty 170 |  |
| Morgrem | Dark/Fairy | 370 | evolution | from Impidimp | Lv 32 |  |
| Muk | Poison | 500 | evolution | from Grimer | Lv 38 |  |
| Overqwil | Dark/Poison | 510 | evolution | from Qwilfish | None |  |
| Palafin | Water | 457 | evolution | from Finizen | Lv 38 |  |
| Pawmo | Electric/Fighting | 350 | evolution | from Pawmi | Lv 18 | hits |
| Pidgeot | Normal/Flying | 479 | evolution | from Pidgeotto | Lv 36 |  |
| Politoed | Water | 500 | evolution | from Poliwhirl | Linking Cord + Kingsrock |  |
| Poliwrath | Water/Fighting | 510 | evolution | from Poliwhirl | Waterstone |  |
| Purugly | Normal | 452 | evolution | from Glameow | Lv 38 |  |
| Quaquaval | Water/Fighting | 530 | evolution | from Quaxwell | Lv 36 |  |
| Rapidash | Fire | 500 | evolution | from Ponyta | Lv 40 |  |
| Rapidash (form 1) | Psychic/Fairy | 500 | evolution | from Ponyta (form 1) | Lv 40 |  |
| Revavroom | Steel/Poison | 500 | evolution | from Varoom | Lv 40 |  |
| Samurott | Water | 528 | evolution | from Dewott | Lv 36 |  |
| Sandaconda | Ground | 510 | evolution | from Silicobra | Lv 36 |  |
| Sceptile | Grass | 530 | evolution | from Grovyle | Lv 36 | hits |
| Seismitoad | Water/Ground | 509 | evolution | from Palpitoad | Lv 36 |  |
| Serperior | Grass | 528 | evolution | from Servine | Lv 36 | hits |
| Sharpedo | Water/Dark | 460 | evolution | from Carvanha | Lv 30 |  |
| Shiftry | Grass/Dark | 480 | evolution | from Nuzleaf | Leafstone | hits |
| Skeledirge | Fire/Ghost | 530 | evolution | from Crocalor | Lv 36 |  |
| Slowbro | Water/Psychic | 490 | evolution | from Slowpoke | Lv 37 |  |
| Slowking | Water/Psychic | 490 | evolution | from Slowpoke | Linking Cord + Kingsrock |  |
| Starmie | Water/Psychic | 520 | evolution | from Staryu | Waterstone |  |
| Swampert | Water/Ground | 535 | evolution | from Marshtomp | Lv 36 |  |
| Tangrowth | Grass | 535 | evolution | from Tangela | HasMove ANCIENTPOWER | hits |
| Tinkaton | Fairy/Steel | 506 | evolution | from Tinkatuff | Lv 38 |  |
| Toedscruel | Ground/Grass | 515 | evolution | from Toedscool | Lv 30 | hits |
| Toxapex | Poison/Water | 495 | evolution | from Mareanie | Lv 38 |  |
| Toxicroak | Poison/Fighting | 490 | evolution | from Croagunk | Lv 37 |  |
| Toxtricity | Electric/Poison | 502 | evolution | from Toxel | Lv 30 | hits |
| Trevenant | Ghost/Grass | 474 | evolution | from Phantump | Linking Cord | hits |
| Typhlosion | Fire | 534 | evolution | from Quilava | Lv 36 |  |
| Vaporeon | Water | 525 | evolution | from Eevee | Waterstone |  |
| Vileplume | Grass/Poison | 490 | evolution | from Gloom | Leafstone | hits |
| Wailord | Water | 500 | evolution | from Wailmer | Lv 40 |  |
| Weezing | Poison | 490 | evolution | from Koffing | Lv 35 |  |
| Whiscash | Water/Ground | 468 | evolution | from Barboach | Lv 30 |  |

## 4 badges — before Gym 5: Rook Calder (Electric), cap 44

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Aerodactyl | Rock/Flying | 515 | fossil | Dig Lab, Duneholt (Oldamber: item on Brinecut Mine B1F) |  |  |
| Baltoy (Velmoran) | Rock/Ghost | 300 | wild | The Rib Road (grass, 10%, Lv 38-42) |  |  |
| Bouffalant | Normal | 490 | wild | Thistledown Lea (grass, 3%, Lv 25-28, after Badge 4) |  |  |
| Bramblin | Grass/Ghost | 275 | wild | Gossamer Wood (grass, 3%, Lv 25-28, after Badge 4) |  |  |
| Dhelmise | Ghost/Grass | 517 | wild | Saltmere - Promenade & Market (Good Rod, 2%, Lv 25-28, after Badge 4) |  |  |
| Drampa | Normal/Dragon | 485 | wild | Gullcry Cliffs (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Drifloon (Velmoran) | Electric/Flying | 348 | wild | The Lowlight (Shattered) (grass, 8%, Lv 39-43) |  |  |
| Electrike | Electric | 295 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  |  |
| Golett | Ground/Ghost | 303 | wild | Static Tunnels (cave, 8%, Lv 37-41) |  | hits+immune |
| Hatenna | Psychic | 265 | wild | Rimewood Glade (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Heatmor | Fire | 484 | wild | The Rib Road (grass, 4%, Lv 39-42) |  |  |
| Hippopotas | Ground | 330 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  | hits+immune |
| Mimikyu | Ghost/Fairy | 476 | wild | The Rehearsal (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Phanpy | Ground | 330 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  | hits+immune |
| Pichu | Electric | 205 | event | Dex's shrine in the Shattered Lowlight (gift, Lv 25; quest ZE_LOWLIGHT_LAMPS) |  |  |
| Pikachu | Electric | 320 | wild | The Lowlight (Shattered) (grass, 8%, Lv 39-43) |  |  |
| Relicanth | Water/Rock | 485 | wild | Gullcry Caves 1F (cave, 2%, Lv 25-28, after Badge 4) |  |  |
| Riolu | Fighting | 285 | wild | Thistledown Lea (grass, 1%, Lv 25-28, after Badge 4) |  |  |
| Rockruff | Rock | 280 | wild | The Rib Road (grass, 6%, Lv 38-42) |  |  |
| Rufflet | Normal/Flying | 350 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  |  |
| Sandile | Ground/Dark | 292 | wild | The Rib Road (grass, 18%, Lv 38-42) |  | hits+immune |
| Sandshrew | Ground | 300 | wild | The Brass Dunes (grass, 10%, Lv 36-40) |  | hits+immune |
| Sigilyph | Psychic/Flying | 490 | wild | The Rib Road (grass, 6%, Lv 39-42) |  |  |
| Skarmory | Steel/Flying | 465 | wild | Lacecliff Walk (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Stonjourner | Rock | 470 | wild | Brinecut Mine 1F (cave, 2%, Lv 25-28, after Badge 4) |  |  |
| Stufful | Normal/Fighting | 340 | wild | The Ferrymen's Mile (grass, 3%, Lv 25-28, after Badge 4) |  |  |
| Togepi | Fairy | 245 | wild | The Ferrymen's Mile (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Trapinch (Velmoran) | Fire | 290 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  |  |
| Tropius (Velmoran) | Grass/Fairy | 460 | wild | Marram Down (grass, 2%, Lv 25-28, after Badge 4) |  |  |
| Veluza | Water/Psychic | 478 | wild | Frostwick (Good Rod, 2%, Lv 25-28, after Badge 4) |  |  |
| Vullaby | Dark/Flying | 370 | wild | The Brass Dunes (grass, 8%, Lv 36-40) |  |  |
| Aggron | Steel/Rock | 530 | evolution | from Lairon | Lv 42 |  |
| Bellossom | Grass | 490 | evolution | from Gloom | Sunstone |  |
| Bewear | Normal/Fighting | 500 | evolution | from Stufful | Lv 27 |  |
| Claydol (Velmoran) | Rock/Ghost | 500 | evolution | from Baltoy (Velmoran) | Lv 36 |  |
| Donphan | Ground | 500 | evolution | from Phanpy | Lv 25 | hits+immune |
| Drifblim (Velmoran) | Electric/Flying | 498 | evolution | from Drifloon (Velmoran) | Lv 28 |  |
| Glalie | Ice | 480 | evolution | from Snorunt | Lv 42 |  |
| Golurk | Ground/Ghost | 483 | evolution | from Golett | Lv 43 | hits+immune |
| Grimmsnarl | Dark/Fairy | 510 | evolution | from Morgrem | Lv 42 |  |
| Hatterene | Psychic/Fairy | 510 | evolution | from Hattrem | Lv 42 |  |
| Hattrem | Psychic | 370 | evolution | from Hatenna | Lv 32 |  |
| Heliolisk | Electric/Normal | 481 | evolution | from Helioptile | Sunstone |  |
| Hippowdon | Ground | 525 | evolution | from Hippopotas | Lv 34 | hits+immune |
| Krokorok | Ground/Dark | 351 | evolution | from Sandile | Lv 29 | hits+immune |
| Krookodile | Ground/Dark | 519 | evolution | from Krokorok | Lv 40 | hits+immune |
| Lampent | Ghost/Fire | 370 | evolution | from Litwick | Lv 41 |  |
| Lilligant | Grass | 480 | evolution | from Petilil | Sunstone |  |
| Lucario | Fighting/Steel | 525 | evolution | from Riolu | HappinessDay |  |
| Lycanroc | Rock | 487 | evolution | from Rockruff | Lv 25 |  |
| Manectric | Electric | 475 | evolution | from Electrike | Lv 26 |  |
| Palossand | Ghost/Ground | 480 | evolution | from Sandygast | Lv 42 | hits+immune |
| Raichu | Electric | 485 | evolution | from Pikachu | Thunderstone |  |
| Sandslash | Ground | 450 | evolution | from Sandshrew | Lv 22 | hits+immune |
| Scizor | Bug/Steel | 500 | evolution | from Scyther | Linking Cord + Metalcoat |  |
| Steelix | Steel/Ground | 510 | evolution | from Onix | Linking Cord + Metalcoat | hits+immune |
| Sunflora | Grass | 425 | evolution | from Sunkern | Sunstone |  |
| Togetic | Fairy/Flying | 405 | evolution | from Togepi | Happiness |  |
| Vibrava (Velmoran) | Fire/Dragon | 340 | evolution | from Trapinch (Velmoran) | Lv 35 |  |
| Walrein | Ice/Water | 530 | evolution | from Sealeo | Lv 44 |  |
| Whimsicott | Grass/Fairy | 480 | evolution | from Cottonee | Sunstone |  |

## 5 badges — before Gym 6: Sahar Ostrand (Ground), cap 48

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Cubone | Ground | 320 | wild | Ossuary of Dunes (cave, 10%, Lv 41-45) |  |  |
| Diglett (form 1) | Ground/Steel | 265 | wild | Sinkfield (grass, 10%, Lv 43-47) |  |  |
| Ekans | Poison | 288 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Grimer (form 1) | Poison/Dark | 325 | event | the Mirefen noodle cart (gift, Lv 30; quest NA_NOODLE_SCORE) |  |  |
| Gulpin | Poison | 302 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Lunatone | Rock/Psychic | 460 | wild | Ossuary of Dunes (cave, 5%, Lv 41-45) |  |  |
| Makuhita | Fighting | 237 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Maschiff | Dark | 340 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Mudbray | Ground | 385 | wild | The Marrow Road (grass, 10%, Lv 40-44) |  |  |
| Mudsdale | Ground | 500 | wild | Sinkfield (grass, 5%, Lv 43-47) |  |  |
| Shroodle | Poison/Normal | 290 | wild | The Leach Canyons (grass, 8%, Lv 42-46) |  |  |
| Solrock | Rock/Psychic | 460 | wild | Ossuary of Dunes - Script Vault (cave, 6%, Lv 43-46) |  |  |
| Spiritomb | Ghost/Dark | 485 | static | Ossuary of Dunes - Script Vault (one-off wild battle) |  |  |
| Stunfisk (form 1) | Ground/Steel | 471 | wild | Sinkfield (grass, 10%, Lv 43-47) |  |  |
| Unown | Psychic | 336 | wild | Ossuary of Dunes (cave, 5%, Lv 41-45) |  |  |
| Yamask | Ghost | 303 | wild | Ossuary of Dunes (cave, 10%, Lv 41-45) |  |  |
| Yamask (form 1) | Ground/Ghost | 303 | event | Duneholt Ruins (gift, Lv 44; quest None) |  |  |
| Aegislash | Steel/Ghost | 500 | evolution | from Doublade | Duskstone |  |
| Arbok | Poison | 448 | evolution | from Ekans | Lv 22 |  |
| Chandelure | Ghost/Fire | 520 | evolution | from Lampent | Duskstone |  |
| Cofagrigus | Ghost | 483 | evolution | from Yamask | Lv 34 |  |
| Dragalge | Poison/Dragon | 494 | evolution | from Skrelp | Lv 48 |  |
| Dugtrio (form 1) | Ground/Steel | 425 | evolution | from Diglett (form 1) | Lv 26 |  |
| Flygon (Velmoran) | Fire/Dragon | 520 | evolution | from Vibrava (Velmoran) | Lv 45 |  |
| Grafaiai | Poison/Normal | 485 | evolution | from Shroodle | Lv 28 |  |
| Hariyama | Fighting | 474 | evolution | from Makuhita | Lv 24 |  |
| Honchkrow (Velmoran) | Steel/Dark | 505 | evolution | from Murkrow (Velmoran) | Duskstone |  |
| Mabosstiff | Dark | 505 | evolution | from Maschiff | Lv 30 |  |
| Marowak | Ground | 425 | evolution | from Cubone | Lv 28 |  |
| Mismagius | Ghost | 495 | evolution | from Misdreavus | Duskstone |  |
| Muk (form 1) | Poison/Dark | 500 | evolution | from Grimer (form 1) | Lv 38 |  |
| Noivern | Flying/Dragon | 535 | evolution | from Noibat | Lv 48 | immune |
| Runerigus | Ground/Ghost | 483 | evolution | from Yamask | None |  |
| Swalot | Poison | 467 | evolution | from Gulpin | Lv 26 |  |
| Vanilluxe | Ice | 535 | evolution | from Vanillish | Lv 47 | hits |

## 6 badges — before Gym 7: Corvin Mott (Poison), cap 52

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Bellsprout | Grass/Poison | 300 | wild | Leechman's Walk (grass, 8%, Lv 44-48) |  |  |
| Capsakid | Grass | 304 | wild | Lake Sallow (grass, 8%, Lv 45-49) |  |  |
| Carnivine | Grass | 454 | wild | Leechman's Walk (grass, 5%, Lv 45-48) |  |  |
| Comfey | Fairy | 485 | wild | Lantern Isle (grass, 8%, Lv 46-50) |  |  |
| Deino | Dark/Dragon | 300 | event | The Crucible, Cindervault (egg, Lv 1; quest None) |  |  |
| Exeggutor (form 1) | Grass/Dragon | 530 | wild | Lantern Isle (grass, 5%, Lv 47-50) |  |  |
| Houndour | Dark/Fire | 330 | wild | Lake Sallow (grass, 8%, Lv 45-49) |  |  |
| Kabuto | Rock/Water | 355 | fossil | Dig Lab, Duneholt (Domefossil: Bob's shack, Lantern Isle) |  |  |
| Komala | Normal | 480 | wild | Lantern Isle (grass, 5%, Lv 46-50) |  |  |
| Lapras | Water/Ice | 535 | static | Lantern Isle (one-off wild battle) |  |  |
| Minior | Rock/Flying | 440 | wild | Lantern Isle (grass, 6%, Lv 46-50) |  |  |
| Numel | Fire/Ground | 305 | wild | Lake Sallow (grass, 10%, Lv 45-49) |  | hits |
| Omanyte | Rock/Water | 355 | fossil | Dig Lab, Duneholt (Helixfossil: Bob's shack, Lantern Isle) |  |  |
| Oranguru | Normal/Psychic | 490 | wild | Lantern Isle (grass, 8%, Lv 46-50) |  | hits |
| Pansear | Fire | 316 | wild | Lake Sallow (grass, 8%, Lv 45-49) |  |  |
| Passimian | Fighting | 490 | wild | Lantern Isle (grass, 8%, Lv 46-50) |  |  |
| Salandit | Poison/Fire | 320 | wild | Leechman's Walk (grass, 8%, Lv 44-48) |  |  |
| Scraggy | Dark/Fighting | 348 | wild | Lake Sallow (grass, 10%, Lv 45-49) |  |  |
| Seviper | Poison | 458 | wild | Leechman's Walk (grass, 6%, Lv 44-48) |  |  |
| Turtonator | Fire/Dragon | 485 | wild | Lantern Isle (grass, 3%, Lv 47-50) |  |  |
| Weezing (form 1) | Poison/Fairy | 490 | wild | The Weeping Fen (grass, 6%, Lv 48-51) |  |  |
| Zangoose | Normal | 458 | wild | Leechman's Walk (grass, 6%, Lv 44-48) |  |  |
| Camerupt | Fire/Ground | 460 | evolution | from Numel | Lv 33 | hits |
| Gorebyss | Water | 485 | evolution | from Clamperl | Linking Cord + Deepseascale |  |
| Houndoom | Dark/Fire | 500 | evolution | from Houndour | Lv 24 |  |
| Huntail | Water | 485 | evolution | from Clamperl | Linking Cord + Deepseatooth |  |
| Kabutops | Rock/Water | 495 | evolution | from Kabuto | Lv 40 |  |
| Kingdra | Water/Dragon | 540 | evolution | from Seadra | Linking Cord + Dragonscale |  |
| Klinklang | Steel | 520 | evolution | from Klang | Lv 49 | immune |
| Omastar | Rock/Water | 495 | evolution | from Omanyte | Lv 40 |  |
| Salazzle | Poison/Fire | 480 | evolution | from Salandit | Lv 33 |  |
| Scovillain | Grass/Fire | 486 | evolution | from Capsakid | Firestone |  |
| Scrafty | Dark/Fighting | 488 | evolution | from Scraggy | Lv 39 |  |
| Simisear | Fire | 498 | evolution | from Pansear | Firestone |  |
| Victreebel | Grass/Poison | 490 | evolution | from Weepinbell | Leafstone |  |
| Weepinbell | Grass/Poison | 390 | evolution | from Bellsprout | Lv 21 |  |
| Zweilous | Dark/Dragon | 420 | evolution | from Deino | Lv 50 |  |

## 7 badges — before Gym 8: Brann Holloway (Fire), cap 56

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Axew | Dragon | 320 | event | the far roost, the Cinderhorn (egg, Lv 1; quest AS_EGG_RUN) |  |  |
| Cyclizar | Dragon/Normal | 501 | wild | The Ironway (grass, 6%, Lv 50-54) |  |  |
| Darumaka (form 2) | Ice | 315 | wild | Emberfall (grass, 8%, Lv 52-55) |  |  |
| Druddigon | Dragon | 485 | wild | The Ironway (grass, 4%, Lv 51-54) |  |  |
| Falinks | Fighting | 470 | event | the Iron Pit, Ironreach (boss, Lv 38; quest NA_PIT_RINGER) |  |  |
| Gligar | Ground/Flying | 430 | wild | The Ironway (grass, 8%, Lv 50-54) |  | hits |
| Growlithe | Fire | 350 | wild | The Ashmarch (grass, 8%, Lv 48-52) |  |  |
| Magby | Fire | 365 | wild | The Ashmarch (grass, 6%, Lv 48-52) |  |  |
| Magcargo | Fire/Rock | 430 | wild | The Cinderglass Barrens (grass, 6%, Lv 51-54) |  | hits |
| Magmar | Fire | 495 | wild | The Cinderhorn 2F (cave, 8%, Lv 51-54) |  |  |
| Marowak (form 1) | Fire/Ghost | 425 | wild | Emberfall (grass, 10%, Lv 52-55) |  |  |
| Mienfoo | Fighting | 350 | wild | The Ironway (grass, 8%, Lv 50-54) |  |  |
| Rhyhorn | Ground/Rock | 345 | wild | The Petrified Ashwood (grass, 8%, Lv 50-54) |  | hits |
| Sawk | Fighting | 465 | wild | The Ironway (grass, 6%, Lv 50-54) |  |  |
| Slugma | Fire | 250 | wild | The Ashmarch (grass, 12%, Lv 48-52) |  |  |
| Throh | Fighting | 465 | wild | The Ironway (grass, 6%, Lv 50-54) |  |  |
| Torkoal | Fire | 470 | wild | The Ashmarch (grass, 6%, Lv 48-52) |  |  |
| Vulpix (form 1) | Ice | 299 | wild | Emberfall (grass, 8%, Lv 52-55) |  |  |
| Arcanine | Fire | 555 | evolution | from Growlithe | Firestone |  |
| Braviary | Normal/Flying | 510 | evolution | from Rufflet | Lv 54 |  |
| Darmanitan (form 2) | Ice | 480 | evolution | from Darumaka (form 2) | Icestone |  |
| Fraxure | Dragon | 410 | evolution | from Axew | Lv 38 |  |
| Haxorus | Dragon | 540 | evolution | from Fraxure | Lv 48 |  |
| Magmortar | Fire | 540 | evolution | from Magmar | Linking Cord + Magmarizer |  |
| Mandibuzz | Dark/Flying | 510 | evolution | from Vullaby | Lv 54 |  |
| Mienshao | Fighting | 510 | evolution | from Mienfoo | Lv 50 |  |
| Ninetales (form 1) | Ice/Fairy | 505 | evolution | from Vulpix (form 1) | Icestone |  |
| Rhydon | Ground/Rock | 485 | evolution | from Rhyhorn | Lv 42 | hits |

## 8 badges — before Gym 9: Juno Hale (Grass), cap 60

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Annihilape | Fighting/Ghost | 535 | wild | Echo Coliseum (grass, 6%, Lv 56-59) |  |  |
| Chansey | Normal | 450 | wild | The Royal Chase (grass, 3%, Lv 53-58) |  |  |
| Chimecho | Psychic | 455 | wild | Prism Falls (grass, 6%, Lv 54-58) |  |  |
| Clefairy | Fairy | 323 | wild | Prism Falls (grass, 8%, Lv 54-58) |  |  |
| Exeggcute | Grass/Psychic | 325 | wild | The Royal Chase (grass, 6%, Lv 53-58) |  |  |
| Farfetch'd (form 1) | Fighting | 377 | wild | The Royal Chase (grass, 6%, Lv 53-58) |  |  |
| Floette (form 4) | Fairy | 371 | event | the Heartgarden, Verdance (gift, Lv 44; quest EL_EVER_BLOOM) |  |  |
| Gabite | Dragon/Ground | 410 | wild | The Rib Road (grass, 2%, Lv 41-44, after Badge 8) |  |  |
| Hitmonchan | Fighting | 455 | wild | Echo Coliseum (grass, 8%, Lv 56-59) |  |  |
| Hitmonlee | Fighting | 455 | wild | Echo Coliseum (grass, 8%, Lv 56-59) |  |  |
| Hitmontop | Fighting | 455 | wild | Echo Coliseum (grass, 8%, Lv 56-59) |  |  |
| Jigglypuff | Normal/Fairy | 270 | wild | Prism Falls (grass, 8%, Lv 54-58) |  |  |
| Klefki | Steel/Fairy | 470 | wild | Prism Falls (grass, 6%, Lv 54-58) |  |  |
| Lickitung | Normal | 385 | wild | The Royal Chase (grass, 6%, Lv 53-58) |  |  |
| Metang | Steel/Psychic | 420 | wild | Static Tunnels Depths (cave, 1%, Lv 41-44, after Badge 8) |  |  |
| Pawniard | Dark/Steel | 340 | wild | Grudgestone Quarry (cave, 8%, Lv 53-57) |  |  |
| Pupitar | Rock/Ground | 410 | wild | Static Tunnels Depths (cave, 2%, Lv 41-44, after Badge 8) |  |  |
| Shelgon | Dragon | 420 | wild | The Cinderhorn Caldera (grass, 1%, Lv 41-44, after Badge 8) |  |  |
| Sliggoo | Dragon | 452 | wild | The Weeping Fen (grass, 3%, Lv 41-44, after Badge 8) |  |  |
| Swirlix | Fairy | 341 | wild | Prism Falls (grass, 8%, Lv 54-58) |  |  |
| Aromatisse | Fairy | 462 | evolution | from Spritzee | Linking Cord + Sachet |  |
| Bisharp | Dark/Steel | 490 | evolution | from Pawniard | Lv 52 |  |
| Blissey | Normal | 540 | evolution | from Chansey | Happiness |  |
| Cinccino | Normal | 470 | evolution | from Minccino | Shinystone |  |
| Clefable | Fairy | 483 | evolution | from Clefairy | Moonstone |  |
| Exeggutor | Grass/Psychic | 530 | evolution | from Exeggcute | Leafstone |  |
| Florges | Fairy | 552 | evolution | from Floette | Shinystone |  |
| Florges (form 4) | Fairy | 552 | evolution | from Floette (form 4) | Shinystone |  |
| Garchomp | Dragon/Ground | 600 | evolution | from Gabite | Lv 48 |  |
| Goodra | Dragon | 600 | evolution | from Sliggoo | Lv 50 |  |
| Lickilicky | Normal | 515 | evolution | from Lickitung | HasMove ROLLOUT |  |
| Metagross | Steel/Psychic | 600 | evolution | from Metang | Lv 45 |  |
| Porygon-Z | Normal | 535 | evolution | from Porygon2 | Linking Cord + Dubiousdisc |  |
| Porygon2 | Normal | 515 | evolution | from Porygon | Linking Cord + Upgrade |  |
| Roserade | Grass/Poison | 515 | evolution | from Roselia | Shinystone | hits |
| Salamence | Dragon/Flying | 600 | evolution | from Shelgon | Lv 50 | hits |
| Togekiss | Fairy/Flying | 545 | evolution | from Togetic | Shinystone | hits |
| Tyranitar | Rock/Dark | 600 | evolution | from Pupitar | Lv 55 |  |
| Volcarona | Bug/Fire | 550 | evolution | from Larvesta | Lv 59 | hits |
| Wigglytuff | Normal/Fairy | 435 | evolution | from Jigglypuff | Moonstone |  |

## 9 badges — before Gym 10: Anja Sorrel (Ice), cap 64

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Arctibax | Dragon/Ice | 423 | wild | Frostfang Pass 2F (cave, 4%, Lv 60-63) |  |  |
| Bagon | Dragon | 300 | wild | Frostfang Pass 2F (cave, 4%, Lv 60-63) |  |  |
| Beldum | Steel/Psychic | 300 | wild | Frostfang Pass (cave, 2%, Lv 58-62) |  | hits |
| Brambleghast | Grass/Ghost | 480 | wild | The Bride Grove (grass, 4%, Lv 60-63) |  |  |
| Frigibax | Dragon/Ice | 320 | wild | Frostfang Pass (cave, 4%, Lv 58-62) |  |  |
| Gourgeist | Ghost/Grass | 494 | wild | The Bride Grove (grass, 6%, Lv 60-63) |  |  |
| Mr. Mime (form 1) | Ice/Psychic | 460 | wild | Frostfang Pass 2F (cave, 4%, Lv 60-63) |  |  |
| Pumpkaboo | Ghost/Grass | 335 | wild | The Hart's Run (grass, 8%, Lv 56-60) |  |  |
| Sandshrew (form 1) | Ice/Steel | 300 | wild | The Hoarwood (grass, 8%, Lv 58-62) |  | hits |
| Sawsbuck (form 3) | Normal/Grass | 475 | event | the Northern Rimewood (battle, Lv 48; quest IS_WHITE_STAG) |  |  |
| Tatsugiri (form 1) | Dragon/Water | 475 | event | the ice-fishing flats, Rimeholt (gift, Lv 48; quest IS_ELEVEN_YEARS) |  |  |
| Baxcalibur | Dragon/Ice | 600 | evolution | from Arctibax | Lv 54 |  |
| Froslass | Ice/Ghost | 480 | evolution | from Snorunt | Dawnstone |  |
| Gallade | Psychic/Fighting | 518 | evolution | from Kirlia | Dawnstone | hits |
| Hydreigon | Dark/Dragon | 600 | evolution | from Zweilous | Lv 64 |  |
| Sandslash (form 1) | Ice/Steel | 450 | evolution | from Sandshrew (form 1) | Icestone | hits |

## 10 badges — before Gym 11: Odessa Gale (Flying), cap 68

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Arctovish | Water/Ice | 505 | wild | Stillwater (grass, 3%, Lv 64-67) |  | hits |
| Arctozolt | Electric/Ice | 505 | wild | Stillwater (grass, 3%, Lv 64-67) |  | hits |
| Staraptor | Normal/Flying | 485 | wild | Cloudstair - Summit (grass, 10%, Lv 65-67) |  |  |
| Staravia | Normal/Flying | 340 | wild | The Mast Glacier (grass, 6%, Lv 62-66) |  |  |
| Tatsugiri | Dragon/Water | 475 | wild | Ebbmouth Sea Grotto (surfing, 10%, Lv 60-66) |  |  |
| Xatu | Psychic/Flying | 470 | wild | Cloudstair - Summit (grass, 8%, Lv 65-67) |  |  |

## 11 badges — before Gym 12: Ilsa Marr (Psychic), cap 72

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Archen | Rock/Flying | 401 | wild | Stormwatch Spire Roof (grass, 4%, Lv 68-71) |  |  |
| Archeops | Rock/Flying | 567 | wild | The Shattered Sky (grass, 4%, Lv 68-71) |  |  |
| Beheeyem | Psychic | 485 | wild | The Shattered Sky (grass, 8%, Lv 68-71) |  |  |
| Duosion | Psychic | 370 | wild | Antumbra Threshold (grass, 8%, Lv 66-70) |  |  |
| Espathra | Psychic | 481 | wild | Mirror Mere (grass, 4%, Lv 66-70) |  |  |
| Flittle | Psychic | 255 | wild | Mirror Mere (grass, 6%, Lv 66-70) |  |  |
| Gimmighoul | Ghost | 300 | wild | Antumbra Threshold (grass, 4%, Lv 66-70) |  | hits |
| Gothorita | Psychic | 390 | wild | Antumbra Threshold (grass, 8%, Lv 66-70) |  |  |
| Indeedee (form 1) | Psychic/Normal | 475 | event | Glassmere (gift, Lv 55; quest AN_OTHER_HALF) |  |  |
| Inkay | Dark/Psychic | 288 | wild | Antumbra Threshold (grass, 8%, Lv 66-70) |  | hits+immune |
| Meowstic | Psychic | 466 | wild | Antumbra Threshold (grass, 6%, Lv 66-70) |  |  |
| Oricorio (form 1) | Electric/Flying | 476 | wild | Conductors' Causeway (grass, 6%, Lv 64-68) |  |  |
| Pawmot | Electric/Fighting | 490 | wild | Stormwatch Spire 2F (cave, 6%, Lv 67-70) |  |  |
| Rabsca | Bug/Psychic | 470 | wild | Mirror Mere (grass, 6%, Lv 66-70) |  | hits |
| Reuniclus | Psychic | 490 | wild | The Shattered Sky (grass, 4%, Lv 68-71) |  |  |
| Spoink | Psychic | 330 | wild | Antumbra Threshold (grass, 4%, Lv 66-70) |  |  |
| Wynaut | Psychic | 260 | wild | Antumbra Threshold (grass, 4%, Lv 66-70) |  |  |
| Electivire | Electric | 540 | evolution | from Electabuzz | Linking Cord + Electirizer |  |
| Gholdengo | Steel/Ghost | 550 | evolution | from Gimmighoul | CollectItems GIMMIGHOULCOIN | hits |
| Gothitelle | Psychic | 490 | evolution | from Gothorita | Lv 41 |  |
| Grumpig | Psychic | 470 | evolution | from Spoink | Lv 32 |  |
| Malamar | Dark/Psychic | 482 | evolution | from Inkay | Lv 30 | hits+immune |
| Wobbuffet | Psychic | 405 | evolution | from Wynaut | Lv 15 |  |

## 12 badges — before Gym 13: Bastian Ore (Rock), cap 76

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Dragonair | Dragon | 420 | wild | Spinefall Gorge (Super Rod, 15%, Lv 68-74) |  |  |
| Dratini | Dragon | 300 | wild | Spinefall Gorge (Good Rod, 10%, Lv 63-71) |  |  |
| Duraludon | Steel/Dragon | 535 | wild | Geode Hollow B1F (cave, 4%, Lv 71-74) |  | hits |
| Hypno | Psychic | 483 | wild | The Dreaming Quarter (grass, 8%, Lv 72-75) |  |  |
| Musharna | Psychic | 487 | wild | The Obsidian Barrows (grass, 6%, Lv 68-72) |  |  |
| Slowpoke (form 1) | Psychic | 315 | wild | The Dreaming Quarter (grass, 6%, Lv 72-75) |  |  |
| Dragonite | Dragon/Flying | 600 | evolution | from Dragonair | Lv 55 |  |
| Dusknoir | Ghost | 525 | evolution | from Dusclops | Linking Cord + Reapercloth |  |

## 13 badges — before Gym 14: Ysolde Ashgrave (Ghost), cap 80

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Armaldo | Rock/Bug | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Aurorus | Rock/Ice | 521 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Bastiodon | Rock/Steel | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Carracosta | Water/Rock | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Cradily | Rock/Grass | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Jangmo-o | Dragon | 300 | wild | The Jawbone Ridge (grass, 4%, Lv 72-76) |  |  |
| Linoone (form 1) | Dark/Normal | 420 | wild | Hindmoor (grass, 4%, Lv 74-78) |  | hits+immune |
| Rampardos | Rock | 495 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Sinistea (form 1) | Ghost | 308 | event | Vane Hall's music room (battle, Lv 64; quest None) |  | hits |
| Tyrantrum | Rock/Dragon | 521 | wild | Stonesleep (grass, 4%, Lv 76-79) |  |  |
| Hakamo-o | Dragon/Fighting | 420 | evolution | from Jangmo-o | Lv 35 |  |
| Kommo-o | Dragon/Fighting | 600 | evolution | from Hakamo-o | Lv 45 |  |

## 14 badges — before Gym 15: Magnus Strade (Steel), cap 83

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Dragapult | Dragon/Ghost | 600 | wild | The Hush (grass, 2%, Lv 79-82) |  |  |
| Drakloak | Dragon/Ghost | 410 | wild | The Noonless Road (grass, 4%, Lv 75-79) |  |  |
| Meowth (form 2) | Steel | 290 | wild | The Slag Mesa (grass, 6%, Lv 77-81) |  |  |
| Poltchageist | Grass/Ghost | 308 | wild | The Noonless Road (grass, 6%, Lv 75-79) |  |  |
| Polteageist | Ghost | 508 | wild | The Hush (grass, 6%, Lv 79-82) |  |  |

## 15 badges — before Gym 16: Nyx Calloway (Dark), cap 86

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Dracovish | Water/Dragon | 505 | wild | Aurelia - Drowned Spires (grass, 3%, Lv 80-84) |  |  |
| Morpeko | Electric/Dark | 436 | gift | Underveil - Moon Market (story gift) |  |  |
| Pincurchin | Electric | 435 | wild | The Drownings (grass, 10%, Lv 79-83) |  |  |
| Weavile | Dark/Ice | 510 | evolution | from Sneasel | Razorclaw |  |

## 16 badges — before Gym 17: Celestine Aubade (Fairy), cap 88

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Alcremie | Fairy | 495 | wild | The Gloamwood Verge (grass, 4%, Lv 81-86) |  |  |
| Slaking | Normal | 670 | wild | The Inverted Ward (grass, 4%, Lv 83-87) |  |  |
| Slurpuff | Fairy | 480 | wild | The Gloamwood Verge (grass, 6%, Lv 81-86) |  |  |

## 17 badges — before Gym 18: Sigrun Ashfall (Dragon), cap 90

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Appletun | Grass/Dragon | 485 | wild | The Thornwar Marches (grass, 4%, Lv 85-87) |  | hits |
| Dracozolt | Electric/Dragon | 505 | wild | Wyrmscar Rift (cave, 4%, Lv 85-88) |  | hits |
| Flapple | Grass/Dragon | 485 | wild | The Thornwar Marches (grass, 4%, Lv 85-87) |  | hits |
| Goomy | Dragon | 300 | gift | The Thornwar Marches (story gift) |  | hits |

## 18 badges — the Festival of Champions

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Gliscor | Ground/Flying | 510 | wild | The Pilgrim Pass (grass, 4%, Lv 85-90) |  |  |
| Rhyperior | Ground/Rock | 535 | wild | Sovereign's Ascent 2F (cave, 6%, Lv 87-92) |  |  |

## Post-game

| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |
|---|---|---|---|---|---|---|
| Arceus | Normal | 720 | event | the Prism Arena, on the Ring where Valen held it (boss, Lv 100; quest PG_ARCEUS) |  |  |
| Articuno | Ice/Flying | 580 | event | Odessa: the Hoarwood (boss, Lv 85; quest PG_ROAMERS) |  |  |
| Azelf | Psychic | 580 | event | Lake Sallow (650): Will (boss, Lv 84; quest PG_LAKES) |  |  |
| Brute Bonnet | Grass/Dark | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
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
| Dondozo | Water | 530 | wild | Hallow Strait (Super Rod, 5%, Lv 89-99) |  |  |
| Entei | Fire | 580 | event | Sahar: the Undersands road (boss, Lv 85; quest PG_ROAMERS) |  |  |
| Fezandipiti | Poison/Fairy | 555 | event | Elowen's the south border stone (boss, Lv 84; quest PG_OGERPON) |  |  |
| Flutter Mane | Ghost/Fairy | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Genesect | Bug/Steel | 600 | event | the Black Site archive, the prototype bay (boss, Lv 88; quest PG_TYPENULL) |  |  |
| Giratina (form 1) | Ghost/Dragon | 680 | event | the Distortion Core (910) (boss, Lv 98; quest PG_GIRATINA) |  |  |
| Glastrier | Ice | 580 | event | the Hoarwood (701): Anja's half of the song (boss, Lv 93; quest PG_CALYREX) |  |  |
| Great Tusk | Ground/Fighting | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Groudon | Ground | 670 | event | the Duneholt Undersands (783): Sahar (boss, Lv 95; quest PG_WEATHER_TRIO) |  |  |
| Heatran | Fire/Steel | 600 | event | Brann: the Cinderhorn caldera (664) (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Hoopa | Psychic/Ghost | 600 | event | Nyx: a ring for sale in the Moon Market (boss, Lv 86; quest PG_ROAMERS) |  |  |
| Iron Bundle | Ice/Water | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Iron Hands | Fighting/Electric | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Iron Jugulis | Dark/Flying | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Iron Leaves | Grass/Psychic | 590 | event | Shardfall Deep Crater (Future Echo) (boss, Lv 94; quest PG_PARADOX) |  |  |
| Iron Moth | Fire/Poison | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Iron Thorns | Rock/Electric | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Iron Treads | Ground/Steel | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Iron Valiant | Fairy/Fighting | 590 | wild | Shardfall Isles (grass, 9%, Lv 92-99) |  |  |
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
| Roaring Moon | Dragon/Dark | 590 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Sandy Shocks | Electric/Ground | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Scream Tail | Fairy/Psychic | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
| Shaymin | Grass | 600 | event | Celestine: the Gloamwood clearing (boss, Lv 84; quest PG_ROAMERS) |  |  |
| Slither Wing | Bug/Fighting | 570 | wild | Shardfall Isles (grass, 7%, Lv 92-99) |  |  |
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
