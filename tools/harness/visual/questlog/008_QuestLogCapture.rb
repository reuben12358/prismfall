#===============================================================================
# The Quests screen in the REAL engine (dev tool; never shipped): previews of the Main and Side tabs from two chain
# saves, the real renderer's measurement of every Main Quest line, and the "Main Quest updated" banner.
#   1. WIDTHS lines: Bitmap#text_size of every glyph in the two fonts the screen uses (paste them into
#      tools/harness/mainquest/font_widths.txt: the plain-ruby self-test wraps text with them)
#   2. every objective through the engine's own getFormattedText / text_size: RESULT OVERFLOW for any line that
#      would not fit the Main tab
#   3. for ch7_end and ch11_end (/home/claude/prismfall_chain): Game.load, then the pause menu's own call
#      (Prismfall::Trials.show_log) with RIGHT and BACK pressed for it; a PNG of the Main tab and of the Side tab
#      -> Captures/ch00_questlog/quest_{main,side}_{ch7,ch11}.png  (copy to docs/ui_previews/)
#   4. the banner, on ch11_end's map: silent after the load; then the step counter is bumped IN MEMORY ONLY (a UI
#      probe; nothing is saved) and the banner must show, hide under a message box / in a battle, and time out
#   python3 -I mapgen/export_tilesets_rxdata.py
#   RUN=... DISPLAY_NUM=... bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/questlog/008_QuestLogCapture.rb --plan questlog
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("questlog")
  module QuestLogCap
    CHAIN_DIR = "/home/claude/prismfall_chain"
    OUT       = "ch00_questlog"
    SHOT_AT   = 8      # frames after the screen redraws
    PRESS_AT  = 12
    @active = false
    @since = 0
    @stage = 0
    @plan = []
    class << self
      attr_accessor :active, :since, :stage, :plan

      def log(msg); DemoRun.log(msg); end

      def out_dir
        dir = "#{DemoRun::ROOT}/#{OUT}"
        Dir.mkdir(DemoRun::ROOT) if !Dir.exist?(DemoRun::ROOT)
        Dir.mkdir(dir) if !Dir.exist?(dir)
        return dir
      end

      def shot(name)
        Graphics.screenshot("#{out_dir}/#{name}.png")
        log("RESULT shot #{name}.png")
      end

      # after every Graphics.update while the Quests screen is open
      def tick
        return if !@active
        @since += 1
        step = @plan[@stage]
        shot(step[0]) if step && @since == SHOT_AT
        raise "quest log probe stuck at stage #{@stage}" if @since > 900
      end

      def press?(button)
        return false if !@active
        step = @plan[@stage]
        return false if !step || @since < PRESS_AT || step[1] != button
        @stage += 1
        return true
      end

      def frames(n)
        n.times { Graphics.update; Input.update; $scene.miniupdate }
      end

      def seconds(s)
        t = System.uptime
        frames(1) while System.uptime - t < s
      end

      #-------------------------------------------------------------------------
      def measure
        mq = Prismfall::MainQuest
        bmp = Bitmap.new(Graphics.width, 64)
        chars = (32..126).map { |c| c.chr } + ["é", "·", "’", "—", "…"]
        pbSetSmallFont(bmp)
        log("WIDTHS small " + chars.map { |c| "#{c.ord}:#{bmp.text_size(c).width}" }.join(" "))
        log("RESULT small font #{bmp.font.name.inspect} size #{bmp.font.size}")
        pbSetSystemFont(bmp)
        log("WIDTHS system " + chars.map { |c| "#{c.ord}:#{bmp.text_size(c).width}" }.join(" "))
        log("RESULT system font #{bmp.font.name.inspect} size #{bmp.font.size}; screen #{Graphics.width}x#{Graphics.height}")
        all = mq::OBJECTIVES.flat_map { |ch, t| t.map { |st, o| ["chapter #{ch} step #{st}", o[0], o[1]] } } +
              mq::INTERLUDES.map { |i, o| ["interlude #{i}", o[1], o[2]] }
        bad = 0
        top = { :title => 0, :row => 0, :lines => 0, :line_w => 0 }
        all.each do |where, title, text|
          pbSetSystemFont(bmp)
          tw = bmp.text_size(title).width
          pbSetSmallFont(bmp)
          rw = bmp.text_size(title).width
          glyphs = getFormattedText(bmp, 0, 0, mq::TEXT_W, -1, text, 24).reject { |c| c[0] == "\n" }
          lines = glyphs.map { |c| c[2] }.uniq.length
          line_w = glyphs.map { |c| c[1] + c[3] }.max.to_i
          top[:title] = [top[:title], tw].max
          top[:row] = [top[:row], rw].max
          top[:lines] = [top[:lines], lines].max
          top[:line_w] = [top[:line_w], line_w].max
          next if tw <= mq::TITLE_W && rw <= mq::ROW_W && lines <= mq::TEXT_LINES
          bad += 1
          log("RESULT OVERFLOW #{where}: title #{tw}/#{mq::TITLE_W}, row #{rw}/#{mq::ROW_W}, #{lines} lines: #{title} | #{text}")
        end
        pbSetSmallFont(bmp)
        labels = (0..23).map { |ch| bmp.text_size(mq.chapter_label(ch)).width }.max
        heads = ((0..23).map { |ch| mq.heading(ch) } + (1..5).map { |i| mq.heading(5, i) }).map { |h| bmp.text_size(h).width }.max
        bad += 1 if labels > mq::ROW_W || heads > mq::TITLE_W
        log("RESULT measured #{all.length} objectives in the engine: #{bad} overflow; widest title #{top[:title]}/#{mq::TITLE_W}, " \
            "widest row #{top[:row]}/#{mq::ROW_W}, most lines #{top[:lines]}/#{mq::TEXT_LINES}, widest line #{top[:line_w]}/#{mq::TEXT_W}, " \
            "widest chapter row #{labels}/#{mq::ROW_W}, widest heading #{heads}/#{mq::TITLE_W}")
        bmp.dispose
      end

      #-------------------------------------------------------------------------
      def load_save(name)
        path = "#{CHAIN_DIR}/#{name}.rxdata"
        raise "no chain save #{path}" if !File.exist?(path)
        SaveData.mark_values_as_unloaded
        Game.load(SaveData.read_from_file(path))
        $scene.disposeSpritesets rescue nil
        $scene.createSpritesets
        $game_map.need_refresh = true
        frames(20)
        mq = Prismfall::MainQuest
        cur = mq.current
        quests = ($PokemonGlobal.respond_to?(:pf_quests)) ? $PokemonGlobal.pf_quests : {}
        main = quests.select { |k, v| mq.main_story_quest?(k, v) }
        log("RESULT loaded #{name}: map #{$game_map.map_id}, V102=#{$game_variables[102]}, step #{cur[:step]}, badges #{$player.badge_count}")
        log("RESULT #{name} Main: #{cur[:heading]} | #{cur[:title]} | #{cur[:text]} | #{mq.completed.length} finished, #{mq.earlier.length} earlier chapters")
        log("RESULT #{name} scene-written quests: #{quests.length} (#{main.length} main story, folded: " \
            "#{main.map { |k, v| "#{k}=#{v[:text]}" }.join(' / ')})")
        side = Prismfall::Trials.log_rows(0)
        log("RESULT #{name} Side rows: #{side.map { |r| "#{r[0]} [#{r[2]}]" }.inspect}")
        log("RESULT #{name} Side shows no main-story quest: #{side.none? { |r| r[0] == mq::MAIN_STORY_TITLE }}; " \
            "Done shows none: #{Prismfall::Trials.log_rows(1).none? { |r| r[0] == mq::MAIN_STORY_TITLE }}")
        log("RESULT #{name} pause menu lists Quests: #{MenuHandlers.call(:pause_menu, :prismfall_quests, 'condition').inspect}")
      end

      def preview(name, tag)
        load_save(name)
        self.plan = [["quest_main_#{tag}", Input::RIGHT], ["quest_side_#{tag}", Input::BACK]]
        self.stage = 0
        self.since = -100_000              # the count starts at the screen's first draw (after the fade-out)
        self.active = true
        Prismfall::Trials.show_log
        self.active = false
        log("RESULT #{name}: Quests screen opened on Main, RIGHT to Side, BACK out (stage #{@stage} of 2)")
        frames(10)
      end

      #-------------------------------------------------------------------------
      def banner_probe
        mq = Prismfall::MainQuest
        frames(10)
        log("RESULT banner after load: showing=#{mq.banner_showing?} (want false)")
        ch = mq.chapter
        var = mq::STEP_VARS[ch]
        before = mq.current
        $game_variables[var] += 1            # in memory only: the UI probe; this session is never saved
        frames(2)
        seconds(0.6)
        after = mq.current
        log("RESULT banner after V#{var} #{before[:step]} -> #{after[:step]} (#{before[:title]} -> #{after[:title]}): showing=#{mq.banner_showing?} (want true)")
        shot("banner_probe")
        $game_temp.message_window_showing = true
        frames(3)
        log("RESULT banner with a message box up: showing=#{mq.banner_showing?} (want false)")
        $game_temp.message_window_showing = false
        $game_temp.in_battle = true
        frames(3)
        log("RESULT banner in a battle: showing=#{mq.banner_showing?} (want false)")
        $game_temp.in_battle = false
        frames(3)
        log("RESULT banner back on the map (it was cut short): showing=#{mq.banner_showing?} (want true)")
        seconds(mq::BANNER_SECONDS + (mq::BANNER_FADE * 2) + 0.3)
        log("RESULT banner after its time: showing=#{mq.banner_showing?} (want false)")
        frames(20)
        log("RESULT banner does not repeat: showing=#{mq.banner_showing?} (want false)")
      end
    end
  end

  module Graphics
    class << self
      alias questlogcap_update update unless method_defined?(:questlogcap_update)
      def update
        questlogcap_update
        QuestLogCap.tick
      end
    end
  end

  module Input
    class << self
      alias questlogcap_trigger? trigger? unless method_defined?(:questlogcap_trigger?)
      def trigger?(button)
        return true if QuestLogCap.press?(button)
        return questlogcap_trigger?(button)
      end
    end
  end

  class << DemoRun
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("questlog capture boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      PrismfallQuestLogScene.class_eval do
        alias_method :questlogcap_refresh, :refresh unless method_defined?(:questlogcap_refresh)
        define_method(:refresh) do
          questlogcap_refresh
          QuestLogCap.since = 0
        end
      end
      QuestLogCap.measure
      QuestLogCap.preview("ch7_end", "ch7")
      QuestLogCap.preview("ch11_end", "ch11")
      QuestLogCap.banner_probe
      log("RESULT questlog capture done")
      log("done")
    end
  end
end
