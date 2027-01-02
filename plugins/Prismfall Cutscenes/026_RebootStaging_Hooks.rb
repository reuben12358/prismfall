#===============================================================================
# Prismfall Cutscenes - 026 Reboot Staging Hooks (Gemini, 2026-12-19)
#-------------------------------------------------------------------------------
# Staging handlers requested in gemini_recommends/REVIEW.md (2026-12-19):
#   1. :prismfall_eighteen_team (i = 0, 1, 2)
#        - Between the three choirs of The Eighteen (122_Boss_ArceusEighteen.rb):
#          The Tide, The Eclipse, The Dawn — Plates wheeling, tone shifts, sound.
#   2. :prismfall_rival_memory (stage, type)
#        - Past-vs-present fracture cut in Festival bouts (123_Boss_RivalMemory.rb):
#          Reid, Roman, Juno, Tessa, and Mila (:beside => true, Rimewood dawn).
#   3. :prismfall_trio_keeper (i, name)
#        - Pre-battle staging for the Three Keepers of the Triune Cairn
#          (125_TrioGauntlet.rb): Knowledge (Vael), Emotion (Mira), Willpower (Orson),
#          with Canon and Ruin dialogue variants.
#===============================================================================
module Prismfall
  module RebootStagingHooks
    # --------------------------------------------------------------------------
    # 1. The Eighteen — Choir Transitions (Arceus of the Tide / Eclipse / Dawn)
    # --------------------------------------------------------------------------
    # (2026-12-23, Claude: the two boxes of text before each choir are gone. The six Plates come down off the ring and Arceus is
    # standing there six times over: Core 090. The colours and the sounds are Gemini's.)
    EIGHTEEN_BEATS = [
      { flash: Color.new(170, 235, 255, 165), tone: Tone.new(-10, 6, 22, 18),   se: "Anim/HealBell",             pitch: 90 },
      { flash: Color.new(120, 85, 210, 180),  tone: Tone.new(-38, -32, 18, 42), se: "Anim/PRSFX- Future Sight2", pitch: 75 },
      { flash: Color.new(255, 235, 175, 200), tone: Tone.new(18, 10, -8, 12),   se: "Anim/HyperBeam",            pitch: 105 }
    ].freeze

    def self.play_eighteen_team(i)
      beat = EIGHTEEN_BEATS[i.to_i]
      return if !beat
      if $game_screen
        $game_screen.start_flash(beat[:flash], 14) rescue nil
        $game_screen.start_tone_change(beat[:tone], 16) rescue nil
      end
      pbSEPlay(beat[:se], 85, beat[:pitch]) rescue nil
      if defined?(pf_plates)
        pf_plates(:quiet)
        pf_plates(:choir, i.to_i)
      end
      Prismfall::EighteenVoices.say(i.to_i)                   # the six are standing there, and somebody has something to say about it (028)
      if $game_screen && i.to_i == 2
        $game_screen.start_tone_change(Tone.new(0, 0, 0, 0), 14) rescue nil
      end
    end

    # --------------------------------------------------------------------------
    # 2. The Rival's Memory — Past vs. Present Fracture Cuts (All 5 Rivals)
    # --------------------------------------------------------------------------
    # (2026-12-23, Claude: the two boxes that told you it was the past are gone. The place behind the fight changes, and so does
    # who they send out; the rival says the rest themselves when it's now again.)
    RIVAL_MEMORY_LINES = {
      :RIVAL_REID => {
        now_resumes: [
          "\\pf[REID,happy]Reid: Still remember that first bout on Ferrow's pier, \\PN? Let's finish it!"
        ]
      },
      :RIVAL_ROMAN => {
        now_resumes: [
          "\\pf[ROMAN,serious]Roman: Sharp memory, \\PN. Let's see what both of us kept from that day."
        ]
      },
      :RIVAL_JUNO => {
        now_resumes: [
          "\\pf[JUNO,happy]Juno: Funny how much taller our shadows got since then. Ready for round two, \\PN?"
        ]
      },
      :RIVAL_TESSA => {
        now_resumes: [
          "\\pf[TESSA,serious]Tessa: No more running from the past. Show me everything the road taught you!"
        ]
      },
      :RIVAL_MILA => {
        now_resumes: [
          "\\pf[MILA,happy]Mila: That morning in Rimewood feels years ago, \\PN. Let's see who we became!"
        ]
      }
    }.freeze

    def self.play_rival_memory(stage, type)
      lines = RIVAL_MEMORY_LINES[type]
      return if !lines
      case stage
      when :then_begins
        if $game_screen
          $game_screen.start_flash(Color.new(255, 240, 200, 185), 10) rescue nil
          $game_screen.start_shake(3, 5, 10) rescue nil
        end
        pbSEPlay("Anim/PRSFX- Future Sight2", 85, 85) rescue nil
        10.times { Graphics.update; Input.update; $game_screen&.update } if defined?(Graphics)
      when :then_ends
        if $game_screen
          $game_screen.start_flash(Color.new(230, 245, 255, 150), 10) rescue nil
        end
        pbSEPlay("Anim/PRSFX- Future Sight2", 80, 118) rescue nil
      when :now_resumes
        lines[:now_resumes].each { |l| pbMessage(_INTL(l)) }
      end
    end

    # --------------------------------------------------------------------------
    # 3. The Three Keepers of the Triune Cairn (Knowledge / Emotion / Willpower)
    # --------------------------------------------------------------------------
    TRIO_CANON = [
      "Keeper Vael: Three winds, three beasts, three blades. Show Knowledge what you carry.",
      "Keeper Mira: Knowledge is cold stone without heart. Stand again, no rest between cairns.",
      "Keeper Orson: Two stones behind you, one summit left. Bring the will that cleared 18 Gyms."
    ].freeze

    TRIO_RUIN = [
      "Keeper Vael: You tore the sky open and dragged paradoxes here. Let Knowledge weigh that.",
      "Keeper Mira: Everyone who walked beside you turned away. Does anything still move you?",
      "Keeper Orson: Ambition without mercy is just hunger. Outlast all six trios without rest."
    ].freeze

    def self.play_trio_keeper(i, _name)
      ruin = defined?(Prismfall::TrioGauntlet) && Prismfall::TrioGauntlet.ruin?
      list = ruin ? TRIO_RUIN : TRIO_CANON
      line = list[i.to_i]
      return if !line
      if $game_screen
        col = ruin ? Color.new(170, 60, 190, 140) : Color.new(210, 230, 255, 120)
        $game_screen.start_flash(col, 10) rescue nil
      end
      pbSEPlay("Anim/HealBell", 80, 92 + i.to_i * 12) rescue nil
      pbMessage(_INTL(line))
    end
  end
end

EventHandlers.add(:prismfall_eighteen_team, :gemini_staging,
  proc { |i| Prismfall::RebootStagingHooks.play_eighteen_team(i) }
)

EventHandlers.add(:prismfall_rival_memory, :gemini_staging,
  proc { |stage, type| Prismfall::RebootStagingHooks.play_rival_memory(stage, type) }
)

EventHandlers.add(:prismfall_trio_keeper, :gemini_staging,
  proc { |i, name| Prismfall::RebootStagingHooks.play_trio_keeper(i, name) }
)
