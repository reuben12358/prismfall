#===============================================================================
# Hard mode: Warden aces as 2-bar bosses (GYM_PUZZLES.md: Ilsa, Gym 12 and
# Celestine, Gym 17; since 2026-12-11 every Warden, each with a sigil of their
# own below). No event changes needed: the rules fire on trainer load, so
# Prismfall.gym_battle(n) on Hard gets a boss ace (the last Pokémon of the
# loaded Hard team).
#===============================================================================
Prismfall::Bosses.register(:WARDEN_ACE_2BAR, {
  :bars          => 2,
  :break_message => "{1}'s Warden sigil flared!",
  :on_break      => { :messages => ["{1} refuses to fall! Its Warden's resolve restores it!"],
                      :cure_status => true, :reset_stats => :negative,
                      :stats => { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 } }
})

#-------------------------------------------------------------------------------
# Warden's sigils (2026-12-11, design/BOSS_AUDIT.md). Reuben: "look for necessary boss fights and optional boss
# fights and find ways to creatively buff them". On Hard every Warden's ace is a 2-bar boss now, not only six, and
# its break does that Warden's own thing on that Warden's field (the generic resolve above, plus one signature).
# Brann's fight is locked (Reuben), so Brann keeps WARDEN_ACE_2BAR exactly as it was. Dorian's ace is the Meloetta
# Matinee (111_Boss_DorianMatinee.rb), whose second act carries his sigil. Since 2026-12-21 the aces of Gyms 5 and up have the
# sigil on Standard too (WARDENS.each below). Casual never has it.
#-------------------------------------------------------------------------------
module Prismfall
  module Bosses
    module Sigils
      def self.say(battle, msg, *args); battle.pbDisplay(_INTL(msg, *args)); end

      def self.side_effect(battle, boss, effect, value, msg)
        side = boss.pbOpposingSide
        return false if side.effects[effect] && side.effects[effect] != 0
        side.effects[effect] = value
        say(battle, msg, boss.pbThis, boss.pbOpposingTeam(true))
        true
      end

      TOXIC = proc { |battle, boss, _st|
        Sigils.side_effect(battle, boss, PBEffects::ToxicSpikes, 2,
                           "{1} churns the mire! Poison spikes bloom around {2}!")
      }
      ROCKS = proc { |battle, boss, _st|
        Sigils.side_effect(battle, boss, PBEffects::StealthRock, true,
                           "{1} shakes crystal from the cavern roof! Sharp shards hang around {2}!")
      }
      WEB = proc { |battle, boss, _st|
        next false if defined?(Prismfall::Relics) && Prismfall::Relics.web_blocked?(battle, boss)
        Sigils.side_effect(battle, boss, PBEffects::StickyWeb, true,
                           "{1} draws a thread from Tamsin's loom! A sticky web lies beneath {2}'s feet!")
      }
      GALE = proc { |battle, boss, _st|
        side = boss.pbOwnSide
        next false if side.effects[PBEffects::Tailwind] > 0
        side.effects[PBEffects::Tailwind] = 4
        Sigils.say(battle, "The storm turns behind {1}! A tailwind blows from Odessa's side!", boss.pbThis)
        true
      }
      DARKNESS = proc { |battle, boss, _st|
        Sigils.say(battle, "The lamps of Underveil go out one by one. {1} vanishes into the dark!", boss.pbThis)
        boss.allOpposing.each do |b|
          next if !b.pbCanLowerStatStage?(:ACCURACY, boss)
          b.pbLowerStatStage(:ACCURACY, 1, boss)
        end
        true
      }

      BASE = { :cure_status => true, :reset_stats => :negative, :stats => { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 } }.freeze

      # trainer type, name, the sigil's line, its effect keys (Prismfall Bosses break effects)
      WARDENS = [
        [:LEADER_KAITO,     "Kaito",     "The Colosseum chants Kaito's name! {1} squares up!",
         { :stats => { :ATTACK => 1 }, :clear_screens => true }],
        [:LEADER_TAMSIN,    "Tamsin",    "{1} won't let the pattern break!", { :proc => proc { |b, x, s| WEB.call(b, x, s) } }],
        [:LEADER_MARISOL,   "Marisol",   "The tide turns for {1}!", { :weather => :Rain }],
        [:LEADER_ROOK,      "Rook",      "Rook throws the breakers! The arena hums for {1}!", { :terrain => :Electric }],
        [:LEADER_SAHAR,     "Sahar",     "{1} calls the dunes up off the floor!", { :weather => :Sandstorm }],
        [:LEADER_CORVIN,    "Corvin",    "{1} sinks into the mire and comes up dripping!", { :proc => proc { |b, x, s| TOXIC.call(b, x, s) } }],
        [:LEADER_JUNO,      "Juno",      "The garden answers Juno! It grows up around {1}!", { :terrain => :Grassy }],
        [:LEADER_ANJA,      "Anja",      "Rimeholt's cold comes off the lake! Snow falls on {1}!", { :weather => :Hail }],
        [:LEADER_ODESSA,    "Odessa",    "{1} rides the storm!", { :proc => proc { |b, x, s| GALE.call(b, x, s) } }],
        [:LEADER_ILSA,      "Ilsa",      "Ilsa's thoughts fill the room around {1}!", { :terrain => :Psychic }],
        [:LEADER_BASTIAN,   "Bastian",   "{1} digs in like the old seams!", { :proc => proc { |b, x, s| ROCKS.call(b, x, s) } }],
        [:LEADER_YSOLDE,    "Ysolde",    "The cathedral's candles gutter! {1}'s shadow swallows the barriers!", { :clear_screens => true }],
        [:LEADER_MAGNUS,    "Magnus",    "The Strade presses speed up! {1} runs hot!", { :stats => { :SPEED => 1 } }],
        [:LEADER_NYX,       "Nyx",       "{1} steps back into the new moon...", { :proc => proc { |b, x, s| DARKNESS.call(b, x, s) } }],
        [:LEADER_CELESTINE, "Celestine", "Celestine turns the page. {1} gets a new chapter!", { :terrain => :Misty }],
        [:LEADER_SIGRUN,    "Sigrun",    "Sigrun's oath rings out! {1} dances like a wyrm!", { :stats => { :ATTACK => 1, :SPEED => 1 } }]
      ].freeze

      def self.boss_id(name); return "WARDEN_SIGIL_#{name.upcase}".to_sym; end

      # Act I's Wardens: their sigil aces are Hard's only (no shields before Act I ends on Standard)
      ACT1_WARDENS = %w[Tamsin Marisol Rook].freeze

      def self.effects(line, extra)
        e = BASE.merge(extra) { |k, a, b| (k == :stats) ? a.merge(b) : b }
        return e.merge(:messages => ["{1} refuses to fall! Its Warden's resolve restores it!", line])
      end
    end
  end
