#===============================================================================
# Prismfall Trials - 123a Hand-Crafted Catalogue Quests: Elowen, Isenmar & Zenith
#-------------------------------------------------------------------------------
# Replaces all remaining Elowen (3), Isenmar (3), and Zenith (4) catalogue stubs
# from 120_Quests_Catalogue.rb with full interactive scenes, puzzles, battles,
# moral choices, and dynamic story reactivity.
#===============================================================================
tr = Prismfall::Trials
tr::SPEAKERS.merge!({
  :ROYAL_KEEPER   => "Keeper of Small Creatures",
  :ROOT_LAUNDRESS => "Rootward Laundress",
  :ROOT_MOURNER   => "Hollow Mourner",
  :LODGE_KEEPER   => "Snowbriar Lodge-Keeper",
  :NET_MENDER     => "Net Row Mender",
  :ICEWALL_GUARD  => "Icewall Checkpoint Guard",
  :BERSI_GULLSONG => "Bersi Gullsong",
  :LAMP_TENDER    => "Lowlight Lamp-Tender",
  :ARCADE_MGR     => "Lumen Arcade Manager",
  :ANCHOR_PILOT   => "Anchor-Smithy Pilot",
  :EMBARGO_INSP   => "Directorate Inspector",
  :ODALYS_VENN    => "Registrar Odalys Venn",
  :ARCADE_CLERK   => "Arcade Clerk",
  :ARCADE_SHOPPER => "Shopper"
})

#===============================================================================
# 1. Gerald (Ch10, Royal Chase, 682)
#===============================================================================
tr.quest(:EL_GERALD, {
  :trial => :ELOWEN, :title => "Gerald", :giver => "the Queen's Keeper of Small Creatures", :map => 682,
  :where => "the Royal Chase", :rank => 3, :points => 3, :rec_level => 56, :chapter => 10,
  :unlock => "badges >= 8 && switch(126)", :board => true, :tags => [:chase, :comedy, :event_mon],
  :summary => "Queen Maelis's named Scatterbugs have escaped into the Royal Chase. Each one has a personality file. Gerald's is four pages long.",
  :steps => { :ask => "Find the six escaped royal Scatterbugs using their personality files.",
              :gerald => "Only Gerald is left. Gerald does not want to be found." },
  :reward => { :pokemon => :EL_GERALD, :items => [[:SHINYSTONE, 1]] },
  :touches => "Elowen Crown favour (flavour); Queen Maelis comedy",
  :scenes => {
    :offer => [
      [:ROYAL_KEEPER, :panic, "Disaster! Her Majesty's six named Scatterbugs slipped the royal velvet carry-case during the Chase!"],
      [:ROYAL_KEEPER, :sad, "Each has a formal personality dossier. Doris, Percival, Barnaby, Winifred, Pip — and Gerald. Gerald's dossier is four pages long."],
      [:ROYAL_KEEPER, :neutral, "Please — help me deduce where the little aristocrats are hiding before Queen Maelis asks why her teacup is moving!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:ROYAL_KEEPER, :neutral, "Dossier 1 — Doris: 'Refuses damp moss; insists on sun-warmed flagstone.' Where do we check?"], :cancel => 2, :options => [
        ["The sunlit hearth-stones outside the lodge.", [
          { :se => "GUI naming confirm" },
          "Doris is sprawled on the warmest limestone slab like a tiny furry duke. One down!"
        ]],
        ["The shady creek bed.", [
          [:ROYAL_KEEPER, :sad, "Nothing but wet frogs! Check somewhere warm and dry — let's try the lodge stones instead."],
          "Sure enough, Doris is sunbathing by the warm hearth-stones. One down!"
        ]],
        ["I'll read the files later.", [
          [:ROYAL_KEEPER, :panic, "Hurry back — Gerald's file says he bears grudges!"],
          { :end => true }
        ]]
      ] },
      { :choice => [:ROYAL_KEEPER, :neutral, "Dossier 2 — Percival: 'Despises the colour blue; will hide under anything crimson or gold.'"], :cancel => 1, :options => [
        ["Under the crimson velvet hunting banner.", [
          { :se => "GUI naming confirm" },
          "Percival peeks out from the crimson hem — along with Barnaby, Winifred, and Pip, who followed him for snacks! Five found!"
        ]],
        ["Inside the blue rainwater barrel.", [
          [:ROYAL_KEEPER, :sad, "Percival wouldn't go near blue if you offered him a berry tart! Look under the crimson banner instead."],
          "There they are — Percival, Barnaby, Winifred, and Pip bundled in velvet! Five found!"
        ]]
      ] },
      { :step => :gerald },
      [:ROYAL_KEEPER, :sad, "Only Gerald remains. Page four of his dossier reads: 'Believes himself the rightful heir to every shiny hat in Elowen.'"],
      { :choice => "Where is Gerald hiding?", :cancel => 2, :options => [
        ["Inside Queen Maelis's spare crown on the hunting-lodge stand.", [
          { :se => "Anim/HealBell" },
          "You lift the gilded circlet an inch. A Fancy-pattern Scatterbug stares up from the velvet cushion with regal indignation.",
          [:ROYAL_KEEPER, :shocked, "IN HER MAJESTY'S CROWN! Oh, my nerves—!"],
          [:ROYAL_KEEPER, :happy, "Look at him climbing onto your sleeve! Take Gerald and this Shiny Stone — the palace isn't ready for his ambitions."],
          { :complete => true }
        ]],
        ["Under the butler's boots.", [
          [:ROYAL_KEEPER, :neutral, "Beneath Gerald's station! Think shinier — check the royal stand inside the lodge!"],
          "Sure enough, Gerald is seated squarely inside the spare crown on its stand, staring down his antennae at you.",
          [:ROYAL_KEEPER, :happy, "He likes your nerve! Please take Gerald — and this Shiny Stone — before he tries to tax the kitchen staff."],
          { :complete => true }
        ]],
        ["Give me a minute to brace for Gerald.", [
          [:ROYAL_KEEPER, :sad, "I'll guard the velvet cage while you prepare."]]
        ]
      ] }
    ],
    :after => [
      [:ROYAL_KEEPER, :happy, "Doris and the rest are back on velvet cushions, and Her Majesty never noticed the missing half-hour. How is Gerald treating you?"]
    ]
  }
})

