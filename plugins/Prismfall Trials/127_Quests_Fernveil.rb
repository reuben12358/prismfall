#===============================================================================
# Prismfall Trials - 127 Fernveil, the hidden village: "The Veil of Leaves" (five parts)
#-------------------------------------------------------------------------------
# Gemini's design and village (design/FERNVEIL_NINJA_ARC.md, maps 530/531, the five leaf-marks on 524); the quests,
# teams and rewards are Claude's (2026-12-20). Dialogue voiced by Gemini (PF-22). Map events:
# mapgen/layouts/story_zzz_fernveil.py (530's ninjas and the Part III chase on 160 / 712 / 300); talk rows in
# 159_Talk_Fernveil.rb (TALK is defined in 150).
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
      [:RENZO, :neutral, "Welcome to Fernveil's cedar ring, \\PN."],
      [:RENZO, :neutral, "Every student under these fronds starts the same way: three spars with Kai, Nori, and Taro."],
      [:RENZO, :neutral, "Back to back, no Healing Lodge between bouts. Clear all three and you earn the Leaf Ribbon."],
      { :choice => [:RENZO, :neutral, "Care to step onto the moss?"], :cancel => 1, :options => [
        ["I'm ready.", [
          { :accept => true },
          { :script => proc { |_ctx|
              if $player && $player.party && $player.party[0]
                Prismfall::CloneGauntlet.record(:academy_lead, $player.party[0].species)
                Prismfall::CloneGauntlet.record(:academy_badges, $player.badge_count)
              end
            } },
          [:RENZO, :neutral, "Pay attention to who leads your team onto this moss today."],
          [:RENZO, :neutral, "Our illusionists like testing what a trainer remembers of their own start."],
          { :run => :spars }]],
        ["Not yet.", [[:RENZO, :neutral, "The ring isn't going anywhere. Take your time, though Kai is already bouncing on his heels."]]]] }
    ],
    :spars => [
      [:KAI, :happy, "First bout of the Entrance Test! Speed beats weight. Let's see if you can read the wind!"],
      { :gauntlet => [[:NINJA_GENIN, "Kai", 0], [:NINJA_GENIN, "Nori", 0], [:NINJA_GENIN, "Taro", 0]], :heal_between => false,
        :won => [[:TARO, :surprised, "Wait, all three of us in one run? You didn't even pause for breath!"],
                 [:RENZO, :happy, "Steady footing, clean nerve. Tie this on, \\PN. The Leaf Ribbon is yours."],
                 [:RENZO, :neutral, "Fernveil's hearth, bank, and job board stand open to you from today."],
                 { :flag => [:leaf_ribbon, true] }, { :complete => true }],
        :lost => [[:RENZO, :neutral, "No shame in tasting the moss on your first try."],
                  [:RENZO, :neutral, "Catch your breath at the Lodge and come back when your stance feels settled."]] }
    ],
    :after => [[:RENZO, :neutral, "A Leaf Ribbon never made a shinobi on its own. It's the discipline behind it that counts."],
               [:RENZO, :neutral, "Best not let Kai hear that, though. He wore his to bed for a week."]]
  }
}))

