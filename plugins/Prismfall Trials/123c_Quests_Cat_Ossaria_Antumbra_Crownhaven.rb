#===============================================================================
# Prismfall Trials - 123c Hand-Crafted Catalogue Quests: Ossaria, Antumbra & Crownhaven
#-------------------------------------------------------------------------------
# Replaces all remaining Ossaria (8), Antumbra (6), and Crownhaven (8) catalogue
# stubs from 120_Quests_Catalogue.rb with full interactive scenes, puzzles,
# bosses, cameo/Warden gauntlets, comedy payoffs, and bond moments.
#===============================================================================
tr = Prismfall::Trials
tr::SPEAKERS.merge!({
  :DIG_INTERN     => "Dig Lab Intern",
  :RIDDLE_TRADER  => "Copperdune Riddle Trader",
  :FREIGHT_FORE   => "Copperdune Freight Foreman",
  :WATER_CARRIER  => "Sinkwells Water-Carrier",
  :VIGIL_EMBALMER => "Vigil Embalmer",
  :DEAD_ELECTOR   => "The Unquiet Elector",
  :NASRIN_VAEL    => "Curator-Elect Nasrin Vael",
  :SAHAR_FOREMAN  => "Sahar's Dig Foreman",
  :GLASS_FISHER   => "Glassmere Fisherwoman",
  :HUSBAND_ORIG   => "Original Husband",
  :HUSBAND_MIRR   => "Reversed Husband",
  :LUCENT_STUDENT => "Lucent Student",
  :SAFFI_IVARNE   => "Lector Saffi Ivarne",
  :SPECULUM_ECHO  => "The Answering Echo",
  :VIGIL_MEDIUM   => "Vigil Medium",
  :DASK_MIRROR    => "Archseer Dask's Reflection",
  :SELF_MIRROR    => "Your Reflection",
  :SHRINE_KEEPER  => "Pilgrim's Rest Keeper",
  :LOST_CLERK     => "Lost-Property Clerk",
  :FENWRIGHT      => "Clerk-Superior Fenwright",
  :BASILICA_STEW  => "Basilica Steward",
  :OLD_GARDENER       => "Old Gardener"
})

#===============================================================================
# 22. Kevin (Ch6, Dig Lab, Duneholt, 209)
#===============================================================================
tr.quest(:OS_KEVIN, {
  :trial => :OSSARIA, :title => "Kevin", :giver => "the Dig Lab interns", :map => 209,
  :where => "the Dig Lab, Duneholt", :rank => 1, :points => 2, :rec_level => 42, :chapter => 6,
  :unlock => "badges >= 4", :board => true, :tags => [:comedy, :mystery, :event_mon],
  :summary => "The interns revived a fossil they can't identify. They call it Kevin. Kevin is a rock. Kevin is in the staff photo.",
  :steps => { :ask => "Find out what Kevin is.",
              :wake => "Kevin needs something to wake it." },
  :reward => { :pokemon => :OS_CARBINK },
  :touches => "15_COMEDY Ossaria bit",
  :scenes => {
    :offer => [
      [:DIG_INTERN, :neutral, "We ran an uncatalogued desert nodule through the fossil reviver last month. Nothing hatched — it's just a sparkly grey rock. We named it Kevin."],
      [:DIG_INTERN, :sad, "Kevin is in the staff photo, gets a birthday cupcake, and we're ninety percent sure it's eavesdropping on lab gossip. Can you test what Kevin actually is?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :wake },
      "Test 1 — Lantern light: Kevin sparkles politely and stays asleep. Test 2 — Tuning fork: Kevin vibrates a smug C-sharp and stays asleep.",
      { :choice => [:DIG_INTERN, :neutral, "Light and sound didn't wake Kevin! What's Test 3?"], :cancel => 2, :options => [
        ["Lean close and whisper kindly, 'Hey Kevin — we brought fresh lab gossip.'", [
          { :se => "Anim/HealBell" },
          { :script => proc { |_ctx| Pokemon.play_cry(:CARBINK, 0) rescue nil } },
          "TWO BRIGHT BLUE EYES SNAP WIDE OPEN! 'Kevin' levitates six inches off the velvet cushion, spinning indignantly like a jewelled top!",
          [:DIG_INTERN, :shocked, "KEVIN IS A CARBINK?! IT'S BEEN AWAKE LISTENING TO WHO BROKE THE COFFEE POT FOR FOUR WEEKS?!"],
          [:DIG_INTERN, :happy, "Oh no — take Kevin with you before it tells Curator Nasrin about the missing stapler!"],
          { :complete => true }
        ]],
        ["Tap Kevin with a geologist's hammer.", [
          [:DIG_INTERN, :panic, "DON'T HIT KEVIN! It's in the staff photo! Try talking to it kindly — it loves gossip!"],
          { :script => proc { |_ctx| Pokemon.play_cry(:CARBINK, 0) rescue nil } },
          "The second you apologise softly, Kevin's blue Carbink eyes pop open and it hovers straight into your arms!",
          [:DIG_INTERN, :happy, "Kevin's a Carbink! Take good care of our favourite intern!"],
          { :complete => true }
        ]],
        ["Let Kevin nap a little longer.", [
          [:DIG_INTERN, :neutral, "Kevin will be right beside the coffee pot whenever you're ready."]]
        ]
      ] }
    ],
    :after => [
      [:DIG_INTERN, :happy, "We hung a tiny framed photo of Kevin over the reviver. Productivity dropped, morale doubled."]
    ]
  }
})

#===============================================================================
# 23. The Riddle Trader (Ch6, Copperdune Caravanserai, 610)
#===============================================================================
tr.quest(:OS_RIDDLE_CARAVAN, {
  :trial => :OSSARIA, :title => "The Riddle Trader", :giver => "a caravan trader", :map => 610,
  :where => "Copperdune caravanserai", :rank => 1, :points => 2, :rec_level => 40, :chapter => 6,
  :unlock => "badges >= 4", :board => true, :tags => [:puzzle, :comedy, :borderland, :event_mon],
  :summary => "A caravan trader only barters in riddles. She doesn't know the answers either. She wants you to find them.",
  :steps => { :ask => "Solve the trader's three riddles by finding their answers around Copperdune.",
              :trade => "Trade the answers." },
  :reward => { :pokemon => :OS_TRAPINCH },
  :touches => "15_COMEDY Ossaria bit",
  :scenes => {
    :offer => [
      [:RIDDLE_TRADER, :happy, "I only trade in traditional Ossarian riddles! Tiny snag: my grandmother forgot to write down the answers before retiring."],
      [:RIDDLE_TRADER, :neutral, "Three riddles, three real landmarks right here in Copperdune. Solve all three and I'll pay you in my feistiest Sheer Force Trapinch!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:RIDDLE_TRADER, :neutral, "Riddle 1: 'Iron lungs full of sand, steel wheels that never turn again.' What is it?"], :cancel => 2, :options => [
        ["The buried old railway locomotive half-sunk outside town.", [
          { :se => "GUI naming confirm" },
          [:RIDDLE_TRADER, :happy, "Ooh, of COURSE! One down!"]
        ]],
        ["A rusty canteen.", [
          [:RIDDLE_TRADER, :neutral, "Close, no wheels — think bigger! The buried railway locomotive! Let's try Riddle 2!"]
        ]],
        ["I'll look around Copperdune first.", [
          [:RIDDLE_TRADER, :happy, "Come right back once you've spotted them!"],
          { :end => true }
        ]]
      ] },
      { :choice => [:RIDDLE_TRADER, :neutral, "Riddle 2: 'Ten thousand letters painted dry, still talking after the painters died.'"], :cancel => 1, :options => [
        ["The ancient desert mural wall.", [
          { :se => "GUI naming confirm" },
          [:RIDDLE_TRADER, :happy, "YES! Now the hardest one!"]
        ]],
        ["A sandstorm.", [
          [:RIDDLE_TRADER, :neutral, "No letters in a storm — it's the painted mural wall! Now for the final riddle!"]
        ]]
      ] },
      { :step => :trade },
      { :choice => [:RIDDLE_TRADER, :neutral, "Riddle 3: 'Only shows its black-rimmed spectacles when the desert sun hits straight overhead.'"], :cancel => 1, :options => [
        ["The wild Sandile that only suns itself at high noon!", [
          { :se => "Anim/HealBell" },
          [:RIDDLE_TRADER, :shocked, "...OH! A SANDILE! I always thought it was a goat!"],
          [:RIDDLE_TRADER, :happy, "Fair trade! Take this Sheer Force Trapinch — it bites crates, not fingers, mostly!"],
          { :complete => true }
        ]],
        ["A mountain goat.", [
          [:RIDDLE_TRADER, :sad, "Wait — that's what I guessed last week and the locals laughed! Think desert sunglasses — a noon Sandile!"],
          [:RIDDLE_TRADER, :happy, "Hah! A Sandile! Take this Sheer Force Trapinch for putting my ledger straight!"],
          { :complete => true }
        ]]
      ] }
    ],
    :after => [
      [:RIDDLE_TRADER, :happy, "I finally wrote all three answers on the back of the ledger. No more guessing goats!"]
    ]
  }
})