#===============================================================================
# 2. The Rootward Wake (Ch10, Rootward Slums, Verdance, 296)
#===============================================================================
tr.quest(:EL_ROOTWARD_WAKE, {
  :trial => :ELOWEN, :title => "The Rootward Wake", :giver => "a Rootward laundress", :map => 296,
  :where => "the Rootward slums, Verdance", :rank => 3, :points => 3, :rec_level => 56, :chapter => 10,
  :unlock => "badges >= 8", :board => true, :tags => [:spiritual, :kindness],
  :summary => "In Verdance nothing rots, so nothing is ever properly buried. The Rootward wants one funeral done right.",
  :steps => { :ask => "Gather the three things an old Elowen wake needs.",
              :wake => "Hold the wake at the Rootward's dead well." },
  :reward => { :items => [[:CLEANSETAG, 1], [:TM20, 1]], :effects => "RES+1" },
  :touches => "Resonance; Rowan's theme ('everything that grows must be allowed to die')",
  :scenes => {
    :offer => [
      [:ROOT_LAUNDRESS, :sad, "Under the Bride Tree's bloom, nothing rots — not a leaf, not a flower, not a grief. Folks here forget how to say goodbye."],
      [:ROOT_LAUNDRESS, :neutral, "Old Elowen wakes asked for three plain things: a tallow candle allowed to burn down, a wildflower picked outside Verdance so it can wilt, and a pre-Bleed song."],
      [:ROOT_LAUNDRESS, :sad, "Will you help us gather them and hold one honest funeral at the Rootward's dead well?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:ROOT_LAUNDRESS, :neutral, "Are you ready to bring the candle, the wilted outside bloom, and the quiet song to the dead well?"], :cancel => 1, :options => [
        ["Hold the wake at the dead well.", [
          { :step => :wake },
          { :se => "Anim/HealBell" },
          "You set the plain tallow wick on the well-coping and lay a wilted roadside daisy beside it. For the first time in years, petals curl brown inside Verdance.",
          { :script => proc { |_ctx| Pokemon.play_cry(:PHANTUMP, 0) rescue nil } },
          "A wild Phantump drifts down from the eaves, folds its leafy cloak neatly, and sits in silence beside the mourners while the old hymn rises.",
          { :if => "switch(124)", :then => [
            [:ROOT_MOURNER, :sad, "Rowan used to say everything that grows has to be allowed to end. Didn't think I'd hear someone prove it right under the Queen's own roots."]
          ] },
          "The candle gutters down to warm wax and goes out cleanly. Nobody rushes to relight it.",
          [:ROOT_LAUNDRESS, :happy, "There. One honest goodbye. Take this Cleanse Tag and TM20 — the Rootward won't forget you stood with us."],
          { :complete => true }
        ]],
        ["Give me a moment first.", [
          [:ROOT_LAUNDRESS, :neutral, "The well isn't going anywhere. Come back when your hands are quiet."]]
        ]
      ] }
    ],
    :after => [
      [:ROOT_LAUNDRESS, :happy, "The Phantump still visits the dead well at dusk. Folks leave wilted meadow flowers for it now."]
    ]
  }
})

