#===============================================================================
# ECLIPSE_FINALIS - the obsidian-and-prism crucible Kestrel's Resonance Gauntlet
# opens under a burning eclipse (Act 5, Hidden Crypts / Ruin Eighteen Gates).
#
# Fourth version, 2026-12-10 night, from Reuben's blueprint:
#   "the fight has permanent sunlight (because the sun); the fight has permanent
#    darkness (darkness field from desolation..?); dark, ghost and fire type
#    moves get some sort of relevant stat increase; 'light' style moves drop
#    accuracy if they land; certain abilities are buffed; certain moves are
#    buffed; certain moves are nerfed; certain abilities are nerfed; certain
#    items have additional effects; each non-mega pokemon loses 1 stage of their
#    strongest stat (among atk, def, spatk, spdef)"
# built with the rule types every other field uses (type_mods, move_mods,
# damage_mods, accuracy_mods, effect_chance_mods, on_entry, negated_abilities,
# a weather spec, a seed) and a few hooks where none of those reaches.
#
# THE BLACK SUN. A total eclipse that never ends: the sun is up, so its heat is
# real (permanent harsh sunlight: Fire x1.5, Water x0.5, Solar Beam needs no
# charge, Thunder and Hurricane are 50% accurate, as anywhere in sun), and its
# light never reaches the ground (Desolation's Darkness field, which our New
# Moon already is in full, lends the dark: Dark and Ghost x1.3, the light moves
# blind, the moves and abilities that need daylight do not get it).
#
#   on entry       every Pokemon that is not a Mega loses one stage of its
#                  highest stat among Attack, Defense, Sp. Atk and Sp. Def.
#                  Mega Evolving gives it back; so does a corona.
#   the sun        Sun, set when the field appears and held: no other weather
#                  can form, and Desolate Land's harsher sun gives way back to it.
#   types          Dark x1.3, Ghost x1.3, Fire x1.5 (the sun) with its burn
#                  chances doubled.
#   light moves    blind what they hit: -1 accuracy (Flash -2 in all).
#   moves          buffed: Black Hole Eclipse, Moongeist Beam, Sunsteel Strike
#                  x1.5; Phantom Force and Shadow Force strike in one turn;
#                  Will-O-Wisp never misses. Nerfed: Solar Beam, Solar Blade x0.5;
#                  Morning Sun, Synthesis, Moonlight heal a quarter; Growth +1.
#   abilities      buffed: Flash Fire is lit on entry; Rattled +1 Speed on
#                  entry; Dark Aura x1.5; Illuminate is spared the eclipse.
#                  Nerfed: Chlorophyll, Leaf Guard, Flower Gift, Cloud Nine and
#                  Air Lock do nothing; Fairy Aura x1.1.
#   items          Black Glasses (eclipse glasses): spared the eclipse, never
#                  blinded. Heat Rock: the holder's Fire moves x1.2. Magical
#                  Seed: +1 Sp. Def and a corona.
#   the corona     a Pokemon in one gets back the stage the eclipse took, is not
#                  taken again while it stays in, and cannot be blinded. The
#                  Magical Seed gives one; so does Kestrel's Gauntlet
#                  (117_Boss_KestrelK5Memory.rb, ward_from_flare!).
#
# The first three versions (flat boosts; a five-round clock; the Eclipsed
# status) are in git history and in design/FIELD_LOGIC_AUDIT.md.
# Family: Magical.
#===============================================================================
module FieldEffects
  module Eclipse
    ID = :ECLIPSE_FINALIS
    # Light moves blind what they hit in the dark.
    LIGHT_MOVES = [:FLASH, :DAZZLINGGLEAM, :FLASHCANNON, :LUSTERPURGE, :MIRRORSHOT, :SIGNALBEAM,
                   :AURORABEAM, :POWERGEM, :PHOTONGEYSER, :PRISMATICLASER, :LIGHTOFRUIN,
                   :LUMINACRASH, :TECHNOBLAST, :DOOMDESIRE].freeze
    # Moves that need daylight on the ground. The sun gives heat and no light.
    SUN_BEAMS    = [:SOLARBEAM, :SOLARBLADE].freeze
    LIGHT_HEALS  = [:MORNINGSUN, :SYNTHESIS, :MOONLIGHT].freeze
    # Moves that strike out of hiding: no turn spent vanishing in the dark.
    UNSEEN_MOVES = [:PHANTOMFORCE, :SHADOWFORCE].freeze
    # The stats the eclipse takes from (the highest of them).
    SAP_STATS    = [:ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPECIAL_DEFENSE].freeze
    # Spared the eclipse: the abilities and items that see through it.
    SPARED_ABILITIES = [:ILLUMINATE].freeze
    SPARED_ITEMS     = [:BLACKGLASSES].freeze
    TYPE_MULT    = 1.3    # Dark and Ghost moves
    HEAT_ROCK    = 1.2    # the holder's Fire moves
    BLACK_SUN_WEATHERS = [:Sun, :HarshSun].freeze

    def self.on?(battle)
      return battle && battle.respond_to?(:field_effect) && battle.field_effect == ID
    end

    # This battle's record (cleared with the field): which stat the eclipse took
    # from each position, the coronas, and the lines already shown.
    def self.state(battle)
      st = FieldEffects.state(battle)
      st[:eclipse] ||= { :sapped => {}, :warded => {}, :said => Hash.new(0) }
      return st[:eclipse]
    end

    # A line shown only the first few times in a battle.
    def self.say(battle, key, text, *args)
      s = state(battle)
      return if s[:said][key] >= 2
      s[:said][key] += 1
      battle.pbDisplay(FieldEffects.format(text, *args))
    end

    #---------------------------------------------------------------------------
    # The eclipse's toll on entry
    #---------------------------------------------------------------------------
    # The stat it takes: the battler's highest of the four (ties in SAP_STATS
    # order). Read from the battler, so a Transform or Wonder Room counts.
    def self.strongest_stat(battler)
      vals = { :ATTACK => battler.attack, :DEFENSE => battler.defense,
               :SPECIAL_ATTACK => battler.spatk, :SPECIAL_DEFENSE => battler.spdef }
      return SAP_STATS.max_by { |s| [vals[s].to_i, -SAP_STATS.index(s)] }
    end

    def self.spared?(battle, battler)
      return true if battler.mega? || (battler.respond_to?(:primal?) && battler.primal?)
      return true if warded?(battle, battler)
      return true if battler.hasActiveAbility?(SPARED_ABILITIES)
      return true if battler.hasActiveItem?(SPARED_ITEMS)
      return false
    end

    # Takes one stage of the battler's strongest stat. Whatever stops a stat drop
    # stops it (Clear Body, White Smoke, Full Metal Body, Hyper Cutter, Big Pecks,
    # Mist, a Substitute), Contrary turns it around, and Defiant and Competitive
    # answer it, as they answer Sticky Web.
    def self.sap!(battle, battler)
      return false if !battler || battler.fainted? || !on?(battle)
      s = state(battle)
      return false if s[:sapped].key?(battler.index)
      if spared?(battle, battler)
        if battler.hasActiveItem?(SPARED_ITEMS) && !battler.mega?
          say(battle, :glasses, "{1}'s {2} let it look straight into the eclipse!", battler.pbThis, battler.itemName)
        elsif battler.hasActiveAbility?(SPARED_ABILITIES) && !battler.mega?
          say(battle, :illuminate, "{1}'s own light held the eclipse off!", battler.pbThis)
        end
        return false
      end
      stat = strongest_stat(battler)
      return false if !battler.pbCanLowerStatStage?(stat, nil, nil, false)
      say(battle, :sap, "The black sun bore down on {1}!", battler.pbThis(true))
      return false if !battler.pbLowerStatStage(stat, 1, nil)
      s[:sapped][battler.index] = stat
      return true
    end

    # Gives back the stage the eclipse took (Mega Evolution, a corona).
    def self.restore!(battle, battler, message = nil)
      return false if !battler || battler.fainted? || !on?(battle)
      stat = state(battle)[:sapped].delete(battler.index)
      return false if !stat || !battler.pbCanRaiseStatStage?(stat, battler, nil, false)
      battle.pbDisplay(FieldEffects.format(message, battler.pbThis)) if message
      battler.pbRaiseStatStage(stat, 1, battler)
      return true
    end

    #---------------------------------------------------------------------------
    # The corona: the Magical Seed's, and the Gauntlet's
    #---------------------------------------------------------------------------
    def self.ward(battle, battler)
      return if !battler || !on?(battle)
      state(battle)[:warded][battler.index] = true
      restore!(battle, battler, "The corona around {1} gave back what the eclipse took!")
    end

    def self.warded?(battle, battler)
      return state(battle)[:warded][battler.index] == true
    end

    #---------------------------------------------------------------------------
    # Light in the dark
    #---------------------------------------------------------------------------
    def self.can_be_blinded?(battle, target, user)
      return false if !target || target.fainted? || warded?(battle, target)
      return false if target.hasActiveItem?(SPARED_ITEMS)
      return target.pbCanLowerStatStage?(:ACCURACY, user, nil, false)
    end

    # The black sun is the weather. Called when the field appears and after
    # every round: if anything ended it (Desolate Land leaving, a debug change),
    # it rises again.
    def self.hold_the_sun(battle, show)
      return if !on?(battle)
      battle.field.defaultWeather = :Sun
      return if BLACK_SUN_WEATHERS.include?(battle.field.weather) && battle.field.weatherDuration != 0
      if battle.field.weather == :Sun
        battle.field.weatherDuration = -1
        return
      end
      battle.pbStartWeather(nil, :Sun, false, show)   # -1: it never wears off
    end
  end
