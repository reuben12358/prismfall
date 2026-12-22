#===============================================================================
# Prismfall Bosses - 134 The Ruin route: nobody holds back (Claude, 2026-12-22)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-22: "dont ease trainers on ruin route, give it ur best attempt at pure bullshit while being lore
# 'accurate'". From the moment you take the Mind Plate (Ch12), everybody you ever met fights you with the thing that
# makes them who they are (story/62-70; PROPOSAL.md 3, the cast). Standard and Hard; Casual has none of it.
#
#   Everybody     their Hard teams and the Hard AI, on Standard too. The ace has 2 bars (Hard: 3); alone against you on
#                 Hard, the lead has 2 as well. The Wardens' last stands get their sigil bosses.
#   Every pair    "I'd still rather lose beside them than win like you": when one falls, the other's Pokemon out there
#                 rises: its stronger attack and its Speed, one stage.
#   Ilana         the strategist: her lead is picked against yours, and each broken shield disables the move you just
#                 used. At Gloaming, "on her own conscience", every one of hers that falls costs yours 1/3 of its HP.
#   Juno          the orchards of Windfall Row: each of hers hangs on once at 1 HP. At the Eighteen Gates she has
#                 brought the orchard with her: grass grows up through the road and doesn't stop, and what falls feeds
#                 what's left (when one of hers goes down, the others get half their HP back, and whatever comes up
#                 in its place has grown: attack and Speed, +1 for the first to fall, +2 from then on).
#   Hollis        "Cogsworth is sealed against you": no switching for the first two rounds, and for two after each
#                 broken shield (Ghosts, Shed Shell and pivot moves get out, as ever).
#   Roman         "Hold the line behind me, all three of you": in a pair, his Pokemon draws every single-target hit.
#   Tessa         her notes: a move you've already used in the battle does 40% less.
#   Mila          "refuses to leave anyone behind": the first of the pair's to fall gets back up on half its HP. Her
#                 snow doesn't stop.
#   Reid          "chasing your shadow": every stat you raise, he raises.
#   Astrid        Isenmar's shields: Reflect and Light Screen from the first round, and again at each broken shield.
#   Vex           a thief: your Bag was empty before you walked in, and the first hit each of yours takes from him costs
#                 it whatever it's holding (it all comes back afterwards).
#   Harlan        Zygarde, "the Guardian of Order": your raised stats go back to nothing at the end of each round, and
#                 on its last bar it's Complete, at full HP.
#   Orin          the Resonance Dampener he turned on Zygarde (Ch12): no Mega Evolution and no Z-Power for you, and
#                 each broken shield switches off your Abilities.
#
# Nothing here is about which Pokemon you use: the story never knows or cares (Reuben, 2026-12-22: "at no point in the story
# does your choice of pokemon at any given time matter"). The rules are the people's.
# Every rule has a way through it, and no rule is explained before it bites (no hints, no warnings).
# LINES: stand-ins in voice; Gemini owns them. Test: tools/harness/run_ruin_rules.rb.
#===============================================================================
module Prismfall
  module Bosses
    module RuinRoute
      ACES  = [:FIXER_ILANA, :RIVAL_JUNO, :COMMANDER_HOLLIS, :RIVAL_ROMAN, :RIVAL_TESSA, :RIVAL_MILA, :RIVAL_REID,
               :CAPTAIN_ASTRID, :CHAMPION_HARLAN, :DIRECTOR_ORIN, :FIXER_VEX].freeze
      NAMED = /\A(LEADER|RIVAL|CHAMPION|COMMANDER|CAPTAIN|DIRECTOR|FIXER|DOCTOR)_/
      LAST_STANDS = [1, 96, 101, 196].freeze   # Core 038's Warden versions
      NOTES_MULT     = 0.6
      WINDFALL       = 2      # Juno at the Gates: 1/2 of the max HP for each of hers still standing
      LOCK_ROUNDS    = 2
      SCREEN_ROUNDS  = 5
      DISABLE_ROUNDS = 4
      COST           = 3      # Ilana at Gloaming: 1/3 of the max HP
      LINES = {
        :bond_first   => { :RIVAL_REID     => "That was for all of us!",
                           :RIVAL_TESSA    => "...Fine. Now I'm angry.",
                           :RIVAL_MILA     => "I've got you! Stay behind me!",
                           :RIVAL_ROMAN    => "Good. They bought us a turn. Use it.",
                           :COMMANDER_HOLLIS => "Close the gap! Nobody breaks formation!",
                           :CAPTAIN_ASTRID => "For the ones on the dunes. Again!" },
        :ilana_lead   => "I read your roster before you reached the stairs.",
        :ilana_break  => "You always do that next. Not this time.",
        :ilana_cost   => "Every one of mine takes a piece of you with it.",
        :juno_hold    => "Hold on! Just like the orchard in a gale. Hold on!",
        :juno_gates   => "I brought a bit of Windfall Row with me. You used to like it there.",
        :juno_fall    => "It feeds the roots. That's what a windfall is. We don't waste anything.",
        :hollis_seal  => "Seal the doors. Nobody leaves this line, and neither do you.",
        :roman_line   => "Eyes on me. You want them, you come through me.",
        :tessa_notes  => "Page twelve. I've been writing you down since Ferrow's Landing.",
        :mila_up      => "Nobody gets left behind. Get up. Get up!",
        :reid_echo    => "Anything you can do. I've been chasing that since the ferry.",
        :astrid_wall  => "Isenmar shields! Lock them!",
        :vex_bag      => "Go on, check your Bag. I've been in and out of it since Lucent.",
        :vex_nick     => "Ooh. Shiny. Mine.",
        :harlan_order => "Zygarde keeps the balance. It won't let you tip it.",
        :harlan_last  => "All of it, old friend. Every last cell.",
        :orin_damp    => "I built this to quiet a god. It'll do for you.",
        :orin_break   => "Louder. Take the rest of it away from them."
      }.freeze

      module_function

      # The Ruin route, on Standard or Hard.
      def on?
        return false if defined?(Prismfall::Difficulty) && Prismfall::Difficulty.casual?
        return true if Prismfall.respond_to?(:ruin_route?) && Prismfall.ruin_route?
        return defined?(Prismfall::Tallies) && Prismfall::Tallies.respond_to?(:ruin?) && Prismfall::Tallies.ruin? ? true : false
      end

      def named?(type); return type.to_s.match?(NAMED); end

      def ace_id(type);  return "RUIN_ACE_#{type}".to_sym; end

      #-------------------------------------------------------------------------
      # The trainers, as they load
      #-------------------------------------------------------------------------
      def apply(trainer)
        party = trainer.party.select { |p| p && !p.egg? }
        return if party.empty?
        type = trainer.trainer_type
        ver  = trainer.respond_to?(:version) ? trainer.version.to_i : 0
        pick_lead(trainer) if type == :FIXER_ILANA
        if ACES.include?(type) && ver % 100 < 50   # not the last stands, the Festival or the post-game
          Prismfall::Bosses.make_boss(trainer.party.last, ace_id(type))
          if Prismfall::Difficulty.hard? && party.length >= 5
            Prismfall::Bosses.make_boss(trainer.party.first, :RUIN_LEAD)
          end
        elsif LAST_STANDS.include?(ver)
          sigil = Prismfall::Bosses::Sigils.boss_id(trainer.name)
          sigil = :WARDEN_ACE_2BAR if !Prismfall::Bosses.exists?(sigil)
          Prismfall::Bosses.make_boss(trainer.party.last, sigil)
        end
      end

      # Ilana's lead: of hers (the ace stays last), the one with the best of it against your first able Pokemon.
      def pick_lead(trainer)
        mine = $player && $player.party.find { |p| p && p.able? }
        return if !mine || trainer.party.length < 3
        best = trainer.party[0...-1].each_with_index.max_by { |p, i| [edge(p, mine), -i] }
        i = best[1]
        trainer.party.unshift(trainer.party.delete_at(i)) if i > 0
      end

      # Her best hit's type chart (with STAB) against `other`, less the worst `other`'s own attacks do back.
      def edge(pkmn, other)
        return hit(pkmn, other) - hit(other, pkmn)
      end

      def hit(user, target)
        vals = user.moves.map do |m|
          d = GameData::Move.get(m.id)
          next 0.0 if d.power <= 0
          eff = Effectiveness.calculate(d.type, *target.types).to_f / Effectiveness::NORMAL_EFFECTIVE
          eff * (user.types.include?(d.type) ? 1.5 : 1.0)
        end
        return vals.max || 0.0
      end

      #-------------------------------------------------------------------------
      # One battle's memory: nil when the rules don't apply to it
      #-------------------------------------------------------------------------
      def memo(battle)
        return nil if !battle
        m = battle.instance_variable_get(:@pf_ruin)
        return m || nil if !m.nil?
        m = false
        if battle.respond_to?(:trainerBattle?) && battle.trainerBattle? && battle.opponent && on?
          foes = battle.opponent.select { |t| t && ACES.include?(t.trainer_type) }
          if !foes.empty?
            m = { :who => foes.map(&:trainer_type), :foes => foes, :said => {}, :seen => {}, :held => {}, :bonded => {},
                  :queue => [], :locked_until => -1, :grown => [], :windfalls => 0, :touched => [], :robbed => {}, :fallen => nil, :pair => battle.opponent.length > 1 }
            m[:gates]    = foes.any? { |t| t.trainer_type == :RIVAL_JUNO && t.version.to_i % 100 == 8 }
            m[:gloaming] = foes.any? { |t| t.trainer_type == :FIXER_ILANA && t.version.to_i % 100 == 3 }
          end
        end
        battle.instance_variable_set(:@pf_ruin, m)
        return m || nil
      end

      def with?(m, type); return m && m[:who].include?(type); end

      def trainer_of(battle, battler)
        return nil if !battler || !battler.opposes?
        return battle.pbGetOwnerFromBattlerIndex(battler.index)
      end

      def of?(battle, battler, type)
        t = trainer_of(battle, battler)
        return t && t.trainer_type == type ? true : false
      end

      # Each line once a battle.
      def say(battle, m, key, type)
        return if m[:said][key]
        m[:said][key] = true
        line = LINES[key]
        line = line[type] if line.is_a?(Hash)
        t = m[:foes].find { |f| f.trainer_type == type }
        return if !line || !t
        FieldEffects::StoryHooks.speak(battle, t, line)
      end

      def mine(battle);   return battle.allSameSideBattlers(0).select { |b| b && !b.fainted? }; end
      def theirs(battle); return battle.allOtherSideBattlers(0).select { |b| b && !b.fainted? }; end

      def rise(battle, b, stages = 1)
        stat = (b.attack >= b.spatk) ? :ATTACK : :SPECIAL_ATTACK
        [stat, :SPEED].each { |s| b.pbRaiseStatStage(s, stages, b) if b.pbCanRaiseStatStage?(s, b) }
      end

      #-------------------------------------------------------------------------
      # The first round
      #-------------------------------------------------------------------------
      def begin_battle(battle)
        m = memo(battle)
        return if !m || m[:begun]
        m[:begun] = true
        say(battle, m, :ilana_lead, :FIXER_ILANA)
        if with?(m, :COMMANDER_HOLLIS)
          say(battle, m, :hollis_seal, :COMMANDER_HOLLIS)
          m[:locked_until] = battle.turnCount + LOCK_ROUNDS - 1
        end
        raise_wall(battle, m) if with?(m, :CAPTAIN_ASTRID)
        if with?(m, :RIVAL_MILA) && (b = theirs(battle).find { |x| of?(battle, x, :RIVAL_MILA) })
          battle.pbStartWeather(b, :Hail, false)
        end
        if m[:gates]
          say(battle, m, :juno_gates, :RIVAL_JUNO)
          b = theirs(battle).first
          battle.pbStartTerrain(b, :Grassy, false) if b
        end
        say(battle, m, :orin_damp, :DIRECTOR_ORIN)
        say(battle, m, :vex_bag, :FIXER_VEX) if battle.rules["prismfall_no_bag_items"]
      end

      # Vex's fight, before it starts (its event calls this): the Bag's been gone through.
      def empty_bag
        setBattleRule("noBagItems") if on?
        return true
      end

      # ... and one of his hit one of yours: what it holds is his, once each. Remembered here, taken once the move is over.
      def touched(user, target)
        m = memo(user.battle)
        return if !m || !user.opposes?(target) || target.opposes? || !of?(user.battle, user, :FIXER_VEX)
        m[:touched] |= [target.index]
      end

      def pocket(battle, m)
        while (i = m[:touched].shift)
          b = battle.battlers[i]
          next if !b || b.fainted? || m[:robbed][b.pokemon]
          m[:robbed][b.pokemon] = true
          next if !b.item || b.unlosableItem?(b.item) || b.hasActiveAbility?(:STICKYHOLD)
          say(battle, m, :vex_nick, :FIXER_VEX)
          battle.pbDisplay(Prismfall::Bosses.text("Vex pocketed {1}'s {2}!", b.pbThis(true), b.itemName))
          b.pbRemoveItem(false)
        end
      end

      def raise_wall(battle, m)
        say(battle, m, :astrid_wall, :CAPTAIN_ASTRID)
        side = battle.sides[1]
        side.effects[PBEffects::Reflect]     = SCREEN_ROUNDS
        side.effects[PBEffects::LightScreen] = SCREEN_ROUNDS
        battle.pbDisplay(Prismfall::Bosses.text("Ice and iron locked together in front of the foes!"))
      end

      # Juno at the Gates: what falls feeds what's left.
      def windfall(battle, m)
        kin = battle.pbParty(1).select { |pk| pk && pk.able? && pk.hp < pk.totalhp }
        return if kin.empty?
        say(battle, m, :juno_fall, :RIVAL_JUNO)
        battle.pbDisplay(Prismfall::Bosses.text("The orchard took it back. The rest of her team drew strength from the roots!"))
        kin.each do |pk|
          b = battle.battlers.find { |x| x && x.opposes? && x.pokemon == pk }
          gain = [pk.totalhp / WINDFALL, 1].max
          b ? b.pbRecoverHP(gain) : pk.hp = [pk.hp + gain, pk.totalhp].min
        end
      end

      # ... and what comes up in its place comes up stronger (once each, when the round opens).
      def new_growth(battle)
        m = memo(battle)
        return if !m || !m[:gates] || battle.decision > 0
        theirs(battle).each do |b|
          next if !of?(battle, b, :RIVAL_JUNO) || m[:grown].include?(b.pokemonIndex)
          m[:grown] << b.pokemonIndex
          next if m[:windfalls] == 0
          battle.pbDisplay(Prismfall::Bosses.text("{1} came up stronger where the last one fell!", b.pbThis))
          rise(battle, b, [m[:windfalls], 2].min)
        end
      end

      #-------------------------------------------------------------------------
      # During a round
      #-------------------------------------------------------------------------
      # Roman's Pokemon stands in front of his partner's (single-target hits only, as Follow Me).
      def round_begins(battle)
        m = memo(battle)
        return if !m || !m[:pair] || !with?(m, :RIVAL_ROMAN)
        b = theirs(battle).find { |x| of?(battle, x, :RIVAL_ROMAN) }
        return if !b || theirs(battle).length < 2
        say(battle, m, :roman_line, :RIVAL_ROMAN)
        b.effects[PBEffects::FollowMe] = 1
      end

      # Tessa's notes: has your side used this move already?
      def noted?(move, user, target)
        m = memo(user.battle)
        return m && with?(m, :RIVAL_TESSA) && !user.opposes? && target.opposes? && m[:seen][move.id] ? true : false
      end

      def used(user, move)
        m = memo(user.battle)
        return if !m
        m[:seen][move.id] = true if !user.opposes? && move && move.id
        pocket(user.battle, m) if with?(m, :FIXER_VEX)
      end

      # Juno's hold on once at 1 HP (not the bosses: they have their bars).
      def holds?(user, target)
        m = memo(target.battle)
        return false if !m || !target.opposes? || !of?(target.battle, target, :RIVAL_JUNO)
        return false if target.hp <= 1 || Prismfall::Bosses.state_for(target) || m[:held][target.pokemon]
        m[:held][target.pokemon] = true
        m[:holding] = target.pokemon
        return true
      end

      def show_hold(target)
        m = memo(target.battle)
        return if !m || m[:holding] != target.pokemon
        m[:holding] = nil
        target.battle.pbDisplay(Prismfall::Bosses.text("{1} hung on by a stem!", target.pbThis))
        say(target.battle, m, :juno_hold, :RIVAL_JUNO)
      end

      # Reid: what you raise, he raises.
      def echo(battler, stat, gain)
        m = memo(battler.battle)
        return if !m || gain <= 0 || battler.opposes? || m[:echoing] || !with?(m, :RIVAL_REID)
        m[:echoing] = true
        begin
          theirs(battler.battle).each do |b|
            next if !of?(battler.battle, b, :RIVAL_REID) || !b.pbCanRaiseStatStage?(stat, b)
            say(battler.battle, m, :reid_echo, :RIVAL_REID)
            b.pbRaiseStatStage(stat, gain, b)
          end
        ensure
          m[:echoing] = false
        end
      end

      # A foe fell: what that sets off waits until the move (or the end of the round) is over.
      def fell(battle, battler)
        m = memo(battle)
        return if !m || !battler.opposes?
        m[:queue] << [battler.index, battler.pokemon, battler.pbThis]
        m[:fallen] ||= battler.pokemon if with?(m, :RIVAL_MILA) && !battler.pokemon.prismfall_boss_id
      end

      def settle(battle)
        m = memo(battle)
        return if !m || m[:settling]
        m[:settling] = true
        begin
          while (index, _pkmn, name = m[:queue].shift)
            next if battle.decision > 0
            bond(battle, m, index) if m[:pair]
            cost(battle, m, name) if m[:gloaming]
            if m[:gates]
              m[:windfalls] += 1
              windfall(battle, m)
            end
          end
        ensure
          m[:settling] = false
        end
      end

      def bond(battle, m, index)
        theirs(battle).each do |b|
          next if b.index == index
          t = trainer_of(battle, b)
          next if !t || battle.pbGetOwnerIndexFromBattlerIndex(b.index) == battle.pbGetOwnerIndexFromBattlerIndex(index)
          if !m[:bonded][t.trainer_type]
            m[:bonded][t.trainer_type] = true
            line = LINES[:bond_first][t.trainer_type]
            FieldEffects::StoryHooks.speak(battle, t, line) if line
          end
          rise(battle, b)
        end
      end

      def cost(battle, m, name)
        say(battle, m, :ilana_cost, :FIXER_ILANA)
        mine(battle).each do |b|
          next if !b.takesIndirectDamage?
          battle.pbDisplay(Prismfall::Bosses.text("{1} went down swinging at {2}!", name, b.pbThis(true)))
          b.pbReduceHP([b.totalhp / COST, 1].max)
          b.pbItemHPHealCheck
          b.pbFaint if b.fainted?
        end
      end

      # Mila's: the first to fall is back in the party on half its HP (never while it still lies in its place).
      def get_up(battle)
        m = memo(battle)
        return if !m || !m[:fallen] || m[:fallen] == :done || battle.decision > 0
        pkmn = m[:fallen]
        idx = battle.pbParty(1).index(pkmn)
        return if !idx || !pkmn.fainted? || battle.battlers.any? { |b| b && b.opposes? && b.pokemonIndex == idx }
        m[:fallen] = :done
        say(battle, m, :mila_up, :RIVAL_MILA)
        pkmn.heal
        pkmn.hp = [pkmn.totalhp / 2, 1].max
        battle.pbDisplay(Prismfall::Bosses.text("{1} got back up!", pkmn.name))
      end

      #-------------------------------------------------------------------------
      # The end of a round: Zygarde's order
      #-------------------------------------------------------------------------
      def round_ends(battle)
        m = memo(battle)
        return if !m || battle.decision > 0
        settle(battle)
        return if !with?(m, :CHAMPION_HARLAN) || theirs(battle).none? { |b| of?(battle, b, :CHAMPION_HARLAN) }
        raised = mine(battle).select { |b| b.stages.any? { |_s, v| v > 0 } }
        return if raised.empty?
        say(battle, m, :harlan_order, :CHAMPION_HARLAN)
        raised.each do |b|
          b.stages.each_key { |s| b.stages[s] = 0 if b.stages[s] > 0 }
          battle.pbDisplay(Prismfall::Bosses.text("Order returned. {1}'s raised stats went back to nothing!", b.pbThis))
        end
      end

      #-------------------------------------------------------------------------
      # A shield breaks
      #-------------------------------------------------------------------------
      def broke(battle, battler, bars_left)
        m = memo(battle)
        return if !m || !battler.opposes?
        if with?(m, :COMMANDER_HOLLIS)
          m[:locked_until] = battle.turnCount + LOCK_ROUNDS
          battle.pbDisplay(Prismfall::Bosses.text("The line closed up. There's no way out of it!"))
        end
        raise_wall(battle, m) if with?(m, :CAPTAIN_ASTRID)
        read_you(battle, m) if with?(m, :FIXER_ILANA)
        dampen(battle, m) if with?(m, :DIRECTOR_ORIN)
        complete(battle, battler, m) if battler.isSpecies?(:ZYGARDE) && bars_left <= 1
      end

      def read_you(battle, m)
        mine(battle).each do |b|
          mv = b.lastRegularMoveUsed
          next if !mv || b.effects[PBEffects::Disable] > 0 || b.pokemon.moves.none? { |x| x.id == mv }
          say(battle, m, :ilana_break, :FIXER_ILANA)
          b.effects[PBEffects::Disable]     = DISABLE_ROUNDS
          b.effects[PBEffects::DisableMove] = mv
          battle.pbDisplay(Prismfall::Bosses.text("{1}'s {2} was shut down!", b.pbThis, GameData::Move.get(mv).name))
        end
      end

      def dampen(battle, m)
        say(battle, m, :orin_break, :DIRECTOR_ORIN)
        mine(battle).each do |b|
          next if b.unstoppableAbility? || b.effects[PBEffects::GastroAcid]
          b.effects[PBEffects::GastroAcid] = true
          battle.pbDisplay(Prismfall::Bosses.text("The Dampener hummed. {1}'s Ability went quiet!", b.pbThis))
          b.pbOnLosingAbility(b.ability_id, true)
        end
      end

      def complete(battle, b, m)
        return if b.fainted? || !(b.form == 2 || b.form == 3)
        say(battle, m, :harlan_last, :CHAMPION_HARLAN)
        battle.pbDisplay(Prismfall::Bosses.text("You sense the presence of many!"))
        b.pbChangeForm(b.form + 2, Prismfall::Bosses.text("{1} transformed into its Complete Forme!", b.pbThis))
        b.pbRecoverHP(b.totalhp - b.hp) if b.hp < b.totalhp
      end

      # Hollis's line is closed (a round that already began under it stays closed).
      def locked?(battle, idx)
        m = memo(battle)
        return false if !m || battle.opposes?(idx) || battle.turnCount > m[:locked_until]
        b = battle.battlers[idx]
        return false if !b || b.fainted? || b.pbHasType?(:GHOST) || b.hasActiveItem?(:SHEDSHELL)
        return true
      end

      def dampened?(battle, idx)
        m = memo(battle)
        return m && with?(m, :DIRECTOR_ORIN) && !battle.opposes?(idx) ? true : false
      end
    end
  end
