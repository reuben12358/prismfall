#===============================================================================
# Prismfall Bosses - 117 Kestrel K5 Secret Dual-Timeline Gauntlet
# ("The Blades That Remember" — Kakashi vs. Obito Easter Egg · P1)
#-------------------------------------------------------------------------------
# Unlocks in Chapter 12 (Dead-Letter Archive) replacing standard K5 ONLY IF:
#   1. Player entered & won K1 with a full team of 6 vs. Kestrel's full team of 6
#      (both 6-mon parties serialized into $PokemonGlobal.pf_kestrel_k1_snapshot).
#   2. Player won every prior Kestrel battle (K1..K4).
#   3. Player maxed Kestrel Relationship Points through Ch12.
#
# Phase 1: 5-Stage Seamless Present Doubles (1 Rift Shield each) <-> Past K1
#          3v3 Singles Flashback Gauntlet (zero return to overworld!).
#          1A: Present #1 & #2 (Doubles, 1 shield each)
#          1B: Past K1 Group A (3 random saved mons vs 3 random K1 mons, Singles)
#          1C: Present #3 & #4 (Doubles, 1 shield each; restores Present HP/PP)
#          1D: Past K1 Group B (the other 3 saved mons vs other 3 K1 mons, Singles)
#          1E: Present #5 (Fairium Z) & #6 Ace Gallade (Mega, 1 shield each)
# Mid-Gauntlet: Resonance Gauntlet Shatter Cutscene (full heal before Phase 2).
# Phase 2: All-6 Pre-Mega Evolved + 1 Z-Move EACH (ONLY Ace #6 has 1 Rift Shield!).
# Post-Battle: Emotional scene with Juno -> awards the SOLE LIFEORB in Prismfall
#              and sets SW_KESTREL_MEMORY_CLEAR (482) for END_GOLDEN_DAWN!
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_kestrel_k1_snapshot
  attr_accessor :pf_kestrel_lost_bout
end

