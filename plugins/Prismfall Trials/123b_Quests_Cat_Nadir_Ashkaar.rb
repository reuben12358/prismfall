#===============================================================================
# Prismfall Trials - 123b Hand-Crafted Catalogue Quests: Nadir & Ashkaar
#-------------------------------------------------------------------------------
# Replaces all remaining Nadir (7) and Ashkaar (4) catalogue stubs from
# 120_Quests_Catalogue.rb with full interactive scenes, multi-bar bosses,
# cameo bouts, puzzles, comedy payoffs, and moral choices.
#===============================================================================
tr = Prismfall::Trials
tr::SPEAKERS.merge!({
  :CHAR_BURNER    => "Charwell Char-Burner",
  :SUMP_GRAN      => "Sump-Folk Grandmother",
  :NOODLE_COOK    => "Mirefen Noodle Cook",
  :PIT_ANNOUNCER  => "Iron Pit Announcer",
  :UNION_STEWARD  => "Lift-Workers Steward",
  :LIFT_OFFICER   => "Directorate Officer",
  :LAMP_RUNNER    => "Lamp-Runner Kid",
  :SWEETROT_VEND  => "Sweetrot Vendor",
  :OTTOLINE       => "Six-Fingers Ottoline",
  :HEARTH_SMITH   => "Hearthguild Smith",
  :ASH_HERALD     => "Crucible Herald",
  :LEGION_QM      => "Legion Quartermaster",
  :SCALD_MOTHER   => "Scaldwater Mother",
  :ROOST_MISTRESS => "Cindervault Roost-Mistress",
  :LEGATE_KOSK    => "Legate Varra Kosk"
})

#===============================================================================
# 11. Clean Water (Ch7, Charwell, 630)
#===============================================================================
tr.quest(:NA_CLEAN_WATER, {
  :trial => :NADIR, :title => "Clean Water", :giver => "a char-burner", :map => 630,
  :where => "Charwell", :rank => 1, :points => 3, :rec_level => 32, :chapter => 7,
  :unlock => "badges >= 5", :board => true, :tags => [:delivery, :politics, :borderland],
  :summary => "Ossarian bone-char filters clean Nadir's poison. Someone is skimming the filter carts. Find who, then decide who you tell.",
  :steps => { :ask => "Follow the filter carts from the char-pits to the sump-folk.",
              :choose => "You know who's skimming. Who gets to know?" },
  :reward => { :money => 3000 },
  :touches => "Hollow vs Meridian standing",
  :scenes => {
    :offer => [
      [:CHAR_BURNER, :sad, "Every bone-char cart leaving Charwell arrives down in Mirefen two sacks light. Without clean filters, the sump water turns toxic fast."],
      [:CHAR_BURNER, :neutral, "Trace the missing sacks along the lower canal — then tell me who's skimming them."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :choose },
      "Behind Canal Lock 3, you find the 'thief': an elderly sump-folk grandmother ladling bone-char into clay jugs for families living outside the official cart line.",
      [:SUMP_GRAN, :sad, "Caught me, then? The Directorate carts stop at the toll bridge. My grandkids live three alleys past it. Somebody had to keep their water clear."],
      { :choice => "You know who is skimming the filter carts. What do you do?", :cancel => 3, :options => [
        ["Re-set the three canal sluice locks so the official carts reach the outer alleys too! (Harmony+2)", [
          { :se => "GUI naming confirm" },
          "You crank the rusted bypass valve and re-chalk the cart schedule across all three locks so every alley gets a clean sack legally.",
          [:SUMP_GRAN, :happy, "Bless your clever hands — now nobody has to steal just to boil clean broth!"],
          { :effects => "RES+2" },
          [:CHAR_BURNER, :happy, "Zero missing sacks AND clean water past the bridge? Best fix we've had all year. Here's your $3,000."],
          { :complete => true }
        ]],
        ["Report the skimming to Meridian's bridge auditors. (Meridian+1)", [
          { :effects => "MERIDIAN+1" },
          [:CHAR_BURNER, :neutral, "Auditors sealed the carts and fined the alley. Clean manifests, anyway... take your pay."],
          { :complete => true }
        ]],
        ["Pass the route timings to Lantern Hollow so they can supply the alleys quietly. (Hollow+1)", [
          { :effects => "HOLLOW+1" },
          [:SUMP_GRAN, :happy, "Hollow couriers know every back lane in Nadir. We'll stay fed and clean."],
          [:CHAR_BURNER, :neutral, "Funny — the skimming stopped overnight, and the outer alleys aren't sick anymore. Take your fee, no questions asked."],
          { :complete => true }
        ]],
        ["Let me think about it.", [
          [:SUMP_GRAN, :sad, "I'll wait by the lock until you've made up your mind."]]
        ]
      ] }
    ],
    :after => [
      [:CHAR_BURNER, :happy, "The bone-char carts run steady now — and the water down by the bridge tastes almost sweet."]
    ]
  }
})

