#===============================================================================
# Prismfall Core - 084 What they say at the Festival (Claude, 2026-12-23; voiced by Gemini PF-40, 2027-01-01; engine 082, people 083)
#-------------------------------------------------------------------------------
# WORDS[person]: a deed's id => what they open with when that's what brought them. :hello is for a save the web can't read.
#   :beaten after rounds one to three, :crowned when they were the final; _cold when it was anger that brought them.
# HEARD[deed]: how somebody who wasn't there would put it, to finish "Maren says ...". A deed with no line here is never
#   passed on as the reason.
# HEARSAY[person]: how they bring up something they only heard. {1} is who told them, {2} what. foe_: who told them is somebody
#   they can't stand.
# Everybody names the thing you did, in their own voice, short (<= 95 spoken chars). Nobody says what you should have done,
# nobody mentions the player's Pokemon, and the people Vex's offers hurt don't know it was you.
#===============================================================================
module Prismfall
  module FestivalWeb
    ROUND = {
      1 => "Stadium Announcer: Round of Sixteen! One rule on this floor: fondness comes to test you, anger comes to beat you!",
      2 => "Stadium Announcer: Quarterfinals! Eight left standing, and the whole hall can feel the heat!",
      3 => "Stadium Announcer: Semifinals! Four left, and you could hear a pin drop. Please don't drop one.",
      4 => "Stadium Announcer: On your feet, Crownhaven! Two left on the glass: this is the GRAND FINAL!"
    }.freeze

    h = lambda { |*pairs| pairs.map { |e, t| say(:HARLAN, e, t) } }
    # The final, when it's somebody else's: he's on the dais with the crown. By what you did at the throne.
    HARLAN_WAITS = {
      :harlan  => h.(["neutral", "Not a scratch on me, thanks to you. Still strange watching someone else take the final."],
                     ["serious", "Orin's right under this floor, waiting on the bell. Take this match first. You earned it."]),
      :plate   => h.(["neutral", "Would've liked a crack at you myself, \\PN. Still got one good arm to lift a crown."],
                     ["serious", "Orin's right under this floor, waiting on the bell. Take this match first. You earned it."]),
      :zygarde => h.(["neutral", "Don't mind me up here. Got a sturdy rail to lean on and the best seat in Crownhaven."],
                     ["serious", "Orin's right under this floor, waiting on the bell. Take this match first. You earned it."]),
      nil      => h.(["neutral", "Twelve years I kept this floor for somebody. Always figured I'd be standing on it."],
                     ["serious", "Orin's right under this floor, waiting on the bell. Take this match first. You earned it."])
    }.freeze
    HARLAN_WAITS_BEATEN = h.(["happy", "You've already had your piece of me. This ring belongs to the two of you."],
                             ["serious", "Orin's right under this floor, waiting on the bell. Take this match first. You earned it."]).freeze
    HARLAN_FINAL = h.(["happy", "Twelve years I held this ring for someone who'd look past the crown."],
                      ["serious", "Orin's right underneath us, waiting on the bell. Let's give him something to hear."]).freeze
    # His own match: how he is
    HARLAN_BODY = {
      :harlan  => h.(["neutral", "Not a scratch on me. You saw to that. It's my old partner who's still in pieces."]),
      :plate   => h.(["neutral", "Ignore the sling. Been throwing left-handed all week. Only clipped the cat once."]),
      :zygarde => h.(["neutral", "Leg's still stiff from the throne. Don't you dare go soft on account of a limp."])
    }.freeze
    HARLAN_PIECES = h.(["shocked", "...Wait. Is that...? That's the rest of him! Coming straight in over the seats!"],
                       ["happy", "Every last cell of you. Took you long enough, old friend."]).freeze
    HARLAN_COMPLETE = (["Stadium Announcer: I've dropped my notes, folks! Eyes on the ring, that is ZYGARDE!"] + h.(["happy", "There you are. Whole again, right when we need you."])).freeze
    # The night before on his bench (495), and in between rounds on the dais (491)
    HARLAN_AT = {
      :bench => {
        :plays => { :harlan  => h.(["neutral", "Half that draw came out of fondness or spite for you. I put my name in too, to be sure."],
                                   ["happy", "Still some of him missing. Told him we could sit it out, and he bit my sleeve."]),
                    :plate   => h.(["neutral", "Fondness and grudges filled tomorrow's draw. I put my name in too, one arm and all."],
                                   ["happy", "Stewards made me sign three waivers before they'd take my entry."]),
                    :zygarde => h.(["neutral", "Tomorrow's draw is everyone you moved, fond or furious. I put my name in beside them."],
                                   ["happy", "This leg wants something to lean on. Zygarde volunteered."]),
                    nil      => h.(["neutral", "Tomorrow's draw is everyone your road moved, fond or furious. I put my name in too."],
                                   ["happy", "First time in twelve years I've had to sign my own entry slip."]) },
        :sits  => { :harlan  => h.(["happy", "Your draw's full of folks who love you or want your head. I'm sitting this one out."],
                                   ["neutral", "Still some of him missing, and I won't ask half a partner to hold that floor."]),
                    :plate   => h.(["happy", "Your draw's full of folks here to test you or beat you. I'm sitting this one out."],
                                   ["neutral", "Can't throw a Ball with this arm, \\PN. Still got the other one to lift the crown."]),
                    :zygarde => h.(["happy", "Half the bracket came to test you, half to drop you. Me, I'm holding the crown."],
                                   ["neutral", "Can't stand an hour on this leg. Somebody's got to play the old man on the dais."]),
                    nil      => h.(["happy", "Tomorrow's bracket is everyone you moved, in love or anger. I'm sitting it out."],
                                   ["neutral", "Twelve years on that floor is plenty. Tomorrow I'm just the old man with the crown."]) }
      },
      :dais => {
        :plays => { nil => h.(["serious", "This bracket draws whoever you moved, fond or furious. I'm in the mix with them."],
                              ["neutral", "If I'm handing Velmora's floor over, \\PN, I want to test you myself first."]) },
        :sits  => { :harlan  => h.(["neutral", "I'm sitting out, \\PN. He isn't all here. Winner gets the crown and a handshake."]),
                    :plate   => h.(["neutral", "Not playing on this arm, \\PN. Winner gets the crown off me, and half a handshake."]),
                    :zygarde => h.(["neutral", "Not playing on this leg, \\PN. Whoever wins can walk up here and fetch the crown."]),
                    nil      => h.(["neutral", "I'm sitting this one out, \\PN. Whoever holds the ring gets the crown and my hand."]) }
      }
    }.freeze

    # Somebody else has something to say while they walk on (Gemini's EX-07 to EX-12, REVIEW 74): the first one here that fits, at most one a
    # round. Everybody in it is where it says they are, and nobody has a patron they turned down or a sling they don't wear.
    ring = lambda { |t| "Stadium Announcer: #{t}" }
    chose = lambda { |k, *v| v.include?(Prismfall::Choices.get(k)) }
    CHATTER = [
      { :if  => proc { |who, _n| who == :DORIAN },
        :say => [ring.("Saltmere's own grand tragedian, everybody!"),
                 say(:DORIAN, "deadpan", "I stage matinees, friend. Please stop saying tragedian, it scares the ushers."),
                 ring.("Uh, folks, he's smiling, so I think we're safe!"),
                 say(:DORIAN, "smug", "Step left into the light, \\PN. Nobody likes fighting in the wings.")] },
      { :if  => proc { |who, _n| who == :ROOK },
        :say => [say(:ROOK, "happy", "Wait, is the stadium mic already live? Hi, Mum! Chat, stop spamming my coat!"),
                 ring.("Warden Rook, Bylaw Nine prohibits live polls on the floor."),
                 say(:ROOK, "smug", "They're just voting on whether I'm nervous. I'm not. ...Okay, maybe a little."),
                 ring.("Someone mute lapel four, please. Ring the bell.")] },
      { :if  => proc { |who, _n| who == :ROMAN && chose.(:ch15_roman_deal, :backs_orin) && !Prismfall::Tallies.tessa_splits? },          # he took Orin's chair, and she's still about
        :say => [say(:TESSA, "deadpan", "Orin's box seats are empty. Even your patron couldn't make time to watch."),
                 say(:ROMAN, "neutral", "I didn't ask him to come. I'm here to settle the bracket, not perform."),
                 say(:TESSA, "serious", "Then settle it clean against \\PN. No favors, no shortcuts."),
                 say(:ROMAN, "serious", "That's the only way I know how to win, Tessa.")] },
      { :if  => proc { |who, _n| who == :MILA && chose.(:ch8_reids_bridge, :cover, :let_cross) && !chose.(:ch10_mila_split, :stop_solis) },   # Reid's there to shout for you
        :say => [say(:MILA, "happy", "Look at row three, \\PN! Frostwick's crew snuck fourteen cowbells past the gate!"),
                 say(:REID, "shocked", "Fourteen?! Mina stayed up till two making that cardboard sign for Ferrow."),
                 say(:MILA, "happy", "Relax, Reid, I can see her waving it from here. Good luck out there, \\PN!"),
                 say(:REID, "happy", "Give her a real match, \\PN. Don't let those cowbells drown us out.")] },
      { :if  => proc { |who, _n| who == :HARLAN && chose.(:ch12_throne, :plate) },                                             # the arm's in a sling
        :say => [say(:HARLAN, "neutral", "Easy on the brass section. This arm's still arguing with the sling."),
                 ring.("Wait, Champion, the board never cleared you for a full match!"),
                 say(:HARLAN, "happy", "Then they can fine me after.")] },
      { :if  => proc { |_who, n| n == 2 && (Prismfall::FestivalWeb.draw[:foes].first(2) & [:MAREN, :DARO]).empty? },            # the front row, before the quarters
        :say => [say(:DARO, "angry", "You're really running a book in the front row with this place ready to crack?"),
                 say(:MAREN, "deadpan", "Dockers want action, Daro. Odds on \\PN just moved two points since round one."),
                 say(:DARO, "neutral", "Damn nonsense. ...Fine. Put twenty on the kid from Ferrow for me."),
                 say(:MAREN, "smug", "Already wrote your name down before you walked over.")] }
    ].freeze

    # ... says ...
    HEARD = {
      :turned_in => "you handed that survey straight to the Harbour Office", :deal => "you buried the Saltmere survey",
      :moths_them => "you let the moths out of those cages", :moths_proof => "you left the moths caged all night to trail a cart",
      :moths_told => "you went and woke Tamsin, because it was her wood", :hold_square => "you stayed in the square the night Lumen went dark",
      :rush_vault => "you ran for the vault the night Lumen went dark", :strike => "you backed the strike at Mirefen",
      :convoy => "you signed Mirefen's docks over to Zenith", :third_road => "you got Mirefen's filter towers going",
      :turn_in => "you turned your own friend in on the Ore-Bridge", :cover => "you covered for Reid on the Ore-Bridge",
      :let_cross => "you let Reid cross over to Ilana, codes and all", :vault => "you held Verdance's vault while the gates came down",
      :gates => "you held Verdance's gates and let the Plate go", :juno_call => "you let Juno call it, with Hollis right there",
      :astrid => "you stood with Astrid at the whale-ribs", :mediate => "you called in Anja instead of picking a side at the ribs",
      :hollis => "you stood with Hollis at the whale-ribs", :frostwick => "you rode for Frostwick and let a Plate go",
      :stop_solis => "you stayed for the Plate while Frostwick took the storm", :reid_back => "you gave Reid a second shot, and he held Frostwick",
      :kyogre_sea => "you had the sea wall opened for Kyogre", :kyogre_sleep => "you had Kyogre put back under the ice",
      :kyogre_stay => "you sat with Kyogre until it was ready to go", :air_all => "you had Mila read Reid's name to the whole country",
      :air_spare => "you had Mila stop her broadcast one page short", :air_mila => "you left it to Mila what went out on the air",
      :named_twice => "you gave Reid's name to Kaito, then to every radio", :hid_page => "you've covered for Reid twice now",
      :for_harlan => "you went for Harlan when the throne came down",
      :for_plate => "you went for the Plate when the throne came down", :for_zygarde => "you ran past Harlan to reach Zygarde",
      :roman_clean => "Roman turned Orin down because of you", :roman_gone => "Roman took Orin's chair after facing you",
      :held_line => "you held the sled line on the Glass Dunes", :ceasefire => "you got two armies to put their spears down",
      :vex_no => "you kept saying no to Vex", :storm_logs => "you found every one of Old Bram's logs", :poachers => "you broke up that poaching run on Mill Quay",
      :cliff_nest => "you drove a Kilowattrel off somebody else's nest", :sled_pack => "you dug Frostwick's lost Snom out of the snow",
      :banner => "you rode guard on the Bone-Carters' sleds", :moth_nests => "you walked Tamsin's broods home along the lanterns",
      :maren_scout => "you floored Maren's lookout in the salt tunnels", :octave_four => "you've followed the Travelling Choir across Velmora",
      :sigrun_won => "you put a mark on Sigrun's dragon", :stone_won => "you and Kaito flattened Magnus and Bastian in one go",
      :nyx_won => "you kept your feet when the lamps went out in Mirefen", :zygarde_won => "you stopped Zygarde on the bridge at Skyreach",
      :towns_first => "you always end up standing with whoever lives there", :plates_first => "it's the Plate with you, every single time",
      :creatures => "you go to the Pokémon first, every time", :asks_them => "you keep asking people what they'd like done",
      :by_the_book => "you go by the book, even when it costs you", :sold_twice => "you backed Saltmere's dockers, then sold out Mirefen's",
      :signed_twice => "you signed for two towns you don't even live in", :for_reid => "you'll lie for a friend and sign away a clinic",
      :man_down => "you run straight to whoever's on the floor", :stayed_put => "you stay with the crowd, every time", :dark_twice => "Lumen went dark twice with you in town",
      :which_way => "you picked the Plate over people twice in a row", :no_side => "you refuse to pick a side",
      :both_faces => "you backed Mirefen's dockers, then stood with Hollis", :two_masters => "you defied Hollis in Verdance, then backed him in snow",
      :second_chances => "you keep giving people another go", :stood_with => "half of Velmora turned out for you in Underveil",
      :let_them_go => "you're very good at letting people go", :good_neighbour => "you took every odd job down the coast without a bill"
    }.freeze

    module_function

    w = {}
    l = lambda { |who, *pairs| pairs.map { |e, t| say(who, e, t) } }
    add = lambda { |who, key, *pairs| (w[who] ||= {})[key] = l.call(who, *pairs) }

    #--- the Wardens -------------------------------------------------------------------------------------------------------------
    add.(:DORIAN, :hello, ["happy", "Darling! Proper footlights at last! Do you know how long I've waited for real rigging?"], ["smug", "Do try to faint downstage, would you? The front row paid extra."])
    add.(:DORIAN, :turned_in, ["neutral", "Handing that survey to the Harbour Office? Pure melodrama! Saltmere hasn't slept since."], ["smug", "I staged a farce about it. You're in act two, darling. Not as the hero."])
    add.(:DORIAN, :deal, ["deadpan", "A backstage deal with Hask on my own docks, and nobody sent me a script?"], ["smug", "I am gravely wounded. Take your mark, stage left!"])
    add.(:DORIAN, :nickit, ["happy", "You caught my pie thief! My entire chorus had been singing on stale crusts!"], ["smug", "They're all in the balcony, well fed, and ready to drown out the brass."])
    add.(:DORIAN, :salt_pans, ["happy", "You revived the salt pans! A matinee without salted nuts is tragic, darling. Silent."], ["smug", "Cue the overture! Let's give them crunch and spectacle!"])
    add.(:DORIAN, :octave_four, ["happy", "Crossing seven kingdoms just to hear the Travelling Choir sing? Divine taste, darling."], ["smug", "Now it's Pell Playhouse's turn, and I project much louder."])
    add.(:DORIAN, :good_neighbour, ["happy", "The sheep, the fox, the pans, the moths. You played every thankless walk-on part!"], ["neutral", "Step under the main spot, \\PN. You've earned top billing."])
    add.(:DORIAN, :beaten, ["happy", "Oh, a gorgeous exit! Go steal act two, darling. Don't waste my cue!"])
    add.(:DORIAN, :beaten_cold, ["neutral", "Hmph. The upstart wins act one. Sloppy pacing. I'd have cut two scenes."])
    add.(:DORIAN, :crowned, ["sad", "Curtain down... Well, don't freeze in the lime, darling! Take your bow!"])
    add.(:DORIAN, :crowned_cold, ["deadpan", "A standing ovation. Deserved, I suppose. Note in the review that I clapped slowly."])

    add.(:TAMSIN, :hello, ["panic", "Oh! It's you! Right, yes, of course it's you! Don't mind my shaking hands."], ["neutral", "I stop stammering once the shuttle moves. Um... watch your footing."])
    add.(:TAMSIN, :moths_them, ["happy", "That rude moth you freed still taps my window! Never once brought a thank-you leaf."], ["neutral", "So I'll say thank you myself. Right! Sorry in advance for the silk."])
    add.(:TAMSIN, :moths_proof, ["sad", "Those five still won't fly, \\PN. You left them caged till dawn to chase a cart."], ["angry", "I know it saved four woods! I'm still cross. Sorry. No, I'm not sorry."])
    add.(:TAMSIN, :moths_told, ["neutral", "The cages in Gossamer Wood. You didn't decide for me. You woke me up."], ["happy", "Nobody knocks for the weaver first. So I spun my finest weave for you!"])
    add.(:TAMSIN, :vault, ["sad", "They walked into Briarwick at dawn, took our Plate, and handed me a printed slip."], ["neutral", "Then you shielded Juno's. Thank you. I still mean to win, if that's all right!"])
    add.(:TAMSIN, :moth_nests, ["happy", "You led all three broods home by lantern! I named one after you. It bumps into walls."], ["blush", "Not because of you! Just... its antennae are crooked. Shuttle's up!"])
    add.(:TAMSIN, :wagon, ["panic", "That dye wagon at the ford? That was my stray warp-thread. I never owned up!"], ["happy", "Whew, finally confessed! My hands feel steady now. Loom's threaded!"])
    add.(:TAMSIN, :beaten, ["happy", "Oh! Clean cut! Well done! Sorry, I mean... really well done!"])
    add.(:TAMSIN, :beaten_cold, ["neutral", "You tangled my line fair and square. I'm still cross, though. That's separate."])
    add.(:TAMSIN, :crowned, ["crying", "I reached the FINAL! The actual FINAL! Oh, you won, sorry, congratulations!"])
    add.(:TAMSIN, :crowned_cold, ["sad", "I spun myself all the way to the final just being cross. Didn't know I had that in me."])

    add.(:MARISOL, :hello, ["happy", "Dry marble from wall to wall! Not a bucket of seawater in sight. We'll fix that."], ["smug", "Fill your lungs, dry-boots. High tide's rolling in."])
    add.(:MARISOL, :turned_in, ["angry", "Your neat little survey marched 'em right up my pier and tore our Plate from the quay."], ["serious", "No shouting over wet piers today. Just heavy surf."])
    add.(:MARISOL, :deal, ["happy", "Burying that Saltmere survey kept Crownhaven's spades off Ebbmouth's seawall."], ["smug", "Still doesn't buy you a dry landing, kid. Brace for spray!"])
    add.(:MARISOL, :kyogre_sea, ["happy", "Something longer than my pier slid past Ebbmouth. Whole town watched in nightshirts!"], ["smug", "Best high water in thirty years. Hope you swim as well as you open locks!"])
    add.(:MARISOL, :poachers, ["happy", "Broke a poaching run on Mill Quay and slipped off without even leaving your name."], ["smug", "Well, the Watch blabbed. Good to thank you proper before I dunk you!"])
    add.(:MARISOL, :storm_logs, ["neutral", "All four of Old Bram's storm-logs, ink still readable. My gran sailed under Bram."], ["smug", "Consider the salute paid. Now mind the undertow!"])
    add.(:MARISOL, :salt_pans, ["happy", "Getting those salt pans running again saved half my harbour's winter wages."], ["smug", "I'll pay the other half in cold brine right here!"])
    add.(:MARISOL, :cache, ["deadpan", "Funny how that Saltings strongbox popped open with a shiny Harbour Office key."], ["smug", "I won't preach, sailor. I'll just duck you under till the bubbles slow."])
    add.(:MARISOL, :cable, ["happy", "You got Mill Quay's lights back while I was upstairs by candlelight, swearing blue."], ["smug", "Alright, bright spark! Let's see how you handle a real squall!"])
    add.(:MARISOL, :sold_twice, ["angry", "Gave Saltmere's dockers your word, then signed Mirefen's pier away. Same damn hand."], ["serious", "Water's freezing today, kid. Dive in."])
    add.(:MARISOL, :beaten, ["happy", "Hah! Clean capsized! Ride the ebb right up to the trophy, kid!"])
    add.(:MARISOL, :beaten_cold, ["serious", "Fine. Tide pulls out, tide slams back in. Don't forget which way the coast tilts."])
    add.(:MARISOL, :crowned, ["happy", "Hear that breaker roar?! Wave to the harbour, kid! You earned every cheer!"])
    add.(:MARISOL, :crowned_cold, ["neutral", "Won it square. I'll tell Ebbmouth that much, right beside the rest of the log."])

    add.(:ROOK, :hello, ["happy", "Yo, chat, look who walked onto center grid! Chat says you're fried in three turns!"], ["smug", "Chat's wrong ninety percent of the time. Not today, though. Volts up!"])
    add.(:ROOK, :hold_square, ["neutral", "Night Lumen went black, everyone bolted for the vault. You stayed up top with my folks."], ["happy", "Never thanked you on stream, \\PN. So I'm running max amperage in your honor!"])
    add.(:ROOK, :rush_vault, ["neutral", "You and me in that dark vault, running on backup sparks. We nearly had 'em, didn't we?"], ["happy", "Rematch under full stadium rigs! Chat, pin the scoreboard!"])
    add.(:ROOK, :strike, ["serious", "My Lumen fuel barge came back from Mirefen empty. You were standing on that pier."], ["deadpan", "Stream's off. Lapel muted. Just you and me on the grid."])
    add.(:ROOK, :third_road, ["neutral", "You scrubbed Mirefen's runoff clean. Shame that sludge was fueling my avenue lamps."], ["deadpan", "Feed's cut. I might've said yes if anybody'd called Lumen first."])
    add.(:ROOK, :dark_twice, ["angry", "Lost the vault lights with me, then sent my Mirefen barge home dry. Twice, \\PN."], ["serious", "Muted the mic. Got tired of telling chat it was just bad weather."])
    add.(:ROOK, :convoy, ["happy", "That Mirefen barge you waved through lit an entire avenue! Whole block's hosting tea."], ["smug", "They stitched me a banner that just says STREET. Chat's crying! Juice up!"])
    add.(:ROOK, :air_all, ["serious", "Someone painted a word on Mina's door after that broadcast. I scrubbed till two AM."], ["deadpan", "Feed's off. I know you didn't paint it. Still not feeling friendly."])
    add.(:ROOK, :air_spare, ["neutral", "I know what's on Mila's skipped page. Whole city asks daily, and I lie to their faces."], ["deadpan", "Stream's dead. I hate lying to Lumen. Take a voltage check."])
    add.(:ROOK, :air_mila, ["happy", "After Mila's line about the seat, folks left socks and a hot pie on Mina's step!"], ["smug", "Brought my scrub-bucket for nothing! I'm hyped! Sorry, chat's watching!"])
    add.(:ROOK, :vex_lumen, ["sad", "Somebody slipped back into our vault and cleaned out Lowlight clinic's coat fund."], ["serious", "Stream's off. Winner's payout buys forty winter coats. Nothing personal."])
    add.(:ROOK, :moths_proof, ["happy", "One night's wait got Tessa's map to four more woods! Every cage open! Chat bawled!"], ["smug", "I didn't cry! Static got in my eyes! Plug in, \\PN!"])
    add.(:ROOK, :arcade, ["happy", "One of those three arcade Rotom still asks after you. Copies your strut down the counter!"], ["smug", "Copies your wipeout face too. Watch the replay live!"])
    add.(:ROOK, :cable, ["happy", "You fixed Ebbmouth's harbour breaker by smacking it. I teach a safety class against that!"], ["smug", "You're slide four in my wiring deck! Time for the lab practical!"])
    add.(:ROOK, :stayed_put, ["happy", "Lumen's square, then Frostwick's storm. Wherever a crowd's freezing, you plant your boots."], ["smug", "Who's guarding you today? Nobody! Chat, clip the opener!"])
    add.(:ROOK, :beaten, ["happy", "CHAT! Mods, nuke that clip! ...Hah, clean circuit, \\PN. Go win the whole thing!"])
    add.(:ROOK, :beaten_cold, ["neutral", "Yeah. Fair shock. I'm gonna go sit under a working streetlamp for a while."])
    add.(:ROOK, :crowned, ["happy", "Lumen's favorite rookie! I'm putting your face on every screen down Arc-Lamp Mile!"])
    add.(:ROOK, :crowned_cold, ["serious", "Wear the crown. Next winter, come walk Lowlight after sunset. Bring a torch."])

    add.(:SAHAR, :hello, ["neutral", "I rarely leave a trench, yet last week I brushed off a mural showing this exact match."], ["smug", "The plaster flaked off the winner's half. Irritating habit of old walls."])
    add.(:SAHAR, :mediate, ["neutral", "Two shield walls at a border, and you summoned an arbiter. I've excavated six who tried."], ["happy", "You're the first sample still vertical. Freeze right there for my field sketch."])
    add.(:SAHAR, :banner, ["happy", "The Bone-Carters gifted you their banner! Three centuries of dig notes say they never do."], ["neutral", "Step into the glare. I want provenance on what impressed them."])
    add.(:SAHAR, :met_sahar, ["happy", "Caught me copying that Ebbmouth mill-stone and kept mum. You made my acknowledgements."], ["smug", "It's a two-line page, mind. Let's earn you a footnote."])
    add.(:SAHAR, :juno_call, ["neutral", "Asked a first-day Warden what she wanted done with her own Plate. I logged the exact date."], ["smug", "Fresh ink in the nib. Let's record today's layer."])
    add.(:SAHAR, :wagon, ["happy", "That indigo you hauled out of the ford was for my mural restorations. Arrived bone-dry!"], ["neutral", "Nothing arrives dry in Elowen. Brush down, trowel away."])
    add.(:SAHAR, :towns_first, ["neutral", "The docks, Verdance, the whale-ribs. Every stratum shows you standing with the locals."], ["smug", "Someone ought to catalog that habit. I'll inspect the specimen live."])
    add.(:SAHAR, :asks_them, ["neutral", "Tamsin's moths, then Juno's Plate. You stopped and asked the people who lived there."], ["happy", "I've unearthed nine kings, \\PN. Not a single skull ever asked first."])
    add.(:SAHAR, :beaten, ["happy", "Marvelous! I'm dating this stratum in red ink. Onward!"])
    add.(:SAHAR, :beaten_cold, ["neutral", "Noted. An honest dig leaves every shard in the report, even the ugly ones."])
    add.(:SAHAR, :crowned, ["happy", "Three centuries from now, some scholar will brush sand off your name. I spelled it right."])
    add.(:SAHAR, :crowned_cold, ["neutral", "You'll end up carved on a wall. I'll make sure the rubbing shows every crack."])

    add.(:CORVIN, :hello, ["deadpan", "For the chart: this counts as my annual holiday. Standing under roaring stadium lamps."], ["neutral", "Try not to sprain anything. I left my splints in Mirefen."])
    add.(:CORVIN, :third_road, ["neutral", "Two factions yelling on my clinic steps, and you quietly cleared the fen's water."], ["happy", "Saved me forty wheezing charts. Roll up your sleeve, \\PN."])
    add.(:CORVIN, :strike, ["deadpan", "You shut Mirefen's docks. I agreed with every word, then ran out of gauze by Thursday."], ["neutral", "One can endorse a principle and still prescribe a bruise."])
    add.(:CORVIN, :convoy, ["deadpan", "Signed our docks over. Clean water by noon, Plate crated by dusk. Clinical efficiency."], ["serious", "Still makes me scrub my hands twice. Steady now, this dose bites."])
    add.(:CORVIN, :vex_mirefen, ["sad", "Four crates vanished out my back door. Halved doses for a month; I count shelves nightly."], ["neutral", "Tournament coin restocks four wards before frost. Beats selling my skiff."])
    add.(:CORVIN, :vex_lumen, ["sad", "A nurse walked down from Lumen. Someone stripped her clinic's winter fund. Forty coats."], ["neutral", "Checked my cupboards. Zero coats. So I'm billing the Festival pot."])
    add.(:CORVIN, :filters, ["happy", "Those filters you cleared gave me a whole week with zero coughing in the Quiet Ward."], ["smug", "Didn't know what to do with free hands, so I trained. Deep breath."])
    add.(:CORVIN, :for_reid, ["neutral", "You'll lie on a bridge for a friend, yet sign Mirefen's clinic away before lunch."], ["deadpan", "Sit still. This particular tonic stings."])
    add.(:CORVIN, :beaten, ["deadpan", "Pulse steady. You'll live, and so will I. Drink water between rounds."])
    add.(:CORVIN, :beaten_cold, ["deadpan", "Hm. Still don't feel cured. Colleagues keep insisting losing helps."])
    add.(:CORVIN, :crowned, ["happy", "Well fought. Now sit down before your knees lock. Doctor's orders."])
    add.(:CORVIN, :crowned_cold, ["neutral", "If you ever catch a marsh cough, my door stays open. Know how much that irritates me."])

    add.(:BRANN, :hello, ["neutral", "Hmph. Too bright. No hearth-smoke."], ["happy", "Step to the anvil. Let's hear how you ring."])
    add.(:BRANN, :reid_back, ["neutral", "Boy cracked on a bridge. You put him back in the fire instead of the scrap bin. He held."], ["happy", "Rare to meet another smith."])
    add.(:BRANN, :ceasefire, ["neutral", "Walked between two armies empty-handed. Only did it because your banner stood straight."], ["happy", "Now face me with iron in my tongs."])
    add.(:BRANN, :vex_cinder, ["sad", "South-gate lodgings burned the one night nobody walked that road. Six roofs gone."], ["neutral", "Timber and iron tile take coin. That trophy pays the roofer."])
    add.(:BRANN, :man_down, ["neutral", "Reid on the bridge. Harlan under the arch. Someone drops, you haul 'em out of the ash."], ["happy", "I respect good tongs. Show me your grip."])
    add.(:BRANN, :second_chances, ["happy", "One cracked boy, two raw armies, and you didn't scrap a single piece."], ["neutral", "My turn on the block. Don't pull blows for grey hair."])
    add.(:BRANN, :stood_with, ["neutral", "Night in Underveil, I called everyone. Dockers, bakers, a gran. They came for you."], ["happy", "I'm poor at speeches. So I brought my hammer."])
    add.(:BRANN, :beaten, ["happy", "Hah! Clean grain. Rings true. Move on."])
    add.(:BRANN, :beaten_cold, ["neutral", "Hmph. Hard steel. Never claimed it wasn't hard steel."])
    add.(:BRANN, :crowned, ["happy", "Tempered right through! Called it back in Cindervault. Somebody mark my words."])
    add.(:BRANN, :crowned_cold, ["serious", "Crown's yours. Drop by the foundry when you've thought hard. Door's ajar. Not wide."])

    add.(:KAITO, :hello, ["happy", "No pit! No ropes! No ceiling beams! Too fancy for my boots."], ["neutral", "A fist is a promise, \\PN. Touch gloves and keep yours!"])
    add.(:KAITO, :turn_in, ["neutral", "Called my lanterns on that bridge. Your own pal, and you spoke straight anyway."], ["happy", "I'd have choked on it. Square your stance! I gotta test that grit!"])
    add.(:KAITO, :let_cross, ["angry", "Three generations, nobody cracked Ironreach's shaft. You watched our codes walk off."], ["serious", "Enough talk. Put your guard up!"])
    add.(:KAITO, :for_harlan, ["neutral", "Roof caving, Plate on the stone, and you dove for Harlan. I've bled beside that man."], ["happy", "Came to shake your hand! Real hard! For about ten straight minutes!"])
    add.(:KAITO, :by_the_book, ["neutral", "Saltmere's survey, then the Ore-Bridge. You fight clean by the ledger even when it hurts."], ["happy", "No rulebook on this floor! Sound the bell!"])
    add.(:KAITO, :man_down, ["neutral", "First Reid, then Harlan. Someone hits the canvas, you're right there hauling 'em up."], ["happy", "That's every lesson in my pit! Let's see who drags you off the mat!"])
    add.(:KAITO, :stone_won, ["happy", "You and me dropping those two stubborn rock-heads! Best brawl of my whole year!"], ["smug", "Been itching to find out which of us actually carried that ring!"])
    add.(:KAITO, :stone_lost, ["neutral", "We folded like wet timber against Magnus and Bastian. Hear about it every Friday."], ["happy", "I need one clean win to shut 'em up! Sorry, kid, guard high!"])
    add.(:KAITO, :beaten, ["happy", "HA! Can't feel either knuckle! Take that swing all the way to the crown!"])
    add.(:KAITO, :beaten_cold, ["serious", "Clean chin-check. I'll respect your footwork. Nothing past the bell."])
    add.(:KAITO, :crowned, ["happy", "NOW THAT'S A PROMISE KEPT! Somebody hoist 'em up! My shoulders are cooked!"])
    add.(:KAITO, :crowned_cold, ["serious", "Champion, huh? Come down to Ironreach's pit soon. My miners have questions."])

    add.(:ANJA, :hello, ["deadpan", "Far too warm in Crownhaven. Everyone beams about it like a triumph."], ["neutral", "Mark your footing. I prefer brief matches."])
    add.(:ANJA, :astrid, ["neutral", "Astrid boasts you backed her at the whale-ribs. I wanted one head there not picking teams."], ["deadpan", "Too late now. Stand on your mark."])
    add.(:ANJA, :mediate, ["neutral", "You sent for me at the ribs. Folk never ask for Rimeholt. They shout until I arrive."], ["happy", "Left me in a rare good mood. Still freezing your boots to the floor."])
    add.(:ANJA, :hollis, ["neutral", "Backed Hollis at the ribs. Very polite man when he locks a winter road on my town."], ["deadpan", "I never shout. Ask anyone. I tally the cost, then I answer."])
    add.(:ANJA, :frostwick, ["neutral", "I'd already logged Frostwick as lost in my winter book. Then you rode up the pass."], ["happy", "Had to scratch out three lines. Finest ink I ever wasted."])
    add.(:ANJA, :kyogre_sea, ["sad", "That sea wall predated Rimeholt. You asked, I opened it. Now my town has no harbour."], ["deadpan", "The children waved at the wake. I've tallied it: I'm still furious."])
    add.(:ANJA, :kyogre_sleep, ["neutral", "You had me seal the ice back over. That night I stood on the shelf and felt it roll."], ["serious", "I'd lock it again. Figured I'd tell the one soul who understands."])
    add.(:ANJA, :kyogre_stay, ["deadpan", "You sat till it drifted off. Now it returns every dusk and zero boats dare launch."], ["neutral", "We eat fish, \\PN. Charming vigil. Stand your ground."])
    add.(:ANJA, :anja_won, ["smug", "Duneholt. Zero shade, zero frost, and you caught me thawing to the ankles."], ["neutral", "Brought my own winter this time."])
    add.(:ANJA, :anja_lost, ["smug", "Duneholt's heat reduced my ice to half a puddle, and you still slipped."], ["neutral", "Meet the solid half."])
    add.(:ANJA, :beaten, ["neutral", "Cleanly tallied. Move along before you thaw the rest of my corner."])
    add.(:ANJA, :beaten_cold, ["deadpan", "One loss entered in the ledger. Far from the steepest cost I've logged."])
    add.(:ANJA, :crowned, ["happy", "Ink's dry. One Champion. Nice to record a sum I only have to count once."])
    add.(:ANJA, :crowned_cold, ["serious", "Champion. Thirty-nine Rimeholt roofs await your math. Don't lose the ledger."])

    add.(:ODESSA, :hello, ["happy", "Awfully low ceiling in this bowl! No sweat, we'll punch right through the glass."], ["smug", "Check your harness, \\PN! Crosswind's picking up!"])
    add.(:ODESSA, :strike, ["neutral", "Lumen's beacons stayed black for weeks after your strike. I land clippers there at night."], ["smug", "Kids aboard and zero runway flares. Got real sharp hitting targets blind!"])
    add.(:ODESSA, :third_road, ["neutral", "Clean water in Mirefen, zero fuel for Lumen's lamps. Put two full clippers down by torch."], ["smug", "Lovely marsh, I hear. Strap in for turbulence!"])
    add.(:ODESSA, :roman_gone, ["sad", "Roman cleared three piers for me before dawn. Then he sized you up and backed Orin."], ["neutral", "I'd grown fond of that stiff neck. Clear the deck."])
    add.(:ODESSA, :vex_skyreach, ["sad", "Someone sold one of my courier's names. Six weeks missing while her kid waited in Lucent."], ["neutral", "She's home safe now. Trophy pot covers her back-pay and a long leave."])
    add.(:ODESSA, :cliff_nest, ["happy", "Gullcry's ledge still has healthy chicks because you ran that bird off. I count 'em weekly!"], ["smug", "Every chick's got smoother manners than this tailwind!"])
    add.(:ODESSA, :zygarde_won, ["happy", "Stopped Zygarde cold on my bridge! Left a chunk out of the rail. I bolted a plaque on it!"], ["smug", "Let's test those boots in a real Skyreach crosswind!"])
    add.(:ODESSA, :met_odessa, ["happy", "Hey! The face for letters from Ebbmouth's quay! Told you the wind was swinging north!"], ["smug", "Special delivery today: signed, sealed, Gale Post express!"])
    add.(:ODESSA, :beaten, ["happy", "Whoo! Hard flare, zero bounce! Now that's how you stick a landing!"])
    add.(:ODESSA, :beaten_cold, ["neutral", "Rough touchdown. Had gentler drops from folk I liked slightly less."])
    add.(:ODESSA, :crowned, ["happy", "I'm flying the news coast to coast myself! Every gantry'll cheer by supper!"])
    add.(:ODESSA, :crowned_cold, ["neutral", "I'll carry the dispatch fast, Champion. Won't sugarcoat a single line of it."])

    add.(:ILSA, :hello, ["neutral", "I reviewed every dossier written on you in one afternoon. They consistently botch your hair."], ["smug", "An Athenaeum scholar always verifies the primary source."])
    add.(:ILSA, :for_harlan, ["neutral", "You chose Harlan while my Plate fed Orin's furnace. I admitted I'd make that same error."], ["angry", "Yet I remain incandescently furious. Fascinating data. Defend your thesis."])
    add.(:ILSA, :for_plate, ["neutral", "You returned my Mind Plate. I have not set it aside once since, not even to sleep."], ["sad", "I am laying it down for this hour. I would only trust this room with you."])
    add.(:ILSA, :for_zygarde, ["neutral", "Bypassed both Champion and Plate for Zygarde. I climbed up to scold you and found it napping."], ["smug", "Ruined my lecture entirely. I saved the sharper paragraphs for today."])
    add.(:ILSA, :frostwick, ["neutral", "Surrendered a Plate to spare one mountain town. I drafted a blistering letter and burned it."], ["smug", "An oral examination is far more efficient."])
    add.(:ILSA, :stop_solis, ["neutral", "One hour on the clock, and you gave it to the Plate under Lake Rime over the town above."], ["sad", "The equation balances. I've rechecked it ten times, praying for an error."])
    add.(:ILSA, :rush_vault, ["neutral", "Lumen's lamps died and you sprinted straight for the Plate vault. Precise triage."], ["smug", "Do not mistake a citation for praise. Proceed."])
    add.(:ILSA, :vex_skyreach, ["sad", "The girl who lights Lucent's bridge waited six weeks after someone sold her mother's name."], ["neutral", "Festival prize funds her Athenaeum stipend. Consider this my grant hearing."])
    add.(:ILSA, :met_ilsa, ["happy", "Ah. The remarkably quiet mind from Lumen's concourse. Like a shut study door."], ["smug", "You are no longer quiet, \\PN. I heard your footsteps from the tunnel."])
    add.(:ILSA, :plates_first, ["neutral", "Lumen, Verdance, the lake. People on one pan, Plate on the other. You balanced the stone."], ["serious", "I kept the exact same ledger at your age. I still wonder if we failed."])
    add.(:ILSA, :beaten, ["neutral", "Logged in permanent ink. Well argued."])
    add.(:ILSA, :beaten_cold, ["serious", "Superior execution. Do note that victory and correctness remain separate columns."])
    add.(:ILSA, :crowned, ["happy", "Next autumn's syllabus needs a new essay prompt. You just wrote it."])
    add.(:ILSA, :crowned_cold, ["serious", "Champion. I shall archive every detail accurately. You may find the margin notes harsh."])

    add.(:BASTIAN, :hello, ["happy", "Fine weather for a rumble! I suppose. Is there weather? Haven't come topside in months."], ["neutral", "Step to my right side, young 'un. Left ear's still down in Seam Four!"])
    add.(:BASTIAN, :vault, ["neutral", "Planted your heels against Verdance's vault door and refused to budge. Good bedrock sense."], ["happy", "Now let's test whose pit-props crack first!"])
    add.(:BASTIAN, :kyogre_sleep, ["neutral", "Tucked that sea god back under its shelf. Proper mining law: never leave a seam gaping."], ["happy", "Eh? Speak louder to my good ear! Did the bell ring yet?"])
    add.(:BASTIAN, :asks_them, ["happy", "Heard you stop and ask folks what they want. Tamsin, young Juno. I ask too!"], ["neutral", "Mind, I rarely hear the reply. So holler if the granite pinches!"])
    add.(:BASTIAN, :stone_won, ["happy", "You and Kaito rattled our old bones good in Ironreach! Magnus still pouts over the scratch."], ["smug", "Best laugh I've had in ten years. Still owe you one back, though!"])
    add.(:BASTIAN, :stone_lost, ["happy", "Magnus calls our Ironreach win a miracle of alloy. Hah! Let him keep his charts."], ["smug", "It was pure bedrock, young 'un. Always bet on bedrock!"])
    add.(:BASTIAN, :met_bastian, ["happy", "Briarwick! Asked me what those old tree roots hugged underground, and I left you guessing."], ["smug", "Crack my line today and I'll tell you what's sleeping down there!"])
    add.(:BASTIAN, :plates_first, ["neutral", "Lumen, Verdance, Lake Rime. Folk say you brace the stone first every time."], ["sad", "My late wife used to tease me the same way. Weren't always teasing, either."])
    add.(:BASTIAN, :beaten, ["happy", "Timber! Down goes the old quarry! Give me a haul up in a minute, no rush."])
    add.(:BASTIAN, :beaten_cold, ["neutral", "Well, that's my seam cracked. Still wish someone kinder took the win. Go on."])
    add.(:BASTIAN, :crowned, ["happy", "Hah! Wait till Cragholm hears! Won't get a quiet shift in the shafts all winter!"])
    add.(:BASTIAN, :crowned_cold, ["neutral", "Crown's heavy granite, young 'un. Now you gotta wear it straight. Lend an old man a hand."])

    add.(:YSOLDE, :hello, ["neutral", "I lit a tallow candle for every challenger at dawn. Not an omen. I simply like the hush."], ["neutral", "Step softly across the threshold, \\PN."])
    add.(:YSOLDE, :kyogre_stay, ["happy", "A frightened god, and you merely sat beside it until it breathed easy. No rush, no noise."], ["neutral", "Hardly anyone bears stillness well. Show me those steady hands."])
    add.(:YSOLDE, :let_cross, ["neutral", "You watched your friend cross that bridge and never shouted after him. Folk call that cold."], ["sad", "I sit beside parting souls every dusk. Letting go takes iron. Step near."])
    add.(:YSOLDE, :stop_solis, ["sad", "You stayed quiet beneath the ice while Frostwick weathered the storm. Mila told me."], ["neutral", "I wondered what hush you were listening to. Steady your lantern."])
    add.(:YSOLDE, :vex_mirefen, ["sad", "Someone stripped Corvin's dispensary. He sent his frailest to my nave. Floor-mats for a month."], ["neutral", "They need proper cots and clean wool. I dislike begging, so I am earning them."])
    add.(:YSOLDE, :asks_them, ["neutral", "You asked Tamsin, then Juno, and waited in silence for their answers. Waiting is the art."], ["neutral", "Take a slow breath. Whenever your wick is lit."])
    add.(:YSOLDE, :let_them_go, ["sad", "First a friend on a bridge, then a snowbound town. You release things so cleanly."], ["neutral", "Who taught you to part so young? Show me what you still keep."])
    add.(:YSOLDE, :second_chances, ["happy", "A returning boy, two armies lowering spears. In my quiet ward, few things come back."], ["neutral", "Show me open palms... yes. Warm enough. Step into the circle."])
    add.(:YSOLDE, :met_ysolde, ["happy", "You passed my little candle in Saltmere and walked round the draft. Most hurry it out."], ["neutral", "I lit that same stub for you at daybreak. Do not read omens into wax."])
    add.(:YSOLDE, :beaten, ["neutral", "Hush now. That scarcely stung at all. Go on, the crowd calls your name."])
    add.(:YSOLDE, :beaten_cold, ["sad", "I hoped losing might set this ache down. It stayed. I will carry it home."])
    add.(:YSOLDE, :crowned, ["happy", "I shall keep your wick burning in Gravenmoor, if you allow it. Stay bright a long while."])
    add.(:YSOLDE, :crowned_cold, ["sad", "Every cheer fades by midnight. When the room grows still, you will remember. I always do."])

    add.(:MAGNUS, :hello, ["deadpan", "We are eleven seconds behind posted schedule. Not a single second belongs to Cogsworth."], ["smug", "Clock starts now. Let us recover the margin."])
    add.(:MAGNUS, :roman_clean, ["neutral", "Roman refused an airtight Directorate seat because you bested him. I audited the numbers."], ["smug", "Irrational yield. Commencing direct inspection of the anomaly."])
    add.(:MAGNUS, :roman_gone, ["angry", "Punched through my foundry floor before forty apprentices. I took calipers to that dent."], ["deadpan", "Unflattering blueprint. Time for a structural rebuttal."])
    add.(:MAGNUS, :for_plate, ["neutral", "Ceiling failing, three voices panicking, and you secured the one component unable to move."], ["smug", "Critics call that ruthless. Strade Works calls it calibration."])
    add.(:MAGNUS, :stone_won, ["angry", "Four minutes, nine seconds. That is how fast you and that brawler shamed me before Bastian."], ["smug", "Every weak relay has been replaced. Run the stress test."])
    add.(:MAGNUS, :stone_lost, ["smug", "You couldn't scratch my prototype rigs in Ironreach. Those still had three design flaws."], ["deadpan", "Inspect the finished production line."])
    add.(:MAGNUS, :met_magnus, ["neutral", "Spire District. Caught you counting my lamppost rivets. What figure did you reach?"], ["smug", "Off by fourteen. Step onto the mark."])
    add.(:MAGNUS, :beaten, ["deadpan", "Hmph. Within acceptable tolerance. Yours, regrettably, not mine."])
    add.(:MAGNUS, :beaten_cold, ["angry", "Defeated again in public! Enter into the minutes that this arena floor slopes two degrees!"])
    add.(:MAGNUS, :crowned, ["neutral", "...I require complete specifications. Every angle, every timing. How did you hit that spec?"])
    add.(:MAGNUS, :crowned_cold, ["deadpan", "Bested before the whole continent. At least zero witnesses remain to be informed later."])

    add.(:NYX, :hello, ["smug", "Raw noon daylight. Dreadful stuff. Does topside really live in this glare?"], ["neutral", "Everything carries a tab, love. Tonight's balance is me."])
    add.(:NYX, :cover, ["smug", "Looked a sharp-eyed friend dead in the face and spun pure velvet to save your pal."], ["neutral", "I'd have offered you a cut in Underveil. Let's price your nerve."])
    add.(:NYX, :convoy, ["neutral", "You signed Mirefen's pier away from high and dry, sweetheart. Debris always drops downward."], ["smug", "Mind the falling glass, love."])
    add.(:NYX, :roman_clean, ["smug", "Orin dangled a crown, and Roman said he'd rather win it off you. Ruinous for my bookmakers."], ["neutral", "Let's inspect the merchandise he's betting on."])
    add.(:NYX, :vex_no, ["smug", "Vex paces his cell moaning that you kept turning down free gold. Bruised his whole ego."], ["neutral", "Mine too, love. Name whatever currency actually buys you."])
    add.(:NYX, :cache, ["smug", "Eyed that Saltings wreckers' chest for six years. You walked up and used the actual key."], ["neutral", "The key, sweetheart! Never once crossed my crooked mind."])
    add.(:NYX, :nyx_won, ["smug", "Killed every oil-lamp in Mirefen and you still read my footwork. I've dined out on it."], ["neutral", "Keep the stadium floodlights up. I want a look at your tells."])
    add.(:NYX, :nyx_lost, ["neutral", "Mirefen's dark lane. Kept staring up at dead lanterns while the floor slid under you, love."], ["smug", "Four hundred lamps overhead today. Won't save your pocket."])
    add.(:NYX, :by_the_book, ["deadpan", "Twice you held a juicy secret, sweetheart, and twice you trotted straight to a badge."], ["serious", "Underveil keeps one iron rule. You broke it twice. Settle up."])
    add.(:NYX, :both_faces, ["smug", "Maren's picket line one week, Hollis's banner the next. Two clean faces, and I adore both."], ["neutral", "Which mask stepped under the lights today?"])
    add.(:NYX, :light_fingers, ["smug", "Missing clinic vials. A vanished courier's name. Funny what evaporates whenever you pass."], ["neutral", "My lips stay sealed, love. Win or lose, you'll wonder who knows."])
    add.(:NYX, :beaten, ["smug", "Mm. Worth every coin on the ledger. Slip past before I raise my rate."])
    add.(:NYX, :beaten_cold, ["neutral", "I never forgive a bad debt, love, yet I always pay out. Off you go."])
    add.(:NYX, :crowned, ["happy", "Underveil will be insufferable! Runner-up of Velmora! Nadir never places at all!"])
    add.(:NYX, :crowned_cold, ["smug", "Enjoy the shiny crown, sweetheart. Makes you terribly easy to spot from the shadows."])

    add.(:CELESTINE, :hello, ["happy", "Little walker, you grew so tall. Neither kind nor unkind, only true."], ["neutral", "I cannot lie, so hear my oath now: I intend to beat you."])
    add.(:CELESTINE, :moths_them, ["happy", "Moths you freed in Gossamer Wood fluttered all the way to my boughs. Tiny wings, long wind."], ["neutral", "I promised them I would greet you properly. Turn the page."])
    add.(:CELESTINE, :gates, ["happy", "You shielded Verdance's gates and let the Plate slip free. My whole wood still whispers."], ["neutral", "Show me the next verse of that choice, little walker."])
    add.(:CELESTINE, :juno_call, ["happy", "You asked a brand-new Warden her wish, and the whole forest rose to answer her call."], ["neutral", "I tell that fable nightly. Let us see if you match my telling."])
    add.(:CELESTINE, :frostwick, ["happy", "You rode into mountain sleet so a grandmother's stove stayed warm. Zero rhymes needed."], ["neutral", "Now let us weave a brighter stanza together."])
    add.(:CELESTINE, :vex_verdance, ["sad", "A Verdance boy who tended ferns was sent away over a ledger. He writes to me of snow."], ["neutral", "I swore I'd win his fare home. Since I cannot lie, I must triumph."])
    add.(:CELESTINE, :fair_won, ["happy", "You played the dragon and won! Now every child in Gloaming refuses to play the hero."], ["smug", "I came to show the young ones how a fairy tale ends."])
    add.(:CELESTINE, :fair_lost, ["happy", "The little ones bested the dragon! When they ask if you held back, I can only smile."], ["neutral", "My tongue forbids lies, little walker. Show me your real flame."])
    add.(:CELESTINE, :octave_all, ["happy", "All eight of the Travelling Choir sang for you! All eight! I trained two of those voices."], ["neutral", "Now hear the Cloister's own chime."])
    add.(:CELESTINE, :creatures, ["happy", "Moths, a sea god, poor Zygarde. Always turning first toward the ones who cannot plead."], ["neutral", "I tried shaping it into fable, yet truth outran my rhymes."])
    add.(:CELESTINE, :beaten, ["happy", "Splendidly danced, little walker! I mean it wholly. I have no choice."])
    add.(:CELESTINE, :beaten_cold, ["neutral", "You fought cleanly. That is true, so I speak it. Another truth waits for quieter air."])
    add.(:CELESTINE, :crowned, ["crying", "I am overjoyed for you! Truth rings clear as silver bells. Truly overjoyed!"])
    add.(:CELESTINE, :crowned_cold, ["sad", "I tried saying I am happy for you. My throat locked. Forgive me. You earned the crown."])

    add.(:SIGRUN, :hello, ["smug", "Good! Stone that won't blister under wyrmfire. Been hunting a floor like this."], ["neutral", "Answer the wing before my young ones start roaring!"])
    add.(:SIGRUN, :held_line, ["neutral", "Dug in beside me on the Glass Dunes berm, two armies charging, and never glanced back."], ["happy", "Flown with riders twenty years who'd flinch. Now test my ridge!"])
    add.(:SIGRUN, :ceasefire, ["happy", "My father lowered his war-banner on that glass for you. Claims his arms just got tired."], ["smug", "Row four! Still faking a sore shoulder! Step up and see if I fold!"])
    add.(:SIGRUN, :for_zygarde, ["happy", "Sprinted straight past Velmora's Champion to haul up his dragon! Harlan laughed telling me."], ["smug", "I'd have done the same. Half the realm would lie about it."])
    add.(:SIGRUN, :mediate, ["neutral", "Two full shield walls at the whale-ribs, and you whistled for a referee."], ["smug", "No clerk steps between us here. Only wyrmfire and spine."])
    add.(:SIGRUN, :cliff_nest, ["happy", "Chased that Kilowattrel off a clutch of eggs. My dragon planned to eat it. Sulked all week!"], ["smug", "She's over her ruined lunch. Mostly. Guard your heels!"])
    add.(:SIGRUN, :sigrun_won, ["smug", "Gullcry cliffs. Barely two badges, and you drew blood on my dragon. Nobody scars my wing."], ["happy", "She asked for you by growl. Answer her roar!"])
    add.(:SIGRUN, :sigrun_lost, ["neutral", "Gullcry. Zero odds, rookies shaking, and you marched straight into her shadow anyway."], ["smug", "I boasted about your spine at Wyrmrest. Prove I didn't lie!"])
    add.(:SIGRUN, :no_side, ["angry", "Mirefen, then Rimeholt. Both times you planted yourself in the middle and talked."], ["serious", "I've buried plenty of polite fence-sitters. Pick a side and strike!"])
    add.(:SIGRUN, :beaten, ["happy", "HA! Knocked clean off the thermal! Climb higher, rider! Take the whole sky!"])
    add.(:SIGRUN, :beaten_cold, ["neutral", "Hmph. So you do know how to strike when cornered. Try picking a target sooner."])
    add.(:SIGRUN, :crowned, ["happy", "Look up! Ordered my wing to fly over! Meant it for myself, yet I don't even care!"])
    add.(:SIGRUN, :crowned_cold, ["serious", "You beat me straight. Wyrmrest law says I follow your banner. Doesn't say I smile."])

    #--- the road ----------------------------------------------------------------------------------------------------------------
    add.(:MAREN, :hello, ["deadpan", "Not an arena girl. Dockers drew hooks for who gets you, and I pulled the short iron."], ["smug", "Won't go soft, though. Forty tickets riding on this."])
    add.(:MAREN, :convoy, ["serious", "Signed my lifts over to Zenith. My crews haul twice the tonnage for half the coin now."], ["smug", "Forty dockers pooled ferry fare to send me up. Hate going home empty-handed."])
    add.(:MAREN, :strike, ["happy", "Held that lift with us for zero payout. Bought yourself a chill and a Zenith grudge."], ["smug", "Means I owe you one, kid. I'll pay the tab after."])
    add.(:MAREN, :third_road, ["neutral", "Cleaned my water and left nobody holding the deed. Still don't know who to bribe."], ["smug", "Respect the craft. Ruined my ledger. Show me the odds."])
    add.(:MAREN, :turned_in, ["neutral", "There's a Saltmere pier where nobody says your name out loud. I offered to say it here."], ["smug", "Loud enough for the cheap seats. Step up."])
    add.(:MAREN, :deal, ["happy", "Buried that survey before the ink dried. Word hit Nadir before your boots stopped dripping."], ["smug", "My crews bet heavy on you. Didn't tell 'em who drew you."])
    add.(:MAREN, :sold_twice, ["angry", "Shook hands in Saltmere, then sold Mirefen's lifts. I staked my damn name on your word."], ["serious", "Keep the prize coin. This round's strictly for my pride."])
    add.(:MAREN, :both_faces, ["angry", "Stood on our lift one month, then backed Hollis in the snow. Made me explain you to Nadir."], ["serious", "Explain this one yourself, badge-clipper."])
    add.(:MAREN, :by_the_book, ["serious", "First the survey, then your own friend. Clean coat asks a question, you hand over receipts."], ["deadpan", "We've got a Nadir word for that. Rather show you."])
    add.(:MAREN, :maren_scout, ["neutral", "Put Corvo flat on his back in the salt tunnels on two badges. He swears there were nine of you."], ["smug", "I count one. Let's check his math."])
    add.(:MAREN, :towns_first, ["happy", "Our lifts, Verdance's stalls, Astrid's ribs. You keep siding with the broke side of the ledger."], ["smug", "Been living there my whole life. Scoot over."])
    add.(:MAREN, :beaten, ["neutral", "Hah. Forty tickets bought me a cracked knuckle. You hit honest, though. I'll tell the docks."])
    add.(:MAREN, :beaten_cold, ["serious", "Sure, you can take a ring. Never doubted that. It's the morning after that worries Nadir."])
    add.(:MAREN, :crowned, ["happy", "The final! Me! Nadir'll drink on this till thaw. Go on, Champion, first round's on the docks."])
    add.(:MAREN, :crowned_cold, ["serious", "Four hundred steps down the Hanging Stair, Champion. We'll be counting how often you visit."])

    add.(:DARO, :hello, ["happy", "They actually took my slip! Told the stewards what I'd do with the cup, and they stamped it!"], ["smug", "Means you'd better drop me fast."])
    add.(:DARO, :rush_vault, ["angry", "Lumen's grid died, whole square panicking, and you sprinted straight for the pretty rock."], ["serious", "Been itching to ask you about that. This is me asking."])
    add.(:DARO, :vault, ["angry", "Verdance market's burning, and you plant your boots in front of a cupboard full of stone."], ["smug", "Nearly chewed a bench in half hearing that. Throw your first!"])
    add.(:DARO, :gates, ["smug", "Ditched a Plate to keep fruit stalls standing. First sane thing anybody's done with one."], ["happy", "Still not giving you a free pass, mind."])
    add.(:DARO, :strike, ["happy", "Shut a whole Zenith dock down for strangers! Got so fired up I torched a crate."], ["smug", "My own crate. Totally legal. Show me that nerve!"])
    add.(:DARO, :for_plate, ["angry", "Roof's caving in, Harlan's pinned under stone, and you grab the rock? What the hell?"], ["serious", "Don't even like the old man. Still liked him better than a shiny slab."])
    add.(:DARO, :vex_cinder, ["neutral", "South-gate lodgings burned at home. Folk blamed my crew. Wasn't us. My aunt lived there."], ["serious", "She's safe on a cot, needs a roof. That prize buys timber, so move."])
    add.(:DARO, :plates_first, ["angry", "Three towns, three fires, and every damn time you grab the stone over living people."], ["serious", "I'm winning that trophy just to melt it down on your boots."])
    add.(:DARO, :beaten, ["happy", "Ha! Good heat! Go burn the rest of this gilded bracket to cinders!"])
    add.(:DARO, :beaten_cold, ["angry", "Fine! FINE. Gonna go kick a barrel outside. Better hope it's not Crownhaven's."])
    add.(:DARO, :crowned, ["neutral", "...Had a whole victory speech ready. Mostly swearing. Go ahead, you give one."])
    add.(:DARO, :crowned_cold, ["serious", "Hear that crowd roaring? Look at 'em. Real people. Next time the roof shakes, pick them."])

    add.(:ASTRID, :hello, ["happy", "Outer kingdoms are drafting a new charter, so let's test the Champion who'll sign it!"], ["serious", "No truce flags on this floor, \\PN! Show Crownhaven what iron looks like!"])
    add.(:ASTRID, :astrid, ["happy", "Held my flank at the ribs in freezing sleet for zero pay. Half my crew named a pup after you."], ["serious", "Give these marble seats the fighter we saw in the snow!"])
    add.(:ASTRID, :mediate, ["neutral", "Had Hollis's column halfway into Lake Rime, and you whistled up Anja to freeze us both."], ["serious", "Still haven't decided if I'm grateful. Time to find out!"])
    add.(:ASTRID, :hollis, ["angry", "Carried Hollis's waxed paper across our whale-ribs. Told you to remember when the shelf broke."], ["serious", "It broke, \\PN. Do you remember?"])
    add.(:ASTRID, :ceasefire, ["happy", "Two armies under one white rag, nobody bleeding on the glass. Still keep a corner in my coat."], ["serious", "Stays folded in my pocket today. Raise your guard!"])
    add.(:ASTRID, :banner, ["neutral", "Rode with the Bone-Carters. They hauled eleven of mine off that sand without asking banners."], ["serious", "Debt's spoken aloud. Now raise shields!"])
    add.(:ASTRID, :beaten, ["happy", "Ha! True steel! Take that banner all the way up the steps!"])
    add.(:ASTRID, :beaten_cold, ["serious", "You took the floor, not my vote. Isenmar has a long winter and a longer memory."])
    add.(:ASTRID, :crowned, ["happy", "Isenmar, on your feet! That's how you fight, and that's how you lose! Well earned, Champion."])
    add.(:ASTRID, :crowned_cold, ["serious", "Champion of Velmora means my side of the ribs too. Come inspect it yourself. Pack a heavy coat."])

    add.(:KAEL, :hello, ["neutral", "Stewards confiscated my coat at the door. Eleven knives in the lining. Fair enough."], ["smug", "Didn't need the coat for this."])
    add.(:KAEL, :held_line, ["neutral", "Halted my vanguard on open glass with nothing behind you but medics. Cost me three reports."], ["smug", "Here to file an official correction."])
    add.(:KAEL, :ceasefire, ["neutral", "Sent every soldier home breathing. Already had the black-ink letters drafted in my pack."], ["serious", "Burned the lot. Best mood I've had all year. Won't save you."])
    add.(:KAEL, :astrid, ["neutral", "Stood shoulder to shoulder with Astrid at the ribs. Lost two brothers to that woman's shields."], ["smug", "Nothing personal. Actually, no. Entirely personal."])
    add.(:KAEL, :towns_first, ["neutral", "Mirefen, Verdance, the ribs. Wherever a line gets carved in dirt, you're facing my spears."], ["smug", "Saves us both an introduction."])
    add.(:KAEL, :beaten, ["neutral", "Well. Mostly signed up for Crownhaven's buffet anyway. Move along."])
    add.(:KAEL, :beaten_cold, ["neutral", "...Tch. Fine. Gonna need a thicker folder for this report."])
    add.(:KAEL, :crowned, ["happy", "Runner-up across seven kingdoms. My mother's in row nine. Tell nobody I waved."])
    add.(:KAEL, :crowned_cold, ["neutral", "Champion. I'll give you a salute. Regulation requires it. Don't mistake it for warmth."])

    add.(:YRSA, :hello, ["deadpan", "They pinned a paper number to my collar. A Flood-Marshal, wearing a raffle number."], ["neutral", "Spare us both the ceremony."])
    add.(:YRSA, :held_line, ["neutral", "Isenmar's shield wall doesn't halt. That's the whole point of it. You halted it."], ["serious", "Drilled the counter every night since. Ready to test it."])
    add.(:YRSA, :ceasefire, ["neutral", "Stood ten feet from Kael, shield down, for an hour. He coughed. I gave him a lozenge."], ["deadpan", "That's on you. My life used to be simple."])
    add.(:YRSA, :hollis, ["angry", "Stood with Hollis at our ribs. I was second rank. Had a clear view of your back."], ["neutral", "Prefer this angle."])
    add.(:YRSA, :kyogre_sea, ["neutral", "Eleven warships anchored in Rimeholt harbour. Then you had the sea wall cracked open."], ["deadpan", "Crews made shore. Tried to be magnanimous. Failed."])
    add.(:YRSA, :beaten, ["neutral", "Hm. Keep the win. Somebody unpin this number before I bite it off."])
    add.(:YRSA, :beaten_cold, ["neutral", "Shields down. Doesn't make us allies. Means my knees hurt."])
    add.(:YRSA, :crowned, ["neutral", "...I enjoyed that. Repeat a word of it and I'll deny it."])
    add.(:YRSA, :crowned_cold, ["deadpan", "Your crown. I'll stand here till the shouting stops. Weathered worse gales."])

    add.(:LARCH, :hello, ["happy", "Aha! That field dex hasn't pinged my desk in weeks! The little bell gets terribly lonely."], ["neutral", "Thought I'd track you down and see what's been keeping you."])
    add.(:LARCH, :for_zygarde, ["happy", "Gathered every scattered cell while the ceiling cracked! Wept right onto my tide tables."], ["neutral", "Had to watch you work up close. Strictly for comparative data!"])
    add.(:LARCH, :kyogre_stay, ["happy", "Sat beside Kyogre a full hour and took zero field notes! As a scholar, I could faint."], ["neutral", "As an old man, I thought it was grand. Ready when you are!"])
    add.(:LARCH, :vex_no, ["neutral", "A slick fellow visited my station asking what tempts you. Looked exhausted when I shrugged."], ["happy", "Made me so proud I entered a tournament. Goodness knows what got into me!"])
    add.(:LARCH, :storm_logs, ["happy", "Brought home all four of Bram's storm-logs dry! Read them aloud to the whole lab."], ["smug", "Dreadful speller. Wonderful captain. Shall we compare notes?"])
    add.(:LARCH, :poachers, ["happy", "Broke up that Mill Quay poaching ring! I'd sent six years of polite letters about them."], ["smug", "You skipped the postage. Clever approach."])
    add.(:LARCH, :creatures, ["happy", "Moths, Kyogre, Zygarde. Every crossroads, you chose the creatures who couldn't plead."], ["crying", "Thirty years in this coat and I've never... No, steady! Glasses on!"])
    add.(:LARCH, :six_early, ["happy", "Wardens keep mailing me: 'Who IS this rookie?' Had to buy a whole second filing drawer!"], ["smug", "Used to be rather fierce myself, before the grant forms."])
    add.(:LARCH, :good_neighbour, ["happy", "Wooloo, pie thieves, salt pans, moths! Barely off the ferry and you'd adopted Elowen!"], ["neutral", "Bragged so hard the interns stopped sharing my lunch table."])
    add.(:LARCH, :beaten, ["happy", "Oh, splendid form! My knees will file a complaint tomorrow. Off you run!"])
    add.(:LARCH, :beaten_cold, ["sad", "Well played, dear. Stop by the station after. We'll have tea and a real talk."])
    add.(:LARCH, :crowned, ["crying", "Five Poké Balls and a field dex! That's all I handed you! Look at you now!"])
    add.(:LARCH, :crowned_cold, ["neutral", "You've walked far from my little pier. Let's figure out where it leads, once the dust settles."])

    #--- your own ----------------------------------------------------------------------------------------------------------------
    add.(:JUNO, :hello, ["happy", "From Gossamer Wood's trails straight into Crownhaven's spotlights! Look at us, \\PN!"], ["neutral", "Whole orchard's glued to the crystal screens, so don't hold back one inch!"])
    add.(:JUNO, :gates, ["happy", "Every stall on Verdance's terrace! You held those gates and not one awning tore!"], ["neutral", "My roots yellowed, and I don't care. Wait, I do care! I care about both! Let's FIGHT!"])
    add.(:JUNO, :vault, ["sad", "You saved the Plate. Perrin's oven was under that arch. Held an empty tray and said he's fine."], ["neutral", "I told you I was fine too. Turns out I'm a lot less fine today."])
    add.(:JUNO, :juno_call, ["neutral", "Warden for one whole hour, and you turned around and asked ME. Then actually waited."], ["happy", "I still replay that while watering ferns! Okay, this match is my call too!"])
    add.(:JUNO, :vex_verdance, ["sad", "Had to let my greenhouse boy go this spring. The ledger blamed him, and I trusted the ink."], ["neutral", "If I win this prize, I'm finding him and paying every coin back. So... sorry!"])
    add.(:JUNO, :two_masters, ["sad", "Stood beside me against Hollis in Verdance, then backed him in the snow next month."], ["neutral", "Tried to be breezy and normal about it, \\PN. Really can't."])
    add.(:JUNO, :third_road, ["happy", "Know what I brag about to visitors? Not your badges. That you fixed a whole swamp!"], ["neutral", "Today I'm fixing you. ...Whoa, that sounded weird. Ready?!"])
    add.(:JUNO, :moths_told, ["happy", "Tamsin told me nine times how you knocked to wake her! She even does your exact knock!"], ["neutral", "Right! Warden face! Deep breath. This is my scary face!"])
    add.(:JUNO, :wooloo, ["happy", "Chased three runaway Wooloo on week one, and I knew right then. Told an apple tree."], ["neutral", "Tree couldn't fit through the gates, so take my word for it!"])
    add.(:JUNO, :moth_nests, ["happy", "Walking Tamsin's broods home through half a tonne of silk, and you never grumbled once!"], ["neutral", "Fair warning, I'm not being half that sweet today!"])
    add.(:JUNO, :beaten, ["happy", "Ha! What a rush! Keep climbing, \\PN! I'll lose my voice from row one!"])
    add.(:JUNO, :beaten_cold, ["sad", "Okay. Yeah, that's fair. Give me five minutes to yell into a hedge first."], ["neutral", "Then I'll come cheer for you anyway. I will! Just need the hedge."])
    add.(:JUNO, :crowned, ["crying", "It's you! It's YOU! I'm so happy I could bite a fencepost!"])
    add.(:JUNO, :crowned_cold, ["crying", "Still mad at you AND bursting proud, and I have zero idea what to do with my FACE!"])

    add.(:REID, :hello, ["happy", "Same two rookies from Ferrow's pier, only now seven kingdoms are roaring for us!"], ["happy", "Mina's up in row three waving a 2 AM cardboard sign. Give her a show, \\PN!"])
    add.(:REID, :turn_in, ["serious", "Eighteen badges solo. Every blistered mile since that rain-slick bridge."], ["angry", "Yeah, you were right. Didn't need right. Needed my friend in my corner!"])
    add.(:REID, :cover, ["neutral", "Lied straight to Tessa's face for me. She still glares, and I still owe you thanks."], ["happy", "Never been great at speeches. Better at trading punches!"])
    add.(:REID, :let_cross, ["neutral", "Let me walk right over to Ilana. I was furious. Part of me begged you to grab my sleeve."], ["serious", "Had to turn around alone under a collapsing shaft. Try stopping me now!"])
    add.(:REID, :hold_square, ["neutral", "You held the square with Mina while I charged downstairs like an idiot and got swept."], ["serious", "Carried that scoreboard in my skull all year. Time to wipe it."])
    add.(:REID, :rush_vault, ["sad", "You took the vault, I promised the square we'd hold, and Mina watched Ilana flatten me."], ["serious", "She's watching from row three right now. No slipping today."])
    add.(:REID, :strike, ["neutral", "That Mirefen barge was meant to light Mina's block. Went home dry while you stood on pier."], ["serious", "I get why. She still did homework by moonlight for a month."])
    add.(:REID, :third_road, ["neutral", "Mirefen got clean taps, and Mina's street stayed dark. Not saying your call was wrong."], ["serious", "Just saying my little sister hates the dark. Laces tight!"])
    add.(:REID, :reid_back, ["neutral", "Swore on that bridge I'd pay you back. Holding Hoarwood in a whiteout settled the tab."], ["happy", "We're square now, \\PN. Means I don't have to pull a single punch!"])
    add.(:REID, :man_down, ["happy", "Did it again for Harlan. Somebody hits the gravel, and you're already moving."], ["neutral", "I know what that hand looks like from the dirt. Show me everything you've got!"])
    add.(:REID, :air_all, ["sad", "Spent weeks rehearsing how to tell people myself. Nearly had the words straight."], ["angry", "Then every radio in Velmora blared it, and Mila said you signed off. Couldn't call me?"])
    add.(:REID, :air_spare, ["neutral", "Mila stopped one page early, left the whole coast guessing. Should've raised my own hand."], ["happy", "Know you told her to hold back. Owe you one, paying it on this glass!"])
    add.(:REID, :air_mila, ["happy", "Mila named me on air, then saved me a chair at Gran's stove in the very same breath."], ["neutral", "Said you left the mic to her. Thanks, \\PN. Still taking this round!"])
    add.(:REID, :named_twice, ["neutral", "Kaito's lanterns on the bridge, then every radio in Velmora. Twice, without one damn call."], ["angry", "Could've looked me in the eye first. No holding back!"])
    add.(:REID, :hid_page, ["neutral", "Covered me on the bridge, then had Mila skip my page on air. That's two secrets."], ["happy", "Not letting you shoulder a third one for me. Give it everything!"])
    add.(:REID, :beaten, ["happy", "...Heh. Still half a boot-length ahead of me."], ["happy", "Don't trip now, \\PN. Go steal that crown for Ferrow's pier!"])
    add.(:REID, :beaten_cold, ["neutral", "...Heh. Still half a step."], ["serious", "Figured losing on my own two feet would feel different. Weirdly, it does. Go win it."])
    add.(:REID, :crowned, ["happy", "Best match of my life! Not even mad, is that crazy?"], ["happy", "Hands up, \\PN! Seven kingdoms are waiting on you to wave!"])
    add.(:REID, :crowned_cold, ["sad", "Eighteen badges solo, and it's still your silhouette waiting at the finish. Figures."], ["happy", "...Glad it's you, though. Don't make me repeat that."])

    add.(:TESSA, :hello, ["neutral", "Got a full page on you from every town, and the columns still won't balance."], ["smug", "Time to audit the source in person."])
    add.(:TESSA, :cover, ["serious", "Lied straight to my face on that bridge, with his scarf dripping right in the rain."], ["angry", "Same road from Ferrow's pier, \\PN. Look me in the eye this time."])
    add.(:TESSA, :let_cross, ["angry", "Watched him walk straight into Ilana's pocket without opening your mouth. Underlined it twice."], ["serious", "Trust me, I'm not here for shiny silverware."])
    add.(:TESSA, :turn_in, ["neutral", "Told the truth on that bridge and watched it cost you Reid. Saw your face from the pines."], ["happy", "Never wrote that line down. Notebook's shut. Show me."])
    add.(:TESSA, :convoy, ["neutral", "Read your Mirefen signature front and back. Funny, don't think you flipped the page."], ["serious", "Always read the fine print, \\PN. Also, duck."])
    add.(:TESSA, :signed_twice, ["serious", "Saltmere, then Mirefen. Signed away two towns where you don't pay rent or winter coal."], ["angry", "Walked out on you in the snow for that. Haven't scratched a word out."])
    add.(:TESSA, :air_all, ["neutral", "Final page of my dossier was Reid. You told Mila to read every line, and she did."], ["serious", "Cried in the booth, then checked the box. Every word was true. Ready?"])
    add.(:TESSA, :air_spare, ["serious", "Every line in that stack was verified. You had Mila stop one sheet short."], ["angry", "Know why. Still want your answer on the record after I drop you."])
    add.(:TESSA, :air_mila, ["neutral", "Left my last page to Mila. 'Still saving him a seat.' Definitely wasn't in my notes."], ["happy", "Beat my draft cold. Tell a soul I admitted that and you're dead."])
    add.(:TESSA, :hid_page, ["serious", "Lied to my face on the bridge, then had Mila cut the page I bled ink to verify."], ["angry", "I wrote that page, \\PN. Who the hell gave you the right to bury it?"])
    add.(:TESSA, :moths_proof, ["serious", "Held us back one night and broke open four more woods. Asked your call, hated you were right."], ["neutral", "Give me something simpler to resent today."])
    add.(:TESSA, :moths_them, ["happy", "Two freed moths slept on my sleeve till dawn. I'd have chased the cart. Still think on that."], ["neutral", "Don't expect me to get misty over it. Take your mark."])
    add.(:TESSA, :moths_told, ["neutral", "Never even occurred to me those cages belonged to Tamsin. Crossed your mind first."], ["smug", "Logged it in ink. Been trying to trip you up since."])
    add.(:TESSA, :turned_in, ["deadpan", "Handed over Saltmere's survey week one for a shiny key. Always wondered what else they bought."], ["neutral", "Let's check your market rate today."])
    add.(:TESSA, :deal, ["happy", "Told a Crownhaven clerk to pack his clipboard on one badge! Got free cider just knowing you."], ["smug", "Next round's on me, win or lose."])
    add.(:TESSA, :held_line, ["neutral", "Dug in beside me on that glass ridge till every sled cleared. Counted them twice."], ["happy", "Forgot to say thanks. Consider this thanks, right before I win."])
    add.(:TESSA, :easy_money, ["neutral", "Lumen's winter fund. Cindervault's south gate. Same town, same week, brand-new gear on you."], ["serious", "Not asking in front of the stands. Just watching how you fight."])
    add.(:TESSA, :light_fingers, ["neutral", "Mirefen's crates. A Skyreach courier's name. Funny where my red-ink lines keep crossing."], ["serious", "Prove me wrong after the bell. I'd honestly love to be wrong."])
    add.(:TESSA, :beaten, ["neutral", "...Fine. Not a single flinch. Watched your eyes the whole match."], ["happy", "Keep moving. I'm saving you the cleanest page."])
    add.(:TESSA, :beaten_cold, ["neutral", "...All right. Didn't flinch once."], ["serious", "Tab's still open, \\PN. Don't you dare waste that win."])
    add.(:TESSA, :crowned, ["happy", "Fine! Final margin: 'They won.' Underlined twice. Wipe that grin off, Ferrow."])
    add.(:TESSA, :crowned_cold, ["neutral", "'They won.' Written in permanent ink, with half a blank page left underneath."], ["serious", "What fills the rest is strictly on you."])

    add.(:MILA, :hello, ["happy", "Hear that racket in the upper bowl?! Frostwick's whole sled-crew smuggled cowbells!"], ["happy", "Blizzards, floods, airship raids! Now let's hand Crownhaven a storm to remember!"])
    add.(:MILA, :frostwick, ["happy", "Forty Frostwick folks up there who'd be under snow if you'd picked that vault!"], ["smug", "Got cowbells and everything! Still cheering for me, though. I checked!"])
    add.(:MILA, :stop_solis, ["sad", "Roof caved straight onto Gran's stove. Everybody made it out. Repeat that every morning."], ["serious", "You chose the coast. Maybe I would've too. Still want to deck you."])
    add.(:MILA, :which_way, ["angry", "Gran's roof, then Harlan's throne. Twice I stood there watching which way your boots turned."], ["serious", "Run straight at me this time."])
    add.(:MILA, :for_plate, ["sad", "Had Harlan by the collar shouting your name, and saw which way you broke."], ["serious", "Told you I wasn't mad. Turns out I was just being polite."])
    add.(:MILA, :for_harlan, ["happy", "Spotted that first green cell in a floor crack only because you hauled Harlan clear."], ["smug", "Still gonna bury you in snow, \\PN, just wanted to call that a good day."])
    add.(:MILA, :for_zygarde, ["neutral", "Sprinted straight past Harlan. Thought he was gone for four solid seconds."], ["serious", "Turned out fine. Still had to live through those four seconds."])
    add.(:MILA, :kyogre_sea, ["happy", "It looked BACK at us when that wall broke! Tell everyone I'm not making it up!"], ["smug", "Well, tell 'em AFTER I knock the wind out of you!"])
    add.(:MILA, :kyogre_sleep, ["sad", "Watched us the entire time you weighed it. Then we slammed the ice lid back shut."], ["serious", "Know the math. Still can't scrub that eye out of my head."])
    add.(:MILA, :kyogre_stay, ["happy", "Could've swum off anytime, and waited just because we sat! Best moment of my whole road!"], ["smug", "Beating you here takes clean second place!"])
    add.(:MILA, :air_all, ["sad", "You said air every line, so I did. Next night somebody tarred a word on Mina's door."], ["serious", "My voice on the mic, so mostly I'm mad at me. You get the leftovers."])
    add.(:MILA, :air_spare, ["happy", "Four hundred people begged for that skipped page. Told every single one of 'em no!"], ["smug", "Turns out I'm great at shutting people down. Watch!"])
    add.(:MILA, :air_mila, ["happy", "Left the mic to me! Climbed that roof with knocking knees and nailed every word!"], ["smug", "Best broadcast of my life. Next best line is 'Mila wins'!"])
    add.(:MILA, :hold_square, ["happy", "Held Lumen's square in the dark with strangers. Thought right then: sticking with that kid."], ["smug", "And I did! Right up to flattening you in Crownhaven!"])
    add.(:MILA, :rush_vault, ["neutral", "You ran for the vault while Mina watched Reid fold. Wouldn't speak two days. Lent her my coat."], ["serious", "Never mentioned it. Saying it now, beating you next, then we're square."])
    add.(:MILA, :let_cross, ["sad", "Reid asked if you called after him on that bridge. Swore to him I bet you wanted to."], ["serious", "Did you? Don't answer yet. Battle first."])
    add.(:MILA, :reid_back, ["happy", "Gave Reid one more shot, and he showed up in a blizzard hammering Gran's shutters shut!"], ["smug", "Gran calls him 'the nice one' now. Totally not jealous. Bring it!"])
    add.(:MILA, :sled_pack, ["happy", "Those Snom you dug out still lose their minds hearing your name! Had to bench 'em outside!"], ["smug", "Guess you're stuck with me instead!"])
    add.(:MILA, :beaten, ["happy", "WHOA, what a rush! Go steal the whole cup, \\PN! Hot cider's on Frostwick!"])
    add.(:MILA, :beaten_cold, ["sad", "...Okay. Felt every ounce of it in how you played."], ["neutral", "Not done being sore. Done for today, though. Go finish the bracket."])
    add.(:MILA, :crowned, ["happy", "Listen to those cowbells! Don't even care I lost!"], ["happy", "Get over here, \\PN, you're not dodging a Frostwick hug!"])
    add.(:MILA, :crowned_cold, ["crying", "Wanted this podium so bad. Just wanted to yell 'Frostwick' into that mic."], ["neutral", "Say it for me when they hand you the crown. Promise."])

    add.(:ROMAN, :hello, ["smug", "Told Orin not to clear you from my bracket. Rigged crowns are for amateurs."], ["smug", "Eighteen badges, zero excuses, \\PN. Show me the math."])
    add.(:ROMAN, :roman_clean, ["smug", "Orin offered me the Champion's chair outright. Told him I'd sooner peel it off you."], ["serious", "No speeches, no charity. Hand over the bracket."])
    add.(:ROMAN, :gates, ["neutral", "Beat me at Verdance's gates before a whole market. Even got a letter from some kid."], ["smug", "Wrote that I 'tried hard'. Time to correct the record."])
    add.(:ROMAN, :juno_call, ["deadpan", "Asked a brand-new Warden what to do, and forty wild locals handled your dirty work."], ["smug", "Checked every tunnel door in here. Nobody's bailing you out."])
    add.(:ROMAN, :turn_in, ["neutral", "Turned your own friend in purely on facts. Everyone swore nobody actually does that."], ["smug", "Good. Stay just as honest when I take this match."])
    add.(:ROMAN, :easy_money, ["deadpan", "Your gear costs more than my flat. Ran the numbers twice."], ["smug", "Couldn't care less who paid. Only care if it holds up."])
    add.(:ROMAN, :beaten, ["serious", "...Clean line. Don't embarrass the bracket in the next round."])
    add.(:ROMAN, :beaten_cold, ["deadpan", "...Fine. Anyone says I 'tried hard' loses their seat."])
    add.(:ROMAN, :crowned, ["serious", "...Done, then. Clean win. That's every word you're getting, so stop staring."])
    add.(:ROMAN, :crowned_cold, ["serious", "...Took it straight. Detest that. Next Festival, I'll be waiting at the top."])

    #--- the Champion ------------------------------------------------------------------------------------------------------------
    add.(:HARLAN, :hello, ["neutral", "Didn't have to enter. Asked the stewards for a slot."], ["serious", "Rather take your measure now than guess later."])
    add.(:HARLAN, :for_harlan, ["happy", "Came back for me with a Plate on the floor and stone falling. Thought on it every day since."], ["serious", "Nobody wears Velmora's crown for being kind to an old man. Brace yourself."])
    add.(:HARLAN, :for_plate, ["neutral", "Went straight for the Plate. Right call. Told everyone who asked it was the right call."], ["serious", "Twelve years of being right bruised my shoulders. Let's see how yours take it."])
    add.(:HARLAN, :for_zygarde, ["happy", "Stepped right past me to gather him up. Never been so grateful to get left on gravel."], ["serious", "He wanted to say thank you properly. This is his language."])
    add.(:HARLAN, :zygarde_won, ["happy", "Ten percent of him on Skyreach's bridge, and you stopped him cold. Been waiting for this."], ["serious", "Both of us have."])
    add.(:HARLAN, :plates_first, ["neutral", "Lumen, Verdance, Lake Rime. Kept picking the hard watch over the easy crowd."], ["serious", "Knowing the bill and paying it are two different fights. Show me yours."])
    add.(:HARLAN, :six_early, ["happy", "Been knocking Wardens sideways before you knew their names. They send me complaint letters."], ["serious", "Figured I'd inspect the rumor myself."])
    add.(:HARLAN, :beaten, ["happy", "...Good. That's twelve years off my back. Go on, I'll wait on the dais with the crown."])
    add.(:HARLAN, :beaten_cold, ["neutral", "...Steady eyes. Didn't blink once. That's what I needed to see, kid. Go on."])
    WORDS = w.each_value(&:freeze).freeze

    #--- what they only heard ------------------------------------------------------------------------------------------------------
    t = {}
    told = lambda { |who, bond, grudge, respect, foe_bond = nil, foe_grudge = nil|
      t[who] = { :bond => l.call(who, *bond), :grudge => l.call(who, *grudge), :respect => l.call(who, *respect) }
      t[who][:foe_bond] = l.call(who, *foe_bond) if foe_bond
      t[who][:foe_grudge] = l.call(who, *foe_grudge) if foe_grudge
    }
    told.(:DORIAN, [["happy", "{1} gossiped that {2}. I demanded an encore and acted out both parts!"], ["smug", "Give my gallery a scene worth stealing, darling!"]],
          [["neutral", "{1} confided that {2}. Zero stagecraft there, and I know real tears."], ["smug", "Curtain up, darling. Tonight I'm cast as your nemesis."]],
          [["smug", "{1} swears {2}. Now that is how one claims center stage!"], ["happy", "Let's test whether your exit matches your entrance."]])
    told.(:TAMSIN, [["happy", "{1} whispered {2}. I practiced thanking you in the mirror twice!"], ["blush", "Thank you! Right. Shuttle's threaded, sorry about this!"]],
          [["sad", "{1} told me {2}. I hunted all morning for a gentle excuse."], ["angry", "Couldn't spin one. Sorry. Actually, no, I'm cross."]],
          [["surprised", "{1} says {2}. Oh! My knees would've tangled on the spot!"], ["neutral", "Let me watch how you keep your thread so taut."]])
    told.(:MARISOL, [["happy", "{1} hailed me saying {2}. Coastal folk remember that kind of spine."], ["smug", "Still dunking you up to the collar, sailor!"]],
          [["angry", "{1} sent word {2}. {1}'s crew sails under my tide-mark, kid."], ["serious", "Grab a rail. Heavy weather dead ahead."]],
          [["neutral", "{1} swears {2}. Takes salt-cold nerves to pull that off."], ["smug", "Mine's been pickled in Ebbmouth surf for twenty years!"]])
    told.(:ROOK, [["happy", "{1} pinged me that {2}, and chat's been spamming your name all week!"], ["smug", "Poll still favors me by six volts. Don't squint at the bar!"]],
          [["serious", "{1} told me {2}. Told chat I'd ask you live. Changed my mind."], ["deadpan", "Lapel mic's dead. No clips for this match."]],
          [["happy", "{1} dropped in chat that {2}. Chat tagged that clip 'legendary'!"], ["smug", "Let's give the highlight reel a live sequel!"]])
    told.(:SAHAR, [["happy", "{1} wrote that {2}. Filed the letter right beside my field maps."], ["neutral", "Stay right there. Let's sketch a worthy second folio."]],
          [["neutral", "{1} sent word {2}. Checked the ink thrice hoping for a typo."], ["serious", "No scribe erred. Let's examine the specimen live."]],
          [["neutral", "{1} noted that {2}. People usually only dare that on temple murals."], ["smug", "Let's test whether it survives noon daylight."]])
    told.(:CORVIN, [["deadpan", "{1} mentioned {2}. I was instructed to sound grateful. Logged."], ["neutral", "Pulse check first. Try not to flinch."]],
          [["sad", "{1} sat in my clinic an hour before admitting {2}. Zero balm helps."], ["deadpan", "I brought a sharper tonic instead. Roll up your sleeve."]],
          [["deadpan", "{1} sent a note saying {2}. Against all medical advice, mind."], ["happy", "Yet it worked. Infuriating. Deep breath."]])
    told.(:BRANN, [["happy", "{1} says {2}. Clean work. Good steel."], ["neutral", "Said my piece. Step to the anvil."]],
          [["serious", "{1} told me {2}. {1} never whines. So I brought my tongs."], ["neutral", "Plant both boots."]],
          [["neutral", "{1} claims {2}. Only one way to verify a temper like that."], ["happy", "Ring the iron."]],
          [["smug", "{1}'s yelling that {2}. Anyone riling {1} that bad earns respect."], ["happy", "Let's test the edge."]],
          [["neutral", "{1} sings your praise, saying {2}. He also nearly dumped slag on town."], ["serious", "I'll inspect your metal myself."]])
    told.(:KAITO, [["happy", "{1} boasted {2}! HA! Told the whole Iron Pit you had heart!"], ["smug", "Touch gloves! Show Crownhaven that fire!"]],
          [["serious", "{1} told me {2}. {1}'s my friend, and I don't sit on a slight."], ["neutral", "Nothing personal. Well. Half personal. Guard up!"]],
          [["neutral", "{1} swears {2}. Now that's holding your stance under pressure!"], ["happy", "Try keeping it against my knuckles!"]])
    told.(:ANJA, [["neutral", "{1} logged that {2}. My ledger of reliable folk is thin. You made it."], ["smug", "Still doesn't warm this arena floor."]],
          [["deadpan", "{1} told me {2}. Inked it down and summed it all the way south."], ["serious", "The total comes due now."]],
          [["neutral", "{1} reported {2}. Audited every step for an error. Found zero."], ["deadpan", "Let's see if frost exposes one."]])
    told.(:ODESSA, [["happy", "{1} mailed me that {2}! Whole Gale Post's buzzing! I dropped flyers."], ["smug", "Strap in, kid! Updraft's ours!"]],
          [["neutral", "{1} wrote that {2}. Carried {1}'s mail for years, never that heavy."], ["serious", "Zero tailwind for you today. Clear deck!"]],
          [["happy", "{1} sent dispatch that {2}. Awful mail-clerk, top-notch stunt pilot!"], ["smug", "Check your harness! Altitude time!"]],
          [["smug", "{1} can't stand you! Says {2}. Cut my moorings once, so I'm grinning."], ["happy", "Drinks on Skyreach after we fly!"]],
          [["neutral", "{1} vouches for you, saying {2}. Same woman who billed me for my rope."], ["smug", "Forgive me if I test your wings first!"]])
    told.(:ILSA, [["happy", "{1} attested that {2}. Filed under 'promising'. The drawer was empty."], ["neutral", "Do provide a worthy appendix."]],
          [["serious", "{1} cited that {2}. I demanded corroboration and received four pages."], ["neutral", "Your oral defense begins now."]],
          [["neutral", "{1} informs me {2}. I presumed the dispatch used hyperbole."], ["smug", "Primary sources rarely disappoint. Proceed."]])
    told.(:BASTIAN, [["happy", "{1} hollered {2}! Right in my good ear! Worth the ring!"], ["neutral", "Step lively, young 'un! Let's tap your stone!"]],
          [["sad", "{1} told me {2}. Hoped my deaf ear tricked me like usual."], ["neutral", "Shame. Heard it plain. Brace your boots."]],
          [["neutral", "{1} swears {2}. Now that's proper load-bearing timber!"], ["happy", "Let's pile on some granite and check the creak!"]])
    told.(:YSOLDE, [["happy", "{1} sat by my hearth one dusk and whispered {2}. Warmed the whole ward."], ["neutral", "Thank you. Step softly into the circle."]],
          [["sad", "{1} confided {2}. Near midnight. Folk only speak bare truth that late."], ["neutral", "Come nearer. Let me see your hands."]],
          [["neutral", "{1} murmured {2}. I lit a vigil wick before ever learning your name."], ["neutral", "Breathe easy, now. The bell awaits."]])
    told.(:MAGNUS, [["neutral", "{1} filed word that {2}. I scheduled four minutes to feel pleased."], ["smug", "Time elapsed. Commencing stress test."]],
          [["angry", "{1} informs me {2}. {1} never pads figures. I verified."], ["serious", "Step onto the testing plate."]],
          [["deadpan", "{1} asserts {2}. Statistically improbable. Bring your calipers."], ["smug", "Stand square while I take your exact specs."]])
    told.(:NYX, [["happy", "{1} slipped me word that {2}. Zero finder's fee, love? Criminal waste."], ["smug", "We'll fix your pricing after I collect."]],
          [["serious", "{1} told me {2}. I'm protective of {1}, and my shortlist is tiny."], ["smug", "Watch your pockets when the lamps dip."]],
          [["smug", "{1} tipped me off that {2}. Spent ten years trying to buy that nerve."], ["neutral", "Name your price, sweetheart. Let's deal."]])
    told.(:CELESTINE, [["happy", "{1} told me {2}. The cloister children asked if you are truly real!"], ["neutral", "I swore I would find out. Turn the page."]],
          [["sad", "{1} confessed that {2}. I cannot lie, little walker: it grieved my wood."], ["neutral", "The grief remains. Hear the chime."]],
          [["neutral", "{1} sang that {2}. Every lasting fable opens on such a chord."], ["happy", "Dance the second verse with me!"]])
    told.(:SIGRUN, [["happy", "{1} roared that {2}. Ha! About time somebody showed real teeth!"], ["smug", "Answer the wing, rider!"]],
          [["angry", "{1} growled that {2}. Spare me excuses! I want to test your shield."], ["serious", "Hold the ridge!"]],
          [["neutral", "{1} sent word {2}. Mentioned it to my dragon. She actually sat upright."], ["smug", "She never does that for Ashkaar lords!"]],
          [["smug", "{1} spat saying {2}. Been trying to make her spit like that for years!"], ["happy", "Teach me how you rattled her shields!"]],
          [["serious", "{1} smiled saying {2}. Seen {1} smile twice; both cost us a ridge."], ["neutral", "No truce flags on this stone."]])
    told.(:JUNO, [["happy", "{1} told me {2}! Shouted 'of course they did!' in a library!"], ["neutral", "Okay, serious face! Warden mode! Here we go!"]],
          [["sad", "{1} told me {2}. Swore there had to be more to it."], ["neutral", "Is there? Wait, don't tell me yet. After!"]],
          [["neutral", "{1} told me {2}. Had to go sit with my ferns awhile."], ["neutral", "Okay, steady hands. I think I'm ready!"]])
    told.(:REID, [["happy", "{1} told me {2}! Now Mina wants your signature over mine!"], ["happy", "Means I've got to win this for my pride, right?!"]],
          [["neutral", "{1} told me {2}. Swore I wouldn't bring it up."], ["serious", "Yeah, well, I'm bringing it up."]],
          [["neutral", "{1} told me {2}. I'd have botched that mile wide."], ["serious", "Let's see if some of it rubbed off on me!"]])
    told.(:TESSA, [["happy", "{1} told me {2}. Logged it with a tiny margin star."], ["deadpan", "Mention that star aloud and I deny everything."]],
          [["neutral", "{1} told me {2}. Spilled onto a whole fresh sheet."], ["serious", "Running low on notebook, \\PN. Answer up."]],
          [["neutral", "{1} told me {2}. Checked two sources. Annoyingly true."], ["smug", "Time to see the rest firsthand."]],
          [["smug", "{1}'s still sulking that {2}. Best news all week."], ["neutral", "Still not giving you a pass, Ferrow."]],
          [["neutral", "{1} actually praised you! Said {2}. He hates everyone."], ["serious", "Which means I've got pointed questions."]])
    told.(:MILA, [["happy", "{1} told me {2}! Told Gran, and Gran told the whole pass!"], ["smug", "Zero pressure, right?!"]],
          [["angry", "{1} told me {2}. Walked three miles in sleet. Still mad."], ["serious", "So we're settling it on this glass."]],
          [["neutral", "{1} told me {2}. Huh! Didn't have that on my bingo card."], ["happy", "Show me what else you've been hiding!"]])
    told.(:ROMAN, [["smug", "{1} claims {2}. Sounded dull till they swore it's praise."], ["deadpan", "Show me if the hype holds up."]],
          [["deadpan", "{1} reports {2}. I rarely adopt others' grudges."], ["serious", "Making an exception for poor form."]],
          [["neutral", "{1} says {2}. Rare: one move I might've made myself."], ["smug", "Taking this match is the other."]],
          [["deadpan", "{1}'s fuming that {2}. One page on you, nine on me."], ["smug", "Welcome to her margin notes."]],
          [["deadpan", "{1} adores you. Says {2}. Calls me a 'symptom', mind."], ["smug", "Time to disappoint our favorite journalist."]])
    told.(:MAREN, [["happy", "{1} says {2}. Worth a round on Nadir's tab."], ["smug", "Drinks after. Right now there's coin on the rail."]],
          [["serious", "{1} says {2}. Cross one of mine, I climb the stair."], ["deadpan", "Watch your knuckles, rookie."]],
          [["neutral", "{1} says {2}. Asked what it cost you. {1} said plenty."], ["smug", "Signed my entry slip that same hour."]],
          [["smug", "{1}'s spitting nails that {2}. Nearly fell off my crate!"], ["happy", "Let's see if you've got nerve left for me."]],
          [["deadpan", "{1} sings your praises. Says {2}. Still bills us sky-tolls."], ["smug", "Nothing personal. Business is business."]])
    told.(:DARO, [["happy", "{1} says {2}! Nearly teared up, torched a stool instead!"], ["smug", "Don't go lukewarm on me now!"]],
          [["angry", "{1} says {2}. Yelled since Tuesday till my crew kicked me out."], ["serious", "Brought the yelling straight to Crownhaven!"]],
          [["neutral", "{1} says {2}. Bet {1} a drink it was bogus. Lost."], ["smug", "Make me glad I'm buying."]],
          [["happy", "{1}'s steaming that {2}! Pull up a chair, it's warm here!"], ["smug", "Show me how you got under his skin!"]],
          [["angry", "{1} got all misty saying {2}. Never once got misty for me!"], ["serious", "Let's see what's so special about you!"]])
    told.(:ASTRID, [["happy", "{1} says {2}! Read it at mess and even our cook cheered!"], ["serious", "No quarter on this glass, though!"]],
          [["angry", "{1} says {2}. {1} never asks favors. Didn't need to."], ["serious", "Shields locked. Step up."]],
          [["serious", "{1} says {2}. I'd have signed you onto my deck for that."], ["happy", "Let's test if you'd keep your berth!"]],
          [["happy", "{1}'s swearing blue streaks that {2}! Best morning in years!"], ["serious", "Now prove you earned that temper!"]],
          [["angry", "{1} praises you. Says {2}. I've buried crew to {1}."], ["serious", "Then you know why I'm standing here."]])
    told.(:KAEL, [["happy", "{1} says {2}. Raised bad wine to your name in camp."], ["neutral", "Toast is over. Form up."]],
          [["neutral", "{1} says {2}. Short list of friends. I guard every name."], ["neutral", "Take your post."]],
          [["neutral", "{1} says {2}. Had the clerk read that dispatch twice."], ["neutral", "Would've promoted you. Regretted it by noon."]],
          [["smug", "{1}'s furious that {2}. Framed the dispatch over my bunk."], ["neutral", "Still taking your spot in the bracket."]],
          [["neutral", "{1} vouches for you. Says {2}. Worst reference on earth."], ["neutral", "Report's open. Begin."]])
    told.(:YRSA, [["neutral", "{1} says {2}. Rare thing: almost cracked a smile."], ["neutral", "Moment's gone. Form ranks."]],
          [["neutral", "{1} says {2}. Slow temper. Finally arrived."], ["neutral", "Shields up."]],
          [["neutral", "{1} says {2}. Asked if on purpose. {1} said yes."], ["neutral", "Hm. Show me."]],
          [["smug", "{1}'s fuming that {2}. Went crimson. Lovely evening."], ["neutral", "Now stand still."]],
          [["neutral", "{1} likes you. Says {2}. Sounded cheerful. Unnatural."], ["neutral", "We'll test that."]])
    told.(:LARCH, [["happy", "{1} wrote that {2}! Read it aloud and the Krabby clapped!"], ["neutral", "Now, how does one start a match? Ah, right!"]],
          [["sad", "{1} wrote that {2}. Wish I'd heard it from you first, dear."], ["neutral", "Not cross. Merely thorough."]],
          [["happy", "{1} wrote that {2}. Sat down an hour to ponder it."], ["smug", "Brought my ponderings along!"]])
    told.(:HARLAN, [["happy", "{1} told me {2}. Put me in a grand mood all week."], ["neutral", "Then I went and signed my own slip."]],
          [["neutral", "{1} told me {2}. Won't lecture you. Done worse in this coat."], ["serious", "Just want to see your face when the tide turns."]],
          [["neutral", "{1} told me {2}. Hard road, that. Know what it bills."], ["serious", "Hard choices leave bruises. Let's see how you stand after."]])
    HEARSAY = t.freeze
  end
end
