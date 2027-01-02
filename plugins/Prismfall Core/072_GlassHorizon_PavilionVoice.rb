#===============================================================================
# Prismfall Core - 072 Glass Horizon Prism Pavilion & 36 Named Boss Voice Pack
# (Gemini, 2026-12-22; Rev 2.1 Canon Voice & <=95c Natural-Flow Pass, 2027-01-02)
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
#   - 100% Rev 2.1 canon & true character personalities (zero pre-reboot leaks)
#   - Natural flowing speech (no turn-taking jabs/punchlines), <= 95 spoken chars
#   - Zero em-dashes or stage directions inside dialogue strings
#   - Clean \pf[ID,expr] tags matching 014_Portraits.rb
#===============================================================================

module Prismfall
  module GlassHorizonVoice
    #===========================================================================
    # 1. PRISM PAVILION DESK, MODES & CEREMONY LINES (Driftwood Bastion, 973)
    #===========================================================================
    PAVILION_DESK = {
      :closed =>
        "Steward: The Pavilion floor is still calibrating. Reach Driftwood after the Festival.",
      :welcome =>
        "Steward: Welcome to the Prism Pavilion of Driftwood Bastion. Pick your format and step in.",
      :mode_singles =>
        "Singles Streak: Enter three or six at Lv. 50 or Lv. 100. A Boss waits every tenth bout.",
      :mode_doubles =>
        "Doubles Streak: Bring four or six for Doubles. Synergy carries the floor; a Boss waits on ten.",
      :mode_field_draft =>
        "Prism Field-Draft: Five bouts locked onto {1}. Check the field notes before picking your six.",
      :mode_rental =>
        "Rental Showcase: Borrow one of twelve curated six-Pokémon teams built by Velmora's finest.",
      :mode_boss_rush =>
        "Sovereign Boss Rush: Face every unlocked Pavilion Boss in order, healed between bouts.",
      :boss_incoming =>
        "Steward: Bout {1} of the circuit! The Pavilion chimes ring for Boss {2}: {3}!",
      :bp_exchange =>
        "Quartermaster: Welcome to the BP Counter. You hold {1} BP for Mints, Caps, Patches, or gear.",
      :ribbon_ceremony => [
        "\\pf[TOVE,happy]Mentor Tove: Thirty-six bosses: Wardens, rivals, Forefathers, and myself, all on one floor.",
        "\\pf[TOVE,happy]Mentor Tove: Stand tall, \\PN. Driftwood Bastion awards you the Prism Sovereign Ribbon."
      ]
    }.freeze

    #===========================================================================
    # 2. ALL 12 CURATED RENTAL SHOWCASE TEAMS
    #===========================================================================
    RENTAL_TEAMS = {
      :REID => {
        :title => "Reid's Swift Core",
        :blurb => "Fast pivots and priority pressure built to keep opponents scrambling from turn one."
      },
      :TESSA => {
        :title => "Tessa's Trick Room",
        :blurb => "Clean speed inversion paired with sturdy setters that punish careless fast sweepers."
      },
      :HARLAN => {
        :title => "Harlan's Champion Balance",
        :blurb => "Steady defensive pivots anchoring late-game sweepers tuned for ten-bout endurance."
      },
      :MAGNUS => {
        :title => "Magnus's Heavy Iron",
        :blurb => "Armored Steel walls and hazard pressure built to wear fragile teams down cleanly."
      },
      :ANJA => {
        :title => "Anja's Hailstorm",
        :blurb => "Snow-boosted defenses, Aurora Veil, and steady Blizzard pressure across frozen ground."
      },
      :SIGRUN => {
        :title => "Sigrun's Dragon Dance",
        :blurb => "Relentless Dragon setup sweepers backed by timed screens and wide move coverage."
      },
      :NYX => {
        :title => "Nyx's Moon Veil",
        :blurb => "Dark and Ghost pressure leaning on status, Taunt traps, and quiet priority finishes."
      },
      :SHELLY => {
        :title => "Shelly's Web Swarm",
        :blurb => "Sticky Web speed control backing surprisingly hard-hitting Bug-type wallbreakers."
      },
      :SHIV => {
        :title => "Shiv's Hyper-Offense",
        :blurb => "Early hazards and six direct attackers built to close bouts before defenses settle."
      },
      :NOVA => {
        :title => "Nova's Sun & Fairy",
        :blurb => "Bright solar wallbreakers supported by Fairy coverage and smooth offensive switches."
      },
      :TOVE => {
        :title => "Tove's Fighting Dojo",
        :blurb => "Disciplined martial counters, priority strikes, and clean breaking power vs bulky cores."
      },
      :LYRA => {
        :title => "Mireya's Starlight",
        :blurb => "Swift twilight dragons and spectral disruptors tuned for Starlight and open arenas."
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
        :intro       => "\\pf[DORIAN,happy]Dorian: Proper footlights at last, darling! Let us see how the Champion holds center stage.",
        :boss_rush   => "\\pf[DORIAN,happy]Dorian: An encore in Sovereign Rush? Marvelous. Do try to play louder than the brass, \\PN.",
        :player_win  => "\\pf[DORIAN,happy]Dorian: Bravo! Not a single missed cue from opening bar to final bow.",
        :player_lose => "\\pf[DORIAN,smug]Dorian: Curtain down. Catch your breath in the wings and rehearse for act two, darling."
      },
      :TAMSIN => {
        :rank => 2, :group => :warden, :title => "Warden Tamsin", :field => :SILKWOOD,
        :intro       => "\\pf[TAMSIN,happy]Tamsin: Oh, it's really you! My moths practiced all month for a Pavilion match with you.",
        :boss_rush   => "\\pf[TAMSIN,happy]Tamsin: Boss Rush already? Hold on, I just finished threading fresh silk across the ring!",
        :player_win  => "\\pf[TAMSIN,happy]Tamsin: Oh, clean cut! You slipped past every web before I could even finish the pattern!",
        :player_lose => "\\pf[TAMSIN,happy]Tamsin: Oh! I actually tangled the Champion! Sorry, um, good match!"
      },
      :MARISOL => {
        :rank => 3, :group => :warden, :title => "Warden Marisol", :field => :WATER_SURFACE,
        :intro       => "\\pf[MARISOL,happy]Marisol: Good seeing you out on open water, kid. Let's see if your sea legs still hold.",
        :boss_rush   => "\\pf[MARISOL,happy]Marisol: Running the whole Sovereign Rush? Pace your breathing. This swell hits heavy.",
        :player_win  => "\\pf[MARISOL,happy]Marisol: Clean sailing straight through my riptide. You earned that crown twice over.",
        :player_lose => "\\pf[MARISOL,happy]Marisol: Undertow caught your boots. Towel off and come back when the tide turns."
      },
      :ROOK => {
        :rank => 4, :group => :warden, :title => "Warden Rook", :field => :NEON_GRID,
        :intro       => "\\pf[ROOK,happy]Rook: Pavilion grid is live, chat's packed, and you're standing across from me. Let's go!",
        :boss_rush   => "\\pf[ROOK,happy]Rook: Boss Rush slot four! Don't blink, \\PN, Lumen's watching this whole circuit!",
        :player_win  => "\\pf[ROOK,happy]Rook: Whoa, blew out every breaker on my side! Chat's clipping that finish, \\PN!",
        :player_lose => "\\pf[ROOK,smug]Rook: Short-circuited! Tune up your switch-ins and run it back with me next stream."
      },
      :SAHAR => {
        :rank => 5, :group => :warden, :title => "Warden Sahar", :field => :DESERT,
        :intro       => "\\pf[SAHAR,neutral]Sahar: The desert never hurries, yet it wears down careless walls. Show me your patience.",
        :boss_rush   => "\\pf[SAHAR,neutral]Sahar: Sand rises again for Sovereign Rush. Keep your bearings through the glare, \\PN.",
        :player_win  => "\\pf[SAHAR,happy]Sahar: Steady as bedrock under shifting dunes. Well earned, Champion.",
        :player_lose => "\\pf[SAHAR,neutral]Sahar: Deep sand trips even careful feet. Brush off the dust and step back in."
      },
      :CORVIN => {
        :rank => 6, :group => :warden, :title => "Warden Corvin", :field => :SWAMP,
        :intro       => "\\pf[CORVIN,neutral]Corvin: Mirefen's air doesn't get any gentler at level one hundred, \\PN. Watch your breath.",
        :boss_rush   => "\\pf[CORVIN,smug]Corvin: Sovereign Rush stamina check. Nothing drains a tired team like patient venom.",
        :player_win  => "\\pf[CORVIN,happy]Corvin: Clean antidote. You read every pivot before the fog even settled.",
        :player_lose => "\\pf[CORVIN,neutral]Corvin: The mire catches hasty steps. Study the dosage and come back fresh."
      },
      :BRANN => {
        :rank => 7, :group => :warden, :title => "Warden Brann", :field => :VOLCANIC,
        :intro       => "\\pf[BRANN,neutral]Brann: Good floor. Takes heat without cracking. Step up and let's test your steel, \\PN.",
        :boss_rush   => "\\pf[BRANN,happy]Brann: Sovereign Rush. No cooling off between heats, just iron straight off the coals.",
        :player_win  => "\\pf[BRANN,happy]Brann: Hah. Clean grain, true temper. Not a spark shook your stance.",
        :player_lose => "\\pf[BRANN,neutral]Brann: Bent under the hammer. Reforge your line and meet me back at the hearth."
      },
      :KAITO => {
        :rank => 8, :group => :warden, :title => "Warden Kaito", :field => :COLOSSEUM,
        :intro       => "\\pf[KAITO,neutral]Kaito: No badges on the line today. Just honest footwork and full-strength grit, \\PN.",
        :boss_rush   => "\\pf[KAITO,happy]Kaito: Sovereign Rush shows who trained when nobody watched. Raise your guard!",
        :player_win  => "\\pf[KAITO,happy]Kaito: Crisp form, zero wasted steps! That's the stance of a real Champion.",
        :player_lose => "\\pf[KAITO,neutral]Kaito: Your guard dipped on the third exchange. Drill that timing and step back in."
      },
      :JUNO => {
        :rank => 9, :group => :warden, :title => "Warden Juno", :field => :FLOWER_GARDEN,
        :intro       => "\\pf[JUNO,happy]Juno: Look how far we came since Elowen! Ready to trade everything we learned, \\PN?",
        :boss_rush   => "\\pf[JUNO,happy]Juno: Running into you mid-Boss Rush feels just like travelling the road together again!",
        :player_win  => "\\pf[JUNO,happy]Juno: Still steady as ever! Keep going all the way up to Mentor Tove, \\PN!",
        :player_lose => "\\pf[JUNO,happy]Juno: Hey, I practiced hard for this seat! Catch your breath and let's go again!"
      },
      :ANJA => {
        :rank => 10, :group => :warden, :title => "Warden Anja", :field => :FROZEN_LAKE,
        :intro       => "\\pf[ANJA,neutral]Anja: Thin ice rewards precision and punishes haste. Let us test your footing, Champion.",
        :boss_rush   => "\\pf[ANJA,neutral]Anja: Sovereign Rush brings winter's longest stretch. Keep your balance, \\PN.",
        :player_win  => "\\pf[ANJA,happy]Anja: Not one slip across the whole rink. Cleanly tallied, Champion.",
        :player_lose => "\\pf[ANJA,neutral]Anja: Frozen through. Bring warmer answers next time you cross my ice."
      },
      :ODESSA => {
        :rank => 11, :group => :warden, :title => "Warden Odessa", :field => :STORMFRONT,
        :intro       => "\\pf[ODESSA,happy]Odessa: Crosswind's stiff off the outer reefs today! Ready to fly straight through it, \\PN?",
        :boss_rush   => "\\pf[ODESSA,happy]Odessa: Clear skies ahead? Not while I'm holding this Boss Rush slot!",
        :player_win  => "\\pf[ODESSA,happy]Odessa: Right through the eye of it! Smoothest landing I've watched all season.",
        :player_lose => "\\pf[ODESSA,smug]Odessa: Grounded by the updraft. Trim your wings and climb back up!"
      },
      :ILSA => {
        :rank => 12, :group => :warden, :title => "Warden Ilsa", :field => :MINDSCAPE,
        :intro       => "\\pf[ILSA,neutral]Ilsa: Quiet your thoughts, Champion. In the Mindscape, hesitation shows three turns early.",
        :boss_rush   => "\\pf[ILSA,neutral]Ilsa: A long gauntlet tests clarity more than force. Let me weigh yours, \\PN.",
        :player_win  => "\\pf[ILSA,happy]Ilsa: Clear and exact. Even my cleanest lines fell a step behind your reads.",
        :player_lose => "\\pf[ILSA,neutral]Ilsa: Your rhythm drifted under pressure. Clear your head and step back onto the floor."
      },
      :BASTIAN => {
        :rank => 13, :group => :warden, :title => "Warden Bastian", :field => :CRYSTAL_CAVERN,
        :intro       => "\\pf[BASTIAN,happy]Bastian: Good stone takes centuries to set, young 'un. Stand firm and test my seam!",
        :boss_rush   => "\\pf[BASTIAN,happy]Bastian: Sovereign Rush! Let's see if you can still crack granite this deep in the shaft.",
        :player_win  => "\\pf[BASTIAN,happy]Bastian: Ha! Split my toughest crystal right down the grain! Fine work, \\PN.",
        :player_lose => "\\pf[BASTIAN,neutral]Bastian: Solid rock doesn't budge for half-swings. Sharpen your picks and come back."
      },
      :YSOLDE => {
        :rank => 14, :group => :warden, :title => "Warden Ysolde", :field => :HOLLOW_CATHEDRAL,
        :intro       => "\\pf[YSOLDE,neutral]Ysolde: Lanterns low, voices soft. Even out at sea, quiet spirits remember old steps.",
        :boss_rush   => "\\pf[YSOLDE,neutral]Ysolde: Tread gently through the Sovereign Rush, \\PN. My wards notice weary hands.",
        :player_win  => "\\pf[YSOLDE,happy]Ysolde: Steady light straight through the hush. My spirits bow with real respect, \\PN.",
        :player_lose => "\\pf[YSOLDE,neutral]Ysolde: The quiet closed gently round you. Rest beside the lantern and return."
      },
      :MAGNUS => {
        :rank => 15, :group => :warden, :title => "Warden Magnus", :field => :FACTORY,
        :intro       => "\\pf[MAGNUS,neutral]Magnus: Every bolt torqued to spec. Let us see how your Champion title holds under load.",
        :boss_rush   => "\\pf[MAGNUS,neutral]Magnus: Sovereign Rush endurance audit. Step onto the testing plate, \\PN.",
        :player_win  => "\\pf[MAGNUS,happy]Magnus: Structural integrity verified. You broke through my best alloy cleanly.",
        :player_lose => "\\pf[MAGNUS,neutral]Magnus: Your offense buckled against real iron. Recalibrate your specs and return."
      },
      :NYX => {
        :rank => 16, :group => :warden, :title => "Warden Nyx", :field => :NEW_MOON,
        :intro       => "\\pf[NYX,smug]Nyx: No streetlamps, no soft openings. Ready for another turn under a New Moon, love?",
        :boss_rush   => "\\pf[NYX,smug]Nyx: Boss Rush in the dark? My favorite kind of wager, sweetheart.",
        :player_win  => "\\pf[NYX,happy]Nyx: Saw straight through every feint I laid down. Fair enough, you take this pot.",
        :player_lose => "\\pf[NYX,smug]Nyx: House collects. Never blink when Underveil deals the hand, love."
      },
      :CELESTINE => {
        :rank => 17, :group => :warden, :title => "Warden Celestine", :field => :FAIRY_TALE,
        :intro       => "\\pf[CELESTINE,happy]Celestine: Every good tale saves its sharpest thorns for last. Step forward, little walker.",
        :boss_rush   => "\\pf[CELESTINE,happy]Celestine: A Sovereign Rush worth singing! Show me the heart that held Velmora, \\PN.",
        :player_win  => "\\pf[CELESTINE,happy]Celestine: Truly lovely! I cannot lie, so hear it plain: you outshone my whole wood.",
        :player_lose => "\\pf[CELESTINE,neutral]Celestine: Even seasoned travellers pause between verses. Rest under the boughs and return."
      },
      :SIGRUN => {
        :rank => 18, :group => :warden, :title => "Warden Sigrun", :field => :DRAGONS_DEN,
        :intro       => "\\pf[SIGRUN,neutral]Sigrun: My wing guards the highest ridge in Velmora. Hold nothing back on this floor, \\PN.",
        :boss_rush   => "\\pf[SIGRUN,happy]Sigrun: Sovereign Rush! Hear my dragons answering you from the rafters!",
        :player_win  => "\\pf[SIGRUN,happy]Sigrun: Well fought! You stood face to face with my whole wing and never gave an inch.",
        :player_lose => "\\pf[SIGRUN,neutral]Sigrun: Wyrmfire punishes hesitation. Steady your nerve and climb back up."
      },

      # ---- 5 Rivals (19..23) -------------------------------------------------
      :REID => {
        :rank => 19, :group => :rival, :title => "Rival Reid", :field => :CITY,
        :intro       => "\\pf[REID,happy]Reid: Signed up for the Pavilion bracket just to see your face when I walked out, \\PN!",
        :boss_rush   => "\\pf[REID,happy]Reid: Slot nineteen in Sovereign Rush! Don't slow down on me now, let's give 'em a match!",
        :player_win  => "\\pf[REID,happy]Reid: Man, so close! Next time I'm shaving half a second off every switch.",
        :player_lose => "\\pf[REID,happy]Reid: Wait, I actually took a Pavilion match off you?! Mina's never letting you forget it!"
      },
      :TESSA => {
        :rank => 20, :group => :rival, :title => "Rival Tessa", :field => :MIRROR_ARENA,
        :intro       => "\\pf[TESSA,neutral]Tessa: Figured you'd make it to seat twenty, \\PN. Good. My Mirror Arena team is ready.",
        :boss_rush   => "\\pf[TESSA,happy]Tessa: Sovereign Rush suits us. No speeches, no distractions, just the match.",
        :player_win  => "\\pf[TESSA,happy]Tessa: Okay, that last read was genuinely sharp. Noted in permanent ink.",
        :player_lose => "\\pf[TESSA,smug]Tessa: Took that one fair and square. Catch your breath and run it back, Ferrow."
      },
      :MILA => {
        :rank => 21, :group => :rival, :title => "Rival Mila", :field => :STARLIGHT,
        :intro       => "\\pf[MILA,happy]Mila: Gran told me not to freeze up under the lights! Good seeing you out here, \\PN!",
        :boss_rush   => "\\pf[MILA,happy]Mila: Boss twenty-one under Starlight! Frostwick's listening on the radio, so bring it!",
        :player_win  => "\\pf[MILA,happy]Mila: Whoa, you blew straight through my best opening! Still had a blast, though!",
        :player_lose => "\\pf[MILA,happy]Mila: Wait, I held the floor?! Hot cider's on me after, then we're running it back!"
      },
      :ROMAN => {
        :rank => 22, :group => :rival, :title => "Rival Roman", :field => :COLOSSEUM,
        :intro       => "\\pf[ROMAN,neutral]Roman: Clean bracket, zero politics, level ground. Exactly how I wanted our rematch, \\PN.",
        :boss_rush   => "\\pf[ROMAN,serious]Roman: Twenty-two bouts deep and still upright. Let's see if your discipline holds.",
        :player_win  => "\\pf[ROMAN,serious]Roman: ...Clean line. You read the endgame two turns before I closed it. Fair win.",
        :player_lose => "\\pf[ROMAN,smug]Roman: My line held from turn one. Tighten your switches and bring me another set."
      },
      :MINA => {
        :rank => 23, :group => :rival, :title => "Vigil Partner Mina", :field => :RAINBOW,
        :intro       => "\\pf[MINA,happy]Mina: Harlan said I earned my own Pavilion seat! Watch how much stronger I got, \\PN!",
        :boss_rush   => "\\pf[MINA,happy]Mina: Boss Rush under a Rainbow field! Reid's cheering from row one, so don't hold back!",
        :player_win  => "\\pf[MINA,happy]Mina: You fought me full strength! Thank you, \\PN, that was the best match I've had!",
        :player_lose => "\\pf[MINA,happy]Mina: Wait, I really won?! Keep climbing, \\PN, I know you'll get me next run!"
      },

      # ---- 5 Story Figures (24..28) ------------------------------------------
      :HARLAN => {
        :rank => 24, :group => :story, :title => "Former Champion Harlan", :field => :PRISM_ARENA,
        :intro       => "\\pf[HARLAN,happy]Harlan: Stepped off the bench just long enough to check you haven't gone rusty, \\PN.",
        :boss_rush   => "\\pf[HARLAN,neutral]Harlan: Sovereign Rush tests stamina as much as nerve. Show me your steady hand.",
        :player_win  => "\\pf[HARLAN,happy]Harlan: Clean and composed. Velmora's crown couldn't rest on steadier shoulders.",
        :player_lose => "\\pf[HARLAN,happy]Harlan: Guess the old coat still fits when it counts. Dust off and come back strong."
      },
      :HARU => {
        :rank => 25, :group => :story, :title => "Chief Haru", :field => :MEADOW,
        :intro       => "\\pf[HARU,happy]Chief Haru: Fernveil rarely sends elders out to sea, yet a match with you is worth it.",
        :boss_rush   => "\\pf[HARU,neutral]Chief Haru: Steady breath, rooted stance. Let the meadow test your focus, \\PN.",
        :player_win  => "\\pf[HARU,happy]Chief Haru: Gentle hands and firm resolve. Fernveil is glad to call you friend, \\PN.",
        :player_lose => "\\pf[HARU,neutral]Chief Haru: Even tall oaks bend in a quiet wind. Share tea with us and try again."
      },
      :ASTRID => {
        :rank => 26, :group => :story, :title => "Captain Astrid", :field => :WATER_SURFACE,
        :intro       => "\\pf[ASTRID,happy]Captain Astrid: Enough charters and treaties, \\PN. Let's test shields across open water!",
        :boss_rush   => "\\pf[ASTRID,serious]Captain Astrid: Sovereign Rush holds no quarter. Lock your line and meet Isenmar's tide!",
        :player_win  => "\\pf[ASTRID,happy]Captain Astrid: True steel from start to finish! My crew will toast that match tonight.",
        :player_lose => "\\pf[ASTRID,neutral]Captain Astrid: You gave ground on the frost swell. Regroup and come test my flank again."
      },
      :MAREN => {
        :rank => 27, :group => :story, :title => "Quartermaster Maren", :field => :CHESS_BOARD,
        :intro       => "\\pf[MAREN,smug]Maren: Took a day off Mirefen's lifts just for this seat. Let's see how your odds look.",
        :boss_rush   => "\\pf[MAREN,neutral]Maren: Forty Nadir dockers bet you'd clear Boss Rush. Don't make me collect their coins.",
        :player_win  => "\\pf[MAREN,happy]Maren: Cleaned out my whole board. Nadir's drinking well tonight, Champion.",
        :player_lose => "\\pf[MAREN,smug]Maren: Dockers' odds held up this round. Catch your breath and try me again."
      },
      :DARO => {
        :rank => 28, :group => :story, :title => "Radical Daro", :field => :ASHEN_WASTE,
        :intro       => "\\pf[DARO,angry]Daro: Skip the polite Pavilion bows, \\PN. Give me an honest fight with real heat in it.",
        :boss_rush   => "\\pf[DARO,happy]Daro: Sovereign Rush! Alright, now this is worth hauling myself out to Driftwood for!",
        :player_win  => "\\pf[DARO,happy]Daro: Ha! Good fire! Keep shaking the dust off Velmora, Champion.",
        :player_lose => "\\pf[DARO,smug]Daro: Lost your footing on hot ash. Catch your breath and hit harder next time."
      },

      # ---- 7 Forefathers Cameos (29..35) -------------------------------------
      :SHELLY => {
        :rank => 29, :group => :cameo, :title => "Forefather Shelly", :field => :FLOWER_GARDEN,
        :intro       => "\\pf[SHELLY,happy]Shelly: Hi again, \\PN! I promised everyone back home I wouldn't hold back today.",
        :boss_rush   => "\\pf[SHELLY,happy]Shelly: My bugs aren't nervous in Sovereign Rush anymore! Let's do our best!",
        :player_win  => "\\pf[SHELLY,happy]Shelly: Your team moves so smoothly together! I'm writing that sequence in my journal.",
        :player_lose => "\\pf[SHELLY,happy]Shelly: Oh, my Sticky Web timing actually worked! That was a great match, \\PN!"
      },
      :GARRET => {
        :rank => 30, :group => :cameo, :title => "Forefather Garret", :field => :VOLCANIC,
        :intro       => "\\pf[GARRET,happy]Garret: Heard Velmora built a Pavilion that rivals anything back home. Show me, \\PN.",
        :boss_rush   => "\\pf[GARRET,happy]Garret: Sovereign Rush? Now that's the kind of fight I crossed an ocean for!",
        :player_win  => "\\pf[GARRET,happy]Garret: Damn fine match! You've got real fire behind that steady look, \\PN.",
        :player_lose => "\\pf[GARRET,smug]Garret: Got the jump on you this round. Patch up and bring me a rematch."
      },
      :AMARIA => {
        :rank => 31, :group => :cameo, :title => "Forefather Amaria", :field => :WATER_SURFACE,
        :intro       => "\\pf[AMARIA,happy]Amaria: The water round Driftwood Bastion is so clear. Let's share a good match, \\PN.",
        :boss_rush   => "\\pf[AMARIA,neutral]Amaria: Even calm tides carry deep currents in Sovereign Rush. Ready yourself, \\PN.",
        :player_win  => "\\pf[AMARIA,happy]Amaria: Truly lovely! You met every surge with such quiet steadiness.",
        :player_lose => "\\pf[AMARIA,neutral]Amaria: Don't look discouraged. The water is always kinder on the second swim."
      },
      :TITANIA => {
        :rank => 32, :group => :cameo, :title => "Forefather Titania", :field => :FAIRY_TALE,
        :intro       => "\\pf[TITANIA,neutral]Titania: Skip the pleasantries, Champion. Show me you earned this quiet ending.",
        :boss_rush   => "\\pf[TITANIA,angry]Titania: Sovereign Rush. No fairy dust, no stalling, just steel. Step up.",
        :player_win  => "\\pf[TITANIA,neutral]Titania: ...Hmph. Not bad. You actually have the spine to match the title.",
        :player_lose => "\\pf[TITANIA,neutral]Titania: Sloppy. Keep your eyes open if you want to clear my seat."
      },
      :SHIV => {
        :rank => 33, :group => :cameo, :title => "Forefather Shiv", :field => :NEW_MOON,
        :intro       => "\\pf[SHIV,smug]Shiv: Well, well, Velmora's Champion. Let's see how your streak holds when I cut loose.",
        :boss_rush   => "\\pf[SHIV,smug]Shiv: Seat thirty-three in Sovereign Rush. Hope you've still got gas left in the tank.",
        :player_win  => "\\pf[SHIV,happy]Shiv: Alright, you've got real bite. Guess the rumors about you weren't exaggerated.",
        :player_lose => "\\pf[SHIV,smug]Shiv: Lights out this round. Come back when you want to settle the tally."
      },
      :LIN => {
        :rank => 34, :group => :cameo, :title => "Forefather Lin", :field => :GLITCH,
        :intro       => "\\pf[LIN,deadpan]Lin: Thirty-three cleared, and you walk onto a glitching floor without blinking. Begin.",
        :boss_rush   => "\\pf[LIN,deadpan]Lin: Let us see if your streak survives a floor that ignores Velmora's neat rules.",
        :player_win  => "\\pf[LIN,smug]Lin: ...Interesting. You actually solved the board. I may stay in Driftwood awhile.",
        :player_lose => "\\pf[LIN,deadpan]Lin: Predictable. Return when you fight like a sovereign rather than a challenger."
      },
      :NOVA => {
        :rank => 35, :group => :cameo, :title => "Forefather Nova", :field => :STARLIGHT,
        :intro       => "\\pf[NOVA,happy]Nova: Thirty-fifth seat right before Director Tove! Ready for Starlight, \\PN?",
        :boss_rush   => "\\pf[NOVA,happy]Nova: One step from the top of Sovereign Rush! Show me everything you've got!",
        :player_win  => "\\pf[NOVA,happy]Nova: Whoa, you completely outshone me! Go give Mentor Tove a bout to remember!",
        :player_lose => "\\pf[NOVA,smug]Nova: Too bright this time! Shake off the stars and climb right back up."
      },

      # ---- 36th Sovereign Boss: Pavilion Director Tove -----------------------
      :TOVE => {
        :rank => 36, :group => :director, :title => "Pavilion Director Tove", :field => :PRISM_ARENA,
        :intro       => "\\pf[TOVE,happy]Mentor Tove: Thirty-five stood before you, and now only I remain. Step forward, \\PN.",
        :boss_rush   => "\\pf[TOVE,happy]Mentor Tove: Final bout of Sovereign Rush! Everything from Ferrow to here comes down to this.",
        :player_win  => "\\pf[TOVE,happy]Mentor Tove: Clean form and steady heart! The Prism Pavilion belongs to you, Sovereign!",
        :player_lose => "\\pf[TOVE,happy]Mentor Tove: Your old mentor still keeps a few lessons in reserve. Rest up and return."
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
