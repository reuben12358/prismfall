#===============================================================================
# Prismfall Core - what a blackout costs
#-------------------------------------------------------------------------------
# The engine's fee is (highest level) x a badge multiplier that tops out at
# x120 with eight badges: about $7,500 a loss at Lv 63, as much as four road
# trainers pay. The Wardens and the story's bosses are built to be lost to a
# few times, so that fee emptied the wallet: the fought walk of Acts II-III
# (tools/harness/visual/rb_ch1/020_RealBattles.rb, 2026-12-18) was at $0 from
# Chapter 6 on in all four runs, with nothing left for Hyper Potions.
#
# The fee is now the engine's or a share of the money carried, whichever is
# less (DIFFICULTIES[...][:blackout_share]: Casual 5%, Standard 10%, Hard nil =
# the engine's fee, untouched). A loss still costs; four in a row leave two
# thirds of the wallet on Standard.
#===============================================================================
module Prismfall
  # What losing now would cost: [the engine's fee, the share] at their least, never more than the money carried.
  def self.blackout_fee(max_level, badges = $player.badge_count, money = $player.money)
    multiplier = [8, 16, 24, 36, 48, 64, 80, 100, 120]
    fee = max_level * multiplier[[badges, multiplier.length - 1].min]
    share = (Difficulty.setting(:blackout_share) rescue nil)
    fee = [fee, (money * share).floor].min if share
    return [[fee, money].min, 0].max
  end
end

class Battle
  alias prismfall_blackout_fee_pbLoseMoney pbLoseMoney unless method_defined?(:prismfall_blackout_fee_pbLoseMoney)
  def pbLoseMoney
    return if !@internalBattle || !@moneyGain
    return if $game_switches[Settings::NO_MONEY_LOSS]
    lost = Prismfall.blackout_fee(pbMaxLevelInTeam(0, 0), pbPlayer.badge_count, pbPlayer.money)
    return if lost <= 0
    pbPlayer.money -= lost
    $stats.battle_money_lost += lost
    if trainerBattle?
      pbDisplayPaused(_INTL("You gave ${1} to the winner...", lost.to_s_formatted))
    else
      pbDisplayPaused(_INTL("You panicked and dropped ${1}...", lost.to_s_formatted))
    end
  end
end
