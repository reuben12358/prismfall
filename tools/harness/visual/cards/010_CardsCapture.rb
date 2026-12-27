#===============================================================================
# The trainer card's two sides, the shop's new card, the PrismNav and the controls page, in the real engine (dev tool, Claude 2026-12-27).
#   RUN=/home/claude/run_real2 DISPLAY_NUM=178 bash tools/harness/visual/intro/run_intro.sh \
#     --capture "$PWD/tools/harness/visual/cards/010_CardsCapture.rb" --plan cards
# Frames: $RUN/frames/intro_cards/*.png. RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s == "cards"
  class << DemoRun
    CD_DIR = "#{DemoRun::ROOT}/intro_cards"

    # shots: {frame => name}; keys: {frame => button}
    def cd_watch(who, shots, keys)
      n = 0
      kept = %i[trigger? repeat? update].to_h { |m| [m, Input.method(m)] }
      Input.define_singleton_method(:trigger?) { |b| keys[n] == b }
      Input.define_singleton_method(:repeat?) { |b| keys[n] == b }
      Input.define_singleton_method(:update) do
        kept[:update].call
        n += 1
        Graphics.screenshot("#{CD_DIR}/#{who}_#{shots[n]}.png") if shots[n]
        raise "#{who} never closed" if n > 2500
      end
      yield
      log("RESULT cards #{who}: closed after #{n} frames")
    rescue StandardError => e
      log("RESULT cards #{who}: FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(6).join("\n  "))
    ensure
      kept.each { |m, orig| Input.define_singleton_method(m) { |*a| orig.call(*a) } } if kept
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      Dir.mkdir(CD_DIR) if !Dir.exist?(CD_DIR)
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      $player.name = "Wren"
      $player.money = 48_250
      Prismfall::Reboot.act1 = true
      6.times { |i| $player.badges[i] = true }
      %i[GARCHOMP MIMIKYU EEVEE GYARADOS].each { |sp| $player.party.push(Pokemon.new(sp, 44)) }
      %i[POTION WATERSTONE].each { |i| $bag.add(i, 3) }
      cd_watch("card", { 60 => "front", 140 => "back" }, { 90 => Input::USE, 180 => Input::BACK }) do
        s = PokemonTrainerCard_Scene.new
        PokemonTrainerCardScreen.new(s).pbStartScreen
      end
      cd_watch("mart", { 60 => "ball", 110 => "potion", 160 => "machine", 210 => "stone", 260 => "vitamin", 330 => "count", 360 => "count_max" },
               { 80 => Input::DOWN, 130 => Input::DOWN, 180 => Input::DOWN, 230 => Input::DOWN, 280 => Input::USE, 345 => Input::AUX1, 380 => Input::BACK, 420 => Input::BACK, 460 => Input::BACK }) do
        s = PokemonMart_Scene.new
        PokemonMartScreen.new(s, [:POKEBALL, :POTION, :TM24, :WATERSTONE, :PROTEIN]).pbBuyScreen
      end
      cd_watch("nav_hub", { 60 => "one", 110 => "two" }, { 80 => Input::RIGHT, 130 => Input::BACK }) do
        s = PokemonPokegear_Scene.new
        PokemonPokegearScreen.new(s).pbStartScreen
      end
      { "radar" => :RadarScene, "guilds" => :GuildDirectoryScene, "monitor" => :WorldMonitorScene, "jukebox" => :JukeboxScene, "comms" => :CommsScene }.each do |who, name|
        cd_watch("nav_" + who, { 60 => "one", 110 => "two" }, { 80 => Input::DOWN, 130 => Input::BACK }) do
          s = Prismfall::PrismNav.const_get(name).new
          s.pbStartScene
          s.pbMain
          s.pbEndScene
        end
      end
      cd_watch("bag", { 60 => "one", 120 => "machine", 190 => "stone" }, { 80 => Input::RIGHT, 95 => Input::RIGHT, 110 => Input::RIGHT, 140 => Input::LEFT, 150 => Input::LEFT, 160 => Input::LEFT, 170 => Input::DOWN, 210 => Input::BACK, 240 => Input::BACK }) do
        $bag.add(:TM24)
        s = PokemonBag_Scene.new
        PokemonBagScreen.new(s, $bag).pbStartScreen
      end
      cd_watch("summary", { 60 => "one", 170 => "three", 200 => "three_q", 260 => "four", 320 => "one_again" }, { 80 => Input::RIGHT, 130 => Input::RIGHT, 185 => Input::AUX1, 215 => Input::RIGHT, 270 => Input::RIGHT, 285 => Input::RIGHT, 340 => Input::BACK, 370 => Input::BACK }) do
        s = PokemonSummary_Scene.new
        PokemonSummaryScreen.new(s).pbStartScreen($player.party, 0)
      end
      cd_watch("controls", { 60 => "one", 130 => "two" }, { 90 => Input::RIGHT, 170 => Input::BACK }) { Prismfall::ControlsScene.open }
      log("done")
      exit
    end
  end
end
