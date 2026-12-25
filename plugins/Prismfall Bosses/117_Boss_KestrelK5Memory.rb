#===============================================================================
# Prismfall Bosses - 117 Kestrel Act 5 Pre-Festival Secret Dual-Timeline Gauntlet
# ("The Blades That Remember" — Kakashi vs. Obito Easter Egg · Normal & Ruin)
#-------------------------------------------------------------------------------
# Unlocks in ACT 5 (Chapter 20) BEFORE the Festival / Final Crown:
#   - Normal Route: HIDDEN in Basilica Crypts (Map 485, secluded southern catwalk
#     behind Princess Maren's Tomb [18, 32], BEFORE Day 1 Opening Ceremony S156 /
#     V141 >= 2; Kestrel vanishes once the Festival opens, leaving only scorch-marks!)
#   - Ruin Route:   Ch20 Siege of the Eighteen Gates (Map 482, RG6 Bout 4/4 —
#     before RG7 Final Crown; Festival is cancelled on Ruin Route!)
#
# Power Tuning: ALL of Kestrel's Present Pokémon (Phase 1, Phase 2, Phase 3) are
# Lv 100 against the player's Act 5 pre-Festival / Festival Cap of Lv 90-95, fought
# under FORCED SET MODE on the high-stakes Deux-Finalis-inspired :ECLIPSE_FINALIS
# field!
#
# Eligibility:
#   1. Player entered & won K1 with a full team of 6 vs. Kestrel's full team of 6
#      (both 6-mon parties serialized into $PokemonGlobal.pf_kestrel_k1_snapshot).
#   2. Player stayed undefeated across prior Kestrel bouts (K1..K7).
#   3. Normal Route only:
#      - Maxed Kestrel Bond (>= 6).
#      - BEFORE the Festival starts (!festival_started?: !S156 && V141 < 2 && V103 < 1).
#        Hard-locked once Festival Day 1 begins!
#      (Ruin Route triggers even if Act IV-V Ruin choices broke his Bond.)
#
# Phase 1: 5-Stage Seamless Present Doubles (Lv 100, :ECLIPSE_FINALIS, 1 Rift
#          Shield each) <-> Past K1 3v3 Singles (:MEADOW) Flashback Gauntlet:
#          - Stage 1A opens with Kestrel's real Poké Ball throw + 9-Beat intro!
#          - Forced SET MODE across the entire gauntlet.
#          - After Present's first 2 mons are KO'd -> live-frame timeline
#            conversion into Past K1 (3 mons) -> after 3 mons are defeated ->
#            live-frame timeline conversion back to Present (next 2 mons),
#            repeated cleanly for the other 2 conversions (4 conversions total).
#          - Zero "You defeated Lone Blade Kestrel!" spam; zero black blinks;
#            dramatic on-platform post-stage dialogue after every wave.
# Intermission (Rejuvenation V14 Damien/Nim-style 3-Act Setpiece):
#          - Advanced Animation #1 (Gauntlet overload, 6-orb 3D orbital vortex,
#            Eclipse lightning & camera zoom)
#          - -> Pic Text Full-Screen Shatter CG (dialogue on art, ZERO portrait,
#            ZERO narration, 6-Orb beam shatter)
#          - -> Advanced Animation #2 (Shattered iron shards, bare-wristed
#            awakening, rotating 6-point Mega Hexagram + VS Overdrive Cut-In!)
# Phase 2: 6v6 SINGLES All-Mega + 6 Z-Moves Climax (ALL Lv 100, :ECLIPSE_FINALIS):
#          - Kestrel throws his Poké Ball; each mon emerges in base form and
#            IMMEDIATELY triggers Special Overdrive Action: live EBDX Mega
#            Evolution + tailored Stat Boost(s)!
#          - Ace #6 Mega Gallade carries a Rift Shield (+ last-stand surge).
# Phase 3: SURPRISE IMMEDIATE CONTINUATION — AEGISLASH ("Morwen") TAKES THE STAGE!
#          - The instant Phase 2 Mega Gallade falls, Morwen's golden Aegislash
#            descends onto the battlefield on its own and IMMEDIATELY continues
#            the fight against your exact surviving team (ZERO heal, ZERO reset!)
#            as a 3-Bar Sovereign Boss (Lv 100, Stance Change, Weakness Policy)!
# Post-Battle: Pure spoken scene (zero narration) -> awards the SOLE LIFEORB
#          in Prismfall (usable throughout the Festival!) and sets
#          SW_KESTREL_MEMORY_CLEAR (971) for sole Life Orb, dynamic Day-6 K8 &
#          Post-Game Dawn Spar!
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_kestrel_k1_snapshot
  attr_accessor :pf_kestrel_lost_bout
end

