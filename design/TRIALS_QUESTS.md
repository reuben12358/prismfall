# TRIALS_QUESTS — every Trial quest, and the full script of the implemented ones

> **Generated** by `ruby tools/trials_docs.rb` from `plugins/Prismfall Trials/1xx_*.rb`. Edit the plugin data, not this file.
> Design of the institutions, ranks and boards: `design/TRIALS.md`. Event Pokémon: `design/EVENT_POKEMON.md`.
> Map IDs are current `maps.json` IDs (names change; IDs don't). Chapters and order follow SPINE Revision 14.
> **Status:** *wired* = scenes written and testable (map events in `design/TRIAL_EVENTS.yaml`); *designed* = `:stub`, off the boards until wired.

**160 quests** (159 wired, 1 designed) across 9 Trials.

| Trial | Quests | Wired |
|---|---|---|
| The Quiet Way (Elowen) | 39 | 39 |
| The Tally (Isenmar) | 15 | 15 |
| The Prize Exchange (Zenith) | 19 | 18 |
| The Gutter Book (Nadir) | 15 | 15 |
| The Trial by Flames (Ashkaar) | 16 | 16 |
| The Rolls of Unearthing (Ossaria) | 15 | 15 |
| The Rite of Reflection (Antumbra) | 11 | 11 |
| The Hall of Petitions (Crownhaven) | 11 | 11 |
| The Registry (Velmora) | 19 | 19 |

## Part 1. Catalogue

### The Quiet Way — Elowen

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Two Unlisted** `EL_STOWAWAYS` | 0 | `` | the woman with the crate · the deck of the Dovetail (the last ferry) (109) | ★ · 5 | On the last ferry, a passenger's crate squeaks. Twice. In harmony. She would be grateful if nobody mentioned it to customs. | ORANBERRY x2; +2 pts | the Prologue's NULL scan: the crate went through the gate with you, and the gate saw nothing in either | wired |
| **Song of the Hallow Strait** `SQ_LAPRAS_SONG` | 0 | `badges >= 0` | Captain Edda · Ferrow's Landing Pier (100) | ★ · 6 | Listen to the fog-guiding Lapras pod beside the Dovetail pier with Captain Edda. | PEARL, MYSTICWATER; +1 pts |  | wired |
| **Ines's Travel Trunk** `SQ_INES_TRUNK` | 0 | `badges >= 0` | Professor Larch · Tidewatch Research Station (103) | ★ · 8 | Unpack your mother's travel trunk in Tidewatch's spare bunk and examine the faded Choir ticket inside. | SOOTHEBELL; +1 pts |  | wired |
| **The First Lesson** `EL_FIRST_LESSON` | 1 | `switch(103)` | Brother Teasel · the wayshrine by the Accord plaque (100) | ★ · 5 | Do one kind thing in Ferrow's Landing that nobody asked you to do. Then go back to Brother Teasel. | ORANBERRY x2; silent: RES+1; +2 pts | Resonance (Harmony +1 for keeping quiet); starts the realm-wide Quiet Deeds tally | wired |
| **The Tart Thief** `EL_TART_THIEF` | 1 | `switch(103)` | Wenna Hale · the tart stall on the quay (100) | ★ · 7 | Someone keeps stealing Wenna Hale's bramble tarts. Brother Teasel's note on the lantern: "The thief is hungry, not wicked." | $200, ORANBERRY x3; told: KESTREL-1; +2 pts | Kestrel bond (+1 if you split the evidence, -1 if you tell on him) | wired |
| **The Scarecrow Walks** `EL_SCARECROW` | 1 | `switch(103)` | Coll Hale · the Hale farmhouse (523) | ★ · 9 | Coll Hale's scarecrow keeps moving to a different field. Coll did not build a scarecrow. | spooked: $300; spared: MIRACLESEED, RES+1; +2 pts | Resonance (Harmony +1 if you leave it be); the Sudowoodo can be caught after Badge 2 | wired |
| **Master of Nothing** `EL_MASTER_OF_NOTHING` | 1 | `switch(101) && switch(103)` | the Dockmaster · the Dockmaster's House (107) | ★ · 6 | The Dockmaster wants to close the Dovetail's ledger properly. Something is still aboard. | POTION x2; +2 pts | none (a quiet one); the Wattrel joins you in Ebbmouth after Badge 3 | wired |
| **Stance of the Belt** `CB_KAITO_1` | 1 | `badges >= 0` | Warden Kaito · Accord Proving Ring (111) | ★ · 16 | Train with Warden Kaito and his veteran Sawk before sunset to learn why Sawk ties its belt tight before every spar. | EXPCANDYS x3, BLACKBELT; +2 pts |  | wired |
| **Orchard Troop** `PD_MANKEY_ORCHARD` | 1 | `badges >= 8` | Orchard Hand · Windfall Row (521) | ★ · 14 | Calm a furious wild Mankey troop agitated by a Meridian Lattice hum along Hale's Bramble. | PECHABERRY x5, Mankey Lv 14 (DEFIANT); +2 pts |  | wired |
| **The Last Plank** `EL_LAST_PLANK` | 2 | `badges >= 12` | the lantern rope (Brother Teasel's hand) · the empty ferry berth (100) | ★ · 26 | Every morning a Timburr carries a plank down to the empty berth and nails it in. Every night the tide takes it. Teasel's note: "Help it finish." | POTION x2; +2 pts | none; a Fighting type only after Dorian's badge (Badge 2 post-Reboot: no Fighting answer before Dorian) | wired |
| **The Tide-Pool Feud** `EL_TIDE_POOL_FEUD` | 2 | `badges >= 1` | Dobbs the shell-gatherer · the shell-gatherers' steps on Lacecliff Walk (527) | ★ · 26 | A Crabrawler and a Clobbopus have been fighting over one rock for three days. The shell-gatherers can't reach the pools. | SUPERPOTION x2; +2 pts | none; the side you help punches open a sea-cave under the cliff (flag :sea_cave, items inside) | wired |
| **The Borrowed Lanterns** `EL_LANTERNS` | 2 | `switch(103)` | Sister Hollin · the Saltmere Lantern House (140) | ★ · 12 | The theatre district keeps 'borrowing' the Lantern House's lanterns as props. Five are missing before the Night of Floating. | SILKSCARF; left_one: $400, RES+1; +3 pts | Resonance (Harmony +1 if you leave the stagehand her lantern) | wired |
| **A Hole in the Sky** `EL_PAINT_LOFT` | 2 | `badges >= 1 && switch(108)` | Marguerite Fane · the Lantern Theatre paint loft (145) | ★ · 13 | The Mourner walked straight through the Pageant's painted sky. The scene-painter needs a new backdrop, and a second opinion. | +1 pts | the colours you pick decide the Smeargle's moves (Water/Ice, Ghost, Fairy or Ground coverage); Brush joins you in EL_BRUSH_COMES_HOME (12 badges: Smeargle is A-band, Act IV) | wired |
| **The Sound of Saltmere** `EL_SOUND_OF_SALTMERE` | 2 | `badges >= 12; after EL_LANTERNS` | Sister Hollin · the Saltmere Lantern House (140) | ★ · 14 | A koan: find the sound Saltmere makes when nobody is performing. | +3 pts | Resonance (Harmony +1) | wired |
| **The Orchard Sings** `EL_GLASS_FOAL` | 2 | `badges >= 1 && switch(105)` | Brother Teasel · the Ferrow's Landing wayshrine (100) | ★ · 15 | Since your badge, folk on the orchard lane hear chiming at night, like hooves on glass. | MOONSTONE; +3 pts | Resonance (Harmony +1 if you approach slowly) | wired |
| **The Crown in the Sand** `EL_SAND_CROWN` | 2 | `badges >= 1 && switch(108)` | the sand-sculptor · the sand Crown on Marram Down (528) | ★ · 18 | Since the Pageant went grey, someone walks out from Saltmere and kicks down the sand Crown on Marram Down every night. Every morning it's back, taller. The sculptor didn't rebuild it. | TM54; centrepiece: STARDUST x2, RES+1; +3 pts | the Pageant hijack (Ch2 key event): Saltmere's anger at the Sovereign; Resonance (Harmony +1 if you leave the Sandygast to be the Crown) | wired |
| **Two Seats on the Breakwater** `CB_JUNO_KESTREL_1` | 2 | `badges >= 0` | Juno · Saltmere Harbour (140) | ★ · 26 | Mediate Juno and Kestrel's first twilight clash over Saltmere's harbor lanterns. | EXPCANDYM x2, JUNO+1; +2 pts |  | wired |
| **The Velvet Rag** `PD_MIMIKYU_CURTAIN` | 2 | `badges >= 0` | Playhouse Seamstress · Saltmere Playhouse Lane (140) | ★ · 28 | Help a lonely Thistledown Mimikyu mend a velvet theatre-cloak out of Dorian's scrap curtain. | SPELLTAG; +2 pts |  | wired |
| **Three Loyal, Three Knots** `EL_THREE_KNOTS` | 3 | `badges >= 1` | Mother Aldreth · the Briarwick Lantern House (120) | ★ · 16 | A pilgrimage: re-tie the silk knots at the three wayshrines of the Loyal Three, and answer what each shrine asks. | MAGICALSEED x2; +3 pts | Lore seed for the Loyal Three / Ogerpon arc (story/04_ACT_I, Elowen legendary arc) | wired |
| **The Horn and the Pincer** `EL_HORN_AND_PINCER` | 3 | `badges >= 2` | the lantern rope (no one signed it) · the sap tree on the old trail, Gossamer Wood (524) | ★ · 19 | Two great Bug Pokémon are fighting over the sap tree on the old trail. The trail has been blocked for a week. | HONEY x2; +2 pts | none; the one you help clears a shortcut (Heracross tears a silk wall, Pinsir crushes a log) | wired |
| **The Silkthief** `EL_SILKTHIEF` | 3 | `badges >= 2` | Hett · the Weavers' Guildhall (123) | ★★ · 20 | Somebody is stealing finished silk straight off the drying racks at night. Hett has a theory, and it has eight legs. | $800; guardian: SILVERPOWDER, RES+1; +3 pts | Resonance (Harmony +1 if you leave the Spidops guarding the moths); Briarwick's moth tally board | wired |
| **The Moss Hymn** `EL_OCTAVE_MOSS` | 3 | `badges >= 1` | Lyra of the Octave · under the Lantern House tree, Briarwick; the moss-stone in Gossamer Wood (524) (120) | ★ · 18 | A singer of the Octave has been singing to her Eevee for three days. It will not come down from the moss-stone in Gossamer Wood. | $800, BIGROOT; +3 pts | The Octave: Lyra (1 of 8 in gym order) | wired |
| **The Note Under the Glass** `EL_MATRIARCH_HUM` | 3 | `switch(107) && badges >= 8` | Mother Aldreth · the Briarwick Lantern House (126) | ★ · 23 | Since the Glass Matriarch fell, Mother Aldreth's lantern-loom hums at night. One note, from the direction of Cocoonfall Hollow. | EXPCANDYM x2; +3 pts | the Glass Matriarch (Ch3 key event) and :ch2_matriarch: a soothed Matriarch's last cocoon hatches to you; a silenced one's is afraid of you | wired |
| **Someone Apologising to Bugs** `EL_SHELLY` | 3 | `badges >= 2` | Mother Aldreth · the Briarwick Lantern House (120) | ★★ · 21 | A stranger with pink hair is lost in the Gossamer Deepwood, apologising to the Bug Pokemon. The spirits of the wood are uneasy. **Twist:** Board pointer to CAMEOS.md 'Lost in the Gossamer'. The cameo event on 525 calls Prismfall.cameo_battle(:FESTIVAL_SHELLY, "Shelly", 1, double: true); the Trials plugin completes this quest when that fight is won (no map change needed). | +3 pts | Ledger cameo record (FESTIVAL_SHELLY); CAMEOS.md #1. Her Deepwood event gives Silver Powder and her TM; the quest completes when she is beaten (CAMEO_QUESTS, the :prismfall_cameo_beaten handler) | wired |
| **The Moth's Weight** `CB_TAMSIN_1` | 3 | `badges >= 1` | Warden Tamsin · Briarwick (120) | ★ · 32 | Help Warden Tamsin sort her grandmother's heirloom loom patterns without tearing the silk. | SILKSCARF; +2 pts |  | wired |
| **Frost-Dew Cluster** `PD_SNOM_FROSTLOOM` | 3 | `badges >= 1` | Woodland Forager · Gossamer Wood (524) | ★ · 30 | Rescue a shivering Snom cluster feeding on crystalline frost-dew at the edge of the Glasswood. | NEVERMELTICE, Snom Lv 26 (ICESCALES); +2 pts |  | wired |
| **The Rehearsal** `EL_REHEARSAL` | 4 | `badges >= 2 && var(102) >= 4` | Sister Maelon · the Half-Tally, Frostwick (573) | ★★ · 20 | Off the Frostflat Causeway, a stretch of road replays five seconds of a wagon crash, over and over. Something out there is practising a tragedy. | SPELLTAG; +3 pts | Resonance (Harmony +1) | wired |
| **Bracken Comes In** `EL_DROVERS_BELL` | 4 | `badges >= 8 && var(102) >= 4` | the old drover · the Wolfsrime, by the cold kiln (579) | ★ · 21 | Every autumn the old drover's da rang the bell on the Wolfsrime to call his dog in off the fell. The last autumn, Bracken never came. Something still answers the bell. | TM65; +2 pts (+1 The Tally) | borderland (Elowen + Isenmar points); the Wolfsrime's den and bell (map builder 14's lines) | wired |
| **The Humming Lamp** `EL_LAMP_LENS` | 5 | `badges >= 3` | Hesper Vane · the Ferrow Lighthouse lamp room (106) | ★ · 23 | A paper lantern from the lighthouse: 'THE LAMP HUMS. MAKE IT STOP. - H.V.' | AMPHAROSITE; +1 pts | Kestrel's family: Morwen set the stone; it hums for the PC. | wired |
| **Gerald** `EL_GERALD` | 10 | `badges >= 8 && switch(126)` | the Queen's Keeper of Small Creatures · the Royal Chase (682) | ★★★ · 44 | Queen Maelis's named Scatterbugs have escaped into the Royal Chase. Each one has a personality file. Gerald's is four pages long. | SHINYSTONE, Scatterbug "Gerald" Lv 40 (COMPOUNDEYES); +3 pts | Elowen Crown favour (flavour); Queen Maelis comedy | wired |
| **The Rootward Wake** `EL_ROOTWARD_WAKE` | 10 | `badges >= 8` | a Rootward laundress · the Rootward slums, Verdance (296) | ★★★ · 44 | In Verdance nothing rots, so nothing is ever properly buried. The Rootward wants one funeral done right. | CLEANSETAG, TM20, RES+1; +3 pts | Resonance; Rowan's theme ('everything that grows must be allowed to die') | wired |
| **What the Bride Tree Hears** `EL_EVER_BLOOM` | 10 | `badges >= 8 && switch(125)` | Juno · the Heartgarden, Verdance (294) | ★★★ · 46 | Juno wants to know whether her Aunt Elin can still hear her. The Quiet Way says the Root carries voices. Juno says she'd like proof. | Floette "Ever-Bloom" Lv 44 (FLOWERVEIL), JUNO+2; +4 pts | Juno bond (+2); Elin / Homecoming foreshadowing | wired |
| **The Bride Tree's Heart** `EL_BRIDE_TREE_HEART` | 11 | `badges >= 9` | Juno Hale · the Heartgarden, Verdance, under the Bride Tree (after J3) (294) | ★ ·  | Juno is waiting under the Bride Tree. | VENUSAURITE; +0 pts | Sets up J4: the Grass Warden's ring won't answer Juno yet (it does by the Festival: her Mega Gardevoir). | wired |
| **Something Bigger to Paint** `EL_BRUSH_COMES_HOME` | 14 | `badges >= 12 && quest_done(:EL_PAINT_LOFT); after EL_PAINT_LOFT` | Marguerite Fane · the Lantern Theatre paint loft (after A Hole in the Sky, 12 badges) (145) | ★ ·  | Marguerite says Brush has finished the Pageant's sets. | +0 pts | Gives Brush the Smeargle with the palette chosen in A Hole in the Sky | wired |
| **The Doll Who Waited** `EL_DOLL_WHO_WAITED` | 16 | `badges >= 14` | A doll in the attic · Thistledown Manor attic (547) | ★ · 68 | A lantern with a child's scrawl: 'SOMETHING KNOCKS IN THE THISTLEDOWN ATTIC. IT WANTS ITS BUTTONS.' | BANETTITE, GHOSTIUMZ; +2 pts |  | wired |
| **The Old Pincer** `EL_OLD_PINCER` | 18 | `badges >= 16` | the Woodward · the Woodward's Hut, Gossamer Wood; the fight is in the Gossamer Heartwood (526) | ★★ · 86 | A lantern from the Woodward: 'THE OLD PINCER HAS TAKEN THE HEARTWOOD SAP. BRING SOMEONE STRONG.' | PINSIRITE; +3 pts |  | wired |
| **Encore** `EL_ENCORE` | 18 | `badges >= 16` | Dorian Pell · the Grand Stage, Pell Playhouse, Saltmere (154) | ★ · 80 | A gilt-edged lantern: 'ONE NIGHT ONLY. THE PLAYHOUSE REQUIRES A STAR. - D.P.' | LOPUNNITE, NORMALIUMZ; +2 pts |  | wired |
| **The Twilight Cloister** `EL_TWILIGHT_CLOISTER` | 18 | `badges >= 16` | the Abbess · the Twilight Cloister, Gloaming (440) | ★★★★★ · 78 | The last trial of the Quiet Way: walk the dusk-chapels from end to end without saying anything at all. **Twist:** Every chapel stages a scene that begs a response (a child asks the way, a Thornguard insults you, a ghost of someone you failed). Each choice list has a silent option, worded differently each time. Speaking costs nothing but resets you to the first chapel. Celestine watches from the eighth and finally speaks to you as herself. | MAGICALSEED x3; +5 pts | Resonance (Harmony +2); unlocks the Quiet Way's Evergreen rank | wired |
| **Ruin Contract: Snuff the Dusk Lanterns** `RUIN_CT_MOTH_ASH` | 18 | `ruin_route` | Ash Broker · Gloaming Shadow Arch (Act V Ruin) (440) | ★ · 87 | Snuff the ward-lanterns protecting Gloaming's perimeter so Bleed floods the canopy. | $22000, CHOICESCARF, SILVERPOWDER; +5 pts |  | wired |

### The Tally — Isenmar

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Two Hearths, One Pot** `IS_TWO_HEARTHS` | 4 | `badges >= 2 && var(102) >= 4` | Brenna and Sigvald · the Two Hearths inn, Frostwick (573) | ★ · 16 | The Two Hearths has two fireplaces, two cooks and one cooking contest that has lasted nineteen years. Both cooks want you to fetch their secret ingredient. | HONEY x3, LAVACOOKIE x2; one_pot: RARECANDY; +2 pts (+2 The Quiet Way) | Joint Trial (Elowen + Isenmar points); WORLD.md's Frostwick sidequest 'The Two Hearths' | wired |
| **The Oathbound Parcel** `IS_OATH_PARCEL` | 4 | `badges >= 2 && var(102) >= 4` | Ingrith · the Half-Tally, Frostwick (573) | ★ · 17 | Carry a sealed oath-parcel from Frostwick to the Net Loft in Ebbmouth. In Isenmar a carried oath is not opened. Not ever. | $500; +3 pts | Isenmar 'oath' flavour: opening it costs a Trial point and earns you a very rude verse | wired |
| **A Deed for the Skald** `IS_SKALDS_SAGA` | 4 | `badges >= 2 && var(102) >= 4` | Bersi Gullsong · the Ebbmouth Net Loft (160) | ★ · 19 | The Ebb Guild feast is tonight and Bersi has no new saga. He needs a deed. Any deed. He'll handle the exaggerating. | MYSTICWATER; bully: MARISOL+1; tall_tale: POTION; +2 pts | Marisol bond (+1 for flattening Gorm, who she can't touch because he's Guild) | wired |
| **The Egg Thief of Gullcry** `IS_EGG_THIEF` | 4 | `badges >= 3 && var(102) >= 4` | Old Asta · the egg-gatherers' hut on the Gullcry Cliffs (561) | ★★ · 24 | Something is taking eggs off the Gullcry ledges. Old Asta wants it stopped. Then she wants it stopped harder. | $1000; let_go: EXPCANDYM x2, RES+1; +3 pts | Resonance (Harmony +1 if you let the Bombirdier keep its route) | wired |
| **The Drowned Note** `IS_OCTAVE_DROWNED_NOTE` | 4 | `badges >= 2 && var(102) >= 4` | Aria of the Octave · the river steps, Ebbmouth; the Mill Quay wheel (167) (160) | ★ · 22 | A singer's Vaporeon melted into the Ebb when the river stuttered and hasn't come out. She can still hear it, sometimes. | $1200, SHELLBELL; +3 pts | The Octave: Aria (2 of 8 in gym order); a verse on the Tally Mast | wired |
| **The Bandage Tin** `CB_WENLOW_DOCKS` | 4 | `badges >= 2` | Wenlow · Ebbmouth Harbour (160) | ★★ · 36 | Help 17-year-old dock-medic Wenlow treat injured Pelipper after the Ebb river stalls. | HYPERPOTION x3, FULLHEAL x2; +2 pts |  | wired |
| **The Stalled Pod** `PD_WAILMER_TIDE` | 4 | `badges >= 2` | Harbour Pilot · Ebbmouth Sluice (160) | ★★ · 36 | Guide a stranded playful Wailmer pod back past the stalled Ebbmouth sluice. | LUREBALL x3, Wailmer Lv 32 (WATERVEIL); +2 pts |  | wired |
| **The Names in Holmsby** `IS_EBB_HOLLOW` | 5 | `badges >= 3` | the fisher at the Veil · the Bleed Veil on the Reedholms' south bank (580) | ★ · 25 | In AF 296 the Ebb lifted itself off its bed over Holmsby and never put itself down. Everyone walked out under it. Their names are still cut on the village's boundary stones, under the Bleed, and the Tally has never counted them. | EXPCANDYM x2, BIGPEARL; +3 pts | the Bleed's reach (Ch5's key event is the Lowlight's wound; this is an old scar of the same kind); the Tally Mast at Ebbmouth | wired |
| **The White Stag** `IS_WHITE_STAG` | 11 | `badges >= 9` | the lodge-keeper · Snowbriar (710) | ★★ · 48 | A white stag has been seen in the royal hunting woods. Elowen law says it's the Crown's. The trappers say it's nobody's. | $4000; +3 pts | Elowen vs Isenmar clan rights | wired |
| **The Harpoon Rite** `IS_HARPOON_RITE` | 11 | `badges >= 9 && var(132) >= 7` | Old Halla Brinesdottir · the Great Tally, Rimeholt (306) | ★★★ · 50 | Every Harpooner earns the rank by facing the Old Bull on the ice. The Old Bull is a Cetitan. It has never once been harpooned. **Twist:** Boss Cetitan (3 bars) on :FROZEN_LAKE; the field cracks to :WATER_SURFACE at bar 2. Nobody harpoons it: the rite is to stand your ground. Win and it slaps the ice twice and swims under you (no catch). The calf that follows it out joins you (EVENT IS_CETODDLE). | NEVERMELTICE; +4 pts | Opens after the court (story/30_SCRIPT_CH11.md, the Tally board); the calf joins you (EVENT IS_CETODDLE) | wired |
| **Eleven Years at One Hole** `IS_ELEVEN_YEARS` | 11 | `badges >= 9 && var(132) >= 7` | Old Torstein · the ice-fishing flats, Rimeholt (300) | ★ · 47 | Old Torstein has fished one ice-hole for eleven years waiting for a single bite. He has not noticed he is sitting on an Avalugg. **Twist:** You fish his hole; a Tatsugiri has been nibbling the bait for eleven years without ever taking the hook. When Torstein stands up to cheer, his 'seat' stands up too. Reward: the Tatsugiri. | Tatsugiri Lv 48 (COMMANDER); +2 pts | 15_COMEDY Isenmar bit; opens after the court (story/30_SCRIPT_CH11.md) | wired |
| **The Sinking Quarter** `IS_SINKING_QUARTER` | 11 | `switch(128)` | a net-mender of Net Row · the Sinking Quarter, Rimeholt (309) | ★★★ · 52 | After the Thaw, the lower town is going under. Three families won't leave without their boat, their grandmother and their Lapras, in that order. | EXPCANDYL x2; +4 pts | Refugee arc (S168 ISENMAR_MARTIAL_LAW); Thane / Anja politics | wired |
| **The Hearth in the Whiteout** `IS_YUKI_HEARTH` | 11 | `badges >= 9` | Rimeholt Guide · Rimeholt Snowfield (300) | ★★★ · 62 | Investigate the Froslass Yuki-onna myth on Lake Rime — discovering a grieving spirit freezing footprints only to steer travellers away from thin crevasses. | DAWNSTONE, ICYROCK; +3 pts |  | wired |
| **The Saga of the Glass Dunes** `IS_SAGA_OF_THE_ICE` | 15 | `badges >= 13` | Bersi Gullsong · Skaldfast (921) | ★★★★★ · 70 | Bersi wants to sing the war. Truthfully, for once. He needs a witness who stood on the glass. | Lapras "Saga" Lv 45 (WATERABSORB); +5 pts | War choices (war_climax / war_terms): the saga's words follow what you chose | wired |
| **The Causeway Matriarch** `IS_CAUSEWAY_MATRIARCH` | 18 | `badges >= 16` | the Matriarch · the Frostflat Causeway at low tide (560) | ★ · 78 | A Kangaskhan the size of a hut has taken the Frostflat Causeway. | KANGASKHANITE; +3 pts |  | wired |

### The Prize Exchange — Zenith

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Form 7-B** `ZE_FORM_7B` | 1 | `switch(103)` | Grant Kiosk P-3NNY · the Quarantine Customs Hall, Ferrow's Landing (108) | ★ · 5 | CALL FOR PROPOSALS #0001: DISPOSAL OF UNCLAIMED LIVESTOCK, CRATE 7-B. BOUNTY: $500. | disposed: $500, MERIDIAN+1; adopted: POTION x2; +2 pts | Meridian standing (+1 if you sign the disposal form); the Charcadet is collected after Badge 2 | wired |
| **Field Survey: Coastal** `ZE_FIELD_SURVEY` | 2 | `switch(103)` | Grant Kiosk P-3NNY · any P-3NNY kiosk (Ferrow's Landing, Saltmere, Ebbmouth) (108) | ★ · 10 | CALL FOR PROPOSALS #0002: RECORD BATTLES ON THREE (3) DIFFERENT FIELDS. DATA IS THE CURRENCY OF THE FUTURE. SO IS CURRENCY. | EXPCANDYS x3; +2 pts | Field Notes (fields_seen) | wired |
| **The Lattice Hums Wrong** `ZE_LATTICE_HUM` | 4 | `badges >= 2 && var(102) >= 4` | Grant Kiosk P-3NNY/2 · the tidal Lattice station, Ebbmouth (160) | ★ · 20 | CALL FOR PROPOSALS #0003: ACOUSTIC SURVEY OF THE EBBMOUTH TIDAL LATTICE DURING 'STUTTER EVENTS'. RECORDER PROVIDED. | $300; meridian: $1500, MERIDIAN+1; guild: MARISOL+1; larch: EXPCANDYS x2; +3 pts | Meridian standing or Marisol bond, depending on who gets the recordings (foreshadows Larch's tide data in Ch4) | wired |
| **Off the Beat** `ZE_OCTAVE_OFF_BEAT` | 5 | `badges >= 3` | Grant Kiosk P-3NNY / Cadence of the Octave · the Lowlight steps, Lumen City (181) | ★ · 26 | CALL FOR PROPOSALS #0031: NOISE COMPLIANCE, LOWLIGHT BLOCK 9. A STREET DRUMMER'S JOLTEON BLACKS OUT THE BLOCK. BOUNTY: $800. | $800, CELLBATTERY x2; unknown: RES+1; fault: $800, MERIDIAN+1; +3 pts | The Octave: Cadence (3 of 8 in gym order); Meridian standing if you file it as a Lattice fault | wired |
| **The Machine Wants Compliments** `ZE_FIZZBOLT` | 5 | `badges >= 3` | a Fizzbolt vending machine · Lumen City Concourse (180) | ★ · 24 | A Lumen vending machine has gained sentience from the free current and only sells Fizzbolt to people who compliment it. | SODAPOP x6, CELLBATTERY; +2 pts | none (15_COMEDY: the vending quest); the free current's Rotom, one more of Lumen's | wired |
| **Customer Support** `ZE_CUSTOMER_SUPPORT` | 5 | `badges >= 12` | Helpdesk Rotom · Meridian Spire lobby, Lumen City (185) | ★ · 24 | Walk a form through the Spire's three lobby desks. The form is to cancel the form. | Porygon Lv 24 (DOWNLOAD); +3 pts | 15_COMEDY Zenith bit 'Customer Support' | wired |
| **Product Recall** `ZE_ROTOM_RECALL` | 5 | `badges >= 3` | the Lumen Arcade floor manager · Lumen Arcade Dept. Store (183) | ★★ · 26 | Five display appliances have walked off the shop floor. They were not supposed to be able to walk. | EXPCANDYM x2, ROTOMCATALOG; +3 pts | Teaches Rotom forms before the Sluiceworks Rotom; the only Rotom Catalog in the game (Reuben, 2026-12-13) | wired |
| **Tape & Lens** `CB_ROOK_TAMSIN_1` | 5 | `badges >= 3` | Warden Rook · Lumen City Plaza (180) | ★★ · 38 | Help Tamsin mend Rook's torn holo-jacket hem before the Lumen Gala while she roasts his camera persona. | MAGNET; +2 pts |  | wired |
| **Static Fetch** `PD_DEX_YAMPER_SPARK` | 5 | `badges >= 3` | Dex · Lumen Lowlight Steps (180) | ★★ · 38 | Play fetch along Lowlight's alley steps with Dex and his energetic Yamper. | CELLBATTERY x2, ORANBERRY x5; +2 pts |  | wired |
| **The Beauty Contest** `ZE_BEAUTY_CONTEST` | 5 | `badges >= 12` | the Assessor · the back room of the Prize Exchange floor (Lumen City, Council Ward) (194) | ★ · 70 | The Exchange's regulars play a number game in the back room: guess 0.8 of everyone's average. The Assessor keeps a prize for whoever outlasts them. **Twist:** The King of Diamonds' Beauty Contest (Alice in Borderland), the player against three Exchange regulars: everyone picks 0-100, 0.8 of the average is the target, closest wins, everyone else loses a point, out at -10; a new rule with each player knocked out (duplicates invalid; an exact hit doubles the loss; with two left, 100 beats 0). Losing costs nothing; the player can sit again at once. Dalia thinks two steps ahead and steps around crowded numbers; Vex one step; Moll picks a nice number near 50 and keeps the average up, which is the whole lesson: watch the room, not the maths (simulated: following the last target wins about 65%, the 'rational' 0 never). Casual: the player is out at -13. | Feebas Lv 24 (ADAPTABILITY); +3 pts | Zenith Trial points; repeat games pay $5000 (count :wins) | designed |
| **Ten Years of Light** `ZE_LOWLIGHT_LAMPS` | 6 | `switch(114) && badges >= 12` | a Lowlight lamp-tender · the Lowlight (Shattered) (608) | ★★ · 28 | After the Shatter, someone has been lighting small lamps at the feet of the glassed people. Nobody admits to it. | Pichu "Spark" Lv 25 (LIGHTNINGROD), RES+1; +3 pts | Dex shrine (S164); Homecoming foreshadowing | wired |
| **Off the Air** `CB_ROOK_TAMSIN_2` | 6 | `badges >= 3` | Warden Rook · Darkened Lumen Rooftop (180) | ★★ · 42 | Sit with Rook and Tamsin as Rook powers down his billboards and hands Tamsin his backup Rotom relay. | WISEGLASSES; +2 pts |  | wired |
| **Living Lighthouses** `SQ_GRID_AMPHAROS` | 6 | `badges >= 3` | Lowlight Warden · Lumen Tenements (180) | ★★ · 42 | Restore emergency warmth to Lowlight's darkened tenement blocks using voluntary Ampharos lighthouses. | LIGHTCLAY; +2 pts |  | wired |
| **Tangled Polarity** `PD_MAGNEMITE_OUTAGE` | 6 | `badges >= 3` | Tram Conductor · Lumen Tramway (180) | ★★ · 42 | Untangle a panicked Magnemite swarm magnetized to a stalled Lumen tram. | METALCOAT; +2 pts |  | wired |
| **The Rainproof Awning** `SQ_DEX_AWNING` | 6 | `badges >= 4` | Lowlight Carpenter · Lowlight Memorial Step (608) | ★★ · 43 | Build a rainproof awning over Dex's memorial step beside his faithful Yamper. | SHELLBELL; +2 pts |  | wired |
| **Cut Loose** `ZE_COURIER` | 12 | `badges >= 10` | a pilot at the anchor-smithy · Anchorhold (730) | ★★★ · 52 | Deliver a sealed key-ring to an airship before the embargo inspectors board. The key-ring jingles by itself. | +4 pts | Meridian standing vs the smugglers | wired |
| **Return to Sender** `ZE_RETURN_TO_SENDER` | 16 | `badges >= 14` | Postmaster Halloran · Gale Post Hall, Skyreach (325) | ★ · 68 | CALL FOR PROPOSALS #0412: DEAD LETTERS, THREE (3). DELIVER BY HAND. PRIZE: ONE (1) DRAWER, CLEARED. | PIDGEOTITE, ELECTRIUMZ; +2 pts |  | wired |
| **The Laureate's Prize** `ZE_LAUREATE` | 16 | `badges >= 14` | Registrar Odalys Venn · the Prize Exchange, Lumen City (194) | ★★★★★ · 72 | The Exchange's highest prize: enter a machine of your own design in the Cogsworth Invention Bout. Your machine is your team. | ABILITYPATCH; +5 pts | Magnus / Meridian politics (MAGNUS_KEPT_FAITH flavour) | wired |
| **Ruin Contract: Cross-Wire the Lattice** `RUIN_CT_GRID_LEAK` | 16 | `ruin_act4` | Sump Courier · Cogsworth Back-Alley Conduit (Altered Act IV) (400) | ★ · 83 | Smuggle Meridian's substation ciphers straight into the Sump Barons' hands. | $20000, CHOICESPECS; +4 pts |  | wired |

### The Gutter Book — Nadir

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Open Mats** `SQ_OPEN_MATS` | 6 | `badges >= 4` | Mentor Tove · any Kaito Proving Dojo (its Envoy waits in each city's Pokémon Center) (111) | ★ · 44 | Kaito's dojo mentors will train a team up to the level its last act ended at, free, for anyone who has held the open mats in three cities. **Twist:** Unlocked once Act I is over (four Warden Seals). The spar wins are counted per city (the dojo's origin map), so the same city twice counts once. The service never goes past the current cap. | +2 pts |  | wired |
| **Lamps Out** `NA_OCTAVE_LAMPS_OUT` | 7 | `badges >= 5` | Six-Fingers Ottoline (chalk job) / the marsh ferryman · the ferry steps on the runoff marsh, Mirefen (at night) (220) | ★ · 34 | Chalk job: someone keeps putting out the night-ferry lamps on the marsh. The ferrymen pay a cut to whoever stops it. | $1000, DUSKBALL x5; truth: $1000; covered: HOLLOW+1; +3 pts | The Octave: Noct (5 of 8 in gym order); the Gutter Book takes its cut either way | wired |
| **Clean Water** `NA_CLEAN_WATER` | 7 | `badges >= 5` | a char-burner · Charwell (630) | ★ · 32 | Ossarian bone-char filters clean Nadir's poison. Someone is skimming the filter carts. Find who, then decide who you tell. | $3000; +3 pts | Hollow vs Meridian standing | wired |
| **A Five Out of Ten** `NA_NOODLE_SCORE` | 7 | `badges >= 8` | the noodle-cart cook · Mirefen (220) | ★ · 32 | Mirefen's noodle cart rates its customers out of ten. Nobody has scored above a four. Corvin has a two and comes daily. | Alolan Grimer Lv 30 (POISONTOUCH); +2 pts | 15_COMEDY Nadir bit; Corvin (Ch7) | wired |
| **Hot Soup on the Desk** `CB_CORVIN_WENLOW_1` | 8 | `badges >= 5` | Wenlow · Mirefen Quiet Ward (223) | ★★ · 50 | Help Wenlow sneak a bowl of hot broth onto Dr. Corvin's desk before he collapses from a double shift. | LEFTOVERS; +2 pts |  | wired |
| **The Gem It Won't Eat** `PD_SABLEYE_WARD` | 8 | `badges >= 5` | Ward Nurse · Mirefen Quiet Ward (223) | ★★ · 50 | Befriend the Quiet Ward's faithful Sableye that refuses to eat a single crystal off its sleeping trainer's hand. | EVIOLITE; +2 pts |  | wired |
| **Pit Ringer** `NA_PIT_RINGER` | 9 | `badges >= 7` | the Iron Pit announcer · the Iron Pit, Ironreach (263) | ★★ · 41 | An unlicensed pit in the old mine shafts: six bouts, the first five back to back, and the house brings a brass formation for the last one. | Falinks Lv 38 (DEFIANT); +4 pts | Kaito / Ironreach Open foreshadowing | wired |
| **Lamplighter Kids** `NA_LAMPLIGHTER_KIDS` | 9 | `badges >= 7` | Pip's friend from the lamp-runners · Ironreach (260) | ★★ · 40 | Three lamp-runner children went into the old sumps after a rumour of treasure. Their lamps are running out. | EXPCANDYM x3; +3 pts |  | wired |
| **Two Lucarios** `NA_GARRET` | 9 | `switch(123)` | Six-Fingers Ottoline · Ironreach's lower shafts (263) | ★★★ · 46 | A foreign trainer is asking every pit-fighter in Ironreach the same question about his Lucario. | BLACKBELT; +3 pts | CAMEOS.md #3 'Two Lucarios' (FESTIVAL_GARRET) | wired |
| **The Lift Strike** `NA_LIFT_STRIKE` | 16 | `badges >= 14` | the lift-workers' union · Midstair (830) | ★★★ · 70 | The cable-lift workers have stopped every lift between Zenith and Nadir. The Directorate wants them moving by morning. | $6000; +4 pts | Meridian vs Hollow standing; Mandate state | wired |
| **Dogs of the Moon Market** `NA_MOON_MARKET_DOGS` | 17 | `badges >= 15` | Six-Fingers Ottoline · the Moon Market, Underveil (423) | ★ · 74 | CHALK: BARONS' KENNEL. THREE CAGES. NOBODY SAW NOTHING. | HOUNDOOMINITE, DARKINIUMZ; +3 pts |  | wired |
| **Mother Gutter's Ledger** `NA_GUTTER_DEBTS` | 17 | `badges >= 15` | Mother Gutter · the Moon Market, Underveil (423) | ★ · 72 | Three debtors in the Moon Market owe the oldest sump-baron in Nadir. Collect, pay it yourself, or forgive it. She'll know either way. **Twist:** Each debtor has a reason (a sick Pokemon, a Mandate fine, a lie). You can pay one debt yourself, forgive one, fight one. Mother Gutter rewards whatever you did, as long as you did it on purpose. Then she fights you (Corrosive Mire). | +4 pts | Nadir independence arc (S149); Nyx bond flavour. Mother Gutter pays in person: $8000 and Black Sludge. | wired |
| **Sweetrot** `NA_SWEETROT` | 18 | `switch(150)` | a Sweetrot vendor · the Moon Market, Underveil (423) | ★★★★ · 76 | The Sweetrot vendors woke from Pecharunt's spell craving tea. Terrible tea. One cup in particular. | Poltchageist Lv 72 (HOSPITALITY); +4 pts | Running gag 1 (Larch's kelp tea) | wired |
| **The Memory Kata** `NA_MEMORY_KATA` | 19 | `badges >= 17` | Six-Fingers Ottoline · the Last Rung, Ironreach (260) | ★★ · 82 | CHALK: PAWN SHELF, TOP ROW. A WARDGUARD STONE. THE OWNER WANTS IT GONE TO SOMEONE WHO'LL USE IT. | LUCARIONITE, FIGHTINIUMZ; +4 pts |  | wired |
| **Bedside Manner** `NA_BEDSIDE_MANNER` | 21 | `badges >= 18` | Corvin · Corvin Mott's Infirmary, Mirefen (223) | ★ · 86 | CHALK, IN A ROUND HAND THAT NOBODY HAS RUBBED OUT: INFIRMARY NEEDS VISITORS. NOT DOCTORS. JUST VISITORS. - W. | AUDINITE; +2 pts |  | wired |

### The Trial by Flames — Ashkaar

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **The Little Crucible** `AS_LITTLE_CRUCIBLE` | 4 | `badges >= 2` | Sergeant Brakka Emberhide · the Legion recruiting barge, Saltmere harbour (146) | ★ · 21 | WRIT OF FLAME: three bouts, back to back, no healing. Then the barge's mascot. Win and the Legion respects you. Lose and the Legion respects you less. | $1200, QUICKCLAW; +3 pts | Ashkaar flavour: honesty is law; signing up (flag :recruited) changes how later Legion NPCs greet you | wired |
| **Too Loud for the Choir** `AS_OCTAVE_TOO_LOUD` | 8 | `badges >= 6` | Forte of the Octave · the Crucible on the caldera rim, Cindervault (240) | ★ · 38 | Writ of Flame: a Choir singer wants a Writ. The Crucible will hear her if she brings a second. | $2000, HEATROCK; +3 pts | The Octave: Forte (6 of 8 in gym order); Ashkaar honesty (she must say who she is) | wired |
| **Seven Bouts** `AS_SEVEN_BOUTS` | 8 | `badges >= 6` | Legate Varra Kosk · the Crucible, Cindervault (240) | ★ · 38 | The Crucible's entry rite: seven legion fighters, back to back, on the caldera floor. No items. No healing. No complaining. **Twist:** Volcanic field; bout 4 is a double; bout 7 is the Legate's adjutant on a Dragon's Den preview. The Herald introduces you with whatever the Saltmere barge called you. | CHARCOAL, FIRESTONE; +4 pts | Ashkaar recruitment flag from the Saltmere barge is honoured here (skip bout 1) | wired |
| **The Lava-Tube Terror** `AS_DRUDDIGON` | 8 | `badges >= 6` | a Hearthguild smith · The Cinderhorn (664) | ★★ · 40 | A Druddigon has made the Cinderhorn lava tubes its own. Three smiths' Pokemon came back scorched. The Legion wants it beaten, not killed. | Druddigon Lv 37 (ROUGHSKIN); +4 pts | Honesty law: report how the fight really went (lying costs a fine) | wired |
| **Adequate Swords** `AS_ADEQUATE_SWORDS` | 8 | `badges >= 6` | the owner of ADEQUATE SWORDS · Cindervault market, the Forge Terraces (240) | ★ · 38 | A rival shop has opened across the lane: EXCELLENT SWORDS. The owner of ADEQUATE SWORDS suspects a lie. Lying is a crime. **Twist:** You test the swords (a battle against Kessa's Honedge line on the caldera floor). The swords are excellent. ADEQUATE SWORDS loses the case, renames itself ADEQUATE SWORDS (STILL), and is happier. | METALCOAT; +2 pts | 15_COMEDY Ashkaar honest-signs bit; the Oath-Scribe's 'Excellent' cases (247) | wired |
| **Afraid of Heights** `AS_AFRAID_OF_HEIGHTS` | 8 | `badges >= 8` | Recruit Tamm · the Dragon Roosts, Pyre Keep (248) | ★★ · 40 | A dragon-rider recruit is afraid of heights and has been assigned a Trapinch 'until he's ready'. He has been not-ready for two years. **Twist:** Three spars with Tamm's Trapinch (Lv 34, 35, then a Vibrava at 36). When it becomes a Vibrava it takes Tamm three feet off the ground and he screams with joy. He gives you the Noibat he was also assigned, because 'it looks at me like it knows'. | Noibat Lv 36 (INFILTRATOR); +3 pts | 15_COMEDY Ashkaar bit; story/29 line 98 ('I'm afraid of heights. They don't know.') | wired |
| **Ashes Home** `AS_ASHES` | 8 | `badges >= 8` | the Legion quartermaster · Scaldwater (650) | ★★ · 37 | A Nadir-born legionnaire died at the caldera. His Houndour won't leave his urn. Somebody has to carry both of them home to Scaldwater. | Houndour Lv 34 (FLASHFIRE), RES+1; +4 pts | War arc: Ashkaar recruiting Nadir youths; Harmony | wired |
| **The Trial of Truth** `AS_TRIAL_OF_TRUTH` | 8 | `badges >= 6 && switch(120) && var(129) >= 7` | Herald Pyke · the Hall of Oaths, Pyre Keep (247) | ★★★ · 41 | Ashkaar judges a lie by combat. A Legion officer swears that on the night of the caldera crisis the Dominion's hands were clean. You were there. **Twist:** Whatever you say is a choice with consequences; contradicting the officer starts an ASHKAAR_OFFICER duel on :VOLCANIC under 'oath rules'. Win and the Legion admits the Dominar's order publicly, which nobody in the hall has seen before. | FLAMEORB; silent: ; +4 pts | Caldera result (V110) and the Light Stone (:ch8_lightstone); Ashkaar war politics (S121) | wired |
| **The Egg Run** `AS_EGG_RUN` | 9 | `badges >= 12` | the Roost-mistress · the Dragon Roosts, Cindervault (248) | ★★★ · 42 | Carry a warm dragon egg across the Cinderhorn to the far roost. Egg-hunters know the route. The egg must not get cold. | Axew Lv 1; +4 pts | Earliest Axew (wild only from Badge 17) | wired |
| **The Heavy Latch** `CB_KAITO_2` | 9 | `badges >= 6` | Warden Kaito · Ironreach Conclave (260) | ★★★ · 55 | Spar with Kaito and Riolu in Ironreach as an iron mine gate clangs shut — awakening Kaito's Marrowgate memory. | EXPERTBELT; +3 pts |  | wired |
| **Blacksmith's Pride** `AS_BLACKSMITHS_PRIDE` | 15 | `badges >= 13 && quest_done(:OS_RING_DAY) && !mega_ring; after OS_RING_DAY` | Brann Holloway · the Hearthguild Hall, Cindervault, and Corvin Mott's Infirmary, Mirefen (after the Ring-Day) (244) | ★ ·  | Bastian says the split ring is Brann's business. | +0 pts | The Mega Ring's forging (AS_FORGE_REMEMBERS hands it over at 15 badges). Brann's hands shake near the chip: the Ch17 confession pays it off. | wired |
| **The Forge Remembers** `AS_FORGE_REMEMBERS` | 17 | `badges >= 15 && quest_done(:AS_BLACKSMITHS_PRIDE); after AS_BLACKSMITHS_PRIDE` | Brann Holloway · the Hearthguild Hall, Cindervault (after Blacksmith's Pride and Gym 15) (244) | ★ ·  | Brann's ring is out of the ash. | MEGARING, CAMERUPTITE; +0 pts | Gives the Mega Ring (Mega Evolution and Z-moves open, PrismfallMega::RING_BADGES) and the Cameruptite; takes the Split Ring. | wired |
| **Old Cinder** `AS_OLD_CINDER` | 17 | `badges >= 15` | Roost-keeper Tarn · Pyre Keep, the Dragon Roosts (248) | ★ · 72 | WRIT: The war-Charizard Old Cinder will not leave the high roost. Its rider fell at the front. Bring it down, honourably. | CHARIZARDITEX, DRAGONIUMZ; +3 pts |  | wired |
| **The Brazier Writ** `AS_BRAZIER_WRIT` | 18 | `badges >= 16` | Legate Varra Kosk · the Crucible, Cindervault (240) | ★★ · 86 | WRIT OF THE BRAZIER: the Crucible keeps one heartstone for one who earns it without being born to a dragon. | SALAMENCITE, FIRIUMZ; +4 pts |  | wired |
| **Dragonsworn** `AS_DRAGONSWORN` | 19 | `badges >= 17` | Legate Varra Kosk · the Wyrmrest proving ground (460) | ★★★★★ · 83 | The highest brand in Ashkaar. Stand in the Dragon's Den and fight the Legate's own dragon while the legions watch. | MUSCLEBAND; +5 pts | DOMINAR_SWAYED flavour; Sigrun bond | wired |
| **Ruin Contract: The Forged Sea-Chart** `RUIN_CT_FORGED_DISPATCH` | 19 | `ruin_route` | Smuggler Captain · Wyrmrest Wall Cistern (Act V Ruin) (460) | ★ · 90 | Plant falsified Isenmar fleet counts in Ashkaar's war tent to guarantee total Dry Tide collision. | $25000, CHOICEBAND, DRAGONGEM; +5 pts |  | wired |

### The Rolls of Unearthing — Ossaria

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **The Noon Bell** `OS_OCTAVE_NOON_BELL` | 6 | `badges >= 4` | Sona of the Octave · the Temple of the Noon Sun, outside Duneholt (new map 606, off Sunbleach Flats 613; 215 is the Gym 5 Mastery) (606) | ★ · 30 | Clay tablet: the old sun temple's light-shaft has filled with sand. Its keeper needs diggers. Its keeper says she knew you'd read this. | $1500, SUNSTONE; +3 pts | The Octave: Sona (4 of 8 in gym order) | wired |
| **Kevin** `OS_KEVIN` | 6 | `badges >= 4` | the Dig Lab interns · the Dig Lab, Duneholt (209) | ★ · 29 | The interns revived a fossil they can't identify. They call it Kevin. Kevin is a rock. Kevin is in the staff photo. | Carbink "Kevin" Lv 28 (STURDY); +2 pts | 15_COMEDY Ossaria bit | wired |
| **The Riddle Trader** `OS_RIDDLE_CARAVAN` | 6 | `badges >= 4` | a caravan trader · Copperdune caravanserai (610) | ★ · 27 | A caravan trader only barters in riddles. She doesn't know the answers either. She wants you to find them. | Trapinch Lv 27 (SHEERFORCE); +2 pts | 15_COMEDY Ossaria bit | wired |
| **Tomb Freight** `OS_TOMB_FREIGHT` | 6 | `badges >= 4` | the freight-depot foreman · Copperdune (610) | ★★ · 30 | A locked railway car bound for Lumen is heavier than its manifest. Meridian says machine parts. The tomb-guild says grave goods. | $3500; +3 pts | Meridian vs Ossarian Electors | wired |
| **The Mural Gallery's Missing Letter** `OS_UNOWN_MURALS` | 6 | `switch(116)` | Curator-Elect Nasrin Vael · the Mural Gallery, Duneholt (207) | ★★ · 30 | One Unown is missing from the gallery's great inscription, and the sentence is wrong without it. | TM28; +3 pts | Lore (Prismfall, Legend Plate seed) | wired |
| **Something in the Sinkholes** `OS_SINKFIELD` | 7 | `badges >= 5` | a Sinkwells water-carrier · Sinkfield (628) | ★★ · 31 | Something flat and grinning is dragging water-carriers' Pokemon into the Sinkfield sinkholes. | Galarian Stunfisk Lv 31 (MIMICRY); +4 pts | Bleed zone; Imprinted variant | wired |
| **Two Ghosts in the Sand** `CB_JUNO_KESTREL_2` | 7 | `badges >= 4` | Juno · Duneholt Terrace (200) | ★★ · 46 | Share a campfire outside Duneholt's Ossuary as Juno and Kestrel talk about Aunt Elin and Morwen. | EXPCANDYL, JUNO+2; +2 pts |  | wired |
| **The Painted Slab** `PD_RUNERIGUS_SLAB` | 7 | `badges >= 4` | Ossarian Archivist · Duneholt Ruins (200) | ★★ · 46 | Piece together a painted clay tablet in Duneholt's ruins without waking its ancient wrath. | SOFTSAND, Galarian Yamask Lv 44 (WANDERINGSPIRIT); +2 pts |  | wired |
| **The Ring-Day** `OS_RING_DAY` | 14 | `badges >= 13 && !mega_ring` | Bastian Ore · Bastian's lamp-room, the lowest of the Cragholm Lift Galleries (after Gym 13) (363) | ★ ·  | Bastian wants you in his lamp-room. | SPLITRING, AGGRONITE; +0 pts | Gives the Split Ring (Brann's old ring; the Mega Ring itself comes from AS_FORGE_REMEMBERS at 15 badges) and the Aggronite. Foreshadows the PC's splinter: the ring sings, and sings its own band apart. | wired |
| **Amber, Again** `OS_AMBER_AGAIN` | 14 | `badges >= 12` | Sahar Ostrand · Sahar's Dig Lab, Duneholt (209) | ★ · 60 | TABLET: The Old Amber held two things. The Warden kept one. Bring her the other, alive. | AERODACTYLITE; +2 pts |  | wired |
| **The Unquiet Elector** `OS_UNQUIET_ELECTOR` | 14 | `badges >= 12` | an embalmer of Vigil · Vigil (770) | ★★★ · 62 | A dead Elector keeps walking out of his tomb-mirror to vote. The Veiled Synod says the dead are theirs. Vigil says the dead are Vigil's. | Galarian Yamask Lv 60 (WANDERINGSPIRIT); +4 pts (+2 The Rite of Reflection) | Tomb-law vs the Synod; Antumbra joint points | wired |
| **Where the Well Went** `OS_UNDERSANDS` | 14 | `badges >= 12 && switch(137)` | Sahar's foreman · the Duneholt Undersands (783) | ★★★★ · 62 | Duneholt's well is dry. The diggers think the water went down. They want someone to follow it. | TELLURICSEED x2, EXPCANDYL x2; +4 pts | Groudon arc prelude; V109 DUNEHOLT_WELL | wired |
| **The Bonewright's Rite** `OS_BONEWRIGHT` | 14 | `badges >= 13` | Curator-Elect Nasrin Vael · Cragholm (360) | ★★★★★ · 64 | Reassemble a whole fossil skeleton from the pieces the Rolls have collected across Ossaria, in the right order, in front of the Curators. | ABILITYCAPSULE; +5 pts | Cragholm fossil revival | wired |
| **Ruin Contract: Resonant Wedges** `RUIN_CT_SEAM_CHARGES` | 14 | `ruin_act4` | Black-Market Broker · Cragholm Deep Seams (Altered Act IV) (360) | ★ · 77 | Kassan's fixer pays well to loosen the lift-shaft anchors before Bastian's miners notice. | $15000, ASSAULTVEST; +4 pts |  | wired |
| **The Tyrant's Heart** `OS_TYRANT_HEART` | 17 | `badges >= 15` | Curator-Elect Nasrin Vael · the Cragholm lift-house rack; the dig is on the Vertebrae (360) | ★★ · 75 | TABLET: A tyrant's heart lies in the third vertebra. Dig it out whole. | TYRANITARITE, GROUNDIUMZ; +4 pts |  | wired |

### The Rite of Reflection — Antumbra

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **The Still Water** `AN_OCTAVE_STILL_WATER` | 13 | `badges >= 11` | Lento of the Octave (the Rite, read at Glassmere) · the frozen Mirror Mere, past Glassmere (753) (742) | ★ · 58 | Mirror-writing in the reading-pool: the Mirror Mere froze in summer. Its singer won't leave the ice. Her reflection is under it. | $4000, MIRRORHERB; +4 pts | The Octave: Lento (7 of 8 in gym order); the Rite of Reflection | wired |
| **Better Marks** `AN_STUDENT` | 13 | `badges >= 11` | a Lucent student · the Athenaeum, Lucent (344) | ★★ · 58 | Her reflection has been attending lectures for her. It gets better marks. She is furious and wants to sit the final herself. | TWISTEDSPOON; +3 pts | 15_COMEDY Antumbra bit | wired |
| **The Echo That Answers First** `AN_ECHO_HALL` | 13 | `badges >= 12` | Lector Saffi Ivarne · the Speculum, Lucent (346) | ★★★ · 60 | An echo in the Speculum answers questions before they're asked. The Lectors would like to ask it one. | TM48; +4 pts | Mindscape lore; Ilsa foreshadowing | wired |
| **Shadows Fall Upward** `AN_SHADOWS_UP` | 13 | `badges >= 12` | a Vigil medium · the Obsidian Barrows (760) | ★★★ · 60 | In the Barrows, shadows fall upward. Somebody's shadow has fallen all the way up and got stuck on the inverted desert in the sky. | ELEMENTALSEED x2; +4 pts | Antumbra / Ossaria borderland I | wired |
| **It Keeps the Rain In** `AN_UMBRELLA` | 13 | `badges >= 12` | a man with an umbrella · the Antumbra Threshold (743) | ★ · 55 | His umbrella keeps the rain in. He'd like it to keep the rain out. He's tried holding it the other way up. That keeps the rain up. **Twist:** The answer is to open it indoors (which is outdoors here). The tiny storm inside it was a Hatenna that hates noise and was hiding from the Threshold's echoes; it comes with you. | Hatenna Lv 54 (MAGICBOUNCE); +2 pts | 15_COMEDY Antumbra bit | wired |
| **Your Other Half** `AN_OTHER_HALF` | 14 | `badges >= 12` | a Glassmere fisherwoman · Glassmere (753) | ★ · 70 | Her husband came back from the Mere reversed: left-handed, kinder, and worse at fishing. She'd like the old one back. Probably. | Indeedee Lv 70 (PSYCHICSURGE); +3 pts | Mirror gag payoff | wired |
| **Nine Hundred and Ninety-Nine** `AN_GIMMIGHOUL_COINS` | 15 | `badges >= 13` | a lantern-priest · Gravenmoor (380) | ★★ · 64 | Gimmighoul coins keep turning up in the Gravenmoor collection plates. The priests want to know where they're coming from. **Twist:** Wraps the existing Gimmighoul coins hunt in a Trial quest; the chest is a Gimmighoul who has been tithing. | RELICGOLD, GIMMIGHOULCOIN x9; +3 pts | POKEMON_AVAILABILITY §3 Gimmighoul hunt | wired |
| **Behind the Glass** `AN_BEHIND_THE_GLASS` | 15 | `badges >= 14 && switch(143)` | Archseer Dask's reflection · the Palace of Glass, Lucent (347) | ★★★★★ · 70 | Antumbra's last rite: spend one night as your own reflection. | ABILITYPATCH; +5 pts | Mirror gag payoff; Ruin Route seed | wired |
| **Ruin Contract: Silence the Outer Chapels** `RUIN_CT_DEAD_BELLS` | 15 | `ruin_act4` | Hollow Whisperer · Gravenmoor Nave Steps (Altered Act IV) (380) | ★ · 80 | Silence the outer Synod bell-wardens so Gravenmoor's Dead Phase spills across the valley. | $16000, WEAKNESSPOLICY, DUSKSTONE; +4 pts |  | wired |
| **Dreamwalker** `AN_SHIV` | 18 | `badges >= 17` | Lector Saffi Ivarne · the dusk-chapels of Gloaming (440) | ★★★★ · 82 | A stranger has been walking through other people's dreams in Gloaming and leaving them better rested. The Lectors want a word. | MAGICALSEED; +3 pts | CAMEOS.md #7 'Dreamwalker' (FESTIVAL_SHIV) | wired |
| **The Smile Behind the Glass** `AN_SMILE_BEHIND_GLASS` | 21 | `badges >= 18` | Lector Saffi Ivarne · the Speculum, Lucent (346) | ★★ · 92 | MIRROR-WRITING: Somebody's reflection in the Speculum is smiling with too many teeth. | MAWILITE; +3 pts |  | wired |

### The Hall of Petitions — Crownhaven

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **The Eevee Octave** `CR_OCTAVE` | 2 | `` | Vesper Lindqvist · backstage at the Lantern Theatre, Saltmere (asked); the Glassfall Memorial Garden, Crownhaven (489) (145) | ★ · 90 | Vesper asked you to look in on the eight singers of the Octave as your road takes you through the kingdoms. | EEVIUMZ, Eevee Lv 70 (ADAPTABILITY); +5 pts | The gauntlet runs in the order you helped the singers (each Eeveelution uses its Z-move); S177 EEVEE_OCTAVE_DONE | wired |
| **The Ninth Verse** `CR_OCTAVE_NINTH_VERSE` | 20 | `switch(155) && octave_helped >= 7` | Carol of the Octave · the Glassfall Memorial Garden, Crownhaven (489) | ★ · 88 | Petition, sealed in eight waxes: a singer is writing the Octave's Festival song and needs someone who has met them all. | $6000, PPUP x3; +4 pts | The Octave: Carol (always 8 of 8); she sends for Vesper | wired |
| **Eighteen Shrines** `CR_EIGHTEEN_SHRINES` | 20 | `badges >= 18` | the Pilgrim's Rest keeper · Pilgrim's Rest (890) | ★ · 85 | Eighteen roadside shrines on the Pilgrim Pass, one per Plate. Ashkaar charges a toll at six of them. | FIRESTONE, WATERSTONE, THUNDERSTONE, LEAFSTONE, ICESTONE; +4 pts | Ashkaar tolls (pay, fight or talk) | wired |
| **Lost Property** `CR_LOST_PROPERTY` | 20 | `switch(155)` | the lost-property clerk · the Court of Eight Pavilions (499) | ★ · 88 | The Festival lost-property tent has one item. Every day. It's an eel receipt. | RARECANDY x2, KESTREL+1; +2 pts | Kestrel bond (+1); Ebbmouth's 'THE BOY (4 EELS, DAILY)' | wired |
| **The Pavilion Line** `CR_DELEGATION_DISPUTE` | 20 | `switch(155)` | Clerk-Superior Amadeus Fenwright · the Court of Eight Pavilions (499) | ★★ · 88 | Ashkaar's pavilion is four inches over the line into Isenmar's. Neither delegation will speak to the other. Both will speak to you. | PPMAX; +3 pts | War outcome flavour | wired |
| **Invitations to the Masque** `CR_MASQUE_INVITES` | 20 | `switch(156)` | the Basilica steward · the Basilica Close (483) | ★★ · 88 | Deliver eight invitations to the Night of Masques. One recipient doesn't exist. One is dead. One is you. | RARECANDY x2; +3 pts | Night of Masques staging | wired |
| **The Chancellor's Other Ledger** `CR_HOLLIS_LEDGER` | 20 | `switch(155)` | an anonymous petition · the Accord Palace (486) | ★★★ · 90 | An unsigned petition, sealed with all eighteen kingdom seals: Chancellor Hollis keeps a second ledger. | $12000; +4 pts | Hollis's arrest in the epilogue; ACCORD / MERIDIAN standing | wired |
| **An Old Man's Errand** `CR_VALENS_ERRAND` | 20 | `switch(158)` | Valen Corrigan · the Memorial Garden (489) | ★★★ · 90 | Valen asks you, not as Sovereign, to fetch something from the Memorial Garden that he can't bend down to pick up any more. | PPMAX, VALEN+2; +4 pts | Valen bond (+2) before the Final | wired |
| **Hand of the Accord** `CR_ACCORD_CHAMPIONS` | 21 | `switch(160)` | Clerk-Superior Amadeus Fenwright · the Hall of Petitions (496) | ★★★★★ · 95 | Answer one petition from every kingdom in a single day. Each is a battle. Each Warden who still speaks to you sends one. | MASTERBALL; +5 pts | Postgame Warden's Gauntlet (S160) | wired |
| **The Meteor Champion** `CR_LIN` | 22 | `switch(160)` | a petition in a hand nobody recognises · Ferrow Lighthouse (105) | ★★★★ · 100 | A petition arrives from nowhere: 'Come back to where you landed.' | ABILITYPATCH; +5 pts | CAMEOS.md #8 (FESTIVAL_LIN superboss) | wired |
| **Ruin Post-Game: The Unimprinted Remnant** `RUIN_CT_VEIL_REMNANT` | 22 | `switch(160) && switch(265)` | Your Reflection · Upper Crownhaven Cracked Mirror (Ruin Post-Game) (483) | ★ · 100 | With Arceus's Ring shattered, something colorless still waits inside Crownhaven's cracked mirror. | $50000, MASTERBALL, ABILITYPATCH x2; +6 pts |  | wired |

### The Registry — Velmora

| Quest | Ch | Unlock | Giver · where (map) | Rank · Rec Lv | What happens | Reward | Touches | Status |
|---|---|---|---|---|---|---|---|---|
| **Crownhaven Encore** `PG_MELOETTA` | 22 | `switch(160) && switch(270)` | Dorian Pell · the Pell Playhouse stage door (Saltmere) (154) | ★ · 85 | A gold playbill, in Dorian's hand: "She held back in Act One so you could shine, darling. Opening Night is hers." | MAGICALSEED x3; +3 pts | S271 PG_T1_MELOETTA; Gym 1's Meloetta, caught on her last bar | wired |
| **The Masks of Gloamwood** `PG_OGERPON` | 22 | `switch(160) && switch(270)` | Juno · the Bride Tree (the Bride Grove) (708) | ★ · 88 | Juno, at the Bride Tree: three shapes at the border stones, and a small one that still watches the road. | PPMAX, JUNO+1; +3 pts | S272 PG_T1_OGERPON; Ogerpon joins the party only here (continuity fix 3) | wired |
| **The Bitter Mochi Seal** `PG_PECHARUNT` | 22 | `switch(160) && switch(270)` | Corvin (or Mother Gutter) · the Moon Market (Underveil) (423) | ★ · 86 | A Sweetrot echo under the Moon Market. Wenlow's notes are the lead: his handwriting, all the way down the margin. | BLACKSLUDGE, EXPCANDYXL x2; +3 pts | S273 PG_T1_PECHARUNT; not Wenlow (he died in Interlude IV): Corvin if CORVIN_FREED, else Mother Gutter | wired |
| **The Stonesleep Braille** `PG_REGIS` | 22 | `switch(160) && switch(270)` | Sahar · the Stonesleep monolith (788) | ★ · 90 | Sahar has read the whole monolith under Stonesleep. It isn't a warning. | ABILITYPATCH; +4 pts | S274 PG_T1_REGIS; six legends across Ossaria, Isenmar and Zenith | wired |
| **The Three Mirror Lakes** `PG_LAKES` | 22 | `switch(160) && switch(270)` | Archseer Dask and Ilsa · the Speculum (Lucent) (346) | ★ · 84 | Three ripples on three lakes, with nothing under them. Dask and Ilsa heard them the same night. | ELEMENTALSEED x3, ILSA+1; +3 pts | S275 PG_T1_LAKES | wired |
| **Project NULL, Unmasked** `PG_TYPENULL` | 22 | `switch(160) && switch(270) && (switch(180) // flag(:CALLA_ALIVE))` | Calla Wren (or the NULL CRADLE KEY) · the Meridian Black Site (699) | ★ · 88 | The Black Site's cradle is still sealed, and still powered. Something in it has been waiting since Chapter 10. | ABILITYCAPSULE; +4 pts | S276 PG_T1_TYPENULL; the Ch10 promise (S180) kept; Calla only if CALLA_ALIVE, Kestrel only if not KESTREL_LOST (continuity fix 2) | wired |
| **The Pit-Dojo Scrolls** `PG_KUBFU` | 22 | `switch(160) && switch(270)` | Kaito · the Iron Pit (Ironreach) (263) | ★ · 90 | Kaito: "Five rounds. No items. You're the Champion; you can afford to lose." | PPMAX; +3 pts | S277 PG_T1_KUBFU; Kubfu (gift) and both scroll towers | wired |
| **Roamers, Guardians and Encores** `PG_ROAMERS` | 22 | `switch(160) && switch(270)` | the Wardens' pinned rumours · the Registry board (493) | ★ · 86 | Eighteen columns of rumours, one legend or mythical tied to each Warden's kingdom. Settle eight and Larch will call the column filled. | MASTERBALL; +4 pts | S278 PG_T1_ROAMERS; map events call pf_registry_roamer(:SPECIES); clears at 8 settled (Registry::ROAMERS_NEEDED) | wired |
| **The Eleven Bleed Rifts** `PG_UBS` | 22 | `switch(279)` | Ysolde · Gravenmoor (380) | ★ · 92 | Ysolde: "The Glass is mending. Slowly. Things are getting through while it does." **Twist:** Giratina's wound (Ch15) is still open; ten kingdom-matched rifts, Poipole from the last. S280. | BEASTBALL x5, EXPCANDYXL x3; +4 pts |  | wired |
| **Guardians of the Shardfall** `PG_TAPUS` | 22 | `switch(279)` | Edda · the Shardfall Isles ferry (905) | ★ · 92 | The quarantine's first islands. Edda's ferry runs there now. **Twist:** Four Tapus, each guarding a monolith; the terrain changes on bar breaks. S281. | TERRAINEXTENDER, PPMAX; +4 pts |  | wired |
| **The Four Cursed Stakes of Aurelius** `PG_RUIN_QUARTET` | 22 | `switch(279)` | Sahar and Celestine · the Hall of Unearthing (Duneholt) (200) | ★ · 93 | The Gilded King's four curses, buried in four kingdoms' shrines under sixteen stakes. **Twist:** Wo-Chien, Chien-Pao, Ting-Lu, Chi-Yu; stakes tracked in the quest log. S282. | ABILITYPATCH, EXPCANDYXL x3; +4 pts |  | wired |
| **Prism Echoes** `PG_PARADOX` | 22 | `switch(279)` | Larch · the Shardfall deep crater (905) | ★ · 94 | Where the Bleed made echoes of the past and the future. **Twist:** Two three-legend Paradox anomalies as 2-bar bosses. S283. | BOOSTERENERGY x2, EXPCANDYXL x3; +4 pts |  | wired |
| **Crown of the Hoarwood** `PG_CALYREX` | 22 | `switch(279) && map_built(701) && map_built(760)` | Anja and Ysolde · the Great Tally (Rimeholt) (306) | ★ · 93 | Anja and Ysolde's winter legend: two steeds and a king who lost his harvest. **Twist:** Glastrier (the Hoarwood, :FROZEN_LAKE) and Spectrier (the Obsidian Barrows, :HOLLOW_CATHEDRAL), Lv 93 bar bosses caught on their last bar; then Calyrex at the Hoarwood's harvest field and the Reins of Unity. | REINSOFUNITY; +4 pts | S284 PG_T2_CALYREX; the card waits until the Hoarwood (701) and the Obsidian Barrows (760) are built | wired |
| **The Thawed Sea and the Deep Seams** `PG_WEATHER_TRIO` | 22 | `switch(160) && switch(285)` | Anja and Sahar · the Whalebone Keep ice vault (308) | ★ · 98 | Kyogre and Groudon, awake and unbound. Anja and Sahar were there the first time. **Twist:** 3-bar rematches, :catch => :last_bar; both open Rayquaza. | +5 pts | S286 PG_T3_WEATHER; Kyogre in the Vault Depths (318); Groudon (783) and the summit wait on their maps | wired |
| **Ideals, Truth and the Husk** `PG_TAO_TRIO` | 22 | `switch(285)` | Rook and Sigrun · the Stormwatch Spire roof (746) | ★ · 98 | Zekrom over Zenith. Reshiram chose Sigrun, so Sigrun tests you first. **Twist:** Zekrom and Reshiram rematches, then Kyurem and the DNA Splicers. S287. | DNASPLICERS, PPMAX x2; +5 pts |  | wired |
| **The Distortion Core** `PG_GIRATINA` | 22 | `switch(285) && switch(268)` | Archseer Dask · Vigil's Grave Glass (910) | ★ · 98 | Dask: "The wound in its side. It never closed. Go and see it. Don't look back on the way in." **Twist:** Giratina Origin Lv 98 with the Griseous Core, :catch => :last_bar; the rifts stop opening after. S288. | GRISEOUSCORE, ABILITYPATCH; +5 pts |  | wired |
| **Valen's Order** `PG_ZYGARDE` | 22 | `switch(285)` | Ilsa · Valen's memorial (the Basilica garden) (483) | ★ · 98 | The Cell on the plinth, and every other Cell in Velmora. **Twist:** Zygarde Complete; already the PC's if ZYGARDE_CHOOSES (P3), then this is its 100% form. S289. | ABILITYPATCH, EXPCANDYXL x4; +5 pts |  | wired |
| **Echoes of Distant Worlds** `PG_BOX_LEGENDS` | 22 | `switch(285)` | Larch · the Registry board (493) | ★ · 98 | Three sets of things that were never Velmora's: Creation and Life, Light and Crown, Tera and Apex. **Twist:** The box legends in three anomaly sets, each with a cameo or Warden guide. S290-S292. | ADAMANTCRYSTAL, LUSTROUSGLOBE, PPMAX x2; +5 pts |  | wired |
| **The 18-Plate Convergence** `PG_ARCEUS` | 22 | `switch(285) && switch(267) && !switch(265); after PG_WEATHER_TRIO, PG_TAO_TRIO, PG_GIRATINA, PG_ZYGARDE` | the eighteen Wardens · the Prism Arena (491) | ★ · 100 | On the Ring where Valen held it, the eighteen Wardens kneel at the pylons again, empty-handed this time, because they want to see. **Twist:** Arceus Lv 100 with the Legend Plate, 4 bars, :catch => :last_bar. Never on the Ruin Route (S265), never after the Gilded Chain. S294. | MASTERBALL, ABILITYPATCH x2; +5 pts |  | wired |

## Part 2. Full scripts of the wired quests (Chapters 1–4, and the Eevee Octave across the game)

Conventions: *italics* = narration box; **Name** _(expression)_ = a character line (`pf_say`: the face beside the box for the story cast with portrait art, else a name label); _(expression, bubble)_ = the rare speech-bubble beat;
[stage] = what the map event shows (the map builder stages it); [if ...] = a `Prismfall::Conditions` check; `> option` = a choice.

### The Quiet Way

#### The First Lesson (`EL_FIRST_LESSON`)

*Chapter 1 · Brother Teasel, the wayshrine by the Accord plaque (map 100) · rank 1 · 2 points · unlock `switch(103)`*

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

**Reward:** $200, ORANBERRY x3; told: KESTREL-1; +2 pts. **Touches:** Kestrel bond (+1 if you split the evidence, -1 if you tell on him).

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
  - *The Nickit peers down from the rafters. Kestrel pretends to be asleep.*
  - [continue: nickit]
  - [end scene]
- [stage] The Nickit dives into the hay. Kestrel sits up in his bedroll with a bramble tart in each hand.
- **Kestrel** _(angry)_: What.
- **Kestrel** _(annoyed)_: ...It brings them. I don't ask it to. It just turns up with pastry like I'm some kind of— don't look at me like that.
- **Kestrel** _(annoyed)_: They're Wenna's? Of course they're Wenna's. Nobody else in this dump can bake.
- **CHOICE:** Kestrel has been eating stolen tarts.
  - > You could have just asked her.
    - **Kestrel** _(angry)_: Asked. Asked Wenna Hale for charity. While her daughter watches. No.
  - > Split the evidence?
    - *You hold out a hand. Kestrel stares at it, then puts a tart in it.*
    - **Kestrel** _(deadpan)_: ...Fine. You're an accessory now.
    - [effects: KESTREL+1]
  - > I'm telling Wenna.
    - **Kestrel** _(angry)_: Go on, then. Tell her the Vane boy's a thief. She'll love that. Everyone does.
- *The Nickit plants itself in front of its hoard and growls at you, every hair on end.*
- **Kestrel** _(smug)_: It thinks you're after the stash. Fight it if you want it. It likes winners.
- **Kestrel** _(deadpan)_: Clearly it has awful taste. It picked me.
- [continue: nickit]

**Scene `nickit`** (event: `pf_quest_run(:EL_TART_THIEF, :nickit)`)

- [battle] Nickit Lv 7 (STAKEOUT)
  - on caught:
    - **Kestrel** _(neutral)_: Huh. It went with you.
    - **Kestrel** _(annoyed)_: Feed it. It gets mean when it's hungry. So do I. Unrelated.
    - [quest step: return]
  - on won:
    - *The Nickit scrambles up into the rafters to sulk. It'll come down when it's hungry.*
    - **Kestrel** _(deadpan)_: You knocked out the pastry thief. Real heroic.
  - on lost:
    - **Kestrel** _(smug)_: You lost to a pastry thief.
    - **Kestrel** _(deadpan)_: ...Don't tell anyone. They'd think less of both of us.

**Scene `return`** (event: `pf_quest_run(:EL_TART_THIEF, :return)`)

- **Wenna** _(neutral)_: Well? Who's my thief?
- [if `quest_flag(:SELF, :told)`]
  - *You tell her about the Nickit, and the loft, and Kestrel.*
  - **Wenna** _(sad)_: Kestrel. Oh, that boy.
  - **Wenna** _(neutral)_: He's been sleeping in that loft since he was twelve. And I've been baking two dozen too many since about then.
  - **Wenna** _(neutral)_: I thought it was the gulls getting the extras. Turns out it was the right mouth all along.
  - [quest complete: told]
- [else]
  - *You tell her about the Nickit. Just the Nickit.*
  - **Wenna** _(deadpan)_: Mm. And this Nickit's about Kestrel's height, is it? Scowls a lot?
  - **Wenna** _(happy)_: Don't fret, love. I've known for years. I bake two dozen too many on purpose.
  - [quest complete: kept]
- **Wenna** _(neutral)_: I'll leave a plate by the station door from now on. Nobody has to ask anybody for anything.

#### The Scarecrow Walks (`EL_SCARECROW`)

*Chapter 1 · Coll Hale, the Hale farmhouse (map 523) · rank 1 · 2 points · unlock `switch(103)`*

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

*Chapter 1 · the Dockmaster, the Dockmaster's House (map 107) · rank 1 · 2 points · unlock `switch(101) && switch(103)`*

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
- *Your badge case hums its three-note chord. The Wattrel's feathers stand up with static, and it drops onto your shoulder like it was always going to.*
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

*Chapter 2 · Sister Hollin, the Saltmere Lantern House (map 140) · rank 1 · 3 points · unlock `switch(103)`*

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

*Chapter 2 · Marguerite Fane, the Lantern Theatre paint loft (map 145) · rank 1 · 1 points · unlock `badges >= 1 && switch(108)`*

The Mourner walked straight through the Pageant's painted sky. The scene-painter needs a new backdrop, and a second opinion.

**Quest log steps:** `ask`: Help Marguerite Fane and her Smeargle choose the colours for the new backdrop.

**Reward:** +1 pts. **Touches:** the colours you pick decide the Smeargle's moves (Water/Ice, Ghost, Fairy or Ground coverage); Brush joins you in EL_BRUSH_COMES_HOME (12 badges: Smeargle is A-band, Act IV).

**Scene `offer`** (event: `pf_quest_run(:EL_PAINT_LOFT, :offer)`)

- [stage] The paint loft. A torn backdrop of the Plates falling hangs from the rigging with a person-shaped hole in it.
- **Marguerite Fane** _(angry)_: Eleven weeks, that sky took. Eleven. And a man in a bark mask walks through it like a curtain.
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

- **Marguerite Fane** _(shocked)_: He's... he's painted Dorian's face in the corner. He always paints Dorian's face in the corner.
- **Marguerite Fane** _(happy)_: That's how I know he's better.
- [stage] Brush finishes, puts down his tail, and walks over to stand beside you. Then he looks back at the rigging: eleven more backdrops, rolled and waiting.
- **Marguerite Fane** _(neutral)_: Oh, I see. He wants to go with you. Painters do.
- **Marguerite Fane** _(sad)_: Not yet, though. The whole Pageant's sets are his to finish, and he never leaves a sky half done.
- **Marguerite Fane** _(happy)_: Come back when you're somebody, Warden. Twelve seals, say. He'll be done, and you'll have something bigger for him to paint.

#### Something Bigger to Paint (`EL_BRUSH_COMES_HOME`)

*Chapter 14 · Marguerite Fane, the Lantern Theatre paint loft (after A Hole in the Sky, 12 badges) (map 145) · rank 1 · 0 points · unlock `badges >= 12 && quest_done(:EL_PAINT_LOFT)`*

Marguerite says Brush has finished the Pageant's sets.

**Quest log steps:** `ask`: Brush is waiting in the Lantern Theatre paint loft.

**Reward:** +0 pts. **Touches:** Gives Brush the Smeargle with the palette chosen in A Hole in the Sky.

**Scene `home`** (event: `pf_quest_run(:EL_BRUSH_COMES_HOME, :home)`)

- **Marguerite Fane** _(happy)_: There you are. Twelve seals! I said somebody, I didn't mean the whole Accord.
- **Marguerite Fane** _(neutral)_: He finished the last sky last week. Then he sat by the door. Every day. Facing the street.
- [stage] Brush is already at your side, tail-brush up, the colours you picked dried into the fur.
- **Marguerite Fane** _(happy)_: Go on. Paint something bigger. Both of you.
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

*Chapter 2 · Brother Teasel, the Ferrow's Landing wayshrine (map 100) · rank 1 · 3 points · unlock `badges >= 1 && switch(105)`*

Since your badge, folk on the orchard lane hear chiming at night, like hooves on glass.

**Quest log steps:** `ask`: Go into the Glassed Orchard (only you can) and follow the chiming. · `follow`: Follow the glass hoofprints deeper into the Orchard. · `foal`: The hoofprints end at the oldest glassed tree.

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

**Quest log steps:** `ask`: Go into The Rehearsal (only you can) and watch the loop. Find out what doesn't belong. · `loop`: Watch the loop three times. Each time, something is a little different. · `finish`: You know who is playing every part. Finish the scene.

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

*Chapter 3 · Lyra of the Octave, under the Lantern House tree, Briarwick; the moss-stone in Gossamer Wood (524) (map 120) · rank 1 · 3 points · unlock `badges >= 1`*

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
- **Woman with crate** _(neutral)_: You're unlisted too, I hear. NULL. Nobody's counting you. They've picked you; they were in your sleeve before you asked.
- **Woman with crate** _(neutral)_: Not yet, though. Look at them. They'd fit in a thimble, and the roads are all Harbour Offices.
- **Woman with crate** _(happy)_: I'll keep them in the teapot till they're bigger, and send them on. They'll find you. They found you once.
- [receive Tandemaus "Plus-One" Lv 6 (PICKUP)]
- [quest complete]

#### The Crown in the Sand (`EL_SAND_CROWN`)

*Chapter 2 · the sand-sculptor, the sand Crown on Marram Down (map 528) · rank 1 · 3 points · unlock `badges >= 1 && switch(108)`*

Since the Pageant went grey, someone walks out from Saltmere and kicks down the sand Crown on Marram Down every night. Every morning it's back, taller. The sculptor didn't rebuild it.

**Quest log steps:** `ask`: Watch the sand Crown on Marram Down after dark. · `report`: Tell the sand-sculptor what has been rebuilding her Crown.

**Reward:** TM54; centrepiece: STARDUST x2, RES+1; +3 pts. **Touches:** the Pageant hijack (Ch2 key event): Saltmere's anger at the Sovereign; Resonance (Harmony +1 if you leave the Sandygast to be the Crown).

**Scene `offer`** (event: `pf_quest_run(:EL_SAND_CROWN, :offer)`)

- **Sand-sculptor** _(angry)_: Every night since the Pageant, somebody walks out from Saltmere and kicks my Crown in.
- **Sand-sculptor** _(neutral)_: 'Ask your Sovereign!' they shout. As if the Sovereign's ever been to Marram Down. As if he'd notice a sand Crown.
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
- [stage] Moonlight on the dunes. Footsteps on the Saltmere road: a man in a Pageant-goer's good coat, red in the face.
- **Pageant-goer** _(angry)_: Ask your Sovereign! ASK HIM! Three hundred years of--
- *He kicks the Crown. His boot goes in up to the ankle. The sand closes round it.*
- **Pageant-goer** _(shocked)_: It's got me! The Crown's got me! I take it back! Long live the Sovereign!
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

**Quest log steps:** `ask`: Find what is humming in Cocoonfall Hollow. · `wait`: A small glass cocoon by the Matriarch's nest hums one note under your badge case's chord. It is waiting for a third note (Badge 3).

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
  - *You hold your badge case near it. The case answers with its own chord: the Footlight's note and the Weft's.*
  - *The cocoon's note sits just under them, patient, as if it's waiting for a third.*
- [if `badges >= 3`]
  - [continue: hatch]
- [else]
  - [if `quest_step(:SELF) == :wait`]
    - *The little cocoon hums under the glass. Your case has two notes. It wants three.*
  - [quest step: wait]

**Scene `hatch`** (event: `pf_quest_run(:EL_MATRIARCH_HUM, :hatch)`)

- *Your badge case sounds three notes together: the Footlight, the Weft, and the new one from Ebbmouth. The cocoon's hum climbs to meet them.*
- *The glass cracks like ice on a pond. A Joltik tumbles out, fizzing, and looks up at you with four bright eyes.*
- [if `choice(:ch2_matriarch) == :soothe`]
  - *It remembers you. You sat with its mother all night while she calmed.*
  - *It climbs your sleeve and settles in your collar, humming in tune with the case.*
  - [receive Joltik Lv 22 (COMPOUNDEYES)]
  - [quest complete: soothed]
- [else]
  - *It sees your hand, and the static goes out of its fur. It remembers the hand that emptied its mother.*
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

*Chapter 10 · Juno, the Heartgarden, Verdance (map 294) · rank 3 · 4 points · unlock `badges >= 8 && switch(125)`*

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
    - **Thornguard Sentry** _(angry)_: Well, look who wandered out of Crownhaven's mess. Still carrying that cracked key for Meridian, outsider? Say something!
    - **CHOICE:** Second Chapel — the Thornguard blocks half the flagstone path.
      - > "I don't work for Meridian."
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

#### Ines's Travel Trunk (`SQ_INES_TRUNK`)

*Chapter 0 · Professor Larch, Tidewatch Research Station (map 103) · rank 1 · 1 points · unlock `badges >= 0`*

Unpack your mother's travel trunk in Tidewatch's spare bunk and examine the faded Choir ticket inside.

**Quest log steps:** `ask`: Inspect Ines's travel trunk at Tidewatch Station.

**Reward:** SOOTHEBELL; +1 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:SQ_INES_TRUNK, :offer)`)

- **Larch** _(neutral)_: Before you bolt for the coast road — stop. Your mother's salt-stained trunk is still tucked beside the spare bunk, and the brass hasp finally took oil.
- **Larch** _(sad)_: I didn't rummage past the top shawl, though half the Sanctuary starters kept scratching at the cedar lid every time the foghorn blew. Something in the lining hums.
- **Larch** _(neutral)_: Look there under the folded sheet music: a faded Crownhaven Prism Choir ticket, inked on the stub in matching silver pen — 'Ines' and 'Morwen Vane — AF 289'.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:SQ_INES_TRUNK, :resolve)`)

- **CHOICE:** **Larch**: You're squinting at the stub like your mother used to squint at a sharp note. What's on your mind?
  - > Ask who Morwen Vane was to my mother.
    - **Larch** _(sad)_: The finest contralto ever to sneak out of Choir rehearsal early — and once the Ghost Warden of Antumbra. They shared one silver tuning-fork between them.
    - **Larch** _(neutral)_: When people in Crownhaven stopped saying Morwen's name out loud, Ines never scratched hers off that stub. Keep that in mind if you ever meet her boy on the cliffs.
  - > Point out my starter sniffing the brass bell inside.
    - [se]
    - **Larch** _(surprised)_: Well now — look at your foreign partner nudging that tarnished bell with its nose! Not a flicker of Imprint static in its fur, either.
    - **Larch** _(smug)_: Fascinating. A NULL traveler and an overseas starter both drawn to old brass that's never touched a Meridian wire. Remind me to write that down before my kelp tea goes cold.
  - > I'll unpack the rest in a minute.
    - **Larch** _(neutral)_: Take your time. The trunk's waited ten years; it can manage five minutes.
    - [end scene]
- [se]
- **Larch** _(happy)_: Take the Soothe Bell from beneath the ticket, \PN. Ines kept it wrapped in felt so it wouldn't ring on the ferry — let it ring on the road now.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:SQ_INES_TRUNK, :after)`)

- **Larch** _(neutral)_: I locked the Choir stub back inside the dry cedar lining for you. Come drink terrible kelp tea whenever you need a quiet bunk.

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
- **Kaito** _(neutral)_: Even Riolu's tugging its own little wrist-wrap straight, though it keeps tilting its ears at your chest instead of the mat. Ten minutes of breath-and-footing before dark?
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
    - **Kaito** _(sad)_: ...Sharp eyes. Riolu hates iron latches snapping shut behind it, and your Aura's quiet as deep snow — threw the pup off its rhythm.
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

Calm a furious wild Mankey troop agitated by a Meridian Lattice hum along Hale's Bramble.

**Quest log steps:** `ask`: Share calm berries with the Mankey troop on Windfall Row.

**Reward:** PECHABERRY x5, Mankey Lv 14 (DEFIANT); +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PD_MANKEY_ORCHARD, :offer)`)

- [script]
- **Orchard Hand** _(panic)_: Duck! That's the third windfall peach slung past my ear! Meridian's roadside Lattice relay buzzed once at noon and set off the whole ridge!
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
  - > Whistle low to drown out the Meridian relay hum.
    - [se]
    - [script]
    - **Orchard Hand** _(surprised)_: Smart! The alpha's ears swiveled right away from the humming pylon and locked onto your tune — then it scooped two Pechas straight out of the hamper!
    - **Orchard Hand** _(happy)_: Meridian promises warm orchards in winter, then lets their wires drive the wildlife half-mad. You've got real calm in you, traveler.
  - > Let me check my pack first.
    - **Orchard Hand** _(panic)_: Don't take long — those cider barrels won't survive another volley!
    - [end scene]
- [script]
- **Orchard Hand** _(happy)_: Ha! Look who hopped down and thumped your boot with its tail — the boldest Mankey wants to travel with you! Take these extra Pecha Berries for the road, too.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_MANKEY_ORCHARD, :after)`)

- **Orchard Hand** _(happy)_: Fence is still standing and the rest of the troop's snoring in the sunny boughs. Best afternoon's peace we've had since Meridian strung that relay.

#### Two Seats on the Breakwater (`CB_JUNO_KESTREL_1`)

*Chapter 2 · Juno, Saltmere Harbour (map 140) · rank 1 · 2 points · unlock `badges >= 0`*

Mediate Juno and Kestrel's first twilight clash over Saltmere's harbor lanterns.

**Quest log steps:** `ask`: Sit with Juno and Kestrel along the Saltmere breakwater.

**Reward:** EXPCANDYM x2, JUNO+1; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_JUNO_KESTREL_1, :offer)`)

- [script]
- **Juno** _(sad)_: \PN, tell him! Even Sweetpea tried rolling a salt-caramel wrapper onto his boot to cheer him up, and he STILL says nobody lights harbour lanterns for strangers anymore.
- **Kestrel** _(angry)_: Don't twist my words, Hale. Look at the quay ledger — every drop of whale-oil on this wall is taxed to paying merchant hulls. Nobody burns a wick for people who vanish by morning.
- **Juno** _(neutral)_: That Wingull just tried nicking my snack cone and you flicked a pebble to shoo it off without even looking up, Kestrel. You care more than you let on.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_JUNO_KESTREL_1, :resolve)`)

