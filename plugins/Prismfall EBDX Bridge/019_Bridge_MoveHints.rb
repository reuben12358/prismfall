#===============================================================================
# Prismfall EBDX Bridge - 019 move hints on the Fight menu's buttons (Claude, 2026-12-22)
#
# Draws what Prismfall::MoveHints (Field Effects 016) says onto each move button, both halves (chosen and not):
#   name row, left     the field: a green +, a red -, or a brown X (the move fails here)
#   name row, right    effectiveness per opposing Pokemon, left to right as they stand: x4, x2, /2, /4, x0
#   (the name row is what an unchosen button shows, so every button carries its marks)
#   type icon          the type the field turns the move into
# EBDX's own one-line indicator (SHOWTYPEADVANTAGE) stays off: it reads the old engine's scale (8 = neutral) and
# shows nothing in doubles.
#===============================================================================
if defined?(FightWindowEBDX)
  class FightWindowEBDX
    PF_HINT_TEXT = { :x4 => "x4", :x2 => "x2", :q2 => "/2", :q4 => "/4", :x0 => "x0" }.freeze
    PF_HINT_COLOR = {
      :x4 => [Color.new(96, 240, 104), Color.new(16, 72, 24)],
      :x2 => [Color.new(136, 232, 128), Color.new(24, 80, 32)],
      :q2 => [Color.new(248, 152, 120), Color.new(104, 32, 24)],
      :q4 => [Color.new(248, 104, 88), Color.new(96, 16, 16)],
      :x0 => [Color.new(200, 200, 200), Color.new(56, 56, 56)]
    }.freeze
    PF_FIELD_MARK = {
      :boosted  => ["+", Color.new(104, 232, 96), Color.new(16, 72, 16)],
      :weakened => ["-", Color.new(248, 96, 88), Color.new(96, 16, 16)],
      :fails    => ["X", Color.new(200, 144, 72), Color.new(72, 40, 16)]
    }.freeze

    def pf_hint_foes
      return nil if !@battle || !@battler
      foes = Prismfall::MoveHints.foes(@battle, @battler)
      sprites = (@scene.instance_variable_get(:@sprites) rescue nil)
      return foes if !sprites
      return foes.sort_by { |b| (s = sprites["pokemon_#{b.index}"]) && !s.disposed? ? s.x : b.index }
    rescue StandardError
      return nil
    end

    def pf_hint_for(i)
      move = @moves && @moves[i]
      return nil if !move || !move.id || !defined?(Prismfall::MoveHints)
      @pf_hint_cache ||= {}
      return @pf_hint_cache[i] if @pf_hint_cache.key?(i)
      @pf_hint_cache[i] = Prismfall::MoveHints.for_move(@battle, @battler, move, pf_hint_foes)
    end

    alias pf_hints_generateButtons generateButtons unless method_defined?(:pf_hints_generateButtons)
    def generateButtons
      @pf_hint_cache = {}
      pf_hints_generateButtons
    end

    alias pf_hints_refreshButtons refreshButtons unless method_defined?(:pf_hints_refreshButtons)
    def refreshButtons
      @pf_hint_cache = {}
      pf_hints_refreshButtons
    end

    # The field's type change shows on the type icon.
    alias pf_hints_GetProperType GetProperType unless method_defined?(:pf_hints_GetProperType)
    def GetProperType(battler, movedata)
      ret = pf_hints_GetProperType(battler, movedata)
      return ret if !movedata || !@moves || battler != @battler || @megaPreview
      i = @moves.index { |m| m && m.id == movedata.id }
      hint = i ? pf_hint_for(i) : nil
      return (hint && hint[:type]) ? GameData::Type.get(hint[:type]) : ret
    rescue StandardError
      return ret
    end

    # A + , - or X drawn as blocks (the battle fonts are bitmap fonts and stay small), centred on (cx, cy).
    def pf_draw_field_mark(bitmap, kind, cx, cy)
      base, shadow = PF_FIELD_MARK[kind][1], PF_FIELD_MARK[kind][2]
      rects = case kind
              when :boosted  then [[cx - 7, cy - 2, 14, 4], [cx - 2, cy - 7, 4, 14]]
              when :weakened then [[cx - 7, cy - 2, 14, 4]]
              else (-6..5).step(1).map { |d| [[cx + d - 1, cy + d - 1, 3, 3], [cx - d - 2, cy + d - 1, 3, 3]] }.flatten(1)
              end
      rects.each { |x, y, w, h| bitmap.fill_rect(x - 1, y - 1, w + 2, h + 2, shadow) }
      rects.each { |x, y, w, h| bitmap.fill_rect(x, y, w, h, base) }
    end

    alias pf_hints_renderButton renderButton unless method_defined?(:pf_hints_renderButton)
    def renderButton(i)
      pf_hints_renderButton(i)
      hint = pf_hint_for(i)
      return if !hint
      bitmap = @button["#{i}"].bitmap
      pbSetSmallFont(bitmap)
      # both halves (chosen and not); the name row is the part an unchosen button shows
      [0, 198].each do |ox|
        pf_draw_field_mark(bitmap, hint[:field], ox + 14, 24) if PF_FIELD_MARK[hint[:field]]
        marks = hint[:marks].map { |m| PF_HINT_TEXT[m] ? m : nil }
        next if marks.compact.empty?
        slot = 20
        x0 = ox + 190 - (marks.length * slot)
        marks.each_with_index do |m, k|
          next if !m
          base, shadow = PF_HINT_COLOR[m]
          pbDrawOutlineText(bitmap, x0 + (k * slot), 13, slot, 32, PF_HINT_TEXT[m], base, shadow, 1)
        end
      end
    rescue StandardError
      nil
    end
  end
end
