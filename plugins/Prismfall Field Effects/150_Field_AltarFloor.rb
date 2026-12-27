#===============================================================================
# ALTAR_FLOOR - the ring's own floor, under the Eighteen (Claude, 2026-12-27; Gemini's ruling, REVIEW 71.5, PF-46/PF-60).
#
# The last fight had no field: the Prism Arena turns every Multitype Pokemon into the last Plate knocked out, and by the
# second knockout six Arceus would be one type. So "every battle has a field" was true of every battle but that one. The
# rules it was given: Multitype is never retyped here; the floor changes with each team; it gives YOU something to use, and
# them nothing.
#
# THE FALLEN PLATES. When an Arceus goes down its Plate falls out of the ring and lies on the floor. The first of yours to
# land a move of that type takes it up: the move hits half again as hard, and the floor gives that Pokemon something as well.
# What it gives is what changes:
#   stage 1, the Tide      cold water runs over it, and goes on running: its status and its lowered stats are gone, and it has an Aqua Ring
#   stage 2, the Eclipse   the dark closes round it: the next blow it takes does half
#   stage 3, the Dawn      the floor's warmth runs into it: a quarter of its HP
# Each Plate is taken up once. Which one, when, and by whom is up to you: a Splash Plate is no use to a team with no Water
# move, and a Tide of six leaves you five to choose from. Arceus never takes one up: they have theirs.
#
# The ruling was that no team's win rate may drop by more than 2 points. With no field a prepared team beats the three 8, 8 and 2% of the
# time, and here 7, 12 and 1% (180 fights each on Standard; the 33, 7 and 3% written before 2026-12-27 were against eighteen Normal types: Base
# Fixes 012). The engine's AI takes a Plate up when it happens to have the move; a person plans it.
#
# Prismfall::Eighteen (Bosses 122) starts it, on the stage that belongs to the team.
# Family: Magical. Backdrop: the Prism Arena's until Gemini's is drawn. Test: tools/harness/run_altar_floor.rb.
#===============================================================================
module FieldEffects
  module AltarFloor
    ID    = :ALTAR_FLOOR
    MULT  = 1.5             # the move that takes a Plate up
    HEAL  = 1 / 4r          # the Dawn's gift
    SHADE = 0.5             # the Eclipse's

    module_function

    def on?(battle)
      return battle && battle.respond_to?(:field_effect) && battle.field_effect == ID
    end

    # { :down => { type => Plate item }, :seen => [their fallen, by index], :shade => the Pokemon the dark is round, or nil }
    def state(battle)
      return FieldEffects.state(battle)[:altar] ||= { :down => {}, :seen => [], :shade => nil }
    end

    def yours?(battler); return battler && battler.idxOwnSide == 0; end

    # The Plate of an Arceus: what it holds, or nil for the one that needs none (Normal).
    def plate_of(pkmn)
      item = GameData::Item.try_get(pkmn.item_id || pkmn.initialItem) rescue nil
      return nil if !item || !item.id.to_s.end_with?("PLATE")
      return [pkmn.types.first, item.id]
    end

    # Whoever has fallen since we last looked leaves a Plate.
    def look_down(battle)
      s = state(battle)
      battle.pbParty(1).each_with_index do |pkmn, i|
        next if !pkmn || !pkmn.fainted? || s[:seen].include?(i) || pkmn.species != :ARCEUS
        s[:seen] << i
        type, plate = plate_of(pkmn)
        next if !type
        s[:down][type] = plate
        battle.pbDisplay(FieldEffects.format("The {1} falls out of the ring, and lies on the floor.", GameData::Item.get(plate).name))       # TODO(gemini)
      end
    end

    # The floor's own gift to whoever took a Plate up.
    def give(battle, battler)
      return if battler.fainted?
      case FieldEffects.stage(battle)
      when 2
        state(battle)[:shade] = battler.pokemon
        battle.pbDisplay(FieldEffects.format("The dark closes round {1}.", battler.pbThis(true)))                                              # TODO(gemini)
      when 3
        return if !battler.canHeal?
        battler.pbRecoverHP((battler.totalhp * HEAL).ceil)
        battle.pbDisplay(FieldEffects.format("The floor's warmth runs into {1}.", battler.pbThis(true)))                                       # TODO(gemini)
      else
        battler.pbCureStatus(false)
        battler.stages.each_key { |id| battler.stages[id] = 0 if battler.stages[id].to_i < 0 }
        battler.statsLoweredThisRound = false if battler.respond_to?(:statsLoweredThisRound=)
        battler.effects[PBEffects::AquaRing] = true                                 # and it goes on running
        battle.pbDisplay(FieldEffects.format("Cold water runs over {1}, and it's washed clean.", battler.pbThis(true)))                        # TODO(gemini)
      end
    end

    # A move that landed: it takes up its type's Plate, if one is down and it's one of yours. And a blow breaks the dark round whoever it hits.
    def landed(battle, user, targets, move)
      hit = Array(targets).select { |t| t && !t.damageState.unaffected && t.damageState.calcDamage.to_i > 0 }
      return if hit.empty?
      s = state(battle)
      s[:shade] = nil if s[:shade] && !yours?(user) && hit.any? { |t| t.pokemon.equal?(s[:shade]) }
      type = move.calcType
      if yours?(user) && s[:down][type]
        plate = s[:down].delete(type)
        battle.pbDisplay(FieldEffects.format("{1} took up the {2}!", user.pbThis, GameData::Item.get(plate).name))                             # TODO(gemini)
        give(battle, user)
      end
      look_down(battle)
    end

    def damage(battle, user, target, type, mults)
      s = state(battle)
      mults[:power_multiplier] *= MULT if yours?(user) && s[:down][type]
      mults[:final_damage_multiplier] *= SHADE if s[:shade] && !yours?(user) && target && target.pokemon.equal?(s[:shade])
    end
  end
