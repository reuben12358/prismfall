#===============================================================================
# Ch14 "The Deep Seams" in the real engine, dev tool (mapgen/layouts/story_ch14.py on Gemini's Cragholm / Duneholt maps).
#   770 Vigil: the Grave Glass (-> 1) -> 360: walk up to the top lift-cage, "Sit Down"
#   (-> 2) -> 363 "The long way" -> Larch (-> 3) -> the bread line, the screens -> the cot: day two, Anja's column (-> 4)
#   -> the long table (the meal) -> Bastian's lamp-room: the Account (-> 5) -> 360 "Selectively" (-> 6) -> the gym door
#   -> Gym 13 WALKED on the solver's route (puzzles/lamps.py: 370 T1 T2; 371 M2 M3 M4; 372 Q1 Q1, Boulder 1 up twice,
#   the winch, Boulder 2 up twice) -> 373 Bastian (auto-won; the Geode Badge, TM76, -> 7) -> 363 the Ring-Day (OS_RING_DAY
#   in parts, RD-1; -> 8) -> Larch: the badge case (:ch14_telemetry; -> 9) -> the raid, Willing (No) -> Thistle holds
#   (the tag battle, auto-won) -> 9 -> 10 BY HAND (784 Marchetti: not built; :ch14_marchetti :none, S139) -> 363 the
#   aftermath -> 200 Duneholt at the war's edge (V109 1) -> 930 Zainab -> 206 the Lease (-> 11) -> 201 Marisol's letter
#   -> 209 Sahar -> 204 the dry well (783 not built: the foreman) -> 11 -> 12 BY HAND (783 Groudon; S140, V109 2) -> 204
#   the well-head -> 12 -> 13 BY HAND (781 Hindmoor; STORY_CHAPTER 15).
# Hand transfers (c14_goto) between maps that are not walked; the gym is walked room to room. Battles are auto-won; choices
# from CH14_CHOICES (0-based, in order: the cot "Yes", the badge case, Willing), default 0,1,1; CH14_FROM=gym starts at
# the gym door at CH14_STEP 6 (then CH14_CHOICES=1,1)
# (:sabotage, "No."). Frames only with CH14_SHOTS=1 (every CH14_EVERY-th, default 120; the scenes only, not the gym walk); delete
# frames/ch14_story and captures_keep/ch14_story after. RESULT lines in demo.log; a failed stage stops (FAIL).
#   python3 -I mapgen/export_tilesets_rxdata.py
#   cp maps_out/Data/Map{200,201,204,206,209,360,361,362,363,370,371,372,373,374,770,771,930}.rxdata \
#      maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt /home/claude/run_intro/game/Data/
#   RUN_TIMEOUT=2400 bash tools/harness/visual/intro/run_intro.sh --art /tmp/<gym 13 charsets> \
#      --capture $PWD/tools/harness/visual/ch14/010_Ch14StoryCapture.rb --plan ch14story
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch14story")
  module Ch14Cap
    @choices = (ENV["CH14_CHOICES"] || "0,1,1,0").split(",").map(&:to_i)
    @battles = []
    @picks = []           # a step's own prompt answers (gym levers); when empty, the next of @choices
    @gym = false
    @mute = false         # a gym device is being used: USE is pressed only for a message box (one use, not three)
    class << self; attr_accessor :choices, :battles, :picks, :gym, :mute; end
  end
  class << DemoRun
    alias c14_log0 log unless method_defined?(:c14_log0)
    def log(msg); c14_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    def c14_shots_on
      return if ENV["CH14_SHOTS"] != "1"
      if !@c14_dir
        record({ "gym" => "ch14_story_b", "raid" => "ch14_story_c" }[ENV["CH14_FROM"].to_s] || "ch14_story"); @c14_dir = @rec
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

    def c14_idle?; return !$game_system.map_interpreter.running? && !$game_temp.player_transferring && !$game_player.moving?; end

    def c14_fail(msg)
      log("FAIL #{msg}")
      self.auto = false
      stop
      log("done")
      exit
    end

    def c14_goto(map, x, y, dir)
      $game_temp.player_new_map_id = map; $game_temp.player_new_x = x; $game_temp.player_new_y = y
      $game_temp.player_new_direction = dir; $game_temp.player_transferring = true
      c14_run(300, 5) { $game_map.map_id == map && !$game_temp.player_transferring }
    end

    def c14_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting)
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

    def c14_hand(label)
      log("RESULT BY HAND (#{label}): #{c14_state}")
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

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("ch14 story capture boot ok; choices #{Ch14Cap.choices.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c14_names
      pbChangePlayer(1)
      $player.name = "Wren"
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      $player.party = [DemoRun.mon(:SWAMPERT, 63, [:SURF, :EARTHQUAKE, :ICEBEAM, :STRENGTH]),
                       DemoRun.mon(:GARDEVOIR, 63, [:PSYCHIC, :MOONBLAST, :THUNDERBOLT, :PROTECT])]
      12.times { |i| $player.badges[i] = true }
      # the chapter start (Ch13's dawn): STORY_ACT 4, STORY_CHAPTER 14, CH13_STEP 10, Larch a fugitive (V115 2)
      $game_variables[101] = 4; $game_variables[102] = 14; $game_variables[134] = 10; $game_variables[115] = 2
      $game_variables[135] = 0
      t0 = System.uptime
      self.every = (ENV["CH14_EVERY"] || "120").to_i
      self.auto = true
      if ENV["CH14_FROM"].to_s.empty?
        # --- 770 Vigil: up to the Grave Glass at the north gate
        $game_map.setup(770)
        $game_player.moveto(37, 16); $game_player.turn_up
        $scene.disposeSpritesets rescue nil
        $scene.createSpritesets
        $game_map.need_refresh = true
        c14_shots_on
        c14_run(40, 40) { true }
        c14_step("the Grave Glass", 770, 37, 12, :touch)
        c14_wait_step(1, "the Grave Glass")
        c14_step("the Glass itself (760 not built)", 770, 37, 11, :touch)
        # --- 360: up the canyon to the top lift-cage (772 / 760 / 761 / 773 are not built: a hand transfer)
        c14_goto(360, 24, 18, 8)
        c14_shots_on
        c14_run(40, 40) { true }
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
      else                                               # CH14_FROM=gym: the second half (the first was walked already)
        $game_variables[135] = 6
        pfm_set(:ch14_meal)
        $game_map.setup(360)
        $game_player.moveto(64, 16); $game_player.turn_up
        $scene.disposeSpritesets rescue nil
        $scene.createSpritesets
        $game_map.need_refresh = true
        c14_hand("CH14_FROM=gym: started at CH14_STEP 6 by the gym door")
      end
      if ENV["CH14_FROM"] == "raid"                     # the last third: the raid replays from the bench
        $game_variables[135] = 9; $game_switches[138] = true
        12.times { |i| $player.badges[i] = true }; $player.badges[12] = true
        pf_choose(:ch14_telemetry, :sabotage) if pf_choice(:ch14_telemetry).nil?
        c14_hand("CH14_FROM=raid: started at CH14_STEP 9 (the badge case done, :sabotage)")
        c14_shots_on
        c14_goto(363, 7, 29, 8)
      else
        # --- Gym 13, walked (puzzles/lamps.py)
        c14_shots_off
        c14_goto(360, 64, 15, 8)
        c14_step("the gym door", 360, 64, 14, :touch, [], 370)
        Ch14Cap.gym = true
        n0 = Ch14Cap.battles.length
        c14_settle
        c14_step("370 T1", 370, 9, 11, :use)
        c14_step("370 T2", 370, 9, 8, :use)
        log("RESULT 370: S368=#{$game_switches[368]}")
        c14_step("370 north gate", 370, 12, 5, :touch, [], 371)
        c14_settle
        c14_step("371 M2", 371, 12, 8, :use)
        c14_step("371 M3", 371, 18, 8, :use)
        c14_step("371 M4", 371, 18, 15, :use)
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
        # --- 363: the Ring-Day, the badge case, the raid
        c14_goto(363, 11, 49, 8)
        c14_settle
        c14_step("the Ring-Day", 363, 11, 46, :use)
        c14_wait_step(8, "the Ring-Day")
        log("RESULT ring: MEGARING=#{$bag.quantity(:MEGARING)} AGGRONITE=#{$bag.quantity(:AGGRONITE)} " \
            "quest=#{(Prismfall::Trials.state(:OS_RING_DAY) rescue '?').inspect}")
        c14_step("the badge case", 363, 6, 28, :use)
        c14_wait_step(9, "the badge case")
      end
      f = c14_run(9000) { c14_selfsw("The Raid (Ch14)") && c14_idle? }
      log("RESULT the raid + Willing: telemetry=#{(pf_choice(:ch14_telemetry) rescue nil).inspect} S138=#{$game_switches[138]} " \
          "raid=#{c14_selfsw('The Raid (Ch14)').inspect} frames=#{f}")
      c14_step("Thistle holds", 363, 24, 9, :touch)
      f = c14_run(3000) { c14_idle? && (pfm?(:ch14_thistle_held) rescue false) }
      log("RESULT shaft: held=#{(pfm?(:ch14_thistle_held) rescue nil).inspect} battles=#{Ch14Cap.battles.last.inspect} " \
          "partner_after=#{$PokemonGlobal.partner.inspect} frames=#{f}")
      c14_fail("the shaft-head was not held") if !(pfm?(:ch14_thistle_held) rescue false)
      # --- 9 -> 10: 784 the Darkglass Mine, Marchetti (not built)
      c14_step("the Darkglass passage (784 not built)", 363, 39, 46, :touch)
      pf_choose(:ch14_marchetti, :none)
      $game_switches[139] = true; $game_variables[135] = 10
      $game_map.need_refresh = true
      c14_hand("784 Marchetti: :ch14_marchetti :none, S139, CH14_STEP 9 -> 10")
      c14_goto(363, 24, 27, 8)
      f = c14_run(5000) { c14_selfsw("Ch14 Raid Aftermath Controller") && c14_idle? }
      log("RESULT aftermath: selfA=#{c14_selfsw('Ch14 Raid Aftermath Controller').inspect} " \
          "quest=#{($PokemonGlobal.pf_quests[:eighteen_roads] rescue nil).inspect} frames=#{f}")
      # --- Duneholt
      c14_goto(200, 1, 22, 6)
      f = c14_run(5000) { c14_selfsw("Duneholt at the War's Edge (Ch14)") && c14_idle? }
      log("RESULT war's edge: V109=#{$game_variables[109]} frames=#{f}")
      c14_fail("V109 is not 1 after the bazaar") if $game_variables[109] != 1
      c14_goto(930, 22, 14, 8)
      c14_step("Zainab at the fire", 930, 22, 12, :use)
      c14_goto(206, 14, 22, 8)
      c14_wait_step(11, "the Lease")
      c14_goto(201, 12, 16, 8)
      f = c14_run(3000) { c14_selfsw("Mail-call: Marisol (Ch14)") && c14_idle? }
      log("RESULT Marisol's letter: #{c14_selfsw('Mail-call: Marisol (Ch14)').inspect} frames=#{f}")
      c14_goto(209, 10, 13, 8)
      f = c14_run(3000) { c14_selfsw("Sahar, sleeves rolled (Ch14)") && c14_idle? }
      log("RESULT Sahar: #{c14_selfsw('Sahar, sleeves rolled (Ch14)').inspect} frames=#{f}")
      c14_goto(204, 21, 16, 2)
      c14_step("the dry well (783 not built)", 204, 21, 18, :use)
      # --- 11 -> 12: 783 the Undersands, Groudon (not built)
      $game_switches[140] = true; $game_variables[109] = 2; $game_variables[135] = 12
      $game_map.need_refresh = true
      c14_hand("783 Groudon: S140, V109 2, CH14_STEP 11 -> 12")
      c14_goto(204, 21, 16, 2)
      f = c14_run(5000) { c14_selfsw("The Well-head (Ch14)") && c14_idle? }
      log("RESULT well-head: #{c14_selfsw('The Well-head (Ch14)').inspect} frames=#{f}")
      # --- 12 -> 13: 781 Hindmoor, the sponsor ship (not built)
      $game_variables[135] = 13; $game_variables[102] = 15
      c14_hand("781 Hindmoor: CH14_STEP 12 -> 13, STORY_CHAPTER 15")
      log("RESULT chapter close: secs=#{(System.uptime - t0).round(1)} battles=#{Ch14Cap.battles.length}")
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
