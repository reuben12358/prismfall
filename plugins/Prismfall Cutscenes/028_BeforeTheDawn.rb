#===============================================================================
# Prismfall - twelve down, six to go (Claude, 2026-12-28; the words are Gemini's, PF-77 section 7)
#
# Before the third team of the Eighteen, somebody says one thing, and who it is depends on who you've been:
#   you kept Velmora wild          Harlan, who comes up the aisle for it if he isn't beside you already
#   you went to the nearest hand   whoever is beside you (your partner; Harlan if you sent them up to the stands)
#   you kept the count             Orin, who hasn't left the ring
# Once: not again if you lose to the Dawn and stand up. Nobody says it if none of the towns turned out and the line is about them, and
# nobody says anything on Ruin: by then they've all gone.
#===============================================================================
module Prismfall
  module BeforeTheDawn
    FLAG   = :rb_ch20_before_dawn
    HARLAN = "RB Harlan (Crucible)"
    LINES  = {
      :land   => ["serious", "Last six, and the air smells like open rain. Show Arceus the wild can hold its own!"],
      :people => ["happy",   "Hear the stands shouting from outside?! Last six, \\PN, every town's watching this ring!"],
      :sums   => ["neutral", "One final count, Champion. Prove a mortal steward can bear the full weight of Dawn."]
    }.freeze
    NAMES = { :HARLAN => "Champion Harlan", :ORIN => "Director Orin", :REID => "Reid", :ROMAN => "Roman", :TESSA => "Tessa", :MILA => "Mila" }.freeze

    module_function

    def alone?; return pf_chose?(:ch20_door, :alone) ? true : false; end

    # [who, how, what], or nil when there's nobody to say it or it wouldn't be true
    def line
      return nil if Prismfall::Tallies.ruin?
      lead = Prismfall::Beliefs.lead
      return nil if !lead || (lead == :people && Prismfall::EarnedEnding.empty_ring?)
      who = case lead
            when :land then :HARLAN
            when :sums then :ORIN
            else alone? ? :HARLAN : Prismfall::Reboot.finale_partner[0].to_s.sub("RIVAL_", "").to_sym
            end
      return [who, *LINES[lead]]
    end

    def say
      return if pfm?(FLAG)
      who, how, what = line
      return if !who
      pfm_set(FLAG)
      harlan_comes_up if who == :HARLAN
      pbMessage(format("\\pf[%s,%s]%s: %s", who, how, NAMES[who], _INTL(what)))
    end

    # up the aisle to your left hand; the ending's own scenes take him from wherever he is
    def harlan_comes_up
      e = pfm_event(HARLAN)
      return if !e
      e.moveto(11, 17) if e.opacity == 0
      steps = [e.y - 14, 0].max
      return if steps == 0
      pbMoveRoute(e, [PBMoveRoute::THROUGH_ON, PBMoveRoute::OPACITY, 255, PBMoveRoute::CHANGE_SPEED, 3] + ([PBMoveRoute::UP] * steps) + [PBMoveRoute::TURN_UP])
      t0 = System.uptime
      while e.move_route_forcing && System.uptime - t0 < 4
        Graphics.update; Input.update; pbUpdateSceneMap
      end
    end
  end
end
