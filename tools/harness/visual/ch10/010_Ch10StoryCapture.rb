#===============================================================================
# Ch10 "The Seat That Blooms" in the real engine, dev tool (mapgen/layouts/story_ch10.py on Gemini's Nadir / Elowen /
# Verdance maps; mapgen/puzzles/heartgarden.py for Gym 9).
#   ONE continuous walk from Chapter 9's end (/home/claude/prismfall_chain/ch9_end.rxdata, the real save ch9/010's walk
#   wrote). No step or flag is set by hand and nothing is teleported: every map change is a real exit walked onto, or a
#   scene's own transfer.
#   261 "Morning" -> out under the Mandate arch -> 260 -> 692 the Tailings -> 680 the Rootdeep: the Lift Road branch at
#   the lift's foot (0 -> 1; A / B / C by Standing) -> up the Lift to 690: "The Envelope" (-> 2) -> 681 -> 693 -> 284
#   the Kingsgate arrival (-> 3) -> 280 -> 283 (the gym's doors shut) -> 294 "Three Claimants" (-> 4), "She's
#   Listening" (-> 5) -> down the stair to 708: the Veil (-> 6), the six root-nodes, the Ogre, Juno comes down, the Loyal
#   Three and :ch10_ogre (-> 7), the Plate accepts her (-> 8) -> 294 -> 283 -> Gym 9 WALKED (290 -> 291 -> 292, the
#   solver's waterings) -> 293 J3 (-> 9) -> out: "Little Gardener" (-> 10) -> 280 the herald (S126) -> 284 -> 693 ->
#   682 the Queen's garden (-> 11) -> 700 -> 280 -> 281: sleep, "Dear Uncle Rowan" (-> 12, STORY_CHAPTER 11) -> saves
#   /home/claude/prismfall_chain/ch10_end.rxdata.
# Battles are auto-won by the harness (fights are proven by the battle harness). Choices by label (the Ogre: CH10_OGRE=
# hesitate for "Hesitate."; the Plate: "Say what you'd say to a plant."; Calla: CH10_NULL=go); the rest in order from
# CH10_CHOICES ("You Knew", Juno at the tree, the press; default 0,0,2). CH10_SHOTS=1 records the key beats into
# frames/ch10_* (every CH10_EVERY-th frame, >= 30); delete them after. CH10_FROM=grove|gym (debugging only) loads the
# mid-chapter save this walk writes there.
#   RUN_TIMEOUT=5400 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch10/010_Ch10StoryCapture.rb --plan ch10story
#   (copy maps_out/Data/Map{260,261,280,281,283,284,290-294,680,681,682,690,692,693,698,699,700,708}.rxdata,
#    system_prismfall.txt and mapinfos_prismfall.txt into the slot's game/Data first)
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch10story")
  module Ch10Cap
    @choices = (ENV["CH10_CHOICES"] || "0,0,2").split(",").map(&:to_i)
    @battles = []
    @gym = false
    @travel = false
    @visited = []
    class << self; attr_accessor :choices, :battles, :gym, :travel, :visited; end
    # choices by their first option's label: the index to pick
    PICKS = {
      "Go with her."          => (ENV["CH10_NULL"] == "go" ? 0 : 1),
      "Accept it."            => 1,
      "Stand with the Ogre."  => (ENV["CH10_OGRE"] == "hesitate" ? 2 : 0),
      "Just hold it."         => 1
    }
    # the solver's waterings (mapgen/puzzles/heartgarden.py): spigot event names, in order
    WATER = {
      290 => ["Spigot P0"],
      291 => ["Spigot P2", "Spigot P6"],
      292 => (ENV["CH10_W292"] || "Spigot A1,Spigot A1,Spigot A1,Spigot A4,Spigot B2,Spigot B2,Spigot B4").split(",")
    }
    CHAIN_DIR = "/home/claude/prismfall_chain"
  end
  class << DemoRun
    alias c10_log0 log unless method_defined?(:c10_log0)
    def log(msg); c10_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    def c10_run(limit, min = 30)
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

    def c10_idle?; return !c10_busy?; end

    def c10_fail(msg)
      log("FAIL #{msg} (#{c10_state})")
      self.auto = false
      stop
      log("done")
      exit!(1)                                       # a plain exit is caught and the engine waits out its timeout
    end

    def c10_state
      "CH10_STEP=#{$game_variables[131]} STORY_CHAPTER=#{$game_variables[102]} map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y}"
    end

    def c10_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting)
    end

    def c10_settle(limit = 3000); c10_run(limit, 20) { c10_idle? }; end

    C9_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    def c10_blocked
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.through
        blocked[[e.x, e.y]] = true if e.character_name.to_s != ""   # a tile event (Gym 9's vine bridges) passes by its tile
      end
      return blocked
    end

    # the PLAYER's passability (bridges over water only from a bridge), not the generic event one
    def c10_can_step?(x, y, d)
      return $game_player.can_move_from_coordinate?(x, y, d) if $game_player.respond_to?(:can_move_from_coordinate?)
      return $game_player.passable?(x, y, d)
    end

    # the player's steps (directions) to a tile next to one of `targets` ([[x, y], ...]) and the last facing; or to
    # the tile itself with exact: true. nil = no way.
    def c10_plan(targets, exact = false)
      blocked = c10_blocked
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
          next if !c10_can_step?(c[0], c[1], d)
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
    def c10_walk(tx, ty, how = :use, limit = 6000)
      return c10_go([[tx, ty]], how, limit)
    end

    def c10_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      f = 0; replans = 0
      loop do
        f += c10_run(600, 1) { c10_idle? }
        return [false, f] if f > limit
        return [true, f] if $game_map.map_id != map0
        plan = c10_plan(targets, exact)
        if plan.nil?
          replans += 1
          return [false, f] if replans > 20
          f += c10_run(30, 30) { true }
          next
        end
        dirs, face = plan
        moved_all = true
        dirs.each do |d|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += c10_run(600, 1) { c10_idle? }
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
          c10_run(6, 6) { true }
          $game_player.instance_variable_set(:@c10_use, true)
        end
        f += c10_run(60, 8) { c10_busy? }
        f += c10_run(limit, 1) { c10_idle? }
        return [true, f]
      end
    end

    # every event on this map whose live page moves the player to `target` (Transfer Player or a scripted transfer)
    def c10_warps_to(target)
      $game_map.events.values.select do |e|
        list = e.list rescue nil
        next false if !list
        list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == target) ||
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{target}\b/)
        end
      end
    end

    # walk the real exits map by map: no teleport
    def c10_travel(maps, label = nil, redirect: false)
      maps.each do |m|
        next if $game_map.map_id == m
        from = $game_map.map_id
        ws = c10_warps_to(m)
        c10_fail("#{label || 'travel'}: no exit from #{from} to #{m}") if ws.empty?
        walk_in = ws.reject { |e| e.trigger == 0 }                # a door you walk into, not a secret you press on
        how = walk_in.empty? ? :use : :touch
        ws = walk_in if !walk_in.empty?
        Ch10Cap.travel = true
        Ch10Cap.visited = []
        ok, f = c10_go(ws.map { |e| [e.x, e.y] }, how, 40000)
        Ch10Cap.travel = false
        c10_run(900, 5) { Ch10Cap.visited.include?(m) && !$game_temp.player_transferring }
        log("RESULT walk #{from} -> #{m}: ok=#{ok} #{c10_state} via=#{Ch10Cap.visited.inspect} battles=#{Ch10Cap.battles.length} frames=#{f}")
        if !Ch10Cap.visited.include?(m)
          return false if redirect && $game_map.map_id != from    # a scene took you elsewhere (the Lift Road's branch)
          c10_fail("#{label || 'travel'}: stuck on #{from}, not on #{m}")
        end
        break if $game_map.map_id != m             # a scene there moved you on (the cage): the rest of the list is moot
        c10_settle(20000)
      end
    end

    # replay a solver route (puzzles/pit.py) step by step, exactly as the proof walked it
    C9_KEY = { "U" => 8, "D" => 2, "L" => 4, "R" => 6 }
    def c10_replay(label, route)
      c10_fail("no route for #{label}") if route.to_s.empty?
      route.each_char.with_index do |ch, i|
        c10_run(600, 1) { c10_idle? }
        $PokemonMap.strengthUsed = true if $PokemonMap          # Strength is out (the boulders' own check)
        d = C9_KEY[ch.upcase]
        if ch == ch.upcase
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          c10_run(600, 1) { c10_idle? }
          moved = ($game_player.x != x0 || $game_player.y != y0)
          log("RESULT #{label} step #{i} #{ch}: did not move at #{x0},#{y0}") if !moved
        else
          $game_player.turn_generic(d)
          c10_run(10, 2) { true }
          $game_player.instance_variable_set(:@c10_use, true)
          c10_run(900, 50) { c10_idle? }
        end
      end
      c10_run(600, 1) { c10_idle? }
      log("RESULT #{label}: route #{route.length} done at #{$game_player.x},#{$game_player.y} map=#{$game_map.map_id} " \
          "S340-344=#{(340..344).map { |s| $game_switches[s] ? 1 : 0 }.join} rounds=#{$game_variables[340]} pushes=#{$game_variables[341]}")
    end

    def c10_ev(name); return $game_map.events.values.find { |e| e.name == name }; end

    # a room's trainers first (they walk up to you when they see you, which the step-level proof doesn't model: it keeps
    # them on their marks), then out of the room's own door and back in: partners and boulders on their marks again
    def c10_trainers(mid, back_to, ax, ay)
      $game_map.events.values.select { |e| e.name =~ /\ATrainer\(/ }.each do |e|
        next if $game_self_switches[[mid, e.id, "A"]]
        ok, f = c10_walk(e.x, e.y, :use)
        log("RESULT #{mid} trainer at #{e.x},#{e.y}: ok=#{ok} battles=#{Ch10Cap.battles.length}")
      end
      c10_travel([back_to, mid], "#{mid} out and back in")
      ok, f = c10_go([[ax, ay]], :touch, 3000, exact: true)
      c10_settle(200)
      log("RESULT #{mid} back in at #{$game_player.x},#{$game_player.y} (route start #{ax},#{ay})")
      c10_fail("#{mid}: not at the route's start") if [$game_player.x, $game_player.y] != [ax, ay]
    end
    def c10_selfsw(name, ch = "A")
      ev = c10_ev(name)
      return nil if !ev
      return $game_self_switches[[$game_map.map_id, ev.id, ch]]
    end
    def c10_at(*names); return names.map { |n| e = c10_ev(n); "#{n}:#{e&.x},#{e&.y}#{(e && e.character_name.to_s == '') ? '(hidden)' : ''}" }.join(" "); end

    def c10_names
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

    def c10_shots_on(name)
      return if ENV["CH10_SHOTS"] != "1"
      self.every = [(ENV["CH10_EVERY"] || 30).to_i, 30].max
      record(name)
    end

    def c10_chain_save(name)
      Dir.mkdir(Ch10Cap::CHAIN_DIR) if !Dir.exist?(Ch10Cap::CHAIN_DIR)
      Game.save("#{Ch10Cap::CHAIN_DIR}/#{name}.rxdata", safe: true)
      log("RESULT chain saved #{Ch10Cap::CHAIN_DIR}/#{name}.rxdata: #{c10_state}")
    end

    def c10_chain_load(name)
      path = "#{Ch10Cap::CHAIN_DIR}/#{name}.rxdata"
      return false if !File.exist?(path)
      SaveData.mark_values_as_unloaded                 # Game.start_new marked them loaded: load_all_values would skip them
      Game.load(SaveData.read_from_file(path))
      c10_names
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT start: loaded #{path}: CH9_STEP=#{$game_variables[130]} badges=#{$player.badge_count} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c10_state}")
      return true
    end

    def c10_water(mid)
      Ch10Cap::WATER[mid].each do |name|
        e = c10_ev(name)
        c10_fail("#{mid}: no spigot #{name}") if !e
        ok, f = c10_walk(e.x, e.y, :face)                 # one use per spigot: face it, one press
        if ok
          $game_player.instance_variable_set(:@c10_use, true)
          c10_run(1200, 10) { c10_idle? }
        end
        log("RESULT #{mid} #{name}: ok=#{ok} V345=#{$game_variables[345]} S345-348=#{(345..348).map { |s| $game_switches[s] ? 1 : 0 }.join}")
      end
    end

    def c10_wait_step(n, label, limit = 12000)
      f = c10_run(limit) { $game_variables[131] >= n && c10_idle? }
      log("RESULT #{label}: #{c10_state} frames=#{f}")
      c10_fail("#{label} did not reach #{n}") if $game_variables[131] < n
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("ch10 story capture boot ok; choices #{Ch10Cap.choices.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c10_names
      self.every = 30
      self.auto = true
      t0 = System.uptime
      from = ENV["CH10_FROM"].to_s
      save = (from == "") ? "ch9_end" : "ch10_mid_#{from}"
      c10_fail("no save #{save} in #{Ch10Cap::CHAIN_DIR}") if !c10_chain_load(save)
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      log("RESULT CH10_FROM=#{from}: a re-test from this walk's own mid-chapter save, not the verifying run") if from != ""
      if from == ""
      # --- 261: "Morning" (Nell, Juno's note), out under the Mandate arch
      f = c10_run(4000) { c10_selfsw("Morning") && c10_idle? }
      log("RESULT morning: selfA=#{c10_selfsw('Morning').inspect} quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} frames=#{f}")
      c10_fail("Morning did not play") if !c10_selfsw("Morning")
      c10_travel([260], "out of the Center")
      log("RESULT scanner arch: seen=#{pfm?(:pc_arch).inspect}")
      # --- the Tailings, the Rootdeep: the Lift Road branch at the lift's foot (0 -> 1), up the Lift: "The Envelope" (-> 2)
      c10_travel([692, 680], "the Lift Road")
      c10_shots_on("ch10_lift")
      if !c10_travel([690], "up the Lift", redirect: true)
        # the branch by Standing took you off the Lift Road: A (699 Project NULL) brings you back to the lift's foot
        # itself; B (698 the Hollow Sanctuary) leaves you in Wick's cave: out on foot by the east root-arch
        c10_wait_step(1, "the lift road branch (#{$game_map.map_id})", 12000)
        # (Grudgestone Quarry's rooms are islands: back through 684 needs Surf; the root-arch east is dry land)
        c10_travel([703, 700, 280, 296], "out of the Sanctuary") if $game_map.map_id == 698
        c10_travel([690], "up the Lift")
      end
      stop
      c10_wait_step(2, "the lift road + the envelope")
      # --- Prism Falls, the Briarway, the Kingsgate: the arrival (-> 3)
      c10_shots_on("ch10_arrival")
      c10_travel([681, 693, 284], "the Royal Way")
      c10_wait_step(3, "kingsgate")
      stop
      # --- up through the Market Terraces to the Glasshouse Ward; the gym's doors shut; into the Heartgarden
      c10_travel([280, 283], "to the Glasshouse Ward")
      ok, f = c10_walk(24, 9, :touch)
      log("RESULT gym doors at 3: map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y}")
      c10_fail("the gym let the player in before the Plate") if $game_map.map_id != 283
      c10_shots_on("ch10_testament")
      c10_travel([294], "into the Heartgarden")
      c10_wait_step(4, "three claimants")
      ok, f = c10_walk(19, 22, :use)
      c10_wait_step(5, "she's listening", 3000)
      stop
      c10_chain_save("ch10_mid_grove")
      end
      if from == "" || from == "grove"
      # --- 708 the Bride Grove: the Veil (-> 6), the six root-nodes, the Ogre, Juno comes down, the Three, the Plate (-> 8)
      c10_shots_on("ch10_grove")
      c10_travel([708], "down the stair")
      c10_wait_step(6, "the veil", 4000)
      stop
      (1..6).each do |i|
        e = c10_ev("Root-Node #{i}")
        ok, f = c10_walk(e.x, e.y, :use, 20000)
        log("RESULT root-node #{i} at #{e.x},#{e.y}: ok=#{ok} S845-851=#{(845..851).map { |s| $game_switches[s] ? 1 : 0 }.join}")
      end
      c10_fail("the path did not open (S845)") if !$game_switches[845]
      ok, f = c10_go([[28, 35]], :touch, 20000, exact: true)
      c10_settle(4000)
      log("RESULT the ogre: met=#{pfm?(:ch10_ogre_met).inspect} #{c10_state}")
      c10_fail("the Ogre was not met") if !pfm?(:ch10_ogre_met)
      c10_shots_on("ch10_three")
      j = c10_ev("Juno (Bride Tree)")
      ok, f = c10_walk(j.x, j.y, :use, 20000)
      c10_wait_step(8, "juno comes down, the loyal three, the plate", 30000)
      stop
      log("RESULT the grove: ch10_ogre=#{pf_choice(:ch10_ogre).inspect} S127=#{$game_switches[127]} S125=#{$game_switches[125]} " \
          "V106=#{$game_variables[106]} S165=#{$game_switches[165]} battles=#{Ch10Cap.battles.last(3).inspect}")
      # --- Gym 9 (the doors open at 8), the solver's waterings; J3 (-> 9)
      c10_travel([294, 283, 290], "to the gym")
      c10_chain_save("ch10_mid_gym")
      end
      ok, f = c10_walk(6, 13, :use); log("RESULT gym guide: ok=#{ok}")
      Ch10Cap.gym = true
      c10_water(290); c10_travel([291], "290 -> 291")
      c10_water(291); c10_travel([292], "291 -> 292")
      c10_water(292); c10_travel([293], "292 -> 293")
      Ch10Cap.gym = false
      c10_shots_on("ch10_j3")
      ok, f = c10_walk(10, 5, :use)
      stop
      log("RESULT J3: CH10_STEP=#{$game_variables[131]} badge9=#{$player.badges[8].inspect} TM53=#{$bag.quantity(:TM53)} V345=#{$game_variables[345]} " \
          "battles=#{Ch10Cap.battles.last(2).inspect} frames=#{f}")
      c10_fail("J3 did not reach 9") if $game_variables[131] < 9 || !$player.badges[8]
      # --- out of the gym: "Little Gardener" on 294 (-> 10)
      c10_shots_on("ch10_gardener")
      c10_travel([290, 283], "out of the gym")
      c10_wait_step(10, "little gardener")
      stop
      log("RESULT stance=#{pf_choice(:ch10_succession_stance).inspect}")
      # --- 280: the herald (S126); the Royal Chase: the Queen's garden (-> 11)
      c10_travel([283, 280], "to the Market Terraces") if $game_map.map_id != 280
      f = c10_run(4000) { $game_switches[126] && c10_idle? }
      log("RESULT herald: S126=#{$game_switches[126]} #{c10_state} frames=#{f}")
      c10_fail("the herald did not open the Chase") if !$game_switches[126]
      c10_shots_on("ch10_queen")
      c10_travel([284, 693, 682], "to the Royal Chase")
      ok, f = c10_go([[22, 25]], :touch, 20000, exact: true)
      c10_wait_step(11, "the queen's garden", 6000)
      stop
      # --- back to Verdance; 281: sleep; "Dear Uncle Rowan" (-> 12, STORY_CHAPTER 11)
      c10_travel([700, 280, 281], "back to the Center")
      c10_shots_on("ch10_night")
      f = c10_run(9000, 60) { $game_variables[131] >= 12 && $game_map.map_id == 281 && c10_idle? }
      stop
      log("RESULT dear uncle rowan: CH10_STEP=#{$game_variables[131]} STORY_CHAPTER=#{$game_variables[102]} map=#{$game_map.map_id} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} secs=#{(System.uptime - t0).round(1)}")
      c10_fail("the chapter did not close") if $game_variables[131] < 12 || $game_variables[102] != 11
      c10_settle(6000)                                  # on waking, Ch11 opens here ("Walking Papers"): let it finish before saving
      self.auto = false
      # CH10_RESUME=1: a walk cut off by the machine is finished from the mid-chapter save that SAME walk wrote
      resume = (ENV["CH10_RESUME"] == "1")
      log("RESULT resumed from ch10_mid_#{from}, written earlier by this same walk from ch9_end: two sittings, one chain") if resume && from != ""
      c10_chain_save("ch10_end") if from == "" || resume
      stop
      log("done")
    end
  end
  # every change of CH10_STEP as it happens (which map, which event)
  module Graphics
    @c10_step = nil
    class << self
      alias c10_update update unless method_defined?(:c10_update)
      def update
        c10_update
        Ch10Cap.visited << $game_map.map_id if $game_map && Ch10Cap.visited.last != $game_map.map_id
        if $game_variables && DemoRun.started && $game_variables[131] != @c10_step
          DemoRun.log("RESULT step #{@c10_step.inspect} -> #{$game_variables[131]} on map #{$game_map&.map_id} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c10_step.nil?
          @c10_step = $game_variables[131]
        end
      end
    end
  end
  module Input
    class << self
      alias c10_trigger? trigger? unless method_defined?(:c10_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto
          if $game_player && $game_player.instance_variable_get(:@c10_use)     # a walk's or route's use: one press, now
            $game_player.instance_variable_set(:@c10_use, false)
            @c10_used = DemoRun.frame
            return true
          end
          # otherwise only to read on: a message, a battle, a menu (never at a free player, who'd talk to whatever
          # was in front of them on the road)
          free = $scene.is_a?(Scene_Map) && !$game_temp.message_window_showing && !$game_temp.in_battle &&
                 !$game_system.map_interpreter.running?
          return false if free
          return false if DemoRun.frame % 45 != 0 || @c10_used == DemoRun.frame
          @c10_used = DemoRun.frame
          return true
        end
        return c10_trigger?(button)
      end
    end
  end
  alias c10_pbShowCommands pbShowCommands unless defined?(c10_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      first = commands[0].to_s.gsub(/\\[a-z]+\[[^\]]*\]|<[^>]*>/i, "").strip
      pick = if Ch10Cap::PICKS.key?(first) then Ch10Cap::PICKS[first]
             elsif Ch10Cap.gym || Ch10Cap.travel then (commands.length == 2 ? 0 : commands.length - 1)
             else (Ch10Cap.choices.shift || 0)
             end
      DemoRun.log("choice #{pick}: #{commands[pick]} (of #{commands.map(&:to_s).inspect})")
      20.times { Graphics.update }
      return pick
    end
    return c10_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c10_pbCommandPhase pbCommandPhase unless method_defined?(:c10_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}" }
        names = ["wild #{@battlers[1]&.species}"] if names.empty?
        DemoRun.log("battle vs #{names.join(' + ')}")
        Ch10Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c10_pbCommandPhase
    end
  end
end
