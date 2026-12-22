#===============================================================================
# Prismfall Trials - 125 Ruin Route Exclusive Sabotage Contracts (P3 Sprint 2)
#-------------------------------------------------------------------------------
# Six Ruin-exclusive contracts available ONLY during Altered Act IV (S194),
# Full Act V Ruin Route (S193), and Ruin Post-Game (S265) — replacing locked
# Main-route companion bond quests, culminating in the Ruin-exclusive Post-Game
# Superboss (:RUIN_CT_VEIL_REMNANT) that stands in for the sealed PG_ARCEUS!
# Automatically wired to TALK[:TRIAL_RUIN_CT_*] by 158_Talk_Reboot_And_Catalogue.rb.
#===============================================================================
tr = Prismfall::Trials

# 1. Ch14 Ossaria (Map 360 Cragholm) — Altered Act IV Sabotage Contract
tr.quest(:RUIN_CT_SEAM_CHARGES, {
  :trial => :OSSARIA, :title => "Ruin Contract: Resonant Wedges", :giver => "Black-Market Broker",
  :map => 360, :where => "Cragholm Deep Seams (Altered Act IV)",
  :points => 4, :rec_level => 77, :chapter => 14, :unlock => "ruin_act4", :tags => [:ruin, :sabotage],
  :summary => "A fixer pays well to loosen the lift-shaft anchors before Bastian's miners notice.",
  :steps => { :accept => "Take the Resonant Wedges from the Cragholm Broker.",
              :plant  => "Drive the Resonant Wedges into the Deep-Seam anchors." },
  :reward => { :items => [[:ASSAULTVEST, 1]], :money => 15000 },
  :scenes => {
    :offer => [
      "Broker: Quiet, traveler. My buyer wants the lower lift cables slack by nightfall. Interested?",
      { :accept => true },
      { :step => :plant },
      "Broker: Four Resonant Wedges. Snap them onto the winches — clean, quiet, no witnesses."
    ],
    :resolve => [
      "You slot the Resonant Wedges into Cragholm's lift winches. A low metallic groan rolls down the chasm.",
      "Broker: Clean work. Take the Vest and the coin — Ossaria's veins are wide open now.",
      { :complete => true }
    ],
    :after => [
      "Broker: The lower lift cables are already slack. Bastian won't hear the snap until it's too late."
    ]
  }
})

# 2. Ch15 Antumbra (Map 380 Gravenmoor) — Altered Act IV Sabotage Contract
tr.quest(:RUIN_CT_DEAD_BELLS, {
  :trial => :ANTUMBRA, :title => "Ruin Contract: Silence the Outer Chapels", :giver => "Hollow Whisperer",
  :map => 380, :where => "Gravenmoor Nave Steps (Altered Act IV)",
  :points => 4, :rec_level => 80, :chapter => 15, :unlock => "ruin_act4", :tags => [:ruin, :sabotage, :battle],
  :summary => "Silence the outer Synod bell-wardens so Gravenmoor's Dead Phase spills across the valley.",
  :steps => { :accept => "Accept the Bell-Silencing contract in Gravenmoor.",
              :silence => "Defeat the outer Synod Cantor patrol and crack the chapel clapper." },
  :reward => { :items => [[:WEAKNESSPOLICY, 1], [:DUSKSTONE, 1]], :money => 16000 },
  :scenes => {
    :offer => [
      "Whisperer: Ysolde's cantors still ring the outer chapels at dusk. Break their rhythm and the Veil splits.",
      { :accept => true },
      { :step => :silence }
    ],
    :resolve => [
      { :battle => [:CANTOR, "Sera", 96], :field => :HOLLOW_CATHEDRAL, :lose => ["The Synod patrol drove you back from the belfry."] },
      "The bronze clapper snaps cleanly. A violet shiver rolls across Gravenmoor's gravestones.",
      { :complete => true }
    ],
    :after => [
      "Whisperer: Not a single bell answered the dusk wind. The Dead Phase is ours now."
    ]
  }
})

# 3. Ch16 Zenith/Nadir (Map 400 Cogsworth) — Altered Act IV Sabotage Contract
tr.quest(:RUIN_CT_GRID_LEAK, {
  :trial => :ZENITH, :title => "Ruin Contract: Cross-Wire the Lattice", :giver => "Sump Courier",
  :map => 400, :where => "Cogsworth Back-Alley Conduit (Altered Act IV)",
  :points => 4, :rec_level => 83, :chapter => 16, :unlock => "ruin_act4", :tags => [:ruin, :sabotage, :battle],
  :summary => "Smuggle the Directorate's substation ciphers straight into the Sump Barons' hands.",
  :steps => { :accept => "Take the blank cipher-tape from the Sump Courier.",
              :leak   => "Break through the Directorate guard and copy the Lattice keys." },
  :reward => { :items => [[:CHOICESPECS, 1]], :money => 20000 },
  :scenes => {
    :offer => [
      "Sump Courier: Give us Magnus's substation keys and we'll give the Directorate a night they won't forget.",
      { :accept => true },
      { :step => :leak }
    ],
    :resolve => [
      { :battle => [:MERIDIAN_DIRECTORATE, "Drax", 96], :field => :FACTORY, :lose => ["Directorate security locked down the terminal."] },
      "You copy the Lattice ciphers and drop them down the Sump chute. Sirens begin wailing below Cogsworth.",
      { :complete => true }
    ],
    :after => [
      "Sump Courier: Half the grid is already bleeding sparks into the lower tiers. Worth every coin."
    ]
  }
})

