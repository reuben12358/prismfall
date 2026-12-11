#===============================================================================
# Prismfall Bosses - 009 One-hit KOs against a boss: one bar, once a fight
#-------------------------------------------------------------------------------
# Reuben, 2026-12-11 (Rejuvenation's boss rule: "OHKO moves only take one bar
# and can only be used once per boss fight; Destiny Bond and Perish Song count
# as OHKOs"): "we should add that".
#
# Against a boss (any Pokemon with boss state):
#   - Fissure, Sheer Cold, Guillotine, Horn Drill take at most one bar (the bar
#     code already caps any hit at the bar it lands on: 004) and work once. After
#     that they fail against that boss: "{1}'s shield repelled it!".
#   - Destiny Bond and Perish Song are one-hit KOs too and share the same single
#     use: the first one that would take the boss down takes one bar; after that
#     the boss shrugs both off.
# Counted per boss Pokemon, per battle (BossState#counters[:ko_spent]).
#===============================================================================
module Prismfall
  module Bosses
    KO_SPENT_MESSAGE = "{1}'s shield repelled it! A one-hit KO only gets through once."
    KO_BOND_MESSAGE  = "{1}'s shield held! The Destiny Bond could not take it down again."
    KO_PERISH_MESSAGE = "{1}'s shield drowned out the perish song! It only falls to that once."

    def self.ko_spent?(battler)
      st = battler && state_for(battler)
      return st ? (st.counters[:ko_spent] ? true : false) : false
    end

    def self.spend_ko!(battler, how)
      st = battler && state_for(battler)
      return if !st
      st.counters[:ko_spent] ||= how
      PBDebug.log("[Prismfall Bosses] #{battler.pbThis}: one-hit KO spent (#{how})")
    end
  end
end

# Fissure, Sheer Cold, Guillotine, Horn Drill. The fail check is wrapped on every
# class that has its own (the base's battle clauses re-alias it on OHKOIce and
# OHKOHitsUndergroundTarget, so a wrapper on OHKO alone never sees Fissure).
# The use is spent once the hit has landed (the "one-hit KO" message step runs
# only for a target that was hit).
if defined?(Battle::Move::OHKO)
  [:OHKO, :OHKOIce, :OHKOHitsUndergroundTarget].each do |name|
    next if !Battle::Move.const_defined?(name)
    klass = Battle::Move.const_get(name)
    next if klass.method_defined?(:prismfall_ko_pbFailsAgainstTarget?, false) rescue false
    klass.class_eval do
      alias_method :prismfall_ko_pbFailsAgainstTarget?, :pbFailsAgainstTarget?
      define_method(:pbFailsAgainstTarget?) do |user, target, show_message|
        if Prismfall::Bosses.ko_spent?(target)
          @battle.pbDisplay(Prismfall::Bosses.text(Prismfall::Bosses::KO_SPENT_MESSAGE, target.pbThis)) if show_message
          next true
        end
        prismfall_ko_pbFailsAgainstTarget?(user, target, show_message)
      end
    end
  end

  class Battle::Move::OHKO
    alias prismfall_ko_pbHitEffectivenessMessages pbHitEffectivenessMessages unless method_defined?(:prismfall_ko_pbHitEffectivenessMessages)
    def pbHitEffectivenessMessages(user, target, numTargets = 1)
      prismfall_ko_pbHitEffectivenessMessages(user, target, numTargets)
      return if target.damageState.unaffected || target.damageState.substitute
      Prismfall::Bosses.spend_ko!(target, @id) if Prismfall::Bosses.state_for(target)
    end
  end
end

class Battle::Battler
  # Destiny Bond: the attacker that knocked out a Destiny Bond user is taken down
  # in pbEffectsAfterMove. A boss loses a bar to it once.
  alias prismfall_ko_pbEffectsAfterMove pbEffectsAfterMove unless method_defined?(:prismfall_ko_pbEffectsAfterMove)
  def pbEffectsAfterMove(user, targets, move, numHits)
    if user && user.effects[PBEffects::DestinyBondTarget] >= 0 && !user.fainted? && Prismfall::Bosses.state_for(user)
      if Prismfall::Bosses.ko_spent?(user)
        user.effects[PBEffects::DestinyBondTarget] = -1
        @battle.pbDisplay(Prismfall::Bosses.text(Prismfall::Bosses::KO_BOND_MESSAGE, user.pbThis))
      else
        Prismfall::Bosses.spend_ko!(user, :DESTINYBOND)
      end
    end
    return prismfall_ko_pbEffectsAfterMove(user, targets, move, numHits)
  end
end

class Battle
  # Perish Song: the count reaches 0 inside pbEOREndBattlerEffects. A boss whose
  # count would reach 0 this round loses a bar to it once; after that the count
  # is cleared before it lands.
  alias prismfall_ko_pbEOREndBattlerEffects pbEOREndBattlerEffects unless method_defined?(:prismfall_ko_pbEOREndBattlerEffects)
  def pbEOREndBattlerEffects(priority)
    priority.each do |b|
      next if b.fainted? || b.effects[PBEffects::PerishSong] != 1
      next if !Prismfall::Bosses.state_for(b)
      if Prismfall::Bosses.ko_spent?(b)
        b.effects[PBEffects::PerishSong] = 0
        pbDisplay(Prismfall::Bosses.text(Prismfall::Bosses::KO_PERISH_MESSAGE, b.pbThis))
      else
        Prismfall::Bosses.spend_ko!(b, :PERISHSONG)
      end
    end
    return prismfall_ko_pbEOREndBattlerEffects(priority)
  end
end
