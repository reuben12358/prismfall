#===============================================================================
# Prismfall Bosses - boss trainer AI
# Reuben 2026-12-21: "build this ai upgrade" / "for hard, make it so that at
# random, it picks the 2nd most optimal move to make the AI unpredictable"
#-------------------------------------------------------------------------------
# Who: foe-side battlers whose AI is at its best skill (every Warden and story
# boss class has SkillLevel 100, and so do wild bosses), on Standard and Hard.
# Casual, every other trainer and the player's own side (partners, the harness's
# model player) keep v21.1's AI exactly as it was.
#
#  * The pick. v21.1 draws at random among the moves scoring within ~5% of the
#    best. A boss takes its top-scoring move every time; only exact ties are
#    settled by chance. Hard: SECOND_PICK_CHANCE % of turns it uses the next
#    best move instead, when that move scores at least SECOND_PICK_MARGIN of
#    the best (a real option, never a dud) and the best doesn't KO where the
#    other wouldn't (unpredictable, but it never throws a knockout away).
#  * Damage. Every estimate here is the AI's own rough_damage: the real damage
#    formula (stats and stages, abilities, items, weather, terrain, STAB, type
#    chart, burn, screens) with the field effects hooked in
#    (Prismfall Field Effects 007), and no random roll. A move the target is
#    immune to (type, ability, Levitate, Wonder Guard, the field) counts as 0.
#  * Slower and about to faint: when the foe in front outspeeds the boss and
#    one of its known moves KOs it this turn, the boss's priority attacks get
#    DYING_PRIORITY_BONUS (the only attacks that land before it faints).
#  * Who comes in next. After a faint (and whenever it has already decided to
#    switch), each reserve is rated on speed and knockouts against the foe in
#    front: faster and KOs it first, then KOs it and survives the reply, then
#    the lesser cases; slower and KO'd in one hit is marked down. The ace stays
#    last as before (v21.1's ReserveLastPokemon).
#  * Hard, single battles: switch prediction. When the player's Pokémon would
#    fall to the boss's best attack and can't KO the boss back (the spot the
#    AI itself would leave), the boss may attack the reserve the player would
#    most likely bring in (the one that takes the least from that attack)
#    instead. How often is read from the player in this battle: half the time
#    at the first such spot, then (switches + 1) / (spots + 2), from how often
#    the player has actually switched out of one. A player who always switches
#    gets punished for it; one who never does stops being guessed at.
#===============================================================================
module Prismfall
  module BossAI
    SECOND_PICK_CHANCE   = 25     # Hard: % of turns the second-best move is used
    SECOND_PICK_MARGIN   = 0.85   # ...only if it scores at least this share of the best
    PREDICT_CHANCE       = 50     # Hard: % of the time a likely switch is acted on, before the player is read
    DYING_PRIORITY_BONUS = 30     # priority attack when slower and KO'd this turn
    # Rating bonuses for a reserve against the foe in front of it
    RATE_FASTER_KO       = 70
    RATE_KO_SURVIVES     = 60
    RATE_FASTER_HALF     = 40
    RATE_OUTDAMAGES      = 30
    RATE_SLOWER_DIES     = -30
    DETACHED_OFFSET      = 100    # index of a reserve being rated: same side, no effect points at it

    module_function

    def active?(ai)
      return false if $prismfall_bossai_off   # harness A/B runs only (v21.1's AI for comparison); nil in the game
      user = ai.user
      trainer = ai.trainer
      return false if !user || !trainer
      return false if !ai.battle.opposes?(user.index)
      return false if defined?(Prismfall::Difficulty) && Prismfall::Difficulty.casual?
      return trainer.best_skill?
    end

    def hard?
      return defined?(Prismfall::Difficulty) && Prismfall::Difficulty.hard?
    end

    # An AI view of a party Pokémon that is not on the field: a real
    # Battle::Battler (so abilities, items, speed and the field engine all
    # work), at an index nothing in the battle refers to.
    class DetachedAIBattler < Battle::AI::AIBattler
      def initialize(ai, battler)
        @ai          = ai
        @index       = battler.index
        @side        = (@ai.battle.opposes?(@index)) ? 1 : 0
        @battler     = battler
        @party_index = battler.pokemonIndex
      end

      def refresh_battler; end
    end

    def detached(ai, idxBattler, pkmn, idxParty)
      b = Battle::Battler.new(ai.battle, idxBattler + DETACHED_OFFSET)
      b.pbInitPokemon(pkmn, idxParty)
      return DetachedAIBattler.new(ai, b)
    end

    # The choice a boss makes from v21.1's scored choices
    # ([idxMove, score, idxTarget, ...]).
    def pick(ai, choices)
      sorted = choices.sort_by { |c| -c[1] }
      top = sorted[0][1]
      tied = sorted.select { |c| c[1] == top }
      best = tied[ai.pbAIRandom(tied.length)]
      return [best, nil] if !hard?
      pred = predicted_choice(ai, choices, best)
      return [pred, "predicts a switch"] if pred
      if ai.pbAIRandom(100) < SECOND_PICK_CHANCE
        second = sorted.find { |c| c[0] != best[0] }
        if second && second[1] >= Battle::AI::MOVE_BASE_SCORE && second[1] >= top * SECOND_PICK_MARGIN &&
           !(knocks_out?(ai, best) && !knocks_out?(ai, second))
          return [second, "second-best move"]
        end
      end
      return [best, nil]
    end

    # Does this choice KO its target (or, with no single target, any foe)?
    def knocks_out?(ai, choice)
      mv = ai.user.battler.moves[choice[0]]
      return false if !mv || !mv.damagingMove?
      targets = []
      ai.each_foe_battler(ai.user.side) { |b, i| targets.push(b) if choice[2] < 0 || choice[2] == i }
      return targets.any? { |t| ai.prismfall_damage_of(ai.user, t, mv) >= t.hp }
    end

    # What this battle has shown of the player: spots where their Pokémon was
    # in danger, and how many of those they switched out of.
    def reads(battle)
      r = battle.instance_variable_get(:@prismfall_reads)
      if !r
        r = { :spots => 0, :switched => 0, :pending => nil }
        battle.instance_variable_set(:@prismfall_reads, r)
      end
      return r
    end

    # Settle the last danger spot once its turn is over: did the player switch out
    # (the Pokémon that was in danger is still standing, and another is out)?
    def settle_read(battle, foe)
      r = reads(battle)
      pend = r[:pending]
      return if !pend || pend[:turn] >= battle.turnCount
      r[:pending] = nil
      old = battle.pbParty(foe.index)[pend[:party_index]]
      r[:spots] += 1
      r[:switched] += 1 if foe.battler.pokemonIndex != pend[:party_index] && old && !old.fainted?
    end

    def predict_chance(battle)
      r = reads(battle)
      return PREDICT_CHANCE if r[:spots] == 0
      return 100 * (r[:switched] + 1) / (r[:spots] + 2)
    end

    # Hard, singles: the player's Pokémon falls to the boss's best attack and
    # can't KO back, so the player would likely switch. Half the time, aim at
    # the reserve that takes the least from that attack. nil = no prediction.
    def predicted_choice(ai, choices, best)
      battle = ai.battle
      return nil if battle.pbSideSize(0) != 1 || battle.pbSideSize(1) != 1
      user = ai.user
      foe = nil
      ai.each_foe_battler(user.side) { |b, _i| foe ||= b }
      return nil if !foe
      settle_read(battle, foe)
      return nil if !battle.pbCanSwitchOut?(foe.index)
      my_best, my_move = ai.prismfall_best_damage(user, foe)
      return nil if !my_move || my_best < foe.hp
      their_best, _m = ai.prismfall_best_damage(foe, user)
      return nil if their_best >= user.hp
      reserves = []
      battle.pbParty(foe.index).each_with_index do |pkmn, i|
        next if !pkmn || !battle.pbCanSwitchIn?(foe.index, i)
        reserves.push(detached(ai, foe.index, pkmn, i))
      end
      return nil if reserves.empty?
      reads(battle)[:pending] = { :turn => battle.turnCount, :party_index => foe.battler.pokemonIndex }
      incoming = reserves.min_by { |r| ai.prismfall_damage_of(user, r, my_move).to_f / [r.hp, 1].max }
      return nil if ai.pbAIRandom(100) >= predict_chance(battle)
      options = choices.select { |c| c[1] > Battle::AI::MOVE_USELESS_SCORE }
      scored = options.map do |c|
        mv = user.battler.moves[c[0]]
        [c, ai.prismfall_damage_of(user, incoming, mv).to_f / [incoming.hp, 1].max]
      end
      choice, share = scored.max_by { |_c, s| s }
      return nil if !choice || share <= 0
      best_share = ai.prismfall_damage_of(user, incoming, user.battler.moves[best[0]]).to_f / [incoming.hp, 1].max
      return nil if choice[0] == best[0] || share <= best_share
      PBDebug.log_ai("[Prismfall] #{user.name} expects #{foe.name} to switch to #{incoming.battler.name}")
      return choice
    end

    # Bonus for a reserve, from speed and knockouts against each foe in front.
    def matchup_bonus(ai, idxBattler, pkmn)
      idxParty = ai.battle.pbParty(idxBattler).index(pkmn)
      return 0 if !idxParty
      cand = detached(ai, idxBattler, pkmn, idxParty)
      bonus = 0
      ai.each_foe_battler(cand.side) do |foe, _i|
        mine, _m1   = ai.prismfall_best_damage(cand, foe)
        theirs, _m2 = ai.prismfall_best_damage(foe, cand)
        faster = cand.faster_than?(foe)
        ko     = mine >= foe.hp
        dies   = theirs >= cand.hp
        bonus += if faster && ko                                        then RATE_FASTER_KO
                 elsif ko && !dies                                      then RATE_KO_SURVIVES
                 elsif dies && !faster                                  then RATE_SLOWER_DIES
                 elsif !dies && faster && mine * 2 >= foe.hp            then RATE_FASTER_HALF
                 elsif !dies && mine.to_f / [foe.hp, 1].max > theirs.to_f / [cand.hp, 1].max then RATE_OUTDAMAGES
                 else 0
                 end
      end
      return bonus
    end
  end
