#===============================================================================
# Ch15 "The Hollow Cathedral" in the real engine, dev tool (mapgen/layouts/story_ch15.py on Gemini's maps).
# ONE continuous walk from Chapter 14's end (/home/claude/prismfall_chain/ch14_end.rxdata, written by ch14/010's walk:
# Hindmoor's border stones on 781, CH14_STEP 13, STORY_CHAPTER 15) to Chapter 15's (ch15_end.rxdata): every step of
# CH15_STEP (V136) 0 -> 12 through events on the maps, every map change through a warp, a door or a map edge the player
# walks onto, or a transfer a map event makes (the convoy's follow sequence, Odessa's skiff); nothing set by hand.
#   781 Hindmoor -> the track -> 810 the Dry Tide -> 200 the green awnings: War 2 (:war_convoy; the convoy's cut to 930,
#   926, the Convoy marker on 925) -> west into the steam, the sledges in your footprints, the patrol (auto-won) -> the
#   west edge -> 920 the trench-head, Frigibax "Sledge" (-> 1), Odessa's skiff -> 780 the Jawbone Ridge -> 770 -> 771
#   the Siege news (-> 2) -> 770 -> 781 -> 790 -> 380 "Louder" (-> 3) -> 383 Vane Hall, the five rooms (-> 4) -> 380
#   the Cathedral doors -> Gym 14 on the proof's routes (puzzles/cathedral.py): 390 the teach pew, 391 one pew north
#   onto the crypt mark, Bell 3, 392 over the pew, 393 the hand-bell and the echo to Plate C, pew 1 to Plate B, pew 2
#   to the crack, the Sanctum Bell, Plate A -> 394 Ysolde (auto-won; double; badge 14, TM30; -> 5) -> 391 CE-1 (S141;
#   -> 6) -> the loft ("Go."), K6 by itself (auto-won; :ch15_kestrel; S142, V114 3; -> 7) -> 390 -> 380 the moor's edge,
#   Morwen's grave (MORWEN'S RING; -> 8), Odessa -> 926 the drop -> 924 -> 928 The Taken (:war_prisoner; -> 9), the
#   caravan well on 926 (:exchange), the skiff home -> 380 -> 800 -> 804 -> 805 the door into the sky (-> 10) -> 806
#   Giratina (auto-won; S143; -> 11) -> 808 the Hush's far edge (-> 12, STORY_CHAPTER 16).
# CH15_FROM=hindmoor starts from Ch14's end state BUILT BY HAND (for use while ch14_end.rxdata does not exist; the log
# says "BY HAND", and no ch15_end is written). Battles are auto-won by the harness.
# Choices: CH15_CONVOY (default 0 :relief), CH15_PRISONER (1 :exchange; 0 :free, 2 :leave), CH15_KESTREL (2 :resolve).
# Frames only with CH15_SHOTS=1 (every CH15_EVERY-th, default 120); delete frames/ch15_story* and
# game/Captures/ch15_story* after. RESULT lines in demo.log ("RESULT step a -> b on map M (event E)" for every change
# of CH15_STEP as it happens); a failed stage stops (FAIL).
#   python3 -I mapgen/export_tilesets_rxdata.py
#   cp maps_out/Data/Map{200,380,381,383,384,390,391,392,393,394,770,771,780,781,790,800,804,805,806,808,810,920,924,925,926,928,930}.rxdata \
#      maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt "$RUN/game/Data/"
#   RUN_TIMEOUT=3600 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch15/010_Ch15StoryCapture.rb --plan ch15story
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch15story")
  module Ch15Cap
    @choices = (ENV["CH15_CHOICES"] || "0,1,1,0").split(",").map(&:to_i)
    @battles = []
    @picks = []           # a step's own prompt answers (gym levers); when empty, the next of @choices
    @gym = false
    @mute = false         # a gym device is being used: USE is pressed only for a message box (one use, not three)
    @visited = []         # maps the player has been on since the last c15_travel hop began
    @travel = false       # walking: USE only for message boxes and battles
    CHAIN_DIR = "/home/claude/prismfall_chain"
    class << self; attr_accessor :choices, :battles, :picks, :gym, :mute, :visited, :travel, :free_touch; end
  end
  class << DemoRun
    alias c15_log0 log unless method_defined?(:c15_log0)
    def log(msg); c15_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    def c15_shots_on
      return if ENV["CH15_SHOTS"] != "1"
      if !@c15_dir
        record("ch15_story"); @c15_dir = @rec
      else
        @rec = @c15_dir                                  # resume without starting the count again
      end
    end
    def c15_shots_off; @rec = nil; end

    def c15_run(limit, min = 30)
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

    def c15_idle?; return !c15_busy?; end

    def c15_fail(msg)
      log("FAIL #{msg}")
      self.auto = false
      stop
      log("done")
      exit
    end

    def c15_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting) || $game_player.instance_variable_get(:@bumping)
    end

    C15_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    # the first step toward (tx, ty) itself (exact: true) or a tile next to it, round every event that blocks;
    # 0 = there already, nil = no way
    def c15_route(tx, ty, exact)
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
        C15_DIRS.each do |d, (dx, dy)|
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
    def c15_walk(tx, ty, how = :use, picks = [], limit = 6000, from: nil)
      map0 = $game_map.map_id
      f = 0; stuck = 0; acting = false; seen = false
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return [false, f] if f > limit
        busy = c15_busy?
        seen = true if busy && acting
        next if busy
        if $game_map.map_id != map0                      # the event started on arrival (the USE press) and moved us on
          Ch15Cap.mute = false
          return [true, f]
        end
        if acting
          next if !seen && f < limit - 1 && (@c15_wait = (@c15_wait || 0) + 1) < (Ch15Cap.mute ? 12 : 120)
          @c15_wait = 0
          Ch15Cap.mute = false
          return [true, f]
        end
        d = from ? c15_route(from[0], from[1], true) : c15_route(tx, ty, false)
        if d.nil?
          stuck += 1
          return [false, f] if stuck > 90
          next
        end
        stuck = 0
        if d == 0
          dx, dy = tx - $game_player.x, ty - $game_player.y
          dir = (dx > 0) ? 6 : (dx < 0) ? 4 : (dy > 0) ? 2 : 8
          Ch15Cap.picks = picks.dup
          acting = true
          @c15_wait = 0
          if how == :touch
            $game_player.move_generic(dir)
          else
            $game_player.turn_generic(dir)
            if Ch15Cap.gym                               # mirrors, boulders, levers: exactly one use
              Ch15Cap.mute = true
              $game_player.check_event_trigger_there([0, 1, 2])
            end
          end
          next
        end
        $game_player.move_generic(d)
      end
    end

    def c15_state
      return "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} CH15_STEP=#{$game_variables[136]} " \
             "S141=#{$game_switches[141]} S142=#{$game_switches[142]} S143=#{$game_switches[143]} V102=#{$game_variables[102]}"
    end

    def c15_step(label, map, tx, ty, how, picks = [], want = nil, from: nil)
      c15_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      ok, f = c15_walk(tx, ty, how, picks, from: from)
      log("RESULT #{label}: ok=#{ok} #{c15_state} frames=#{f}")
      c15_fail("#{label} did not finish") if !ok
      c15_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    def c15_wait_step(n, label, limit = 9000)
      f = c15_run(limit) { $game_variables[136] >= n && c15_idle? }
      log("RESULT #{label}: #{c15_state} frames=#{f}")
      c15_fail("#{label} never reached CH15_STEP #{n}") if $game_variables[136] < n
    end

    def c15_settle(limit = 4000)
      c15_run(limit, 20) { c15_idle? && !$game_map.events.values.any?(&:starting) }
    end

    def c15_names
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

    def c15_selfsw(name, ch = "A")
      ev = $game_map.events.values.find { |e| e.name == name }
      return nil if !ev
      return $game_self_switches[[$game_map.map_id, ev.id, ch]]
    end

    def c15_solid
      blocked = {}
      $game_map.events.each_value do |e|
        next if Ch15Cap.free_touch && e.through             # inside the gym: plates, ghost-wall mist and bridges are walked on
        next if e.through && e.trigger != 1 && e.trigger != 2
        blocked[[e.x, e.y]] = true if e.character_name.to_s != "" || e.trigger == 1 || e.trigger == 2
      end
      return blocked
    end

    def c15_can_step?(x, y, d)
      return $game_player.can_move_from_coordinate?(x, y, d) if $game_player.respond_to?(:can_move_from_coordinate?)
      return $game_player.passable?(x, y, d)
    end

    # steps to a tile next to one of `targets` (or onto it with exact: true) and the last facing; nil = no way
    def c15_plan(targets, exact = false)
      blocked = c15_solid
      goal = {}
      targets.each do |tx, ty|
        if exact
          goal[[tx, ty]] = nil
        else
          C15_DIRS.each { |d, (dx, dy)| goal[[tx - dx, ty - dy]] ||= d }
        end
        blocked.delete([tx, ty])
      end
      start = [$game_player.x, $game_player.y]
      return [[], goal[start]] if goal.key?(start)
      prev = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C15_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if prev.key?(n) || !$game_map.valid?(n[0], n[1]) || blocked[n]
          next if !c15_can_step?(c[0], c[1], d)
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

    def c15_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      f = 0; replans = 0
      loop do
        f += c15_run(40000, 1) { c15_idle? }
        return [false, f] if f > limit
        return [true, f] if $game_map.map_id != map0
        plan = c15_plan(targets, exact)
        if plan.nil?
          replans += 1
          return [false, f] if replans > 20
          f += c15_run(30, 30) { true }
          next
        end
        dirs, face = plan
        moved_all = true
        dirs.each do |d|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += c15_run(40000, 1) { c15_idle? }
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
        if how == :touch then $game_player.move_generic(face) else $game_player.turn_generic(face); c15_run(6, 6) { true }; $game_player.instance_variable_set(:@c15_use, true) end
        f += c15_run(60, 8) { c15_busy? }
        f += c15_run(limit, 1) { c15_idle? }
        return [true, f]
      end
    end

    def c15_warps_to(target)
      $game_map.events.values.select do |e|
        list = e.list rescue nil
        next false if !list
        list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == target) ||
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{target}\b/)
        end
      end
    end

    def c15_travel(maps, label = nil)
      maps.each do |m|
        next if $game_map.map_id == m
        from = $game_map.map_id
        ws = c15_warps_to(m)
        c15_fail("#{label || 'travel'}: no exit from #{from} to #{m}") if ws.empty?
        Ch15Cap.travel = true
        Ch15Cap.visited = []
        ok, f = c15_go(ws.map { |e| [e.x, e.y] }, :touch, 40000)
        Ch15Cap.travel = false
        c15_run(900, 5) { Ch15Cap.visited.include?(m) && !$game_temp.player_transferring }
        log("RESULT walk #{from} -> #{m}: ok=#{ok} #{c15_state} via=#{Ch15Cap.visited.inspect} battles=#{Ch15Cap.battles.length} frames=#{f}")
        c15_fail("#{label || 'travel'}: stuck on #{from}, not on #{m}") if !Ch15Cap.visited.include?(m)
        break if $game_map.map_id != m
        c15_run(20000, 20) { c15_idle? }
      end
    end

    def c15_chain_save(name)
      Dir.mkdir(Ch15Cap::CHAIN_DIR) if !Dir.exist?(Ch15Cap::CHAIN_DIR)
      Game.save("#{Ch15Cap::CHAIN_DIR}/#{name}.rxdata", safe: true)
      log("RESULT chain saved #{Ch15Cap::CHAIN_DIR}/#{name}.rxdata: #{c15_state}")
    end

    def c15_chain_load(name)
      path = "#{Ch15Cap::CHAIN_DIR}/#{name}.rxdata"
      return false if !File.exist?(path)
      SaveData.mark_values_as_unloaded
      Game.load(SaveData.read_from_file(path))
      c15_names
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT start: loaded #{path}: badges=#{$player.badge_count} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c15_state}")
      return true
    end


    # a use / touch through the travelling walker (touch tiles and warps on the way are walked round)
    def c15_do(label, map, targets, how = :use, want: nil, limit: 20000, picks: [])
      c15_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch15Cap.picks = picks.dup
      Ch15Cap.travel = true
      ok, f = c15_go(targets, how, limit)
      Ch15Cap.travel = false
      f += c15_settle(20000)
      log("RESULT #{label}: ok=#{ok} #{c15_state} frames=#{f}")
      c15_fail("#{label} did not finish") if !ok
      c15_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # off the map's edge (8 north, 2 south, 4 west, 6 east) onto the connected map
    def c15_edge(dir, want, label = nil)
      from = $game_map.map_id
      w, h = $game_map.width, $game_map.height
      cells = case dir
              when 8 then (0...w).map { |x| [x, 0] }
              when 2 then (0...w).map { |x| [x, h - 1] }
              when 4 then (0...h).map { |y| [0, y] }
              else        (0...h).map { |y| [w - 1, y] }
              end
      cells = cells.select { |x, y| c15_can_step?(x, y, dir) }
      c15_fail("#{label || 'edge'}: no way off map #{from} (dir #{dir})") if cells.empty?
      Ch15Cap.travel = true
      Ch15Cap.visited = []
      ok, f = c15_go(cells, :touch, 40000, exact: true)
      if ok && $game_map.map_id == from
        $game_player.move_generic(dir)
        f += c15_run(900, 5) { $game_map.map_id != from && c15_idle? }
      end
      Ch15Cap.travel = false
      f += c15_settle(20000)
      log("RESULT walk #{from} -> #{want} (the map's edge): ok=#{ok} #{c15_state} battles=#{Ch15Cap.battles.length} frames=#{f}")
      c15_fail("#{label || 'edge'}: on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    def c15_scene(name, label, limit = 9000)
      f = c15_run(limit) { c15_selfsw(name) && c15_idle? }
      log("RESULT #{label}: selfA=#{c15_selfsw(name).inspect} #{c15_state} frames=#{f}")
      c15_fail("#{label} did not play") if !c15_selfsw(name)
    end

    def c15_place(map, x, y, dir)                          # a CH15_FROM start only
      $game_map.setup(map)
      $game_player.moveto(x, y)
      $game_player.instance_variable_set(:@direction, dir)
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
    end

    def c15_ev(name)
      e = $game_map.events.values.find { |v| v.name == name }
      c15_fail("no event #{name.inspect} on map #{$game_map.map_id}") if !e
      return [e.x, e.y]
    end

    def c15_evs(prefix)
      out = $game_map.events.values.select { |v| v.name.start_with?(prefix) }.map { |v| [v.x, v.y] }
      c15_fail("no event #{prefix.inspect}* on map #{$game_map.map_id}") if out.empty?
      return out
    end

    # stand on `from`, face `target` (the next square), use it exactly once (a pew, a bell)
    def c15_use_from(label, map, from, target, picks = [], want: nil)
      c15_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch15Cap.travel = true
      ok, f = c15_go([from], :use, 20000, exact: true)
      if ok && $game_map.map_id == map
        dx, dy = target[0] - $game_player.x, target[1] - $game_player.y
        ok = (dx.abs + dy.abs == 1)
        if ok
          Ch15Cap.picks = picks.dup
          $game_player.turn_generic((dx > 0) ? 6 : (dx < 0) ? 4 : (dy > 0) ? 2 : 8)
          c15_run(6, 6) { true }
          $game_player.check_event_trigger_there([0, 1, 2])
          f += c15_run(60, 8) { c15_busy? }
          f += c15_settle(20000)
        end
      end
      Ch15Cap.travel = false
      log("RESULT #{label}: ok=#{ok} #{c15_state} frames=#{f}")
      c15_fail("#{label} did not finish") if !ok
      c15_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # walk onto one of the squares (a touch tile, a plate, a doorway, a room)
    def c15_onto(label, map, cells, want: nil, picks: [])
      c15_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      Ch15Cap.picks = picks.dup
      Ch15Cap.travel = true
      ok, f = c15_go(cells, :touch, 20000, exact: true)
      Ch15Cap.travel = false
      f += c15_settle(20000)
      log("RESULT #{label}: ok=#{ok} #{c15_state} frames=#{f}")
      c15_fail("#{label} did not finish") if !ok
      c15_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    # the named event, used or walked into as its page asks
    def c15_poke(label, map, name, want: nil, picks: [])
      c15_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      e = $game_map.events.values.find { |v| v.name == name }
      c15_fail("no event #{name.inspect} on map #{map}") if !e
      c15_do(label, map, [[e.x, e.y]], (e.trigger == 0) ? :use : :touch, want: want, picks: picks)
    end

    def c15_until(label, limit = 60000)
      f = c15_run(limit) { yield && c15_idle? }
      ok = yield ? true : false
      log("RESULT #{label}: ok=#{ok} #{c15_state} frames=#{f}")
      c15_fail("#{label}: not reached") if !ok
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      from = ENV["CH15_FROM"].to_s
      log("ch15 story capture boot ok; from=#{from.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c15_names
      t0 = System.uptime
      self.every = (ENV["CH15_EVERY"] || "120").to_i
      resumed = false
      at_barrow = false
      if from == "" && ENV["CH15_RESUME"].to_s == "2" && c15_chain_load("ch15_mid_barrow")
        # a third sitting: the save this same walk wrote on the Noonless Road (CH15_STEP 9); reports say so
        resumed = true
        at_barrow = true
        log("RESULT resumed from ch15_mid_barrow, written earlier by this same walk (ch14_end -> ch15_mid_gym -> here)")
      elsif from == "" && ENV["CH15_RESUME"].to_s == "1" && c15_chain_load("ch15_mid_gym")
        # a second sitting: the save this same walk wrote outside the Cathedral (CH15_STEP 4), from ch14_end; reports say so
        resumed = true
        log("RESULT resumed from ch15_mid_gym, written earlier by this same walk from ch14_end")
      elsif from == ""
        c15_fail("no save ch14_end in #{Ch15Cap::CHAIN_DIR} (the Ch14 walk writes it); CH15_FROM=hindmoor walks from a hand-built copy of that state") if !c15_chain_load("ch14_end")
      elsif from == "hindmoor"                             # Ch14's end state, BUILT BY HAND (not the chain; the log says so)
        pbChangePlayer(1)
        $player.name = "Wren"
        $player.party = [DemoRun.mon(:SWAMPERT, 66, [:SURF, :EARTHQUAKE, :ICEBEAM, :STRENGTH]),
                         DemoRun.mon(:GARDEVOIR, 66, [:PSYCHIC, :MOONBLAST, :THUNDERBOLT, :PROTECT])]
        13.times { |i| $player.badges[i] = true }
        $game_variables[101] = 4; $game_variables[102] = 15; $game_variables[134] = 10; $game_variables[115] = 2
        $game_variables[135] = 13; $game_variables[136] = 0; $game_variables[109] = 2
        [138, 139, 140].each { |s| $game_switches[s] = true }
        c15_place(781, 40, 61, 8)
        pf_choose(:ch13_fault, :rowan); pf_choose(:ch14_telemetry, :sabotage); pf_choose(:ch14_marchetti, :none)
        pfm_set(:ch14_thistle_held)
        log("RESULT BY HAND (CH15_FROM=hindmoor: Ch14's end state on 781 built by hand, NOT the chain save): #{c15_state}")
      else c15_fail("CH15_FROM=#{from}?")
      end
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      self.auto = true
      c15_shots_on
      c15_run(40, 40) { true }
      if !resumed
        # --- Hindmoor's border stones: south by the track, the Dry Tide, Duneholt's bazaar at first light
        c15_travel([810, 200], "the track south, the Dry Tide")
        c15_settle
        c15_onto("the green awnings (War 2)", 200, c15_evs("Green awnings"))
        c15_until("the convoy: the camp, the dunes, the Convoy marker") { $game_map.map_id == 925 && pfm_get(:ch15_convoy) == :steam }
        log("RESULT :war_convoy = #{pf_choice(:war_convoy).inspect}; sledges following=#{(!pf_echo_follow(:off?)).inspect}")
        # --- point into the steam: the patrol drops in on the way; off the west edge, the trench-head, the skiff
        n0 = Ch15Cap.battles.length
        c15_edge(4, nil, "into the steam")
        c15_until("the patrol, the trench-head (-> 1), Odessa's skiff") { $game_variables[136] >= 1 && $game_map.map_id == 780 }
        log("RESULT convoy: battles=#{Ch15Cap.battles[n0..-1].inspect} convoy=#{pfm_get(:ch15_convoy).inspect} " \
            "Sledge=#{$player.party.find { |pk| pk.species == :FRIGIBAX }&.name.inspect}")
        # --- the Jawbone Ridge on foot: Vigil, the Center's board
        c15_travel([770, 771], "the Jawbone Ridge, Vigil")
        c15_wait_step(2, "the Siege news")
        c15_settle
        c15_travel([770, 781, 790, 380], "Hindmoor, the Downflame Road")
        c15_wait_step(3, "Louder", 30000)
        c15_settle
        # --- Vane Hall: the five rooms in the night's order
        c15_travel([383], "up the hill")
        c15_scene("Vane Hall (entrance)", "Vane Hall: Kestrel in the hall")
        [[2, 14, 9, 23], [11, 6, 21, 10], [23, 6, 30, 10], [23, 14, 30, 23], [11, 14, 21, 22]].each_with_index do |(x1, y1, x2, y2), i|
          cells = (x1..x2).flat_map { |x| (y1..y2).map { |y| [x, y] } }
          Ch15Cap.travel = true
          ok, f = c15_go(cells, :touch, 20000, exact: true)
          Ch15Cap.travel = false
          done = -> { (i == 4) ? $game_variables[136] >= 4 : pfm_get(:vane_step).to_i == i + 1 }
          f += c15_run(12000) { done.call && c15_idle? }
          log("RESULT Vane Hall room #{i + 1}: ok=#{ok} vane_step=#{pfm_get(:vane_step).inspect} #{c15_state} frames=#{f}")
          c15_fail("Vane Hall room #{i + 1} did not play") if !done.call
        end
        c15_settle
        # --- Gym 14 on the proof's routes (mapgen/puzzles/cathedral.py): one pew bridges the north crypt
        c15_travel([380], "out of Vane Hall")
        c15_chain_save("ch15_mid_gym") if from == ""
      end
      if !at_barrow
        c15_onto("the Cathedral doors", 380, [c15_ev("Hollow Cathedral Gym 14 Door (390)")], want: 390)
        Ch15Cap.free_touch = true
        n0 = Ch15Cap.battles.length
        c15_use_from("390 the teach pew, east onto the plate", 390, [10, 10], [11, 10])
        c15_fail("390: S373 is off") if !$game_switches[373]
        c15_onto("390 the Grand Nave Arch", 390, [c15_ev("Door to Living Nave (391)")], want: 391)
        c15_use_from("391 the north pew, north onto the crypt mark", 391, [16, 13], [16, 12])
        log("RESULT 391 pews: #{%w[Pew1L Pew2L Pew3L].map { |n| c15_ev(n) }.inspect}")
        c15_use_from("391 Bell 3, rung from the north", 391, [18, 13], [18, 14], want: 392)
        # the swap leaves you on 392's (18, 13) facing its twin Bell 3, which rings you back to 391: the settle must not
        # press (2026-12-15, the chain walk from New Game: a press landed inside it and the walk looked for 392's door on 391)
        Ch15Cap.mute = true
        c15_run(60, 60) { true }
        Ch15Cap.mute = false
        log("RESULT after Bell 3: map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y}")
        c15_onto("392 over the pew to the crypt door", 392, [c15_ev("Door to Requiem Crypt (393)")], want: 393)
        c15_use_from("393 the hand-bell (recording)", 393, [18, 15], [18, 16])
        c15_onto("393 onto Plate C: the echo walks", 393, [[23, 12]])
        log("RESULT 393 echo: on C=#{pf_echo_follow(:echo_at?, "Morwen's echo", 23, 12).inspect} steps=#{$game_variables[370]}")
        [[[8, 16], [8, 15]], [[8, 15], [8, 14]], [[8, 14], [8, 13]], [[9, 12], [8, 12]], [[8, 12], [7, 12]]].each_with_index do |(a, b), i|
          c15_use_from("393 pew 1, push #{i + 1}", 393, a, b)
        end
        [[[12, 14], [12, 13]], [[12, 13], [12, 12]], [[11, 11], [12, 11]], [[12, 11], [13, 11]]].each_with_index do |(a, b), i|
          c15_use_from("393 pew 2, push #{i + 1}", 393, a, b)
        end
        log("RESULT 393 pews: #{c15_ev('CryptPew1').inspect} #{c15_ev('CryptPew2').inspect}")
        c15_use_from("393 the Sanctum Bell (Dead Phase)", 393, [14, 20], [14, 19])
        c15_onto("393 over the pew to Plate A", 393, [[14, 9]])
        c15_fail("393: the gate did not open (S371)") if !$game_switches[371]
        c15_onto("393 the gate, the arena door", 393, [c15_ev("Door to Warden Arena (394)")], want: 394)
        Ch15Cap.free_touch = false
        c15_poke("Ysolde (Gym 14)", 394, "Warden Ysolde Ashgrave")
        c15_until("Gym 14 (-> 5), the echo CE-1 (-> 6)") { $game_variables[136] >= 6 && $game_map.map_id == 391 }
        log("RESULT gym 14: badge14=#{$player.badges[13].inspect} TM30=#{$bag.quantity(:TM30)} S141=#{$game_switches[141]} " \
            "battles=#{Ch15Cap.battles[n0..-1].inspect} pews home=#{%w[Pew1L Pew2L Pew3L].map { |n| c15_ev(n) }.inspect}")
        c15_fail("Gym 14: no badge / no S141") if !$player.badges[13] || !$game_switches[141]
        # --- the loft ("Go."): K6 by itself
        c15_poke("the Choir loft: Go.", 391, "Choir Loft Ines Echo (GO_ECHO)", picks: [1])
        c15_wait_step(7, "K6", 60000)
        c15_settle
        log("RESULT K6: :ch15_kestrel=#{pf_choice(:ch15_kestrel).inspect} V114=#{$game_variables[114]} S142=#{$game_switches[142]} battle=#{Ch15Cap.battles.last.inspect}")
        # --- out of the Cathedral: the moor's edge, Morwen's grave
        c15_travel([390, 380], "out of the Cathedral")
        c15_scene("Moors Edge Post-K6 Autorun", "the moor's edge", 30000)
        c15_poke("Morwen's grave: Edda", 380, "Captain Edda at Morwens Grave")
        c15_wait_step(8, "Morwen's Ring")
        c15_settle
        log("RESULT ring: MORWENSRING=#{$bag.quantity(:MORWENSRING)}")
        # --- War 3: the skiff, the drop on the Glass Dunes, the Siege Camp, the Command Pavilion
        c15_poke("Odessa at the mooring", 380, "Odessa at Gale Post Skiff", want: 926)
        c15_travel([924, 928], "the drop, the Siege Camp, the war-tent")
        c15_until("The Taken (-> 9), the skiff home") { $game_variables[136] >= 9 && $game_map.map_id == 380 }
        log("RESULT :war_prisoner = #{pf_choice(:war_prisoner).inspect} taken=#{pfm_get(:ch15_taken).inspect} via=#{Ch15Cap.visited.inspect} battle=#{Ch15Cap.battles.last.inspect}")
        c15_chain_save("ch15_mid_barrow") if from == ""
      end
      # --- the Noonless Road, the Barrow of the Wardens, the Sanctum, the door into the sky
      c15_travel([800, 804], "the Noonless Road, the Barrow")
      # the Barrow's own lock (found by the first walk: it stood at the sealed stair): both Vigil Braziers lit
      # (S762, S763) unseal the north stair to the Sanctum
      c15_poke("the West Vigil Brazier", 804, "West Vigil Brazier")
      c15_poke("the East Vigil Brazier", 804, "East Vigil Brazier")
      log("RESULT 804 braziers: S762=#{$game_switches[762]} S763=#{$game_switches[763]}")
      c15_travel([805], "the Sanctum stair")
      c15_onto("the barrow-door into the sky", 805, c15_evs("Barrow-Door Into the Sky"), want: 806)
      c15_fail("the barrow-door: CH15_STEP is not 10") if $game_variables[136] != 10
      # --- Giratina
      n0 = Ch15Cap.battles.length
      c15_poke("the torn pane: Giratina", 806, "Giratina Reverse Depths Boss")
      c15_wait_step(11, "Giratina", 60000)
      c15_settle
      log("RESULT Giratina: S143=#{$game_switches[143]} battles=#{Ch15Cap.battles[n0..-1].inspect} caught=#{$player.party.any? { |pk| pk.species == :GIRATINA }}")
      # --- the Hush
      c15_travel([808], "the rift")
      c15_onto("the Hush's far edge", 808, c15_evs("Hush Sound Return Trigger"))
      c15_wait_step(12, "the Hush")
      c15_settle(6000)
      log("RESULT chapter close: #{c15_state} STORY_CHAPTER=#{$game_variables[102]} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} secs=#{(System.uptime - t0).round(1)} battles=#{Ch15Cap.battles.length}")
      c15_fail("the Hush: STORY_CHAPTER is not 16") if $game_variables[102] != 16
      c15_chain_save("ch15_end") if from == ""
      c15_run(60, 60) { true }
      self.auto = false
      stop
      log("done")
    end
  end
  # every change of CH15_STEP as it happens (which map, which event); a heartbeat every 600 frames
  module Graphics
    @c15_tick = 0
    @c15_step = nil
    class << self
      alias c15_update update unless method_defined?(:c15_update)
      def update
        c15_update
        @c15_tick += 1
        Ch15Cap.visited << $game_map.map_id if $game_map && Ch15Cap.visited.last != $game_map.map_id
        if $game_variables && DemoRun.started && $game_variables[136] != @c15_step
          DemoRun.log("RESULT step #{@c15_step.inspect} -> #{$game_variables[136]} on map #{$game_map&.map_id} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c15_step.nil?
          @c15_step = $game_variables[136]
        end
        return if @c15_tick % 600 != 0 || !DemoRun.started
        it = $game_system.map_interpreter
        DemoRun.log("tick #{@c15_tick} map=#{$game_map&.map_id} pos=#{$game_player&.x},#{$game_player&.y} run=#{it.running?} " \
                    "ev=#{it.instance_variable_get(:@event_id)} idx=#{it.instance_variable_get(:@index)} msg=#{$game_temp.message_window_showing} " \
                    "battle=#{$game_temp.in_battle} forcing=#{$game_player.move_route_forcing} moving=#{$game_player.moving?}") rescue nil
      end
    end
  end
  module Input
    class << self
      alias c15_trigger? trigger? unless method_defined?(:c15_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto       # one press every 45 frames, used up by the first caller
          if $game_player && $game_player.instance_variable_get(:@c15_use)
            $game_player.instance_variable_set(:@c15_use, false)
            @c15_used = DemoRun.frame
            return true
          end
          return false if Ch15Cap.travel && !$game_temp.message_window_showing && !$game_temp.in_battle
          return false if Ch15Cap.mute && !$game_temp.message_window_showing && !$game_temp.in_battle
          return false if DemoRun.frame % 45 != 0 || @c15_used == DemoRun.frame
          @c15_used = DemoRun.frame
          return true
        end
        return c15_trigger?(button)
      end
    end
  end
  alias c15_pbShowCommands pbShowCommands unless defined?(c15_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      pick = if commands.include?("Walk the food in.") then (ENV["CH15_CONVOY"] || "0").to_i         # :relief
             elsif commands.include?("Free her.") then (ENV["CH15_PRISONER"] || "1").to_i            # :exchange
             elsif commands.include?("I was five. She chose.") then (ENV["CH15_KESTREL"] || "2").to_i  # :resolve
             elsif commands.include?("Stay.") then Ch15Cap.picks.shift || 1                           # the loft: Go.
             else Ch15Cap.picks.shift || 0                                                            # Yes
             end
      pick = [[pick, 0].max, commands.length - 1].min
      DemoRun.log("choice #{pick}: #{commands[pick]}")
      20.times { Graphics.update }
      return pick
    end
    return c15_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c15_pbCommandPhase pbCommandPhase unless method_defined?(:c15_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}/#{t.version rescue '?'}" }
        names += (@player || [])[1..-1].to_a.map { |t| "ally #{t.trainer_type}/#{t.name}" } rescue nil
        names = ["wild #{(pbParty(1).map { |pk| "#{pk.species} #{pk.level}" }.join(' + ') rescue '?')}"] if names.empty?
        DemoRun.log("battle vs #{names.join(' + ')}")
        Ch15Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c15_pbCommandPhase
    end
  end
end
