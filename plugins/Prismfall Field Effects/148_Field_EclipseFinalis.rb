#===============================================================================
# ECLIPSE_FINALIS - the obsidian-and-prism crucible Kestrel's Resonance Gauntlet
# opens under a burning eclipse (Act 5, Hidden Crypts / Ruin Eighteen Gates).
#
# Third version, 2026-12-10. Reuben: "think Deux Finalis type field effect for
# this fight, not the exact but along those lines". Rejuvenation's Deux Finalis
# is built around a status of its own (Petrify): moves that inflict it, types
# and abilities that shrug it off, moves and abilities that feed on it, and a
# long tail of single-move and single-ability rules. This field is built the
# same way around a status of its own, on the clock the second version gave it.
# Later the same day, also Reuben: the status makes a Pokemon FADE (a random
# stat drops every round it is under the shadow), and more moves are bent
# around the idea of an eclipse.
#
#   ECLIPSED       the field's own status. An Eclipsed Pokemon loses its second
#                  type, heals half as much, cannot guard against slicing moves,
#                  takes x1.3 from Dark moves, Ghost moves and slicing moves,
#                  and FADES: one random stat falls a stage at the end of every
#                  round. Shadow and moon moves inflict it; so do a few
#                  abilities, and touching King's Shield. Dark- and Ghost-types
#                  and a few sharp-eyed abilities are immune. It lasts until
#                  the Pokemon leaves the field, lights itself with a light
#                  move, or the flare.
#   THE CLOCK      five rounds, over and over: Penumbra (2), Totality (2),
#                  Diamond Ring (1), each called a round ahead.
#   TOTALITY       every Pokemon that can be is Eclipsed; light moves do x1.5;
#                  moves that live on sunlight starve.
#   DIAMOND RING   the flare drives every Eclipse off and burns every stat
#                  change away; for that round every damaging move is a crit,
#                  and moves that live on sunlight drink it.
#   SYZYGY         (always) attacker, move and target of one type: that type is
#                  super effective against itself.
#   single moves   Black Hole Eclipse brings Totality at once; Sucker Punch
#                  never fails against an Eclipsed target; Hex doubles against
#                  one; Phantom Force and Shadow Force strike at once in
#                  Totality; Night Shade bites deeper in it; Flash lights the
#                  user's whole side. The sun cannot be called.
#
# For the HUD and lighting: FieldEffects.eclipse_clock(battle),
# FieldEffects::Eclipse.on_phase { |battle, phase, position| ... } and
# FieldEffects::Eclipse.eclipsed?(battler) (all below).
#
# Family: Magical.
#===============================================================================
module FieldEffects
  module Eclipse
    ID    = :ECLIPSE_FINALIS
    CYCLE = [:penumbra, :penumbra, :totality, :totality, :ring].freeze
    NAMES = { :penumbra => "Penumbra", :totality => "Totality", :ring => "Diamond Ring" }.freeze
    # Guards a slicing move walks through when the Pokemon behind them is Eclipsed.
    GUARDS      = [:Protect, :KingsShield, :SpikyShield, :BanefulBunker, :Obstruct,
                   :SilkTrap, :BurningBulwark].freeze
    SIDE_GUARDS = [:WideGuard, :QuickGuard, :MatBlock].freeze
    # The slicing moves, by name. The "Slicing" flag decides, but the list keeps
    # the rule whole on a base project whose move data lacks the flag.
    BLADES = [:XSCISSOR, :FURYCUTTER, :NIGHTSLASH, :SACREDSWORD, :SECRETSWORD, :AIRSLASH,
              :AERIALACE, :AIRCUTTER, :SOLARBLADE, :LEAFBLADE, :RAZORLEAF, :SLASH, :CUT,
              :CROSSPOISON, :PSYCHOCUT, :BEHEMOTHBLADE, :RAZORSHELL, :DIRECLAW, :STONEAXE,
              :CEASELESSEDGE, :AQUACUTTER, :BITTERBLADE, :KOWTOWCLEAVE, :POPULATIONBOMB,
              :PSYBLADE, :MIGHTYCLEAVE, :TACHYONCUTTER].freeze
    # Shadow moves, and the moves of the moon that casts it: a Pokemon they
    # damage is Eclipsed.
    SHADOW_MOVES = [:NIGHTSLASH, :NIGHTDAZE, :NIGHTSHADE, :SHADOWBALL, :SHADOWCLAW, :SHADOWSNEAK,
                    :SHADOWPUNCH, :SHADOWFORCE, :SHADOWBONE, :PHANTOMFORCE, :SPECTRALTHIEF,
                    :MOONGEISTBEAM, :OMINOUSWIND, :MOONBLAST, :BLOODMOON].freeze
    # Light moves make their own light: the user burns its own Eclipse off, and
    # they do x1.5 in Totality.
    LIGHT_MOVES = [:FLASH, :TAILGLOW, :DAZZLINGGLEAM, :FLASHCANNON, :LUSTERPURGE, :MIRRORSHOT,
                   :SIGNALBEAM, :AURORABEAM, :POWERGEM, :PHOTONGEYSER, :PRISMATICLASER,
                   :LIGHTOFRUIN, :LUMINACRASH].freeze
    # Sun-fed moves borrow theirs. In Totality there is none to borrow (they
    # behave as under a sunless sky: Solar Beam and Solar Blade at half power,
    # the healing moves at a quarter); in the Diamond Ring's round they drink the
    # flare (as in harsh sunlight: no charging turn, two thirds healed, Growth
    # doubled, Weather Ball a doubled Fire move).
    SUN_FED       = [:SOLARBEAM, :SOLARBLADE, :MORNINGSUN, :SYNTHESIS, :MOONLIGHT, :GROWTH].freeze
    SUN_FED_BEAMS = [:SOLARBEAM, :SOLARBLADE].freeze
    FLARE_FED     = (SUN_FED + [:WEATHERBALL]).freeze
    # Moves that strike out of hiding: no charging turn in Totality.
    UNSEEN_MOVES  = [:PHANTOMFORCE, :SHADOWFORCE].freeze
    # Abilities that see in the dark (immune; Tinted Lens is how one watches an
    # eclipse, and Illuminate lights its bearer's allies as well), and abilities
    # that cast it (the other side is Eclipsed when their bearer enters).
    SIGHTED = [:ILLUMINATE, :KEENEYE, :MINDSEYE, :COMPOUNDEYES, :TINTEDLENS].freeze
    CASTERS = [:DARKAURA, :SHADOWTAG, :BADDREAMS].freeze
    NIGHT_TYPES = [:DARK, :GHOST].freeze
    FEED_MULT   = 1.3     # Dark, Ghost and slicing moves into an Eclipsed target
    LIGHT_MULT  = 1.5     # light moves during Totality
    FLARE_MULT  = 1.5     # Solar Beam and Solar Blade in the Diamond Ring's round
    NIGHT_MULT  = 1.5     # Night Shade in Totality
    # The stats an Eclipsed Pokemon can lose to the fade.
    FADE_STATS  = [:ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPECIAL_DEFENSE, :SPEED].freeze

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
      st[:eclipse] ||= { :round => 0, :warded => {}, :marked => {}, :said => Hash.new(0) }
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

    #---------------------------------------------------------------------------
    # The Eclipsed status
    #---------------------------------------------------------------------------
    # Dark- and Ghost-types live in the dark, and a few abilities see through it.
    # Reads the battler's own type list, never pbTypes: pbTypes asks this.
    def self.immune?(battler)
      return true if battler.types.any? { |t| NIGHT_TYPES.include?(t) }
      return true if battler.hasActiveAbility?(SIGHTED)
      return battler.allAllies.any? { |a| a.hasActiveAbility?(:ILLUMINATE) }
    end

    # True while the battler is Eclipsed: marked by a shadow, or standing in
    # Totality, and not immune.
    def self.eclipsed?(battler)
      return false if !battler
      battle = battler.battle
      return false if !battle || !battle.respond_to?(:field_effect) || battle.field_effect != ID
      c = clock(battle)
      return false if !c[:marked][battler.index] && CYCLE[c[:round] % CYCLE.length] != :totality
      return false if battler.fainted?
      return !immune?(battler)
    end

    # The type the Eclipse hides on a battler (its second), or nil.
    def self.eclipsed_type(battler)
      return nil if !eclipsed?(battler)
      own = battler.types.uniq
      return (own.length >= 2) ? own[1] : nil
    end

    # Puts a battler under the shadow. Returns true if it took.
    # Safeguard keeps a status off its side, and this is one (Totality is the sky
    # itself, not a move, and takes them anyway).
    def self.eclipse!(battle, battler, show = true)
      return false if !battler || battler.fainted? || !on?(battle)
      c = clock(battle)
      return false if c[:marked][battler.index] || immune?(battler)
      if battler.pbOwnSide.effects[PBEffects::Safeguard] > 0
        say(battle, :safeguard, "{1}'s side is veiled by Safeguard: the shadow found nothing to hold!", battler.pbThis) if show
        return false
      end
      c[:marked][battler.index] = true
      battle.pbDisplay(FieldEffects.format("{1} was eclipsed!", battler.pbThis)) if show
      return true
    end

    # Lifts the shadow from a battler. Returns true if there was one.
    def self.clear!(battle, battler, message = nil)
      c = clock(battle)
      return false if !battler || !c[:marked].delete(battler.index)
      battle.pbDisplay(FieldEffects.format(message, battler.pbThis)) if message
      return true
    end

    # A line shown only the first few times in a battle, so the player learns the
    # rule without reading it on every hit.
    def self.say(battle, key, text, *args)
      c = clock(battle)
      return if c[:said][key] >= 2
      c[:said][key] += 1
      battle.pbDisplay(FieldEffects.format(text, *args))
    end

    #---------------------------------------------------------------------------
    # The corona: stat changes that the flare does not burn (Magical Seed, and
    # whatever a boss's own rules wrap in one).
    #---------------------------------------------------------------------------
    def self.ward(battle, battler)
      clock(battle)[:warded][battler.index] = true
    end

    def self.warded?(battle, battler)
      return clock(battle)[:warded][battler.index] == true
    end

    #---------------------------------------------------------------------------
    # The fade: at the end of every round each Eclipsed Pokemon loses one stage
    # of one random stat. A corona holds it off; whatever stops a stat drop
    # (Clear Body, Mist, a Substitute...) stops it, Contrary turns it around, and
    # the flare gives everything back. Not run in the round the flare ends.
    #---------------------------------------------------------------------------
    def self.fade(battle)
      told = false
      battle.allBattlers.each do |b|
        next if b.fainted? || !eclipsed?(b) || warded?(battle, b)
        stats = FADE_STATS.select { |s| b.pbCanLowerStatStage?(s, nil, nil, false) }
        next if stats.empty?
        if !told
          say(battle, :fade, "The shadow gnaws at everything it covers!")
          told = true
        end
        b.pbLowerStatStage(stats[battle.pbRandom(stats.length)], 1, nil)
      end
    end

    # Totality at once, whatever the clock said (Black Hole Eclipse). From the
    # second round of Totality it turns it back to the first.
    def self.totality_now(battle)
      c = clock(battle)
      c[:round] += (2 - position(battle)) % CYCLE.length
      tell_listeners(battle)
    end

    #---------------------------------------------------------------------------
    # The clock moves at the end of every round.
    #---------------------------------------------------------------------------
    def self.advance(battle)
      c = clock(battle)
      fade(battle) if CYCLE[(c[:round] + 1) % CYCLE.length] != :ring
      c[:round] += 1
      case position(battle)
      when 1
        battle.pbDisplay(FieldEffects.format("The shadow bites deeper into the sun. Totality falls next round!"))
      when 2
        battle.pbDisplay(FieldEffects.format("Totality! The sun is gone, and every Pokémon not born to the dark is eclipsed!"))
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

    # The flare drives every Eclipse off and burns every stat change on the
    # field away (a Pokemon in a corona keeps its own).
    def self.flare(battle)
      c = clock(battle)
      if !c[:marked].empty?
        c[:marked].clear
        battle.pbDisplay(FieldEffects.format("The light drove every shadow off the field!"))
      end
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

    #---------------------------------------------------------------------------
    # Blades and guards
    #---------------------------------------------------------------------------
    # The target of the success check in progress (set around
    # pbSuccessCheckAgainstTarget, which is where a move asks about guards).
    class << self
      attr_accessor :guard_target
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

    # Dark moves, Ghost moves and slicing moves feed on an Eclipsed target.
    def self.feeds?(move, type)
      return false if !move || !move.damagingMove?
      return NIGHT_TYPES.include?(type) || cutting?(move)
    end
  end

  #-----------------------------------------------------------------------------
  # For the HUD (and for tests): where the eclipse stands in this battle.
  #   { :phase => :penumbra | :totality | :ring, :name => "Penumbra",
  #     :position => 0..4 (round of the cycle), :rounds_left => rounds of this
  #     phase still to play, this one included, :next => the phase after it,
  #     :to_flare => rounds until the Diamond Ring flares (see rounds_to_flare),
  #     :eclipsed => [battler indexes that are Eclipsed right now],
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
             :eclipsed => battle.allBattlers.select { |b| Eclipse.eclipsed?(b) }.map(&:index).sort,
             :warded => Eclipse.clock(battle)[:warded].keys.sort }
  end