end

class Battle::AI
  # Damage +battle_move+ would do from +user_ai+ to +target_ai+, by the AI's own
  # estimate (rough_damage, field hooks included). 0 if the target is immune
  # or the move doesn't deal damage.
  def prismfall_damage_of(user_ai, target_ai, battle_move)
    return 0 if !battle_move || !battle_move.damagingMove?
    return 0 if battle_move.pp == 0 && battle_move.total_pp > 0
    saved = [@user, @target, @move, @battle.moldBreaker]
    begin
      @user   = user_ai
      @target = target_ai
      @move   = Battle::AI::AIMove.new(self)
      @battle.moldBreaker = user_ai.has_mold_breaker?
      @move.set_up(battle_move)
      return 0 if pbPredictMoveFailureAgainstTarget
      return [@move.rough_damage.to_i, 0].max
    rescue StandardError => e
      PBDebug.log("[Prismfall] damage estimate failed: #{e.class}: #{e.message}")
      return 0
    ensure
      @user, @target, @move, @battle.moldBreaker = saved
    end
  end

  # [best damage, its move] from +user_ai+'s moves against +target_ai+.
  def prismfall_best_damage(user_ai, target_ai)
    best = 0
    best_move = nil
    user_ai.battler.moves.each do |m|
      next if !m
      d = prismfall_damage_of(user_ai, target_ai, m)
      next if d <= best
      best = d
      best_move = m
    end
    return [best, best_move]
  end

  alias prismfall_bossai_pbChooseMove pbChooseMove unless method_defined?(:prismfall_bossai_pbChooseMove)
  def pbChooseMove(choices)
    return prismfall_bossai_pbChooseMove(choices) if choices.empty? || !Prismfall::BossAI.active?(self)
    return if defined?(Prismfall::Bosses) && Prismfall::Bosses.ai_scripted_choice(self, @battle, @user, choices)
    user_battler = @user.battler
    max_score = choices.map { |c| c[1] }.max
    # All moves terrible: try switching instead (as v21.1 does)
    if @trainer.high_skill? && @user.can_switch_lax?
      bad = max_score <= MOVE_USELESS_SCORE
      bad ||= max_score < MOVE_BASE_SCORE * move_score_threshold && user_battler.turnCount > 2 && pbAIRandom(100) < 80
      if bad
        PBDebug.log_ai("#{@user.name} wants to switch due to terrible moves")
        if pbChooseToSwitchOut(true)
          @battle.pbUnregisterMegaEvolution(@user.index)
          return
        end
        PBDebug.log_ai("#{@user.name} won't switch after all")
      end
    end
    choice, why = Prismfall::BossAI.pick(self, choices)
    @battle.pbRegisterMove(user_battler.index, choice[0], false)
    @battle.pbRegisterTarget(user_battler.index, choice[2]) if choice[2] >= 0
    if $INTERNAL
      PBDebug.log_ai("[Prismfall] boss pick for #{@user.name}: #{user_battler.moves[choice[0]].name}" \
                     " (score #{choice[1]} of best #{max_score})#{why ? ', ' + why : ''}")
    end
  end

  alias prismfall_bossai_rate_replacement_pokemon rate_replacement_pokemon unless method_defined?(:prismfall_bossai_rate_replacement_pokemon)
  def rate_replacement_pokemon(idxBattler, pkmn, score)
    score = prismfall_bossai_rate_replacement_pokemon(idxBattler, pkmn, score)
    return score if !Prismfall::BossAI.active?(self)
    bonus = 0
    PBDebug.logonerr { bonus = Prismfall::BossAI.matchup_bonus(self, idxBattler, pkmn) }
    return score + bonus
  end
end

#===============================================================================
# Slower and about to faint: priority attacks are the ones that land.
#===============================================================================
Battle::AI::Handlers::GeneralMoveAgainstTargetScore.add(:prismfall_priority_when_slower_and_dying,
  proc { |score, move, user, target, ai, battle|
    next score if !Prismfall::BossAI.active?(ai)
    next score if !move.damagingMove? || move.rough_priority(user) <= 0
    next score if !target || !target.opposes?(user) || !target.faster_than?(user)
    foe_dmg, _m = ai.prismfall_best_damage(target, user)
    next score if foe_dmg < user.hp
    old_score = score
    score += Prismfall::BossAI::DYING_PRIORITY_BONUS
    PBDebug.log_score_change(score - old_score, "slower and the target KOs it this turn: priority attack")
    next score
  }
)
