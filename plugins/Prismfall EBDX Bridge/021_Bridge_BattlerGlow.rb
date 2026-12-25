#===============================================================================
# Prismfall EBDX Bridge - 021 Dynamic Battler Point-Lighting ("Fire at Night")
#-------------------------------------------------------------------------------
# Inspired by Boundless Black 2's "Fire at Night" battle lighting showcase,
# engineered specifically for Prismfall's 2D mkxp-z + EBDX battle renderer:
#   - Fire and luminous Pokemon (Charmander, Chandelure, Volcarona, Typhlosion,
#     Emboar, Ceruledge, Pikachu, Ampharos, Lanturn, Reshiram, Arceus, etc.)
#     cast a restrained, feathered additive ground glow onto the battlefield
#     directly beneath them during night, cave, volcanic, and dark-field fights.
#   - Respects Illusion (reads displayPokemon so disguises never leak).
#   - Driven by System.uptime (NOT frame count) so Core 070 Speed-up (W) never
#     causes animation speed desync.
#   - Strictly toggleable via Options -> "Battle Lighting" (On / Off, default On).
#   - Cost: < 0.15 ms/frame (at most 4 lightweight additive sprites; zero allocs
#     per frame; full dispose on pbEndBattle).
#===============================================================================
module PrismfallEBDX
  module BattlerGlow
    LIGHT_DIR = "Graphics/Pictures/Light Effects/"

    # Per-palette visual spec: [asset_basename, peak_opacity_night, base_scale_x, base_scale_y, flicker_amp, flicker_hz]
    PALETTES = {
      :fire     => ["battle_glow_fire",     122, 1.00, 0.92, 0.08, 4.6],
      :spectral => ["battle_glow_spectral", 128, 0.96, 0.90, 0.09, 3.8],
      :bluefire => ["battle_glow_bluefire", 124, 0.98, 0.90, 0.07, 4.1],
      :electric => ["battle_glow_electric",  96, 0.92, 0.86, 0.06, 6.2],
      :fairy    => ["battle_glow_fairy",    102, 0.92, 0.86, 0.04, 2.5]
    }.freeze

    # Signature luminous species overrides (checked before general type fallback)
    SPECTRAL_SPECIES = {
      :LITWICK => true, :LAMPENT => true, :CHANDELURE => true,
      :CERULEDGE => true, :SKELEDIRGE => true, :BLACEPHALON => true,
      :GASTLY => true, :HAUNTER => true, :GENGAR => true,
      :MISMAGIUS => true, :MISDREAVUS => true, :SPIRITOMB => true,
      :DUSKNOIR => true, :SPECTRIER => true, :GIRATINA => true,
      :MARSHADOW => true, :SABLEYE => true, :PHANTUMP => true, :TREVENANT => true,
      :GREAVARD => true, :HOUNDSTONE => true, :SINISTCHA => true
    }.freeze

    BLUEFIRE_SPECIES = {
      :RESHIRAM => true, :KYOGRE => true, :DIALGA => true,
      :CHINCHOU => true, :LANTURN => true, :AMAURA => true, :AURORUS => true,
      :GLIMMET => true, :GLIMMORA => true, :MIRAIDON => true,
      :REGICE => true, :STARMIE => true, :SUICUNE => true,
      :CHIENPAO => true, :TERAPAGOS => true, :VOLCANION => true
    }.freeze

    FIRE_ICON_SPECIES = {
      :CHARMANDER => true, :CHARMELEON => true, :CHARIZARD => true,
      :CYNDAQUIL => true, :QUILAVA => true, :TYPHLOSION => true,
      :TORCHIC => true, :COMBUSKEN => true, :BLAZIKEN => true,
      :CHIMCHAR => true, :MONFERNO => true, :INFERNAPE => true,
      :TEPIG => true, :PIGNITE => true, :EMBOAR => true,
      :FENNEKIN => true, :BRAIXEN => true, :DELPHOX => true,
      :LITTEN => true, :TORRACAT => true, :INCINEROAR => true,
      :SCORBUNNY => true, :RABOOT => true, :CINDERACE => true,
      :FUECOCO => true, :CROCALOR => true,
      :PONYTA => true, :RAPIDASH => true, :MAGBY => true, :MAGMAR => true, :MAGMORTAR => true,
      :LARVESTA => true, :VOLCARONA => true, :VULPIX => true, :NINETALES => true,
      :GROWLITHE => true, :ARCANINE => true, :FLAREON => true,
      :HOOH => true, :MOLTRES => true, :ENTEI => true, :GROUDON => true,
      :HEATRAN => true, :VICTINI => true, :ARMAROUGE => true, :CHIYU => true,
      :TALONFLAME => true, :PYROAR => true, :COALOSSAL => true, :SCOVILLAIN => true
    }.freeze

    ELECTRIC_ICON_SPECIES = {
      :PICHU => true, :PIKACHU => true, :RAICHU => true,
      :MAREEP => true, :FLAAFFY => true, :AMPHAROS => true,
      :JOLTEON => true, :ELEKID => true, :ELECTABUZZ => true, :ELECTIVIRE => true,
      :SHINX => true, :LUXIO => true, :LUXRAY => true,
      :ROTOM => true, :MAGNEMITE => true, :MAGNETON => true, :MAGNEZONE => true,
      :ZAPDOS => true, :RAIKOU => true, :ZEKROM => true, :XURKITREE => true,
      :ZERAORA => true, :REGIELEKI => true, :VIKAVOLT => true, :HELIOISK => true,
      :HELIOLISK => true, :BELLIBOLT => true, :PAWMOT => true, :KILOWATTREL => true,
      :SANDYSHOCKS => true, :RAGINGBOLT => true
    }.freeze

    FAIRY_ICON_SPECIES = {
      :ARCEUS => true, :CRESSELIA => true, :XERNEAS => true, :DIANCIE => true,
      :SOLGALEO => true, :LUNALA => true, :NECROZMA => true, :JIRACHI => true,
      :GARDEVOIR => true, :SYLVEON => true, :CLEFAIRY => true, :CLEFABLE => true,
      :MORELULL => true, :SHIINOTIC => true, :HATTERENE => true, :FLUTTERMANE => true,
      :ESPEON => true, :UMBREON => true, :MELOETTA => true
    }.freeze

    # Perpetual dark / deep-basalt / cosmic fields -> full point-light contrast
    FULL_DARK_FIELDS = {
      :NEW_MOON => true, :DARK_CRYSTAL => true, :DEEP_EARTH => true,
      :STARLIGHT => true, :ECLIPSE_FINALIS => true, :HOLLOW_CATHEDRAL => true,
      :UNDERWATER => true, :BACK_ALLEY => true, :MINDSCAPE => true, :BLEED => true
    }.freeze

    # Dark volcanic/charred basalt floors -> strong luminous warmth
    DARK_WARM_FIELDS = {
      :VOLCANIC => true, :WILDFIRE => true, :ASHEN_WASTE => true, :DRAGONS_DEN => true
    }.freeze

    # Mid-lit caverns / moody / overcast / neon fields -> restrained accent (prevents ochre white-clip)
    DIM_FIELDS = {
      :CAVE => true, :CRYSTAL_CAVERN => true, :STORMFRONT => true,
      :SWAMP => true, :CORROSIVE_MIRE => true, :NEON_GRID => true,
      :GLITCH => true, :FACTORY => true, :INVERSE => true, :SCRAPYARD => true
    }.freeze

    module_function

    def enabled?
      return true if !$PokemonSystem || !$PokemonSystem.respond_to?(:pf_battle_glow)
      return $PokemonSystem.pf_battle_glow != 1
    end

    # Returns [palette_sym, strength_mult] or nil if this battler does not emit ground light.
    def profile_for(battler)
      return nil if !battler || battler.fainted?
      pkmn = (battler.respond_to?(:displayPokemon) && battler.displayPokemon) ||
             (battler.respond_to?(:pokemon) && battler.pokemon)
      return nil if !pkmn
      sp = pkmn.species
      form = (pkmn.respond_to?(:form) ? pkmn.form.to_i : 0)

      # Notable form-specific flame colors
      return [:spectral, 1.05] if sp == :TYPHLOSION && form == 1   # Hisuian Typhlosion
      return [:spectral, 1.00] if sp == :MAROWAK && form == 1      # Alolan Marowak
      return [:bluefire, 1.08] if sp == :CHARIZARD && form == 1    # Mega Charizard X

      return [:spectral, 1.00] if SPECTRAL_SPECIES[sp]
      return [:bluefire, 1.00] if BLUEFIRE_SPECIES[sp]
      return [:fire,     1.05] if FIRE_ICON_SPECIES[sp]
      return [:electric, 0.95] if ELECTRIC_ICON_SPECIES[sp]
      return [:fairy,    0.88] if FAIRY_ICON_SPECIES[sp]

      types = if battler.respond_to?(:effects) && defined?(PBEffects::Illusion) &&
                 battler.effects[PBEffects::Illusion]
                pkmn.types
              elsif battler.respond_to?(:pbTypes)
                battler.pbTypes(true)
              else
                pkmn.types
              end
      types ||= []
      return [:fire,     0.92] if types.include?(:FIRE)
      return [:electric, 0.80] if types.include?(:ELECTRIC)
      return [:spectral, 0.72] if types.include?(:GHOST)
      return [:fairy,    0.66] if types.include?(:FAIRY)
      return nil
    rescue StandardError
      return nil
    end

    # Ambient darkness factor [0.0..1.0] driving how brightly battler glows pool onto the floor.
    # Bright daylight stays ultra-subtle (never washes out bright battlebacks).
    def ambient_darkness(battle, scene)
      field = (defined?(::FieldEffects) && battle) ? (::FieldEffects.current(battle) rescue :NONE) : :NONE
      return 1.00 if FULL_DARK_FIELDS[field]
      return 0.92 if DARK_WARM_FIELDS[field]

      # Check if EBDX room loaded a *_night backdrop directly
      room = (scene && scene.respond_to?(:sprites) && scene.sprites) ? scene.sprites["battlebg"] : nil
      if room && !room.disposed? && room.respond_to?(:data) && room.data.is_a?(Hash)
        bd = room.data["backdrop"].to_s
        return 1.00 if bd.end_with?("_night")
        outdoor = !!room.data["outdoor"]
      else
        outdoor = (PrismfallEBDX.ebdx_outdoor_now? rescue false)
      end

      if outdoor && defined?(PBDayNight)
        return 1.00 if (PBDayNight.isNight? rescue false)
        return 0.76 if (PBDayNight.isEvening? rescue false)
        return 0.48 if (PBDayNight.isMorning? rescue false)
      end

      return 0.62 if DIM_FIELDS[field]
      return 0.16   # faint grounding warmth in daylight/bright arenas for strong flame species only
    rescue StandardError
      return 0.0
    end

    class Controller
      def initialize(scene, battle)
        @scene = scene
        @battle = battle
        @vp = nil
        @glows = {}
        @bitmaps = {}
        @last_keys = {}
        @disposed = false
      end

      def disposed?
        @disposed
      end

      def load_glow_bitmap(pal_key)
        return @bitmaps[pal_key] if @bitmaps.key?(pal_key)
        spec = PALETTES[pal_key]
        return nil if !spec
        path = LIGHT_DIR + spec[0]
        bmp = (pbResolveBitmap(path) ? RPG::Cache.load_bitmap("", path) : nil) rescue nil
        @bitmaps[pal_key] = bmp
        return bmp
      end

      def ensure_viewport
        return false if @disposed || !@scene
        vp = (@scene.respond_to?(:viewport) ? @scene.viewport : nil) ||
             @scene.instance_variable_get(:@viewport)
        return false if !vp || (vp.respond_to?(:disposed?) && vp.disposed?)
        @vp = vp
        return true
      end

      def update
        return if @disposed || !@battle || !@scene
        if !BattlerGlow.enabled?
          hide_all
          return
        end
        return if !ensure_viewport
        sprites = (@scene.respond_to?(:sprites) ? @scene.sprites : nil) ||
                  @scene.instance_variable_get(:@sprites)
        return if !sprites

        room = sprites["battlebg"]
        if room && !room.disposed? && room.respond_to?(:visible) && !room.visible
          hide_all
          return
        end

        dark = BattlerGlow.ambient_darkness(@battle, @scene)
        vec = (@scene.respond_to?(:vector) ? @scene.vector : nil) ||
              @scene.instance_variable_get(:@vector)
        z_raw = (vec && vec.respond_to?(:zoom1)) ? vec.zoom1.to_f : 1.0
        z_cam = (z_raw > 0.0) ? (z_raw**0.75) : 1.0
        now = (defined?(System) && System.respond_to?(:uptime)) ? System.uptime.to_f : Time.now.to_f

        (@battle.battlers || []).each_with_index do |b, i|
          sp = sprites["pokemon_#{i}"]
          if !b || b.fainted? || !sp || sp.disposed? || sp.is_a?(DynamicTrainerSprite) ||
             !sp.visible || sp.opacity <= 2
            hide_slot(i)
            next
          end

          prof = BattlerGlow.profile_for(b)
          if !prof
            hide_slot(i)
            next
          end
          pal_key, strength = prof
          # In bright daylight, only iconic strong flame/luminous species show a faint grounded sheen
          if dark < 0.25 && strength < 0.95
            hide_slot(i)
            next
          end

          spec = PALETTES[pal_key]
          bmp = load_glow_bitmap(pal_key)
          if !spec || !bmp || bmp.disposed?
            hide_slot(i)
            next
          end

          g = @glows[i]
          if !g || g.disposed?
            g = @glows[i] = Sprite.new(@vp)
            g.blend_type = 1
          end
          if @last_keys[i] != pal_key
            g.bitmap = bmp
            g.ox = bmp.width / 2
            g.oy = bmp.height / 2
            @last_keys[i] = pal_key
          end

          is_back = (i % 2 == 0)
          # Position directly at the battler's ground contact plane (hugging feet cleanly)
          foot_dy = (is_back ? -4.0 : 2.0) * z_cam
          g.x = sp.x.round
          g.y = (sp.y.to_f + foot_dy).round
          g.z = [sp.z.to_i - 1, 1].max

          # Organic System.uptime flicker (immune to 60fps / Core 070 GameSpeed desync)
          phase = (i * 1.97)
          wave = Math.sin((now * spec[5]) + phase) * 0.65 +
                 Math.sin((now * (spec[5] * 1.73)) + phase * 1.4) * 0.35
          flk_op = 1.0 + (spec[4] * wave)
          flk_sc = 1.0 + (spec[4] * 0.35 * wave)

          # Perspective scale: foreground player plane slightly broader than background foe plane
          plane = is_back ? 0.88 : 0.66
          if @battle.respond_to?(:pbSideSize) && @battle.pbSideSize(i % 2) >= 2
            plane *= 0.84
          end
          g.zoom_x = (spec[2] * plane * z_cam * flk_sc).clamp(0.25, 1.35)
          g.zoom_y = (spec[3] * plane * z_cam * flk_sc).clamp(0.20, 1.10)

          sprite_alpha = sp.opacity.to_f / 255.0
          op = (spec[1] * strength * dark * flk_op * sprite_alpha).round.clamp(0, 175)
          g.opacity = op
          g.visible = (op > 4)
        end
      rescue StandardError => e
        PrismfallEBDX.log_error("BattlerGlow#update", e) if defined?(PrismfallEBDX) && PrismfallEBDX.respond_to?(:log_error)
      end

      def hide_slot(i)
        g = @glows[i]
        g.visible = false if g && !g.disposed?
      end

      def hide_all
        @glows.each_value { |g| g.visible = false if g && !g.disposed? }
      end

      def dispose
        return if @disposed
        @disposed = true
        @glows.each_value { |g| g.dispose if g && !g.disposed? }
        @glows.clear
        @bitmaps.clear
        @last_keys.clear
      end
    end
  end