#--- Part II: the scouts at the Lantern Gate -----------------------------------------------------------------------------
tr.quest(:FV_CANOPY, FV_BASE.merge({
  :title => "Shadow of the Canopy", :giver => "Kunoichi Mei", :where => "Fernveil, the Lantern Gate",
  :points => 3, :rec_level => 45, :chapter => 6, :unlock => "badges >= 5", :requires => [:FV_ACADEMY],
  :summary => "Directorate scouts cracked the leaf-marks to Fernveil's gate. Fight them beside Kunoichi Mei.",
  :steps => { :gate => "Fight the two Directorate scouts beside Mei at Fernveil's Lantern Gate." },
  :reward => { :items => [[:MIRACLESEED, 1], [:EXPCANDYM, 3]] },
  :scenes => {
    :offer => [
      [:MEI, :serious, "Directorate timber-scouts have been working the Briarwick treeline since first light."],
      [:MEI, :serious, "Two of them read our leaf-marks. They're right outside the Lantern Gate with charcoal."],
      [:MEI, :serious, "If that sketch leaves Gossamer Wood, Fernveil stops being hidden."],
      { :choice => [:MEI, :neutral, "Stay low, keep quiet, and take my left flank. Coming?"], :cancel => 1, :options => [
        ["Lead the way.", [{ :accept => true }, { :run => :gate }]],
        ["Give me a moment.", [[:MEI, :neutral, "Make it quick. They sketch fast, and the breeze is turning."]]]] }
    ],
    :gate => [
      [:MEI, :serious, "There, under the gate lanterns. Two slate coats pinning a map down with a river stone."],
      [:MEI, :serious, "Left flank, \\PN. Now!"],
      { :partner_battle => [[:NINJA_KUNOICHI, "Mei", 0], [:DIRECTORATE_RECON, "Sorrel", 0], [:DIRECTORATE_RECON, "Tamar", 0]],
        :won => [[:MEI, :neutral, "They broke for the fernline. Good. Let the gate lantern burn their sketch to ash."],
                 { :script => proc { |_ctx|
                     Prismfall::CloneGauntlet.record(:partner, "Kunoichi Mei", decoys: ["Genin Kai", "Genin Nori", "Master Renzo", "Chief Haru"])
                   } },
                 [:MEI, :happy, "Clean flank, \\PN. Fernveil stays off the Directorate's books another season."],
                 { :complete => true }],
        :lost => [[:MEI, :serious, "They ran empty-handed, at least. I tore their sketch in half while you pulled back."],
                  [:MEI, :serious, "Patch up at the Lodge. Directorate recon always circles back for a second look."]] }
    ],
    :after => [[:MEI, :neutral, "Directorate slate stands out clean against wet moss. Makes tracking them simpler, at least."]]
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
      [:RENZO, :serious, "You heard the iron watch-bell, \\PN. Three sharp strikes, then one low note."],
      [:RENZO, :angry, "The Scroll of Dew is gone from the Elder Shrine. Kage took it."],
      [:RENZO, :serious, "One of my own students, years back. Left bitter, and came back for the scroll we sealed."],
      [:RENZO, :serious, "He ran north for the coast. Nobody slips out by sea without Ebbmouth's wharf hands seeing."],
      { :choice => [:RENZO, :serious, "Will you run him down and bring our scroll home?"], :cancel => 1, :options => [
        ["I'll find him.", [{ :accept => true },
                            [:RENZO, :neutral, "Ask along Ebbmouth's wharves first."],
                            [:RENZO, :neutral, "For a boy trained in quiet footwork, Kage never could resist an exit people remember."]]],
        ["Not now.", [[:RENZO, :neutral, "Don't wait long. Every hour puts more salt and snow between us and that seal."]]]] }
    ],
    :ebbmouth => [
      [:DOCKHAND, :neutral, "Hooded runner? You mean the one who vaulted three fish crates instead of using the stairs?"],
      [:DOCKHAND, :neutral, "Pinched a coal barge's dinghy at sunrise and pointed straight for the frostline."],
      [:DOCKHAND, :neutral, "Last I saw his cloak, he was running hard up the Whalebone Road toward Rimeholt."],
      { :step => :whalebone }
    ],
    :whalebone => [
      "A puff of cedar smoke bursts from the cloak. A stuffed grain sack drops into the snow.",
      [:KAGE, :smug, "Renzo really sent a newcomer to chase down his precious heirloom?"],
      [:KAGE, :serious, "Go home before your ears frost off. I'll be waiting down on Rimeholt's quay."],
      { :step => :quay }
    ],
    :quay => [
      [:KAGE, :angry, "A hundred years locked behind cedar lattice, and all Renzo ever said was 'not ready.'"],
      [:KAGE, :angry, "I'm done waiting for old men to decide when my hands are steady enough!"],
      { :trainer => [:NINJA_ROGUE, "Kage", 0],
        :won => [[:KAGE, :angry, "Tch... Keep the case, then. Tell Renzo the silk knot's still shut."],
                 "Kage drops the scroll-case on the frost and vaults the seawall before it stops rolling.",
                 { :step => :return },
                 "You retrieve the Scroll of Dew. Its silk knot is still unbroken."],
        :lost => [[:KAGE, :smug, "That's the best Fernveil's new favourite can muster?"],
                  [:KAGE, :serious, "Walk back south and tell Renzo the Scroll of Dew found hands bold enough for it."]] }
    ],
    :return => [
      [:HARU, :neutral, "The Scroll of Dew... and the silk knot is still unbroken."],
      [:HARU, :neutral, "Kage ran half the length of Velmora and still couldn't bring himself to break the seal."],
      [:HARU, :neutral, "He thinks we locked it away in fear. We sealed it because anger only reads its own shadow."],
      [:HARU, :neutral, "Choose a keepsake from the village, \\PN. You've earned it."],
      { :choice => [:HARU, :neutral, "Which will you take?"], :options => [
        ["Wise Glasses.", [{ :item => [:WISEGLASSES, 1] }]],
        ["Muscle Band.", [{ :item => [:MUSCLEBAND, 1] }]]] },
      { :complete => true }
    ],
    :after => [[:RENZO, :sad, "Kage is still out there in the frost somewhere."],
               [:RENZO, :sad, "We taught him how to vanish in six paces. We never taught him when to stand still."]]
  }
}))

