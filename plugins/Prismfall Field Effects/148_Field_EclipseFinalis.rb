#===============================================================================
# ECLIPSE_FINALIS - Fractured subterranean obsidian-and-prism crucible opened by
# Kestrel's Resonance Gauntlet (Act 5 Pre-Festival Hidden Crypts / Ruin Eighteen
# Gates). Inspired by Pokémon Rejuvenation V14's Deux Finalis: high stakes and
# immediate pressure from Turn 1, tailor-made for sharp blades, Dark/Steel/Ghost/
# Dragon aces, Megas, Z-Moves, and Aegislash — with clear Rain & Seed counterplay.
#
# Family: Magical.
#===============================================================================
FieldEffects.register(:ECLIPSE_FINALIS, (lambda do
  blades = [:NIGHTSLASH, :PSYCHOCUT, :LEAFBLADE, :XSCISSOR, :SACREDSWORD, :SECRETSWORD,
            :AIRSLASH, :SHADOWCLAW, :IRONHEAD, :SMARTSTRIKE, :BITTERBLADE, :AQUACUTTER,
            :KOWTOWCLEAVE, :BEHEMOTHBLADE]
  prism_focus = [:PSYCHIC, :PSYSHOCK, :FOCUSBLAST, :CLOSECOMBAT, :AURASPHERE,
                 :DAZZLINGGLEAM, :PLAYROUGH, :FIREBLAST]
  named  = blades + prism_focus
  heals  = [:RECOVER, :ROOST, :SOFTBOILED, :SLACKOFF, :MOONLIGHT, :SYNTHESIS,
            :MORNINGSUN, :SHOREUP]
  rain_on = proc { |battle, _battler| [:Rain, :HeavyRain].include?(battle.pbWeather) }
  no_rain = proc { |battle, _battler| ![:Rain, :HeavyRain].include?(battle.pbWeather) }
  {
    :name          => "Eclipse Finalis",
    :backdrop      => "field_eclipse_finalis",
    :family        => :magical,
    :intro_message => "The eclipse seals the sanctum — Eclipse Finalis closes around the battlefield!",
    :description   => "A fractured obsidian crucible beneath a burning eclipse. Stakes are high and immediate: blades and shadow steel strike with deadly precision, knockouts fuel an instant power surge, and Fairy light dims unless Rain purifies the sky.",
    :notes         => [
      "Slicing & blade moves x1.5 and +1 critical-hit stage (Night Slash, Psycho Cut, Leaf Blade, X-Scissor, Sacred Sword, Shadow Claw, Iron Head, Air Slash, Bitter Blade, Aqua Cutter, Kowtow Cleave, Behemoth Blade).",
      "Dark, Steel and Ghost moves x1.3; Dragon moves x1.25 (non-blade moves). Prism & aura focus moves x1.25 (Psychic, Psyshock, Focus Blast, Close Combat, Aura Sphere, Dazzling Gleam, Play Rough, Fire Blast).",
      "Z-Moves gain an additional x1.2 resonance boost under the eclipse.",
      "Unless Rain is falling, Fairy moves deal neutral (1.0x) damage to Dark and Dragon Pokémon.",
      "Knockout Surge: whenever any Pokémon scores a knockout, its higher offensive stat (Attack or Sp. Atk) rises by 1 stage immediately.",
      "Bloodied Edge: unless Rain is falling, direct healing moves (Recover, Roost, Soft-Boiled, Slack Off, Moonlight, Synthesis, Morning Sun, Shore Up) lose 1/4 max HP back to the eclipse.",
      "King's Shield chimes with royal steel, restoring 1/8 max HP to the user when invoked.",
      "On entry: Stance Change, Sharpness, Super Luck and Justified gain Focus Energy immediately.",
      "Rain Counterplay: while Rain is active, Water moves gain x1.3, Fairy regains super-effective damage, and healing suppression lifts.",
      "Magical Seed: +1 Sp. Def, +1 Speed, and Focus Energy."
    ],
    :nature_power  => :SACREDSWORD,
    :camouflage    => :STEEL,
    :secret_power  => 8,
    :damage_mods   => [
      { :moves => blades, :mult => 1.5, :message => "{1}'s {2} drank the eclipse light!" },
      { :flags => ["Slicing"], :not_moves => blades, :category => :damaging, :mult => 1.5,
        :message => "{1}'s blade drank the eclipse light!" },
      { :moves => prism_focus, :mult => 1.25, :message => "The fractured prism amplified {1}'s {2}!" },
      { :types => [:DARK, :STEEL, :GHOST], :not_moves => named, :category => :damaging, :mult => 1.3,
        :message => "Eclipse Finalis supercharged {1}'s strike!" },
      { :types => [:DRAGON], :not_moves => named, :category => :damaging, :mult => 1.25,
        :message => "Eclipse Finalis resonated with {1}'s draconic might!" },
      { :types => [:WATER], :category => :damaging, :in_weather => [:Rain, :HeavyRain], :mult => 1.3,
        :message => "Purifying rain surged across the obsidian floor!" },
      { :category => :damaging, :mult => 1.2,
        :condition => proc { |_battle, _user, _target, move, _type|
          move && move.respond_to?(:zMove?) && move.zMove?
        },
        :message => "Eclipse Finalis surged through {1}'s Z-Power!" }
    ],
    :crit_mods     => [
      { :moves => blades, :add => 1 },
      { :flags => ["Slicing"], :not_moves => blades, :add => 1 }
    ],
    :effectiveness_mods => [
      { :attack => [:FAIRY], :defend => [:DARK, :DRAGON], :set => 1.0,
        :target => { :condition => no_rain } }
    ],
    :on_entry      => [
      { :battlers => { :abilities => [:STANCECHANGE, :SHARPNESS, :SUPERLUCK, :JUSTIFIED] },
        :effects => [:focus_energy],
        :message => "{1}'s edge sharpened beneath the eclipse!" }
    ],
    :hooks         => {
      :after_move => proc { |battle, user, targets, move, _num_hits; ko_hit, stat, recoil|
        next if !user || !move || user.lastMoveFailed
        # 1. King's Shield royal steel resonance
        if move.id == :KINGSSHIELD && !user.fainted? && user.canHeal?
          user.pbRecoverHP([(user.totalhp / 8.0).round, 1].max)
          battle.pbDisplay(FieldEffects.format("{1}'s golden shield drank in the eclipse!", user.pbThis))
        end
        # 2. Bloodied Edge: eclipse suppresses passive healing unless Rain is active
        if heals.include?(move.id) && !user.fainted? && no_rain.call(battle, user)
          recoil = [(user.totalhp / 4.0).round, 1].max
          user.pbReduceHP(recoil, false)
          battle.pbDisplay(FieldEffects.format("The eclipse's pressure drained {1}'s recovery!", user.pbThis))
          user.pbFaint if user.fainted?
        end
        # 3. Knockout Momentum: any KO immediately boosts attacker's higher offensive stat (+1)
        if move.damagingMove? && !user.fainted?
          ko_hit = Array(targets).any? { |t| t && t.fainted? && t.opposes?(user.index) }
          if ko_hit
            stat = (user.attack >= user.spatk) ? :ATTACK : :SPECIAL_ATTACK
            if user.pbCanRaiseStatStage?(stat, user)
              battle.pbDisplay(FieldEffects.format("Eclipse Finalis answered the knockout — {1}'s power surged!", user.pbThis))
              user.pbRaiseStatStage(stat, 1, user)
            end
          end
        end
      }
    },
    :seed => { :item => :MAGICALSEED, :stats => { :SPECIAL_DEFENSE => 1, :SPEED => 1 },
               :effects => [:focus_energy],
               :message => "{1}'s {2} blazed with eclipse fire!" }
  }
end).call)
