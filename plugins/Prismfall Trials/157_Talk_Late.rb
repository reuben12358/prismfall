#===============================================================================
# Prismfall Trials - 157 Talk rows for the later quests on Gemini's maps (123_Quests_Late.rb)
#-------------------------------------------------------------------------------
# Same rules as 150. Gemini's events call these keys themselves and keep their own lines for when no row runs:
#   743 the Antumbra Threshold: "Man with Inverted Umbrella" (AN_UMBRELLA: wired, every row runs)
#   380 Gravenmoor: the Synod lantern-priest (AN_GIMMIGHOUL_COINS) and 440 Gloaming: the Abbess of the Twilight
#       Cloister (ABBESS). Both quests are now fully wired in 123_Quests_Late.rb with interactive scenes.
#===============================================================================
Prismfall::Trials::TALK.merge!({
  :AN_UMBRELLA => { :rows => [
    [:AN_UMBRELLA, "quest_state(:SELF) == :available", :offer],
    [:AN_UMBRELLA, "quest_active(:SELF)", :fix],
    [:AN_UMBRELLA, "quest_done(:SELF)", :after]],
    :idle => "Man with Umbrella: My umbrella keeps the rain IN. I tried holding it upside down. That kept the rain UP!" },
  :AN_GIMMIGHOUL_COINS => { :rows => [
    [:AN_GIMMIGHOUL_COINS, "quest_state(:SELF) == :available", :offer],
    [:AN_GIMMIGHOUL_COINS, "quest_active(:SELF)", :resolve],
    [:AN_GIMMIGHOUL_COINS, "quest_done(:SELF)", :after]],
    :idle => "Synod Lantern-Priest: Nine gleaming coins in the plate again... come back once you've earned thirteen seals and we'll trace who's tithing." },
  :ABBESS => { :rows => [
    [:EL_TWILIGHT_CLOISTER, "quest_state(:SELF) == :available", :offer],
    [:EL_TWILIGHT_CLOISTER, "quest_active(:SELF)", :resolve],
    [:EL_TWILIGHT_CLOISTER, "quest_done(:SELF)", :after]],
    :idle => "Abbess of the Cloister: The seven dusk-chapels await those who have walked sixteen paths across Velmora." }
})
