#===============================================================================
# The Eighteen in the real engine (dev tool, Claude 2026-12-27): each team comes out on the Altar Floor; who they are, and a picture.
#   RUN=/home/claude/run_real2 DISPLAY_NUM=178 bash tools/harness/visual/intro/run_intro.sh \
#     --capture "$PWD/tools/harness/visual/altar/010_AltarCapture.rb" --plan altar
# RESULT lines in demo.log: the lead's form and types, the field and its stage.
#===============================================================================
if ENV["DEMO_PLAN"].to_s == "altar"
  class << DemoRun
    AL_DIR = "#{DemoRun::ROOT}/intro_altar"
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      Dir.mkdir(AL_DIR) if !Dir.exist?(AL_DIR)
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      $player.name = "Wren"
      $player.badges = Array.new(18, true)
      Prismfall::Reboot.act1 = true
      [:BLASTOISE, :GARCHOMP, :LUCARIO].each { |s| pbAddPokemonSilent(Pokemon.new(s, 95)) }
      Prismfall::Difficulty.set(:STANDARD) rescue nil
      Battle.class_eval do
        alias_method :pf_al_command, :pbCommandPhase
        define_method(:pbCommandPhase) do
          b = battlers[1]
          DemoRun.log("RESULT altar #{opponent[0].real_name rescue opponent[0].name}: form=#{b.form} types=#{b.pbTypes.inspect} party=#{pbParty(1).map { |k| [k.form_simple, k.types[0]] }.inspect} field=#{field_effect.inspect} stage=#{FieldEffects.stage(self)}")
          30.times { @scene.pbUpdate rescue nil; Graphics.update }
          Graphics.screenshot("#{AL_DIR}/#{(opponent[0].name).gsub(/\W+/, '_')}.bmp")
          self.decision = 1
        end
      end
      r = Prismfall::Eighteen.battle
      log("RESULT altar whole fight: #{r.inspect}")
      log("done")
      exit
    rescue StandardError => e
      log("RESULT altar: FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(8).join("\n  "))
      exit
    end
  end
end