- **CHOICE:** **Kestrel**: Hmph. Coat's too thin for this sea-wind anyway. Go on then, \PN — settle it so she stops lecturing my boots.
  - > Back Juno — you light a lamp for whoever still needs the shore.
    - [script]
    - **Juno** _(happy)_: Yes! Hear that, Kestrel? Sweetpea's doing her little victory spin! Even one lantern on a foggy wall means somebody remembered you were out there.
    - **Kestrel** _(sad)_: ...Tch. Stop tapping my coat hem, you ridiculous berry. Fine. Maybe my grandmother still keeps Ferrow's lighthouse burning for the same stubborn reason.
  - > Meet Kestrel halfway — oil isn't free, so tend the lights that matter.
    - **Kestrel** _(surprised)_: ...Huh. Didn't expect you to count the cost. Fair enough — waste a lamp and it's dark when the real storm hits.
    - **Juno** _(happy)_: Wait — that STILL means lighting the breakwater tonight! Look, Kestrel's mouth twitched! You almost smiled, don't hide behind your collar!
  - > I'll let you two argue with the tide for now.
    - **Juno** _(sad)_: Don't leave me alone with Lord Grumpy-Coat! Come sit with us once you're free!
    - [end scene]
- [script]
- **Kestrel** _(neutral)_: Keep your voice down, Hale. Here — split these candies with your squad before the sea-mist ruins the paper, \PN. Don't make a speech about it.
- **Juno** _(happy)_: See? Best twilight truce in Saltmere! Thanks for sitting on the cold wall with both of us.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_JUNO_KESTREL_1, :after)`)

- **Juno** _(happy)_: All twelve harbour lanterns stayed lit past midnight — and I swear I saw Kestrel top off the last wick before he walked back to the inn.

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
- **Tamsin** _(sad)_: Meridian's salesmen keep telling me one Lattice wire replaces twelve looms. Easy to say when you've never felt how heavy a village's memory weighs in your palms.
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
- **Tamsin** _(happy)_: All forty ledgers labeled and dry. Take this heirloom Silk Scarf, \PN — woven long before Meridian ever strung a copper wire into Elowen.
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

*Chapter 4 · Aria of the Octave, the river steps, Ebbmouth; the Mill Quay wheel (167) (map 160) · rank 1 · 3 points · unlock `badges >= 2 && var(102) >= 4`*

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

**Quest log steps:** `ask`: Walk into Ebb Hollow (only you can) and read the names off Holmsby's boundary stones. · `coral`: The last stone is by the old eel-weir, under something white. · `return`: Bring the names back to the fisher at the Veil.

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

*Chapter 11 · Old Halla Brinesdottir, the Great Tally, Rimeholt (map 306) · rank 3 · 4 points · unlock `badges >= 9 && var(132) >= 7`*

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

*Chapter 11 · Old Torstein, the ice-fishing flats, Rimeholt (map 300) · rank 1 · 2 points · unlock `badges >= 9 && var(132) >= 7`*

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

*Chapter 11 · a net-mender of Net Row, the Sinking Quarter, Rimeholt (map 309) · rank 3 · 4 points · unlock `switch(128)`*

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
        - [trainer battle] MERIDIAN_DIRECTORATE Lieutenant (v8) on `:FROZEN_LAKE`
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

*Chapter 15 · Bersi Gullsong, Skaldfast (map 921) · rank 5 · 5 points · unlock `badges >= 13`*

Bersi wants to sing the war. Truthfully, for once. He needs a witness who stood on the glass.

**Quest log steps:** `ask`: Tell Bersi what really happened on the Glass Dunes. · `sing`: Hear the saga in the great hall of Skaldfast.

**Reward:** Lapras "Saga" Lv 45 (WATERABSORB); +5 pts. **Touches:** War choices (war_climax / war_terms): the saga's words follow what you chose.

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
    - [if `flag(:WAR_STOPPED)`]
      - **Bersi Gullsong** _(happy)_: 'And between two drawn banners stood one traveller who refused to feed the fire — and both hosts laid their steel down on the glass.'
    - [else]
      - **Bersi Gullsong** _(sad)_: 'Steel met steel upon the molten plain, and the smoke wrote names neither Dominar nor Thane could unsay before dusk.'
    - *Silence holds the whole timber hall for five long heartbeats — deeper than any cheer.*
    - **Bersi Gullsong** _(happy)_: They heard every word. Take this great Lapras of Skaldfast's own line — a witness's mount, earned in truth.
    - [quest complete]
  - > Sing of the pride that marched both legions into the desert in the first place.
    - [quest step: sing]
    - [se]
    - *Bersi strikes one bare chord on his harp and sings without flinching of proud banners, empty ration-sleds, and the bone-carters who buried both sides alike.*
    - **Bersi Gullsong** _(neutral)_: Not a single jarl shouted me down. That's what a true saga sounds like.
    - **Bersi Gullsong** _(happy)_: Take this Lapras of Skaldfast's royal fjord — the Tally honours a witness who won't flatter kings.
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
- **Wenlow** _(neutral)_: My childhood friend Teo says I'm wasting bandages on dock-birds, but Dr. Corvin Mott over in Mirefen promised to read my clinic notes if I keep this tin stocked and my stitches neat.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_WENLOW_DOCKS, :resolve)`)