end

# Brann (locked): the generic resolve, as before.
Prismfall::Bosses.register_trainer_boss(:HARD_BRANN, {
  :trainer_type => :LEADER_BRANN, :name => "Brann",
  :versions     => [0, 100],          # gym battle (Standard base / Hard variant); never Festival v50
  :condition    => proc { |_trainer| Prismfall::Difficulty.hard? },
  :slot         => :ace,
  :boss         => :WARDEN_ACE_2BAR
})

# 2026-12-21 (Reuben: "as u said, we need both, so do both!", the boss fights against Rejuvenation's): the sigil aces
# are bosses on Standard too, from Gym 5 on. Act I's Wardens (Tamsin, Marisol, Rook) stay Hard-only: "no fights before
# ending of act 1 needs shields unless its a singular boss pokemon". Brann stays as he was (locked), Dorian has his
# Matinee. Juno's gym team is versions 30-32 (and 130-132): the old [0, 100] never matched her, so her sigil never
# fired, on Hard either, until now. The keys keep their HARD_ names.
Prismfall::Bosses::Sigils::WARDENS.each do |type, name, line, extra|
  bid = Prismfall::Bosses::Sigils.boss_id(name)
  Prismfall::Bosses.register(bid, {
    :bars          => 2,
    :break_message => "{1}'s Warden sigil flared!",
    :on_break      => Prismfall::Bosses::Sigils.effects(line, extra)
  })
  base = (name == "Juno") ? [30, 31, 32] : [0]
  hard_only = Prismfall::Bosses::Sigils::ACT1_WARDENS.include?(name)
  Prismfall::Bosses.register_trainer_boss("HARD_#{name.upcase}".to_sym, {
    :trainer_type => type, :name => name,
    :versions     => base + base.map { |v| v + 100 },
    :condition    => proc { |_trainer| hard_only ? Prismfall::Difficulty.hard? : !Prismfall::Difficulty.casual? },
    :slot         => :ace,
    :boss         => bid
  })
end