#===============================================================================
# 24. Tomb Freight (Ch6, Copperdune, 610)
#===============================================================================
tr.quest(:OS_TOMB_FREIGHT, {
  :trial => :OSSARIA, :title => "Tomb Freight", :giver => "the freight-depot foreman", :map => 610,
  :where => "Copperdune", :rank => 2, :points => 3, :rec_level => 43, :chapter => 6,
  :unlock => "badges >= 4", :board => true, :tags => [:mystery, :politics, :borderland],
  :summary => "A locked railway car bound for Lumen is heavier than its manifest. The Directorate says machine parts. The tomb-guild says grave goods.",
  :steps => { :ask => "Find out what's really in car nine.",
              :choose => "Return it to the tombs, let it go to Lumen, or sell the information." },
  :reward => { :money => 3500 },
  :touches => "Directorate vs Ossarian Electors",
  :scenes => {
    :offer => [
      [:FREIGHT_FORE, :sad, "Car Nine on the Lumen night-freight sits three tons heavier than its 'machine parts' manifest. The Ossarian tomb-guild swears the Directorate's smuggling grave goods."],
      [:FREIGHT_FORE, :neutral, "Slip past the yard lanterns after dusk, check the crate inside Car Nine, and tell me how we clear this siding."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :choose },
      "Inside Car Nine rests a carved sandstone sarcophagus of an ancient Ossarian Elector — its lid etched with Unown script that spells one unmistakable word: PRISMFALL.",
      { :choice => "You found an Elector's sarcophagus disguised as machine freight. What do you do?", :cancel => 3, :options => [
        ["Uncouple Car Nine and return the sarcophagus to the Ossarian tomb-guild. (+2 Ossaria pts, Harmony+1)", [
          { :points => [:OSSARIA, 2] },
          { :effects => "RES+1" },
          [:FREIGHT_FORE, :happy, "Tomb-guild escorted it back before dawn with full ceremony. Quiet work, fair pay — here's $3,500."],
          { :complete => true }
        ]],
        ["Seal the bolt back and let the night-freight roll straight into Lumen. (Directorate+1)", [
          { :effects => "MERIDIAN+1" },
          [:FREIGHT_FORE, :neutral, "Manifest stays clean, the Directorate pays our yard bonus. Here's your cut, $3,500."],
          { :complete => true }
        ]],
        ["Copy the Unown inscription and leak the smuggling manifest to the Underveil printers.", [
          { :effects => "HOLLOW+1" },
          [:FREIGHT_FORE, :shocked, "By morning half of Duneholt was reading that manifest! Yard's loud, but the Directorate backed off — here's your $3,500."],
          { :complete => true }
        ]],
        ["Step out of the siding for now.", [
          [:FREIGHT_FORE, :neutral, "Night-freight holds on Track Nine till you decide."]]
        ]
      ] }
    ],
    :after => [
      [:FREIGHT_FORE, :neutral, "Every crate bound for Lumen gets weighed twice on my scale now."]
    ]
  }
})

#===============================================================================
# 25. Something in the Sinkholes (Ch7, Sinkfield, 628)
#===============================================================================
tr.quest(:OS_SINKFIELD, {
  :trial => :OSSARIA, :title => "Something in the Sinkholes", :giver => "a Sinkwells water-carrier", :map => 628,
  :where => "Sinkfield", :rank => 2, :points => 4, :rec_level => 44, :chapter => 7,
  :unlock => "badges >= 5", :board => true, :tags => [:boss, :rescue, :bleed, :event_mon],
  :summary => "Something flat and grinning is dragging water-carriers' Pokemon into the Sinkfield sinkholes.",
  :steps => { :ask => "Go into Sinkfield and find what's in the sinkholes.",
              :boss => "It's waiting where the sand moves." },
  :reward => { :pokemon => :OS_STUNFISK },
  :touches => "Bleed zone; Imprinted variant",
  :scenes => {
    :offer => [
      [:WATER_CARRIER, :panic, "Something flat, iron-toothed, and grinning is hiding in the Sinkfield sand funnels — dragging our water-carriers' Pokémon right underground!"],
      [:WATER_CARRIER, :sad, "Nobody here will set foot on that sand since it started moving. You've got the badges for it. Please flush it out!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:WATER_CARRIER, :neutral, "Three sand funnels dimple the basin ahead. A fake Poké Ball lure glints dead center in the middle funnel!"], :cancel => 2, :options => [
        ["Toss a pebble at the gleaming 'Poké Ball' lure to spring the trap safely!", [
          { :step => :boss },
          { :se => "Battle damage normal" },
          "SNAP! Steel jaws explode out of the sand around the pebble — a huge Galarian Stunfisk leaps free, Mimicry shimmering with desert dust!",
          { :event_battle => :OS_STUNFISK,
            :won => [
              "Outwitted and beaten, the flat iron prankster spits out every water-carrier's missing Poké Ball neatly in a row — then flops proudly onto your boot to join you!",
              [:WATER_CARRIER, :happy, "Every partner's safe and dry! And it looks like the sinkhole menace decided you're the only one tough enough to catch its trap!"],
              { :complete => true }
            ],
            :caught => [
              [:WATER_CARRIER, :happy, "You caught the sinkhole trapper AND rescued all our partners! Sinkfield's safe for water runs again!"],
              { :complete => true }
            ],
            :lost => [
              [:WATER_CARRIER, :sad, "Snap-trap hit hard! Patch up by the well and spring its lure again anytime."]
            ],
            :fled => [
              [:WATER_CARRIER, :neutral, "It burrowed right back under the sand — flush it out when you're ready."]
            ] }
        ]],
        ["Walk straight up and pick up the shiny Poké Ball.", [
          [:WATER_CARRIER, :panic, "CAREFUL — that's its jaw lure! Jump back and toss a pebble at it instead!"]
        ]],
        ["Let me prep for Desert ground first.", [
          [:WATER_CARRIER, :neutral, "Watch where the sand ripples when you come back."]]
        ]
      ] }
    ],
    :after => [
      [:WATER_CARRIER, :happy, "Water carts cross Sinkfield smoothly again — no more grinning teeth in the dunes!"]
    ]
  }
})

#===============================================================================
# 26. The Unquiet Elector (Ch14, Vigil, 770)
#===============================================================================
tr.quest(:OS_UNQUIET_ELECTOR, {
  :trial => :OSSARIA, :title => "The Unquiet Elector", :giver => "an embalmer of Vigil", :map => 770,
  :where => "Vigil", :rank => 3, :points => 4, :rec_level => 73, :chapter => 14,
  :unlock => "badges >= 12", :board => true, :tags => [:spiritual, :mystery, :event_mon, :borderland],
  :joint => { :ANTUMBRA => 2 },
  :summary => "A dead Elector keeps walking out of his tomb-mirror to vote. The Veiled Synod says the dead are theirs. Vigil says the dead are Vigil's.",
  :steps => { :ask => "Find out what the Elector wants.",
              :vote => "Hold one last election, for him." },
  :reward => { :pokemon => :OS_YAMASK },
  :touches => "Tomb-law vs the Synod; Antumbra joint points",
  :scenes => {
    :offer => [
      [:VIGIL_EMBALMER, :sad, "Three nights running, a former Ossarian Elector has walked calmly out of his tomb-mirror holding an uncast clay ballot."],
      [:VIGIL_EMBALMER, :neutral, "The Veiled Synod wants to seal his glass; Vigil law says an Elector's unfinished motion must be heard. Please step across the Barrows glass and hear his vote."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :vote },
      "By lanternlight beside the obsidian mirror stands the translucent shade of an old senator, clutching a cracked terracotta shard.",
      [:DEAD_ELECTOR, :neutral, "Sixty years ago they locked the council chamber doors before my name was called. I only ask one quorum — two living witnesses and one honest ballot box."],
      { :choice => "Hold one final election for the Unquiet Elector?", :cancel => 1, :options => [
        ["Call the roll aloud and hold out the clay ballot urn as witness.", [
          { :se => "Anim/HealBell" },
          "The Elector drops his clay shard cleanly into the urn. A soft chime rings through the mirror-pane — the tally is finally recorded.",
          [:DEAD_ELECTOR, :happy, "'Nay — against selling the wells to crown-debt.' Recorded. At last... I can sleep."],
          "As his shade fades gently into the silver glass, the faithful Galarian Yamask bearing his runic slab floats forward and bows to you.",
          [:VIGIL_EMBALMER, :happy, "Both Vigil and the Veiled Synod salute your tact. Take his Galarian Yamask — it has waited sixty years for a fair witness."],
          { :complete => true }
        ]],
        ["Give me a moment first.", [
          [:DEAD_ELECTOR, :neutral, "I have waited sixty winters. I can wait another minute."]]
        ]
      ] }
    ],
    :after => [
      [:VIGIL_EMBALMER, :happy, "His tomb-mirror shows only quiet starlight now — and his vote sits inked in the Ossarian Rolls."]
    ]
  }
})

