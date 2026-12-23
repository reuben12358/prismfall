#===============================================================================
# Prismfall Trials - 014 Main Quest (the official story objective; the Quests screen's "Main" tab)
#-------------------------------------------------------------------------------
# The current objective is DERIVED from the story variables every time it is shown, so it is right even when a scene
# forgot to write the quest log:
#   chapter   = V102 STORY_CHAPTER (0 Prologue, 1-21, 22 epilogue, 23 post-game)
#   step      = that chapter's step counter (design/FLAGS.md: V124 CH4_STEP ... V142 CH21_STEP, V143 PG_STEP);
#               Prologue to Chapter 3 have no counter, so their step is the number of milestones passed (S101-S110
#               and the second badge, MILESTONES below)
#   interlude = V119 INTERLUDE_ACTIVE (1-5): while it is on, the interlude's own line is the objective
# The lines are data: Prismfall::MainQuest::OBJECTIVES (015_MainQuest_Objectives.rb), one [title, text] per step.
# A step with no line of its own uses the nearest earlier one, so no value of a counter is ever without a pointer.
#
#   Prismfall::MainQuest.current      { :chapter, :step, :interlude, :heading, :title, :text }
#   Prismfall::MainQuest.completed    this chapter's finished objectives (titles), newest first
#   Prismfall::MainQuest.earlier      earlier chapters, newest first: [[label, act label], ...]
#   Prismfall::MainQuest.main_story_quest?(id, quest)   scene-written quests that ARE the main story ("Eighteen
#                                     Roads"): the Quests screen folds them into Main instead of listing them twice
# When the objective's text changes during play a small "Main Quest updated" banner slides in at the top left for
# about two seconds (code-drawn). It waits for the player to have control: never in a battle, a menu, a message box
# or a running event. pfm_quest / pfm_quest_done (Prismfall Maps 006) are untouched.
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_mainquest_seen     # the objective text the player was last shown (banner bookkeeping)
end

