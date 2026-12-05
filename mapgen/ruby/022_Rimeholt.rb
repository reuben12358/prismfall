#===============================================================================
# Prismfall Maps - 022 Rimeholt, Chapter 11 (mapgen/ruby/022_Rimeholt.rb, copied by build.py)
#-------------------------------------------------------------------------------
# The Thaw is one night (story/30_SCRIPT_CH11.md): from "Red and Climbing" (301) until Kyogre goes under
# (mapgen/layouts/story_ch11.py sets pfm :ch11_night, and clears it on the tower-four platform). While it runs,
# every Rimeholt map keeps the night tone, so going in and out of the Center or down to the Sinking Quarter
# never brings the afternoon back.
#===============================================================================
module PrismfallRimeholt
  MAPS  = (300..318).to_a
  NIGHT = [-96, -88, -40, 60]

  def self.night?
    return false if !$game_map || !MAPS.include?($game_map.map_id)
    return !!pfm_get(:ch11_night)
  end
end

if defined?(PrismfallStaging)
  PrismfallStaging.tone_rule do
    (PrismfallRimeholt.night?) ? Tone.new(*PrismfallRimeholt::NIGHT) : nil
  end
end


# story/30 "the Ebbmouth Strike", `:stand`: PC + Marisol (LEADER_MARISOL v1) vs the Strikebreaker and the Foreman (v11),
# a double on the river running again. A loss whites out (the scene restarts at the line).
def pfm_ch11_strike
  pbRegisterPartner(:LEADER_MARISOL, "Marisol", 1)
  setBattleRule("field", :WATER_SURFACE) if defined?(FieldEffects)
  r = TrainerBattle.start(:MERIDIAN_AGENT_M, "Strikebreaker", 11, :MERIDIAN_DIRECTORATE, "Foreman", 11)
  return r ? true : false
ensure
  pbDeregisterPartner rescue nil
end