#===============================================================================
# 27. The Mural Gallery's Missing Letter (Ch6, Duneholt, 207)
#===============================================================================
tr.quest(:OS_UNOWN_MURALS, {
  :trial => :OSSARIA, :title => "The Mural Gallery's Missing Letter", :giver => "Curator-Elect Nasrin Vael", :map => 207,
  :where => "the Mural Gallery, Duneholt", :rank => 2, :points => 3, :rec_level => 43, :chapter => 6,
  :unlock => "switch(116) || (switch(195) && badges >= 5)", :board => true, :tags => [:puzzle, :lore],
  :summary => "One Unown is missing from the gallery's great inscription, and the sentence is wrong without it.",
  :steps => { :ask => "Find the missing Unown letter in the Ossuary of Dunes.",
              :read => "Read the corrected inscription." },
  :reward => { :items => [[:TM28, 1]] },
  :touches => "Lore: the seventeen Plates were LENT (PROPOSAL 1), and somebody took the word off the wall. The blank stone is the Pilgrim Pass's eighteenth shrine",
  :scenes => {
    :offer => [
      [:NASRIN_VAEL, :neutral, "Every schoolchild in Ossaria recites the same stone line. Except the grammar on our oldest frieze doesn't scan."],
      [:NASRIN_VAEL, :neutral, "It reads 'SEVE_TEE_ WERE LE_T - _O_E CAME BACK.' One Unown glyph has flaked out of every gap. The same one."],
      [:NASRIN_VAEL, :happy, "Find the glyph that fits the stone, and let's hear what the desert actually wrote."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:NASRIN_VAEL, :neutral, "Which single Unown letter completes 'SEVE_TEE_ WERE LE_T - _O_E CAME BACK'?"], :cancel => 3, :options => [
        ["Unown N: 'SEVENTEEN WERE LENT - NONE CAME BACK.'", [
          { :step => :read },
          { :se => "Anim/HealBell" },
          { :map => "The Unown-N rubbing slots into the frieze. Blue light and loose golden sand ripple along the whole wall, uncovering a second line." },
          [:NASRIN_VAEL, :shocked, "...Lent. It says LENT."],
          [:NASRIN_VAEL, :shocked, "'Seventeen were lent. None came back. One stone was left bare, so that somebody would ask why.'"],
          [:NASRIN_VAEL, :sad, "Every schoolbook in Ossaria says the Plates were given to us. Somebody took one letter off this wall, and it's been a gift for three hundred years."],
          [:NASRIN_VAEL, :neutral, "Keep this TM. And if you ever find a shrine with nothing in it, stop and look at it for a minute."],
          { :complete => true }
        ]],
        ["Unown S.", [
          [:NASRIN_VAEL, :neutral, "'SEVESTEES' doesn't scan in Old Ossarian. Look closely at the number after sixteen!"]
        ]],
        ["Unown R.", [
          [:NASRIN_VAEL, :neutral, "Almost. Sound out 'SEVE_TEE_' and '_O_E' aloud!"]
        ]],
        ["Let me study the frieze a moment.", [
          [:NASRIN_VAEL, :neutral, "Take your time. It's waited a millennium."]]
        ]
      ] }
    ],
    :after => [
      [:NASRIN_VAEL, :neutral, "'Lent.' Four letters. I still catch myself staring at that N when the gallery closes."]
    ]
  }
})

#===============================================================================
# 28. Where the Well Went (Ch14, Duneholt Undersands, 783)
#===============================================================================
tr.quest(:OS_UNDERSANDS, {
  :trial => :OSSARIA, :title => "Where the Well Went", :giver => "Sahar's foreman", :map => 783,
  :where => "the Duneholt Undersands", :rank => 4, :points => 4, :rec_level => 73, :chapter => 14,
  :unlock => "badges >= 13", :board => true, :tags => [:dungeon, :escort],
  :summary => "Duneholt's well is dry. The diggers think the water went down. They want someone to follow it.",
  :steps => { :ask => "Escort the dig crew into the Undersands.",
              :spring => "Find where the water went." },
  :reward => { :items => [[:TELLURICSEED, 2], [:EXPCANDYL, 2]] },
  :touches => "Groudon arc prelude; V109 DUNEHOLT_WELL",
  :scenes => {
    :offer => [
      [:SAHAR_FOREMAN, :sad, "Duneholt's deep well went bone-dry overnight. Our sounding line says the aquifer dropped straight down into the collapsed Undersands galleries."],
      [:SAHAR_FOREMAN, :neutral, "The tunnels are shifting under tremor shocks. Escort my dig crew down to the lower spring so we see what drank our water!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:SAHAR_FOREMAN, :panic, "Gallery Two's ceiling is shedding shale! How do we get the crew safely down to the aquifer floor?"], :cancel => 2, :options => [
        ["Brace the keystone arch with heavy limestone boulders first, then move the crew in one tight rope-line!", [
          { :step => :spring },
          { :se => "Battle damage normal" },
          "Locked tight against the timber shoring, the boulders hold the ceiling steady while every digger reaches the dry cistern bottom unharmed.",
          "Down on the dark red bedrock, there is no leak — only immense warmth rising through the stone, slow and rhythmic, as though something colossal is breathing in its sleep.",
          [:SAHAR_FOREMAN, :shocked, "...The water didn't drain out. It boiled off from below. Warden Sahar needs to hear this immediately."],
          { :script => proc { |_ctx| $game_variables[109] = 1 if $game_variables && $game_variables[109].to_i < 1 } },
          [:SAHAR_FOREMAN, :happy, "Thank you for bringing every hand back alive. Take these Telluric Seeds and Exp. Candies."],
          { :complete => true }
        ]],
        ["Sprint down ahead and yell back if it's clear.", [
          [:SAHAR_FOREMAN, :panic, "Half the crew will get cut off if the arch drops behind you! Shore the arch with boulders first!"]
        ]],
        ["Let me check my gear first.", [
          [:SAHAR_FOREMAN, :neutral, "Crew's geared up by the rope-winch whenever you're ready."]]
        ]
      ] }
    ],
    :after => [
      [:SAHAR_FOREMAN, :sad, "Even at noon you can feel that slow red heat pulsing under the dry well-shaft."]
    ]
  }
})

