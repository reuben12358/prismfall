#===============================================================================
# Prismfall Core - 046 Pinned Main Quest Overworld HUD
#-------------------------------------------------------------------------------
# Displays a sleek, unobtrusive dark-glass Main Quest card in the top-left of
# the overworld screen so the player always knows their current objective
# without having to open the Pause Menu.
#
#   * Enabled by default for new saves ($PokemonGlobal.pf_quest_pinned != false).
#   * Toggleable from:
#       1) Pause Menu (press Shift / Special, or via the Quests menu)
#       2) Quest Log Main tab (press Z / Use to Pin/Unpin)
#   * Auto-hides cleanly during battles, menus, message windows, running events
#     / cutscenes, map transfers, chapter cards, advanced animations, and while
#     the "MAIN QUEST UPDATED" slide-in banner or location signpost is visible.
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_quest_pinned
end

module Prismfall
  module QuestPinHUD
    CARD_X      = 8
    CARD_Y      = 8
    CARD_MAX_W  = 348
    CARD_MIN_W  = 184
    PAD_X       = 10
    ACCENT_W    = 4

    BG_OUTER    = Color.new(6, 10, 18, 210)
    BG_INNER    = Color.new(15, 22, 34, 218)
    BORDER_GOLD = Color.new(226, 204, 132, 185)
    ACCENT_GOLD = Color.new(238, 210, 126, 255)
    TITLE_COL   = Color.new(242, 214, 128)
    TEXT_COL    = Color.new(236, 240, 246)
    SHADOW_COL  = Color.new(0, 0, 0, 210)

    @location_windows = []

    def self.register_location_window(win)
      @location_windows ||= []
      @location_windows << win
    end

    def self.pinned?
      return false if !$PokemonGlobal
      # Default ON for new players so nobody gets lost!
      $PokemonGlobal.pf_quest_pinned = true if $PokemonGlobal.pf_quest_pinned.nil?
      return !!$PokemonGlobal.pf_quest_pinned
    end

    def self.pinned=(val)
      return if !$PokemonGlobal
      $PokemonGlobal.pf_quest_pinned = !!val
      dispose if !val
    end

    def self.toggle!
      self.pinned = !pinned?
      return pinned?
    end

    def self.location_window_showing?
      if @location_windows && !@location_windows.empty?
        @location_windows.reject! { |w| !w || (w.respond_to?(:disposed?) && w.disposed?) }
        return true if !@location_windows.empty?
      end
      return false if !$scene.is_a?(Scene_Map)
      lw = $scene.instance_variable_get(:@location_window) rescue nil
      return true if lw && lw.respond_to?(:disposed?) && !lw.disposed?
      return false
    end

    def self.blocked?
      return true if !pinned?
      return true if !defined?(Prismfall::MainQuest)
      return true if !$scene.is_a?(Scene_Map) || !$game_temp || !$game_player || !$game_map
      return true if $game_temp.in_battle || $game_temp.in_menu || $game_temp.message_window_showing
      return true if $game_temp.player_transferring || $game_temp.transition_processing
      return true if pbMapInterpreterRunning?
      return true if Prismfall::MainQuest.respond_to?(:banner_showing?) && Prismfall::MainQuest.banner_showing?
      return true if defined?(Prismfall::ChapterCards) && Prismfall::ChapterCards.respond_to?(:playing?) &&
                     Prismfall::ChapterCards.playing?
      return true if defined?(Prismfall::SpeedUp) && Prismfall::SpeedUp.locked?
      return true if location_window_showing?
      return false
    end

    # Word-wrap helper using actual Bitmap#text_size so text never clips or overflows
    def self.wrap_lines(bmp, text, max_w, max_lines = 2)
      words = text.to_s.strip.split(/\s+/)
      return [] if words.empty?
      lines = []
      cur = ""
      words.each do |w|
        cand = cur.empty? ? w : "#{cur} #{w}"
        if bmp.text_size(cand).width <= max_w
          cur = cand
        else
          lines.push(cur) if !cur.empty?
          cur = w
          break if lines.length >= max_lines
        end
      end
      lines.push(cur) if !cur.empty? && lines.length < max_lines
      # Truncate cleanly with ellipsis if there were more words
      if lines.length == max_lines
        joined = lines.join(" ")
        if joined.length < words.join(" ").length
          last = lines[-1]
          while last.length > 3 && bmp.text_size("#{last}...").width > max_w
            last = last[0...-1]
          end
          lines[-1] = "#{last.rstrip}..."
        end
      end
      return lines
    end

    def self.build_card(sig, title, text)
      dispose
      @sig = sig
      @vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @vp.z = 99980

      probe = Bitmap.new(8, 8)
      pbSetSmallFont(probe)
      probe.font.size = 18 if probe.font.size > 18
      header = _INTL("QUEST · {1}", title)
      avail_w = CARD_MAX_W - (ACCENT_W + PAD_X * 2 + 4)
      lines = wrap_lines(probe, text, avail_w, 2)
      head_w = probe.text_size(header).width
      body_w = lines.map { |l| probe.text_size(l).width }.max || 0
      probe.dispose

      w = [[head_w, body_w].max + ACCENT_W + (PAD_X * 2) + 8, CARD_MIN_W].max
      w = [w, CARD_MAX_W].min
      h = 24 + (lines.length * 16) + 8

      @sprite = BitmapSprite.new(w, h, @vp)
      bmp = @sprite.bitmap
      # Outer dark frame + subtle gold border + midnight glass interior
      bmp.fill_rect(0, 0, w, h, BG_OUTER)
      bmp.fill_rect(1, 1, w - 2, h - 2, BORDER_GOLD)
      bmp.fill_rect(2, 2, w - 4, h - 4, BG_INNER)
      # Left gold ribbon
      bmp.fill_rect(2, 2, ACCENT_W, h - 4, ACCENT_GOLD)
      # Subtle divider under header
      bmp.fill_rect(ACCENT_W + 8, 22, w - ACCENT_W - 14, 1, Color.new(226, 204, 132, 60))

      pbSetSmallFont(bmp)
      bmp.font.size = 18 if bmp.font.size > 18
      tx = ACCENT_W + PAD_X
      positions = [[header, tx, 3, :left, TITLE_COL, SHADOW_COL]]
      lines.each_with_index do |ln, idx|
        positions.push([ln, tx, 24 + (idx * 16), :left, TEXT_COL, SHADOW_COL])
      end
      pbDrawTextPositions(bmp, positions)

      @sprite.x = CARD_X
      @sprite.y = CARD_Y
      @sprite.opacity = 242
    end

    def self.update
      if !$PokemonGlobal || !$game_variables
        dispose
        return
      end
      if blocked?
        @sprite.visible = false if @sprite && !@sprite.disposed?
        return
      end

      cur = Prismfall::MainQuest.current
      sig = [$PokemonGlobal.object_id, cur[:chapter], cur[:step], cur[:interlude], cur[:title], cur[:text]]
      if !@sprite || @sprite.disposed? || @sig != sig
        build_card(sig, cur[:title], cur[:text])
      end
      @sprite.visible = true if @sprite && !@sprite.disposed?
    end

    def self.dispose
      @sprite&.dispose
      @vp&.dispose
      @sprite = nil
      @vp = nil
      @sig = nil
    end
  end
