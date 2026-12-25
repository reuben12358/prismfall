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
  :LEGATE_KOSK    => "Legate Varra Kosk",
  :HOLLOW_RUNNER  => "Hollow Runner",
  :DIRECTORATE_CLERK => "Directorate Clerk",
  :CANYON_DESERTER => "Deserter"
})

#===============================================================================
# 11. Clean Water (Ch7, Charwell, 630)
#===============================================================================
tr.quest(:NA_CLEAN_WATER, {
  :trial => :NADIR, :title => "Clean Water", :giver => "a char-burner", :map => 630,
  :where => "Charwell", :rank => 1, :points => 3, :rec_level => 45, :chapter => 7,
  :unlock => "badges >= 5", :board => true, :tags => [:delivery, :politics, :borderland],
  :summary => "Ossarian bone-char filters clean Nadir's poison. Someone is skimming the filter carts. Find who, then decide who you tell.",
  :steps => { :ask => "Follow the filter carts from the char-pits to the sump-folk.",
              :choose => "You know who's skimming. Who gets to know?" },
  :reward => { :money => 3000 },
  :touches => "Hollow vs Directorate standing",
  :scenes => {
    :offer => [
      [:CHAR_BURNER, :neutral, "Ossarian bone-char cleans three sump canals a week, when the carts actually reach the sluice."],
      [:CHAR_BURNER, :sad, "Someone's been skimming sacks off the night wagon since last Thursday. Every cart reaches Mirefen two sacks light."],
      [:CHAR_BURNER, :neutral, "Follow the lower canal and find who's taking them, before the Directorate sends inspectors down with batons."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :choose },
      { :map => "Behind the rusted lock-wheel at Lock Four, an elderly sump woman packs bone-char into cracked clay water-jugs." },
      [:SUMP_GRAN, :angry, "Go on, shout for the brass coats. See if they care that Lock Four hasn't seen a clean cart since winter."],
      [:SUMP_GRAN, :sad, "The Directorate routed our water quota uphill to the Spire gardens. My grandkids drink what comes off the brick."],
      { :choice => [:SUMP_GRAN, :neutral, "So. Who are you going to tell?"], :cancel => 3, :options => [
        ["Reset the sluice locks so the carts reach Lock Four legally. (Harmony+2)", [
          { :se => "GUI naming confirm" },
          { :map => "You crank the rusted sluice-wheel two notches east and re-chalk the cart schedule; clean runoff splits into Lock Four's basin." },
          [:SUMP_GRAN, :happy, "...Look at that. Clear right down to the gravel."],
          { :effects => "RES+2" },
          [:CHAR_BURNER, :happy, "Didn't tell a soul, and the ledger still balances. Smartest fix this sump's seen all year. Here's your $3,000."],
          { :complete => true }
        ]],
        ["Report the skimming to the Directorate's bridge auditors. (Directorate+1)", [
          { :effects => "MERIDIAN+1" },
          [:DIRECTORATE_CLERK, :neutral, "Skimming logged and reclaimed. Standard compliance stipend issued."],
          [:CHAR_BURNER, :neutral, "Auditors sealed the carts and fined the alley. Clean manifests, anyway. Take your pay."],
          { :complete => true }
        ]],
        ["Pass the cart timings to Maren's people.", [
          { :effects => "HOLLOW+1" },
          [:HOLLOW_RUNNER, :neutral, "We'll guard Lock Four's barrels by night. The Directorate doesn't get to meter clean water."],
          [:CHAR_BURNER, :neutral, "Funny. The skimming stopped overnight, and the outer alleys aren't sick anymore. Take your fee, no questions asked."],
          { :complete => true }
        ]],
        ["Let me think about it.", [
          [:SUMP_GRAN, :sad, "I'll wait by the lock until you've made up your mind."]]
        ]
      ] }
    ],
    :after => [
      [:CHAR_BURNER, :happy, "The bone-char carts run steady now, and the water down at Lock Four tastes almost sweet."]
    ]
  }
})