#===============================================================================
# 12. A Five Out of Ten (Ch7, Mirefen, 220)
#===============================================================================
tr.quest(:NA_NOODLE_SCORE, {
  :trial => :NADIR, :title => "A Five Out of Ten", :giver => "the noodle-cart cook", :map => 220,
  :where => "Mirefen", :rank => 1, :points => 2, :rec_level => 32, :chapter => 7,
  :unlock => "badges >= 5", :board => true, :tags => [:comedy, :event_mon],
  :summary => "Mirefen's noodle cart rates its customers out of ten. Nobody has scored above a four. Corvin has a two and comes daily.",
  :steps => { :ask => "Find out how the noodle cart scores people.",
              :score => "Earn a five." },
  :reward => { :pokemon => :NA_GRIMER },
  :touches => "15_COMEDY Nadir bit; Corvin (Ch7)",
  :scenes => {
    :offer => [
      [:NOODLE_COOK, :neutral, "Rule of the cart: every customer gets a chalkboard score out of ten. Warden Corvin sits at a two and eats here every day."],
      [:NOODLE_COOK, :neutral, "Nobody in Mirefen has ever broken a four. Pull up a stool — let's see what you score."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :score },
      "Steam rises from the broth cauldron. Behind the counter's grease-trap, a glossy Alolan Grimer quietly polishes every single ladle spotless.",
      { :choice => [:NOODLE_COOK, :neutral, "Here's your bowl of swamp-pepper noodles. What do you do?"], :cancel => 3, :options => [
        ["Compliment the broth with impeccable manners.", [
          [:NOODLE_COOK, :neutral, "Polite. Predictable. Three out of ten. Look closer next bowl."],
          [:CORVIN, :neutral, "Hmph. Still better than my two."]
        ]],
        ["Leave a massive double tip on the counter.", [
          [:NOODLE_COOK, :angry, "Trying to buy a five?! Four out of ten — and only because you finished the greens."]
        ]],
        ["Lean over the counter and thank the Alolan Grimer scrubbing the pots.", [
          { :se => "Anim/HealBell" },
          { :script => proc { |_ctx| Pokemon.play_cry(:GRIMER, 0) rescue nil } },
          "The Alolan Grimer beams, shining a brass soup spoon until it sparkles like a jewel.",
          [:NOODLE_COOK, :shocked, "...You noticed my kitchen partner! Nobody EVER thanks the dish-washer!"],
          [:NOODLE_COOK, :happy, "FIVE OUT OF TEN! Historic! Please — take one of its little hatchlings for your travels!"],
          [:CORVIN, :angry, "Wait a minute — I demand a recount! I ALWAYS stack my bowls neatly!"],
          { :complete => true }
        ]],
        ["Step back from the cart for now.", [
          [:NOODLE_COOK, :neutral, "Broth stays hot whenever you want another shot at a five."]]
        ]
      ] }
    ],
    :after => [
      [:NOODLE_COOK, :happy, "The chalkboard still says '5/10 — NOTICED THE GRIMER'. Corvin's been sulking over his noodles all week!"]
    ]
  }
})