#===============================================================================
# 3. What the Bride Tree Hears (Ch10, Heartgarden, Verdance, 294)
#===============================================================================
tr.quest(:EL_EVER_BLOOM, {
  :trial => :ELOWEN, :title => "What the Bride Tree Hears", :giver => "Juno", :map => 294,
  :where => "the Heartgarden, Verdance", :rank => 3, :points => 4, :rec_level => 58, :chapter => 10,
  :unlock => "badges >= 9", :board => true, :tags => [:bond, :spiritual, :event_mon],
  :summary => "Juno wants to know whether her Aunt Elin can still hear her. The Quiet Way says the Root carries voices. Juno says she'd like proof.",
  :steps => { :ask => "Help Juno carry a message to the Bride Tree the old way: by root, not by word.",
              :roots => "Follow the Heartgarden roots down to the place where they listen." },
  :reward => { :pokemon => :EL_EVER_BLOOM, :effects => "JUNO+2" },
  :touches => "Juno bond (+2); Elin / Homecoming foreshadowing",
  :scenes => {
    :offer => [
      [:JUNO, :sad, "Everyone in Elowen says the Bride Tree's roots carry voices all the way to the sleepers. That Aunt Elin can still hear us."],
      [:JUNO, :neutral, "I'm tired of people saying it like a proverb. Come down to the listening roots with me — I want to know for sure."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :roots },
      "Beneath the Heartgarden arch, pale luminescent roots braid through the soil like harp strings.",
      [:JUNO, :neutral, "First try — I'll press a fresh flower-seed packet against the bark."],
      "Nothing. Only the damp hush of garden earth.",
      { :choice => [:JUNO, :sad, "Seeds aren't personal enough. What should we lay against the listening root?"], :cancel => 2, :options => [
        ["Tell Juno to place her own dried bouquet against the root.", [
          { :se => "Anim/HealBell" },
          "Juno unties the ribbon from her wrist and presses her travel-worn bouquet to the pale wood.",
          { :wait => 0.5 },
          "Three slow heartbeats pass — then the roots hum back, soft and clear, the exact cadence of Aunt Elin's childhood counting rhyme.",
          [:JUNO, :shocked, "...That's her! That's the rhyme she used to count petals with when I couldn't sleep!"],
          [:JUNO, :happy, "She hears us. She's really still in there!"],
          { :script => proc { |_ctx| Pokemon.play_cry(:FLOETTE, 0) rescue nil } },
          "A single white blossom detaches from the canopy overhead and drifts down — a White Flower Floette nestled right inside its petals.",
          [:JUNO, :happy, "Look — the Bride Tree answered back! Let's name it Ever-Bloom. Take care of it for both of us, okay?"],
          { :complete => true }
        ]],
        ["Try tapping a rhythm on the bark yourself.", [
          "The root echoes your tap flatly — wood answering wood, not memory.",
          [:JUNO, :neutral, "Wait... it answers what belongs to HER. My bouquet — Aunt Elin tied this ribbon."],
          { :se => "Anim/HealBell" },
          "When Juno presses her bouquet to the root, the entire grove hums back the counting rhyme.",
          [:JUNO, :happy, "She heard me! Look — a white Floette floated down from the blossoms! Take Ever-Bloom with you — thank you for coming down here with me."],
          { :complete => true }
        ]],
        ["Let's sit here a minute before trying.", [
          [:JUNO, :sad, "Okay... take a breath with me, then we'll listen again."]]
        ]
      ] }
    ],
    :after => [
      [:JUNO, :happy, "Whenever I get scared about Crownhaven, I remember how the roots hummed back. Ever-Bloom's proof we're bringing her home."]
    ]
  }
})

#===============================================================================
# 4. The White Stag (Ch11, Snowbriar, 710)
#===============================================================================
tr.quest(:IS_WHITE_STAG, {
  :trial => :ISENMAR, :title => "The White Stag", :giver => "the lodge-keeper", :map => 710,
  :where => "Snowbriar", :rank => 2, :points => 3, :rec_level => 60, :chapter => 11,
  :unlock => "badges >= 9", :board => true, :tags => [:chase, :event_mon, :politics, :borderland],
  :summary => "A white stag has been seen in the royal hunting woods. Elowen law says it's the Crown's. The trappers say it's nobody's.",
  :steps => { :ask => "Track the white stag through the Northern Rimewood.",
              :choose => "You've cornered it. Whose law do you follow?" },
  :reward => { :money => 4000 },
  :touches => "Elowen vs Isenmar clan rights",
  :scenes => {
    :offer => [
      [:LODGE_KEEPER, :neutral, "A winter-coated white stag has crossed the pine boundary into the Northern Rimewood at dawn."],
      [:LODGE_KEEPER, :neutral, "Elowen's charter says any white hart belongs to the Crown. Isenmar's trappers say the snow belongs to nobody. Track it down and decide which law holds."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:LODGE_KEEPER, :neutral, "Fresh hoofprints lead into the frost-silver birches at first light. Follow the tracks?"], :cancel => 1, :options => [
        ["Track all four dawn sightings into the birch hollow.", [
          { :step => :choose },
          { :se => "Anim/Ice1" },
          "First sighting: breath steaming above a frozen brook. Second: pale antlers vanishing past a trapper's snare. Third: a clear jump over a fallen fir.",
          "Fourth sighting: in a quiet clearing of untouched snow stands the winter Sawsbuck — calm, silver-flanked, watching you without fear.",
          { :choice => "You have cornered the White Stag. Whose law do you follow?", :cancel => 2, :options => [
            ["Challenge the White Stag under hunter's rite (battle & catch).", [
              { :event_battle => :IS_WHITE_STAG,
                :caught => [
                  [:LODGE_KEEPER, :happy, "Caught cleanly by your own hand! Even the Crown rangers can't argue with a fair bond. Here's your tracker's purse."],
                  { :complete => true }
                ],
                :won => [
                  "The stag bows its antlered head once, kicks up a veil of sparkling powder, and bounds safely back into the deep Rimewood.",
                  [:LODGE_KEEPER, :happy, "Tested and let run — honest Isenmar fashion. Take your tracker's fee."],
                  { :complete => true }
                ],
                :fled => [
                  "You lower your Poké Ball and step back into the pines."
                ],
                :lost => [
                  [:LODGE_KEEPER, :sad, "Frostbite and sharp hooves! Warm up by the hearth and track it again when you're ready."]
                ] }
            ]],
            ["Report its trail to Elowen's Crown Lodge (+3 Elowen Trial points).", [
              { :points => [:ELOWEN, 3] },
              [:LODGE_KEEPER, :neutral, "The Crown's gamekeepers will mark the hollow a protected sanctuary under royal seal. Elowen owes you a favour."],
              { :complete => true }
            ]],
            ["Quietly bring the trappers' children to see it once, then let it go (+2 Harmony).", [
              { :se => "Anim/HealBell" },
              "Three bundled children peer over the snowbank, wide-eyed, while the white stag pauses ten paces away before melting back into the trees.",
              { :effects => "RES+2" },
              [:LODGE_KEEPER, :happy, "Neither Crown's nor trappers' — just a sight those kids will tell their own grandchildren about. Take your purse, friend."],
              { :complete => true }
            ]]
          ] }
        ]],
        ["Not right now.", [
          [:LODGE_KEEPER, :neutral, "Its tracks show clearest right at dawn."]]
        ]
      ] }
    ],
    :after => [
      [:LODGE_KEEPER, :happy, "The border between Elowen and Isenmar feels a touch quieter since the morning of the White Stag."]
    ]
  }
})

