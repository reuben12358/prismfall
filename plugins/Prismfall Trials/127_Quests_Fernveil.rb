#===============================================================================
# Prismfall Trials - 127 Fernveil, the hidden village: "The Veil of Leaves" (five parts)
#-------------------------------------------------------------------------------
# Gemini's design and village (design/FERNVEIL_NINJA_ARC.md, maps 530/531, the five leaf-marks on 524); the quests,
# teams and rewards are Claude's (2026-12-20). Lines reuse Gemini's where Gemini wrote them; the rest are Claude's
# for Gemini to voice. Map events: mapgen/layouts/story_zzz_fernveil.py (530's ninjas and the Part III chase on
# 160 / 712 / 300); talk rows in 159_Talk_Fernveil.rb (TALK is defined in 150).
#   I    The Academy test   (after Gym 2)  Master Renzo: Kai, Nori and Taro back to back      Lv 29-31 (cap 35)
#   II   Lantern Gate        (after Gym 5)  Kunoichi Mei beside you: two Directorate scouts     Lv 44-46 (cap 48)
#   III  The Stolen Scroll   (after Gym 9)  a chase Ebbmouth -> Whalebone Road -> Rimeholt: Kage Lv 59-61 (cap 63)
#   IV   Five Shadows        (12 badges: Froakie; 13: Ren's copies)                          Lv 74-77 (cap 78)
#        The Humming Heartstone (16 badges): Haru's Greninjite, once Ren is beaten
#   V    The Leaf Crown      (after Gym 17) Chief Haru, Mega Greninja                          Lv 88-90 (cap 90)
# Balance (Claude's call, design/FERNVEIL_NINJA_ARC.md 4): Froakie is one of the 27 starter lines, so 12 badges is
# fine; it comes with Torrent (not Protean). Mega Greninja is S-rated, so the stone waits for the sixteenth badge
# (PrismfallMega::S_MEGA_BADGES): beat Ren at 13-15 badges and Haru keeps it until then.
#===============================================================================
tr = Prismfall::Trials

tr::SPEAKERS.merge!({
  :RENZO    => "Master Renzo",
  :KAI      => "Genin Kai",
  :NORI     => "Genin Nori",
  :TARO     => "Genin Taro",
  :MEI      => "Kunoichi Mei",
  :KAGE     => "Kage",
  :REN      => "Illusionist Ren",
  :HARU     => "Chief Haru",
  :DOCKHAND => "Dockhand"
})

# Two scene commands this questline needs (Script::COMMANDS, as 012 adds the Octave's):
#   { :partner_battle => [[:TYPE, "Partner", v], [:FOE, "Name", v], [:FOE2, "Name2", v]], :won => [], :lost => [] }
#       a double with a partner on the player's side (Prismfall::Reboot.partner_battle); a loss never blacks out
#   { :clone_gauntlet => [:key, [:TYPE, "Name", v]], :won => [], :lost => [] }
#       Prismfall::CloneGauntlet (Core 062): pick the real copy, then fight it; three wrong picks count as a loss
module Prismfall
  module Trials
    # (tools/trials_docs.rb loads the quest files without the script engine)
    if const_defined?(:Script) && Script.const_defined?(:COMMANDS)
    Script::COMMANDS[:partner_battle] = proc { |e, ctx|
      partner, *foes = e[:partner_battle]
      setBattleRule("canLose")
      setBattleRule("double")
      won = Prismfall::Reboot.partner_battle(partner, *foes.flatten(1)) ? true : false
      $player.heal_party if !won && $player
      Script.exec(won ? (e[:won] || []) : (e[:lost] || []), ctx)
    }
    Script::COMMANDS[:clone_gauntlet] = proc { |e, ctx|
      key, trainer = e[:clone_gauntlet]
      won = Prismfall::CloneGauntlet.run(key, trainer) ? true : false
      $player.heal_party if !won && $player
      Script.exec(won ? (e[:won] || []) : (e[:lost] || []), ctx)
    }
    end
  end
end

FV_BASE = { :trial => :ELOWEN, :giver => "Fernveil", :map => 530, :rank => 1, :board => false, :tags => [:fernveil] }

