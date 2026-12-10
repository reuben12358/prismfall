#===============================================================================
# CITY - the open street: the Smokestack Parade under Cogsworth's stacks, the
# streets, market and pilgrims' quarter of Lower Crownhaven. After
# Rejuvenation's City; the BACK_ALLEY (144) is its other face and each turns
# into the other.
#
# Hustle and bustle: plain hard knocks, smoke and soot, things that live in the
# cracks and things made of metal. A thief on the run takes the fight down a
# side passage with it (BACK_ALLEY).
# Family: Synthetic.
#===============================================================================
FieldEffects.register(:CITY, (lambda do
  st     = FieldEffects::Streets
  street = [:STEAMROLLER, :SMOG, :BEATUP, :PAYDAY, :FIRSTIMPRESSION, :TECHNOBLAST]
  stats  = [:ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPECIAL_DEFENSE, :SPEED]
  {
    :name          => "City",
    :backdrop      => "field_city",
    :family        => :synthetic,
    :intro_message => "The street is loud with carts, bells and a thousand feet.",
    :description   => "The open street. Plain hard knocks, smoke and soot, the things that live in the cracks and the things made of metal. A thief on the run takes the fight down a side passage with it.",
    :notes         => ["Physical Normal moves x1.5. Bug, Poison and Steel x1.3. A move named below takes its own boost instead.",
                       "Street moves x1.5: Steamroller, Smog, Beat Up, Pay Day, Techno Blast, First Impression (also Normal type).",
                       "Smog and Poison Gas never miss, and whoever they leave poisoned is badly poisoned.",
                       "On entry: Early Bird +1 Attack; Big Pecks +1 Defense; Rattled and Pickup +1 Speed; Frisk lowers every foe's Sp. Def one stage. Hustle is x1.75 strong and x0.67 accurate.",
                       "One stage more: Work Up, Autotomize, Shift Gear (Attack), Smokescreen. Recycle also raises one of the user's stats at random.",
                       "Thief, Covet or Pursuit: the fight follows the thief down a side passage -> Back Alley.",
                       "Synthetic Seed: +1 Attack and +1 accuracy."],
    :nature_power  => :SMOG,
    :camouflage    => :NORMAL,
    :secret_power  => 8,
    :damage_mods   => [
      { :moves => street, :mult => 1.5, :message => "{1} fights the way the street taught it!" },
      { :types => [:NORMAL], :category => :physical, :not_moves => street, :mult => 1.5,
        :message => "{1} threw itself into the bustle of the street!" },
      { :types => [:BUG], :category => :damaging, :not_moves => street, :mult => 1.3,
        :message => "{1} came out of the cracks in the walls!" },
      { :types => [:POISON], :category => :damaging, :not_moves => street, :mult => 1.3,
        :message => "Smoke and soot went into the attack!" },
      { :types => [:STEEL], :category => :damaging, :not_moves => street, :mult => 1.3,
        :message => "{1} had the right tool for the job!" },
      st.hustle_rule(:damage)
    ],
    :extra_types   => [{ :moves => [:FIRSTIMPRESSION], :add => :NORMAL }],
    :accuracy_mods => [{ :moves => [:SMOG, :POISONGAS], :always_hit => true }, st.hustle_rule(:accuracy)],
    :move_stat_boosts => [
      { :moves => [:WORKUP], :user_stats => { :ATTACK => 1, :SPECIAL_ATTACK => 1 }, :message => "{1} is working a double shift!" },
      { :moves => [:AUTOTOMIZE], :user_stats => { :SPEED => 1 }, :message => "{1} cut through the crowd!" },
      { :moves => [:SHIFTGEAR], :user_stats => { :ATTACK => 1 }, :message => "{1} is running like the city's own works!" },
      { :moves => [:SMOKESCREEN], :target_stats => { :ACCURACY => -1 }, :message => "The smoke joined the smoke of a thousand chimneys!" }
    ],
    :on_entry      => [
      { :battlers => { :abilities => [:EARLYBIRD] }, :stats => { :ATTACK => 1 }, :message => "{1} was up before the street was!" },
      { :battlers => { :abilities => [:BIGPECKS] }, :stats => { :DEFENSE => 1 }, :message => "{1} holds its patch of the square!" },
      { :battlers => { :abilities => [:RATTLED, :PICKUP] }, :stats => { :SPEED => 1 }, :message => "{1} knows every short cut!" },
      { :battlers => { :abilities => [:FRISK] },
        :proc => proc { |battle, battler; did|
          did = false
          battler.allOpposing.each do |b|
            next if !b.pbCanLowerStatStage?(:SPECIAL_DEFENSE, battler)
            battle.pbDisplay(FieldEffects.format("{1} looked every foe up and down!", battler.pbThis)) if !did
            did = true
            b.pbLowerStatStage(:SPECIAL_DEFENSE, 1, battler)
          end
          did
        } }
    ],
    :hooks         => {
      :after_move => proc { |battle, user, targets, move, _num_hits; pick|
        next if !user || !move
        st.foul_air(battle, user, targets, move)
        if move.id == :RECYCLE && !user.lastMoveFailed && !user.fainted?
          pick = stats.select { |s| user.pbCanRaiseStatStage?(s, user) }
          if !pick.empty?
            battle.pbDisplay(FieldEffects.format("{1} found a use for what the city threw away!", user.pbThis))
            FieldEffects.apply_stat_changes(user, { pick[battle.pbRandom(pick.length)] => 1 }, user)
          end
        end
      }
    },
    :transitions   => [
      { :moves => [:THIEF, :COVET, :PURSUIT], :to => :BACK_ALLEY,
        :message => "The thief bolted down a side passage, and the fight went after it!" }
    ],
    :seed => { :item => :SYNTHETICSEED, :stats => { :ATTACK => 1, :ACCURACY => 1 },
               :message => "{1}'s {2} sharpened it for the street!" }
  }
end).call)