module Prismfall
  module KestrelMemoryGauntlet
    SW_K1_WON_6V6            = 970   # Dedicated switch (avoids Gym 16 Vault Door 481 collision!)
    SW_KESTREL_MEMORY_CLEAR  = 971   # Sole Life Orb + dynamic Day-6 K8 + Post-Game Dawn Spar (avoids Gym 16 482!)
    SW_FESTIVAL_STARTED      = 156   # S156 CH20_CEREMONY_DONE (locks Normal Route spar!)
    VAR_CH20_STEP            = 141   # V141 >= 2 => Day 1 Opening Ceremony started
    VAR_FESTIVAL_DAY         = 103   # V103 >= 1 => Festival Day 1+

    PRESENT_FIELD            = :ECLIPSE_FINALIS
    PHASE1_SHIELD_BOSS_ID    = :KESTREL_K5_SHIELD_1BAR
    PHASE2_ACE_BOSS_ID       = :KESTREL_K5_OVERDRIVE_ACE
    PHASE3_AEGISLASH_BOSS_ID = :KESTREL_AEGISLASH_FINALE
    PHASE2_SIZE              = "single"
    PHASE3_SIZE              = "single"

    # Act 5 Pre-Festival Superboss (ALL Lv 100 vs. Player Cap 90-95!):
    # Phase 1 Present Roster (252/252 EVs, 1 Rift Shield each, tuned to exploit :ECLIPSE_FINALIS!).
    # All 6 species have canonical Mega Evolutions; zero overlap with Kaito/Magnus/Marchetti/Bastian.
    PHASE1_ROSTER = [
      { species: :ABSOL,     level: 100, item: :SCOPELENS,  ability: :SUPERLUCK,
        evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :SUCKERPUNCH] },
      { species: :SCIZOR,    level: 100, item: :OCCABERRY,  ability: :TECHNICIAN,
        evs: { HP: 252, ATTACK: 252, DEFENSE: 4 },
        moves: [:BULLETPUNCH, :XSCISSOR, :IRONHEAD, :CLOSECOMBAT] },
      { species: :SALAMENCE, level: 100, item: :YACHEBERRY, ability: :INTIMIDATE,
        evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:DRAGONCLAW, :DUALWINGBEAT, :EARTHQUAKE, :FIREBLAST] },
      { species: :ALAKAZAM,  level: 100, item: :FOCUSSASH,  ability: :MAGICGUARD,
        evs: { SPECIAL_ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:PSYCHIC, :SHADOWBALL, :FOCUSBLAST, :DAZZLINGGLEAM] },
      { species: :MAWILE,    level: 100, item: :FAIRIUMZ,   ability: :INTIMIDATE,
        evs: { HP: 252, ATTACK: 252, SPECIAL_DEFENSE: 4 },
        moves: [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :FIREFANG] },
      { species: :GALLADE,   level: 100, item: :GALLADITE,  ability: :SHARPNESS,
        evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:SACREDSWORD, :PSYCHOCUT, :LEAFBLADE, :NIGHTSLASH] }
    ].freeze

    # Act 5 Phase 2 (6v6 SINGLES, ALL Lv 100 vs. Player Cap 90-95!):
    # Sent out in BASE form holding 6 distinct Z-Crystals; immediately Mega Evolves LIVE +
    # gains its tailored Resonance Overdrive Stat Boost(s)!
    PHASE2_ROSTER = [
      { species: :ABSOL,     level: 100, item: :DARKINIUMZ,  ability: :SUPERLUCK,
        evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :SUCKERPUNCH],
        boosts: { ATTACK: 1, SPEED: 1 },
        bark: "Kestrel: No limiters left—Absol, carve straight through!" },
      { species: :SCIZOR,    level: 100, item: :STEELIUMZ,   ability: :TECHNICIAN,
        evs: { HP: 252, ATTACK: 252, DEFENSE: 4 },
        moves: [:BULLETPUNCH, :IRONHEAD, :XSCISSOR, :CLOSECOMBAT],
        boosts: { ATTACK: 1, DEFENSE: 1 } },
      { species: :SALAMENCE, level: 100, item: :DRAGONIUMZ,  ability: :INTIMIDATE,
        evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:DRAGONCLAW, :DOUBLEEDGE, :EARTHQUAKE, :FIREBLAST],
        boosts: { ATTACK: 1, SPEED: 1 } },
      { species: :ALAKAZAM,  level: 100, item: :PSYCHIUMZ,   ability: :MAGICGUARD,
        evs: { SPECIAL_ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:PSYCHIC, :SHADOWBALL, :FOCUSBLAST, :DAZZLINGGLEAM],
        boosts: { SPECIAL_ATTACK: 1, SPEED: 1 } },
      { species: :MAWILE,    level: 100, item: :FAIRIUMZ,    ability: :INTIMIDATE,
        evs: { HP: 252, ATTACK: 252, SPECIAL_DEFENSE: 4 },
        moves: [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :FIREFANG],
        boosts: { DEFENSE: 1, SPECIAL_DEFENSE: 1 },
        bark: "Kestrel: Still breathing? Good—Mawile, hold the line!" },
      { species: :GALLADE,   level: 100, item: :FIGHTINIUMZ, ability: :SHARPNESS,
        evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:SACREDSWORD, :PSYCHOCUT, :NIGHTSLASH, :LEAFBLADE],
        ace_shield: true,
        boosts: { ATTACK: 1, DEFENSE: 1, SPECIAL_DEFENSE: 1, SPEED: 1 },
        bark: "Kestrel: Everything from Wayfarer Meadow to right here—Gallade, ALL OF IT!" }
    ].freeze

    # Act 5 Phase 3 Surprise Immediate Continuation: Kestrel's Aegislash ("Morwen")!
    # 3 Shield Pips (bars: 3):
    #   Bar 1: Standard Aegislash -> Shield Break #1 LIVE Mega Evolution into Custom
    #          Eclipse Sovereign Aegislash (+1 Atk/Def/SpD/Spe unified surge)
    #   Bar 2: Mega Eclipse Sovereign -> Shield Break #2 crisp 1-beat Sovereign Surge (+1 Atk/+1 Spe)
    #   Final Bar 3: Final stand!
    PHASE3_AEGISLASH_SPEC = {
      species: :AEGISLASH,
      name: "Morwen",
      level: 100,
      item: :SPOOKYPLATE,
      ability: :STANCECHANGE,
      evs: { HP: 252, ATTACK: 252, SPECIAL_DEFENSE: 4 },
      moves: [:KINGSSHIELD, :SHADOWCLAW, :SACREDSWORD, :SHADOWSNEAK]
    }.freeze

    STAGE_END_DIALOGUE = {
      normal: {
        stage_1a: [],
        stage_1b: [],
        stage_1c: [],
        stage_1d: [],
        stage_1e: [],
        stage_2: [
          "Kestrel: ...All six down. Even with the iron gone..."
        ],
        stage_3: [
          "Kestrel: ...Thank you, Mum. And thank you, \\PN. I finally feel like myself again."
        ]
      },
      ruin: {
        stage_1a: [],
        stage_1b: [],
        stage_1c: [],
        stage_1d: [],
        stage_1e: [],
        stage_2: [
          "Kestrel: ...All six down. Still wasn't enough to slow you down..."
        ],
        stage_3: [
          "Kestrel: ...Even my mother's blade couldn't pull you back. Go on, then—finish burning the sky."
        ]
      }
    }.freeze

    @active_overdrive = false
    @aegislash_mega_evolved = false
    @active_stage_kind = nil      # nil | :open | :present_throw | :split | :overdrive | :aegislash
    @active_stage_key  = nil      # :stage_1a .. :stage_3
    @active_route      = :normal  # :normal | :ruin
    @overdrive_done    = {}
    @boss_defs_registered = false
    @last_loaded_kestrel_ver = nil
    @transition_mode = nil        # nil | :enter | :vs_reenter | :seamless | :exit_to_intermission | :exit
    @curtain_vp = nil
    @curtain_sp = nil
    @curtain_snap = nil
    @last_active_indices = nil
    @saved_map_bgm = nil
    @saved_map_bgs = nil
    @map_audio_saved = false

    def self.transition_mode;  @transition_mode;  end
    def self.active_stage?;    !@active_stage_kind.nil?; end
    def self.stage_kind;       @active_stage_kind; end
    def self.active_stage_key; @active_stage_key; end
    def self.active_route;     @active_route; end
    def self.overdrive_active?; !!@active_overdrive; end
    def self.aegislash_mega_evolved?; !!@aegislash_mega_evolved; end
    def self.set_aegislash_mega_evolved!(val); @aegislash_mega_evolved = !!val; end
    def self.last_active_indices; @last_active_indices; end
    def self.record_active_indices!(arr); @last_active_indices = arr; end

    def self.opening_challenge_line
      if @active_route == :ruin
        return "Kestrel refuses to let you pass the Eighteen Gates!"
      end
      return "Kestrel wants to settle the score once and for all!"
    end

    def self.opening_dialogue_line
      if @active_route == :ruin
        return "Kestrel: Every stone behind me is someone who bled for this city—try to walk through me!"
      end
      return "Kestrel: Twelve years of carrying Voss's iron—show me you still remember how to break my guard!"
    end

    def self.suppress_victory_fanfare?
      return active_stage?
    end

    def self.stage_end_lines
      return [] if !@active_stage_key
      pack = STAGE_END_DIALOGUE[@active_route] || STAGE_END_DIALOGUE[:normal]
      return Array(pack[@active_stage_key])
    end

    # Look up a species' Mega Evolution form directly (works even while holding a Z-Crystal!).
    def self.mega_form_for(species)
      return 0 if !defined?(GameData::Species)
      GameData::Species.each do |data|
        return data.form if data.species == species && data.unmega_form == 0 && data.mega_stone
      end
      return 0
    end

    def self.phase2_spec_for(species)
      PHASE2_ROSTER.find { |s| s[:species] == species }
    end

    def self.save_map_audio!
      return if @map_audio_saved
      if defined?($game_system) && $game_system.is_a?(Game_System)
        @saved_map_bgs = $game_system.getPlayingBGS
        @saved_map_bgm = $game_system.getPlayingBGM
        $game_system.bgm_pause
        $game_system.bgs_pause
        if defined?($game_temp) && $game_temp && $game_temp.memorized_bgm
          @saved_map_bgm = $game_temp.memorized_bgm
          $game_system.bgm_position = $game_temp.memorized_bgm_position
        end
        @map_audio_saved = true
      end
    end

    def self.restore_map_audio!
      return if !@map_audio_saved
      if defined?($game_system) && $game_system.is_a?(Game_System)
        $game_system.bgm_resume(@saved_map_bgm)
        $game_system.bgs_resume(@saved_map_bgs)
      end
      @saved_map_bgm = nil
      @saved_map_bgs = nil
      @map_audio_saved = false
    end

    #---------------------------------------------------------------------------
    # Seamless Zero-Black Curtain & Live-Frame Snapshot System (z = 100_020):
    # Sits strictly above EBDX (99_999) and pbPushFade/pbPopFade so transitions
    # freeze & morph the LIVE battlefield directly without ever blinking black!
    #---------------------------------------------------------------------------
    def self.ensure_curtain!
      return false if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap)
      if !@curtain_vp || @curtain_vp.disposed?
        @curtain_vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @curtain_vp.z = 100_020
      end
      if !@curtain_sp || @curtain_sp.disposed?
        @curtain_sp = Sprite.new(@curtain_vp)
      end
      @curtain_sp.visible = true
      @curtain_sp.opacity = 255
      return true
    end

    def self.set_curtain_color!(col = Color.new(0, 0, 0, 255))
      return if !ensure_curtain!
      bmp = Bitmap.new(Graphics.width, Graphics.height)
      bmp.fill_rect(0, 0, Graphics.width, Graphics.height, col)
      old = @curtain_sp.bitmap
      @curtain_sp.bitmap = bmp
      old.dispose if old && !old.disposed? && old != @curtain_snap
    end

    def self.raise_curtain!
      set_curtain_color!(Color.new(0, 0, 0, 255))
    end

    # Capture the LIVE ending battle frame directly onto the curtain (ZERO black blink!)
    def self.capture_live_curtain!
      return nil if !defined?(Graphics) || !Graphics.respond_to?(:snap_to_bitmap)
      return nil if !ensure_curtain!
      @curtain_sp.visible = false
      snap = Graphics.snap_to_bitmap
      old_snap = @curtain_snap
      old_bmp  = @curtain_sp.bitmap
      @curtain_snap = snap
      @curtain_sp.bitmap = snap
      @curtain_sp.opacity = 255
      @curtain_sp.visible = true
      old_bmp.dispose if old_bmp && !old_bmp.disposed? && old_bmp != snap && old_bmp != old_snap
      old_snap.dispose if old_snap && !old_snap.disposed? && old_snap != snap
      return snap
    end

    def self.live_snapshot
      (@curtain_snap && !@curtain_snap.disposed?) ? @curtain_snap : nil
    end

    # Smoothly dissolve the held flash/curtain straight onto the live incoming Battle::Scene!
    def self.dissolve_curtain!(frames = 14, scene = nil)
      return if !@curtain_sp || @curtain_sp.disposed?
      frames = 1 if frames < 1
      frames.times do |i|
        @curtain_sp.opacity = [(255 * (1.0 - (i + 1).to_f / frames)).round, 0].max
        if scene && scene.respond_to?(:wait)
          scene.wait(1, true)
        elsif defined?(Graphics)
          Graphics.update
        end
      end
      lower_curtain!
    end

    def self.lower_curtain!
      if @curtain_sp && !@curtain_sp.disposed?
        bmp = @curtain_sp.bitmap
        @curtain_sp.dispose
        bmp.dispose if bmp && !bmp.disposed? && bmp != @curtain_snap
      end
      if @curtain_snap && !@curtain_snap.disposed?
        @curtain_snap.dispose
      end
      @curtain_vp.dispose if @curtain_vp && !@curtain_vp.disposed?
      @curtain_sp = nil
      @curtain_snap = nil
      @curtain_vp = nil
    end

    def self.register_boss_defs!
      return if @boss_defs_registered || !defined?(Prismfall::Bosses)
      if !Prismfall::Bosses.exists?(PHASE1_SHIELD_BOSS_ID)
        Prismfall::Bosses.register(PHASE1_SHIELD_BOSS_ID, {
          :bars            => 2, # 1 Rift Shield
          :status_immunity => false,
          :can_run         => false,
          :vfx_theme       => :prism,
          :break_message   => "{1}'s memory-shield shattered in a spray of eclipse light!"
        })
      end
      if !Prismfall::Bosses.exists?(PHASE2_ACE_BOSS_ID)
        Prismfall::Bosses.register(PHASE2_ACE_BOSS_ID, {
          :bars            => 2, # Ace Mega Gallade keeps 1 Rift Shield in Phase 2
          :status_immunity => true,
          :can_run         => false,
          :vfx_theme       => :overdrive,
          :break_message   => "Gallade's blade rang like the Wayfarer bell — its shield shattered!",
          :on_break        => { :stats => { :ATTACK => 1, :SPEED => 1 }, :cure_status => :all }
        })
      end
      if !Prismfall::Bosses.exists?(PHASE3_AEGISLASH_BOSS_ID)
        Prismfall::Bosses.register(PHASE3_AEGISLASH_BOSS_ID, {
          :bars            => 3, # 3 Shield Pips on HUD: Bar 1 Standard Aegislash -> Live Mega Evolution -> Bar 2 Mega -> Break #2 Sovereign Surge -> Final Bar 3!
          :status_immunity => true,
          :can_run         => false,
          :vfx_theme       => :overdrive,
          :break_message   => "Morwen's shield shattered—blazing Resonance surged between Kestrel and his blade!",
          :on_break        => { :cure_status => :all }
        })
      end
      @boss_defs_registered = true
    end

    def self.first_fight_bgm
      if defined?(FileTest) && FileTest.respond_to?(:audio_exist?) &&
         FileTest.audio_exist?("Audio/BGM/Battle - Kestrel Unbound")
        return "Battle - Kestrel Unbound"
      end
      return "Battle - Kestrel"
    end

    def self.last_stand_bgm
      if defined?(FileTest) && FileTest.respond_to?(:audio_exist?) &&
         FileTest.audio_exist?("Audio/BGM/Battle - Kestrel Unbound")
        return "Battle - Kestrel Unbound"
      end
      return "Battle - Boss Final Bar"
    end

    def self.post_battle_bgm
      if defined?(FileTest) && FileTest.respond_to?(:audio_exist?) &&
         FileTest.audio_exist?("Audio/BGM/Mood - Kestrel Dawn")
        return "Mood - Kestrel Dawn"
      end
      return nil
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
      base_ver = ver % 100
      if decision != 1 && $PokemonGlobal && base_ver < 80
        $PokemonGlobal.pf_kestrel_lost_bout = true
      end
    end

    def self.festival_started?
      return true if $game_switches && $game_switches[SW_FESTIVAL_STARTED]
      return true if $game_variables && $game_variables[VAR_CH20_STEP].to_i >= 2
      return true if $game_variables && $game_variables[VAR_FESTIVAL_DAY].to_i >= 1
      if defined?(Prismfall::Festival) && Prismfall::Festival.respond_to?(:started?)
        return true if Prismfall::Festival.started?
      end
      return false
    end

    def self.eligible_for_secret_fight?(route: :normal)
      return false if !$PokemonGlobal || !$game_switches
      return false if $game_switches[SW_KESTREL_MEMORY_CLEAR]
      return false if route != :ruin && festival_started?
      snap = $PokemonGlobal.pf_kestrel_k1_snapshot
      return false if !snap || snap[:player].length != 6 || snap[:kestrel].length != 6
      return false if !$game_switches[SW_K1_WON_6V6]
      return false if $PokemonGlobal.pf_kestrel_lost_bout
      if route != :ruin && defined?(Prismfall::Narrative) && Prismfall.respond_to?(:state)
        if defined?(Prismfall::Narrative::Bonds) && Prismfall::Narrative::Bonds.respond_to?(:get)
          return false if Prismfall::Narrative::Bonds.get(:KESTREL).to_i < 6
        else
          bonds = (Prismfall.state.narrative[:bonds] rescue nil)
          return false if bonds && bonds[:KESTREL].to_i < 6
        end
      end
      return true
    end

    def self.eligible_for_secret_k5?(route: :normal)
      eligible_for_secret_fight?(route: route)
    end

    def self.build_pkmn(spec, shield_id: nil, pre_mega: false)
      p = Pokemon.new(spec[:species], spec[:level])
      p.name = spec[:name] if spec[:name]
      p.forget_all_moves
      spec[:moves].each { |m| p.learn_move(m) }
      p.item = spec[:item]
      p.ability = spec[:ability] if spec[:ability]
      GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
      if spec[:evs].is_a?(Hash)
        spec[:evs].each { |stat_id, val| p.ev[stat_id] = val if p.ev.key?(stat_id) }
      end
      if pre_mega
        mf = mega_form_for(spec[:species])
        p.form = mf if mf > 0
      end
      Prismfall::Bosses.make_boss(p, shield_id) if shield_id && defined?(Prismfall::Bosses)
      p.calc_stats
      p.heal
      return p
    end

    def self.build_trainer(name, party, allow_mega: false, young: false, overdrive: false)
      tr_type = if overdrive && GameData::TrainerType.exists?(:RIVAL_KESTREL_OVERDRIVE)
                  :RIVAL_KESTREL_OVERDRIVE
                elsif young && GameData::TrainerType.exists?(:RIVAL_KESTREL_YOUNG)
                  :RIVAL_KESTREL_YOUNG
                else
                  :RIVAL_KESTREL
                end
      tr = NPCTrainer.new(name, tr_type)
      tr.party = party
      tr.items = allow_mega ? [:MEGARING] : []
      tr.lose_text = "" if tr.respond_to?(:lose_text=)
      return tr
    end

    # Preserve which player Pokémon were actively standing on the field across
    # seamless timeline conversions (1A -> 1C -> 1E) and Phase 2 -> Phase 3 Aegislash!
    def self.reorder_party_preserving_leads!(party, lead_indices)
      return party if !party || party.empty? || !lead_indices || lead_indices.empty?
      chosen = []
      lead_indices.each do |idx|
        next if !idx.is_a?(Integer) || idx < 0 || idx >= party.length
        pk = party[idx]
        next if !pk || pk.egg? || pk.fainted? || chosen.include?(idx)
        chosen.push(idx)
      end
      return party if chosen.empty?
      rest = (0...party.length).reject { |i| chosen.include?(i) }
      reordered = (chosen + rest).map { |i| party[i] }
      party.replace(reordered)
      return party
    end

    # Eclipse Finalis takes one stage of every non-Mega's strongest stat at the
    # end of every turn, and its light moves blind (148_Field_EclipseFinalis.rb).
    # The eclipse is the Gauntlet's own, so what the Gauntlet touches is wrapped in
    # a corona, the same one a Magical Seed gives its holder: what was taken comes
    # back, nothing more is taken while it stays in, and its eyes stay clear. (The name is from
    # the field's second version, which had a flare; the call sites are unchanged.)
    def self.ward_from_flare!(battle, battlers)
      return if !defined?(FieldEffects::Eclipse) || !FieldEffects::Eclipse.on?(battle)
      Array(battlers).each do |b|
        FieldEffects::Eclipse.ward(battle, b) if b && !b.fainted?
      end
    end

    # Battle-start Special Mechanic on Stage 1A (:open):
    # Plays after Field Effect + Abilities + Kestrel's opening line — ignites Eclipse
    # Resonance Guard aura VFX across Kestrel's side and raises Defense & Special Defense (+1).
    def self.trigger_opening_resonance!(battle)
      return if !battle || battle.decision != 0
      foes = battle.allOtherSideBattlers(0).select { |b| b && !b.fainted? }
      return if foes.empty?

      scene = battle.scene
      if scene && scene.respond_to?(:sprites) && defined?(Viewport) && defined?(Sprite) && defined?(Bitmap)
        vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
        vp.z = 99_990
        flash_sp = Sprite.new(vp)
        flash_sp.bitmap = Bitmap.new(Graphics.width, Graphics.height)
        flash_sp.bitmap.fill_rect(0, 0, Graphics.width, Graphics.height, Color.new(255, 206, 128, 255))
        flash_sp.opacity = 0
        vfx = Sprite.new(vp)
        vfx.bitmap = Bitmap.new(Graphics.width, Graphics.height)

        centers = foes.map do |b|
          sp = scene.sprites["pokemon_#{b.index}"] rescue nil
          (sp && !sp.disposed?) ? [sp.x.to_i, (sp.y - 36).to_i] : [360, 148]
        end
        cx = centers.map(&:first).sum / [centers.length, 1].max
        cy = centers.map(&:last).sum / [centers.length, 1].max

        pbSEPlay("Boss Shield Break", 85, 118) rescue (pbSEPlay("Battle recall", 85, 118) rescue nil)
        if FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/PF_SFX_AuraBurst")
          pbSEPlay("PF_SFX_AuraBurst", 84, 106) rescue nil
        end
        begin
          24.times do |f|
            vfx.bitmap.clear
            t = f / 23.0
            flash_sp.opacity = (f < 5) ? ((5 - f) * 32) : 0
            [0.0, 0.25].each_with_index do |delay, ri|
              rt = (t - delay) / (1.0 - delay)
              next if rt <= 0.0 || rt > 1.0
              rad = (16 + rt * 108).round
              alpha = ((1.0 - rt) * 235).to_i
              col = (ri == 0) ? Color.new(255, 186, 76, alpha) : Color.new(212, 98, 255, alpha)
              28.times do |k|
                ang = (k / 28.0) * Math::PI * 2.0
                px = cx + (Math.cos(ang) * rad).round
                py = cy + (Math.sin(ang) * (rad * 0.55)).round
                vfx.bitmap.fill_rect(px - 2, py - 2, 5, 5, col)
              end
            end
            centers.each_with_index do |(bx, by), ci|
              6.times do |m|
                mt = ((f * 2 + m * 7 + ci * 11) % 24) / 24.0
                mx = bx + ((m - 2.5) * 16).round
                my = by + 26 - (mt * 68).round
                ma = ((1.0 - mt) * 220).to_i
                vfx.bitmap.fill_rect(mx - 1, my - 3, 3, 6, Color.new(255, 224, 128, ma))
                vfx.bitmap.fill_rect(mx - 3, my - 1, 7, 2, Color.new(212, 110, 255, ma))
              end
            end
            Graphics.update
          end
        ensure
          [flash_sp, vfx].each do |sp|
            if sp && !sp.disposed?
              sp.bitmap.dispose if sp.bitmap && !sp.bitmap.disposed?
              sp.dispose
            end
          end
          vp.dispose if vp && !vp.disposed?
        end
      end

      battle.pbDisplay(_INTL("Kestrel's Resonance Gauntlet flared! Eclipse armor surged across his side!"))
      foes.each do |b|
        next if b.fainted?
        show_anim = true
        [:DEFENSE, :SPECIAL_DEFENSE].each do |stat_id|
          next if !b.pbCanRaiseStatStage?(stat_id, b)
          b.pbRaiseStatStage(stat_id, 1, b, show_anim)
          show_anim = false
        end
      end
      ward_from_flare!(battle, foes)
    end

    # Battle-start beat on Phase 3 (:aegislash):
    # Standard Aegislash ("Morwen") enters cleanly with ZERO multi-stat popup spam!
    # Its Mega Evolution & single unified stat surge fire when Shield Bar #1 breaks.
    def self.trigger_aegislash_entry!(battle)
      return if !battle || battle.decision != 0
      aegi = battle.allOtherSideBattlers(0).find { |b| b && !b.fainted? }
      return if !aegi
      battle.pbDisplay(_INTL("Morwen returned to Kestrel's side—refusing to let the battle end!"))
    end

    # Live Mid-Battle Mega Evolution when Aegislash's 1st Shield Bar breaks!
    # Standard Aegislash -> EBDX MegaEvolution2 burst -> Custom Eclipse Sovereign Aegislash
    # + ONE unified stat-up animation & ONE crisp message (~2.5s total, zero 30s spam!).
    def self.trigger_aegislash_mega_break!(battle, battler)
      return if !battle || !battler || battler.fainted? || @aegislash_mega_evolved
      if @active_route == :ruin
        battle.pbDisplayPaused(_INTL("Kestrel: Morwen—burn through the veil! MEGA EVOLVE!"))
      else
        battle.pbDisplayPaused(_INTL("Kestrel: Morwen—eclipse everything! MEGA EVOLVE!"))
      end
      @aegislash_mega_evolved = true
      if battle.scene.respond_to?(:pbCommonAnimation)
        battle.pbCommonAnimation("MegaEvolution2", battler)
      end
      if battle.scene && battle.scene.respond_to?(:sprites) && !defined?(EliteBattle)
        sp = battle.scene.sprites["pokemon_#{battler.index}"]
        sp.setPokemonBitmap(battler.pokemon, false) if sp && sp.respond_to?(:setPokemonBitmap)
      end
      battle.scene.pbRefreshOne(battler.index) if battle.scene.respond_to?(:pbRefreshOne)
      battle.pbDisplay(_INTL("Morwen Mega Evolved into Eclipse Sovereign Aegislash!"))

      # Apply Mega Sovereign stats in ONE single animation + ONE single line (no 30s buff spam!)
      raised = false
      [:ATTACK, :DEFENSE, :SPECIAL_DEFENSE, :SPEED].each do |st_id|
        next if battler.stages[st_id] >= 6
        battler.stages[st_id] = [battler.stages[st_id] + 1, 6].min
        raised = true
      end
      if raised
        battle.pbCommonAnimation("StatUp", battler)
        battle.pbDisplay(_INTL("Eclipse Resonance surged through Morwen's Attack, Defense, Sp. Def, and Speed!"))
      end
      ward_from_flare!(battle, battler)   # her Mega: the eclipse's corona gives back what it took
    end

    # Crisp 1-beat Sovereign Desperation Surge when Aegislash's 2nd Shield Bar breaks (-> Final Bar 3)!
    # ONE animation + ONE message (~2s total, zero 30s spam!).
    def self.trigger_aegislash_second_break!(battle, battler)
      return if !battle || !battler || battler.fainted?
      if @active_route == :ruin
        battle.pbDisplayPaused(_INTL("Kestrel: Still standing, Morwen—hold this gate!"))
      else
        battle.pbDisplayPaused(_INTL("Kestrel: Still standing, Morwen—don't give an inch!"))
      end
      raised = false
      [:ATTACK, :SPEED].each do |st_id|
        next if battler.stages[st_id] >= 6
        battler.stages[st_id] = [battler.stages[st_id] + 1, 6].min
        raised = true
      end
      if raised
        battle.pbCommonAnimation("StatUp", battler)
        battle.pbDisplay(_INTL("Eclipse fire blazed across Morwen's blade—its Attack and Speed rose!"))
      end
      ward_from_flare!(battle, battler)
    end

    # Special Action triggered on Phase 2 Singles entry: LIVE Mega Evolution + Stat Boost!
    def self.trigger_overdrive_entry!(battle, battler)
      return if !@active_overdrive || !battle || !battler || !battler.opposes? || battler.fainted?
      pkmn = battler.pokemon
      return if !pkmn || @overdrive_done[pkmn.object_id]
      @overdrive_done[pkmn.object_id] = true

      spec = phase2_spec_for(battler.species)
      mega_form = mega_form_for(battler.species)

      if spec && spec[:bark]
        battle.pbDisplayPaused(spec[:bark])
      end

      if mega_form > 0 && battler.form != mega_form
        old_ability = battler.ability_id
        pkmn.form = mega_form
        battler.form = mega_form
        battler.pbUpdate(true)
        if battle.scene.respond_to?(:pbCommonAnimation)
          battle.pbCommonAnimation("MegaEvolution2", battler)
        end
        if battle.scene.respond_to?(:pbChangePokemon) && !defined?(EliteBattle)
          battle.scene.pbChangePokemon(battler, pkmn)
        end
        battle.scene.pbRefreshOne(battler.index) if battle.scene.respond_to?(:pbRefreshOne)
        mega_name = pkmn.respond_to?(:megaName) ? pkmn.megaName : "Mega #{pkmn.speciesName}"
        battle.pbDisplay(_INTL("Resonance Overdrive! {1} Mega Evolved into {2}!", battler.pbThis, mega_name))
        battler.pbOnLosingAbility(old_ability) if battler.respond_to?(:pbOnLosingAbility)
        battler.pbTriggerAbilityOnGainingIt if battler.respond_to?(:pbTriggerAbilityOnGainingIt)
      end

      if spec && spec[:boosts].is_a?(Hash) && !battler.fainted?
        show_anim = true
        spec[:boosts].each do |stat_id, stages|
          next if !battler.pbCanRaiseStatStage?(stat_id, battler)
          battler.pbRaiseStatStage(stat_id, stages, battler, show_anim)
          show_anim = false
        end
      end
      ward_from_flare!(battle, battler)
    end

    #---------------------------------------------------------------------------
    # LIVE-FRAME TIMELINE CONVERSION TRANSITION (Present <-> Past x4):
    # Operates DIRECTLY on the live frozen ending battlefield snapshot (ZERO
    # fade-to-black / ZERO flat PowerPoint card!):
    #   - Present -> Past: Golden hourglass fracture cracks across the live
    #     Eclipse Finalis screen, desaturating it into warm Wayfarer sepia as
    #     12 opposing Kakashi-vs-Obito glass strips shear apart in golden wind
    #     petals straight into the sunlit Wayfarer Meadow battle!
    #   - Past -> Present: Crimson-violet Eclipse lightning tears the sunlit
    #     Wayfarer Meadow frame apart, shearing the memory strips off-screen
    #     straight back onto the live Eclipse Finalis battlefield!
    #---------------------------------------------------------------------------
    def self.fracture_transition(to_past: true, mode: nil, route: :normal)
      pbMEStop rescue nil
      if defined?(pbSEPlay)
        se = if to_past
               (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/PF_K5_Memory_Fracture")) ? "PF_K5_Memory_Fracture" : "Flash"
             else
               (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Field Shatter")) ? "Field Shatter" : "Battle damage super"
             end
        pbSEPlay(se, 100, to_past ? 96 : 110) rescue nil
        ase = to_past ? "PF_SFX_TimeSkip" : "PF_SFX_TimeResume"
        if FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/#{ase}")
          pbSEPlay(ase, 88, 100) rescue nil
        end
      end
      return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap) || !defined?(Graphics)

      w = Graphics.width
      h = Graphics.height
      snap = live_snapshot
      vp = Viewport.new(0, 0, w, h)
      vp.z = 100_040

      if to_past
        under_col  = Color.new(255, 232, 168, 255) # Warm sunlit Wayfarer gold
        accent_col = Color.new(255, 204,  88, 255)
        flash_col  = Color.new(255, 244, 200, 255)
        end_tone   = Tone.new(26, 6, -54, 155)     # Nostalgic golden sepia wash
      else
        under_col  = Color.new(30, 12, 46, 255)    # Dark Eclipse Finalis void
        accent_col = Color.new(255, 148, 72, 255)
        flash_col  = Color.new(255, 210, 145, 255)
        end_tone   = Tone.new(-20, -35, 30, 80)
      end

      under   = Sprite.new(vp)
      strips  = []
      vfx     = Sprite.new(vp)
      flash   = Sprite.new(vp)
      owned   = []

      begin
        ub = Bitmap.new(w, h)
        ub.fill_rect(0, 0, w, h, under_col)
        owned << ub
        under.bitmap = ub
        under.z = 1

        # Slice the LIVE frozen battlefield into 12 opposing Kakashi-vs-Obito glass strips!
        strip_n = 12
        strip_h = (h.to_f / strip_n).ceil
        if snap && !snap.disposed?
          snap_copy = Bitmap.new(snap.width, snap.height)
          snap_copy.blt(0, 0, snap, snap.rect)
          owned << snap_copy
          strip_n.times do |si|
            sp = Sprite.new(vp)
            sp.bitmap = snap_copy
            sy = si * strip_h
            sh = [strip_h, h - sy].min
            sp.src_rect.set(0, sy, w, sh)
            sp.x = 0
            sp.y = sy
            sp.z = 5
            strips << { sp: sp, dir: (si.even? ? -1 : 1), spd: 1.0 + (si % 3) * 0.28, delay: (si % 4) * 2 }
          end
        end

        vb = Bitmap.new(w, h)
        owned << vb
        vfx.bitmap = vb
        vfx.z = 12

        fb = Bitmap.new(w, h)
        fb.fill_rect(0, 0, w, h, flash_col)
        owned << fb
        flash.bitmap = fb
        flash.opacity = 0
        flash.z = 25

        # Fracture rays radiating from screen center
        cx = w / 2
        cy = h / 2
        rays = [
          [-260, -175], [-115, -195], [65, -195], [235, -150],
          [265, 35], [210, 190], [25, 195], [-175, 190], [-265, 65]
        ]

        44.times do |f|
          pbSEPlay("Mirror Crack", 85, to_past ? 96 : 112) rescue nil if f == 4
          vb.clear

          # Beat 1 (f = 0..14): Lightning fracture veins spider-web across the LIVE battle frame!
          if f < 22
            prog = [(f + 1) / 10.0, 1.0].min
            ra = (f < 14) ? 245 : [245 - (f - 14) * 30, 0].max
            rays.each_with_index do |(dx, dy), ridx|
              steps = (22 * prog).to_i
              steps.times do |s|
                t = s / 22.0
                jit = (((s + ridx) % 3) - 1) * 4
                px = (cx + dx * t + jit).to_i
                py = (cy + dy * t - jit).to_i
                vb.fill_rect(px - 2, py - 2, 5, 5, Color.new(accent_col.red, accent_col.green, accent_col.blue, (ra * 0.65).to_i))
                vb.fill_rect(px - 1, py - 1, 3, 3, Color.new(255, 255, 255, ra))
              end
            end
          end

          # Beat 2 (f = 6..38): Tone shift (sepia / eclipse) + 12 glass strips shear horizontally!
          # Pure visual/audio implication — ZERO explanatory text banner!
          strips.each do |st|
            sp = st[:sp]
            if f < 12
              k = f / 11.0
              sp.tone = Tone.new((end_tone.red * k).to_i, (end_tone.green * k).to_i,
                                 (end_tone.blue * k).to_i, (end_tone.gray * k).to_i)
              sp.x = (f < 7) ? (((f % 2 == 0) ? 3 : -3)) : 0
            else
              sf = [f - 12 - st[:delay], 0].max
              shear = (sf * sf * 0.96 * st[:spd]).round
              sp.x = st[:dir] * shear
              sp.opacity = [255 - sf * 10, 0].max
            end
          end

          # Swirling meadow petals (to_past) OR eclipse shards (to_present)
          18.times do |p|
            pt = ((f * 4 + p * 17) % 44) / 44.0
            px = to_past ? ((w + 30) - (pt * (w + 60)).round) : ((pt * (w + 60)).round - 30)
            py = ((p * 23 + Math.sin(pt * 6.0 + p) * 28).round) % h
            pc = to_past ? ((p.even?) ? Color.new(255, 232, 130, 210) : Color.new(172, 238, 128, 210)) :
                           ((p.even?) ? Color.new(255, 168, 72, 220) : Color.new(208, 96, 255, 220))
            vb.fill_rect(px - 3, py - 2, 7, 4, pc)
          end

          # Impact hit flash (0..6) + smooth luminous handoff flash (30..43) -> zero black cut!
          if f < 6
            flash.opacity = [200 - f * 35, 0].max
          elsif f >= 30
            flash.opacity = [((f - 29) * 20), 255].min
          else
            flash.opacity = 0
          end
          Graphics.update
        end

        # Park the curtain at the exact matching flash color so the incoming Battle::Scene
        # boots silently behind it and dissolves straight onto the live new arena!
        set_curtain_color!(flash_col)
        2.times { Graphics.update }
      ensure
        strips.each { |st| st[:sp].dispose if st[:sp] && !st[:sp].disposed? }
        [under, vfx, flash].each { |sp| sp.dispose if sp && !sp.disposed? }
        owned.each { |b| b.dispose if b && !b.disposed? }
        vp.dispose if vp && !vp.disposed?
      end
    end

    def self.run_stage(trainer, size:, field:, can_lose:, music: nil, transition_mode: nil,
                       intermediate: false, stage_kind: :split, stage_key: nil)
      setBattleRule(size)
      setBattleRule("setStyle") # FORCE SET MODE across every stage of the gauntlet!
      setBattleRule("field", field) if defined?(FieldEffects) && field
      setBattleRule("canLose") if can_lose
      setBattleRule("noExp") if can_lose || intermediate
      setBattleRule("noMoney") if intermediate
      $PokemonGlobal.nextBattleBGM = music if music && $PokemonGlobal
      prev_mode = @transition_mode
      prev_kind = @active_stage_kind
      prev_key  = @active_stage_key
      @transition_mode   = transition_mode
      @active_stage_kind = stage_kind
      @active_stage_key  = stage_key
      begin
        decision = TrainerBattle.start_core(trainer)
      ensure
        @transition_mode   = prev_mode
        @active_stage_kind = prev_kind
        @active_stage_key  = prev_key
      end
      return decision == 1
    end

    # Full Act 5 Gauntlet v7:
    #   Phase 1 (5 stages / 4 textless visual Present<->Past timeline conversions on
    #            :ECLIPSE_FINALIS / :MEADOW; Past K1 exact deterministic split 1,3,5 & 2,4,6;
    #            Kestrel throws Poké Balls cleanly on Present waves 1A, 1C, 1E!)
    #   -> Adv Anim 1 -> Pic Text Shatter CG -> Adv Anim 2
    #   -> RETRIGGER REAL B2W2 Battle VS Cut-In (:RIVAL_KESTREL_OVERDRIVE "UNBOUND BLADE"!)
    #   -> Phase 2 (6v6 Singles All-Mega + 6 Z-Moves on :ECLIPSE_FINALIS, Custom Last Stand BGM!)
    #   -> Rejuvenation Tiempa-Rewind "I will NOT lose!" -> Strong 4-Bar / 3-Shield Custom
    #      Eclipse Sovereign Aegislash ("Morwen") -> Closing Aura Dissipation -> Map 485 Dialogue!
    def self.run(route: :normal)
      register_boss_defs!
      snap = $PokemonGlobal ? $PokemonGlobal.pf_kestrel_k1_snapshot : nil
      return false if !snap || snap[:player].length != 6 || snap[:kestrel].length != 6

      @active_route = (route == :ruin) ? :ruin : :normal
      present_field = PRESENT_FIELD
      saved_present_party = $player.party.map { |p| Marshal.dump(p) }
      saved_battlestyle   = (defined?($PokemonSystem) && $PokemonSystem) ? $PokemonSystem.battlestyle : nil
      $PokemonSystem.battlestyle = 1 if defined?($PokemonSystem) && $PokemonSystem # Force SET mode!

      # Exact deterministic Past K1 split (NO .shuffle!):
      #   Past Fight 1 (Stage 1B) = Pokémon 1, 3, 5 (indices 0, 2, 4) for BOTH trainers
      #   Past Fight 2 (Stage 1D) = Pokémon 2, 4, 6 (indices 1, 3, 5) for BOTH trainers
      p_k1 = snap[:player].map { |b| Marshal.load(b) }
      k_k1 = snap[:kestrel].map { |b| Marshal.load(b) }
      p_k1.each(&:heal)
      k_k1.each(&:heal)
      p_k1_odd  = p_k1.values_at(0, 2, 4).compact
      k_k1_odd  = k_k1.values_at(0, 2, 4).compact
      p_k1_even = p_k1.values_at(1, 3, 5).compact
      k_k1_even = k_k1.values_at(1, 3, 5).compact

      @active_overdrive = false
      @overdrive_done = {}
      @last_active_indices = nil
      in_past_party = false
      begin
        # STAGE 1A: Present Double Battle (Mons #1 & #2, Lv 100, :ECLIPSE_FINALIS, 1 Rift Shield each)
        # Full Kestrel battle start WITH real Poké Ball throw + Original Fight #1 Theme!
        w1 = PHASE1_ROSTER[0..1].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        t1a = build_trainer("Kestrel", w1)
        return false if !run_stage(t1a, size: "double", field: present_field, can_lose: false,
                                   music: first_fight_bgm, transition_mode: :enter,
                                   intermediate: true, stage_kind: :open, stage_key: :stage_1a)
        present_state = $player.party.map { |p| Marshal.dump(p) }
        present_leads = (@last_active_indices || []).dup

        # TRANSITION 1 (Present -> Past, pure visual implication) -> STAGE 1B: Past K1 (Mons 1, 3, 5)
        fracture_transition(to_past: true, route: @active_route)
        in_past_party = true
        $player.party = p_k1_odd
        t1b = build_trainer("Kestrel", k_k1_odd, young: true)
        run_stage(t1b, size: "single", field: :MEADOW, can_lose: true,
                  music: "Battle - Trainer", transition_mode: :seamless,
                  intermediate: true, stage_kind: :split, stage_key: :stage_1b)

        # TRANSITION 2 (Past -> Present) -> STAGE 1C: Present Double Battle (Mons #3 & #4 WITH Poké Ball throw!)
        fracture_transition(to_past: false, route: @active_route)
        $player.party = present_state.map { |b| Marshal.load(b) }
        reorder_party_preserving_leads!($player.party, present_leads)
        in_past_party = false
        w2 = PHASE1_ROSTER[2..3].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        t1c = build_trainer("Kestrel", w2)
        return false if !run_stage(t1c, size: "double", field: present_field, can_lose: false,
                                   music: first_fight_bgm, transition_mode: :seamless,
                                   intermediate: true, stage_kind: :present_throw, stage_key: :stage_1c)
        present_state = $player.party.map { |p| Marshal.dump(p) }
        present_leads = (@last_active_indices || []).dup

        # TRANSITION 3 (Present -> Past, zero text) -> STAGE 1D: Past K1 (Mons 2, 4, 6)
        fracture_transition(to_past: true, route: @active_route)
        in_past_party = true
        $player.party = p_k1_even
        t1d = build_trainer("Kestrel", k_k1_even, young: true)
        run_stage(t1d, size: "single", field: :MEADOW, can_lose: true,
                  music: "Battle - Trainer", transition_mode: :seamless,
                  intermediate: true, stage_kind: :split, stage_key: :stage_1d)

        # TRANSITION 4 (Past -> Present) -> STAGE 1E: Final Present Double Battle (Mons #5 & #6 WITH Poké Ball throw!)
        # Ends cleanly back onto Map 485 Sunken Reflection Vault / Map 482 so Overworld Dialogue plays BEFORE the 3-Act Intermission!
        fracture_transition(to_past: false, route: @active_route)
        $player.party = present_state.map { |b| Marshal.load(b) }
        reorder_party_preserving_leads!($player.party, present_leads)
        in_past_party = false
        w3 = PHASE1_ROSTER[4..5].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        t1e = build_trainer("Kestrel", w3, allow_mega: true)
        return false if !run_stage(t1e, size: "double", field: present_field, can_lose: false,
                                   music: first_fight_bgm, transition_mode: :exit_to_intermission,
                                   intermediate: true, stage_kind: :present_throw, stage_key: :stage_1e)

        #-----------------------------------------------------------------------
        # POST-PHASE-1 OVERWORLD DIALOGUE (Back on Map 485 Sunken Reflection Vault / Map 482!)
        # Followed directly by the 3-Act Rejuvenation Damien/Nim Intermission:
        #   Overworld Dialogue -> Adv Anim #1 (2-Plate Sakuga) -> Pic Text Shatter CG
        #   -> Adv Anim #2 (2-Plate Sakuga) -> RETRIGGER REAL B2W2 VS Cut-In -> Phase 2!
        #-----------------------------------------------------------------------
        pbMEStop rescue nil
        if defined?(pbMessage)
          Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
          if @active_route == :ruin
            pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: ...Six down. Even my old tricks couldn't slow your stride for half a breath."))
            pbMessage(_INTL("\\pf[KESTREL,angry]Kestrel: No—I'm not folding here! The limiter's cracking straight through the iron—every last one of them is still begging to fight!"))
            pbMessage(_INTL("\\pf[KESTREL,angry]Kestrel: If tearing this gauntlet apart is the only way left to stop you at these gates... then watch it burn!"))
          else
            pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: ...Six down. Twelve years of grinding under the Directorate's thumb, and you still read my left shoulder before I even swing."))
            pbMessage(_INTL("\\pf[KESTREL,neutral]Kestrel: Wait—hear that? The latch is cracking. All six of them are pushing back against the limiter at once."))
            pbMessage(_INTL("\\pf[KESTREL,angry]Kestrel: Good. I'm tired of fighting with Voss's leash clamped around my wrist. Brace yourself, \\PN—let's see what's left when the iron comes off!"))
          end
          Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
        end
        capture_live_curtain!
        if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kestrel_overdrive_anim_1)
          PrismfallCutscenes.kestrel_overdrive_anim_1(route: @active_route, from_snap: live_snapshot)
        end
        if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kestrel_gauntlet_shatter)
          PrismfallCutscenes.kestrel_gauntlet_shatter(route: @active_route, from_white: true)
        end
        $player.party.each(&:heal)
        if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kestrel_overdrive_anim_2)
          PrismfallCutscenes.kestrel_overdrive_anim_2(route: @active_route)
        end

        #-----------------------------------------------------------------------
        # PHASE 2: 6v6 SINGLES — RETRIGGERED REAL OVERDRIVE VS CUT-IN ("UNBOUND BLADE")
        #          + Original "Battle - Kestrel Last Stand" BGM + LIVE Mega + Stat Boost!
        #-----------------------------------------------------------------------
        @active_overdrive = true
        @overdrive_done = {}
        @last_active_indices = nil
        p2_party = PHASE2_ROSTER.map do |s|
          build_pkmn(s, shield_id: (s[:ace_shield] ? PHASE2_ACE_BOSS_ID : nil), pre_mega: false)
        end
        t2 = build_trainer("Kestrel", p2_party, overdrive: true)
        won_p2 = run_stage(t2, size: PHASE2_SIZE, field: present_field, can_lose: false,
                           music: last_stand_bgm, transition_mode: :vs_reenter,
                           intermediate: true, stage_kind: :overdrive, stage_key: :stage_2)
        @active_overdrive = false
        return false if !won_p2

        #-----------------------------------------------------------------------
        # PHASE 3: SEAMLESS BATTLE CONTINUATION — AEGISLASH ("Morwen") RETURNS!
        # Battle refuses to end even after all 6 Phase 2 Pokémon faint (NO literal
        # time rewind!). 3 Shield Pips (bars: 3):
        #   - Bar 1: Standard Aegislash -> Shield Break #1 LIVE Mega Evolution into
        #            Custom Eclipse Sovereign Aegislash (+1 Atk/Def/SpD/Spe)
        #   - Bar 2: Mega Eclipse Sovereign -> Shield Break #2 crisp 1-beat Surge
        #   - Final Bar 3: Final stand! Zero heal; surviving player mon stays out!
        #-----------------------------------------------------------------------
        @aegislash_mega_evolved = false
        p2_leads = (@last_active_indices || []).dup
        reorder_party_preserving_leads!($player.party, p2_leads)
        if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kestrel_aegislash_return_anim)
          PrismfallCutscenes.kestrel_aegislash_return_anim(route: @active_route, from_snap: live_snapshot)
        elsif defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:aegislash_stage_entry_anim)
          PrismfallCutscenes.aegislash_stage_entry_anim(route: @active_route, from_snap: live_snapshot)
        end
        aegi_mon = build_pkmn(PHASE3_AEGISLASH_SPEC, shield_id: PHASE3_AEGISLASH_BOSS_ID, pre_mega: false)
        t3 = build_trainer("Kestrel", [aegi_mon], overdrive: true)
        won_p3 = run_stage(t3, size: PHASE3_SIZE, field: present_field, can_lose: false,
                           music: last_stand_bgm, transition_mode: :seamless,
                           intermediate: false, stage_kind: :aegislash, stage_key: :stage_3)
        @aegislash_mega_evolved = false
        return false if !won_p3

        #-----------------------------------------------------------------------
        # CLOSING AURA-DISSIPATION -> SMOOTH RETURN TO MAP 485 SUNKEN REFLECTION VAULT
        # Starts our hopeful/somber post-battle theme ("Mood - Kestrel Dawn") cleanly!
        #-----------------------------------------------------------------------
        if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kestrel_final_victory_anim)
          PrismfallCutscenes.kestrel_final_victory_anim(route: @active_route, from_snap: live_snapshot)
        end
        lower_curtain!
        epilogue_bgm = post_battle_bgm
        if epilogue_bgm && defined?(pbBGMPlay)
          pbBGMPlay(epilogue_bgm, 95, 100) rescue nil
        else
          restore_map_audio!
        end
        if defined?(Viewport) && defined?(Graphics)
          vp_out = Viewport.new(0, 0, Graphics.width, Graphics.height)
          vp_out.z = 99_999
          vp_out.color = Color.new(8, 6, 14, 255)
          t0 = System.uptime
          loop do
            Graphics.update
            Input.update if defined?(Input)
            pbUpdateSceneMap if defined?(pbUpdateSceneMap)
            vp_out.color.alpha = [255 * (1.0 - (System.uptime - t0) / 0.55), 0].max
            break if vp_out.color.alpha <= 0
          end
          vp_out.dispose
        end

        # POST-BATTLE INTIMATE 1-ON-1 REFLECTION (ZERO phantom Juno, ZERO narration!)
        # + SOLE LIFE ORB + S971
        if defined?(pbMessage)
          Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
          if @active_route == :ruin
            pbMessage(_INTL("\\pf[KESTREL,crying]Kestrel: ...My mother called this a Life Orb. Every swing burns a tenth of your own pulse."))
            pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: Take it. Maybe when you stand in front of Valen tomorrow, you'll finally feel what everything you broke actually cost."))
          else
            pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: ...Hah. Look at my right hand. First time in twelve years it doesn't ache from that brass clamp."))
            pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: My mother left this stone in her coat pocket the morning of the Glassfall. A Life Orb—she told me every strike you pour your whole soul into takes a piece of your pulse with it."))
            pbMessage(_INTL("\\pf[KESTREL,neutral]Kestrel: I held onto it down here because I thought carrying her weight alone meant I hadn't forgotten her. Guess it took you knocking every last wall down to prove I didn't have to."))
            pbMessage(_INTL("\\pf[KESTREL,happy]Kestrel: Take it, \\PN. I'm done standing under Voss's banners—when those Festival bells ring tomorrow, carry her spark onto that stage for both of us."))
            pbMessage(_INTL("\\pf[KESTREL,happy]Kestrel: ...And hey. Once all this Crown business is finally over, meet me back by the water. Next round's on flat ground, bare-handed from the first turn."))
          end
          Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
        end
        $game_switches[SW_KESTREL_MEMORY_CLEAR] = true if $game_switches
        pbReceiveItem(:LIFEORB) if defined?(pbReceiveItem)
        if epilogue_bgm
          pbBGMFade(1.2) rescue nil
          16.times { Graphics.update; pbUpdateSceneMap if defined?(pbUpdateSceneMap) } if defined?(Graphics)
          restore_map_audio!
        end
        return true
      ensure
        @active_overdrive  = false
        @aegislash_mega_evolved = false
        @active_stage_kind = nil
        @active_stage_key  = nil
        @transition_mode   = nil
        @overdrive_done    = {}
        @last_active_indices = nil
        $PokemonSystem.battlestyle = saved_battlestyle if !saved_battlestyle.nil? && defined?($PokemonSystem) && $PokemonSystem
        lower_curtain!
        restore_map_audio!
        if in_past_party && $player
          $player.party = saved_present_party.map { |b| Marshal.load(b) }
        end
      end
    end
  end
