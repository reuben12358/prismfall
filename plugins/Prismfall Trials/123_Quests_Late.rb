#===============================================================================
# Prismfall Trials - 123 Later quests wired on Gemini's maps (Chapters 13-17)
#-------------------------------------------------------------------------------
# These replace stubs of 120_Quests_Catalogue.rb (this file loads after it; board order stays):
#   It Keeps the Rain In     the man with the umbrella on the Antumbra Threshold (743). One event; Gemini's map asks
#                            Prismfall::Trials::Talk.exists?(:AN_UMBRELLA) and hands the scene over to the rows in
#                            157_Talk_Late.rb. The reward is the Hatenna (131_EventMons_Later.rb), as designed.
#                            Switch 773 is the map's own "umbrella fixed" flag: the scene sets it too. The Hatenna
#                            beside him is the map's event, shown from the flag :out until it joins you
#                            (mapgen/layouts/story_trials_late.py).
#   Mother Gutter's Ledger   Mother Gutter in the Moon Market, Underveil (423). The whole quest is Gemini's map
#                            script (three debtors on V962, her fight, V961): it calls pf_quest_start and
#                            pf_quest_complete itself, so this card has no scenes. The map pays the reward
#                            ($8000 and Black Sludge), so the card carries none: paying here too would pay twice.
#                            Rank 1, not the catalogue's 3: a card's rank is also a gate, and she gives this one in
#                            person to anyone who reaches the market. A locked card would never be logged.
#   Nine Hundred and Ninety-Nine  Synod Lantern-Priest in Gravenmoor (380): tracks the nine-coin tithe trail
#                            behind the reliquary and stages the Chest Form Gimmighoul encounter (:AN_TITHING_GIMMIGHOUL)
#                            or lets it keep tithing in peace.
#   The Twilight Cloister    the Abbess in Gloaming (440): the Quiet Way's final trial — walk all seven
#                            dusk-chapels choosing silence at every test (speaking rings the bell and resets
#                            to the first threshold) to meet Celestine unveiled at the eighth chapel.
#===============================================================================
tr = Prismfall::Trials
tr::SPEAKERS.merge!({
  :UMBRELLA_MAN   => "Man with Umbrella",
  :LANTERN_PRIEST => "Synod Lantern-Priest",
  :ABBESS         => "Abbess of the Cloister",
  :CLOISTER_CHILD => "Soaked Child",
  :THORNGUARD_SQ  => "Thornguard Sentry",
  :CLOISTER_NOVICE => "Novice Bell-Ringer",
  :CLOISTER_VOICE => "Voice in the Dark",
  :CLOISTER_GLASS => "Your Reflection",
  :HOLLOW_PILGRIM => "Grey-Cloaked Pilgrim",
  :CLOISTER_WIND  => "Voice on the Wind"
})

