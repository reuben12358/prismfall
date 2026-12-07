#===============================================================================
# Ch16 "Clear Air" in the real engine, dev tool (mapgen/layouts/story_ch16.py on Gemini's maps and the rooms of
# story_places_ch16.py). ONE continuous walk from Chapter 15's end (/home/claude/prismfall_chain/ch15_end.rxdata,
# written by ch15/010's walk: the Hush's far edge on 808, CH15_STEP 12, STORY_CHAPTER 16): every step of CH16_STEP
# (V137) through events on the maps, every map change through a warp, a door or an edge the player walks onto, or a
# transfer a map event makes; nothing set by hand. Battles are auto-won by the harness.
#   PART 1 (what story_ch16.py has built so far): 808 -> the north trail -> 801 the Slag Mesa -> 811 the Smokestack
#   Parade -> 400 Cogsworth: the Citadel's gate (shut) -> the main plaza: the Unity Rally by itself (-> 1) -> the
#   Workers' Canteen (407): Rook, off-camera (:ch16_rook; -> 2), Varoom "Lugnut" -> the Citadel (410) -> Gym 15 on
#   the layout's own proof routes (cogsworth_gym.py prove_411_bfs / prove_412_bfs): 411 valve A, B, C, A, the
#   time-clock twice, over G6; 412 valve X, the south clock, a crate into P2, valve Y, the mid clock, a crate into P4
#   -> 413 Magnus (auto-won; badge 15, TM91; -> 3) -> the lift, 410, 400 -> the bathysphere works (Dive).
#   PART 2: 400 -> 403 (Rook's two rules) -> the bulkhead -> 404 the tag double with Rook (auto-won; -> 4) -> 405 the
#   blueprint (S144; -> 5) -> 406 Zekrom (auto-won; S145; -> 6), Overtime's timed prompts answered "Stay." then "Go."
#   (Prismfall::TimedPrompt.answers) -> the bulkhead -> 405 Magnus (:ch16_magnus; -> 7) -> out to 400 (or Sallow's dock).
#   PART 3: Operation Clear Air by itself (S146; -> 8) -> the swap -> 223 Wenlow's rounds -> six walking patients, four
#   Sweetrot patients covered, 220 Officers Grane and Tull (auto-won) -> 223 the doorway by itself, the shot, the PC
#   back -> the aftermath (409, or 363 with CORVIN_FREED; -> 9) -> 400 the supply-lift (-> 10, STORY_CHAPTER 17) -> 830.
#   Writes ch16_mid_vault.rxdata after part 2 and ch16_end.rxdata at the close.
#   CH16_RESUME=1 starts from ch16_mid_gym, CH16_RESUME=2 from ch16_mid_vault (later sittings of this same walk; the log says so).
# Choices: CH16_ROOK (default 1 :hold; 0 :leak_now), CH16_MAGNUS (default 1 :conscience; 0 :expose).
# Frames only with CH16_SHOTS=1 (every CH16_EVERY-th, default 120); delete frames/ch16_story* after. RESULT lines in
# demo.log ("RESULT step a -> b on map M (event E)" for every change of CH16_STEP); a failed stage stops (FAIL).
#   python3 -I mapgen/export_tilesets_rxdata.py
#   cp maps_out/Data/Map*.rxdata maps_out/Data/system_prismfall.txt "$RUN/game/Data/"
#   RUN_TIMEOUT=2400 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch16/010_Ch16StoryCapture.rb --plan ch16story
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch16story")
  module Ch16Cap
    @choices = (ENV["CH16_CHOICES"] || "0").split(",").map(&:to_i)
    @battles = []
    @picks = []           # a step's own prompt answers (gym levers); when empty, the next of @choices
    @gym = false
    @mute = false         # a gym device is being used: USE is pressed only for a message box (one use, not three)
    @visited = []         # maps the player has been on since the last c16_travel hop began
    @travel = false       # walking: USE only for message boxes and battles
    CHAIN_DIR = "/home/claude/prismfall_chain"
    @said = []            # the first words of every message box shown (boxes run their own loop: a frame count can't see them)
    class << self; attr_accessor :choices, :battles, :picks, :gym, :mute, :visited, :travel, :free_touch, :said; end
  end
  class << DemoRun
    alias c16_log0 log unless method_defined?(:c16_log0)
    def log(msg); c16_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    def c16_shots_on
      return if ENV["CH16_SHOTS"] != "1"
      if !@c16_dir
        record("ch16_story"); @c16_dir = @rec
      else
        @rec = @c16_dir                                  # resume without starting the count again
      end
    end
    def c16_shots_off; @rec = nil; end

    def c16_run(limit, min = 30)
      f = 0
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        break if f > limit
        break if f > min && yield
      end
      return f
    end

    def c16_idle?; return !c16_busy?; end

    def c16_fail(msg)
      log("FAIL #{msg}")
      self.auto = false
      stop
      log("done")
      exit
    end

    def c16_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting) || $game_player.instance_variable_get(:@bumping)
    end

    C16_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    # the first step toward (tx, ty) itself (exact: true) or a tile next to it, round every event that blocks;
    # 0 = there already, nil = no way
    def c16_route(tx, ty, exact)
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.x == tx && e.y == ty && !exact
        next if e.through || (e.character_name.to_s == "" && e.tile_id.to_i == 0)
        blocked[[e.x, e.y]] = true
      end
      start = [$game_player.x, $game_player.y]
      goal = exact ? ->(c) { c == [tx, ty] } : ->(c) { (c[0] - tx).abs + (c[1] - ty).abs == 1 }
      return 0 if goal.call(start)
      first = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C16_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if first.key?(n) || blocked[n] || !$game_player.passable?(c[0], c[1], d)
          first[n] = first[c] || d
          return first[n] if goal.call(n)
          q << n
        end
      end
      return nil
    end

    # walk next to (tx, ty) and use it (:use) or walk into it (:touch); with face: stand on (sx, sy) = face's square
    # first (a boulder pushed from one side) -> [ok, frames]
    def c16_walk(tx, ty, how = :use, picks = [], limit = 6000, from: nil)
      map0 = $game_map.map_id
      f = 0; stuck = 0; acting = false; seen = false
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return [false, f] if f > limit
        busy = c16_busy?
        seen = true if busy && acting
        next if busy
        if $game_map.map_id != map0                      # the event started on arrival (the USE press) and moved us on
          Ch16Cap.mute = false
          return [true, f]
        end
        if acting
          next if !seen && f < limit - 1 && (@c16_wait = (@c16_wait || 0) + 1) < (Ch16Cap.mute ? 12 : 120)
          @c16_wait = 0
          Ch16Cap.mute = false
          return [true, f]
        end
        d = from ? c16_route(from[0], from[1], true) : c16_route(tx, ty, false)
        if d.nil?
          stuck += 1
          return [false, f] if stuck > 90
          next
        end
        stuck = 0
        if d == 0
          dx, dy = tx - $game_player.x, ty - $game_player.y
          dir = (dx > 0) ? 6 : (dx < 0) ? 4 : (dy > 0) ? 2 : 8
          Ch16Cap.picks = picks.dup
          acting = true
          @c16_wait = 0
          if how == :touch
            $game_player.move_generic(dir)
          else
            $game_player.turn_generic(dir)
            if Ch16Cap.gym                               # mirrors, boulders, levers: exactly one use
              Ch16Cap.mute = true
              $game_player.check_event_trigger_there([0, 1, 2])
            end
          end
          next
        end
        $game_player.move_generic(d)
      end
    end

    def c16_state
      return "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} CH16_STEP=#{$game_variables[137]} " \
             "S144=#{$game_switches[144]} S145=#{$game_switches[145]} S146=#{$game_switches[146]} V102=#{$game_variables[102]}"
    end

    def c16_step(label, map, tx, ty, how, picks = [], want = nil, from: nil)
      c16_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      ok, f = c16_walk(tx, ty, how, picks, from: from)
      log("RESULT #{label}: ok=#{ok} #{c16_state} frames=#{f}")
      c16_fail("#{label} did not finish") if !ok
      c16_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    def c16_wait_step(n, label, limit = 9000)
      f = c16_run(limit) { $game_variables[137] >= n && c16_idle? }
      log("RESULT #{label}: #{c16_state} frames=#{f}")
      c16_fail("#{label} never reached CH16_STEP #{n}") if $game_variables[137] < n
    end

    def c16_settle(limit = 4000)
      c16_run(limit, 20) { c16_idle? && !$game_map.events.values.any?(&:starting) }
    end

    def c16_names
      File.foreach("Data/system_prismfall.txt") do |l|
        next if l.start_with?("#")
        kind, id, name = l.chomp.split("\t", 3)
        next if !name
        list = (kind == "S") ? $data_system.switches : $data_system.variables
        list[id.to_i] = name if list[id.to_i].to_s.empty?
      end
    rescue StandardError => e
      log("names: #{e.message}")
    end

    def c16_selfsw(name, ch = "A")
      ev = $game_map.events.values.find { |e| e.name == name }
      return nil if !ev
      return $game_self_switches[[$game_map.map_id, ev.id, ch]]
    end

    def c16_solid
      blocked = {}
      $game_map.events.each_value do |e|
        next if Ch16Cap.free_touch && e.through             # inside the gym: plates, ghost-wall mist and bridges are walked on
        next if e.through && e.trigger != 1 && e.trigger != 2
        blocked[[e.x, e.y]] = true if e.character_name.to_s != "" || e.trigger == 1 || e.trigger == 2
      end
      return blocked
    end

    def c16_can_step?(x, y, d)
      return $game_player.can_move_from_coordinate?(x, y, d) if $game_player.respond_to?(:can_move_from_coordinate?)
      return $game_player.passable?(x, y, d)
    end

    # steps to a tile next to one of `targets` (or onto it with exact: true) and the last facing; nil = no way
    def c16_plan(targets, exact = false)
      blocked = c16_solid
      goal = {}
      targets.each do |tx, ty|
        if exact
          goal[[tx, ty]] = nil
        else
          C16_DIRS.each { |d, (dx, dy)| goal[[tx - dx, ty - dy]] ||= d }
        end
        blocked.delete([tx, ty])
      end
      start = [$game_player.x, $game_player.y]
      return [[], goal[start]] if goal.key?(start)
      prev = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C16_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if prev.key?(n) || !$game_map.valid?(n[0], n[1]) || blocked[n]
          next if !c16_can_step?(c[0], c[1], d)
          next if !$PokemonGlobal.surfing && ($game_map.terrain_tag(n[0], n[1]).can_surf rescue false)   # on foot: no Surf prompts
          prev[n] = [c, d]
          if goal.key?(n)
            dirs = []
            k = n
            while prev[k]
              k, dd = prev[k]
              dirs.unshift(dd)
            end
            return [dirs, goal[n]]
          end
          q << n
        end
      end
      return nil
    end

    def c16_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      f = 0; replans = 0
      loop do
        f += c16_run(40000, 1) { c16_idle? }
        return [false, f] if f > limit
        return [true, f] if $game_map.map_id != map0
        plan = c16_plan(targets, exact)
        if plan.nil?
          replans += 1
          return [false, f] if replans > 20
          f += c16_run(30, 30) { true }
          next
        end
        dirs, face = plan
        moved_all = true
        dirs.each do |d|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += c16_run(40000, 1) { c16_idle? }
          return [true, f] if $game_map.map_id != map0
          if $game_player.x == x0 && $game_player.y == y0
            moved_all = false
            break
          end
        end
        if !moved_all
          replans += 1
          return [false, f] if replans > 20
          next
        end
        return [true, f] if exact || face.nil?
        if how == :touch then $game_player.move_generic(face) else $game_player.turn_generic(face); c16_run(6, 6) { true }; $game_player.instance_variable_set(:@c16_use, true) end
        f += c16_run(60, 8) { c16_busy? }
        f += c16_run(limit, 1) { c16_idle? }
        return [true, f]
      end
    end

    def c16_warps_to(target)
      $game_map.events.values.select do |e|
        list = e.list rescue nil
        next false if !list
        list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == target) ||
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{target}\b/)
        end
      end
    end

    def c16_travel(maps, label = nil)
      maps.each do |m|
        next if $game_map.map_id == m
        from = $game_map.map_id
        ws = c16_warps_to(m)
        c16_fail("#{label || 'travel'}: no exit from #{from} to #{m}") if ws.empty?
        Ch16Cap.travel = true
        Ch16Cap.visited = []
        ok, f = c16_go(ws.map { |e| [e.x, e.y] }, :touch, 40000)
        Ch16Cap.travel = false
        c16_run(900, 5) { Ch16Cap.visited.include?(m) && !$game_temp.player_transferring }
        log("RESULT walk #{from} -> #{m}: ok=#{ok} #{c16_state} via=#{Ch16Cap.visited.inspect} battles=#{Ch16Cap.battles.length} frames=#{f}")
        c16_fail("#{label || 'travel'}: stuck on #{from}, not on #{m}") if !Ch16Cap.visited.include?(m)
        break if $game_map.map_id != m
        c16_run(20000, 20) { c16_idle? }
      end
    end

    def c16_chain_save(name)
      Dir.mkdir(Ch16Cap::CHAIN_DIR) if !Dir.exist?(Ch16Cap::CHAIN_DIR)
      Game.save("#{Ch16Cap::CHAIN_DIR}/#{name}.rxdata", safe: true)
      log("RESULT chain saved #{Ch16Cap::CHAIN_DIR}/#{name}.rxdata: #{c16_state}")
    end

    def c16_chain_load(name)
      path = "#{Ch16Cap::CHAIN_DIR}/#{name}.rxdata"
      return false if !File.exist?(path)
      SaveData.mark_values_as_unloaded
      Game.load(SaveData.read_from_file(path))
      c16_names
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT start: loaded #{path}: badges=#{$player.badge_count} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c16_state}")
      return true
    end


    # a use / touch through the travelling walker (touch tiles and warps on the way are walked round)
    def c16_do(label, map, targets, how = :use, want: nil, limit: 20000, picks: [])
      c16_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch16Cap.picks = picks.dup
      Ch16Cap.travel = true
      ok, f = c16_go(targets, how, limit)
      Ch16Cap.travel = false
      f += c16_settle(20000)
      log("RESULT #{label}: ok=#{ok} #{c16_state} frames=#{f}")
      c16_fail("#{label} did not finish") if !ok
      c16_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # off the map's edge (8 north, 2 south, 4 west, 6 east) onto the connected map
    def c16_edge(dir, want, label = nil)
      from = $game_map.map_id
      w, h = $game_map.width, $game_map.height
      cells = case dir
              when 8 then (0...w).map { |x| [x, 0] }
              when 2 then (0...w).map { |x| [x, h - 1] }
              when 4 then (0...h).map { |y| [0, y] }
              else        (0...h).map { |y| [w - 1, y] }
              end
      cells = cells.select { |x, y| c16_can_step?(x, y, dir) }
      c16_fail("#{label || 'edge'}: no way off map #{from} (dir #{dir})") if cells.empty?
      Ch16Cap.travel = true
      Ch16Cap.visited = []
      ok, f = c16_go(cells, :touch, 40000, exact: true)
      if ok && $game_map.map_id == from
        $game_player.move_generic(dir)
        f += c16_run(900, 5) { $game_map.map_id != from && c16_idle? }
      end
      Ch16Cap.travel = false
      f += c16_settle(20000)
      log("RESULT walk #{from} -> #{want} (the map's edge): ok=#{ok} #{c16_state} battles=#{Ch16Cap.battles.length} frames=#{f}")
      c16_fail("#{label || 'edge'}: on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    def c16_scene(name, label, limit = 9000)
      f = c16_run(limit) { c16_selfsw(name) && c16_idle? }
      log("RESULT #{label}: selfA=#{c16_selfsw(name).inspect} #{c16_state} frames=#{f}")
      c16_fail("#{label} did not play") if !c16_selfsw(name)
    end

    def c16_place(map, x, y, dir)                          # a CH16_FROM start only
      $game_map.setup(map)
      $game_player.moveto(x, y)
      $game_player.instance_variable_set(:@direction, dir)
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
    end

    def c16_ev(name)
      e = $game_map.events.values.find { |v| v.name == name }
      c16_fail("no event #{name.inspect} on map #{$game_map.map_id}") if !e
      return [e.x, e.y]
    end

    def c16_evs(prefix)
      out = $game_map.events.values.select { |v| v.name.start_with?(prefix) }.map { |v| [v.x, v.y] }
      c16_fail("no event #{prefix.inspect}* on map #{$game_map.map_id}") if out.empty?
      return out
    end

    # stand on `from`, face `target` (the next square), use it exactly once (a pew, a bell)
    def c16_use_from(label, map, from, target, picks = [], want: nil)
      c16_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch16Cap.travel = true
      ok, f = c16_go([from], :use, 20000, exact: true)
      if ok && $game_map.map_id == map
        dx, dy = target[0] - $game_player.x, target[1] - $game_player.y
        ok = (dx.abs + dy.abs == 1)
        if ok
          Ch16Cap.picks = picks.dup
          $game_player.turn_generic((dx > 0) ? 6 : (dx < 0) ? 4 : (dy > 0) ? 2 : 8)
          c16_run(6, 6) { true }
          $game_player.check_event_trigger_there([0, 1, 2])
          f += c16_run(60, 8) { c16_busy? }
          f += c16_settle(20000)
        end
      end
      Ch16Cap.travel = false
      log("RESULT #{label}: ok=#{ok} #{c16_state} frames=#{f}")
      c16_fail("#{label} did not finish") if !ok
      c16_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # walk onto one of the squares (a touch tile, a plate, a doorway, a room)
    def c16_onto(label, map, cells, want: nil, picks: [])
      c16_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch16Cap.picks = picks.dup
      Ch16Cap.travel = true
      ok, f = c16_go(cells, :touch, 20000, exact: true)
      Ch16Cap.travel = false
      f += c16_settle(20000)
      log("RESULT #{label}: ok=#{ok} #{c16_state} frames=#{f}")
      c16_fail("#{label} did not finish") if !ok
      c16_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # the named event, used or walked into as its page asks
    def c16_poke(label, map, name, want: nil, picks: [])
      c16_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      e = $game_map.events.values.find { |v| v.name == name }
      c16_fail("no event #{name.inspect} on map #{map}") if !e
      c16_do(label, map, [[e.x, e.y]], (e.trigger == 0) ? :use : :touch, want: want, picks: picks)
    end

    def c16_until(label, limit = 60000)
      f = c16_run(limit) { yield && c16_idle? }
      ok = yield ? true : false
      log("RESULT #{label}: ok=#{ok} #{c16_state} frames=#{f}")
      c16_fail("#{label}: not reached") if !ok
    end

    def c16_gym_state(label)
      log("RESULT #{label}: A=#{$game_switches[375]} B=#{$game_switches[376]} C=#{$game_switches[377]} beat411=#{$game_variables[375]} " \
          "X=#{$game_switches[475]} Y=#{$game_switches[476]} beat412=#{$game_variables[376]} P2jam=#{$game_switches[477]} P4jam=#{$game_switches[379]} #{c16_state}")
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("ch16 story capture boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c16_names
      t0 = System.uptime
      self.every = (ENV["CH16_EVERY"] || "120").to_i
      resumed = false
      at_vault = false
      if ENV["CH16_RESUME"].to_s == "2" && c16_chain_load("ch16_mid_vault")
        # a third sitting: the save this same walk wrote in the wrecked vault (CH16_STEP 7); the log says so
        resumed = true
        at_vault = true
        log("RESULT resumed from ch16_mid_vault, written earlier by this same walk (ch15_end -> ch16_mid_gym -> here)")
      elsif ENV["CH16_RESUME"].to_s == "1" && c16_chain_load("ch16_mid_gym")
        # a second sitting: the save this same walk wrote outside the bathysphere works (CH16_STEP 3), from ch15_end
        resumed = true
        log("RESULT resumed from ch16_mid_gym, written earlier by this same walk from ch15_end")
      else
        c16_fail("no save ch15_end in #{Ch16Cap::CHAIN_DIR} (the Ch15 walk writes it)") if !c16_chain_load("ch15_end")
        c16_fail("ch15_end is not Chapter 16's start: #{c16_state}") if $game_variables[102] != 16 || $game_variables[137] != 0
      end
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      self.auto = true
      c16_shots_on
      c16_run(40, 40) { true }
      if ENV["CH16_PROBE"].to_s == "gate"                     # a diagnostic, NOT the chain: the player is PLACED below the gate
        c16_place(400, 44, 19, 8)
        c16_run(30, 30) { true }
        log("PROBE gate (placed by hand, not the chain): #{c16_state} can_up=#{$game_player.can_move_in_direction?(8)} " \
            "events at step=#{$game_map.events.values.select { |e| e.x == 44 && e.y == 18 }.map { |e| [e.id, e.name, e.through, e.trigger, e.list.length] }.inspect}")
        $game_player.move_generic(8)
        40.times do |i|
          Graphics.update; Input.update; $scene.update
          log("PROBE f=#{i} pos=#{$game_player.x},#{$game_player.y} moving=#{$game_player.moving?} run=#{$game_system.map_interpreter.running?} " \
              "msg=#{$game_temp.message_window_showing} bump=#{$game_player.instance_variable_get(:@bumping).inspect}") if i % 4 == 0
        end
        f = c16_run(4000, 8) { c16_idle? }
        log("PROBE end pos=#{$game_player.x},#{$game_player.y} frames=#{f}")
        self.auto = false; stop; log("done"); return
      end
      if !resumed
      # --- the Hush's far edge: north by the trail, the Slag Mesa, the Smokestack Parade, Cogsworth
      c16_travel([801, 811, 400], "the Slag Road")
      c16_settle
      log("RESULT the Slag Road: battles=#{Ch16Cap.battles.inspect}")
      # --- the Citadel first: the step before its door sends you back
      gx, gy = c16_ev("Citadel gate (shut)")
      c16_onto("below the Citadel's gate", 400, [[gx, gy + 1]])
      $game_player.move_generic(8)                                  # onto the step: the gateman speaks, you are sent back
      n = Ch16Cap.said.length
      f = c16_run(40000, 8) { c16_idle? }
      log("RESULT the Citadel's gate, shut: pos=#{$game_player.x},#{$game_player.y} (the step is #{gx},#{gy}) said=#{Ch16Cap.said[n..-1].inspect} frames=#{f}")
      c16_fail("the Citadel's gate let you stand on its step") if [$game_player.x, $game_player.y] != [gx, gy + 1] || Ch16Cap.said.length == n
      # --- the main plaza: the rally starts by itself
      c16_onto("the main plaza", 400, [[44, 35]])
      c16_until("the Unity Rally (-> 1)") { $game_variables[137] >= 1 }
      c16_settle
      # --- the canteen: the back table, Rook, off-camera; the mechanic's Varoom
      c16_poke("the Workers' Canteen door", 400, "Workers' Canteen Door", want: 407)
      c16_onto("the back table", 407, [[16, 6]])
      c16_until("Rook, off-camera (-> 2)") { $game_variables[137] >= 2 }
      c16_settle
      log("RESULT :ch16_rook = #{pf_choice(:ch16_rook).inspect}")
      c16_poke("the Nadir mechanic", 407, "Nadir mechanic")
      log("RESULT Lugnut: #{$player.party.find { |pk| pk.species == :VAROOM }&.name.inspect} " \
          "(party #{$player.party.length}, boxes hold a Varoom: #{($PokemonStorage.boxes.any? { |b| b.pokemon.any? { |pk| pk && pk.species == :VAROOM } } rescue '?')})")
      c16_travel([400], "out of the canteen")
      c16_settle
      # --- Gym 15: the Citadel, the Gear-Bridge Assembly, the Crane and Press Bay
      c16_travel([410, 411], "the Citadel, the gatehouse")
      c16_settle
      Ch16Cap.free_touch = true
      Ch16Cap.mute = true                                      # a device is used once: USE only for its message boxes
      n0 = Ch16Cap.battles.length
      c16_poke("411 valve A on (over G1)", 411, "Steam-Valve A")
      c16_poke("411 valve B on (over G2)", 411, "Steam-Valve B")
      c16_poke("411 valve C on (over G4)", 411, "Steam-Valve C")
      c16_poke("411 valve A off (over G5 and G1)", 411, "Steam-Valve A")
      2.times { |i| c16_poke("411 the time-clock, punch #{i + 1} (over G1 and G3)", 411, "Tolerance Time-Clock 411") }
      c16_gym_state("411 set")
      c16_travel([412], "over G6")
      c16_settle
      c16_poke("412 valve X on", 412, "Conveyor Valve X")
      c16_poke("412 the south clock: beat 1", 412, "Time-Clock South 412")
      c16_poke("412 the crane: a crate into P2", 412, "Crane Console South", picks: [0])
      c16_poke("412 valve Y on (over segment 1)", 412, "Conveyor Valve Y")
      c16_poke("412 the mid clock: beat 2", 412, "Time-Clock Mid 412")
      c16_poke("412 the relay: a crate into P4", 412, "Crane Relay Mid", picks: [1])
      c16_gym_state("412 set")
      c16_travel([413], "over segment 2")
      c16_settle
      Ch16Cap.free_touch = false
      Ch16Cap.mute = false
      log("RESULT Gym 15 rooms: battles=#{Ch16Cap.battles[n0..-1].inspect}")
      # --- Magnus
      n0 = Ch16Cap.battles.length
      c16_poke("Magnus", 413, "Warden Magnus")
      c16_until("Gym 15 (-> 3)") { $game_variables[137] >= 3 }
      c16_settle
      log("RESULT Gym 15: badges=#{$player.badge_count} badge15=#{$player.badges[14].inspect} TM91=#{$bag.has?(:TM91)} battles=#{Ch16Cap.battles[n0..-1].inspect}")
      c16_fail("Gym 15: no badge") if !$player.badges[14]
      # --- out by the lift; the bathysphere works
      c16_travel([410, 400], "the turbine lift, the Citadel doors")
      c16_settle
      c16_poke("the bathysphere works", 400, "Bathysphere Master")
      log("RESULT Dive: HM06=#{$bag.has?(:HM06)}")
      log("RESULT part 1 close: #{c16_state} secs=#{(System.uptime - t0).round(1)} battles=#{Ch16Cap.battles.length}")
      c16_chain_save("ch16_mid_gym")
      end
      if !at_vault
      # --- PART 2. Strade Works by night: Rook's two rules inside the gate, the foundry floor, the bulkhead
      c16_travel([403], "Strade Works' door")
      c16_until("Rook's two rules") { pfm?(:c16_rules) }
      c16_settle
      n0 = Ch16Cap.battles.length
      c16_travel([404], "the foundry floor, the bulkhead")
      c16_settle
      log("RESULT the night shift: battles=#{Ch16Cap.battles[n0..-1].inspect}")
      # --- the casting floor: Marchetti and Quent, Rook beside you
      n0 = Ch16Cap.battles.length
      c16_onto("the casting floor", 404, [[15, 9]])
      c16_until("the tag double (-> 4)") { $game_variables[137] >= 4 }
      c16_settle
      log("RESULT the tag double: battles=#{Ch16Cap.battles[n0..-1].inspect} partner still registered=#{($PokemonGlobal.partner ? true : false)} " \
          "MARCHETTI_TURNED=#{(pf_flag(:MARCHETTI_TURNED) rescue nil).inspect}")
      # --- the drafting vault: the one blueprint
      c16_travel([405], "the stair to the vault")
      c16_settle
      c16_onto("the long table", 405, [[12, 10]])
      c16_until("the blueprints (-> 5)") { $game_variables[137] >= 5 }
      c16_settle
      log("RESULT the blueprints: S144=#{$game_switches[144]} ARBITER BLUEPRINTS=#{pfm_has?(:ARBITERBLUEPRINTS)}")
      # --- the engine core: Zekrom; Overtime (stay once, then go); the bulkhead; Magnus by himself
      c16_travel([406], "the Engine Core door")
      c16_settle
      Prismfall::TimedPrompt.answers = ["Stay.", "Go."]            # the timed prompts: one more page, then out
      n0 = Ch16Cap.battles.length
      c16_onto("the cage", 406, [[10, 13]])
      c16_until("Zekrom (-> 6), Overtime, the bulkhead, Magnus (-> 7)", 120000) { $game_variables[137] >= 7 }
      c16_settle
      log("RESULT the core: battles=#{Ch16Cap.battles[n0..-1].inspect} :ch16_zekrom=#{pf_choice(:ch16_zekrom).inspect} S145=#{$game_switches[145]} " \
          "caught=#{$player.party.any? { |pk| pk.species == :ZEKROM }} timed answers left=#{Prismfall::TimedPrompt.answers.inspect} " \
          "ledger=#{Prismfall::Ledger.game_overs_found.inspect} :ch16_magnus=#{pf_choice(:ch16_magnus).inspect}")
      log("RESULT part 2 close: #{c16_state} weather=#{$game_screen.weather_type.inspect} secs=#{(System.uptime - t0).round(1)} battles=#{Ch16Cap.battles.length}")
      c16_chain_save("ch16_mid_vault") if pf_choice(:ch16_magnus) != :expose   # in the vault (on :expose the scene has already left for the dock)
      end
      # --- PART 3. Operation Clear Air by itself on the plaza; the black, the card, Wenlow
      own = $player.party.map { |pk| "#{pk.species}#{pk.level}" }
      if pf_choice(:ch16_magnus) == :expose
        c16_until("Sallow's dock, before dawn") { pfm?(:c16_sallow_done) }
      else
        c16_travel([404, 403, 400], "out of Strade Works")      # Clear Air starts by itself the moment you are outside
      end
      c16_until("Operation Clear Air (-> 8), the swap", 90000) { $game_variables[137] >= 8 && $game_map.map_id == 223 && pf_interlude?(4) }
      c16_until("Wenlow's rounds, the radio") { c16_selfsw("Clear Air (rounds)") }
      c16_settle
      log("RESULT Interlude IV: S146=#{$game_switches[146]} V119=#{$game_variables[119]} charset=#{$game_player.character_name} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} CORVIN_FREED=#{(pf_flag(:CORVIN_FREED) rescue nil).inspect}")
      # --- the three tasks: the walking patients, the Quiet Ward, the two officers on the walk
      6.times { |i| c16_poke("walking patient #{i + 1}", 223, "Walking patient #{i + 1}") }
      4.times { |i| c16_poke("Sweetrot patient #{i + 1}, covered", 223, "Sweetrot patient #{i + 1}") }
      log("RESULT tasks in the Infirmary: walked=#{pfm_count(:il4_walked)} hidden=#{pfm_count(:il4_hidden)}")
      n0 = Ch16Cap.battles.length
      c16_travel([220], "out onto the stilt-walks")
      c16_settle
      c16_poke("Officer Grane", 220, "Officer Grane")
      c16_poke("Officer Tull", 220, "Officer Tull")
      log("RESULT the officers: battles=#{Ch16Cap.battles[n0..-1].inspect} count=#{pfm_count(:il4_officers)}")
      c16_fail("Interlude IV: a task is not done") if pfm_count(:il4_walked) < 6 || pfm_count(:il4_hidden) < 4 || pfm_count(:il4_officers) < 2
      # --- back inside: the doorway by itself; the aftermath; dawn
      c16_travel([223], "back into the Infirmary")
      c16_until("the Ward doorway, the shot, the aftermath (-> 9)", 120000) { $game_variables[137] >= 9 }   # (it all plays by itself from the door)
      back = $player.party.map { |pk| "#{pk.species}#{pk.level}" }
      log("RESULT after the interlude: V119=#{$game_variables[119]} charset=#{$game_player.character_name} party=#{back.join(',')} " \
          "same party as before=#{back == own} said last=#{Ch16Cap.said.last(3).inspect}")
      c16_fail("the PC's party did not come back") if back != own
      c16_until("the supply-lift (-> 10), Midstair", 60000) { $game_variables[137] >= 10 && $game_map.map_id == 830 }
      c16_settle(6000)
      log("RESULT chapter close: #{c16_state} STORY_CHAPTER=#{$game_variables[102]} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} tone=#{($game_screen.tone.red rescue nil).inspect} " \
          "secs=#{(System.uptime - t0).round(1)} battles=#{Ch16Cap.battles.length}")
      c16_fail("the lift: STORY_CHAPTER is not 17") if $game_variables[102] != 17
      c16_chain_save("ch16_end")
      c16_run(60, 60) { true }
      self.auto = false
      stop
      log("done")
    end
  end
  # every change of CH16_STEP as it happens (which map, which event); a heartbeat every 600 frames
  module Graphics
    @c16_tick = 0
    @c16_step = nil
    class << self
      alias c16_update update unless method_defined?(:c16_update)
      def update
        c16_update
        @c16_tick += 1
        Ch16Cap.visited << $game_map.map_id if $game_map && Ch16Cap.visited.last != $game_map.map_id
        if $game_variables && DemoRun.started && $game_variables[137] != @c16_step
          DemoRun.log("RESULT step #{@c16_step.inspect} -> #{$game_variables[137]} on map #{$game_map&.map_id} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c16_step.nil?
          @c16_step = $game_variables[137]
        end
        return if @c16_tick % 600 != 0 || !DemoRun.started
        it = $game_system.map_interpreter
        DemoRun.log("tick #{@c16_tick} map=#{$game_map&.map_id} pos=#{$game_player&.x},#{$game_player&.y} run=#{it.running?} " \
                    "ev=#{it.instance_variable_get(:@event_id)} idx=#{it.instance_variable_get(:@index)} msg=#{$game_temp.message_window_showing} " \
                    "battle=#{$game_temp.in_battle} forcing=#{$game_player.move_route_forcing} moving=#{$game_player.moving?}") rescue nil
      end
    end
  end
  module Input
    class << self
      alias c16_trigger? trigger? unless method_defined?(:c16_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto       # one press every 45 frames, used up by the first caller
          if $game_player && $game_player.instance_variable_get(:@c16_use)
            $game_player.instance_variable_set(:@c16_use, false)
            @c16_used = DemoRun.frame
            return true
          end
          return false if Ch16Cap.travel && !$game_temp.message_window_showing && !$game_temp.in_battle
          return false if Ch16Cap.mute && !$game_temp.message_window_showing && !$game_temp.in_battle
          return false if DemoRun.frame % 45 != 0 || @c16_used == DemoRun.frame
          @c16_used = DemoRun.frame
          return true
        end
        return c16_trigger?(button)
      end
    end
  end
  alias c16_pbMessage pbMessage unless defined?(c16_pbMessage)
  def pbMessage(message, commands = nil, cmdIfCancel = 0, skin = nil, defaultCmd = 0, &block)
    Ch16Cap.said << message.to_s.gsub(/\\[A-Za-z]+\[[^\]]*\]/, "")[0, 70] if DemoRun.auto
    return c16_pbMessage(message, commands, cmdIfCancel, skin, defaultCmd, &block)
  end
  public :pbMessage
  alias c16_pbShowCommands pbShowCommands unless defined?(c16_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      pick = if commands.include?("Leak it now.") then (ENV["CH16_ROOK"] || "1").to_i                 # :hold
             elsif commands.include?("Expose him.") then (ENV["CH16_MAGNUS"] || "1").to_i               # :conscience
             elsif commands.include?("Stay.") then Ch16Cap.picks.shift || 1                             # Go.
             else Ch16Cap.picks.shift || 0
             end
      pick = [[pick, 0].max, commands.length - 1].min
      DemoRun.log("choice #{pick}: #{commands[pick]}")
      20.times { Graphics.update }
      return pick
    end
    return c16_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c16_pbCommandPhase pbCommandPhase unless method_defined?(:c16_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}/#{t.version rescue '?'}" }
        names += (@player || [])[1..-1].to_a.map { |t| "ally #{t.trainer_type}/#{t.name}" } rescue nil
        names = ["wild #{(pbParty(1).map { |pk| "#{pk.species} #{pk.level}" }.join(' + ') rescue '?')}"] if names.empty?
        DemoRun.log("battle vs #{names.join(' + ')}")
        Ch16Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c16_pbCommandPhase
    end
  end
end