- **CHOICE:** **Wenlow**: Chansey's got the ointment jar ready! Give me a hand before this big fellow snaps my thumb off?
  - > Steady the eldest Pelipper's bill and hold the wing-splint straight.
    - [script]
    - [script]
    - **Wenlow** _(happy)_: Boom — cleanest figure-eight wrap I've tied all month! Hear that happy bill-clack? Chansey even slid it a spare berry from her pouch.
    - **Wenlow** _(blush)_: You didn't flinch once when it flapped salt in our eyes. Wish Teo had half your patience before he runs off to argue with harbour patrols.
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
- **Harbour Pilot** _(panic)_: Oi — mind the splash! Meridian's shiny electric sluice-winch jammed solid the second the Ebb tide stuttered, and now a whole pod of Wailmer's boxed in behind the iron weir!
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
    - **Harbour Pilot** _(happy)_: Should've never traded iron cranks for Meridian's finicky motors in the first place!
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
- **Anja** _(sad)_: I let Meridian's heating Lattices crack this lake's bones to keep Rimeholt's cribs warm, and it took a grieving ghost in a whiteout to mark the rotten ice I wouldn't admit was there. Help me light a proper hearth-lantern on the cairn?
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

### The Prize Exchange

#### Form 7-B (`ZE_FORM_7B`)