#===============================================================================
# 29. The Bonewright's Rite (Ch14, Cragholm, 360 — Final Trial)
#===============================================================================
tr.quest(:OS_BONEWRIGHT, {
  :trial => :OSSARIA, :title => "The Bonewright's Rite", :giver => "Curator-Elect Nasrin Vael", :map => 360,
  :where => "Cragholm", :rank => 5, :points => 5, :rec_level => 75, :chapter => 14,
  :unlock => "badges >= 13", :board => true, :tags => [:fossil, :final_trial],
  :summary => "Reassemble a whole fossil skeleton from the pieces the Rolls have collected across Ossaria, in the right order, in front of the Curators.",
  :steps => { :ask => "Bring the five fossil pieces (one from each Ossarian dig) to Cragholm.",
              :assemble => "Assemble the skeleton." },
  :reward => { :items => [[:ABILITYCAPSULE, 1]] },
  :touches => "Cragholm fossil revival",
  :scenes => {
    :offer => [
      [:NASRIN_VAEL, :neutral, "Ossaria's final Trial rite: the Bonewright's Assembly. Five excavated fossil segments sit on the slate table before the Curators."],
      [:NASRIN_VAEL, :neutral, "Mount the skeleton from structural foundation to crest without turning it into another 'Kevin II'. Ready to step up to the plinth?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :assemble },
      { :choice => [:NASRIN_VAEL, :neutral, "Step 1 — What anchors the whole fossil frame onto the display plinth?"], :cancel => 2, :options => [
        ["The pelvis & hind femur struts first, then the dorsal spine arch.", [
          { :se => "GUI naming confirm" },
          [:NASRIN_VAEL, :happy, "Exact load-bearing geometry! Now the torso and crest..."]
        ]],
        ["Glue the skull straight onto the tail tip.", [
          [:NASRIN_VAEL, :sad, "...The Curators politely whisper 'Kevin II' and hand you the wrench to start over. Anchor the legs and spine first!"]
        ]],
        ["Let me step back for a second.", [
          [:NASRIN_VAEL, :neutral, "The five bone crates will stay laid out for you."],
          { :end => true }
        ]]
      ] },
      { :choice => [:NASRIN_VAEL, :neutral, "Step 2 — The curved ribcage, broad fore-claws, and crested tyrant skull remain. Which order locks the balance?"], :cancel => 1, :options => [
        ["Lock the ribcage onto the spine, balance the counter-weight tail, then seat the crested skull last.", [
          { :se => "Anim/HealBell" },
          "The final vertebra clicks home with resonant precision — a towering ancient Tyrantrum silhouette standing in flawless equilibrium!",
          [:NASRIN_VAEL, :happy, "Magnificent! Not a single pin out of true — zero 'Kevin II' jokes from the back row! Take this Ability Capsule, Master Bonewright of Ossaria!"],
          { :complete => true }
        ]],
        ["Put the heavy skull on before counter-balancing the tail.", [
          [:NASRIN_VAEL, :sad, "Whoa — catch it! Counter-balance with the tail before seating the skull! Try again cleanly!"],
          "With the tail bolted first, the skull settles smoothly into perfect balance!",
          [:NASRIN_VAEL, :happy, "Saved cleanly! The Curators applaud — take this Ability Capsule as Bonewright of Ossaria!"],
          { :complete => true }
        ]]
      ] }
    ],
    :after => [
      [:NASRIN_VAEL, :happy, "Every visiting student sketches your Cragholm mount. Best assembly in thirty years!"]
    ]
  }
})

#===============================================================================
# 30. Your Other Half (Ch13, Glassmere, 753)
#===============================================================================
tr.quest(:AN_OTHER_HALF, {
  :trial => :ANTUMBRA, :title => "Your Other Half", :giver => "a Glassmere fisherwoman", :map => 753,
  :where => "Glassmere", :rank => 1, :points => 3, :rec_level => 70, :chapter => 14,
  :unlock => "badges >= 12", :board => true, :tags => [:mystery, :spiritual, :event_mon, :borderland],
  :summary => "Her husband came back from the Mere reversed: left-handed, kinder, and worse at fishing. She'd like the old one back. Probably.",
  :steps => { :ask => "Find the original husband on the other side of the Mere.",
              :choose => "Two husbands. One house." },
  :reward => { :pokemon => :AN_INDEEDEE },
  :touches => "Mirror gag payoff",
  :scenes => {
    :offer => [
      [:GLASS_FISHER, :sad, "My husband went fishing on Glassmere and walked back reversed: left-handed, folds the laundry, burns the chowder, and can't hook a Magikarp."],
      [:GLASS_FISHER, :neutral, "Please cross the glassy shore and fetch the original one back so I can compare them side by side!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :choose },
      "You cross the still surface of Glassmere and lead the soaked, grumpy right-handed original straight back to the cottage porch — face to face with his polite left-handed double.",
      [:HUSBAND_ORIG, :angry, "Get out of my boots, you left-handed impostor!"],
      [:HUSBAND_MIRR, :sad, "I washed the dishes and remembered your anniversary! I don't want to go back into the cold glass!"],
      { :choice => [:GLASS_FISHER, :neutral, "Two husbands, one cottage. Give me your honest advice — what should I do?"], :cancel => 3, :options => [
        ["Keep the original — and tell him to start helping with the laundry too.", [
          [:HUSBAND_ORIG, :sad, "...Fine! I'll fold the linens!"],
          "The reflection sighs politely, tips his cap, and steps back into the silver water.",
          [:GLASS_FISHER, :happy, "Good compromise! Here — our Indeedee came back reversed too and likes travel better than nets. Take it with you!"],
          { :complete => true }
        ]],
        ["Let the kind left-handed reflection stay, and teach him how to cast a line.", [
          [:HUSBAND_MIRR, :happy, "I'll practice every dawn, I swear!"],
          "The grumpy original huffs, stomps back onto the mirror-lake where the fish bite twice as big, and waves once without looking back.",
          [:GLASS_FISHER, :happy, "Everybody's happier! Take our reversed Indeedee for your travels!"],
          { :complete => true }
        ]],
        ["Make them split shifts: original fishes dawn-to-noon, reflection cooks dinner! (Harmony+1)", [
          [:HUSBAND_ORIG, :neutral, "...Wait. I never have to cook chowder again?"],
          [:HUSBAND_MIRR, :happy, "And I never have to untangle wet nets?! Deal!"],
          { :effects => "RES+1" },
          [:GLASS_FISHER, :happy, "Genius! And our reversed Indeedee wants to travel with someone that clever!"],
          { :complete => true }
        ]],
        ["I'll stay out of cottage politics for now.", [
          [:GLASS_FISHER, :sad, "Don't leave me with two of them arguing over one kettle!"]]
        ]
      ] }
    ],
    :after => [
      [:GLASS_FISHER, :happy, "Best household arrangement on all of Glassmere — and the chowder's never burned since!"]
    ]
  }
})

#===============================================================================
# 31. Better Marks (Ch13, Athenaeum, Lucent, 344)
#===============================================================================
tr.quest(:AN_STUDENT, {
  :trial => :ANTUMBRA, :title => "Better Marks", :giver => "a Lucent student", :map => 344,
  :where => "the Athenaeum, Lucent", :rank => 2, :points => 3, :rec_level => 69, :chapter => 13,
  :unlock => "badges >= 11", :board => true, :tags => [:comedy, :battle],
  :summary => "Her reflection has been attending lectures for her. It gets better marks. She is furious and wants to sit the final herself.",
  :steps => { :ask => "Distract the reflection on exam morning.",
              :exam => "Help her pass without it." },
  :reward => { :items => [[:TWISTEDSPOON, 1]] },
  :touches => "15_COMEDY Antumbra bit",
  :scenes => {
    :offer => [
      [:LUCENT_STUDENT, :angry, "My own reflection walked out of the Athenaeum hall mirror three weeks ago and started sitting my seminars! Worse — it scored a ninety-eight on the midterm!"],
      [:LUCENT_STUDENT, :angry, "The final exam starts in ten minutes and it's trying to take my desk! Keep it busy in a mirror-duel so I can sit MY OWN exam!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:LUCENT_STUDENT, :angry, "There it is in the courtyard polishing its quill! Challenge the smug reflection?"], :cancel => 1, :options => [
        ["Challenge the Reflection in battle!", [
          { :step => :exam },
          { :trainer => [:REFLECTION, "???", 0], :field => :MINDSCAPE,
            :won => [
              "Outmanoeuvred, the reflection snaps its notebook shut in a huff and slips straight back into the library windowpane!",
              [:LUCENT_STUDENT, :happy, "I DID IT! Passed with a seventy-six — twenty-two points lower than my reflection got, and I've NEVER been prouder of a grade in my life!"],
              [:LUCENT_STUDENT, :happy, "Take this Twisted Spoon — you saved my degree AND my dignity!"],
              { :complete => true }
            ],
            :lost => [
              [:LUCENT_STUDENT, :panic, "That mirror cheats — it copies your exact team! Switch up your lead and keep it busy!"]
            ] }
        ]],
        ["Give me a moment to adjust my lineup.", [
          [:LUCENT_STUDENT, :angry, "Hurry — it's already outlining essay question three!"]]
        ]
      ] }
    ],
    :after => [
      [:LUCENT_STUDENT, :happy, "A seventy-six earned with my own ink! I even hung a curtain over my study mirror."]
    ]
  }
})

#===============================================================================
# 32. The Echo That Answers First (Ch13, Speculum, Lucent, 346)
#===============================================================================
tr.quest(:AN_ECHO_HALL, {
  :trial => :ANTUMBRA, :title => "The Echo That Answers First", :giver => "Lector Saffi Ivarne", :map => 346,
  :where => "the Speculum, Lucent", :rank => 3, :points => 4, :rec_level => 71, :chapter => 13,
  :unlock => "badges >= 12", :board => true, :tags => [:puzzle],
  :summary => "An echo in the Speculum answers questions before they're asked. The Lectors would like to ask it one.",
  :steps => { :ask => "Work out which question the echo is already answering.",
              :ask_it => "Ask it." },
  :reward => { :items => [[:TM48, 1]] },
  :touches => "Mindscape lore; Ilsa foreshadowing",
  :scenes => {
    :offer => [
      [:SAFFI_IVARNE, :neutral, "Glass in the Speculum is supposed to repeat what you say two seconds late."],
      [:SAFFI_IVARNE, :neutral, "Since Tuesday, the north mirror has been answering before anyone opens their mouth."],
      [:SAFFI_IVARNE, :neutral, "Step up to the pane, listen to the answer first, and work out which question it's replying to."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :ask_it },
      [:SPECULUM_ECHO, :neutral, "'...Because she kept her father's earmuffs, even after she stopped speaking his name.'"],
      { :choice => [:SAFFI_IVARNE, :neutral, "Which question is it answering?"], :cancel => 3, :options => [
        ["\"Why does Ilsa hate loud rooms?\"", [
          [:SAFFI_IVARNE, :neutral, "Close. Ask about what she kept, not what she hates. From the first answer, please."],
          { :end => true }
        ]],
        ["\"Why won't Ilsa throw away her brass-rimmed earmuffs?\"", [
          { :se => "Anim/HealBell" },
          [:SAFFI_IVARNE, :happy, "It chimed! That's one."]
        ]],
        ["\"Why does Ilsa read standing up?\"", [
          [:SAFFI_IVARNE, :sad, "The glass frosted over. Wrong question. From the first answer, please."],
          { :end => true }
        ]],
        ["Step away from the pane for now.", [
          [:SAFFI_IVARNE, :neutral, "It'll keep answering ahead of us whenever you come back."],
          { :end => true }
        ]]
      ] },
      [:SPECULUM_ECHO, :neutral, "'...Not because they'd forgotten. Because giving it back would have meant saying it was never theirs.'"],
      { :choice => [:SAFFI_IVARNE, :neutral, "And that one?"], :cancel => 3, :options => [
        ["\"Why didn't the old rulers return the Jewel?\"", [
          { :se => "Anim/HealBell" },
          [:SAFFI_IVARNE, :happy, "Two. The glass is warming."]
        ]],
        ["\"Why was the Jewel lent to them at all?\"", [
          [:SAFFI_IVARNE, :neutral, "Right Jewel, wrong end of the story. From the first answer, please."],
          { :end => true }
        ]],
        ["\"Why does Sigrun fight with her father?\"", [
          [:SAFFI_IVARNE, :sad, "Dim. Wrong family. From the first answer, please."],
          { :end => true }
        ]],
        ["Step away from the pane for now.", [
          [:SAFFI_IVARNE, :neutral, "It'll keep answering ahead of us whenever you come back."],
          { :end => true }
        ]]
      ] },
      [:SPECULUM_ECHO, :neutral, "'...Because a mirror only remembers the weight of the hand that held it, never the face that looked in.'"],
      { :choice => [:SAFFI_IVARNE, :neutral, "Last one."], :cancel => 2, :options => [
        ["\"Why doesn't the Speculum show my reflection?\"", [
          { :se => "Anim/HealBell" },
          { :map => "The mirror flashes warm silver, and for one heartbeat shows a quiet silhouette with one hand held out, empty." },
          [:SAFFI_IVARNE, :shocked, "Did you see that? Somebody holding their hand out. Not you. Not me."],
          [:SAFFI_IVARNE, :neutral, "...And it's stopped answering early. Just plain glass again."],
          [:SAFFI_IVARNE, :sad, "Whatever was leaning on the other side of the pane, I think it only wanted to know someone was listening."],
          [:SAFFI_IVARNE, :happy, "Take this TM. And if you see Provost Ilsa on the Athenaeum steps, maybe don't tell her the mirrors talk."],
          { :complete => true }
        ]],
        ["\"Why is the glass cracked?\"", [
          [:SAFFI_IVARNE, :sad, "Dim again. From the first answer, please."],
          { :end => true }
        ]],
        ["Step away from the pane for now.", [
          [:SAFFI_IVARNE, :neutral, "It'll keep answering ahead of us whenever you come back."],
          { :end => true }
        ]]
      ] }
    ],
    :after => [
      [:SAFFI_IVARNE, :happy, "The Speculum only echoes AFTER we speak now. Much easier on the students' nerves."]
    ]
  }
})

#===============================================================================
# 33. Shadows Fall Upward (Ch13, Obsidian Barrows, 760)
#===============================================================================
tr.quest(:AN_SHADOWS_UP, {
  :trial => :ANTUMBRA, :title => "Shadows Fall Upward", :giver => "a Vigil medium", :map => 760,
  :where => "the Obsidian Barrows", :rank => 3, :points => 4, :rec_level => 71, :chapter => 13,
  :unlock => "badges >= 12", :board => true, :tags => [:puzzle, :borderland],
  :summary => "In the Barrows, shadows fall upward. Somebody's shadow has fallen all the way up and got stuck on the inverted desert in the sky.",
  :steps => { :ask => "Get the shadow down.",
              :return => "Reunite it with its owner." },
  :reward => { :items => [[:ELEMENTALSEED, 2]] },
  :touches => "Antumbra / Ossaria borderland I",
  :scenes => {
    :offer => [
      [:VIGIL_MEDIUM, :sad, "Out in the Obsidian Barrows, Inverse physics make shadows fall UPWARD. Yesterday a pilgrim tripped, and his shadow fell straight onto the inverted sky-desert overhead!"],
      [:VIGIL_MEDIUM, :neutral, "He's shivering shadowless by the lantern cairn. Help me angle the three brass ground-lamps to cast his shadow back down onto solid sand!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:VIGIL_MEDIUM, :neutral, "On an Inverse field, a lamp shining UP pulls shadows DOWN, and an overhead prism bends the beam. How do we angle the three brass lamps?"], :cancel => 2, :options => [
        ["Set Lamp 1 under the sky-mirage pointing straight up, bounce off the West Mirror, and ground Lamp 3 at the pilgrim's boots!", [
          { :step => :return },
          { :se => "Anim/HealBell" },
          "A crisp ribbon of silver light threads from ground to sky-dune and back down — the stray shadow detaches from the clouds, tumbles gracefully downward, and clicks right onto the pilgrim's heels!",
          [:VIGIL_MEDIUM, :happy, "Warmth is already back in his cheeks! Thank you — take these two Elemental Seeds for mastering Inverse light."],
          { :complete => true }
        ]],
        ["Point all three lamps downward at the sand.", [
          [:VIGIL_MEDIUM, :sad, "That pushed his shadow even HIGHER up the sky-dune! Think Inverse — aim UP to pull the shadow DOWN!"]
        ]],
        ["Let me study the mirrors first.", [
          [:VIGIL_MEDIUM, :neutral, "The pilgrim's drinking hot broth by the cairn till we're ready."]]
        ]
      ] }
    ],
    :after => [
      [:VIGIL_MEDIUM, :happy, "We pegged every pilgrim's shadow-cord down with brass clips after that."]
    ]
  }
})