#--- Part IV: Froakie (12 badges), Ren's copies (13), the stone (16) -----------------------------------------------------
tr.quest(:FV_SHADOWS, FV_BASE.merge({
  :title => "Five Shadows, One Truth", :giver => "Chief Haru", :where => "Fernveil, the village square",
  :points => 5, :rec_level => 74, :chapter => 13, :unlock => "badges >= 12", :requires => [:FV_SCROLL],
  :summary => "Chief Haru entrusts you with a Froakie. Illusionist Ren will test your memory of the journey.",
  :steps => { :copies => "With thirteen badges, find the real Illusionist Ren among his copies in the square." },
  :reward => { :money => 8000 },
  :scenes => {
    :offer => [
      [:HARU, :neutral, "The cold brook behind the Elder Shrine raises only one Froakie a generation."],
      [:HARU, :neutral, "Ever since you brought the Scroll of Dew home, this little one hasn't left your tracks."],
      [:HARU, :neutral, "Take it with you, \\PN."],
      [:HARU, :neutral, "Once you hold thirteen Badges, face Illusionist Ren. He tests every brook-born's trainer."],
      { :accept => true },
      { :gift => :FV_FROAKIE },
      [:HARU, :neutral, "Look after it well. A Froakie never forgets the first hand it chose to jump into."]
    ],
    :copies => [
      [:REN, :neutral, "Five shadows, one truth. No guessing, no coin flips."],
      [:REN, :serious, "Four copies will tell neat lies about your own trail. Only I will speak plain fact."],
      "Five identical Rens step out from the lantern mist, every one watching in stillness.",
      { :clone_gauntlet => [:fernveil_copy, [:NINJA_PHANTOM, "Ren", 0]],
        :won => [[:REN, :happy, "Clean read. You didn't let a clever detail pull you off what you lived."],
                 [:REN, :neutral, "Go see Chief Haru when you're ready. He's kept a particular stone warm for you."],
                 { :complete => true }],
        :lost => [[:REN, :neutral, "The leaves scatter, and the true trail slipped past you. Steady your recall."],
                  [:REN, :neutral, "Meet me back in the square whenever your memory is settled."]] }
    ],
    :after => [[:REN, :neutral, "Four neat lies and one plain memory. Most people reach for whichever sounds grander."]]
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
      [:HARU, :neutral, "Ren stopped by. He says you read straight through all five of his shadows."],
      [:HARU, :neutral, "Then this is yours, \\PN. A heartstone split from the same river-vein as mine."],
      { :accept => true },
      { :complete => true },
      [:HARU, :neutral, "Pair it with your Mega Ring, and your Greninja will answer with everything it has."]
    ],
    :waiting => [[:HARU, :neutral, "I am keeping a humming stone safe for you beneath the shrine."],
                 [:HARU, :neutral, "Not yet, though. Bring me sixteen Badges first. That strength needs wide footing."]],
    :after => [[:HARU, :neutral, "Feel that faint hum when Greninja steps out? Mine still answers on the exact same note."]]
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
      [:HARU, :neutral, "Seventeen Badges, and dust from every kingdom in Velmora on your boots."],
      [:HARU, :neutral, "Look up, \\PN. The succession lantern is lit beneath the Elder Fern."],
      [:HARU, :serious, "Every chief Fernveil has known had to outlast the one standing before them."],
      [:HARU, :serious, "If my turn on this moss has to end, I'd rather lose to you than to anyone alive."],
      { :choice => [:HARU, :serious, "Will you face me here for the Leaf Crown?"], :cancel => 1, :options => [
        ["I will.", [{ :accept => true }, { :run => :duel }]],
        ["Not yet.", [[:HARU, :neutral, "Take your time. The succession lantern burns steady until you step back in."]]]] }
    ],
    :duel => [
      { :trainer => [:NINJA_CHIEF, "Haru", 0],
        :won => [[:HARU, :happy, "There it is. The wind turned, and the leaves chose. Fernveil is in steady hands, Shadow."],
                 [:HARU, :neutral, "Every chief leaves their successor an heirloom from the cedar chest. Take what fits you."],
                 { :choice => [:HARU, :neutral, "Which heirloom will you carry?"], :options => [
                   ["Focus Sash.", [{ :item => [:FOCUSSASH, 1] }]],
                   ["Loaded Dice.", [{ :item => [:LOADEDDICE, 1] }]]] },
                 { :flag => [:shadow_of_fernveil, true] }, { :complete => true }],
        :lost => [[:HARU, :neutral, "Not this evening. My footing held a little longer than I expected."],
                  [:HARU, :neutral, "Rest at the Lodge. The succession lantern will still be burning tomorrow."]] }
    ],
    :after => [[:HARU, :happy, "Shadow of Fernveil. Even the young genin straighten their posture when you walk past."]]
  }
}))

