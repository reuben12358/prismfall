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
    EIGHTEEN_BEATS = [
      {
        flash: Color.new(170, 235, 255, 165),
        tone:  Tone.new(-10, 6, 22, 18),
        se:    "Anim/HealBell",
        pitch: 90,
        lines: [
          "Six Type Plates wheel free of the Crucible pillars—salt, frost, lightning, loam, wing, and starlight.",
          "The First Choir descends onto the marble dais: ARCEUS OF THE TIDE."
        ]
      },
      {
        flash: Color.new(120, 85, 210, 180),
        tone:  Tone.new(-38, -32, 18, 42),
        se:    "Anim/PRSFX- Future Sight2",
        pitch: 75,
        lines: [
          "The sky folds into eclipse. Six darker Plates lock around the altar—iron, venom, gale, shade, night, and wyrm.",
          "The Second Choir answers the call: ARCEUS OF THE ECLIPSE."
        ]
      },
      {
        flash: Color.new(255, 235, 175, 200),
        tone:  Tone.new(18, 10, -8, 12),
        se:    "Anim/HyperBeam",
        pitch: 105,
        lines: [
          "Five last Plates blaze like sunrise—stone, flame, leaf, fist, and mind—and at their center, unplated and whole, stands the Eighteenth.",
          "The Final Choir stands before you: ARCEUS OF THE DAWN."
        ]
      }
    ].freeze

    def self.play_eighteen_team(i)
      beat = EIGHTEEN_BEATS[i.to_i]
      return if !beat
      if $game_screen
        $game_screen.start_flash(beat[:flash], 14) rescue nil
        $game_screen.start_tone_change(beat[:tone], 16) rescue nil
      end
      pbSEPlay(beat[:se], 85, beat[:pitch]) rescue nil
      12.times { Graphics.update; Input.update; $game_screen&.update } if defined?(Graphics)
      beat[:lines].each { |line| pbMessage(_INTL(line)) }
      if $game_screen && i.to_i == 2
        $game_screen.start_tone_change(Tone.new(0, 0, 0, 0), 14) rescue nil
      end
    end

    # --------------------------------------------------------------------------
    # 2. The Rival's Memory — Past vs. Present Fracture Cuts (All 5 Rivals)
    # --------------------------------------------------------------------------
    RIVAL_MEMORY_LINES = {
      :RIVAL_REID => {
        then_begins: [
          "A seam of bright salt-light cracks across the marble arena—",
          "The roar of Crownhaven falls away to gull-cries and creaking pilings: Ferrow's pier, two starters, and the whole road ahead."
        ],
        now_resumes: [
          "\\pf[REID,happy]Reid: Still remember that first throw on Ferrow's pier, \\PN? Let's finish what we started!"
        ]
      },
      :RIVAL_ROMAN => {
        then_begins: [
          "The Festival floodlights fracture into lantern-smoke and road dust—",
          "Back to the first wager you ever struck with Roman Vance, before the Mandate had a name for either of you."
        ],
        now_resumes: [
          "\\pf[ROMAN,smug]Roman: Good memory, \\PN. Now watch what that wager paid for."
        ]
      },
      :RIVAL_JUNO => {
        then_begins: [
          "The stadium air shimmers into wildflower dusk—",
          "Back to the first road where Juno Hale stepped into your path with a grin and a sketch-book."
        ],
        now_resumes: [
          "\\pf[JUNO,happy]Juno: Funny how much taller our shadows got since that day. Ready for the second half, \\PN?"
        ]
      },
      :RIVAL_TESSA => {
        then_begins: [
          "The arena walls dissolve into shoreline fog and salt spray—",
          "Back to the first time Tessa lowered her guard enough to fight you honestly."
        ],
        now_resumes: [
          "\\pf[TESSA,serious]Tessa: No more running from the past. Show me everything the road taught you!"
        ]
      },
      :RIVAL_MILA => {
        then_begins: [
          "The arena floor frosts over into the quiet mist of Rimewood—",
          "The first time you and Mila fought side by side, holding a frozen lane together at dawn."
        ],
        now_resumes: [
          "\\pf[MILA,happy]Mila: That morning in Rimewood feels a lifetime ago, \\PN... Now let's see who we became!"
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
        lines[:then_begins].each { |l| pbMessage(_INTL(l)) }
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
      "Keeper Vael (Knowledge): Three winds, three beasts, three blades—every pillar of the old world travels in threes. Show me what you know.",
      "Keeper Mira (Emotion): Knowledge is stone without the heart that carried it up this pass. Stand again—no rest between the cairns.",
      "Keeper Orson (Willpower): Two stones behind you, one summit left. Bring every ounce of will that carried you through eighteen Gyms!"
    ].freeze

    TRIO_RUIN = [
      "Keeper Vael (Knowledge): You tore the crown from the sky and dragged paradoxes into the cairn. Let Knowledge weigh what you broke.",
      "Keeper Mira (Emotion): Everyone who marched beside you has turned away. Does anything still move you, or only the weight in your pack?",
      "Keeper Orson (Willpower): Ambition without mercy is only hunger. Prove your will can outlast all six trios without a single breather!"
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
