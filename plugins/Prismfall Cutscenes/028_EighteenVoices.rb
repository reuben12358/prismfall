#===============================================================================
# Prismfall - somebody speaks as each of the three teams comes down (Claude, 2026-12-28 and 30; the words are Gemini's, PF-77 section 7 and
# PF-78 section 3.4)
#
#   the Tide      Harlan, who comes up the aisle for it if he isn't beside you already
#   the Eclipse   Orin, who hasn't left the ring
#   the Dawn      it depends on who you've been:
#                   you kept Velmora wild          Harlan
#                   you went to the nearest hand   whoever is beside you (your partner; Harlan if you sent them up to the stands). If none of the
#                                                  towns turned out, they say something that isn't about the towns
#                   you kept the count             Orin
# Each of them once: not again if you lose and stand up. Nobody says anything on Ruin: by then they've all gone.
#===============================================================================
module Prismfall
  module EighteenVoices
    FLAGS  = [:rb_ch20_before_tide, :rb_ch20_before_eclipse, :rb_ch20_before_dawn].freeze
    HARLAN = "RB Harlan (Crucible)"
    NAMES  = { :HARLAN => "Champion Harlan", :ORIN => "Director Orin", :REID => "Reid", :ROMAN => "Roman", :TESSA => "Tessa", :MILA => "Mila" }.freeze
    TIDE    = ["neutral", "Six Plates stepping out: sea, frost, loam, spark, wing, and glen. Show it the land!"].freeze
    ECLIPSE = ["shocked", "Steel, venom, shadow, and wyrm... every storm we feared. It asks what we do in the dark!"].freeze
    DAWN    = {
      :land    => ["serious", "Last six, and the air smells like open rain. Show Arceus the wild can hold its own!"],
      :people  => ["happy",   "Hear the stands shouting from outside?! Last six, \\PN, every town's watching this ring!"],
      :sums    => ["neutral", "One final count, Champion. Prove a mortal steward can bear the full weight of Dawn."],
      :nobody  => ["neutral", "The last six, and the blank facet at the end! No borrowed miracle left. Just your team!"]      # no town came, or you've never been asked anything
    }.freeze

    module_function

    def alone?; return pf_chose?(:ch20_door, :alone) ? true : false; end

    def beside; return alone? ? :HARLAN : Prismfall::Reboot.finale_partner[0].to_s.sub("RIVAL_", "").to_sym; end

    # [who, how, what] before team i, or nil when there's nobody left to say it
    def line(i)
      return nil if Prismfall::Tallies.ruin?
      return [:HARLAN, *TIDE] if i == 0
      return [:ORIN, *ECLIPSE] if i == 1
      lead = Prismfall::Beliefs.lead
      lead = :nobody if !lead || (lead == :people && Prismfall::EarnedEnding.empty_ring?)
      who = { :land => :HARLAN, :sums => :ORIN }[lead] || beside
      return [who, *DAWN[lead]]
    end

    def say(i)
      return if pfm?(FLAGS[i])
      who, how, what = line(i)
      return if !who
      pfm_set(FLAGS[i])
      harlan_comes_up if who == :HARLAN
      pbMessage(format("\\pf[%s,%s]%s: %s", who, how, NAMES[who], _INTL(what)))
    end

    # up the aisle to your left hand; the ending's own scenes take him from wherever he is
    def harlan_comes_up
      e = pfm_event(HARLAN) rescue nil                       # the Maps plugin's: a battle test hasn't got it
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
