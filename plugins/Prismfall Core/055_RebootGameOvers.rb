#===============================================================================
# Prismfall Core - the reboot's earned game overs join the one registry
#-------------------------------------------------------------------------------
# Core 053 keeps the reboot's three (Reboot::GAME_OVERS: the early Crucible, the
# war front, the Gilded Seat). The game-over screen and the Ledger read
# Narrative::GAME_OVERS (Core 012) and nothing else, so
# Prismfall.game_over(:GO_RB_WARFRONT) showed the bare id as its title and no
# epitaph (Claude, 2026-12-18, from tools/check_map_events.py on the Acts IV-V
# build). They are added here, as written in 053; :ruin_exempt keeps the old
# story's Ruin Route count (Ledger.ruin_requirements) as it was.
#===============================================================================
if defined?(Prismfall::Reboot::GAME_OVERS) && defined?(Prismfall::Narrative::GAME_OVERS)
  Prismfall::Reboot::GAME_OVERS.each do |id, d|
    Prismfall::Narrative::GAME_OVERS[id] ||= { :ruin_exempt => true }.merge(d)
  end
end
