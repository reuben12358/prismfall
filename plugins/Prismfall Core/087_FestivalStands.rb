#===============================================================================
# Prismfall Core - 087 Who came to watch (Claude, 2026-12-23)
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
# `Condition: in_stands(:MINA)`. To add somebody: a line here, a seat there. All lines are stand-ins for Gemini.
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
        return ["Mina", ["I asked you to look after him!", "...You're still the ferry kid. Go ON, then!"], true] if deed?(:let_cross)
        return ["Mina", ["He says you were right to tell on him. He says it really slowly.", "I'm still cheering! Hit them with everything!"], true]
      when :EDDA
        return ["Captain Edda", ["Nine hundred rookies I've had over that water, and I've never once come to see how it ended!", "Don't you dare send me home early!"], false]
      when :GRAN
        return ["Mila's Grandmother", ["Mila says I'm not to be nice to you.", "There's a blanket under your seat. I don't know how it got there."], true] if deed?(:stop_solis)
        return ["Mila's Grandmother", ["Forty years, and I've never once shut that waystation. I shut it for this.", "If anybody freezes tonight it's your fault, child. So be quick."], true]
      when :NURSE
        return ["Lowlight Nurse", ["It's warm in here. That's all. That's why I brought them."], true] if deed?(:vex_lumen)
        return ["Lowlight Nurse", ["We got the coats! All forty! Nobody's been ill since the new year!", "I've got nothing to do! It's marvellous!"], true]
      when :PERRIN
        return ["Perrin", ["You owe me an oven!", "I mean it nicely! Mostly! Come on!"], true] if deed?(:vault)
        return ["Perrin", ["I've baked for the whole row! Nobody's allowed to cry on it!"], false]
      when :HASK
        return ["Foreman Hask", ["Never seen you before in my life!", "Go on, stranger!"], true] if deed?(:deal)
        return ["Foreman Hask", ["That survey of yours is up on my wall! I throw darts at it!", "I've got very good! You'd better be, too!"], true]
      when :TIBB
        return ["Weaver Tibb", ["The moth wouldn't stay at home. It's under my hat.", "It's never seen a fight. Do a good one."], true] if deed?(:moths_them)
        return ["Weaver Tibb", ["There's five moths sat on my best wool who won't come out. I said I'd tell them who won."], true] if deed?(:moths_proof)
        return ["Weaver Tibb", ["Tamsin left me in charge of the Loomhouse. She said it was my wool too.", "So I've shut it. I'm here."], true]
      when :UNCLE
        return ["Kettle Uncle", ["They said no kettles in the arena!", "Does anybody want tea?"], false]
      when :GIRL
        return ["Refugee Girl", ["He wanted to see! He's never seen a Champion! He's a Skiddo!"], false]
      when :SKIPPER
        return ["Rimeholt Skipper", ["We've got no harbour left, so we came by sled! Thirty-one of us! It was one sled!"], true] if deed?(:kyogre_sea)
        return ["Rimeholt Skipper", ["We take turns sitting out on the ice, in case it's lonely under there.", "Somebody's doing my Wednesday. Don't waste it!"], true] if deed?(:kyogre_sleep)
        return ["Rimeholt Skipper", ["It's sat right where the boats go, so nobody's working! So we've all come!", "What are the sausages like?"], true]
      when :SOLDIERS
        return nil if !deed?(:ceasefire)
        return ["Ashkaar Soldier", ["This is Ulla! We spent six days at opposite ends of a sled!", "Isenmar Soldier: He's wearing my boots. I want them back after."], true]
      when :CLERK
        return ["Directorate Clerk", ["I'm off sick!", "I walked right past Commander Hollis at the gates, and I coughed, and he saluted me!"], false]
      when :MINER
        d = FestivalWeb.draw
        return ["Ironreach Miner", ["We've shut the pit for this! KAITO! KAITO! Sorry. You too! KAITO!"], false] if d[:foes].include?(:KAITO)
        return ["Ironreach Miner", ["We shut the whole pit to watch Kaito, and he's only gone and lost!", "So we had a vote. You've got us."], false] if d[:seeds].include?(:KAITO)
        return ["Ironreach Miner", ["We shut the whole pit to watch Kaito, and he's not even in it!", "So we had a vote. You've got us."], false]
      when :BAKER
        return nil if !deed?(:nickit)
        return ["Saltmere Baker", ["That fox you caught? I gave it a job! It does deliveries!", "Half of them arrive!"], true]
      when :ORCHARD
        return nil if !FestivalWeb.did?(:sq08_heracross_driven)
        return ["Orchard Keeper", ["Best pressing in thirty years, thanks to you! I brought you a barrel!", "They took the barrel!"], true]
      when :OCTAVE
        return nil if !deed?(:octave_four)
        return ["Octave Singer", ["You came to hear every one of us, so we've all come to hear you!", "Hit something! We'll do the tune!"], true]
      when :LUMEN
        return ["Lumen Shopkeeper", ["You stood on my foot in that square the night it went dark!", "I've never been so glad of anything! Do it to them!"], true] if deed?(:hold_square)
        return ["Lumen Shopkeeper", ["We were four hours in that square in the dark. We sang. We were awful.", "Our turn to be loud again! COME ON!"], true]
      when :HERDER
        return nil if !deed?(:banner)
        return ["Bone-Carter", ["That's our banner! That one, on the bag! We LENT it!", "No, we didn't. It's yours. WIN!"], true]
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
