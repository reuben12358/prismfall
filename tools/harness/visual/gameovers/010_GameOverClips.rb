#===============================================================================
# The story game overs, one short clip each, in the REAL engine (dev tool; docs/gameovers/).
# Plan "go_<anything>"; GO_KEYS=homeward,orchard,... picks the clips of this run (one engine run, several clips).
# Each clip: a start close to the trigger (a chain save with the step set by hand, or a hand-built new game: the
# manifest says which), then nothing set by hand: the walk, the warning or the offer, the fatal choice made in the
# real choice box (the cursor is moved with DOWN and confirmed with USE), the game-over screen (Core 017), "Load
# last save", and the map the reload lands on. The harness's save file is deleted before each clip, so a reload can
# only land on a checkpoint the map's own events made during the clip. The slot's Ledger is cleared for the run and
# put back afterwards.
#   Frames: Captures/tap_go_<key>/f%05d.png, every GO_EVERY-th frame (default 6) on the frame-locked clock, only
#   inside the clip window. tools/harness/visual/gameovers/make_go_gif.py turns them into docs/gameovers/go_<key>.gif.
#   RESULT lines in demo.log: "RESULT <key> game over ...", "RESULT <key> ledger ...", "RESULT <key> reload ...".
#   bash tools/harness/visual/gameovers/run_clips.sh <slot a|b> <key,key,...>
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("go_")
  module GoCap
    HOLD    = (ENV["GO_HOLD"] || 100).to_i     # frames a message stays up while recording (60 = 1 s)
    FAST    = 5                                # ... and while not recording
    EVERY   = (ENV["GO_EVERY"] || 6).to_i
    MAX_SHOTS = 1800                           # three minutes of clip at most
    GO_HOLD = 200                              # frames the finished game-over screen stays up
    CHAIN   = "/home/claude/prismfall_chain"
    @picks = []; @fallback = :last; @battle = :win; @rec = nil; @shots = 0; @last_press = 0; @downs = 0; @last_down = 0
    @use_once = false; @in_go = false; @in_cmd = false; @go = nil; @rec_from = nil; @old_scene = nil
    @reloaded = false; @titled = false; @quiet = true; @key = nil; @log_msgs = true; @after = 0
    @probing = false; @second_go = false; @probe_box = nil; @probe_pick = nil; @all_picks = []; @press_running = false
    class << self
      attr_accessor :went_on, :use_frame, :first_go, :battle_on_rec
      attr_accessor :warned                          # the WARNING boxes (pf_warn) seen before this game over
      attr_accessor :cmd_open
      attr_accessor :probing, :second_go, :probe_box, :probe_pick, :all_picks, :press_running
      attr_accessor :picks, :fallback, :battle, :rec, :shots, :last_press, :downs, :last_down, :use_once, :in_go,
                    :in_cmd, :go, :rec_from, :old_scene, :reloaded, :titled, :quiet, :key, :log_msgs, :after, :cut_battles

      def recording?; return !@rec.nil?; end

      def reset(key)
        @key = key; @picks = []; @fallback = :last; @battle = :win; @go = nil; @rec_from = nil; @warned = []; @battle_on_rec = nil
        @reloaded = false; @titled = false; @downs = 0; @use_once = false; @in_go = false; @in_cmd = false; @after = 0
        @probing = false; @second_go = false; @probe_box = nil; @probe_pick = nil; @all_picks = []; @press_running = false
        @went_on = nil; @cmd_open = nil
        @cut_battles = false
      end

      def rec_start
        return if @rec
        @rec = "#{DemoRun::ROOT}/tap_go_#{@key}"
        Dir.mkdir(DemoRun::ROOT) if !Dir.exist?(DemoRun::ROOT)
        Dir.mkdir(@rec) if !Dir.exist?(@rec)
        @shots = 0
        @rec_from = nil                              # once: a reload that replays the same line must not start the clip over
        if @battle_on_rec                            # the fights on the way there are won; this one is played
          @battle = @battle_on_rec
          @battle_on_rec = nil
        end
        @last_press = DemoRun.frame
        DemoRun.log("rec on (#{@key}) at frame #{DemoRun.frame}")
      end

      def rec_stop
        DemoRun.log("rec off (#{@key}): #{@shots} frames") if @rec
        @rec = nil
      end

      # the next planned answer if this box offers it, otherwise the fallback (the last option, or the first)
      def pick_for(commands)
        if @probing
          labels = commands.map(&:to_s)
          k = labels.index { |c| @all_picks.none? { |w| c.include?(w) } } || 0
          if !@probe_box
            @probe_box = labels
            @probe_pick = labels[k]
          end
          return k
        end
        want = @picks.first
        @all_picks |= @picks
        k = want ? commands.index { |c| c.to_s.include?(want) } : nil
        if k
          @picks.shift
          return k
        end
        return (@fallback == :first) ? 0 : commands.length - 1
      end

      def on_message(text)
        t = text.to_s.gsub(/\\[a-zA-Z]+\[[^\]]*\]/, "").gsub(/[\r\n]+/, " ")
        DemoRun.log("  msg: #{t[0, 150]}") if @log_msgs
        if @go && !@reloaded && !@titled
          @after += 1
          # logged, not raised: raised from inside a battle it reached Essentials' error box, which waits for a click
          # nobody makes (the engine hung for the rest of the run)
          if @after == 2
            @went_on = t[0, 80]
            DemoRun.log("RESULT #{@key} WENT ON after the game-over screen without closing the map: #{t[0, 80]}")
          end
        end
        rec_start if @rec_from && !@rec && t.include?(@rec_from)
      end
    end
  end

  # the WARNING box is not a pbMessage: count it here, and it can open a clip too
  alias go_pf_warn pf_warn unless defined?(go_pf_warn)
  def pf_warn(reason, se: "GUI sel buzzer", pulse: true)
    if DemoRun.auto
      (GoCap.warned ||= []) << reason.to_s
      DemoRun.log("  WARNING box: #{reason}")
      GoCap.rec_start if GoCap.rec_from && !GoCap.rec && reason.to_s.include?(GoCap.rec_from)
    end
    return go_pf_warn(reason, se: se, pulse: pulse)
  end
  public :pf_warn

  alias go_pbMessage pbMessage unless defined?(go_pbMessage)
  def pbMessage(message, commands = nil, cmdIfCancel = 0, skin = nil, defaultCmd = 0, &block)
    GoCap.on_message(message) if DemoRun.auto
    return go_pbMessage(message, commands, cmdIfCancel, skin, defaultCmd, &block)
  end
  public :pbMessage

  alias go_pbShowCommands pbShowCommands unless defined?(go_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      pick = GoCap.pick_for(commands)
      DemoRun.log("choice #{pick}: #{commands[pick]} <- #{commands.inspect}")
      slow = GoCap.recording?
      GoCap.downs = [pick - defaultCmd, 0].max
      GoCap.last_down = DemoRun.frame + (slow ? 30 : 0)
      GoCap.last_press = DemoRun.frame + (slow ? 20 : 0)
      GoCap.in_cmd = true
      ret = go_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
      GoCap.in_cmd = false
      GoCap.downs = 0
      return ret
    end
    return go_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands

  alias go_pbEventCanReachPlayer? pbEventCanReachPlayer? unless defined?(go_pbEventCanReachPlayer?)
  def pbEventCanReachPlayer?(event, player, distance)
    return false if DemoRun.auto && GoCap.quiet     # showcase clips: no trainer steps in on the way to the trigger
    return go_pbEventCanReachPlayer?(event, player, distance)
  end

  class PokemonEncounters
    alias go_encounter_triggered? encounter_triggered? unless method_defined?(:go_encounter_triggered?)
    def encounter_triggered?(*args)
      return false if DemoRun.auto && GoCap.quiet
      return go_encounter_triggered?(*args)
    end
  end

  def pbTrainerName(*_args)
    $player.name = "Wren"
    return true
  end

  class PrismfallGameOverScene
    alias go_main main unless method_defined?(:go_main)
    def main
      GoCap.in_go = true
      GoCap.second_go = true if GoCap.probing
      GoCap.go = @id
      found, total = Prismfall::Ledger.ruin_progress
      DemoRun.log("RESULT #{GoCap.key} game over: id=#{@id.inspect} title=#{@data[:title].inspect} first=#{@first_time} " \
                  "load_offered=#{@can_reload} epitaph=#{@data[:epitaph].to_s[0, 50].inspect} map=#{$game_map.map_id} " \
                  "pos=#{$game_player.x},#{$game_player.y} frame=#{DemoRun.frame}")
      DemoRun.log("RESULT #{GoCap.key} warnings before it: #{(GoCap.warned || []).length} #{(GoCap.warned || []).last.to_s[0, 60].inspect}") if !GoCap.probing
      DemoRun.log("RESULT #{GoCap.key} ledger: recorded=#{Prismfall::Ledger.game_over_found?(@id)} first=#{@first_time} " \
                  "progress=#{found}/#{total} found=#{Prismfall::Ledger.game_overs_found.inspect}")
      r = go_main
      GoCap.in_go = false
      DemoRun.log("game-over screen answered: #{r.inspect}")
      return r
    end

    alias go_draw_options draw_options unless method_defined?(:go_draw_options)
    def draw_options(bmp, index, options)
      GoCap.last_press = DemoRun.frame
      go_draw_options(bmp, index, options)
    end
  end

  module Graphics
    @go_tick = 0
    class << self
      alias go_update update unless method_defined?(:go_update)
      def update
        go_update
        @go_tick += 1
        @go_battle = ($game_temp && $game_temp.in_battle) ? @go_battle.to_i + 1 : 0
        # MAX_SHOTS: a clip that hangs must not fill the disk (a stuck Live Wire wrote 1.4 GB of one battle screen)
        if GoCap.rec && DemoRun.frame % GoCap::EVERY == 0 && !(GoCap.cut_battles && @go_battle > 90) && GoCap.shots < GoCap::MAX_SHOTS
          Graphics.screenshot(format("%s/f%05d.png", GoCap.rec, GoCap.shots))
          GoCap.shots += 1
        end
        return if @go_tick % 1500 != 0 || !DemoRun.started
        it = $game_system.map_interpreter
        DemoRun.log("tick #{@go_tick} #{GoCap.key} map=#{$game_map&.map_id} pos=#{$game_player&.x},#{$game_player&.y} run=#{it.running?} " \
                    "ev=#{it.instance_variable_get(:@event_id)} idx=#{it.instance_variable_get(:@index)} msg=#{$game_temp.message_window_showing} " \
                    "battle=#{$game_temp.in_battle} forcing=#{$game_player.move_route_forcing} rec=#{GoCap.shots}") rescue nil
      end
    end
  end

  # dev: say what a battle-loop error really was (Essentials' own printer can fail on its message)
  alias go_pbPrintException pbPrintException unless defined?(go_pbPrintException)
  def pbPrintException(e)
    DemoRun.log("PRINTED EXCEPTION #{e.class}: #{e.message.to_s.inspect[0, 700]}\n  " + (e.backtrace || []).first(14).join("\n  ")) rescue nil
    go_pbPrintException(e)
  end

  module Input
    class << self
      alias go_trigger? trigger? unless method_defined?(:go_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto
          if GoCap.use_once
            # the press lasts one whole frame, as a key does: a map's parallel event that polls USE (the Center
            # lounges) used to take a one-call press before Scene_Map saw it, and the bench never answered
            GoCap.use_frame ||= Graphics.frame_count
            if Graphics.frame_count == GoCap.use_frame
              GoCap.last_press = DemoRun.frame
              return true
            end
            GoCap.use_once = false
            GoCap.use_frame = nil
          end
          talking = GoCap.in_go || GoCap.in_cmd || ($game_temp && ($game_temp.message_window_showing || $game_temp.in_battle))
          talking ||= GoCap.press_running && $game_system && $game_system.map_interpreter.running?   # a movie's own captions
          return false if !talking
          if GoCap.downs > 0
            # A battle choice whose message is longer than its box: the box waits for a key before the list under it
            # takes the cursor, and no key came while the cursor was still to move (Live Wire's prompt hung there).
            # After four seconds of that, the key the box is waiting for.
            return false unless GoCap.in_cmd && GoCap.cmd_open && DemoRun.frame - GoCap.cmd_open > 160 &&
                                DemoRun.frame - GoCap.last_press >= 80
            GoCap.last_press = DemoRun.frame
            DemoRun.log("  (USE for the choice's own message box; the cursor still has #{GoCap.downs} to go)")
            return true
          end
          gap = GoCap.in_go ? GoCap::GO_HOLD : (GoCap.recording? ? GoCap::HOLD : GoCap::FAST)
          return false if DemoRun.frame - GoCap.last_press < gap
          GoCap.last_press = DemoRun.frame
          return true
        end
        # EBDX's battle choice list (ChoiceWindowEBDX) moves on trigger?, not repeat?: the cursor never moved, and Live
        # Wire's prompt was answered "Hold the line." Same press, same pacing, as the repeat? below.
        if button == Input::DOWN && DemoRun.auto && GoCap.downs > 0 && GoCap.cmd_open
          gap = GoCap.recording? ? 26 : 3
          return false if DemoRun.frame - GoCap.last_down < gap
          GoCap.downs -= 1
          GoCap.last_down = DemoRun.frame
          GoCap.last_press = DemoRun.frame - (GoCap.recording? ? GoCap::HOLD - 50 : 0)
          return true
        end
        return go_trigger?(button)
      end

      alias go_repeat? repeat? unless method_defined?(:go_repeat?)
      def repeat?(button)
        if button == Input::DOWN && DemoRun.auto && GoCap.downs > 0
          gap = GoCap.recording? ? 26 : 3
          return false if DemoRun.frame - GoCap.last_down < gap
          GoCap.downs -= 1
          GoCap.last_down = DemoRun.frame
          GoCap.last_press = DemoRun.frame - (GoCap.recording? ? GoCap::HOLD - 50 : 0)   # then about a second on the answer
          return true
        end
        return go_repeat?(button)
      end
    end
  end

  class Battle
    alias go_pbCommandPhase pbCommandPhase unless method_defined?(:go_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto && GoCap.battle == :play_then_lose && @turnCount < 2
        return go_pbCommandPhase
      end
      if DemoRun.auto && GoCap.battle != :play
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}" }
        DemoRun.log("battle vs #{names.empty? ? pbParty(1).map(&:species).inspect : names.join(' + ')}: ended by the harness (#{GoCap.battle})")
        20.times { @scene.pbUpdate rescue Graphics.update }
        @decision = (GoCap.battle == :win) ? 1 : 2
        return
      end
      go_pbCommandPhase
    end
  end

  class Battle::Scene
    alias go_scene_pbShowCommands pbShowCommands unless method_defined?(:go_scene_pbShowCommands)   # not go_pbShowCommands: that is the map's (above)
    def pbShowCommands(msg, commands, defaultValue)
      if DemoRun.auto && commands && commands.length > 1
        GoCap.on_message(msg)
        pick = GoCap.pick_for(commands)
        DemoRun.log("battle choice #{pick}: #{commands[pick]} <- #{commands.inspect}")
        GoCap.downs = pick
        GoCap.last_down = DemoRun.frame + 60
        GoCap.last_press = DemoRun.frame + 40
        GoCap.in_cmd = true
        GoCap.cmd_open = DemoRun.frame
        ret = go_scene_pbShowCommands(msg, commands, defaultValue)
        GoCap.in_cmd = false
        GoCap.cmd_open = nil
        DemoRun.log("battle choice answered: #{ret.inspect}")
        GoCap.downs = 0
        return ret
      end
      return go_scene_pbShowCommands(msg, commands, defaultValue)
    end
  end

  class << DemoRun
    G_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    #--- one frame; a game over that closed the map is finished here the way Main would (Core 017's pbCallTitle) ----
    def g_step
      Graphics.update; Input.update
      if $scene.is_a?(Scene_DemoRun)
        g_closed
        return
      end
      GoCap.old_scene = $scene if $scene.is_a?(Scene_Map)
      # After "Load last save" the checkpoint's own script command runs again (it saves and says "Progress saved.") and
      # waits for a key nobody presses: the first clip recorded 11,000 frames of that box. The clip ends on the reloaded
      # map as drawn; nothing runs on.
      return if GoCap.reloaded && !GoCap.probing
      # "Return to title" with no save: the real game is on its title screen. The map scene made for the next clip has
      # no spritesets yet, and updating it raised (add_tileset for nil) before the RESULT line was written.
      return if GoCap.titled
      $scene.update
    end

    def g_closed
      nxt = demo_autorun_pbCallTitle            # Core 017's: the reload scene after "Load last save", else the title
      (GoCap.old_scene.dispose if GoCap.old_scene) rescue nil
      GoCap.old_scene = nil
      if nxt.is_a?(PrismfallReloadScene)
        self.auto = false                       # nothing is pressed after the reload: the clip ends on the checkpoint
        nxt.main
        g_names
        $scene.createSpritesets
        Graphics.transition(20)
        GoCap.reloaded = true
      else
        GoCap.titled = true
        self.auto = false
        $scene = Scene_Map.new                  # no save to load: the real game is on its title screen now
        Graphics.transition(0)
      end
    end

    def g_run(limit, min = 30)
      f = 0
      loop do
        g_step
        f += 1
        break if f > limit || GoCap.titled
        break if f > min && yield
      end
      return f
    end

    def g_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting) || $game_player.instance_variable_get(:@bumping)
    end

    def g_idle?; return !g_busy?; end
    def g_settle(limit = 20000, min = 20); return g_run(limit, min) { g_idle? }; end
    def g_ev(name); return $game_map.events.values.find { |e| e.name == name }; end
    def g_over?; return GoCap.reloaded || GoCap.titled || GoCap.went_on; end

    def g_names
      @g_ids ||= { "S" => {}, "V" => {} }
      File.foreach("Data/system_prismfall.txt") do |l|
        next if l.start_with?("#")
        kind, id, name = l.chomp.split("\t", 3)
        next if !name
        @g_ids[kind][name] = id.to_i
        list = (kind == "S") ? $data_system.switches : $data_system.variables
        list[id.to_i] = name if list[id.to_i].to_s.empty?
      end
    rescue StandardError => e
      log("names: #{e.message}")
    end

    def g_sw(name, on = true); $game_switches[name.is_a?(Integer) ? name : @g_ids["S"].fetch(name)] = on; end
    def g_var(name, v); $game_variables[name.is_a?(Integer) ? name : @g_ids["V"].fetch(name)] = v; end
    def g_v(name); return $game_variables[@g_ids["V"].fetch(name)]; end

    #--- starts ------------------------------------------------------------------------------------------------
    def g_dispose
      ($scene.dispose if $scene.is_a?(Scene_Map) && $scene.instance_variable_get(:@spritesetGlobal)) rescue nil
      GoCap.old_scene = nil
      # $game_temp outlives Game.start_new / Game.load: a clip that ended mid-message (a timeout) left its flags set,
      # and the next clip's first text command then waited for ever on a box that was not there (Sweet Tooth)
      if $game_temp
        $game_temp.message_window_showing = false
        $game_temp.in_battle = false
        $game_temp.in_menu = false
        $game_temp.title_screen_calling = false
      end
      (Prismfall::GameOver.pending_reload = false) rescue nil
    end

    def g_place(map, x, y, dir)
      $game_map.setup(map)
      $game_player.moveto(x, y)
      $game_player.instance_variable_set(:@direction, dir)
      $game_map.need_refresh = true
      $PokemonSystem.textspeed = 3
      $PokemonSystem.battlescene = 1
      $PokemonSystem.runstyle = 1
      $player.has_running_shoes = true
      $scene.createSpritesets
      Graphics.transition(0)
      self.auto = true
    end

    # a new game, the state set by hand in the block, then the map
    def g_new(map, x, y, dir, level: 40, badges: 0)
      g_dispose
      SaveData.mark_values_as_unloaded                            # as Scene_Map does on the way to the title: without it a
      Game.start_new                                              # new game keeps the last clip's loaded switches and flags
      g_names
      pbChangePlayer(1)
      $player.name = "Wren"
      Prismfall.record_starter(:CHARMANDER) rescue nil
      $player.party = [DemoRun.mon(:SWAMPERT, level, [:SURF, :EARTHQUAKE, :ICEBEAM, :PROTECT]),
                       DemoRun.mon(:GARDEVOIR, level, [:PSYCHIC, :MOONBLAST, :THUNDERBOLT, :PROTECT])]
      badges.times { |i| $player.badges[i] = true }
      yield if block_given?
      x, y, dir = g_spot(map, x, y) if x.is_a?(String)          # "event name", steps away
      g_place(map, x, y, dir)
      log("RESULT #{GoCap.key} start: HAND-BUILT new game on #{map} at #{x},#{y}")
    end

    # Where a hand-built clip begins: a walkable tile with nothing on it, `dist` steps on foot from the named event,
    # found on the map itself (so a re-dressed room moves the start with it). [x, y, facing].
    def g_spot(map, name, dist)
      m = Game_Map.new
      m.setup(map)
      ev = m.events.values.find { |e| e.name == name }
      raise "no event #{name.inspect} on map #{map}" if !ev
      solid = lambda { |x, y| m.events.values.any? { |e| e.at_coordinate?(x, y) && !e.through && e.character_name != "" } }
      touchy = lambda { |x, y| m.events.values.any? { |e| e.at_coordinate?(x, y) && [1, 2, 3].include?(e.trigger) } }
      seen = { [ev.x, ev.y] => 0 }
      q = [[ev.x, ev.y]]
      best = nil
      until q.empty?
        cx, cy = q.shift
        n = seen[[cx, cy]]
        best = [cx, cy] if n >= 1 && !touchy.call(cx, cy) && (best.nil? || n > seen[best])
        next if n >= dist
        [[0, 1, 2], [-1, 0, 4], [1, 0, 6], [0, -1, 8]].each do |dx, dy, d|
          nx, ny = cx + dx, cy + dy
          next if !m.valid?(nx, ny) || seen[[nx, ny]] || solid.call(nx, ny)
          next if !m.passable?(nx, ny, 10 - d)
          next if n > 0 && !m.passable?(cx, cy, d)
          seen[[nx, ny]] = n + 1
          q << [nx, ny]
        end
      end
      raise "no free tile within #{dist} steps of #{name.inspect} on map #{map}" if !best
      dx, dy = ev.x - best[0], ev.y - best[1]
      dir = (dx.abs > dy.abs) ? ((dx > 0) ? 6 : 4) : ((dy > 0) ? 2 : 8)
      return [best[0], best[1], dir]
    end

    # a chain save (a real walk's end state), the step set by hand in the block, then the map
    def g_load(save, map, x, y, dir)
      path = "#{GoCap::CHAIN}/#{save}.rxdata"
      raise "no chain save #{path}" if !File.exist?(path)
      g_dispose
      SaveData.mark_values_as_unloaded
      Game.load(SaveData.read_from_file(path))
      g_names
      was = "#{$game_map.map_id} #{$game_player.x},#{$game_player.y}"
      yield if block_given?
      map, x, y, dir = $game_map.map_id, $game_player.x, $game_player.y, $game_player.direction if map.nil?
      g_place(map, x, y, dir)
      log("RESULT #{GoCap.key} start: chain save #{save} (it ends on #{was}; badges #{$player.badge_count}, party " \
          "#{$player.party.map { |pk| "#{pk.species}#{pk.level}" }.join(',')}), then set by hand: on #{map} at #{x},#{y}")
    end

    #--- walking ---------------------------------------------------------------------------------------------------
    def g_blocked(tx, ty)
      b = {}
      $game_map.events.each_value do |e|
        next if e.x == tx && e.y == ty
        next if e.through && ![1, 2].include?(e.trigger)
        b[[e.x, e.y]] = true if e.character_name.to_s != "" || [1, 2].include?(e.trigger)
      end
      return b
    end

    # steps to (tx, ty) itself (exact) or to a tile next to it, and the facing there; nil = no way
    def g_path(tx, ty, exact)
      blocked = g_blocked(tx, ty)
      goal = {}
      if exact
        goal[[tx, ty]] = 0
      else
        G_DIRS.each { |d, (dx, dy)| goal[[tx - dx, ty - dy]] ||= d }
      end
      start = [$game_player.x, $game_player.y]
      return [[], goal[start]] if goal.key?(start)
      prev = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        G_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if prev.key?(n) || !$game_map.valid?(n[0], n[1]) || blocked[n]
          next if !exact && n == [tx, ty]
          next if !$game_player.can_move_from_coordinate?(c[0], c[1], d)
          prev[n] = [c, d]
          next q << n if !goal.key?(n)
          dirs = []
          k = n
          while prev[k]
            k, dd = prev[k]
            dirs.unshift(dd)
          end
          return [dirs, goal[n]]
        end
      end
      return nil
    end

    # walk there; how = :use (face it and press USE; an event you can stand on is used from its own tile),
    # :touch (walk onto it), :stand (walk onto it, nothing expected). -> true when something started (or arrived)
    def g_go(tx, ty, how = :use, limit = 9000)
      ev = $game_map.events.values.find { |e| e.x == tx && e.y == ty }
      exact = (how != :use) || (ev && ev.over_trigger?)
      map0 = $game_map.map_id
      f = 0; tries = 0
      loop do
        f += g_run(900, 1) { g_idle? }
        return false if f > limit || g_over?
        return true if $game_map.map_id != map0
        plan = g_path(tx, ty, exact)
        bump = false
        if plan.nil? && how == :touch            # a touch event on a tile you can't stand on (a rail): walk into it
          plan = g_path(tx, ty, false)
          bump = !plan.nil?
        end
        if plan.nil?
          tries += 1
          if tries > 12
            log("no way to #{tx},#{ty} from #{$game_player.x},#{$game_player.y} on #{$game_map.map_id}")
            return false
          end
          f += g_run(30, 30) { true }
          next
        end
        dirs, face = plan
        ok = true
        dirs.each_with_index do |d, i|
          x0, y0 = $game_player.x, $game_player.y
          $game_player.move_generic(d)
          f += g_run(900, 1) { !$game_player.moving? }
          last = (i == dirs.length - 1)
          f += g_run(900, 1) { g_idle? } if !(last && exact && !bump)
          return true if $game_map.map_id != map0 || g_over?
          if $game_player.x == x0 && $game_player.y == y0
            log("g_go #{tx},#{ty}: step #{d} from #{x0},#{y0} did not move (try #{tries + 1}; plan #{dirs.inspect} face #{face.inspect})") if tries < 2
            ok = false
            break
          end
          if !last && $game_system.map_interpreter.running?      # something on the way spoke: let it finish, plan again
            ok = false
            break
          end
        end
        if !ok
          tries += 1
          if tries > 12
            log("g_go #{tx},#{ty}: gave up at #{$game_player.x},#{$game_player.y} on #{$game_map.map_id}")
            return false
          end
          next
        end
        if how == :use
          if exact
            f += g_run(900, 1) { g_idle? }
          else
            $game_player.turn_generic(face)
            g_run(8, 8) { true }
          end
          GoCap.use_once = true
          f += g_run(90, 3) { $game_system.map_interpreter.running? || $game_temp.message_window_showing }
          GoCap.use_once = false
          GoCap.use_frame = nil
          return $game_system.map_interpreter.running? || $game_temp.message_window_showing
        end
        $game_player.move_generic(face) if bump
        g_run(20, 3) { g_busy? }
        return true
      end
    end

    # the real exits of this map that lead to `target`, nearest first
    def g_travel(target, limit = 20000)
      from = $game_map.map_id
      ws = $game_map.events.values.select do |e|
        list = (e.list rescue nil)
        next false if !list
        list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == target) ||
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{target}\b/)
        end
      end
      ws = ws.sort_by { |e| (e.x - $game_player.x).abs + (e.y - $game_player.y).abs }
      ws.each do |e|
        g_go(e.x, e.y, (e.trigger == 0) ? :use : :touch, limit)
        g_run(900, 5) { $game_map.map_id != from && !$game_temp.player_transferring }
        break if $game_map.map_id != from
      end
      ok = ($game_map.map_id == target)
      log("RESULT #{GoCap.key} walk #{from} -> #{target}: ok=#{ok} exits=#{ws.length} #{g_state}")
      return ok
    end

    def g_face_use(dir)
      $game_player.turn_generic(dir)
      g_run(8, 8) { true }
      GoCap.use_once = true
      g_run(90, 3) { $game_system.map_interpreter.running? || $game_temp.message_window_showing }
      GoCap.use_once = false
      GoCap.use_frame = nil
      return $game_system.map_interpreter.running? || $game_temp.message_window_showing
    end

    #--- a clip -------------------------------------------------------------------------------------------------
    def g_clip(key)
      GoCap.reset(key)
      File.delete(SaveData::FILE_PATH) if File.exist?(SaveData::FILE_PATH)
      log("CLIP #{key} begins (save file cleared: #{!SaveData.exists?})")
      @g_t0 = DemoRun.frame
      begin
        send(:"go_#{key}")
      rescue Exception => e
        raise if e.is_a?(SystemExit)
        log("RESULT #{key} EXCEPTION #{e.class}: #{e.message.to_s[0, 300]} #{(e.respond_to?(:event_message) ? e.event_message.to_s : "")[0, 2400].gsub(/[\r\n]+/, " | ")}\n  " + (e.backtrace || []).first(8).join("\n  "))
        $game_temp.title_screen_calling = false rescue nil
        Prismfall::GameOver.pending_reload = false
        $game_temp.in_battle = false rescue nil
        $game_temp.message_window_showing = false rescue nil
        $scene = Scene_Map.new if !$scene.is_a?(Scene_Map)
        (Graphics.transition(0)) rescue nil
      end
      GoCap.rec_stop
      self.auto = false
      log("CLIP #{key} ends: #{GoCap.shots} frames, #{DemoRun.frame - @g_t0} engine frames")
    end

    # after the fatal choice: the screen, the answer, the reload; then the RESULT lines the manifest is written from
    def g_finish(id, limit = 6000)
      key = GoCap.key
      f = g_run(limit, 5) { g_over? }
      if !GoCap.go
        log("RESULT #{key} NO GAME OVER after #{f} frames: map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} " \
            "run=#{$game_system.map_interpreter.running?} msg=#{$game_temp.message_window_showing}")
        return false
      end
      if GoCap.went_on && !GoCap.reloaded && !GoCap.titled
        self.auto = false
        return false
      end
      if GoCap.titled
        log("RESULT #{key} reload: NONE (no save file: only 'Return to title' was offered) go=#{GoCap.go.inspect}")
        g_run(40, 40) { false }
        return false
      end
      g_run(110, 110) { false }
      it = $game_system.map_interpreter
      log("RESULT #{key} reload: map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} go=#{GoCap.go.inspect} " \
          "expected=#{id.inspect} same=#{GoCap.go == Prismfall::Ledger.canonical_game_over(id)} " \
          "ledger=#{Prismfall::Ledger.game_over_found?(id)} event_running=#{it.running?} " \
          "(ev #{it.instance_variable_get(:@event_id)} idx #{it.instance_variable_get(:@index)}) " \
          "msg=#{$game_temp.message_window_showing} saves=#{$game_system.save_count}")
      g_probe(key) if ENV["GO_PROBE"].to_s != "0"
      return true
    end

    # After "Load last save", NOT part of the clip: play on from the reloaded save, answering the first choice with an
    # answer the clip did not plan (so not the fatal one), and say whether the player is free or dies again at once.
    def g_probe(key)
      GoCap.rec_stop
      GoCap.first_go = GoCap.go
      GoCap.probing = true
      GoCap.fallback = :first
      GoCap.battle = :win                                        # the probe is not there to lose fights (a played loss whited it out)
      self.auto = true
      # Scene_Map#main clears this after its loop; this harness drives update itself, so the flag from the game over
      # was still set and the first probes were sent to the title on their second frame
      $game_temp.title_screen_calling = false
      f = g_run(2400, 120) { GoCap.second_go || (!$game_system.map_interpreter.running? && !$game_temp.message_window_showing) }
      it = $game_system.map_interpreter
      again = GoCap.second_go && GoCap.go == GoCap.first_go
      verdict = if again then "DEATH LOOP: the same game over again"
                elsif GoCap.second_go then "free (the probe played on, chose badly again and reached #{GoCap.go.inspect}: a different game over)"
                else (it.running? ? "still in the event after #{f} frames" : "free")
                end
      t = $game_screen.tone
      dark = (t.red <= -200 && t.green <= -200 && t.blue <= -200)
      log("RESULT #{key} after reload: #{verdict}; first choice offered=#{GoCap.probe_box.inspect} answered=#{GoCap.probe_pick.inspect} " \
          "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} frames=#{f} " \
          "screen=#{dark ? 'BLACK' : 'lit'} tone=#{t.red.round},#{t.green.round},#{t.blue.round} held_black=#{PrismfallStaging.black?} " \
          "player_opacity=#{$game_player.opacity}")
    rescue StandardError => e
      log("RESULT #{key} after reload: probe error #{e.class}: #{e.message[0, 120]}")
    ensure
      GoCap.probing = false
      self.auto = false
    end

    def g_state(extra = "")
      "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} dir=#{$game_player.direction} " \
        "run=#{$game_system.map_interpreter.running?} #{extra}"
    end

    #=== the clips =================================================================================================
    # Prologue. 109 the Dovetail: the rail (Voss, PRO_FERRY_DONE, the checkpoint), the gangway, 100: Edda asks twice.
    def go_homeward
      g_new(109, 12, 7, 8, level: 5) do
        $player.party = []
      end
      intro = g_ev("Prologue intro")
      $game_self_switches[[109, intro.id, "A"]] = true if intro   # by hand: the Prologue card and the manifest are done
      pfm_set(:dove_edda)                                        # by hand: Edda's rail scene is done
      $game_map.need_refresh = true
      g_settle(600)
      GoCap.fallback = :first
      g_go(12, 6, :touch)                                        # the rail: Voss, the Badge Case, docking, the checkpoint
      g_run(20000) { g_idle? && $game_switches[101] }
      log("RESULT homeward rail: PRO_FERRY_DONE=#{$game_switches[101]} save=#{SaveData.exists?} #{g_state}")
      g_go(9, 15, :touch)                                        # the gangway
      g_run(3000) { $game_map.map_id == 100 }
      g_run(20000) { g_idle? }                                   # 100: Docking
      lc = $game_map.events.values.find { |e| e.x == 34 && e.y == 51 }
      log("RESULT homeward docked: #{g_state} title_calling=#{$game_temp.title_screen_calling} lastcall=#{pfm?(:edda_lastcall)} " \
          "msgflag=#{$game_temp.message_window_showing} at(34,51)=#{lc ? "#{lc.name} trigger=#{lc.trigger} list=#{lc.list ? lc.list.length : 'nil'}" : 'NO EVENT'} " \
          "docking_selfA=#{(d = g_ev('Docking')) ? $game_self_switches[[100, d.id, 'A']] : '?'}")
      GoCap.picks = ["I want to go back.", "Take me back."]
      GoCap.fallback = :first
      GoCap.rec_start
      g_run(40, 40) { false }
      g_go(34, 51, :touch)                                       # Edda's last call
      g_finish(:GO_HOMEWARD)
    end

    # Ch1. 522 the Glassed Orchard: the arrival (the Veil), then Juno from inside it.
    def go_orchard
      g_new(522, 2, 37, 6, level: 6) do
        g_sw("PRO_FERRY_DONE"); g_sw(102); g_sw(103); g_sw("CH1_K1_DONE")
        g_var("STORY_ACT", 1); g_var("STORY_CHAPTER", 1)
      end
      GoCap.fallback = :first
      g_run(20000, 60) { g_idle? }                               # Orchard arrival: Juno at the Veil, you walk through
      log("RESULT orchard arrival: VEIL=#{$game_self_switches[[522, 0, 'VEIL']]} #{g_state}")
      j = g_ev("Juno")
      log("RESULT orchard juno at #{j.x},#{j.y}; counter?(3,35)=#{$game_map.counter?(3, 35) rescue '?'} passable(3,35)=#{$game_map.passable?(3, 35, 0) rescue '?'}")
      GoCap.picks = ["Take her hand."]
      GoCap.rec_start
      g_go(j.x + 1, j.y, :stand)                                 # (4, 35): in the shimmer, Juno against it at (3, 35)
      g_settle(3000)
      ok = g_face_use(4)
      log("RESULT orchard use from #{$game_player.x},#{$game_player.y} facing Juno: started=#{ok}")
      g_finish(:GO_ORCHARD, 3000)
    end

    # Ch3 (optional). 547 Thistledown Manor, the attic: Dame Rosamund's offer after the three scenes.
    def go_curtain_call
      g_new(547, 4, 11, 8, level: 16, badges: 2) do
        g_var("STORY_ACT", 1); g_var("STORY_CHAPTER", 3)
      end
      %i[manor_scene_1 manor_scene_2 manor_scene_3].each { |k| pfm_set(k) }   # by hand: the three scenes are played
      g_settle(3000)
      GoCap.picks = ["I'd love to."]
      GoCap.fallback = :last
      GoCap.rec_from = "Stay. Join the company"
      r = g_ev("Dame Rosamund")
      g_go(r.x, r.y, :use)
      g_finish(:GO_CURTAIN_CALL)
    end

    # Ch5. 952 the Plate Vault: the Shatter, the Overcharged Electivire, its bar-break prompt.
    def go_live_wire
      g_load("act1_saves/ch5c", 952, 12, 17, 8) do
        g_var("CH5_STEP", 8)                                     # by hand: the Gala and the raid are done
        # by hand: a party that can break the vault boss's first bar (the prompt is at the break), at the level cap so it
        # obeys (the chain's own pair at 45 ignored orders, lost, and woke up at home)
        cap = [(Prismfall.level_cap rescue 30).to_i, 20].max
        $player.party = [DemoRun.mon(:DONPHAN, cap, [:EARTHQUAKE, :BULLDOZE, :ROLLOUT, :PROTECT]),
                         DemoRun.mon(:GLISCOR, cap, [:EARTHQUAKE, :BULLDOZE, :AERIALACE, :PROTECT]),
                         DemoRun.mon(:SWAMPERT, cap, [:EARTHQUAKE, :MUDSHOT, :WATERFALL, :PROTECT])]
        log("RESULT live_wire party by hand: level cap #{cap}")
      end
      GoCap.battle = :play
      GoCap.picks = ["Grab the cracked Plate and run."]
      GoCap.press_running = true                                 # the Shatter's movie waits for USE with no message box
      GoCap.fallback = :first
      GoCap.rec_from = "The cracked Plate is spitting light"
      g_finish(:GO_LIVE_WIRE, 60000)
    end

    #--- Acts IV-V and the Ruin Route: Gemini's own trigger events, each a hand-built start a few steps away ----------
    # (these chapters are not in the chain yet: nothing but the trigger, the screen and the reload is claimed)
    def g_talk_clip(id, map, name, picks, fallback = :last, dist = 3)
      g_new(map, name, dist, 8, level: 70, badges: 16) { yield if block_given? }
      g_settle(2000)
      GoCap.picks = picks
      GoCap.fallback = fallback
      GoCap.rec_start
      g_run(40, 40) { false }
      ev = g_ev(name)
      g_go(ev.x, ev.y, :use)
      g_finish(id, 9000)
    end

    # Ch16. 406 the Engine Core Chamber: Zekrom freed (auto-won), then the copier: Stay, Stay, the WARNING, Stay.
    # The prompts are the real timed boxes; the cursor starts on "Go." (a timeout's answer), so each "Stay." is chosen.
    def go_overtime
      g_new(406, 10, 16, 8, level: 75, badges: 15) do
        g_var("STORY_ACT", 4); g_var("STORY_CHAPTER", 16); g_var("CH16_STEP", 5); g_sw(144)   # by hand: the blueprints are copied
      end
      g_settle(2000)
      Prismfall::TimedPrompt.answers = [[:show, "Stay.", 1.5]] * 3    # the real timed boxes, each answered on screen
      GoCap.picks = []
      GoCap.fallback = :first
      GoCap.rec_from = "CORE BREACH"
      4.times do
        break if $game_variables[137] >= 6 || $game_system.map_interpreter.running?
        $game_player.move_generic(8)
        g_run(20000, 8) { g_idle? }
      end
      g_finish(:GO_OVERTIME, 60000)
    end

    # The safe ways through the two rebuilt scenes (GO_KEYS=hold_barricade,true_oath). RESULT lines, no clip.
    # 425: walk into the gap, "Stay back.": the line stops, the bell, CH17_STEP 0 -> 1, no game over.
    def go_hold_barricade
      g_new(425, "Barricade Standoff Trigger 18", 3, 8, level: 75, badges: 16)
      g_settle(2000)
      GoCap.picks = ["Stay back."]
      GoCap.fallback = :first
      6.times do
        break if $game_variables[138] >= 1
        $game_player.move_generic(8)
        g_run(20000, 8) { g_idle? }
      end
      g_run(9000) { g_idle? && $game_variables[138] >= 1 }
      line = (1..6).map { |i| e = g_ev("Shield line #{i}"); e ? "#{e.x},#{e.y}" : "-" }.join(" ")
      log("RESULT hold_barricade: CH17_STEP=#{$game_variables[138]} warnings=#{(GoCap.warned || []).length} line at #{line} " \
          "title_calling=#{$game_temp.title_screen_calling ? true : false} ledger=#{Prismfall::Ledger.game_overs_found.inspect} #{g_state}")
    end

    # 865: the lie, the red fire, the WARNING, "Take it back.", then a true oath: S153, :ch19_oath, no game over.
    def go_true_oath
      g_new(865, "White-Flame Draco Brazier", 3, 8, level: 82, badges: 17)
      g_settle(2000)
      GoCap.picks = ["Whatever you want to hear.", "Take it back.", "I'm going to give them back."]
      GoCap.fallback = :first
      ev = g_ev("White-Flame Draco Brazier")
      g_go(ev.x, ev.y, :use)
      g_run(20000) { g_idle? && $game_switches[153] }
      log("RESULT true_oath: S153=#{$game_switches[153]} oath=#{(pf_choice(:ch19_oath) rescue nil).inspect} " \
          "warnings=#{(GoCap.warned || []).length} picks left=#{GoCap.picks.inspect} title_calling=#{$game_temp.title_screen_calling ? true : false} " \
          "ledger=#{Prismfall::Ledger.game_overs_found.inspect} #{g_state}")
    end


    # Not a game over: "She's Listening" on 294 (Ch10, 4 -> 5) with the long speech, which hangs on the PC having seen
    # Ama's eyes move in Ch7 since the cameo's recording was removed (GO_KEYS=check_listening).
    def go_check_listening
      g_new(294, "Juno Hale", 2, 8, level: 50, badges: 8) do
        g_var("STORY_ACT", 2); g_var("STORY_CHAPTER", 10); g_var("CH10_STEP", 4)
      end
      pfm_set(:ch7_ward_night, 2)                                # by hand: the Quiet Ward night of Ch7
      $game_map.need_refresh = true
      g_settle(1500)
      GoCap.picks = ["Tell her about Ama's eyes."]
      GoCap.fallback = :last
      GoCap.log_msgs = true
      j = g_ev("Juno Hale")
      ok = g_go(j.x, j.y, :use, 6000)
      g_run(20000, 5) { g_idle? && g_v("CH10_STEP") >= 5 }
      GoCap.log_msgs = false
      log("RESULT check_listening: started=#{ok} CH10_STEP=#{g_v('CH10_STEP')} picks left=#{GoCap.picks.inspect} #{g_state}")
    end

    # Not a game over: the Galarian Weezing in the chimney mouth on 811 (GO_KEYS=check_clear_air). Up the ladder, USE.
    def go_check_clear_air
      g_new(811, 54, 13, 8, level: 70, badges: 15)
      g_settle(1500)
      ok = g_go(54, 4, :use, 6000)
      g_run(6000, 5) { g_idle? }
      w = $game_map.events.values.find { |e| e.x == 54 && e.y == 4 }
      log("RESULT check_clear_air: reached=#{ok} #{g_state} event=#{w ? w.name : 'NONE'} selfA=#{w ? $game_self_switches[[811, w.id, 'A']] : '?'} " \
          "seen=#{$player.seen?(:WEEZING)} party=#{$player.party.map { |p| "#{p.species}#{p.form > 0 ? "_#{p.form}" : ''}" }.join(',')}")
    end

    # Not a game over: Ironreach's two doors (GO_KEYS=check_pit_door). Kaito's gym door (21, 35) is locked with his
    # chalk note until K4 (S122 CH9_K4_DONE) and opens into 270 after; the Iron Pit Arch (32..35, 11) leads into 263,
    # where the Conclave meets, from CH9_STEP 2. (2026-12-06 to 12-15 the arch was shut until K4 instead: a softlock at
    # the roll-call, with the gym open. See story_ch9.py.)
    def go_check_pit_door
      g_new(260, 33, 14, 8, level: 45, badges: 7)
      $game_variables[@g_ids["V"].fetch("CH9_STEP")] = 3
      $game_switches[122] = false
      $game_map.need_refresh = true
      g_settle(1500)
      tries = []
      [21].each do |x|                      # the gym door, from the forecourt below it
        g_go(x, 37, :walk, 3000)
        2.times { $game_player.move_generic(8); g_run(900, 8) { g_idle? } }
        g_run(3000, 5) { g_idle? }
        tries << "gym:#{$game_map.map_id}@#{$game_player.x},#{$game_player.y}"
      end
      gym_shut = tries.all? { |t| t.include?(":260@") }
      g_go(33, 13, :walk, 3000)             # the arch at CH9_STEP 3: into the Pit, where the Conclave is
      3.times { $game_player.move_generic(8); g_run(900, 8) { g_idle? } }
      g_run(4000, 5) { g_idle? }
      arch = "#{$game_map.map_id}@#{$game_player.x},#{$game_player.y}"
      g_new(260, 21, 37, 8, level: 45, badges: 7)
      $game_variables[@g_ids["V"].fetch("CH9_STEP")] = 5
      $game_switches[122] = true
      $game_map.need_refresh = true
      g_settle(600)
      2.times { $game_player.move_generic(8); g_run(900, 8) { g_idle? } }
      g_run(4000, 5) { g_idle? }
      log("RESULT check_pit_door: gym_shut_before_K4=#{gym_shut} [#{tries.join(' ')}] arch_at_3=#{arch} " \
          "gym_after_K4=#{$game_map.map_id}@#{$game_player.x},#{$game_player.y} #{g_state}")
    end

    # Not a game over: 420's Barons' Stair gatehouse in Chapter 17 (GO_KEYS=check_gatehouse). Reached along the top
    # row from the east, outside the first barricade's reach: it turns you back until the stair is held (S960).
    def go_check_gatehouse
      g_new(420, 74, 36, 4, level: 72, badges: 15) do
        g_var("STORY_ACT", 4); g_var("STORY_CHAPTER", 17); g_var("CH17_STEP", 0)
      end
      g_settle(1500)
      g_go(69, 36, :walk, 4000)
      $game_player.move_generic(4)
      g_run(900, 8) { g_idle? }
      g_run(3000, 5) { g_idle? }
      before = "#{$game_map.map_id}@#{$game_player.x},#{$game_player.y}"
      g_sw(960)
      $game_map.need_refresh = true
      g_settle(600)
      g_go(68, 36, :walk, 4000)
      $game_player.move_generic(8)
      g_run(900, 8) { g_idle? }
      g_run(4000, 5) { g_idle? }
      log("RESULT check_gatehouse: before_the_barricade=#{before} (turned back: #{before.start_with?('420@') && !before.end_with?('@68,36')}) " \
          "after_S960=#{$game_map.map_id}@#{$game_player.x},#{$game_player.y} #{g_state}")
    end

    # Not a game over: the Gym 1 gate on 520 (GO_KEYS=check_gym1_gate, mapgen/layouts/story_gym1_gate.py). Chapter 2 with
    # no seal: stepping into each of the four tiles of the gap in the west hedge must end one tile back, on 520. With
    # Kaito's seal the same walk goes on west toward Lacecliff Walk (527).
    def go_check_gym1_gate
      g_new(520, 6, 73, 4, level: 12, badges: 0) do
        g_var("STORY_CHAPTER", 2)
      end
      g_settle(1500)
      tries = []
      [72, 73, 74, 75].each do |y|
        g_go(3, y, :walk, 4000)
        $game_player.move_generic(4)
        g_run(900, 8) { g_idle? }
        g_run(5000, 5) { g_idle? }
        tries << "#{y}:#{$game_map.map_id}@#{$game_player.x},#{$game_player.y}"
      end
      shut = tries.all? { |t| t =~ /:520@3,/ }
      $player.badges[0] = true
      g_go(3, 73, :walk, 4000)
      3.times { $game_player.move_generic(4); g_run(900, 8) { g_idle? } }
      g_run(3000, 5) { g_idle? }
      log("RESULT check_gym1_gate: turned_back_without_seal=#{shut} [#{tries.join(' ')}] " \
          "with_seal=#{$game_map.map_id}@#{$game_player.x},#{$game_player.y} #{g_state}")
    end

    # Not a game over: "It Keeps the Rain In" on 743 (GO_KEYS=check_umbrella). Talk to the man: a wrong answer, then
    # the right one. The Hatenna event beside him must be hidden before, shown while he talks, gone once it is yours.
    def go_check_umbrella
      g_new(743, 65, 19, 8, level: 60, badges: 11)
      g_settle(1500)
      hat = $game_map.events.values.find { |e| e.name == "Umbrella Hatenna" }
      seen0 = hat ? hat.character_name : "NONE"
      GoCap.picks = ["Turn it inside out."]
      GoCap.fallback = :last
      GoCap.rec_start
      ok1 = g_go(65, 16, :use, 6000)
      g_run(6000, 5) { g_idle? }
      step1 = Prismfall::Trials.step(:AN_UMBRELLA)
      GoCap.picks = ["Open it indoors."]
      shown = false
      ok2 = g_go(65, 16, :use, 6000)
      g_run(9000, 2) { shown ||= (hat && !hat.character_name.to_s.empty?); g_idle? }
      party = $player.party.map { |pk| pk.species.to_s }.join(",")
      log("RESULT check_umbrella: reached=#{ok1}/#{ok2} hatenna_before='#{seen0}' step_after_wrong=#{step1.inspect} " \
          "shown_during=#{shown} hatenna_after='#{hat ? hat.character_name : 'NONE'}' state=#{Prismfall::Trials.state(:AN_UMBRELLA)} " \
          "S773=#{$game_switches[773]} party=#{party} boxes=#{$PokemonStorage.boxes.flat_map { |b| b.pokemon.compact }.map { |pk| pk.species.to_s }.join(',')} #{g_state}")
    end

    # Ch17. 425 the second barricade, rebuilt (it was cut for a day): walk into the gap; the courier; "Pull free."; the
    # WARNING; "Stand between them."; Renn and Bray (auto-won: it changes nothing); the surge; the rifle.
    def go_into_the_line
      g_new(425, "Barricade Standoff Trigger 18", 3, 8, level: 75, badges: 16)
      g_settle(2000)
      GoCap.picks = ["Pull free.", "Stand between them."]
      GoCap.fallback = :first
      GoCap.rec_start
      g_run(40, 40) { false }
      6.times do
        break if GoCap.go || $game_system.map_interpreter.running?
        $game_player.move_generic(8)
        g_run(600, 8) { g_idle? || $game_system.map_interpreter.running? }
      end
      g_finish(:GO_INTO_THE_LINE, 40000)
    end

    # Ch19. 865 the White-Flame Draco Brazier, rebuilt: the oath you don't mean turns the fire red; Sigrun, the WARNING;
    # "I said what I said."; the fire leaves the brazier.
    def go_liars_pyre
      g_talk_clip(:GO_LIARS_PYRE, 865, "White-Flame Draco Brazier", ["Whatever you want to hear.", "I said what I said."], :first)
    end

    # 826 Aurelia, the Gilded Throne Vault: sit; Sahar, the WARNING; sit anyway; the throne closes, the eyes, the seal.
    def go_the_throne
      g_talk_clip(:GO_THE_THRONE, 826, "The Gilded Throne (GO_THE_THRONE)", ["Sit.", "Sit anyway."])
    end

    # 440 Gloaming: the lantern-moth vendor's jar.
    def go_fair_bargain
      g_talk_clip(:GO_FAIR_BARGAIN, 440, "Lantern-Moth Vendor (GO_FAIR_BARGAIN)", ["Buy it.", "Take the jar."])
    end

    # 443, under the roots: Kestrel's last call (K7; by hand: V139 = 7).
    def go_stay_out
      g_talk_clip(:GO_STAY_OUT, 443, "Kestrel under the Roots (K7)", ["Yes."]) { $game_variables[139] = 7 }
    end

    # 487 the Sovereign's Throne Room: the audience, then the Crown a night early.
    def go_early_crown
      g_talk_clip(:GO_EARLY_CROWN, 487, "Sovereign Valen", ["Let him set it on your brow tonight.", "Yes"], :first)
    end

    # Ruin Route. 960: Archseer Dask's door.
    def go_r_welcome_behind
      g_talk_clip(:GO_R_WELCOME_BEHIND, 960, "Archseer Dask", ["Yes", "Yes"])
    end

    # Ruin Route. 963: the Gilded King's open hand.
    def go_r_kneel
      g_talk_clip(:GO_R_KNEEL, 963, "Gilded King Aurelius", ["Kneel."], :first)
    end

    # Ch6 (optional). 628 Sinkfield: the entrance checkpoint, Sahar's third warning, the glint.
    def go_sinkfield
      g_load("ch5_end", 628, 18, 28, 8) do
        g_var("STORY_ACT", 2); g_var("STORY_CHAPTER", 6)
      end
      GoCap.fallback = :first
      GoCap.rec_start
      g_run(30, 30) { false }
      g_go(18, 26, :touch)                                       # the checkpoint row: Field Notes
      g_settle(4000)
      log("RESULT sinkfield checkpoint: save=#{SaveData.exists?} S581=#{$game_switches[581]} #{g_state}")
      w = g_ev("Sahar's Third Warning")
      g_go(w.x, w.y, :use)
      g_settle(4000)
      GoCap.picks = ["Yes", "Yes", "Yes"]
      GoCap.fallback = :last
      g_go(22, 16, :use)
      g_finish(:GO_SINKFIELD)
    end

    # Ch7. 220 Mirefen: the third offer, "the pink", on the Center steps.
    def go_sweet_tooth
      # A hand-built new game, not the chain save ch6_end: that save was written inside Chapter 6's last scene (the
      # interpreter mid-message), and loaded onto another map its interpreter never starts another event.
      g_new(220, 8, 16, 2, level: 36, badges: 5) do
        g_var("STORY_ACT", 2); g_var("STORY_CHAPTER", 7)
        g_var("CH7_STEP", 4); g_var("SWEETROT_TAKEN", 2); g_sw(118); g_sw(119)   # by hand: offers 1 and 2 taken
        (pf_choose(:ch7_ledger, :reassure) rescue nil)
        # by hand, with the two offers: offer 2's own walkway scene has played (its self switch). Without it that scene
        # started on arrival and the clip never reached the Center steps.
        # The event's id is read from the map by name: it was 42 until Gemini added the noodle-supper events to 220
        # (0c9a7be3) and it became 44, and a number typed here sent this clip into a RuntimeError.
        o2_id = (load_data("Data/Map220.rxdata").events.values.find { |e| e.name == "Offer 2 (walkway)" }&.id)
        raise "220 has no event named 'Offer 2 (walkway)'" if !o2_id
        $game_self_switches[[220, o2_id, "A"]] = true
      end
      g_settle(4000)
      GoCap.picks = ["Take it.", "Take it."]
      GoCap.fallback = :last
      GoCap.rec_start
      g_run(30, 30) { false }
      g_go(10, 17, :use)
      g_finish(:GO_SWEET_TOOTH)
    end

    # Ch8. 255 the Tap Chamber: the Caldera Crisis; the Hammer's detonator after the double battle.
    def go_let_them_listen
      g_load("ch7_end", 255, 13, 18, 8) do
        g_var("CH8_STEP", 5); g_var("STORY_CHAPTER", 8)          # by hand: the trials and the Hammers' warning are done
      end
      GoCap.picks = ["(Take the detonator.)", "(Turn the key.)"]
      GoCap.fallback = :first
      GoCap.rec_from = "You saw the Lowlight"
      g_finish(:GO_LET_THEM_LISTEN, 40000)
    end

    # Ch9. 265 the Old Aurel Shafts: "Somewhere Useful" (Teo), then Sable, who only asks the Hollow's friends.
    def go_pull_the_nail
      g_load("ch9_mid_gym", 265, 15, 21, 8) do
        g_var("CH9_STEP", 6)                                     # by hand: the gym door at 6
        d = 4 - pf_standing(:HOLLOW).to_i
        pf_standing_add(:HOLLOW, d) if d > 0                     # by hand: Hollow Standing 4 (the offer's condition)
      end
      log("RESULT pull_the_nail standing: HOLLOW=#{pf_standing(:HOLLOW)} CH9_STEP=#{g_v('CH9_STEP')}")
      GoCap.picks = ["Take it.", "Take it."]
      GoCap.fallback = :first
      GoCap.rec_from = "The reliquary's warded"
      g_finish(:GO_PULL_THE_NAIL, 40000)
    end

    # Ch10. 294 -> 708 the Bride Grove: the Veil (the checkpoint), the root path, the Ogre, Juno, the Loyal Three.
    def go_loyal
      g_load("ch10_mid_grove", nil, 0, 0, 0)
      GoCap.fallback = :first
      g_settle(4000)
      g_travel(708)
      g_run(20000, 60) { g_idle? && g_v("CH10_STEP") >= 6 }      # the Veil: 5 -> 6
      log("RESULT loyal veil: CH10_STEP=#{g_v('CH10_STEP')} save=#{SaveData.exists?} #{g_state}")
      (1..6).each do |i|
        e = g_ev("Root-Node #{i}")
        next if !e
        g_go(e.x, e.y, :use, 20000)
        g_settle(9000)
      end
      if !$game_switches[845]
        $game_switches[845] = true; $game_map.need_refresh = true
        log("RESULT loyal BY HAND: the root path (S845) was not opened by the walk")
      end
      g_go(28, 35, :touch, 20000)
      g_settle(9000)
      if !pfm?(:ch10_ogre_met)
        pfm_set(:ch10_ogre_met)
        log("RESULT loyal BY HAND: :ch10_ogre_met")
      end
      GoCap.picks = ["Stand with the Three.", "Stand with them."]
      GoCap.rec_from = "It's them. It's the Loyal Three."
      j = g_ev("Juno (Bride Tree)")
      g_go(j.x, j.y, :use, 20000)
      g_finish(:GO_LOYAL, 40000)
    end

    # Ch11. 301 the Center's bench at 4 (the checkpoint), then the Thaw night plays by itself: 300, 309, 300 ...
    def g_thaw(picks)
      g_load("ch11_mid_rimeholt", 301, 7, 8, 8) do
        g_var("CH11_STEP", 4); $player.badges[9] = true          # by hand: Gym 10 (Anja) is won
      end
      GoCap.fallback = :first
      g_settle(9000)
      log("RESULT #{GoCap.key} at the Center: CH11_STEP=#{g_v('CH11_STEP')} #{g_state}")
      GoCap.picks = picks
      g_go(3, 11, :use, 9000)                                    # "Rest here tonight.": the night, the checkpoint
      log("RESULT #{GoCap.key} at the bench: #{g_state} picks left=#{GoCap.picks.inspect}")
    end

    def go_thin_ice
      g_thaw(["Rest here tonight.", "Go back for it.", "Go in."])
      GoCap.rec_from = "The core! The data core"
      g_finish(:GO_THIN_ICE, 60000)
    end

    def go_weather
      g_thaw(["Rest here tonight.", "Pull Tage off the platform", "Fight it now.", "Fight it."])
      GoCap.rec_from = "That's not a Pokémon, that's WEATHER"
      GoCap.cut_battles = true
      GoCap.battle_on_rec = :play_then_lose                      # the Directorate pair on the way is won; Kyogre is not
      g_finish(:GO_WEATHER, 90000)
    end

    # Interlude III (as Kestrel). 321 the bench at CH12_STEP 8 (the checkpoint), 983 Voss's office: the drawer.
    def go_fine_print
      g_new(321, 7, 8, 8, level: 58, badges: 11) do
        g_var("STORY_ACT", 3); g_var("STORY_CHAPTER", 12); g_var("CH12_STEP", 8); g_var(114, 2)
        [131, 132, 133].each { |sw| g_sw(sw) }
      end
      GoCap.fallback = :first
      g_settle(9000)
      (pf_choose(:ch12_letter, :send) rescue nil)
      g_go(3, 11, :use, 9000)                                    # the bench: the checkpoint, the swap, the office
      g_run(9000) { $game_map.map_id == 983 && g_idle? }
      log("RESULT fine_print office: V119=#{$game_variables[119]} charset=#{$game_player.character_name} save=#{SaveData.exists?} #{g_state}")
      g_go(10, 7, :use, 9000)                                    # Voss across the desk: the folder, the contract, he steps out
      g_run(20000) { g_idle? && pfm?(:il3_out) }
      log("RESULT fine_print voss out: #{pfm?(:il3_out)} contract=#{pfm?(:il3_contract)} #{g_state}")
      GoCap.picks = ["Open it."]
      GoCap.rec_start
      g_run(40, 40) { false }
      g_go(8, 7, :use, 6000)
      g_finish(:GO_FINE_PRINT, 20000)
    end

    # Ch13. 742 the Mirror Mere (Dask's one rule, the checkpoint) -> 743 the Threshold: Juno's voice behind you.
    def go_looking_back
      g_load("ch12_end", 742, 33, 14, 8) do
        g_var("STORY_CHAPTER", 13); g_var("CH13_STEP", 1)        # by hand: the Scar and the Looking-Glass Wood are walked
      end
      GoCap.fallback = :last
      g_run(60, 60) { false }
      g_go(33, 13, :stand)
      g_run(30000, 60) { g_idle? && g_v("CH13_STEP") >= 2 }      # "Behind, Welcome": the rule, twice
      log("RESULT looking_back mere: CH13_STEP=#{g_v('CH13_STEP')} save=#{SaveData.exists?} #{g_state}")
      g_travel(743)
      g_settle(3000)
      g_go(38, 27, :stand, 20000)
      GoCap.picks = ["Look back.", "Yes."]
      GoCap.rec_start
      g_go(38, 22, :stand, 9000)
      g_finish(:GO_LOOKING_BACK, 30000)
    end

    # Ch14. 363 the Lift Galleries: the raid; Dr Quent's "painless" examination.
    def go_willing
      g_new(363, 7, 29, 8, level: 63, badges: 13) do
        g_var("STORY_ACT", 4); g_var("STORY_CHAPTER", 14); g_var("CH13_STEP", 10); g_var(115, 2)
        g_var("CH14_STEP", 9); g_sw(138)                         # by hand: the Ring-Day and the badge case are done
      end
      (pf_choose(:ch14_telemetry, :sabotage) rescue nil)
      (pf_choose(:ch13_fault, :rowan) rescue nil)
      (pfm_item(:SPLITTER_CASING, 1, "Splitter Casing") rescue nil)
      GoCap.picks = ["Let him look.", "Stay seated."]
      GoCap.fallback = :last
      GoCap.rec_from = "You must be the young person"
      g_finish(:GO_WILLING, 40000)
    end

    # the same offer, "Get up.": the fight against Kemp and Sayle. Won (GO_KEYS=willing_up): no game over, Quent leaves.
    # Lost (GO_KEYS=willing_down): the same card.
    def go_willing_up;   willing_fight(:win);  end
    def go_willing_down; willing_fight(:lose); end

    def willing_fight(how)
      g_new(363, 7, 29, 8, level: 63, badges: 13) do
        g_var("STORY_ACT", 4); g_var("STORY_CHAPTER", 14); g_var("CH13_STEP", 10); g_var(115, 2)
        g_var("CH14_STEP", 9); g_sw(138)
      end
      (pf_choose(:ch14_telemetry, :sabotage) rescue nil)
      (pf_choose(:ch13_fault, :rowan) rescue nil)
      (pfm_item(:SPLITTER_CASING, 1, "Splitter Casing") rescue nil)
      GoCap.picks = ["Let him look.", "Get up."]
      GoCap.fallback = :last
      GoCap.battle = how
      f = g_run(40000, 5) { g_over? || (g_idle? && GoCap.picks.empty?) }
      q = g_ev("Doctor Percival Quent")
      log("RESULT #{GoCap.key}: battle=#{how} game_over=#{GoCap.go.inspect} warnings=#{(GoCap.warned || []).length} picks left=#{GoCap.picks.inspect} " \
          "quent opacity=#{q ? q.opacity : '?'} frames=#{f} #{g_state}")
    end

    # Ch15. 391 the Living Nave: CE-1 (5 -> 6, the checkpoint), then the echo still singing in the Choir loft.
    def go_echo
      g_new(391, 14, 10, 8, level: 66, badges: 14) do
        g_var("STORY_ACT", 4); g_var("STORY_CHAPTER", 15); g_var("CH13_STEP", 10); g_var(115, 2)
        g_var("CH14_STEP", 13); g_var(109, 2); [138, 139, 140].each { |sw| g_sw(sw) }
        g_var("CH15_STEP", 5)                                    # by hand: Gravenmoor and Gym 14 are done
      end
      (pf_choose(:ch13_fault, :rowan) rescue nil); (pf_choose(:ch14_telemetry, :sabotage) rescue nil)
      (pf_choose(:ch14_marchetti, :none) rescue nil); pfm_set(:ch14_thistle_held)
      GoCap.fallback = :first
      g_run(60000, 60) { g_idle? && g_v("CH15_STEP") >= 6 }      # CE-1 "AF 290, Through Her Eyes"
      log("RESULT echo after CE-1: CH15_STEP=#{g_v('CH15_STEP')} save=#{SaveData.exists?} #{g_state}")
      loft = $game_map.events.values.find { |e| e.name.to_s.include?("GO_ECHO") }
      GoCap.picks = ["Stay.", "Stay.", "Stay."]
      GoCap.fallback = :last
      GoCap.rec_start
      g_run(30, 30) { false }
      g_go(loft.x, loft.y, :use, 9000)
      g_finish(:GO_ECHO, 30000)
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      keys = (ENV["GO_KEYS"] || ENV["DEMO_PLAN"].to_s.sub(/\Ago_/, "")).split(",").map(&:strip).reject(&:empty?)
      log("game-over clips boot ok: #{keys.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      enable_virtual_clock
      ledger = Prismfall::Ledger.path
      kept = File.exist?(ledger) ? File.binread(ledger) : nil
      Prismfall::Ledger.clear!
      log("ledger cleared for the run (#{kept ? kept.length : 0} bytes kept aside)")
      keys.each do |k|
        if !respond_to?(:"go_#{k}", true)
          log("RESULT #{k} NO PLAN")
          next
        end
        g_clip(k)
      end
      if kept
        File.binwrite(ledger, kept)
      elsif File.exist?(ledger)
        File.delete(ledger)
      end
      (Prismfall::Ledger.reload!) rescue nil
      self.auto = false
      log("done")
    end
  end
end
