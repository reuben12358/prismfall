#===============================================================================
# Ch13 "Behind the Glass" in the real engine, dev tool (mapgen/layouts/story_ch13.py on Gemini's Lucent maps 340-355).
# Walks CH13_STEP (V134) from 0 to 10 and END OF ACT III. Steps set BY HAND are only the unbuilt maps' own beats:
#   0 -> 1   756 Kingsmead "The Scar" (not built)
#   1 -> 2   742 Mirror Mere "Behind, Welcome" (not built)
#   2 -> 3   743 the Antumbra Threshold "Don't Look Back" (not built; also S134 CH13_ANTUMBRA_ENTERED)
# Everything else is played on the built maps: 344 "Thinking Loudly" (-> 4) -> 340's gym door -> Gym 12 WALKED with
# the reflection (350, 351, 352: the key presses of mapgen/puzzles/reflection.py's door-to-door routes, bumps and swaps
# done by the engine) -> 354 Ilsa (auto-won; Candour Badge, TM29, -> 5) -> 344 the Mindscape (-> 6, S135) -> "Veil"
# (-> 7) -> the jailer (Wick's letter) -> Kaito (:ch13_kaito) -> 341 the bench, morning -> 349 the tribunal (V113 2,
# Marrowgate, :ch13_rowan_testimony, Kroll auto-won) -> 343 Voss on the screens (-> 8, S136) -> 343's doors, the
# evening session -> 349 the Fault -> 355 :ch13_fault (-> 9, S137, V113) -> 340 dawn: END OF ACT III, then V101 4,
# V102 14 and Chapter 14's card.
# Inputs set before the walk (earlier chapters' state, not Ch13 steps): :ch9_teo_sable = :chase_sable (so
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
    class << self; attr_accessor :choices, :battles, :cards; end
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
      pbChangePlayer(1)
      $player.name = "Wren"
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 1
      $player.party = [DemoRun.mon(:SWAMPERT, 60, [:SURF, :EARTHQUAKE, :ICEBEAM, :PROTECT]),
                       DemoRun.mon(:GARDEVOIR, 60, [:PSYCHIC, :MOONBLAST, :THUNDERBOLT, :PROTECT])]
      11.times { |i| $player.badges[i] = true }
      $game_variables[101] = 3; $game_variables[102] = 13
      $game_variables[134] = 1
      log("RESULT by hand: V134 0 -> 1 (756 Kingsmead, the Scar, is not built)")
      $game_variables[134] = 2
      log("RESULT by hand: V134 1 -> 2 (742 Mirror Mere, Dask, is not built)")
      $game_variables[134] = 3; $game_switches[134] = true
      log("RESULT by hand: V134 2 -> 3, S134 (743 the Antumbra Threshold is not built)")
      $game_map.setup(340)
      $game_player.moveto(22, 13); $game_player.turn_up
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      self.every = [(ENV["CH13_EVERY"] || 40).to_i, 30].max
      self.auto = true
      t0 = System.uptime
      # earlier chapters' state (its bond message needs the map scene up)
      pf_choose(:ch9_teo_sable, :chase_sable) if ENV["CH13_EVIDENCE"] != "0"
      (PrismfallMaps.flags[:story_items] ||= []) << :WICKS_LETTER if ENV["CH13_LETTER"] != "0"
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
      c13_goto(340, 35, 18, 8)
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
      c13_goto(344, 20, 23, 8)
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
      c13_goto(341, 12, 16, 8)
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
