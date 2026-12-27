#===============================================================================
# Prismfall Core - 038 Warm-vs-Cool Feathered Light Overlay (Wave 4A)
#-------------------------------------------------------------------------------
# Automatically detects light-emitting tiles (streetlamps, cave wall-sconces,
# volcanic braziers, fairy bioluminescent fungi, prism crystals) and Lighthouse
# Lamp Room beacon across all maps, spawning lightweight additive radial glow
# sprites from Graphics/Pictures/Light Effects/ with gentle organic flicker
# and automatic day/night/cave intensity scaling.
#===============================================================================
module Prismfall
  module WarmLights
    # Resolved bulb/anchor tile IDs across PF Rejuv tilesets 52..61 -> [sprite_name, base_opacity, ox, oy, flicker]
    TILE_LIGHTS = {
      # Warm lanterns & town streetlamps (2700K-3400K)
      23919 => ["light_lantern_warm",  155, 16, 14, true],   # cv_lamp_on
      23922 => ["light_lantern_warm",  150, 16, 16, true],   # cv_walllamp
      3247  => ["light_lantern_warm",  145, 16, 14, false],  # gl_lamp
      19759 => ["light_lantern_warm",  145, 16, 14, false],  # hb_lamp2
      25647 => ["light_lantern_ring",  160, 16, 14, false],  # lm_arclamp
      25652 => ["light_lantern_warm",  150, 16, 14, false],  # lm_bannerlamp
      25654 => ["light_lantern_warm",  150, 16, 14, false],  # lm_bannerlamp_w
      25932 => ["light_lantern_warm",  155, 16, 16, true],   # lm_lamp_on
      24365 => ["light_lantern_ring",  135, 16, 16, false],  # mn_footlight
      18113 => ["light_lantern_warm",  155, 16, 14, true],   # pf_lantern
      22695 => ["light_lantern_warm",  155, 16, 14, true],   # pf_wlamp
      # Volcanic braziers, hearths & ember crystals (2250K-2700K)
      19229 => ["light_brazier_fire",  175, 16, 14, true],   # fw_brazier
      24230 => ["light_brazier_fire",  180, 16, 16, true],   # mn_fire_lit center
      23267 => ["light_brazier_fire",  165, 16, 16, true],   # wr_firering
      22893 => ["light_brazier_fire",  110, 16, 16, false],  # cr_red_t
      22898 => ["light_brazier_fire",  115, 16, 16, false],  # cr_orange_t
      # Bioluminescent fairy mushrooms & glowing crystal pools
      18120 => ["light_biolum_pool",   115, 32, 24, false],  # pf_glow (2x2 anchor)
      # Arcane / prism crystal glows
      22883 => ["light_arcane_violet", 115, 16, 16, false],  # cr_purple_t
      22878 => ["light_arcane_violet",  95, 16, 16, false],  # cr_blue_t
      22888 => ["light_arcane_violet", 110, 16, 16, false],  # cr_pink_t
    }.freeze

    # Special handcrafted anchor lights for hero rooms (map_id => [[tile_x, tile_y, sprite, opacity, flicker], ...])
    HERO_LIGHTS = {
      106 => [[6, 5, "light_lantern_warm", 220, true], [6, 5, "light_window_cone", 150, false]], # Ferrow Lighthouse Lamp Room
      154 => [[12, 8, "light_lantern_ring", 160, false], [8, 8, "light_lantern_ring", 130, false], [16, 8, "light_lantern_ring", 130, false]], # Pell Auditorium stage spots
    }.freeze

    # Outdoor maps that are perpetually twilight/night/cavern/volcanic so lights glow at full strength all day
    ALWAYS_ATMOSPHERIC = {
      180 => true, 181 => true, 184 => true, 194 => true, 195 => true, 196 => true,
      240 => true, 248 => true, 255 => true, 380 => true, 400 => true, 420 => true,
      423 => true, 424 => true, 425 => true, 440 => true, 443 => true, 460 => true,
      608 => true, 652 => true, 666 => true, 673 => true, 780 => true, 790 => true,
      800 => true, 806 => true, 811 => true, 820 => true, 821 => true, 825 => true,
      841 => true, 850 => true, 860 => true, 870 => true, 910 => true, 927 => true, 963 => true
    }.freeze

    MAX_LIGHTS_PER_MAP = 64

    def self.intensity_factor(map)
      return 0.0 if !map
      mid = map.map_id
      return 1.0 if ALWAYS_ATMOSPHERIC[mid]
      meta = GameData::MapMetadata.try_get(mid) rescue nil
      return 0.92 if meta && !meta.outdoor_map
      # Outdoor daylight maps: fade gently in during evening/night via PBDayNight
      if defined?(PBDayNight)
        return 1.0 if (PBDayNight.isNight? rescue false)
        return 0.65 if (PBDayNight.isEvening? rescue false)
        return 0.45 if (PBDayNight.isMorning? rescue false)
      end
      0.18
    end

    # For a scene: every lamp on this map out, and lit again (Claude, 2026-12-27; the Ice Vault, Ch10). The glows go, and the flames that
    # are a tile of their own on top of a brazier (fw_brazier) with them. Leaving the map lights them, too: it loads its tiles again.
    FLAMES = [19229].freeze
    class << self; attr_reader :stamp, :dark; end
    @stamp = 0

    def self.put_out(map = $game_map)
      return false if !map || !map.data
      light_up
      cells = []
      map.width.times { |x| map.height.times { |y| 3.times { |z| cells << [x, y, z, map.data[x, y, z]] if FLAMES.include?(map.data[x, y, z]) } } }
      cells.each { |x, y, z, _t| map.data[x, y, z] = 0 }
      @dark = [map.map_id, cells]
      @stamp += 1
      return true
    end

    def self.light_up(map = $game_map)
      return false if !@dark
      @dark[1].each { |x, y, z, t| map.data[x, y, z] = t } if map && map.data && map.map_id == @dark[0]
      @dark = nil
      @stamp += 1
      return true
    end

    def self.dark?(map)
      return false if !@dark || !map || @dark[0] != map.map_id
      x, y, z, _t = @dark[1][0]
      @dark = nil if x && map.data[x, y, z] != 0         # the map has been loaded again since: they're lit
      return !@dark.nil?
    end

    def self.scan_map(map)
      list = []
      return list if !map || !map.data || dark?(map)
      mid = map.map_id
      if HERO_LIGHTS[mid]
        HERO_LIGHTS[mid].each do |tx, ty, spr, op, flk|
          list << { x: tx * 32 + 16, y: ty * 32 + 16, spr: spr, op: op, flk: flk, phase: (tx * 17 + ty * 31) % 628 }
        end
      end
      data = map.data
      w = map.width
      h = map.height
      seen = {}
      (0...h).each do |y|
        (0...w).each do |x|
          break if list.length >= MAX_LIGHTS_PER_MAP
          # Check L2 then L1 then L0 for first matching emitter tile
          spec = nil
          [2, 1, 0].each do |z|
            tid = data[x, y, z]
            next if !tid || tid < 384
            spec = TILE_LIGHTS[tid]
            break if spec
          end
          next if !spec
          # Deduplicate tightly clustered lights (within 1 tile) to keep frame rate silky smooth
          key = [x / 2, y / 2, spec[0]]
          next if seen[key]
          seen[key] = true
          list << {
            x: x * 32 + spec[2],
            y: y * 32 + spec[3],
            spr: spec[0],
            op: spec[1],
            flk: spec[4],
            phase: (x * 23 + y * 41) % 628
          }
        end
        break if list.length >= MAX_LIGHTS_PER_MAP
      end
      list
    end

    class Layer
      def initialize(viewport, map)
        @viewport = viewport
        @map = map
        @sprites = []
        @bitmaps = {}
        @tick = 0
        rebuild(map)
      end

      def rebuild(map)
        clear_sprites
        @map = map
        @stamp = Prismfall::WarmLights.stamp
        return if !@map
        nodes = Prismfall::WarmLights.scan_map(@map)
        return if nodes.empty?
        nodes.each do |nd|
          bmp = load_bmp(nd[:spr])
          next if !bmp
          sp = Sprite.new(@viewport)
          sp.bitmap = bmp
          sp.ox = bmp.width / 2
          sp.oy = (nd[:spr] == "light_window_cone") ? 0 : bmp.height / 2
          sp.z = 260
          sp.blend_type = 1
          @sprites << [sp, nd]
        end
        update
      end

      def load_bmp(name)
        return @bitmaps[name] if @bitmaps.key?(name)
        path = "Graphics/Pictures/Light Effects/#{name}"
        bmp = (pbResolveBitmap(path) ? RPG::Cache.load_bitmap("", path) : nil) rescue nil
        @bitmaps[name] = bmp
        bmp
      end

      def update
        return rebuild(@map) if @map && @stamp != Prismfall::WarmLights.stamp
        return if @sprites.empty? || !@map
        @tick += 1
        factor = Prismfall::WarmLights.intensity_factor(@map)
        dx = @map.display_x.to_f / Game_Map::X_SUBPIXELS
        dy = @map.display_y.to_f / Game_Map::Y_SUBPIXELS
        vw = Graphics.width + 192
        vh = Graphics.height + 192
        @sprites.each do |sp, nd|
          next if sp.disposed?
          sx = (nd[:x] - dx).round
          sy = (nd[:y] - dy).round
          if sx < -192 || sx > vw || sy < -192 || sy > vh || factor <= 0.02
            sp.visible = false
            next
          end
          sp.visible = true
          sp.x = sx
          sp.y = sy
          flicker = nd[:flk] ? (0.93 + 0.07 * Math.sin((@tick * 0.09) + nd[:phase])) : 1.0
          sp.opacity = (nd[:op] * factor * flicker).round.clamp(0, 255)
        end
      end

      def clear_sprites
        @sprites.each { |sp, _| sp.dispose if sp && !sp.disposed? }
        @sprites.clear
      end

      def dispose
        clear_sprites
        @bitmaps.clear
      end
    end
  end
end

# Hook cleanly into Spriteset_Map (uses its own tone-free viewport if available, or @viewport1)
if defined?(Spriteset_Map)
  class Spriteset_Map
    alias pf_warmlights_initialize initialize unless method_defined?(:pf_warmlights_initialize)
    alias pf_warmlights_update update unless method_defined?(:pf_warmlights_update)
    alias pf_warmlights_dispose dispose unless method_defined?(:pf_warmlights_dispose)

    def initialize(map = nil)
      pf_warmlights_initialize(map)
      @pf_warm_lights = Prismfall::WarmLights::Layer.new(@viewport1, @map) rescue nil
    end

    def update
      pf_warmlights_update
      @pf_warm_lights.update if @pf_warm_lights
    end

    def dispose
      @pf_warm_lights.dispose if @pf_warm_lights
      @pf_warm_lights = nil
      pf_warmlights_dispose
    end
  end
end
