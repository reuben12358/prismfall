#===============================================================================
# Ch4 "Both Ways" in the real engine, dev tool (mapgen/layouts/story_ch4.py; scenes 021_Scenes_Ch4.rb).
#   The Hoar Road: 570 the East Gate strip (pfm_cutscene(:CH4_FROSTWICK_GATE)) -> 573 the bard (:CH4_SLEEPING_WHALE)
#   -> 577 Under the Arch -> 561 K2 in the gap (S111, -> 1) -> 160 arrival (:CH4_EBBMOUTH_ARRIVAL, V108 = 1) -> the
#   eel stall (-> 2) -> 167 the Strike Vote (:CH4_STRIKE_VOTE, -> 3) -> 160 the Night (Bereaved double, Teo v0, the
#   gate, :ch4_teo, -> 4) -> 164 the kitchen (CELLAR KEY) -> 166 the cellar (Bereaved v2 x2) -> 160 the morning
#   after (-> 5) -> the Tidelock's door (open at 5) -> 174 Marisol (badge 3, TM03, -> 6) -> 160 Pick One -> 161
#   Larch's Tide Tables (-> 7) -> the Gale Post desk (STORY_CHAPTER 5) -> the towpath gatekeeper.
#   Then Ch5: 591 Juno's letter (CH5_STEP -> 1) -> 594 the Four Ways (-> 2) -> 582 the scanner (-> 3).
# Hand transfers (c4_goto) between maps only; no CH4_STEP / CH5_STEP is ever set by hand after the start (0).
# One hand transfer stands in for a road: into 174 (Gym 3's basins are not walked here; build.py's g3 proofs pass).
# 160 <-> 580 is WALKED both ways through the towpath gate (story_ch4.py opens the seam). Battles are auto-won; choices from CH4_CHOICES
# (0-based, in order: K2 opener, the Mourner, "does he bite", :ch4_teo, the kitchen, Pick One, Larch x2, the tea, Juno),
# default 0,0,1,2,1,2,1,1,0,0 (:kind, :confront). No frames unless CH4_SHOTS=1 (PNG every 30th, one folder per key beat: ch4_k2,
# ch4_ebbmouth, ch4_vote, ch4_night, ch4_gym, ch4_larch; delete frames/ch4_* and captures_keep/ch4_* after). RESULT lines in demo.log; a failed stage stops (FAIL).
#   cp maps_out/Data/Map{160,161,164,166,167,170,174,561,570,573,577,580,582,591,594}.rxdata \
#      maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt /home/claude/run_intro/game/Data/
#   bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch4/011_Ch4StoryCapture.rb --plan ch4story
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("ch4story")
  module Ch4Cap
    @choices = (ENV["CH4_CHOICES"] || "0,0,1,2,1,2,1,1,0,0").split(",").map(&:to_i)
    @battles = []
    class << self; attr_accessor :choices, :battles; end
  end
  class << DemoRun
    alias c4_log0 log unless method_defined?(:c4_log0)
    def log(msg); c4_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    def c4_run(limit, min = 30)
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

    def c4_idle?; return !$game_system.map_interpreter.running? && !$game_temp.player_transferring && !$game_player.moving?; end

    def c4_fail(msg)
      log("FAIL #{msg}")
      self.auto = false
      stop
      log("done")
      exit
    end

    def c4_goto(map, x, y, dir)
      $game_temp.player_new_map_id = map; $game_temp.player_new_x = x; $game_temp.player_new_y = y
      $game_temp.player_new_direction = dir; $game_temp.player_transferring = true
      c4_run(300, 5) { $game_map.map_id == map && !$game_temp.player_transferring }
    end

    def c4_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting)
    end

    C4_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    # the first step toward a tile next to (tx, ty), round every visible / solid event; 0 = there, nil = no way
    def c4_route(tx, ty)
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.x == tx && e.y == ty
        # no look of its own: the player walks through it (RMXP); touch strips stay out of the route
        next if e.character_name.to_s == "" && e.tile_id.to_i <= 0 && e.trigger != 1 && e.trigger != 2
        blocked[[e.x, e.y]] = true
      end
      start = [$game_player.x, $game_player.y]
      near = ->(c) { (c[0] - tx).abs + (c[1] - ty).abs == 1 }
      return 0 if near.call(start)
      first = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        C4_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if first.key?(n) || blocked[n] || !$game_player.passable?(c[0], c[1], d)
          first[n] = first[c] || d
          return first[n] if near.call(n)
          q << n
        end
      end
      return nil
    end

    # walk to (tx, ty) and use it (:use) or walk into it (:touch) -> [ok, frames]
    def c4_walk(tx, ty, how = :use, limit = 9000)
      map0 = $game_map.map_id
      f = 0; stuck = 0; acting = false; seen = false
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return [false, f] if f > limit
        busy = c4_busy?
        seen = true if busy && acting
        next if busy
        if acting
          next if !seen && $game_map.map_id == map0 && f < limit
          return [true, f]
        end
        d = c4_route(tx, ty)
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
          how == :touch ? $game_player.move_generic(dir) : $game_player.turn_generic(dir)
          next
        end
        $game_player.move_generic(d)
      end
    end

    # walk until next to (tx, ty), using nothing -> [ok, frames]
    def c4_walk_near(tx, ty, limit = 6000)
      f = 0; stuck = 0
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return [false, f] if f > limit
        next if c4_busy?
        d = c4_route(tx, ty)
        return [true, f] if d == 0
        if d.nil?
          stuck += 1
          return [false, f] if stuck > 90
          next
        end
        stuck = 0
        $game_player.move_generic(d)
      end
    end

    def c4_state
      return "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} CH4_STEP=#{$game_variables[124]} " \
             "CH5_STEP=#{$game_variables[125]} EBB=#{$game_variables[108]} CHAPTER=#{$game_variables[102]}"
    end

    def c4_step(label, map, tx, ty, how, want = nil)
      c4_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
      ok, f = c4_walk(tx, ty, how)
      log("RESULT #{label}: ok=#{ok} #{c4_state} frames=#{f}")
      c4_fail("#{label} did not finish") if !ok
      c4_fail("#{label}: ended on map #{$game_map.map_id}, not #{want}") if want && $game_map.map_id != want
    end

    def c4_wait(label, limit = 9000, &cond)
      f = c4_run(limit) { cond.call && c4_idle? }
      log("RESULT #{label}: #{c4_state} frames=#{f}")
      c4_fail("#{label}: never happened") if !cond.call
    end

    def c4_selfsw(name, ch = "A")
      ev = $game_map.events.values.find { |e| e.name == name }
      return nil if !ev
      return $game_self_switches[[$game_map.map_id, ev.id, ch]]
    end

    # CH4_SHOTS=1 writes PNG, not BMP (a third of the disk: the brief's ~300 MB cap on frames)
    alias c4_tick0 tick unless method_defined?(:c4_tick0)
    def tick
      return c4_tick0 if ENV["CH4_SHOTS"] != "1" || DemoRun::SLOW
      @frame += 1
      update_idle
      return if !@rec || @frame % @every != 0
      Graphics.screenshot(format("%s/f%05d.png", @rec, @shots))
      @shots += 1
    end

    # CH4_SHOTS=1: one frame folder per key beat (record restarts its counter), for make_story_gif.py
    def c4_rec(name)
      return if ENV["CH4_SHOTS"] != "1"
      record("ch4_#{name}")
      log("RESULT recording ch4_#{name}")
    end

    def c4_rec_off; @rec = nil if ENV["CH4_SHOTS"] == "1"; end

    def c4_scene
      return (Prismfall::Cutscene.scene_log.last rescue nil).inspect
    end

    def c4_names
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

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("ch4 story capture boot ok; choices #{Ch4Cap.choices.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      c4_names
      pbChangePlayer(1)
      $player.name = "Wren"
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      $player.party = [DemoRun.mon(:SWAMPERT, 23, [:WATERPULSE, :MUDSHOT, :ICEFANG, :PROTECT]),
                       DemoRun.mon(:KIRLIA, 22, [:CONFUSION, :DRAININGKISS, :THUNDERBOLT, :PROTECT])]
      2.times { |i| $player.badges[i] = true }
      Prismfall::AdvancedAnimations.auto_advance = true if defined?(Prismfall::AdvancedAnimations)
      # the chapter start (Briarwick's close): STORY_ACT 1, STORY_CHAPTER 4, CH4_STEP 0, :ch2_tamsin made
      $game_variables[101] = 1; $game_variables[102] = 4; $game_variables[124] = 0; $game_variables[125] = 0
      pf_choose(:ch2_tamsin, :help_confess) rescue nil
      $game_map.setup(570)
      $game_player.moveto(59, 24); $game_player.turn_left
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      self.every = 30
      self.auto = true
      t0 = System.uptime
      c4_run(30) { false }
      # --- the Hoar Road (flavour; no step lives here)
      c4_step("570 East Gate", 570, 58, 24, :touch)
      log("RESULT frostwick gate: flag=#{pfm_get(:ch4_frostwick_gate).inspect} scene=#{c4_scene}")
      c4_goto(573, 16, 8, 6)
      c4_step("573 the bard", 573, 18, 8, :use)
      log("RESULT bard: selfA=#{c4_selfsw('Bard').inspect} scene=#{c4_scene}")
      c4_goto(577, 6, 38, 6)
      c4_step("577 Under the Arch", 577, 8, 38, :touch)
      log("RESULT arch: flag=#{pfm_get(:ch4_under_arch).inspect}")
      # --- 561 K2
      c4_goto(561, 12, 4, 8)
      c4_rec("k2")
      c4_step("561 the gap", 561, 12, 1, :touch)
      c4_wait("K2") { $game_variables[124] >= 1 }
      log("RESULT k2: S111=#{$game_switches[111]} V114=#{$game_variables[114]} mourner=#{(pf_choice(:ch4_kestrel_mourner) rescue nil).inspect} " \
          "battles=#{Ch4Cap.battles.inspect}")
      # --- 160 arrival (from Gullcry's north mouth: 561 (10..13, 0) -> 160 (20..23, 49))
      c4_rec_off
      c4_goto(160, 21, 48, 8)
      c4_rec("ebbmouth")
      c4_wait("ebbmouth arrival") { c4_selfsw("Ebbmouth arrival") }
      log("RESULT arrival: V108=#{$game_variables[108]} scene=#{c4_scene} quest=#{($PokemonGlobal.pf_quests[:ch4_eighteen_roads] rescue nil).inspect}")
      c4_step("the eel stall", 160, 13, 30, :touch)
      c4_wait("he followed you here") { $game_variables[124] >= 2 }
      # --- 167 the Strike Vote (160's north edge -> 167's south edge)
      c4_rec_off
      c4_goto(167, 29, 28, 8)
      c4_rec("vote")
      c4_wait("the strike vote") { $game_variables[124] >= 3 }
      log("RESULT vote: scene=#{c4_scene}")
      # --- 160 the Night
      n0 = Ch4Cap.battles.length
      c4_rec_off
      c4_goto(160, 29, 1, 2)
      c4_rec("night")
      c4_wait("the night", 20000) { $game_variables[124] >= 4 && $game_map.map_id != 160 }
      log("RESULT night: S112=#{$game_switches[112]} V108=#{$game_variables[108]} teo=#{(pf_choice(:ch4_teo) rescue nil).inspect} " \
          "battles=#{Ch4Cap.battles[n0..-1].inspect} tone=#{$game_screen.tone.red.round}")
      c4_rec_off
      if $game_map.map_id == 164
        c4_wait("the kitchen") { c4_selfsw("Reyes kitchen (night)") }
        log("RESULT kitchen: key=#{pfm_has?(:CELLARKEY).inspect}")
        c4_step("the cellar door", 164, 1, 6, :use, 166)
        c4_run(60) { false }
        n1 = Ch4Cap.battles.length
        c4_step("Bereaved Lookout", 166, 6, 8, :use)
        c4_step("Bereaved Courier", 166, 11, 9, :use)
        log("RESULT cellar: battles=#{Ch4Cap.battles[n1..-1].inspect}")
        c4_step("the cellar stairs", 166, 13, 3, :touch, 164)
        c4_goto(160, 6, 9, 2)
      else
        c4_goto(160, 7, 21, 2)
      end
      # --- 160 the morning after
      c4_wait("the morning after") { $game_variables[124] >= 5 }
      log("RESULT morning: pearl=#{$bag.quantity(:BIGPEARL)} char=#{pfm_has?(:SMOKEDCHAR).inspect} tone=#{$game_screen.tone.red.round}")
      # the towpath gate holds at step 5 (its two tiles are the way into 580 from step 7)
      c4_goto(160, 56, 36, 6)
      c4_step("the towpath gate at step 5", 160, 58, 36, :touch)
      c4_fail("the towpath gate let the player through at CH4_STEP 5") if $game_map.map_id != 160
      c4_goto(160, 46, 15, 8)                 # across the river (hand transfer on the map; no step lives on the way)
      c4_step("the Tidelock door", 160, 46, 13, :touch, 170)
      # --- Gym 3 (basins not walked: build.py proves g3_practice and g3_basin) -> 174 Marisol
      c4_goto(174, 10, 10, 8)
      n2 = Ch4Cap.battles.length
      c4_rec("gym")
      c4_step("Marisol", 174, 10, 8, :use)
      c4_wait("gym 3") { $game_variables[124] >= 6 }
      log("RESULT gym 3: badge3=#{$player.badges[2].inspect} TM03=#{$bag.quantity(:TM03)} battles=#{Ch4Cap.battles[n2..-1].inspect}")
      # --- 160 Pick One, then 161 Larch
      c4_rec_off
      c4_goto(160, 46, 14, 2)
      c4_wait("pick one") { c4_selfsw("Pick One") }
      c4_step("the Center", 160, 7, 20, :touch, 161)
      c4_rec("larch")
      c4_wait("larch's tide tables") { $game_variables[124] >= 7 }
      c4_rec_off
      c4_step("the Gale Post desk", 161, 4, 12, :use)
      c4_wait("chapter close") { $game_variables[102] >= 5 }
      log("RESULT close: STORY_CHAPTER=#{$game_variables[102]} quest=#{($PokemonGlobal.pf_quests[:ch4_eighteen_roads] rescue nil).inspect}")
      c4_step("out of the Center", 161, 10, 15, :touch, 160)
      c4_run(40) { false }
      # the Center to the east edge on foot if the router finds the bridges; else a hand transfer on the same map
      ok, f = c4_walk_near(58, 37)
      log("RESULT walk to the towpath: ok=#{ok} #{c4_state} frames=#{f}")
      c4_goto(160, 56, 36, 6) if !ok
      c4_step("the towpath gatekeeper", 160, 58, 37, :use)
      log("RESULT ch4 done: #{c4_state} secs=#{(System.uptime - t0).round(1)}")
      # --- the seam, walked: the gate tile -> 580 (1, 44); 580's west edge -> 160 (57, 36), not back onto the gate; again
      c4_step("the towpath gate (east)", 160, 58, 36, :touch, 580)
      log("RESULT seam east: #{c4_state}")
      c4_step("580's west edge (back)", 580, 0, 44, :touch, 160)
      c4_run(90) { false }
      log("RESULT seam west: #{c4_state}")
      c4_fail("landing from 580 bounced the player back") if $game_map.map_id != 160
      c4_step("the towpath gate (east again)", 160, 58, 36, :touch, 580)
      log("RESULT seam: 160 <-> 580 walked both ways, no hand transfer")
      # --- Ch5 (the Lock Road's maps between 580 and 594 are not walked here: hand transfers between maps)
      c4_goto(591, 10, 14, 8)
      c4_step("591 Juno's letter", 591, 7, 11, :use)
      c4_wait("ch5 step 1") { $game_variables[125] >= 1 }
      c4_goto(594, 1, 41, 6)
      c4_wait("594 the Four Ways", 9000) { $game_variables[125] >= 2 }
      log("RESULT four ways: juno_event=#{c4_selfsw('Juno (Four Ways)', 'A').inspect}")
      c4_goto(582, 8, 11, 8)
      c4_step("582 the scanner", 582, 8, 9, :touch)
      c4_wait("ch5 step 3") { $game_variables[125] >= 3 }
      log("RESULT gate: invitation=#{pfm_has?(:GALAINVITATION).inspect} #{c4_state} secs=#{(System.uptime - t0).round(1)}")
      c4_run(60, 60) { true }
      self.auto = false
      stop
      log("done")
    end
  end
  # CH4_SHOTS=1: the registered live-map scenes write their own frames (they run their own loop, outside DemoRun's
  # tick): Captures/ch4_scene_<id>, two PNGs per second of scene time
  if ENV["CH4_SHOTS"] == "1"
    module Prismfall
      module Cutscene
        class << self
          alias c4_play_scene play_scene unless method_defined?(:c4_play_scene)
          def play_scene(id, preview: false, **opts)
            key = (scene_key(id) || id).to_s.downcase.sub(/\Ach4_/, "")
            dir = "Captures/ch4_scene_#{key}"
            Dir.mkdir("Captures") rescue nil
            Dir.mkdir(dir) rescue nil
            return c4_play_scene(id, preview: preview, capture_dir: dir, capture_fps: 2, **opts)
          end
        end
      end
    end
  end
  # every change of CH4_STEP / CH5_STEP as it happens; a heartbeat every 600 frames
  module Graphics
    @c4_tick = 0
    @c4_s4 = nil
    @c4_s5 = nil
    class << self
      alias c4_update update unless method_defined?(:c4_update)
      def update
        c4_update
        @c4_tick += 1
        if $game_variables && DemoRun.started
          [[124, :@c4_s4], [125, :@c4_s5]].each do |var, iv|
            cur = $game_variables[var]
            old = instance_variable_get(iv)
            if cur != old
              DemoRun.log("RESULT step V#{var} #{old.inspect} -> #{cur} on map #{$game_map&.map_id} " \
                          "(event #{$game_system.map_interpreter.instance_variable_get(:@event_id) rescue '?'})") if !old.nil?
              instance_variable_set(iv, cur)
            end
          end
        end
        return if @c4_tick % 600 != 0 || !DemoRun.started
        it = $game_system.map_interpreter
        DemoRun.log("tick #{@c4_tick} map=#{$game_map&.map_id} pos=#{$game_player&.x},#{$game_player&.y} run=#{it.running?} " \
                    "ev=#{it.instance_variable_get(:@event_id)} idx=#{it.instance_variable_get(:@index)} msg=#{$game_temp.message_window_showing} " \
                    "battle=#{$game_temp.in_battle} forcing=#{$game_player.move_route_forcing} moving=#{$game_player.moving?}") rescue nil
      end
    end
  end
  module Input
    class << self
      alias c4_trigger? trigger? unless method_defined?(:c4_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto       # one press every 45 frames, used up by the first caller
          return false if DemoRun.frame % 45 != 0 || @c4_used == DemoRun.frame
          @c4_used = DemoRun.frame
          return true
        end
        return c4_trigger?(button)
      end
    end
  end
  alias c4_pbShowCommands pbShowCommands unless defined?(c4_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      pick = Ch4Cap.choices.shift || 0
      pick = 0 if pick >= commands.length
      DemoRun.log("choice #{pick}: #{commands[pick]}")
      20.times { Graphics.update }
      return pick
    end
    return c4_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands
  class Battle
    alias c4_pbCommandPhase pbCommandPhase unless method_defined?(:c4_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}/#{t.version rescue '?'}" }
        DemoRun.log("battle vs #{names.join(' + ')}")
        Ch4Cap.battles << names
        60.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      c4_pbCommandPhase
    end
  end
end
