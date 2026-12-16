#===============================================================================
# Prismfall Trials - 141 Event Pokemon for the story reboot's Chapter 3 (story/52_REBOOT_SCRIPT_CH3.md,
# mapgen/layouts/story_reboot_ch3.py). Claude, 2026-12-16.
#-------------------------------------------------------------------------------
# Same rules as 130 / 133. Chapter 3 is played with two badges, before Marisol (Water: answers Electric / Grass) and
# Rook (Ground): nothing handed over here may be either (design/warden_gates.json, gift horizon 2).
#   * #15's young Wattrel is Electric: the scene plays, the Wattrel is promised and arrives with the third seal.
#   * #4's rescued Velmoran Goldeen is Water / Ice: it comes along at once.
# Levels are floors: a gift meets you in the band of your segment (006, level_floor).
#===============================================================================
em = Prismfall::EventMons

em.register(:RB_GULLCRY_WATTREL, {
  :species => :WATTREL, :level => 26, :nature => :TIMID, :ivs => 20,
  :kind => :gift, :badges => 3, :floor => 3, :map => 561, :chapter => 3,
  :promise => "The little Wattrel tugs your bag strap, chirps once, then hops back to watch its nest for now.",   # Gemini
  :arrives => "A blur of yellow wings drops from the sky—the Gullcry Wattrel lands on your shoulder, ready to fly!",   # Gemini
  :where => "Gullcry Cliffs, the cliffside nest (#15; arrives with the 3rd seal)",
  :why => "Electric: an answer to Marisol inside the gift horizon, so it waits for her badge"
})

em.register(:RB_POACHED_GOLDEEN, {
  :species => :GOLDEEN, :form => 1, :level => 25, :nature => :ADAMANT, :ivs => 20,
  :kind => :gift, :badges => 2, :map => 167, :chapter => 3,
  :where => "Ebbmouth's Mill Quay, the poachers' tank (#4)",
  :why => "Velmoran Goldeen (Water / Ice): no answer to Marisol or Rook; a rescue the player keeps"
})