*Chapter 1 · Grant Kiosk P-3NNY, the Quarantine Customs Hall, Ferrow's Landing (map 108) · rank 1 · 2 points · unlock `switch(103)`*

CALL FOR PROPOSALS #0001: DISPOSAL OF UNCLAIMED LIVESTOCK, CRATE 7-B. BOUNTY: $500.

**Quest log steps:** `ask`: Read Crate 7-B's paperwork at the customs kiosk. · `stamps`: Form 7-C (adoption) needs three stamps: Tidewatch Station, the Dockmaster, and the customs duty officer. · `warm`: The Charcadet in Crate 7-B is freezing. Take it up to the lighthouse lamp. Hesper keeps it there until you hold two badges.

**Reward:** disposed: $500, MERIDIAN+1; adopted: POTION x2; +2 pts. **Touches:** Meridian standing (+1 if you sign the disposal form); the Charcadet is collected after Badge 2.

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
    - *A Meridian tech wheels the crate away. As it passes, she murmurs: "I'll make sure it's somewhere warm. Somewhere."*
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

*Chapter 2 · Grant Kiosk P-3NNY, any P-3NNY kiosk (Ferrow's Landing, Saltmere, Ebbmouth) (map 108) · rank 1 · 2 points · unlock `switch(103)`*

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

**Reward:** $300; meridian: $1500, MERIDIAN+1; guild: MARISOL+1; larch: EXPCANDYS x2; +3 pts. **Touches:** Meridian standing or Marisol bond, depending on who gets the recordings (foreshadows Larch's tide data in Ch4).

**Scene `offer`** (event: `pf_quest_run(:ZE_LATTICE_HUM, :offer)`)

- **P-3NNY** _(happy)_: HELLO AGAIN. I AM P-3NNY/2. I AM NOT THE SAME KIOSK. I HAVE BEEN TOLD TO SAY THAT.
- **P-3NNY** _(neutral)_: THE LATTICE MAKES A SOUND WHEN THE RIVER STUTTERS. MERIDIAN WOULD LIKE TO KNOW WHAT SOUND. FOR SCIENCE. AND FOR LIABILITY.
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
- **P-3NNY** _(neutral)_: (MERIDIAN IS MORE EQUALLY VALUED.)
- **CHOICE:** Who gets the recordings?
  - > Meridian, through the kiosk.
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

**Reward:** $800, CELLBATTERY x2; unknown: RES+1; fault: $800, MERIDIAN+1; +3 pts. **Touches:** The Octave: Cadence (3 of 8 in gym order); Meridian standing if you file it as a Lattice fault.

**Scene `offer`** (event: `pf_quest_run(:ZE_OCTAVE_OFF_BEAT, :offer)`)

- [stage] The Lowlight steps after dark. A woman in a cut-down Choir robe drums on a stack of paint tins, fast, in fours. A Jolteon bristles beside her in time. Every fourth beat, the streetlamps on the block flicker.
- **Cadence** _(deadpan)_: If you're from Meridian, I've got a permit. If you're not, I haven't got a permit.
- **Cadence** _(neutral)_: Cadence. Octave. Yes, that Octave. The Choir pays in hymns. Meridian pays in money. I tune their Lattice junctions on nights. Guess which one buys noodles.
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
        - **P-3NNY** _(happy)_: REPORT FILED: TUNING FAULT, BLOCK 9. MERIDIAN WILL CORRECT IT. BOUNTY RELEASED.
        - **Cadence** _(deadpan)_: They'll send someone to fix it. It'll be me. On nights. Fine.
        - [the Octave remembers that you helped Cadence: the gauntlet order]
        - [quest complete: fault]
  - on lost:
    - **Cadence** _(deadpan)_: Off your beat, that. Come back when you've got one.

**Scene `after`** (event: `pf_quest_run(:ZE_OCTAVE_OFF_BEAT, :after)`)

- **Cadence** _(neutral)_: Snare still drums. The lamps don't. Best of both.

**Scene `after_shatter`** (event: `pf_quest_run(:ZE_OCTAVE_OFF_BEAT, :after_shatter)`)

- [stage] The Concourse, after the Shatter. Cadence sits on an upturned paint tin by the lift-grilles, not drumming. Her Jolteon lies across her feet.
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
- *The card reads: THIS UNIT IS UNDER OBSERVATION. PLEASE DO NOT ENCOURAGE IT. - MERIDIAN VENDING.*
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

*Chapter 5 · Helpdesk Rotom, Meridian Spire lobby, Lumen City (map 185) · rank 1 · 3 points · unlock `badges >= 12`*

Walk a form through the Spire's three lobby desks. The form is to cancel the form.

**Quest log steps:** `ask`: Get Form 0 (Cancellation of Form 0) stamped at Records, Approvals and Compliance. · `return`: Every desk has stamped it. Take Form 0 back to the helpdesk.

**Reward:** Porygon Lv 24 (DOWNLOAD); +3 pts. **Touches:** 15_COMEDY Zenith bit 'Customer Support'.

**Scene `offer`** (event: `pf_quest_run(:ZE_CUSTOMER_SUPPORT, :offer)`)

- [stage] The helpdesk in the Spire lobby: a brass console with a Rotom living in its screen, wearing a headset it has no ears for.
- **Helpdesk Rotom** _(happy)_: THANK YOU FOR CONTACTING MERIDIAN. YOUR CALL IS IMPORTANT TO US. YOU ARE CALLER NUMBER ONE. YOU HAVE ALWAYS BEEN CALLER NUMBER ONE.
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
- **Helpdesk Rotom** _(neutral)_: IT IS NOT MERIDIAN PROPERTY. IT IS NOT ANY FORM. PLEASE TAKE IT. PLEASE RATE YOUR EXPERIENCE. NOW. NOW IS THE TIME.
- [quest complete]

#### Ten Years of Light (`ZE_LOWLIGHT_LAMPS`)

*Chapter 6 · a Lowlight lamp-tender, the Lowlight (Shattered) (map 608) · rank 2 · 3 points · unlock `switch(114) && badges >= 12`*

After the Shatter, someone has been lighting small lamps at the feet of the glassed people. Nobody admits to it.

**Quest log steps:** `ask`: Find who lights the Lowlight lamps. · `shrine`: Visit Dex's shrine at dusk.

**Reward:** Pichu "Spark" Lv 25 (LIGHTNINGROD), RES+1; +3 pts. **Touches:** Dex shrine (S164); Homecoming foreshadowing.

**Scene `offer`** (event: `pf_quest_run(:ZE_LOWLIGHT_LAMPS, :offer)`)

- **Lowlight Lamp-Tender** _(sad)_: Ten years I've kept oil in these stairwell lanterns. Nobody ever left me spare wicks.
- **Lowlight Lamp-Tender** _(sad)_: Yet every dusk since the Shatter, little glass bulbs are glowing at the feet of the glassed folk on the stairs.
- **Lowlight Lamp-Tender** _(neutral)_: They always start at young Dex's shrine on the east landing. Whoever lights them runs at the first echo of a boot.
- **Lowlight Lamp-Tender** _(neutral)_: Don't chase it. Whatever it's carrying, it's already afraid of losing one more thing. Sit with it at dusk instead?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:ZE_LOWLIGHT_LAMPS, :resolve)`)

- **CHOICE:** **Lowlight Lamp-Tender**: Dusk is settling over the quiet stairwells. Sit still beside Dex's shrine?
  - > Sit quietly beside Dex's shrine and wait.
    - [quest step: shrine]
    - [pause]
    - [stage] A soot-streaked Pichu creeps out from behind a brick, dragging a wire bulb bigger than its ear, and sets it beside Dex's boot.
    - [script]
    - [stage] It touches both cheeks to the brass base and lights the bulb gold, then sees your empty, still hands and hops into your palm.
    - **Lowlight Lamp-Tender** _(sad)_: ...So that's our lamplighter. Not anyone's partner. Just a little thing keeping the dark off Dex.
    - **Lowlight Lamp-Tender** _(happy)_: Guess it decided nobody should walk the dark alone. Looks like it picked you to walk with.
    - [quest complete]
  - > I'll return at dusk.
    - **Lowlight Lamp-Tender** _(neutral)_: Sit real still when you come back. Whoever lights those lamps is shy.

**Scene `after`** (event: `pf_quest_run(:ZE_LOWLIGHT_LAMPS, :after)`)

- **Lowlight Lamp-Tender** _(happy)_: The neighbours took over lighting the stair lamps every evening now, so Spark doesn't have to carry it alone.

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
- **Lumen Arcade Manager** _(panic)_: Meridian's warranty doesn't cover possessed kitchenware. Help me corner them before Corporate visits!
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

**Reward:** +4 pts. **Touches:** Meridian standing vs the smugglers.

**Scene `offer`** (event: `pf_quest_run(:ZE_COURIER, :offer)`)

- **Anchor-Smithy Pilot** _(neutral)_: Embargo inspectors hit the north mooring in ten minutes. Wren's Folly needs this key-ring up at Mast Glacier before they lock her keel.
- **Anchor-Smithy Pilot** _(sad)_: Fair warning: the ring jingles when nobody's holding it. Don't ask. And don't drop it over the cliff edge.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:ZE_COURIER, :resolve)`)

- [quest step: inspect]
- [stage] Halfway up the frosted mooring ramp, the brass key-ring floats off your palm and blinks two silver eyes: a Klefki clutching the ignition keys.
- [script]
- **Meridian Inspector** _(angry)_: Hold it, traveller! Hand over that vessel's ignition keys under Meridian Harbour Code.
- **CHOICE:** **Meridian Inspector**: The keys. Now. The jingling ones you're pretending not to hear.
  - > Pocket the Klefki: "Never saw any keys, Officer." (+Klefki, Hollow+1)
    - [se]
    - **Anchor-Smithy Pilot** _(happy)_: Spare key's in my boot! Keep the little lockpick, kid. It likes you better anyway!
    - [stage] Up on the gangway the pilot cuts the mooring lines, and Wren's Folly lifts into the gale right over the inspector's hat.
    - [script]
    - **Meridian Inspector** _(shocked)_: ...Which vessel was that?
    - [receive Klefki Lv 50 (PRANKSTER)]
    - [effects: HOLLOW+1]
    - [quest complete]
  - > Hand the key-ring to the inspector. (Meridian+1, $5000)
    - **Meridian Inspector** _(happy)_: Sensible citizen. Meridian appreciates orderly airspace. Take $5,000 for your trouble.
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

**Reward:** ABILITYPATCH; +5 pts. **Touches:** Magnus / Meridian politics (MAGNUS_KEPT_FAITH flavour).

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
    - [trainer battle] SCIENTIST Thora (v0) on `:FACTORY`
      - on won:
        - [heal]
        - **Registrar Odalys Venn** _(neutral)_: Round Two — Stress Test under live load!
        - [trainer battle] SCIENTIST Emeric (v0) on `:FACTORY`
          - on won:
            - [heal]
            - **Registrar Odalys Venn** _(shocked)_: Final Round — Meridian's champion entrant! Watch out — the surge is blowing the floor to Scrapyard!
            - [trainer battle] MERIDIAN_DIRECTORATE Grane (v0) on `:FACTORY`
              - on won:
                - **Registrar Odalys Venn** _(sad)_: ...I owe you an honest admission. Every year for twelve years, that bracket was quietly weighted for Meridian's corporate teams.
                - **Registrar Odalys Venn** _(happy)_: And you tore straight through it anyway. Take the Ability Patch — you're Zenith's true Laureate.
                - [if `flag(:MAGNUS_KEPT_FAITH)`]
                  - **Registrar Odalys Venn** _(happy)_: Even Chief Engineer Magnus sent a note down from the balcony: 'Good. Build it honest next time.'
                - [quest complete]
              - on lost:
                - **Registrar Odalys Venn** _(sad)_: Meridian's final floor entrant took that round! Re-tune your squad and challenge the Bout again.
          - on lost:
            - **Registrar Odalys Venn** _(sad)_: Round Two stalled out! Tune up and step back on the floor whenever you're ready.
      - on lost:
        - **Registrar Odalys Venn** _(sad)_: Calibration tripped in Round One! Adjust your lineup and re-enter anytime.
  - > Let me tune my party first.
    - **Registrar Odalys Venn** _(neutral)_: The Factory floor stays lit whenever you're ready to enter.

**Scene `after`** (event: `pf_quest_run(:ZE_LAUREATE, :after)`)

- **Registrar Odalys Venn** _(happy)_: Your name is engraved right on the brass Laureate plaque — and Meridian hasn't touched the bracket rules since.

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
    - **Tamsin** _(happy)_: Nice and taut — Galvantula caught the last stray spark right off the seam! Look at that stitch line: cleaner than anything off a Meridian press.
    - **Rook** _(blush)_: ...Wait. Emerald actually looks weirdly good against the black cuff. Don't look at me like that, Loom, I'm complimenting your craft!
  - > Cup a hand over Rook's Rotom lens before it uploads the rip.
    - [script]
    - **Rook** _(happy)_: LIFESAVER! You hear that, Rotom? \PN understands brand preservation — stop giggling behind the bezel!
    - **Tamsin** _(smug)_: Done. One insulated emerald hem, zero exposed copper. Next time buy cloth that survives a drizzle instead of a billboard flash, Calder.
  - > I'll step out of frame for a second.
    - **Rook** _(panic)_: Don't walk away while she's holding a steel needle near my ribs!
    - [end scene]
- **Rook** _(happy)_: Okay, okay — Elowen needlework officially destroys Meridian vinyl. Take this Magnet, \PN, and if anyone at the Gala asks about the green thread, tell them it's limited-edition!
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
- **Dex** _(happy)_: HEY! Fizzbolt cold out the bucket — oh wait, you're the trainer with the cool starter! Check out my Yamper barking at that busker's microphone cable!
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
- **Rook** _(sad)_: I gave her my backup Rotom relay so Briarwick never loses storm-warning when Meridian's grid coughs. Didn't deserve the spotlight, \PN. Definitely didn't deserve Lowlight.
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
- **Lowlight Warden** _(sad)_: Meridian's repair crews lit up the Spire terraces first and left Lowlight's tenements pitch-black. Funny how quick they forget whose meters paid for the winter Lattice.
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
- **Lowlight Warden** _(happy)_: Warm light from cellar to roof, and nobody owes Meridian a single credit for it. Take this Light Clay with all of Lowlight's thanks, \PN.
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

*Chapter 6 · Lowlight Carpenter, Lowlight Memorial Step (map 608) · rank 2 · 2 points · unlock `badges >= 4`*

Build a rainproof awning over Dex's memorial step beside his faithful Yamper.

**Quest log steps:** `ask`: Help brace the timber awning over the Lowlight steps.

**Reward:** SHELLBELL; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:SQ_DEX_AWNING, :offer)`)

- [script]
- **Lowlight Carpenter** _(sad)_: Keep your voice low, friend — don't want to startle him. Dex's Yamper hasn't budged off these concrete steps since the Shatter, not even when the cold rain pours straight down his ears.
- **Lowlight Carpenter** _(neutral)_: Some kid in a plain dark hoodie's been sneaking down at three in the morning to leave warm stew beside the Fizzbolt cans, only the wind keeps soaking the little lantern shrine.
- **Lowlight Carpenter** _(sad)_: I milled four cedar posts and a sloped plank roof out of dry crate-wood. If you can hold the north beam plumb while I drive the wooden pegs, that pup won't spend another night shivering.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:SQ_DEX_AWNING, :resolve)`)

