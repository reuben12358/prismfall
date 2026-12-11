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
# Brann's fight is locked (Reuben), so Brann keeps WARDEN_ACE_2BAR exactly as it was. Standard and Casual: unchanged.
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
        [:LEADER_DORIAN,    "Dorian",    "Dorian: \"Act Two!\" The spotlight finds {1}!",
         { :stats => { :SPEED => 1 } }],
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

Prismfall::Bosses::Sigils::WARDENS.each do |type, name, line, extra|
  bid = Prismfall::Bosses::Sigils.boss_id(name)
  Prismfall::Bosses.register(bid, {
    :bars          => 2,
    :break_message => "{1}'s Warden sigil flared!",
    :on_break      => Prismfall::Bosses::Sigils.effects(line, extra)
  })
  Prismfall::Bosses.register_trainer_boss("HARD_#{name.upcase}".to_sym, {
    :trainer_type => type, :name => name,
    :versions     => [0, 100],
    :condition    => proc { |_trainer| Prismfall::Difficulty.hard? },
    :slot         => :ace,
    :boss         => bid
  })
end
