#===============================================================================
# BACK_ALLEY - the way down into Nadir and the lanes nobody lights: the Long
# Drop, the Lowlight under Lumen, the back of the Moon Market. After
# Rejuvenation's Back Alley; the CITY (145) is its other face and each turns
# into the other.
#
# Street rules. Dirty fighting, knives and stingers, pickpockets; nothing mends
# properly here, and it is no place for fairytales. Make enough noise and the
# watch comes running: everyone scatters into the open street (CITY).
# Family: Synthetic.
#===============================================================================
module FieldEffects
  # What the alley and the street share.
  module Streets
    HUSTLE_POWER    = 1.75 / 1.5   # Hustle is x1.75 here, not x1.5 ...
    HUSTLE_ACCURACY = 0.67 / 0.8   # ... and x0.67 accurate, not x0.8
    module_function

    def on?(battle, *ids)
      return false if !battle || !FieldEffects.active?(battle)
      ids = [:BACK_ALLEY, :CITY] if ids.empty?
      return ids.include?(FieldEffects.current(battle)) ||
             !(Array(FieldEffects.borrowed_fields(battle)) & ids).empty?
    end

    # Smog and Poison Gas in the foul air: whoever they leave poisoned is badly poisoned.
    def foul_air(battle, user, targets, move)
      return if !move || ![:SMOG, :POISONGAS].include?(move.id) || user.lastMoveFailed
      Array(targets).each do |t|
        next if !t || t.fainted? || t.damageState.unaffected
        next if t.status != :POISON || t.statusCount != 0
        t.statusCount = 1
        t.effects[PBEffects::Toxic] = 0
        battle.pbDisplay(FieldEffects.format("The foul air of the street turned {1}'s poison bad!", t.pbThis(true)))
      end
    end

    # Can `thief` walk off with `mark`'s item?
    def can_lift?(battle, thief, mark)
      return false if !thief || !mark || thief.fainted? || mark.fainted?
      return false if thief.item || !mark.item
      return false if mark.unlosableItem?(mark.item) || thief.unlosableItem?(mark.item)
      return false if mark.hasActiveAbility?(:STICKYHOLD) && !battle.moldBreaker
      return false if mark.effects[PBEffects::Substitute] > 0
      return false if battle.wildBattle? && thief.opposes?     # a wild Pokemon does not rob the player
      return true
    end

    # Frisk in the alley: it takes what it finds, if its own hands are empty.
    def frisk(battle, battler)
      mark = battler.allOpposing.find { |b| can_lift?(battle, battler, b) }
      return false if !mark
      name = mark.itemName
      battler.item = mark.item
      if mark.wild? && !battler.initialItem && mark.item == mark.initialItem
        battler.setInitialItem(mark.item)
        mark.pbRemoveItem
      else
        mark.pbRemoveItem(false)
      end
      battle.pbDisplay(FieldEffects.format("{1} frisked {2} and kept its {3}!", battler.pbThis, mark.pbThis(true), name))
      return true
    end

    # Fresh rule hashes for each field that uses them (:damage_mods / :accuracy_mods).
    def hustle_rule(kind)
      return { :category => :physical, :user => { :abilities => [:HUSTLE] }, :attack_mult => HUSTLE_POWER } if kind == :damage
      return { :category => :physical, :user => { :abilities => [:HUSTLE] }, :mult => HUSTLE_ACCURACY }
    end
  end
end

