#===============================================================================
# Move hints on the EBDX Fight menu, in the real engine (dev tool, Claude 2026-12-22): one still of the Fight menu
# per battle, to look at what EBDX Bridge 019 draws (Field Effects 016 decides it; run_move_hints.rb tests that).
#   RUN=/home/claude/run_real2 RUN_TIMEOUT=900 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/hints/010_HintShot.rb --plan hintshot
# Stills: Captures/hints/<name>.png (run_intro.sh moves only intro_*/tap_*/ch* folders, so they stay in the game's
# Captures). RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("hintshot")
  module HintShot
    class << self
      attr_accessor :name, :done
    end
  end

  module BattleCreationHelperMethods
    class << self
      alias hs_prepare_battle prepare_battle unless method_defined?(:hs_prepare_battle)
      def prepare_battle(battle)
        hs_prepare_battle(battle)
        battle.controlPlayer = false if HintShot.name
      end
    end
  end

  class Battle::Scene
    alias hs_pbCommandMenu pbCommandMenu unless method_defined?(:hs_pbCommandMenu)
    def pbCommandMenu(*args)
      return hs_pbCommandMenu(*args) if !HintShot.name
      if HintShot.done
        @battle.decision = 3
        return 3
      end
      return 0
    end

    alias hs_pbFightMenu pbFightMenu unless method_defined?(:hs_pbFightMenu)
    def pbFightMenu(idxBattler, megaEvoPossible = false, &block)
      return hs_pbFightMenu(idxBattler, megaEvoPossible, &block) if !HintShot.name
      battler = @battle.battlers[idxBattler]
      begin
        self.clearMessageWindow rescue nil
        @fightWindow.battler = battler
        @fightWindow.megaPreview = false if @fightWindow.respond_to?(:megaPreview=)
        @fightWindow.index = 0
        @fightWindow.generateButtons
        @fightWindow.showPlay
        40.times { (self.updateWindow(@fightWindow) rescue Graphics.update) }
        dir = "#{DemoRun::ROOT}/hints"
        Dir.mkdir(dir) if !Dir.exist?(dir)
        Graphics.snap_to_bitmap.to_file("#{dir}/#{HintShot.name}.png")
        hint = battler.moves.map { |m| "#{m.name}=#{Prismfall::MoveHints.for_move(@battle, battler, m).inspect}" }
        DemoRun.log("RESULT #{HintShot.name}: still saved; #{hint.join('; ')}")
        @fightWindow.hidePlay rescue nil
      rescue Exception => e
        DemoRun.log("RESULT #{HintShot.name}: EXCEPTION #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(12).join("\n  "))
      end
      HintShot.done = true
      yield(0)
    end
  end

  class << DemoRun
    def shot(name, party)
      HintShot.name = name
      HintShot.done = false
      battle(name, party, :turns => 2) { yield }
      HintShot.name = nil
      $game_temp.clear_battle_rules rescue nil
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("hint shot boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Tester"
      $player.badges = Array.new(18) { true }
      Prismfall::Difficulty.set(:CASUAL)
      lapras = lambda { mon(:LAPRAS, 50, [:EMBER, :ICEBEAM, :WATERGUN, :GROWL]) }
      shot("volcanic_single", [lapras.call]) do
        setBattleRule("canLose"); setBattleRule("field", :VOLCANIC); WildBattle.start(:BULBASAUR, 50)
      end
      shot("nofield_double", [lapras.call, mon(:PIKACHU, 50, [:THUNDERSHOCK, :QUICKATTACK])]) do
        setBattleRule("canLose"); setBattleRule("double"); setBattleRule("field", "none")
        WildBattle.start(:BULBASAUR, 50, :CHARMANDER, 50)
      end
      shot("underwater", [lapras.call]) do
        setBattleRule("canLose"); setBattleRule("field", :UNDERWATER); WildBattle.start(:MAGIKARP, 50)
      end
      shot("fairytale_cut", [mon(:SCYTHER, 50, [:CUT, :QUICKATTACK, :SWORDSDANCE, :WINGATTACK])]) do
        setBattleRule("canLose"); setBattleRule("field", :FAIRY_TALE); WildBattle.start(:GEODUDE, 50)
      end
      Prismfall::Difficulty.set(:HARD)
      shot("hard_volcanic", [lapras.call]) do
        setBattleRule("canLose"); setBattleRule("field", :VOLCANIC); WildBattle.start(:BULBASAUR, 50)
      end
      log("done")
    end
  end
end