end

FieldEffects.register(:ALTAR_FLOOR,
  {
    :name          => "The Altar Floor",
    :backdrop      => "field_prism_arena",                 # until Gemini's own is drawn (PF-60)
    :family        => :magical,
    :intro_message => "The floor runs cold and blue. The Tide holds the Plates of sea, storm and soil.",
    :description   => "Under the Eighteen. When an Arceus falls its Plate lies on the floor, and the first of yours to land a move of that type takes it up: x1.5, and the floor gives that Pokemon something too. Arceus keeps its own type here.",
    :notes         => ["When an Arceus falls, its Plate lies on the floor.",
                       "The first of your Pokemon to land a move of that Plate's type takes it up: that move does x1.5. Each Plate is taken up once.",
                       "The Tide: taking up a Plate washes the Pokemon clean (its status and its lowered stats) and leaves it an Aqua Ring.",
                       "The Eclipse: the dark closes round it, and the next blow it takes does half.",
                       "The Dawn: it gets a quarter of its HP back.",
                       "Arceus keeps the type of its own Plate, and never takes one up.",
                       "Magical Seed: +1 Sp. Def."],
    :nature_power  => :TRIATTACK,
    :camouflage    => :NORMAL,
    :secret_power  => 0,
    :hooks         => {
      :damage       => proc { |battle, user, target, _move, type, mults, _ai| FieldEffects::AltarFloor.damage(battle, user, target, type, mults) },
      :after_move   => proc { |battle, user, targets, move, _num_hits| FieldEffects::AltarFloor.landed(battle, user, targets, move) },
      :end_of_round => proc { |battle| FieldEffects::AltarFloor.look_down(battle) }        # poison, recoil, a curse
    },
    :seed => { :item => :MAGICALSEED, :stats => { :SPECIAL_DEFENSE => 1 }, :message => "{1}'s {2} caught the light off the floor!" },
    :stages => {
      2 => { :description => "The Eclipse: a Plate taken up closes the dark round the Pokemon, and the next blow does half.",
             :intro_message => "The light drains out of the floor. The Eclipse holds the Plates of night and steel." },
      3 => { :description => "The Dawn: a Plate taken up gives the Pokemon a quarter of its HP.",
             :intro_message => "The floor warms to gold. The Dawn holds the last Plates, and Arceus's own heart." }
    }
  }
)