end

#===============================================================================
# The bosses
#===============================================================================
Prismfall::Bosses::RuinRoute::ACES.each do |type|
  Prismfall::Bosses.register(Prismfall::Bosses::RuinRoute.ace_id(type), {
    :bars          => { :HARD => 3, :default => 2 },
    :break_message => "{1}'s shield shattered!",
    :on_break      => { :cure_status => true, :reset_stats => :negative, :proc => Prismfall::Bosses::StoryAces::RISE }
  })
end
Prismfall::Bosses.register(:RUIN_LEAD, {
  :bars          => 2,
  :break_message => "{1}'s shield shattered!",
  :on_break      => { :cure_status => true, :reset_stats => :negative }
})

module Prismfall
  module Bosses
    class << self
      alias_method :pf_ruin_apply_trainer_rules, :apply_trainer_rules unless method_defined?(:pf_ruin_apply_trainer_rules)
      # First of all rules: a Pokemon that is a boss already is left alone by the ones after.
      def apply_trainer_rules(trainer)
        if trainer && trainer.respond_to?(:party) && RuinRoute.on? && RuinRoute.named?(trainer.trainer_type)
          RuinRoute.apply(trainer)
        end
        return pf_ruin_apply_trainer_rules(trainer)
      end

      if method_defined?(:construct_held?)
        alias_method :pf_ruin_construct_held?, :construct_held? unless method_defined?(:pf_ruin_construct_held?)
        def construct_held?(battler)
          return true if pf_ruin_construct_held?(battler)
          return false if !battler || !battler.isSpecies?(:ZYGARDE) || battler.form >= 4
          st = state_for(battler)
          return st && st.id == RuinRoute.ace_id(:CHAMPION_HARLAN) && !st.last_bar? ? true : false
        end
      end
    end
  end

  # Everybody brings their Hard team, on Standard too.
  module Difficulty
    class << self
      alias_method :pf_ruin_resolve_trainer_version, :resolve_trainer_version unless method_defined?(:pf_ruin_resolve_trainer_version)
      def resolve_trainer_version(tr_type, tr_name, version)
        ret = pf_ruin_resolve_trainer_version(tr_type, tr_name, version)
        return ret if ret != (version || 0) || !ret.is_a?(Integer) || ret < 0 || ret >= 100 || !tr_name.is_a?(String)
        return ret if !standard? || !Prismfall::Bosses::RuinRoute.on?
        type = GameData::TrainerType.try_get(tr_type)
        return ret if !type || !Prismfall::Bosses::RuinRoute.named?(type.id)
        return (GameData::Trainer.exists?(type.id, tr_name, ret + 100)) ? ret + 100 : ret
      end
    end
  end