end

FieldEffects.register(:ECLIPSE_FINALIS, {
  :name          => "Eclipse Finalis",
  :backdrop      => "field_eclipse_finalis",
  :family        => :magical,
  :intro_message => "The eclipse seals the sanctum — Eclipse Finalis closes around the battlefield!",
  :description   => "A fractured obsidian crucible under a black sun. The eclipse never ends: the sun's heat is real, its light never reaches the ground. Fire and every creature of the dark thrive; light blinds whatever it touches; the moves and abilities that need daylight find none. The eclipse bears down on every Pokémon that enters, and only Mega Evolution, a corona, or eyes that can look into it escape the toll.",
  :notes         => [
    "The black sun: harsh sunlight from the moment the field appears, for good. No other weather can form (Rain Dance, Sandstorm, Hail, Drizzle, Sand Stream, Snow Warning, Primordial Sea, Delta Stream all fail), and Desolate Land's harsher sun gives way back to it. Fire-type moves x1.5, Water-type moves x0.5, Solar Beam and Solar Blade need no charge, Thunder and Hurricane are 50% accurate, as in any sun. Utility Umbrella shields its holder from it.",
    "The eclipse's toll: every Pokémon that is not a Mega loses one stage of its highest stat among Attack, Defense, Sp. Atk and Sp. Def when it enters. Mega Evolving gives the stage back. Clear Body, White Smoke, Full Metal Body, Hyper Cutter, Big Pecks, Mist and a Substitute stop it; Contrary turns it into a raise; Defiant and Competitive answer it.",
    "Spared the toll: Megas; Pokémon in a corona; Pokémon with Illuminate (a light of their own); Pokémon holding Black Glasses (eclipse glasses).",
    "Creatures of the dark: Dark-type moves x1.3, Ghost-type moves x1.3. Fire-type moves burn twice as often (Flamethrower 20%, Fire Blast 20%, Lava Plume 60%...).",
    "Light in the dark is blinding: a light move that lands lowers the target's accuracy by one stage — Flash, Dazzling Gleam, Flash Cannon, Luster Purge, Mirror Shot, Signal Beam, Aurora Beam, Power Gem, Photon Geyser, Prismatic Laser, Light of Ruin, Lumina Crash, Techno Blast, Doom Desire (Flash by two in all). Keen Eye, Mind's Eye, Black Glasses and a corona keep the eyes clear.",
    "Moves of the eclipse: Black Hole Eclipse, Moongeist Beam and Sunsteel Strike x1.5. Phantom Force and Shadow Force strike in a single turn. Will-O-Wisp never misses.",
    "Moves that need daylight find none: Solar Beam and Solar Blade x0.5 (no charge, little light). Morning Sun, Synthesis and Moonlight restore only a quarter of the user's HP. Growth raises Attack and Sp. Atk by one stage, not two. Sunny Day fails: the sun is already up.",
    "Abilities: Flash Fire is lit by the corona when its bearer enters. Rattled raises Speed on entry. Dark Aura powers Dark moves x1.5. Chlorophyll, Leaf Guard and Flower Gift do nothing (the flowers close); Cloud Nine and Air Lock do nothing (nothing hides the eclipse). Fairy Aura powers Fairy moves only x1.1. Solar Power, Protosynthesis, Orichalcum Pulse and Harvest work as in any sun.",
    "Heat Rock: the holder's Fire-type moves x1.2 (it stores the corona's heat).",
    "Magical Seed: +1 Sp. Def, and a corona: the holder gets back the stage the eclipse took, is not taken again while it stays in, and cannot be blinded."
  ],
  :nature_power  => :SACREDSWORD,
  :camouflage    => :STEEL,
  :secret_power  => 8,
  # Every weather but the sun's is burned away before it forms.
  :weather       => { :block => [:Rain, :HeavyRain, :Sandstorm, :Hail, :StrongWinds, :ShadowSky],
                      :block_message => "The corona burned the clouds away before they could gather!" },
  :type_mods     => { :DARK => FieldEffects::Eclipse::TYPE_MULT, :GHOST => FieldEffects::Eclipse::TYPE_MULT },
  :type_messages => { :DARK  => "{1} struck from the shadow of the moon!",
                      :GHOST => "The dead walk in the eclipse! {2} grew stronger!" },
  :move_mods     => { :BLACKHOLEECLIPSE => 1.5, :MOONGEISTBEAM => 1.5, :SUNSTEELSTRIKE => 1.5,
                      :SOLARBEAM => 0.5, :SOLARBLADE => 0.5 },
  :move_messages => { :BLACKHOLEECLIPSE => "The black sun answered {2}!",
                      :MOONGEISTBEAM    => "The moon in front of the sun lent {2} its shadow!",
                      :SUNSTEELSTRIKE   => "The burning corona lent {2} its fire!",
                      :SOLARBEAM        => "The corona gave {1} its heat, but almost no light...",
                      :SOLARBLADE       => "The corona gave {1} its heat, but almost no light..." },
  :damage_mods   => [
    { :types => [:FIRE], :category => :damaging, :user => { :items => [:HEATROCK] }, :mult => FieldEffects::Eclipse::HEAT_ROCK,
      :message => "{1}'s Heat Rock released the corona's heat!" },
    # Dark Aura x4/3 -> x1.5; Fairy Aura x4/3 -> x1.1 (not under Aura Break).
    { :types => [:DARK], :category => :damaging, :mult => 1.125,
      :condition => proc { |battle, _user, _target, _move, _type|
        battle.pbCheckGlobalAbility(:DARKAURA) && !battle.pbCheckGlobalAbility(:AURABREAK)
      } },
    { :types => [:FAIRY], :category => :damaging, :mult => 0.825,
      :condition => proc { |battle, _user, _target, _move, _type|
        battle.pbCheckGlobalAbility(:FAIRYAURA) && !battle.pbCheckGlobalAbility(:AURABREAK)
      } }
  ],
  :accuracy_mods => [{ :moves => [:WILLOWISP], :always_hit => true }],
  :effect_chance_mods => [
    { :types => [:FIRE], :category => :damaging, :mult => 2.0,
      :condition => proc { |_battle, _user, _target, move, _type| move.function_code.to_s.include?("Burn") } }
  ],
  :negated_abilities => [:CHLOROPHYLL, :LEAFGUARD, :FLOWERGIFT, :CLOUDNINE, :AIRLOCK],
  :on_entry      => [
    { :battlers => { :abilities => [:FLASHFIRE] }, :effects => [:flash_fire], :also_on_change => true,
      :message => "The corona's heat lit {1}'s Flash Fire!" },
    { :battlers => { :abilities => [:RATTLED] }, :stats => { :SPEED => 1 }, :also_on_change => true,
      :message => "{1} is rattled by the black sun!" }
  ],
  :hooks         => {
    :on_start => proc { |battle, _old_id|
      battle.instance_variable_set(:@prismfall_eclipse_old_default, battle.field.defaultWeather)
      battle.pbDisplay(FieldEffects.format("A black sun hangs over the crucible. Its corona blazes, but no light reaches the ground."))
      FieldEffects::Eclipse.hold_the_sun(battle, true)
      # A field that appears mid-battle takes its toll from whoever is already out.
      if battle.turnCount > 0
        battle.allBattlers.each { |b| FieldEffects::Eclipse.sap!(battle, b) }
      end
    },
    :on_end => proc { |battle, _new_id|
      old = battle.instance_variable_get(:@prismfall_eclipse_old_default) || :None
      battle.field.defaultWeather = old
      if battle.field.weather == :Sun && battle.field.weatherDuration < 0 && old != :Sun
        battle.field.weatherDuration = 5      # the sun the eclipse held now wears off like any other
      end
    },
    # A Pokemon that leaves takes its toll and its corona with it; the one that
    # comes in pays its own (before its seed: a Magical Seed then gives it back).
    :on_entry => proc { |battle, battler; s|
      s = FieldEffects::Eclipse.state(battle)
      s[:sapped].delete(battler.index)
      s[:warded].delete(battler.index)
      FieldEffects::Eclipse.sap!(battle, battler)
    },
    :end_of_round => proc { |battle|
      FieldEffects::Eclipse.hold_the_sun(battle, false)
    },
    :after_move => proc { |battle, user, targets, move, _num_hits; ecl, hit, told|
      next if !user || !move || user.lastMoveFailed
      ecl = FieldEffects::Eclipse
      next if !ecl::LIGHT_MOVES.include?(move.id)
      next if user.effects[PBEffects::TwoTurnAttack]   # only charging
      hit = Array(targets).select { |t|
        t && t.index != user.index && !t.fainted? && !t.damageState.unaffected && !t.damageState.missed &&
          !t.damageState.protected && !t.damageState.substitute &&
          (move.statusMove? || t.damageState.hpLost > 0 || t.damageState.totalHPLost > 0)
      }
      told = false
      hit.each do |t|
        next if !ecl.can_be_blinded?(battle, t, user)
        if !told
          battle.pbDisplay(FieldEffects.format("{1}'s {2} was blinding in the dark!", user.pbThis, move.name))
          told = true
        end
        t.pbLowerStatStage(:ACCURACY, 1, user)
      end
    },
    # The AI is told what the field does to the moves it weighs.
    :ai_score => proc { |score, move, user, ai, battle; ecl, fc, id, foe|
      next score if !ai.trainer.medium_skill?
      ecl = FieldEffects::Eclipse
      id  = move.id
      fc  = move.move.function_code.to_s
      # Weather moves: the black sun holds the sky.
      score -= 80 if fc =~ /\AStart(Sun|Rain|Sandstorm|Hail|Snow)/
      # Healing by daylight is a quarter here; Growth gives one stage.
      score -= 20 if ecl::LIGHT_HEALS.include?(id)
      score -= 10 if id == :GROWTH
      # Light that will blind the target.
      foe = (ai.respond_to?(:target) && ai.target) ? ai.target.battler : nil
      if ecl::LIGHT_MOVES.include?(id) && foe && foe.opposes?(user.battler) && ecl.can_be_blinded?(battle, foe, user.battler)
        score += 10
      end
      # Phantom Force and Shadow Force do not leave the user waiting.
      score += 15 if ecl::UNSEEN_MOVES.include?(id)
      next score
    }
  },
  :seed => { :item => :MAGICALSEED, :stats => { :SPECIAL_DEFENSE => 1 },
             :proc => proc { |battle, battler|
               FieldEffects::Eclipse.ward(battle, battler)
               next true
             },
             :message => "{1}'s {2} wrapped it in a corona of light!" }
})