end

#===============================================================================
# Scoped Battle & EBDX Hooks (ACTIVE ONLY during KestrelMemoryGauntlet stages!)
#   1. Enforces SET MODE (@switchStyle = false) unconditionally during gauntlet.
#   2. Stage 1A (:open): REAL Kestrel Poké Ball throw + 9-Beat battle start!
#   3. Mid-Gauntlet Split Stages (:split): Zero trainer throw / zero boilerplate!
#   4. Phase 2 (:overdrive): Kestrel throws Poké Balls -> LIVE Mega + Stat Boost!
#   5. Phase 3 (:aegislash): Immediate zero-throw continuation vs Morwen!
#   6. Live-frame curtain snapshot at end of every non-final stage (ZERO black!)
#===============================================================================
if defined?(Battle)
  class Battle
    alias pbStartBattleSendOut_pf_k5 pbStartBattleSendOut unless method_defined?(:pbStartBattleSendOut_pf_k5)
    def pbStartBattleSendOut(sendOuts)
      kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
      return pbStartBattleSendOut_pf_k5(sendOuts) if !kmg || !kmg.active_stage?

      @switchStyle = false # Force SET MODE!
      @scene.sendingOut = true if @scene.respond_to?(:sendingOut=)
      @scene.introdone  = true if @scene.respond_to?(:introdone=)
      kind = kmg.stage_kind

      if kind == :open
        # Beat 1: Custom challenge banner while Kestrel poses on-platform -> Beat 2 Kestrel THROWS Poké Balls!
        pbDisplayPaused(_INTL(kmg.opening_challenge_line))
      elsif kind == :overdrive
        # Phase 2 Overdrive: Unbound Blade Kestrel poses after the retriggered B2W2 VS Cut-In!
        msg_od = (kmg.active_route == :ruin) ?
                   "Unbound Blade Kestrel stands at the Eighteen Gates with everything left!" :
                   "Unbound Blade Kestrel wants to finish this!"
        pbDisplayPaused(_INTL(msg_od))
      end

      [1, 0].each do |side|
        next if side == 1 && wildBattle?
        to_send = []
        trainers = (side == 0) ? @player : @opponent
        if kind == :open
          sent = sendOuts[side][0] || []
          to_send.concat(sent)
          if !sent.empty?
            names = sent.map { |idx| @battlers[idx].name }.join(" and ")
            msg = (side == 1) ? _INTL("Kestrel sent out {1}!", names) : _INTL("Go! {1}!", names)
            respond_to?(:pbDisplayExtended) ? pbDisplayExtended(msg) : pbDisplay(msg)
          end
        elsif kind == :present_throw
          # Present waves 1C & 1E after Past transitions: Kestrel throws his Poké Balls!
          sent = sendOuts[side][0] || []
          to_send.concat(sent)
          if side == 1 && !sent.empty?
            names = sent.map { |idx| @battlers[idx].name }.join(" and ")
            msg = _INTL("Kestrel sent out {1}!", names)
            respond_to?(:pbDisplayExtended) ? pbDisplayExtended(msg) : pbDisplay(msg)
          end
        elsif kind == :overdrive
          sent = sendOuts[side][0] || []
          to_send.concat(sent)
          if !sent.empty?
            msg = (side == 1) ? _INTL("Unbound Blade Kestrel sent out {1}!", @battlers[sent[0]].name) : _INTL("Go! {1}!", @battlers[sent[0]].name)
            respond_to?(:pbDisplayExtended) ? pbDisplayExtended(msg) : pbDisplay(msg)
          end
        elsif kind == :aegislash
          sent = sendOuts[side][0] || []
          to_send.concat(sent)
          if side == 1 && !sent.empty?
            pbDisplay(_INTL("Morwen (Aegislash) stepped onto the field beside Kestrel!"))
          end
        else
          # Past Flashback Stages 1B & 1D (:split): zero boilerplate challenge/sendout text!
          trainers.each_with_index do |_t, i|
            sent = sendOuts[side][i] || []
            to_send.concat(sent)
          end
        end
        anim_send = to_send.map { |idx| [idx, @battlers[idx].pokemon] }
        pbSendOut(anim_send, true)
      end
    end

    alias pbOnAllBattlersEnteringBattle_pf_k5 pbOnAllBattlersEnteringBattle unless method_defined?(:pbOnAllBattlersEnteringBattle_pf_k5)
    def pbOnAllBattlersEnteringBattle
      @switchStyle = false if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.active_stage?
      ret = pbOnAllBattlersEnteringBattle_pf_k5
      kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
      if kmg && kmg.active_stage? && @decision == 0
        if kmg.stage_kind == :open
          pbDisplayPaused(_INTL(kmg.opening_dialogue_line))
          kmg.trigger_opening_resonance!(self)
        elsif kmg.overdrive_active?
          @battlers.each do |b|
            kmg.trigger_overdrive_entry!(self, b) if b && b.opposes? && !b.fainted?
          end
        elsif kmg.stage_kind == :aegislash
          kmg.trigger_aegislash_entry!(self)
        end
      end
      return ret
    end

    alias pbOnBattlerEnteringBattle_pf_k5 pbOnBattlerEnteringBattle unless method_defined?(:pbOnBattlerEnteringBattle_pf_k5)
    def pbOnBattlerEnteringBattle(battler_index, skip_event_reset = false)
      ret = pbOnBattlerEnteringBattle_pf_k5(battler_index, skip_event_reset)
      kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
      if kmg && kmg.overdrive_active? && @decision == 0
        Array(battler_index).flatten.each do |idx|
          b = @battlers[idx]
          kmg.trigger_overdrive_entry!(self, b) if b && b.opposes? && !b.fainted?
        end
      end
      return ret
    end

    alias pbDisplayPaused_pf_k5 pbDisplayPaused unless method_defined?(:pbDisplayPaused_pf_k5)
    def pbDisplayPaused(msg, &block)
      kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
      if kmg && kmg.active_stage? && @pf_k5_in_end_battle
        s = msg.to_s
        return if s.start_with?("You defeated ") || s.start_with?("You lost against ") ||
                  s.start_with?("You have no more Pok") || s.start_with?("You blacked out")
        return if s == "..." || s.strip.empty?
      end
      return pbDisplayPaused_pf_k5(msg, &block)
    end

    alias pbEndOfBattle_pf_k5 pbEndOfBattle unless method_defined?(:pbEndOfBattle_pf_k5)
    def pbEndOfBattle
      kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
      return pbEndOfBattle_pf_k5 if !kmg || !kmg.active_stage?

      # Record player's exact surviving active party indices before closing the stage!
      active_p_idx = []
      @battlers.each do |b|
        next if !b || b.opposes? || b.fainted?
        active_p_idx << b.pokemonIndex if b.pokemonIndex && !active_p_idx.include?(b.pokemonIndex)
      end
      kmg.record_active_indices!(active_p_idx)

      @pf_k5_in_end_battle = true
      @pf_k5_shown_opponent = false
      begin
        if (@decision == 1 || (@decision == 2 && @canLose)) && @opponent && !@opponent.empty?
          lines = kmg.stage_end_lines
          if !lines.empty?
            if @scene.respond_to?(:pf_k5_show_opponent)
              @scene.pf_k5_show_opponent(0)
              @pf_k5_shown_opponent = true
            elsif @scene.respond_to?(:pbShowOpponent)
              @scene.pbShowOpponent(0)
              @pf_k5_shown_opponent = true
            end
            lines.each { |ln| pbDisplayPaused_pf_k5(ln) }
          end
          # Always clear/hide battle message windows before stock pbEndOfBattle runs so
          # ZERO empty white RPG Maker text boxes ever flash (fixes Stage 1E end-of-battle box!).
          if @scene && @scene.respond_to?(:sprites) && @scene.sprites
            ["messageBox", "messageWindow", "helpwindow", "cmdWindow"].each do |k|
              sp = @scene.sprites[k]
              sp.visible = false if sp && !sp.disposed?
            end
            @scene.clearMessageWindow(true) if @scene.respond_to?(:clearMessageWindow)
            Graphics.update if defined?(Graphics)
          end
          # Freeze the LIVE ending battlefield onto the curtain BEFORE Battle::Scene disposes
          # so Timeline Conversions, Aegislash Return, and Closing Anim have ZERO black blink!
          # (Stage 1E uses :exit_to_intermission to cleanly end back to Map 485 Overworld Dialogue!)
          if kmg.transition_mode != :exit && kmg.transition_mode != :exit_to_intermission
            kmg.capture_live_curtain!
          end
        end
        return pbEndOfBattle_pf_k5
      ensure
        @pf_k5_in_end_battle = false
        @pf_k5_shown_opponent = false
      end
    end
  end