end

if defined?(Prismfall::BossAI)
  module Prismfall
    module BossAI
      class << self
        alias_method :pf_ruin_hard?, :hard? unless method_defined?(:pf_ruin_hard?)
        def hard?; return pf_ruin_hard? || Prismfall::Bosses::RuinRoute.on?; end
      end
    end
  end
end

EventHandlers.add(:prismfall_boss_bar_broken, :prismfall_ruin_route,
  proc { |battle, battler, _id, _n, bars_left| Prismfall::Bosses::RuinRoute.broke(battle, battler, bars_left) }
)

#===============================================================================
# The battle
#===============================================================================
class Battle
  alias pf_ruin_pbOnAllBattlersEnteringBattle pbOnAllBattlersEnteringBattle unless method_defined?(:pf_ruin_pbOnAllBattlersEnteringBattle)
  def pbOnAllBattlersEnteringBattle
    pf_ruin_pbOnAllBattlersEnteringBattle
    Prismfall::Bosses::RuinRoute.begin_battle(self)
  end

  alias pf_ruin_pbCommandPhase pbCommandPhase unless method_defined?(:pf_ruin_pbCommandPhase)
  def pbCommandPhase
    Prismfall::Bosses::RuinRoute.get_up(self)
    Prismfall::Bosses::RuinRoute.new_growth(self)
    return pf_ruin_pbCommandPhase
  end

  alias pf_ruin_pbAttackPhase pbAttackPhase unless method_defined?(:pf_ruin_pbAttackPhase)
  def pbAttackPhase
    Prismfall::Bosses::RuinRoute.round_begins(self)
    return pf_ruin_pbAttackPhase
  end

  alias pf_ruin_pbEndOfRoundPhase pbEndOfRoundPhase unless method_defined?(:pf_ruin_pbEndOfRoundPhase)
  def pbEndOfRoundPhase
    ret = pf_ruin_pbEndOfRoundPhase
    Prismfall::Bosses::RuinRoute.round_ends(self)
    return ret
  end

  alias pf_ruin_pbCanSwitchOut? pbCanSwitchOut? unless method_defined?(:pf_ruin_pbCanSwitchOut?)
  def pbCanSwitchOut?(idxBattler, partyScene = nil)
    if Prismfall::Bosses::RuinRoute.locked?(self, idxBattler)
      partyScene&.pbDisplay(Prismfall::Bosses.text("The line is closed! {1} can't be switched out!", @battlers[idxBattler].pbThis))
      return false
    end
    return pf_ruin_pbCanSwitchOut?(idxBattler, partyScene)
  end

  alias pf_ruin_pbCanMegaEvolve? pbCanMegaEvolve? unless method_defined?(:pf_ruin_pbCanMegaEvolve?)
  def pbCanMegaEvolve?(idxBattler)
    return false if Prismfall::Bosses::RuinRoute.dampened?(self, idxBattler)
    return pf_ruin_pbCanMegaEvolve?(idxBattler)
  end
