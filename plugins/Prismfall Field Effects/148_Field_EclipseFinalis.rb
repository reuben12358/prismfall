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
#   the toll       at the end of every turn, every Pokemon that is not a Mega
#                  loses one stage of its highest stat among Attack, Defense,
#                  Sp. Atk and Sp. Def, the way Reborn's Swamp drains Speed
#                  (Reuben, 2026-12-11: "not immediately after the pokemon is sent
#                  out but after 1 turn, kinda like how swamp field lowers speed
#                  every turn"). Mega Evolving gives back all it took; so does a
#                  corona; a sound move scares one stage back (the pots and drums).
#                  Dark and Ghost types belong to the dark and pay nothing.
#   the truce      a round in which nobody uses a damaging move: the eclipse
#                  takes nothing and everyone heals 1/8 (the Eclipse of Thales,
#                  585 BC: two armies stopped fighting when day turned to night).
#   the sun        Sun, set when the field appears and held: no other weather
#                  can form, and Desolate Land's harsher sun gives way back to it.
#   types          Dark x1.3, Ghost x1.3, Fire x1.5 (the sun) with its burn
#                  chances doubled.
#   light moves    never miss (the 1919 eclipse: the sun bends light) and blind
#                  what they hit: -1 accuracy (Flash -2 in all; Tail Glow blinds
#                  every foe, like fireflies flashing at totality).
#   moves          buffed: Black Hole Eclipse, Moongeist Beam, Sunsteel Strike
#                  x1.5; biting moves x1.2 (the beast that eats the sun);
#                  Phantom Force and Shadow Force strike in one turn; Will-O-Wisp
#                  never misses; Roost heals two thirds (birds go to roost).
#                  Nerfed: Solar Beam, Solar Blade x0.5; Morning Sun, Synthesis,
#                  Moonlight heal a quarter; Growth +1; Tailwind blows for two
#                  turns (the eclipse wind dies down); Sticky Web fails (spiders
#                  take their webs down).
#   the cold       the air cools under the moon's shadow: a Pokemon can be
#                  frozen even in this sun.
#   abilities      buffed: Flash Fire is lit on entry; Rattled +1 Speed on
#                  entry; Dark Aura x1.5; Illuminate is spared the eclipse.
#                  Nerfed: Chlorophyll, Leaf Guard, Flower Gift, Cloud Nine and
#                  Air Lock do nothing; Fairy Aura x1.1.
#   items          Black Glasses (eclipse glasses): spared the eclipse, never
#                  blinded. Heat Rock: the holder's Fire moves x1.2. Magical
#                  Seed: +1 Sp. Def and a corona.
#   the corona     a Pokemon in one gets back what the eclipse took, loses no
#                  more while it stays in, and cannot be blinded. The Magical
#                  Seed gives one; so does Kestrel's Gauntlet
#                  (117_Boss_KestrelK5Memory.rb, ward_from_flare!).
#
# The nature and history behind the 2026-12-11 additions (webs, roosting, the
# eclipse wind, the cold, fireflies, the bent light, the pots and drums, the
# sun-eating beast) are in design/FIELD_LOGIC_AUDIT.md.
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
    # The firefly's flash blinds every foe.
    FIREFLY_MOVES = [:TAILGLOW].freeze
    TAILWIND_TURNS = 2    # the eclipse wind dies down (4 elsewhere)
    BITE_MULT      = 1.2  # the beast that eats the sun
    # The stats the eclipse takes from (the highest of them).
    SAP_STATS    = [:ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPECIAL_DEFENSE].freeze
    # Spared the eclipse: the abilities and items that see through it.
    SPARED_ABILITIES = [:ILLUMINATE].freeze
    SPARED_ITEMS     = [:BLACKGLASSES].freeze
    NIGHT_TYPES      = [:DARK, :GHOST].freeze
    TRUCE_HEAL       = 1 / 8r
    TYPE_MULT    = 1.3    # Dark and Ghost moves
    HEAT_ROCK    = 1.2    # the holder's Fire moves
    BLACK_SUN_WEATHERS = [:Sun, :HarshSun].freeze

    def self.on?(battle)
      return battle && battle.respond_to?(:field_effect) && battle.field_effect == ID
    end

    # This battle's record (cleared with the field): what the eclipse has taken
    # from each position ({ :stat, :count }), the coronas, the lines shown.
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
      return true if night_creature?(battler)
      return true if battler.hasActiveAbility?(SPARED_ABILITIES)
      return true if battler.hasActiveItem?(SPARED_ITEMS)
      return false
    end

    # The toll, at the end of every turn: one stage of the battler's strongest
    # stat, every turn it stays out. Whatever stops a stat drop stops it (Clear
    # Body, White Smoke, Full Metal Body, Hyper Cutter, Big Pecks, Mist, a
    # Substitute), Contrary turns it around, and Defiant and Competitive answer
    # it, as they answer Sticky Web.
    # Creatures of the dark (Dark and Ghost types) belong to the eclipse: it takes
    # nothing from them (Reuben, 2026-12-10: "start dropping random stats of
    # pokemon on the field unless they are a certain type"; 2026-12-11: "sure").
    def self.night_creature?(battler)
      return NIGHT_TYPES.any? { |t| battler.pbHasType?(t) }
    end

    # Subtle battle-screen presentation cue (no-op in headless Ruby harnesses).
    def self.vfx_pulse(battle, kind)
      return unless battle && battle.scene && defined?(Viewport) && Graphics.respond_to?(:width)
      case kind
      when :toll
        pbSEPlay("Anim/Darkness4", 45, 72) rescue nil
        if $game_screen && $game_screen.respond_to?(:start_flash)
          $game_screen.start_flash(Color.new(18, 8, 34, 90), 6) rescue nil
        end
      when :truce
        pbSEPlay("Anim/HealBell", 55, 118) rescue nil
        if $game_screen && $game_screen.respond_to?(:start_flash)
          $game_screen.start_flash(Color.new(252, 240, 198, 72), 10) rescue nil
        end
      when :firefly
        pbSEPlay("Anim/Flash", 65, 132) rescue nil
        if $game_screen && $game_screen.respond_to?(:start_flash)
          $game_screen.start_flash(Color.new(255, 242, 136, 110), 8) rescue nil
        end
      end
    rescue StandardError
      nil
    end

    # Thales' truce (585 BC, the Halys: the Medes and the Lydians stopped fighting
    # when day turned to night and made peace). A round in which nobody uses a
    # damaging move is a truce: the eclipse takes nothing, and everyone catches
    # their breath (1/8 of their HP).
    # In-game text stays in the world: no history lesson (Reuben, 2026-12-11).
    def self.truce!(battle)
      vfx_pulse(battle, :truce)
      battle.pbDisplay(_INTL("A truce was called. The eclipse took nothing this turn."))
      battle.pbPriority(true).each do |b|
        next if b.fainted? || !b.canHeal?
        b.pbRecoverHP((b.totalhp * TRUCE_HEAL).floor)
        battle.pbDisplay(_INTL("{1} caught its breath.", b.pbThis))
      end
    end

    def self.sap!(battle, battler)
      return false if !battler || battler.fainted? || !on?(battle)
      if spared?(battle, battler)
        if night_creature?(battler) && !battler.mega? && !warded?(battle, battler)
          say(battle, :night, "{1} belongs to the dark. The black sun passed it by!", battler.pbThis)
        elsif battler.hasActiveItem?(SPARED_ITEMS) && !battler.mega?
          say(battle, :glasses, "{1}'s {2} let it look straight into the eclipse!", battler.pbThis, battler.itemName)
        elsif battler.hasActiveAbility?(SPARED_ABILITIES) && !battler.mega?
          say(battle, :illuminate, "{1}'s own light held the eclipse off!", battler.pbThis)
        end
        return false
      end
      stat = strongest_stat(battler)
      return false if !battler.pbCanLowerStatStage?(stat, nil, nil, false)
      vfx_pulse(battle, :toll)
      say(battle, :sap, "The black sun bore down on {1}!", battler.pbThis(true))
      contrary = battler.hasActiveAbility?(:CONTRARY)
      before = battler.stages[stat]
      battler.pbLowerStatStage(stat, 1, nil)
      return false if contrary || battler.stages[stat] >= before
      rec = (state(battle)[:sapped][battler.index] ||= { :stat => stat, :count => 0 })
      rec[:count] += before - battler.stages[stat]
      return true
    end

    def self.taken(battle, battler)
      rec = state(battle)[:sapped][battler.index]
      return (rec && rec[:count] > 0) ? rec : nil
    end

    # Gives back what the eclipse took: all of it (Mega Evolution, a corona) or
    # `stages` of it (a sound move).
    def self.restore!(battle, battler, message = nil, stages = nil)
      return false if !battler || battler.fainted? || !on?(battle)
      rec = taken(battle, battler)
      return false if !rec
      n = stages ? [stages, rec[:count]].min : rec[:count]
      return false if !battler.pbCanRaiseStatStage?(rec[:stat], battler, nil, false)
      battle.pbDisplay(FieldEffects.format(message, battler.pbThis)) if message
      battler.pbRaiseStatStage(rec[:stat], n, battler)
      rec[:count] -= n
      state(battle)[:sapped].delete(battler.index) if rec[:count] <= 0
      return true
    end

    #---------------------------------------------------------------------------
    # The corona: the Magical Seed's, and the Gauntlet's
    #---------------------------------------------------------------------------
    def self.ward(battle, battler)
      return if !battler || !on?(battle)
      state(battle)[:warded][battler.index] = true
      restore!(battle, battler, "The corona around {1} gave back what the eclipse took!") if taken(battle, battler)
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
  :description   => "A fractured obsidian crucible under a black sun. The eclipse never ends: the sun's heat is real, its light never reaches the ground. Fire and every creature of the dark thrive; light blinds whatever it touches; the moves and abilities that need daylight find none; the air turns cold, the wind dies, the spiders pull down their webs. And every turn the eclipse bears down a little harder on every Pokémon that stands under it, unless it belongs to the dark. Only Mega Evolution, a corona, eyes that can look into it, the old remedy of making a racket, or a turn in which nobody strikes hold it off.",
  :notes         => [
    "The black sun: harsh sunlight from the moment the field appears, for good. No other weather can form (Rain Dance, Sandstorm, Hail, Drizzle, Sand Stream, Snow Warning, Primordial Sea, Delta Stream all fail), and Desolate Land's harsher sun gives way back to it. Fire-type moves x1.5, Water-type moves x0.5, Solar Beam and Solar Blade need no charge, Thunder and Hurricane are 50% accurate, as in any sun. Utility Umbrella shields its holder from it.",
    "The eclipse's toll: at the end of every turn, every Pokémon that is not a Mega loses one stage of its highest stat among Attack, Defense, Sp. Atk and Sp. Def — and again the next turn, for as long as it stays out (switching out resets it, as with any stat change). Mega Evolving gives back everything it took. Clear Body, White Smoke, Full Metal Body, Hyper Cutter, Big Pecks, Mist and a Substitute stop it; Contrary turns it into a raise; Defiant and Competitive answer it every turn.",
    "Spared the toll: Megas; Dark and Ghost types (creatures of the dark); Pokémon in a corona; Pokémon with Illuminate (a light of their own); Pokémon holding Black Glasses (eclipse glasses).",
    "The truce: a turn in which neither side uses a damaging move is a truce. The eclipse takes nothing that turn, and every Pokémon on the field heals 1/8 of its HP.",
    "The old remedy: people banged pots and drums to scare off whatever was eating the sun. A Pokémon that uses a sound move (Hyper Voice, Bug Buzz, Snarl, Boomburst, Roar, Growl, Sing...) gets back one stage the toll took from it.",
    "Creatures of the dark: Dark-type moves x1.3, Ghost-type moves x1.3. Fire-type moves burn twice as often (Flamethrower 20%, Fire Blast 20%, Lava Plume 60%...). The beast that eats the sun: biting moves (Crunch, Bite, the Fangs, Psychic Fangs, Jaw Lock...) x1.2.",
    "Light in the dark: light moves never miss (the sun bends light around itself), and a light move that lands lowers the target's accuracy by one stage — Flash, Dazzling Gleam, Flash Cannon, Luster Purge, Mirror Shot, Signal Beam, Aurora Beam, Power Gem, Photon Geyser, Prismatic Laser, Light of Ruin, Lumina Crash, Techno Blast, Doom Desire (Flash by two in all). Tail Glow flashes like a firefly at totality and blinds every foe. Keen Eye, Mind's Eye, Black Glasses and a corona keep the eyes clear.",
    "Moves of the eclipse: Black Hole Eclipse, Moongeist Beam and Sunsteel Strike x1.5. Phantom Force and Shadow Force strike in a single turn. Will-O-Wisp never misses. Roost restores two thirds of the user's HP (the birds go to roost).",
    "Moves that need daylight find none: Solar Beam and Solar Blade x0.5 (no charge, little light). Morning Sun, Synthesis and Moonlight restore only a quarter of the user's HP. Growth raises Attack and Sp. Atk by one stage, not two. Sunny Day fails: the sun is already up.",
    "The eclipse cools the air and stills the wind: a Pokémon can be frozen even in this sun, and Tailwind blows for only two turns. The spiders take their webs down: Sticky Web fails, and webs already laid fall when the field appears.",
    "Abilities: Flash Fire is lit by the corona when its bearer enters. Rattled raises Speed on entry. Dark Aura powers Dark moves x1.5. Chlorophyll, Leaf Guard and Flower Gift do nothing (the flowers close); Cloud Nine and Air Lock do nothing (nothing hides the eclipse). Fairy Aura powers Fairy moves only x1.1. Solar Power, Protosynthesis, Orichalcum Pulse and Harvest work as in any sun.",
    "Heat Rock: the holder's Fire-type moves x1.2 (it stores the corona's heat).",
    "Magical Seed: +1 Sp. Def, and a corona: the holder gets back what the eclipse took, loses no more while it stays in, and cannot be blinded."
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
    { :flags => ["Biting"], :category => :damaging, :mult => FieldEffects::Eclipse::BITE_MULT,
      :message => "{1} bit down like the beast that eats the sun!" },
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
  :accuracy_mods => [{ :moves => [:WILLOWISP] + FieldEffects::Eclipse::LIGHT_MOVES, :always_hit => true }],
  :move_fails    => [{ :moves => [:STICKYWEB], :message => "The spiders are taking their webs down in the dark! The web would not hold." }],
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
      # The spiders take their webs down.
      [0, 1].each do |side|
        next if !battle.sides[side].effects[PBEffects::StickyWeb]
        battle.sides[side].effects[PBEffects::StickyWeb] = false
        battle.pbDisplay(FieldEffects.format("In the dark, the spiders took down the sticky web around {1}!",
                                             side == 0 ? "your team" : "the opposing team"))
      end
    },
    :on_end => proc { |battle, _new_id|
      old = battle.instance_variable_get(:@prismfall_eclipse_old_default) || :None
      battle.field.defaultWeather = old
      if battle.field.weather == :Sun && battle.field.weatherDuration < 0 && old != :Sun
        battle.field.weatherDuration = 5      # the sun the eclipse held now wears off like any other
      end
    },
    # A Pokemon that leaves takes its toll and its corona with it: the one that
    # comes in starts clean, and pays from the end of the turn.
    :on_entry => proc { |battle, battler; s|
      s = FieldEffects::Eclipse.state(battle)
      s[:sapped].delete(battler.index)
      s[:warded].delete(battler.index)
    },
    :end_of_round => proc { |battle; s|
      FieldEffects::Eclipse.hold_the_sun(battle, false)
      s = FieldEffects::Eclipse.state(battle)
      struck = s[:struck]
      s[:struck] = false
      if struck
        battle.pbPriority(true).each { |b| FieldEffects::Eclipse.sap!(battle, b) }
      else
        FieldEffects::Eclipse.truce!(battle)
      end
    },
    :after_move => proc { |battle, user, targets, move, _num_hits; ecl, hit, told|
      # Any damaging move used this round, landed or not, breaks the truce.
      FieldEffects::Eclipse.state(battle)[:struck] = true if move && move.damagingMove?
      next if !user || !move || user.lastMoveFailed
      ecl = FieldEffects::Eclipse
      next if user.effects[PBEffects::TwoTurnAttack]   # only charging
      # The pots and drums: a sound move scares one stage of the toll back.
      if move.soundMove? && ecl.taken(battle, user)
        ecl.restore!(battle, user, "The din scared the black sun off {1} for a moment!", 1)
      end
      # Fireflies flash at totality: Tail Glow blinds every foe.
      if ecl::FIREFLY_MOVES.include?(move.id)
        told = false
        battle.allOtherSideBattlers(user.index).each do |t|
          next if !ecl.can_be_blinded?(battle, t, user)
          if !told
            ecl.vfx_pulse(battle, :firefly)
            battle.pbDisplay(FieldEffects.format("{1} flashed like a firefly in the dark!", user.pbThis))
            told = true
          end
          t.pbLowerStatStage(:ACCURACY, 1, user)
        end
        next
      end
      next if !ecl::LIGHT_MOVES.include?(move.id)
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
    :ai_score => proc { |score, move, user, ai, battle; ecl, fc, id, foe, rec|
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
      # The spiders took their webs down; the eclipse wind dies in two turns.
      score -= 100 if id == :STICKYWEB
      score -= 15 if id == :TAILWIND
      # Roost heals two thirds; Tail Glow blinds every foe.
      score += 10 if id == :ROOST && user.battler.hp < user.battler.totalhp / 2
      score += 10 if ecl::FIREFLY_MOVES.include?(id)
      # Make a racket: a sound move wins back a stage the toll took.
      rec = ecl.taken(battle, user.battler)
      score += 5 * [rec[:count], 3].min if rec && move.move.soundMove?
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

# Roost: the birds go to roost at totality. Two thirds instead of half.
if defined?(Battle::Move::HealUserHalfOfTotalHPLoseFlyingTypeThisTurn)
  class Battle::Move::HealUserHalfOfTotalHPLoseFlyingTypeThisTurn
    alias prismfall_eclipse_pbHealAmount pbHealAmount unless method_defined?(:prismfall_eclipse_pbHealAmount)
    def pbHealAmount(user)
      ret = prismfall_eclipse_pbHealAmount(user)
      return ret if !FieldEffects::Eclipse.on?(@battle) || @id != :ROOST
      FieldEffects::Eclipse.say(@battle, :roost, "Like the birds at totality, {1} settled in to roost!", user.pbThis)
      return (user.totalhp * 2 / 3.0).round
    end
  end
end

# Tailwind: the eclipse wind is a breath, not a gale.
if defined?(Battle::Move::StartUserSideDoubleSpeed)
  class Battle::Move::StartUserSideDoubleSpeed
    alias prismfall_eclipse_pbEffectGeneral pbEffectGeneral unless method_defined?(:prismfall_eclipse_pbEffectGeneral)
    def pbEffectGeneral(user)
      prismfall_eclipse_pbEffectGeneral(user)
      return if !FieldEffects::Eclipse.on?(@battle)
      side = user.pbOwnSide
      return if side.effects[PBEffects::Tailwind] <= FieldEffects::Eclipse::TAILWIND_TURNS
      side.effects[PBEffects::Tailwind] = FieldEffects::Eclipse::TAILWIND_TURNS
      @battle.pbDisplay(_INTL("But the eclipse wind is already dying down..."))
    end
  end
end

# The cold under the moon's shadow: the black sun does not stop freezing.
if defined?(Battle::Battler)
  class Battle::Battler
    alias prismfall_eclipse_pbCanInflictStatus? pbCanInflictStatus? unless method_defined?(:prismfall_eclipse_pbCanInflictStatus?)
    def pbCanInflictStatus?(newStatus, user, showMessages, move = nil, ignoreStatus = false)
      return prismfall_eclipse_pbCanInflictStatus?(newStatus, user, showMessages, move, ignoreStatus) if newStatus != :FROZEN
      return prismfall_eclipse_pbCanInflictStatus?(newStatus, user, showMessages, move, ignoreStatus) if !FieldEffects::Eclipse.on?(@battle)
      @prismfall_eclipse_cold = true
      begin
        return prismfall_eclipse_pbCanInflictStatus?(newStatus, user, showMessages, move, ignoreStatus)
      ensure
        @prismfall_eclipse_cold = false
      end
    end

    alias prismfall_eclipse_effectiveWeather effectiveWeather unless method_defined?(:prismfall_eclipse_effectiveWeather)
    def effectiveWeather
      ret = prismfall_eclipse_effectiveWeather
      return :None if @prismfall_eclipse_cold && [:Sun, :HarshSun].include?(ret)
      return ret
    end
  end

end
