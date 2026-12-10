#===============================================================================
# DEEP_EARTH - the bottom of the world: the floor of the Lightless Deep, the
# Wyrmscar Rift. After Rejuvenation's Deep Earth.
#
# The pull of the deep is the whole field. Gravity never lets up, so nothing
# flies or floats and every Pokemon weighs twice what it does above. Slow, heavy
# blows fall with all of that behind them: crashing, slamming and throwing moves,
# the moves of the earth itself, anything that strikes last. Quick moves carry no
# weight down here.
#
# Set piece: the move Gravity cannot make the pull any stronger for long, so the
# deep answers it at once: every foe is crushed for half the HP it has left
# (boss Pokemon hold against it).
#
# No transitions: there is nowhere further down to go.
# Family: Telluric.
#===============================================================================
module FieldEffects
  module DeepEarth
    FLOATERS = [:MAGNETPULL, :CONTRARY, :UNAWARE, :OBLIVIOUS].freeze   # pushed off, falling up, or paying it no mind
    module_function

    def on?(battle)
      return false if !battle || !FieldEffects.active?(battle)
      return FieldEffects.current(battle) == :DEEP_EARTH ||
             Array(FieldEffects.borrowed_fields(battle)).include?(:DEEP_EARTH)
    end

    # The pull never lets up while the field lasts (topped up at every entry and end of round, so it also holds
    # for as long as another field borrows this one and fades a few turns after).
    def hold(battle)
      return if battle.field.effects[PBEffects::Gravity] >= 3
      battle.field.effects[PBEffects::Gravity] = 3
    end

    # The few that stay off the floor all the same.
    def floats?(battler)
      return false if !battler || battler.fainted? || !on?(battler.battle)
      return false if battler.hasActiveItem?(:IRONBALL) || battler.effects[PBEffects::Ingrain] || battler.effects[PBEffects::SmackDown]
      return battler.hasActiveAbility?(FLOATERS) && !battler.battle.moldBreaker
    end
  end
end

