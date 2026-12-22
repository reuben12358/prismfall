#===============================================================================
# Prismfall Core - 072 Glass Horizon Prism Pavilion & 36 Named Boss Voice Pack
# (Gemini, 2026-12-22 — Rev 2.1 Canon ONLY)
#-------------------------------------------------------------------------------
# Complete dialogue pack for The Prism Pavilion at Driftwood Bastion (Map 973),
# expanding Prismfall::GlassHorizonVoice alongside 064_Spire.rb / 066_SpireVoice.rb:
#   - PAVILION_DESK:    Desk, 4 modes (Singles/Doubles/Field-Draft/Rental Showcase),
#                       Boss Rush, BP Exchange, and Prism Sovereign Ribbon ceremony
#   - RENTAL_TEAMS[12]: Curated competitive 6-Pokemon rental showcase team blurbs
#   - PAVILION_BOSSES[36]: All 36 named bosses (18 Wardens, 5 Rivals, 5 Story
#                       Figures, 7 Forefathers Cameos, Director Tove) x 4 lines
#
# Strict craft contract:
#   - 100% Rev 2.1 canon (zero pre-reboot leaks)
#   - Zero em-dashes inside dialogue strings (RMXP bitmap font renders '--')
#   - Zero stage directions inside dialogue strings
#   - Clean \pf[ID,expr] tags matching 014_Portraits.rb
#===============================================================================

