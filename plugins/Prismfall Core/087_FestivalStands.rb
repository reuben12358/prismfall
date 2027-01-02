#===============================================================================
# Prismfall Core - 087 Who came to watch (Claude, 2026-12-23; voiced by Gemini PF-40, 2027-01-01)
#-------------------------------------------------------------------------------
# The Festival was fought in an empty hall. Now the people of the road are in the seats, and who's there is up to you: nobody
# from the Glass Dunes if you held the line there, no baker if you never caught his thief. An empty seat is somebody
# you could have met. Before each match two of them shout; no one shouts twice, and not again if you lose and come back.
# They're on their feet when you win, and they run when the floor goes (Ch19's last scene, story_reboot_ch19.py).
#
# Reuben, 2026-12-23: "how involved in the endings are the other characters in the story? seems like only the main
# ensemble/cast of 8 give a shit". The 29 who can enter are Core 083's; these are everybody else.
#
# The events are on 491, one a person, "RB Stands: MINA" (mapgen/layouts/story_zzz_festival_stands.py), each there while
# `Condition: in_stands(:MINA)`. To add somebody: a line here, a seat there. Voiced by Gemini (PF-40).
#===============================================================================
module Prismfall
  module FestivalStands
    PREFIX = "RB Stands: "

    module_function

    def deed?(k)
      d = FestivalWeb::DEEDS[k]
      return d ? FestivalWeb.did?(d[:if]) : false
    end

    # [name on the box, what they shout (nil: they didn't come), true if it's about something you did]
    def person(who)
      case who
      when :MINA
        return ["Mina", ["He told me what you said on that bridge. You LIED! To a Warden!", "...Thank you. Now WIN!"], true] if deed?(:cover)
        return ["Mina", ["I asked you to look out for him!", "...Still the ferry kid, though. Go ON, then!"], true] if deed?(:let_cross)
        return ["Mina", ["He says you were right to turn him in. Says it real slow.", "Still cheering! Knock 'em flat!"], true]
      when :EDDA
        return ["Captain Edda", ["Nine hundred rookies I've ferried across, and I never once came to watch the finish!", "Don't you dare send me back to the pier early!"], false]
      when :GRAN
        return ["Mila's Grandmother", ["Mila told me I'm not allowed to be nice to you today.", "Wool blanket under your seat. No idea how it got there."], true] if deed?(:stop_solis)
        return ["Mila's Grandmother", ["Forty winters, never once shut that waystation. Shut it for this.", "Anyone freezes tonight, it's on your head, child. Be quick!"], true]
      when :NURSE
        return ["Lowlight Nurse", ["It's warm in here, that's all. That's why I brought the little ones."], true] if deed?(:vex_lumen)
        return ["Lowlight Nurse", ["All forty winter coats arrived! Not one cough since the new year!", "Got nobody to patch up! It's marvellous!"], true]
      when :PERRIN
        return ["Perrin", ["You still owe me a brick oven!", "Said it nicely! Mostly! Now win!"], true] if deed?(:vault)
        return ["Perrin", ["Baked rye loaves for the whole row! Nobody's allowed to cry on the crust!"], false]
      when :HASK
        return ["Foreman Hask", ["Never laid eyes on you before in my life!", "Tear the roof off, total stranger!"], true] if deed?(:deal)
        return ["Foreman Hask", ["Pinned your Harbour survey to my wall! I throw darts at it!", "My aim got sharp! Yours better be too!"], true]
      when :TIBB
        return ["Weaver Tibb", ["That moth wouldn't stay home. Curled up right under my hat.", "Never seen a match before. Give it a good one!"], true] if deed?(:moths_them)
        return ["Weaver Tibb", ["Five moths parked on my best wool won't budge. Promised I'd bring back who won."], true] if deed?(:moths_proof)
        return ["Weaver Tibb", ["Tamsin left me watching the Loomhouse. Said it was my wool too.", "So I locked the bolt and caught the cart!"], true]
      when :UNCLE
        return ["Kettle Uncle", ["Stewards said no brass kettles past the gate!", "Anyone in row four want hot tea?"], false]
      when :GIRL
        return ["Refugee Girl", ["He wanted to watch! Never seen a real Champion! He's a Skiddo!"], false]
      when :SKIPPER
        return ["Rimeholt Skipper", ["No harbour left, so thirty-one of us rode in by sled! One sled!"], true] if deed?(:kyogre_sea)
        return ["Rimeholt Skipper", ["We take turns sitting out on the ice, case it gets lonely down there.", "Mate's covering my Wednesday. Don't waste it!"], true] if deed?(:kyogre_sleep)
        return ["Rimeholt Skipper", ["Big fella's parked right in the slipway, so nobody's fishing! We all came!", "How are the stadium sausages?"], true]
      when :SOLDIERS
        return nil if !deed?(:ceasefire)
        return ["Ashkaar Soldier", ["Meet Ulla! Six days staring down opposite ends of a sled!", "Isenmar Soldier: He's wearing my dry boots. I want them back after."], true]
      when :CLERK
        return ["Directorate Clerk", ["I called in sick!", "Coughed right past Commander Hollis at the gate, and he saluted me!"], false]
      when :MINER
        d = FestivalWeb.draw
        return ["Ironreach Miner", ["Shut the whole pit for this! KAITO! KAITO! Sorry, you too! KAITO!"], false] if d[:foes].include?(:KAITO)
        return ["Ironreach Miner", ["Shut the whole pit for Kaito, and he went and got knocked out!", "Took a show of hands. You're our pick now!"], false] if d[:seeds].include?(:KAITO)
        return ["Ironreach Miner", ["Shut the whole pit for Kaito, and he didn't even make the draw!", "Took a show of hands. You're our pick now!"], false]
      when :BAKER
        return nil if !deed?(:nickit)
        return ["Saltmere Baker", ["That fox you nabbed? Put it on the payroll! Runs my deliveries!", "Half the pies even arrive!"], true]
      when :ORCHARD
        return nil if !FestivalWeb.did?(:sq08_heracross_driven)
        return ["Orchard Keeper", ["Best cider pressing in thirty years, thanks to you! Brought a keg!", "Stewards confiscated the keg!"], true]
      when :OCTAVE
        return nil if !deed?(:octave_four)
        return ["Chorister", ["You chased the Travelling Choir across Velmora, so we came for you!", "Land a clean hit! We'll hold the harmony!"], true]
      when :LUMEN
        return ["Lumen Shopkeeper", ["You stepped straight on my boot the night the grid died!", "Best bruise of my life! Give 'em one too!"], true] if deed?(:hold_square)
        return ["Lumen Shopkeeper", ["Four hours singing in that pitch-black square. We sounded dreadful.", "Time to make proper noise! COME ON!"], true]
      when :HERDER
        return nil if !deed?(:banner)
        return ["Bone-Carter", ["That's our banner on your pack! We only LENT it!", "Ah, forget it. It's yours. WIN!"], true]
      when :WOOPER
        return nil if deed?(:strike)              # Corvin's patients (Ch6): well again once the water's clean
        return ["Wooper", nil, false]
      end
      return nil
    end

    EVERYBODY = %i[MINA EDDA GRAN NURSE PERRIN HASK TIBB UNCLE GIRL SKIPPER SOLDIERS CLERK MINER BAKER ORCHARD OCTAVE LUMEN HERDER WOOPER].freeze
    # The ones you've known longest go first, and the last word before the final goes to a grandmother.
    KEPT = { 1 => %i[EDDA MINA], 4 => %i[NURSE GRAN] }.freeze

    def here?(who)
      return false if !defined?(FestivalWeb) || !$PokemonGlobal || Tallies.ruin?
      return !person(who).nil?
    end

    # The two who shout before round n: what you did first, then the rest, in the order of the list
    def shouting(n)
      return KEPT[n] if KEPT[n]
      rest = (EVERYBODY - KEPT.values.flatten).select { |w| here?(w) && person(w)[1] }
      rest = rest.each_with_index.sort_by { |w, i| [person(w)[2] ? 0 : 1, (i * 5) % rest.length, i] }.map(&:first)
      return rest[(n - 2) * 2, 2] || []
    end

    def seat(who); return FestivalWeb::Floor.find(PREFIX + who.to_s); end

    # Round n is about to start. Once a round, however many times you play it.
    def shout(n)
      done = (FestivalWeb.draw[:shouted] ||= [])
      return if done.include?(n)
      done.push(n)
      shouting(n).each do |who|
        name, say, = person(who)
        next if !say
        pbSEPlay("Cries/SKIDDO") if who == :GIRL
        FestivalWeb::Floor.go({ seat(who) => [PBMoveRoute::TURN_TOWARD_PLAYER, PBMoveRoute::JUMP, 0, 0] })
        say.each { |t| pbMessage(t.start_with?("Isenmar Soldier: ") ? _INTL(t) : "#{name}: " + _INTL(t)) }
        FestivalWeb::Floor.go({ seat(who) => [PBMoveRoute::TURN_UP] }) if seat(who) && seat(who).y >= 15
      end
    end

    def seats
      evs = ($game_map && $game_map.respond_to?(:events)) ? $game_map.events.values : []
      return evs.select { |e| e.name.start_with?(PREFIX) && !e.character_name.to_s.empty? }
    end

    # You won: they're all on their feet.
    def cheer
      return if seats.empty?
      pbSEPlay("Crowd cheer", 80)
      seats.each_with_index { |e, i| pbMoveRoute(e, [PBMoveRoute::WAIT, i % 5] + [PBMoveRoute::JUMP, 0, 0, PBMoveRoute::WAIT, 2] * 3) }
      pbWait(1.2)
    end

    # The floor's gone. Out, by the sides.
    def run
      return if seats.empty?
      pbSEPlay("Crowd gasp", 90)
      seats.each_with_index do |e, i|
        way = (e.x < 12) ? PBMoveRoute::LEFT : PBMoveRoute::RIGHT
        steps = [(e.x < 12) ? e.x - 2 : 22 - e.x, 1].max
        pbMoveRoute(e, [PBMoveRoute::THROUGH_ON, PBMoveRoute::WAIT, i % 4, PBMoveRoute::CHANGE_SPEED, 5] + [way] * steps + [PBMoveRoute::OPACITY, 0])
      end
    end
  end

  # Before each match, and after a win
  module FestivalWeb
    class << self
      alias pf_stands_fight fight unless method_defined?(:pf_stands_fight)
      def fight(who, n)
        won = pf_stands_fight(who, n)
        FestivalStands.cheer if won
        return won
      end

      alias pf_stands_round round unless method_defined?(:pf_stands_round)
      def round(n)
        draw                                                          # (round one: Harlan says his piece first, from the dais)
        if n == 1 && !draw[:greeted]
          draw[:greeted] = true
          lines(harlan_says(:dais))
        end
        FestivalStands.shout(n)
        return pf_stands_round(n)
      end
    end
  end
end

if defined?(Prismfall::Conditions::FUNCTIONS) && !Prismfall::Conditions::FUNCTIONS.frozen?
  Prismfall::Conditions::FUNCTIONS["in_stands"] = [1, proc { |k| Prismfall::FestivalStands.here?(k.to_sym) }]
end
