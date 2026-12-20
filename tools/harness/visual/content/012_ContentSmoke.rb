#===============================================================================
# Today's side content, played in the REAL engine from its map events (Claude, 2026-12-20). The headless guards run
# the systems; this runs the events as the map has them: the player stands on the tile below, the event starts, and
# the game loop plays it (messages and choices answered by the walker: the first choice, "Yes").
#   BOX    a puzzle box: a device changes the board, its proved solution solves it, the reward and its Pokemon arrive
#   GIFT   a wave-2 giver hands over its Pokemon and falls back to its closing line
#   ERRAND an errand is offered and accepted, refused without its items, done and paid with them
#   CAVE   a side cave: the way in sets you down at the arrival, the way out back below the way in
#
#   cp maps_out/Data/Map*.rxdata maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt "$RUN/game/Data/"
#   CONTENT_SMOKE=1 RUN_TIMEOUT=1500 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/content/012_ContentSmoke.rb --plan rbch1walk
# Lines in Captures/demo.log: "SMOKE ..." and "RESULT SMOKE n/m".
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk") && ENV["CONTENT_SMOKE"] == "1" && !DemoRun.respond_to?(:w_frame)
  load "/home/claude/prismfall/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb"
end

if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk") && ENV["CONTENT_SMOKE"] == "1"
  require "yaml" rescue nil
  require "json" rescue nil
  class << DemoRun
    KIT = "/home/claude/prismfall"

    def s_state(ch)
      $game_switches[195] = true
      $game_variables[101] = ch <= 4 ? 1 : ch <= 8 ? 2 : ch <= 12 ? 3 : ch <= 16 ? 4 : 5
      $game_variables[102] = ch
      $player.badges = Array.new(18) { |i| i < ch - 1 }
      $game_variables[119] = 0
    end

    def s_quiet
      it = $game_system.map_interpreter
      it.setup(nil, 0) if it.running?
      $game_temp.message_window_showing = false
      $game_map.events.each_value do |e|
        e.erase if e.instance_variable_get(:@event).pages.any? { |p| p.trigger >= 3 }
      end
    end

    def s_goto(map, x, y, dir = 8)
      $game_temp.player_new_map_id = map; $game_temp.player_new_x = x; $game_temp.player_new_y = y
      $game_temp.player_new_direction = dir
      $game_temp.player_transferring = true
      $scene.transfer_player
      $map_factory.setup(map)
      $game_player.moveto(x, y)
      $game_player.turn_up if dir == 8
      $game_map.need_refresh = true
      w_run(10, 2) { true }
      s_quiet
    end

    def s_event(name)
      return $game_map.events.values.find { |e| e.name == name }
    end

    # stand below the event, face it, start it, and let the game play it out
    def s_talk(name)
      ev = s_event(name)
      return :absent if !ev
      map0 = $game_map.map_id
      $game_player.moveto(ev.x, ev.y + 1); $game_player.turn_up
      $game_map.refresh
      w_run(4, 1) { true }
      ev.start
      f = w_run(1500, 30) do
        ($game_map.map_id != map0 && !$game_temp.player_transferring) ||
          (!$game_system.map_interpreter.running? && !$game_temp.message_window_showing && !$game_temp.player_transferring &&
           !$game_player.moving?)
      end
      return f > 1500 ? :hung : :ok
    end

    def s_check(tag, ok, detail)
      @s_n += 1; @s_ok += 1 if ok
      log("SMOKE #{ok ? 'PASS' : 'FAIL'} #{tag}: #{detail}")
    end

    def s_box(b)
      s_state(b["chapter"])
      dev, plaque = b["cells"][1], b["cells"][0]
      s_goto(b["map"], dev[0], dev[1] + 1)
      id = b["id"].to_sym
      before = PrismfallPuzzles::Box.st(id)[:s].dup
      r = s_talk("Box #{id} plaque")
      s_check("BOX #{id} plaque", r == :ok, "#{r}")
      return if b["family"] == "logic" || b["family"] == "riddle"
      r = s_talk("Box #{id} 0")
      after = PrismfallPuzzles::Box.st(id)[:s].dup
      s_check("BOX #{id} device 0", r == :ok && (after != before || b["family"] == "levers"), "#{before.inspect} -> #{after.inspect}")
      PrismfallPuzzles.reset(:"box_#{id}", false, false)
      party = $player.party.length
      b["solution"].each { |n| s_talk("Box #{id} #{n}") }
      got = b["mon"] ? $player.party.length - party : 0
      s_check("BOX #{id} solved", PrismfallPuzzles::Box.solved?(id) && (!b["mon"] || got == 1),
              "solved=#{PrismfallPuzzles::Box.solved?(id)} mon=#{b['mon'].inspect} party +#{got}")
    end

    def s_gift(e)
      s_state(e["chapter"])
      s_goto(e["map"], e["cell"][0], e["cell"][1] + 1)
      party = $player.party.length
      r = s_talk("EW #{e['name']}")
      got = $player.party.length - party
      s_check("GIFT #{e['id']}", r == :ok && got == 1 && Prismfall::EventMons.status(e["id"].to_sym) == :gifted,
              "#{r} party +#{got} #{$player.party.last&.species} status=#{Prismfall::EventMons.status(e['id'].to_sym).inspect}")
      r = s_talk("EW #{e['name']}")
      s_check("GIFT #{e['id']} closing line", r == :ok && $player.party.length - party == 1, "#{r}: #{Act1.text.to_s[0, 80]}")
    end

    def s_errand(e)
      s_state(e["chapter"])
      tr = Prismfall::Trials
      q = e["id"].to_sym
      s_goto(e["giver_map"], e["giver_cell"][0], e["giver_cell"][1] + 1)
      $bag.remove(e["item"].to_sym, 999) if e["item"]
      r = s_talk("ER #{e['giver']}")
      s_check("ERRAND #{q} accepted", r == :ok && tr.active?(q), "#{r} state=#{tr.state(q).inspect}")
      r = s_talk("ER #{e['giver']}")
      s_check("ERRAND #{q} refused without it", r == :ok && tr.active?(q), "#{r} state=#{tr.state(q).inspect}")
      $bag.add(e["item"].to_sym, e["qty"]) if e["item"]
      m0 = $player.money
      r = s_talk("ER #{e['giver']}")
      s_check("ERRAND #{q} done", r == :ok && tr.done?(q) && $player.money - m0 == e["reward"]["money"],
              "#{r} done=#{tr.done?(q)} paid #{$player.money - m0}")
    end

    def s_cave(a)
      s_state(a["chapter"])
      s_goto(a["host"], a["door"][0], a["door"][1] + 1)
      r = s_talk("OA way in #{a['name']}")
      at = [$game_map.map_id, $game_player.x, $game_player.y]
      s_check("CAVE #{a['id']} way in", r == :ok && at == [a["id"], a["arrive"][0], a["arrive"][1]], "#{r} at #{at.inspect}")
      return if at[0] != a["id"]
      s_quiet
      out = s_event("OA way out")
      return s_check("CAVE #{a['id']} way out", false, "no event") if !out
      $game_player.moveto(out.x, out.y - 1); $game_player.turn_down
      w_run(4, 1) { true }
      $game_player.move_down
      w_run(400, 20) { $game_map.map_id == a["host"] && !$game_temp.player_transferring && !$game_player.moving? }
      at = [$game_map.map_id, $game_player.x, $game_player.y]
      s_check("CAVE #{a['id']} way out", at == [a["host"], a["door"][0], a["door"][1] + 1], "at #{at.inspect}")
      step = [2, 4, 6].any? { |d| $game_player.passable?($game_player.x, $game_player.y, d) }
      s_check("CAVE #{a['id']} can step off", step, "")
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("content smoke boot ok")
      Graphics.transition(0)
      w_names
      Game.start_new
      $map_factory.setup($game_map.map_id)
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      self.auto = true
      @s_n = @s_ok = 0
      $player.party = [Pokemon.new(:MUNCHLAX, 30)]
      boxes = JSON.parse(File.read("#{KIT}/mapgen/puzzles/boxes_plan.json"))["boxes"]
      wave = YAML.load_file("#{KIT}/design/content/event_wave.yaml")["events"]
      errs = YAML.load_file("#{KIT}/design/content/errands.yaml")["errands"]
      areas = YAML.load_file("#{KIT}/design/content/optional_areas.yaml")["areas"]
      picks = [
        [:box, boxes.find { |b| b["family"] == "toggle" && b["mon"] }], [:box, boxes.find { |b| b["family"] == "dials" && b["chapter"] > 8 }],
        [:box, boxes.find { |b| b["family"] == "riddle" }],
        [:gift, wave.find { |e| e["kind"] == "gift" }], [:gift, wave.find { |e| e["kind"] == "gift" && e["chapter"] >= 12 }],
        [:errand, errs.find { |e| e["kind"] == "fetch" }], [:errand, errs.find { |e| e["kind"] == "fetch" && e["chapter"] >= 14 }],
        [:cave, areas.first], [:cave, areas.find { |a| a["chapter"] == 14 }], [:cave, areas.last]
      ]
      picks.each do |kind, x|
        next if !x
        begin
          send("s_#{kind}", x)
        rescue StandardError => e
          s_check("#{kind.upcase} #{x['id']}", false, "RAISED #{e.class}: #{e.message.to_s[0, 160]} | #{(e.backtrace || []).first(2).join(' | ')}")
          $game_system.map_interpreter.setup(nil, 0) rescue nil
        end
      end
      log("RESULT SMOKE #{@s_ok}/#{@s_n} passed")
      w_run(30, 30) { true }
      log("done")
    end
  end
end