#===============================================================================
# It Keeps the Rain In (Ch13, the Antumbra Threshold, 743)
#===============================================================================
tr.quest(:AN_UMBRELLA, {
  :trial => :ANTUMBRA, :title => "It Keeps the Rain In", :giver => "a man with an umbrella", :map => 743,
  :where => "the Antumbra Threshold", :rank => 1, :points => 2, :rec_level => 67, :chapter => 13,
  :unlock => "badges >= 12", :board => true, :tags => [:comedy, :puzzle, :event_mon],
  :summary => "His umbrella keeps the rain in. He'd like it to keep the rain out. He's tried holding it the other way up. That keeps the rain up.",
  :steps => { :fix => "Work out how to fix an umbrella on the Antumbra Threshold." },
  :reward => { :pokemon => :AN_HATENNA }, :touches => "15_COMEDY Antumbra bit",
  :design => "The answer is to open it indoors (which is outdoors here). The tiny storm inside it was a Hatenna that hates noise and was hiding from the Threshold's echoes; it comes with you.",
  :scenes => {
    :offer => [
      [:UMBRELLA_MAN, :neutral, "My umbrella keeps the rain IN."],
      [:UMBRELLA_MAN, :sad, "I tried holding it the other way up. That kept the rain UP."],
      [:UMBRELLA_MAN, :neutral, "You've the look of someone who has walked through a few backwards places. Any ideas?"],
      { :accept => true },
      { :run => :fix }
    ],
    :fix => [
      { :choice => [:UMBRELLA_MAN, :neutral, "How do you fix an umbrella on the Antumbra Threshold?"], :cancel => 3, :options => [
          ["Open it indoors.", [
            [:UMBRELLA_MAN, :neutral, "Indoors? There's no indoors. We're standing in the..."],
            [:UMBRELLA_MAN, :shocked, "...Oh. Out here IS indoors. Hold this.", :bubble],
            { :map => "He steps under the pavilion eaves and opens the umbrella. The little raincloud inside it blinks out." },
            { :se => "Anim/Water1" },
            { :wait => 0.4 },
            { :flag => [:out, true] },
            { :map => "A Hatenna is standing by the pavilion post, brim down (743's 'Umbrella Hatenna' shows on this flag)." },
            { :script => proc { |_ctx| Pokemon.play_cry(:HATENNA, 0) rescue nil } },
            { :wait => 0.6 },
            [:UMBRELLA_MAN, :shocked, "THAT was the weather? It's been sat in my ribs since the Threshold started echoing!"],
            [:UMBRELLA_MAN, :happy, "It doesn't like noise. I am mostly noise. It had better go with you."],
            { :script => proc { |_ctx| $game_switches[773] = true if $game_switches } },
            { :complete => true },
            [:UMBRELLA_MAN, :happy, "Dry as a bone. Closed in the rain, open indoors. This place makes sense once you stop trying."]]],
          ["Turn it inside out.", [
            { :se => "Anim/Water1" },
            [:UMBRELLA_MAN, :shocked, "Now it's raining SIDEWAYS!"],
            [:UMBRELLA_MAN, :neutral, "Think backwards. Everything here is the wrong way round. Even the doors."]]],
          ["Close it.", [
            [:UMBRELLA_MAN, :sad, "Then where does the rain go? Into ME, that's where. I've tried."]]],
          ["I'll think about it.", [
            [:UMBRELLA_MAN, :neutral, "Think about it backwards. That's how thinking works here."]]]] }
    ],
    :after => [
      [:UMBRELLA_MAN, :happy, "Dry as a bone, now I keep it closed in the rain and open indoors!"],
      { :if => "event_mon(:AN_HATENNA) == :gifted", :then => [
        [:UMBRELLA_MAN, :neutral, "How's my weather getting on? Keep your voice down around it."]] }
    ]
  }
})

