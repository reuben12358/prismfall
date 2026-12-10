#===============================================================================
# MIRROR_ARENA - Antumbra's glass: the mirror-still water of the Mirror Mere,
# the Hall of Mirrors in the Palace of Glass, the Speculum. After Reborn's
# Mirror Arena.
#
# A hall of reflections: nobody is quite where they seem to be. Whoever hides
# among the images, or sees through them, finds the gap in the other's guard
# (critical hits); beams and light glance off the glass and find the hidden
# anyway; a charge at a reflection ends in broken glass.
#
# Set piece: a quake or a great noise shatters every mirror at once. The glass
# cuts whoever is not behind cover, and what is left is the place behind the
# glass: INVERSE. (Topsy-Turvy there rights the world and the mirrors with it.)
# Family: Synthetic.
#===============================================================================
module FieldEffects
  module Mirrors
    module_function

    def on?(battle)
      return false if !battle || !FieldEffects.active?(battle)
      return FieldEffects.current(battle) == :MIRROR_ARENA ||
             Array(FieldEffects.borrowed_fields(battle)).include?(:MIRROR_ARENA)
    end

    def hidden?(battler)
      return battler && !battler.fainted? && battler.stages[:EVASION] > 0
    end

    # Critical-hit stages the attacker has earned among the mirrors: one for each stage of accuracy or evasion it
    # has raised, and one for each stage of either the target has lost.
    def edge(user, target)
      return 0 if !user || !target
      n = 0
      [:ACCURACY, :EVASION].each do |s|
        n += user.stages[s] if user.stages[s] > 0
        n -= target.stages[s] if target.stages[s] < 0
      end
      return n
    end

    # Behind cover when the glass comes down?
    def covered?(battler)
      e = battler.effects
      return true if e[PBEffects::Protect] || e[PBEffects::KingsShield] || e[PBEffects::SpikyShield] ||
                     e[PBEffects::BanefulBunker] || e[PBEffects::Obstruct]
      return true if battler.hasActiveAbility?([:SHELLARMOR, :BATTLEARMOR])
      return !battler.takesIndirectDamage?
    end

    # Every mirror at once: 1/4 max HP to each active Pokemon that is not behind cover.
    def shatter(battle)
      battle.allBattlers.each do |b|
        next if b.fainted?
        if covered?(b)
          battle.pbDisplay(FieldEffects.format("{1} was behind cover when the glass came down!", b.pbThis))
          next
        end
        b.pbReduceHP([b.totalhp / 4, 1].max, false)
        battle.pbDisplay(FieldEffects.format("{1} was cut by the falling glass!", b.pbThis))
        b.pbItemHPHealCheck
        b.pbFaint if b.fainted?
      end
    end
  end
end

