#===============================================================================
# Prismfall Trials - 138 Event Pokemon for Promoted Catalogue & Reboot Sidequests
#===============================================================================
em = Prismfall::EventMons

# 16 Event Pokemon referenced by the promoted Catalogue quests (120_Quests_Catalogue.rb)
em.register(:EL_GERALD,       { :species => :SCATTERBUG, :level => 44, :ability => :COMPOUNDEYES, :kind => :gift, :chapter => 10, :nickname => "Gerald", :map => 682, :where => "Royal Chase", :trigger => "Complete Gerald", :why => "A Fancy-pattern Scatterbug with a four-page personality file." })
em.register(:EL_EVER_BLOOM,   { :species => :FLOETTE,    :level => 46, :ability => :FLOWERVEIL,   :kind => :gift, :chapter => 10, :nickname => "Ever-Bloom", :map => 294, :where => "Heartgarden", :trigger => "Complete What the Bride Tree Hears", :why => "A white Floette grown from the Bride Tree's blossoms." })
em.register(:ZE_DEX_PICHU,    { :species => :PICHU,      :level => 35, :ability => :LIGHTNINGROD, :kind => :gift, :chapter => 6,  :nickname => "Spark", :map => 608, :where => "Lowlight", :trigger => "Complete Ten Years of Light", :why => "Lit the tenement stairs when the grid went out." })
em.register(:ZE_KLEFKI,       { :species => :KLEFKI,     :level => 60, :ability => :PRANKSTER,    :kind => :gift, :chapter => 12, :map => 730, :where => "Cloudstair", :trigger => "Complete Cut Loose", :why => "Keeps every brass mail-pouch key in Skyreach." })
em.register(:NA_GRIMER,       { :species => :GRIMER,     :level => 45, :form => 1, :ability => :POISONTOUCH, :kind => :gift, :chapter => 8, :map => 630, :where => "Mirefen Sump", :trigger => "Complete Clean Water", :why => "Filters Mirefen runoff until the reeds come back." })
em.register(:NA_FALINKS,      { :species => :FALINKS,    :level => 52, :ability => :BATTLEARMOR,  :kind => :gift, :chapter => 9,  :map => 263, :where => "Ironreach Pit", :trigger => "Complete Pit Ringer", :why => "Six tiny shields marching in lockstep." })
em.register(:NA_POLTCHAGEIST, { :species => :POLTCHAGEIST, :level => 68, :ability => :HOSPITALITY, :kind => :gift, :chapter => 16, :map => 830, :where => "Cogsworth Lift", :trigger => "Complete The Lift Strike", :why => "Warms the shift tea kettles for the night crew." })
em.register(:AS_DRUDDIGON,    { :species => :DRUDDIGON,  :level => 50, :ability => :SHEERFORCE,   :kind => :gift, :chapter => 8,  :map => 664, :where => "Cinderhorn Lava Tube", :trigger => "Complete The Lava-Tube Terror", :why => "Only growled because its basking vent was blocked." })
em.register(:AS_AXEW_EGG,     { :species => :AXEW,       :level => 5,  :ability => :MOLDBREAKER,  :kind => :gift, :chapter => 9,  :map => 248, :where => "Cindervault Hatchery", :trigger => "Complete The Egg Run", :why => "Hatched warm beside Brann's forge hearth." })
em.register(:AS_HOUNDOUR,     { :species => :HOUNDOUR,   :level => 50, :ability => :FLASHFIRE,    :kind => :gift, :chapter => 8,  :map => 650, :where => "Ashkaar Road", :trigger => "Complete Ashes Home", :why => "Carried a coal ember all the way home." })
em.register(:AS_NOIBAT,       { :species => :NOIBAT,     :level => 52, :ability => :INFILTRATOR,  :kind => :gift, :chapter => 9,  :map => 240, :where => "Cindervault Belfry", :trigger => "Complete Ashkaar Belfry", :why => "Scared of heights until it heard the forge bell." })
em.register(:OS_TRAPINCH,     { :species => :TRAPINCH,   :level => 40, :ability => :ARENATRAP,    :kind => :gift, :chapter => 7,  :map => 209, :where => "Duneholt", :trigger => "Complete Kevin", :why => "Its name is Kevin and it respects no walls." })
em.register(:OS_STUNFISK,     { :species => :STUNFISK,   :level => 44, :form => 1, :ability => :MIMICRY, :kind => :gift, :chapter => 8, :map => 628, :where => "Ossaria Sinkholes", :trigger => "Complete Something in the Sinkholes", :why => "Flat as a ledger stone." })
em.register(:OS_YAMASK,       { :species => :YAMASK,     :level => 42, :ability => :MUMMY,        :kind => :gift, :chapter => 7,  :map => 610, :where => "Ossaria Caravan Road", :trigger => "Complete Tomb Freight", :why => "Carries the mask of an old Ossarian carter." })
em.register(:OS_CARBINK,      { :species => :CARBINK,    :level => 68, :ability => :STURDY,       :kind => :gift, :chapter => 14, :map => 360, :where => "Cragholm", :trigger => "Complete The Bonewright's Rite", :why => "Hummed in tune with Bastian's deep seam." })
em.register(:AN_INDEEDEE,     { :species => :INDEEDEE,   :level => 64, :ability => :PSYCHICSURGE, :kind => :gift, :chapter => 13, :map => 344, :where => "Lucent Athenaeum", :trigger => "Complete Better Marks", :why => "Organises quiet reading desks in Antumbra." })

