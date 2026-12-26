# The Glass Horizon in the game: how the episodes run, and what is left to place (Claude, 2026-12-22)

Gemini's post-game (`gemini_recommends/2026-12-22_reborn_caliber_postgame_outline/PROPOSAL.md`) is now playable code:
nine episodes, 56 sections, four chains, all 71 legends and gifts, the Quorum's twenty fights. The lines are the voice
pack's (Core 071), word for word.

- Runner, quests and chains: `plugins/Prismfall Trials/147_GlassHorizon.rb`
- Existing map spots: `plugins/Prismfall Trials/161_Talk_GlassHorizon.rb`
- Teams: `tools/content/quorum_teams.py` and `tools/content/postgame_trainers.py` (`design/QUORUM_FIGHTS.md`)
- Checks: `tools/harness/run_glass_horizon.rb` plays all nine episodes and the chains from the Registry to the epilogue

## How it runs

- **It opens** once the story is over (S160) and the player has talked to Larch at her Registry in the Spire's lobby
  (S270). It stays shut in the Ruin world.
- **One call plays a section:** `pf_glass(3, 2)`. Opening lines, the villain's fight, the legend, the closing lines, and
  the quest log moves on. A lost fight or a "Not yet" stops there; the next talk picks up at that point, and nothing
  already said is said again. It returns false when it isn't that section's turn, so an NPC can say something else.
- **The quest log's main objective** always names the next section and where it is. When a section's legends stand in
  different places, it lists the ones still to meet.
- **Legends settle once.** Caught or knocked out, by the episode or by the old Registry card, in either order: the other
  one moves on without a second fight and still pays its reward. A legend that was knocked out can be met again where it
  stands, to catch it.
- **A loss never blacks out.** The party is healed, and the player can try again at once.

## The calls

| Call | What it does |
|---|---|
| `pf_glass(ep, sec)` | the section, from where it stopped |
| `pf_glass_open(ep, sec)` | only the opening lines, at an entrance far from the main event |
| `pf_glass_legend(:PG_X)` | a legend in its own place; the last one closes the section |
| `pf_glass_chain(:PG_CHAIN_X)` | the chain's giver: offers a part, checks it, pays it |
| `pf_glass_find(:PG_CHAIN_X)` | a thing to find for the part that was taken; true when it counted (set the self switch) |
| `pf_champion_defence` | after the epilogue: the five rounds again, 15 BP |
| `pf_mint_stall`, `pf_bottle_cap_exchange`, `pf_egg_move_tutor`, `pf_core_enforcer_tutor` | what the chains open; false until then |
| `pf_pavilion_desk`, `pf_pavilion_rush`, `pf_pavilion_counter`, `pf_pavilion_tutor` | the Prism Pavilion |
| page condition `glass(3, 2)` / `glass_done(3, 2)` | show someone only while a section is on, or after it |

## On the maps

Everything the story needs is placed and walkable, start to finish:
- **Twenty sections with a Quorum fight:** Gemini's `mapgen/layouts/quorum_encounters.py`. `pf_quorum_fight(n)` plays the whole
  section, and the villain stands there from its turn until they lose.
- **Thirteen sections** at the spots the Registry cards already had (`pf_trial_talk` keys). They're marked **Plays already**.
- **The other 23 sections, thirty legends, the four chains and what they open:** my plain layer,
  `mapgen/layouts/story_zzz_glass_horizon.py`. One companion waits on open ground while it's their section's turn; a legend
  stands in its place while it can be met.

**For Gemini: stage it.** Mine are people standing in a good spot, and no more. Move one by changing its line in `AT`, or
replace it with a staged event that makes the same call and drop mine from the layer. `run_glass_horizon.rb` reads the
built maps and fails if a section, a legend or a chain part has lost its event.

**Still to place: the road trainers.**

Road trainers are ordinary trainers: `TrainerBattle.start(:CLASS, "Name", 62)`, with the field from the table in Trials 146
(`setBattleRule("field", :X)`), and `setBattleRule("double")` where it says double.

### Episode 1: The Open Harbor

