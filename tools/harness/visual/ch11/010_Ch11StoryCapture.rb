#===============================================================================
# Ch11 "The Thaw" in the real engine, dev tool (mapgen/layouts/story_ch11.py on Gemini's Rimeholt and Whalebone Keep,
# plugins/Prismfall Trials/122_Quests_Rimeholt.rb). Walks CH11_STEP (V132) on the BUILT maps:
#   [by hand: 704/705 Frostfang is not built: :war_warning = :warn_both, CH11_STEP 1; Juno follows (:hart_road)]
#   303 the Icewall Gate arrival (-> 2) -> north into 300: the drill and "Toes" (-> 3; Juno stops following)
#   -> 301 the Circular (Marisol, Rook, Valen's reply) -> 306 Eirik in the Mead Hall (touch, once)
#   -> Gym 10 WALKED: 310 / 311 / 312 on the proof's routes (mapgen/puzzles/lakehall.py concrete_route: slides over
#   the cracks, the pushes), 313 Anja (-> 4, the Sounding Badge, TM13)
#   -> 301 the guest bench: "Red and Climbing" -> 300 Tage's console -> 309 the ice goes (S128, V107 1) -> 300
#   "Securing the Lattice" and "It's Proof" (-> 5) -> 309 "The Lake Breathes" and the sprint -> 300 tower four,
#   Kyogre (-> 6) -> 314 dawn -> 307 the court (-> 7) -> 300 the Super Rod and Eleven Years at One Hole (Old
#   Torstein: offer, then the catch) -> 300 the third day (Juno at the column; -> 8, WAR_STATE 2).
# Battles are auto-won; CH11_CHOICES picks the prompts in order (the bench, It's Proof, the Lake Breathes, the three
# rescues, the court, Torstein), default 0,1,1,0,1,0,1,0.
# CH11_SHOTS=1 records the key beats every 90th frame into $RUN/frames/ch11_* (~140 MB, about 180 frames; the GIF is
# docs/cutscene_previews/ch11_key_events.gif); delete $RUN/frames/ch11_* and $RUN/captures_keep/ch11_* after.
# Under the slot's lock (slot A: RUN=/home/claude/run_intro DISPLAY_NUM=178; slot B: run_intro_b, 179):
#   cp maps_out/Data/Map30[0-9].rxdata maps_out/Data/Map31[0-8].rxdata maps_out/Data/system_prismfall.txt $RUN/game/Data/
#   RUN=... DISPLAY_NUM=... CH11_SHOTS=1 RUN_TIMEOUT=2400 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/ch11/010_Ch11StoryCapture.rb --plan rimeholt11
# Last run 2026-12-02 (slot B, about 8 minutes): every RESULT green, CH11_STEP 1 -> 8, Gym 10 walked with 0 falls.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("rimeholt11")
  module Ch11Cap
    @choices = (ENV["CH11_CHOICES"] || "0,1,1,0,1,0,1,0").split(",").map(&:to_i)
    @battles = []
    class << self; attr_accessor :choices, :battles; end
  end
  class << DemoRun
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

    def c11_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             ($PokemonGlobal && $PokemonGlobal.ice_sliding) ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting)
    end
    def c11_idle?; return !c11_busy?; end

    def c11_fail(msg)
      log("FAIL #{msg}")
      self.auto = false
      stop
      log("done")
      exit
    end

    def c11_goto(map, x, y, dir)
      $game_temp.player_new_map_id = map; $game_temp.player_new_x = x; $game_temp.player_new_y = y
      $game_temp.player_new_direction = dir; $game_temp.player_transferring = true
      c11_run(300, 5) { $game_map.map_id == map && !$game_temp.player_transferring }
    end

    C11_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    def c11_route(tx, ty)
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.through || (e.x == tx && e.y == ty)
        blocked[[e.x, e.y]] = true if e.character_name.to_s != "" || e.tile_id > 0 || e.trigger == 1
      end
      start = [$game_player.x, $game_player.y]
      near = ->(c) { (c[0] - tx).abs + (c[1] - ty).abs == 1 }
      return 0 if near.call(start)
      first = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C11_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if first.key?(n) || blocked[n] || !$game_player.passable?(c[0], c[1], d)
          first[n] = first[c] || d
          return first[n] if near.call(n)
          q << n
        end
      end
      return nil
    end

    # walk next to (tx, ty) and use it (:use) or step onto it (:touch); waits for whatever it starts to finish
    def c11_walk(tx, ty, how = :use, limit = 6000)
      map0 = $game_map.map_id
      f = 0; stuck = 0; acting = false; seen = false
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return [false, f] if f > limit
        busy = c11_busy?
        seen = true if busy && acting
        next if busy
        if acting
          next if !seen && $game_map.map_id == map0 && f < limit
          return [seen || $game_map.map_id != map0, f]       # false: nothing started
        end
        d = c11_route(tx, ty)
        if d.nil?
          stuck += 1
          return [false, f] if stuck > 90
          next
        end
        stuck = 0
        if d == 0
          dx, dy = tx - $game_player.x, ty - $game_player.y
          dir = (dx > 0) ? 6 : (dx < 0) ? 4 : (dy > 0) ? 2 : 8
          acting = true
          if how == :touch then $game_player.move_generic(dir) else $game_player.turn_generic(dir); $game_player.instance_variable_set(:@c11_use, true) end
          next
        end
        $game_player.move_generic(d)
      end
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

    # walk to (tx, ty) over floor only (never onto ice)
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

    def c11_ev(name); return $game_map.events.values.find { |e| e.name == name }; end
    def c11_selfsw(name, ch = "A", mid = nil)
      mid ||= $game_map.map_id
      ev = (mid == $game_map.map_id) ? c11_ev(name) : nil
      return nil if !ev
      return $game_self_switches[[mid, ev.id, ch]]
    end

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

    def c11_shot(name); record(name) if ENV["CH11_SHOTS"] == "1"; end
    def c11_step; return $game_variables[132]; end
    def c11_trial(id)
      tr = Prismfall::Trials
      "#{id} state=#{tr.state(id).inspect} step=#{(tr.active?(id) ? tr.step(id) : nil).inspect}"
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("rimeholt11 capture boot ok; choices #{Ch11Cap.choices.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c11_names
      pbChangePlayer(1)
      $player.name = "Wren"
      $PokemonSystem.textspeed = 3
      $PokemonSystem.givenicknames = 1                    # a gift's nickname prompt would open the text-entry screen
      $PokemonSystem.battlescene = 1
      $player.party = [DemoRun.mon(:SWAMPERT, 52, [:SURF, :EARTHQUAKE, :ICEBEAM, :PROTECT]),
                       DemoRun.mon(:GARDEVOIR, 52, [:PSYCHIC, :MOONBLAST, :THUNDERBOLT, :PROTECT])]
      9.times { |i| $player.badges[i] = true }
      { :ch8_caldera => :shutdown, :pro_fellowship => :accept }.each { |k, v| Prismfall::Choices.make(k, v, false) }
      # by hand: Frostfang (704/705) is not built
      Prismfall::Choices.make(:war_warning, :warn_both, false)
      $game_variables[101] = 3; $game_variables[102] = 11; $game_variables[122] = 1; $game_variables[132] = 1
      $game_map.setup(303)
      $game_player.moveto(17, 21); $game_player.turn_up
      pfm_juno_join(:hart_road)
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      self.every = 90
      self.auto = true
      log("RESULT by hand (704/705): war_warning=#{pf_choice(:war_warning).inspect} CH11_STEP=1 juno=#{pfm_juno?.inspect}")
      # --- 303 arrival ------------------------------------------------------------------------------------------
      f = c11_run(4000) { c11_step >= 2 && c11_idle? }
      log("RESULT arrival: CH11_STEP=#{c11_step} quest=#{($PokemonGlobal.pf_quests[:ch11_eighteen_roads] rescue nil).inspect} frames=#{f}")
      c11_fail("the Icewall arrival did not reach 2") if c11_step < 2
      # --- 300 the drill and Toes -------------------------------------------------------------------------------
      c11_shot("ch11_toes")
      ok, f = c11_walk(17, 6, :touch)
      c11_run(300, 5) { $game_map.map_id == 300 }
      f = c11_run(9000) { c11_step >= 3 && c11_idle? }
      stop
      j = c11_ev("Juno Hale")
      log("RESULT toes: CH11_STEP=#{c11_step} map=#{$game_map.map_id} juno_following=#{pfm_juno?.inspect} juno_event=#{j&.x},#{j&.y} " \
          "shown=#{j && j.character_name.to_s != ''} frames=#{f}")
      c11_fail("Toes did not reach 3") if c11_step < 3
      ok, f = c11_walk(28, 26, :use); log("RESULT Tage (day): ok=#{ok}")
      # --- 301 the Circular, 306 Eirik --------------------------------------------------------------------------
      c11_goto(301, 12, 15, 8)
      ok, f = c11_walk(18, 12, :use)
      log("RESULT Circular: ok=#{ok} clerk_selfA=#{c11_selfsw('Gale Post Clerk').inspect}")
      c11_goto(306, 15, 18, 8)
      ok, f = c11_walk(13, 9, :touch)                     # a touch event: v21.1's USE only starts triggers 0 and 2
      log("RESULT Eirik (Mead Hall): ok=#{ok} selfA=#{c11_selfsw('Thane Eirik (Mead Hall)').inspect}")
      # --- Gym 10, walked ------------------------------------------------------------------------------------------
      c11_goto(310, 10, 15, 8)
      c11_shot("ch11_gym10")
      c11_ice(310)
      ok, f = c11_walk(11, 4, :touch); c11_run(300, 5) { $game_map.map_id == 311 && c11_idle? }
      c11_ice(311)
      ok, f = c11_walk(14, 4, :touch); c11_run(300, 5) { $game_map.map_id == 312 && c11_idle? }
      c11_ice(312)
      stop
      ok, f = c11_walk(18, 4, :touch); c11_run(300, 5) { $game_map.map_id == 313 && c11_idle? }
      log("RESULT into the arena: map=#{$game_map.map_id}")
      c11_shot("ch11_anja")
      ok, f = c11_walk(10, 5, :use, 9000)
      stop
      log("RESULT Anja: ok=#{ok} CH11_STEP=#{c11_step} badge10=#{$player.badges[9].inspect} TM13=#{$bag.quantity(:TM13)} battles=#{Ch11Cap.battles.inspect}")
      c11_fail("Gym 10 did not reach 4") if c11_step < 4 || !$player.badges[9]
      # --- the Thaw night: 301 bench -> 300 console -> 309 -> 300 lattice/proof -> 309 breathes/sprint -> 300 Kyogre -> 314
      c11_goto(301, 12, 15, 8)
      c11_shot("ch11_thaw")
      ok, f = c11_walk(3, 11, :use, 30000)
      f = c11_run(40000, 60) { c11_step >= 6 && $game_map.map_id == 314 && c11_idle? }
      log("RESULT the Thaw night: CH11_STEP=#{c11_step} map=#{$game_map.map_id} S128=#{$game_switches[128]} V107=#{$game_variables[107]} " \
          "S129=#{$game_switches[129]} rescued=#{pfm_get(:ch11_rescued).inspect} night=#{pfm_get(:ch11_night).inspect} battles=#{Ch11Cap.battles.inspect} frames=#{f}")
      c11_fail("the Thaw night did not reach 6 on Net Row") if c11_step < 6
      f = c11_run(6000) { c11_selfsw("Because the Heaters Were Warm") && c11_idle? }
      stop
      log("RESULT dawn (314): selfA=#{c11_selfsw('Because the Heaters Were Warm').inspect} frames=#{f}")
      # --- 307 the court ---------------------------------------------------------------------------------------------
      c11_goto(307, 12, 20, 8)
      c11_shot("ch11_court")
      f = c11_run(12000) { c11_step >= 7 && c11_idle? }
      stop
      log("RESULT court: CH11_STEP=#{c11_step} ch11_anja=#{pf_choice(:ch11_anja).inspect} frames=#{f}")
      c11_fail("the court did not reach 7") if c11_step < 7
      # --- 300 the three days: the Super Rod, Eleven Years at One Hole -------------------------------------------------
      c11_goto(300, 23, 37, 8)
      ok, f = c11_walk(31, 27, :use)
      log("RESULT ice-fisher: ok=#{ok} superrod=#{$bag.has?(:SUPERROD)}")
      log("RESULT before Torstein: #{c11_trial(:IS_ELEVEN_YEARS)} #{c11_trial(:IS_HARPOON_RITE)}")
      ok, f = c11_walk(11, 27, :use)
      log("RESULT Torstein 1: ok=#{ok} #{c11_trial(:IS_ELEVEN_YEARS)}")
      ok, f = c11_walk(11, 27, :use)
      tats = $player.party.find { |p| p.isSpecies?(:TATSUGIRI) }
      av = c11_ev("Torstein's Avalugg")
      log("RESULT Torstein 2: ok=#{ok} #{c11_trial(:IS_ELEVEN_YEARS)} tatsugiri=#{tats ? tats.level : 'none'} " \
          "avalugg_shown=#{av && av.character_name.to_s != ''}")
      # --- 300 the third day ----------------------------------------------------------------------------------------------
      ok, f = c11_walk(23, 35, :use, 12000)
      log("RESULT third day: ok=#{ok} CH11_STEP=#{c11_step} WAR_STATE=#{$game_variables[122]} " \
          "quest=#{($PokemonGlobal.pf_quests[:ch11_eighteen_roads] rescue nil).inspect}")
      self.auto = false
      stop
      log("done")
    end
  end
  # every change of CH11_STEP as it happens
  module Graphics
    @c11_seen = nil
    class << self
      alias c11_gupdate update unless method_defined?(:c11_gupdate)
      def update
        c11_gupdate
        if $game_variables && DemoRun.started && $game_variables[132] != @c11_seen
          DemoRun.log("RESULT step #{@c11_seen.inspect} -> #{$game_variables[132]} on map #{$game_map&.map_id}") if !@c11_seen.nil?
          @c11_seen = $game_variables[132]
        end
      end
    end
  end
  module Input
    class << self
      alias c11_trigger? trigger? unless method_defined?(:c11_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto
          if $game_player && $game_player.instance_variable_get(:@c11_use)     # a walk's use: one press, now
            $game_player.instance_variable_set(:@c11_use, false)
            @c11_used = DemoRun.frame
            return true
          end
          return false if DemoRun.frame % 30 != 0 || @c11_used == DemoRun.frame
          return false if !$game_temp.message_window_showing && !$game_temp.in_battle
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
      pick = Ch11Cap.choices.shift || 0
      DemoRun.log("choice #{pick}: #{commands[pick]}")
      20.times { Graphics.update }
      return pick
    end
    return c11_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  alias c11_pbEnterPokemonName pbEnterPokemonName unless defined?(c11_pbEnterPokemonName)
  def pbEnterPokemonName(helptext, minlength, maxlength, initialText = "", pokemon = nil, nofadeout = false)
    return "" if DemoRun.auto
    return c11_pbEnterPokemonName(helptext, minlength, maxlength, initialText, pokemon, nofadeout)
  end
  class Battle
    alias c11_pbCommandPhase pbCommandPhase unless method_defined?(:c11_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}" }
        names = [(@battlers[1].pokemon.species rescue :wild)] if names.empty?
        f = (field_effect rescue nil)
        DemoRun.log("battle vs #{names.join(' + ')} field=#{f.inspect} partner=#{($PokemonGlobal.partner ? $PokemonGlobal.partner[1] : nil).inspect}")
        Ch11Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c11_pbCommandPhase
    end
  end
end
