#===============================================================================
# Prismfall Core - 086 Fades keep the map's mood (Claude, 2026-12-23)
#-------------------------------------------------------------------------------
# Most maps have a colour of their own (a dim hall, a green wood: PrismfallMaps::MAP_TONES, set on entering). A story scene
# that fades to black comes back with "Change Screen Tone" (0, 0, 0, 0), and that isn't the map's colour, it's no colour at
# all: Underveil's Gym went from violet dusk to flat grey after Brann's scene and stayed that way until you left. Coming back
# from a fade now means coming back to how the map looked, Ruin's own colours included.
#===============================================================================
module Prismfall
  module Mood
    module_function

    def neutral?(tone)
      return tone.red == 0 && tone.green == 0 && tone.blue == 0 && tone.gray == 0
    end

    # How this map looks when nothing is happening, or nil if it has no colour of its own.
    def map_tone
      return nil if !$game_map
      ruin = (defined?(Prismfall::RuinAtmosphere)) ? Prismfall::RuinAtmosphere.tone_spec_for($game_map.map_id) : nil
      return Tone.new(*ruin) if ruin
      return PrismfallStaging.map_tone if defined?(PrismfallStaging) && PrismfallStaging.respond_to?(:map_tone)
      own = (defined?(PrismfallMaps::MAP_TONES)) ? PrismfallMaps::MAP_TONES[$game_map.map_id] : nil
      return own ? Tone.new(*own) : nil
    end
  end
end

class Game_Screen
  alias pf_mood_start_tone_change start_tone_change unless method_defined?(:pf_mood_start_tone_change)

  def start_tone_change(tone, duration)
    tone = Prismfall::Mood.map_tone || tone if Prismfall::Mood.neutral?(tone)
    return pf_mood_start_tone_change(tone, duration)
  end
end
