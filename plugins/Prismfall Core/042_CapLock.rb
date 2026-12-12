#===============================================================================
# Prismfall Core - 042 Cap Lock: a fight you come back to keeps pace with your cap (Act II on)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-12: "what if im at the lvl cap of around 55, i come to this fight, realize i cant beat it, then go
# away and come back when my level cap is higher and easily sweep this fight / we need some way to maintain
# stability when it comes to level cap for these trainers such that u cant just beat them by overlevelling / this
# only applies to everything from act 2 onwards btw"
#
# The first time you fight a trainer at a spot, the game notes your level cap (its home cap). Come back to that
# fight with a higher cap and every Pokémon on their team gains the difference in levels (Lv 100 at most); never
# fewer than built. A fight whose home cap is in Act I (below the first Act II Warden's cap, Rook's Lv 44) is left
# alone. Caps are the badge caps (Prismfall::LevelCap.base_cap), so difficulty bonuses, story overrides and the
# no-caps password don't move anything.
#
# Optional fights you can walk past and take on later are PINNED to the cap they were built for instead, so
# skipping them until you're stronger doesn't help either (Bob of Lantern Isle: built for the Brann cap, Lv 56).
#
# Keyed per trainer (Hard and Casual share their Standard key) and per map: a trainer who shows up again somewhere
# else later is a new fight there, as built. Stored in Prismfall.state.custom[:cap_lock].
#
# A levelled team keeps its species, set moves, abilities, items and natures, and is finished the way Essentials
# builds one (GameData::Trainer#to_trainer): IVs and EVs the PBS leaves to the level follow the new level, and a
# Pokémon with no set moves relearns its default moveset at it. No evolving: plenty of trainers keep a Pokémon
# unevolved on purpose, and boss rules pick Pokémon by species.
#
# Hook: pbLoadTrainer (wraps 004_Difficulty's), so it runs before the :on_trainer_load handlers (bosses, rival
# starters, HP boosts) and they see the levelled team.
#===============================================================================
module Prismfall
  module CapLock
    ENABLED     = true
    ACT_TWO_GYM = 5                     # Rook, the first Act II Warden (Prismfall::Bosses::ACT_ONE_GYMS = 4)
    PINNED      = {                     # [trainer type, name] => the cap the fight was built for
      [:SAILOR, "Bob"] => 56            # Lantern Isle opens at 52; his Mr. Krabs is Lv 55 (design/BOB.md)
    }

    @last = nil           # what the last trainer load did (tests, debug)
    @map_override = nil   # tests and the debug menu: pretend the fight is on this map

    class << self
      attr_accessor :last, :map_override
    end

    def self.act_two_cap
      return Prismfall.gym(ACT_TWO_GYM)[:cap]
    end

    def self.cap_now
      return Prismfall::LevelCap.base_cap
    end

    # Hard (+100) and Casual (+200) teams share their Standard team's key.
    def self.base_version(version)
      v = version.to_i
      return v - 200 if v >= 200
      return v - 100 if v >= 100
      return v
    end

    def self.current_map
      return @map_override if @map_override
      return ($game_map) ? $game_map.map_id : 0
    end

    def self.store
      st = Prismfall.state
      return nil if !st
      st.custom ||= {}
      return st.custom[:cap_lock] ||= {}
    end

    def self.type_id(tr_type)
      data = GameData::TrainerType.try_get(tr_type)
      return (data) ? data.id : tr_type
    end

    def self.key(tr_type, tr_name, version, map_id)
      return [type_id(tr_type), tr_name.to_s, base_version(version), map_id.to_i]
    end

    # The cap this fight was built for (pinned) or first fought at; nil if never fought here.
    def self.home_cap(tr_type, tr_name, version, map_id = current_map)
      pin = PINNED[[type_id(tr_type), tr_name.to_s]]
      return pin if pin
      s = store
      return (s) ? s[key(tr_type, tr_name, version, map_id)] : nil
    end

    # Levels this fight's team gains right now.
    def self.levels_for(tr_type, tr_name, version, map_id = current_map)
      return 0 if !ENABLED
      home = home_cap(tr_type, tr_name, version, map_id)
      return 0 if !home || home < act_two_cap
      return [cap_now - home, 0].max
    end

    # Notes the cap the first time this fight happens (later visits keep the first one).
    def self.note_first_fight(tr_type, tr_name, version, map_id = current_map)
      s = store
      return if !s || !$player
      s[key(tr_type, tr_name, version, map_id)] ||= cap_now
    end

    def self.apply(trainer, tr_type, tr_name, version)
      @last = nil
      return trainer if !ENABLED || !trainer || !trainer.respond_to?(:party)
      map_id = current_map
      note_first_fight(tr_type, tr_name, version, map_id)
      gain = levels_for(tr_type, tr_name, version, map_id)
      @last = { :trainer => [tr_type, tr_name, version], :map => map_id, :levels => gain,
                :home_cap => home_cap(tr_type, tr_name, version, map_id), :cap => cap_now }
      return trainer if gain <= 0
      loaded = (trainer.respond_to?(:version)) ? trainer.version : version
      data = GameData::Trainer.try_get(tr_type, tr_name, loaded) || GameData::Trainer.try_get(tr_type, tr_name, version)
      max = GameData::GrowthRate.max_level
      trainer.party.each_with_index do |pkmn, i|
        next if !pkmn || pkmn.egg?
        pd = (data) ? data.pokemon[i] : nil
        pd = nil if pd && GameData::Species.get(pd[:species]).species != pkmn.species
        new_level = [pkmn.level + gain, max].min
        next if new_level <= pkmn.level
        pkmn.level = new_level
        if pd
          pkmn.reset_moves if !pd[:moves] || pd[:moves].empty?
          GameData::Stat.each_main do |s|
            pkmn.iv[s.id] = [new_level / 2, Pokemon::IV_STAT_LIMIT].min if !pd[:iv]
            pkmn.ev[s.id] = [new_level * 3 / 2, Pokemon::EV_LIMIT / 6].min if !pd[:ev]
          end
        end
        pkmn.calc_stats
        pkmn.hp = pkmn.totalhp
      end
      return trainer
    end
  end
end

alias __prismfall_caplock_pbLoadTrainer pbLoadTrainer unless defined?(__prismfall_caplock_pbLoadTrainer)
def pbLoadTrainer(tr_type, tr_name, tr_version = 0)
  trainer = __prismfall_caplock_pbLoadTrainer(tr_type, tr_name, tr_version)
  begin
    Prismfall::CapLock.apply(trainer, tr_type, tr_name, tr_version)
  rescue StandardError => e
    echoln("[Prismfall CapLock] #{tr_type} #{tr_name} #{tr_version}: #{e.class}: #{e.message}")
  end
  return trainer
end