end

if defined?(Battle::Scene)
  class Battle::Scene
    alias pbTrainerBattleSuccess_pf_k5 pbTrainerBattleSuccess unless method_defined?(:pbTrainerBattleSuccess_pf_k5)
    def pbTrainerBattleSuccess
      kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
      return if kmg && kmg.suppress_victory_fanfare?
      return pbTrainerBattleSuccess_pf_k5
    end

    if method_defined?(:pbDisplayPausedMessage)
      alias pbDisplayPausedMessage_pf_k5 pbDisplayPausedMessage unless method_defined?(:pbDisplayPausedMessage_pf_k5)
      def pbDisplayPausedMessage(msg)
        kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
        if kmg && kmg.active_stage? && @battle && @battle.instance_variable_get(:@pf_k5_in_end_battle)
          s = msg.to_s.strip
          return if s.empty? || s == "..." ||
                    s.start_with?("You defeated ") || s.start_with?("You lost against ") ||
                    s.start_with?("You have no more Pok") || s.start_with?("You blacked out")
        end
        return pbDisplayPausedMessage_pf_k5(msg)
      end
    end

    # Build stationary on-platform Kestrel sprite (used for post-stage dialogue presentation)
    def pf_k5_build_opponent_sprite(index = 0)
      trainer = @battle.opponent[index]
      trainerfile = GameData::TrainerType.front_sprite_filename(trainer.trainer_type)
      trainerfile = "Graphics/EBDX/Battlers/000" if trainerfile.nil?
      if defined?(DynamicTrainerSprite)
        sp = DynamicTrainerSprite.new(false, -1, @viewport, false, trainer)
        sp.setTrainerBitmap(trainerfile) if !trainerfile.nil?
        sp.toLastFrame if sp.respond_to?(:toLastFrame)
        sp.lock if sp.respond_to?(:lock)
        if @sprites["battlebg"] && @sprites["battlebg"].respond_to?(:data) &&
           @sprites["battlebg"].data["noshadow"] == true && sp.respond_to?(:noshadow=)
          sp.noshadow = true
        end
      else
        sp = Sprite.new(@viewport)
        bmp = pbResolveBitmap(trainerfile) ? pbBitmap(trainerfile) : nil
        sp.bitmap = bmp if bmp
        if bmp
          sp.ox = bmp.width / 2
          sp.oy = bmp.height
        end
      end
      base_pt = (@sprites["battlebg"] && @sprites["battlebg"].respond_to?(:battler)) ? @sprites["battlebg"].battler(-1) : nil
      target_x = base_pt ? base_pt.x : 374
      target_y = base_pt ? (base_pt.y + 8) : 204
      target_x = [[target_x, 310].max, 412].min
      target_y = [[target_y, 176].max, 248].min
      sp.z = 26
      sp.x = target_x
      sp.y = target_y
      return [sp, target_x, target_y]
    end

    def pf_k5_show_opponent(index = 0)
      return unless @battle && @battle.opponent && @battle.opponent[index] && @sprites && @viewport
      pbSetMessageMode(false, true) if respond_to?(:pbSetMessageMode)
      pbHideAllDataboxes if respond_to?(:pbHideAllDataboxes)
      if @sprites["opponent"] && !@sprites["opponent"].disposed?
        @sprites["opponent"].dispose
      end
      sp, target_x, target_y = pf_k5_build_opponent_sprite(index)
      @sprites["opponent"] = sp
      sp.visible = true
      sp.opacity = 0
      start_x = target_x + 112
      sp.x = start_x
      sp.y = target_y

      if !@sprites["pf_k5_topbar"] || @sprites["pf_k5_topbar"].disposed?
        bar = Sprite.new(@viewport)
        bar.bitmap = Bitmap.new(@viewport.width, 22)
        bar.bitmap.fill_rect(0, 0, @viewport.width, 22, Color.new(8, 10, 18, 235))
        bar.bitmap.fill_rect(0, 21, @viewport.width, 1, Color.new(255, 176, 84, 180))
        bar.z = 99_900
        bar.y = -22
        @sprites["pf_k5_topbar"] = bar
      end
      bar = @sprites["pf_k5_topbar"]

      14.times do |f|
        t = (f + 1) / 14.0
        ease = 1.0 - ((1.0 - t) ** 3)
        sp.x = (start_x + (target_x - start_x) * ease).round
        sp.opacity = [(t * 265).round, 255].min
        bar.y = (-22 + 22 * ease).round if bar && !bar.disposed?
        self.wait(1, true)
      end
      sp.x = target_x
      sp.opacity = 255
      bar.y = 0 if bar && !bar.disposed?
    end

    if method_defined?(:pbShowOpponent)
      alias pbShowOpponent_pf_k5 pbShowOpponent unless method_defined?(:pbShowOpponent_pf_k5)
      def pbShowOpponent(*args)
        # During KestrelMemoryGauntlet pbEndOfBattle, we ALREADY handle opponent display
        # ourselves when stage_end_lines is non-empty. Never let stock pbEndOfBattle call
        # EBDX's pbShowOpponent (which invokes pbSetMessageMode(false, true) and opens an
        # empty white RPG Maker message box when stage_end_lines is empty, e.g., Stage 1E!).
        if @battle && @battle.instance_variable_get(:@pf_k5_in_end_battle)
          return
        end
        return pbShowOpponent_pf_k5(*args)
      end
    end

    if method_defined?(:startSceneAnimation)
      alias startSceneAnimation_pf_k5 startSceneAnimation unless method_defined?(:startSceneAnimation_pf_k5)
      def startSceneAnimation
        kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
        return startSceneAnimation_pf_k5 if !kmg || !kmg.active_stage?

        # STAGE 1A (:open) & PHASE 2 (:overdrive after retriggered B2W2 VS Cut-In!):
        # Run FULL authentic EBDX/B2W2 battle entrance so Kestrel sweeps back from
        # silhouette, plays his pose strip, and THROWS his Poké Balls!
        if kmg.stage_kind == :open || kmg.stage_kind == :overdrive
          kmg.lower_curtain! if kmg.stage_kind == :overdrive
          return startSceneAnimation_pf_k5
        end

        # Clear any VersusIntro silhouette dim/hold so seamless stages open at full brightness!
        if defined?(PrismfallVS)
          PrismfallVS.hold_pose = false
          PrismfallVS.input_block_until = 0
        end
        @viewport.tone = Tone.new(0, 0, 0, 0) if @viewport && @viewport.respond_to?(:tone=)
        @pf_intro_dim_t0 = nil
        @pf_pose_t0 = System.uptime
        @pf_pose_done = true

        show_opp_trainer = (kmg.stage_kind == :present_throw)
        if @battle.opponent && @sprites
          @battle.opponent.length.times do |t|
            tr_sp = @sprites["trainer_#{t}"]
            next if !tr_sp
            if show_opp_trainer
              tr_sp.visible = true
              tr_sp.opacity = 255
              tr_sp.tone = Tone.new(0, 0, 0, 0) if tr_sp.respond_to?(:tone=)
            else
              tr_sp.visible = false
              tr_sp.opacity = 0
            end
          end
        end

        if @sprites && @viewport
          vector = EliteBattle.get_vector(:MAIN, @battle)
          @vector.force if @vector.respond_to?(:force)
          @vector.set(vector) if @vector.respond_to?(:set)
          @vector.inc = 0.2 if @vector.respond_to?(:inc=)
          2.times { self.wait(1, true) }
          kmg.dissolve_curtain!(14, self)
        else
          kmg.lower_curtain!
        end
      end
    end

    # Fast Timeline Prism Materialization helper (zero trainer fade, zero Poké Ball throw!)
    def pf_k5_fast_materialize(sendOuts, is_player: false, golden: false)
      return if !sendOuts || sendOuts.empty?
      @opponentLineUp.toggle = false if !is_player && @opponentLineUp
      @playerLineUp.toggle   = false if is_player && @playerLineUp
      @vector.set(EliteBattle.get_vector(:MAIN, @battle)) if @vector && defined?(EliteBattle)
      flash_t = golden ? Tone.new(255, 228, 120) : Tone.new(255, 255, 255)
      sendOuts.each do |b|
        battler = @battlers[b[0]]
        next if !battler
        i = battler.index
        pkmn = battler.effects[PBEffects::Illusion] || b[1]
        @sprites["dataBox_#{i}"].render if @sprites["dataBox_#{i}"]
        sp = @sprites["pokemon_#{i}"]
        next if !sp
        sp.setPokemonBitmap(pkmn, is_player)
        sp.showshadow = true
        sp.tone = flash_t.clone
        sp.opacity = 0
        sp.visible = true
        z_cam = (@vector && @vector.zoom1.to_f > 0) ? (@vector.zoom1.to_f**0.75) : 1.0
        target_z = z_cam * (is_player ? 2.0 : 1.0) * (sp.respond_to?(:pf_scale_mult) ? sp.pf_scale_mult : 1.0)
        if sp.respond_to?(:pf_set_raw_zoom)
          sp.pf_set_raw_zoom(target_z, target_z)
        else
          sp.zoom_x = target_z
          sp.zoom_y = target_z
        end
        @sprites["dataBox_#{i}"].appear if @sprites["dataBox_#{i}"]
        playBattlerCry(battler) if respond_to?(:playBattlerCry)
      end
      if is_player && @sprites && @sprites["player_0"]
        @sprites["player_0"].opacity = 0
        @sprites["player_0"].visible = false
      end
      pbSEPlay(golden ? "PF_Bell_Break" : "Battle recall", 82, 112) rescue nil
      14.times do |f|
        sendOuts.each do |b|
          i = @battlers[b[0]].index
          sp = @sprites["pokemon_#{i}"]
          next if !sp
          sp.opacity = [(f + 1) * 20, 255].min
          k = [1.0 - (f + 1) / 14.0, 0.0].max
          sp.tone = Tone.new((flash_t.red * k).to_i, (flash_t.green * k).to_i, (flash_t.blue * k).to_i)
          sp.still if sp.respond_to?(:still)
          @sprites["dataBox_#{i}"].show if @sprites["dataBox_#{i}"]
        end
        self.wait(1, true)
      end
      sendOuts.each do |b|
        i = @battlers[b[0]].index
        sp = @sprites["pokemon_#{i}"]
        if sp
          sp.opacity = 255
          sp.tone = Tone.new(0, 0, 0)
        end
      end
      clearMessageWindow(true) if respond_to?(:clearMessageWindow)
      @firstsendout = false if is_player
      @sendingOut = false
      return true
    end

    if method_defined?(:trainerBattlerSendOut)
      alias trainerBattlerSendOut_pf_k5 trainerBattlerSendOut unless method_defined?(:trainerBattlerSendOut_pf_k5)
      def trainerBattlerSendOut(sendOuts, startBattle = false)
        kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
        if kmg && kmg.active_stage?
          case kmg.stage_kind
          when :open, :present_throw
            # Present Stages 1A, 1C, 1E: REAL Kestrel Poké Ball throw!
            return trainerBattlerSendOut_pf_k5(sendOuts, startBattle)
          when :overdrive
            # Phase 2 Singles: Unbound Blade Kestrel throws Poké Ball for lead (and arcs balls for 2..6)
            # before each mon immediately triggers LIVE Mega Evolution + Stat Boost!
            if !startBattle && @sprites && @sprites["trainer_0"]
              @sprites["trainer_0"].visible = false
              @sprites["trainer_0"].opacity = 0
            end
            return trainerBattlerSendOut_pf_k5(sendOuts, startBattle)
          when :aegislash
            # Phase 3 Tiempa Rewind: Eclipse Sovereign Aegislash ("Morwen") joins in golden light (NO Poké Ball!)
            return pf_k5_fast_materialize(sendOuts, is_player: false, golden: true)
          else
            # Past Flashback Splits (:split — 1B & 1D): instant seamless materialize!
            return pf_k5_fast_materialize(sendOuts, is_player: false)
          end
        end
        return trainerBattlerSendOut_pf_k5(sendOuts, startBattle)
      end
    end

    if method_defined?(:playerBattlerSendOut)
      alias playerBattlerSendOut_pf_k5 playerBattlerSendOut unless method_defined?(:playerBattlerSendOut_pf_k5)
      def playerBattlerSendOut(sendOuts, startBattle = false)
        kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
        if kmg && kmg.active_stage? && startBattle &&
           [:split, :present_throw, :aegislash].include?(kmg.stage_kind)
          # Timeline conversions (1B-1E) & immediate Aegislash continuation:
          # Player's active Pokémon stays/snaps cleanly onto the stage (no redundant player re-throw)!
          return pf_k5_fast_materialize(sendOuts, is_player: true)
        end
        return playerBattlerSendOut_pf_k5(sendOuts, startBattle)
      end
    end
  end
