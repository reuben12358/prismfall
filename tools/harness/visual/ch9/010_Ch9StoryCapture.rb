#===============================================================================
# Ch9 "The Iron Conclave" in the real engine, dev tool (mapgen/layouts/story_ch9.py on Gemini's Ashmarch / Long Drop /
# Ironreach maps and our 264 / 265, layouts/ironreach_shafts.py; mapgen/puzzles/pit.py for Gym 8).
#   ONE continuous walk from Chapter 8's end (/home/claude/prismfall_chain/ch8_end.rxdata, the real save ch8/008's walk
#   wrote). No step or flag is set by hand and nothing is teleported: every map change is a real exit walked onto, or a
#   scene's own transfer (the cage, the night's sleep, the Interlude).
#   243 west -> 660 "Eight Years Late" (0 -> 1) -> 661 -> 634 -> 630 -> 621 -> 601 -> 603 -> 602 -> 594 -> 672 "The
#   Cage" (-> 2, down to 260) -> the arrival; the Pit's door shut -> 263 "The Conclave Opens" (-> 3) -> free roam ->
#   "The Bracket" + Kestrel (-> 4) -> the Open + K4 (-> 5, S122) -> out to 260, the Pit's door -> Gym 8 WALKED (270 ->
#   271 -> 272 -> 273 -> 274, the solver's routes; a room's trainers reset by walking out and back in) -> Kaito (-> 6)
#   -> 270 Odessa's Fly -> the gym door, at 6, opens on 265 "Somewhere Useful" (Teo) -> the shaft stair up -> 263 "The
#   Vote" + the tag battle (-> 7) -> the east gallery's ring stair -> 264 "Get Back", the Mourner, IR-1 (-> 8, S124),
#   :ch9_teo_sable (-> 9) -> down to 263 "Mandate Jurisdiction" (-> 10, S123) + "A Seat to Fill" (-> 11) -> out to 260,
#   into 261: the night bulletin, sleep -> Interlude II on 294 -> END OF ACT II (12, STORY_ACT 3, STORY_CHAPTER 10) ->
#   261 -> saves /home/claude/prismfall_chain/ch9_end.rxdata.
# Battles are auto-won by the harness (fights are proven by the battle harness). Choices are picked by their label
# (Larch: "Where are you going?", the Mourner: "What are you doing?", Sable in the shafts: "No.", CH9_TEO=chase_sable
# for "Go after Sable."), the rest in order from CH9_CHOICES (Celestine, Rowan's words; default 0,1).
# CH9_SHOTS=1 records the key beats (every CH9_EVERY-th frame, >= 30) into frames/ch9_*; delete them after.
# CH9_FROM=gym|bulletin (debugging only) loads CH9_SAVE_GYM / the mid-chapter save this walk writes at those points.
#   cp maps_out/Data/Map{243,260,261,262,263,264,265,270,271,272,273,274,294,594,601,602,603,621,630,634,660,661,672}.rxdata \
#      maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt "$RUN/game/Data/"
#   RUN_TIMEOUT=5400 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch9/010_Ch9StoryCapture.rb --plan ch9story
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch9story")
  module Ch9Cap
    @choices = (ENV["CH9_CHOICES"] || "0,1").split(",").map(&:to_i)
    @battles = []
    @gym = false
    @travel = false
    @visited = []
    class << self; attr_accessor :choices, :battles, :gym, :travel, :visited; end
    # choices by their first option's label: the index to pick
    PICKS = {
      "Where are you going?"      => 0,
      "Take it."                  => 1,                       # Sable in the shafts (GO_PULL_THE_NAIL): "No."
      "Step away from the Plate." => 1,                       # "What are you doing?"
      "Go to Teo."                => (ENV["CH9_TEO"] == "chase_sable" ? 1 : 0)
    }
    # the solver's routes (mapgen/puzzles/pit.py; regenerate after Gemini changes 271-273): U/D/L/R a step,
    # u/d/l/r face that way and use (a push or a bell)
    ROUTES = {
      "271w" => "LLLLLULUUURUULLLLUUUUUUURRUUUu",
      "271e" => "RRRRRRRUUUUUUUUULLLLUUUUUUUUUUUUUURRDRr",
      "272"  => "LLUURUULUULLLLLLuUuULRuRRRRRRRUURLLLLLLLDLuDRRRRRRRRRURRRRRRUDDDDRuUuULRRUULLUULDDDRDRuLLLLLLLLRRUULLu",
      "273"  => (ENV["CH9_R273"] || "LUUULLUUUULUrRrRrUUUUUDDLLLULUUUrRURRRRD")
    }
    CHAIN_DIR = "/home/claude/prismfall_chain"
  end
  class << DemoRun
    alias c9_log0 log unless method_defined?(:c9_log0)
    def log(msg); c9_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    def c9_run(limit, min = 30)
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

    def c9_idle?; return !c9_busy?; end

    def c9_fail(msg)
      log("FAIL #{msg} (#{c9_state})")
      self.auto = false
      stop
      log("done")
      exit!(1)                                       # a plain exit is caught and the engine waits out its timeout
    end

    def c9_state
      "CH9_STEP=#{$game_variables[130]} STORY_CHAPTER=#{$game_variables[102]} map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y}"
    end

    def c9_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting)
    end

    def c9_settle(limit = 3000); c9_run(limit, 20) { c9_idle? }; end

    C9_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    def c9_blocked
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.through
        blocked[[e.x, e.y]] = true if e.character_name.to_s != "" || e.tile_id > 0
      end
      return blocked
    end

    # the PLAYER's passability (bridges over water only from a bridge), not the generic event one
    def c9_can_step?(x, y, d)
      return $game_player.can_move_from_coordinate?(x, y, d) if $game_player.respond_to?(:can_move_from_coordinate?)
      return $game_player.passable?(x, y, d)
    end

    # the player's steps (directions) to a tile next to one of `targets` ([[x, y], ...]) and the last facing; or to
    # the tile itself with exact: true. nil = no way.
    def c9_plan(targets, exact = false)
      blocked = c9_blocked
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
          next if !c9_can_step?(c[0], c[1], d)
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
    def c9_walk(tx, ty, how = :use, limit = 6000)
      return c9_go([[tx, ty]], how, limit)
    end

    def c9_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      f = 0; replans = 0
      loop do
        f += c9_run(600, 1) { c9_idle? }
        return [false, f] if f > limit
        return [true, f] if $game_map.map_id != map0
        plan = c9_plan(targets, exact)
        if plan.nil?
          replans += 1
          return [false, f] if replans > 20
          f += c9_run(30, 30) { true }
          next
        end
        dirs, face = plan
        moved_all = true
        dirs.each do |d|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += c9_run(600, 1) { c9_idle? }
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
          c9_run(6, 6) { true }
          $game_player.instance_variable_set(:@c9_use, true)
        end
        f += c9_run(60, 8) { c9_busy? }
        f += c9_run(limit, 1) { c9_idle? }
        return [true, f]
      end
    end

    # every event on this map whose live page moves the player to `target` (Transfer Player or a scripted transfer)
    def c9_warps_to(target)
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
    def c9_travel(maps, label = nil)
      maps.each do |m|
        next if $game_map.map_id == m
        from = $game_map.map_id
        ws = c9_warps_to(m)
        c9_fail("#{label || 'travel'}: no exit from #{from} to #{m}") if ws.empty?
        Ch9Cap.travel = true
        Ch9Cap.visited = []
        ok, f = c9_go(ws.map { |e| [e.x, e.y] }, :touch, 40000)
        Ch9Cap.travel = false
        c9_run(900, 5) { Ch9Cap.visited.include?(m) && !$game_temp.player_transferring }
        log("RESULT walk #{from} -> #{m}: ok=#{ok} #{c9_state} via=#{Ch9Cap.visited.inspect} battles=#{Ch9Cap.battles.length} frames=#{f}")
        c9_fail("#{label || 'travel'}: stuck on #{from}, not on #{m}") if !Ch9Cap.visited.include?(m)
        break if $game_map.map_id != m             # a scene there moved you on (the cage): the rest of the list is moot
        c9_settle(20000)
      end
    end

    # replay a solver route (puzzles/pit.py) step by step, exactly as the proof walked it
    C9_KEY = { "U" => 8, "D" => 2, "L" => 4, "R" => 6 }
    def c9_replay(label, route)
      c9_fail("no route for #{label}") if route.to_s.empty?
      route.each_char.with_index do |ch, i|
        c9_run(600, 1) { c9_idle? }
        $PokemonMap.strengthUsed = true if $PokemonMap          # Strength is out (the boulders' own check)
        d = C9_KEY[ch.upcase]
        if ch == ch.upcase
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          c9_run(600, 1) { c9_idle? }
          moved = ($game_player.x != x0 || $game_player.y != y0)
          log("RESULT #{label} step #{i} #{ch}: did not move at #{x0},#{y0}") if !moved
        else
          $game_player.turn_generic(d)
          c9_run(10, 2) { true }
          $game_player.instance_variable_set(:@c9_use, true)
          c9_run(900, 50) { c9_idle? }
        end
      end
      c9_run(600, 1) { c9_idle? }
      log("RESULT #{label}: route #{route.length} done at #{$game_player.x},#{$game_player.y} map=#{$game_map.map_id} " \
          "S340-344=#{(340..344).map { |s| $game_switches[s] ? 1 : 0 }.join} rounds=#{$game_variables[340]} pushes=#{$game_variables[341]}")
    end

    def c9_ev(name); return $game_map.events.values.find { |e| e.name == name }; end

    # a room's trainers first (they walk up to you when they see you, which the step-level proof doesn't model: it keeps
    # them on their marks), then out of the room's own door and back in: partners and boulders on their marks again
    def c9_trainers(mid, back_to, ax, ay)
      $game_map.events.values.select { |e| e.name =~ /\ATrainer\(/ }.each do |e|
        next if $game_self_switches[[mid, e.id, "A"]]
        ok, f = c9_walk(e.x, e.y, :use)
        log("RESULT #{mid} trainer at #{e.x},#{e.y}: ok=#{ok} battles=#{Ch9Cap.battles.length}")
      end
      c9_travel([back_to, mid], "#{mid} out and back in")
      ok, f = c9_go([[ax, ay]], :touch, 3000, exact: true)
      c9_settle(200)
      log("RESULT #{mid} back in at #{$game_player.x},#{$game_player.y} (route start #{ax},#{ay})")
      c9_fail("#{mid}: not at the route's start") if [$game_player.x, $game_player.y] != [ax, ay]
    end
    def c9_selfsw(name, ch = "A")
      ev = c9_ev(name)
      return nil if !ev
      return $game_self_switches[[$game_map.map_id, ev.id, ch]]
    end
    def c9_at(*names); return names.map { |n| e = c9_ev(n); "#{n}:#{e&.x},#{e&.y}#{(e && e.character_name.to_s == '') ? '(hidden)' : ''}" }.join(" "); end

    def c9_names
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

    def c9_shots_on(name)
      return if ENV["CH9_SHOTS"] != "1"
      self.every = [(ENV["CH9_EVERY"] || 30).to_i, 30].max
      record(name)
    end

    def c9_chain_save(name)
      Dir.mkdir(Ch9Cap::CHAIN_DIR) if !Dir.exist?(Ch9Cap::CHAIN_DIR)
      Game.save("#{Ch9Cap::CHAIN_DIR}/#{name}.rxdata", safe: true)
      log("RESULT chain saved #{Ch9Cap::CHAIN_DIR}/#{name}.rxdata: #{c9_state}")
    end

    def c9_chain_load(name)
      path = "#{Ch9Cap::CHAIN_DIR}/#{name}.rxdata"
      return false if !File.exist?(path)
      SaveData.mark_values_as_unloaded                 # Game.start_new marked them loaded: load_all_values would skip them
      Game.load(SaveData.read_from_file(path))
      c9_names
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT start: loaded #{path}: CH8_STEP=#{$game_variables[129]} badges=#{$player.badge_count} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c9_state}")
      return true
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("ch9 story capture boot ok; choices #{Ch9Cap.choices.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c9_names
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      self.every = 30
      self.auto = true
      t0 = System.uptime
      from = ENV["CH9_FROM"].to_s
      save = (from == "") ? "ch8_end" : "ch9_mid_#{from}"
      c9_fail("no save #{save} in #{Ch9Cap::CHAIN_DIR}") if !c9_chain_load(save)
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      log("RESULT CH9_FROM=#{from}: a re-test from this walk's own mid-chapter save, not the verifying run") if from != ""
      c9_settle(3000)
      if from == ""
      # --- out of Cindervault by the west gate; 660: "Eight Years Late" (0 -> 1)
      c9_travel([243]) if $game_map.map_id != 243 && $game_map.map_id != 660
      c9_shots_on("ch9_road")
      c9_travel([660])
      f = c9_run(6000) { $game_variables[130] >= 1 && c9_idle? }
      stop
      log("RESULT eight years late: CH9_STEP=#{$game_variables[130]} larch_gone=#{c9_at('Larch (mile-fort)')} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} story_items=#{(PrismfallMaps.flags[:story_items] rescue nil).inspect}")
      c9_fail("Larch's goodbye did not reach 1") if $game_variables[130] < 1
      # --- the Iron Road: the Ironway, Leach Ford, Charwell, the Leach Canyons, the Rib Road, the Highwold, Candle Down,
      #     the Four Ways, the Long Drop: "The Cage" (1 -> 2) drops you on 260's cage-foot
      c9_travel([661, 634, 630, 621, 601, 603, 602, 594], "the Iron Road")
      c9_shots_on("ch9_cage")
      c9_travel([672], "the Long Drop")
      f = c9_run(9000) { $game_map.map_id == 260 && $game_variables[130] >= 2 && c9_selfsw("Ironreach Arrival") && c9_idle? }
      stop
      log("RESULT the cage + arrival: CH9_STEP=#{$game_variables[130]} map=#{$game_map.map_id} arrivalA=#{c9_selfsw('Ironreach Arrival').inspect} frames=#{f}")
      c9_fail("the cage did not bring you down to 260 at 2") if $game_map.map_id != 260 || $game_variables[130] < 2
      ok, f = c9_walk(21, 35, :touch)
      log("RESULT pit door at CH9_STEP 2: map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y}")
      c9_fail("the Pit let the player in before K4") if $game_map.map_id != 260
      # --- 263: "The Conclave Opens" (2 -> 3)
      c9_shots_on("ch9_rollcall")
      c9_travel([263])
      f = c9_run(9000) { $game_variables[130] >= 3 && c9_idle? }
      stop
      log("RESULT roll-call: CH9_STEP=#{$game_variables[130]} #{c9_at('Hollis', 'Valen', 'Odessa', 'Rowan', 'Juno (with Rowan)', 'Kaito', 'Ysolde')} frames=#{f}")
      c9_fail("the roll-call did not reach 3") if $game_variables[130] < 3
      # --- free roam: Juno and Rowan, the envoys, Celestine
      ok, f = c9_walk(18, 10, :use); log("RESULT juno+rowan: ok=#{ok} ring=#{pfm?(:ch9_juno_rowan).inspect} frames=#{f}")
      ok, f = c9_walk(21, 2, :use); log("RESULT anja+envoys: ok=#{ok} lease=#{pfm?(:ch9_lease).inspect} frames=#{f}")
      ok, f = c9_walk(28, 10, :use); log("RESULT celestine: ok=#{ok} frames=#{f}")
      # --- "The Bracket" (Nell), then Kestrel by the Pit's wall (-> 4)
      ok, f = c9_walk(16, 28, :use)
      log("RESULT bracket: ok=#{ok} bracket=#{pfm?(:ch9_bracket).inspect} kestrelA=#{c9_selfsw('Kestrel').inspect} frames=#{f}")
      ok, f = c9_walk(23, 26, :use)
      log("RESULT kestrel: CH9_STEP=#{$game_variables[130]} #{c9_at('Kestrel', 'Scizor')} frames=#{f}")
      c9_fail("Kestrel did not move the step to 4") if $game_variables[130] < 4
      # --- the Open and K4 (-> 5)
      n0 = Ch9Cap.battles.length
      c9_shots_on("ch9_open")
      ok, f = c9_walk(16, 28, :use, 20000)
      stop
      log("RESULT the open + K4: CH9_STEP=#{$game_variables[130]} S122=#{$game_switches[122]} rounds=#{[1, 2, 3].map { |i| pfm?("ch9_open#{i}".to_sym) ? 1 : 0 }.join} " \
          "chalk=#{pfm_has?(:OPENCHAMPIONSCHALK).inspect} battles=#{Ch9Cap.battles[n0..-1].inspect} frames=#{f}")
      c9_fail("K4 did not reach 5") if $game_variables[130] < 5
      # --- out to 260 and in at the Pit's door: Gym 8
      c9_travel([260, 270], "to the Pit")
      c9_chain_save("ch9_mid_gym")
      end
      if from != "bulletin"
      log("RESULT pit door at CH9_STEP 5: map=#{$game_map.map_id}")
      c9_fail("the Pit's door did not open at 5") if $game_map.map_id != 270
      ok, f = c9_walk(7, 13, :use); log("RESULT gym guide: ok=#{ok}")
      Ch9Cap.gym = true
      c9_travel([271], "into 271")
      c9_trainers(271, 270, 14, 22)
      c9_replay("271 west", Ch9Cap::ROUTES["271w"])
      c9_fail("271 west bell not rung") if !$game_switches[344]
      ok, f = c9_go([[14, 22]], :touch, 3000, exact: true)    # back to the foot of the room, by the door mat
      c9_fail("271: not back at 14,22") if [$game_player.x, $game_player.y] != [14, 22]
      c9_replay("271 east", Ch9Cap::ROUTES["271e"])
      c9_fail("271 east bell not rung") if !$game_switches[340]
      c9_travel([272], "into 272")
      c9_trainers(272, 271, 14, 22)
      c9_replay("272", Ch9Cap::ROUTES["272"])
      c9_fail("272 bell not rung") if !$game_switches[341]
      c9_travel([273], "into 273")
      c9_trainers(273, 272, 10, 22)
      c9_replay("273", Ch9Cap::ROUTES["273"])
      c9_fail("273 plates not held") if !$game_switches[342]
      c9_travel([274], "into 274")
      Ch9Cap.gym = false
      n0 = Ch9Cap.battles.length
      ok, f = c9_walk(10, 5, :use)
      log("RESULT kaito: CH9_STEP=#{$game_variables[130]} badge8=#{$player.badges[7].inspect} TM31=#{$bag.quantity(:TM31)} " \
          "battles=#{Ch9Cap.battles[n0..-1].inspect} frames=#{f}")
      c9_fail("Kaito did not reach 6") if $game_variables[130] < 6 || !$player.badges[7]
      c9_travel([270], "back to the foyer")
      o = c9_ev("Odessa (HM02 Fly)")
      ok, f = c9_walk(o.x, o.y, :use) if o
      log("RESULT odessa: HM02=#{$bag.quantity(:HM02)} fly=#{pfm?(:ch9_fly).inspect} at=#{o&.x},#{o&.y}")
      # --- the gym's door at 6: up through the old shafts (265, Teo), the shaft stair, 263 "The Vote" (6 -> 7)
      c9_shots_on("ch9_shafts")
      c9_travel([265], "the gym door at 6")
      f = c9_run(6000) { c9_selfsw("Somewhere Useful") && c9_idle? }
      log("RESULT somewhere useful: teo=#{c9_selfsw('Somewhere Useful').inspect} #{c9_state} frames=#{f}")
      c9_fail("Teo's scene did not play on 265") if !c9_selfsw("Somewhere Useful")
      c9_travel([263], "the shaft stair")
      stop
      c9_shots_on("ch9_vote")
      f = c9_run(12000) { $game_variables[130] >= 7 && c9_idle? }
      stop
      log("RESULT the vote: CH9_STEP=#{$game_variables[130]} battles=#{Ch9Cap.battles[-1].inspect} #{c9_at('Rubble 2', 'Corvin', 'Kestrel (bench)')} tone=#{$game_screen.tone.red.round} frames=#{f}")
      c9_fail("The Vote did not reach 7") if $game_variables[130] < 7
      # --- up the east gallery's stair to the Reliquary: "Get Back", the Mourner, IR-1 (-> 8), the choice (-> 9)
      c9_shots_on("ch9_reliquary")
      c9_travel([264], "the ring stair")
      f = c9_run(20000) { $game_variables[130] >= 9 && c9_idle? }
      stop
      log("RESULT the reliquary: CH9_STEP=#{$game_variables[130]} S124=#{$game_switches[124]} ch9_teo_sable=#{pf_choice(:ch9_teo_sable).inspect} " \
          "comm=#{(PrismfallMaps.flags[:story_items] || []).include?(:COMMDEVICE)} battles=#{Ch9Cap.battles.last(2).inspect} frames=#{f}")
      c9_fail("the Reliquary did not reach 9") if $game_variables[130] < 9
      # --- back down: "Mandate Jurisdiction" (9 -> 10) and "A Seat to Fill" (-> 11)
      c9_shots_on("ch9_mandate")
      c9_travel([263], "down from the ring")
      f = c9_run(15000) { $game_variables[130] >= 11 && c9_idle? }
      stop
      log("RESULT mandate + seat: CH9_STEP=#{$game_variables[130]} S123=#{$game_switches[123]} V113=#{$game_variables[113]} V111=#{$game_variables[111]} " \
          "rowan_words=#{pf_choice(:ch9_rowan_words).inspect} bond_juno=#{(pf_bond(:JUNO) rescue '?')} bond_kestrel=#{(pf_bond(:KESTREL) rescue '?')} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} frames=#{f}")
      c9_fail("Mandate / Seat did not reach 11") if $game_variables[130] < 11
      c9_travel([260], "out of the Pit")
      c9_chain_save("ch9_mid_bulletin")
      end
      # --- 261: the night bulletin; sleep; Interlude II on 294
      c9_travel([261], "to the Center")
      f = c9_run(6000) { $game_map.map_id == 294 && c9_idle? }
      log("RESULT bulletin -> interlude: map=#{$game_map.map_id} V119=#{$game_variables[119]} name=#{$player.name} " \
          "party=#{$player.party.map { |p| p.species }.inspect} pos=#{$game_player.x},#{$game_player.y} frames=#{f}")
      c9_fail("Interlude II did not start") if $game_map.map_id != 294 || $game_variables[119] != 2
      c9_settle(600)
      ok, f = c9_walk(19, 34, :touch); log("RESULT stair too early: map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y}")
      ok, f = c9_walk(19, 20, :use); log("RESULT the bride tree: ok=#{ok} done=#{pfm?(:il2_tree).inspect}")
      g = c9_ev("Glasswood")   # by the Bride Tree
      ok, f = c9_walk(g.x, g.y, :use) if g; log("RESULT glasswood: ok=#{ok} done=#{pfm?(:il2_trev).inspect} at=#{g&.x},#{g&.y}")
      ok, f = c9_walk(8, 6, :use); log("RESULT the shed: ok=#{ok} done=#{pfm?(:il2_shed).inspect} pos=#{$game_player.x},#{$game_player.y}")
      c9_shots_on("ch9_interlude")
      ok, f = c9_walk(19, 34, :touch, 8000)
      c9_run(3000, 30) { $game_map.map_id == 261 && c9_idle? }
      stop
      log("RESULT end of act II: map=#{$game_map.map_id} CH9_STEP=#{$game_variables[130]} V119=#{$game_variables[119]} STORY_ACT=#{$game_variables[101]} " \
          "STORY_CHAPTER=#{$game_variables[102]} name=#{$player.name} party=#{$player.party.map { |p| p.species }.inspect} secs=#{(System.uptime - t0).round(1)}")
      c9_fail("Act II did not end") if $game_variables[130] < 12 || $game_variables[101] != 3 || $game_variables[102] != 10
      c9_settle(600)
      self.auto = false
      c9_chain_save("ch9_end") if from == ""
      stop
      log("done")
    end
  end
  # every change of CH9_STEP as it happens (which map, which event)
  module Graphics
    @c9_step = nil
    class << self
      alias c9_update update unless method_defined?(:c9_update)
      def update
        c9_update
        Ch9Cap.visited << $game_map.map_id if $game_map && Ch9Cap.visited.last != $game_map.map_id
        if $game_variables && DemoRun.started && $game_variables[130] != @c9_step
          DemoRun.log("RESULT step #{@c9_step.inspect} -> #{$game_variables[130]} on map #{$game_map&.map_id} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c9_step.nil?
          @c9_step = $game_variables[130]
        end
      end
    end
  end
  module Input
    class << self
      alias c9_trigger? trigger? unless method_defined?(:c9_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto
          if $game_player && $game_player.instance_variable_get(:@c9_use)     # a walk's or route's use: one press, now
            $game_player.instance_variable_set(:@c9_use, false)
            @c9_used = DemoRun.frame
            return true
          end
          # otherwise only to read on: a message, a battle, a menu (never at a free player, who'd talk to whatever
          # was in front of them on the road)
          free = $scene.is_a?(Scene_Map) && !$game_temp.message_window_showing && !$game_temp.in_battle &&
                 !$game_system.map_interpreter.running?
          return false if free
          return false if DemoRun.frame % 45 != 0 || @c9_used == DemoRun.frame
          @c9_used = DemoRun.frame
          return true
        end
        return c9_trigger?(button)
      end
    end
  end
  alias c9_pbShowCommands pbShowCommands unless defined?(c9_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      first = commands[0].to_s.gsub(/\\[a-z]+\[[^\]]*\]|<[^>]*>/i, "").strip
      pick = if Ch9Cap::PICKS.key?(first) then Ch9Cap::PICKS[first]
             elsif Ch9Cap.gym || Ch9Cap.travel then (commands.length == 2 ? 0 : commands.length - 1)
             else (Ch9Cap.choices.shift || 0)
             end
      DemoRun.log("choice #{pick}: #{commands[pick]} (of #{commands.map(&:to_s).inspect})")
      20.times { Graphics.update }
      return pick
    end
    return c9_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c9_pbCommandPhase pbCommandPhase unless method_defined?(:c9_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}" }
        names = ["wild #{@battlers[1]&.species}"] if names.empty?
        DemoRun.log("battle vs #{names.join(' + ')}")
        Ch9Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c9_pbCommandPhase
    end
  end
end
