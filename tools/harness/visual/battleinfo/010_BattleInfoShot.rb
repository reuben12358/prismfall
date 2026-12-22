#===============================================================================
# The battle info screen in the real engine (dev tool, Claude 2026-12-22): the command menu with its "Q: info" mark,
# then a still of every page (Core 076 collects them, EBDX Bridge 020 draws them; run_battle_info.rb tests the facts).
#   RUN=/home/claude/run_intro RUN_TIMEOUT=900 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/battleinfo/010_BattleInfoShot.rb --plan infoshot
# Stills: Captures/battleinfo/<name>.png. RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("infoshot")
  module InfoShot
    DIR = "#{DemoRun::ROOT}/battleinfo"
    class << self
      attr_accessor :on, :turn

      def snap(name)
        Dir.mkdir(DIR) if !Dir.exist?(DIR)
        Graphics.snap_to_bitmap.to_file("#{DIR}/#{name}.png")
      end
    end
  end

  module BattleCreationHelperMethods
    class << self
      alias is_prepare_battle prepare_battle unless method_defined?(:is_prepare_battle)
      def prepare_battle(battle)
        is_prepare_battle(battle)
        battle.controlPlayer = false if InfoShot.on
      end
    end
  end

  # The real screen, driven: its own loop runs with scripted presses.
  class PrismfallBattleInfoScreen
    def shoot(prefix)
      @pages.length.times do |i|
        @index = i
        @scroll = 0
        draw
        4.times { tick }
        InfoShot.snap("#{prefix}_#{i}_#{@pages[i][:kind]}")
        DemoRun.log("RESULT #{prefix} page #{i}: #{@pages[i][:title]} #{@pages[i][:kind]} scroll_max=#{@scroll_max}")
      end
    end
  end

  class Battle::Scene
    alias is_pbCommandMenu pbCommandMenu unless method_defined?(:is_pbCommandMenu)
    def pbCommandMenu(*args)
      return is_pbCommandMenu(*args) if !InfoShot.on
      InfoShot.turn += 1
      begin
        if InfoShot.turn == 3
          @commandWindow.refreshCommands(args[0])
          @commandWindow.showPlay
          20.times { updateWindow(@commandWindow) }
          InfoShot.snap("menu")
          screen = PrismfallBattleInfoScreen.new(@battle, self)
          screen.shoot("info")
          screen.dispose
          # Q itself, through the menu's own update
          pressed = 0
          Input.singleton_class.class_eval do
            alias_method :is_trigger?, :trigger? unless method_defined?(:is_trigger?)
            define_method(:trigger?) { |k| (k == Input::AUX1 && InfoShot.turn == 3 && (pressed += 1) <= 2) || is_trigger?(k) }
          end
          updateWindow(@commandWindow)
          DemoRun.log("RESULT Q opens and closes it: #{pressed >= 2}")
          @commandWindow.hidePlay
          DemoRun.log("RESULT the mark goes with the menu: #{!@sprites['pf_info_tag'].visible}")
        end
      rescue Exception => e
        DemoRun.log("RESULT EXCEPTION #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(12).join("\n  "))
      end
      if InfoShot.turn >= 3
        @battle.decision = 3
        return 3
      end
      return 0
    end

    alias is_pbFightMenu pbFightMenu unless method_defined?(:is_pbFightMenu)
    def pbFightMenu(idxBattler, megaEvoPossible = false, &block)
      return is_pbFightMenu(idxBattler, megaEvoPossible, &block) if !InfoShot.on
      yield((InfoShot.turn == 1) ? 0 : 1)
    end
  end

  class << DemoRun
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("info shot boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Tester"
      $player.badges = Array.new(18) { true }
      Prismfall::Difficulty.set(:CASUAL)
      InfoShot.on = true
      InfoShot.turn = 0
      battle("info", [mon(:LAPRAS, 50, [:RAINDANCE, :CONFUSERAY]), mon(:PIKACHU, 50, [:REFLECT, :SWORDSDANCE])], :turns => 4) do
        setBattleRule("canLose"); setBattleRule("double"); setBattleRule("field", :VOLCANIC)
        WildBattle.start(:GYARADOS, 50, :FERROTHORN, 50)
      end
      InfoShot.on = false
      log("info shots done")
    end
  end
end
