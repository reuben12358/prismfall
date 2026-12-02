#===============================================================================
# Prismfall Trials - 135 Event Pokemon for the Rimeholt quests (122_Quests_Rimeholt.rb)
#-------------------------------------------------------------------------------
# Loads after 131 and 134, so the registrations below replace their stubs:
#   IS_TATSUGIRI, IS_CETODDLE   the Chapter 11 rewards (131 had them as stubs; same data, wired)
#   IS_OLD_BULL                 the Harpoon Rite's Old Bull: a bar boss that is never caught
#   PG_KYOGRE / GROUDON / RAYQUAZA   T3-1's legends (134's rows, no longer stubs)
#   PG_GLASTRIER / SPECTRIER / CALYREX   T2-5's legends (new; Gemini's Part B.3 table: Lv 93)
# Post-game legends follow 134: bar bosses caught on their last bar, fought again if they win.
#===============================================================================
em = Prismfall::EventMons

em.register(:IS_TATSUGIRI, { :species => :TATSUGIRI, :form => 1, :level => 48, :ability => :COMMANDER, :kind => :gift, :chapter => 11,
  :nature => :MODEST, :ivs => 25, :moves => [:MUDDYWATER, :DRAGONPULSE, :ICYWIND, :NASTYPLOT],
  :obtain_text => "Old Torstein's ice-hole",
  :map => 300, :where => "the ice-fishing flats, Rimeholt", :quest => :IS_ELEVEN_YEARS, :trigger => "Land the bite Torstein waited eleven years for",
  :why => "Dragon/Water with Commander for doubles" })
em.register(:IS_CETODDLE, { :species => :CETODDLE, :level => 46, :ability => :THICKFAT, :kind => :gift, :chapter => 11,
  :nature => :ADAMANT, :ivs => 25, :moves => [:ICESHARD, :ICICLECRASH, :BODYSLAM, :YAWN],
  :obtain_text => "the Old Bull's calf",
  :map => 300, :where => "Lake Rime", :quest => :IS_HARPOON_RITE, :trigger => "Stand your ground against the Old Bull",
  :why => "Thick Fat Ice type with Ice Shard; a calf of the Old Bull" })

em.register(:IS_OLD_BULL, {
  :species => :CETITAN, :level => 52, :ability => :THICKFAT, :nature => :ADAMANT, :ivs => 31, :nickname => "the Old Bull",
  :moves => [:ICICLECRASH, :LIQUIDATION, :BODYSLAM, :YAWN],
  :kind => :boss, :field => :FROZEN_LAKE, :catchable => false,
  :boss => { :bars => { :CASUAL => 2, :STANDARD => 3, :HARD => 3, :default => 3 },
             :stat_mults => { :HP => 1.2, :DEFENSE => 1.1 },
             :intro => "The Old Bull heaves up out of the hole and looks at you!",
             :breaks => { 1 => { :message => "{1} rears up and comes down on the ice!",
                                 :field => :WATER_SURFACE, :field_message => "The ice round the hole broke into open water!" },
                          2 => { :message => "{1} blows a plume of freezing spray!", :stats => { :ATTACK => 1 } } } },
  :map => 300, :where => "the ice-hole by Tower Two, Rimeholt (at dusk)", :chapter => 11,
  :quest => :IS_HARPOON_RITE, :trigger => "Stand your ground: beat the Old Bull; it is never caught",
  :why => "The rite's boss: nobody harpoons it. Its calf (IS_CETODDLE) joins you after." })

#--- Post-game legends (S160; Core 027_LegendaryGate.rb keeps balls off them before it) ---------------
legend = lambda do |id, species, level, field, where, quest, extra = {}|
  boss = { :bars => { :CASUAL => 2, :STANDARD => 3, :HARD => 4, :default => 3 }, :catch => :last_bar }
  boss = boss.merge(extra.delete(:boss) || {})
  em.register(id, { :species => species, :level => level, :kind => :boss, :field => field, :boss => boss,
                    :on_ko => :retry, :where => where, :chapter => 22, :quest => quest }.merge(extra))
end
legend.call(:PG_KYOGRE, :KYOGRE, 95, :WATER_SURFACE, "the Vault Depths under Whalebone Keep (318): Anja", :PG_WEATHER_TRIO,
            :boss => { :intro => "The meltwater stands up. The eye in it is the one from the harbour." })
legend.call(:PG_GROUDON, :GROUDON, 95, :DESERT, "the Duneholt Undersands (783): Sahar", :PG_WEATHER_TRIO,
            :boss => { :intro => "The sand turns red, and then it turns over." })
legend.call(:PG_RAYQUAZA, :RAYQUAZA, 98, :STORMFRONT, "the Skyreach summit", :PG_WEATHER_TRIO,
            :boss => { :intro => "It came down to see who woke the other two." })
two = { :CASUAL => 2, :STANDARD => 2, :HARD => 3, :default => 2 }
legend.call(:PG_GLASTRIER, :GLASTRIER, 93, :FROZEN_LAKE, "the Hoarwood (701): Anja's half of the song", :PG_CALYREX,
            :boss => { :bars => two, :intro => "The white steed breathes, and the snow under it turns to ice." })
legend.call(:PG_SPECTRIER, :SPECTRIER, 93, :HOLLOW_CATHEDRAL, "the Obsidian Barrows (760): Ysolde's half", :PG_CALYREX,
            :boss => { :bars => two, :intro => "The black steed doesn't touch the ground. Its mane is cold fire." })
legend.call(:PG_CALYREX, :CALYREX, 93, :MEADOW, "the Hoarwood's old harvest field (701)", :PG_CALYREX,
            :boss => { :bars => two, :intro => "The small king opens his eyes. He remembers a harvest." })
