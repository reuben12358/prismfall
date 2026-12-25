#===============================================================================
# Prismfall Trials - 120 Quest catalogue, Chapters 5+ (designed; :stub => true)
#-------------------------------------------------------------------------------
# Registered so boards, the quest log, the validator and the generated doc all
# see them. Stubs stay off boards in normal play (SHOW_STUBS_IN_DEBUG shows them
# in debug). To wire one: write its :scenes, place its events, drop :stub.
# Chapters follow story/00_OVERVIEW (Ch5 Lumen ... Ch19 Wyrmrest, Ch20-21 Festival);
# a chapter N town is reached holding about N-2 badges. Map IDs per WORLD.md §2.
#===============================================================================
tr = Prismfall::Trials
stub = lambda { |id, h| tr.quest(id, h.merge(:stub => true, :board => h.fetch(:board, true))) }
# 2026-12-26: every quest below is hand-built in a later file (116, 123a-c, 124 ...), and tr.quest replaces an entry whole,
# so what was written here (the first drafts: givers, levels, design notes from the old story, with Valen, Kestrel and
# Morwen in them) never ran and only turned up in searches. Each stub is down to its id, Trial and title. They stay
# because the order of this file is the order the boards and design/TRIALS_QUESTS.md list the quests in. The drafts are
# in git (before this commit).

#===============================================================================
# ELOWEN - The Quiet Way (later)
#===============================================================================
# EL_SHELLY ("Someone Apologising to Bugs") is wired since 2026-11-21: 116_Quests_Early.rb.
stub.call(:EL_GERALD, { :trial => :ELOWEN, :title => "Gerald" })
stub.call(:EL_ROOTWARD_WAKE, { :trial => :ELOWEN, :title => "The Rootward Wake" })
stub.call(:EL_EVER_BLOOM, { :trial => :ELOWEN, :title => "What the Bride Tree Hears" })
stub.call(:EL_TWILIGHT_CLOISTER, { :trial => :ELOWEN, :title => "The Twilight Cloister" })

#===============================================================================
# ISENMAR - The Tally (later)
#===============================================================================
stub.call(:IS_WHITE_STAG, { :trial => :ISENMAR, :title => "The White Stag" })
stub.call(:IS_HARPOON_RITE, { :trial => :ISENMAR, :title => "The Harpoon Rite" })
stub.call(:IS_ELEVEN_YEARS, { :trial => :ISENMAR, :title => "Eleven Years at One Hole" })
stub.call(:IS_SINKING_QUARTER, { :trial => :ISENMAR, :title => "The Sinking Quarter" })
stub.call(:IS_SAGA_OF_THE_ICE, { :trial => :ISENMAR, :title => "The Saga of the Glass Dunes" })

#===============================================================================
# ZENITH - The Prize Exchange (later)
#===============================================================================
# ZE_CUSTOMER_SUPPORT is wired since 2026-11-21: 116_Quests_Early.rb.
# ZE_FIZZBOLT is wired since 2026-11-21: 116_Quests_Early.rb.
stub.call(:ZE_LOWLIGHT_LAMPS, { :trial => :ZENITH, :title => "Ten Years of Light" })
stub.call(:ZE_ROTOM_RECALL, { :trial => :ZENITH, :title => "Product Recall" })
stub.call(:ZE_COURIER, { :trial => :ZENITH, :title => "Cut Loose" })
stub.call(:ZE_LAUREATE, { :trial => :ZENITH, :title => "The Laureate's Prize" })

#===============================================================================
# NADIR - The Gutter Book
#===============================================================================
stub.call(:NA_CLEAN_WATER, { :trial => :NADIR, :title => "Clean Water" })
stub.call(:NA_NOODLE_SCORE, { :trial => :NADIR, :title => "A Five Out of Ten" })
stub.call(:NA_PIT_RINGER, { :trial => :NADIR, :title => "Pit Ringer" })
stub.call(:NA_LIFT_STRIKE, { :trial => :NADIR, :title => "The Lift Strike" })
stub.call(:NA_LAMPLIGHTER_KIDS, { :trial => :NADIR, :title => "Lamplighter Kids" })
stub.call(:NA_SWEETROT, { :trial => :NADIR, :title => "Sweetrot" })
stub.call(:NA_GARRET, { :trial => :NADIR, :title => "Two Lucarios" })

