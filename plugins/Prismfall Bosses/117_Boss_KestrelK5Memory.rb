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
# Power Tuning: ALL of Kestrel's Present Pokémon (Phase 1 & Phase 2) are Lv 100
# against the player's Act 5 pre-Festival / Festival Cap of Lv 90-95!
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
# Phase 1: 5-Stage Seamless Present Doubles (Lv 100, 1 Rift Shield each w/
#          target prism-shatter VFX) <-> Past K1 3v3 Singles Flashback Gauntlet:
#          - Zero "You defeated Lone Blade Kestrel!" spam between split stages.
#          - Zero trainer intro / Poké Ball throw loops across split stages.
#          - Dramatic on-platform post-defeat dialogue after every stage.
#          - Animated Kakashi-vs-Obito Memory Fracture / Timeline Snap cuts.
# Mid-Gauntlet: Rejuvenation-style Full-Screen Gauntlet Shatter CG (dialogue on
#          screen over art, ZERO portrait, ZERO black cut, ZERO narration —
#          animated 6-Orb Mega-Resonance surge directly into Overdrive!).
# Phase 2: 6v6 SINGLES All-Mega + 6 Z-Moves Climax (ALL Lv 100):
#          - Each Pokémon emerges in base form from Kestrel's Poké Ball and
#            IMMEDIATELY triggers a Special Overdrive Action: full live EBDX
#            Mega Evolution transformation + tailored Stat Boost(s)!
#          - Only Ace #6 Mega Gallade carries a final Rift Shield (+ last-stand surge).
# Post-Battle: Pure spoken scene (zero narration) -> awards the SOLE LIFEORB
#          in Prismfall (usable throughout the Festival!) and sets
#          SW_KESTREL_MEMORY_CLEAR (971) for sole Life Orb, dynamic Day-6 K8 & Post-Game Dawn Spar!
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

    PHASE1_SHIELD_BOSS_ID    = :KESTREL_K5_SHIELD_1BAR
    PHASE2_ACE_BOSS_ID       = :KESTREL_K5_OVERDRIVE_ACE
    PHASE2_SIZE              = "single"

    # Act 5 Pre-Festival Superboss (ALL Lv 100 vs. Player Cap 90-95!):
    # Phase 1 Present Roster (252/252 EVs, 1 Rift Shield each).
    # All 6 species have canonical Mega Evolutions; zero overlap with Kaito/Magnus/Marchetti/Bastian.
    PHASE1_ROSTER = [
      { species: :ABSOL,     level: 100, item: :SCOPELENS,    evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :SUCKERPUNCH] },
      { species: :SCIZOR,    level: 100, item: :OCCABERRY,    evs: { HP: 252, ATTACK: 252, DEFENSE: 4 },
        moves: [:BULLETPUNCH, :XSCISSOR, :CLOSECOMBAT, :KNOCKOFF] },
      { species: :SALAMENCE, level: 100, item: :YACHEBERRY,   evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:DRAGONCLAW, :DUALWINGBEAT, :EARTHQUAKE, :ROCKSLIDE] },
      { species: :ALAKAZAM,  level: 100, item: :FOCUSSASH,    evs: { SPECIAL_ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:PSYCHIC, :DAZZLINGGLEAM, :SHADOWBALL, :ENERGYBALL] },
      { species: :MAWILE,    level: 100, item: :FAIRIUMZ,     evs: { HP: 252, ATTACK: 252, SPECIAL_DEFENSE: 4 },
        moves: [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :FIREFANG] },
      { species: :GALLADE,   level: 100, item: :GALLADITE,    evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:CLOSECOMBAT, :PSYCHOCUT, :LEAFBLADE, :NIGHTSLASH] }
    ].freeze

    # Act 5 Phase 2 (6v6 SINGLES, ALL Lv 100 vs. Player Cap 90-95!):
    # Sent out in BASE form holding 6 distinct Z-Crystals; immediately Mega Evolves LIVE +
    # gains its tailored Resonance Overdrive Stat Boost(s)!
    PHASE2_ROSTER = [
      { species: :ABSOL,     level: 100, item: :DARKINIUMZ,   evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :SUCKERPUNCH],
        boosts: { ATTACK: 1, SPEED: 1 },
        bark: "Kestrel: Resonance Overdrive—Absol, tear the shadows wide open!" },
      { species: :SCIZOR,    level: 100, item: :STEELIUMZ,    evs: { HP: 252, ATTACK: 252, DEFENSE: 4 },
        moves: [:BULLETPUNCH, :IRONHEAD, :XSCISSOR, :CLOSECOMBAT],
        boosts: { ATTACK: 1, DEFENSE: 1 } },
      { species: :SALAMENCE, level: 100, item: :DRAGONIUMZ,   evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:DRAGONCLAW, :DOUBLEEDGE, :EARTHQUAKE, :FIREBLAST],
        boosts: { ATTACK: 1, SPEED: 1 } },
      { species: :ALAKAZAM,  level: 100, item: :PSYCHIUMZ,    evs: { SPECIAL_ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:PSYCHIC, :DAZZLINGGLEAM, :FOCUSBLAST, :SHADOWBALL],
        boosts: { SPECIAL_ATTACK: 1, SPEED: 1 } },
      { species: :MAWILE,    level: 100, item: :FAIRIUMZ,     evs: { HP: 252, ATTACK: 252, SPECIAL_DEFENSE: 4 },
        moves: [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :FIREFANG],
        boosts: { DEFENSE: 1, SPECIAL_DEFENSE: 1 },
        bark: "Kestrel: Don't flinch now—Mawile, lock them down!" },
      { species: :GALLADE,   level: 100, item: :FIGHTINIUMZ,  evs: { ATTACK: 252, SPEED: 252, HP: 4 },
        moves: [:CLOSECOMBAT, :PSYCHOCUT, :NIGHTSLASH, :LEAFBLADE],
        ace_shield: true,
        boosts: { ATTACK: 1, DEFENSE: 1, SPECIAL_DEFENSE: 1, SPEED: 1 },
        bark: "Kestrel: Everything we swore on the dock—Gallade, ALL OF IT!" }
    ].freeze

    STAGE_END_DIALOGUE = {
      normal: {
        stage_1a: [
          "Kestrel: Wait—that footwork... you're still baiting my left shoulder?!",
          "Kestrel: Don't tell me you still remember Wayfarer Meadow—"
        ],
        stage_1b: [
          "Past Kestrel: Hah! Not bad at all! Don't blink—we're only halfway through!"
        ],
        stage_1c: [
          "Kestrel: Tch...! Twelve years of training and you're STILL one beat ahead of me!",
          "Kestrel: Fine—let's see if you remember how the rest of that afternoon went!"
        ],
        stage_1d: [
          "Past Kestrel: One day we're gonna battle on Crownhaven's biggest stage—no holding back, deal?!"
        ],
        stage_1e: [
          "Kestrel: No... NOT YET! My wrist is burning right through Voss's iron—",
          "Kestrel: If this gauntlet is what's keeping me from reaching you..."
        ],
        stage_2: [
          "Kestrel: Heheh... yeah. Even with all six roaring at once, you were still faster than the storm."
        ]
      },
      ruin: {
        stage_1a: [
          "Kestrel: That opening... even after burning seven kingdoms, your hands still move the exact same way.",
          "Kestrel: Do you even remember who we were when you learned that?!"
        ],
        stage_1b: [
          "Past Kestrel: Hey—promise me something? If either of us ever forgets why we started... hit me until I remember."
        ],
        stage_1c: [
          "Kestrel: Stop looking at me like I'm just another lock on your gate! Look at what you're tearing down!"
        ],
        stage_1d: [
          "Past Kestrel: We're gonna stand at the top together, right? Just the three of us... no matter what."
        ],
        stage_1e: [
          "Kestrel: Not here... I can't let you cross this gate while I can still stand!",
          "Kestrel: Even if Voss's gauntlet tears my wrist apart..."
        ],
        stage_2: [
          "Kestrel: ...Guess I couldn't hit hard enough to wake you up. Go, then. Finish burning the sky."
        ]
      }
    }.freeze

    @active_overdrive = false
    @active_stage_kind = nil      # nil | :open | :split | :overdrive
    @active_stage_key  = nil      # :stage_1a .. :stage_2
    @active_route      = :normal  # :normal | :ruin
    @overdrive_done    = {}
    @boss_defs_registered = false
    @last_loaded_kestrel_ver = nil
    @transition_mode = nil
    @curtain_vp = nil
    @curtain_sp = nil
    @saved_map_bgm = nil
    @saved_map_bgs = nil
    @map_audio_saved = false

    def self.transition_mode;  @transition_mode;  end
    def self.active_stage?;    !@active_stage_kind.nil?; end
    def self.stage_kind;       @active_stage_kind; end
    def self.active_route;     @active_route; end
    def self.overdrive_active?; !!@active_overdrive; end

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
      return "Kestrel: Twelve years of wearing Voss's iron... let's see if you still know how to break my guard!"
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

    # Persistent black curtain strictly above Scene_Map (z<=10_000) and strictly below
    # EBDX battle scene (99_999), StoryCG (99_960), and pbMessage (99_999).
    def self.raise_curtain!
      return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap)
      return if @curtain_vp && !@curtain_vp.disposed?
      @curtain_vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @curtain_vp.z = 50_000
      @curtain_sp = Sprite.new(@curtain_vp)
      @curtain_sp.bitmap = Bitmap.new(Graphics.width, Graphics.height)
      @curtain_sp.bitmap.fill_rect(0, 0, Graphics.width, Graphics.height, Color.new(0, 0, 0, 255))
    end

    def self.lower_curtain!
      if @curtain_sp && !@curtain_sp.disposed?
        @curtain_sp.bitmap.dispose if @curtain_sp.bitmap && !@curtain_sp.bitmap.disposed?
        @curtain_sp.dispose
      end
      @curtain_vp.dispose if @curtain_vp && !@curtain_vp.disposed?
      @curtain_sp = nil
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
          :break_message   => "{1}'s memory-shield shattered in a spray of prism light!"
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
      # Track defeats in prior Kestrel bouts (K1..K7: versions < 80, plus Hard/Casual equivalents)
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
      # Normal Route secret gauntlet MUST happen BEFORE the Festival starts
      # (hard-locked once Festival Day 1 opens so winners earn Life Orb for the Festival!).
      return false if route != :ruin && festival_started?
      snap = $PokemonGlobal.pf_kestrel_k1_snapshot
      return false if !snap || snap[:player].length != 6 || snap[:kestrel].length != 6
      return false if !$game_switches[SW_K1_WON_6V6]
      return false if $PokemonGlobal.pf_kestrel_lost_bout
      # Normal Route requires maxed Kestrel Bond (>= 6); Ruin Route still triggers
      # even when Act IV-V Ruin choices shattered his bond (maximizing Act 5 contrast!).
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

    # Backwards-compatible alias for legacy tests/hooks
    def self.eligible_for_secret_k5?(route: :normal)
      eligible_for_secret_fight?(route: route)
    end

    def self.build_pkmn(spec, shield_id: nil, pre_mega: false)
      p = Pokemon.new(spec[:species], spec[:level])
      p.forget_all_moves
      spec[:moves].each { |m| p.learn_move(m) }
      p.item = spec[:item]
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

    def self.build_trainer(name, party, allow_mega: false, young: false)
      tr_type = (young && GameData::TrainerType.exists?(:RIVAL_KESTREL_YOUNG)) ? :RIVAL_KESTREL_YOUNG : :RIVAL_KESTREL
      tr = NPCTrainer.new(name, tr_type)
      tr.party = party
      tr.items = allow_mega ? [:MEGARING] : []
      tr.lose_text = "" if tr.respond_to?(:lose_text=)
      return tr
    end

    # Battle-start Special Mechanic on Stage 1A (:open):
    # Plays after Field Effect + Abilities + Kestrel's opening line — ignites Resonance
    # Guard aura VFX across Kestrel's side and raises Defense & Special Defense (+1).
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
        flash_sp.bitmap.fill_rect(0, 0, Graphics.width, Graphics.height, Color.new(210, 240, 255, 255))
        flash_sp.opacity = 0
        vfx = Sprite.new(vp)
        vfx.bitmap = Bitmap.new(Graphics.width, Graphics.height)

        # Anchor centered on Kestrel's opposing platform
        centers = foes.map do |b|
          sp = scene.sprites["pokemon_#{b.index}"] rescue nil
          if sp && !sp.disposed?
            [sp.x.to_i, (sp.y - 36).to_i]
          else
            [360, 148]
          end
        end
        cx = centers.map(&:first).sum / [centers.length, 1].max
        cy = centers.map(&:last).sum / [centers.length, 1].max

        pbSEPlay("Boss Shield Break", 85, 122) rescue (pbSEPlay("Battle recall", 85, 118) rescue nil)
        begin
          24.times do |f|
            vfx.bitmap.clear
            t = f / 23.0
            flash_sp.opacity = (f < 5) ? ((5 - f) * 32) : 0
            # Expanding dual cyan/gold prismatic aura rings around Kestrel's side
            [0.0, 0.25].each_with_index do |delay, ri|
              rt = (t - delay) / (1.0 - delay)
              next if rt <= 0.0 || rt > 1.0
              rad = (16 + rt * 108).round
              alpha = ((1.0 - rt) * 235).to_i
              col = (ri == 0) ? Color.new(100, 235, 255, alpha) : Color.new(255, 215, 110, alpha)
              28.times do |k|
                ang = (k / 28.0) * Math::PI * 2.0
                px = cx + (Math.cos(ang) * rad).round
                py = cy + (Math.sin(ang) * (rad * 0.55)).round
                vfx.bitmap.fill_rect(px - 2, py - 2, 5, 5, col)
              end
            end
            # Ascending luminous prism motes rising off each opposing battler
            centers.each_with_index do |(bx, by), ci|
              6.times do |m|
                mt = ((f * 2 + m * 7 + ci * 11) % 24) / 24.0
                mx = bx + ((m - 2.5) * 16).round
                my = by + 26 - (mt * 68).round
                ma = ((1.0 - mt) * 220).to_i
                vfx.bitmap.fill_rect(mx - 1, my - 3, 3, 6, Color.new(255, 240, 170, ma))
                vfx.bitmap.fill_rect(mx - 3, my - 1, 7, 2, Color.new(130, 235, 255, ma))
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

      battle.pbDisplay(_INTL("Kestrel's Resonance Gauntlet flared! Prismatic armor surged across his side!"))
      foes.each do |b|
        next if b.fainted?
        show_anim = true
        [:DEFENSE, :SPECIAL_DEFENSE].each do |stat_id|
          next if !b.pbCanRaiseStatStage?(stat_id, b)
          b.pbRaiseStatStage(stat_id, 1, b, show_anim)
          show_anim = false
        end
      end
    end

    # Special Action triggered on Phase 2 Singles entry: LIVE Mega Evolution + Stat Boost!
    def self.trigger_overdrive_entry!(battle, battler)
      return if !@active_overdrive || !battle || !battler || !battler.opposes? || battler.fainted?
      pkmn = battler.pokemon
      return if !pkmn || @overdrive_done[pkmn.object_id]
      @overdrive_done[pkmn.object_id] = true

      spec = phase2_spec_for(battler.species)
      mega_form = mega_form_for(battler.species)

      # Optional sharp Kestrel bark on signature send-outs
      if spec && spec[:bark]
        battle.pbDisplayPaused(spec[:bark])
      end

      # 1. LIVE MEGA EVOLUTION (even while holding a Z-Crystal!)
      if mega_form > 0 && battler.form != mega_form
        old_ability = battler.ability_id
        # Update form on underlying Pokemon BEFORE playing EBDX :MEGAEVOLUTION2
        # so EBDX animates the base sprite inside the vortex, flashes white,
        # and swaps straight into the Mega sprite + Mega icon + Mega cry!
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

      # 2. TAILORED RESONANCE STAT BOOST(S) WITH STAT-UP ANIMATION
      if spec && spec[:boosts].is_a?(Hash) && !battler.fainted?
        show_anim = true
        spec[:boosts].each do |stat_id, stages|
          next if !battler.pbCanRaiseStatStage?(stat_id, battler)
          battler.pbRaiseStatStage(stat_id, stages, battler, show_anim)
          show_anim = false
        end
      end
    end

    # Handcrafted Kakashi-vs-Obito Dual-Timeline Memory Fracture Animation:
    # Renders prism-shatter cracks, opposing horizontal timeline shard wipes, and a crisp
    # timeline banner on a dedicated high-z viewport over the seamless curtain.
    def self.fracture_transition(to_past: true, mode: nil, route: :normal)
      pbMEStop rescue nil
      if defined?(pbSEPlay)
        se = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/PF_K5_Memory_Fracture")) ? "PF_K5_Memory_Fracture" : (to_past ? "Flash" : "Battle damage super")
        pitch = (mode == :overdrive) ? 82 : (to_past ? 95 : 114)
        pbSEPlay(se, 100, pitch) rescue nil
      end
      return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap) || !defined?(Graphics)
      raise_curtain!
      w = Graphics.width
      h = Graphics.height
      vp = Viewport.new(0, 0, w, h)
      vp.z = 99_998

      if mode == :overdrive
        bg_col     = Color.new(24, 6, 34, 255)
        accent_col = Color.new(255, 96, 224, 255)
        flash_col  = Color.new(255, 226, 130, 255)
        title_txt  = "RESONANCE OVERDRIVE"
        sub_txt    = "6v6 SINGLES  ·  ALL-MEGA  ·  SIX Z-MOVES"
      elsif to_past
        bg_col     = Color.new(34, 22, 8, 255)
        accent_col = Color.new(255, 204, 92, 255)
        flash_col  = Color.new(255, 240, 184, 255)
        title_txt  = "MEMORY FRACTURE"
        sub_txt    = "TWELVE YEARS AGO  ·  WAYFARER MEADOW (K1)"
      else
        bg_col     = Color.new(8, 18, 38, 255)
        accent_col = Color.new(88, 212, 255, 255)
        flash_col  = Color.new(220, 248, 255, 255)
        title_txt  = "TIMELINE SNAP"
        sub_txt    = (route == :ruin) ? "PRESENT  ·  EIGHTEEN GATES · RUIN" : "PRESENT  ·  CROWNHAVEN · PRISM ARENA"
      end

      bg     = Sprite.new(vp)
      shards = Sprite.new(vp)
      cracks = Sprite.new(vp)
      card   = Sprite.new(vp)
      flash  = Sprite.new(vp)
      begin
        bg.bitmap = Bitmap.new(w, h)
        bg.bitmap.fill_rect(0, 0, w, h, bg_col)
        (0...h).step(4) do |yy|
          bg.bitmap.fill_rect(0, yy, w, 1, Color.new(0, 0, 0, 48))
        end

        shards.bitmap = Bitmap.new(w, h)
        cracks.bitmap = Bitmap.new(w, h)
        cx = w / 2
        cy = h / 2
        rays = [
          [-260, -170], [-140, -195], [40, -195], [220, -160],
          [260, 20], [230, 185], [60, 195], [-160, 190], [-260, 75]
        ]
        rays.each do |dx, dy|
          steps = 28
          steps.times do |s|
            t = s.to_f / steps
            jitter = ((s % 3) - 1) * 4
            px = (cx + dx * t + jitter).to_i
            py = (cy + dy * t - jitter).to_i
            cracks.bitmap.fill_rect(px - 2, py - 2, 5, 5, Color.new(accent_col.red, accent_col.green, accent_col.blue, 140))
            cracks.bitmap.fill_rect(px - 1, py - 1, 3, 3, flash_col)
          end
        end

        card.bitmap = Bitmap.new(w, h)
        pbSetSystemFont(card.bitmap) if defined?(pbSetSystemFont)
        band_y = (h / 2) - 42
        card.bitmap.fill_rect(0, band_y, w, 84, Color.new(6, 8, 16, 215))
        card.bitmap.fill_rect(0, band_y, w, 3, accent_col)
        card.bitmap.fill_rect(0, band_y + 81, w, 3, accent_col)
        card.bitmap.font.size = 28
        card.bitmap.font.bold = true if card.bitmap.font.respond_to?(:bold=)
        card.bitmap.font.color = Color.new(0, 0, 0, 210)
        card.bitmap.draw_text(2, band_y + 12, w, 34, title_txt, 1)
        card.bitmap.font.color = flash_col
        card.bitmap.draw_text(0, band_y + 10, w, 34, title_txt, 1)
        card.bitmap.font.size = 18
        card.bitmap.font.bold = false if card.bitmap.font.respond_to?(:bold=)
        card.bitmap.font.color = Color.new(0, 0, 0, 200)
        card.bitmap.draw_text(2, band_y + 48, w, 26, sub_txt, 1)
        card.bitmap.font.color = accent_col
        card.bitmap.draw_text(0, band_y + 46, w, 26, sub_txt, 1)
        card.opacity = 0

        flash.bitmap = Bitmap.new(w, h)
        flash.bitmap.fill_rect(0, 0, w, h, flash_col)
        flash.opacity = 255

        52.times do |i|
          if i < 14
            flash.opacity = [255 - i * 20, 0].max
            cracks.x = (i % 2 == 0) ? 4 : -4
            cracks.y = (i % 3 == 0) ? 2 : -2
          else
            flash.opacity = 0
            cracks.x = 0
            cracks.y = 0
          end

          shards.bitmap.clear
          bar_alpha = (i < 38) ? 150 : [(52 - i) * 11, 0].max
          6.times do |b|
            yy = (b < 3) ? (22 + b * 40) : (h - 38 - (b - 3) * 40)
            dir = (b < 3) ? -1 : 1
            bw = 110 + (b % 3) * 55
            bx = ((i * 22 * dir + b * 97) % (w + bw)) - bw
            shards.bitmap.fill_rect(bx, yy, bw, 5, Color.new(accent_col.red, accent_col.green, accent_col.blue, bar_alpha))
            shards.bitmap.fill_rect(bx + 12, yy + 2, bw - 24, 2, Color.new(flash_col.red, flash_col.green, flash_col.blue, bar_alpha))
          end

          if i < 6
            card.opacity = 0
          elsif i < 15
            card.opacity = [(i - 5) * 28, 255].min
          elsif i < 38
            card.opacity = 255
          else
            fade_k = (52 - i) / 14.0
            card.opacity   = (255 * fade_k).to_i
            bg.opacity     = (255 * fade_k).to_i
            cracks.opacity = (255 * fade_k).to_i
          end
          Graphics.update
        end
      ensure
        [bg, shards, cracks, card, flash].each do |sp|
          if sp && !sp.disposed?
            sp.bitmap.dispose if sp.bitmap && !sp.bitmap.disposed?
            sp.dispose
          end
        end
        vp.dispose if vp && !vp.disposed?
      end
    end

    def self.run_stage(trainer, size:, field:, can_lose:, music: nil, transition_mode: nil,
                       intermediate: false, stage_kind: :split, stage_key: nil)
      setBattleRule(size)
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

    # Full Act 5 5-Stage Phase 1 + Rejuv Full-Screen CG / 6-Orb Surge + Phase 2 6v6 Singles Overdrive
    def self.run(route: :normal)
      register_boss_defs!
      snap = $PokemonGlobal ? $PokemonGlobal.pf_kestrel_k1_snapshot : nil
      return false if !snap || snap[:player].length != 6 || snap[:kestrel].length != 6

      @active_route = (route == :ruin) ? :ruin : :normal
      present_field = :PRISM_ARENA
      saved_present_party = $player.party.map { |p| Marshal.dump(p) }
      p_k1 = snap[:player].map { |b| Marshal.load(b) }.shuffle
      k_k1 = snap[:kestrel].map { |b| Marshal.load(b) }.shuffle
      p_k1.each(&:heal)
      k_k1.each(&:heal)

      @active_overdrive = false
      @overdrive_done = {}
      in_past_party = false
      begin
        # STAGE 1A: Present Double Battle (Mons #1 & #2, Lv 100, 1 Rift Shield each)
        w1 = PHASE1_ROSTER[0..1].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        t1a = build_trainer("Kestrel", w1)
        return false if !run_stage(t1a, size: "double", field: present_field, can_lose: false,
                                   music: "Battle - Kestrel", transition_mode: :enter,
                                   intermediate: true, stage_kind: :open, stage_key: :stage_1a)
        present_state = $player.party.map { |p| Marshal.dump(p) }

        # STAGE 1B: Past K1 Flashback (3v3 Singles, Group A — zero trainer intro / zero Poké Ball throw!)
        fracture_transition(to_past: true, route: @active_route)
        in_past_party = true
        $player.party = p_k1[0..2]
        t1b = build_trainer("Kestrel", k_k1[0..2], young: true)
        run_stage(t1b, size: "single", field: :MEADOW, can_lose: true,
                  music: "Battle - Trainer", transition_mode: :seamless,
                  intermediate: true, stage_kind: :split, stage_key: :stage_1b)

        # STAGE 1C: Snap Back to Present Double Battle (Mons #3 & #4, Lv 100, 1 Rift Shield each)
        fracture_transition(to_past: false, route: @active_route)
        $player.party = present_state.map { |b| Marshal.load(b) }
        in_past_party = false
        w2 = PHASE1_ROSTER[2..3].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        t1c = build_trainer("Kestrel", w2)
        return false if !run_stage(t1c, size: "double", field: present_field, can_lose: false,
                                   music: "Battle - Kestrel", transition_mode: :seamless,
                                   intermediate: true, stage_kind: :split, stage_key: :stage_1c)
        present_state = $player.party.map { |p| Marshal.dump(p) }

        # STAGE 1D: Second Past K1 Flashback (3v3 Singles, Group B — the other 3 mons!)
        fracture_transition(to_past: true, route: @active_route)
        in_past_party = true
        $player.party = p_k1[3..5]
        t1d = build_trainer("Kestrel", k_k1[3..5], young: true)
        run_stage(t1d, size: "single", field: :MEADOW, can_lose: true,
                  music: "Battle - Trainer", transition_mode: :seamless,
                  intermediate: true, stage_kind: :split, stage_key: :stage_1d)

        # STAGE 1E: Final Present Double Battle (Mon #5 Fairium Z + Mon #6 Ace Mega Gallade, 1 Rift Shield each)
        fracture_transition(to_past: false, route: @active_route)
        $player.party = present_state.map { |b| Marshal.load(b) }
        in_past_party = false
        w3 = PHASE1_ROSTER[4..5].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        t1e = build_trainer("Kestrel", w3, allow_mega: true)
        return false if !run_stage(t1e, size: "double", field: present_field, can_lose: false,
                                   music: "Battle - Kestrel", transition_mode: :seamless,
                                   intermediate: true, stage_kind: :split, stage_key: :stage_1e)

        # MID-GAUNTLET FULL-SCREEN CG (Rejuv dialogue over art, ZERO portrait, ZERO narration,
        # animated 6-Orb Mega-Resonance surge directly into Overdrive Fracture!)
        pbMEStop rescue nil
        if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kestrel_gauntlet_shatter)
          PrismfallCutscenes.kestrel_gauntlet_shatter(route: @active_route)
        end
        $player.party.each(&:heal)

        # PHASE 2: 6v6 SINGLES — Base-form send-out -> LIVE Mega Evolution + Stat Boost + 6 Z-Moves!
        fracture_transition(to_past: false, mode: :overdrive, route: @active_route)
        @active_overdrive = true
        @overdrive_done = {}
        p2_party = PHASE2_ROSTER.map do |s|
          build_pkmn(s, shield_id: (s[:ace_shield] ? PHASE2_ACE_BOSS_ID : nil), pre_mega: false)
        end
        t2 = build_trainer("Kestrel", p2_party)
        won = run_stage(t2, size: PHASE2_SIZE, field: present_field, can_lose: false,
                        music: "Battle - Boss Final Bar", transition_mode: :exit,
                        intermediate: false, stage_kind: :overdrive, stage_key: :stage_2)
        return false if !won

        # POST-BATTLE SPOKEN SCENE (ZERO narration!) + SOLE LIFE ORB + END_GOLDEN_DAWN PREREQ
        if defined?(pbMessage)
          if @active_route == :ruin
            pbMessage(_INTL("\\pf[KESTREL,crying]Kestrel: My mother called this a Life Orb. Every swing burns a tenth of your pulse."))
            pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: Take it. Maybe you'll finally feel what it costs when you swing."))
          else
            pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: My mother called this a Life Orb. Every swing burns a tenth of your pulse."))
            pbMessage(_INTL("\\pf[KESTREL,sad]Kestrel: I bolted Voss's iron over my wrist for twelve years thinking pain meant I hadn't forgotten her."))
            pbMessage(_INTL("\\pf[KESTREL,neutral]Kestrel: Take it. I'm done stepping onto Voss's dais for Meridian—if anyone's carrying her spark onto that Festival stage, it should be you."))
            pbMessage(_INTL("\\pf[JUNO,happy]Juno: Wait—how long were you two hiding down in the crypts?! Hold still, you idiot—let me tie this ribbon over your scraped wrist."))
            pbMessage(_INTL("\\pf[KESTREL,happy]Kestrel: ...Heh. Thanks, Juno."))
          end
        end
        $game_switches[SW_KESTREL_MEMORY_CLEAR] = true if $game_switches
        pbReceiveItem(:LIFEORB) if defined?(pbReceiveItem)
        return true
      ensure
        @active_overdrive  = false
        @active_stage_kind = nil
        @active_stage_key  = nil
        @transition_mode   = nil
        @overdrive_done    = {}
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
#   1. Stage 1A (:open) exact 9-beat battle start:
#      Custom challenge line -> Kestrel sends out 2 -> Player dialogue + send out 2
#      -> Field Effect -> Entry Abilities -> Kestrel line -> Battle-start Resonance buff
#   2. Suppresses "You defeated Lone Blade Kestrel!" & split Poké Ball throw loops
#   3. Plays cinematic on-platform post-defeat dialogue after every stage
#   4. Triggers LIVE Mega Evolution + Stat Boost on every Phase 2 Singles entry!
#===============================================================================
if defined?(Battle)
  class Battle
    alias pbStartBattleSendOut_pf_k5 pbStartBattleSendOut unless method_defined?(:pbStartBattleSendOut_pf_k5)
    def pbStartBattleSendOut(sendOuts)
      kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
      return pbStartBattleSendOut_pf_k5(sendOuts) if !kmg || !kmg.active_stage?

      @scene.sendingOut = true if @scene.respond_to?(:sendingOut=)
      @scene.introdone  = true if @scene.respond_to?(:introdone=)
      kind = kmg.stage_kind

      if kind == :open
        # Beat 1: Custom challenge banner while Kestrel stands coolly on-platform (zero ball throw!)
        pbDisplayPaused(_INTL(kmg.opening_challenge_line))
      end

      [1, 0].each do |side|
        next if side == 1 && wildBattle?
        to_send = []
        trainers = (side == 0) ? @player : @opponent
        if kind == :open
          # Stage 1A: Beat 2 (Kestrel sent out A and B!) -> Beat 3 -> Beat 4 (Go! X and Y!) -> Beat 5
          sent = sendOuts[side][0] || []
          to_send.concat(sent)
          if !sent.empty?
            names = sent.map { |idx| @battlers[idx].name }.join(" and ")
            msg = (side == 1) ? _INTL("Kestrel sent out {1}!", names) : _INTL("Go! {1}!", names)
            if respond_to?(:pbDisplayExtended)
              pbDisplayExtended(msg)
            else
              pbDisplay(msg)
            end
          end
        elsif kind == :overdrive
          # Phase 2 Singles: crisp send-out banner (NO "You are challenged by..."!)
          if side == 1
            sent = sendOuts[1][0] || []
            to_send.concat(sent)
            if !sent.empty?
              msg = _INTL("Kestrel sent out {1}!", @battlers[sent[0]].name)
              respond_to?(:pbDisplayExtended) ? pbDisplayExtended(msg) : pbDisplay(msg)
            end
          else
            sent = sendOuts[0][0] || []
            to_send.concat(sent)
            if !sent.empty?
              msg = _INTL("Go! {1}!", @battlers[sent[0]].name)
              respond_to?(:pbDisplayExtended) ? pbDisplayExtended(msg) : pbDisplay(msg)
            end
          end
        else
          # Split Stages 1B-1E (:split): zero boilerplate challenge/sendout text!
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
      # Beats 6 & 7 happen inside pbOnAllBattlersEnteringBattle_pf_k5 (Field Effect -> Abilities!)
      ret = pbOnAllBattlersEnteringBattle_pf_k5
      kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
      if kmg && kmg.active_stage? && @decision == 0
        if kmg.stage_kind == :open
          # Beat 8 (Kestrel battle-start dialogue) -> Beat 9 (Resonance Guard battle-start mechanic!)
          pbDisplayPaused(_INTL(kmg.opening_dialogue_line))
          kmg.trigger_opening_resonance!(self)
        elsif kmg.overdrive_active?
          @battlers.each do |b|
            kmg.trigger_overdrive_entry!(self, b) if b && b.opposes? && !b.fainted?
          end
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
        # Suppress boilerplate defeat/loss banners — replaced by dramatic post-stage dialogue!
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

      @pf_k5_in_end_battle = true
      @pf_k5_shown_opponent = false
      begin
        # Show Kestrel / Past Kestrel squarely on the opponent platform with route-aware dialogue
        # right after the last Pokémon falls (both wins AND Past K1 can_lose endings!).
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

    # Build stationary on-platform Kestrel sprite (zero Poké Ball throw windup)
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

    # Crisp on-screen post-stage opponent presentation (bypasses EBDX USE_TRAINER_OUT_OF_PLACE_HOTFIX
    # which spawns @sprites["opponent"] off-screen at x≈580 with zero slide-in!).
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

      # Subtle cinematic top letterbox bar (bottom is framed by the dialogue window)
      if !@sprites["pf_k5_topbar"] || @sprites["pf_k5_topbar"].disposed?
        bar = Sprite.new(@viewport)
        bar.bitmap = Bitmap.new(@viewport.width, 22)
        bar.bitmap.fill_rect(0, 0, @viewport.width, 22, Color.new(8, 10, 18, 235))
        bar.bitmap.fill_rect(0, 21, @viewport.width, 1, Color.new(120, 185, 255, 160))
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

    def pf_k5_slide_out_intro_trainer
      return unless @sprites && @sprites["pf_k5_intro_opp"] && !@sprites["pf_k5_intro_opp"].disposed?
      sp = @sprites["pf_k5_intro_opp"]
      start_x = sp.x
      10.times do |f|
        t = (f + 1) / 10.0
        sp.x = (start_x + 120 * t).round
        sp.opacity = [(255 * (1.0 - t)).round, 0].max
        self.wait(1, true)
      end
      sp.dispose
      @sprites.delete("pf_k5_intro_opp")
    end

    if method_defined?(:pbShowOpponent)
      alias pbShowOpponent_pf_k5 pbShowOpponent unless method_defined?(:pbShowOpponent_pf_k5)
      def pbShowOpponent(*args)
        if @battle && @battle.instance_variable_get(:@pf_k5_in_end_battle) &&
           @battle.instance_variable_get(:@pf_k5_shown_opponent)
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

        # Always hide EBDX trainer_0 so it NEVER triggers Poké Ball throw windup!
        if @battle.opponent && @sprites
          @battle.opponent.length.times do |t|
            if @sprites["trainer_#{t}"]
              @sprites["trainer_#{t}"].visible = false
              @sprites["trainer_#{t}"].opacity = 0
            end
          end
        end
        if @sprites && @viewport
          vector = EliteBattle.get_vector(:MAIN, @battle)
          @vector.force if @vector.respond_to?(:force)
          @vector.set(vector) if @vector.respond_to?(:set)
          @vector.inc = 0.2 if @vector.respond_to?(:inc=)
          # On Stage 1A (:open), place stationary Kestrel on platform during Beat 1-2!
          if kmg.stage_kind == :open && @battle.opponent && @battle.opponent[0]
            sp, _tx, _ty = pf_k5_build_opponent_sprite(0)
            sp.visible = true
            sp.opacity = 255
            @sprites["pf_k5_intro_opp"] = sp
          end
          black = Sprite.new(@viewport)
          black.z = 99_999
          black.full_rect(Color.black) if black.respond_to?(:full_rect)
          10.times do
            black.opacity = [black.opacity - 28, 0].max
            self.wait(1, true)
          end
          black.dispose
        end
      end
    end

    # Fast Timeline Prism Materialization helper (zero trainer fade, zero Poké Ball throw!)
    def pf_k5_fast_materialize(sendOuts, is_player: false)
      return if !sendOuts || sendOuts.empty?
      pf_k5_slide_out_intro_trainer if !is_player
      @opponentLineUp.toggle = false if !is_player && @opponentLineUp
      @playerLineUp.toggle   = false if is_player && @playerLineUp
      @vector.set(EliteBattle.get_vector(:MAIN, @battle)) if @vector && defined?(EliteBattle)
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
        sp.tone = Tone.new(255, 255, 255)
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
      pbSEPlay("Battle recall", 80, 112) rescue nil
      16.times do |f|
        sendOuts.each do |b|
          i = @battlers[b[0]].index
          sp = @sprites["pokemon_#{i}"]
          next if !sp
          sp.opacity = [(f + 1) * 18, 255].min
          tv = [255 - (f + 1) * 18, 0].max
          sp.tone = Tone.new(tv, tv, tv)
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
          # On Stage 1A (:open) & Split Stages 1B-1E (:split): ZERO Poké Ball throwing animation!
          return pf_k5_fast_materialize(sendOuts, is_player: false) if kmg.stage_kind != :overdrive
          # On Phase 2 Singles (:overdrive): hide trainer_0 so ONLY the Pokémon emerges from
          # Kestrel's Poké Ball before immediately triggering its Mega Evolution + Stat Boost!
          if @sprites && @sprites["trainer_0"]
            @sprites["trainer_0"].visible = false
            @sprites["trainer_0"].opacity = 0
          end
        end
        return trainerBattlerSendOut_pf_k5(sendOuts, startBattle)
      end
    end

    if method_defined?(:playerBattlerSendOut)
      alias playerBattlerSendOut_pf_k5 playerBattlerSendOut unless method_defined?(:playerBattlerSendOut_pf_k5)
      def playerBattlerSendOut(sendOuts, startBattle = false)
        kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil
        if kmg && kmg.active_stage? && startBattle && kmg.stage_kind == :split
          # Split timeline cuts (1B-1E): snap player's Pokémon straight onto the field cleanly!
          return pf_k5_fast_materialize(sendOuts, is_player: true)
        end
        return playerBattlerSendOut_pf_k5(sendOuts, startBattle)
      end
    end
  end
