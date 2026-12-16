#===============================================================================
# Prismfall Trials - 138 Event Pokemon for Promoted Catalogue & Reboot Sidequests
#===============================================================================
em = Prismfall::EventMons

# Un-stub all 20 rich Event Pokemon already crafted in 131_EventMons_Later.rb
# (preserving Volt Tackle Pichu, Boss Falinks/Druddigon/Stunfisk, White Floette, Kevin Carbink, etc.)
[
  :ZE_DEX_PICHU, :ZE_KLEFKI, :NA_GRIMER, :NA_FALINKS, :NA_POLTCHAGEIST,
  :AS_DRUDDIGON, :AS_NOIBAT, :AS_HOUNDOUR, :AS_AXEW_EGG,
  :OS_CARBINK, :OS_TRAPINCH, :OS_STUNFISK, :OS_YAMASK,
  :EL_GERALD, :EL_EVER_BLOOM, :IS_WHITE_STAG, :IS_CETODDLE, :IS_TATSUGIRI,
  :AN_INDEEDEE, :AN_HATENNA
].each do |id|
  d = em.get(id)
  next if !d
  copy = d.dup
  copy.delete(:id)
  copy[:stub] = false
  em.register(id, copy)
end

# Extra quest battle encounters for hand-crafted Catalogue trials
em.register(:NA_SUMP_SABLEYE, {
  :species => :SABLEYE, :level => 40, :ability => :PRANKSTER, :kind => :battle, :chapter => 9,
  :moves => [:SHADOWCLAW, :KNOCKOFF, :POWERGEM, :CONFUSERAY], :field => :DARK_CRYSTAL,
  :can_run => true, :catchable => false,   # A-band: Act IV (12 seals) has it wild in the Brinecut Mine
  :map => 260, :where => "Ironreach Flooded Sumps", :quest => :NA_LAMPLIGHTER_KIDS,
  :intro => "Two jewel-bright eyes blink from atop the glitter pile — a territorial Sableye lunges!",
  :why => "Guards its gem hoard in the flooded shafts"
})
em.register(:AS_BOSS_HAXORUS, {
  :species => :HAXORUS, :level => 83, :ability => :MOLDBREAKER, :kind => :boss, :chapter => 19,
  :nature => :JOLLY, :ivs => 28, :moves => [:OUTRAGE, :EARTHQUAKE, :IRONTAIL, :DRAGONDANCE],
  :field => :DRAGONS_DEN,
  :boss => {
    :bars => { :CASUAL => 1, :STANDARD => 2, :HARD => 3, :default => 2 },
    :catch => false,
    :stat_mults => { :HP => 1.25, :ATTACK => 1.15 },
    :intro => "Legate Kosk's battle-scarred Haxorus steps onto the ash circle, axes ringing!",
    :breaks => {
      1 => { :message => "Haxorus slams its tail into the basalt — the legionnaires roar!", :stats => { :ATTACK => 1, :SPEED => 1 },
             :proc => Prismfall::Trials::BossMoments::WHETSTONE }
    }
  },
  :map => 460, :where => "Wyrmrest Proving Ground", :quest => :AS_DRAGONSWORN,
  :why => "The Legate's veteran proving-ground dragon for Ashkaar's final trial"
})

# 4 New Reboot Pokédex-Lore Event Pokémon (story/16_SIDEQUESTS_AND_BONDS.md)
em.register(:PD_MANKEY,       { :species => :MANKEY,     :level => 14, :ability => :DEFIANT,      :kind => :gift, :chapter => 1, :badges => 8, :map => 521, :where => "Hale's Bramble", :trigger => "Complete Orchard Troop", :why => "Calmed down after a fresh Pecha Berry and Kaito's breathing stance." })
em.register(:PD_SNOM,         { :species => :SNOM,       :level => 26, :ability => :ICESCALES,    :kind => :gift, :chapter => 3, :badges => 1, :map => 524, :where => "Gossamer Wood", :trigger => "Complete Frost-Dew Cluster", :why => "Grew shimmering crystalline spikes from Glasswood frost." })
em.register(:PD_WAILMER,      { :species => :WAILMER,    :level => 32, :ability => :WATERVEIL,    :kind => :gift, :chapter => 4, :badges => 2, :map => 160, :where => "Ebbmouth Harbour", :trigger => "Complete The Stalled Pod", :why => "Bounced three feet into the air once the Ebb sluice opened." })
em.register(:PD_GALAR_YAMASK, { :species => :YAMASK,     :level => 44, :form => 1, :ability => :WANDERINGSPIRIT, :kind => :gift, :chapter => 7, :badges => 8, :map => 200, :where => "Duneholt Ruins", :trigger => "Complete The Painted Slab", :why => "Bound to a mended Duneholt fresco." })

