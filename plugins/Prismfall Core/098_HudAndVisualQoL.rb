#===============================================================================
# Prismfall Core - 098 Speed-Up Indicator HUD & Midnight-Glass Tracker Pill
#-------------------------------------------------------------------------------
# Finishes the visual overworld/battle polish layer for 060_Tracker.rb &
# 070_GameSpeed.rb with zero HUD collisions:
#   1. Top-Right Speed-Up Badge (Prismfall::SpeedHud):
#        Shows a sleek Midnight-Glass `» x2 / x3 / x4` badge at top-right
#        whenever Prismfall::GameSpeed.factor > 1 (in overworld & battle),
#        auto-hiding cleanly during menus, locked cutscenes, or normal 1x speed.
#   2. Bottom-Left Midnight-Glass Species Tracker Pill (upgrades 060_Tracker.rb):
#        Relocates the Tracker pill from top-left (where it collided with
#        046_QuestPinHUD.rb and LocationWindow) to bottom-left (x=8, y=336),
#        adding a real mini PokemonSpeciesIconSprite, gold chain badge, active
#        IV/HA/Egg perk readout, and a sparkling gold border when a shiny patch
#        is active on the map!
#===============================================================================
module Prismfall
  module SpeedHud
    BADGE_W = 68
    BADGE_H = 24
    MARGIN  = 8

    module_function

    def active_factor
      return 1 if !defined?(Prismfall::GameSpeed)
      return Prismfall::GameSpeed.factor.to_i
    rescue StandardError
      return 1
    end

    def visible_now?
      return false if active_factor <= 1
      return false if !defined?(Viewport) || !defined?(BitmapSprite)
      return false if !$scene || !$game_temp || !$player
      return false if $game_temp.in_menu || $game_temp.player_transferring || $game_temp.transition_processing
      return false if defined?(Prismfall::SpeedUp) && Prismfall::SpeedUp.locked?
      return false if defined?(Prismfall::ChapterCards) && Prismfall::ChapterCards.respond_to?(:playing?) &&
                      Prismfall::ChapterCards.playing?
      return true
    end

    def badge_colors(factor)
      ui = Prismfall::InternalUI
      case factor
      when 4 then [ui::AMBER_BG, ui::AMBER, ui::GOLD]
      when 3 then [ui::GOLD_PILL_BG, ui::GOLD, ui::GOLD]
      else        [ui::CYAN_PILL_BG, ui::CYAN, ui::TEXT_WHITE]
      end
    end

    def rebuild(factor)
      dispose
      @factor = factor
      @vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @vp.z = 99_985
      @sprite = BitmapSprite.new(BADGE_W, BADGE_H, @vp)
      @sprite.x = Graphics.width - BADGE_W - MARGIN
      @sprite.y = MARGIN
      @sprite.opacity = 236

      bg, br, fg = badge_colors(factor)
      ui = Prismfall::InternalUI
      bmp = @sprite.bitmap
      ui.draw_box(bmp, 0, 0, BADGE_W, BADGE_H, bg, br)
      pbSetSmallFont(bmp)
      bmp.font.size = 16 if bmp.font.size > 16
      pbDrawTextPositions(bmp, [[_INTL("» x{1}", factor), BADGE_W / 2, 3, :center, fg, ui::SHADOW]])
    end

    def update
      if !visible_now?
        @sprite.visible = false if @sprite && !@sprite.disposed?
        return
      end
      f = active_factor
      rebuild(f) if !@sprite || @sprite.disposed? || @factor != f
      @sprite.visible = true if @sprite && !@sprite.disposed?
    rescue StandardError
      nil
    end

    def dispose
      @sprite&.dispose
      @vp&.dispose
      @sprite = nil
      @vp = nil
      @factor = nil
    end
  end

  module TrackerHud
    PILL_X = 8
    PILL_W = 260
    PILL_H = 42

    module_function

    def perk_summary(chain, note, shiny_spot)
      return _INTL("★ SHINY PATCH SPOTTED!") if shiny_spot
      return _INTL("Patch {1} — searching...", note) if note && !note.to_s.empty?
      b = Prismfall::PrismNav.radar_bonuses(chain)
      parts = []
      parts.push("31-IV:#{b[:ivs]}") if b[:ivs] > 0
      parts.push("HA:#{b[:ha_pct]}%") if b[:ha_pct] > 0
      parts.push("Egg:#{b[:egg_pct]}%") if b[:egg_pct] > 0
      parts.push("Shiny+#{b[:shiny_rolls]}") if b[:shiny_rolls] > 0
      return parts.empty? ? _INTL("Walk into rustling patch (don't run!)") : parts.join(" · ")
    end
  end
end

if defined?(EventHandlers)
  EventHandlers.add(:on_frame_update, :pf_speed_hud, proc { Prismfall::SpeedHud.update })
end

# Also refresh SpeedHud on Graphics.update so toggling [W] mid-battle (or inside
# EBDX / scene loops that do not tick :on_frame_update) updates the badge immediately.
if defined?(Graphics) && Graphics.respond_to?(:update)
  module Graphics
    class << self
      unless method_defined?(:__pf_hud98_graphics_update)
        alias __pf_hud98_graphics_update update
        def update
          Prismfall::SpeedHud.update
          __pf_hud98_graphics_update
        end
      end
    end
  end
end

