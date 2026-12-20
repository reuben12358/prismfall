#===============================================================================
# Prismfall Trials - 159 Talk rows for Fernveil's questline (127_Quests_Fernveil.rb). Same rules as 150.
#===============================================================================
tr = Prismfall::Trials

# 530: Master Renzo, Kunoichi Mei, Illusionist Ren and Chief Haru call these (Haru after his welcome); the Part III
# chase events on 160 (dockhand), 712 (the decoy) and 300 (Kage) show only on their step.
tr::TALK.merge!({
  :FV_RENZO => { :rows => [
    [:FV_ACADEMY, "quest_state(:SELF) == :available", :offer],
    [:FV_ACADEMY, "quest_active(:SELF)", :spars],
    [:FV_SCROLL, "quest_state(:SELF) == :available", :offer],
    [:FV_SCROLL, "quest_done(:SELF)", :after],
    [:FV_ACADEMY, "quest_done(:SELF)", :after]],
    :idle => "Master Renzo: Welcome to Fernveil Academy, \\PN. Every shinobi who walks under these ferns starts with three spars—Kai, Nori, and Taro." },
  :FV_MEI => { :rows => [
    [:FV_CANOPY, "quest_state(:SELF) == :available", :offer],
    [:FV_CANOPY, "quest_active(:SELF)", :gate],
    [:FV_CANOPY, "quest_done(:SELF)", :after]] },
  :FV_REN => { :rows => [
    [:FV_SHADOWS, "quest_step(:SELF) == :copies and badges >= 13", :copies],
    [:FV_SHADOWS, "quest_done(:SELF)", :after]] },
  :FV_HARU => { :rows => [
    [:FV_SCROLL, "quest_step(:SELF) == :return", :return],
    [:FV_SHADOWS, "quest_state(:SELF) == :available", :offer],
    [:FV_STONE, "quest_state(:SELF) == :available", :offer],
    [:FV_STONE, "quest_state(:SELF) == :locked and quest_done(:FV_SHADOWS) and badges < 16", :waiting],
    [:FV_CROWN, "quest_state(:SELF) == :available", :offer],
    [:FV_CROWN, "quest_active(:SELF)", :duel],
    [:FV_CROWN, "quest_done(:SELF)", :after],
    [:FV_STONE, "quest_done(:SELF)", :after]],
    :idle => "Chief Haru: Use Fernveil as your home on the road, \\PN. Take jobs from Hana, bank your coin with Bram, and stop by Master Renzo's courtyard between Acts." },
  :FV_DOCKHAND => { :rows => [[:FV_SCROLL, "quest_step(:SELF) == :ebbmouth", :ebbmouth]] },
  :FV_KAGE_ROAD => { :rows => [[:FV_SCROLL, "quest_step(:SELF) == :whalebone", :whalebone]] },
  :FV_KAGE_QUAY => { :rows => [[:FV_SCROLL, "quest_step(:SELF) == :quay", :quay]] }
})