#===============================================================================
# 5. The Sinking Quarter (Ch11, Rimeholt, 309)
#===============================================================================
tr.quest(:IS_SINKING_QUARTER, {
  :trial => :ISENMAR, :title => "The Sinking Quarter", :giver => "a net-mender of Net Row", :map => 309,
  :where => "the Sinking Quarter, Rimeholt", :rank => 3, :points => 4, :rec_level => 64, :chapter => 11,
  :unlock => "badges >= 10", :board => true, :tags => [:escort, :war],
  :summary => "After the Thaw, the lower town is going under. Three families won't leave without their boat, their grandmother and their Lapras, in that order.",
  :steps => { :ask => "Escort the three families up to the Icewall Gate before the tide.",
              :gate => "Get them past the Thane's martial-law checkpoint." },
  :reward => { :items => [[:EXPCANDYL, 2]] },
  :touches => "Refugee arc (S168 ISENMAR_MARTIAL_LAW); Thane / Anja politics",
  :scenes => {
    :offer => [
      [:NET_MENDER, :panic, "The Thaw tide is swallowing Net Row! Three families down by the pilings refuse to move without their dory, their gran, and their Lapras!"],
      [:NET_MENDER, :sad, "Even if we get them across the cracking floes, the Thane's martial-law checkpoint at Icewall Gate is turning lower-town folk back. Please — help me get them out!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:NET_MENDER, :panic, "The ice floes are groaning! Which order do we ferry them across the thin channel?"], :cancel => 2, :options => [
        ["Put Grandmother in the dory first, have Lapras steady the hull, and haul the families behind!", [
          { :se => "Anim/Water1" },
          "Lapras glides smoothly beside the dory's beam, taking the weight off the cracking floes while every family crosses dry-shod!",
          { :step => :gate },
          [:ICEWALL_GUARD, :angry, "Halt! Thane's martial-law decree: no lower-quarter carts past Icewall Gate without requisition papers!"],
          { :choice => "How do you get the three families through the checkpoint?", :cancel => 2, :options => [
            ["Invoke Warden Anja's personal guarantee for the refugees.", [
              [:ICEWALL_GUARD, :shocked, "...Warden Anja's seal? Tch — if she wants to answer to the Thane for these three families, that's on her head. Open the bar!"],
              { :effects => "RES+1" },
              [:NET_MENDER, :happy, "All three families are safe inside the warm wall! Take these Exp. Candies — every one of us owes you our lives."],
              { :complete => true }
            ], "badges >= 10"],
            ["Slip the checkpoint officer $1,500 'harbour transit toll'.", [
              { :pay => 1500 },
              [:ICEWALL_GUARD, :neutral, "Hmph. Transit tariff logged. Move along before the next patrol arrives."],
              [:NET_MENDER, :happy, "Cost you coin, not blood — and every soul made it through! Take these Exp. Candies with our thanks."],
              { :complete => true }
            ]],
            ["Challenge the checkpoint lieutenant to clear the gate!", [
              { :trainer => [:MERIDIAN_DIRECTORATE, "Lieutenant", 58], :field => :FROZEN_LAKE,
                :won => [
                  [:ICEWALL_GUARD, :shocked, "Gah—! Fine, fine! Get your dory and your Lapras inside the gate before the whole pier sinks!"],
                  [:NET_MENDER, :happy, "You stood right in front of the pikes for Net Row! Take these Exp. Candies — we won't forget it."],
                  { :complete => true }
                ],
                :lost => [
                  [:NET_MENDER, :sad, "Patch your team up quick — Lapras is holding the dory steady until we try the gate again!"]
                ] }
            ]]
          ] }
        ]],
        ["Rush the heavy dory straight across alone first.", [
          [:NET_MENDER, :panic, "Too heavy without Lapras steadying it — the floe cracked! Back onto the pier and try with Lapras alongside!"]
        ]],
        ["Give me a minute to check my team.", [
          [:NET_MENDER, :sad, "Don't wait too long — the tide's rising fast!"]]
        ]
      ] }
    ],
    :after => [
      [:NET_MENDER, :happy, "Gran's got a warm stove up in Upper Rimeholt now, and the dory's dry-docked beside the hall."]
    ]
  }
})

