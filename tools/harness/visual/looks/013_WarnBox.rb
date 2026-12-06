#===============================================================================
# The WARNING box (Core 035, pf_warn), checked in the real engine (dev tool).
#   bash tools/harness/visual/intro/run_intro.sh --capture "$PWD/tools/harness/visual/looks/013_WarnBox.rb" --plan warnbox
# A new game placed on Cogsworth's plaza: an ordinary line, then two warnings (one line, three lines); a still of each
# while it is open (frames/warnbox/*.png), each dismissed by a scheduled press. RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("warnbox")
  module WarnCap
    class << self; attr_accessor :on, :frame, :press, :shots; end
    self.on = false; self.frame = 0; self.press = []; self.shots = {}
    DIR = "#{DemoRun::ROOT}/warnbox"
  end
  module Graphics
    class << self
      alias warncap_update update unless method_defined?(:warncap_update)
      def update
        warncap_update
        return if !WarnCap.on
        WarnCap.frame += 1
        name = WarnCap.shots.delete(WarnCap.frame)
        Graphics.screenshot("#{WarnCap::DIR}/#{name}.png") if name
      end
    end
  end
  module Input
    class << self
      alias warncap_trigger? trigger? unless method_defined?(:warncap_trigger?)
      def trigger?(button)
        if WarnCap.on
          return false if button != Input::USE || WarnCap.press.empty? || WarnCap.press.first > WarnCap.frame
          WarnCap.press.shift
          return true
        end
        return warncap_trigger?(button)
      end
    end
  end
  class << DemoRun
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("warnbox boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      pbChangePlayer(1)
      $player.name = "Wren"
      $game_map.setup(400)
      $game_player.moveto(44, 34)
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $PokemonSystem.textspeed = 2
      Dir.mkdir(WarnCap::DIR) rescue nil
      40.times { Graphics.update; Input.update; $scene.update }
      WarnCap.on = true
      WarnCap.shots = { 60 => "1_dialogue", 200 => "2_warning_one_line", 380 => "3_warning_three_lines" }
      WarnCap.press = [90, 110, 230, 250, 420, 440, 460]
      pbMessage("Sahar: Don't touch anything gold. Anything. Please.")
      r1 = pf_warn("The armrests' fingers are twitching.")
      r2 = pf_warn("Calla looked at that drawer. Mr. Voss said five minutes, and it has been four. What is in there was not left for you to read.")
      WarnCap.on = false
      log("RESULT warnbox: returned #{r1.inspect} #{r2.inspect} frames=#{WarnCap.frame} skin=#{pbResolveBitmap(Prismfall::Warning::SKIN) ? true : false} " \
          "icon=#{pbResolveBitmap(Prismfall::Warning::ICON) ? true : false} stills=#{Dir.glob("#{WarnCap::DIR}/*.png").length}")
      stop
      log("done")
    end
  end
end