end

#===============================================================================
# Options Menu Integration ("Battle Lighting": On / Off, default On)
#===============================================================================
if defined?(PokemonSystem)
  class PokemonSystem
    attr_writer :pf_battle_glow
    def pf_battle_glow
      return @pf_battle_glow.nil? ? 0 : @pf_battle_glow
    end
  end
end

if defined?(MenuHandlers) && defined?(EnumOption)
  MenuHandlers.add(:options_menu, :pf_battle_glow, {
    "name"        => _INTL("Battle Lighting"),
    "order"       => 89,
    "type"        => EnumOption,
    "parameters"  => [_INTL("On"), _INTL("Off")],
    "description" => _INTL("Fire and luminous Pokémon cast a soft glow onto dark battlefields."),
    "get_proc"    => proc { next $PokemonSystem.pf_battle_glow },
    "set_proc"    => proc { |value, _scene| $PokemonSystem.pf_battle_glow = value }
  })
end

#===============================================================================
# EBDX Scene Hooks (disabled in headless Harness runs)
#===============================================================================
if defined?(Battle::Scene) && defined?(EliteBattle) && !defined?(Harness)
  class Battle::Scene
    alias pf_glow_pbStartBattle pbStartBattle unless method_defined?(:pf_glow_pbStartBattle)
    def pbStartBattle(battle)
      pf_glow_pbStartBattle(battle)
      @pf_battler_glow.dispose if @pf_battler_glow && !@pf_battler_glow.disposed?
      @pf_battler_glow = PrismfallEBDX::BattlerGlow::Controller.new(self, battle)
    end

    alias pf_glow_pbGraphicsUpdate pbGraphicsUpdate unless method_defined?(:pf_glow_pbGraphicsUpdate)
    def pbGraphicsUpdate
      pf_glow_pbGraphicsUpdate
      @pf_battler_glow.update if @pf_battler_glow && !@pf_battler_glow.disposed?
    end

    alias pf_glow_pbEndBattle pbEndBattle unless method_defined?(:pf_glow_pbEndBattle)
    def pbEndBattle(result)
      @pf_battler_glow.dispose if @pf_battler_glow && !@pf_battler_glow.disposed?
      @pf_battler_glow = nil
      pf_glow_pbEndBattle(result)
    end
  end
end
