#===============================================================================
# Prismfall Trials - 009 Quest log (pause menu "Quests")
#-------------------------------------------------------------------------------
# Code-drawn like the Ledger (no art needed). Tabs: Main / Side / Done / Rumours.
# Main (the tab the screen opens on) is the official story log: the act and
# chapter, the CURRENT objective, this chapter's finished objectives and the
# earlier chapters. It is derived from the story variables (014_MainQuest.rb),
# so it never depends on a scene having written the log.
# Side lists Trial quests (with Trial, rank stars and the current step) and
# the map builder's side errands (pfm_quest in Prismfall Maps' 006_MapStory.rb,
# stored in $PokemonGlobal.pf_quests). The scene-written main-story quest
# ("Eighteen Roads") is folded into Main and is not listed again.
# Event usage: Script: Prismfall::Trials.show_log
#===============================================================================
module Prismfall
  module Trials
    # Scene-written quests that are not the main story (that one lives on the Main tab).
    def self.log_story_quests
      all = ($PokemonGlobal && $PokemonGlobal.respond_to?(:pf_quests)) ? $PokemonGlobal.pf_quests : {}
      return all if !defined?(Prismfall::MainQuest)
      return all.reject { |k, v| Prismfall::MainQuest.main_story_quest?(k, v) }
    end

    # [title, detail, tag] rows for a list (0 side quests in progress, 1 done, 2 rumours).
    def self.log_rows(tab)
      rows = []
      story = log_story_quests
      case tab
      when 0
        active_ids.each do |id|
          q = get(id)
          rows.push([_INTL(q[:title]), step_text(id, step(id)) || _INTL(q[:summary].to_s),
                     "#{trial_name(q[:trial])} #{'*' * (q[:rank] || 1)}"])
        end
        story.each { |_k, v| rows.push([_INTL(v[:title].to_s), _INTL(v[:text].to_s), _INTL("Errand")]) if !v[:done] }
      when 1
        done_ids.each do |id|
          q = get(id)
          o = outcome(id)
          rows.push([_INTL(q[:title]), _INTL(q[:summary].to_s) + ((o) ? _INTL(" (Outcome: {1})", o.to_s.tr("_", " ")) : ""),
                     trial_name(q[:trial])])
        end
        failed_ids.each { |id| rows.push([_INTL(get(id)[:title]), _INTL("Failed."), trial_name(get(id)[:trial])]) }
        story.each { |_k, v| rows.push([_INTL(v[:title].to_s), _INTL(v[:text].to_s), _INTL("Errand")]) if v[:done] }
      else
        BadgeTiers.rumours.reverse.each do |m, b|
          rows.push([BadgeTiers.map_name(m), BadgeTiers.rumour_text(m, b), _INTL("Badge {1}", b)])
        end
        TRIALS.each_key do |t|
          next if points(t) <= 0
          rows.push([trial_name(t), _INTL("Rank: {1} ({2} points).", rank_name(t), points(t)), _INTL("Trial")])
        end
      end
      return rows
    end

    # The Main tab always has the current objective, so the log is never empty once the story module is loaded.
    def self.log_any?
      return true if defined?(Prismfall::MainQuest)
      return !store[:quests].empty? || !store[:rumours].empty? ||
             ($PokemonGlobal && $PokemonGlobal.respond_to?(:pf_quests) && !$PokemonGlobal.pf_quests.empty?)
    end

    def self.show_log
      pbFadeOutIn { PrismfallQuestLogScene.new.main }
    end
  end
end