end

if defined?(EventHandlers)
  EventHandlers.add(:on_frame_update, :prismfall_quest_pin_hud, proc { Prismfall::QuestPinHUD.update })
end

# Also hook PrismfallQuestLogScene (009_Trials_QuestLog.rb) so pressing USE (Z/Enter)
# on the Main tab toggles the on-screen Quest Pin directly, with a crisp footer prompt!
if defined?(PrismfallQuestLogScene)
  class PrismfallQuestLogScene
    alias __pf_pin_refresh_main refresh_main unless method_defined?(:__pf_pin_refresh_main)
    def refresh_main(bmp, w)
      __pf_pin_refresh_main(bmp, w)
      return if !defined?(Prismfall::QuestPinHUD)
      pinned = Prismfall::QuestPinHUD.pinned?
      badge_txt = pinned ? _INTL("[Z] Pinned to Screen: ON") : _INTL("[Z] Pin to Screen: OFF")
      col = pinned ? GOLD : GREYED
      pbSetSmallFont(bmp)
      pbDrawTextPositions(bmp, [[badge_txt, w - 28, HEAD_TOP + 5, :right, col, SHADOW]])
    end

    alias __pf_pin_main main unless method_defined?(:__pf_pin_main)
    def main
      start
      loop do
        Graphics.update
        Input.update
        count = rows_for(@tab).length
        if Input.trigger?(Input::BACK)
          pbPlayCloseMenuSE
          break
        elsif Input.trigger?(Input::LEFT) || Input.trigger?(Input::RIGHT)
          @tab = (@tab + ((Input.trigger?(Input::LEFT)) ? TABS.length - 1 : 1)) % TABS.length
          pbPlayCursorSE
          refresh
        elsif @tab == MAIN_TAB
          if Input.trigger?(Input::USE) && defined?(Prismfall::QuestPinHUD)
            Prismfall::QuestPinHUD.toggle!
            pbPlayDecisionSE
            refresh
          else
            move = (Input.repeat?(Input::UP)) ? -1 : (Input.repeat?(Input::DOWN)) ? 1 : 0
            new_top = [[@top[@tab] + move, count - MAIN_ROWS].min, 0].max
            if move != 0 && new_top != @top[@tab]
              @top[@tab] = new_top
              pbPlayCursorSE
              refresh
            end
          end
        elsif (Input.repeat?(Input::UP) || Input.repeat?(Input::DOWN)) && count > 0
          @index[@tab] = (@index[@tab] + ((Input.repeat?(Input::UP)) ? -1 : 1)) % count
          @top[@tab] = @index[@tab] if @index[@tab] < @top[@tab]
          @top[@tab] = @index[@tab] - ROWS + 1 if @index[@tab] >= @top[@tab] + ROWS
          pbPlayCursorSE
          refresh
        end
      end
      finish
    end
  end
end

if defined?(LocationWindow)
  module Prismfall
    module QuestPinLocationWindowHook
      def initialize(*args)
        super
        Prismfall::QuestPinHUD.register_location_window(self)
      end
    end
  end
  LocationWindow.prepend(Prismfall::QuestPinLocationWindowHook)
end