#===============================================================================
# Engine side
#===============================================================================
# Mega Evolution's light pierces the eclipse: the stage it took comes back.
# (Kestrel's Gauntlet Megas change form directly and are given a corona by his
# own file instead.)
if defined?(EventHandlers)
  EventHandlers.add(:prismfall_mega_evolved, :prismfall_eclipse_mega,
    proc { |battle, battler, _old_ability|
      next if !FieldEffects::Eclipse.on?(battle)
      FieldEffects::Eclipse.restore!(battle, battler, "The light of Mega Evolution pierced the eclipse around {1}!")
    }
  )
end

if defined?(Battle) && Battle.method_defined?(:pbPrimalReversion)
  class Battle
    alias prismfall_eclipse_pbPrimalReversion pbPrimalReversion unless method_defined?(:prismfall_eclipse_pbPrimalReversion)
    def pbPrimalReversion(idxBattler)
      prismfall_eclipse_pbPrimalReversion(idxBattler)
      b = @battlers[idxBattler]
      return if !b || !b.primal? || !FieldEffects::Eclipse.on?(self)
      FieldEffects::Eclipse.restore!(self, b, "Primal power pierced the eclipse around {1}!")
    end
  end
end

# Phantom Force and Shadow Force: the user is unseen already, so it vanishes and
# strikes in the one turn (the engine's own one-turn path, the one Solar Beam
# takes in sunlight).
if defined?(Battle::Move::TwoTurnMove)
  class Battle::Move::TwoTurnMove
    alias prismfall_eclipse_pbIsChargingTurn? pbIsChargingTurn? unless method_defined?(:prismfall_eclipse_pbIsChargingTurn?)
    def pbIsChargingTurn?(user)
      ret = prismfall_eclipse_pbIsChargingTurn?(user)
      if ret && !user.effects[PBEffects::TwoTurnAttack] &&
         FieldEffects::Eclipse::UNSEEN_MOVES.include?(@id) && FieldEffects::Eclipse.on?(@battle)
        @powerHerb    = false
        @chargingTurn = true
        @damagingTurn = true
        @battle.pbDisplay(FieldEffects.format("The darkness hid {1} at once!", user.pbThis))
        return false
      end
      return ret
    end
  end