#===============================================================================
# 13. Pit Ringer (Ch9, Iron Pit, Ironreach, 263)
#===============================================================================
tr.quest(:NA_PIT_RINGER, {
  :trial => :NADIR, :title => "Pit Ringer", :giver => "the Iron Pit announcer", :map => 263,
  :where => "the Iron Pit, Ironreach", :rank => 2, :points => 4, :rec_level => 41, :chapter => 9,
  :unlock => "badges >= 7", :board => true, :tags => [:arena, :gauntlet, :event_mon],
  :summary => "An unlicensed pit in the old mine shafts: six fights, no breaks, and the house brings a brass formation for the last one.",
  :steps => { :ask => "Win the Iron Pit gauntlet on the Colosseum floor.",
              :formation => "The final bout: the Brass Formation." },
  :reward => { :pokemon => :NA_FALINKS },
  :touches => "Kaito / Ironreach Open foreshadowing",
  :scenes => {
    :offer => [
      [:PIT_ANNOUNCER, :happy, "LADIES, GENTS, AND MINERS OFF SHIFT! Welcome to the Iron Pit — unlicensed, loud, and strictly standing-room-only!"],
      [:PIT_ANNOUNCER, :neutral, "Beat our pit champion and survive the house closer — the undefeated Brass Formation — and the Pit's honour is yours! Step into the ring?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:PIT_ANNOUNCER, :happy, "Ready to step onto the Colosseum dirt for the Iron Pit main event?"], :cancel => 1, :options => [
        ["Enter the Iron Pit ring!", [
          [:PIT_ANNOUNCER, :happy, "FIRST UP — Ironreach's own bare-knuckle veteran, Kadir!"],
          { :trainer => [:BLACKBELT, "Kadir", 0], :field => :COLOSSEUM,
            :won => [
              { :heal => true },
              { :step => :formation },
              [:PIT_ANNOUNCER, :shocked, "UNBELIEVABLE! Now drop the iron portcullis — IT'S THE BRASS FORMATION!"],
              { :event_battle => :NA_FALINKS,
                :won => [
                  [:PIT_ANNOUNCER, :shocked, "THE SHIELD WALL BROKE! The crowd is losing its collective hard-hat!"],
                  "As the bruised troop marches back into the tunnel, the smallest brass trooper breaks ranks, salutes sharply, and trots straight to your heels!",
                  [:PIT_ANNOUNCER, :happy, "Hah! Looks like the formation's runt just enlisted with the new Pit Ringer!"],
                  { :complete => true }
                ],
                :caught => [
                  [:PIT_ANNOUNCER, :happy, "CAUGHT RIGHT IN FRONT OF THE BLEACHERS! The Brass Formation belongs to our new Pit Ringer!"],
                  { :complete => true }
                ],
                :lost => [
                  [:PIT_ANNOUNCER, :neutral, "The Brass Formation holds the line! Dust off and step back into the Pit anytime!"]
                ],
                :fled => [
                  [:PIT_ANNOUNCER, :neutral, "Tactical retreat! The Pit stays open whenever you want a rematch!"]
                ] }
            ],
            :lost => [
              [:PIT_ANNOUNCER, :neutral, "Kadir keeps his belt tonight! Heal up and ring the bell again anytime!"]
            ] }
        ]],
        ["Not yet — let me prep my team.", [
          [:PIT_ANNOUNCER, :happy, "The crowd's patient — mostly! Ring the bell when you're ready!"]]
        ]
      ] }
    ],
    :after => [
      [:PIT_ANNOUNCER, :happy, "The Pit still chants your name on Friday nights — even Warden Kaito dropped by to watch the replay!"]
    ]
  }
})

#===============================================================================
# 14. The Lift Strike (Ch16, Midstair, 830)
#===============================================================================
tr.quest(:NA_LIFT_STRIKE, {
  :trial => :NADIR, :title => "The Lift Strike", :giver => "the lift-workers' union", :map => 830,
  :where => "Midstair", :rank => 3, :points => 4, :rec_level => 70, :chapter => 16,
  :unlock => "badges >= 14", :board => true, :tags => [:politics, :escort, :borderland],
  :summary => "The cable-lift workers have stopped every lift between Zenith and Nadir. The Directorate wants them moving by morning.",
  :steps => { :ask => "Talk to both sides of the Midstair lift strike.",
              :choose => "Carry the union's demands up, or the Directorate's orders down." },
  :reward => { :money => 6000 },
  :touches => "Meridian vs Hollow standing; Mandate state",
  :scenes => {
    :offer => [
      [:UNION_STEWARD, :angry, "Every cable cage between Zenith and Nadir stays braked until Meridian replaces the frayed hoist pins! Three crews nearly dropped last month!"],
      [:LIFT_OFFICER, :angry, "And I have Directorate orders to clear this shaft by dawn — with or without union signatures!"],
      [:UNION_STEWARD, :neutral, "You've walked both decks, traveller. Talk to both of us and help settle this shaft before blood gets spilled."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :choose },
      { :choice => "The Midstair lift cages hang silent over the abyss. How do you settle the strike?", :cancel => 3, :options => [
        ["Stand with the union and drive off the Directorate strikebreaker! (Battle, Hollow+1)", [
          { :trainer => [:MERIDIAN_DIRECTORATE, "Grane", 0], :field => :FACTORY,
            :won => [
              [:LIFT_OFFICER, :shocked, "Tch... stand down, squad! Tell Meridian Logistics to ship the replacement hoist pins by noon!"],
              { :effects => "HOLLOW+1" },
              [:UNION_STEWARD, :happy, "Safe pins AND double shift pay! Every lift-hand chipped in for your purse — $6,000, earned clean."],
              { :complete => true }
            ],
            :lost => [
              [:UNION_STEWARD, :sad, "Tough Directorate team — catch your breath on Cage 2 and try again when you're ready."]
            ] }
        ]],
        ["Broker a written safety-audit truce both sides sign on the hoist-pin ledger. (Harmony+2)", [
          { :se => "GUI naming confirm" },
          "You line up the union's cracked hoist pins right beside the Directorate's liability clause — neither side can argue with sheared iron.",
          [:LIFT_OFFICER, :neutral, "...Fine. One inspection pause per shift, new pins from Zenith stock. Put the cages back on line."],
          [:UNION_STEWARD, :happy, "No bruises and new iron in the winch. Take our pooled $6,000, mediator."],
          { :effects => "RES+2" },
          { :complete => true }
        ]],
        ["Deliver the Directorate's emergency-reopen order down the shaft. (Meridian+1)", [
          { :effects => "MERIDIAN+1" },
          [:UNION_STEWARD, :sad, "Figures... lifts are rolling again by dawn. Take your courier fee and go."],
          { :complete => true }
        ]],
        ["I need a moment before stepping in.", [
          [:UNION_STEWARD, :neutral, "Cages aren't moving till we settle this."]]
        ]
      ] }
    ],
    :after => [
      [:UNION_STEWARD, :happy, "Cables hum smooth between Zenith and Nadir now — and every pin gets checked at shift change."]
    ]
  }
})