end

FieldEffects.register(:ECLIPSE_FINALIS, {
  :name          => "Eclipse Finalis",
  :backdrop      => "field_eclipse_finalis",
  :family        => :magical,
  :intro_message => "The eclipse seals the sanctum — Eclipse Finalis closes around the battlefield!",
  :description   => "A fractured obsidian crucible under an eclipse that never ends, only turns. Its shadow is a status of its own: an Eclipsed Pokémon loses its second type, heals half as much, cannot guard against a blade, is prey to everything dark, and fades a little more every round. Shadow moves cast it, creatures of the dark ignore it, light burns it off. And the eclipse keeps time — Penumbra, Totality, Diamond Ring — so the whole field goes dark, and then the flare wipes it clean.",
  :notes         => [
    "ECLIPSED is this field's own status. An Eclipsed Pokémon loses its second type (it attacks, defends and gets STAB as its first type alone, and a Dragon/Flying Pokémon stands on the ground as a pure Dragon), recovers only half the HP from any healing, and cannot block slicing moves with Protect, Detect, King's Shield, Spiky Shield, Baneful Bunker, Obstruct, Wide Guard, Quick Guard or Mat Block.",
    "The fade: at the end of every round, each Eclipsed Pokémon loses one stage of one random stat (Attack, Defense, Sp. Atk, Sp. Def or Speed). Clear Body, White Smoke, Mist and a Substitute stop it; Contrary turns it around; Defiant and Competitive answer it.",
    "Dark-type moves, Ghost-type moves and slicing moves deal x1.3 to an Eclipsed Pokémon. Hex deals double to one instead, as to any Pokémon with a status. Sucker Punch never fails against one.",
    "Shadow moves and moon moves Eclipse what they damage: Night Slash, Night Daze, Night Shade, Shadow Ball, Shadow Claw, Shadow Sneak, Shadow Punch, Shadow Force, Shadow Bone, Phantom Force, Spectral Thief, Ominous Wind, Moonblast, Moongeist Beam, Blood Moon. A Substitute takes the shadow for the Pokémon behind it.",
    "Dark- and Ghost-type Pokémon cannot be Eclipsed. Neither can Pokémon with Keen Eye, Mind's Eye, Compound Eyes or Tinted Lens. Illuminate keeps the shadow off its bearer and off its allies.",
    "Dark Aura, Shadow Tag and Bad Dreams Eclipse the opposing Pokémon when their bearer enters. A Pokémon that makes contact with King's Shield is Eclipsed. Safeguard keeps all of these, and shadow moves, from Eclipsing its side; it does not hold off Totality.",
    "The Eclipse lasts until the Pokémon leaves the field, the Diamond Ring flares, or it uses a light move: Flash, Tail Glow, Dazzling Gleam, Flash Cannon, Luster Purge, Mirror Shot, Signal Beam, Aurora Beam, Power Gem, Photon Geyser, Prismatic Laser, Light of Ruin, Lumina Crash. Flash lights the user's allies as well.",
    "The Clock: a five-round cycle — Penumbra (rounds 1-2), Totality (rounds 3-4), Diamond Ring (round 5), then Penumbra again. Every change is announced the round before it happens.",
    "Totality: every Pokémon that can be Eclipsed is, for both rounds. Light moves deal x1.5. Phantom Force and Shadow Force strike at once, with no turn spent vanishing. Night Shade deals x1.5.",
    "Diamond Ring: the moment it flares, every Eclipse is driven off and every stat change on the field — raised or lowered, on both sides — burns away. For that one round every damaging move is a critical hit (Battle Armor, Shell Armor and Lucky Chant still hold).",
    "Moves that live on sunlight follow the clock. In Totality they starve: Solar Beam and Solar Blade deal half damage, and Morning Sun, Synthesis and Moonlight restore only a quarter of the user's HP. In the Diamond Ring's round they drink the flare: Solar Beam and Solar Blade fire at once and deal x1.5, the three healing moves restore two thirds, Growth raises its stats by two stages and Weather Ball is a doubled Fire-type move.",
    "Black Hole Eclipse swallows the sun: Totality falls at once, whatever the clock said. The rest of that round and the next are Totality; then the Diamond Ring flares.",
    "Syzygy (always): when the attacker, its move and its target all share a type, that type is super effective against itself — Steel into Steel, Dark into Dark, Water into Water. Mirror duels are deadly.",
    "No sunlight: harsh sunlight ends when the field appears and cannot be called while it stands, so Chlorophyll, Solar Power, Flower Gift, Leaf Guard and Harvest find no sun to wake them.",
    "Magical Seed: +1 Defense and +1 Sp. Def, and a corona — the holder does not fade, and its stat changes survive the flare, for as long as it stays in battle."
  ],
  :nature_power  => :SACREDSWORD,
  :camouflage    => :STEEL,
  :secret_power  => 8,
  :weather       => { :block => [:Sun, :HarshSun], :block_message => "The eclipse swallowed the sunlight!" },
  # Sun-fed moves see the sky the clock shows them (only while no real weather
  # is up): harsh light in the Diamond Ring's round, a sunless sky in Totality.
  :weather_as    => [
    { :moves => FieldEffects::Eclipse::FLARE_FED, :as => :Sun,
      :condition => proc { |battle, _user, _target, _move, _type| FieldEffects::Eclipse.ring?(battle) } },
    { :moves => FieldEffects::Eclipse::SUN_FED, :as => :ShadowSky,
      :condition => proc { |battle, _user, _target, _move, _type| FieldEffects::Eclipse.totality?(battle) } }
  ],
  :damage_mods   => [
    { :category => :damaging, :not_moves => [:HEX], :mult => FieldEffects::Eclipse::FEED_MULT,
      :condition => proc { |_battle, user, target, move, type|
        target && user && target.index != user.index &&
          FieldEffects::Eclipse.feeds?(move, type) && FieldEffects::Eclipse.eclipsed?(target)
      },
      :message => "{1}'s {2} fed on the shadow!" },
    # Hex: the Eclipse is a status (not doubled twice on a target that has another).
    { :moves => [:HEX], :mult => 2.0,
      :condition => proc { |_battle, user, target, _move, _type|
        target && user && target.index != user.index && FieldEffects::Eclipse.eclipsed?(target) &&
          !target.pbHasAnyStatus? && target.effects[PBEffects::Substitute] == 0
      },
      :message => "{1}'s {2} found a target already lost in the dark!" },
    { :moves => FieldEffects::Eclipse::LIGHT_MOVES, :category => :damaging, :mult => FieldEffects::Eclipse::LIGHT_MULT,
      :condition => proc { |battle, _user, _target, _move, _type| FieldEffects::Eclipse.totality?(battle) },
      :message => "{1}'s {2} blazed in the dark!" },
    { :moves => FieldEffects::Eclipse::SUN_FED_BEAMS, :mult => FieldEffects::Eclipse::FLARE_MULT,
      :condition => proc { |battle, _user, _target, _move, _type| FieldEffects::Eclipse.ring?(battle) },
      :message => "{1}'s {2} drank the flare!" }
  ],
  :fixed_damage_mods => [
    { :moves => [:NIGHTSHADE], :mult => FieldEffects::Eclipse::NIGHT_MULT,
      :condition => proc { |battle, _user, _target, _move, _type| FieldEffects::Eclipse.totality?(battle) },
      :message => "{1}'s {2} deepened in the dark!" }
  ],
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
    # A Pokemon that leaves the field leaves its shadow and its corona behind
    # (the seed of the one coming in fires after this hook). One that enters
    # with a shadow-casting ability Eclipses the other side.
    :on_entry => proc { |battle, battler; c|
      c = FieldEffects::Eclipse.clock(battle)
      c[:warded].delete(battler.index)
      c[:marked].delete(battler.index)
      if battler.hasActiveAbility?(FieldEffects::Eclipse::CASTERS)
        foes = battle.allOtherSideBattlers(battler.index).reject { |b| b.fainted? || c[:marked][b.index] || FieldEffects::Eclipse.immune?(b) }
        if !foes.empty?
          battle.pbShowAbilitySplash(battler)
          foes.each { |b| FieldEffects::Eclipse.eclipse!(battle, b) }
          battle.pbHideAbilitySplash(battler)
        end
      end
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
    :after_move => proc { |battle, user, targets, move, _num_hits; hit, ecl|
      next if !user || !move
      ecl = FieldEffects::Eclipse
      # A light move burns the user's own shadow off; Flash lights its allies too.
      # The light is made whether or not the move then lands.
      if ecl::LIGHT_MOVES.include?(move.id)
        ecl.clear!(battle, user, "{1} burned the shadow off itself!")
        user.allAllies.each { |a| ecl.clear!(battle, a, "The flash burned the shadow off {1}!") } if move.id == :FLASH
      end
      next if user.lastMoveFailed || user.effects[PBEffects::TwoTurnAttack]   # failed, or only charging
      # Black Hole Eclipse swallows the sun.
      if move.id == :BLACKHOLEECLIPSE
        battle.pbDisplay(FieldEffects.format("The black hole swallowed the sun! Totality falls at once!"))
        ecl.totality_now(battle)
      end
      next if !move.damagingMove?
      all = Array(targets).select { |t| t && t.index != user.index }
      hit = all.select { |t|
        !t.damageState.unaffected && !t.damageState.missed && !t.damageState.protected &&
          (t.damageState.totalHPLost > 0 || t.damageState.hpLost > 0 || t.damageState.substitute)
      }
      # Syzygy and the pierced guard are called out the first times only.
      if move.calcType && user.pbHasType?(move.calcType) && hit.any? { |t| t.pbHasType?(move.calcType) }
        ecl.say(battle, :syzygy, "Syzygy! {1}, its move and its target stood in one line!", user.pbThis)
      end
      if ecl.cutting?(move) && hit.any? { |t| ecl.eclipsed?(t) && ecl.guard_pierced?(t) }
        battle.pbDisplay(FieldEffects.format("{1}'s blade came out of the dark, past every guard!", user.pbThis))
      end
      # Shadow and moon moves Eclipse what they damage (a Substitute takes it).
      if ecl::SHADOW_MOVES.include?(move.id)
        hit.each { |t| ecl.eclipse!(battle, t) if !t.fainted? && !t.damageState.substitute }
      end
      # The shadow of the King's Shield falls on whoever touches it.
      if !user.fainted? && move.pbContactMove?(user) &&
         all.any? { |t| t.damageState.protected && t.effects[PBEffects::KingsShield] }
        ecl.eclipse!(battle, user)
      end
    },
    # The clock and the shadow are things to plan around.
    :ai_score => proc { |score, move, user, ai, battle; fc, flare, b, ecl, foe|
      next score if !ai.trainer.medium_skill?
      ecl   = FieldEffects::Eclipse
      fc    = move.move.function_code.to_s
      flare = ecl.rounds_to_flare(battle)
      b     = user.battler
      # Stat changes made now burn at the flare: worthless one round before it,
      # poor value two rounds before it. A corona keeps them.
      if move.statusMove? && fc =~ /\A(RaiseUser|LowerTarget|RaiseTarget|LowerUser)/ && !ecl.warded?(battle, b)
        score -= 40 if flare == 1
        score -= 15 if flare == 2
        score += 8  if flare == 5       # the flare has just passed: boosts last longest now
      end
      # No guard holds against a blade once the guard's owner is Eclipsed.
      if ecl.eclipsed?(b) && fc.start_with?("ProtectUser") &&
         battle.allOtherSideBattlers(b.index).any? { |o| o.moves.any? { |m| ecl.cutting?(m) } }
        score -= 30
      end
      # Healing is worth half in the shadow.
      score -= 20 if ecl.eclipsed?(b) && fc.start_with?("HealUser")
      # A shadow move is worth more against a target it would Eclipse; a light
      # move more when it would burn the user's own shadow off.
      foe = (ai.respond_to?(:target) && ai.target) ? ai.target.battler : nil
      if ecl::SHADOW_MOVES.include?(move.id) && foe && foe.opposes?(b) && !ecl.eclipsed?(foe) && !ecl.immune?(foe)
        score += 10
      end
      # A marked Pokemon fades every round it stays that way.
      score += 15 if ecl::LIGHT_MOVES.include?(move.id) && ecl.clock(battle)[:marked][b.index]
      # Sun-fed moves: poor in Totality, at their best in the Diamond Ring's round.
      if ecl::SUN_FED.include?(move.id) && move.id != :GROWTH
        score -= 15 if ecl.totality?(battle)
        score += 15 if ecl.ring?(battle)
      end
      # Black Hole Eclipse is worth most when it is not dark yet.
      score += 15 if move.id == :BLACKHOLEECLIPSE && !ecl.totality?(battle)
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
# Engine side of the Eclipsed status.
#===============================================================================
if defined?(Battle::Battler)
  class Battle::Battler
    # The second type is swallowed. Everything that asks a battler for its types
    # (damage, STAB, effectiveness, "is it airborne", the AI) comes through here.
    alias prismfall_eclipse_pbTypes pbTypes unless method_defined?(:prismfall_eclipse_pbTypes)
    def pbTypes(withExtraType = false)
      ret = prismfall_eclipse_pbTypes(withExtraType)
      hidden = FieldEffects::Eclipse.eclipsed_type(self)
      return ret if !hidden
      return ret if withExtraType && @effects[PBEffects::ExtraType] == hidden   # added on top, not its own
      return ret.reject { |t| t == hidden }
    end

    # Wounds close slowly in the shadow: all healing is halved.
    alias prismfall_eclipse_pbRecoverHP pbRecoverHP unless method_defined?(:prismfall_eclipse_pbRecoverHP)
    def pbRecoverHP(amt, anim = true, anyAnim = true)
      if amt > 1 && FieldEffects::Eclipse.eclipsed?(self)
        amt = [(amt / 2.0).round, 1].max
        FieldEffects::Eclipse.say(@battle, :heal, "The shadow dulled {1}'s healing.", pbThis(true))
      end
      return prismfall_eclipse_pbRecoverHP(amt, anim, anyAnim)
    end

    # A move asks about guards inside this check; remember whose guard it is.
    alias prismfall_eclipse_pbSuccessCheckAgainstTarget pbSuccessCheckAgainstTarget unless method_defined?(:prismfall_eclipse_pbSuccessCheckAgainstTarget)
    def pbSuccessCheckAgainstTarget(move, user, target, targets)
      FieldEffects::Eclipse.guard_target = target
      return prismfall_eclipse_pbSuccessCheckAgainstTarget(move, user, target, targets)
    ensure
      FieldEffects::Eclipse.guard_target = nil
    end
  end
end

if defined?(Battle::Move)
  class Battle::Move
    # A blade in the dark is not stopped by the guard of a Pokemon that cannot see it.
    alias prismfall_eclipse_canProtectAgainst? canProtectAgainst? unless method_defined?(:prismfall_eclipse_canProtectAgainst?)
    def canProtectAgainst?
      t = FieldEffects::Eclipse.guard_target
      return false if t && FieldEffects::Eclipse.cutting?(self) && FieldEffects::Eclipse.eclipsed?(t)
      return prismfall_eclipse_canProtectAgainst?
    end
  end
end

# Phantom Force and Shadow Force in Totality: the user is unseen already, so it
# vanishes and strikes in the one turn (the engine's own one-turn path, the one
# Solar Beam takes in sunlight).
if defined?(Battle::Move::TwoTurnMove)
  class Battle::Move::TwoTurnMove
    alias prismfall_eclipse_pbIsChargingTurn? pbIsChargingTurn? unless method_defined?(:prismfall_eclipse_pbIsChargingTurn?)
    def pbIsChargingTurn?(user)
      ret = prismfall_eclipse_pbIsChargingTurn?(user)
      if ret && !user.effects[PBEffects::TwoTurnAttack] &&
         FieldEffects::Eclipse::UNSEEN_MOVES.include?(@id) && FieldEffects::Eclipse.totality?(@battle)
        @powerHerb    = false
        @chargingTurn = true
        @damagingTurn = true
        return false
      end
      return ret
    end
  end
end

# Sucker Punch never fails against an Eclipsed target: it does not see the blow
# coming, whatever it was about to do.
if defined?(Battle::Move::FailsIfTargetActed)
  class Battle::Move::FailsIfTargetActed
    alias prismfall_eclipse_pbFailsAgainstTarget? pbFailsAgainstTarget? unless method_defined?(:prismfall_eclipse_pbFailsAgainstTarget?)
    def pbFailsAgainstTarget?(user, target, show_message)
      return false if FieldEffects::Eclipse.eclipsed?(target)
      return prismfall_eclipse_pbFailsAgainstTarget?(user, target, show_message)
    end
  end
end
