#===============================================================================
# Prismfall Trials - 015 Main Quest objectives (data for 014_MainQuest.rb)
#-------------------------------------------------------------------------------
# OBJECTIVES[chapter][step] = [title, text]
#   chapter  V102 STORY_CHAPTER (0 Prologue ... 21, 22 epilogue, 23 post-game)
#   step     that chapter's step counter as design/FLAGS.md lists it (Prologue to Chapter 3: milestones passed,
#            MainQuest::MILESTONES). A value means "this step and everything before it has played", so the line
#            at a step says what to do NEXT: where to go, who to see.
#   title    short; it is also the ticked row once the step is behind you, and the banner's second line
#   text     one or two plain lines (MainQuest::TEXT_W wide, TEXT_LINES at most; the self-test measures them)
# Sources, in order: the "Eighteen Roads" lines the map scenes write (mapgen/layouts/story_*.py), the numbered
# steps of design/WALKTHROUGH.md, then a terse line in the same voice.
# Every value FLAGS.md lists has its own line; tools/harness/mainquest/selftest.rb checks that against FLAGS.md.
#===============================================================================
module Prismfall
  module MainQuest
    OBJECTIVES = {
      #--- Act I -----------------------------------------------------------------
      0 => {   # Prologue: S101 the ferry, S102 the customs scan
        0 => ["The last ferry", "Lean on the Dovetail's port rail and wait for land. Somebody will object."],
        1 => ["Customs", "Go down the gangway to Ferrow's Landing and through the customs gate."],
        2 => ["Mum's letter", "Find Imelda Larch at the research station on the headland."]
      },
      1 => {   # S103 the starter, S104 K1, S105 the Orchard
        0 => ["Mum's letter", "Find Imelda Larch at Tidewatch Station, the research station on the headland."],
        1 => ["Team Compost", "Kestrel Vane wants a battle. He is waiting outside Tidewatch Station."],
        2 => ["Biscuit", "Juno's errand. Follow the Ferrymen's Mile and Windfall Row to the Glassed Orchard."],
        3 => ["A bed at the Hales'", "Biscuit is safe. Sleep at the Hale farmhouse on Windfall Row."]
      },
      2 => {   # S109 J1, S110 Gym 1, S108 the Pageant
        0 => ["Saltmere", "Earn the first badge in Saltmere, west along the coast. Juno is on the promenade green."],
        1 => ["Gym 1: the Pell Playhouse", "Dorian Pell's Playhouse is in Saltmere's Old Town. Walk up the aisle and pull the rope."],
        2 => ["The Pageant", "Opening night at the Lantern Theatre in Saltmere. Take your seat."],
        3 => ["The stage door", "Leave the theatre. Kestrel is outside, and he has gone white."]
      },
      3 => {   # S106 Thistle, the second badge, S107 the Matriarch
        0 => ["Briarwick", "Earn the second badge in Briarwick, up the Weavers' Road. Tamsin Loom is at the pylon."],
        1 => ["Gym 2: the Loomhouse", "Tamsin Loom's gym is the Loomhouse in Briarwick. Cross the web Canopy to reach her."],
        2 => ["The Glass Matriarch", "Hear Tamsin out in her loft. Then through the Gossamer Deepwood to Cocoonfall Hollow."],
        3 => ["Lecture Two", "Go back to Briarwick. There is post for you at the Gale Post desk."]
      },
      4 => {   # V124 CH4_STEP
        0 => ["The Hoar Road", "North from Briarwick over Spinners' Rise and Frostwick to Gullcry Cliffs, above Ebbmouth."],
        1 => ["Ebbmouth", "Go down into Ebbmouth. The Tidelock is shut, so ask at the eel stall on the quay."],
        2 => ["The strike vote", "Marisol Reyes asked you to the Guild's strike vote. It is on the Mill Quay."],
        3 => ["The night the Ebb stopped", "Leave the Mill Quay. Teo says the river stutters on the hour, so watch it."],
        4 => ["The morning after", "Rest at the Reyes kitchen or the Center. Then see Ebbmouth by daylight."],
        5 => ["Gym 3: the Tidelock", "Earn the third badge at the Tidelock Gym. (The gym is on the river, east.)"],
        6 => ["Larch's tide tables", "Larch is at Ebbmouth's Pokémon Center with two charts and a pot of kelp tea."],
        7 => ["The towpath gate", "Earn the fourth badge in Lumen City, up the Lock Road. Leave by the towpath gate."]
      },
      5 => {   # V125 CH5_STEP
        0  => ["The Lock Road", "East through the towpath gate, over the Reedholms to Brassfall. Ask at its Gale Post desk."],
        1  => ["The Four Ways", "Meet Juno at the Four Ways on Wallshadow Row, then go on to Lumen."],
        2  => ["Lumen West Gate", "Walk the Arc-Lamp Mile with Juno to Lumen's West Gate. They scan everyone."],
        3  => ["Lumen City", "The Circuit Gym is shut for filming. See the Concourse, then take the stairs to the Lowlight."],
        4  => ["The blackout", "Rook Calder's film set has lost power. Clear the Rotom out of the Lowlight's junction boxes."],
        5  => ["Gym 4: the Circuit Gym", "The lights are back. Earn the fourth badge at the Circuit Gym, off the Concourse."],
        6  => ["The Tenth Year Gala", "You have an invitation. Show it at the Meridian Spire."],
        7  => ["The Gala", "Make the rounds of the Gala floor. Everyone who matters in Zenith is here tonight."],
        8  => ["The raid", "The Hollow came up the service lifts. Follow them down to the Plate vault."],
        9  => ["Twelve", "Leave the vault by the service door, out into the Lowlight."],
        10 => ["Testimony", "Director Marchetti is waiting where the Veil ends. She has one question."],
        11 => ["Three in the morning", "Larch is back in the ruined vault with a borrowed scanner. Go and find her."],
        12 => ["A bed", "Go to bed at the Lumen Pokémon Center. It has been a long night."],
        13 => ["The Lowlight at dawn", "Two weeks on. Go down to the Lowlight before you leave Lumen."]
      },
      #--- Act II ----------------------------------------------------------------
      6 => {   # V126 CH6_STEP
        0 => ["The Lowlight at dawn", "Two weeks on. Go down to the Lowlight and say goodbye to Juno."],
        1 => ["The Mainline", "Earn the fifth badge in Duneholt, north up the Meridian Mainline out of the Concourse."],
        2 => ["Duneholt", "Past the checkpoint: Candle Down, the Brass Dunes and Copperdune to Duneholt's Sandgate."],
        3 => ["The deep-works", "Find Warden Sahar Ostrand at her Dig Lab. Then see what shook the Aquifer Quarter."],
        4 => ["Gym 5: the Dig", "Earn the fifth badge at the Dig, Duneholt's gym."],
        5 => ["The Door in the Skull", "Sahar has something to show you. East out of Duneholt, on the Marrow Road."],
        6 => ["The Ossuary of Dunes", "Go into the Ossuary with Sahar and read the four murals in order."],
        7 => ["Out of the Ossuary", "Climb back out to the Marrow Road. Somebody is sitting on the skull."],
        8 => ["Post", "A Gale Post courier is looking for you on the Marrow Road."],
        9 => ["The Leach Road", "Earn the sixth badge in Mirefen, down the Leach Road into Nadir."]
      },
      7 => {   # V127 CH7_STEP
        0 => ["The Gutterfall", "East on the Marrow Road and the Leach Road, then down the Gutterfall lift into Nadir."],
        1 => ["The Infirmary", "Mirefen. Juno is at Dr Corvin Mott's Infirmary. Ask for the Quiet Ward."],
        2 => ["R.A.", "Juno has found something in the dispensary ledger. Talk to her at the Infirmary."],
        3 => ["The Weeping Fen", "Brother Wick keeps a drowned chapel in the Weeping Fen, outside Mirefen. Go and see him."],
        4 => ["Gym 6: the Infirmary", "Corvin Mott will see you now. Earn the sixth badge at the Infirmary gym in Mirefen."],
        5 => ["The Ward Night", "Go back to the Infirmary door. Corvin is making bog coffee on the roof."],
        6 => ["Morning in Mirefen", "Walk out into Mirefen in the morning. Somebody has been painting."],
        7 => ["Lake Sallow", "Earn the seventh badge in Cindervault, across Lake Sallow into Ashkaar."]
      },
      8 => {   # V129 CH8_STEP
        0  => ["Leechman's Walk", "Earn the seventh badge in Cindervault. Leave Mirefen by Leechman's Walk for Lake Sallow."],
        1  => ["Lake Sallow", "Surf Lake Sallow's sulfur shallows to Scaldwater. Larch is taking the barge round."],
        2  => ["The Pyre Road", "Climb the Pyre Road into Ashkaar. At the oath-gate, say true."],
        3  => ["Cindervault", "Go in through the Caldera Gate to Cindervault, the forge-city. Brann Holloway is the Warden."],
        4  => ["Gym 7: the Foundry", "See the envoys at Hearthguild Hall first. Then the seventh badge, at Brann's Foundry."],
        5  => ["The Caldera Crisis", "Step out of the Foundry into Five Bells Square. The dusk is the wrong colour."],
        6  => ["The caldera floor", "The tap is spiking. Get down to the caldera floor. Afterwards: Hearthguild Hall."],
        7  => ["Chestnuts", "Brann is roasting chestnuts in Hearthguild Hall and has had a few. Sit with him."],
        8  => ["The herald", "Sleep. In the morning a herald from the Dominar rides into Five Bells Square."],
        9  => ["The road west", "Seven badges. The road west goes down to Ironreach. Leave by the Caldera Gate."],
        10 => ["The Ashmarch", "Earn the eighth badge in Ironreach, down the Long Drop into Nadir."]
      },
      9 => {   # V130 CH9_STEP
        0  => ["The Ashmarch", "Earn the eighth badge in Ironreach. West out of Cindervault, over the Ashmarch."],
        1  => ["The Long Drop", "On along the Ironway and back over Candle Down, then down the Long Drop into Nadir."],
        2  => ["The Iron Conclave", "Ironreach. Every Warden in Velmora is at the Iron Pit for the Conclave. Go in."],
        3  => ["The Bracket", "The Ironreach Open is taking names. Sign up at the Pit."],
        4  => ["The Ironreach Open", "Fight through the brackets. Kestrel is on the other side of the draw."],
        5  => ["Gym 8: the Pit", "Earn the eighth badge from Kaito Ren at the Pit, Ironreach's gym."],
        6  => ["The vote", "The Conclave is voting on the Mandate. Take your place in the Iron Pit."],
        7  => ["The reliquary", "Sable went down the shafts. The Mourner is at the reliquary. Go after him."],
        8  => ["Teo or Sable", "The chamber is going to glass. Teo is down and Sable is getting away. Choose."],
        9  => ["Mandate jurisdiction", "Go back up to the Iron Pit. Meridian has come for the Mourner."],
        10 => ["A seat to fill", "The Sovereign is crossing the ruined Pit toward you. Stay and hear him."],
        11 => ["Come to Verdance", "Go to Verdance, as the Sovereign asked. Up the Root Road."],
        12 => ["The Root Road", "Go to Verdance, as the Sovereign asked. Up the Root Road."]
      },
      #--- Act III ---------------------------------------------------------------
      10 => {   # V131 CH10_STEP
        0  => ["The Root Road", "Go to Verdance. Up the Root Road: the Tailings, then the Rootdeep's Lift Road."],
        1  => ["The Rootdeep lift", "Ride the Rootdeep freight-lift up to Lanternroot. Kestrel is at the top station."],
        2  => ["Verdance", "West on the Crown Road, past Prism Falls and down the Briarway to Verdance."],
        3  => ["The Heartgarden", "The Sovereign is in the Heartgarden. Go up through the Market Terraces."],
        4  => ["The Bride Tree", "Juno has gone to the Bride Tree. Find her there."],
        5  => ["The Bride Grove", "Juno's Warden trial is in the Bride Grove. Go in through the Veil and clear her a path."],
        6  => ["The Loyal Three", "Guide Juno along the one safe path to the tree's heart. Something guards it."],
        7  => ["The Meadow Plate", "The grove is quiet. Stay with Juno while the Meadow Plate decides."],
        8  => ["Gym 9: the Heartgarden", "Earn the ninth badge at the Heartgarden Gym. The Warden is Juno."],
        9  => ["Juno's first act", "Juno is about to face the Queen on the Heartgarden steps. Be there."],
        10 => ["The Queen's garden", "The Royal Chase is opening. Queen Maelis would like a word in her private garden."],
        11 => ["Dear Uncle Rowan", "Find Juno before you leave Verdance. She is trying to write a letter."],
        12 => ["The Hart Road", "Earn the tenth badge in Rimeholt, up the Hart Road through the Hoarwood. Juno wants to come."]
      },
      11 => {   # V132 CH11_STEP
        0  => ["The Hart Road", "North up the Hart Road with Juno: the Hoarwood, Snowbriar, then Frostfang Pass."],
        1  => ["Rimeholt", "Down from Frostfang Pass to Rimeholt, on the ice of Lake Rime. In by the Icewall Gate."],
        2  => ["Warden Anja Sorrel", "Find Warden Anja Sorrel. The Lake Hall is on the ice past the harbour."],
        3  => ["Gym 10: the Lake Hall", "Earn the tenth badge from Anja Sorrel at the Lake Hall, out on the ice."],
        4  => ["The Thaw", "Rest at Rimeholt's Pokémon Center. The heat-towers are reading red, and climbing."],
        5  => ["When the lake breathes", "The ice is breaking and something under it is awake. You run. Get to tower four."],
        6  => ["The Thane's Seat", "Kyogre sleeps again. Hear Anja out, then go to the Thane's Seat."],
        7  => ["The third day", "Thane Eirik is emptying the lower town. On the third day, go to the south causeway."],
        8  => ["The Ebbmouth Strike", "Walk the column south as far as Ebbmouth."],
        9  => ["Anchorhold", "Back north through Rimeholt, then east on the Sled-Road to Anchorhold."],
        10 => ["The mail-ship", "Skyreach. Odessa Gale's eleventh badge, and whatever Larch is going to say."]
      },
      12 => {   # V133 CH12_STEP
        0  => ["Aboard the mail-ship", "Skyreach. Odessa Gale's eleventh badge, and whatever Larch is going to say."],
        1  => ["The Cloudstair", "The upper docks are being searched. Climb the Cloudstair, the back way into Skyreach."],
        2  => ["The Gale Post Hall", "Find the Gale Post Hall. Odessa Gale's gym is the Post itself."],
        3  => ["Flight Safety", "Odessa Gale takes challengers up in her skiff first. Find her at the Post."],
        4  => ["Gym 11: the Gale Post", "Earn the eleventh badge from Odessa Gale at the Gale Post."],
        5  => ["The Larch Papers", "Larch broadcasts tonight from the relay crown above the Gale Post. Be there."],
        6  => ["The raid", "Signal lost. Get back down into the Gale Post Hall. The Directorate is in it."],
        7  => ["The dead-letter archive", "Kestrel went into the Gale Post's dead-letter archive. Go in after him."],
        8  => ["Lockdown", "Skyreach is locked down. Find a rest bench and wait for morning."],
        9  => ["Conductors' Causeway", "Leave Skyreach north by Conductors' Causeway."],
        10 => ["The Glass Road", "North on the Glass Road to Lucent and the Athenaeum. Gym 12. Rowan's tribunal is there."]
      },
      13 => {   # V134 CH13_STEP
        0  => ["The Glass Road", "North off the plateau: Conductors' Causeway, the Wired Wood, then the Crown Road to Kingsmead."],
        1  => ["Mirror Mere", "On through the Looking-Glass Wood and Glassmere to Mirror Mere. The Synod keeps the crossing."],
        2  => ["The Antumbra Threshold", "Archseer Dask has let you pass. Cross the Antumbra Threshold. Things run backwards there."],
        3  => ["Lucent", "Lucent is on the far side of the Glass. Find Provost Ilsa Marr at the Athenaeum."],
        4  => ["Gym 12: the Athenaeum", "Earn the twelfth badge from Ilsa Marr at the Athenaeum. Try to think quietly."],
        5  => ["The Mindscape", "Ilsa can show you what you saw when you were five. Go back to her when you are ready."],
        6  => ["The night before", "Juno is in the Athenaeum's cloister garden. The tribunal is in the morning."],
        7  => ["The tribunal", "Rowan Ashby's tribunal is sitting in the Glass Court in Lucent."],
        8  => ["The Fault", "Something has broken under the Athenaeum. Go down to the flooded undercroft."],
        9  => ["The Secret Articles", "It is nearly dawn. Ilsa Marr is on the Athenaeum steps with something sealed."],
        10 => ["Yesterday's Road", "Through the Grave Glass at Vigil, north to Cragholm in the Bone Sands. Find Bastian Ore."]
      },
      #--- Act IV ----------------------------------------------------------------
      14 => {   # V135 CH14_STEP
        0  => ["Yesterday's Road", "Leave Lucent by the South Coachway. Take Yesterday's Road to the Grave Glass at Vigil."],
        1  => ["Cragholm", "North through the Obsidian Barrows to Cragholm in the Bone Sands. Find Bastian Ore."],
        2  => ["The long way", "Follow Pip down through the lift galleries. Larch is in the deep seams."],
        3  => ["Day two", "Rest on the cot in the refuge. More people are coming in tomorrow."],
        4  => ["Bastian's account", "Eat at the long table. Then Bastian Ore will see you in his lamp-room."],
        5  => ["Selectively", "Go back up to Cragholm's top lift-cage in the morning. Bastian has a visitor."],
        6  => ["Gym 13: the Lamp Galleries", "Earn the thirteenth badge from Bastian Ore in the Lamp Galleries."],
        7  => ["The Ring-Day", "Bastian wants you in his lamp-room in the deep seams. He has made something."],
        8  => ["The badge case", "Larch wants to look inside your badge case. She is at her bench in the refuge."],
        9  => ["The raid", "The Directorate is coming down the lifts. Hold the shaft-head, then the Darkglass gallery."],
        10 => ["South to Duneholt", "South to Duneholt. Sahar Ostrand's well is dry. Kassan is in the Hall of Audience."],
        11 => ["The dry well", "Find Sahar at the Dig Lab. The dry well in the Aquifer Quarter is the way down."],
        12 => ["Hindmoor", "Groudon sleeps. Leave Duneholt over the Dry Tide and take the track north onto Hindmoor."],
        13 => ["The road to Gravenmoor", "North to Gravenmoor. The dead have a lot to say this year."]
      },
      15 => {   # V136 CH15_STEP
        0  => ["Marisol's sledges", "North to Gravenmoor. First: Marisol's sledges, at first light at Duneholt's Terrace Bazaar."],
        1  => ["Vigil", "The convoy is through. From the Jawbone Ridge, go to Vigil and try the Pokémon Center."],
        2  => ["Gravenmoor", "On over Hindmoor and up the Downflame Road to Gravenmoor."],
        3  => ["Vane Hall", "Gravenmoor. Kestrel went up the hill to Vane Hall."],
        4  => ["Gym 14: the Hollow Cathedral", "Earn the fourteenth badge from Ysolde Ashgrave at the Hollow Cathedral."],
        5  => ["The echo", "The Cathedral remembers AF 290. Go into the Living Nave and let it play."],
        6  => ["Kestrel", "The Hollow Cathedral. Kestrel is waiting at the altar."],
        7  => ["Morwen's grave", "Captain Edda is at Morwen's grave, on the moor's edge below the Cathedral steps."],
        8  => ["The Taken", "Anja is held in the Ashkaar Siege Camp. Odessa Gale will fly you over the lines."],
        9  => ["The Barrow of the Wardens", "Take the Noonless Road out of Gravenmoor to the Barrow of the Wardens."],
        10 => ["The Reverse Depths", "The barrow door opens downward into the sky. Go through."],
        11 => ["The Hush", "Cross the Hush to its far edge. There is no sound there at all."],
        12 => ["The Slag Mesa", "North-east to Cogsworth and the Slag Mesa. Gym 15, and whatever the Strade Works is building."]
      },
      16 => {   # V137 CH16_STEP
        0  => ["The Slag Mesa", "North-east over the Slag Mesa to Cogsworth. Gym 15 is the Strade Works."],
        1  => ["Off camera", "Cogsworth. Rook Calder is hiding in a workers' canteen, and he wants to talk."],
        2  => ["Gym 15: Strade Works", "Earn the fifteenth badge from Magnus Strade at the Strade Works."],
        3  => ["The casting floor", "Use Rook's keycards. Go into the Works with him by the casting floor."],
        4  => ["The blueprints", "The floor is yours. The Arbiter Blueprints are in the vault beyond it."],
        5  => ["The core chamber", "Something is chained up in the core chamber under the Works. Go down."],
        6  => ["Tolerances", "Go back through the vault. Magnus Strade is there, and he has not called security."],
        7  => ["Operation Clear Air", "Get out of the Works. Every screen in Cogsworth is showing the same thing."],
        8  => ["A long night", "There is nothing to do from up here tonight. Wait for word from Mirefen."],
        9  => ["The supply-lift", "Dawn. Meet Rook at the supply-lift down into Nadir, and bring the blueprints."],
        10 => ["The Drowned Road", "Down the Drowned Road to Underveil. There is smoke over it."]
      },
      17 => {   # V138 CH17_STEP
        0  => ["The Drowned Road", "Down the Brink, the Hanging Stair and the Drownings to Underveil. There is smoke over it."],
        1  => ["The Moon Market", "Get past the Directorate barricades. Nyx Calloway is in the Moon Market."],
        2  => ["Independence", "Stay in Underveil this afternoon. Nadir has something to announce."],
        3  => ["Gym 16: the Hall of Whispers", "Earn the sixteenth badge from Nyx Calloway at the Hall of Whispers."],
        4  => ["Nyx's bargain", "Nyx is not finished with you. Hear her out after the match."],
        5  => ["The Drownings", "Sahar and Edda are readying a boat on the Drownings. The old Coastwatch vault is nearby."],
        6  => ["The dive", "Meet Sahar and Edda at the boat and dive to Aurelia."],
        7  => ["The Sun Court", "Follow Sahar through the drowned terraces to the Sun Court. Touch nothing gold."],
        8  => ["Voss", "Somebody else is in the Sun Court, with his helmet off. Hear his offer."],
        9  => ["The cradle", "Voss's team is cutting the cradle out through the wall. Fight whoever holds the Court."],
        10 => ["Ysolde's lanterns", "Surface and go back to Underveil. Ysolde Ashgrave is lighting lanterns for the dead."],
        11 => ["Brann's confession", "Brann Holloway is at the Underveil docks with something to get off his chest."],
        12 => ["Thirty days", "Nyx and Edda are on the docks, counting. Join them."],
        13 => ["The Throat", "Down, not up: below the drained Sump, by the Throat, into the Lightless Deep."]
      },
      #--- Act V -----------------------------------------------------------------
      18 => {   # V139 CH18_STEP
        0 => ["The Throat", "Down, not up: below the drained Sump, by the Throat, into the Lightless Deep."],
        1 => ["The Lightless Deep", "Follow the Sweetrot down through the pink crystal. Whatever makes it is at the bottom."],
        2 => ["The Gloamwood Verge", "Climb out and go on to the Gloamwood Verge. The Thornguard is turning people back."],
        3 => ["Gloaming", "Celestine will see you through the wood. Follow her to Gloaming."],
        4 => ["The envoys", "Two kingdoms have sent envoys to Gloaming to find you. Hear them out."],
        5 => ["Gym 17: the Storybook Gym", "Earn the seventeenth badge from Celestine at the Storybook Gym."],
        6 => ["The Hymn of Return", "Celestine keeps the Hymn in the dusk-chapel at the Great Tree's roots."],
        7 => ["The knight and the dragon", "Kestrel is waiting at the Great Tree's roots with eighteen badges."],
        8 => ["Stay out of Crownhaven", "Kestrel has one more thing to ask before he goes. Answer him."],
        9 => ["The Truce Road", "South-west through the Thornwar Marches to Wyrmrest. Gym 18. Then Crownhaven."]
      },
      19 => {   # V140 CH19_STEP
        0  => ["The Truce Road", "South-west through the Thornwar Marches and over the Wyrmspine to Wyrmrest. Gym 18."],
        1  => ["Weighed", "The pass is shut to anything Zenith has touched. Sigrun Ashfall will weigh you herself."],
        2  => ["The oath", "Sigrun's trial is in the Wyrmscar Rift. Go to the brazier over the Draco Plate."],
        3  => ["Word from the front", "Stay at Wyrmrest tonight. Word is coming up from the dunes, and Sigrun can fly."],
        4  => ["The Dry Tide", "Dawn on the Dry Tide. Walk up to the Glass Dunes, between the two armies."],
        5  => ["The lines", "You have chosen where to stand. Go down to the lines. You will not fight alone."],
        6  => ["The legend", "Something on the crest of the Glass Dunes is about to fire on an army. Stop it."],
        7  => ["The truce", "The beams have met over the dunes. See who is still standing."],
        8  => ["The armistice", "The Dominar will hear you in his Command Pavilion. Then the armistice table at Skaldfast."],
        9  => ["Wyrmrest again", "Go back to Wyrmrest. Sigrun and the Light Stone are in the Rift-shrine."],
        10 => ["Gym 18: the Weighing Hall", "Earn the eighteenth badge from Sigrun Ashfall at the Weighing Hall."],
        11 => ["The Pilgrim Road", "Eighteen badges. Cross the Rainbow Scar and take the Pilgrim Road to Crownhaven."],
        12 => ["Crownhaven's gate", "Follow the Pilgrim Road to its end. Crownhaven's gate is open for the Festival."],
        13 => ["Day 0", "You are in. Walk up through Crownhaven and look at the banners."]
      },
      20 => {   # V141 CH20_STEP
        0  => ["The draw", "Day 0. Walk up through Crownhaven to the draw for the Festival bracket."],
        1  => ["The opening ceremony", "Day 1. Take your place in the arena for the opening ceremony."],
        2  => ["Round of 16", "Day 2. Your first match is someone from your past. Report to the arena."],
        3  => ["The garden court", "You are through. People are waiting for you in the garden court."],
        4  => ["Exhibitions", "Day 3. See the Festival Grounds. Envoy Okoro wants proof, and you may have some."],
        5  => ["The Quarterfinal", "Day 4. Report to the arena for the Quarterfinal."],
        6  => ["Day 5", "Corvin Mott has just come from treating the Sovereign. Find him."],
        7  => ["The Night of Masques", "Dorian Pell is staging a banned play tonight. Wear a mask."],
        8  => ["Calla Wren", "Somebody in a Meridian lanyard is shaking by the stage. She scanned you on the dock."],
        9  => ["Valen's audience", "The Sovereign will see you in his Sanctum. Go up."],
        10 => ["Little Owl", "Stay in the Sanctum a little longer. Someone else has come to see him."],
        11 => ["The last night", "Go to bed. The Semifinal is tomorrow."],
        12 => ["The Semifinal", "Day 6. Kestrel Vane is across the arena. Report for the Semifinal."],
        13 => ["Morwen's letter", "There is a letter for you after the match. Read it."],
        14 => ["The eve of the Final", "One night left. See whoever you need to see in Crownhaven, then sleep."],
        15 => ["The Final", "Dawn. Walk out into the arena. Valen Corrigan is waiting."]
      },
      21 => {   # V142 CH21_STEP
        0  => ["The Final", "Dawn. Walk out into the arena. Valen Corrigan is waiting."],
        1  => ["The Coronation", "You have won. Climb the dais. The Crown is being brought out."],
        2  => ["The hijack", "The eighteen Plates are screaming. Someone uninvited is on the dais, holding out a hand."],
        3  => ["The allies move", "You gave him your answer. Hold on: everyone you earned is doing their part."],
        4  => ["The arena floor", "The floor is cracking. Fight beside your partner."],
        5  => ["The hijacker", "Cross the arena to the harness and end it."],
        6  => ["Arceus descends", "It has been dragged down into the chains. Decide who you shield."],
        7  => ["The Ring", "Valen has put the cracked Crown back on. Get to him."],
        8  => ["Go. Free it.", "Valen is holding the surge with his hands. Break the locks and free Arceus."],
        9  => ["The last lock", "It is free. Go to Valen."],
        10 => ["Arceus speaks", "It is looking at you. Listen, then give your answer."],
        11 => ["Sovereign", "It is done. See what you made of it."],
        12 => ["The morning after", "Sleep. There will be a cup of tea on the windowsill when you wake."]
      },
      #--- After the story ---------------------------------------------------------
      22 => {   # the epilogue has no step counter: one chapter-level line
        0 => ["Homecoming", "Go home the long way round, and see how each kingdom took it."]
      },
      23 => {   # V143 PG_STEP
        0 => ["The Registry", "A note under a cup of the good tea: Registry, Spire lobby, when you have slept."],
        1 => ["The lighthouse", "Hesper Vane is at the lamp of the Ferrow lighthouse. She wants to hear it from you."],
        2 => ["Valen's memorial", "Valen's memorial is in the Basilica garden in Crownhaven. Something is waiting there."],
        3 => ["The Warden's Gauntlet", "The Concordance Spire is open. Larch has the Warden's Gauntlet ready in the lobby."],
        4 => ["Concord Zero", "Clear the Warden's Gauntlet once. Dr Quent has not finished, and somebody should."],
        5 => ["Fallmorn", "The Registry board in the Spire lobby has the rest. Go where you like."]
      }
    }.freeze

    # INTERLUDES[V119] = [name, title, text]: while an interlude runs, this is the objective.
    INTERLUDES = {
      1 => ["Lamplight", "Lamplight", "You are Kestrel, home at the Ferrow Lighthouse for one night. Go up the stairs."],
      2 => ["The Bride Tree", "The Bride Tree", "You are Rowan Ashby, the dawn before the Conclave. Water the Bride Tree."],
      3 => ["Dead Letters", "Dead Letters", "You are Kestrel, in Aurelian Voss's office at night. Read the AF 290 folder."],
      4 => ["Clear Air", "Clear Air", "You are Wenlow. The Directorate is coming up the stilt-walks. Move the patients."],
      5 => ["The Last Night", "The Last Night", "You are Valen Corrigan. There are three letters to write before morning."]
    }.freeze
  end
end