end

# Custom Animated EBDX Sprite Hook for Phase 3 Rift Boss Eclipse Sovereign Aegislash ("Morwen")!
# Strictly gated on aegislash_mega_evolved? so Bar 1 uses STANDARD Aegislash and
# Shield Break #1 triggers LIVE Mega Evolution into Custom Eclipse Sovereign Aegislash
# (PF_AEGISLASH_ECLIPSE_SHIELD / PF_AEGISLASH_ECLIPSE_BLADE) for Final Bar 2!
if defined?(pbLoadPokemonBitmapSpecies) && !defined?(pbLoadPokemonBitmapSpecies_pf_k5_aegi)
  alias pbLoadPokemonBitmapSpecies_pf_k5_aegi pbLoadPokemonBitmapSpecies
  def pbLoadPokemonBitmapSpecies(pokemon, species, back = false, scale = EliteBattle::FRONT_SPRITE_SCALE, speed = 2)
    if !back && pokemon && defined?(Prismfall::KestrelMemoryGauntlet) && defined?(BitmapEBDX) &&
       Prismfall::KestrelMemoryGauntlet.aegislash_mega_evolved?
      pk = pokemon.respond_to?(:pokemon) ? pokemon.pokemon : pokemon
      is_morwen = (defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:boss_id) &&
                   Prismfall::Bosses.boss_id(pk) == Prismfall::KestrelMemoryGauntlet::PHASE3_AEGISLASH_BOSS_ID) ||
                  (species == :AEGISLASH && Prismfall::KestrelMemoryGauntlet.stage_kind == :aegislash)
      if is_morwen
        fm = (pk.respond_to?(:form) ? pk.form.to_i : 0)
        custom = (fm == 1) ? "Graphics/EBDX/Battlers/Front/PF_AEGISLASH_ECLIPSE_BLADE" :
                             "Graphics/EBDX/Battlers/Front/PF_AEGISLASH_ECLIPSE_SHIELD"
        if pbResolveBitmap(custom)
          return BitmapEBDX.new(custom, scale, speed)
        end
      end
    end
    return pbLoadPokemonBitmapSpecies_pf_k5_aegi(pokemon, species, back, scale, speed)
  end