FieldEffects.register(:MIRROR_ARENA, (lambda do
  mi       = FieldEffects::Mirrors
  beams    = [:BUBBLEBEAM, :CHARGEBEAM, :FLEURCANNON, :HYPERBEAM, :ICEBEAM, :ORIGINPULSE, :MOONGEISTBEAM, :PSYBEAM,
              :SOLARBEAM, :TRIATTACK]
  lights   = [:AURORABEAM, :DAZZLINGGLEAM, :DOOMDESIRE, :FLASHCANNON, :LUSTERPURGE, :PHOTONGEYSER, :PRISMATICLASER,
              :SIGNALBEAM, :TECHNOBLAST]
  breakers = [:BOOMBURST, :BULLDOZE, :EARTHQUAKE, :EXPLOSION, :FISSURE, :HYPERVOICE, :MAGNITUDE, :SELFDESTRUCT,
              :TECTONICRAGE]
  screens  = [:REFLECT, :LIGHTSCREEN, :AURORAVEIL]
  # A beam the glass can carry to a hidden target: special, no contact, one target, not a one-hit KO.
  glancing = proc do |battle, user, target, move, type; aim|
    next false if !mi.hidden?(target) || move.pbContactMove?(user)
    next false if move.function_code.to_s.start_with?("OHKO")
    aim = move.pbTarget(user)
    aim && aim.num_targets <= 1
  end
  edge_rule = lambda do |n|
    { :category => :damaging, :add => 1, :condition => proc { |battle, user, target, move, type| mi.edge(user, target) >= n } }
  end
  {
    :name          => "Mirror Arena",
    :backdrop      => "field_mirror_arena",
    :family        => :synthetic,
    :intro_message => "Every surface shows the battle back, a little wrong.",
    :description   => "A hall of reflections where nobody is quite where they seem. Hiding among the images, or seeing through them, opens the other's guard; beams glance off the glass and find the hidden anyway; a charge at a reflection ends in broken glass.",
    :notes         => ["Critical hits land one stage more easily for each stage of accuracy or evasion the attacker has raised, and for each stage of either the target has lost (up to three).",
                       "Special moves that make no contact and strike one target always hit a target whose evasion is raised: the glass carries them round.",
                       "Reflected beams x2 into a target whose evasion is raised: Bubble Beam, Charge Beam, Fleur Cannon, Hyper Beam, Ice Beam, Origin Pulse, Moongeist Beam, Psybeam, Solar Beam, Tri Attack.",
                       "Light x1.5, and it never misses: Aurora Beam, Dazzling Gleam, Doom Desire, Flash Cannon, Luster Purge, Photon Geyser, Prismatic Laser, Signal Beam, Techno Blast. Mirror Shot x2, never misses, and always lowers accuracy.",
                       "A physical contact move that misses breaks a mirror: the user loses 1/4 of its max HP, and the target it missed loses a stage of raised evasion.",
                       "On entry: Color Change, Illusion, Magic Bounce, Sand Veil, Snow Cloak, Tangled Feet, or a held Bright Powder or Lax Incense: +1 evasion. Keen Eye, Compound Eyes, or a held Wide Lens or Zoom Lens: +1 accuracy and Laser Focus. Illuminate lowers every foe's accuracy one stage.",
                       "Reflect, Light Screen and Aurora Veil last 3 turns longer and give the user +1 evasion. Aurora Veil works without hail.",
                       "Mirror Coat that lands: +1 evasion, +1 Defense, +1 Sp. Def. Mirror Move: +1 accuracy, +1 Attack, +1 Sp. Atk. Double Team raises evasion one stage more; Flash lowers accuracy one stage more.",
                       "Boomburst, Hyper Voice, Bulldoze, Earthquake, Magnitude, Fissure, Explosion, Self-Destruct or Tectonic Rage shatters every mirror: each active Pokemon loses 1/4 of its max HP unless it is protecting itself or has Shell Armor or Battle Armor -> Inverse.",
                       "Synthetic Seed: +1 evasion and a Magic Coat for the turn."],
    :nature_power  => :MIRRORSHOT,
    :camouflage    => :STEEL,
    :secret_power  => 8,
    :damage_mods   => [
      { :moves => beams, :mult => 2.0, :message => "{2} came off the glass from every side at once!",
        :target => { :condition => proc { |battle, battler| mi.hidden?(battler) } } },
      { :moves => lights, :mult => 1.5, :message => "The mirrors gathered {1}'s light and gave it back!" },
      { :moves => [:MIRRORSHOT], :mult => 2.0, :message => "{1} had a thousand mirrors to aim with!" }
    ],
    :accuracy_mods => [
      { :moves => lights + [:MIRRORSHOT], :always_hit => true },
      { :category => :special, :always_hit => true, :condition => glancing }
    ],
    :crit_mods     => [edge_rule.call(1), edge_rule.call(2), edge_rule.call(3)],
    :effect_chance_mods => [{ :moves => [:MIRRORSHOT], :set => 100 }],
    :move_stat_boosts => [
      { :moves => screens, :user_stats => { :EVASION => 1 }, :message => "{1} stepped back among the reflections of its own screen!" },
      { :moves => [:MIRRORCOAT], :user_stats => { :EVASION => 1, :DEFENSE => 1, :SPECIAL_DEFENSE => 1 },
        :message => "{1} is one more mirror now!" },
      { :moves => [:MIRRORMOVE], :user_stats => { :ACCURACY => 1, :ATTACK => 1, :SPECIAL_ATTACK => 1 },
        :message => "{1} learned the move from its own reflection!" },
      { :moves => [:DOUBLETEAM], :user_stats => { :EVASION => 1 }, :message => "The mirrors multiplied the copies!" },
      { :moves => [:FLASH], :target_stats => { :ACCURACY => -1 }, :message => "The flash came back off every mirror!" }
    ],
    :effect_durations => { :REFLECT     => [3, "The mirrors will hold the barrier for longer!"],
                           :LIGHTSCREEN => [3, "The mirrors will hold the barrier for longer!"],
                           :AURORAVEIL  => [3, "The mirrors will hold the barrier for longer!"] },
    :weather_as    => [{ :moves => [:AURORAVEIL], :as => :Hail }],
    :on_entry      => [
      { :battlers => { :abilities => [:COLORCHANGE, :ILLUSION, :MAGICBOUNCE, :SANDVEIL, :SNOWCLOAK, :TANGLEDFEET] },
        :stats => { :EVASION => 1 }, :message => "{1} is hard to tell from its reflections!" },
      { :battlers => { :items => [:BRIGHTPOWDER, :LAXINCENSE] }, :stats => { :EVASION => 1 },
        :message => "{1} is hard to tell from its reflections!" },
      { :battlers => { :abilities => [:KEENEYE, :COMPOUNDEYES] }, :stats => { :ACCURACY => 1 }, :effects => [:laser_focus],
        :message => "{1} can tell the glass from the foe!" },
      { :battlers => { :items => [:WIDELENS, :ZOOMLENS] }, :stats => { :ACCURACY => 1 }, :effects => [:laser_focus],
        :message => "{1} can tell the glass from the foe!" },
      { :battlers => { :abilities => [:ILLUMINATE] },
        :proc => proc { |battle, battler; did|
          did = false
          battler.allOpposing.each do |b|
            next if !b.pbCanLowerStatStage?(:ACCURACY, battler)
            battle.pbDisplay(FieldEffects.format("{1}'s light came off every mirror at once!", battler.pbThis)) if !did
            did = true
            b.pbLowerStatStage(:ACCURACY, 1, battler)
          end
          did
        } }
    ],
    :hooks         => {
      # The shatter. :on_end only marks it (the move that broke the glass is still landing); the glass comes down
      # once that move is over, in this field's :after_move, which the engine still runs for the move that
      # changed the field.
      :on_end => proc { |battle, new_id|
        battle.instance_variable_set(:@fe_mirrors_broken, true) if new_id == :INVERSE
      },
      :after_move => proc { |battle, user, targets, move, _num_hits|
        next if !battle.instance_variable_get(:@fe_mirrors_broken)
        battle.instance_variable_set(:@fe_mirrors_broken, false)
        mi.shatter(battle)
      }
    },
    :transitions   => [
      { :moves => breakers, :to => :INVERSE,
        :message => "Every mirror shattered at once! Behind the glass, the world is the wrong way round." }
    ],
    :seed => { :item => :SYNTHETICSEED, :stats => { :EVASION => 1 },
               :proc => proc { |_battle, battler|
                 battler.effects[PBEffects::MagicCoat] = true
                 true
               },
               :message => "{1}'s {2} silvered it like a mirror!" }
  }
end).call)

