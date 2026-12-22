#===============================================================================
# Prismfall Core - 084 What they say at the Festival (Claude, 2026-12-23; the engine is 082, the people 083)
#-------------------------------------------------------------------------------
# WORDS[person]: a deed's id => what they open with when that's what brought them; :hello when nothing in particular did;
# :beaten after rounds one to three; :crowned when they were the final. When it was mostly somebody else's story that brought
# them, HEARSAY comes first and then the last line of :hello.
# G: Gemini's, from the old Festival, word for word. ~G: his, with only the part that sent you on to Harlan changed.
# The rest are stand-ins for Gemini. Short, theirs, no lesson. No line says what the player's Pokemon are or feel.
#===============================================================================
module Prismfall
  module FestivalWeb
    ROUND = {
      1 => "Narration: ROUND OF SIXTEEN! Sunlight floods the Prism Arena as seven kingdoms' banners roar in the rafters.",     # G
      2 => "Narration: QUARTERFINALS! The stadium floor thrums as the prism spotlights snap onto the center ring.",            # G
      3 => "Narration: SEMIFINALS! The crowd hushes to a razor edge."                                                          # ~G
    }.freeze
    FINAL_OTHER = [
      "Narration: GRAND FINAL! The entire Prism Arena rises in a thunderous wave as Champion Harlan steps onto the dais.",                                            # G
      "\\pf[HARLAN,happy]Champion Harlan: Twelve years I held this floor waiting for a challenger who looked past the crown.",                                         # G
      "\\pf[HARLAN,neutral]Champion Harlan: Every road you walked—Saltmere, Frostwick, Underveil, the Glass Dunes—brought the whole region into these stands.",        # G
      "\\pf[HARLAN,serious]Champion Harlan: Orin is waiting directly beneath this floor the second the final bell rings.",                                             # G
      "\\pf[HARLAN,neutral]Champion Harlan: But it isn't me you've got business with. It never was. Go on. They've waited long enough."
    ].freeze
    FINAL_HARLAN = [
      "Narration: GRAND FINAL! The entire Prism Arena rises in a thunderous wave as Champion Harlan steps onto the dais.",                                            # G
      "Narration: Beside him, Zygarde surges in blazing emerald light into its full Complete Forme!",                                                                  # G
      "\\pf[HARLAN,happy]Champion Harlan: Twelve years I held this floor waiting for a challenger who looked past the crown.",                                         # G
      "\\pf[HARLAN,neutral]Champion Harlan: You kept picking the hard thing to guard over the easy thing to love. I know what that costs. I want to see if you can carry it.",
      "\\pf[HARLAN,serious]Champion Harlan: Orin is waiting directly beneath this floor the second the final bell rings."                                              # G
    ].freeze
    CHARM = ["Narration: Reid catches sight of Mina's spare lucky charm clipped to your bag. His shoulders soften.",                                                   # G
             "\\pf[REID,happy]Reid: Mina really gave you her spare charm? ...Alright. Then let's settle this like ferried rookies."].freeze                            # G

    module_function

    # Brought by somebody else's story: which way it was told decides how they say it.
    def hearsay(who, kind, other)
      them = PEOPLE[other][:says].sub(/\A(Captain|Prof\.|Champion|Ember-Marshal|Flood-Marshal) /, "")
      f = feelings[who]
      if kind == :enemy
        return (f[:grudge] > f[:bond]) ? ["neutral", "You and #{them} get along, I hear. #{them} and I don't. So you can see where that leaves us."] :
                                         ["smug", "Anybody who's upset #{them} that badly, I wanted to meet."]
      end
      return ["neutral", "#{them}'s a friend of mine, and #{them} told me what happened. I've thought about it all the way here."] if f[:grudge] >= f[:bond] && f[:grudge] >= f[:respect]
      return ["happy", "#{them} won't stop talking about you. I had to come and see."] if f[:bond] >= f[:respect]
      return ["neutral", "#{them} told me to be careful with you. #{them} doesn't tell people that."]
    end

    w = {}
    l = lambda { |who, *pairs| pairs.map { |e, t| say(who, e, t) } }
    add = lambda { |who, key, *pairs| (w[who] ||= {})[key] = l.call(who, *pairs) }

    #--- the Wardens
    add.(:DORIAN, :hello, ["happy", "Darling! A real stage. Do you know how long I've waited for a real stage?"], ["smug", "Try to lose in the light, would you? People have paid."])
    add.(:DORIAN, :turned_in, ["neutral", "You took that survey to the Harbour Office. Very proper. Saltmere hasn't had a quiet dinner since."], ["smug", "I've written a play about it. You're in it. You're not the hero."])
    add.(:DORIAN, :deal, ["deadpan", "A little bird on the docks told me you made an arrangement. In my town. Without inviting me."], ["smug", "I'm wounded. Let's begin."])
    add.(:DORIAN, :octave_four, ["happy", "You've been going about the country listening to people sing. Nobody does that. I adore it."], ["smug", "Now it's my turn, and I'm louder."])
    add.(:DORIAN, :good_neighbour, ["happy", "The sheep, the thief, the salt pans, the moths. You did all the little parts, darling. Nobody does the little parts."], ["neutral", "Let me give you a big one."])
    add.(:DORIAN, :beaten, ["happy", "Oh, that was a lovely death. Go on, go on, there's another act."])
    add.(:DORIAN, :crowned, ["sad", "And curtain. ...Well? Bow, darling. It's yours."])

    add.(:TAMSIN, :hello, ["panic", "Oh! It's you. Right. Yes. Of course it's you."], ["neutral", "I'm much better when I'm fighting. You'll see."])
    add.(:TAMSIN, :vault, ["sad", "They walked into my town at sunrise and took ours. They gave me a receipt."], ["neutral", "And then you went and stood in front of Juno's. I wanted to say thank you. I also want to win. Is that all right?"])
    add.(:TAMSIN, :moth_nests, ["happy", "The moths came back. All four nests! I named one after you. It's the one that bumps into things."], ["neutral", "Shall we?"])
    add.(:TAMSIN, :beaten, ["happy", "Right! Yes. Well done. Sorry. Well done!"])
    add.(:TAMSIN, :crowned, ["crying", "I got to the final. I got to the FINAL. Oh, you won, sorry, congratulations!"])

    add.(:MARISOL, :hello, ["happy", "Look at this place! Not a drop of water in it. We'll fix that."], ["smug", "Deep breath, kid."])
    add.(:MARISOL, :turned_in, ["angry", "You handed that survey over, and the Harbour Office shut half my channel. I've got boats sitting on mud."], ["neutral", "I'm not going to shout. I'm going to do this instead."])
    add.(:MARISOL, :deal, ["happy", "You did right by the dock crews, and nobody made you. They still toast you, down at the bar. Badly."], ["smug", "Doesn't get you a free swim."])
    add.(:MARISOL, :sold_twice, ["angry", "You shook hands with our lot in Saltmere, and then you signed Mirefen's docks away. Same hand."], ["neutral", "In you get. It's cold."])
    add.(:MARISOL, :beaten, ["happy", "Ha! Knocked flat. Go on, tide's with you."])
    add.(:MARISOL, :crowned, ["happy", "Would you listen to them! Go on, kid, wave. You earned the noise."])

    add.(:ROOK, :hello, ["happy", "There they are! I've got nine coins on me and they're all on this match."], ["smug", "On me. Obviously."])
    add.(:ROOK, :hold_square, ["neutral", "The night the lights went out, everybody wanted to run for the vault. You stayed up in my square till my people were safe."], ["happy", "I never said thank you. This is me saying it, so I'm not going to go easy."])
    add.(:ROOK, :rush_vault, ["neutral", "You and me in that vault, in the dark. We were good, weren't we? We lost, but we were good."], ["happy", "Let's see how good, then."])
    add.(:ROOK, :vex_lumen, ["sad", "Somebody went back into the vault, after. Took the winter money for the clinic in Lowlight. I still don't know who."], ["neutral", "So the purse goes to Lowlight if I win. Sorry about this."])
    add.(:ROOK, :arcade, ["happy", "The machine you fixed still has your score on it. I've been trying to beat it for months."], ["smug", "So I'm trying something else."])
    add.(:ROOK, :stayed_put, ["happy", "Lumen, then Frostwick. Every time there's a crowd to look after, there you are, looking after it."], ["smug", "Who looks after you? Not me. Not today."])
    add.(:ROOK, :beaten, ["happy", "Nine coins! That was all of them! ...Worth it. Go and win."])
    add.(:ROOK, :crowned, ["happy", "Lumen's own! I'm telling everyone you're Lumen's own. You can't stop me."])

    add.(:SAHAR, :hello, ["neutral", "I don't usually leave the site. I brushed off a mural last week with this exact scene in it."], ["smug", "It doesn't say who wins. That's the trouble with murals."])
    add.(:SAHAR, :mediate, ["neutral", "Two armies at a border, and you got them to sit down. I've been digging up people who tried that for thirty years."], ["happy", "You're the first one I've met who was still standing. Let's see."])
    add.(:SAHAR, :banner, ["neutral", "You carried the Bone-Carters' banner. They don't lend it. They've never lent it."], ["happy", "I'd like to know what they saw."])
    add.(:SAHAR, :towns_first, ["neutral", "The docks, the gates, the border. Every time, you went and stood with whoever lived there."], ["smug", "Somebody ought to write that down. I thought I'd come and check it first."])
    add.(:SAHAR, :beaten, ["happy", "Good. I'll put a date on it."])
    add.(:SAHAR, :crowned, ["happy", "In three hundred years somebody will brush the sand off this. I hope I spelled your name right."])

    add.(:CORVIN, :hello, ["deadpan", "This is my holiday. I'd like that noted. This is what I do on my holiday."], ["neutral", "Try not to need a doctor."])
    add.(:CORVIN, :third_road, ["neutral", "Two factions screaming on my porch, and you went and fixed the water."], ["happy", "I've thought about that more than I'd like. Well. Come on, then."])
    add.(:CORVIN, :strike, ["deadpan", "You shut my docks. I agreed with every word of it, and I ran out of gauze on the Thursday."], ["neutral", "You can agree with somebody and still want to hit them."])
    add.(:CORVIN, :vex_mirefen, ["sad", "Four crates went missing out of my back door. I halved the doses for a month. I count the shelves every night now."], ["neutral", "I'm here for the purse. It's that or sell the boat."])
    add.(:CORVIN, :filters, ["happy", "The filters are still running. I had a whole week in autumn with nobody coughing. I didn't know what to do with myself."], ["smug", "So I trained."])
    add.(:CORVIN, :for_reid_not_us, ["neutral", "You'd lie on a bridge for a friend. I understand that. Mirefen you signed away before lunch."], ["deadpan", "Hold still. This might sting."])
    add.(:CORVIN, :beaten, ["deadpan", "You'll live. So will I, apparently. Drink some water."])
    add.(:CORVIN, :crowned, ["happy", "Congratulations. Now sit down before you fall down. Doctor's orders."])

    add.(:BRANN, :hello, ["neutral", "Hm. Bright in here."], ["happy", "Let's see what you've been hammered into."])
    add.(:BRANN, :vex_cinder, ["sad", "There was a row of lodgings by my south gate. Burned the one night nobody walked the road."], ["neutral", "I've been building it back. The purse would buy the roof. That's all this is."])
    add.(:BRANN, :reid_back, ["neutral", "Boy cracks. You put him back in the fire instead of on the scrap heap. He held."], ["happy", "I don't meet many smiths."])
    add.(:BRANN, :second_chances, ["happy", "A cracked boy and two armies, and you didn't throw out any of them."], ["neutral", "Now me. Don't hold back on account of the grey hair."])
    add.(:BRANN, :beaten, ["happy", "Ha! Rings true. Go on."])
    add.(:BRANN, :crowned, ["happy", "That's good steel, that is. I said so in Cindervault. Somebody remember I said so."])

    add.(:KAITO, :hello, ["happy", "No pit. No rope. No roof. I don't trust it."], ["neutral", "A fist is a promise. Here's mine."])
    add.(:KAITO, :turn_in, ["neutral", "I heard about the bridge. He was your friend, and you told the truth anyway. I couldn't have done it."], ["serious", "I'd like to fight somebody who could."])
    add.(:KAITO, :by_the_book, ["neutral", "Saltmere, and then the bridge. You go by the book, even when it costs you."], ["happy", "There's no book for this next bit."])
    add.(:KAITO, :stone_won, ["happy", "You and me against those two rock-heads! Best night of my year!"], ["smug", "I've been wondering ever since which one of us was carrying it."])
    add.(:KAITO, :beaten, ["happy", "HA! Look at that, I can't feel my hands! Go and win it!"])
    add.(:KAITO, :crowned, ["happy", "That's how you keep a promise! Somebody lift them up! I can't, I've got no arms left!"])

    add.(:ANJA, :hello, ["deadpan", "It's warm in here. Everyone's so pleased about how warm it is."], ["neutral", "Let's be quick."])
    add.(:ANJA, :astrid, ["neutral", "You stood on our side of a line in the snow, and you didn't have to. Rimeholt keeps a list. You're on the good one."], ["smug", "I'm still going to freeze you."])
    add.(:ANJA, :hollis, ["neutral", "I read the border numbers every morning. I read them the morning after you helped him across, too."], ["deadpan", "I don't shout. Ask anyone. I count, and then I do this."])
    add.(:ANJA, :frostwick, ["neutral", "I'd already written Frostwick down. All of it. Then I had to go and rub it out."], ["happy", "I've never been so happy to waste ink."])
    add.(:ANJA, :anja_won, ["smug", "Duneholt. Thirty-nine degrees in the shade, and you beat me while I was melting."], ["neutral", "I've brought my own ice this time."])
    add.(:ANJA, :beaten, ["neutral", "Good. You ran. Keep running."])
    add.(:ANJA, :crowned, ["happy", "I'll write it down. One Champion. I'll only have to count that once."])

    add.(:ODESSA, :hello, ["happy", "Low ceiling! Never mind. We'll go through it."], ["smug", "Hold onto something. No, really."])
    add.(:ODESSA, :strike, ["neutral", "You shut the lifts, and my flights sat on the mast for nine days. I learned to knit."], ["smug", "I made a scarf. I'm going to strangle you with it. In spirit."])
    add.(:ODESSA, :vex_skyreach, ["sad", "Somebody gave them a name. One of my couriers. She had a girl waiting for her in Lucent."], ["neutral", "She got home. It took her six weeks. I don't sleep much. Let's go."])
    add.(:ODESSA, :met_odessa, ["happy", "It's the one with a face for letters! From the docks at Ebbmouth!"], ["smug", "There's one for you today. It says you lose. I wrote it myself."])
    add.(:ODESSA, :beaten, ["happy", "Whoo! All right! That's one way to land!"])
    add.(:ODESSA, :crowned, ["happy", "I'm flying this home myself. The whole coast's going to know by supper."])

    add.(:ILSA, :hello, ["neutral", "I've read everything written about you. It took an afternoon. They keep getting your hair wrong."], ["smug", "I prefer to check a source in person."])
    add.(:ILSA, :stop_solis, ["neutral", "You had one hour, and you spent it on the thing at the bottom of the lake instead of the town beside it."], ["sad", "It was the right sum. I've checked it over and over. I keep hoping I'll find a mistake."])
    add.(:ILSA, :plates_first, ["neutral", "Lumen, Verdance, the lake. Three times you were asked to choose, and three times you chose the Plate."], ["neutral", "I guard one. I know what sort of person that takes. I'm not sure it's a compliment."])
    add.(:ILSA, :frostwick, ["neutral", "You let a Plate go to save a town. I wrote a very stern letter about it. I never sent it."], ["smug", "This is more direct."])
    add.(:ILSA, :met_ilsa, ["happy", "It's you. The quiet one, from the concourse in Lumen."], ["smug", "You aren't quiet anymore. I could hear you from the tunnel."])
    add.(:ILSA, :beaten, ["neutral", "Noted. In ink."])
    add.(:ILSA, :crowned, ["happy", "They'll set this as an exam question. I'll see to it personally."])

    add.(:BASTIAN, :hello, ["happy", "Lovely weather for it. I assume. Is there weather? I've not been up in a while."], ["neutral", "Come on, child. Let's have a look at you."])
    add.(:BASTIAN, :vault, ["neutral", "You put your back against a door, and you didn't move. That's most of what I know how to do."], ["happy", "Let's see who moves."])
    add.(:BASTIAN, :stone_won, ["happy", "You and Kaito gave Magnus and me a proper hiding in that yard. He's still sulking. I had a grand time."], ["smug", "I'd like it back, though."])
    add.(:BASTIAN, :met_bastian, ["happy", "Briarwick! You asked me what the roots were growing round, and I never did tell you."], ["smug", "Win, and I will."])
    add.(:BASTIAN, :plates_first, ["neutral", "I'm told you'll always look after the stone first. I'm fond of stone."], ["neutral", "I had a wife who used to say that about me. She wasn't being kind."])
    add.(:BASTIAN, :beaten, ["happy", "Down I go. Lovely. Somebody help me up in a minute, no hurry."])
    add.(:BASTIAN, :crowned, ["happy", "Would you look at that. I'll tell them at home. They won't let me finish."])

    add.(:YSOLDE, :hello, ["neutral", "I lit a candle for each of you this morning. It isn't an omen. I just like them."], ["neutral", "Shall we?"])
    add.(:YSOLDE, :let_cross, ["neutral", "You let your friend walk away, and you didn't call after him. People think that's cold."], ["sad", "I sit with people who are leaving. It's the hardest thing there is. Come here."])
    add.(:YSOLDE, :let_them_go, ["sad", "First your friend. Then a whole town. You're very good at letting go. I wonder who taught you."], ["neutral", "I'd like to see what you hold on to."])
    add.(:YSOLDE, :second_chances, ["happy", "You keep giving people back. A boy, two armies. In my work I don't see that very often."], ["neutral", "Let me see your hands. ...Good. Begin."])
    add.(:YSOLDE, :met_ysolde, ["happy", "You walked past my candle in Saltmere, once, and you didn't blow it out. Most people do."], ["neutral", "I lit it for you this morning. Don't read too much into that."])
    add.(:YSOLDE, :beaten, ["neutral", "There. That didn't hurt. Go on, they're waiting for you."])
    add.(:YSOLDE, :crowned, ["happy", "I'll leave your candle burning, if that's all right. I'd like to see how long you last."])

    add.(:MAGNUS, :hello, ["deadpan", "We are eleven seconds behind schedule. That's not my doing."], ["smug", "Let's make it up."])
    add.(:MAGNUS, :roman_clean, ["neutral", "Roman turned down a very generous offer because you beat him fairly. I've seen the figures. It makes no sense at all."], ["smug", "I had to come and find out what I'm missing."])
    add.(:MAGNUS, :stone_won, ["angry", "Four minutes and nine seconds. That's how long it took you and that brawler to embarrass me in front of Bastian."], ["smug", "I've made adjustments."])
    add.(:MAGNUS, :met_magnus, ["neutral", "The Spire District. You were counting my rivets. How many did you get to?"], ["smug", "Wrong. Let's begin."])
    add.(:MAGNUS, :beaten, ["deadpan", "Hmph. Within tolerance. Yours, not mine."])
    add.(:MAGNUS, :crowned, ["neutral", "...I'd like the measurements. Of all of it. I'd like to know exactly how that was done."])

    add.(:NYX, :hello, ["smug", "Daylight. How awful. Does it always do that?"], ["neutral", "Everything has a price, darling. Today's is me."])
    add.(:NYX, :cover, ["smug", "You looked a very clever girl in the eye and lied to her for a friend. I heard it was beautiful."], ["neutral", "I'd have given you a job. Let's see what you'd have cost me."])
    add.(:NYX, :nyx_won, ["neutral", "You fought somebody in the dark in Mirefen, once. You never did ask who."], ["smug", "Hello, darling."])
    add.(:NYX, :both_faces, ["smug", "Maren's strike in the summer, Hollis's border in the winter. You've got two faces, and I like them both."], ["neutral", "Which one's here today?"])
    add.(:NYX, :by_the_book, ["deadpan", "Twice now you've had a secret in your hand, and twice you've run and told a grown-up."], ["neutral", "We don't have many rules in Nadir, darling. That's the one."])
    add.(:NYX, :light_fingers, ["smug", "Things go missing when you're in town. Clever things. I notice, it's my trade."], ["neutral", "I'm not going to say anything. I'm going to win, and you're going to wonder."])
    add.(:NYX, :beaten, ["smug", "Mm. Worth every penny. Go on, before I change my mind."])
    add.(:NYX, :crowned, ["happy", "Nadir's going to be unbearable about this. We came second! We've never come anything!"])

    add.(:CELESTINE, :hello, ["happy", "Little walker. You got so tall. I don't mean that kindly or unkindly, I only mean it."], ["neutral", "I can't lie, so I'll tell you now. I want to win."])
    add.(:CELESTINE, :gates, ["happy", "You kept the gates of Verdance and let the Plate go. The forest heard. It hasn't stopped talking."], ["neutral", "I'd like to hear the other side."])
    add.(:CELESTINE, :fair_won, ["happy", "The children still act out how you beat me. They fight over who gets to be you."], ["smug", "Nobody wants to be the dragon anymore. I'd like to fix that."])
    add.(:CELESTINE, :fair_lost, ["happy", "You let the children win. They think it was all them. I can't lie, so I just don't bring it up."], ["neutral", "Nobody's watching now but forty thousand people. Shall we do it properly?"])
    add.(:CELESTINE, :octave_all, ["happy", "All eight of them sang for you. All eight. I taught two of those."], ["neutral", "Now listen to this."])
    add.(:CELESTINE, :beaten, ["happy", "Oh, well played. I mean it. I'd have to."])
    add.(:CELESTINE, :crowned, ["crying", "I'm happy for you. It's true, so I can say it. I'm so happy for you."])

    add.(:SIGRUN, :hello, ["smug", "Good. A floor that won't burn. I've been looking for one."], ["serious", "Come on. Before the young ones start roaring."])
    add.(:SIGRUN, :held_line, ["serious", "You dug in beside me on that berm, with two armies coming, and you didn't look round once."], ["happy", "I've flown with people for twenty years who'd have looked round. Now. Me."])
    add.(:SIGRUN, :sigrun_won, ["smug", "Gullcry. You had three badges and salt in your hair, and you put a mark on my dragon."], ["happy", "She's still cross. She's asked for you by name."])
    add.(:SIGRUN, :cliff_nest, ["happy", "There's a nest on the Gullcry cliffs that has three chicks in it because of you. I fly over it on purpose."], ["smug", "That's the last nice thing I'll say today."])
    add.(:SIGRUN, :no_side, ["neutral", "Mirefen, Rimeholt. Both times you stood in the middle and talked. I don't trust the middle. It's where you get flattened."], ["serious", "Show me you can pick a direction."])
    add.(:SIGRUN, :beaten, ["happy", "HA! Down! All of us! Go on, get up there, what are you waiting for?"])
    add.(:SIGRUN, :crowned, ["happy", "Look up! I had them fly over. I thought it'd be for me. I don't even mind."])

    #--- the road
    add.(:MAREN, :hello, ["deadpan", "I don't do arenas. The dockers drew hooks for who'd get you, and I got the short one."], ["smug", "Doesn't mean I'll go easy. There's money on this."])
    add.(:MAREN, :convoy, ["serious", "You signed my lifts over to Zenith. My people haul for half what they used to."], ["smug", "Forty of them chipped in to get me up here. I'd hate to go home with nothing to tell them."])
    add.(:MAREN, :strike, ["happy", "You stood on that lift with us with nothing in it for you, and it got you a cold and a bad name in Zenith."], ["smug", "So I owe you one. I'll pay you after."])
    add.(:MAREN, :turned_in, ["neutral", "There's a dock in Saltmere where they still won't say your name. I told them I'd come and say it for them."], ["smug", "In front of everybody, mind. Come on, then."])
    add.(:MAREN, :sold_twice, ["angry", "In Saltmere you shook on it. In Mirefen you sold it. I taught my lot that your word was good. I looked a right fool."], ["serious", "So this one's not for the money."])
    add.(:MAREN, :both_faces, ["angry", "You were with us on the lift. And then you opened a border for him. I've had to explain you to people."], ["serious", "Explain this one yourself."])
    add.(:MAREN, :maren_scout, ["happy", "You did me a turn back in Ebbmouth, before you'd any idea who I was. I don't forget those."], ["smug", "I also don't forget there's a cash prize."])
    add.(:MAREN, :beaten, ["neutral", "Hah. Forty tickets, and I go home with a bruise. You hit honest, though. I'll tell them that much."])
    add.(:MAREN, :crowned, ["happy", "The final! Me! They'll be drinking on this till spring. Go on, Champion. First round's yours."])

    add.(:DARO, :hello, ["happy", "They let me in! I told them exactly what I'd do with the trophy, and they let me in."], ["smug", "So you'd better win this."])
    add.(:DARO, :rush_vault, ["angry", "Lumen. The lights went out, there was a square full of people, and you ran for the rock."], ["serious", "I've wanted to ask you about that for a long time. This is me asking."])
    add.(:DARO, :gates, ["smug", "You let one go to save a town. First sensible thing I've seen anybody do with a Plate."], ["happy", "Doesn't get you off, mind."])
    add.(:DARO, :vex_cinder, ["neutral", "There was a row of lodgings by the south gate. Somebody has to pay the deposit on a new one."], ["serious", "So I'm sorry about this. I need the purse."])
    add.(:DARO, :strike, ["happy", "You shut a dock down! For strangers! I was so proud I set something on fire."], ["smug", "It was mine. It was fine. Come on."])
    add.(:DARO, :plates_first, ["angry", "Every time. Every single time, you look at the people, and you look at the rock, and you pick the rock."], ["serious", "I'm going to win that trophy and melt it in front of you."])
    add.(:DARO, :beaten, ["happy", "Ha! Good. Go and burn the rest of the bracket down."])
    add.(:DARO, :crowned, ["neutral", "...I had a whole speech ready for if I won. It was mostly swearing. You do one."])

    add.(:ASTRID, :hello, ["happy", "If the outer kingdoms are writing the new charter, let's test the champion who'll sign it!"], ["serious", "No truce flags on this floor, \\PN! Show Crownhaven what survived the Glass Dunes!"])   # G
    add.(:ASTRID, :astrid, ["happy", "You stood on my side of the line at Whalebone Road, and half my company has named a dog after you."], ["serious", "No truce flags on this floor, \\PN! Show Crownhaven what survived the Glass Dunes!"])
    add.(:ASTRID, :hollis, ["serious", "You helped him walk over my border. I've had a long winter to think about what I'd say to you."], ["neutral", "I decided I'd rather do this."])
    add.(:ASTRID, :both_faces, ["serious", "You stood with the dockers in Mirefen. I'd heard. I thought, good, that one's ours. And then you came to my border."], ["neutral", "I'd rather have never heard of you."])
    add.(:ASTRID, :banner, ["happy", "My lot and theirs, standing under one white rag, not shooting. You did that. I still have a corner of it."], ["serious", "It's in my pocket. It's not coming out."])
    add.(:ASTRID, :beaten, ["happy", "Ha! Good steel! Carry our banner all the way to Harlan's dais!"])                                                            # G
    add.(:ASTRID, :crowned, ["happy", "Isenmar! On your feet! That's how it's done, that's how you lose! ...Well fought, Champion."])

    add.(:KAEL, :hello, ["neutral", "They took my coat at the door. It had knives in it. Fair enough."], ["smug", "I don't need the coat."])
    add.(:KAEL, :held_line, ["neutral", "You stopped my column on open glass with nobody behind you but nurses. I've had to write reports about it."], ["smug", "I'd like to file a correction."])
    add.(:KAEL, :ceasefire, ["neutral", "I got to send everybody home. All of them. I'd already written the letters."], ["serious", "I burned those letters. I've been in a good mood ever since. It won't help you."])
    add.(:KAEL, :hollis, ["smug", "That border you opened up. We noticed, on our side. Very useful."], ["neutral", "You didn't do it for us. I know. I'll thank you anyway, then I'll beat you."])
    add.(:KAEL, :towns_first, ["neutral", "Everywhere there's a line drawn, you're on the far side of it from me."], ["smug", "Here we are again."])
    add.(:KAEL, :beaten, ["neutral", "...Tch. Twice. Fine. Go on, then."])
    add.(:KAEL, :crowned, ["happy", "Second, in the whole of Velmora. My mother's in the stands. Don't tell anyone I waved."])

    add.(:YRSA, :hello, ["deadpan", "They've given me a number. It's pinned on. I'm a Flood-Marshal, and I've got a number pinned on."], ["neutral", "Let's get it over with."])
    add.(:YRSA, :held_line, ["neutral", "My shields don't stop. That's the point of them. You stopped them."], ["serious", "I've gone over it every night. I think I've got it now."])
    add.(:YRSA, :ceasefire, ["neutral", "I stood ten feet from Kael with my shield down for an hour. He had a cough. I gave him a lozenge."], ["deadpan", "That's your fault. I had a very simple life."])
    add.(:YRSA, :hollis, ["angry", "We had that border shut for a hundred and six years. I was asleep in the next tent."], ["neutral", "I'm awake now."])
    add.(:YRSA, :beaten, ["neutral", "Hm. Take the number. Somebody unpin the number."])
    add.(:YRSA, :crowned, ["neutral", "...I had a good time. Don't repeat that."])

    add.(:LARCH, :hello, ["happy", "Ah! You haven't filled in your Pokédex in weeks. I get a little notification. It's very sad."], ["neutral", "I thought I'd come and see what's been keeping you."])
    add.(:LARCH, :vex_no, ["neutral", "A man in a very expensive coat came to see me. He wanted to know what you'd say yes to. I said I'd no idea."], ["happy", "He looked so tired. I was so proud I entered a tournament. I don't know what came over me."])
    add.(:LARCH, :six_early, ["happy", "They keep writing to me, you know. Wardens. 'Who is this child?' I've had to buy a second drawer."], ["smug", "I used to be rather good at this, before the paperwork."])
    add.(:LARCH, :beaten, ["happy", "Oh, very good. Oh, I'm going to feel that tomorrow. Off you go!"])
    add.(:LARCH, :crowned, ["crying", "I gave you a map and a sandwich. A map and a sandwich! Look at you."])

    #--- your own
    add.(:JUNO, :hello, ["happy", "From Windfall Row's mossy paths all the way to Crownhaven's spotlights! Look at us, \\PN!"], ["serious", "Whole orchard's watching on the crystal screens—so don't hold back a single move!"])   # G
    add.(:JUNO, :vault, ["sad", "You saved the Plate. I know, I was there. The gates are still down, though. I walk past them every morning."], ["serious", "I'm not angry. I just really, really want to win today."])
    add.(:JUNO, :vex_verdance, ["sad", "I had to let somebody go this year. He watered the ferns. The book said it was him, and I believed the book."], ["neutral", "He writes to me. He's fine. I'm not, very. Can we just fight?"])
    add.(:JUNO, :two_masters, ["neutral", "You held my gates against Hollis. And the next month you held a gate open for him. I tried to be normal about it."], ["serious", "I can't be. So."])
    add.(:JUNO, :third_road, ["happy", "You know what I tell people about you? That you fixed a river. Not the badges. The river."], ["serious", "Today I'm fixing you. ...That came out wrong. Ready?"])
    add.(:JUNO, :beaten, ["happy", "Ha! What a rush! Keep climbing, \\PN—I'll be screaming from the front row!"])                                                    # G
    add.(:JUNO, :crowned, ["crying", "We grew up two fields apart! Two fields! Somebody tell my gran! ...I'm so happy I could bite something."])

    add.(:REID, :hello, ["happy", "Same two rookies from Ferrow's pier—except now all seven kingdoms are on their feet!"], ["happy", "Mina's up in row three holding a sign she painted at two in the morning. Full power, \\PN!"])            # G
    add.(:REID, :turn_in, ["serious", "Eighteen badges solo. Every bruise since the Ore-Bridge, carried on my own back."], ["angry", "Didn't need your pity on that bridge, and I don't need it under these lights. Fight me!"])                    # G
    add.(:REID, :cover, ["neutral", "You lied to Tessa's face for me. She still brings it up. I still haven't said thank you."], ["happy", "I'm no good at saying things. I'm getting pretty good at this."])
    add.(:REID, :reid_back, ["neutral", "I said on that bridge I'd pay you back. Frostwick was me paying you back."], ["happy", "So we're square. Which means I don't have to be nice about this."])
    add.(:REID, :let_cross, ["neutral", "You didn't stop me on that bridge. I was so angry with you. I wanted you to stop me."], ["serious", "Then I had to turn round by myself. ...Anyway. Try and stop me now."])
    add.(:REID, :hold_square, ["neutral", "You stayed with Mina that night, and I ran down the stairs like a hero and lost six to nothing."], ["happy", "I've won a few since. Want to see?"])
    add.(:REID, :beaten, ["happy", "...Heh. Still half a step faster than me."], ["serious", "Don't waste it, \\PN. Go and win it. For both of us."])                                             # ~G
    add.(:REID, :crowned, ["happy", "Best battle of my life! ...I'm not even sad. Is that weird? Go on, put your arm up. They want you to put your arm up."])                                     # ~G

    add.(:TESSA, :hello, ["neutral", "I've got a page on you for every town, and I can't make them add up."], ["smug", "So I thought I'd try this."])
    add.(:TESSA, :cover, ["serious", "You broke my trust on that bridge, \\PN—so I'm not stepping aside for your tidy happy ending."], ["angry", "We started on the same salt road. Now prove your conviction can beat mine face-to-face!"])     # G
    add.(:TESSA, :let_cross, ["angry", "You watched him walk over to them, and you didn't say a word. I wrote that down twice."], ["serious", "So no, I'm not here for the trophy."])
    add.(:TESSA, :convoy, ["neutral", "I read what you signed in Mirefen. All of it, both sides. I don't think you did."], ["serious", "You should read things before you sign them. You should also duck."])
    add.(:TESSA, :easy_money, ["neutral", "Lumen's winter money. The south gate. I've got two dates with a line under them, and you were in town for both."], ["serious", "I haven't asked you. I'm not going to ask you here. Ball out."])
    add.(:TESSA, :light_fingers, ["neutral", "Mirefen's crates. A courier's name. I've been drawing lines between things, and I don't like where they cross."], ["serious", "Tell me I'm wrong after this. I'd love to be wrong."])
    add.(:TESSA, :beaten, ["neutral", "...Alright. You didn't flinch once."], ["serious", "We're still not even. But don't you dare waste that win."])                                             # ~G
    add.(:TESSA, :crowned, ["happy", "Fine. FINE. Last page. 'They won.' ...I'm underlining it. Don't look so pleased."])

    add.(:MILA, :hello, ["happy", "Hear that racket in the upper stands?! Frostwick's whole sled-crew brought cowbells!"], ["serious", "We survived a blizzard, a flood, and an airship raid—now let's give 'em a storm to remember!"])      # G
    add.(:MILA, :stop_solis, ["sad", "Orin's airships rebuilt Gran's roof while my town froze, \\PN... I can't just forget that."], ["serious", "I HAVE to know—right here in front of everyone—if you're strong enough to hold!"])              # ~G
    add.(:MILA, :frostwick, ["happy", "There's forty people up in those stands who'd be under the snow if you'd gone left instead of right. They've brought cowbells."], ["smug", "They're cheering for me, though. I checked."])
    add.(:MILA, :rush_vault, ["neutral", "You went for the vault, and Mina stood in that square and watched Reid lose. She didn't talk for two days. I gave her my coat."], ["serious", "I never told you that. I'm telling you now, and then I'm going to beat you, and then we're fine."])
    add.(:MILA, :let_cross, ["sad", "He asked me if you'd said anything. After the bridge. I said I was sure you'd wanted to."], ["serious", "Did you? No, don't tell me. Fight first."])
    add.(:MILA, :sled_pack, ["happy", "The pack still goes nuts when they hear your name! I had to leave them outside, they'd have eaten the banners!"], ["smug", "I'll have to do."])
    add.(:MILA, :beaten, ["happy", "WHOA—what a match! Go take the whole trophy, \\PN—drinks are on Frostwick!"])                                                     # G
    add.(:MILA, :crowned, ["happy", "Listen to those cowbells! They don't even care that I lost! Come here, come HERE, you're getting hugged!"])

    add.(:ROMAN, :hello, ["smug", "Told Orin I didn't need him clearing you out of my bracket. Rigged crowns are for amateurs."], ["smug", "Eighteen badges. Zero excuses, \\PN. Let's settle this!"])                                    # G
    add.(:ROMAN, :roman_clean, ["smug", "Told Orin I didn't need him clearing you out of my bracket. Rigged crowns are for amateurs."], ["serious", "Remember Lumen's morning after? I told you not to bring speeches—bring six real Pokémon."],
         ["smug", "Eighteen badges. Zero excuses, \\PN. Let's settle this!"])                                                                                          # G
    add.(:ROMAN, :gates, ["neutral", "You beat me at Verdance's gates with a whole town watching. I got a letter about it. From a child."], ["smug", "She said I tried hard. Let's settle this."])
    add.(:ROMAN, :easy_money, ["deadpan", "Your kit's worth more than my flat. I've done the sums. I did them twice."], ["smug", "I don't care where it came from. I care if it's enough."])
    add.(:ROMAN, :beaten, ["serious", "...Clean match. Six real Pokémon. Don't embarrass yourself in the next one."])                                                    # ~G
    w[:ROMAN][:crowned] = ["Narration: Roman recalls his ace without a word, pauses at the tunnel arch, and glances back once.",                                       # G
                           "Narration: He gives a single quiet nod of pure, unvarnished respect."]                                                                     # G

    add.(:HARLAN, :hello, ["neutral", "I don't have to play the early rounds. I asked."], ["serious", "I'd rather know now."])
    add.(:HARLAN, :beaten, ["happy", "...Good. Better here than up there. Go on. It's your floor now."])
    w[:HARLAN][:crowned] = []                                                                                                                                          # the event has his line
    WORDS = w.freeze
  end
end
