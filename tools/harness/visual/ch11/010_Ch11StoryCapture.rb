#===============================================================================
# Ch11 "The Thaw" in the real engine, dev tool (mapgen/layouts/story_ch11.py on Gemini's Hart Road, Frostfang, Rimeholt
# and Whalebone Keep; plugins/Prismfall Trials/122_Quests_Rimeholt.rb).
#   ONE continuous walk from Chapter 10's end (/home/claude/prismfall_chain/ch10_end.rxdata, the real save ch10/010's
#   walk wrote). No step or flag is set by hand and nothing is teleported: every map change is a real exit walked onto,
#   or a scene's own transfer.
#   281 "Walking Papers" (Juno joins) -> 280 -> 284 the sergeant at the gate -> 693 -> 682 -> 700 (speech one) -> 701
#   (the first snow) -> 704 -> 705 "Those Aren't Caravans" + :war_warning (0 -> 1) -> 712 -> 303 the arrival (-> 2) ->
#   300 the drill and "Toes" (-> 3) -> 301 the Circular -> 306 Eirik -> Gym 10 WALKED (310 / 311 / 312 on the proof's
#   routes) -> 313 Anja (-> 4) -> 301 "Red and Climbing" -> the Thaw night on 300 / 309 (-> 5, Kyogre -> 6) -> 314 dawn ->
#   307 the court (-> 7) -> 300 the Super Rod, Eleven Years at One Hole, the third day (-> 8, WAR_STATE 2) -> the column
#   south: 303 -> 712 -> 705 (Bryn counts) -> 704 (the fork: Juno parts) -> 701 -> 592 -> 580 -> 160 -> 167 the Ebbmouth
#   Strike, :ch11_strike (-> 9) -> back north on foot (160 580 592 590 581 595 594 681 693 682 700 701 704 705 712 303 300
#   304 720 721) -> 730 Anchorhold "LARCH SPEAKS TONIGHT" (-> 10, STORY_CHAPTER 12, aboard to 732) -> saves
#   /home/claude/prismfall_chain/ch11_end.rxdata (after Chapter 12's mail-ship arrival has played on 732).
# Battles are auto-won by the harness. Choices: the war warning by label (CH11_WAR, default 2 = :warn_both), the rest
# in order from CH11_CHOICES (the bench, It's Proof, the Lake Breathes, the three rescues, the court, Torstein; default
# 0,1,1,0,1,0,1,0). CH11_SHOTS=1 records key beats (every CH11_EVERY-th frame, >= 30). CH11_FROM=rimeholt|war re-tests
# from this walk's own saves at the Icewall Gate / on the third day.
#   RUN_TIMEOUT=5400 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch11/010_Ch11StoryCapture.rb --plan rimeholt11
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("rimeholt11")
  module Ch11Cap
    @choices = (ENV["CH11_CHOICES"] || "0,1,1,0,1,0,1,0").split(",").map(&:to_i)
    @battles = []
    @gym = false
    @travel = false
    @visited = []
    class << self; attr_accessor :choices, :battles, :gym, :travel, :visited; end
    # choices by their first option's label: the index to pick
    PICKS = {
      "Tell Bryn to send it again, to the Thane's own hand." => (ENV["CH11_WAR"] || "2").to_i
    }
    CHAIN_DIR = "/home/claude/prismfall_chain"
  end
  class << DemoRun
    alias c11_log0 log unless method_defined?(:c11_log0)
    def log(msg); c11_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    def c11_run(limit, min = 30)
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

    def c11_idle?; return !c11_busy?; end

    def c11_fail(msg)
      log("FAIL #{msg} (#{c11_state})")
      self.auto = false
      stop
      log("done")
      exit!(1)                                       # a plain exit is caught and the engine waits out its timeout
    end

    def c11_state
      "CH11_STEP=#{$game_variables[132]} STORY_CHAPTER=#{$game_variables[102]} map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y}"
    end

    def c11_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting)
    end

    def c11_settle(limit = 3000); c11_run(limit, 20) { c11_idle? }; end

    C9_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    def c11_blocked
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.through
        blocked[[e.x, e.y]] = true if e.character_name.to_s != ""   # a tile event (Gym 9's vine bridges) passes by its tile
      end
      return blocked
    end

    # the PLAYER's passability (bridges over water only from a bridge), not the generic event one
    def c11_can_step?(x, y, d)
      return $game_player.can_move_from_coordinate?(x, y, d) if $game_player.respond_to?(:can_move_from_coordinate?)
      return $game_player.passable?(x, y, d)
    end

    # the player's steps (directions) to a tile next to one of `targets` ([[x, y], ...]) and the last facing; or to
    # the tile itself with exact: true. nil = no way.
    def c11_plan(targets, exact = false)
      blocked = c11_blocked
      goal = {}
      targets.each do |tx, ty|
        if exact
          goal[[tx, ty]] = nil
        else
          C9_DIRS.each { |d, (dx, dy)| goal[[tx - dx, ty - dy]] ||= d }
        end
        blocked.delete([tx, ty])
      end
      start = [$game_player.x, $game_player.y]
      return [[], goal[start]] if goal.key?(start)
      prev = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C9_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if prev.key?(n) || !$game_map.valid?(n[0], n[1]) || blocked[n]
          next if !c11_can_step?(c[0], c[1], d)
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

    # walk next to (tx, ty) and use it (:use), face it (:face) or step onto it (:touch); waits for what it starts
    def c11_walk(tx, ty, how = :use, limit = 6000)
      return c11_go([[tx, ty]], how, limit)
    end

    def c11_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      f = 0; replans = 0
      loop do
        f += c11_run(600, 1) { c11_idle? }
        return [false, f] if f > limit
        return [true, f] if $game_map.map_id != map0
        plan = c11_plan(targets, exact)
        if plan.nil?
          replans += 1
          return [false, f] if replans > 20
          f += c11_run(30, 30) { true }
          next
        end
        dirs, face = plan
        moved_all = true
        dirs.each do |d|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += c11_run(600, 1) { c11_idle? }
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
        case how
        when :touch
          $game_player.move_generic(face)
        when :face
          $game_player.turn_generic(face)
        else
          $game_player.turn_generic(face)
          c11_run(6, 6) { true }
          $game_player.instance_variable_set(:@c11_use, true)
        end
        f += c11_run(60, 8) { c11_busy? }
        f += c11_run(limit, 1) { c11_idle? }
        return [true, f]
      end
    end

    # every event on this map whose live page moves the player to `target` (Transfer Player or a scripted transfer)
    def c11_warps_to(target)
      $game_map.events.values.select do |e|
        list = e.list rescue nil
        next false if !list
        list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == target) ||
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{target}\b/)
        end
      end
    end

    # the border tiles from which one step outward lands on map `target` (Essentials' map connections)
    def c11_edge_targets(target)
      out = []
      w, h = $game_map.width, $game_map.height
      probe = lambda do |bx, by, d, nx, ny|
        nm = ($map_factory.getNewMap(nx, ny) rescue nil)
        out << [bx, by, d] if nm && nm[0] && nm[0].map_id == target
      end
      (0...w).each { |x| probe.call(x, 0, 8, x, -1); probe.call(x, h - 1, 2, x, h) }
      (0...h).each { |y| probe.call(0, y, 4, -1, y); probe.call(w - 1, y, 6, w, y) }
      return out
    end

    def c11_edge(target)
      map0 = $game_map.map_id
      ts = c11_edge_targets(target)
      f = 0
      8.times do
        break if ts.empty? || $game_map.map_id != map0
        ok, ff = c11_go(ts.map { |t| [t[0], t[1]] }, :touch, 40000, exact: true)
        f += ff
        break if $game_map.map_id != map0
        t = ts.find { |x| x[0] == $game_player.x && x[1] == $game_player.y }
        break if !t
        $game_player.move_generic(t[2])
        f += c11_run(600, 4) { c11_idle? }
        ts.delete(t) if $game_map.map_id == map0      # that tile's far side is shut: try another
      end
      return [$game_map.map_id == target, f]
    end

    # walk the real exits map by map: no teleport
    def c11_travel(maps, label = nil)
      maps.each do |m|
        next if $game_map.map_id == m
        from = $game_map.map_id
        ws = c11_warps_to(m)
        if ws.empty?                                 # no door: a map edge (a map connection), walked off like any road
          ok, f = c11_edge(m)
          log("RESULT walk #{from} -> #{m} (map edge): ok=#{ok} #{c11_state} battles=#{Ch11Cap.battles.length} frames=#{f}")
          c11_fail("#{label || 'travel'}: no way from #{from} to #{m}") if $game_map.map_id != m
          c11_settle(20000)
          next
        end
        walk_in = ws.reject { |e| e.trigger == 0 }                # a door you walk into, not a secret you press on
        if walk_in.empty? && !c11_edge_targets(m).empty?          # only a lift you'd have to mend (Brassfall): take the road
          ok, f = c11_edge(m)
          log("RESULT walk #{from} -> #{m} (map edge): ok=#{ok} #{c11_state} battles=#{Ch11Cap.battles.length} frames=#{f}")
          c11_fail("#{label || 'travel'}: no way from #{from} to #{m}") if $game_map.map_id != m
          c11_settle(20000)
          next
        end
        how = walk_in.empty? ? :use : :touch
        ws = walk_in if !walk_in.empty?
        Ch11Cap.travel = true
        Ch11Cap.visited = []
        ok, f = c11_go(ws.map { |e| [e.x, e.y] }, how, 40000)
        Ch11Cap.travel = false
        c11_run(900, 5) { Ch11Cap.visited.include?(m) && !$game_temp.player_transferring }
        log("RESULT walk #{from} -> #{m}: ok=#{ok} #{c11_state} via=#{Ch11Cap.visited.inspect} battles=#{Ch11Cap.battles.length} frames=#{f}")
        c11_fail("#{label || 'travel'}: stuck on #{from}, not on #{m}") if !Ch11Cap.visited.include?(m)
        break if $game_map.map_id != m             # a scene there moved you on (the cage): the rest of the list is moot
        c11_settle(20000)
      end
    end

    # replay a solver route (puzzles/pit.py) step by step, exactly as the proof walked it
    C9_KEY = { "U" => 8, "D" => 2, "L" => 4, "R" => 6 }
    def c11_replay(label, route)
      c11_fail("no route for #{label}") if route.to_s.empty?
      route.each_char.with_index do |ch, i|
        c11_run(600, 1) { c11_idle? }
        $PokemonMap.strengthUsed = true if $PokemonMap          # Strength is out (the boulders' own check)
        d = C9_KEY[ch.upcase]
        if ch == ch.upcase
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          c11_run(600, 1) { c11_idle? }
          moved = ($game_player.x != x0 || $game_player.y != y0)
          log("RESULT #{label} step #{i} #{ch}: did not move at #{x0},#{y0}") if !moved
        else
          $game_player.turn_generic(d)
          c11_run(10, 2) { true }
          $game_player.instance_variable_set(:@c11_use, true)
          c11_run(900, 50) { c11_idle? }
        end
      end
      c11_run(600, 1) { c11_idle? }
      log("RESULT #{label}: route #{route.length} done at #{$game_player.x},#{$game_player.y} map=#{$game_map.map_id} " \
          "S340-344=#{(340..344).map { |s| $game_switches[s] ? 1 : 0 }.join} rounds=#{$game_variables[340]} pushes=#{$game_variables[341]}")
    end

    def c11_ev(name); return $game_map.events.values.find { |e| e.name == name }; end

    # a room's trainers first (they walk up to you when they see you, which the step-level proof doesn't model: it keeps
    # them on their marks), then out of the room's own door and back in: partners and boulders on their marks again
    def c11_trainers(mid, back_to, ax, ay)
      $game_map.events.values.select { |e| e.name =~ /\ATrainer\(/ }.each do |e|
        next if $game_self_switches[[mid, e.id, "A"]]
        ok, f = c11_walk(e.x, e.y, :use)
        log("RESULT #{mid} trainer at #{e.x},#{e.y}: ok=#{ok} battles=#{Ch11Cap.battles.length}")
      end
      c11_travel([back_to, mid], "#{mid} out and back in")
      ok, f = c11_go([[ax, ay]], :touch, 3000, exact: true)
      c11_settle(200)
      log("RESULT #{mid} back in at #{$game_player.x},#{$game_player.y} (route start #{ax},#{ay})")
      c11_fail("#{mid}: not at the route's start") if [$game_player.x, $game_player.y] != [ax, ay]
    end
    def c11_at(*names); return names.map { |n| e = c11_ev(n); "#{n}:#{e&.x},#{e&.y}#{(e && e.character_name.to_s == '') ? '(hidden)' : ''}" }.join(" "); end

    def c11_names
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

    def c11_shots_on(name)
      want = ENV["CH11_SHOTS"].to_s                       # "1" = every beat, or a list of the beats' names
      return if want != "1" && !want.split(",").include?(name)
      self.every = [(ENV["CH11_EVERY"] || 30).to_i, 30].max
      record(name)
    end

    def c11_chain_save(name)
      Dir.mkdir(Ch11Cap::CHAIN_DIR) if !Dir.exist?(Ch11Cap::CHAIN_DIR)
      Game.save("#{Ch11Cap::CHAIN_DIR}/#{name}.rxdata", safe: true)
      log("RESULT chain saved #{Ch11Cap::CHAIN_DIR}/#{name}.rxdata: #{c11_state}")
    end

    def c11_chain_load(name)
      path = "#{Ch11Cap::CHAIN_DIR}/#{name}.rxdata"
      return false if !File.exist?(path)
      SaveData.mark_values_as_unloaded                 # Game.start_new marked them loaded: load_all_values would skip them
      Game.load(SaveData.read_from_file(path))
      c11_names
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT start: loaded #{path}: CH10_STEP=#{$game_variables[131]} badges=#{$player.badge_count} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c11_state}")
      return true
    end


    # Gym 10 on the proof's routes (python3 -I -c "from puzzles import lakehall; print(lakehall.concrete_route(N))" in mapgen)
    G10_ROUTES = {
      310 => [[10, 11, "U"], [10, 7, "R"], [13, 7, "U"], [13, 6, "L"], [11, 6, "U"]],
      311 => [[14, 17, "U"], [14, 12, "R"], [19, 12, "U"], [19, 10, "L"], [17, 10, "U"], [17, 8, "L"], [10, 8, "D"], [10, 13, "L"],
              [9, 13, "D"], [9, 16, "R"], [11, 16, "U"], [11, 10, "L"], [9, 10, "D"], [9, 11, "R"], [13, 11, "U"], [13, 10, "R"], [14, 10, "U"]],
      312 => [[14, 17, "U"], [14, 10, "L"], [9, 10, "U"], [9, 9, "R"], [12, 9, "D"], [12, 11, "[R]"], [12, 11, "L"], [9, 11, "D"],
              [9, 16, "R"], [19, 16, "U"], [19, 12, "[U]"], [19, 12, "U"], [19, 9, "L"], [17, 9, "U"], [17, 8, "R"], [18, 8, "U"]]
    }
    C11_KEY = { "U" => 8, "D" => 2, "L" => 4, "R" => 6 }
    C11_DIRS = C9_DIRS

    def c11_step; return $game_variables[132]; end
    def c11_shot(name); c11_shots_on(name); end
    def c11_selfsw(name, ch = "A", mid = nil)
      ev = c11_ev(name)
      return nil if !ev
      return $game_self_switches[[mid || $game_map.map_id, ev.id, ch]]
    end
    def c11_wait_step(n, label, limit = 12000)
      f = c11_run(limit) { c11_step >= n && c11_idle? }
      log("RESULT #{label}: #{c11_state} juno=#{(pfm_juno? rescue nil).inspect} frames=#{f}")
      c11_fail("#{label} did not reach #{n}") if c11_step < n
    end

    def c11_floor_to(tx, ty, limit = 3000)
      f = 0
      loop do
        c11_run(600, 1) { c11_idle? }
        return true if $game_player.x == tx && $game_player.y == ty
        start = [$game_player.x, $game_player.y]
        first = { start => nil }; q = [start]; dir = nil
        until q.empty? || dir
          c = q.shift
          C11_DIRS.each do |d, (dx, dy)|
            n = [c[0] + dx, c[1] + dy]
            next if first.key?(n) || !$game_player.passable?(c[0], c[1], d)
            next if $game_map.terrain_tag(n[0], n[1]).ice && n != [tx, ty]
            first[n] = first[c] || d
            (dir = first[n]; break) if n == [tx, ty]
            q << n
          end
        end
        return false if !dir
        $game_player.move_generic(dir)
        f += 1
        return false if f > limit
      end
    end

    def c11_ice(mid)
      G10_ROUTES[mid].each_with_index do |(x, y, mv), i|
        if $game_player.x != x || $game_player.y != y
          ok = c11_floor_to(x, y)
          log("RESULT #{mid} step #{i}: could not reach #{x},#{y} (at #{$game_player.x},#{$game_player.y})") if !ok
        end
        d = C11_KEY[mv.delete("[]")]
        if mv.start_with?("[")
          $game_player.turn_generic(d)
          c11_run(10, 2) { true }
          $game_player.instance_variable_set(:@c11_use, true)
          c11_run(900, 40) { c11_idle? }
        else
          $game_player.move_generic(d)
          c11_run(900, 8) { c11_idle? }
        end
      end
      log("RESULT #{mid}: route done at #{$game_player.x},#{$game_player.y} map=#{$game_map.map_id} falls=#{$game_variables[350]} " \
          "S350-352=#{(350..352).map { |n| $game_switches[n] ? 1 : 0 }.join}")
    end


    def c11_trial(id)
      tr = Prismfall::Trials
      "#{id} state=#{tr.state(id).inspect} step=#{(tr.active?(id) ? tr.step(id) : nil).inspect}"
    end


    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("ch11 story capture boot ok; choices #{Ch11Cap.choices.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c11_names
      self.every = 30
      self.auto = true
      t0 = System.uptime
      from = ENV["CH11_FROM"].to_s
      save = (from == "") ? "ch10_end" : "ch11_mid_#{from}"
      c11_fail("no save #{save} in #{Ch11Cap::CHAIN_DIR}") if !c11_chain_load(save)
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      log("RESULT CH11_FROM=#{from}: a re-test from this walk's own mid-chapter save, not the verifying run") if from != ""
      if from == ""
      # --- 281 "Walking Papers" (Juno joins); out through the Kingsgate (the sergeant), the Briarway, the Royal Chase
      f = c11_run(4000) { c11_selfsw("Walking Papers") && c11_idle? }
      log("RESULT walking papers: selfA=#{c11_selfsw('Walking Papers').inspect} juno=#{(pfm_juno? rescue nil).inspect} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} frames=#{f}")
      c11_fail("Walking Papers did not play") if !c11_selfsw("Walking Papers")
      c11_shot("ch11_road")
      c11_travel([280, 284, 693], "out through the Kingsgate")
      log("RESULT the sergeant: seen=#{pfm?(:ch11_kingsgate).inspect}")
      # --- the Hart Road: 682 -> 700 (speech one) -> 701 (the first snow) -> 704 -> 705 "Those Aren't Caravans" (0 -> 1)
      c11_travel([682, 700, 701, 704], "the Hart Road")
      stop
      c11_shot("ch11_caravans")
      c11_travel([705], "up to the summit")
      stop
      c11_wait_step(1, "those aren't caravans", 9000)
      log("RESULT war_warning=#{pf_choice(:war_warning).inspect} speech1=#{pfm?(:ch11_speech1).inspect} snow=#{pfm?(:ch11_first_snow).inspect}")
      # --- 712 the Whalebone Road -> 303 the Icewall Gate arrival (-> 2)
      c11_travel([712, 303], "the Whalebone Road")
      c11_wait_step(2, "the icewall arrival", 4000)
      c11_chain_save("ch11_mid_rimeholt")
      end
      if from != "war"
      # --- 300 the drill and Toes (-> 3)
      c11_shot("ch11_toes")
      c11_travel([300], "into the harbour")
      c11_wait_step(3, "toes", 9000)
      stop
      ok, f = c11_walk(28, 26, :use); log("RESULT Tage (day): ok=#{ok}")
      # --- 301 the Circular, 306 Eirik
      c11_travel([301], "to the Center")
      ok, f = c11_walk(18, 12, :use)
      log("RESULT Circular: ok=#{ok} clerk_selfA=#{c11_selfsw('Gale Post Clerk').inspect}")
      c11_travel([300, 305, 306], "to the Mead Hall")
      ok, f = c11_walk(13, 9, :touch)                     # a touch event: v21.1's USE only starts triggers 0 and 2
      log("RESULT Eirik (Mead Hall): ok=#{ok} selfA=#{c11_selfsw('Thane Eirik (Mead Hall)').inspect}")
      # --- Gym 10, walked (310 / 311 / 312 on the proof's routes), Anja (-> 4)
      c11_travel([305, 300, 310], "to the Lake Hall")
      c11_shot("ch11_gym10")
      c11_ice(310)
      c11_travel([311], "310 -> 311")
      c11_ice(311)
      c11_travel([312], "311 -> 312")
      c11_ice(312)
      stop
      c11_travel([313], "into the arena")
      c11_shot("ch11_anja")
      ok, f = c11_walk(10, 5, :use, 9000)
      stop
      log("RESULT Anja: ok=#{ok} CH11_STEP=#{c11_step} badge10=#{$player.badges[9].inspect} TM13=#{$bag.quantity(:TM13)} battles=#{Ch11Cap.battles.last(1).inspect}")
      c11_fail("Gym 10 did not reach 4") if c11_step < 4 || !$player.badges[9]
      # --- the Thaw night: 301 bench -> 300 console -> 309 -> 300 lattice/proof -> 309 breathes/sprint -> 300 Kyogre -> 314
      c11_travel([310, 300, 301], "back to the Center")
      c11_shot("ch11_thaw")
      ok, f = c11_walk(3, 11, :use, 30000)
      f = c11_run(40000, 60) { c11_step >= 6 && $game_map.map_id == 314 && c11_idle? }
      log("RESULT the Thaw night: CH11_STEP=#{c11_step} map=#{$game_map.map_id} S128=#{$game_switches[128]} V107=#{$game_variables[107]} " \
          "S129=#{$game_switches[129]} rescued=#{pfm_get(:ch11_rescued).inspect} night=#{pfm_get(:ch11_night).inspect} battles=#{Ch11Cap.battles.last(4).inspect} frames=#{f}")
      c11_fail("the Thaw night did not reach 6 on Net Row") if c11_step < 6
      f = c11_run(6000) { c11_selfsw("Because the Heaters Were Warm") && c11_idle? }
      stop
      log("RESULT dawn (314): selfA=#{c11_selfsw('Because the Heaters Were Warm').inspect} frames=#{f}")
      # --- 307 the court (-> 7)
      c11_shot("ch11_court")
      c11_travel([300, 305, 306, 307], "to the Thane's Seat")
      c11_wait_step(7, "the court")
      stop
      log("RESULT ch11_anja=#{pf_choice(:ch11_anja).inspect}")
      # --- 300 the three days: the Super Rod, Eleven Years at One Hole; the third day (-> 8)
      c11_travel([306, 305, 300], "down to the harbour")
      ok, f = c11_walk(31, 27, :use)
      log("RESULT ice-fisher: ok=#{ok} superrod=#{$bag.has?(:SUPERROD)}")
      ok, f = c11_walk(11, 27, :use)
      log("RESULT Torstein 1: ok=#{ok} #{c11_trial(:IS_ELEVEN_YEARS)}")
      ok, f = c11_walk(11, 27, :use)
      log("RESULT Torstein 2: ok=#{ok} #{c11_trial(:IS_ELEVEN_YEARS)}")
      ok, f = c11_walk(23, 35, :use, 12000)
      log("RESULT third day: ok=#{ok} CH11_STEP=#{c11_step} WAR_STATE=#{$game_variables[122]} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} secs=#{(System.uptime - t0).round(1)}")
      c11_fail("the third day did not reach 8") if c11_step < 8
      c11_chain_save("ch11_mid_war")
      end
      # --- the column south: back over Frostfang (Bryn counts them through), the fork below the pass (Juno parts)
      c11_shot("ch11_strike")
      stop
      c11_travel([303, 712, 705], "the column south")
      f = c11_run(4000) { c11_selfsw("Bryn counts the column") && c11_idle? }
      log("RESULT bryn counts: selfA=#{c11_selfsw('Bryn counts the column').inspect} frames=#{f}")
      c11_travel([704, 701], "down Frostfang")
      log("RESULT the fork: seen=#{pfm?(:ch11_fork).inspect} juno=#{(pfm_juno? rescue nil).inspect}")
      c11_fail("the fork scene did not play") if !pfm?(:ch11_fork)
      # --- the coast road to Ebbmouth; 167 the Mill Quay: the Strike, :ch11_strike (8 -> 9)
      c11_travel([592, 580, 160], "the coast road")
      c11_shot("ch11_strike")
      c11_travel([167], "up the towpath")
      c11_wait_step(9, "the ebbmouth strike", 20000)
      stop
      log("RESULT ch11_strike=#{pf_choice(:ch11_strike).inspect} S130=#{$game_switches[130]} V108=#{$game_variables[108]} battles=#{Ch11Cap.battles.last(1).inspect}")
      # --- back north on foot (no Fly point for Rimeholt): the Reedholms, the Crown Road, the Hart Road, Frostfang,
      #     Rimeholt, the Sled-Road, the Mast Glacier; 730 Anchorhold: "LARCH SPEAKS TONIGHT" (9 -> 10, STORY_CHAPTER 12)
      c11_travel([160, 580, 592, 590, 581, 595, 594, 681, 693, 682, 700, 701, 704, 705, 712, 303, 300, 304, 720, 721], "back north")
      c11_shot("ch11_close")
      c11_travel([730], "to Anchorhold")
      f = c11_run(12000) { c11_step >= 10 && $game_map.map_id == 732 && !$game_temp.player_transferring }
      stop
      log("RESULT larch speaks tonight: CH11_STEP=#{c11_step} STORY_CHAPTER=#{$game_variables[102]} map=#{$game_map.map_id} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} secs=#{(System.uptime - t0).round(1)}")
      c11_fail("the chapter did not close aboard the mail-ship") if c11_step < 10 || $game_variables[102] != 12 || $game_map.map_id != 732
      c11_settle(9000)                               # Chapter 12 opens on the mail-ship's arrival (story_ch12.py): let it play out
      log("RESULT after the mail-ship's arrival: CH12_STEP=#{$game_variables[133]} #{c11_state}")
      self.auto = false
      resume = (ENV["CH11_RESUME"] == "1")                 # as ch10/010: finishing a cut-off walk from its own mid save
      log("RESULT resumed from ch11_mid_#{from}, written earlier by this same walk from ch10_end: two sittings, one chain") if resume && from != ""
      c11_chain_save("ch11_end") if from == "" || resume
      stop
      log("done")
    end
  end
  # every change of CH11_STEP as it happens (which map, which event)
  module Graphics
    @c11_step = nil
    class << self
      alias c11_update update unless method_defined?(:c11_update)
      def update
        c11_update
        Ch11Cap.visited << $game_map.map_id if $game_map && Ch11Cap.visited.last != $game_map.map_id
        if $game_variables && DemoRun.started && $game_variables[132] != @c11_step
          DemoRun.log("RESULT step #{@c11_step.inspect} -> #{$game_variables[132]} on map #{$game_map&.map_id} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c11_step.nil?
          @c11_step = $game_variables[132]
        end
      end
    end
  end
  module Input
    class << self
      alias c11_trigger? trigger? unless method_defined?(:c11_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto
          if $game_player && $game_player.instance_variable_get(:@c11_use)     # a walk's or route's use: one press, now
            $game_player.instance_variable_set(:@c11_use, false)
            @c11_used = DemoRun.frame
            return true
          end
          # otherwise only to read on: a message, a battle, a menu (never at a free player, who'd talk to whatever
          # was in front of them on the road)
          free = $scene.is_a?(Scene_Map) && !$game_temp.message_window_showing && !$game_temp.in_battle &&
                 !$game_system.map_interpreter.running?
          return false if free
          return false if DemoRun.frame % 45 != 0 || @c11_used == DemoRun.frame
          @c11_used = DemoRun.frame
          return true
        end
        return c11_trigger?(button)
      end
    end
  end
  alias c11_pbShowCommands pbShowCommands unless defined?(c11_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      first = commands[0].to_s.gsub(/\\[a-z]+\[[^\]]*\]|<[^>]*>/i, "").strip
      pick = if Ch11Cap::PICKS.key?(first) then Ch11Cap::PICKS[first]
             elsif Ch11Cap.gym || Ch11Cap.travel then (commands.length == 2 ? 0 : commands.length - 1)
             else (Ch11Cap.choices.shift || 0)
             end
      DemoRun.log("choice #{pick}: #{commands[pick]} (of #{commands.map(&:to_s).inspect})")
      20.times { Graphics.update }
      return pick
    end
    return c11_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c11_pbCommandPhase pbCommandPhase unless method_defined?(:c11_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}" }
        names = ["wild #{@battlers[1]&.species}"] if names.empty?
        DemoRun.log("battle vs #{names.join(' + ')}")
        Ch11Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c11_pbCommandPhase
    end
  end
end
