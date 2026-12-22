#===============================================================================
# Prismfall EBDX Bridge - 020 the battle info screen (Claude, 2026-12-22; plain and code-drawn, Gemini's to restyle)
#
# Q on the command menu or the Fight menu opens it; Left and Right turn the pages, Up and Down scroll a long one, and
# Q or Back closes it. Prismfall::BattleInfo (Core 076) says what is on each page.
#===============================================================================
if defined?(CommandWindowEBDX)
  class PrismfallBattleInfoScreen
    WHITE  = Color.new(248, 248, 248)
    SHADE  = Color.new(48, 40, 72)
    DIM    = Color.new(176, 176, 200)
    UP     = Color.new(120, 232, 128)
    DOWN   = Color.new(248, 128, 112)
    ACCENT = Color.new(120, 96, 200)
    MINE   = Color.new(88, 152, 232)
    THEIRS = Color.new(224, 96, 96)
    LINE   = 24
    TOP    = 52

    def initialize(battle, scene)
      @battle = battle
      @scene = scene
      @pages = Prismfall::BattleInfo.pages(battle)
      @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @viewport.z = 999_999
      @w = Graphics.width
      @h = Graphics.height
      @back = Sprite.new(@viewport)
      @back.bitmap = Bitmap.new(@w, @h)
      @back.bitmap.fill_rect(0, 0, @w, @h, Color.new(20, 16, 36, 236))
      @back.bitmap.fill_rect(0, 0, @w, 40, Color.new(48, 36, 88))
      @back.bitmap.fill_rect(0, 40, @w, 2, ACCENT)
      @page = Sprite.new(@viewport)
      @page.bitmap = Bitmap.new(@w, @h)
      pbSetSmallFont(@page.bitmap)
      @index = [battle.instance_variable_get(:@pf_info_page).to_i, @pages.length - 1].min
      @scroll = 0
      draw
    end

    def dispose
      @battle.instance_variable_set(:@pf_info_page, @index)
      [@back, @page].each { |s| s.bitmap.dispose; s.dispose }
      @viewport.dispose
    end

    def run
      pbSEPlay("EBDX/SE_Select2")
      loop do
        tick
        break if Input.trigger?(Input::AUX1) || Input.trigger?(Input::BACK) || Input.trigger?(Input::USE)
        old = [@index, @scroll]
        if Input.repeat?(Input::RIGHT)
          @index = (@index + 1) % @pages.length
          @scroll = 0
        elsif Input.repeat?(Input::LEFT)
          @index = (@index - 1) % @pages.length
          @scroll = 0
        elsif Input.repeat?(Input::DOWN)
          @scroll += 1 if @scroll < @scroll_max
        elsif Input.repeat?(Input::UP)
          @scroll -= 1 if @scroll > 0
        end
        next if old == [@index, @scroll]
        pbSEPlay("EBDX/SE_Select1")
        draw
      end
      pbPlayCancelSE
      tick   # so the menu underneath doesn't read the closing press as its own
    end

    def tick
      @scene.pbGraphicsUpdate
      @scene.pbInputUpdate
      @scene.pbFrameUpdate
    end

    #---------------------------------------------------------------------------
    def text(str, x, y, color = WHITE, align = 0)
      pbDrawTextPositions(@page.bitmap, [[str, x, y, (align == 1) ? :right : (align == 2) ? :center : :left, color, SHADE]])
    end

    def wrap(str, width)
      lines = [""]
      str.to_s.split(" ").each do |word|
        trial = lines[-1].empty? ? word : "#{lines[-1]} #{word}"
        if @page.bitmap.text_size(trial).width > width && !lines[-1].empty?
          lines << word
        else
          lines[-1] = trial
        end
      end
      return lines
    end

    # [name, value] rows from y down; returns the rows that didn't fit
    def rows(list, x, width, y, bottom)
      list.each_with_index do |(name, value), i|
        if y + LINE > bottom
          text(_INTL("and {1} more", list.length - i), x, y - LINE + 2, DIM) if i > 0
          return
        end
        text(name, x, y)
        text(value, x + width, y, DIM, 1) if value && !value.empty?
        y += LINE
      end
    end

    def heading(str, x, y, width, color)
      @page.bitmap.fill_rect(x, y + 20, width, 2, color)
      text(str, x, y, color)
    end

    def draw
      @page.bitmap.clear
      @scroll_max = 0
      page = @pages[@index]
      text(page[:title], 16, 10)
      text(_INTL("{1} of {2}", @index + 1, @pages.length), @w - 16, 10, DIM, 1)
      case page[:kind]
      when :battle  then draw_battle(page)
      when :field   then draw_field(page)
      when :battler then draw_battler(page)
      end
      help = (@scroll_max > 0) ? _INTL("Left, Right: pages    Up, Down: scroll    Q: close") : _INTL("Left, Right: pages    Q: close")
      text(help, @w / 2, @h - 24, DIM, 2)
    end

    def draw_battle(page)
      col = (@w - 48) / 2
      heading(_INTL("Turn {1}", page[:turn]), 16, TOP, @w - 32, ACCENT)
      list = page[:lines]
      if list.empty?
        text(_INTL("No weather or terrain."), 16, TOP + 28, DIM)
      else
        list.first(6).each_with_index do |(name, value), i|
          x = 16 + (i % 2) * (col + 16)
          y = TOP + 28 + (i / 2) * LINE
          text(name, x, y)
          text(value, x + col, y, DIM, 1) if value && !value.empty?
        end
      end
      y = TOP + 28 + 3 * LINE + 8
      [[_INTL("Your side"), page[:mine], 16, MINE], [_INTL("Their side"), page[:theirs], 32 + col, THEIRS]].each do |t, l, x, c|
        heading(t, x, y, col, c)
        text(_INTL("Nothing set up."), x, y + 28, DIM) if l.empty?
        rows(l, x, col, y + 28, @h - 30)
      end
    end

    def draw_field(page)
      lines = page[:lines].flat_map { |l| wrap(l, @w - 32) }
      fit = (@h - 34 - TOP) / LINE
      @scroll_max = [lines.length - fit, 0].max
      (lines[@scroll, fit] || []).each_with_index { |l, i| text(l, 16, TOP + i * LINE) }
    end

    def draw_battler(page)
      bmp = @page.bitmap
      color = page[:mine] ? MINE : THEIRS
      left = 200
      right = 16 + left + 20
      rw = @w - right - 16
      heading(_INTL("Stat changes"), 16, TOP, left, color)
      page[:stages].each_with_index do |(name, n), i|
        y = TOP + 28 + i * LINE
        text(name, 16, y)
        6.times do |k|
          on = k < n.abs
          bmp.fill_rect(108 + k * 12, y + 5, 9, 9, on ? ((n > 0) ? UP : DOWN) : Color.new(64, 56, 92))
        end
        text((n > 0) ? "+#{n}" : n.to_s, 16 + left, y, (n > 0) ? UP : DOWN, 1) if n != 0
      end
      draw_types(page[:types], 16, TOP + 28 + 7 * LINE + 8) if page[:types]
      heading(page[:mine] ? _INTL("Yours") : _INTL("Theirs"), right, TOP, rw, color)
      list = [[_INTL("Ability"), page[:ability]]]
      list << [_INTL("Item"), page[:item]] if page[:item]
      rows(list, right, rw, TOP + 28, @h)
      y = TOP + 28 + list.length * LINE
      if page[:moves]
        text(_INTL("Moves seen"), right, y)
        text(_INTL("None yet"), right + rw, y, DIM, 1) if page[:moves].empty?
        page[:moves].each_with_index { |m, i| text(m, right + 16 + (i % 2) * (rw / 2), y + LINE * (1 + i / 2), DIM) }
        y += LINE * (1 + (page[:moves].length + 1) / 2)
      end
      y += 8
      rows(page[:lines], right, rw, y, @h - 30)
    end

    def draw_types(types, x, y)
      file = pbResolveBitmap("Graphics/UI/types")
      return if !file
      sheet = Bitmap.new(file)
      types.uniq.each_with_index do |t, i|
        n = GameData::Type.get(t).icon_position
        @page.bitmap.blt(x + i * 68, y, sheet, Rect.new(0, n * 28, 64, 28))
      end
      sheet.dispose
    end
  end

  class Battle::Scene
    PF_HUD_FIELDS = [:PRISM_ARENA, :CHESS_BOARD, :ECLIPSE_FINALIS].freeze

    # A small "Q: info" in the corner while either menu is up.
    def pf_info_tag(on)
      tag = @sprites["pf_info_tag"]
      if !tag || tag.disposed?
        return if !on
        tag = @sprites["pf_info_tag"] = Sprite.new(@msgview)
        tag.bitmap = Bitmap.new(72, 24)
        pbSetSmallFont(tag.bitmap)
        tag.bitmap.fill_rect(0, 0, 72, 24, Color.new(20, 16, 36, 150))
        pbDrawTextPositions(tag.bitmap, [[_INTL("Q: info"), 36, 4, :center, Color.new(248, 248, 248), Color.new(48, 40, 72)]])
        tag.x = Graphics.width - 76   # the top right corner: the foes' boxes are top left
        tag.z = 150
      end
      hud = defined?(::FieldEffects) && PF_HUD_FIELDS.include?(::FieldEffects.current(@battle))
      tag.y = hud ? 52 : 4   # under the three fields' own scoreboards (Bridge 013, 014, 018)
      tag.visible = on
    end

    alias pf_info_updateWindow updateWindow unless method_defined?(:pf_info_updateWindow)
    def updateWindow(cw)
      pf_info_updateWindow(cw)
      return if !cw.equal?(@commandWindow) && !cw.equal?(@fightWindow)
      return if @safaribattle || !Input.trigger?(Input::AUX1)
      screen = PrismfallBattleInfoScreen.new(@battle, self)
      begin
        screen.run
      ensure
        screen.dispose
      end
    end
  end

  [CommandWindowEBDX, FightWindowEBDX].each do |klass|
    klass.class_eval do
      alias_method :pf_info_showPlay, :showPlay unless method_defined?(:pf_info_showPlay)
      def showPlay(*args)
        ret = pf_info_showPlay(*args)
        (@scene.pf_info_tag(true) rescue nil) if !@scene.instance_variable_get(:@safaribattle)
        return ret
      end

      alias_method :pf_info_hidePlay, :hidePlay unless method_defined?(:pf_info_hidePlay)
      def hidePlay(*args)
        (@scene.pf_info_tag(false) rescue nil)
        return pf_info_hidePlay(*args)
      end
    end
  end
end