# 4 New Reboot Pokédex-Lore Event Pokémon (story/16_SIDEQUESTS_AND_BONDS.md)
em.register(:PD_MANKEY,       { :species => :MANKEY,     :level => 14, :ability => :DEFIANT,      :kind => :gift, :chapter => 1, :badges => 2, :map => 521, :where => "Hale's Bramble", :trigger => "Complete Orchard Troop", :why => "Calmed down after a fresh Pecha Berry and Kaito's breathing stance." })
em.register(:PD_SNOM,         { :species => :SNOM,       :level => 26, :ability => :ICESCALES,    :kind => :gift, :chapter => 3, :badges => 2, :map => 524, :where => "Gossamer Wood", :trigger => "Complete Frost-Dew Cluster", :why => "Grew shimmering crystalline spikes from Glasswood frost." })
em.register(:PD_WAILMER,      { :species => :WAILMER,    :level => 32, :ability => :WATERVEIL,    :kind => :gift, :chapter => 4, :badges => 3, :map => 160, :where => "Ebbmouth Harbour", :trigger => "Complete The Stalled Pod", :why => "Bounced three feet into the air once the Ebb sluice opened." })
em.register(:PD_GALAR_YAMASK, { :species => :YAMASK,     :level => 44, :form => 1, :ability => :WANDERINGSPIRIT, :kind => :gift, :chapter => 7, :badges => 5, :map => 200, :where => "Duneholt Ruins", :trigger => "Complete The Painted Slab", :why => "Bound to a mended Duneholt fresco." })

# 15 Multi-Bar Post-Game Tier 2 & Tier 3 Legendary Bosses (:catch => :last_bar, unlocked after S160)
pg_legend = lambda do |id, species, level, field, where, quest, intro, bars = nil|
  bars ||= { :CASUAL => 2, :STANDARD => 2, :HARD => 3, :default => 2 }
  em.register(id, {
    :species => species, :level => level, :kind => :boss, :field => field,
    :boss => { :bars => bars, :catch => :last_bar, :intro => intro },
    :on_ko => :retry, :where => where, :chapter => 22, :quest => quest
  })
end

# T2-1: Eleven Bleed Rifts (PG_UBS)
pg_legend.call(:PG_NIHILEGO, :NIHILEGO, 92, :BLEED, "Gravenmoor Rift Core", :PG_UBS,
               "Glass-pale tendrils drift out of the open Bleed wound — Nihilego emerges!")
pg_legend.call(:PG_POIPOLE, :POIPOLE, 92, :BLEED, "The Eleventh Bleed Rift", :PG_UBS,
               "A curious, ink-splashing Ultra Beast peers out from the last mending rift!")