FieldEffects.register(:DEEP_EARTH, (lambda do
  de       = FieldEffects::DeepEarth
  crashers = [:HEAVYSLAM, :HEATCRASH, :BODYSLAM, :STOMP, :DRAGONRUSH, :STEAMROLLER, :GRAVAPPLE, :FLING, :BODYPRESS,
              :ICICLECRASH, :ANCIENTPOWER]
  trips    = [:GRASSKNOT, :LOWKICK]
  throws   = [:STORMTHROW, :CIRCLETHROW, :VITALTHROW, :SUBMISSION]
  hammers  = [:ICEHAMMER, :HAMMERARM, :CRABHAMMER]
  earthen  = [:LANDSWRATH, :PRECIPICEBLADES, :TECTONICRAGE]
  arrows   = [:THOUSANDARROWS, :THOUSANDWAVES]
  named    = crashers + trips + throws + hammers + earthen + arrows + [:SMACKDOWN, :MAGNETBOMB, :CRUSHGRIP, :COREENFORCER]
  {
    :name          => "Deep Earth",
    :backdrop      => "field_deep_earth",
    :family        => :telluric,
    :intro_message => "The deep pulls at everything. Even the air is heavy down here.",
    :description   => "The bottom of the world. Gravity never lets up, every Pokemon weighs twice what it does above, and slow heavy blows fall with all of that behind them. Quick moves carry no weight.",
    :notes         => ["Gravity is always on: nothing flies or floats, Ground moves reach everything, moves are easier to land, and the moves Gravity forbids (Fly, Bounce, High Jump Kick, Magnet Rise...) can't be used.",
                       "Every Pokemon's weight is doubled (Low Kick, Grass Knot, Heavy Slam, Heat Crash, Sky Drop).",
                       "Moves with raised priority x0.7. Moves with lowered priority x1.3.",
                       "Ground x1.5 unless the target is a Ground type. Rock x1.3, Psychic x1.3. A move named below takes its own boost instead.",
                       "Crashing down x1.5: Heavy Slam, Heat Crash, Body Slam, Stomp, Dragon Rush, Steamroller, Grav Apple, Fling, Body Press, Icicle Crash, Ancient Power. Trips x1.5: Grass Knot, Low Kick. Throws x1.5: Storm Throw, Circle Throw, Vital Throw, Submission; Seismic Toss deals 1.5x the user's level. Hammers x1.5: Ice Hammer, Hammer Arm, Crabhammer. Thousand Arrows, Thousand Waves x1.5.",
                       "x2: Smack Down, Magnet Bomb, Crush Grip, Land's Wrath, Precipice Blades, Tectonic Rage, Core Enforcer.",
                       "The move Gravity: the deep answers at once and every foe loses half the HP it has left (boss Pokemon hold against it).",
                       "Autotomize raises Speed one stage more. Eerie Impulse lowers Sp. Atk one stage more.",
                       "On entry: Heavy Metal +1 Defense and -1 Speed; Light Metal +1 Speed; a held Magnet +1 Sp. Atk and -1 Speed. A Float Stone's holder is x1.2 as fast.",
                       "Magnet Pull, Contrary, Unaware and Oblivious stay off the floor all the same (pushed off, falling up, or paying it no mind).",
                       "No sun, rain or hail reaches this far down; a sandstorm lasts 3 turns longer.",
                       "Telluric Seed: +1 Defense, and the holder's weight doubles again."],
    :nature_power  => :GRAVITY,
    :camouflage    => :GROUND,
    :secret_power  => 7,
    :damage_mods   => [
      { :moves => crashers, :mult => 1.5, :message => "{1} came down with its whole weight!" },
      { :moves => trips, :mult => 1.5, :message => "The fall was twice as hard down here!" },
      { :moves => throws, :mult => 1.5, :message => "{1} let the deep finish the throw!" },
      { :moves => hammers, :mult => 1.5, :message => "{1} swung with the pull of the deep behind it!" },
      { :moves => arrows, :mult => 1.5, :message => "The earth itself rose with {1}!" },
      { :moves => earthen + [:COREENFORCER], :mult => 2.0, :message => "The earth itself rose with {1}!" },
      { :moves => [:SMACKDOWN], :mult => 2.0, :message => "{1} slammed its foe straight into the bedrock!" },
      { :moves => [:CRUSHGRIP], :mult => 2.0, :message => "{1} crushed its foe with the deep's own weight!" },
      { :moves => [:MAGNETBOMB], :mult => 2.0, :message => "The lodestone in the walls pulled {2} home!" },
      { :types => [:GROUND], :not_moves => named, :category => :damaging, :mult => 1.5,
        :target => { :not_types => [:GROUND] }, :message => "{1} struck with the weight of the earth above!" },
      { :types => [:ROCK], :not_moves => named, :category => :damaging, :mult => 1.3,
        :message => "{1} struck with the weight of the earth above!" },
      { :types => [:PSYCHIC], :not_moves => named, :category => :damaging, :mult => 1.3,
        :message => "{1} bent the pull of the deep around its attack!" },
      { :category => :damaging, :mult => 0.7, :message => "A quick move carries no weight down here...",
        :condition => proc { |battle, user, target, move, type| move.priority > 0 } },
      { :category => :damaging, :mult => 1.3, :message => "The slow blow fell with everything behind it!",
        :condition => proc { |battle, user, target, move, type| move.priority < 0 } }
    ],
    :fixed_damage_mods => [{ :moves => [:SEISMICTOSS], :mult => 1.5, :message => "{1} let the deep finish the throw!" }],
    :move_stat_boosts => [
      { :moves => [:AUTOTOMIZE], :user_stats => { :SPEED => 1 }, :message => "{1} shed its weight where weight is everything!" },
      { :moves => [:EERIEIMPULSE], :target_stats => { :SPECIAL_ATTACK => -1 }, :message => "The lodestone in the walls carried the pulse!" }
    ],
    :speed_mods    => [{ :battlers => { :items => [:FLOATSTONE] }, :mult => 1.2 }],
    :on_entry      => [
      { :battlers => { :abilities => [:HEAVYMETAL] }, :stats => { :DEFENSE => 1, :SPEED => -1 },
        :message => "{1} settled into the pull like part of the bedrock!" },
      { :battlers => { :abilities => [:LIGHTMETAL] }, :stats => { :SPEED => 1 },
        :message => "{1} is the one light thing down here!" },
      { :battlers => { :items => [:MAGNET] }, :stats => { :SPECIAL_ATTACK => 1, :SPEED => -1 },
        :message => "{1}'s Magnet dragged toward the lodestone in the walls!" },
      { :battlers => { :condition => proc { |battle, battler| de.floats?(battler) } },
        :proc => proc { |_battle, _battler| true }, :message => "{1} stays off the floor, pull or no pull!" }
    ],
    :hooks         => {
      :on_start     => proc { |battle, old_id|
        de.hold(battle)
        battle.pbDisplay(FieldEffects.format("The pull of the deep holds everything to the floor!"))
      },
      :on_entry     => proc { |battle, battler| de.hold(battle) },
      :end_of_round => proc { |battle| de.hold(battle) },
      :on_end       => proc { |battle, *_rest|
        battle.field.effects[PBEffects::Gravity] = 0
      }
    },
    :weather       => { :block => [:Sun, :Rain, :Hail],
                        :block_message => "No sky reaches this far down - the weather can't either!",
                        :extend => { :Sandstorm => 3 } },
    :seed => { :item => :TELLURICSEED, :stats => { :DEFENSE => 1 },
               :proc => proc { |_battle, battler|
                 battler.effects[PBEffects::WeightChange] += (battler.pokemon ? battler.pokemon.weight : 0)
                 true
               },
               :message => "{1}'s {2} sank it into the bedrock! It is heavier still." }
  }
end).call)

