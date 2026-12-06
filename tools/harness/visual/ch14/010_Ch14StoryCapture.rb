#===============================================================================
# Ch14 "The Deep Seams" in the real engine, dev tool (mapgen/layouts/story_ch14.py on Gemini's maps).
# ONE continuous walk from Chapter 13's end (/home/claude/prismfall_chain/ch13_end.rxdata, written by ch13/010's walk)
# to Chapter 14's (ch14_end.rxdata): every step of CH14_STEP (V135) 0 -> 13 through events on the maps, every map
# change through a warp or a map edge the player walks onto (c14_travel / c14_edge), nothing set by hand.
#   340 Lucent, the South Coachway -> 772 -> 770 the Grave Glass (-> 1) -> 760 -> 761 -> 773 -> 360 "Sit Down" (-> 2)
#   -> 363 the long way, Larch (-> 3), the refuge, day two (-> 4), the meal, the Account (-> 5) -> 360 "Selectively"
#   (-> 6) -> Gym 13 walked on the solver's route (370 371 372), Bastian (auto-won; -> 7) -> the lift pad, 360, the
#   lift-cage -> 363 the Ring-Day (-> 8), the badge case (-> 9), the raid, Willing (No), Thistle holds (auto-won)
#   -> the Darkglass passage -> 784 (the breaker, the hoist lever) -> 785 (the relay, the fuse box) -> the gallery:
#   Marchetti (auto-won; :ch14_marchetti; S139; -> 10) -> 363 the aftermath -> the transit south on foot: 360, 773,
#   780, 770, 781 Hindmoor's edge, the track, 810 the Dry Tide, 930 Zainab, 810 -> 200 the war's edge (V109 1) -> 205
#   -> 206 the Lease (-> 11) -> 201 Marisol's letter -> 209 Sahar -> 204 the dry well -> 783 (the two obelisks) ->
#   Groudon (auto-won; S140, V109 2; -> 12) -> 204 the well-head -> 200 -> 810 -> the track -> 781 the sponsor ship
#   (-> 13, STORY_CHAPTER 15).
# CH14_FROM re-tests a part from a HAND-BUILT start (not the chain; the log says so): gym = the gym door at 6,
# raid = Larch's bench at 9 with the badge case done, duneholt = 204 at 11 by the well. Battles are auto-won.
# Choices: CH14_WILLING (default 1 "No."), CH14_TELEMETRY (1 :sabotage), CH14_EVIDENCE (0 "Show her the evidence.");
# CH14_FAULT=marchetti for the other opening in a CH14_FROM run. Frames only with CH14_SHOTS=1 (every CH14_EVERY-th,
# default 120); delete frames/ch14_story* and game/Captures/ch14_story* after. RESULT lines in demo.log; a failed
# stage stops (FAIL).
#   python3 -I mapgen/export_tilesets_rxdata.py
#   cp maps_out/Data/Map{200,201,204,205,206,209,340,360,361,362,363,370,371,372,373,374,760,761,770,771,772,773,780,781,783,784,785,810,930}.rxdata \
#      maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt "$RUN/game/Data/"
#   RUN_TIMEOUT=3600 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch14/010_Ch14StoryCapture.rb --plan ch14story
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch14story")
  module Ch14Cap
    @choices = (ENV["CH14_CHOICES"] || "0,1,1,0").split(",").map(&:to_i)
    @battles = []
    @picks = []           # a step's own prompt answers (gym levers); when empty, the next of @choices
    @gym = false
    @mute = false         # a gym device is being used: USE is pressed only for a message box (one use, not three)
    @visited = []         # maps the player has been on since the last c14_travel hop began
    @travel = false       # walking: USE only for message boxes and battles
    CHAIN_DIR = "/home/claude/prismfall_chain"
    class << self; attr_accessor :choices, :battles, :picks, :gym, :mute, :visited, :travel; end
  end
  class << DemoRun
    alias c14_log0 log unless method_defined?(:c14_log0)
    def log(msg); c14_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    def c14_shots_on
      return if ENV["CH14_SHOTS"] != "1"
      if !@c14_dir
        record({ "gym" => "ch14_story_b", "raid" => "ch14_story_c", "duneholt" => "ch14_story_d" }[ENV["CH14_FROM"].to_s] || "ch14_story"); @c14_dir = @rec
      else
        @rec = @c14_dir                                  # resume without starting the count again
      end
    end
    def c14_shots_off; @rec = nil; end

    def c14_run(limit, min = 30)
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

    def c14_idle?; return !c14_busy?; end

    def c14_fail(msg)
      log("FAIL #{msg}")
      self.auto = false
      stop
      log("done")
      exit
    end

    def c14_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting) || $game_player.instance_variable_get(:@bumping)
    end

    C14_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    # the first step toward (tx, ty) itself (exact: true) or a tile next to it, round every event that blocks;
    # 0 = there already, nil = no way
    def c14_route(tx, ty, exact)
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
        C14_DIRS.each do |d, (dx, dy)|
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
    def c14_walk(tx, ty, how = :use, picks = [], limit = 6000, from: nil)
      map0 = $game_map.map_id
      f = 0; stuck = 0; acting = false; seen = false
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return [false, f] if f > limit
        busy = c14_busy?
        seen = true if busy && acting
        next if busy
        if $game_map.map_id != map0                      # the event started on arrival (the USE press) and moved us on
          Ch14Cap.mute = false
          return [true, f]
        end
        if acting
          next if !seen && f < limit - 1 && (@c14_wait = (@c14_wait || 0) + 1) < (Ch14Cap.mute ? 12 : 120)
          @c14_wait = 0
          Ch14Cap.mute = false
          return [true, f]
        end
        d = from ? c14_route(from[0], from[1], true) : c14_route(tx, ty, false)
        if d.nil?
          stuck += 1
          return [false, f] if stuck > 90
          next
        end
        stuck = 0
        if d == 0
          dx, dy = tx - $game_player.x, ty - $game_player.y
          dir = (dx > 0) ? 6 : (dx < 0) ? 4 : (dy > 0) ? 2 : 8
          Ch14Cap.picks = picks.dup
          acting = true
          @c14_wait = 0
          if how == :touch
            $game_player.move_generic(dir)
          else
            $game_player.turn_generic(dir)
            if Ch14Cap.gym                               # mirrors, boulders, levers: exactly one use
              Ch14Cap.mute = true
              $game_player.check_event_trigger_there([0, 1, 2])
            end
          end
          next
        end
        $game_player.move_generic(d)
      end
    end

    # One mirror, used once. Two earlier runs ended with a gate dark after every press had reported ok, so the press is
    # checked against the mirror's own state (self switch A) and, like a player whose press did nothing, made again.
    def c14_mirror(label, map, x, y)
      ev = $game_map.events.values.find { |e| e.x == x && e.y == y && e.name.start_with?("Mirror") }
      c14_fail("#{label}: no mirror at #{x},#{y} on #{map}") if !ev
      key = [map, ev.id, "A"]
      3.times do |n|
        before = $game_self_switches[key] ? true : false
        c14_step((n == 0) ? label : "#{label} (pressed again: try #{n + 1})", map, x, y, :use)
        after = $game_self_switches[key] ? true : false
        log("RESULT #{label}: #{ev.name} A #{before} -> #{after}#{(after == before) ? ' (NOT TURNED)' : ''}")
        return true if after != before
      end
      c14_fail("#{label}: the mirror did not turn in three presses")
    end

    def c14_state
      return "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} CH14_STEP=#{$game_variables[135]} " \
             "V109=#{$game_variables[109]} S138=#{$game_switches[138]} S139=#{$game_switches[139]} S140=#{$game_switches[140]}"
    end

    def c14_step(label, map, tx, ty, how, picks = [], want = nil, from: nil)
      c14_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      ok, f = c14_walk(tx, ty, how, picks, from: from)
      log("RESULT #{label}: ok=#{ok} #{c14_state} frames=#{f}")
      c14_fail("#{label} did not finish") if !ok
      c14_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    def c14_wait_step(n, label, limit = 9000)
      f = c14_run(limit) { $game_variables[135] >= n && c14_idle? }
      log("RESULT #{label}: #{c14_state} frames=#{f}")
      c14_fail("#{label} never reached CH14_STEP #{n}") if $game_variables[135] < n
    end

    def c14_settle(limit = 4000)
      c14_run(limit, 20) { c14_idle? && !$game_map.events.values.any?(&:starting) }
    end

    def c14_names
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

    def c14_selfsw(name, ch = "A")
      ev = $game_map.events.values.find { |e| e.name == name }
      return nil if !ev
      return $game_self_switches[[$game_map.map_id, ev.id, ch]]
    end

    def c14_solid
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.through && e.trigger != 1 && e.trigger != 2
        blocked[[e.x, e.y]] = true if e.character_name.to_s != "" || e.trigger == 1 || e.trigger == 2
      end
      return blocked
    end

    def c14_can_step?(x, y, d)
      return $game_player.can_move_from_coordinate?(x, y, d) if $game_player.respond_to?(:can_move_from_coordinate?)
      return $game_player.passable?(x, y, d)
    end

    # steps to a tile next to one of `targets` (or onto it with exact: true) and the last facing; nil = no way
    def c14_plan(targets, exact = false)
      blocked = c14_solid
      goal = {}
      targets.each do |tx, ty|
        if exact
          goal[[tx, ty]] = nil
        else
          C14_DIRS.each { |d, (dx, dy)| goal[[tx - dx, ty - dy]] ||= d }
        end
        blocked.delete([tx, ty])
      end
      start = [$game_player.x, $game_player.y]
      return [[], goal[start]] if goal.key?(start)
      prev = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C14_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if prev.key?(n) || !$game_map.valid?(n[0], n[1]) || blocked[n]
          next if !c14_can_step?(c[0], c[1], d)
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

    def c14_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      f = 0; replans = 0
      loop do
        f += c14_run(600, 1) { c14_idle? }
        return [false, f] if f > limit
        return [true, f] if $game_map.map_id != map0
        plan = c14_plan(targets, exact)
        if plan.nil?
          replans += 1
          return [false, f] if replans > 20
          f += c14_run(30, 30) { true }
          next
        end
        dirs, face = plan
        moved_all = true
        dirs.each do |d|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += c14_run(600, 1) { c14_idle? }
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
        if how == :touch then $game_player.move_generic(face) else $game_player.turn_generic(face); c14_run(6, 6) { true }; $game_player.instance_variable_set(:@c14_use, true) end
        f += c14_run(60, 8) { c14_busy? }
        f += c14_run(limit, 1) { c14_idle? }
        return [true, f]
      end
    end

    def c14_warps_to(target)
      $game_map.events.values.select do |e|
        list = e.list rescue nil
        next false if !list
        list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == target) ||
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{target}\b/)
        end
      end
    end

    def c14_travel(maps, label = nil)
      maps.each do |m|
        next if $game_map.map_id == m
        from = $game_map.map_id
        ws = c14_warps_to(m)
        c14_fail("#{label || 'travel'}: no exit from #{from} to #{m}") if ws.empty?
        Ch14Cap.travel = true
        Ch14Cap.visited = []
        ok, f = c14_go(ws.map { |e| [e.x, e.y] }, :touch, 40000)
        Ch14Cap.travel = false
        c14_run(900, 5) { Ch14Cap.visited.include?(m) && !$game_temp.player_transferring }
        log("RESULT walk #{from} -> #{m}: ok=#{ok} #{c14_state} via=#{Ch14Cap.visited.inspect} battles=#{Ch14Cap.battles.length} frames=#{f}")
        c14_fail("#{label || 'travel'}: stuck on #{from}, not on #{m}") if !Ch14Cap.visited.include?(m)
        break if $game_map.map_id != m
        c14_run(20000, 20) { c14_idle? }
      end
    end

    def c14_chain_save(name)
      Dir.mkdir(Ch14Cap::CHAIN_DIR) if !Dir.exist?(Ch14Cap::CHAIN_DIR)
      Game.save("#{Ch14Cap::CHAIN_DIR}/#{name}.rxdata", safe: true)
      log("RESULT chain saved #{Ch14Cap::CHAIN_DIR}/#{name}.rxdata: #{c14_state}")
    end

    def c14_chain_load(name)
      path = "#{Ch14Cap::CHAIN_DIR}/#{name}.rxdata"
      return false if !File.exist?(path)
      SaveData.mark_values_as_unloaded
      Game.load(SaveData.read_from_file(path))
      c14_names
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT start: loaded #{path}: badges=#{$player.badge_count} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c14_state}")
      return true
    end


    # a use / touch through the travelling walker (touch tiles and warps on the way are walked round)
    def c14_do(label, map, targets, how = :use, want: nil, limit: 20000)
      c14_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch14Cap.travel = true
      ok, f = c14_go(targets, how, limit)
      Ch14Cap.travel = false
      f += c14_settle(20000)
      log("RESULT #{label}: ok=#{ok} #{c14_state} frames=#{f}")
      c14_fail("#{label} did not finish") if !ok
      c14_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # off the map's edge (8 north, 2 south, 4 west, 6 east) onto the connected map
    def c14_edge(dir, want, label = nil)
      from = $game_map.map_id
      w, h = $game_map.width, $game_map.height
      cells = case dir
              when 8 then (0...w).map { |x| [x, 0] }
              when 2 then (0...w).map { |x| [x, h - 1] }
              when 4 then (0...h).map { |y| [0, y] }
              else        (0...h).map { |y| [w - 1, y] }
              end
      cells = cells.select { |x, y| c14_can_step?(x, y, dir) }
      c14_fail("#{label || 'edge'}: no way off map #{from} (dir #{dir})") if cells.empty?
      Ch14Cap.travel = true
      Ch14Cap.visited = []
      ok, f = c14_go(cells, :touch, 40000, exact: true)
      if ok && $game_map.map_id == from
        $game_player.move_generic(dir)
        f += c14_run(900, 5) { $game_map.map_id != from && c14_idle? }
      end
      Ch14Cap.travel = false
      f += c14_settle(20000)
      log("RESULT walk #{from} -> #{want} (the map's edge): ok=#{ok} #{c14_state} battles=#{Ch14Cap.battles.length} frames=#{f}")
      c14_fail("#{label || 'edge'}: on map #{$game_map.map_id}, not #{want}") if $game_map.map_id != want
    end

    def c14_scene(name, label, limit = 9000)
      f = c14_run(limit) { c14_selfsw(name) && c14_idle? }
      log("RESULT #{label}: selfA=#{c14_selfsw(name).inspect} #{c14_state} frames=#{f}")
      c14_fail("#{label} did not play") if !c14_selfsw(name)
    end

    def c14_place(map, x, y, dir)                          # a CH14_FROM start only
      $game_map.setup(map)
      $game_player.moveto(x, y)
      $game_player.instance_variable_set(:@direction, dir)
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      from = ENV["CH14_FROM"].to_s
      log("ch14 story capture boot ok; from=#{from.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c14_names
      t0 = System.uptime
      self.every = (ENV["CH14_EVERY"] || "120").to_i
      resumed = false
      if from == "" && ENV["CH14_RESUME"].to_s == "1" && c14_chain_load("ch14_mid_gym")
        # a second sitting: the save this same walk wrote at the gym door (CH14_STEP 6), from ch13_end; say so in reports
        resumed = true
        log("RESULT resumed from ch14_mid_gym, written earlier by this same walk from ch13_end")
        $PokemonSystem.textspeed = 2
        $PokemonSystem.battlescene = 1
        self.auto = true
      elsif from == ""
        c14_fail("no save ch13_end in #{Ch14Cap::CHAIN_DIR} (the Ch13 walk writes it)") if !c14_chain_load("ch13_end")
        $PokemonSystem.textspeed = 2
        $PokemonSystem.battlescene = 1
        self.auto = true
      else                                               # a part, from a start built by hand (NOT the chain)
        pbChangePlayer(1)
        $player.name = "Wren"
        $PokemonSystem.textspeed = 2
        $PokemonSystem.battlescene = 1
        $player.party = [DemoRun.mon(:SWAMPERT, 63, [:SURF, :EARTHQUAKE, :ICEBEAM, :STRENGTH]),
                         DemoRun.mon(:GARDEVOIR, 63, [:PSYCHIC, :MOONBLAST, :THUNDERBOLT, :PROTECT])]
        12.times { |i| $player.badges[i] = true }
        $game_variables[101] = 4; $game_variables[102] = 14; $game_variables[134] = 10; $game_variables[115] = 2
        self.auto = true
        case from
        when "gym"
          $game_variables[135] = 6
          c14_place(360, 64, 16, 8)
          pfm_set(:ch14_meal)
        when "raid"
          $game_variables[135] = 9; $game_switches[138] = true; $player.badges[12] = true
          c14_place(363, 7, 29, 8)
          pf_choose(:ch14_telemetry, :sabotage)
        when "duneholt"
          $game_variables[135] = 11; $game_switches[138] = true; $game_switches[139] = true; $player.badges[12] = true
          $game_variables[109] = 1
          c14_place(204, 21, 16, 2)
          pf_choose(:ch14_telemetry, :sabotage); pf_choose(:ch14_marchetti, :none); pfm_set(:ch14_thistle_held)
        else c14_fail("CH14_FROM=#{from}?")
        end
        pf_choose(:ch13_fault, (ENV["CH14_FAULT"] || "rowan").to_sym)   # earlier chapters' inputs, once the map is up
        pfm_item(:SPLITTER_CASING, 1, "Splitter Casing") if ENV["CH14_CASING"] != "0"
        log("RESULT BY HAND (a CH14_FROM start, not the chain): from=#{from} #{c14_state}")
      end
      c14_shots_on
      c14_run(40, 40) { true }
      if from == "" && !resumed
        # --- Lucent: out by the South Coachway, Yesterday's Road, Vigil
        c14_travel([772, 770], "the Grave Road")
        c14_do("the Grave Glass", 770, [[36, 12], [37, 12], [38, 12], [39, 12]], :touch)
        c14_wait_step(1, "the Grave Glass")
        c14_travel([760, 761, 773, 360], "through the Glass, the Barrows, the Gorge, the Vertebrae")
        # --- 360: up to the top lift-cage
        ok, f = c14_walk(24, 15, :touch)
        c14_wait_step(2, "Sit Down (360 -> 363)")
        f = c14_run(5000) { $game_map.map_id == 363 && c14_selfsw("The long way (Ch14)") && c14_idle? }
        log("RESULT the long way: selfA=#{c14_selfsw('The long way (Ch14)').inspect} #{c14_state} frames=#{f}")
        c14_fail("the long way did not play") if !c14_selfsw("The long way (Ch14)")
        # --- 363: Larch, the refuge
        c14_step("Larch (the warning)", 363, 6, 28, :use)
        c14_wait_step(3, "Larch's warning")
        c14_step("the bread line", 363, 19, 27, :use)
        c14_step("the screens", 363, 29, 25, :use)
        c14_step("the Lantern Hollow", 363, 40, 26, :use)
        log("RESULT flags: ROWAN_ALIVE=#{(pf_flag(:ROWAN_ALIVE) rescue nil).inspect} TEO_SAVED=#{(pf_flag(:TEO_SAVED) rescue nil).inspect} " \
            "CORVIN_FREED=#{(pf_flag(:CORVIN_FREED) rescue nil).inspect} ANJA_EXPOSED=#{(pf_flag(:ANJA_EXPOSED) rescue nil).inspect}")
        c14_step("the cot (day two)", 363, 15, 31, :use)
        c14_wait_step(4, "Anja's column")
        c14_step("the long table (the meal)", 363, 24, 30, :use)
        log("RESULT meal: #{pfm_get(:ch14_meal).inspect}")
        c14_step("Bastian's Account", 363, 11, 46, :use)
        c14_wait_step(6, "the Account (-> 5) and Selectively (-> 6)", 12000)
      end
      if from == "" || from == "gym"
        # --- Gym 13, walked (puzzles/lamps.py)
        c14_shots_off
        c14_chain_save("ch14_mid_gym") if from == "" && !resumed
        c14_step("the gym door", 360, 64, 14, :touch, [], 370)
        Ch14Cap.gym = true
        n0 = Ch14Cap.battles.length
        c14_settle
        g13 = lambda do |tag|
          devs = $game_map.events.values.select { |e| e.name =~ /^(Mirror|Prism|Filter|Boulder|Lamp|Receptor|Winch|Quartz)/ }
          txt = devs.sort_by(&:id).map { |e| "#{e.name}@#{e.x},#{e.y}:#{%w[A B].map { |k| $game_self_switches[[$game_map.map_id, e.id, k]] ? k : '-' }.join}" }
          log("RESULT #{$game_map.map_id} #{tag}: S365=#{$game_switches[365]} S366=#{$game_switches[366]} S368=#{$game_switches[368]} " \
              "V365=#{$game_variables[365]} player=#{$game_player.x},#{$game_player.y} dir=#{$game_player.direction} | #{txt.join(' ')}")
        end
        g13.call("on entry")
        c14_mirror("370 T1", 370, 9, 11)
        g13.call("after T1")
        c14_mirror("370 T2", 370, 9, 8)
        g13.call("after T2")
        c14_step("370 north gate", 370, 12, 5, :touch, [], 371)
        c14_settle
        g13.call("371 on entry")
        c14_mirror("371 M2", 371, 12, 8)
        g13.call("after 371 M2")
        c14_mirror("371 M3", 371, 18, 8)
        g13.call("after 371 M3")
        c14_mirror("371 M4", 371, 18, 15)
        g13.call("after 371 M4")
        log("RESULT 371: S365=#{$game_switches[365]}")
        c14_step("371 north gate", 371, 15, 5, :touch, [], 372)
        c14_settle
        c14_step("372 Q1 (1)", 372, 11, 22, :use)
        c14_step("372 Q1 (2)", 372, 11, 22, :use)
        log("RESULT 372 glow: V365=#{$game_variables[365]}")
        c14_step("372 Boulder 1 up (1)", 372, 11, 12, :use, [], nil, from: [11, 13])
        c14_step("372 Boulder 1 up (2)", 372, 11, 11, :use, [], nil, from: [11, 12])
        log("RESULT 372 glow: V365=#{$game_variables[365]}")
        c14_step("372 the winch", 372, 13, 22, :use, [0])
        c14_step("372 Boulder 2 up (1)", 372, 19, 12, :use, [], nil, from: [19, 13])
        c14_step("372 Boulder 2 up (2)", 372, 19, 11, :use, [], nil, from: [19, 12])
        log("RESULT 372: V365=#{$game_variables[365]} S366=#{$game_switches[366]}")
        c14_step("372 north gate", 372, 15, 5, :touch, [], 373)
        c14_settle
        c14_shots_on
        Ch14Cap.gym = false
        c14_step("Bastian (Gym 13)", 373, 13, 7, :use)
        f = c14_run(1200) { c14_idle? && $game_variables[135] >= 7 }
        log("RESULT gym 13: #{c14_state} badge13=#{$player.badges[12].inspect} TM76=#{$bag.quantity(:TM76)} " \
            "battles=#{Ch14Cap.battles[n0..-1].inspect} frames=#{f}")
        c14_fail("Gym 13 did not end on CH14_STEP 7 with the badge") if $game_variables[135] < 7 || !$player.badges[12]
        # --- the lift pad out, Cragholm, the lift-cage down: the Ring-Day, the badge case
        c14_travel([370, 360, 363], "out of the gym, down the lift-cage")
        c14_step("the Ring-Day", 363, 11, 46, :use)
        c14_wait_step(8, "the Ring-Day")
        log("RESULT ring: MEGARING=#{$bag.quantity(:MEGARING)} AGGRONITE=#{$bag.quantity(:AGGRONITE)} " \
            "quest=#{(Prismfall::Trials.state(:OS_RING_DAY) rescue '?').inspect}")
        c14_step("the badge case", 363, 6, 28, :use)
        c14_wait_step(9, "the badge case")
      end
      if from != "duneholt"
        # --- the raid
        f = c14_run(9000) { c14_selfsw("The Raid (Ch14)") && c14_idle? }
        log("RESULT the raid + Willing: telemetry=#{(pf_choice(:ch14_telemetry) rescue nil).inspect} S138=#{$game_switches[138]} " \
            "raid=#{c14_selfsw('The Raid (Ch14)').inspect} frames=#{f}")
        c14_step("Thistle holds", 363, 24, 9, :touch)
        f = c14_run(3000) { c14_idle? && (pfm?(:ch14_thistle_held) rescue false) }
        log("RESULT shaft: held=#{(pfm?(:ch14_thistle_held) rescue nil).inspect} battles=#{Ch14Cap.battles.last.inspect} " \
            "partner_after=#{$PokemonGlobal.partner.inspect} frames=#{f}")
        c14_fail("the shaft-head was not held") if !(pfm?(:ch14_thistle_held) rescue false)
        # --- the Darkglass side: 784 (the breaker, the hoist lever), 785 (the relay, the fuse box), the gallery
        c14_travel([784], "the Darkglass passage")
        c14_do("784 the junction breaker", 784, [[10, 28]])
        c14_do("784 the hoist lever", 784, [[45, 25]])
        log("RESULT 784: S897=#{$game_switches[897]} S898=#{$game_switches[898]}")
        c14_travel([785], "the deep shaft")
        c14_do("785 the relay circuit", 785, [[10, 30]])
        c14_do("785 the fuse box", 785, [[45, 25]])
        log("RESULT 785: S899=#{$game_switches[899]} S900=#{$game_switches[900]} fault=#{pf_choice(:ch13_fault).inspect} " \
            "casing=#{pfm_has?(:SPLITTER_CASING).inspect} IRONREACH_EVIDENCE=#{(pf_flag(:IRONREACH_EVIDENCE) rescue nil).inspect}")
        n0 = Ch14Cap.battles.length
        Ch14Cap.travel = true
        ok, f = c14_go((25..29).map { |x| [x, 17] }, :touch, 20000, exact: true)
        Ch14Cap.travel = false
        f += c14_run(30000) { $game_switches[139] && $game_map.map_id == 363 && c14_selfsw("Ch14 Raid Aftermath Controller") && c14_idle? }
        log("RESULT Marchetti: ok=#{ok} choice=#{(pf_choice(:ch14_marchetti) rescue nil).inspect} " \
            "MARCHETTI_TURNED=#{(pf_flag(:MARCHETTI_TURNED) rescue nil).inspect} battles=#{Ch14Cap.battles[n0..-1].inspect} #{c14_state} frames=#{f}")
        c14_fail("Marchetti: not on CH14_STEP 10 with S139 in the refuge") if !$game_switches[139] || $game_variables[135] != 10 || $game_map.map_id != 363
        log("RESULT aftermath: selfA=#{c14_selfsw('Ch14 Raid Aftermath Controller').inspect} " \
            "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect}")
        # --- the transit south, on foot: Cragholm, the Vertebrae, the Jawbone Ridge, Vigil, Hindmoor's edge, the Dry Tide
        c14_shots_off
        c14_travel([360, 773, 780, 770, 781, 810, 930], "the transit south")
        c14_shots_on
        c14_do("Zainab at the fire", 930, [[22, 12]])
        c14_travel([810, 200], "the Dry Tide to Duneholt")
        c14_scene("Duneholt at the War's Edge (Ch14)", "war's edge")
        c14_fail("V109 is not 1 after the bazaar") if $game_variables[109] != 1
        c14_edge(8, 205, "the palace quarter")
        c14_travel([206], "the palace doors")
        c14_wait_step(11, "the Lease")
        c14_travel([205], "out of the hall")
        c14_edge(2, 200, "back to the bazaar")
        c14_travel([201], "the Gale Post")
        c14_scene("Mail-call: Marisol (Ch14)", "Marisol's letter", 3000)
        c14_travel([200, 209], "the Dig Lab")
        c14_scene("Sahar, sleeves rolled (Ch14)", "Sahar", 3000)
        c14_travel([200], "out of the Dig Lab")
        c14_edge(6, 204, "the Aquifer Quarter")
      end
      # --- down the dry well: the Undersands (the two obelisks), the glyph chamber, Groudon
      c14_do("the dry well", 204, [[21, 18]], :use, want: 783)
      c14_do("783 the west obelisk", 783, [[11, 31]])
      c14_do("783 the east obelisk", 783, [[46, 38]])
      log("RESULT 783: S894=#{$game_switches[894]} S895=#{$game_switches[895]}")
      n0 = Ch14Cap.battles.length
      Ch14Cap.travel = true
      ok, f = c14_go([[27, 11]], :use, 20000)
      Ch14Cap.travel = false
      f += c14_run(30000) { $game_switches[140] && $game_map.map_id == 204 && c14_selfsw("The Well-head (Ch14)") && c14_idle? }
      log("RESULT Groudon: ok=#{ok} battles=#{Ch14Cap.battles[n0..-1].inspect} caught=#{$player.party.any? { |pk| pk.species == :GROUDON }} " \
          "well-head=#{c14_selfsw('The Well-head (Ch14)').inspect} #{c14_state} frames=#{f}")
      c14_fail("Groudon: not on CH14_STEP 12 with S140 and V109 2 at the well-head") if !$game_switches[140] || $game_variables[135] != 12 || $game_variables[109] != 2 || $game_map.map_id != 204
      # --- Hindmoor: back through the bazaar, the Dry Tide, the track
      c14_edge(4, 200, "the bazaar")
      c14_travel([810, 781], "to Hindmoor")
      c14_wait_step(13, "Who'd Sponsor a Graveyard?", 12000)
      c14_settle(6000)
      log("RESULT chapter close: #{c14_state} STORY_CHAPTER=#{$game_variables[102]} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} secs=#{(System.uptime - t0).round(1)} battles=#{Ch14Cap.battles.length}")
      c14_fail("Hindmoor: STORY_CHAPTER is not 15") if $game_variables[102] != 15
      c14_chain_save("ch14_end") if from == ""
      c14_run(60, 60) { true }
      self.auto = false
      stop
      log("done")
    end
  end
  # every change of CH14_STEP as it happens (which map, which event); a heartbeat every 600 frames
  module Graphics
    @c14_tick = 0
    @c14_step = nil
    class << self
      alias c14_update update unless method_defined?(:c14_update)
      def update
        c14_update
        @c14_tick += 1
        Ch14Cap.visited << $game_map.map_id if $game_map && Ch14Cap.visited.last != $game_map.map_id
        if $game_variables && DemoRun.started && $game_variables[135] != @c14_step
          DemoRun.log("RESULT step #{@c14_step.inspect} -> #{$game_variables[135]} on map #{$game_map&.map_id} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c14_step.nil?
          @c14_step = $game_variables[135]
        end
        return if @c14_tick % 600 != 0 || !DemoRun.started
        it = $game_system.map_interpreter
        DemoRun.log("tick #{@c14_tick} map=#{$game_map&.map_id} pos=#{$game_player&.x},#{$game_player&.y} run=#{it.running?} " \
                    "ev=#{it.instance_variable_get(:@event_id)} idx=#{it.instance_variable_get(:@index)} msg=#{$game_temp.message_window_showing} " \
                    "battle=#{$game_temp.in_battle} forcing=#{$game_player.move_route_forcing} moving=#{$game_player.moving?}") rescue nil
      end
    end
  end
  module Input
    class << self
      alias c14_trigger? trigger? unless method_defined?(:c14_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto       # one press every 45 frames, used up by the first caller
          if $game_player && $game_player.instance_variable_get(:@c14_use)
            $game_player.instance_variable_set(:@c14_use, false)
            @c14_used = DemoRun.frame
            return true
          end
          return false if Ch14Cap.travel && !$game_temp.message_window_showing && !$game_temp.in_battle
          return false if Ch14Cap.mute && !$game_temp.message_window_showing && !$game_temp.in_battle
          return false if DemoRun.frame % 45 != 0 || @c14_used == DemoRun.frame
          @c14_used = DemoRun.frame
          return true
        end
        return c14_trigger?(button)
      end
    end
  end
  alias c14_pbShowCommands pbShowCommands unless defined?(c14_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      pick = if commands.include?("Let him look.") then (ENV["CH14_WILLING"] || "1").to_i      # "No."
             elsif commands.include?("Feed it lies.") then (ENV["CH14_TELEMETRY"] || "1").to_i  # :sabotage
             elsif commands.include?("Show her the evidence.") then (ENV["CH14_EVIDENCE"] || "0").to_i
             else Ch14Cap.picks.shift || 0                                                       # Yes
             end
      pick = [[pick, 0].max, commands.length - 1].min
      DemoRun.log("choice #{pick}: #{commands[pick]}")
      20.times { Graphics.update }
      return pick
    end
    return c14_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c14_pbCommandPhase pbCommandPhase unless method_defined?(:c14_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}/#{t.version rescue '?'}" }
        names += (@player || [])[1..-1].to_a.map { |t| "ally #{t.trainer_type}/#{t.name}" } rescue nil
        names = ["wild #{(pbParty(1).map { |pk| "#{pk.species} #{pk.level}" }.join(' + ') rescue '?')}"] if names.empty?
        DemoRun.log("battle vs #{names.join(' + ')}")
        Ch14Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c14_pbCommandPhase
    end
  end
end
