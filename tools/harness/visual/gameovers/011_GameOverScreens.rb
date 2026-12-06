#===============================================================================
# One still of every story game-over screen, drawn by the real scene code (dev tool; docs/gameovers/screens/).
#   bash tools/harness/visual/intro/run_intro.sh --capture "$PWD/tools/harness/visual/gameovers/011_GameOverScreens.rb" --plan goscreens
# For each entry of Prismfall::Narrative::GAME_OVERS, in catalogue order: the Ledger records it the way a real game over
# does (so the "new entry (n/23)" line is the real count), PrismfallGameOverScene draws its text and options, one
# screenshot. No maps needed. The slot's Ledger is kept aside for the run and put back afterwards.
# Stills land in frames/go_screens/NN_go_<key>.png; RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("goscreens")
  class << DemoRun
    GS_DIR = "#{DemoRun::ROOT}/go_screens"

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("goscreens boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      Dir.mkdir(GS_DIR) if !Dir.exist?(GS_DIR)
      ledger = Prismfall::Ledger.path
      kept = File.exist?(ledger) ? File.binread(ledger) : nil
      Prismfall::Ledger.clear!
      begin
        Prismfall::Narrative::GAME_OVERS.each_with_index do |(id, data), i|
          first = Prismfall::Ledger.record_game_over(id)
          vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
          vp.z = 999_999
          bg = ColoredPlane.new(Color.new(0, 0, 0), vp)
          spr = BitmapSprite.new(Graphics.width, Graphics.height, vp)
          sc = PrismfallGameOverScene.new(id, data, first, true)
          sc.draw_text(spr.bitmap)
          sc.draw_options(spr.bitmap, 0, [[:reload, _INTL("Load last save")], [:title, _INTL("Return to title")]])
          4.times { Graphics.update }
          Graphics.screenshot(format("%s/%02d_%s.png", GS_DIR, i + 1, id.to_s.downcase))
          found, total = Prismfall::Ledger.ruin_progress
          log("RESULT screen #{id}: title=#{data[:title].inspect} first=#{first} ledger=#{found}/#{total}")
          spr.dispose
          bg.dispose
          vp.dispose
        end
      rescue Exception => e
        raise if e.is_a?(SystemExit)
        log("RESULT goscreens FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(5).join("\n  "))
      ensure
        if kept
          File.binwrite(ledger, kept)
        elsif File.exist?(ledger)
          File.delete(ledger)
        end
        (Prismfall::Ledger.reload!) rescue nil
      end
      log("RESULT goscreens done")
      log("done")
    end
  end
end
