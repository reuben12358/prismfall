#===============================================================================
# Ch12 "Dead Letters" in the real engine, dev tool (mapgen/layouts/story_ch12.py). ONE continuous walk from Chapter 11's
# end (/home/claude/prismfall_chain/ch11_end.rxdata, the real save the Ch11 walk writes): no step or flag set by hand,
# no teleport; every map change is a real exit walked onto (c12_travel) or a scene's own transfer.
#   730 the boarding (Ch11's close) -> 732 the mail-ship (0 -> 1) -> 724/725/726 the Cloudstair -> 320 arrival (-> 2) ->
#   the Gym door slate -> 325 Guest of the Post (-> 3) -> 324/320/323 -> 326 Flight Safety + the mirror gag (-> 4) ->
#   323/320 -> Gym 11 walked on mapgen/puzzles/galepost.py's routes -> 333 Odessa (-> 5) -> 330/320/321 Midnight ->
#   744/745/746 the broadcast (-> 6, S131) -> 745 the SPLITTER CASING -> 324 -> 325 the raid (-> 7) -> 332 K5 (-> 8) ->
#   324/320/322 Status -> 320/321 the dawn news -> the rest bench: Interlude III on 983 Voss's office as Kestrel (the
#   folder, "Sign the contract.", -> 9, V119 3 -> 0) -> 320/324/740 "Half a Second" (-> 10, V102 13) ->
#   /home/claude/prismfall_chain/ch12_end.rxdata.
# Battles are auto-won (fights are proven by the battle harness). CH12_LETTER picks the letter (0 keep, 1 send, 2 burn).
# Re-tests from a hand-built start (never the verifying run): CH12_FROM=ship (730, Ch11 at step 9) | midnight | raid
# (V133 5) | causeway (V133 9 at 321). CH12_SHOTS=1 records the story scenes every CH12_EVERY frames into
# frames/ch12_story; delete frames/ch12_* and game/Captures/ch12_* after. RESULT lines in demo.log; a failed stage stops.
#   python3 -I mapgen/export_tilesets_rxdata.py
#   cp maps_out/Data/Map32[0-6].rxdata maps_out/Data/Map33[0-3].rxdata maps_out/Data/Map7{24,25,26,30,32,40,44,45,46}.rxdata maps_out/Data/system_prismfall.txt "$RUN/game/Data/"
#   bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch12/010_Ch12StoryCapture.rb --plan ch12story
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch12story")
  module Ch12Cap
    @choices = []
    @battles = []
    @visited = []
    @travel = false
    CHAIN_DIR = "/home/claude/prismfall_chain"
    class << self; attr_accessor :choices, :battles, :visited, :travel; end
  end
  class << DemoRun
    C12_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    def c12_run(limit, min = 30)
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

    def c12_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.jumping? || $game_player.move_route_forcing || $game_temp.message_window_showing ||
             $game_temp.in_battle || $game_map.events.values.any?(&:starting)
    end
    def c12_idle?; return !c12_busy?; end
    def c12_step; return $game_variables[133]; end

    def c12_fail(msg)
      log("FAIL #{msg} | #{c12_state}")
      self.auto = false
      stop
      log("done")
      exit
    end

    def c12_state
      "V133=#{$game_variables[133]} S131-133=#{(131..133).map { |i| $game_switches[i] ? 1 : 0 }.join} V114=#{$game_variables[114]} " \
        "V119=#{$game_variables[119]} V102=#{$game_variables[102]} map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} shot=#{@shots.inspect}"
    end

    def c12_goto(map, x, y, dir)
      $game_temp.player_new_map_id = map; $game_temp.player_new_x = x; $game_temp.player_new_y = y
      $game_temp.player_new_direction = dir; $game_temp.player_transferring = true
      c12_run(300, 5) { $game_map.map_id == map && !$game_temp.player_transferring }
    end

    # tiles a walk must not step on: anything solid, and every touch tile (lane mouths, chutes, slates) but the target
    def c12_blocked(tx, ty)
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.x == tx && e.y == ty
        blocked[[e.x, e.y]] = true if (!e.through && (e.character_name.to_s != "" || e.tile_id > 0)) || e.trigger == 1 || e.trigger == 2
      end
      return blocked
    end

    # the first step toward (tx, ty) (exact: true) or a tile next to it; 0 = there, nil = no way
    def c12_route(tx, ty, exact = false)
      blocked = c12_blocked(tx, ty)
      start = [$game_player.x, $game_player.y]
      done = exact ? ->(c) { c == [tx, ty] } : ->(c) { (c[0] - tx).abs + (c[1] - ty).abs == 1 }
      return 0 if done.call(start)
      first = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C12_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if first.key?(n) || blocked[n] || !$game_player.passable?(c[0], c[1], d)
          first[n] = first[c] || d
          return first[n] if done.call(n)
          q << n
        end
      end
      return nil
    end

    def c12_press; $game_player.instance_variable_set(:@c12_use, true); end

    # walk next to (tx, ty) and use it (:use) or step onto it (:touch); waits for whatever it starts to finish
    def c12_walk(tx, ty, how = :use, limit = 6000)
      map0 = $game_map.map_id
      f = 0; stuck = 0; acting = false; seen = false
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return [false, f] if f > limit
        busy = c12_busy?
        seen = true if busy && acting
        next if busy
        if acting
          next if !seen && $game_map.map_id == map0 && f < limit
          return [true, f]
        end
        d = c12_route(tx, ty)
        if d.nil?
          stuck += 1
          if stuck > 90
            log("stuck to #{tx},#{ty} from #{$game_player.x},#{$game_player.y} on #{$game_map.map_id}")
            return [false, f]
          end
          next
        end
        stuck = 0
        if d == 0
          dx, dy = tx - $game_player.x, ty - $game_player.y
          dir = (dx > 0) ? 6 : (dx < 0) ? 4 : (dy > 0) ? 2 : 8
          acting = true
          if how == :touch then $game_player.move_generic(dir) else $game_player.turn_generic(dir); c12_press end
          next
        end
        $game_player.move_generic(d)
      end
    end

    # walk onto (tx, ty) exactly, face `dir` and press USE once (a push); waits for the script to finish
    def c12_push(tx, ty, dir, limit = 3000)
      f = 0
      loop do
        c12_run(900, 1) { c12_idle? }
        break if $game_player.x == tx && $game_player.y == ty
        d = c12_route(tx, ty, true)
        return false if d.nil? || f > limit
        $game_player.move_generic(d)
        f += 1
      end
      $game_player.turn_generic(dir)
      c12_run(6, 2) { true }
      c12_press
      c12_run(900, 30) { c12_idle? }
      return true
    end


    # ---- the real exits, map by map (no teleport): ported from ch10/010's walker
    def c12_solid
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.through && e.trigger != 1 && e.trigger != 2
        blocked[[e.x, e.y]] = true if e.character_name.to_s != "" || e.trigger == 1 || e.trigger == 2
      end
      return blocked
    end

    def c12_can_step?(x, y, d)
      return $game_player.can_move_from_coordinate?(x, y, d) if $game_player.respond_to?(:can_move_from_coordinate?)
      return $game_player.passable?(x, y, d)
    end

    # steps to a tile next to one of `targets` (or onto it with exact: true) and the last facing; nil = no way
    def c12_plan(targets, exact = false)
      blocked = c12_solid
      goal = {}
      targets.each do |tx, ty|
        if exact
          goal[[tx, ty]] = nil
        else
          C12_DIRS.each { |d, (dx, dy)| goal[[tx - dx, ty - dy]] ||= d }
        end
        blocked.delete([tx, ty])
      end
      start = [$game_player.x, $game_player.y]
      return [[], goal[start]] if goal.key?(start)
      prev = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C12_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if prev.key?(n) || !$game_map.valid?(n[0], n[1]) || blocked[n]
          next if !c12_can_step?(c[0], c[1], d)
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

    def c12_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      f = 0; replans = 0
      loop do
        f += c12_run(600, 1) { c12_idle? }
        return [false, f] if f > limit
        return [true, f] if $game_map.map_id != map0
        plan = c12_plan(targets, exact)
        if plan.nil?
          replans += 1
          return [false, f] if replans > 20
          f += c12_run(30, 30) { true }
          next
        end
        dirs, face = plan
        moved_all = true
        dirs.each do |d|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += c12_run(600, 1) { c12_idle? }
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
        if how == :touch then $game_player.move_generic(face) else $game_player.turn_generic(face); c12_run(6, 6) { true }; c12_press end
        f += c12_run(60, 8) { c12_busy? }
        f += c12_run(limit, 1) { c12_idle? }
        return [true, f]
      end
    end

    def c12_warps_to(target)
      $game_map.events.values.select do |e|
        list = e.list rescue nil
        next false if !list
        list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == target) ||
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{target}\b/)
        end
      end
    end

    def c12_travel(maps, label = nil)
      maps.each do |m|
        next if $game_map.map_id == m
        from = $game_map.map_id
        ws = c12_warps_to(m)
        c12_fail("#{label || 'travel'}: no exit from #{from} to #{m}") if ws.empty?
        Ch12Cap.travel = true
        Ch12Cap.visited = []
        ok, f = c12_go(ws.map { |e| [e.x, e.y] }, :touch, 40000)
        Ch12Cap.travel = false
        c12_run(900, 5) { Ch12Cap.visited.include?(m) && !$game_temp.player_transferring }
        log("RESULT walk #{from} -> #{m}: ok=#{ok} #{c12_state} via=#{Ch12Cap.visited.inspect} battles=#{Ch12Cap.battles.length} frames=#{f}")
        c12_fail("#{label || 'travel'}: stuck on #{from}, not on #{m}") if !Ch12Cap.visited.include?(m)
        break if $game_map.map_id != m
        c12_run(20000, 20) { c12_idle? }
      end
    end

    def c12_chain_save(name)
      Dir.mkdir(Ch12Cap::CHAIN_DIR) if !Dir.exist?(Ch12Cap::CHAIN_DIR)
      Game.save("#{Ch12Cap::CHAIN_DIR}/#{name}.rxdata", safe: true)
      log("RESULT chain saved #{Ch12Cap::CHAIN_DIR}/#{name}.rxdata: #{c12_state}")
    end

    def c12_chain_load(name)
      path = "#{Ch12Cap::CHAIN_DIR}/#{name}.rxdata"
      return false if !File.exist?(path)
      SaveData.mark_values_as_unloaded
      Game.load(SaveData.read_from_file(path))
      c12_names
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT start: loaded #{path}: V132=#{$game_variables[132]} badges=#{$player.badge_count} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c12_state}")
      return true
    end

    # a hand-built start, for re-testing one part of the chapter (never the verifying run)
    def c12_test_start(map, x, y, step, chapter)
      Game.start_new
      c12_names
      pbChangePlayer(1)
      $player.name = "Wren"
      Prismfall.record_starter(:CHARMANDER) rescue nil
      $player.party = [DemoRun.mon(:SWAMPERT, 55, [:SURF, :EARTHQUAKE, :ICEBEAM, :PROTECT]),
                       DemoRun.mon(:GARDEVOIR, 55, [:PSYCHIC, :MOONBLAST, :THUNDERBOLT, :PROTECT])]
      ((step >= 5) ? 11 : 10).times { |i| $player.badges[i] = true }
      $game_variables[101] = 3; $game_variables[132] = (step < 0) ? 9 : 10; $game_variables[102] = chapter
      $game_variables[133] = [step, 0].max
      $game_switches[131] = $game_switches[132] = (step >= 7) if step >= 5
      $game_map.setup(map)
      $game_player.moveto(x, y); $game_player.turn_down
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT TEST START (CH12_FROM=#{ENV['CH12_FROM']}), set by hand, not the verifying run: #{c12_state}")
    end

    def c12_names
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

    def c12_ev(name); return $game_map.events.values.find { |e| e.name == name }; end
    def c12_selfsw(name, ch = "A")
      ev = c12_ev(name)
      return ev ? $game_self_switches[[$game_map.map_id, ev.id, ch]] : nil
    end

    # one frame folder for the whole run; record() resets the counter, so the numbering carries over
    def c12_shots(on)
      return if ENV["CH12_SHOTS"] != "1"
      if on
        record("ch12_story")
        @shots = @c12_kept if @c12_kept
      else
        @c12_kept = @shots
        stop
      end
    end

    def c12_sacks
      %w[Sack1 Sack2 Sack3].map { |n| e = c12_ev(n); e ? "#{e.x},#{e.y}" : "-" }.join(" ")
    end

    def c12_wait_step(n, limit, label)
      f = c12_run(limit) { c12_step >= n && c12_idle? }
      log("RESULT #{label}: #{c12_state} frames=#{f}")
      c12_fail("#{label} did not reach CH12_STEP #{n}") if c12_step < n
    end

    # Gym 11 on the proofs' routes (mapgen/puzzles/galepost.py)
    G331 = [[11, 20, :touch], [24, 22, :use], [18, 20, :touch], [3, 19, :use], [6, 18, :touch], [11, 9, :touch],
            [24, 8, :use], [18, 9, :touch], [10, 11, :touch], [18, 20, :touch], [3, 19, :use], [6, 18, :touch],
            [11, 9, :touch], [20, 7, :touch]]
    # [where to stand, push direction] / :vaneN / :ride / :chute
    G332 = [[[8, 15], 6], [[10, 16], 8], [[10, 15], 8], [[13, 16], 4], [[12, 16], 4], [[10, 17], 8], [[10, 16], 8],
            [[10, 15], 8], :ride, [[12, 10], 6], [[13, 10], 6], :chute, :vaneN, [[11, 15], 4], [[10, 15], 4],
            [[9, 15], 4], [[9, 16], 6], [[10, 16], 6], [[11, 16], 6], [[12, 16], 6], :vaneN, :ride]

    def c12_gym
      ok, f = c12_walk(20, 10, :touch)
      c12_fail("the Gym door did not open at CH12_STEP #{c12_step}") if $game_map.map_id != 330
      c12_walk(8, 10, :use)
      c12_walk(10, 10, :touch)
      log("RESULT 330: S458=#{$game_switches[458]} pos=#{$game_player.x},#{$game_player.y}")
      c12_walk(10, 4, :touch)
      c12_fail("330 did not lead to 331") if $game_map.map_id != 331
      G331.each_with_index do |(x, y, how), i|
        ok, _f = c12_walk(x, y, how)
        log("RESULT 331 move #{i + 1} (#{how} #{x},#{y}): ok=#{ok} pos=#{$game_player.x},#{$game_player.y} " \
            "S355/357/358/359/455=#{[355, 357, 358, 359, 455].map { |s| $game_switches[s] ? 1 : 0 }.join}")
      end
      c12_walk(14, 4, :touch)
      c12_fail("331 did not lead to 332") if $game_map.map_id != 332
      G332.each_with_index do |mv, i|
        case mv
        when :ride  then ok, _f = c12_walk(10, 13, :touch)
        when :chute then ok, _f = c12_walk(12, 11, :touch)
        when :vaneN then ok, _f = c12_walk(8, 14, :use)
        else ok = c12_push(mv[0][0], mv[0][1], mv[1])
        end
        log("RESULT 332 move #{i + 1} (#{mv.inspect}): ok=#{ok} pos=#{$game_player.x},#{$game_player.y} sacks=#{c12_sacks} " \
            "V357-359=#{[357, 358, 359].map { |v| $game_variables[v] }.join('/')} S456=#{$game_switches[456]}")
      end
      c12_fail("332: the shutter did not open (S456)") if !$game_switches[456]
      c12_walk(14, 4, :touch)
      c12_fail("332 did not lead to 333") if $game_map.map_id != 333
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      letter = (ENV["CH12_LETTER"] || "0").to_i
      from = ENV["CH12_FROM"].to_s
      log("ch12 story capture boot ok; letter choice #{letter}; from #{from == '' ? 'ch11_end' : from}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c12_names
      case from
      when ""        then c12_fail("no save ch11_end in #{Ch12Cap::CHAIN_DIR} (the Ch9-11 walk writes it)") if !c12_chain_load("ch11_end")
      when "ship"    then c12_test_start(730, 28, 14, -1, 11)          # at Anchorhold's loader, Ch11 at its last step
      when "midnight", "raid" then c12_test_start(320, 19, 46, 5, 12)
      when "causeway" then c12_test_start(321, 12, 15, 9, 12)
      else c12_fail("unknown CH12_FROM #{from}")
      end
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      self.every = [(ENV["CH12_EVERY"] || 120).to_i, 15].max
      self.auto = true
      t0 = System.uptime
      return c12_second_half(t0, letter) if %w[midnight raid].include?(from)
      return c12_causeway(t0) if from == "causeway"
      c12_shots(true)
      # --- the seam: Ch11's close on 730 ("LARCH SPEAKS TONIGHT", story_ch11.py) boards the mail-ship and lands on 732,
      #     where the mail-ship scene (0 -> 1) plays. The Ch11 walk saves ch11_end AFTER that arrival, so from the chain
      #     save the step is already 1 here: it was played, by events, in the Ch11 walk's tail (its log: "after the
      #     mail-ship's arrival: CH12_STEP=1"). CH12_FROM=ship re-tests it from 730.
      if c12_step >= 1
        log("RESULT the mail-ship (0 -> 1): already played on 732 at the end of the Ch11 walk, before ch11_end was saved " \
            "(nothing set by hand; see the Ch11 walk's log and CH12_FROM=ship). #{c12_state}")
      else
        Ch12Cap.choices = [0]
        c12_run(20000) { c12_step >= 1 && $game_map.map_id == 732 && c12_idle? }
        log("RESULT 730 boarding -> 732: V132=#{$game_variables[132]} #{c12_state}")
      end
      c12_wait_step(1, 9000, "the mail-ship (732)")
      log("RESULT 732 loader faces you: #{c12_state} S867=#{$game_switches[867]}")
      if ENV["CH12_STOP"] == "ship"                      # a short re-test of the seam only
        c12_shots(false)
        log("RESULT end (CH12_STOP=ship): #{c12_state} secs=#{(System.uptime - t0).round(1)}")
        self.auto = false; stop; log("done")
        return
      end
      # --- the Tetherline, the Cloudstair (724-726), the summit gate -> 320: the arrival (-> 2)
      c12_shots(false)
      c12_travel([724, 725], "the Cloudstair")
      ["West Wind-Shaft Damper A", "East Wind-Shaft Damper B"].each do |n|    # 725's gale-shutter: both dampers shut
        e = c12_ev(n)
        ok, f = e ? c12_go([[e.x, e.y]], :use, 9000) : [false, 0]
        log("RESULT 725 #{n}: ok=#{ok} S861/862=#{$game_switches[861] ? 1 : 0}#{$game_switches[862] ? 1 : 0}")
      end
      c12_travel([726, 320], "the Cloudstair summit")
      c12_shots(true)
      c12_wait_step(2, 6000, "320 arrival")
      log("RESULT quest: #{($PokemonGlobal.pf_quests[:eighteen_roads] rescue nil).inspect} card=#{(Prismfall::ChapterCards.shown rescue '?')}")
      # --- the Gym is shut before the drill
      c12_shots(false)
      ok, f = c12_walk(20, 11, :touch)
      c12_run(120) { c12_idle? }
      log("RESULT gym slate (step #{c12_step}): ok=#{ok} #{c12_state}")
      c12_fail("the Gym door let the player in at CH12_STEP #{c12_step}") if $game_map.map_id != 320
      # --- 325: Guest of the Post (it plays inside the door walk)
      c12_shots(true)
      ok, f = c12_walk(31, 18, :touch)
      c12_wait_step(3, 9000, "325 Guest of the Post")
      # --- 326: Flight Safety, then the mirror gag at the puddle (out by the Skybridge Ward, the Mast Ward, the Lower Gantries)
      c12_shots(false)
      c12_travel([324, 320, 323, 326], "to the Smugglers' Gantry")
      c12_shots(true)
      c12_wait_step(4, 9000, "326 Flight Safety")
      log("RESULT mirror gag: player at #{$game_player.x},#{$game_player.y} (the puddle is 14,17)")
      # --- Gym 11, walked
      c12_shots(false)
      c12_travel([323, 320], "back to the Mast Ward")
      c12_gym
      c12_shots(true)
      ok, f = c12_walk(10, 5, :use)
      c12_wait_step(5, 3000, "333 Odessa")
      log("RESULT gym 11: badge11=#{$player.badges[10].inspect} TM51=#{$bag.quantity(:TM51)} battles=#{Ch12Cap.battles.inspect}")
      c12_fail("Gym 11 did not give the badge") if !$player.badges[10]
      c12_second_half(t0, letter)
    end

    def c12_second_half(t0, letter)
      # --- 321: Midnight at the rest bench (-> 744)
      if ENV["CH12_FROM"] != "raid"
        c12_travel(($game_map.map_id == 333) ? [330, 320, 321] : [320, 321], "to the Center") if $game_map.map_id != 321
        Ch12Cap.choices = [0]
        ok, f = c12_walk(3, 11, :use)
        c12_run(300) { c12_idle? }
        log("RESULT midnight: ok=#{ok} #{c12_state} frames=#{f}")
        c12_fail("Midnight did not take you to the Spire") if $game_map.map_id != 744
      else
        c12_travel([324, 744], "up the Spire lift (CH12_FROM=raid)")
      end
      # --- 744-746 Stormwatch Spire: up the stair, the two breakers, the roof: the broadcast (-> 6, S131), the bomb,
      #     745's descent (the SPLITTER CASING), down and out by the Skybridge balcony into the raid
      c12_shots(false)
      c12_walk(10, 5, :touch)
      c12_fail("744's stair did not lead to 745") if $game_map.map_id != 745
      c12_walk(6, 13, :use); c12_walk(26, 13, :use)
      log("RESULT 745 breakers: S741=#{$game_switches[741]} S742=#{$game_switches[742]} battles=#{Ch12Cap.battles.length}")
      c12_push(16, 18, 8)                                       # the core housing is used standing on it
      log("RESULT 745 core housing: S740=#{$game_switches[740]}")
      c12_shots(true)
      c12_walk(16, 9, :touch)                                   # the relay shutter (open: both breakers)
      c12_walk(16, 5, :touch)
      f = c12_run(12000) { c12_step >= 6 && $game_map.map_id == 745 && c12_idle? }
      log("RESULT 746 the broadcast + 745 the descent: #{c12_state} S743=#{$game_switches[743]} " \
          "story_items=#{(PrismfallMaps.flags[:story_items] rescue nil).inspect} frames=#{f}")
      c12_fail("the broadcast did not reach CH12_STEP 6 / S131") if c12_step < 6 || !$game_switches[131]
      c12_fail("the SPLITTER CASING was not picked up") if !$game_switches[743]
      c12_shots(false)
      c12_walk(16, 9, :touch)                                   # open for good once S131 is on
      c12_walk(16, 29, :touch)
      c12_walk(10, 24, :touch)
      c12_fail("the Spire did not lead out to 324") if $game_map.map_id != 324
      # --- 325: the raid (in by the east balcony), then the archive door -> 332: K5
      Ch12Cap.choices = (letter == 2) ? [2, 0] : [letter]     # the raid has no prompt; K5's letter is the next one
      c12_shots(true)
      c12_walk(22, 11, :touch)
      f = c12_run(12000) { c12_step >= 7 }
      log("RESULT 325 the raid: #{c12_state} S132=#{$game_switches[132]} frames=#{f}")
      c12_fail("the raid did not reach CH12_STEP 7") if c12_step < 7
      c12_wait_step(8, 15000, "332 K5")
      c12_run(600) { $game_map.map_id == 325 && c12_idle? }
      log("RESULT K5: ch12_letter=#{(pf_choice(:ch12_letter) rescue '?').inspect} story_items=#{(PrismfallMaps.flags[:story_items] rescue nil).inspect} " \
          "letter_item=#{($bag.quantity(:MORWENSLETTER) rescue '?')} battles=#{Ch12Cap.battles.inspect} #{c12_state}")
      c12_fail("K5 did not set S133 / V114 2") if !$game_switches[133] || $game_variables[114] != 2
      # --- 322: Status
      c12_shots(false)
      c12_travel([324, 320, 322], "to the Mart")
      Ch12Cap.choices = [2]                                     # the Mart's menu: "No, thanks"
      c12_push(2, 5, 8)                                         # across the counter to the clerk
      log("RESULT status: clerk selfA=#{c12_selfsw('Mart Clerk').inspect} #{c12_state}")
      # --- 321: the dawn news
      c12_travel([320, 321], "to the Center")
      f = c12_run(3000) { c12_selfsw("Dawn news") && c12_idle? }
      log("RESULT dawn news: selfA=#{c12_selfsw('Dawn news').inspect} frames=#{f}")
      # --- Interlude III (8 -> 9): the rest bench at V133 8 -> 983 Voss's office, as Kestrel (story_interlude3.py):
      #     Voss across the desk (the folder, the contract, he goes out), then the contract: "Sign the contract."
      party0 = $player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(",")
      Ch12Cap.choices = [0]
      c12_shots(true)
      ok, f = c12_walk(3, 11, :use)
      c12_run(3000) { $game_map.map_id == 983 && c12_idle? }
      if $game_map.map_id != 983
        log("RESULT GAP: Interlude III (8 -> 9): the rest bench at V133 8 started nothing (#{c12_state}). " \
            "Not set by hand: the walk stops here, no ch12_end.")
        log("RESULT end: #{c12_state} secs=#{(System.uptime - t0).round(1)}")
        self.auto = false; stop; log("done")
        return
      end
      log("RESULT bench -> 983: V119=#{$game_variables[119]} charset=#{$game_player.character_name} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c12_state}")
      ok, f = c12_walk(10, 7, :use, 3000)
      c12_run(6000) { c12_idle? && pfm?(:il3_out) }
      log("RESULT 983 the folder: ok=#{ok} contract=#{pfm?(:il3_contract)} voss_out=#{pfm?(:il3_out)}")
      c12_fail("Voss did not go out") if !pfm?(:il3_out)
      ok, f = c12_walk(10, 7, :use, 3000)
      c12_run(20000) { c12_step >= 9 && $game_map.map_id == 321 && c12_idle? }
      c12_fail("Interlude III did not end on CH12_STEP 9 back at 321") if c12_step < 9 || $game_map.map_id != 321 || $game_variables[119] != 0
      log("RESULT party back: #{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} (before: #{party0}) charset=#{$game_player.character_name}")
      log("RESULT Interlude III: #{c12_state} V119=#{$game_variables[119]}")
      c12_causeway(t0)
    end

    # --- 740 Conductors' Causeway: "Half a Second" at the first puddle (9 -> 10, V102 13); Chapter 12 ends there
    def c12_causeway(t0)
      c12_shots(false)
      c12_travel([320, 324, 740], "out to the causeway") if $game_map.map_id != 740
      c12_shots(true)
      ok, f = c12_go([[37, 23]], :touch, 20000, exact: true)    # north for the stairs; the scene stops you at the puddle
      c12_wait_step(10, 9000, "740 Half a Second")
      log("RESULT the causeway: V102=#{$game_variables[102]} quest=#{($PokemonGlobal.pf_quests[:eighteen_roads][:text] rescue nil).inspect} " \
          "card=#{(Prismfall::ChapterCards.shown rescue '?')}")
      c12_fail("V102 did not move on to 13") if $game_variables[102] != 13
      c12_shots(false)
      c12_chain_save("ch12_end") if ENV["CH12_FROM"].to_s == ""
      log("RESULT end: #{c12_state} secs=#{(System.uptime - t0).round(1)}")
      self.auto = false
      stop
      log("done")
    end
  end
  # every change of CH12_STEP as it happens (which map, which event)
  module Graphics
    @c12_step = nil
    @c12_tick = 0
    class << self
      alias c12_update update unless method_defined?(:c12_update)
      def update
        c12_update
        @c12_tick += 1
        Ch12Cap.visited << $game_map.map_id if $game_map && Ch12Cap.visited.last != $game_map.map_id
        if $game_variables && DemoRun.started && $game_variables[133] != @c12_step
          DemoRun.log("RESULT step #{@c12_step.inspect} -> #{$game_variables[133]} on map #{$game_map&.map_id} shot=#{DemoRun.instance_variable_get(:@shots)} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c12_step.nil?
          @c12_step = $game_variables[133]
        end
        return if @c12_tick % 900 != 0 || !DemoRun.started
        it = $game_system.map_interpreter
        DemoRun.log("tick #{@c12_tick} map=#{$game_map&.map_id} pos=#{$game_player&.x},#{$game_player&.y} run=#{it.running?} " \
                    "ev=#{it.instance_variable_get(:@event_id)} idx=#{it.instance_variable_get(:@index)} msg=#{$game_temp.message_window_showing} " \
                    "battle=#{$game_temp.in_battle} forcing=#{$game_player.move_route_forcing}") rescue nil
      end
    end
  end
  # USE: once when a walk asks for it, else only to page messages and battles (never a stray push in the gym)
  module Input
    class << self
      alias c12_trigger? trigger? unless method_defined?(:c12_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto
          if $game_player && $game_player.instance_variable_get(:@c12_use)
            $game_player.instance_variable_set(:@c12_use, false)
            @c12_used = DemoRun.frame
            return true
          end
          return false if DemoRun.frame % 30 != 0 || @c12_used == DemoRun.frame
          return false if !$game_temp.message_window_showing && !$game_temp.in_battle
          @c12_used = DemoRun.frame
          return true
        end
        return c12_trigger?(button)
      end
    end
  end
  alias c12_pbShowCommands pbShowCommands unless defined?(c12_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      pick = commands.index("Sign the contract.") || Ch12Cap.choices.shift || 0
      pick = commands.length - 1 if pick >= commands.length
      DemoRun.log("choice #{pick}: #{commands[pick]}")
      20.times { Graphics.update }
      return pick
    end
    return c12_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c12_pbCommandPhase pbCommandPhase unless method_defined?(:c12_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}/#{t.version rescue '?'}" }
        names = [(@battlers[1].pokemon.species rescue :wild)] if names.empty?
        f = (field_effect rescue nil)
        DemoRun.log("battle vs #{names.join(' + ')} field=#{f.inspect} double=#{@sideSizes.inspect}")
        Ch12Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c12_pbCommandPhase
    end
  end
end