end

# Seamless pbBattleAnimation wrapper active ONLY during KestrelMemoryGauntlet stages:
# eliminates any return-to-overworld blink between all 6 timeline stages.
if defined?(pbBattleAnimation) && !defined?(pbBattleAnimation_pf_k5)
  alias pbBattleAnimation_pf_k5 pbBattleAnimation
  def pbBattleAnimation(bgm = nil, battletype = 0, foe = nil, &block)
    mode = (defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet.transition_mode : nil)
    return pbBattleAnimation_pf_k5(bgm, battletype, foe, &block) if !mode

    kmg = Prismfall::KestrelMemoryGauntlet
    $game_temp.in_battle = true
    viewport = nil

    if mode == :enter
      viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
      viewport.z = 99_999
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
      kmg.save_map_audio!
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
    else
      kmg.raise_curtain!
      pbBGMPlay(bgm) if bgm
    end

    pbPushFade
    yield if block_given?
    kmg.raise_curtain! if mode != :exit
    pbPopFade

    $game_temp.memorized_bgm            = nil
    $game_temp.memorized_bgm_position   = 0
    $PokemonGlobal.nextBattleBGM        = nil
    $PokemonGlobal.nextBattleVictoryBGM = nil
    $PokemonGlobal.nextBattleCaptureME  = nil
    $PokemonGlobal.nextBattleBack       = nil
    $PokemonEncounters.reset_step_count if defined?($PokemonEncounters) && $PokemonEncounters

    if mode == :exit
      kmg.lower_curtain!
      kmg.restore_map_audio!
      vp_out = viewport || Viewport.new(0, 0, Graphics.width, Graphics.height)
      vp_out.z = 99_999
      vp_out.color = Color.black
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

# Automatic K1 6v6 Snapshot Capture & K1-K7 Win-Streak Hook
EventHandlers.add(:on_trainer_load, :prismfall_kestrel_k1_snapshot,
  proc { |trainer|
    next if !trainer || trainer.trainer_type != :RIVAL_KESTREL
    ver = trainer.respond_to?(:version) ? trainer.version.to_i : 0
    Prismfall::KestrelMemoryGauntlet.note_kestrel_loaded!(ver)
    # K1 uses rival battle 1 (versions 10..12, Hard 110..112, Casual 210..212, or 0)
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