#===============================================================================
# 34. Behind the Glass (Ch15, Palace of Glass, Lucent, 347 — Final Trial)
#===============================================================================
tr.quest(:AN_BEHIND_THE_GLASS, {
  :trial => :ANTUMBRA, :title => "Behind the Glass", :giver => "Archseer Dask's reflection", :map => 347,
  :where => "the Palace of Glass, Lucent", :rank => 5, :points => 5, :rec_level => 81, :chapter => 15,
  :unlock => "badges >= 14", :board => true, :tags => [:final_trial, :spiritual],
  :summary => "Antumbra's last rite: spend one night as your own reflection.",
  :steps => { :ask => "Step through the Archseer's mirror.",
              :night => "Live one night on the wrong side of the glass." },
  :reward => { :items => [[:ABILITYPATCH, 1]] },
  :touches => "Mirror gag payoff; Ruin Route seed",
  :scenes => {
    :offer => [
      [:DASK_MIRROR, :neutral, "Antumbra's final Trial asks no battle and no toll. Step through the Archseer's mirror and spend one quiet night standing on the wrong side of the glass."],
      [:DASK_MIRROR, :neutral, "Look back at the person who walked across Velmora in your boots — and hear what your own reflection has been dying to tell you."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:DASK_MIRROR, :neutral, "The tall silver pane ripples like cold mercury. Step behind the glass?"], :cancel => 1, :options => [
        ["Step through the Archseer's mirror.", [
          { :step => :night },
          { :se => "Anim/HealBell" },
          "Everything turns left-handed. Cool silver light hums around you as your own double leans casually against the other side of the glass, watching you.",
          [:SELF_MIRROR, :neutral, "Finally my turn to talk. Fourteen badges, one damp ferry, half a continent shouting at you, and you still check every bin for spare berries."],
          [:SELF_MIRROR, :sad, "Tell me honestly, while nobody else can hear through the glass: when we reach Crownhaven, are we doing this for Velmora... or because we're scared of what happens if we stop?"],
          { :choice => "Answer your own reflection.", :cancel => 1, :options => [
            ["\"Both. Being scared doesn't mean we let them break the world.\"", [
              [:SELF_MIRROR, :happy, "...Heh. Fair answer. Good to know the person on the sunny side isn't lying to themselves."],
              { :effects => "RES+1" }
            ]],
            ["\"Because somebody has to hold the lamp steady when everyone else drops it.\"", [
              [:SELF_MIRROR, :neutral, "Heavy job for one pair of shoulders. Good thing your team carries half of it."]
            ]],
            ["\"Because I want to see what's on the other side of the last door.\"", [
              [:SELF_MIRROR, :happy, "Ha! Spoken like someone who's never left a single closed door unchecked."]
            ]]
          ] },
          "Dawn turns the silver pane warm gold. Your reflection presses its right palm to your left, and you step cleanly back into the Palace of Glass.",
          [:DASK_MIRROR, :happy, "Most travellers flinch from their own eyes before midnight. You stayed until morning. Take this Ability Patch, Witness of Antumbra."],
          { :complete => true }
        ]],
        ["Not tonight.", [
          [:DASK_MIRROR, :neutral, "The glass stays open whenever you are ready to meet yourself."]]
        ]
      ] }
    ],
    :after => [
      [:DASK_MIRROR, :happy, "Watch your mirrors carefully from now on — your reflection occasionally winks first."]
    ]
  }
})

