#===============================================================================
# Prismfall Trials - 139 Open Mats: the dojo mentors' catch-up training (2026-12-14)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-14: "make the acts end at the divide by 5 level cap instead, the reason I say this is because I want
# a trainer inside each of the dojo's who will bring each pokemon up to the previous level cap for you for free if you
# complete a sidequest post act 1".
#
# The trainer is Mentor Tove on the Kaito Proving Dojo floor (the dojo every city's Pokémon Center Envoy opens:
# Prismfall Core 044_KaitoDojos.rb); her code is Core 044b_DojoMentor.rb, which starts, steps and completes this quest.
# Once it is done, any dojo's mentor raises every party Pokémon below the last finished act's cap (40, 55, 70, 85,
# 90; 95 after the Champion) to that cap, free, as a real level-up (moves learned on the way, evolution checked).
# Lines are functional; the Creative Director is welcome to rewrite them (here and in 044b).
#===============================================================================
Prismfall::Trials.quest(:SQ_OPEN_MATS, {
  :trial => :NADIR, :title => "Open Mats", :giver => "Mentor Tove", :map => 111,
  :where => "any Kaito Proving Dojo (its Envoy waits in each city's Pokémon Center)",
  :rank => 1, :points => 2, :rec_level => 44, :chapter => 6, :unlock => "badges >= 4", :board => false,
  :tags => [:battle, :service],
  :summary => "Kaito's dojo mentors will train a team up to the level its last act ended at, free, for anyone who has " \
              "held the open mats in three cities.",
  :steps => {
    :spar   => "Win the Sparring Master's Tactical Martial Spar or Full Six-Stance Bout in three different cities' " \
               "Kaito Proving Dojos.",
    :report => "Three cities' mats held. Tell Mentor Tove, in any dojo."
  },
  :reward => { :text => "From now on, any Kaito Proving Dojo's mentor trains your party up to the level cap your last " \
                        "act ended at, free." },
  :design => "Unlocked once Act I is over (four Warden Seals). The spar wins are counted per city (the dojo's origin " \
             "map), so the same city twice counts once. The service never goes past the current cap."
})