#===============================================================================
# 6. The Saga of the Glass Dunes (Ch15, Skaldfast, 921 — Final Trial)
#===============================================================================
tr.quest(:IS_SAGA_OF_THE_ICE, {
  :trial => :ISENMAR, :title => "The Saga of the Glass Dunes", :giver => "Bersi Gullsong", :map => 921,
  :where => "Skaldfast", :rank => 5, :points => 5, :rec_level => 92, :chapter => 19,
  # On the new story Skaldfast opens in Chapter 13 and the Battle of the Glass Dunes is the end of Chapter 18 (V167
  # RB_CH18_STEP 4), so "you stood on the glass" has to wait for it; nobody sings it for the Ruin route, which never went.
  # There the war is always stopped by then (the ceasefire, or the line you held), and the old war flags are never set.
  :unlock => "(badges >= 18 && var(167) >= 4 && choice(:ch12_ruin_ponr) != :ruin) or (!switch(195) && badges >= 13)",
  :board => true, :tags => [:war, :final_trial],
  :summary => "Bersi wants to sing the war. Truthfully, for once. He needs a witness who stood on the glass.",
  :steps => { :ask => "Tell Bersi what really happened on the Glass Dunes.",
              :sing => "Hear the saga in the great hall of Skaldfast." },
  # The reward was :IS_RANK_LAPRAS, the Tally's own rank-5 gift, which this quest's rank gate means you already hold:
  # EventMons.gift hands a Pokemon over once, so the kingdom's final Trial paid nothing (found 2026-12-26). It pays a Throat
  # Spray, which nothing else in the game gives; Bersi's two hand-over lines are stand-ins for Gemini.
  :reward => { :items => [[:THROATSPRAY, 1]] },
  :touches => "War choices (war_climax / war_terms): the saga's words follow what you chose",
  :scenes => {
    :offer => [
      [:BERSI_GULLSONG, :sad, "Twenty years I've sung boast-verses about giants and sea-serpents. Nobody ever quieted their mugs for them."],
      [:BERSI_GULLSONG, :neutral, "Now I want to sing the Glass Dunes straight — no dragons taller than cliffs, no lies. Just what happened out there. You stood on the glass. Tell me true."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:BERSI_GULLSONG, :neutral, "What is the first truth the hall of Skaldfast must hear about the Glass Dunes?"], :cancel => 2, :options => [
        ["Sing of the ordinary people caught between fire and tide — the bone-carters and the snow-folk.", [
          { :step => :sing },
          { :se => "Anim/HealBell" },
          "Bersi lowers his voice instead of raising it. For the first time in thirty winters, every drinking horn in Skaldfast sets down softly.",
          [:BERSI_GULLSONG, :neutral, "'Skaldfast marched onto sand that remembered salt. The flood met the cinder, and the dunes turned to clear green glass beneath boots that only wanted home.'"],
          { :if => "flag(:WAR_STOPPED) || switch(195)", :then => [
            [:BERSI_GULLSONG, :happy, "'And between two drawn banners stood one traveller who refused to feed the fire — and both hosts laid their steel down on the glass.'"]
          ], :else => [
            [:BERSI_GULLSONG, :sad, "'Steel met steel upon the molten plain, and the smoke wrote names neither Dominar nor Thane could unsay before dusk.'"]
          ] },
          "Silence holds the whole timber hall for five long heartbeats — deeper than any cheer.",
          [:BERSI_GULLSONG, :happy, "Hear that quiet? Thirty winters and I never earned a silence like that. Take my honey-pine draught — a witness who speaks straight deserves a voice that carries."],
          { :complete => true }
        ]],
        ["Sing of the pride that marched both legions into the desert in the first place.", [
          { :step => :sing },
          { :se => "Anim/HealBell" },
          "Bersi strikes one bare chord on his harp and sings without flinching of proud banners, empty ration-sleds, and the bone-carters who buried both sides alike.",
          [:BERSI_GULLSONG, :neutral, "Not a single jarl shouted me down. That's what a true saga sounds like."],
          [:BERSI_GULLSONG, :happy, "Keep this honey-pine draught for the next hall that needs telling straight. Skaldfast remembers a tongue that won't flatter kings."],
          { :complete => true }
        ]],
        ["Let me gather my thoughts first.", [
          [:BERSI_GULLSONG, :neutral, "Take your time. Truth shouldn't be hurried."]]
        ]
      ] }
    ],
    :after => [
      [:BERSI_GULLSONG, :happy, "Folks still ask for the Glass Dunes verse at dusk — and nobody talks over the harp anymore."]
    ]
  }
})