#--- Part I: the Academy test --------------------------------------------------------------------------------------------
tr.quest(:FV_ACADEMY, FV_BASE.merge({
  :title => "The Academy Test", :giver => "Master Renzo", :where => "Fernveil, the Academy courtyard",
  :points => 3, :rec_level => 30, :chapter => 3, :unlock => "badges >= 2",
  :summary => "Master Renzo's entrance test: three Genin, back to back, no rest between.",
  :steps => { :spars => "Beat Genin Kai, Nori and Taro back to back in Fernveil's Academy courtyard." },
  :reward => { :items => [[:SMOKEBALL, 1], [:EXPCANDYS, 3]] },
  :scenes => {
    :offer => [
      [:RENZO, :neutral, "Welcome to Fernveil Academy, \\PN. Every shinobi who walks under these ferns starts with three spars—Kai, Nori, and Taro."],
      [:RENZO, :neutral, "One after another, and no Lodge between them. Win all three and you wear the Leaf Ribbon."],
      { :choice => [:RENZO, :neutral, "Will you take the test?"], :cancel => 1, :options => [
        ["I'm ready.", [
          { :accept => true },
          { :script => proc { |_ctx|
              if $player && $player.party && $player.party[0]
                Prismfall::CloneGauntlet.record(:academy_lead, $player.party[0].species)
                Prismfall::CloneGauntlet.record(:academy_badges, $player.badge_count)
              end
            } },
          [:RENZO, :neutral, "Remember who led your team onto this ground today. Our illusionists have a habit of testing your memory later."],
          { :run => :spars }]],
        ["Not yet.", [[:RENZO, :neutral, "The ferns will wait. So will the three of them."]]]] }
    ],
    :spars => [
      [:KAI, :happy, "First step of the Entrance Test! Speed beats steel if you read the wind first."],
      { :gauntlet => [[:NINJA_GENIN, "Kai", 0], [:NINJA_GENIN, "Nori", 0], [:NINJA_GENIN, "Taro", 0]], :heal_between => false,
        :won => [[:TARO, :surprised, "Three spars, three falls..."],
                 [:RENZO, :happy, "Then it is settled. Tie this on, \\PN: the Leaf Ribbon. Fernveil's doors are yours, and so are its jobs."],
                 { :flag => [:leaf_ribbon, true] }, { :complete => true }],
        :lost => [[:RENZO, :neutral, "The test does not end when you fall. Rest, and come back to the courtyard."]] }
    ],
    :after => [[:RENZO, :neutral, "A Leaf Ribbon does not make a shinobi. What you do while wearing it does."]]
  }
}))

#--- Part II: the scouts at the Lantern Gate -----------------------------------------------------------------------------
tr.quest(:FV_CANOPY, FV_BASE.merge({
  :title => "Shadow of the Canopy", :giver => "Kunoichi Mei", :where => "Fernveil, the Lantern Gate",
  :points => 3, :rec_level => 45, :chapter => 6, :unlock => "badges >= 5", :requires => [:FV_ACADEMY],
  :summary => "Directorate scouts have followed the leaf-marks to Fernveil's gate. Fight them beside Kunoichi Mei.",
  :steps => { :gate => "Fight the two Directorate scouts beside Mei at Fernveil's Lantern Gate." },
  :reward => { :items => [[:EXPERTBELT, 1], [:EXPCANDYM, 3]] },
  :scenes => {
    :offer => [
      [:MEI, :serious, "Directorate timber-scouts have been sniffing near the Briarwick edge. Two of them read our leaf-marks this morning."],
      [:MEI, :serious, "They're at the Lantern Gate now, mapping it. If that map leaves the wood, Fernveil stops being hidden."],
      { :choice => [:MEI, :neutral, "Stay low, stay sharp, and cover my flank. Coming?"], :cancel => 1, :options => [
        ["Lead the way.", [{ :accept => true }, { :run => :gate }]],
        ["Give me a moment.", [[:MEI, :neutral, "A moment. Not an hour."]]]] }
    ],
    :gate => [
      "Two figures in Directorate grey crouch by the gate lanterns, a half-drawn map pinned under a stone.",
      [:MEI, :serious, "Now!"],
      { :partner_battle => [[:NINJA_KUNOICHI, "Mei", 0], [:DIRECTORATE_RECON, "Sorrel", 0], [:DIRECTORATE_RECON, "Tamar", 0]],
        :won => ["The scouts leave the map and run. Mei holds it over a gate lantern until it curls into ash.",
                 { :script => proc { |_ctx|
                     Prismfall::CloneGauntlet.record(:partner, "Kunoichi Mei", decoys: ["Genin Kai", "Genin Nori", "Master Renzo", "Chief Haru"])
                   } },
                 [:MEI, :happy, "Good flank. Fernveil stays hidden another season."],
                 { :complete => true }],
        :lost => [[:MEI, :serious, "They got away with nothing, at least. Heal up. They'll be back, and so will we."]] }
    ],
    :after => [[:MEI, :neutral, "Directorate grey shows up a long way off in a green wood. Remember that."]]
  }
}))