#===============================================================================
# Engine side: a charge at a reflection (skipped by the pure-data loaders,
# tools/gen_fields_md.rb)
#===============================================================================
if defined?(Battle::Move)
  class Battle::Move
    # Called when a move has missed every target. Moves that crash on their own (High Jump Kick) define this
    # themselves and are left as they are.
    alias prismfall_mirror_pbCrashDamage pbCrashDamage
    def pbCrashDamage(user)
      prismfall_mirror_pbCrashDamage(user)
      return if !FieldEffects::Mirrors.on?(@battle) || !physicalMove? || !pbContactMove?(user)
      return if user.fainted?
      @battle.pbDisplay(FieldEffects.format("{1} went straight through a mirror!", user.pbThis))
      if user.takesIndirectDamage?
        user.pbReduceHP([user.totalhp / 4, 1].max, false)
        user.pbItemHPHealCheck
      end
      user.allOpposing.each do |b|
        next if !b.damageState.missed || b.stages[:EVASION] <= 0 || !b.pbCanLowerStatStage?(:EVASION, user)
        @battle.pbDisplay(FieldEffects.format("One of {1}'s reflections is gone!", b.pbThis(true)))
        b.pbLowerStatStage(:EVASION, 1, user)
      end
      user.pbFaint if user.fainted?
    end
  end
end
