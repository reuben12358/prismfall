#===============================================================================
# Audit 2026-12-02 night (dev tool): one frame each of the reskinned party menu and bag.
#   bash tools/harness/visual/intro/run_intro.sh --capture "$PWD/tools/harness/visual/audit/010_AuditUI.rb" --plan auditui   (no maps needed)
# RESULT lines in demo.log; a handful of .bmp in frames/intro_auditui*: delete them after looking.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("auditui")
  class << DemoRun
    AU_DIR = "#{DemoRun::ROOT}/intro_auditui"
    def au_shot(name)
      Dir.mkdir(AU_DIR) if !Dir.exist?(AU_DIR)
      Graphics.screenshot("#{AU_DIR}/#{name}.bmp")
    end

    def au_try(name)
      yield
      log("RESULT #{name}: ok")
    rescue Exception => e
      raise if e.is_a?(SystemExit)
      log("RESULT #{name}: FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(6).join("\n  "))
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("auditui boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Wren"
      pbChangePlayer(1)
      pbAddPokemonSilent(Pokemon.new(:SAMUROTT, 50))
      pbAddPokemonSilent(Pokemon.new(:ARCANINE, 48))
      pbAddPokemonSilent(Pokemon.new(:ROSERADE, 47))
      $player.party[1].hp = $player.party[1].totalhp / 3
      $player.party[2].hp = 0                      # a fainted one: the FNT row of UI/statuses.png
      [:POTION, :SUPERPOTION, :POKEBALL, :GREATBALL, :ORANBERRY, :TM01, :BICYCLE, :OLDROD].each { |i| $bag.add(i, 3) rescue nil }
      au_try("party menu") do
        scene = PokemonParty_Scene.new
        scene.pbStartScene($player.party, _INTL("Choose a Pokémon."))
        20.times { Graphics.update; Input.update; scene.update rescue nil }
        au_shot("party")
        scene.pbEndScene
      end
      au_try("bag") do
        scene = PokemonBag_Scene.new
        scene.pbStartScene($bag)
        20.times { Graphics.update; Input.update; scene.pbUpdate rescue nil }
        au_shot("bag")
        scene.pbEndScene
      end
      au_try("summary") do
        scene = PokemonSummary_Scene.new
        scene.pbStartScene($player.party, 0)
        20.times { Graphics.update; Input.update; scene.pbUpdate rescue nil }
        au_shot("summary")
        scene.pbEndScene
      end
      log("done")
    end
  end
end