module Prismfall
  module GlassHorizonVoice
    #===========================================================================
    # 1. PRISM PAVILION DESK, MODES & CEREMONY LINES (Driftwood Bastion, 973)
    #===========================================================================
    PAVILION_DESK = {
      :closed =>
        "Steward: The Prism Pavilion floor is being calibrated. Cross the Festival of Champions and reach Driftwood Bastion to enter.",
      :welcome =>
        "Steward: Welcome to the Prism Pavilion of Driftwood Bastion! Choose your format and claim your streak.",
      :mode_singles =>
        "Singles Streak: Test three or six of your own Pokémon at Flat Lv. 50 or Open Lv. 100. A named Pavilion Boss awaits every tenth bout.",
      :mode_doubles =>
        "Doubles Streak: Bring four or six Pokémon for full tactical Doubles. Synergy rules the floor, and a Boss awaits every tenth bout.",
      :mode_field_draft =>
        "Prism Field-Draft: This five-bout set locks onto {1}. Inspect the field carefully before locking in your six-Pokémon squad!",
      :mode_rental =>
        "Rental Showcase: Borrow one of twelve curated six-Pokémon squads crafted by Velmora's finest trainers and Forefathers guests.",
      :mode_boss_rush =>
        "Sovereign Boss Rush: Face every Pavilion Boss you have unlocked back-to-back with no rest between bouts except our Pavilion healers.",
      :boss_incoming =>
        "Steward: Bout {1} of the circuit! The pavilion chimes ring for Boss #{2}: {3}!",
      :bp_exchange =>
        "Quartermaster: Welcome to the Pavilion BP Counter! You hold {1} BP. Trade for Mints, Bottle Caps, Ability Patches, or competitive gear.",
      :ribbon_ceremony => [
        "\\pf[TOVE,happy]Mentor Tove: Thirty-six Pavilion Bosses, Wardens, rivals, Forefathers, and myself, all bested on the same marble floor!",
        "\\pf[TOVE,happy]Mentor Tove: Stand tall, \\PN. Driftwood Bastion awards you the Prism Sovereign Ribbon. Nobody in Velmora will ever forget this run!"
      ]
    }.freeze

    #===========================================================================
    # 2. ALL 12 CURATED RENTAL SHOWCASE TEAMS
    #===========================================================================
    RENTAL_TEAMS = {
      :REID => {
        :title => "Reid's Swift Core",
        :blurb => "High-tempo pivots and priority pressure designed to keep every opponent on the back foot."
      },
      :TESSA => {
        :title => "Tessa's Trick Room",
        :blurb => "Precision speed inversion paired with heavy field setters that punish careless sweepers."
      },
      :HARLAN => {
        :title => "Harlan's Champion Balance",
        :blurb => "Rock-solid defensive pivots anchoring late-game sweepers built for ten-bout endurance."
      },
      :MAGNUS => {
        :title => "Magnus's Heavy Iron",
        :blurb => "Armored Steel walls and hazard pressure that grind fragile teams down to dust."
      },
      :ANJA => {
        :title => "Anja's Hailstorm",
        :blurb => "Snow-boosted defenses, Aurora Veil, and merciless Blizzard pressure across frozen lanes."
      },
      :SIGRUN => {
        :title => "Sigrun's Dragon Dance",
        :blurb => "Relentless draconic setup sweepers backed by dual-screen timing and raw coverage."
      },
      :NYX => {
        :title => "Nyx's Moon Veil",
        :blurb => "Dark and Ghost trickery exploiting status, Pursuit traps, and shadow-cloaked priority."
      },
      :SHELLY => {
        :title => "Shelly's Web Swarm",
        :blurb => "Sticky Web speed control paired with deceptively ferocious Bug-type breakers."
      },
      :SHIV => {
        :title => "Shiv's Hyper-Offense",
        :blurb => "Zero hesitation, lead hazards, and six relentless attackers built to end bouts in four turns."
      },
      :NOVA => {
        :title => "Nova's Sun & Fairy",
        :blurb => "Radiant solar wallbreakers shielded by dazzling Fairy coverage and crisp momentum."
      },
      :TOVE => {
        :title => "Tove's Fighting Dojo",
        :blurb => "Disciplined martial counters, priority punches, and raw breaking power against bulky cores."
      },
      :LYRA => {
        :title => "Mireya's Starlight",
        :blurb => "Fast twilight dragons and spectral disruptors tuned for Starlight and open-sky arenas."
      }
    }.freeze

    #===========================================================================
    # 3. ALL 36 NAMED PRISM PAVILION BOSSES (4 Bespoke Lines Each = 144 Lines)
    #    18 Wardens + 5 Rivals + 5 Story Figures + 7 Forefathers Cameos + Tove
    #===========================================================================
    PAVILION_BOSSES = {
      # ---- 18 Velmora Wardens (1..18) ----------------------------------------
      :DORIAN => {
        :rank => 1, :group => :warden, :title => "Warden Dorian", :field => :GRAND_STAGE,
        :intro       => "\\pf[DORIAN,happy]Dorian: Spotlight up, curtains wide! Let us see if the Champion still remembers how to command a grand stage!",
        :boss_rush   => "\\pf[DORIAN,happy]Dorian: An encore in Sovereign Rush? Marvelous! Play louder than the brass section, \\PN!",
        :player_win  => "\\pf[DORIAN,happy]Dorian: Bravo! Not a single missed cue from opening bar to final bow!",
        :player_lose => "\\pf[DORIAN,smug]Dorian: Curtain down! Catch your breath in the wings and rehearse for act two, Champion!"
      },
      :TAMSIN => {
        :rank => 2, :group => :warden, :title => "Warden Tamsin", :field => :SILKWOOD,
        :intro       => "\\pf[TAMSIN,happy]Tamsin: Don't let the silk banners fool you, Champion! My moths trained all month for a Pavilion rematch!",
        :boss_rush   => "\\pf[TAMSIN,happy]Tamsin: Boss Rush already? Hold tight, my wings are scattering fresh powder across the whole ring!",
        :player_win  => "\\pf[TAMSIN,happy]Tamsin: Oh, dazzling! You cut clean through every single web before I could even spin a trap!",
        :player_lose => "\\pf[TAMSIN,happy]Tamsin: Snagged! Never underestimate Gossamer Wood silk, even at level one hundred!"
      },
      :MARISOL => {
        :rank => 3, :group => :warden, :title => "Warden Marisol", :field => :WATER_SURFACE,
        :intro       => "\\pf[MARISOL,happy]Marisol: Saltmere tide brought me all the way to Driftwood Bastion! Ready to swim at full depth, \\PN?",
        :boss_rush   => "\\pf[MARISOL,happy]Marisol: Running the Sovereign Rush? Let's see if your sea legs hold up against a real squall!",
        :player_win  => "\\pf[MARISOL,happy]Marisol: Smooth sailing right through my riptide! You really are a sailor's Champion.",
        :player_lose => "\\pf[MARISOL,happy]Marisol: Undertow got you! Towel off and jump back in whenever the surf calls!"
      },
      :ROOK => {
        :rank => 4, :group => :warden, :title => "Warden Rook", :field => :NEON_GRID,
        :intro       => "\\pf[ROOK,happy]Rook: Amps dialed to eleven and the Neon Grid is humming! Let's rattle Driftwood's floorboards, Champion!",
        :boss_rush   => "\\pf[ROOK,happy]Rook: Boss Rush voltage! Hope your team brought rubber soles for this riff!",
        :player_win  => "\\pf[ROOK,happy]Rook: Whoa! Blew out every fuse on my side of the stage! Killer set, \\PN!",
        :player_lose => "\\pf[ROOK,smug]Rook: Short-circuited! Tune up your switch-ins and come back for the next gig!"
      },
      :SAHAR => {
        :rank => 5, :group => :warden, :title => "Warden Sahar", :field => :DESERT,
        :intro       => "\\pf[SAHAR,neutral]Sahar: The desert never rushes, Champion, yet it wears down every careless wall. Show me your patience.",
        :boss_rush   => "\\pf[SAHAR,neutral]Sahar: Sand rises once more for Sovereign Rush. Keep your eyes clear through the grit, \\PN.",
        :player_win  => "\\pf[SAHAR,happy]Sahar: Steady as bedrock beneath a shifting dune. Well earned, Champion.",
        :player_lose => "\\pf[SAHAR,neutral]Sahar: Even champions lose their footing in deep sand. Rise, shake off the dust, and return."
      },
      :CORVIN => {
        :rank => 6, :group => :warden, :title => "Warden Corvin", :field => :SWAMP,
        :intro       => "\\pf[CORVIN,neutral]Corvin: Mirefen's brew doesn't stay polite at level one hundred, \\PN. Mind every breath you take in this ring.",
        :boss_rush   => "\\pf[CORVIN,smug]Corvin: Boss Rush stamina test? Nothing drains a streak faster than patient venom.",
        :player_win  => "\\pf[CORVIN,happy]Corvin: Clean antidote! You read every toxic pivot before the fog even settled.",
        :player_lose => "\\pf[CORVIN,neutral]Corvin: The mire claims another hasty step. Study the cure and step back in."
      },
      :BRANN => {
        :rank => 7, :group => :warden, :title => "Warden Brann", :field => :VOLCANIC,
        :intro       => "\\pf[BRANN,happy]Brann: Hear that anvil roar, Champion?! Let's temper your streak in pure Ashkaar fire!",
        :boss_rush   => "\\pf[BRANN,happy]Brann: Sovereign Rush! No cooling off between bouts, just white-hot steel straight off the coals!",
        :player_win  => "\\pf[BRANN,happy]Brann: Bwahaha! Pure Damascus temper! Not a single spark shook your stance!",
        :player_lose => "\\pf[BRANN,happy]Brann: Melted clean down to slag! Reforge your squad and meet me back at the hearth!"
      },
      :KAITO => {
        :rank => 8, :group => :warden, :title => "Warden Kaito", :field => :COLOSSEUM,
        :intro       => "\\pf[KAITO,neutral]Kaito: No badges at stake today, Champion. Just honest footwork, bare knuckles, and level-one-hundred grit!",
        :boss_rush   => "\\pf[KAITO,happy]Kaito: Sovereign Rush proves who trained when nobody was watching. Raise your guard, \\PN!",
        :player_win  => "\\pf[KAITO,happy]Kaito: Crisp form, zero wasted motion! That right there is the stance of a true master!",
        :player_lose => "\\pf[KAITO,neutral]Kaito: Your guard dropped on the third exchange. Drill that timing and challenge me again."
      },
      :JUNO => {
        :rank => 9, :group => :warden, :title => "Warden Juno", :field => :FLOWER_GARDEN,
        :intro       => "\\pf[JUNO,happy]Juno: Look how far we came since that quiet morning in Elowen! Ready to trade everything we learned, \\PN?",
        :boss_rush   => "\\pf[JUNO,happy]Juno: Meeting you right in the middle of Boss Rush feels just like old times on the road!",
        :player_win  => "\\pf[JUNO,happy]Juno: Still shining brighter than anyone I know! Keep carrying that light all the way to Tove!",
        :player_lose => "\\pf[JUNO,happy]Juno: Hey, I wasn't going to stay a rookie forever! Catch your breath and let's go again!"
      },
      :ANJA => {
        :rank => 10, :group => :warden, :title => "Warden Anja", :field => :FROZEN_LAKE,
        :intro       => "\\pf[ANJA,neutral]Anja: Thin ice rewards precision and punishes panic. Let us see how your Champion squad handles Isenmar frost.",
        :boss_rush   => "\\pf[ANJA,neutral]Anja: Sovereign Rush brings the coldest wind of the season. Brace your team, \\PN.",
        :player_win  => "\\pf[ANJA,happy]Anja: Not a single slip across the whole rink. Clean work, Champion.",
        :player_lose => "\\pf[ANJA,neutral]Anja: Frozen solid. Bring warmer coverage next time you step onto my ice."
      },
      :ODESSA => {
        :rank => 11, :group => :warden, :title => "Warden Odessa", :field => :STORMFRONT,
        :intro       => "\\pf[ODESSA,happy]Odessa: Wind's kicking up off the outer reefs! Let's see if your team can fly straight through a gale, \\PN!",
        :boss_rush   => "\\pf[ODESSA,happy]Odessa: Clear skies ahead? Not while I'm guarding this Boss Rush slot!",
        :player_win  => "\\pf[ODESSA,happy]Odessa: Right through the eye of the storm! Best tail-wind I've flown against all year!",
        :player_lose => "\\pf[ODESSA,smug]Odessa: Grounded by a crosswind! Trim your sails and climb back up!"
      },
      :ILSA => {
        :rank => 12, :group => :warden, :title => "Warden Ilsa", :field => :MINDSCAPE,
        :intro       => "\\pf[ILSA,neutral]Ilsa: Quiet your thoughts, Champion. Inside the Mindscape, hesitation shows three turns before you move.",
        :boss_rush   => "\\pf[ILSA,neutral]Ilsa: A focused mind endures a marathon of bosses. Let me weigh your clarity, \\PN.",
        :player_win  => "\\pf[ILSA,happy]Ilsa: Clear as glass, sharp as a prism. Even my sharpest predictions fell a step behind.",
        :player_lose => "\\pf[ILSA,neutral]Ilsa: Your rhythm drifted under pressure. Clear your head and step back onto the floor."
      },
      :BASTIAN => {
        :rank => 13, :group => :warden, :title => "Warden Bastian", :field => :CRYSTAL_CAVERN,
        :intro       => "\\pf[BASTIAN,happy]Bastian: Good stone takes centuries to set, and my team hits just as hard! Stand firm, Champion!",
        :boss_rush   => "\\pf[BASTIAN,happy]Bastian: Sovereign Rush! Let's see if your hammers can still chip granite this deep in the gauntlet!",
        :player_win  => "\\pf[BASTIAN,happy]Bastian: Ha! Cracked my toughest crystals clean down the seam! Fine work, \\PN!",
        :player_lose => "\\pf[BASTIAN,neutral]Bastian: Solid rock doesn't budge for half-measures. Sharpen your picks and return!"
      },
      :YSOLDE => {
        :rank => 14, :group => :warden, :title => "Warden Ysolde", :field => :HOLLOW_CATHEDRAL,
        :intro       => "\\pf[YSOLDE,neutral]Ysolde: Lanterns low, voices hushed. Even in bright Driftwood Bastion, the quiet spirits remember every battle.",
        :boss_rush   => "\\pf[YSOLDE,neutral]Ysolde: Step softly through the Sovereign Rush, Champion. My ghosts love a weary opponent.",
        :player_win  => "\\pf[YSOLDE,happy]Ysolde: Warm light right through the veil. My spirits bow with genuine respect, \\PN.",
        :player_lose => "\\pf[YSOLDE,neutral]Ysolde: The shadows closed gently around your team. Rest by the lantern and try once more."
      },
      :MAGNUS => {
        :rank => 15, :group => :warden, :title => "Warden Magnus", :field => :FACTORY,
        :intro       => "\\pf[MAGNUS,neutral]Magnus: Every bolt torqued, every armor plate polished to spec. Show me whether your Champion title holds up under load.",
        :boss_rush   => "\\pf[MAGNUS,neutral]Magnus: Sovereign Rush endurance audit. Let us test your steel against mine, \\PN.",
        :player_win  => "\\pf[MAGNUS,happy]Magnus: Structural integrity verified. You broke through my finest alloy cleanly.",
        :player_lose => "\\pf[MAGNUS,neutral]Magnus: Your offense buckled against real iron. Rebalance your specs and return."
      },
      :NYX => {
        :rank => 16, :group => :warden, :title => "Warden Nyx", :field => :NEW_MOON,
        :intro       => "\\pf[NYX,smug]Nyx: No streetlamps, no mercy, no soft openings. Ready to dance under a New Moon, Champion?",
        :boss_rush   => "\\pf[NYX,smug]Nyx: Boss Rush in the dark? My favorite kind of wager, \\PN.",
        :player_win  => "\\pf[NYX,happy]Nyx: Tch... saw right through every feint I threw. Alright, you win this pot cleanly.",
        :player_lose => "\\pf[NYX,smug]Nyx: Pocketed! Never blink when the Moon Market deals the cards."
      },
      :CELESTINE => {
        :rank => 17, :group => :warden, :title => "Warden Celestine", :field => :FAIRY_TALE,
        :intro       => "\\pf[CELESTINE,happy]Celestine: Every good fairy tale saves its sharpest thorns for the final chapter. Shall we begin, Champion?",
        :boss_rush   => "\\pf[CELESTINE,happy]Celestine: A Sovereign Rush worthy of song! Show me the courage that freed our sky, \\PN!",
        :player_win  => "\\pf[CELESTINE,happy]Celestine: Truly enchanting! Even dragons couldn't ask for a finer display of heart.",
        :player_lose => "\\pf[CELESTINE,neutral]Celestine: Even heroes pause between chapters. Rest beneath the blossoms and return."
      },
      :SIGRUN => {
        :rank => 18, :group => :warden, :title => "Warden Sigrun", :field => :DRAGONS_DEN,
        :intro       => "\\pf[SIGRUN,neutral]Sigrun: Eighteen Wardens stand behind Velmora's sky, and my dragons guard the highest peak. Hold nothing back, \\PN!",
        :boss_rush   => "\\pf[SIGRUN,happy]Sigrun: Sovereign Rush! Hear my wyrms answering your call from the rafters!",
        :player_win  => "\\pf[SIGRUN,happy]Sigrun: Magnificent! You stood eye to eye with the full fury of the Dragon's Den and never flinched!",
        :player_lose => "\\pf[SIGRUN,neutral]Sigrun: A dragon's fire spares no hesitation. Steel your resolve and fly back into the ring."
      },

      # ---- 5 Rivals (19..23) -------------------------------------------------
      :REID => {
        :rank => 19, :group => :rival, :title => "Rival Reid", :field => :CITY,
        :intro       => "\\pf[REID,happy]Reid: Surprise! Signed up for the Pavilion Boss bracket just to catch you off guard, \\PN! Ready to race?!",
        :boss_rush   => "\\pf[REID,happy]Reid: Boss Rush slot nineteen! No slowing down now, partner, let's bring the house down!",
        :player_win  => "\\pf[REID,happy]Reid: Argh, so close! Next time I'm shaving half a second off every switch!",
        :player_lose => "\\pf[REID,happy]Reid: Yes!! Took a Pavilion bout off the Champion! Wait till Tessa hears about this!"
      },
      :TESSA => {
        :rank => 20, :group => :rival, :title => "Rival Tessa", :field => :MIRROR_ARENA,
        :intro       => "\\pf[TESSA,smug]Tessa: Thought you'd breeze past the twentieth boss slot? Not while my Mirror Arena team is warmed up!",
        :boss_rush   => "\\pf[TESSA,happy]Tessa: Sovereign Rush? Good, I like beating you when the crowd is actually paying attention!",
        :player_win  => "\\pf[TESSA,happy]Tessa: Okay, fine, that last read was genuinely brilliant. Don't look so smug about it!",
        :player_lose => "\\pf[TESSA,smug]Tessa: Check and mate! Better luck on your next streak, Champion!"
      },
      :MILA => {
        :rank => 21, :group => :rival, :title => "Rival Mila", :field => :STARLIGHT,
        :intro       => "\\pf[MILA,happy]Mila: I tuned my whole six-Pokémon squad for the Pavilion floor, \\PN! Let's see how my theory holds against your instinct!",
        :boss_rush   => "\\pf[MILA,happy]Mila: Boss Rush battle twenty-one! Every calculation is locked in, let's make it unforgettable!",
        :player_win  => "\\pf[MILA,happy]Mila: You broke three of my favorite predictions in two turns! Remind me to write that down!",
        :player_lose => "\\pf[MILA,happy]Mila: My strategy held from turn one to finish! Come back anytime for a rematch!"
      },
      :ROMAN => {
        :rank => 22, :group => :rival, :title => "Rival Roman", :field => :COLOSSEUM,
        :intro       => "\\pf[ROMAN,happy]Roman: Step right up, \\PN! No holding back on the Pavilion marble, I want a proper slugfest!",
        :boss_rush   => "\\pf[ROMAN,happy]Roman: Sovereign Rush?! Now you're speaking my language! Give me your heaviest swing!",
        :player_win  => "\\pf[ROMAN,happy]Roman: Wooo! Felt every single hit in my ribs! That's why you wear the belt!",
        :player_lose => "\\pf[ROMAN,happy]Roman: Down goes the Champion! Ha! Come back when your team wants round two!"
      },
      :MINA => {
        :rank => 23, :group => :rival, :title => "Vigil Partner Mina", :field => :RAINBOW,
        :intro       => "\\pf[MINA,happy]Mina: Harlan told me I earned my own Pavilion Boss plaque! Watch how much stronger my team grew since Crownhaven, \\PN!",
        :boss_rush   => "\\pf[MINA,happy]Mina: Boss Rush under a Rainbow field! Let's shine bright enough to see from Ferrow's Landing!",
        :player_win  => "\\pf[MINA,happy]Mina: You didn't hold back for a single second! Thank you, \\PN, that was the best match of my life!",
        :player_lose => "\\pf[MINA,happy]Mina: Wait, I really held the floor?! Keep pushing, Champion, I know you'll beat me next run!"
      },

      # ---- 5 Story Figures (24..28) ------------------------------------------
      :HARLAN => {
        :rank => 24, :group => :story, :title => "Former Champion Harlan", :field => :PRISM_ARENA,
        :intro       => "\\pf[HARLAN,happy]Harlan: Stepping out of retirement just long enough to test your Pavilion streak, \\PN. Show me you haven't gone rusty.",
        :boss_rush   => "\\pf[HARLAN,neutral]Harlan: Sovereign Rush separates contenders from legends. Give me your sharpest formation, Champion.",
        :player_win  => "\\pf[HARLAN,happy]Harlan: Clean, composed, and fearless. Velmora's crown couldn't rest on steadier shoulders.",
        :player_lose => "\\pf[HARLAN,happy]Harlan: Looks like the old coat still fits when it matters. Dust off and come back strong."
      },
      :HARU => {
        :rank => 25, :group => :story, :title => "Chief Haru", :field => :MEADOW,
        :intro       => "\\pf[HARU,happy]Chief Haru: Fernveil's elders don't often travel out to sea, yet a Pavilion match with Velmora's Champion is worth the ferry!",
        :boss_rush   => "\\pf[HARU,happy]Chief Haru: Steady breath, rooted stance. Let the meadow test your spirit in Sovereign Rush!",
        :player_win  => "\\pf[HARU,happy]Chief Haru: Gentle hands and thunderous resolve. Fernveil is proud to call you friend, \\PN.",
        :player_lose => "\\pf[HARU,happy]Chief Haru: Even tall oaks bend before a quiet wind. Share tea with us and try again!"
      },
      :ASTRID => {
        :rank => 26, :group => :story, :title => "Captain Astrid", :field => :WATER_SURFACE,
        :intro       => "\\pf[ASTRID,happy]Captain Astrid: Enough ferrying you back and forth, Champion! Time to test your mettle deck-to-deck on open water!",
        :boss_rush   => "\\pf[ASTRID,happy]Captain Astrid: Full sails for Sovereign Rush! Hold onto your hat, \\PN!",
        :player_win  => "\\pf[ASTRID,happy]Captain Astrid: Haha! Sunk my whole flagship without spilling a drop of grog! Well fought!",
        :player_lose => "\\pf[ASTRID,happy]Captain Astrid: Overboard! Don't worry, my crew fishes Champions out free of charge!"
      },
      :MAREN => {
        :rank => 27, :group => :story, :title => "Broker Maren", :field => :CHESS_BOARD,
        :intro       => "\\pf[MAREN,smug]Broker Maren: Every battle is just leverage and timing, Champion. Care to see how an information broker plays chess?",
        :boss_rush   => "\\pf[MAREN,smug]Broker Maren: Sovereign Rush odds are stacked six to one against you. Let's see if you beat the spread.",
        :player_win  => "\\pf[MAREN,happy]Broker Maren: Cleaned out my whole board! Remind me never to bet against you again, \\PN.",
        :player_lose => "\\pf[MAREN,smug]Broker Maren: House wins this hand! Bring fresh capital and rematch me anytime."
      },
      :DARO => {
        :rank => 28, :group => :story, :title => "Radical Daro", :field => :ASHEN_WASTE,
        :intro       => "\\pf[DARO,angry]Daro: No polite Pavilion bows from me, Champion! If you want past slot twenty-eight, fight like the whole sky's on fire!",
        :boss_rush   => "\\pf[DARO,happy]Daro: Boss Rush chaos?! Now THAT is worth climbing off the barricades for!",
        :player_win  => "\\pf[DARO,happy]Daro: Ha! Alright, Champion, you walk the walk! Keep shaking the dust off this region!",
        :player_lose => "\\pf[DARO,smug]Daro: Too slow! Come back angry enough to break concrete!"
      },

      # ---- 7 Forefathers Cameos (29..35) -------------------------------------
      :SHELLY => {
        :rank => 29, :group => :cameo, :title => "Forefather Shelly", :field => :FLOWER_GARDEN,
        :intro       => "\\pf[SHELLY,happy]Shelly: Oh! Um, hi again, \\PN! I promised Heather and the others I wouldn't hold back in the Pavilion, so... let's do our best!",
        :boss_rush   => "\\pf[SHELLY,happy]Shelly: My bugs aren't scared of Sovereign Rush anymore! Let's show you how brave we've gotten!",
        :player_win  => "\\pf[SHELLY,happy]Shelly: Whoa, your team moves so smoothly together! I'm going to write everything down in my journal!",
        :player_lose => "\\pf[SHELLY,happy]Shelly: Eep... my Sticky Web strategy actually worked! Good match, \\PN!"
      },
      :GARRET => {
        :rank => 30, :group => :cameo, :title => "Forefather Garret", :field => :VOLCANIC,
        :intro       => "\\pf[GARRET,happy]Garret: Heard Velmora built a Pavilion tough enough to rival anything back home. Show me what you've got, Champion!",
        :boss_rush   => "\\pf[GARRET,happy]Garret: Sovereign Rush? Now that's the kind of heat I crossed an ocean to feel!",
        :player_win  => "\\pf[GARRET,happy]Garret: Damn fine battle! You've got real fire behind that calm face, \\PN.",
        :player_lose => "\\pf[GARRET,smug]Garret: Too hot to handle this round! Patch up and bring me a rematch!"
      },
      :AMARIA => {
        :rank => 31, :group => :cameo, :title => "Forefather Amaria", :field => :WATER_SURFACE,
        :intro       => "\\pf[AMARIA,happy]Amaria: The water around Driftwood Bastion feels so clear and peaceful. Let's share a graceful match, Champion.",
        :boss_rush   => "\\pf[AMARIA,neutral]Amaria: Even gentle tides carry immense depth in Sovereign Rush. Ready yourself, \\PN.",
        :player_win  => "\\pf[AMARIA,happy]Amaria: Truly lovely! You handled every surge with so much warmth and care.",
        :player_lose => "\\pf[AMARIA,neutral]Amaria: Oh, don't look discouraged! The water is always kinder on the second swim."
      },
      :TITANIA => {
        :rank => 32, :group => :cameo, :title => "Forefather Titania", :field => :FAIRY_TALE,
        :intro       => "\\pf[TITANIA,neutral]Titania: Skip the pleasantries, Champion. Draw your steel and prove you earned this fairy-tale ending.",
        :boss_rush   => "\\pf[TITANIA,angry]Titania: Sovereign Rush. No mercy, no fairy dust, just sharp blades. Come.",
        :player_win  => "\\pf[TITANIA,neutral]Titania: ...Hmph. Not bad at all. You actually have the spine to match the crown.",
        :player_lose => "\\pf[TITANIA,neutral]Titania: Sloppy. If you want to survive my blades, stop blinking."
      },
      :SHIV => {
        :rank => 33, :group => :cameo, :title => "Forefather Shiv", :field => :NEW_MOON,
        :intro       => "\\pf[SHIV,smug]Shiv: Well, well, Velmora's golden kid! Let's see how fast your shiny streak cracks when I cut loose!",
        :boss_rush   => "\\pf[SHIV,smug]Shiv: Boss thirty-three in Sovereign Rush? Hope you've got something left in the tank!",
        :player_win  => "\\pf[SHIV,happy]Shiv: Tch, alright, you've got bite! Guess Velmora's Champion isn't all talk after all.",
        :player_lose => "\\pf[SHIV,smug]Shiv: Lights out, Champion! Come find me when you want to settle the score."
      },
      :LIN => {
        :rank => 34, :group => :cameo, :title => "Forefather Lin", :field => :GLITCH,
        :intro       => "\\pf[LIN,deadpan]Lin: Thirty-three bosses cleared, and you still walk onto a glitching floor without flinching. Amusing. Begin.",
        :boss_rush   => "\\pf[LIN,deadpan]Lin: Let us see whether your little streak survives something that does not play by Velmora's rules.",
        :player_win  => "\\pf[LIN,smug]Lin: ...Interesting. You actually solved the board. Perhaps I will stay in Driftwood a little longer.",
        :player_lose => "\\pf[LIN,deadpan]Lin: Predictable. Try again when you stop playing like a challenger and start playing like a sovereign."
      },
      :NOVA => {
        :rank => 35, :group => :cameo, :title => "Forefather Nova", :field => :STARLIGHT,
        :intro       => "\\pf[NOVA,happy]Nova: Thirty-fifth seat right before Director Tove! Hope you're ready for fireworks under Starlight, \\PN!",
        :boss_rush   => "\\pf[NOVA,happy]Nova: One step from the summit of Sovereign Rush! Give me everything you've got, Champion!",
        :player_win  => "\\pf[NOVA,happy]Nova: Whoa, you totally outshone me! Go knock Mentor Tove's socks off in bout thirty-six!",
        :player_lose => "\\pf[NOVA,smug]Nova: Too bright for you this time! Shake off the stars and climb right back up!"
      },

      # ---- 36th Sovereign Boss: Pavilion Director Tove -----------------------
      :TOVE => {
        :rank => 36, :group => :director, :title => "Pavilion Director Tove", :field => :PRISM_ARENA,
        :intro       => "\\pf[TOVE,happy]Mentor Tove: Thirty-five Wardens, rivals, and legends stood before you, and now only the Pavilion Director remains. Step forward, \\PN!",
        :boss_rush   => "\\pf[TOVE,happy]Mentor Tove: Final bout of Sovereign Rush! Every lesson you learned from Ferrow's Landing to The Nineteenth Dais comes down to this ring!",
        :player_win  => "\\pf[TOVE,happy]Mentor Tove: Unbelievable! Clean technique, unshakable heart, and a team worthy of the ages! The Prism Pavilion belongs to you, Sovereign!",
        :player_lose => "\\pf[TOVE,happy]Mentor Tove: Ha! Your old mentor still has a few tricks up her sleeve! Rest your squad and come claim the thirty-sixth seat!"
      }
    }.freeze

    #---------------------------------------------------------------------------
    # Clean Lookup Helpers
    #---------------------------------------------------------------------------
    module_function

    def pavilion_line(key, *args)
      val = PAVILION_DESK[key.to_sym]
      return nil unless val
      return val.dup if val.is_a?(Array)
      out = val.dup
      args.each_with_index { |a, i| out = out.gsub("{#{i + 1}}", a.to_s) }
      out
    end

    def rental_team(id)
      RENTAL_TEAMS[id.to_sym]
    end

    def pavilion_boss(id)
      PAVILION_BOSSES[id.to_sym]
    end

    def pavilion_boss_by_rank(rank)
      PAVILION_BOSSES.values.find { |b| b[:rank] == rank.to_i }
    end
  end
end