#===============================================================================
# 35. Dreamwalker (Ch18, Dusk-Chapels of Gloaming, 440 — Shiv Cameo)
#===============================================================================
tr.quest(:AN_SHIV, {
  :trial => :ANTUMBRA, :title => "Dreamwalker", :giver => "Lector Saffi Ivarne", :map => 440,
  :where => "the dusk-chapels of Gloaming", :rank => 4, :points => 3, :rec_level => 89, :chapter => 18,
  :unlock => "badges >= 17", :board => true, :tags => [:cameo, :battle],
  :summary => "A stranger has been walking through other people's dreams in Gloaming and leaving them better rested. The Lectors want a word.",
  :steps => { :ask => "Find the dreamwalker in the dusk-chapels.",
              :fight => "Fight her inside the dream." },
  :reward => { :items => [[:MAGICALSEED, 1]] },
  :touches => "CAMEOS.md #7 'Dreamwalker' (FESTIVAL_SHIV)",
  :scenes => {
    :offer => [
      [:SAFFI_IVARNE, :neutral, "An unscheduled stranger named Shiv has been stepping cleanly through Gloaming's nightmares — and leaving every sleeper calmer than she found them."],
      [:SAFFI_IVARNE, :neutral, "She's resting inside the western dusk-chapel right now, inviting anyone bold enough to meet her inside a shared dream-bout. Step in?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:SAFFI_IVARNE, :neutral, "Enter the lavender dream-mist and face Shiv on the Mindscape?"], :cancel => 1, :options => [
        ["Step into Shiv's dream-bout!", [
          { :step => :fight },
          [:SHIV, :neutral, "Heh — another insomnia case wandering into my quiet corner? Come on then. Show me what keeps you awake."],
          { :trainer => [:FESTIVAL_SHIV, "Shiv", 1], :field => :MINDSCAPE,
            :won => [
              [:SHIV, :happy, "Whoa — sharp read! Whatever nightmare Crownhaven's cooking up, you're gonna sleep right through its worst tricks."],
              [:SAFFI_IVARNE, :happy, "She vanished on the next chime, leaving this Magical Seed on the pew for you. Well fought!"],
              { :complete => true }
            ],
            :lost => [
              [:SHIV, :neutral, "Dream-logic trips everybody first time. Shake the fog off and jump back in anytime."]
            ] }
        ]],
        ["Not right now.", [
          [:SAFFI_IVARNE, :neutral, "The dusk-chapel mist will wait for you."]]
        ]
      ] }
    ],
    :after => [
      [:SAFFI_IVARNE, :happy, "Gloaming's nightmares have been quieter ever since your bout in the mist."]
    ]
  }
})

#===============================================================================
# 36. Eighteen Shrines (Ch20, Pilgrim's Rest, 890)
#===============================================================================
tr.quest(:CR_EIGHTEEN_SHRINES, {
  :trial => :CROWNHAVEN, :title => "Eighteen Shrines", :giver => "the Pilgrim's Rest keeper", :map => 890,
  :where => "Pilgrim's Rest", :rank => 1, :points => 4, :rec_level => 90, :chapter => 20,
  :unlock => "badges >= 18", :board => true, :tags => [:pilgrimage],
  :summary => "Eighteen roadside shrines on the Pilgrim Pass, one per Plate. Ashkaar charges a toll at six of them.",
  :steps => { :ask => "Visit all eighteen shrines on the Pilgrim Pass.",
              :crown => "Report to the shrine-keeper at the Crown gate." },
  :reward => { :items => [[:FIRESTONE, 1], [:WATERSTONE, 1], [:THUNDERSTONE, 1], [:LEAFSTONE, 1], [:ICESTONE, 1]] },
  :touches => "Ashkaar tolls (pay, fight or talk)",
  :scenes => {
    :offer => [
      [:SHRINE_KEEPER, :neutral, "Eighteen stone shrines line the Pilgrim Pass — one for every Plate, one line of the counting rhyme apiece. Ashkaar pickets have set tolls at the middle six."],
      [:SHRINE_KEEPER, :neutral, "Walk all eighteen shrines, settle the toll your own way, and finish the rhyme at the eighteenth stone. Will you walk the Pass?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => "At Shrine Seven, an Ashkaar picket drops his halberd across the steps: 'Six hundred silver for passage through the Dragon's six stones!'", :cancel => 3, :options => [
        ["Pay the $600 road toll quietly and continue the pilgrimage.", [
          { :pay => 600 },
          "The picket logs your silver and steps aside cleanly. Shrines Seven through Seventeen pass in crisp mountain air."
        ]],
        ["Invoke all eighteen Warden Seals — a Champion walks the Pass toll-free!", [
          "The picket inspects your full eighteen-badge case, snaps to attention, and lifts his halberd with a crisp salute."
        ]],
        ["Challenge the Ashkaar toll-guard to win free passage for all pilgrims!", [
          { :trainer => [:ASHKAAR_SOLDIER, "Garrok", 0], :field => :MOUNTAIN,
            :won => [
              "Defeated fairly, Garrok laughs, packs up the toll-box, and waves the entire line of pilgrims straight up the pass!",
              { :effects => "RES+1" }
            ],
            :lost => [
              [:SHRINE_KEEPER, :sad, "Tough mountain guard — patch up at Pilgrim's Rest and try the Pass again!"],
              { :end => true }
            ] }
        ]],
        ["Turn back to Pilgrim's Rest for now.", [
          [:SHRINE_KEEPER, :neutral, "The mountain shrines wait whenever you're ready."],
          { :end => true }
        ]]
      ] },
      { :step => :crown },
      { :choice => "At the Eighteenth Shrine, the weathered stone asks the forbidden final line of the old counting rhyme.", :cancel => 1, :options => [
        ["\"...And one that no one counted.\"", [
          { :se => "Anim/HealBell" },
          "All eighteen roadside lanterns flare pale gold along the mountain switchback behind you.",
          [:SHRINE_KEEPER, :happy, "You remembered the last line! Take all five elemental Imprint stones the shrines kept for a true pilgrim."],
          { :complete => true }
        ]],
        ["\"...And eighteen locked forever.\"", [
          [:SHRINE_KEEPER, :neutral, "That's the Crownhaven version — whisper the older line about the one nobody counted!"],
          { :se => "Anim/HealBell" },
          "When you speak '...and one that no one counted', the eighteenth lantern catches bright gold.",
          [:SHRINE_KEEPER, :happy, "There it is! Take the five Imprint stones with Pilgrim's Rest's blessing."],
          { :complete => true }
        ]]
      ] }
    ],
    :after => [
      [:SHRINE_KEEPER, :happy, "Every pilgrim walking up to the Crown Gate still talks about the evening all eighteen lanterns lit at once."]
    ]
  }
})