end

# Battle Preview Poké Ball Lineup Hook (Screenshot 1 Fix!):
# Phase 1 splits Kestrel's 6 Present Pokémon across 3 two-mon waves (1A, 1C, 1E).
# Show the FULL 6-ball lineup on opponent party preview:
#   - Stage 1A: 2 active + 4 alive reserve -> 6 bright red Poké Balls!
#   - Stage 1C: 2 fainted (1A) + 2 active + 2 alive reserve (1E)
#   - Stage 1E: 4 fainted (1A+1C) + 2 active
if defined?(PartyLineupEBDX) && !PartyLineupEBDX.method_defined?(:party_pf_k5_preview)
  class PartyLineupEBDX
    PF_K5_PREVIEW_BALL = Struct.new(:hp, :status) do
      def egg?; false; end
    end

    alias party_pf_k5_preview party
    def party
      kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
      if kmg && kmg.active_stage? && (@side % 2 == 1)
        skey = kmg.active_stage_key
        if [:stage_1a, :stage_1c, :stage_1e].include?(skey)
          cur = @battle.pbParty(@side).clone
          alive = PF_K5_PREVIEW_BALL.new(1, :NONE)
          faint = PF_K5_PREVIEW_BALL.new(0, :NONE)
          full = case skey
                 when :stage_1a then cur + [alive, alive, alive, alive]
                 when :stage_1c then [faint, faint] + cur + [alive, alive]
                 when :stage_1e then [faint, faint, faint, faint] + cur
                 end
          return full[0, @num]
        end
      end
      return party_pf_k5_preview
    end
  end
