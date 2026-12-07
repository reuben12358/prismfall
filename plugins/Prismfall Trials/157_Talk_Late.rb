#===============================================================================
# Prismfall Trials - 157 Talk rows for the later quests on Gemini's maps (123_Quests_Late.rb)
#-------------------------------------------------------------------------------
# Same rules as 150. Gemini's events call these keys themselves and keep their own lines for when no row runs:
#   743 the Antumbra Threshold: "Man with Inverted Umbrella" (AN_UMBRELLA: wired, every row runs)
#   380 Gravenmoor: the Synod lantern-priest (AN_GIMMIGHOUL_COINS) and 440 Gloaming: the Abbess of the Twilight
#       Cloister (ABBESS). Both quests are still stubs (120), so the keys have no rows yet:
#       pf_trial_ready? is false and the priest and the Abbess say Gemini's lines until the quests are wired.
#===============================================================================
Prismfall::Trials::TALK.merge!({
  :AN_UMBRELLA => { :rows => [
    [:AN_UMBRELLA, "quest_state(:SELF) == :available", :offer],
    [:AN_UMBRELLA, "quest_active(:SELF)", :fix],
    [:AN_UMBRELLA, "quest_done(:SELF)", :after]],
    :idle => "Man with Umbrella: My umbrella keeps the rain IN. I tried holding it upside down. That kept the rain UP!" },
  :AN_GIMMIGHOUL_COINS => { :rows => [] },   # rows come with the quest (still a stub in 120)
  :ABBESS => { :rows => [] }                 # EL_TWILIGHT_CLOISTER: the same
})