#===============================================================================
# ASHKAAR - The Trial by Flames (the Crucible, Cindervault)
#===============================================================================
stub.call(:AS_SEVEN_BOUTS, { :trial => :ASHKAAR, :title => "Seven Bouts" })
stub.call(:AS_DRUDDIGON, { :trial => :ASHKAAR, :title => "The Lava-Tube Terror" })
stub.call(:AS_ADEQUATE_SWORDS, { :trial => :ASHKAAR, :title => "Adequate Swords" })
stub.call(:AS_AFRAID_OF_HEIGHTS, { :trial => :ASHKAAR, :title => "Afraid of Heights" })
stub.call(:AS_ASHES, { :trial => :ASHKAAR, :title => "Ashes Home" })
stub.call(:AS_EGG_RUN, { :trial => :ASHKAAR, :title => "The Egg Run" })
stub.call(:AS_TRIAL_OF_TRUTH, { :trial => :ASHKAAR, :title => "The Trial of Truth" })
stub.call(:AS_DRAGONSWORN, { :trial => :ASHKAAR, :title => "Dragonsworn" })

#===============================================================================
# OSSARIA - The Rolls of Unearthing
#===============================================================================
stub.call(:OS_KEVIN, { :trial => :OSSARIA, :title => "Kevin" })
stub.call(:OS_RIDDLE_CARAVAN, { :trial => :OSSARIA, :title => "The Riddle Trader" })
stub.call(:OS_TOMB_FREIGHT, { :trial => :OSSARIA, :title => "Tomb Freight" })
stub.call(:OS_SINKFIELD, { :trial => :OSSARIA, :title => "Something in the Sinkholes" })
stub.call(:OS_UNQUIET_ELECTOR, { :trial => :OSSARIA, :title => "The Unquiet Elector" })
stub.call(:OS_UNOWN_MURALS, { :trial => :OSSARIA, :title => "The Mural Gallery's Missing Letter" })
stub.call(:OS_UNDERSANDS, { :trial => :OSSARIA, :title => "Where the Well Went" })
stub.call(:OS_BONEWRIGHT, { :trial => :OSSARIA, :title => "The Bonewright's Rite" })

#===============================================================================
# ANTUMBRA - The Rite of Reflection
#===============================================================================
stub.call(:AN_OTHER_HALF, { :trial => :ANTUMBRA, :title => "Your Other Half" })
stub.call(:AN_STUDENT, { :trial => :ANTUMBRA, :title => "Better Marks" })
stub.call(:AN_GIMMIGHOUL_COINS, { :trial => :ANTUMBRA, :title => "Nine Hundred and Ninety-Nine" })
stub.call(:AN_ECHO_HALL, { :trial => :ANTUMBRA, :title => "The Echo That Answers First" })
stub.call(:AN_SHADOWS_UP, { :trial => :ANTUMBRA, :title => "Shadows Fall Upward" })
stub.call(:AN_BEHIND_THE_GLASS, { :trial => :ANTUMBRA, :title => "Behind the Glass" })
stub.call(:AN_SHIV, { :trial => :ANTUMBRA, :title => "Dreamwalker" })

#===============================================================================
# CROWNHAVEN - The Hall of Petitions
#===============================================================================
stub.call(:CR_EIGHTEEN_SHRINES, { :trial => :CROWNHAVEN, :title => "Eighteen Shrines" })
stub.call(:CR_LOST_PROPERTY, { :trial => :CROWNHAVEN, :title => "Lost Property" })
stub.call(:CR_DELEGATION_DISPUTE, { :trial => :CROWNHAVEN, :title => "The Pavilion Line" })
stub.call(:CR_MASQUE_INVITES, { :trial => :CROWNHAVEN, :title => "Invitations to the Masque" })
stub.call(:CR_HOLLIS_LEDGER, { :trial => :CROWNHAVEN, :title => "The Chancellor's Other Ledger" })
stub.call(:CR_VALENS_ERRAND, { :trial => :CROWNHAVEN, :title => "An Old Man's Errand" })
stub.call(:CR_ACCORD_CHAMPIONS, { :trial => :CROWNHAVEN, :title => "Hand of the Accord" })
stub.call(:CR_LIN, { :trial => :CROWNHAVEN, :title => "The Meteor Champion" })