#--- Part III: the stolen scroll (a chase across Isenmar) ----------------------------------------------------------------
tr.quest(:FV_SCROLL, FV_BASE.merge({
  :title => "The Stolen Scroll", :giver => "Master Renzo", :where => "Fernveil, then Ebbmouth, the Whalebone Road and Rimeholt",
  :points => 4, :rec_level => 60, :chapter => 10, :unlock => "badges >= 9", :requires => [:FV_CANOPY],
  :summary => "Kage, a former Academy student, has stolen the Scroll of Dew and run north. Follow him.",
  :steps => { :ebbmouth  => "Ask on Ebbmouth's docks where the hooded runner went.",
              :whalebone => "Follow the runner up the Whalebone Road.",
              :quay      => "Corner Kage in Rimeholt's Thane's Harbour.",
              :return    => "Bring the Scroll of Dew back to Chief Haru in Fernveil." },
  :reward => { :money => 6000 },
  :scenes => {
    :offer => [
      "A bell rings over Fernveil, three times and then once.",
      [:RENZO, :angry, "The Scroll of Dew is gone from the shrine. Kage took it—one of mine, once. He left the Academy with a grudge and came back for the one thing we told him he could never read."],
      [:RENZO, :serious, "He ran for the coast. Ebbmouth's docks see everyone who leaves Elowen by sea."],
      { :choice => [:RENZO, :serious, "Will you bring it back?"], :cancel => 1, :options => [
        ["I'll find him.", [{ :accept => true }, [:RENZO, :neutral, "Ask the dockhands. Kage was never good at being forgettable."]]],
        ["Not now.", [[:RENZO, :neutral, "Every hour puts him a mile further north."]]]] }
    ],
    :ebbmouth => [
      [:DOCKHAND, :neutral, "A hooded runner? Came over the warehouse roofs at dawn, jumping gaps no sane body would jump."],
      [:DOCKHAND, :neutral, "Last I saw, he was on the snow road north. The Whalebone Road, toward Rimeholt."],
      { :step => :whalebone }
    ],
    :whalebone => [
      "A cloaked figure stands in the snow with its back to you...",
      "...and bursts into a puff of smoke. A stuffed sack in a borrowed cloak drops into the drift.",
      [:KAGE, :smug, "Fernveil sent a tourist? Turn back. Rimeholt's harbour freezes over faster than you'd think."],
      { :step => :quay }
    ],
    :quay => [
      [:KAGE, :angry, "They kept it locked in a shrine for a hundred years and told us it was too dangerous to read. I'm done being told."],
      { :trainer => [:NINJA_ROGUE, "Kage", 0],
        :won => ["Kage drops the scroll case on the ice and is over the harbour wall before it stops rolling.",
                 { :step => :return }, "You pick up the Scroll of Dew."],
        :lost => [[:KAGE, :smug, "Go home. Tell Renzo the scroll's in better hands."]] }
    ],
    :return => [
      [:HARU, :neutral, "The Scroll of Dew... still sealed. Kage never broke the knot."],
      [:HARU, :neutral, "He thinks we hid it out of fear. We hid it because every hand that opened it wanted something from it. Choose something from the village, \\PN—you have earned it."],
      { :choice => [:HARU, :neutral, "Which will you take?"], :options => [
        ["Wise Glasses.", [{ :item => [:WISEGLASSES, 1] }]],
        ["Muscle Band.", [{ :item => [:MUSCLEBAND, 1] }]]] },
      { :complete => true }
    ],
    :after => [[:RENZO, :sad, "Kage is still out there. Fernveil taught him to vanish. We never taught him where to stop."]]
  }
}))

#--- Part IV: Froakie (12 badges), Ren's copies (13), the stone (16) -----------------------------------------------------
tr.quest(:FV_SHADOWS, FV_BASE.merge({
  :title => "Five Shadows, One Truth", :giver => "Chief Haru", :where => "Fernveil, the village square",
  :points => 5, :rec_level => 75, :chapter => 13, :unlock => "badges >= 12", :requires => [:FV_SCROLL],
  :summary => "Chief Haru gives you a stream-raised Froakie. Illusionist Ren will test what you remember of your own road.",
  :steps => { :copies => "With thirteen badges, find the real Illusionist Ren among his copies in the square." },
  :reward => { :money => 8000 },
  :scenes => {
    :offer => [
      [:HARU, :neutral, "The stream behind the shrine raises one Froakie a generation. This one has been watching you since you brought the scroll home."],
      [:HARU, :neutral, "Take it. Ren will want to meet you both when you hold thirteen badges—he tests every shinobi who carries one of ours."],
      { :accept => true },
      { :gift => :FV_FROAKIE },
      [:HARU, :neutral, "Raise it well. A Froakie remembers who it chose."]
    ],
    :copies => [
      [:REN, :smug, "Five shadows, one truth—every copy I cast lies about your own road. Only I will tell it straight."],
      "Five Illusionist Rens step out of the lantern light.",
      { :clone_gauntlet => [:fernveil_copy, [:NINJA_PHANTOM, "Ren", 0]],
        :won => [[:REN, :happy, "You found the one that was mine. Haru keeps a stone for those who do."],
                 { :complete => true }],
        :lost => [[:REN, :neutral, "The leaves scatter, and so do I. Come back to the square when your memory is sharper."]] }
    ],
    :after => [[:REN, :neutral, "Four lies and one honest memory. Most people trust the loudest copy."]]
  }
}))