#===============================================================================
# Nine Hundred and Ninety-Nine (Ch15, Gravenmoor, 380)
#===============================================================================
tr.quest(:AN_GIMMIGHOUL_COINS, {
  :trial => :ANTUMBRA, :title => "Nine Hundred and Ninety-Nine", :giver => "a lantern-priest", :map => 380,
  :where => "Gravenmoor", :rank => 2, :points => 3, :rec_level => 75, :chapter => 15,
  :unlock => "badges >= 13", :board => true, :tags => [:collection, :event_mon],
  :summary => "Gimmighoul coins keep turning up in the Gravenmoor collection plates. The priests want to know where they're coming from.",
  :steps => { :ask => "Follow the nine-coin tithe trail behind the Gravenmoor lantern-shrine.",
              :chest => "Investigate the brass reliquary chest humming behind the bell-crypt." },
  :reward => { :items => [[:RELICGOLD, 1], [:GIMMIGHOULCOIN, 9]] },
  :touches => "POKEMON_AVAILABILITY §3 Gimmighoul hunt",
  :design => "Wraps the existing Gimmighoul coins hunt in a Trial quest; the chest is a Gimmighoul who has been tithing.",
  :scenes => {
    :offer => [
      [:LANTERN_PRIEST, :neutral, "Every evening since the choir bells stilled, someone has been dropping tidy stacks of nine old gold coins into our collection plates."],
      [:LANTERN_PRIEST, :sad, "Not Crownhaven mint. Older — little tarnished discs that ring like cricket-wings when you tap them together."],
      [:LANTERN_PRIEST, :neutral, "Nobody in Gravenmoor has coin to spare, and the ledger has to name every donor. Would you trace the trail behind the shrine?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:LANTERN_PRIEST, :neutral, "A thin line of gleaming Gimmighoul Coins leads past the lantern-posts toward the old bell-crypt."], :cancel => 1, :options => [
        ["Follow the coin trail to the reliquary alcove.", [
          { :step => :chest },
          { :se => "GUI naming confirm" },
          "One coin on the mossy plinth. Three more stacked neat as altar candles on the crypt step. Five arranged in a semicircle before a weathered ironbound chest.",
          { :script => proc { |_ctx| Pokemon.play_cry(:GIMMIGHOUL, 0) rescue nil } },
          "The lid clicks open an inch — two bright antennae peek over a mound of old gold, carefully counting nine coins onto the flagstones.",
          { :choice => "A Chest Form Gimmighoul has been tithing to Gravenmoor's lantern-shrine!", :cancel => 1, :options => [
            ["Challenge the tithing Gimmighoul!", [
              { :event_battle => :AN_TITHING_GIMMIGHOUL,
                :caught => [
                  [:LANTERN_PRIEST, :shocked, "A Gimmighoul — tithing nine coins a dusk to keep our oil lamps burning?!"],
                  [:LANTERN_PRIEST, :happy, "Then it's travelled with someone who'll honour its ledger. Take this Relic Gold from the Synod vault — and nine of its coins for the road."],
                  { :complete => true }
                ],
                :won => [
                  "The chest snaps shut with an offended rattle, slides one final stack of nine coins across the stones, and hops politely into the shadow of the belfry.",
                  [:LANTERN_PRIEST, :happy, "So our mystery benefactor has six legs and an accountant's conscience. We'll leave the crypt door propped an inch for it."],
                  [:LANTERN_PRIEST, :happy, "Take this Relic Gold and nine of the shrine's coins with our thanks."],
                  { :complete => true }
                ],
                :fled => [
                  "You step back softly and leave the little treasurer to its counting."
                ],
                :lost => [
                  [:LANTERN_PRIEST, :sad, "Oh dear — it guarded that chest like a bishop guards his seals! Catch your breath and try again whenever you're ready."]
                ] }
            ]],
            ["Bow and leave a single coin of your own in peace.", [
              { :se => "Anim/HealBell" },
              "The Gimmighoul freezes, tilts its lid in solemn appraisal, and nudges a gleaming Relic Gold across the threshold in return before retreating into the crypt.",
              [:LANTERN_PRIEST, :happy, "Well! I'll enter 'Anonymous — Chest Form' in the parish ledger. Take the Relic Gold it gave you — and nine coins for your pouch."],
              { :effects => "RES+1" },
              { :complete => true }
            ]]
          ] }
        ]],
        ["I'll check the trail later.", [
          [:LANTERN_PRIEST, :neutral, "The trail shines brightest right beside the shrine steps whenever you're ready."]]
        ]
      ] }
    ],
    :after => [
      [:LANTERN_PRIEST, :happy, "Nine coins every evening, logged neatly under 'Brother Chest'. Best parishioner Gravenmoor's had in forty years."]
    ]
  }
})

