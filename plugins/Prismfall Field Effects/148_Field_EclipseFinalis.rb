#===============================================================================
# ECLIPSE_FINALIS - the obsidian-and-prism crucible Kestrel's Resonance Gauntlet
# opens under a burning eclipse (Act 5, Hidden Crypts / Ruin Eighteen Gates).
#
# Reworked 2026-12-10. The first version stacked flat boosts (blades x1.5,
# Dark/Steel/Ghost x1.3, a knockout surge, "rain hides it"), which read as the
# Colosseum's knockout rule laid over the Starlight Arena's sky rule. This one
# is built only from what an eclipse IS, and shares no rule with either:
#
#   THE CLOCK      five rounds, over and over: Penumbra (2), Totality (2),
#                  Diamond Ring (1). Every change is called a round ahead.
#   SYZYGY         (always) when the attacker, its move and its target share a
#                  type, that type is super effective against itself.
#   TOTALITY       every Pokemon's SECOND type is swallowed: it attacks,
#                  defends, gets STAB and stands or flies as its first type
#                  alone. Slicing moves cannot be blocked by Protect-like moves.
#   DIAMOND RING   the flare burns every stat change on the field away, and for
#                  that one round every damaging move is a critical hit.
#
# For the HUD and lighting: FieldEffects.eclipse_clock(battle) and
# FieldEffects::Eclipse.on_phase { |battle, phase, position| ... } (both below).
#
# Family: Magical.
#===============================================================================
module FieldEffects
  module Eclipse
    ID    = :ECLIPSE_FINALIS
    CYCLE = [:penumbra, :penumbra, :totality, :totality, :ring].freeze
    NAMES = { :penumbra => "Penumbra", :totality => "Totality", :ring => "Diamond Ring" }.freeze
    # Guards a slicing move walks through during Totality (those that exist).
    GUARDS      = [:Protect, :KingsShield, :SpikyShield, :BanefulBunker, :Obstruct,
                   :SilkTrap, :BurningBulwark].freeze
    SIDE_GUARDS = [:WideGuard, :QuickGuard, :MatBlock].freeze
    # The slicing moves, by name. The "Slicing" flag decides, but the two base
    # projects we support flag different moves (the older Gen 9 Pack leaves the
    # flag off every move from before Gen 9), so the list makes the rule the same
    # on both.
    BLADES = [:XSCISSOR, :FURYCUTTER, :NIGHTSLASH, :SACREDSWORD, :SECRETSWORD, :AIRSLASH,
              :AERIALACE, :AIRCUTTER, :SOLARBLADE, :LEAFBLADE, :RAZORLEAF, :SLASH, :CUT,
              :CROSSPOISON, :PSYCHOCUT, :BEHEMOTHBLADE, :RAZORSHELL, :DIRECLAW, :STONEAXE,
              :CEASELESSEDGE, :AQUACUTTER, :BITTERBLADE, :KOWTOWCLEAVE, :POPULATIONBOMB,
              :PSYBLADE, :MIGHTYCLEAVE, :TACHYONCUTTER].freeze

    def self.on?(battle)
      return FieldEffects.current(battle) == ID
    end

    # For the presentation layer (HUD, lighting, sound): blocks called as
    # (battle, phase, position) when the field starts and after every round,
    # once the clock has moved. Register with
    #   FieldEffects::Eclipse.on_phase { |battle, phase, position| ... }
    # A block that raises is logged and skipped; it cannot break the battle.
    @listeners = []
    def self.on_phase(&block)
      @listeners << block if block
    end

    def self.tell_listeners(battle)
      @listeners.each { |l| FieldEffects.safe_call(l, battle, phase(battle), position(battle)) }
    end

    # The clock of this battle (made on first use; cleared with the field).
    def self.clock(battle)
      st = FieldEffects.state(battle)
      st[:eclipse] ||= { :round => 0, :warded => {}, :syzygy_shown => 0 }
      return st[:eclipse]
    end

    def self.position(battle)
      return clock(battle)[:round] % CYCLE.length
    end

    # Phase of the round being played: :penumbra, :totality or :ring (nil off the field).
    def self.phase(battle)
      return nil if !on?(battle)
      return CYCLE[position(battle)]
    end

    def self.totality?(battle)
      return false if !battle || !battle.respond_to?(:field_effect) || battle.field_effect != ID
      return CYCLE[position(battle)] == :totality
    end

    def self.ring?(battle)
      return phase(battle) == :ring
    end

    # Rounds, counting this one, until the Diamond Ring flares (1 = at the end
    # of this round; 5 = it is flaring now and the next is a full cycle away).
    def self.rounds_to_flare(battle)
      return CYCLE.length - 1 - position(battle) if position(battle) < CYCLE.length - 1
      return CYCLE.length
    end

    # The type Totality hides on a battler (its second), or nil.
    def self.eclipsed_type(battler)
      return nil if !battler || !totality?(battler.battle)
      own = battler.types.uniq
      return (own.length >= 2) ? own[1] : nil
    end

    #---------------------------------------------------------------------------
    # Magical Seed: a corona that keeps the holder's stat changes through the flare
    #---------------------------------------------------------------------------
    def self.ward(battle, battler)
      clock(battle)[:warded][battler.index] = true
    end

    def self.warded?(battle, battler)
      return clock(battle)[:warded][battler.index] == true
    end

    #---------------------------------------------------------------------------
    # The clock moves at the end of every round.
    #---------------------------------------------------------------------------
    def self.advance(battle)
      c = clock(battle)
      c[:round] += 1
      case position(battle)
      when 1
        battle.pbDisplay(FieldEffects.format("The shadow bites deeper into the sun. Totality falls next round!"))
      when 2
        battle.pbDisplay(FieldEffects.format("Totality! The sun is gone, and every Pokémon's second type is swallowed by the dark!"))
      when 3
        battle.pbDisplay(FieldEffects.format("A bead of light swells on the rim. The Diamond Ring flares next round!"))
      when 4
        battle.pbDisplay(FieldEffects.format("The Diamond Ring flares!"))
        flare(battle)
        battle.pbDisplay(FieldEffects.format("In the glare, every blow this round will be a critical hit!"))
      else
        battle.pbDisplay(FieldEffects.format("The light fades, and the shadow starts across the sun once more."))
      end
      tell_listeners(battle)
    end

    # Burns every stat change on the field away (a warded Pokemon keeps its own).
    def self.flare(battle)
      burned = false
      battle.allBattlers.each do |b|
        next if b.fainted?
        altered = false
        GameData::Stat.each_battle { |s| altered = true if b.stages[s.id] != 0 }
        next if !altered
        if warded?(battle, b)
          battle.pbDisplay(FieldEffects.format("{1}'s corona carried its stat changes through the flare!", b.pbThis))
          next
        end
        b.pbResetStatStages
        burned = true
      end
      battle.pbDisplay(FieldEffects.format("Every stat change on the field burned away!")) if burned
      return burned
    end

    # True if the target stood behind a guard that the move just walked through.
    def self.guard_pierced?(target)
      return false if !target || target.damageState.unaffected || target.damageState.missed
      return false if target.damageState.protected
      return true if GUARDS.any? { |g| PBEffects.const_defined?(g) && target.effects[PBEffects.const_get(g)] }
      return SIDE_GUARDS.any? { |g| PBEffects.const_defined?(g) && target.pbOwnSide.effects[PBEffects.const_get(g)] }
    end

    def self.cutting?(move)
      return false if !move || !move.damagingMove?
      return true if BLADES.include?(move.id)
      return move.respond_to?(:slicingMove?) && move.slicingMove?
    end
  end

  #-----------------------------------------------------------------------------
  # For the HUD (and for tests): where the eclipse stands in this battle.
  #   { :phase => :penumbra | :totality | :ring, :name => "Penumbra",
  #     :position => 0..4 (round of the cycle), :rounds_left => rounds of this
  #     phase still to play, this one included, :next => the phase after it,
  #     :to_flare => rounds until the Diamond Ring flares (see rounds_to_flare),
  #     :warded => [battler indexes whose stat changes survive the flare] }
  #   nil when the battle is not on Eclipse Finalis.
  #-----------------------------------------------------------------------------
  def self.eclipse_clock(battle)
    return nil if !Eclipse.on?(battle)
    pos   = Eclipse.position(battle)
    phase = Eclipse::CYCLE[pos]
    left  = 1
    left += 1 while pos + left < Eclipse::CYCLE.length && Eclipse::CYCLE[pos + left] == phase
    nxt   = Eclipse::CYCLE[(pos + left) % Eclipse::CYCLE.length]
    return { :phase => phase, :name => Eclipse::NAMES[phase], :position => pos,
             :rounds_left => left, :next => nxt, :to_flare => Eclipse.rounds_to_flare(battle),
             :warded => Eclipse.clock(battle)[:warded].keys.sort }
  end
