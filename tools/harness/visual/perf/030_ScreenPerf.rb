#===============================================================================
# What a battle and the menus cost to open, in the real engine (dev tool, Claude 2026-12-22): the time from the call to
# the first command menu (animations included), the time spent decoding pictures in it, and the slowest pictures.
#   RUN=/home/claude/run_intro RUN_TIMEOUT=600 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/perf/030_ScreenPerf.rb --plan screenperf
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("screenperf")
  module ScreenPerf
    class << self
      attr_accessor :files, :gfx, :frames, :mark, :longest
    end
    self.files = Hash.new { |h, k| h[k] = [0, 0.0] }
    self.gfx = 0.0
    self.frames = 0

    module_function

    def now; return Process.clock_gettime(Process::CLOCK_MONOTONIC); end

    def reset
      self.files.clear
      self.gfx = 0.0
      self.frames = 0
      self.longest = [0.0, ""]
      self.mark = now
      @last = now
    end

    # the longest stretch between two drawn frames is the freeze the player sees
    def frame(t0, t1)
      gap = t0 - @last
      self.longest = [gap, caller(3, 4).map { |l| l[/[^\]\/]*$/] }.join(" < ")] if gap > longest[0]
      @last = t1
      self.gfx += t1 - t0
      self.frames += 1
    end

    def report(name)
      total = (now - mark) * 1000
      pics = files.values.sum { |v| v[1] } * 1000
      DemoRun.log(format("RESULT %s: %.0f ms, %d frames; the longest freeze %.0f ms (%s); pictures %.0f ms in %d loads", name, total, frames,
                         longest[0] * 1000, longest[1], pics, files.values.sum { |v| v[0] }))
      files.sort_by { |_k, v| -v[1] }.first(7).each { |k, v| DemoRun.log(format("RESULT    %6.1f ms  x%d  %s", v[1] * 1000, v[0], k)) }
    end
  end

  class Bitmap
    alias sp_initialize initialize
    def initialize(*a)
      return sp_initialize(*a) if !a[0].is_a?(String)
      t = ScreenPerf.now
      sp_initialize(*a)
      v = ScreenPerf.files[a[0]]
      v[0] += 1
      v[1] += ScreenPerf.now - t
    end
  end

  module Graphics
    class << self
      alias sp_update update
      def update
        t = ScreenPerf.now
        sp_update
        ScreenPerf.frame(t, ScreenPerf.now) if ScreenPerf.mark
      end
    end
  end

  class Battle::Scene
    alias sp_pbCommandMenu pbCommandMenu unless method_defined?(:sp_pbCommandMenu)
    def pbCommandMenu(*args)
      ScreenPerf.report(@sp_name || "battle, to the first command menu") if !@sp_done
      @sp_done = true
      @battle.decision = 3
      return 3
    end
  end

  module BattleCreationHelperMethods
    class << self
      alias sp_prepare_battle prepare_battle unless method_defined?(:sp_prepare_battle)
      def prepare_battle(battle)
        sp_prepare_battle(battle)
        battle.controlPlayer = false
      end
    end
  end

  class << DemoRun
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("screen perf boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      Prismfall::Reboot.act1 = true
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Tester"
      $player.badges = Array.new(18) { true }
      $player.party = [mon(:LAPRAS, 50, [:SURF, :ICEBEAM]), mon(:PIKACHU, 50, [:THUNDERBOLT]), mon(:SNORLAX, 50, [:REST]),
                       mon(:GENGAR, 50, [:SHADOWBALL]), mon(:SCIZOR, 50, [:BULLETPUNCH]), mon(:TOGEKISS, 50, [:AIRSLASH])]
      [["wild battle 1", nil], ["wild battle 2", nil], ["wild, Volcanic", :VOLCANIC]].each do |name, field|
        ScreenPerf.reset
        setBattleRule("canLose")
        setBattleRule("field", field) if field
        begin
          WildBattle.start(:GYARADOS, 50)
        rescue Exception => e
          log("RESULT #{name} EXCEPTION #{e.class}: #{e.message} #{(e.backtrace || []).first(4).join(' | ')}")
        end
        log("RESULT ^ #{name}")
      end
      # menus: opened, one frame drawn, closed at once
      presses = 0
      Input.singleton_class.class_eval do
        alias_method :sp_trigger?, :trigger?
        define_method(:trigger?) { |k| (ScreenPerf.frames > 40 && k == Input::BACK && (@sp_n = @sp_n.to_i + 1) % 5 == 0) || sp_trigger?(k) }
      end
      [["party", proc { pbFadeOutIn { s = PokemonParty_Scene.new; PokemonPartyScreen.new(s, $player.party).pbPokemonScreen } }],
       ["bag", proc { pbFadeOutIn { s = PokemonBag_Scene.new; PokemonBagScreen.new(s, $bag).pbStartScreen } }],
       ["summary", proc { pbFadeOutIn { s = PokemonSummary_Scene.new; PokemonSummaryScreen.new(s).pbStartScreen($player.party, 0) } }],
       ["pokedex", proc { pbFadeOutIn { s = PokemonPokedex_Scene.new; PokemonPokedexScreen.new(s).pbStartScreen } }],
       ["boxes", proc { pbFadeOutIn { s = PokemonStorageScene.new; PokemonStorageScreen.new(s, $PokemonStorage).pbStartScreen(0) } }]].each do |name, pr|
        ScreenPerf.reset
        begin
          pr.call
        rescue Exception => e
          log("RESULT #{name} EXCEPTION #{e.class}: #{e.message} #{(e.backtrace || []).first(4).join(' | ')}")
        end
        ScreenPerf.report(name)
      end
      ScreenPerf.reset
      setBattleRule("canLose")
      (TrainerBattle.start(:LEADER_DORIAN, "Dorian") rescue log("RESULT trainer: #{$!.message}"))
      log("RESULT ^ Gym trainer battle")
      log("RESULT screen perf done")
    end
  end
end