- **CHOICE:** **Lowlight Carpenter**: Drizzle's picking up off the roof-gutters. Ready to raise the awning?
  - > Brace the north cedar post straight while he drives the pegs.
    - [se]
    - [script]
    - **Lowlight Carpenter** _(happy)_: Tight as a ship's mortise! Hear that? Rain's drumming on cedar instead of his back — look at him trot underneath, shake the drops off his ruff, and curl right up by the warm lantern.
    - **Lowlight Carpenter** _(sad)_: One small yip, and down went his chin on his paws. Good boy, Yamper. Stay dry till your boy wakes up.
  - > Set the pegs firm and tuck a dry cloth beside the Fizzbolt shrine.
    - [se]
    - [script]
    - **Lowlight Carpenter** _(sad)_: ...Look at him sniff your sleeve, then curl straight onto that dry cloth right under the new eaves. You knew Dex before the night broke, didn't you?
    - **Lowlight Carpenter** _(neutral)_: Then we're both keeping his corner dry until he comes back to finish his joke.
  - > Give me a moment first.
    - **Lowlight Carpenter** _(neutral)_: Take your time, friend. Timber's cut and waiting whenever your hands are free.
    - [end scene]
- **Lowlight Carpenter** _(happy)_: Dry as a hearth now, and the wind can't touch his ears anymore. Take this Shell Bell I found wedged in my toolbox — feels right that it travels with someone who remembers Lowlight.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:SQ_DEX_AWNING, :after)`)