FieldEffects.register(:BACK_ALLEY, (lambda do
  st      = FieldEffects::Streets
  blades  = [:XSCISSOR, :FURYCUTTER, :NIGHTSLASH, :SACREDSWORD, :AIRSLASH, :AERIALACE, :AIRCUTTER, :LEAFBLADE,
             :RAZORLEAF, :SLASH, :CUT, :CROSSPOISON, :PSYCHOCUT, :RAZORSHELL, :SOLARBLADE, :BEHEMOTHBLADE,
             :CEASELESSEDGE, :STONEAXE, :AQUACUTTER, :DRAGONCLAW, :DIRECLAW, :SHADOWCLAW, :METALCLAW, :CRUSHCLAW]
  stings  = [:HORNATTACK, :FURYATTACK, :POISONSTING, :TWINEEDLE, :PINMISSILE, :PECK, :DRILLPECK, :MEGAHORN,
             :POISONJAB, :NEEDLEARM, :PLUCK, :DRILLRUN, :HORNLEECH, :FELLSTINGER, :SMARTSTRIKE, :BRANCHPOKE,
             :FALSESURRENDER, :GLACIALLANCE]
  street  = [:STEAMROLLER, :SMOG, :BEATUP, :PAYDAY, :INFESTATION, :SPECTRALTHIEF, :FIRSTIMPRESSION, :TECHNOBLAST,
             :SHADOWSNEAK]
  lifts   = [:THIEF, :COVET]
  named   = blades + stings + street + lifts
  {
    :name          => "Back Alley",
    :backdrop      => "field_back_alley",
    :family        => :synthetic,
    :intro_message => "Eyes follow you from every doorway...",
    :description   => "The lanes nobody lights. Dirty fighting, knives and stingers and pickpockets rule; nothing mends properly here, and it is no place for fairytales. Enough noise brings the watch, and the fight spills into the open street.",
    :notes         => ["Healing is cut by a third: every move, item, berry or ability that restores HP restores 2/3 of it (a full restore is not cut).",
                       "Physical Dark moves x1.5. Bug, Poison and Steel x1.3. Fairy x0.5. A move named below takes its own boost instead.",
                       "A knife in the dark x1.5: X-Scissor, Fury Cutter, Night Slash, Sacred Sword, Air Slash, Aerial Ace, Air Cutter, Leaf Blade, Razor Leaf, Slash, Cut, Cross Poison, Psycho Cut, Razor Shell, Solar Blade, Behemoth Blade, Ceaseless Edge, Stone Axe, Aqua Cutter, Dragon Claw, Dire Claw, Shadow Claw, Metal Claw, Crush Claw.",
                       "Watch your back x1.5: Horn Attack, Fury Attack, Poison Sting, Twineedle, Pin Missile, Peck, Drill Peck, Megahorn, Poison Jab, Needle Arm, Pluck, Drill Run, Horn Leech, Fell Stinger, Smart Strike, Branch Poke, False Surrender, Glacial Lance.",
                       "Street moves x1.5: Steamroller, Smog, Beat Up, Pay Day, Infestation, Spectral Thief, Shadow Sneak, Techno Blast, First Impression (also Dark type).",
                       "Thief and Covet x2 when there is something to take (the user holds nothing and the target's item can be taken).",
                       "Smog and Poison Gas never miss, and whoever they leave poisoned is badly poisoned.",
                       "On entry: Pickpocket and Merciless +1 Attack; Magician +1 Sp. Atk; Forewarn and Anticipation +1 Defense and +1 Sp. Def; Rattled +1 Speed. Frisk keeps the first item it finds if it holds none. Hustle is x1.75 strong and x0.67 accurate.",
                       "One stage more: Nasty Plot, Snarl, Smokescreen, Fake Tears, Parting Shot. Trick also gives the user +1 Attack, Switcheroo +1 Sp. Atk. A knockout with Pursuit gives +1 Speed.",
                       "Uproar, Hyper Voice, Echoed Voice or Boomburst brings the watch -> City.",
                       "Synthetic Seed: +1 Attack and +1 accuracy."],
    :nature_power  => :BEATUP,
    :camouflage    => :DARK,
    :secret_power  => 8,
    :damage_mods   => [
      { :moves => blades, :mult => 1.5, :message => "A blade caught what little light there is!" },
      { :moves => stings, :mult => 1.5, :message => "{1} struck from behind!" },
      { :moves => street, :mult => 1.5, :message => "{1} fights the way the street taught it!" },
      { :moves => lifts, :mult => 2.0, :message => "{1} had its eye on something!",
        :condition => proc { |battle, user, target, move, type| st.can_lift?(battle, user, target) } },
      { :types => [:DARK], :category => :physical, :not_moves => named, :mult => 1.5, :message => "Street rules!" },
      { :types => [:BUG], :category => :damaging, :not_moves => named, :mult => 1.3,
        :message => "{1} came out of the cracks in the walls!" },
      { :types => [:POISON], :category => :damaging, :not_moves => named, :mult => 1.3,
        :message => "Everything the gutters carry went into the attack!" },
      { :types => [:STEEL], :category => :damaging, :not_moves => named, :mult => 1.3,
        :message => "{1} had the right tool for the job!" },
      { :types => [:FAIRY], :category => :damaging, :not_moves => named, :mult => 0.5,
        :message => "This is no place for fairytales..." },
      st.hustle_rule(:damage)
    ],
    :extra_types   => [{ :moves => [:FIRSTIMPRESSION], :add => :DARK }],
    :accuracy_mods => [{ :moves => [:SMOG, :POISONGAS], :always_hit => true }, st.hustle_rule(:accuracy)],
    :move_stat_boosts => [
      { :moves => [:NASTYPLOT], :user_stats => { :SPECIAL_ATTACK => 1 }, :message => "{1} has done this before!" },
      { :moves => [:SNARL], :target_stats => { :SPECIAL_ATTACK => -1 }, :message => "A snarl out of the dark is worse!" },
      { :moves => [:SMOKESCREEN], :target_stats => { :ACCURACY => -1 }, :message => "The smoke hangs between the walls!" },
      { :moves => [:FAKETEARS], :target_stats => { :SPECIAL_DEFENSE => -1 }, :message => "The oldest trick on the street!" },
      { :moves => [:PARTINGSHOT], :target_stats => { :ATTACK => -1, :SPECIAL_ATTACK => -1 },
        :message => "{1} got the last word, and ran!" },
      { :moves => [:TRICK], :user_stats => { :ATTACK => 1 }, :message => "{1} came out of the swap ahead!" },
      { :moves => [:SWITCHEROO], :user_stats => { :SPECIAL_ATTACK => 1 }, :message => "{1} came out of the swap ahead!" }
    ],
    :on_entry      => [
      { :battlers => { :abilities => [:PICKPOCKET, :MERCILESS] }, :stats => { :ATTACK => 1 },
        :message => "{1} is among its own kind here!" },
      { :battlers => { :abilities => [:MAGICIAN] }, :stats => { :SPECIAL_ATTACK => 1 },
        :message => "{1} has an audience on every corner!" },
      { :battlers => { :abilities => [:FOREWARN, :ANTICIPATION] }, :stats => { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 },
        :message => "{1} knows better than to relax down here!" },
      { :battlers => { :abilities => [:RATTLED] }, :stats => { :SPEED => 1 }, :message => "{1} is ready to run!" },
      { :battlers => { :abilities => [:FRISK] }, :proc => proc { |battle, battler| st.frisk(battle, battler) } }
    ],
    :hooks         => {
      :after_move => proc { |battle, user, targets, move, _num_hits|
        next if !user || !move
        st.foul_air(battle, user, targets, move)
        if move.id == :PURSUIT && !user.fainted? && Array(targets).any? { |t| t && t.fainted? }
          battle.pbDisplay(FieldEffects.format("{1} ran its mark down!", user.pbThis))
          FieldEffects.apply_stat_changes(user, { :SPEED => 1 }, user)
        end
      }
    },
    :transitions   => [
      { :moves => [:UPROAR, :HYPERVOICE, :ECHOEDVOICE, :BOOMBURST], :to => :CITY,
        :message => "The noise brought the watch running! Everyone scatters into the open street." }
    ],
    :seed => { :item => :SYNTHETICSEED, :stats => { :ATTACK => 1, :ACCURACY => 1 },
               :message => "{1}'s {2} sharpened it for the street!" }
  }
end).call)

#===============================================================================
# Engine side: nothing mends properly in the alley (skipped by the pure-data
# loaders, tools/gen_fields_md.rb)
#===============================================================================
if defined?(Battle::Battler)
  class Battle::Battler
    alias prismfall_alley_pbRecoverHP pbRecoverHP
    def pbRecoverHP(amt, anim = true, anyAnim = true)
      if FieldEffects::Streets.on?(@battle, :BACK_ALLEY) && amt < @totalhp
        amt = [(amt * 2 / 3.0).floor, 1].max
      end
      return prismfall_alley_pbRecoverHP(amt, anim, anyAnim)
    end
  end
end