#===============================================================================
# 7. Ten Years of Light (Ch6, Shattered Lowlight, 608)
#===============================================================================
tr.quest(:ZE_LOWLIGHT_LAMPS, {
  :trial => :ZENITH, :title => "Ten Years of Light", :giver => "a Lowlight lamp-tender", :map => 181,
  :where => "the Lowlight, Lumen City", :rank => 2, :points => 3, :rec_level => 71, :chapter => 13,
  :unlock => "badges >= 12", :board => true, :tags => [:kindness, :event_mon],
  :summary => "Since the blackout, someone has been lighting small lamps on the Lowlight stairs. Nobody admits to it.",
  :steps => { :ask => "Find who lights the Lowlight lamps.",
              :shrine => "Sit on the Lowlight steps at dusk." },
  :reward => { :pokemon => :ZE_DEX_PICHU, :effects => "RES+1" },
  :touches => "The Rainproof Awning (SQ_DEX_AWNING): the same step, the same dead streetlamp, the same dog",
  :scenes => {
    :offer => [
      [:LAMP_TENDER, :sad, "Ten years I've kept oil in these stairwell lanterns. Nobody ever left me spare wicks."],
      [:LAMP_TENDER, :neutral, "Yet every dusk since the blackout, there's little glass bulbs glowing all the way up the stairs. I never lit them."],
      [:LAMP_TENDER, :neutral, "They always start at the step where young Dex's Yamper sits. Whoever lights them runs at the first echo of a boot."],
      [:LAMP_TENDER, :neutral, "Don't chase it. Whatever it is, it came out of the walls the night the power went, same as the rest of us. Sit with it at dusk instead?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:LAMP_TENDER, :neutral, "Dusk is settling over the stairwells. Sit still on Dex's step?"], :cancel => 1, :options => [
        ["Sit quietly on the step and wait.", [
          { :step => :shrine },
          { :wait => 0.5 },
          { :map => "A soot-streaked Pichu creeps out from behind a brick, dragging a wire bulb bigger than its ear, and sets it down by the Yamper's paw." },
          { :script => proc { |_ctx| Pokemon.play_cry(:PICHU, 0) rescue nil } },
          { :map => "It touches both cheeks to the brass base and lights the bulb gold, then sees your empty, still hands and hops into your palm." },
          [:LAMP_TENDER, :sad, "...So that's our lamplighter. Not anyone's partner. Just a little thing keeping the dark off a dog."],
          [:LAMP_TENDER, :happy, "Guess it decided nobody should have to wait in the dark on their own. Looks like it picked you to walk with."],
          { :complete => true }
        ]],
        ["I'll return at dusk.", [
          [:LAMP_TENDER, :neutral, "Sit real still when you come back. Whoever lights those lamps is shy."]]
        ]
      ] }
    ],
    :after => [
      [:LAMP_TENDER, :happy, "The neighbours light the stair lamps every evening now, so it needn't be one mouse's job."]
    ]
  }
})

