#===============================================================================
# Do the slices draw what the whole sheet drew? (dev tool, Claude 2026-12-22; Core 077). Walks onto each map of
# PERF_MAPS / PERF_FILE twice, once with the slices and once with the whole sheet, and compares the two screens around
# the middle of the map and at the player's side of every tenth tile. The day clock is held and the lights are left out.
#   PERF_FILE=ids.txt RUN=/home/claude/run_intro bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/perf/020_SliceCheck.rb --plan slicecheck
# RESULT lines: "same" or how many of the sampled pixels differ; stills of the ones that differ in Captures/slices.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("slicecheck")
  module SliceCheck
    module_function

    def ids
      list = ENV["PERF_MAPS"].to_s.split(",")
      list = File.readlines(ENV["PERF_FILE"]).map(&:strip) if ENV["PERF_FILE"].to_s != ""
      return list.map(&:to_i).select { |i| i > 0 }
    end

    def whole(on)
      Prismfall::TileSlices.instance_variable_set(:@index, on ? Hash.new { |h, k| h[k] = nil } : {})
      if on
        Prismfall::TileSlices.singleton_class.send(:define_method, :index) { |_s| nil }
      else
        Prismfall::TileSlices.singleton_class.send(:define_method, :index) { |s| @index.key?(s) ? @index[s] : (@index[s] = read_index(s)) }
      end
    end

    def go(id, x, y)
      $game_temp.player_new_map_id = id
      $game_temp.player_new_x = x
      $game_temp.player_new_y = y
      $game_temp.player_new_direction = 2
      pbMapInterpreter.clear
      $scene.transfer_player(false)
      pbMapInterpreter.clear
      $scene.spriteset.instance_variable_get(:@character_sprites).each { |s| s.opacity = 255 }
      $scene.updateSpritesets(true)
    end

    # the tile sprites only: every other viewport is hidden, the renderer's own is what we look at
    def shot(points)
      System.singleton_class.send(:define_method, :uptime) { 1000.0 }      # the same frame of every moving tile
      return points.map do |x, y|
        $game_player.moveto(x, y)
        $game_map.update
        $scene.map_renderer.refresh
        $scene.updateSpritesets(true)
        Graphics.snap_to_bitmap
      end
    end

    def diff(a, b)
      n = bad = 0
      (0...a.height).step(5) do |y|
        (0...a.width).step(5) do |x|
          p = a.get_pixel(x, y)
          q = b.get_pixel(x, y)
          n += 1
          bad += 1 if (p.red - q.red).abs + (p.green - q.green).abs + (p.blue - q.blue).abs > 24
        end
      end
      return bad * 100.0 / n
    end
  end

  class << DemoRun
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("slice check boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      Prismfall::Reboot.act1 = true
      $scene.createSpritesets
      Object.class_eval do
        define_method(:pbMessage) { |*_a, **_k, &_b| 0 }
        define_method(:pbConfirmMessage) { |*_a, &_b| false }
      end
      Prismfall::QuestPinHUD.define_singleton_method(:update) { nil }         # nothing drawn over the map
      Prismfall::QuestPinHUD.dispose
      EventHandlers.remove(:on_map_or_spriteset_change, :show_location_sign)
      dir = "#{DemoRun::ROOT}/slices"
      Dir.mkdir(dir) if !Dir.exist?(dir)
      worst = 0
      SliceCheck.ids.each do |id|
        begin
          m = load_data(format("Data/Map%03d.rxdata", id))
          pts = [[m.width / 2, m.height / 2], [m.width / 5, m.height / 5], [m.width * 4 / 5, m.height * 4 / 5]]
          sheet = $data_tilesets[m.tileset_id].tileset_name
          SliceCheck.whole(false)
          SliceCheck.go(id, *pts[0])
          pic = $scene.map_renderer.tilesets.pf_pictures[sheet]
          dims = pic && "#{pic.bitmap.width}x#{pic.bitmap.height}"
          a = SliceCheck.shot(pts)
          SliceCheck.whole(true)
          SliceCheck.go(id, *pts[0])
          b = SliceCheck.shot(pts)
          c = SliceCheck.shot(pts)          # the same way twice: what animation alone changes
          d = a.zip(b).map { |p, q| SliceCheck.diff(p, q) }
          e = c.zip(b).map { |p, q| SliceCheck.diff(p, q) }
          w = d.zip(e).map { |p, q| p - q }.max
          worst = [worst, w].max
          log(format("RESULT map %d %s: %s (sliced %s, against itself %s)%s", id, sheet, (w < 1.0) ? "same" : "DIFFERS",
                     d.map { |v| v.round(1) }.join("/"), e.map { |v| v.round(1) }.join("/"), dims ? " picture #{dims}" : " NO SLICES"))
          if w >= 1.0
            k = d.each_with_index.max_by { |v, i| v - e[i] }[1]
            a[k].to_file("#{dir}/#{id}_slices.png")
            b[k].to_file("#{dir}/#{id}_whole.png")
          end
          (a + b + c).each(&:dispose)
        rescue Exception => ex
          log("RESULT map #{id} EXCEPTION #{ex.class}: #{ex.message} #{(ex.backtrace || []).first(5).join(' | ')}")
        end
      end
      # a script changing tiles to ones no slice was loaded for: 60 tiles from 60 slices, more than the spare room holds
      begin
        paint = lambda do
          have = Prismfall::TileSlices.read_index("PF Rejuv").keys.sort.each_slice(5).map(&:first)
          60.times { |i| $game_map.data[4 + (i % 12), 6 + (i / 12), 2] = 384 + (have[i] * 64) + 27 }
        end
        shots = [false, true].map do |w|
          SliceCheck.whole(w)
          SliceCheck.go(191, 10, 9)
          SliceCheck.shot([[10, 9]])
          paint.call
          SliceCheck.shot([[10, 9]])[0]
        end
        d = SliceCheck.diff(*shots)
        shots.each_with_index { |b, i| b.to_file("#{dir}/grow_#{i}.png") }
        log("RESULT 60 tiles from slices not loaded: #{(d < 1.0) ? 'same' : 'DIFFERS'} (#{d.round(2)}%)")
      rescue Exception => ex
        log("RESULT grow EXCEPTION #{ex.class}: #{ex.message} #{(ex.backtrace || []).first(5).join(' | ')}")
      end
      log("RESULT slice check done, worst #{worst.round(2)}%")
    end
  end
end