#===============================================================================
# 15. Lamplighter Kids (Ch9, Ironreach, 260)
#===============================================================================
tr.quest(:NA_LAMPLIGHTER_KIDS, {
  :trial => :NADIR, :title => "Lamplighter Kids", :giver => "Pip's friend from the lamp-runners", :map => 260,
  :where => "Ironreach", :rank => 2, :points => 3, :rec_level => 40, :chapter => 9,
  :unlock => "badges >= 7", :board => true, :tags => [:escort, :rescue],
  :summary => "Three lamp-runner children went into the old sumps after a rumour of treasure. Their lamps are running out.",
  :steps => { :ask => "Find the three lamp-runners in the flooded shafts.",
              :out => "Lead them out before the last lamp dies." },
  :reward => { :items => [[:EXPCANDYM, 3]] },
  :scenes => {
    :offer => [
      [:LAMP_RUNNER, :panic, "Three of our junior lamp-runners snuck down into the flooded sumps looking for 'sump jewels'! Their oil wicks only last twenty minutes!"],
      [:LAMP_RUNNER, :sad, "Please — follow their flickers down Shaft B and bring them back before the dark swallows them!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:LAMP_RUNNER, :panic, "Down in the dark sump, two lamps are guttering low. How do you route the rescue?"], :cancel => 2, :options => [
        ["Link all three kids' half-lit lanterns together in a chain to light the dry upper catwalk!", [
          { :step => :out },
          { :se => "GUI naming confirm" },
          "Side by side, the three little oil lamps throw a wide golden circle across the dark timber catwalk — revealing a shiny purple gem clutched in the youngest runner's pocket!",
          { :script => proc { |_ctx| Pokemon.play_cry(:SABLEYE, 0) rescue nil } },
          "A furious wild Sableye drops from the ceiling rafters, chattering angrily at its missing gem!",
          { :choice => "The 'treasure' was a wild Sableye's hoard!", :cancel => 0, :options => [
            ["Have the kid bow and return the gem peacefully. (Harmony+1)", [
              "The lamp-runner sets the glittering stone gently on a crate. Sableye inspects it, gives an approving chirp, and even escorts the kids' lanterns back to the stairs!",
              { :effects => "RES+1" },
              [:LAMP_RUNNER, :happy, "All three back dry and smiling — and nobody got bit! Take these Exp. Candies!"],
              { :complete => true }
            ]],
            ["Hold the line and battle the Sableye while the kids sprint up!", [
              { :event_battle => :NA_SUMP_SABLEYE,
                :won => [
                  "The Sableye retreats into the crystal cleft, grumbling, while all three kids scramble safely back to Ironreach!",
                  [:LAMP_RUNNER, :happy, "You kept every single runner safe! Take these Exp. Candies!"],
                  { :complete => true }
                ],
                :caught => [
                  "You catch the territorial Sableye cleanly, and the kids cheer all the way up the sump ladder!",
                  [:LAMP_RUNNER, :happy, "Saved the kids AND made a shiny-eyed new friend! Take these Exp. Candies!"],
                  { :complete => true }
                ],
                :fled => [
                  "You grab the kids' sleeves and sprint out while Sableye reclaims its stone — everyone makes it out safely!",
                  [:LAMP_RUNNER, :happy, "Close call, but all three are safe! Here's your Exp. Candies!"],
                  { :complete => true }
                ],
                :lost => [
                  [:LAMP_RUNNER, :sad, "That Sableye hits hard in the dark! Heal up and head back down quick!"]
                ] }
            ]]
          ] }
        ]],
        ["Split up down separate flooded tunnels.", [
          [:LAMP_RUNNER, :panic, "No — one lamp alone can't see the drop-offs! Keep the lanterns overlapping in one chain!"]
        ]],
        ["Let me check my gear first.", [
          [:LAMP_RUNNER, :sad, "Hurry back — their wicks won't hold forever!"]]
        ]
      ] }
    ],
    :after => [
      [:LAMP_RUNNER, :happy, "The juniors stick to main street now — no more sump treasure hunts!"]
    ]
  }
})

