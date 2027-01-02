#===============================================================================
# Standing about in the redrawn maps (mapgen/natural), in the real engine (dev tool, Claude 2026-12-27; PF-72).
#   RUN=/home/claude/run_real2 DISPLAY_NUM=178 bash tools/harness/visual/intro/run_intro.sh \
#     --capture "$PWD/tools/harness/visual/places/011_MapSightsCapture.rb" --plan sights
# MS_SPOTS="480,46,38,2 420,30,30,2 ..." (map,x,y,direction), MS_HOUR=11 for the light, MS_CHAPTER=20 for what comes later in the story. Frames: $RUN/frames/intro_sights/<map>_<x>_<y>.png; RESULT lines in demo.log.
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
      $game_variables[102] = ENV["MS_CHAPTER"].to_i if ENV["MS_CHAPTER"]       # what's only there from a chapter on
      (ENV["MS_ON"] || "").split(",").each { |n| $game_switches[n.to_i] = true }        # switches to turn on first (a lit lamp, an opened way)
      (ENV["MS_SPOTS"] || "480,46,38,2").split.each do |s|
        map, x, y, dir = s.split(",").map(&:to_i)
        $game_temp.player_new_map_id = map
        $game_temp.player_new_x = x
        $game_temp.player_new_y = y
        $game_temp.player_new_direction = dir
        $scene.transfer_player(false)
        ($game_variables[102] = ENV["MS_CHAPTER"].to_i; $game_map.need_refresh = true; $game_map.refresh) if ENV["MS_CHAPTER"]     # again: walking in sets it by the story
        $game_map.events.each_value { |e| e.erase if [3, 4].include?(e.trigger) }      # the place, not its scenes
        $game_system.map_interpreter.clear
        Graphics.transition(0)
        50.times { Graphics.update; $scene.miniupdate }
        Graphics.screenshot("#{MS_DIR}/#{map}_#{x}_#{y}.png")
        if ENV["MS_DO"]                                                                     # then do this (Ruby), with a picture every MS_EVERY frames: a cart ride, a drop, a door
          every = (ENV["MS_EVERY"] || "30").to_i; n = 0; k = 0; up = Graphics.method(:update)
          define_singleton_method(:steps) { |str| str.each_char { |c| $game_player.send({ "U" => :move_up, "D" => :move_down, "L" => :move_left, "R" => :move_right }[c]); 24.times { Graphics.update; $scene.miniupdate } } }
          Graphics.define_singleton_method(:update) { up.call; n += 1; (Graphics.screenshot("#{MS_DIR}/do_#{map}_#{x}_#{y}_%03d.png" % (k += 1)) if n % every == 0) }
          instance_eval(ENV["MS_DO"])
          Graphics.define_singleton_method(:update) { up.call }
          log("RESULT did it on #{$game_map.map_id}: now at #{$game_player.x},#{$game_player.y}, switches 516-520 #{(516..520).map { |q| $game_switches[q] ? 1 : 0 }.join}")
        end
        $game_map.events.each_value { |e| log("RESULT event #{e.name} at #{e.x},#{e.y} picture #{e.character_name.inspect} dir #{e.direction} opacity #{e.opacity} erased #{e.instance_variable_get(:@erased)} V102=#{$game_variables[102]} page #{e.instance_variable_get(:@page) ? e.instance_variable_get(:@event).pages.index(e.instance_variable_get(:@page)) : nil} of #{e.instance_variable_get(:@event).pages.length}") if e.name.start_with?(ENV["MS_LOOK"]) } if ENV["MS_LOOK"]
        log("RESULT sights #{map}: on foot at #{$game_player.x},#{$game_player.y}, #{$game_map.passable?(x, y, dir) ? 'free' : 'shut in'}")
      rescue StandardError => e
        log("RESULT sights #{s}: FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(6).join("\n  "))
      end
      log("done")
      exit
    end
  end
end