end

if defined?(PrismfallZ)
  module PrismfallZ
    class << self
      alias_method :pf_ruin_can_use?, :can_use? unless method_defined?(:pf_ruin_can_use?)
      def can_use?(battle, idx)
        return false if Prismfall::Bosses::RuinRoute.dampened?(battle, idx)
        return pf_ruin_can_use?(battle, idx)
      end
    end
  end
end

class Battle::Battler
  alias pf_ruin_pbUseMove pbUseMove unless method_defined?(:pf_ruin_pbUseMove)
  def pbUseMove(choice, specialUsage = false)
    ret = pf_ruin_pbUseMove(choice, specialUsage)
    Prismfall::Bosses::RuinRoute.used(self, choice[2]) if choice
    Prismfall::Bosses::RuinRoute.settle(@battle)
    return ret
  end

  alias pf_ruin_pbFaint pbFaint unless method_defined?(:pf_ruin_pbFaint)
  def pbFaint(showMessage = true)
    down = fainted? && !@fainted
    ret = pf_ruin_pbFaint(showMessage)
    Prismfall::Bosses::RuinRoute.fell(@battle, self) if down && @fainted
    return ret
  end

  alias pf_ruin_pbRaiseStatStage pbRaiseStatStage unless method_defined?(:pf_ruin_pbRaiseStatStage)
  def pbRaiseStatStage(stat, increment, user, showAnim = true, ignoreContrary = false)
    before = @stages[stat]
    ret = pf_ruin_pbRaiseStatStage(stat, increment, user, showAnim, ignoreContrary)
    Prismfall::Bosses::RuinRoute.echo(self, stat, @stages[stat] - before) if before
    return ret
  end

  alias pf_ruin_pbRaiseStatStageByCause pbRaiseStatStageByCause unless method_defined?(:pf_ruin_pbRaiseStatStageByCause)
  def pbRaiseStatStageByCause(stat, increment, user, cause, showAnim = true, ignoreContrary = false)
    before = @stages[stat]
    ret = pf_ruin_pbRaiseStatStageByCause(stat, increment, user, cause, showAnim, ignoreContrary)
    Prismfall::Bosses::RuinRoute.echo(self, stat, @stages[stat] - before) if before
    return ret
  end
