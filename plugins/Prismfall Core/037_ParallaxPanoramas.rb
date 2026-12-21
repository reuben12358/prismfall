#===============================================================================
# Prismfall Core - 037 Live Parallax Panoramas (Grand Map v2 Vistas)
#-------------------------------------------------------------------------------
# Automatically binds all 17 triple-synced Graphics/Panoramas/pano_*.png skies
# to Velmora's coastal, forest, desert, caldera, alpine, moorland, fairy-tree,
# highland, sky-city, capital, tropical island, abyssal, and Ruin vistas when
# entering each map (lives in Prismfall Core so mapgen/build.py regenerating
# 005_MapAtmosphere.rb never overwrites panorama bindings!).
#===============================================================================
module Prismfall
  module Panoramas
    MAP_PANORAMAS = {
      # Ferrow's Landing & Dovetail Deck (Dawn Sea Horizon)
      100 => "pano_ferrow_coast",
      109 => "pano_ferrow_coast",
      # Saltmere Coastal Promenade, Harbour, Old Town & Coast Roads (Golden Theatre Cliffs / Ocean Horizon)
      140 => "pano_saltmere_cliffs",
      146 => "pano_saltmere_cliffs",
      147 => "pano_saltmere_cliffs",
      527 => "pf_pano_ocean_horizon",
      528 => "pf_pano_ocean_horizon",
      541 => "pf_pano_ocean_horizon",
      # Briarwick & Gossamer Canopy (Sunlit Silk-Canopy Forest)
      120 => "pano_briarwick_canopy",
      524 => "pano_briarwick_canopy",
      525 => "pano_briarwick_canopy",
      # Lumen City Concourse, Lowlight, Council, Spire & Skyport Terrace (Twilight/Night Skyline)
      180 => "pf_pano_lumen_skyline",
      181 => "pf_pano_lumen_skyline",
      184 => "pano_lumen_harbor_night",
      194 => "pf_pano_lumen_skyline",
      195 => "pf_pano_lumen_skyline",
      196 => "pf_pano_lumen_skyline",
      608 => "pano_lumen_harbor_night",
      # Duneholt, Brass/Glass Dunes & Sunbleach Flats (Golden Sandstone Dunes / Glass Mirage Veil)
      200 => "pano_duneholt_dunes",
      600 => "pano_duneholt_dunes",
      601 => "pano_duneholt_dunes",
      613 => "pano_duneholt_dunes",
      926 => "pf_pano_glass_veil",
      # Cindervault, Tap Chamber, Pyre Keep & Cinderhorn Caldera (Volcanic Magma Caldera)
      240 => "pano_cindervault_caldera",
      248 => "pano_cindervault_caldera",
      255 => "pf_pano_volcanic_caldera",
      652 => "pano_cindervault_caldera",
      666 => "pano_cindervault_caldera",
      # Verdance, Heartgarden, Prism Falls & Bride Grove (Blossoming Canopy)
      280 => "pano_verdance_canopy",
      294 => "pano_verdance_canopy",
      296 => "pano_verdance_canopy",
      681 => "pano_verdance_canopy",
      708 => "pano_verdance_canopy",
      # Rimeholt, Frostflat, Mast Glacier & Anchorhold (Aurora Ice Fjord)
      300 => "pano_rimeholt_fjord",
      560 => "pano_rimeholt_fjord",
      720 => "pano_rimeholt_fjord",
      721 => "pano_rimeholt_fjord",
      730 => "pano_rimeholt_fjord",
      # Skyreach Cloud-City, Cloudstair, Smugglers' Gantry, Sky Gym & Airship Windcutter (Stratospheric Cloud Sea)
      320 => "pano_skyreach_clouds",
      323 => "pano_skyreach_clouds",
      324 => "pano_skyreach_clouds",
      326 => "pf_pano_cloudsea",
      330 => "pf_pano_cloudsea",
      331 => "pf_pano_cloudsea",
      332 => "pf_pano_cloudsea",
      333 => "pf_pano_cloudsea",
      732 => "pano_skyreach_clouds",
      733 => "pf_pano_cloudsea",
      # Lucent Athenaeum & Antumbra Spires / Threshold / Looking-Glass / Reverse Depths (Twilight Mirror Horizon)
      340 => "pano_lucent_spires",
      341 => "pano_lucent_spires",
      343 => "pano_lucent_spires",
      743 => "pf_pano_twilight_abyss",
      748 => "pano_lucent_spires",
      752 => "pf_pano_twilight_abyss",
      753 => "pf_pano_twilight_abyss",
      806 => "pf_pano_twilight_abyss",
      # Gravenmoor, Jawbone Ridge, Downflame, Noonless Road & Hush (Cathedral Twilight)
      380 => "pano_gravenmoor_twilight",
      780 => "pano_gravenmoor_twilight",
      790 => "pano_gravenmoor_twilight",
      800 => "pano_gravenmoor_twilight",
      808 => "pano_gravenmoor_twilight",
      # Underveil & Drowned Aurelia Chasm (Deep Cavern Abyss)
      420 => "pano_underveil_chasm",
      423 => "pano_underveil_chasm",
      425 => "pano_underveil_chasm",
      821 => "pano_underveil_chasm",
      825 => "pano_underveil_chasm",
      # Gloaming, Great Tree Roots, Gloamwood & Mothwell (Starlit Fairy Canopy)
      440 => "pano_gloaming_canopy",
      443 => "pano_gloaming_canopy",
      841 => "pano_gloaming_canopy",
      850 => "pano_gloaming_canopy",
      860 => "pano_gloaming_canopy",
      # Wyrmrest, Thornwatch, Wyrmspine & Pilgrim Pass (Ancient Dragon Crater)
      460 => "pano_wyrmrest_crater",
      870 => "pano_wyrmrest_crater",
      872 => "pano_wyrmrest_crater",
      880 => "pano_wyrmrest_crater",
      # Crownhaven Grand Capital, Basilica Close, Sovereign Ascent & Coronation Road (Radiant Prism Horizon)
      480 => "pano_crownhaven_horizon",
      481 => "pano_crownhaven_horizon",
      482 => "pano_crownhaven_horizon",
      483 => "pf_pano_crownhaven_horizon",
      486 => "pf_pano_crownhaven_horizon",
      489 => "pano_crownhaven_horizon",
      495 => "pano_crownhaven_horizon",
      496 => "pf_pano_crownhaven_horizon",
      497 => "pf_pano_crownhaven_horizon",
      498 => "pano_crownhaven_horizon",
      499 => "pano_crownhaven_horizon",
      884 => "pano_crownhaven_horizon",
      885 => "pano_crownhaven_horizon",
      886 => "pano_crownhaven_horizon",
      888 => "pf_pano_crownhaven_horizon",
      893 => "pf_pano_crownhaven_horizon",
      # Shardfall Isles & Hallow Strait Post-Game Prism Archipelago
      900 => "pf_pano_ocean_horizon",
      905 => "pano_shardfall_isles",
      # Antumbra Distortion Core & Ruin Route Vistas (Shattered Gold Eclipse)
      910 => "pano_ruin_eclipse",
      961 => "pano_ruin_eclipse",
      962 => "pano_ruin_eclipse",
      963 => "pano_ruin_eclipse",
      # Wave 2 Gym Abyss & Canopy Panoramas
      131 => "pf_pano_loom_mill",
      132 => "pf_pano_loom_mill",
      199 => "pf_pano_twilight_abyss",
      410 => "pf_pano_clockwork_depths",
      411 => "pf_pano_clockwork_depths",
      412 => "pf_pano_clockwork_depths",
      413 => "pf_pano_clockwork_depths",
      430 => "pf_pano_twilight_abyss",
      431 => "pf_pano_twilight_abyss",
      432 => "pf_pano_twilight_abyss",
      433 => "pf_pano_twilight_abyss",
      434 => "pf_pano_twilight_abyss",
      470 => "pf_pano_volcanic_caldera",
      471 => "pf_pano_volcanic_caldera",
      472 => "pf_pano_volcanic_caldera",
      473 => "pf_pano_volcanic_caldera",
      474 => "pf_pano_volcanic_caldera",
      # Wave 3 Skyway, Speculum & Chasm Outdoor Panoramas
      346 => "pano_lucent_spires",
      347 => "pano_lucent_spires",
      400 => "pf_pano_clockwork_depths",
      724 => "pano_skyreach_clouds",
      726 => "pano_skyreach_clouds",
      740 => "pano_lucent_spires",
      755 => "pano_lucent_spires",
      760 => "pf_pano_twilight_abyss",
      772 => "pf_pano_twilight_abyss",
      820 => "pano_underveil_chasm",
      828 => "pano_underveil_chasm",
      830 => "pano_underveil_chasm",
      832 => "pano_underveil_chasm"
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
