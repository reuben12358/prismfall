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
#   stage 3, the Dawn      it depends on who you've been (Core 085; Gemini, PF-78 section 3.4, 2026-12-30). Nobody says so; the Field Notes say what yours is:
#       kept it wild (or never asked)     the floor's warmth runs into it: a quarter of its HP
#       went to the nearest hand          the warmth crosses the ring to whoever is hurt worst, on the bench or not: a quarter of theirs
#       kept the count                    the floor steadies your side: the next two blows on it do nearly a third less. Measured level with the other two
#                                         (22% of an HP bar a gift). One blow at x0.65, as first written, kept 9%; one at x0.75 (REVIEW 94) is in
#                                         design/THE_EIGHTEEN.md beside it. It used to name the foe's hardest move as well: a person can use that and
#                                         the 180 fights it was measured on can't, so it's gone (2026-12-31)
# Each Plate is taken up once. Which one, when, and by whom is up to you: a Splash Plate is no use to a team with no Water
# move, and a Tide of six leaves you five to choose from. Arceus never takes one up: they have theirs.
#
# The ruling was that no team's win rate may drop by more than 2 points. With no field a prepared team beats the three 8, 8 and 2% of the
# time, and here 7, 12 and 1% (180 fights each on Standard; the 33, 7 and 3% written before 2026-12-27 were against eighteen Normal types: Base
# Fixes 012). The engine's AI takes a Plate up when it happens to have the move; a person plans it.
#
# ON RUIN IT'S COLD (2026-12-28; Gemini, PF-77 section 7). It is the one floor that gives you something, and there is nobody left in the
# stands for it to be warm for. A Plate that falls goes cold: you can't take it up, so no x1.5 and no gift. The three teams are beaten 6, 8
# and 1% of the time there, and it was 4, 12 and 1% with the floor still giving (180 fights each on Standard, the same seeds, on Ruin).
#
# Prismfall::Eighteen (Bosses 122) starts it, on the stage that belongs to the team.
# Family: Magical. Backdrops: Gemini's three, one a team (REVIEW 95; on Ruin the Dawn's floor keeps the Tide's, because it stays cold).
# Test: tools/harness/run_altar_floor.rb.
#===============================================================================
module FieldEffects
  module AltarFloor
    ID    = :ALTAR_FLOOR
    MULT  = 1.5             # the move that takes a Plate up
    HEAL  = 1 / 4r          # the Dawn's gift
    SHADE = 0.5             # the Eclipse's
    READ  = 0.7             # the Dawn's, for somebody who keeps the count: a blow on your side, whoever it lands on
    READS = 2               # and how many of them

    module_function

    def on?(battle)
      return battle && battle.respond_to?(:field_effect) && battle.field_effect == ID
    end

    # { :down => { type => Plate item }, :seen => [their fallen, by index], :shade => the Pokemon the dark is round, or nil, :read => how many blows are seen coming }
    def state(battle)
      return FieldEffects.state(battle)[:altar] ||= { :down => {}, :seen => [], :shade => nil }
    end

    def yours?(battler); return battler && battler.idxOwnSide == 0; end

    def cold?; return defined?(Prismfall::Tallies) && Prismfall::Tallies.ruin? ? true : false; end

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
        if cold?
          battle.pbDisplay(FieldEffects.format("The fallen {1} goes cold on the stone. The floor offers you nothing.", GameData::Item.get(plate).name))
          next
        end
        s[:down][type] = plate
        battle.pbDisplay(FieldEffects.format("The {1} drops free of the ring and settles on the altar stone.", GameData::Item.get(plate).name))
      end
    end

    # The floor's own gift to whoever took a Plate up.
    def give(battle, battler)
      return if battler.fainted?
      case FieldEffects.stage(battle)
      when 2
        state(battle)[:shade] = battler.pokemon
        battle.pbDisplay(FieldEffects.format("Eclipse shadow folds over {1}, blunting the next blow!", battler.pbThis(true)))
      when 3 then dawn(battle, battler)
      else
        battler.pbCureStatus(false)
        battler.stages.each_key { |id| battler.stages[id] = 0 if battler.stages[id].to_i < 0 }
        battler.statsLoweredThisRound = false if battler.respond_to?(:statsLoweredThisRound=)
        battler.effects[PBEffects::AquaRing] = true                                 # and it goes on running
        battle.pbDisplay(FieldEffects.format("A cold tide rings {1}, washing every scar and drop away!", battler.pbThis(true)))
      end
    end

    def dawn(battle, battler)
      case Prismfall::Beliefs.lead
      when :people
        hurt = battle.pbParty(0).select { |pk| pk && !pk.egg? && !pk.fainted? && pk.hp < pk.totalhp }.min_by { |pk| pk.hp.to_f / pk.totalhp }
        return if !hurt                                                             # nobody has a scratch on them
        out = battle.allSameSideBattlers(battler.index).find { |b| b.pokemon.equal?(hurt) }
        return if out && !out.canHeal?
        heal = (hurt.totalhp * HEAL).ceil
        out ? out.pbRecoverHP(heal) : hurt.hp = [hurt.hp + heal, hurt.totalhp].min
        battle.pbDisplay(FieldEffects.format("Dawn warmth crosses the ring to mend {1}!", out ? out.pbThis(true) : hurt.name))
      when :sums
        state(battle)[:read] = READS
        battle.pbDisplay(FieldEffects.format("Dawn steadies your side against the next two strikes!"))      # Gemini's, for two blows and a side; it names no move
      else
        return if !battler.canHeal?
        battler.pbRecoverHP((battler.totalhp * HEAL).ceil)
        battle.pbDisplay(FieldEffects.format("Golden warmth rises from the stone and mends {1}!", battler.pbThis(true)))
      end
    end

    # A move that landed: it takes up its type's Plate, if one is down and it's one of yours. And a blow breaks the dark round whoever it hits.
    def landed(battle, user, targets, move)
      hit = Array(targets).select { |t| t && !t.damageState.unaffected && t.damageState.calcDamage.to_i > 0 }
      return if hit.empty?
      s = state(battle)
      s[:shade] = nil if s[:shade] && !yours?(user) && hit.any? { |t| t.pokemon.equal?(s[:shade]) }
      s[:read] -= 1 if s[:read].to_i > 0 && !yours?(user) && hit.any? { |t| yours?(t) }
      type = move.calcType
      if yours?(user) && s[:down][type]
        plate = s[:down].delete(type)
        battle.pbDisplay(FieldEffects.format("{1} claimed the fallen {2} on the strike!", user.pbThis, GameData::Item.get(plate).name))
        give(battle, user)
      end
      look_down(battle)
    end

    def damage(battle, user, target, type, mults)
      s = state(battle)
      mults[:power_multiplier] *= MULT if yours?(user) && s[:down][type]
      mults[:final_damage_multiplier] *= SHADE if s[:shade] && !yours?(user) && target && target.pokemon.equal?(s[:shade])
      mults[:final_damage_multiplier] *= READ if s[:read].to_i > 0 && !yours?(user) && yours?(target)
    end
  end
