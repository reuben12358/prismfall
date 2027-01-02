#===============================================================================
# Standing about in the redrawn maps (mapgen/natural), in the real engine (dev tool, Claude 2026-12-27; PF-72).
#   RUN=/home/claude/run_real2 DISPLAY_NUM=178 bash tools/harness/visual/intro/run_intro.sh \
#     --capture "$PWD/tools/harness/visual/places/011_MapSightsCapture.rb" --plan sights
# MS_SPOTS="480,46,38,2 420,30,30,2 ..." (map,x,y,direction), MS_HOUR=11 for the light. Frames: $RUN/frames/intro_sights/<map>_<x>_<y>.png; RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s == "sights"
  if ENV["MS_HOUR"]                                                       # by daylight, whatever the clock says
    def pbGetTimeNow
      t = Time.now
      return Time.new(t.year, t.month, t.day, ENV["MS_HOUR"].to_i, 30, 0)
    end
  end
  class << DemoRun
    MS_DIR = "#{DemoRun::ROOT}/intro_sights"

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      Dir.mkdir(MS_DIR) if !Dir.exist?(MS_DIR)
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      $player.name = "Wren"
      Prismfall::Reboot.act1 = true
      Input.define_singleton_method(:trigger?) { |b| false }
      (ENV["MS_SPOTS"] || "480,46,38,2").split.each do |s|
        map, x, y, dir = s.split(",").map(&:to_i)
        $game_temp.player_new_map_id = map
        $game_temp.player_new_x = x
        $game_temp.player_new_y = y
        $game_temp.player_new_direction = dir
        $scene.transfer_player(false)
        $game_map.events.each_value { |e| e.erase if [3, 4].include?(e.trigger) }      # the place, not its scenes
        $game_system.map_interpreter.clear
        Graphics.transition(0)
        50.times { Graphics.update; $scene.miniupdate }
        Graphics.screenshot("#{MS_DIR}/#{map}_#{x}_#{y}.png")
        log("RESULT sights #{map}: on foot at #{$game_player.x},#{$game_player.y}, #{$game_map.passable?(x, y, dir) ? 'free' : 'shut in'}")
      rescue StandardError => e
        log("RESULT sights #{s}: FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(6).join("\n  "))
      end
      log("done")
      exit
    end
  end
end
