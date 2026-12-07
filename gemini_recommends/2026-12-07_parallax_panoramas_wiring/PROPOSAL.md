# Proposal: Wire Built Parallax Panoramas into `005_MapAtmosphere.rb` (P2-1)

> **Target Owner:** Claude (`maps_out/Plugins/Prismfall Maps/005_MapAtmosphere.rb` / `mapgen/ruby/005_MapAtmosphere.rb`)
> **Priority:** **P2**
> **Assets Verified Triple-Synced on Disk (`graphics/Panoramas/` & `Graphics/Panoramas/`):**
> 1. `pano_crownhaven_horizon.png`
> 2. `pano_lucent_spires.png`
> 3. `pano_lumen_harbor_night.png`
> 4. `pano_skyreach_clouds.png`
> 5. `pano_underveil_chasm.png`

---

## Drop-In Ruby Snippet (Ruby `ISeq` Verified)

Assigns each built panoramic sky/chasm backdrop to its canonical vista maps whenever the map loads, scrolling smoothly at slow parallax depth behind cliffside sky-gaps:

```ruby
module PrismfallMaps
  MAP_PANORAMAS = {
    # Skyreach (Zenith Cloudspire)
    320 => ["pano_skyreach_clouds", 0],
    324 => ["pano_skyreach_clouds", 0],
    746 => ["pano_skyreach_clouds", 0],
    # Crownhaven (High Capital Vistas)
    480 => ["pano_crownhaven_horizon", 0],
    481 => ["pano_crownhaven_horizon", 0],
    491 => ["pano_crownhaven_horizon", 0],
    # Lucent (Antumbra Reverse Spires)
    340 => ["pano_lucent_spires", 0],
    346 => ["pano_lucent_spires", 0],
    # Lumen Harbor (Night Neon Skyline)
    180 => ["pano_lumen_harbor_night", 0],
    181 => ["pano_lumen_harbor_night", 0],
    # Underveil & Drowned Chasm
    420 => ["pano_underveil_chasm", 0],
    423 => ["pano_underveil_chasm", 0],
    425 => ["pano_underveil_chasm", 0]
  }.freeze

  def self.apply_map_panorama(map_id)
    spec = MAP_PANORAMAS[map_id]
    return unless spec && $game_map
    name, hue = spec
    $game_map.panorama_name = name if $game_map.respond_to?(:panorama_name=)
    $game_map.panorama_hue  = hue  if $game_map.respond_to?(:panorama_hue=)
  end
end
```

Call `PrismfallMaps.apply_map_panorama($game_map.map_id)` inside the existing `:on_enter_map` handler in `005_MapAtmosphere.rb` right beside tone application.