#===============================================================================
# 8. Product Recall (Ch5, Lumen Arcade Dept. Store, 183)
#===============================================================================
tr.quest(:ZE_ROTOM_RECALL, {
  :trial => :ZENITH, :title => "Product Recall", :giver => "the Lumen Arcade floor manager", :map => 183,
  :where => "Lumen Arcade Dept. Store", :rank => 2, :points => 3, :rec_level => 39, :chapter => 5,
  :unlock => "badges >= 3", :board => true, :tags => [:chase, :comedy],
  :summary => "Five display appliances have walked off the shop floor. They were not supposed to be able to walk.",
  :steps => { :ask => "Round up the five possessed appliances on both floors.",
              :last => "The last one is hiding in the staff kitchen, pretending to be a kettle." },
  :reward => { :items => [[:EXPCANDYM, 2], [:ROTOMCATALOG, 1]] },
  :touches => "Teaches Rotom forms before the Sluiceworks Rotom; the only Rotom Catalog in the game (Reuben, 2026-12-13)",
  :scenes => {
    :offer => [
      [:ARCADE_MGR, :panic, "Don't step near the toaster aisle. The toaster just bit an auditor."],
      [:ARCADE_MGR, :sad, "Five display appliances walked off the showroom before opening bell. A fan, a mower, a frost-fridge, a washer and an oven."],
      [:ARCADE_CLERK, :shocked, "Sir, the mower just shaved a smiley face into the Home Goods carpet. Please tell me that's abstract art."],
      [:ARCADE_SHOPPER, :panic, "Hey! My soda just winked at me!"],
      [:ARCADE_MGR, :panic, "Directorate warranty doesn't cover possessed kitchenware. Help me corner them before Corporate visits!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:ARCADE_MGR, :panic, "Four of them bolted for the upper aisles! How do we herd a fan, a mower, a fridge and a washer at once?"], :cancel => 2, :options => [
        ["Cut the aisle display power strip so they drop their sparks!", [
          { :se => "Anim/Thunder9" },
          { :map => "Four orange sparks pop out of the fan, mower, fridge and washer and zip up the ceiling vents; the appliances slump onto the return carts." },
          { :script => proc { |_ctx| Pokemon.play_cry(:ROTOM, 0) rescue nil } },
          [:ARCADE_CLERK, :happy, "They dropped like bricks! The washer's still blowing one very dramatic soap bubble."],
          [:ARCADE_MGR, :happy, "Four accounted for! Wait. Where's the oven? It toasted three of my invoices!"],
          { :step => :last },
          { :choice => [:ARCADE_MGR, :neutral, "Staff kitchen. A broom, a toaster... and a tea-kettle humming with orange eyes. Which one?"], :cancel => 1, :options => [
            ["Tap the 'tea-kettle' and offer it a Berry.", [
              { :script => proc { |_ctx| Pokemon.play_cry(:ROTOM, 0) rescue nil } },
              { :map => "The 'kettle' pops back into a red convection oven, hops onto the manager's clipboard and warms his cold coffee with one polite zap." },
              [:ARCADE_MGR, :happy, "Every appliance back, and my coffee's actually hot. You're a miracle worker."],
              [:ARCADE_MGR, :happy, "Take these Exp. Candies, and the showroom's Rotom Catalog. If you ever partner with a Rotom, it can hop into any model in there."],
              { :complete => true }
            ]],
            ["Grab the toaster.", [
              { :map => "Cold sourdough. Behind you the 'kettle' snickers in static; you nab it before it hops off the counter." },
              [:ARCADE_MGR, :shocked, "That's a toaster! ...And you grabbed the kettle on the way back. Fine. Impressive, even."],
              [:ARCADE_MGR, :happy, "All five safe and unscratched. Take these Exp. Candies and our Rotom Catalog, with the Arcade's thanks."],
              { :complete => true }
            ]]
          ] }
        ]],
        ["Chase them one by one on foot.", [
          [:ARCADE_MGR, :panic, "The lawnmower just outran two security guards! Cut the display strip so they can't recharge!"]
        ]],
        ["Give me a second to catch my breath.", [
          [:ARCADE_MGR, :panic, "Quick! The fridge is chasing a customer down escalator two!"]]
        ]
      ] }
    ],
    :after => [
      [:ARCADE_MGR, :happy, "We bolted every floor model down and put out a bowl of berries for the Rotom. Sales are up twelve percent!"]
    ]
  }
})

#===============================================================================
# 9. Cut Loose (Ch12, Anchorhold, 730)
#===============================================================================
tr.quest(:ZE_COURIER, {
  :trial => :ZENITH, :title => "Cut Loose", :giver => "a pilot at the anchor-smithy", :map => 730,
  :where => "Anchorhold", :rank => 3, :points => 4, :rec_level => 64, :chapter => 12,
  :unlock => "badges >= 10", :board => true, :tags => [:delivery, :smuggling, :event_mon],
  :summary => "Deliver a sealed key-ring to an airship before the embargo inspectors board. The key-ring jingles by itself.",
  :steps => { :ask => "Carry the key-ring up the Mast Glacier to the airship Wren's Folly.",
              :inspect => "The inspectors are boarding. Decide what to show them." },
  :reward => {},
  :touches => "Directorate standing vs the smugglers",
  :scenes => {
    :offer => [
      [:ANCHOR_PILOT, :neutral, "Embargo inspectors hit the north mooring in ten minutes. Wren's Folly needs this key-ring up at Mast Glacier before they lock her keel."],
      [:ANCHOR_PILOT, :sad, "Fair warning: the ring jingles when nobody's holding it. Don't ask. And don't drop it over the cliff edge."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :inspect },
      { :map => "Halfway up the frosted mooring ramp, the brass key-ring floats off your palm and blinks two silver eyes: a Klefki clutching the ignition keys." },
      { :script => proc { |_ctx| Pokemon.play_cry(:KLEFKI, 0) rescue nil } },
      [:EMBARGO_INSP, :angry, "Hold it, traveller! Hand over that vessel's ignition keys under Directorate Harbour Code."],
      { :choice => [:EMBARGO_INSP, :angry, "The keys. Now. The jingling ones you're pretending not to hear."], :cancel => 2, :options => [
        ["Pocket the Klefki: \"Never saw any keys, Officer.\" (+Klefki)", [
          { :se => "GUI naming confirm" },
          [:ANCHOR_PILOT, :happy, "Spare key's in my boot! Keep the little lockpick, kid. It likes you better anyway!"],
          { :map => "Up on the gangway the pilot cuts the mooring lines, and Wren's Folly lifts into the gale right over the inspector's hat." },
          { :script => proc { |_ctx| Pokemon.play_cry(:KLEFKI, 0) rescue nil } },
          [:EMBARGO_INSP, :shocked, "...Which vessel was that?"],
          { :gift => :ZE_KLEFKI },
          { :effects => "HOLLOW+1" },
          { :complete => true }
        ]],
        ["Hand the key-ring to the inspector. (Directorate+1, $5000)", [
          [:EMBARGO_INSP, :happy, "Sensible citizen. The Directorate appreciates orderly airspace. Take $5,000 for your trouble."],
          { :money => 5000 },
          { :effects => "MERIDIAN+1" },
          [:ANCHOR_PILOT, :sad, "Well... Wren's Folly stays iced in for the winter. Fair's fair. You never promised to break an embargo."],
          { :complete => true }
        ]],
        ["Wait, let me think for a second.", [
          [:ANCHOR_PILOT, :panic, "Don't stall long. His boots are already on the ramp!"]]
        ]
      ] }
    ],
    :after => [
      [:ANCHOR_PILOT, :neutral, "Sky traffic over Mast Glacier still runs on nerve and brass keys."]
    ]
  }
})

