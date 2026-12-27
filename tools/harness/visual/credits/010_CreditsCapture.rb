#===============================================================================
# The credits (Core 102) in the real engine (dev tool, Claude 2026-12-27): rolled whole with a party of six behind you, then a little of
# them after the Hollow Jewel, then skipped.
#   RUN=/home/claude/run_real2 DISPLAY_NUM=178 bash tools/harness/visual/intro/run_intro.sh \
#     --capture "$PWD/tools/harness/visual/credits/010_CreditsCapture.rb" --plan credits
# Frames: $RUN/frames/intro_credits/*.png, one every four seconds. RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s == "credits"
  class << DemoRun
    CR_DIR = "#{DemoRun::ROOT}/intro_credits"

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      Dir.mkdir(CR_DIR) if !Dir.exist?(CR_DIR)
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      $player.name = "Wren"
      Prismfall::Reboot.act1 = true
      party = [[:GARCHOMP], [:MIMIKYU], [:LYCANROC, 1], [:GYARADOS, 0, true], [:DEDENNE], [:DRAGONITE]]
      party.each do |sp, form, shiny|
        pk = Pokemon.new(sp, 90)
        pk.form = form if form.to_i > 0
        pk.shiny = true if shiny
        $player.party.push(pk)
      end
      [[:END_RB_OPEN_SKY, 200.0], [:END_RB_HOLLOW_JEWEL, 14.0]].each do |ending, stop|
        Prismfall.state.narrative[:ending] = ending
        Prismfall::Tallies.define_singleton_method(:ruin?) { ending == :END_RB_HOLLOW_JEWEL }
        kept = %i[trigger? update].to_h { |m| [m, Input.method(m)] }
        start = System.uptime
        shot = 0
        Input.define_singleton_method(:trigger?) { |b| b == Input::BACK && System.uptime - start > stop }
        Input.define_singleton_method(:update) do
          kept[:update].call
          next if System.uptime - start < shot * 4
          Graphics.screenshot(format("%s/%s_%02d.png", CR_DIR, ending, shot))
          shot += 1
        end
        r = Prismfall::CreditsRoll.show
        log("RESULT credits #{ending}: #{r.inspect} walkers=#{Prismfall::CreditsRoll.walkers.inspect} seconds=#{(System.uptime - start).round(1)} of #{Prismfall::CreditsRoll.seconds.round(1)}")
      rescue StandardError => e
        log("RESULT credits #{ending}: FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(6).join("\n  "))
      ensure
        kept.each { |m, orig| Input.define_singleton_method(m) { |*a| orig.call(*a) } } if kept
      end
      log("done")
      exit
    end
  end
end