#===============================================================================
# 16. Sweetrot (Ch18, Moon Market, Underveil, 423)
#===============================================================================
tr.quest(:NA_SWEETROT, {
  :trial => :NADIR, :title => "Sweetrot", :giver => "a Sweetrot vendor", :map => 423,
  :where => "the Moon Market, Underveil", :rank => 4, :points => 4, :rec_level => 76, :chapter => 18,
  :unlock => "switch(150)", :board => true, :tags => [:mystery, :event_mon],
  :summary => "The Sweetrot vendors woke from Pecharunt's spell craving tea. Terrible tea. One cup in particular.",
  :steps => { :ask => "Find the tea the vendors keep asking for.",
              :cup => "Brew it." },
  :reward => { :pokemon => :NA_POLTCHAGEIST },
  :touches => "Running gag 1 (Larch's kelp tea)",
  :scenes => {
    :offer => [
      [:SWEETROT_VEND, :sad, "Ever since Pecharunt's pink haze broke, every sweet in the Moon Market tastes sickly! We're desperate for the bitterest, most punishing tea in Velmora!"],
      [:SWEETROT_VEND, :neutral, "Do you know anyone who brews a cup strong enough to strip barnacles off a hull?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:SWEETROT_VEND, :sad, "Which tea could possibly cure a Pecharunt sugar-hangover?"], :cancel => 2, :options => [
        ["Wire Tidewatch Station for Professor Larch's infamous Kelp Tea!", [
          { :step => :cup },
          { :se => "GUI naming confirm" },
          "An express Galepost parcel lands within the hour, accompanied by an ink-splattered note from Professor Larch: 'IT IS MEDICINAL, NOT TERRIBLE! STOP SLANDERING MY KELP!'",
          "You steep one dark, brackish ladleful. Steam curling off the mug smells faintly of low tide and academic stubbornness.",
          { :script => proc { |_ctx| Pokemon.play_cry(:POLTCHAGEIST, 0) rescue nil } },
          "Before the vendor can take a second sip, a delighted wild Poltchageist dives straight into the kelp mug, twirls happily, and refuses to climb out!",
          [:SWEETROT_VEND, :happy, "Whoa — one sip cleared my head completely! And that little Poltchageist clearly thinks you're the finest tea master in Nadir. Take it with you!"],
          { :complete => true }
        ]],
        ["Offer sweet Elowen berry chamomile.", [
          [:SWEETROT_VEND, :panic, "Ugh, no, MORE sweetness?! Think salty, mossy, borderline-undrinkable — like something a tired coastal professor drinks!"]
        ]],
        ["I'll think on it.", [
          [:SWEETROT_VEND, :sad, "Please hurry — if I smell one more sugar-plum I'll faint."]]
        ]
      ] }
    ],
    :after => [
      [:SWEETROT_VEND, :happy, "We've got a standing order for three tins of 'Larch's Kelp Special' every month now. He's furious AND flattered!"]
    ]
  }
})

#===============================================================================
# 17. Two Lucarios (Ch9, Ironreach Lower Shafts, 263 — Garret Cameo)
#===============================================================================
tr.quest(:NA_GARRET, {
  :trial => :NADIR, :title => "Two Lucarios", :giver => "Six-Fingers Ottoline", :map => 263,
  :where => "Ironreach's lower shafts", :rank => 3, :points => 3, :rec_level => 46, :chapter => 9,
  :unlock => "switch(123)", :board => true, :tags => [:cameo, :battle],
  :summary => "A foreign trainer is asking every pit-fighter in Ironreach the same question about his Lucario.",
  :steps => { :ask => "Find the foreigner in the lower shafts.",
              :fight => "Answer his question in battle." },
  :reward => { :items => [[:BLACKBELT, 1]] },
  :touches => "CAMEOS.md #3 'Two Lucarios' (FESTIVAL_GARRET)",
  :scenes => {
    :offer => [
      [:OTTOLINE, :neutral, "Stranger from overseas has been down in the lower shafts asking every brawler the same odd question: whether a Lucario fights for its trainer's pride or its own heart."],
      [:OTTOLINE, :neutral, "Name's Garret. Got aura sparks cracking off his knuckles. Want to go down and answer him in a proper match?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:OTTOLINE, :neutral, "Garret's waiting down by the lower ring. Step in and answer his challenge?"], :cancel => 1, :options => [
        ["Answer Garret's challenge in battle!", [
          { :step => :fight },
          [:GARRET, :neutral, "Good eyes. Words don't tell me anything — show me how your team answers under pressure."],
          { :trainer => [:FESTIVAL_GARRET, "Garret", 1], :field => :COLOSSEUM,
            :won => [
              [:GARRET, :happy, "Heh... steady feet, clean call. That's the answer I came all this way to hear."],
              [:OTTOLINE, :happy, "First time I've seen him smile all week! Here's a Black Belt from the pit house — well fought."],
              { :complete => true }
            ],
            :lost => [
              [:GARRET, :neutral, "Not bad — tighten your guard and come back when you're ready for round two."]
            ] }
        ]],
        ["Let me heal up first.", [
          [:OTTOLINE, :neutral, "He's not going anywhere until someone gives him an honest bout."]]
        ]
      ] }
    ],
    :after => [
      [:OTTOLINE, :happy, "Garret left a note saying Ironreach fights cleaner than half the arenas back home."]
    ]
  }
})