module Prismfall
  module KestrelMemoryGauntlet
    SW_K1_WON_6V6            = 481
    SW_KESTREL_MEMORY_CLEAR  = 482   # Best-Ending prereq (END_GOLDEN_DAWN) + sole Life Orb

    PHASE1_SHIELD_BOSS_ID    = :KESTREL_K5_SHIELD_1BAR
    PHASE2_ACE_BOSS_ID       = :KESTREL_K5_OVERDRIVE_ACE
    PHASE2_SIZE              = "double"

    # All 6 species have canonical Mega Evolutions; zero overlap with Kaito/Magnus/Marchetti/Bastian.
    PHASE1_ROSTER = [
      { species: :ABSOL,     level: 70, item: :SCOPELENS,    moves: [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :PROTECT] },
      { species: :SCIZOR,    level: 70, item: :METALCOAT,    moves: [:BULLETPUNCH, :XSCISSOR, :CLOSECOMBAT, :PROTECT] },
      { species: :SALAMENCE, level: 71, item: :YACHEBERRY,   moves: [:DRAGONCLAW, :DUALWINGBEAT, :EARTHQUAKE, :PROTECT] },
      { species: :ALAKAZAM,  level: 71, item: :TWISTEDSPOON, moves: [:PSYCHIC, :DAZZLINGGLEAM, :SHADOWBALL, :PROTECT] },
      { species: :MAWILE,    level: 72, item: :FAIRIUMZ,     moves: [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :PROTECT] },
      { species: :GALLADE,   level: 73, item: :GALLADITE,    moves: [:CLOSECOMBAT, :PSYCHOCUT, :LEAFBLADE, :PROTECT] }
    ].freeze

    PHASE2_ROSTER = [
      { species: :ABSOL,     level: 73, item: :DARKINIUMZ,   moves: [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :SUCKERPUNCH] },
      { species: :SCIZOR,    level: 73, item: :STEELIUMZ,    moves: [:IRONHEAD, :BULLETPUNCH, :XSCISSOR, :CLOSECOMBAT] },
      { species: :SALAMENCE, level: 74, item: :DRAGONIUMZ,   moves: [:DRAGONCLAW, :DOUBLEEDGE, :EARTHQUAKE, :DRAGONDANCE] },
      { species: :ALAKAZAM,  level: 74, item: :PSYCHIUMZ,    moves: [:PSYCHIC, :DAZZLINGGLEAM, :FOCUSBLAST, :SHADOWBALL] },
      { species: :MAWILE,    level: 75, item: :FAIRIUMZ,     moves: [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :SWORDSDANCE] },
      { species: :GALLADE,   level: 76, item: :FIGHTINIUMZ,  moves: [:CLOSECOMBAT, :PSYCHOCUT, :NIGHTSLASH, :SWORDSDANCE], ace_shield: true }
    ].freeze

    @active_overdrive = false
    @boss_defs_registered = false
    @last_loaded_kestrel_ver = nil

    def self.register_boss_defs!
      return if @boss_defs_registered || !defined?(Prismfall::Bosses)
      if !Prismfall::Bosses.exists?(PHASE1_SHIELD_BOSS_ID)
        Prismfall::Bosses.register(PHASE1_SHIELD_BOSS_ID, {
          :bars            => 2, # 1 Rift Shield
          :status_immunity => false,
          :can_run         => false,
          :break_message   => "{1}'s memory-shield shattered in a spray of prism light!"
        })
      end
      if !Prismfall::Bosses.exists?(PHASE2_ACE_BOSS_ID)
        Prismfall::Bosses.register(PHASE2_ACE_BOSS_ID, {
          :bars            => 2, # Ace Mega Gallade keeps 1 Rift Shield in Phase 2
          :status_immunity => true,
          :can_run         => false,
          :break_message   => "Gallade's blade rang like the Wayfarer bell — its shield broke!"
        })
      end
      @boss_defs_registered = true
    end

    # Captures exact 6v6 K1 teams when player fights Kestrel K1 with 6 mons vs 6 mons.
    def self.capture_k1_snapshot!(player_party, kestrel_party)
      return false if !$PokemonGlobal || !player_party || !kestrel_party
      p_valid = player_party.select { |p| p && !p.egg? }
      k_valid = kestrel_party.select { |p| p && !p.egg? }
      return false if p_valid.length != 6 || k_valid.length != 6
      $PokemonGlobal.pf_kestrel_k1_snapshot = {
        :player  => p_valid.map { |p| Marshal.dump(p) },
        :kestrel => k_valid.map { |p| Marshal.dump(p) }
      }
      return true
    end

    def self.mark_k1_victory_6v6!
      return false if !$game_switches || !$PokemonGlobal
      snap = $PokemonGlobal.pf_kestrel_k1_snapshot
      return false if !snap || snap[:player].length != 6 || snap[:kestrel].length != 6
      $game_switches[SW_K1_WON_6V6] = true
      return true
    end

    def self.note_kestrel_loaded!(ver)
      @last_loaded_kestrel_ver = ver
    end

    def self.note_battle_ended!(decision)
      return if @last_loaded_kestrel_ver.nil?
      ver = @last_loaded_kestrel_ver
      @last_loaded_kestrel_ver = nil
      # Track defeats in prior Kestrel bouts (K1..K4: versions 0, 10..49)
      if decision != 1 && $PokemonGlobal && ver < 50
        $PokemonGlobal.pf_kestrel_lost_bout = true
      end
    end

    def self.eligible_for_secret_k5?
      return false if !$PokemonGlobal || !$game_switches
      snap = $PokemonGlobal.pf_kestrel_k1_snapshot
      return false if !snap || snap[:player].length != 6 || snap[:kestrel].length != 6
      return false if !$game_switches[SW_K1_WON_6V6]
      return false if $PokemonGlobal.pf_kestrel_lost_bout
      # Max Kestrel Relationship check (Bond >= 6 max Ch12 threshold)
      if defined?(Prismfall::Narrative) && Prismfall.respond_to?(:state)
        bonds = (Prismfall.state.narrative[:bonds] rescue nil)
        return false if bonds && bonds[:KESTREL].to_i < 6
      end
      return true
    end

    def self.build_pkmn(spec, shield_id: nil, pre_mega: false)
      p = Pokemon.new(spec[:species], spec[:level])
      p.forget_all_moves
      spec[:moves].each { |m| p.learn_move(m) }
      p.item = spec[:item]
      GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
      p.makeMega if pre_mega && p.respond_to?(:makeMega)
      Prismfall::Bosses.make_boss(p, shield_id) if shield_id && defined?(Prismfall::Bosses)
      p.calc_stats
      p.heal
      return p
    end

    def self.build_trainer(name, party, allow_mega: false, young: false)
      tr_type = (young && GameData::TrainerType.exists?(:RIVAL_KESTREL_YOUNG)) ? :RIVAL_KESTREL_YOUNG : :RIVAL_KESTREL
      tr = NPCTrainer.new(name, tr_type)
      tr.party = party
      tr.items = allow_mega ? [:MEGARING] : []
      return tr
    end

    def self.fracture_transition(to_past:)
      if defined?(pbSEPlay)
        se = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/PF_K5_Memory_Fracture")) ? "PF_K5_Memory_Fracture" : (to_past ? "Flash" : "Battle damage super")
        pbSEPlay(se, 95, to_past ? 95 : 112) rescue nil
      end
      if defined?($game_screen) && $game_screen
        $game_screen.start_flash(to_past ? Color.new(255, 212, 128, 220) : Color.new(120, 210, 255, 220), 18)
        18.times { Graphics.update if defined?(Graphics) }
      end
    end

    def self.overdrive_active?
      return !!@active_overdrive
    end

    def self.run_stage(trainer, size:, field:, can_lose:, music: nil)
      setBattleRule(size)
      setBattleRule("field", field) if defined?(FieldEffects) && field
      setBattleRule("canLose") if can_lose
      setBattleRule("noExp") if can_lose
      $PokemonGlobal.nextBattleBGM = music if music && $PokemonGlobal
      decision = TrainerBattle.start_core(trainer)
      return decision == 1
    end

    # Full 5-Stage Phase 1 + Resonance Gauntlet Shatter Cutscene + Phase 2 All-Mega/6-Z-Move Rematch
    def self.run
      register_boss_defs!
      snap = $PokemonGlobal ? $PokemonGlobal.pf_kestrel_k1_snapshot : nil
      return false if !snap || snap[:player].length != 6 || snap[:kestrel].length != 6

      saved_present_party = $player.party.map { |p| Marshal.dump(p) }
      p_k1 = snap[:player].map { |b| Marshal.load(b) }.shuffle
      k_k1 = snap[:kestrel].map { |b| Marshal.load(b) }.shuffle
      p_k1.each(&:heal)
      k_k1.each(&:heal)

      @active_overdrive = false
      begin
        # STAGE 1A: Present Double Battle (Mons #1 & #2, 1 Rift Shield each)
        w1 = PHASE1_ROSTER[0..1].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        return false if !run_stage(build_trainer("Kestrel", w1), size: "double", field: :STORMFRONT, can_lose: false)
        present_state = $player.party.map { |p| Marshal.dump(p) }

        # STAGE 1B: Past K1 Flashback (3v3 Singles, Group A; either side losing 3 snaps back!)
        fracture_transition(to_past: true)
        $player.party = p_k1[0..2]
        run_stage(build_trainer("Kestrel", k_k1[0..2], young: true), size: "single", field: :MEADOW, can_lose: true)

        # STAGE 1C: Snap Back to Present Double Battle (Mons #3 & #4, 1 Rift Shield each)
        fracture_transition(to_past: false)
        $player.party = present_state.map { |b| Marshal.load(b) }
        w2 = PHASE1_ROSTER[2..3].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        return false if !run_stage(build_trainer("Kestrel", w2), size: "double", field: :STORMFRONT, can_lose: false)
        present_state = $player.party.map { |p| Marshal.dump(p) }

        # STAGE 1D: Second Past K1 Flashback (3v3 Singles, Group B — the other 3 mons!)
        fracture_transition(to_past: true)
        $player.party = p_k1[3..5]
        run_stage(build_trainer("Kestrel", k_k1[3..5], young: true), size: "single", field: :MEADOW, can_lose: true)

        # STAGE 1E: Final Present Double Battle (Mon #5 Fairium Z + Mon #6 Ace Mega Gallade, 1 Rift Shield each)
        fracture_transition(to_past: false)
        $player.party = present_state.map { |b| Marshal.load(b) }
        w3 = PHASE1_ROSTER[4..5].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        return false if !run_stage(build_trainer("Kestrel", w3, allow_mega: true), size: "double", field: :STORMFRONT, can_lose: false)

        # MID-GAUNTLET ADVANCED ANIMATION CUTSCENE (Resonance Gauntlet Shatter!)
        if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kestrel_gauntlet_shatter)
          PrismfallCutscenes.kestrel_gauntlet_shatter
        end
        $player.party.each(&:heal)

        # PHASE 2: All-6 Pre-Mega Evolved + 1 Z-Move EACH (ONLY Ace #6 has 1 Rift Shield!)
        @active_overdrive = true
        p2_party = PHASE2_ROSTER.map do |s|
          build_pkmn(s, shield_id: (s[:ace_shield] ? PHASE2_ACE_BOSS_ID : nil), pre_mega: true)
        end
        won = run_stage(build_trainer("Kestrel", p2_party), size: PHASE2_SIZE, field: :STORMFRONT, can_lose: false)
        return false if !won

        # POST-BATTLE EMOTIONAL SCENE + SOLE LIFE ORB + END_GOLDEN_DAWN PREREQ
        if defined?(pbMessage)
          pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: My mother called this a Life Orb. Every swing burns a tenth of your pulse."))
          pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: I wore Voss's iron over it for twelve years thinking pain proved I cared."))
          pbMessage(_INTL("\\pf[KESTREL,neutral]Kestrel: Keep it. You know how to hold fire without hating yourself for it."))
          pbMessage(_INTL("Juno kneels beside him without a word and ties her green ribbon around his scraped wrist. He doesn't pull away."))
        end
        $game_switches[SW_KESTREL_MEMORY_CLEAR] = true if $game_switches
        pbReceiveItem(:LIFEORB) if defined?(pbReceiveItem)
        return true
      ensure
        @active_overdrive = false
        if $player && ($player.party.equal?(p_k1[0..2]) || $player.party.equal?(p_k1[3..5]))
          $player.party = saved_present_party.map { |b| Marshal.load(b) }
        end
      end
    end
  end
