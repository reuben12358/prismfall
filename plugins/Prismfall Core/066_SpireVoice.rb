#===============================================================================
# Prismfall Core - 066 Concordance Spire Voice Layer (Gemini, 2026-12-22)
#-------------------------------------------------------------------------------
# Loaded after 064_Spire.rb. Voices every desk, arena, rental, and streak line
# through Prismfall::Spire.voice without touching Claude's engine code.
#
# Style & harness contract:
#   - Concise RMXP dialogue boxes (no em-dashes; bitmap font renders '--')
#   - Exact {1}..{4} placeholder parity with Prismfall::Spire::LINES
#   - :rules remains an Array of box-sized strings; :warden preserves {3}
#===============================================================================

return unless defined?(Prismfall::Spire) && Prismfall::Spire.respond_to?(:voice)

{
  :closed =>
    "The Concordance Spire's upper rings are sealed until the Festival of Champions concludes.",
  :welcome =>
    "Welcome to the Concordance Spire. Step to the ledger and choose your circuit.",
  :rules => [
    "Every Pokémon is set to Lv. 50 for the circuit, then restored to its true level afterward.",
    "No Legendaries, Mythicals, or Ultra Beasts. Species and held items may not repeat.",
    "No Bag items inside the ring. Our attendants heal your team between every bout.",
    "Each circuit spans seven bouts. On the seventh floor, a Warden of Velmora awaits.",
    "Your streak carries across circuits until a challenger brings you down."
  ],
  :need_team =>
    "You'll need at least {1} eligible Pokémon on your roster to enter this ring.",
  :battle =>
    "Bout {1} of {2}: Challenger {3} steps onto the Spire floor!",
  :warden =>
    "Bout {1} of {2}: The glass lift chimes. Warden {3} awaits atop the Spire!",
  :set_cleared =>
    "Circuit cleared! Your {1} streak stands at {2}. Earned {3} BP (Total: {4} BP).",
  :set_lost =>
    "Your {1} streak concludes at {2}. The Spire awards {3} BP for your run (Total: {4} BP).",
  :go_on =>
    "Your streak holds at {1}. Ready to step into the next seven-bout circuit?",
  :rent_pick =>
    "Draft a Spire rental Pokémon ({1} of {2}).",
  :swap_offer =>
    "Claim one of {1}'s Pokémon in exchange for one of your current rentals?",
  :fields =>
    "Shifting Fields: {1}. When active, each bout draws a live Velmora field (+{2} BP per cleared circuit)."
}.each do |key, text|
  Prismfall::Spire.voice(key, text)
end