#===============================================================================
# The Twilight Cloister (Ch18, Gloaming, 440)
#===============================================================================
tr.quest(:EL_TWILIGHT_CLOISTER, {
  :trial => :ELOWEN, :title => "The Twilight Cloister", :giver => "the Abbess", :map => 440,
  :where => "the Twilight Cloister, Gloaming", :rank => 5, :points => 5, :rec_level => 87, :chapter => 18,
  :unlock => "badges >= 16", :board => true, :tags => [:spiritual, :puzzle, :final_trial],
  :summary => "The last trial of the Quiet Way: walk the dusk-chapels from end to end without saying anything at all.",
  :steps => { :ask => "Cross the seven dusk-chapels. Every dialogue choice you're offered is a test; the right answer is always silence.",
              :end => "Reach the eighth chapel." },
  :reward => { :items => [[:MAGICALSEED, 3]] },
  :touches => "Resonance (Harmony +2); unlocks the Quiet Way's Evergreen rank",
  :design => "Every chapel stages a scene that begs a response (a child asks the way, a Thornguard insults you, a ghost of someone you failed). Each choice list has a silent option, worded differently each time. Speaking costs nothing but resets you to the first chapel. Celestine watches from the eighth and finally speaks to you as herself.",
  :scenes => {
    :offer => [
      [:ABBESS, :neutral, "You have carried the Quiet Way through Elowen's orchards, roots, and rain. One rite remains."],
      [:ABBESS, :neutral, "Seven dusk-chapels wind through the Twilight Cloister behind me. Walk from the first threshold to the eighth without speaking a single word."],
      [:ABBESS, :neutral, "Every alcove will ask for your voice. Speaking costs no honour — only the walk. The bell will summon you back to the first stone to begin again."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:ABBESS, :neutral, "The dusk lanterns are lit along the seven chapels. Will you enter the Cloister in silence?"], :cancel => 1, :options => [
        ["Step into the First Dusk-Chapel.", [
          { :se => "Anim/HealBell" },
          # Chapel 1: The Lost Child
          [:CLOISTER_CHILD, :sad, "Excuse me — please! The fog came down while I was fetching peat. Which arch leads back to the hearth-lane?"],
          { :choice => "First Chapel — the soaked child looks up, shivering.", :cancel => 2, :options => [
            ["\"Take the south arch by the willow.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "A kind word — yet a word all the same. The bell recalls you to the first stone whenever you wish to walk again."],
              { :end => true }
            ]],
            ["\"Stay here, I'll call the Abbess.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "Care offered aloud breaks the hush. Catch your breath and begin again at the first threshold."],
              { :end => true }
            ]],
            ["(Kneel, point softly toward the warm hearth-lantern, and walk on.)", [
              "The child follows your finger, smiles through the mist, and hurries toward the lamp. The first archway stays quiet."
            ]]
          ] },
          # Chapel 2: The Thornguard
          [:THORNGUARD_SQ, :angry, "Well, look who wandered out of Crownhaven's mess. Still carrying that cracked key for the Directorate, outsider? Say something!"],
          { :choice => "Second Chapel — the Thornguard blocks half the flagstone path.", :cancel => 1, :options => [
            ["\"I don't work for the Directorate.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "Pride answers faster than breath. The cloister bell calls you back to the first stone."],
              { :end => true }
            ]],
            ["(Step smoothly through the open half of the path without answering.)", [
              "His shoulders drop half an inch as you pass without a sound. Only rain drips from the cedar eaves."
            ]],
            ["\"Get out of my way.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "Anger echoes loudest under low stone. Return to the first threshold and try once more."],
              { :end => true }
            ]]
          ] },
          # Chapel 3: The Empty Bell
          [:CLOISTER_NOVICE, :sad, "We ring the dusk bell for everyone we couldn't save in time. Give me one name you failed, traveller — just one, so I can ring for them."],
          { :choice => "Third Chapel — the novice holds the frayed bell-rope out to you.", :cancel => 0, :options => [
            ["(Bow your head, touch the cold bronze rim once, and move on.)", [
              "A single low hum vibrates under your palm — no words spoken, yet the novice lowers her eyes in understanding."
            ]],
            ["\"Say a prayer for the Lowlight.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "Even grief asks for speech, and speech breaks the quiet. The bell returns you to the start."],
              { :end => true }
            ]],
            ["\"Ring it for everyone.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "A noble answer — and an audible one. Rest a moment at the first stone."],
              { :end => true }
            ]]
          ] },
          # Chapel 4: The Beggar's Lantern
          [:CLOISTER_VOICE, :neutral, "Tell me honestly, Champion: after eighteen Locks and a broken sky, is Velmora even worth the oil it takes to keep one lamp lit?"],
          { :choice => "Fourth Chapel — a guttering wick flickers on the stone sill.", :cancel => 2, :options => [
            ["\"Of course it is.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "Belief does not need a loud oath here. The bell returns you to the first archway."],
              { :end => true }
            ]],
            ["\"Not if nobody tends it.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "True enough, yet spoken aloud. Step back to the first threshold and walk again."],
              { :end => true }
            ]],
            ["(Cup your hand around the flame until it steadies, then continue.)", [
              "The wick catches bright amber against the twilight. The voice in the alcove says nothing more."
            ]]
          ] },
          # Chapel 5: The Mirror Alcove
          [:CLOISTER_GLASS, :neutral, "Look at us. All those doors opened, all those mirrors crossed — admit it. You're terrified of what's waiting in Crownhaven, aren't you?"],
          { :choice => "Fifth Chapel — your own reflection leans close inside a rain-darkened pane.", :cancel => 1, :options => [
            ["\"Maybe I am. I'm still going.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "Even answering yourself counts as speech in the Cloister. Begin again at the first stone."],
              { :end => true }
            ]],
            ["(Breathe out softly, letting the mist fog the pane, and pass on.)", [
              "The reflection fades into clean silver vapour. Five chapels lie quietly behind you."
            ]],
            ["\"You aren't me.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "Never argue with glass under a vow of silence. The bell recalls you to the start."],
              { :end => true }
            ]]
          ] },
          # Chapel 6: The Hollow Sympathiser
          [:HOLLOW_PILGRIM, :neutral, "No Crownhaven guards in here, friend. Just whisper whether you're tearing the Throne down or keeping it standing — I won't tell a soul."],
          { :choice => "Sixth Chapel — a grey-cloaked pilgrim leans from the pew.", :cancel => 0, :options => [
            ["(Set a single fallen laurel leaf on the bench and keep walking.)", [
              "The pilgrim stares at the quiet leaf, then leans back into the shadows without another word."
            ]],
            ["\"Neither. I'm breaking the chains.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "A whisper is still a word. The sixth chapel nearly caught you — return to the first stone."],
              { :end => true }
            ]],
            ["\"Keep your politics out of a chapel.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "Sharp words break quiet stone fastest. Return to the start whenever you're ready."],
              { :end => true }
            ]]
          ] },
          # Chapel 7: The Last Threshold
          [:CLOISTER_WIND, :sad, "...Wait! Don't go in there alone — turn around, tell me you can hear me!"],
          { :choice => "Seventh Chapel — wind through the cedar needles sounds unbearably like Juno calling your name.", :cancel => 2, :options => [
            ["\"Juno? I'm right here!\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "The last threshold always wears the voice you love most. Breathe, and walk again from the first stone."],
              { :end => true }
            ]],
            ["\"It's only the wind.\"", [
              { :se => "Anim/HealBell" },
              [:ABBESS, :neutral, "Naming the wind still breaks the vow! So close — begin again whenever you are ready."],
              { :end => true }
            ]],
            ["(Wait three slow heartbeats, keep your eyes forward, and cross the final sill.)", [
              { :step => :end },
              { :se => "Anim/HealBell" },
              "The wind falls dead still. Beyond the seventh arch lies an open courtyard of pale stone and twilight moss — the Eighth Chapel.",
              [:CELESTINE, :neutral, "You made it through all seven without dropping a single word."],
              [:CELESTINE, :happy, "No mask. No Warden's script. Just me, sitting on a cold bench before the sky breaks."],
              [:CELESTINE, :neutral, "Everyone in Velmora shouts when they're afraid. You listened instead. Keep that quiet inside you when you stand on the Prism Arena."],
              [:CELESTINE, :happy, "Take these three Magical Seeds — and the Quiet Way's Evergreen rank. You've earned it, friend."],
              { :effects => "RES+2" },
              { :complete => true }
            ]]
          ] }
        ]],
        ["Not yet — let me steady my breath first.", [
          [:ABBESS, :neutral, "Silence does not hurry. The Cloister will wait for you."]]
        ]
      ] }
    ],
    :after => [
      [:ABBESS, :happy, "Evergreen of the Quiet Way. Walk softly, and remember what the Eighth Chapel kept for you."]
    ]
  }
})

#===============================================================================
# Mother Gutter's Ledger (Ch17, the Moon Market, Underveil, 423): driven by the map's own script
#===============================================================================
tr.quest(:NA_GUTTER_DEBTS, {
  :trial => :NADIR, :title => "Mother Gutter's Ledger", :giver => "Mother Gutter", :map => 423,
  :where => "the Moon Market, Underveil", :rank => 1, :points => 4, :rec_level => 83, :chapter => 17,
  :unlock => "badges >= 15", :board => false, :tags => [:moral, :battle],
  :summary => "Three debtors in the Moon Market owe the oldest sump-baron in Nadir. Collect, pay it yourself, or forgive it. She'll know either way.",
  :steps => { :ask => "Settle with the Bandage Peddler, the Lantern Smith and the Sump Broker in the Moon Market. Then square up with Mother Gutter." },
  :reward => {}, :touches => "Nadir independence arc (S149); Nyx bond flavour. Mother Gutter pays in person: $8000 and Black Sludge.",
  :design => "Each debtor has a reason (a sick Pokemon, a Mandate fine, a lie). You can pay one debt yourself, forgive one, fight one. Mother Gutter rewards whatever you did, as long as you did it on purpose. Then she fights you (Corrosive Mire)."
})