end

FieldEffects.register(:ECLIPSE_FINALIS, {
  :name          => "Eclipse Finalis",
  :backdrop      => "field_eclipse_finalis",
  :family        => :magical,
  :intro_message => "The eclipse seals the sanctum — Eclipse Finalis closes around the battlefield!",
  :description   => "A fractured obsidian crucible under an eclipse that never ends, only turns. The battle runs on its clock: two rounds of Penumbra, two of Totality, one of the Diamond Ring, then round again. In Totality every Pokémon is cut down to its first type and no guard stops a blade; when the Diamond Ring flares, every stat change burns away and every blow is a critical hit. And all the while, Syzygy: when attacker, move and target share a type, that type is super effective against itself.",
  :notes         => [
    "The Clock: a five-round cycle — Penumbra (rounds 1-2), Totality (rounds 3-4), Diamond Ring (round 5), then Penumbra again. Every change is announced the round before it happens.",
    "Syzygy (always): when the attacker, its move and its target all share a type, that type is super effective against itself — Steel into Steel, Dark into Dark, Water into Water. Mirror duels are deadly.",
    "Totality: every Pokémon's second type is eclipsed. It attacks, defends and gets STAB as its first type alone, and a Dragon/Flying Pokémon stands on the ground as a pure Dragon. Single-type Pokémon are untouched.",
    "Totality: slicing moves (Night Slash, Psycho Cut, Leaf Blade, Sacred Sword, X-Scissor, Air Slash, Aerial Ace, Slash, Cross Poison, Razor Shell, Solar Blade, Behemoth Blade, Kowtow Cleave, Bitter Blade, Aqua Cutter and the rest of the Sharpness list) strike out of the dark and cannot be blocked by Protect, Detect, King's Shield, Spiky Shield, Baneful Bunker, Obstruct, Wide Guard, Quick Guard or Mat Block.",
    "Diamond Ring: the moment it flares, every stat change on the field — raised or lowered, on both sides — burns away.",
    "Diamond Ring: for that one round every damaging move is a critical hit (Battle Armor, Shell Armor and Lucky Chant still stop them).",
    "Magical Seed: +1 Defense and +1 Sp. Def, and a corona — the holder's stat changes survive the flare for as long as it stays in battle."
  ],
  :nature_power  => :SACREDSWORD,
  :camouflage    => :STEEL,
  :secret_power  => 8,
  :crit_mods     => [
    { :category => :damaging, :always => true,
      :condition => proc { |battle, _user, _target, _move, _type| FieldEffects::Eclipse.ring?(battle) } }
  ],
  :hooks         => {
    :on_start => proc { |battle, _old_id|
      FieldEffects::Eclipse.clock(battle)
      battle.pbDisplay(FieldEffects.format("Penumbra. The shadow has only begun to cross the sun."))
      FieldEffects::Eclipse.tell_listeners(battle)
    },
    # A Pokemon that leaves the field leaves its corona behind (the seed of the
    # one coming in fires after this hook).
    :on_entry => proc { |battle, battler|
      FieldEffects::Eclipse.clock(battle)[:warded].delete(battler.index)
    },
    :end_of_round => proc { |battle|
      FieldEffects::Eclipse.advance(battle)
    },
    # Syzygy: attacker, move and target in one line.
    :effectiveness => proc { |_battle, _move, move_type, def_type, user, _target, eff|
      next nil if !user || !move_type || move_type != def_type || eff >= 2.0
      next nil if !user.pbHasType?(move_type)
      next 2.0
    },
    :after_move => proc { |battle, user, targets, move, _num_hits; hit, c|
      next if !user || !move || !move.damagingMove? || user.lastMoveFailed
      hit = Array(targets).select { |t| t && t.index != user.index && !t.damageState.unaffected && !t.damageState.missed }
      # Syzygy is called out the first few times, so the player learns the rule
      # without reading it on every hit.
      c = FieldEffects::Eclipse.clock(battle)
      if c[:syzygy_shown] < 3 && move.calcType && user.pbHasType?(move.calcType) &&
         hit.any? { |t| t.pbHasType?(move.calcType) && !t.damageState.protected }
        c[:syzygy_shown] += 1
        battle.pbDisplay(FieldEffects.format("Syzygy! {1}, its move and its target stood in one line!", user.pbThis))
      end
      if FieldEffects::Eclipse.totality?(battle) && FieldEffects::Eclipse.cutting?(move) &&
         hit.any? { |t| FieldEffects::Eclipse.guard_pierced?(t) }
        battle.pbDisplay(FieldEffects.format("{1}'s blade came out of the dark, past every guard!", user.pbThis))
      end
    },
    # The clock is something to plan around.
    :ai_score => proc { |score, move, user, ai, battle; fc, flare, b|
      next score if !ai.trainer.medium_skill?
      fc    = move.move.function_code.to_s
      flare = FieldEffects::Eclipse.rounds_to_flare(battle)
      b     = user.battler
      # Stat changes made now burn at the flare: worthless one round before it,
      # poor value two rounds before it. A corona keeps them.
      if move.statusMove? && fc =~ /\A(RaiseUser|LowerTarget|RaiseTarget|LowerUser)/ &&
         !FieldEffects::Eclipse.warded?(battle, b)
        score -= 40 if flare == 1
        score -= 15 if flare == 2
        score += 8  if flare == 5       # the flare has just passed: boosts last longest now
      end
      # No guard holds against a blade in the dark.
      if FieldEffects::Eclipse.totality?(battle) && fc.start_with?("ProtectUser") &&
         battle.allOtherSideBattlers(b.index).any? { |o| o.moves.any? { |m| FieldEffects::Eclipse.cutting?(m) } }
        score -= 30
      end
      next score
    }
  },
  :seed => { :item => :MAGICALSEED, :stats => { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 },
             :proc => proc { |battle, battler|
               FieldEffects::Eclipse.ward(battle, battler)
               next true
             },
             :message => "{1}'s {2} wrapped it in a corona of light!" }
})

#===============================================================================
# Engine side of the two Totality rules.
#===============================================================================
if defined?(Battle::Battler)
  class Battle::Battler
    # Totality: the second type is swallowed. Everything that asks a battler for
    # its types (damage, STAB, effectiveness, "is it airborne", the AI) comes here.
    alias prismfall_eclipse_pbTypes pbTypes unless method_defined?(:prismfall_eclipse_pbTypes)
    def pbTypes(withExtraType = false)
      ret = prismfall_eclipse_pbTypes(withExtraType)
      hidden = FieldEffects::Eclipse.eclipsed_type(self)
      return ret if !hidden
      return ret if withExtraType && @effects[PBEffects::ExtraType] == hidden   # added on top, not its own
      return ret.reject { |t| t == hidden }
    end
  end
end

if defined?(Battle::Move)
  class Battle::Move
    # Totality: a blade in the dark is not stopped by any guard.
    alias prismfall_eclipse_canProtectAgainst? canProtectAgainst? unless method_defined?(:prismfall_eclipse_canProtectAgainst?)
    def canProtectAgainst?
      return false if FieldEffects::Eclipse.totality?(@battle) && FieldEffects::Eclipse.cutting?(self)
      return prismfall_eclipse_canProtectAgainst?
    end
  end
end