#===============================================================================
# Engine side of the deep (skipped by the pure-data loaders, tools/gen_fields_md.rb)
#===============================================================================
if defined?(Battle::Battler) && defined?(Battle::Move::StartGravity)
  class Battle::Battler
    # Everything weighs twice as much.
    alias prismfall_deep_pbWeight pbWeight
    def pbWeight
      ret = prismfall_deep_pbWeight
      ret *= 2 if FieldEffects::DeepEarth.on?(@battle)
      return ret
    end

    # Magnet Pull, Contrary, Unaware and Oblivious stay off the floor in spite of the pull.
    alias prismfall_deep_airborne? airborne?
    def airborne?
      return true if FieldEffects::DeepEarth.floats?(self)
      return prismfall_deep_airborne?
    end
  end

  class Battle::Move::StartGravity
    # In the deep the move Gravity does not fail for the gravity that is always there: the deep answers it.
    alias prismfall_deep_pbMoveFailed? pbMoveFailed?
    def pbMoveFailed?(user, targets)
      return false if FieldEffects::DeepEarth.on?(@battle)
      return prismfall_deep_pbMoveFailed?(user, targets)
    end

    alias prismfall_deep_pbEffectGeneral pbEffectGeneral
    def pbEffectGeneral(user)
      return prismfall_deep_pbEffectGeneral(user) if !FieldEffects::DeepEarth.on?(@battle)
      @battle.field.effects[PBEffects::Gravity] = 5 if @battle.field.effects[PBEffects::Gravity] < 5
      @battle.pbDisplay(FieldEffects.format("The deep answered {1}! The pull redoubled!", user.pbThis(true)))
      user.allOpposing.each do |b|
        next if b.fainted? || !b.takesIndirectDamage?
        if defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:boss_pokemon?) && Prismfall::Bosses.boss_pokemon?(b.pokemon)
          @battle.pbDisplay(FieldEffects.format("{1} held against the pull!", b.pbThis))
          next
        end
        next if b.hp <= 1
        b.pbReduceHP(b.hp / 2, false)
        @battle.pbDisplay(FieldEffects.format("{1} was crushed against the floor!", b.pbThis))
        b.pbItemHPHealCheck
      end
    end
  end
end
