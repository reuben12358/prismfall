#===============================================================================
# Prismfall Bosses - 126 The story's rivals and villains: their aces are bosses (Claude, 2026-12-21)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-21: "as u said, we need both, so do both!" - the boss fights per chapter against Rejuvenation's
# (design/benchmarks/boss_fights.json). Part one: the fights the reboot's story already has. From Act II on, every
# rival and villain fight of the reboot (story_reboot_ch5-20.py, the Festival of Champions included) gives its ace two
# bars on Standard and Hard, as the Warden sigils do from Gym 5 (104). Act I's fights have none: "no fights before
# ending of act 1 needs shields unless its a singular boss pokemon". Casual: none.
#
# The break: the ace shakes off its status and its lowered stats, and its stronger attacking stat and its Speed rise
# one stage. One generic line here; the characters' own lines are Gemini's to write (gemini_recommends/REVIEW.md).
#
# In a double the rule names the trainer whose ace it is (Hollis beside Roman or Magnus, Roman beside Tessa, Reid
# beside Mila, Solis beside Ilana in the tag battle; the Ruin Route's pairs and Last Alliance likewise).
#===============================================================================
module Prismfall
  module Bosses
    module StoryAces
      # [trainer type, name, Standard versions] (Hard is each + 100). Chapter in the comment: the canon path, then the
      # Ruin Route's.
      FIGHTS = [
        [:RIVAL_ROMAN,       "Roman",              [1, 2, 3, 5, 95]],  # Ch5 wall, Ch9 gates, Ch15 Cogworks, Ch16 with Tessa, Ch19 SF
        [:RIVAL_JUNO,        "Juno",               [6, 7, 8, 95]],     # Ch6 Wormwood Lea, Ch14 Cathedral, Ch19 (Ruin) and R16
        [:FIXER_VEX,         "Vex",                [3, 4, 5]],         # Ch6 Infirmary, Ch11 Spire roof (Mila's side story), Ch16
        [:RADICAL_DARO,      "Daro",               [1]],               # Ch7 the Forge gate
        [:COMMANDER_HOLLIS,  "Hollis",             [1, 2, 3, 4]],      # Ch9 the Vault, Ch15 both doubles, Ch19 the Gates (Ruin: 4)
        [:RIVAL_TESSA,       "Tessa",              [2, 4, 95]],        # Ch10 Whalebone Road, Ch19 QF (Ruin: 4 with Mila)
        [:RIVAL_MILA,        "Mila",               [95]],              # Ch19 QF
        [:RIVAL_REID,        "Reid",               [4, 6, 95]],        # Ch16 with Mila, Ch19 SF (Ruin: 6 with Roman)
        [:DOCTOR_SOLIS,      "Dr. Solis",          [1, 2, 3]],         # Ch11 the Windcutter, Ch20 the tag battle; 3: the Eighteenth Door, alone
        [:FIXER_ILANA,       "Ilana",              [2, 3, 5]],         # Ch13 the Forge, Ch17 the Fairy Tale; 5: the Eighteenth Door, alone
        [:ASHKAAR_OFFICER,   "Ember-Marshal Kael", [0]],               # Ch18
        [:ISENMAR_OFFICER,   "Flood-Marshal Yrsa", [0]],               # Ch18
        [:CAPTAIN_ASTRID,    "Astrid",             [1, 2]],            # Ch19 R16 (Ruin: 2 beside Hollis)
        [:CHAMPION_HARLAN,   "Harlan",             [1, 2]],            # Ch19 the Grand Final (Ruin: 2)
        [:DIRECTOR_ORIN,     "Orin",               [1, 2]]             # Ch20 (Ruin: 2)
      ].freeze

      def self.boss_id(type); return "STORY_ACE_#{type}".to_sym; end

      # The ace's stronger attacking stat and its Speed, one stage each.
      RISE = proc { |battle, boss, _state|
        stat = (boss.attack >= boss.spatk) ? :ATTACK : :SPECIAL_ATTACK
        [stat, :SPEED].each { |s| boss.pbRaiseStatStage(s, 1, boss) if boss.pbCanRaiseStatStage?(s, boss) }
        true
      }

      # Chapter 20. When Roman's deal was clean, Magnus cuts Cogsworth's bypass under the stage and the scene sets
      # :magnus_crucible_weakened (story/69: "weakens Director Orin's boss aura"). Nothing read it until 2026-12-26:
      # Dr. Solis shouted that her ceiling had halved, and the fight was the same. Orin's ace then has one bar, not two.
      # Not on the Ruin Route (version 2): Magnus isn't under that stage.
      def self.orin_weakened?(trainer)
        return false if !trainer || trainer.trainer_type != :DIRECTOR_ORIN
        v = trainer.respond_to?(:version) ? trainer.version.to_i % 100 : 0
        return (v == 1 && defined?(pfm?) && pfm?(:magnus_crucible_weakened)) ? true : false
      end
    end
  end
end

Prismfall::Bosses::StoryAces::FIGHTS.each do |type, name, versions|
  bid = Prismfall::Bosses::StoryAces.boss_id(type)
  if !Prismfall::Bosses.exists?(bid)
    Prismfall::Bosses.register(bid, {
      :bars          => 2,
      :break_message => "{1}'s shield shattered!",
      :on_break      => { :messages => ["{1} won't go down yet!"], :cure_status => true, :reset_stats => :negative,
                          :proc => Prismfall::Bosses::StoryAces::RISE }
    })
  end
  key = "STORY_ACE_#{type}_#{name.gsub(/\W+/, '_').upcase}".to_sym
  Prismfall::Bosses.register_trainer_boss(key, {
    :trainer_type => type, :name => name,
    :versions     => versions + versions.map { |v| v + 100 },
    :condition    => proc { |trainer| !Prismfall::Difficulty.casual? && !Prismfall::Bosses::StoryAces.orin_weakened?(trainer) },
    :slot         => :ace,
    :boss         => bid
  })
end

Prismfall::Bosses.register(:STORY_ACE_DIRECTOR_ORIN_WEAKENED, {
  :bars          => 1,
  :break_message => "{1}'s shield shattered!",
  :on_break      => { :messages => ["{1} won't go down yet!"], :cure_status => true, :reset_stats => :negative,
                      :proc => Prismfall::Bosses::StoryAces::RISE }
})
Prismfall::Bosses.register_trainer_boss(:STORY_ACE_DIRECTOR_ORIN_ORIN_WEAKENED, {
  :trainer_type => :DIRECTOR_ORIN, :name => "Orin", :versions => [1, 101],
  :condition    => proc { |trainer| !Prismfall::Difficulty.casual? && Prismfall::Bosses::StoryAces.orin_weakened?(trainer) },
  :slot         => :ace,
  :boss         => :STORY_ACE_DIRECTOR_ORIN_WEAKENED
})
