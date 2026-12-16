#===============================================================================
# Prismfall Trials - 136 Event Pokemon of Chapter 15 "The Hollow Cathedral" (story/34_SCRIPT_CH15.md, Density)
#-------------------------------------------------------------------------------
# The map events are mapgen/layouts/story_ch15.py:
#   CH15_SLEDGE       Frigibax "Sledge", the sled-runners' gift at the Rimed Sands trench-head (920)
#   CH15_SINISTEA     Sinistea, Antique form, the warm cup in Vane Hall's music room (383)
#   CH15_SIX_OCLOCK   Bronzong "Six O'Clock", the Bell of AF 211 in the Barrow Sanctum (805), at six in the evening
#===============================================================================
em = Prismfall::EventMons

em.register(:CH15_SLEDGE, { :species => :FRIGIBAX, :level => 35, :ability => :THERMALEXCHANGE, :kind => :gift, :chapter => 15,
  :floor => 16, :badges => 16,   # Baxcalibur is S (Act V): promised on the Rimed Sands, it comes with the 16th seal
  :promise => "Sled-runner: Not today, mind. It's sulking about the glacier. I'll put it on a sledge to you when it stops.",
  :arrives => "A sledge-crate from the Skaldfast convoy. The note: \"Stopped sulking. Started pulling at the door. Yours.\" " \
              "Sledge climbs out and glares at the weather.",
  :nickname => "Sledge", :nature => :ADAMANT, :ivs => 25, :moves => [:ICICLESPEAR, :DRAGONCLAW, :BITE, :FOCUSENERGY],
  :obtain_text => "the Skaldfast convoy",
  :map => 920, :where => "the Rimed Sands trench-head", :trigger => "Walk Marisol's sledges through the Steamline (:war_convoy relief or arms)",
  :why => "Isenmar's one dragon: it hates the cold, it hates dragons, and it pulled a sledge here out of spite" })
em.register(:CH15_SINISTEA, { :species => :SINISTEA, :form => 1, :level => 64, :ability => :CURSEDBODY, :kind => :battle, :chapter => 15,
  :field => :HOLLOW_CATHEDRAL, :can_run => true, :catchable => true,
  :map => 383, :where => "Vane Hall's music room", :trigger => "Lift the one warm cup of the tea service (V.H. AF 211)",
  :why => "The Antique form: the authenticity mark is the house's own" })
em.register(:CH15_SIX_OCLOCK, { :species => :BRONZONG, :level => 66, :ability => :HEAVYMETAL, :kind => :battle, :chapter => 15,
  :nickname => "Six O'Clock", :field => :HOLLOW_CATHEDRAL, :can_run => true, :catchable => true,
  :map => 805, :where => "the Barrow Sanctum", :trigger => "Ring the Bell of AF 211 at six o'clock",
  :why => "Aldous, AF 211: \"every evening at six\"" })
em.register(:AN_TITHING_GIMMIGHOUL, { :species => :GIMMIGHOUL, :form => 0, :level => 64, :ability => :RATTLED, :kind => :battle, :chapter => 15,
  :item => :RELICGOLD, :ivs => 24, :moves => [:SHADOWBALL, :POWERGEM, :NASTYPLOT, :CONFUSERAY],
  :field => :HOLLOW_CATHEDRAL, :can_run => true, :catchable => true,
  :map => 380, :where => "the Gravenmoor Synod reliquary", :trigger => "Follow the nine-coin tithe trail behind the lantern-shrine (AN_GIMMIGHOUL_COINS)",
  :why => "The Chest Form Gimmighoul that has been leaving tidy stacks of nine coins in the Gravenmoor collection plates" })