- [script]
- **Lowlight Carpenter** _(neutral)_: Awning hasn't leaked a drop, and Yamper's stew bowl was licked clean before dawn again. Whole block watches out for him now.

#### Ruin Contract: Cross-Wire the Lattice (`RUIN_CT_GRID_LEAK`)

*Chapter 16 · Sump Courier, Cogsworth Back-Alley Conduit (Altered Act IV) (map 400) · rank 1 · 4 points · unlock `ruin_act4`*

Smuggle Meridian's substation ciphers straight into the Sump Barons' hands.

**Quest log steps:** `accept`: Take the blank cipher-tape from the Sump Courier. · `leak`: Break through the Directorate guard and copy the Lattice keys.

**Reward:** $20000, CHOICESPECS; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:RUIN_CT_GRID_LEAK, :offer)`)

- *Sump Courier: Give us Magnus's substation keys and we'll give Meridian a night they won't forget.*
- [quest accepted]
- [quest step: leak]

**Scene `resolve`** (event: `pf_quest_run(:RUIN_CT_GRID_LEAK, :resolve)`)

- [battle]
- *You copy the Lattice ciphers and drop them down the Sump chute. Sirens begin wailing below Cogsworth.*
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:RUIN_CT_GRID_LEAK, :after)`)

- *Sump Courier: Half the grid is already bleeding sparks into the lower tiers. Worth every coin.*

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

*Chapter 21 · Corvin, Corvin Mott's Infirmary, Mirefen (map 223) · rank 1 · 2 points · unlock `badges >= 18`*

CHALK, IN A ROUND HAND THAT NOBODY HAS RUBBED OUT: INFIRMARY NEEDS VISITORS. NOT DOCTORS. JUST VISITORS. - W.

**Quest log steps:** `ask`: Corvin asks you to do what Wenlow did: sit with the Quiet Ward's patients. · `beds`: Sit with three of the Quiet Ward's patients. · `return`: Tell Corvin how the visits went.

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

**Reward:** $3000; +3 pts. **Touches:** Hollow vs Meridian standing.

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
- **Sump-Folk Grandmother** _(sad)_: Meridian routed our water quota uphill to the Spire gardens. My grandkids drink what comes off the brick.
- **CHOICE:** **Sump-Folk Grandmother**: So. Who are you going to tell?
  - > Reset the sluice locks so the carts reach Lock Four legally. (Harmony+2)
    - [se]
    - [stage] You crank the rusted sluice-wheel two notches east and re-chalk the cart schedule; clean runoff splits into Lock Four's basin.
    - **Sump-Folk Grandmother** _(happy)_: ...Look at that. Clear right down to the gravel.
    - [effects: RES+2]
    - **Charwell Char-Burner** _(happy)_: Didn't tell a soul, and the ledger still balances. Smartest fix this sump's seen all year. Here's your $3,000.
    - [quest complete]
  - > Report the skimming to Meridian's bridge auditors. (Meridian+1)
    - [effects: MERIDIAN+1]
    - **Directorate Clerk** _(neutral)_: Skimming logged and reclaimed. Standard compliance stipend issued.
    - **Charwell Char-Burner** _(neutral)_: Auditors sealed the carts and fined the alley. Clean manifests, anyway. Take your pay.
    - [quest complete]
  - > Pass the cart timings to Lantern Hollow. (Hollow+1)
    - [effects: HOLLOW+1]
    - **Hollow Runner** _(neutral)_: We'll guard Lock Four's barrels by night. Meridian doesn't get to meter clean water.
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

- **Iron Pit Announcer** _(happy)_: LADIES, GENTLEMEN, AND PEOPLE HIDING FROM MERIDIAN TAX COLLECTORS! Welcome to the Iron Pit!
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

**Reward:** $6000; +4 pts. **Touches:** Meridian vs Hollow standing; Mandate state.

**Scene `offer`** (event: `pf_quest_run(:NA_LIFT_STRIKE, :offer)`)

- **Lift-Workers Steward** _(angry)_: Three lifts snapped cables last month, and Voss docked our hazard pay for 'maintenance delays'.
- **Lift-Workers Steward** _(angry)_: Every cage between Zenith and Nadir stays braked until they bolt steel safety brakes on the shafts!
- **Directorate Officer** _(angry)_: Step off the counterweight, kid. Meridian freight moves by sunrise, union or no union.
- **Lift-Workers Steward** _(neutral)_: Directorate's marching down Cage Four right now. Pick which side of the shaft you're standing on.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:NA_LIFT_STRIKE, :resolve)`)

- [quest step: choose]
- **CHOICE:** **Directorate Officer**: Well? The cages hang silent over the drop. Whose orders are you carrying?
  - > Stand with the union and drive off the Directorate strikebreakers! (Battle, Hollow+1)
    - [trainer battle] MERIDIAN_DIRECTORATE Grane (v0) on `:FACTORY`
      - on won:
        - **Directorate Officer** _(shocked)_: Tch... stand down, squad. Tell Meridian Logistics to ship the brake assemblies by noon.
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
  - > Deliver the Directorate's emergency-reopen order down the shaft. (Meridian+1)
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

*Chapter 18 · a Sweetrot vendor, the Moon Market, Underveil (map 423) · rank 4 · 4 points · unlock `switch(150)`*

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

**Reward:** LEFTOVERS; +2 pts. **Touches:** .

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
- **Corvin** _(deadpan)_: Hmph. Not half bad, Wenlow — barely oversalted. Both of you take these Leftovers from the ward pantry and get some honest sleep before I lock the doors.
- **Wenlow** _(happy)_: Yes!! He actually picked up the spoon! Best Mirefen supper of the week, \PN!
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_CORVIN_WENLOW_1, :after)`)

- **Wenlow** _(happy)_: Empty bowl sitting neat beside his ledger, and Corvin only grumbled twice when Chansey wiped his desk! I'm calling that a medical miracle.

#### The Gem It Won't Eat (`PD_SABLEYE_WARD`)

*Chapter 8 · Ward Nurse, Mirefen Quiet Ward (map 223) · rank 2 · 2 points · unlock `badges >= 5`*

Befriend the Quiet Ward's faithful Sableye that refuses to eat a single crystal off its sleeping trainer's hand.

**Quest log steps:** `ask`: Bring a fresh Hard Stone snack to the Quiet Ward's Sableye.

**Reward:** EVIOLITE; +2 pts. **Touches:** .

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
- **Ward Nurse** _(happy)_: Oh — look what it pulled out from behind the stool leg and pressed into your palm: a gleaming Eviolite! It wants you to keep fighting until these cots wake up.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PD_SABLEYE_WARD, :after)`)

- **Ward Nurse** _(happy)_: Our faithful little Sableye's eating properly every evening now — and still guarding its trainer's hand without a scratch on the crystal.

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

**Reward:** $1200, QUICKCLAW; +3 pts. **Touches:** Ashkaar flavour: honesty is law; signing up (flag :recruited) changes how later Legion NPCs greet you.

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

*Chapter 15 · Brann Holloway, the Hearthguild Hall, Cindervault, and Corvin Mott's Infirmary, Mirefen (after the Ring-Day) (map 244) · rank 1 · 0 points · unlock `badges >= 13 && quest_done(:OS_RING_DAY) && !mega_ring`*

Bastian says the split ring is Brann's business.

**Quest log steps:** `ask`: Take the split ring to Brann at the Hearthguild Hall in Cindervault. · `setter`: Brann can't hold the chip steady. Ask Wenlow, at Corvin Mott's Infirmary in Mirefen, to set it. · `return`: Wenlow has set the chip. Take the ring back to Brann.

**Reward:** +0 pts. **Touches:** The Mega Ring's forging (AS_FORGE_REMEMBERS hands it over at 15 badges). Brann's hands shake near the chip: the Ch17 confession pays it off..

**Scene `split`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :split)`)

- [stage] Brann is at the great anvil. He looks up, sees what's in your palm, and puts the hammer down very slowly.
- **Brann** _(shocked)_: ...That's my ring. The odd one. What did Ore do to it, sit on it?
- **Brann** _(angry)_: Split. My band. Forty-one rings I've cut for Warden seats and not one has so much as tarnished.
- **Brann** _(neutral)_: It sang, he says. It sang and it split. ...No. Don't tell me any more about the singing. I'll cut you a new band, today, and it'll hold.
- [quest accepted]
- [stage] He works without a word. The old gold goes into the crucible; the new band comes out of it, and he files it, and files it again. Then he picks up the chip with his tongs, and the tongs shake.
- **Brann** _(sad)_: ...Huh. Thirty years, and these hands have never once shaken over a setting.
- **Brann** _(deadpan)_: It's the heat. It's the coffee. It's not the chip.
- **Brann** _(neutral)_: I'm not setting a singing stone with shaking hands. I need steady ones. Mott's apprentice. The lad who pulled a slag splinter out of my eye in the summer and didn't blink once. Wenlow.
- **Brann** _(smug)_: Take him the band and the chip. Mirefen, the Infirmary. Tell him the Fire Warden's asking. That ought to frighten him into it.
- [quest step: setter]

**Scene `waiting`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :waiting)`)

- **Brann** _(neutral)_: Mirefen. Mott's Infirmary. The lad with the bandage tin. Go on, my hands won't steady by staring at them.

**Scene `wenlow`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :wenlow)`)

- **Wenlow** _(happy)_: Oh! It's you! Hi! Sorry, I'm on rounds, mind the tray—
- **Wenlow** _(shocked)_: Wait. The FIRE WARDEN wants ME to set a WARDEN'S RING? Brann Holloway? The one with the eyebrows?
- **Wenlow** _(neutral)_: ...Okay. Okay. It's just a splinter going the other way. Sit there. Hold the band, like this, don't move.
- [stage] He takes the chip with his own tweezers, the ones from the dented bandage tin. Somewhere behind you a patient turns over in their sleep. The chip goes into the band and the band closes round it, and the chip sings, one clear note.
- **Wenlow** _(happy)_: It didn't even wobble! Tell him it didn't even wobble.
- **Wenlow** _(neutral)_: Hey, it's humming at you. Not at me. ...That's a bit sad. Go on, take it back to him before he melts something out of nerves.
- [quest step: return]