#===============================================================================
# 37. Lost Property (Ch20, Court of Eight Pavilions, 499)
#===============================================================================
tr.quest(:CR_LOST_PROPERTY, {
  :trial => :CROWNHAVEN, :title => "Lost Property", :giver => "the lost-property clerk", :map => 499,
  :where => "the Court of Eight Pavilions", :rank => 1, :points => 2, :rec_level => 92, :chapter => 19,
  :unlock => "badges >= 18 && choice(:ch12_ruin_ponr) != :ruin", :board => true, :tags => [:comedy],
  :summary => "The Festival lost-property tent has one item. Every day. It's an eel receipt.",
  :steps => { :ask => "Find out whose eel receipt keeps turning up.",
              :return => "Return it." },
  :reward => { :items => [[:RARECANDY, 2]] },
  :touches => "Roman never lies (PROPOSAL 3A). It has never been this inconvenient (2026-12-24; it was Kestrel, of the old story)",
  :scenes => {
    :offer => [
      [:LOST_CLERK, :sad, "Every single morning of the Festival, somebody sweeps up the exact same folded paper slip outside the arena gate: 'EBBMOUTH PIER. FOUR EELS, DAILY. ON THE SLATE.'"],
      [:LOST_CLERK, :neutral, "It's gone soft from months in someone's coat pocket. Any idea who keeps dropping it?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :return },
      [:ROMAN, :annoyed, "What do you want? I've got a match."],
      { :choice => "The slip fits the fold in Roman's breast pocket exactly.", :cancel => 1, :options => [
        ["Ask him, very simply, if it's his.", [
          [:ROMAN, :deadpan, "..."],
          [:ROMAN, :deadpan, "It's a receipt."],
          [:ROMAN, :annoyed, "...Yes. It's mine. I had eels in Ebbmouth. Every day for a week. They were extremely good eels, and I'd do it again."],
          [:ROMAN, :blush, "I intend to go back and pay the slate. Give me that. And if Reid ever hears about this, I'll know who it was."],
          [:LOST_CLERK, :happy, "Mystery solved at last! Take these two Rare Candies from the unclaimed bin!"],
          { :complete => true }
        ]],
        ["Tell him four eels a day is impressive.", [
          [:ROMAN, :surprised, "...It was five on the Sunday."],
          [:ROMAN, :annoyed, "I didn't have to tell you that. Why did I tell you that? Give it here."],
          [:LOST_CLERK, :happy, "Glad it found its owner! Take these two Rare Candies!"],
          { :complete => true }
        ]]
      ] }
    ],
    :after => [
      [:LOST_CLERK, :happy, "First morning all Festival with zero eel receipts in the lost-property box!"]
    ]
  }
})

#===============================================================================
# 38. The Pavilion Line (Ch20, Court of Eight Pavilions, 499)
#===============================================================================
tr.quest(:CR_DELEGATION_DISPUTE, {
  :trial => :CROWNHAVEN, :title => "The Pavilion Line", :giver => "Clerk-Superior Amadeus Fenwright", :map => 499,
  :where => "the Court of Eight Pavilions", :rank => 2, :points => 3, :rec_level => 92, :chapter => 19,
  :unlock => "badges >= 18 && choice(:ch12_ruin_ponr) != :ruin", :board => true, :tags => [:politics, :comedy],
  :summary => "Ashkaar's pavilion is four inches over the line into Isenmar's. Neither delegation will speak to the other. Both will speak to you.",
  :steps => { :ask => "Carry messages between the Ashkaar and Isenmar pavilions.",
              :settle => "Settle the four inches." },
  :reward => { :items => [[:PPMAX, 1]] },
  :touches => "War outcome flavour",
  :scenes => {
    :offer => [
      [:FENWRIGHT, :panic, "A diplomatic catastrophe! Ashkaar's tent peg sits four inches across the chalk line into Isenmar's pavilion plot!"],
      [:FENWRIGHT, :sad, "Neither herald will speak to the other — and every polite note I send somehow gets translated into an insult! Please mediate before they uproot the tea-tables!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :settle },
      "Ashkaar says Isenmar 'measures like frostbitten snow-gnomes'. Isenmar replies Ashkaar 'pitches tents like drunk Salamence'. Both sides refuse to move a single peg.",
      { :choice => [:FENWRIGHT, :panic, "Neither tent will budge an inch! What do we do?!"], :cancel => 2, :options => [
        ["Grab a wet sponge and chalk, wipe the line, and redraw it four inches to the left.", [
          { :se => "Anim/HealBell" },
          "You scrub off the old chalk line and draw a fresh, razor-straight boundary four inches over. Neither tent moves; both pavilions are now 100% legal.",
          [:FENWRIGHT, :shocked, "...You moved THE LINE instead of the tents?! That violates seventeen sub-clauses of Protocol Nine!"],
          [:FENWRIGHT, :happy, "Wait — BOTH delegations just signed off and invited each other for smoked fish! The Palace just promoted me! Take this PP Max, you magnificent menace!"],
          { :complete => true }
        ]],
        ["Order Ashkaar to re-pitch their entire silk pavilion.", [
          [:FENWRIGHT, :panic, "They threatened to roast my clipboard! Think simpler — what if we move the CHALK LINE instead of the tents?"]
        ]],
        ["Let them shout a minute longer.", [
          [:FENWRIGHT, :sad, "My nerves can't take much more shouting!"]]
        ]
      ] }
    ],
    :after => [
      [:FENWRIGHT, :happy, "I keep a spare piece of chalk in my waistcoat now — solves eighty percent of Crownhaven politics."]
    ]
  }
})

#===============================================================================
# 39. Invitations to the Masque (Ch20, Basilica Close, 483)
#===============================================================================
tr.quest(:CR_MASQUE_INVITES, {
  :trial => :CROWNHAVEN, :title => "Invitations to the Masque", :giver => "the Basilica steward", :map => 483,
  :where => "the Basilica Close", :rank => 2, :points => 3, :rec_level => 92, :chapter => 19,
  :unlock => "badges >= 18 && choice(:ch12_ruin_ponr) != :ruin", :board => true, :tags => [:delivery, :social],
  :summary => "Deliver eight invitations to the Night of Masques. One recipient doesn't exist. One is dead. One is you.",
  :steps => { :ask => "Deliver the eight Masque invitations around Crownhaven.",
              :last => "The last invitation has your name on it." },
  :reward => { :items => [[:RARECANDY, 2]] },
  :touches => "Night of Masques staging",
  :scenes => {
    :offer => [
      [:BASILICA_STEW, :neutral, "Eight gilded envelopes remain for tonight's Night of Masques. Every courier is busy polishing chandeliers — would you carry them round the Close?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:BASILICA_STEW, :neutral, "Ready to deliver the eight Masque invitations across the delegations?"], :cancel => 1, :options => [
        ["Deliver the envelopes round the Basilica Close.", [
          { :step => :last },
          "Five envelopes land cleanly in the hands of smiling Wardens and envoys. Envelope Six is addressed to 'The Keeper of the Eighteenth Plate'. There isn't one. There's an empty marble plinth, and a very old habit.",
          "Envelope Seven bears a faded silver name: 'ALTHEA GREAVES'. Warden Ysolde stops dead beside the colonnade when she sees it in your hand.",
          [:YSOLDE, :sad, "...They still print one for her every year, out of habit. She kept Gravenmoor's lantern for forty winters before she passed me the wick. Leave it by the Basilica candles. She'd laugh at the gold ink."],
          "Only Envelope Eight remains: heavy wax seal, and your own name, spelled right for once.",
          [:BASILICA_STEW, :happy, "All eight accounted for — and we'll see you beneath the lanterns tonight. Take these two Rare Candies with the Basilica's thanks."],
          { :complete => true }
        ]],
        ["I'll deliver them shortly.", [
          [:BASILICA_STEW, :neutral, "Before sunset if you please — the orchestra tunes at dusk."]]
        ]
      ] }
    ],
    :after => [
      [:BASILICA_STEW, :happy, "The candle beside Althea's unopened card burned clear till morning."]
    ]
  }
})

#===============================================================================
# 40. The Treasurer's Other Ledger (Ch20, Accord Palace, 486)
#===============================================================================
tr.quest(:CR_HOLLIS_LEDGER, {
  :trial => :CROWNHAVEN, :title => "The Treasurer's Other Ledger", :giver => "an anonymous petition", :map => 486,
  :where => "the Accord Palace", :rank => 3, :points => 4, :rec_level => 90, :chapter => 19,
  :unlock => "badges >= 18 && choice(:ch12_ruin_ponr) != :ruin", :board => true, :tags => [:mystery, :stealth, :politics],
  :summary => "An unsigned petition, sealed with all eighteen kingdom seals: Treasurer Stoke keeps a second ledger.",
  :steps => { :ask => "Find the Treasurer's second ledger in the Accord Palace.",
              :choose => "Who gets the ledger?" },
  :reward => { :money => 12000 },
  :touches => "ACCORD / :MERIDIAN standing (2026-12-24: he was Chancellor Hollis; Commander Hollis of the Mandate is somebody else)",
  :scenes => {
    :offer => [
      "An unsigned parchment rests on the petition desk, stamped carefully with all eighteen kingdom wax seals: 'Treasurer Stoke keeps a second, private ledger behind the blue tapestry in his reception study.'",
      [:FENWRIGHT, :sad, "...Ah. You found my unsigned petition. I've left one on that desk every Festival for thirty years waiting for someone brave enough to pick it up."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :choose },
      "While the palace string quartet plays loud in the ballroom, you slip behind the blue velvet tapestry and pull a bound black account book from Stoke's hidden wall-safe — listing decades of kickbacks, rigged grain levies, and silent Directorate payoffs.",
      { :choice => "You hold Treasurer Stoke's second ledger. Who gets it?", :cancel => 3, :options => [
        ["Hand it straight to the Accord Council and Clerk-Superior Fenwright! (Accord+2, Harmony+1)", [
          { :effects => "ACCORD+2 RES+1" },
          [:FENWRIGHT, :happy, "Thirty years of waiting — and tonight the handcuffs click! The Crown Treasury awards a $12,000 whistleblower bounty, every copper earned!"],
          { :complete => true }
        ]],
        ["Publish copies straight to Crownhaven's street printers!", [
          { :effects => "HOLLOW+2" },
          [:FENWRIGHT, :shocked, "Every baker and docker in Crownhaven is reading Stoke's figures over breakfast! Bold — very bold! Here is your $12,000 stipend."],
          { :complete => true }
        ]],
        ["Turn it quietly over to the Directorate's compliance desk as leverage. (Directorate+2)", [
          { :effects => "MERIDIAN+2" },
          [:FENWRIGHT, :sad, "The Directorate will bury the pages that name them — though Stoke is still finished. Here's your $12,000 fee."],
          { :complete => true }
        ]],
        ["Hide the ledger in your bag for a moment.", [
          [:FENWRIGHT, :sad, "Don't sit on it long — Stoke checks that wall-safe every midnight."]]
        ]
      ] }
    ],
    :after => [
      [:FENWRIGHT, :happy, "Treasurer Stoke's desk is already being cleared out. Thirty years worth the wait!"]
    ]
  }
})

#===============================================================================
# 41. An Old Man's Errand (Ch20, Memorial Garden, 489)
#===============================================================================
tr.quest(:CR_VALENS_ERRAND, {
  :trial => :CROWNHAVEN, :title => "An Old Man's Errand", :giver => "the old gardener", :map => 489,
  :where => "the Memorial Garden", :rank => 3, :points => 4, :rec_level => 90, :chapter => 19,
  :unlock => "badges >= 18 && choice(:ch12_ruin_ponr) != :ruin", :board => true, :tags => [:kindness],
  :summary => "The Memorial Garden's old gardener would like something fetched that he can't bend down to pick up any more.",
  :steps => { :ask => "Find the stone the gardener means in the Memorial Garden.",
              :give => "Bring it to him." },
  :reward => { :items => [[:PPMAX, 1]], :effects => "RES+1" },
  :touches => "The Glassfall, from somebody who was only there for the hedges (2026-12-24; it was Sovereign Valen, who is dead in this story)",
  :scenes => {
    :offer => [
      [:OLD_GARDENER, :neutral, "You've got good knees. I had good knees. They stopped cooperating three winters ago."],
      [:OLD_GARDENER, :neutral, "Down by the third willow there's a small flat river-stone. AF 290, it says, if the moss hasn't had it. Would you pick it up and bring it to my bench?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:OLD_GARDENER, :neutral, "Third willow, by the pool. Not the second one. The second one's Mrs Aldous."], :cancel => 1, :options => [
        ["Fetch the river-stone from the third willow.", [
          { :step => :give },
          { :se => "Anim/HealBell" },
          "It's a slate, no bigger than a hand. Somebody has cut a date into it, and a name, and then a pair of garden shears, quite badly.",
          [:OLD_GARDENER, :sad, "...There. Thank you. I cut that. I'm better with hedges."],
          [:OLD_GARDENER, :neutral, "We'd done the roses for the last day. She went up to the front to see if you could see them from the good places. I said I'd mind the barrow."],
          [:OLD_GARDENER, :neutral, "They keep it lovely, the forty in there. Marble, all their names. She's on it, spelled right. But she'd have wanted one with shears."],
          { :complete => true }
        ]],
        ["Give me a minute.", [
          [:OLD_GARDENER, :neutral, "I'm not going anywhere. That's rather the trouble."]]
        ]
      ] }
    ],
    :after => [
      [:OLD_GARDENER, :neutral, "If you're ever up there yourself, in front of everybody, have a look at the roses for me. I never did find out if you could see them."]
    ]
  }
})

