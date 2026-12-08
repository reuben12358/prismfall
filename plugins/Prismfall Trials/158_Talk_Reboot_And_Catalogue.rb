#===============================================================================
# Prismfall Trials - 158 Talk Routing for All 22 Reboot Quests + 54 Catalogue Quests
#-------------------------------------------------------------------------------
# Automatically binds pf_trial_talk(:TRIAL_<QID>) for every quest registered in
# 124_Quests_Reboot_And_Bonds.rb (plus populates :AN_GIMMIGHOUL_COINS and :ABBESS
# which were previously empty placeholders in 157_Talk_Late.rb).
#===============================================================================
module Prismfall
  module Trials
    # Populate only if 157_Talk_Late.rb left them empty (123/157 now wire both directly)
    if !TALK[:AN_GIMMIGHOUL_COINS] || (TALK[:AN_GIMMIGHOUL_COINS][:rows] || []).empty?
      TALK[:AN_GIMMIGHOUL_COINS] = { :rows => [
        [:AN_GIMMIGHOUL_COINS, "quest_state(:SELF) == :available", :offer],
        [:AN_GIMMIGHOUL_COINS, "quest_active(:SELF)", :resolve],
        [:AN_GIMMIGHOUL_COINS, "quest_done(:SELF)", :after]
      ] }
    end
    if !TALK[:ABBESS] || (TALK[:ABBESS][:rows] || []).empty?
      TALK[:ABBESS] = { :rows => [
        [:EL_TWILIGHT_CLOISTER, "quest_state(:SELF) == :available", :offer],
        [:EL_TWILIGHT_CLOISTER, "quest_active(:SELF)", :resolve],
        [:EL_TWILIGHT_CLOISTER, "quest_done(:SELF)", :after]
      ] }
    end

    # Register a clean TALK key (:TRIAL_<QID>) for every live quest that has :offer / :resolve scenes
    # and isn't already routed by an existing TALK key (e.g. :AN_GIMMIGHOUL_COINS, :ABBESS).
    handled_qids = {}
    TALK.each_value do |entry|
      (entry[:rows] || []).each { |r| handled_qids[r[0]] = true }
    end

    if get(:PG_ROAMERS) && !handled_qids[:PG_ROAMERS]
      TALK[:TRIAL_PG_ROAMERS] = {
        :rows => [
          [:PG_ROAMERS, "quest_state(:SELF) == :available", :offer],
          [:PG_ROAMERS, "quest_active(:SELF)", :check],
          [:PG_ROAMERS, "quest_done(:SELF)", :after]
        ],
        :idle => "The Wardens' pinned rumours board awaits Champions of the Festival."
      }
      handled_qids[:PG_ROAMERS] = true
    end

    order.each do |qid|
      q = get(qid)
      next if !q || q[:stub] || handled_qids[qid]
      scenes = q[:scenes]
      next if !scenes.is_a?(Hash) || !scenes[:offer] || !scenes[:resolve]
      key = :"TRIAL_#{qid}"
      next if TALK.key?(key)
      TALK[key] = {
        :rows => [
          [qid, "quest_state(:SELF) == :available", :offer],
          [qid, "quest_active(:SELF)", :resolve],
          [qid, "quest_done(:SELF)", :after]
        ],
        :idle => "#{q[:giver] || 'Townsfolk'}: #{q[:title]} — come back once you've earned a few more seals!"
      }
    end
  end
end