#===============================================================================
# 12. A Five Out of Ten (Ch7, Mirefen, 220)
#===============================================================================
tr.quest(:NA_NOODLE_SCORE, {
  :trial => :NADIR, :title => "A Five Out of Ten", :giver => "the noodle-cart cook", :map => 220,
  :where => "Mirefen", :rank => 1, :points => 2, :rec_level => 56, :chapter => 7,
  :unlock => "badges >= 8", :board => true, :tags => [:comedy, :event_mon],
  :summary => "Mirefen's noodle cart rates its customers out of ten. Nobody has scored above a four. Corvin has a two and comes daily.",
  :steps => { :ask => "Find out how the noodle cart scores people.",
              :score => "Earn a five." },
  :reward => { :pokemon => :NA_GRIMER },
  :touches => "15_COMEDY Nadir bit; Corvin (Ch7)",
  :scenes => {
    :offer => [
      [:NOODLE_COOK, :neutral, "Three out of ten. Slouched posture, chewed too loud. Next!"],
      [:CORVIN, :deadpan, "I got a two yesterday, and I didn't even speak."],
      [:NOODLE_COOK, :neutral, "You sighed over the broth, Doctor. That's a full-point deduction."],
      [:CORVIN, :neutral, "Best kelp-bone broth in Nadir, and he runs it like an ethics tribunal. Nobody's ever broken a four."],
      [:NOODLE_COOK, :neutral, "Sit. Eat. Don't ask for extra chili unless you can handle honest criticism."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :score },
      { :map => "Behind the counter, a glossy Alolan Grimer scrubs a greasy iron ladle until it shines like silver." },
      { :choice => [:NOODLE_COOK, :neutral, "Swamp-pepper noodles. Eat. Then impress me."], :cancel => 3, :options => [
        ["Compliment the broth: \"Best soup in Nadir!\"", [
          [:NOODLE_COOK, :neutral, "Flattery. Three out of ten. Try again when you've got eyes."],
          [:CORVIN, :deadpan, "Still beats my two."]
        ]],
        ["Tip double: \"Keep the change.\"", [
          [:NOODLE_COOK, :angry, "Bribery. Two out of ten. Same tier as the Doctor."],
          [:CORVIN, :angry, "Excuse me?"]
        ]],
        ["Thank the Alolan Grimer for keeping the pots spotless.", [
          { :se => "Anim/HealBell" },
          { :script => proc { |_ctx| Pokemon.play_cry(:GRIMER, 1) rescue nil } },
          { :map => "The Alolan Grimer freezes, blinks wide delighted eyes and lets out a proud bubbly trill. The cook drops his ladle." },
          [:NOODLE_COOK, :sad, "...Twelve years on this corner. Not one customer ever thanked Scrubs."],
          [:NOODLE_COOK, :happy, "Five. Out. Of. Ten. Highest mark I've ever awarded."],
          [:CORVIN, :shocked, "FIVE?! I took out his nephew's appendix last winter and I'm still stuck at a TWO?!"],
          [:NOODLE_COOK, :neutral, "Your bedside manner is a two, Doctor. Kid, take Scrubs's little cousin. Trained on spotless copper."],
          [:CORVIN, :angry, "I am demanding a formal recount!"],
          { :complete => true }
        ]],
        ["Step back from the cart for now.", [
          [:NOODLE_COOK, :neutral, "Broth stays hot whenever you want another shot at a five."]]
        ]
      ] }
    ],
    :after => [
      [:NOODLE_COOK, :happy, "The chalkboard still says '5/10 - THANKED SCRUBS'. The Doctor's been sulking over his noodles all week!"]
    ]
  }
})