#===============================================================================
# Upgrade 060_Tracker.rb's Plain-Text HUD to Bottom-Left Midnight-Glass Pill
#===============================================================================
if defined?(Spriteset_Global) && defined?(Prismfall::Tracker)
  class Spriteset_Global
    alias __pf_hud98_initialize initialize unless private_method_defined?(:__pf_hud98_initialize)
    def initialize
      __pf_hud98_initialize
      if @pf_tracker_hud && !@pf_tracker_hud.disposed?
        @pf_tracker_hud.bitmap&.dispose
        @pf_tracker_hud.bitmap = Bitmap.new(Prismfall::TrackerHud::PILL_W, Prismfall::TrackerHud::PILL_H)
        @pf_tracker_hud.x = Prismfall::TrackerHud::PILL_X
        @pf_tracker_hud.y = Graphics.height - Prismfall::TrackerHud::PILL_H - 8
        @pf_tracker_hud.z = 99_000
      end
      @pf_tracker_icon = nil
      @pf_tracker_icon_species = nil
      @pf_tracker_key98 = nil
    end

    alias __pf_hud98_dispose dispose unless method_defined?(:__pf_hud98_dispose)
    def dispose
      if @pf_tracker_icon
        @pf_tracker_icon.dispose if !@pf_tracker_icon.disposed?
        @pf_tracker_icon = nil
      end
      @pf_tracker_icon_species = nil
      __pf_hud98_dispose
    end

    # Replace 060_Tracker's plain-text update while still invoking the pre-tracker chain
    alias __pf_hud98_update update unless method_defined?(:__pf_hud98_update)
    def update
      # Call the original chain BEFORE 060_Tracker's plain-text draw if available
      if respond_to?(:__pf_tracker_update)
        __pf_tracker_update
      else
        __pf_hud98_update
      end
      return if !@pf_tracker_hud || @pf_tracker_hud.disposed?

      tr = Prismfall::Tracker
      on = tr.tracking? && $game_temp && !$game_temp.in_battle && !$game_temp.in_menu &&
           !$game_temp.player_transferring && !$game_temp.transition_processing
      tr.note_timer = tr.note_timer.to_i - 1 if tr.note_timer.to_i > 0
      note = (tr.note_timer.to_i > 0) ? tr.note : nil
      shiny_spot = !!(tr.spot && tr.spot[:shiny])

      vis = on && !$game_temp.message_window_showing && !pbMapInterpreterRunning?
      @pf_tracker_hud.visible = vis

      # Maintain live mini species icon
      if vis && tr.target
        if @pf_tracker_icon_species != tr.target || !@pf_tracker_icon || @pf_tracker_icon.disposed?
          @pf_tracker_icon&.dispose if @pf_tracker_icon && !@pf_tracker_icon.disposed?
          if defined?(PokemonSpeciesIconSprite)
            @pf_tracker_icon = PokemonSpeciesIconSprite.new(tr.target, @@viewport2)
            @pf_tracker_icon.setOffset(PictureOrigin::CENTER) if @pf_tracker_icon.respond_to?(:setOffset)
            @pf_tracker_icon.zoom_x = 0.58 if @pf_tracker_icon.respond_to?(:zoom_x=)
            @pf_tracker_icon.zoom_y = 0.58 if @pf_tracker_icon.respond_to?(:zoom_y=)
            @pf_tracker_icon.x = Prismfall::TrackerHud::PILL_X + 24
            @pf_tracker_icon.y = Graphics.height - (Prismfall::TrackerHud::PILL_H / 2) - 8
            @pf_tracker_icon.z = 99_005
          end
          @pf_tracker_icon_species = tr.target
        end
        if @pf_tracker_icon && !@pf_tracker_icon.disposed?
          @pf_tracker_icon.visible = true
          @pf_tracker_icon.update
        end
      elsif @pf_tracker_icon && !@pf_tracker_icon.disposed?
        @pf_tracker_icon.visible = false
      end

      key = on ? [tr.target, tr.chain, note, shiny_spot] : nil
      return if key == @pf_tracker_key98
      @pf_tracker_key98 = key

      bmp = @pf_tracker_hud.bitmap
      bmp.clear
      return if !on

      ui = Prismfall::InternalUI
      w = Prismfall::TrackerHud::PILL_W
      h = Prismfall::TrackerHud::PILL_H
      bg_c = shiny_spot ? Color.new(54, 42, 16, 236) : ui::HEADER_BG
      br_c = shiny_spot ? ui::GOLD : ui::GOLD_DIM
      ui.draw_box(bmp, 0, 0, w, h, bg_c, br_c)
      bmp.fill_rect(2, 2, 4, h - 4, shiny_spot ? ui::AMBER : ui::CYAN)

      sp_name = (GameData::Species.try_get(tr.target)&.name || tr.target.to_s)
      sub_txt = Prismfall::TrackerHud.perk_summary(tr.chain, note, shiny_spot)
      pbSetSmallFont(bmp)
      bmp.font.size = 16 if bmp.font.size > 16
      pbDrawTextPositions(bmp, [
        [sp_name, 46, 3, :left, shiny_spot ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW]
      ])
      ui.draw_pill(bmp, w - 76, 4, 68, 17, _INTL("CHAIN {1}", tr.chain),
                   shiny_spot ? ui::AMBER_BG : ui::GOLD_PILL_BG, ui::GOLD, ui::GOLD, 12)
      bmp.font.size = 13 if bmp.font.size > 13
      sub_col = shiny_spot ? ui::GOLD : (note ? ui::AMBER : ui::CYAN)
      pbDrawTextPositions(bmp, [[sub_txt, 46, 23, :left, sub_col, ui::SHADOW]])
    end
  end
end