end

# Automatic K1 6v6 Snapshot Capture & K1-K4 Win-Streak Hook
EventHandlers.add(:on_trainer_load, :prismfall_kestrel_k1_snapshot,
  proc { |trainer|
    next if !trainer || trainer.trainer_type != :RIVAL_KESTREL
    ver = trainer.respond_to?(:version) ? trainer.version.to_i : 0
    Prismfall::KestrelMemoryGauntlet.note_kestrel_loaded!(ver)
    # K1 uses rival battle 1 (versions 10..12 or 0)
    if [0, 10, 11, 12].include?(ver) && $player && $player.party
      Prismfall::KestrelMemoryGauntlet.capture_k1_snapshot!($player.party, trainer.party)
    end
  }
)

EventHandlers.add(:on_end_battle, :prismfall_kestrel_k1_victory_flag,
  proc { |decision, _canLose|
    Prismfall::KestrelMemoryGauntlet.note_battle_ended!(decision)
    next if decision != 1 || !$game_switches
    if !$game_switches[Prismfall::KestrelMemoryGauntlet::SW_K1_WON_6V6] &&
       $PokemonGlobal && $PokemonGlobal.pf_kestrel_k1_snapshot
      Prismfall::KestrelMemoryGauntlet.mark_k1_victory_6v6!
    end
  }
)

Prismfall::KestrelMemoryGauntlet.register_boss_defs!