#--- The Froakie ---------------------------------------------------------------------------------------------------------
# A starter line (exempt from line floors); Torrent, not Protean (Battle Bond, Ash and Mega are the S forms, floor 16).
# The level is floored to the segment's band like every gift (006): about 67 at 12 badges.
Prismfall::EventMons.register(:FV_FROAKIE, { :kind => :gift, :species => :FROAKIE, :level => 67, :ability => :TORRENT,
  :nature => :HASTY, :ivs => 25, :badges => 12, :map => 530, :chapter => 13,
  :where => "Fernveil, the Veil-Gate Shrine (12 badges)",
  :why => "a starter line, the user's call for the start of Act IV (2026-12-19); Torrent, and the Mega stone waits for 16" })

#--- The Shedinja (Reuben 2026-12-21) ------------------------------------------------------------------------------------
# The one exception to the complete-counter rule (design/warden_gates.json rules.hard_counters): Wonder Guard walls any
# Warden whose type can't hit Bug/Ghost. Nincada is no longer wild; Shedinja is Fernveil's reward for the B-Rank (Act III),
# from 10 badges: the next Warden, Odessa, is Flying, and Ilsa carries Stealth Rock, Mystical Fire, Flamethrower and
# Shadow Ball. The level is floored to the band like every gift.
Prismfall::EventMons.register(:FV_SHEDINJA, { :kind => :gift, :species => :SHEDINJA, :level => 63, :nature => :ADAMANT,
  :ivs => 25, :badges => 10, :map => 530, :chapter => 11, :counter_ok => true,
  :where => "Fernveil, the Veil-Gate Shrine (after the B-Rank)",
  :why => "the user's call (2026-12-21): Shedinja is the one complete counter allowed, as a Fernveil reward in Act III" })

# The Veil-Gate Shrine's keeper (Gemini's Shedinja, fernveil_hub.py): Gemini's lines, with the gifts through the registry
# (band level, Torrent, once each) instead of a bare pbAddPokemon, and the B-Rank Shedinja before them.
def pf_fv_shrine
  b = $player ? $player.badge_count : 0
  em = Prismfall::EventMons
  b_rank = defined?(PrismfallPMD) && Array(PrismfallPMD.state[:cleared_ranks]).include?(:B)
  if b >= 16 && !pfm?(:fv_greninjite_given) && !Prismfall::Trials.done?(:FV_STONE) && !$bag.has?(:GRENINJITE)
    pfm_set(:fv_greninjite_given)
    pbReceiveItem(:GRENINJITE)
    pbMessage(_INTL("Shedinja: The Veil-Gate remembers sixteen Badges... accept the Shadow-Spirit's Greninjite."))
  elsif b >= 12 && ![:gifted, :joined, :caught, :promised].include?(em.status(:FV_FROAKIE))
    if pf_event_gift(:FV_FROAKIE)
      pfm_set(:fv_froakie_given)
      pbMessage(_INTL("Shedinja: Twelve Badges across Velmora. A young Froakie steps from the mist to join you."))
    end
  elsif b >= 10 && b_rank && ![:gifted, :joined, :caught, :promised].include?(em.status(:FV_SHEDINJA))
    pbMessage(_INTL("Shedinja: Bamboo Peak answered your B-Rank step. This shed shell chooses to walk with you."))
    pf_event_gift(:FV_SHEDINJA)
  else
    pbMessage(_INTL("Shedinja: Clear Bamboo Peak at B-Rank, then return at 12 and 16 Badges for the Veil's gifts."))
  end
end