#===============================================================================
# 18. The Lava-Tube Terror (Ch8, The Cinderhorn, 664)
#===============================================================================
tr.quest(:AS_DRUDDIGON, {
  :trial => :ASHKAAR, :title => "The Lava-Tube Terror", :giver => "a Hearthguild smith", :map => 664,
  :where => "The Cinderhorn", :rank => 2, :points => 4, :rec_level => 40, :chapter => 8,
  :unlock => "badges >= 6", :board => true, :tags => [:boss, :hunt, :event_mon],
  :summary => "A Druddigon has made the Cinderhorn lava tubes its own. Three smiths' Pokemon came back scorched. The Legion wants it beaten, not killed.",
  :steps => { :ask => "Track the Druddigon through the lava tubes (follow the scorched claw marks).",
              :den => "Fight it in its den." },
  :reward => { :pokemon => :AS_DRUDDIGON },
  :touches => "Honesty law: report how the fight really went (lying costs a fine)",
  :scenes => {
    :offer => [
      [:HEARTH_SMITH, :sad, "A furious Rough Skin Druddigon has claimed the Cinderhorn lava tubes. Three guild teams came back singed."],
      [:HEARTH_SMITH, :neutral, "Legion law says beat it cleanly in its den — don't harm it — and report the fight plainly to the Crucible Herald afterward."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:HEARTH_SMITH, :neutral, "Deep claw grooves lead straight into the glowing magma tunnel. Enter the Druddigon's den?"], :cancel => 1, :options => [
        ["Follow the scorched claw marks and face the Lava-Tube Terror!", [
          { :step => :den },
          { :event_battle => :AS_DRUDDIGON,
            :won => [
              "Defeated, the Druddigon snorts out a small puff of sparks, bumps its stony snout respectfully against your shoulder, and joins your side!",
              [:ASH_HERALD, :neutral, "Back from the lava tubes already? Under Ashkaar Honesty Law, tell the Crucible exactly how the bout went."],
              { :choice => "How do you report the fight to the Ashkaar Herald?", :cancel => 0, :options => [
                ["Tell it plain: it was a tough, honest fight over a blocked basking vent.", [
                  [:ASH_HERALD, :happy, "Plain words, no puffery. True Ashkaar speech! Your name and your new Druddigon are entered in the Crucible rolls."],
                  { :effects => "RES+1" },
                  { :complete => true }
                ]],
                ["Boast Isenmar-style: 'It was forty feet tall and breathed blue lightning!'", [
                  { :pay => 500 },
                  [:ASH_HERALD, :angry, "Forty feet?! Under Ashkaar Honesty Law that's a $500 tall-tale fine! Keep your Druddigon — and save the poetry for Rimeholt!"],
                  { :complete => true }
                ]]
              ] }
            ],
            :caught => [
              [:ASH_HERALD, :happy, "Caught cleanly in its own volcanic den! Plain strength needs no boasting — well done."],
              { :complete => true }
            ],
            :lost => [
              [:HEARTH_SMITH, :sad, "Rough Skin and volcanic heat are brutal together! Cool off and try the den again anytime."]
            ],
            :fled => [
              [:HEARTH_SMITH, :neutral, "Lived to fight another round — head back down whenever you're braced."]
            ] }
        ]],
        ["Not yet — let me prep for Volcanic heat.", [
          [:HEARTH_SMITH, :neutral, "Smart — watch out for Rough Skin in close quarters."]]
        ]
      ] }
    ],
    :after => [
      [:HEARTH_SMITH, :happy, "The lava tubes are clear for forge-hauling again, and we even unblocked the basking vent for the wild dragons."]
    ]
  }
})