# 15 Multi-Bar Post-Game Tier 2 & Tier 3 Legendary Bosses (:catch => :last_bar, unlocked after S160)
pg_legend = lambda do |id, species, level, field, where, quest, intro, bars = nil, extra = {}|
  bars ||= { :CASUAL => 2, :STANDARD => 2, :HARD => 3, :default => 2 }
  em.register(id, {
    :species => species, :level => level, :kind => :boss, :field => field,
    :boss => { :bars => bars, :catch => :last_bar, :intro => intro },
    :on_ko => :retry, :where => where, :chapter => 22, :quest => quest
  }.merge(extra))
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
t3_bars = { :CASUAL => 2, :STANDARD => 3, :HARD => 4, :default => 3 }
pg_legend.call(:PG_DIALGA, :DIALGA, 98, :CRYSTAL_CAVERN, "Creation Anomaly (Temporal Rift)", :PG_BOX_LEGENDS,
               "The cavern clocks stop dead — Dialga steps through a seam in time!", t3_bars)
pg_legend.call(:PG_PALKIA, :PALKIA, 98, :WATER_SURFACE, "Creation Anomaly (Spatial Rift)", :PG_BOX_LEGENDS,
               "The horizon folds inward — Palkia tears open the space above the tide!", t3_bars)
pg_legend.call(:PG_NECROZMA, :NECROZMA, 98, :PRISM_ARENA, "Light Anomaly (Prism Rift)", :PG_BOX_LEGENDS,
               "Hungry prism light swallows the altar — Necrozma descends!", t3_bars)

# Promote the final 6 Tier-3 story-legend rematches from 134_EventMons_Postgame.rb (no longer stubs)
pg_legend.call(:PG_ZEKROM, :ZEKROM, 95, :STORMFRONT, "the Stormwatch Spire roof (746): Rook", :PG_TAO_TRIO,
               "Blue lightning coils around the spire lightning-rods — Zekrom descends to test your ideals!", t3_bars)
pg_legend.call(:PG_RESHIRAM, :RESHIRAM, 95, :DRAGONS_DEN, "the Wyrmscar depths: Sigrun tests you first", :PG_TAO_TRIO,
               "White flames flare across the basalt hall — Reshiram spreads its wings to weigh your truth!", t3_bars)
pg_legend.call(:PG_KYUREM, :KYUREM, 98, :FROZEN_LAKE, "the Frostfang core", :PG_TAO_TRIO,
               "Rime creeps across the dark glacier core — the husk of two dragons turns its golden eyes on you!", t3_bars)
pg_legend.call(:PG_GIRATINA, :GIRATINA, 98, :INVERSE, "the Distortion Core (910)", :PG_GIRATINA,
               "Gravity tips sideways inside the Grave Glass — Giratina Origin uncoils across the last wound!",
               t3_bars, { :form => 1, :item => :GRISEOUSCORE })
pg_legend.call(:PG_ZYGARDE, :ZYGARDE, 98, :PRISM_ARENA, "Valen's memorial (Crownhaven)", :PG_ZYGARDE,
               "Green light pours from every corner of Velmora onto Valen's plinth — Zygarde Complete stands before you!",
               t3_bars, { :form => 2, :ability => :POWERCONSTRUCT })
pg_legend.call(:PG_ARCEUS, :ARCEUS, 100, :PRISM_ARENA, "the Prism Arena, on the Ring where Valen held it", :PG_ARCEUS,
               "Eighteen empty pylons ring out as one chord — Arceus descends onto the Prism Arena without a single chain!",
               { :CASUAL => 3, :STANDARD => 4, :HARD => 4, :default => 4 })