# T2-2: Guardians of the Shardfall (PG_TAPUS)
pg_legend.call(:PG_TAPUKOKO, :TAPUKOKO, 92, :NEON_GRID, "Shardfall East Monolith", :PG_TAPUS,
               "Thunder splits the quarantine reef — Tapu Koko answers the call!")
pg_legend.call(:PG_TAPULELE, :TAPULELE, 92, :MINDSCAPE, "Shardfall North Monolith", :PG_TAPUS,
               "Luminous scales scatter across the cliffs — Tapu Lele descends!")
pg_legend.call(:PG_TAPUBULU, :TAPUBULU, 92, :FLOWER_GARDEN, "Shardfall South Monolith", :PG_TAPUS,
               "A low wooden bell tolls across the grove — Tapu Bulu stamps the earth!")
pg_legend.call(:PG_TAPUFINI, :TAPUFINI, 92, :WATER_SURFACE, "Shardfall West Monolith", :PG_TAPUS,
               "Silver sea-mist curls over the tide pools — Tapu Fini rises!")

# T2-3: Four Cursed Stakes of Aurelius (PG_RUIN_QUARTET)
pg_legend.call(:PG_WOCHIEN, :WOCHIEN, 93, :SILKWOOD, "Elowen Ruin Shrine", :PG_RUIN_QUARTET,
               "Ancient bamboo tablets clatter together — Wo-Chien uncoils!")
pg_legend.call(:PG_CHIENPAO, :CHIENPAO, 93, :FROZEN_LAKE, "Isenmar Ruin Shrine", :PG_RUIN_QUARTET,
               "A fractured glacier fang flashes white — Chien-Pao leaps from the snow!")
pg_legend.call(:PG_TINGLU, :TINGLU, 93, :DESERT, "Ossaria Ruin Shrine", :PG_RUIN_QUARTET,
               "A bronze vessel groans under shifting dunes — Ting-Lu wakes!")
pg_legend.call(:PG_CHIYU, :CHIYU, 93, :VOLCANIC, "Ashkaar Ruin Shrine", :PG_RUIN_QUARTET,
               "Four lacquered beads ignite into blue fire — Chi-Yu darts from the caldera!")

# T2-4: Prism Echoes (PG_PARADOX)
pg_legend.call(:PG_WALKINGWAKE, :WALKINGWAKE, 94, :WATER_SURFACE, "Shardfall Deep Crater (Past Echo)", :PG_PARADOX,
               "A primordial roar shakes the tidal crater — Walking Wake steps onto the water!")
pg_legend.call(:PG_IRONLEAVES, :IRONLEAVES, 94, :NEON_GRID, "Shardfall Deep Crater (Future Echo)", :PG_PARADOX,
               "Luminous plasma blades hum to life — Iron Leaves locks onto your stance!")

# T3-5: Echoes of Distant Worlds (PG_BOX_LEGENDS)
pg_legend.call(:PG_DIALGA, :DIALGA, 98, :CRYSTAL_CAVERN, "Creation Anomaly (Temporal Rift)", :PG_BOX_LEGENDS,
               "The cavern clocks stop dead — Dialga steps through a seam in time!",
               { :CASUAL => 2, :STANDARD => 3, :HARD => 4, :default => 3 })
pg_legend.call(:PG_PALKIA, :PALKIA, 98, :WATER_SURFACE, "Creation Anomaly (Spatial Rift)", :PG_BOX_LEGENDS,
               "The horizon folds inward — Palkia tears open the space above the tide!",
               { :CASUAL => 2, :STANDARD => 3, :HARD => 4, :default => 3 })
pg_legend.call(:PG_NECROZMA, :NECROZMA, 98, :PRISM_ARENA, "Light Anomaly (Prism Rift)", :PG_BOX_LEGENDS,
               "Hungry prism light swallows the altar — Necrozma descends!",
               { :CASUAL => 2, :STANDARD => 3, :HARD => 4, :default => 3 })