#===============================================================================
# 19. Ashes Home (Ch8, Scaldwater, 650)
#===============================================================================
tr.quest(:AS_ASHES, {
  :trial => :ASHKAAR, :title => "Ashes Home", :giver => "the Legion quartermaster", :map => 650,
  :where => "Scaldwater", :rank => 2, :points => 4, :rec_level => 37, :chapter => 8,
  :unlock => "badges >= 6", :board => true, :tags => [:escort, :kindness, :event_mon, :war],
  :summary => "A Nadir-born legionnaire died at the caldera. His Houndour won't leave his urn. Somebody has to carry both of them home to Scaldwater.",
  :steps => { :ask => "Carry the urn (and the Houndour) along the Sulfur Reach to Scaldwater.",
              :home => "Find his mother's house in Scaldwater." },
  :reward => { :pokemon => :AS_HOUNDOUR, :effects => "RES+1" },
  :touches => "War arc: Ashkaar recruiting Nadir youths; Harmony",
  :scenes => {
    :offer => [
      [:LEGION_QM, :sad, "Corporal Daro — Nadir-born kid who signed Ashkaar's levy — fell holding a caldera landslide. His Houndour hasn't stepped three feet from his silver urn."],
      [:LEGION_QM, :neutral, "My supply train is locked to the fort. Will you walk the urn and his Houndour home to his mother's door in Scaldwater?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:LEGION_QM, :neutral, "Two roads lead along Sulfur Reach: the quiet upper ridge, or the short canyon where deserters sometimes prowl."], :cancel => 2, :options => [
        ["Take the quiet upper ridge road so the urn and Houndour travel in peace.", [
          { :step => :home },
          "The Houndour trots silently at your heel all the way down the warm sulfur switchbacks, nose brushed softly against the linen-wrapped urn.",
          [:SCALD_MOTHER, :sad, "...Thank you for carrying him yourself instead of sending a courier slip."],
          "She takes the urn with steady hands, then kneels and rests her palm between the Houndour's ears.",
          [:SCALD_MOTHER, :sad, "Don't sit by a quiet hearth, little coal. Go keep marching — with someone who's coming back."],
          { :script => proc { |_ctx| Pokemon.play_cry(:HOUNDOUR, 0) rescue nil } },
          "The Houndour lets out one low, faithful bark and steps beside your boots.",
          { :complete => true }
        ]],
        ["Take the short canyon road directly into Scaldwater. (Deserter ambush!)", [
          { :trainer => [:MERIDIAN_DIRECTORATE, "Sergeant", 6], :field => :VOLCANIC,
            :won => [
              { :step => :home },
              "You drive the silver-hungry highwaymen straight back up the scree without letting a scratch touch the urn.",
              [:SCALD_MOTHER, :sad, "You guarded him all the way to my door. Go with this traveller, little Houndour — keep marching with someone who'll come home."],
              { :complete => true }
            ],
            :lost => [
              [:LEGION_QM, :sad, "They came out of the steam vents fast — heal up and try the upper ridge road instead."]
            ] }
        ]],
        ["Wait a moment first.", [
          [:LEGION_QM, :sad, "The Houndour's right beside the pack whenever you're ready."]]
        ]
      ] }
    ],
    :after => [
      [:LEGION_QM, :neutral, "You did right by Daro and his ma. More than half the generals would've managed."]
    ]
  }
})

#===============================================================================
# 20. The Egg Run (Ch9, Dragon Roosts, Cindervault, 248)
#===============================================================================
tr.quest(:AS_EGG_RUN, {
  :trial => :ASHKAAR, :title => "The Egg Run", :giver => "the Roost-mistress", :map => 248,
  :where => "the Dragon Roosts, Cindervault", :rank => 3, :points => 4, :rec_level => 42, :chapter => 9,
  :unlock => "badges >= 7", :board => true, :tags => [:escort, :stealth, :event_mon],
  :summary => "Carry a warm dragon egg across the Cinderhorn to the far roost. Egg-hunters know the route. The egg must not get cold.",
  :steps => { :ask => "Cross the Cinderhorn with the egg; stay near lava vents to keep it warm.",
              :roost => "Hand the egg over at the far roost." },
  :reward => { :pokemon => :AS_AXEW_EGG },
  :touches => "Earliest Axew (wild only from Badge 17)",
  :scenes => {
    :offer => [
      [:ROOST_MISTRESS, :neutral, "An Axew clutch egg needs carrying across the Cinderhorn ledges to the far roost before dusk. Let it chill and it won't hatch."],
      [:ROOST_MISTRESS, :sad, "Stay near the thermal lava vents to keep its shell warm — and watch for poachers watching the vents. Take the sling?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:ROOST_MISTRESS, :neutral, "The wind across the upper basalt ledge is turning cold! How do you pace the egg run?"], :cancel => 2, :options => [
        ["Hop from thermal vent to thermal vent, ready to fight off any egg-hunter ambush!", [
          { :se => "Anim/Fire1" },
          "The egg pulses warm against your ribs beside Vent Two — right as an ambush steps out from behind the basalt stack!",
          { :trainer => [:MERIDIAN_DIRECTORATE, "Sergeant", 6], :field => :VOLCANIC,
            :won => [
              { :step => :roost },
              "At the far roost's warm stone nest, the egg wobbles hard in your palms — hairline cracks glowing softly in the dusk light!",
              [:ROOST_MISTRESS, :happy, "Well! It's already imprinted on your heartbeat from the climb! Keep the Axew egg close — you're its roost now!"],
              { :complete => true }
            ],
            :lost => [
              [:ROOST_MISTRESS, :sad, "Got the egg back safe to the hatchery before it chilled — heal up and try the vent run again!"]
            ] }
        ]],
        ["Sprint straight across the cold outer ridge without stopping at vents.", [
          [:ROOST_MISTRESS, :panic, "Too cold out on the windward rim! Duck back by the hearth and hop between the warm thermal vents next run!"]
        ]],
        ["Let me prepare first.", [
          [:ROOST_MISTRESS, :neutral, "The incubator keeps it cosy until you're ready to run."]]
        ]
      ] }
    ],
    :after => [
      [:ROOST_MISTRESS, :happy, "Nothing grows fiercer — or gentler to its trainer — than a dragon raised from a Cinderhorn vent run."]
    ]
  }
})