end

# Seamless pbBattleAnimation wrapper active ONLY during KestrelMemoryGauntlet stages:
# eliminates ALL fade-to-black & return-to-overworld blinks across seamless splits,
# supports :exit_to_intermission to end Stage 1E cleanly back to Map 485 Overworld Dialogue,
# AND supports :vs_reenter to retrigger the REAL B2W2 PrismfallVS Battle Cut-In mid-gauntlet!
if defined?(pbBattleAnimation) && !defined?(pbBattleAnimation_pf_k5)
  alias pbBattleAnimation_pf_k5 pbBattleAnimation
  def pbBattleAnimation(bgm = nil, battletype = 0, foe = nil, &block)
    mode = (defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet.transition_mode : nil)
    return pbBattleAnimation_pf_k5(bgm, battletype, foe, &block) if !mode

    kmg = Prismfall::KestrelMemoryGauntlet
    $game_temp.in_battle = true
    viewport = nil

    if mode == :enter || mode == :vs_reenter
      viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
      # For :vs_reenter, place strictly above the live Eclipse Finalis curtain (100_020)
      # so B2W2 lightning strikes directly across Eclipse Finalis with ZERO overworld blink!
      viewport.z = (mode == :vs_reenter) ? 100_050 : 99_999
      multFPS = 1.0 / Graphics.frame_rate
      multFPS = 0.01 if multFPS <= 0
      viewport.color = Color.white
      2.times do
        viewport.color.alpha = 0
        for i in 0...16
          viewport.color.alpha += (32 * (i < 8 ? 1 : -1))
          pbWait(multFPS)
        end
      end
      viewport.color.alpha = 0
      kmg.save_map_audio! if mode == :enter
      pbBGMPlay(bgm) if bgm
      handled = false
      if defined?(SpecialBattleIntroAnimations)
        SpecialBattleIntroAnimations.each do |_name, _priority, condition, animation|
          next if !condition.call(battletype, foe, 1)
          animation.call(viewport, battletype, foe, 1)
          handled = true
          break
        end
      end
      if !handled
        viewport.color = Color.new(0, 0, 0, 255)
      end
      if mode == :enter
        pbPushFade
        viewport.dispose if viewport && !viewport.disposed?
        viewport = nil
        yield if block_given?
        kmg.raise_curtain! if !kmg.live_snapshot
        pbPopFade
      else
        # :vs_reenter — swap curtain cleanly to black (matches VS tunnel end), dispose VS
        # viewport, and yield straight into Phase 2 Battle::Scene (ZERO map blink!)
        kmg.set_curtain_color!(Color.new(0, 0, 0, 255))
        viewport.dispose if viewport && !viewport.disposed?
        viewport = nil
        yield if block_given?
      end
    else
      # Seamless stage (:seamless, :exit_to_intermission, or :exit): ZERO mid-gauntlet blinks!
      kmg.ensure_curtain!
      pbBGMPlay(bgm) if bgm
      yield if block_given?
    end

    $game_temp.memorized_bgm            = nil
    $game_temp.memorized_bgm_position   = 0
    $PokemonGlobal.nextBattleBGM        = nil
    $PokemonGlobal.nextBattleVictoryBGM = nil
    $PokemonGlobal.nextBattleCaptureME  = nil
    $PokemonGlobal.nextBattleBack       = nil
    $PokemonEncounters.reset_step_count if defined?($PokemonEncounters) && $PokemonEncounters

    if mode == :exit || mode == :exit_to_intermission
      vp_out = Viewport.new(0, 0, Graphics.width, Graphics.height)
      vp_out.z = 100_030
      vp_out.color = Color.black
      kmg.lower_curtain!
      if mode == :exit
        kmg.restore_map_audio!
      else
        pbBGMFade(0.45) rescue nil
      end
      timer_start = System.uptime
      loop do
        Graphics.update
        Input.update
        pbUpdateSceneMap
        vp_out.color.alpha = 255 * (1 - ((System.uptime - timer_start) / 0.4))
        break if vp_out.color.alpha <= 0
      end
      vp_out.dispose
    else
      viewport.dispose if viewport && !viewport.disposed?
    end
    $game_temp.in_battle = false
  end