# 4. Ch18 Elowen (Map 440 Gloaming) — Full Act V Ruin Sabotage Contract
tr.quest(:RUIN_CT_MOTH_ASH, {
  :trial => :ELOWEN, :title => "Ruin Contract: Snuff the Dusk Lanterns", :giver => "Ash Broker",
  :map => 440, :where => "Gloaming Shadow Arch (Act V Ruin)",
  :points => 5, :rec_level => 87, :chapter => 18, :unlock => "ruin_route", :tags => [:ruin, :sabotage, :battle],
  :summary => "Snuff the ward-lanterns protecting Gloaming's perimeter so Bleed floods the canopy.",
  :steps => { :accept => "Accept the Dusk Lantern contract in Gloaming.",
              :snuff  => "Break the Thornguard ward patrol." },
  :reward => { :items => [[:CHOICESCARF, 1], [:SILVERPOWDER, 1]], :money => 22000 },
  :scenes => {
    :offer => [
      "Ash Broker: Celestine's ward-lanterns are the only thing keeping the Bleed out of Gloaming's roots.",
      { :accept => true },
      { :step => :snuff }
    ],
    :resolve => [
      { :battle => [:THORNGUARD, "Rowe", 96], :field => :SILKWOOD, :double => true, :lose => ["The Thornguard held the lantern arch."] },
      "One by one, the dusk lanterns die. Gray ash drifts down through Elowen's highest boughs.",
      { :complete => true }
    ],
    :after => [
      "Ash Broker: Every ward-lantern on the perimeter is cold glass. The canopy won't bloom again."
    ]
  }
})

# 5. Ch19 Ashkaar/Isenmar (Map 460 Wyrmrest) — Full Act V Ruin Sabotage Contract
tr.quest(:RUIN_CT_FORGED_DISPATCH, {
  :trial => :ASHKAAR, :title => "Ruin Contract: The Forged Sea-Chart", :giver => "Smuggler Captain",
  :map => 460, :where => "Wyrmrest Wall Cistern (Act V Ruin)",
  :points => 5, :rec_level => 90, :chapter => 19, :unlock => "ruin_route", :tags => [:ruin, :sabotage, :battle],
  :summary => "Plant falsified Isenmar fleet counts in Ashkaar's war tent to guarantee total Dry Tide collision.",
  :steps => { :accept => "Take the forged hydro-chart.",
              :plant  => "Clear the Ashkaar patrol and plant the chart on the war table." },
  :reward => { :items => [[:CHOICEBAND, 1], [:DRAGONGEM, 1]], :money => 25000 },
  :scenes => {
    :offer => [
      "Smuggler: One forged chart on Hrothgar's table and neither army will even hear a truce horn.",
      { :accept => true },
      { :step => :plant }
    ],
    :resolve => [
      { :battle => [:ASHKAAR_OFFICER, "Bram", 96], :field => :VOLCANIC, :lose => ["Ashkaar's vanguard forced you back from the tent."] },
      "The forged chart rests under a bronze weight. By dawn, war-horns roar across the Glass Dunes.",
      { :complete => true }
    ],
    :after => [
      "Smuggler: Hrothgar swallowed the chart whole. Both fleets are already marching into the salt flats."
    ]
  }
})

# 6. Post-Game Ruin Superboss (Map 483 Basilica Close, S265 RUIN_WORLD) — Replaces Sealed PG_ARCEUS!
tr.quest(:RUIN_CT_VEIL_REMNANT, {
  :trial => :CROWNHAVEN, :title => "Ruin Post-Game: The Unimprinted Remnant", :giver => "Your Reflection",
  :map => 483, :where => "Upper Crownhaven Cracked Mirror (Ruin Post-Game)",
  :points => 6, :rec_level => 100, :chapter => 22, :unlock => "switch(160) && switch(265)", :tags => [:ruin, :boss, :legend],
  :summary => "With Arceus's Ring shattered, something colorless still waits inside Crownhaven's cracked mirror.",
  :steps => { :accept => "Step up to the cracked mirror in Ruin Crownhaven.",
              :duel   => "Defeat your Shadow Reflection and Distorted Giratina on an Inverted arena." },
  :reward => { :items => [[:MASTERBALL, 1], [:ABILITYPATCH, 2]], :money => 50000 },
  :scenes => {
    :offer => [
      [:REFLECTION, :neutral, "Arceus's Convergence is sealed forever — you broke the Ring yourself. Only the mirror remembers what you paid."],
      [:REFLECTION, :happy, "Care to test your Zero-Light world against the ghost that walked beside you from Ferrow's Landing?"],
      { :accept => true },
      { :step => :duel }
    ],
    :resolve => [
      { :script => proc { |_ctx| setBattleRule("inverse") } },
      { :battle => [:REFLECTION, "???", 96], :field => :PRISM_ARENA, :lose => ["Your Reflection smiles through the cracked glass. Come back stronger."] },
      { :script => proc { |_ctx| Prismfall::Trials.set_field(:INVERSE) } },
      { :event_battle => :PG_GIRATINA,
        :caught => [{ :run => :close }], :won => [{ :run => :close }],
        :lost => ["Distortion folds back into the mirror. It will wait for you."] }
    ],
    :close => [
      [:REFLECTION, :neutral, "Seven crowns broken, even the Distortion bowed. There's nothing left above you now — only the quiet."],
      { :complete => true }
    ],
    :after => [
      [:REFLECTION, :neutral, "The cracked mirror shows only your face now. Zero Light, zero debts."]
    ]
  }
})