end

class Battle::Move
  alias pf_ruin_pbReduceDamage pbReduceDamage unless method_defined?(:pf_ruin_pbReduceDamage)
  def pbReduceDamage(user, target)
    ds = target.damageState
    if ds.calcDamage > 1 && Prismfall::Bosses::RuinRoute.noted?(self, user, target)
      ds.calcDamage = [(ds.calcDamage * Prismfall::Bosses::RuinRoute::NOTES_MULT).floor, 1].max
      ds.pf_noted = true
    end
    pf_ruin_pbReduceDamage(user, target)
    Prismfall::Bosses::RuinRoute.touched(user, target) if !ds.substitute && ds.hpLost > 0
    return if ds.substitute || ds.hpLost <= 0 || ds.hpLost < target.hp
    return if !Prismfall::Bosses::RuinRoute.holds?(user, target)
    ds.hpLost      -= 1
    ds.totalHPLost -= 1
  end

  alias pf_ruin_pbEndureKOMessage pbEndureKOMessage unless method_defined?(:pf_ruin_pbEndureKOMessage)
  def pbEndureKOMessage(target)
    pf_ruin_pbEndureKOMessage(target)
    Prismfall::Bosses::RuinRoute.show_hold(target)
    m = Prismfall::Bosses::RuinRoute.memo(@battle)
    if target.damageState.pf_noted
      target.damageState.pf_noted = nil
      Prismfall::Bosses::RuinRoute.say(@battle, m, :tessa_notes, :RIVAL_TESSA) if m
    end
  end
end

class Battle::DamageState
  attr_accessor :pf_noted
end
