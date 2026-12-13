#===============================================================================
# Prismfall Bosses - 005 Bar breaks, defeat scripts and on-break effects
#===============================================================================
module Prismfall
  module Bosses
    PRIMAL_ORBS    = { :KYOGRE => :BLUEORB, :GROUDON => :REDORB }
    HAZARD_EFFECTS = [:StealthRock, :Spikes, :ToxicSpikes, :StickyWeb]
    SCREEN_EFFECTS = [:Reflect, :LightScreen, :AuroraVeil]

    #---------------------------------------------------------------------------
    # Safe point: resolve pending breaks/defeats, then sync PRISM_ARENA followers.
    #---------------------------------------------------------------------------
    def self.process(battle)
      return if !battle || !battle.respond_to?(:prismfall_boss_states)
      return if battle.instance_variable_get(:@prismfall_bosses_busy)
      return if battle.prismfall_boss_states.empty? && !battle.instance_variable_get(:@prismfall_prism_dirty)
      battle.instance_variable_set(:@prismfall_bosses_busy, true)
      begin
        battle.battlers.each do |b|
          next if !b || battle.decision > 0
          st = battle.prismfall_boss_states[b.pokemon]
          next if !st || !st.pending
          guard = 0
          while st.pending && battle.decision == 0 && guard < 12
            guard += 1
            (st.pending == :break) ? break_bar(battle, b, st) : run_defeat(battle, b, st, st.pending_defeat)
          end
        end
        apply_prism_interval(battle)
        apply_prism_order_once(battle)
        apply_prism_timed(battle)
        sync_prism_followers(battle) if battle.instance_variable_get(:@prismfall_prism_dirty) && battle.decision == 0
      ensure
        battle.instance_variable_set(:@prismfall_bosses_busy, false)
      end
    end

    def self.effect_list(value)
      value = resolve(value)
      return [] if value.nil?
      return value.is_a?(Array) ? value.compact : [value]
    end

    def self.condition_ok?(e, battle, battler, st)
      return true if !e[:condition]
      return e[:condition].call(battle, battler, st) ? true : false
    end

    # Handcrafted Shield Break Special Effects (target-centered prism shatter,
    # white flash, camera shake, 20 angular pixel shards, and 2 shockwave rings).
    def self.play_shield_break_vfx(battle, battler, st)
      return if !battle || !battler
      theme = st && st.data ? st.data[:vfx_theme] : nil
      if defined?(pbSEPlay)
        se1 = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Boss Shield Break")) ? "Boss Shield Break" : "Battle damage super"
        se2 = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Glass Shatter Burst")) ? "Glass Shatter Burst" : nil
        se3 = (theme == :overdrive && FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/PF_SFX_BlackFlash")) ? "PF_SFX_BlackFlash" : nil
        pbSEPlay(se1, 100, (theme == :overdrive ? 92 : 104)) rescue nil
        pbSEPlay(se2, 90, (theme == :overdrive ? 88 : 110)) rescue nil if se2
        pbSEPlay(se3, 88, 100) rescue nil if se3
      end
      return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap) || !defined?(Graphics)
      scene = battle.respond_to?(:scene) ? battle.scene : nil
      return if !scene

      # Locate target battler center on screen (fallback to standard opponent center)
      cx = Graphics.width * 3 / 4
      cy = Graphics.height * 2 / 5
      poke_spr = nil
      if scene.respond_to?(:sprites) && scene.sprites && scene.sprites["pokemon_#{battler.index}"]
        poke_spr = scene.sprites["pokemon_#{battler.index}"]
        if poke_spr.respond_to?(:getCenter)
          c = poke_spr.getCenter(true) rescue nil
          if c.is_a?(Array) && c.length >= 2
            cx, cy = c[0].to_i, c[1].to_i
          end
        elsif poke_spr.respond_to?(:x) && poke_spr.respond_to?(:y)
          cx = poke_spr.x.to_i
          cy = poke_spr.y.to_i - 36
        end
      end

      case theme
      when :overdrive
        col_core  = Color.new(255, 240, 255, 255)
        col_main  = Color.new(255, 84, 214, 255)
        col_edge  = Color.new(255, 210, 96, 255)
        flash_col = Color.new(255, 160, 235, 195)
      when :prism
        col_core  = Color.new(255, 252, 224, 255)
        col_main  = Color.new(102, 224, 255, 255)
        col_edge  = Color.new(255, 204, 88, 255)
        flash_col = Color.new(220, 248, 255, 185)
      else
        col_core  = Color.new(255, 255, 255, 255)
        col_main  = Color.new(124, 214, 255, 255)
        col_edge  = Color.new(255, 188, 92, 255)
        flash_col = Color.new(235, 248, 255, 175)
      end

      w = Graphics.width
      h = Graphics.height
      vp = Viewport.new(0, 0, w, h)
      vp.z = 100_005
      flash_sp = Sprite.new(vp)
      fx_sp    = Sprite.new(vp)
      orig_tone = (poke_spr && poke_spr.respond_to?(:tone) && poke_spr.tone) ? poke_spr.tone.clone : nil
      orig_px   = (poke_spr && poke_spr.respond_to?(:x)) ? poke_spr.x : nil
      begin
        flash_sp.bitmap = Bitmap.new(w, h)
        flash_sp.bitmap.fill_rect(0, 0, w, h, flash_col)
        flash_sp.opacity = 255
        fx_sp.bitmap = Bitmap.new(w, h)

        # Deterministic 20 angular shards radiating from the broken shield
        shards = 20.times.map do |k|
          ang = (k * Math::PI * 2.0 / 20.0) + ((k % 3) - 1) * 0.11
          spd = 3.2 + (k % 5) * 1.35
          sz  = (k % 3 == 0) ? 8 : ((k % 2 == 0) ? 6 : 4)
          { x: cx.to_f, y: cy.to_f, vx: Math.cos(ang) * spd, vy: Math.sin(ang) * spd - 1.4,
            sz: sz, col: (k % 3 == 0 ? col_core : (k % 2 == 0 ? col_main : col_edge)) }
        end

        34.times do |f|
          # Impact flash & target sprite hit-flash + jolt
          flash_sp.opacity = (f < 10) ? [255 - f * 26, 0].max : 0
          if poke_spr && !poke_spr.disposed?
            if f < 8
              poke_spr.tone = Tone.new(255, 255, 255, 0) if poke_spr.respond_to?(:tone=)
              poke_spr.x = orig_px + ((f % 2 == 0) ? 6 : -6) if orig_px && poke_spr.respond_to?(:x=)
            elsif f < 16
              tval = ((16 - f) * 28).to_i
              poke_spr.tone = Tone.new(tval, tval, tval, 0) if poke_spr.respond_to?(:tone=)
              poke_spr.x = orig_px + ((f % 2 == 0) ? 3 : -3) if orig_px && poke_spr.respond_to?(:x=)
            elsif f == 16
              poke_spr.tone = orig_tone.clone if orig_tone && poke_spr.respond_to?(:tone=)
              poke_spr.x = orig_px if orig_px && poke_spr.respond_to?(:x=)
            end
          end

          # Subtle scene shake on first 14 frames
          if f < 14
            vp.ox = (f % 2 == 0) ? 4 : -4
            vp.oy = (f % 3 == 0) ? 3 : -3
          else
            vp.ox = 0
            vp.oy = 0
          end

          fx_sp.bitmap.clear
          alpha_k = (f < 22) ? 1.0 : [(34 - f) / 12.0, 0.0].max

          # 2 Expanding pixel-crisp shockwave rings (diamond-octagonal prism burst)
          [0, 5].each_with_index do |delay, ridx|
            rf = f - delay
            next if rf < 0 || rf > 20
            rad = 14 + rf * (ridx == 0 ? 7 : 5)
            ra = ((1.0 - rf / 21.0) * 240).to_i
            rc = ridx == 0 ? Color.new(col_main.red, col_main.green, col_main.blue, ra) :
                             Color.new(col_edge.red, col_edge.green, col_edge.blue, ra)
            steps = 36
            steps.times do |s|
              a = s * Math::PI * 2.0 / steps
              rx = (cx + Math.cos(a) * rad).to_i
              ry = (cy + Math.sin(a) * rad * 0.72).to_i
              fx_sp.bitmap.fill_rect(rx - 2, ry - 2, 4, 4, rc)
            end
          end

          # 20 Angular prism shards exploding outward with gravity
          shards.each do |sh|
            sh[:x] += sh[:vx]
            sh[:y] += sh[:vy]
            sh[:vy] += 0.24
            sa = (255 * alpha_k).to_i
            next if sa <= 0
            c1 = Color.new(sh[:col].red, sh[:col].green, sh[:col].blue, sa)
            c2 = Color.new(255, 255, 255, (sa * 0.85).to_i)
            sx = sh[:x].to_i
            sy = sh[:y].to_i
            sz = sh[:sz]
            fx_sp.bitmap.fill_rect(sx - sz / 2, sy - sz / 2, sz, sz, c1)
            fx_sp.bitmap.fill_rect(sx - 1, sy - sz, 2, sz * 2, c2) if sz >= 6
            fx_sp.bitmap.fill_rect(sx - sz, sy - 1, sz * 2, 2, c1) if sz >= 8
          end

          if scene.respond_to?(:wait)
            scene.wait(1, true)
          else
            Graphics.update
          end
        end
      ensure
        if poke_spr && !poke_spr.disposed?
          poke_spr.tone = orig_tone if orig_tone && poke_spr.respond_to?(:tone=)
          poke_spr.x = orig_px if orig_px && poke_spr.respond_to?(:x=)
        end
        [flash_sp, fx_sp].each do |sp|
          if sp && !sp.disposed?
            sp.bitmap.dispose if sp.bitmap && !sp.bitmap.disposed?
            sp.dispose
          end
        end
        vp.dispose if vp && !vp.disposed?
      end
    end

    def self.break_bar(battle, battler, st)
      st.pending     = nil
      st.breaks_done += 1
      n              = st.breaks_done          # the n-th bar was just depleted
      st.bars_left  -= 1
      st.phase_turn  = 0
      effects = effect_list(st.data[:on_break]) + effect_list((st.data[:breaks] || {})[n])
      effects = effects.select { |e| condition_ok?(e, battle, battler, st) }
      play_shield_break_vfx(battle, battler, st)
      msg = st.data.key?(:break_message) ? st.data[:break_message] : BREAK_MESSAGE
      battle.pbDisplay(text(msg, battler.pbThis)) if msg && !msg.empty?
      battle.scene.pbTrainerBattleSpeech("bossBreak#{n}") if battle.scene.respond_to?(:pbTrainerBattleSpeech) rescue nil
      # Refill for the next bar (overflow already discarded).
      frac = effects.map { |e| e[:refill] }.compact.last || 1.0
      target = [[(battler.totalhp * frac).round, 1].max, battler.totalhp].min
      battler.pbRecoverHP(target - battler.hp) if target > battler.hp
      effects.each { |e| apply_effect(battle, battler, st, e) }
      update_ball_rule(battle, st)
      battle.scene.pbRefreshOne(battler.index) if battle.scene.respond_to?(:pbRefreshOne)
      PBDebug.log("[Prismfall Bosses] #{battler.pbThis} bar #{n} broke; #{st.bars_left} left")
      EventHandlers.trigger(:prismfall_boss_bar_broken, battle, battler, st.id, n, st.bars_left)
      finish_battle(battle, st) if st.end_decision
    end

    # Survival-type on-defeat effects (:end_battle / :survive) whose condition holds now.
    def self.survive_defeat_effects(battle, battler, st)
      list = effect_list(st.data[:on_defeat]).select { |e| e[:end_battle] || e[:survive] || e[:revive] }
      list = list.select { |e| condition_ok?(e, battle, battler, st) }
      return (list.empty?) ? nil : list
    end

    # effects = nil: called from pbFaint (the boss really faints); only effects
    # without :end_battle/:survive run. Otherwise the boss stays at 1 HP.
    def self.run_defeat(battle, battler, st, effects)
      return if st.defeated
      st.pending  = nil
      st.defeated = true
      st.bars_left = 0
      if effects.nil?
        effects = effect_list(st.data[:on_defeat]).reject { |e| e[:end_battle] || e[:survive] || e[:revive] }
        effects = effects.select { |e| condition_ok?(e, battle, battler, st) }
      end
      effects.each { |e| apply_effect(battle, battler, st, e) }
      # :revive => fraction (or a proc returning one): the last bar refills instead of falling (Gilded Arceus).
      rev = effects.map { |e| e[:revive] }.compact.last
      rev = rev.call(battle, battler, st) if rev.respond_to?(:call)
      if rev.is_a?(Numeric) && rev > 0 && !st.end_decision && !battler.fainted?
        st.defeated  = false
        st.bars_left = 1
        st.revives  += 1
        target = [[(battler.totalhp * rev).round, 1].max, battler.totalhp].min
        battler.pbRecoverHP(target - battler.hp) if target > battler.hp
        battle.scene.pbRefreshOne(battler.index) if battle.scene.respond_to?(:pbRefreshOne)
        EventHandlers.trigger(:prismfall_boss_bar_refilled, battle, battler, st.id, st.revives)
        # :carry => true: the hit that emptied the bar keeps going into the refill (so a refill costs HP, not a turn).
        carry = (effects.any? { |e| e[:carry] }) ? st.last_overflow.to_i : 0
        st.last_overflow = 0
        battler.pbReduceHP(carry, false) if carry > 0 && !battler.fainted?    # may empty it again (the next refill)
        return
      end
      EventHandlers.trigger(:prismfall_boss_defeated, battle, battler, st.id, st.result)
      finish_battle(battle, st) if st.end_decision
    end

    def self.finish_battle(battle, st)
      battle.decision = st.end_decision if battle.decision == 0
    end

    #---------------------------------------------------------------------------
    # One effect Hash. Keys are applied in this fixed order.
    #---------------------------------------------------------------------------
    def self.apply_effect(battle, b, st, e)
      name = b.pbThis
      (Array(e[:message]) + Array(e[:messages])).each { |m| battle.pbDisplay(text(m, name)) }
      battle.pbCommonAnimation(e[:animation], b) if e[:animation]
      battle.scene.pbTrainerBattleSpeech(e[:speech].to_s) if e[:speech] && battle.scene.respond_to?(:pbTrainerBattleSpeech)
      if e[:cure_status]
        b.pbCureStatus(true) if b.status != :NONE
        b.pbCureConfusion if e[:cure_status] == :all && b.respond_to?(:pbCureConfusion)
      end
      reset_stats(b, e[:reset_stats]) if e[:reset_stats]
      if e.key?(:form)
        f = (e[:form] == :match_type) ? form_for_type(b.species, b.types[0]) : resolve(e[:form], battle, b)
        change_form(b, st, f, e[:form_message])
      end
      if e[:types]
        t = Array(e[:types])
        (t.length == 1) ? b.pbChangeTypes(t[0]) : b.types = t
      end
      change_ability(b, e[:ability]) if e[:ability]
      b.item = e[:item] if e.key?(:item)
      set_moves(battle, b, resolve(e[:moves], battle, b)) if e[:moves]
      learn_moves(battle, b, e[:learn]) if e[:learn]
      raise_stats(b, e[:stats]) if e[:stats]
      battle.change_field(e[:field], e[:field_message]) if e[:field] && battle.respond_to?(:change_field)
      (apply_prism_order(battle, b, st) || prism_turn(battle)) if e[:prism_turn]   # :prism_order bosses move to the new bar's fields
      start_weather(battle, b, e[:weather], e[:weather_permanent]) if e[:weather]
      battle.pbStartTerrain(b, e[:terrain], !e[:terrain_permanent]) if e[:terrain]
      clear_side_effects(battle, b, e[:clear_hazards], HAZARD_EFFECTS, "The hazards around {1} were swept away!") if e[:clear_hazards]
      clear_side_effects(battle, b, e[:clear_screens] == true ? :foe : e[:clear_screens], SCREEN_EFFECTS,
                         "{1} shattered the barriers!") if e[:clear_screens]
      Array(e[:heal_allies] ? b.allAllies : []).each { |a| a.pbRecoverHP((a.totalhp * e[:heal_allies]).round) if a.canHeal? }
      summon(battle, b, e[:summon]) if e[:summon]
      pbBGMPlay(e[:music]) if e[:music]
      primal(battle, b) if e[:primal]
      e[:proc].call(battle, b, st) if e[:proc]
      st.result = e[:result] if e.key?(:result)
      st.end_decision = ((e[:end_battle] == true) ? 1 : e[:end_battle]) if e[:end_battle]
    end

    def self.reset_stats(b, mode)
      if mode == :negative
        b.stages.each_key { |s| b.stages[s] = 0 if b.stages[s] < 0 }
      else
        b.pbResetStatStages
      end
    end

    def self.raise_stats(b, stats)
      stats.each do |stat, n|
        if n > 0
          b.pbRaiseStatStage(stat, n, b) if b.pbCanRaiseStatStage?(stat, b)
        elsif n < 0
          b.pbLowerStatStage(stat, -n, b) if b.pbCanLowerStatStage?(stat, b)
        end
      end
    end

    def self.change_form(b, st, form, msg)
      return if !form.is_a?(Integer)
      msg ||= text("{1} transformed!", b.pbThis)
      # A trainer's PBS "Form = n" pins the form (Pokemon#forced_form) for species with a getForm handler
      # (Silvally, Arceus, Giratina): unpin it, or the battler changes form but keeps the old form's types and stats.
      pk = b.pokemon
      pk.forced_form = nil if pk && pk.respond_to?(:forced_form=) && !pk.forced_form.nil?
      b.pbChangeForm(form, text(msg, b.pbThis))
      ab = resolve(st.data[:ability])   # Pokemon#form= clears a forced ability
      if ab
        b.pokemon.ability = ab
        b.ability = ab
      end
    end

    def self.change_ability(b, ability)
      old = b.ability_id
      b.ability = ability
      b.battle.pbDisplay(text("{1} gained {2}!", b.pbThis, GameData::Ability.get(ability).name))
      b.pbOnLosingAbility(old) if b.respond_to?(:pbOnLosingAbility)
      b.pbTriggerAbilityOnGainingIt if b.respond_to?(:pbTriggerAbilityOnGainingIt)
    end

    # The form of `species` whose only type is `type` (Arceus/Silvally style).
    def self.form_for_type(species, type)
      return nil if !type
      (0..40).each do |f|
        sp = GameData::Species.get_species_form(species, f)
        next if !sp || sp.form != f
        return f if sp.types == [type]
      end
      return nil
    end

    def self.set_moves(battle, b, list)
      list = Array(list).compact.first(Pokemon::MAX_MOVES)
      return if list.empty? || b.effects[PBEffects::Transform] == true
      return if b.moves.map { |m| m && m.id } == list
      pkmn = b.pokemon
      pkmn.forget_all_moves
      list.each { |m| pkmn.learn_move(m) }
      b.moves = pkmn.moves.map { |m| Battle::Move.from_pokemon_move(battle, m) }
      b.effects[PBEffects::ChoiceBand] = nil if defined?(PBEffects::ChoiceBand)
    end

    # { slot => :MOVE } or [:MOVE, ...] (fills empty slots, then replaces the last).
    def self.learn_moves(battle, b, spec)
      list = b.moves.map { |m| m && m.id }
      if spec.is_a?(Hash)
        spec.each { |slot, m| list[slot] = m }
      else
        Array(spec).each do |m|
          next if list.include?(m)
          (list.compact.length < Pokemon::MAX_MOVES) ? list[list.compact.length] = m : list[-1] = m
        end
      end
      set_moves(battle, b, list.compact)
      Array(spec.is_a?(Hash) ? spec.values : spec).each do |m|
        battle.pbDisplay(text("{1} learned {2}!", b.pbThis, GameData::Move.get(m).name))
      end
    end

    def self.start_weather(battle, b, w, permanent)
      w = Array(w)
      battle.pbStartWeather(b, w[0], !permanent, true)
    end

    # which: true/:own = the boss's side, :foe = the player's side, :both.
    def self.clear_side_effects(battle, b, which, names, msg)
      sides = case which
              when :foe  then [b.pbOpposingSide]
              when :both then [b.pbOwnSide, b.pbOpposingSide]
              else            [b.pbOwnSide]
              end
      cleared = false
      sides.each do |side|
        names.each do |n|
          next if !PBEffects.const_defined?(n)
          eff = PBEffects.const_get(n)
          v = side.effects[eff]
          next if !v || v == 0
          side.effects[eff] = (v == true) ? false : 0
          cleared = true
        end
      end
      battle.pbDisplay(text(msg, b.pbThis)) if cleared
    end

    def self.primal(battle, b)
      orb = PRIMAL_ORBS[b.species]
      b.item = orb if orb && !b.hasActiveItem?(orb)
      return if !battle.respond_to?(:pbPrimalReversion)
      battle.pbPrimalReversion(b.index)
      b.pbTriggerAbilityOnGainingIt if b.respond_to?(:pbTriggerAbilityOnGainingIt)
    end

    #---------------------------------------------------------------------------
    # Summon an ally: spec = { :species, :level, :moves, :item, :ability, :boss => :ID, :message }
    #---------------------------------------------------------------------------
    def self.summon(battle, boss, spec)
      spec = resolve(spec, battle, boss)
      return if !spec.is_a?(Hash) || !spec[:species]
      level = spec[:level] || boss.level
      if !battle.wildBattle?
        battle.pbDisplay(text("...but no help came!"))
        return
      end
      party = battle.pbParty(boss.index)
      if battle.respond_to?(:pbGenerateAllyBattler)   # EBDX Renovation SOS helper (wild battles)
        before = battle.battlers.map { |x| x && x.pokemon }
        battle.pbGenerateAllyBattler(spec[:species], level)
        b = battle.battlers.find { |x| x && x.pokemon && !x.opposes?(boss.index) && before.none? { |p| p.equal?(x.pokemon) } }
        return if !b
        dress_ally(b.pokemon, spec)
        b.pbInitPokemon(b.pokemon, b.pokemonIndex)
        battle.scene.pbRefreshOne(b.index) if battle.scene.respond_to?(:pbRefreshOne)
        battle.pbDisplay(text(spec[:message], boss.pbThis(true), b.pokemon.name)) if spec[:message]
        return
      end
      # Vanilla: only into an existing, fainted slot on the boss's side.
      slot = battle.battlers.find { |x| x && x.index != boss.index && !x.opposes?(boss.index) && x.fainted? }
      if !slot
        battle.pbDisplay(text("...but no help came!"))
        return
      end
      pkmn = Pokemon.new(spec[:species], level)
      dress_ally(pkmn, spec)
      party.push(pkmn)
      battle.pbPartyOrder(boss.index).push(party.length - 1)
      battle.pbRecallAndReplace(slot.index, party.length - 1, true)
      battle.pbDisplay(text(spec[:message] || "{2} came to {1}'s aid!", boss.pbThis(true), pkmn.name))
      battle.pbOnBattlerEnteringBattle(slot.index)
    end

    def self.dress_ally(pkmn, spec)
      if spec[:moves]
        pkmn.forget_all_moves
        Array(spec[:moves]).first(Pokemon::MAX_MOVES).each { |m| pkmn.learn_move(m) }
      end
      pkmn.item    = spec[:item] if spec.key?(:item)
      pkmn.ability = spec[:ability] if spec[:ability]
      pkmn.prismfall_boss_id = spec[:boss] if spec[:boss] && exists?(spec[:boss])
      pkmn.calc_stats
      pkmn.heal
    end

    #---------------------------------------------------------------------------
    # PRISM_ARENA (Field Effects plugin, 136_Field_PrismArena.rb)
    #---------------------------------------------------------------------------
    # The arena's LIVE state Hash (writable :interval, the :turn / :set_order lambdas). Not
    # FieldEffects.prism_state: that is a frozen read-only summary without the lambdas, and going through it
    # left :prism_turn dead on every bar break and made :prism_interval raise FrozenError (2026-11-25).
    def self.prism_state(battle)
      return nil if !defined?(FieldEffects) || !battle
      st = FieldEffects.state(battle)
      pr = (st.is_a?(Hash)) ? st[:prism] : nil
      return (pr.is_a?(Hash)) ? pr : nil
    end

    # :prism_interval => n sets the arena's (writable) rounds-per-turn once it exists; :prism_telegraph => n its
    # rounds of warning before each turn (Arceus: 2 on Casual, 1 on Standard / Hard; BALANCE.md section 7).
    PRISM_WRITABLE = [[:prism_interval, :interval, :@prismfall_prism_interval_done],
                      [:prism_telegraph, :telegraph, :@prismfall_prism_telegraph_done]].freeze

    def self.apply_prism_interval(battle)
      pr = nil
      PRISM_WRITABLE.each do |key, slot, flag|
        next if battle.instance_variable_get(flag)
        pr ||= prism_state(battle)
        return if !pr
        boss_battlers(battle).each do |b|
          n = resolve(state_for(b).data[key])
          next if !n.is_a?(Integer)
          pr[slot] = n
          battle.instance_variable_set(flag, true)
        end
      end
    end

    # The arena's default since 2026-12-09 is that the trainers' knockouts choose the Plate (no timer). A boss whose
    # trick is to follow the turning (:follow_prism: NULL re-indexing its Memory), or one that says :prism_timed => true,
    # turns the Plates on its own clock: while it is on the field the arena runs the timed tour of all eighteen, as it
    # always did. A boss with :prism_order (Arceus) has set its own timed order by then and is left alone.
    def self.apply_prism_timed(battle)
      return if battle.instance_variable_get(:@prismfall_prism_timed_done)
      pr = prism_state(battle)
      return if !pr || pr[:mode] != :answer || !pr[:set_order].respond_to?(:call)
      wants = boss_battlers(battle).any? do |b|
        d = state_for(b).data
        resolve(d[:prism_timed]) || d[:follow_prism]
      end
      return if !wants
      battle.instance_variable_set(:@prismfall_prism_timed_done, true)
      pr[:set_order].call(battle, nil, :curated)
    end

    # Turns the Plates now through the arena's own announced :turn.
    def self.prism_turn(battle)
      pr = prism_state(battle)
      return false if !pr || !pr[:turn].respond_to?(:call)
      ret = pr[:turn].call(battle)
      sync_prism_followers(battle)
      return ret
    end

    # :prism_order => [[field, ...], ...] (one list per bar; the last list repeats) or a proc returning that:
    # the arena only cycles among the current bar's fields (Arceus: each bar's three gym fields, in gym order).
    # Set when the boss enters (and the Plates turn at once to the bar's first field) and again at every break.
    def self.prism_window(st)
      order = resolve(st.data[:prism_order])
      return nil if !order.is_a?(Array) || order.empty?
      list = order[[st.phase - 1, order.length - 1].min]
      return (list.is_a?(Array) && !list.empty?) ? list : nil
    end

    # Once per battle, as soon as the arena's state exists: the first bar's fields, and the Plates turn to them.
    def self.apply_prism_order_once(battle)
      return if battle.instance_variable_get(:@prismfall_prism_order_done) || battle.decision != 0
      return if !prism_state(battle)
      boss_battlers(battle).each do |b|
        st = state_for(b)
        next if !prism_window(st)
        battle.instance_variable_set(:@prismfall_prism_order_done, true)
        apply_prism_order(battle, b, st)
        break
      end
    end

    # :prism_best_field => true (or a difficulty Hash): at a bar break (never when the boss enters) the Plates skip to
    # the field of the new window whose type is best against the player's active Pokemon, and the cycle goes on from
    # there in window order (BALANCE.md section 7, "Phase break": Arceus, every difficulty). Ties keep the window order.
    def self.apply_prism_order(battle, battler, st, turn_now = true)
      window = prism_window(st)
      pr = prism_state(battle)
      return false if !window || !pr || !pr[:set_order].respond_to?(:call)
      start = (st.breaks_done > 0 && resolve(st.data[:prism_best_field])) ? prism_best_field(battle, battler, window, pr) : nil
      return false if !pr[:set_order].call(battle, window, :custom, start)
      if start && start != window.first
        foe = prism_best_targets(battle, battler).first
        battle.pbDisplay(text("{1} turns the Plates against {2}!", battler.pbThis, foe.pbThis(true))) if foe
      end
      prism_turn(battle) if turn_now
      return true
    end

    # The player's own active Pokemon (a tag partner such as Judgment's Giratina doesn't count), else the boss's foes.
    def self.prism_best_targets(battle, boss)
      foes = battle.allOtherSideBattlers(boss.index).reject(&:fainted?)
      own  = foes.select { |f| battle.pbOwnedByPlayer?(f.index) }
      return (own.empty?) ? foes : own
    end

    # Abilities and items that make a type harmless to their holder (the pick shouldn't hand the player a free switch).
    PRISM_TYPE_IMMUNITY = {
      :GROUND => [:LEVITATE, :EARTHEATER], :FIRE => [:FLASHFIRE, :WELLBAKEDBODY], :WATER => [:WATERABSORB, :STORMDRAIN, :DRYSKIN],
      :ELECTRIC => [:VOLTABSORB, :LIGHTNINGROD, :MOTORDRIVE], :GRASS => [:SAPSIPPER]
    }.freeze

    def self.prism_type_score(type, target)
      return 0.0 if (PRISM_TYPE_IMMUNITY[type] || []).any? { |a| target.hasActiveAbility?(a) }
      return 0.0 if type == :GROUND && target.hasActiveItem?(:AIRBALLOON)
      return Effectiveness.calculate(type, *target.pbTypes(true)).to_f
    end

    def self.prism_best_field(battle, boss, window, pr)
      tmap = pr[:type_map]
      targets = prism_best_targets(battle, boss)
      return nil if !tmap || targets.empty?
      best = nil
      best_score = nil
      window.each do |f|
        next if !tmap[f]
        score = targets.sum { |t| prism_type_score(tmap[f], t) }
        best, best_score = f, score if best_score.nil? || score > best_score
      end
      return best
    end

    # Bosses with :follow_prism take the form (sprite) and moveset of the
    # ascendant Plate's type. The arena already re-types Multitype battlers.
    #   :items => { :FIRE => :FIREMEMORY, ..., :default => nil }   also swaps the held item (Silvally's Memories)
    # Nothing changes during the arena's opening rounds (no Plate ascendant yet).
    def self.sync_prism_followers(battle)
      battle.instance_variable_set(:@prismfall_prism_dirty, false)
      pr = prism_state(battle)
      return if !pr || !pr[:field]
      type = pr[:type] || :NORMAL
      boss_battlers(battle).each do |b|
        fp = resolve(state_for(b).data[:follow_prism])
        next if !fp.is_a?(Hash)
        items = resolve(fp[:items])
        if items.is_a?(Hash)
          it = items.key?(type) ? items[type] : items[:default]
          it = nil if it && !GameData::Item.exists?(it)
          b.item = it if b.item_id != it
        end
        if fp[:form] != false
          f = form_for_type(b.species, type)
          if f && f != b.form
            msg = fp[:form_message]
            msg = msg.call(type) if msg.respond_to?(:call)     # a proc { |type| "..." } may word each type itself
            change_form(b, state_for(b), f, text(msg || "{1} took on the {2} type!", b.pbThis,
                                                 GameData::Type.get(type).name))
          end
        end
        sets = resolve(fp[:movesets])
        set_moves(battle, b, sets[type] || sets[:default]) if sets.is_a?(Hash) && (sets[type] || sets[:default])
      end
    end
  end
end

# The arena rotates on its own every few rounds; follow it at the next safe point
# (after its Multitype announcement), not mid-rotation.
EventHandlers.add(:prismfall_field_overlay_changed, :prismfall_bosses_follow_prism,
  proc { |battle, field_id, _old_ids, _new_ids|
    battle.instance_variable_set(:@prismfall_prism_dirty, true) if field_id == :PRISM_ARENA
  }
)