#-------------------------------------------------------------------------------
# A Warden's last stand (Standard, 2026-12-11; Reuben: "get to it then!", design/BOSS_AUDIT.md; since 2026-12-21 the
# effect for Act I's Wardens only, the line for all: from Gym 5 the sigil boss's break does it). When a Warden is
# down to the last Pokemon of the gym team, they say one line and their sigil's field effect lands once (the same
# weather, terrain, hazard or stat as Hard's sigil, without the second bar). Hard already has the sigil at the
# break, Casual has neither. Brann (locked) and Dorian (his Matinee's second act) are left out. Gym teams only:
# version 0 (Juno's Gym 9 is 30-32); rival fights, the Festival and rematches never trigger it.
#-------------------------------------------------------------------------------
module Prismfall
  module Bosses
    module Sigils
      LAST_STANDS = {
        "Kaito"     => "Last one standing. Good. That's where I'm at my best.",
        "Tamsin"    => "One thread left, and I know exactly where it goes.",
        "Marisol"   => "Union rule: nobody leaves the docks till the tide says so.",
        "Rook"      => "Okay, chat, this is the part where the lights come on.",
        "Sahar"     => "The sand buried worse than you. Let it try again.",
        "Corvin"    => "Bedside manner's over. Let's see what you're made of.",
        "Juno"      => "Everything that grows comes back. Watch.",
        "Anja"      => nil,   # she already has a last-Pokemon line (014_FieldEffects_WardenLines.rb): the hail only
        "Odessa"    => "Last letter in the bag. It's addressed to you.",
        "Ilsa"      => "I've heard what you're going to do. Now hear me.",
        "Bastian"   => "Deep seams hold longest. Dig in, old friend.",
        "Ysolde"    => "The candles burn lowest just before the bell.",
        "Magnus"    => "Every line at Strade Works runs to the last shift.",
        "Nyx"       => "Lights out, love. This is where I live.",
        "Celestine" => "And just when the hero thought the story was over...",
        "Sigrun"    => "I swore an oath on this one. It doesn't break."
      }.freeze

      def self.gym_versions(name); return (name == "Juno") ? [30, 31, 32] : [0]; end

      def self.apply_field_effect(battle, b, extra)
        battle.pbStartWeather(b, extra[:weather], true) if extra[:weather]
        battle.pbStartTerrain(b, extra[:terrain], true) if extra[:terrain]
        (extra[:stats] || {}).each do |stat, n|
          b.pbRaiseStatStage(stat, n, b) if b.pbCanRaiseStatStage?(stat, b)
        end
        if extra[:clear_screens]
          side = b.pbOpposingSide
          cleared = false
          [PBEffects::Reflect, PBEffects::LightScreen, PBEffects::AuroraVeil].each do |e|
            next if side.effects[e] == 0
            side.effects[e] = 0
            cleared = true
          end
          battle.pbDisplay(_INTL("The barriers around {1} shattered!", b.pbOpposingTeam(true))) if cleared
        end
        extra[:proc].call(battle, b, nil) if extra[:proc]
      end

      def self.last_stand(battle)
        return if !battle.opponent || battle.decision != 0
        return if !defined?(Prismfall::Difficulty) || Prismfall::Difficulty.current != :STANDARD
        return if !defined?(FieldEffects::StoryHooks)
        fired = (battle.instance_variable_get(:@prism_last_stands) || battle.instance_variable_set(:@prism_last_stands, {}))
        WARDENS.each do |type, name, _line, extra|
          next if !LAST_STANDS.key?(name) || fired[name]
          t = FieldEffects::StoryHooks.opposing_trainer(battle, [type, name], gym_versions(name))
          next if !t || t.party.count { |p| p && p.able? } != 1
          b = battle.battlers.find { |x| x && !x.fainted? && x.opposes? && t.party.include?(x.pokemon) }
          next if !b
          fired[name] = true
          FieldEffects::StoryHooks.speak(battle, t, LAST_STANDS[name]) if LAST_STANDS[name]
          # From Gym 5 on the ace is a sigil boss on Standard too (2026-12-21): its break brings the sigil, so the
          # last stand keeps its line and leaves the effect to the break. Act I's Wardens keep both here.
          apply_field_effect(battle, b, extra) if ACT1_WARDENS.include?(name)
        end
      end
    end
  end
end

class Battle
  alias __sigils_pbOnBattlerEnteringBattle pbOnBattlerEnteringBattle
  def pbOnBattlerEnteringBattle(battler_index, skip_event_reset = false)
    ret = __sigils_pbOnBattlerEnteringBattle(battler_index, skip_event_reset)
    Prismfall::Bosses::Sigils.last_stand(self) if opponent
    return ret
  end
end