| Section | Main call, on map | Legends in their own places (`pf_glass_legend`) | Road trainers (version 62) |
|---|---|---|---|
| 1.1 Opening Night at Crownhaven Opera | `pf_glass(1, 1)`, 491 Temple-Arena of the Blessing - Altar Stage (Meloetta) |  | Mireille (`:OCTAVE_SINGER`, 491); Seraphine (`:BEAUTY`, 491) |
| 1.2 The Three Border Stones | `pf_glass(1, 2)`, 520 The Ferrymen's Mile | `:PG_OKIDOGI` Elowen's north border stone; `:PG_MUNKIDORI` Elowen's east border stone; `:PG_FEZANDIPITI` Elowen's south border stone | Cedric (`:POKEMONRANGER_M`, 524); Linnea (`:POKEMONRANGER_F`, 527); Briar (`:AROMALADY`, 540) |
| 1.3 The Bride Tree | **Placed** (`quorum_encounters.py`). `pf_glass(1, 3)`, 708 The Bride Grove (Quorum #1; Ogerpon) |  |  |
| 1.4 The Bitter Mochi Seal | `pf_glass(1, 4)`, 423 Underveil - Moon Market (Pecharunt) |  | Kovacs (`:MOON_BROKER`, 420); Cinder (`:LAMP_RUNNER`, 844) |
| 1.5 Crossing to Breakwater Reach | **Placed** (`quorum_encounters.py`). `pf_glass(1, 5)`, 970 Breakwater Reach (Quorum #2) |  | Torvald (`:SAILOR`, 970); Brigg (`:HARPOONER`, 970); Varro (`:DIRECTORATE_RECON`, 970) |
| 1.6 Larch's Registry Annex | `pf_glass(1, 6)`, 970 Breakwater Reach |  |  |

### Episode 2: Braille & Mirrors

| Section | Main call, on map | Legends in their own places (`pf_glass_legend`) | Road trainers (version 62) |
|---|---|---|---|
| 2.1 Stonesleep Awakening | **Plays already** from `PG_REGI_ROCK`. `pf_glass(2, 1)`, 788 Stonesleep (Regirock) |  | Cassel (`:RUINMANIAC`, 788); Nerea (`:PSYCHIC_F`, 788); Orson (`:HIKER`, 788) |
| 2.2 Calista in the Vaults | **Placed** (`quorum_encounters.py`). `pf_glass(2, 2)`, 308 Whalebone Keep - Ice Vault (Quorum #3) | `:PG_REGICE` the Whalebone Vault; `:PG_REGISTEEL` the Cogsworth core | Henrik (`:ENGINEER`, 308); Dr. Valeska (`:SCIENTIST`, 240) |
| 2.3 Lightning & Fang | **Plays already** from `PG_REGI_GIGAS`. `pf_glass(2, 3)`, 788 Stonesleep (Regigigas) | `:PG_REGIELEKI` the Static Tunnels, the electromagnet chamber; `:PG_REGIDRAGO` the Wyrmscar, the dragon-fang chamber | Voltair (`:ROCKER`, 606); Draven (`:WYRM_RIDER`, 864) |
| 2.4 The Three Mirror Lakes | **Plays already** from `PG_DASK_ILSA`. `pf_glass(2, 4)`, 742 Mirror Mere | `:PG_UXIE` Mirror Mere (Lucent); `:PG_MESPRIT` Lake Rime; `:PG_AZELF` Lake Sallow |  |
| 2.5 Shatterglass Causeway | `pf_glass(2, 5)`, 971 Shatterglass Causeway |  | Caelum (`:COOLTRAINER_M`, 971); Freya (`:COOLTRAINER_F`, 971); Halcyon (`:BIRDKEEPER`, 971); Mercer (`:DIRECTORATE_RECON`, 971) |
| 2.6 The Glass Duel | **Placed** (`quorum_encounters.py`). `pf_glass(2, 6)`, 971 Shatterglass Causeway (Quorum #4) |  |  |

### Episode 3: Null & Iron Scrolls

| Section | Main call, on map | Legends in their own places (`pf_glass_legend`) | Road trainers (version 62) |
|---|---|---|---|
| 3.1 The Black Site Cradle | **Plays already** from `PG_BLACK_SITE_DOOR`, `PG_NULL_CRADLE`. `pf_glass(3, 1)`, 699 Meridian Black Site (gift: Type: Null) |  | Unit-09 (`:GILDER_AUTOMATON`, 699); Dr. Kovács (`:SCIENTIST`, 699); Tarrant (`:ENGINEER`, 699) |
| 3.2 Prototype Bay Breach | **Placed** (`quorum_encounters.py`). `pf_glass(3, 2)`, 699 Meridian Black Site (Quorum #5; Genesect) |  |  |
| 3.3 The Five-Round Iron Pit | **Plays already** from `PG_KAITO_PIT`. `pf_glass(3, 3)`, 263 The Iron Pit (gift: Kubfu; rounds) |  | none to place: the call runs the rounds |
| 3.4 The Three Swords of Justice | **Plays already** from `PG_KAITO_PIT`. `pf_glass(3, 4)`, 263 The Iron Pit | `:PG_ROAM_COBALION` the shafts above the Iron Pit; `:PG_ROAM_TERRAKION` the Long Drop; `:PG_ROAM_VIRIZION` the Royal Chase | Goro (`:BLACKBELT`, 263); Ivo (`:THORNGUARD`, 566) |
| 3.5 Iron Pit Archive Defence | **Placed** (`quorum_encounters.py`). `pf_glass(3, 5)`, 263 The Iron Pit (Quorum #6) |  | Kragg (`:FOREMAN`, 263); Bram (`:DIRECTORATE_RECON`, 263) |
| 3.6 Bastion Recon | `pf_glass(3, 6)`, 973 Driftwood Bastion |  |  |

### Episode 4: Wings Over Hallow Strait

| Section | Main call, on map | Legends in their own places (`pf_glass_legend`) | Road trainers (version 62) |
|---|---|---|---|
| 4.1 The Three Winged Gales | `pf_glass(4, 1)`, 900 Hallow Strait | `:PG_ROAM_ARTICUNO` the Hoarwood; `:PG_ROAM_ZAPDOS` the Stormfront; `:PG_ROAM_MOLTRES` the Cinderhorn | Svala (`:BIRDKEEPER`, 701); Torin (`:POKEMONRANGER_M`, 746); Darion (`:ASHKAAR_EMBER_RIDER`, 664) |
| 4.2 Boarding the Siphon Barge | **Placed** (`quorum_encounters.py`). `pf_glass(4, 2)`, 900 Hallow Strait (Quorum #7) |  | Cormac (`:SAILOR`, 900); Driskell (`:HARPOONER`, 900) |
| 4.3 Tide-Vault Shoals | `pf_glass(4, 3)`, 972 Tide-Vault Shoals | `:PG_ROAM_LATIAS` the Hallow Strait; `:PG_ROAM_LATIOS` the Hallow Strait; `:PG_ROAM_MANAPHY` the Hallow Strait seabed | Pelagios (`:SWIMMER_M`, 972); Ondine (`:SWIMMER_F`, 972); Ahab (`:FISHERMAN`, 972); Marina (`:COOLTRAINER_F`, 972); Vespera (`:DIRECTORATE_RECON`, 972) |
| 4.4 Reef Ambush | **Placed** (`quorum_encounters.py`). `pf_glass(4, 4)`, 972 Tide-Vault Shoals (Quorum #8) |  |  |
| 4.5 The Four Island Guardians | **Plays already** from `TRIAL_PG_TAPUS`. `pf_glass(4, 5)`, 905 Shardfall Isles | `:PG_TAPUKOKO` Shardfall East Monolith; `:PG_TAPULELE` Shardfall North Monolith; `:PG_TAPUBULU` Shardfall South Monolith; `:PG_TAPUFINI` Shardfall West Monolith |  |
| 4.6 Storm Over Shardfall | **Placed** (`quorum_encounters.py`). `pf_glass(4, 6)`, 905 Shardfall Isles (Quorum #9) |  |  |

### Episode 5: Canopy & Moon

| Section | Main call, on map | Legends in their own places (`pf_glass_legend`) | Road trainers (version 62) |
|---|---|---|---|
| 5.1 Vane Hall & The Dreaming Quarter | `pf_glass(5, 1)`, 768 The Dreaming Quarter | `:PG_ROAM_DARKRAI` Vane Hall, the music room; `:PG_ROAM_CRESSELIA` the Dreaming Quarter | Verena (`:CHANNELER`, 383); Morpheus (`:PSYCHIC_M`, 768); Hypatia (`:PSYCHIC_F`, 768) |
| 5.2 Calista's Nightmare Trap | **Placed** (`quorum_encounters.py`). `pf_glass(5, 2)`, 768 The Dreaming Quarter (Quorum #10) |  |  |
| 5.3 The Gloamwood Clearing | `pf_glass(5, 3)`, 860 The Gloamwood | `:PG_ROAM_DIANCIE` the Gloamwood; `:PG_ROAM_SHAYMIN` the Gloamwood clearing; `:PG_ROAM_CELEBI` the oldest tree in the Gloamwood | Silene (`:AROMALADY`, 860); Genevieve (`:LADY`, 860); Orlaith (`:POKEMONRANGER_F`, 860) |
| 5.4 Moon Market & Quiet Ward | `pf_glass(5, 4)`, 423 Underveil - Moon Market | `:PG_ROAM_HOOPA` a ring for sale in the Moon Market; `:PG_ROAM_MARSHADOW` the Quiet Ward's shadows | Silks (`:MOON_BROKER`, 420); Corvus (`:EMBALMER`, 620) |
| 5.5 Mireya Under the New Moon | **Placed** (`quorum_encounters.py`). `pf_glass(5, 5)`, 860 The Gloamwood (Quorum #11) |  | Halstead (`:DIRECTORATE_RECON`, 860); Dr. Lind (`:SCIENTIST`, 860); Caspian (`:COOLTRAINER_M`, 860) |
| 5.6 The Harvest Crown | **Plays already** from `PG_HARVEST_KING`. `pf_glass(5, 6)`, 701 The Hoarwood | `:PG_GLASTRIER` the Hoarwood: Anja's half of the song; `:PG_SPECTRIER` the Obsidian Barrows: Ysolde's half; `:PG_CALYREX` the Hoarwood's old harvest field |  |

### Episode 6: Tempest & Ember

| Section | Main call, on map | Legends in their own places (`pf_glass_legend`) | Road trainers (version 62) |
|---|---|---|---|
| 6.1 The Three Beasts of Velmora | `pf_glass(6, 1)`, 742 Mirror Mere | `:PG_ROAM_RAIKOU` the Static Tunnels; `:PG_ROAM_ENTEI` the Undersands road; `:PG_ROAM_SUICUNE` Lake Rime at dawn | Faraday (`:POKEMONRANGER_M`, 606); Tarik (`:ASHKAAR_EMBER_RIDER`, 783); Bjorn (`:ISENMAR_HIRDMAN`, 300) |
| 6.2 Whalebone Vault Siege | **Placed** (`quorum_encounters.py`). `pf_glass(6, 2)`, 308 Whalebone Keep - Ice Vault (Quorum #12; Kyogre) |  |  |
| 6.3 Cinderhorn & Scaldwater | `pf_glass(6, 3)`, 664 The Cinderhorn 1F | `:PG_ROAM_HEATRAN` the Cinderhorn caldera; `:PG_ROAM_VOLCANION` the Scaldwater vents | Vulcan (`:FOREMAN`, 664); Calder (`:HIKER`, 974) |
| 6.4 Undersands Breach | **Placed** (`quorum_encounters.py`). `pf_glass(6, 4)`, 783 Duneholt Undersands (Quorum #13; Groudon) |  |  |
| 6.5 Skyreach Summit | **Plays already** from `PG_SKYREACH_SUMMIT`. `pf_glass(6, 5)`, 746 Stormwatch Spire Roof (Rayquaza) |  | Aethel (`:CANTOR`, 746); Peregrine (`:BIRDKEEPER`, 746) |
| 6.6 Ashen Atoll & Falk's Gambit | **Placed** (`quorum_encounters.py`). `pf_glass(6, 6)`, 974 Ashen Atoll (Quorum #14) |  | Ignis (`:COOLTRAINER_M`, 974); Sienna (`:COOLTRAINER_F`, 974); Commander Darian (`:ASHKAAR_OFFICER`, 974); Rourke (`:DIRECTORATE_RECON`, 974) |
| 6.7 The Ruin Shrines | **Plays already** from `TRIAL_PG_RUIN_QUARTET`. `pf_glass(6, 7)`, 974 Ashen Atoll | `:PG_WOCHIEN` Elowen Ruin Shrine; `:PG_CHIENPAO` Isenmar Ruin Shrine; `:PG_TINGLU` Ossaria Ruin Shrine; `:PG_CHIYU` Ashkaar Ruin Shrine |  |

### Episode 7: Truth, Ideals & Starfall

| Section | Main call, on map | Legends in their own places (`pf_glass_legend`) | Road trainers (version 62) |
|---|---|---|---|
| 7.1 Wishes, Sparks & Thoughts | `pf_glass(7, 1)`, 973 Driftwood Bastion | `:PG_ROAM_VICTINI` the Lantern Theatre's lucky seat; `:PG_ROAM_JIRACHI` a wish-tag on the Lantern Rope; `:PG_ROAM_ZERAORA` the Cogsworth grid at night; `:PG_ROAM_MEW` a thought nobody in Lucent is thinking; `:PG_ROAM_DEOXYS` the meteor in the Crystal Cavern | Dr. Kepler (`:SCIENTIST`, 975); Tycho (`:SUPERNERD`, 975) |
| 7.2 The Tao Trio Awakening | **Plays already** from `TRIAL_PG_TAO_TRIO`. `pf_glass(7, 2)`, 746 Stormwatch Spire Roof | `:PG_ZEKROM` the Stormwatch Spire roof; `:PG_RESHIRAM` the Wyrmscar depths; `:PG_KYUREM` the Frostfang core |  |
| 7.3 Dax's Last Stand | **Placed** (`quorum_encounters.py`). `pf_glass(7, 3)`, 746 Stormwatch Spire Roof (Quorum #15) |  | Nolan (`:ENGINEER`, 746); Griggs (`:DIRECTORATE_RECON`, 746); Hendrix (`:ROCKER`, 746) |
| 7.4 Starfall Observatory Ascent | `pf_glass(7, 4)`, 975 Starfall Observatory |  | Orion (`:COOLTRAINER_M`, 975); Astraea (`:COOLTRAINER_F`, 975); Riven (`:PSYCHIC_F`, 975); Draco (`:WYRM_RIDER`, 975); Lyris & Castor (`:COOLCOUPLE`, double, 975); Vesperis (`:LANTERN_ACOLYTE`, 975) |
| 7.5 Rifts of Space, Time & Paradox | `pf_glass(7, 5)`, 975 Starfall Observatory | `:PG_NIHILEGO` Gravenmoor Rift Core; `:PG_POIPOLE` The Eleventh Bleed Rift; `:PG_WALKINGWAKE` Shardfall Deep Crater (Past Echo); `:PG_IRONLEAVES` Shardfall Deep Crater (Future Echo); `:PG_DIALGA` Creation Anomaly (Temporal Rift); `:PG_PALKIA` Creation Anomaly (Spatial Rift); `:PG_NECROZMA` Light Anomaly (Prism Rift) |  |
| 7.6 Mireya Under Starlight | **Placed** (`quorum_encounters.py`). `pf_glass(7, 6)`, 975 Starfall Observatory (Quorum #16) |  |  |
| 7.7 Atlas Complete | `pf_glass(7, 7)`, 970 Breakwater Reach |  |  |

### Episode 8: The Unfiled Vault

| Section | Main call, on map | Legends in their own places (`pf_glass_legend`) | Road trainers (version 62) |
|---|---|---|---|
| 8.1 Parole Testimony & Vault Entry | `pf_glass(8, 1)`, 491 Temple-Arena of the Blessing - Altar Stage |  | Callum (`:WARDGUARD`, 976); Sterling (`:DIRECTORATE_RECON`, 976); Garrick (`:THORNWATCH`, 976); Sentinel-XII (`:GILDER_AUTOMATON`, 976) |
| 8.2 Chamber 1: Resonance Switch-Rails | **Placed** (`quorum_encounters.py`). `pf_glass(8, 2)`, 976 The Unfiled Vault (Quorum #17) |  | Alaric (`:ENGINEER`, 976); Dr. Mirek (`:SCIENTIST`, 976); Tadek (`:FOREMAN`, 976); Linus (`:SUPERNERD`, 976) |
| 8.3 Chamber 2: Null-Shield Mirrors | **Placed** (`quorum_encounters.py`). `pf_glass(8, 3)`, 976 The Unfiled Vault (Quorum #18) |  | Aurelian (`:PSYCHIC_M`, 976); Valkyrie (`:COOLTRAINER_F`, 976); Darius (`:COOLTRAINER_M`, 976); Rennick (`:DIRECTORATE_RECON`, 976) |
| 8.4 The Distortion Tear | **Plays already** from `TRIAL_PG_GIRATINA`. `pf_glass(8, 4)`, 910 Antumbra - Distortion Core (Giratina) |  |  |
| 8.5 Chamber 3: Glitch-Phase Core | **Placed** (`quorum_encounters.py`). `pf_glass(8, 5)`, 976 The Unfiled Vault (Quorum #19) |  |  |
| 8.6 The Quiet Vigil Complete | **Plays already** from `TRIAL_PG_ZYGARDE`. `pf_glass(8, 6)`, 491 Temple-Arena of the Blessing - Altar Stage (Zygarde) |  |  |

### Episode 9: The Nineteenth Dais

| Section | Main call, on map | Legends in their own places (`pf_glass_legend`) | Road trainers (version 62) |
|---|---|---|---|
| 9.1 The Five-Round Champion Defence | `pf_glass(9, 1)`, 491 Temple-Arena of the Blessing - Altar Stage (rounds) |  | none to place: the call runs the rounds |
| 9.2 The Outer Honor Guard | `pf_glass(9, 2)`, 975 Starfall Observatory (rounds) |  | none to place: the call runs the rounds |
| 9.3 The Eighteen Obelisks | `pf_glass(9, 3)`, 977 The Nineteenth Dais |  |  |
| 9.4 Final Post-Game Boss: Arch-Auditor Valerius Falk | **Placed** (`quorum_encounters.py`). `pf_glass(9, 4)`, 977 The Nineteenth Dais (Quorum #20) |  |  |
| 9.5 The Convergence: Arceus | `pf_glass(9, 5)`, 977 The Nineteenth Dais (Arceus) |  |  |
| 9.6 Grand Epilogue | `pf_glass(9, 6)`, 100 Ferrow's Landing |  |  |

### The chains

| Part | Opens after | Giver (`pf_glass_chain`) | To find (`pf_glass_find`) | Pays |
|---|---|---|---|---|
| Living Atlas 1–4 | 1.6, 3.6, 5.6, 7.6 | Larch, 970 | nothing to find: 150, 300, 500, 900 pages | Exp. Charm and 30 Ultra Balls; 2 Ability Patches and 5 Rare Candies; Master Ball and 2 Gold Bottle Caps; Shiny Charm, the Living Atlas, and Larch's own six |
| Unfiled Ledger 1 | 2.5 | Maren, 970 | the cache under Lumen's Lowlight, 181 (guard: Ansgar) | $50,000, Choice Scarf |
| Unfiled Ledger 2 | 4.6 | Maren, 970 | the reef cache, 972 (Hesketh) | Choice Specs, Ability Capsule |
| Unfiled Ledger 3 | 6.7 | Maren, 970 | the furnace tap, 249 (Lisk) | Life Orb, Assault Vest |
| Unfiled Ledger 4 | 8.1 | Maren, 970 | the Master Relay, 974 (Orme) | Falk's last fight loses a barrier |
| Seven Hearths 1 | 2.5 | Marisol, 140 | 3 lengths of timber, 146 | 2 Pearl Strings, the Mint stall |
| Seven Hearths 2 | 4.6 | Corvin, 220 | 3 bundles of bog-herbs, 220 | 2 Bottle Caps, the Bottle Cap exchange |
| Seven Hearths 3 | 6.7 | Sahar, 200 | 3 jammed valves, 200 | 2 PP Max, the egg-move tutor |
| Seven Hearths 4 | 8.1 | Dorian, 491 | 4 invitations to hand over, 496 and 497 | the Prism Ribbon, and the extra epilogue |
| Quiet Vigil 1–4 | 1.6, 3.6, 5.6, 8.4 | Harlan, 970 (part 4 on 483) | a Core each: 970, 661, 860, 483 | 5 Rare Candies; the Zygarde Cube; PP Max and the Core Enforcer tutor; opens 8.6 |

The guard's fight is part of `pf_glass_find`.

## Choices I made where the blueprint left room

- **8.6 needs the Vigil.** The other three chains can wait: missing the Ledger means Falk keeps his fourth barrier,
  missing the Hearths a shorter epilogue.
- **7.7 doesn't stop anyone for a full Pokédex.** Until the Atlas is full it has three lines of its own (`ATLAS_OPEN` in
  Trials 147, written by me: please rewrite them). With 900 pages it plays yours.
- **The Iron Pit** (3.3) heals between rounds. On Hard, a loss starts the five again; otherwise the rounds won stay won.
  The Champion Defence always keeps its rounds: each one is a full six at Lv 98–100.
- **Duneholt's elders teach egg moves.** Remembering moves is already free from the party menu, so a free Move Relearner
  would have been nothing new.
- **Falk's last bar** turns the Prism Arena into Eclipse Finalis, with three barriers or four.
