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
      [:RENZO, :neutral, "Welcome to Fernveil's cedar ring, \\PN. Every shinobi who walks under these fronds begins the same way—three spars: Kai, Nori, and Taro."],
      [:RENZO, :neutral, "Back to back, no Healing Lodge between bouts, and no begging the ferns for mercy. Best all three and you tie on the Leaf Ribbon."],
      { :choice => [:RENZO, :neutral, "Care to step onto the moss?"], :cancel => 1, :options => [
        ["I'm ready.", [
          { :accept => true },
          { :script => proc { |_ctx|
              if $player && $player.party && $player.party[0]
                Prismfall::CloneGauntlet.record(:academy_lead, $player.party[0].species)
                Prismfall::CloneGauntlet.record(:academy_badges, $player.badge_count)
              end
            } },
          [:RENZO, :neutral, "Keep a sharp eye on who leads your team onto this ground today. Our illusionists have a wicked habit of quizzing your memory later."],
          { :run => :spars }]],
        ["Not yet.", [[:RENZO, :neutral, "The ferns aren't going anywhere. Neither are those three, though Kai's already bouncing on his heels."]]]] }
    ],
    :spars => [
      [:KAI, :happy, "First blade of the Entrance Test! Speed beats steel every time—let's see if you can read the wind!"],
      { :gauntlet => [[:NINJA_GENIN, "Kai", 0], [:NINJA_GENIN, "Nori", 0], [:NINJA_GENIN, "Taro", 0]], :heal_between => false,
        :won => [[:TARO, :surprised, "Wait—all three of us, in one breath? Not even a breather between spars?!"],
                 [:RENZO, :happy, "Clean footwork, steadier nerve. Tie this on, \\PN—the Leaf Ribbon. Fernveil's hearth, bank, and job board stand open to you."],
                 { :flag => [:leaf_ribbon, true] }, { :complete => true }],
        :lost => [[:RENZO, :neutral, "No shame in kissing the moss on your first try. Catch your breath at the Lodge and come back when your stance settles."]] }
    ],
    :after => [[:RENZO, :neutral, "A Leaf Ribbon never made a shinobi on its own—it's what you carry while wearing it that counts. Try not to let Kai hear you say that."]]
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
      [:MEI, :serious, "Directorate timber-scouts have been sniffing along the Briarwick treeline since dawn. Two of them actually cracked our leaf-marks."],
      [:MEI, :serious, "They're crouched outside the Lantern Gate right now with charcoal and parchment. If that sketch leaves Gossamer Wood, Fernveil stops being a secret."],
      { :choice => [:MEI, :neutral, "Stay low, keep your voice down, and cover my left flank. Coming?"], :cancel => 1, :options => [
        ["Lead the way.", [{ :accept => true }, { :run => :gate }]],
        ["Give me a moment.", [[:MEI, :neutral, "A moment. Not half an afternoon—they draw fast."]]]] }
    ],
    :gate => [
      "Two figures in Directorate slate-grey crouch beneath the gate lanterns, a half-drawn map of Fernveil pinned flat under a river stone.",
      [:MEI, :serious, "Left flank, \\PN—now!"],
      { :partner_battle => [[:NINJA_KUNOICHI, "Mei", 0], [:DIRECTORATE_RECON, "Sorrel", 0], [:DIRECTORATE_RECON, "Tamar", 0]],
        :won => ["The scouts bolt for the fernline without looking back. Mei lifts their half-drawn map over a gate lantern until the paper curls into weightless ash.",
                 { :script => proc { |_ctx|
                     Prismfall::CloneGauntlet.record(:partner, "Kunoichi Mei", decoys: ["Genin Kai", "Genin Nori", "Master Renzo", "Chief Haru"])
                   } },
                 [:MEI, :happy, "Clean flank, zero loose ink. Fernveil stays off the Directorate's ledgers another season—thank you, \\PN."],
                 { :complete => true }],
        :lost => [[:MEI, :serious, "They bolted empty-handed, at least—I tore the map in half while you pulled back. Heal up; Directorate scouts always double back."]] }
    ],
    :after => [[:MEI, :neutral, "Directorate grey sticks out a mile off against green moss. You'd think an empire with that many ledgers could afford green cloaks."]]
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
      "The iron watch-bell above Fernveil tolls—three sharp strikes, a breath, and one low note.",
      [:RENZO, :angry, "The Scroll of Dew is gone from the Elder Shrine. Kage took it—one of my own students, years back. Left the ring with a bruised pride and came back for the one ink-roll we swore he'd never touch."],
      [:RENZO, :serious, "He broke north toward the coast. Nobody slips out of Elowen by sea without Ebbmouth's dockhands seeing their boots."],
      { :choice => [:RENZO, :serious, "Will you run him down and bring our scroll home?"], :cancel => 1, :options => [
        ["I'll find him.", [{ :accept => true }, [:RENZO, :neutral, "Ask along Ebbmouth's wharves. For a boy trained in stealth, Kage could never resist making an exit people talk about."]]],
        ["Not now.", [[:RENZO, :neutral, "Don't wait long. Every hour puts another league of salt and snow between us and that seal."]]]] }
    ],
    :ebbmouth => [
      [:DOCKHAND, :neutral, "A hooded runner? Oh, you mean the show-off who vaulted three herring crates at sunrise just to avoid using the stairs like a normal person?"],
      [:DOCKHAND, :neutral, "Took a coal barge's dinghy straight for the frostline—last I spotted his cloak, he was booking it up the Whalebone Road toward Rimeholt."],
      { :step => :whalebone }
    ],
    :whalebone => [
      "A dark-cloaked silhouette stands motionless in the swirling snow with its back turned to you...",
      "...and pops into a theatrical cloud of cedar smoke! A weighted grain sack in a borrowed cloak flops unceremoniously into the drift.",
      [:KAGE, :smug, "Ha! Renzo really sent an errand-runner to fetch his precious heirloom? Go home before your ears frost off—Rimeholt's harbour freezes faster than Fernveil's little tricks!"],
      { :step => :quay }
    ],
    :quay => [
      [:KAGE, :angry, "A hundred years locked behind cedar lattice, and all Renzo ever said was 'you aren't ready.' I'm done waiting for old men to hand out permission!"],
      { :trainer => [:NINJA_ROGUE, "Kage", 0],
        :won => ["Kage's jaw tightens. He drops the lacquered scroll-case onto the frosted stone and vaults cleanly over the harbour seawall before the cylinder even stops rolling.",
                 { :step => :return }, "You retrieve the Scroll of Dew—its silk knot still unbroken."],
        :lost => [[:KAGE, :smug, "That's the best Fernveil's new favourite can muster? Walk back south and tell Renzo the Scroll of Dew finally found someone brave enough to carry it."]] }
    ],
    :return => [
      [:HARU, :neutral, "The Scroll of Dew... and the silk knot is still untouched. Kage ran half the length of Velmora and still couldn't bring himself to break the seal."],
      [:HARU, :neutral, "He thinks we locked it away out of fear. We locked it away because every hand that reaches for it in anger only reads back its own shadow. Choose a keepsake from the village, \\PN—you've earned it."],
      { :choice => [:HARU, :neutral, "Which will you take?"], :options => [
        ["Wise Glasses.", [{ :item => [:WISEGLASSES, 1] }]],
        ["Muscle Band.", [{ :item => [:MUSCLEBAND, 1] }]]] },
      { :complete => true }
    ],
    :after => [[:RENZO, :sad, "Kage is still out there in the frost somewhere. We taught him how to vanish in six paces—we just never taught him when to stand still."]]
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
      [:HARU, :neutral, "The cold brook behind the Elder Shrine raises only one Froakie a generation. Ever since you brought the Scroll of Dew home, this little watcher hasn't taken its eyes off your boots."],
      [:HARU, :neutral, "Take it with you, \\PN. Once you hold thirteen Badges, step into the square and face Illusionist Ren—he tests every shinobi who raises one of our brook-born."],
      { :accept => true },
      { :gift => :FV_FROAKIE },
      [:HARU, :neutral, "Look after it well. A Froakie never forgets the first hand it chose to jump into."]
    ],
    :copies => [
      [:REN, :smug, "Five shadows, one truth—and not a single coin-flip to save you. Every phantom I cast tells a neat, convincing lie about your own road; only the real me tells it straight."],
      "Five identical Illusionist Rens step smoothly out of the lantern mist, every one wearing the exact same crooked smile.",
      { :clone_gauntlet => [:fernveil_copy, [:NINJA_PHANTOM, "Ren", 0]],
        :won => [[:REN, :happy, "Well, well—you spotted the real grin on the first cut! Go see Chief Haru when you're ready; he's been warming a very particular stone for anyone who sees through me."],
                 { :complete => true }],
        :lost => [[:REN, :neutral, "Poof go the leaves, and poof goes your streak! Dust off your memory and meet me back in the square whenever you're sharp again."]] }
    ],
    :after => [[:REN, :neutral, "Four polished lies and one plain memory. You'd be amazed how often people pick whichever copy sounds the most dramatic."]]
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
      [:HARU, :neutral, "Ren came by grinning like a Meowth that stole the cream—he says you cut right through his five shadows. Then this belongs in your palm, \\PN: a heartstone split from the same river-vein as mine."],
      { :accept => true },
      { :complete => true },
      [:HARU, :neutral, "Pair it with your Mega Ring, and your Greninja will answer with everything it has ever been."]
    ],
    :waiting => [[:HARU, :neutral, "I am keeping a humming stone safe for you beneath the shrine. Not quite yet—bring me sixteen Badges first. Power like this asks for a road wide enough to hold it."]],
    :after => [[:HARU, :neutral, "Feel that faint hum in your pocket whenever Greninja steps out? Mine still sings the exact same note."]]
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
      [:HARU, :neutral, "Seventeen Badges, and dust from every kingdom in Velmora on your hem. Look up, \\PN—the succession lantern is lit beneath the Elder Fern."],
      [:HARU, :serious, "Every chief Fernveil has ever known had to outlast the one standing before them. If my time on this moss has to end, I'd rather lose to you than to anyone alive."],
      { :choice => [:HARU, :serious, "Will you cross blades with me for the Leaf Crown?"], :cancel => 1, :options => [
        ["I will.", [{ :accept => true }, { :run => :duel }]],
        ["Not yet.", [[:HARU, :neutral, "Take your time. The succession lantern burns steady until you step back into the light."]]]] }
    ],
    :duel => [
      { :trainer => [:NINJA_CHIEF, "Haru", 0],
        :won => [[:HARU, :happy, "There it is—the wind turned, and the leaves chose. Fernveil rests in steady hands now, Shadow."],
                 [:HARU, :neutral, "Every chief leaves their successor an heirloom from the cedar chest. Choose whichever serves your road best."],
                 { :choice => [:HARU, :neutral, "Which heirloom will you carry?"], :options => [
                   ["Focus Sash.", [{ :item => [:FOCUSSASH, 1] }]],
                   ["Loaded Dice.", [{ :item => [:LOADEDDICE, 1] }]]] },
                 { :flag => [:shadow_of_fernveil, true] }, { :complete => true }],
        :lost => [[:HARU, :neutral, "Not this evening—these old knees still have one sprint left in them! Rest at the Lodge; the lantern will still be waiting tomorrow."]] }
    ],
    :after => [[:HARU, :happy, "Shadow of Fernveil. Half the fronds in the village dip when you walk past now—ignore them, it goes straight to their roots."]]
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
      pbMessage(_INTL("Shedinja: Twelve Badges earned across Velmora. A young Froakie steps from the mist to join your human journey."))
    end
  elsif b >= 10 && b_rank && ![:gifted, :joined, :caught, :promised].include?(em.status(:FV_SHEDINJA))
    pbMessage(_INTL("Shedinja: Bamboo Peak bowed to your step at B-Rank... A hollow husk left behind in the mist chooses to walk your human road."))
    pf_event_gift(:FV_SHEDINJA)
  else
    pbMessage(_INTL("Shedinja (Veil-Gate Keeper): Beyond this mist lies Velmora. Clear Bamboo Peak at B-Rank—and return with 12 Badges, then 16—to claim the Veil's gifts."))
  end
end
