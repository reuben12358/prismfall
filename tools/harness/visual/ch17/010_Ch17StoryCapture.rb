#===============================================================================
# Ch17 "Underveil" in the real engine, dev tool (mapgen/layouts/story_ch17.py and the second barricade of
# story_gameovers.py, on Gemini's maps). ONE continuous walk from Chapter 16's end
# (/home/claude/prismfall_chain/ch16_end.rxdata, written by ch16/010's walk: Midstair (15, 4), CH16_STEP 10,
# STORY_CHAPTER 17): every step of CH17_STEP (V138) through events on the maps, every map change through a warp, a
# door or an edge the player walks onto, or a transfer a map event makes; nothing set by hand. Battles are auto-won
# by the harness (Reuben, 2026-12-04: skip the battles, check that the game flows).
#   STRETCH A (what story_ch17.py has built so far): 830 Rook's goodbye by itself -> the west catwalk -> 820 the
#   Hanging Stair -> 821 the Drownings -> 420 the Lantern Tiers: the gatehouse turns you back -> the first barricade
#   by itself (the tag double with Mother Gutter, auto-won; S960) -> the gatehouse -> 425: the standoff, "Stay back.",
#   the bell (-> 1) -> 420 -> 423 the Moon Market: Nyx at the stall (-> 2) -> the steps: independence (-> 3; S149,
#   V111 = 3). Writes ch17_mid_independence.rxdata.
# Frames only with CH17_SHOTS=1 (every CH17_EVERY-th, default 120); delete frames/ch17_story* after. RESULT lines in
# demo.log ("RESULT step a -> b on map M (event E)" for every change of CH17_STEP); a failed stage stops (FAIL).
#   python3 -I mapgen/export_tilesets_rxdata.py
#   cp maps_out/Data/Map*.rxdata maps_out/Data/system_prismfall.txt "$RUN/game/Data/"
#   RUN_TIMEOUT=2400 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch17/010_Ch17StoryCapture.rb --plan ch17story
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch17story")
  module Ch17Cap
    @choices = (ENV["CH17_CHOICES"] || "0").split(",").map(&:to_i)
    @battles = []
    @picks = []           # a step's own prompt answers (gym levers); when empty, the next of @choices
    @gym = false
    @mute = false         # a gym device is being used: USE is pressed only for a message box (one use, not three)
    @visited = []         # maps the player has been on since the last c17_travel hop began
    @travel = false       # walking: USE only for message boxes and battles
    CHAIN_DIR = "/home/claude/prismfall_chain"
    @said = []            # the first words of every message box shown (boxes run their own loop: a frame count can't see them)
    class << self; attr_accessor :choices, :battles, :picks, :gym, :mute, :visited, :travel, :free_touch, :said; end
  end
  class << DemoRun
    alias c17_log0 log unless method_defined?(:c17_log0)
    def log(msg); c17_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    def c17_shots_on
      return if ENV["CH17_SHOTS"] != "1"
      if !@c17_dir
        record("ch17_story"); @c17_dir = @rec
      else
        @rec = @c17_dir                                  # resume without starting the count again
      end
    end
    def c17_shots_off; @rec = nil; end

    def c17_run(limit, min = 30)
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

    def c17_idle?; return !c17_busy?; end

    def c17_fail(msg)
      log("FAIL #{msg}")
      self.auto = false
      stop
      log("done")
      exit
    end

    def c17_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting) || $game_player.instance_variable_get(:@bumping)
    end

    C16_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    # the first step toward (tx, ty) itself (exact: true) or a tile next to it, round every event that blocks;
    # 0 = there already, nil = no way
    def c17_route(tx, ty, exact)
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
    def c17_walk(tx, ty, how = :use, picks = [], limit = 6000, from: nil)
      map0 = $game_map.map_id
      f = 0; stuck = 0; acting = false; seen = false
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return [false, f] if f > limit
        busy = c17_busy?
        seen = true if busy && acting
        next if busy
        if $game_map.map_id != map0                      # the event started on arrival (the USE press) and moved us on
          Ch17Cap.mute = false
          return [true, f]
        end
        if acting
          next if !seen && f < limit - 1 && (@c17_wait = (@c17_wait || 0) + 1) < (Ch17Cap.mute ? 12 : 120)
          @c17_wait = 0
          Ch17Cap.mute = false
          return [true, f]
        end
        d = from ? c17_route(from[0], from[1], true) : c17_route(tx, ty, false)
        if d.nil?
          stuck += 1
          return [false, f] if stuck > 90
          next
        end
        stuck = 0
        if d == 0
          dx, dy = tx - $game_player.x, ty - $game_player.y
          dir = (dx > 0) ? 6 : (dx < 0) ? 4 : (dy > 0) ? 2 : 8
          Ch17Cap.picks = picks.dup
          acting = true
          @c17_wait = 0
          if how == :touch
            $game_player.move_generic(dir)
          else
            $game_player.turn_generic(dir)
            if Ch17Cap.gym                               # mirrors, boulders, levers: exactly one use
              Ch17Cap.mute = true
              $game_player.check_event_trigger_there([0, 1, 2])
            end
          end
          next
        end
        $game_player.move_generic(d)
      end
    end

    def c17_state
      return "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} CH17_STEP=#{$game_variables[138]} " \
             "S960=#{$game_switches[960]} S147=#{$game_switches[147]} S148=#{$game_switches[148]} S149=#{$game_switches[149]} V102=#{$game_variables[102]}"
    end

    def c17_step(label, map, tx, ty, how, picks = [], want = nil, from: nil)
      c17_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      ok, f = c17_walk(tx, ty, how, picks, from: from)
      log("RESULT #{label}: ok=#{ok} #{c17_state} frames=#{f}")
      c17_fail("#{label} did not finish") if !ok
      c17_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    def c17_wait_step(n, label, limit = 9000)
      f = c17_run(limit) { $game_variables[138] >= n && c17_idle? }
      log("RESULT #{label}: #{c17_state} frames=#{f}")
      c17_fail("#{label} never reached CH17_STEP #{n}") if $game_variables[138] < n
    end

    def c17_settle(limit = 4000)
      c17_run(limit, 20) { c17_idle? && !$game_map.events.values.any?(&:starting) }
    end

    def c17_names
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

    def c17_selfsw(name, ch = "A")
      ev = $game_map.events.values.find { |e| e.name == name }
      return nil if !ev
      return $game_self_switches[[$game_map.map_id, ev.id, ch]]
    end

    def c17_solid
      blocked = {}
      $game_map.events.each_value do |e|
        next if Ch17Cap.free_touch && e.through             # inside the gym: plates, ghost-wall mist and bridges are walked on
        next if e.through && e.trigger != 1 && e.trigger != 2
        blocked[[e.x, e.y]] = true if e.character_name.to_s != "" || e.trigger == 1 || e.trigger == 2
      end
      return blocked
    end

    def c17_can_step?(x, y, d)
      return $game_player.can_move_from_coordinate?(x, y, d) if $game_player.respond_to?(:can_move_from_coordinate?)
      return $game_player.passable?(x, y, d)
    end

    # steps to a tile next to one of `targets` (or onto it with exact: true) and the last facing; nil = no way
    def c17_plan(targets, exact = false)
      blocked = c17_solid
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
          next if !c17_can_step?(c[0], c[1], d)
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

    def c17_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      f = 0; replans = 0
      loop do
        f += c17_run(40000, 1) { c17_idle? }
        return [false, f] if f > limit
        return [true, f] if $game_map.map_id != map0
        plan = c17_plan(targets, exact)
        if plan.nil?
          replans += 1
          return [false, f] if replans > 20
          f += c17_run(30, 30) { true }
          next
        end
        dirs, face = plan
        moved_all = true
        dirs.each do |d|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += c17_run(40000, 1) { c17_idle? }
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
        if how == :touch then $game_player.move_generic(face) else $game_player.turn_generic(face); c17_run(6, 6) { true }; $game_player.instance_variable_set(:@c17_use, true) end
        f += c17_run(60, 8) { c17_busy? }
        f += c17_run(limit, 1) { c17_idle? }
        return [true, f]
      end
    end

    def c17_warps_to(target)
      $game_map.events.values.select do |e|
        list = e.list rescue nil
        next false if !list
        list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == target) ||
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{target}\b/)
        end
      end
    end

    def c17_travel(maps, label = nil)
      maps.each do |m|
        next if $game_map.map_id == m
        from = $game_map.map_id
        ws = c17_warps_to(m)
        c17_fail("#{label || 'travel'}: no exit from #{from} to #{m}") if ws.empty?
        Ch17Cap.travel = true
        Ch17Cap.visited = []
        ok, f = c17_go(ws.map { |e| [e.x, e.y] }, :touch, 40000)
        Ch17Cap.travel = false
        c17_run(900, 5) { Ch17Cap.visited.include?(m) && !$game_temp.player_transferring }
        log("RESULT walk #{from} -> #{m}: ok=#{ok} #{c17_state} via=#{Ch17Cap.visited.inspect} battles=#{Ch17Cap.battles.length} frames=#{f}")
        c17_fail("#{label || 'travel'}: stuck on #{from}, not on #{m}") if !Ch17Cap.visited.include?(m)
        break if $game_map.map_id != m
        c17_run(20000, 20) { c17_idle? }
      end
    end

    def c17_chain_save(name)
      Dir.mkdir(Ch17Cap::CHAIN_DIR) if !Dir.exist?(Ch17Cap::CHAIN_DIR)
      Game.save("#{Ch17Cap::CHAIN_DIR}/#{name}.rxdata", safe: true)
      log("RESULT chain saved #{Ch17Cap::CHAIN_DIR}/#{name}.rxdata: #{c17_state}")
    end

    def c17_chain_load(name)
      path = "#{Ch17Cap::CHAIN_DIR}/#{name}.rxdata"
      return false if !File.exist?(path)
      SaveData.mark_values_as_unloaded
      Game.load(SaveData.read_from_file(path))
      c17_names
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT start: loaded #{path}: badges=#{$player.badge_count} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c17_state}")
      return true
    end


    # a use / touch through the travelling walker (touch tiles and warps on the way are walked round)
    def c17_do(label, map, targets, how = :use, want: nil, limit: 20000, picks: [])
      c17_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch17Cap.picks = picks.dup
      Ch17Cap.travel = true
      ok, f = c17_go(targets, how, limit)
      Ch17Cap.travel = false
      f += c17_settle(20000)
      log("RESULT #{label}: ok=#{ok} #{c17_state} frames=#{f}")
      c17_fail("#{label} did not finish") if !ok
      c17_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # off the map's edge (8 north, 2 south, 4 west, 6 east) onto the connected map
    def c17_edge(dir, want, label = nil)
      from = $game_map.map_id
      w, h = $game_map.width, $game_map.height
      cells = case dir
              when 8 then (0...w).map { |x| [x, 0] }
              when 2 then (0...w).map { |x| [x, h - 1] }
              when 4 then (0...h).map { |y| [0, y] }
              else        (0...h).map { |y| [w - 1, y] }
              end
      cells = cells.select { |x, y| c17_can_step?(x, y, dir) }
      c17_fail("#{label || 'edge'}: no way off map #{from} (dir #{dir})") if cells.empty?
      Ch17Cap.travel = true
      Ch17Cap.visited = []
      ok, f = c17_go(cells, :touch, 40000, exact: true)
      if ok && $game_map.map_id == from
        $game_player.move_generic(dir)
        f += c17_run(900, 5) { $game_map.map_id != from && c17_idle? }
      end
      Ch17Cap.travel = false
      f += c17_settle(20000)
      log("RESULT walk #{from} -> #{want} (the map's edge): ok=#{ok} #{c17_state} battles=#{Ch17Cap.battles.length} frames=#{f}")
      c17_fail("#{label || 'edge'}: on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    def c17_scene(name, label, limit = 9000)
      f = c17_run(limit) { c17_selfsw(name) && c17_idle? }
      log("RESULT #{label}: selfA=#{c17_selfsw(name).inspect} #{c17_state} frames=#{f}")
      c17_fail("#{label} did not play") if !c17_selfsw(name)
    end

    def c17_place(map, x, y, dir)                          # a CH17_FROM start only
      $game_map.setup(map)
      $game_player.moveto(x, y)
      $game_player.instance_variable_set(:@direction, dir)
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
    end

    def c17_ev(name)
      e = $game_map.events.values.find { |v| v.name == name }
      c17_fail("no event #{name.inspect} on map #{$game_map.map_id}") if !e
      return [e.x, e.y]
    end

    def c17_evs(prefix)
      out = $game_map.events.values.select { |v| v.name.start_with?(prefix) }.map { |v| [v.x, v.y] }
      c17_fail("no event #{prefix.inspect}* on map #{$game_map.map_id}") if out.empty?
      return out
    end

    # stand on `from`, face `target` (the next square), use it exactly once (a pew, a bell)
    def c17_use_from(label, map, from, target, picks = [], want: nil)
      c17_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch17Cap.travel = true
      ok, f = c17_go([from], :use, 20000, exact: true)
      if ok && $game_map.map_id == map
        dx, dy = target[0] - $game_player.x, target[1] - $game_player.y
        ok = (dx.abs + dy.abs == 1)
        if ok
          Ch17Cap.picks = picks.dup
          $game_player.turn_generic((dx > 0) ? 6 : (dx < 0) ? 4 : (dy > 0) ? 2 : 8)
          c17_run(6, 6) { true }
          $game_player.check_event_trigger_there([0, 1, 2])
          f += c17_run(60, 8) { c17_busy? }
          f += c17_settle(20000)
        end
      end
      Ch17Cap.travel = false
      log("RESULT #{label}: ok=#{ok} #{c17_state} frames=#{f}")
      c17_fail("#{label} did not finish") if !ok
      c17_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # walk onto one of the squares (a touch tile, a plate, a doorway, a room)
    def c17_onto(label, map, cells, want: nil, picks: [])
      c17_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch17Cap.picks = picks.dup
      Ch17Cap.travel = true
      ok, f = c17_go(cells, :touch, 20000, exact: true)
      Ch17Cap.travel = false
      f += c17_settle(20000)
      log("RESULT #{label}: ok=#{ok} #{c17_state} frames=#{f}")
      c17_fail("#{label} did not finish") if !ok
      c17_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # the named event, used or walked into as its page asks
    def c17_poke(label, map, name, want: nil, picks: [])
      c17_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      e = $game_map.events.values.find { |v| v.name == name }
      c17_fail("no event #{name.inspect} on map #{map}") if !e
      c17_do(label, map, [[e.x, e.y]], (e.trigger == 0) ? :use : :touch, want: want, picks: picks)
    end

    def c17_until(label, limit = 60000)
      f = c17_run(limit) { yield && c17_idle? }
      ok = yield ? true : false
      log("RESULT #{label}: ok=#{ok} #{c17_state} frames=#{f}")
      c17_fail("#{label}: not reached") if !ok
    end

    def c17_gym_state(label)
      log("RESULT #{label}: A=#{$game_switches[375]} B=#{$game_switches[376]} C=#{$game_switches[377]} beat411=#{$game_variables[375]} " \
          "X=#{$game_switches[475]} Y=#{$game_switches[476]} beat412=#{$game_variables[376]} P2jam=#{$game_switches[477]} P4jam=#{$game_switches[379]} #{c17_state}")
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("ch17 story capture boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c17_names
      t0 = System.uptime
      self.every = (ENV["CH17_EVERY"] || "120").to_i
      resumed = 0
      if ENV["CH17_RESUME"].to_s == "1" && c17_chain_load("ch17_mid_independence")
        # a second sitting: the save this same walk wrote on the Moon Market steps (CH17_STEP 3), from ch16_end
        resumed = 1
        log("RESULT resumed from ch17_mid_independence, written earlier by this same walk from ch16_end")
      else
        c17_fail("no save ch16_end in #{Ch17Cap::CHAIN_DIR} (the Ch16 walk writes it)") if !c17_chain_load("ch16_end")
        c17_fail("ch16_end is not Chapter 17's start: #{c17_state}") if $game_variables[102] != 17 || $game_variables[138] != 0
      end
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      # Gemini's AdvancedAnimations `say` (Nyx's fight on 433, 2026-12-13) waits for USE in real play and keeps its
      # timed hold for capture runs only with this on (as the Act I walker does); without it the walk stood at Nyx's
      # first line (2026-12-15, the chain walk from New Game)
      Prismfall::AdvancedAnimations.auto_advance = true if defined?(Prismfall::AdvancedAnimations)
      self.auto = true
      c17_shots_on
      c17_run(40, 40) { true }
      if resumed < 1
      # --- 830 Midstair: Rook's goodbye plays by itself as you arrive; he rides the cage up and is gone
      c17_scene("Rook Calder (Midstair Goodbye)", "Rook's goodbye (by itself, on arrival)")
      rook = $game_map.events.values.find { |e| e.name == "Rook Calder (Midstair Goodbye)" }
      log("RESULT Rook after it: charset=#{rook.character_name.inspect} said=#{Ch17Cap.said.last(4).inspect}")
      # --- the Drowned Road: the west catwalk, the Hanging Stair, the Drownings, Underveil
      c17_travel([820, 821, 420], "the Drowned Road")
      c17_settle
      log("RESULT the Drowned Road: battles=#{Ch17Cap.battles.inspect} #{c17_state}")
      # --- 420: the Barons' Stair gatehouse first: it turns you back until the first stair is held
      gx, gy = c17_ev("Gatehouse (first barricade)")
      c17_onto("the gatehouse before the barricade", 420, [[gx, gy]])
      log("RESULT the gatehouse turned you back: #{$game_map.map_id == 420 && !$game_switches[960]} #{c17_state} said=#{Ch17Cap.said.last.inspect}")
      c17_fail("the gatehouse let you through before the first barricade") if $game_map.map_id != 420
      # --- the first barricade: walk into its reach; the scene starts by itself (Mother Gutter, the pair, the tag double)
      n0 = Ch17Cap.battles.length
      c17_onto("into the barricade's reach", 420, [[58, 38], [64, 38], [61, 43]])
      c17_until("the first barricade held (S960)", 60000) { $game_switches[960] }
      log("RESULT the first barricade: battles=#{Ch17Cap.battles[n0..-1].inspect} partner=#{($PokemonGlobal.partner ? true : false)} said=#{Ch17Cap.said.last(3).inspect}")
      # --- 425 the Barons' Stair: the standoff (story_gameovers.py): the courier, "Stay back.", the bell
      c17_travel([425], "the gatehouse")
      c17_onto("the second barricade", 425, c17_evs("Barricade Standoff Trigger"), picks: ["Stay back."])
      c17_until("the bell (-> 1)", 60000) { $game_variables[138] >= 1 }
      # --- 423 the Moon Market: Nyx at the stall with no goods
      c17_travel([420, 423], "to the Moon Market")
      c17_poke("Nyx at the stall", 423, "Nyx (Stall With No Goods)")
      c17_until("Nyx in the Moon Market (-> 2)") { $game_variables[138] >= 2 }
      # --- the steps: independence
      c17_onto("the Moon Market steps", 423, c17_evs("Independence Steps Trigger"))
      c17_until("independence (-> 3)", 60000) { $game_variables[138] >= 3 }
      left = $game_map.events.values.select { |e| e.name.start_with?("Lantern ") || e.name.start_with?("Baron ") || e.name == "Nyx (the steps)" }
      log("RESULT independence: S149=#{$game_switches[149]} NADIR_STATE=#{$game_variables[111]} cast_left_on_the_steps=#{left.count { |e| !e.character_name.to_s.empty? }} " \
          "quest=#{(Prismfall::MainQuest.objective rescue nil).inspect} said=#{Ch17Cap.said.last(3).inspect}")
      c17_fail("independence: S149 / V111 not set") if !$game_switches[149] || $game_variables[111] != 3
      log("RESULT stretch A close: #{c17_state} secs=#{(System.uptime - t0).round(1)} battles=#{Ch17Cap.battles.length} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')}")
      c17_chain_save("ch17_mid_independence")
      end
      # ===== STRETCH B: Gym 16 on Gemini's rooms (its own proofs' order), Nyx's bargain and confession
      c17_travel([420, 430], "to the Hall of Whispers")
      c17_poke("430 the teach lantern", 430, "Teach Shuttered Lantern")
      c17_travel([431], "the vestibule gate")
      lantern = { 1 => "Lantern 1 (South Entry)", 2 => "Lantern 2 (West Cloister)", 3 => "Lantern 3 (Central Alcove)", 4 => "Lantern 4 (East Gallery)" }
      [1, 2, 1, 3, 4, 2].each_with_index do |n, i|          # prove_431_bfs: L1 on, L2 on, L1 off, L3 on, L4 on, L2 off
        c17_poke("431 move #{i + 1}: lantern #{n}", 431, lantern[n])
        log("RESULT 431 lanterns: #{(380..383).map { |sw| $game_switches[sw] ? 1 : 0 }.join}")
      end
      c17_travel([432], "the Gallery of Shadows")
      ["Dossier B (East Vault)", "Dossier A (West Vault)", "Dossier C (Central Vault)"].each do |d|   # prove_432_bfs: B, A, C
        c17_poke("432 #{d}", 432, d)
        log("RESULT 432 doors: #{(480..484).map { |sw| $game_switches[sw] ? 1 : 0 }.join}")
      end
      c17_travel([433], "the Vault")
      n0 = Ch17Cap.battles.length
      c17_poke("Warden Nyx", 433, "Warden Nyx")
      c17_until("Gym 16 (-> 4)", 90000) { $game_variables[138] >= 4 }
      log("RESULT Gym 16: badges=#{$player.badge_count} badge16=#{$player.badges[15].inspect} TM79=#{$bag.has?(:TM79)} battles=#{Ch17Cap.battles[n0..-1].inspect} " \
          "arena_nyx=#{$game_map.events.values.find { |e| e.name == "Warden Nyx" }.character_name.inspect} said=#{Ch17Cap.said.last(2).inspect}")
      c17_fail("Gym 16: no sixteenth badge") if !$player.badges[15]
      c17_poke("Nyx at the Ledger door", 433, "Nyx (the Ledger door)", picks: [ENV["CH17_NYX"] == "refuse" ? "Refuse." : "Trade your secret."])
      c17_until("the bargain and the confession (-> 5)", 60000) { $game_variables[138] >= 5 }
      log("RESULT the bargain: :ch17_nyx=#{pf_choice(:ch17_nyx).inspect} schematics=#{(pfm_has?(:ARENASCHEMATICS) rescue nil).inspect} said=#{Ch17Cap.said.last(3).inspect}")
      log("RESULT stretch B close: #{c17_state} secs=#{(System.uptime - t0).round(1)} battles=#{Ch17Cap.battles.length}")
      c17_chain_save("ch17_mid_bargain")
      c17_run(60, 60) { true }
      self.auto = false
      stop
      log("done")
    end
  end
  # every change of CH17_STEP as it happens (which map, which event); a heartbeat every 600 frames
  module Graphics
    @c17_tick = 0
    @c17_step = nil
    class << self
      alias c17_update update unless method_defined?(:c17_update)
      def update
        c17_update
        @c17_tick += 1
        Ch17Cap.visited << $game_map.map_id if $game_map && Ch17Cap.visited.last != $game_map.map_id
        if $game_variables && DemoRun.started && $game_variables[138] != @c17_step
          DemoRun.log("RESULT step #{@c17_step.inspect} -> #{$game_variables[138]} on map #{$game_map&.map_id} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c17_step.nil?
          @c17_step = $game_variables[138]
        end
        return if @c17_tick % 600 != 0 || !DemoRun.started
        it = $game_system.map_interpreter
        DemoRun.log("tick #{@c17_tick} map=#{$game_map&.map_id} pos=#{$game_player&.x},#{$game_player&.y} run=#{it.running?} " \
                    "ev=#{it.instance_variable_get(:@event_id)} idx=#{it.instance_variable_get(:@index)} msg=#{$game_temp.message_window_showing} " \
                    "battle=#{$game_temp.in_battle} forcing=#{$game_player.move_route_forcing} moving=#{$game_player.moving?}") rescue nil
      end
    end
  end
  module Input
    class << self
      alias c17_trigger? trigger? unless method_defined?(:c17_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto       # one press every 45 frames, used up by the first caller
          if $game_player && $game_player.instance_variable_get(:@c17_use)
            $game_player.instance_variable_set(:@c17_use, false)
            @c17_used = DemoRun.frame
            return true
          end
          return false if Ch17Cap.travel && !$game_temp.message_window_showing && !$game_temp.in_battle
          return false if Ch17Cap.mute && !$game_temp.message_window_showing && !$game_temp.in_battle
          return false if DemoRun.frame % 45 != 0 || @c17_used == DemoRun.frame
          @c17_used = DemoRun.frame
          return true
        end
        return c17_trigger?(button)
      end
    end
  end
  alias c17_pbMessage pbMessage unless defined?(c17_pbMessage)
  def pbMessage(message, commands = nil, cmdIfCancel = 0, skin = nil, defaultCmd = 0, &block)
    Ch17Cap.said << message.to_s.gsub(/\\[A-Za-z]+\[[^\]]*\]/, "")[0, 70] if DemoRun.auto
    return c17_pbMessage(message, commands, cmdIfCancel, skin, defaultCmd, &block)
  end
  public :pbMessage
  alias c17_pbShowCommands pbShowCommands unless defined?(c17_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      pick = if commands.include?("Leak it now.") then (ENV["CH17_ROOK"] || "1").to_i                 # :hold
             elsif commands.include?("Expose him.") then (ENV["CH17_MAGNUS"] || "1").to_i               # :conscience
                          else Ch17Cap.picks.shift || 0
             end
      pick = (commands.index(pick) || 0) if pick.is_a?(String)
      pick = [[pick, 0].max, commands.length - 1].min
      DemoRun.log("choice #{pick}: #{commands[pick]}")
      20.times { Graphics.update }
      return pick
    end
    return c17_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c17_pbCommandPhase pbCommandPhase unless method_defined?(:c17_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}/#{t.version rescue '?'}" }
        names += (@player || [])[1..-1].to_a.map { |t| "ally #{t.trainer_type}/#{t.name}" } rescue nil
        names = ["wild #{(pbParty(1).map { |pk| "#{pk.species} #{pk.level}" }.join(' + ') rescue '?')}"] if names.empty?
        DemoRun.log("battle vs #{names.join(' + ')}")
        Ch17Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c17_pbCommandPhase
    end
  end
end