#===============================================================================
# 42. Hand of the Accord (Ch21, Hall of Petitions, 496 — Postgame Final Trial)
#===============================================================================
tr.quest(:CR_ACCORD_CHAMPIONS, {
  :trial => :CROWNHAVEN, :title => "Hand of the Accord", :giver => "Clerk-Superior Amadeus Fenwright", :map => 496,
  :where => "the Hall of Petitions", :rank => 5, :points => 5, :rec_level => 95, :chapter => 21,
  :unlock => "switch(160)", :board => true, :tags => [:final_trial, :gauntlet],
  :summary => "Answer one petition from every kingdom in a single day. Each is a battle. Each Warden who still speaks to you sends one.",
  :steps => { :ask => "Answer the eight kingdom petitions (postgame Warden rematch gauntlet).",
              :hand => "Receive the Hand of the Accord." },
  :reward => { :items => [[:MASTERBALL, 1]] },
  :touches => "Postgame Warden's Gauntlet (S160)",
  :scenes => {
    :offer => [
      [:FENWRIGHT, :happy, "Champion! The highest post-Festival rite of the Hall of Petitions is open: Hand of the Accord!"],
      [:FENWRIGHT, :neutral, "Eight consecutive exhibition bouts — one champion Warden representing each of Velmora's eight Trial Halls, healed cleanly between petitions. Ready to answer all eight?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:FENWRIGHT, :neutral, "Step onto the Hall of Petitions floor for the 8-Kingdom Warden Gauntlet? (Full heal between bouts.)"], :cancel => 1, :options => [
        ["Answer all eight Kingdom Petitions!", [
          [:FENWRIGHT, :happy, "Petition 1 — Elowen's Quiet Way: Warden Celestine!"],
          { :trainer => [:LEADER_CELESTINE, "Celestine", 98], :field => :FLOWER_GARDEN, :won => [
            { :heal => true },
            [:FENWRIGHT, :happy, "Petition 2 — Isenmar's Great Tally: Warden Anja!"],
            { :trainer => [:LEADER_ANJA, "Anja", 98], :field => :FROZEN_LAKE, :won => [
              { :heal => true },
              [:FENWRIGHT, :happy, "Petition 3 — Zenith's Prize Exchange: Warden Rook!"],
              { :trainer => [:LEADER_ROOK, "Rook", 98], :field => :NEON_GRID, :won => [
                { :heal => true },
                [:FENWRIGHT, :happy, "Petition 4 — Nadir's Deep Ledger: Warden Corvin!"],
                { :trainer => [:LEADER_CORVIN, "Corvin", 98], :field => :CORROSIVE_MIRE, :won => [
                  { :heal => true },
                  [:FENWRIGHT, :happy, "Petition 5 — Ashkaar's Crucible: Warden Sigrun!"],
                  { :trainer => [:LEADER_SIGRUN, "Sigrun", 98], :field => :DRAGONS_DEN, :won => [
                    { :heal => true },
                    [:FENWRIGHT, :happy, "Petition 6 — Ossaria's Rolls: Warden Sahar!"],
                    { :trainer => [:LEADER_SAHAR, "Sahar", 98], :field => :DESERT, :won => [
                      { :heal => true },
                      [:FENWRIGHT, :happy, "Petition 7 — Antumbra's Speculum: Warden Ysolde!"],
                      { :trainer => [:LEADER_YSOLDE, "Ysolde", 98], :field => :HOLLOW_CATHEDRAL, :won => [
                        { :heal => true },
                        [:FENWRIGHT, :happy, "Final Petition — Crownhaven's Accord: Warden Kaito!"],
                        { :trainer => [:LEADER_KAITO, "Kaito", 98], :field => :PRISM_ARENA, :won => [
                          { :step => :hand },
                          { :se => "Anim/HealBell" },
                          [:FENWRIGHT, :happy, "EIGHT FOR EIGHT! Every kingdom hall stands on its feet! Take the Accord's Master Ball — you are officially Hand of the Accord!"],
                          { :complete => true }
                        ], :lost => [[:FENWRIGHT, :sad, "Kaito held the final gate! Catch your breath and try the gauntlet again anytime."]] }
                      ], :lost => [[:FENWRIGHT, :sad, "Ysolde's bells rang out! Heal up and re-enter anytime."]] }
                    ], :lost => [[:FENWRIGHT, :sad, "Sahar's dunes held firm! Regroup and challenge again."]] }
                  ], :lost => [[:FENWRIGHT, :sad, "Sigrun's dragons proved fierce! Return whenever you're ready."]] }
                ], :lost => [[:FENWRIGHT, :sad, "Corvin's mire bogged you down! Re-enter anytime."]] }
              ], :lost => [[:FENWRIGHT, :sad, "Rook shorted out that round! Try again anytime."]] }
            ], :lost => [[:FENWRIGHT, :sad, "Anja's frost held the floor! Warm up and challenge again."]] }
          ], :lost => [[:FENWRIGHT, :sad, "Celestine's opening petition took the win! Re-enter whenever you're ready."]] }
        ]],
        ["Let me prepare my Champion team first.", [
          [:FENWRIGHT, :neutral, "All eight halls await your word, Champion."]]
        ]
      ] }
    ],
    :after => [
      [:FENWRIGHT, :happy, "Hand of the Accord — all eight kingdoms still trade stories of your single-day sweep!"]
    ]
  }
})

#===============================================================================
# 43. The Meteor Champion (Ch22, Ferrow Lighthouse, 105 — Lin Superboss Cameo)
#===============================================================================
tr.quest(:CR_LIN, {
  :trial => :CROWNHAVEN, :title => "The Meteor Champion", :giver => "a petition in a hand nobody recognises", :map => 105,
  :where => "Ferrow Lighthouse", :rank => 4, :points => 5, :rec_level => 100, :chapter => 22,
  :unlock => "switch(160)", :board => true, :tags => [:cameo, :superboss],
  :summary => "A petition arrives from nowhere: 'Come back to where you landed.'",
  :steps => { :ask => "Go back to Ferrow's Landing lighthouse.",
              :fight => "She is waiting at the lamp." },
  :reward => { :items => [[:ABILITYPATCH, 1]] },
  :touches => "CAMEOS.md #8 (FESTIVAL_LIN superboss)",
  :scenes => {
    :offer => [
      "An unsealed sheet of stiff black card sits beneath the Ferrow Lighthouse lamp: 'Come back to where you landed. Bring your real six. — L.'",
      [:LIN, :neutral, "Took you long enough. Nice little region you pulled back from the brink — let's see if you actually earned the crown, or just got lucky."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:LIN, :neutral, "Ready to face the Meteor Champion at Level 100 beneath the lighthouse lamp?"], :cancel => 1, :options => [
        ["Face Lin in battle!", [
          { :step => :fight },
          { :trainer => [:FESTIVAL_LIN, "Lin", 1], :field => :PRISM_ARENA,
            :won => [
              [:LIN, :happy, "...Heh. Alright. Not lucky at all. Keep that edge — worlds like yours don't stay quiet for long."],
              "She flicks a gleaming Ability Patch cleanly into your palm and steps back into the lighthouse sea-mist.",
              { :complete => true }
            ],
            :lost => [
              [:LIN, :neutral, "That's it? Come back up the stairs when your team can actually take a hit."]
            ] }
        ]],
        ["Give me a minute to check my team.", [
          [:LIN, :neutral, "Sure. The fog's nice up here anyway."]]
        ]
      ] }
    ],
    :after => [
      [:LIN, :happy, "Not many champions take a set off me on the first stairhead. See you in the next world."]
    ]
  }
})