#===============================================================================
# 10. The Laureate's Prize (Ch16, Prize Exchange, Lumen City, 194 — Final Trial)
#===============================================================================
tr.quest(:ZE_LAUREATE, {
  :trial => :ZENITH, :title => "The Laureate's Prize", :giver => "Registrar Odalys Venn", :map => 194,
  :where => "the Prize Exchange, Lumen City", :rank => 5, :points => 5, :rec_level => 82, :chapter => 16,
  :unlock => "badges >= 14", :board => true, :tags => [:arena, :final_trial, :politics],
  :summary => "The Exchange's highest prize: enter a machine of your own design in the Cogsworth Invention Bout. Your machine is your team.",
  :steps => { :ask => "Register for the Invention Bout at the Strade Works.",
              :bout => "Three rounds on the Factory field, each round a different handicap." },
  :reward => { :items => [[:ABILITYPATCH, 1]] },
  :touches => "Magnus / Directorate politics (MAGNUS_KEPT_FAITH flavour)",
  :scenes => {
    :offer => [
      [:ODALYS_VENN, :neutral, "The Zenith Exchange's Laureate Prize is our highest honour: three consecutive engineering bouts on the Factory floor."],
      [:ODALYS_VENN, :neutral, "No corporate sponsors, no rigged specs — only whether your team holds together when the shop floor breaks down. Ready to enter?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:ODALYS_VENN, :neutral, "Step onto the Factory floor for all three Invention Bout rounds? (Your party is healed between rounds.)"], :cancel => 1, :options => [
        ["Begin the three-round Cogsworth Invention Bout!", [
          { :step => :bout },
          [:ODALYS_VENN, :neutral, "Round One — Precision Calibration on the Factory Floor!"],
          { :trainer => [:SCIENTIST, "Thora", 81], :field => :FACTORY,
            :won => [
              { :heal => true },
              [:ODALYS_VENN, :neutral, "Round Two — Stress Test under live load!"],
              { :trainer => [:SCIENTIST, "Emeric", 60], :field => :FACTORY,
                :won => [
                  { :heal => true },
                  [:ODALYS_VENN, :shocked, "Final Round — the Directorate's champion entrant! Watch out — the surge is blowing the floor to Scrapyard!"],
                  { :trainer => [:MERIDIAN_DIRECTORATE, "Grane", 59], :field => :FACTORY,
                    :won => [
                      [:ODALYS_VENN, :sad, "...I owe you an honest admission. Every year for twelve years, that bracket was quietly weighted for the Directorate's corporate teams."],
                      [:ODALYS_VENN, :happy, "And you tore straight through it anyway. Take the Ability Patch — you're Zenith's true Laureate."],
                      { :if => "flag(:MAGNUS_KEPT_FAITH)", :then => [
                        [:ODALYS_VENN, :happy, "Even Chief Engineer Magnus sent a note down from the balcony: 'Good. Build it honest next time.'"]
                      ] },
                      { :complete => true }
                    ],
                    :lost => [
                      [:ODALYS_VENN, :sad, "The Directorate's final floor entrant took that round! Re-tune your squad and challenge the Bout again."]
                    ] }
                ],
                :lost => [
                  [:ODALYS_VENN, :sad, "Round Two stalled out! Tune up and step back on the floor whenever you're ready."]
                ] }
            ],
            :lost => [
              [:ODALYS_VENN, :sad, "Calibration tripped in Round One! Adjust your lineup and re-enter anytime."]
            ] }
        ]],
        ["Let me tune my party first.", [
          [:ODALYS_VENN, :neutral, "The Factory floor stays lit whenever you're ready to enter."]]
        ]
      ] }
    ],
    :after => [
      [:ODALYS_VENN, :happy, "Your name is engraved right on the brass Laureate plaque — and the Directorate hasn't touched the bracket rules since."]
    ]
  }
})