#===============================================================================
# 13. Pit Ringer (Ch9, Iron Pit, Ironreach, 263)
#===============================================================================
tr.quest(:NA_PIT_RINGER, {
  :trial => :NADIR, :title => "Pit Ringer", :giver => "the Iron Pit announcer", :map => 263,
  :where => "the Iron Pit, Ironreach", :rank => 2, :points => 4, :rec_level => 54, :chapter => 9,
  :unlock => "badges >= 7", :board => true, :tags => [:arena, :gauntlet, :event_mon],
  :summary => "An unlicensed pit in the old mine shafts: six bouts, the first five back to back, and the house brings a brass formation for the last one.",
  :steps => { :ask => "Win the Iron Pit gauntlet on the Colosseum floor.",
              :formation => "The final bout: the Brass Formation." },
  :reward => { :pokemon => :NA_FALINKS },
  :touches => "Kaito / Ironreach Open foreshadowing",
  :scenes => {
    :offer => [
      [:PIT_ANNOUNCER, :happy, "LADIES, GENTLEMEN, AND PEOPLE HIDING FROM DIRECTORATE TAX COLLECTORS! Welcome to the Iron Pit!"],
      [:PIT_ANNOUNCER, :happy, "Six bouts! Five back to back with zero heals! One brass formation waiting at the bottom of the bracket!"],
      [:PIT_ANNOUNCER, :neutral, "Step into the chalk circle and let me narrate your questionable life choices!"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:PIT_ANNOUNCER, :happy, "Ready to step onto the Colosseum dirt for the Iron Pit main event?"], :cancel => 1, :options => [
        ["Enter the Iron Pit ring!", [
          [:PIT_ANNOUNCER, :happy, "FIRST UP: Brodd, banned from three taverns! Then Mavka, Foreman Tullo, Hask, and the Pit's own Old Gunnel!"],
          { :gauntlet => [[:CUEBALL, "Brodd", 50], [:CRUSHGIRL, "Mavka", 50], [:FOREMAN, "Tullo", 50], [:BLACKBELT, "Hask", 50],
                          [:BLACKBELT, "Gunnel", 50]], :heal_between => false, :field => :COLOSSEUM,
            :won => [
              { :heal => true },
              { :step => :formation },
              [:PIT_ANNOUNCER, :shocked, "FIVE DOWN! The house patches you up for the closer. Now drop the iron portcullis. IT'S THE BRASS FORMATION!"],
              { :event_battle => :NA_FALINKS,
                :won => [
                  [:PIT_ANNOUNCER, :shocked, "OH! THE BRASS LINE BREAKS, AND THE TINY REAR TROOPER JUST REFUSED TO STEP BACK!"],
                  { :map => "The smallest brass trooper marches out of formation and snaps a crisp salute at your boot." },
                  { :script => proc { |_ctx| Pokemon.play_cry(:FALINKS, 0) rescue nil } },
                  [:PIT_ANNOUNCER, :happy, "Unbelievable! The runt's defecting to the challenger! Somebody put that on a playbill!"],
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
              [:PIT_ANNOUNCER, :neutral, "Down in the bracket! Heal up and ring the bell again anytime. The Pit loves a comeback!"]
            ] }
        ]],
        ["Not yet. Let me prep my team.", [
          [:PIT_ANNOUNCER, :happy, "The crowd's patient! Mostly! Ring the bell when you're ready!"]]
        ]
      ] }
    ],
    :after => [
      [:PIT_ANNOUNCER, :happy, "The Pit still chants your name on Friday nights. Even Warden Kaito dropped by to watch the replay!"]
    ]
  }
})

#===============================================================================
# 14. The Lift Strike (Ch16, Midstair, 830)
#===============================================================================
tr.quest(:NA_LIFT_STRIKE, {
  :trial => :NADIR, :title => "The Lift Strike", :giver => "the lift-workers' union", :map => 830,
  :where => "Midstair", :rank => 3, :points => 4, :rec_level => 81, :chapter => 16,
  :unlock => "badges >= 14", :board => true, :tags => [:politics, :escort, :borderland],
  :summary => "The cable-lift workers have stopped every lift between Zenith and Nadir. The Directorate wants them moving by morning.",
  :steps => { :ask => "Talk to both sides of the Midstair lift strike.",
              :choose => "Carry the union's demands up, or the Directorate's orders down." },
  :reward => { :money => 6000 },
  :touches => "Directorate vs Hollow standing; Mandate state",
  :scenes => {
    :offer => [
      [:UNION_STEWARD, :angry, "Three lifts snapped cables last month, and Zenith docked our hazard pay for 'maintenance delays'."],
      [:UNION_STEWARD, :angry, "Every cage between Zenith and Nadir stays braked until they bolt steel safety brakes on the shafts!"],
      [:LIFT_OFFICER, :angry, "Step off the counterweight, kid. Directorate freight moves by sunrise, union or no union."],
      [:UNION_STEWARD, :neutral, "Directorate's marching down Cage Four right now. Pick which side of the shaft you're standing on."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :step => :choose },
      { :choice => [:LIFT_OFFICER, :angry, "Well? The cages hang silent over the drop. Whose orders are you carrying?"], :cancel => 3, :options => [
        ["Stand with the union and drive off the Directorate strikebreakers! (Battle)", [
          { :trainer => [:MERIDIAN_DIRECTORATE, "Grane", 59], :field => :FACTORY,
            :won => [
              [:LIFT_OFFICER, :shocked, "Tch... stand down, squad. Tell Directorate Logistics to ship the brake assemblies by noon."],
              { :effects => "HOLLOW+1" },
              [:UNION_STEWARD, :happy, "Heard that clang all the way from the Sump! Safety brakes go on first, THEN the lifts roll. The crews pooled $6,000 for you."],
              { :complete => true }
            ],
            :lost => [
              [:UNION_STEWARD, :sad, "Tough Directorate team. Catch your breath on Cage Two and try again when you're ready."]
            ] }
        ]],
        ["Broker a written safety-audit truce both sides sign. (Harmony+2)", [
          { :se => "GUI naming confirm" },
          { :map => "You lay the union's snapped cable beside the Directorate's liability clause. Neither side can argue with sheared steel." },
          [:LIFT_OFFICER, :neutral, "...Fine. One inspection per shift, brakes from Zenith stock. Put the cages back on line."],
          [:UNION_STEWARD, :happy, "No bruises and new steel on the shafts. Take our pooled $6,000, mediator."],
          { :effects => "RES+2" },
          { :complete => true }
        ]],
        ["Deliver the Directorate's emergency-reopen order down the shaft. (Directorate+1)", [
          { :effects => "MERIDIAN+1" },
          [:LIFT_OFFICER, :neutral, "Orderly. The lifts roll at dawn."],
          [:UNION_STEWARD, :sad, "Figures. Take your courier fee and go."],
          { :complete => true }
        ]],
        ["I need a moment before stepping in.", [
          [:UNION_STEWARD, :neutral, "Cages aren't moving till we settle this."]]
        ]
      ] }
    ],
    :after => [
      [:UNION_STEWARD, :happy, "Cables hum smooth between Zenith and Nadir now, and every brake gets checked at shift change."]
    ]
  }
})

#===============================================================================
# 15. Lamplighter Kids (Ch9, Ironreach, 260)
#===============================================================================
tr.quest(:NA_LAMPLIGHTER_KIDS, {
  :trial => :NADIR, :title => "Lamplighter Kids", :giver => "Pip's friend from the lamp-runners", :map => 260,
  :where => "Ironreach", :rank => 2, :points => 3, :rec_level => 53, :chapter => 9,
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
  :where => "the Moon Market, Underveil", :rank => 4, :points => 4, :rec_level => 86, :chapter => 17,
  :unlock => "switch(150)", :board => true, :tags => [:mystery, :event_mon],
  :summary => "The Sweetrot vendors woke from Pecharunt's spell craving tea. Terrible tea. One cup in particular.",
  :steps => { :ask => "Find the tea the vendors keep asking for.",
              :cup => "Brew it." },
  :reward => { :pokemon => :NA_POLTCHAGEIST },
  :touches => "Running gag 1 (Larch's kelp tea)",
  :scenes => {
    :offer => [
      [:SWEETROT_VEND, :sad, "Ever since Pecharunt's sugar-fog broke, I can't stand the taste of honey. Makes my teeth ache."],
      [:SWEETROT_VEND, :neutral, "I need the foulest, bitterest, most punishing cup of tea in Velmora to reset my tongue."],
      [:SWEETROT_VEND, :neutral, "Something strong enough to strip barnacles off a hull. Know anyone who brews that?"],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:SWEETROT_VEND, :sad, "Which tea could possibly cure a Pecharunt sugar-hangover?"], :cancel => 2, :options => [
        ["Wire Tidewatch Station for Professor Larch's infamous Kelp Tea!", [
          { :step => :cup },
          { :se => "GUI naming confirm" },
          { :map => "A Galepost parcel lands within the hour: a dented thermos with a note in sharp red ink." },
          [:SWEETROT_VEND, :neutral, "There's a note. 'IT IS MEDICINAL KELP INFUSION, NOT FLOOR STRIPPER. RETURN MY THERMOS. - I. LARCH'"],
          { :map => "The vendor takes one brave sip and shudders down to his boots." },
          [:SWEETROT_VEND, :happy, "...Sweet mercy, that tastes like a shipwreck! I can taste salt again!"],
          { :script => proc { |_ctx| Pokemon.play_cry(:POLTCHAGEIST, 0) rescue nil } },
          { :map => "A tiny, delighted Poltchageist rises out of the emerald dregs, whisking the bitter foam." },
          [:SWEETROT_VEND, :happy, "Keep the little brewer. Apparently it thinks Professor Larch's tea is haute cuisine!"],
          { :complete => true }
        ]],
        ["Offer sweet Elowen berry chamomile.", [
          [:SWEETROT_VEND, :panic, "Ugh, no, MORE sweetness?! Think salty, mossy, borderline-undrinkable. Something a tired coastal professor drinks!"]
        ]],
        ["I'll think on it.", [
          [:SWEETROT_VEND, :sad, "Please hurry. If I smell one more sugar-plum I'll faint."]]
        ]
      ] }
    ],
    :after => [
      [:SWEETROT_VEND, :happy, "We've got a standing order for three tins of 'Larch's Kelp Special' every month now. She's furious AND flattered!"]
    ]
  }
})

