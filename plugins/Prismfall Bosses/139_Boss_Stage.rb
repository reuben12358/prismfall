#===============================================================================
# Prismfall Bosses - how a boss that stands on a map meets you, and how it goes.  (Claude 2027-01-02)
#
# The 46 of the Boss Wave used to do it in two boxes of narration, one before the fight and one after.  Nobody narrates on the
# map (user_preferences, the WARNING-only law), so they act it: it turns round, it does what a thing that size does, it
# cries, and when it's beaten it leaves the way it would.
#   Prismfall::BossStage.meet(get_self, :KRICKETUNE, 1, :call)
#   Prismfall::BossStage.leave(get_self, :walk)
#===============================================================================
module Prismfall
  module BossStage
    module_function

    # what it does when it sees you: [balloon over its head, hops, sound, [shake power, speed, length]]
    MEET = {
      :hop   => [:exclaim, 2, "Player jump", nil],             # small and cross
      :call  => [:music,   1, nil,           nil],             # it sings, or rings, or shrieks
      :stamp => [:anger,   2, "Anim/Earth4", [3, 8, 10]],      # the floor knows about it
      :rear  => [:anger,   1, nil,           [2, 6, 6]],       # comes up at you
      :still => [:dots,    0, nil,           nil]              # only looks
    }
    # how it goes: [sound, squares it hops away in one go, how fast it fades]
    LEAVE = {
      :walk   => [nil,           0, 32],                       # turns its back and goes
      :fly    => ["Anim/Wind1",  2, 48],
      :dig    => ["Anim/Earth4", 0, 24],
      :splash => ["Anim/Water1", 1, 64],
      :fade   => [nil,           0, 16]                        # isn't there any more
    }

    def meet(who, species, form = 0, how = :rear)
      balloon, hops, se, shake = MEET[how] || MEET[:rear]
      return cry(species, form) if !who || !who.respond_to?(:turn_toward_player)
      who.turn_toward_player
      cry(species, form)
      pf_emote(who, balloon) rescue nil
      hops.times do
        pbSEPlay(se, 80) if se
        $game_screen.start_shake(*shake) if shake && $game_screen
        act(who, [PBMoveRoute::JUMP, 0, 0])
      end
      hold(hops == 0 ? 1.0 : 0.35)
    end

    def leave(who, how = :walk)
      se, squares, step = LEAVE[how] || LEAVE[:walk]
      return if !who || !who.respond_to?(:turn_toward_player)
      hold(0.25)
      who.turn_away_from_player if how == :walk || how == :fly
      hold(0.25) if how == :walk
      pbSEPlay(se, 80) if se
      act(who, [PBMoveRoute::THROUGH_ON, PBMoveRoute::JUMP, 0, -squares]) if squares > 0
      left = 255
      while left > 0
        left = [left - step, 0].max
        who.instance_variable_set(:@opacity, left)
        hold(0.03)
      end
    end

    def cry(species, form); Pokemon.play_cry(species, form); rescue StandardError; nil; end

    # it does this, and the scene waits for it (two seconds at the very most)
    def act(who, route)
      pbMoveRoute(who, route)
      60.times do
        break if !who.move_route_forcing
        tick
      end
    end

    def hold(seconds)
      (seconds * 30).round.times { tick }
    end

    def tick
      Graphics.update
      Input.update
      pbUpdateSceneMap if defined?(pbUpdateSceneMap)
    end
  end
end