**Scene `return`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :return)`)

- [stage] Brann turns the ring under the forge light for a long time.
- **Brann** _(neutral)_: ...Clean. Not a hair out of true. The lad's got a surgeon's hands, whatever Mott tells him.
- [continue: finish]

**Scene `alone`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :alone)`)

- **Brann** _(sad)_: ...You heard about Mirefen. So did I.
- **Brann** _(neutral)_: I was going to ask the lad. Steadiest hands I ever saw on a boy.
- [stage] He sets the chip himself. The tongs shake, and he lets them, and waits, and tries again. On the third try the band closes round it and the chip sings.
- **Brann** _(deadpan)_: There. It's only crooked if you look at it.
- [continue: finish]

**Scene `finish`** (event: `pf_quest_run(:AS_BLACKSMITHS_PRIDE, :finish)`)

- **Brann** _(neutral)_: It's not done. A Holloway ring cools in the caldera ash until the gold forgets it was ever two pieces. And I've got my pride.
- **Brann** _(smug)_: Strade's lot in Cogsworth say a press can do what a smith does. Go and beat Magnus Strade. Then come back and tell me his presses ever made a ring that sings.
- [quest complete]

#### The Forge Remembers (`AS_FORGE_REMEMBERS`)

*Chapter 17 · Brann Holloway, the Hearthguild Hall, Cindervault (after Blacksmith's Pride and Gym 15) (map 244) · rank 1 · 0 points · unlock `badges >= 15 && quest_done(:AS_BLACKSMITHS_PRIDE)`*

Brann's ring is out of the ash.

**Quest log steps:** `ask`: Brann wants a word at the Hearthguild.

**Reward:** MEGARING, CAMERUPTITE; +0 pts. **Touches:** Gives the Mega Ring (Mega Evolution and Z-moves open, PrismfallMega::RING_BADGES) and the Cameruptite; takes the Split Ring..

**Scene `spare`** (event: `pf_quest_run(:AS_FORGE_REMEMBERS, :spare)`)

- **Brann** _(happy)_: There you are! War on the doorstep and you still come by. Sit. No, not there, that's hot.
- **Brann** _(neutral)_: So. Strade. Did his presses ever make anything that sings? ...No. I didn't think so.
- [stage] He brushes the ash off a small iron box and opens it: a plain gold band, and set in it a chip of stone with no colour at all.
- **Brann** _(neutral)_: Out of the ash this morning. One piece. The gold's forgotten it was ever two.
- [if `switch(146)`]
  - **Brann** _(sad)_: The lad's hands are in this band. I'd like you to remember that every time you use it.
- [else]
  - **Brann** _(happy)_: Tell Mott's boy his setting held. Tell him the Fire Warden said so.
- [hand over SPLITRING]
- [if `choice(:ch8_lightstone) == :dominar`]
  - **Brann** _(sad)_: I haven't forgotten the Light Stone, mind. 'It's his people's,' you said. ...No. I'm not going to talk about it. The ring doesn't hold it against you, so I won't. Not today.
- **Brann** _(neutral)_: And here. Kiln, my Camerupt. If you've met her, you remember her. She likes to erupt on people.
- **Brann** _(neutral)_: Every heartstone's got a twin somewhere. Hers turned up in the slag this spring, still warm. The caldera makes them like other mountains make gravel.
- [script]
- [if `mega_stones > 1`]
  - **Brann** _(neutral)_: Feel that? Every heartstone in your bag just woke up. They've been waiting on you a while, I'd guess.
- **Brann** _(deadpan)_: Your ring still singing? ...No. Don't tell me. I sleep badly enough.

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

- **Legion Quartermaster** _(sad)_: Corporal Daro. Nadir boy, signed Ashkaar's levy at seventeen. Held the caldera ridge through two sulfur squalls.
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
    - [trainer battle] MERIDIAN_DIRECTORATE Sergeant (v6) on `:VOLCANIC`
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

- **Legion Quartermaster** _(neutral)_: You did right by Daro and his ma. More than half the generals would've managed.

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
    - [trainer battle] MERIDIAN_DIRECTORATE Sergeant (v6) on `:VOLCANIC`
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

*Chapter 8 · Herald Pyke, the Hall of Oaths, Pyre Keep (map 247) · rank 3 · 4 points · unlock `badges >= 6 && switch(120) && var(129) >= 7`*

Ashkaar judges a lie by combat. A Legion officer swears that on the night of the caldera crisis the Dominion's hands were clean. You were there.

**Quest log steps:** `testify`: Testify before the Great Oath-Brazier in the Hall of Oaths. · `duel`: Your word contradicts Tribune Halden's. Defend it in the Hall, under oath rules.

**Reward:** FLAMEORB; silent: ; +4 pts. **Touches:** Caldera result (V110) and the Light Stone (:ch8_lightstone); Ashkaar war politics (S121).

**Scene `offer`** (event: `pf_quest_run(:AS_TRIAL_OF_TRUTH, :offer)`)

- **Herald Pyke** _(neutral)_: The Dominion convenes a Trial of Truth. Tribune Halden of the Legion has sworn an oath about the night of the five bells.
- **Herald Pyke** _(neutral)_: Every witness who was in Cindervault that night may answer it. You were in Cindervault that night.
- **Herald Pyke** _(neutral)_: Say true, or say nothing. Both are honoured here. Lying is not.
- **CHOICE:** Testify before the brazier?
  - > I'll testify.
    - [quest accepted]
    - [continue: testify]
  - > Not today.
    - **Herald Pyke** _(neutral)_: The Trial waits. Oaths keep in this hall; it's the only place they do.

**Scene `testify`** (event: `pf_quest_run(:AS_TRIAL_OF_TRUTH, :testify)`)

- [stage] The Great Oath-Brazier. Tribune Halden stands at it with one palm on the bronze, in red lacquer, very still. The hall is full and very quiet.
- **Tribune Halden** _(neutral)_: I swear by the flame: on the night of the five bells, the Dominion's hands were clean.
- **Tribune Halden** _(neutral)_: The Meridian put a pipe in our fire. The Hollow poured a lake on it. The Envoy guarded the Light Stone while the city burned, as a friend guards a friend's house.
- [if `var(110) == 1`]
  - **Tribune Halden** _(neutral)_: Cindervault's forges are cold. That is the Hollow's doing and Zenith's. Not ours.
- [if `var(110) == 2`]
  - **Tribune Halden** _(neutral)_: Zenith has bound the Flame with brass and calls it mended. That is Zenith's doing. Not ours.
- [if `var(110) == 0`]
  - **Tribune Halden** _(neutral)_: A child shut Zenith's tap with their own hands. The Dominion honours it. The Dominion also had no part in what came before.
- **Herald Pyke** _(neutral)_: Witness. You were in the Hearthguild Hall that night. Does his oath stand?
- **CHOICE:** What do you say?
  - > Haskar said the Dominar told him to take it.
    - **Herald Pyke** _(neutral)_: ...Say it again, for the scribe. Exactly.
    - *You say it exactly: 'The Dominar told me to take it while everyone was looking at the mountain.' Envoy Haskar's words, to Sigrun, in front of Brann.*
    - *The hall makes a sound like a held breath. Tribune Halden takes his palm off the bronze.*
    - **Tribune Halden** _(angry)_: Then your word and mine can't both stand at this fire. In Ashkaar that's settled the old way.
    - **Herald Pyke** _(neutral)_: Oath rules. Steel decides which word stands. Lose, and his oath stands. Win, and the Legion answers for it.
    - [quest step: duel]
    - [continue: duel]
  - > I was down at the tap. I'll say nothing.
    - **Herald Pyke** _(neutral)_: Say true or say nothing. You said nothing. That is honoured in this hall.
    - **Tribune Halden** _(neutral)_: Then my oath stands.
    - **Herald Pyke** _(neutral)_: It stands because nobody answered it. That's not the same as true. The Trial is closed.
    - [quest complete: silent]
  - > His oath is true.
    - *The brazier in the middle of the hall roars up and spits a long tongue of fire straight at the vault.*
    - **Herald Pyke** _(angry)_: The flame says otherwise. You were in that hall. You heard the Envoy.
    - **Herald Pyke** _(neutral)_: A witness who lies at the fire is struck from the Trial. Go. Your word is worth nothing here today.
    - [quest failed]

**Scene `duel`** (event: `pf_quest_run(:AS_TRIAL_OF_TRUTH, :duel)`)

- [stage] Tribune Halden steps back from the brazier onto the hall's open floor. The crowd draws back to the plinths.
- **Tribune Halden** _(neutral)_: Under oath rules. No speeches. Just steel.
- [trainer battle] ASHKAAR_OFFICER Halden (v50) on `:VOLCANIC`
  - on won:
    - *Tribune Halden looks at his last Pokémon for a long moment. Then he walks back to the brazier and puts his palm on the bronze again.*
    - **Tribune Halden** _(sad)_: I withdraw my oath. The Envoy took the Light Stone because the Dominar ordered it, while the city burned. The Legion knew.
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
        - [battle] Haxorus Lv 83 (MOLDBREAKER)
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

*Chapter 9 · Warden Kaito, Ironreach Conclave (map 260) · rank 3 · 3 points · unlock `badges >= 6`*

Spar with Kaito and Riolu in Ironreach as an iron mine gate clangs shut — awakening Kaito's Marrowgate memory.

**Quest log steps:** `ask`: Hold a twilight spar beside Kaito in Ironreach.

**Reward:** EXPERTBELT; +3 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_KAITO_2, :offer)`)

- [se]
- [script]
- **Kaito** _(sad)_: ...Hear that iron shaft-latch slam down the tunnel? Look at Riolu — ears flat, whole spine locked up tight. Just like back at the Proving Ring.
- **Kaito** _(sad)_: Ten years ago at Marrowgate, a quarantine gate made that exact clang when I threw the bolt on Valen's orders. I almost told you in Elowen — then bit my tongue like a coward.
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
- **Kaito** _(happy)_: Keep this Expert Belt, \PN. You've outgrown rookie footing. And when we reach Antumbra's Lucent... ask me aloud what I signed at Marrowgate. I won't look away next time.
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

### The Rolls of Unearthing

#### The Noon Bell (`OS_OCTAVE_NOON_BELL`)

*Chapter 6 · Sona of the Octave, the Temple of the Noon Sun, outside Duneholt (new map 606, off Sunbleach Flats 613; 215 is the Gym 5 Mastery) (map 606) · rank 1 · 3 points · unlock `badges >= 4`*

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

*Chapter 14 · Bastian Ore, Bastian's lamp-room, the lowest of the Cragholm Lift Galleries (after Gym 13) (map 363) · rank 1 · 0 points · unlock `badges >= 13 && !mega_ring`*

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
- **Pip** _(shocked)_: Grandad. Grandad, it's SINGING.
- **Bastian** _(neutral)_: Is it? Can't hear a thing. Half-deaf, me.
- **Bastian** _(sad)_: ...I can feel it in the table, though. Holloway swore they don't sing. Thirty years at his anvil, and not one of them ever sang.
- [stage] The note climbs. With a tick like a cooling kettle the gold band splits clean through, and the chip lies loose in your palm, still singing.
- **Pip** _(shocked)_: Grandad, it BROKE. The ring. It sang itself in half.
- **Bastian** _(deadpan)_: ...Split like a dropped bell. Never seen one of his split, either.
- [stage] Larch has lowered her book.
- **Bastian** _(worried)_: Well. It isn't sulking, anyway. That band's Holloway's work, so it's Holloway's business. Take it back to him, chip and all. He'll want to see it with his own eyes before he believes it.
- **Bastian** _(neutral)_: Here: an iron heart, for when he's mended it. The Aron down the east seam wear these like warts.
- [script]
- **Bastian** _(happy)_: Keep it in your pocket. If the Directorate comes down my lifts tonight, I'd like them to meet a ferry child with a Warden's chip on them.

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

A locked railway car bound for Lumen is heavier than its manifest. Meridian says machine parts. The tomb-guild says grave goods.

**Quest log steps:** `ask`: Find out what's really in car nine. · `choose`: Return it to the tombs, let it go to Lumen, or sell the information.

**Reward:** $3500; +3 pts. **Touches:** Meridian vs Ossarian Electors.

**Scene `offer`** (event: `pf_quest_run(:OS_TOMB_FREIGHT, :offer)`)

- **Copperdune Freight Foreman** _(sad)_: Car Nine on the Lumen night-freight sits three tons heavier than its 'machine parts' manifest. The Ossarian tomb-guild swears Meridian's smuggling grave goods.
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
  - > Seal the bolt back and let the night-freight roll straight into Lumen. (Meridian+1)
    - [effects: MERIDIAN+1]
    - **Copperdune Freight Foreman** _(neutral)_: Manifest stays clean, Meridian pays our yard bonus. Here's your cut, $3,500.
    - [quest complete]
  - > Copy the Unown inscription and leak the smuggling manifest to the Hollow press. (Hollow+1)
    - [effects: HOLLOW+1]
    - **Copperdune Freight Foreman** _(shocked)_: By morning half of Duneholt was reading that manifest! Yard's loud, but Meridian backed off — here's your $3,500.
    - [quest complete]
  - > Step out of the siding for now.
    - **Copperdune Freight Foreman** _(neutral)_: Night-freight holds on Track Nine till you decide.

**Scene `after`** (event: `pf_quest_run(:OS_TOMB_FREIGHT, :after)`)

- **Copperdune Freight Foreman** _(neutral)_: Every crate bound for Lumen gets weighed twice on my scale now.

#### Something in the Sinkholes (`OS_SINKFIELD`)

*Chapter 7 · a Sinkwells water-carrier, Sinkfield (map 628) · rank 2 · 4 points · unlock `badges >= 5`*

Something flat and grinning is dragging water-carriers' Pokemon into the Sinkfield sinkholes.

**Quest log steps:** `ask`: Go into Sinkfield (only you can) and find what's in the sinkholes. · `boss`: It's waiting where the sand moves.

**Reward:** Galarian Stunfisk Lv 31 (MIMICRY); +4 pts. **Touches:** Bleed zone; Imprinted variant.

**Scene `offer`** (event: `pf_quest_run(:OS_SINKFIELD, :offer)`)

- **Sinkwells Water-Carrier** _(panic)_: Something flat, iron-toothed, and grinning is hiding in the Sinkfield sand funnels — dragging our water-carriers' Pokémon right underground!
- **Sinkwells Water-Carrier** _(sad)_: The Bleed distortion keeps normal teams out, so only you can walk straight onto the shifting sand. Please flush it out!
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

*Chapter 6 · Curator-Elect Nasrin Vael, the Mural Gallery, Duneholt (map 207) · rank 2 · 3 points · unlock `switch(116)`*

One Unown is missing from the gallery's great inscription, and the sentence is wrong without it.

**Quest log steps:** `ask`: Find the missing Unown letter in the Ossuary of Dunes. · `read`: Read the corrected inscription.

**Reward:** TM28; +3 pts. **Touches:** Lore (Prismfall, Legend Plate seed).

**Scene `offer`** (event: `pf_quest_run(:OS_UNOWN_MURALS, :offer)`)

- **Curator-Elect Nasrin Vael** _(neutral)_: Every schoolchild in Ossaria recites the same stone line. Except the grammar on our oldest frieze doesn't scan.
- **Curator-Elect Nasrin Vael** _(neutral)_: It reads 'EIGHTEE_ SHARDS HELD THE SKY - _I_ETEE_ FELL.' One Unown glyph has flaked out of every gap. The same one.
- **Curator-Elect Nasrin Vael** _(happy)_: Find the glyph that fits the stone, and let's hear what the desert actually wrote.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:OS_UNOWN_MURALS, :resolve)`)

- **CHOICE:** **Curator-Elect Nasrin Vael**: Which single Unown letter completes 'EIGHTEE_ SHARDS HELD THE SKY - _I_ETEE_ FELL'?
  - > Unown N: 'EIGHTEEN SHARDS HELD THE SKY - NINETEEN FELL.'
    - [quest step: read]
    - [se]
    - [stage] The Unown-N rubbing slots into the frieze. Blue light and loose golden sand ripple along the whole wall, uncovering a second line.
    - **Curator-Elect Nasrin Vael** _(shocked)_: ...Wait. Read the last clause again. Not eighteen.
    - **Curator-Elect Nasrin Vael** _(shocked)_: 'Nineteen fell. Eighteen were counted; the nineteenth walked.'
    - **Curator-Elect Nasrin Vael** _(sad)_: Warden Sahar's tablets stop at eighteen. Whoever chiselled this over wanted the nineteenth forgotten.
    - **Curator-Elect Nasrin Vael** _(neutral)_: Keep this TM. And keep your eyes open if you ever meet something the Plates won't name.
    - [quest complete]
  - > Unown S.
    - **Curator-Elect Nasrin Vael** _(neutral)_: 'EIGHTEES' doesn't scan in Old Ossarian. Look closely at the number after seventeen!
  - > Unown R.
    - **Curator-Elect Nasrin Vael** _(neutral)_: Almost. Sound out 'EIGHTEE_' and '_I_ETEE_' aloud!
  - > Let me study the frieze a moment.
    - **Curator-Elect Nasrin Vael** _(neutral)_: Take your time. It's waited a millennium.

**Scene `after`** (event: `pf_quest_run(:OS_UNOWN_MURALS, :after)`)

- **Curator-Elect Nasrin Vael** _(neutral)_: 'The nineteenth walked.' I still catch myself staring at that restored N when the gallery closes.

#### Where the Well Went (`OS_UNDERSANDS`)

*Chapter 14 · Sahar's foreman, the Duneholt Undersands (map 783) · rank 4 · 4 points · unlock `badges >= 12 && switch(137)`*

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

*Chapter 7 · Juno, Duneholt Terrace (map 200) · rank 2 · 2 points · unlock `badges >= 4`*

Share a campfire outside Duneholt's Ossuary as Juno and Kestrel talk about Aunt Elin and Morwen.

**Quest log steps:** `ask`: Sit by the Duneholt desert brazier with Juno and Kestrel.

**Reward:** EXPCANDYL, JUNO+2; +2 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:CB_JUNO_KESTREL_2, :offer)`)

- [script]
- **Juno** _(sad)_: Out here the wind buries everything you build unless you keep digging it back out. Even Sweetpea's been sorting bruised figs beside the brazier just to keep busy — look, she nudged the cleanest one right against Kestrel's knee.
- [script]
- **Kestrel** _(sad)_: Hear my Doublade humming in its sheath every time the wind crosses the Ossuary? My grandmother gave me Morwen's line, yet half her letters never reached whoever she wrote them to.
- **Juno** _(sad)_: Aunt Elin's still under the Bride Tree's bloom, and Uncle Rowan hasn't written since Briarwick... Sometimes I'm scared if I stop counting the names, I'll start forgetting what their voices sounded like.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CB_JUNO_KESTREL_2, :resolve)`)

- **CHOICE:** **Kestrel**: You don't have to fix it, \PN. Just — tell us straight. Do you think remembering is worth the weight?
  - > Tell them the people we remember only vanish if we stop carrying them.
    - [script]
    - **Juno** _(crying)_: Heh... sorry, desert dust in my eyes. Sweetpea agrees — look at her patting your elbow! Then we don't drop a single name, Kestrel. Not Aunt Elin, not your mum.
    - **Kestrel** _(neutral)_: ...Yeah. Fair deal, Hale. And stop trying to hand me another fig — actually, fine. Give it here.
  - > Sit silent and feed dry brushwood onto the brazier until the sparks climb.
    - [script]
    - **Kestrel** _(sad)_: ...Funny. Doublade's sash stopped rattling the second you sat down. Guess you don't need a speech to hold a watch.
    - **Juno** _(happy)_: Look at that fire catching bright against the sandstone. Thank you for sitting through the quiet with us, \PN.
  - > Let me stretch my legs and come right back.
    - **Juno** _(neutral)_: Brazier's got plenty of kindling left — save yourself a warm stone.
    - [end scene]
- [script]
- **Kestrel** _(neutral)_: We're not walking into Duneholt's Ossuary half-asleep. Take this Exp. Candy L — both of us pitched in for it.
- **Juno** _(happy)_: Whatever waits under the sand tomorrow, we're facing it together — even if Kestrel pretends he's only here to beat you to the door.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:CB_JUNO_KESTREL_2, :after)`)

- **Juno** _(happy)_: The embers lasted till sunrise, and Kestrel didn't even complain when Sweetpea fell asleep leaning against his coat sleeve.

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

Kassan's fixer pays well to loosen the lift-shaft anchors before Bastian's miners notice.

**Quest log steps:** `accept`: Take the Resonant Wedges from the Cragholm Broker. · `plant`: Drive the Resonant Wedges into the Deep-Seam anchors.

**Reward:** $15000, ASSAULTVEST; +4 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:RUIN_CT_SEAM_CHARGES, :offer)`)