# The stone: S-rated Mega Greninja waits for Act V (PrismfallMega::S_MEGA_BADGES = 16); Haru keeps it until then.
tr.quest(:FV_STONE, FV_BASE.merge({
  :title => "The Humming Heartstone", :giver => "Chief Haru", :where => "Fernveil, the Elder Fern Shrine",
  :points => 2, :rec_level => 85, :chapter => 17, :unlock => "badges >= 16", :requires => [:FV_SHADOWS],
  :summary => "Chief Haru has kept a stone for the shinobi who saw through Ren's copies.",
  :steps => { :take => "Take the stone from Chief Haru." },
  :reward => { :items => [[:GRENINJITE, 1]] },
  :scenes => {
    :offer => [
      [:HARU, :neutral, "Ren tells me you saw through him. Then this is yours: a stone cut from the same heart as mine."],
      { :accept => true },
      { :complete => true },
      [:HARU, :neutral, "With a Mega Ring, your Greninja will remember everything it has ever been."]
    ],
    :waiting => [[:HARU, :neutral, "I am keeping a stone for you. Not yet—come back when you hold sixteen badges. Some power waits for the road to be ready."]],
    :after => [[:HARU, :neutral, "It hums when your Greninja is near. It always did when mine was."]]
  }
}))

#--- Part V: the Leaf Crown --------------------------------------------------------------------------------------------
tr.quest(:FV_CROWN, FV_BASE.merge({
  :title => "The Leaf Crown", :giver => "Chief Haru", :where => "Fernveil, beneath the Elder Fern Shrine",
  :points => 5, :rec_level => 90, :chapter => 18, :unlock => "badges >= 17", :requires => [:FV_SHADOWS],
  :summary => "Chief Haru will name a successor beneath the Elder Fern Shrine. Win the Leaf Crown from him.",
  :steps => { :duel => "Defeat Chief Haru beneath the Elder Fern Shrine." },
  :reward => { :money => 15000 },
  :scenes => {
    :offer => [
      [:HARU, :neutral, "Seventeen Badges and a road longer than most lives. The succession lantern is lit, \\PN."],
      [:HARU, :serious, "Every chief of Fernveil has had to beat the last one. I would rather lose to you than to anyone."],
      { :choice => [:HARU, :serious, "Will you fight me for the Leaf Crown?"], :cancel => 1, :options => [
        ["I will.", [{ :accept => true }, { :run => :duel }]],
        ["Not yet.", [[:HARU, :neutral, "The lantern burns until you're ready."]]]] }
    ],
    :duel => [
      { :trainer => [:NINJA_CHIEF, "Haru", 0],
        :won => [[:HARU, :happy, "The leaves have chosen. Fernveil is in your keeping, Shadow."],
                 [:HARU, :neutral, "Every chief leaves the next one an heirloom. Take one of mine."],
                 { :choice => [:HARU, :neutral, "Which heirloom?"], :options => [
                   ["Focus Sash.", [{ :item => [:FOCUSSASH, 1] }]],
                   ["Loaded Dice.", [{ :item => [:LOADEDDICE, 1] }]]] },
                 { :flag => [:shadow_of_fernveil, true] }, { :complete => true }],
        :lost => [[:HARU, :neutral, "Not today. The lantern will still be lit tomorrow."]] }
    ],
    :after => [[:HARU, :happy, "Shadow of Fernveil. The ferns will bow when you walk under them. Ignore them; they'll get over it."]]
  }
}))

#--- The Froakie ---------------------------------------------------------------------------------------------------------
# A starter line (exempt from line floors); Torrent, not Protean (Battle Bond, Ash and Mega are the S forms, floor 16).
# The level is floored to the segment's band like every gift (006): about 67 at 12 badges.
Prismfall::EventMons.register(:FV_FROAKIE, { :kind => :gift, :species => :FROAKIE, :level => 67, :ability => :TORRENT,
  :nature => :HASTY, :ivs => 25, :badges => 12, :map => 530, :chapter => 13,
  :where => "Fernveil, Chief Haru (Five Shadows, One Truth)",
  :why => "a starter line, the user's call for the start of Act IV (2026-12-19); Torrent, and the Mega stone waits for 16" })