#===============================================================================
# 21. Dragonsworn (Ch19, Wyrmrest Proving Ground, 460 — Final Trial)
#===============================================================================
tr.quest(:AS_DRAGONSWORN, {
  :trial => :ASHKAAR, :title => "Dragonsworn", :giver => "Legate Varra Kosk", :map => 460,
  :where => "the Wyrmrest proving ground", :rank => 5, :points => 5, :rec_level => 83, :chapter => 19,
  :unlock => "badges >= 17", :board => true, :tags => [:arena, :boss, :final_trial],
  :summary => "The highest brand in Ashkaar. Stand in the Dragon's Den and fight the Legate's own dragon while the legions watch.",
  :steps => { :ask => "Face the Legate on the Dragon's Den.",
              :sworn => "Take the oath, or refuse it." },
  :reward => { :items => [[:MUSCLEBAND, 1]] },
  :touches => "DOMINAR_SWAYED flavour; Sigrun bond",
  :scenes => {
    :offer => [
      [:LEGATE_KOSK, :neutral, "You've earned every lower brand on Ashkaar's iron tally. Only the Dragonsworn proving circle remains."],
      [:LEGATE_KOSK, :neutral, "Beat my guard captain and stand against my own veteran Haxorus on the Dragon's Den while the legions watch. Step into the ash circle?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:LEGATE_KOSK, :neutral, "Warden Sigrun is watching from the basalt parapet. Enter the Dragonsworn proving circle?"], :cancel => 1, :options => [
        ["Step into the Dragon's Den!", [
          { :trainer => [:ASHKAAR_OFFICER, "Cage-Warden Hesk", 0], :field => :DRAGONS_DEN,
            :won => [
              { :heal => true },
              [:LEGATE_KOSK, :happy, "Good steel! Now face my own war-dragon — Haxorus, take the circle!"],
              { :event_battle => :AS_BOSS_HAXORUS,
                :won => [
                  { :step => :sworn },
                  "A roar of spear-butts hammering basalt shakes the proving ground. From the parapet, Sigrun lifts two fingers in quiet salute.",
                  [:LEGATE_KOSK, :neutral, "You've earned the right to swear the Dragonsworn Oath to the Dominar's banner. Will you take the oath?"],
                  { :choice => "Swear the Dragonsworn Oath to the Dominar?", :cancel => 1, :options => [
                    ["Swear the oath of honour — blade for blade, truth for truth.", [
                      [:LEGATE_KOSK, :happy, "Witnessed by flame and steel! Wear this Muscle Band as Dragonsworn of Ashkaar!"],
                      { :complete => true }
                    ]],
                    ["Refuse to kneel to any banner — stand on your own strength.", [
                      [:LEGATE_KOSK, :happy, "...Strength that won't kneel. Good. The Dominar himself respects a spine that doesn't bend. Take the Muscle Band — Dragonsworn in deed!"],
                      { :effects => "RES+1" },
                      { :complete => true }
                    ]]
                  ] }
                ],
                :lost => [
                  [:LEGATE_KOSK, :neutral, "My Haxorus has forty campaigns under its scales! Sharpen your line and step back into the circle anytime."]
                ] }
            ],
            :lost => [
              [:LEGATE_KOSK, :neutral, "Hold your stance better against the vanguard! Heal up and return to the ash circle."]
            ] }
        ]],
        ["Give me a moment to prepare.", [
          [:LEGATE_KOSK, :neutral, "The ash circle cools for nobody — return when you're ready."]]
        ]
      ] }
    ],
    :after => [
      [:LEGATE_KOSK, :happy, "The legions still argue over how you broke my Haxorus's stance. Even Sigrun smiled."]
    ]
  }
})
