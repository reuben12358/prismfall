#===============================================================================
# What a frame costs on each map, in the real engine (dev tool, Claude 2026-12-22). For every map in PERF_MAPS (ids,
# comma separated) or PERF_FILE (one id a line): the time to walk onto it, and the average cost of one frame, split into
#   refresh   $game_map.refresh, what a switch, a quest step or a talk costs (every event's page conditions)
#   update    $scene.update: the whole of the game's own work in a frame (no drawing)
#   map       $game_map.update (events moving)      sprites   updateSpritesets      hooks   every on_frame_update hook
# and the slowest hooks by name, over all the maps, at the end.
#   PERF_MAPS=100,120,527 RUN=/home/claude/run_intro RUN_TIMEOUT=3000 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/perf/010_MapPerf.rb --plan mapperf
# RESULT lines in demo.log; times in milliseconds (a 60 fps frame has 16.7 in all, 40 fps 25).
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("mapperf")
  module MapPerf
    HOOKS = Hash.new(0.0)
    N = 40

    module_function

    def now; return Process.clock_gettime(Process::CLOCK_MONOTONIC); end

    def ms(n = 1)
      t = now
      n.times { yield }
      return (now - t) * 1000.0 / n
    end

    def hooks
      ev = EventHandlers.class_variable_get(:@@events)[:on_frame_update]
      cb = ev.instance_variables.map { |v| ev.instance_variable_get(v) }.find { |v| v.is_a?(Hash) }
      sum = 0.0
      cb.each do |name, pr|
        t = ms(N) { pr.call }
        HOOKS[name] += t
        sum += t
      end
      return sum
    end

    def ids
      list = ENV["PERF_MAPS"].to_s.split(",")
      list = File.readlines(ENV["PERF_FILE"]).map(&:strip) if ENV["PERF_FILE"].to_s != ""
      return list.map(&:to_i).select { |i| i > 0 }
    end
  end

  # PERF_LOAD=1: where the time to walk onto a map goes (each part's own total; a part inside another is in both)
  module MapPerf
    PARTS = Hash.new(0.0)

    def self.part(name)
      t = now
      return yield
    ensure
      PARTS[name] += (now - t) * 1000.0
    end

    def self.watch(owner, meth, name)
      old = owner.instance_method(meth)
      owner.send(:define_method, meth) { |*a, **k, &b| MapPerf.part(name) { old.bind(self).call(*a, **k, &b) } }
    end

    def self.watch_load
      watch(PokemonMapFactory, :setup, "factory.setup")
      watch(Game_Map, :setup, "map.setup")
      watch(Game_Event, :initialize, "events.new")
      watch(Game_Map, :refresh, "map.refresh")
      watch(Scene_Map, :createSpritesets, "createSpritesets")
      watch(Scene_Map, :disposeSpritesets, "disposeSpritesets")
      watch(Spriteset_Map, :initialize, "spriteset.new")
      watch(Spriteset_Map, :update, "spriteset.update")
      watch(Sprite_Character, :initialize, "sprite_character.new")
      watch(Graphics.singleton_class, :transition, "transition")
      watch(Graphics.singleton_class, :update, "graphics.update")
      watch(Scene_Map, :autofade, "autofade")
      watch(Sprite_Character, :refresh_graphic, "refresh_graphic")
      watch(AnimatedBitmap, :initialize, "animated_bitmap.new")
      watch(RPG::Cache.singleton_class, :tileEx, "cache.tileEx")
      watch(RPG::Cache.singleton_class, :load_bitmap, "cache.load_bitmap")
      watch(TilemapRenderer, :add_tileset, "add_tileset")
      watch(TilemapRenderer, :add_autotile, "add_autotile")
      EventHandlers.class_variable_get(:@@events).each do |ev, ne|
        cb = ne.instance_variables.map { |v| ne.instance_variable_get(v) }.find { |v| v.is_a?(Hash) }
        next if ev == :on_frame_update
        cb.each { |name, pr| cb[name] = proc { |*a| MapPerf.part("#{ev}/#{name}") { pr.call(*a) } } }
      end
    end
  end

  class << DemoRun
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("map perf boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      Prismfall::Reboot.act1 = true
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Tester"
      $player.badges = Array.new(18) { true }
      $game_variables[102] = 20
      # nothing may wait for a key here
      Object.class_eval do
        define_method(:pbMessage) { |*_a, **_k, &_b| 0 }
        define_method(:pbConfirmMessage) { |*_a, &_b| false }
      end
      MapPerf.watch_load if ENV["PERF_LOAD"] == "1"
      done = 0
      MapPerf.ids.each do |id|
        begin
          $game_temp.player_new_map_id = id
          w = load_data(format("Data/Map%03d.rxdata", id))
          $game_temp.player_new_x = w.width / 2
          $game_temp.player_new_y = w.height / 2
          $game_temp.player_new_direction = 2
          pbMapInterpreter.clear
          load_ms = MapPerf.ms { $scene.transfer_player(false) }
          if ENV["PERF_LOAD"] == "1"
            top = MapPerf::PARTS.sort_by { |_k, v| -v }.select { |_k, v| v >= 15 }
            log("RESULT load #{id} #{load_ms.round} ms: " + top.map { |k, v| "#{k} #{v.round}" }.join(", "))
            MapPerf::PARTS.clear
          end
          3.times { Graphics.update; $scene.miniupdate }
          pbMapInterpreter.clear
          refresh = MapPerf.ms(5) { $game_map.refresh }
          map = MapPerf.ms(MapPerf::N) { $game_map.update }
          spr = MapPerf.ms(MapPerf::N) { $scene.updateSpritesets }
          hk = MapPerf.hooks
          mini = MapPerf.ms(MapPerf::N) { $scene.miniupdate }
          draw = MapPerf.ms(10) { Graphics.update }
          log(format("RESULT map %d %dx%d ev=%d load=%.0f refresh=%.1f mini=%.2f map=%.2f sprites=%.2f hooks=%.2f draw=%.1f",
                     id, w.width, w.height, $game_map.events.length, load_ms, refresh, mini, map, spr, hk, draw))
          done += 1
        rescue Exception => e
          log("RESULT map #{id} EXCEPTION #{e.class}: #{e.message} #{(e.backtrace || []).reject { |l| l =~ /Input|GameSpeed/ }.first(8).join(' | ')}")
        end
      end
      MapPerf::HOOKS.sort_by { |_k, v| -v }.each { |k, v| log(format("RESULT hook %s %.3f ms a frame", k, v / [done, 1].max)) }
      log("RESULT map perf done: #{done} maps")
    end
  end
end
