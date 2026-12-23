#===============================================================================
# Prismfall Core - 042 Cap Lock: optional fights keep pace with your cap (Act II on)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-12: "what if im at the lvl cap of around 55, i come to this fight, realize i cant beat it, then go
# away and come back when my level cap is higher and easily sweep this fight / we need some way to maintain
# stability when it comes to level cap for these trainers such that u cant just beat them by overlevelling / this
# only applies to everything from act 2 onwards btw" ... "actually, do this only for the optional fights, not the
# mandatory fights / like it makes sense for the bob fight to do it"
#
# An optional fight has a home cap: the cap you hold when it first opens up. Take it on with a higher cap and every
# Pokémon on the team gains the difference in levels (Lv 100 at most); never fewer than built. Whether you lost and
# came back or walked past it the first time makes no difference. Mandatory fights (gyms, rivals, story, route
# trainers) are never touched, and nor is an optional fight that opens in Act I (Chapters 1-5, home below Rook's 40).
# Caps are the badge caps (Prismfall::LevelCap.base_cap), so difficulty bonuses, story overrides and the no-caps
# password don't move anything.
#
# The optional fights, and where their home comes from:
#   - Side quests (Prismfall Trials): every trainer fought while one of the quest's scenes runs (its :trainer and
#     :gauntlet steps, the Octave's chained battles, anything else a scene starts). Home = the cap in the quest's
#     :chapter ("story chapter it first becomes reachable in"), or the cap its :unlock "badges >= N" gives if that is
#     later. Bob of Lantern Isle is SQ_BOB, Chapter 9: Lv 55.
#   - Cameo fights (Prismfall.cameo_battle): the home of the side quest that fights that cameo, or, for a cameo no
#     quest fights, the first cap at or above the cameo's top level.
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
    ENABLED              = true
    ACT_TWO_GYM          = 4   # Rook (Gym 4 since 2026-12-14), the first Act II Warden
    ACT_ONE_LAST_CHAPTER = 5   # same as Prismfall::Bosses::ACT_ONE_LAST_CHAPTER

    @stack = []    # [home cap, chapter] of the optional fights running, innermost last
    @last = nil    # what the last trainer load did (tests, debug)
    @cameo_homes = nil

    class << self
      attr_accessor :last
    end

    def self.act_two_cap
      return Prismfall.gym(ACT_TWO_GYM)[:cap]
    end

    def self.cap_now
      return Prismfall::LevelCap.base_cap
    end

    # The cap while holding n badges (18 = the Festival).
    def self.badges_cap(n)
      return FESTIVAL_CAP if n >= GYMS.length
      return GYMS[[n, 0].max][:cap]
    end

    # The cap you hold as a chapter opens (design/WALKTHROUGH.md, "Level caps"), by where its gym is fought on the
    # built maps (2026-12-14 order): Chapters 1-2 lead to Dorian (Gym 1, in Saltmere at the end of Ch2), then each
    # chapter c to Gym c - 1: 3 Tamsin, 4 Marisol, 5 Rook (circuit_gym, mid-Chapter 5, before the gala and the
    # Shatter), 6 Sahar (Duneholt), 7 Corvin, 8 Brann, 9 Kaito (Ironreach), 10-19 Juno to Sigrun; 20-21 are the
    # Festival, 22 on is after the Champion. (Until 2026-12-14 evening Chapter 6 was Rook's too, after the reboot's
    # script, where Rook waits for the Darkened Lumen; the built Chapter 5 fights him before the gala.)
    def self.chapter_cap(chapter)
      c = chapter.to_i
      return nil if c <= 0
      return FESTIVAL_FINALE_CAP if c >= 22
      return FESTIVAL_CAP if c >= 20
      gym = (c <= 2) ? 1 : c - 1
      return Prismfall.gym(gym)[:cap]
    end

    # The first cap at or above a level.
    def self.level_cap_for(level)
      caps = GYMS.map { |g| g[:cap] } + [FESTIVAL_CAP, FESTIVAL_FINALE_CAP]
      return caps.find { |c| c >= level } || FESTIVAL_FINALE_CAP
    end

    # [home cap, chapter] of a side quest, or nil.
    def self.quest_home(quest_id)
      return nil if !defined?(Prismfall::Trials)
      q = Prismfall::Trials.get(quest_id)
      return nil if !q || !q[:chapter]
      cap = chapter_cap(q[:chapter])
      return nil if !cap
      q[:unlock].to_s.scan(/badges\s*>=\s*(\d+)/) { |n| cap = [cap, badges_cap(n[0].to_i)].max }
      # Never under the people you'd be fighting (2026-12-23, checked against the new story: 29 of the 31 quests with a fight were right; the Student in
      # Lucent is Lv 77 and was locked at 70, the Accord's champions are Lv 100 and were locked at 95)
      own = fights_in(q).map { |f| GameData::Trainer.try_get(type_id(f[0]), f[1].to_s, base_version(f[2] || 0)) }.compact.flat_map { |t| t.pokemon.map { |pk| pk[:level].to_i } }.max
      cap = [cap, level_cap_for(own)].max if own
      return [cap, q[:chapter].to_i]
    end

    # Hard (+100) and Casual (+200) teams share their Standard team's home.
    def self.base_version(version)
      v = version.to_i
      return v - 200 if v >= 200
      return v - 100 if v >= 100
      return v
    end

    def self.type_id(tr_type)
      data = GameData::TrainerType.try_get(tr_type)
      return (data) ? data.id : tr_type
    end

    # [home cap, chapter] of a cameo fight: the latest side quest that fights this cameo, else its top level's cap.
    def self.cameo_home(tr_type, tr_name, version = 0)
      key = [type_id(tr_type), tr_name.to_s, base_version(version)]
      home = cameo_homes[key]
      return home if home
      data = GameData::Trainer.try_get(key[0], key[1], key[2])
      return nil if !data || data.pokemon.empty?
      return [level_cap_for(data.pokemon.map { |p| p[:level].to_i }.max), nil]
    end

    def self.cameo_homes
      return @cameo_homes if @cameo_homes
      homes = {}
      if defined?(Prismfall::Trials)
        Prismfall::Trials.quest_ids.each do |id|
          home = quest_home(id)
          next if !home
          fights_in(Prismfall::Trials.get(id)).each do |s|
            k = [type_id(s[0]), s[1].to_s, base_version(s[2] || 0)]
            homes[k] = home if !homes[k] || homes[k][0] < home[0]
          end
        end
      end
      return @cameo_homes = homes
    end

    # Every [type, name, version] a quest's scenes fight with :trainer / :gauntlet.
    def self.fights_in(x, out = [])
      case x
      when Hash
        out.push(x[:trainer]) if x[:trainer].is_a?(Array)
        x[:gauntlet].each { |s| out.push(s) if s.is_a?(Array) } if x[:gauntlet].is_a?(Array)
        x.each_value { |v| fights_in(v, out) }
      when Array
        x.each { |v| fights_in(v, out) }
      end
      return out
    end

    # Runs the block as an optional fight with this home (nil home: the block is left alone).
    def self.optional(home)
      @stack.push(home)
      return yield
    ensure
      @stack.pop
    end

    def self.optional_quest(quest_id, &block)
      return optional(quest_home(quest_id), &block)
    end

    # An inner optional fight (a cameo fought from a quest scene) keeps the home it is already under.
    def self.optional_cameo(tr_type, tr_name, version = 0, &block)
      return yield if context
      return optional(cameo_home(tr_type, tr_name, version), &block)
    end

    def self.context
      return @stack.last
    end

    # Levels an optional fight with this home gains right now.
    def self.levels_for(home)
      return 0 if !ENABLED || !home || !home[0]
      return 0 if home[0] < act_two_cap
      return 0 if home[1] && home[1] <= ACT_ONE_LAST_CHAPTER
      return [cap_now - home[0], 0].max
    end

    def self.apply(trainer, tr_type, tr_name, version)
      @last = nil
      home = context
      return trainer if !home || !trainer || !trainer.respond_to?(:party)
      gain = levels_for(home)
      @last = { :trainer => [tr_type, tr_name, version], :home_cap => home[0], :chapter => home[1],
                :cap => cap_now, :levels => gain }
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