end

FieldEffects.register(:ALTAR_FLOOR,
  {
    :name          => "The Altar Floor",
    :backdrop      => "field_altar_floor",                 # Gemini's (PF-63, REVIEW 95): the Tide's cold blue; the Eclipse's and the Dawn's are on their stages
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
      2 => { :backdrop => "field_altar_floor_2", :description => "The Eclipse: a Plate taken up closes the dark round the Pokemon, and the next blow does half.",
             :intro_message => "The light drains out of the floor. The Eclipse holds the Plates of night and steel." },
      3 => { :backdrop => "field_altar_floor_3", :description => "The Dawn: a Plate taken up gives the Pokemon a quarter of its HP.",
             :intro_message => "The floor warms to gold. The Dawn holds the last Plates, and Arceus's own heart." }
    },
    # who you've been changes what the Dawn gives, and the Field Notes say what yours is
    :by_belief => {
      :people => ["a quarter of its HP to whichever of yours is hurt worst, on the bench or not.", "it gives a quarter of its HP back to whichever of yours is hurt worst, on the bench or not."],
      :sums   => ["your side a steadier stance: the next two blows on it do nearly a third less.", "the floor steadies your side, and the next two blows on it do nearly a third less."]
    }.transform_values { |stage, note|
      { :notes  => ["When an Arceus falls, its Plate lies on the floor.",
                    "The first of your Pokemon to land a move of that Plate's type takes it up: that move does x1.5. Each Plate is taken up once.",
                    "The Tide: taking up a Plate washes the Pokemon clean (its status and its lowered stats) and leaves it an Aqua Ring.",
                    "The Eclipse: the dark closes round it, and the next blow it takes does half.",
                    "The Dawn: " + note,
                    "Arceus keeps the type of its own Plate, and never takes one up.",
                    "Magical Seed: +1 Sp. Def."],
        :stages => {
          2 => { :backdrop => "field_altar_floor_2", :description => "The Eclipse: a Plate taken up closes the dark round the Pokemon, and the next blow does half.",
                 :intro_message => "The light drains out of the floor. The Eclipse holds the Plates of night and steel." },
          3 => { :backdrop => "field_altar_floor_3", :description => "The Dawn: a Plate taken up gives " + stage,
                 :intro_message => "The floor warms to gold. The Dawn holds the last Plates, and Arceus's own heart." }
        } } },
    :ruin => {                                                                                # what the Field Notes say of it there, and the Dawn's first line
      :description => "Under the Eighteen. When an Arceus falls its Plate goes cold on the floor, and the floor gives you nothing. Arceus keeps its own type here.",
      :notes       => ["When an Arceus falls, its Plate goes cold. Nobody can take it up.",
                       "Arceus keeps the type of its own Plate.",
                       "Magical Seed: +1 Sp. Def."],
      :stages      => {
        2 => { :backdrop => "field_altar_floor_2", :intro_message => "The light drains out of the floor. The Eclipse holds the Plates of night and steel." },
        3 => { :backdrop => "field_altar_floor", :intro_message => "The floor stays cold. The Dawn holds the last Plates, and Arceus's own heart." }    # Gemini's "warms to gold", which it doesn't: so not the gold picture either
      }
    }
  }
)
