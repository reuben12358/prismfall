#===============================================================================
# Prismfall Core - 037 Live Parallax Panoramas (Grand Map v2 Vistas)
#-------------------------------------------------------------------------------
# Automatically binds all 5 triple-synced Graphics/Panoramas/pano_*.png skies
# to Velmora's high-altitude & cliffside vistas when entering each map (lives
# in Prismfall Core so mapgen/build.py regenerating 005_MapAtmosphere.rb never
# overwrites panorama bindings!).
#===============================================================================
module Prismfall
  module Panoramas
    MAP_PANORAMAS = {
      # Crownhaven Grand Capital & Sovereign Ascent (Radiant Prism Horizon)
      480 => "pano_crownhaven_horizon",
      481 => "pano_crownhaven_horizon",
      482 => "pano_crownhaven_horizon",
      489 => "pano_crownhaven_horizon",
      495 => "pano_crownhaven_horizon",
      498 => "pano_crownhaven_horizon",
      499 => "pano_crownhaven_horizon",
      884 => "pano_crownhaven_horizon",
      885 => "pano_crownhaven_horizon",
      886 => "pano_crownhaven_horizon",
      # Skyreach Cloud-City & Cloudstair (Stratospheric Cloud Sea)
      320 => "pano_skyreach_clouds",
      323 => "pano_skyreach_clouds",
      324 => "pano_skyreach_clouds",
      732 => "pano_skyreach_clouds",
      # Lucent Athenaeum & Antumbra Spires (Twilight Mirror Horizon)
      340 => "pano_lucent_spires",
      341 => "pano_lucent_spires",
      343 => "pano_lucent_spires",
      748 => "pano_lucent_spires",
      # Lumen City Harbor & Lowlight (Neon Night Skyline)
      180 => "pano_lumen_harbor_night",
      184 => "pano_lumen_harbor_night",
      608 => "pano_lumen_harbor_night",
      # Underveil & Drowned Aurelia Chasm (Deep Cavern Abyss)
      420 => "pano_underveil_chasm",
      423 => "pano_underveil_chasm",
      425 => "pano_underveil_chasm",
      821 => "pano_underveil_chasm",
      825 => "pano_underveil_chasm"
    }.freeze

    def self.apply_for(map_id)
      return if !$game_map || !map_id
      name = MAP_PANORAMAS[map_id.to_i]
      return if !name
      return if !pbResolveBitmap("Graphics/Panoramas/#{name}")
      $game_map.panorama_name = name if $game_map.respond_to?(:panorama_name=)
    rescue StandardError
      # Never block map enter
    end
  end
end

EventHandlers.add(:on_enter_map, :prismfall_live_panoramas,
  proc { |_old_map_id|
    Prismfall::Panoramas.apply_for($game_map.map_id) if $game_map
  }
)
