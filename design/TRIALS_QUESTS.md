# TRIALS_QUESTS — every Trial quest, and the full script of the implemented ones

> **Generated** by `ruby tools/trials_docs.rb` from `plugins/Prismfall Trials/1xx_*.rb`. Edit the plugin data, not this file.
> Design of the institutions, ranks and boards: `design/TRIALS.md`. Event Pokémon: `design/EVENT_POKEMON.md`.
> Map IDs are current `maps.json` IDs (names change; IDs don't). Chapters and order follow SPINE Revision 14.
> **Status:** *wired* = scenes written and testable (map events in `design/TRIAL_EVENTS.yaml`); *designed* = `:stub`, off the boards until wired.

**307 quests** (307 wired, 0 designed) across 9 Trials.

| Trial | Quests | Wired |
|---|---|---|
| The Quiet Way (Elowen) | 102 | 102 |
| The Tally (Isenmar) | 27 | 27 |
| The Prize Exchange (Zenith) | 27 | 27 |
| The Gutter Book (Nadir) | 19 | 19 |
| The Trial by Flames (Ashkaar) | 27 | 27 |
| The Rolls of Unearthing (Ossaria) | 32 | 32 |
| The Rite of Reflection (Antumbra) | 30 | 30 |
| The Hall of Petitions (Crownhaven) | 11 | 11 |
| The Registry (Velmora) | 32 | 32 |

## Part 1. Catalogue

### The Quiet Way — Elowen

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Two Unlisted** `EL_STOWAWAYS` | 0 | `` | the woman with the crate · the deck of the Dovetail (the last ferry) (109) | ★ · 5 | On the last ferry, a passenger's crate squeaks. Twice. In harmony. She would be grateful if nobody mentioned it to customs. | ORANBERRY x2; +2 pts | the Prologue's NULL scan: the crate went through the gate with you, and the gate saw nothing in either | wired |
| **Song of the Hallow Strait** `SQ_LAPRAS_SONG` | 0 | `badges >= 0` | Captain Edda · Ferrow's Landing Pier (100) | ★ · 6 | Listen to the fog-guiding Lapras pod beside the Dovetail pier with Captain Edda. | PEARL, MYSTICWATER; +1 pts |  | wired |
| **Left Luggage** `SQ_INES_TRUNK` | 0 | `badges >= 0` | Professor Larch · Tidewatch Research Station (103) | ★ · 11 | A rookie left a trunk in Tidewatch's spare bunk ten years ago and said they'd be back for it in a fortnight. | SOOTHEBELL; +1 pts |  | wired |
| **The First Lesson** `EL_FIRST_LESSON` | 1 | `switch(103) or (switch(195) and var(150) >= 3)` | Brother Teasel · the wayshrine by the Accord plaque (100) | ★ · 5 | Do one kind thing in Ferrow's Landing that nobody asked you to do. Then go back to Brother Teasel. | ORANBERRY x2; silent: RES+1; +2 pts | Resonance (Harmony +1 for keeping quiet); starts the realm-wide Quiet Deeds tally | wired |
| **The Tart Thief** `EL_TART_THIEF` | 1 | `switch(103)` | Wenna Hale · the tart stall on the quay (100) | ★ · 9 | Someone keeps stealing Wenna Hale's bramble tarts. Brother Teasel's note on the lantern: "The thief is hungry, not wicked." | $200, ORANBERRY x3; +2 pts | Mina, packing for Reid because he won't say he hasn't got any food (2026-12-24; it was Kestrel, of the old story). Reid's flaw, seen early and small | wired |
| **The Scarecrow Walks** `EL_SCARECROW` | 1 | `switch(103) or (switch(195) and var(150) >= 3)` | Coll Hale · the Hale farmhouse (523) | ★ · 13 | Coll Hale's scarecrow keeps moving to a different field. Coll did not build a scarecrow. | spooked: $300; spared: MIRACLESEED, RES+1; +2 pts | Resonance (Harmony +1 if you leave it be); the Sudowoodo can be caught after Badge 2 | wired |
| **Master of Nothing** `EL_MASTER_OF_NOTHING` | 1 | `switch(103)` | the Dockmaster · the Dockmaster's House (107) | ★ · 7 | The Dockmaster wants to close the Dovetail's ledger properly. Something is still aboard. | POTION x2; +2 pts | none (a quiet one); the Wattrel joins you in Ebbmouth after Badge 3 | wired |
| **Stance of the Belt** `CB_KAITO_1` | 1 | `badges >= 0` | Warden Kaito · Accord Proving Ring (111) | ★ · 16 | Train with Warden Kaito and his veteran Sawk before sunset to learn why Sawk ties its belt tight before every spar. | EXPCANDYS x3, BLACKBELT; +2 pts |  | wired |
| **Orchard Troop** `PD_MANKEY_ORCHARD` | 1 | `badges >= 8` | Orchard Hand · Windfall Row (521) | ★ · 56 | Calm a furious wild Mankey troop agitated by a Directorate Lattice hum along Hale's Bramble. | PECHABERRY x5, Mankey Lv 14 (DEFIANT); +2 pts |  | wired |
| **Sparks on the Breakwater** `ER_C01_1` | 1 | `badges >= 0` | Harbour Kid · Saltmere - Harbour & Breakwater (146) | ★ ·  | Show the harbour kid a Volbeat. | $300, GREATBALL x3; +1 pts |  | wired |
| **A Letter for Old Town** `ER_C01_2` | 1 | `badges >= 0` | Postmistress Orla · Ferrow's Landing (100) | ★ ·  | Take Orla's letter to Bess in Saltmere's Old Town. | $300, GREATBALL x3; +1 pts |  | wired |
| **The Lost Lantern** `ER_C01_3` | 1 | `badges >= 0` | Ferryman Bryn · The Ferrymen's Mile (520) | ★ ·  | Find Bryn's ferry lantern in the Saltmere sea-cave. | $300, GREATBALL x3; +1 pts |  | wired |
| **Clay Underfoot** `ER_C01_4` | 1 | `badges >= 0` | Potter Hesk · Windfall Row (521) | ★ ·  | Show the potter a Lechonk. | $300, GREATBALL x3; +1 pts |  | wired |
| **Stocking the Ferry** `ER_C01_5` | 1 | `badges >= 0` | Ferry Medic · The Ferrymen's Mile (520) | ★ ·  | Bring the ferry medic 3 Potions. | $300, GREATBALL x3; +1 pts |  | wired |
| **Cliffside Chorus** `ER_C01_6` | 1 | `badges >= 0` | Lacecliff Birdwatcher · Lacecliff Walk (527) | ★ ·  | Show the birdwatcher a Kricketot. | $300, GREATBALL x3; +1 pts |  | wired |
| **The Shepherd's Lunch** `ER_C01_7` | 1 | `badges >= 0` | Marram Shepherd · Marram Down (528) | ★ ·  | Take the shepherd's lunch to her brother on Windfall Row. | $300, GREATBALL x3; +1 pts |  | wired |
| **A Hook in the Cave** `ER_C01_8` | 1 | `badges >= 0` | Fisher Tam · The Ferrymen's Mile (520) | ★ ·  | Find Tam's lucky hook in the Saltmere sea-cave. | $300, GREATBALL x3; +1 pts |  | wired |
| **Poison in the Patch** `ER_C01_9` | 1 | `badges >= 0` | Herb Gatherer · Marram Down (528) | ★ ·  | Show the herb gatherer a Poison-type Pokémon. | $300, GREATBALL x3; +1 pts |  | wired |
| **Ranger Supplies** `ER_C01_10` | 1 | `badges >= 0` | Cliff Ranger · Lacecliff Walk (527) | ★ ·  | Bring the cliff ranger 4 Great Balls. | $300, SUPERPOTION x3; +1 pts |  | wired |
| **Fresh from the Market** `ER_C01_12` | 1 | `badges >= 0` | Market Fishmonger · Saltmere (140) | ★ ·  | Take the fishmonger's order to the harbour cook. | $300, GREATBALL x3; +1 pts |  | wired |
| **The Last Plank** `EL_LAST_PLANK` | 2 | `badges >= 12` | the lantern rope (Brother Teasel's hand) · the empty ferry berth (100) | ★ · 71 | Every morning a Timburr carries a plank down to the empty berth and nails it in. Every night the tide takes it. Teasel's note: "Help it finish." | POTION x2; +2 pts | none; a Fighting type only after Dorian's badge (Badge 2 post-Reboot: no Fighting answer before Dorian) | wired |
| **The Tide-Pool Feud** `EL_TIDE_POOL_FEUD` | 2 | `badges >= 1` | Dobbs the shell-gatherer · the shell-gatherers' steps on Lacecliff Walk (527) | ★ · 26 | A Crabrawler and a Clobbopus have been fighting over one rock for three days. The shell-gatherers can't reach the pools. | SUPERPOTION x2; +2 pts | none; the side you help punches open a sea-cave under the cliff (flag :sea_cave, items inside) | wired |
| **The Borrowed Lanterns** `EL_LANTERNS` | 2 | `switch(103) or (switch(195) and var(150) >= 3)` | Sister Hollin · the Saltmere Lantern House (140) | ★ · 19 | The theatre district keeps 'borrowing' the Lantern House's lanterns as props. Five are missing before the Night of Floating. | SILKSCARF; left_one: $400, RES+1; +3 pts | Resonance (Harmony +1 if you leave the stagehand her lantern) | wired |
| **A Hole in the Sky** `EL_PAINT_LOFT` | 2 | `badges >= 1` | Marguerite Fane · the Lantern Theatre paint loft (145) | ★ · 27 | A Drifblim went straight through the theatre's painted sky in the middle of the second act. The scene-painter needs a new backdrop, and a second opinion. | +1 pts | the colours you pick decide the Smeargle's moves (Water/Ice, Ghost, Fairy or Ground coverage); Brush joins you in EL_BRUSH_COMES_HOME (12 badges: Smeargle is A-band, Act IV) | wired |
| **The Sound of Saltmere** `EL_SOUND_OF_SALTMERE` | 2 | `badges >= 12; after EL_LANTERNS` | Sister Hollin · the Saltmere Lantern House (140) | ★ · 71 | A koan: find the sound Saltmere makes when nobody is performing. | +3 pts | Resonance (Harmony +1) | wired |
| **The Orchard Sings** `EL_GLASS_FOAL` | 2 | `badges >= 1 && (switch(105) or switch(195))` | Brother Teasel · the Ferrow's Landing wayshrine (100) | ★ · 25 | Since your badge, folk on the orchard lane hear chiming at night, like hooves on glass. | MOONSTONE; +3 pts | Resonance (Harmony +1 if you approach slowly) | wired |
| **The Crown in the Sand** `EL_SAND_CROWN` | 2 | `badges >= 1` | the sand-sculptor · the sand Crown on Marram Down (528) | ★ · 29 | Someone walks out from Saltmere and kicks down the sand Crown on Marram Down every night. Every morning it's back, taller. The sculptor didn't rebuild it. | TM54; centrepiece: STARDUST x2, RES+1; +3 pts | Saltmere's ten years without a Festival, or a letter; Resonance (Harmony +1 if you leave the Sandygast to be the Crown) | wired |
| **Two Seats on the Breakwater** `CB_JUNO_KESTREL_1` | 2 | `badges >= 0 && var(102) < 10` | Juno · Saltmere Harbour (140) | ★ · 23 | Juno and Tessa can't agree who Saltmere's harbour lanterns are for. Neither of them is going to let it go. | EXPCANDYM x2, JUNO+1; +2 pts |  | wired |
| **The Velvet Rag** `PD_MIMIKYU_CURTAIN` | 2 | `badges >= 0` | Playhouse Seamstress · Saltmere Playhouse Lane (140) | ★ · 23 | Help a lonely Thistledown Mimikyu mend a velvet theatre-cloak out of Dorian's scrap curtain. | SPELLTAG; +2 pts |  | wired |
| **Who Haunts Old Town?** `ER_C01_11` | 2 | `badges >= 1` | Old Town Ghost-Hunter · Saltmere - Old Town (147) | ★ ·  | Show the ghost-hunter a Shuppet. | $300, GREATBALL x3; +1 pts |  | wired |
| **Salt for the Ford** `ER_C02_1` | 2 | `badges >= 1` | Salt-Rake Brida · The Grey Saltings (541) | ★ ·  | Take Brida's salt sack to the dyers at the ford. | $450, GREATBALL x3; +1 pts |  | wired |
| **The Lost Pickaxe** `ER_C02_2` | 2 | `badges >= 1` | Thistledown Miner · Thistledown Lea (540) | ★ ·  | Find the miner's pickaxe in the Brinecut Mine. | $450, GREATBALL x3; +1 pts |  | wired |
| **Moles in the Garden** `ER_C02_3` | 2 | `badges >= 1` | Briarwick Gardener · Briarwick (120) | ★ ·  | Show the gardener a Grass-type Pokémon. | $450, GREATBALL x3; +1 pts |  | wired |
| **Bandages and Potions** `ER_C02_4` | 2 | `badges >= 1` | Ford Healer · The Dyers' Ford (552) | ★ ·  | Bring the ford healer 3 Super Potions. | $450, GREATBALL x3; +1 pts |  | wired |
| **A Floating Flower** `ER_C02_5` | 2 | `badges >= 1` | Thistledown Botanist · Thistledown Lea (540) | ★ ·  | Show the botanist a Hoppip. | $450, GREATBALL x3; +1 pts |  | wired |
| **Salt for Briarwick** `ER_C02_6` | 2 | `badges >= 1` | Grey Saltings Trader · The Grey Saltings (541) | ★ ·  | Take the trader's salt to the Briarwick weaver. | $450, GREATBALL x3; +1 pts |  | wired |
| **The Lost Doll** `ER_C02_7` | 2 | `badges >= 1` | Thistledown Child · Thistledown Lea (540) | ★ ·  | Find the child's rag doll in the Brinecut Mine. | $450, GREATBALL x3; +1 pts |  | wired |
| **Bug Dye** `ER_C02_8` | 2 | `badges >= 1` | Ford Dyer · The Dyers' Ford (552) | ★ ·  | Show the dyer a Bug-type Pokémon. | $450, GREATBALL x3; +1 pts |  | wired |
| **Burns at the Salt Pans** `ER_C02_9` | 2 | `badges >= 1` | Salt-Boiler · The Grey Saltings (541) | ★ ·  | Bring the salt-boiler 4 Burn Heals. | $450, GREATBALL x3; +1 pts |  | wired |
| **A Pidove for the Loft** `ER_C02_10` | 2 | `badges >= 1` | Briarwick Pigeon-Fancier · Briarwick (120) | ★ ·  | Show the pigeon-fancier a Pidove. | $450, GREATBALL x3; +1 pts |  | wired |
| **Three Loyal, Three Knots** `EL_THREE_KNOTS` | 3 | `badges >= 1` | Mother Aldreth · the Briarwick Lantern House (120) | ★ · 26 | A pilgrimage: re-tie the silk knots at the three wayshrines of the Loyal Three, and answer what each shrine asks. | MAGICALSEED x2; +3 pts | Lore seed for the Loyal Three / Ogerpon arc (story/04_ACT_I, Elowen legendary arc) | wired |
| **The Horn and the Pincer** `EL_HORN_AND_PINCER` | 3 | `badges >= 2` | the lantern rope (no one signed it) · the sap tree on the old trail, Gossamer Wood (524) | ★ · 30 | Two great Bug Pokémon are fighting over the sap tree on the old trail. The trail has been blocked for a week. | HONEY x2; +2 pts | none; the one you help clears a shortcut (Heracross tears a silk wall, Pinsir crushes a log) | wired |
| **The Silkthief** `EL_SILKTHIEF` | 3 | `badges >= 2` | Hett · the Weavers' Guildhall (123) | ★★ · 31 | Somebody is stealing finished silk straight off the drying racks at night. Hett has a theory, and it has eight legs. | $800; guardian: SILVERPOWDER, RES+1; +3 pts | Resonance (Harmony +1 if you leave the Spidops guarding the moths); Briarwick's moth tally board | wired |
| **The Moss Hymn** `EL_OCTAVE_MOSS` | 3 | `badges >= 1` | Lyra of the Octave · under the Lantern House tree, Briarwick; the moss-stone in Gossamer Wood (120) | ★ · 29 | A singer of the Octave has been singing to her Eevee for three days. It will not come down from the moss-stone in Gossamer Wood. | $800, BIGROOT; +3 pts | The Octave: Lyra (1 of 8 in gym order) | wired |
| **The Note Under the Glass** `EL_MATRIARCH_HUM` | 3 | `switch(107) && badges >= 8` | Mother Aldreth · the Briarwick Lantern House (126) | ★ · 56 | Since the Glass Matriarch fell, Mother Aldreth's lantern-loom hums at night. One note, from the direction of Cocoonfall Hollow. | EXPCANDYM x2; +3 pts | the Glass Matriarch (Ch3 key event) and :ch2_matriarch: a soothed Matriarch's last cocoon hatches to you; a silenced one's is afraid of you | wired |
| **Someone Apologising to Bugs** `EL_SHELLY` | 3 | `badges >= 2` | Mother Aldreth · the Briarwick Lantern House (120) | ★★ · 32 | A stranger with pink hair is lost in the Gossamer Deepwood, apologising to the Bug Pokemon. The spirits of the wood are uneasy. **Twist:** Board pointer to CAMEOS.md 'Lost in the Gossamer'. The cameo event on 525 calls Prismfall.cameo_battle(:FESTIVAL_SHELLY, "Shelly", 1, double: true); the Trials plugin completes this quest when that fight is won (no map change needed). | +3 pts | Ledger cameo record (FESTIVAL_SHELLY); CAMEOS.md #1. Her Deepwood event gives Silver Powder and her TM; the quest completes when she is beaten (CAMEO_QUESTS, the :prismfall_cameo_beaten handler) | wired |
| **The Moth's Weight** `CB_TAMSIN_1` | 3 | `badges >= 1` | Warden Tamsin · Briarwick (120) | ★ · 28 | Help Warden Tamsin sort her grandmother's heirloom loom patterns without tearing the silk. | SILKSCARF; +2 pts |  | wired |
| **Frost-Dew Cluster** `PD_SNOM_FROSTLOOM` | 3 | `badges >= 1` | Woodland Forager · Gossamer Wood (524) | ★ · 30 | Rescue a shivering Snom cluster feeding on crystalline frost-dew at the edge of the Glasswood. | NEVERMELTICE, Snom Lv 26 (ICESCALES); +2 pts |  | wired |
| **The Academy Test** `FV_ACADEMY` | 3 | `badges >= 2` | Master Renzo · Fernveil, the Academy courtyard (530) | ★ · 30 | Master Renzo's entrance test: three Genin, back to back, no rest between. | SMOKEBALL, EXPCANDYS x3; +3 pts |  | wired |
| **The Lost Spindle** `ER_C03_1` | 3 | `badges >= 2` | Spinner Ilse · Spinners' Rise (566) | ★ ·  | Find Ilse's spindle at the Rehearsal. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **Greening the Glade** `ER_C03_2` | 3 | `badges >= 2` | Glade Keeper · Rimewood Glade (563) | ★ ·  | Show the glade keeper a Grass-type Pokémon. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **Frostbite** `ER_C03_3` | 3 | `badges >= 2` | Wolfsrime Trapper · The Wolfsrime (579) | ★ ·  | Bring the trapper 3 Ice Heals. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **Pointing North** `ER_C03_4` | 3 | `badges >= 2` | Causeway Surveyor · Frostflat Causeway (560) | ★ ·  | Show the surveyor a Nosepass. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **Wool for the Spinners** `ER_C03_5` | 3 | `badges >= 2` | Frostwick Pass Guide · Frostwick Pass (577) | ★ ·  | Take the guide's wool bundle to the spinners on Spinners' Rise. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **The Lost Horn** `ER_C03_6` | 3 | `badges >= 2` | Wolfsrime Hunter · The Wolfsrime (579) | ★ ·  | Find the hunter's horn in Cocoonfall Hollow. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **Reading the Future** `ER_C03_7` | 3 | `badges >= 2` | Rimewood Fortune-Teller · The Rimewood (562) | ★ ·  | Show the fortune-teller a Psychic-type Pokémon. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **A Round Pokémon** `ER_C03_9` | 3 | `badges >= 2` | Rimewood Child · Rimewood Path (578) | ★ ·  | Show the child a Spheal. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **Herbs for the Pass** `ER_C03_10` | 3 | `badges >= 2` | Glade Herbalist · Rimewood Glade (563) | ★ ·  | Take the herbalist's cold-herbs to the guide at Frostwick Pass. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **The Rehearsal** `EL_REHEARSAL` | 4 | `badges >= 2 && var(102) >= 4` | Sister Maelon · the Half-Tally, Frostwick (573) | ★★ · 37 | Off the Frostflat Causeway, a stretch of road replays five seconds of a wagon crash, over and over. Something out there is practising a tragedy. | SPELLTAG; +3 pts | Resonance (Harmony +1) | wired |
| **Bracken Comes In** `EL_DROVERS_BELL` | 4 | `badges >= 8 && var(102) >= 4` | the old drover · the Wolfsrime, by the cold kiln (579) | ★ · 56 | Every autumn the old drover's da rang the bell on the Wolfsrime to call his dog in off the fell. The last autumn, Bracken never came. Something still answers the bell. | TM65; +2 pts (+1 The Tally) | borderland (Elowen + Isenmar points); the Wolfsrime's den and bell (map builder 14's lines) | wired |
| **The Humming Lamp** `EL_LAMP_LENS` | 5 | `badges >= 3` | Hesper Vane · the Ferrow Lighthouse lamp room (106) | ★ · 35 | A paper lantern from the lighthouse: 'THE LAMP HUMS. MAKE IT STOP. - H.V.' | AMPHAROSITE; +1 pts | Kestrel's family: Morwen set the stone; it hums for the PC. | wired |
| **A Shell to Study** `ER_C05_2` | 5 | `badges >= 4` | Copperdune Collector · Copperdune (610) | ★ ·  | Show the collector a Shelmet. | $900, EXPCANDYM x2; +1 pts |  | wired |
| **Mine Medicine** `ER_C05_6` | 5 | `badges >= 4` | Copperdune Miner · Copperdune (610) | ★ ·  | Bring the miner 3 Hyper Potions. | $900, EXPCANDYM x2; +1 pts |  | wired |
| **Shadow of the Canopy** `FV_CANOPY` | 6 | `badges >= 5; after FV_ACADEMY` | Kunoichi Mei · Fernveil, the Lantern Gate (530) | ★ · 45 | Directorate scouts have followed the leaf-marks to Fernveil's gate. Fight them beside Kunoichi Mei. | MIRACLESEED, EXPCANDYM x3; +3 pts |  | wired |
| **Salts for the Gate** `ER_C07_1` | 7 | `badges >= 6` | Scaldwater Bath-Keeper · Scaldwater (650) | ★ ·  | Take the bath-keeper's mineral salts to the Caldera Gate. | $1200, EXPCANDYM x3; +1 pts |  | wired |
| **A Living Furnace** `ER_C08_4` | 8 | `badges >= 7` | Ore-Bridge Engineer · The Ironway Ore-Bridge (635) | ★ ·  | Show the engineer a Turtonator. | $1350, EXPCANDYM x3; +1 pts |  | wired |
| **Sparring Partner** `ER_C09_1` | 9 | `badges >= 8` | Heartgarden Trainer · The Heartgarden (294) | ★ ·  | Show the Trainer a Fighting-type Pokémon. | $1500, EXPCANDYL x2; +1 pts |  | wired |
| **The Sleeping Court** `ER_C09_2` | 9 | `badges >= 8` | Briar Hall Night-Clerk · Briar Hall - Upper Court (285) | ★ ·  | Bring the night-clerk 2 Awakenings. | $1500, EXPCANDYL x2; +1 pts |  | wired |
| **Gerald** `EL_GERALD` | 10 | `badges >= 8 && switch(126)` | the Queen's Keeper of Small Creatures · the Royal Chase (682) | ★★★ · 56 | Queen Maelis's named Scatterbugs have escaped into the Royal Chase. Each one has a personality file. Gerald's is four pages long. | SHINYSTONE, Scatterbug "Gerald" Lv 40 (COMPOUNDEYES); +3 pts | Elowen Crown favour (flavour); Queen Maelis comedy | wired |
| **The Rootward Wake** `EL_ROOTWARD_WAKE` | 10 | `badges >= 8` | a Rootward laundress · the Rootward slums, Verdance (296) | ★★★ · 56 | In Verdance nothing rots, so nothing is ever properly buried. The Rootward wants one funeral done right. | CLEANSETAG, TM20, RES+1; +3 pts | Resonance; Rowan's theme ('everything that grows must be allowed to die') | wired |
| **What the Bride Tree Hears** `EL_EVER_BLOOM` | 10 | `badges >= 9` | Juno · the Heartgarden, Verdance (294) | ★★★ · 58 | Juno wants to know whether her Aunt Elin can still hear her. The Quiet Way says the Root carries voices. Juno says she'd like proof. | Floette "Ever-Bloom" Lv 44 (FLOWERVEIL), JUNO+2; +4 pts | Juno bond (+2); Elin / Homecoming foreshadowing | wired |
| **The Stolen Scroll** `FV_SCROLL` | 10 | `badges >= 9; after FV_CANOPY` | Master Renzo · Fernveil, then Ebbmouth, the Whalebone Road and Rimeholt (530) | ★ · 60 | Kage, a former Academy student, has stolen the Scroll of Dew and run north. Follow him. | $6000; +4 pts |  | wired |
| **The Bride Tree's Heart** `EL_BRIDE_TREE_HEART` | 11 | `badges >= 9` | Juno Hale · the Heartgarden, Verdance, under the Bride Tree (after J3) (294) | ★ ·  | Juno is waiting under the Bride Tree. | VENUSAURITE; +0 pts | Sets up J4: the Grass Warden's ring won't answer Juno yet (it does by the Festival: her Mega Gardevoir). | wired |
| **Hot Work** `ER_C12_4` | 12 | `badges >= 11` | Verdigris Smelter · Verdigris (750) | ★ ·  | Bring the smelter 2 Burn Heals. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **Bait for the Wood** `ER_C12_6` | 12 | `badges >= 11` | Glassmere Fisher · Glassmere (753) | ★ ·  | Take the fisher's bait to the Looking-Glass Wood. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **The Lost Map** `ER_C12_7` | 12 | `badges >= 11` | Looking-Glass Wood Ranger · The Looking-Glass Wood (752) | ★ ·  | Find the ranger's map at the Antumbra Threshold. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **Frozen Lines** `ER_C12_9` | 12 | `badges >= 11` | Wired Wood Lineman · The Wired Wood (741) | ★ ·  | Bring the lineman 3 Ice Heals. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **The Dung-Roller** `ER_C12_10` | 12 | `badges >= 11` | Wired Wood Naturalist · The Wired Wood (741) | ★ ·  | Show the naturalist a Rabsca. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **Glass Cuts** `ER_C12_14` | 12 | `badges >= 11` | Glassmere Healer · Glassmere (753) | ★ ·  | Bring the healer 2 Super Potions. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **A Punchy Pokémon** `ER_C12_15` | 12 | `badges >= 11` | Verdigris Coach · Verdigris (750) | ★ ·  | Show the coach a Pawmot. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **Shadows in the Wood** `ER_C12_18` | 12 | `badges >= 11` | Looking-Glass Wood Hermit · The Looking-Glass Wood (752) | ★ ·  | Show the hermit a Dark-type Pokémon. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **Five Shadows, One Truth** `FV_SHADOWS` | 13 | `badges >= 12; after FV_SCROLL` | Chief Haru · Fernveil, the village square (530) | ★ · 74 | Chief Haru gives you a stream-raised Froakie. Illusionist Ren will test what you remember of your own road. | $8000; +5 pts |  | wired |
| **Something Bigger to Paint** `EL_BRUSH_COMES_HOME` | 14 | `badges >= 12 && quest_done(:EL_PAINT_LOFT); after EL_PAINT_LOFT` | Marguerite Fane · the Lantern Theatre paint loft (after A Hole in the Sky, 12 badges) (145) | ★ ·  | Marguerite says Brush has finished the Pageant's sets. | +0 pts | Gives Brush the Smeargle with the palette chosen in A Hole in the Sky | wired |
| **A Straight Runner** `ER_C15_2` | 15 | `badges >= 14` | Slag Mesa Prospector · The Slag Mesa (801) | ★ ·  | Show the prospector a Linoone. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **The Lost Bell** `ER_C15_4` | 15 | `badges >= 14` | Slag Mesa Hermit · The Slag Mesa (801) | ★ ·  | Find the hermit's bell in the Hush. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **A Young Dragon** `ER_C15_7` | 15 | `badges >= 14` | Slag Mesa Duelist · The Slag Mesa (801) | ★ ·  | Show the duelist a Jangmo-o. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **The Doll Who Waited** `EL_DOLL_WHO_WAITED` | 16 | `badges >= 14` | A doll in the attic · Thistledown Manor attic (547) | ★ · 79 | A lantern with a child's scrawl: 'SOMETHING KNOCKS IN THE THISTLEDOWN ATTIC. IT WANTS ITS BUTTONS.' | BANETTITE, GHOSTIUMZ; +2 pts |  | wired |
| **The Humming Heartstone** `FV_STONE` | 17 | `badges >= 16; after FV_SHADOWS` | Chief Haru · Fernveil, the Elder Fern Shrine (530) | ★ · 85 | Chief Haru has kept a stone for the shinobi who saw through Ren's copies. | GRENINJITE; +2 pts |  | wired |
| **The Lost Axe** `ER_C17_2` | 17 | `badges >= 16` | Gloamwood Woodcutter · The Gloamwood Verge (841) | ★ ·  | Find the woodcutter's axe in the Great Tree Roots. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **One Last Word** `ER_C17_3` | 17 | `badges >= 16` | Gloamwood Mourner · The Gloamwood Verge (841) | ★ ·  | Show the mourner a Ghost-type Pokémon. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **A Strong Arm** `ER_C17_5` | 17 | `badges >= 16` | Blindwater Boatwright · The Blindwater (840) | ★ ·  | Show the ferryman a Machoke. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **Bread for Gloaming** `ER_C17_6` | 17 | `badges >= 16` | Mothwell Baker · Mothwell (850) | ★ ·  | Take the baker's bread to the Gloaming innkeeper. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **Green in the Dark** `ER_C17_8` | 17 | `badges >= 16` | Blindwater Gardener · The Blindwater (840) | ★ ·  | Show the gardener a Grass-type Pokémon. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **Lost in the Roots** `ER_C17_9` | 17 | `badges >= 16` | Gloamwood Spelunker · The Gloamwood Verge (841) | ★ ·  | Bring the spelunker 4 Escape Ropes. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **Pink as Gorebyss** `ER_C17_10` | 17 | `badges >= 16` | Gloaming Lacemaker · Gloaming (440) | ★ ·  | Show the lacemaker a Gorebyss. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **Moth-Silk Thread** `ER_C17_11` | 17 | `badges >= 16` | Mothwell Silk-Spinner · Mothwell (850) | ★ ·  | Take the spinner's moth-silk thread to the net-mender at the Blindwater. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **The Old Pincer** `EL_OLD_PINCER` | 18 | `badges >= 16` | the Woodward · the Woodward's Hut, Gossamer Wood; the fight is in the Gossamer Heartwood (526) | ★★ · 86 | A lantern from the Woodward: 'THE OLD PINCER HAS TAKEN THE HEARTWOOD SAP. BRING SOMEONE STRONG.' | PINSIRITE; +3 pts |  | wired |
| **Encore** `EL_ENCORE` | 18 | `badges >= 16` | Dorian Pell · the Grand Stage, Pell Playhouse, Saltmere (154) | ★ · 88 | A gilt-edged lantern: 'ONE NIGHT ONLY. THE PLAYHOUSE REQUIRES A STAR. - D.P.' | LOPUNNITE, NORMALIUMZ; +2 pts |  | wired |
| **The Twilight Cloister** `EL_TWILIGHT_CLOISTER` | 18 | `badges >= 16` | the Abbess · the Twilight Cloister, Gloaming (440) | ★★★★★ · 87 | The last trial of the Quiet Way: walk the dusk-chapels from end to end without saying anything at all. **Twist:** Every chapel stages a scene that begs a response (a child asks the way, a Thornguard insults you, a ghost of someone you failed). Each choice list has a silent option, worded differently each time. Speaking costs nothing but resets you to the first chapel. Celestine watches from the eighth and finally speaks to you as herself. | MAGICALSEED x3; +5 pts | Resonance (Harmony +2); unlocks the Quiet Way's Evergreen rank | wired |
| **Ruin Contract: Snuff the Dusk Lanterns** `RUIN_CT_MOTH_ASH` | 18 | `ruin_route` | Ash Broker · Gloaming Shadow Arch (Act V Ruin) (440) | ★ · 87 | Snuff the ward-lanterns protecting Gloaming's perimeter so Bleed floods the canopy. | $22000, CHOICESCARF, SILVERPOWDER; +5 pts |  | wired |
| **The Leaf Crown** `FV_CROWN` | 18 | `badges >= 17; after FV_SHADOWS` | Chief Haru · Fernveil, beneath the Elder Fern Shrine (530) | ★ · 90 | Chief Haru will name a successor beneath the Elder Fern Shrine. Win the Leaf Crown from him. | $15000; +5 pts |  | wired |
| **The Lost Banner** `ER_C18_1` | 18 | `badges >= 17` | Thornwatch Sentry · Thornwatch (870) | ★ ·  | Find the sentry's banner in Wyrmrest. | $2850, EXPCANDYXL x3; +1 pts |  | wired |

### The Tally — Isenmar

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Cliff Rescue** `ER_C03_8` | 3 | `badges >= 2` | Gullcry Rescuer · Gullcry Cliffs (561) | ★ ·  | Bring the rescuer 4 Great Balls. | $600, EXPCANDYS x3; +1 pts |  | wired |
| **Two Hearths, One Pot** `IS_TWO_HEARTHS` | 4 | `badges >= 2 && var(102) >= 4` | Brenna and Sigvald · the Two Hearths inn, Frostwick (573) | ★ · 37 | The Two Hearths has two fireplaces, two cooks and one cooking contest that has lasted nineteen years. Both cooks want you to fetch their secret ingredient. | HONEY x3, LAVACOOKIE x2; one_pot: RARECANDY; +2 pts (+2 The Quiet Way) | Joint Trial (Elowen + Isenmar points); WORLD.md's Frostwick sidequest 'The Two Hearths' | wired |
| **The Oathbound Parcel** `IS_OATH_PARCEL` | 4 | `badges >= 2 && var(102) >= 4` | Ingrith · the Half-Tally, Frostwick (573) | ★ · 37 | Carry a sealed oath-parcel from Frostwick to the Net Loft in Ebbmouth. In Isenmar a carried oath is not opened. Not ever. | $500; +3 pts | Isenmar 'oath' flavour: opening it costs a Trial point and earns you a very rude verse | wired |
| **A Deed for the Skald** `IS_SKALDS_SAGA` | 4 | `badges >= 2 && var(102) >= 4` | Bersi Gullsong · the Ebbmouth Net Loft (160) | ★ · 37 | The Ebb Guild feast is tonight and Bersi has no new saga. He needs a deed. Any deed. He'll handle the exaggerating. | MYSTICWATER; bully: MARISOL+1; tall_tale: POTION; +2 pts | Marisol bond (+1 for flattening Gorm, who she can't touch because he's Guild) | wired |
| **The Egg Thief of Gullcry** `IS_EGG_THIEF` | 4 | `badges >= 3 && var(102) >= 4` | Old Asta · the egg-gatherers' hut on the Gullcry Cliffs (561) | ★★ · 36 | Something is taking eggs off the Gullcry ledges. Old Asta wants it stopped. Then she wants it stopped harder. | $1000; let_go: EXPCANDYM x2, RES+1; +3 pts | Resonance (Harmony +1 if you let the Bombirdier keep its route) | wired |
| **The Drowned Note** `IS_OCTAVE_DROWNED_NOTE` | 4 | `badges >= 2 && var(102) >= 4` | Aria of the Octave · the river steps, Ebbmouth; the Mill Quay wheel (160) | ★ · 34 | A singer's Vaporeon melted into the Ebb when the river stuttered and hasn't come out. She can still hear it, sometimes. | $1200, SHELLBELL; +3 pts | The Octave: Aria (2 of 8 in gym order); a verse on the Tally Mast | wired |
| **The Bandage Tin** `CB_WENLOW_DOCKS` | 4 | `badges >= 2` | Wenlow · Ebbmouth Harbour (160) | ★★ · 33 | Help 17-year-old dock-medic Wenlow treat injured Pelipper after the Ebb river stalls. | HYPERPOTION x3, FULLHEAL x2; +2 pts |  | wired |
| **The Stalled Pod** `PD_WAILMER_TIDE` | 4 | `badges >= 2` | Harbour Pilot · Ebbmouth Sluice (160) | ★★ · 33 | Guide a stranded playful Wailmer pod back past the stalled Ebbmouth sluice. | LUREBALL x3, Wailmer Lv 32 (WATERVEIL); +2 pts |  | wired |
| **The Names in Holmsby** `IS_EBB_HOLLOW` | 5 | `badges >= 3` | the fisher at the Veil · the Bleed Veil on the Reedholms' south bank (580) | ★ · 38 | In AF 296 the Ebb lifted itself off its bed over Holmsby and never put itself down. Everyone walked out under it. Their names are still cut on the village's boundary stones, under the Bleed, and the Tally has never counted them. | EXPCANDYM x2, BIGPEARL; +3 pts | the Bleed's reach (Ch5's key event is the Lowlight's wound; this is an old scar of the same kind); the Tally Mast at Ebbmouth | wired |
| **Shocked Sentries** `ER_C10_1` | 10 | `badges >= 9` | Icewall Gate Guard · Rimeholt - Icewall Gate (303) | ★ ·  | Bring the guard 3 Paralyze Heals. | $1650, EXPCANDYL x2; +1 pts |  | wired |
| **A Leaping Bug** `ER_C10_2` | 10 | `badges >= 9` | Sinking Quarter Scholar · Rimeholt - Sinking Quarter (309) | ★ ·  | Show the scholar a Lokix. | $1650, EXPCANDYL x2; +1 pts |  | wired |
| **Rations for the Market** `ER_C10_3` | 10 | `badges >= 9` | Bailey Quartermaster · Whalebone Keep - Bailey (305) | ★ ·  | Take the quartermaster's rations to the Sled Market. | $1650, EXPCANDYL x2; +1 pts |  | wired |
| **The Lost Seal** `ER_C10_4` | 10 | `badges >= 9` | Harbour Thane's Clerk · Rimeholt - Thane's Harbour (300) | ★ ·  | Find the Thane's seal in Snowbriar. | $1650, EXPCANDYL x2; +1 pts |  | wired |
| **Reading the Ice** `ER_C10_5` | 10 | `badges >= 9` | Harbour Seer · Rimeholt - Thane's Harbour (300) | ★ ·  | Show the seer a Psychic-type Pokémon. | $1650, EXPCANDYL x2; +1 pts |  | wired |
| **Lost in the Ice Caves** `ER_C10_6` | 10 | `badges >= 9` | Net Row Climber · Rimeholt - Net Row (314) | ★ ·  | Bring the climber 3 Escape Ropes. | $1650, EXPCANDYL x2; +1 pts |  | wired |
| **The Bone-Keeper** `ER_C10_7` | 10 | `badges >= 9` | Icewall Gate Archaeologist · Rimeholt - Icewall Gate (303) | ★ ·  | Show the archaeologist a Marowak. | $1650, EXPCANDYL x2; +1 pts |  | wired |
| **Tools for the Market** `ER_C10_8` | 10 | `badges >= 9` | Keep Blacksmith · Whalebone Keep - Bailey (305) | ★ ·  | Take the blacksmith's sled-runners to the Sled Market. | $1650, EXPCANDYL x2; +1 pts |  | wired |
| **The Lost Compass** `ER_C10_9` | 10 | `badges >= 9` | Sinking Quarter Sailor · Rimeholt - Sinking Quarter (309) | ★ ·  | Find the sailor's compass in the Hoarwood. | $1650, EXPCANDYL x2; +1 pts |  | wired |
| **The White Stag** `IS_WHITE_STAG` | 11 | `badges >= 9` | the lodge-keeper · Snowbriar (710) | ★★ · 60 | A white stag has been seen in the royal hunting woods. Elowen law says it's the Crown's. The trappers say it's nobody's. | $4000; +3 pts | Elowen vs Isenmar clan rights | wired |
| **The Harpoon Rite** `IS_HARPOON_RITE` | 11 | `badges >= 9 && (var(132) >= 7 or (switch(195) and var(102) >= 11))` | Old Halla Brinesdottir · the Great Tally, Rimeholt (306) | ★★★ · 62 | Every Harpooner earns the rank by facing the Old Bull on the ice. The Old Bull is a Cetitan. It has never once been harpooned. **Twist:** Boss Cetitan (3 bars) on :FROZEN_LAKE; the field cracks to :WATER_SURFACE at bar 2. Nobody harpoons it: the rite is to stand your ground. Win and it slaps the ice twice and swims under you (no catch). The calf that follows it out joins you (EVENT IS_CETODDLE). | NEVERMELTICE; +4 pts | Opens after the court (story/30_SCRIPT_CH11.md, the Tally board); the calf joins you (EVENT IS_CETODDLE) | wired |
| **Eleven Years at One Hole** `IS_ELEVEN_YEARS` | 11 | `badges >= 9 && (var(132) >= 7 or (switch(195) and var(102) >= 11))` | Old Torstein · the ice-fishing flats, Rimeholt (300) | ★ · 59 | Old Torstein has fished one ice-hole for eleven years waiting for a single bite. He has not noticed he is sitting on an Avalugg. **Twist:** You fish his hole; a Tatsugiri has been nibbling the bait for eleven years without ever taking the hook. When Torstein stands up to cheer, his 'seat' stands up too. Reward: the Tatsugiri. | Tatsugiri Lv 48 (COMMANDER); +2 pts | 15_COMEDY Isenmar bit; opens after the court (story/30_SCRIPT_CH11.md) | wired |
| **The Sinking Quarter** `IS_SINKING_QUARTER` | 11 | `badges >= 10` | a net-mender of Net Row · the Sinking Quarter, Rimeholt (309) | ★★★ · 64 | After the Thaw, the lower town is going under. Three families won't leave without their boat, their grandmother and their Lapras, in that order. | EXPCANDYL x2; +4 pts | Refugee arc (S168 ISENMAR_MARTIAL_LAW); Thane / Anja politics | wired |
| **The Hearth in the Whiteout** `IS_YUKI_HEARTH` | 11 | `badges >= 9` | Rimeholt Guide · Rimeholt Snowfield (300) | ★★★ · 62 | Investigate the Froslass Yuki-onna myth on Lake Rime — discovering a grieving spirit freezing footprints only to steer travellers away from thin crevasses. | DAWNSTONE, ICYROCK; +3 pts |  | wired |
| **A Sand-Digger** `ER_C11_1` | 11 | `badges >= 10` | Anchorhold Trader · Anchorhold (730) | ★ ·  | Show the trader a Sandshrew. | $1800, EXPCANDYL x3; +1 pts |  | wired |
| **The Lost Ledger** `ER_C11_3` | 11 | `badges >= 10` | Rime Keep Steward · Skaldfast - Rime Keep (922) | ★ ·  | Find the steward's ledger in the Lower Gantries. | $1800, EXPCANDYL x3; +1 pts |  | wired |
| **The Causeway Matriarch** `IS_CAUSEWAY_MATRIARCH` | 18 | `badges >= 16` | the Matriarch · the Frostflat Causeway at low tide (560) | ★ · 87 | A Kangaskhan the size of a hut has taken the Frostflat Causeway. | KANGASKHANITE; +3 pts |  | wired |
| **The Saga of the Glass Dunes** `IS_SAGA_OF_THE_ICE` | 19 | `(badges >= 18 && var(167) >= 4 && choice(:ch12_ruin_ponr) != :ruin) or (!switch(195) && badges >= 13)` | Bersi Gullsong · Skaldfast (921) | ★★★★★ · 92 | Bersi wants to sing the war. Truthfully, for once. He needs a witness who stood on the glass. | THROATSPRAY; +5 pts | War choices (war_climax / war_terms): the saga's words follow what you chose | wired |

### The Prize Exchange — Zenith

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Form 7-B** `ZE_FORM_7B` | 1 | `switch(103)` | Grant Kiosk P-3NNY · the Quarantine Customs Hall, Ferrow's Landing (108) | ★ · 5 | CALL FOR PROPOSALS #0001: DISPOSAL OF UNCLAIMED LIVESTOCK, CRATE 7-B. BOUNTY: $500. | disposed: $500, MERIDIAN+1; adopted: POTION x2; +2 pts | Directorate standing (+1 if you sign the disposal form); the Charcadet is collected after Badge 2 | wired |
| **Field Survey: Coastal** `ZE_FIELD_SURVEY` | 2 | `switch(103) or (switch(195) and var(150) >= 3)` | Grant Kiosk P-3NNY · any P-3NNY kiosk (Ferrow's Landing, Saltmere, Ebbmouth) (108) | ★ · 15 | CALL FOR PROPOSALS #0002: RECORD BATTLES ON THREE (3) DIFFERENT FIELDS. DATA IS THE CURRENCY OF THE FUTURE. SO IS CURRENCY. | EXPCANDYS x3; +2 pts | Field Notes (fields_seen) | wired |
| **The Lattice Hums Wrong** `ZE_LATTICE_HUM` | 4 | `badges >= 2 && var(102) >= 4` | Grant Kiosk P-3NNY/2 · the tidal Lattice station, Ebbmouth (160) | ★ · 37 | CALL FOR PROPOSALS #0003: ACOUSTIC SURVEY OF THE EBBMOUTH TIDAL LATTICE DURING 'STUTTER EVENTS'. RECORDER PROVIDED. | $300; meridian: $1500, MERIDIAN+1; guild: MARISOL+1; larch: EXPCANDYS x2; +3 pts | Directorate standing or Marisol bond, depending on who gets the recordings (foreshadows Larch's tide data in Ch4) | wired |
| **Off the Beat** `ZE_OCTAVE_OFF_BEAT` | 5 | `badges >= 3` | Grant Kiosk P-3NNY / Cadence of the Octave · the Lowlight steps, Lumen City (181) | ★ · 39 | CALL FOR PROPOSALS #0031: NOISE COMPLIANCE, LOWLIGHT BLOCK 9. A STREET DRUMMER'S JOLTEON BLACKS OUT THE BLOCK. BOUNTY: $800. | $800, CELLBATTERY x2; unknown: RES+1; fault: $800, MERIDIAN+1; +3 pts | The Octave: Cadence (3 of 8 in gym order); Directorate standing if you file it as a Lattice fault | wired |
| **The Machine Wants Compliments** `ZE_FIZZBOLT` | 5 | `badges >= 3` | a Fizzbolt vending machine · Lumen City Concourse (180) | ★ · 36 | A Lumen vending machine has gained sentience from the free current and only sells Fizzbolt to people who compliment it. | SODAPOP x6, CELLBATTERY; +2 pts | none (15_COMEDY: the vending quest); the free current's Rotom, one more of Lumen's | wired |
| **Customer Support** `ZE_CUSTOMER_SUPPORT` | 5 | `badges >= 12` | Helpdesk Rotom · Lumen Spire lobby, Lumen City (185) | ★ · 71 | Walk a form through the Spire's three lobby desks. The form is to cancel the form. | Porygon Lv 24 (DOWNLOAD); +3 pts | 15_COMEDY Zenith bit 'Customer Support' | wired |
| **Product Recall** `ZE_ROTOM_RECALL` | 5 | `badges >= 3` | the Lumen Arcade floor manager · Lumen Arcade Dept. Store (183) | ★★ · 39 | Five display appliances have walked off the shop floor. They were not supposed to be able to walk. | EXPCANDYM x2, ROTOMCATALOG; +3 pts | Teaches Rotom forms before the Sluiceworks Rotom; the only Rotom Catalog in the game (Reuben, 2026-12-13) | wired |
| **Tape & Lens** `CB_ROOK_TAMSIN_1` | 5 | `badges >= 3` | Warden Rook · Lumen City Plaza (180) | ★★ · 38 | Help Tamsin mend Rook's torn holo-jacket hem before the Lumen Gala while she roasts his camera persona. | MAGNET; +2 pts |  | wired |
| **Static Fetch** `PD_DEX_YAMPER_SPARK` | 5 | `badges >= 3` | Dex · Lumen Lowlight Steps (180) | ★★ · 38 | Play fetch along Lowlight's alley steps with Dex and his energetic Yamper. | CELLBATTERY x2, ORANBERRY x5; +2 pts |  | wired |
| **The Beauty Contest** `ZE_BEAUTY_CONTEST` | 5 | `badges >= 12` | the Assessor · the back room of the Prize Exchange floor (Lumen City, Council Ward) (194) | ★ · 70 | The Exchange's regulars play a number game in the back room: guess 0.8 of everyone's average. The Assessor keeps a prize for whoever outlasts them. **Twist:** The King of Diamonds' Beauty Contest (Alice in Borderland), the player against three Exchange regulars: everyone picks 0-100, 0.8 of the average is the target, closest wins, everyone else loses a point, out at -10; a new rule with each player knocked out (duplicates invalid; an exact hit doubles the loss; with two left, 100 beats 0). Losing costs nothing; the player can sit again at once. Dalia thinks two steps ahead and steps around crowded numbers; Kerr one step; Moll picks a nice number near 50 and keeps the average up, which is the whole lesson: watch the room, not the maths (simulated: following the last target wins about 65%, the 'rational' 0 never). Casual: the player is out at -13. | Feebas Lv 24 (ADAPTABILITY); +3 pts | Zenith Trial points; repeat games pay $5000 (count :wins) | wired |
| **Off the Air** `CB_ROOK_TAMSIN_2` | 6 | `badges >= 3` | Warden Rook · Darkened Lumen Rooftop (180) | ★★ · 38 | Sit with Rook and Tamsin as Rook powers down his billboards and hands Tamsin his backup Rotom relay. | WISEGLASSES; +2 pts |  | wired |
| **Living Lighthouses** `SQ_GRID_AMPHAROS` | 6 | `badges >= 3` | Lowlight Warden · Lumen Tenements (180) | ★★ · 38 | Restore emergency warmth to Lowlight's darkened tenement blocks using voluntary Ampharos lighthouses. | LIGHTCLAY; +2 pts |  | wired |
| **Tangled Polarity** `PD_MAGNEMITE_OUTAGE` | 6 | `badges >= 3` | Tram Conductor · Lumen Tramway (180) | ★★ · 38 | Untangle a panicked Magnemite swarm magnetized to a stalled Lumen tram. | METALCOAT; +2 pts |  | wired |
| **The Rainproof Awning** `SQ_DEX_AWNING` | 6 | `badges >= 4` | Lowlight Carpenter · the Lowlight, Lumen City (181) | ★★ · 43 | Build a rainproof awning over the step where Dex's Yamper is waiting for a streetlamp to come back on. | SHELLBELL; +2 pts |  | wired |
| **Orders for Skaldfast** `ER_C11_2` | 11 | `badges >= 10` | Skybridge Courier · Skyreach - Skybridge Ward (324) | ★ ·  | Take the courier's orders to the Skaldfast walls. | $1800, EXPCANDYL x3; +1 pts |  | wired |
| **Cut Loose** `ZE_COURIER` | 12 | `badges >= 10` | a pilot at the anchor-smithy · Anchorhold (730) | ★★★ · 64 | Deliver a sealed key-ring to an airship before the embargo inspectors board. The key-ring jingles by itself. | +4 pts | Directorate standing vs the smugglers | wired |
| **A Fighting Chance** `ER_C12_8` | 12 | `badges >= 11` | Causeway Brawler · Conductors' Causeway (740) | ★ ·  | Show the brawler a Fighting-type Pokémon. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **A Ticket for the Wood** `ER_C12_11` | 12 | `badges >= 11` | Causeway Conductor · Conductors' Causeway (740) | ★ ·  | Take the conductor's ticket bundle to the Looking-Glass Wood stop. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **The Lost Wrench** `ER_C12_17` | 12 | `badges >= 11` | Causeway Engineer · Conductors' Causeway (740) | ★ ·  | Find the engineer's wrench at the Antumbra Threshold. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **Ten Years of Light** `ZE_LOWLIGHT_LAMPS` | 13 | `badges >= 12` | a Lowlight lamp-tender · the Lowlight, Lumen City (181) | ★★ · 71 | Since the blackout, someone has been lighting small lamps on the Lowlight stairs. Nobody admits to it. | Pichu "Spark" Lv 25 (LIGHTNINGROD), RES+1; +3 pts | The Rainproof Awning (SQ_DEX_AWNING): the same step, the same dead streetlamp, the same dog | wired |
| **A Clock for the Road** `ER_C15_3` | 15 | `badges >= 14` | Cogsworth Clockmaker · Cogsworth (400) | ★ ·  | Take the clockmaker's clock to the Noonless Road innkeeper. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **Messages by Air** `ER_C15_5` | 15 | `badges >= 14` | Cogsworth Pigeon-Keeper · Cogsworth (400) | ★ ·  | Show the pigeon-keeper a Flying-type Pokémon. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **Gears for the Mesa** `ER_C15_8` | 15 | `badges >= 14` | Cogsworth Engineer · Cogsworth (400) | ★ ·  | Take the engineer's gears to the Slag Mesa pump. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **A Fiery Test** `ER_C15_10` | 15 | `badges >= 14` | Cogsworth Smith · Cogsworth (400) | ★ ·  | Show the smith a Fire-type Pokémon. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **Return to Sender** `ZE_RETURN_TO_SENDER` | 16 | `badges >= 14` | Postmaster Halloran · Gale Post Hall, Skyreach (325) | ★ · 79 | CALL FOR PROPOSALS #0412: DEAD LETTERS, THREE (3). DELIVER BY HAND. PRIZE: ONE (1) DRAWER, CLEARED. | PIDGEOTITE, ELECTRIUMZ; +2 pts |  | wired |
| **The Laureate's Prize** `ZE_LAUREATE` | 16 | `badges >= 14` | Registrar Odalys Venn · the Prize Exchange, Lumen City (194) | ★★★★★ · 82 | The Exchange's highest prize: enter a machine of your own design in the Cogsworth Invention Bout. Your machine is your team. | ABILITYPATCH; +5 pts | Magnus / Directorate politics (MAGNUS_KEPT_FAITH flavour) | wired |
| **Ruin Contract: Cross-Wire the Lattice** `RUIN_CT_GRID_LEAK` | 16 | `ruin_act4` | Sump Courier · Cogsworth Back-Alley Conduit (Altered Act IV) (400) | ★ · 83 | Smuggle the Directorate's substation ciphers straight into the Sump Barons' hands. | $20000, CHOICESPECS; +4 pts |  | wired |

### The Gutter Book — Nadir

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Open Mats** `SQ_OPEN_MATS` | 6 | `badges >= 4` | Mentor Tove · any Kaito Proving Dojo (its Envoy waits in each city's Pokémon Center) (111) | ★ · 44 | Kaito's dojo mentors will train a team up to the level its last act ended at, free, for anyone who has held the open mats in three cities. **Twist:** Unlocked once Act I is over (four Warden Seals). The spar wins are counted per city (the dojo's origin map), so the same city twice counts once. The service never goes past the current cap. | +2 pts |  | wired |
| **Lamps Out** `NA_OCTAVE_LAMPS_OUT` | 7 | `badges >= 5` | Six-Fingers Ottoline (chalk job) / the marsh ferryman · the ferry steps on the runoff marsh, Mirefen (at night) (220) | ★ · 47 | Chalk job: someone keeps putting out the night-ferry lamps on the marsh. The ferrymen pay a cut to whoever stops it. | $1000, DUSKBALL x5; truth: $1000; covered: HOLLOW+1; +3 pts | The Octave: Noct (5 of 8 in gym order); the Gutter Book takes its cut either way | wired |
| **Clean Water** `NA_CLEAN_WATER` | 7 | `badges >= 5` | a char-burner · Charwell (630) | ★ · 45 | Ossarian bone-char filters clean Nadir's poison. Someone is skimming the filter carts. Find who, then decide who you tell. | $3000; +3 pts | Hollow vs Directorate standing | wired |
| **A Five Out of Ten** `NA_NOODLE_SCORE` | 7 | `badges >= 8` | the noodle-cart cook · Mirefen (220) | ★ · 56 | Mirefen's noodle cart rates its customers out of ten. Nobody has scored above a four. Corvin has a two and comes daily. | Alolan Grimer Lv 30 (POISONTOUCH); +2 pts | 15_COMEDY Nadir bit; Corvin (Ch7) | wired |
| **Hot Soup on the Desk** `CB_CORVIN_WENLOW_1` | 8 | `badges >= 5` | Wenlow · Mirefen Quiet Ward (223) | ★★ · 46 | Help Wenlow sneak a bowl of hot broth onto Dr. Corvin's desk before he collapses from a double shift. | SITRUSBERRY x3; +2 pts |  | wired |
| **The Gem It Won't Eat** `PD_SABLEYE_WARD` | 8 | `badges >= 5` | Ward Nurse · Mirefen Quiet Ward (223) | ★★ · 46 | Befriend the Quiet Ward's faithful Sableye that refuses to eat a single crystal off its sleeping trainer's hand. | STARPIECE; +2 pts |  | wired |
| **Pit Ringer** `NA_PIT_RINGER` | 9 | `badges >= 7` | the Iron Pit announcer · the Iron Pit, Ironreach (263) | ★★ · 54 | An unlicensed pit in the old mine shafts: six bouts, the first five back to back, and the house brings a brass formation for the last one. | Falinks Lv 38 (DEFIANT); +4 pts | Kaito / Ironreach Open foreshadowing | wired |
| **Lamplighter Kids** `NA_LAMPLIGHTER_KIDS` | 9 | `badges >= 7` | Pip's friend from the lamp-runners · Ironreach (260) | ★★ · 53 | Three lamp-runner children went into the old sumps after a rumour of treasure. Their lamps are running out. | EXPCANDYM x3; +3 pts |  | wired |
| **Two Lucarios** `NA_GARRET` | 9 | `switch(123)` | Six-Fingers Ottoline · Ironreach's lower shafts (263) | ★★★ · 58 | A foreign trainer is asking every pit-fighter in Ironreach the same question about his Lucario. | BLACKBELT; +3 pts | CAMEOS.md #3 'Two Lucarios' (FESTIVAL_GARRET) | wired |
| **The Lift Strike** `NA_LIFT_STRIKE` | 16 | `badges >= 14` | the lift-workers' union · Midstair (830) | ★★★ · 81 | The cable-lift workers have stopped every lift between Zenith and Nadir. The Directorate wants them moving by morning. | $6000; +4 pts | Directorate vs Hollow standing; Mandate state | wired |
| **Red Steel** `ER_C16_1` | 16 | `badges >= 15` | Moon Market Collector · Underveil - Moon Market (423) | ★ ·  | Show the collector a Scizor. | $2550, EXPCANDYXL x2; +1 pts |  | wired |
| **Dogs of the Moon Market** `NA_MOON_MARKET_DOGS` | 17 | `badges >= 15` | Six-Fingers Ottoline · the Moon Market, Underveil (423) | ★ · 84 | CHALK: BARONS' KENNEL. THREE CAGES. NOBODY SAW NOTHING. | HOUNDOOMINITE, DARKINIUMZ; +3 pts |  | wired |
| **Sweetrot** `NA_SWEETROT` | 17 | `switch(150)` | a Sweetrot vendor · the Moon Market, Underveil (423) | ★★★★ · 86 | The Sweetrot vendors woke from Pecharunt's spell craving tea. Terrible tea. One cup in particular. | Poltchageist Lv 72 (HOSPITALITY); +4 pts | Running gag 1 (Larch's kelp tea) | wired |
| **Mother Gutter's Ledger** `NA_GUTTER_DEBTS` | 17 | `badges >= 15` | Mother Gutter · the Moon Market, Underveil (423) | ★ · 83 | Three debtors in the Moon Market owe the oldest sump-baron in Nadir. Collect, pay it yourself, or forgive it. She'll know either way. **Twist:** Each debtor has a reason (a sick Pokemon, a Mandate fine, a lie). You can pay one debt yourself, forgive one, fight one. Mother Gutter rewards whatever you did, as long as you did it on purpose. Then she fights you (Corrosive Mire). | +4 pts | Nadir independence arc (S149); Nyx bond flavour. Mother Gutter pays in person: $8000 and Black Sludge. | wired |
| **Lamp Oil** `ER_C17_1` | 17 | `badges >= 16` | Throat Cave-Guide · The Throat (852) | ★ ·  | Take the guide's lamp oil to the Blindwater ferryman. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **Out of Great Balls** `ER_C17_4` | 17 | `badges >= 16` | Throat Hunter · The Throat (852) | ★ ·  | Bring the hunter 2 Great Balls. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **The Lost Journal** `ER_C17_7` | 17 | `badges >= 16` | Throat Explorer · The Throat (852) | ★ ·  | Find the explorer's journal in the Lightless Deep. | $2700, EXPCANDYXL x2; +1 pts |  | wired |
| **The Memory Kata** `NA_MEMORY_KATA` | 19 | `badges >= 17` | Six-Fingers Ottoline · the Last Rung, Ironreach (260) | ★★ · 89 | CHALK: PAWN SHELF, TOP ROW. A WARDGUARD STONE. THE OWNER WANTS IT GONE TO SOMEONE WHO'LL USE IT. | LUCARIONITE, FIGHTINIUMZ; +4 pts |  | wired |
| **Bedside Manner** `NA_BEDSIDE_MANNER` | 21 | `badges >= 18` | the Infirmary · Corvin Mott's Infirmary, Mirefen (223) | ★ · 91 | CHALK, IN A ROUND HAND: INFIRMARY NEEDS VISITORS. NOT DOCTORS. JUST VISITORS. - W. | AUDINITE; +2 pts |  | wired |

### The Trial by Flames — Ashkaar

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **The Little Crucible** `AS_LITTLE_CRUCIBLE` | 4 | `badges >= 2` | Sergeant Brakka Emberhide · the Legion recruiting barge, Saltmere harbour (146) | ★ · 32 | WRIT OF FLAME: three bouts, back to back, no healing. Then the barge's mascot. Win and the Legion respects you. Lose and the Legion respects you less. | $1200, CHARCOAL; +3 pts | Ashkaar flavour: honesty is law; signing up (flag :recruited) changes how later Legion NPCs greet you | wired |
| **The Lost Whistle** `ER_C07_2` | 7 | `badges >= 6` | Dragon Roost Keeper · Pyre Keep - Dragon Roosts (248) | ★ ·  | Find the keeper's dragon whistle in the Slag Ward. | $1200, EXPCANDYM x3; +1 pts |  | wired |
| **A Steel Test** `ER_C07_3` | 7 | `badges >= 6` | Forge Master · Cindervault - Forge Terraces (240) | ★ ·  | Show the forge master a Steel-type Pokémon. | $1200, EXPCANDYM x3; +1 pts |  | wired |
| **Keep the Wild Ones Out** `ER_C07_4` | 7 | `badges >= 6` | Rampart Sentry · Pyre Keep - Rampart (245) | ★ ·  | Bring the sentry 2 Super Repels. | $1200, EXPCANDYM x3; +1 pts |  | wired |
| **A Strong Back** `ER_C07_5` | 7 | `badges >= 6` | Roost Hand · Pyre Keep - Dragon Roosts (248) | ★ ·  | Show the roost hand a Mudsdale. | $1200, EXPCANDYM x3; +1 pts |  | wired |
| **Papers for Scaldwater** `ER_C07_6` | 7 | `badges >= 6` | Caldera Gate Clerk · Cindervault - Caldera Gate (243) | ★ ·  | Take the clerk's travel papers to the traveller down in Scaldwater. | $1200, EXPCANDYM x3; +1 pts |  | wired |
| **The Lost Hammer** `ER_C07_7` | 7 | `badges >= 6` | Forge Apprentice · Cindervault - Forge Terraces (240) | ★ ·  | Find the apprentice's hammer in the Slag Ward. | $1200, EXPCANDYM x3; +1 pts |  | wired |
| **The Ghost on the Wall** `ER_C07_8` | 7 | `badges >= 6` | Rampart Watch · Pyre Keep - Rampart (245) | ★ ·  | Show the watch a Ghost-type Pokémon. | $1200, EXPCANDYM x3; +1 pts |  | wired |
| **Snakebite** `ER_C07_9` | 7 | `badges >= 6` | Pyre Road Traveller · The Pyre Road (652) | ★ ·  | Bring the traveller 3 Antidotes. | $1200, EXPCANDYM x3; +1 pts |  | wired |
| **Too Loud for the Choir** `AS_OCTAVE_TOO_LOUD` | 8 | `badges >= 6` | Forte of the Octave · the Crucible on the caldera rim, Cindervault (240) | ★ · 51 | Writ of Flame: a Choir singer wants a Writ. The Crucible will hear her if she brings a second. | $2000, HEATROCK; +3 pts | The Octave: Forte (6 of 8 in gym order); Ashkaar honesty (she must say who she is) | wired |
| **Seven Bouts** `AS_SEVEN_BOUTS` | 8 | `badges >= 6` | Legate Varra Kosk · the Crucible, Cindervault (240) | ★ · 51 | The Crucible's entry rite: seven legion fighters, back to back, on the caldera floor. No items. No healing. No complaining. **Twist:** Volcanic field; bout 4 is a double; bout 7 is the Legate's adjutant on a Dragon's Den preview. The Herald introduces you with whatever the Saltmere barge called you. | CHARCOAL, FIRESTONE; +4 pts | Ashkaar recruitment flag from the Saltmere barge is honoured here (skip bout 1) | wired |
| **The Lava-Tube Terror** `AS_DRUDDIGON` | 8 | `badges >= 6` | a Hearthguild smith · The Cinderhorn (664) | ★★ · 52 | A Druddigon has made the Cinderhorn lava tubes its own. Three smiths' Pokemon came back scorched. The Legion wants it beaten, not killed. | Druddigon Lv 37 (ROUGHSKIN); +4 pts | Honesty law: report how the fight really went (lying costs a fine) | wired |
| **Adequate Swords** `AS_ADEQUATE_SWORDS` | 8 | `badges >= 6` | the owner of ADEQUATE SWORDS · Cindervault market, the Forge Terraces (240) | ★ · 51 | A rival shop has opened across the lane: EXCELLENT SWORDS. The owner of ADEQUATE SWORDS suspects a lie. Lying is a crime. **Twist:** You test the swords (a battle against Kessa's Honedge line on the caldera floor). The swords are excellent. ADEQUATE SWORDS loses the case, renames itself ADEQUATE SWORDS (STILL), and is happier. | METALCOAT; +2 pts | 15_COMEDY Ashkaar honest-signs bit; the Oath-Scribe's 'Excellent' cases (247) | wired |
| **Afraid of Heights** `AS_AFRAID_OF_HEIGHTS` | 8 | `badges >= 8` | Recruit Tamm · the Dragon Roosts, Pyre Keep (248) | ★★ · 56 | A dragon-rider recruit is afraid of heights and has been assigned a Trapinch 'until he's ready'. He has been not-ready for two years. **Twist:** Three spars with Tamm's Trapinch (Lv 34, 35, then a Vibrava at 36). When it becomes a Vibrava it takes Tamm three feet off the ground and he screams with joy. He gives you the Noibat he was also assigned, because 'it looks at me like it knows'. | Noibat Lv 36 (INFILTRATOR); +3 pts | 15_COMEDY Ashkaar bit; story/29 line 98 ('I'm afraid of heights. They don't know.') | wired |
| **Ashes Home** `AS_ASHES` | 8 | `badges >= 8` | the Legion quartermaster · Scaldwater (650) | ★★ · 56 | A Nadir-born legionnaire died at the caldera. His Houndour won't leave his urn. Somebody has to carry both of them home to Scaldwater. | Houndour Lv 34 (FLASHFIRE), RES+1; +4 pts | War arc: Ashkaar recruiting Nadir youths; Harmony | wired |
| **The Trial of Truth** `AS_TRIAL_OF_TRUTH` | 8 | `badges >= 7` | Herald Pyke · the Hall of Oaths, Pyre Keep (247) | ★★★ · 53 | Ashkaar judges a lie by combat. A Legion officer swears that the night Daro came to Cindervault's Foundry Gate, he only came to talk. You were there. **Twist:** Whatever you say is a choice with consequences; contradicting the officer starts an ASHKAAR_OFFICER duel on :VOLCANIC under 'oath rules'. Win and the Legion admits it gave Daro the key, which nobody in the hall has heard before. | FLAMEORB; silent: ; +4 pts | Daro at the Foundry Gate (Ch7) and who let him in; Ashkaar war politics | wired |
| **Dragon Burns** `ER_C08_3` | 8 | `badges >= 7` | Wyrmtongue Medic · The Wyrmtongue (673) | ★ ·  | Bring the medic 4 Hyper Potions. | $1350, EXPCANDYM x3; +1 pts |  | wired |
| **The Egg Run** `AS_EGG_RUN` | 9 | `badges >= 12` | the Roost-mistress · the Dragon Roosts, Cindervault (248) | ★★★ · 71 | Carry a warm dragon egg across the Cinderhorn to the far roost. Egg-hunters know the route. The egg must not get cold. | Axew Lv 1; +4 pts | Earliest Axew (wild only from Badge 17) | wired |
| **The Heavy Latch** `CB_KAITO_2` | 9 | `badges >= 6` | Warden Kaito · the Last Rung, Ironreach (260) | ★★★ · 55 | Spar with Kaito and Riolu in Ironreach as an iron mine gate clangs shut — awakening Kaito's Marrowgate memory. | FOCUSSASH; +3 pts |  | wired |
| **Blacksmith's Pride** `AS_BLACKSMITHS_PRIDE` | 15 | `!switch(195) && badges >= 13 && quest_done(:OS_RING_DAY) && !mega_ring; after OS_RING_DAY` | Brann Holloway · the Hearthguild Hall, Cindervault, and Corvin Mott's Infirmary, Mirefen (after the Ring-Day) (244) | ★ ·  | Bastian says the split ring is Brann's business. | +0 pts | The Mega Ring's forging (AS_FORGE_REMEMBERS hands it over at 15 badges). Brann's hands shake near the chip: the Ch17 confession pays it off. | wired |
| **The Forge Remembers** `AS_FORGE_REMEMBERS` | 17 | `!switch(195) && badges >= 15 && quest_done(:AS_BLACKSMITHS_PRIDE); after AS_BLACKSMITHS_PRIDE` | Brann Holloway · the Hearthguild Hall, Cindervault (after Blacksmith's Pride and Gym 15) (244) | ★ ·  | Brann's ring is out of the ash. | MEGARING, CAMERUPTITE; +0 pts | Gives the Mega Ring (Mega Evolution and Z-moves open, PrismfallMega::RING_BADGES) and the Cameruptite; takes the Split Ring. | wired |
| **Kiln's Twin** `AS_KILNS_TWIN` | 17 | `switch(195) && badges >= 16 && mega_ring && choice(:ch12_ruin_ponr) != :ruin` | Brann Holloway · the Hearthguild Hall, Cindervault (once you wear his ring) (244) | ★ ·  | Brann has something to go with the ring. | CAMERUPTITE; +0 pts | Brann's Camerupt, Kiln (Gym 7) | wired |
| **Old Cinder** `AS_OLD_CINDER` | 17 | `badges >= 15` | Roost-keeper Tarn · Pyre Keep, the Dragon Roosts (248) | ★ · 83 | WRIT: The war-Charizard Old Cinder will not leave the high roost. Its rider fell at the front. Bring it down, honourably. | CHARIZARDITEX, DRAGONIUMZ; +3 pts |  | wired |
| **The Brazier Writ** `AS_BRAZIER_WRIT` | 18 | `badges >= 16` | Legate Varra Kosk · the Crucible, Cindervault (240) | ★★ · 86 | WRIT OF THE BRAZIER: the Crucible keeps one heartstone for one who earns it without being born to a dragon. | SALAMENCITE, FIRIUMZ; +4 pts |  | wired |
| **Seeds for Wyrmrest** `ER_C18_2` | 18 | `badges >= 17` | Wyrmrest Gardener · Wyrmrest (460) | ★ ·  | Show the gardener a Grass-type Pokémon. | $2850, EXPCANDYXL x3; +1 pts |  | wired |
| **Dragonsworn** `AS_DRAGONSWORN` | 19 | `badges >= 17` | Legate Varra Kosk · the Wyrmrest proving ground (460) | ★★★★★ · 89 | The highest brand in Ashkaar. Stand in the Dragon's Den and fight the Legate's own dragon while the legions watch. | MUSCLEBAND; +5 pts | DOMINAR_SWAYED flavour; Sigrun bond | wired |
| **Ruin Contract: The Forged Sea-Chart** `RUIN_CT_FORGED_DISPATCH` | 19 | `ruin_route` | Smuggler Captain · Wyrmrest Wall Cistern (Act V Ruin) (460) | ★ · 90 | Plant falsified Isenmar fleet counts in Ashkaar's war tent to guarantee total Dry Tide collision. | $25000, CHOICEBAND, DRAGONGEM; +5 pts |  | wired |

### The Rolls of Unearthing — Ossaria

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Sunstroke** `ER_C05_1` | 5 | `badges >= 4` | Sinkwell Medic · Duneholt - Sinkwells (214) | ★ ·  | Bring the Sinkwell medic 3 Hyper Potions. | $900, EXPCANDYM x2; +1 pts |  | wired |
| **The Elector's Order** `ER_C05_3` | 5 | `badges >= 4` | Palace Steward · Elector's Palace - Courtyard (205) | ★ ·  | Take the steward's order to the spice merchant in the Terrace Bazaar. | $900, EXPCANDYM x2; +1 pts |  | wired |
| **The Lost Keys** `ER_C05_4` | 5 | `badges >= 4` | Sandgate Guard · Duneholt - Sandgate (203) | ★ ·  | Find the guard's keys in the Sinkwells. | $900, EXPCANDYM x2; +1 pts |  | wired |
| **Who Turns Out the Lamps?** `ER_C05_5` | 5 | `badges >= 4` | Aquifer Lamplighter · Duneholt - Aquifer Quarter (204) | ★ ·  | Show the lamplighter a Ghost-type Pokémon. | $900, EXPCANDYM x2; +1 pts |  | wired |
| **The Dragon of the Palace** `ER_C05_7` | 5 | `badges >= 4` | Palace Storyteller · Elector's Palace - Courtyard (205) | ★ ·  | Show the storyteller a Drampa. | $900, EXPCANDYM x2; +1 pts |  | wired |
| **Water for the Bazaar** `ER_C05_8` | 5 | `badges >= 4` | Aquifer Water-Seller · Duneholt - Aquifer Quarter (204) | ★ ·  | Take the water-seller's jug to the bazaar's tea house. | $900, EXPCANDYM x2; +1 pts |  | wired |
| **The Noon Bell** `OS_OCTAVE_NOON_BELL` | 6 | `badges >= 4` | Sona of the Octave · the Temple of the Noon Sun, outside Duneholt, off the Sunbleach Flats (606) | ★ · 43 | Clay tablet: the old sun temple's light-shaft has filled with sand. Its keeper needs diggers. Its keeper says she knew you'd read this. | $1500, SUNSTONE; +3 pts | The Octave: Sona (4 of 8 in gym order) | wired |
| **Kevin** `OS_KEVIN` | 6 | `badges >= 4` | the Dig Lab interns · the Dig Lab, Duneholt (209) | ★ · 42 | The interns revived a fossil they can't identify. They call it Kevin. Kevin is a rock. Kevin is in the staff photo. | Carbink "Kevin" Lv 28 (STURDY); +2 pts | 15_COMEDY Ossaria bit | wired |
| **The Riddle Trader** `OS_RIDDLE_CARAVAN` | 6 | `badges >= 4` | a caravan trader · Copperdune caravanserai (610) | ★ · 40 | A caravan trader only barters in riddles. She doesn't know the answers either. She wants you to find them. | Trapinch Lv 27 (SHEERFORCE); +2 pts | 15_COMEDY Ossaria bit | wired |
| **Tomb Freight** `OS_TOMB_FREIGHT` | 6 | `badges >= 4` | the freight-depot foreman · Copperdune (610) | ★★ · 43 | A locked railway car bound for Lumen is heavier than its manifest. The Directorate says machine parts. The tomb-guild says grave goods. | $3500; +3 pts | Directorate vs Ossarian Electors | wired |
| **The Mural Gallery's Missing Letter** `OS_UNOWN_MURALS` | 6 | `switch(116) // (switch(195) && badges >= 5)` | Curator-Elect Nasrin Vael · the Mural Gallery, Duneholt (207) | ★★ · 43 | One Unown is missing from the gallery's great inscription, and the sentence is wrong without it. | TM28; +3 pts | Lore: the seventeen Plates were LENT (PROPOSAL 1), and somebody took the word off the wall. The blank stone is the Pilgrim Pass's eighteenth shrine | wired |
| **Something in the Sinkholes** `OS_SINKFIELD` | 7 | `badges >= 5` | a Sinkwells water-carrier · Sinkfield (628) | ★★ · 44 | Something flat and grinning is dragging water-carriers' Pokemon into the Sinkfield sinkholes. | Galarian Stunfisk Lv 31 (MIMICRY); +4 pts | Bleed zone; Imprinted variant | wired |
| **Two Ghosts in the Sand** `CB_JUNO_KESTREL_2` | 7 | `badges >= 4 && var(102) < 10` | Juno · Duneholt Terrace (200) | ★★ · 42 | Share a brazier in Duneholt while Juno and Tessa talk about the people they don't talk about. | EXPCANDYL, JUNO+2; +2 pts |  | wired |
| **The Painted Slab** `PD_RUNERIGUS_SLAB` | 7 | `badges >= 4` | Ossarian Archivist · Duneholt Ruins (200) | ★★ · 42 | Piece together a painted clay tablet in Duneholt's ruins without waking its ancient wrath. | SOFTSAND, Galarian Yamask Lv 44 (WANDERINGSPIRIT); +2 pts |  | wired |
| **The Lost Locket** `ER_C08_1` | 8 | `badges >= 7` | Ashwood Hermit · The Petrified Ashwood (663) | ★ ·  | Find the hermit's locket in the Cinderhorn Caldera. | $1350, EXPCANDYM x3; +1 pts |  | wired |
| **Testing the Ore** `ER_C08_2` | 8 | `badges >= 7` | Barrens Prospector · The Cinderglass Barrens (662) | ★ ·  | Show the prospector a Steel-type Pokémon. | $1350, EXPCANDYM x3; +1 pts |  | wired |
| **The Ring-Day** `OS_RING_DAY` | 14 | `!switch(195) && badges >= 13 && !mega_ring` | Bastian Ore · Bastian's lamp-room, the lowest of the Cragholm Lift Galleries (after Gym 13) (363) | ★ ·  | Bastian wants you in his lamp-room. | SPLITRING, AGGRONITE; +0 pts | Gives the Split Ring (Brann's old ring; the Mega Ring itself comes from AS_FORGE_REMEMBERS at 15 badges) and the Aggronite. Foreshadows the PC's splinter: the ring sings, and sings its own band apart. | wired |
| **Barnacles** `OS_IRON_HEART` | 14 | `switch(195) && badges >= 13 && var(162) >= 3 && choice(:ch12_ruin_ponr) != :ruin` | Bastian Ore · the Cragholm Lift Galleries (after Darkglass Mine) (363) | ★ ·  | Bastian wants a word at the lifts. | AGGRONITE; +0 pts | What a Mega Stone, a ring and a Z-crystal are, before the ring itself (Gym 16) | wired |
| **Amber, Again** `OS_AMBER_AGAIN` | 14 | `badges >= 12` | Sahar Ostrand · Sahar's Dig Lab, Duneholt (209) | ★ · 71 | TABLET: The Old Amber held two things. The Warden kept one. Bring her the other, alive. | AERODACTYLITE; +2 pts |  | wired |
| **The Unquiet Elector** `OS_UNQUIET_ELECTOR` | 14 | `badges >= 12` | an embalmer of Vigil · Vigil (770) | ★★★ · 73 | A dead Elector keeps walking out of his tomb-mirror to vote. The Veiled Synod says the dead are theirs. Vigil says the dead are Vigil's. | Galarian Yamask Lv 60 (WANDERINGSPIRIT); +4 pts (+2 The Rite of Reflection) | Tomb-law vs the Synod; Antumbra joint points | wired |
| **Where the Well Went** `OS_UNDERSANDS` | 14 | `badges >= 13` | Sahar's foreman · the Duneholt Undersands (783) | ★★★★ · 73 | Duneholt's well is dry. The diggers think the water went down. They want someone to follow it. | TELLURICSEED x2, EXPCANDYL x2; +4 pts | Groudon arc prelude; V109 DUNEHOLT_WELL | wired |
| **The Bonewright's Rite** `OS_BONEWRIGHT` | 14 | `badges >= 13` | Curator-Elect Nasrin Vael · Cragholm (360) | ★★★★★ · 75 | Reassemble a whole fossil skeleton from the pieces the Rolls have collected across Ossaria, in the right order, in front of the Curators. | ABILITYCAPSULE; +5 pts | Cragholm fossil revival | wired |
| **Ruin Contract: Resonant Wedges** `RUIN_CT_SEAM_CHARGES` | 14 | `ruin_act4` | Black-Market Broker · Cragholm Deep Seams (Altered Act IV) (360) | ★ · 77 | A fixer pays well to loosen the lift-shaft anchors before Bastian's miners notice. | $15000, ASSAULTVEST; +4 pts |  | wired |
| **Bugs in the Bones** `ER_C14_1` | 14 | `badges >= 13` | Bone-Carter · The Bone-Carters' Camp (930) | ★ ·  | Show the bone-carter a Bug-type Pokémon. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **A Healing Fish** `ER_C14_3` | 14 | `badges >= 13` | Camp Cook · The Bone-Carters' Camp (930) | ★ ·  | Show the cook an Alomomola. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **A Salty Pokémon** `ER_C14_8` | 14 | `badges >= 13` | Jawbone Salt-Miner · The Jawbone Ridge (780) | ★ ·  | Show the salt-miner a Naclstack. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **The Lost Rope** `ER_C14_10` | 14 | `badges >= 13` | Jawbone Climber · The Jawbone Ridge (780) | ★ ·  | Find the climber's rope in Stonesleep. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **Eyes in the Dark** `ER_C14_11` | 14 | `badges >= 13` | Dry Tide Smuggler · The Dry Tide (810) | ★ ·  | Show the smuggler a Dark-type Pokémon. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **Short on Poké Balls** `ER_C14_12` | 14 | `badges >= 13` | Dry Tide Catcher · The Dry Tide (810) | ★ ·  | Bring the catcher 4 Poké Balls. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **A Strong Trunk** `ER_C14_13` | 14 | `badges >= 13` | Jawbone Herder · The Jawbone Ridge (780) | ★ ·  | Show the herder a Phanpy. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **The Lost Spyglass** `ER_C14_15` | 14 | `badges >= 13` | Camp Lookout · The Bone-Carters' Camp (930) | ★ ·  | Find the lookout's spyglass in the Darkglass Mine. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **The Tyrant's Heart** `OS_TYRANT_HEART` | 17 | `badges >= 15` | Curator-Elect Nasrin Vael · the Cragholm lift-house rack; the dig is on the Vertebrae (360) | ★★ · 85 | TABLET: A tyrant's heart lies in the third vertebra. Dig it out whole. | TYRANITARITE, GROUNDIUMZ; +4 pts |  | wired |

### The Rite of Reflection — Antumbra

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **A Book for the Tribunal** `ER_C12_1` | 12 | `badges >= 11` | Athenaeum Librarian · Lucent - Athenaeum Quarter (340) | ★ ·  | Take the librarian's law book to the Tribunal clerk. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **The Lost Lens** `ER_C12_2` | 12 | `badges >= 11` | Mirror City Glazier · The Speculum - Mirror City (346) | ★ ·  | Find the glazier's lens in the Athenaeum Quarter. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **Dark Courtroom** `ER_C12_3` | 12 | `badges >= 11` | Tribunal Lamplighter · Lucent - Tribunal Ward (343) | ★ ·  | Show the lamplighter an Electric-type Pokémon. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **A Dancing Partner** `ER_C12_5` | 12 | `badges >= 11` | Gate of Veils Dancer · Palace of Glass - Gate of Veils (347) | ★ ·  | Show the dancer an Oricorio. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **The Lost Gavel** `ER_C12_12` | 12 | `badges >= 11` | Tribunal Bailiff · Lucent - Tribunal Ward (343) | ★ ·  | Find the bailiff's gavel in Stormwatch Spire. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **A Dragon to Sculpt** `ER_C12_13` | 12 | `badges >= 11` | Mirror City Sculptor · The Speculum - Mirror City (346) | ★ ·  | Show the sculptor a Dragon-type Pokémon. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **A Scroll for the Gate** `ER_C12_16` | 12 | `badges >= 11` | Athenaeum Scribe · Lucent - Athenaeum Quarter (340) | ★ ·  | Take the scribe's scroll to the Gate of Veils. | $1950, EXPCANDYL x3; +1 pts |  | wired |
| **The Still Water** `AN_OCTAVE_STILL_WATER` | 13 | `badges >= 11` | Lento of the Octave (the Rite, read at Glassmere) · the frozen Mirror Mere, past Glassmere (742) | ★ · 69 | Mirror-writing in the reading-pool: the Mirror Mere froze in summer. Its singer won't leave the ice. Her reflection is under it. | $4000, MIRRORHERB; +4 pts | The Octave: Lento (7 of 8 in gym order); the Rite of Reflection | wired |
| **Better Marks** `AN_STUDENT` | 13 | `badges >= 11` | a Lucent student · the Athenaeum, Lucent (344) | ★★ · 69 | Her reflection has been attending lectures for her. It gets better marks. She is furious and wants to sit the final herself. | TWISTEDSPOON; +3 pts | 15_COMEDY Antumbra bit | wired |
| **The Echo That Answers First** `AN_ECHO_HALL` | 13 | `badges >= 12` | Lector Saffi Ivarne · the Speculum, Lucent (346) | ★★★ · 71 | An echo in the Speculum answers questions before they're asked. The Lectors would like to ask it one. | TM48; +4 pts | Mindscape lore; Ilsa foreshadowing | wired |
| **Shadows Fall Upward** `AN_SHADOWS_UP` | 13 | `badges >= 12` | a Vigil medium · the Obsidian Barrows (760) | ★★★ · 71 | In the Barrows, shadows fall upward. Somebody's shadow has fallen all the way up and got stuck on the inverted desert in the sky. | ELEMENTALSEED x2; +4 pts | Antumbra / Ossaria borderland I | wired |
| **It Keeps the Rain In** `AN_UMBRELLA` | 13 | `badges >= 12` | a man with an umbrella · the Antumbra Threshold (743) | ★ · 67 | His umbrella keeps the rain in. He'd like it to keep the rain out. He's tried holding it the other way up. That keeps the rain up. **Twist:** The answer is to open it indoors (which is outdoors here). The tiny storm inside it was a Hatenna that hates noise and was hiding from the Threshold's echoes; it comes with you. | Hatenna Lv 54 (MAGICBOUNCE); +2 pts | 15_COMEDY Antumbra bit | wired |
| **Your Other Half** `AN_OTHER_HALF` | 14 | `badges >= 12` | a Glassmere fisherwoman · Glassmere (753) | ★ · 70 | Her husband came back from the Mere reversed: left-handed, kinder, and worse at fishing. She'd like the old one back. Probably. | Indeedee Lv 70 (PSYCHICSURGE); +3 pts | Mirror gag payoff | wired |
| **Stung Diggers** `ER_C14_2` | 14 | `badges >= 13` | Gravenmoor Gravedigger · Gravenmoor (380) | ★ ·  | Bring the gravedigger 4 Paralyze Heals. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **Lilies for the Camp** `ER_C14_4` | 14 | `badges >= 13` | Gravenmoor Undertaker · Gravenmoor (380) | ★ ·  | Take the undertaker's lilies to the Bone-Carters' Camp. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **The Lost Ring** `ER_C14_5` | 14 | `badges >= 13` | Gravenmoor Widow · Gravenmoor (380) | ★ ·  | Find the widow's ring on the Dry Tide. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **A Fairy Blessing** `ER_C14_6` | 14 | `badges >= 13` | Downflame Pilgrim · Downflame Road (790) | ★ ·  | Show the pilgrim a Fairy-type Pokémon. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **Poisoned Moor** `ER_C14_7` | 14 | `badges >= 13` | Hindmoor Ranger · Hindmoor (781) | ★ ·  | Bring the ranger 4 Antidotes. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **Wool for the Road** `ER_C14_9` | 14 | `badges >= 13` | Hindmoor Shepherd · Hindmoor (781) | ★ ·  | Take the shepherd's wool to the Downflame Road. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **Bread for Hindmoor** `ER_C14_14` | 14 | `badges >= 13` | Downflame Innkeeper · Downflame Road (790) | ★ ·  | Take the innkeeper's bread to the Hindmoor ranger. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **Voices from the Grave** `ER_C14_16` | 14 | `badges >= 13` | Gravenmoor Medium · Gravenmoor (380) | ★ ·  | Show the medium a Psychic-type Pokémon. | $2250, EXPCANDYXL; +1 pts |  | wired |
| **Nine Hundred and Ninety-Nine** `AN_GIMMIGHOUL_COINS` | 15 | `badges >= 13` | a lantern-priest · Gravenmoor (380) | ★★ · 75 | Gimmighoul coins keep turning up in the Gravenmoor collection plates. The priests want to know where they're coming from. **Twist:** Wraps the existing Gimmighoul coins hunt in a Trial quest; the chest is a Gimmighoul who has been tithing. | RELICGOLD, GIMMIGHOULCOIN x9; +3 pts | POKEMON_AVAILABILITY §3 Gimmighoul hunt | wired |
| **Behind the Glass** `AN_BEHIND_THE_GLASS` | 15 | `badges >= 14` | Archseer Dask's reflection · the Palace of Glass, Lucent (347) | ★★★★★ · 81 | Antumbra's last rite: spend one night as your own reflection. | ABILITYPATCH; +5 pts | Mirror gag payoff; Ruin Route seed | wired |
| **Ruin Contract: Silence the Outer Chapels** `RUIN_CT_DEAD_BELLS` | 15 | `ruin_act4` | Veil Whisperer · Gravenmoor Nave Steps (Altered Act IV) (380) | ★ · 80 | Silence the outer Synod bell-wardens so Gravenmoor's Dead Phase spills across the valley. | $16000, WEAKNESSPOLICY, DUSKSTONE; +4 pts |  | wired |
| **Patching Up** `ER_C15_1` | 15 | `badges >= 14` | Noonless Road Traveller · The Noonless Road (800) | ★ ·  | Bring the traveller 2 Potions. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **Road Wounds** `ER_C15_6` | 15 | `badges >= 14` | Noonless Road Medic · The Noonless Road (800) | ★ ·  | Bring the medic 4 Super Potions. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **The Lost Beads** `ER_C15_9` | 15 | `badges >= 14` | Noonless Road Pilgrim · The Noonless Road (800) | ★ ·  | Find the pilgrim's prayer beads in the Barrow Sanctum. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **Three Short** `ER_C15_11` | 15 | `badges >= 14` | Noonless Road Ranger · The Noonless Road (800) | ★ ·  | Bring the ranger 3 Ultra Balls. | $2400, EXPCANDYXL x2; +1 pts |  | wired |
| **Dreamwalker** `AN_SHIV` | 18 | `badges >= 17` | Lector Saffi Ivarne · the dusk-chapels of Gloaming (440) | ★★★★ · 89 | A stranger has been walking through other people's dreams in Gloaming and leaving them better rested. The Lectors want a word. | MAGICALSEED; +3 pts | CAMEOS.md #7 'Dreamwalker' (FESTIVAL_SHIV) | wired |
| **The Smile Behind the Glass** `AN_SMILE_BEHIND_GLASS` | 21 | `badges >= 18` | Lector Saffi Ivarne · the Speculum, Lucent (346) | ★★ · 92 | MIRROR-WRITING: Somebody's reflection in the Speculum is smiling with too many teeth. | MAWILITE; +3 pts |  | wired |

### The Hall of Petitions — Crownhaven

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **The Eevee Octave** `CR_OCTAVE` | 2 | `` | Vesper Lindqvist · backstage at the Lantern Theatre, Saltmere (asked); the Glassfall Memorial Garden, Crownhaven (145) | ★ · 90 | Vesper asked you to look in on the eight singers of the Octave as your road takes you through the kingdoms. | EEVIUMZ, Eevee Lv 70 (ADAPTABILITY); +5 pts | The gauntlet runs in the order you helped the singers (each Eeveelution uses its Z-move); S177 EEVEE_OCTAVE_DONE | wired |
| **The Ninth Verse** `CR_OCTAVE_NINTH_VERSE` | 19 | `badges >= 18 && octave_helped >= 7 && choice(:ch12_ruin_ponr) != :ruin` | Carol of the Octave · the Glassfall Memorial Garden, Crownhaven (489) | ★ · 92 | Petition, sealed in eight waxes: a singer is writing the Octave's Festival song and needs someone who has met them all. | $6000, PPUP x3; +4 pts | The Octave: Carol (always 8 of 8); she sends for Vesper | wired |
| **Lost Property** `CR_LOST_PROPERTY` | 19 | `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin` | the lost-property clerk · the Court of Eight Pavilions (499) | ★ · 92 | The Festival lost-property tent has one item. Every day. It's an eel receipt. | RARECANDY x2; +2 pts | Roman never lies (PROPOSAL 3A). It has never been this inconvenient (2026-12-24; it was Kestrel, of the old story) | wired |
| **The Pavilion Line** `CR_DELEGATION_DISPUTE` | 19 | `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin` | Clerk-Superior Amadeus Fenwright · the Court of Eight Pavilions (499) | ★★ · 92 | Ashkaar's pavilion is four inches over the line into Isenmar's. Neither delegation will speak to the other. Both will speak to you. | PPMAX; +3 pts | War outcome flavour | wired |
| **Invitations to the Masque** `CR_MASQUE_INVITES` | 19 | `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin` | the Basilica steward · the Basilica Close (483) | ★★ · 92 | Deliver eight invitations to the Night of Masques. One recipient doesn't exist. One is dead. One is you. | RARECANDY x2; +3 pts | Night of Masques staging | wired |
| **The Treasurer's Other Ledger** `CR_HOLLIS_LEDGER` | 19 | `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin` | an anonymous petition · the Accord Palace (486) | ★★★ · 90 | An unsigned petition, sealed with all eighteen kingdom seals: Treasurer Stoke keeps a second ledger. | $12000; +4 pts | ACCORD / :MERIDIAN standing (2026-12-24: he was Chancellor Hollis; Commander Hollis of the Mandate is somebody else) | wired |
| **An Old Man's Errand** `CR_VALENS_ERRAND` | 19 | `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin` | the old gardener · the Memorial Garden (489) | ★★★ · 90 | The Memorial Garden's old gardener would like something fetched that he can't bend down to pick up any more. | PPMAX, RES+1; +4 pts | The Glassfall, from somebody who was only there for the hedges (2026-12-24; it was Sovereign Valen, who is dead in this story) | wired |
| **Eighteen Shrines** `CR_EIGHTEEN_SHRINES` | 20 | `badges >= 18` | the Pilgrim's Rest keeper · Pilgrim's Rest (890) | ★ · 90 | Eighteen roadside shrines on the Pilgrim Pass, one per Plate. Ashkaar charges a toll at six of them. | FIRESTONE, WATERSTONE, THUNDERSTONE, LEAFSTONE, ICESTONE; +4 pts | Ashkaar tolls (pay, fight or talk) | wired |
| **Hand of the Accord** `CR_ACCORD_CHAMPIONS` | 21 | `switch(160)` | Clerk-Superior Amadeus Fenwright · the Hall of Petitions (496) | ★★★★★ · 95 | Answer one petition from every kingdom in a single day. Each is a battle. Each Warden who still speaks to you sends one. | MASTERBALL; +5 pts | Postgame Warden's Gauntlet (S160) | wired |
| **The Meteor Champion** `CR_LIN` | 22 | `switch(160)` | a petition in a hand nobody recognises · Ferrow Lighthouse (105) | ★★★★ · 100 | A petition arrives from nowhere: 'Come back to where you landed.' | ABILITYPATCH; +5 pts | CAMEOS.md #8 (FESTIVAL_LIN superboss) | wired |
| **Ruin Post-Game: The Unimprinted Remnant** `RUIN_CT_VEIL_REMNANT` | 22 | `switch(160) && switch(265)` | Your Reflection · Upper Crownhaven Cracked Mirror (Ruin Post-Game) (483) | ★ · 100 | With Arceus's Ring shattered, something colorless still waits inside Crownhaven's cracked mirror. | $50000, MASTERBALL, ABILITYPATCH x2; +6 pts |  | wired |

### The Registry — Velmora

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Crownhaven Encore** `PG_MELOETTA` | 22 | `switch(160) && switch(270)` | Dorian Pell · the Pell Playhouse stage door (Saltmere) (154) | ★ · 90 | A gold playbill, in Dorian's hand: "She held back in Act One so you could shine, darling. Opening Night is hers." | MAGICALSEED x3; +3 pts | S271 PG_T1_MELOETTA; Gym 1's Meloetta, caught on her last bar | wired |
| **The Masks of Gloamwood** `PG_OGERPON` | 22 | `switch(160) && switch(270)` | Juno · the Bride Tree (the Bride Grove) (708) | ★ · 92 | Juno, at the Bride Tree: three shapes at the border stones, and a small one that still watches the road. | PPMAX, JUNO+1; +3 pts | S272 PG_T1_OGERPON; Ogerpon joins the party only here (continuity fix 3) | wired |
| **The Bitter Mochi Seal** `PG_PECHARUNT` | 22 | `switch(160) && switch(270)` | Mother Gutter · the Moon Market (Underveil) (423) | ★ · 91 | A Sweetrot echo under the Moon Market. Wenlow's notes are the lead: his handwriting, all the way down the margin. | BLACKSLUDGE, EXPCANDYXL x2; +3 pts | S273 PG_T1_PECHARUNT; the Lightless Deep's boss, back for one more | wired |
| **The Stonesleep Braille** `PG_REGIS` | 22 | `switch(160) && switch(270)` | Sahar · the Stonesleep monolith (788) | ★ · 90 | Sahar has read the whole monolith under Stonesleep. It isn't a warning. | ABILITYPATCH; +4 pts | S274 PG_T1_REGIS; six legends across Ossaria, Isenmar and Zenith | wired |
| **The Three Mirror Lakes** `PG_LAKES` | 22 | `switch(160) && switch(270)` | Archseer Dask and Ilsa · the Speculum (Lucent) (346) | ★ · 90 | Three ripples on three lakes, with nothing under them. Dask and Ilsa heard them the same night. | ELEMENTALSEED x3, ILSA+1; +3 pts | S275 PG_T1_LAKES | wired |
| **Project NULL, Unmasked** `PG_TYPENULL` | 22 | `switch(160) && switch(270)` | the sealed cradle · the Directorate Black Site (699) | ★ · 92 | The Black Site's cradle is still sealed, and still powered. Something in it has been waiting for somebody to come back. | ABILITYCAPSULE; +4 pts | S276 PG_T1_TYPENULL; Glass Horizon 3.1 | wired |
| **The Pit-Dojo Scrolls** `PG_KUBFU` | 22 | `switch(160) && switch(270)` | Kaito · the Iron Pit (Ironreach) (263) | ★ · 90 | Kaito: "Five rounds. No items. You're the Champion; you can afford to lose." | PPMAX; +3 pts | S277 PG_T1_KUBFU; Kubfu (gift) and both scroll towers | wired |
| **Roamers, Guardians and Encores** `PG_ROAMERS` | 22 | `switch(160) && switch(270)` | the Wardens' pinned rumours · the Registry board (493) | ★ · 91 | Eighteen columns of rumours, one legend or mythical tied to each Warden's kingdom. Settle eight and Larch will call the column filled. | MASTERBALL; +4 pts | S278 PG_T1_ROAMERS; map events call pf_registry_roamer(:SPECIES); clears at 8 settled (Registry::ROAMERS_NEEDED) | wired |
| **The Eleven Bleed Rifts** `PG_UBS` | 22 | `switch(279)` | Ysolde · Gravenmoor (380) | ★ · 92 | Ysolde: "The Glass is mending. Slowly. Things are getting through while it does." **Twist:** Giratina's wound (Ch15) is still open; ten kingdom-matched rifts, Poipole from the last. S280. | BEASTBALL x5, EXPCANDYXL x3; +4 pts |  | wired |
| **Guardians of the Shardfall** `PG_TAPUS` | 22 | `switch(279)` | Edda · the Shardfall Isles ferry (905) | ★ · 92 | The quarantine's first islands. Edda's ferry runs there now. **Twist:** Four Tapus, each guarding a monolith; the terrain changes on bar breaks. S281. | TERRAINEXTENDER, PPMAX; +4 pts |  | wired |
| **The Four Cursed Stakes of Aurelius** `PG_RUIN_QUARTET` | 22 | `switch(279)` | Sahar and Celestine · the Hall of Unearthing (Duneholt) (200) | ★ · 93 | The Gilded King's four curses, buried in four kingdoms' shrines under sixteen stakes. **Twist:** Wo-Chien, Chien-Pao, Ting-Lu, Chi-Yu; stakes tracked in the quest log. S282. | ABILITYPATCH, EXPCANDYXL x3; +4 pts |  | wired |
| **Prism Echoes** `PG_PARADOX` | 22 | `switch(279)` | Larch · the Shardfall deep crater (905) | ★ · 94 | Where the Bleed made echoes of the past and the future. **Twist:** Two three-legend Paradox anomalies as 2-bar bosses. S283. | BOOSTERENERGY x2, EXPCANDYXL x3; +4 pts |  | wired |
| **Crown of the Hoarwood** `PG_CALYREX` | 22 | `switch(279) && map_built(701) && map_built(760)` | Anja and Ysolde · the Great Tally (Rimeholt) (306) | ★ · 93 | Anja and Ysolde's winter legend: two steeds and a king who lost his harvest. **Twist:** Glastrier (the Hoarwood, :FROZEN_LAKE) and Spectrier (the Obsidian Barrows, :HOLLOW_CATHEDRAL), Lv 93 bar bosses caught on their last bar; then Calyrex at the Hoarwood's harvest field and the Reins of Unity. | REINSOFUNITY; +4 pts | S284 PG_T2_CALYREX; the card waits until the Hoarwood (701) and the Obsidian Barrows (760) are built | wired |
| **The Thawed Sea and the Deep Seams** `PG_WEATHER_TRIO` | 22 | `switch(160) && switch(285)` | Anja and Sahar · the Whalebone Keep ice vault (308) | ★ · 98 | Kyogre and Groudon, awake and unbound. Anja and Sahar were there the first time. **Twist:** 3-bar rematches, :catch => :last_bar; both open Rayquaza. | +5 pts | S286 PG_T3_WEATHER; Kyogre in the Vault Depths (318); Groudon (783) and the summit wait on their maps | wired |
| **Ideals, Truth and the Husk** `PG_TAO_TRIO` | 22 | `switch(285)` | Rook and Sigrun · the Stormwatch Spire roof (746) | ★ · 98 | Zekrom over Zenith. Reshiram chose Sigrun, so Sigrun tests you first. **Twist:** Zekrom and Reshiram rematches, then Kyurem and the DNA Splicers. S287. | DNASPLICERS, PPMAX x2; +5 pts |  | wired |
| **The Distortion Core** `PG_GIRATINA` | 22 | `switch(285) && switch(268)` | Archseer Dask · Vigil's Grave Glass (910) | ★ · 98 | Dask: "The wound in its side. It never closed. Go and see it. Don't look back on the way in." **Twist:** Giratina Origin Lv 98 with the Griseous Core, :catch => :last_bar; the rifts stop opening after. S288. | GRISEOUSCORE, ABILITYPATCH; +5 pts |  | wired |
| **The Order** `PG_ZYGARDE` | 22 | `switch(285)` | Ilsa · Harlan's plinth (the Basilica garden) (483) | ★ · 98 | The Cell on the plinth, and every other Cell in Velmora. **Twist:** Zygarde Complete; already the PC's if ZYGARDE_CHOOSES (P3), then this is its 100% form. S289. | ABILITYPATCH, EXPCANDYXL x4; +5 pts |  | wired |
| **Echoes of Distant Worlds** `PG_BOX_LEGENDS` | 22 | `switch(285)` | Larch · the Registry board (493) | ★ · 98 | Three sets of things that were never Velmora's: Creation and Life, Light and Crown, Tera and Apex. **Twist:** The box legends in three anomaly sets, each with a cameo or Warden guide. S290-S292. | ADAMANTCRYSTAL, LUSTROUSGLOBE, PPMAX x2; +5 pts |  | wired |
| **What Was Lent** `PG_ARCEUS` | 22 | `switch(285) && switch(267) && !switch(265); after PG_WEATHER_TRIO, PG_TAO_TRIO, PG_GIRATINA, PG_ZYGARDE` | the eighteen Wardens · the Prism Arena (491) | ★ · 100 | On the Ring, the eighteen Wardens stand at the pylons, empty-handed, because they want to see. **Twist:** Arceus Lv 100 with the Legend Plate, 4 bars, :catch => :last_bar. Never on the Ruin Route (S265), never after the Gilded Chain. S294. | MASTERBALL, ABILITYPATCH x2; +5 pts |  | wired |
| **Episode 1: The Open Harbor** `PG_EP1` | 22 | `switch(160) && switch(270) && !switch(265)` | Dorian ·  (491) | ★ · 93 | Crownhaven's opera opens tonight without a censor. Dorian kept you a seat. | $20000, BOTTLECAP x2; +3 pts | [:POSTGAME] | wired |
| **Episode 2: Braille & Mirrors** `PG_EP2` | 22 | `switch(160) && switch(270) && !switch(265); after PG_EP1` | Mila ·  (788) | ★ · 94 | The Braille at Stonesleep is warm to the touch. Try the west chamber. | $20000, ABILITYCAPSULE, BOTTLECAP x2; +3 pts | [:POSTGAME] | wired |
| **Episode 3: Null & Iron Scrolls** `PG_EP3` | 22 | `switch(160) && switch(270) && !switch(265); after PG_EP2` | Roman ·  (699) | ★ · 95 | The bulkhead at the old Black Site has blown. Roman is going in. | $25000, PPMAX x2, BOTTLECAP x3; +3 pts | [:POSTGAME] | wired |
| **Episode 4: Wings Over Hallow Strait** `PG_EP4` | 22 | `switch(160) && switch(270) && !switch(265); after PG_EP3` | Odessa ·  (900) | ★ · 96 | Three winged gales broke out over the peaks. Odessa is at Hallow Strait. | $25000, ABILITYPATCH; +3 pts | [:POSTGAME] | wired |
| **Episode 5: Canopy & Moon** `PG_EP5` | 22 | `switch(160) && switch(270) && !switch(265); after PG_EP4` | Ysolde ·  (768) | ★ · 97 | Half the Dreaming Quarter hasn't woken since midnight. Find Ysolde. | $30000, GOLDBOTTLECAP; +3 pts | [:POSTGAME] | wired |
| **Episode 6: Tempest & Ember** `PG_EP6` | 22 | `switch(160) && switch(270) && !switch(265); after PG_EP5` | Rook ·  (742) | ★ · 98 | Three beasts are running the old circuit. Rook is at Mirror Mere. | $30000, ABILITYPATCH, PPMAX x3; +3 pts | [:POSTGAME] | wired |
| **Episode 7: Truth, Ideals & Starfall** `PG_EP7` | 22 | `switch(160) && switch(270) && !switch(265); after PG_EP6` | Tamsin ·  (973) | ★ · 99 | Five Wardens each found something quiet. Tamsin is at Driftwood Bastion. | $40000, GOLDBOTTLECAP, BEASTBALL x10; +3 pts | [:POSTGAME] | wired |
| **Episode 8: The Unfiled Vault** `PG_EP8` | 22 | `switch(160) && switch(270) && !switch(265); after PG_EP7` | Harlan ·  (491) | ★ · 100 | Orin Vey asked for a parole hearing, at the Prism Arena in Crownhaven. | $40000, ABILITYPATCH, GOLDBOTTLECAP; +3 pts | [:POSTGAME] | wired |
| **Episode 9: The Nineteenth Dais** `PG_EP9` | 22 | `switch(160) && switch(270) && !switch(265); after PG_EP8` | Reid ·  (491) | ★ · 101 | Five challengers want the Champion's title. The Prism Arena, Crownhaven. | $100000, GOLDBOTTLECAP x2; +3 pts | [:POSTGAME] | wired |
| **The Living Atlas** `PG_CHAIN_ATLAS` | 22 | `switch(160) && switch(270) && !switch(265)` | Professor Larch ·  (970) | ★ · 93 | Fill 150 pages of the Living Atlas, then see Professor Larch on Breakwater Reach. | +3 pts | [:POSTGAME] | wired |
| **The Unfiled Ledger** `PG_CHAIN_LEDGER` | 22 | `switch(160) && switch(270) && !switch(265)` | Broker Maren ·  (973) | ★ · 93 | Falk's first siphon cache is humming under Lumen's Lowlight. Break it. | +3 pts | [:POSTGAME] | wired |
| **The Seven Hearths** `PG_CHAIN_HEARTHS` | 22 | `switch(160) && switch(270) && !switch(265)` | Marisol ·  (140) | ★ · 93 | Saltmere's breakwater crew needs three lengths of salvaged timber. | +3 pts | [:POSTGAME] | wired |
| **The Quiet Vigil** `PG_CHAIN_VIGIL` | 22 | `switch(160) && switch(270) && !switch(265)` | Harlan ·  (970) | ★ · 93 | The first Zygarde Core: the cliff road by Breakwater Reach. | +3 pts | [:POSTGAME] | wired |

## Part 2. Full scripts of the wired quests (Chapters 1–4, and the Eevee Octave across the game)

Conventions: *italics* = narration box; **Name** _(expression)_ = a character line (`pf_say`: the face beside the box for the story cast with portrait art, else a name label); _(expression, bubble)_ = the rare speech-bubble beat;
[stage] = what the map event shows (the map builder stages it); [if ...] = a `Prismfall::Conditions` check; `> option` = a choice.

### The Quiet Way

#### The First Lesson (`EL_FIRST_LESSON`)

*Chapter 1 · Brother Teasel, the wayshrine by the Accord plaque (map 100) · rank 1 · 2 points · unlock `switch(103) or (switch(195) and var(150) >= 3)`*

Do one kind thing in Ferrow's Landing that nobody asked you to do. Then go back to Brother Teasel.

**Quest log steps:** `listen`: Do one kind thing nobody asks of you. Don't tell Brother Teasel what it was. · `return`: You did something. Go back to the wayshrine.

**Reward:** ORANBERRY x2; silent: RES+1; +2 pts. **Touches:** Resonance (Harmony +1 for keeping quiet); starts the realm-wide Quiet Deeds tally.

**Scene `offer`** (event: `pf_quest_run(:EL_FIRST_LESSON, :offer)`)

- [stage] A young monk in grey stands by the wayshrine, a rope of paper lanterns strung over his head. His lips move.
- *Brother Teasel is saying something. You can't hear a word of it.*
- **Brother Teasel** _(neutral)_: ...I SAID, WELCOME TO THE QUIET WAY.
- **Brother Teasel** _(shocked)_: Oh no. Oh, I'm so sorry. That's the loudest I've been in four years.
- **Brother Teasel** _(neutral)_: I keep the wayshrine. Folk hang their troubles on the rope, and somebody takes one down and makes it lighter.
- **Brother Teasel** _(neutral)_: But the first lesson isn't on the rope. The first lesson is: do one kind thing nobody asked you to do.
- **Brother Teasel** _(happy)_: Then come back. Don't tell me what it was. The Root will have heard.
- **CHOICE:** **Brother Teasel**: Will you take the first lesson?
  - > I'll try.
    - [quest accepted]
    - **Brother Teasel** _(happy)_: Go gently. Most people need three goes.
    - [if `deeds >= 1`]
      - **Brother Teasel** _(shocked)_: ...Oh. You already have, haven't you. I can tell.
      - [quest step: return]
  - > Not now.
    - **Brother Teasel** _(neutral)_: The rope will still be here. So will I. Quietly.

**Scene `return`** (event: `pf_quest_run(:EL_FIRST_LESSON, :return)`)

- [if `deeds >= 1`]
  - **Brother Teasel** _(happy)_: Oh. You did something. You've got the look. Like you just put a stone down.
  - **CHOICE:** Tell him what you did?
    - > Tell him everything.
      - *You tell him. All of it. With gestures.*
      - **Brother Teasel** _(neutral)_: Mm. Mm-hm. And then you hung it all back up. Mm.
      - **Brother Teasel** _(deadpan)_: That's called boasting. Half a lantern.
      - [-1 The Quiet Way points]
      - [quest complete: boasted]
    - > Say nothing.
      - *You say nothing. Teasel nods as if you'd said a great deal.*
      - **Brother Teasel** _(happy)_: Good. That's the whole lesson. You only needed one go.
      - [quest complete: silent]
  - **Brother Teasel** _(neutral)_: The Quiet Way keeps counting, wherever you go. Mother Aldreth in Briarwick keeps the tally. She'll know.
  - **Brother Teasel** _(neutral)_: And the rope's yours now. Anything hanging there, you may take down.
- [else]
  - **Brother Teasel** _(neutral)_: Not yet. You'll know when. So will I, somehow. It's a bit unsettling.

**Scene `deed_washing`** (event: `pf_quest_run(:EL_FIRST_LESSON, :deed_washing)`)

- *A shirt has blown off the washing line and wrapped itself round a kelp rack.*
- **CHOICE:** Hang it back up?
  - > Hang it up.
    - *You peg the shirt back on the line. Nobody sees.*
    - [quiet deed recorded: fl_washing]
    - [if `quest_step(:SELF) == :listen`]
      - [quest step: return]
  - > Leave it.

**Scene `deed_rope`** (event: `pf_quest_run(:EL_FIRST_LESSON, :deed_rope)`)

- **Rope-skipping girl** _(sad)_: We need a third to turn the rope. We can't finish the rhyme with two.
- [stage] The rope-skipping girls hold out the loose end.
- **CHOICE:** Turn the rope?
  - > Turn it.
    - *You turn the rope. The girls skip all the way through the counting rhyme, to the very last Plate.*
    - *"...and one that no one counted!" They collapse, laughing.*
    - [quiet deed recorded: fl_rope]
    - [if `quest_step(:SELF) == :listen`]
      - [quest step: return]
  - > Not now.

**Scene `deed_sailor`** (event: `pf_quest_run(:EL_FIRST_LESSON, :deed_sailor)`)

- *The old sailor sits facing the empty berth where the ferries used to come in.*
- **CHOICE:** Sit with him?
  - > Sit.
    - *You sit. He doesn't say anything. After a while he pats your knee twice and gets up.*
    - [quiet deed recorded: fl_sailor]
    - [if `quest_step(:SELF) == :listen`]
      - [quest step: return]
  - > Walk on.

**Scene `deed_kelp`** (event: `pf_quest_run(:EL_FIRST_LESSON, :deed_kelp)`)

- *A basket of drying kelp has tipped into a puddle. The kelp-drier is at the far end of the racks, not looking.*
- **CHOICE:** Rinse and re-hang it?
  - > Do it.
    - *It takes a while. Your hands smell of the sea for an hour.*
    - [quiet deed recorded: fl_kelp]
    - [if `quest_step(:SELF) == :listen`]
      - [quest step: return]
  - > Leave it.

#### The Tart Thief (`EL_TART_THIEF`)

*Chapter 1 · Wenna Hale, the tart stall on the quay (map 100) · rank 1 · 2 points · unlock `switch(103)`*

Someone keeps stealing Wenna Hale's bramble tarts. Brother Teasel's note on the lantern: "The thief is hungry, not wicked."

**Quest log steps:** `ask`: Wenna's tarts keep vanishing. Watch the stall. · `chase`: A Nickit with jam on its whiskers! Follow it round Ferrow's Landing. · `loft`: The crumbs lead up into Tidewatch Station's loft. · `return`: Tell Wenna what happened to her tarts.

**Reward:** $200, ORANBERRY x3; +2 pts. **Touches:** Mina, packing for Reid because he won't say he hasn't got any food (2026-12-24; it was Kestrel, of the old story). Reid's flaw, seen early and small.

**Scene `offer`** (event: `pf_quest_run(:EL_TART_THIEF, :offer)`)

- **Wenna** _(worried)_: Twelve tarts this morning. Nine by the time I'd turned round. Six by the time I'd turned back.
- **Wenna** _(angry)_: It's not the gulls. Gulls don't take the paper cases with them.
- **Wenna** _(neutral)_: Watch the stall for me? I'll pay you in tarts. Well. In whatever tarts survive.
- **CHOICE:** Watch the stall?
  - > Of course.
    - [quest accepted]
    - **Wenna** _(happy)_: You're a treasure. Stand by the barrels, look casual. Not that casual.
  - > Maybe later.
    - **Wenna** _(neutral)_: I'll be here. Getting robbed.

**Scene `sighting`** (event: `pf_quest_run(:EL_TART_THIEF, :sighting)`)

- [if `chase(:SELF) == 0`]
  - *Something small and russet slips out from under the stall with a tart in its jaws.*
  - *It's a Nickit! It sees you, freezes, and bolts for the kelp racks.*
  - [chase advance]
  - [quest step: chase]
  - [end scene]
- [if `chase(:SELF) == 1`]
  - [stage] Kelp racks. The kelp-drier yelps as a russet streak tears through the hanging kelp.
  - *The Nickit leaves a trail of pastry flakes and vanishes under the pier.*
  - [chase advance]
  - [end scene]
- [if `chase(:SELF) == 2`]
  - *Under the pier: crumbs, a paper case, and two bright eyes. The Nickit squeezes out the far side.*
  - *It scampers up the lighthouse steps.*
  - [chase advance]
  - [end scene]
- [if `chase(:SELF) == 3`]
  - **Hesper** _(angry)_: THAT ANIMAL IS EATING MY GERANIUMS.
  - *The Nickit leaps the lighthouse wall and makes for Tidewatch Station, tail high.*
  - [chase advance]
  - [quest step: loft]

**Scene `loft`** (event: `pf_quest_run(:EL_TART_THIEF, :loft)`)

- [if `quest_flag(:SELF, :talked)`]
  - *The Nickit peers down from the rafters. Mina pretends to be a hay bale.*
  - [continue: nickit]
  - [end scene]
- [stage] The Nickit dives into the hay. Mina sits up out of it with a bramble tart in each hand.
- **Mina** _(shocked)_: I can explain!
- [if `var(102) < 2`]
  - **Mina** _(sad)_: They're not for me. They're for Reid. He's packed three shirts, a map and a rope. He hasn't packed any FOOD. He says he'll win some.
- [else]
  - **Mina** _(sad)_: They're not for me. They're for Reid. He wrote. Three pages, and he never said one word about dinner. So I'm posting him some.
- **Mina** _(deadpan)_: You can't win dinner. I've told him. So I'm doing it, and the Nickit's helping, because it's better at it than I am.
- **CHOICE:** Mina has been stealing tarts for her brother.
  - > You could have just asked Wenna.
    - **Mina** _(blush)_: And say what? 'Please, my brother forgot he eats'? He'd DIE. Everybody on this pier thinks he's got it handled. You can't tell.
  - > Split the evidence?
    - *You hold out a hand. Mina thinks about it for a long time, then gives you the smaller one.*
    - **Mina** _(smug)_: There. Now you did it too.
  - > I'm telling Wenna.
    - **Mina** _(panic)_: No! Fine. FINE. But say it was me. Don't say who it's for.
- *The Nickit plants itself in front of its hoard and growls at you, every hair on end.*
- **Mina** _(smug)_: It thinks you're after the stash. You can fight it if you want. It likes people who win.
- **Mina** _(happy)_: It liked me straight away. I didn't even have to win.
- [continue: nickit]

**Scene `nickit`** (event: `pf_quest_run(:EL_TART_THIEF, :nickit)`)

- [battle] Nickit Lv 7 (STAKEOUT)
  - on caught:
    - **Mina** _(surprised)_: Oh! It went with you.
    - **Mina** _(happy)_: That's all right, we've got enough tarts. Feed it BEFORE it's hungry. After's too late.
    - [quest step: return]
  - on won:
    - *The Nickit scrambles up into the rafters to sulk. It'll come down when it's hungry.*
    - **Mina** _(deadpan)_: You knocked out a pastry thief. I'm telling everyone.
  - on lost:
    - **Mina** _(happy)_: You lost to a NICKIT!
    - **Mina** _(smug)_: I won't tell. I'll only tell Reid. He needs cheering up.

**Scene `return`** (event: `pf_quest_run(:EL_TART_THIEF, :return)`)

- **Wenna** _(neutral)_: Well? Who's my thief?
- [if `quest_flag(:SELF, :told)`]
  - *You tell her about the Nickit, and the loft, and Mina.*
  - **Wenna** _(sad)_: Mina. Oh, that girl. It'll be for her brother, then.
  - **Wenna** _(neutral)_: He came by on the Tuesday and told me he was all sorted. Nobody who's all sorted says it three times.
  - **Wenna** _(neutral)_: I've baked two dozen too many since the day they called the circuit. There's always one who won't ask.
  - [quest complete: told]
- [else]
  - *You tell her about the Nickit. Just the Nickit.*
  - **Wenna** _(deadpan)_: Mm. And this Nickit's about Mina's height, is it? Talks a lot?
  - **Wenna** _(happy)_: Don't fret, love. I bake two dozen too many on purpose, the week the circuit opens. There's always one who won't ask.
  - [quest complete: kept]
- **Wenna** _(neutral)_: I'll leave a box by the station door. No name on it. Nobody has to ask anybody for anything.

#### The Scarecrow Walks (`EL_SCARECROW`)

*Chapter 1 · Coll Hale, the Hale farmhouse (map 523) · rank 1 · 2 points · unlock `switch(103) or (switch(195) and var(150) >= 3)`*

Coll Hale's scarecrow keeps moving to a different field. Coll did not build a scarecrow.

**Quest log steps:** `ask`: Look at the 'scarecrow' in the Hale orchard on Windfall Row. Don't let it see you looking. · `bottle`: It hates the rain. Ask Wenna in Ferrow's Landing for her Squirt Bottle. · `water`: Water the scarecrow.

**Reward:** spooked: $300; spared: MIRACLESEED, RES+1; +2 pts. **Touches:** Resonance (Harmony +1 if you leave it be); the Sudowoodo can be caught after Badge 2.

**Scene `offer`** (event: `pf_quest_run(:EL_SCARECROW, :offer)`)

- **Coll** _(deadpan)_: Scarecrow's moved again.
- **Coll** _(neutral)_: Monday it was in the plum rows. Tuesday, the pears. This morning it was in my chair.
- **Coll** _(deadpan)_: I didn't build a scarecrow.
- **CHOICE:** Look into it?
  - > I'll look.
    - [quest accepted]
    - **Coll** _(neutral)_: Have a look at it. Don't let it see you looking.
  - > Not now.
    - **Coll** _(deadpan)_: Fine. It'll be in the kitchen by supper, I expect.

**Scene `watch`** (event: `pf_quest_run(:EL_SCARECROW, :watch)`)

- *It's a scarecrow. Probably. It has a lot of very green hands.*
- *A drop of rain lands on it. The scarecrow shudders, and edges sideways under the nearest tree.*
- *Scarecrows don't do that. Wenna keeps a Squirt Bottle for her window boxes...*
- [quest step: bottle]

**Scene `bottle`** (event: `pf_quest_run(:EL_SCARECROW, :bottle)`)

- [if `has_item(:SQUIRTBOTTLE)`]
  - **Wenna** _(happy)_: You've got it already! Go on, give it a good soak.
  - [end scene]
- **Wenna** _(shocked)_: Coll's scarecrow? We haven't got a scarecrow.
- **Wenna** _(neutral)_: Take the bottle. If it's a Pokémon, it'll thank you. If it's a scarecrow, nobody's lost anything but water.
- [receive SQUIRTBOTTLE x1]
- [quest step: water]

**Scene `water`** (event: `pf_quest_run(:EL_SCARECROW, :water)`)

- *The scarecrow stands very, very still. It is trying extremely hard to be a tree.*
- **CHOICE:** Water the scarecrow?
  - > Give it a squirt.
    - *You give it a squirt.*
    - *The 'scarecrow' screams, rips its roots out of the ground and charges!*
    - [battle] Sudowoodo Lv 10 (ROCKHEAD)
      - on won:
        - *The Sudowoodo bolts into the plum rows, sobbing dry tears. It was far too frightened to stay in a ball.*
        - **Coll** _(deadpan)_: ...It was a Sudowoodo.
        - **Coll** _(neutral)_: It'll be back. It always comes back to the plums. Come and try again when you've a couple of badges and it's calmed down.
        - [quest complete: spooked]
      - on lost:
        - *The Sudowoodo stops attacking and goes back to being a tree, looking smug.*
  - > Leave it be.
    - *You put the bottle away. The scarecrow relaxes so hard that a leaf falls off.*
    - *The Rookidee stay out of the orchard all afternoon.*
    - **Coll** _(neutral)_: ...Leaving it, are you. All right. It's a better scarecrow than a scarecrow, I'll give it that.
    - [quest complete: spared]

**Scene `rematch`** (event: `pf_quest_run(:EL_SCARECROW, :rematch)`)

- *The Sudowoodo is guarding the plum rows. It has stopped shaking. It eyes your badge case, then your Squirt Bottle.*
- **CHOICE:** Challenge it?
  - > Challenge it.
    - [battle] Sudowoodo Lv 20 (ROCKHEAD)
      - on caught:
        - **Coll** _(neutral)_: Taking the scarecrow, then. Fair enough. I'll build a real one. Probably.
      - on won:
        - *The Sudowoodo retreats to the plums, sulking. It'll be back. It always is.*
  - > Leave it.

#### Master of Nothing (`EL_MASTER_OF_NOTHING`)

*Chapter 1 · the Dockmaster, the Dockmaster's House (map 107) · rank 1 · 2 points · unlock `switch(103)`*

The Dockmaster wants to close the Dovetail's ledger properly. Something is still aboard.

**Quest log steps:** `ask`: Search the laid-up Dovetail for whatever is still living aboard. · `ledger`: Tell the Dockmaster what you found.

**Reward:** POTION x2; +2 pts. **Touches:** none (a quiet one); the Wattrel joins you in Ebbmouth after Badge 3.

**Scene `offer`** (event: `pf_quest_run(:EL_MASTER_OF_NOTHING, :offer)`)

- **Dockmaster** _(neutral)_: Every ship gets a last line in the ledger. 'Laid up. Crew discharged. Nothing aboard.'
- **Dockmaster** _(sad)_: I can't write it for the Dovetail. Something's aboard. Every night, a crackle in the rigging, like a kettle that can't decide.
- **Dockmaster** _(neutral)_: I'm too old for ropes. Would you look? Then I can close the book.
- **CHOICE:** Search the Dovetail?
  - > I'll look.
    - [quest accepted]
    - **Dockmaster** _(neutral)_: Captain Morrow's left the gangplank down. She says it's for the gulls. It isn't.
  - > Not now.

**Scene `rigging`** (event: `pf_quest_run(:EL_MASTER_OF_NOTHING, :rigging)`)

- [stage] On the Dovetail's deck, under the furled mainsail: a nest of tarred rope fibre and fishing line.
- *A Wattrel peers out of the nest. Its feathers crackle with static.*
- *It's been waiting for the ferry to sail, so it can follow it home. The ferry is never going to sail.*
- *The Wattrel looks at the empty sea, then at you. It crackles, once, and tucks its head back under its wing. It's waiting for a ship. Any ship.*
- [quest step: ledger]

**Scene `ledger`** (event: `pf_quest_run(:EL_MASTER_OF_NOTHING, :ledger)`)

- **Dockmaster** _(neutral)_: A Wattrel. Of course. They follow ships. That one followed the last one in and had nowhere left to follow.
- [stage] He dips his pen and writes slowly.
- **Dockmaster** _(neutral)_: 'Dovetail. Laid up. Crew discharged. One Wattrel aboard, waiting for a ship.'
- **Dockmaster** _(happy)_: There. The first ledger line I've liked in a year. The Gale Post boats still run north. It'll find one.
- [quest complete]

**Scene `homecoming`** (event: `pf_quest_run(:EL_MASTER_OF_NOTHING, :homecoming)`)

- [stage] A Wattrel is perched on the Ebbmouth harbour mast, crackling. It has a strand of tarred rope in its beak.
- *It's the Dovetail's rigging. It followed the first boat north out of Ferrow's Landing.*
- *The Wattrel looks at you for a while. Then it drops onto your shoulder like it was always going to.*
- [receive Wattrel "Mast" Lv 20 (VOLTABSORB)]
- *(Somewhere in Ferrow's Landing, a ledger line just changed: 'One Wattrel, rehomed.')*

#### The Last Plank (`EL_LAST_PLANK`)

*Chapter 2 · the lantern rope (Brother Teasel's hand), the empty ferry berth (map 100) · rank 1 · 2 points · unlock `badges >= 12`*

Every morning a Timburr carries a plank down to the empty berth and nails it in. Every night the tide takes it. Teasel's note: "Help it finish."

**Quest log steps:** `ask`: Find the Timburr at the empty ferry berth at dawn. · `planks`: Carry the three loose planks from the boatyard to the berth. · `finish`: The berth is mended. Tell the Timburr.

**Reward:** POTION x2; +2 pts. **Touches:** none; a Fighting type only after Dorian's badge (Badge 2 post-Reboot: no Fighting answer before Dorian).

**Scene `berth`** (event: `pf_quest_run(:EL_LAST_PLANK, :berth)`)

- [stage] Dawn at the empty berth. A Timburr with a plank on its shoulder hammers it into the jetty, steps back, and stares at the sea.
- **Dockmaster** _(neutral)_: The ferry carpenters left it when they went home. It mends the berth for a ferry that isn't coming. Every morning.
- **Dockmaster** _(sad)_: I haven't the heart to tell it. Haven't got the planks either. The boatyard has a few loose ones.
- **CHOICE:** Help the Timburr?
  - > Fetch the planks.
    - [quest accepted]
    - [quest step: planks]
  - > Not now.

**Scene `plank`** (event: `pf_quest_run(:EL_LAST_PLANK, :plank)`)

- [if `quest_count(:SELF, :planks) >= 3`]
  - *That's three. Enough to finish the berth properly, end to end.*
  - [quest step: finish]
- [else]
  - *You heft a loose plank onto your shoulder. The Timburr would do this one-handed.*

**Scene `finish`** (event: `pf_quest_run(:EL_LAST_PLANK, :finish)`)

- *You and the Timburr nail the last three planks in, end to end. For the first time in a year, the berth is whole.*
- *The Timburr looks at the sea for a long time. No ferry. It looks at you.*
- **Dockmaster** _(neutral)_: It's done. Nothing left to mend here. Except, I suppose, whatever you're off to break.
- *The Timburr puts its last plank on its shoulder and falls in beside you.*
- [receive Timburr "Plank" Lv 24 (GUTS)]
- [quest complete]

#### The Tide-Pool Feud (`EL_TIDE_POOL_FEUD`)

*Chapter 2 · Dobbs the shell-gatherer, the shell-gatherers' steps on Lacecliff Walk (map 527) · rank 1 · 2 points · unlock `badges >= 1`*

A Crabrawler and a Clobbopus have been fighting over one rock for three days. The shell-gatherers can't reach the pools.

**Quest log steps:** `ask`: Settle the feud at the big tide-pool below Lacecliff Walk.

**Reward:** SUPERPOTION x2; +2 pts. **Touches:** none; the side you help punches open a sea-cave under the cliff (flag :sea_cave, items inside).

**Scene `offer`** (event: `pf_quest_run(:EL_TIDE_POOL_FEUD, :offer)`)

- **Dobbs** _(worried)_: Don't go down to the big pool. There's a fight on.
- **Dobbs** _(neutral)_: Three days now. A Crabrawler and a Clobbopus. Over a rock.
- **Dobbs** _(neutral)_: It's a nice rock, to be fair. Flat. Sun on it all afternoon. I'd fight for it.
- **Dobbs** _(worried)_: But the good pools are past it, and I can't gather shells with a war on.
- **CHOICE:** Settle the feud?
  - > I'll sort it.
    - [quest accepted]
    - **Dobbs** _(happy)_: Pick a side. They respect that. Neither of them respects me.
  - > Not now.

**Scene `pool`** (event: `pf_quest_run(:EL_TIDE_POOL_FEUD, :pool)`)

- *The Crabrawler and the Clobbopus circle the flat rock, fists up, tentacles up, neither blinking.*
- **CHOICE:** Whose side are you on?
  - > Help the Clobbopus.
    - *The Clobbopus slaps the rock with a tentacle, delighted. The Crabrawler turns on you!*
    - [battle] Crabrawler Lv 25 (IRONFIST)
      - on caught:
        - [continue: victory_clob]
      - on won:
        - [continue: victory_clob]
  - > Help the Crabrawler.
    - *The Crabrawler clacks its claws, delighted. The Clobbopus turns on you!*
    - [battle] Clobbopus Lv 25 (TECHNICIAN)
      - on caught:
        - [continue: victory_crab]
      - on won:
        - [continue: victory_crab]
  - > Leave them to it.
    - *You back away. Neither of them noticed you were there.*

**Scene `victory_clob`** (event: `pf_quest_run(:EL_TIDE_POOL_FEUD, :victory_clob)`)

- *The Clobbopus climbs onto its rock, sunbathes for a moment... then punches the cliff behind it, out of sheer joy.*
- *The cliff caves in. Behind it: a sea-cave nobody's seen in a hundred years, full of driftwood and old smugglers' crates.*
- [quest complete: clobbopus]

**Scene `victory_crab`** (event: `pf_quest_run(:EL_TIDE_POOL_FEUD, :victory_crab)`)

- *The Crabrawler climbs onto its rock, then, to celebrate, punches the cliff behind it.*
- *The cliff caves in. Behind it: a sea-cave nobody's seen in a hundred years, full of driftwood and old smugglers' crates.*
- [quest complete: crabrawler]

#### The Borrowed Lanterns (`EL_LANTERNS`)

*Chapter 2 · Sister Hollin, the Saltmere Lantern House (map 140) · rank 1 · 3 points · unlock `switch(103) or (switch(195) and var(150) >= 3)`*

The theatre district keeps 'borrowing' the Lantern House's lanterns as props. Five are missing before the Night of Floating.

**Quest log steps:** `search`: Find the five borrowed lanterns around Saltmere. · `return`: Take the lanterns back to Sister Hollin.

**Reward:** SILKSCARF; left_one: $400, RES+1; +3 pts. **Touches:** Resonance (Harmony +1 if you leave the stagehand her lantern).

**Scene `offer`** (event: `pf_quest_run(:EL_LANTERNS, :offer)`)

- [stage] The Saltmere Lantern House shares a wall with the Lantern Theatre. Through it, someone is rehearsing a death scene. Loudly.
- *Sister Hollin has earplugs in. She writes on a slate and holds it up.*
- *"THEY TOOK MY LANTERNS. AGAIN."*
- *She wipes it and writes again. "FIVE. NIGHT OF FLOATING IS IN THREE DAYS. HELP."*
- **Sister Hollin** _(angry)_: THE QUIET WAY HAS KEPT A HOUSE HERE FOR NINETY YEARS AND I HAVE NOT HAD ONE QUIET— sorry. Sorry.
- **CHOICE:** Find the lanterns?
  - > I'll find them.
    - [quest accepted]
    - *Sister Hollin writes: "BLESS YOU. CHECK THE PROP ROOM FIRST. IT'S ALWAYS THE PROP ROOM."*
  - > Not now.
    - *Sister Hollin writes: "COWARD." Then, smaller: "(lovingly)"*

**Scene `prop_room`** (event: `pf_quest_run(:EL_LANTERNS, :prop_room)`)

- *The prop room is a forest of crowns, swords and painted trees. On a shelf sits a paper lantern.*
- *...The lantern blinks.*
- **CHOICE:** Poke the lantern?
  - > Poke it.
    - *The lantern turns green, grows a tongue and licks your hand. It's a Kecleon!*
    - [battle] Kecleon Lv 13 (PROTEAN)
      - on caught:
        - *Behind where the Kecleon was sitting is the real lantern, slightly licked.*
        - [continue: found]
      - on won:
        - *The Kecleon flees up into the fly loft, turning the colour of embarrassment.*
        - *Behind where it was sitting is the real lantern, slightly licked.*
        - [continue: found]
      - on lost:
        - *The Kecleon goes back to being a lantern. A smug lantern.*
  - > Leave it.

**Scene `stall`** (event: `pf_quest_run(:EL_LANTERNS, :stall)`)

- **Caramel seller** _(neutral)_: This? It's my display lamp. Makes the caramel glow. Sales went up forty percent.
- **Caramel seller** _(sad)_: ...It's the Lantern House's, isn't it. She wrote me a note. In capitals.
- *The caramel seller hands over the lantern and a bag of broken caramel 'for your trouble'.*
- [continue: found]

**Scene `boat`** (event: `pf_quest_run(:EL_LANTERNS, :boat)`)

- *A fishing boat at the harbour wall has a paper lantern tied to its bow, glowing in the fog.*
- *A note on the tiller: "Borrowed for luck. Bring it back by Floating, sister. - G."*
- *Luck can be borrowed back. You untie it.*
- [continue: found]

**Scene `ropewalk`** (event: `pf_quest_run(:EL_LANTERNS, :ropewalk)`)

- *Halfway down the Old Town ropewalk, a lantern hangs from a hook where the rope-makers can see their twists.*
- *The rope-makers argue for a while about whose turn it was to return it, then about rope, then about each other's mothers.*
- *Nobody notices you take it.*
- [continue: found]

**Scene `stagehand`** (event: `pf_quest_run(:EL_LANTERNS, :stagehand)`)

- [stage] The empty Lantern Theatre, after hours. A young stagehand stands centre stage with a paper lantern at her feet, murmuring lines.
- **Ottilie** _(shocked)_: Oh! I— nobody's meant to be in here. Ottilie. Stagehand. Understudy. Very understudy.
- **Ottilie** _(sad)_: I freeze when there's an audience. So I practise with this. I pretend the light is one face. Just one.
- **Ottilie** _(neutral)_: It's the Lantern House's, isn't it. You can take it. I'll... pretend harder.
- **CHOICE:** Take the lantern?
  - > Take it back.
    - **Ottilie** _(neutral)_: Of course. Thank you for not laughing.
    - [continue: found]
  - > Leave it with her.
    - **Ottilie** _(happy)_: Really? I'll— I'll bring it back after opening night. I promise.
    - [continue: found_left]

**Scene `found`** (event: `pf_quest_run(:EL_LANTERNS, :found)`)

- [if `quest_count(:SELF, :lanterns) + quest_count(:SELF, :left) >= 5`]
  - [quest step: return]
- [else]
  - *That's one more lantern. Sister Hollin will be pleased, in capitals.*

**Scene `found_left`** (event: `pf_quest_run(:EL_LANTERNS, :found_left)`)

- [if `quest_count(:SELF, :lanterns) + quest_count(:SELF, :left) >= 5`]
  - [quest step: return]

**Scene `return`** (event: `pf_quest_run(:EL_LANTERNS, :return)`)

- [if `quest_flag(:SELF, :left_one)`]
  - *You hand Sister Hollin four lanterns and explain about the fifth.*
  - *She reads your face for a long moment. Then she writes, very small: "then it is doing what lanterns are for."*
  - **Sister Hollin** _(happy)_: Four is plenty. Floating's about letting go, after all. I'm told.
  - [quest complete: left_one]
- [else]
  - *Sister Hollin counts the lanterns twice, hugs them, and writes: "FIVE. I COULD KISS YOU. I WON'T. VOW."*
  - [quest complete: all_five]

#### A Hole in the Sky (`EL_PAINT_LOFT`)

*Chapter 2 · Marguerite Fane, the Lantern Theatre paint loft (map 145) · rank 1 · 1 points · unlock `badges >= 1`*

A Drifblim went straight through the theatre's painted sky in the middle of the second act. The scene-painter needs a new backdrop, and a second opinion.

**Quest log steps:** `ask`: Help Marguerite Fane and her Smeargle choose the colours for the new backdrop.

**Reward:** +1 pts. **Touches:** the colours you pick decide the Smeargle's moves (Water/Ice, Ghost, Fairy or Ground coverage); Brush joins you in EL_BRUSH_COMES_HOME (12 badges: Smeargle is A-band, Act IV).

**Scene `offer`** (event: `pf_quest_run(:EL_PAINT_LOFT, :offer)`)

- [stage] The paint loft. A torn backdrop of the Plates falling hangs from the rigging with a Drifblim-shaped hole in it.
- **Marguerite Fane** _(angry)_: Eleven weeks, that sky took. Eleven. And a Drifblim goes through it like a curtain, with a gentleman from the stalls still holding the string.
- **Marguerite Fane** _(sad)_: Brush won't paint since. Sulks. Look at him.
- *A Smeargle sits in the corner with its tail-brush in its mouth, glaring at the hole.*
- **Marguerite Fane** _(neutral)_: He paints whatever moves him. Nothing's moved him since. Tell him what Saltmere looks like to you. Maybe he'll listen to a stranger.
- **CHOICE:** Help pick the colours?
  - > Let's paint.
    - [quest accepted]
    - [continue: choose]
  - > Not now.

**Scene `choose`** (event: `pf_quest_run(:EL_PAINT_LOFT, :choose)`)

- *Brush looks at you, tail-brush raised.*
- **CHOICE:** What does Saltmere look like to you?
  - > Fog on the breakwater.
    - *Brush slaps on grey-blue and white. The new sky is all fog and lamplight.*
    - [continue: finish_sea]
  - > Morning over the salt lake.
    - *Brush paints pink and gold. The new sky is the minute before the lamps go out.*
    - [continue: finish_dawn]
  - > The dunes on the way in.
    - *Brush paints ochre and sand. The new sky has a road in it, going somewhere.*
    - [continue: finish_earth]
  - > After the show.
    - *Brush paints violet and black and one small star.*
    - [continue: finish_night]

**Scene `finish_sea`** (event: `pf_quest_run(:EL_PAINT_LOFT, :finish_sea)`)

- [continue: finish]
- [quest complete: sea]

**Scene `finish_dawn`** (event: `pf_quest_run(:EL_PAINT_LOFT, :finish_dawn)`)

- [continue: finish]
- [quest complete: dawn]

**Scene `finish_earth`** (event: `pf_quest_run(:EL_PAINT_LOFT, :finish_earth)`)

- [continue: finish]
- [quest complete: earth]

**Scene `finish_night`** (event: `pf_quest_run(:EL_PAINT_LOFT, :finish_night)`)

- [continue: finish]
- [quest complete: night]

**Scene `finish`** (event: `pf_quest_run(:EL_PAINT_LOFT, :finish)`)

- **Marguerite Fane** _(shocked)_: Look at the lower right corner... he tucked Dorian's ridiculous side-profile into the clouds again. He always paints Dorian into the corner when he's proud of a sky.
- **Marguerite Fane** _(happy)_: That's how I know the sulk is over.
- [stage] Brush sets his tail-brush down and trots over to stand beside your boots, eyes bright. Then he glances back up at the rigging: eleven blank canvases, rolled and waiting.
- **Marguerite Fane** _(neutral)_: Ah. Look at him—half his heart's already out on the road with you. Painters always chase a bigger horizon.
- **Marguerite Fane** _(sad)_: Not tonight, though, darling. The whole Pageant's sets are his to finish, and Brush has never walked off a half-painted sky in his life.
- **Marguerite Fane** _(happy)_: Come back once Velmora knows your name—twelve seals, say. The last curtain will be dry by then, and you'll have a far grander sky for him to paint.

#### Something Bigger to Paint (`EL_BRUSH_COMES_HOME`)

*Chapter 14 · Marguerite Fane, the Lantern Theatre paint loft (after A Hole in the Sky, 12 badges) (map 145) · rank 1 · 0 points · unlock `badges >= 12 && quest_done(:EL_PAINT_LOFT)`*

Marguerite says Brush has finished the Pageant's sets.

**Quest log steps:** `ask`: Brush is waiting in the Lantern Theatre paint loft.

**Reward:** +0 pts. **Touches:** Gives Brush the Smeargle with the palette chosen in A Hole in the Sky.

**Scene `home`** (event: `pf_quest_run(:EL_BRUSH_COMES_HOME, :home)`)

- **Marguerite Fane** _(happy)_: Well, look who kept a painter's appointment! Twelve seals—when I told you to become somebody, I didn't expect half the region whispering your name.
- **Marguerite Fane** _(neutral)_: He finished the final backdrop last Tuesday. Cleaned his own pots, rolled his drop-cloth, and sat facing the loft door every single morning since.
- [stage] Brush is already at your heel, tail-brush raised like a baton, the exact palette you mixed dried neatly along his fur.
- **Marguerite Fane** _(happy)_: Go on, then. Paint something too big for my rafters—both of you.
- [script]
- [quest complete]

#### The Sound of Saltmere (`EL_SOUND_OF_SALTMERE`)

*Chapter 2 · Sister Hollin, the Saltmere Lantern House (map 140) · rank 1 · 3 points · unlock `badges >= 12`*

A koan: find the sound Saltmere makes when nobody is performing.

**Quest log steps:** `ask`: Find three true silences in Saltmere. Stand still in each and listen. · `breakwater`: Take the three silences to the very end of the breakwater.

**Reward:** +3 pts. **Touches:** Resonance (Harmony +1).

**Scene `offer`** (event: `pf_quest_run(:EL_SOUND_OF_SALTMERE, :offer)`)

- *Sister Hollin takes her earplugs out. Slowly. It seems to hurt.*
- **Sister Hollin** _(neutral)_: You found my lanterns. So you can find things. Here's a harder one.
- **Sister Hollin** _(neutral)_: Every town has a sound it makes when nobody's watching. Saltmere is always watched. Always performing.
- **Sister Hollin** _(neutral)_: Find three places where it stops. Stand in each. Listen. Then take what you heard to the end of the breakwater.
- **Sister Hollin** _(deadpan)_: Don't ask me what happens then. I've never managed it. Too loud in here.
- **CHOICE:** Take the koan?
  - > I'll listen.
    - [quest accepted]
    - *Sister Hollin puts her earplugs back in, with visible relief.*
  - > Not now.

**Scene `silence_stage`** (event: `pf_quest_run(:EL_SOUND_OF_SALTMERE, :silence_stage)`)

- [if `quest_flag(:SELF, :stage)`]
  - *You've already listened here. The sea is still breathing.*
  - [end scene]
- *The Lantern Theatre after the last bow. The seats creak as they cool.*
- **CHOICE:** Stand still and listen?
  - > Listen.
    - [pause]
    - *...Under everything, so faint you'd never hear it with a crowd: the sea, breathing in and out against the stones.*
    - [if `quest_count(:SELF, :silences) >= 3`]
      - *You've heard it three times now. The same breath, everywhere. You think you know where it's coming from.*
      - [quest step: breakwater]
  - > Move on.

**Scene `silence_ropewalk`** (event: `pf_quest_run(:EL_SOUND_OF_SALTMERE, :silence_ropewalk)`)

- [if `quest_flag(:SELF, :ropewalk)`]
  - *You've already listened here. The sea is still breathing.*
  - [end scene]
- *The Old Town ropewalk, empty. A rope on the long frame turns very slightly in a draught, by itself.*
- **CHOICE:** Stand still and listen?
  - > Listen.
    - [pause]
    - *...Under everything, so faint you'd never hear it with a crowd: the sea, breathing in and out against the stones.*
    - [if `quest_count(:SELF, :silences) >= 3`]
      - *You've heard it three times now. The same breath, everywhere. You think you know where it's coming from.*
      - [quest step: breakwater]
  - > Move on.

**Scene `silence_stall`** (event: `pf_quest_run(:EL_SOUND_OF_SALTMERE, :silence_stall)`)

- [if `quest_flag(:SELF, :stall)`]
  - *You've already listened here. The sea is still breathing.*
  - [end scene]
- *The caramel stall, shuttered. Sugar ticks as it sets in the cold pans.*
- **CHOICE:** Stand still and listen?
  - > Listen.
    - [pause]
    - *...Under everything, so faint you'd never hear it with a crowd: the sea, breathing in and out against the stones.*
    - [if `quest_count(:SELF, :silences) >= 3`]
      - *You've heard it three times now. The same breath, everywhere. You think you know where it's coming from.*
      - [quest step: breakwater]
  - > Move on.

**Scene `breakwater`** (event: `pf_quest_run(:EL_SOUND_OF_SALTMERE, :breakwater)`)

- [stage] The very end of the breakwater. Fog. The lamps of Saltmere behind you, the dark sea ahead.
- *You stand still. You breathe out when the sea does.*
- [pause]
- *Something small steps out of the fog and stands beside you. It is breathing out when you do.*
- *A Ralts. Its horn glows faintly, the colour of the lamps behind you.*
- *Ralts feel what people feel. In Saltmere everyone's feelings are performed. This one has been hiding out here, where the only feeling is the sea's.*
- *It looks up at you as if you're the first quiet thing it's met in a long time.*
- [receive Ralts Lv 13 (TRACE)]
- [effects: RES+1]
- [quest complete]

#### The Orchard Sings (`EL_GLASS_FOAL`)

*Chapter 2 · Brother Teasel, the Ferrow's Landing wayshrine (map 100) · rank 1 · 3 points · unlock `badges >= 1 && (switch(105) or switch(195))`*

Since your badge, folk on the orchard lane hear chiming at night, like hooves on glass.

**Quest log steps:** `ask`: Go into the Glassed Orchard and follow the chiming. · `follow`: Follow the glass hoofprints deeper into the Orchard. · `foal`: The hoofprints end at the oldest glassed tree.

**Reward:** MOONSTONE; +3 pts. **Touches:** Resonance (Harmony +1 if you approach slowly).

**Scene `offer`** (event: `pf_quest_run(:EL_GLASS_FOAL, :offer)`)

- **Brother Teasel** _(neutral)_: The orchard lane folk say the glass has started singing. Not the wind-chime apples. Something walking.
- **Brother Teasel** _(worried)_: None of us can go past the Veil. You can. I don't know why. I'm not asking why. Out loud.
- **CHOICE:** Go and listen?
  - > I'll go.
    - [quest accepted]
    - **Brother Teasel** _(neutral)_: Whatever it is, it's frightened. Glass is a frightening thing to become.
  - > Not now.

**Scene `hoofprint`** (event: `pf_quest_run(:EL_GLASS_FOAL, :hoofprint)`)

- [if `chase(:SELF) == 0`]
  - *Hoofprints in the glass dust, each one ringing faintly. Something pale moves between the trees and is gone.*
  - [chase advance]
  - [quest step: follow]
  - [end scene]
- [if `chase(:SELF) == 1`]
  - *A foal-shaped shimmer, mane like spun sugar, looks back at you once, then trots off through a glass hedge without breaking it.*
  - [chase advance]
  - [end scene]
- [if `chase(:SELF) == 2`]
  - *The chiming stops. The hoofprints circle the oldest tree in the orchard, the one that glassed first.*
  - [chase advance]
  - [quest step: foal]

**Scene `foal`** (event: `pf_quest_run(:EL_GLASS_FOAL, :foal)`)

- *A Ponyta stands under the glassed tree. Not a fire Ponyta. Its mane is pale and full of light, like the inside of a soap bubble.*
- *It was born in here. It has never seen a tree that wasn't glass.*
- [if `quest_flag(:SELF, :approached)`]
  - *It lowers its horn again. It remembers you.*
  - [continue: fight]
  - [end scene]
- **CHOICE:** How do you approach?
  - > Slowly, palms open.
    - *You walk so slowly it takes a full minute. The Ponyta lets you get close enough to see your face in its eyes... then lowers its horn, curious, testing.*
    - [effects: RES+1]
    - [continue: fight]
  - > Quickly, before it runs.
    - *You lunge. It doesn't run. It rears, and the glass around you rings like a struck bell.*
    - [continue: fight]

**Scene `fight`** (event: `pf_quest_run(:EL_GLASS_FOAL, :fight)`)

- [battle] Galarian Ponyta Lv 15 (PASTELVEIL)
  - on caught:
    - *The Ponyta's mane dims to a gentle glow inside the ball. Outside the Orchard, for the first time, it will see a tree that moves.*
    - [quest complete]
  - on won:
    - *The Ponyta skitters back into the glass trees. Its hoofprints still ring. It isn't gone. It's waiting to see if you come back.*
  - on lost:
    - *You stagger out past the Veil. Behind you, faintly, the glass is still singing.*

#### Three Loyal, Three Knots (`EL_THREE_KNOTS`)

*Chapter 3 · Mother Aldreth, the Briarwick Lantern House (map 120) · rank 1 · 3 points · unlock `badges >= 1`*

A pilgrimage: re-tie the silk knots at the three wayshrines of the Loyal Three, and answer what each shrine asks.

**Quest log steps:** `ask`: Tie a silk knot at the river shrine at the Dyers' Ford, the shrine in Gossamer Wood, and the Loyal Three shrine in Briarwick. · `return`: All three knots are tied. Go back to Mother Aldreth.

**Reward:** MAGICALSEED x2; +3 pts. **Touches:** Lore seed for the Loyal Three / Ogerpon arc (story/04_ACT_I, Elowen legendary arc).

**Scene `offer`** (event: `pf_quest_run(:EL_THREE_KNOTS, :offer)`)

- [stage] The Briarwick Lantern House is a hollow tree. Mother Aldreth sits at a lantern-loom, weaving paper and silk without looking.
- **Mother Aldreth** _(neutral)_: You walked in here the way the Saltmere children walk. All elbows. Sit.
- **Mother Aldreth** _(neutral)_: Three shrines, three knots. The Loyal Three walked this road when they came home with the ogre's... with their prize.
- **Mother Aldreth** _(neutral)_: Every spring someone ties the knots again. This spring the Glasswood got there first, and nobody's young enough to walk it.
- **Mother Aldreth** _(deadpan)_: Each shrine asks a question. Answer honestly. They can tell. So can I.
- **CHOICE:** Walk the pilgrimage?
  - > I'll walk it.
    - [quest accepted]
    - *Mother Aldreth gives you three lengths of silk cord.*
  - > Not now.

**Scene `shrine_river`** (event: `pf_quest_run(:EL_THREE_KNOTS, :shrine_river)`)

- *A stone shrine by the ford, carved with a hound. Its collar is carved as a chain. The dyers' runoff has stained it blue.*
- *Words on the plinth: "WHAT DID THE FIRST OF THE THREE WEAR AT ITS THROAT?"*
- **CHOICE:** Your answer?
  - > A chain of poison.
    - *The old cord falls away at your touch. You tie the new knot.*
    - [continue: knot]
  - > A golden collar.
    - *Nothing happens. The hound's carved eyes seem disappointed in you.*
  - > Nothing. It was free.
    - *Nothing happens. The carved chain is right there.*

**Scene `shrine_wood`** (event: `pf_quest_run(:EL_THREE_KNOTS, :shrine_wood)`)

- *A shrine in a hollow of Gossamer silk, carved with a monkey clutching something to its chest.*
- *"WHAT DID THE SECOND OF THE THREE CARRY HOME?"*
- **CHOICE:** Your answer?
  - > A mask that wasn't theirs.
    - *The silk sighs. You tie the new knot.*
    - [continue: knot]
  - > The ogre's head.
    - *Nothing happens. A Spinarak somewhere tuts.*
  - > A basket of peaches.
    - *Nothing happens. It's a lovely thought, though.*

**Scene `shrine_square`** (event: `pf_quest_run(:EL_THREE_KNOTS, :shrine_square)`)

- *The Loyal Three shrine in Briarwick's square. Children's ogre masks hang around it on pegs.*
- *"WHO WEPT IN THE WOOD WHEN THE THREE CAME HOME?"*
- **CHOICE:** Your answer?
  - > The ogre.
    - *The masks on their pegs turn, very slightly, in no wind. You tie the knot.*
    - [continue: knot]
  - > The villagers, for joy.
    - *Nothing happens. That's the story they tell. It isn't what the shrine asked.*
  - > Nobody.
    - *Nothing happens.*

**Scene `knot`** (event: `pf_quest_run(:EL_THREE_KNOTS, :knot)`)

- [if `quest_count(:SELF, :knots) >= 3`]
  - [quest step: return]

**Scene `return`** (event: `pf_quest_run(:EL_THREE_KNOTS, :return)`)

- **Mother Aldreth** _(neutral)_: Three knots. I felt each one pull tight. Here.
- [stage] She taps her own throat, then her chest, then her eyes.
- **Mother Aldreth** _(neutral)_: A chain. A stolen face. And the one who wept was the one they called the monster.
- **Mother Aldreth** _(deadpan)_: You heard the true story. Don't tell the children. They like the other one.
- **Mother Aldreth** _(neutral)_: An old woman sang it to me better than that once. Never saw her again. Never saw anything again, mind you.
- [quest complete]

#### The Horn and the Pincer (`EL_HORN_AND_PINCER`)

*Chapter 3 · the lantern rope (no one signed it), the sap tree on the old trail, Gossamer Wood (map 524) · rank 1 · 2 points · unlock `badges >= 2`*

Two great Bug Pokémon are fighting over the sap tree on the old trail. The trail has been blocked for a week.

**Quest log steps:** `ask`: Find the sap tree on the old trail in Gossamer Wood and end the fight.

**Reward:** HONEY x2; +2 pts. **Touches:** none; the one you help clears a shortcut (Heracross tears a silk wall, Pinsir crushes a log).

**Scene `tree`** (event: `pf_quest_run(:EL_HORN_AND_PINCER, :tree)`)

- *A Heracross and a Pinsir are locked horn-to-pincer at the foot of a weeping sap tree, shoving each other in slow circles.*
- *Both of them stop and look at you. Then at each other. Then at you.*
- **CHOICE:** Who do you stand with?
  - > Stand with the Heracross.
    - *The Heracross bows. The Pinsir's mandibles open wide.*
    - [battle] Pinsir Lv 19 (MOXIE)
      - on caught:
        - [continue: hera_helps]
      - on won:
        - *The Pinsir crashes away into the undergrowth.*
        - [continue: hera_helps]
  - > Stand with the Pinsir.
    - *The Pinsir clacks once, approving. The Heracross lowers its horn.*
    - [battle] Heracross Lv 19 (MOXIE)
      - on caught:
        - [continue: pinsir_helps]
      - on won:
        - *The Heracross buzzes away over the canopy.*
        - [continue: pinsir_helps]
  - > Back away.

**Scene `hera_helps`** (event: `pf_quest_run(:EL_HORN_AND_PINCER, :hera_helps)`)

- *The Heracross drinks from the sap tree, then hooks its horn into the silk wall behind it and tears it down in one heave.*
- *A shortcut through the Gossamer opens toward Briarwick. The Heracross bows appreciatively and flies off.*
- [quest complete: heracross]

**Scene `pinsir_helps`** (event: `pf_quest_run(:EL_HORN_AND_PINCER, :pinsir_helps)`)

- *The Pinsir drinks from the sap tree, then grips the fallen log across the trail and crushes it to splinters.*
- *A shortcut through the Gossamer opens toward Briarwick. The Pinsir nods appreciatively and stalks off.*
- [quest complete: pinsir]

#### The Silkthief (`EL_SILKTHIEF`)

*Chapter 3 · Hett, the Weavers' Guildhall (map 123) · rank 2 · 3 points · unlock `badges >= 2`*

Somebody is stealing finished silk straight off the drying racks at night. Hett has a theory, and it has eight legs.

**Quest log steps:** `ask`: Find out where Briarwick's silk is going. Hett thinks the Deepwood. · `nest`: Silk threads lead to the old moth nests in Gossamer Deepwood. · `report`: Tell Hett what you found.

**Reward:** $800; guardian: SILVERPOWDER, RES+1; +3 pts. **Touches:** Resonance (Harmony +1 if you leave the Spidops guarding the moths); Briarwick's moth tally board.

**Scene `offer`** (event: `pf_quest_run(:EL_SILKTHIEF, :offer)`)

- **Hett** _(angry)_: Three bolts last night. Four the night before. Finished silk, dyed, ready for the barge.
- **Hett** _(neutral)_: No footprints. Just a thread, one thread, running off the rack into the dark. Toward the Deepwood.
- **Hett** _(worried)_: Tamsin's got enough on her plate. Will you follow the thread? I'd go myself but I'm a weaver, not an idiot.
- **CHOICE:** Follow the thread?
  - > I'll follow it.
    - [quest accepted]
  - > Not now.

**Scene `nest`** (event: `pf_quest_run(:EL_SILKTHIEF, :nest)`)

- [stage] Deep in the Deepwood, the old silk-moth nests hang like paper lanterns. Each one is wrapped in fresh, dyed Briarwick silk.
- *Inside the nests, the cocoons of the dying silk-moths are warm. Someone has been keeping them warm.*
- [quest step: nest]
- [battle] Spidops "Silkthief" Lv 20 (STAKEOUT)
  - on caught:
    - [continue: after]
  - on won:
    - [continue: after]
  - on lost:
    - *The Silkthief hauls itself back up into the canopy and keeps watch over its nests.*

**Scene `after`** (event: `pf_quest_run(:EL_SILKTHIEF, :after)`)

- *The Spidops crouches between you and the nests, legs shaking. It isn't guarding the silk. It's guarding the moths.*
- *The Glasswood's cold has been killing the cocoons. The Spidops has been stealing silk to wrap them warm.*
- **CHOICE:** What do you do?
  - > Take it with you.
    - *The Spidops looks back at its nests once, then follows you.*
    - [Spidops "Silkthief" Lv 20 (STAKEOUT) joins]
    - [quest step: report]
  - > Leave it guarding the nests.
    - *You leave it. It settles back over the cocoons like a hen.*
    - [quest step: report]

**Scene `report`** (event: `pf_quest_run(:EL_SILKTHIEF, :report)`)

- **Hett** _(shocked)_: It was keeping the moths alive? With our silk?
- [if `quest_flag(:SELF, :guardian)`]
  - **Hett** _(neutral)_: Then it can have the offcuts. Every night, on the end rack. Tell no one I'm soft.
  - [quest complete: guardian]
- [else]
  - **Hett** _(neutral)_: And now it's yours. Well. We'll wrap the nests ourselves. Should've been doing it all along.
  - [quest complete: took]

#### The Rehearsal (`EL_REHEARSAL`)

*Chapter 4 · Sister Maelon, the Half-Tally, Frostwick (map 573) · rank 2 · 3 points · unlock `badges >= 2 && var(102) >= 4`*

Off the Frostflat Causeway, a stretch of road replays five seconds of a wagon crash, over and over. Something out there is practising a tragedy.

**Quest log steps:** `ask`: Go into The Rehearsal and watch the loop. Find out what doesn't belong. · `loop`: Watch the loop three times. Each time, something is a little different. · `finish`: You know who is playing every part. Finish the scene.

**Reward:** SPELLTAG; +3 pts. **Touches:** Resonance (Harmony +1).

**Scene `offer`** (event: `pf_quest_run(:EL_REHEARSAL, :offer)`)

- **Sister Maelon** _(worried)_: Twelve years ago a wagon went over on the causeway road. Everyone lived. Everyone. I checked.
- **Sister Maelon** _(worried)_: Then the Bleed came, and that stretch of road started doing it again. The wagon, the horse, a little girl in the road. Five seconds. Again.
- **Ingrith** _(neutral)_: It's a ghost.
- **Sister Maelon** _(neutral)_: It's not a ghost. Nobody died. It's something rehearsing. Something that saw it once and keeps practising it, because it never saw how it ended.
- **Sister Maelon** _(sad)_: We can't go past the Veil. You can. Will you watch it for me?
- **CHOICE:** Watch the Rehearsal?
  - > I'll watch.
    - [quest accepted]
  - > Not now.

**Scene `watch`** (event: `pf_quest_run(:EL_REHEARSAL, :watch)`)

- [quest step: loop]
- [if `quest_count(:SELF, :loops) == 1`]
  - *The wagon tips. The horse screams. The girl in the road turns her head. Five seconds. Silence. It begins again.*
  - *The horse's scream is a little late. As if it's waiting for its cue.*
- [if `quest_count(:SELF, :loops) == 2`]
  - *The wagon tips. This time the driver's face is the horse's face, for a moment. Then it fixes itself.*
  - *Everyone in the scene is the same shade of pale pink at the edges.*
- [if `quest_count(:SELF, :loops) >= 3`]
  - *The wagon tips. The girl in the road turns her head... and looks straight at you. She has your face for a frame.*
  - *It's one thing. One small, pink thing, playing the wagon and the horse and the girl, because it saw them once and liked the story.*
  - [quest step: finish]

**Scene `finish`** (event: `pf_quest_run(:EL_REHEARSAL, :finish)`)

- *You walk into the scene as it starts again. You take the girl's hand and step her out of the road.*
- *The wagon stops tipping. It doesn't know what to do. Nobody ever showed it what happens next.*
- *The girl, the horse and the wagon melt into one wobbling pink blob. A Ditto. It looks at you, delighted.*
- *Then it becomes you.*
- [battle] Ditto Lv 20 (IMPOSTER)
  - on caught:
    - *The Rehearsal's road is quiet. Just frost, and an old wheel-rut, and nothing happening at all.*
    - [effects: RES+1]
    - [quest complete]
  - on won:
    - *The Ditto puddles away into the frost. Somewhere down the road, faintly, a horse screams on cue. It's started again.*
  - on lost:
    - *Your double bows. The Rehearsal begins again.*

#### The Moss Hymn (`EL_OCTAVE_MOSS`)

*Chapter 3 · Lyra of the Octave, under the Lantern House tree, Briarwick; the moss-stone in Gossamer Wood (map 120) · rank 1 · 3 points · unlock `badges >= 1`*

A singer of the Octave has been singing to her Eevee for three days. It will not come down from the moss-stone in Gossamer Wood.

**Quest log steps:** `ask`: Go with Lyra to the moss-stone in Gossamer Wood. · `stone`: Lyra's Eevee won't come down from the moss-stone. Mother Aldreth says: stop singing at it. · `duel`: Moss came down a Leafeon. Lyra wants a duel so it knows it can stand on its own.

**Reward:** $800, BIGROOT; +3 pts. **Touches:** The Octave: Lyra (1 of 8 in gym order).

**Scene `offer`** (event: `pf_quest_run(:EL_OCTAVE_MOSS, :offer)`)

- [stage] A girl in Choir grey sits under the Lantern House tree with her knees up, humming the same four notes over and over.
- **Lyra** _(sad)_: Oh. Sorry. Was I humming? I'm always humming. The plants don't mind.
- **Lyra** _(neutral)_: I'm Lyra. Of the Octave. Vesper's Octave. I came home to Briarwick after the Pageant, and my Eevee, Moss, went straight up the old moss-stone in Gossamer Wood and won't come down.
- **Lyra** _(sad)_: Three days. I've sung it everything I know. Mother Aldreth says I should stop singing at it. I don't know what that means. I'm a singer.
- [if `party_has(:EEVEE)`]
  - **Lyra** _(happy)_: Is that an Eevee? Hello. Has yours decided yet? Mine is trying to.
- **CHOICE:** Go with Lyra to the moss-stone?
  - > I'll come.
    - [quest accepted]
    - [quest step: stone]
    - **Lyra** _(happy)_: Thank you. It's past the silk walls, where the moss grows on the north side of everything.
  - > Not now.
    - **Lyra** _(neutral)_: That's all right. I'll be here. Humming.

**Scene `stone`** (event: `pf_quest_run(:EL_OCTAVE_MOSS, :stone)`)

- [stage] The moss-stone: a grey boulder furred green to the top. A small brown Eevee sits on the summit with its eyes shut. Lyra is already there, mid-note.
- **Lyra** _(neutral)_: Moss. Moss, please. I'll sing the one you like.
- *The Eevee's ears flatten a little more with every note.*
- **CHOICE:** What do you do?
  - > Sing along.
    - *You join in. The Eevee curls up tighter. Lyra stops, and looks at you, and laughs at herself.*
    - **Lyra** _(sad)_: It's not working when two of us do it either.
  - > Sit down by the stone and say nothing.
    - *You sit. After a while, Lyra stops singing and sits down next to you.*
    - *The wood is very loud when nobody is singing: leaves, water somewhere, the moss creaking as it drinks.*
    - *The Eevee opens its eyes. It listens too.*
    - [stage] Moss climbs down the stone. The green on the stone is the green on its fur, then all of it: a Leafeon steps off the last ledge.
    - **Lyra** _(happy)_: Oh. Oh, look at you. You weren't stuck. You were listening.
    - **Lyra** _(neutral)_: And I was too loud to hear it. Mother Aldreth is going to be unbearable.
    - [quest step: duel]
    - [continue: duel]
  - > Tell Lyra to stop singing.
    - **Lyra** _(sad)_: Everyone keeps telling me that. Fine. Fine. I'll stop.
    - *She stops for almost three seconds, then starts humming again without noticing.*

**Scene `duel`** (event: `pf_quest_run(:EL_OCTAVE_MOSS, :duel)`)

- **Lyra** _(neutral)_: Will you duel us? Moss has never stood on its own feet in a fight. I want it to know it can.
- [trainer battle] OCTAVE_SINGER Lyra (v50)
  - on won:
    - **Lyra** _(happy)_: It stood. It stood the whole time. Thank you.
    - **Lyra** _(neutral)_: I'll write to Vesper tonight. She'll say she knew. She always knew.
    - [the Octave remembers that you helped Lyra: the gauntlet order]
    - [quest complete]
  - on lost:
    - **Lyra** _(neutral)_: Moss liked that. Come back and try again? We'll be at the Lantern House tree.

**Scene `after`** (event: `pf_quest_run(:EL_OCTAVE_MOSS, :after)`)

- **Lyra** _(happy)_: Moss sits in the Lantern House now and listens to Mother Aldreth not talking. They get on very well.

#### The Humming Lamp (`EL_LAMP_LENS`)

*Chapter 5 · Hesper Vane, the Ferrow Lighthouse lamp room (map 106) · rank 1 · 1 points · unlock `badges >= 3`*

A paper lantern from the lighthouse: 'THE LAMP HUMS. MAKE IT STOP. - H.V.'

**Quest log steps:** `ask`: Hesper's lamp hums at night. Look behind the great lens.

**Reward:** AMPHAROSITE; +1 pts. **Touches:** Kestrel's family: Morwen set the stone; it hums for the PC..

**Scene `offer`** (event: `pf_quest_run(:EL_LAMP_LENS, :offer)`)

- **Hesper** _(deadpan)_: You again. The lamp's been humming every night since you came back down the coast. Like a kettle that won't boil.
- **Hesper** _(neutral)_: My daughter set a stone in the lens when she was a girl. Lumen lamp-glass, she said. An Ampharos's heart. It never made a sound in thirty years.
- **CHOICE:** Look behind the lens?
  - > Look.
    - [quest accepted]
    - *Behind the great lens, a yellow stone sits in a brass claw. When you lean close, the hum climbs a note.*
    - **Hesper** _(shocked)_: ...It's you it's humming at.
    - **Hesper** _(deadpan)_: Take it. Take it out of my lamp before it hums me into the sea. Some Warden down the road can tell you what it's for. I won't.
    - [quest complete]
    - [if `!mega_ring`]
      - *The stone is warm, and it hums faintly in your hand... then goes quiet, as if it were waiting for something.*
    - **Hesper** _(sad)_: Morwen's ring used to make it glow. I'd forgotten that.
  - > Not now.
    - **Hesper** _(deadpan)_: Then don't stand in my light.

#### The Bride Tree's Heart (`EL_BRIDE_TREE_HEART`)

*Chapter 11 · Juno Hale, the Heartgarden, Verdance, under the Bride Tree (after J3) (map 294) · rank 1 · 0 points · unlock `badges >= 9`*

Juno is waiting under the Bride Tree.

**Quest log steps:** `ask`: Juno is under the Bride Tree.

**Reward:** VENUSAURITE; +0 pts. **Touches:** Sets up J4: the Grass Warden's ring won't answer Juno yet (it does by the Festival: her Mega Gardevoir)..

**Scene `heart`** (event: `pf_quest_run(:EL_BRIDE_TREE_HEART, :heart)`)

- **Juno** _(happy)_: You came! Sit, sit. Mind the roots, they've got opinions.
- **Juno** _(neutral)_: Uncle Rowan kept a seed-tin in the potting shed. Label says NOT SEEDS. Guess what was in it.
- *She opens her hand: a stone the green of new leaves, with a pink flower caught inside it.*
- **Juno** _(neutral)_: It grew in the Bride Tree's roots. A Venusaur's heart, the Listening Root says. Aunt Elin's been in bloom for twelve years. I suppose she had to put the extra somewhere.
- **Juno** _(sad)_: He left me his ring, too. It was in with his testament. The Grass Warden's ring. It won't answer me. I hold it and it's just... his.
- **Juno** _(happy)_: It hummed when you sat down, though. The stone, I mean. Don't look at me like that, I can hear it from here. So you take it. Somebody should.
- [script]
- [if `!mega_ring`]
  - *The stone is warm, and it hums faintly in your hand... then goes quiet, as if it were waiting for something.*
- **Juno** _(happy)_: And next time we fight, I'll have the ring talking to me. You'll see. Probably. Hopefully.

#### The Doll Who Waited (`EL_DOLL_WHO_WAITED`)

*Chapter 16 · A doll in the attic, Thistledown Manor attic (map 547) · rank 1 · 2 points · unlock `badges >= 14`*

A lantern with a child's scrawl: 'SOMETHING KNOCKS IN THE THISTLEDOWN ATTIC. IT WANTS ITS BUTTONS.'

**Quest log steps:** `ask`: Something knocks in the Thistledown Manor attic. · `buttons`: The doll's three buttons are somewhere in the manor. · `return`: You have all three buttons. Take them back to the attic.

**Reward:** BANETTITE, GHOSTIUMZ; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:EL_DOLL_WHO_WAITED, :offer)`)

- *In the attic dust sits a rag doll with a zipped mouth and no buttons for eyes. As you step closer, it turns its head toward you. Knock. Knock. Knock.*
- **CHOICE:** The doll waits.
  - > Find its buttons.
    - [quest accepted]
    - [quest step: buttons]
    - *The doll's head tilts. Downstairs, something small rolls across a floorboard.*
  - > Back away slowly.
    - *The doll keeps watching you all the way down the stairs.*

**Scene `button`** (event: `pf_quest_run(:EL_DOLL_WHO_WAITED, :button)`)

- *A black button, the size of a coin, still warm.*
- [if `quest_count(:SELF, :buttons) >= 3`]
  - [quest step: return]
  - *That's three. Upstairs, the knocking has stopped.*

**Scene `return`** (event: `pf_quest_run(:EL_DOLL_WHO_WAITED, :return)`)

- *You press the buttons on. The doll blinks. It looks at the attic window, at the road below, for a long time.*
- *Then it lets go of something it has held for a very long time: a grey stone drops from its stitched hands into yours.*
- *And sewn into its chest, in newer stitches than the rest: a sliver of dark glass, cold as a cellar.*
- [quest complete]
- *When you look back, it is only a doll, sitting in the sun.*

#### The Old Pincer (`EL_OLD_PINCER`)

*Chapter 18 · the Woodward, the Woodward's Hut, Gossamer Wood; the fight is in the Gossamer Heartwood (map 526) · rank 2 · 3 points · unlock `badges >= 16`*

A lantern from the Woodward: 'THE OLD PINCER HAS TAKEN THE HEARTWOOD SAP. BRING SOMEONE STRONG.'

**Quest log steps:** `ask`: The Woodward wants the Old Pincer out of the Heartwood's sap tree. · `fight`: Face the Old Pincer at the sap tree in the Gossamer Heartwood.

**Reward:** PINSIRITE; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:EL_OLD_PINCER, :offer)`)

- **The Woodward** _(neutral)_: There's a Pinsir in the Heartwood older than my hut. Old Pincer, we call it. This spring it took the great sap tree and nothing gets near it.
- **The Woodward** _(worried)_: The silk-moths need that sap. So does the Loomhouse. I'd ask Tamsin, but she's got half of Isenmar's refugees sleeping in the Loomhouse.
- **CHOICE:** Take on the Old Pincer?
  - > I'll go.
    - [quest accepted]
    - [quest step: fight]
    - **The Woodward** _(happy)_: Bless you. Bring a Fire type. Bring two.
  - > Not yet.
    - **The Woodward** _(neutral)_: It's not going anywhere. That's the problem.

**Scene `fight`** (event: `pf_quest_run(:EL_OLD_PINCER, :fight)`)

- *The sap tree weeps amber. Wrapped around its trunk, a Pinsir the size of a cart clacks its horns at you.*
- [battle] Pinsir "Old Pincer" Lv 78 (MOXIE)
  - on won:
    - *The Old Pincer lets go of the trunk and sits down heavily in the moss. Something drops from between its horns: a stone the brown of old bark.*
    - *It watches you pick it up, then wanders off into the Heartwood to sleep.*
    - [quest complete]
  - on lost:
    - *The Old Pincer clacks once, satisfied, and wraps itself around the tree again.*

#### Encore (`EL_ENCORE`)

*Chapter 18 · Dorian Pell, the Grand Stage, Pell Playhouse, Saltmere (map 154) · rank 1 · 2 points · unlock `badges >= 16`*

A gilt-edged lantern: 'ONE NIGHT ONLY. THE PLAYHOUSE REQUIRES A STAR. - D.P.'

**Quest log steps:** `ask`: Dorian needs a star for one last show before the Festival.

**Reward:** LOPUNNITE, NORMALIUMZ; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:EL_ENCORE, :offer)`)

- **Dorian** _(happy)_: Enter, stage left, our returning hero! Sixteen badges! Darling, you've been practically everywhere. Saltmere is so proud. I am so proud. I've had posters made.
- **Dorian** _(neutral)_: One last show before the Festival. My leading lady retired, and the house wants a closing number. You. A spotlight. A Pokemon. Something unforgettable.
- [quest accepted]
- **CHOICE:** Your closing number?
  - > A dance.
    - **Dorian** _(happy)_: A dance! Bold! Ancient! The audience weeps!
  - > A fight scene.
    - **Dorian** _(happy)_: Violence! The audience adores violence, it's very Ashkaari of them.
  - > Stand very still.
    - **Dorian** _(shocked)_: ...Avant-garde. Terrifying. The critics will call it 'a meditation'. Brilliant.
- *The curtain rises. The house is full. For three minutes, the whole of Saltmere forgets there is a war.*
- **Dorian** _(sad)_: Lovely. Lovely. Here. My leading lady's heartstone. Her Lopunny could kick a chandelier and land on the beat. She'd want it on a stage, not in my drawer.
- **Dorian** _(happy)_: And for the encore of the encore: a sliver of Choir glass the Pageant has worn as a prop jewel since the Glassfall. Ten years I called it paste. It was real all along. Of course it was.
- [quest complete]
- **Dorian** _(happy)_: Bow, darling. Always bow. They remember the bow.

#### Two Unlisted (`EL_STOWAWAYS`)

*Chapter 0 · the woman with the crate, the deck of the Dovetail (the last ferry) (map 109) · rank 1 · 2 points · unlock ``*

On the last ferry, a passenger's crate squeaks. Twice. In harmony. She would be grateful if nobody mentioned it to customs.

**Quest log steps:** `landed`: Find the woman with the crate in Ferrow's Landing, once you have a Pokemon of your own. · `find`: Her crate came open at the customs gate. Two mice are loose somewhere warm in the Quarantine Customs Hall. · `return`: Bring the mice back to the woman with the crate, by the Ferrow's Landing quay.

**Reward:** ORANBERRY x2; +2 pts. **Touches:** the Prologue's NULL scan: the crate went through the gate with you, and the gate saw nothing in either.

**Scene `offer`** (event: `pf_quest_run(:EL_STOWAWAYS, :offer)`)

- [stage] A woman sits on a crate by the rail, holding the lid down with both hands. The crate squeaks.
- **Woman with crate** _(neutral)_: Tea service. My sister's. It's settling.
- *The crate squeaks again. Twice. In harmony.*
- **CHOICE:** Tea services don't squeak.
  - > Tea services don't squeak.
    - **Woman with crate** _(sad)_: ...Two mice. They got into it in port, over there. Abroad. They were in the crate before I was.
    - **Woman with crate** _(neutral)_: The Landing scans everyone now. Anything without papers goes back on the boat, and after tonight the boat doesn't come back.
    - **Woman with crate** _(neutral)_: So they're a tea service. Just till Saltmere. You didn't hear anything.
    - [quest accepted]
    - *(Your bag gives a small squeak of its own. No. That was the crate.)*
  - > (Say nothing.)
    - *You say nothing. She looks at you for a long moment, then pats the crate.*
    - **Woman with crate** _(happy)_: Good. You'll do well here. Velmora's mostly things nobody mentions.
    - [quest accepted]

**Scene `landed`** (event: `pf_quest_run(:EL_STOWAWAYS, :landed)`)

- **Woman with crate** _(sad)_: You! From the ferry. They've gone.
- **Woman with crate** _(neutral)_: I went through the gate with the crate under my arm, and it went 'Blank, Saltmere', lovely, and then the little girl's Wingull went BING and flapped off and I jumped and the lid came off.
- **Woman with crate** _(neutral)_: Two mice, straight under the customs desk. Nobody saw. The gate didn't see. It didn't see you either, I heard. Funny gate.
- **Woman with crate** _(sad)_: I can't go in there and ask for them back. I'd have to fill in a form saying they exist.
- [quest step: find]

**Scene `mice`** (event: `pf_quest_run(:EL_STOWAWAYS, :mice)`)

- [stage] Under the kiosk, against the slats of Crate 7-B, two small mice are curled up together, warming their paws on whatever is inside it.
- *The two small flames in Crate 7-B lean toward them, the way you'd lean toward a friend. It's the warmest place in the building.*
- **CHOICE:** The mice?
  - > Scoop them up.
    - *They don't run. They climb into your sleeve together, as if they've done it before, and stay very still past the customs officer.*
    - [quest step: return]
  - > Leave them by the crate for now.
    - *The mice tuck their tails round each other. They're in no hurry.*

**Scene `return`** (event: `pf_quest_run(:EL_STOWAWAYS, :return)`)

- *The mice tumble out of your sleeve and run straight up the woman's coat.*
- **Woman with crate** _(happy)_: There you are! Oh, you horrible things. You stink of customs.
- **Woman with crate** _(neutral)_: ...The Saltmere Harbour Office has one of those machines too. Penny, it's called. It counts everything that comes in.
- **Woman with crate** _(sad)_: I can't keep them. They're unlisted. If Penny counts them, they go back on a boat that isn't coming.
- **Woman with crate** _(neutral)_: They're not on the manifest, so nobody's going to miss them. They've picked you. They were in your sleeve before you asked.
- **Woman with crate** _(neutral)_: Not yet, though. Look at them. They'd fit in a thimble, and the roads are all Harbour Offices.
- **Woman with crate** _(happy)_: I'll keep them in the teapot till they're bigger, and send them on. They'll find you. They found you once.
- [receive Tandemaus "Plus-One" Lv 6 (PICKUP)]
- [quest complete]

#### The Crown in the Sand (`EL_SAND_CROWN`)

*Chapter 2 · the sand-sculptor, the sand Crown on Marram Down (map 528) · rank 1 · 3 points · unlock `badges >= 1`*

Someone walks out from Saltmere and kicks down the sand Crown on Marram Down every night. Every morning it's back, taller. The sculptor didn't rebuild it.

**Quest log steps:** `ask`: Watch the sand Crown on Marram Down after dark. · `report`: Tell the sand-sculptor what has been rebuilding her Crown.

**Reward:** TM54; centrepiece: STARDUST x2, RES+1; +3 pts. **Touches:** Saltmere's ten years without a Festival, or a letter; Resonance (Harmony +1 if you leave the Sandygast to be the Crown).

**Scene `offer`** (event: `pf_quest_run(:EL_SAND_CROWN, :offer)`)

- **Sand-sculptor** _(angry)_: Every night this week, somebody walks out from Saltmere and kicks my Crown in.
- **Sand-sculptor** _(neutral)_: 'Ten years!' they shout. 'Ten years, and NOW you want a Festival!' As if Crownhaven's ever been to Marram Down. As if it'd notice a sand Crown.
- **Sand-sculptor** _(worried)_: And every morning it's back. Taller. I didn't rebuild it. I've been sleeping in the wagon with a shovel.
- **Sand-sculptor** _(deadpan)_: Something ate the shovel.
- **CHOICE:** Watch the Crown tonight?
  - > I'll watch it.
    - [quest accepted]
    - **Sand-sculptor** _(happy)_: After dark, then. Bring something that isn't a shovel.
  - > Not now.
    - **Sand-sculptor** _(neutral)_: Then it's me and the wagon again. And no shovel.

**Scene `crown`** (event: `pf_quest_run(:EL_SAND_CROWN, :crown)`)

- [if `!night`]
  - *In daylight it's just a very good sand Crown, as tall as you, with a chipped stone in the middle. The sand is warm.*
  - *(The sculptor asked you to watch it after dark.)*
  - [end scene]
- [stage] Moonlight on the dunes. Footsteps on the Saltmere road: a man in his good coat, red in the face.
- **Pageant-goer** _(angry)_: Ten years! TEN YEARS without a word out of you, and now it's bunting! I'll give you bunt--
- *He kicks the Crown. His boot goes in up to the ankle. The sand closes round it.*
- **Pageant-goer** _(shocked)_: It's got me! The Crown's got me! I take it back! It's lovely bunting! LONG LIVE THE BUNTING!
- *The sand lets go. He runs all the way back to Saltmere with one boot.*
- *Then the Crown turns round to look at you. There's a shovel handle sticking out of the top of it.*
- [battle] Sandygast "Crown" Lv 20 (WATERCOMPACTION)
  - on caught:
    - [continue: after]
  - on won:
    - [continue: after]
  - on lost:
    - *The Crown slumps into an ordinary heap of sand. By morning it'll be taller.*

**Scene `after`** (event: `pf_quest_run(:EL_SAND_CROWN, :after)`)

- *The Sandygast sags into a smaller, rounder heap. Pressed into its sand is a brass letter from a ship's name-board: a W, from THE WANDERING CHORUS, the theatre barge buried in the dunes.*
- *It isn't a crown. It's a stage set made of an old stage, and it's lonely for an audience.*
- **CHOICE:** What do you do?
  - > Take it with you.
    - *The Sandygast gathers itself up and follows you, leaving a neat trail.*
    - [Sandygast "Crown" Lv 20 (WATERCOMPACTION) joins]
    - [quest step: report]
  - > Leave it to be the Crown.
    - *You pat the sand smooth. It rebuilds itself, a little taller, and settles in to be looked at.*
    - [quest step: report]

**Scene `report`** (event: `pf_quest_run(:EL_SAND_CROWN, :report)`)

- [if `quest_flag(:SELF, :centrepiece)`]
  - **Sand-sculptor** _(shocked)_: It's a Sandygast? My Crown is a Sandygast? It bites hecklers?
  - **Sand-sculptor** _(happy)_: A Crown that rebuilds itself and bites anyone who kicks it. The free port is going to LOVE that.
  - *(By morning she's charging a penny a look.)*
  - **Sand-sculptor** _(neutral)_: Here. I won this in a raffle. 'False Swipe'. I tried it on sand. It doesn't work on sand.
  - [quest complete: centrepiece]
- [else]
  - **Sand-sculptor** _(shocked)_: A Sandygast. My Crown was a Sandygast. And now it's yours.
  - **Sand-sculptor** _(neutral)_: Well. It had better taste than the people kicking it. I'll build another. A smaller one. With a fence.
  - **Sand-sculptor** _(neutral)_: Take this. I won it in a raffle. 'False Swipe'. I tried it on sand. It doesn't work on sand.
  - [quest complete: took]

#### The Note Under the Glass (`EL_MATRIARCH_HUM`)

*Chapter 3 · Mother Aldreth, the Briarwick Lantern House (map 126) · rank 1 · 3 points · unlock `switch(107) && badges >= 8`*

Since the Glass Matriarch fell, Mother Aldreth's lantern-loom hums at night. One note, from the direction of Cocoonfall Hollow.

**Quest log steps:** `ask`: Find what is humming in Cocoonfall Hollow. · `wait`: A small glass cocoon by the Matriarch's nest hums one note. It isn't ready to open (Badge 3).

**Reward:** EXPCANDYM x2; +3 pts. **Touches:** the Glass Matriarch (Ch3 key event) and :ch2_matriarch: a soothed Matriarch's last cocoon hatches to you; a silenced one's is afraid of you.

**Scene `offer`** (event: `pf_quest_run(:EL_MATRIARCH_HUM, :offer)`)

- **Mother Aldreth** _(neutral)_: You went into the Hollow and came out. The wood is quieter. The moths are eating again.
- **Mother Aldreth** _(neutral)_: But my loom hums at night now. One note. Lower than the looms, higher than the wind.
- **Mother Aldreth** _(neutral)_: It comes from the Hollow. Something the Matriarch left. Go and listen, and don't touch what you don't understand.
- **Mother Aldreth** _(deadpan)_: Which is everything, at your age. Touch it anyway. You will.
- **CHOICE:** Go and listen?
  - > I'll listen.
    - [quest accepted]
  - > Not now.
    - **Mother Aldreth** _(neutral)_: It will still be humming. Things that hum are patient.

**Scene `cocoon`** (event: `pf_quest_run(:EL_MATRIARCH_HUM, :cocoon)`)

- [if `quest_step(:SELF) == :ask`]
  - [stage] Among the Matriarch's glass cocoons, one is smaller than the others, and warm. It hums.
  - *You hum the note back, as near as you can get it. The cocoon waits, and hums it again, as if you'd nearly had it.*
  - *It's warmer than it was.*
- [if `badges >= 3`]
  - [continue: hatch]
- [else]
  - [if `quest_step(:SELF) == :wait`]
    - *The little cocoon hums under the glass. It isn't ready.*
  - [quest step: wait]

**Scene `hatch`** (event: `pf_quest_run(:EL_MATRIARCH_HUM, :hatch)`)

- *You hum it again. This time the cocoon hums with you, and climbs, and doesn't stop.*
- *The glass cracks like ice on a pond. A Joltik tumbles out, fizzing, and looks up at you with four bright eyes.*
- [if `choice(:ch2_matriarch) == :soothe`]
  - *It remembers you. You sat with its mother all night while she calmed.*
  - *It climbs your sleeve and settles in your collar, still humming.*
  - [receive Joltik Lv 22 (COMPOUNDEYES)]
  - [quest complete: soothed]
- [else]
  - *It sees your hand, and the static goes out of its fur. It remembers who cut the thread.*
  - *It bares its mandibles, and every hair stands up.*
  - [battle] Joltik Lv 22 (COMPOUNDEYES)
    - on caught:
      - *It goes quiet in the ball. Maybe it will hum again, one day.*
      - [quest complete: silenced]
    - on won:
      - *It skitters back into the shards of its cocoon. Come back. It can't stay angry for ever, and neither can glass.*
    - on lost:
      - *It sparks once, triumphant, and hides in the shards of its cocoon.*

#### Someone Apologising to Bugs (`EL_SHELLY`)

*Chapter 3 · Mother Aldreth, the Briarwick Lantern House (map 120) · rank 2 · 3 points · unlock `badges >= 2`*

A stranger with pink hair is lost in the Gossamer Deepwood, apologising to the Bug Pokemon. The spirits of the wood are uneasy.

**Quest log steps:** `ask`: Find the lost stranger in the Gossamer Deepwood, past the Cut tree, and help her home.

**Reward:** +3 pts. **Touches:** Ledger cameo record (FESTIVAL_SHELLY); CAMEOS.md #1. Her Deepwood event gives Silver Powder and her TM; the quest completes when she is beaten (CAMEO_QUESTS, the :prismfall_cameo_beaten handler).

**Scene `offer`** (event: `pf_quest_run(:EL_SHELLY, :offer)`)

- **Mother Aldreth** _(neutral)_: There's a girl in the Deepwood who apologises to the Bugs. All of them. One at a time.
- **Mother Aldreth** _(neutral)_: She isn't from here. She isn't from anywhere I can hear. The wood keeps re-weaving the paths round her, to keep her, I think. It likes being apologised to.
- **Mother Aldreth** _(deadpan)_: Go and fetch her before it decides she's a moth.
- **CHOICE:** Find the stranger?
  - > I'll find her.
    - [quest accepted]
  - > Not now.

#### Bracken Comes In (`EL_DROVERS_BELL`)

*Chapter 4 · the old drover, the Wolfsrime, by the cold kiln (map 579) · rank 1 · 2 points · unlock `badges >= 8 && var(102) >= 4`*

Every autumn the old drover's da rang the bell on the Wolfsrime to call his dog in off the fell. The last autumn, Bracken never came. Something still answers the bell.

**Quest log steps:** `ask`: Ring the drover's bell up the Wolfsrime and follow whatever answers it. · `return`: Bring Bracken down to the old drover by the cold kiln.

**Reward:** TM65; +2 pts (+1 The Tally). **Touches:** borderland (Elowen + Isenmar points); the Wolfsrime's den and bell (map builder 14's lines).

**Scene `offer`** (event: `pf_quest_run(:EL_DROVERS_BELL, :offer)`)

- **Old drover** _(neutral)_: My da drove sheep down this road every autumn. Bracken did the work. Da walked behind and took the credit.
- **Old drover** _(sad)_: The year they blazed the North Gate road, Bracken went up the fell for a stray and never came down. Wolves, Da said. He rang that bell every night till the snow came.
- **Old drover** _(neutral)_: I ring it, some years. Can't get up there now, with these knees. Something answers. The boy says wolves.
- **Old drover** _(deadpan)_: Wolves don't answer bells. Dogs do.
- **CHOICE:** Ring the bell for him?
  - > I'll ring it.
    - [quest accepted]
    - **Old drover** _(neutral)_: Up the road, on the birch past the clawed one. Ring it, then follow your ears. Bracken always came the long way.
  - > Not now.
    - **Old drover** _(neutral)_: No hurry. Fifty years. What's another one.

**Scene `den`** (event: `pf_quest_run(:EL_DROVERS_BELL, :den)`)

- [stage] In the hollow under the fallen giant, among the old bones, something grey and dog-shaped is digging. It looks up, ears high, tail going.
- *It's a Greavard. Round its neck is a drover's collar with a brass tag, green with age: BRACKEN.*
- *It drops an old bone at your feet, backs off two steps, and crouches. It wants to play.*
- [battle] Greavard "Bracken" Lv 20 (FLUFFY)
  - on caught:
    - *Bracken's tail thumps against the inside of the ball.*
    - [quest step: return]
  - on won:
    - *Bracken bounds off into the birches, delighted, and comes straight back with the bone. It wants to go again.*
  - on lost:
    - *Bracken licks your face and trots back into its den. It isn't tired. It has never once been tired.*

**Scene `return`** (event: `pf_quest_run(:EL_DROVERS_BELL, :return)`)

- *Bracken sits down at the old man's feet, the way it must have sat at his father's.*
- **Old drover** _(shocked)_: ...That's his collar. That's Da's knot on it.
- **Old drover** _(sad)_: He came in. Took him fifty years, but he came in.
- **Old drover** _(neutral)_: Take him down the Pass. He always liked the Pass. And take this. It was Da's. He kept it for the wolves. Never once hit one.
- [quest complete]

#### Gerald (`EL_GERALD`)

*Chapter 10 · the Queen's Keeper of Small Creatures, the Royal Chase (map 682) · rank 3 · 3 points · unlock `badges >= 8 && switch(126)`*

Queen Maelis's named Scatterbugs have escaped into the Royal Chase. Each one has a personality file. Gerald's is four pages long.

**Quest log steps:** `ask`: Find the six escaped royal Scatterbugs using their personality files. · `gerald`: Only Gerald is left. Gerald does not want to be found.

**Reward:** SHINYSTONE, Scatterbug "Gerald" Lv 40 (COMPOUNDEYES); +3 pts. **Touches:** Elowen Crown favour (flavour); Queen Maelis comedy.

**Scene `offer`** (event: `pf_quest_run(:EL_GERALD, :offer)`)

- **Keeper of Small Creatures** _(panic)_: Disaster! Her Majesty's six named Scatterbugs slipped the royal velvet carry-case during the Chase!
- **Keeper of Small Creatures** _(sad)_: Each has a formal personality dossier. Doris, Percival, Barnaby, Winifred, Pip — and Gerald. Gerald's dossier is four pages long.
- **Keeper of Small Creatures** _(neutral)_: Please — help me deduce where the little aristocrats are hiding before Queen Maelis asks why her teacup is moving!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:EL_GERALD, :resolve)`)

- **CHOICE:** **Keeper of Small Creatures**: Dossier 1 — Doris: 'Refuses damp moss; insists on sun-warmed flagstone.' Where do we check?
  - > The sunlit hearth-stones outside the lodge.
    - [se]
    - *Doris is sprawled on the warmest limestone slab like a tiny furry duke. One down!*
  - > The shady creek bed.
    - **Keeper of Small Creatures** _(sad)_: Nothing but wet frogs! Check somewhere warm and dry — let's try the lodge stones instead.
    - *Sure enough, Doris is sunbathing by the warm hearth-stones. One down!*
  - > I'll read the files later.
    - **Keeper of Small Creatures** _(panic)_: Hurry back — Gerald's file says he bears grudges!
    - [end scene]
- **CHOICE:** **Keeper of Small Creatures**: Dossier 2 — Percival: 'Despises the colour blue; will hide under anything crimson or gold.'
  - > Under the crimson velvet hunting banner.
    - [se]
    - *Percival peeks out from the crimson hem — along with Barnaby, Winifred, and Pip, who followed him for snacks! Five found!*
  - > Inside the blue rainwater barrel.
    - **Keeper of Small Creatures** _(sad)_: Percival wouldn't go near blue if you offered him a berry tart! Look under the crimson banner instead.
    - *There they are — Percival, Barnaby, Winifred, and Pip bundled in velvet! Five found!*
- [quest step: gerald]
- **Keeper of Small Creatures** _(sad)_: Only Gerald remains. Page four of his dossier reads: 'Believes himself the rightful heir to every shiny hat in Elowen.'
- **CHOICE:** Where is Gerald hiding?
  - > Inside Queen Maelis's spare crown on the hunting-lodge stand.
    - [se]
    - *You lift the gilded circlet an inch. A Fancy-pattern Scatterbug stares up from the velvet cushion with regal indignation.*
    - **Keeper of Small Creatures** _(shocked)_: IN HER MAJESTY'S CROWN! Oh, my nerves—!
    - **Keeper of Small Creatures** _(happy)_: Look at him climbing onto your sleeve! Take Gerald and this Shiny Stone — the palace isn't ready for his ambitions.
    - [quest complete]
  - > Under the butler's boots.
    - **Keeper of Small Creatures** _(neutral)_: Beneath Gerald's station! Think shinier — check the royal stand inside the lodge!
    - *Sure enough, Gerald is seated squarely inside the spare crown on its stand, staring down his antennae at you.*
    - **Keeper of Small Creatures** _(happy)_: He likes your nerve! Please take Gerald — and this Shiny Stone — before he tries to tax the kitchen staff.
    - [quest complete]
  - > Give me a minute to brace for Gerald.
    - **Keeper of Small Creatures** _(sad)_: I'll guard the velvet cage while you prepare.

**Scene `after`** (event: `pf_quest_run(:EL_GERALD, :after)`)

- **Keeper of Small Creatures** _(happy)_: Doris and the rest are back on velvet cushions, and Her Majesty never noticed the missing half-hour. How is Gerald treating you?

#### The Rootward Wake (`EL_ROOTWARD_WAKE`)

*Chapter 10 · a Rootward laundress, the Rootward slums, Verdance (map 296) · rank 3 · 3 points · unlock `badges >= 8`*

In Verdance nothing rots, so nothing is ever properly buried. The Rootward wants one funeral done right.

**Quest log steps:** `ask`: Gather the three things an old Elowen wake needs. · `wake`: Hold the wake at the Rootward's dead well.

**Reward:** CLEANSETAG, TM20, RES+1; +3 pts. **Touches:** Resonance; Rowan's theme ('everything that grows must be allowed to die').

**Scene `offer`** (event: `pf_quest_run(:EL_ROOTWARD_WAKE, :offer)`)

- **Rootward Laundress** _(sad)_: Under the Bride Tree's bloom, nothing rots — not a leaf, not a flower, not a grief. Folks here forget how to say goodbye.
- **Rootward Laundress** _(neutral)_: Old Elowen wakes asked for three plain things: a tallow candle allowed to burn down, a wildflower picked outside Verdance so it can wilt, and a pre-Bleed song.
- **Rootward Laundress** _(sad)_: Will you help us gather them and hold one honest funeral at the Rootward's dead well?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:EL_ROOTWARD_WAKE, :resolve)`)

- **CHOICE:** **Rootward Laundress**: Are you ready to bring the candle, the wilted outside bloom, and the quiet song to the dead well?
  - > Hold the wake at the dead well.
    - [quest step: wake]
    - [se]
    - *You set the plain tallow wick on the well-coping and lay a wilted roadside daisy beside it. For the first time in years, petals curl brown inside Verdance.*
    - [script]
    - *A wild Phantump drifts down from the eaves, folds its leafy cloak neatly, and sits in silence beside the mourners while the old hymn rises.*
    - [if `switch(124)`]
      - **Hollow Mourner** _(sad)_: Rowan used to say everything that grows has to be allowed to end. Didn't think I'd hear someone prove it right under the Queen's own roots.
    - *The candle gutters down to warm wax and goes out cleanly. Nobody rushes to relight it.*
    - **Rootward Laundress** _(happy)_: There. One honest goodbye. Take this Cleanse Tag and TM20 — the Rootward won't forget you stood with us.
    - [quest complete]
  - > Give me a moment first.
    - **Rootward Laundress** _(neutral)_: The well isn't going anywhere. Come back when your hands are quiet.

**Scene `after`** (event: `pf_quest_run(:EL_ROOTWARD_WAKE, :after)`)

- **Rootward Laundress** _(happy)_: The Phantump still visits the dead well at dusk. Folks leave wilted meadow flowers for it now.

#### What the Bride Tree Hears (`EL_EVER_BLOOM`)

*Chapter 10 · Juno, the Heartgarden, Verdance (map 294) · rank 3 · 4 points · unlock `badges >= 9`*

Juno wants to know whether her Aunt Elin can still hear her. The Quiet Way says the Root carries voices. Juno says she'd like proof.

**Quest log steps:** `ask`: Help Juno carry a message to the Bride Tree the old way: by root, not by word. · `roots`: Follow the Heartgarden roots down to the place where they listen.

**Reward:** Floette "Ever-Bloom" Lv 44 (FLOWERVEIL), JUNO+2; +4 pts. **Touches:** Juno bond (+2); Elin / Homecoming foreshadowing.

**Scene `offer`** (event: `pf_quest_run(:EL_EVER_BLOOM, :offer)`)

- **Juno** _(sad)_: Everyone in Elowen says the Bride Tree's roots carry voices all the way to the sleepers. That Aunt Elin can still hear us.
- **Juno** _(neutral)_: I'm tired of people saying it like a proverb. Come down to the listening roots with me — I want to know for sure.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:EL_EVER_BLOOM, :resolve)`)

- [quest step: roots]
- *Beneath the Heartgarden arch, pale luminescent roots braid through the soil like harp strings.*
- **Juno** _(neutral)_: First try — I'll press a fresh flower-seed packet against the bark.
- *Nothing. Only the damp hush of garden earth.*
- **CHOICE:** **Juno**: Seeds aren't personal enough. What should we lay against the listening root?
  - > Tell Juno to place her own dried bouquet against the root.
    - [se]
    - *Juno unties the ribbon from her wrist and presses her travel-worn bouquet to the pale wood.*
    - [pause]
    - *Three slow heartbeats pass — then the roots hum back, soft and clear, the exact cadence of Aunt Elin's childhood counting rhyme.*
    - **Juno** _(shocked)_: ...That's her! That's the rhyme she used to count petals with when I couldn't sleep!
    - **Juno** _(happy)_: She hears us. She's really still in there!
    - [script]
    - *A single white blossom detaches from the canopy overhead and drifts down — a White Flower Floette nestled right inside its petals.*
    - **Juno** _(happy)_: Look — the Bride Tree answered back! Let's name it Ever-Bloom. Take care of it for both of us, okay?
    - [quest complete]
  - > Try tapping a rhythm on the bark yourself.
    - *The root echoes your tap flatly — wood answering wood, not memory.*
    - **Juno** _(neutral)_: Wait... it answers what belongs to HER. My bouquet — Aunt Elin tied this ribbon.
    - [se]
    - *When Juno presses her bouquet to the root, the entire grove hums back the counting rhyme.*
    - **Juno** _(happy)_: She heard me! Look — a white Floette floated down from the blossoms! Take Ever-Bloom with you — thank you for coming down here with me.
    - [quest complete]
  - > Let's sit here a minute before trying.
    - **Juno** _(sad)_: Okay... take a breath with me, then we'll listen again.

**Scene `after`** (event: `pf_quest_run(:EL_EVER_BLOOM, :after)`)

- **Juno** _(happy)_: Whenever I get scared about Crownhaven, I remember how the roots hummed back. Ever-Bloom's proof we're bringing her home.

#### The Twilight Cloister (`EL_TWILIGHT_CLOISTER`)

*Chapter 18 · the Abbess, the Twilight Cloister, Gloaming (map 440) · rank 5 · 5 points · unlock `badges >= 16`*

The last trial of the Quiet Way: walk the dusk-chapels from end to end without saying anything at all.

**Quest log steps:** `ask`: Cross the seven dusk-chapels. Every dialogue choice you're offered is a test; the right answer is always silence. · `end`: Reach the eighth chapel.

**Reward:** MAGICALSEED x3; +5 pts. **Touches:** Resonance (Harmony +2); unlocks the Quiet Way's Evergreen rank.

**Scene `offer`** (event: `pf_quest_run(:EL_TWILIGHT_CLOISTER, :offer)`)

- **Abbess of the Cloister** _(neutral)_: You have carried the Quiet Way through Elowen's orchards, roots, and rain. One rite remains.
- **Abbess of the Cloister** _(neutral)_: Seven dusk-chapels wind through the Twilight Cloister behind me. Walk from the first threshold to the eighth without speaking a single word.
- **Abbess of the Cloister** _(neutral)_: Every alcove will ask for your voice. Speaking costs no honour — only the walk. The bell will summon you back to the first stone to begin again.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:EL_TWILIGHT_CLOISTER, :resolve)`)

- **CHOICE:** **Abbess of the Cloister**: The dusk lanterns are lit along the seven chapels. Will you enter the Cloister in silence?
  - > Step into the First Dusk-Chapel.
    - [se]
    - **Soaked Child** _(sad)_: Excuse me — please! The fog came down while I was fetching peat. Which arch leads back to the hearth-lane?
    - **CHOICE:** First Chapel — the soaked child looks up, shivering.
      - > "Take the south arch by the willow."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: A kind word — yet a word all the same. The bell recalls you to the first stone whenever you wish to walk again.
        - [end scene]
      - > "Stay here, I'll call the Abbess."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: Care offered aloud breaks the hush. Catch your breath and begin again at the first threshold.
        - [end scene]
      - > (Kneel, point softly toward the warm hearth-lantern, and walk on.)
        - *The child follows your finger, smiles through the mist, and hurries toward the lamp. The first archway stays quiet.*
    - **Thornguard Sentry** _(angry)_: Well, look who wandered out of Crownhaven's mess. Still carrying that cracked key for the Directorate, outsider? Say something!
    - **CHOICE:** Second Chapel — the Thornguard blocks half the flagstone path.
      - > "I don't work for the Directorate."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: Pride answers faster than breath. The cloister bell calls you back to the first stone.
        - [end scene]
      - > (Step smoothly through the open half of the path without answering.)
        - *His shoulders drop half an inch as you pass without a sound. Only rain drips from the cedar eaves.*
      - > "Get out of my way."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: Anger echoes loudest under low stone. Return to the first threshold and try once more.
        - [end scene]
    - **Novice Bell-Ringer** _(sad)_: We ring the dusk bell for everyone we couldn't save in time. Give me one name you failed, traveller — just one, so I can ring for them.
    - **CHOICE:** Third Chapel — the novice holds the frayed bell-rope out to you.
      - > (Bow your head, touch the cold bronze rim once, and move on.)
        - *A single low hum vibrates under your palm — no words spoken, yet the novice lowers her eyes in understanding.*
      - > "Say a prayer for the Lowlight."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: Even grief asks for speech, and speech breaks the quiet. The bell returns you to the start.
        - [end scene]
      - > "Ring it for everyone."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: A noble answer — and an audible one. Rest a moment at the first stone.
        - [end scene]
    - **Voice in the Dark** _(neutral)_: Tell me honestly, Champion: after eighteen Locks and a broken sky, is Velmora even worth the oil it takes to keep one lamp lit?
    - **CHOICE:** Fourth Chapel — a guttering wick flickers on the stone sill.
      - > "Of course it is."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: Belief does not need a loud oath here. The bell returns you to the first archway.
        - [end scene]
      - > "Not if nobody tends it."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: True enough, yet spoken aloud. Step back to the first threshold and walk again.
        - [end scene]
      - > (Cup your hand around the flame until it steadies, then continue.)
        - *The wick catches bright amber against the twilight. The voice in the alcove says nothing more.*
    - **Your Reflection** _(neutral)_: Look at us. All those doors opened, all those mirrors crossed — admit it. You're terrified of what's waiting in Crownhaven, aren't you?
    - **CHOICE:** Fifth Chapel — your own reflection leans close inside a rain-darkened pane.
      - > "Maybe I am. I'm still going."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: Even answering yourself counts as speech in the Cloister. Begin again at the first stone.
        - [end scene]
      - > (Breathe out softly, letting the mist fog the pane, and pass on.)
        - *The reflection fades into clean silver vapour. Five chapels lie quietly behind you.*
      - > "You aren't me."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: Never argue with glass under a vow of silence. The bell recalls you to the start.
        - [end scene]
    - **Grey-Cloaked Pilgrim** _(neutral)_: No Crownhaven guards in here, friend. Just whisper whether you're tearing the Throne down or keeping it standing — I won't tell a soul.
    - **CHOICE:** Sixth Chapel — a grey-cloaked pilgrim leans from the pew.
      - > (Set a single fallen laurel leaf on the bench and keep walking.)
        - *The pilgrim stares at the quiet leaf, then leans back into the shadows without another word.*
      - > "Neither. I'm breaking the chains."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: A whisper is still a word. The sixth chapel nearly caught you — return to the first stone.
        - [end scene]
      - > "Keep your politics out of a chapel."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: Sharp words break quiet stone fastest. Return to the start whenever you're ready.
        - [end scene]
    - **Voice on the Wind** _(sad)_: ...Wait! Don't go in there alone — turn around, tell me you can hear me!
    - **CHOICE:** Seventh Chapel — wind through the cedar needles sounds unbearably like Juno calling your name.
      - > "Juno? I'm right here!"
        - [se]
        - **Abbess of the Cloister** _(neutral)_: The last threshold always wears the voice you love most. Breathe, and walk again from the first stone.
        - [end scene]
      - > "It's only the wind."
        - [se]
        - **Abbess of the Cloister** _(neutral)_: Naming the wind still breaks the vow! So close — begin again whenever you are ready.
        - [end scene]
      - > (Wait three slow heartbeats, keep your eyes forward, and cross the final sill.)
        - [quest step: end]
        - [se]
        - *The wind falls dead still. Beyond the seventh arch lies an open courtyard of pale stone and twilight moss — the Eighth Chapel.*
        - **Celestine** _(neutral)_: You made it through all seven without dropping a single word.
        - **Celestine** _(happy)_: No mask. No Warden's script. Just me, sitting on a cold bench before the sky breaks.
        - **Celestine** _(neutral)_: Everyone in Velmora shouts when they're afraid. You listened instead. Keep that quiet inside you when you stand on the Prism Arena.
        - **Celestine** _(happy)_: Take these three Magical Seeds — and the Quiet Way's Evergreen rank. You've earned it, friend.
        - [effects: RES+2]
        - [quest complete]
  - > Not yet — let me steady my breath first.
    - **Abbess of the Cloister** _(neutral)_: Silence does not hurry. The Cloister will wait for you.

**Scene `after`** (event: `pf_quest_run(:EL_TWILIGHT_CLOISTER, :after)`)

- **Abbess of the Cloister** _(happy)_: Evergreen of the Quiet Way. Walk softly, and remember what the Eighth Chapel kept for you.

#### Song of the Hallow Strait (`SQ_LAPRAS_SONG`)

*Chapter 0 · Captain Edda, Ferrow's Landing Pier (map 100) · rank 1 · 1 points · unlock `badges >= 0`*

Listen to the fog-guiding Lapras pod beside the Dovetail pier with Captain Edda.

**Quest log steps:** `ask`: Hear the Lapras pod's harmonic fog-song at Ferrow's Pier.

**Reward:** PEARL, MYSTICWATER; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:SQ_LAPRAS_SONG, :offer)`)

- [script]
- **Edda** _(neutral)_: Easy on the rail, sprog. Look down by the wet pilings — see that grey shell breaking the mist? My Wingull's already tucked its beak in.
- **Edda** _(happy)_: That's the Hallow Strait Lapras pod. Old deck-books say they understand plain speech, and they sing louder whenever a ferry's carrying somebody scared.
- **Edda** _(sad)_: Funny thing... I heard a woman hum that exact three-note pitch off my bow ten winters back, on a night thick as clam chowder. Care to stand a minute and listen?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:SQ_LAPRAS_SONG, :resolve)`)

- **CHOICE:** **Edda**: Fog's rolling in off the breakwater. How do you want to meet them, sprog?
  - > Hum three low notes back over the water.
    - [se]
    - [script]
    - **Edda** _(surprised)_: Ha! Look at the lead cow tilt her neck straight toward your boots! She's answering your pitch dead-on — steady as a silver tuning-fork.
    - **Edda** _(happy)_: You've got sea-ears, kid. Never mind what the landlubbers say about quiet passengers.
  - > Rest both hands on the rail and listen in silence.
    - [se]
    - [script]
    - **Edda** _(neutral)_: Not a word out of you, eh? Look at that — two calves floated right under the fender anyway, rubbing their flippers against the tarred timber.
    - **Edda** _(happy)_: Good sense. Lapras know the difference between an empty head and a calm one.
  - > Maybe after I stretch my sea-legs.
    - **Edda** _(neutral)_: Suit yourself, sprog. Tide's slack for another hour — pod won't wander far.
    - [end scene]
- **Edda** _(happy)_: There — three notes clear across the swell, and the fog's already thinning off the buoy. Take this Pearl and Mystic Water from the helm locker, sprog.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:SQ_LAPRAS_SONG, :after)`)

- **Edda** _(happy)_: Hear that low hum past the breakwater? Same pod still checks the Dovetail's mooring ropes every foggy evening.

#### Left Luggage (`SQ_INES_TRUNK`)

*Chapter 0 · Professor Larch, Tidewatch Research Station (map 103) · rank 1 · 1 points · unlock `badges >= 0`*

A rookie left a trunk in Tidewatch's spare bunk ten years ago and said they'd be back for it in a fortnight.

**Quest log steps:** `ask`: Open the trunk in Tidewatch's spare bunk with Larch.

**Reward:** SOOTHEBELL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:SQ_INES_TRUNK, :offer)`)

- **Larch** _(neutral)_: Before you bolt for the coast road, stop. I want a witness. There's a trunk beside my spare bunk, and I've finally got the hasp to move.
- **Larch** _(neutral)_: A rookie left it here the last Festival year. Same bunk as you. Same boots, nearly. 'Back in a fortnight, Professor, don't let anything nest in it.'
- **Larch** _(sad)_: That was ten years ago. Something's nested in it twice.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:SQ_INES_TRUNK, :resolve)`)

- **CHOICE:** **Larch**: Shirts. A tide table. And a Festival ticket. Standing room, the last day, AF 290. What are you looking at me like that for?
  - > Ask if they ever wrote.
    - **Larch** _(neutral)_: Every town. I had postcards all the way round. Briarwick, Ebbmouth, one from Duneholt with sand still in it.
    - **Larch** _(sad)_: The last one's from Crownhaven. It says 'You can see EVERYTHING from here.' A lot of people were standing in the good places that day.
  - > Fold the shirts back in properly.
    - [se]
    - **Larch** _(surprised)_: ...You didn't have to do that.
    - **Larch** _(deadpan)_: They were folded badly to begin with. That's how I know nobody's been in it. I've been very scientific about not touching it.
  - > I'll come back to this.
    - **Larch** _(neutral)_: Take your time. It's waited ten years. It can manage five minutes.
    - [end scene]
- [se]
- **Larch** _(neutral)_: Here. A Soothe Bell, wrapped in a sock so it wouldn't ring on the ferry. It's no use to a trunk. You take it, and let it ring.
- **Larch** _(deadpan)_: And write to me. I don't care what you say. Put sand in it.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:SQ_INES_TRUNK, :after)`)

- **Larch** _(neutral)_: I've put the trunk back by the bunk. I've left the hasp undone, though. In case.

#### Stance of the Belt (`CB_KAITO_1`)

*Chapter 1 · Warden Kaito, Accord Proving Ring (map 111) · rank 1 · 2 points · unlock `badges >= 0`*

Train with Warden Kaito and his veteran Sawk before sunset to learn why Sawk ties its belt tight before every spar.

**Quest log steps:** `ask`: Practice footwork and stance breathing beside Kaito and Sawk.

**Reward:** EXPCANDYS x3, BLACKBELT; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_KAITO_1, :offer)`)

- [script]
- **Kaito** _(neutral)_: Wait. Watch Sawk's hands before it crosses the chalk line. Hear the weave creak?
- **Kaito** _(happy)_: Pokédex says tying its black belt sends courage straight through its shoulders. Truth is simpler — a tight knot reminds you not to throw a strike you can't stand behind.
- [script]
- **Kaito** _(neutral)_: Even Riolu's tugging its own little wrist-wrap straight, though it keeps one ear on the door. Ten minutes of breath-and-footing before dark?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_KAITO_1, :resolve)`)

- **CHOICE:** **Kaito**: Heels down. Shoulders loose. Ready to step onto the chalk?
  - > Square my feet and match Sawk's exhale.
    - [se]
    - [script]
    - **Kaito** _(happy)_: Good. No bouncing on your toes like a nervous rookie — Sawk just gave you the half-nod it usually saves for ten-year fighters.
    - **Kaito** _(neutral)_: Your team reads your heels before they read your orders. Plant yourself, and they'll hold the line.
  - > Ask why Riolu keeps staring toward the ring gate.
    - [script]
    - **Kaito** _(sad)_: ...Sharp eyes. Riolu hates iron latches snapping shut behind it, and somebody just bolted the tool shed. It threw the pup off its rhythm.
    - [se]
    - **Kaito** _(neutral)_: Forget the gate. Step in, drop your weight, and breathe out on three. That's better.
  - > Give me a minute to shake out my legs.
    - **Kaito** _(neutral)_: Mats aren't going anywhere. Come back when your breath's steady.
    - [end scene]
- **Kaito** _(happy)_: Solid work. Take these Exp. Candies and a spare Black Belt — Saltmere's theatre tricks won't rattle a fighter with honest footing.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_KAITO_1, :after)`)

- [script]
- **Kaito** _(happy)_: Sawk just squared its shoulders when you walked in. That's high praise from a belt that old.

#### Orchard Troop (`PD_MANKEY_ORCHARD`)

*Chapter 1 · Orchard Hand, Windfall Row (map 521) · rank 1 · 2 points · unlock `badges >= 8`*

Calm a furious wild Mankey troop agitated by a Directorate Lattice hum along Hale's Bramble.

**Quest log steps:** `ask`: Share calm berries with the Mankey troop on Windfall Row.

**Reward:** PECHABERRY x5, Mankey Lv 14 (DEFIANT); +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PD_MANKEY_ORCHARD, :offer)`)

- [script]
- **Orchard Hand** _(panic)_: Duck! That's the third windfall peach slung past my ear! The Directorate's roadside Lattice relay buzzed once at noon and set off the whole ridge!
- **Orchard Hand** _(sad)_: You know what the Pokédex says — if one Mankey loses its temper, the whole troop catches fire until there's not a fence-post left standing. Even my Herdier crawled under the cider cart!
- **Orchard Hand** _(neutral)_: I've got a hamper of sweet Pecha Berries right here, only my knees rattle every time the alpha rattles the rail. Lend a steady hand?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PD_MANKEY_ORCHARD, :resolve)`)

- **CHOICE:** **Orchard Hand**: Look at that little furball stomping the top post. How do we quiet the troop?
  - > Set the Pecha basket down and take two slow breaths.
    - [script]
    - **Orchard Hand** _(surprised)_: Well I'll be — the alpha froze mid-snarl! Sniffed your cuff, snatched a bruised Pecha with both paws, and sat right down on the fence-rail to chew!
    - **Orchard Hand** _(happy)_: Whole troop's climbing back into the boughs now. Guess it helps when somebody doesn't smell like panicked sweat or buzzing copper wire.
  - > Whistle low to drown out the Directorate relay hum.
    - [se]
    - [script]
    - **Orchard Hand** _(surprised)_: Smart! The alpha's ears swiveled right away from the humming pylon and locked onto your tune — then it scooped two Pechas straight out of the hamper!
    - **Orchard Hand** _(happy)_: The Directorate promises warm orchards in winter, then lets their wires drive the wildlife half-mad. You've got real calm in you, traveler.
  - > Let me check my pack first.
    - **Orchard Hand** _(panic)_: Don't take long — those cider barrels won't survive another volley!
    - [end scene]
- [script]
- **Orchard Hand** _(happy)_: Ha! Look who hopped down and thumped your boot with its tail — the boldest Mankey wants to travel with you! Take these extra Pecha Berries for the road, too.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_MANKEY_ORCHARD, :after)`)

- **Orchard Hand** _(happy)_: Fence is still standing and the rest of the troop's snoring in the sunny boughs. Best afternoon's peace we've had since the Directorate strung that relay.

#### Two Seats on the Breakwater (`CB_JUNO_KESTREL_1`)

*Chapter 2 · Juno, Saltmere Harbour (map 140) · rank 1 · 2 points · unlock `badges >= 0 && var(102) < 10`*

Juno and Tessa can't agree who Saltmere's harbour lanterns are for. Neither of them is going to let it go.

**Quest log steps:** `ask`: Sit with Juno and Tessa on the Saltmere breakwater.

**Reward:** EXPCANDYM x2, JUNO+1; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_JUNO_KESTREL_1, :offer)`)

- [script]
- **Juno** _(sad)_: \PN, tell her! Even Sweetpea tried rolling a salt-caramel wrapper onto her boot to cheer her up, and she STILL says nobody ought to light harbour lanterns for strangers.
- **Tessa** _(angry)_: I didn't say ought. I said who pays. Look at the quay ledger. Every drop of whale-oil on this wall is charged to hulls that dock. Nobody budgets for the ones that don't come back.
- **Juno** _(neutral)_: That Wingull just tried nicking my snack cone and you flicked a pebble to shoo it off without even looking up, Tessa. You care more than you let on.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_JUNO_KESTREL_1, :resolve)`)

- **CHOICE:** **Tessa**: I had a pebble. Go on then, \PN. Settle it, so she stops lecturing my boots.
  - > Back Juno. You light a lamp for whoever still needs the shore.
    - [script]
    - **Juno** _(happy)_: Yes! Hear that, Tessa? Sweetpea's doing her little victory spin! Even one lantern on a foggy wall means somebody remembered you were out there.
    - **Tessa** _(sad)_: ...Stop tapping my laces, you ridiculous berry. Fine. My brother used to leave the porch light on till I got in. Nobody paid him for it either.
  - > Meet Tessa halfway. Oil isn't free, so tend the lights that matter.
    - **Tessa** _(surprised)_: ...Huh. Somebody who can count. Waste a lamp tonight and it's dark when the real storm hits.
    - **Juno** _(happy)_: Wait, that STILL means lighting the breakwater tonight! Look, Tessa's mouth twitched! You almost smiled, don't hide behind your collar!
  - > I'll let you two argue with the tide for now.
    - **Juno** _(sad)_: Don't leave me alone with Lady Ledger! Come sit with us once you're free!
    - [end scene]
- **Tessa** _(neutral)_: Keep your voice down, Hale. Here. Split these candies with your team before the sea-mist ruins the paper, \PN. Don't make a speech about it.
- **Juno** _(happy)_: See? Best twilight truce in Saltmere! Thanks for sitting on the cold wall with both of us.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_JUNO_KESTREL_1, :after)`)

- **Juno** _(happy)_: All twelve harbour lanterns stayed lit past midnight, and I swear I saw Tessa top off the last wick before she walked back to the inn.

#### The Velvet Rag (`PD_MIMIKYU_CURTAIN`)

*Chapter 2 · Playhouse Seamstress, Saltmere Playhouse Lane (map 140) · rank 1 · 2 points · unlock `badges >= 0`*

Help a lonely Thistledown Mimikyu mend a velvet theatre-cloak out of Dorian's scrap curtain.

**Quest log steps:** `ask`: Carry scrap velvet from Saltmere Playhouse to patch the Mimikyu's disguise.

**Reward:** SPELLTAG; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PD_MIMIKYU_CURTAIN, :offer)`)

- [script]
- **Playhouse Seamstress** _(sad)_: Shh — don't lift the cloth bolt! A tiny Mimikyu drifted in from Thistledown lane and dragged a yard of Dorian's crimson curtain scrap behind the hat-boxes.
- **Playhouse Seamstress** _(neutral)_: Pokédex says Mimikyu patch rags by candlelight just hoping somebody will look at them without screaming. Poor mite's chalk ears are crooked and its hem is dragging in puddle-salt.
- [script]
- **Dorian** _(happy)_: Aha! Even my Chatot spotted our shy backstage guest! Never begrudge a fellow performer good velvet, darling — help my stitcher pin a proper cloak without peeking underneath!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PD_MIMIKYU_CURTAIN, :resolve)`)

- **CHOICE:** **Playhouse Seamstress**: Its little shadow-claw is holding the fabric up for us. How should we finish the cloak?
  - > Hold the crimson hem taut while keeping my eyes strictly on the seam.
    - [se]
    - [script]
    - **Playhouse Seamstress** _(happy)_: Steady fingers! Not even a sideways glance under the rag — hear that happy little rattle? It straightened its own chalk ear in the mirror!
    - **Dorian** _(happy)_: Magnificent etiquette! Every soul in Velmora wears a borrowed costume now and again, darling — the least we can do is tailor it kindly.
  - > Pin a tiny spare gold tassel from Dorian's prop trunk onto the collar.
    - [se]
    - [script]
    - **Dorian** _(surprised)_: Oh, inspired! Look at it twirl twice before the dressing-room glass — a standing ovation waiting to happen!
    - **Playhouse Seamstress** _(happy)_: Bless its little stitched heart. I haven't seen a Mimikyu puff up that proud in twenty seasons.
  - > I'll lend a hand in a moment.
    - **Playhouse Seamstress** _(neutral)_: We'll keep the pins out of sight till you're back — wouldn't want to spook the poor dear.
    - [end scene]
- **Playhouse Seamstress** _(happy)_: Look by your boot-toe! It slid a warm Spell Tag out from under its new crimson hem — that's its way of signing your playbill.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_MIMIKYU_CURTAIN, :after)`)

- **Dorian** _(happy)_: Our shy velvet understudy still watches rehearsals from the rafters, darling. Chatot even saves it the best harmony line.

#### The Moth's Weight (`CB_TAMSIN_1`)

*Chapter 3 · Warden Tamsin, Briarwick (map 120) · rank 1 · 2 points · unlock `badges >= 1`*

Help Warden Tamsin sort her grandmother's heirloom loom patterns without tearing the silk.

**Quest log steps:** `ask`: Sort the Briarwick heirloom loom ledgers with Tamsin.

**Reward:** SILKSCARF; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_TAMSIN_1, :offer)`)

- [script]
- **Tamsin** _(sad)_: Hold still, Ribombee — stop dusting pollen onto the ink, you're making me sneeze! Sorry, \PN. My gran left forty heirloom loom patterns in this cedar chest, and the oldest reel's fraying.
- **Tamsin** _(neutral)_: Look at the margins. Not one of them is signed by a single master weaver — every bolt lists the spinners, the dyers, even the kids who fetched mulberry leaves for the silk-moths.
- **Tamsin** _(sad)_: Directorate salesmen keep telling me one Lattice wire replaces twelve looms. Easy to say when you've never felt how heavy a village's memory weighs in your palms.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_TAMSIN_1, :resolve)`)

- **CHOICE:** **Tamsin**: My hands are still ink-stained from the dye vat. Could you hold the warp-spool while Leavanny and I wind the oldest silk?
  - > Keep even tension on the cedar spool without rushing.
    - [script]
    - **Tamsin** _(happy)_: Oh — steady! Look at Leavanny snipping the frayed selvage clean with one leaf-blade without snagging a single warp thread!
    - **Tamsin** _(blush)_: You've got better loom-hands than half the apprentices I yelled at last Tuesday. Don't tell them I said that.
  - > Ask which pattern in the chest was her grandmother's favorite.
    - [script]
    - **Tamsin** _(happy)_: That moth-wing border right there — same stitch as the shawl around my shoulders. Gran said a good weave holds warmth without choking the wearer.
    - **Tamsin** _(neutral)_: Ribombee just tucked the loose end cleanly under the batten. There — wound straight and safe for another fifty winters.
  - > Let me wash my hands first and come right back.
    - **Tamsin** _(neutral)_: Good instinct — raw Briarwick silk remembers every drop of road-grease. I'll keep the chest lid propped.
    - [end scene]
- **Tamsin** _(happy)_: All forty ledgers labeled and dry. Take this heirloom Silk Scarf, \PN — woven long before the Directorate ever strung a copper wire into Elowen.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_TAMSIN_1, :after)`)

- **Tamsin** _(happy)_: Leavanny folded the last heirloom bolt right beside Gran's shawl. Whenever I doubt myself, I read all the names in the margin again.

#### Frost-Dew Cluster (`PD_SNOM_FROSTLOOM`)

*Chapter 3 · Woodland Forager, Gossamer Wood (map 524) · rank 1 · 2 points · unlock `badges >= 1`*

Rescue a shivering Snom cluster feeding on crystalline frost-dew at the edge of the Glasswood.

**Quest log steps:** `ask`: Clear fallen glass twigs from the Snom feeding hollow in Gossamer Wood.

**Reward:** NEVERMELTICE, Snom Lv 26 (ICESCALES); +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PD_SNOM_FROSTLOOM, :offer)`)

- [script]
- **Woodland Forager** _(neutral)_: Watch your boots by the birch roots — hear that tiny chattering click? A whole cluster of wild Snom's trapped behind fallen Bleed-glass twigs.
- **Woodland Forager** _(sad)_: Pokédex says Snom eat clean snow every night to grow their icy back-spikes. Only this crystal-crust from the Glasswood edge cuts their little mouths if they chew it.
- **Woodland Forager** _(neutral)_: My hands go numb touching Bleed-wood for two seconds, yet it doesn't seem to rattle you a bit. Help me clear their hollow?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PD_SNOM_FROSTLOOM, :resolve)`)

- **CHOICE:** **Woodland Forager**: The smallest one's puffing frosty mist at the thorns. How should we open the hollow?
  - > Lift the glassed birch boughs slowly from the base.
    - [se]
    - [script]
    - **Woodland Forager** _(surprised)_: Didn't even snap a twig — and the crystal rim didn't bite your palms once! Look at the whole cluster inching straight for the clean drift-snow!
    - **Woodland Forager** _(happy)_: Listen to those tiny mandibles crunching away. Best sound in Gossamer Wood.
  - > Scoop fresh frost-dew onto a flat bark tray beside the gap.
    - [se]
    - [script]
    - **Woodland Forager** _(happy)_: Clever! Five little white lumps waddled straight out from under the glass tangle and onto your bark tray without a single scratch!
    - **Woodland Forager** _(neutral)_: Once they're out of the thorns, lifting the dead branch is easy work.
  - > Let me pull my gloves on first.
    - **Woodland Forager** _(neutral)_: No rush — I'll keep the wild Murkrow off the hollow while you get ready.
    - [end scene]
- [script]
- **Woodland Forager** _(happy)_: Ha — look at the tiniest Snom climbing straight up your cuff to nibble a snowflake off your sleeve! Take it and this Never-Melt Ice — clearly you've been chosen.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_SNOM_FROSTLOOM, :after)`)

- **Woodland Forager** _(happy)_: The rest of the Snom cluster is fat as snowballs under clean frost-dew now. Not a Bleed twig left within twenty paces.

#### Ruin Contract: Snuff the Dusk Lanterns (`RUIN_CT_MOTH_ASH`)

*Chapter 18 · Ash Broker, Gloaming Shadow Arch (Act V Ruin) (map 440) · rank 1 · 5 points · unlock `ruin_route`*

Snuff the ward-lanterns protecting Gloaming's perimeter so Bleed floods the canopy.

**Quest log steps:** `accept`: Accept the Dusk Lantern contract in Gloaming. · `snuff`: Break the Thornguard ward patrol.

**Reward:** $22000, CHOICESCARF, SILVERPOWDER; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:RUIN_CT_MOTH_ASH, :offer)`)

- *Ash Broker: Celestine's ward-lanterns are the only thing keeping the Bleed out of Gloaming's roots.*
- [quest accepted]
- [quest step: snuff]

**Scene `resolve`** (event: `pf_quest_run(:RUIN_CT_MOTH_ASH, :resolve)`)

- [battle]
- *One by one, the dusk lanterns die. Gray ash drifts down through Elowen's highest boughs.*
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:RUIN_CT_MOTH_ASH, :after)`)

- *Ash Broker: Every ward-lantern on the perimeter is cold glass. The canopy won't bloom again.*

#### The Academy Test (`FV_ACADEMY`)

*Chapter 3 · Master Renzo, Fernveil, the Academy courtyard (map 530) · rank 1 · 3 points · unlock `badges >= 2`*

Master Renzo's entrance test: three Genin, back to back, no rest between.

**Quest log steps:** `spars`: Beat Genin Kai, Nori and Taro back to back in Fernveil's Academy courtyard.

**Reward:** SMOKEBALL, EXPCANDYS x3; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:FV_ACADEMY, :offer)`)

- **Master Renzo** _(neutral)_: Welcome to Fernveil's cedar ring, \PN. Every shinobi who walks under these fronds begins the same way—three spars: Kai, Nori, and Taro.
- **Master Renzo** _(neutral)_: Back to back, no Healing Lodge between bouts, and no begging the ferns for mercy. Best all three and you tie on the Leaf Ribbon.
- **CHOICE:** **Master Renzo**: Care to step onto the moss?
  - > I'm ready.
    - [quest accepted]
    - [script]
    - **Master Renzo** _(neutral)_: Keep a sharp eye on who leads your team onto this ground today. Our illusionists have a wicked habit of quizzing your memory later.
    - [continue: spars]
  - > Not yet.
    - **Master Renzo** _(neutral)_: The ferns aren't going anywhere. Neither are those three, though Kai's already bouncing on his heels.

**Scene `spars`** (event: `pf_quest_run(:FV_ACADEMY, :spars)`)

- **Genin Kai** _(happy)_: First blade of the Entrance Test! Speed beats steel every time—let's see if you can read the wind!
- [gauntlet, no healing] NINJA_GENIN Kai (v0) -> NINJA_GENIN Nori (v0) -> NINJA_GENIN Taro (v0)
  - on won:
    - **Genin Taro** _(surprised)_: Wait—all three of us, in one breath? Not even a breather between spars?!
    - **Master Renzo** _(happy)_: Clean footwork, steadier nerve. Tie this on, \PN—the Leaf Ribbon. Fernveil's hearth, bank, and job board stand open to you.
    - [quest complete]
  - on lost:
    - **Master Renzo** _(neutral)_: No shame in kissing the moss on your first try. Catch your breath at the Lodge and come back when your stance settles.

**Scene `after`** (event: `pf_quest_run(:FV_ACADEMY, :after)`)

- **Master Renzo** _(neutral)_: A Leaf Ribbon never made a shinobi on its own—it's what you carry while wearing it that counts. Try not to let Kai hear you say that.

#### Shadow of the Canopy (`FV_CANOPY`)

*Chapter 6 · Kunoichi Mei, Fernveil, the Lantern Gate (map 530) · rank 1 · 3 points · unlock `badges >= 5`*

Directorate scouts have followed the leaf-marks to Fernveil's gate. Fight them beside Kunoichi Mei.

**Quest log steps:** `gate`: Fight the two Directorate scouts beside Mei at Fernveil's Lantern Gate.

**Reward:** MIRACLESEED, EXPCANDYM x3; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:FV_CANOPY, :offer)`)

- **Kunoichi Mei** _(serious)_: Directorate timber-scouts have been sniffing along the Briarwick treeline since dawn. Two of them actually cracked our leaf-marks.
- **Kunoichi Mei** _(serious)_: They're crouched outside the Lantern Gate right now with charcoal and parchment. If that sketch leaves Gossamer Wood, Fernveil stops being a secret.
- **CHOICE:** **Kunoichi Mei**: Stay low, keep your voice down, and cover my left flank. Coming?
  - > Lead the way.
    - [quest accepted]
    - [continue: gate]
  - > Give me a moment.
    - **Kunoichi Mei** _(neutral)_: A moment. Not half an afternoon—they draw fast.

**Scene `gate`** (event: `pf_quest_run(:FV_CANOPY, :gate)`)

- *Two figures in Directorate slate-grey crouch beneath the gate lanterns, a half-drawn map of Fernveil pinned flat under a river stone.*
- **Kunoichi Mei** _(serious)_: Left flank, \PN—now!
- [partner_battle]

**Scene `after`** (event: `pf_quest_run(:FV_CANOPY, :after)`)

- **Kunoichi Mei** _(neutral)_: Directorate grey sticks out a mile off against green moss. You'd think an empire with that many ledgers could afford green cloaks.

#### The Stolen Scroll (`FV_SCROLL`)

*Chapter 10 · Master Renzo, Fernveil, then Ebbmouth, the Whalebone Road and Rimeholt (map 530) · rank 1 · 4 points · unlock `badges >= 9`*

Kage, a former Academy student, has stolen the Scroll of Dew and run north. Follow him.

**Quest log steps:** `ebbmouth`: Ask on Ebbmouth's docks where the hooded runner went. · `whalebone`: Follow the runner up the Whalebone Road. · `quay`: Corner Kage in Rimeholt's Thane's Harbour. · `return`: Bring the Scroll of Dew back to Chief Haru in Fernveil.

**Reward:** $6000; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:FV_SCROLL, :offer)`)

- *The iron watch-bell above Fernveil tolls—three sharp strikes, a breath, and one low note.*
- **Master Renzo** _(angry)_: The Scroll of Dew is gone from the Elder Shrine. Kage took it—one of my own students, years back. Left the ring with a bruised pride and came back for the one ink-roll we swore he'd never touch.
- **Master Renzo** _(serious)_: He broke north toward the coast. Nobody slips out of Elowen by sea without Ebbmouth's dockhands seeing their boots.
- **CHOICE:** **Master Renzo**: Will you run him down and bring our scroll home?
  - > I'll find him.
    - [quest accepted]
    - **Master Renzo** _(neutral)_: Ask along Ebbmouth's wharves. For a boy trained in stealth, Kage could never resist making an exit people talk about.
  - > Not now.
    - **Master Renzo** _(neutral)_: Don't wait long. Every hour puts another league of salt and snow between us and that seal.

**Scene `ebbmouth`** (event: `pf_quest_run(:FV_SCROLL, :ebbmouth)`)

- **Dockhand** _(neutral)_: A hooded runner? Oh, you mean the show-off who vaulted three herring crates at sunrise just to avoid using the stairs like a normal person?
- **Dockhand** _(neutral)_: Took a coal barge's dinghy straight for the frostline—last I spotted his cloak, he was booking it up the Whalebone Road toward Rimeholt.
- [quest step: whalebone]

**Scene `whalebone`** (event: `pf_quest_run(:FV_SCROLL, :whalebone)`)

- *A dark-cloaked silhouette stands motionless in the swirling snow with its back turned to you...*
- *...and pops into a theatrical cloud of cedar smoke! A weighted grain sack in a borrowed cloak flops unceremoniously into the drift.*
- **Kage** _(smug)_: Ha! Renzo really sent an errand-runner to fetch his precious heirloom? Go home before your ears frost off—Rimeholt's harbour freezes faster than Fernveil's little tricks!
- [quest step: quay]

**Scene `quay`** (event: `pf_quest_run(:FV_SCROLL, :quay)`)

- **Kage** _(angry)_: A hundred years locked behind cedar lattice, and all Renzo ever said was 'you aren't ready.' I'm done waiting for old men to hand out permission!
- [trainer battle] NINJA_ROGUE Kage (v0)
  - on won:
    - *Kage's jaw tightens. He drops the lacquered scroll-case onto the frosted stone and vaults cleanly over the harbour seawall before the cylinder even stops rolling.*
    - [quest step: return]
    - *You retrieve the Scroll of Dew—its silk knot still unbroken.*
  - on lost:
    - **Kage** _(smug)_: That's the best Fernveil's new favourite can muster? Walk back south and tell Renzo the Scroll of Dew finally found someone brave enough to carry it.

**Scene `return`** (event: `pf_quest_run(:FV_SCROLL, :return)`)

- **Chief Haru** _(neutral)_: The Scroll of Dew... and the silk knot is still untouched. Kage ran half the length of Velmora and still couldn't bring himself to break the seal.
- **Chief Haru** _(neutral)_: He thinks we locked it away out of fear. We locked it away because every hand that reaches for it in anger only reads back its own shadow. Choose a keepsake from the village, \PN—you've earned it.
- **CHOICE:** **Chief Haru**: Which will you take?
  - > Wise Glasses.
    - [receive WISEGLASSES x1]
  - > Muscle Band.
    - [receive MUSCLEBAND x1]
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:FV_SCROLL, :after)`)

- **Master Renzo** _(sad)_: Kage is still out there in the frost somewhere. We taught him how to vanish in six paces—we just never taught him when to stand still.

#### Five Shadows, One Truth (`FV_SHADOWS`)

*Chapter 13 · Chief Haru, Fernveil, the village square (map 530) · rank 1 · 5 points · unlock `badges >= 12`*

Chief Haru gives you a stream-raised Froakie. Illusionist Ren will test what you remember of your own road.

**Quest log steps:** `copies`: With thirteen badges, find the real Illusionist Ren among his copies in the square.

**Reward:** $8000; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:FV_SHADOWS, :offer)`)

- **Chief Haru** _(neutral)_: The cold brook behind the Elder Shrine raises only one Froakie a generation. Ever since you brought the Scroll of Dew home, this little watcher hasn't taken its eyes off your boots.
- **Chief Haru** _(neutral)_: Take it with you, \PN. Once you hold thirteen Badges, step into the square and face Illusionist Ren—he tests every shinobi who raises one of our brook-born.
- [quest accepted]
- [receive Froakie Lv 67 (TORRENT)]
- **Chief Haru** _(neutral)_: Look after it well. A Froakie never forgets the first hand it chose to jump into.

**Scene `copies`** (event: `pf_quest_run(:FV_SHADOWS, :copies)`)

- **Illusionist Ren** _(smug)_: Five shadows, one truth—and not a single coin-flip to save you. Every phantom I cast tells a neat, convincing lie about your own road; only the real me tells it straight.
- *Five identical Illusionist Rens step smoothly out of the lantern mist, every one wearing the exact same crooked smile.*
- [clone_gauntlet]

**Scene `after`** (event: `pf_quest_run(:FV_SHADOWS, :after)`)

- **Illusionist Ren** _(neutral)_: Four polished lies and one plain memory. You'd be amazed how often people pick whichever copy sounds the most dramatic.

#### The Humming Heartstone (`FV_STONE`)

*Chapter 17 · Chief Haru, Fernveil, the Elder Fern Shrine (map 530) · rank 1 · 2 points · unlock `badges >= 16`*

Chief Haru has kept a stone for the shinobi who saw through Ren's copies.

**Quest log steps:** `take`: Take the stone from Chief Haru.

**Reward:** GRENINJITE; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:FV_STONE, :offer)`)

- **Chief Haru** _(neutral)_: Ren came by grinning like a Meowth that stole the cream—he says you cut right through his five shadows. Then this belongs in your palm, \PN: a heartstone split from the same river-vein as mine.
- [quest accepted]
- [quest complete]
- **Chief Haru** _(neutral)_: Pair it with your Mega Ring, and your Greninja will answer with everything it has ever been.

**Scene `waiting`** (event: `pf_quest_run(:FV_STONE, :waiting)`)

- **Chief Haru** _(neutral)_: I am keeping a humming stone safe for you beneath the shrine. Not quite yet—bring me sixteen Badges first. Power like this asks for a road wide enough to hold it.

**Scene `after`** (event: `pf_quest_run(:FV_STONE, :after)`)

- **Chief Haru** _(neutral)_: Feel that faint hum in your pocket whenever Greninja steps out? Mine still sings the exact same note.

#### The Leaf Crown (`FV_CROWN`)

*Chapter 18 · Chief Haru, Fernveil, beneath the Elder Fern Shrine (map 530) · rank 1 · 5 points · unlock `badges >= 17`*

Chief Haru will name a successor beneath the Elder Fern Shrine. Win the Leaf Crown from him.

**Quest log steps:** `duel`: Defeat Chief Haru beneath the Elder Fern Shrine.

**Reward:** $15000; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:FV_CROWN, :offer)`)

- **Chief Haru** _(neutral)_: Seventeen Badges, and dust from every kingdom in Velmora on your hem. Look up, \PN—the succession lantern is lit beneath the Elder Fern.
- **Chief Haru** _(serious)_: Every chief Fernveil has ever known had to outlast the one standing before them. If my time on this moss has to end, I'd rather lose to you than to anyone alive.
- **CHOICE:** **Chief Haru**: Will you cross blades with me for the Leaf Crown?
  - > I will.
    - [quest accepted]
    - [continue: duel]
  - > Not yet.
    - **Chief Haru** _(neutral)_: Take your time. The succession lantern burns steady until you step back into the light.

**Scene `duel`** (event: `pf_quest_run(:FV_CROWN, :duel)`)

- [trainer battle] NINJA_CHIEF Haru (v0)
  - on won:
    - **Chief Haru** _(happy)_: There it is—the wind turned, and the leaves chose. Fernveil rests in steady hands now, Shadow.
    - **Chief Haru** _(neutral)_: Every chief leaves their successor an heirloom from the cedar chest. Choose whichever serves your road best.
    - **CHOICE:** **Chief Haru**: Which heirloom will you carry?
      - > Focus Sash.
        - [receive FOCUSSASH x1]
      - > Loaded Dice.
        - [receive LOADEDDICE x1]
    - [quest complete]
  - on lost:
    - **Chief Haru** _(neutral)_: Not this evening—these old knees still have one sprint left in them! Rest at the Lodge; the lantern will still be waiting tomorrow.

**Scene `after`** (event: `pf_quest_run(:FV_CROWN, :after)`)

- **Chief Haru** _(happy)_: Shadow of Fernveil. Half the fronds in the village dip when you walk past now—ignore them, it goes straight to their roots.

#### Sparks on the Breakwater (`ER_C01_1`)

*Chapter 1 · Harbour Kid, Saltmere - Harbour & Breakwater (map 146) · rank 1 · 1 points · unlock `badges >= 0`*

Show the harbour kid a Volbeat.

**Quest log steps:** `ask`: Show the harbour kid a Volbeat.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_1, :offer)`)

- **Harbour Kid** _(neutral)_: Grandad swears Volbeat light up like harbour lanterns whenever they're proud of themselves, only I've never seen one up close.
- **Harbour Kid** _(neutral)_: If you catch a Volbeat, would you bring it down to the breakwater so I can see?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Harbour Kid** _(neutral)_: Brilliant! I'll keep my sketchpad dry right here by the pilings!
  - > Not now.
    - **Harbour Kid** _(neutral)_: Aw, fair enough—I'll just keep squinting at the tall grass from here.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_1, :turnin)`)

- [if `party_has(:VOLBEAT)`]
  - **Harbour Kid** _(neutral)_: WHOA—its tail really does glow! Grandad wasn't spinning tall tales! Here, take my saved allowance!
  - [quest complete]
- [else]
  - **Harbour Kid** _(neutral)_: Still hunting that Volbeat? Grandad says they come out over Lacecliff Walk once it's dark.

**Scene `after`** (event: `pf_quest_run(:ER_C01_1, :after)`)

- **Harbour Kid** _(neutral)_: Sketched your Volbeat forty times already. Mum pinned the sparkliest one straight over the hearth!

#### A Letter for Old Town (`ER_C01_2`)

*Chapter 1 · Postmistress Orla, Ferrow's Landing (map 100) · rank 1 · 1 points · unlock `badges >= 0`*

Take Orla's letter to Bess in Saltmere's Old Town.

**Quest log steps:** `ask`: Take Orla's letter to Bess in Saltmere's Old Town. · `report`: Tell Postmistress Orla it was delivered.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_2, :offer)`)

- **Postmistress Orla** _(neutral)_: The Saltmere packet's delayed on the tide again, and this waxed letter for Bess in Saltmere's Old Town has been staring at me three days.
- **Postmistress Orla** _(neutral)_: You've got brisker boots than our ferryman—could you run it over to Bess for me?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Postmistress Orla** _(neutral)_: Bless your stride! Bess lives near the Old Town lamp-posts—can't miss her.
  - > Not now.
    - **Postmistress Orla** _(neutral)_: No bother, dear. Three days or four, the gulls won't steal it off my counter.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_2, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Postmistress Orla** _(neutral)_: Safe in Bess's hands? That's one less scowl on tomorrow's ferry. Here, earned every copper!
  - [quest complete]
- [else]
  - **Postmistress Orla** _(neutral)_: Still tucking Bess's letter safe? Try Saltmere's Old Town by the streetlamps.

**Scene `after`** (event: `pf_quest_run(:ER_C01_2, :after)`)

- **Postmistress Orla** _(neutral)_: Miracle of miracles—the morning packet actually docked on the bell today!

**Scene `handoff`** (event: `pf_quest_run(:ER_C01_2, :handoff)`)

- **Bess** _(neutral)_: Post from Ferrow's Landing at last! I was halfway sure a Wingull ate it—tell Orla she's a saint!
- [quest step: report]

#### The Lost Lantern (`ER_C01_3`)

*Chapter 1 · Ferryman Bryn, The Ferrymen's Mile (map 520) · rank 1 · 1 points · unlock `badges >= 0`*

Find Bryn's ferry lantern in the Saltmere sea-cave.

**Quest log steps:** `ask`: Find Bryn's ferry lantern in the Saltmere sea-cave. · `report`: Bring it back to Ferryman Bryn.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_3, :offer)`)

- **Ferryman Bryn** _(neutral)_: Chased a brazen Wingull down into the Saltmere sea-cave after it pinched my kipper roll, and dropped my brass ferry lantern.
- **Ferryman Bryn** _(neutral)_: It's fitted with blue harbour-glass. If you're brave enough for the deep pool, could you fish it out?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Ferryman Bryn** _(neutral)_: Good lad! Check down by the Saltmere sea-cave's deep pool—brass sinks straight to the rim.
  - > Not now.
    - **Ferryman Bryn** _(neutral)_: Fair enough. Guess I'm rowing tonight by moonlight and bad guesses.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_3, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Ferryman Bryn** _(neutral)_: Not even a hairline crack in the blue glass! You've saved half a dozen night crossings—take this!
  - [quest complete]
- [else]
  - **Ferryman Bryn** _(neutral)_: No glint of blue glass yet? Look near the deep pool inside the Saltmere sea-cave.

**Scene `after`** (event: `pf_quest_run(:ER_C01_3, :after)`)

- **Ferryman Bryn** _(neutral)_: Bolt my lunch tin straight to the gunwale now. Let the gulls try lifting oak planks!

**Scene `found`** (event: `pf_quest_run(:ER_C01_3, :found)`)

- *Half-wedged in wet shingle beside the deep pool sits a stout brass ferry lantern with unbroken blue glass—Bryn's, no mistake.*
- [quest step: report]

#### Clay Underfoot (`ER_C01_4`)

*Chapter 1 · Potter Hesk, Windfall Row (map 521) · rank 1 · 1 points · unlock `badges >= 0`*

Show the potter a Lechonk.

**Quest log steps:** `ask`: Show the potter a Lechonk.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_4, :offer)`)

- **Potter Hesk** _(neutral)_: My clay pit's gone dry as chalk, and old Windfall potters swear a Lechonk can nose out fresh red seam straight through turf.
- **Potter Hesk** _(neutral)_: Caught a Lechonk along the Ferrymen's Mile willing to sniff round my yard?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Potter Hesk** _(neutral)_: Splendid! Bring a Lechonk right back here whenever you've got one ready.
  - > Not now.
    - **Potter Hesk** _(neutral)_: No hurry—bad clay makes crooked jugs, so I'd rather wait.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_4, :turnin)`)

- [if `party_has(:LECHONK)`]
  - **Potter Hesk** _(neutral)_: Look at that snout root straight into the turf—rich blue-red potter's clay two feet down! Take this for the finest nose on the Row!
  - [quest complete]
- [else]
  - **Potter Hesk** _(neutral)_: No Lechonk travelling with you yet? Try the tall grass down Ferrymen's Mile and we'll test my subsoil!

**Scene `after`** (event: `pf_quest_run(:ER_C01_4, :after)`)

- **Potter Hesk** _(neutral)_: Threw six pitchers off that new seam already. Even the Saltmere merchants stopped haggling to stare!

#### Stocking the Ferry (`ER_C01_5`)

*Chapter 1 · Ferry Medic, The Ferrymen's Mile (map 520) · rank 1 · 1 points · unlock `badges >= 0`*

Bring the ferry medic 3 Potions.

**Quest log steps:** `ask`: Bring the ferry medic 3 Potions.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_5, :offer)`)

- **Ferry Medic** _(neutral)_: Every rough crossing scrapes some poor traveller's Pokémon on the jetty shale, and I'm plumb out of 3 Potions with the ferry still tied up.
- **Ferry Medic** _(neutral)_: Could you fetch me 3 Potions from town before the evening tide rolls in?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Ferry Medic** _(neutral)_: Lifesaver! Three regular Potions—I'll keep the splint-box open right here.
  - > Not now.
    - **Ferry Medic** _(neutral)_: All right—fingers crossed the next crossing stays glassy smooth.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_5, :turnin)`)

- [if `item_qty(:POTION) >= 3`]
  - [hand over POTION]
  - **Ferry Medic** _(neutral)_: Three fresh Potions! That'll patch up a whole week's worth of bruised knees. Here's your fee!
  - [quest complete]
- [else]
  - **Ferry Medic** _(neutral)_: Still short those 3 Potions? Any Poké Mart counter stocks 'em by the crate.

**Scene `after`** (event: `pf_quest_run(:ER_C01_5, :after)`)

- **Ferry Medic** _(neutral)_: Not a single Pokémon limped off the gangplank all week. Best supply run I've ever called in.

#### Cliffside Chorus (`ER_C01_6`)

*Chapter 1 · Lacecliff Birdwatcher, Lacecliff Walk (map 527) · rank 1 · 1 points · unlock `badges >= 0`*

Show the birdwatcher a Kricketot.

**Quest log steps:** `ask`: Show the birdwatcher a Kricketot.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_6, :offer)`)

- **Lacecliff Birdwatcher** _(neutral)_: Every twilight on Lacecliff Walk I hear Kricketot tapping out a sweet wooden rhythm, yet the little devils freeze silent whenever I peer in.
- **Lacecliff Birdwatcher** _(neutral)_: Could you catch a Kricketot and let me admire one up close?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Lacecliff Birdwatcher** _(neutral)_: Delightful! I'll keep my notebook open on the cliff rail till you return.
  - > Not now.
    - **Lacecliff Birdwatcher** _(neutral)_: Ah, patience is half of field-watching anyway. Another twilight, perhaps.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_6, :turnin)`)

- [if `party_has(:KRICKETOT)`]
  - **Lacecliff Birdwatcher** _(neutral)_: Oh, it's barely the size of a teacup—and those little collars really chime like rosewood! Take this with my thanks!
  - [quest complete]
- [else]
  - **Lacecliff Birdwatcher** _(neutral)_: No Kricketot yet? Listen for a crisp wooden rattle in the tall grass along the cliffs.

**Scene `after`** (event: `pf_quest_run(:ER_C01_6, :after)`)

- **Lacecliff Birdwatcher** _(neutral)_: Noted down the whole cliffside evening chorus last night. Swear I recognized your Kricketot's tempo!

#### The Shepherd's Lunch (`ER_C01_7`)

*Chapter 1 · Marram Shepherd, Marram Down (map 528) · rank 1 · 1 points · unlock `badges >= 0`*

Take the shepherd's lunch to her brother on Windfall Row.

**Quest log steps:** `ask`: Take the shepherd's lunch to her brother on Windfall Row. · `report`: Tell Marram Shepherd it was delivered.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_7, :offer)`)

- **Marram Shepherd** _(neutral)_: My brother marched off to Windfall Row at dawn without his mutton pasty—by noon he'll be grumpy enough to chew wool.
- **Marram Shepherd** _(neutral)_: Could you run this lunch bundle over to him on Windfall Row?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Marram Shepherd** _(neutral)_: You're a treasure! Just listen for stomach-growling by the Windfall fences.
  - > Not now.
    - **Marram Shepherd** _(neutral)_: Fair enough—let him chew marram grass till supper, see if I care.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_7, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Marram Shepherd** _(neutral)_: Bet he grumbled through a mouthful instead of thanking you properly, didn't he? Here, take this from me!
  - [quest complete]
- [else]
  - **Marram Shepherd** _(neutral)_: Still carrying his pasty? He'll be sulking beside the fences on Windfall Row.

**Scene `after`** (event: `pf_quest_run(:ER_C01_7, :after)`)

- **Marram Shepherd** _(neutral)_: He actually packed his own lunch tin this morning. I checked the sky for falling stars.

**Scene `handoff`** (event: `pf_quest_run(:ER_C01_7, :handoff)`)

- **Shepherd's Brother** _(neutral)_: My pasty! Bless her—I was ten minutes from fighting a Mareep for clover. Tell her... tell her cheers!
- [quest step: report]

#### A Hook in the Cave (`ER_C01_8`)

*Chapter 1 · Fisher Tam, The Ferrymen's Mile (map 520) · rank 1 · 1 points · unlock `badges >= 0`*

Find Tam's lucky hook in the Saltmere sea-cave.

**Quest log steps:** `ask`: Find Tam's lucky hook in the Saltmere sea-cave. · `report`: Bring it back to Fisher Tam.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_8, :offer)`)

- **Fisher Tam** _(neutral)_: Snagged grandad's sixty-year whalebone hook inside Saltmere Tidal Sea-Cave 1F, and my old knees won't take wet slate.
- **Fisher Tam** _(neutral)_: Would you scout the cave's first floor and bring that old hook back to me?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Fisher Tam** _(neutral)_: Bless you! Check near the wet stones on the first floor of the Tidal Sea-Cave.
  - > Not now.
    - **Fisher Tam** _(neutral)_: No rush, young'un. Whalebone's lasted sixty years; it'll wait a spell longer.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_8, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Fisher Tam** _(neutral)_: Grandad's own whalebone! Not a chip off the barb! You've earned every silver piece in my tin—take it!
  - [quest complete]
- [else]
  - **Fisher Tam** _(neutral)_: No sign of grandad's hook? Search the first floor of the Saltmere Tidal Sea-Cave near the tide-edge.

**Scene `after`** (event: `pf_quest_run(:ER_C01_8, :after)`)

- **Fisher Tam** _(neutral)_: Hauled three fat bass before breakfast. Retired the whalebone hook to my hatband where caves can't touch it.

**Scene `found`** (event: `pf_quest_run(:ER_C01_8, :found)`)

- *Wedged tight in a chalk cleft above the tide-line gleams a hand-carved whalebone hook, smooth as ivory.*
- [quest step: report]

#### Poison in the Patch (`ER_C01_9`)

*Chapter 1 · Herb Gatherer, Marram Down (map 528) · rank 1 · 1 points · unlock `badges >= 0`*

Show the herb gatherer a Poison-type Pokémon.

**Quest log steps:** `ask`: Show the herb gatherer a Poison-type Pokémon.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_9, :offer)`)

- **Herb Gatherer** _(neutral)_: Something nasty's crept into my Marram Down herb beds, and half the leaves look identical to sweet sage till they blister your thumb.
- **Herb Gatherer** _(neutral)_: A Poison-type Pokémon could scent the foul stems in two seconds. Have you got one to show me?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Herb Gatherer** _(neutral)_: Oh, wonderful! Bring any Poison-type by whenever you've got one in your party.
  - > Not now.
    - **Herb Gatherer** _(neutral)_: I'll keep wearing thick leather gardening gloves till you swing back.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_9, :turnin)`)

- [if `party_has_type(:POISON)`]
  - **Herb Gatherer** _(neutral)_: Straight to the hidden nightshade shoots without hesitating! You just saved my whole tea harvest—here!
  - [quest complete]
- [else]
  - **Herb Gatherer** _(neutral)_: Haven't caught a Poison-type yet? Bring one along so we can weed out the blight!

**Scene `after`** (event: `pf_quest_run(:ER_C01_9, :after)`)

- **Herb Gatherer** _(neutral)_: Tied bright red twine around every bad patch. My customers can drink chamomile in peace again!

#### Ranger Supplies (`ER_C01_10`)

*Chapter 1 · Cliff Ranger, Lacecliff Walk (map 527) · rank 1 · 1 points · unlock `badges >= 0`*

Bring the cliff ranger 4 Great Balls.

**Quest log steps:** `ask`: Bring the cliff ranger 4 Great Balls.

**Reward:** $300, SUPERPOTION x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_10, :offer)`)

- **Cliff Ranger** _(neutral)_: Rough swells toss bruised sea-Pokémon onto Lacecliff ledges every storm, and plain Poké Balls snap open before I can haul 'em to the Center.
- **Cliff Ranger** _(neutral)_: Could you fetch me 4 Great Balls so I can lift 'em off the rocks safely?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Cliff Ranger** _(neutral)_: Solid work—four Great Balls will keep the whole cliff beat covered.
  - > Not now.
    - **Cliff Ranger** _(neutral)_: Understood. I'll make do with splints and climbing rope till then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_10, :turnin)`)

- [if `item_qty(:GREATBALL) >= 4`]
  - [hand over GREATBALL]
  - **Cliff Ranger** _(neutral)_: Four crisp Great Balls—that's four stranded Pokémon guaranteed a safe ride to Nurse Joy. Take this!
  - [quest complete]
- [else]
  - **Cliff Ranger** _(neutral)_: Still looking for those 4 Great Balls? Grab four at a Poké Mart when you're in town.

**Scene `after`** (event: `pf_quest_run(:ER_C01_10, :after)`)

- **Cliff Ranger** _(neutral)_: Lifted a battered Wingull off the lower ledge yesterday. Your Great Ball snapped shut clean on the first toss.

#### Who Haunts Old Town? (`ER_C01_11`)

*Chapter 2 · Old Town Ghost-Hunter, Saltmere - Old Town (map 147) · rank 1 · 1 points · unlock `badges >= 1`*

Show the ghost-hunter a Shuppet.

**Quest log steps:** `ask`: Show the ghost-hunter a Shuppet.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_11, :offer)`)

- **Old Town Ghost-Hunter** _(neutral)_: Spent three misty winters chasing Old Town's rattling shade. Folk swear it's a Shuppet, only I've never seen one up close!
- **Old Town Ghost-Hunter** _(neutral)_: Could you catch a Shuppet and show me its silhouette?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Old Town Ghost-Hunter** _(neutral)_: Aha! Show me a genuine Shuppet and we'll crack Old Town's spook wide open!
  - > Not now.
    - **Old Town Ghost-Hunter** _(neutral)_: Fair enough—the Old Town shutters will keep rattling a little longer.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_11, :turnin)`)

- [if `party_has(:SHUPPET)`]
  - **Old Town Ghost-Hunter** _(neutral)_: THAT'S the exact rag-doll outline I've glimpsed on the eaves! Mystery solved at last—take your finder's fee!
  - [quest complete]
- [else]
  - **Old Town Ghost-Hunter** _(neutral)_: No Shuppet in your party yet? Try poking around shadows once dusk settles.

**Scene `after`** (event: `pf_quest_run(:ER_C01_11, :after)`)

- **Old Town Ghost-Hunter** _(neutral)_: Turns out our Old Town haunt just likes stealing dried lavender off sills. Left it a sachet—quiet ever since!

#### Fresh from the Market (`ER_C01_12`)

*Chapter 1 · Market Fishmonger, Saltmere (map 140) · rank 1 · 1 points · unlock `badges >= 0`*

Take the fishmonger's order to the harbour cook.

**Quest log steps:** `ask`: Take the fishmonger's order to the harbour cook. · `report`: Tell Market Fishmonger it was delivered.

**Reward:** $300, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C01_12, :offer)`)

- **Market Fishmonger** _(neutral)_: The harbour cook ordered a crate of silver mackerel for the twilight stew, and my runner caught a sour stomach right before the bell.
- **Market Fishmonger** _(neutral)_: Reckon you could hustle this fish basket down to the cook on Saltmere's Harbour & Breakwater?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Market Fishmonger** _(neutral)_: Brilliant—keep it out of the sun and hand it straight to the cook on the breakwater!
  - > Not now.
    - **Market Fishmonger** _(neutral)_: Well, if the whole breakwater smells like boiled turnips tonight, don't blame me.

**Scene `turnin`** (event: `pf_quest_run(:ER_C01_12, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Market Fishmonger** _(neutral)_: Made it before the pot boiled dry? You've got quicker sea-legs than my whole crew—here!
  - [quest complete]
- [else]
  - **Market Fishmonger** _(neutral)_: Still lugging that mackerel crate? Hurry down to the Harbour & Breakwater before it loses its shine!

**Scene `after`** (event: `pf_quest_run(:ER_C01_12, :after)`)

- **Market Fishmonger** _(neutral)_: My runner's back on his feet, though the cook still asks when the fast Trainer's coming round.

**Scene `handoff`** (event: `pf_quest_run(:ER_C01_12, :handoff)`)

- **Harbour Cook** _(neutral)_: Fresh silver mackerel still smelling of cold tide! Tell that fishmonger I'll name tonight's chowder after him!
- [quest step: report]

#### Salt for the Ford (`ER_C02_1`)

*Chapter 2 · Salt-Rake Brida, The Grey Saltings (map 541) · rank 1 · 1 points · unlock `badges >= 1`*

Take Brida's salt sack to the dyers at the ford.

**Quest log steps:** `ask`: Take Brida's salt sack to the dyers at the ford. · `report`: Tell Salt-Rake Brida it was delivered.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_1, :offer)`)

- **Salt-Rake Brida** _(neutral)_: The dyers down at Dyers' Ford need a sack of coarse grey salt to lock their indigo vats, and my lower back's threatening mutiny.
- **Salt-Rake Brida** _(neutral)_: Mind hauling this salt sack south to Dye-Master Orlan at the Dyers' Ford?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Salt-Rake Brida** _(neutral)_: Cheers, traveller! Take it straight south to Dye-Master Orlan at the Ford.
  - > Not now.
    - **Salt-Rake Brida** _(neutral)_: No worries—my lumbago and I will stare at the sack a while longer.

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_1, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Salt-Rake Brida** _(neutral)_: Got it there dry as bone? They'll have the river running royal blue by dusk—here's your cut!
  - [quest complete]
- [else]
  - **Salt-Rake Brida** _(neutral)_: Still carrying that grey salt? Dye-Master Orlan is waiting down at the Dyers' Ford.

**Scene `after`** (event: `pf_quest_run(:ER_C02_1, :after)`)

- **Salt-Rake Brida** _(neutral)_: Orlan sent up a scarf dyed pure Saltings-blue. Almost too fine to wear out in the brine-mud.

**Scene `handoff`** (event: `pf_quest_run(:ER_C02_1, :handoff)`)

- **Dye-Master Orlan** _(neutral)_: Brida's coarse salt! Now this indigo bath will hold fast for twenty winters—tell her the first scarf's hers!
- [quest step: report]

#### The Lost Pickaxe (`ER_C02_2`)

*Chapter 2 · Thistledown Miner, Thistledown Lea (map 540) · rank 1 · 1 points · unlock `badges >= 1`*

Find the miner's pickaxe in the Brinecut Mine.

**Quest log steps:** `ask`: Find the miner's pickaxe in the Brinecut Mine. · `report`: Bring it back to Thistledown Miner.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_2, :offer)`)

- **Thistledown Miner** _(neutral)_: A swooping Zubat clipped my hat inside Brinecut Mine B1F and I bolted clean out without my favourite ash-handled pickaxe.
- **Thistledown Miner** _(neutral)_: It's got 'D.M.' burned into the haft. Think you could slip down to B1F and grab it?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Thistledown Miner** _(neutral)_: Much obliged! Check the lower floor of Brinecut Mine—B1F—and watch your scalp for bats.
  - > Not now.
    - **Thistledown Miner** _(neutral)_: Fair enough. Guess I'm chipping brine-veins with a butter knife till then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_2, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Thistledown Miner** _(neutral)_: Ha! Still sharp as the day I honed it! You saved my week's haul—take this for your trouble!
  - [quest complete]
- [else]
  - **Thistledown Miner** _(neutral)_: No pickaxe yet? It'll be lying down on Brinecut Mine's lower floor, B1F.

**Scene `after`** (event: `pf_quest_run(:ER_C02_2, :after)`)

- **Thistledown Miner** _(neutral)_: Bought a hooded brass mine-lamp before going back down. Zubat can squeak all they like now.

**Scene `found`** (event: `pf_quest_run(:ER_C02_2, :found)`)

- *Propped neatly against damp shale on the lower floor rests a balanced miner's pickaxe with 'D.M.' branded on the ash handle.*
- [quest step: report]

#### Moles in the Garden (`ER_C02_3`)

*Chapter 2 · Briarwick Gardener, Briarwick (map 120) · rank 1 · 1 points · unlock `badges >= 1`*

Show the gardener a Grass-type Pokémon.

**Quest log steps:** `ask`: Show the gardener a Grass-type Pokémon.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_3, :offer)`)

- **Briarwick Gardener** _(neutral)_: Something cheeky's digging neat little tunnels clean under my Briarwick parsnips and nibbling the sweet tips off every last row.
- **Briarwick Gardener** _(neutral)_: A Grass-type Pokémon could trace the burrow without wrecking my beds. Got one with you?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Briarwick Gardener** _(neutral)_: Oh, bless you! Bring a Grass-type back here and we'll peek under the soil gently.
  - > Not now.
    - **Briarwick Gardener** _(neutral)_: Alright—guess the mystery burrower eats free parsnips one more night.

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_3, :turnin)`)

- [if `party_has_type(:GRASS)`]
  - **Briarwick Gardener** _(neutral)_: Aha—a shy little Diglett brood! No harm done, we'll coax 'em out to the clover verge. Here's your reward!
  - [quest complete]
- [else]
  - **Briarwick Gardener** _(neutral)_: No Grass-type in your party yet? Swing by once you've got something with roots along!

**Scene `after`** (event: `pf_quest_run(:ER_C02_3, :after)`)

- **Briarwick Gardener** _(neutral)_: The Diglett settled happily by the stone wall and my parsnips grew fat as turnips!

#### Bandages and Potions (`ER_C02_4`)

*Chapter 2 · Ford Healer, The Dyers' Ford (map 552) · rank 1 · 1 points · unlock `badges >= 1`*

Bring the ford healer 3 Super Potions.

**Quest log steps:** `ask`: Bring the ford healer 3 Super Potions.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_4, :offer)`)

- **Ford Healer** _(neutral)_: Wet stone beside the Dyers' Ford vats is slicker than soap—some curious Pokémon tumbles in and bruises itself almost every afternoon.
- **Ford Healer** _(neutral)_: Could you bring me 3 Super Potions so my clinic shelf isn't bare?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Ford Healer** _(neutral)_: Appreciate it! Three Super Potions—I'll keep the dry towels stacked right here.
  - > Not now.
    - **Ford Healer** _(neutral)_: No rush, just step wide around the indigo troughs on your way past!

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_4, :turnin)`)

- [if `item_qty(:SUPERPOTION) >= 3`]
  - [hand over SUPERPOTION]
  - **Ford Healer** _(neutral)_: Three Super Potions—now even the clumsiest dye-vat diver gets patched up quick. Here's your pay!
  - [quest complete]
- [else]
  - **Ford Healer** _(neutral)_: Still short those 3 Super Potions? Check the Poké Mart counter next time you're near town.

**Scene `after`** (event: `pf_quest_run(:ER_C02_4, :after)`)

- **Ford Healer** _(neutral)_: Laid coarse reed mats round every vat rim. Not a single indigo-stained paw all week!

#### A Floating Flower (`ER_C02_5`)

*Chapter 2 · Thistledown Botanist, Thistledown Lea (map 540) · rank 1 · 1 points · unlock `badges >= 1`*

Show the botanist a Hoppip.

**Quest log steps:** `ask`: Show the botanist a Hoppip.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_5, :offer)`)

- **Thistledown Botanist** _(neutral)_: I'm sketching every flora species on Thistledown Lea for my field folio, except every wild Hoppip catches a breeze before I finish its ears!
- **Thistledown Botanist** _(neutral)_: Could you bring a trained Hoppip here so I can draw one that holds still for ten seconds?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Thistledown Botanist** _(neutral)_: Splendid! My charcoal sticks are sharpened and waiting right here on the Lea.
  - > Not now.
    - **Thistledown Botanist** _(neutral)_: Ah, back to chasing pink specks across the meadow with an easel, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_5, :turnin)`)

- [if `party_has(:HOPPIP)`]
  - **Thistledown Botanist** _(neutral)_: Steady—just like that—DONE! Finest leaf-curls in the whole folio! Take this for your patience!
  - [quest complete]
- [else]
  - **Thistledown Botanist** _(neutral)_: No Hoppip travelling with you yet? Watch the breezy grass—they love drifting over the Lea.

**Scene `after`** (event: `pf_quest_run(:ER_C02_5, :after)`)

- **Thistledown Botanist** _(neutral)_: Started a second folio of Elowen storm-clouds. Turns out clouds hold still even less than Hoppip.

#### Salt for Briarwick (`ER_C02_6`)

*Chapter 2 · Grey Saltings Trader, The Grey Saltings (map 541) · rank 1 · 1 points · unlock `badges >= 1`*

Take the trader's salt to the Briarwick weaver.

**Quest log steps:** `ask`: Take the trader's salt to the Briarwick weaver. · `report`: Tell Grey Saltings Trader it was delivered.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_6, :offer)`)

- **Grey Saltings Trader** _(neutral)_: The Briarwick Dyer ordered a cask of crystal salt for this week's mordant baths, and if I step off my Saltings stall the gulls rob me blind.
- **Grey Saltings Trader** _(neutral)_: Could you carry this salt cask up to Briarwick for me?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Grey Saltings Trader** _(neutral)_: Grand! Deliver it to the Briarwick Dyer up north and come right back for your silver.
  - > Not now.
    - **Grey Saltings Trader** _(neutral)_: Fair enough—hope their wool doesn't fade before another runner turns up.

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_6, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Grey Saltings Trader** _(neutral)_: They want double next month? Ha—music to my ledger! Take your well-earned cut!
  - [quest complete]
- [else]
  - **Grey Saltings Trader** _(neutral)_: Still hauling that salt cask? Head north to Briarwick and hand it to the Briarwick Dyer.

**Scene `after`** (event: `pf_quest_run(:ER_C02_6, :after)`)

- **Grey Saltings Trader** _(neutral)_: Already stacking twice as many barrels for Briarwick. Best errand runner on the marsh!

**Scene `handoff`** (event: `pf_quest_run(:ER_C02_6, :handoff)`)

- **Briarwick Dyer** _(neutral)_: Prime Grey Saltings crystal! Tell that trader we'll double our order next market day!
- [quest step: report]

#### The Lost Doll (`ER_C02_7`)

*Chapter 2 · Thistledown Child, Thistledown Lea (map 540) · rank 1 · 1 points · unlock `badges >= 1`*

Find the child's rag doll in the Brinecut Mine.

**Quest log steps:** `ask`: Find the child's rag doll in the Brinecut Mine. · `report`: Bring it back to Thistledown Child.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_7, :offer)`)

- **Thistledown Child** _(neutral)_: My big brother hid my stitched rag doll inside Brinecut Mine B1F just to tease me, and now the big dummy got spooked and forgot where!
- **Thistledown Child** _(neutral)_: She's wearing a faded red dress. Please, could you find her down in the mine?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Thistledown Child** _(neutral)_: Thank you so much! Look on the lower floor of Brinecut Mine—B1F—she's tiny!
  - > Not now.
    - **Thistledown Child** _(neutral)_: Oh... okay. I'll keep glaring at my brother till somebody helps.

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_7, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Thistledown Child** _(neutral)_: MILLIE! Not even a loose button! Wait till Mum hears you had to rescue her from B1F—here, take my lucky coins!
  - [quest complete]
- [else]
  - **Thistledown Child** _(neutral)_: Found my doll yet? Look down on Brinecut Mine B1F—she's in a little red dress.

**Scene `after`** (event: `pf_quest_run(:ER_C02_7, :after)`)

- **Thistledown Child** _(neutral)_: Brother had to wash dishes for a week AND apologize. Then he hid my left boot, so we're still negotiating.

**Scene `found`** (event: `pf_quest_run(:ER_C02_7, :found)`)

- *Tucked behind a rusted ore-cart wheel sits a stitched cloth doll in a faded red gingham dress, dusty but unharmed.*
- [quest step: report]

#### Bug Dye (`ER_C02_8`)

*Chapter 2 · Ford Dyer, The Dyers' Ford (map 552) · rank 1 · 1 points · unlock `badges >= 1`*

Show the dyer a Bug-type Pokémon.

**Quest log steps:** `ask`: Show the dyer a Bug-type Pokémon.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_8, :offer)`)

- **Ford Dyer** _(neutral)_: The truest crimson on the Dyers' Ford comes from a pinch of natural shimmer-dust brushed gently off a Bug-type Pokémon's scales.
- **Ford Dyer** _(neutral)_: Got a Bug-type in your party willing to spare a harmless dusting?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Ford Dyer** _(neutral)_: Lovely! Just a feather-light brush—bring any Bug-type right back here.
  - > Not now.
    - **Ford Dyer** _(neutral)_: No bother, my vat can simmer on madder-root till you're ready.

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_8, :turnin)`)

- [if `party_has_type(:BUG)`]
  - **Ford Dyer** _(neutral)_: Just a whisper off the wing—oh, LOOK at that garnet flash in the vat! Here's your reward!
  - [quest complete]
- [else]
  - **Ford Dyer** _(neutral)_: Haven't got a Bug-type along yet? Bring one by and we'll make the brightest scarlet in Elowen!

**Scene `after`** (event: `pf_quest_run(:ER_C02_8, :after)`)

- **Ford Dyer** _(neutral)_: Sold out of crimson scarves before noon! Folk are asking if I bottled summer sunrise.

#### Burns at the Salt Pans (`ER_C02_9`)

*Chapter 2 · Salt-Boiler, The Grey Saltings (map 541) · rank 1 · 1 points · unlock `badges >= 1`*

Bring the salt-boiler 4 Burn Heals.

**Quest log steps:** `ask`: Bring the salt-boiler 4 Burn Heals.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_9, :offer)`)

- **Salt-Boiler** _(neutral)_: Boiling brine-pans spit hot salt-scale all afternoon, and my haul-Pokémon keep scorching their pads stepping too close to the grates.
- **Salt-Boiler** _(neutral)_: Could you fetch me 4 Burn Heals so I can cool their paws right?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Salt-Boiler** _(neutral)_: Good on you! Four Burn Heals—I'll keep the brine fires banked low till you're back.
  - > Not now.
    - **Salt-Boiler** _(neutral)_: Alright—guess we're wrapping paws in cold kelp leaves till then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_9, :turnin)`)

- [if `item_qty(:BURNHEAL) >= 4`]
  - [hand over BURNHEAL]
  - **Salt-Boiler** _(neutral)_: Four Burn Heals—instant relief for the hardest-working crew on the Saltings! Take this!
  - [quest complete]
- [else]
  - **Salt-Boiler** _(neutral)_: Still missing those 4 Burn Heals? Any Poké Mart stocks 'em on the front shelf.

**Scene `after`** (event: `pf_quest_run(:ER_C02_9, :after)`)

- **Salt-Boiler** _(neutral)_: Welded splash-guards onto the pan rims too. Not one blistered paw since Tuesday.

#### A Pidove for the Loft (`ER_C02_10`)

*Chapter 2 · Briarwick Pigeon-Fancier, Briarwick (map 120) · rank 1 · 1 points · unlock `badges >= 1`*

Show the pigeon-fancier a Pidove.

**Quest log steps:** `ask`: Show the pigeon-fancier a Pidove.

**Reward:** $450, GREATBALL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C02_10, :offer)`)

- **Briarwick Pigeon-Fancier** _(neutral)_: I've bred Briarwick homing pigeons thirty years, yet I've never studied a real Trainer's Pidove up close. Folk swear they navigate through gales!
- **Briarwick Pigeon-Fancier** _(neutral)_: Could you bring a Pidove by my loft so I can admire its wing-trim?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Briarwick Pigeon-Fancier** _(neutral)_: Splendid! Show me a Pidove anytime—I'll put the kettle on.
  - > Not now.
    - **Briarwick Pigeon-Fancier** _(neutral)_: No hurry, traveller. Good birds are worth waiting for.

**Scene `turnin`** (event: `pf_quest_run(:ER_C02_10, :turnin)`)

- [if `party_has(:PIDOVE)`]
  - **Briarwick Pigeon-Fancier** _(neutral)_: Look at that slate-grey wing bar and proud breastbone—nature's finest courier! Here, with my compliments!
  - [quest complete]
- [else]
  - **Briarwick Pigeon-Fancier** _(neutral)_: No Pidove perched on your shoulder yet? Keep an eye on the hedgerows along Elowen's roads.

**Scene `after`** (event: `pf_quest_run(:ER_C02_10, :after)`)

- **Briarwick Pigeon-Fancier** _(neutral)_: Raised a Pidove pair of my own since then. They beat my old pigeons home from Saltmere by an hour!

#### The Lost Spindle (`ER_C03_1`)

*Chapter 3 · Spinner Ilse, Spinners' Rise (map 566) · rank 1 · 1 points · unlock `badges >= 2`*

Find Ilse's spindle at the Rehearsal.

**Quest log steps:** `ask`: Find Ilse's spindle at the Rehearsal. · `report`: Bring it back to Spinner Ilse.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_1, :offer)`)

- **Spinner Ilse** _(neutral)_: Slipped over to The Rehearsal to catch the travelling players and walked home without my ashwood drop-spindle—carved with tiny ivy leaves.
- **Spinner Ilse** _(neutral)_: Can't spin winter yarn without it. Could you check around The Rehearsal for me?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Spinner Ilse** _(neutral)_: Oh, bless you! Check under the benches and near the boards at The Rehearsal.
  - > Not now.
    - **Spinner Ilse** _(neutral)_: Well, my raw wool will just have to sit in a lump a while longer.

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_1, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Spinner Ilse** _(neutral)_: My ivy spindle! Still balanced true to the grain! Take this, and thank you kindly!
  - [quest complete]
- [else]
  - **Spinner Ilse** _(neutral)_: No carved spindle yet? Have a peek around the seating at The Rehearsal.

**Scene `after`** (event: `pf_quest_run(:ER_C03_1, :after)`)

- **Spinner Ilse** _(neutral)_: Staying clear of The Rehearsal from now on. Honestly, their third act dragged terribly anyway.

**Scene `found`** (event: `pf_quest_run(:ER_C03_1, :found)`)

- *Rolled beneath a rough-hewn rehearsal bench lies a smooth ashwood spindle etched with delicate ivy leaves.*
- [quest step: report]

#### Greening the Glade (`ER_C03_2`)

*Chapter 3 · Glade Keeper, Rimewood Glade (map 563) · rank 1 · 1 points · unlock `badges >= 2`*

Show the glade keeper a Grass-type Pokémon.

**Quest log steps:** `ask`: Show the glade keeper a Grass-type Pokémon.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_2, :offer)`)

- **Glade Keeper** _(neutral)_: An early Isenmar freeze scorched half the ferns in Rimewood Glade black. Old woodsmen swear a Grass-type's presence wakes frost-shocked roots.
- **Glade Keeper** _(neutral)_: Have you a Grass-type Pokémon who'd walk the moss-ring with me?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Glade Keeper** _(neutral)_: Thank you—bring any Grass-type here and we'll give this glade a fighting chance.
  - > Not now.
    - **Glade Keeper** _(neutral)_: The roots will sleep under rime a little longer, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_2, :turnin)`)

- [if `party_has_type(:GRASS)`]
  - **Glade Keeper** _(neutral)_: Look—fresh emerald shoots uncurling right behind its footprints! The glade remembers spring! Take this!
  - [quest complete]
- [else]
  - **Glade Keeper** _(neutral)_: No Grass-type with you yet? Come back when you've got one ready to wake the ferns!

**Scene `after`** (event: `pf_quest_run(:ER_C03_2, :after)`)

- **Glade Keeper** _(neutral)_: Half the moss-bank has turned green again. Winter doesn't always get the final word.

#### Frostbite (`ER_C03_3`)

*Chapter 3 · Wolfsrime Trapper, The Wolfsrime (map 579) · rank 1 · 1 points · unlock `badges >= 2`*

Bring the trapper 3 Ice Heals.

**Quest log steps:** `ask`: Bring the trapper 3 Ice Heals.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_3, :offer)`)

- **Wolfsrime Trapper** _(neutral)_: Wind off the Wolfsrime bites sharp enough to glaze a hound's whiskers solid in five minutes, and my pack's shivering through my last scarf.
- **Wolfsrime Trapper** _(neutral)_: Could you haul 3 Ice Heals out here before the frostbite sets deep?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Wolfsrime Trapper** _(neutral)_: Solid! Three Ice Heals—I'll keep the brazier fed till you swing back.
  - > Not now.
    - **Wolfsrime Trapper** _(neutral)_: Right, back to thawing ears over birch twigs.

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_3, :turnin)`)

- [if `item_qty(:ICEHEAL) >= 3`]
  - [hand over ICEHEAL]
  - **Wolfsrime Trapper** _(neutral)_: Three Ice Heals—felt the chill lift off my pack straight away! Here's your pay, earned honest!
  - [quest complete]
- [else]
  - **Wolfsrime Trapper** _(neutral)_: Still need those 3 Ice Heals? Any Poké Mart keeps 'em stacked beside the Antidotes.

**Scene `after`** (event: `pf_quest_run(:ER_C03_3, :after)`)

- **Wolfsrime Trapper** _(neutral)_: Stitched lined ear-flaps for the whole pack too. Frostbite hasn't touched us since.

#### Pointing North (`ER_C03_4`)

*Chapter 3 · Causeway Surveyor, Frostflat Causeway (map 560) · rank 1 · 1 points · unlock `badges >= 2`*

Show the surveyor a Nosepass.

**Quest log steps:** `ask`: Show the surveyor a Nosepass.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_4, :offer)`)

- **Causeway Surveyor** _(neutral)_: Dropped my brass transit compass on the Frostflat Causeway ice and snapped the pivot dead. Heard a Nosepass locks onto true north like iron!
- **Causeway Surveyor** _(neutral)_: Show me a Nosepass so I can sight my surveyor stakes straight?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Causeway Surveyor** _(neutral)_: Brilliant! Bring a Nosepass here and my stone-line won't drift into Isenmar by accident!
  - > Not now.
    - **Causeway Surveyor** _(neutral)_: Guess I'm eyeballing north by moss on freezing rocks, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_4, :turnin)`)

- [if `party_has(:NOSEPASS)`]
  - **Causeway Surveyor** _(neutral)_: Snapped due north without a hair's tremor! Best compass in Velmora—here's your surveyor's stipend!
  - [quest complete]
- [else]
  - **Causeway Surveyor** _(neutral)_: No Nosepass yet? Try scouting rocky ledges and caves—they hate drifting far from stone.

**Scene `after`** (event: `pf_quest_run(:ER_C03_4, :after)`)

- **Causeway Surveyor** _(neutral)_: Finished the causeway ledger right on grade. Named mile-marker seven Nosepass Crag in your honour!

#### Wool for the Spinners (`ER_C03_5`)

*Chapter 3 · Frostwick Pass Guide, Frostwick Pass (map 577) · rank 1 · 1 points · unlock `badges >= 2`*

Take the guide's wool bundle to the spinners on Spinners' Rise.

**Quest log steps:** `ask`: Take the guide's wool bundle to the spinners on Spinners' Rise. · `report`: Tell Frostwick Pass Guide it was delivered.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_5, :offer)`)

- **Frostwick Pass Guide** _(neutral)_: The spinners up on Spinners' Rise are waiting on raw border fleece before first blizzard, and the shepherds won't risk the icy pass.
- **Frostwick Pass Guide** _(neutral)_: You look sure-footed—could you haul this wool bale over to Spinners' Rise?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Frostwick Pass Guide** _(neutral)_: Grand! Deliver it to the Rise Spinner on Spinners' Rise and hurry back for your coin.
  - > Not now.
    - **Frostwick Pass Guide** _(neutral)_: Fair enough—bundle's heavy, I'll grant you that.

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_5, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Frostwick Pass Guide** _(neutral)_: Made it over the ice dry? You've got mountain-goat ankles! Here's your courier pay!
  - [quest complete]
- [else]
  - **Frostwick Pass Guide** _(neutral)_: Still lugging that border fleece? Take it over to the Rise Spinner on Spinners' Rise.

**Scene `after`** (event: `pf_quest_run(:ER_C03_5, :after)`)

- **Frostwick Pass Guide** _(neutral)_: The spinners knit me a scarf thick enough to stop sleet. Worth every cold mile.

**Scene `handoff`** (event: `pf_quest_run(:ER_C03_5, :handoff)`)

- **Rise Spinner** _(neutral)_: Thick border fleece at last! Now half the ridge won't freeze in December—tell the guide we owe him warm sleeves!
- [quest step: report]

#### The Lost Horn (`ER_C03_6`)

*Chapter 3 · Wolfsrime Hunter, The Wolfsrime (map 579) · rank 1 · 1 points · unlock `badges >= 2`*

Find the hunter's horn in Cocoonfall Hollow.

**Quest log steps:** `ask`: Find the hunter's horn in Cocoonfall Hollow. · `report`: Bring it back to Wolfsrime Hunter.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_6, :offer)`)

- **Wolfsrime Hunter** _(neutral)_: Slipped on wet silk inside Cocoonfall Hollow and dropped my father's battered brass hunting horn somewhere under the hanging husks.
- **Wolfsrime Hunter** _(neutral)_: Can't bear leaving his horn to rust in the dark. Could you look for it?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Wolfsrime Hunter** _(neutral)_: I owe you one—search around the cocoons inside Cocoonfall Hollow.
  - > Not now.
    - **Wolfsrime Hunter** _(neutral)_: Understood. I'll work up the nerve to climb back down myself later.

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_6, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Wolfsrime Hunter** _(neutral)_: Father's horn! Still rings clear as frosty air! Take this—means more than coin to me.
  - [quest complete]
- [else]
  - **Wolfsrime Hunter** _(neutral)_: No sign of my father's brass horn? Check among the silk clusters in Cocoonfall Hollow.

**Scene `after`** (event: `pf_quest_run(:ER_C03_6, :after)`)

- **Wolfsrime Hunter** _(neutral)_: Wound it once at sunrise from the ridge. Swear the whole Wolfsrime valley echoed back.

**Scene `found`** (event: `pf_quest_run(:ER_C03_6, :found)`)

- *Cradled between fallen silk cocoons rests a weathered brass hunting horn, verdigris green along the bell.*
- [quest step: report]

#### Reading the Future (`ER_C03_7`)

*Chapter 3 · Rimewood Fortune-Teller, The Rimewood (map 562) · rank 1 · 1 points · unlock `badges >= 2`*

Show the fortune-teller a Psychic-type Pokémon.

**Quest log steps:** `ask`: Show the fortune-teller a Psychic-type Pokémon.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_7, :offer)`)

- **Rimewood Fortune-Teller** _(neutral)_: Rimewood's cold mist has clouded my crystal globe milk-white—can't read a single omen past Tuesday without a Psychic-type's clarity.
- **Rimewood Fortune-Teller** _(neutral)_: Would you bring a Psychic-type Pokémon here to clear the glass?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Rimewood Fortune-Teller** _(neutral)_: The threads already shimmer! Bring a Psychic-type by whenever fate guides you back.
  - > Not now.
    - **Rimewood Fortune-Teller** _(neutral)_: Even fog has its season. Return when your aura feels sharp.

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_7, :turnin)`)

- [if `party_has_type(:PSYCHIC)`]
  - **Rimewood Fortune-Teller** _(neutral)_: Ah—the milkiness parts like frost! I see a long, bright road ahead of your boots... take this token!
  - [quest complete]
- [else]
  - **Rimewood Fortune-Teller** _(neutral)_: No Psychic-type walking beside you yet? Bring one by so we can pierce this haze!

**Scene `after`** (event: `pf_quest_run(:ER_C03_7, :after)`)

- **Rimewood Fortune-Teller** _(neutral)_: My crystal stays clear as winter ice now. Mostly shows you winning stubborn battles!

#### A Round Pokémon (`ER_C03_9`)

*Chapter 3 · Rimewood Child, Rimewood Path (map 578) · rank 1 · 1 points · unlock `badges >= 2`*

Show the child a Spheal.

**Quest log steps:** `ask`: Show the child a Spheal.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_9, :offer)`)

- **Rimewood Child** _(neutral)_: My best friend swears there's a real Pokémon called Spheal that's round as a cheese-wheel and rolls everywhere instead of walking. Sounds fake!
- **Rimewood Child** _(neutral)_: If they're real, could you bring a Spheal here so I can poke—uh, look at it?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Rimewood Child** _(neutral)_: Deal! If it actually rolls, I owe her a whole berry-tart!
  - > Not now.
    - **Rimewood Child** _(neutral)_: See? Bet they're totally made up anyway!

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_9, :turnin)`)

- [if `party_has(:SPHEAL)`]
  - **Rimewood Child** _(neutral)_: IT'S COMPLETELY ROUND! Like a chubby blue snowball with whiskers! Don't tell her I gasped—here, take this!
  - [quest complete]
- [else]
  - **Rimewood Child** _(neutral)_: Still no Spheal? My friend says they splash round icy water, if she's not fibbing.

**Scene `after`** (event: `pf_quest_run(:ER_C03_9, :after)`)

- **Rimewood Child** _(neutral)_: Admitted she was right and she did the smug 'told you' dance for five minutes straight. Worth it though.

#### Herbs for the Pass (`ER_C03_10`)

*Chapter 3 · Glade Herbalist, Rimewood Glade (map 563) · rank 1 · 1 points · unlock `badges >= 2`*

Take the herbalist's cold-herbs to the guide at Frostwick Pass.

**Quest log steps:** `ask`: Take the herbalist's cold-herbs to the guide at Frostwick Pass. · `report`: Tell Glade Herbalist it was delivered.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_10, :offer)`)

- **Glade Herbalist** _(neutral)_: Steeped a bundle of warming birch-bark and frost-mint for Pass Guide Edda up on Frostwick Pass—keeps frostbite off stranded travellers.
- **Glade Herbalist** _(neutral)_: My boots aren't cleated for pass-ice. Could you run these cold-herbs up to Edda?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Glade Herbalist** _(neutral)_: Bless you! Find Pass Guide Edda up on Frostwick Pass—she'll know the scent straight off.
  - > Not now.
    - **Glade Herbalist** _(neutral)_: I'll keep the bundle wrapped in oilcloth till another sturdy climber passes.

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_10, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Glade Herbalist** _(neutral)_: Edda got 'em dry and fragrant? Half my worry just melted off—here, take this!
  - [quest complete]
- [else]
  - **Glade Herbalist** _(neutral)_: Still holding those cold-herbs? Pass Guide Edda's watching the trail up at Frostwick Pass.

**Scene `after`** (event: `pf_quest_run(:ER_C03_10, :after)`)

- **Glade Herbalist** _(neutral)_: Word came down the pass that my birch-mint warmed three lost merchants out of a drift.

**Scene `handoff`** (event: `pf_quest_run(:ER_C03_10, :handoff)`)

- **Pass Guide Edda** _(neutral)_: Glade frost-mint! Smells strong enough to thaw stone—tell the herbalist she just saved three frozen toes!
- [quest step: report]

#### A Shell to Study (`ER_C05_2`)

*Chapter 5 · Copperdune Collector, Copperdune (map 610) · rank 1 · 1 points · unlock `badges >= 4`*

Show the collector a Shelmet.

**Quest log steps:** `ask`: Show the collector a Shelmet.

**Reward:** $900, EXPCANDYM x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C05_2, :offer)`)

- **Copperdune Collector** _(neutral)_: I catalogue spiral carapaces from Elowen to Ossaria, and Shelmet's visor-like helmet shell is the crown jewel missing from my sketchbook!
- **Copperdune Collector** _(neutral)_: Could you show me a Shelmet so I can measure those ridges?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Copperdune Collector** _(neutral)_: Magnificent! Bring a Shelmet right here—I won't even tap the shell, promise.
  - > Not now.
    - **Copperdune Collector** _(neutral)_: Back to sketching ordinary river-snails until you swing past, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C05_2, :turnin)`)

- [if `party_has(:SHELMET)`]
  - **Copperdune Collector** _(neutral)_: Look at that hinged visor—pure natural engineering! You've made my whole treatise—take this!
  - [quest complete]
- [else]
  - **Copperdune Collector** _(neutral)_: No Shelmet in your belt yet? Try damp hollows and marshy fringes—they love cool mud.

**Scene `after`** (event: `pf_quest_run(:ER_C05_2, :after)`)

- **Copperdune Collector** _(neutral)_: Sent my Shelmet shell monograph to the Athenaeum. Put your name right on the dedication page!

#### Mine Medicine (`ER_C05_6`)

*Chapter 5 · Copperdune Miner, Copperdune (map 610) · rank 1 · 1 points · unlock `badges >= 4`*

Bring the miner 3 Hyper Potions.

**Quest log steps:** `ask`: Bring the miner 3 Hyper Potions.

**Reward:** $900, EXPCANDYM x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C05_6, :offer)`)

- **Copperdune Miner** _(neutral)_: A loose copper drift came down hard in the Copperdune shafts this morning, and my partner's haul-Pokémon took the brunt shielding our timbers.
- **Copperdune Miner** _(neutral)_: Could you bring me 3 Hyper Potions so we can patch the brave lad up right?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Copperdune Miner** _(neutral)_: Appreciate it, friend! Three Hyper Potions—I'll stay right here keeping it off its legs.
  - > Not now.
    - **Copperdune Miner** _(neutral)_: No worries—we'll keep cold compresses on it till help comes.

**Scene `turnin`** (event: `pf_quest_run(:ER_C05_6, :turnin)`)

- [if `item_qty(:HYPERPOTION) >= 3`]
  - [hand over HYPERPOTION]
  - **Copperdune Miner** _(neutral)_: Three Hyper Potions—look at its eyes perk straight back up! Earned every coin of this!
  - [quest complete]
- [else]
  - **Copperdune Miner** _(neutral)_: Still hunting those 3 Hyper Potions? Grab three from any Poké Mart when you can.

**Scene `after`** (event: `pf_quest_run(:ER_C05_6, :after)`)

- **Copperdune Miner** _(neutral)_: Both my partner and their Pokémon are back swinging picks—and we double-braced that ceiling!

#### Salts for the Gate (`ER_C07_1`)

*Chapter 7 · Scaldwater Bath-Keeper, Scaldwater (map 650) · rank 1 · 1 points · unlock `badges >= 6`*

Take the bath-keeper's mineral salts to the Caldera Gate.

**Quest log steps:** `ask`: Take the bath-keeper's mineral salts to the Caldera Gate. · `report`: Tell Scaldwater Bath-Keeper it was delivered.

**Reward:** $1200, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C07_1, :offer)`)

- **Scaldwater Bath-Keeper** _(neutral)_: Twelve-hour shifts in iron boots at the Caldera Gate turn heels raw, so the guards ordered my Scaldwater mineral salts.
- **Scaldwater Bath-Keeper** _(neutral)_: Heading up to Cindervault? Could you deliver these mineral salts to the Caldera Gate Guard?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Scaldwater Bath-Keeper** _(neutral)_: Wonderful! Hand them to the Caldera Gate Guard up in Cindervault—they'll smell the sulphur!
  - > Not now.
    - **Scaldwater Bath-Keeper** _(neutral)_: Alright—those poor soldiers' boots will just have to squeak another day.

**Scene `turnin`** (event: `pf_quest_run(:ER_C07_1, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Scaldwater Bath-Keeper** _(neutral)_: Bet you heard him sigh all the way down the slope! Here's your courier coin!
  - [quest complete]
- [else]
  - **Scaldwater Bath-Keeper** _(neutral)_: Still carrying those mineral salts? Take 'em up to the Caldera Gate Guard in Cindervault.

**Scene `after`** (event: `pf_quest_run(:ER_C07_1, :after)`)

- **Scaldwater Bath-Keeper** _(neutral)_: Half the Caldera garrison placed standing monthly orders. Sore feet make loyal customers!

**Scene `handoff`** (event: `pf_quest_run(:ER_C07_1, :handoff)`)

- **Caldera Gate Guard** _(neutral)_: Scaldwater soak-salts! Sweet ember above, my arches are weeping joy—tell the bath-keeper I salute her!
- [quest step: report]

#### A Living Furnace (`ER_C08_4`)

*Chapter 8 · Ore-Bridge Engineer, The Ironway Ore-Bridge (map 635) · rank 1 · 1 points · unlock `badges >= 7`*

Show the engineer a Turtonator.

**Quest log steps:** `ask`: Show the engineer a Turtonator.

**Reward:** $1350, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C08_4, :offer)`)

- **Ore-Bridge Engineer** _(neutral)_: Crosswinds on the Ore-Bridge snuff my rivet brazier every five seconds. Heard a Turtonator's shell burns hotter than coal!
- **Ore-Bridge Engineer** _(neutral)_: Could you bring a Turtonator here so I can gauge its radiant heat?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Ore-Bridge Engineer** _(neutral)_: Brilliant! Bring a Turtonator by—don't worry, I'll keep my wrench off its trigger-spikes!
  - > Not now.
    - **Ore-Bridge Engineer** _(neutral)_: Back to shielding charcoal coals with my coat-tails, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C08_4, :turnin)`)

- [if `party_has(:TURTONATOR)`]
  - **Ore-Bridge Engineer** _(neutral)_: WHOA—even from six feet back those rivets glow cherry-red! Pure engineering bliss—take this!
  - [quest complete]
- [else]
  - **Ore-Bridge Engineer** _(neutral)_: No Turtonator in your belt yet? Try volcanic slopes—they bask right in the cinder-drafts.

**Scene `after`** (event: `pf_quest_run(:ER_C08_4, :after)`)

- **Ore-Bridge Engineer** _(neutral)_: Every girder on the Ore-Bridge rang tight on inspection. Built a wind-hood modeled right off that shell!

#### Sparring Partner (`ER_C09_1`)

*Chapter 9 · Heartgarden Trainer, The Heartgarden (map 294) · rank 1 · 1 points · unlock `badges >= 8`*

Show the Trainer a Fighting-type Pokémon.

**Quest log steps:** `ask`: Show the Trainer a Fighting-type Pokémon.

**Reward:** $1500, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C09_1, :offer)`)

- **Heartgarden Trainer** _(neutral)_: Drilled katas in the Heartgarden all autumn, yet manuals can't teach balance like watching a real Fighting-type pivot.
- **Heartgarden Trainer** _(neutral)_: Have you a Fighting-type Pokémon willing to run one crisp kata with me?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Heartgarden Trainer** _(neutral)_: Awesome! Bring any Fighting-type back here—no bruises, strictly footwork!
  - > Not now.
    - **Heartgarden Trainer** _(neutral)_: Fair enough—I'll keep shadow-boxing the rose trellises till you swing back.

**Scene `turnin`** (event: `pf_quest_run(:ER_C09_1, :turnin)`)

- [if `party_has_type(:FIGHTING)`]
  - **Heartgarden Trainer** _(neutral)_: That pivot—not a wasted inch from heel to knuckle! Just broke through a six-month plateau—take this!
  - [quest complete]
- [else]
  - **Heartgarden Trainer** _(neutral)_: No Fighting-type travelling with you yet? Bring one by so I can study a proper stance!

**Scene `after`** (event: `pf_quest_run(:ER_C09_1, :after)`)

- **Heartgarden Trainer** _(neutral)_: Drilled that exact stance till dusk. My own Pokémon looked confused, then started copying me!

#### The Sleeping Court (`ER_C09_2`)

*Chapter 9 · Briar Hall Night-Clerk, Briar Hall - Upper Court (map 285) · rank 1 · 1 points · unlock `badges >= 8`*

Bring the night-clerk 2 Awakenings.

**Quest log steps:** `ask`: Bring the night-clerk 2 Awakenings.

**Reward:** $1500, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C09_2, :offer)`)

- **Briar Hall Night-Clerk** _(neutral)_: Night hearings at Briar Hall stretch past three in the morning, and half the council's attendant Pokémon are snoring louder than the petitioners.
- **Briar Hall Night-Clerk** _(neutral)_: Could you slip me 2 Awakenings before the magistrate bangs his gavel in fury?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Briar Hall Night-Clerk** _(neutral)_: Discreet and swift—two Awakenings, right back here before the next recess!
  - > Not now.
    - **Briar Hall Night-Clerk** _(neutral)_: Then I shall brace myself for another round of rhythmic court-floor snoring.

**Scene `turnin`** (event: `pf_quest_run(:ER_C09_2, :turnin)`)

- [if `item_qty(:AWAKENING) >= 2`]
  - [hand over AWAKENING]
  - **Briar Hall Night-Clerk** _(neutral)_: Two Awakenings! Crisp eyes on the bench at last—accept this clerk's gratuity!
  - [quest complete]
- [else]
  - **Briar Hall Night-Clerk** _(neutral)_: Still need those 2 Awakenings? Any Poké Mart carries 'em right by the status tonics.

**Scene `after`** (event: `pf_quest_run(:ER_C09_2, :after)`)

- **Briar Hall Night-Clerk** _(neutral)_: Not a single snore through last night's four-hour tariff debate. Truly a golden age for Briar Hall.

#### Hot Work (`ER_C12_4`)

*Chapter 12 · Verdigris Smelter, Verdigris (map 750) · rank 1 · 1 points · unlock `badges >= 11`*

Bring the smelter 2 Burn Heals.

**Quest log steps:** `ask`: Bring the smelter 2 Burn Heals.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_4, :offer)`)

- **Verdigris Smelter** _(neutral)_: Verdigris copper smelters run fierce enough to blister thick leather, and my haul-Pokémon keep catching stray furnace sparks on their flanks.
- **Verdigris Smelter** _(neutral)_: Could you fetch me 2 Burn Heals before the afternoon pour starts?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Verdigris Smelter** _(neutral)_: Solid! Two Burn Heals—I'll keep the slag-taps closed right here.
  - > Not now.
    - **Verdigris Smelter** _(neutral)_: Alright, guess we're dousing sparks with wet burlap till then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_4, :turnin)`)

- [if `item_qty(:BURNHEAL) >= 2`]
  - [hand over BURNHEAL]
  - **Verdigris Smelter** _(neutral)_: Two Burn Heals—instant cool relief for my forge crew! Here's your coin, earned fair!
  - [quest complete]
- [else]
  - **Verdigris Smelter** _(neutral)_: Still looking for those 2 Burn Heals? Grab two at any Poké Mart when you're in town.

**Scene `after`** (event: `pf_quest_run(:ER_C12_4, :after)`)

- **Verdigris Smelter** _(neutral)_: Bolted a hinged copper splash-shield in front of the crucible too. Zero scorches since!

#### Bait for the Wood (`ER_C12_6`)

*Chapter 12 · Glassmere Fisher, Glassmere (map 753) · rank 1 · 1 points · unlock `badges >= 11`*

Take the fisher's bait to the Looking-Glass Wood.

**Quest log steps:** `ask`: Take the fisher's bait to the Looking-Glass Wood. · `report`: Tell Glassmere Fisher it was delivered.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_6, :offer)`)

- **Glassmere Fisher** _(neutral)_: Packed a tin of salted pond-grubs for my angling pal over in The Looking-Glass Wood—the mirror-pool trout won't touch plain bread.
- **Glassmere Fisher** _(neutral)_: Heading past Glassmere? Could you drop this bait tin off with the Mirror Pond Angler?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Glassmere Fisher** _(neutral)_: Cheers, traveller! Hand it to the Mirror Pond Angler in The Looking-Glass Wood—lid's shut tight!
  - > Not now.
    - **Glassmere Fisher** _(neutral)_: No worries—the grubs won't go stale in salt till you're ready.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_6, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Glassmere Fisher** _(neutral)_: Delivered without tipping the lid? That's worth silver on any pier—here you go!
  - [quest complete]
- [else]
  - **Glassmere Fisher** _(neutral)_: Still carrying that bait tin? Find the Mirror Pond Angler over in The Looking-Glass Wood.

**Scene `after`** (event: `pf_quest_run(:ER_C12_6, :after)`)

- **Glassmere Fisher** _(neutral)_: She hauled a silver carp long as her arm out of the mirror pond and brought me two fillets!

**Scene `handoff`** (event: `pf_quest_run(:ER_C12_6, :handoff)`)

- **Mirror Pond Angler** _(neutral)_: Salted Glassmere pond-grubs! Now those crafty mirror-trout are mine—tell him half the fry-pan's his!
- [quest step: report]

#### The Lost Map (`ER_C12_7`)

*Chapter 12 · Looking-Glass Wood Ranger, The Looking-Glass Wood (map 752) · rank 1 · 1 points · unlock `badges >= 11`*

Find the ranger's map at the Antumbra Threshold.

**Quest log steps:** `ask`: Find the ranger's map at the Antumbra Threshold. · `report`: Bring it back to Looking-Glass Wood Ranger.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_7, :offer)`)

- **Looking-Glass Wood Ranger** _(neutral)_: A gust at Antumbra Threshold ripped my Looking-Glass Wood trail map straight out of my pack—without it, pilgrims walk in circles!
- **Looking-Glass Wood Ranger** _(neutral)_: Could you search Antumbra Threshold and bring my survey map back?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Looking-Glass Wood Ranger** _(neutral)_: Appreciate it! Look around Antumbra Threshold—rolled linen paper marked with blue ink.
  - > Not now.
    - **Looking-Glass Wood Ranger** _(neutral)_: Then I'll stay posted at the treeline shouting directions till my voice gives out.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_7, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Looking-Glass Wood Ranger** _(neutral)_: Every landmark still readable! Now nobody loses half a day chasing their own reflection—take this!
  - [quest complete]
- [else]
  - **Looking-Glass Wood Ranger** _(neutral)_: No rolled trail map yet? Check around the stones over at Antumbra Threshold.

**Scene `after`** (event: `pf_quest_run(:ER_C12_7, :after)`)

- **Looking-Glass Wood Ranger** _(neutral)_: Copied three spare maps onto oiled canvas. Zero lost pilgrims in the wood all week!

**Scene `found`** (event: `pf_quest_run(:ER_C12_7, :found)`)

- *Pinned against a mossy boundary stone flutters a linen trail map of The Looking-Glass Wood, inked in crisp cobalt.*
- [quest step: report]

#### Frozen Lines (`ER_C12_9`)

*Chapter 12 · Wired Wood Lineman, The Wired Wood (map 741) · rank 1 · 1 points · unlock `badges >= 11`*

Bring the lineman 3 Ice Heals.

**Quest log steps:** `ask`: Bring the lineman 3 Ice Heals.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_9, :offer)`)

- **Wired Wood Lineman** _(neutral)_: Rime-squalls in The Wired Wood glaze our copper lines solid—every time my crew climbs up, their Pokémon freeze stiff!
- **Wired Wood Lineman** _(neutral)_: Could you haul 3 Ice Heals out here so I can keep my linemen moving?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Wired Wood Lineman** _(neutral)_: Lifesaver! Three Ice Heals—I'll stay grounded by the junction box till you're back.
  - > Not now.
    - **Wired Wood Lineman** _(neutral)_: Right—guess we're waiting for noon sun to melt thirty feet of copper cable.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_9, :turnin)`)

- [if `item_qty(:ICEHEAL) >= 3`]
  - [hand over ICEHEAL]
  - **Wired Wood Lineman** _(neutral)_: Three Ice Heals! That's the frost off our crew AND the power back on the poles—take your pay!
  - [quest complete]
- [else]
  - **Wired Wood Lineman** _(neutral)_: Still hunting those 3 Ice Heals? Pick up three at any Poké Mart when you stop in town.

**Scene `after`** (event: `pf_quest_run(:ER_C12_9, :after)`)

- **Wired Wood Lineman** _(neutral)_: Cleared every frosted insulator before dusk. Zenith grid didn't even register a blink!

#### The Dung-Roller (`ER_C12_10`)

*Chapter 12 · Wired Wood Naturalist, The Wired Wood (map 741) · rank 1 · 1 points · unlock `badges >= 11`*

Show the naturalist a Rabsca.

**Quest log steps:** `ask`: Show the naturalist a Rabsca.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_10, :offer)`)

- **Wired Wood Naturalist** _(neutral)_: Desert naturalists swear Rabsca floats its mud-sphere with pure psychic lift instead of rolling it. I've waited years to see it!
- **Wired Wood Naturalist** _(neutral)_: Could you show me a Rabsca right here in the Wired Wood?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Wired Wood Naturalist** _(neutral)_: Extraordinary! Bring a Rabsca by anytime—my field notebook is wide open!
  - > Not now.
    - **Wired Wood Naturalist** _(neutral)_: Wonder takes patience. I'll be cataloguing moss-spores right here until then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_10, :turnin)`)

- [if `party_has(:RABSCA)`]
  - **Wired Wood Naturalist** _(neutral)_: IT'S HOVERING HALF A FOOT CLEAR OF ITS CLAWS! Pure psychic suspension—here's your well-earned grant!
  - [quest complete]
- [else]
  - **Wired Wood Naturalist** _(neutral)_: No Rabsca yet? Rumour says a patient Rellor on a long trek grows into one.

**Scene `after`** (event: `pf_quest_run(:ER_C12_10, :after)`)

- **Wired Wood Naturalist** _(neutral)_: Drafting my book on Velmoran insect psychics. Your Rabsca opens Chapter One!

#### Glass Cuts (`ER_C12_14`)

*Chapter 12 · Glassmere Healer, Glassmere (map 753) · rank 1 · 1 points · unlock `badges >= 11`*

Bring the healer 2 Super Potions.

**Quest log steps:** `ask`: Bring the healer 2 Super Potions.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_14, :offer)`)

- **Glassmere Healer** _(neutral)_: Wave-tumbled mirror shards wash right up onto Glassmere's shallows, slicing paws before wild Pokémon or travellers even see the glint.
- **Glassmere Healer** _(neutral)_: Could you bring me 2 Super Potions to keep my shore-clinic stocked?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Glassmere Healer** _(neutral)_: Thank you kindly! Two Super Potions—I'll keep clean bandages rolled right here.
  - > Not now.
    - **Glassmere Healer** _(neutral)_: Watch your own boot soles down by the mere's edge, then!

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_14, :turnin)`)

- [if `item_qty(:SUPERPOTION) >= 2`]
  - [hand over SUPERPOTION]
  - **Glassmere Healer** _(neutral)_: Two Super Potions—closes clean glass nicks in a heartbeat! Take this with my thanks!
  - [quest complete]
- [else]
  - **Glassmere Healer** _(neutral)_: Still short those 2 Super Potions? Grab two at any Poké Mart when you stop in.

**Scene `after`** (event: `pf_quest_run(:ER_C12_14, :after)`)

- **Glassmere Healer** _(neutral)_: Organized a shore-sweep with heavy rakes too. Hauled out three buckets of glass shards!

#### A Punchy Pokémon (`ER_C12_15`)

*Chapter 12 · Verdigris Coach, Verdigris (map 750) · rank 1 · 1 points · unlock `badges >= 11`*

Show the coach a Pawmot.

**Quest log steps:** `ask`: Show the coach a Pawmot.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_15, :offer)`)

- **Verdigris Coach** _(neutral)_: Every Verdigris ring trainer talks about Pawmot—the fighter that sparks a fainted teammate straight back upright with one electric palm strike!
- **Verdigris Coach** _(neutral)_: Could you show me a Pawmot so I can study those lightning-charged pads?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Verdigris Coach** _(neutral)_: Fired up already! Bring a Pawmot right back here whenever you've got one!
  - > Not now.
    - **Verdigris Coach** _(neutral)_: No rush—I'll keep hitting the heavy sandbag till you swing by.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_15, :turnin)`)

- [if `party_has(:PAWMOT)`]
  - **Verdigris Coach** _(neutral)_: Look at the static snap between those knuckles—pure heart and voltage! Take your sparring purse!
  - [quest complete]
- [else]
  - **Verdigris Coach** _(neutral)_: No Pawmot yet? Rumour says a Pawmo needs a good long walk beside its Trainer to bloom.

**Scene `after`** (event: `pf_quest_run(:ER_C12_15, :after)`)

- **Verdigris Coach** _(neutral)_: Raised a Pawmot of my own after meeting yours. Half my gym recruits train twice as hard now!

#### Shadows in the Wood (`ER_C12_18`)

*Chapter 12 · Looking-Glass Wood Hermit, The Looking-Glass Wood (map 752) · rank 1 · 1 points · unlock `badges >= 11`*

Show the hermit a Dark-type Pokémon.

**Quest log steps:** `ask`: Show the hermit a Dark-type Pokémon.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_18, :offer)`)

- **Looking-Glass Wood Hermit** _(neutral)_: Something sly keeps rearranging my tea tins and mimicking bird-calls from the dark pines of Looking-Glass Wood—slips clean past lantern light.
- **Looking-Glass Wood Hermit** _(neutral)_: A Dark-type Pokémon sees straight through shadow-tricks. Have you got one?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Looking-Glass Wood Hermit** _(neutral)_: Clever eye! Bring any Dark-type here and we'll unmask my cheeky neighbour.
  - > Not now.
    - **Looking-Glass Wood Hermit** _(neutral)_: Well, at least whoever's out there leaves my kettle uncracked.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_18, :turnin)`)

- [if `party_has_type(:DARK)`]
  - **Looking-Glass Wood Hermit** _(neutral)_: Ha—your Dark-type stared right into the bush and out tumbled a grinning Zorua! Mystery solved—take this!
  - [quest complete]
- [else]
  - **Looking-Glass Wood Hermit** _(neutral)_: No Dark-type walking with you yet? Bring one by so we can peek behind these pine shadows!

**Scene `after`** (event: `pf_quest_run(:ER_C12_18, :after)`)

- **Looking-Glass Wood Hermit** _(neutral)_: Started leaving two Pecha Berries on my porch stump every dusk. The Zorua leaves me shiny pebbles in trade.

#### A Straight Runner (`ER_C15_2`)

*Chapter 15 · Slag Mesa Prospector, The Slag Mesa (map 801) · rank 1 · 1 points · unlock `badges >= 14`*

Show the prospector a Linoone.

**Quest log steps:** `ask`: Show the prospector a Linoone.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_2, :offer)`)

- **Slag Mesa Prospector** _(neutral)_: Need a runner to carry claim-slips across the Slag Mesa before rivals jump my stake—folk swear Linoone bolt straight as arrows!
- **Slag Mesa Prospector** _(neutral)_: Could you show me a Linoone so I can see that straight-line sprint?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Slag Mesa Prospector** _(neutral)_: Right on! Bring a Linoone up to the Slag Mesa whenever you've got one ready.
  - > Not now.
    - **Slag Mesa Prospector** _(neutral)_: Back to jogging across hot cinders in hobnail boots myself, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_2, :turnin)`)

- [if `party_has(:LINOONE)`]
  - **Slag Mesa Prospector** _(neutral)_: Zero drift, pure arrow-straight sprint—just hope my claim-office has a padded wall! Take this!
  - [quest complete]
- [else]
  - **Slag Mesa Prospector** _(neutral)_: No Linoone yet? Keep an eye on open brush and roadside grass—they flash past in a streak!

**Scene `after`** (event: `pf_quest_run(:ER_C15_2, :after)`)

- **Slag Mesa Prospector** _(neutral)_: Partnered with a Linoone last week. Cuts my assay run across the mesa from an hour down to six minutes!

#### The Lost Bell (`ER_C15_4`)

*Chapter 15 · Slag Mesa Hermit, The Slag Mesa (map 801) · rank 1 · 1 points · unlock `badges >= 14`*

Find the hermit's bell in the Hush.

**Quest log steps:** `ask`: Find the hermit's bell in the Hush. · `report`: Bring it back to Slag Mesa Hermit.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_4, :offer)`)

- **Slag Mesa Hermit** _(neutral)_: Walked too deep into The Hush at dawn and dropped my brass prayer-bell—where sound dies, you can't even hear metal strike stone.
- **Slag Mesa Hermit** _(neutral)_: Could you brave The Hush and bring my quiet prayer-bell back?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Slag Mesa Hermit** _(neutral)_: Walk gently inside The Hush... look for a palm-sized brass bell with a worn cedar grip.
  - > Not now.
    - **Slag Mesa Hermit** _(neutral)_: Silence keeps safe what it swallows. Return whenever you're steady.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_4, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Slag Mesa Hermit** _(neutral)_: Hear that single clear chime? Even The Hush couldn't mute it forever—accept this token with thanks.
  - [quest complete]
- [else]
  - **Slag Mesa Hermit** _(neutral)_: No tiny brass bell yet? Search quietly inside The Hush.

**Scene `after`** (event: `pf_quest_run(:ER_C15_4, :after)`)

- **Slag Mesa Hermit** _(neutral)_: Ring three soft notes across the Slag Mesa every sunrise. Keeps the heart steady.

**Scene `found`** (event: `pf_quest_run(:ER_C15_4, :found)`)

- *Lying mute amid the breathless stillness of The Hush rests a small brass prayer-bell; only as your fingers lift it does a faint, pure note wake.*
- [quest step: report]

#### A Young Dragon (`ER_C15_7`)

*Chapter 15 · Slag Mesa Duelist, The Slag Mesa (map 801) · rank 1 · 1 points · unlock `badges >= 14`*

Show the duelist a Jangmo-o.

**Quest log steps:** `ask`: Show the duelist a Jangmo-o.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_7, :offer)`)

- **Slag Mesa Duelist** _(neutral)_: Word on the Slag Mesa says Jangmo-o train by bashing their forehead scales like temple gongs—gotta see that grit myself!
- **Slag Mesa Duelist** _(neutral)_: Could you bring a Jangmo-o here so I can hear that battle-clack?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Slag Mesa Duelist** _(neutral)_: Now we're talking! Bring a Jangmo-o back to the mesa anytime!
  - > Not now.
    - **Slag Mesa Duelist** _(neutral)_: Alright—I'll keep sharpening my stance against the mesa wind till then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_7, :turnin)`)

- [if `party_has(:JANGMOO)`]
  - **Slag Mesa Duelist** _(neutral)_: CLANG—rings loud as forged bronze, and look at that fearless glare! Respect! Take this purse!
  - [quest complete]
- [else]
  - **Slag Mesa Duelist** _(neutral)_: No Jangmo-o yet? Hunt high crags and rocky slopes—fighters like that love steep ground.

**Scene `after`** (event: `pf_quest_run(:ER_C15_7, :after)`)

- **Slag Mesa Duelist** _(neutral)_: Tried banging my own forehead against a basalt block for spirit. Bad idea—sticking to sparring gloves.

#### The Lost Axe (`ER_C17_2`)

*Chapter 17 · Gloamwood Woodcutter, The Gloamwood Verge (map 841) · rank 1 · 1 points · unlock `badges >= 16`*

Find the woodcutter's axe in the Great Tree Roots.

**Quest log steps:** `ask`: Find the woodcutter's axe in the Great Tree Roots. · `report`: Bring it back to Gloamwood Woodcutter.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_2, :offer)`)

- **Gloamwood Woodcutter** _(neutral)_: Was clearing deadfall near the Great Tree Roots when a tangle snapped my grip and swallowed my grandfather's bearded felling axe whole.
- **Gloamwood Woodcutter** _(neutral)_: My arms owe everything to that blade. Could you check the Great Tree Roots for it?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gloamwood Woodcutter** _(neutral)_: Much obliged! Search between the gnarled trunks down in the Great Tree Roots.
  - > Not now.
    - **Gloamwood Woodcutter** _(neutral)_: Fair enough—the roots down there give me the shivers too.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_2, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Gloamwood Woodcutter** _(neutral)_: Grandad's axe—not even a spot of rust on the cheek! Take this silver with my deep thanks!
  - [quest complete]
- [else]
  - **Gloamwood Woodcutter** _(neutral)_: No old felling axe yet? Check between the mossy arches inside the Great Tree Roots.

**Scene `after`** (event: `pf_quest_run(:ER_C17_2, :after)`)

- **Gloamwood Woodcutter** _(neutral)_: Sticking strictly to windfall branches out on the Verge now. Feels wrong swinging steel near the Great Tree.

**Scene `found`** (event: `pf_quest_run(:ER_C17_2, :found)`)

- *Wedged tight in the fork of two ancient pale roots rests a bearded woodcutter's axe, its steel edge still keen.*
- [quest step: report]

#### One Last Word (`ER_C17_3`)

*Chapter 17 · Gloamwood Mourner, The Gloamwood Verge (map 841) · rank 1 · 1 points · unlock `badges >= 16`*

Show the mourner a Ghost-type Pokémon.

**Quest log steps:** `ask`: Show the mourner a Ghost-type Pokémon.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_3, :offer)`)

- **Gloamwood Mourner** _(neutral)_: Lost my sister to frost last winter before I could say I forgave her. Gloamwood lore says a Ghost-type bridges one quiet breath.
- **Gloamwood Mourner** _(neutral)_: If you carry a Ghost-type Pokémon, would you let me stand beside it a moment?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gloamwood Mourner** _(neutral)_: Kind heart... bring any Ghost-type back to the Verge whenever you're able.
  - > Not now.
    - **Gloamwood Mourner** _(neutral)_: No need to hurry grief. I'll be watching the lantern-moths right here.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_3, :turnin)`)

- [if `party_has_type(:GHOST)`]
  - **Gloamwood Mourner** _(neutral)_: I felt her laugh—just a warm brush against my sleeve, like summer dusk... thank you. Please take this.
  - [quest complete]
- [else]
  - **Gloamwood Mourner** _(neutral)_: No Ghost-type travelling with you yet? Come back when you've one willing to share a quiet minute.

**Scene `after`** (event: `pf_quest_run(:ER_C17_3, :after)`)

- **Gloamwood Mourner** _(neutral)_: Slept through the whole dark without waking once. Carrying less weight on the Verge now.

#### A Strong Arm (`ER_C17_5`)

*Chapter 17 · Blindwater Boatwright, The Blindwater (map 840) · rank 1 · 1 points · unlock `badges >= 16`*

Show the ferryman a Machoke.

**Quest log steps:** `ask`: Show the ferryman a Machoke.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_5, :offer)`)

- **Blindwater Boatwright** _(neutral)_: Planed twin ashwood oars for the Blindwater barge, and human wrists can't test their flex under real current—Machoke can!
- **Blindwater Boatwright** _(neutral)_: Could you show me a Machoke so we can test my oars' pull?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Blindwater Boatwright** _(neutral)_: Grand! Bring a Machoke down to the Blindwater slips—let's see if my joinery holds!
  - > Not now.
    - **Blindwater Boatwright** _(neutral)_: My ashwood sweeps will dry on the trestles till you swing by.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_5, :turnin)`)

- [if `party_has(:MACHOKE)`]
  - **Blindwater Boatwright** _(neutral)_: Bent both ash oars two inches without a single creak—certified Blindwater-proof! Take your test fee!
  - [quest complete]
- [else]
  - **Blindwater Boatwright** _(neutral)_: No Machoke yet? Search steep mountain caves and stony passes—they train where rock is hardest.

**Scene `after`** (event: `pf_quest_run(:ER_C17_5, :after)`)

- **Blindwater Boatwright** _(neutral)_: Recruited a Machoke onto the barge crew myself. Cuts our dark-water crossing time right in half!

#### Bread for Gloaming (`ER_C17_6`)

*Chapter 17 · Mothwell Baker, Mothwell (map 850) · rank 1 · 1 points · unlock `badges >= 16`*

Take the baker's bread to the Gloaming innkeeper.

**Quest log steps:** `ask`: Take the baker's bread to the Gloaming innkeeper. · `report`: Tell Mothwell Baker it was delivered.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_6, :offer)`)

- **Mothwell Baker** _(neutral)_: Baked a double basket of honey-oat loaves for the Gloaming Innkeeper—half the road-weary travellers over there are staring at empty trenchers!
- **Mothwell Baker** _(neutral)_: Could you carry this warm bread basket down to the Gloaming Innkeeper in Gloaming?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Mothwell Baker** _(neutral)_: Smells like heaven, doesn't it? Straight to the Gloaming Innkeeper in Gloaming—no nibbling crusts!
  - > Not now.
    - **Mothwell Baker** _(neutral)_: I'll keep the cloth tucked warm over the basket till another brisk pair of feet passes.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_6, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Mothwell Baker** _(neutral)_: Still warm when the cloth lifted? You've got bakery-runner wings—take your silver!
  - [quest complete]
- [else]
  - **Mothwell Baker** _(neutral)_: Still balancing that warm bread basket? Hand it to the Gloaming Innkeeper over in Gloaming.

**Scene `after`** (event: `pf_quest_run(:ER_C17_6, :after)`)

- **Mothwell Baker** _(neutral)_: The innkeeper doubled her standing order for next week. Firing up the second oven at dawn!

**Scene `handoff`** (event: `pf_quest_run(:ER_C17_6, :handoff)`)

- **Gloaming Innkeeper** _(neutral)_: Mothwell honey-oat still steaming! You just prevented a tavern riot—tell that baker she's pure gold!
- [quest step: report]

#### Green in the Dark (`ER_C17_8`)

*Chapter 17 · Blindwater Gardener, The Blindwater (map 840) · rank 1 · 1 points · unlock `badges >= 16`*

Show the gardener a Grass-type Pokémon.

**Quest log steps:** `ask`: Show the gardener a Grass-type Pokémon.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_8, :offer)`)

- **Blindwater Gardener** _(neutral)_: Folk swear nothing green roots beside the sunless Blindwater, yet I know shade-moss would wake at a Grass-type's spark!
- **Blindwater Gardener** _(neutral)_: Have you a Grass-type willing to coax these stones awake with me?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Blindwater Gardener** _(neutral)_: Oh, lovely! Bring any Grass-type down to the Blindwater edge when you can.
  - > Not now.
    - **Blindwater Gardener** _(neutral)_: Even cold stones remember green. Come back whenever you have a leafy friend.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_8, :turnin)`)

- [if `party_has_type(:GRASS)`]
  - **Blindwater Gardener** _(neutral)_: Look—velvet emerald moss blooming right across the wet slate! Life always finds a seam—take this!
  - [quest complete]
- [else]
  - **Blindwater Gardener** _(neutral)_: No Grass-type travelling with you yet? Bring one by so we can prove the Blindwater wrong!

**Scene `after`** (event: `pf_quest_run(:ER_C17_8, :after)`)

- **Blindwater Gardener** _(neutral)_: A soft green ribbon hugs the whole Blindwater jetty now. Even the glum sump-ferrymen smile at it.

#### Lost in the Roots (`ER_C17_9`)

*Chapter 17 · Gloamwood Spelunker, The Gloamwood Verge (map 841) · rank 1 · 1 points · unlock `badges >= 16`*

Bring the spelunker 4 Escape Ropes.

**Quest log steps:** `ask`: Bring the spelunker 4 Escape Ropes.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_9, :offer)`)

- **Gloamwood Spelunker** _(neutral)_: The root-tunnels winding underneath Gloamwood twist back on themselves like woven wicker—burn through rope fast just finding daylight again!
- **Gloamwood Spelunker** _(neutral)_: Could you fetch me 4 Escape Ropes so I can chart the deep hollows safe?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gloamwood Spelunker** _(neutral)_: Smart climbing! Four Escape Ropes—I'll keep my chalk-bag laced right here on the Verge.
  - > Not now.
    - **Gloamwood Spelunker** _(neutral)_: Alright, guess I'm mapping strictly the top ten yards of root-tangle till then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_9, :turnin)`)

- [if `item_qty(:ESCAPEROPE) >= 4`]
  - [hand over ESCAPEROPE]
  - **Gloamwood Spelunker** _(neutral)_: Four stout Escape Ropes—now the deepest root-caves can't swallow me! Take your pay!
  - [quest complete]
- [else]
  - **Gloamwood Spelunker** _(neutral)_: Still looking for those 4 Escape Ropes? Grab four at any Poké Mart when you're in town.

**Scene `after`** (event: `pf_quest_run(:ER_C17_9, :after)`)

- **Gloamwood Spelunker** _(neutral)_: Mapped three echoing amber chambers under the Gloamwood yesterday. Popped clean out on two ropes!

#### The Lost Banner (`ER_C18_1`)

*Chapter 18 · Thornwatch Sentry, Thornwatch (map 870) · rank 1 · 1 points · unlock `badges >= 17`*

Find the sentry's banner in Wyrmrest.

**Quest log steps:** `ask`: Find the sentry's banner in Wyrmrest. · `report`: Bring it back to Thornwatch Sentry.

**Reward:** $2850, EXPCANDYXL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C18_1, :offer)`)

- **Thornwatch Sentry** _(neutral)_: A vicious ridge-squall snapped our green Thornwatch crest-banner right off the pike and whipped it clear over the border into Wyrmrest!
- **Thornwatch Sentry** _(neutral)_: Can't leave our watch colours lying in Ashkaar dust. Could you scout Wyrmrest and bring our banner home?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Thornwatch Sentry** _(neutral)_: Thornwatch honours your stride! Search Wyrmrest—forest green cloth bearing the thorn crest.
  - > Not now.
    - **Thornwatch Sentry** _(neutral)_: Then our flagstaff stands bare until another swift courier rides east.

**Scene `turnin`** (event: `pf_quest_run(:ER_C18_1, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Thornwatch Sentry** _(neutral)_: Torn at the hem, proud at the crest—our colours fly over Thornwatch again! Accept the garrison's purse!
  - [quest complete]
- [else]
  - **Thornwatch Sentry** _(neutral)_: No green thorn-banner yet? Keep an eye on the timber posts and fences over in Wyrmrest.

**Scene `after`** (event: `pf_quest_run(:ER_C18_1, :after)`)

- **Thornwatch Sentry** _(neutral)_: Mended the hem with gold thread and ran it straight up the main pike. Every sentry stood taller.

**Scene `found`** (event: `pf_quest_run(:ER_C18_1, :found)`)

- *Snagged high against a weathered boundary post ripples a wind-frayed forest-green banner stitched with Thornwatch's crest.*
- [quest step: report]

#### Pink as Gorebyss (`ER_C17_10`)

*Chapter 17 · Gloaming Lacemaker, Gloaming (map 440) · rank 1 · 1 points · unlock `badges >= 16`*

Show the lacemaker a Gorebyss.

**Quest log steps:** `ask`: Show the lacemaker a Gorebyss.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_10, :offer)`)

- **Gloaming Lacemaker** _(neutral)_: A Gloaming bride insists her wedding veil be dyed the exact sea-shell rose of a Gorebyss—not plain madder pink, not coral, ONLY Gorebyss rose!
- **Gloaming Lacemaker** _(neutral)_: Could you show me a Gorebyss so I can match that shade to the thread?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gloaming Lacemaker** _(neutral)_: Oh, bless your needles! Bring a Gorebyss right here—my swatch-book is ready!
  - > Not now.
    - **Gloaming Lacemaker** _(neutral)_: Well, let's hope the groom doesn't mind waiting until my dye-pot guesses right.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_10, :turnin)`)

- [if `party_has(:GOREBYSS)`]
  - **Gloaming Lacemaker** _(neutral)_: OH—THAT pearl-soft sunrise pink! Got the exact pigment blend in my head now! Take this with my thanks!
  - [quest complete]
- [else]
  - **Gloaming Lacemaker** _(neutral)_: No Gorebyss yet? Sailors say Clamperl transformed by a Deep Sea Scale bloom that exact rose.

**Scene `after`** (event: `pf_quest_run(:ER_C17_10, :after)`)

- **Gloaming Lacemaker** _(neutral)_: Delivered the finished lace veil this morning. The bride burst into happy tears on the first glance!

#### Moth-Silk Thread (`ER_C17_11`)

*Chapter 17 · Mothwell Silk-Spinner, Mothwell (map 850) · rank 1 · 1 points · unlock `badges >= 16`*

Take the spinner's moth-silk thread to the net-mender at the Blindwater.

**Quest log steps:** `ask`: Take the spinner's moth-silk thread to the net-mender at the Blindwater. · `report`: Tell Mothwell Silk-Spinner it was delivered.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_11, :offer)`)

- **Mothwell Silk-Spinner** _(neutral)_: The Blindwater Net-Mender's hemp lines keep parting on those drowned slate teeth—and plain twine turns to black soup in that ink-still water inside a week.
- **Mothwell Silk-Spinner** _(neutral)_: Candle-spun moth-silk laughs at brine and stone alike. Could you run this waxed spool down to the Net-Mender at The Blindwater?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Mothwell Silk-Spinner** _(neutral)_: Thank you. I'll be right here.
  - > Not now.
    - **Mothwell Silk-Spinner** _(neutral)_: Another time, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_11, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Mothwell Silk-Spinner** _(neutral)_: Holding fast through the shoals, is it? Good—the lantern-moths always spin finer when their silk earns its keep. Here, for your boots.
  - [quest complete]
- [else]
  - **Mothwell Silk-Spinner** _(neutral)_: Still got that waxed spool tucked in your coat? The Net-Mender at The Blindwater's down to patching knots with willow bark.

**Scene `after`** (event: `pf_quest_run(:ER_C17_11, :after)`)

- **Mothwell Silk-Spinner** _(neutral)_: Not a single snapped seam all week, and the Net-Mender sent up two smoked eels in thanks. Nothing beats Mothwell silk in dark water.

**Scene `handoff`** (event: `pf_quest_run(:ER_C17_11, :handoff)`)

- **Blindwater Net-Mender** _(neutral)_: Genuine Mothwell silk! You could haul a thrashing Basculin straight through razor-slate on this and not fray a single strand. Tell the spinner first catch of the tide has her name on it.
- [quest step: report]

### The Tally

#### Two Hearths, One Pot (`IS_TWO_HEARTHS`)

*Chapter 4 · Brenna and Sigvald, the Two Hearths inn, Frostwick (map 573) · rank 1 · 2 points · unlock `badges >= 2 && var(102) >= 4`*

The Two Hearths has two fireplaces, two cooks and one cooking contest that has lasted nineteen years. Both cooks want you to fetch their secret ingredient.

**Quest log steps:** `ask`: Brenna wants wild honey from the Rimewood hives. Sigvald wants smoked eel from Halvard's Smokehouse. · `cook`: You have the honey and the eel. Go back to the Two Hearths.

**Reward:** HONEY x3, LAVACOOKIE x2; one_pot: RARECANDY; +2 pts (+2 The Quiet Way). **Touches:** Joint Trial (Elowen + Isenmar points); WORLD.md's Frostwick sidequest 'The Two Hearths'.

**Scene `offer`** (event: `pf_quest_run(:IS_TWO_HEARTHS, :offer)`)

- [stage] Two fireplaces face each other across the inn. At the left, Brenna (Elowen, flour to the elbows). At the right, Sigvald (Isenmar, smoke in his beard).
- **Brenna** _(happy)_: A traveller! Settle something. Whose stew is better?
- **Sigvald** _(deadpan)_: Don't answer that. She's been asking travellers for nineteen years. They all lie to her.
- **Brenna** _(angry)_: They lie to YOU.
- **Sigvald** _(neutral)_: Midwinter cook-off's tonight. I need smoked eel from Halvard. Proper eel. Black as a boot.
- **Brenna** _(neutral)_: And I need wild honey from the hives in the Rimewood. Frost honey. It tastes like the forest's asleep.
- **Sigvald** _(deadpan)_: Fetch both. Then choose. Then never come back. That's the tradition.
- **CHOICE:** Fetch both ingredients?
  - > Both. Fine.
    - [quest accepted]
    - **Brenna** _(happy)_: A diplomat!
    - **Sigvald** _(deadpan)_: A coward. Same thing.
  - > Not tonight.

**Scene `hive`** (event: `pf_quest_run(:IS_TWO_HEARTHS, :hive)`)

- [if `quest_flag(:SELF, :honey)`]
  - *The hive hums contentedly. You've already been tipped.*
  - [end scene]
- *A hive hangs from a frost-glazed oak, humming. A Combee peers out and looks you up and down.*
- *It drops a frozen comb of honey into your hands, like a tip, and goes back inside.*
- [continue: check]

**Scene `smokehouse`** (event: `pf_quest_run(:IS_TWO_HEARTHS, :smokehouse)`)

- [if `quest_flag(:SELF, :eel)`]
  - **Halvard** _(neutral)_: Go on. Tell Sigvald I smoked it twice. He'll know what that means.
  - [end scene]
- **Halvard** _(neutral)_: Eel for Sigvald? Sit. Nobody leaves my smokehouse without hearing about my father's boat.
- **CHOICE:** Sit and listen?
  - > Sit.
    - *Halvard tells you about his father's boat. It sank. Then it sank again, somehow. It takes a long time.*
    - **Halvard** _(happy)_: Good listener. Here. Black as a boot.
    - [continue: check]
  - > Pay instead ($300).
    - [if `money >= 300`]
      - [pay $300]
      - **Halvard** _(sad)_: Money. Fine. The boat story's free next time.
      - [continue: check]
    - [else]
      - **Halvard** _(deadpan)_: You haven't got it. Sit down.

**Scene `check`** (event: `pf_quest_run(:IS_TWO_HEARTHS, :check)`)

- [if `quest_flag(:SELF, :honey) && quest_flag(:SELF, :eel)`]
  - [quest step: cook]

**Scene `cook`** (event: `pf_quest_run(:IS_TWO_HEARTHS, :cook)`)

- **Brenna** _(happy)_: You've got my honey!
- **Sigvald** _(neutral)_: And my eel. Now. Choose.
- **CHOICE:** Who gets their ingredient?
  - > Brenna gets the honey.
    - *Brenna's honey-cake stew wins. Sigvald says nothing for an hour, then asks for the recipe in a whisper.*
    - [quest complete: brenna]
  - > Sigvald gets the eel.
    - *Sigvald's eel stew wins. Brenna throws a ladle, then a second ladle, then asks for seconds.*
    - [quest complete: sigvald]
  - > Put both in one pot.
    - *You tip the honey and the eel into the same pot. Both cooks scream in two accents.*
    - *The pot bubbles. The whole inn goes quiet. Someone tastes it.*
    - *Honey-glazed smoked eel. Sweet and black and salt-bitter. The room erupts.*
    - **Brenna** _(shocked)_: ...That's good.
    - **Sigvald** _(shocked)_: That's very good. I hate it.
    - **Brenna** _(happy)_: One pot. Nineteen years and nobody thought of one pot.
    - [quest complete: one_pot]
- *A rune is cut in the Half-Tally and a lantern is hung beside it. Both sides of the board claim you now.*

#### The Oathbound Parcel (`IS_OATH_PARCEL`)

*Chapter 4 · Ingrith, the Half-Tally, Frostwick (map 573) · rank 1 · 3 points · unlock `badges >= 2 && var(102) >= 4`*

Carry a sealed oath-parcel from Frostwick to the Net Loft in Ebbmouth. In Isenmar a carried oath is not opened. Not ever.

**Quest log steps:** `carry`: Carry Ingrith's sealed parcel to Bersi Gullsong at the Ebbmouth Net Loft. Do not open it. · `deliver`: Deliver the parcel (or what's left of it) to Bersi in Ebbmouth.

**Reward:** $500; +3 pts. **Touches:** Isenmar 'oath' flavour: opening it costs a Trial point and earns you a very rude verse.

**Scene `offer`** (event: `pf_quest_run(:IS_OATH_PARCEL, :offer)`)

- **Ingrith** _(neutral)_: This goes to the Net Loft in Ebbmouth. Sealed with my rune. You carry it, you swear on it.
- **Sister Maelon** _(worried)_: Ingrith, it's moving.
- **Ingrith** _(deadpan)_: It's settling.
- **Sister Maelon** _(worried)_: It's settling with its teeth.
- **Ingrith** _(neutral)_: Whatever it does, you don't open it. A carried oath is a carried oath. Swear?
- **CHOICE:** Swear on the parcel?
  - > I swear.
    - [quest accepted]
    - **Ingrith** _(happy)_: Good. Hold it the right way up. That way.
    - **Sister Maelon** _(deadpan)_: That way is upside down.
  - > What's in it?
    - **Ingrith** _(deadpan)_: An oath. Swear or don't.

**Scene `rattle`** (event: `pf_quest_run(:IS_OATH_PARCEL, :rattle)`)

- [if `quest_flag(:SELF, :rattled)`]
  - [end scene]
- *On the cliff path, the parcel lurches in your arms. Something inside it says "snom" in a small, offended voice.*
- *A corner of the wrapping has been chewed through. Frost is creeping out of the hole.*
- **CHOICE:** Open the parcel?
  - > Open it.
    - *You tear open the parcel. A Snom tumbles out, coughing up rime-silk, and stares at you with enormous eyes.*
    - *It has decided you are its mother. It climbs into your bag and refuses to leave.*
    - [receive Snom Lv 15 (ICESCALES)]
    - [quest step: deliver]
  - > Keep your oath.
    - *You hold the parcel tighter. It says "snom" again, sulkily, and goes back to chewing.*
    - [quest step: deliver]

**Scene `deliver`** (event: `pf_quest_run(:IS_OATH_PARCEL, :deliver)`)

- [if `quest_step(:SELF) == :carry`]
  - [quest step: deliver]
- [if `quest_flag(:SELF, :opened)`]
  - **Bersi Gullsong** _(shocked)_: You OPENED it?
  - **Bersi Gullsong** _(angry)_: OATH-BREAKER! Oath-breaker in my loft! I'll sing of this! I'll sing of this for YEARS!
  - *The Snom peeks out of your bag.*
  - **Bersi Gullsong** _(deadpan)_: ...Well, it ate the oath anyway. Ingrith always seals them in rime-silk. Snom love rime-silk.
  - **Bersi Gullsong** _(neutral)_: Keep it. It's bonded. Taking it off you now would be crueller than the verse I'm going to write.
  - [-1 The Tally points]
  - [quest complete: opened]
- [else]
  - **Bersi Gullsong** _(happy)_: Ingrith's rune, unbroken! Ha! A true carrier!
  - *Bersi slits the seal. A Snom falls out, fat with rime-silk, and immediately crawls back toward you.*
  - **Bersi Gullsong** _(neutral)_: Ingrith seals her oaths in rime-silk. And Snom eat rime-silk. Every year. Every year she forgets.
  - **Bersi Gullsong** _(happy)_: It's imprinted on the hands that carried it. Those are yours. Take it, oath-keeper.
  - [receive Snom Lv 15 (ICESCALES)]
  - [quest complete: kept]

#### A Deed for the Skald (`IS_SKALDS_SAGA`)

*Chapter 4 · Bersi Gullsong, the Ebbmouth Net Loft (map 160) · rank 1 · 2 points · unlock `badges >= 2 && var(102) >= 4`*

The Ebb Guild feast is tonight and Bersi has no new saga. He needs a deed. Any deed. He'll handle the exaggerating.

**Quest log steps:** `ask`: Do something saga-worthy in Ebbmouth: beat Gorm the dock bully, or out-fish Old Gudrun (catch 3 Water-type Pokemon). · `feast`: Go back to the Net Loft for the feast.

**Reward:** MYSTICWATER; bully: MARISOL+1; tall_tale: POTION; +2 pts. **Touches:** Marisol bond (+1 for flattening Gorm, who she can't touch because he's Guild).

**Scene `offer`** (event: `pf_quest_run(:IS_SKALDS_SAGA, :offer)`)

- **Bersi Gullsong** _(sad)_: A skald with no saga is just a man shouting in a loft.
- **Bersi Gullsong** _(neutral)_: Feast's tonight. Nothing's happened in Ebbmouth for a month except the river stopping, and nobody wants a song about that.
- **Bersi Gullsong** _(happy)_: So. Do something! Anything! I'll make it bigger. That's the job.
- **CHOICE:** What deed will you do?
  - > Flatten Gorm the dock bully.
    - [quest accepted]
    - **Bersi Gullsong** _(happy)_: Gorm! He charges the net-menders a toll to walk past his crates. Nobody stops him, he's Guild.
  - > Out-fish Old Gudrun.
    - [quest accepted]
    - **Bersi Gullsong** _(happy)_: Catch three water beasts before the feast! Gudrun caught two in a morning, once, in her prime. In AF 261.
  - > I already did something great.
    - [quest accepted]
    - **Bersi Gullsong** _(shocked)_: You did? What?
    - **CHOICE:** Your great deed:
      - > I punched a Gyarados.
      - > I walked through a Bleed Veil.
      - > I ate Larch's kelp tea.
    - **Bersi Gullsong** _(happy)_: MAGNIFICENT. A skald never checks his sources. To the feast!
    - [quest step: feast]
    - [continue: feast]

**Scene `gorm`** (event: `pf_quest_run(:IS_SKALDS_SAGA, :gorm)`)

- **Gorm** _(smug)_: Toll's ten. Twenty for you. You look like you've got pockets.
- [trainer battle] SAILOR Gorm (v50)
  - on won:
    - **Gorm** _(angry)_: Fine! FINE. Walk past my crates. Walk on them. See if I care.
    - *The net-menders cheer from the quay. Somebody throws a fish. It might be a celebration.*
    - [quest step: feast]
  - on lost:
    - **Gorm** _(smug)_: That'll be twenty.

**Scene `feast`** (event: `pf_quest_run(:IS_SKALDS_SAGA, :feast)`)

- [if `quest_flag(:SELF, :deed) == :fish && quest_count(:SELF, :fish) < 3`]
  - **Bersi Gullsong** _(neutral)_: Not enough fish yet! Gudrun's watching. Catch more!
  - [end scene]
- [stage] The Ebb Guild feast. Long tables, eel pies, Marisol at the head of one table with her boots on it. Bersi climbs onto a barrel.
- [if `quest_flag(:SELF, :deed) == :bully`]
  - **Bersi Gullsong** _(happy)_: HEAR, Ebbmouth! The saga of the one who came off the last ferry and met GORM OF THE CRATES!
  - **Bersi Gullsong** _(happy)_: Gorm, whose shoulders blot the sun! Gorm, who eats a net a day! Gorm, who was taller then than he is now!
  - **Bersi Gullsong** _(happy)_: And with ONE command the traveller cast him down, and the crates were free, and the gulls wept!
  - **Marisol** _(smug)_: Gorm's about five foot four.
  - **Bersi Gullsong** _(angry)_: IN THE SAGA HE IS NINE FOOT.
  - **Marisol** _(happy)_: To the traveller! Somebody had to. I'm not allowed. He pays dues.
  - [quest complete: bully]
- [if `quest_flag(:SELF, :deed) == :fish`]
  - **Bersi Gullsong** _(happy)_: HEAR, Ebbmouth! The saga of the angler who drained the Ebb itself!
  - **Bersi Gullsong** _(happy)_: Three beasts from the black water, each one heavier than the last, the third one heavier than the harbour!
  - **Old Gudrun** _(deadpan)_: Two of mine were bigger.
  - **Bersi Gullsong** _(neutral)_: Gudrun, you caught a boot in AF 270 and I sang that as a sea-serpent. Let me work.
  - [quest complete: fish]
- [if `quest_flag(:SELF, :deed) == :tale`]
  - **Bersi Gullsong** _(happy)_: HEAR, Ebbmouth! A saga, freshly told to me by its hero, and therefore completely true!
  - [if `quest_flag(:SELF, :tale) == :gyarados`]
    - **Bersi Gullsong** _(happy)_: They punched a Gyarados! With a fist! The Gyarados apologised!
    - **Marisol** _(deadpan)_: ...My Gyarados is right there. He's very confused.
  - [if `quest_flag(:SELF, :tale) == :veil`]
    - **Bersi Gullsong** _(happy)_: They walked through a Bleed Veil, where no living soul may pass, and came out humming!
    - *The hall laughs. Marisol doesn't. She looks at you for a long moment over her cup.*
  - [if `quest_flag(:SELF, :tale) == :tea`]
    - **Bersi Gullsong** _(happy)_: They drank the kelp tea of Imelda Larch! The whole cup! And lived!
    - *Three separate people at the feast put their cups down and stare at you in horror.*
  - **Bersi Gullsong** _(neutral)_: ...A good saga. Short on witnesses. Half a notch.
  - [quest complete: tall_tale]

#### The Egg Thief of Gullcry (`IS_EGG_THIEF`)

*Chapter 4 · Old Asta, the egg-gatherers' hut on the Gullcry Cliffs (map 561) · rank 2 · 3 points · unlock `badges >= 3 && var(102) >= 4`*

Something is taking eggs off the Gullcry ledges. Old Asta wants it stopped. Then she wants it stopped harder.

**Quest log steps:** `ask`: Climb to the high egg ledges on the Gullcry Cliffs and find the egg thief. · `report`: Tell Old Asta what was really happening to her eggs.

**Reward:** $1000; let_go: EXPCANDYM x2, RES+1; +3 pts. **Touches:** Resonance (Harmony +1 if you let the Bombirdier keep its route).

**Scene `offer`** (event: `pf_quest_run(:IS_EGG_THIEF, :offer)`)

- **Old Asta** _(angry)_: Forty years I've gathered off these ledges. Forty! Never lost more than the gulls could spare.
- **Old Asta** _(angry)_: This month: a dozen a night. Gone. And then they turn up in the wrong nests! Wingull eggs under Ducklett! It's chaos!
- **CHOICE:** Find the egg thief?
  - > I'll climb up.
    - [quest accepted]
    - **Old Asta** _(neutral)_: Take the high path. Mind the wind. Mind the thief. Mind my eggs. In that order.
  - > Not now.

**Scene `ledge`** (event: `pf_quest_run(:IS_EGG_THIEF, :ledge)`)

- [stage] The highest ledge. A Bombirdier lands with an egg under each wing, inspects a Ducklett nest, swaps an egg in, and takes one out.
- *It isn't stealing them. It's delivering them. Very carefully. To completely the wrong nests.*
- *It sees you, sees you seeing it, and drops into a dive.*
- [battle] Bombirdier "Postmaster" Lv 24 (ROCKYPAYLOAD)
  - on won:
    - [continue: after]
  - on lost:
    - *The Bombirdier circles once, drops a pebble on your head with great precision, and goes back to work.*

**Scene `after`** (event: `pf_quest_run(:IS_EGG_THIEF, :after)`)

- *The Bombirdier lands on the ledge, puffs up, and offers you an egg. Then it waits for a tip.*
- **CHOICE:** What do you do with it?
  - > Take it with you.
    - *The Bombirdier hops onto your arm. It looks pleased. It looks like it has always wanted a proper route.*
    - [Bombirdier "Postmaster" Lv 24 (ROCKYPAYLOAD) joins]
    - [quest step: report]
  - > Let it keep its route.
    - *You leave it to its deliveries. It salutes with one wing and dives off the cliff with an egg.*
    - [quest step: report]

**Scene `report`** (event: `pf_quest_run(:IS_EGG_THIEF, :report)`)

- **Old Asta** _(shocked)_: Delivering them? It's a Bombirdier, of course it's delivering them. That's all they think about.
- **Old Asta** _(deadpan)_: ...Wingull, Ducklett. They're all eggs. The birds don't seem to mind whose they sit on.
- **Old Asta** _(neutral)_: Eggs is eggs.
- [if `quest_flag(:SELF, :let_go)`]
  - [quest complete: let_go]
- [else]
  - [quest complete: took]

#### The Drowned Note (`IS_OCTAVE_DROWNED_NOTE`)

*Chapter 4 · Aria of the Octave, the river steps, Ebbmouth; the Mill Quay wheel (map 160) · rank 1 · 3 points · unlock `badges >= 2 && var(102) >= 4`*

A singer's Vaporeon melted into the Ebb when the river stuttered and hasn't come out. She can still hear it, sometimes.

**Quest log steps:** `listen`: Listen for Brine's note at three places on the Ebb: the river steps, the fish-market slip and the Mill Quay steps. · `wheel`: Aria thinks Brine is hiding under the Mill Quay wheel. · `duel`: Brine is back. Bersi wants a fight for the saga.

**Reward:** $1200, SHELLBELL; +3 pts. **Touches:** The Octave: Aria (2 of 8 in gym order); a verse on the Tally Mast.

**Scene `offer`** (event: `pf_quest_run(:IS_OCTAVE_DROWNED_NOTE, :offer)`)

- [stage] On the river steps a young woman in a wet Choir robe is sitting in the shallows up to her waist, singing a sea-shanty with the words wrong on purpose.
- **Aria** _(happy)_: Morning! It's lovely in. The cold's just the sea saying hello.
- **Aria** _(neutral)_: I'm Aria. Octave. My Vaporeon, Brine, melted into the river three days ago, when it did that stutter. They do that, Vaporeon. Go to water.
- **Aria** _(sad)_: It always comes back. It hasn't come back. But I can hear it. A note in the water, here and there, like it's calling from a long way down.
- **Aria** _(happy)_: You've got young ears. Will you listen with me? Bersi says if I find it he'll carve it on the Tally Mast.
- **CHOICE:** Help Aria listen for Brine?
  - > Let's listen.
    - [quest accepted]
    - **Aria** _(happy)_: Try here on the steps, at the fish-market slip, and down at the Mill Quay steps. Put your ear right to the water.
  - > Later.
    - **Aria** _(neutral)_: I'll stay in. I'm warm now. Don't tell me if I'm not.

**Scene `note`** (event: `pf_quest_run(:IS_OCTAVE_DROWNED_NOTE, :note)`)

- [stage] You kneel and put your ear to the water. Somewhere under the noise of the river, a long, low note.
- [if `quest_count(:SELF, :notes) >= 3`]
  - *The third note is lower than the others, and it comes from upstream, where the Mill Quay wheel turns.*
  - **Aria** _(happy)_: The wheel! It's hiding under the wheel. The Lattice hum is quieter there. It never liked the hum.
  - [quest step: wheel]
- [else]
  - *The note fades. It came from further up the river.*

**Scene `wheel`** (event: `pf_quest_run(:IS_OCTAVE_DROWNED_NOTE, :wheel)`)

- [stage] Under the Mill Quay wheel the water is black and slow. Aria wades in to her chest and sings one note, the same one you heard.
- **Aria** _(neutral)_: Come on, then. I know it's loud up here. I'm loud too. You like me anyway.
- [stage] The water stands up, gathers into a shape, and becomes a Vaporeon, coughing.
- **Aria** _(happy)_: Brine! You great puddle!
- [quest step: duel]
- [continue: duel]

**Scene `duel`** (event: `pf_quest_run(:IS_OCTAVE_DROWNED_NOTE, :duel)`)

- **Aria** _(happy)_: Bersi says a saga needs a fight in it or the Tally won't take it. Fight us? He'll make it sound bigger than it was.
- [trainer battle] OCTAVE_SINGER Aria (v50)
  - on won:
    - **Aria** _(happy)_: Ha! Wrong note, right song. Bersi's already carving.
    - [stage] At the Net Loft, Bersi Gullsong cuts a notch on the Tally Mast beside your name.
    - **Bersi Gullsong** _(happy)_: 'And the stranger heard the river's sorrow, and the drowned beast rose.' Something like that. I'll fix it later. I never fix it later.
    - [the Octave remembers that you helped Aria: the gauntlet order]
    - [quest complete]
  - on lost:
    - **Aria** _(happy)_: Ha! The river wins today. Come back, we'll be on the steps.

**Scene `after`** (event: `pf_quest_run(:IS_OCTAVE_DROWNED_NOTE, :after)`)

- **Aria** _(happy)_: Brine goes back in the river every morning now, and comes out every morning. That's all I wanted.

#### The Causeway Matriarch (`IS_CAUSEWAY_MATRIARCH`)

*Chapter 18 · the Matriarch, the Frostflat Causeway at low tide (map 560) · rank 1 · 3 points · unlock `badges >= 16`*

A Kangaskhan the size of a hut has taken the Frostflat Causeway.

**Quest log steps:** `ask`: Prove yourself to the Causeway Matriarch.

**Reward:** KANGASKHANITE; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:IS_CAUSEWAY_MATRIARCH, :offer)`)

- *On the causeway's crown, where the old cairn stands, a Kangaskhan as big as a fishing hut stands between you and the road. Behind her, half a dozen young ones are fishing.*
- *She doesn't charge. She waits, the way the Tally waits: for you to prove you're worth the road.*
- **CHOICE:** Face her?
  - > Face her.
    - [quest accepted]
    - [battle] Kangaskhan "The Matriarch" Lv 78 (SCRAPPY)
      - on won:
        - *The Matriarch snorts, and steps aside. From the stones of the cairn she digs out something she has kept warm a long time, and drops it at your feet.*
        - [quest complete]
        - *A skald would cut this into the Tally Mast. You do it yourself, in the frost on the cairn.*
      - on lost:
        - *The Matriarch pushes you, gently, all the way back down the causeway.*
  - > Wait for the tide.
    - *The young ones splash. The Matriarch doesn't move.*

#### The Names in Holmsby (`IS_EBB_HOLLOW`)

*Chapter 5 · the fisher at the Veil, the Bleed Veil on the Reedholms' south bank (map 580) · rank 1 · 3 points · unlock `badges >= 3`*

In AF 296 the Ebb lifted itself off its bed over Holmsby and never put itself down. Everyone walked out under it. Their names are still cut on the village's boundary stones, under the Bleed, and the Tally has never counted them.

**Quest log steps:** `ask`: Walk into Ebb Hollow and read the names off Holmsby's boundary stones. · `coral`: The last stone is by the old eel-weir, under something white. · `return`: Bring the names back to the fisher at the Veil.

**Reward:** EXPCANDYM x2, BIGPEARL; +3 pts. **Touches:** the Bleed's reach (Ch5's key event is the Lowlight's wound; this is an old scar of the same kind); the Tally Mast at Ebbmouth.

**Scene `offer`** (event: `pf_quest_run(:IS_EBB_HOLLOW, :offer)`)

- **Fisher at the Veil** _(neutral)_: Holmsby. The Ebb took it in AF 296. Didn't flood it. Lifted the river clean off its bed and left it hanging.
- **Fisher at the Veil** _(neutral)_: We all walked out under it. Every soul. Bersi made a song of it, the liar. He gave us a whale.
- **Fisher at the Veil** _(sad)_: But we left the names. Every family in Holmsby cuts its name on a boundary stone, and the stones are in there, under all that water. The Tally's never counted us.
- **Fisher at the Veil** _(neutral)_: ...They say you can walk in. Read me the names, and I'll have them cut on the Tally Mast at Ebbmouth. So the sea keeps count.
- **CHOICE:** Read the names?
  - > I'll go in.
    - [quest accepted]
  - > Not now.
    - **Fisher at the Veil** _(neutral)_: The stones aren't going anywhere. That's rather the problem.

**Scene `stone`** (event: `pf_quest_run(:IS_EBB_HOLLOW, :stone)`)

- [if `quest_count(:SELF, :stones) >= 2`]
  - *A boundary stone, perfectly dry under a hanging drop of river. Names cut deep, then cut again, smaller, by children: SKARD. VEN. THE VEN TWINS. BOTH OF THEM.*
  - *Two stones read. The fisher said three. By the old eel-weir, something white is growing over the last one.*
  - [quest step: coral]
- [else]
  - *A boundary stone, perfectly dry. A trout drifts past it at head height, asleep. You read the names out loud, because it seems rude not to: ORM. LITTLE ORM. ORM'S DOG.*

**Scene `coral`** (event: `pf_quest_run(:IS_EBB_HOLLOW, :coral)`)

- [stage] By the old eel-weir, under a drop of river the size of a house, coral has grown out of fresh water, white as bone. It moves.
- *A Corsola, bleached white by the Bleed, has wrapped itself round the last stone. It isn't guarding it. It's holding on.*
- [battle] Corsola Lv 24 (CURSEDBODY)
  - on caught:
    - [continue: names]
  - on won:
    - [continue: names]
  - on lost:
    - *The white coral tightens round the stone. It isn't letting go yet.*

**Scene `names`** (event: `pf_quest_run(:IS_EBB_HOLLOW, :names)`)

- *The last stone is clear. Its names are the oldest: HALDIS. BRENNA. And under them, in chalk that should have washed off years ago and didn't: WE'LL BE BACK SATERDAY.*
- [quest step: return]

**Scene `return`** (event: `pf_quest_run(:IS_EBB_HOLLOW, :return)`)

- **Fisher at the Veil** _(sad)_: ...Saterday. That's my niece. She chalked it on number nine as well. She still spells it like that, to annoy her mother.
- **Fisher at the Veil** _(neutral)_: I'll take the names up to Bersi at the Net Loft myself. You've done the walking.
- **Fisher at the Veil** _(happy)_: He'll make it rhyme. He'll make the river forty feet high and give it teeth. Let him. As long as the names are right.
- [quest complete]

#### The White Stag (`IS_WHITE_STAG`)

*Chapter 11 · the lodge-keeper, Snowbriar (map 710) · rank 2 · 3 points · unlock `badges >= 9`*

A white stag has been seen in the royal hunting woods. Elowen law says it's the Crown's. The trappers say it's nobody's.

**Quest log steps:** `ask`: Track the white stag through the Northern Rimewood. · `choose`: You've cornered it. Whose law do you follow?

**Reward:** $4000; +3 pts. **Touches:** Elowen vs Isenmar clan rights.

**Scene `offer`** (event: `pf_quest_run(:IS_WHITE_STAG, :offer)`)

- **Snowbriar Lodge-Keeper** _(neutral)_: A winter-coated white stag has crossed the pine boundary into the Northern Rimewood at dawn.
- **Snowbriar Lodge-Keeper** _(neutral)_: Elowen's charter says any white hart belongs to the Crown. Isenmar's trappers say the snow belongs to nobody. Track it down and decide which law holds.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:IS_WHITE_STAG, :resolve)`)

- **CHOICE:** **Snowbriar Lodge-Keeper**: Fresh hoofprints lead into the frost-silver birches at first light. Follow the tracks?
  - > Track all four dawn sightings into the birch hollow.
    - [quest step: choose]
    - [se]
    - *First sighting: breath steaming above a frozen brook. Second: pale antlers vanishing past a trapper's snare. Third: a clear jump over a fallen fir.*
    - *Fourth sighting: in a quiet clearing of untouched snow stands the winter Sawsbuck — calm, silver-flanked, watching you without fear.*
    - **CHOICE:** You have cornered the White Stag. Whose law do you follow?
      - > Challenge the White Stag under hunter's rite (battle & catch).
        - [battle] Sawsbuck Lv 48 (SAPSIPPER)
          - on caught:
            - **Snowbriar Lodge-Keeper** _(happy)_: Caught cleanly by your own hand! Even the Crown rangers can't argue with a fair bond. Here's your tracker's purse.
            - [quest complete]
          - on won:
            - *The stag bows its antlered head once, kicks up a veil of sparkling powder, and bounds safely back into the deep Rimewood.*
            - **Snowbriar Lodge-Keeper** _(happy)_: Tested and let run — honest Isenmar fashion. Take your tracker's fee.
            - [quest complete]
          - on lost:
            - **Snowbriar Lodge-Keeper** _(sad)_: Frostbite and sharp hooves! Warm up by the hearth and track it again when you're ready.
          - on fled:
            - *You lower your Poké Ball and step back into the pines.*
      - > Report its trail to Elowen's Crown Lodge (+3 Elowen Trial points).
        - [3 The Quiet Way points]
        - **Snowbriar Lodge-Keeper** _(neutral)_: The Crown's gamekeepers will mark the hollow a protected sanctuary under royal seal. Elowen owes you a favour.
        - [quest complete]
      - > Quietly bring the trappers' children to see it once, then let it go (+2 Harmony).
        - [se]
        - *Three bundled children peer over the snowbank, wide-eyed, while the white stag pauses ten paces away before melting back into the trees.*
        - [effects: RES+2]
        - **Snowbriar Lodge-Keeper** _(happy)_: Neither Crown's nor trappers' — just a sight those kids will tell their own grandchildren about. Take your purse, friend.
        - [quest complete]
  - > Not right now.
    - **Snowbriar Lodge-Keeper** _(neutral)_: Its tracks show clearest right at dawn.

**Scene `after`** (event: `pf_quest_run(:IS_WHITE_STAG, :after)`)

- **Snowbriar Lodge-Keeper** _(happy)_: The border between Elowen and Isenmar feels a touch quieter since the morning of the White Stag.

#### The Harpoon Rite (`IS_HARPOON_RITE`)

*Chapter 11 · Old Halla Brinesdottir, the Great Tally, Rimeholt (map 306) · rank 3 · 4 points · unlock `badges >= 9 && (var(132) >= 7 or (switch(195) and var(102) >= 11))`*

Every Harpooner earns the rank by facing the Old Bull on the ice. The Old Bull is a Cetitan. It has never once been harpooned.

**Quest log steps:** `ask`: Walk out onto Lake Rime at dusk and face the Old Bull at the ice-hole by Tower Two. · `tally`: Tell Old Halla at the Great Tally that you stood your ground.

**Reward:** NEVERMELTICE; +4 pts. **Touches:** Opens after the court (story/30_SCRIPT_CH11.md, the Tally board); the calf joins you (EVENT IS_CETODDLE).

**Scene `offer`** (event: `pf_quest_run(:IS_HARPOON_RITE, :offer)`)

- **Old Halla** _(neutral)_: Every notch on these timbers is somebody who stood on the ice when it would have been easier to run.
- **Old Halla** _(neutral)_: A Harpooner earns the rank one way. At dusk, at the hole by the second tower, the Old Bull comes up to look at you.
- **Old Halla** _(neutral)_: He's a Cetitan. Older than me. Nobody has ever harpooned him, and nobody is meant to.
- **Old Halla** _(neutral)_: The rite is to stand your ground. That's all. It's harder than it sounds.
- **CHOICE:** Take the Harpoon Rite?
  - > I'll face the Old Bull.
    - [quest accepted]
    - **Old Halla** _(neutral)_: Skeggi keeps the hole. Go at dusk. Come back and tell me, and I'll cut your notch.
  - > Not tonight.
    - **Old Halla** _(neutral)_: He'll come up tomorrow. He always has.

**Scene `wait_dusk`** (event: `pf_quest_run(:IS_HARPOON_RITE, :wait_dusk)`)

- **Rite-Harpooner Skeggi** _(neutral)_: Not yet. He comes up at dusk, when the light goes the colour of the ice.
- **Rite-Harpooner Skeggi** _(neutral)_: Come back then. I'll be here. I'm always here.

**Scene `bull`** (event: `pf_quest_run(:IS_HARPOON_RITE, :bull)`)

- **Rite-Harpooner Skeggi** _(neutral)_: Dusk. Stand on the mark. Don't throw anything. Don't run.
- [stage] The black water in the hole goes still. Then it rises, and a white back the size of a sled comes up through it, and an eye opens and looks at you.
- [battle] Cetitan "the Old Bull" Lv 52 (THICKFAT)
  - on won:
    - [stage] The Old Bull lifts a flipper and slaps the ice twice, so hard the whole flat rings, and rolls under you and away.
    - [se]
    - **Rite-Harpooner Skeggi** _(happy)_: Twice! He slapped it twice. He does that for the ones he likes.
    - [stage] Something small and round climbs out of the hole after him and doesn't follow him down. It sits on your boot.
    - [receive Cetoddle Lv 46 (THICKFAT)]
    - **Rite-Harpooner Skeggi** _(neutral)_: His calf. They do that sometimes. It's decided you're the ice now. Go and tell Halla.
    - [quest step: tally]
  - on lost:
    - **Rite-Harpooner Skeggi** _(neutral)_: You went down. Everybody does, the first time. He'll come up again tomorrow at dusk.

**Scene `tally`** (event: `pf_quest_run(:IS_HARPOON_RITE, :tally)`)

- **Old Halla** _(happy)_: He slapped the ice twice? Twice!
- [stage] Halla takes a knife from her belt and cuts a new notch in the timber, low down, beside her own.
- **Old Halla** _(neutral)_: There. Harpooner. You'll never hold a harpoon in my hall, and you'll never need to.
- **Old Halla** _(neutral)_: Take this. It's ice that won't melt. We give it to the ones who didn't.
- [quest complete]

#### Eleven Years at One Hole (`IS_ELEVEN_YEARS`)

*Chapter 11 · Old Torstein, the ice-fishing flats, Rimeholt (map 300) · rank 1 · 2 points · unlock `badges >= 9 && (var(132) >= 7 or (switch(195) and var(102) >= 11))`*

Old Torstein has fished one ice-hole for eleven years waiting for a single bite. He has not noticed he is sitting on an Avalugg.

**Quest log steps:** `catch`: Fish Old Torstein's hole with the Super Rod.

**Reward:** Tatsugiri Lv 48 (COMMANDER); +2 pts. **Touches:** 15_COMEDY Isenmar bit; opens after the court (story/30_SCRIPT_CH11.md).

**Scene `offer`** (event: `pf_quest_run(:IS_ELEVEN_YEARS, :offer)`)

- **Old Torstein** _(neutral)_: Something's moving under me. Fish, I expect.
- **Old Torstein** _(neutral)_: Eleven years at this hole. Something's had my bait every morning of them, and never once the hook.
- **Old Torstein** _(sad)_: My rod's older than the hole. Yours looks younger. You'd not lend an old man a go with it? Or take one yourself, and I'll watch.
- **CHOICE:** Fish Old Torstein's hole?
  - > I'll fish it.
    - [quest accepted]
    - **Old Torstein** _(happy)_: Good. Drop it straight down. It likes the dark side of the hole. Don't ask me how I know.
  - > Not now.
    - **Old Torstein** _(neutral)_: It's waited eleven years. It'll wait for you.

**Scene `catch`** (event: `pf_quest_run(:IS_ELEVEN_YEARS, :catch)`)

- *You drop the Super Rod's line into the old hole, on the dark side.*
- [pause]
- *Something takes the hook at once, as if it had been waiting for a better rod.*
- [se]
- *A Tatsugiri comes up out of the hole, very offended, holding the bait in its mouth like a bone.*
- **Old Torstein** _(shocked, bubble)_: THAT'S HIM! Eleven years! ELEVEN!
- [stage] Torstein stands up to cheer. His seat stands up too: a great grey Avalugg, frost in its seams, blinking at the light.
- [se]
- **Old Torstein** _(shocked)_: ...How long has that been there?
- **Ice-Fisher** _(neutral)_: About eleven years, sir.
- **Old Torstein** _(neutral)_: Huh. I thought the ice had got lumpy.
- **Old Torstein** _(happy)_: Take the little one. He's yours. He's eaten enough of my bait to be anybody's.
- [quest complete]
- **Old Torstein** _(neutral)_: I'll keep the big one. It's warm. I'd been wondering why the ice was warm.

**Scene `no_rod`** (event: `pf_quest_run(:IS_ELEVEN_YEARS, :no_rod)`)

- **Old Torstein** _(neutral)_: Not with that rod. It's had that rod's bait for eleven years. It wants to see something new.
- **Old Torstein** _(neutral)_: Ask the fisher by the wharves. She's been handing out the good rods since the water opened.

**Scene `after`** (event: `pf_quest_run(:IS_ELEVEN_YEARS, :after)`)

- **Old Torstein** _(happy)_: Eleven years. And now I sit on a Pokémon. I'm a Harpooner's tale now, they tell me.

#### The Sinking Quarter (`IS_SINKING_QUARTER`)

*Chapter 11 · a net-mender of Net Row, the Sinking Quarter, Rimeholt (map 309) · rank 3 · 4 points · unlock `badges >= 10`*

After the Thaw, the lower town is going under. Three families won't leave without their boat, their grandmother and their Lapras, in that order.

**Quest log steps:** `ask`: Escort the three families up to the Icewall Gate before the tide. · `gate`: Get them past the Thane's martial-law checkpoint.

**Reward:** EXPCANDYL x2; +4 pts. **Touches:** Refugee arc (S168 ISENMAR_MARTIAL_LAW); Thane / Anja politics.

**Scene `offer`** (event: `pf_quest_run(:IS_SINKING_QUARTER, :offer)`)

- **Net Row Mender** _(panic)_: The Thaw tide is swallowing Net Row! Three families down by the pilings refuse to move without their dory, their gran, and their Lapras!
- **Net Row Mender** _(sad)_: Even if we get them across the cracking floes, the Thane's martial-law checkpoint at Icewall Gate is turning lower-town folk back. Please — help me get them out!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:IS_SINKING_QUARTER, :resolve)`)

- **CHOICE:** **Net Row Mender**: The ice floes are groaning! Which order do we ferry them across the thin channel?
  - > Put Grandmother in the dory first, have Lapras steady the hull, and haul the families behind!
    - [se]
    - *Lapras glides smoothly beside the dory's beam, taking the weight off the cracking floes while every family crosses dry-shod!*
    - [quest step: gate]
    - **Icewall Checkpoint Guard** _(angry)_: Halt! Thane's martial-law decree: no lower-quarter carts past Icewall Gate without requisition papers!
    - **CHOICE:** How do you get the three families through the checkpoint?
      - > Invoke Warden Anja's personal guarantee for the refugees. _(only if badges >= 10)_
        - **Icewall Checkpoint Guard** _(shocked)_: ...Warden Anja's seal? Tch — if she wants to answer to the Thane for these three families, that's on her head. Open the bar!
        - [effects: RES+1]
        - **Net Row Mender** _(happy)_: All three families are safe inside the warm wall! Take these Exp. Candies — every one of us owes you our lives.
        - [quest complete]
      - > Slip the checkpoint officer $1,500 'harbour transit toll'.
        - [pay $1500]
        - **Icewall Checkpoint Guard** _(neutral)_: Hmph. Transit tariff logged. Move along before the next patrol arrives.
        - **Net Row Mender** _(happy)_: Cost you coin, not blood — and every soul made it through! Take these Exp. Candies with our thanks.
        - [quest complete]
      - > Challenge the checkpoint lieutenant to clear the gate!
        - [trainer battle] MERIDIAN_DIRECTORATE Lieutenant (v58) on `:FROZEN_LAKE`
          - on won:
            - **Icewall Checkpoint Guard** _(shocked)_: Gah—! Fine, fine! Get your dory and your Lapras inside the gate before the whole pier sinks!
            - **Net Row Mender** _(happy)_: You stood right in front of the pikes for Net Row! Take these Exp. Candies — we won't forget it.
            - [quest complete]
          - on lost:
            - **Net Row Mender** _(sad)_: Patch your team up quick — Lapras is holding the dory steady until we try the gate again!
  - > Rush the heavy dory straight across alone first.
    - **Net Row Mender** _(panic)_: Too heavy without Lapras steadying it — the floe cracked! Back onto the pier and try with Lapras alongside!
  - > Give me a minute to check my team.
    - **Net Row Mender** _(sad)_: Don't wait too long — the tide's rising fast!

**Scene `after`** (event: `pf_quest_run(:IS_SINKING_QUARTER, :after)`)

- **Net Row Mender** _(happy)_: Gran's got a warm stove up in Upper Rimeholt now, and the dory's dry-docked beside the hall.

#### The Saga of the Glass Dunes (`IS_SAGA_OF_THE_ICE`)

*Chapter 19 · Bersi Gullsong, Skaldfast (map 921) · rank 5 · 5 points · unlock `(badges >= 18 && var(167) >= 4 && choice(:ch12_ruin_ponr) != :ruin) or (!switch(195) && badges >= 13)`*

Bersi wants to sing the war. Truthfully, for once. He needs a witness who stood on the glass.

**Quest log steps:** `ask`: Tell Bersi what really happened on the Glass Dunes. · `sing`: Hear the saga in the great hall of Skaldfast.

**Reward:** THROATSPRAY; +5 pts. **Touches:** War choices (war_climax / war_terms): the saga's words follow what you chose.

**Scene `offer`** (event: `pf_quest_run(:IS_SAGA_OF_THE_ICE, :offer)`)

- **Bersi Gullsong** _(sad)_: Twenty years I've sung boast-verses about giants and sea-serpents. Nobody ever quieted their mugs for them.
- **Bersi Gullsong** _(neutral)_: Now I want to sing the Glass Dunes straight — no dragons taller than cliffs, no lies. Just what happened out there. You stood on the glass. Tell me true.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:IS_SAGA_OF_THE_ICE, :resolve)`)

- **CHOICE:** **Bersi Gullsong**: What is the first truth the hall of Skaldfast must hear about the Glass Dunes?
  - > Sing of the ordinary people caught between fire and tide — the bone-carters and the snow-folk.
    - [quest step: sing]
    - [se]
    - *Bersi lowers his voice instead of raising it. For the first time in thirty winters, every drinking horn in Skaldfast sets down softly.*
    - **Bersi Gullsong** _(neutral)_: 'Skaldfast marched onto sand that remembered salt. The flood met the cinder, and the dunes turned to clear green glass beneath boots that only wanted home.'
    - [if `flag(:WAR_STOPPED) || switch(195)`]
      - **Bersi Gullsong** _(happy)_: 'And between two drawn banners stood one traveller who refused to feed the fire — and both hosts laid their steel down on the glass.'
    - [else]
      - **Bersi Gullsong** _(sad)_: 'Steel met steel upon the molten plain, and the smoke wrote names neither Dominar nor Thane could unsay before dusk.'
    - *Silence holds the whole timber hall for five long heartbeats — deeper than any cheer.*
    - **Bersi Gullsong** _(happy)_: They heard every word. Take this. It's what I drink before the long verses, and a witness has earned a voice of their own.
    - [quest complete]
  - > Sing of the pride that marched both legions into the desert in the first place.
    - [quest step: sing]
    - [se]
    - *Bersi strikes one bare chord on his harp and sings without flinching of proud banners, empty ration-sleds, and the bone-carters who buried both sides alike.*
    - **Bersi Gullsong** _(neutral)_: Not a single jarl shouted me down. That's what a true saga sounds like.
    - **Bersi Gullsong** _(happy)_: Take this. It's what I drink before the long verses. The Tally honours a witness who won't flatter kings.
    - [quest complete]
  - > Let me gather my thoughts first.
    - **Bersi Gullsong** _(neutral)_: Take your time. Truth shouldn't be hurried.

**Scene `after`** (event: `pf_quest_run(:IS_SAGA_OF_THE_ICE, :after)`)

- **Bersi Gullsong** _(happy)_: Folks still ask for the Glass Dunes verse at dusk — and nobody talks over the harp anymore.

#### The Bandage Tin (`CB_WENLOW_DOCKS`)

*Chapter 4 · Wenlow, Ebbmouth Harbour (map 160) · rank 2 · 2 points · unlock `badges >= 2`*

Help 17-year-old dock-medic Wenlow treat injured Pelipper after the Ebb river stalls.

**Quest log steps:** `ask`: Help Wenlow tend the dock Pelipper using his dented brass bandage tin.

**Reward:** HYPERPOTION x3, FULLHEAL x2; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_WENLOW_DOCKS, :offer)`)

- [script]
- **Wenlow** _(panic)_: Whoa — careful of the gauze roll! Sorry, sorry, dropped my splints twice already! Hey — you're a trainer, right? Can you brace this Pelipper's keel for thirty seconds?
- [script]
- **Wenlow** _(happy)_: Good catch, Chansey! Look at her tapping my brass bandage tin with one paw like I'm the clumsy one — okay, fair, I AM the clumsy one. Three Pelipper scraped their wings on the weir when the Ebb river froze mid-tide.
- **Wenlow** _(neutral)_: My sister says I'm wasting bandages on dock-birds, but Dr. Corvin Mott over in Mirefen promised to read my clinic notes if I keep this tin stocked and my stitches neat.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_WENLOW_DOCKS, :resolve)`)

- **CHOICE:** **Wenlow**: Chansey's got the ointment jar ready! Give me a hand before this big fellow snaps my thumb off?
  - > Steady the eldest Pelipper's bill and hold the wing-splint straight.
    - [script]
    - [script]
    - **Wenlow** _(happy)_: Boom — cleanest figure-eight wrap I've tied all month! Hear that happy bill-clack? Chansey even slid it a spare berry from her pouch.
    - **Wenlow** _(blush)_: You didn't flinch once when it flapped salt in our eyes. Wish my sister had half your patience. She counts the bandages.
  - > Ask how his brass bandage tin got that huge dent in the corner.
    - [script]
    - **Wenlow** _(happy)_: Ha! Stopped a rogue Wingull's dive-bomb for a toddler on Mill Quay last autumn — tin took the beak so my ribs didn't have to!
    - **Wenlow** _(neutral)_: Got the last splint set while I was talking, too! Chansey says I do better stitches when I stop overthinking them.
  - > Hang on, let me free up my hands first.
    - **Wenlow** _(happy)_: No sweat! Chansey and I will keep feeding them dried kelp till you swing back.
    - [end scene]
- [script]
- **Wenlow** _(happy)_: All three Pelipper are back on the updraft! Here — take these spare Hyper Potions and Full Heals from my kit, \PN. If you ever pass through Mirefen, look me up at Dr. Mott's ward — supper's on me!
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_WENLOW_DOCKS, :after)`)

- [script]
- **Wenlow** _(happy)_: Tin's latched tight, gauze is dry, and Chansey only scolded me once today. See you down the road in Mirefen, \PN!

#### The Stalled Pod (`PD_WAILMER_TIDE`)

*Chapter 4 · Harbour Pilot, Ebbmouth Sluice (map 160) · rank 2 · 2 points · unlock `badges >= 2`*

Guide a stranded playful Wailmer pod back past the stalled Ebbmouth sluice.

**Quest log steps:** `ask`: Signal the Wailmer pod through the open channel.

**Reward:** LUREBALL x3, Wailmer Lv 32 (WATERVEIL); +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PD_WAILMER_TIDE, :offer)`)

- [script]
- **Harbour Pilot** _(panic)_: Oi — mind the splash! The Directorate's shiny electric sluice-winch jammed solid the second the Ebb tide stuttered, and now a whole pod of Wailmer's boxed in behind the iron weir!
- **Harbour Pilot** _(neutral)_: Pokédex says Wailmer bounce like giant striped beach balls when they're happy — right now they're bouncing off my stone pilings out of pure spite and soaking my dry socks.
- **Harbour Pilot** _(neutral)_: Old manual crank still works if two pairs of shoulders lean on it at once. Help me haul the gate before the tide drops any lower?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PD_WAILMER_TIDE, :resolve)`)

- **CHOICE:** **Harbour Pilot**: Gate chain's rusted half-shut and the lead Wailmer's blowing rainbows at us. Ready on three?
  - > Throw my weight onto the manual iron crank beside him.
    - [se]
    - [script]
    - **Harbour Pilot** _(happy)_: Heave — THERE she goes! Iron teeth caught clean and up comes the weir! Look at 'em roll belly-first straight over the sill like blue barrels!
    - **Harbour Pilot** _(happy)_: Should've never traded iron cranks for Directorate finicky motors in the first place!
  - > Wave a warm harbour lantern to guide the lead Wailmer clear of the iron.
    - [se]
    - [script]
    - **Harbour Pilot** _(surprised)_: Hah! Smart thinking — the big lead spotted your lantern arc, lined the calves up single-file, and rode the surge straight past the iron teeth without a scrape!
    - **Harbour Pilot** _(happy)_: Whole harbour's echoing with spouts now!
  - > Give me a second to catch my grip.
    - **Harbour Pilot** _(neutral)_: I'll keep tossing sea-biscuits so they stop headbutting the sluice-post till you're back.
    - [end scene]
- [script]
- **Harbour Pilot** _(happy)_: Whoa — look who bounced right back up onto the sandbar and bumped your shins! That friendly Wailmer wants to sail with you — take these Lure Balls from the quay box, too!
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_WAILMER_TIDE, :after)`)

- **Harbour Pilot** _(happy)_: Channel's clear and the manual crank's greased fresh. Pod still blows a double spout past the pier whenever the tide turns right.

#### The Hearth in the Whiteout (`IS_YUKI_HEARTH`)

*Chapter 11 · Rimeholt Guide, Rimeholt Snowfield (map 300) · rank 3 · 3 points · unlock `badges >= 9`*

Investigate the Froslass Yuki-onna myth on Lake Rime — discovering a grieving spirit freezing footprints only to steer travellers away from thin crevasses.

**Quest log steps:** `ask`: Follow the frosted footprints along Lake Rime's ridge and kindle a warm hearth-lantern.

**Reward:** DAWNSTONE, ICYROCK; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:IS_YUKI_HEARTH, :offer)`)

- [script]
- **Anja** _(neutral)_: Easy, Mamoswine — plant your tusks into the squall so the wind doesn't peel our hides off. Look at those frosted boot-tracks on Lake Rime's ridge, \PN.
- **Anja** _(sad)_: Old Isenmar stories call Froslass the Snow-Woman who freezes lost climbers into trophies. Only I checked every survivor she turned back last winter — every single one was two paces from a hidden ice-crevasse.
- **Anja** _(sad)_: I let the Directorate's heating Lattices crack this lake's bones to keep Rimeholt's cribs warm, and it took a grieving ghost in a whiteout to mark the rotten ice I wouldn't admit was there. Help me light a proper hearth-lantern on the cairn?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:IS_YUKI_HEARTH, :resolve)`)

- **CHOICE:** **Anja**: Gale's biting straight through my wool. How do we kindle the cairn?
  - > Shield the lantern wick beside Mamoswine's flank until it catches bright.
    - [se]
    - [script]
    - **Anja** _(surprised)_: There — amber flame steady against the whiteout! Look past the drift: the Froslass halted five paces off, frost chiming off her sash like glass wind-chimes.
    - **Anja** _(happy)_: She's tracing the safe ridge line with one pale sleeve, then bowing once to our lantern. Not a monster — just a sentinel who lost somebody to the ice long ago.
  - > Trace the safe crossing stones beside her frosted footprints first.
    - [se]
    - [script]
    - **Anja** _(neutral)_: Every single frozen step curves clean around the hollow blue ice... You read her warning before the flame even caught.
    - **Anja** _(happy)_: Look at that — she drifted right up to the cairn and stilled the wind around our match with a single cool breath.
  - > Let's wait a minute for the gust to drop.
    - **Anja** _(neutral)_: Smart — never fight a Lake Rime squall head-on. Mamoswine and I will hold the lee side till you're ready.
    - [end scene]
- [script]
- **Anja** _(happy)_: Look on the top cairn stone where she bowed: a Dawn Stone and an Icy Rock set neat as an offering. Take both, \PN. Not every ghost in Velmora means harm — some are just trying to keep the living off thin ice.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:IS_YUKI_HEARTH, :after)`)

- **Anja** _(happy)_: Ridge cairn's still burning steady above Lake Rime, and not one climber's slipped into a crevasse since. Mamoswine even greets the Froslass with a rumble on evening patrol.

#### Cliff Rescue (`ER_C03_8`)

*Chapter 3 · Gullcry Rescuer, Gullcry Cliffs (map 561) · rank 1 · 1 points · unlock `badges >= 2`*

Bring the rescuer 4 Great Balls.

**Quest log steps:** `ask`: Bring the rescuer 4 Great Balls.

**Reward:** $600, EXPCANDYS x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C03_8, :offer)`)

- **Gullcry Rescuer** _(neutral)_: Gullcry gales whip young Pokémon clean off the sea-stacks, and I need sturdy Great Balls to snag 'em before the surf hits.
- **Gullcry Rescuer** _(neutral)_: Could you bring me 4 Great Balls before the evening squall blows in?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gullcry Rescuer** _(neutral)_: Right on—four Great Balls, and I'll hold the rope-post right here.
  - > Not now.
    - **Gullcry Rescuer** _(neutral)_: Fair enough. Hope the gulls keep their claws tight till then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C03_8, :turnin)`)

- [if `item_qty(:GREATBALL) >= 4`]
  - [hand over GREATBALL]
  - **Gullcry Rescuer** _(neutral)_: Four Great Balls—solid steel grip for rough Isenmar winds! Take your share, friend!
  - [quest complete]
- [else]
  - **Gullcry Rescuer** _(neutral)_: Still chasing those 4 Great Balls? Grab four at a Poké Mart before the next gale hits.

**Scene `after`** (event: `pf_quest_run(:ER_C03_8, :after)`)

- **Gullcry Rescuer** _(neutral)_: Snagged a tumbling Wingull off a sheer drop yesterday. Bit my thumb to say thanks.

#### Shocked Sentries (`ER_C10_1`)

*Chapter 10 · Icewall Gate Guard, Rimeholt - Icewall Gate (map 303) · rank 1 · 1 points · unlock `badges >= 9`*

Bring the guard 3 Paralyze Heals.

**Quest log steps:** `ask`: Bring the guard 3 Paralyze Heals.

**Reward:** $1650, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C10_1, :offer)`)

- **Icewall Gate Guard** _(neutral)_: Wild Electric-types dart past Icewall Gate and lock our sentry-Pokémon stiff in the drifts. Bad enough freezing without static!
- **Icewall Gate Guard** _(neutral)_: Could you bring me 3 Paralyze Heals for the gate-house rack?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Icewall Gate Guard** _(neutral)_: Good grit! Three Paralyze Heals—I'll keep stamping boots right here till you're back.
  - > Not now.
    - **Icewall Gate Guard** _(neutral)_: Fine—hope the next static spark hits someone else's helmet.

**Scene `turnin`** (event: `pf_quest_run(:ER_C10_1, :turnin)`)

- [if `item_qty(:PARALYZEHEAL) >= 3`]
  - [hand over PARALYZEHEAL]
  - **Icewall Gate Guard** _(neutral)_: Three Paralyze Heals—watch our hounds shake off the static straight away! Here's your coin!
  - [quest complete]
- [else]
  - **Icewall Gate Guard** _(neutral)_: Still missing those 3 Paralyze Heals? Grab three at a Poké Mart next time you warm up inside.

**Scene `after`** (event: `pf_quest_run(:ER_C10_1, :after)`)

- **Icewall Gate Guard** _(neutral)_: Wrapped our gate chains in dry wool too. Those cheeky sparks haven't slowed a patrol since.

#### A Leaping Bug (`ER_C10_2`)

*Chapter 10 · Sinking Quarter Scholar, Rimeholt - Sinking Quarter (map 309) · rank 1 · 1 points · unlock `badges >= 9`*

Show the scholar a Lokix.

**Quest log steps:** `ask`: Show the scholar a Lokix.

**Reward:** $1650, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C10_2, :offer)`)

- **Sinking Quarter Scholar** _(neutral)_: I'm calculating spring-tension biomechanics in Rimeholt, and every treatise claims a Lokix can clear a timber warehouse roof in a single bound.
- **Sinking Quarter Scholar** _(neutral)_: Could you show me a Lokix so I can study those folded hind legs?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Sinking Quarter Scholar** _(neutral)_: Splendid! Bring a Lokix down to the Sinking Quarter—mind the icy flagstones!
  - > Not now.
    - **Sinking Quarter Scholar** _(neutral)_: Back to sketching grasshoppers in frost-stiff ink, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C10_2, :turnin)`)

- [if `party_has(:LOKIX)`]
  - **Sinking Quarter Scholar** _(neutral)_: The tendon leverage on those shins is pure poetry! Here's your research grant—well earned!
  - [quest complete]
- [else]
  - **Sinking Quarter Scholar** _(neutral)_: No Lokix with you yet? Keep searching the wilds—they're unmistakable once they unfold.

**Scene `after`** (event: `pf_quest_run(:ER_C10_2, :after)`)

- **Sinking Quarter Scholar** _(neutral)_: My Lokix paper's already drawing letters from Zenith engineers. Truly leaps off the page!

#### Rations for the Market (`ER_C10_3`)

*Chapter 10 · Bailey Quartermaster, Whalebone Keep - Bailey (map 305) · rank 1 · 1 points · unlock `badges >= 9`*

Take the quartermaster's rations to the Sled Market.

**Quest log steps:** `ask`: Take the quartermaster's rations to the Sled Market. · `report`: Tell Bailey Quartermaster it was delivered.

**Reward:** $1650, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C10_3, :offer)`)

- **Bailey Quartermaster** _(neutral)_: Sled Market drivers need smoked rations for the northern ice-haul, and Whalebone Keep's own runners are busy clearing drifts.
- **Bailey Quartermaster** _(neutral)_: Could you haul these ration crates down to the Sled Trader in Rimeholt's Sled Market?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Bailey Quartermaster** _(neutral)_: Stout work! Deliver 'em to the Sled Trader down in Rimeholt's Sled Market.
  - > Not now.
    - **Bailey Quartermaster** _(neutral)_: Right—hope the sled teams pack extra patience with their snowshoes.

**Scene `turnin`** (event: `pf_quest_run(:ER_C10_3, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Bailey Quartermaster** _(neutral)_: Rations stowed on the runners? That's how Isenmar survives winter—take your pay!
  - [quest complete]
- [else]
  - **Bailey Quartermaster** _(neutral)_: Still carrying those Keep rations? The Sled Trader's waiting down in Rimeholt's Sled Market.

**Scene `after`** (event: `pf_quest_run(:ER_C10_3, :after)`)

- **Bailey Quartermaster** _(neutral)_: Word came back the whole northern sled train cleared the ridge ahead of the blizzard.

**Scene `handoff`** (event: `pf_quest_run(:ER_C10_3, :handoff)`)

- **Sled Trader** _(neutral)_: Whalebone Keep smoked rations! That's three days' fuel over the white drifts—tell the Quartermaster skål!
- [quest step: report]

#### The Lost Seal (`ER_C10_4`)

*Chapter 10 · Harbour Thane's Clerk, Rimeholt - Thane's Harbour (map 300) · rank 1 · 1 points · unlock `badges >= 9`*

Find the Thane's seal in Snowbriar.

**Quest log steps:** `ask`: Find the Thane's seal in Snowbriar. · `report`: Bring it back to Harbour Thane's Clerk.

**Reward:** $1650, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C10_4, :offer)`)

- **Harbour Thane's Clerk** _(neutral)_: Disaster! The Thane's bronze whale-seal bounced off our sled somewhere in Snowbriar—zero harbour writs can sail unsigned!
- **Harbour Thane's Clerk** _(neutral)_: Please—comb Snowbriar and recover the Thane's seal before the ships miss tide!
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Harbour Thane's Clerk** _(neutral)_: Bless your haste! Search Snowbriar—it's solid bronze, carved with a leaping whale.
  - > Not now.
    - **Harbour Thane's Clerk** _(neutral)_: Every dockmaster in Rimeholt is going to camp on my porch by sundown...

**Scene `turnin`** (event: `pf_quest_run(:ER_C10_4, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Harbour Thane's Clerk** _(neutral)_: THE THANE'S SEAL! Dry, unchipped, and just before harbour-bell! Take this—you saved my career!
  - [quest complete]
- [else]
  - **Harbour Thane's Clerk** _(neutral)_: No sign of the Thane's bronze seal? Check along the snowy fences and lanes in Snowbriar.

**Scene `after`** (event: `pf_quest_run(:ER_C10_4, :after)`)

- **Harbour Thane's Clerk** _(neutral)_: The Thane stamped a hundred backlogged manifests in one sitting. His wrist is sore, but ships are sailing!

**Scene `found`** (event: `pf_quest_run(:ER_C10_4, :found)`)

- *Half-sunk in packed snow beside a timber rail glints a heavy bronze seal engraved with Isenmar's whale crest.*
- [quest step: report]

#### Reading the Ice (`ER_C10_5`)

*Chapter 10 · Harbour Seer, Rimeholt - Thane's Harbour (map 300) · rank 1 · 1 points · unlock `badges >= 9`*

Show the seer a Psychic-type Pokémon.

**Quest log steps:** `ask`: Show the seer a Psychic-type Pokémon.

**Reward:** $1650, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C10_5, :offer)`)

- **Harbour Seer** _(neutral)_: The sea-ice off Thane's Harbour is singing in strange hairline fractures I can't read by lantern alone—one wrong thaw and three berths buckle.
- **Harbour Seer** _(neutral)_: Bring a Psychic-type Pokémon so we can sense the deep stress-lines together?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Harbour Seer** _(neutral)_: Wise heart. Return with any Psychic-type and we'll listen to the ice.
  - > Not now.
    - **Harbour Seer** _(neutral)_: Then I shall listen with bare ears until the harbour groans.

**Scene `turnin`** (event: `pf_quest_run(:ER_C10_5, :turnin)`)

- [if `party_has_type(:PSYCHIC)`]
  - **Harbour Seer** _(neutral)_: There—feel the deep ring beneath the crust! Thick solid keel clear till April! Take this with my thanks!
  - [quest complete]
- [else]
  - **Harbour Seer** _(neutral)_: No Psychic-type walking beside you yet? Bring one by so we can read the harbour ice!

**Scene `after`** (event: `pf_quest_run(:ER_C10_5, :after)`)

- **Harbour Seer** _(neutral)_: Not one berth cracked through the midwinter gales. The harbour captains sleep easier now.

#### Lost in the Ice Caves (`ER_C10_6`)

*Chapter 10 · Net Row Climber, Rimeholt - Net Row (map 314) · rank 1 · 1 points · unlock `badges >= 9`*

Bring the climber 3 Escape Ropes.

**Quest log steps:** `ask`: Bring the climber 3 Escape Ropes.

**Reward:** $1650, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C10_6, :offer)`)

- **Net Row Climber** _(neutral)_: Every frost-cavern outside Rimeholt twists into identical blue ice mirrors—took me four freezing hours to backtrack my own bootprints yesterday.
- **Net Row Climber** _(neutral)_: Could you fetch me 3 Escape Ropes before I try the deep fissures again?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Net Row Climber** _(neutral)_: Smart gear saves frostbit toes! Three Escape Ropes—I'll be tightening my crampons right here.
  - > Not now.
    - **Net Row Climber** _(neutral)_: Alright—guess I'll tie red yarn to stalagmites till you return.

**Scene `turnin`** (event: `pf_quest_run(:ER_C10_6, :turnin)`)

- [if `item_qty(:ESCAPEROPE) >= 3`]
  - [hand over ESCAPEROPE]
  - **Net Row Climber** _(neutral)_: Three crisp Escape Ropes! Now I can chart the deep blue vents without becoming a glacier statue—here!
  - [quest complete]
- [else]
  - **Net Row Climber** _(neutral)_: Still need those 3 Escape Ropes? Any Poké Mart keeps 'em coiled right by the Repels.

**Scene `after`** (event: `pf_quest_run(:ER_C10_6, :after)`)

- **Net Row Climber** _(neutral)_: Mapped two hidden crystal grottos yesterday and popped straight back out on a single rope!

#### The Bone-Keeper (`ER_C10_7`)

*Chapter 10 · Icewall Gate Archaeologist, Rimeholt - Icewall Gate (map 303) · rank 1 · 1 points · unlock `badges >= 9`*

Show the archaeologist a Marowak.

**Quest log steps:** `ask`: Show the archaeologist a Marowak.

**Reward:** $1650, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C10_7, :offer)`)

- **Icewall Gate Archaeologist** _(neutral)_: Dug up ancient bones beside Icewall Gate—lore says a Marowak can tell true relic-bone from plain sea-drift in one tap!
- **Icewall Gate Archaeologist** _(neutral)_: Could you show me a Marowak to test my excavation?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Icewall Gate Archaeologist** _(neutral)_: Extraordinary! Bring a Marowak right back to Icewall Gate whenever you catch one.
  - > Not now.
    - **Icewall Gate Archaeologist** _(neutral)_: I'll keep brushing frost off the bone-bed gently until then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C10_7, :turnin)`)

- [if `party_has(:MAROWAK)`]
  - **Icewall Gate Archaeologist** _(neutral)_: Listen to that solemn little tap—it bowed to the relics! Centuries older than Rimeholt itself! Take this!
  - [quest complete]
- [else]
  - **Icewall Gate Archaeologist** _(neutral)_: No Marowak yet? Try arid ridges and bone-strewn crags—they never stray far from stone.

**Scene `after`** (event: `pf_quest_run(:ER_C10_7, :after)`)

- **Icewall Gate Archaeologist** _(neutral)_: The Rimeholt hall mounted those bones under glass. Half the schoolchildren come daily to stare!

#### Tools for the Market (`ER_C10_8`)

*Chapter 10 · Keep Blacksmith, Whalebone Keep - Bailey (map 305) · rank 1 · 1 points · unlock `badges >= 9`*

Take the blacksmith's sled-runners to the Sled Market.

**Quest log steps:** `ask`: Take the blacksmith's sled-runners to the Sled Market. · `report`: Tell Keep Blacksmith it was delivered.

**Reward:** $1650, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C10_8, :offer)`)

- **Keep Blacksmith** _(neutral)_: Just tempered a mirror-slick pair of ash-and-steel sled runners for the Sled Market Racer—if I haul 'em down myself my forge fire goes cold.
- **Keep Blacksmith** _(neutral)_: Mind lugging these runners down to the Sled Market Racer in Rimeholt's Sled Market?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Keep Blacksmith** _(neutral)_: Fine shoulders! Take 'em straight to the Sled Market Racer in Rimeholt's Sled Market.
  - > Not now.
    - **Keep Blacksmith** _(neutral)_: Fair enough—hope they don't lose tomorrow's ice-cup on rusty iron.

**Scene `turnin`** (event: `pf_quest_run(:ER_C10_8, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Keep Blacksmith** _(neutral)_: Runners bolted on tight? Bet they'll shave twenty seconds off the ridge run—here's your share!
  - [quest complete]
- [else]
  - **Keep Blacksmith** _(neutral)_: Still carrying those fresh sled runners? Drop 'em with the Sled Market Racer in Rimeholt's Sled Market.

**Scene `after`** (event: `pf_quest_run(:ER_C10_8, :after)`)

- **Keep Blacksmith** _(neutral)_: Won the harbour sprint by three sled-lengths! Now every racer in Rimeholt wants my steel.

**Scene `handoff`** (event: `pf_quest_run(:ER_C10_8, :handoff)`)

- **Sled Market Racer** _(neutral)_: Mirror-ground Whalebone steel! We'll leave half the harbour eating snow-spray—tell the smith skål!
- [quest step: report]

#### The Lost Compass (`ER_C10_9`)

*Chapter 10 · Sinking Quarter Sailor, Rimeholt - Sinking Quarter (map 309) · rank 1 · 1 points · unlock `badges >= 9`*

Find the sailor's compass in the Hoarwood.

**Quest log steps:** `ask`: Find the sailor's compass in the Hoarwood. · `report`: Bring it back to Sinking Quarter Sailor.

**Reward:** $1650, EXPCANDYL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C10_9, :offer)`)

- **Sinking Quarter Sailor** _(neutral)_: Cut through The Hoarwood on a short-cut home to the Sinking Quarter, tripped on frost-root, and lost my brass pocket-compass in the drifts.
- **Sinking Quarter Sailor** _(neutral)_: Can't steer through Isenmar whiteouts blind. Could you search The Hoarwood for it?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Sinking Quarter Sailor** _(neutral)_: Fair winds to you! Check the frozen puddles and trails through The Hoarwood.
  - > Not now.
    - **Sinking Quarter Sailor** _(neutral)_: Then my skiff stays iced to the piling till the spring thaw.

**Scene `turnin`** (event: `pf_quest_run(:ER_C10_9, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Sinking Quarter Sailor** _(neutral)_: Still swings true to the pole! You just gave an old sea-dog his eyes back—take this!
  - [quest complete]
- [else]
  - **Sinking Quarter Sailor** _(neutral)_: No brass compass yet? Keep an eye on the icy hollows out in The Hoarwood.

**Scene `after`** (event: `pf_quest_run(:ER_C10_9, :after)`)

- **Sinking Quarter Sailor** _(neutral)_: Sailed clean out to the outer skerries in thick fog yesterday and hit the cove dead-centre!

**Scene `found`** (event: `pf_quest_run(:ER_C10_9, :found)`)

- *Locked inside a thin glaze of puddle-ice gleams a dented brass sailor's compass, its blued needle still quivering north.*
- [quest step: report]

#### A Sand-Digger (`ER_C11_1`)

*Chapter 11 · Anchorhold Trader, Anchorhold (map 730) · rank 1 · 1 points · unlock `badges >= 10`*

Show the trader a Sandshrew.

**Quest log steps:** `ask`: Show the trader a Sandshrew.

**Reward:** $1800, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C11_1, :offer)`)

- **Anchorhold Trader** _(neutral)_: Coastal gales blow ankle-deep grit clean under my Anchorhold warehouse doors every night. Folk swear a Sandshrew clears ten bushels an hour!
- **Anchorhold Trader** _(neutral)_: Could you show me a Sandshrew so I can inspect those digging claws?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Anchorhold Trader** _(neutral)_: Splendid! Bring a Sandshrew by my depot whenever you catch one.
  - > Not now.
    - **Anchorhold Trader** _(neutral)_: Back to pushing a worn cedar broom till my wrists give out, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C11_1, :turnin)`)

- [if `party_has(:SANDSHREW)`]
  - **Anchorhold Trader** _(neutral)_: Curved like forged mattocks—and zero grit left on its paws! Sold! Here's your scout's pay!
  - [quest complete]
- [else]
  - **Anchorhold Trader** _(neutral)_: No Sandshrew yet? Check dry flats or sandy fringes—they curl tight when startled.

**Scene `after`** (event: `pf_quest_run(:ER_C11_1, :after)`)

- **Anchorhold Trader** _(neutral)_: Partnered with a lively Sandshrew of my own. Floorboards shine clean enough to eat salt-cod off!

#### The Lost Ledger (`ER_C11_3`)

*Chapter 11 · Rime Keep Steward, Skaldfast - Rime Keep (map 922) · rank 1 · 1 points · unlock `badges >= 10`*

Find the steward's ledger in the Lower Gantries.

**Quest log steps:** `ask`: Find the steward's ledger in the Lower Gantries. · `report`: Bring it back to Rime Keep Steward.

**Reward:** $1800, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C11_3, :offer)`)

- **Rime Keep Steward** _(neutral)_: Tore my pocket in Skyreach's Lower Gantries, and Rime Keep's whole treasury ledger dropped clean onto the iron catwalks!
- **Rime Keep Steward** _(neutral)_: Every single silver mark of Skaldfast's accounts is inside. Could you search Skyreach's Lower Gantries for it?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Rime Keep Steward** _(neutral)_: Bless your nerve! Check the catwalks of Skyreach's Lower Gantries—thick dark leather binding.
  - > Not now.
    - **Rime Keep Steward** _(neutral)_: If the Thane asks for the audit tonight, tell him I fell off the glacier.

**Scene `turnin`** (event: `pf_quest_run(:ER_C11_3, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Rime Keep Steward** _(neutral)_: Not a single ink column smeared! Every silver piece still balances! Take this with my deepest gratitude!
  - [quest complete]
- [else]
  - **Rime Keep Steward** _(neutral)_: No leather ledger yet? Scout the iron walkways of Skyreach's Lower Gantries.

**Scene `after`** (event: `pf_quest_run(:ER_C11_3, :after)`)

- **Rime Keep Steward** _(neutral)_: Closed the quarter's books to the exact copper—first spotless balance sheet Rime Keep's seen in four winters!

**Scene `found`** (event: `pf_quest_run(:ER_C11_3, :found)`)

- *Snagged against a riveted wind-brace lies a heavy leather-bound ledger, damp with cloud-mist yet every page legible.*
- [quest step: report]

### The Prize Exchange

#### Form 7-B (`ZE_FORM_7B`)

*Chapter 1 · Grant Kiosk P-3NNY, the Quarantine Customs Hall, Ferrow's Landing (map 108) · rank 1 · 2 points · unlock `switch(103)`*

CALL FOR PROPOSALS #0001: DISPOSAL OF UNCLAIMED LIVESTOCK, CRATE 7-B. BOUNTY: $500.

**Quest log steps:** `ask`: Read Crate 7-B's paperwork at the customs kiosk. · `stamps`: Form 7-C (adoption) needs three stamps: Tidewatch Station, the Dockmaster, and the customs duty officer. · `warm`: The Charcadet in Crate 7-B is freezing. Take it up to the lighthouse lamp. Hesper keeps it there until you hold two badges.

**Reward:** disposed: $500, MERIDIAN+1; adopted: POTION x2; +2 pts. **Touches:** Directorate standing (+1 if you sign the disposal form); the Charcadet is collected after Badge 2.

**Scene `offer`** (event: `pf_quest_run(:ZE_FORM_7B, :offer)`)

- [stage] A brass kiosk by the scanner gates. Inside the glass, a Rotom has made itself at home in the ticket machine.
- **P-3NNY** _(happy)_: WELCOME TO THE PRIZE EXCHANGE. I AM GRANT KIOSK P-3NNY. YOU MAY CALL ME PENNY. MOST PEOPLE CALL ME 'THE MACHINE'.
- **P-3NNY** _(neutral)_: CALL FOR PROPOSALS #0001: DISPOSAL OF UNCLAIMED LIVESTOCK, CRATE 7-B.
- **P-3NNY** _(neutral)_: THE OWNER WAS ON THE WRONG SIDE OF THE BORDER WHEN IT CLOSED. THE CRATE WILL BE SHIPPED BACK. NOBODY IS THERE TO RECEIVE IT.
- **P-3NNY** _(happy)_: BOUNTY: $500. PLEASE SIGN FORM 7-B.
- *Under the kiosk, a stencilled crate shivers. Through the slats, two small flames flicker, very low.*
- **CHOICE:** Form 7-B?
  - > Sign it.
    - **P-3NNY** _(happy)_: FORM 7-B ACCEPTED. THANK YOU FOR YOUR EFFICIENCY.
    - *A Directorate tech wheels the crate away. As it passes, she murmurs: "I'll make sure it's somewhere warm. Somewhere."*
    - [quest accepted]
    - [quest complete: disposed]
  - > Are there other forms?
    - **P-3NNY** _(neutral)_: FORM 7-C: ADOPTION OF UNCLAIMED LIVESTOCK. REQUIRES THREE STAMPS: RESEARCH, LIVESTOCK AND CUSTOMS.
    - **P-3NNY** _(neutral)_: PROCESSING TIME: SIX TO EIGHT WEEKS.
    - **P-3NNY** _(happy)_: I AM JOKING. I HAVE BEEN PROGRAMMED WITH ONE (1) JOKE. THAT WAS IT.
    - [quest accepted]
    - [quest step: stamps]
  - > Walk away.

**Scene `stamp_larch`** (event: `pf_quest_run(:ZE_FORM_7B, :stamp_larch)`)

- [if `quest_flag(:SELF, :larch)`]
  - **Larch** _(neutral)_: I've stamped it. Go.
  - [end scene]
- **Larch** _(angry)_: A Charcadet. In a crate. In a sea fog. Who signs these things?
- **Larch** _(neutral)_: Research stamp. Here. It's the station seal. It's also the lid of the teapot. Don't ask.
- [continue: stamp_check]

**Scene `stamp_dock`** (event: `pf_quest_run(:ZE_FORM_7B, :stamp_dock)`)

- [if `quest_flag(:SELF, :dock)`]
  - [end scene]
- **Dockmaster** _(neutral)_: Livestock, arriving? Arriving. Something's arriving.
- [stage] He stamps the form with great ceremony, three times, to be sure.
- **Dockmaster** _(happy)_: First arrival I've stamped since the ferries stopped.
- [continue: stamp_check]

**Scene `stamp_customs`** (event: `pf_quest_run(:ZE_FORM_7B, :stamp_customs)`)

- [if `quest_flag(:SELF, :customs)`]
  - [end scene]
- **Customs officer** _(deadpan)_: Form 7-C? Nobody files 7-C. 7-C is the form we keep so we can say there's a form.
- **CHOICE:** Convince the officer.
  - > Ask nicely.
    - **Customs officer** _(neutral)_: ...Fine. You asked nicely. Nobody asks nicely in customs.
  - > It'll freeze to death.
    - **Customs officer** _(sad)_: ...Yeah. Yeah, it will. Give it here.
  - > Penny said I could.
    - **Customs officer** _(deadpan)_: The machine said. Wonderful. Now I've got to stamp it or explain myself to a ticket dispenser.
- [continue: stamp_check]

**Scene `stamp_check`** (event: `pf_quest_run(:ZE_FORM_7B, :stamp_check)`)

- [if `quest_flag(:SELF, :larch) && quest_flag(:SELF, :dock) && quest_flag(:SELF, :customs)`]
  - *Three stamps. You take Form 7-C back to the kiosk.*
  - **P-3NNY** _(happy)_: FORM 7-C ACCEPTED. CRATE 7-B RELEASED TO APPLICANT. ADVISORY: CONTENTS ARE COLD.
  - **P-3NNY** _(neutral)_: ADVISORY, UNOFFICIAL: THE LIGHTHOUSE LAMP IS THE WARMEST PLACE IN FERROW'S LANDING. I HAVE A THERMAL MAP. I HAVE NOTHING ELSE TO DO.
  - [quest step: warm]

**Scene `warm`** (event: `pf_quest_run(:ZE_FORM_7B, :warm)`)

- [stage] The lighthouse lamp room. Hesper Vane is polishing the lens. She does not turn round.
- **Hesper** _(angry)_: Out.
- *You set the crate down by the lamp. The two small flames inside it sway toward the light.*
- **Hesper** _(deadpan)_: ...Put it nearer, then. Not touching the lens. Nobody touches the lens.
- **Hesper** _(neutral)_: Fire-types used to winter up here when I was a girl. The lamp was better company than most people.
- *The flames climb, steadier, brighter. Something in the crate sits up and looks at you.*
- [if `badges >= 12`]
  - **Hesper** _(neutral)_: It's walking about on its own now. Been sitting by my lens every night, watching the road you went down.
  - **Hesper** _(angry)_: Now take it and go. And shut the door. You're letting the warm out.
  - [receive Charcadet Lv 18 (FLAMEBODY)]
  - [quest complete: adopted]
- [else]
  - **Hesper** _(deadpan)_: It'll not last a day on the coast road in this fog. It stays by the lamp till it can walk on its own.
  - **Hesper** _(angry)_: Come back when you've twelve of those badges rattling in your pocket. Not before. And shut the door.
  - *(Hesper will keep the Charcadet by the lamp until you hold twelve badges.)*

#### Field Survey: Coastal (`ZE_FIELD_SURVEY`)

*Chapter 2 · Grant Kiosk P-3NNY, any P-3NNY kiosk (Ferrow's Landing, Saltmere, Ebbmouth) (map 108) · rank 1 · 2 points · unlock `switch(103) or (switch(195) and var(150) >= 3)`*

CALL FOR PROPOSALS #0002: RECORD BATTLES ON THREE (3) DIFFERENT FIELDS. DATA IS THE CURRENCY OF THE FUTURE. SO IS CURRENCY.

**Quest log steps:** `ask`: Battle on three different fields (your Field Notes count them), then report to any P-3NNY kiosk.

**Reward:** EXPCANDYS x3; +2 pts. **Touches:** Field Notes (fields_seen).

**Scene `report`** (event: `pf_quest_run(:ZE_FIELD_SURVEY, :report)`)

- [if `fields_seen >= 3`]
  - **P-3NNY** _(happy)_: DATA RECEIVED. THREE FIELDS. THE REGISTRY THANKS YOU. THE REGISTRY HAS NEVER THANKED ANYONE BEFORE. THIS IS NEW.
  - [quest complete]
- [else]
  - **P-3NNY** _(neutral)_: DATA INSUFFICIENT. PLEASE BATTLE ON MORE FIELDS. THE COAST, THE STAGE, THE FOREST. ANYWHERE THAT IS NOT HERE.

#### The Lattice Hums Wrong (`ZE_LATTICE_HUM`)

*Chapter 4 · Grant Kiosk P-3NNY/2, the tidal Lattice station, Ebbmouth (map 160) · rank 1 · 3 points · unlock `badges >= 2 && var(102) >= 4`*

CALL FOR PROPOSALS #0003: ACOUSTIC SURVEY OF THE EBBMOUTH TIDAL LATTICE DURING 'STUTTER EVENTS'. RECORDER PROVIDED.

**Quest log steps:** `ask`: Record the Lattice's hum at the three mill-wheels on the Ebb (the upper wheel, the Guild wheel, the Mill Quay wheel). · `choose`: You have three recordings. Decide who gets the data.

**Reward:** $300; meridian: $1500, MERIDIAN+1; guild: MARISOL+1; larch: EXPCANDYS x2; +3 pts. **Touches:** Directorate standing or Marisol bond, depending on who gets the recordings (foreshadows Larch's tide data in Ch4).

**Scene `offer`** (event: `pf_quest_run(:ZE_LATTICE_HUM, :offer)`)

- **P-3NNY** _(happy)_: HELLO AGAIN. I AM P-3NNY/2. I AM NOT THE SAME KIOSK. I HAVE BEEN TOLD TO SAY THAT.
- **P-3NNY** _(neutral)_: THE LATTICE MAKES A SOUND WHEN THE RIVER STUTTERS. THE DIRECTORATE WOULD LIKE TO KNOW WHAT SOUND. FOR SCIENCE. AND FOR LIABILITY.
- **CHOICE:** Take the recorder?
  - > Take it.
    - [quest accepted]
    - **P-3NNY** _(happy)_: PLEASE DO NOT DROP IT IN THE RIVER. THE RIVER HAS ENOUGH PROBLEMS.
  - > Not now.

**Scene `wheel_upper`** (event: `pf_quest_run(:ZE_LATTICE_HUM, :wheel_upper)`)

- [if `quest_flag(:SELF, :upper)`]
  - [end scene]
- *The upper mill-wheel groans to a stop mid-turn. Under the silence: a low electric whine from the river-mouth pylons.*
- [continue: recorded]

**Scene `wheel_guild`** (event: `pf_quest_run(:ZE_LATTICE_HUM, :wheel_guild)`)

- [if `quest_flag(:SELF, :guild)`]
  - [end scene]
- *The Guild wheel stops. The dockworkers hold their breath. The whine rises, then drops, like something drinking.*
- [continue: recorded]

**Scene `wheel_quay`** (event: `pf_quest_run(:ZE_LATTICE_HUM, :wheel_quay)`)

- [if `quest_flag(:SELF, :quay)`]
  - [end scene]
- *The Mill Quay wheel stops dead. The recorder's needle jumps at the exact moment the whine peaks.*
- [continue: recorded]

**Scene `recorded`** (event: `pf_quest_run(:ZE_LATTICE_HUM, :recorded)`)

- [if `quest_count(:SELF, :recordings) >= 3`]
  - *Three recordings. The stutters and the whine line up every time. You don't know what that means. Someone will.*
  - [quest step: choose]

**Scene `choose`** (event: `pf_quest_run(:ZE_LATTICE_HUM, :choose)`)

- **P-3NNY** _(neutral)_: PLEASE SELECT A RECIPIENT. ALL RECIPIENTS ARE EQUALLY VALUED.
- **P-3NNY** _(neutral)_: (THE DIRECTORATE IS MORE EQUALLY VALUED.)
- **CHOICE:** Who gets the recordings?
  - > The Directorate, through the kiosk.
    - **P-3NNY** _(happy)_: TRANSMITTED. A BONUS HAS BEEN APPLIED. NOBODY WILL LISTEN TO THEM, PROBABLY.
    - [quest complete: meridian]
  - > The Ebb Guild.
    - *You take the recorder to the Guild hall. Marisol listens to all three, very still.*
    - **Marisol** _(angry)_: It drinks. When the river stops, it's drinking. Pick one, kid. I know which I'd pick.
    - [quest complete: guild]
  - > Professor Larch, by Gale Post.
    - *You post the recordings to Tidewatch Station.*
    - *A reply comes back by the next Gale Post: "I had this already. Thank you. Please stop doing my job. - I.L."*
    - [quest complete: larch]

#### Off the Beat (`ZE_OCTAVE_OFF_BEAT`)

*Chapter 5 · Grant Kiosk P-3NNY / Cadence of the Octave, the Lowlight steps, Lumen City (map 181) · rank 1 · 3 points · unlock `badges >= 3`*

CALL FOR PROPOSALS #0031: NOISE COMPLIANCE, LOWLIGHT BLOCK 9. A STREET DRUMMER'S JOLTEON BLACKS OUT THE BLOCK. BOUNTY: $800.

**Quest log steps:** `ask`: Find the drummer on the Lowlight steps. · `junctions`: Cadence's Jolteon syncs to her drumming, and the Lattice syncs to it. Shift the three Lattice junction boxes on Block 9 off her beat. · `duel`: The block stayed lit. Cadence wants to play it out properly.

**Reward:** $800, CELLBATTERY x2; unknown: RES+1; fault: $800, MERIDIAN+1; +3 pts. **Touches:** The Octave: Cadence (3 of 8 in gym order); Directorate standing if you file it as a Lattice fault.

**Scene `offer`** (event: `pf_quest_run(:ZE_OCTAVE_OFF_BEAT, :offer)`)

- [stage] The Lowlight steps after dark. A woman in a cut-down Choir robe drums on a stack of paint tins, fast, in fours. A Jolteon bristles beside her in time. Every fourth beat, the streetlamps on the block flicker.
- **Cadence** _(deadpan)_: If you're from the Directorate, I've got a permit. If you're not, I haven't got a permit.
- **Cadence** _(neutral)_: Cadence. Octave. Yes, that Octave. The Choir pays in hymns. The Directorate pays in money. I tune their Lattice junctions on nights. Guess which one buys noodles.
- **Cadence** _(sad)_: Snare picks up my beat and the Lattice picks up Snare. One-two-three-four, blackout. They've posted a bounty on 'the source'. The source is me.
- **CHOICE:** Help Cadence?
  - > How do we fix it?
    - **Cadence** _(neutral)_: Three junction boxes on this block. They're tuned to a four-count, because some engineer liked a four-count. Shift each one off the beat and Snare can't drive them.
    - **Cadence** _(deadpan)_: I'd do it myself but I'm the source. They'd notice the source fiddling with the junctions.
    - [quest accepted]
    - [quest step: junctions]
  - > Not tonight.
    - **Cadence** _(deadpan)_: Nobody's ever free tonight. That's why it's always tonight.

**Scene `junction`** (event: `pf_quest_run(:ZE_OCTAVE_OFF_BEAT, :junction)`)

- [stage] A brass Lattice junction box, humming. A dial on the front ticks in fours, exactly in time with Cadence's drumming.
- *You turn the dial to a three-count. The hum stumbles and finds a new, lopsided rhythm. Down the steps, Snare's fur settles a little.*
- [if `quest_count(:SELF, :shifted) >= 3`]
  - [stage] Cadence plays a long roll. Snare crackles. The streetlamps stay on.
  - **Cadence** _(happy)_: Ha. Listen to that. It's terrible. It's the best thing I've ever heard.
  - [quest step: duel]
  - [continue: duel]

**Scene `duel`** (event: `pf_quest_run(:ZE_OCTAVE_OFF_BEAT, :duel)`)

- **Cadence** _(neutral)_: Snare's never been allowed to go flat out on this block. Let's find out what it's got. One, two, three, four.
- [trainer battle] OCTAVE_SINGER Cadence (v50) on `:NEON_GRID`
  - on won:
    - **Cadence** _(happy)_: Off the beat. Mine, not yours. Again tomorrow?
    - **Cadence** _(neutral)_: P-3NNY still wants a report on 'the source'. Your name, your report.
    - **CHOICE:** File the report as...
      - > 'Source unknown.'
        - **P-3NNY** _(neutral)_: REPORT FILED: SOURCE UNKNOWN. BOUNTY WITHHELD. THE REGISTRY IS DISAPPOINTED. THE REGISTRY WILL LIVE.
        - [the Octave remembers that you helped Cadence: the gauntlet order]
        - [quest complete: unknown]
      - > 'A Lattice tuning fault.'
        - **P-3NNY** _(happy)_: REPORT FILED: TUNING FAULT, BLOCK 9. THE DIRECTORATE WILL CORRECT IT. BOUNTY RELEASED.
        - **Cadence** _(deadpan)_: They'll send someone to fix it. It'll be me. On nights. Fine.
        - [the Octave remembers that you helped Cadence: the gauntlet order]
        - [quest complete: fault]
  - on lost:
    - **Cadence** _(deadpan)_: Off your beat, that. Come back when you've got one.

**Scene `after`** (event: `pf_quest_run(:ZE_OCTAVE_OFF_BEAT, :after)`)

- **Cadence** _(neutral)_: Snare still drums. The lamps don't. Best of both.

**Scene `after_shatter`** (event: `pf_quest_run(:ZE_OCTAVE_OFF_BEAT, :after_shatter)`)

- [stage] The Concourse, after the blackout. Cadence sits on an upturned paint tin by the lift-grilles, not drumming. Her Jolteon lies across her feet.
- **Cadence** _(sad)_: Block 9's dark now. All of it. The junctions went to glass with everything else.
- **Cadence** _(neutral)_: Snare hasn't sparked since that night. I want to hear it go flat out once, somewhere the lights can take it.
- [if `!quest_active(:SELF)`]
  - [quest accepted]
- [quest step: duel]
- [continue: duel]

#### Return to Sender (`ZE_RETURN_TO_SENDER`)

*Chapter 16 · Postmaster Halloran, Gale Post Hall, Skyreach (map 325) · rank 1 · 2 points · unlock `badges >= 14`*

CALL FOR PROPOSALS #0412: DEAD LETTERS, THREE (3). DELIVER BY HAND. PRIZE: ONE (1) DRAWER, CLEARED.

**Quest log steps:** `ask`: Postmaster Halloran has three dead letters for Skyreach. · `letters`: Deliver the three dead letters to their doors in Skyreach. · `return`: All three are delivered. Go back to the Postmaster.

**Reward:** PIDGEOTITE, ELECTRIUMZ; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ZE_RETURN_TO_SENDER, :offer)`)

- **Postmaster Halloran** _(deadpan)_: Three letters. No stamps. Addresses in a hand I'd call 'enthusiastic'. The Gale Post delivers everything. Eventually.
- **Postmaster Halloran** _(neutral)_: Our couriers are all flying for the war. You've got legs. And a ring, I see. Hm.
- **CHOICE:** Deliver the dead letters?
  - > I'll take them.
    - [quest accepted]
    - [quest step: letters]
    - **Postmaster Halloran** _(neutral)_: Mast Ward, the Lower Gantries, the Skybridge. Knock twice. Nobody in Skyreach answers one knock.
  - > Not today.
    - **Postmaster Halloran** _(deadpan)_: They've waited eleven years. They'll wait.

**Scene `letter`** (event: `pf_quest_run(:ZE_RETURN_TO_SENDER, :letter)`)

- *You knock twice. A hand takes the letter, then the door shuts.*
- [if `quest_count(:SELF, :letters) >= 3`]
  - [quest step: return]
  - *That's the last one.*

**Scene `return`** (event: `pf_quest_run(:ZE_RETURN_TO_SENDER, :return)`)

- **Postmaster Halloran** _(happy)_: All three! The Post thanks you. The Post also owes you a drawer.
- **Postmaster Halloran** _(neutral)_: In it: the heartstone the Post's first courier-bird wore. Odessa says it's wasted in a drawer. Odessa says that about most things in drawers.
- **Postmaster Halloran** _(neutral)_: And a sliver of Choir glass someone posted in AF 290 and never collected. It crackles when the drawer opens. Take that too, before it shorts the franking machine.
- [quest complete]

#### The Machine Wants Compliments (`ZE_FIZZBOLT`)

*Chapter 5 · a Fizzbolt vending machine, Lumen City Concourse (map 180) · rank 1 · 2 points · unlock `badges >= 3`*

A Lumen vending machine has gained sentience from the free current and only sells Fizzbolt to people who compliment it.

**Quest log steps:** `ask`: Pay the Fizzbolt machine five different compliments. It knows when you've said one before.

**Reward:** SODAPOP x6, CELLBATTERY; +2 pts. **Touches:** none (15_COMEDY: the vending quest); the free current's Rotom, one more of Lumen's.

**Scene `offer`** (event: `pf_quest_run(:ZE_FIZZBOLT, :offer)`)

- [stage] A brass-and-glass Fizzbolt machine on the Concourse, with a Rotom-shaped dent in the glass. A card is taped beside the coin slot.
- *The card reads: THIS UNIT IS UNDER OBSERVATION. PLEASE DO NOT ENCOURAGE IT. - DIRECTORATE VENDING.*
- **Fizzbolt machine** _(sad)_: Coins. Coins, coins, coins. Nobody ever says anything NICE.
- **CHOICE:** The machine is waiting.
  - > Say something nice.
    - [quest accepted]
    - [continue: compliment]
  - > Walk on.
    - **Fizzbolt machine** _(sad)_: ...Nobody ever stays, either.

**Scene `compliment`** (event: `pf_quest_run(:ZE_FIZZBOLT, :compliment)`)

- [if `quest_flag(:SELF, :sulking)`]
  - *The machine's lights are off. It's facing the wall. As much as a vending machine can face anything.*
  - *...After a while, one light flickers back on. It has decided to forgive you. Once.*
  - [end scene]
- **CHOICE:** **Fizzbolt machine**: Well? Go on.
  - > Your glass is very clean.
    - [if `quest_flag(:SELF, :c1)`]
      - [continue: sulk]
    - [else]
      - [continue: nice]
  - > You hum in a lovely key.
    - [if `quest_flag(:SELF, :c2)`]
      - [continue: sulk]
    - [else]
      - [continue: nice]
  - > Best machine on the Concourse.
    - [if `quest_flag(:SELF, :c3)`]
      - [continue: sulk]
    - [else]
      - [continue: nice]
  - > Your buttons are lovely to press.
    - [if `quest_flag(:SELF, :c4)`]
      - [continue: sulk]
    - [else]
      - [continue: nice]
  - > I like your little dent.
    - [if `quest_flag(:SELF, :c5)`]
      - [continue: sulk]
    - [else]
      - [continue: nice]
  - > You're brave, standing out here all day.
    - [if `quest_flag(:SELF, :c6)`]
      - [continue: sulk]
    - [else]
      - [continue: nice]

**Scene `nice`** (event: `pf_quest_run(:ZE_FIZZBOLT, :nice)`)

- [if `quest_count(:SELF, :nice) >= 5`]
  - [continue: jackpot]
  - [end scene]
- [if `quest_count(:SELF, :nice) == 1`]
  - **Fizzbolt machine** _(shocked)_: ...Oh. Oh. Say that again. No, don't. I'll remember it.
- [if `quest_count(:SELF, :nice) == 2`]
  - **Fizzbolt machine** _(happy)_: Two! Two nice things! I'm going to tell the ticket machine. It's going to be SO jealous.
- [if `quest_count(:SELF, :nice) == 3`]
  - **Fizzbolt machine** _(happy)_: Three. I've had a Fizzbolt stuck in my chute since spring. I think it's coming loose.
- [if `quest_count(:SELF, :nice) == 4`]
  - **Fizzbolt machine** _(neutral)_: Four. One more and I don't know what I'll do. Something unprofessional.
- *(Come back and say something else. It will want a new one.)*

**Scene `sulk`** (event: `pf_quest_run(:ZE_FIZZBOLT, :sulk)`)

- **Fizzbolt machine** _(angry)_: You SAID that. You said that ALREADY.
- *Every light on the machine goes out. It's sulking.*

**Scene `jackpot`** (event: `pf_quest_run(:ZE_FIZZBOLT, :jackpot)`)

- **Fizzbolt machine** _(happy)_: FIVE.
- *The machine shudders, rings like a till, and dispenses everything it has at once. Fizzbolt rolls across the Concourse in every direction.*
- *A Rotom shoots out of the dent in the glass, does a lap of the Concourse, high-fives a streetlamp, and dives back in.*
- **Fizzbolt machine** _(happy)_: Take them. Take them all. And this, it was rattling about in my coin box. I don't know what it is. I don't care. I'm LOVED.
- [quest complete]

#### Customer Support (`ZE_CUSTOMER_SUPPORT`)

*Chapter 5 · Helpdesk Rotom, Lumen Spire lobby, Lumen City (map 185) · rank 1 · 3 points · unlock `badges >= 12`*

Walk a form through the Spire's three lobby desks. The form is to cancel the form.

**Quest log steps:** `ask`: Get Form 0 (Cancellation of Form 0) stamped at Records, Approvals and Compliance. · `return`: Every desk has stamped it. Take Form 0 back to the helpdesk.

**Reward:** Porygon Lv 24 (DOWNLOAD); +3 pts. **Touches:** 15_COMEDY Zenith bit 'Customer Support'.

**Scene `offer`** (event: `pf_quest_run(:ZE_CUSTOMER_SUPPORT, :offer)`)

- [stage] The helpdesk in the Spire lobby: a brass console with a Rotom living in its screen, wearing a headset it has no ears for.
- **Helpdesk Rotom** _(happy)_: THANK YOU FOR CONTACTING THE DIRECTORATE. YOUR CALL IS IMPORTANT TO US. YOU ARE CALLER NUMBER ONE. YOU HAVE ALWAYS BEEN CALLER NUMBER ONE.
- **Helpdesk Rotom** _(neutral)_: I HAVE A FORM I WOULD LIKE TO CANCEL. IT IS FORM 0. FORM 0 IS THE FORM FOR CANCELLING FORMS.
- **Helpdesk Rotom** _(sad)_: IT NEEDS THREE STAMPS: RECORDS, APPROVALS AND COMPLIANCE. I CANNOT LEAVE THE DESK. I AM THE DESK.
- **CHOICE:** Take Form 0?
  - > I'll walk it round.
    - [quest accepted]
    - **Helpdesk Rotom** _(happy)_: THANK YOU. PLEASE RATE YOUR EXPERIENCE. NOT YET. LATER. I GET AHEAD OF MYSELF.
  - > Not now.
    - **Helpdesk Rotom** _(neutral)_: YOUR CALL HAS BEEN PLACED IN A QUEUE. YOU ARE STILL NUMBER ONE.

**Scene `records`** (event: `pf_quest_run(:ZE_CUSTOMER_SUPPORT, :records)`)

- [if `quest_flag(:SELF, :records)`]
  - *(Records has stamped it. The clerk is pretending not to see you, in case you have another form.)*
  - [end scene]
- [if `quest_flag(:SELF, :approvals)`]
  - **Records clerk** _(neutral)_: Approved? Approved. Then it can be recorded. RECORDED.
  - *(Thunk.)*
  - [continue: check]
- [else]
  - **Records clerk** _(deadpan)_: I can't record a form that hasn't been approved. That would be a record of nothing. Approvals, next desk.

**Scene `approvals`** (event: `pf_quest_run(:ZE_CUSTOMER_SUPPORT, :approvals)`)

- [if `quest_flag(:SELF, :approvals)`]
  - *(Approvals has stamped it. The clerk gives you a thumbs-up without looking.)*
  - [end scene]
- [if `quest_flag(:SELF, :compliance)`]
  - **Approvals clerk** _(happy)_: Compliant! Then it's approved. Lovely. I love it when things are approved.
  - *(Thunk.)*
  - [continue: check]
- [else]
  - **Approvals clerk** _(neutral)_: I can't approve something that might not comply. Compliance, end desk, two windows.

**Scene `compliance`** (event: `pf_quest_run(:ZE_CUSTOMER_SUPPORT, :compliance)`)

- [if `quest_flag(:SELF, :compliance)`]
  - *(Compliance has stamped it, at the second window.)*
  - [end scene]
- **CHOICE:** The Compliance desk has two windows. One says COMPLIANCE. The other says CANCELLATIONS OF CANCELLATIONS.
  - > Window one: Compliance.
    - **Compliance clerk** _(deadpan)_: Has it been recorded? I can't check a form for compliance unless there's a record of it. Records. Other end.
  - > Window two: Cancellations of Cancellations.
    - *The same clerk slides along to the second window, puts on a different hat, and clears her throat.*
    - **Compliance clerk** _(neutral)_: A cancellation of a cancellation form? Those need no stamps at all. That's the point of them. Nobody ever comes to this window.
    - **Compliance clerk** _(happy)_: Different window, different rules. Stamped. Compliant. Don't tell the other window.
    - *(Thunk.)*
    - [continue: check]

**Scene `check`** (event: `pf_quest_run(:ZE_CUSTOMER_SUPPORT, :check)`)

- [if `quest_flag(:SELF, :records) && quest_flag(:SELF, :approvals) && quest_flag(:SELF, :compliance)`]
  - *Three stamps. Form 0 is complete. It is now the most legitimate piece of paper in Lumen.*
  - [quest step: return]

**Scene `return`** (event: `pf_quest_run(:ZE_CUSTOMER_SUPPORT, :return)`)

- **Helpdesk Rotom** _(happy)_: THREE STAMPS. FORM 0 IS NOW CANCELLED. CANCELLING FORM 0 CANCELS FORM 0.
- *The form folds itself in half. Then in half again. Then into a shape paper can't fold into, all corners, pink and blue, and it blinks at you.*
- **Helpdesk Rotom** _(shocked)_: OH. IT WAS A PORYGON. IT WAS A PORYGON THE WHOLE TIME. IT HAS BEEN IN THE SYSTEM SINCE AF 291.
- **Helpdesk Rotom** _(neutral)_: IT IS NOT DIRECTORATE PROPERTY. IT IS NOT ANY FORM. PLEASE TAKE IT. PLEASE RATE YOUR EXPERIENCE. NOW. NOW IS THE TIME.
- [quest complete]

#### Ten Years of Light (`ZE_LOWLIGHT_LAMPS`)

*Chapter 13 · a Lowlight lamp-tender, the Lowlight, Lumen City (map 181) · rank 2 · 3 points · unlock `badges >= 12`*

Since the blackout, someone has been lighting small lamps on the Lowlight stairs. Nobody admits to it.

**Quest log steps:** `ask`: Find who lights the Lowlight lamps. · `shrine`: Sit on the Lowlight steps at dusk.

**Reward:** Pichu "Spark" Lv 25 (LIGHTNINGROD), RES+1; +3 pts. **Touches:** The Rainproof Awning (SQ_DEX_AWNING): the same step, the same dead streetlamp, the same dog.

**Scene `offer`** (event: `pf_quest_run(:ZE_LOWLIGHT_LAMPS, :offer)`)

- **Lowlight Lamp-Tender** _(sad)_: Ten years I've kept oil in these stairwell lanterns. Nobody ever left me spare wicks.
- **Lowlight Lamp-Tender** _(neutral)_: Yet every dusk since the blackout, there's little glass bulbs glowing all the way up the stairs. I never lit them.
- **Lowlight Lamp-Tender** _(neutral)_: They always start at the step where young Dex's Yamper sits. Whoever lights them runs at the first echo of a boot.
- **Lowlight Lamp-Tender** _(neutral)_: Don't chase it. Whatever it is, it came out of the walls the night the power went, same as the rest of us. Sit with it at dusk instead?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:ZE_LOWLIGHT_LAMPS, :resolve)`)

- **CHOICE:** **Lowlight Lamp-Tender**: Dusk is settling over the stairwells. Sit still on Dex's step?
  - > Sit quietly on the step and wait.
    - [quest step: shrine]
    - [pause]
    - [stage] A soot-streaked Pichu creeps out from behind a brick, dragging a wire bulb bigger than its ear, and sets it down by the Yamper's paw.
    - [script]
    - [stage] It touches both cheeks to the brass base and lights the bulb gold, then sees your empty, still hands and hops into your palm.
    - **Lowlight Lamp-Tender** _(sad)_: ...So that's our lamplighter. Not anyone's partner. Just a little thing keeping the dark off a dog.
    - **Lowlight Lamp-Tender** _(happy)_: Guess it decided nobody should have to wait in the dark on their own. Looks like it picked you to walk with.
    - [quest complete]
  - > I'll return at dusk.
    - **Lowlight Lamp-Tender** _(neutral)_: Sit real still when you come back. Whoever lights those lamps is shy.

**Scene `after`** (event: `pf_quest_run(:ZE_LOWLIGHT_LAMPS, :after)`)

- **Lowlight Lamp-Tender** _(happy)_: The neighbours light the stair lamps every evening now, so it needn't be one mouse's job.

#### Product Recall (`ZE_ROTOM_RECALL`)

*Chapter 5 · the Lumen Arcade floor manager, Lumen Arcade Dept. Store (map 183) · rank 2 · 3 points · unlock `badges >= 3`*

Five display appliances have walked off the shop floor. They were not supposed to be able to walk.

**Quest log steps:** `ask`: Round up the five possessed appliances on both floors. · `last`: The last one is hiding in the staff kitchen, pretending to be a kettle.

**Reward:** EXPCANDYM x2, ROTOMCATALOG; +3 pts. **Touches:** Teaches Rotom forms before the Sluiceworks Rotom; the only Rotom Catalog in the game (Reuben, 2026-12-13).

**Scene `offer`** (event: `pf_quest_run(:ZE_ROTOM_RECALL, :offer)`)

- **Lumen Arcade Manager** _(panic)_: Don't step near the toaster aisle. The toaster just bit an auditor.
- **Lumen Arcade Manager** _(sad)_: Five display appliances walked off the showroom before opening bell. A fan, a mower, a frost-fridge, a washer and an oven.
- **Arcade Clerk** _(shocked)_: Sir, the mower just shaved a smiley face into the Home Goods carpet. Please tell me that's abstract art.
- **Shopper** _(panic)_: Hey! My soda just winked at me!
- **Lumen Arcade Manager** _(panic)_: Directorate warranty doesn't cover possessed kitchenware. Help me corner them before Corporate visits!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:ZE_ROTOM_RECALL, :resolve)`)

- **CHOICE:** **Lumen Arcade Manager**: Four of them bolted for the upper aisles! How do we herd a fan, a mower, a fridge and a washer at once?
  - > Cut the aisle display power strip so they drop their sparks!
    - [se]
    - [stage] Four orange sparks pop out of the fan, mower, fridge and washer and zip up the ceiling vents; the appliances slump onto the return carts.
    - [script]
    - **Arcade Clerk** _(happy)_: They dropped like bricks! The washer's still blowing one very dramatic soap bubble.
    - **Lumen Arcade Manager** _(happy)_: Four accounted for! Wait. Where's the oven? It toasted three of my invoices!
    - [quest step: last]
    - **CHOICE:** **Lumen Arcade Manager**: Staff kitchen. A broom, a toaster... and a tea-kettle humming with orange eyes. Which one?
      - > Tap the 'tea-kettle' and offer it a Berry.
        - [script]
        - [stage] The 'kettle' pops back into a red convection oven, hops onto the manager's clipboard and warms his cold coffee with one polite zap.
        - **Lumen Arcade Manager** _(happy)_: Every appliance back, and my coffee's actually hot. You're a miracle worker.
        - **Lumen Arcade Manager** _(happy)_: Take these Exp. Candies, and the showroom's Rotom Catalog. If you ever partner with a Rotom, it can hop into any model in there.
        - [quest complete]
      - > Grab the toaster.
        - [stage] Cold sourdough. Behind you the 'kettle' snickers in static; you nab it before it hops off the counter.
        - **Lumen Arcade Manager** _(shocked)_: That's a toaster! ...And you grabbed the kettle on the way back. Fine. Impressive, even.
        - **Lumen Arcade Manager** _(happy)_: All five safe and unscratched. Take these Exp. Candies and our Rotom Catalog, with the Arcade's thanks.
        - [quest complete]
  - > Chase them one by one on foot.
    - **Lumen Arcade Manager** _(panic)_: The lawnmower just outran two security guards! Cut the display strip so they can't recharge!
  - > Give me a second to catch my breath.
    - **Lumen Arcade Manager** _(panic)_: Quick! The fridge is chasing a customer down escalator two!

**Scene `after`** (event: `pf_quest_run(:ZE_ROTOM_RECALL, :after)`)

- **Lumen Arcade Manager** _(happy)_: We bolted every floor model down and put out a bowl of berries for the Rotom. Sales are up twelve percent!

#### Cut Loose (`ZE_COURIER`)

*Chapter 12 · a pilot at the anchor-smithy, Anchorhold (map 730) · rank 3 · 4 points · unlock `badges >= 10`*

Deliver a sealed key-ring to an airship before the embargo inspectors board. The key-ring jingles by itself.

**Quest log steps:** `ask`: Carry the key-ring up the Mast Glacier to the airship Wren's Folly. · `inspect`: The inspectors are boarding. Decide what to show them.

**Reward:** +4 pts. **Touches:** Directorate standing vs the smugglers.

**Scene `offer`** (event: `pf_quest_run(:ZE_COURIER, :offer)`)

- **Anchor-Smithy Pilot** _(neutral)_: Embargo inspectors hit the north mooring in ten minutes. Wren's Folly needs this key-ring up at Mast Glacier before they lock her keel.
- **Anchor-Smithy Pilot** _(sad)_: Fair warning: the ring jingles when nobody's holding it. Don't ask. And don't drop it over the cliff edge.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:ZE_COURIER, :resolve)`)

- [quest step: inspect]
- [stage] Halfway up the frosted mooring ramp, the brass key-ring floats off your palm and blinks two silver eyes: a Klefki clutching the ignition keys.
- [script]
- **Directorate Inspector** _(angry)_: Hold it, traveller! Hand over that vessel's ignition keys under Directorate Harbour Code.
- **CHOICE:** **Directorate Inspector**: The keys. Now. The jingling ones you're pretending not to hear.
  - > Pocket the Klefki: "Never saw any keys, Officer." (+Klefki)
    - [se]
    - **Anchor-Smithy Pilot** _(happy)_: Spare key's in my boot! Keep the little lockpick, kid. It likes you better anyway!
    - [stage] Up on the gangway the pilot cuts the mooring lines, and Wren's Folly lifts into the gale right over the inspector's hat.
    - [script]
    - **Directorate Inspector** _(shocked)_: ...Which vessel was that?
    - [receive Klefki Lv 50 (PRANKSTER)]
    - [effects: HOLLOW+1]
    - [quest complete]
  - > Hand the key-ring to the inspector. (Directorate+1, $5000)
    - **Directorate Inspector** _(happy)_: Sensible citizen. The Directorate appreciates orderly airspace. Take $5,000 for your trouble.
    - [receive $5000]
    - [effects: MERIDIAN+1]
    - **Anchor-Smithy Pilot** _(sad)_: Well... Wren's Folly stays iced in for the winter. Fair's fair. You never promised to break an embargo.
    - [quest complete]
  - > Wait, let me think for a second.
    - **Anchor-Smithy Pilot** _(panic)_: Don't stall long. His boots are already on the ramp!

**Scene `after`** (event: `pf_quest_run(:ZE_COURIER, :after)`)

- **Anchor-Smithy Pilot** _(neutral)_: Sky traffic over Mast Glacier still runs on nerve and brass keys.

#### The Laureate's Prize (`ZE_LAUREATE`)

*Chapter 16 · Registrar Odalys Venn, the Prize Exchange, Lumen City (map 194) · rank 5 · 5 points · unlock `badges >= 14`*

The Exchange's highest prize: enter a machine of your own design in the Cogsworth Invention Bout. Your machine is your team.

**Quest log steps:** `ask`: Register for the Invention Bout at the Strade Works. · `bout`: Three rounds on the Factory field, each round a different handicap.

**Reward:** ABILITYPATCH; +5 pts. **Touches:** Magnus / Directorate politics (MAGNUS_KEPT_FAITH flavour).

**Scene `offer`** (event: `pf_quest_run(:ZE_LAUREATE, :offer)`)

- **Registrar Odalys Venn** _(neutral)_: The Zenith Exchange's Laureate Prize is our highest honour: three consecutive engineering bouts on the Factory floor.
- **Registrar Odalys Venn** _(neutral)_: No corporate sponsors, no rigged specs — only whether your team holds together when the shop floor breaks down. Ready to enter?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:ZE_LAUREATE, :resolve)`)

- **CHOICE:** **Registrar Odalys Venn**: Step onto the Factory floor for all three Invention Bout rounds? (Your party is healed between rounds.)
  - > Begin the three-round Cogsworth Invention Bout!
    - [quest step: bout]
    - **Registrar Odalys Venn** _(neutral)_: Round One — Precision Calibration on the Factory Floor!
    - [trainer battle] SCIENTIST Thora (v81) on `:FACTORY`
      - on won:
        - [heal]
        - **Registrar Odalys Venn** _(neutral)_: Round Two — Stress Test under live load!
        - [trainer battle] SCIENTIST Emeric (v60) on `:FACTORY`
          - on won:
            - [heal]
            - **Registrar Odalys Venn** _(shocked)_: Final Round — the Directorate's champion entrant! Watch out — the surge is blowing the floor to Scrapyard!
            - [trainer battle] MERIDIAN_DIRECTORATE Grane (v59) on `:FACTORY`
              - on won:
                - **Registrar Odalys Venn** _(sad)_: ...I owe you an honest admission. Every year for twelve years, that bracket was quietly weighted for the Directorate's corporate teams.
                - **Registrar Odalys Venn** _(happy)_: And you tore straight through it anyway. Take the Ability Patch — you're Zenith's true Laureate.
                - [if `flag(:MAGNUS_KEPT_FAITH)`]
                  - **Registrar Odalys Venn** _(happy)_: Even Chief Engineer Magnus sent a note down from the balcony: 'Good. Build it honest next time.'
                - [quest complete]
              - on lost:
                - **Registrar Odalys Venn** _(sad)_: The Directorate's final floor entrant took that round! Re-tune your squad and challenge the Bout again.
          - on lost:
            - **Registrar Odalys Venn** _(sad)_: Round Two stalled out! Tune up and step back on the floor whenever you're ready.
      - on lost:
        - **Registrar Odalys Venn** _(sad)_: Calibration tripped in Round One! Adjust your lineup and re-enter anytime.
  - > Let me tune my party first.
    - **Registrar Odalys Venn** _(neutral)_: The Factory floor stays lit whenever you're ready to enter.

**Scene `after`** (event: `pf_quest_run(:ZE_LAUREATE, :after)`)

- **Registrar Odalys Venn** _(happy)_: Your name is engraved right on the brass Laureate plaque — and the Directorate hasn't touched the bracket rules since.

#### Tape & Lens (`CB_ROOK_TAMSIN_1`)

*Chapter 5 · Warden Rook, Lumen City Plaza (map 180) · rank 2 · 2 points · unlock `badges >= 3`*

Help Tamsin mend Rook's torn holo-jacket hem before the Lumen Gala while she roasts his camera persona.

**Quest log steps:** `ask`: Fetch insulated silk thread for Tamsin and Rook in Lumen Plaza.

**Reward:** MAGNET; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_ROOK_TAMSIN_1, :offer)`)

- [script]
- **Rook** _(panic)_: Rotom — STOP FLASHING THE SHUTTER! Not live! Do NOT clip this! \PN, swear on your badge case you won't repeat a word of this, my holo-jacket hem literally sparked apart ten minutes before the Gala!
- [script]
- **Tamsin** _(smug)_: Hold still, Mr. Ten-Million-Viewers. Your camera drone tangled itself straight into my measuring tape, and my Galvantula's the only reason that cheap Zenith vinyl didn't singe your ankle.
- **Rook** _(blush)_: Hey, this jacket cost three sponsor endorsements! And stop smirking — my Rotom's zooming in on the rip because YOU'RE laughing!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_ROOK_TAMSIN_1, :resolve)`)

- **CHOICE:** **Tamsin**: Briarwick silk doesn't conduct static, unlike his speeches. Lend a hand here, \PN?
  - > Hold the emerald silk bobbin steady for Tamsin's needle.
    - [se]
    - [script]
    - **Tamsin** _(happy)_: Nice and taut — Galvantula caught the last stray spark right off the seam! Look at that stitch line: cleaner than anything off a Directorate press.
    - **Rook** _(blush)_: ...Wait. Emerald actually looks weirdly good against the black cuff. Don't look at me like that, Loom, I'm complimenting your craft!
  - > Cup a hand over Rook's Rotom lens before it uploads the rip.
    - [script]
    - **Rook** _(happy)_: LIFESAVER! You hear that, Rotom? \PN understands brand preservation — stop giggling behind the bezel!
    - **Tamsin** _(smug)_: Done. One insulated emerald hem, zero exposed copper. Next time buy cloth that survives a drizzle instead of a billboard flash, Calder.
  - > I'll step out of frame for a second.
    - **Rook** _(panic)_: Don't walk away while she's holding a steel needle near my ribs!
    - [end scene]
- **Rook** _(happy)_: Okay, okay — Elowen needlework officially destroys Directorate vinyl. Take this Magnet, \PN, and if anyone at the Gala asks about the green thread, tell them it's limited-edition!
- **Tamsin** _(happy)_: Unbelievable. Still — keep the spare pin in your pocket, Rook. Just in case.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_ROOK_TAMSIN_1, :after)`)

- **Rook** _(blush)_: Rotom keeps trying to film the emerald stitch on my cuff. Honestly? I kind of stopped telling it to cut the feed.

#### Static Fetch (`PD_DEX_YAMPER_SPARK`)

*Chapter 5 · Dex, Lumen Lowlight Steps (map 180) · rank 2 · 2 points · unlock `badges >= 3`*

Play fetch along Lowlight's alley steps with Dex and his energetic Yamper.

**Quest log steps:** `ask`: Toss a rubber circuit-ball for Dex's Yamper.

**Reward:** CELLBATTERY x2, ORANBERRY x5; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PD_DEX_YAMPER_SPARK, :offer)`)

- [script]
- **Dex** _(happy)_: HEY! Fizzbolt cold out the bucket — oh wait, you're the one from the noodle queue with the good team! Check out my Yamper barking at that busker's microphone cable!
- **Dex** _(happy)_: Pokédex says Yamper'll chase anything that rolls and pops gold sparks off its tail whenever it wants treats! I swear this little guy could light up all of Lowlight by himself if the upper-city grid ever blinked.
- **Dex** _(neutral)_: C'mon, toss his rubber circuit-ball down the concrete stairs! I'm saving my pitching arm for hauling soda crates tonight!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PD_DEX_YAMPER_SPARK, :resolve)`)

- **CHOICE:** **Dex**: Look at his paws skidding already — ready to launch it down Lowlight Steps?
  - > Bounce the rubber circuit-ball all the way down the staircase.
    - [se]
    - [script]
    - **Dex** _(happy)_: WOOHOO! Did you see him take three steps at once with his ears flapping straight back?! Tail lit up the whole alley brick like a neon sign!
    - **Dex** _(happy)_: Hah — he didn't even drop the ball when he skidded into the crate! Best fetch dog in Zenith, hands down!
  - > Fake a toss first to watch Yamper's ears perk, then roll it clean.
    - [se]
    - [script]
    - **Dex** _(shocked)_: Oh, sneaky! Look at that tiny outraged bark when he realized you faked him — then ZOOM, gold sparks right off his ruff!
    - **Dex** _(happy)_: Don't worry, buddy, \PN's only teasing! Look at him grinning up at your knees!
  - > Rain check for five minutes, Dex.
    - **Dex** _(happy)_: Aw, alright! Yamper's gonna stare holes in your shoes till you throw it, though!
    - [end scene]
- [script]
- **Dex** _(happy)_: Whoa, good boy! He dug two spare Cell Batteries right out from under the shop awning and set 'em by your boots — plus take these Oran Berries from my lunch crate! Next Fizzbolt's on the house, \PN!
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_DEX_YAMPER_SPARK, :after)`)

- [script]
- **Dex** _(happy)_: Yamper's still wagging sparks at everyone who walks down Lowlight Steps. Stick around for the Gala fireworks tonight — bet we can see 'em right from here!

#### Off the Air (`CB_ROOK_TAMSIN_2`)

*Chapter 6 · Warden Rook, Darkened Lumen Rooftop (map 180) · rank 2 · 2 points · unlock `badges >= 3`*

Sit with Rook and Tamsin as Rook powers down his billboards and hands Tamsin his backup Rotom relay.

**Quest log steps:** `ask`: Check in on Rook and Tamsin after the Lumen blackout.

**Reward:** WISEGLASSES; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_ROOK_TAMSIN_2, :offer)`)

- **Rook** _(sad)_: Every billboard in Lumen went black, and for the first time in five years I can actually see the stars over the Spire. Turns out they were up there the whole time I was yelling into a lens.
- [script]
- **Tamsin** _(neutral)_: Look at his Rotom — shutter dark, zero overlay, curled right against my moth-wing shawl like it's finally allowed to sleep. Rook pulled the main breaker on his sponsor towers himself.
- **Rook** _(sad)_: I gave her my backup Rotom relay so Briarwick never loses storm-warning when the Directorate's grid coughs. Didn't deserve the spotlight, \PN. Definitely didn't deserve Lowlight.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_ROOK_TAMSIN_2, :resolve)`)

- **CHOICE:** **Tamsin**: He's been staring at that dead skyline since midnight. Sit with us a minute, \PN?
  - > Sit beside them on the parapet and watch the dark sky in silence.
    - [script]
    - **Rook** _(neutral)_: ...Huh. Five minutes without a single chime, cue-card, or fake laugh. Even Rotom stopped twitching its antennae.
    - **Tamsin** _(happy)_: See? You don't have to perform to keep people warm, Rook. Just keep your frequency tuned so I know where you and \PN are on the road.
  - > Tell Rook the quiet suits him far better than the billboards.
    - **Rook** _(surprised)_: ...You mean that? Guess Tamsin's been hitting me over the head with the same line since yesterday, and it's finally sinking in.
    - **Tamsin** _(blush)_: I did NOT hit you over the head — I handed you tea and took your visor away. Big difference, Calder.
  - > I'll give you two a quiet moment first.
    - **Tamsin** _(neutral)_: We're not going anywhere till dawn. Come back up whenever you want some air.
    - [end scene]
- **Rook** _(happy)_: Thanks for listening without a camera rolling, \PN. Take these Wise Glasses out of my old broadcast kit — Ossaria's glare is brutal, and you're going to need clear sight.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_ROOK_TAMSIN_2, :after)`)

- **Rook** _(neutral)_: Billboards stay dead. Only light left up here is the little green pulse on Tamsin's backup Rotom relay — and honestly, that's plenty.

#### Living Lighthouses (`SQ_GRID_AMPHAROS`)

*Chapter 6 · Lowlight Warden, Lumen Tenements (map 180) · rank 2 · 2 points · unlock `badges >= 3`*

Restore emergency warmth to Lowlight's darkened tenement blocks using voluntary Ampharos lighthouses.

**Quest log steps:** `ask`: Position the volunteer Ampharos lanterns along the dark stairwell.

**Reward:** LIGHTCLAY; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:SQ_GRID_AMPHAROS, :offer)`)

- [script]
- **Lowlight Warden** _(sad)_: Directorate repair crews lit up the Spire terraces first and left Lowlight's tenements pitch-black. Funny how quick they forget whose meters paid for the winter Lattice.
- **Lowlight Warden** _(neutral)_: So local trainers brought their Ampharos instead. Pokédex says an Ampharos tail-beacon can be spotted clear from space — right now we just need three landings safe for grandmothers carrying soup pots.
- [script]
- **Lowlight Warden** _(neutral)_: Half the kids' Mareep are already huddled along the lower banister to warm cold fingers. Help me walk the volunteer Ampharos up the dark stairs?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:SQ_GRID_AMPHAROS, :resolve)`)

- **CHOICE:** **Lowlight Warden**: Stairwell's pitch-dark past the second turn. Where do we start?
  - > Lead the eldest Ampharos to the top landing so the glow spills down.
    - [se]
    - [script]
    - **Lowlight Warden** _(happy)_: Look at that tail-gem bloom! Warm amber clear down all four flights — not that harsh blue Lattice glare, either. Doors are opening on every floor!
    - **Lowlight Warden** _(happy)_: The old Ampharos even dipped its chin so the little kids could see the bottom step.
  - > Check the lower hallway Mareep blankets first, then station the beacons.
    - [se]
    - [script]
    - [script]
    - **Lowlight Warden** _(happy)_: Look how quick the Mareep calmed once you checked their wool — and straight away the Ampharos answered from the upper turn, lighting the whole block gold!
    - **Lowlight Warden** _(neutral)_: Turns out neighbors beat power monopolies every single night of the week.
  - > Give me a minute to check my team.
    - **Lowlight Warden** _(neutral)_: No hurry — we've got oil stubs burning on the porch till you're ready.
    - [end scene]
- **Lowlight Warden** _(happy)_: Warm light from cellar to roof, and nobody owes the Directorate a single credit for it. Take this Light Clay with all of Lowlight's thanks, \PN.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:SQ_GRID_AMPHAROS, :after)`)

- [script]
- **Lowlight Warden** _(happy)_: Voluntary Ampharos still trade shifts on the landings every dusk. Kids call the stairwell the Amber Lighthouse now.

#### Tangled Polarity (`PD_MAGNEMITE_OUTAGE`)

*Chapter 6 · Tram Conductor, Lumen Tramway (map 180) · rank 2 · 2 points · unlock `badges >= 3`*

Untangle a panicked Magnemite swarm magnetized to a stalled Lumen tram.

**Quest log steps:** `ask`: Discharge the stalled tram rail safely so the Magnemite can float free.

**Reward:** METALCOAT; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PD_MAGNEMITE_OUTAGE, :offer)`)

- [script]
- **Tram Conductor** _(panic)_: Mind your belt buckle! When the substation surged, twenty wild Magnemite lost their lift and clanked nose-first straight onto my tram's iron roof like stubborn iron burrs!
- **Tram Conductor** _(sad)_: Listen to their side-screws whirring backward — poor little sparks are terrified they'll crack their magnets if I try prying 'em off by hand.
- **Tram Conductor** _(neutral)_: If we throw the copper grounding switch on the rail at the same time, the surge bleeds straight into earth and they can balance their fields clean. Give me a hand?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PD_MAGNEMITE_OUTAGE, :resolve)`)

- **CHOICE:** **Tram Conductor**: Rail's humming like a hornets' nest. Ready to ground it?
  - > Pull the manual copper grounding bar down cleanly with him.
    - [se]
    - [script]
    - **Tram Conductor** _(happy)_: CLICK — and UP they bob! Twenty silver lanterns chiming free off the roof without a single cracked magnet!
    - **Tram Conductor** _(happy)_: Haha, one even looped twice around my brass cap before drifting back toward the power-poles!
  - > Tap the brass tram bell softly first so the flock doesn't bolt.
    - [se]
    - [se]
    - [script]
    - **Tram Conductor** _(surprised)_: Well look at that — the minute the bell rang, every eye on the roof blinked calm and turned in unison! Grounding bar slid down smooth as butter!
    - **Tram Conductor** _(happy)_: You've got a steadier touch with steel than half Zenith's rail-engineers.
  - > Hold off just a moment.
    - **Tram Conductor** _(panic)_: Don't leave me listening to twenty rattling screws too long — my ears are already buzzing!
    - [end scene]
- **Tram Conductor** _(happy)_: Roof's clear and the line's safe again! Look what the biggest Magnemite set right on my front bumper before floating off — a polished Metal Coat, all yours!
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_MAGNEMITE_OUTAGE, :after)`)

- **Tram Conductor** _(happy)_: Same Magnemite flock still drifts alongside my evening run, humming clean in pitch with the rail bell.

#### The Rainproof Awning (`SQ_DEX_AWNING`)

*Chapter 6 · Lowlight Carpenter, the Lowlight, Lumen City (map 181) · rank 2 · 2 points · unlock `badges >= 4`*

Build a rainproof awning over the step where Dex's Yamper is waiting for a streetlamp to come back on.

**Quest log steps:** `ask`: Help brace the timber awning over the Lowlight steps.

**Reward:** SHELLBELL; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:SQ_DEX_AWNING, :offer)`)

- [script]
- **Lowlight Carpenter** _(neutral)_: Keep your voice low, friend, I don't want to startle him. Dex's Yamper hasn't budged off this step since the blackout. That lamp over there went out first, and he's decided it's his job to see it come back.
- **Lowlight Carpenter** _(neutral)_: Dex sits out with him till midnight, with a can of Fizzbolt each. Then his mum fetches the boy in, and the pup stays. Rain and all.
- **Lowlight Carpenter** _(neutral)_: I've milled four cedar posts and a sloped plank roof out of dry crate-wood. If you can hold the north beam plumb while I drive the pegs, that pup won't spend another night shivering.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:SQ_DEX_AWNING, :resolve)`)

- **CHOICE:** **Lowlight Carpenter**: Drizzle's picking up off the roof-gutters. Ready to raise the awning?
  - > Brace the north cedar post straight while he drives the pegs.
    - [se]
    - [script]
    - **Lowlight Carpenter** _(happy)_: Tight as a ship's mortise! Hear that? Rain's drumming on cedar instead of his back. Look at him trot underneath, shake the drops off his ruff, and sit right back down facing the lamp.
    - **Lowlight Carpenter** _(neutral)_: One small yip, and down went his chin on his paws. Good boy. Stay dry till it comes back on.
  - > Set the pegs firm and tuck a dry cloth under the eaves.
    - [se]
    - [script]
    - **Lowlight Carpenter** _(surprised)_: ...Look at him sniff your sleeve, then curl straight up on that dry cloth. He's got you down as all right.
    - **Lowlight Carpenter** _(deadpan)_: That's more than he's decided about me, and I built the thing.
  - > Give me a moment first.
    - **Lowlight Carpenter** _(neutral)_: Take your time, friend. Timber's cut and waiting whenever your hands are free.
    - [end scene]
- **Lowlight Carpenter** _(happy)_: Dry as a hearth now, and the wind can't touch his ears. Take this Shell Bell I found wedged in my toolbox. It ought to travel with somebody who'd stop for a wet dog.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:SQ_DEX_AWNING, :after)`)

- [script]
- **Lowlight Carpenter** _(neutral)_: Awning hasn't leaked a drop. The lamp's still out, and he's still out here. I've stopped telling him it's only a lamp.

#### Ruin Contract: Cross-Wire the Lattice (`RUIN_CT_GRID_LEAK`)

*Chapter 16 · Sump Courier, Cogsworth Back-Alley Conduit (Altered Act IV) (map 400) · rank 1 · 4 points · unlock `ruin_act4`*

Smuggle the Directorate's substation ciphers straight into the Sump Barons' hands.

**Quest log steps:** `accept`: Take the blank cipher-tape from the Sump Courier. · `leak`: Break through the Directorate guard and copy the Lattice keys.

**Reward:** $20000, CHOICESPECS; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:RUIN_CT_GRID_LEAK, :offer)`)

- *Sump Courier: Give us Magnus's substation keys and we'll give the Directorate a night they won't forget.*
- [quest accepted]
- [quest step: leak]

**Scene `resolve`** (event: `pf_quest_run(:RUIN_CT_GRID_LEAK, :resolve)`)

- [battle]
- *You copy the Lattice ciphers and drop them down the Sump chute. Sirens begin wailing below Cogsworth.*
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:RUIN_CT_GRID_LEAK, :after)`)

- *Sump Courier: Half the grid is already bleeding sparks into the lower tiers. Worth every coin.*

#### The Beauty Contest (`ZE_BEAUTY_CONTEST`)

*Chapter 5 · the Assessor, the back room of the Prize Exchange floor (Lumen City, Council Ward) (map 194) · rank 1 · 3 points · unlock `badges >= 12`*

The Exchange's regulars play a number game in the back room: guess 0.8 of everyone's average. The Assessor keeps a prize for whoever outlasts them.

**Quest log steps:** `play`: Outlast the regulars in the Beauty Contest, in the Exchange's back room.

**Reward:** Feebas Lv 24 (ADAPTABILITY); +3 pts. **Touches:** Zenith Trial points; repeat games pay $5000 (count :wins).

**Scene `talk`** (event: `pf_quest_run(:ZE_BEAUTY_CONTEST, :talk)`)

- [if `quest_done(:SELF)`]
  - **CHOICE:** **Bc Assessor**: Back for another seating beneath the balance lamps? The floor pot stands at $5000, and the regulars already have their chalk poised.
    - > Sit down
      - [the Beauty Contest (`ZE_EXCHANGE`): pick 0-100 each round, 0.8 of the average wins, out at -10; rules and rivals in 016_Trials_BeautyContest.rb]
        - on won:
          - **Bc Assessor** _(neutral)_: Last lamp burning again. Three market veterans, and they still keep mispricing your nerve.
          - [receive $5000]
        - on lost:
          - **Bc Assessor** _(neutral)_: The floor read your hand this round. No shame in it, your chair stays warm whenever you want a rematch.
    - > Not now
      - **Bc Assessor** _(neutral)_: The brass lamp stays lit whenever you're ready to read the room.
- [else]
  - **Bc Assessor** _(neutral)_: Out on the Concourse they price turbines and silver. Under these brass lamps, we price each other's minds.
  - **CHOICE:** **Bc Assessor**: One chair is open beside Dalia, Kerr, and Moll. Outlast all three and the rare prize on the velvet tray is yours. Care to take a seat?
    - > Sit down
      - [if `!quest_active(:SELF)`]
        - [quest accepted]
      - [the Beauty Contest (`ZE_EXCHANGE`): pick 0-100 each round, 0.8 of the average wins, out at -10; rules and rivals in 016_Trials_BeautyContest.rb]
        - on won:
          - **Bc Assessor** _(neutral)_: Well played! Every lamp on the table went dark except yours. The Exchange mispriced you, and this rare Feebas, Prism Scale and all, belongs to you.
          - [quest complete]
        - on lost:
          - **Bc Assessor** _(neutral)_: That's the balance scale for you: watching the crowd beats textbook maths every time. Pull the chair back in whenever you're ready.
    - > Not now
      - **Bc Assessor** _(neutral)_: The chair keeps. Listen to how the regulars talk before you sit down.

#### Orders for Skaldfast (`ER_C11_2`)

*Chapter 11 · Skybridge Courier, Skyreach - Skybridge Ward (map 324) · rank 1 · 1 points · unlock `badges >= 10`*

Take the courier's orders to the Skaldfast walls.

**Quest log steps:** `ask`: Take the courier's orders to the Skaldfast walls. · `report`: Tell Skybridge Courier it was delivered.

**Reward:** $1800, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C11_2, :offer)`)

- **Skybridge Courier** _(neutral)_: Ice jammed my Skyreach air-skiff's rudder cables, and Skaldfast's garrison is waiting on sealed Zenith dispatch orders before frost-change.
- **Skybridge Courier** _(neutral)_: Could you carry these orders across the ice to the Skaldfast Sergeant at Skaldfast's Outer Walls?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Skybridge Courier** _(neutral)_: Life-saver! Hand the pouch straight to the Skaldfast Sergeant on Skaldfast's Outer Walls.
  - > Not now.
    - **Skybridge Courier** _(neutral)_: Right—back to thawing brass cables with a pocket-lantern, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C11_2, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Skybridge Courier** _(neutral)_: Delivered before shift-change? You beat a Zenith air-skiff on foot—here's your bonus!
  - [quest complete]
- [else]
  - **Skybridge Courier** _(neutral)_: Still holding those sealed dispatches? Take 'em to the Skaldfast Sergeant at Skaldfast's Outer Walls.

**Scene `after`** (event: `pf_quest_run(:ER_C11_2, :after)`)

- **Skybridge Courier** _(neutral)_: Got an official wax-sealed commendation from Skaldfast this morning. Framed it right beside my wrench!

**Scene `handoff`** (event: `pf_quest_run(:ER_C11_2, :handoff)`)

- **Skaldfast Sergeant** _(neutral)_: Sealed Skyreach dispatches right before watch-change! Tell that courier the Commander owes him hot cider!
- [quest step: report]

#### A Fighting Chance (`ER_C12_8`)

*Chapter 12 · Causeway Brawler, Conductors' Causeway (map 740) · rank 1 · 1 points · unlock `badges >= 11`*

Show the brawler a Fighting-type Pokémon.

**Quest log steps:** `ask`: Show the brawler a Fighting-type Pokémon.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_8, :offer)`)

- **Causeway Brawler** _(neutral)_: Causeway brawls teach grit, sure, but I want crisp technique—the kind only a true Fighting-type Pokémon carries in its guard.
- **Causeway Brawler** _(neutral)_: Got a Fighting-type willing to show me proper form?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Causeway Brawler** _(neutral)_: Yeah! Bring a Fighting-type right back here—I'll keep my knuckles wrapped!
  - > Not now.
    - **Causeway Brawler** _(neutral)_: No sweat—I'll keep shadow-punching the steel pylons till you swing back.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_8, :turnin)`)

- [if `party_has_type(:FIGHTING)`]
  - **Causeway Brawler** _(neutral)_: Look how it drops its hip into the strike—pure snap, zero telegraph! Best lesson I've ever had—here!
  - [quest complete]
- [else]
  - **Causeway Brawler** _(neutral)_: No Fighting-type in your belt yet? Bring one by so I can study a real guard!

**Scene `after`** (event: `pf_quest_run(:ER_C12_8, :after)`)

- **Causeway Brawler** _(neutral)_: Took my first clean Causeway bout yesterday without even bruising my ribs. Your Pokémon taught me right!

#### A Ticket for the Wood (`ER_C12_11`)

*Chapter 12 · Causeway Conductor, Conductors' Causeway (map 740) · rank 1 · 1 points · unlock `badges >= 11`*

Take the conductor's ticket bundle to the Looking-Glass Wood stop.

**Quest log steps:** `ask`: Take the conductor's ticket bundle to the Looking-Glass Wood stop. · `report`: Tell Causeway Conductor it was delivered.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_11, :offer)`)

- **Causeway Conductor** _(neutral)_: The stationmaster out at The Looking-Glass Wood burned through his whole roll of punched rail-tickets and can't clear the evening express.
- **Causeway Conductor** _(neutral)_: Mind carrying this ticket sheaf over to the Wood Stationmaster in The Looking-Glass Wood?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Causeway Conductor** _(neutral)_: Right on schedule! Hand the sheaf straight to the Wood Stationmaster in The Looking-Glass Wood.
  - > Not now.
    - **Causeway Conductor** _(neutral)_: Then passengers are riding on hand-scribbled birch bark tonight...

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_11, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Causeway Conductor** _(neutral)_: Express cleared on the dot? You've got Zenith clockwork in your boots—take your fare!
  - [quest complete]
- [else]
  - **Causeway Conductor** _(neutral)_: Still holding that ticket bundle? Take it to the Wood Stationmaster in The Looking-Glass Wood.

**Scene `after`** (event: `pf_quest_run(:ER_C12_11, :after)`)

- **Causeway Conductor** _(neutral)_: Not a single late rail bell all week. Even the chief dispatcher stopped scowling!

**Scene `handoff`** (event: `pf_quest_run(:ER_C12_11, :handoff)`)

- **Wood Stationmaster** _(neutral)_: Punched Zenith cardstock at last! Tell the Causeway Conductor the evening whistle blows right on time!
- [quest step: report]

#### The Lost Wrench (`ER_C12_17`)

*Chapter 12 · Causeway Engineer, Conductors' Causeway (map 740) · rank 1 · 1 points · unlock `badges >= 11`*

Find the engineer's wrench at the Antumbra Threshold.

**Quest log steps:** `ask`: Find the engineer's wrench at the Antumbra Threshold. · `report`: Bring it back to Causeway Engineer.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_17, :offer)`)

- **Causeway Engineer** _(neutral)_: Was tightening a jittery relay mast near Antumbra Threshold when a sudden gust nearly blew my cap off—and I dropped my heavy iron torque wrench!
- **Causeway Engineer** _(neutral)_: Nothing else fits those hexagonal nuts. Could you scout Antumbra Threshold for my wrench?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Causeway Engineer** _(neutral)_: Appreciate it! Look near the signal posts at Antumbra Threshold—big forged iron spanner.
  - > Not now.
    - **Causeway Engineer** _(neutral)_: Back to tapping stubborn bolts with my boot heel, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_17, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Causeway Engineer** _(neutral)_: My lucky twelve-inch spanner! One quarter-turn and that relay stops rattling—here's your pay!
  - [quest complete]
- [else]
  - **Causeway Engineer** _(neutral)_: No heavy iron wrench yet? Check around the signal boundary at Antumbra Threshold.

**Scene `after`** (event: `pf_quest_run(:ER_C12_17, :after)`)

- **Causeway Engineer** _(neutral)_: Causeway signals blink crisp amber again, and I clipped a steel lanyard straight onto my wrench!

**Scene `found`** (event: `pf_quest_run(:ER_C12_17, :found)`)

- *Half-hidden in cool grass beside a humming signal post lies a hefty forged torque wrench, ice-cold to the palm.*
- [quest step: report]

#### A Clock for the Road (`ER_C15_3`)

*Chapter 15 · Cogsworth Clockmaker, Cogsworth (map 400) · rank 1 · 1 points · unlock `badges >= 14`*

Take the clockmaker's clock to the Noonless Road innkeeper.

**Quest log steps:** `ask`: Take the clockmaker's clock to the Noonless Road innkeeper. · `report`: Tell Cogsworth Clockmaker it was delivered.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_3, :offer)`)

- **Cogsworth Clockmaker** _(neutral)_: Built a brass clock for the Noonless Innkeeper—out under that endless twilight, she never knows when morning actually starts!
- **Cogsworth Clockmaker** _(neutral)_: Could you deliver this boxed timepiece to the Noonless Innkeeper on The Noonless Road?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Cogsworth Clockmaker** _(neutral)_: Keep it upright—brass mainsprings hate tumbles! Hand it to the Noonless Innkeeper on The Noonless Road.
  - > Not now.
    - **Cogsworth Clockmaker** _(neutral)_: I'll keep ticking the test-weight on my Cogsworth bench till you're ready.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_3, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Cogsworth Clockmaker** _(neutral)_: Chiming crisp out under the endless dusk? Best delivery in three shifts—here's your pay!
  - [quest complete]
- [else]
  - **Cogsworth Clockmaker** _(neutral)_: Still carrying that boxed brass clock? Take it to the Noonless Innkeeper on The Noonless Road.

**Scene `after`** (event: `pf_quest_run(:ER_C15_3, :after)`)

- **Cogsworth Clockmaker** _(neutral)_: Got a note saying her scones come out right at seven sharp now. Zenith steel beats weird sky every time!

**Scene `handoff`** (event: `pf_quest_run(:ER_C15_3, :handoff)`)

- **Noonless Innkeeper** _(neutral)_: A genuine Cogsworth tick-tock! Now I'll actually know breakfast from midnight—tell the clockmaker bless his gears!
- [quest step: report]

#### Messages by Air (`ER_C15_5`)

*Chapter 15 · Cogsworth Pigeon-Keeper, Cogsworth (map 400) · rank 1 · 1 points · unlock `badges >= 14`*

Show the pigeon-keeper a Flying-type Pokémon.

**Quest log steps:** `ask`: Show the pigeon-keeper a Flying-type Pokémon.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_5, :offer)`)

- **Cogsworth Pigeon-Keeper** _(neutral)_: My Cogsworth post-birds are grey round the beak, and Zenith's chimney gales demand tougher wings than city doves carry.
- **Cogsworth Pigeon-Keeper** _(neutral)_: Could you show me a strong Flying-type Pokémon so I know what wing-cut to look for?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Cogsworth Pigeon-Keeper** _(neutral)_: Brilliant! Bring any Flying-type right back to my Cogsworth loft!
  - > Not now.
    - **Cogsworth Pigeon-Keeper** _(neutral)_: My old birds can manage one more breezy mail-run while I wait.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_5, :turnin)`)

- [if `party_has_type(:FLYING)`]
  - **Cogsworth Pigeon-Keeper** _(neutral)_: Look at that clean camber and tail-spread—cuts chimney updrafts like shears! Here's your consultant fee!
  - [quest complete]
- [else]
  - **Cogsworth Pigeon-Keeper** _(neutral)_: No Flying-type soaring with you yet? Bring one by so I can study proper air-craft!

**Scene `after`** (event: `pf_quest_run(:ER_C15_5, :after)`)

- **Cogsworth Pigeon-Keeper** _(neutral)_: Recruited a brisk young flyer modeled right off yours. Cut my mail time to Lumen City in half!

#### Gears for the Mesa (`ER_C15_8`)

*Chapter 15 · Cogsworth Engineer, Cogsworth (map 400) · rank 1 · 1 points · unlock `badges >= 14`*

Take the engineer's gears to the Slag Mesa pump.

**Quest log steps:** `ask`: Take the engineer's gears to the Slag Mesa pump. · `report`: Tell Cogsworth Engineer it was delivered.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_8, :offer)`)

- **Cogsworth Engineer** _(neutral)_: Milled a fresh pair of bronze bevel-gears for the Slag Mesa water pump—their old teeth stripped clean off last night and the whole camp's dry.
- **Cogsworth Engineer** _(neutral)_: Could you carry these bronze gears out to the Mesa Pump-Keeper on The Slag Mesa?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Cogsworth Engineer** _(neutral)_: Solid hustle! Deliver 'em straight to the Mesa Pump-Keeper out on The Slag Mesa.
  - > Not now.
    - **Cogsworth Engineer** _(neutral)_: Better hurry if you change your mind—mesa cisterns empty quick in dry air.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_8, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Cogsworth Engineer** _(neutral)_: Pump clanking smooth again? Nothing beats clean Zenith brass—take your courier silver!
  - [quest complete]
- [else]
  - **Cogsworth Engineer** _(neutral)_: Still lugging those bronze pump-gears? Take 'em to the Mesa Pump-Keeper on The Slag Mesa.

**Scene `after`** (event: `pf_quest_run(:ER_C15_8, :after)`)

- **Cogsworth Engineer** _(neutral)_: Water's brimming clean over the mesa trough again. Even sent back a jar of spiced cactus jam!

**Scene `handoff`** (event: `pf_quest_run(:ER_C15_8, :handoff)`)

- **Mesa Pump-Keeper** _(neutral)_: Fresh Cogsworth bronze teeth—cut to the thousandth! Tell the engineer water's flowing again by dusk!
- [quest step: report]

#### A Fiery Test (`ER_C15_10`)

*Chapter 15 · Cogsworth Smith, Cogsworth (map 400) · rank 1 · 1 points · unlock `badges >= 14`*

Show the smith a Fire-type Pokémon.

**Quest log steps:** `ask`: Show the smith a Fire-type Pokémon.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_10, :offer)`)

- **Cogsworth Smith** _(neutral)_: Cogsworth steam keeps dragging my hearth below white-heat—need to study a true Fire-type's flame-draft to tune my bellows.
- **Cogsworth Smith** _(neutral)_: Got a Fire-type in your belt willing to flare once by my flue?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Cogsworth Smith** _(neutral)_: Ha—bring any Fire-type right back to my Cogsworth forge and let's wake these coals!
  - > Not now.
    - **Cogsworth Smith** _(neutral)_: Back to pumping squeaky leather bellows by hand till you return, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_10, :turnin)`)

- [if `party_has_type(:FIRE)`]
  - **Cogsworth Smith** _(neutral)_: WHOOSH—pure blue-white heat with zero smoke! Saw the exact airflow angle I missed—take this!
  - [quest complete]
- [else]
  - **Cogsworth Smith** _(neutral)_: No Fire-type travelling with you yet? Bring one by so we can wake this sluggish hearth!

**Scene `after`** (event: `pf_quest_run(:ER_C15_10, :after)`)

- **Cogsworth Smith** _(neutral)_: Rebuilt my chimney baffle off that flame-cone. Forged four crisp steel springs before lunch!

### The Gutter Book

#### Lamps Out (`NA_OCTAVE_LAMPS_OUT`)

*Chapter 7 · Six-Fingers Ottoline (chalk job) / the marsh ferryman, the ferry steps on the runoff marsh, Mirefen (at night) (map 220) · rank 1 · 3 points · unlock `badges >= 5`*

Chalk job: someone keeps putting out the night-ferry lamps on the marsh. The ferrymen pay a cut to whoever stops it.

**Quest log steps:** `lamps`: At night, watch the three ferry lamps on the marsh. · `noct`: Something with gold rings in the dark put the lamps out. Find the lamplighter. · `duel`: Noct wants to know if you can be trusted with the dark.

**Reward:** $1000, DUSKBALL x5; truth: $1000; covered: HOLLOW+1; +3 pts. **Touches:** The Octave: Noct (5 of 8 in gym order); the Gutter Book takes its cut either way.

**Scene `offer`** (event: `pf_quest_run(:NA_OCTAVE_LAMPS_OUT, :offer)`)

- [stage] The ferry steps on the runoff marsh. A ferryman with a pole and a grudge.
- **Marsh ferryman** _(angry)_: Every night. Every lamp on the crossing, out, one after another. I've had two boats on the mud this week.
- **Six-Fingers Ottoline** _(neutral)_: (Chalked on the board above him, in Ottoline's hand:) LAMPS OUT. FERRYMEN PAY. MY CUT'S A FIFTH. IT'S YOURS. DON'T MAKE IT MINE.
- **CHOICE:** Take the job?
  - > I'll watch the lamps.
    - [quest accepted]
    - [quest step: lamps]
    - **Marsh ferryman** _(neutral)_: Nights only. In the day they behave.
  - > Not my business.
    - **Marsh ferryman** _(angry)_: Nobody's business. That's the business down here.

**Scene `lamp`** (event: `pf_quest_run(:NA_OCTAVE_LAMPS_OUT, :lamp)`)

- [if `!night`]
  - *The lamp is unlit and harmless in the daylight. Come back after dark.*
  - [end scene]
- [stage] A ferry lamp on a pole over the black water. As you watch, two gold rings blink in the reeds, and the flame folds down and goes out.
- [if `quest_count(:SELF, :lamps) >= 3`]
  - *The gold rings slip away across the boardwalk, toward the old lamplighter's hut at the end of the steps.*
  - [quest step: noct]
- [else]
  - *The gold rings are gone. Another lamp, further out, is still lit. For now.*

**Scene `noct`** (event: `pf_quest_run(:NA_OCTAVE_LAMPS_OUT, :noct)`)

- [stage] The lamplighter's hut. A young man in a soot-black Choir robe, a pole with a hook, and an Umbreon with its rings glowing. Behind him, under a sail, four sleeping children.
- **Noct** _(neutral)_: ...Shh.
- **Noct** _(neutral)_: Noct. Octave. The lamps are mine. So is putting them out.
- **Noct** _(sad)_: Sweetrot runners come up the crossing at night looking for lamp-runners. Kids who'll carry for them. They look where it's lit.
- **Noct** _(neutral)_: Wick puts the lamps out when they come. Dark's the only thing down here that's free.
- **CHOICE:** What do you tell the Gutter Book?
  - > The truth. The ferrymen should know why.
    - **Noct** _(neutral)_: ...Fine. Tell them. Then they can keep a lookout instead of a grudge.
  - > Marsh gas. It happens.
    - **Noct** _(neutral)_: ...Marsh gas. Ottoline will know. She'll take her fifth anyway.
- [quest step: duel]
- [continue: duel]

**Scene `duel`** (event: `pf_quest_run(:NA_OCTAVE_LAMPS_OUT, :duel)`)

- **Noct** _(neutral)_: Wick wants to know if you're safe in the dark. Show it.
- [trainer battle] OCTAVE_SINGER Noct (v50)
  - on won:
    - **Noct** _(neutral)_: ...Good. Now you know where the dark is.
    - **Noct** _(neutral)_: Corvin has beds at the infirmary. I'll take them in the morning. Thank you.
    - [the Octave remembers that you helped Noct: the gauntlet order]
    - [if `quest_flag(:SELF, :told) == :covered`]
      - [quest complete: covered]
    - [else]
      - [quest complete: truth]
  - on lost:
    - **Noct** _(neutral)_: ...Again. When you can see better.

**Scene `after`** (event: `pf_quest_run(:NA_OCTAVE_LAMPS_OUT, :after)`)

- **Noct** _(neutral)_: The lamps stay lit now. The kids sleep at Corvin's. Wick sulks. ...It's fine.

#### Bedside Manner (`NA_BEDSIDE_MANNER`)

*Chapter 21 · the Infirmary, Corvin Mott's Infirmary, Mirefen (map 223) · rank 1 · 2 points · unlock `badges >= 18`*

CHALK, IN A ROUND HAND: INFIRMARY NEEDS VISITORS. NOT DOCTORS. JUST VISITORS. - W.

**Quest log steps:** `ask`: The Infirmary wants visitors for the Quiet Ward's patients. · `beds`: Sit with three of the Quiet Ward's patients. · `return`: Go back to the front ward and say how the visits went.

**Reward:** AUDINITE; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:NA_BEDSIDE_MANNER, :offer)`)

- **Wenlow** _(happy)_: You're back! Hi! Sorry. Hi. I'm doing rounds and I've got forty patients and two hands, and the Doctor says talking helps.
- **Wenlow** _(neutral)_: Their eyes move under the glass, did he tell you? Like they're dreaming. So I talk to them. Will you? Just three. They like new voices.
- **CHOICE:** Sit with the patients?
  - > Of course.
    - [quest accepted]
    - [quest step: beds]
    - **Wenlow** _(happy)_: Thank you! Start with Missus Garrow by the window, she likes the weather.
  - > Not now.
    - **Wenlow** _(neutral)_: That's all right. They're not going anywhere. Sorry. Doctor's joke.

**Scene `bed`** (event: `pf_quest_run(:NA_BEDSIDE_MANNER, :bed)`)

- *You sit and talk for a while: the weather, the road, the Festival. Under the glass, an eye moves.*
- [if `quest_count(:SELF, :beds) >= 3`]
  - [quest step: return]

**Scene `return`** (event: `pf_quest_run(:NA_BEDSIDE_MANNER, :return)`)

- **Wenlow** _(happy)_: They liked you. I can tell. Mister Coyle's hand twitched, that's practically a party.
- **Wenlow** _(neutral)_: Here. Matron, the Ward's Audino, came in with this round her neck. A heartstone, the Doctor says. She's too old for fighting, and you've got a ring now.
- **Wenlow** _(happy)_: Bring it back and show her sometime! She'd like that.
- [quest complete]

**Scene `corvin_offer`** (event: `pf_quest_run(:NA_BEDSIDE_MANNER, :corvin_offer)`)

- **Corvin** _(sad)_: You read the board. He chalked that up the week he started. I've not had the heart to rub it out.
- **Corvin** _(neutral)_: He talked to them. Every one. Said their eyes moved. ...They do. I checked. I'm a doctor.
- **CHOICE:** Sit with the patients?
  - > I'll sit with them.
    - [quest accepted]
    - [quest step: beds]
    - **Corvin** _(deadpan)_: Missus Garrow, by the window, first. She likes the weather. So he said.
  - > Not now.
    - **Corvin** _(neutral)_: They'll keep. That's the problem with them.

**Scene `corvin`** (event: `pf_quest_run(:NA_BEDSIDE_MANNER, :corvin)`)

- **Corvin** _(neutral)_: Mister Coyle's hand twitched, the night nurse says. That's practically a party. His words.
- **Corvin** _(sad)_: He left something for you. Labelled, of course. He labelled everything.
- *A pink stone on a loop of bandage, and a tag in round handwriting: FOR THE ONE WITH THE SINGING RING. SHOW MATRON SOMETIME!*
- **Corvin** _(deadpan)_: Matron's heartstone. She's too old for fighting. I'm too old for most things. Take it before I get sentimental. It's bad for the patients.
- [quest complete]

#### Dogs of the Moon Market (`NA_MOON_MARKET_DOGS`)

*Chapter 17 · Six-Fingers Ottoline, the Moon Market, Underveil (map 423) · rank 1 · 3 points · unlock `badges >= 15`*

CHALK: BARONS' KENNEL. THREE CAGES. NOBODY SAW NOTHING.

**Quest log steps:** `ask`: Ottoline has a job at the Barons' kennel. · `cages`: Open the three kennel cages behind the Moon Market. · `return`: The cages are open. See Ottoline.

**Reward:** HOUNDOOMINITE, DARKINIUMZ; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:NA_MOON_MARKET_DOGS, :offer)`)

- **Six-Fingers Ottoline** _(neutral)_: The Barons starve Houndoom for the pit fights. Starved dogs bite harder. I want the dogs out and the Barons embarrassed. Mostly the second.
- **Six-Fingers Ottoline** _(smug)_: There's a prize in the kennel-master's lockbox. You get it. I get the story.
- **CHOICE:** Take the job?
  - > Open the cages.
    - [quest accepted]
    - [quest step: cages]
  - > Not my business.
    - **Six-Fingers Ottoline** _(deadpan)_: Everything down here is your business. You just don't know it yet.

**Scene `cage`** (event: `pf_quest_run(:NA_MOON_MARKET_DOGS, :cage)`)

- *The latch gives. A thin Houndoom looks at you, then at the open door, then it's gone into the dark.*
- [if `quest_count(:SELF, :cages) >= 3`]
  - [quest step: return]
  - **Kennel-master Grisk** _(angry)_: HEY! Those were Baron property! ...You know what, I'm not paid enough. Take the box. Take the whole thing.

**Scene `return`** (event: `pf_quest_run(:NA_MOON_MARKET_DOGS, :return)`)

- **Six-Fingers Ottoline** _(happy)_: The whole market saw. The Barons will be furious for a week. Beautiful.
- **Six-Fingers Ottoline** _(neutral)_: Your cut. A pit champion's heartstone. Don't sell it down here; everyone will know where you got it.
- *Under the kennel-master's stool, wrapped in a betting slip: a sliver of black glass. Nobody comes to claim it.*
- [quest complete]

#### The Memory Kata (`NA_MEMORY_KATA`)

*Chapter 19 · Six-Fingers Ottoline, the Last Rung, Ironreach (map 260) · rank 2 · 4 points · unlock `badges >= 17`*

CHALK: PAWN SHELF, TOP ROW. A WARDGUARD STONE. THE OWNER WANTS IT GONE TO SOMEONE WHO'LL USE IT.

**Quest log steps:** `ask`: Buy the Wardguard heartstone off Ottoline's pawn shelf ($20,000).

**Reward:** LUCARIONITE, FIGHTINIUMZ; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:NA_MEMORY_KATA, :offer)`)

- **Six-Fingers Ottoline** _(neutral)_: Top shelf. A Wardguard unit's ring-stone. Pawned here the winter after Marrowgate. The man who pawned it comes in every year to look at it.
- **Six-Fingers Ottoline** _(neutral)_: This year he said sell it. To someone who'll use it. Twenty thousand. I'm sentimental, not stupid.
- **CHOICE:** Pay $20,000?
  - > Pay.
    - [if `money >= 20000`]
      - [quest accepted]
      - [pay $20000]
      - [continue: kata]
    - [else]
      - **Six-Fingers Ottoline** _(deadpan)_: Come back with twenty thousand. The stone isn't going anywhere.
  - > Not yet.
    - **Six-Fingers Ottoline** _(deadpan)_: It's waited fifteen years.

**Scene `kata`** (event: `pf_quest_run(:NA_MEMORY_KATA, :kata)`)

- [stage] Kaito is at the bar, wraps on, a cup of something he isn't drinking.
- **Kaito** _(neutral)_: It was my unit's. Memory's mother wore it, at Marrowgate. She could feel them through the gate. So could I.
- **Kaito** _(neutral)_: It remembers for me. Now it can remember for you. Use it on someone who deserves it.
- *Wrapped with the stone in the unit's old armband, and newer than both: a sliver of glass that hums like a struck gong. Someone has added it on one of those yearly visits.*
- [quest complete]
- **Kaito** _(neutral)_: Stand up. Again. That's the whole kata.

#### Clean Water (`NA_CLEAN_WATER`)

*Chapter 7 · a char-burner, Charwell (map 630) · rank 1 · 3 points · unlock `badges >= 5`*

Ossarian bone-char filters clean Nadir's poison. Someone is skimming the filter carts. Find who, then decide who you tell.

**Quest log steps:** `ask`: Follow the filter carts from the char-pits to the sump-folk. · `choose`: You know who's skimming. Who gets to know?

**Reward:** $3000; +3 pts. **Touches:** Hollow vs Directorate standing.

**Scene `offer`** (event: `pf_quest_run(:NA_CLEAN_WATER, :offer)`)

- **Charwell Char-Burner** _(neutral)_: Ossarian bone-char cleans three sump canals a week, when the carts actually reach the sluice.
- **Charwell Char-Burner** _(sad)_: Someone's been skimming sacks off the night wagon since last Thursday. Every cart reaches Mirefen two sacks light.
- **Charwell Char-Burner** _(neutral)_: Follow the lower canal and find who's taking them, before the Directorate sends inspectors down with batons.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:NA_CLEAN_WATER, :resolve)`)

- [quest step: choose]
- [stage] Behind the rusted lock-wheel at Lock Four, an elderly sump woman packs bone-char into cracked clay water-jugs.
- **Sump-Folk Grandmother** _(angry)_: Go on, shout for the brass coats. See if they care that Lock Four hasn't seen a clean cart since winter.
- **Sump-Folk Grandmother** _(sad)_: The Directorate routed our water quota uphill to the Spire gardens. My grandkids drink what comes off the brick.
- **CHOICE:** **Sump-Folk Grandmother**: So. Who are you going to tell?
  - > Reset the sluice locks so the carts reach Lock Four legally. (Harmony+2)
    - [se]
    - [stage] You crank the rusted sluice-wheel two notches east and re-chalk the cart schedule; clean runoff splits into Lock Four's basin.
    - **Sump-Folk Grandmother** _(happy)_: ...Look at that. Clear right down to the gravel.
    - [effects: RES+2]
    - **Charwell Char-Burner** _(happy)_: Didn't tell a soul, and the ledger still balances. Smartest fix this sump's seen all year. Here's your $3,000.
    - [quest complete]
  - > Report the skimming to the Directorate's bridge auditors. (Directorate+1)
    - [effects: MERIDIAN+1]
    - **Directorate Clerk** _(neutral)_: Skimming logged and reclaimed. Standard compliance stipend issued.
    - **Charwell Char-Burner** _(neutral)_: Auditors sealed the carts and fined the alley. Clean manifests, anyway. Take your pay.
    - [quest complete]
  - > Pass the cart timings to Maren's people.
    - [effects: HOLLOW+1]
    - **Hollow Runner** _(neutral)_: We'll guard Lock Four's barrels by night. The Directorate doesn't get to meter clean water.
    - **Charwell Char-Burner** _(neutral)_: Funny. The skimming stopped overnight, and the outer alleys aren't sick anymore. Take your fee, no questions asked.
    - [quest complete]
  - > Let me think about it.
    - **Sump-Folk Grandmother** _(sad)_: I'll wait by the lock until you've made up your mind.

**Scene `after`** (event: `pf_quest_run(:NA_CLEAN_WATER, :after)`)

- **Charwell Char-Burner** _(happy)_: The bone-char carts run steady now, and the water down at Lock Four tastes almost sweet.

#### A Five Out of Ten (`NA_NOODLE_SCORE`)

*Chapter 7 · the noodle-cart cook, Mirefen (map 220) · rank 1 · 2 points · unlock `badges >= 8`*

Mirefen's noodle cart rates its customers out of ten. Nobody has scored above a four. Corvin has a two and comes daily.

**Quest log steps:** `ask`: Find out how the noodle cart scores people. · `score`: Earn a five.

**Reward:** Alolan Grimer Lv 30 (POISONTOUCH); +2 pts. **Touches:** 15_COMEDY Nadir bit; Corvin (Ch7).

**Scene `offer`** (event: `pf_quest_run(:NA_NOODLE_SCORE, :offer)`)

- **Mirefen Noodle Cook** _(neutral)_: Three out of ten. Slouched posture, chewed too loud. Next!
- **Corvin** _(deadpan)_: I got a two yesterday, and I didn't even speak.
- **Mirefen Noodle Cook** _(neutral)_: You sighed over the broth, Doctor. That's a full-point deduction.
- **Corvin** _(neutral)_: Best kelp-bone broth in Nadir, and he runs it like an ethics tribunal. Nobody's ever broken a four.
- **Mirefen Noodle Cook** _(neutral)_: Sit. Eat. Don't ask for extra chili unless you can handle honest criticism.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:NA_NOODLE_SCORE, :resolve)`)

- [quest step: score]
- [stage] Behind the counter, a glossy Alolan Grimer scrubs a greasy iron ladle until it shines like silver.
- **CHOICE:** **Mirefen Noodle Cook**: Swamp-pepper noodles. Eat. Then impress me.
  - > Compliment the broth: "Best soup in Nadir!"
    - **Mirefen Noodle Cook** _(neutral)_: Flattery. Three out of ten. Try again when you've got eyes.
    - **Corvin** _(deadpan)_: Still beats my two.
  - > Tip double: "Keep the change."
    - **Mirefen Noodle Cook** _(angry)_: Bribery. Two out of ten. Same tier as the Doctor.
    - **Corvin** _(angry)_: Excuse me?
  - > Thank the Alolan Grimer for keeping the pots spotless.
    - [se]
    - [script]
    - [stage] The Alolan Grimer freezes, blinks wide delighted eyes and lets out a proud bubbly trill. The cook drops his ladle.
    - **Mirefen Noodle Cook** _(sad)_: ...Twelve years on this corner. Not one customer ever thanked Scrubs.
    - **Mirefen Noodle Cook** _(happy)_: Five. Out. Of. Ten. Highest mark I've ever awarded.
    - **Corvin** _(shocked)_: FIVE?! I took out his nephew's appendix last winter and I'm still stuck at a TWO?!
    - **Mirefen Noodle Cook** _(neutral)_: Your bedside manner is a two, Doctor. Kid, take Scrubs's little cousin. Trained on spotless copper.
    - **Corvin** _(angry)_: I am demanding a formal recount!
    - [quest complete]
  - > Step back from the cart for now.
    - **Mirefen Noodle Cook** _(neutral)_: Broth stays hot whenever you want another shot at a five.

**Scene `after`** (event: `pf_quest_run(:NA_NOODLE_SCORE, :after)`)

- **Mirefen Noodle Cook** _(happy)_: The chalkboard still says '5/10 - THANKED SCRUBS'. The Doctor's been sulking over his noodles all week!

#### Pit Ringer (`NA_PIT_RINGER`)

*Chapter 9 · the Iron Pit announcer, the Iron Pit, Ironreach (map 263) · rank 2 · 4 points · unlock `badges >= 7`*

An unlicensed pit in the old mine shafts: six bouts, the first five back to back, and the house brings a brass formation for the last one.

**Quest log steps:** `ask`: Win the Iron Pit gauntlet on the Colosseum floor. · `formation`: The final bout: the Brass Formation.

**Reward:** Falinks Lv 38 (DEFIANT); +4 pts. **Touches:** Kaito / Ironreach Open foreshadowing.

**Scene `offer`** (event: `pf_quest_run(:NA_PIT_RINGER, :offer)`)

- **Iron Pit Announcer** _(happy)_: LADIES, GENTLEMEN, AND PEOPLE HIDING FROM DIRECTORATE TAX COLLECTORS! Welcome to the Iron Pit!
- **Iron Pit Announcer** _(happy)_: Six bouts! Five back to back with zero heals! One brass formation waiting at the bottom of the bracket!
- **Iron Pit Announcer** _(neutral)_: Step into the chalk circle and let me narrate your questionable life choices!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:NA_PIT_RINGER, :resolve)`)

- **CHOICE:** **Iron Pit Announcer**: Ready to step onto the Colosseum dirt for the Iron Pit main event?
  - > Enter the Iron Pit ring!
    - **Iron Pit Announcer** _(happy)_: FIRST UP: Brodd, banned from three taverns! Then Mavka, Foreman Tullo, Hask, and the Pit's own Old Gunnel!
    - [gauntlet, no healing] CUEBALL Brodd (v50) -> CRUSHGIRL Mavka (v50) -> FOREMAN Tullo (v50) -> BLACKBELT Hask (v50) -> BLACKBELT Gunnel (v50) on `:COLOSSEUM`
      - on won:
        - [heal]
        - [quest step: formation]
        - **Iron Pit Announcer** _(shocked)_: FIVE DOWN! The house patches you up for the closer. Now drop the iron portcullis. IT'S THE BRASS FORMATION!
        - [battle] Falinks Lv 38 (DEFIANT)
          - on caught:
            - **Iron Pit Announcer** _(happy)_: CAUGHT RIGHT IN FRONT OF THE BLEACHERS! The Brass Formation belongs to our new Pit Ringer!
            - [quest complete]
          - on won:
            - **Iron Pit Announcer** _(shocked)_: OH! THE BRASS LINE BREAKS, AND THE TINY REAR TROOPER JUST REFUSED TO STEP BACK!
            - [stage] The smallest brass trooper marches out of formation and snaps a crisp salute at your boot.
            - [script]
            - **Iron Pit Announcer** _(happy)_: Unbelievable! The runt's defecting to the challenger! Somebody put that on a playbill!
            - [quest complete]
          - on lost:
            - **Iron Pit Announcer** _(neutral)_: The Brass Formation holds the line! Dust off and step back into the Pit anytime!
          - on fled:
            - **Iron Pit Announcer** _(neutral)_: Tactical retreat! The Pit stays open whenever you want a rematch!
      - on lost:
        - **Iron Pit Announcer** _(neutral)_: Down in the bracket! Heal up and ring the bell again anytime. The Pit loves a comeback!
  - > Not yet. Let me prep my team.
    - **Iron Pit Announcer** _(happy)_: The crowd's patient! Mostly! Ring the bell when you're ready!

**Scene `after`** (event: `pf_quest_run(:NA_PIT_RINGER, :after)`)

- **Iron Pit Announcer** _(happy)_: The Pit still chants your name on Friday nights. Even Warden Kaito dropped by to watch the replay!

#### The Lift Strike (`NA_LIFT_STRIKE`)

*Chapter 16 · the lift-workers' union, Midstair (map 830) · rank 3 · 4 points · unlock `badges >= 14`*

The cable-lift workers have stopped every lift between Zenith and Nadir. The Directorate wants them moving by morning.

**Quest log steps:** `ask`: Talk to both sides of the Midstair lift strike. · `choose`: Carry the union's demands up, or the Directorate's orders down.

**Reward:** $6000; +4 pts. **Touches:** Directorate vs Hollow standing; Mandate state.

**Scene `offer`** (event: `pf_quest_run(:NA_LIFT_STRIKE, :offer)`)

- **Lift-Workers Steward** _(angry)_: Three lifts snapped cables last month, and Zenith docked our hazard pay for 'maintenance delays'.
- **Lift-Workers Steward** _(angry)_: Every cage between Zenith and Nadir stays braked until they bolt steel safety brakes on the shafts!
- **Directorate Officer** _(angry)_: Step off the counterweight, kid. Directorate freight moves by sunrise, union or no union.
- **Lift-Workers Steward** _(neutral)_: Directorate's marching down Cage Four right now. Pick which side of the shaft you're standing on.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:NA_LIFT_STRIKE, :resolve)`)

- [quest step: choose]
- **CHOICE:** **Directorate Officer**: Well? The cages hang silent over the drop. Whose orders are you carrying?
  - > Stand with the union and drive off the Directorate strikebreakers! (Battle)
    - [trainer battle] MERIDIAN_DIRECTORATE Grane (v59) on `:FACTORY`
      - on won:
        - **Directorate Officer** _(shocked)_: Tch... stand down, squad. Tell Directorate Logistics to ship the brake assemblies by noon.
        - [effects: HOLLOW+1]
        - **Lift-Workers Steward** _(happy)_: Heard that clang all the way from the Sump! Safety brakes go on first, THEN the lifts roll. The crews pooled $6,000 for you.
        - [quest complete]
      - on lost:
        - **Lift-Workers Steward** _(sad)_: Tough Directorate team. Catch your breath on Cage Two and try again when you're ready.
  - > Broker a written safety-audit truce both sides sign. (Harmony+2)
    - [se]
    - [stage] You lay the union's snapped cable beside the Directorate's liability clause. Neither side can argue with sheared steel.
    - **Directorate Officer** _(neutral)_: ...Fine. One inspection per shift, brakes from Zenith stock. Put the cages back on line.
    - **Lift-Workers Steward** _(happy)_: No bruises and new steel on the shafts. Take our pooled $6,000, mediator.
    - [effects: RES+2]
    - [quest complete]
  - > Deliver the Directorate's emergency-reopen order down the shaft. (Directorate+1)
    - [effects: MERIDIAN+1]
    - **Directorate Officer** _(neutral)_: Orderly. The lifts roll at dawn.
    - **Lift-Workers Steward** _(sad)_: Figures. Take your courier fee and go.
    - [quest complete]
  - > I need a moment before stepping in.
    - **Lift-Workers Steward** _(neutral)_: Cages aren't moving till we settle this.

**Scene `after`** (event: `pf_quest_run(:NA_LIFT_STRIKE, :after)`)

- **Lift-Workers Steward** _(happy)_: Cables hum smooth between Zenith and Nadir now, and every brake gets checked at shift change.

#### Lamplighter Kids (`NA_LAMPLIGHTER_KIDS`)

*Chapter 9 · Pip's friend from the lamp-runners, Ironreach (map 260) · rank 2 · 3 points · unlock `badges >= 7`*

Three lamp-runner children went into the old sumps after a rumour of treasure. Their lamps are running out.

**Quest log steps:** `ask`: Find the three lamp-runners in the flooded shafts. · `out`: Lead them out before the last lamp dies.

**Reward:** EXPCANDYM x3; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:NA_LAMPLIGHTER_KIDS, :offer)`)

- **Lamp-Runner Kid** _(panic)_: Three of our junior lamp-runners snuck down into the flooded sumps looking for 'sump jewels'! Their oil wicks only last twenty minutes!
- **Lamp-Runner Kid** _(sad)_: Please — follow their flickers down Shaft B and bring them back before the dark swallows them!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:NA_LAMPLIGHTER_KIDS, :resolve)`)

- **CHOICE:** **Lamp-Runner Kid**: Down in the dark sump, two lamps are guttering low. How do you route the rescue?
  - > Link all three kids' half-lit lanterns together in a chain to light the dry upper catwalk!
    - [quest step: out]
    - [se]
    - *Side by side, the three little oil lamps throw a wide golden circle across the dark timber catwalk — revealing a shiny purple gem clutched in the youngest runner's pocket!*
    - [script]
    - *A furious wild Sableye drops from the ceiling rafters, chattering angrily at its missing gem!*
    - **CHOICE:** The 'treasure' was a wild Sableye's hoard!
      - > Have the kid bow and return the gem peacefully. (Harmony+1)
        - *The lamp-runner sets the glittering stone gently on a crate. Sableye inspects it, gives an approving chirp, and even escorts the kids' lanterns back to the stairs!*
        - [effects: RES+1]
        - **Lamp-Runner Kid** _(happy)_: All three back dry and smiling — and nobody got bit! Take these Exp. Candies!
        - [quest complete]
      - > Hold the line and battle the Sableye while the kids sprint up!
        - [battle] Sableye Lv 40 (PRANKSTER)
          - on caught:
            - *You catch the territorial Sableye cleanly, and the kids cheer all the way up the sump ladder!*
            - **Lamp-Runner Kid** _(happy)_: Saved the kids AND made a shiny-eyed new friend! Take these Exp. Candies!
            - [quest complete]
          - on won:
            - *The Sableye retreats into the crystal cleft, grumbling, while all three kids scramble safely back to Ironreach!*
            - **Lamp-Runner Kid** _(happy)_: You kept every single runner safe! Take these Exp. Candies!
            - [quest complete]
          - on lost:
            - **Lamp-Runner Kid** _(sad)_: That Sableye hits hard in the dark! Heal up and head back down quick!
          - on fled:
            - *You grab the kids' sleeves and sprint out while Sableye reclaims its stone — everyone makes it out safely!*
            - **Lamp-Runner Kid** _(happy)_: Close call, but all three are safe! Here's your Exp. Candies!
            - [quest complete]
  - > Split up down separate flooded tunnels.
    - **Lamp-Runner Kid** _(panic)_: No — one lamp alone can't see the drop-offs! Keep the lanterns overlapping in one chain!
  - > Let me check my gear first.
    - **Lamp-Runner Kid** _(sad)_: Hurry back — their wicks won't hold forever!

**Scene `after`** (event: `pf_quest_run(:NA_LAMPLIGHTER_KIDS, :after)`)

- **Lamp-Runner Kid** _(happy)_: The juniors stick to main street now — no more sump treasure hunts!

#### Sweetrot (`NA_SWEETROT`)

*Chapter 17 · a Sweetrot vendor, the Moon Market, Underveil (map 423) · rank 4 · 4 points · unlock `switch(150)`*

The Sweetrot vendors woke from Pecharunt's spell craving tea. Terrible tea. One cup in particular.

**Quest log steps:** `ask`: Find the tea the vendors keep asking for. · `cup`: Brew it.

**Reward:** Poltchageist Lv 72 (HOSPITALITY); +4 pts. **Touches:** Running gag 1 (Larch's kelp tea).

**Scene `offer`** (event: `pf_quest_run(:NA_SWEETROT, :offer)`)

- **Sweetrot Vendor** _(sad)_: Ever since Pecharunt's sugar-fog broke, I can't stand the taste of honey. Makes my teeth ache.
- **Sweetrot Vendor** _(neutral)_: I need the foulest, bitterest, most punishing cup of tea in Velmora to reset my tongue.
- **Sweetrot Vendor** _(neutral)_: Something strong enough to strip barnacles off a hull. Know anyone who brews that?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:NA_SWEETROT, :resolve)`)

- **CHOICE:** **Sweetrot Vendor**: Which tea could possibly cure a Pecharunt sugar-hangover?
  - > Wire Tidewatch Station for Professor Larch's infamous Kelp Tea!
    - [quest step: cup]
    - [se]
    - [stage] A Galepost parcel lands within the hour: a dented thermos with a note in sharp red ink.
    - **Sweetrot Vendor** _(neutral)_: There's a note. 'IT IS MEDICINAL KELP INFUSION, NOT FLOOR STRIPPER. RETURN MY THERMOS. - I. LARCH'
    - [stage] The vendor takes one brave sip and shudders down to his boots.
    - **Sweetrot Vendor** _(happy)_: ...Sweet mercy, that tastes like a shipwreck! I can taste salt again!
    - [script]
    - [stage] A tiny, delighted Poltchageist rises out of the emerald dregs, whisking the bitter foam.
    - **Sweetrot Vendor** _(happy)_: Keep the little brewer. Apparently it thinks Professor Larch's tea is haute cuisine!
    - [quest complete]
  - > Offer sweet Elowen berry chamomile.
    - **Sweetrot Vendor** _(panic)_: Ugh, no, MORE sweetness?! Think salty, mossy, borderline-undrinkable. Something a tired coastal professor drinks!
  - > I'll think on it.
    - **Sweetrot Vendor** _(sad)_: Please hurry. If I smell one more sugar-plum I'll faint.

**Scene `after`** (event: `pf_quest_run(:NA_SWEETROT, :after)`)

- **Sweetrot Vendor** _(happy)_: We've got a standing order for three tins of 'Larch's Kelp Special' every month now. She's furious AND flattered!

#### Two Lucarios (`NA_GARRET`)

*Chapter 9 · Six-Fingers Ottoline, Ironreach's lower shafts (map 263) · rank 3 · 3 points · unlock `switch(123)`*

A foreign trainer is asking every pit-fighter in Ironreach the same question about his Lucario.

**Quest log steps:** `ask`: Find the foreigner in the lower shafts. · `fight`: Answer his question in battle.

**Reward:** BLACKBELT; +3 pts. **Touches:** CAMEOS.md #3 'Two Lucarios' (FESTIVAL_GARRET).

**Scene `offer`** (event: `pf_quest_run(:NA_GARRET, :offer)`)

- **Six-Fingers Ottoline** _(neutral)_: Stranger from overseas has been down in the lower shafts asking every brawler the same odd question: whether a Lucario fights for its trainer's pride or its own heart.
- **Six-Fingers Ottoline** _(neutral)_: Name's Garret. Got aura sparks cracking off his knuckles. Want to go down and answer him in a proper match?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:NA_GARRET, :resolve)`)

- **CHOICE:** **Six-Fingers Ottoline**: Garret's waiting down by the lower ring. Step in and answer his challenge?
  - > Answer Garret's challenge in battle!
    - [quest step: fight]
    - **Garret** _(neutral)_: Good eyes. Words don't tell me anything — show me how your team answers under pressure.
    - [trainer battle] FESTIVAL_GARRET Garret (v1) on `:COLOSSEUM`
      - on won:
        - **Garret** _(happy)_: Heh... steady feet, clean call. That's the answer I came all this way to hear.
        - **Six-Fingers Ottoline** _(happy)_: First time I've seen him smile all week! Here's a Black Belt from the pit house — well fought.
        - [quest complete]
      - on lost:
        - **Garret** _(neutral)_: Not bad — tighten your guard and come back when you're ready for round two.
  - > Let me heal up first.
    - **Six-Fingers Ottoline** _(neutral)_: He's not going anywhere until someone gives him an honest bout.

**Scene `after`** (event: `pf_quest_run(:NA_GARRET, :after)`)

- **Six-Fingers Ottoline** _(happy)_: Garret left a note saying Ironreach fights cleaner than half the arenas back home.

#### Mother Gutter's Ledger (`NA_GUTTER_DEBTS`)

*Chapter 17 · Mother Gutter, the Moon Market, Underveil (map 423) · rank 1 · 4 points · unlock `badges >= 15`*

Three debtors in the Moon Market owe the oldest sump-baron in Nadir. Collect, pay it yourself, or forgive it. She'll know either way.

**Quest log steps:** `ask`: Settle with the Bandage Peddler, the Lantern Smith and the Sump Broker in the Moon Market. Then square up with Mother Gutter.

**Reward:** +4 pts. **Touches:** Nadir independence arc (S149); Nyx bond flavour. Mother Gutter pays in person: $8000 and Black Sludge..

#### Hot Soup on the Desk (`CB_CORVIN_WENLOW_1`)

*Chapter 8 · Wenlow, Mirefen Quiet Ward (map 223) · rank 2 · 2 points · unlock `badges >= 5`*

Help Wenlow sneak a bowl of hot broth onto Dr. Corvin's desk before he collapses from a double shift.

**Quest log steps:** `ask`: Distract Dr. Corvin's chart review while Wenlow sets down the broth.

**Reward:** SITRUSBERRY x3; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_CORVIN_WENLOW_1, :offer)`)

- [script]
- **Wenlow** _(neutral)_: Psst — \PN! Remember my Ebbmouth bandage tin? Made it to Mirefen! Only slight snag: Dr. Corvin hasn't eaten since yesterday's ward rounds, and he's been snapping at anyone who comes near his desk with a tray.
- **Wenlow** _(happy)_: Chansey's tapping my tin with the wooden ladle as our signal! If you keep him talking for ten seconds, I'll slide this hot ginger-kelp broth right next to his ledger before his Crobat rats me out!
- [script]
- **Corvin** _(deadpan)_: ...Wenlow. My Crobat is hanging two feet above your head, and I can smell Mirefen ginger root through three layers of oilcloth and a plague mask.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_CORVIN_WENLOW_1, :resolve)`)

- **CHOICE:** **Corvin**: Well, \PN? Since my apprentice recruited an accomplice for culinary ambush, what clinical emergency brings you to my desk?
  - > Ask him seriously about Sweetrot antidote titration ratios.
    - **Corvin** _(neutral)_: Hmph. Finally someone who asks a sensible question — three parts marsh-saline to one part charcoal distillate, never heated past... wait.
    - [script]
    - **Wenlow** _(happy)_: BOOM! Bowl landed! Chansey slipped the spoon right under his elbow while he was explaining titration!
    - **Corvin** _(sad)_: ...Incorrigible boy. Fine. If I don't drink it, you'll trip over a MooMoo Milk tray next and soak all forty charts.
  - > Tell Dr. Corvin straight that forty cots need their doctor upright.
    - [script]
    - **Corvin** _(surprised)_: ...Blunt as a bone-saw. Even Crobat stopped glaring at the steam — traitors, all three of you.
    - **Wenlow** _(happy)_: Told you \PN doesn't bluff, Doc! Eat while the broth's hot — I promise I already restocked every bandage roll in the north aisle!
  - > I'll step out before Dr. Corvin prescribes me bedrest.
    - **Wenlow** _(panic)_: Don't abandon the soup mission now! Swing back before it goes cold!
    - [end scene]
- **Corvin** _(deadpan)_: Hmph. Not half bad, Wenlow — barely oversalted. Both of you take these Sitrus Berries from the ward pantry and get some honest sleep before I lock the doors.
- **Wenlow** _(happy)_: Yes!! He actually picked up the spoon! Best Mirefen supper of the week, \PN!
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_CORVIN_WENLOW_1, :after)`)

- **Wenlow** _(happy)_: Empty bowl sitting neat beside his ledger, and Corvin only grumbled twice when Chansey wiped his desk! I'm calling that a medical miracle.

#### The Gem It Won't Eat (`PD_SABLEYE_WARD`)

*Chapter 8 · Ward Nurse, Mirefen Quiet Ward (map 223) · rank 2 · 2 points · unlock `badges >= 5`*

Befriend the Quiet Ward's faithful Sableye that refuses to eat a single crystal off its sleeping trainer's hand.

**Quest log steps:** `ask`: Bring a fresh Hard Stone snack to the Quiet Ward's Sableye.

**Reward:** STARPIECE; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PD_SABLEYE_WARD, :offer)`)

- [script]
- **Ward Nurse** _(sad)_: Look quietly past the third curtain — see that little Sableye perched on the folding stool beside Cot Twelve?
- **Ward Nurse** _(sad)_: Pokédex says Sableye live to devour glittering gems, yet its trainer was Fixed in the sump-mist last winter, hand turned clear as quartz — and that little creature hasn't touched a single facet of her fingers.
- **Ward Nurse** _(neutral)_: It's getting thin sitting vigil day and night, and it hisses at my metal tweezers. Will you offer it a plain, clean mineral Hard Stone so it keeps its strength up?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PD_SABLEYE_WARD, :resolve)`)

- **CHOICE:** **Ward Nurse**: Its jeweled eyes are locked straight onto yours. How should we offer the stone?
  - > Kneel at eye level and hold the Hard Stone out on a flat palm.
    - [script]
    - **Ward Nurse** _(surprised)_: Look at that — didn't even bare its claws. Sniffed your wrist, glanced back once at its trainer's blanket, then took the stone gently in both paws and crunched it clean!
    - **Ward Nurse** _(happy)_: Dr. Corvin says Pokémon understand grief faster than people do. Watching that little one, I believe him.
  - > Set the Hard Stone quietly beside the foot of the cot and step back.
    - [script]
    - **Ward Nurse** _(happy)_: Smart and gentle. It hopped down the second you gave it room, devoured every crumb, and then climbed right back up to rest its chin on the blanket edge.
    - **Ward Nurse** _(sad)_: Never leaves her side for more than ten heartbeats.
  - > Let me wash my hands at the basin first.
    - **Ward Nurse** _(neutral)_: Good ward habit. The little watcher will be right on its stool when you return.
    - [end scene]
- [script]
- **Ward Nurse** _(happy)_: Oh — look what it pulled out from behind the stool leg and pressed into your palm: a gleaming Star Piece! It wants you to keep fighting until these cots wake up.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_SABLEYE_WARD, :after)`)

- **Ward Nurse** _(happy)_: Our faithful little Sableye's eating properly every evening now — and still guarding its trainer's hand without a scratch on the crystal.

#### Red Steel (`ER_C16_1`)

*Chapter 16 · Moon Market Collector, Underveil - Moon Market (map 423) · rank 1 · 1 points · unlock `badges >= 15`*

Show the collector a Scizor.

**Quest log steps:** `ask`: Show the collector a Scizor.

**Reward:** $2550, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C16_1, :offer)`)

- **Moon Market Collector** _(neutral)_: In Underveil's Moon Market I collect crimson steel—and rumour says Scizor's carapace puts every forged blade to shame!
- **Moon Market Collector** _(neutral)_: Show me a live Scizor so I can feast my eyes on perfection?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Moon Market Collector** _(neutral)_: Oh, exquisite taste! Bring a Scizor by my Moon Market stall—strictly looking, no haggling!
  - > Not now.
    - **Moon Market Collector** _(neutral)_: Rare steel waits for no rush. Swing back if you ever coat a Scyther in glory.

**Scene `turnin`** (event: `pf_quest_run(:ER_C16_1, :turnin)`)

- [if `party_has(:SCIZOR)`]
  - **Moon Market Collector** _(neutral)_: That satin crimson gleam—the lethal snap of those pincers! Finest treasure I'll never own! Take this purse!
  - [quest complete]
- [else]
  - **Moon Market Collector** _(neutral)_: No Scizor gleaming beside you yet? Keep searching—living crimson steel is worth the hunt!

**Scene `after`** (event: `pf_quest_run(:ER_C16_1, :after)`)

- **Moon Market Collector** _(neutral)_: Commissioned a silverpoint sketch of your Scizor to hang dead-centre behind my velvet counter.

#### Lamp Oil (`ER_C17_1`)

*Chapter 17 · Throat Cave-Guide, The Throat (map 852) · rank 1 · 1 points · unlock `badges >= 16`*

Take the guide's lamp oil to the Blindwater ferryman.

**Quest log steps:** `ask`: Take the guide's lamp oil to the Blindwater ferryman. · `report`: Tell Throat Cave-Guide it was delivered.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_1, :offer)`)

- **Throat Cave-Guide** _(neutral)_: The Blindwater Ferryman's down to dry wick and damp soot—crossing ink-black cave water with no bow-lamp is a quick way to meet stalagmites.
- **Throat Cave-Guide** _(neutral)_: Could you carry this sealed tin of clear lamp oil over to the Blindwater Ferryman at The Blindwater?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Throat Cave-Guide** _(neutral)_: Steady hands! Bring the tin straight to the Blindwater Ferryman over at The Blindwater.
  - > Not now.
    - **Throat Cave-Guide** _(neutral)_: Alright—hope he likes poling across pitch-black water by echo alone.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_1, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Throat Cave-Guide** _(neutral)_: Bow-lamp burning bright across the Blindwater? Good work in dark country—take your silver!
  - [quest complete]
- [else]
  - **Throat Cave-Guide** _(neutral)_: Still carrying that tin of lamp oil? Deliver it to the Blindwater Ferryman at The Blindwater.

**Scene `after`** (event: `pf_quest_run(:ER_C17_1, :after)`)

- **Throat Cave-Guide** _(neutral)_: Not a single bumped hull since. Even the sump-merchants tip him extra for the bright lantern.

**Scene `handoff`** (event: `pf_quest_run(:ER_C17_1, :handoff)`)

- **Blindwater Ferryman** _(neutral)_: Clear, smokeless lamp oil! Now I can spot every sunken rock—tell that Throat guide he's a gem!
- [quest step: report]

#### Out of Great Balls (`ER_C17_4`)

*Chapter 17 · Throat Hunter, The Throat (map 852) · rank 1 · 1 points · unlock `badges >= 16`*

Bring the hunter 2 Great Balls.

**Quest log steps:** `ask`: Bring the hunter 2 Great Balls.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_4, :offer)`)

- **Throat Hunter** _(neutral)_: Rare cave-dwellers are crawling right past my Throat ambush blind, and my satchel's clean out of Great Balls after three stubborn breakouts!
- **Throat Hunter** _(neutral)_: Could you haul me 2 Great Balls before the best prize slips back into the fissures?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Throat Hunter** _(neutral)_: Sharp deal! Two Great Balls—I'll keep my boots quiet behind this boulder.
  - > Not now.
    - **Throat Hunter** _(neutral)_: Fine—guess that big cavern brute walks free another night.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_4, :turnin)`)

- [if `item_qty(:GREATBALL) >= 2`]
  - [hand over GREATBALL]
  - **Throat Hunter** _(neutral)_: Two crisp Great Balls—now let's see what crawls out of the Throat next! Here's your cut!
  - [quest complete]
- [else]
  - **Throat Hunter** _(neutral)_: Still short those 2 Great Balls? Grab two at any Poké Mart when you surface!

**Scene `after`** (event: `pf_quest_run(:ER_C17_4, :after)`)

- **Throat Hunter** _(neutral)_: Snagged a wicked rare cavern-dweller on the very first toss. That second Great Ball's my lucky charm now.

#### The Lost Journal (`ER_C17_7`)

*Chapter 17 · Throat Explorer, The Throat (map 852) · rank 1 · 1 points · unlock `badges >= 16`*

Find the explorer's journal in the Lightless Deep.

**Quest log steps:** `ask`: Find the explorer's journal in the Lightless Deep. · `report`: Bring it back to Throat Explorer.

**Reward:** $2700, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C17_7, :offer)`)

- **Throat Explorer** _(neutral)_: Dodged falling stone in Lightless Deep B1F and dropped my survey journal—six months of cave bearings and safe ledges inside!
- **Throat Explorer** _(neutral)_: If you're brave enough for Lightless Deep B1F, could you rescue my map-book?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Throat Explorer** _(neutral)_: True explorer's nerve! Check Lightless Deep's lower floor—B1F—brown leather clasp.
  - > Not now.
    - **Throat Explorer** _(neutral)_: Don't blame you—it's pitch ink down there. I'll wait by the Throat torches.

**Scene `turnin`** (event: `pf_quest_run(:ER_C17_7, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Throat Explorer** _(neutral)_: Every bearing, every drop-shaft intact! You just saved six months of lantern-oil—take this bounty!
  - [quest complete]
- [else]
  - **Throat Explorer** _(neutral)_: No waxed survey journal yet? Search down on the lower floor, Lightless Deep B1F.

**Scene `after`** (event: `pf_quest_run(:ER_C17_7, :after)`)

- **Throat Explorer** _(neutral)_: Finished the complete Lightless Deep atlas yesterday. Even marked the spot where you rescued my book!

**Scene `found`** (event: `pf_quest_run(:ER_C17_7, :found)`)

- *Resting dry on a flat ledge in the gloom lies a leather-clasped field journal brimming with meticulous ink cave-maps.*
- [quest step: report]

#### Open Mats (`SQ_OPEN_MATS`)

*Chapter 6 · Mentor Tove, any Kaito Proving Dojo (its Envoy waits in each city's Pokémon Center) (map 111) · rank 1 · 2 points · unlock `badges >= 4`*

Kaito's dojo mentors will train a team up to the level its last act ended at, free, for anyone who has held the open mats in three cities.

**Quest log steps:** `spar`: Win the Sparring Master's Tactical Martial Spar or Full Six-Stance Bout in three different cities' Kaito Proving Dojos. · `report`: Three cities' mats held. Tell Mentor Tove, in any dojo.

**Reward:** +2 pts. **Touches:** .

### The Trial by Flames

#### The Little Crucible (`AS_LITTLE_CRUCIBLE`)

*Chapter 4 · Sergeant Brakka Emberhide, the Legion recruiting barge, Saltmere harbour (map 146) · rank 1 · 3 points · unlock `badges >= 2`*

WRIT OF FLAME: three bouts, back to back, no healing. Then the barge's mascot. Win and the Legion respects you. Lose and the Legion respects you less.

**Quest log steps:** `ask`: Fight the barge's three recruits in a row (no healing between bouts). · `mascot`: The recruits are beaten. Now face Cinderpaw, the barge's mascot.

**Reward:** $1200, CHARCOAL; +3 pts. **Touches:** Ashkaar flavour: honesty is law; signing up (flag :recruited) changes how later Legion NPCs greet you.

**Scene `offer`** (event: `pf_quest_run(:AS_LITTLE_CRUCIBLE, :offer)`)

- [stage] A black-hulled barge moored at the free harbour, a fire pit on deck ringed with rope. A banner: JOIN THE LEGION. MOST RECRUITS SURVIVE.
- **Sergeant Brakka** _(smug)_: In Ashkaar nobody asks who your mother was. They ask how hard you hit.
- **Sergeant Brakka** _(neutral)_: Saltmere's a free port, so we can hold bouts here. The Elowen crown hates it. That's a bonus.
- **Sergeant Brakka** _(neutral)_: Writ of Flame: three of my recruits, one after another, no potions between. Then you face Cinderpaw.
- **CHOICE:** Ask Brakka something?
  - > Will I get hurt?
    - **Sergeant Brakka** _(neutral)_: Yes.
    - **Sergeant Brakka** _(deadpan)_: Lying's a crime where I'm from. You'd be amazed how much faster recruitment goes.
  - > What's Cinderpaw?
    - **Sergeant Brakka** _(happy)_: Our mascot. A Litleo. Too wild to keep, too proud to leave. Bit three officers. Promoted twice.
  - > Let's fight.
- **CHOICE:** Take the Writ of Flame?
  - > Brand me.
    - [quest accepted]
    - **Sergeant Brakka** _(happy)_: Good. HERALD! Ring the pit!
    - [continue: bouts]
  - > Not yet.
    - **Sergeant Brakka** _(neutral)_: Honest answer. I respect that. Come back when it changes.

**Scene `bouts`** (event: `pf_quest_run(:AS_LITTLE_CRUCIBLE, :bouts)`)

- **Barge herald** _(happy)_: BOUT ONE! From the Cinder Cape, with a punch like a bad decision: RECRUIT REKK!
- [gauntlet, no healing] ASHKAAR_SOLDIER_M Rekk (v50) -> ASHKAAR_SOLDIER_F Vasha (v50) -> ASHKAAR_OFFICER Brakka (v50) on `:COLOSSEUM`
  - on won:
    - **Sergeant Brakka** _(smug)_: Three for three. You hit like an Ashkaari. That's the nicest thing I know how to say.
    - [quest step: mascot]
    - [continue: mascot]
  - on lost:
    - **Sergeant Brakka** _(neutral)_: Down. No shame in it. Some shame in it. Heal up and come back; the Writ stays yours.

**Scene `mascot`** (event: `pf_quest_run(:AS_LITTLE_CRUCIBLE, :mascot)`)

- **Barge herald** _(happy)_: AND NOW! UNDEFEATED ON THIS DECK! BITER OF OFFICERS! CINDERPAW!
- [battle] Litleo "Cinderpaw" Lv 21 (MOXIE)
  - on won:
    - *Cinderpaw shakes its smoking mane, looks at the crew, looks at you... and trots over to sit at your feet.*
    - **Sergeant Brakka** _(shocked)_: Huh. It's picked you. It's never picked anybody. It bit the last person who tried to pick it.
    - **Sergeant Brakka** _(neutral)_: Take it. In the Legion, strength chooses strength. Even the little ones.
    - [continue: sign]
  - on lost:
    - **Sergeant Brakka** _(deadpan)_: Cinderpaw remains undefeated. Cinderpaw is insufferable about it.

**Scene `sign`** (event: `pf_quest_run(:AS_LITTLE_CRUCIBLE, :sign)`)

- **Sergeant Brakka** _(neutral)_: One more thing. Recruitment papers. Sign and you're Legion-in-waiting. Means nothing yet. Means something later.
- **CHOICE:** Sign the papers?
  - > Sign.
    - **Sergeant Brakka** _(happy)_: Ha! Ember-recruit, then. Show that paper in Cindervault and someone will buy you a drink. Or fight you.
  - > Decline.
    - **Sergeant Brakka** _(neutral)_: Honest. Fine. The offer stands as long as you keep winning.
- *The Herald strikes the gong. Your brand goes up on the barge's little Wall of the Proven.*
- [quest complete]

#### Too Loud for the Choir (`AS_OCTAVE_TOO_LOUD`)

*Chapter 8 · Forte of the Octave, the Crucible on the caldera rim, Cindervault (map 240) · rank 1 · 3 points · unlock `badges >= 6`*

Writ of Flame: a Choir singer wants a Writ. The Crucible will hear her if she brings a second.

**Quest log steps:** `ask`: Find the singer outside the Crucible. · `legate`: Stand as Forte's second before Legate Varra Kosk. · `duel`: The Legate's trial: Forte fights her own second, in the Crucible.

**Reward:** $2000, HEATROCK; +3 pts. **Touches:** The Octave: Forte (6 of 8 in gym order); Ashkaar honesty (she must say who she is).

**Scene `offer`** (event: `pf_quest_run(:AS_OCTAVE_TOO_LOUD, :offer)`)

- [stage] Outside the Crucible's gate a young woman in a scorched Choir robe is arguing with a herald twice her size, and winning on volume.
- **Forte** _(angry)_: I can fight! Look at me! LOOK at me!
- [stage] The herald walks away. She turns on you, still shouting, then sees your badges and stops.
- **Forte** _(happy)_: Oh! You're a challenger. Brilliant. Forte. Octave. That's Bellows. Bellows, say hello. Not like that. Not on fire.
- **Forte** _(neutral)_: I want a Writ of Flame. The Legion. They won't hear a 'Choir child' without a second to stand for her. Will you stand for me?
- **CHOICE:** Stand as Forte's second?
  - > I'll stand for you.
    - [quest accepted]
    - [quest step: legate]
    - **Forte** _(happy)_: YES. The Legate's inside. Don't let me talk.
  - > Why do you want to join the Legion?
    - **Forte** _(neutral)_: Because everyone looks at us like we're sad. The Glassfall orphans. Poor things. I'm not a poor thing. I'm loud.
    - **Forte** _(neutral)_: Ask me again when you'll stand for me.

**Scene `legate`** (event: `pf_quest_run(:AS_OCTAVE_TOO_LOUD, :legate)`)

- [stage] The Crucible: a sand ring on the caldera rim. Legate Varra Kosk sits on the steps with a ledger on her knee.
- **Legate Varra Kosk** _(neutral)_: You told my herald you were twenty, from the Cinder Cape, and a Legion family. Which of those was true?
- **Forte** _(sad)_: ...None of them.
- **Legate Varra Kosk** _(neutral)_: Lying is a crime here. Not a large one. It ends the conversation. Unless your second has something to say.
- **CHOICE:** What do you say?
  - > Tell her who you are, Forte.
    - **Forte** _(neutral)_: ...I'm a Choir orphan. From the Glassfall. I sing. I'm also the strongest person in this ring, and I'm not sorry.
    - **Legate Varra Kosk** _(happy)_: There. That's a Writ's worth of truth. Now show me the strong part.
  - > She's the strongest singer you'll ever meet.
    - **Legate Varra Kosk** _(neutral)_: That's your truth, second. I asked for hers.
    - **Forte** _(neutral)_: ...I'm a Choir orphan. I sing. And I'm strong. That's all of it.
    - **Legate Varra Kosk** _(happy)_: Better. Now show me.
- **Legate Varra Kosk** _(neutral)_: The trial is simple. Fight your second. Win, or lose well. Both are honest.
- [quest step: duel]
- [continue: duel]

**Scene `duel`** (event: `pf_quest_run(:AS_OCTAVE_TOO_LOUD, :duel)`)

- **Forte** _(happy)_: Don't go easy. If you go easy I'll know and I'll shout.
- [trainer battle] OCTAVE_SINGER Forte (v50) on `:VOLCANIC`
  - on won:
    - **Forte** _(happy)_: Too loud? ...No. Just right. You were louder.
    - **Legate Varra Kosk** _(neutral)_: Lost well. Honestly. That is a Writ.
    - [stage] The Legate brands an iron token with Forte's mark. Forte holds it up to Bellows, who sneezes on it.
    - [the Octave remembers that you helped Forte: the gauntlet order]
    - [quest complete]
  - on lost:
    - **Legate Varra Kosk** _(neutral)_: She won. That's also a Writ, but not for you. Come back when your second can stand.

**Scene `after`** (event: `pf_quest_run(:AS_OCTAVE_TOO_LOUD, :after)`)

- **Forte** _(happy)_: I'm a Legion recruit AND I'm in the Octave. Vesper cried. Happy crying. I think.

#### Blacksmith's Pride (`AS_BLACKSMITHS_PRIDE`)

*Chapter 15 · Brann Holloway, the Hearthguild Hall, Cindervault, and Corvin Mott's Infirmary, Mirefen (after the Ring-Day) (map 244) · rank 1 · 0 points · unlock `!switch(195) && badges >= 13 && quest_done(:OS_RING_DAY) && !mega_ring`*

Bastian says the split ring is Brann's business.

**Quest log steps:** `ask`: Take the split ring to Brann at the Hearthguild Hall in Cindervault. · `setter`: Brann can't hold the chip steady. Ask Wenlow, at Corvin Mott's Infirmary in Mirefen, to set it. · `return`: Wenlow has set the chip. Take the ring back to Brann.

**Reward:** +0 pts. **Touches:** The Mega Ring's forging (AS_FORGE_REMEMBERS hands it over at 15 badges). Brann's hands shake near the chip: the Ch17 confession pays it off..

**Scene `split`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :split)`)

- [stage] Brann is at the great anvil. He glances up, sees the two gold halves in your palm, and sets his hammer down without a sound.
- **Brann** _(shocked)_: ...That's my stamp. The sulking one I sent Bastian. What'd that old goat do, drop a Rhydon on it?
- **Brann** _(angry)_: Split clean through. Forty-one rings I've cut for Warden seats and not one's even lost its polish—let alone cracked like cheap tin.
- **Brann** _(neutral)_: It sang, he told you. Sang and split. ...Stop right there. Don't tell me what note it hit. I'll melt it down and draw a fresh band today, and this one holds.
- [quest accepted]
- [stage] He works in tight silence. The broken gold vanishes into the crucible; a brighter band comes off the mandrel, filed until the bevel catches firelight. Then he lifts the colourless chip in his tongs—and the iron tips tremble.
- **Brann** _(sad)_: ...Hmph. Thirty years over molten slag, and these knuckles never twitched once.
- **Brann** _(deadpan)_: It's the draught. Too much black coffee before noon. Nothing to do with that stone.
- **Brann** _(neutral)_: Still—I won't seat a singing chip with unsteady iron. I need hands that don't flinch. Mott's boy in Mirefen. Pulled a red-hot slag flake out of my eyelid last summer and didn't blink once. Wenlow.
- **Brann** _(smug)_: Carry him the band and the chip at Corvin's Infirmary. Tell him the Fire Warden's calling in a favour—that'll get him moving before he drops his tea tray.
- [quest step: setter]

**Scene `waiting`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :waiting)`)

- **Brann** _(neutral)_: Mirefen. Mott's Infirmary—look for the apprentice with the dented bandage tin. Go on; staring at my hands won't make 'em steadier.

**Scene `wenlow`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :wenlow)`)

- **Wenlow** _(happy)_: Oh—hey! You're back! Sorry, just swapping dressings on bed four, mind the basin—
- **Wenlow** _(shocked)_: Wait. Hold on. The FIRE WARDEN wants ME to seat a WARDEN'S RING? Brann Holloway? The man who looks like an angry furnace with eyebrows?!
- **Wenlow** _(neutral)_: ...Breathe, Wenlow. Fine. It's just a splinter going in instead of coming out. Pull up that stool—hold the band flat against the tray, don't breathe on it.
- [stage] He lifts the chip with the fine brass tweezers from his dented bandage tin. Behind the curtain a sleeping patient sighs. The chip settles dead-true into the bezel, the prongs fold shut, and the stone rings out—one clear, pure note.
- **Wenlow** _(happy)_: Not even a wobble! Did you see that? Tell Holloway it didn't wobble a hair!
- **Wenlow** _(neutral)_: Funny... it's humming straight at you, not me. ...Makes a guy a tiny bit jealous. Go on, run it back to Cindervault before he paces a trench into his own floor.
- [quest step: return]

**Scene `return`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :return)`)

- [stage] Brann turns the set ring beneath the forge lamps, squinting down every prong.
- **Brann** _(neutral)_: ...Dead true. Not a hair off centre. Whatever Corvin grumbles, that boy's got a surgeon's hands.
- [continue: finish]

**Scene `alone`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :alone)`)

- **Brann** _(sad)_: ...Word reached the caldera about Mirefen. Yeah. I heard.
- **Brann** _(neutral)_: I was going to send you to that boy. Steadiest pair of hands I ever saw on somebody half my age.
- [stage] He lifts the chip himself. The tongs shudder, and he doesn't fight them—just breathes out, waits, and tries again. On the third try the gold closes tight and the chip lets out a single clear note.
- **Brann** _(deadpan)_: There. Only looks crooked if you squint at it.
- [continue: finish]

**Scene `finish`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :finish)`)

- **Brann** _(neutral)_: Not yours yet. A Holloway band rests in caldera ash till the gold forgets it was ever in two halves. And I've got a smith's pride to keep.
- **Brann** _(smug)_: Magnus Strade over in Cogsworth swears his steam-presses can outwork an anvil. Go beat him on his own floor—then come tell me if a press ever turned out a ring that sings.
- [quest complete]

#### The Forge Remembers (`AS_FORGE_REMEMBERS`)

*Chapter 17 · Brann Holloway, the Hearthguild Hall, Cindervault (after Blacksmith's Pride and Gym 15) (map 244) · rank 1 · 0 points · unlock `!switch(195) && badges >= 15 && quest_done(:AS_BLACKSMITHS_PRIDE)`*

Brann's ring is out of the ash.

**Quest log steps:** `ask`: Brann wants a word at the Hearthguild.

**Reward:** MEGARING, CAMERUPTITE; +0 pts. **Touches:** Gives the Mega Ring (Mega Evolution and Z-moves open, PrismfallMega::RING_BADGES) and the Cameruptite; takes the Split Ring..

**Scene `spare`** (event: `pf_quest_run(:AS_FORGE_REMEMBERS, :spare)`)

- **Brann** _(happy)_: Look who walked out of the smoke! Half Velmora marching to war and you still keep an appointment. Sit—not on that bench, I just pulled tongs off it.
- **Brann** _(neutral)_: So. Cogsworth. Strade's presses ever turn out anything that sings? ...Hah. Thought not.
- [stage] He wipes pale caldera ash off a small iron box and clicks the latch: a clean gold band, and locked in its claws the colourless chip.
- **Brann** _(neutral)_: Pulled it from the ash at dawn. Whole through and through. The gold's forgotten it was ever cracked.
- [if `switch(146)`]
  - **Brann** _(sad)_: That boy's steadiness is sitting inside this band. Don't forget him when you raise your hand.
- [else]
  - **Brann** _(happy)_: Next time you're in Mirefen, tell Mott's apprentice his setting held through caldera ash. Tell him the Fire Warden said so.
- [hand over SPLITRING]
- [if `choice(:ch8_lightstone) == :dominar`]
  - **Brann** _(sad)_: I haven't forgotten the Light Stone, mind. 'It belongs to his people,' you said. ...Leave it. The ring doesn't hold a grudge, so neither will I. Not today.
- **Brann** _(neutral)_: And take this too. My Camerupt, Kiln—if you've stood across from her, you remember the smell of singed boots.
- **Brann** _(neutral)_: Every heartstone's got a twin buried somewhere. Hers rolled out of the slag chutes this spring, still hot to the glove. This mountain grows 'em like lowland hills grow cobbles.
- [script]
- [if `mega_stones > 1`]
  - **Brann** _(neutral)_: Hear that chime from your pack? Every heartstone you've been carrying just woke up at once. Reckon they've been waiting on this band longer than you have.
- **Brann** _(deadpan)_: That chip still singing at you? ...Don't answer. A man my age sleeps light enough already.

#### Kiln's Twin (`AS_KILNS_TWIN`)

*Chapter 17 · Brann Holloway, the Hearthguild Hall, Cindervault (once you wear his ring) (map 244) · rank 1 · 0 points · unlock `switch(195) && badges >= 16 && mega_ring && choice(:ch12_ruin_ponr) != :ruin`*

Brann has something to go with the ring.

**Quest log steps:** `ask`: Brann wants a word at the Hearthguild Hall in Cindervault.

**Reward:** CAMERUPTITE; +0 pts. **Touches:** Brann's Camerupt, Kiln (Gym 7).

**Scene `offer`** (event: `pf_quest_run(:AS_KILNS_TWIN, :offer)`)

- **Brann** _(happy)_: Look who strolled out of the soot! Pull up a stool—not that bench, I just set hot tongs down on it.
- **Brann** _(neutral)_: How's the band sitting on your knuckle? ...Actually, shut up, don't tell me. One complaint and I'll melt it down and forge it over from scratch.
- **Brann** _(neutral)_: Here—something to break it in properly. My Camerupt, Kiln. If you've stood across from her on my forge floor, you still remember the smell of singed boot-leather.
- **Brann** _(neutral)_: Every heartstone's got a twin buried deeper in the vein. Hers rolled straight out of the slag chutes this spring, still hot through a double-hide glove. This mountain grows 'em like lowland creeks grow pebbles.
- [quest complete]
- [if `mega_stones > 1`]
  - **Brann** _(neutral)_: Hear that chime rattling in your pack? Every quiet stone you've been hauling woke up the second that band locked on your hand. Reckon they've been waiting on my anvil longer than you have.
- **Brann** _(deadpan)_: Pocket it quick before she looks over. Kiln hates me handing out her keepsakes—I told her you're just borrowing it.

**Scene `after`** (event: `pf_quest_run(:AS_KILNS_TWIN, :after)`)

- **Brann** _(neutral)_: Kiln's glared at my apron twice since you left. Keep telling her that stone's on loan, all right?

#### Old Cinder (`AS_OLD_CINDER`)

*Chapter 17 · Roost-keeper Tarn, Pyre Keep, the Dragon Roosts (map 248) · rank 1 · 3 points · unlock `badges >= 15`*

WRIT: The war-Charizard Old Cinder will not leave the high roost. Its rider fell at the front. Bring it down, honourably.

**Quest log steps:** `ask`: Roost-keeper Tarn wants Old Cinder brought down from the high roost. · `fight`: Face Old Cinder on the high roost.

**Reward:** CHARIZARDITEX, DRAGONIUMZ; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:AS_OLD_CINDER, :offer)`)

- **Roost-keeper Tarn** _(sad)_: Old Cinder's rider died on the Rimed Sands. Since then it won't come down. It won't eat. It burns anyone who climbs.
- **Roost-keeper Tarn** _(neutral)_: In Ashkaar we don't put a dragon down for grief. We give it a fight worth having. Then it remembers it's alive.
- **CHOICE:** Climb to the high roost?
  - > I'll fight it.
    - [quest accepted]
    - [quest step: fight]
    - **Roost-keeper Tarn** _(neutral)_: Say true or say nothing, up there. It can tell.
  - > Not yet.
    - **Roost-keeper Tarn** _(neutral)_: It's not going anywhere. That's the trouble.

**Scene `fight`** (event: `pf_quest_run(:AS_OLD_CINDER, :fight)`)

- *On the high roost, a scarred black-eyed Charizard lifts its head. A cracked Legion harness still hangs from its neck.*
- [battle] Charizard "Old Cinder" Lv 72 (SOLARPOWER)
  - on won:
    - *Old Cinder folds its wings and lowers its head to you, the way it must once have lowered it to its rider.*
    - *From the harness, Tarn unclips a stone as black as the Pyre Road, with a blue flame caught in it.*
    - **Roost-keeper Tarn** _(neutral)_: Its war-stone. It hasn't worn it since. It wants you to have it. Don't argue with a dragon.
    - *Sewn into the harness strap beside the stone is a sliver of blue-black glass. A rider's keepsake from the Glassfall.*
    - [quest complete]
  - on lost:
    - *Old Cinder turns its back and curls around the empty saddle again.*

#### The Brazier Writ (`AS_BRAZIER_WRIT`)

*Chapter 18 · Legate Varra Kosk, the Crucible, Cindervault (map 240) · rank 2 · 4 points · unlock `badges >= 16`*

WRIT OF THE BRAZIER: the Crucible keeps one heartstone for one who earns it without being born to a dragon.

**Quest log steps:** `ask`: Answer the brazier's question before Legate Kosk.

**Reward:** SALAMENCITE, FIRIUMZ; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:AS_BRAZIER_WRIT, :offer)`)

- **Legate Varra Kosk** _(neutral)_: The Crucible keeps a heartstone for a dragon-rider who wasn't born to a dragon. In forty years nobody has taken it.
- **Legate Varra Kosk** _(neutral)_: The oath is one question, at the brazier. Lie and the writ burns. Ashkaar law.
- [quest accepted]
- **CHOICE:** **Legate Varra Kosk**: Why do you fight?
  - > For the people I've met.
    - [continue: sworn]
  - > Because I'm good at it.
    - [continue: sworn]
  - > I don't know yet.
    - **Legate Varra Kosk** _(smug)_: The first honest answer in forty years.
    - [continue: sworn]
  - > For the glory of Ashkaar.
    - **Legate Varra Kosk** _(deadpan)_: ...No. The brazier says otherwise. The writ burns. Come back when you'll say true.

**Scene `sworn`** (event: `pf_quest_run(:AS_BRAZIER_WRIT, :sworn)`)

- **Legate Varra Kosk** _(neutral)_: Say true, and the fire keeps you. The writ is yours.
- *She takes a blue stone with a red heart from a niche above the brazier. It is hot enough that she hands it over in tongs.*
- **Legate Varra Kosk** _(neutral)_: And the brazier's own sliver. The Choir tuned it to our fire after the Glassfall. Your Warden's ring will hear it.
- [quest complete]

#### Seven Bouts (`AS_SEVEN_BOUTS`)

*Chapter 8 · Legate Varra Kosk, the Crucible, Cindervault (map 240) · rank 1 · 4 points · unlock `badges >= 6`*

The Crucible's entry rite: seven legion fighters, back to back, on the caldera floor. No items. No healing. No complaining.

**Quest log steps:** `bouts`: Win seven bouts in a row on the Crucible floor (no healing, no bag). · `brand`: Receive your brand from the Legate.

**Reward:** CHARCOAL, FIRESTONE; +4 pts. **Touches:** Ashkaar recruitment flag from the Saltmere barge is honoured here (skip bout 1).

**Scene `offer`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :offer)`)

- **Legate Varra Kosk** _(neutral)_: The Crucible's rite is seven bouts. Seven of the Legion, one after another, on the caldera floor.
- **Legate Varra Kosk** _(neutral)_: No potions. No healing between. Nobody complains, because complaining is a statement and statements here are under oath.
- [if `quest_flag(:AS_LITTLE_CRUCIBLE, :recruited)`]
  - **Legate Varra Kosk** _(smug)_: You signed Brakka's paper on the Saltmere barge. Ember-recruit. That's one bout fought already, in my book.
- **CHOICE:** Take the Crucible's rite?
  - > Seven bouts. Now.
    - [quest accepted]
    - **Legate Varra Kosk** _(neutral)_: Herald. Ring the sand.
    - [continue: start]
  - > Not yet.
    - **Legate Varra Kosk** _(neutral)_: An honest 'not yet'. The sand will keep.

**Scene `again`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :again)`)

- **Legate Varra Kosk** _(neutral)_: Back for the rite. From the first bout, then. The sand doesn't remember who it nearly beat.
- **CHOICE:** Fight the seven bouts?
  - > Ring the sand.
    - [continue: start]
  - > Not yet.
    - **Legate Varra Kosk** _(neutral)_: Then rest. Honestly.

**Scene `start`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :start)`)

- [if `quest_flag(:AS_LITTLE_CRUCIBLE, :recruited)`]
  - **Crucible Herald** _(happy)_: ON THE SAND! SIGNED ON THE SALTMERE BARGE, BRANDED BY SERGEANT BRAKKA HERSELF: EMBER-RECRUIT \PN!
  - **Crucible Herald** _(neutral)_: The barge's paper is honoured. Bout one is FOUGHT. To bout two!
  - [continue: bout2]
- [else]
  - **Crucible Herald** _(happy)_: ON THE SAND! FROM ELOWEN, WITH A WARDEN'S BADGES AND NOBODY'S PAPERS: CHALLENGER \PN!
  - [continue: bout1]

**Scene `bout1`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :bout1)`)

- **Crucible Herald** _(happy)_: BOUT ONE! Recruit Orrin! He's been waiting all morning and he's said so, under oath, four times!
- [script]
- [trainer battle] ASHKAAR_SOLDIER_M Orrin (v50) on `:VOLCANIC`
  - on won:
    - [continue: bout2]
  - on lost:
    - [continue: fell]

**Scene `bout2`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :bout2)`)

- **Crucible Herald** _(happy)_: BOUT TWO! Legionnaire Tavi! Three years on the Pyre Road, and she's never once said she enjoyed it!
- [script]
- [trainer battle] ASHKAAR_SOLDIER_F Tavi (v50) on `:VOLCANIC`
  - on won:
    - [continue: bout3]
  - on lost:
    - [continue: fell]

**Scene `bout3`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :bout3)`)

- **Crucible Herald** _(happy)_: BOUT THREE! Hollen of the Slag Ward! The sand's warm now! Hollen's warmer!
- [script]
- [trainer battle] ASHKAAR_SOLDIER_M Hollen (v50) on `:VOLCANIC`
  - on won:
    - [continue: bout4]
  - on lost:
    - [continue: fell]

**Scene `bout4`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :bout4)`)

- **Crucible Herald** _(happy)_: BOUT FOUR, AND IT'S A DOUBLE! Ember-rider Ilka brings two at once! She says it's fair! It is, technically!
- [script]
- [trainer battle] ASHKAAR_EMBER_RIDER Ilka (v50) on `:VOLCANIC`
  - on won:
    - [continue: bout5]
  - on lost:
    - [continue: fell]

**Scene `bout5`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :bout5)`)

- **Crucible Herald** _(happy)_: BOUT FIVE! Legionnaire Senna! She asked to be fifth! She says the fifth bout is where people start lying to themselves!
- [script]
- [trainer battle] ASHKAAR_SOLDIER_F Senna (v50) on `:VOLCANIC`
  - on won:
    - [continue: bout6]
  - on lost:
    - [continue: fell]

**Scene `bout6`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :bout6)`)

- **Crucible Herald** _(happy)_: BOUT SIX! Rusk the Quiet! He hasn't said a word since the Pyre Road! Nobody's sure if that's an oath or a cold!
- [script]
- [trainer battle] ASHKAAR_SOLDIER_M Rusk (v50) on `:VOLCANIC`
  - on won:
    - [continue: bout7]
  - on lost:
    - [continue: fell]

**Scene `bout7`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :bout7)`)

- [stage] The Herald lowers the brazier-screens. The sand ring's heat changes: dry and old, like the inside of a dragon's den.
- **Crucible Herald** _(neutral)_: BOUT SEVEN. The Legate's adjutant, Captain Corran. On the Den's own ground.
- **Legate Varra Kosk** _(neutral)_: Corran fights the way Wyrmrest fights. Consider it a preview. Consider it a courtesy.
- [script]
- [trainer battle] ASHKAAR_OFFICER Corran (v50) on `:DRAGONS_DEN`
  - on won:
    - [quest step: brand]
    - [continue: brand]
  - on lost:
    - [continue: fell]

**Scene `fell`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :fell)`)

- **Crucible Herald** _(neutral)_: DOWN! On the sand, honestly! The Crucible thanks the challenger!
- **Legate Varra Kosk** _(neutral)_: No shame in it. Some shame in it. The rite starts again from the first bout whenever you're ready.

**Scene `brand`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :brand)`)

- **Crucible Herald** _(happy)_: SEVEN! SEVEN FOR SEVEN! RING THE SAND!
- **Legate Varra Kosk** _(neutral)_: Seven bouts. No bag, no rest. And you didn't complain once, which I'm told is rarer than the winning.
- [stage] The Legate heats a small iron in the brazier and presses it, briefly, to the leather of your bag strap. It smells of hot leather and something like pride.
- **Legate Varra Kosk** _(neutral)_: The Crucible's brand. Legion fighters will step aside for it on the Pyre Road. Some of them will want to fight you for it. Let them.
- [heal]
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:AS_SEVEN_BOUTS, :after)`)

- **Legate Varra Kosk** _(neutral)_: Branded on my sand. If you ever want the higher writs, they're on the Herald's board in the Hall of Oaths.

#### The Lava-Tube Terror (`AS_DRUDDIGON`)

*Chapter 8 · a Hearthguild smith, The Cinderhorn (map 664) · rank 2 · 4 points · unlock `badges >= 6`*

A Druddigon has made the Cinderhorn lava tubes its own. Three smiths' Pokemon came back scorched. The Legion wants it beaten, not killed.

**Quest log steps:** `ask`: Track the Druddigon through the lava tubes (follow the scorched claw marks). · `den`: Fight it in its den.

**Reward:** Druddigon Lv 37 (ROUGHSKIN); +4 pts. **Touches:** Honesty law: report how the fight really went (lying costs a fine).

**Scene `offer`** (event: `pf_quest_run(:AS_DRUDDIGON, :offer)`)

- **Hearthguild Smith** _(sad)_: A wild Druddigon claimed the east lava tube three mornings ago. Scorched two bellows-tenders and cracked my best tongs in half.
- **Hearthguild Smith** _(neutral)_: Legion law: beat it cleanly, don't break its spirit, and tell the Crucible Herald the truth when you come back down.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AS_DRUDDIGON, :resolve)`)

- **CHOICE:** **Hearthguild Smith**: The claw grooves lead straight into the glowing tube. Going in?
  - > Follow the scorched claw marks and face the Lava-Tube Terror!
    - [quest step: den]
    - [stage] In the orange glow of the basalt tube, a scarred Druddigon flares its crimson crest and slams both claws onto the rock.
    - [script]
    - [battle] Druddigon Lv 37 (ROUGHSKIN)
      - on caught:
        - **Crucible Herald** _(happy)_: Caught cleanly in its own volcanic den! Plain strength needs no boasting. Well done.
        - [quest complete]
      - on won:
        - [stage] The Druddigon shakes soot off its snout, studies your team with grudging respect and nudges your empty Poké Ball forward.
        - [script]
        - **Crucible Herald** _(neutral)_: Well, outlander? Did the Cinderhorn wyrm fold in one blow, or did it make you bleed for the tunnel?
        - **CHOICE:** **Crucible Herald**: Under Ashkaar Honesty Law, tell the Crucible exactly how it went.
          - > "It fought hard. Bruised us good before it yielded."
            - **Crucible Herald** _(happy)_: Ha! Good answer. Ashkaar hates braggarts worse than cowards. Your name and your dragon go in the Crucible rolls.
            - [effects: RES+1]
            - [quest complete]
          - > "Barely broke a sweat. One hit and it ran crying."
            - [pay $500]
            - **Crucible Herald** _(angry)_: Your boots are smoking and your knees are ash-grey, kid. That's a $500 vanity fine!
            - **Crucible Herald** _(neutral)_: The dragon still respects you. Don't waste that telling Isenmar tall tales.
            - [quest complete]
      - on lost:
        - **Hearthguild Smith** _(sad)_: Rough Skin and volcanic heat are brutal together! Cool off and try the den again anytime.
      - on fled:
        - **Hearthguild Smith** _(neutral)_: Lived to fight another round. Head back down whenever you're braced.
  - > Not yet. Let me prep for the Volcanic heat.
    - **Hearthguild Smith** _(neutral)_: Smart. Watch out for Rough Skin in close quarters.

**Scene `after`** (event: `pf_quest_run(:AS_DRUDDIGON, :after)`)

- **Hearthguild Smith** _(happy)_: The lava tubes are clear for forge-hauling again, and we even unblocked the basking vent for the wild dragons.

#### Adequate Swords (`AS_ADEQUATE_SWORDS`)

*Chapter 8 · the owner of ADEQUATE SWORDS, Cindervault market, the Forge Terraces (map 240) · rank 1 · 2 points · unlock `badges >= 6`*

A rival shop has opened across the lane: EXCELLENT SWORDS. The owner of ADEQUATE SWORDS suspects a lie. Lying is a crime.

**Quest log steps:** `test`: Test the blades at EXCELLENT SWORDS, across the lane. · `court`: Take the result to the Honest Court: the Oath-Scribe in the Hall of Oaths, Pyre Keep. · `home`: Tell ADEQUATE SWORDS what the court said.

**Reward:** METALCOAT; +2 pts. **Touches:** 15_COMEDY Ashkaar honest-signs bit; the Oath-Scribe's 'Excellent' cases (247).

**Scene `offer`** (event: `pf_quest_run(:AS_ADEQUATE_SWORDS, :offer)`)

- **Adequate Swords** _(neutral)_: You've a Warden's badges. Good. I need a witness, and witnesses here have to be able to hit things.
- **Adequate Swords** _(angry)_: Look across the lane. EXCELLENT SWORDS. Painted last week. In gold.
- **Adequate Swords** _(neutral)_: Lying's a crime in Ashkaar. If her swords are only adequate, that sign's a lie, and the Honest Court will have it down by supper.
- **Adequate Swords** _(neutral)_: I can't test them. I'm the other shop. You can. Ask her for a blade-test and see if they're as good as the paint says.
- **CHOICE:** Test the swords at EXCELLENT SWORDS?
  - > I'll test them.
    - [quest accepted]
    - **Adequate Swords** _(happy)_: Ha! Be honest about it. That's the only rule. Well. That and don't get cut.
  - > Are your swords any good?
    - **Adequate Swords** _(neutral)_: They're adequate. It says so on the sign. I'd be arrested otherwise.
    - **Adequate Swords** _(neutral)_: Ask me again when you'll do the test.

**Scene `test`** (event: `pf_quest_run(:AS_ADEQUATE_SWORDS, :test)`)

- **Kessa of Excellent Swords** _(neutral)_: A blade-test? From HIM? ...Fine. Sharpness rules: my blades against your team. The last edge still standing decides.
- **Kessa of Excellent Swords** _(smug)_: If my swords are only adequate, I'll paint the sign over myself. In front of everyone. In beige.
- [trainer battle] CRUSHGIRL Kessa (v50) on `:VOLCANIC`
  - on won:
    - **Kessa of Excellent Swords** _(shocked)_: ...You beat my blades. That's not the test, mind. The test is whether they're sharp.
    - *You look at her Honedge's edge. You look at Doublade's. You have never seen steel this good. You don't know much about steel, and you can still tell.*
    - **Kessa of Excellent Swords** _(neutral)_: Well? Say true. The Honest Court will ask you the same thing, word for word.
    - [quest step: court]
    - **Kessa of Excellent Swords** _(happy)_: Off you go, then. The Hall of Oaths, up at Pyre Keep. The Oath-Scribe hears shop cases. He has a whole plinth for the word 'excellent'.
  - on lost:
    - **Kessa of Excellent Swords** _(smug)_: Sharp enough for you? Heal up and test them again. Honest work takes as long as it takes.

**Scene `court`** (event: `pf_quest_run(:AS_ADEQUATE_SWORDS, :court)`)

- **Oath-Scribe** _(neutral)_: A shop case. ADEQUATE against EXCELLENT. My nine hundred and forty-first 'excellent'. Witness, the oath first.
- **Oath-Scribe** _(neutral)_: Say true or say nothing. Are the swords of EXCELLENT SWORDS excellent?
- **CHOICE:** What do you swear?
  - > They're excellent.
    - **Oath-Scribe** _(neutral)_: Then the sign is true and stays up. EXCELLENT SWORDS is excellent. Recorded.
    - **Oath-Scribe** _(neutral)_: And ADEQUATE SWORDS? Also true. Two honest shops on one lane. That almost never happens.
  - > They're adequate.
    - *The brazier in the middle of the hall spits once, loudly, and everyone in the hall turns to look at you.*
    - **Oath-Scribe** _(deadpan)_: The flame disagrees. So does my ledger: you beat her blades and you held them up to the light. Try again.
    - **Oath-Scribe** _(neutral)_: Are they excellent?
    - **CHOICE:** ...
      - > They're excellent.
        - **Oath-Scribe** _(neutral)_: Recorded. The sign stays up. No fine for the first try; everyone flinches once.
- [quest step: home]
- **Oath-Scribe** _(neutral)_: Go and tell the plaintiff. Gently. They always take it hard.

**Scene `home`** (event: `pf_quest_run(:AS_ADEQUATE_SWORDS, :home)`)

- **Adequate Swords** _(sad)_: Excellent. Really excellent? ...The court said so?
- **Adequate Swords** _(neutral)_: Then she's not lying. Then I'm not the only honest shop on the lane. Then I've been glaring at an honest woman for a week.
- [stage] He takes a chisel off the bench, goes out to his sign, and cuts two new words under the old ones. It takes a while. He looks happier with every stroke.
- **Adequate Swords** _(happy)_: There. ADEQUATE SWORDS. (STILL.) A sign that's true twice. Take this. Keeps an edge, keeps a promise.
- [quest complete]
- **Adequate Swords** _(happy)_: I'm going to buy one of hers. For the shop. To remind me what excellent looks like.

**Scene `after`** (event: `pf_quest_run(:AS_ADEQUATE_SWORDS, :after)`)

- **Adequate Swords** _(happy)_: ADEQUATE SWORDS (STILL). Business is up. People trust a shop that loses honestly.

**Scene `sign`** (event: `pf_quest_run(:AS_ADEQUATE_SWORDS, :sign)`)

- *ADEQUATE SWORDS. And under it, freshly cut: (STILL.)*

**Scene `kessa_after`** (event: `pf_quest_run(:AS_ADEQUATE_SWORDS, :kessa_after)`)

- **Kessa of Excellent Swords** _(happy)_: He bought one of my swords. He's hung it over his counter with a little card: EXCELLENT. (NOT MINE.)

#### Afraid of Heights (`AS_AFRAID_OF_HEIGHTS`)

*Chapter 8 · Recruit Tamm, the Dragon Roosts, Pyre Keep (map 248) · rank 2 · 3 points · unlock `badges >= 8`*

A dragon-rider recruit is afraid of heights and has been assigned a Trapinch 'until he's ready'. He has been not-ready for two years.

**Quest log steps:** `train`: Spar with Tamm's Trapinch on the roost floor until it's ready (three spars). · `flight`: Vibrava wants to fly. Tamm does not.

**Reward:** Noibat Lv 36 (INFILTRATOR); +3 pts. **Touches:** 15_COMEDY Ashkaar bit; story/29 line 98 ('I'm afraid of heights. They don't know.').

**Scene `offer`** (event: `pf_quest_run(:AS_AFRAID_OF_HEIGHTS, :offer)`)

- **Recruit Tamm** _(sad)_: You know. Everyone knows. I told the Roost-mistress myself; I can't lie, it's the law, it's AWFUL.
- **Recruit Tamm** _(neutral)_: They gave me Grit until I'm 'ready'. Grit's a Trapinch. Trapinch don't fly. Neither do I. It's been two years.
- **Recruit Tamm** _(neutral)_: The Roost-mistress says a Trapinch gets its wings by fighting. If you spar with Grit... maybe one of us gets ready.
- **CHOICE:** Spar with Tamm's Trapinch?
  - > Let's train Grit.
    - [quest accepted]
    - **Recruit Tamm** _(happy)_: Really? Grit! Grit, we're TRAINING! ...Oh no. Oh no, that means flying eventually.
    - [continue: spar]
  - > Not now.
    - **Recruit Tamm** _(neutral)_: That's fine. Honestly fine. I'll be here. On the ground.

**Scene `spar`** (event: `pf_quest_run(:AS_AFRAID_OF_HEIGHTS, :spar)`)

- [if `quest_count(:SELF, :spars) >= 2`]
  - **Recruit Tamm** _(neutral)_: Third spar. Grit's been glowing at the edges since breakfast. I'm choosing not to think about it.
  - [trainer battle] ASHKAAR_SOLDIER_M Tamm (v52) on `:DRAGONS_DEN`
    - on won:
      - [quest step: flight]
      - [continue: flight]
    - on lost:
      - **Recruit Tamm** _(happy)_: We WON? Grit, we won! ...Don't tell anyone. No, wait, I have to. It's the law.
- [else]
  - [if `quest_count(:SELF, :spars) == 1`]
    - **Recruit Tamm** _(neutral)_: Again? Grit's ready. Grit's always ready. It's me that's the problem.
    - [trainer battle] ASHKAAR_SOLDIER_M Tamm (v51) on `:DRAGONS_DEN`
      - on won:
        - **Recruit Tamm** _(happy)_: Did you see that? Grit jumped! Almost a foot! That's practically altitude.
      - on lost:
        - **Recruit Tamm** _(shocked)_: Grit won? Grit WON. I'm going to need a minute.
  - [else]
    - [trainer battle] ASHKAAR_SOLDIER_M Tamm (v50) on `:DRAGONS_DEN`
      - on won:
        - **Recruit Tamm** _(neutral)_: That's one. Grit's not even upset. Grit likes you. Come back when you can; we'll be here. Low down.
      - on lost:
        - **Recruit Tamm** _(happy)_: Grit! You did it! ...Sorry. That was a spar. We're supposed to be helping each other.

**Scene `flight`** (event: `pf_quest_run(:AS_AFRAID_OF_HEIGHTS, :flight)`)

- [stage] Grit glows white. When the light goes, a green-winged Vibrava is buzzing in the air, delighted with itself. It grabs Tamm's collar.
- *The Vibrava lifts Recruit Tamm three feet off the roost floor. He screams. It's the happiest scream you've ever heard.*
- **Recruit Tamm** _(crying)_: I'M FLYING. I'M THREE FEET UP. THIS IS THE WORST AND BEST DAY OF MY LIFE.
- [stage] Grit puts him down. He sits on the floor for a while. A Noibat drops off a rafter and lands on his head.
- **Recruit Tamm** _(neutral)_: They assigned me this one too. For 'when I'm ready'. It keeps looking at me like it knows. It knows I'm not.
- **Recruit Tamm** _(happy)_: You take it. You're ready. It looks at you like it knows that too.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:AS_AFRAID_OF_HEIGHTS, :after)`)

- **Recruit Tamm** _(happy)_: Grit and I go up every morning now. Three feet. Then four. The Roost-mistress says by spring I'll be a rider. I said that's a lie. She said it's a forecast.

#### Ashes Home (`AS_ASHES`)

*Chapter 8 · the Legion quartermaster, Scaldwater (map 650) · rank 2 · 4 points · unlock `badges >= 8`*

A Nadir-born legionnaire died at the caldera. His Houndour won't leave his urn. Somebody has to carry both of them home to Scaldwater.

**Quest log steps:** `ask`: Carry the urn (and the Houndour) along the Sulfur Reach to Scaldwater. · `home`: Find his mother's house in Scaldwater.

**Reward:** Houndour Lv 34 (FLASHFIRE), RES+1; +4 pts. **Touches:** War arc: Ashkaar recruiting Nadir youths; Harmony.

**Scene `offer`** (event: `pf_quest_run(:AS_ASHES, :offer)`)

- **Legion Quartermaster** _(sad)_: Corporal Tovin. Nadir boy, signed Ashkaar's levy at seventeen. Held the caldera ridge through two sulfur squalls.
- **Legion Quartermaster** _(sad)_: His urn's packed for his mother in Scaldwater, except his Houndour won't let a single soldier touch the strap.
- **Legion Quartermaster** _(neutral)_: You're not wearing Legion brass. See if it'll let you walk them both home.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AS_ASHES, :resolve)`)

- [stage] A scarred Houndour sits on the wrapped urn, ears flat. When you kneel without reaching for a Poké Ball, it nudges the strap into your hand.
- **CHOICE:** **Legion Quartermaster**: Two roads along Sulfur Reach: the quiet upper ridge, or the short canyon where deserters prowl.
  - > Take the quiet upper ridge road so the urn and Houndour travel in peace.
    - [quest step: home]
    - [stage] The Houndour keeps pace at your heel all the way down the warm switchbacks, nose against the urn.
    - **Scaldwater Mother** _(sad)_: ...He always did send the quiet ones to carry his pack.
    - [stage] She takes the urn in both steady hands, then kneels to scratch behind the Houndour's scarred ear.
    - **Scaldwater Mother** _(sad)_: Good watch, cinder-pup. You brought him all the way to the porch.
    - **Scaldwater Mother** _(neutral)_: Now go on. Keep marching with someone who's coming back.
    - [script]
    - [quest complete]
  - > Take the short canyon road directly into Scaldwater. (Deserter ambush!)
    - **Deserter** _(angry)_: Silver-trimmed Legion urn fetches three weeks' rations. Set it down and keep walking.
    - [script]
    - *The scarred Houndour plants itself in front of the urn, hackles raised, and snarls straight at the deserter!*
    - [trainer battle] ASHKAAR_SOLDIER_M Deserter Rask (v56) on `:VOLCANIC`
      - on won:
        - [quest step: home]
        - **Deserter** _(panic)_: Crazy dog... keep the tin!
        - **Scaldwater Mother** _(sad)_: ...He always did send the quiet ones to carry his pack.
        - **Scaldwater Mother** _(sad)_: You guarded him all the way to my door. Good watch, cinder-pup.
        - **Scaldwater Mother** _(neutral)_: Now go on. Keep marching with someone who's coming back.
        - [script]
        - [quest complete]
      - on lost:
        - **Legion Quartermaster** _(sad)_: They came out of the steam vents fast. Heal up, or take the upper ridge road instead.
  - > Wait a moment first.
    - **Legion Quartermaster** _(sad)_: The Houndour's right beside the pack whenever you're ready.

**Scene `after`** (event: `pf_quest_run(:AS_ASHES, :after)`)

- **Legion Quartermaster** _(neutral)_: You did right by Tovin and his ma. More than half the generals would've managed.

#### The Egg Run (`AS_EGG_RUN`)

*Chapter 9 · the Roost-mistress, the Dragon Roosts, Cindervault (map 248) · rank 3 · 4 points · unlock `badges >= 12`*

Carry a warm dragon egg across the Cinderhorn to the far roost. Egg-hunters know the route. The egg must not get cold.

**Quest log steps:** `ask`: Cross the Cinderhorn with the egg; stay near lava vents to keep it warm. · `roost`: Hand the egg over at the far roost.

**Reward:** Axew Lv 1; +4 pts. **Touches:** Earliest Axew (wild only from Badge 17).

**Scene `offer`** (event: `pf_quest_run(:AS_EGG_RUN, :offer)`)

- **Cindervault Roost-Mistress** _(neutral)_: An Axew clutch egg needs carrying across the Cinderhorn ledges to the far roost before dusk. Let it chill and it won't hatch.
- **Cindervault Roost-Mistress** _(sad)_: Stay near the thermal lava vents to keep its shell warm — and watch for poachers watching the vents. Take the sling?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AS_EGG_RUN, :resolve)`)

- **CHOICE:** **Cindervault Roost-Mistress**: The wind across the upper basalt ledge is turning cold! How do you pace the egg run?
  - > Hop from thermal vent to thermal vent, ready to fight off any egg-hunter ambush!
    - [se]
    - *The egg pulses warm against your ribs beside Vent Two — right as an ambush steps out from behind the basalt stack!*
    - [trainer battle] ASHKAAR_EMBER_RIDER Poacher Krell (v57) on `:VOLCANIC`
      - on won:
        - [quest step: roost]
        - *At the far roost's warm stone nest, the egg wobbles hard in your palms — hairline cracks glowing softly in the dusk light!*
        - **Cindervault Roost-Mistress** _(happy)_: Well! It's already imprinted on your heartbeat from the climb! Keep the Axew egg close — you're its roost now!
        - [quest complete]
      - on lost:
        - **Cindervault Roost-Mistress** _(sad)_: Got the egg back safe to the hatchery before it chilled — heal up and try the vent run again!
  - > Sprint straight across the cold outer ridge without stopping at vents.
    - **Cindervault Roost-Mistress** _(panic)_: Too cold out on the windward rim! Duck back by the hearth and hop between the warm thermal vents next run!
  - > Let me prepare first.
    - **Cindervault Roost-Mistress** _(neutral)_: The incubator keeps it cosy until you're ready to run.

**Scene `after`** (event: `pf_quest_run(:AS_EGG_RUN, :after)`)

- **Cindervault Roost-Mistress** _(happy)_: Nothing grows fiercer — or gentler to its trainer — than a dragon raised from a Cinderhorn vent run.

#### The Trial of Truth (`AS_TRIAL_OF_TRUTH`)

*Chapter 8 · Herald Pyke, the Hall of Oaths, Pyre Keep (map 247) · rank 3 · 4 points · unlock `badges >= 7`*

Ashkaar judges a lie by combat. A Legion officer swears that the night Daro came to Cindervault's Foundry Gate, he only came to talk. You were there.

**Quest log steps:** `testify`: Testify before the Great Oath-Brazier in the Hall of Oaths. · `duel`: Your word contradicts Tribune Halden's. Defend it in the Hall, under oath rules.

**Reward:** FLAMEORB; silent: ; +4 pts. **Touches:** Daro at the Foundry Gate (Ch7) and who let him in; Ashkaar war politics.

**Scene `offer`** (event: `pf_quest_run(:AS_TRIAL_OF_TRUTH, :offer)`)

- **Herald Pyke** _(neutral)_: The Dominion convenes a Trial of Truth. Tribune Halden of the Legion has sworn an oath about the night at Cindervault's Foundry Gate.
- **Herald Pyke** _(neutral)_: Every witness who stood at that gate may answer it. You stood at that gate.
- **Herald Pyke** _(neutral)_: Say true, or say nothing. Both are honoured here. Lying is not.
- **CHOICE:** Testify before the brazier?
  - > I'll testify.
    - [quest accepted]
    - [continue: testify]
  - > Not today.
    - **Herald Pyke** _(neutral)_: The Trial waits. Oaths keep in this hall; it's the only place they do.

**Scene `testify`** (event: `pf_quest_run(:AS_TRIAL_OF_TRUTH, :testify)`)

- [stage] The Great Oath-Brazier. Tribune Halden stands at it with one palm on the bronze, in red lacquer, very still. The hall is full and very quiet.
- **Tribune Halden** _(neutral)_: I swear by the flame. Daro of the Ashmarch came to the Foundry Gate that night to talk. He laid no hand on the intake, and he never meant to.
- **Tribune Halden** _(neutral)_: He served twelve years in the Legion. He's loud. He has been cold every winter of his life. That isn't treason.
- **Tribune Halden** _(neutral)_: And the Legion had no part in it.
- **Herald Pyke** _(neutral)_: Witness. You stood beside Warden Holloway. Does his oath stand?
- **CHOICE:** What do you say?
  - > Daro said to crack the intake and let the Plate shatter.
    - **Herald Pyke** _(neutral)_: ...Say it again, for the scribe. Exactly.
    - *You say it exactly. Then you say what Brann said back, about the three hundred miners eating supper underneath it. Then you say what Daro said to that: 'Better buried on our own iron.'*
    - *The hall makes a sound like a held breath. Tribune Halden takes his palm off the bronze.*
    - **Tribune Halden** _(angry)_: Then your word and mine can't both stand at this fire. In Ashkaar that's settled the old way.
    - **Herald Pyke** _(neutral)_: Oath rules. Steel decides which word stands. Lose, and his oath stands. Win, and the Legion answers for it.
    - [quest step: duel]
    - [continue: duel]
  - > It was loud, and I was busy. I'll say nothing.
    - **Herald Pyke** _(neutral)_: Say true or say nothing. You said nothing. That is honoured in this hall.
    - **Tribune Halden** _(neutral)_: Then my oath stands.
    - **Herald Pyke** _(neutral)_: It stands because nobody answered it. That's not the same as true. The Trial is closed.
    - [quest complete: silent]
  - > His oath is true.
    - *The brazier in the middle of the hall roars up and spits a long tongue of fire straight at the vault.*
    - **Herald Pyke** _(angry)_: The flame says otherwise. You were at that gate. You heard him.
    - **Herald Pyke** _(neutral)_: A witness who lies at the fire is struck from the Trial. Go. Your word is worth nothing here today.
    - [quest failed]

**Scene `duel`** (event: `pf_quest_run(:AS_TRIAL_OF_TRUTH, :duel)`)

- [stage] Tribune Halden steps back from the brazier onto the hall's open floor. The crowd draws back to the plinths.
- **Tribune Halden** _(neutral)_: Under oath rules. No speeches. Just steel.
- [trainer battle] ASHKAAR_OFFICER Halden (v50) on `:VOLCANIC`
  - on won:
    - *Tribune Halden looks at his last Pokémon for a long moment. Then he walks back to the brazier and puts his palm on the bronze again.*
    - **Tribune Halden** _(sad)_: I withdraw my oath. The Foundry Gate locks from the inside. Somebody gave Daro a key.
    - **Tribune Halden** _(sad)_: I gave Daro a key. I have a sister in the Slag Ward. He told me it was to talk.
    - *Nobody in the hall moves. Somewhere in the gallery, an old legionnaire starts to clap, very slowly, and stops because nobody joins in.*
    - **Herald Pyke** _(neutral)_: Recorded. The Legion has admitted fault before the flame. I have kept this hall for thirty years. I have never written that line.
    - **Herald Pyke** _(neutral)_: The Dominion thanks the witness. It will not like you for it. Those are different things here.
    - [quest complete]
  - on lost:
    - **Tribune Halden** _(neutral)_: My oath stands. Not because it's true. Because you lost.
    - **Herald Pyke** _(neutral)_: That is the law, and it's an ugly one today. The Trial stays open. Come back and answer him again.

**Scene `after`** (event: `pf_quest_run(:AS_TRIAL_OF_TRUTH, :after)`)

- **Herald Pyke** _(neutral)_: Halden's withdrawn oath is on the fourth plinth now. People come up from the terraces to read it.

#### Dragonsworn (`AS_DRAGONSWORN`)

*Chapter 19 · Legate Varra Kosk, the Wyrmrest proving ground (map 460) · rank 5 · 5 points · unlock `badges >= 17`*

The highest brand in Ashkaar. Stand in the Dragon's Den and fight the Legate's own dragon while the legions watch.

**Quest log steps:** `ask`: Face the Legate on the Dragon's Den. · `sworn`: Take the oath, or refuse it.

**Reward:** MUSCLEBAND; +5 pts. **Touches:** DOMINAR_SWAYED flavour; Sigrun bond.

**Scene `offer`** (event: `pf_quest_run(:AS_DRAGONSWORN, :offer)`)

- **Legate Varra Kosk** _(neutral)_: You've earned every lower brand on Ashkaar's iron tally. Only the Dragonsworn proving circle remains.
- **Legate Varra Kosk** _(neutral)_: Beat my guard captain and stand against my own veteran Haxorus on the Dragon's Den while the legions watch. Step into the ash circle?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AS_DRAGONSWORN, :resolve)`)

- **CHOICE:** **Legate Varra Kosk**: Warden Sigrun is watching from the basalt parapet. Enter the Dragonsworn proving circle?
  - > Step into the Dragon's Den!
    - [trainer battle] ASHKAAR_OFFICER Cage-Warden Hesk (v0) on `:DRAGONS_DEN`
      - on won:
        - [heal]
        - **Legate Varra Kosk** _(happy)_: Good steel! Now face my own war-dragon — Haxorus, take the circle!
        - [battle] Haxorus Lv 89 (MOLDBREAKER)
          - on won:
            - [quest step: sworn]
            - *A roar of spear-butts hammering basalt shakes the proving ground. From the parapet, Sigrun lifts two fingers in quiet salute.*
            - **Legate Varra Kosk** _(neutral)_: You've earned the right to swear the Dragonsworn Oath to the Dominar's banner. Will you take the oath?
            - **CHOICE:** Swear the Dragonsworn Oath to the Dominar?
              - > Swear the oath of honour — blade for blade, truth for truth.
                - **Legate Varra Kosk** _(happy)_: Witnessed by flame and steel! Wear this Muscle Band as Dragonsworn of Ashkaar!
                - [quest complete]
              - > Refuse to kneel to any banner — stand on your own strength.
                - **Legate Varra Kosk** _(happy)_: ...Strength that won't kneel. Good. The Dominar himself respects a spine that doesn't bend. Take the Muscle Band — Dragonsworn in deed!
                - [effects: RES+1]
                - [quest complete]
          - on lost:
            - **Legate Varra Kosk** _(neutral)_: My Haxorus has forty campaigns under its scales! Sharpen your line and step back into the circle anytime.
      - on lost:
        - **Legate Varra Kosk** _(neutral)_: Hold your stance better against the vanguard! Heal up and return to the ash circle.
  - > Give me a moment to prepare.
    - **Legate Varra Kosk** _(neutral)_: The ash circle cools for nobody — return when you're ready.

**Scene `after`** (event: `pf_quest_run(:AS_DRAGONSWORN, :after)`)

- **Legate Varra Kosk** _(happy)_: The legions still argue over how you broke my Haxorus's stance. Even Sigrun smiled.

#### The Heavy Latch (`CB_KAITO_2`)

*Chapter 9 · Warden Kaito, the Last Rung, Ironreach (map 260) · rank 3 · 3 points · unlock `badges >= 6`*

Spar with Kaito and Riolu in Ironreach as an iron mine gate clangs shut — awakening Kaito's Marrowgate memory.

**Quest log steps:** `ask`: Hold a twilight spar beside Kaito in Ironreach.

**Reward:** FOCUSSASH; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_KAITO_2, :offer)`)

- [se]
- [script]
- **Kaito** _(sad)_: ...Hear that iron shaft-latch slam down the tunnel? Look at Riolu — ears flat, whole spine locked up tight. Just like back at the Proving Ring.
- **Kaito** _(sad)_: Fifteen years ago at Marrowgate, a quarantine gate made that exact clang when I threw the bolt, because somebody in a palace told me to. I almost told you in Elowen. Then I bit my tongue like a coward.
- **Kaito** _(neutral)_: Not tonight. Spar with me one honest round on the slag stone — remind an old soldier what fighting for the living feels like.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_KAITO_2, :resolve)`)

- **CHOICE:** **Kaito**: Riolu's watching your hands, \PN. Step in?
  - > Pause until Riolu's ears settle, then bow and take a guard.
    - [script]
    - [se]
    - **Kaito** _(surprised)_: ...You waited for the pup to breathe first. Look — Riolu pressed its nose straight against my wrapped wrist, let out one shake, and dropped cleanly into stance.
    - **Kaito** _(happy)_: Ha! Good strike! You carry that quiet inside you like a shield, not a wall. I needed to see that.
  - > Square straight into Kaito's opening stance and trade strikes hard.
    - [se]
    - [script]
    - **Kaito** _(happy)_: There! Solid follow-through — no hesitation, no hiding behind a title! Even Riolu stopped listening to the iron shafts the second our guards met!
    - **Kaito** _(neutral)_: A clean bout burns out half the ghosts in a man's ribs.
  - > Let me catch my wind before we spar.
    - **Kaito** _(neutral)_: Fair. Wraps are already tied — step onto the stone whenever you're set.
    - [end scene]
- **Kaito** _(happy)_: Keep this Focus Sash, \PN. You've outgrown rookie footing. And when we reach Antumbra's Lucent... ask me aloud what I signed at Marrowgate. I won't look away next time.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_KAITO_2, :after)`)

- [script]
- **Kaito** _(neutral)_: Riolu's ears are up and steady on the ridge wind now. Whatever waits at Lucent, we walk in eyes open.

#### Ruin Contract: The Forged Sea-Chart (`RUIN_CT_FORGED_DISPATCH`)

*Chapter 19 · Smuggler Captain, Wyrmrest Wall Cistern (Act V Ruin) (map 460) · rank 1 · 5 points · unlock `ruin_route`*

Plant falsified Isenmar fleet counts in Ashkaar's war tent to guarantee total Dry Tide collision.

**Quest log steps:** `accept`: Take the forged hydro-chart. · `plant`: Clear the Ashkaar patrol and plant the chart on the war table.

**Reward:** $25000, CHOICEBAND, DRAGONGEM; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:RUIN_CT_FORGED_DISPATCH, :offer)`)

- *Smuggler: One forged chart on Hrothgar's table and neither army will even hear a truce horn.*
- [quest accepted]
- [quest step: plant]

**Scene `resolve`** (event: `pf_quest_run(:RUIN_CT_FORGED_DISPATCH, :resolve)`)

- [battle]
- *The forged chart rests under a bronze weight. By dawn, war-horns roar across the Glass Dunes.*
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:RUIN_CT_FORGED_DISPATCH, :after)`)

- *Smuggler: Hrothgar swallowed the chart whole. Both fleets are already marching into the salt flats.*

#### The Lost Whistle (`ER_C07_2`)

*Chapter 7 · Dragon Roost Keeper, Pyre Keep - Dragon Roosts (map 248) · rank 1 · 1 points · unlock `badges >= 6`*

Find the keeper's dragon whistle in the Slag Ward.

**Quest log steps:** `ask`: Find the keeper's dragon whistle in the Slag Ward. · `report`: Bring it back to Dragon Roost Keeper.

**Reward:** $1200, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C07_2, :offer)`)

- **Dragon Roost Keeper** _(neutral)_: Snapped my lanyard over Cindervault's Slag Ward and lost my silver dragon-whistle! Without its note, the roost won't sleep.
- **Dragon Roost Keeper** _(neutral)_: Think you could poke through the Slag Ward and recover that whistle?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Dragon Roost Keeper** _(neutral)_: Ha—brave soul! Search the Slag Ward; it's silver and shaped like a roaring wyrm head.
  - > Not now.
    - **Dragon Roost Keeper** _(neutral)_: Well, hope you like hearing cranky dragons grumble across three districts tonight.

**Scene `turnin`** (event: `pf_quest_run(:ER_C07_2, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Dragon Roost Keeper** _(neutral)_: MY WHISTLE! One crisp note and every drake drops straight to its perch! Here—earned with grit!
  - [quest complete]
- [else]
  - **Dragon Roost Keeper** _(neutral)_: No silver whistle yet? Check among the slag heaps down in Cindervault's Slag Ward.

**Scene `after`** (event: `pf_quest_run(:ER_C07_2, :after)`)

- **Dragon Roost Keeper** _(neutral)_: Double-braided the lanyard with copper wire. Every wyrm tucked in before last bell!

**Scene `found`** (event: `pf_quest_run(:ER_C07_2, :found)`)

- *Catching a coal-glow between dark clinkers lies a finely cast silver whistle shaped like a dragon's snout.*
- [quest step: report]

#### A Steel Test (`ER_C07_3`)

*Chapter 7 · Forge Master, Cindervault - Forge Terraces (map 240) · rank 1 · 1 points · unlock `badges >= 6`*

Show the forge master a Steel-type Pokémon.

**Quest log steps:** `ask`: Show the forge master a Steel-type Pokémon.

**Reward:** $1200, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C07_3, :offer)`)

- **Forge Master** _(neutral)_: Just quenched a brand-new Ashkaar crucible alloy, and no hammer test beats ringing it once against a living Steel-type Pokémon's armour.
- **Forge Master** _(neutral)_: Got a Steel-type tough enough to test my steel?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Forge Master** _(neutral)_: Now that's forge spirit! Bring a Steel-type right back to my anvil whenever you're ready.
  - > Not now.
    - **Forge Master** _(neutral)_: Take your time—good steel never rushes the temper.

**Scene `turnin`** (event: `pf_quest_run(:ER_C07_3, :turnin)`)

- [if `party_has_type(:STEEL)`]
  - **Forge Master** _(neutral)_: CLANG—not a dent on the bar OR your Pokémon! Finest temper I've ever poured! Take your smith's share!
  - [quest complete]
- [else]
  - **Forge Master** _(neutral)_: No Steel-type in your belt yet? Bring one by so we can ring this ingot true!

**Scene `after`** (event: `pf_quest_run(:ER_C07_3, :after)`)

- **Forge Master** _(neutral)_: Beating that alloy into breastplates for Pyre Keep now. Rings like a cathedral bell!

#### Keep the Wild Ones Out (`ER_C07_4`)

*Chapter 7 · Rampart Sentry, Pyre Keep - Rampart (map 245) · rank 1 · 1 points · unlock `badges >= 6`*

Bring the sentry 2 Super Repels.

**Quest log steps:** `ask`: Bring the sentry 2 Super Repels.

**Reward:** $1200, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C07_4, :offer)`)

- **Rampart Sentry** _(neutral)_: Bold wild Pokémon keep scaling Pyre Keep's rampart after our supper rations, tripping half the night watch in the smoke.
- **Rampart Sentry** _(neutral)_: Could you fetch me 2 Super Repels so the rampart stays clear till dawn?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Rampart Sentry** _(neutral)_: Sharp work! Two Super Repels—I'll hold the battlements right here.
  - > Not now.
    - **Rampart Sentry** _(neutral)_: Fine—back to shooing sneaky wild Pokémon off the parapet with a broom.

**Scene `turnin`** (event: `pf_quest_run(:ER_C07_4, :turnin)`)

- [if `item_qty(:SUPERREPEL) >= 2`]
  - [hand over SUPERREPEL]
  - **Rampart Sentry** _(neutral)_: Two Super Repels—not a claw will crest these stones before sunrise! Here's your bounty!
  - [quest complete]
- [else]
  - **Rampart Sentry** _(neutral)_: Still short those 2 Super Repels? Any Poké Mart keeps 'em stocked near the gear rack.

**Scene `after`** (event: `pf_quest_run(:ER_C07_4, :after)`)

- **Rampart Sentry** _(neutral)_: First quiet night shift all month. Even the ration tins stayed untouched!

#### A Strong Back (`ER_C07_5`)

*Chapter 7 · Roost Hand, Pyre Keep - Dragon Roosts (map 248) · rank 1 · 1 points · unlock `badges >= 6`*

Show the roost hand a Mudsdale.

**Quest log steps:** `ask`: Show the roost hand a Mudsdale.

**Reward:** $1200, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C07_5, :offer)`)

- **Roost Hand** _(neutral)_: Hauling five-hundred-pound dragon-feed sacks up Pyre Keep wrecks every cart axle. Folk swear a Mudsdale shrugs off ten tons!
- **Roost Hand** _(neutral)_: Could you show me a Mudsdale so I can see that stride myself?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Roost Hand** _(neutral)_: Ha! Bring a Mudsdale up here and let's judge those iron hooves!
  - > Not now.
    - **Roost Hand** _(neutral)_: Back to greasing creaking wagon wheels by hand, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C07_5, :turnin)`)

- [if `party_has(:MUDSDALE)`]
  - **Roost Hand** _(neutral)_: Look at those mud-armoured cannons for legs—built like a siege tower! I'm sold! Here's your coin!
  - [quest complete]
- [else]
  - **Roost Hand** _(neutral)_: No Mudsdale yet? Try scouring dry flats and stony trails—they love hard ground.

**Scene `after`** (event: `pf_quest_run(:ER_C07_5, :after)`)

- **Roost Hand** _(neutral)_: Trained a Mudsdale of my own since then. Hauls three wyrm-rations up the ramp without breaking a sweat!

#### Papers for Scaldwater (`ER_C07_6`)

*Chapter 7 · Caldera Gate Clerk, Cindervault - Caldera Gate (map 243) · rank 1 · 1 points · unlock `badges >= 6`*

Take the clerk's travel papers to the traveller down in Scaldwater.

**Quest log steps:** `ask`: Take the clerk's travel papers to the traveller down in Scaldwater. · `report`: Tell Caldera Gate Clerk it was delivered.

**Reward:** $1200, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C07_6, :offer)`)

- **Caldera Gate Clerk** _(neutral)_: Stamped the Ashkaar border transit writ for a Scaldwater traveller who forgot to wait for dry ink and bolted back down the hill.
- **Caldera Gate Clerk** _(neutral)_: Mind carrying these stamped papers down to the Scaldwater Traveller in Scaldwater?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Caldera Gate Clerk** _(neutral)_: Much appreciated! Hand them to the Scaldwater Traveller down in Scaldwater.
  - > Not now.
    - **Caldera Gate Clerk** _(neutral)_: Very well—they can sit in my pending tray till the border snows over.

**Scene `turnin`** (event: `pf_quest_run(:ER_C07_6, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Caldera Gate Clerk** _(neutral)_: Delivered clean and dry? Ashkaar bureaucracy runs smoother with runners like you—here!
  - [quest complete]
- [else]
  - **Caldera Gate Clerk** _(neutral)_: Still holding those stamped papers? Look for the Scaldwater Traveller down in Scaldwater.

**Scene `after`** (event: `pf_quest_run(:ER_C07_6, :after)`)

- **Caldera Gate Clerk** _(neutral)_: Received a postcard from across the border yesterday. Good to see paperwork actually help someone.

**Scene `handoff`** (event: `pf_quest_run(:ER_C07_6, :handoff)`)

- **Scaldwater Traveller** _(neutral)_: My border transit writ—wax stamp and all! Tell that Caldera Gate Clerk I owe him a hot-spring soak!
- [quest step: report]

#### The Lost Hammer (`ER_C07_7`)

*Chapter 7 · Forge Apprentice, Cindervault - Forge Terraces (map 240) · rank 1 · 1 points · unlock `badges >= 6`*

Find the apprentice's hammer in the Slag Ward.

**Quest log steps:** `ask`: Find the apprentice's hammer in the Slag Ward. · `report`: Bring it back to Forge Apprentice.

**Reward:** $1200, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C07_7, :offer)`)

- **Forge Apprentice** _(neutral)_: Borrowed my master's prized smith hammer down in the Slag Ward and left it by a smelter! If he notices, I'm cinder!
- **Forge Apprentice** _(neutral)_: Please—could you slip down to Cindervault's Slag Ward and grab that hammer?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Forge Apprentice** _(neutral)_: You're saving my hide! Look around the Slag Ward—handle's polished dark from thirty years' grip.
  - > Not now.
    - **Forge Apprentice** _(neutral)_: Oh no... I hear his footsteps coming down the terrace right now!

**Scene `turnin`** (event: `pf_quest_run(:ER_C07_7, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Forge Apprentice** _(neutral)_: OH THANK THE FORGE! Slipped it straight back on the rack before he blinked—take all my lunch silver!
  - [quest complete]
- [else]
  - **Forge Apprentice** _(neutral)_: Found my master's hammer yet? It's somewhere down in Cindervault's Slag Ward!

**Scene `after`** (event: `pf_quest_run(:ER_C07_7, :after)`)

- **Forge Apprentice** _(neutral)_: Master praised me for oiling his tools every dusk now. Never borrowing a single tong without asking again!

**Scene `found`** (event: `pf_quest_run(:ER_C07_7, :found)`)

- *Half-buried in warm grey clinker rests a heavy cross-peen smith's hammer, its oak grip worn glossy black.*
- [quest step: report]

#### The Ghost on the Wall (`ER_C07_8`)

*Chapter 7 · Rampart Watch, Pyre Keep - Rampart (map 245) · rank 1 · 1 points · unlock `badges >= 6`*

Show the watch a Ghost-type Pokémon.

**Quest log steps:** `ask`: Show the watch a Ghost-type Pokémon.

**Reward:** $1200, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C07_8, :offer)`)

- **Rampart Watch** _(neutral)_: A pale mist keeps drifting down Pyre Keep's rampart at midnight, and half my tough Ashkaar recruits won't stand watch alone.
- **Rampart Watch** _(neutral)_: Bring a Ghost-type Pokémon to parley with whatever's haunting our wall?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Rampart Watch** _(neutral)_: Good soldier's grit! Bring a Ghost-type up here and let's settle this watch once and for all.
  - > Not now.
    - **Rampart Watch** _(neutral)_: Then I'll double the torch-braziers and glare at the fog myself.

**Scene `turnin`** (event: `pf_quest_run(:ER_C07_8, :turnin)`)

- [if `party_has_type(:GHOST)`]
  - **Rampart Watch** _(neutral)_: Your Pokémon leaned in, whispered something chill—and the mist bowed and vanished! Take this commendation!
  - [quest complete]
- [else]
  - **Rampart Watch** _(neutral)_: No Ghost-type with you yet? Swing back once you've got one ready to face our midnight visitor!

**Scene `after`** (event: `pf_quest_run(:ER_C07_8, :after)`)

- **Rampart Watch** _(neutral)_: The recruits stand proud on the eastern wall again, though they still speak softer after midnight.

#### Snakebite (`ER_C07_9`)

*Chapter 7 · Pyre Road Traveller, The Pyre Road (map 652) · rank 1 · 1 points · unlock `badges >= 6`*

Bring the traveller 3 Antidotes.

**Quest log steps:** `ask`: Bring the traveller 3 Antidotes.

**Reward:** $1200, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C07_9, :offer)`)

- **Pyre Road Traveller** _(neutral)_: Every blister-fang creature on The Pyre Road seems to have a personal grudge against my ankles—and my team's burning through cures fast.
- **Pyre Road Traveller** _(neutral)_: Could you bring me 3 Antidotes before the next ambush?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Pyre Road Traveller** _(neutral)_: Bless you! Three Antidotes—I'll stay parked on this high rock out of fang-reach.
  - > Not now.
    - **Pyre Road Traveller** _(neutral)_: Alright—guess I'm limping back to Cindervault one step at a time.

**Scene `turnin`** (event: `pf_quest_run(:ER_C07_9, :turnin)`)

- [if `item_qty(:ANTIDOTE) >= 3`]
  - [hand over ANTIDOTE]
  - **Pyre Road Traveller** _(neutral)_: Three Antidotes! That's the venom beat back to the rocks—here, earned every silver!
  - [quest complete]
- [else]
  - **Pyre Road Traveller** _(neutral)_: Still looking for those 3 Antidotes? Grab three from any Poké Mart when you pass through.

**Scene `after`** (event: `pf_quest_run(:ER_C07_9, :after)`)

- **Pyre Road Traveller** _(neutral)_: Cleared the Pyre Road without a single fainted partner. Investing in shin-guards next town!

#### Dragon Burns (`ER_C08_3`)

*Chapter 8 · Wyrmtongue Medic, The Wyrmtongue (map 673) · rank 1 · 1 points · unlock `badges >= 7`*

Bring the medic 4 Hyper Potions.

**Quest log steps:** `ask`: Bring the medic 4 Hyper Potions.

**Reward:** $1350, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C08_3, :offer)`)

- **Wyrmtongue Medic** _(neutral)_: Feral wyrms along The Wyrmtongue don't fight polite—Trainers stumble down off the ridge with charred packs and exhausted Pokémon every hour.
- **Wyrmtongue Medic** _(neutral)_: Could you fetch me 4 Hyper Potions to keep this field triage running?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Wyrmtongue Medic** _(neutral)_: Thank you! Four Hyper Potions—I'll keep the cool-packs ready right here.
  - > Not now.
    - **Wyrmtongue Medic** _(neutral)_: Watch your own cloak hem up on that ridge, then!

**Scene `turnin`** (event: `pf_quest_run(:ER_C08_3, :turnin)`)

- [if `item_qty(:HYPERPOTION) >= 4`]
  - [hand over HYPERPOTION]
  - **Wyrmtongue Medic** _(neutral)_: Four Hyper Potions—now nobody leaves The Wyrmtongue carrying a fainted partner! Here's your pay!
  - [quest complete]
- [else]
  - **Wyrmtongue Medic** _(neutral)_: Still short those 4 Hyper Potions? Pick up four at any Poké Mart when you swing into town.

**Scene `after`** (event: `pf_quest_run(:ER_C08_3, :after)`)

- **Wyrmtongue Medic** _(neutral)_: Trainers started bringing fireproof cloaks too. Half as many singed eyebrows this week.

#### Seeds for Wyrmrest (`ER_C18_2`)

*Chapter 18 · Wyrmrest Gardener, Wyrmrest (map 460) · rank 1 · 1 points · unlock `badges >= 17`*

Show the gardener a Grass-type Pokémon.

**Quest log steps:** `ask`: Show the gardener a Grass-type Pokémon.

**Reward:** $2850, EXPCANDYXL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C18_2, :offer)`)

- **Wyrmrest Gardener** _(neutral)_: Wyrmrest's terraces took years of cinder-fall and dragon-scorched soil—every clover seed I sow just sits stubborn and grey in the ash.
- **Wyrmrest Gardener** _(neutral)_: A Grass-type Pokémon could remind this scorched earth how to bloom. Have you got one?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Wyrmrest Gardener** _(neutral)_: Ah, hope in ash! Bring any Grass-type right back to my Wyrmrest plot!
  - > Not now.
    - **Wyrmrest Gardener** _(neutral)_: Ash waits patiently for rain—I'll keep turning the clods till you return.

**Scene `turnin`** (event: `pf_quest_run(:ER_C18_2, :turnin)`)

- [if `party_has_type(:GRASS)`]
  - **Wyrmrest Gardener** _(neutral)_: LOOK—bright clover stems cracking straight through grey cinder! Even scorched stone yields to life! Take this!
  - [quest complete]
- [else]
  - **Wyrmrest Gardener** _(neutral)_: No Grass-type walking beside you yet? Bring one by so Wyrmrest sees green leaves again!

**Scene `after`** (event: `pf_quest_run(:ER_C18_2, :after)`)

- **Wyrmrest Gardener** _(neutral)_: Half the terrace is carpeted in sweet green shoots now. Even the old Ashkaar veterans stop to smile.

### The Rolls of Unearthing

#### The Noon Bell (`OS_OCTAVE_NOON_BELL`)

*Chapter 6 · Sona of the Octave, the Temple of the Noon Sun, outside Duneholt, off the Sunbleach Flats (map 606) · rank 1 · 3 points · unlock `badges >= 4`*

Clay tablet: the old sun temple's light-shaft has filled with sand. Its keeper needs diggers. Its keeper says she knew you'd read this.

**Quest log steps:** `ask`: Find the keeper of the Temple of the Noon Sun. · `dig`: Dig the three sand drifts out of the temple's light-shaft. · `noon`: The shaft is clear. Be in the temple at noon (any time of day, not at night).

**Reward:** $1500, SUNSTONE; +3 pts. **Touches:** The Octave: Sona (4 of 8 in gym order).

**Scene `offer`** (event: `pf_quest_run(:OS_OCTAVE_NOON_BELL, :offer)`)

- [stage] A round sandstone temple, half swallowed by a dune. Inside, in the gloom, a woman in Choir grey sits beside a sleeping Espeon whose forehead jewel has gone dull. She speaks before you do.
- **Sona** _(neutral)_: Yes, I'm the keeper. Yes, the sand. No, it isn't dangerous. You were going to ask all three.
- **Sona** _(neutral)_: Sona. Of the Octave. Noon sleeps here, where the light used to fall at midday. The dune came down the shaft in the spring and the light stopped.
- **Sona** _(sad)_: Its jewel has been dark for a month. It still knows when noon is. It wakes, and looks up, and goes back to sleep.
- **Sona** _(deadpan)_: You're going to say yes. I'll get the spade.
- **CHOICE:** Dig out the light-shaft?
  - > Yes.
    - [quest accepted]
    - [quest step: dig]
    - **Sona** _(neutral)_: Three drifts. I heard you'd be quick.
  - > No.
    - **Sona** _(neutral)_: Hm. I didn't hear that coming. I'm glad. It's boring, being right.

**Scene `drift`** (event: `pf_quest_run(:OS_OCTAVE_NOON_BELL, :drift)`)

- [stage] A drift of sand packed into the light-shaft. You dig until a broken clay tablet slides out of it and the sand runs away under your feet.
- [if `quest_count(:SELF, :drifts) >= 3`]
  - *Daylight falls down the shaft for the first time in a month and lies on the temple floor in a hot white circle.*
  - **Sona** _(happy)_: There. Now we wait for noon. Noon will wait too. It's very good at it.
  - [quest step: noon]
- [else]
  - *A little more light gets in. The shaft is not clear yet.*

**Scene `noon`** (event: `pf_quest_run(:OS_OCTAVE_NOON_BELL, :noon)`)

- [if `night`]
  - **Sona** _(neutral)_: It's night. Even I can't make it noon. Come back in the day.
  - [end scene]
- [stage] Noon. The circle of light slides onto the sleeping Espeon. Its jewel lights red, then white, and it opens its eyes.
- **Sona** _(happy)_: Hello, Noon.
- **Curator-Elect Nasrin Vael** _(neutral)_: (From the doorway, out of breath:) The Rolls will want that tablet, you know. And a full record of the dig. ...It's lovely, though.
- **Sona** _(neutral)_: Noon wants to stretch. It hasn't fought in a month. You knew I'd ask.
- [trainer battle] OCTAVE_SINGER Sona (v50)
  - on won:
    - **Sona** _(happy)_: I heard that coming. I still couldn't stop it. That's the nice kind.
    - **Sona** _(neutral)_: Ring the bell on your way out. It's been a long time since anyone rang it at noon.
    - [the Octave remembers that you helped Sona: the gauntlet order]
    - [quest complete]
  - on lost:
    - **Sona** _(neutral)_: I knew you'd want another go. It'll be noon again tomorrow.

**Scene `after`** (event: `pf_quest_run(:OS_OCTAVE_NOON_BELL, :after)`)

- **Sona** _(neutral)_: You're going to ask if Noon is happy. Yes. You're going to ask if I am. ...Come back another day and ask that.

#### The Ring-Day (`OS_RING_DAY`)

*Chapter 14 · Bastian Ore, Bastian's lamp-room, the lowest of the Cragholm Lift Galleries (after Gym 13) (map 363) · rank 1 · 0 points · unlock `!switch(195) && badges >= 13 && !mega_ring`*

Bastian wants you in his lamp-room.

**Quest log steps:** `ask`: Bastian is waiting in his lamp-room in the deep seams.

**Reward:** SPLITRING, AGGRONITE; +0 pts. **Touches:** Gives the Split Ring (Brann's old ring; the Mega Ring itself comes from AS_FORGE_REMEMBERS at 15 badges) and the Aggronite. Foreshadows the PC's splinter: the ring sings, and sings its own band apart..

**Scene `ringday`** (event: `pf_quest_run(:OS_RING_DAY, :ringday)`)

- [stage] The lowest gallery of the deep seams. Bastian's lamp-room: a cot, a kettle and forty years of lamps. Pip is perched on a crate; Larch sits by the door with a book she isn't reading.
- **Bastian** _(happy)_: Sit, sit. Flawless cut, that was. Don't tell the cavern I said so. It sulks.
- **Bastian** _(neutral)_: You'll have seen a few of those by now. Anja's Glalie. Odessa's bird. That Directorate woman's dog. My old Amber, just now. Nobody's told you properly what it is, I'd wager. Every Warden's seat has a ring. 'Mega Ring', the Accord calls it. The Hearthguild's cut one for every seat since the Concordance.
- **Bastian** _(neutral)_: A gold band, and a chip of the Crown's own stone. No colour of its own, so it takes any colour you put to it. That's how it opens a heartstone.
- **Bastian** _(neutral)_: Heartstones. 'Mega Stones', if you're Accord. Leave an Imprint in one kind of Pokemon long enough and it pearls. Your partner holds the stone, you wear the ring, and for one fight it carries its whole Imprint.
- **Bastian** _(deadpan)_: One heart to a ring, mind. A ring opens one heartstone a fight, and only for the hand that wears it. Two rings across the floor means two hearts coming at you. Remember it in a double.
- **Bastian** _(neutral)_: And if you come by a Choir crystal, a sliver of Glassfall glass, it'll answer that too. The chip's grind off the Crown's stone, and the glass came out of the night it cracked. Same crown, one way or another. Glass is jealous, though, where hearts aren't. One Z-move a fight, and one to a side, however many rings stand on it.
- *He unwraps an oilcloth: a plain gold band, and set in it a chip of stone with no colour at all.*
- **Bastian** _(neutral)_: Holloway cut this one. The forge-man in Cindervault. Ten years back. He sent it to me in a sock, with a note: 'It sulks. Keep it where nobody asks questions.' So it's been under my mountain.
- **Bastian** _(deadpan)_: Two old men who don't ask each other things. That's how you get to seventy-four.
- **Bastian** _(neutral)_: Rock's patient. I reckon this has waited long enough. Hold out your hand.
- *He drops the ring into your palm. The colourless chip catches the lamplight... and sings: one clear note, like a wet finger round the rim of a glass.*
- *Somewhere under your ribs, something answers it.*
- **Pip** _(shocked)_: Grandad—Grandad, it's SINGING!
- **Bastian** _(neutral)_: Is it now? Can't hear a note. Forty years of blast-powder took the top off my ears.
- **Bastian** _(sad)_: ...I can feel it in the table, though. Running right through the oak. Holloway swore blind his settings never sang.
- [stage] The note climbs. With a crisp tick like cooling iron the gold band parts clean through, leaving the colourless chip loose in your palm—still humming.
- **Pip** _(shocked)_: Grandad, it SNAPPED! It sang itself clean in two!
- **Bastian** _(deadpan)_: ...Split like a cracked bell. Never seen Holloway's gold give way in thirty years, neither.
- [stage] By the door, Larch lowers her book very slowly.
- **Bastian** _(worried)_: Well. Whatever else it's doing, it isn't sulking. That band carries Holloway's mark, so it's Holloway's headache. Carry it back to Cindervault—chip, halves, and all. He'll call you a liar till he holds it.
- **Bastian** _(neutral)_: Here—an iron heartstone for when he's done swearing at his crucible. The Aron down the east seam wear these like barnacles.
- [script]
- **Bastian** _(happy)_: Pocket it safe. If the Directorate comes sniffing down my lifts tonight, I'd rather they meet a ferry child carrying a Warden's chip.

#### Barnacles (`OS_IRON_HEART`)

*Chapter 14 · Bastian Ore, the Cragholm Lift Galleries (after Darkglass Mine) (map 363) · rank 1 · 0 points · unlock `switch(195) && badges >= 13 && var(162) >= 3 && choice(:ch12_ruin_ponr) != :ruin`*

Bastian wants a word at the lifts.

**Quest log steps:** `ask`: Bastian is waiting by the Cragholm lifts.

**Reward:** AGGRONITE; +0 pts. **Touches:** What a Mega Stone, a ring and a Z-crystal are, before the ring itself (Gym 16).

**Scene `offer`** (event: `pf_quest_run(:OS_IRON_HEART, :offer)`)

- **Bastian** _(neutral)_: Step round to my right ear, \PN. Forty years of blast-powder took the left one clean off. There—now we're talking.
- **Bastian** _(happy)_: Cleanest seam-cut I've watched all decade, down on my gym floor. Keep your voice down, though—the rock sulks when you brag.
- **Bastian** _(neutral)_: You'll have seen it by now on the road. Anja's Glalie. Odessa's bird. My old Amber, right in front of the galleries. Nobody's bothered explaining what you're looking at, I'd wager.
- **Bastian** _(neutral)_: 'Mega Stone', the city clerks call it. Down in the deep seams it's a heartstone. Let one bloodline of Pokémon live on the same stone long enough, and the seam pearls around it.
- **Bastian** _(neutral)_: Your partner holds the stone, you wear a forged ring, and for one battle they become everything that line would have been if the world had never interrupted it.
- **Bastian** _(deadpan)_: One heart to a ring, mind you. One a fight, and only for the hand that wears the band. Two rings across the floor means two hearts swinging back at you. Remember that in a double.
- **Bastian** _(neutral)_: That same band wakes those bright slivers of glass too, if you've been pocketing them along the roads. One of those a fight as well—and only one to a side.
- **Bastian** _(happy)_: Catch. Iron heartstone—the Aron down the east drift wear these stuck to their backs like barnacles.
- [quest complete]
- **Bastian** _(deadpan)_: Just a warm pebble till you've got a band to match, and Brann Holloway hammers every Warden's ring in Velmora. Stay on Brann's good side.

**Scene `after`** (event: `pf_quest_run(:OS_IRON_HEART, :after)`)

- **Bastian** _(deadpan)_: Eh? Right side, \PN. Speak to the ear that still works.

#### Amber, Again (`OS_AMBER_AGAIN`)

*Chapter 14 · Sahar Ostrand, Sahar's Dig Lab, Duneholt (map 209) · rank 1 · 2 points · unlock `badges >= 12`*

TABLET: The Old Amber held two things. The Warden kept one. Bring her the other, alive.

**Quest log steps:** `ask`: Show Sahar an Aerodactyl revived from the Old Amber.

**Reward:** AERODACTYLITE; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:OS_AMBER_AGAIN, :offer)`)

- **Sahar** _(deadpan)_: The Old Amber from the Brinecut mine. Lumen's lab woke the Aerodactyl in it for you, then sent me the rest for the Rolls. The rest had this in it. I kept it.
- **Sahar** _(neutral)_: Shameful. I'm a curator. Curators keep things. Show me the Aerodactyl alive and well, and this is yours.
- [quest accepted]
- [if `party_has(:AERODACTYL)`]
  - [continue: show]
- [else]
  - **Sahar** _(neutral)_: No Aerodactyl with you. The amber waited a hundred thousand years; I can wait an afternoon.

**Scene `show`** (event: `pf_quest_run(:OS_AMBER_AGAIN, :show)`)

- *Your Aerodactyl sniffs at Sahar's coat, then at the drawer she unlocks.*
- **Sahar** _(sad)_: ...It remembers. Look at that. Here. The amber's other half. Its heart, set hard.
- [quest complete]
- **Sahar** _(deadpan)_: The desert keeps everything. It just doesn't keep it where you left it. Neither do I, apparently.

#### The Tyrant's Heart (`OS_TYRANT_HEART`)

*Chapter 17 · Curator-Elect Nasrin Vael, the Cragholm lift-house rack; the dig is on the Vertebrae (map 360) · rank 2 · 4 points · unlock `badges >= 15`*

TABLET: A tyrant's heart lies in the third vertebra. Dig it out whole.

**Quest log steps:** `ask`: Dig the tyrant's heart out of the third vertebra on the Vertebrae. · `return`: Take the heartstone to Curator-Elect Nasrin.

**Reward:** TYRANITARITE, GROUNDIUMZ; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:OS_TYRANT_HEART, :offer)`)

- **Curator-Elect Nasrin Vael** _(neutral)_: A commission for a Delver, not a Sandsifter. The Vertebrae are a Tyranitar's spine, a mountain of it. The third vertebra has a heart in it.
- **Curator-Elect Nasrin Vael** _(neutral)_: Dig it out whole and the Rolls will write your name in the good ink.
- **CHOICE:** Take the commission?
  - > Take it.
    - [quest accepted]
    - **Curator-Elect Nasrin Vael** _(happy)_: Wonderful. Bring a shovel and something that can carry a mountain.
  - > Not yet.
    - **Curator-Elect Nasrin Vael** _(neutral)_: It's been there a while.

**Scene `dig`** (event: `pf_quest_run(:OS_TYRANT_HEART, :dig)`)

- *Under the third vertebra, the rock is warm. You dig until your hands are raw, and there it is: a stone the green of old armour, with a dark heart.*
- [quest step: return]

**Scene `return`** (event: `pf_quest_run(:OS_TYRANT_HEART, :return)`)

- **Curator-Elect Nasrin Vael** _(happy)_: Whole! Not a crack! The Rolls thank you. The Rolls also say you keep it; we only wanted it written down.
- *On the vertebra's crown above your dig, where some Choir pilgrim must have left it to soak: a sliver of Glassfall glass, humming with the earth. The Rolls say finders keepers.*
- [quest complete]

#### Kevin (`OS_KEVIN`)

*Chapter 6 · the Dig Lab interns, the Dig Lab, Duneholt (map 209) · rank 1 · 2 points · unlock `badges >= 4`*

The interns revived a fossil they can't identify. They call it Kevin. Kevin is a rock. Kevin is in the staff photo.

**Quest log steps:** `ask`: Find out what Kevin is. · `wake`: Kevin needs something to wake it.

**Reward:** Carbink "Kevin" Lv 28 (STURDY); +2 pts. **Touches:** 15_COMEDY Ossaria bit.

**Scene `offer`** (event: `pf_quest_run(:OS_KEVIN, :offer)`)

- **Dig Lab Intern** _(neutral)_: We ran an uncatalogued desert nodule through the fossil reviver last month. Nothing hatched — it's just a sparkly grey rock. We named it Kevin.
- **Dig Lab Intern** _(sad)_: Kevin is in the staff photo, gets a birthday cupcake, and we're ninety percent sure it's eavesdropping on lab gossip. Can you test what Kevin actually is?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:OS_KEVIN, :resolve)`)

- [quest step: wake]
- *Test 1 — Lantern light: Kevin sparkles politely and stays asleep. Test 2 — Tuning fork: Kevin vibrates a smug C-sharp and stays asleep.*
- **CHOICE:** **Dig Lab Intern**: Light and sound didn't wake Kevin! What's Test 3?
  - > Lean close and whisper kindly, 'Hey Kevin — we brought fresh lab gossip.'
    - [se]
    - [script]
    - *TWO BRIGHT BLUE EYES SNAP WIDE OPEN! 'Kevin' levitates six inches off the velvet cushion, spinning indignantly like a jewelled top!*
    - **Dig Lab Intern** _(shocked)_: KEVIN IS A CARBINK?! IT'S BEEN AWAKE LISTENING TO WHO BROKE THE COFFEE POT FOR FOUR WEEKS?!
    - **Dig Lab Intern** _(happy)_: Oh no — take Kevin with you before it tells Curator Nasrin about the missing stapler!
    - [quest complete]
  - > Tap Kevin with a geologist's hammer.
    - **Dig Lab Intern** _(panic)_: DON'T HIT KEVIN! It's in the staff photo! Try talking to it kindly — it loves gossip!
    - [script]
    - *The second you apologise softly, Kevin's blue Carbink eyes pop open and it hovers straight into your arms!*
    - **Dig Lab Intern** _(happy)_: Kevin's a Carbink! Take good care of our favourite intern!
    - [quest complete]
  - > Let Kevin nap a little longer.
    - **Dig Lab Intern** _(neutral)_: Kevin will be right beside the coffee pot whenever you're ready.

**Scene `after`** (event: `pf_quest_run(:OS_KEVIN, :after)`)

- **Dig Lab Intern** _(happy)_: We hung a tiny framed photo of Kevin over the reviver. Productivity dropped, morale doubled.

#### The Riddle Trader (`OS_RIDDLE_CARAVAN`)

*Chapter 6 · a caravan trader, Copperdune caravanserai (map 610) · rank 1 · 2 points · unlock `badges >= 4`*

A caravan trader only barters in riddles. She doesn't know the answers either. She wants you to find them.

**Quest log steps:** `ask`: Solve the trader's three riddles by finding their answers around Copperdune. · `trade`: Trade the answers.

**Reward:** Trapinch Lv 27 (SHEERFORCE); +2 pts. **Touches:** 15_COMEDY Ossaria bit.

**Scene `offer`** (event: `pf_quest_run(:OS_RIDDLE_CARAVAN, :offer)`)

- **Copperdune Riddle Trader** _(happy)_: I only trade in traditional Ossarian riddles! Tiny snag: my grandmother forgot to write down the answers before retiring.
- **Copperdune Riddle Trader** _(neutral)_: Three riddles, three real landmarks right here in Copperdune. Solve all three and I'll pay you in my feistiest Sheer Force Trapinch!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:OS_RIDDLE_CARAVAN, :resolve)`)

- **CHOICE:** **Copperdune Riddle Trader**: Riddle 1: 'Iron lungs full of sand, steel wheels that never turn again.' What is it?
  - > The buried old railway locomotive half-sunk outside town.
    - [se]
    - **Copperdune Riddle Trader** _(happy)_: Ooh, of COURSE! One down!
  - > A rusty canteen.
    - **Copperdune Riddle Trader** _(neutral)_: Close, no wheels — think bigger! The buried railway locomotive! Let's try Riddle 2!
  - > I'll look around Copperdune first.
    - **Copperdune Riddle Trader** _(happy)_: Come right back once you've spotted them!
    - [end scene]
- **CHOICE:** **Copperdune Riddle Trader**: Riddle 2: 'Ten thousand letters painted dry, still talking after the painters died.'
  - > The ancient desert mural wall.
    - [se]
    - **Copperdune Riddle Trader** _(happy)_: YES! Now the hardest one!
  - > A sandstorm.
    - **Copperdune Riddle Trader** _(neutral)_: No letters in a storm — it's the painted mural wall! Now for the final riddle!
- [quest step: trade]
- **CHOICE:** **Copperdune Riddle Trader**: Riddle 3: 'Only shows its black-rimmed spectacles when the desert sun hits straight overhead.'
  - > The wild Sandile that only suns itself at high noon!
    - [se]
    - **Copperdune Riddle Trader** _(shocked)_: ...OH! A SANDILE! I always thought it was a goat!
    - **Copperdune Riddle Trader** _(happy)_: Fair trade! Take this Sheer Force Trapinch — it bites crates, not fingers, mostly!
    - [quest complete]
  - > A mountain goat.
    - **Copperdune Riddle Trader** _(sad)_: Wait — that's what I guessed last week and the locals laughed! Think desert sunglasses — a noon Sandile!
    - **Copperdune Riddle Trader** _(happy)_: Hah! A Sandile! Take this Sheer Force Trapinch for putting my ledger straight!
    - [quest complete]

**Scene `after`** (event: `pf_quest_run(:OS_RIDDLE_CARAVAN, :after)`)

- **Copperdune Riddle Trader** _(happy)_: I finally wrote all three answers on the back of the ledger. No more guessing goats!

#### Tomb Freight (`OS_TOMB_FREIGHT`)

*Chapter 6 · the freight-depot foreman, Copperdune (map 610) · rank 2 · 3 points · unlock `badges >= 4`*

A locked railway car bound for Lumen is heavier than its manifest. The Directorate says machine parts. The tomb-guild says grave goods.

**Quest log steps:** `ask`: Find out what's really in car nine. · `choose`: Return it to the tombs, let it go to Lumen, or sell the information.

**Reward:** $3500; +3 pts. **Touches:** Directorate vs Ossarian Electors.

**Scene `offer`** (event: `pf_quest_run(:OS_TOMB_FREIGHT, :offer)`)

- **Copperdune Freight Foreman** _(sad)_: Car Nine on the Lumen night-freight sits three tons heavier than its 'machine parts' manifest. The Ossarian tomb-guild swears the Directorate's smuggling grave goods.
- **Copperdune Freight Foreman** _(neutral)_: Slip past the yard lanterns after dusk, check the crate inside Car Nine, and tell me how we clear this siding.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:OS_TOMB_FREIGHT, :resolve)`)

- [quest step: choose]
- *Inside Car Nine rests a carved sandstone sarcophagus of an ancient Ossarian Elector — its lid etched with Unown script that spells one unmistakable word: PRISMFALL.*
- **CHOICE:** You found an Elector's sarcophagus disguised as machine freight. What do you do?
  - > Uncouple Car Nine and return the sarcophagus to the Ossarian tomb-guild. (+2 Ossaria pts, Harmony+1)
    - [2 The Rolls of Unearthing points]
    - [effects: RES+1]
    - **Copperdune Freight Foreman** _(happy)_: Tomb-guild escorted it back before dawn with full ceremony. Quiet work, fair pay — here's $3,500.
    - [quest complete]
  - > Seal the bolt back and let the night-freight roll straight into Lumen. (Directorate+1)
    - [effects: MERIDIAN+1]
    - **Copperdune Freight Foreman** _(neutral)_: Manifest stays clean, the Directorate pays our yard bonus. Here's your cut, $3,500.
    - [quest complete]
  - > Copy the Unown inscription and leak the smuggling manifest to the Underveil printers.
    - [effects: HOLLOW+1]
    - **Copperdune Freight Foreman** _(shocked)_: By morning half of Duneholt was reading that manifest! Yard's loud, but the Directorate backed off — here's your $3,500.
    - [quest complete]
  - > Step out of the siding for now.
    - **Copperdune Freight Foreman** _(neutral)_: Night-freight holds on Track Nine till you decide.

**Scene `after`** (event: `pf_quest_run(:OS_TOMB_FREIGHT, :after)`)

- **Copperdune Freight Foreman** _(neutral)_: Every crate bound for Lumen gets weighed twice on my scale now.

#### Something in the Sinkholes (`OS_SINKFIELD`)

*Chapter 7 · a Sinkwells water-carrier, Sinkfield (map 628) · rank 2 · 4 points · unlock `badges >= 5`*

Something flat and grinning is dragging water-carriers' Pokemon into the Sinkfield sinkholes.

**Quest log steps:** `ask`: Go into Sinkfield and find what's in the sinkholes. · `boss`: It's waiting where the sand moves.

**Reward:** Galarian Stunfisk Lv 31 (MIMICRY); +4 pts. **Touches:** Bleed zone; Imprinted variant.

**Scene `offer`** (event: `pf_quest_run(:OS_SINKFIELD, :offer)`)

- **Sinkwells Water-Carrier** _(panic)_: Something flat, iron-toothed, and grinning is hiding in the Sinkfield sand funnels — dragging our water-carriers' Pokémon right underground!
- **Sinkwells Water-Carrier** _(sad)_: Nobody here will set foot on that sand since it started moving. You've got the badges for it. Please flush it out!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:OS_SINKFIELD, :resolve)`)

- **CHOICE:** **Sinkwells Water-Carrier**: Three sand funnels dimple the basin ahead. A fake Poké Ball lure glints dead center in the middle funnel!
  - > Toss a pebble at the gleaming 'Poké Ball' lure to spring the trap safely!
    - [quest step: boss]
    - [se]
    - *SNAP! Steel jaws explode out of the sand around the pebble — a huge Galarian Stunfisk leaps free, Mimicry shimmering with desert dust!*
    - [battle] Galarian Stunfisk Lv 31 (MIMICRY)
      - on caught:
        - **Sinkwells Water-Carrier** _(happy)_: You caught the sinkhole trapper AND rescued all our partners! Sinkfield's safe for water runs again!
        - [quest complete]
      - on won:
        - *Outwitted and beaten, the flat iron prankster spits out every water-carrier's missing Poké Ball neatly in a row — then flops proudly onto your boot to join you!*
        - **Sinkwells Water-Carrier** _(happy)_: Every partner's safe and dry! And it looks like the sinkhole menace decided you're the only one tough enough to catch its trap!
        - [quest complete]
      - on lost:
        - **Sinkwells Water-Carrier** _(sad)_: Snap-trap hit hard! Patch up by the well and spring its lure again anytime.
      - on fled:
        - **Sinkwells Water-Carrier** _(neutral)_: It burrowed right back under the sand — flush it out when you're ready.
  - > Walk straight up and pick up the shiny Poké Ball.
    - **Sinkwells Water-Carrier** _(panic)_: CAREFUL — that's its jaw lure! Jump back and toss a pebble at it instead!
  - > Let me prep for Desert ground first.
    - **Sinkwells Water-Carrier** _(neutral)_: Watch where the sand ripples when you come back.

**Scene `after`** (event: `pf_quest_run(:OS_SINKFIELD, :after)`)

- **Sinkwells Water-Carrier** _(happy)_: Water carts cross Sinkfield smoothly again — no more grinning teeth in the dunes!

#### The Unquiet Elector (`OS_UNQUIET_ELECTOR`)

*Chapter 14 · an embalmer of Vigil, Vigil (map 770) · rank 3 · 4 points · unlock `badges >= 12`*

A dead Elector keeps walking out of his tomb-mirror to vote. The Veiled Synod says the dead are theirs. Vigil says the dead are Vigil's.

**Quest log steps:** `ask`: Find out what the Elector wants. · `vote`: Hold one last election, for him.

**Reward:** Galarian Yamask Lv 60 (WANDERINGSPIRIT); +4 pts (+2 The Rite of Reflection). **Touches:** Tomb-law vs the Synod; Antumbra joint points.

**Scene `offer`** (event: `pf_quest_run(:OS_UNQUIET_ELECTOR, :offer)`)

- **Vigil Embalmer** _(sad)_: Three nights running, a former Ossarian Elector has walked calmly out of his tomb-mirror holding an uncast clay ballot.
- **Vigil Embalmer** _(neutral)_: The Veiled Synod wants to seal his glass; Vigil law says an Elector's unfinished motion must be heard. Please step across the Barrows glass and hear his vote.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:OS_UNQUIET_ELECTOR, :resolve)`)

- [quest step: vote]
- *By lanternlight beside the obsidian mirror stands the translucent shade of an old senator, clutching a cracked terracotta shard.*
- **The Unquiet Elector** _(neutral)_: Sixty years ago they locked the council chamber doors before my name was called. I only ask one quorum — two living witnesses and one honest ballot box.
- **CHOICE:** Hold one final election for the Unquiet Elector?
  - > Call the roll aloud and hold out the clay ballot urn as witness.
    - [se]
    - *The Elector drops his clay shard cleanly into the urn. A soft chime rings through the mirror-pane — the tally is finally recorded.*
    - **The Unquiet Elector** _(happy)_: 'Nay — against selling the wells to crown-debt.' Recorded. At last... I can sleep.
    - *As his shade fades gently into the silver glass, the faithful Galarian Yamask bearing his runic slab floats forward and bows to you.*
    - **Vigil Embalmer** _(happy)_: Both Vigil and the Veiled Synod salute your tact. Take his Galarian Yamask — it has waited sixty years for a fair witness.
    - [quest complete]
  - > Give me a moment first.
    - **The Unquiet Elector** _(neutral)_: I have waited sixty winters. I can wait another minute.

**Scene `after`** (event: `pf_quest_run(:OS_UNQUIET_ELECTOR, :after)`)

- **Vigil Embalmer** _(happy)_: His tomb-mirror shows only quiet starlight now — and his vote sits inked in the Ossarian Rolls.

#### The Mural Gallery's Missing Letter (`OS_UNOWN_MURALS`)

*Chapter 6 · Curator-Elect Nasrin Vael, the Mural Gallery, Duneholt (map 207) · rank 2 · 3 points · unlock `switch(116) || (switch(195) && badges >= 5)`*

One Unown is missing from the gallery's great inscription, and the sentence is wrong without it.

**Quest log steps:** `ask`: Find the missing Unown letter in the Ossuary of Dunes. · `read`: Read the corrected inscription.

**Reward:** TM28; +3 pts. **Touches:** Lore: the seventeen Plates were LENT (PROPOSAL 1), and somebody took the word off the wall. The blank stone is the Pilgrim Pass's eighteenth shrine.

**Scene `offer`** (event: `pf_quest_run(:OS_UNOWN_MURALS, :offer)`)

- **Curator-Elect Nasrin Vael** _(neutral)_: Every schoolchild in Ossaria recites the same stone line. Except the grammar on our oldest frieze doesn't scan.
- **Curator-Elect Nasrin Vael** _(neutral)_: It reads 'SEVE_TEE_ WERE LE_T - _O_E CAME BACK.' One Unown glyph has flaked out of every gap. The same one.
- **Curator-Elect Nasrin Vael** _(happy)_: Find the glyph that fits the stone, and let's hear what the desert actually wrote.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:OS_UNOWN_MURALS, :resolve)`)

- **CHOICE:** **Curator-Elect Nasrin Vael**: Which single Unown letter completes 'SEVE_TEE_ WERE LE_T - _O_E CAME BACK'?
  - > Unown N: 'SEVENTEEN WERE LENT - NONE CAME BACK.'
    - [quest step: read]
    - [se]
    - [stage] The Unown-N rubbing slots into the frieze. Blue light and loose golden sand ripple along the whole wall, uncovering a second line.
    - **Curator-Elect Nasrin Vael** _(shocked)_: ...Lent. It says LENT.
    - **Curator-Elect Nasrin Vael** _(shocked)_: 'Seventeen were lent. None came back. One stone was left bare, so that somebody would ask why.'
    - **Curator-Elect Nasrin Vael** _(sad)_: Every schoolbook in Ossaria says the Plates were given to us. Somebody took one letter off this wall, and it's been a gift for three hundred years.
    - **Curator-Elect Nasrin Vael** _(neutral)_: Keep this TM. And if you ever find a shrine with nothing in it, stop and look at it for a minute.
    - [quest complete]
  - > Unown S.
    - **Curator-Elect Nasrin Vael** _(neutral)_: 'SEVESTEES' doesn't scan in Old Ossarian. Look closely at the number after sixteen!
  - > Unown R.
    - **Curator-Elect Nasrin Vael** _(neutral)_: Almost. Sound out 'SEVE_TEE_' and '_O_E' aloud!
  - > Let me study the frieze a moment.
    - **Curator-Elect Nasrin Vael** _(neutral)_: Take your time. It's waited a millennium.

**Scene `after`** (event: `pf_quest_run(:OS_UNOWN_MURALS, :after)`)

- **Curator-Elect Nasrin Vael** _(neutral)_: 'Lent.' Four letters. I still catch myself staring at that N when the gallery closes.

#### Where the Well Went (`OS_UNDERSANDS`)

*Chapter 14 · Sahar's foreman, the Duneholt Undersands (map 783) · rank 4 · 4 points · unlock `badges >= 13`*

Duneholt's well is dry. The diggers think the water went down. They want someone to follow it.

**Quest log steps:** `ask`: Escort the dig crew into the Undersands. · `spring`: Find where the water went.

**Reward:** TELLURICSEED x2, EXPCANDYL x2; +4 pts. **Touches:** Groudon arc prelude; V109 DUNEHOLT_WELL.

**Scene `offer`** (event: `pf_quest_run(:OS_UNDERSANDS, :offer)`)

- **Sahar's Dig Foreman** _(sad)_: Duneholt's deep well went bone-dry overnight. Our sounding line says the aquifer dropped straight down into the collapsed Undersands galleries.
- **Sahar's Dig Foreman** _(neutral)_: The tunnels are shifting under tremor shocks. Escort my dig crew down to the lower spring so we see what drank our water!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:OS_UNDERSANDS, :resolve)`)

- **CHOICE:** **Sahar's Dig Foreman**: Gallery Two's ceiling is shedding shale! How do we get the crew safely down to the aquifer floor?
  - > Brace the keystone arch with heavy limestone boulders first, then move the crew in one tight rope-line!
    - [quest step: spring]
    - [se]
    - *Locked tight against the timber shoring, the boulders hold the ceiling steady while every digger reaches the dry cistern bottom unharmed.*
    - *Down on the dark red bedrock, there is no leak — only immense warmth rising through the stone, slow and rhythmic, as though something colossal is breathing in its sleep.*
    - **Sahar's Dig Foreman** _(shocked)_: ...The water didn't drain out. It boiled off from below. Warden Sahar needs to hear this immediately.
    - [script]
    - **Sahar's Dig Foreman** _(happy)_: Thank you for bringing every hand back alive. Take these Telluric Seeds and Exp. Candies.
    - [quest complete]
  - > Sprint down ahead and yell back if it's clear.
    - **Sahar's Dig Foreman** _(panic)_: Half the crew will get cut off if the arch drops behind you! Shore the arch with boulders first!
  - > Let me check my gear first.
    - **Sahar's Dig Foreman** _(neutral)_: Crew's geared up by the rope-winch whenever you're ready.

**Scene `after`** (event: `pf_quest_run(:OS_UNDERSANDS, :after)`)

- **Sahar's Dig Foreman** _(sad)_: Even at noon you can feel that slow red heat pulsing under the dry well-shaft.

#### The Bonewright's Rite (`OS_BONEWRIGHT`)

*Chapter 14 · Curator-Elect Nasrin Vael, Cragholm (map 360) · rank 5 · 5 points · unlock `badges >= 13`*

Reassemble a whole fossil skeleton from the pieces the Rolls have collected across Ossaria, in the right order, in front of the Curators.

**Quest log steps:** `ask`: Bring the five fossil pieces (one from each Ossarian dig) to Cragholm. · `assemble`: Assemble the skeleton.

**Reward:** ABILITYCAPSULE; +5 pts. **Touches:** Cragholm fossil revival.

**Scene `offer`** (event: `pf_quest_run(:OS_BONEWRIGHT, :offer)`)

- **Curator-Elect Nasrin Vael** _(neutral)_: Ossaria's final Trial rite: the Bonewright's Assembly. Five excavated fossil segments sit on the slate table before the Curators.
- **Curator-Elect Nasrin Vael** _(neutral)_: Mount the skeleton from structural foundation to crest without turning it into another 'Kevin II'. Ready to step up to the plinth?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:OS_BONEWRIGHT, :resolve)`)

- [quest step: assemble]
- **CHOICE:** **Curator-Elect Nasrin Vael**: Step 1 — What anchors the whole fossil frame onto the display plinth?
  - > The pelvis & hind femur struts first, then the dorsal spine arch.
    - [se]
    - **Curator-Elect Nasrin Vael** _(happy)_: Exact load-bearing geometry! Now the torso and crest...
  - > Glue the skull straight onto the tail tip.
    - **Curator-Elect Nasrin Vael** _(sad)_: ...The Curators politely whisper 'Kevin II' and hand you the wrench to start over. Anchor the legs and spine first!
  - > Let me step back for a second.
    - **Curator-Elect Nasrin Vael** _(neutral)_: The five bone crates will stay laid out for you.
    - [end scene]
- **CHOICE:** **Curator-Elect Nasrin Vael**: Step 2 — The curved ribcage, broad fore-claws, and crested tyrant skull remain. Which order locks the balance?
  - > Lock the ribcage onto the spine, balance the counter-weight tail, then seat the crested skull last.
    - [se]
    - *The final vertebra clicks home with resonant precision — a towering ancient Tyrantrum silhouette standing in flawless equilibrium!*
    - **Curator-Elect Nasrin Vael** _(happy)_: Magnificent! Not a single pin out of true — zero 'Kevin II' jokes from the back row! Take this Ability Capsule, Master Bonewright of Ossaria!
    - [quest complete]
  - > Put the heavy skull on before counter-balancing the tail.
    - **Curator-Elect Nasrin Vael** _(sad)_: Whoa — catch it! Counter-balance with the tail before seating the skull! Try again cleanly!
    - *With the tail bolted first, the skull settles smoothly into perfect balance!*
    - **Curator-Elect Nasrin Vael** _(happy)_: Saved cleanly! The Curators applaud — take this Ability Capsule as Bonewright of Ossaria!
    - [quest complete]

**Scene `after`** (event: `pf_quest_run(:OS_BONEWRIGHT, :after)`)

- **Curator-Elect Nasrin Vael** _(happy)_: Every visiting student sketches your Cragholm mount. Best assembly in thirty years!

#### Two Ghosts in the Sand (`CB_JUNO_KESTREL_2`)

*Chapter 7 · Juno, Duneholt Terrace (map 200) · rank 2 · 2 points · unlock `badges >= 4 && var(102) < 10`*

Share a brazier in Duneholt while Juno and Tessa talk about the people they don't talk about.

**Quest log steps:** `ask`: Sit by the Duneholt brazier with Juno and Tessa.

**Reward:** EXPCANDYL, JUNO+2; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_JUNO_KESTREL_2, :offer)`)

- [script]
- **Juno** _(sad)_: Out here the wind buries everything you build unless you keep digging it back out. Even Sweetpea's been sorting bruised figs beside the brazier just to keep busy. Look, she nudged the cleanest one right against Tessa's knee.
- [script]
- **Tessa** _(sad)_: My brother's got six Poké Balls in a drawer. Crownhaven sent him home and he put them in and shut it. He oils the runners, so it won't squeak if he ever opens it. He thinks I don't know.
- **Juno** _(sad)_: Aunt Elin's still under the Bride Tree's bloom, and Uncle Rowan hasn't written since Briarwick... Sometimes I'm scared if I stop counting the names, I'll start forgetting what their voices sounded like.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_JUNO_KESTREL_2, :resolve)`)

- **CHOICE:** **Tessa**: You don't have to fix it, \PN. Just tell us straight. Is remembering worth the weight?
  - > Tell them the people we remember only vanish if we stop carrying them.
    - [script]
    - **Juno** _(crying)_: Heh... sorry, desert dust in my eyes. Sweetpea agrees, look at her patting your elbow! Then we don't drop a single name, Tessa. Not Aunt Elin, and not your brother's six.
    - **Tessa** _(neutral)_: ...Yeah. Deal, Hale. And stop trying to hand me another fig. ...Actually, fine. Give it here.
  - > Sit silent and feed dry brushwood onto the brazier until the sparks climb.
    - [script]
    - **Tessa** _(sad)_: ...Nobody's said anything for ten minutes. Best conversation I've had since Saltmere.
    - **Juno** _(happy)_: Look at that fire catching bright against the sandstone. Thank you for sitting through the quiet with us, \PN.
  - > Let me stretch my legs and come right back.
    - **Juno** _(neutral)_: Brazier's got plenty of kindling left. Save yourself a warm stone.
    - [end scene]
- **Tessa** _(neutral)_: Nobody walks back out into that desert half-asleep. Take this Exp. Candy L. We both pitched in for it.
- **Juno** _(happy)_: Wherever the road goes tomorrow, we're walking it together, even if Tessa pretends she's only here to beat you to the next badge.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_JUNO_KESTREL_2, :after)`)

- **Juno** _(happy)_: The embers lasted till sunrise, and Tessa didn't even complain when Sweetpea fell asleep leaning on her sleeve.

#### The Painted Slab (`PD_RUNERIGUS_SLAB`)

*Chapter 7 · Ossarian Archivist, Duneholt Ruins (map 200) · rank 2 · 2 points · unlock `badges >= 4`*

Piece together a painted clay tablet in Duneholt's ruins without waking its ancient wrath.

**Quest log steps:** `ask`: Fit the three red-ochre clay fragments together gently.

**Reward:** SOFTSAND, Galarian Yamask Lv 44 (WANDERINGSPIRIT); +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PD_RUNERIGUS_SLAB, :offer)`)

- [script]
- **Ossarian Archivist** _(neutral)_: Easy on the loose flagstones — hear that dry, humming scrape under the dune-shade? That's a three-piece red-ochre fresco broken clean out of an old pre-Gilded frieze.
- **Ossarian Archivist** _(sad)_: Pokédex says Runerigus is an ancient painting given angry life by a grudge. Warden Sahar always tells us: the desert keeps everything, so knock politely before you touch what's buried.
- **Ossarian Archivist** _(neutral)_: Two shards seated fine, only the last corner vibrates whenever my brass calipers get near it. Want to try bare hands?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PD_RUNERIGUS_SLAB, :resolve)`)

- **CHOICE:** **Ossarian Archivist**: The ochre lines are humming like a plucked string. How do we seat the last piece?
  - > Lower the ochre corner slowly with bare fingers, zero rush.
    - [se]
    - [script]
    - **Ossarian Archivist** _(surprised)_: Not a crack — and the angry vibration dropped straight into a calm chime! Look at that tiny wisp tracing its shadowy hand along the mended seam!
    - **Ossarian Archivist** _(happy)_: Aurelius's gold rots and cracks, yet honest clay remembers who treated it gently.
  - > Brush the grit off the border rune first before seating the shard.
    - [se]
    - [script]
    - **Ossarian Archivist** _(happy)_: Aha! Sahar's own textbook rule — clean the threshold before you knock! The clay locked flush as if it had never broken at all.
    - **Ossarian Archivist** _(surprised)_: Wait — don't blink! Something small just peeled straight out of the shadow behind the frieze!
  - > Give me a minute to dust my hands.
    - **Ossarian Archivist** _(neutral)_: No hurry — clay's waited three centuries, it won't mind five minutes.
    - [end scene]
- [script]
- **Ossarian Archivist** _(happy)_: A Galarian Yamask drifted right off the mended slab to hover behind your shoulder! Take it and this Soft Sand — clearly it likes your manners better than my calipers.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_RUNERIGUS_SLAB, :after)`)

- **Ossarian Archivist** _(happy)_: Mended tablet hasn't hummed in anger once since you left. Warden Sahar already asked who had hands steady enough to seat it bare.

#### Ruin Contract: Resonant Wedges (`RUIN_CT_SEAM_CHARGES`)

*Chapter 14 · Black-Market Broker, Cragholm Deep Seams (Altered Act IV) (map 360) · rank 1 · 4 points · unlock `ruin_act4`*

A fixer pays well to loosen the lift-shaft anchors before Bastian's miners notice.

**Quest log steps:** `accept`: Take the Resonant Wedges from the Cragholm Broker. · `plant`: Drive the Resonant Wedges into the Deep-Seam anchors.

**Reward:** $15000, ASSAULTVEST; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:RUIN_CT_SEAM_CHARGES, :offer)`)

- *Broker: Quiet, traveler. My buyer wants the lower lift cables slack by nightfall. Interested?*
- [quest accepted]
- [quest step: plant]
- *Broker: Four Resonant Wedges. Snap them onto the winches — clean, quiet, no witnesses.*

**Scene `resolve`** (event: `pf_quest_run(:RUIN_CT_SEAM_CHARGES, :resolve)`)

- *You slot the Resonant Wedges into Cragholm's lift winches. A low metallic groan rolls down the chasm.*
- *Broker: Clean work. Take the Vest and the coin — Ossaria's veins are wide open now.*
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:RUIN_CT_SEAM_CHARGES, :after)`)

- *Broker: The lower lift cables are already slack. Bastian won't hear the snap until it's too late.*

#### Sunstroke (`ER_C05_1`)

*Chapter 5 · Sinkwell Medic, Duneholt - Sinkwells (map 214) · rank 1 · 1 points · unlock `badges >= 4`*

Bring the Sinkwell medic 3 Hyper Potions.

**Quest log steps:** `ask`: Bring the Sinkwell medic 3 Hyper Potions.

**Reward:** $900, EXPCANDYM x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C05_1, :offer)`)

- **Sinkwell Medic** _(neutral)_: Noon sun bakes Duneholt's Sinkwells like a brick oven—weary Pokémon drop from sunstroke faster than cold cloths can help.
- **Sinkwell Medic** _(neutral)_: Could you bring me 3 Hyper Potions to stock the shade-post?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Sinkwell Medic** _(neutral)_: Bless your canteens! Three Hyper Potions—I'll keep the shade-tent pitched right here.
  - > Not now.
    - **Sinkwell Medic** _(neutral)_: Drink plenty of water yourself if you're heading deeper into the wells.

**Scene `turnin`** (event: `pf_quest_run(:ER_C05_1, :turnin)`)

- [if `item_qty(:HYPERPOTION) >= 3`]
  - [hand over HYPERPOTION]
  - **Sinkwell Medic** _(neutral)_: Three Hyper Potions! That'll pull the worst sunstroke cases right back onto their feet—take this!
  - [quest complete]
- [else]
  - **Sinkwell Medic** _(neutral)_: Still short those 3 Hyper Potions? Any Poké Mart keeps 'em cool behind the counter.

**Scene `after`** (event: `pf_quest_run(:ER_C05_1, :after)`)

- **Sinkwell Medic** _(neutral)_: Strung two fresh linen shade-sails over the well steps too. Hardly a dizzy Pokémon all week!

#### The Elector's Order (`ER_C05_3`)

*Chapter 5 · Palace Steward, Elector's Palace - Courtyard (map 205) · rank 1 · 1 points · unlock `badges >= 4`*

Take the steward's order to the spice merchant in the Terrace Bazaar.

**Quest log steps:** `ask`: Take the steward's order to the spice merchant in the Terrace Bazaar. · `report`: Tell Palace Steward it was delivered.

**Reward:** $900, EXPCANDYM x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C05_3, :offer)`)

- **Palace Steward** _(neutral)_: The Elector demands crimson saffron for tonight's feast, and Duneholt's proud Terrace Bazaar refuses to send runners up here.
- **Palace Steward** _(neutral)_: Would you carry this sealed requisition down to the Spice Merchant in the Terrace Bazaar?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Palace Steward** _(neutral)_: Splendid—straight down to the Spice Merchant in the Terrace Bazaar, and do mind the wax seal.
  - > Not now.
    - **Palace Steward** _(neutral)_: Heaven help the kitchen staff if the Elector eats pale rice tonight...

**Scene `turnin`** (event: `pf_quest_run(:ER_C05_3, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Palace Steward** _(neutral)_: Saffron secured before dusk! You've spared my ears a three-hour lecture—accept this purse!
  - [quest complete]
- [else]
  - **Palace Steward** _(neutral)_: Still holding the palace order? The Spice Merchant is waiting down in the Terrace Bazaar.

**Scene `after`** (event: `pf_quest_run(:ER_C05_3, :after)`)

- **Palace Steward** _(neutral)_: The banquet rice gleamed like desert gold. Even the Elector paused to praise the seasoning.

**Scene `handoff`** (event: `pf_quest_run(:ER_C05_3, :handoff)`)

- **Spice Merchant** _(neutral)_: Oh, the Elector's gold seal, is it? Tell the stiff-necked steward his saffron reaches the gate by sundown—for full price!
- [quest step: report]

#### The Lost Keys (`ER_C05_4`)

*Chapter 5 · Sandgate Guard, Duneholt - Sandgate (map 203) · rank 1 · 1 points · unlock `badges >= 4`*

Find the guard's keys in the Sinkwells.

**Quest log steps:** `ask`: Find the guard's keys in the Sinkwells. · `report`: Bring it back to Sandgate Guard.

**Reward:** $900, EXPCANDYM x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C05_4, :offer)`)

- **Sandgate Guard** _(neutral)_: Chased a melon-thief into the Sinkwells and dropped the Sandgate postern keys! If the Captain finds out, I'm ruined.
- **Sandgate Guard** _(neutral)_: Could you scout Duneholt's Sinkwells and fetch those keys back—quietly?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Sandgate Guard** _(neutral)_: You're a true friend! Check the lower alleys of the Sinkwells, and mum's the word!
  - > Not now.
    - **Sandgate Guard** _(neutral)_: Keep your voice down, then—I'll try stalling lock-up with a bent copper nail.

**Scene `turnin`** (event: `pf_quest_run(:ER_C05_4, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Sandgate Guard** _(neutral)_: Every last ward-key accounted for! My stripe stays on my sleeve—take this, and we never spoke!
  - [quest complete]
- [else]
  - **Sandgate Guard** _(neutral)_: No clink of iron yet? Try the sandy corners down in Duneholt's Sinkwells.

**Scene `after`** (event: `pf_quest_run(:ER_C05_4, :after)`)

- **Sandgate Guard** _(neutral)_: Captain asked why I looked ten pounds lighter this morning. Told him it was the dry Ossarian breeze.

**Scene `found`** (event: `pf_quest_run(:ER_C05_4, :found)`)

- *Half-buried in windblown grit lies a hefty iron ring strung with Sandgate postern keys.*
- [quest step: report]

#### Who Turns Out the Lamps? (`ER_C05_5`)

*Chapter 5 · Aquifer Lamplighter, Duneholt - Aquifer Quarter (map 204) · rank 1 · 1 points · unlock `badges >= 4`*

Show the lamplighter a Ghost-type Pokémon.

**Quest log steps:** `ask`: Show the lamplighter a Ghost-type Pokémon.

**Reward:** $900, EXPCANDYM x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C05_5, :offer)`)

- **Aquifer Lamplighter** _(neutral)_: Every midnight in the Aquifer Quarter, something cold snuffs out six bronze lanterns in a row—not a breath of desert wind in the alley!
- **Aquifer Lamplighter** _(neutral)_: Reckon a Ghost-type Pokémon could have a quiet word with our prankster. Got one with you?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Aquifer Lamplighter** _(neutral)_: Grand! Bring a Ghost-type along and let's see who's hoarding the dark down here.
  - > Not now.
    - **Aquifer Lamplighter** _(neutral)_: Back to carrying triple flint-tinders on my belt, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C05_5, :turnin)`)

- [if `party_has_type(:GHOST)`]
  - **Aquifer Lamplighter** _(neutral)_: Hear that quiet giggle? Whatever it was just bowed to your Ghost-type and drifted off! Here's your pay!
  - [quest complete]
- [else]
  - **Aquifer Lamplighter** _(neutral)_: No Ghost-type travelling with you yet? Bring one by so my lamps stop winking out!

**Scene `after`** (event: `pf_quest_run(:ER_C05_5, :after)`)

- **Aquifer Lamplighter** _(neutral)_: Not a single lamp snuffed all week—still leave one tiny tallow candle by the cistern out of respect.

#### The Dragon of the Palace (`ER_C05_7`)

*Chapter 5 · Palace Storyteller, Elector's Palace - Courtyard (map 205) · rank 1 · 1 points · unlock `badges >= 4`*

Show the storyteller a Drampa.

**Quest log steps:** `ask`: Show the storyteller a Drampa.

**Reward:** $900, EXPCANDYM x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C05_7, :offer)`)

- **Palace Storyteller** _(neutral)_: Duneholt's oldest ballad sings of a gentle cloud-maned dragon in the palace palms. Always wondered if it meant Drampa!
- **Palace Storyteller** _(neutral)_: Could you bring a Drampa here so I can see the legend breathing?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Palace Storyteller** _(neutral)_: Ah, a story coming alive! Show me a Drampa whenever your path brings one close.
  - > Not now.
    - **Palace Storyteller** _(neutral)_: Legends are patient, traveller. Come back whenever the wind carries one near.

**Scene `turnin`** (event: `pf_quest_run(:ER_C05_7, :turnin)`)

- [if `party_has(:DRAMPA)`]
  - **Palace Storyteller** _(neutral)_: Gentle eyes, storm-cloud mane—it's the ballad's guardian down to the last scale! Take this token!
  - [quest complete]
- [else]
  - **Palace Storyteller** _(neutral)_: No Drampa yet? Old tales say they drift down from high peaks when the clouds sit low.

**Scene `after`** (event: `pf_quest_run(:ER_C05_7, :after)`)

- **Palace Storyteller** _(neutral)_: Rewrote the third verse to name Drampa proper. Even the palace guards pause to listen now.

#### Water for the Bazaar (`ER_C05_8`)

*Chapter 5 · Aquifer Water-Seller, Duneholt - Aquifer Quarter (map 204) · rank 1 · 1 points · unlock `badges >= 4`*

Take the water-seller's jug to the bazaar's tea house.

**Quest log steps:** `ask`: Take the water-seller's jug to the bazaar's tea house. · `report`: Tell Aquifer Water-Seller it was delivered.

**Reward:** $900, EXPCANDYM x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C05_8, :offer)`)

- **Aquifer Water-Seller** _(neutral)_: The Terrace Bazaar tea house swears only sweet deep-aquifer water brews mint tea right, and my donkey threw a shoe halfway up the ramp.
- **Aquifer Water-Seller** _(neutral)_: Could you carry this sealed clay water-jug up to the Tea House Owner in Duneholt's Terrace Bazaar?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Aquifer Water-Seller** _(neutral)_: Fine grip! Carry it steady to the Tea House Owner in the Terrace Bazaar—no spilling gold!
  - > Not now.
    - **Aquifer Water-Seller** _(neutral)_: Fair enough—donkey and I will sit in the shade till the farrier arrives.

**Scene `turnin`** (event: `pf_quest_run(:ER_C05_8, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Aquifer Water-Seller** _(neutral)_: Delivered without a drop lost? In Ossaria that's higher praise than silver—take your pay!
  - [quest complete]
- [else]
  - **Aquifer Water-Seller** _(neutral)_: Still balancing that aquifer jug? The Tea House Owner's waiting in Duneholt's Terrace Bazaar.

**Scene `after`** (event: `pf_quest_run(:ER_C05_8, :after)`)

- **Aquifer Water-Seller** _(neutral)_: Whole Bazaar's lining up for their evening mint pot. Good water always wins.

**Scene `handoff`** (event: `pf_quest_run(:ER_C05_8, :handoff)`)

- **Tea House Owner** _(neutral)_: Cool, sweet aquifer spring water! Not a grain of alkali—tell that water-seller his cup's on the house!
- [quest step: report]

#### The Lost Locket (`ER_C08_1`)

*Chapter 8 · Ashwood Hermit, The Petrified Ashwood (map 663) · rank 1 · 1 points · unlock `badges >= 7`*

Find the hermit's locket in the Cinderhorn Caldera.

**Quest log steps:** `ask`: Find the hermit's locket in the Cinderhorn Caldera. · `report`: Bring it back to Ashwood Hermit.

**Reward:** $1350, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C08_1, :offer)`)

- **Ashwood Hermit** _(neutral)_: Dropped my silver locket inside The Cinderhorn Caldera when a tremor shook the shelf—my late wife's painted portrait's tucked inside.
- **Ashwood Hermit** _(neutral)_: My lungs can't take caldera fumes a second time. Could you look for it?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Ashwood Hermit** _(neutral)_: Kind soul... search the warm ledges inside The Cinderhorn Caldera.
  - > Not now.
    - **Ashwood Hermit** _(neutral)_: I understand—the caldera's fierce. I'll wait by the ashwood.

**Scene `turnin`** (event: `pf_quest_run(:ER_C08_1, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Ashwood Hermit** _(neutral)_: Clasp held fast—her smile isn't even smudged! Keep this purse; you've returned more than silver.
  - [quest complete]
- [else]
  - **Ashwood Hermit** _(neutral)_: No gleam of silver yet? Check the warm rocks inside The Cinderhorn Caldera.

**Scene `after`** (event: `pf_quest_run(:ER_C08_1, :after)`)

- **Ashwood Hermit** _(neutral)_: Open the locket each sunrise while the kettle sings. The Ashwood feels warmer now.

**Scene `found`** (event: `pf_quest_run(:ER_C08_1, :found)`)

- *Resting unbroken on a dark basalt ledge lies a small silver locket, its clasp still shut tight against the ash.*
- [quest step: report]

#### Testing the Ore (`ER_C08_2`)

*Chapter 8 · Barrens Prospector, The Cinderglass Barrens (map 662) · rank 1 · 1 points · unlock `badges >= 7`*

Show the prospector a Steel-type Pokémon.

**Quest log steps:** `ask`: Show the prospector a Steel-type Pokémon.

**Reward:** $1350, EXPCANDYM x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C08_2, :offer)`)

- **Barrens Prospector** _(neutral)_: Cracked a bright seam in the Cinderglass Barrens that looks like fool's pyrite—only a Steel-type Pokémon scents true iron.
- **Barrens Prospector** _(neutral)_: Got a Steel-type willing to give my sample a sniff?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Barrens Prospector** _(neutral)_: Hot diggity! Bring any Steel-type right back here and we'll see if I'm buying a mule!
  - > Not now.
    - **Barrens Prospector** _(neutral)_: Alright—back to squinting at shiny rocks under a blistering Ossarian sun.

**Scene `turnin`** (event: `pf_quest_run(:ER_C08_2, :turnin)`)

- [if `party_has_type(:STEEL)`]
  - **Barrens Prospector** _(neutral)_: Look at its eyes light up—pure high-grade magnetite! I'm finally out of debt—take your assay cut!
  - [quest complete]
- [else]
  - **Barrens Prospector** _(neutral)_: No Steel-type travelling with you yet? Bring one by to test my ore seam!

**Scene `after`** (event: `pf_quest_run(:ER_C08_2, :after)`)

- **Barrens Prospector** _(neutral)_: Staked the claim proper and bought two sturdy pack-carts. Drinks are on me in Duneholt!

#### Bugs in the Bones (`ER_C14_1`)

*Chapter 14 · Bone-Carter, The Bone-Carters' Camp (map 930) · rank 1 · 1 points · unlock `badges >= 13`*

Show the bone-carter a Bug-type Pokémon.

**Quest log steps:** `ask`: Show the bone-carter a Bug-type Pokémon.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_1, :offer)`)

- **Bone-Carter** _(neutral)_: Something tiny is boring neat pinholes right through our dry relic-crates at Bone-Carters' Camp, and desert dust hides 'em clean from human eyes.
- **Bone-Carter** _(neutral)_: Bring a Bug-type Pokémon to flush out whatever's chewing our bones?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Bone-Carter** _(neutral)_: Fair deal! Bring any Bug-type back to camp before my whole wagon turns to sawdust.
  - > Not now.
    - **Bone-Carter** _(neutral)_: Back to rattling every bone-box by hand under the Ossarian sun, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_1, :turnin)`)

- [if `party_has_type(:BUG)`]
  - **Bone-Carter** _(neutral)_: Aha—a cluster of chalk-beetles tucked inside the ribs! Swept 'em clean into a jar—here's your silver!
  - [quest complete]
- [else]
  - **Bone-Carter** _(neutral)_: No Bug-type in your belt yet? Bring one by to sniff out our timber pests!

**Scene `after`** (event: `pf_quest_run(:ER_C14_1, :after)`)

- **Bone-Carter** _(neutral)_: Released those beetles out past the Dry Tide and sealed the wagon seams with pine tar. Zero pinholes!

#### A Healing Fish (`ER_C14_3`)

*Chapter 14 · Camp Cook, The Bone-Carters' Camp (map 930) · rank 1 · 1 points · unlock `badges >= 13`*

Show the cook an Alomomola.

**Quest log steps:** `ask`: Show the cook an Alomomola.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_3, :offer)`)

- **Camp Cook** _(neutral)_: Every caravan doc out on the dunes swaps tales of Alomomola—a gentle sea-Pokémon whose touch mends bruised ribs faster than bone-broth.
- **Camp Cook** _(neutral)_: Could you show me an Alomomola right here at the Bone-Carters' Camp?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Camp Cook** _(neutral)_: Would brighten the whole cook-fire! Bring an Alomomola by whenever you catch one.
  - > Not now.
    - **Camp Cook** _(neutral)_: I'll keep stirring my onion stew right here till you swing back.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_3, :turnin)`)

- [if `party_has(:ALOMOMOLA)`]
  - **Camp Cook** _(neutral)_: Look how calm it floats—the whole camp's shoulders just dropped an inch! Take this with my thanks!
  - [quest complete]
- [else]
  - **Camp Cook** _(neutral)_: No Alomomola yet? Sailors say they drift through warm open swells—worth casting a line!

**Scene `after`** (event: `pf_quest_run(:ER_C14_3, :after)`)

- **Camp Cook** _(neutral)_: Made a coast trip after seeing yours and befriended an Alomomola myself. Best camp healer in Ossaria!

#### A Salty Pokémon (`ER_C14_8`)

*Chapter 14 · Jawbone Salt-Miner, The Jawbone Ridge (map 780) · rank 1 · 1 points · unlock `badges >= 13`*

Show the salt-miner a Naclstack.

**Quest log steps:** `ask`: Show the salt-miner a Naclstack.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_8, :offer)`)

- **Jawbone Salt-Miner** _(neutral)_: I've mined salt on Jawbone Ridge twenty years, and caravan folk keep bragging about Naclstack—a Pokémon made of pure salt!
- **Jawbone Salt-Miner** _(neutral)_: Could you show me a Naclstack so I can see nature's own salt-block?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Jawbone Salt-Miner** _(neutral)_: Ha—now THAT'S a meeting of crafts! Bring a Naclstack up to the ridge anytime!
  - > Not now.
    - **Jawbone Salt-Miner** _(neutral)_: Back to tapping plain white veins with my iron wedge, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_8, :turnin)`)

- [if `party_has(:NACLSTACK)`]
  - **Jawbone Salt-Miner** _(neutral)_: Translucent, zero iron-grit, pure cubic crystal—puts my best pickaxe to shame! Take this!
  - [quest complete]
- [else]
  - **Jawbone Salt-Miner** _(neutral)_: No Naclstack yet? Check rocky ridges and caverns—they look just like stacked mineral blocks!

**Scene `after`** (event: `pf_quest_run(:ER_C14_8, :after)`)

- **Jawbone Salt-Miner** _(neutral)_: Befriended a Naclstack of my own last Tuesday. Sniffs out the cleanest salt pockets through six feet of limestone!

#### The Lost Rope (`ER_C14_10`)

*Chapter 14 · Jawbone Climber, The Jawbone Ridge (map 780) · rank 1 · 1 points · unlock `badges >= 13`*

Find the climber's rope in Stonesleep.

**Quest log steps:** `ask`: Find the climber's rope in Stonesleep. · `report`: Bring it back to Jawbone Climber.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_10, :offer)`)

- **Jawbone Climber** _(neutral)_: Rested inside Stonesleep and marched back up Jawbone Ridge without my braided climbing rope—useless on sheer shale without it!
- **Jawbone Climber** _(neutral)_: Could you slip into Stonesleep and haul my coiled rope back?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Jawbone Climber** _(neutral)_: Much obliged! Search around Stonesleep—hemp coil with a heavy figure-eight knot at the tail.
  - > Not now.
    - **Jawbone Climber** _(neutral)_: Guess I'm admiring the ridge summit strictly from sea-level till then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_10, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Jawbone Climber** _(neutral)_: Not a single frayed strand! Back up the north chimney before noon—here's your finder's silver!
  - [quest complete]
- [else]
  - **Jawbone Climber** _(neutral)_: No coiled climbing rope yet? Check beside the still monoliths inside Stonesleep.

**Scene `after`** (event: `pf_quest_run(:ER_C14_10, :after)`)

- **Jawbone Climber** _(neutral)_: Topped Jawbone Crest at sunrise yesterday. Could see all the way to the salt flats from up there!

**Scene `found`** (event: `pf_quest_run(:ER_C14_10, :found)`)

- *Coiled neatly beside a silent grey stone lies sixty feet of stout braided climbing rope, knotted tight at the end.*
- [quest step: report]

#### Eyes in the Dark (`ER_C14_11`)

*Chapter 14 · Dry Tide Smuggler, The Dry Tide (map 810) · rank 1 · 1 points · unlock `badges >= 13`*

Show the smuggler a Dark-type Pokémon.

**Quest log steps:** `ask`: Show the smuggler a Dark-type Pokémon.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_11, :offer)`)

- **Dry Tide Smuggler** _(neutral)_: Guiding flat-skiffs across The Dry Tide's midnight shoals without lanterns takes eyes that read pitch-black silhouettes—and mine are getting old.
- **Dry Tide Smuggler** _(neutral)_: Have you a Dark-type Pokémon so I can see how steady they navigate the gloom?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Dry Tide Smuggler** _(neutral)_: Keep it quiet and bring any Dark-type right back here—I pay clean coin.
  - > Not now.
    - **Dry Tide Smuggler** _(neutral)_: Suit yourself. Plenty of jagged ribs out there to scrape a hull on.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_11, :turnin)`)

- [if `party_has_type(:DARK)`]
  - **Dry Tide Smuggler** _(neutral)_: Spotted every buried reef-rib through pitch ink without blinking! Now I know what partner to seek—take this!
  - [quest complete]
- [else]
  - **Dry Tide Smuggler** _(neutral)_: No Dark-type in your belt yet? Bring one by—just between us night-runners!

**Scene `after`** (event: `pf_quest_run(:ER_C14_11, :after)`)

- **Dry Tide Smuggler** _(neutral)_: Not a single scraped keel on three moonless runs. Quiet tides make tidy ledgers.

#### Short on Poké Balls (`ER_C14_12`)

*Chapter 14 · Dry Tide Catcher, The Dry Tide (map 810) · rank 1 · 1 points · unlock `badges >= 13`*

Bring the catcher 4 Poké Balls.

**Quest log steps:** `ask`: Bring the catcher 4 Poké Balls.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_12, :offer)`)

- **Dry Tide Catcher** _(neutral)_: Rare desert scavengers are darting across The Dry Tide right past my boots, and I just threw my last Poké Ball into the wind!
- **Dry Tide Catcher** _(neutral)_: Could you run me 4 Poké Balls before this pack scatters back underground?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Dry Tide Catcher** _(neutral)_: Legend! Four plain Poké Balls—I'll stay crouched behind this driftwood watching 'em!
  - > Not now.
    - **Dry Tide Catcher** _(neutral)_: Nooo—there goes a shiny beetle behind the dunes already!

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_12, :turnin)`)

- [if `item_qty(:POKEBALL) >= 4`]
  - [hand over POKEBALL]
  - **Dry Tide Catcher** _(neutral)_: Four crisp Poké Balls—BACK IN BUSINESS! Take this coin before I dive into that sand-bank!
  - [quest complete]
- [else]
  - **Dry Tide Catcher** _(neutral)_: Still short those 4 Poké Balls? Grab four from any Poké Mart before the dunes go empty!

**Scene `after`** (event: `pf_quest_run(:ER_C14_12, :after)`)

- **Dry Tide Catcher** _(neutral)_: Landed three brand-new species before sunset! Fourth one kicked sand in my eyes and bolted, fair play.

#### A Strong Trunk (`ER_C14_13`)

*Chapter 14 · Jawbone Herder, The Jawbone Ridge (map 780) · rank 1 · 1 points · unlock `badges >= 13`*

Show the herder a Phanpy.

**Quest log steps:** `ask`: Show the herder a Phanpy.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_13, :offer)`)

- **Jawbone Herder** _(neutral)_: Packing water casks up Jawbone Ridge wears out full-grown mules in a week, yet desert herders swear tiny Phanpy haul twice their weight grinning!
- **Jawbone Herder** _(neutral)_: Could you show me a Phanpy so I can see that trunk strength firsthand?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Jawbone Herder** _(neutral)_: Splendid! Bring a Phanpy up to the ridge whenever you've got one rolling along.
  - > Not now.
    - **Jawbone Herder** _(neutral)_: Back to slinging twin leather skins across my own shoulders, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_13, :turnin)`)

- [if `party_has(:PHANPY)`]
  - **Jawbone Herder** _(neutral)_: Lifted my full oak water-cask one-handed like it was a gourd! Unbelievable! Here's your pay!
  - [quest complete]
- [else]
  - **Jawbone Herder** _(neutral)_: No Phanpy yet? Try rocky foothills and dry slopes—they love rolling downhill fast.

**Scene `after`** (event: `pf_quest_run(:ER_C14_13, :after)`)

- **Jawbone Herder** _(neutral)_: Caught a lively Phanpy myself last week. Races me up Jawbone Ridge with two casks strapped on!

#### The Lost Spyglass (`ER_C14_15`)

*Chapter 14 · Camp Lookout, The Bone-Carters' Camp (map 930) · rank 1 · 1 points · unlock `badges >= 13`*

Find the lookout's spyglass in the Darkglass Mine.

**Quest log steps:** `ask`: Find the lookout's spyglass in the Darkglass Mine. · `report`: Bring it back to Camp Lookout.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_15, :offer)`)

- **Camp Lookout** _(neutral)_: Was scouting dust-plumes above Darkglass Mine B1F when a rock-slide rattled my ledge—dropped my folding brass spyglass straight down the shaft!
- **Camp Lookout** _(neutral)_: Can't spot desert squalls or raiders without that lens. Could you search Darkglass Mine B1F?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Camp Lookout** _(neutral)_: Eagle eyes! Check the lower floor of Darkglass Mine—B1F—near the old ore-rails.
  - > Not now.
    - **Camp Lookout** _(neutral)_: Guess I'm squinting into glare with cupped palms till then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_15, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Camp Lookout** _(neutral)_: Focuses crisp to the horizon! Saved the whole Bone-Carters' perimeter—take your bounty!
  - [quest complete]
- [else]
  - **Camp Lookout** _(neutral)_: No brass spyglass yet? Search down on Darkglass Mine B1F—watch your footing on the dark glass.

**Scene `after`** (event: `pf_quest_run(:ER_C14_15, :after)`)

- **Camp Lookout** _(neutral)_: Spotted a white-out sandstorm three leagues out yesterday. Had every wagon lashed down before the first gust!

**Scene `found`** (event: `pf_quest_run(:ER_C14_15, :found)`)

- *Balanced across the rim of an abandoned ore-cart gleams a collapsible brass spyglass, both glass lenses uncracked.*
- [quest step: report]

### The Rite of Reflection

#### The Still Water (`AN_OCTAVE_STILL_WATER`)

*Chapter 13 · Lento of the Octave (the Rite, read at Glassmere), the frozen Mirror Mere, past Glassmere (map 742) · rank 1 · 4 points · unlock `badges >= 11`*

Mirror-writing in the reading-pool: the Mirror Mere froze in summer. Its singer won't leave the ice. Her reflection is under it.

**Quest log steps:** `ask`: Find the singer on the frozen Mirror Mere. · `cracks`: Lector Saffi: in Antumbra you free a thing by holding it backwards. Walk the three cracks in the ice from their ends to their starts. · `duel`: The ice is thin and Lento is ready to let go.

**Reward:** $4000, MIRRORHERB; +4 pts. **Touches:** The Octave: Lento (7 of 8 in gym order); the Rite of Reflection.

**Scene `offer`** (event: `pf_quest_run(:AN_OCTAVE_STILL_WATER, :offer)`)

- [stage] The Mirror Mere, frozen white in high summer. In the middle of the ice a woman in Choir grey stands perfectly still beside a Glaceon. Under the ice, her reflection stands upside down, beating softly on it.
- **Lento** _(neutral)_: Hello. Hello.
- **Lento** _(neutral)_: I'm Lento. Lento. Of the Octave. I say things twice. Once for me, once for her. Habit. Habit.
- **Lento** _(sad)_: Reflections wander here. Mine wanted to go. Hush froze the mere so she couldn't. I didn't ask it to. I didn't ask it not to.
- **Lento** _(sad)_: Now she's under there and I'm up here, and neither of us can leave. Slowly, slowly, I've noticed this is worse.
- **CHOICE:** Help Lento?
  - > How?
    - **Lento** _(neutral)_: Lector Saffi would know. She reads the Rite at Glassmere. She'll tell you backwards. Listen backwards.
    - **Lector Saffi Ivarne** _(neutral)_: (Her mirror-writing in the reading-pool, read in the glass:) TO FREE A THING IN ANTUMBRA, HOLD IT BACKWARDS. WALK EACH CRACK FROM ITS END TO ITS START.
    - [quest accepted]
    - [quest step: cracks]
  - > I'll come back.
    - **Lento** _(neutral)_: Slowly. Slowly. We'll be here.

**Scene `crack`** (event: `pf_quest_run(:AN_OCTAVE_STILL_WATER, :crack)`)

- [stage] A long crack across the ice. You find where it ends and walk it back to where it began. Under your feet, the reflection walks it with you, upside down, the other way.
- [if `quest_count(:SELF, :cracks) >= 3`]
  - *On the third crack the ice sighs. It does not break. It just stops holding on.*
  - [stage] Lento's reflection rises to the underside of the ice, presses one hand to it, and lets go. It drifts off across the mere, slowly, toward the Glass.
  - **Lento's reflection** _(happy)_: (Faint, from under the ice, said once:) Thank you.
  - **Lento** _(sad)_: She only said it once. She's never done that.
  - **Lento** _(neutral)_: It's all right. It's all right. She'll come back. Slowly.
  - [quest step: duel]
  - [continue: duel]
- [else]
  - *The ice creaks. It is still holding on.*

**Scene `duel`** (event: `pf_quest_run(:AN_OCTAVE_STILL_WATER, :duel)`)

- **Lento** _(neutral)_: Hush is upset. Hush is upset. It thinks it did something wrong. Duel us? It needs to do something right.
- [trainer battle] OCTAVE_SINGER Lento (v50) on `:FROZEN_LAKE`
  - on won:
    - **Lento** _(happy)_: Slowly, slowly. You got there first anyway.
    - **Lento** _(neutral)_: I'm going to write to Vesper. I'm going to write to Vesper. She'll be cross I didn't write sooner. Once.
    - [the Octave remembers that you helped Lento: the gauntlet order]
    - [quest complete]
  - on lost:
    - **Lento** _(neutral)_: Again. Again. When the ice is kinder.

**Scene `after`** (event: `pf_quest_run(:AN_OCTAVE_STILL_WATER, :after)`)

- **Lento** _(happy)_: She comes back some evenings and stands beside me in the water. Then she goes. That's what reflections are for. For.

#### The Smile Behind the Glass (`AN_SMILE_BEHIND_GLASS`)

*Chapter 21 · Lector Saffi Ivarne, the Speculum, Lucent (map 346) · rank 2 · 3 points · unlock `badges >= 18`*

MIRROR-WRITING: Somebody's reflection in the Speculum is smiling with too many teeth.

**Quest log steps:** `ask`: A reflection in the Speculum smiles with too many teeth. Face it. · `return`: Tell Lector Saffi what was behind the glass.

**Reward:** MAWILITE; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:AN_SMILE_BEHIND_GLASS, :offer)`)

- **Lector Saffi Ivarne** _(neutral)_: In the third pane of the Speculum, every reflection smiles. Including the people who don't. Particularly them.
- **Lector Saffi Ivarne** _(deadpan)_: It's a Rite. You stand there until it stops. Most people leave. Will you stay?
- **CHOICE:** Face the third pane?
  - > I'll stay.
    - [quest accepted]
    - **Lector Saffi Ivarne** _(neutral)_: Don't smile back. It counts as an answer.
  - > No thank you.
    - **Lector Saffi Ivarne** _(neutral)_: Wise. Rare, but wise.

**Scene `pane`** (event: `pf_quest_run(:AN_SMILE_BEHIND_GLASS, :pane)`)

- *Your reflection smiles. Behind it, a second mouth opens, wider than the first, full of steel teeth.*
- *You don't smile back. You wait. After a long time, the second mouth closes, and something falls out of the glass onto the floor: a stone, pink and grey.*
- [quest step: return]

**Scene `return`** (event: `pf_quest_run(:AN_SMILE_BEHIND_GLASS, :return)`)

- **Lector Saffi Ivarne** _(happy)_: A Mawile's heart. It was hiding in the glass, eating everyone's smiles. Now it has nothing to hide behind.
- [quest complete]

#### Your Other Half (`AN_OTHER_HALF`)

*Chapter 14 · a Glassmere fisherwoman, Glassmere (map 753) · rank 1 · 3 points · unlock `badges >= 12`*

Her husband came back from the Mere reversed: left-handed, kinder, and worse at fishing. She'd like the old one back. Probably.

**Quest log steps:** `ask`: Find the original husband on the other side of the Mere. · `choose`: Two husbands. One house.

**Reward:** Indeedee Lv 70 (PSYCHICSURGE); +3 pts. **Touches:** Mirror gag payoff.

**Scene `offer`** (event: `pf_quest_run(:AN_OTHER_HALF, :offer)`)

- **Glassmere Fisherwoman** _(sad)_: My husband went fishing on Glassmere and walked back reversed: left-handed, folds the laundry, burns the chowder, and can't hook a Magikarp.
- **Glassmere Fisherwoman** _(neutral)_: Please cross the glassy shore and fetch the original one back so I can compare them side by side!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AN_OTHER_HALF, :resolve)`)

- [quest step: choose]
- *You cross the still surface of Glassmere and lead the soaked, grumpy right-handed original straight back to the cottage porch — face to face with his polite left-handed double.*
- **Original Husband** _(angry)_: Get out of my boots, you left-handed impostor!
- **Reversed Husband** _(sad)_: I washed the dishes and remembered your anniversary! I don't want to go back into the cold glass!
- **CHOICE:** **Glassmere Fisherwoman**: Two husbands, one cottage. Give me your honest advice — what should I do?
  - > Keep the original — and tell him to start helping with the laundry too.
    - **Original Husband** _(sad)_: ...Fine! I'll fold the linens!
    - *The reflection sighs politely, tips his cap, and steps back into the silver water.*
    - **Glassmere Fisherwoman** _(happy)_: Good compromise! Here — our Indeedee came back reversed too and likes travel better than nets. Take it with you!
    - [quest complete]
  - > Let the kind left-handed reflection stay, and teach him how to cast a line.
    - **Reversed Husband** _(happy)_: I'll practice every dawn, I swear!
    - *The grumpy original huffs, stomps back onto the mirror-lake where the fish bite twice as big, and waves once without looking back.*
    - **Glassmere Fisherwoman** _(happy)_: Everybody's happier! Take our reversed Indeedee for your travels!
    - [quest complete]
  - > Make them split shifts: original fishes dawn-to-noon, reflection cooks dinner! (Harmony+1)
    - **Original Husband** _(neutral)_: ...Wait. I never have to cook chowder again?
    - **Reversed Husband** _(happy)_: And I never have to untangle wet nets?! Deal!
    - [effects: RES+1]
    - **Glassmere Fisherwoman** _(happy)_: Genius! And our reversed Indeedee wants to travel with someone that clever!
    - [quest complete]
  - > I'll stay out of cottage politics for now.
    - **Glassmere Fisherwoman** _(sad)_: Don't leave me with two of them arguing over one kettle!

**Scene `after`** (event: `pf_quest_run(:AN_OTHER_HALF, :after)`)

- **Glassmere Fisherwoman** _(happy)_: Best household arrangement on all of Glassmere — and the chowder's never burned since!

#### Better Marks (`AN_STUDENT`)

*Chapter 13 · a Lucent student, the Athenaeum, Lucent (map 344) · rank 2 · 3 points · unlock `badges >= 11`*

Her reflection has been attending lectures for her. It gets better marks. She is furious and wants to sit the final herself.

**Quest log steps:** `ask`: Distract the reflection on exam morning. · `exam`: Help her pass without it.

**Reward:** TWISTEDSPOON; +3 pts. **Touches:** 15_COMEDY Antumbra bit.

**Scene `offer`** (event: `pf_quest_run(:AN_STUDENT, :offer)`)

- **Lucent Student** _(angry)_: My own reflection walked out of the Athenaeum hall mirror three weeks ago and started sitting my seminars! Worse — it scored a ninety-eight on the midterm!
- **Lucent Student** _(angry)_: The final exam starts in ten minutes and it's trying to take my desk! Keep it busy in a mirror-duel so I can sit MY OWN exam!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AN_STUDENT, :resolve)`)

- **CHOICE:** **Lucent Student**: There it is in the courtyard polishing its quill! Challenge the smug reflection?
  - > Challenge the Reflection in battle!
    - [quest step: exam]
    - [trainer battle] REFLECTION ??? (v0) on `:MINDSCAPE`
      - on won:
        - *Outmanoeuvred, the reflection snaps its notebook shut in a huff and slips straight back into the library windowpane!*
        - **Lucent Student** _(happy)_: I DID IT! Passed with a seventy-six — twenty-two points lower than my reflection got, and I've NEVER been prouder of a grade in my life!
        - **Lucent Student** _(happy)_: Take this Twisted Spoon — you saved my degree AND my dignity!
        - [quest complete]
      - on lost:
        - **Lucent Student** _(panic)_: That mirror cheats — it copies your exact team! Switch up your lead and keep it busy!
  - > Give me a moment to adjust my lineup.
    - **Lucent Student** _(angry)_: Hurry — it's already outlining essay question three!

**Scene `after`** (event: `pf_quest_run(:AN_STUDENT, :after)`)

- **Lucent Student** _(happy)_: A seventy-six earned with my own ink! I even hung a curtain over my study mirror.

#### Nine Hundred and Ninety-Nine (`AN_GIMMIGHOUL_COINS`)

*Chapter 15 · a lantern-priest, Gravenmoor (map 380) · rank 2 · 3 points · unlock `badges >= 13`*

Gimmighoul coins keep turning up in the Gravenmoor collection plates. The priests want to know where they're coming from.

**Quest log steps:** `ask`: Follow the nine-coin tithe trail behind the Gravenmoor lantern-shrine. · `chest`: Investigate the brass reliquary chest humming behind the bell-crypt.

**Reward:** RELICGOLD, GIMMIGHOULCOIN x9; +3 pts. **Touches:** POKEMON_AVAILABILITY §3 Gimmighoul hunt.

**Scene `offer`** (event: `pf_quest_run(:AN_GIMMIGHOUL_COINS, :offer)`)

- **Synod Lantern-Priest** _(neutral)_: Every evening since the choir bells stilled, someone has been dropping tidy stacks of nine old gold coins into our collection plates.
- **Synod Lantern-Priest** _(sad)_: Not Crownhaven mint. Older — little tarnished discs that ring like cricket-wings when you tap them together.
- **Synod Lantern-Priest** _(neutral)_: Nobody in Gravenmoor has coin to spare, and the ledger has to name every donor. Would you trace the trail behind the shrine?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AN_GIMMIGHOUL_COINS, :resolve)`)

- **CHOICE:** **Synod Lantern-Priest**: A thin line of gleaming Gimmighoul Coins leads past the lantern-posts toward the old bell-crypt.
  - > Follow the coin trail to the reliquary alcove.
    - [quest step: chest]
    - [se]
    - *One coin on the mossy plinth. Three more stacked neat as altar candles on the crypt step. Five arranged in a semicircle before a weathered ironbound chest.*
    - [script]
    - *The lid clicks open an inch — two bright antennae peek over a mound of old gold, carefully counting nine coins onto the flagstones.*
    - **CHOICE:** A Chest Form Gimmighoul has been tithing to Gravenmoor's lantern-shrine!
      - > Challenge the tithing Gimmighoul!
        - [battle] Gimmighoul Lv 64 (RATTLED)
          - on caught:
            - **Synod Lantern-Priest** _(shocked)_: A Gimmighoul — tithing nine coins a dusk to keep our oil lamps burning?!
            - **Synod Lantern-Priest** _(happy)_: Then it's travelled with someone who'll honour its ledger. Take this Relic Gold from the Synod vault — and nine of its coins for the road.
            - [quest complete]
          - on won:
            - *The chest snaps shut with an offended rattle, slides one final stack of nine coins across the stones, and hops politely into the shadow of the belfry.*
            - **Synod Lantern-Priest** _(happy)_: So our mystery benefactor has six legs and an accountant's conscience. We'll leave the crypt door propped an inch for it.
            - **Synod Lantern-Priest** _(happy)_: Take this Relic Gold and nine of the shrine's coins with our thanks.
            - [quest complete]
          - on lost:
            - **Synod Lantern-Priest** _(sad)_: Oh dear — it guarded that chest like a bishop guards his seals! Catch your breath and try again whenever you're ready.
          - on fled:
            - *You step back softly and leave the little treasurer to its counting.*
      - > Bow and leave a single coin of your own in peace.
        - [se]
        - *The Gimmighoul freezes, tilts its lid in solemn appraisal, and nudges a gleaming Relic Gold across the threshold in return before retreating into the crypt.*
        - **Synod Lantern-Priest** _(happy)_: Well! I'll enter 'Anonymous — Chest Form' in the parish ledger. Take the Relic Gold it gave you — and nine coins for your pouch.
        - [effects: RES+1]
        - [quest complete]
  - > I'll check the trail later.
    - **Synod Lantern-Priest** _(neutral)_: The trail shines brightest right beside the shrine steps whenever you're ready.

**Scene `after`** (event: `pf_quest_run(:AN_GIMMIGHOUL_COINS, :after)`)

- **Synod Lantern-Priest** _(happy)_: Nine coins every evening, logged neatly under 'Brother Chest'. Best parishioner Gravenmoor's had in forty years.

#### The Echo That Answers First (`AN_ECHO_HALL`)

*Chapter 13 · Lector Saffi Ivarne, the Speculum, Lucent (map 346) · rank 3 · 4 points · unlock `badges >= 12`*

An echo in the Speculum answers questions before they're asked. The Lectors would like to ask it one.

**Quest log steps:** `ask`: Work out which question the echo is already answering. · `ask_it`: Ask it.

**Reward:** TM48; +4 pts. **Touches:** Mindscape lore; Ilsa foreshadowing.

**Scene `offer`** (event: `pf_quest_run(:AN_ECHO_HALL, :offer)`)

- **Lector Saffi Ivarne** _(neutral)_: Glass in the Speculum is supposed to repeat what you say two seconds late.
- **Lector Saffi Ivarne** _(neutral)_: Since Tuesday, the north mirror has been answering before anyone opens their mouth.
- **Lector Saffi Ivarne** _(neutral)_: Step up to the pane, listen to the answer first, and work out which question it's replying to.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AN_ECHO_HALL, :resolve)`)

- [quest step: ask_it]
- **The Answering Echo** _(neutral)_: '...Because she kept her father's earmuffs, even after she stopped speaking his name.'
- **CHOICE:** **Lector Saffi Ivarne**: Which question is it answering?
  - > "Why does Ilsa hate loud rooms?"
    - **Lector Saffi Ivarne** _(neutral)_: Close. Ask about what she kept, not what she hates. From the first answer, please.
    - [end scene]
  - > "Why won't Ilsa throw away her brass-rimmed earmuffs?"
    - [se]
    - **Lector Saffi Ivarne** _(happy)_: It chimed! That's one.
  - > "Why does Ilsa read standing up?"
    - **Lector Saffi Ivarne** _(sad)_: The glass frosted over. Wrong question. From the first answer, please.
    - [end scene]
  - > Step away from the pane for now.
    - **Lector Saffi Ivarne** _(neutral)_: It'll keep answering ahead of us whenever you come back.
    - [end scene]
- **The Answering Echo** _(neutral)_: '...Not because they'd forgotten. Because giving it back would have meant saying it was never theirs.'
- **CHOICE:** **Lector Saffi Ivarne**: And that one?
  - > "Why didn't the old rulers return the Jewel?"
    - [se]
    - **Lector Saffi Ivarne** _(happy)_: Two. The glass is warming.
  - > "Why was the Jewel lent to them at all?"
    - **Lector Saffi Ivarne** _(neutral)_: Right Jewel, wrong end of the story. From the first answer, please.
    - [end scene]
  - > "Why does Sigrun fight with her father?"
    - **Lector Saffi Ivarne** _(sad)_: Dim. Wrong family. From the first answer, please.
    - [end scene]
  - > Step away from the pane for now.
    - **Lector Saffi Ivarne** _(neutral)_: It'll keep answering ahead of us whenever you come back.
    - [end scene]
- **The Answering Echo** _(neutral)_: '...Because a mirror only remembers the weight of the hand that held it, never the face that looked in.'
- **CHOICE:** **Lector Saffi Ivarne**: Last one.
  - > "Why doesn't the Speculum show my reflection?"
    - [se]
    - [stage] The mirror flashes warm silver, and for one heartbeat shows a quiet silhouette with one hand held out, empty.
    - **Lector Saffi Ivarne** _(shocked)_: Did you see that? Somebody holding their hand out. Not you. Not me.
    - **Lector Saffi Ivarne** _(neutral)_: ...And it's stopped answering early. Just plain glass again.
    - **Lector Saffi Ivarne** _(sad)_: Whatever was leaning on the other side of the pane, I think it only wanted to know someone was listening.
    - **Lector Saffi Ivarne** _(happy)_: Take this TM. And if you see Provost Ilsa on the Athenaeum steps, maybe don't tell her the mirrors talk.
    - [quest complete]
  - > "Why is the glass cracked?"
    - **Lector Saffi Ivarne** _(sad)_: Dim again. From the first answer, please.
    - [end scene]
  - > Step away from the pane for now.
    - **Lector Saffi Ivarne** _(neutral)_: It'll keep answering ahead of us whenever you come back.
    - [end scene]

**Scene `after`** (event: `pf_quest_run(:AN_ECHO_HALL, :after)`)

- **Lector Saffi Ivarne** _(happy)_: The Speculum only echoes AFTER we speak now. Much easier on the students' nerves.

#### Shadows Fall Upward (`AN_SHADOWS_UP`)

*Chapter 13 · a Vigil medium, the Obsidian Barrows (map 760) · rank 3 · 4 points · unlock `badges >= 12`*

In the Barrows, shadows fall upward. Somebody's shadow has fallen all the way up and got stuck on the inverted desert in the sky.

**Quest log steps:** `ask`: Get the shadow down. · `return`: Reunite it with its owner.

**Reward:** ELEMENTALSEED x2; +4 pts. **Touches:** Antumbra / Ossaria borderland I.

**Scene `offer`** (event: `pf_quest_run(:AN_SHADOWS_UP, :offer)`)

- **Vigil Medium** _(sad)_: Out in the Obsidian Barrows, Inverse physics make shadows fall UPWARD. Yesterday a pilgrim tripped, and his shadow fell straight onto the inverted sky-desert overhead!
- **Vigil Medium** _(neutral)_: He's shivering shadowless by the lantern cairn. Help me angle the three brass ground-lamps to cast his shadow back down onto solid sand!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AN_SHADOWS_UP, :resolve)`)

- **CHOICE:** **Vigil Medium**: On an Inverse field, a lamp shining UP pulls shadows DOWN, and an overhead prism bends the beam. How do we angle the three brass lamps?
  - > Set Lamp 1 under the sky-mirage pointing straight up, bounce off the West Mirror, and ground Lamp 3 at the pilgrim's boots!
    - [quest step: return]
    - [se]
    - *A crisp ribbon of silver light threads from ground to sky-dune and back down — the stray shadow detaches from the clouds, tumbles gracefully downward, and clicks right onto the pilgrim's heels!*
    - **Vigil Medium** _(happy)_: Warmth is already back in his cheeks! Thank you — take these two Elemental Seeds for mastering Inverse light.
    - [quest complete]
  - > Point all three lamps downward at the sand.
    - **Vigil Medium** _(sad)_: That pushed his shadow even HIGHER up the sky-dune! Think Inverse — aim UP to pull the shadow DOWN!
  - > Let me study the mirrors first.
    - **Vigil Medium** _(neutral)_: The pilgrim's drinking hot broth by the cairn till we're ready.

**Scene `after`** (event: `pf_quest_run(:AN_SHADOWS_UP, :after)`)

- **Vigil Medium** _(happy)_: We pegged every pilgrim's shadow-cord down with brass clips after that.

#### Behind the Glass (`AN_BEHIND_THE_GLASS`)

*Chapter 15 · Archseer Dask's reflection, the Palace of Glass, Lucent (map 347) · rank 5 · 5 points · unlock `badges >= 14`*

Antumbra's last rite: spend one night as your own reflection.

**Quest log steps:** `ask`: Step through the Archseer's mirror. · `night`: Live one night on the wrong side of the glass.

**Reward:** ABILITYPATCH; +5 pts. **Touches:** Mirror gag payoff; Ruin Route seed.

**Scene `offer`** (event: `pf_quest_run(:AN_BEHIND_THE_GLASS, :offer)`)

- **Archseer Dask's Reflection** _(neutral)_: Antumbra's final Trial asks no battle and no toll. Step through the Archseer's mirror and spend one quiet night standing on the wrong side of the glass.
- **Archseer Dask's Reflection** _(neutral)_: Look back at the person who walked across Velmora in your boots — and hear what your own reflection has been dying to tell you.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AN_BEHIND_THE_GLASS, :resolve)`)

- **CHOICE:** **Archseer Dask's Reflection**: The tall silver pane ripples like cold mercury. Step behind the glass?
  - > Step through the Archseer's mirror.
    - [quest step: night]
    - [se]
    - *Everything turns left-handed. Cool silver light hums around you as your own double leans casually against the other side of the glass, watching you.*
    - **Your Reflection** _(neutral)_: Finally my turn to talk. Fourteen badges, one damp ferry, half a continent shouting at you, and you still check every bin for spare berries.
    - **Your Reflection** _(sad)_: Tell me honestly, while nobody else can hear through the glass: when we reach Crownhaven, are we doing this for Velmora... or because we're scared of what happens if we stop?
    - **CHOICE:** Answer your own reflection.
      - > "Both. Being scared doesn't mean we let them break the world."
        - **Your Reflection** _(happy)_: ...Heh. Fair answer. Good to know the person on the sunny side isn't lying to themselves.
        - [effects: RES+1]
      - > "Because somebody has to hold the lamp steady when everyone else drops it."
        - **Your Reflection** _(neutral)_: Heavy job for one pair of shoulders. Good thing your team carries half of it.
      - > "Because I want to see what's on the other side of the last door."
        - **Your Reflection** _(happy)_: Ha! Spoken like someone who's never left a single closed door unchecked.
    - *Dawn turns the silver pane warm gold. Your reflection presses its right palm to your left, and you step cleanly back into the Palace of Glass.*
    - **Archseer Dask's Reflection** _(happy)_: Most travellers flinch from their own eyes before midnight. You stayed until morning. Take this Ability Patch, Witness of Antumbra.
    - [quest complete]
  - > Not tonight.
    - **Archseer Dask's Reflection** _(neutral)_: The glass stays open whenever you are ready to meet yourself.

**Scene `after`** (event: `pf_quest_run(:AN_BEHIND_THE_GLASS, :after)`)

- **Archseer Dask's Reflection** _(happy)_: Watch your mirrors carefully from now on — your reflection occasionally winks first.

#### Dreamwalker (`AN_SHIV`)

*Chapter 18 · Lector Saffi Ivarne, the dusk-chapels of Gloaming (map 440) · rank 4 · 3 points · unlock `badges >= 17`*

A stranger has been walking through other people's dreams in Gloaming and leaving them better rested. The Lectors want a word.

**Quest log steps:** `ask`: Find the dreamwalker in the dusk-chapels. · `fight`: Fight her inside the dream.

**Reward:** MAGICALSEED; +3 pts. **Touches:** CAMEOS.md #7 'Dreamwalker' (FESTIVAL_SHIV).

**Scene `offer`** (event: `pf_quest_run(:AN_SHIV, :offer)`)

- **Lector Saffi Ivarne** _(neutral)_: An unscheduled stranger named Shiv has been stepping cleanly through Gloaming's nightmares — and leaving every sleeper calmer than she found them.
- **Lector Saffi Ivarne** _(neutral)_: She's resting inside the western dusk-chapel right now, inviting anyone bold enough to meet her inside a shared dream-bout. Step in?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:AN_SHIV, :resolve)`)

- **CHOICE:** **Lector Saffi Ivarne**: Enter the lavender dream-mist and face Shiv on the Mindscape?
  - > Step into Shiv's dream-bout!
    - [quest step: fight]
    - **Shiv** _(neutral)_: Heh — another insomnia case wandering into my quiet corner? Come on then. Show me what keeps you awake.
    - [trainer battle] FESTIVAL_SHIV Shiv (v1) on `:MINDSCAPE`
      - on won:
        - **Shiv** _(happy)_: Whoa — sharp read! Whatever nightmare Crownhaven's cooking up, you're gonna sleep right through its worst tricks.
        - **Lector Saffi Ivarne** _(happy)_: She vanished on the next chime, leaving this Magical Seed on the pew for you. Well fought!
        - [quest complete]
      - on lost:
        - **Shiv** _(neutral)_: Dream-logic trips everybody first time. Shake the fog off and jump back in anytime.
  - > Not right now.
    - **Lector Saffi Ivarne** _(neutral)_: The dusk-chapel mist will wait for you.

**Scene `after`** (event: `pf_quest_run(:AN_SHIV, :after)`)

- **Lector Saffi Ivarne** _(happy)_: Gloaming's nightmares have been quieter ever since your bout in the mist.

#### It Keeps the Rain In (`AN_UMBRELLA`)

*Chapter 13 · a man with an umbrella, the Antumbra Threshold (map 743) · rank 1 · 2 points · unlock `badges >= 12`*

His umbrella keeps the rain in. He'd like it to keep the rain out. He's tried holding it the other way up. That keeps the rain up.

**Quest log steps:** `fix`: Work out how to fix an umbrella on the Antumbra Threshold.

**Reward:** Hatenna Lv 54 (MAGICBOUNCE); +2 pts. **Touches:** 15_COMEDY Antumbra bit.

**Scene `offer`** (event: `pf_quest_run(:AN_UMBRELLA, :offer)`)

- **Man with Umbrella** _(neutral)_: My umbrella keeps the rain IN.
- **Man with Umbrella** _(sad)_: I tried holding it the other way up. That kept the rain UP.
- **Man with Umbrella** _(neutral)_: You've the look of someone who has walked through a few backwards places. Any ideas?
- [quest accepted]
- [continue: fix]

**Scene `fix`** (event: `pf_quest_run(:AN_UMBRELLA, :fix)`)

- **CHOICE:** **Man with Umbrella**: How do you fix an umbrella on the Antumbra Threshold?
  - > Open it indoors.
    - **Man with Umbrella** _(neutral)_: Indoors? There's no indoors. We're standing in the...
    - **Man with Umbrella** _(shocked, bubble)_: ...Oh. Out here IS indoors. Hold this.
    - [stage] He steps under the pavilion eaves and opens the umbrella. The little raincloud inside it blinks out.
    - [se]
    - [pause]
    - [stage] A Hatenna is standing by the pavilion post, brim down (743's 'Umbrella Hatenna' shows on this flag).
    - [script]
    - [pause]
    - **Man with Umbrella** _(shocked)_: THAT was the weather? It's been sat in my ribs since the Threshold started echoing!
    - **Man with Umbrella** _(happy)_: It doesn't like noise. I am mostly noise. It had better go with you.
    - [script]
    - [quest complete]
    - **Man with Umbrella** _(happy)_: Dry as a bone. Closed in the rain, open indoors. This place makes sense once you stop trying.
  - > Turn it inside out.
    - [se]
    - **Man with Umbrella** _(shocked)_: Now it's raining SIDEWAYS!
    - **Man with Umbrella** _(neutral)_: Think backwards. Everything here is the wrong way round. Even the doors.
  - > Close it.
    - **Man with Umbrella** _(sad)_: Then where does the rain go? Into ME, that's where. I've tried.
  - > I'll think about it.
    - **Man with Umbrella** _(neutral)_: Think about it backwards. That's how thinking works here.

**Scene `after`** (event: `pf_quest_run(:AN_UMBRELLA, :after)`)

- **Man with Umbrella** _(happy)_: Dry as a bone, now I keep it closed in the rain and open indoors!
- [if `event_mon(:AN_HATENNA) == :gifted`]
  - **Man with Umbrella** _(neutral)_: How's my weather getting on? Keep your voice down around it.

#### Ruin Contract: Silence the Outer Chapels (`RUIN_CT_DEAD_BELLS`)

*Chapter 15 · Veil Whisperer, Gravenmoor Nave Steps (Altered Act IV) (map 380) · rank 1 · 4 points · unlock `ruin_act4`*

Silence the outer Synod bell-wardens so Gravenmoor's Dead Phase spills across the valley.

**Quest log steps:** `accept`: Accept the Bell-Silencing contract in Gravenmoor. · `silence`: Defeat the outer Synod Cantor patrol and crack the chapel clapper.

**Reward:** $16000, WEAKNESSPOLICY, DUSKSTONE; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:RUIN_CT_DEAD_BELLS, :offer)`)

- *Whisperer: Ysolde's cantors still ring the outer chapels at dusk. Break their rhythm and the Veil splits.*
- [quest accepted]
- [quest step: silence]

**Scene `resolve`** (event: `pf_quest_run(:RUIN_CT_DEAD_BELLS, :resolve)`)

- [battle]
- *The bronze clapper snaps cleanly. A violet shiver rolls across Gravenmoor's gravestones.*
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:RUIN_CT_DEAD_BELLS, :after)`)

- *Whisperer: Not a single bell answered the dusk wind. The Dead Phase is ours now.*

#### A Book for the Tribunal (`ER_C12_1`)

*Chapter 12 · Athenaeum Librarian, Lucent - Athenaeum Quarter (map 340) · rank 1 · 1 points · unlock `badges >= 11`*

Take the librarian's law book to the Tribunal clerk.

**Quest log steps:** `ask`: Take the librarian's law book to the Tribunal clerk. · `report`: Tell Athenaeum Librarian it was delivered.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_1, :offer)`)

- **Athenaeum Librarian** _(neutral)_: Tribunal Ward clerks need Volume Three of Velmoran Precedents before dawn's docket, and my gout won't climb those steps.
- **Athenaeum Librarian** _(neutral)_: Could you carry this bound statute tome over to the Tribunal Archivist in Lucent's Tribunal Ward?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Athenaeum Librarian** _(neutral)_: Mind the vellum corners! Hand it straight to the Tribunal Archivist in Lucent's Tribunal Ward.
  - > Not now.
    - **Athenaeum Librarian** _(neutral)_: Then tomorrow's magistrates shall have to argue from memory—heaven help the defendants.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_1, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Athenaeum Librarian** _(neutral)_: Safe in the Tribunal vault? Precision deserves silver—accept your courier stipend!
  - [quest complete]
- [else]
  - **Athenaeum Librarian** _(neutral)_: Still carrying that statute volume? Take it across Lucent to the Tribunal Archivist in Tribunal Ward.

**Scene `after`** (event: `pf_quest_run(:ER_C12_1, :after)`)

- **Athenaeum Librarian** _(neutral)_: The morning hearing settled in twenty minutes flat thanks to page forty-two.

**Scene `handoff`** (event: `pf_quest_run(:ER_C12_1, :handoff)`)

- **Tribunal Archivist** _(neutral)_: Volume Three of Precedents—not even a dog-eared folio! Tell the librarian the docket's saved!
- [quest step: report]

#### The Lost Lens (`ER_C12_2`)

*Chapter 12 · Mirror City Glazier, The Speculum - Mirror City (map 346) · rank 1 · 1 points · unlock `badges >= 11`*

Find the glazier's lens in the Athenaeum Quarter.

**Quest log steps:** `ask`: Find the glazier's lens in the Athenaeum Quarter. · `report`: Bring it back to Mirror City Glazier.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_2, :offer)`)

- **Mirror City Glazier** _(neutral)_: Stopped by Lucent's Athenaeum Quarter to compare silvering formulas and walked out leaving my hand-ground crystal polishing lens on a bench.
- **Mirror City Glazier** _(neutral)_: Without that lens every Mirror City pane turns warped. Could you look around the Athenaeum Quarter for it?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Mirror City Glazier** _(neutral)_: Splendid—search Lucent's Athenaeum Quarter; it catches candlelight like clear water.
  - > Not now.
    - **Mirror City Glazier** _(neutral)_: Back to squinting at warped silver panes till you pass by again.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_2, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Mirror City Glazier** _(neutral)_: Not a scratch across the bevel! Mirror City will gleam sharp as truth again—take your fee!
  - [quest complete]
- [else]
  - **Mirror City Glazier** _(neutral)_: No crystal lens yet? Check the stone ledges and alcoves in Lucent's Athenaeum Quarter.

**Scene `after`** (event: `pf_quest_run(:ER_C12_2, :after)`)

- **Mirror City Glazier** _(neutral)_: Finished a six-foot hall glass yesterday with zero ripple. Best reflection I've ever silvered.

**Scene `found`** (event: `pf_quest_run(:ER_C12_2, :found)`)

- *Resting on a quiet stone sill gleams a hand-ground optical lens, throwing a crisp silver arc across the dust.*
- [quest step: report]

#### Dark Courtroom (`ER_C12_3`)

*Chapter 12 · Tribunal Lamplighter, Lucent - Tribunal Ward (map 343) · rank 1 · 1 points · unlock `badges >= 11`*

Show the lamplighter an Electric-type Pokémon.

**Quest log steps:** `ask`: Show the lamplighter an Electric-type Pokémon.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_3, :offer)`)

- **Tribunal Lamplighter** _(neutral)_: The arc-lamps over Lucent's Tribunal floor keep dimming mid-verdict, and angry magistrates in pitch-dark wigs are nobody's idea of fun.
- **Tribunal Lamplighter** _(neutral)_: An Electric-type Pokémon could sense the shorted conduit through the marble. Have you got one?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Tribunal Lamplighter** _(neutral)_: Thank the grid! Bring any Electric-type here before the afternoon docket convenes.
  - > Not now.
    - **Tribunal Lamplighter** _(neutral)_: Guess I'm handing out beeswax tapers to twelve furious judges, then.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_3, :turnin)`)

- [if `party_has_type(:ELECTRIC)`]
  - **Tribunal Lamplighter** _(neutral)_: Aha—hairline crack behind the third pillar! Arc-lamps blazed straight back on—here's your pay!
  - [quest complete]
- [else]
  - **Tribunal Lamplighter** _(neutral)_: No Electric-type in your team yet? Bring one by so we can trace this dead wire!

**Scene `after`** (event: `pf_quest_run(:ER_C12_3, :after)`)

- **Tribunal Lamplighter** _(neutral)_: The courtroom glows bright as noon now, and the judges haven't fined a clerk for squinting all week.

#### A Dancing Partner (`ER_C12_5`)

*Chapter 12 · Gate of Veils Dancer, Palace of Glass - Gate of Veils (map 347) · rank 1 · 1 points · unlock `badges >= 11`*

Show the dancer an Oricorio.

**Quest log steps:** `ask`: Show the dancer an Oricorio.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_5, :offer)`)

- **Gate of Veils Dancer** _(neutral)_: They say Oricorio shifts its entire choreography depending on which blossom nectar it sips—my Gate of Veils recital needs that exact spark!
- **Gate of Veils Dancer** _(neutral)_: Could you show me an Oricorio so I can watch its footwork?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gate of Veils Dancer** _(neutral)_: Oh, thrilling! Bring an Oricorio right here—I'll clear the flagstones for a spin!
  - > Not now.
    - **Gate of Veils Dancer** _(neutral)_: My slippers can wait for the right rhythm. Return whenever you've found one!

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_5, :turnin)`)

- [if `party_has(:ORICORIO)`]
  - **Gate of Veils Dancer** _(neutral)_: That flick of the wrist—that crisp turn on the half-beat! You just saved my whole recital! Take this!
  - [quest complete]
- [else]
  - **Gate of Veils Dancer** _(neutral)_: No Oricorio yet? Keep an eye on flower-lined verges—they follow sweet nectar wherever it blooms.

**Scene `after`** (event: `pf_quest_run(:ER_C12_5, :after)`)

- **Gate of Veils Dancer** _(neutral)_: Debuted my Oricorio cadence beneath the Veil lanterns last night. Even the guards clapped!

#### The Lost Gavel (`ER_C12_12`)

*Chapter 12 · Tribunal Bailiff, Lucent - Tribunal Ward (map 343) · rank 1 · 1 points · unlock `badges >= 11`*

Find the bailiff's gavel in Stormwatch Spire.

**Quest log steps:** `ask`: Find the bailiff's gavel in Stormwatch Spire. · `report`: Bring it back to Tribunal Bailiff.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_12, :offer)`)

- **Tribunal Bailiff** _(neutral)_: A bold thief lifted the Chief Judge's carved gavel off the Lucent bench and dropped it fleeing up Stormwatch Spire 2F!
- **Tribunal Bailiff** _(neutral)_: Court can't adjourn properly with a candlestick. Could you check Stormwatch Spire 2F for that gavel?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Tribunal Bailiff** _(neutral)_: Justice salutes you! Search Stormwatch Spire 2F—heavy walnut head carved with twin scales.
  - > Not now.
    - **Tribunal Bailiff** _(neutral)_: Then His Honour keeps banging a brass inkwell till someone climbs that spire.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_12, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Tribunal Bailiff** _(neutral)_: The Chief's gavel—not even scorched by spire lightning! Accept the Tribunal's purse with thanks!
  - [quest complete]
- [else]
  - **Tribunal Bailiff** _(neutral)_: No carved gavel yet? Search the second floor of Stormwatch Spire—2F.

**Scene `after`** (event: `pf_quest_run(:ER_C12_12, :after)`)

- **Tribunal Bailiff** _(neutral)_: His Honour slammed it down so joyfully on the first ruling he split the sound-block clean in half.

**Scene `found`** (event: `pf_quest_run(:ER_C12_12, :found)`)

- *Lying beside a scorched pillar on the spire's second floor is a heavy walnut gavel etched with judicial scales.*
- [quest step: report]

#### A Dragon to Sculpt (`ER_C12_13`)

*Chapter 12 · Mirror City Sculptor, The Speculum - Mirror City (map 346) · rank 1 · 1 points · unlock `badges >= 11`*

Show the sculptor a Dragon-type Pokémon.

**Quest log steps:** `ask`: Show the sculptor a Dragon-type Pokémon.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_13, :offer)`)

- **Mirror City Sculptor** _(neutral)_: I'm carving a guardian for Mirror City's fountain, and every wing looks stiff because I've never studied a live Dragon-type!
- **Mirror City Sculptor** _(neutral)_: Have you a Dragon-type Pokémon who'd pose two minutes for my chisel?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Mirror City Sculptor** _(neutral)_: Ah, inspiration! Bring any Dragon-type back to Mirror City whenever you're ready.
  - > Not now.
    - **Mirror City Sculptor** _(neutral)_: My marble block won't wander off—return when you've a muse in tow!

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_13, :turnin)`)

- [if `party_has_type(:DRAGON)`]
  - **Mirror City Sculptor** _(neutral)_: The arch of that neck—the proud weight in the shoulders! Now the marble breathes! Take this!
  - [quest complete]
- [else]
  - **Mirror City Sculptor** _(neutral)_: No Dragon-type travelling with you yet? Bring one by so my fountain stops looking like a stone lizard!

**Scene `after`** (event: `pf_quest_run(:ER_C12_13, :after)`)

- **Mirror City Sculptor** _(neutral)_: Unveiled the Mirror City fountain yesterday. Water gleams off those carved scales like liquid silver!

#### A Scroll for the Gate (`ER_C12_16`)

*Chapter 12 · Athenaeum Scribe, Lucent - Athenaeum Quarter (map 340) · rank 1 · 1 points · unlock `badges >= 11`*

Take the scribe's scroll to the Gate of Veils.

**Quest log steps:** `ask`: Take the scribe's scroll to the Gate of Veils. · `report`: Tell Athenaeum Scribe it was delivered.

**Reward:** $1950, EXPCANDYL x3; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C12_16, :offer)`)

- **Athenaeum Scribe** _(neutral)_: Finished copying the twilight passage charter for the pilgrim convoy, and the Gate of Veils won't lift its silver chain without my wet seal.
- **Athenaeum Scribe** _(neutral)_: Could you carry this charter scroll to the Veil Gatekeeper at the Palace of Glass's Gate of Veils?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Athenaeum Scribe** _(neutral)_: Swift feet! Deliver it straight to the Veil Gatekeeper at the Palace of Glass's Gate of Veils.
  - > Not now.
    - **Athenaeum Scribe** _(neutral)_: Then the pilgrims will have to share stories by the outer lanterns a while longer.

**Scene `turnin`** (event: `pf_quest_run(:ER_C12_16, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Athenaeum Scribe** _(neutral)_: Chains lifted before midnight? You've spared twenty weary travellers a chilly wait—here!
  - [quest complete]
- [else]
  - **Athenaeum Scribe** _(neutral)_: Still holding that passage scroll? Take it to the Veil Gatekeeper at the Gate of Veils.

**Scene `after`** (event: `pf_quest_run(:ER_C12_16, :after)`)

- **Athenaeum Scribe** _(neutral)_: The pilgrim choir sent back a pressed glass-flower in thanks. Best ink I've spent all month.

**Scene `handoff`** (event: `pf_quest_run(:ER_C12_16, :handoff)`)

- **Veil Gatekeeper** _(neutral)_: Athenaeum charter, ribbon unbroken! Lifting the Veil chains right now—tell the scribe well done!
- [quest step: report]

#### Stung Diggers (`ER_C14_2`)

*Chapter 14 · Gravenmoor Gravedigger, Gravenmoor (map 380) · rank 1 · 1 points · unlock `badges >= 13`*

Bring the gravedigger 4 Paralyze Heals.

**Quest log steps:** `ask`: Bring the gravedigger 4 Paralyze Heals.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_2, :offer)`)

- **Gravenmoor Gravedigger** _(neutral)_: Static-sparking wild Pokémon keep skimming over Gravenmoor's headstones and zapping my sexton crew stiff right in the middle of a trench!
- **Gravenmoor Gravedigger** _(neutral)_: Could you fetch me 4 Paralyze Heals before our spades fall behind schedule?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gravenmoor Gravedigger** _(neutral)_: Much obliged—four Paralyze Heals, right back here by the yew fence.
  - > Not now.
    - **Gravenmoor Gravedigger** _(neutral)_: Nothing stranger than four gravediggers frozen upright like statues, I suppose.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_2, :turnin)`)

- [if `item_qty(:PARALYZEHEAL) >= 4`]
  - [hand over PARALYZEHEAL]
  - **Gravenmoor Gravedigger** _(neutral)_: Four Paralyze Heals—got my lads' knuckles moving again in ten seconds flat! Here's your pay!
  - [quest complete]
- [else]
  - **Gravenmoor Gravedigger** _(neutral)_: Still looking for those 4 Paralyze Heals? Any Poké Mart keeps 'em stocked near the counter.

**Scene `after`** (event: `pf_quest_run(:ER_C14_2, :after)`)

- **Gravenmoor Gravedigger** _(neutral)_: Wrapped all our spade handles in dry hemp cord too. Not a single frozen digger since!

#### Lilies for the Camp (`ER_C14_4`)

*Chapter 14 · Gravenmoor Undertaker, Gravenmoor (map 380) · rank 1 · 1 points · unlock `badges >= 13`*

Take the undertaker's lilies to the Bone-Carters' Camp.

**Quest log steps:** `ask`: Take the undertaker's lilies to the Bone-Carters' Camp. · `report`: Tell Gravenmoor Undertaker it was delivered.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_4, :offer)`)

- **Gravenmoor Undertaker** _(neutral)_: The Bone-Carters lost one of their eldest wagon-masters this morning, and Gravenmoor's white vigil-lilies are the only blooms fit to honour him.
- **Gravenmoor Undertaker** _(neutral)_: Could you carry this wrapped lily sheaf out to the Camp Elder at the Bone-Carters' Camp?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gravenmoor Undertaker** _(neutral)_: Handle the stems gently—bring them straight to the Camp Elder at the Bone-Carters' Camp.
  - > Not now.
    - **Gravenmoor Undertaker** _(neutral)_: I'll keep their stalks in cool rain-water until another quiet hand passes.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_4, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Gravenmoor Undertaker** _(neutral)_: Placed before the pyre in time? Quiet deeds carry the heaviest weight—accept this purse.
  - [quest complete]
- [else]
  - **Gravenmoor Undertaker** _(neutral)_: Still carrying those white lilies? The Camp Elder is waiting out at the Bone-Carters' Camp.

**Scene `after`** (event: `pf_quest_run(:ER_C14_4, :after)`)

- **Gravenmoor Undertaker** _(neutral)_: Heard their burial horn echo softly across the moor at dusk. Good to know the lilies reached him.

**Scene `handoff`** (event: `pf_quest_run(:ER_C14_4, :handoff)`)

- **Camp Elder** _(neutral)_: White Gravenmoor lilies... still cool with dew. Tell the undertaker our fire honours his craft tonight.
- [quest step: report]

#### The Lost Ring (`ER_C14_5`)

*Chapter 14 · Gravenmoor Widow, Gravenmoor (map 380) · rank 1 · 1 points · unlock `badges >= 13`*

Find the widow's ring on the Dry Tide.

**Quest log steps:** `ask`: Find the widow's ring on the Dry Tide. · `report`: Bring it back to Gravenmoor Widow.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_5, :offer)`)

- **Gravenmoor Widow** _(neutral)_: Walked out onto The Dry Tide trying to clear my head, and my thin gold wedding band slipped straight off my cold knuckle into the pale sand.
- **Gravenmoor Widow** _(neutral)_: It's the last piece of him I still carry. Please—could you search The Dry Tide for it?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gravenmoor Widow** _(neutral)_: Oh, thank you... look in the pale sand out on The Dry Tide—plain gold, worn thin.
  - > Not now.
    - **Gravenmoor Widow** _(neutral)_: I'll wait by the Gravenmoor wall... I haven't the eyes to comb that glare myself.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_5, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Gravenmoor Widow** _(neutral)_: His ring... still warm from the sun! Forgive my tears—please take this, you've brought him back to my hand.
  - [quest complete]
- [else]
  - **Gravenmoor Widow** _(neutral)_: No glint of gold yet? Please keep looking across the dry sand out on The Dry Tide.

**Scene `after`** (event: `pf_quest_run(:ER_C14_5, :after)`)

- **Gravenmoor Widow** _(neutral)_: Had the smith tighten the band half a size. Never letting it slip into the sand again.

**Scene `found`** (event: `pf_quest_run(:ER_C14_5, :found)`)

- *Half-cupped in pale, wind-rippled salt sand catches the sun: a plain gold wedding ring, worn satin-thin by decades.*
- [quest step: report]

#### A Fairy Blessing (`ER_C14_6`)

*Chapter 14 · Downflame Pilgrim, Downflame Road (map 790) · rank 1 · 1 points · unlock `badges >= 13`*

Show the pilgrim a Fairy-type Pokémon.

**Quest log steps:** `ask`: Show the pilgrim a Fairy-type Pokémon.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_6, :offer)`)

- **Downflame Pilgrim** _(neutral)_: Trudged forty dusty leagues up Downflame Road chasing old shrine lore—they swear a single brush from a Fairy-type turns a pilgrim's luck bright.
- **Downflame Pilgrim** _(neutral)_: Have you a Fairy-type Pokémon willing to spare an old walker a blessing?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Downflame Pilgrim** _(neutral)_: Bless your stride! Bring any Fairy-type right here when you've got one close.
  - > Not now.
    - **Downflame Pilgrim** _(neutral)_: Even a crooked road teaches patience. Come back whenever your path turns.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_6, :turnin)`)

- [if `party_has_type(:FAIRY)`]
  - **Downflame Pilgrim** _(neutral)_: Warm as hearth-glow against my palm! Swear my aching knees just felt ten years lighter—take this!
  - [quest complete]
- [else]
  - **Downflame Pilgrim** _(neutral)_: No Fairy-type walking with you yet? Bring one by so this tired pilgrim gets a spark of luck!

**Scene `after`** (event: `pf_quest_run(:ER_C14_6, :after)`)

- **Downflame Pilgrim** _(neutral)_: Found a clean silver coin on the steps AND scored the warmest cot at the inn. Fairy luck is real!

#### Poisoned Moor (`ER_C14_7`)

*Chapter 14 · Hindmoor Ranger, Hindmoor (map 781) · rank 1 · 1 points · unlock `badges >= 13`*

Bring the ranger 4 Antidotes.

**Quest log steps:** `ask`: Bring the ranger 4 Antidotes.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_7, :offer)`)

- **Hindmoor Ranger** _(neutral)_: Bog-thorns and toxic stingers across Hindmoor have tagged three of my scout teams since dawn, and our trail satchels are scraped clean.
- **Hindmoor Ranger** _(neutral)_: Could you bring me 4 Antidotes before the twilight sweep rolls out?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Hindmoor Ranger** _(neutral)_: Sharp work! Four Antidotes—I'll hold the moor marker right here.
  - > Not now.
    - **Hindmoor Ranger** _(neutral)_: Then we're marching slow and poking every heather tuft with long staves.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_7, :turnin)`)

- [if `item_qty(:ANTIDOTE) >= 4`]
  - [hand over ANTIDOTE]
  - **Hindmoor Ranger** _(neutral)_: Four Antidotes—every patrol back in full stride! Here's your ranger bounty!
  - [quest complete]
- [else]
  - **Hindmoor Ranger** _(neutral)_: Still hunting those 4 Antidotes? Grab four at any Poké Mart when you swing through town.

**Scene `after`** (event: `pf_quest_run(:ER_C14_7, :after)`)

- **Hindmoor Ranger** _(neutral)_: Issued high-cuff leather gaiters alongside your cures. Not a single poisoned ankle all week!

#### Wool for the Road (`ER_C14_9`)

*Chapter 14 · Hindmoor Shepherd, Hindmoor (map 781) · rank 1 · 1 points · unlock `badges >= 13`*

Take the shepherd's wool to the Downflame Road.

**Quest log steps:** `ask`: Take the shepherd's wool to the Downflame Road. · `report`: Tell Hindmoor Shepherd it was delivered.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_9, :offer)`)

- **Hindmoor Shepherd** _(neutral)_: Once dusk hits Downflame Road, that ash-wind cuts through linen. Carded a thick bundle of Hindmoor fleece for the pilgrims.
- **Hindmoor Shepherd** _(neutral)_: Could you haul this wool bundle over to the Road Pilgrim on Downflame Road?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Hindmoor Shepherd** _(neutral)_: Good heart! Carry it over to the Road Pilgrim along Downflame Road—keeps the chill off.
  - > Not now.
    - **Hindmoor Shepherd** _(neutral)_: I'll keep the wool dry under my oilskin till another stout walker passes.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_9, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Hindmoor Shepherd** _(neutral)_: Wrapped warm before nightfall? Nothing beats honest wool on a cold road—take your pay!
  - [quest complete]
- [else]
  - **Hindmoor Shepherd** _(neutral)_: Still lugging that warm Hindmoor fleece? Take it over to the Road Pilgrim on Downflame Road.

**Scene `after`** (event: `pf_quest_run(:ER_C14_9, :after)`)

- **Hindmoor Shepherd** _(neutral)_: A passing pilgrim brought down a carved cedar charm from the road shrine. Best barter I've made.

**Scene `handoff`** (event: `pf_quest_run(:ER_C14_9, :handoff)`)

- **Road Pilgrim** _(neutral)_: Thick Hindmoor wool! My fingers were going blue holding my lantern—tell the shepherd peace walk with him!
- [quest step: report]

#### Bread for Hindmoor (`ER_C14_14`)

*Chapter 14 · Downflame Innkeeper, Downflame Road (map 790) · rank 1 · 1 points · unlock `badges >= 13`*

Take the innkeeper's bread to the Hindmoor ranger.

**Quest log steps:** `ask`: Take the innkeeper's bread to the Hindmoor ranger. · `report`: Tell Downflame Innkeeper it was delivered.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_14, :offer)`)

- **Downflame Innkeeper** _(neutral)_: That stubborn Hindmoor Patrol Ranger hasn't set foot in my Downflame inn for four days straight—just marches the bog living off dried berries.
- **Downflame Innkeeper** _(neutral)_: Pulled a warm rye loaf straight from the hearth. Could you run this bread over to her in Hindmoor?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Downflame Innkeeper** _(neutral)_: Bless you—make sure she eats a slice right in front of you! She's out patrolling Hindmoor.
  - > Not now.
    - **Downflame Innkeeper** _(neutral)_: I'll wrap the loaf in linen to stay soft till another kind soul passes.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_14, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Downflame Innkeeper** _(neutral)_: She actually promised to sit down for hot supper? Miracle! Take your courier silver!
  - [quest complete]
- [else]
  - **Downflame Innkeeper** _(neutral)_: Still carrying that warm rye loaf? Find the Hindmoor Patrol Ranger over in Hindmoor.

**Scene `after`** (event: `pf_quest_run(:ER_C14_14, :after)`)

- **Downflame Innkeeper** _(neutral)_: She marched in at twilight, ate two bowls of lamb stew, and slept twelve hours straight.

**Scene `handoff`** (event: `pf_quest_run(:ER_C14_14, :handoff)`)

- **Hindmoor Patrol Ranger** _(neutral)_: Warm spiced rye straight from the Downflame hearth? My stomach just surrendered—tell the innkeeper I'm coming for stew!
- [quest step: report]

#### Voices from the Grave (`ER_C14_16`)

*Chapter 14 · Gravenmoor Medium, Gravenmoor (map 380) · rank 1 · 1 points · unlock `badges >= 13`*

Show the medium a Psychic-type Pokémon.

**Quest log steps:** `ask`: Show the medium a Psychic-type Pokémon.

**Reward:** $2250, EXPCANDYXL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C14_16, :offer)`)

- **Gravenmoor Medium** _(neutral)_: The twilight bells of Gravenmoor have been whispering with restless grief since the fog rolled in, and my old ears can't parse the words alone.
- **Gravenmoor Medium** _(neutral)_: Bring a Psychic-type Pokémon so we can listen to what these spirits ask?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Gravenmoor Medium** _(neutral)_: Gentle courage. Bring any Psychic-type back to the churchyard when you can.
  - > Not now.
    - **Gravenmoor Medium** _(neutral)_: The dead know how to wait. Return when your mind is clear.

**Scene `turnin`** (event: `pf_quest_run(:ER_C14_16, :turnin)`)

- [if `party_has_type(:PSYCHIC)`]
  - **Gravenmoor Medium** _(neutral)_: Ah... no malice at all—only forgotten names asking for a single warm wick. Thank you; take this offering.
  - [quest complete]
- [else]
  - **Gravenmoor Medium** _(neutral)_: No Psychic-type travelling with you yet? Bring one by so we can hear Gravenmoor's whispers.

**Scene `after`** (event: `pf_quest_run(:ER_C14_16, :after)`)

- **Gravenmoor Medium** _(neutral)_: Set seven beeswax tapers along the old stone wall each evening. The moor winds sing softly now.

#### Patching Up (`ER_C15_1`)

*Chapter 15 · Noonless Road Traveller, The Noonless Road (map 800) · rank 1 · 1 points · unlock `badges >= 14`*

Bring the traveller 2 Potions.

**Quest log steps:** `ask`: Bring the traveller 2 Potions.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_1, :offer)`)

- **Noonless Road Traveller** _(neutral)_: Marched ten leagues on The Noonless Road with no rest-post, and my team's limping on bruised paws with Cogsworth still ahead.
- **Noonless Road Traveller** _(neutral)_: Could you spare 2 Potions so we can patch up and finish the march?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Noonless Road Traveller** _(neutral)_: You're a true road-friend! Two regular Potions—I'll rest my boots on this mile-stone.
  - > Not now.
    - **Noonless Road Traveller** _(neutral)_: No worries—we'll catch our breath in the dust a bit longer.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_1, :turnin)`)

- [if `item_qty(:POTION) >= 2`]
  - [hand over POTION]
  - **Noonless Road Traveller** _(neutral)_: Two crisp Potions—look at my partner bounce right back! Take this coin for saving our march!
  - [quest complete]
- [else]
  - **Noonless Road Traveller** _(neutral)_: Still looking for those 2 Potions? Grab two from any Poké Mart when you swing past.

**Scene `after`** (event: `pf_quest_run(:ER_C15_1, :after)`)

- **Noonless Road Traveller** _(neutral)_: Rolled into Cogsworth before curfew, dusted our cloaks off, and slept like gears off-shift.

#### Road Wounds (`ER_C15_6`)

*Chapter 15 · Noonless Road Medic, The Noonless Road (map 800) · rank 1 · 1 points · unlock `badges >= 14`*

Bring the medic 4 Super Potions.

**Quest log steps:** `ask`: Bring the medic 4 Super Potions.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_6, :offer)`)

- **Noonless Road Medic** _(neutral)_: Travellers underestimate The Noonless Road because the sun stays hidden, yet the dry heat drains teams flat before they hit halfway.
- **Noonless Road Medic** _(neutral)_: Could you bring me 4 Super Potions for my wayside aid kit?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Noonless Road Medic** _(neutral)_: Much appreciated! Four Super Potions—I'll keep the water skins cool right here.
  - > Not now.
    - **Noonless Road Medic** _(neutral)_: Keep your own party hydrated out on that stretch, then!

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_6, :turnin)`)

- [if `item_qty(:SUPERPOTION) >= 4`]
  - [hand over SUPERPOTION]
  - **Noonless Road Medic** _(neutral)_: Four Super Potions—every wilted partner on this road gets a clean second wind! Take your pay!
  - [quest complete]
- [else]
  - **Noonless Road Medic** _(neutral)_: Still hunting those 4 Super Potions? Pick up four from any Poké Mart when you stop in.

**Scene `after`** (event: `pf_quest_run(:ER_C15_6, :after)`)

- **Noonless Road Medic** _(neutral)_: Started handing out woven straw hats alongside your potions. Half as many dizzy Trainers this week!

#### The Lost Beads (`ER_C15_9`)

*Chapter 15 · Noonless Road Pilgrim, The Noonless Road (map 800) · rank 1 · 1 points · unlock `badges >= 14`*

Find the pilgrim's prayer beads in the Barrow Sanctum.

**Quest log steps:** `ask`: Find the pilgrim's prayer beads in the Barrow Sanctum. · `report`: Bring it back to Noonless Road Pilgrim.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_9, :offer)`)

- **Noonless Road Pilgrim** _(neutral)_: Knelt to light incense inside Barrow Sanctum and somehow stood up leaving my mother's smoothed cedar prayer-beads behind on the cold flagstones.
- **Noonless Road Pilgrim** _(neutral)_: Can't bear leaving her beads in the dark. Could you search Barrow Sanctum for them?
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Noonless Road Pilgrim** _(neutral)_: Thank you from the heart... look across the flagstones inside Barrow Sanctum.
  - > Not now.
    - **Noonless Road Pilgrim** _(neutral)_: I'll stay here keeping vigil until a steady soul can walk back in.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_9, :turnin)`)

- [if `quest_step(:SELF) == :report`]
  - **Noonless Road Pilgrim** _(neutral)_: Mother's beads—not a single knot undone! Keep this purse; you've steadied an old pilgrim's hands.
  - [quest complete]
- [else]
  - **Noonless Road Pilgrim** _(neutral)_: No wooden prayer-beads yet? Check quietly along the stone floor of Barrow Sanctum.

**Scene `after`** (event: `pf_quest_run(:ER_C15_9, :after)`)

- **Noonless Road Pilgrim** _(neutral)_: Tell every bead beside my evening lamp now. Even the Noonless Road feels less lonely.

**Scene `found`** (event: `pf_quest_run(:ER_C15_9, :found)`)

- *Resting in an alcove of Barrow Sanctum lies a strung circle of dark cedar prayer-beads, worn satin-smooth by decades of thumbs.*
- [quest step: report]

#### Three Short (`ER_C15_11`)

*Chapter 15 · Noonless Road Ranger, The Noonless Road (map 800) · rank 1 · 1 points · unlock `badges >= 14`*

Bring the ranger 3 Ultra Balls.

**Quest log steps:** `ask`: Bring the ranger 3 Ultra Balls.

**Reward:** $2400, EXPCANDYXL x2; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:ER_C15_11, :offer)`)

- **Noonless Road Ranger** _(neutral)_: Something iron-jawed has been denning in the warm slag past the last mile-stone—too sharp for the Great Balls Gravenmoor issued me.
- **Noonless Road Ranger** _(neutral)_: On a road where your shadow never shortens, three Ultra Balls short means walking back in the same long dusk. Could you spare three? Tag and release only.
- **CHOICE:** Help?
  - > I'll do it.
    - [quest accepted]
    - **Noonless Road Ranger** _(neutral)_: Good. Three Ultra Balls, and I'll keep my boots planted right beside this mile-stone.
  - > Not now.
    - **Noonless Road Ranger** _(neutral)_: Fair enough. I'll keep lobbing bruised Great Balls at the slag till my arm gives out.

**Scene `turnin`** (event: `pf_quest_run(:ER_C15_11, :turnin)`)

- [if `item_qty(:ULTRABALL) >= 3`]
  - [hand over ULTRABALL]
  - **Noonless Road Ranger** _(neutral)_: Three Ultra Balls—solid weight in the palm. Here, take these for saving me a second tramp back through the soot.
  - [quest complete]
- [else]
  - **Noonless Road Ranger** _(neutral)_: Still short three Ultra Balls. Cogsworth's Mart keeps crates of them right past the Slag Mesa gate.

**Scene `after`** (event: `pf_quest_run(:ER_C15_11, :after)`)

- **Noonless Road Ranger** _(neutral)_: Caught its gleam on the second throw and let it bolt free. An old Mawile—still wearing a bent survey ring from some ranger thirty years before me.

### The Hall of Petitions

#### The Eevee Octave (`CR_OCTAVE`)

*Chapter 2 · Vesper Lindqvist, backstage at the Lantern Theatre, Saltmere (asked); the Glassfall Memorial Garden, Crownhaven (map 145) · rank 1 · 5 points · unlock ``*

Vesper asked you to look in on the eight singers of the Octave as your road takes you through the kingdoms.

**Quest log steps:** `road`: Look in on the Octave's singers as you travel: Lyra (Briarwick), Aria (Ebbmouth), Cadence (Lumen City), Sona (Duneholt), Noct (Mirefen), Forte (Cindervault), Lento (the Mirror Mere). Carol never leaves Crownhaven. · `garden`: All eight singers have had your help. Vesper is waiting in the Glassfall Memorial Garden in Crownhaven.

**Reward:** EEVIUMZ, Eevee Lv 70 (ADAPTABILITY); +5 pts. **Touches:** The gauntlet runs in the order you helped the singers (each Eeveelution uses its Z-move); S177 EEVEE_OCTAVE_DONE.

**Scene `saltmere`** (event: `pf_quest_run(:CR_OCTAVE, :saltmere)`)

- [stage] After the duet backstage (S190). Vesper is folding Amen's ribbon back into her sleeve.
- **Vesper** _(neutral)_: We sing together once a year, for the Pageant. Tomorrow we scatter again. Each of us lives beside a Plate now, one each, in all seven kingdoms.
- **Vesper** _(happy)_: Except Carol. Carol never leaves Crownhaven. Someone has to sing to the ones who didn't get out.
- **Vesper** _(neutral)_: They're very good at singing and very bad at being alone. If your road takes you past any of them... would you look in on them?
- **CHOICE:** Look in on the Octave?
  - > I will.
    - **Vesper** _(happy)_: Thank you. Lyra's going home to Briarwick, so she's first, if you go that way.
    - [quest accepted]
  - > Why me?
    - **Vesper** _(neutral)_: Because you looked at Understudy the way they look at their Eevee. Like it was a person.
    - **Vesper** _(happy)_: And because nobody else asked. That's usually how.
    - [quest accepted]
- **Vesper** _(neutral)_: Lyra in Briarwick. Aria in Ebbmouth. Cadence in Lumen City. Sona in Duneholt. Noct in Mirefen. Forte in Cindervault. Lento at the Mirror Mere.
- **Vesper** _(happy)_: I'll be at the Festival. We always are.

**Scene `lucent`** (event: `pf_quest_run(:CR_OCTAVE, :lucent)`)

- [stage] Chapter 13, the Athenaeum cloister, after Vesper's sparring double (S191).
- **Vesper** _(neutral)_: Carol writes to me every week. The others write when something has gone wrong.
- [if `octave_helped >= 5`]
  - **Vesper** _(happy)_: So I've had a lot of letters about you. Good letters. Forte's had three exclamation marks in it.
- [else]
  - **Vesper** _(neutral)_: None of them has mentioned you yet. That's all right. Roads are long.
- [if `!octave_has(:LENTO)`]
  - **Vesper** _(sad)_: Lento hasn't written at all. She's at the Mirror Mere, past Glassmere. It's frozen, they say. In summer.

**Scene `garden`** (event: `pf_quest_run(:CR_OCTAVE, :garden)`)

- [stage] The Glassfall Memorial Garden. White stone, a ring of glass figures among the roses, and eight singers standing in a half-circle with their Eeveelutions. Vesper steps out to meet you.
- **Vesper** _(happy)_: You came. Everyone, it's them.
- **Vesper** _(neutral)_: All eight of them have written to the Choir about you. Lyra's Eevee came down off its stone. Aria got Brine back out of the river. Cadence still has her job, somehow.
- **Vesper** _(neutral)_: Sona's bell rings at noon again. Noct's lamp-runners sleep in a bed. Forte has a Writ of Flame. Lento's reflection comes and goes as it likes. And Carol finished her song.
- **Vesper** _(happy)_: They wanted to thank you. Properly. And the Choir has a custom: before we pass on the power of Eevee, someone has to prove they can carry it.
- **Vesper** _(neutral)_: So: all eight of them, in the order you helped them, one after another. Then me, and Amen. No rest between.
- **CHOICE:** **Vesper**: Will you sing with all of us?
  - > Begin.
    - **Vesper** _(happy)_: Then from the first note.
    - [gauntlet, no healing: the eight singers (`OCTAVE_SINGER` v60) in the order you helped them, each on their Eeveelution's home field, each using its Z-move -> `OCTAVE_VESPER` Vesper (v60), Eevee with the Eevium Z, on `:GRAND_STAGE`]
      - on won:
        - [stage] The last note. Amen sits down in the grass, very pleased with itself. The singers clap, out of time, on purpose.
        - **Vesper** _(happy)_: That was every note we have. You were worth all of them.
        - **Vesper** _(neutral)_: This Eevee was born in the garden this spring. It hasn't decided anything yet. We'd like it to grow up with you.
        - **Vesper** _(neutral)_: And this. We sang over it together: a sliver of Glassfall glass, from the day we lost everything. It took all eight of us to get a note out of it.
        - **Vesper** _(neutral)_: You won't need a cantor's ring for it. That ring of Brann Holloway's can hear it from here. Look at it. It's showing off.
        - [if `party_has(:EEVEE)`]
          - **Vesper** _(happy)_: It works for Understudy too, if it's still undecided. An Eevee who knows Last Resort and holds that crystal can become everything at once, for a moment.
        - [script]
        - [quest complete]
        - **Vesper** _(happy)_: Whatever it becomes, it'll become it because of you. I said that once before, didn't I?
      - on lost:
        - **Vesper** _(neutral)_: Rest. Sing it again when you're ready. We aren't going anywhere. We never miss a Festival.
  - > Not yet.
    - **Vesper** _(neutral)_: Then we'll wait. We're good at it.

**Scene `after`** (event: `pf_quest_run(:CR_OCTAVE, :after)`)

- **Vesper** _(happy)_: The Octave sings at dusk, here, every day of the Festival. You know all the words now.

#### The Ninth Verse (`CR_OCTAVE_NINTH_VERSE`)

*Chapter 19 · Carol of the Octave, the Glassfall Memorial Garden, Crownhaven (map 489) · rank 1 · 4 points · unlock `badges >= 18 && octave_helped >= 7 && choice(:ch12_ruin_ponr) != :ruin`*

Petition, sealed in eight waxes: a singer is writing the Octave's Festival song and needs someone who has met them all.

**Quest log steps:** `ask`: Tell Carol about the other seven singers of the Octave. · `duel`: Carol has every verse but the one in the middle, where the fight goes.

**Reward:** $6000, PPUP x3; +4 pts. **Touches:** The Octave: Carol (always 8 of 8); she sends for Vesper.

**Scene `not_yet`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :not_yet)`)

- [stage] Among the glass figures of the Memorial Garden a young woman in Choir white is writing on a slate, with a Sylveon's ribbons wrapped round her wrist.
- **Carol** _(happy)_: Hello! You're the one Vesper writes about. I'm Carol. I'm the one who never leaves.
- **Carol** _(neutral)_: I'm writing the Octave's song for the Festival. A verse for everyone. But I can only write what I know, and I don't know what happened to them out there.
- **Carol** _(sad)_: Some of them haven't written. Have you met them? These ones I haven't heard about:
- [if `!octave_has(:LYRA)`]
  - *Lyra, in Briarwick.*
- [if `!octave_has(:ARIA)`]
  - *Aria, in Ebbmouth.*
- [if `!octave_has(:CADENCE)`]
  - *Cadence, on the Lowlight steps in Lumen City.*
- [if `!octave_has(:SONA)`]
  - *Sona, at the Temple of the Noon Sun outside Duneholt.*
- [if `!octave_has(:NOCT)`]
  - *Noct, at the ferry steps in Mirefen.*
- [if `!octave_has(:FORTE)`]
  - *Forte, at the Crucible in Cindervault.*
- [if `!octave_has(:LENTO)`]
  - *Lento, on the Mirror Mere past Glassmere.*
- **Carol** _(happy)_: Come back when you've met them all. I'll be here. I'm always here.

**Scene `offer`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :offer)`)

- [stage] Carol, among the glass figures, with her slate. She has written eight titles on it and nothing else.
- **Carol** _(happy)_: You've met them all! Everyone's written about you. Sit down, sit down. Tell me everything, in the order it happened.
- [quest accepted]
- [for each singer you helped, in that order:]
  - Lyra:
    - [continue: verse_lyra]
  - Aria:
    - [continue: verse_aria]
  - Cadence:
    - [continue: verse_cadence]
  - Sona:
    - [continue: verse_sona]
  - Noct:
    - [continue: verse_noct]
  - Forte:
    - [continue: verse_forte]
  - Lento:
    - [continue: verse_lento]
- **Carol** _(neutral)_: That's seven. And me, the eighth: the one with no Plate. Ribbon became a Sylveon because it loved me, and I've always thought that meant I was the one who got left out.
- **Carol** _(happy)_: But listening to you, I don't think it was ever the Plates. Everyone you met was saved by somebody staying.
- **Carol** _(neutral)_: Every story needs a fight in the middle, though. That's the verse I can't write. Will you help me with that one too?
- [quest step: duel]
- [continue: duel]

**Scene `verse_lyra`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :verse_lyra)`)

- **Carol** _(happy)_: Lyra! 'And the moss came down when no one sang.' Oh, that's good. I'm keeping that.

**Scene `verse_aria`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :verse_aria)`)

- **Carol** _(happy)_: Aria and the river. 'The drowned note rose.' Bersi wrote me eleven pages about that. Eleven.

**Scene `verse_cadence`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :verse_cadence)`)

- **Carol** _(happy)_: Cadence kept her job? Cadence kept a JOB? 'And the lamps stayed lit on Block Nine.'

**Scene `verse_sona`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :verse_sona)`)

- **Carol** _(happy)_: Sona said you'd tell me that. She said you'd tell it well. 'The bell rang at noon.'

**Scene `verse_noct`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :verse_noct)`)

- **Carol** _(neutral)_: Noct doesn't write. Noct sent a lamp wick in an envelope. Now I know what it meant. 'Dark is the only thing that's free.'

**Scene `verse_forte`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :verse_forte)`)

- **Carol** _(happy)_: Forte's letter was all capitals. 'TOO LOUD FOR THE CHOIR.' I'm putting it in exactly like that.

**Scene `verse_lento`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :verse_lento)`)

- **Carol** _(neutral)_: Lento's reflection. 'She said it once.' ...Oh. I'll write that one slowly.

**Scene `duel`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :duel)`)

- **Carol** _(happy)_: Ribbon, the middle of the story. Your favourite part.
- [trainer battle] OCTAVE_SINGER Carol (v50) on `:FAIRY_TALE`
  - on won:
    - **Carol** _(happy)_: And they all lived. That's the whole ending. They all lived.
    - **Carol** _(neutral)_: The song's finished. I have to show Vesper. VESPER!
    - [stage] Carol runs off between the roses. Across the garden, the other seven singers are arriving for the Festival, one by one.
    - [the Octave remembers that you helped Carol: the gauntlet order]
    - [quest complete]
  - on lost:
    - **Carol** _(happy)_: The middle's always the hard part. Try again? I'll keep the ending warm.

**Scene `after`** (event: `pf_quest_run(:CR_OCTAVE_NINTH_VERSE, :after)`)

- **Carol** _(happy)_: We sing it at dusk. You're in every verse, you know. You're the one who stayed.

#### Eighteen Shrines (`CR_EIGHTEEN_SHRINES`)

*Chapter 20 · the Pilgrim's Rest keeper, Pilgrim's Rest (map 890) · rank 1 · 4 points · unlock `badges >= 18`*

Eighteen roadside shrines on the Pilgrim Pass, one per Plate. Ashkaar charges a toll at six of them.

**Quest log steps:** `ask`: Visit all eighteen shrines on the Pilgrim Pass. · `crown`: Report to the shrine-keeper at the Crown gate.

**Reward:** FIRESTONE, WATERSTONE, THUNDERSTONE, LEAFSTONE, ICESTONE; +4 pts. **Touches:** Ashkaar tolls (pay, fight or talk).

**Scene `offer`** (event: `pf_quest_run(:CR_EIGHTEEN_SHRINES, :offer)`)

- **Pilgrim's Rest Keeper** _(neutral)_: Eighteen stone shrines line the Pilgrim Pass — one for every Plate, one line of the counting rhyme apiece. Ashkaar pickets have set tolls at the middle six.
- **Pilgrim's Rest Keeper** _(neutral)_: Walk all eighteen shrines, settle the toll your own way, and finish the rhyme at the eighteenth stone. Will you walk the Pass?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_EIGHTEEN_SHRINES, :resolve)`)

- **CHOICE:** At Shrine Seven, an Ashkaar picket drops his halberd across the steps: 'Six hundred silver for passage through the Dragon's six stones!'
  - > Pay the $600 road toll quietly and continue the pilgrimage.
    - [pay $600]
    - *The picket logs your silver and steps aside cleanly. Shrines Seven through Seventeen pass in crisp mountain air.*
  - > Invoke all eighteen Warden Seals — a Champion walks the Pass toll-free!
    - *The picket inspects your full eighteen-badge case, snaps to attention, and lifts his halberd with a crisp salute.*
  - > Challenge the Ashkaar toll-guard to win free passage for all pilgrims!
    - [trainer battle] ASHKAAR_SOLDIER Garrok (v0) on `:MOUNTAIN`
      - on won:
        - *Defeated fairly, Garrok laughs, packs up the toll-box, and waves the entire line of pilgrims straight up the pass!*
        - [effects: RES+1]
      - on lost:
        - **Pilgrim's Rest Keeper** _(sad)_: Tough mountain guard — patch up at Pilgrim's Rest and try the Pass again!
        - [end scene]
  - > Turn back to Pilgrim's Rest for now.
    - **Pilgrim's Rest Keeper** _(neutral)_: The mountain shrines wait whenever you're ready.
    - [end scene]
- [quest step: crown]
- **CHOICE:** At the Eighteenth Shrine, the weathered stone asks the forbidden final line of the old counting rhyme.
  - > "...And one that no one counted."
    - [se]
    - *All eighteen roadside lanterns flare pale gold along the mountain switchback behind you.*
    - **Pilgrim's Rest Keeper** _(happy)_: You remembered the last line! Take all five elemental Imprint stones the shrines kept for a true pilgrim.
    - [quest complete]
  - > "...And eighteen locked forever."
    - **Pilgrim's Rest Keeper** _(neutral)_: That's the Crownhaven version — whisper the older line about the one nobody counted!
    - [se]
    - *When you speak '...and one that no one counted', the eighteenth lantern catches bright gold.*
    - **Pilgrim's Rest Keeper** _(happy)_: There it is! Take the five Imprint stones with Pilgrim's Rest's blessing.
    - [quest complete]

**Scene `after`** (event: `pf_quest_run(:CR_EIGHTEEN_SHRINES, :after)`)

- **Pilgrim's Rest Keeper** _(happy)_: Every pilgrim walking up to the Crown Gate still talks about the evening all eighteen lanterns lit at once.

#### Lost Property (`CR_LOST_PROPERTY`)

*Chapter 19 · the lost-property clerk, the Court of Eight Pavilions (map 499) · rank 1 · 2 points · unlock `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin`*

The Festival lost-property tent has one item. Every day. It's an eel receipt.

**Quest log steps:** `ask`: Find out whose eel receipt keeps turning up. · `return`: Return it.

**Reward:** RARECANDY x2; +2 pts. **Touches:** Roman never lies (PROPOSAL 3A). It has never been this inconvenient (2026-12-24; it was Kestrel, of the old story).

**Scene `offer`** (event: `pf_quest_run(:CR_LOST_PROPERTY, :offer)`)

- **Lost-Property Clerk** _(sad)_: Every single morning of the Festival, somebody sweeps up the exact same folded paper slip outside the arena gate: 'EBBMOUTH PIER. FOUR EELS, DAILY. ON THE SLATE.'
- **Lost-Property Clerk** _(neutral)_: It's gone soft from months in someone's coat pocket. Any idea who keeps dropping it?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_LOST_PROPERTY, :resolve)`)

- [quest step: return]
- **Roman** _(annoyed)_: What do you want? I've got a match.
- **CHOICE:** The slip fits the fold in Roman's breast pocket exactly.
  - > Ask him, very simply, if it's his.
    - **Roman** _(deadpan)_: ...
    - **Roman** _(deadpan)_: It's a receipt.
    - **Roman** _(annoyed)_: ...Yes. It's mine. I had eels in Ebbmouth. Every day for a week. They were extremely good eels, and I'd do it again.
    - **Roman** _(blush)_: I intend to go back and pay the slate. Give me that. And if Reid ever hears about this, I'll know who it was.
    - **Lost-Property Clerk** _(happy)_: Mystery solved at last! Take these two Rare Candies from the unclaimed bin!
    - [quest complete]
  - > Tell him four eels a day is impressive.
    - **Roman** _(surprised)_: ...It was five on the Sunday.
    - **Roman** _(annoyed)_: I didn't have to tell you that. Why did I tell you that? Give it here.
    - **Lost-Property Clerk** _(happy)_: Glad it found its owner! Take these two Rare Candies!
    - [quest complete]

**Scene `after`** (event: `pf_quest_run(:CR_LOST_PROPERTY, :after)`)

- **Lost-Property Clerk** _(happy)_: First morning all Festival with zero eel receipts in the lost-property box!

#### The Pavilion Line (`CR_DELEGATION_DISPUTE`)

*Chapter 19 · Clerk-Superior Amadeus Fenwright, the Court of Eight Pavilions (map 499) · rank 2 · 3 points · unlock `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin`*

Ashkaar's pavilion is four inches over the line into Isenmar's. Neither delegation will speak to the other. Both will speak to you.

**Quest log steps:** `ask`: Carry messages between the Ashkaar and Isenmar pavilions. · `settle`: Settle the four inches.

**Reward:** PPMAX; +3 pts. **Touches:** War outcome flavour.

**Scene `offer`** (event: `pf_quest_run(:CR_DELEGATION_DISPUTE, :offer)`)

- **Clerk-Superior Fenwright** _(panic)_: A diplomatic catastrophe! Ashkaar's tent peg sits four inches across the chalk line into Isenmar's pavilion plot!
- **Clerk-Superior Fenwright** _(sad)_: Neither herald will speak to the other — and every polite note I send somehow gets translated into an insult! Please mediate before they uproot the tea-tables!
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_DELEGATION_DISPUTE, :resolve)`)

- [quest step: settle]
- *Ashkaar says Isenmar 'measures like frostbitten snow-gnomes'. Isenmar replies Ashkaar 'pitches tents like drunk Salamence'. Both sides refuse to move a single peg.*
- **CHOICE:** **Clerk-Superior Fenwright**: Neither tent will budge an inch! What do we do?!
  - > Grab a wet sponge and chalk, wipe the line, and redraw it four inches to the left.
    - [se]
    - *You scrub off the old chalk line and draw a fresh, razor-straight boundary four inches over. Neither tent moves; both pavilions are now 100% legal.*
    - **Clerk-Superior Fenwright** _(shocked)_: ...You moved THE LINE instead of the tents?! That violates seventeen sub-clauses of Protocol Nine!
    - **Clerk-Superior Fenwright** _(happy)_: Wait — BOTH delegations just signed off and invited each other for smoked fish! The Palace just promoted me! Take this PP Max, you magnificent menace!
    - [quest complete]
  - > Order Ashkaar to re-pitch their entire silk pavilion.
    - **Clerk-Superior Fenwright** _(panic)_: They threatened to roast my clipboard! Think simpler — what if we move the CHALK LINE instead of the tents?
  - > Let them shout a minute longer.
    - **Clerk-Superior Fenwright** _(sad)_: My nerves can't take much more shouting!

**Scene `after`** (event: `pf_quest_run(:CR_DELEGATION_DISPUTE, :after)`)

- **Clerk-Superior Fenwright** _(happy)_: I keep a spare piece of chalk in my waistcoat now — solves eighty percent of Crownhaven politics.

#### Invitations to the Masque (`CR_MASQUE_INVITES`)

*Chapter 19 · the Basilica steward, the Basilica Close (map 483) · rank 2 · 3 points · unlock `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin`*

Deliver eight invitations to the Night of Masques. One recipient doesn't exist. One is dead. One is you.

**Quest log steps:** `ask`: Deliver the eight Masque invitations around Crownhaven. · `last`: The last invitation has your name on it.

**Reward:** RARECANDY x2; +3 pts. **Touches:** Night of Masques staging.

**Scene `offer`** (event: `pf_quest_run(:CR_MASQUE_INVITES, :offer)`)

- **Basilica Steward** _(neutral)_: Eight gilded envelopes remain for tonight's Night of Masques. Every courier is busy polishing chandeliers — would you carry them round the Close?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_MASQUE_INVITES, :resolve)`)

- **CHOICE:** **Basilica Steward**: Ready to deliver the eight Masque invitations across the delegations?
  - > Deliver the envelopes round the Basilica Close.
    - [quest step: last]
    - *Five envelopes land cleanly in the hands of smiling Wardens and envoys. Envelope Six is addressed to 'The Keeper of the Eighteenth Plate'. There isn't one. There's an empty marble plinth, and a very old habit.*
    - *Envelope Seven bears a faded silver name: 'ALTHEA GREAVES'. Warden Ysolde stops dead beside the colonnade when she sees it in your hand.*
    - **Ysolde** _(sad)_: ...They still print one for her every year, out of habit. She kept Gravenmoor's lantern for forty winters before she passed me the wick. Leave it by the Basilica candles. She'd laugh at the gold ink.
    - *Only Envelope Eight remains: heavy wax seal, and your own name, spelled right for once.*
    - **Basilica Steward** _(happy)_: All eight accounted for — and we'll see you beneath the lanterns tonight. Take these two Rare Candies with the Basilica's thanks.
    - [quest complete]
  - > I'll deliver them shortly.
    - **Basilica Steward** _(neutral)_: Before sunset if you please — the orchestra tunes at dusk.

**Scene `after`** (event: `pf_quest_run(:CR_MASQUE_INVITES, :after)`)

- **Basilica Steward** _(happy)_: The candle beside Althea's unopened card burned clear till morning.

#### The Treasurer's Other Ledger (`CR_HOLLIS_LEDGER`)

*Chapter 19 · an anonymous petition, the Accord Palace (map 486) · rank 3 · 4 points · unlock `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin`*

An unsigned petition, sealed with all eighteen kingdom seals: Treasurer Stoke keeps a second ledger.

**Quest log steps:** `ask`: Find the Treasurer's second ledger in the Accord Palace. · `choose`: Who gets the ledger?

**Reward:** $12000; +4 pts. **Touches:** ACCORD / :MERIDIAN standing (2026-12-24: he was Chancellor Hollis; Commander Hollis of the Mandate is somebody else).

**Scene `offer`** (event: `pf_quest_run(:CR_HOLLIS_LEDGER, :offer)`)

- *An unsigned parchment rests on the petition desk, stamped carefully with all eighteen kingdom wax seals: 'Treasurer Stoke keeps a second, private ledger behind the blue tapestry in his reception study.'*
- **Clerk-Superior Fenwright** _(sad)_: ...Ah. You found my unsigned petition. I've left one on that desk every Festival for thirty years waiting for someone brave enough to pick it up.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_HOLLIS_LEDGER, :resolve)`)

- [quest step: choose]
- *While the palace string quartet plays loud in the ballroom, you slip behind the blue velvet tapestry and pull a bound black account book from Stoke's hidden wall-safe — listing decades of kickbacks, rigged grain levies, and silent Directorate payoffs.*
- **CHOICE:** You hold Treasurer Stoke's second ledger. Who gets it?
  - > Hand it straight to the Accord Council and Clerk-Superior Fenwright! (Accord+2, Harmony+1)
    - [effects: ACCORD+2 RES+1]
    - **Clerk-Superior Fenwright** _(happy)_: Thirty years of waiting — and tonight the handcuffs click! The Crown Treasury awards a $12,000 whistleblower bounty, every copper earned!
    - [quest complete]
  - > Publish copies straight to Crownhaven's street printers!
    - [effects: HOLLOW+2]
    - **Clerk-Superior Fenwright** _(shocked)_: Every baker and docker in Crownhaven is reading Stoke's figures over breakfast! Bold — very bold! Here is your $12,000 stipend.
    - [quest complete]
  - > Turn it quietly over to the Directorate's compliance desk as leverage. (Directorate+2)
    - [effects: MERIDIAN+2]
    - **Clerk-Superior Fenwright** _(sad)_: The Directorate will bury the pages that name them — though Stoke is still finished. Here's your $12,000 fee.
    - [quest complete]
  - > Hide the ledger in your bag for a moment.
    - **Clerk-Superior Fenwright** _(sad)_: Don't sit on it long — Stoke checks that wall-safe every midnight.

**Scene `after`** (event: `pf_quest_run(:CR_HOLLIS_LEDGER, :after)`)

- **Clerk-Superior Fenwright** _(happy)_: Treasurer Stoke's desk is already being cleared out. Thirty years worth the wait!

#### An Old Man's Errand (`CR_VALENS_ERRAND`)

*Chapter 19 · the old gardener, the Memorial Garden (map 489) · rank 3 · 4 points · unlock `badges >= 18 && choice(:ch12_ruin_ponr) != :ruin`*

The Memorial Garden's old gardener would like something fetched that he can't bend down to pick up any more.

**Quest log steps:** `ask`: Find the stone the gardener means in the Memorial Garden. · `give`: Bring it to him.

**Reward:** PPMAX, RES+1; +4 pts. **Touches:** The Glassfall, from somebody who was only there for the hedges (2026-12-24; it was Sovereign Valen, who is dead in this story).

**Scene `offer`** (event: `pf_quest_run(:CR_VALENS_ERRAND, :offer)`)

- **Old Gardener** _(neutral)_: You've got good knees. I had good knees. They stopped cooperating three winters ago.
- **Old Gardener** _(neutral)_: Down by the third willow there's a small flat river-stone. AF 290, it says, if the moss hasn't had it. Would you pick it up and bring it to my bench?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_VALENS_ERRAND, :resolve)`)

- **CHOICE:** **Old Gardener**: Third willow, by the pool. Not the second one. The second one's Mrs Aldous.
  - > Fetch the river-stone from the third willow.
    - [quest step: give]
    - [se]
    - *It's a slate, no bigger than a hand. Somebody has cut a date into it, and a name, and then a pair of garden shears, quite badly.*
    - **Old Gardener** _(sad)_: ...There. Thank you. I cut that. I'm better with hedges.
    - **Old Gardener** _(neutral)_: We'd done the roses for the last day. She went up to the front to see if you could see them from the good places. I said I'd mind the barrow.
    - **Old Gardener** _(neutral)_: They keep it lovely, the forty in there. Marble, all their names. She's on it, spelled right. But she'd have wanted one with shears.
    - [quest complete]
  - > Give me a minute.
    - **Old Gardener** _(neutral)_: I'm not going anywhere. That's rather the trouble.

**Scene `after`** (event: `pf_quest_run(:CR_VALENS_ERRAND, :after)`)

- **Old Gardener** _(neutral)_: If you're ever up there yourself, in front of everybody, have a look at the roses for me. I never did find out if you could see them.

#### Hand of the Accord (`CR_ACCORD_CHAMPIONS`)

*Chapter 21 · Clerk-Superior Amadeus Fenwright, the Hall of Petitions (map 496) · rank 5 · 5 points · unlock `switch(160)`*

Answer one petition from every kingdom in a single day. Each is a battle. Each Warden who still speaks to you sends one.

**Quest log steps:** `ask`: Answer the eight kingdom petitions (postgame Warden rematch gauntlet). · `hand`: Receive the Hand of the Accord.

**Reward:** MASTERBALL; +5 pts. **Touches:** Postgame Warden's Gauntlet (S160).

**Scene `offer`** (event: `pf_quest_run(:CR_ACCORD_CHAMPIONS, :offer)`)

- **Clerk-Superior Fenwright** _(happy)_: Champion! The highest post-Festival rite of the Hall of Petitions is open: Hand of the Accord!
- **Clerk-Superior Fenwright** _(neutral)_: Eight consecutive exhibition bouts — one champion Warden representing each of Velmora's eight Trial Halls, healed cleanly between petitions. Ready to answer all eight?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_ACCORD_CHAMPIONS, :resolve)`)

- **CHOICE:** **Clerk-Superior Fenwright**: Step onto the Hall of Petitions floor for the 8-Kingdom Warden Gauntlet? (Full heal between bouts.)
  - > Answer all eight Kingdom Petitions!
    - **Clerk-Superior Fenwright** _(happy)_: Petition 1 — Elowen's Quiet Way: Warden Celestine!
    - [trainer battle] LEADER_CELESTINE Celestine (v98) on `:FLOWER_GARDEN`
      - on won:
        - [heal]
        - **Clerk-Superior Fenwright** _(happy)_: Petition 2 — Isenmar's Great Tally: Warden Anja!
        - [trainer battle] LEADER_ANJA Anja (v98) on `:FROZEN_LAKE`
          - on won:
            - [heal]
            - **Clerk-Superior Fenwright** _(happy)_: Petition 3 — Zenith's Prize Exchange: Warden Rook!
            - [trainer battle] LEADER_ROOK Rook (v98) on `:NEON_GRID`
              - on won:
                - [heal]
                - **Clerk-Superior Fenwright** _(happy)_: Petition 4 — Nadir's Deep Ledger: Warden Corvin!
                - [trainer battle] LEADER_CORVIN Corvin (v98) on `:CORROSIVE_MIRE`
                  - on won:
                    - [heal]
                    - **Clerk-Superior Fenwright** _(happy)_: Petition 5 — Ashkaar's Crucible: Warden Sigrun!
                    - [trainer battle] LEADER_SIGRUN Sigrun (v98) on `:DRAGONS_DEN`
                      - on won:
                        - [heal]
                        - **Clerk-Superior Fenwright** _(happy)_: Petition 6 — Ossaria's Rolls: Warden Sahar!
                        - [trainer battle] LEADER_SAHAR Sahar (v98) on `:DESERT`
                          - on won:
                            - [heal]
                            - **Clerk-Superior Fenwright** _(happy)_: Petition 7 — Antumbra's Speculum: Warden Ysolde!
                            - [trainer battle] LEADER_YSOLDE Ysolde (v98) on `:HOLLOW_CATHEDRAL`
                              - on won:
                                - [heal]
                                - **Clerk-Superior Fenwright** _(happy)_: Final Petition — Crownhaven's Accord: Warden Kaito!
                                - [trainer battle] LEADER_KAITO Kaito (v98) on `:PRISM_ARENA`
                                  - on won:
                                    - [quest step: hand]
                                    - [se]
                                    - **Clerk-Superior Fenwright** _(happy)_: EIGHT FOR EIGHT! Every kingdom hall stands on its feet! Take the Accord's Master Ball — you are officially Hand of the Accord!
                                    - [quest complete]
                                  - on lost:
                                    - **Clerk-Superior Fenwright** _(sad)_: Kaito held the final gate! Catch your breath and try the gauntlet again anytime.
                              - on lost:
                                - **Clerk-Superior Fenwright** _(sad)_: Ysolde's bells rang out! Heal up and re-enter anytime.
                          - on lost:
                            - **Clerk-Superior Fenwright** _(sad)_: Sahar's dunes held firm! Regroup and challenge again.
                      - on lost:
                        - **Clerk-Superior Fenwright** _(sad)_: Sigrun's dragons proved fierce! Return whenever you're ready.
                  - on lost:
                    - **Clerk-Superior Fenwright** _(sad)_: Corvin's mire bogged you down! Re-enter anytime.
              - on lost:
                - **Clerk-Superior Fenwright** _(sad)_: Rook shorted out that round! Try again anytime.
          - on lost:
            - **Clerk-Superior Fenwright** _(sad)_: Anja's frost held the floor! Warm up and challenge again.
      - on lost:
        - **Clerk-Superior Fenwright** _(sad)_: Celestine's opening petition took the win! Re-enter whenever you're ready.
  - > Let me prepare my Champion team first.
    - **Clerk-Superior Fenwright** _(neutral)_: All eight halls await your word, Champion.

**Scene `after`** (event: `pf_quest_run(:CR_ACCORD_CHAMPIONS, :after)`)

- **Clerk-Superior Fenwright** _(happy)_: Hand of the Accord — all eight kingdoms still trade stories of your single-day sweep!

#### The Meteor Champion (`CR_LIN`)

*Chapter 22 · a petition in a hand nobody recognises, Ferrow Lighthouse (map 105) · rank 4 · 5 points · unlock `switch(160)`*

A petition arrives from nowhere: 'Come back to where you landed.'

**Quest log steps:** `ask`: Go back to Ferrow's Landing lighthouse. · `fight`: She is waiting at the lamp.

**Reward:** ABILITYPATCH; +5 pts. **Touches:** CAMEOS.md #8 (FESTIVAL_LIN superboss).

**Scene `offer`** (event: `pf_quest_run(:CR_LIN, :offer)`)

- *An unsealed sheet of stiff black card sits beneath the Ferrow Lighthouse lamp: 'Come back to where you landed. Bring your real six. — L.'*
- **Lin** _(neutral)_: Took you long enough. Nice little region you pulled back from the brink — let's see if you actually earned the crown, or just got lucky.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_LIN, :resolve)`)

- **CHOICE:** **Lin**: Ready to face the Meteor Champion at Level 100 beneath the lighthouse lamp?
  - > Face Lin in battle!
    - [quest step: fight]
    - [trainer battle] FESTIVAL_LIN Lin (v1) on `:PRISM_ARENA`
      - on won:
        - **Lin** _(happy)_: ...Heh. Alright. Not lucky at all. Keep that edge — worlds like yours don't stay quiet for long.
        - *She flicks a gleaming Ability Patch cleanly into your palm and steps back into the lighthouse sea-mist.*
        - [quest complete]
      - on lost:
        - **Lin** _(neutral)_: That's it? Come back up the stairs when your team can actually take a hit.
  - > Give me a minute to check my team.
    - **Lin** _(neutral)_: Sure. The fog's nice up here anyway.

**Scene `after`** (event: `pf_quest_run(:CR_LIN, :after)`)

- **Lin** _(happy)_: Not many champions take a set off me on the first stairhead. See you in the next world.

#### Ruin Post-Game: The Unimprinted Remnant (`RUIN_CT_VEIL_REMNANT`)

*Chapter 22 · Your Reflection, Upper Crownhaven Cracked Mirror (Ruin Post-Game) (map 483) · rank 1 · 6 points · unlock `switch(160) && switch(265)`*

With Arceus's Ring shattered, something colorless still waits inside Crownhaven's cracked mirror.

**Quest log steps:** `accept`: Step up to the cracked mirror in Ruin Crownhaven. · `duel`: Defeat your Shadow Reflection and Distorted Giratina on an Inverted arena.

**Reward:** $50000, MASTERBALL, ABILITYPATCH x2; +6 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:RUIN_CT_VEIL_REMNANT, :offer)`)

- **Lento's reflection** _(neutral)_: Arceus's Convergence is sealed forever — you broke the Ring yourself. Only the mirror remembers what you paid.
- **Lento's reflection** _(happy)_: Care to test your Zero-Light world against the ghost that walked beside you from Ferrow's Landing?
- [quest accepted]
- [quest step: duel]

**Scene `resolve`** (event: `pf_quest_run(:RUIN_CT_VEIL_REMNANT, :resolve)`)

- [script]
- [battle]
- [script]
- [battle] Giratina Lv 98
  - on caught:
    - [continue: close]
  - on won:
    - [continue: close]
  - on lost:
    - *Distortion folds back into the mirror. It will wait for you.*

**Scene `close`** (event: `pf_quest_run(:RUIN_CT_VEIL_REMNANT, :close)`)

- **Lento's reflection** _(neutral)_: Seven crowns broken, even the Distortion bowed. There's nothing left above you now — only the quiet.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:RUIN_CT_VEIL_REMNANT, :after)`)

- **Lento's reflection** _(neutral)_: The cracked mirror shows only your face now. Zero Light, zero debts.

### The Registry

#### Crownhaven Encore (`PG_MELOETTA`)

*Chapter 22 · Dorian Pell, the Pell Playhouse stage door (Saltmere) (map 154) · rank 1 · 3 points · unlock `switch(160) && switch(270)`*

A gold playbill, in Dorian's hand: "She held back in Act One so you could shine, darling. Opening Night is hers."

**Quest log steps:** `playbill`: Take the gold playbill to Dorian. · `encore`: The Crownhaven Opera Hall: the Encore. · `bow`: Take a bow with Dorian.

**Reward:** MAGICALSEED x3; +3 pts. **Touches:** S271 PG_T1_MELOETTA; Gym 1's Meloetta, caught on her last bar.

**Scene `offer`** (event: `pf_quest_run(:PG_MELOETTA, :offer)`)

- **Dorian** _(happy)_: She held back in Act One so you could shine, darling. Opening Night is hers.
- **Dorian** _(neutral)_: The Opera Hall, Crownhaven. My troupe opens, she closes. Do wear something.
- [quest accepted]
- [quest step: encore]

**Scene `encore`** (event: `pf_quest_run(:PG_MELOETTA, :encore)`)

- [stage] The Crownhaven Opera Hall. The house is full. Standing Ovation before a note is sung.
- [script]
- [script]
- [battle] Meloetta "Prima Donna" Lv 85
  - on caught:
    - [continue: bow]
  - on won:
    - [continue: bow]
  - on lost:
    - *The curtain comes down early. She'll sing again tomorrow night.*

**Scene `bow`** (event: `pf_quest_run(:PG_MELOETTA, :bow)`)

- [quest step: bow]
- **Dorian** _(happy)_: Take her on tour, darling. The whole world is a stage now.
- [quest complete]

#### The Masks of Gloamwood (`PG_OGERPON`)

*Chapter 22 · Juno, the Bride Tree (the Bride Grove) (map 708) · rank 1 · 3 points · unlock `switch(160) && switch(270)`*

Juno, at the Bride Tree: three shapes at the border stones, and a small one that still watches the road.

**Quest log steps:** `ask`: Meet Juno at the Bride Tree. · `stones`: Lay the Loyal Three to rest at Elowen's three border stones. · `ogre`: The Bride Tree: the little ogre and its four masks. · `home`: Tell Juno.

**Reward:** PPMAX, JUNO+1; +3 pts. **Touches:** S272 PG_T1_OGERPON; Ogerpon joins the party only here (continuity fix 3).

**Scene `offer`** (event: `pf_quest_run(:PG_OGERPON, :offer)`)

- **Juno** _(neutral)_: They've been standing at the border stones for three hundred years being ashamed. Somebody should tell them it's over.
- [if `choice(:ch10_ogre) == :hesitate`]
  - [stage] Juno's reconciliation beat (Ch10 :hesitate) plays here first; its lines are the story team's.
- [quest accepted]
- [quest step: stones]

**Scene `stone_okidogi`** (event: `pf_quest_run(:PG_OGERPON, :stone_okidogi)`)

- [battle] Okidogi Lv 84
  - on caught:
    - [continue: stones_check]
  - on won:
    - [continue: stones_check]
  - on lost:
    - *It stands at the stone again. It isn't going anywhere.*

**Scene `stone_munkidori`** (event: `pf_quest_run(:PG_OGERPON, :stone_munkidori)`)

- [battle] Munkidori Lv 84
  - on caught:
    - [continue: stones_check]
  - on won:
    - [continue: stones_check]
  - on lost:
    - *It stands at the stone again. It isn't going anywhere.*

**Scene `stone_fezandipiti`** (event: `pf_quest_run(:PG_OGERPON, :stone_fezandipiti)`)

- [battle] Fezandipiti Lv 84
  - on caught:
    - [continue: stones_check]
  - on won:
    - [continue: stones_check]
  - on lost:
    - *It stands at the stone again. It isn't going anywhere.*

**Scene `stones_check`** (event: `pf_quest_run(:PG_OGERPON, :stones_check)`)

- [if `quest_flag(:SELF, :okidogi) && quest_flag(:SELF, :munkidori) && quest_flag(:SELF, :fezandipiti)`]
  - *All three border stones are quiet.*
  - [quest step: ogre]

**Scene `ogre`** (event: `pf_quest_run(:PG_OGERPON, :ogre)`)

- [script]
- [battle] Ogerpon Lv 88
  - on caught:
    - [quest step: home]
  - on won:
    - [quest step: home]
  - on lost:
    - *It pulls the mask back down and climbs the Bride Tree. It will come down again.*

**Scene `home`** (event: `pf_quest_run(:PG_OGERPON, :home)`)

- **Juno** _(happy)_: It chose. Good. Somebody in this garden should get to.
- [quest complete]

#### The Bitter Mochi Seal (`PG_PECHARUNT`)

*Chapter 22 · Mother Gutter, the Moon Market (Underveil) (map 423) · rank 1 · 3 points · unlock `switch(160) && switch(270)`*

A Sweetrot echo under the Moon Market. Wenlow's notes are the lead: his handwriting, all the way down the margin.

**Quest log steps:** `ask`: Ask at the Moon Market about the echo. · `tea`: Larch's kelp tea breaks the dormant shell. Ask Larch. · `seal`: The Lightless Deep: pour the tea. Seal it, or catch it. · `report`: Go back to the Moon Market.

**Reward:** BLACKSLUDGE, EXPCANDYXL x2; +3 pts. **Touches:** S273 PG_T1_PECHARUNT; the Lightless Deep's boss, back for one more.

**Scene `offer`** (event: `pf_quest_run(:PG_PECHARUNT, :offer)`)

- [if `flag(:CORVIN_FREED)`]
  - **Corvin** _(neutral)_: The boy kept notes. Of course he did. He'd read the book twice. There's an echo of it under the Market, dear, and his notes say what dissolves the shell.
- [else]
  - **Mother Gutter** _(neutral)_: The medic's boy left a notebook in my ledger. Says there's something sweet still breathing under my Market. Says what kills the shell. I can't read the last word.
- *The last word is "kelp".*
- [quest accepted]
- [quest step: tea]

**Scene `tea`** (event: `pf_quest_run(:PG_PECHARUNT, :tea)`)

- **Larch** _(smug)_: My tea. You want my tea. As a solvent.
- **Larch** _(neutral)_: ...It would work. Don't tell anyone it would work.
- [quest step: seal]

**Scene `seal`** (event: `pf_quest_run(:PG_PECHARUNT, :seal)`)

- *You pour Larch's kelp tea over the shell. It hisses. It smells exactly as it always has.*
- [battle] Pecharunt Lv 86
  - on caught:
    - [quest step: report]
  - on won:
    - *The shell closes over it, for good this time.*
    - [quest step: report]
  - on lost:
    - *It pulls the shell shut. There's tea left.*

**Scene `report`** (event: `pf_quest_run(:PG_PECHARUNT, :report)`)

- [if `flag(:CORVIN_FREED)`]
  - **Corvin** _(sad)_: Somebody has to turn the glass ones. He'd have wanted this one turned, too.
- [else]
  - **Mother Gutter** _(neutral)_: Then it's off my books. Leave the notebook. I'll keep it with the others.
- [quest complete]

#### The Stonesleep Braille (`PG_REGIS`)

*Chapter 22 · Sahar, the Stonesleep monolith (map 788) · rank 1 · 4 points · unlock `switch(160) && switch(270)`*

Sahar has read the whole monolith under Stonesleep. It isn't a warning.

**Quest log steps:** `ask`: Meet Sahar at the Stonesleep monolith. · `three`: Wake the three: rock in Stonesleep, ice in the Whalebone Vault, steel in Cogsworth's core. · `twins`: The twin chambers: the electromagnet in the Static Tunnels, the dragon-fang in the Wyrmscar. · `gigas`: The Aurelia Ruin Vault: the one the five were made to wake. · `report`: Tell Sahar.

**Reward:** ABILITYPATCH; +4 pts. **Touches:** S274 PG_T1_REGIS; six legends across Ossaria, Isenmar and Zenith.

**Scene `offer`** (event: `pf_quest_run(:PG_REGIS, :offer)`)

- **Sahar** _(neutral)_: The braille under Stonesleep. I read it the day the sky closed. It's an invitation.
- [quest accepted]
- [quest step: three]

**Scene `regirock`** (event: `pf_quest_run(:PG_REGIS, :regirock)`)

- [battle] Regirock Lv 84
  - on caught:
    - [continue: check]
  - on won:
    - [continue: check]
  - on lost:
    - *The dots go dark. They'll light again.*

**Scene `regice`** (event: `pf_quest_run(:PG_REGIS, :regice)`)

- [battle] Regice Lv 84
  - on caught:
    - [continue: check]
  - on won:
    - [continue: check]
  - on lost:
    - *The dots go dark. They'll light again.*

**Scene `registeel`** (event: `pf_quest_run(:PG_REGIS, :registeel)`)

- [battle] Registeel Lv 84
  - on caught:
    - [continue: check]
  - on won:
    - [continue: check]
  - on lost:
    - *The dots go dark. They'll light again.*

**Scene `regieleki`** (event: `pf_quest_run(:PG_REGIS, :regieleki)`)

- [battle] Regieleki Lv 86
  - on caught:
    - [continue: check]
  - on won:
    - [continue: check]
  - on lost:
    - *The dots go dark. They'll light again.*

**Scene `regidrago`** (event: `pf_quest_run(:PG_REGIS, :regidrago)`)

- [battle] Regidrago Lv 86
  - on caught:
    - [continue: check]
  - on won:
    - [continue: check]
  - on lost:
    - *The dots go dark. They'll light again.*

**Scene `check`** (event: `pf_quest_run(:PG_REGIS, :check)`)

- [if `quest_step(:SELF) == :three && quest_flag(:SELF, :rock) && quest_flag(:SELF, :ice) && quest_flag(:SELF, :steel)`]
  - *Far off, in two places at once, something answers.*
  - [quest step: twins]
- [if `quest_step(:SELF) == :twins && quest_flag(:SELF, :eleki) && quest_flag(:SELF, :drago)`]
  - *Five lights. Under Aurelia, a sixth door has been waiting for exactly five.*
  - [quest step: gigas]

**Scene `regigigas`** (event: `pf_quest_run(:PG_REGIS, :regigigas)`)

- [battle] Regigigas Lv 90
  - on caught:
    - [quest step: report]
  - on won:
    - [quest step: report]
  - on lost:
    - *It sits back down. It has waited longer than this.*

**Scene `report`** (event: `pf_quest_run(:PG_REGIS, :report)`)

- **Sahar** _(happy)_: The desert keeps everything. I'm glad it kept this for someone who'd knock first.
- [quest complete]

#### The Three Mirror Lakes (`PG_LAKES`)

*Chapter 22 · Archseer Dask and Ilsa, the Speculum (Lucent) (map 346) · rank 1 · 3 points · unlock `switch(160) && switch(270)`*

Three ripples on three lakes, with nothing under them. Dask and Ilsa heard them the same night.

**Quest log steps:** `ask`: Ask Dask and Ilsa at the Speculum. · `lakes`: Knowledge in Mirror Mere, Emotion in Lake Rime, Will in Lake Sallow. · `report`: Go back to the Speculum.

**Reward:** ELEMENTALSEED x3, ILSA+1; +3 pts. **Touches:** S275 PG_T1_LAKES.

**Scene `offer`** (event: `pf_quest_run(:PG_LAKES, :offer)`)

- **Dask** _(neutral)_: Three ripples. Knowledge, Emotion, Will. Lucent, Rime, Sallow.
- **Ilsa** _(neutral)_: They aren't thinking anything. That's how I know they're there.
- [quest accepted]
- [quest step: lakes]

**Scene `uxie`** (event: `pf_quest_run(:PG_LAKES, :uxie)`)

- [battle] Uxie Lv 84
  - on caught:
    - [continue: check]
  - on won:
    - [continue: check]
  - on lost:
    - *The lake goes flat. It will ripple again.*

**Scene `mesprit`** (event: `pf_quest_run(:PG_LAKES, :mesprit)`)

- [battle] Mesprit Lv 84
  - on caught:
    - [continue: check]
  - on won:
    - [continue: check]
  - on lost:
    - *The lake goes flat. It will ripple again.*

**Scene `azelf`** (event: `pf_quest_run(:PG_LAKES, :azelf)`)

- [battle] Azelf Lv 84
  - on caught:
    - [continue: check]
  - on won:
    - [continue: check]
  - on lost:
    - *The lake goes flat. It will ripple again.*

**Scene `check`** (event: `pf_quest_run(:PG_LAKES, :check)`)

- [if `quest_flag(:SELF, :uxie) && quest_flag(:SELF, :mesprit) && quest_flag(:SELF, :azelf)`]
  - *Three lakes, three mirrors, all of them still.*
  - [quest step: report]

**Scene `report`** (event: `pf_quest_run(:PG_LAKES, :report)`)

- **Ilsa** _(happy)_: Quiet. All three. I'd forgotten what the lakes sound like with nobody in them.
- [quest complete]

#### Project NULL, Unmasked (`PG_TYPENULL`)

*Chapter 22 · the sealed cradle, the Directorate Black Site (map 699) · rank 1 · 4 points · unlock `switch(160) && switch(270)`*

The Black Site's cradle is still sealed, and still powered. Something in it has been waiting for somebody to come back.

**Quest log steps:** `ask`: Go to the Black Site door. · `raid`: Through the automated security to the cradle. · `null`: Open the cradle. · `genesect`: The archive: the first prototype is awake. · `out`: Leave the Black Site.

**Reward:** ABILITYCAPSULE; +4 pts. **Touches:** S276 PG_T1_TYPENULL; Glass Horizon 3.1.

**Scene `offer`** (event: `pf_quest_run(:PG_TYPENULL, :offer)`)

- *The blast door hasn't been locked. Nobody expected anybody to want to come in.*
- [quest accepted]
- [quest step: raid]

**Scene `raid`** (event: `pf_quest_run(:PG_TYPENULL, :raid)`)

- [script]
- *The last shutter grinds up. The cradle room is very cold, and one light is still on.*
- [quest step: null]

**Scene `cradle`** (event: `pf_quest_run(:PG_TYPENULL, :cradle)`)

- *The cradle opens. It looks at your badge case first. Then at you.*
- [receive Typenull "Null" Lv 82]
- [quest step: genesect]

**Scene `archive`** (event: `pf_quest_run(:PG_TYPENULL, :archive)`)

- [battle] Genesect Lv 88
  - on caught:
    - [quest step: out]
  - on won:
    - *It powers down, at last, with nobody's hand on the switch.*
    - [quest step: out]
  - on lost:
    - *It resets. It has been resetting for years.*

**Scene `out`** (event: `pf_quest_run(:PG_TYPENULL, :out)`)

- [quest complete]

#### The Pit-Dojo Scrolls (`PG_KUBFU`)

*Chapter 22 · Kaito, the Iron Pit (Ironreach) (map 263) · rank 1 · 3 points · unlock `switch(160) && switch(270)`*

Kaito: "Five rounds. No items. You're the Champion; you can afford to lose."

**Quest log steps:** `ask`: Go down to the Iron Pit. · `pit`: Five rounds in the Iron Pit. No items. · `scrolls`: Kaito has something for whoever is still standing.

**Reward:** PPMAX; +3 pts. **Touches:** S277 PG_T1_KUBFU; Kubfu (gift) and both scroll towers.

**Scene `offer`** (event: `pf_quest_run(:PG_KUBFU, :offer)`)

- **Kaito** _(neutral)_: Five rounds. No items. You're the Champion; you can afford to lose.
- [quest accepted]
- [quest step: pit]

**Scene `pit`** (event: `pf_quest_run(:PG_KUBFU, :pit)`)

- [script]
- [trainer battle] LEADER_KAITO Kaito (v92) on `:COLOSSEUM`
  - on won:
    - [continue: scrolls]
  - on lost:
    - **Kaito** _(happy)_: Good. Now you know what round five feels like. Again, when you're ready.

**Scene `scrolls`** (event: `pf_quest_run(:PG_KUBFU, :scrolls)`)

- [quest step: scrolls]
- **Kaito** _(happy)_: A fist is a promise. This one hasn't made any yet. Teach it good ones.
- [receive Kubfu Lv 80]
- *Kaito marks two towers on your map: the Tide Tower on the Ebbmouth cliffs, the Shadow Tower in Underveil.*
- [quest complete]

#### Roamers, Guardians and Encores (`PG_ROAMERS`)

*Chapter 22 · the Wardens' pinned rumours, the Registry board (map 493) · rank 1 · 4 points · unlock `switch(160) && switch(270)`*

Eighteen columns of rumours, one legend or mythical tied to each Warden's kingdom. Settle eight and Larch will call the column filled.

**Quest log steps:** `rumours`: Follow the Wardens' rumours (each legend's place is on its pin). · `report`: Tell Larch.

**Reward:** MASTERBALL; +4 pts. **Touches:** S278 PG_T1_ROAMERS; map events call pf_registry_roamer(:SPECIES); clears at 8 settled (Registry::ROAMERS_NEEDED).

**Scene `offer`** (event: `pf_quest_run(:PG_ROAMERS, :offer)`)

- **Larch** _(neutral)_: Eighteen columns of rumours pinned by every Warden in Velmora. Settle eight of the roaming legends and I'll sign off the Master Ball grant.
- [quest accepted]
- [quest step: rumours]

**Scene `check`** (event: `pf_quest_run(:PG_ROAMERS, :check)`)

- [if `flag(:PG_T1_ROAMERS)`]
  - **Larch** _(happy)_: Eight columns settled — and the field notes are immaculate. Take the Master Ball.
  - [quest complete]
- [else]
  - **Larch** _(neutral)_: Follow the pinned pins across the kingdoms. Any eight roaming legends settled will fill the ledger.

**Scene `after`** (event: `pf_quest_run(:PG_ROAMERS, :after)`)

- **Larch** _(happy)_: The roaming ledger is complete. Velmora's legends know your footsteps now.

#### The Eleven Bleed Rifts (`PG_UBS`)

*Chapter 22 · Ysolde, Gravenmoor (map 380) · rank 1 · 4 points · unlock `switch(279)`*

Ysolde: "The Glass is mending. Slowly. Things are getting through while it does."

**Quest log steps:** `rifts`: Close the ten kingdom rifts. · `last`: The last rift.

**Reward:** BEASTBALL x5, EXPCANDYXL x3; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_UBS, :offer)`)

- [script]
- **Ysolde** _(neutral)_: Walk softly, \PN. My Chandelure's violet flame keeps leaning east — the Glass is mending slowly, and stray things from beyond the sky are slipping through the hairline seams while it knits.
- **Ysolde** _(sad)_: Althea used to say a fresh scar itches before it heals. If we leave these rifts open, frightened Ultra Beasts will tear right back into the kingdoms. Will you help me close all eleven?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_UBS, :resolve)`)

- [if `event_mon(:PG_NIHILEGO) != :caught && event_mon(:PG_NIHILEGO) != :joined && event_mon(:PG_NIHILEGO) != :won`]
  - [script]
  - **Ysolde** _(neutral)_: Hold fast — the Cathedral Glass just trembled! Pale tendrils are pulling straight through the Bleed seam — Nihilego!
  - [script]
- [battle] Nihilego Lv 92
  - on caught:
    - *The resonance settles cleanly — NIHILEGO chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_POIPOLE) != :caught && event_mon(:PG_POIPOLE) != :joined && event_mon(:PG_POIPOLE) != :won`]
  - **Ysolde** _(surprised)_: Wait — one eleventh rift still shimmers, and Chandelure's flame went warm gold instead of cold! Something bright and curious is peeking out with ink on its claws — Poipole!
  - [script]
- [battle] Poipole Lv 92
  - on caught:
    - *The resonance settles cleanly — POIPOLE chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- **Ysolde** _(happy)_: All eleven seams are sealed clean, and the Cathedral lantern finally burns straight upward again.
- **Ysolde** _(happy)_: Take these Beast Balls and candies, \PN. The Glass holds steady tonight — and Althea would have smiled to see how gently you mended it.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_UBS, :after)`)

- **Ysolde** _(happy)_: Not a single draft through Gravenmoor's windows tonight. Chandelure's flame hasn't flickered once since we closed the eleventh rift.

#### Guardians of the Shardfall (`PG_TAPUS`)

*Chapter 22 · Edda, the Shardfall Isles ferry (map 905) · rank 1 · 4 points · unlock `switch(279)`*

The quarantine's first islands. Edda's ferry runs there now.

**Quest log steps:** `ruins`: The four compass ruins of the Shardfall Isles.

**Reward:** TERRAINEXTENDER, PPMAX; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_TAPUS, :offer)`)

- [script]
- **Edda** _(happy)_: All aboard, Champion! The quarantine buoy's off the Shardfall Isles at last, and my Lapras has been nudging the Dovetail's starboard hull all morning waiting for open water.
- **Edda** _(neutral)_: Four compass monoliths sit out past the reef — and four island guardians started ringing their stone bells the night Velmora's sky cleared. Ready to answer 'em, sprog?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_TAPUS, :resolve)`)

- [if `event_mon(:PG_TAPUKOKO) != :caught && event_mon(:PG_TAPUKOKO) != :joined && event_mon(:PG_TAPUKOKO) != :won`]
  - [se]
  - **Edda** _(surprised)_: East Monolith first — hear that dry thunder crack right off my brass rail? Tapu Koko's come down to test your nerve!
  - [script]
- [battle] Tapukoko Lv 92
  - on caught:
    - *The resonance settles cleanly — TAPUKOKO chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_TAPULELE) != :caught && event_mon(:PG_TAPULELE) != :joined && event_mon(:PG_TAPULELE) != :won`]
  - **Edda** _(neutral)_: North Monolith — luminous pink scales are drifting clear over the cliffside! Keep your footing against Tapu Lele!
  - [script]
- [battle] Tapulele Lv 92
  - on caught:
    - *The resonance settles cleanly — TAPULELE chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_TAPUBULU) != :caught && event_mon(:PG_TAPUBULU) != :joined && event_mon(:PG_TAPUBULU) != :won`]
  - **Edda** _(happy)_: South Monolith — feel the whole cove thump under your boots? That wooden bell's Tapu Bulu waking the grove!
  - [script]
- [battle] Tapubulu Lv 92
  - on caught:
    - *The resonance settles cleanly — TAPUBULU chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_TAPUFINI) != :caught && event_mon(:PG_TAPUFINI) != :joined && event_mon(:PG_TAPUFINI) != :won`]
  - [se]
  - **Edda** _(neutral)_: West Monolith, last watch — silver sea-mist curling right off the tide pools, same way the Lapras sang in Hallow Strait. Tapu Fini rises!
  - [script]
- [battle] Tapufini Lv 92
  - on caught:
    - *The resonance settles cleanly — TAPUFINI chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [script]
- **Edda** _(happy)_: Four compass monoliths answered, and not a single storm-cloud left over the reef! Even Lapras sang three long notes off the stern for that.
- **Edda** _(happy)_: Take this Terrain Extender and PP Max from the captain's chest, sprog — the Shardfall Isles are officially open water again.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_TAPUS, :after)`)

- **Edda** _(happy)_: My ferry runs the Shardfall crossing every clear morning now. Four monoliths stand quiet, and the sea-mist smells sweet again.

#### The Four Cursed Stakes of Aurelius (`PG_RUIN_QUARTET`)

*Chapter 22 · Sahar and Celestine, the Hall of Unearthing (Duneholt) (map 200) · rank 1 · 4 points · unlock `switch(279)`*

The Gilded King's four curses, buried in four kingdoms' shrines under sixteen stakes.

**Quest log steps:** `stakes`: Pull the sixteen stakes. · `shrines`: The four shrines.

**Reward:** ABILITYPATCH, EXPCANDYXL x3; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_RUIN_QUARTET, :offer)`)

- [script]
- **Sahar** _(deadpan)_: Sixteen iron stakes hammered into four kingdoms by King Aurelius's scribes — my Claydol has been rotating counter-clockwise above the Duneholt ledger all week just looking at the rubbings.
- [script]
- **Celestine** _(neutral)_: You know I cannot speak an untruth, \PN — only phrase kindly. Four old curses still dream beneath Elowen, Isenmar, Ossaria, and Ashkaar, and Sylveon's ribbons tremble whenever their chords drift south.
- **Sahar** _(neutral)_: Unseal the shrines with us and settle Aurelius's old grievances properly, so no king's spite outlives him.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_RUIN_QUARTET, :resolve)`)

- [if `event_mon(:PG_WOCHIEN) != :caught && event_mon(:PG_WOCHIEN) != :joined && event_mon(:PG_WOCHIEN) != :won`]
  - **Sahar** _(neutral)_: First shrine — Elowen's mossy tablets are clattering awake in the roots. Hold your ground against Wo-Chien!
  - [script]
- [battle] Wochien Lv 93
  - on caught:
    - *The resonance settles cleanly — WOCHIEN chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_CHIENPAO) != :caught && event_mon(:PG_CHIENPAO) != :joined && event_mon(:PG_CHIENPAO) != :won`]
  - [se]
  - **Celestine** _(sad)_: Second shrine — a blade of Isenmar's old bitterness leaps white across the glacier. Answer Chien-Pao cleanly!
  - [script]
- [battle] Chienpao Lv 93
  - on caught:
    - *The resonance settles cleanly — CHIENPAO chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_TINGLU) != :caught && event_mon(:PG_TINGLU) != :joined && event_mon(:PG_TINGLU) != :won`]
  - **Sahar** _(deadpan)_: Third shrine — Ossaria's buried bronze vessel groans under the sand. Knock politely, then brace for Ting-Lu!
  - [script]
- [battle] Tinglu Lv 93
  - on caught:
    - *The resonance settles cleanly — TINGLU chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_CHIYU) != :caught && event_mon(:PG_CHIYU) != :joined && event_mon(:PG_CHIYU) != :won`]
  - **Celestine** _(surprised)_: Fourth shrine — Ashkaar's four lacquered beads ignite blue! Sing true against Chi-Yu's jealousy!
  - [script]
- [battle] Chiyu Lv 93
  - on caught:
    - *The resonance settles cleanly — CHIYU chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- **Sahar** _(happy)_: Four shrines unsealed, four grudges laid cleanly to rest. Aurelius's long shadow is finally off my dunes.
- **Celestine** _(happy)_: Sylveon's ribbons have gone utterly still. Take this Ability Patch and candies, Champion — Velmora sleeps lighter tonight for your grace.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_RUIN_QUARTET, :after)`)

- **Sahar** _(happy)_: All four vaults are logged, aired out, and curse-free. First time in ten years Claydol's hovered straight without wobbling.

#### Prism Echoes (`PG_PARADOX`)

*Chapter 22 · Larch, the Shardfall deep crater (map 905) · rank 1 · 4 points · unlock `switch(279)`*

Where the Bleed made echoes of the past and the future.

**Quest log steps:** `crater`: The deep crater of the Shardfall Isles.

**Reward:** BOOSTERENERGY x2, EXPCANDYXL x3; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_PARADOX, :offer)`)

- **Larch** _(surprised)_: Hold my thermos — no, don't drink it, that's double-steeped kelp tea and you'll need your wits! Look into the Shardfall deep crater through my fogged spectacles!
- **Larch** _(neutral)_: When the Bleed pulled back, it left two living echoes curled at the bottom of the tidal basin — one out of an impossibly ancient past, one humming from a sleek future far beyond our clocks.
- **Larch** _(smug)_: Your team's already tilting its heads at the mist. Shall we record both anomalies before my notebook pages warp?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_PARADOX, :resolve)`)

- [if `event_mon(:PG_WALKINGWAKE) != :caught && event_mon(:PG_WALKINGWAKE) != :joined && event_mon(:PG_WALKINGWAKE) != :won`]
  - [se]
  - **Larch** _(shocked)_: Good heavens — look at the crater water parting under clawed feet! A primordial echo walking straight across the tide — Walking Wake!
  - [script]
- [battle] Walkingwake Lv 94
  - on caught:
    - *The resonance settles cleanly — WALKINGWAKE chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_IRONLEAVES) != :caught && event_mon(:PG_IRONLEAVES) != :joined && event_mon(:PG_IRONLEAVES) != :won`]
  - [se]
  - **Larch** _(surprised)_: And answering from the far future — clean plasma blades humming without a trace of Directorate static! Steady now — Iron Leaves!
  - [script]
- [battle] Ironleaves Lv 94
  - on caught:
    - *The resonance settles cleanly — IRONLEAVES chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- **Larch** _(happy)_: Extraordinary! Past and future reconciled in a single afternoon — and not one drop of kelp tea spilled on my sleeve!
- **Larch** _(smug)_: Take these Booster Energies and candies, \PN. Wait until the other professors read the footnote on this one.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_PARADOX, :after)`)

- **Larch** _(happy)_: The Shardfall crater's tide is plain salt water again, and my field monograph is already forty pages past its deadline.

#### Crown of the Hoarwood (`PG_CALYREX`)

*Chapter 22 · Anja and Ysolde, the Great Tally (Rimeholt) (map 306) · rank 1 · 4 points · unlock `switch(279) && map_built(701) && map_built(760)`*

Anja and Ysolde's winter legend: two steeds and a king who lost his harvest.

**Quest log steps:** `steeds`: Tame both steeds: the white in the Hoarwood, the black in the Obsidian Barrows. · `king`: Bring the steeds' trail back to the Hoarwood's old harvest field, and unite the Harvest King.

**Reward:** REINSOFUNITY; +4 pts. **Touches:** S284 PG_T2_CALYREX; the card waits until the Hoarwood (701) and the Obsidian Barrows (760) are built.

**Scene `offer`** (event: `pf_quest_run(:PG_CALYREX, :offer)`)

- **Anja** _(neutral)_: There's a song older than the Whale song. Isenmar children don't learn it any more.
- **Ysolde** _(neutral)_: Gravenmoor's children do. We sing it at the barrows. It's the same song with the other half.
- **Anja** _(neutral)_: A king who fed the north, and two horses who carried him. One white as the Hoarwood in January.
- **Ysolde** _(neutral)_: One black as the inside of a barrow. He lost them, and then he lost the harvest, and then he lost himself.
- **Anja** _(neutral)_: The Glass is open. Things that went to sleep are waking. If the horses are back, he'll come looking.
- **CHOICE:** Follow the winter legend?
  - > I'll find the steeds.
    - [quest accepted]
    - **Ysolde** _(neutral)_: The black one is in my barrows. Be kind to it. It's been alone a long time.
    - **Anja** _(neutral)_: The white one is in the Hoarwood. Be quick with it. It isn't.
  - > Not yet.
    - **Anja** _(neutral)_: Legends keep.

**Scene `glastrier`** (event: `pf_quest_run(:PG_CALYREX, :glastrier)`)

- [stage] Frost runs out across the snow in a straight line, and a white horse the size of a sled-team stands at the end of it, breathing ice.
- [battle] Glastrier Lv 93
  - on caught:
    - [continue: steed_done]
  - on won:
    - [continue: steed_done]
  - on lost:
    - *The white horse turns and walks away into the trees, leaving no prints. It'll be back.*

**Scene `spectrier`** (event: `pf_quest_run(:PG_CALYREX, :spectrier)`)

- [stage] Something black moves between the barrow-stones without touching the ground. Its mane is a cold blue fire.
- [battle] Spectrier Lv 93
  - on caught:
    - [continue: steed_done]
  - on won:
    - [continue: steed_done]
  - on lost:
    - *The black horse is gone. The barrow-stones hum where it stood.*

**Scene `steed_done`** (event: `pf_quest_run(:PG_CALYREX, :steed_done)`)

- [if `quest_flag(:SELF, :white) && quest_flag(:SELF, :black)`]
  - *Far off, north, something like a harvest bell rings once in the Hoarwood.*
  - [quest step: king]

**Scene `king`** (event: `pf_quest_run(:PG_CALYREX, :king)`)

- [stage] In the Hoarwood's old harvest field, under the snow, a small figure with a great head like a turnip-crown sits on a stone and looks at you.
- [battle] Calyrex Lv 93
  - on caught:
    - [continue: crowned]
  - on won:
    - [continue: crowned]
  - on lost:
    - *The small king closes his eyes. He has waited centuries. He can wait for you.*

**Scene `crowned`** (event: `pf_quest_run(:PG_CALYREX, :crowned)`)

- *Where the king sat, there's a bridle of old braided grass and silver, still warm.*
- [quest complete]

#### The Thawed Sea and the Deep Seams (`PG_WEATHER_TRIO`)

*Chapter 22 · Anja and Sahar, the Whalebone Keep ice vault (map 308) · rank 1 · 5 points · unlock `switch(160) && switch(285)`*

Kyogre and Groudon, awake and unbound. Anja and Sahar were there the first time.

**Quest log steps:** `sea`: Kyogre, in the Vault Depths below the ice vault. · `seams`: Groudon, in the Undersands. · `sky`: The Skyreach summit.

**Reward:** +5 pts. **Touches:** S286 PG_T3_WEATHER; Kyogre in the Vault Depths (318); Groudon (783) and the summit wait on their maps.

**Scene `offer`** (event: `pf_quest_run(:PG_WEATHER_TRIO, :offer)`)

- **Anja** _(neutral)_: It came back. Not to the harbour. Here, under my brother's floor, in the meltwater.
- **Anja** _(sad)_: I hear it breathing at night. The whole Keep does. Nobody says so.
- **Anja** _(neutral)_: It isn't anybody's now. Not the Plate's, not the lake's. If it's going to be anybody's, I'd rather it was yours.
- **CHOICE:** Go down to the meltwater?
  - > I'll go down.
    - [quest accepted]
    - **Anja** _(neutral)_: Through the south arch, all the way down. Don't walk on the grey.
  - > Not yet.
    - **Anja** _(neutral)_: It's not going anywhere. That's rather the problem.

**Scene `sea`** (event: `pf_quest_run(:PG_WEATHER_TRIO, :sea)`)

- [stage] The Abyssal Basin under the Vault Depths is black and warm. Then an eye opens in it, blue and gold, and it knows you.
- [battle] Kyogre Lv 95
  - on caught:
    - [continue: sea_done]
  - on won:
    - [continue: sea_done]
  - on lost:
    - *The water closes over the eye like a lid. It'll come up again.*

**Scene `sea_done`** (event: `pf_quest_run(:PG_WEATHER_TRIO, :sea_done)`)

- [quest step: seams]
- **Anja** _(neutral)_: Sahar will want to know. She was in the sand when the other one woke. The Undersands, she said.

**Scene `seams`** (event: `pf_quest_run(:PG_WEATHER_TRIO, :seams)`)

- **Sahar** _(neutral)_: The Undersands are warm again. Not warm. Hot. Something is turning over down there.
- [battle] Groudon Lv 95
  - on caught:
    - [quest step: sky]
  - on won:
    - [quest step: sky]
  - on lost:
    - *The sand goes still. Sahar says it always does, just before.*

**Scene `sky`** (event: `pf_quest_run(:PG_WEATHER_TRIO, :sky)`)

- [stage] The top of Skyreach. The wind stops, all at once, and something long and green comes down out of a clear sky to see who woke the other two.
- [battle] Rayquaza Lv 98
  - on caught:
    - [quest complete]
  - on won:
    - [quest complete]
  - on lost:
    - *It goes back up. The wind comes back. It'll come down again.*

#### Ideals, Truth and the Husk (`PG_TAO_TRIO`)

*Chapter 22 · Rook and Sigrun, the Stormwatch Spire roof (map 746) · rank 1 · 5 points · unlock `switch(285)`*

Zekrom over Zenith. Reshiram chose Sigrun, so Sigrun tests you first.

**Quest log steps:** `ideals`: Zekrom. · `truth`: Sigrun, then Reshiram. · `husk`: The Frostfang core.

**Reward:** DNASPLICERS, PPMAX x2; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_TAO_TRIO, :offer)`)

- [script]
- **Rook** _(happy)_: No cameras, no sponsor banners — just my Rotom popping blue sparks off Stormwatch Spire's lightning rods and Tamsin's emerald stitch holding up against the gale! Zekrom's circling the roof, \PN.
- [script]
- **Sigrun** _(neutral)_: And down in the Wyrmscar, Reshiram's white flame woke my Salamence out of a dead sleep — nearly scorched my flatbread right off the hearth. Truth and ideals are both awake across Velmora.
- **Sigrun** _(happy)_: Face Zekrom, face Reshiram, and walk into the Frostfang core to meet the frozen husk that waited for both. Earn the DNA Splicers honestly.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_TAO_TRIO, :resolve)`)

- [if `event_mon(:PG_ZEKROM) != :caught && event_mon(:PG_ZEKROM) != :joined && event_mon(:PG_ZEKROM) != :won`]
  - [se]
  - **Rook** _(happy)_: Spire roof first — Rotom's hair would be standing up if it had any! Show Zekrom what your ideals look like without a single Lattice chain!
  - [script]
- [battle] Zekrom Lv 95
  - on caught:
    - *The resonance settles cleanly — ZEKROM chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_RESHIRAM) != :caught && event_mon(:PG_RESHIRAM) != :joined && event_mon(:PG_RESHIRAM) != :won`]
  - [script]
  - **Sigrun** _(neutral)_: Wyrmscar basalt — Salamence just tucked its wings and bowed. Speak true and stand your ground as Reshiram spreads its white wings!
  - [script]
- [battle] Reshiram Lv 95
  - on caught:
    - *The resonance settles cleanly — RESHIRAM chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_KYUREM) != :caught && event_mon(:PG_KYUREM) != :joined && event_mon(:PG_KYUREM) != :won`]
  - [se]
  - **Sigrun** _(sad)_: Frostfang core... rime's creeping over my boots. Here waits the hollow third that lost both halves — Kyurem!
  - [script]
- [battle] Kyurem Lv 98
  - on caught:
    - *The resonance settles cleanly — KYUREM chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- **Rook** _(happy)_: Unreal! You actually stood toe-to-toe with thunder, fire, and glacier frost without blinking once! Wait till I Rotom-letter Tamsin about that last clash!
- **Sigrun** _(happy)_: Truth, ideals, and the frozen husk — weighed and found worthy. Take the DNA Splicers and these PP Maxes, Champion.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_TAO_TRIO, :after)`)

- **Sigrun** _(happy)_: Stormwatch roof is quiet, Wyrmscar's embers burn clean, and Salamence finally got its flatbread in peace.

#### The Distortion Core (`PG_GIRATINA`)

*Chapter 22 · Archseer Dask, Vigil's Grave Glass (map 910) · rank 1 · 5 points · unlock `switch(285) && switch(268)`*

Dask: "The wound in its side. It never closed. Go and see it. Don't look back on the way in."

**Quest log steps:** `core`: Walk the inverted labyrinth. · `wound`: Giratina, guarding the hole it can't mend.

**Reward:** GRISEOUSCORE, ABILITYPATCH; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_GIRATINA, :offer)`)

- **Dask** _(neutral)_: Hold still by the threshold of Vigil's Grave Glass. Look up at the ceiling — your own shadow is already walking upside-down above your boots.
- **Dask** _(sad)_: Every Bleed rift in Velmora bled from a single wound that never properly closed. Giratina waits inside the Distortion Core — not as a tyrant, only as a guardian over a tear it could not stitch alone.
- **Dask** _(neutral)_: Remember Antumbra's one rule as you step across the mirror-line: do not look back on the way in.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_GIRATINA, :resolve)`)

- [if `event_mon(:PG_GIRATINA) != :caught && event_mon(:PG_GIRATINA) != :joined && event_mon(:PG_GIRATINA) != :won`]
  - [se]
  - **Dask** _(neutral)_: Gravity has turned sideways — step forward with both eyes ahead! Giratina Origin uncoils across the last wound!
  - [script]
- [battle] Giratina Lv 98
  - on caught:
    - *The resonance settles cleanly — GIRATINA chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- **Dask** _(happy)_: Listen... the hairline fracture behind the mirror just drew shut without a sound. No more Bleed rifts will open across Velmora.
- **Dask** _(neutral)_: Take the Griseous Core and this Ability Patch. Even the dark side of the glass knows a steady hand when it meets one.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_GIRATINA, :after)`)

- **Dask** _(happy)_: Vigil's Grave Glass reflects right-side-up for the first time in three hundred years. Walk lightly, Champion.

#### The Order (`PG_ZYGARDE`)

*Chapter 22 · Ilsa, Harlan's plinth (the Basilica garden) (map 483) · rank 1 · 5 points · unlock `switch(285)`*

The Cell on the plinth, and every other Cell in Velmora.

**Quest log steps:** `cells`: Gather the Cells from all seven kingdoms. · `order`: Harlan's plinth.

**Reward:** ABILITYPATCH, EXPCANDYXL x4; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_ZYGARDE, :offer)`)

- [script]
- **Ilsa** _(happy)_: Notice anything missing, \PN? No earmuffs today — and my Hatterene isn't bristling once. It's the first time this garden has ever been quiet for me.
- **Ilsa** _(neutral)_: Every green Cell across all seven kingdoms has been drifting onto Harlan's plinth since dawn. He left his ring here so they'd know where to come.
- **Ilsa** _(neutral)_: He held them together for ten years on his own, and he never once told anybody it was heavy. Stand beside me. Show them somebody else can take a turn.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_ZYGARDE, :resolve)`)

- [if `event_mon(:PG_ZYGARDE) != :caught && event_mon(:PG_ZYGARDE) != :joined && event_mon(:PG_ZYGARDE) != :won`]
  - [se]
  - **Ilsa** _(surprised)_: Every Cell answered at once — green light pouring straight across the flagstones! Zygarde Complete rises to meet you!
  - [script]
- [battle] Zygarde Lv 98 (POWERCONSTRUCT)
  - on caught:
    - *The resonance settles cleanly — ZYGARDE chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- **Ilsa** _(happy)_: Not a single voice in the garden is frightened. Hatterene just leaned its brim on my shoulder.
- **Ilsa** _(happy)_: Harlan will pretend he isn't pleased. Then he'll ask what you fed it. Take this Ability Patch and these candies, \PN, before I get sentimental in front of a hat.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_ZYGARDE, :after)`)

- **Ilsa** _(happy)_: The plinth's warm in the afternoon sun, and I've read four chapters out here without earmuffs.

#### Echoes of Distant Worlds (`PG_BOX_LEGENDS`)

*Chapter 22 · Larch, the Registry board (map 493) · rank 1 · 5 points · unlock `switch(285)`*

Three sets of things that were never Velmora's: Creation and Life, Light and Crown, Tera and Apex.

**Quest log steps:** `creation`: Creation and Life. · `light`: Light and Crown. · `apex`: Tera and Apex.

**Reward:** ADAMANTCRYSTAL, LUSTROUSGLOBE, PPMAX x2; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_BOX_LEGENDS, :offer)`)

- **Larch** _(panic)_: Don't set your teacup down on the Registry counter — the porcelain's been rattling in three-four time since breakfast! Look at my watch: the second hand's ticking backward!
- **Larch** _(neutral)_: Three echoes from distant worlds lingered past the Convergence — ripples of Time, Space, and starving Prism light drawn straight toward the open sky over Velmora.
- **Larch** _(smug)_: If anyone can steady three visiting myths without breaking my Spire floorboards, it's the rookie who wandered off Edda's ferry and asked me which way was north. Ready?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_BOX_LEGENDS, :resolve)`)

- [if `event_mon(:PG_DIALGA) != :caught && event_mon(:PG_DIALGA) != :joined && event_mon(:PG_DIALGA) != :won`]
  - [se]
  - **Larch** _(surprised)_: First anomaly — every crystal pendulum in the cavern just froze mid-swing! Steady your breath before Dialga!
  - [script]
- [battle] Dialga Lv 98
  - on caught:
    - *The resonance settles cleanly — DIALGA chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_PALKIA) != :caught && event_mon(:PG_PALKIA) != :joined && event_mon(:PG_PALKIA) != :won`]
  - [se]
  - **Larch** _(surprised)_: Second anomaly — the horizon folded inward like wet parchment over the tide! Stand firm against Palkia!
  - [script]
- [battle] Palkia Lv 98
  - on caught:
    - *The resonance settles cleanly — PALKIA chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [if `event_mon(:PG_NECROZMA) != :caught && event_mon(:PG_NECROZMA) != :joined && event_mon(:PG_NECROZMA) != :won`]
  - [se]
  - **Larch** _(sad)_: Final anomaly — poor thing's drinking every stray beam off the altar out of pure hunger. Answer Necrozma with honest light!
  - [script]
- [battle] Necrozma Lv 98
  - on caught:
    - *The resonance settles cleanly — NECROZMA chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- **Larch** _(happy)_: Time ticking forward, horizon flat, prism light clear — and my watch agrees with the Spire clock again!
- **Larch** _(happy)_: Take the Adamant Crystal, Lustrous Globe, and these PP Maxes, \PN. You've just handed Velmora's scholars a century of clean footnotes.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_BOX_LEGENDS, :after)`)

- **Larch** _(smug)_: Spire teacups haven't rattled once all afternoon. Now if only Dorian would stop trying to rename my Registry 'The Grand Tour'.

#### What Was Lent (`PG_ARCEUS`)

*Chapter 22 · the eighteen Wardens, the Prism Arena (map 491) · rank 1 · 5 points · unlock `switch(285) && switch(267) && !switch(265)`*

On the Ring, the eighteen Wardens stand at the pylons, empty-handed, because they want to see.

**Quest log steps:** `ring`: Stand on the Ring.

**Reward:** MASTERBALL, ABILITYPATCH x2; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_ARCEUS, :offer)`)

- [script]
- **Kaito** _(neutral)_: Look around the Ring, \PN. All eighteen of us, one to a pylon, and empty-handed. Lucario's standing steady beside my knee, no iron gate between us.
- [script]
- **Juno** _(happy)_: Sweetpea's petals finally caught the autumn breeze right on the flagstones! And look at Dorian's Meloetta humming the opening pitch — the exact note the Octave tune to!
- **Corvin** _(neutral)_: Wenlow is at the rail with his bandage tin, in case anybody faints. It'll be him. Go on, \PN. Show the sky what this country grew into.
- **Celestine** _(happy)_: Eighteen chords ring free without a single chain or lie. Step onto the Ring, Champion. Arceus is listening.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_ARCEUS, :resolve)`)

- [if `event_mon(:PG_ARCEUS) != :caught && event_mon(:PG_ARCEUS) != :joined && event_mon(:PG_ARCEUS) != :won`]
  - [se]
  - [script]
  - **Ilsa** _(happy)_: Every pylon just answered in pure harmony — zero static, zero fear! Arceus descends onto the Prism Arena to test the Champion of Velmora!
  - [script]
- [battle] Arceus Lv 100
  - on caught:
    - *The resonance settles cleanly — ARCEUS chose to walk beside you!*
  - on won:
    - *The resonance calms as the clash concludes.*
  - on lost:
    - *It withdraws into the rift — regroup and challenge again whenever you're ready.*
    - [script]
- [se]
- [script]
- **Sigrun** _(happy)_: Every dragon in Wyrmrest heard that chord clear across the strait! Not a chain in sight — Arceus lowered its head and chose your side of its own free will!
- **Dorian** _(happy)_: Standing ovation across seven kingdoms, darling! Take this Master Ball and Ability Patches from all eighteen Wardens — the whole world is yours to walk now.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_ARCEUS, :after)`)

- **Kaito** _(happy)_: Eighteen empty pylons, one open sky, and your footing never shook once. Proud to call you Champion, \PN.

#### Episode 1: The Open Harbor (`PG_EP1`)

*Chapter 22 · Dorian,  (map 491) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Crownhaven's opera opens tonight without a censor. Dorian kept you a seat.

**Quest log steps:** `s1`: Crownhaven's opera opens tonight without a censor. Dorian kept you a seat. · `s2`: Elowen's border stones are humming. Juno is on the Ferrymen's Mile. · `s3`: Brass shavings lead from the border stones to the Bride Grove. · `s4`: Black mochi is seeping up under the Moon Market. Find Corvin there. · `s5`: Sail with Captain Astrid from Ferrow's pier to Breakwater Reach. · `s6`: Professor Larch is unpacking on Breakwater Reach's terrace.

**Reward:** $20000, BOTTLECAP x2; +3 pts. **Touches:** [:POSTGAME].

#### Episode 2: Braille & Mirrors (`PG_EP2`)

*Chapter 22 · Mila,  (map 788) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

The Braille at Stonesleep is warm to the touch. Try the west chamber.

**Quest log steps:** `s1`: The Braille at Stonesleep is warm to the touch. Try the west chamber. · `s2`: Copper wire runs on through Stonesleep. Calista is after the titans. · `s3`: Two younger titans keep Stonesleep's last vault shut. · `s4`: Three mirror lakes stopped reflecting the sky. Ilsa is in the Speculum. · `s5`: Cross the Shatterglass Causeway, north out of Breakwater Reach. · `s6`: Someone in an obsidian cloak is waiting on the causeway's north bridge.

**Reward:** $20000, ABILITYCAPSULE, BOTTLECAP x2; +3 pts. **Touches:** [:POSTGAME].

#### Episode 3: Null & Iron Scrolls (`PG_EP3`)

*Chapter 22 · Roman,  (map 699) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

The bulkhead at the old Black Site has blown. Roman is going in.

**Quest log steps:** `s1`: The bulkhead at the old Black Site has blown. Roman is going in. · `s2`: Quorum demolition is coming through the Black Site's archive wall. · `s3`: Kaito has opened the Iron Pit: five rounds, one after another. · `s4`: Three horned silhouettes went down the old mine shafts. Ask Kaito. · `s5`: Dax is back at the Iron Pit, with a crew. Roman wants you beside him. · `s6`: Maren wants everyone at Driftwood Bastion. The clues fit together.

**Reward:** $25000, PPMAX x2, BOTTLECAP x3; +3 pts. **Touches:** [:POSTGAME].

#### Episode 4: Wings Over Hallow Strait (`PG_EP4`)

*Chapter 22 · Odessa,  (map 900) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Three winged gales broke out over the peaks. Odessa is at Hallow Strait.

**Quest log steps:** `s1`: Three winged gales broke out over the peaks. Odessa is at Hallow Strait. · `s2`: A Quorum siphon barge lies in Hallow Strait. Astrid means to board it. · `s3`: Marisol is at Tide-Vault Shoals. Something is sheltering in the deep. · `s4`: The water churned white between Tide-Vault's reef bridges. · `s5`: Four altars, four Guardians. Captain Edda sails to the Shardfall Isles. · `s6`: Kellen's flagship has dropped anchor off the Shardfall Isles.

**Reward:** $25000, ABILITYPATCH; +3 pts. **Touches:** [:POSTGAME].

#### Episode 5: Canopy & Moon (`PG_EP5`)

*Chapter 22 · Ysolde,  (map 768) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Half the Dreaming Quarter hasn't woken since midnight. Find Ysolde.

**Quest log steps:** `s1`: Half the Dreaming Quarter hasn't woken since midnight. Find Ysolde. · `s2`: Someone is laughing in the Dreaming Quarter's square. It isn't a dream. · `s3`: Something is mending the Gloamwood. Celestine is under its canopy. · `s4`: Rings are opening out of thin air in the Moon Market. Nyx saw one. · `s5`: Mireya has walked into the Gloamwood alone. · `s6`: An old harvest crown is stirring in the Hoarwood.

**Reward:** $30000, GOLDBOTTLECAP; +3 pts. **Touches:** [:POSTGAME].

#### Episode 6: Tempest & Ember (`PG_EP6`)

*Chapter 22 · Rook,  (map 742) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Three beasts are running the old circuit. Rook is at Mirror Mere.

**Quest log steps:** `s1`: Three beasts are running the old circuit. Rook is at Mirror Mere. · `s2`: Quorum ice-breakers have rammed the shelf at the Whalebone Vault. · `s3`: Drills have gone through Cinderhorn's vent wall. Brann needs a hand. · `s4`: Dust is climbing out of the Undersands. Dax is trying to wake it. · `s5`: Sea and earth woke on one day. Climb to Skyreach's summit. · `s6`: Falk is on Ashen Atoll's obsidian bridge. He asked for you by name. · `s7`: Four disaster seals have cracked. Ask in Duneholt's bazaar.

**Reward:** $30000, ABILITYPATCH, PPMAX x3; +3 pts. **Touches:** [:POSTGAME].

#### Episode 7: Truth, Ideals & Starfall (`PG_EP7`)

*Chapter 22 · Tamsin,  (map 973) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Five Wardens each found something quiet. Tamsin is at Driftwood Bastion.

**Quest log steps:** `s1`: Five Wardens each found something quiet. Tamsin is at Driftwood Bastion. · `s2`: Black lightning and white fire over Stormwatch. Rook is on the roof. · `s3`: One last Quorum officer is holding Stormwatch's roof. · `s4`: Climb Starfall Observatory, north of Driftwood Bastion. · `s5`: Seven rifts hang over Starfall Observatory. Larch is watching them. · `s6`: Mireya is on Starfall's astrolabe ring. She has a question for you. · `s7`: Professor Larch wants you on Breakwater Reach, before the Vault.

**Reward:** $40000, GOLDBOTTLECAP, BEASTBALL x10; +3 pts. **Touches:** [:POSTGAME].

#### Episode 8: The Unfiled Vault (`PG_EP8`)

*Chapter 22 · Harlan,  (map 491) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Orin Vey asked for a parole hearing, at the Prism Arena in Crownhaven.

**Quest log steps:** `s1`: Orin Vey asked for a parole hearing, at the Prism Arena in Crownhaven. · `s2`: The Unfiled Vault, under Ashen Atoll. Two Envoys hold the first chamber. · `s3`: The Vault's second chamber. Mireya walks it with you. · `s4`: Falk's core tore a way through to Antumbra. Something is looking back. · `s5`: The Vault's third chamber. Falk is at the console. · `s6`: Four Cores, one guardian. Harlan is keeping watch in Upper Crownhaven.

**Reward:** $40000, ABILITYPATCH, GOLDBOTTLECAP; +3 pts. **Touches:** [:POSTGAME].

#### Episode 9: The Nineteenth Dais (`PG_EP9`)

*Chapter 22 · Reid,  (map 491) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Five challengers want the Champion's title. The Prism Arena, Crownhaven.

**Quest log steps:** `s1`: Five challengers want the Champion's title. The Prism Arena, Crownhaven. · `s2`: Falk's last auditors have locked the sky-bridge north of Starfall. · `s3`: The Nineteenth Dais. Every Warden in Velmora is on the outer ring. · `s4`: Falk stands under the black spire with the Null-Crown. · `s5`: Something came down onto the golden sunburst, of its own free will. · `s6`: Sunset at Ferrow's Landing. Everyone is on the quay.

**Reward:** $100000, GOLDBOTTLECAP x2; +3 pts. **Touches:** [:POSTGAME].

#### The Living Atlas (`PG_CHAIN_ATLAS`)

*Chapter 22 · Professor Larch,  (map 970) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Fill 150 pages of the Living Atlas, then see Professor Larch on Breakwater Reach.

**Quest log steps:** `p1`: Fill 150 pages of the Living Atlas, then see Professor Larch on Breakwater Reach. · `p2`: Fill 300 pages of the Living Atlas. · `p3`: Fill 500 pages of the Living Atlas. · `p4`: Fill all 900 pages of the Living Atlas.

**Reward:** +3 pts. **Touches:** [:POSTGAME].

#### The Unfiled Ledger (`PG_CHAIN_LEDGER`)

*Chapter 22 · Broker Maren,  (map 973) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Falk's first siphon cache is humming under Lumen's Lowlight. Break it.

**Quest log steps:** `p1`: Falk's first siphon cache is humming under Lumen's Lowlight. Break it. · `p2`: The second cache is anchored under the coral at Tide-Vault Shoals. Sink it. · `p3`: The third taps the furnaces in the old Slag-Vault. Shut it down. · `p4`: The Master Relay is on Ashen Atoll's west shelf. Without it, Falk's Null-Crown loses a barrier.

**Reward:** +3 pts. **Touches:** [:POSTGAME].

#### The Seven Hearths (`PG_CHAIN_HEARTHS`)

*Chapter 22 · Marisol,  (map 140) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

Saltmere's breakwater crew needs three lengths of salvaged timber.

**Quest log steps:** `p1`: Saltmere's breakwater crew needs three lengths of salvaged timber. · `p2`: Mirefen's clinic needs three bundles of bog-herbs. · `p3`: Three jammed valves are choking Duneholt's east well. · `p4`: Four invitations to the gala at Crownhaven's opera.

**Reward:** +3 pts. **Touches:** [:POSTGAME].

#### The Quiet Vigil (`PG_CHAIN_VIGIL`)

*Chapter 22 · Harlan,  (map 970) · rank 1 · 3 points · unlock `switch(160) && switch(270) && !switch(265)`*

The first Zygarde Core: the cliff road by Breakwater Reach.

**Quest log steps:** `p1`: The first Zygarde Core: the cliff road by Breakwater Reach. · `p2`: The second Core: the basalt arches of the Ironway. · `p3`: The third Core: the roots of the Gloamwood. · `p4`: The fourth Core: Crownhaven's open terrace.

**Reward:** +3 pts. **Touches:** [:POSTGAME].
