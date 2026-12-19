#===============================================================================
# Prismfall Bosses - 124 The bound legends are fights you may not lose (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# Core 058 has the rule and the list (Prismfall::FatalFights::BOSSES): on a reboot save, losing to one of them is a
# game over, with "Stand again" off Hard. A fight started with can_lose: true is left alone.
#===============================================================================
class << Prismfall::Bosses
  alias __pf_fatal_wild_battle wild_battle unless method_defined?(:__pf_fatal_wild_battle)
  def wild_battle(id, **opts)
    go = Prismfall::FatalFights::BOSSES[id]
    return __pf_fatal_wild_battle(id, **opts) if !go || opts[:can_lose]
    return Prismfall::FatalFights.fight(go) { __pf_fatal_wild_battle(id, **opts) }
  end
end
