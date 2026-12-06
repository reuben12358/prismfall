#===============================================================================
# Interlude III "Dead Letters" in the real engine (mapgen/layouts/story_interlude3.py on 983 Voss's Office, the
# rooms of story_places.py). Plan "il3". Test start set by hand (321, CH12_STEP 8); every step after it through the
# events: the bench, the swap, the office, the drawer (GO_FINE_PRINT intercepted and logged), the signing, the lift,
# back on the bench at CH12_STEP 9 with the party restored. Helpers copied from ch13/010_Ch13StoryCapture.rb.
#   cp maps_out/Data/Map321.rxdata maps_out/Data/Map983.rxdata maps_out/Data/system_prismfall.txt "$RUN/game/Data/"
#   bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/places/010_Il3Capture.rb --plan il3
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("il3")
  module Ch13Cap
    @choices = (ENV["CH13_CHOICES"] || "2,0,0,0,1,0").split(",").map(&:to_i)
    @battles = []
    @cards = []
    @visited = []
    @travel = false
    CHAIN_DIR = "/home/claude/prismfall_chain"
    class << self; attr_accessor :choices, :battles, :cards, :visited, :travel; end
  end
  class << DemoRun
    def c13_run(limit, min = 30)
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

    def c13_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting) || $game_player.instance_variable_get(:@bumping)
    end

    def c13_idle?; return !c13_busy?; end

    def c13_fail(msg)
      log("FAIL #{msg} | #{c13_state}")
      self.auto = false
      stop
      log("done")
      exit
    end

    def c13_goto(map, x, y, dir)
      $game_temp.player_new_map_id = map; $game_temp.player_new_x = x; $game_temp.player_new_y = y
      $game_temp.player_new_direction = dir; $game_temp.player_transferring = true
      c13_run(400, 5) { $game_map.map_id == map && !$game_temp.player_transferring }
    end

    DIRS13 = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }
    KEYS13 = { "U" => 8, "D" => 2, "L" => 4, "R" => 6 }

    # the first step toward a tile next to (tx, ty), round every event that isn't walkable (0 = there, nil = no way)
    def c13_route(tx, ty)
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.x == tx && e.y == ty
        next if e.through || (e.character_name.to_s == "" && e.tile_id.to_i == 0)
        blocked[[e.x, e.y]] = true
      end
      start = [$game_player.x, $game_player.y]
      near = ->(c) { (c[0] - tx).abs + (c[1] - ty).abs == 1 }
      return 0 if near.call(start)
      first = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        DIRS13.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if first.key?(n) || blocked[n] || !$game_player.passable?(c[0], c[1], d)
          first[n] = first[c] || d
          return first[n] if near.call(n)
          q << n
        end
      end
      return nil
    end

    # walk next to (tx, ty) and use it (:use) or walk into it (:touch) -> [ok, frames]
    def c13_walk(tx, ty, how = :use, limit = 6000)
      map0 = $game_map.map_id
      target = $game_map.events.values.find { |e| e.x == tx && e.y == ty }
      f = 0; stuck = 0; acting = false; seen = false; waited = 0
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return [false, f] if f > limit
        busy = c13_busy?
        if busy && acting
          run_id = $game_system.map_interpreter.instance_variable_get(:@event_id)
          seen = true if $game_map.map_id != map0 || !target || run_id == target.id
        end
        next if busy
        if acting
          if !seen && $game_map.map_id == map0
            waited += 1
            acting = false if waited > 90
            next
          end
          return [true, f]
        end
        d = c13_route(tx, ty)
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
          acting = true; waited = 0
          (how == :touch) ? $game_player.move_generic(dir) : $game_player.turn_generic(dir)
          next
        end
        $game_player.move_generic(d)
      end
    end

    # the mirror rooms: one press per letter (a step or a bump, as the engine decides), then wait until all is still
    def c13_keys(keys, label)
      map0 = $game_map.map_id
      keys.each_char.with_index do |k, i|
        c13_run(3000, 1) { c13_idle? }
        break if $game_map.map_id != map0
        $game_player.move_generic(KEYS13[k])
        c13_run(120, 2) { c13_idle? }
      end
      c13_run(600, 10) { c13_idle? }
      refl = $game_map.events.values.find { |e| e.name == "Reflection" }
      log("RESULT g12 #{label}: map #{map0} -> #{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} " \
          "reflection=#{refl ? "#{refl.x},#{refl.y}" : '-'} S360-363=#{(360..363).map { |s| $game_switches[s] ? 1 : 0 }.join} " \
          "V360=#{$game_variables[360]} battles=#{Ch13Cap.battles.length}")
    end

    C13_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }
    # ---- the real exits, map by map (no teleport): ported from ch10/010's walker
    def c13_solid
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.through && e.trigger != 1 && e.trigger != 2
        blocked[[e.x, e.y]] = true if e.character_name.to_s != "" || e.trigger == 1 || e.trigger == 2
      end
      return blocked
    end

    def c13_can_step?(x, y, d)
      return $game_player.can_move_from_coordinate?(x, y, d) if $game_player.respond_to?(:can_move_from_coordinate?)
      return $game_player.passable?(x, y, d)
    end

    # steps to a tile next to one of `targets` (or onto it with exact: true) and the last facing; nil = no way
    def c13_plan(targets, exact = false)
      blocked = c13_solid
      goal = {}
      targets.each do |tx, ty|
        if exact
          goal[[tx, ty]] = nil
        else
          C13_DIRS.each { |d, (dx, dy)| goal[[tx - dx, ty - dy]] ||= d }
        end
        blocked.delete([tx, ty])
      end
      start = [$game_player.x, $game_player.y]
      return [[], goal[start]] if goal.key?(start)
      prev = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C13_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if prev.key?(n) || !$game_map.valid?(n[0], n[1]) || blocked[n]
          next if !c13_can_step?(c[0], c[1], d)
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

    def c13_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      f = 0; replans = 0
      loop do
        f += c13_run(600, 1) { c13_idle? }
        return [false, f] if f > limit
        return [true, f] if $game_map.map_id != map0
        plan = c13_plan(targets, exact)
        if plan.nil?
          replans += 1
          return [false, f] if replans > 20
          f += c13_run(30, 30) { true }
          next
        end
        dirs, face = plan
        moved_all = true
        dirs.each do |d|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += c13_run(600, 1) { c13_idle? }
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
        if how == :touch then $game_player.move_generic(face) else $game_player.turn_generic(face); c13_run(6, 6) { true }; $game_player.instance_variable_set(:@c13_use, true) end
        f += c13_run(60, 8) { c13_busy? }
        f += c13_run(limit, 1) { c13_idle? }
        return [true, f]
      end
    end

    def c13_warps_to(target)
      $game_map.events.values.select do |e|
        list = e.list rescue nil
        next false if !list
        list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == target) ||
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{target}\b/)
        end
      end
    end

    def c13_travel(maps, label = nil)
      maps.each do |m|
        next if $game_map.map_id == m
        from = $game_map.map_id
        ws = c13_warps_to(m)
        c13_fail("#{label || 'travel'}: no exit from #{from} to #{m}") if ws.empty?
        Ch13Cap.travel = true
        Ch13Cap.visited = []
        ok, f = c13_go(ws.map { |e| [e.x, e.y] }, :touch, 40000)
        Ch13Cap.travel = false
        c13_run(900, 5) { Ch13Cap.visited.include?(m) && !$game_temp.player_transferring }
        log("RESULT walk #{from} -> #{m}: ok=#{ok} #{c13_state} via=#{Ch13Cap.visited.inspect} battles=#{Ch13Cap.battles.length} frames=#{f}")
        c13_fail("#{label || 'travel'}: stuck on #{from}, not on #{m}") if !Ch13Cap.visited.include?(m)
        break if $game_map.map_id != m
        c13_run(20000, 20) { c13_idle? }
      end
    end

    def c13_chain_save(name)
      Dir.mkdir(Ch13Cap::CHAIN_DIR) if !Dir.exist?(Ch13Cap::CHAIN_DIR)
      Game.save("#{Ch13Cap::CHAIN_DIR}/#{name}.rxdata", safe: true)
      log("RESULT chain saved #{Ch13Cap::CHAIN_DIR}/#{name}.rxdata: #{c13_state}")
    end

    def c13_chain_load(name)
      path = "#{Ch13Cap::CHAIN_DIR}/#{name}.rxdata"
      return false if !File.exist?(path)
      SaveData.mark_values_as_unloaded
      Game.load(SaveData.read_from_file(path))
      c13_names
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      log("RESULT start: loaded #{path}: V133=#{$game_variables[133]} badges=#{$player.badge_count} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{c13_state}")
      return true
    end


    def c13_ev(name); return $game_map.events.values.find { |e| e.name == name }; end

    def c13_names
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

    def c13_shots(on, name = "ch13_story")
      return if ENV["CH13_SHOTS"] != "1"
      if on
        record(name)
        @shots = @c13_kept if @c13_kept
      else
        @c13_kept = @shots
        stop
      end
    end

    def c13_state
      "V134=#{$game_variables[134]} V113=#{$game_variables[113]} V101=#{$game_variables[101]} V102=#{$game_variables[102]} " \
        "S134-137=#{(134..137).map { |s| $game_switches[s] ? 1 : 0 }.join} court=#{pfm_get(:ch13_court).inspect} " \
        "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} shot=#{@shots.inspect}"
    end

    def c13_keys_state
      %i[ch13_remember ch13_kaito ch13_rowan_testimony ch13_fault].map { |k| "#{k}=#{(pf_choice(k) rescue '?').inspect}" }.join(" ") +
        " bonds ILSA=#{(pf_bond(:ILSA) rescue '?')} JUNO=#{(pf_bond(:JUNO) rescue '?')} ROWAN=#{(pf_bond(:ROWAN) rescue '?')} " \
        "flags IRONREACH_EVIDENCE=#{(pf_flag(:IRONREACH_EVIDENCE) rescue '?')} KAITO_TESTIFIED=#{(pf_flag(:KAITO_TESTIFIED) rescue '?')} " \
        "ROWAN_ALIVE=#{(pf_flag(:ROWAN_ALIVE) rescue '?')}"
    end

    # the act's closing card and the next chapter's card, with the story variables at the moment each plays (hooked at
    # run time: the map helpers' plugin may load after this one)
    def c13_hook_cards
      return if Object.private_method_defined?(:c13_pfm_card) || Object.method_defined?(:c13_pfm_card)
      Object.class_eval do
        if method_defined?(:pfm_card) || private_method_defined?(:pfm_card)
          alias_method :c13_pfm_card, :pfm_card
          define_method(:pfm_card) do |scene, *lines|
            Ch13Cap.cards << "#{scene}@V101=#{$game_variables[101]},V102=#{$game_variables[102]}"
            DemoRun.log("RESULT card #{scene}: V134=#{$game_variables[134]} V101=#{$game_variables[101]} V102=#{$game_variables[102]}")
            c13_pfm_card(scene, *lines)
          end
        end
        if method_defined?(:pf_chapter_card) || private_method_defined?(:pf_chapter_card)
          alias_method :c13_pf_chapter_card, :pf_chapter_card
          define_method(:pf_chapter_card) do |id = nil, force: false, **opts|
            Ch13Cap.cards << "chapter #{id.inspect}@V102=#{$game_variables[102]}"
            DemoRun.log("RESULT chapter card #{id.inspect}: V101=#{$game_variables[101]} V102=#{$game_variables[102]}")
            c13_pf_chapter_card(id, force: force, **opts)
          end
        end
      end
    rescue StandardError => e
      log("card hooks: #{e.class} #{e.message}")
    end

    # Interlude III "Dead Letters" (story_interlude3.py on 983): a hand-built test start at the Skyreach Center with
    # CH12_STEP 8 (K5 done, :ch12_letter :send), then nothing set by hand: the bench, the swap, the office, the drawer
    # branch (its game over is intercepted and logged so the same run can go back to the choice), the signing, the end.
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      Ch13Cap.choices = (ENV["IL3_CHOICES"] || "1,0,0").split(",").map(&:to_i)
      log("il3 capture boot ok; choices #{Ch13Cap.choices.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c13_names
      return p3_mind if ENV["IL3_MODE"] == "mind"
      pbChangePlayer(1)
      $player.name = "Wren"
      Prismfall.record_starter(:CHARMANDER) rescue nil
      $player.party = [DemoRun.mon(:SWAMPERT, 58, [:SURF, :EARTHQUAKE, :ICEBEAM, :PROTECT]),
                       DemoRun.mon(:GARDEVOIR, 58, [:PSYCHIC, :MOONBLAST, :THUNDERBOLT, :PROTECT])]
      11.times { |i| $player.badges[i] = true }
      $game_variables[101] = 3; $game_variables[102] = 12; $game_variables[133] = 8; $game_variables[114] = 2
      [131, 132, 133].each { |s| $game_switches[s] = true }
      $game_map.setup(321)
      spot = [[3, 10], [4, 10], [5, 10], [3, 9], [6, 9], [7, 8]].find { |x, y| $game_map.passable?(x, y, 0) } || [7, 8]
      $game_player.moveto(*spot); $game_player.turn_down
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      $PokemonSystem.textspeed = 2
      self.auto = true                                           # 321's dawn news (V133 >= 7) plays on arrival
      c13_run(4000, 60) { c13_idle? }
      pf_choose(:ch12_letter, :send) rescue log("pf_choose failed")
      c13_run(600, 30) { c13_idle? }
      log("RESULT TEST START (Interlude III), set by hand, not the verifying run: #{p3_state}")
      Prismfall.singleton_class.send(:alias_method, :p3_game_over, :game_over) rescue nil
      Prismfall.define_singleton_method(:game_over) do |id, *a|
        DemoRun.log("RESULT game over called: #{id.inspect} (intercepted in the harness; the real game shows the screen and reloads the bench's checkpoint) #{DemoRun.p3_state}")
        true
      end
      self.every = [(ENV["IL3_EVERY"] || 60).to_i, 30].max
      record("ch12_il3") if ENV["IL3_SHOTS"] == "1"          # frames only when asked for (delete them after)
      t0 = System.uptime
      party0 = $player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(",")
      # --- 321: the rest bench at CH12_STEP 8
      Ch13Cap.travel = true                                    # no idle presses: every use below is one press
      ok, f = c13_go([[3, 11]], :use, 6000)
      c13_run(3000) { $game_map.map_id == 983 && c13_idle? }
      log("RESULT bench -> office: ok=#{ok} V119=#{$game_variables[119]} charset=#{$game_player.character_name} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} #{p3_state}")
      c13_fail("the bench did not start Interlude III") if $game_map.map_id != 983 || $game_variables[119] != 3
      # --- the office, walkable: the photograph, the model, the pin, the drawer (Voss still in the room)
      [[9, 2, "photograph"], [16, 8, "arena model"], [9, 7, "pin"], [8, 7, "drawer (Voss in)"]].each do |x, y, what|
        ok, f = c13_go([[x, y]], :use, 3000)
        c13_run(600) { c13_idle? }
        log("RESULT examined #{what}: ok=#{ok} pos=#{$game_player.x},#{$game_player.y}")
      end
      # --- Voss, across the desk: the folder, the contract, he goes out
      ok, f = c13_go([[10, 7]], :use, 6000)
      c13_run(6000) { c13_idle? && pfm?(:il3_out) }
      log("RESULT the folder: ok=#{ok} contract=#{pfm?(:il3_contract)} voss_out=#{pfm?(:il3_out)} #{p3_state}")
      c13_fail("Voss did not go out") if !pfm?(:il3_out)
      # --- the contract: the drawer first (Open it -> GO_FINE_PRINT, intercepted), then Sign
      ok, f = c13_go([[10, 7]], :use, 20000)
      f2 = c13_run(20000) { $game_variables[133] >= 9 && $game_map.map_id == 321 && c13_idle? }
      log("RESULT signed, back: ok=#{ok} V119=#{$game_variables[119]} charset=#{$game_player.character_name} " \
          "party=#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')} (before: #{party0}) " \
          "letter=#{(pf_choice(:ch12_letter) rescue '?').inspect} #{p3_state} frames=#{f + f2} secs=#{(System.uptime - t0).round(1)}")
      c13_fail("Interlude III did not end on CH12_STEP 9 back at 321") if $game_variables[133] < 9 || $game_map.map_id != 321 || $game_variables[119] != 0
      ok, f = c13_go([[3, 11]], :use, 3000)                    # the bench again at 9: Gemini's rest, nothing more
      c13_run(600) { c13_idle? }
      log("RESULT the bench at 9: ok=#{ok} #{p3_state}")
      self.auto = false
      stop
      log("done")
    end

    # IL3_MODE=mind: the Mindscape alone (story_ch13.py on 955 / 956), from a hand-built start at Ilsa's desk with
    # CH13_STEP 5 (never the verifying run; the Ch13 plan walks it in the chapter). IL3_CHOICES=0 show, 1 scared, 2 not yet.
    def p3_mind
      Ch13Cap.choices = (ENV["IL3_CHOICES"] || "0,0").split(",").map(&:to_i)
      pbChangePlayer(1)
      $player.name = "Wren"
      $player.party = [DemoRun.mon(:SWAMPERT, 60, [:SURF, :EARTHQUAKE, :ICEBEAM, :PROTECT])]
      12.times { |i| $player.badges[i] = true }
      $game_variables[101] = 3; $game_variables[102] = 13; $game_variables[133] = 10; $game_variables[134] = 5
      $game_switches[134] = true
      $game_map.setup(344); $game_player.moveto(20, 11); $game_player.turn_up
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      $PokemonSystem.textspeed = 2
      self.auto = true
      Ch13Cap.travel = true
      c13_run(600, 30) { c13_idle? }
      log("RESULT TEST START (the Mindscape), set by hand, not the verifying run: V134=#{$game_variables[134]} map=#{$game_map.map_id}")
      self.every = [(ENV["IL3_EVERY"] || 30).to_i, 15].max
      record("ch13_mind") if ENV["IL3_SHOTS"] == "1"
      seen = []
      ok, f = c13_go([[20, 8]], :use, 200)
      f2 = c13_run(12000) { seen << $game_map.map_id if seen.last != $game_map.map_id; c13_idle? && $game_variables[134] >= 7 }
      log("RESULT the Mindscape: maps=#{seen.inspect} V134=#{$game_variables[134]} S135=#{$game_switches[135]} " \
          "remember=#{(pf_choice(:ch13_remember) rescue '?').inspect} mind=#{pfm_get(:ch13_mind).inspect} map=#{$game_map.map_id} " \
          "pos=#{$game_player.x},#{$game_player.y} frames=#{f + f2}")
      self.auto = false
      stop
      log("done")
    end

    def p3_state
      "V133=#{$game_variables[133]} V119=#{$game_variables[119]} map=#{$game_map&.map_id} pos=#{$game_player&.x},#{$game_player&.y} " \
        "flags=#{%i[il3_contract il3_out il3_signed].select { |k| pfm?(k) }.inspect}"
    end
  end
  # every change of CH13_STEP as it happens (which map, which event)
  module Graphics
    @c13_step = nil
    @c13_tick = 0
    class << self
      alias c13_update update unless method_defined?(:c13_update)
      def update
        c13_update
        @c13_tick += 1
        Ch13Cap.visited << $game_map.map_id if $game_map && Ch13Cap.visited.last != $game_map.map_id
        if $game_variables && DemoRun.started && $game_variables[133] != @c13_step
          DemoRun.log("RESULT step #{@c13_step.inspect} -> #{$game_variables[133]} (CH12_STEP) on map #{$game_map&.map_id} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c13_step.nil?
          @c13_step = $game_variables[133]
        end
        return if @c13_tick % 900 != 0 || !DemoRun.started
        it = $game_system.map_interpreter
        DemoRun.log("tick #{@c13_tick} map=#{$game_map&.map_id} pos=#{$game_player&.x},#{$game_player&.y} run=#{it.running?} " \
                    "ev=#{it.instance_variable_get(:@event_id)} idx=#{it.instance_variable_get(:@index)} msg=#{$game_temp.message_window_showing} " \
                    "battle=#{$game_temp.in_battle} forcing=#{$game_player.move_route_forcing}") rescue nil
      end
    end
  end
  module Input
    class << self
      alias c13_trigger? trigger? unless method_defined?(:c13_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto       # one press every 45 frames, used up by the first caller
          if $game_player && $game_player.instance_variable_get(:@c13_use)
            $game_player.instance_variable_set(:@c13_use, false)
            @c13_used = DemoRun.frame
            return true
          end
          return false if Ch13Cap.travel && !$game_temp.message_window_showing && !$game_temp.in_battle
          return false if DemoRun.frame % 45 != 0 || @c13_used == DemoRun.frame
          @c13_used = DemoRun.frame
          return true
        end
        return c13_trigger?(button)
      end
    end
  end
  alias c13_pbShowCommands pbShowCommands unless defined?(c13_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      if commands.length == 2 && commands[0] == _INTL("Yes")
        pick = 0
      elsif commands.include?("Keep walking.")                   # the Threshold: never look back
        pick = commands.index("Keep walking.")
      else
        pick = Ch13Cap.choices.shift || commands.length - 1
        pick = commands.length - 1 if pick >= commands.length
      end
      DemoRun.log("choice #{pick}: #{commands[pick]}")
      20.times { Graphics.update }
      return pick
    end
    return c13_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c13_pbCommandPhase pbCommandPhase unless method_defined?(:c13_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}" }
        DemoRun.log("battle vs #{names.join(' + ')} field=#{(@field.respond_to?(:field_effects) ? @field.field_effects : '?') rescue '?'}")
        Ch13Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c13_pbCommandPhase
    end
  end
end

