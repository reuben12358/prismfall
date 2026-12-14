#===============================================================================
# The v16 pause menu (047) and the quest pin (046 + Trials 009b) in the REAL engine (dev tool; never shipped).
# Drives the menu with scripted presses, screenshots each state and logs RESULT lines:
#   1. a new game with no Pokémon on PAUSE_HOME: the pre-starter card; BACK closes it
#   2. a party of three (one poisoned, one fainted), 3 badges, Chapter 4: the party strip; then into and out of
#      Pokémon, Bag and Trainer Card (the menu must hide and come back drawn); SPECIAL toggles the pin from the menu;
#      Quests opens the log, USE on its Main tab toggles the pin (009b), BACK, BACK; the HUD on the map afterwards
#   RUN=/home/claude/run_intro bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/pausemenu/009_PauseMenuCapture.rb --plan pausemenu
#   PAUSE_HOME=map,x,y (default 100,22,30)    shots -> Captures/ch00_pausemenu/*.png (delete after looking)
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("pausemenu")
  module PauseCap
    OUT  = "ch00_pausemenu"
    WAIT = 30                 # frames after a press is read (lets fades and redraws finish)
    @plan = []
    @wait = 0
    @press = nil
    @stuck = 0
    @menu = nil
    class << self
      attr_accessor :plan, :menu

      def log(msg); DemoRun.log(msg); end

      def shot(name)
        dir = "#{DemoRun::ROOT}/#{OUT}"
        Dir.mkdir(DemoRun::ROOT) if !Dir.exist?(DemoRun::ROOT)
        Dir.mkdir(dir) if !Dir.exist?(dir)
        Graphics.screenshot("#{dir}/#{name}.png")
        log("RESULT shot #{name}.png")
      end

      # a scripted press stays down until a loop asks for that button (screens differ in where they read input)
      # Like a real key: once some loop reads it, every reader sees it for the rest of that frame, then it's released
      # (consuming it on the first read let a background reader eat SPECIAL before the menu saw it).
      def pressed?(button)
        if @held && @held[1] != Graphics.frame_count
          @held = nil
        end
        return true if @held && @held[0] == button
        return false if !@press || @press != button
        @held = [button, Graphics.frame_count]
        @press = nil
        return true
      end

      def menu_names
        return [] if !@menu
        @menu.instance_variable_get(:@commands).map { |c| c.to_s }
      end

      def menu_index
        @menu ? @menu.instance_variable_get(:@index) : nil
      end

      # one scripted step per call, after every Graphics.update
      def tick
        return if @plan.empty?
        if @wait > 0
          @wait -= 1
          return
        end
        @stuck += 1
        raise "pause menu probe stuck at #{@plan.first.inspect} (press #{@press.inspect} unread)" if @stuck > 1200
        return if @press                      # the last press hasn't been read yet: the screen is still changing
        kind, a, b = @plan.first
        case kind
        when :shot  then shot(a); @plan.shift; @wait = 2; @stuck = 0
        when :log   then log("RESULT #{a}: #{b.call}"); @plan.shift; @stuck = 0
        when :press then @press = a; @plan.shift; @wait = WAIT; @stuck = 0
        when :goto
          names = menu_names
          i = names.index { |n| n.downcase.start_with?(a.downcase) }
          if !i
            log("RESULT goto #{a}: not in the menu #{names.inspect}")
            @plan.shift
          elsif menu_index == i
            @press = Input::USE; @plan.shift; @wait = WAIT * 2; @stuck = 0
          else
            @press = Input::DOWN; @wait = 3
          end
        end
      end

      def frames(n)
        n.times { Graphics.update; Input.update; $scene.miniupdate }
      end

      def open_menu
        PauseCap.menu = nil
        sscene = PokemonPauseMenu_Scene.new
        PokemonPauseMenu.new(sscene).pbStartPokemonMenu
        frames(10)
      end
    end
  end

  class PokemonPauseMenu_Scene
    alias pausecap_show_commands pbShowCommands unless method_defined?(:pausecap_show_commands)
    def pbShowCommands(commands)
      PauseCap.menu = self
      PauseCap.log("RESULT menu commands: #{commands.inspect}") if !PauseCap.instance_variable_get(:@listed)
      PauseCap.instance_variable_set(:@listed, true)
      pausecap_show_commands(commands)
    end
  end

  module Graphics
    class << self
      alias pausecap_update update unless method_defined?(:pausecap_update)
      def update
        pausecap_update
        PauseCap.tick
      end
    end
  end

  module Input
    class << self
      alias pausecap_trigger? trigger? unless method_defined?(:pausecap_trigger?)
      alias pausecap_repeat? repeat? unless method_defined?(:pausecap_repeat?)
      def trigger?(button)
        return true if PauseCap.pressed?(button)
        return pausecap_trigger?(button)
      end
      def repeat?(button)
        return true if PauseCap.pressed?(button)
        return pausecap_repeat?(button)
      end
    end
  end

  class << DemoRun
    def run
      self.started = true
      self.auto = false
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("pausemenu capture boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $player.name = "Wren"
      home = (ENV["PAUSE_HOME"] || "100,22,30").split(",").map(&:to_i)
      $game_map.setup(home[0])
      $game_player.moveto(home[1], home[2]); $game_player.turn_down
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $game_map.need_refresh = true
      PauseCap.frames(40)
      pin = Prismfall::QuestPinHUD
      log("RESULT boot on map #{$game_map.map_id}: party #{$player.party.length}, pinned=#{pin.pinned?}")
      # 1. no Pokémon yet
      PauseCap.plan = [[:shot, "1_prestarter_menu"], [:press, Input::BACK]]
      PauseCap.open_menu
      log("RESULT 1 pre-starter menu closed, plan left #{PauseCap.plan.length} (want 0)")
      PauseCap.shot("1_map_after_close")
      # 2. a party, badges, a chapter
      a = Pokemon.new(:LUXIO, 24); b = Pokemon.new(:CROCONAW, 22); c = Pokemon.new(:SKIDDO, 21)
      b.status = :POISON; c.hp = 0
      $player.party = [a, b, c]
      $player.badges[0] = $player.badges[1] = $player.badges[2] = true
      $player.money = 12_345
      $game_variables[102] = 4
      $game_switches[103] = true
      $game_map.need_refresh = true
      PauseCap.frames(10)
      before = pin.pinned?
      PauseCap.plan = [
        [:shot, "2_menu_party"],
        [:goto, "Pokém"], [:shot, "3_party_screen"], [:press, Input::BACK], [:shot, "4_menu_back_from_party"],
        [:goto, "Bag"], [:shot, "5_bag"], [:press, Input::BACK], [:shot, "6_menu_back_from_bag"],
        [:goto, "Wren"], [:shot, "7_trainer_card"], [:press, Input::BACK],
        [:press, Input::SPECIAL], [:log, "pin after SPECIAL in the menu (was #{before})", -> { pin.pinned? }],
        [:shot, "8_menu_pin_toggled"],
        [:goto, "Quest"], [:shot, "9_quest_log"], [:press, Input::USE],
        [:log, "pin after USE on the Quest Log's Main tab (009b)", -> { pin.pinned? }], [:shot, "10_quest_log_pin"],
        [:press, Input::BACK], [:shot, "11_menu_back_from_quests"], [:press, Input::BACK]]
      PauseCap.open_menu
      log("RESULT 2 menu session closed, plan left #{PauseCap.plan.length} (want 0)")
      PauseCap.frames(30)
      log("RESULT map after: pinned=#{pin.pinned?}, HUD blocked?=#{pin.blocked?}, scene #{$scene.class}")
      PauseCap.shot("12_map_with_pin")
      log("RESULT pausemenu capture done")
      log("done")
    rescue Exception => e
      log("RESULT EXCEPTION #{e.class}: #{e.message} | #{e.backtrace[0, 6].join(' | ')}")
      log("done")
    end
  end
end
