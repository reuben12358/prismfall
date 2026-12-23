#===============================================================================
# PRISM_KNOWS=1: the challenger has lost to these people before (Claude, 2026-12-23)
#-------------------------------------------------------------------------------
# The Ruin route's rules (Bosses 134) bite before anybody explains them, and the tests' pilots never learned: with Roman in front of
# Tessa's Corviknight they aimed fire at the bird and hit a Tyranitar with it, every turn, and lost. A person does that once. This
# one picks each move by what it does to whoever it's really going to hit: Roman's while he's standing in front, both for a move
# that hits both, 40% less for one Tessa has already written down; it doesn't spend two moves where one will do, and it opens with
# Fake Out. Switching, items and the Mega are still the game's own AI. Damage is the plain formula, no abilities: it's a person's
# guess and not the engine's sum.
#===============================================================================
if ENV["PRISM_KNOWS"] == "1"
  module WRKnows
    STAGE = lambda { |n| (n >= 0) ? (2.0 + n) / 2 : 2.0 / (2 - n) }
    HITS  = { "HitTwoTimes" => 2, "HitTwoToFiveTimes" => 3.1, "HitThreeTimesPowersUpWithEachHit" => 5.0 }.freeze

    module_function

    def share(battle, u, m, t, spread)
      return 0.0 if m.statusMove? || !t || t.fainted?
      type = (m.pbCalcType(u) rescue m.type)
      eff = Effectiveness.calculate(type, *t.pbTypes(true)).to_f / Effectiveness::NORMAL_EFFECTIVE
      return 0.0 if eff == 0 || (type == :GROUND && t.airborne?)
      phys = m.physicalMove?(type)
      atk = (phys ? u.attack * STAGE.call(u.stages[:ATTACK]) : u.spatk * STAGE.call(u.stages[:SPECIAL_ATTACK]))
      dfn = (phys ? t.defense * STAGE.call(t.stages[:DEFENSE]) : t.spdef * STAGE.call(t.stages[:SPECIAL_DEFENSE]))
      dmg = ((((2.0 * u.level / 5) + 2) * [m.power, 40].max * (HITS[m.function_code] || 1) * atk / dfn) / 50 + 2) * eff
      dmg *= 1.5 if u.pbHasType?(type)
      dmg *= 0.5 if phys && u.status == :BURN
      dmg *= 0.75 if spread
      dmg *= Prismfall::Bosses::RuinRoute::NOTES_MULT if Prismfall::Bosses::RuinRoute.noted?(m, u, t)
      wall = t.pbOwnSide.effects[phys ? PBEffects::Reflect : PBEffects::LightScreen] > 0
      dmg *= 0.67 if wall && m.function_code != "RemoveScreens" && !u.hasActiveAbility?(:INFILTRATOR)
      acc = (m.accuracy == 0) ? 1.0 : [m.accuracy / 100.0 * STAGE.call(u.stages[:ACCURACY]) / STAGE.call(t.stages[:EVASION]), 1.0].min
      return [dmg * acc / t.hp, 1.15].min
    end

    # who's standing in front, or nil
    def front(battle)
      rr = Prismfall::Bosses::RuinRoute
      m = rr.memo(battle)
      return nil if !m || !m[:pair] || !rr.with?(m, :RIVAL_ROMAN)
      up = rr.theirs(battle)
      return (up.length < 2) ? nil : up.find { |x| rr.of?(battle, x, :RIVAL_ROMAN) }
    end

    # what's already coming to each of them this turn: index => share
    def coming; return @coming ||= {}; end

    def choose(battle, idx)
      u = battle.battlers[idx]
      foes = battle.allOtherSideBattlers(idx).reject(&:fainted?)
      mate = battle.allSameSideBattlers(idx).find { |b| b.index != idx && !b.fainted? }
      wall = front(battle)
      @coming = {} if @turn != [battle.object_id, battle.turnCount] || idx == 0
      @turn = [battle.object_id, battle.turnCount]
      best = nil
      u.moves.each_with_index do |m, i|
        next if !m.id || !battle.pbCanChooseMove?(idx, i, false)
        td = m.pbTarget(u)
        if td.num_targets > 1
          v = foes.sum { |f| gain(share(battle, u, m, f, foes.length > 1 || mate), f) }
          v -= 1.1 * share(battle, mate, m, mate, true) if mate && td.id == :AllNearOthers
          opts = [[v, foes[0]]]
        elsif td.num_targets == 1 && td.targets_foe
          opts = foes.map do |f|
            real = wall || f
            v = gain(share(battle, u, m, real, false), real)
            v = 0.75 if m.function_code == "FlinchTargetFailsIfNotUserFirstTurn" && u.turnCount == 0 && !real.pbHasType?(:GHOST)
            v += 0.12 if m.priority > 0 && v >= 1.0
            v += 0.45 if m.function_code == "RemoveScreens" && v > 0 && f.pbOwnSide.effects[PBEffects::Reflect] > 1        # Astrid's wall first
            [v, f]
          end
        else
          next
        end
        opts.each { |v, f| best = [v, i, f] if !best || v > best[0] }
      end
      return if !best || best[0] <= 0.05
      battle.pbRegisterMove(idx, best[1], false)
      battle.pbRegisterTarget(idx, best[2].index)
      m = u.moves[best[1]]
      hit = (m.pbTarget(u).num_targets > 1) ? foes : [wall || best[2]]
      hit.each { |f| coming[f.index] = coming[f.index].to_f + share(battle, u, m, f, hit.length > 1) }
    end

    # a hit's worth: what's left to take, and more for finishing it
    def gain(s, foe)
      left = [1.0 - coming[foe.index].to_f, 0.0].max
      return (s >= left && left > 0.05) ? left + 0.4 : [s, left].min
    end
  end

  class Battle::AI
    alias wrk_command pbDefaultChooseEnemyCommand unless method_defined?(:wrk_command)
    def pbDefaultChooseEnemyCommand(idx)
      wrk_command(idx)
      return if @battle.opposes?(idx)
      WRKnows.choose(@battle, idx) if @battle.choices[idx][0] == :UseMove
    end
  end
end