end

# Live Mid-Battle Mega Evolution & Sovereign Surge Hooks for 3-Shield Phase 3 Aegislash ("Morwen"):
#   - Shield Break #1 (Bar 1 -> Bar 2): LIVE Mega Evolution into Eclipse Sovereign Aegislash!
#   - Shield Break #2 (Bar 2 -> Final Bar 3): Crisp 1-beat Sovereign Desperation Surge!
EventHandlers.add(:prismfall_boss_bar_broken, :prismfall_kestrel_aegislash_mega,
  proc { |battle, battler, boss_id, break_num, _bars_left|
    next if boss_id != Prismfall::KestrelMemoryGauntlet::PHASE3_AEGISLASH_BOSS_ID
    if break_num == 1
      Prismfall::KestrelMemoryGauntlet.trigger_aegislash_mega_break!(battle, battler)
    elsif break_num == 2
      Prismfall::KestrelMemoryGauntlet.trigger_aegislash_second_break!(battle, battler)
    end
  }
)

# Automatic K1 6v6 Snapshot Capture & K1-K7 Win-Streak Hook
EventHandlers.add(:on_trainer_load, :prismfall_kestrel_k1_snapshot,
  proc { |trainer|
    next if !trainer || trainer.trainer_type != :RIVAL_KESTREL
    ver = trainer.respond_to?(:version) ? trainer.version.to_i : 0
    Prismfall::KestrelMemoryGauntlet.note_kestrel_loaded!(ver)
    if [0, 10, 11, 12, 110, 111, 112, 210, 211, 212].include?(ver) && $player && $player.party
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
