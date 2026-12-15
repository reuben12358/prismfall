#===============================================================================
# One story scene's flow in the real engine, dev tool: does an event script play from its first line to its last
# without an error, a stuck interpreter or a missing actor? NOT a walk: the chapter state is set by hand (logged as
# such on every RESULT line), so it checks a scene, not the road to it. The chapter walkers (visual/chN) verify roads.
#   FLOW_SCENES=ch9_vote,ch12_broadcast   (see SCENES below)        FLOW_CHOICES=0,1,2   picks in order (default 0)
#   FLOW_SHOTS="text|text"  a screenshot (Captures/flow_N.png) as each message containing one of them opens
#   cp maps_out/Data/Map{263,745,746,608}.rxdata maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt \
#      /home/claude/run_intro/game/Data/
#   bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/flow/010_SceneFlow.rb --plan sceneflow
# RESULT lines in Captures/demo.log: every message (first 110 characters), every choice, every battle, every change of
# the watched variable, and per scene: reached / map / interpreter idle / frames.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("sceneflow")
  module FlowCap
    @choices = (ENV["FLOW_CHOICES"] || "").split(",").map(&:to_i)
    @battles = []
    @lines = 0
    class << self; attr_accessor :choices, :battles, :lines; end
    # name => start map, x, y, facing, variables set by hand, switches set by hand, the variable to watch, done at
    SCENES = {
      "ch9_vote"       => { :map => 263, :x => 20, :y => 30, :dir => 8, :vars => { 102 => 9, 130 => 6 },
                            :watch => 130, :done => 7 },
      "ch12_broadcast" => { :map => 746, :x => 16, :y => 23, :dir => 8, :vars => { 102 => 12, 133 => 5 },
                            :watch => 133, :done => 6, :then_map => 745 },
      "ch6_lowlight"   => { :map => 608, :x => 7, :y => 9, :dir => 8, :vars => { 102 => 6, 125 => 13, 126 => 0 },
                            :watch => 126, :done => 1, :talk => [["Rook (dawn)", 7, 4, 8], ["Juno (goodbye)", 2, 7, 4]] }
    }
  end

  class << DemoRun
    def fl_busy?
      return true if $game_temp.message_window_showing || $game_temp.in_battle || $game_player.moving?
      return true if $game_system.map_interpreter.running?
      return true if $game_temp.player_transferring
      return $game_map.events.values.any? { |e| e.starting || (e.instance_variable_get(:@interpreter)&.running? rescue false) }
    end

    def fl_run(limit, min = 30)
      f = 0
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        break if f > limit || (f > min && yield)
      end
      return f
    end

    def fl_put(map, x, y, dir)
      # as the cutscene harness does it (008_SceneCapture.rb): set the map up in place, not a transfer
      $game_temp.player_transferring = false
      $game_map.setup(map)
      $game_player.moveto(x, y)
      $game_player.direction = dir
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.autoplay rescue nil
      $game_map.need_refresh = true
      fl_run(40, 10) { false }
      log("RESULT on map #{$game_map.map_id} at #{$game_player.x},#{$game_player.y}")
    end

    def fl_talk(name, x, y, dir)
      ev = $game_map.events.values.find { |e| e.name == name }
      return log("RESULT talk #{name}: no such event on #{$game_map.map_id}") if !ev
      $game_player.moveto(x, y)
      $game_player.direction = dir
      fl_run(20, 5) { false }
      ev.start
      fl_run(30000, 20) { !fl_busy? }
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("scene flow boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      # a real New Game installs the switch names first (004_NewGameStart.rb); without them every page condition on a
      # switch above 100 reads false (Game_Event#switchIsOn?), so do the same here
      if defined?(PrismfallMapInstaller)
        sy = PrismfallMapInstaller.install_system
        $data_system = load_data("Data/System.rxdata")
        log("RESULT switch names installed: #{sy.inspect[0, 80]} (switches now #{$data_system.switches.length})")
      end
      Game.start_new
      $scene.createSpritesets            # what Scene_Map#main would do; the first transfer disposes them
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Wren"
      $PokemonSystem.textspeed = 2
      Prismfall.record_starter(:CHARMANDER) rescue nil
      $player.party = [Pokemon.new(:CHARIZARD, 40), Pokemon.new(:LUXRAY, 40), Pokemon.new(:GARDEVOIR, 40)]
      self.auto = true
      (ENV["FLOW_SCENES"] || "ch9_vote").split(",").each do |name|
        sc = FlowCap::SCENES[name]
        next log("RESULT #{name}: no such scene") if !sc
        sc[:vars].each { |k, v| $game_variables[k] = v }
        (sc[:switches] || {}).each { |k, v| $game_switches[k] = v }
        $player.badges = Array.new(18) { |i| i < (sc[:badges] || 8) }
        @fl_watch = sc[:watch]; @fl_seen = $game_variables[@fl_watch]
        FlowCap.lines = 0
        log("RESULT #{name}: STATE SET BY HAND #{sc[:vars].inspect} (a scene check, not a walk)")
        fl_put(sc[:map], sc[:x], sc[:y], sc[:dir])
        f = fl_run(24000, 60) { $game_variables[@fl_watch] >= sc[:done] && !fl_busy? }
        (sc[:talk] || []).each do |t|
          break if $game_variables[@fl_watch] >= sc[:done]
          log("RESULT #{name}: talk to #{t[0]}")
          f += fl_talk(*t)
        end
        f += fl_run(6000, 30) { !fl_busy? } if sc[:then_map]
        log("RESULT #{name}: watched V#{@fl_watch}=#{$game_variables[@fl_watch]} (want #{sc[:done]}) map=#{$game_map.map_id} " \
            "idle=#{!fl_busy?} lines=#{FlowCap.lines} battles=#{FlowCap.battles.length} frames=#{f}")
        FlowCap.battles.clear
      end
      log("done")
    end
  end

  module Graphics
    class << self
      alias fl_update update unless method_defined?(:fl_update)
      def update
        fl_update
        w = DemoRun.instance_variable_get(:@fl_watch)
        if w && $game_variables && $game_variables[w] != DemoRun.instance_variable_get(:@fl_seen)
          DemoRun.log("RESULT V#{w} #{DemoRun.instance_variable_get(:@fl_seen).inspect} -> #{$game_variables[w]} on map #{$game_map&.map_id}")
          DemoRun.instance_variable_set(:@fl_seen, $game_variables[w])
        end
      end
    end
  end

  module Input
    class << self
      alias fl_trigger? trigger? unless method_defined?(:fl_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto
          free = $scene.is_a?(Scene_Map) && !$game_temp.message_window_showing && !$game_temp.in_battle &&
                 !$game_system.map_interpreter.running?
          return false if free
          return DemoRun.frame % 30 == 0
        end
        return fl_trigger?(button)
      end
    end
  end

  alias fl_pbMessageDisplay pbMessageDisplay unless defined?(fl_pbMessageDisplay)
  def pbMessageDisplay(msgwindow, message, *args, &block)
    FlowCap.lines += 1
    DemoRun.log("  msg: #{message.to_s.gsub(/\\[a-z]+\[[^\]]*\]|\\[a-z]|<[^>]*>/i, '').gsub(/\s+/, ' ')[0, 110]}")
    # FLOW_SHOTS=word1|word2: one screenshot (Captures/flow_<n>.png) when a message containing that text opens
    shots = ENV["FLOW_SHOTS"].to_s.split("|")
    if !shots.empty? && (hit = shots.find { |w| message.to_s.include?(w) })
      n = (FlowCap.instance_variable_get(:@shot) || 0) + 1
      FlowCap.instance_variable_set(:@shot, n)
      begin
        b = Graphics.snap_to_bitmap
        b.to_file("#{DemoRun::ROOT}/flow_#{n}.png"); b.dispose
        DemoRun.log("  shot flow_#{n}.png before: #{hit}")
      rescue StandardError => e
        DemoRun.log("  shot failed: #{e.message}")
      end
    end
    if ENV["FLOW_TRACE"] == "1" && $game_map
      int = $game_system.map_interpreter
      ev = $game_map.events[int.instance_variable_get(:@event_id)] rescue nil
      pg = ev ? (ev.instance_variable_get(:@event).pages.index(ev.instance_variable_get(:@page)) rescue "?") : "-"
      DemoRun.log("    trace map=#{$game_map.map_id} ev=#{ev&.name.inspect} page=#{pg.inspect} S743=#{$game_switches[743].inspect} V133=#{$game_variables[133]}")
    end
    return fl_pbMessageDisplay(msgwindow, message, *args, &block)
  end

  alias fl_pbShowCommands pbShowCommands unless defined?(fl_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      pick = [FlowCap.choices.shift || 0, commands.length - 1].min
      DemoRun.log("  choice #{pick}: #{commands[pick]} (of #{commands.map(&:to_s).inspect})")
      20.times { Graphics.update }
      return pick
    end
    return fl_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands

  class Battle
    alias fl_pbCommandPhase pbCommandPhase unless method_defined?(:fl_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}" }
        names = ["wild #{@battlers[1]&.species}"] if names.empty?
        ally = (@player || []).map { |t| "#{t.trainer_type}/#{t.name}" }
        DemoRun.log("  battle vs #{names.join(' + ')} (side: #{ally.join(' + ')})")
        FlowCap.battles << names
        30.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      fl_pbCommandPhase
    end
  end
end
