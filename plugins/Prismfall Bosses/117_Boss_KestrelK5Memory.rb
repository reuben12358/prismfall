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
    @transition_mode = nil
    @curtain_vp = nil
    @curtain_sp = nil
    @saved_map_bgm = nil
    @saved_map_bgs = nil
    @map_audio_saved = false

    def self.transition_mode
      return @transition_mode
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
    # EBDX battle scene (99_999), StoryCG (99_960), and pbMessage (99_999) so the
    # overworld map NEVER flashes between the 6 dual-timeline stages.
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

    def self.build_trainer(name, party, allow_mega: false, young: false, lose_text: nil)
      tr_type = (young && GameData::TrainerType.exists?(:RIVAL_KESTREL_YOUNG)) ? :RIVAL_KESTREL_YOUNG : :RIVAL_KESTREL
      tr = NPCTrainer.new(name, tr_type)
      tr.party = party
      tr.items = allow_mega ? [:MEGARING] : []
      tr.lose_text = lose_text if lose_text && tr.respond_to?(:lose_text=)
      return tr
    end

    # Handcrafted Kakashi-vs-Obito Dual-Timeline Memory Fracture Animation:
    # Renders prism-shatter cracks, dual opposing timeline shard wipes, and a crisp
    # timeline banner on a dedicated high-z viewport over the seamless curtain.
    def self.fracture_transition(to_past: true, mode: nil)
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
        sub_txt    = "ALL-MEGA  ·  SIX Z-MOVES  ·  FINAL CLASH"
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
        sub_txt    = "PRESENT  ·  DEAD-LETTER ARCHIVE · STORMFRONT"
      end

      bg     = Sprite.new(vp)
      shards = Sprite.new(vp)
      cracks = Sprite.new(vp)
      card   = Sprite.new(vp)
      flash  = Sprite.new(vp)
      begin
        bg.bitmap = Bitmap.new(w, h)
        bg.bitmap.fill_rect(0, 0, w, h, bg_col)
        # Subtle horizontal scanline bands for nostalgic/cinematic feel
        (0...h).step(4) do |yy|
          bg.bitmap.fill_rect(0, yy, w, 1, Color.new(0, 0, 0, 48))
        end

        shards.bitmap = Bitmap.new(w, h)
        cracks.bitmap = Bitmap.new(w, h)
        # Draw jagged prism-fracture rays from center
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

        # 52-frame (~0.87s) shatter + dual-timeline sweep + snap-to-black
        52.times do |i|
          # Impact flash fades over first 14 frames with micro-shake
          if i < 14
            flash.opacity = [255 - i * 20, 0].max
            cracks.x = (i % 2 == 0) ? 4 : -4
            cracks.y = (i % 3 == 0) ? 2 : -2
          else
            flash.opacity = 0
            cracks.x = 0
            cracks.y = 0
          end

          # Opposing horizontal timeline streaks (top sweeps left, bottom sweeps right)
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

          # Card fades in cleanly (frames 6..14), holds (15..38), collapses to black (39..51)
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

    def self.overdrive_active?
      return !!@active_overdrive
    end

    def self.run_stage(trainer, size:, field:, can_lose:, music: nil, transition_mode: nil, intermediate: false)
      setBattleRule(size)
      setBattleRule("field", field) if defined?(FieldEffects) && field
      setBattleRule("canLose") if can_lose
      setBattleRule("noExp") if can_lose || intermediate
      setBattleRule("noMoney") if intermediate
      $PokemonGlobal.nextBattleBGM = music if music && $PokemonGlobal
      prev_mode = @transition_mode
      @transition_mode = transition_mode
      begin
        decision = TrainerBattle.start_core(trainer)
      ensure
        @transition_mode = prev_mode
      end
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
        t1a = build_trainer("Kestrel", w1, lose_text: "Wait—that stance...! Since when did you—")
        return false if !run_stage(t1a, size: "double", field: :STORMFRONT, can_lose: false,
                                   music: "Battle - Kestrel", transition_mode: :enter, intermediate: true)
        present_state = $player.party.map { |p| Marshal.dump(p) }

        # STAGE 1B: Past K1 Flashback (3v3 Singles, Group A; either side losing 3 snaps back!)
        fracture_transition(to_past: true)
        $player.party = p_k1[0..2]
        t1b = build_trainer("Kestrel", k_k1[0..2], young: true, lose_text: "Hah! Not bad! Don't blink—we're not done yet!")
        run_stage(t1b, size: "single", field: :MEADOW, can_lose: true,
                  music: "Battle - Trainer", transition_mode: :seamless, intermediate: true)

        # STAGE 1C: Snap Back to Present Double Battle (Mons #3 & #4, 1 Rift Shield each)
        fracture_transition(to_past: false)
        $player.party = present_state.map { |b| Marshal.load(b) }
        w2 = PHASE1_ROSTER[2..3].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        t1c = build_trainer("Kestrel", w2, lose_text: "Tch... you're still reading my left shoulder?!")
        return false if !run_stage(t1c, size: "double", field: :STORMFRONT, can_lose: false,
                                   music: "Battle - Kestrel", transition_mode: :seamless, intermediate: true)
        present_state = $player.party.map { |p| Marshal.dump(p) }

        # STAGE 1D: Second Past K1 Flashback (3v3 Singles, Group B — the other 3 mons!)
        fracture_transition(to_past: true)
        $player.party = p_k1[3..5]
        t1d = build_trainer("Kestrel", k_k1[3..5], young: true, lose_text: "Come on! One more clash—just like we promised!")
        run_stage(t1d, size: "single", field: :MEADOW, can_lose: true,
                  music: "Battle - Trainer", transition_mode: :seamless, intermediate: true)

        # STAGE 1E: Final Present Double Battle (Mon #5 Fairium Z + Mon #6 Ace Mega Gallade, 1 Rift Shield each)
        fracture_transition(to_past: false)
        $player.party = present_state.map { |b| Marshal.load(b) }
        w3 = PHASE1_ROSTER[4..5].map { |s| build_pkmn(s, shield_id: PHASE1_SHIELD_BOSS_ID) }
        t1e = build_trainer("Kestrel", w3, allow_mega: true, lose_text: "No... NOT YET! If this gauntlet is holding me back—")
        return false if !run_stage(t1e, size: "double", field: :STORMFRONT, can_lose: false,
                                   music: "Battle - Kestrel", transition_mode: :seamless, intermediate: true)

        # MID-GAUNTLET ADVANCED ANIMATION CUTSCENE (Resonance Gauntlet Shatter — behind seamless curtain!)
        pbMEStop rescue nil
        if defined?(PrismfallCutscenes) && PrismfallCutscenes.respond_to?(:kestrel_gauntlet_shatter)
          PrismfallCutscenes.kestrel_gauntlet_shatter
        end
        $player.party.each(&:heal)

        # PHASE 2: All-6 Pre-Mega Evolved + 1 Z-Move EACH (ONLY Ace #6 has 1 Rift Shield!)
        fracture_transition(to_past: false, mode: :overdrive)
        @active_overdrive = true
        p2_party = PHASE2_ROSTER.map do |s|
          build_pkmn(s, shield_id: (s[:ace_shield] ? PHASE2_ACE_BOSS_ID : nil), pre_mega: true)
        end
        t2 = build_trainer("Kestrel", p2_party, lose_text: "Heheh... yeah. You always were faster than the storm.")
        won = run_stage(t2, size: PHASE2_SIZE, field: :STORMFRONT, can_lose: false,
                        music: "Battle - Boss Final Bar", transition_mode: :exit, intermediate: false)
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
        @transition_mode = nil
        lower_curtain!
        restore_map_audio!
        if $player && ($player.party.equal?(p_k1[0..2]) || $player.party.equal?(p_k1[3..5]))
          $player.party = saved_present_party.map { |b| Marshal.load(b) }
        end
      end
    end
  end
end

# Seamless pbBattleAnimation wrapper active ONLY during KestrelMemoryGauntlet stages:
# eliminates the jarring return-to-overworld fade between all 6 timeline shifts.
if defined?(pbBattleAnimation) && !defined?(pbBattleAnimation_pf_k5)
  alias pbBattleAnimation_pf_k5 pbBattleAnimation
  def pbBattleAnimation(bgm = nil, battletype = 0, foe = nil, &block)
    mode = (defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet.transition_mode : nil)
    return pbBattleAnimation_pf_k5(bgm, battletype, foe, &block) if !mode

    kmg = Prismfall::KestrelMemoryGauntlet
    $game_temp.in_battle = true
    viewport = nil

    if mode == :enter
      # Stage 1A: full dramatic overworld flash + PrismfallVS splash + Stormfront BGM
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
      # Stages 1B, 1C, 1D, 1E, Phase 2: enter straight from Memory Fracture / Overdrive curtain!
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
