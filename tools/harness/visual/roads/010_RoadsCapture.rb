#===============================================================================
# The roads-not-taken page (Core 100) in the real engine (dev tool, Claude 2026-12-27): four saves, each drawn, half way and whole,
# and one looked back along.
#   RUN=/home/claude/run_real2 DISPLAY_NUM=178 bash tools/harness/visual/intro/run_intro.sh \
#     --capture "$PWD/tools/harness/visual/roads/010_RoadsCapture.rb" --plan roads
# Frames: $RUN/frames/intro_roads/*.bmp. RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s == "roads"
  class << DemoRun
    RN_DIR = "#{DemoRun::ROOT}/intro_roads"
    RN_SAVES = {
      :people => [:END_RB_SEVEN_HEARTHS, { :ch1_tide_stone => :turned_in, :tessa_ch2 => :ledger, :ch2_moths => :them, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :third_road, :ch8_reids_bridge => :turn_in, :ch9_siege => :gates,
        :ch10_standoff => :mediate, :ch10_mila_split => :save_frostwick, :ch10_kyogre => :sea, :ch11_broadcast => :spare, :ch12_throne => :harlan, :ch12_ruin_ponr => :canon, :ch18_front => :hold_line, :ch20_door => :alone }],
      :sums => [:END_RB_QUIET_VIGIL, { :ch1_tide_stone => :turned_in, :tessa_ch2 => :ledger, :ch2_moths => :proof, :ch4_lumen_split => :rush_vault, :ch6_mirefen_strike => :convoy, :ch8_reids_bridge => :cover, :ch9_siege => :vault,
        :ch10_standoff => :hollis, :ch10_mila_split => :stop_solis, :ch10_kyogre => :sleep, :ch11_broadcast => :all, :ch12_throne => :harlan, :ch12_ruin_ponr => :canon, :ch18_front => :hold_line }],
      :land => [:END_RB_OPEN_SKY, { :ch1_tide_stone => :deal, :tessa_ch2 => :ledger, :ch2_moths => :tamsin, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :strike, :ch8_reids_bridge => :let_cross, :ch9_siege => :gates,
        :ch10_standoff => :astrid, :ch10_mila_split => :save_frostwick, :ch10_kyogre => :stay, :ch11_broadcast => :mila, :ch12_throne => :zygarde, :ch12_ruin_ponr => :canon, :ch18_front => :hold_line }],
      :ruin => [:END_RB_HOLLOW_JEWEL, { :ch1_tide_stone => :turned_in, :tessa_ch2 => :ledger, :ch2_moths => :proof, :ch4_lumen_split => :rush_vault, :ch6_mirefen_strike => :convoy, :ch8_reids_bridge => :let_cross, :ch9_siege => :vault,
        :ch10_standoff => :hollis, :ch10_mila_split => :stop_solis, :ch10_kyogre => :sleep, :ch11_broadcast => :all, :ch12_throne => :plate, :ch12_ruin_ponr => :ruin }]
    }

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      Dir.mkdir(RN_DIR) if !Dir.exist?(RN_DIR)
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      $player.name = "Wren"
      Prismfall::Reboot.act1 = true
      RN_SAVES.each do |who, (ending, said)|
        store = Prismfall::Narrative.store[:choices]
        store.clear
        said.each { |k, v| store[k] = v }
        pfm_set(:sq_bone_carters_banner_done)
        Prismfall.state.narrative[:ending] = ending
        Prismfall::Ledger.define_singleton_method(:ending_seen?) { |id| id == ending || (who == :sums && id == :END_RB_OPEN_SKY) }
        n = 0
        kept = %i[trigger? repeat? update].to_h { |m| [m, Input.method(m)] }
        Input.define_singleton_method(:trigger?) { |b| n > ((who == :sums) ? 420 : 260) && b == Input::BACK }
        Input.define_singleton_method(:repeat?) { |b| who == :sums && [230, 250, 270, 290, 310, 330, 350].include?(n) && b == Input::RIGHT }
        Input.define_singleton_method(:update) do
          kept[:update].call
          n += 1
          Graphics.screenshot("#{RN_DIR}/#{who}_half.bmp") if n == 100
          Graphics.screenshot("#{RN_DIR}/#{who}.bmp") if n == 225
          Graphics.screenshot("#{RN_DIR}/#{who}_back.bmp") if n == 380
        end
        r = Prismfall::Roads.show
        log("RESULT roads #{who}: #{r.inspect} forks=#{Prismfall::Roads.path.length} frames=#{n}")
      rescue StandardError => e
        log("RESULT roads #{who}: FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(6).join("\n  "))
      ensure
        kept.each { |m, orig| Input.define_singleton_method(m) { |*a| orig.call(*a) } } if kept
      end
      log("done")
      exit
    end
  end
end