end

# Morning Sun, Synthesis, Moonlight: the sun is up, but no light reaches the
# ground (and the moon is in front of the sun, dark side out).
if defined?(Battle::Move::HealUserDependingOnWeather)
  class Battle::Move::HealUserDependingOnWeather
    alias prismfall_eclipse_pbOnStartUse pbOnStartUse unless method_defined?(:prismfall_eclipse_pbOnStartUse)
    def pbOnStartUse(user, targets)
      prismfall_eclipse_pbOnStartUse(user, targets)
      return if !FieldEffects::Eclipse.on?(@battle) || !FieldEffects::Eclipse::LIGHT_HEALS.include?(@id)
      return if user.hasActiveItem?(:UTILITYUMBRELLA)
      @healAmount = (user.totalhp / 4.0).round
      FieldEffects::Eclipse.say(@battle, :light_heal, "There is almost no light to draw on...")
    end
  end
end

# Growth: the sun's heat, no light to grow by.
if defined?(Battle::Move::RaiseUserAtkSpAtk1Or2InSun)
  class Battle::Move::RaiseUserAtkSpAtk1Or2InSun
    alias prismfall_eclipse_pbOnStartUse pbOnStartUse unless method_defined?(:prismfall_eclipse_pbOnStartUse)
    def pbOnStartUse(user, targets)
      prismfall_eclipse_pbOnStartUse(user, targets)
      return if !FieldEffects::Eclipse.on?(@battle)
      @statUp[1] = @statUp[3] = 1
    end
  end
end
