#===============================================================================
# Prismfall Core - 084 What they say at the Festival (Claude, 2026-12-23; the engine is 082, the people 083)
#-------------------------------------------------------------------------------
# WORDS[person]: a deed's id => what they open with when that's what brought them. :hello is for a save the web can't read.
#   :beaten after rounds one to three, :crowned when they were the final; _cold when it was anger that brought them.
# HEARD[deed]: how somebody who wasn't there would put it, to finish "Maren says ...". A deed with no line here is never
#   passed on as the reason.
# HEARSAY[person]: how they bring up something they only heard. {1} is who told them, {2} what. foe_: who told them is somebody
#   they can't stand.
# Everybody names the thing you did, in their own voice, short. Nobody says what you should have done, nobody mentions the
# player's Pokemon, and the people Vex's offers hurt don't know it was you. Stand-ins for Gemini to rewrite.
#===============================================================================
module Prismfall
  module FestivalWeb
    ROUND = {
      1 => "Stadium Announcer: Round of Sixteen! Sixteen trainers, one floor, and I've been told not to pick a favourite!",
      2 => "Stadium Announcer: Quarterfinals! Eight left!",
      3 => "Stadium Announcer: Semifinals! Four left, and you could hear a pin drop. Please don't drop anything.",
      4 => "Stadium Announcer: On your feet, Crownhaven! This is the GRAND FINAL!"
    }.freeze

    h = lambda { |*pairs| pairs.map { |e, t| say(:HARLAN, e, t) } }
    # The final, when it's somebody else's: he's on the dais with the crown. By what you did at the throne.
    HARLAN_WAITS = {
      :harlan  => h.(["neutral", "Twelve years I've kept this floor for somebody. I always thought I'd be standing on it."],
                     ["serious", "Orin's right underneath us, and he'll move when the bell goes. So have this bit first. It's yours."]),
      :plate   => h.(["neutral", "I'd have liked to play you myself. You can see how it is. I can still lift a crown with this one."],
                     ["serious", "Orin's right underneath us, and he'll move when the bell goes. So have this bit first. It's yours."]),
      :zygarde => h.(["neutral", "Don't mind me. I've got a rail to lean on and the best seat in the house."],
                     ["serious", "Orin's right underneath us, and he'll move when the bell goes. So have this bit first. It's yours."]),
      nil      => h.(["neutral", "Twelve years I've kept this floor for somebody. I always thought I'd be standing on it."],
                     ["serious", "Orin's right underneath us, and he'll move when the bell goes. So have this bit first. It's yours."])
    }.freeze
    HARLAN_WAITS_BEATEN = h.(["happy", "You've already had me. This one's theirs."],
                             ["serious", "Orin's right underneath us, and he'll move when the bell goes. So have this bit first. It's yours."]).freeze
    HARLAN_FINAL = h.(["happy", "Twelve years I held this floor, waiting for somebody who'd look past the crown."],
                      ["serious", "Orin's right underneath us, and he'll move when the bell goes. So I'd like to do this properly."]).freeze
    # His own match: how he is
    HARLAN_BODY = {
      :harlan  => h.(["neutral", "Look at me. Not a scratch. You saw to that. It's him that's still in bits."]),
      :plate   => h.(["neutral", "Don't look at the sling. I've been practising with my left. I only hit the cat once."]),
      :zygarde => h.(["neutral", "I'll be a bit slow getting about. Don't you dare wait for me."])
    }.freeze
    HARLAN_PIECES = h.(["shocked", "...Is that...? That's him. That's the rest of him! He's coming in over the seats!"],
                       ["happy", "Every last one of you. Took you long enough."]).freeze
    HARLAN_COMPLETE = (["Stadium Announcer: That's... I'm sorry, I've lost my card. Everybody, that is ZYGARDE!"] + h.(["happy", "There you are, old friend. All of you."])).freeze
    # The night before on his bench (495), and in between rounds on the dais (491)
    HARLAN_AT = {
      :bench => {
        :plays => { :harlan  => h.(["neutral", "I've put my name in for tomorrow. There's still some of him missing. I told him we could sit it out, and he bit me."]),
                    :plate   => h.(["neutral", "I've put my name in for tomorrow. One arm. They made me sign something."]),
                    :zygarde => h.(["neutral", "I've put my name in for tomorrow. I'll want something to lean on. He's volunteered."]),
                    nil      => h.(["neutral", "I've put my name in for tomorrow. First time in twelve years I've had to."]) },
        :sits  => { :harlan  => h.(["happy", "I'm not playing. There's still some of him missing, and I won't ask half of him to do that. I'll just be the old man holding the crown."]),
                    :plate   => h.(["happy", "I'm not playing. I can't throw with this arm. I can hold a crown in the other one, though."]),
                    :zygarde => h.(["happy", "I'm not playing. I can't stand for an hour on this leg. I'll just be the old man holding the crown."]),
                    nil      => h.(["happy", "I'm not playing tomorrow. I'll just be the old man holding the crown."]) }
      },
      :dais => {
        :plays => { nil => h.(["serious", "I'm in the draw with the rest of you. If I'm going to hand this over, I want to be sure. I'm not sure yet."]) },
        :sits  => { :harlan  => h.(["neutral", "I'm not in it, \\PN. He isn't all here. Whoever wins gets the crown off me, and a handshake."]),
                    :plate   => h.(["neutral", "I'm not in it, \\PN. Not with this arm. Whoever wins gets the crown off me, and half a handshake."]),
                    :zygarde => h.(["neutral", "I'm not in it, \\PN. Not on this leg. Whoever wins had better come up here and fetch it."]),
                    nil      => h.(["neutral", "I'm not in it, \\PN. Whoever wins gets the crown off me, and a handshake."]) }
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
                 say(:DORIAN, "smug", "Hit your mark on the left, \\PN. Try not to step on my closing monologue.")] },
      { :if  => proc { |who, _n| who == :ROOK },
        :say => [say(:ROOK, "happy", "Chat, clip this! Wait, is the stadium mic live? Hi, Mum!"),
                 ring.("Warden Rook, League Bylaw Nine prohibits live polls during coin tosses."),
                 say(:ROOK, "smug", "Relax, they're voting on \\PN's haircut, not my moveset. Mostly."),
                 ring.("Technical crew, mute lapel four! Ring the bell before I quit!")] },
      { :if  => proc { |who, _n| who == :ROMAN && chose.(:ch15_roman_deal, :backs_orin) && !Prismfall::Tallies.tessa_splits? },          # he took Orin's chair, and she's still about
        :say => [say(:TESSA, "deadpan", "Orin's box seats are empty. Guess your patron missed your big walkout."),
                 say(:ROMAN, "smug", "Good. Saves me looking up to see if he's taking notes."),
                 say(:TESSA, "neutral", "Just don't choke against \\PN. I want my rematch with the real winner."),
                 say(:ROMAN, "smug", "Buy better seats, Ferrow. You're about to miss the clinic.")] },
      { :if  => proc { |who, _n| who == :MILA && chose.(:ch8_reids_bridge, :cover, :let_cross) && !chose.(:ch10_mila_split, :stop_solis) },   # Reid's there to shout for you
        :say => [say(:MILA, "happy", "Row three, \\PN! Frostwick smuggled fourteen cowbells past security!"),
                 say(:REID, "shocked", "Fourteen?! Mina only had cardboard and duct tape at two in the morning!"),
                 say(:MILA, "smug", "Too slow, Ferrow. Try not to trip over your own shoelaces up there!"),
                 say(:REID, "happy", "Double-knotted! Come on, \\PN, shut her section up for me!")] },
      { :if  => proc { |who, _n| who == :HARLAN && chose.(:ch12_throne, :plate) },                                             # the arm's in a sling
        :say => [say(:HARLAN, "neutral", "Easy on the brass section. This arm's still arguing with the sling."),
                 ring.("Wait, Champion, the board never cleared you for a full match!"),
                 say(:HARLAN, "happy", "Then they can fine me after.")] },
      { :if  => proc { |_who, n| n == 2 && (Prismfall::FestivalWeb.draw[:foes].first(2) & [:MAREN, :DARO]).empty? },            # the front row, before the quarters
        :say => [say(:DARO, "angry", "You're taking bets in the front row while Crownhaven's pipes hiss under us?"),
                 say(:MAREN, "deadpan", "Odds on \\PN just jumped two points. Hate the roof, fine, don't hate math."),
                 say(:DARO, "neutral", "Damn vulture. Put twenty on the kid from Ferrow."),
                 say(:MAREN, "smug", "Already wrote your ticket, Daro. You're terrible at pretending.")] }
    ].freeze

    # ... says ...
    HEARD = {
      :turned_in => "you handed that survey straight to the Harbour Office", :deal => "you buried the Saltmere survey",
      :moths_them => "you let the moths out of those cages", :moths_proof => "you left the moths caged all night to follow a cart",
      :moths_told => "you went and woke Tamsin, because it was her wood", :hold_square => "you stayed in the square the night Lumen went dark",
      :rush_vault => "you ran for the vault the night Lumen went dark", :strike => "you backed the strike at Mirefen",
      :convoy => "you signed Mirefen's docks over to Zenith", :third_road => "you got Mirefen's filter towers going",
      :turn_in => "you turned your own friend in on the Ore-Bridge", :cover => "you covered for Reid on the Ore-Bridge",
      :let_cross => "you let Reid walk over to Ilana, codes and all", :vault => "you held Verdance's vault while the gates came down",
      :gates => "you held Verdance's gates and let the Plate go", :juno_call => "you let Juno call it, with Hollis standing right there",
      :astrid => "you stood with Astrid at the whale-ribs", :mediate => "you sent for Anja sooner than pick a side at the whale-ribs",
      :hollis => "you stood with Hollis at the whale-ribs", :frostwick => "you rode for Frostwick and let a Plate go",
      :stop_solis => "you stayed for the Plate, with that storm coming down on Frostwick", :reid_back => "you let Reid off once, and he turned up for Frostwick",
      :kyogre_sea => "you had the sea wall opened for Kyogre", :kyogre_sleep => "you had Kyogre put back under the ice",
      :kyogre_stay => "you sat with Kyogre until it was ready to go", :air_all => "you had Mila read Reid's name out to the whole country",
      :air_spare => "you had Mila stop her broadcast one page short", :air_mila => "you left it to Mila what went out on the air",
      :named_twice => "you gave Reid's name to Kaito, and then to everybody with a radio", :hid_page => "you've covered for Reid twice now",
      :for_harlan => "you went for Harlan when the throne came down",
      :for_plate => "you went for the Plate when the throne came down", :for_zygarde => "you went right past Harlan to get to Zygarde",
      :roman_clean => "Roman turned Orin down because of you", :roman_gone => "Roman took Orin's chair after he'd had a look at you",
      :held_line => "you held the sled line on the Glass Dunes", :ceasefire => "you got two armies to put their spears down",
      :vex_no => "you kept saying no to Vex", :storm_logs => "you found every one of Old Bram's logs", :poachers => "you broke up that poaching run on Mill Quay",
      :cliff_nest => "you fought a Kilowattrel off somebody else's nest", :sled_pack => "you dug Frostwick's lost Snom out of the snow",
      :banner => "you rode guard on the Bone-Carters' sleds", :moth_nests => "you walked Tamsin's broods home along the lanterns",
      :maren_scout => "you laid out her lookout in the salt tunnels", :octave_four => "you've been going round the country to hear the Octave sing",
      :sigrun_won => "you put a mark on Sigrun's dragon", :stone_won => "you and Kaito flattened Magnus and Bastian in one go",
      :nyx_won => "you kept your feet when the lamps went out in Mirefen", :zygarde_won => "you stopped Zygarde on the bridge at Skyreach",
      :towns_first => "you always end up standing with whoever lives there", :plates_first => "it's the Plate with you, every time",
      :creatures => "you go to the Pokémon first, every time", :asks_them => "you keep asking people what they'd like done",
      :by_the_book => "you go by the book, even when it costs you", :sold_twice => "you shook hands with the dockers in Saltmere and sold the ones in Mirefen",
      :signed_twice => "you've signed for two towns you don't live in", :for_reid => "you'll lie for a friend and sign away a clinic",
      :man_down => "you go to whoever's on the floor", :stayed_put => "you stay with the crowd, every time", :dark_twice => "Lumen's gone dark twice with you in it",
      :which_way => "it's the Plate or a person, and you've picked the Plate twice", :no_side => "you won't pick a side",
      :both_faces => "you were with the dockers one month and with Hollis the next", :two_masters => "you stood up to Hollis in Verdance and stood next to him in the snow",
      :second_chances => "you keep giving people another go", :stood_with => "half the country got out of bed for you that night in Underveil",
      :let_them_go => "you're very good at letting people go", :good_neighbour => "you did every odd job in Saltmere and never sent a bill"
    }.freeze

    module_function

    w = {}
    l = lambda { |who, *pairs| pairs.map { |e, t| say(who, e, t) } }
    add = lambda { |who, key, *pairs| (w[who] ||= {})[key] = l.call(who, *pairs) }

    #--- the Wardens -------------------------------------------------------------------------------------------------------------
    add.(:DORIAN, :hello, ["happy", "Darling! A real stage. Do you know how long I've waited for a real stage?"], ["smug", "Try to lose in the light, would you? People have paid."])
    add.(:DORIAN, :turned_in, ["neutral", "You took that survey to the Harbour Office. Very proper. Saltmere hasn't had a quiet dinner since."], ["smug", "I've written a play about it. You're in it. You're not the hero."])
    add.(:DORIAN, :deal, ["deadpan", "A little bird told me about your arrangement with Hask. On my docks. Without inviting me."], ["smug", "I'm wounded. Let's begin."])
    add.(:DORIAN, :nickit, ["happy", "You caught my pie thief! The whole chorus was living on crusts!"], ["smug", "They're all here. They've eaten. They're going to be so loud."])
    add.(:DORIAN, :salt_pans, ["happy", "You got the salt pans running. Do you know what a matinee is like without salted nuts? Silent, darling. Silent."], ["smug", "Shall we?"])
    add.(:DORIAN, :octave_four, ["happy", "You've been going about the country listening to people sing. Nobody does that. I adore it."], ["smug", "Now it's my turn, and I'm louder."])
    add.(:DORIAN, :good_neighbour, ["happy", "The sheep, the pie thief, the salt pans, the moths. You did all the little parts, darling. Nobody does the little parts."], ["neutral", "Let me give you a big one."])
    add.(:DORIAN, :beaten, ["happy", "Oh, that was a lovely death. Go on, go on, there's another act."])
    add.(:DORIAN, :beaten_cold, ["neutral", "Hm. The villain loses in the first act. I'd have written that differently."])
    add.(:DORIAN, :crowned, ["sad", "And curtain. ...Well? Bow, darling. It's yours."])
    add.(:DORIAN, :crowned_cold, ["deadpan", "They're standing for you. They're quite right. I'd like it noted that I'm clapping very slowly."])

    add.(:TAMSIN, :hello, ["panic", "Oh! It's you. Right. Yes. Of course it's you."], ["neutral", "I'm much better when I'm fighting. You'll see."])
    add.(:TAMSIN, :moths_them, ["happy", "The rude one still comes to my window. You let it out of that cage, and it's never once said thank you."], ["neutral", "So I'm saying it. Thank you. Right. Sorry about this."])
    add.(:TAMSIN, :moths_proof, ["sad", "The five still don't fly. You knew they were in there, and you left them till morning."], ["angry", "I know it was for four other woods. I know that. I'm still cross. Sorry. No, I'm not sorry."])
    add.(:TAMSIN, :moths_told, ["neutral", "The cages. You could've just done it, and you came and got me."], ["happy", "So I've come and got you. I think that's how it works."])
    add.(:TAMSIN, :vault, ["sad", "They walked into my town at sunrise and took our Plate. They gave me a receipt."], ["neutral", "And then you went and stood in front of Juno's. I wanted to say thank you. I also want to win. Is that all right?"])
    add.(:TAMSIN, :moth_nests, ["happy", "You walked my three broods home along the lanterns. I named one after you. It bumps into things."], ["neutral", "Shall we?"])
    add.(:TAMSIN, :wagon, ["panic", "That dye wagon at the ford. It was one of my webs it was stuck in. I never owned up. You got it out."], ["neutral", "I feel much better now. Let's fight."])
    add.(:TAMSIN, :beaten, ["happy", "Right! Yes. Well done. Sorry. Well done!"])
    add.(:TAMSIN, :beaten_cold, ["neutral", "You won. I'm still cross, though. I just wanted you to know it's separate."])
    add.(:TAMSIN, :crowned, ["crying", "I got to the final. I got to the FINAL. Oh, you won, sorry, congratulations!"])
    add.(:TAMSIN, :crowned_cold, ["sad", "I got all the way to the final being cross with you. I didn't know I could do anything for that long."])

    add.(:MARISOL, :hello, ["happy", "Look at this place! Not a drop of water in it. We'll fix that."], ["smug", "Deep breath, kid."])
    add.(:MARISOL, :turned_in, ["angry", "You handed that survey over, and it walked them up the coast to my front door. They dug our Plate out from under the quay."], ["neutral", "I'm not going to shout. I'm going to do this instead."])
    add.(:MARISOL, :deal, ["happy", "That survey you buried in Saltmere had my town on it. They never did find out where to dig."], ["smug", "Doesn't get you a free swim."])
    add.(:MARISOL, :kyogre_sea, ["happy", "Something went past Ebbmouth one night that was longer than my pier. The whole town came out in its nightshirts."], ["smug", "They tell me that was you, letting it out. Best night we've had in years. In you get."])
    add.(:MARISOL, :poachers, ["happy", "You broke up that poaching run on my quay and never left a name. I had to hear it from the Watch."], ["smug", "So. Hello. Now hold your breath."])
    add.(:MARISOL, :storm_logs, ["neutral", "You brought Old Bram's logs in, all four. My gran sailed with Bram."], ["smug", "That's the nice bit over."])
    add.(:MARISOL, :salt_pans, ["happy", "You got the salt pans running. That's half my town's wages, that salt."], ["smug", "The other half's on me today."])
    add.(:MARISOL, :cache, ["neutral", "There was a strongbox out on the Saltings, and you had the Harbour Office's key to it. Funny, that."], ["smug", "I'm not asking. I'm just going to hold you under a bit."])
    add.(:MARISOL, :cable, ["happy", "You got the quay's lights back on. I was upstairs with a candle, swearing."], ["smug", "Come on, then, bright spark."])
    add.(:MARISOL, :sold_twice, ["angry", "You shook hands with our lot in Saltmere, and then you signed Mirefen's docks away. Same hand."], ["neutral", "In you get. It's cold."])
    add.(:MARISOL, :beaten, ["happy", "Ha! Knocked flat. Go on, tide's with you."])
    add.(:MARISOL, :beaten_cold, ["neutral", "Fine. Tide goes out. It comes back in, too. Remember that."])
    add.(:MARISOL, :crowned, ["happy", "Would you listen to them! Go on, kid, wave. You earned the noise."])
    add.(:MARISOL, :crowned_cold, ["neutral", "You won it straight. I'll say that at home, and I'll say the other thing as well."])

    add.(:ROOK, :hello, ["happy", "There they are! Chat, say hi! Chat says you're going down in three!"], ["smug", "Chat's wrong a lot. Not about this."])
    add.(:ROOK, :hold_square, ["neutral", "The night the lights went out, everybody wanted to run for the vault. You stayed up in my square till my people were safe."], ["happy", "I never said thank you. This is me saying it, so I'm not going to go easy."])
    add.(:ROOK, :rush_vault, ["neutral", "You and me in that vault, in the dark. We were good, weren't we? They still got away, but we were good."], ["happy", "Let's see how good, then."])
    add.(:ROOK, :strike, ["neutral", "That barge I sent to Mirefen came back empty. You were standing on the dock. I had to get up in my own square and say so."], ["deadpan", "I've turned the stream off for this one."])
    add.(:ROOK, :third_road, ["neutral", "You cleaned up Mirefen's water. What you cleaned out of it was going in my streetlamps."], ["deadpan", "I'd probably have said yes. It'd have been nice if somebody'd rung."])
    add.(:ROOK, :dark_twice, ["angry", "We went down that vault together and lost the lights. Then my barge came back from Mirefen empty, and that was you as well."], ["neutral", "Twice. I kept telling chat it was bad luck."])
    add.(:ROOK, :convoy, ["happy", "That barge you waved through at Mirefen lit one whole street. They've all got each other's kids round for tea."], ["smug", "They made me a banner. It just says STREET. Let's go!"])
    add.(:ROOK, :air_all, ["neutral", "After that broadcast somebody painted a word on Mina's door. I was out there with a bucket till two in the morning."], ["deadpan", "You didn't hold the brush. I know. I'm still not feeling very nice."])
    add.(:ROOK, :air_spare, ["neutral", "I know what's on the page Mila wouldn't read. My whole city asks me, every day, and I look at them and say I don't."], ["deadpan", "I never used to lie to them. So this'll feel good."])
    add.(:ROOK, :air_mila, ["happy", "After Mila said that about the seat, people started leaving things outside Mina's door for Reid! Socks, mostly. And a pie!"], ["smug", "I'd gone round with a bucket, and nobody needed one. I'm in a great mood. Bad luck!"])
    add.(:ROOK, :vex_lumen, ["sad", "Somebody went back into the vault, after. Took the Lowlight clinic's winter money. I still don't know who."], ["neutral", "So if I win, the purse goes to Lowlight. Sorry about this."])
    add.(:ROOK, :moths_proof, ["happy", "One night's wait, and Tessa's map gave us four more woods! We got every cage open! Chat cried!"], ["smug", "I didn't. I had something in my eye. Come on."])
    add.(:ROOK, :arcade, ["happy", "You talked three Rotoms out of my arcade, and one of them still asks after you. It does your walk."], ["smug", "It does you losing, too. Watch."])
    add.(:ROOK, :cable, ["happy", "You fixed Ebbmouth's breaker by hitting it. I teach a class on why you shouldn't do that."], ["smug", "You're in the slides."])
    add.(:ROOK, :stayed_put, ["happy", "Lumen, then Frostwick. Every time there's a crowd to look after, there you are, looking after it."], ["smug", "Who looks after you? Not me. Not today."])
    add.(:ROOK, :beaten, ["happy", "Chat! CHAT! Did you see that? Don't clip it! ...Go and win, will you?"])
    add.(:ROOK, :beaten_cold, ["neutral", "Yeah. Okay. Good match. I'm going to go and sit somewhere with the lights on."])
    add.(:ROOK, :crowned, ["happy", "Lumen's own! I'm telling everyone you're Lumen's own. You can't stop me."])
    add.(:ROOK, :crowned_cold, ["neutral", "You won it. When you're Champion, there's a street in Lumen I'd like you to look at. It's dark, so bring a torch."])

    add.(:SAHAR, :hello, ["neutral", "I don't usually leave the site. I brushed off a mural last week with this exact scene in it."], ["smug", "It doesn't say who wins. That's the trouble with murals."])
    add.(:SAHAR, :mediate, ["neutral", "Two shield walls at a border, and you sent for a referee. I've spent thirty years digging up people who tried that."], ["happy", "You're the first one I've met who was still standing. Let's see."])
    add.(:SAHAR, :banner, ["happy", "You rode with the Bone-Carters, and they gave you the banner. They don't give it. They've never given it."], ["neutral", "I'd like to know what they saw."])
    add.(:SAHAR, :met_sahar, ["happy", "You saw me copying that mill-stone in Ebbmouth, and you never told a soul. You're in the acknowledgements."], ["smug", "It's a very short page. Shall we?"])
    add.(:SAHAR, :juno_call, ["neutral", "You asked a girl on her first day what she'd like done with a Plate. I wrote down the date."], ["smug", "Let's give them another one."])
    add.(:SAHAR, :wagon, ["happy", "The indigo you got out of the ford was for my murals. It came dry. It never comes dry."], ["neutral", "Come on, then."])
    add.(:SAHAR, :towns_first, ["neutral", "The docks, Verdance, the whale-ribs. Every time, you went and stood with whoever lived there."], ["smug", "Somebody ought to write that down. I thought I'd come and check it first."])
    add.(:SAHAR, :asks_them, ["neutral", "Tamsin's moths, then Juno's Plate. You could've settled both, and you went and asked whose they were."], ["happy", "I've dug up nine kings. Not one of them ever asked."])
    add.(:SAHAR, :beaten, ["happy", "Good. I'll put a date on it."])
    add.(:SAHAR, :beaten_cold, ["neutral", "I see. I'll leave it in. You always leave it in, even the parts you'd rather not find."])
    add.(:SAHAR, :crowned, ["happy", "In three hundred years somebody will brush the sand off this. I hope I spelled your name right."])
    add.(:SAHAR, :crowned_cold, ["neutral", "You'll be on a wall one day. I'll see to it that it's a fair likeness. All of it."])

    add.(:CORVIN, :hello, ["deadpan", "This is my holiday. I'd like that noted. This is what I do on my holiday."], ["neutral", "Try not to need a doctor."])
    add.(:CORVIN, :third_road, ["neutral", "Two factions screaming on my porch, and you went and fixed the water."], ["happy", "I've thought about that more than I'd like. Well. Come on, then."])
    add.(:CORVIN, :strike, ["deadpan", "You shut my docks. I agreed with every word of it, and I ran out of gauze on the Thursday."], ["neutral", "You can agree with somebody and still want to hit them."])
    add.(:CORVIN, :convoy, ["deadpan", "You signed the docks over, and they had my water clean in an hour. Then they crated up the Plate and left."], ["neutral", "It was the tidiest thing I've ever seen. I still wash my hands when I think about it."])
    add.(:CORVIN, :vex_mirefen, ["sad", "Four crates went missing out of my back door. I halved the doses for a month. I count the shelves every night now."], ["neutral", "I'm here for the purse. It's that or sell the boat."])
    add.(:CORVIN, :vex_lumen, ["sad", "A nurse walked to me from Lumen. Somebody had taken her clinic's winter money. Forty children's coats."], ["neutral", "I don't have forty coats. I looked. So I'm here for the purse."])
    add.(:CORVIN, :filters, ["happy", "The filters you unblocked are still running. I had a whole week with nobody coughing. I didn't know what to do with myself."], ["smug", "So I trained."])
    add.(:CORVIN, :for_reid, ["neutral", "You'd stand on a bridge and lie for a friend. I understand that. Mirefen you signed away before lunch."], ["deadpan", "Hold still. This might sting."])
    add.(:CORVIN, :beaten, ["deadpan", "You'll live. So will I, apparently. Drink some water."])
    add.(:CORVIN, :beaten_cold, ["deadpan", "Well. I don't feel better. They always tell you you'll feel better."])
    add.(:CORVIN, :crowned, ["happy", "Congratulations. Now sit down before you fall down. Doctor's orders."])
    add.(:CORVIN, :crowned_cold, ["neutral", "You won. If you ever cough, you can still come to me. I want you to know how much that annoys me."])

    add.(:BRANN, :hello, ["neutral", "Hm. Bright in here."], ["happy", "Let's see what you've been hammered into."])
    add.(:BRANN, :reid_back, ["neutral", "Boy cracks on a bridge, and you put him back in the fire instead of on the scrap heap. He held."], ["happy", "I don't meet many smiths."])
    add.(:BRANN, :ceasefire, ["neutral", "I walked out between two armies with nothing in my hands. I only did it because your banner was up."], ["happy", "Let's see what you do when I'm carrying something."])
    add.(:BRANN, :vex_cinder, ["sad", "There was a row of lodgings by my south gate. Burned the one night nobody walked the road."], ["neutral", "I've been building it back. The purse would buy the roof. That's all this is."])
    add.(:BRANN, :man_down, ["neutral", "Reid on the bridge. Harlan under the arch. Whoever's on the floor, that's where you go."], ["happy", "I've picked things up off floors all my life. Let's see your grip."])
    add.(:BRANN, :second_chances, ["happy", "A cracked boy and two armies, and you didn't throw out any of them."], ["neutral", "Now me. Don't hold back on account of the grey hair."])
    add.(:BRANN, :stood_with, ["neutral", "That night in Underveil I asked everybody I could think of. It was you they came for. Dockers. Bakers. A grandmother."], ["happy", "I'm no good at telling people things. So I entered."])
    add.(:BRANN, :beaten, ["happy", "Ha! Rings true. Go on."])
    add.(:BRANN, :beaten_cold, ["neutral", "Hm. Good steel. I never said it wasn't good steel."])
    add.(:BRANN, :crowned, ["happy", "That's good steel, that is. I said so in Cindervault. Somebody remember I said so."])
    add.(:BRANN, :crowned_cold, ["neutral", "You won. Come by the forge when you've thought about it. I'll leave the door open. Not wide."])

    add.(:KAITO, :hello, ["happy", "No pit. No rope. No roof. I don't trust it."], ["neutral", "A fist is a promise. Here's mine."])
    add.(:KAITO, :turn_in, ["neutral", "You called my lanterns down on that bridge. He was your friend, and you told the truth anyway. I couldn't have done it."], ["happy", "I'd like to fight somebody who could."])
    add.(:KAITO, :let_cross, ["angry", "They came down my shaft with the right codes. Three generations, and nobody ever got in. You watched those codes walk off a bridge."], ["neutral", "Put your hands up."])
    add.(:KAITO, :for_harlan, ["neutral", "There was a Plate on the floor and the roof coming in, and you went to the man. I've bled next to that man."], ["happy", "So I came to shake your hand. Hard. For about ten minutes."])
    add.(:KAITO, :by_the_book, ["neutral", "Saltmere, and then the bridge. You go by the book, even when it costs you."], ["happy", "There's no book for this next bit."])
    add.(:KAITO, :man_down, ["neutral", "First Reid, then Harlan. Somebody goes down, and you're there. That's the only thing I ever try to teach."], ["happy", "Let's see who picks you up."])
    add.(:KAITO, :stone_won, ["happy", "You and me against those two rock-heads! Best night of my year!"], ["smug", "I've been wondering ever since which one of us was carrying it."])
    add.(:KAITO, :stone_lost, ["neutral", "You and me against those two, and we went over like a wet wall. I hear about it every week. From both of them."], ["happy", "So I need to win one. Sorry. It's got to be this one."])
    add.(:KAITO, :beaten, ["happy", "HA! Look at that, I can't feel my hands! Go and win it!"])
    add.(:KAITO, :beaten_cold, ["neutral", "You hit clean. I'll give you that. It's all I'll give you."])
    add.(:KAITO, :crowned, ["happy", "That's how you keep a promise! Somebody lift them up! I can't, I've got no arms left!"])
    add.(:KAITO, :crowned_cold, ["neutral", "Champion. Come down to the pit some time. My miners have questions. You'll want to stand up for it."])

    add.(:ANJA, :hello, ["deadpan", "It's warm in here. Everyone's so pleased about how warm it is."], ["neutral", "Let's be quick."])
    add.(:ANJA, :astrid, ["neutral", "Astrid tells everybody you stood with her at the ribs. I'd have liked one person that day who wasn't standing with somebody."], ["deadpan", "Never mind. Stand there. That's fine."])
    add.(:ANJA, :mediate, ["neutral", "You asked for me, at the ribs. People don't ask for me. They shout, and then I turn up."], ["happy", "I've been in a good mood about it since. I'm still going to freeze you."])
    add.(:ANJA, :hollis, ["neutral", "You stood with Hollis at the ribs. He was very polite when he shut that road. My people would have walked out on it."], ["deadpan", "I don't shout. Ask anyone. I count, and then I do this."])
    add.(:ANJA, :frostwick, ["neutral", "I'd already written Frostwick down. All of it. Then you rode up there, and I had to go and rub it out."], ["happy", "I've never been so happy to waste ink."])
    add.(:ANJA, :kyogre_sea, ["sad", "That sea wall was older than Rimeholt. You asked, so I opened it, and now I'm Warden of a town with no harbour."], ["deadpan", "The little ones waved at it. I've decided I'm allowed to be angry anyway."])
    add.(:ANJA, :kyogre_sleep, ["neutral", "You had me ice it back over. The night we left, I went and stood on top. It turned over."], ["neutral", "I'd do it again. I wanted to tell the only other person who would."])
    add.(:ANJA, :kyogre_stay, ["deadpan", "You sat with it till it left. Then it came back, every evening, and nobody'd put a boat out. We live on fish."], ["neutral", "I'm sure it was very peaceful. Let's be quick."])
    add.(:ANJA, :anja_won, ["smug", "Duneholt. No shade, no snow, and you beat me while I was melting."], ["neutral", "I've brought my own ice this time."])
    add.(:ANJA, :anja_lost, ["smug", "Duneholt. You lost to half a puddle."], ["neutral", "This is the other half."])
    add.(:ANJA, :beaten, ["neutral", "Good. That was good. Go on, you're letting the heat in."])
    add.(:ANJA, :beaten_cold, ["deadpan", "One loss. I'll put it with the others. It isn't the biggest."])
    add.(:ANJA, :crowned, ["happy", "I'll write it down. One Champion. I'll only have to count that once."])
    add.(:ANJA, :crowned_cold, ["neutral", "Champion. All right. Thirty-nine people from Rimeholt will want to know what you're going to do about it."])

    add.(:ODESSA, :hello, ["happy", "Low ceiling! Never mind. We'll go through it."], ["smug", "Hold onto something. No, really."])
    add.(:ODESSA, :strike, ["neutral", "Lumen's masts were dark for weeks after that strike you backed. I land there. At night. With other people's children on board."], ["smug", "So I've had a lot of practice at hitting things I can't see."])
    add.(:ODESSA, :third_road, ["neutral", "After you'd been to Mirefen there was nothing for Lumen's lamps. I put a full clipper down by torchlight. Twice."], ["smug", "Lovely clean water, I hear. Hold onto something."])
    add.(:ODESSA, :roman_gone, ["sad", "Roman cleared three piers for me once, before breakfast. Then Orin made him an offer, and he took a good look at you, and he said yes."], ["neutral", "I'd got used to him. Let's go."])
    add.(:ODESSA, :vex_skyreach, ["sad", "Somebody gave them a name. One of my couriers. She had a girl waiting for her in Lucent."], ["neutral", "She got home. It took her six weeks. The purse is hers if I win it. Let's go."])
    add.(:ODESSA, :cliff_nest, ["happy", "There's a ledge at Gullcry with chicks on it, because you saw that bird off. I fly past every week to count them."], ["smug", "They've all got better manners than you're about to see."])
    add.(:ODESSA, :zygarde_won, ["happy", "You stopped Zygarde on my bridge! There's still a bite out of the rail! I've put a plaque on it!"], ["smug", "Let's see if you'd do it in a crosswind."])
    add.(:ODESSA, :met_odessa, ["happy", "It's the one with a face for letters! From the docks at Ebbmouth!"], ["smug", "There's one for you today. It says you lose. I wrote it myself."])
    add.(:ODESSA, :beaten, ["happy", "Whoo! All right! That's one way to land!"])
    add.(:ODESSA, :beaten_cold, ["neutral", "Down I go. I've had softer landings from people I liked less. Just."])
    add.(:ODESSA, :crowned, ["happy", "I'm flying this home myself. The whole coast's going to know by supper."])
    add.(:ODESSA, :crowned_cold, ["neutral", "I'll carry the news. It's my job. I'll carry it fast, and I won't make it any nicer than it is."])

    add.(:ILSA, :hello, ["neutral", "I've read everything written about you. It took an afternoon. They keep getting your hair wrong."], ["smug", "I prefer to check a source in person."])
    add.(:ILSA, :for_harlan, ["neutral", "You went to Harlan, and my Plate went into the Director's furnace. I told you I'd have made the same mistake."], ["angry", "I find I'm still furious. It's very interesting. Let's begin."])
    add.(:ILSA, :for_plate, ["neutral", "You brought me my Plate. I've not put it down since, not even to sleep."], ["sad", "I'm going to put it down now, for an hour. I'd only do that in front of you."])
    add.(:ILSA, :for_zygarde, ["neutral", "You went past a man and a Plate to get to it. I went up there to shout at you, and it was asleep on the end of his bed."], ["smug", "So I never got to shout. I've been saving it."])
    add.(:ILSA, :frostwick, ["neutral", "You let a Plate go to save a town. I wrote you a very stern letter. I never sent it."], ["smug", "This is more direct."])
    add.(:ILSA, :stop_solis, ["neutral", "You had one hour, and you gave it to the Plate under the ice, and not to the town on the hill."], ["sad", "It was the right sum. I've checked it over and over. I keep hoping I'll find a mistake."])
    add.(:ILSA, :rush_vault, ["neutral", "The night Lumen went dark, you went straight for the vault. I'd have done the same."], ["smug", "That isn't a compliment. It's an observation."])
    add.(:ILSA, :vex_skyreach, ["sad", "There's a girl who lights the lamps on my bridge. Somebody gave her mother's name away, and it was six weeks before she came home."], ["neutral", "The purse is for the girl. I thought I should say so, for the record."])
    add.(:ILSA, :met_ilsa, ["happy", "It's you. The quiet one, from the concourse in Lumen."], ["smug", "You aren't quiet anymore. I could hear you from the tunnel."])
    add.(:ILSA, :plates_first, ["neutral", "Lumen, Verdance, the lake. Each time there were people on one side and a Plate on the other, and each time you went to the Plate."], ["neutral", "I was just the same at your age. I'm not sure it's a compliment."])
    add.(:ILSA, :beaten, ["neutral", "Noted. In ink."])
    add.(:ILSA, :beaten_cold, ["neutral", "You were better than I was. That's a separate matter from whether you were right."])
    add.(:ILSA, :crowned, ["happy", "They'll set this as an exam question. I'll see to it personally."])
    add.(:ILSA, :crowned_cold, ["serious", "Champion. I shall write it down exactly as it happened. You may not enjoy reading it."])

    add.(:BASTIAN, :hello, ["happy", "Lovely weather for it. I assume. Is there weather? I've not been up in a while."], ["neutral", "Come on, child. Let's have a look at you."])
    add.(:BASTIAN, :vault, ["neutral", "You put your back against a vault door in Verdance, and you didn't move. That's most of what I know how to do."], ["happy", "Let's see who moves."])
    add.(:BASTIAN, :kyogre_sleep, ["neutral", "You put that sea god back where it was sleeping. Quite right. You don't open a seam and walk off."], ["happy", "Now, then. Say it again, I'm deaf on that side. Are we starting?"])
    add.(:BASTIAN, :asks_them, ["happy", "I hear you stop and ask folk what they'd like. Tamsin. Little Juno. I always ask, too. I just can't hear the answer."], ["neutral", "So shout, if it hurts."])
    add.(:BASTIAN, :stone_won, ["happy", "You and Kaito gave Magnus and me a proper hiding in that yard. He's still sulking. I had a grand time."], ["smug", "I'd like it back, though."])
    add.(:BASTIAN, :stone_lost, ["happy", "We flattened you, Magnus and me, in Ironreach! He's got it down as a triumph of engineering."], ["smug", "It was the rock. It's always the rock."])
    add.(:BASTIAN, :met_bastian, ["happy", "Briarwick! You asked me what the roots were growing round, and I never did tell you."], ["smug", "Win, and I will."])
    add.(:BASTIAN, :plates_first, ["neutral", "I'm told you always look after the stone first. Lumen, Verdance, the lake. I'm fond of stone."], ["neutral", "I had a wife who used to say that about me. She wasn't being kind."])
    add.(:BASTIAN, :beaten, ["happy", "Down I go. Lovely. Somebody help me up in a minute, no hurry."])
    add.(:BASTIAN, :beaten_cold, ["neutral", "Well, that's me told. I'd still have liked it to be somebody else. Off you go."])
    add.(:BASTIAN, :crowned, ["happy", "Would you look at that. I'll tell them at home. They won't let me finish."])
    add.(:BASTIAN, :crowned_cold, ["neutral", "You've won, so you'll have to be good at it now. That's the trouble with winning. Give me a hand up."])

    add.(:YSOLDE, :hello, ["neutral", "I lit a candle for each of you this morning. It isn't an omen. I just like them."], ["neutral", "Shall we?"])
    add.(:YSOLDE, :kyogre_stay, ["happy", "They say it was frightened, and you sat down beside it until it was ready. You didn't do anything. You only stayed."], ["neutral", "That's my whole job. Hardly anybody can. Let me see your hands."])
    add.(:YSOLDE, :let_cross, ["neutral", "You let your friend walk away, and you didn't call after him. People think that's cold."], ["sad", "I sit with people who are leaving. It's the hardest thing there is. Come here."])
    add.(:YSOLDE, :stop_solis, ["sad", "You stayed under the ice while a storm came down on that town. Mila told me how quiet you were."], ["neutral", "I wondered what you were listening to. Begin."])
    add.(:YSOLDE, :vex_mirefen, ["sad", "Somebody emptied Corvin's shelves. He sent me the ones who couldn't manage on half. I had them on the floor for a month."], ["neutral", "They're all right. I want the purse for beds. I don't like asking for things, so I'm fighting for it."])
    add.(:YSOLDE, :asks_them, ["neutral", "You asked Tamsin, and you asked Juno, and then you waited for them to answer. The waiting's the hard part."], ["neutral", "Take your time. Whenever you're ready."])
    add.(:YSOLDE, :let_them_go, ["sad", "First your friend, on that bridge. Then a whole town. You're very good at letting go. I wonder who taught you."], ["neutral", "I'd like to see what you hold on to."])
    add.(:YSOLDE, :second_chances, ["happy", "You keep giving people back. A boy, two armies. In my work I don't see that very often."], ["neutral", "Let me see your hands. ...Good. Begin."])
    add.(:YSOLDE, :met_ysolde, ["happy", "You walked past my candle in Saltmere, once, and you didn't blow it out. Most people do."], ["neutral", "I lit it for you this morning. Don't read too much into that."])
    add.(:YSOLDE, :beaten, ["neutral", "There. That didn't hurt. Go on, they're waiting for you."])
    add.(:YSOLDE, :beaten_cold, ["sad", "I thought I'd put it down, if I lost. I haven't. I'll carry it a bit longer."])
    add.(:YSOLDE, :crowned, ["happy", "I'll leave your candle burning, if that's all right. I'd like to see how long you last."])
    add.(:YSOLDE, :crowned_cold, ["neutral", "You've won, and everybody's shouting. When it goes quiet, you'll think of it. I'm sorry. I always do."])

    add.(:MAGNUS, :hello, ["deadpan", "We are eleven seconds behind schedule. That's not my doing."], ["smug", "Let's make it up."])
    add.(:MAGNUS, :roman_clean, ["neutral", "Roman turned down a very generous offer because you'd beaten him fairly. I've seen the figures. It makes no sense at all."], ["smug", "I had to come and find out what I'm missing."])
    add.(:MAGNUS, :roman_gone, ["angry", "You came through my foundry floor, and me, in front of forty apprentices. I've had the dent measured."], ["deadpan", "It's a very good likeness."])
    add.(:MAGNUS, :for_plate, ["neutral", "The roof was coming down and three people were shouting, and you picked up the one thing that couldn't move by itself."], ["smug", "I'm told that was cold. I'd call it prompt. Begin."])
    add.(:MAGNUS, :stone_won, ["angry", "Four minutes and nine seconds. That's how long it took you and that brawler to embarrass me in front of Bastian."], ["smug", "I've made adjustments."])
    add.(:MAGNUS, :stone_lost, ["smug", "You couldn't dent the prototypes in Ironreach. Those were the ones with the mistakes in."], ["deadpan", "These are the others."])
    add.(:MAGNUS, :met_magnus, ["neutral", "The Spire District. You were counting my rivets. How many did you get to?"], ["smug", "Wrong. Let's begin."])
    add.(:MAGNUS, :beaten, ["deadpan", "Hmph. Within tolerance. Yours, not mine."])
    add.(:MAGNUS, :beaten_cold, ["angry", "Again. In public. I want it on record that the floor isn't level."])
    add.(:MAGNUS, :crowned, ["neutral", "...I'd like the measurements. Of all of it. I'd like to know exactly how that was done."])
    add.(:MAGNUS, :crowned_cold, ["deadpan", "I've lost to you in front of the entire continent. There is, at least, nobody left to tell."])

    add.(:NYX, :hello, ["smug", "Daylight. How awful. Does it always do that?"], ["neutral", "Everything has a price, darling. Today's is me."])
    add.(:NYX, :cover, ["smug", "You looked a very clever girl in the eye and lied to her for a friend. I heard it was beautiful."], ["neutral", "I'd have given you a job. Let's see what you'd have cost me."])
    add.(:NYX, :convoy, ["neutral", "You signed Mirefen's docks away from up there, darling. Things fall, you know. Everything you drop lands on us."], ["smug", "Mind your head."])
    add.(:NYX, :roman_clean, ["smug", "Roman was offered a throne, and he said he'd rather win it off you. I nearly wept. It's terrible for business."], ["neutral", "Let's see what he's waiting for."])
    add.(:NYX, :vex_no, ["smug", "Vex talks, in that cell. He says he kept offering you money and you kept saying no. He finds it very upsetting."], ["neutral", "So do I. What is it you want, then?"])
    add.(:NYX, :cache, ["smug", "There was a wreckers' box out on the Saltings. I'd had my eye on it for years. You just used the key."], ["neutral", "The key, darling. It never crossed my mind."])
    add.(:NYX, :nyx_won, ["smug", "I put out every lamp in Mirefen, and you still found your feet. I've been dining out on it."], ["neutral", "Lights on, this time. I want to see your face."])
    add.(:NYX, :nyx_lost, ["neutral", "Mirefen. You kept looking up for the lamps, love."], ["smug", "There are four hundred of them in here. It won't help."])
    add.(:NYX, :by_the_book, ["deadpan", "Twice now you've had a secret in your hand, darling. Twice you've run and told a grown-up."], ["neutral", "We don't have many rules in Nadir. That's the one."])
    add.(:NYX, :both_faces, ["smug", "Maren's strike one month, Hollis's order the next. You've got two faces, and I like them both."], ["neutral", "Which one's here today?"])
    add.(:NYX, :light_fingers, ["smug", "Medicine. A name. Things go missing when you're in town. I notice, it's my trade."], ["neutral", "I'm not going to say anything. I'm going to win, and you're going to wonder."])
    add.(:NYX, :beaten, ["smug", "Mm. Worth every penny. Go on, before I change my mind."])
    add.(:NYX, :beaten_cold, ["neutral", "Well. I don't forgive things, darling, but I do pay up. Go on."])
    add.(:NYX, :crowned, ["happy", "Nadir's going to be unbearable about this. We came second! We've never come anything!"])
    add.(:NYX, :crowned_cold, ["smug", "Take the crown, darling. It's very shiny, and everybody can see where you are. I'd hate it."])

    add.(:CELESTINE, :hello, ["happy", "Little walker. You got so tall. I don't mean that kindly or unkindly, I only mean it."], ["neutral", "I can't lie, so I'll tell you now. I want to win."])
    add.(:CELESTINE, :moths_them, ["happy", "You opened a cage in Gossamer Wood, and some of them got as far as my tree. They're very small. They made it all that way."], ["neutral", "I told them I'd say hello."])
    add.(:CELESTINE, :gates, ["happy", "You kept the gates of Verdance and let the Plate go. The forest heard. It hasn't stopped talking."], ["neutral", "I'd like to hear the other side."])
    add.(:CELESTINE, :juno_call, ["happy", "You asked a girl on her very first day, and she told you, and then the whole forest stood up by itself."], ["neutral", "I tell that one every night. I'd like to see if you're as good as you are in it."])
    add.(:CELESTINE, :frostwick, ["happy", "You rode up a mountain in a storm so that a stove could stay lit. I didn't have to change a word of that one."], ["neutral", "Now for a new one."])
    add.(:CELESTINE, :vex_verdance, ["sad", "There was a boy at Verdance who watered the ferns, and they sent him away for something. He writes to me about the snow."], ["neutral", "I told him I'd win him the fare home. I can't lie, so now I have to try."])
    add.(:CELESTINE, :fair_won, ["happy", "You were the dragon, and the dragon won. The children won't play anything else now. They all want to be you."], ["smug", "So I've come to show them how it ends."])
    add.(:CELESTINE, :fair_lost, ["happy", "The children beat the dragon, and they've told everyone. When they ask me if you were really trying, I just smile."], ["neutral", "I can't lie, you see. Were you? Show me."])
    add.(:CELESTINE, :octave_all, ["happy", "All eight of them sang for you. All eight. I taught two of those."], ["neutral", "Now listen to this."])
    add.(:CELESTINE, :creatures, ["happy", "Moths, and a sea god, and poor Zygarde. Every time, you went to the one that couldn't ask you to."], ["neutral", "I tried to make a story of it. It wouldn't go. You just kept doing it."])
    add.(:CELESTINE, :beaten, ["happy", "Oh, well played. I mean it. I'd have to."])
    add.(:CELESTINE, :beaten_cold, ["neutral", "You played well. That's true, so I can say it. There's something else that's true, but you've got another match."])
    add.(:CELESTINE, :crowned, ["crying", "I'm happy for you. It's true, so I can say it. I'm so happy for you."])
    add.(:CELESTINE, :crowned_cold, ["neutral", "I'm trying to say I'm happy for you. It won't come out. I'm sorry. You did win, though."])

    add.(:SIGRUN, :hello, ["smug", "Good. A floor that won't burn. I've been looking for one."], ["neutral", "Come on. Before the young ones start roaring."])
    add.(:SIGRUN, :held_line, ["neutral", "You dug in beside me on that berm, with two armies coming, and you didn't look round once."], ["happy", "I've flown with people for twenty years who'd have looked round. Now. Me."])
    add.(:SIGRUN, :ceasefire, ["happy", "My father put his banner down on that glass because of you. I asked him why. He said his arms were tired."], ["smug", "He's in the fourth row. He's still pretending. Come here and let me knock you over."])
    add.(:SIGRUN, :for_zygarde, ["happy", "You ran straight past the Champion of Velmora to pick up his Pokémon. He told me himself. He was laughing."], ["smug", "I'd have done it. Everyone else I know would have lied about it."])
    add.(:SIGRUN, :mediate, ["neutral", "Two shield walls at the whale-ribs, and you called for a referee."], ["smug", "There isn't one here. Well, there is. She's standing well back."])
    add.(:SIGRUN, :cliff_nest, ["happy", "You fought that Kilowattrel off a ledge full of eggs. My dragon had been about to eat it. She sulked for a week."], ["smug", "She's over it. Mostly."])
    add.(:SIGRUN, :sigrun_won, ["smug", "Gullcry. You'd hardly a badge to your name, and you hurt my dragon. Nobody hurts my dragon."], ["happy", "She's asked for you. By name. Well, by growl."])
    add.(:SIGRUN, :sigrun_lost, ["neutral", "Gullcry. You hadn't a chance in the world, and you walked up to her anyway. I went home and told people."], ["smug", "Let's see if you've a chance now."])
    add.(:SIGRUN, :no_side, ["angry", "Mirefen, Rimeholt. Both times you stood in the middle and talked. The middle's where people get flattened."], ["neutral", "I've buried some very reasonable people. Pick a direction."])
    add.(:SIGRUN, :beaten, ["happy", "HA! Down! All of us! Go on, get up there, what are you waiting for?"])
    add.(:SIGRUN, :beaten_cold, ["neutral", "Hm. So you can hit something. Good. Do it more often."])
    add.(:SIGRUN, :crowned, ["happy", "Look up! I had them fly over. I thought it'd be for me. I don't even mind."])
    add.(:SIGRUN, :crowned_cold, ["neutral", "You beat me, so I'll follow you. That's how it works where I'm from. I don't have to like it."])

    #--- the road ----------------------------------------------------------------------------------------------------------------
    add.(:MAREN, :hello, ["deadpan", "I don't do arenas. The dockers drew hooks for who'd get you, and I got the short one."], ["smug", "Doesn't mean I'll go easy. There's money on this."])
    add.(:MAREN, :convoy, ["serious", "You signed my lifts over to Zenith. My people haul for half what they used to."], ["smug", "Forty of them chipped in to get me up here. I'd hate to go home with nothing to tell them."])
    add.(:MAREN, :strike, ["happy", "You stood on that lift with us with nothing in it for you, and it got you a cold and a bad name in Zenith."], ["smug", "So I owe you one. I'll pay you after."])
    add.(:MAREN, :third_road, ["neutral", "You cleaned my water, and when it was done nobody owned it. I still don't know who I'm meant to bribe."], ["smug", "I respect that. It's very confusing. Come on."])
    add.(:MAREN, :turned_in, ["neutral", "There's a dock in Saltmere where they still won't say your name. I told them I'd come and say it for them."], ["smug", "In front of everybody, mind. Come on, then."])
    add.(:MAREN, :deal, ["happy", "You kept that survey out of the Harbour Office. It was all round Nadir before your boots were dry."], ["smug", "They've bet on you. I haven't told them who you're playing."])
    add.(:MAREN, :sold_twice, ["angry", "In Saltmere you shook on it. In Mirefen you sold it. I'd told my lot your word was good. I looked a right fool."], ["serious", "So this one's not for the money."])
    add.(:MAREN, :both_faces, ["angry", "You were with us on the lift. And then you stood next to Hollis in the snow. I've had to explain you to people."], ["serious", "Explain this one yourself."])
    add.(:MAREN, :by_the_book, ["serious", "The survey, then your own friend. Anybody in a clean coat asks you a question, and you answer it."], ["deadpan", "We've got a word for that where I'm from. I'll show you instead."])
    add.(:MAREN, :maren_scout, ["neutral", "You put Corvo on his back in the salt tunnels when you'd two badges to your name. He tells it like there were nine of you."], ["smug", "I make it one. Let's see."])
    add.(:MAREN, :towns_first, ["happy", "Our docks, then Verdance, then the ribs. You keep turning up on the side with no money."], ["smug", "I've been there all my life. Budge up."])
    add.(:MAREN, :beaten, ["neutral", "Hah. Forty tickets, and I go home with a bruise. You hit honest, though. I'll tell them that much."])
    add.(:MAREN, :beaten_cold, ["serious", "You can win a fight. I never said you couldn't. It's the day after that I'd worry about."])
    add.(:MAREN, :crowned, ["happy", "The final! Me! They'll be drinking on this till spring. Go on, Champion. First round's yours."])
    add.(:MAREN, :crowned_cold, ["serious", "Champion, then. There's a stair in Nadir with four hundred steps, and every one of us'll be watching how often you come down it."])

    add.(:DARO, :hello, ["happy", "They let me in! I told them exactly what I'd do with the trophy, and they let me in."], ["smug", "So you'd better win this."])
    add.(:DARO, :rush_vault, ["angry", "Lumen. The lights went out, there was a square full of people, and you ran for the rock."], ["serious", "I've wanted to ask you about that for a long time. This is me asking."])
    add.(:DARO, :vault, ["angry", "Verdance. There's a market on fire, and you've got your back against a cupboard with a stone in it."], ["smug", "I nearly bit through a table. Let's go."])
    add.(:DARO, :gates, ["smug", "You let a Plate go to save some fruit stalls. First sensible thing I've ever seen anybody do with one."], ["happy", "Doesn't get you off, mind."])
    add.(:DARO, :strike, ["happy", "You shut a dock down! For strangers! I was so proud I set something on fire."], ["smug", "It was mine. It was fine. Come on."])
    add.(:DARO, :for_plate, ["angry", "The roof's coming in, there's a man under it, and you went for the rock."], ["serious", "I don't even like Harlan. I liked him more than that."])
    add.(:DARO, :vex_cinder, ["neutral", "There was a row of lodgings by the south gate at home. Everyone thinks it was my lot. It wasn't. I had an aunt in there."], ["serious", "She's all right. She's got a blanket. I need the purse."])
    add.(:DARO, :plates_first, ["angry", "Every time. Every single time, you look at the people, and you look at the rock, and you pick the rock."], ["serious", "I'm going to win that trophy and melt it in front of you."])
    add.(:DARO, :beaten, ["happy", "Ha! Good. Go and burn the rest of the bracket down."])
    add.(:DARO, :beaten_cold, ["angry", "Fine! FINE. I'm going to go and kick something outside. It won't be yours. Probably."])
    add.(:DARO, :crowned, ["neutral", "...I'd worked out what to say if I won. It was mostly swearing. You do one."])
    add.(:DARO, :crowned_cold, ["serious", "Look at them all, cheering. You see them? Those. Next time, go for those."])

    add.(:ASTRID, :hello, ["happy", "If the outer kingdoms are writing the new charter, let's test the champion who'll sign it!"], ["serious", "No truce flags on this floor, \\PN! Show Crownhaven what you've got!"])
    add.(:ASTRID, :astrid, ["happy", "You stood on my side of the ribs, in the snow, for nothing. Half my company's named a dog after you."], ["serious", "No truce flags on this floor, \\PN! Show them what we saw!"])
    add.(:ASTRID, :mediate, ["neutral", "I'd have had Hollis's column in the lake that day. You sent for Anja instead."], ["serious", "I've never made up my mind if I'm grateful. Let's find out!"])
    add.(:ASTRID, :hollis, ["angry", "You carried his order across my ribs. I told you to remember who you'd backed when the shelf broke."], ["serious", "It broke. Do you remember?"])
    add.(:ASTRID, :ceasefire, ["happy", "My lot and theirs, standing under one white rag, not killing each other. You did that. I've still got a corner of it."], ["serious", "It's in my pocket. It's not coming out."])
    add.(:ASTRID, :banner, ["neutral", "You rode with the Bone-Carters. They picked up eleven of mine off that sand, and never asked whose they were."], ["serious", "Right! That's said. Shields!"])
    add.(:ASTRID, :beaten, ["happy", "Ha! Good steel! Go and win it, and carry our banner up there with you!"])
    add.(:ASTRID, :beaten_cold, ["serious", "You've won the floor. You haven't won me. Isenmar has a long winter and a good memory."])
    add.(:ASTRID, :crowned, ["happy", "Isenmar! On your feet! That's how it's done, that's how you lose! ...Well fought, Champion."])
    add.(:ASTRID, :crowned_cold, ["serious", "Champion of Velmora. Then you're Champion of my side of the ribs as well. Come and see it. Bring a coat."])

    add.(:KAEL, :hello, ["neutral", "They took my coat at the door. It had knives in it. Fair enough."], ["smug", "I don't need the coat."])
    add.(:KAEL, :held_line, ["neutral", "You stopped my column on open glass with nobody behind you but nurses. I've had to write reports about it."], ["smug", "I'd like to file a correction."])
    add.(:KAEL, :ceasefire, ["neutral", "I got to send everybody home. All of them. I'd already written the letters."], ["serious", "I burned those letters. I've been in a good mood ever since. It won't help you."])
    add.(:KAEL, :astrid, ["neutral", "You stood with Captain Astrid at the whale-ribs. I've lost two brothers to that woman's shields."], ["smug", "Nothing personal. No. Quite personal."])
    add.(:KAEL, :towns_first, ["neutral", "The docks, Verdance, the ribs. Wherever there's a line drawn, you're on the far side of it from me."], ["smug", "Here we are again."])
    add.(:KAEL, :beaten, ["neutral", "Well. I came for the food, really. Go on."])
    add.(:KAEL, :beaten_cold, ["neutral", "...Tch. Fine. I'll need a longer report."])
    add.(:KAEL, :crowned, ["happy", "Second, in the whole of Velmora. My mother's in the stands. Don't tell anyone I waved."])
    add.(:KAEL, :crowned_cold, ["neutral", "Champion. I'll salute. It's regulation. Don't read anything into it."])

    add.(:YRSA, :hello, ["deadpan", "They've given me a number. It's pinned on. I'm a Flood-Marshal, and I've got a number pinned on."], ["neutral", "Let's get it over with."])
    add.(:YRSA, :held_line, ["neutral", "My shields don't stop. That's the point of them. You stopped them."], ["serious", "I've gone over it every night. I think I've got it now."])
    add.(:YRSA, :ceasefire, ["neutral", "I stood ten feet from Kael with my shield down for an hour. He had a cough. I gave him a lozenge."], ["deadpan", "That's your fault. I had a very simple life."])
    add.(:YRSA, :hollis, ["angry", "You stood with Hollis at our ribs. I was in the second row. I had a very good view of your back."], ["neutral", "I'd rather have this side."])
    add.(:YRSA, :kyogre_sea, ["neutral", "I had eleven ships in Rimeholt harbour. Then you had the wall opened."], ["deadpan", "Nobody was aboard. I'd like to be bigger about it. I'm not."])
    add.(:YRSA, :beaten, ["neutral", "Hm. Take the number. Somebody unpin the number."])
    add.(:YRSA, :beaten_cold, ["neutral", "Shields down. That doesn't mean we're friends. It means I'm tired."])
    add.(:YRSA, :crowned, ["neutral", "...I had a good time. Don't repeat that."])
    add.(:YRSA, :crowned_cold, ["deadpan", "You've won. I'm going to stand here until they stop cheering. I've stood through worse."])

    add.(:LARCH, :hello, ["happy", "Ah! You haven't filled in your Pokédex in weeks. I get a little notification. It's very sad."], ["neutral", "I thought I'd come and see what's been keeping you."])
    add.(:LARCH, :for_zygarde, ["happy", "You picked up every single cell of it. With the roof falling in! I cried into my tide tables."], ["neutral", "I had to come and see you do something else. Purely for comparison."])
    add.(:LARCH, :kyogre_stay, ["happy", "You sat beside Kyogre for an hour, and you didn't write any of it down. As a scientist, I could weep."], ["neutral", "As a person, I thought it was lovely. Now, then."])
    add.(:LARCH, :vex_no, ["neutral", "A man came to the field station, asking what you'd say yes to. I said I'd no idea. He looked so tired."], ["happy", "I was so proud I entered a tournament. I don't know what came over me."])
    add.(:LARCH, :storm_logs, ["happy", "You brought in all four of Bram's storm-logs. Dry! I've had them read out to the whole station."], ["smug", "He was a terrible speller. Lovely man. Shall we?"])
    add.(:LARCH, :poachers, ["happy", "You broke up that poaching run at Ebbmouth. I'd been writing to them about it for six years."], ["smug", "You didn't write. I see that now."])
    add.(:LARCH, :creatures, ["happy", "The moths, and Kyogre, and Zygarde. Every time there was something else you could have saved, and you went to the Pokémon."], ["crying", "I've been doing this for thirty years, and I've never been so... No. Right. Come on. Battle."])
    add.(:LARCH, :six_early, ["happy", "They keep writing to me, you know. Wardens. 'Who is this child?' I've had to buy a second drawer."], ["smug", "I used to be rather good at this, before the paperwork."])
    add.(:LARCH, :good_neighbour, ["happy", "Wooloo, and a pie thief, and salt pans, and moths! You'd only been off the ferry a week!"], ["neutral", "I told everyone. They've stopped sitting near me at lunch."])
    add.(:LARCH, :beaten, ["happy", "Oh, very good. Oh, I'm going to feel that tomorrow. Off you go!"])
    add.(:LARCH, :beaten_cold, ["sad", "Well done, dear. Come and see me, afterwards. We'll have a talk. Not now. Afterwards."])
    add.(:LARCH, :crowned, ["crying", "I gave you five Poké Balls and a Pokédex. Five Poké Balls! Look at you!"])
    add.(:LARCH, :crowned_cold, ["neutral", "Well. You've come a long way from my station. I'd like us to work out where to, one of these days."])

    #--- your own ----------------------------------------------------------------------------------------------------------------
    add.(:JUNO, :hello, ["happy", "From Gossamer Wood's mossy paths all the way to Crownhaven's spotlights! Look at us, \\PN!"], ["neutral", "Whole orchard's watching on the crystal screens, so don't hold back a single move!"])
    add.(:JUNO, :gates, ["happy", "Every stall on the terrace! You stood at those gates, and nobody even got a scratch!"], ["neutral", "The roots have gone yellow, and I don't care. I do care. I care about both! Let's FIGHT!"])
    add.(:JUNO, :vault, ["sad", "You saved the Plate. Perrin's oven was under that arch. He stood in the road holding a tray, and he said he was fine."], ["neutral", "I said I was fine, too. I'm a bit less fine today."])
    add.(:JUNO, :juno_call, ["neutral", "I'd been Warden for about an hour, and you turned round and asked me. Nobody'd ever asked me anything. And then you waited."], ["happy", "I think about it in the bath! Okay! This one's my call as well!"])
    add.(:JUNO, :vex_verdance, ["sad", "I had to let somebody go this year. He watered the ferns. The book said it was him, and I believed the book."], ["neutral", "If I win, I'm going to go and find him and give him all of it. So I need to win. Sorry."])
    add.(:JUNO, :two_masters, ["sad", "Hollis came to take my Plate, and you stood there with me. And the next month you stood with him. I tried to be normal about it."], ["neutral", "I can't be. So."])
    add.(:JUNO, :third_road, ["happy", "You know what I tell people about you? That you fixed a swamp. Not the badges. The swamp."], ["neutral", "Today I'm fixing you. ...That came out wrong. Ready?"])
    add.(:JUNO, :moths_told, ["happy", "Tamsin told me you came and got her! For the cages! She's told me nine times! She does your knock!"], ["neutral", "Okay! Serious face. This is it. This is the face."])
    add.(:JUNO, :wooloo, ["happy", "You ran round a field after three Wooloo on your first week. I knew right then. I said so to a tree."], ["neutral", "The tree's not here, so you'll have to take my word. Ready?"])
    add.(:JUNO, :moth_nests, ["happy", "Remember walking those broods home? Half a tonne of spider-silk, and you never even complained!"], ["neutral", "I'm not going to be that nice today."])
    add.(:JUNO, :beaten, ["happy", "Ha! What a rush! Keep climbing, \\PN! I'll be screaming from the front row!"])
    add.(:JUNO, :beaten_cold, ["sad", "Okay. Okay, that's fair. I'm going to go and shout into a hedge, and then I'll come and cheer for you. I will. Give me a minute."])
    add.(:JUNO, :crowned, ["crying", "It's you! It's YOU! I'm so happy I could bite something!"])
    add.(:JUNO, :crowned_cold, ["crying", "You won, and I'm still cross, and I'm so proud of you, and I don't know what to do with my FACE."])

    add.(:REID, :hello, ["happy", "Same two rookies from Ferrow's pier. Except now all seven kingdoms are on their feet!"], ["happy", "Mina's up in row three holding a sign she painted at two in the morning. Full power, \\PN!"])
    add.(:REID, :turn_in, ["serious", "Eighteen badges on my own. Every mile of it since that bridge."], ["angry", "I know you were right. I didn't need you to be right. I needed you to be on my side. Fight me!"])
    add.(:REID, :cover, ["neutral", "You lied to Tessa's face for me. She still brings it up. I still haven't said thank you."], ["happy", "I'm no good at saying things. I'm getting pretty good at this."])
    add.(:REID, :let_cross, ["neutral", "You didn't stop me on that bridge. I was so angry with you. I wanted you to stop me."], ["serious", "I had to turn round by myself, down a mine, with the roof coming in. So try and stop me now."])
    add.(:REID, :hold_square, ["neutral", "You stayed up top with Mina, and I ran down those stairs like a hero and lost six to nothing."], ["serious", "I've had that score in my head all year. I'd like a different one."])
    add.(:REID, :rush_vault, ["sad", "You went down the vault, and I told the whole square it'd be fine. Then she walked in, and Mina watched me lose."], ["serious", "She's watching now. Row three. So."])
    add.(:REID, :strike, ["neutral", "There was a barge that was meant to light Mina's street. You were on that dock when it went home empty."], ["serious", "I know why. She still did her homework by the window for a month."])
    add.(:REID, :third_road, ["neutral", "Mirefen got its water back, and Mina's street didn't get its lamps. You were there. I'm not saying it was wrong."], ["serious", "I'm saying she's scared of the dark. Come on."])
    add.(:REID, :reid_back, ["neutral", "I said on that bridge I'd pay you back. Frostwick was me paying you back."], ["happy", "So we're square. Which means I don't have to be nice about this."])
    add.(:REID, :man_down, ["happy", "You did it again. With Harlan. Somebody's on the floor, and you just go."], ["neutral", "I've been the one on the floor. I know what that looks like from down there. Come on. Full power."])
    add.(:REID, :air_all, ["sad", "I'd been practising how to tell people. I had it nearly right."], ["angry", "Then it was on every radio in Velmora, and Mila says she asked you first. You could've rung me!"])
    add.(:REID, :air_spare, ["neutral", "Mila stopped one page short, and the whole country sat there guessing. I should've put my hand up."], ["happy", "I know it was you who told her to stop. So I owe you one, and I'm paying it here."])
    add.(:REID, :air_mila, ["happy", "Mila said my name on the radio, and then she said there's a seat for me at her gran's. All in one breath."], ["neutral", "She told me you'd left it up to her. Thanks. I'm still going to win."])
    add.(:REID, :named_twice, ["neutral", "You put Kaito's lanterns on me, on that bridge. Then you had Mila tell everybody with a radio."], ["angry", "Twice. And you never once told me first. Fight me!"])
    add.(:REID, :hid_page, ["neutral", "You lied for me on the bridge. Then there was a page about me, and you told Mila to leave it out."], ["happy", "That's twice. I'm not letting you carry a third one. Come on!"])
    add.(:REID, :beaten, ["happy", "...Heh. Still half a step faster than me."], ["happy", "Don't waste it, \\PN. Go and win it. For both of us."])
    add.(:REID, :beaten_cold, ["neutral", "...Heh. Still half a step."], ["serious", "I thought it'd feel different if I lost it standing up. It does, a bit. Go on. Go and win."])
    add.(:REID, :crowned, ["happy", "Best battle of my life! I'm not even sad. Is that weird? Go on, put your arm up. They want you to put your arm up."])
    add.(:REID, :crowned_cold, ["sad", "All that way, on my own, and it's you at the end of it. Of course it's you."], ["happy", "...I'm glad it's you. Don't make me say it twice."])

    add.(:TESSA, :hello, ["neutral", "I've got a page on you for every town, and I can't make them add up."], ["smug", "So I thought I'd try this."])
    add.(:TESSA, :cover, ["serious", "You lied to me on that bridge. To my face, with his scarf right there in the rain."], ["angry", "We started on the same road. So look at me this time."])
    add.(:TESSA, :let_cross, ["angry", "You watched him walk over to them, and you didn't say a word. I wrote that down twice."], ["serious", "So no, I'm not here for the trophy."])
    add.(:TESSA, :turn_in, ["neutral", "You told the truth on that bridge, and it cost you Reid. I was in the trees. I saw your face."], ["happy", "I never told you I saw. Right. Notebook away."])
    add.(:TESSA, :convoy, ["neutral", "I read what you signed in Mirefen. All of it, both sides. I don't think you did."], ["serious", "You should read things before you sign them. You should also duck."])
    add.(:TESSA, :signed_twice, ["serious", "Saltmere, and then Mirefen. You signed for two towns, and you don't live in either of them."], ["angry", "I walked out on you in the snow over that. I haven't changed my mind."])
    add.(:TESSA, :air_all, ["neutral", "The last page on my list was about Reid. You told Mila to read it out, and she did."], ["serious", "I cried, and then I ticked it off. It was true. Ready?"])
    add.(:TESSA, :air_spare, ["serious", "Every page on that list was true. You had Mila stop one short."], ["angry", "I know why. I'd still like to hear you say it. After this."])
    add.(:TESSA, :air_mila, ["neutral", "You let Mila do my last page her own way. 'I'm still saving him a seat.' That wasn't in my notes."], ["happy", "It was better than my notes. Don't you dare tell anyone I said that."])
    add.(:TESSA, :hid_page, ["serious", "You lied to me about him on the bridge. Then I wrote it down, and you had Mila skip the page."], ["angry", "I wrote that page. I know exactly what you left out."])
    add.(:TESSA, :moths_proof, ["serious", "You made us wait one night, and we got four more woods. I'd asked you, and you were right, and I hated it."], ["neutral", "I'd like to hate something easier today."])
    add.(:TESSA, :moths_them, ["happy", "Two of those moths slept on my sleeve till it got light. I'd have followed the cart. I think about that."], ["neutral", "I'm not going to be soft about it. Come on."])
    add.(:TESSA, :moths_told, ["neutral", "The cages. It never crossed my mind it was up to Tamsin. It crossed yours."], ["smug", "I've written it down. I've been trying to catch you out ever since."])
    add.(:TESSA, :turned_in, ["deadpan", "You handed in that survey on your first week, and they gave you a key. I've always wondered what else they thought they were buying."], ["neutral", "Let's find out what you cost."])
    add.(:TESSA, :deal, ["happy", "You told a man from Crownhaven to pack up his clipboard, and you'd one badge. I got free cider for knowing you."], ["smug", "I'm buying, after. Win or lose."])
    add.(:TESSA, :held_line, ["neutral", "You dug in next to me on that ridge, and all the sleds got through. I counted them. I counted them twice."], ["happy", "I didn't say thanks. I'm saying it now, and then I'm going to win."])
    add.(:TESSA, :easy_money, ["neutral", "Lumen's winter money. The south gate at Cindervault. You were in town for both, and you had new things after."], ["serious", "I haven't asked you. I'm not going to ask you here."])
    add.(:TESSA, :light_fingers, ["neutral", "Mirefen's crates. A courier's name. I've been drawing lines between things, and I don't like where they cross."], ["serious", "Tell me I'm wrong after this. I'd love to be wrong."])
    add.(:TESSA, :beaten, ["neutral", "...All right. You didn't flinch once. I was watching for it."], ["happy", "Go on. I'll save you a page."])
    add.(:TESSA, :beaten_cold, ["neutral", "...All right. You didn't flinch once."], ["serious", "We're still not even. But don't you dare waste that win."])
    add.(:TESSA, :crowned, ["happy", "Fine. FINE. Last page. 'They won.' ...I'm underlining it. Don't look so pleased."])
    add.(:TESSA, :crowned_cold, ["neutral", "'They won.' There. It's in ink. I left room underneath it."], ["serious", "What goes there is up to you."])

    add.(:MILA, :hello, ["happy", "Hear that racket in the upper stands?! Frostwick's whole sled-crew brought cowbells!"], ["happy", "We survived a blizzard, a flood, and an airship raid! Now let's give 'em a storm to remember!"])
    add.(:MILA, :frostwick, ["happy", "There's forty people up in those stands who'd be under the snow if you'd stayed in that vault. They've brought cowbells!"], ["smug", "They're cheering for me, though. I checked."])
    add.(:MILA, :stop_solis, ["sad", "The roof came down on Gran's stove. Everybody got out. I say that to myself every morning. Everybody got out."], ["serious", "You picked the coast. I'd have picked it too, I think. I still want to hit you."])
    add.(:MILA, :which_way, ["angry", "Gran's roof, and then Harlan. That's twice I've stood there and watched which way you ran."], ["serious", "So run at me, for once."])
    add.(:MILA, :for_plate, ["sad", "I had Harlan by the coat, and I was shouting for you, and I saw which way you went."], ["serious", "I said I wasn't cross. I was being polite."])
    add.(:MILA, :for_harlan, ["happy", "We found that first bit of Zygarde in a crack in the floor. It was tiny. You'd got Harlan out, so we could look."], ["smug", "I'm going to flatten you now, but I wanted to say that was a good day. A horrible day. But good."])
    add.(:MILA, :for_zygarde, ["neutral", "You ran right past Harlan. I thought he was dead. I thought it for about four seconds."], ["serious", "It turned out fine. I still had the four seconds."])
    add.(:MILA, :kyogre_sea, ["happy", "It looked BACK at us! When the wall opened! I've told everyone! Nobody believes me!"], ["smug", "You were there. You'd better tell them. If you can still talk after this!"])
    add.(:MILA, :kyogre_sleep, ["sad", "It was looking at us the whole time you were deciding. And then we put the lid back on."], ["serious", "I know there were reasons. I just can't stop seeing its eye."])
    add.(:MILA, :kyogre_stay, ["happy", "It could've gone the whole time, and it waited! Because we sat down! That's my favourite thing that's ever happened!"], ["smug", "This'll be my second favourite."])
    add.(:MILA, :air_all, ["sad", "You said say all of it, so I said all of it. Then somebody painted a word on Mina's door."], ["serious", "It was my voice, so I'm mostly cross with me. You've got the rest."])
    add.(:MILA, :air_spare, ["happy", "I must've had four hundred people ask me what was on that last page. I said no to every single one!"], ["smug", "You were being kind to him. So I'm really good at saying no now. Watch me!"])
    add.(:MILA, :air_mila, ["happy", "You said it was my broadcast, and I went up on that roof with my knees knocking, and I DID it!"], ["smug", "Best thing I've ever said out loud. Second best is going to be 'I win'!"])
    add.(:MILA, :hold_square, ["happy", "You stayed in that square with all those people when the lights went. I thought, right. I'm sticking with that one."], ["smug", "And I did! And now I'm going to beat you!"])
    add.(:MILA, :rush_vault, ["neutral", "You went for the vault, and Mina stood in that square and watched Reid lose. She didn't talk for two days. I gave her my coat."], ["serious", "I never told you that. I'm telling you now, and then I'm going to beat you, and then we're fine."])
    add.(:MILA, :let_cross, ["sad", "He asked me if you'd said anything. After the bridge. I said I was sure you'd wanted to."], ["serious", "Did you? No, don't tell me. Fight first."])
    add.(:MILA, :reid_back, ["happy", "You gave Reid one more chance, and he turned up in a blizzard with a hammer and bolted Gran's shutters on!"], ["smug", "She calls him 'the nice one'. I'm not even upset. Come ON!"])
    add.(:MILA, :sled_pack, ["happy", "The Snom you dug out of that drift still go mad when they hear your name! I had to leave them outside!"], ["smug", "I'll have to do."])
    add.(:MILA, :beaten, ["happy", "WHOA, what a match! Go take the whole trophy, \\PN! Drinks are on Frostwick!"])
    add.(:MILA, :beaten_cold, ["sad", "...Okay. Okay, I felt it in every turn you played."], ["neutral", "I'm not done being angry. I'm done for today. Go on. Go and win it."])
    add.(:MILA, :crowned, ["happy", "Listen to those cowbells! They don't even care that I lost! Come here, come HERE, you're getting hugged!"])
    add.(:MILA, :crowned_cold, ["crying", "I wanted to win so much. I wanted to stand up here and say its name. Frostwick. That's all."], ["neutral", "You say it. When they give you the thing. Say it for me."])

    add.(:ROMAN, :hello, ["smug", "Told Orin I didn't need him clearing you out of my bracket. Rigged crowns are for amateurs."], ["smug", "Eighteen badges. Zero excuses, \\PN. Let's settle this!"])
    add.(:ROMAN, :roman_clean, ["smug", "Orin offered me the Champion's chair. I told him I'd sooner get it off you."], ["serious", "Eighteen badges. No excuses, \\PN. Hand it over."])
    add.(:ROMAN, :gates, ["neutral", "You beat me at Verdance's gates with a whole market watching. I got a letter about it. From a child."], ["smug", "She said I tried hard. Let's settle this."])
    add.(:ROMAN, :juno_call, ["deadpan", "Verdance. You asked a girl who'd been Warden for an hour, and forty wild Pokémon turned up and did the job for you."], ["smug", "There's no doorway for them to stand in here. I checked."])
    add.(:ROMAN, :turn_in, ["neutral", "You turned your own friend in because it was true. I'd been told nobody did that."], ["smug", "Good. Then you'll be honest about this, too. When you lose."])
    add.(:ROMAN, :easy_money, ["deadpan", "Your kit's worth more than my flat. I've done the sums. I did them twice."], ["smug", "I don't care where it came from. I care if it's enough."])
    add.(:ROMAN, :beaten, ["serious", "...Clean match. Don't embarrass yourself in the next one."])
    add.(:ROMAN, :beaten_cold, ["deadpan", "...Fine. Nobody say I tried hard."])
    add.(:ROMAN, :crowned, ["serious", "...That's it, then. You won it. I'm not going to say anything else, so stop looking at me."])
    add.(:ROMAN, :crowned_cold, ["serious", "...You won it straight. I hate that. Next year I'll be here first."])

    #--- the Champion ------------------------------------------------------------------------------------------------------------
    add.(:HARLAN, :hello, ["neutral", "I don't have to play. I asked."], ["serious", "I'd rather know now."])
    add.(:HARLAN, :for_harlan, ["happy", "You came for me, kid, with a Plate on the floor and the roof coming in. I've thought about it every day since."], ["serious", "Nobody ought to be Champion because they were nice to me. So I'm not going to be nice."])
    add.(:HARLAN, :for_plate, ["neutral", "You went for the Plate. You were right. I've told everybody you were right."], ["serious", "I've been right for twelve years. It's heavy. I want to see if you can carry it."])
    add.(:HARLAN, :for_zygarde, ["happy", "You went past me and picked him up. I've never been so glad to be left on a floor."], ["serious", "He'd like to say thank you. This is how he does it."])
    add.(:HARLAN, :zygarde_won, ["happy", "Ten percent of him, on that bridge at Skyreach, and you stopped him. He's been looking forward to this."], ["serious", "So have I."])
    add.(:HARLAN, :plates_first, ["neutral", "Lumen, Verdance, the lake. You kept picking the hard thing to guard over the easy thing to love."], ["serious", "I know what that costs. I want to see if you can carry it."])
    add.(:HARLAN, :six_early, ["happy", "You've been knocking Wardens over since before you knew they were Wardens. They complain to me, you know. In writing."], ["serious", "I thought I'd better come and see."])
    add.(:HARLAN, :beaten, ["happy", "...Good. That's a weight off. Go on. I'll be up there with the crown, whoever gets there."])
    add.(:HARLAN, :beaten_cold, ["neutral", "...All right. You didn't look away. That's what I wanted to see. Go on, kid."])
    WORDS = w.each_value(&:freeze).freeze

    #--- what they only heard ------------------------------------------------------------------------------------------------------
    t = {}
    told = lambda { |who, bond, grudge, respect, foe_bond = nil, foe_grudge = nil|
      t[who] = { :bond => l.call(who, *bond), :grudge => l.call(who, *grudge), :respect => l.call(who, *respect) }
      t[who][:foe_bond] = l.call(who, *foe_bond) if foe_bond
      t[who][:foe_grudge] = l.call(who, *foe_grudge) if foe_grudge
    }
    told.(:DORIAN, [["happy", "{1} says {2}. I made them tell it twice. I did the voices."], ["smug", "Now do something I can tell."]],
          [["neutral", "{1} says {2}. {1} wasn't acting, and I'd know."], ["smug", "So I'm afraid I'm the villain tonight."]],
          [["smug", "{1} says {2}. Now, that's an entrance."], ["happy", "Let's see your exit."]])
    told.(:TAMSIN, [["happy", "{1} told me {2}. I'd have said thank you sooner, but I had to practise."], ["neutral", "Thank you. There. Can we fight now, please?"]],
          [["sad", "{1} told me {2}. I've been trying to think of a nice reason."], ["neutral", "I couldn't. Sorry. I'm quite cross, actually."]],
          [["neutral", "{1} says {2}. I couldn't have. I'd have been sick."], ["neutral", "I'd like to see how you do it."]])
    told.(:MARISOL, [["happy", "{1} says {2}. Good. There's not enough of that about."], ["smug", "Still going to soak you, kid."]],
          [["angry", "{1} says {2}. {1}'s people are my people. You can see how this goes."], ["neutral", "In you get."]],
          [["neutral", "{1} says {2}. Takes a cool head, that."], ["smug", "Mine's been in cold water for twenty years."]])
    told.(:ROOK, [["happy", "{1} says {2}, and now chat won't shut up about you!"], ["smug", "They still think I'll win. Don't look at the numbers."]],
          [["neutral", "{1} says {2}. I told chat I'd ask you about it. I don't think I want to hear it, though."], ["neutral", "Mic's off. Let's go."]],
          [["happy", "{1} says {2}. Chat voted that 'unhinged'. That's their top mark."], ["smug", "Show them."]])
    told.(:SAHAR, [["happy", "{1} wrote to tell me {2}. I've kept the letter. I keep everything."], ["neutral", "Come on. Let's make a second page."]],
          [["neutral", "{1} wrote to tell me {2}. I read it three times, in case I'd got a word wrong."], ["neutral", "I hadn't."]],
          [["neutral", "{1} says {2}. People usually only do that on walls."], ["smug", "Let's see if it holds up in daylight."]])
    told.(:CORVIN, [["deadpan", "{1} says {2}. I've been asked to be nice to you about it. This is me being nice."], ["neutral", "Hold still."]],
          [["neutral", "{1} sat in my clinic for an hour and finally told me {2}. I don't have anything for that."], ["deadpan", "I've got this. It'll sting."]],
          [["deadpan", "{1} says {2}. I'd have advised against it."], ["happy", "I'd have been wrong. I hate that. Begin."]])
    told.(:BRANN, [["happy", "{1} says {2}. Good. That's good."], ["neutral", "That's all I had. Hit me."]],
          [["neutral", "{1} says {2}. {1} doesn't complain. So I came."], ["neutral", "Stand up straight."]],
          [["neutral", "{1} says {2}. That's the sort of thing you only find out by hitting it."], ["happy", "So."]],
          [["smug", "{1}'s still shouting that {2}. Anybody who's upset {1} that much can't be all bad."], ["happy", "Let's find out."]],
          [["neutral", "{1} thinks the world of you. He says {2}. He also tried to put slag through three hundred people's supper."], ["neutral", "So I'd like to check."]])
    told.(:KAITO, [["happy", "{1} says {2}! HA! I knew it! I said so in the pit!"], ["smug", "Now put your hands up."]],
          [["neutral", "{1} says {2}. {1}'s a friend, and I don't let that sort of thing sit."], ["neutral", "Nothing personal. Well. A bit."]],
          [["neutral", "{1} says {2}. That's what I'd call holding your stance."], ["happy", "Hold it now."]])
    told.(:ANJA, [["neutral", "{1} says {2}. I keep a list of people like that. It's a very short list."], ["smug", "You can be on it and still lose."]],
          [["deadpan", "{1} says {2}. I wrote it down. I've been adding it up the whole way here."], ["deadpan", "It comes to this."]],
          [["neutral", "{1} says {2}. I went back over it, looking for what you'd done wrong. I couldn't find it."], ["neutral", "Let's see if there's anything here."]])
    told.(:ODESSA, [["happy", "{1} says {2}! It's all over the Gale Post! I may have helped with that."], ["smug", "Hold onto something."]],
          [["neutral", "{1} says {2}. I've carried {1}'s letters for years. I've never had one that thick."], ["neutral", "So. No tailwind for you today."]],
          [["happy", "{1} says {2}. You'd make a terrible courier. You'd make a great pilot."], ["smug", "Up we go."]],
          [["smug", "{1} can't stand you. Says {2}. {1} once cut my mooring line and sent me the bill, so I'm listening."], ["happy", "I'll buy you a drink. After."]],
          [["neutral", "{1} swears by you. Says {2}. {1} also cut my mooring line once, and sent me the bill."], ["smug", "So forgive me if I check."]])
    told.(:ILSA, [["happy", "{1} tells me {2}. I've filed it under 'encouraging'. There was nothing else in there."], ["neutral", "Do add to it."]],
          [["neutral", "{1} tells me {2}. I asked for a second source. I was given four."], ["neutral", "I should like to hear yours. Afterwards."]],
          [["neutral", "{1} tells me {2}. I had assumed that was a figure of speech."], ["smug", "I prefer to see things for myself."]])
    told.(:BASTIAN, [["happy", "{1} says {2}! I had to have it shouted in my good ear. Worth it!"], ["neutral", "Come on, child. Let's have a look at you."]],
          [["neutral", "{1} says {2}. I hoped I'd misheard. I usually do."], ["sad", "I hadn't. Come on, then."]],
          [["neutral", "{1} says {2}. That's load-bearing, that sort of thing."], ["happy", "Let's see what you'll carry."]])
    told.(:YSOLDE, [["happy", "{1} sat up with me one night and told me {2}. It was a good night, after that."], ["neutral", "Thank you. Begin."]],
          [["sad", "{1} told me {2}. It was very late. People only say what they mean when it's very late."], ["neutral", "Come here. Let me look at you."]],
          [["neutral", "{1} told me {2}. I lit a candle for whoever it was. I didn't know it'd be you."], ["neutral", "Shall we?"]])
    told.(:MAGNUS, [["neutral", "{1} informs me {2}. I'm told I ought to be pleased. I set aside four minutes for it."], ["smug", "That was them. Begin."]],
          [["angry", "{1} informs me {2}. {1} doesn't exaggerate. I've checked."], ["neutral", "Stand where I can see you."]],
          [["deadpan", "{1} informs me {2}. Unlikely. I've come to measure it."], ["smug", "Hold still."]])
    told.(:NYX, [["happy", "{1} says {2}. And you didn't even charge for it. Darling, we have to work on that."], ["smug", "Later. After I win."]],
          [["neutral", "{1} says {2}. I'm fond of {1}. I'm not fond of many people."], ["smug", "You'll want to watch the lights."]],
          [["smug", "{1} says {2}. I've been trying to buy that for years."], ["neutral", "Let's see what you go for."]])
    told.(:CELESTINE, [["happy", "{1} told me {2}. I've told the children. They want to know if you're real."], ["neutral", "I said I'd find out."]],
          [["sad", "{1} told me {2}. I can't lie, little walker. I was sorry to hear it."], ["neutral", "I still am. Begin."]],
          [["neutral", "{1} told me {2}. That's how the good ones start."], ["happy", "Let's see how it goes on."]])
    told.(:SIGRUN, [["happy", "{1} says {2}. Good! About time somebody did!"], ["smug", "Now look out."]],
          [["angry", "{1} says {2}. I don't want to hear your side of it. I want to see it."], ["neutral", "Come on."]],
          [["neutral", "{1} says {2}. I told my dragon. She sat up."], ["smug", "She doesn't do that for me."]],
          [["smug", "{1} says {2}. She spat when she said it. I've wanted to make her do that for years."], ["happy", "You'll have to show me how."]],
          [["neutral", "{1} says {2}. She was smiling. I've seen {1} smile twice, and both times it cost us a ridge."], ["neutral", "So let's not be friends."]])
    told.(:JUNO, [["happy", "{1} told me {2}! I said, of course they did! I said it really loudly! In a library!"], ["neutral", "Okay! Fighting now! Fighting face!"]],
          [["sad", "{1} told me {2}. I said there had to be more to it. There always is."], ["neutral", "Is there? No. Don't tell me. After."]],
          [["neutral", "{1} told me {2}. I had to go and sit with the ferns for a bit."], ["neutral", "I'm ready, though. I think I'm ready."]])
    told.(:REID, [["happy", "{1} told me {2}. I told Mina. Now she wants your autograph and not mine."], ["happy", "So I've got to win this, haven't I?"]],
          [["neutral", "{1} told me {2}. I wasn't going to bring it up."], ["serious", "I'm bringing it up."]],
          [["neutral", "{1} told me {2}. I'd have got that wrong. I'd have got that so wrong."], ["serious", "Let's see if I've learned anything."]])
    told.(:TESSA, [["happy", "{1} told me {2}. I wrote it down. I put a little star by it."], ["deadpan", "Don't tell anyone about the star."]],
          [["neutral", "{1} told me {2}. That's a whole page now. I had to turn over."], ["serious", "I'm running out of notebook."]],
          [["neutral", "{1} told me {2}. I checked. I always check. It's true."], ["smug", "That's annoying. Come on."]],
          [["smug", "{1}'s still sulking. He says {2}. It's the best thing I've heard all year."], ["neutral", "Doesn't get you out of this."]],
          [["neutral", "{1} likes you. He says {2}. He doesn't like anybody."], ["serious", "So I've got questions."]])
    told.(:MILA, [["happy", "{1} told me {2}! I told Gran! Gran told EVERYONE!"], ["smug", "No pressure!"]],
          [["angry", "{1} told me {2}. I went for a walk about it. It didn't help."], ["serious", "So we're doing this instead."]],
          [["neutral", "{1} told me {2}. Huh. I didn't know that about you."], ["happy", "Let's see what else you've got!"]])
    told.(:ROMAN, [["smug", "{1} says {2}. I said that didn't sound like a compliment. Apparently it is."], ["deadpan", "Let's go."]],
          [["deadpan", "{1} says {2}. I don't do other people's arguments."], ["serious", "I'm making an exception."]],
          [["neutral", "{1} says {2}. Fine. That's one thing you've done that I'd have done."], ["smug", "Beating you's the other."]],
          [["deadpan", "{1} says {2}. She's got a page on it. She's got nine on me."], ["smug", "Welcome to the club."]],
          [["deadpan", "{1} thinks you're wonderful. She says {2}. She also thinks I'm a symptom."], ["smug", "So let's disappoint her."]])
    told.(:MAREN, [["happy", "{1} says {2}. That's worth a drink. That's worth several."], ["smug", "After. There's money on this."]],
          [["serious", "{1} says {2}. You hurt one of mine, I come up the stairs. That's how it works."], ["deadpan", "Mind your hands."]],
          [["neutral", "{1} says {2}. I said, what did it cost them? {1} said, plenty."], ["smug", "That's when I put my name down."]],
          [["smug", "{1}'s furious. Says {2}. I laughed so hard I had to sit down."], ["happy", "Let's see if you can annoy me."]],
          [["deadpan", "{1} thinks you're marvellous. Says {2}. {1} also charges us landing fees, and we haven't got a sky."], ["smug", "So."]])
    told.(:DARO, [["happy", "{1} says {2}! I nearly cried! I set fire to a chair instead!"], ["smug", "Don't go soft on me."]],
          [["angry", "{1} says {2}. I've been shouting about it since Tuesday. My own people have asked me to stop."], ["serious", "So I came here to do it."]],
          [["neutral", "{1} says {2}. I said, no. {1} said, yes. So now I owe {1} a drink."], ["smug", "Make it worth it."]],
          [["happy", "{1}'s cross with you! He says {2}! Join the queue, it's warm in here!"], ["smug", "Let's go."]],
          [["angry", "{1} says {2}. He went all misty about it. I've known {1} my whole life, and I never got misty."], ["serious", "What've you got that I haven't?"]])
    told.(:ASTRID, [["happy", "{1} says {2}. I had it read out at breakfast. The cook cheered, and he hates everyone."], ["serious", "No quarter, mind!"]],
          [["angry", "{1} says {2}. {1} never asks me for anything. {1} didn't have to ask."], ["serious", "Shields up."]],
          [["serious", "{1} says {2}. I'd have had you on my ship for that."], ["happy", "Let's see if I'd have kept you!"]],
          [["happy", "{1} says {2}. There was swearing. I haven't enjoyed anything so much in years!"], ["serious", "Now show me!"]],
          [["angry", "{1} speaks well of you. Says {2}. I've buried people because of {1}."], ["serious", "So you'll understand."]])
    told.(:KAEL, [["happy", "{1} says {2}. We drank to you. It was bad wine, but we meant it."], ["neutral", "On your guard."]],
          [["neutral", "{1} says {2}. I don't have many friends. I look after them."], ["neutral", "Come on."]],
          [["neutral", "{1} says {2}. I had it read to me twice."], ["neutral", "I'd have promoted you. I'd have regretted it, too."]],
          [["smug", "{1} is livid. She says {2}. I've had it framed."], ["neutral", "I'd still like to beat you."]],
          [["neutral", "{1} vouches for you. She says {2}. I can't think of a worse reference."], ["neutral", "Let's begin."]])
    told.(:YRSA, [["neutral", "{1} says {2}. I don't smile much. That was one."], ["neutral", "It's over now. Let's go."]],
          [["neutral", "{1} says {2}. I've got a very slow temper. It's here now."], ["neutral", "Shields."]],
          [["neutral", "{1} says {2}. I said, on purpose? {1} said, on purpose."], ["neutral", "Hm."]],
          [["smug", "{1} can't stand you. He says {2}. He went red in the face. I had a lovely evening."], ["neutral", "Anyway."]],
          [["neutral", "{1} likes you. He says {2}. He sounded happy. I don't trust him happy."], ["neutral", "So."]])
    told.(:LARCH, [["happy", "{1} wrote to tell me {2}. I read it out in the lab. The Krabby seemed pleased."], ["neutral", "Now, then. How do we start? Oh, yes."]],
          [["sad", "{1} wrote to tell me {2}. I do wish I'd heard it from you, dear."], ["neutral", "I'm not angry. I'm going to be very thorough."]],
          [["happy", "{1} wrote to tell me {2}. I've had to sit down and think about it."], ["smug", "I brought my thinking with me."]])
    told.(:HARLAN, [["happy", "{1} told me {2}. I was glad about that for a week."], ["neutral", "Then I put my name down."]],
          [["neutral", "{1} told me {2}. I'm not going to scold you. I've done worse, in this coat."], ["serious", "I'd just like to see your face when it's going badly."]],
          [["neutral", "{1} told me {2}. That's a hard thing. I know what it costs, doing the hard thing."], ["serious", "I want to see if you can carry it."]])
    HEARSAY = t.freeze
  end
end