module Prismfall
  module MainQuest
    V_CHAPTER   = 102
    V_INTERLUDE = 119
    LAST_CHAPTER = 23
    # chapter => its step counter (design/FLAGS.md "Chapter step counters")
    STEP_VARS = { 4 => 124, 5 => 125, 6 => 126, 7 => 127, 8 => 129, 9 => 130, 10 => 131, 11 => 132, 12 => 133,
                  13 => 134, 14 => 135, 15 => 136, 16 => 137, 17 => 138, 18 => 139, 19 => 140, 20 => 141, 21 => 142,
                  23 => 143 }.freeze
    # Prologue to Chapter 3: milestones in story order (a Game Switch id, or [:badges, n]). step = passed milestones.
    MILESTONES = {
      0 => [101, 102],                 # PRO_FERRY_DONE, PRO_SCANNED_NULL
      1 => [103, 104, 105],            # CH1_STARTER_GOT, CH1_K1_DONE, CH1_ORCHARD_DONE
      2 => [109, 110, 108],            # J1, Gym 1 (Understudy), the Pageant   (names keep their old CH3_ prefix)
      3 => [106, [:badges, 2], 107]    # Thistle, Gym 2, the Glass Matriarch    (names keep their old CH2_ prefix)
    }.freeze
    ACT_OF = { 0..5 => "Act I", 6..9 => "Act II", 10..13 => "Act III", 14..17 => "Act IV", 18..21 => "Act V" }.freeze
    # Chapter titles (the opening cards, Cutscenes 020, are the source when that plugin is loaded).
    TITLES = {
      0 => "The Last Ferry", 1 => "Tidewatch", 2 => "Curtain Call", 3 => "The Weaver's Debt", 4 => "Both Ways",
      5 => "Ten Years of Light", 6 => "What the Sand Keeps", 7 => "The Quiet Ward", 8 => "The Light Stone",
      9 => "The Iron Conclave", 10 => "The Seat That Blooms", 11 => "The Thaw", 12 => "Dead Letters",
      13 => "Behind the Glass", 14 => "The Deep Seams", 15 => "The Hollow Cathedral", 16 => "Clear Air",
      17 => "The Drowned Crown", 18 => "Once Upon a Time", 19 => "The Last Gate",
      20 => "The Festival of Champions", 21 => "Sovereign", 22 => "Homecoming", 23 => "Fallmorn"
    }.freeze
    INTERLUDE_NUMERALS = ["", "I", "II", "III", "IV", "V"].freeze
    # Scene-written quests (pfm_quest) that are the main story: every chapter's "Eighteen Roads" line.
    MAIN_STORY_IDS   = /eighteen_roads/
    MAIN_STORY_TITLE = "Eighteen Roads"

    # What the Main tab draws with (pixels on the 512-wide screen). The self-test (tools/harness/mainquest) holds
    # every line to these, so a new objective that would overflow fails there and not on the player's screen.
    TITLE_W    = 448    # the current objective's title (system font)
    TEXT_W     = 448    # the current objective's text, wrapped (small font)
    TEXT_LINES = 2
    ROW_W      = 330    # a finished objective / an earlier chapter in the list (small font; the act tag sits right)

    BANNER_SECONDS = 2.0
    BANNER_FADE    = 0.25

    #---------------------------------------------------------------------------
    # Story state
    #---------------------------------------------------------------------------
    def self.var(id)
      return 0 if !$game_variables
      v = $game_variables[id]
      return (v.is_a?(Numeric)) ? v.to_i : 0
    end

    def self.switch?(id)
      return ($game_switches) ? !!$game_switches[id] : false
    end

    def self.badges
      return ($player && $player.respond_to?(:badge_count)) ? $player.badge_count.to_i : 0
    end

    def self.chapter
      c = var(V_CHAPTER)
      return 0 if c < 0
      return (c > LAST_CHAPTER) ? LAST_CHAPTER : c
    end

    def self.milestone?(m)
      return badges >= m[1] if m.is_a?(Array)
      return switch?(m)
    end

    # The chapter's step: its counter, or (Prologue to Chapter 3) how far down the milestone list the save is.
    def self.step(ch = chapter)
      return var(STEP_VARS[ch]) if STEP_VARS[ch]
      list = MILESTONES[ch]
      return 0 if !list
      last = -1
      list.each_with_index { |m, i| last = i if milestone?(m) }
      return last + 1
    end

    def self.interlude
      i = var(V_INTERLUDE)
      return (i.between?(1, 5) && INTERLUDES[i]) ? i : 0
    end

    #---------------------------------------------------------------------------
    # Lookups (pure: the self-test calls these with every chapter and step)
    #---------------------------------------------------------------------------
    # The key of the line a step uses: its own, else the nearest earlier one, else the chapter's first.
    def self.step_key(ch, st)
      table = OBJECTIVES[ch]
      return nil if !table || table.empty?
      best = nil
      table.each_key { |k| best = k if k <= st && (best.nil? || k > best) }
      return best || table.keys.min
    end

    # [title, text] for a chapter and step (never nil for chapters 0-23).
    def self.objective(ch, st)
      key = step_key(ch, st)
      return (key) ? OBJECTIVES[ch][key] : nil
    end

    def self.act_label(ch)
      ACT_OF.each { |range, name| return name if range.include?(ch) }
      return (ch == 22) ? "Epilogue" : "Post-game"
    end

    def self.chapter_title(ch)
      if ch.between?(0, 21) && defined?(Prismfall::ChapterCards::CHAPTERS)
        card = Prismfall::ChapterCards::CHAPTERS[format("CH%02d", ch).to_sym]
        return card[:title] if card && card[:title]
      end
      return TITLES[ch].to_s
    end

    # "Chapter 14 · The Deep Seams" / "Prologue · The Last Ferry"
    def self.chapter_label(ch)
      name = case ch
             when 0  then "Prologue"
             when 22 then "Epilogue"
             when 23 then "Post-game"
             else         "Chapter #{ch}"
             end
      return "#{name} · #{chapter_title(ch)}"
    end

    # "Act IV · Chapter 14 · The Deep Seams"
    def self.heading(ch, inter = 0)
      return "Interlude #{INTERLUDE_NUMERALS[inter]} · #{INTERLUDES[inter][0]}" if inter > 0 && INTERLUDES[inter]
      return chapter_label(ch) if ch > 21
      return "#{act_label(ch)} · #{chapter_label(ch)}"
    end

    #---------------------------------------------------------------------------
    # What the Main tab shows
    #---------------------------------------------------------------------------
    def self.current
      ch = chapter
      st = step(ch)
      inter = interlude
      if inter > 0
        title = INTERLUDES[inter][1]
        text  = INTERLUDES[inter][2]
      else
        title, text = objective(ch, st)
      end
      return { :chapter => ch, :step => st, :interlude => inter, :heading => heading(ch, inter),
               :title => title.to_s, :text => text.to_s }
    end

    # This chapter's finished objectives, newest first (every line before the one the save is on).
    def self.completed(ch = chapter, st = step(ch))
      table = OBJECTIVES[ch]
      key = step_key(ch, st)
      return [] if !table || !key
      keys = table.keys.select { |k| k < key }.sort.reverse
      return keys.map { |k| table[k][0] }
    end

    # Earlier chapters, newest first: [label, act label].
    def self.earlier(ch = chapter)
      return (0...ch).to_a.reverse.map { |c| [chapter_label(c), act_label(c)] }
    end

    def self.main_story_quest?(id, quest = nil)
      return true if id.to_s =~ MAIN_STORY_IDS
      return !!(quest && quest[:title].to_s == MAIN_STORY_TITLE)
    end

    #---------------------------------------------------------------------------
    # "Main Quest updated" banner
    #---------------------------------------------------------------------------
    def self.banner_blocked?
      return true if !$scene.is_a?(Scene_Map) || !$game_temp || !$game_player
      return true if $game_temp.in_battle || $game_temp.in_menu || $game_temp.message_window_showing
      return true if $game_temp.player_transferring || $game_temp.transition_processing
      return true if pbMapInterpreterRunning?
      return true if defined?(Prismfall::ChapterCards) && Prismfall::ChapterCards.respond_to?(:playing?) &&
                     Prismfall::ChapterCards.playing?
      return false
    end

    # Once a frame on the map (EventHandlers :on_frame_update). The lines are only looked up when the chapter, its
    # step or the interlude has moved.
    def self.update
      return if !$PokemonGlobal || !$game_variables
      fresh = (@global_id != $PokemonGlobal.object_id)      # a new game or a loaded save
      ch = chapter
      sig = [ch, step(ch), interlude]
      if fresh || sig != @sig
        @sig = sig
        cur = current
        if fresh                                            # nothing has "changed" yet: start silent
          @global_id = $PokemonGlobal.object_id
          @pending = nil
          dispose_banner
          $PokemonGlobal.pf_mainquest_seen = cur[:text]
          return
        elsif cur[:text] != $PokemonGlobal.pf_mainquest_seen
          $PokemonGlobal.pf_mainquest_seen = cur[:text]
          @pending = cur[:title]
          dispose_banner
        end
      end
      if banner_blocked?
        # cut short by a battle, a menu or a scene before it could be read: show it again afterwards
        @pending ||= @banner_title if @banner && System.uptime - @banner_start < BANNER_SECONDS / 2
        dispose_banner
        return
      end
      if @pending && !@banner
        # what it says now, not what it said before the scene that was in the way (after the last scene of all, nothing)
        now = current
        show_banner(now[:title]) if now && !now[:title].to_s.empty?
        @pending = nil
      end
      update_banner
    end

    def self.banner_showing?; return !@banner.nil?; end

    def self.show_banner(title)
      dispose_banner
      @banner_title = title
      probe = Bitmap.new(8, 8)
      pbSetSmallFont(probe)
      head = _INTL("MAIN QUEST UPDATED")
      w = [probe.text_size(head).width, probe.text_size(title).width].max + 34
      probe.dispose
      w = [[w, 150].max, Graphics.width - 16].min
      h = 50
      @banner_vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @banner_vp.z = 99990
      @banner = BitmapSprite.new(w, h, @banner_vp)
      bmp = @banner.bitmap
      bmp.fill_rect(0, 0, w, h, Color.new(0, 0, 0, 150))
      bmp.fill_rect(1, 1, w - 2, h - 2, Color.new(14, 20, 22, 235))
      bmp.fill_rect(1, 1, 4, h - 2, Color.new(226, 204, 132))
      pbSetSmallFont(bmp)
      pbDrawTextPositions(bmp, [
        [head, 14, 6, :left, Color.new(226, 204, 132), Color.new(0, 0, 0)],
        [title, 14, 26, :left, Color.new(232, 236, 230), Color.new(0, 0, 0)]
      ])
      @banner.x = -w
      @banner.y = 8
      @banner.opacity = 0
      @banner_start = System.uptime
      pbSEPlay("GUI save choice", 60) rescue nil
    end

    def self.update_banner
      return if !@banner
      t = System.uptime - @banner_start
      total = BANNER_SECONDS + (BANNER_FADE * 2)
      if t >= total
        dispose_banner
        return
      end
      k = if t < BANNER_FADE then t / BANNER_FADE
          elsif t > total - BANNER_FADE then (total - t) / BANNER_FADE
          else 1.0
          end
      @banner.opacity = (255 * k).round
      @banner.x = (8 - ((1.0 - k) * 24)).round
    end

    def self.dispose_banner
      @banner&.dispose
      @banner_vp&.dispose
      @banner = nil
      @banner_vp = nil
    end
  end
end

if defined?(EventHandlers)
  EventHandlers.add(:on_frame_update, :prismfall_main_quest_banner, proc { Prismfall::MainQuest.update })
end
