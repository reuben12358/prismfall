#===============================================================================
# Prismfall EBDX Bridge - another painting of a field on certain maps
#-------------------------------------------------------------------------------
# A field has one painting. Some maps use the field for its rules and look nothing
# like it: the Rimewood is Silkwood under snow, and the fight on the Windcutter's deck
# is Mountain (thin air) on a ship. MAP_ART gives such a map its own painting of
# the field. The field, its rules, its messages and its transitions stay the same.
#
#   MAP_ART[field] = [ { :maps => [ids], :backdrop => "field_x_variant", ... } ]
#
# A variant keeps the field's tone, transition and placement. It does NOT keep the
# field's painted layers (strands, crags, foregrounds: they were drawn to sit on the
# field's own painting) unless it lists :layers / :art_extras of its own. :fx
# (particles) are the field's unless the variant gives its own list.
# A stage of the field that has a painting of its own (Silkwood on fire) keeps it.
# A variant whose art file is missing is ignored: the field's own painting shows.
#===============================================================================
module PrismfallEBDX
  MAP_ART = {
    # The Rimewood, Rimewood Path, the Wolfsrime (REVIEW 38; art: Gemini, 2026-12-25)
    :SILKWOOD => [
      { :maps => [562, 578, 579], :backdrop => "field_silkwood_rime",
        :fx => [
          { :type => :drift, :count => 10, :shape => :rect, :w => 7, :h => 1, :colors => [[255, 255, 250]],
            :speed => [0.3, 0.7], :sway => 8, :zoom => [0.6, 1.0], :opacity => [90, 160], :layers => [:back, :mid, :front] },
          { :type => :fall, :count => 18, :bitmap => "snow", :speed => [0.6, 1.3], :sway => 14,
            :zoom => [0.2, 0.4], :opacity => [170, 240], :layers => [:back, :mid, :front] },
          { :type => :twinkle, :count => 8, :shape => :spark, :size => 5, :colors => [[235, 245, 255]],
            :area => [60, 50, 330, 230], :speed => [3, 6], :zoom => [0.4, 0.8], :opacity => [150, 255],
            :layers => [:back], :blend => 1 }
        ] }
    ],
    # Dr. Solis on the Airship Windcutter's deck, Chapter 11 (REVIEW 39; art: Gemini, 2026-12-25)
    :MOUNTAIN => [
      { :maps => [733], :backdrop => "field_airship_deck",
        :fx => [
          { :type => :streak, :count => 8, :shape => :rect, :w => 22, :h => 1, :colors => [[255, 255, 255]],
            :angle => 178, :speed => [5, 8], :zoom => [0.6, 1.0], :opacity => [50, 100], :layers => [:back, :front] }
        ] }
    ],
    # Skyreach Gym, Odessa's deck under the storm (REVIEW 48, Plan #2; art: Gemini, 2026-12-25). No :fx of its own,
    # so Stormfront's rain and lightning fall on it.
    :STORMFRONT => [
      { :maps => [330, 331, 332, 333], :backdrop => "field_airship_deck_storm" }
    ]
  }

  class << self
    # A dev tool may pin the map (backdrop stills); nil = the map the player is on.
    attr_accessor :map_art_map

    def map_art_map_id
      return @map_art_map if @map_art_map
      return ($game_map && $game_map.map_id) || 0
    rescue StandardError
      return 0
    end

    # The variant of field_id on this map, or nil. Only one whose art exists.
    def map_art(field_id)
      list = MAP_ART[field_id]
      return nil if !list
      map = map_art_map_id
      v = list.find { |e| e[:maps].include?(map) }
      return nil if !v || !pbResolveBitmap(EBDX_BATTLEBG + v[:backdrop].to_s)
      return v
    end

    alias pf_mapart_backdrop_name backdrop_name
    def backdrop_name(field_id, stage = 1)
      return pf_mapart_backdrop_name(field_id, stage) if @pf_mapart_inner
      name = base = nil
      @pf_mapart_inner = true
      begin
        name = pf_mapart_backdrop_name(field_id, stage)
        base = (stage && stage > 1) ? pf_mapart_backdrop_name(field_id, 1) : name
      ensure
        @pf_mapart_inner = false
      end
      v = map_art(field_id)
      return name if !v || name != base     # a stage with a painting of its own keeps it
      return v[:backdrop].to_s
    end

    alias pf_mapart_profile_for profile_for
    def profile_for(field_id, stage = 1)
      prof = pf_mapart_profile_for(field_id, stage)
      return prof if @pf_mapart_inner
      v = map_art(field_id)
      return prof if !v || backdrop_name(field_id, stage) != v[:backdrop].to_s
      out = prof.dup
      # The field's painted pieces belong to the field's own painting.
      out[:layers] = v[:layers] || []
      flags = (prof[:art_extras] || {}).reject { |_k, x| x.is_a?(Hash) }
      out[:art_extras] = flags.merge(v[:art_extras] || {})
      out[:fx] = v[:fx] if v[:fx]
      out[:art_tone] = v[:art_tone] if v.key?(:art_tone)
      return out
    end
  end
end