- *Broker: Quiet, traveler. Kassan wants the lower lift cables slack by nightfall. Interested?*
- [quest accepted]
- [quest step: plant]
- *Broker: Four Resonant Wedges. Snap them onto the winches — clean, quiet, no witnesses.*

**Scene `resolve`** (event: `pf_quest_run(:RUIN_CT_SEAM_CHARGES, :resolve)`)

- *You slot the Resonant Wedges into Cragholm's lift winches. A low metallic groan rolls down the chasm.*
- *Broker: Clean work. Take the Vest and the coin — Ossaria's veins are wide open now.*
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:RUIN_CT_SEAM_CHARGES, :after)`)

- *Broker: The lower lift cables are already slack. Bastian won't hear the snap until it's too late.*

### The Rite of Reflection

#### The Still Water (`AN_OCTAVE_STILL_WATER`)

*Chapter 13 · Lento of the Octave (the Rite, read at Glassmere), the frozen Mirror Mere, past Glassmere (753) (map 742) · rank 1 · 4 points · unlock `badges >= 11`*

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
  - > "Why does Valen wear one grey glove?"
    - **Lector Saffi Ivarne** _(sad)_: The glass frosted over. Wrong question. From the first answer, please.
    - [end scene]
  - > Step away from the pane for now.
    - **Lector Saffi Ivarne** _(neutral)_: It'll keep answering ahead of us whenever you come back.
    - [end scene]
- **The Answering Echo** _(neutral)_: '...Not because he was cruel. Because the Crown cracks faster whenever two people love the wearer.'
- **CHOICE:** **Lector Saffi Ivarne**: And that one?
  - > "Why did Valen push his own daughter away?"
    - [se]
    - **Lector Saffi Ivarne** _(happy)_: Two. The glass is warming.
  - > "Why does Voss want the Lattice?"
    - **Lector Saffi Ivarne** _(neutral)_: Wrong man. Look closer to the throne. From the first answer, please.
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
    - [stage] The mirror flashes warm silver, and for one heartbeat shows a quiet silhouette holding eighteen stars.
    - **Lector Saffi Ivarne** _(shocked)_: Did you see that? Someone holding eighteen stars. Not you. Not me.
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

*Chapter 15 · Archseer Dask's reflection, the Palace of Glass, Lucent (map 347) · rank 5 · 5 points · unlock `badges >= 14 && switch(143)`*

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
    - **Your Reflection** _(neutral)_: Finally my turn to talk. Eighteen Locks, a broken ferry, half a continent yelling at you — and you still check every trash can for spare berries.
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
    - **Archseer Dask's Reflection** _(happy)_: Most travellers flinch from their own eyes before midnight. You stayed until morning. Take this Ability Patch — Sovereign Witness of Antumbra.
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

*Chapter 15 · Hollow Whisperer, Gravenmoor Nave Steps (Altered Act IV) (map 380) · rank 1 · 4 points · unlock `ruin_act4`*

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

### The Hall of Petitions

#### The Eevee Octave (`CR_OCTAVE`)

*Chapter 2 · Vesper Lindqvist, backstage at the Lantern Theatre, Saltmere (asked); the Glassfall Memorial Garden, Crownhaven (489) (map 145) · rank 1 · 5 points · unlock ``*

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
        - **Vesper** _(neutral)_: And this. We sang over it together: a sliver of Glassfall glass, from the night we lost everything, tuned to every Imprint at once.
        - **Vesper** _(neutral)_: You won't need a cantor's ring for it. That Warden's ring of yours hears it. Its chip is off the Crown's stone, and our glass came out of the night the Crown broke. They know each other.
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

*Chapter 20 · Carol of the Octave, the Glassfall Memorial Garden, Crownhaven (map 489) · rank 1 · 4 points · unlock `switch(155) && octave_helped >= 7`*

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
- **Carol** _(neutral)_: That's seven. And me, the eighth: the one with no Plate. Ribbon became a Sylveon because it loved me, and I've always thought that meant I was the one without an Imprint.
- **Carol** _(happy)_: But listening to you, I think the bond is the Imprint. Everyone you met was saved by somebody staying.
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

*Chapter 20 · the lost-property clerk, the Court of Eight Pavilions (map 499) · rank 1 · 2 points · unlock `switch(155)`*

The Festival lost-property tent has one item. Every day. It's an eel receipt.

**Quest log steps:** `ask`: Find out whose eel receipt keeps turning up. · `return`: Return it.

**Reward:** RARECANDY x2, KESTREL+1; +2 pts. **Touches:** Kestrel bond (+1); Ebbmouth's 'THE BOY (4 EELS, DAILY)'.

**Scene `offer`** (event: `pf_quest_run(:CR_LOST_PROPERTY, :offer)`)

- **Lost-Property Clerk** _(sad)_: Every single morning of the Festival, somebody sweeps up the exact same folded paper slip outside the arena gate: 'EBBMOUTH PIER — THE BOY (4 EELS, DAILY)'.
- **Lost-Property Clerk** _(neutral)_: It's faded from sixteen weeks in someone's coat pocket. Any idea who keeps dropping it?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_LOST_PROPERTY, :resolve)`)

- [quest step: return]
- **Kestrel** _(angry)_: What? No, that's NOT mine! Why on earth would I carry a greasy Ebbmouth eel stub all the way to Crownhaven?!
- **CHOICE:** Kestrel is furiously pretending he's never seen the receipt.
  - > Point quietly to the Ebbmouth date stamped on the corner — the day you shared lunch on the pier.
    - **Kestrel** _(shocked)_: ...Oh. Shut up.
    - *His glare softens half an inch. He reaches out, takes the battered paper slip very carefully between two fingers, and tucks it back into his inside breast pocket.*
    - **Kestrel** _(sad)_: ...They were good eels, okay? Don't tell Juno.
    - **Lost-Property Clerk** _(happy)_: Mystery solved at last! Take these two Rare Candies from the unclaimed bin!
    - [quest complete]
  - > Tease him: 'Four eels a day is impressive.'
    - **Kestrel** _(angry)_: Give me that!
    - *He snatches the receipt — then folds it with suspiciously gentle care before tucking it safely inside his coat.*
    - **Kestrel** _(neutral)_: ...Thanks for bringing it back.
    - **Lost-Property Clerk** _(happy)_: Glad it found its owner! Take these two Rare Candies!
    - [quest complete]

**Scene `after`** (event: `pf_quest_run(:CR_LOST_PROPERTY, :after)`)

- **Lost-Property Clerk** _(happy)_: First morning all Festival with zero eel receipts in the lost-property box!

#### The Pavilion Line (`CR_DELEGATION_DISPUTE`)

*Chapter 20 · Clerk-Superior Amadeus Fenwright, the Court of Eight Pavilions (map 499) · rank 2 · 3 points · unlock `switch(155)`*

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

*Chapter 20 · the Basilica steward, the Basilica Close (map 483) · rank 2 · 3 points · unlock `switch(156)`*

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
    - *Five envelopes land cleanly in the hands of smiling Wardens and envoys. Envelope Six is addressed to 'The Envoy of the Nineteenth Kingdom' — an empty marble plinth.*
    - *Envelope Seven bears a faded silver name: 'MORWEN VANE'. Kestrel stops dead beside the colonnade as he sees it in your hand.*
    - **Kestrel** _(sad)_: ...They still print one for her every year, out of habit. Leave it by the Basilica candles. She'd laugh at the gold ink.
    - *Only Envelope Eight remains — heavy wax seal, your own name penned in Valen Corrigan's steady hand.*
    - **Basilica Steward** _(happy)_: All eight accounted for — and we'll see you beneath the lanterns tonight. Take these two Rare Candies with the Basilica's thanks.
    - [quest complete]
  - > I'll deliver them shortly.
    - **Basilica Steward** _(neutral)_: Before sunset if you please — the orchestra tunes at dusk.

**Scene `after`** (event: `pf_quest_run(:CR_MASQUE_INVITES, :after)`)

- **Basilica Steward** _(happy)_: The candle beside Morwen's unopened card burned clear till morning.

#### The Chancellor's Other Ledger (`CR_HOLLIS_LEDGER`)

*Chapter 20 · an anonymous petition, the Accord Palace (map 486) · rank 3 · 4 points · unlock `switch(155)`*

An unsigned petition, sealed with all eighteen kingdom seals: Chancellor Hollis keeps a second ledger.

**Quest log steps:** `ask`: Find the Chancellor's second ledger in the Accord Palace. · `choose`: Who gets the ledger?

**Reward:** $12000; +4 pts. **Touches:** Hollis's arrest in the epilogue; ACCORD / MERIDIAN standing.

**Scene `offer`** (event: `pf_quest_run(:CR_HOLLIS_LEDGER, :offer)`)

- *An unsigned parchment rests on the petition desk, stamped carefully with all eighteen kingdom wax seals: 'Chancellor Hollis keeps a second, private ledger behind the blue tapestry in his reception study.'*
- **Clerk-Superior Fenwright** _(sad)_: ...Ah. You found my unsigned petition. I've left one on that desk every Festival for thirty years waiting for someone brave enough to pick it up.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_HOLLIS_LEDGER, :resolve)`)

- [quest step: choose]
- *While the palace string quartet plays loud in the ballroom, you slip behind the blue velvet tapestry and pull a bound black account book from Hollis's hidden wall-safe — listing decades of kickbacks, rigged grain levies, and silent Meridian payoffs.*
- **CHOICE:** You hold Chancellor Hollis's secret second ledger. Who gets it?
  - > Hand it straight to the Accord Council and Clerk-Superior Fenwright! (Accord+2, Harmony+1)
    - [effects: ACCORD+2 RES+1]
    - **Clerk-Superior Fenwright** _(happy)_: Thirty years of waiting — and tonight the handcuffs click! The Crown Treasury awards a $12,000 whistleblower bounty, every copper earned!
    - [quest complete]
  - > Publish copies straight to Lantern Hollow's street printers! (Hollow+2)
    - [effects: HOLLOW+2]
    - **Clerk-Superior Fenwright** _(shocked)_: Every baker and docker in Crownhaven is reading Hollis's figures over breakfast! Bold — very bold! Here is your $12,000 stipend.
    - [quest complete]
  - > Turn it quietly over to Meridian's compliance desk as leverage. (Meridian+2)
    - [effects: MERIDIAN+2]
    - **Clerk-Superior Fenwright** _(sad)_: Meridian will bury the pages that name them — though Hollis is still finished. Here's your $12,000 fee.
    - [quest complete]
  - > Hide the ledger in your bag for a moment.
    - **Clerk-Superior Fenwright** _(sad)_: Don't sit on it long — Hollis checks that wall-safe every midnight.

**Scene `after`** (event: `pf_quest_run(:CR_HOLLIS_LEDGER, :after)`)

- **Clerk-Superior Fenwright** _(happy)_: Chancellor Hollis's desk is already being cleared out. Thirty years worth the wait!

#### An Old Man's Errand (`CR_VALENS_ERRAND`)

*Chapter 20 · Valen Corrigan, the Memorial Garden (map 489) · rank 3 · 4 points · unlock `switch(158)`*

Valen asks you, not as Sovereign, to fetch something from the Memorial Garden that he can't bend down to pick up any more.

**Quest log steps:** `ask`: Find the stone Valen means in the Memorial Garden. · `give`: Bring it to him.

**Reward:** PPMAX, VALEN+2; +4 pts. **Touches:** Valen bond (+2) before the Final.

**Scene `offer`** (event: `pf_quest_run(:CR_VALENS_ERRAND, :offer)`)

- **Valen Corrigan** _(sad)_: Not as Sovereign, child — just as an old man whose knees stopped cooperating three winters ago.
- **Valen Corrigan** _(neutral)_: Down beside the third willow in the Memorial Garden sits a small flat river-stone from AF 290. Would you pick it up and bring it to my bench?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:CR_VALENS_ERRAND, :resolve)`)

- **CHOICE:** **Valen Corrigan**: Step down to the third willow beside the quiet pool?
  - > Pick up the weathered AF 290 river-stone and bring it to Valen.
    - [quest step: give]
    - [se]
    - *You brush dry willow leaves off the smooth slate marker. Carved shallowly along its rim in silver-filled script is the date 'AF 290' — and your own mother's name.*
    - *You walk back without asking a single question and lay the warm stone gently into Valen Corrigan's palms.*
    - **Valen Corrigan** _(sad)_: ...Thank you. Truly... thank you.
    - *He doesn't explain. He closes his weathered fingers around the stone, watches the garden pool a long quiet moment, and presses a PP Max into your sleeve.*
    - [quest complete]
  - > Give me a minute.
    - **Valen Corrigan** _(neutral)_: I'll stay right here on this bench.

**Scene `after`** (event: `pf_quest_run(:CR_VALENS_ERRAND, :after)`)

- **Valen Corrigan** _(happy)_: Thank you again for my errand, child. Whatever happens on the Arena tomorrow, remember who walked beside you.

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

*Chapter 22 · Corvin (or Mother Gutter), the Moon Market (Underveil) (map 423) · rank 1 · 3 points · unlock `switch(160) && switch(270)`*

A Sweetrot echo under the Moon Market. Wenlow's notes are the lead: his handwriting, all the way down the margin.

**Quest log steps:** `ask`: Ask at the Moon Market about the echo. · `tea`: Larch's kelp tea breaks the dormant shell. Ask Larch. · `seal`: The Lightless Deep: pour the tea. Seal it, or catch it. · `report`: Go back to the Moon Market.

**Reward:** BLACKSLUDGE, EXPCANDYXL x2; +3 pts. **Touches:** S273 PG_T1_PECHARUNT; not Wenlow (he died in Interlude IV): Corvin if CORVIN_FREED, else Mother Gutter.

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

*Chapter 22 · Calla Wren (or the NULL CRADLE KEY), the Meridian Black Site (map 699) · rank 1 · 4 points · unlock `switch(160) && switch(270) && (switch(180) || flag(:CALLA_ALIVE))`*

The Black Site's cradle is still sealed, and still powered. Something in it has been waiting since Chapter 10.

**Quest log steps:** `ask`: Go to the Black Site door. · `raid`: Through Quent's automated security to the cradle. · `null`: Open the cradle. · `genesect`: The archive: Meridian's first prototype is awake. · `out`: Leave the Black Site.

**Reward:** ABILITYCAPSULE; +4 pts. **Touches:** S276 PG_T1_TYPENULL; the Ch10 promise (S180) kept; Calla only if CALLA_ALIVE, Kestrel only if not KESTREL_LOST (continuity fix 2).

**Scene `offer`** (event: `pf_quest_run(:PG_TYPENULL, :offer)`)

- [if `flag(:CALLA_ALIVE)`]
  - **Calla** _(neutral)_: I know the Black Site's codes. I wrote half of them.
- [else]
  - *The NULL CRADLE KEY turns in the Black Site door. It has been waiting to.*
- [quest accepted]
- [quest step: raid]

**Scene `raid`** (event: `pf_quest_run(:PG_TYPENULL, :raid)`)

- [script]
- *The last shutter grinds up. The cradle room is exactly as cold as you remember.*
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

- [if `flag(:CALLA_ALIVE)`]
  - **Calla** _(sad)_: I wrote the line that kept it asleep. You've just deleted it. Thank you.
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
- **Ysolde** _(sad)_: Morwen used to say a fresh scar itches before it heals. If we leave these rifts open, frightened Ultra Beasts will tear right back into the kingdoms. Will you help me close all eleven?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_UBS, :resolve)`)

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
- **Ysolde** _(happy)_: Take these Beast Balls and candies, \PN. The Glass holds steady tonight — and Morwen would have smiled to see how gently you mended it.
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
- **Larch** _(smug)_: Your foreign NULL starter's already tilting its head at the mist. Shall we record both anomalies before my notebook pages warp?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_PARADOX, :resolve)`)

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
- [se]
- **Larch** _(surprised)_: And answering from the far future — clean plasma blades humming without a trace of Meridian's ugly static! Steady now — Iron Leaves!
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
- **Larch** _(smug)_: Take these Booster Energies and candies, \PN. Wait until the overseas professors read the footnote on this one.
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

- **Dask** _(neutral)_: Hold still by the threshold of Vigil's Grave Glass. Look up at the ceiling — your foreign starter's shadow is already walking upside-down above your boots.
- **Dask** _(sad)_: Every Bleed rift in Velmora bled from a single wound that never properly closed. Giratina waits inside the Distortion Core — not as a tyrant, only as a guardian over a tear it could not stitch alone.
- **Dask** _(neutral)_: Remember Antumbra's one rule as you step across the mirror-line: do not look back on the way in.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_GIRATINA, :resolve)`)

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

#### Valen's Order (`PG_ZYGARDE`)

*Chapter 22 · Ilsa, Valen's memorial (the Basilica garden) (map 483) · rank 1 · 5 points · unlock `switch(285)`*

The Cell on the plinth, and every other Cell in Velmora.

**Quest log steps:** `cells`: Gather the Cells from all seven kingdoms. · `order`: Valen's memorial.

**Reward:** ABILITYPATCH, EXPCANDYXL x4; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_ZYGARDE, :offer)`)

- [script]
- **Ilsa** _(happy)_: Notice anything missing, \PN? No earmuffs today — and my Hatterene isn't bristling once. For the first time in my life, standing by my father's memorial feels quiet instead of loud.
- **Ilsa** _(neutral)_: Every green Cell across all seven kingdoms has been drifting onto Valen's stone plinth since dawn, glowing like spring fireflies in the Basilica grass.
- **Ilsa** _(sad)_: He carried order like an iron weight because he thought nobody else could bear it. Stand beside me and show Zygarde what order looks like without chains.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_ZYGARDE, :resolve)`)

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
- **Ilsa** _(happy)_: Order without chains, and not a single voice in the garden screaming in fear. Hatterene just leaned its brim softly against my shoulder.
- **Ilsa** _(sad)_: ...My father called me his little owl at the end. He would have smiled so wide to see Zygarde choose you, \PN. Take this Ability Patch and candies.
- [quest complete]

**Scene `after`** (event: `pf_quest_run(:PG_ZYGARDE, :after)`)

- **Ilsa** _(happy)_: Valen's plinth is warm in the afternoon sun, and the Basilica garden's finally peaceful enough to read a book without earmuffs.

#### Echoes of Distant Worlds (`PG_BOX_LEGENDS`)

*Chapter 22 · Larch, the Registry board (map 493) · rank 1 · 5 points · unlock `switch(285)`*

Three sets of things that were never Velmora's: Creation and Life, Light and Crown, Tera and Apex.

**Quest log steps:** `creation`: Creation and Life. · `light`: Light and Crown. · `apex`: Tera and Apex.

**Reward:** ADAMANTCRYSTAL, LUSTROUSGLOBE, PPMAX x2; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_BOX_LEGENDS, :offer)`)

- **Larch** _(panic)_: Don't set your teacup down on the Registry counter — the porcelain's been rattling in three-four time since breakfast! Look at my watch: the second hand's ticking backward!
- **Larch** _(neutral)_: Three echoes from distant worlds lingered past the Convergence — ripples of Time, Space, and starving Prism light drawn straight toward the open sky over Velmora.
- **Larch** _(smug)_: If anyone can steady three visiting myths without breaking my Spire floorboards, it's the fifteen-year-old who wandered off Edda's ferry with a NULL scan and a foreign starter. Ready?
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_BOX_LEGENDS, :resolve)`)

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

#### The 18-Plate Convergence (`PG_ARCEUS`)

*Chapter 22 · the eighteen Wardens, the Prism Arena (map 491) · rank 1 · 5 points · unlock `switch(285) && switch(267) && !switch(265)`*

On the Ring where Valen held it, the eighteen Wardens kneel at the pylons again, empty-handed this time, because they want to see.

**Quest log steps:** `ring`: Stand on the Ring.

**Reward:** MASTERBALL, ABILITYPATCH x2; +5 pts. **Touches:** .

**Scene `offer`** (event: `pf_quest_run(:PG_ARCEUS, :offer)`)

- [script]
- **Kaito** _(neutral)_: Look around the Ring, \PN. All eighteen of us knelt at the pylons again — empty-handed this time. Lucario's standing steady beside my knee, no iron gate between us.
- [script]
- **Juno** _(happy)_: Sweetpea's petals finally caught the autumn breeze right on the flagstones! And look at Dorian's Meloetta humming the opening pitch — the exact silver note of your mother's tuning-fork!
- **Corvin** _(sad)_: I brought Wenlow's old brass bandage tin up to the rail so he wouldn't miss the view. Go on, \PN — show the sky what this country grew into.
- **Celestine** _(happy)_: Eighteen chords ring free without a single chain or lie. Step onto the Ring where Valen held the door, Champion — Arceus is listening.
- [quest accepted]
- [continue: resolve]

**Scene `resolve`** (event: `pf_quest_run(:PG_ARCEUS, :resolve)`)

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
