#===============================================================================
# Ch13 "Behind the Glass" in the real engine, dev tool (mapgen/layouts/story_ch13.py on Gemini's Lucent maps 340-355).
# ONE continuous walk from Chapter 12's end (/home/claude/prismfall_chain/ch12_end.rxdata, the real save ch12/010's walk
# writes on 740): the road by its real exits (c13_travel, no teleport) 740 -> 741 -> 750 (751 the Circular) -> 602 ->
# 603 -> 756 "The Scar" (0 -> 1) -> 752 -> 742 "Behind, Welcome" (1 -> 2) -> 743 "Don't Look Back" (2 -> 3, S134;
# "Keep walking.") -> 755 -> 340. Re-tests from a hand-built start (never the verifying run): CH13_FROM=road (740, the
# road only) | lucent (V134 3 at 340). The Mindscape (955 / 956), the tribunal (953) and the Fault (953 -> 954) play in
# their own rooms (story_places.py); the walk ends at dawn on 340 and writes ch13_end.rxdata.
# Everything else is played on the built maps: 344 "Thinking Loudly" (-> 4) -> 340's gym door -> Gym 12 WALKED with
# the reflection (350, 351, 352: the key presses of mapgen/puzzles/reflection.py's door-to-door routes, bumps and swaps
# done by the engine) -> 354 Ilsa (auto-won; Candour Badge, TM29, -> 5) -> 344 the Mindscape (-> 6, S135) -> "Veil"
# (-> 7) -> the jailer (Wick's letter) -> Kaito (:ch13_kaito) -> 341 the bench, morning -> 349 the tribunal (V113 2,
# Marrowgate, :ch13_rowan_testimony, Kroll auto-won) -> 343 Voss on the screens (-> 8, S136) -> 343's doors, the
# evening session -> 349 the Fault -> 355 :ch13_fault (-> 9, S137, V113) -> 340 dawn: END OF ACT III, then V101 4,
# V102 14 and Chapter 14's card.
# Test starts only (the chain save carries the real ones): inputs set before the walk: :ch9_teo_sable = :chase_sable (so
# IRONREACH_EVIDENCE holds; CH13_EVIDENCE=0 for the casing path) and WICK'S LETTER carried (CH13_LETTER=0 to skip).
# Story choices: CH13_CHOICES (0-based: Thinking Loudly, the Mindscape, Veil, Kaito, the testimony, the Fault),
# default 2,0,0,0,1,0 (eels, show, "It's picked you.", encourage, mercy, Rowan). Yes/No prompts answer Yes.
# Frames only with CH13_SHOTS=1 (every CH13_EVERY >= 30th frame, the story scenes only; delete frames/ch13_* and
# captures_keep/ch13_* after). RESULT lines in demo.log; a stage that fails stops the run (FAIL).
#   cp maps_out/Data/Map3{40..55}.rxdata maps_out/Data/system_prismfall.txt /home/claude/run_intro/game/Data/
#   bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch13/010_Ch13StoryCapture.rb --plan ch13story
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch13story")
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
          next if @c13_bad && @c13_bad[[c[0], c[1], d]]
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

    def c13_go(targets, how = :use, limit = 6000, exact: false)
      map0 = $game_map.map_id
      @c13_bad = {}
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
            @c13_bad[[x0, y0, d]] = true                 # (a bridge entered from its side, a ledge: plan round it)
            moved_all = false
            break
          end
        end
        if !moved_all
          replans += 1
          return [false, f] if replans > 60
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

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("ch13 story capture boot ok; choices #{Ch13Cap.choices.inspect}")
      c13_hook_cards
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c13_names
      from = ENV["CH13_FROM"].to_s
      if from == ""
        c13_fail("no save ch12_end in #{Ch13Cap::CHAIN_DIR} (the Ch12 walk writes it)") if !c13_chain_load("ch12_end")
      else                                    # a hand-built start, for re-testing part of the chapter (never the verifying run)
        pbChangePlayer(1)
        $player.name = "Wren"
        Prismfall.record_starter(:CHARMANDER) rescue nil
        $player.party = [DemoRun.mon(:SWAMPERT, 60, [:SURF, :EARTHQUAKE, :ICEBEAM, :PROTECT]),
                         DemoRun.mon(:GARDEVOIR, 60, [:PSYCHIC, :MOONBLAST, :THUNDERBOLT, :PROTECT])]
        11.times { |i| $player.badges[i] = true }
        $game_variables[101] = 3; $game_variables[102] = 13; $game_variables[133] = 10
        if from == "road"
          $game_map.setup(740); $game_player.moveto(36, 30); $game_player.turn_up
        else
          $game_variables[134] = 3; $game_switches[134] = true
          $game_map.setup(340); $game_player.moveto(22, 13); $game_player.turn_up
        end
        $scene.disposeSpritesets rescue nil
        $scene.createSpritesets
        $game_map.need_refresh = true
        log("RESULT TEST START (CH13_FROM=#{from}), set by hand, not the verifying run: #{c13_state}")
      end
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      self.every = [(ENV["CH13_EVERY"] || 40).to_i, 30].max
      self.auto = true
      t0 = System.uptime
      if from != "lucent"
        # --- the Glass Road: 740 -> the Wired Wood -> Verdigris (the Circular at its Center) -> Candle Down -> the Highwold
        c13_travel([741, 750], "north on the Glass Road")
        c13_travel([751], "into Verdigris's Center")
        b = c13_ev("Verdigris Circular Board")
        ok, f = c13_go([[b.x, b.y]], :use, 3000) if b
        log("RESULT 751 the Circular: read=#{ok.inspect} #{c13_state}")
        c13_travel([750, 602, 603, 756], "the Crown Road")
        # --- 756 Kingsmead: "The Scar" (0 -> 1), on the way west
        c13_shots(true)
        Ch13Cap.travel = true
        ok, f = c13_go([[1, 43]], :touch, 20000, exact: true)
        Ch13Cap.travel = false
        c13_run(9000) { $game_variables[134] >= 1 && c13_idle? }
        c13_shots(false)
        log("RESULT 756 the Scar: #{c13_state}")
        c13_fail("the Scar did not reach 1") if $game_variables[134] < 1
        # --- 752 the Looking-Glass Wood -> 742 Mirror Mere: "Behind, Welcome" (1 -> 2) at the arch north
        c13_travel([752, 742], "through the Looking-Glass Wood")
        c13_shots(true)
        ws = c13_warps_to(743)
        Ch13Cap.travel = true
        ok, f = c13_go(ws.map { |e| [e.x, e.y] }, :touch, 20000)
        Ch13Cap.travel = false
        c13_run(9000) { $game_variables[134] >= 2 && c13_idle? }
        c13_shots(false)
        log("RESULT 742 Behind, Welcome: #{c13_state}")
        c13_fail("Dask's scene did not reach 2") if $game_variables[134] < 2
        # --- 743 the Threshold: "Don't Look Back" two-thirds across (2 -> 3, S134); "Keep walking."
        c13_travel([743], "out onto the water")
        c13_shots(true)
        Ch13Cap.travel = true
        ok, f = c13_go([[38, 18]], :touch, 20000, exact: true)
        Ch13Cap.travel = false
        c13_run(9000) { $game_variables[134] >= 3 && c13_idle? }
        c13_shots(false)
        log("RESULT 743 Don't Look Back: #{c13_state} S134=#{$game_switches[134]}")
        c13_fail("the Threshold did not reach 3 / S134") if $game_variables[134] < 3 || !$game_switches[134]
        # --- 755 Widdershins Walk -> 340 Lucent, the Athenaeum Quarter
        c13_travel([755, 340], "Widdershins Walk")
        log("RESULT the road to Lucent: #{c13_state} secs=#{(System.uptime - t0).round(1)} battles=#{Ch13Cap.battles.length}")
        if from == "road"                    # CH13_FROM=road re-tests the road only
          self.auto = false; stop; log("done"); return
        end
      end
      # earlier chapters' state (its bond message needs the map scene up)
      if from != ""                              # a test start only: the chain save carries the real ones
        pf_choose(:ch9_teo_sable, :chase_sable) if ENV["CH13_EVIDENCE"] != "0"
        (PrismfallMaps.flags[:story_items] ||= []) << :WICKS_LETTER if ENV["CH13_LETTER"] != "0"
      end
      log("RESULT inputs: :ch9_teo_sable=#{(pf_choice(:ch9_teo_sable) rescue '?').inspect} " \
          "IRONREACH_EVIDENCE=#{(pf_flag(:IRONREACH_EVIDENCE) rescue '?')} WICKS_LETTER=#{pfm_has?(:WICKS_LETTER)}")
      # --- 344 "Thinking Loudly"
      ok, f = c13_walk(22, 11, :touch)
      c13_run(300) { c13_idle? && $game_map.map_id == 344 }
      c13_fail("no Reading Hall") if $game_map.map_id != 344
      c13_shots(true)
      ok, f = c13_walk(20, 8, :use)
      c13_run(3000) { c13_idle? && $game_variables[134] >= 4 }
      c13_shots(false)
      log("RESULT thinking loudly: ok=#{ok} #{c13_state} frames=#{f}")
      c13_fail("Thinking Loudly did not reach 4") if $game_variables[134] < 4
      # --- the gym door on 340, then Gym 12 walked
      c13_travel([340], "out of the Reading Hall")
      ok, f = c13_walk(35, 16, :touch)
      c13_run(400) { c13_idle? && $game_map.map_id == 350 }
      c13_fail("the gym door did not open at CH13_STEP 4") if $game_map.map_id != 350
      c13_keys("UULLUUUUULUUUURRR", "350 Reading Room")
      c13_fail("350 not cleared") if $game_map.map_id != 351 || !$game_switches[362]
      c13_keys("UUUUUULLLLLLLLLLLUUUURRRRURRUUULLLLLLDRRURUULUUURUURRRRR", "351 Mirror Hall")
      c13_fail("351 not cleared") if $game_map.map_id != 352 || !$game_switches[360]
      c13_keys("UUUUUULLLLLLLLLLLUUUUURDLDLLLUUULLLULLRUUURUURRRRR", "352 Swap Atrium")
      c13_fail("352 not cleared") if $game_map.map_id != 354 || !$game_switches[361]
      c13_shots(true)
      n0 = Ch13Cap.battles.length
      ok, f = c13_walk(10, 5, :use)
      c13_run(2000) { c13_idle? && $game_variables[134] >= 5 }
      c13_shots(false)
      log("RESULT gym 12: badge12=#{$player.badges[11].inspect} TM29=#{$bag.quantity(:TM29)} battles=#{Ch13Cap.battles.inspect} " \
          "#{c13_state} frames=#{f}")
      c13_fail("Gym 12 did not end on CH13_STEP 5 with the badge") if $game_variables[134] < 5 || !$player.badges[11]
      # --- 344: the Mindscape, then "Veil"
      c13_travel([350, 340, 344], "back to the Reading Hall")
      c13_shots(true)
      ok, f = c13_walk(20, 8, :use)
      f2 = c13_run(12000) { c13_idle? && $game_variables[134] >= 7 }
      log("RESULT mindscape + veil: ok=#{ok} #{c13_state} #{c13_keys_state} frames=#{f + f2}")
      c13_fail("the Mindscape / Veil did not reach 7") if $game_variables[134] < 7 || !$game_switches[135]
      c13_shots(false)
      # --- the evening: the jailer (Wick's letter), Kaito
      ok, f = c13_walk(8, 9, :use)
      c13_run(600) { c13_idle? }
      log("RESULT jailer: delivered=#{pfm?(:wicks_letter_delivered)} letter=#{pfm_has?(:WICKS_LETTER)}")
      c13_shots(true)
      ok, f = c13_walk(35, 18, :use)
      c13_run(1500) { c13_idle? && !(pf_choice(:ch13_kaito) rescue nil).nil? }
      c13_shots(false)
      log("RESULT kaito: ok=#{ok} #{c13_keys_state}")
      c13_fail("Kaito's choice was not made") if (pf_choice(:ch13_kaito) rescue nil).nil?
      # --- 341: the bench, morning -> 349 the tribunal -> 343 the hour after
      c13_travel([340, 341], "to the Center")
      ok, f = c13_walk(3, 11, :use)
      c13_shots(true)
      f2 = c13_run(16000) { c13_idle? && $game_variables[134] >= 8 }
      log("RESULT tribunal: ok=#{ok} #{c13_state} #{c13_keys_state} battles=#{Ch13Cap.battles[n0..-1].inspect} frames=#{f + f2}")
      c13_fail("the tribunal did not reach 8 (S136)") if $game_variables[134] < 8 || !$game_switches[136]
      c13_shots(false)
      # --- 343's doors: the evening session -> 349 the Fault -> 355 -> 340 dawn
      c13_shots(true)
      ok, f = c13_walk(21, 9, :use)
      f2 = c13_run(16000) { c13_idle? && $game_variables[134] >= 10 && $game_map.map_id == 340 }
      log("RESULT fault + dawn: ok=#{ok} #{c13_state} #{c13_keys_state} cards=#{Ch13Cap.cards.inspect} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads] rescue nil).inspect} items=#{(PrismfallMaps.flags[:story_items] rescue nil).inspect} " \
          "frames=#{f + f2} secs=#{(System.uptime - t0).round(1)}")
      c13_fail("Act III did not close (V134 #{$game_variables[134]}, V101 #{$game_variables[101]}, V102 #{$game_variables[102]})") \
        if $game_variables[134] < 10 || $game_variables[101] != 4 || $game_variables[102] != 14
      c13_run(90, 90) { true }
      c13_chain_save("ch13_end") if from == ""
      self.auto = false
      stop
      log("done")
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
        if $game_variables && DemoRun.started && $game_variables[134] != @c13_step
          DemoRun.log("RESULT step #{@c13_step.inspect} -> #{$game_variables[134]} on map #{$game_map&.map_id} " \
                      "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !@c13_step.nil?
          @c13_step = $game_variables[134]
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