#===============================================================================
# 17. Two Lucarios (Ch9, Ironreach Lower Shafts, 263 — Garret Cameo)
#===============================================================================
tr.quest(:NA_GARRET, {
  :trial => :NADIR, :title => "Two Lucarios", :giver => "Six-Fingers Ottoline", :map => 263,
  :where => "Ironreach's lower shafts", :rank => 3, :points => 3, :rec_level => 58, :chapter => 9,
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
  :where => "The Cinderhorn", :rank => 2, :points => 4, :rec_level => 52, :chapter => 8,
  :unlock => "badges >= 6", :board => true, :tags => [:boss, :hunt, :event_mon],
  :summary => "A Druddigon has made the Cinderhorn lava tubes its own. Three smiths' Pokemon came back scorched. The Legion wants it beaten, not killed.",
  :steps => { :ask => "Track the Druddigon through the lava tubes (follow the scorched claw marks).",
              :den => "Fight it in its den." },
  :reward => { :pokemon => :AS_DRUDDIGON },
  :touches => "Honesty law: report how the fight really went (lying costs a fine)",
  :scenes => {
    :offer => [
      [:HEARTH_SMITH, :sad, "A wild Druddigon claimed the east lava tube three mornings ago. Scorched two bellows-tenders and cracked my best tongs in half."],
      [:HEARTH_SMITH, :neutral, "Legion law: beat it cleanly, don't break its spirit, and tell the Crucible Herald the truth when you come back down."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :choice => [:HEARTH_SMITH, :neutral, "The claw grooves lead straight into the glowing tube. Going in?"], :cancel => 1, :options => [
        ["Follow the scorched claw marks and face the Lava-Tube Terror!", [
          { :step => :den },
          { :map => "In the orange glow of the basalt tube, a scarred Druddigon flares its crimson crest and slams both claws onto the rock." },
          { :script => proc { |_ctx| Pokemon.play_cry(:DRUDDIGON, 0) rescue nil } },
          { :event_battle => :AS_DRUDDIGON,
            :won => [
              { :map => "The Druddigon shakes soot off its snout, studies your team with grudging respect and nudges your empty Poké Ball forward." },
              { :script => proc { |_ctx| Pokemon.play_cry(:DRUDDIGON, 0) rescue nil } },
              [:ASH_HERALD, :neutral, "Well, outlander? Did the Cinderhorn wyrm fold in one blow, or did it make you bleed for the tunnel?"],
              { :choice => [:ASH_HERALD, :neutral, "Under Ashkaar Honesty Law, tell the Crucible exactly how it went."], :cancel => 0, :options => [
                ["\"It fought hard. Bruised us good before it yielded.\"", [
                  [:ASH_HERALD, :happy, "Ha! Good answer. Ashkaar hates braggarts worse than cowards. Your name and your dragon go in the Crucible rolls."],
                  { :effects => "RES+1" },
                  { :complete => true }
                ]],
                ["\"Barely broke a sweat. One hit and it ran crying.\"", [
                  { :pay => 500 },
                  [:ASH_HERALD, :angry, "Your boots are smoking and your knees are ash-grey, kid. That's a $500 vanity fine!"],
                  [:ASH_HERALD, :neutral, "The dragon still respects you. Don't waste that telling Isenmar tall tales."],
                  { :complete => true }
                ]]
              ] }
            ],
            :caught => [
              [:ASH_HERALD, :happy, "Caught cleanly in its own volcanic den! Plain strength needs no boasting. Well done."],
              { :complete => true }
            ],
            :lost => [
              [:HEARTH_SMITH, :sad, "Rough Skin and volcanic heat are brutal together! Cool off and try the den again anytime."]
            ],
            :fled => [
              [:HEARTH_SMITH, :neutral, "Lived to fight another round. Head back down whenever you're braced."]
            ] }
        ]],
        ["Not yet. Let me prep for the Volcanic heat.", [
          [:HEARTH_SMITH, :neutral, "Smart. Watch out for Rough Skin in close quarters."]]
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
  :where => "Scaldwater", :rank => 2, :points => 4, :rec_level => 56, :chapter => 8,
  :unlock => "badges >= 8", :board => true, :tags => [:escort, :kindness, :event_mon, :war],
  :summary => "A Nadir-born legionnaire died at the caldera. His Houndour won't leave his urn. Somebody has to carry both of them home to Scaldwater.",
  :steps => { :ask => "Carry the urn (and the Houndour) along the Sulfur Reach to Scaldwater.",
              :home => "Find his mother's house in Scaldwater." },
  :reward => { :pokemon => :AS_HOUNDOUR, :effects => "RES+1" },
  :touches => "War arc: Ashkaar recruiting Nadir youths; Harmony",
  :scenes => {
    :offer => [
      [:LEGION_QM, :sad, "Corporal Tovin. Nadir boy, signed Ashkaar's levy at seventeen. Held the caldera ridge through two sulfur squalls."],
      [:LEGION_QM, :sad, "His urn's packed for his mother in Scaldwater, except his Houndour won't let a single soldier touch the strap."],
      [:LEGION_QM, :neutral, "You're not wearing Legion brass. See if it'll let you walk them both home."],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => [
      { :map => "A scarred Houndour sits on the wrapped urn, ears flat. When you kneel without reaching for a Poké Ball, it nudges the strap into your hand." },
      { :choice => [:LEGION_QM, :neutral, "Two roads along Sulfur Reach: the quiet upper ridge, or the short canyon where deserters prowl."], :cancel => 2, :options => [
        ["Take the quiet upper ridge road so the urn and Houndour travel in peace.", [
          { :step => :home },
          { :map => "The Houndour keeps pace at your heel all the way down the warm switchbacks, nose against the urn." },
          [:SCALD_MOTHER, :sad, "...He always did send the quiet ones to carry his pack."],
          { :map => "She takes the urn in both steady hands, then kneels to scratch behind the Houndour's scarred ear." },
          [:SCALD_MOTHER, :sad, "Good watch, cinder-pup. You brought him all the way to the porch."],
          [:SCALD_MOTHER, :neutral, "Now go on. Keep marching with someone who's coming back."],
          { :script => proc { |_ctx| Pokemon.play_cry(:HOUNDOUR, 0) rescue nil } },
          { :complete => true }
        ]],
        ["Take the short canyon road directly into Scaldwater. (Deserter ambush!)", [
          [:CANYON_DESERTER, :angry, "Silver-trimmed Legion urn fetches three weeks' rations. Set it down and keep walking."],
          { :script => proc { |_ctx| Pokemon.play_cry(:HOUNDOUR, 0) rescue nil } },
          "The scarred Houndour plants itself in front of the urn, hackles raised, and snarls straight at the deserter!",
          { :trainer => [:ASHKAAR_SOLDIER_M, "Deserter Rask", 56], :field => :VOLCANIC,
            :won => [
              { :step => :home },
              [:CANYON_DESERTER, :panic, "Crazy dog... keep the tin!"],
              [:SCALD_MOTHER, :sad, "...He always did send the quiet ones to carry his pack."],
              [:SCALD_MOTHER, :sad, "You guarded him all the way to my door. Good watch, cinder-pup."],
              [:SCALD_MOTHER, :neutral, "Now go on. Keep marching with someone who's coming back."],
              { :script => proc { |_ctx| Pokemon.play_cry(:HOUNDOUR, 0) rescue nil } },
              { :complete => true }
            ],
            :lost => [
              [:LEGION_QM, :sad, "They came out of the steam vents fast. Heal up, or take the upper ridge road instead."]
            ] }
        ]],
        ["Wait a moment first.", [
          [:LEGION_QM, :sad, "The Houndour's right beside the pack whenever you're ready."]]
        ]
      ] }
    ],
    :after => [
      [:LEGION_QM, :neutral, "You did right by Tovin and his ma. More than half the generals would've managed."]
    ]
  }
})

#===============================================================================
# 20. The Egg Run (Ch9, Dragon Roosts, Cindervault, 248)
#===============================================================================
tr.quest(:AS_EGG_RUN, {
  :trial => :ASHKAAR, :title => "The Egg Run", :giver => "the Roost-mistress", :map => 248,
  :where => "the Dragon Roosts, Cindervault", :rank => 3, :points => 4, :rec_level => 71, :chapter => 9,
  :unlock => "badges >= 12", :board => true, :tags => [:escort, :stealth, :event_mon],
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
          { :trainer => [:ASHKAAR_EMBER_RIDER, "Poacher Krell", 57], :field => :VOLCANIC,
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
  :where => "the Wyrmrest proving ground", :rank => 5, :points => 5, :rec_level => 89, :chapter => 19,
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
