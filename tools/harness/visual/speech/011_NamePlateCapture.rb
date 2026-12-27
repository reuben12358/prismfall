#===============================================================================
# The name on its plate and the narrow words (Cutscenes 013), in the real engine (dev tool, Claude 2026-12-27; PF-71).
#   RUN=/home/claude/run_real2 DISPLAY_NUM=178 bash tools/harness/visual/intro/run_intro.sh \
#     --capture "$PWD/tools/harness/visual/speech/011_NamePlateCapture.rb" --plan plate
# Frames: $RUN/frames/intro_plate/*.png
#===============================================================================
if ENV["DEMO_PLAN"].to_s == "plate"
  class << DemoRun
    PL_DIR = "#{DemoRun::ROOT}/intro_plate"

    def pl_say(name, text, cmds = nil)
      n = 0
      kept = %i[trigger? update].to_h { |m| [m, Input.method(m)] }
      Input.define_singleton_method(:trigger?) { |b| b == Input::USE && n % 12 == 0 && n > 150 }
      Input.define_singleton_method(:update) do
        kept[:update].call
        n += 1
        Graphics.screenshot("#{PL_DIR}/#{name}.png") if n == 140
        raise "#{name} never closed" if n > 1500
      end
      pbMessage(text, cmds, cmds ? -1 : 0)
    rescue StandardError => e
      log("RESULT plate #{name}: FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(6).join("\n  "))
    ensure
      kept.each { |m, orig| Input.define_singleton_method(m) { |*a| orig.call(*a) } } if kept
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      Dir.mkdir(PL_DIR) if !Dir.exist?(PL_DIR)
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      if ENV["PL_OFF"]                                                   # how the box looked before
        Prismfall::NamePlate.send(:remove_const, :ON)
        Prismfall::NamePlate.const_set(:ON, false)
      end
      $player.name = "Wren"
      $PokemonSystem.textspeed = 3 rescue nil
      pl_say("01_face", "\\pf[JUNO,happy]Juno: The lift's stuck again, and Gran's on it. So that's two of us who aren't getting any breakfast.")
      pl_say("02_other", "\\pf[TESSA,neutral]Tessa: Then we take the stairs. All four hundred of them.")
      pl_say("03_back", "\\pf[JUNO,shocked]Juno: Four HUNDRED?")
      Prismfall::Portrait.new_conversation
      pl_say("04_nobody", "Union Steward Gunnhild: Nobody crosses this yard until I've counted heads twice.")
      pl_say("05_player", "\\PN: ...")
      pl_say("06_sign", "GAZETTE: STRADE WORKS TO REOPEN BY SPRING, SAYS DIRECTOR ORIN.")
      pl_say("07_plain", "You found a Potion behind the crates!")
      pl_say("08_choice", "\\pf[ILANA,neutral]Ilana: Last lift down. Are you coming, or are you going to stand there?", ["I'm coming.", "Give me a minute."])
      $game_system.message_position = 0
      pl_say("09_top", "\\pf[ROMAN,smug]Roman: You took your time. I counted eleven ways up here and you picked the slowest.")
      $game_system.message_position = 2
      pl_say("10_long", "\\pf[HARLAN,neutral]Harlan: I have stood on that pier in worse weather than this, and nobody ever came. You came. That's all I'm going to say about it, and I'd like you to drink your tea.")
      log("done")
      exit
    end
  end
end
