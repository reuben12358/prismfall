#===============================================================================
# Prismfall EBDX Bridge - 020 the battle info screen
# (Logic contract: Claude 2026-12-22 / Core 076; Dark-Glass PC HUD restyle: Gemini 2026-12-24)
#
# Q on the command menu or the Fight menu opens it; Left and Right turn the pages,
# Up and Down scroll a long one, and Q or Back closes it.
# Prismfall::BattleInfo (Core 076) supplies the exact facts on each page.
#
# Visual language: sleek single-screen translucent obsidian-slate glass panels
# with subtle frosted specular edges, side-colored accent rails (cerulean = yours,
# crimson = theirs, prism gold/violet = battle & field), segmented glowing stat
# stage pips, width-clamped move-chip grids, live scrollbar, and a rounded
# keycap [Q] INFO badge.
#===============================================================================
if defined?(CommandWindowEBDX)
  class PrismfallBattleInfoScreen
    # Core text palette (high-contrast legible on dark translucent slate)
    WHITE      = Color.new(244, 247, 255)
    SHADE      = Color.new(10, 13, 24, 235)
    DIM        = Color.new(164, 176, 206)
    MUTED      = Color.new(118, 130, 162)
    UP         = Color.new(108, 238, 146)
    UP_EDGE    = Color.new(44, 150, 82)
    DOWN       = Color.new(250, 118, 110)
    DOWN_EDGE  = Color.new(168, 48, 48)
    GOLD       = Color.new(246, 212, 122)
    AMBER      = Color.new(252, 186, 88)
    ACCENT     = Color.new(142, 118, 232)
    FIELD_ACC  = Color.new(236, 194, 98)
    MINE       = Color.new(88, 174, 248)
    THEIRS     = Color.new(240, 102, 108)

    # Glass surfaces & borders
    SCRIM      = Color.new(6, 9, 18, 172)
    SHELL_BG   = Color.new(13, 18, 32, 224)
    SHELL_TOP  = Color.new(22, 30, 52, 234)
    SHELL_OUT  = Color.new(6, 8, 15, 245)
    SHELL_RIM  = Color.new(132, 156, 206, 115)
    SHELL_HI   = Color.new(210, 226, 255, 58)
    CARD_BG    = Color.new(18, 25, 44, 206)
    CARD_BG2   = Color.new(24, 33, 56, 208)
    CARD_RIM   = Color.new(108, 130, 178, 86)
    DIVIDER    = Color.new(96, 116, 162, 72)
    PILL_BG    = Color.new(11, 16, 28, 218)
    SLOT_OFF   = Color.new(42, 50, 76, 225)
    SLOT_RING  = Color.new(14, 18, 32, 230)

    STATUS_COLORS = {
      "Burn"           => [Color.new(248, 112, 74),  Color.new(86, 28, 18, 220)],
      "Paralysis"      => [Color.new(250, 206, 78),  Color.new(82, 62, 14, 220)],
      "Poison"         => [Color.new(198, 118, 242), Color.new(64, 24, 88, 220)],
      "Badly Poisoned" => [Color.new(216, 96, 248),  Color.new(74, 18, 96, 220)],
      "Toxic"          => [Color.new(216, 96, 248),  Color.new(74, 18, 96, 220)],
      "Sleep"          => [Color.new(146, 178, 248), Color.new(32, 46, 88, 220)],
      "Freeze"         => [Color.new(124, 234, 250), Color.new(22, 68, 88, 220)],
      "Frostbite"      => [Color.new(124, 234, 250), Color.new(22, 68, 88, 220)]
    }.freeze

    FONT_BODY  = 21
    FONT_PILL  = 18
    FONT_CHIP  = 16

    LINE   = 23
    MX     = 10
    MY     = 8
    HDR_H  = 42
    FTR_H  = 30
    TOP    = MY + HDR_H + 10

    def initialize(battle, scene)
      @battle = battle
      @scene = scene
      @pages = Prismfall::BattleInfo.pages(battle)
      @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @viewport.z = 999_999
      @w = Graphics.width
      @h = Graphics.height
      @mw = @w - (MX * 2)
      @mh = @h - (MY * 2)

      @back = Sprite.new(@viewport)
      @back.bitmap = Bitmap.new(@w, @h)
      draw_shell(@back.bitmap)

      @page = Sprite.new(@viewport)
      @page.bitmap = Bitmap.new(@w, @h)
      pbSetSmallFont(@page.bitmap)

      @index = [battle.instance_variable_get(:@pf_info_page).to_i, @pages.length - 1].min
      @scroll = 0
      draw
    end

    def dispose
      @battle.instance_variable_set(:@pf_info_page, @index)
      [@back, @page].each do |s|
        next if !s || s.disposed?
        s.bitmap.dispose if s.bitmap && !s.bitmap.disposed?
        s.dispose
      end
      @viewport.dispose if @viewport && !@viewport.disposed?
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
    # Translucent Glass Primitives (pixel-crisp 2px chamfered corners, 512x384)
    #---------------------------------------------------------------------------
    def fill_round(bmp, x, y, w, h, color)
      return if w <= 0 || h <= 0
      if w < 6 || h < 6
        bmp.fill_rect(x, y, w, h, color)
        return
      end
      bmp.fill_rect(x + 2, y,         w - 4, 1,     color)
      bmp.fill_rect(x + 1, y + 1,     w - 2, 1,     color)
      bmp.fill_rect(x,     y + 2,     w,     h - 4, color)
      bmp.fill_rect(x + 1, y + h - 2, w - 2, 1,     color)
      bmp.fill_rect(x + 2, y + h - 1, w - 4, 1,     color)
    end

    def stroke_round(bmp, x, y, w, h, color)
      return if w < 6 || h < 6
      bmp.fill_rect(x + 2,     y,         w - 4, 1,     color)
      bmp.fill_rect(x + 2,     y + h - 1, w - 4, 1,     color)
      bmp.fill_rect(x,         y + 2,     1,     h - 4, color)
      bmp.fill_rect(x + w - 1, y + 2,     1,     h - 4, color)
      bmp.fill_rect(x + 1,     y + 1,     1,     1,     color)
      bmp.fill_rect(x + w - 2, y + 1,     1,     1,     color)
      bmp.fill_rect(x + 1,     y + h - 2, 1,     1,     color)
      bmp.fill_rect(x + w - 2, y + h - 2, 1,     1,     color)
    end

    def draw_glass_card(bmp, x, y, w, h, accent = nil, fill = CARD_BG)
      fill_round(bmp, x, y, w, h, fill)
      stroke_round(bmp, x, y, w, h, CARD_RIM)
      bmp.fill_rect(x + 3, y + 1, w - 6, 1, Color.new(220, 232, 255, 36))
      if accent
        bmp.fill_rect(x + 2, y, w - 4, 2, Color.new(accent.red, accent.green, accent.blue, 220))
      end
    end

    def draw_pill(bmp, x, y, w, h, bg, rim = nil)
      fill_round(bmp, x, y, w, h, bg)
      stroke_round(bmp, x, y, w, h, rim) if rim
    end

    def draw_shell(bmp)
      bmp.clear
      # Translucent dimmed scrim over the live battlefield
      bmp.fill_rect(0, 0, @w, @h, SCRIM)
      # Floating rounded obsidian-glass modal container
      fill_round(bmp, MX - 1, MY - 1, @mw + 2, @mh + 2, SHELL_OUT)
      fill_round(bmp, MX, MY, @mw, @mh, SHELL_BG)
      # Header glass sheen band
      bmp.fill_rect(MX + 2, MY + 1, @mw - 4, HDR_H - 1, SHELL_TOP)
      bmp.fill_rect(MX + 2, MY + 1, @mw - 4, 1, SHELL_HI)
      bmp.fill_rect(MX + 1, MY + HDR_H, @mw - 2, 1, Color.new(124, 146, 198, 120))
      # Footer control strip
      fy = MY + @mh - FTR_H
      bmp.fill_rect(MX + 2, fy, @mw - 4, FTR_H - 1, Color.new(9, 13, 24, 224))
      bmp.fill_rect(MX + 1, fy, @mw - 2, 1, DIVIDER)
      stroke_round(bmp, MX, MY, @mw, @mh, SHELL_RIM)
    end

    #---------------------------------------------------------------------------
    # Typography & Layout Helpers
    #---------------------------------------------------------------------------
    def with_font_size(size)
      bmp = @page.bitmap
      old = (bmp.respond_to?(:font) && bmp.font) ? bmp.font.size : FONT_BODY
      bmp.font.size = size if bmp.respond_to?(:font) && bmp.font
      yield
    ensure
      bmp.font.size = old if bmp && bmp.respond_to?(:font) && bmp.font && old
    end

    def fit_text(str, max_w)
      s = str.to_s
      return s if @page.bitmap.text_size(s).width <= max_w
      trimmed = s.dup
      while trimmed.length > 2 && @page.bitmap.text_size(trimmed + "..").width > max_w
        trimmed.chop!
      end
      return trimmed + ".."
    end

    def page_accent(page)
      case page[:kind]
      when :field   then FIELD_ACC
      when :battler then page[:mine] ? MINE : THEIRS
      else ACCENT
      end
    end

    def page_tag(page)
      case page[:kind]
      when :battle  then _INTL("BATTLE")
      when :field   then _INTL("FIELD")
      when :battler then page[:mine] ? _INTL("ALLY") : _INTL("FOE")
      else ""
      end
    end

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

    # [name, value] rows from y down inside a card; highlights status / last turn cleanly
    def rows(list, x, width, y, bottom, zebra = true)
      bmp = @page.bitmap
      list.each_with_index do |(name, value), i|
        if y + LINE > bottom
          text(_INTL("+{1} more", list.length - i), x + 4, y - LINE + 2, DIM) if i > 0
          return
        end
        bmp.fill_rect(x - 4, y + 1, width + 8, LINE - 2, Color.new(255, 255, 255, 10)) if zebra && (i % 2 == 1)
        if name == _INTL("Status") && value && STATUS_COLORS[value]
          fg, bg = STATUS_COLORS[value]
          text(name, x, y, DIM)
          with_font_size(FONT_PILL) do
            pw = [bmp.text_size(value).width + 16, 56].max
            draw_pill(bmp, x + width - pw, y + 1, pw, 20, bg, Color.new(fg.red, fg.green, fg.blue, 175))
            text(value, x + width - (pw / 2), y + 3, fg, 2)
          end
        else
          if value && !value.empty?
            vcol = (value == _INTL("last turn")) ? AMBER : DIM
            vw = bmp.text_size(value).width + 8
            text(fit_text(name, [width - vw, 60].max), x, y, WHITE)
            text(value, x + width, y, vcol, 1)
          else
            text(fit_text(name, width), x, y, WHITE)
          end
        end
        y += LINE
      end
    end

    def heading(str, x, y, width, color)
      bmp = @page.bitmap
      bmp.fill_rect(x, y + 4, 3, 12, color)
      text(str, x + 8, y, color)
      bmp.fill_rect(x, y + 20, width, 1, Color.new(color.red, color.green, color.blue, 105))
    end

    def draw_header(page)
      bmp = @page.bitmap
      acc = page_accent(page)
      # Glowing left accent bar + compact category pill (size 18 inside 20px pill)
      bmp.fill_rect(MX + 8, MY + 10, 4, 22, acc)
      tag = page_tag(page)
      tw = 50
      with_font_size(FONT_PILL) do
        tw = [bmp.text_size(tag).width + 16, 50].max
        draw_pill(bmp, MX + 18, MY + 11, tw, 20, Color.new(acc.red / 4, acc.green / 4, acc.blue / 4, 215),
                  Color.new(acc.red, acc.green, acc.blue, 185))
        text(tag, MX + 18 + (tw / 2), MY + 13, acc, 2)
      end
      text(page[:title], MX + 26 + tw, MY + 11, WHITE)

      # Right side: compact page indicator dots + "1 / N" pill
      cx = MX + @mw - 60
      with_font_size(FONT_PILL) do
        count_str = _INTL("{1} / {2}", @index + 1, @pages.length)
        cw = [bmp.text_size(count_str).width + 16, 46].max
        cx = MX + @mw - 10 - cw
        draw_pill(bmp, cx, MY + 11, cw, 20, PILL_BG, CARD_RIM)
        text(count_str, cx + (cw / 2), MY + 13, WHITE, 2)
      end

      # Compact page indicator pips to the left of the counter
      pip_w = 10
      pip_gap = 4
      total_pw = (@pages.length * pip_w) + ((@pages.length - 1) * pip_gap)
      px0 = cx - 10 - total_pw
      if px0 > MX + 230
        @pages.each_with_index do |pg, idx|
          pa = page_accent(pg)
          px = px0 + idx * (pip_w + pip_gap)
          if idx == @index
            bmp.fill_rect(px, MY + 18, pip_w, 6, pa)
            bmp.fill_rect(px + 1, MY + 19, pip_w - 2, 2, WHITE)
          else
            bmp.fill_rect(px, MY + 20, pip_w, 3, Color.new(pa.red, pa.green, pa.blue, 95))
          end
        end
      end
    end

    def draw_footer
      bmp = @page.bitmap
      fy = MY + @mh - FTR_H + 5
      items = [
        [_INTL("L / R"), _INTL("Pages")],
        (@scroll_max > 0 ? [_INTL("U / D"), _INTL("Scroll")] : nil),
        [_INTL("Q / X"), _INTL("Close")]
      ].compact
      with_font_size(FONT_PILL) do
        entries = items.map do |key_str, lbl|
          kw = bmp.text_size(key_str).width + 14
          lw = bmp.text_size(lbl).width
          [key_str, lbl, kw, lw]
        end
        gap = 20
        total_w = entries.sum { |e| e[2] + 7 + e[3] } + (gap * (entries.length - 1))
        x = (@w - total_w) / 2
        entries.each do |key_str, lbl, kw, lw|
          draw_pill(bmp, x, fy, kw, 20, Color.new(28, 38, 62, 235), Color.new(150, 174, 224, 150))
          text(key_str, x + (kw / 2), fy + 2, GOLD, 2)
          text(lbl, x + kw + 7, fy + 2, DIM)
          x += kw + 7 + lw + gap
        end
      end
    end

    def draw
      @page.bitmap.clear
      @scroll_max = 0
      page = @pages[@index]
      draw_header(page)
      case page[:kind]
      when :battle  then draw_battle(page)
      when :field   then draw_field(page)
      when :battler then draw_battler(page)
      end
      draw_footer
    end

    #---------------------------------------------------------------------------
    # Page 1: Battle Overview (Turn, Weather/Terrain/Room, Your Side vs Their Side)
    #---------------------------------------------------------------------------
    def draw_battle(page)
      bmp = @page.bitmap
      ix = MX + 12
      iw = @mw - 24
      top_h = 104
      draw_glass_card(bmp, ix, TOP, iw, top_h, ACCENT)

      # Header + Turn pill badge
      heading(_INTL("Battlefield Conditions"), ix + 10, TOP + 8, iw - 20, ACCENT)
      with_font_size(FONT_PILL) do
        turn_str = _INTL("TURN {1}", page[:turn])
        tw = bmp.text_size(turn_str).width + 16
        draw_pill(bmp, ix + iw - 10 - tw, TOP + 5, tw, 20, Color.new(44, 34, 84, 235), Color.new(172, 152, 248, 175))
        text(turn_str, ix + iw - 10 - (tw / 2), TOP + 7, GOLD, 2)
      end

      list = page[:lines]
      col_w = (iw - 36) / 2
      if list.empty?
        text(_INTL("Clear skies — no active weather, terrain, or room effects."), ix + 12, TOP + 40, MUTED)
      else
        list.first(6).each_with_index do |(name, value), i|
          cx = ix + 12 + (i % 2) * (col_w + 14)
          cy = TOP + 33 + (i / 2) * LINE
          bmp.fill_rect(cx - 4, cy + 1, col_w + 6, LINE - 2, Color.new(255, 255, 255, 11)) if ((i / 2) % 2 == 1)
          vw = (value && !value.empty?) ? bmp.text_size(value).width + 8 : 0
          text(fit_text(name, [col_w - vw, 64].max), cx, cy, WHITE)
          if value && !value.empty?
            vcol = (value == _INTL("last turn")) ? AMBER : GOLD
            text(value, cx + col_w, cy, vcol, 1)
          end
        end
      end

      # Split Side Cards
      sy = TOP + top_h + 10
      sh = (MY + @mh - FTR_H - 8) - sy
      half_w = (iw - 10) / 2
      [
        [_INTL("Your side"),  page[:mine],   ix,               MINE],
        [_INTL("Their side"), page[:theirs], ix + half_w + 10, THEIRS]
      ].each do |title, l, sx, c|
        draw_glass_card(bmp, sx, sy, half_w, sh, c)
        heading(title, sx + 10, sy + 8, half_w - 20, c)
        if l.empty?
          text(_INTL("Nothing set up."), sx + 12, sy + 38, MUTED)
        else
          rows(l, sx + 12, half_w - 24, sy + 34, sy + sh - 6)
        end
      end
    end

    #---------------------------------------------------------------------------
    # Page 2: Active Field Effects (Scrollable Glass Dossier + Live Scrollbar)
    #---------------------------------------------------------------------------
    def draw_field(page)
      bmp = @page.bitmap
      ix = MX + 12
      iw = @mw - 24
      ch = (MY + @mh - FTR_H - 8) - TOP
      draw_glass_card(bmp, ix, TOP, iw, ch, FIELD_ACC)

      text_w = iw - 36
      wrapped = []
      page[:lines].each_with_index do |raw, li|
        is_bullet = raw.start_with?("- ")
        clean = is_bullet ? raw[2..] : raw
        chunks = wrap(clean, is_bullet ? text_w - 14 : text_w)
        chunks.each_with_index do |chunk, ci|
          wrapped << [chunk, is_bullet, ci == 0, li == 0 && !is_bullet]
        end
      end

      fit = (ch - 18) / LINE
      @scroll_max = [wrapped.length - fit, 0].max
      slice = wrapped[@scroll, fit] || []
      slice.each_with_index do |(line_txt, is_bullet, first_line, is_lead), i|
        ly = TOP + 10 + i * LINE
        if is_bullet
          if first_line
            bmp.fill_rect(ix + 14, ly + 7, 5, 5, FIELD_ACC)
            bmp.fill_rect(ix + 15, ly + 8, 3, 3, GOLD)
          end
          text(line_txt, ix + 26, ly, WHITE)
        else
          text(line_txt, ix + 14, ly, is_lead ? GOLD : DIM)
        end
      end

      # Crisp vertical scrollbar when content overflows
      if @scroll_max > 0
        sb_x = ix + iw - 12
        sb_y = TOP + 10
        sb_h = ch - 20
        bmp.fill_rect(sb_x, sb_y, 5, sb_h, Color.new(12, 16, 30, 210))
        thumb_h = [(sb_h * fit / wrapped.length.to_f).round, 24].max
        thumb_y = sb_y + ((sb_h - thumb_h) * (@scroll.to_f / @scroll_max)).round
        bmp.fill_rect(sb_x + 1, thumb_y, 3, thumb_h, FIELD_ACC)
      end
    end

    #---------------------------------------------------------------------------
    # Page 3+: Battler Inspection (Segmented Stage Bars, Type Badges, Move Chips)
    #---------------------------------------------------------------------------
    def draw_battler(page)
      bmp = @page.bitmap
      color = page[:mine] ? MINE : THEIRS
      ix = MX + 12
      iw = @mw - 24
      ch = (MY + @mh - FTR_H - 8) - TOP
      left_w = 224
      right_x = ix + left_w + 10
      right_w = iw - left_w - 10

      # Left card: Stat Stage Meters + Type Badges
      draw_glass_card(bmp, ix, TOP, left_w, ch, color)
      heading(_INTL("Stat Changes"), ix + 10, TOP + 8, left_w - 20, color)

      page[:stages].each_with_index do |(name, n), i|
        y = TOP + 34 + i * LINE
        bmp.fill_rect(ix + 6, y + 1, left_w - 12, LINE - 2, Color.new(255, 255, 255, 9)) if (i % 2 == 1)
        text(name, ix + 10, y, n == 0 ? DIM : WHITE)
        6.times do |k|
          px = ix + 102 + k * 13
          py = y + 5
          on = k < n.abs
          bmp.fill_rect(px - 1, py - 1, 11, 11, SLOT_RING)
          if on
            fill_c = (n > 0) ? UP : DOWN
            edge_c = (n > 0) ? UP_EDGE : DOWN_EDGE
            bmp.fill_rect(px, py, 9, 9, edge_c)
            bmp.fill_rect(px + 1, py + 1, 7, 7, fill_c)
            bmp.fill_rect(px + 1, py + 1, 7, 2, Color.new(255, 255, 255, 115))
          else
            bmp.fill_rect(px, py, 9, 9, SLOT_OFF)
          end
        end
        if n != 0
          text((n > 0) ? "+#{n}" : n.to_s, ix + left_w - 8, y, (n > 0) ? UP : DOWN, 1)
        end
      end

      # Type dock at bottom of left card (stride 66 fits up to 3 types cleanly inside left_w = 224)
      if page[:types] && !page[:types].empty?
        ty = TOP + ch - 40
        bmp.fill_rect(ix + 10, ty - 7, left_w - 20, 1, DIVIDER)
        draw_types(page[:types], ix + 10, ty)
      end

      # Right card: Ability, Item, Moves Seen (width-clamped chip grid), Status & Conditions
      draw_glass_card(bmp, right_x, TOP, right_w, ch, color)
      heading(page[:mine] ? _INTL("Your Pokémon") : _INTL("Opposing Pokémon"), right_x + 10, TOP + 8, right_w - 20, color)

      rx = right_x + 10
      rw = right_w - 20
      y = TOP + 34

      # Ability & Item rows
      info_list = [[_INTL("Ability"), page[:ability]]]
      info_list << [_INTL("Item"), page[:item]] if page[:item]
      info_list.each_with_index do |(k_lbl, v_lbl), idx|
        bmp.fill_rect(rx - 4, y + 1, rw + 8, LINE - 2, Color.new(255, 255, 255, 10)) if (idx % 2 == 1)
        text(k_lbl, rx, y, DIM)
        v_unknown = (v_lbl == _INTL("Not seen yet") || v_lbl == _INTL("None"))
        kw = bmp.text_size(k_lbl).width + 10
        text(fit_text(v_lbl, [rw - kw, 70].max), rx + rw, y, v_unknown ? MUTED : WHITE, 1)
        y += LINE
      end

      # Moves seen (2-column rounded move chips with compact size 16 + width clamp)
      if page[:moves]
        y += 6
        bmp.fill_rect(rx, y - 3, rw, 1, DIVIDER)
        text(_INTL("Moves seen"), rx, y, DIM)
        if page[:moves].empty?
          text(_INTL("None yet"), rx + rw, y, MUTED, 1)
          y += LINE + 4
        else
          y += LINE
          chip_w = (rw - 6) / 2
          with_font_size(FONT_CHIP) do
            page[:moves].each_with_index do |m, i|
              cx = rx + (i % 2) * (chip_w + 6)
              cy = y + (i / 2) * 24
              draw_pill(bmp, cx, cy, chip_w, 21, CARD_BG2, CARD_RIM)
              text(fit_text(m, chip_w - 10), cx + 6, cy + 4, WHITE)
            end
          end
          y += ((page[:moves].length + 1) / 2) * 24 + 4
        end
      else
        y += 6
      end

      # Status & Volatile Effects
      if !page[:lines].empty?
        bmp.fill_rect(rx, y - 2, rw, 1, DIVIDER)
        y += 4
        rows(page[:lines], rx, rw, y, TOP + ch - 6)
      elsif !page[:moves]
        bmp.fill_rect(rx, y - 2, rw, 1, DIVIDER)
        text(_INTL("No active status or volatile effects."), rx, y + 6, MUTED)
      end
    end

    def draw_types(types, x, y)
      file = pbResolveBitmap("Graphics/UI/types")
      return if !file
      sheet = Bitmap.new(file)
      types.uniq.each_with_index do |t, i|
        n = GameData::Type.get(t).icon_position
        @page.bitmap.blt(x + i * 66, y, sheet, Rect.new(0, n * 28, 64, 28))
      end
      sheet.dispose
    end
  end

  class Battle::Scene
    PF_HUD_FIELDS = [:PRISM_ARENA, :CHESS_BOARD, :ECLIPSE_FINALIS].freeze

    # Sleek translucent rounded keycap pill "[Q] INFO" in the top-right corner while menus are open.
    def pf_info_tag(on)
      tag = @sprites["pf_info_tag"]
      if !tag || tag.disposed?
        return if !on
        w = 88
        h = 26
        tag = @sprites["pf_info_tag"] = Sprite.new(@msgview)
        tag.bitmap = Bitmap.new(w, h)
        bmp = tag.bitmap
        pbSetSmallFont(bmp)
        bmp.font.size = 18 if bmp.respond_to?(:font) && bmp.font
        # Outer dark shadow + rounded translucent obsidian-glass pill
        bmp.fill_rect(2, 0, w - 4, h, Color.new(6, 8, 16, 215))
        bmp.fill_rect(0, 2, w, h - 4, Color.new(6, 8, 16, 215))
        bmp.fill_rect(1, 1, w - 2, h - 2, Color.new(15, 21, 36, 208))
        # Frosted glass border + top sheen
        bmp.fill_rect(2, 0, w - 4, 1, Color.new(138, 164, 216, 155))
        bmp.fill_rect(2, h - 1, w - 4, 1, Color.new(96, 118, 168, 130))
        bmp.fill_rect(0, 2, 1, h - 4, Color.new(118, 142, 194, 140))
        bmp.fill_rect(w - 1, 2, 1, h - 4, Color.new(118, 142, 194, 140))
        bmp.fill_rect(3, 1, w - 6, 1, Color.new(220, 236, 255, 65))
        # Mini illuminated [Q] keycap on the left (20x20 so Q descender + shadow stay inside cleanly)
        bmp.fill_rect(4, 3, 20, 20, Color.new(34, 46, 76, 240))
        bmp.fill_rect(4, 3, 20, 1, Color.new(246, 212, 122, 205))
        bmp.fill_rect(4, 22, 20, 1, Color.new(124, 102, 56, 205))
        bmp.fill_rect(4, 3, 1, 20, Color.new(196, 166, 94, 185))
        bmp.fill_rect(23, 3, 1, 20, Color.new(196, 166, 94, 185))
        pbDrawTextPositions(bmp, [
          ["Q",           14, 5, :center, Color.new(252, 224, 136), Color.new(12, 14, 24)],
          [_INTL("INFO"), 56, 5, :center, Color.new(238, 244, 255), Color.new(12, 14, 24)]
        ])
        tag.x = Graphics.width - w - 6   # top-right corner; foes' boxes are top-left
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