class PrismfallQuestLogScene
  ROWS     = 7
  ROW_H    = 30
  LIST_TOP = 62
  BG       = Color.new(14, 20, 22)
  PANEL    = Color.new(30, 44, 46)
  SELECT   = Color.new(52, 92, 84)
  GOLD     = Color.new(226, 204, 132)
  TEXT     = Color.new(232, 236, 230)
  DIM      = Color.new(120, 140, 136)
  GREYED   = Color.new(156, 172, 166)
  SHADOW   = Color.new(0, 0, 0)
  TABS     = ["Main", "Side", "Done", "Rumours"].freeze
  MAIN_TAB = 0
  # Main tab layout
  HEAD_TOP   = 62
  HEAD_H     = 26
  OBJ_TOP    = 92
  OBJ_H      = 92
  MAIN_TOP   = 190
  MAIN_ROWS  = 6
  MAIN_ROW_H = 28

  attr_reader :tab

  def initialize
    @tab = MAIN_TAB
    @index = [0, 0, 0, 0]
    @top = [0, 0, 0, 0]
  end

  # Rows of the list a tab shows. Main: [kind, text, tag] (kind :done / :chapter); the others: [title, detail, tag].
  def rows_for(tab)
    return Prismfall::Trials.log_rows(tab - 1) if tab != MAIN_TAB
    mq = Prismfall::MainQuest
    return mq.completed.map { |t| [:done, _INTL(t), ""] } + mq.earlier.map { |label, act| [:chapter, label, act] }
  end

  def tab=(value)
    @tab = value % TABS.length
    refresh
  end

  # A two-pixel tick, drawn (the fonts have no check mark).
  def draw_tick(bmp, x, y, color)
    [[0, 4], [2, 6], [4, 4], [6, 2], [8, 0]].each { |dx, dy| bmp.fill_rect(x + dx, y + dy, 2, 3, color) }
  end

  def refresh_main(bmp, w)
    mq = Prismfall::MainQuest
    cur = mq.current
    bmp.fill_rect(16, HEAD_TOP, w - 32, HEAD_H, PANEL)
    bmp.fill_rect(16, OBJ_TOP, w - 32, OBJ_H, SELECT)
    bmp.fill_rect(16, OBJ_TOP, 4, OBJ_H, GOLD)
    pbDrawTextPositions(bmp, [[cur[:heading], 28, HEAD_TOP + 5, :left, GOLD, SHADOW]])
    pbSetSystemFont(bmp)
    pbDrawTextPositions(bmp, [[_INTL(cur[:title]), 30, OBJ_TOP + 8, :left, TEXT, SHADOW]])
    pbSetSmallFont(bmp)
    drawFormattedTextEx(bmp, 30, OBJ_TOP + 38, mq::TEXT_W, _INTL(cur[:text]), TEXT, SHADOW, 24)
    bmp.fill_rect(16, MAIN_TOP, w - 32, MAIN_ROWS * MAIN_ROW_H, PANEL)
    rows = rows_for(MAIN_TAB)
    top = @top[MAIN_TAB] = [[@top[MAIN_TAB], rows.length - MAIN_ROWS].min, 0].max
    texts = []
    rows[top, MAIN_ROWS].to_a.each_with_index do |r, i|
      y = MAIN_TOP + (i * MAIN_ROW_H)
      chapter = (r[0] == :chapter)
      # a hairline between this chapter's objectives and the chapters before it
      bmp.fill_rect(24, y, w - 48, 1, DIM) if chapter && (top + i) > 0 && rows[top + i - 1][0] != :chapter
      draw_tick(bmp, 28, y + 9, (chapter) ? DIM : GOLD)
      texts.push([r[1], 48, y + 5, :left, (chapter) ? DIM : GREYED, SHADOW])
      texts.push([r[2].to_s, w - 28, y + 5, :right, DIM, SHADOW]) if !r[2].to_s.empty?
    end
    texts.push([_INTL("Nothing behind you yet."), w / 2, MAIN_TOP + 5, :center, DIM, SHADOW]) if rows.empty?
    pbDrawTextPositions(bmp, texts)
    # scroll marks under the list, only when it is longer than the panel
    return if rows.length <= MAIN_ROWS
    y = MAIN_TOP + (MAIN_ROWS * MAIN_ROW_H) + 8
    draw_arrow(bmp, (w / 2) - 12, y, true, (top > 0) ? GOLD : PANEL)
    draw_arrow(bmp, (w / 2) + 12, y, false, (top + MAIN_ROWS < rows.length) ? GOLD : PANEL)
  end

  def draw_arrow(bmp, cx, y, up, color)
    4.times do |k|
      row = (up) ? k : 3 - k
      bmp.fill_rect(cx - 1 - (k * 2), y + (row * 2), 2 + (k * 4), 2, color)
    end
  end

  def refresh
    bmp = @overlay.bitmap
    bmp.clear
    w = Graphics.width
    pbSetSystemFont(bmp)
    pbDrawTextPositions(bmp, [[_INTL("QUESTS"), w / 2, 4, :center, GOLD, SHADOW]])
    pbSetSmallFont(bmp)
    tab_w = (w - 32 - (8 * (TABS.length - 1))) / TABS.length
    TABS.each_with_index do |t, i|
      x = 16 + (i * (tab_w + 8))
      bmp.fill_rect(x, 34, tab_w, 24, (i == @tab) ? SELECT : PANEL)
      pbDrawTextPositions(bmp, [[_INTL(t), x + (tab_w / 2), 36, :center, (i == @tab) ? TEXT : DIM, SHADOW]])
    end
    return refresh_main(bmp, w) if @tab == MAIN_TAB
    rows = rows_for(@tab)
    bmp.fill_rect(16, LIST_TOP, w - 32, ROWS * ROW_H, PANEL)
    texts = []
    top = @top[@tab]
    rows[top, ROWS].to_a.each_with_index do |r, i|
      idx = top + i
      y = LIST_TOP + (i * ROW_H)
      bmp.fill_rect(16, y, w - 32, ROW_H, SELECT) if idx == @index[@tab]
      texts.push([r[0], 28, y + 6, :left, TEXT, SHADOW])
      texts.push([r[2].to_s, w - 28, y + 6, :right, DIM, SHADOW])
    end
    texts.push([_INTL("Nothing here yet."), w / 2, LIST_TOP + 6, :center, DIM, SHADOW]) if rows.empty?
    pbDrawTextPositions(bmp, texts)
    box_y = LIST_TOP + (ROWS * ROW_H) + 6
    bmp.fill_rect(16, box_y, w - 32, 72, PANEL)
    sel = rows[@index[@tab]]
    drawFormattedTextEx(bmp, 24, box_y + 4, w - 48, sel[1].to_s, TEXT, SHADOW, 26) if sel
  end

  def start
    @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
    @viewport.z = 99999
    @bg = ColoredPlane.new(BG, @viewport)
    @overlay = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
    refresh
  end

  def finish
    @overlay.dispose
    @bg.dispose
    @viewport.dispose
  end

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
        # Main: the list only scrolls (there is nothing to select)
        move = (Input.repeat?(Input::UP)) ? -1 : (Input.repeat?(Input::DOWN)) ? 1 : 0
        new_top = [[@top[@tab] + move, count - MAIN_ROWS].min, 0].max
        if move != 0 && new_top != @top[@tab]
          @top[@tab] = new_top
          pbPlayCursorSE
          refresh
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

MenuHandlers.add(:pause_menu, :prismfall_quests, {
  "name"      => _INTL("Quests"),
  "order"     => 44,
  "condition" => proc { next Prismfall::Trials::QUEST_LOG_IN_PAUSE_MENU && Prismfall::Trials.log_any? },
  "effect"    => proc { |menu|
    pbPlayDecisionSE
    pbFadeOutIn do
      PrismfallQuestLogScene.new.main
      menu.pbRefresh
    end
    next false
  }
})
