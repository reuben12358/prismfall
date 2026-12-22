#===============================================================================
# Prismfall Trials - 142 The Main Quest on a story-reboot save (Claude, 2026-12-16)
#-------------------------------------------------------------------------------
# The Main tab, its pinned HUD box and the "Main Quest updated" banner read Prismfall::MainQuest.current (014), which
# derives the objective from the old story's counters (S101-S110, CH4_STEP, CH5_STEP...). On a save that plays the
# reboot's Act I (S195, Core 053) those counters never move, so a new player was told to find Kestrel all through
# Chapter 1 and to "earn the first badge in Saltmere" in Briarwick. Found by the blind playthrough of 2026-12-16.
#
# Here: while the reboot plays (Prismfall::Reboot.act1?) and V102 STORY_CHAPTER is 0-5, the objective comes from the
# reboot's own steps (V150-V153 RB_CH1..4_STEP; story/50-53_REBOOT_SCRIPT_CH*.md), with the reboot's chapter titles.
# Chapter 0 (the ferry) is the reboot's Chapter 1. Chapter 5 is Act II's first line until Act II is rebuilt.
# Tessa's section (Interlude 6) has its own line. The old tables (015) are untouched and still drive the old story.
# Lines are functional; Gemini is welcome to rewrite them (same keys).
#
# 2026-12-18 (the blind read of Acts II-III): each chapter's last line used to carry the road to the next town
# ("Take the Ashmarch and Ironway west..."), but the scene that ends a chapter sets STORY_CHAPTER in the same breath,
# so that line was never on screen: after Gym 11 the player stood in Skyreach with "earn Ilsa's badge" and nothing,
# spoken or written, about the eleven maps between there and Lucent. The road is now in the first line of the chapter
# it leads into, by the names on the maps the walk crosses (tools/harness/visual/rb_ch1, the walked road). The pinned
# HUD box shows two lines and cuts the rest, so the next leg comes first in each line; the Quests screen has it all.
#===============================================================================
module Prismfall
  module MainQuest
    REBOOT_TITLES = {
      1  => "Low Tide, Open Road",
      2  => "Threads Under Tension",
      3  => "Whiteout & Saltwater",
      4  => "Lights Out in Lumen",
      5  => "Old Ink Under Sand",
      6  => "The Bitter Runoff",
      7  => "Embers on the Ashmarch",
      8  => "Reid's Bridge",
      9  => "The Siege of Verdance",
      10 => "The Thaw & The Split Road",
      11 => "Stormwatch Spire",
      12 => "The Palace of Glass",
      13 => "Deep Seam, Living Stone",
      14 => "The Quiet Vigil",
      15 => "The Iron Crucible",
      16 => "Drowned Sanctuary",
      17 => "Roots Under Moonlight",
      18 => "Fire Meets Flood",
      19 => "The Eighteen Gates & The Festival",
      20 => "The Bound Jewel & The Open Sky"
    }.freeze
    REBOOT_STEP_VARS = {
      1 => 150, 2 => 151, 3 => 152, 4 => 153,
      5 => 154, 6 => 155, 7 => 156, 8 => 157,
      9 => 158, 10 => 159, 11 => 160, 12 => 161,
      13 => 162, 14 => 163, 15 => 164, 16 => 165,
      17 => 166, 18 => 167, 19 => 168, 20 => 169
    }.freeze
    # [chapter][step] = [title, text]; step n = the scene that comes next (the layers' docstrings)
    REBOOT_OBJECTIVES = {
      1 => {
        0 => ["The last ferry", "The Dovetail is pulling into Ferrow's Landing. Go up on deck."],
        1 => ["Ferrow's Landing", "You've arrived. Step off the Dovetail onto Ferrow's pier."],
        2 => ["A first partner", "Professor Larch is waiting at the Larch Research Station. Pick your first partner."],
        3 => ["Ferrow's pier", "Reid is down on Ferrow's pier. Go and say hello."],
        4 => ["The Ferrymen's Mile", "Head north out of Ferrow's Landing onto the Ferrymen's Mile."],
        5 => ["Saltmere", "Follow the coast west over Lacecliff Walk and Marram Down to Saltmere's harbour."],
        6 => ["Trouble on the breakwater", "A crowd is squaring off on Saltmere's breakwater. Go and see."],
        7 => ["The sea-cave", "The tide is out. Go down into Saltmere's tidal sea-cave."],
        8 => ["Gym 1: the Pell Playhouse", "Dorian Pell's Playhouse is open in Saltmere's Old Town. Earn your first badge."],
        9 => ["The Weavers' Road", "Saltmere's north gate is open to you. Take the Weavers' Road north over the Grey Saltings."]
      },
      2 => {
        0 => ["Gossamer Wood", "Cross the Grey Saltings, the Dyers' Ford and Thistledown Lea to reach Gossamer Wood."],
        1 => ["Briarwick", "The broods are home. Follow the trail through Gossamer Wood to Briarwick."],
        2 => ["The Loomhouse", "Tamsin is back. Go into the Loomhouse, Briarwick's gym."],
        4 => ["Gym 2: the Loomhouse", "Climb the Loomhouse to the Canopy and earn your second badge from Tamsin."],
        5 => ["The Hoar Road", "Briarwick's north gate is open. Climb Spinners' Rise onto the Hoar Road."]
      },
      3 => {
        0 => ["The Hoar Road", "Follow the Hoar Road over Frostwick Pass and down into Frostwick. The weather is turning."],
        1 => ["The dawn ridge", "Mila is checking the ridge trail above town at dawn: Rimewood Path, north of Frostwick."],
        2 => ["Ebbmouth", "The ridge is clear. Go north through the Rimewood and the Gullcry Cliffs to Ebbmouth."],
        3 => ["Gym 3: the Tidelock", "Marisol's Tidelock Gym is open in Ebbmouth. Earn your third badge."],
        4 => ["The Lock Road", "Ebbmouth's towpath gate is open. Take the Lock Road east to Lumen City."]
      },
      4 => {
        0 => ["The Lock Road", "Ebbmouth's towpath gate is open. Take the Lock Road east to Lumen City and its Circuit Gym."],
        1 => ["Gym 4: the Circuit Gym", "Rook is back. Earn your fourth badge at the Circuit Gym, on the west side of the Concourse."],
        2 => ["Lights out", "Something's wrong out on the Concourse. Go and see."],
        3 => ["Plate Vault 952", "Take the Lumen Spire's service lift down to Plate Vault 952, with Rook."],
        4 => ["The Brass Road", "Act I is over. Take the Brass Road west out of Lumen toward Duneholt."]
      },
      5 => {
        0 => ["The Brass Road", "Leave Lumen by the west gate. Go by Candle Down, the Highwold and the Brass Dunes to Copperdune, then across Sunbleach Flats to Duneholt."],
        1 => ["Elector's Palace", "Visit the Mural Gallery inside Duneholt's Elector's Palace with Tessa."],
        2 => ["Gym 5: The Dig", "Earn your fifth badge from Warden Sahar at Duneholt's Gym."],
        3 => ["The Ossuary of Dunes", "Follow Marrow Road to the Ossuary Script Vault and find what Dr. Solis uncovered."],
        4 => ["South to Mirefen", "Take the Leach Road south through Wormwood Lea toward Mirefen."]
      },
      6 => {
        0 => ["Wormwood Lea", "Go back along the Marrow Road, then south by the Kneeling Stones, the Leach Canyons and Charwell to Wormwood Lea. Juno is sampling the runoff there."],
        1 => ["Mirefen", "Head down the Gutterfall into Mirefen and check Corvin's Infirmary."],
        2 => ["The Lift-Strike", "Talk to Corvin outside his Infirmary—or clear the three Bone-Char Filter Towers first."],
        3 => ["Gym 6: Mirefen Gym", "Corvin's Gym doors are open. Earn your sixth badge."],
        4 => ["The Sulfur Road", "Head east over Leechman's Walk and Lake Sallow toward Cindervault."]
      },
      7 => {
        0 => ["Cindervault", "Leave Mirefen east over Leechman's Walk and Lake Sallow, then climb by Scaldwater and the Pyre Road to Cindervault's Forge Terraces. Brann is holding off Ashkaar radicals."],
        1 => ["Gym 7: The Foundry", "Challenge Warden Brann inside Cindervault's Foundry Gym for your seventh badge."],
        2 => ["The Ashmarch", "Take the Ashmarch and Ironway west toward Ironreach."]
      },
      8 => {
        0 => ["Ironreach", "Take the Ashmarch and the Ironway west from Cindervault and cross the Ore-Bridge. Go on by Candle Down, Wallshadow Row and the Long Drop to Ironreach, where Kaito is facing Commander Hollis."],
        1 => ["Gym 8: The Iron Pit", "Challenge Warden Kaito inside Ironreach Gym for your eighth badge."],
        2 => ["The Ore-Bridge", "Go back by the Long Drop, Wallshadow Row and Candle Down to the Ironway Ore-Bridge before dark. Someone pulled the deep-rail codes!"],
        3 => ["The Root Road", "Act II is over. Follow the Root Road north from Ironreach toward Verdance."]
      },
      9 => {
        0 => ["The Rootdeep", "Go back to Ironreach and north through the Tailings into the Rootdeep, on the way to Verdance."],
        1 => ["The Siege of Verdance", "Hurry on through Lanternroot, Prism Falls and the Briarway to Verdance's Market Terraces. Hollis and Roman are moving on the city."],
        2 => ["Gym 9: Verdance Gym", "Meet Warden Juno inside Verdance Gym to earn your ninth badge."],
        3 => ["The Hart Road", "Take the Hart Road north through the Hoarwood toward Whalebone Road and Rimeholt."]
      },
      10 => {
        0 => ["Whalebone Road", "Take the Hart's Run north out of Verdance, through the Hoarwood and over Frostfang Pass to the Whalebone Road. Captain Astrid's shields face Hollis's Mandate line there."],
        1 => ["Gym 10: Rimeholt Gym", "Challenge Warden Anja inside Rimeholt's Lake Hall Gym for your tenth badge."],
        2 => ["Whalebone Ice Vault", "Hurry through Whalebone Keep's Bailey and Mead Hall to the Ice Vault. Someone is drilling straight into Lake Rime!"],
        3 => ["The Mast Glacier", "Take Thane's Sled-Road north over Mast Glacier to Anchorhold's airship dock."]
      },
      11 => {
        0 => ["Airship Windcutter", "From Rimeholt's Sled Market take the Thane's Sled-Road over the Mast Glacier to Anchorhold, and board the Airship Windcutter for Skyreach."],
        1 => ["Skyreach", "Meet Warden Odessa outside Skyreach Gym as Mandate warrants hit the Tetherline."],
        2 => ["Gym 11: Skyreach Gym", "Return to Skyreach Gym and earn your eleventh badge in Odessa's Doubles arena."],
        3 => ["To Antumbra", "Slip through Conductors' Causeway and Looking-Glass Wood into Lucent."]
      },
      12 => {
        0 => ["Gym 12: Lucent Gym", "Leave Skyreach by the Skybridge Ward and Conductors' Causeway, down through the Wired Wood and Verdigris. Go on by Candle Down, Wallshadow Row and Kingsmead, then through the Looking-Glass Wood and over Mirror Mere to Lucent, and earn Warden Ilsa's badge."],
        1 => ["The Palace of Glass", "Hurry through the Speculum to the Palace of Glass and its Veiled Throne. Champion Harlan and Director Orin are already inside."],
        2 => ["Act IV: Ossaria", "Act III is over. The South Coachway out of Lucent leads to Cragholm; the Mandate has it shut for now."]
      },
      13 => {
        0 => ["Cragholm Lift Galleries", "Head south from Lucent into Cragholm's Lift Galleries to meet Warden Bastian."],
        1 => ["Gym 13: Cragholm Gym", "Challenge Warden Bastian inside Cragholm Gym for your thirteenth badge."],
        2 => ["Darkglass Mine B1F", "Seismic bells are ringing beneath Darkglass Mine—stop the drill on the Stone Plate vein!"],
        3 => ["South to Gravenmoor", "Cross Hindmoor and Downflame Road to Gravenmoor (optional: help the Bone-Carters on the Dry Tide)."]
      },
      14 => {
        0 => ["Lantern Hospice", "Visit Warden Ysolde at Gravenmoor's Lantern Hospice (or face her at the Cathedral gate)."],
        1 => ["Gym 14: Hollow Cathedral", "Challenge Warden Ysolde inside Gravenmoor Gym for your fourteenth badge."],
        2 => ["Reverse Depths", "Walk Noonless Road into the Barrow of the Wardens and face Giratina over the Spooky Plate."],
        3 => ["East to Cogsworth", "Follow Slag Mesa and Smokestack Parade into Cogsworth."]
      },
      15 => {
        0 => ["Strade Works Gate", "Confront Roman outside Cogsworth's Strade Works Foundry."],
        1 => ["Drafting Vault", "See what Dr. Solis hid inside Strade Works's Drafting Vault."],
        2 => ["Foundry Floor", "Calm Zekrom on Strade Works's Foundry Floor."],
        3 => ["Gym 15: Cogsworth Gym", "Challenge Warden Magnus inside Cogsworth Gym for your fifteenth badge."],
        4 => ["Down to Underveil", "Descend the Hanging Stair into Underveil."]
      },
      16 => {
        0 => ["Underveil Lantern Tiers", "Meet Maren and Warden Nyx beneath Underveil's Lantern Tiers."],
        1 => ["Drowned Cathedral", "Corner Vex inside the Drowned Cathedral of Aurel before he steals the Dread Plate."],
        2 => ["Gym 16: Underveil Gym", "Earn your sixteenth badge from Warden Nyx inside Underveil Gym."],
        3 => ["Brann's Forge", "Warden Brann is waiting in Underveil Gym with forged steel for your wrist."],
        4 => ["Act V: The Blind Road", "Act IV is over. Take The Throat and Blindwater into Gloaming."]
      },
      17 => {
        0 => ["Great Tree Roots", "Meet Warden Celestine beneath Gloaming's Great Tree and hold off Ilana's final ambush."],
        1 => ["Gym 17: Gloaming Gym", "Challenge Warden Celestine inside Gloaming's Fairy Doubles Cloister for your seventeenth badge."],
        2 => ["East to Wyrmrest", "Cross Gloamwood and Wyrmspine into Wyrmrest Stronghold."]
      },
      18 => {
        0 => ["Gym 18: Wyrmrest Gym", "Challenge Warden Sigrun inside Wyrmrest Gym for your eighteenth and final badge!"],
        1 => ["Wyrmscar Depths", "Follow Sigrun to the White-Flame Altar in Wyrmscar Depths to wake Reshiram."],
        2 => ["The Glass Dunes", "Hold or broker peace across the flooded Glass Dunes evacuation front."],
        3 => ["The Pilgrim Pass", "Ascend Pilgrim Pass and Coronation Road toward Crownhaven."]
      },
      19 => {
        0 => ["The Eighteen Gates", "Meet Commander Hollis (or the Last Alliance on Ruin) beneath Coronation Road's Eighteen Gates."],
        1 => ["Festival: Round of 16", "Step into Crownhaven's Temple-Arena Altar Stage for Opening Day (or face Harlan on the steps)."],
        2 => ["Festival: Quarterfinals", "Return to the Altar Stage for the Quarterfinals."],
        3 => ["Festival: Semifinals", "Step onto the Altar Stage for your Semifinal clash."],
        4 => ["Festival: Grand Final", "Challenge Champion Harlan & Zygarde Complete for Velmora's crown!"],
        5 => ["The Crucible Awakens", "The Altar Stage is fracturing—face the Crucible climax!"]
      },
      20 => {
        0 => ["The Prism Arena Finale", "Confront Director Orin Vey and the 17-Plate Convergence on the Altar Stage."],
        1 => ["Champion of Velmora", "Your story across Velmora is complete—Postgame Level Cap 100 is unlocked!"]
      }
    }.freeze
    REBOOT_SPIRE = ["The Lumen Spire", "Rook's Circuit Gym is shut while he's at the Exhibition preview. Find him up the Lumen Spire."].freeze
    REBOOT_MORNING = ["The morning after", "Step out of the Lumen Pokémon Center. Someone's been waiting by the steps."].freeze
    # V119 INTERLUDE_ACTIVE 6..10: Tessa (Ch2), Reid (Ch7), Mila (Ch11), Roman (Ch15), Tessa (Ch18)
    REBOOT_INTERLUDES = {
      6  => ["Tessa", "The hum in the wood",
             "You are Tessa. Something behind the old shrine in Gossamer Wood is scaring the silk-moths."],
      7  => ["Reid", "The Ashmarch",
             "You are Reid. Push west along the Ashmarch to clear Daro's ambush alone."],
      8  => ["Mila", "Stormwatch Spire",
             "You are Mila. Climb Stormwatch Spire to the roof switchboard and broadcast Tessa's proof."],
      9  => ["Roman", "Strade Works Foundry",
             "You are Roman. Inspect Dr. Solis's Drafting Vault inside Strade Works."],
      10 => ["Tessa", "The Glass Dunes Front",
             "You are Tessa. Hold the Bone-Carters' evacuation line on the Rimed Sands."]
    }.freeze

    def self.reboot?(ch = nil)
      return false if !defined?(Prismfall::Reboot) || !Prismfall::Reboot.act1?
      ch ||= chapter
      return ch.between?(0, 21)
    end

    def self.reboot_chapter(ch); return [[ch, 1].max, 20].min; end      # ferry (0) -> Ch1; post-20 -> Ch20

    def self.reboot_step(ch)
      v = REBOOT_STEP_VARS[reboot_chapter(ch)]
      return v ? var(v) : 0
    end

    def self.reboot_objective(ch, st)
      rc = reboot_chapter(ch)
      return REBOOT_SPIRE if rc == 4 && st == 0 && (pfm?(:rb_ch4_gym_shut) rescue false)        # the gym's note (story_reboot_ch4.py)
      return REBOOT_MORNING if rc == 4 && st == 3 && (pfm?(:rb_ch4_night_over) rescue false)
      if defined?(Prismfall::Tallies) && Prismfall::Tallies.ruin?
        return ["Drowned Cathedral", "Vex got to the Dread Plate first. He's inside the Drowned Cathedral of Aurel with it."] if rc == 16 && st == 1
        return ["The Last Alliance", "Break through Hollis, Astrid, and Juno at Coronation Road's Eighteen Gates."] if rc == 19 && st == 0
        return ["Basilica Steps", "Defeat Champion Harlan & Zygarde Complete outside the Temple-Arena Grand Portal."] if rc == 19 && st == 1
        return ["The Hollow Jewel", "Shatter the Desperate Alliance and silence Arceus on the Altar Stage."] if rc == 20 && st == 0
        if rc == 20
          return ["Home", "You put them back. It's quiet now."] if (pfm?(:rb_ending_put_back) rescue false)
          return ["The Hollow Jewel", "There's nobody left to ask anything of you."]
        end
      end
      table = REBOOT_OBJECTIVES[rc] || {}
      key = table.keys.select { |k| k <= st }.max || table.keys.min
      return key ? table[key] : ["", ""]
    end

    def self.reboot_act_label(rc)
      return "Act I"   if rc <= 4
      return "Act II"  if rc <= 8
      return "Act III" if rc <= 12
      return "Act IV"  if rc <= 16
      return "Act V"
    end

    def self.reboot_heading(ch, inter = 0)
      if REBOOT_INTERLUDES[inter]
        return "Interlude · #{REBOOT_INTERLUDES[inter][0]}"
      end
      rc = reboot_chapter(ch)
      act = reboot_act_label(rc)
      return "#{act} · Chapter #{rc}" if !REBOOT_TITLES[rc]
      return "#{act} · Chapter #{rc} · #{REBOOT_TITLES[rc]}"
    end

    # tools/trials_docs.rb loads the 1xx files as data, without 014: hook the Main Quest only when it is there
    if respond_to?(:current) && respond_to?(:completed) && respond_to?(:earlier)
    class << self
      alias_method :rb_old_current, :current
      alias_method :rb_old_completed, :completed
      alias_method :rb_old_earlier, :earlier

      def current
        ch = chapter
        return rb_old_current if !reboot?(ch)
        st = reboot_step(ch)
        inter = var(V_INTERLUDE)
        if REBOOT_INTERLUDES[inter]
          title, text = REBOOT_INTERLUDES[inter][1], REBOOT_INTERLUDES[inter][2]
        else
          inter = 0
          title, text = reboot_objective(ch, st)
        end
        return { :chapter => ch, :step => st, :interlude => inter, :heading => reboot_heading(ch, inter),
                 :title => title.to_s, :text => text.to_s }
      end

      def completed(ch = chapter, st = nil)
        return rb_old_completed(ch, st || step(ch)) if !reboot?(ch)
        st ||= reboot_step(ch)
        table = REBOOT_OBJECTIVES[reboot_chapter(ch)] || {}
        return table.keys.select { |k| k < st }.sort.reverse.map { |k| table[k][0] }
      end

      def earlier(ch = chapter)
        return rb_old_earlier(ch) if !reboot?(ch)
        return (1...reboot_chapter(ch)).to_a.reverse.map { |c| ["Chapter #{c} · #{REBOOT_TITLES[c]}", reboot_act_label(c)] }
      end
    end
    end
  end
end

#===============================================================================
# The chapter cards on a reboot save (020 ChapterOpeningCards plays them when V102 changes).
#===============================================================================
if defined?(Prismfall::ChapterCards) && defined?(Prismfall::ChapterCards::CHAPTERS)
  module Prismfall
    module ChapterCards
      REBOOT_ACT1 = "ACT I · BEFORE THE ICE BREAKS"
      REBOOT_ACT2 = "ACT II · FAULT LINES"
      REBOOT_ACT3 = "ACT III · THE MANDATE & THE THAW"
      REBOOT_ACT4 = "ACT IV · THE MIRROR UNDERGROUND & THE CRUCIBLE"
      REBOOT_ACT5 = "ACT V · THE EIGHTEEN GATES & THE BOUND JEWEL"
      # the key V102 asks for => [the old card whose art it uses, title, place, act_label]
      REBOOT_CARDS = {
        :CH00 => [:CH01, "Low Tide, Open Road",       "Ferrow's Landing · Saltmere",         REBOOT_ACT1],
        :CH01 => [:CH01, "Low Tide, Open Road",       "Ferrow's Landing · Saltmere",         REBOOT_ACT1],
        :CH02 => [:CH03, "Threads Under Tension",     "The Weavers' Road · Briarwick",       REBOOT_ACT1],
        :CH03 => [:CH04, "Whiteout & Saltwater",      "Frostwick · Ebbmouth",                REBOOT_ACT1],
        :CH04 => [:CH05, "Lights Out in Lumen",       "Lumen City · Lumen Spire",            REBOOT_ACT1],
        :CH05 => [:CH06, "Old Ink Under Sand",        "Duneholt · Ossuary of Dunes",         REBOOT_ACT2],
        :CH06 => [:CH07, "The Bitter Runoff",         "Wormwood Lea · Mirefen",              REBOOT_ACT2],
        :CH07 => [:CH08, "Embers on the Ashmarch",    "Cindervault · The Ashmarch",          REBOOT_ACT2],
        :CH08 => [:CH09, "Reid's Bridge",             "Ironreach · The Ironway Ore-Bridge",  REBOOT_ACT2],
        :CH09 => [:CH10, "The Siege of Verdance",     "The Rootdeep · Verdance",             REBOOT_ACT3],
        :CH10 => [:CH11, "The Thaw & The Split Road", "Whalebone Road · Rimeholt",           REBOOT_ACT3],
        :CH11 => [:CH12, "Stormwatch Spire",          "Airship Windcutter · Skyreach",       REBOOT_ACT3],
        :CH12 => [:CH13, "The Palace of Glass",       "Lucent · Veiled Throne",              REBOOT_ACT3],
        :CH13 => [:CH14, "Deep Seam, Living Stone",   "Cragholm · Darkglass Mine",           REBOOT_ACT4],
        :CH14 => [:CH15, "The Quiet Vigil",           "Gravenmoor · Reverse Depths",         REBOOT_ACT4],
        :CH15 => [:CH16, "The Iron Crucible",         "Cogsworth · Strade Works",            REBOOT_ACT4],
        :CH16 => [:CH17, "Drowned Sanctuary",         "Underveil · Drowned Cathedral",       REBOOT_ACT4],
        :CH17 => [:CH18, "Roots Under Moonlight",     "The Blindwater · Gloaming",           REBOOT_ACT5],
        :CH18 => [:CH19, "Fire Meets Flood",          "Wyrmrest · The Glass Dunes",          REBOOT_ACT5],
        :CH19 => [:CH20, "The Eighteen Gates",        "Pilgrim Pass · Crownhaven",           REBOOT_ACT5],
        :CH20 => [:CH21, "The Bound Jewel & Open Sky","Temple-Arena · Altar Stage",          REBOOT_ACT5]
      }.freeze
      REBOOT_NUMS = {
        :CH00 => "CHAPTER 1",  :CH01 => "CHAPTER 1",  :CH02 => "CHAPTER 2",  :CH03 => "CHAPTER 3",
        :CH04 => "CHAPTER 4",  :CH05 => "CHAPTER 5",  :CH06 => "CHAPTER 6",  :CH07 => "CHAPTER 7",
        :CH08 => "CHAPTER 8",  :CH09 => "CHAPTER 9",  :CH10 => "CHAPTER 10", :CH11 => "CHAPTER 11",
        :CH12 => "CHAPTER 12", :CH13 => "CHAPTER 13", :CH14 => "CHAPTER 14", :CH15 => "CHAPTER 15",
        :CH16 => "CHAPTER 16", :CH17 => "CHAPTER 17", :CH18 => "CHAPTER 18", :CH19 => "CHAPTER 19",
        :CH20 => "CHAPTER 20"
      }.freeze

      def self.reboot_cards?
        return defined?(Prismfall::Reboot) && Prismfall::Reboot.act1?
      end

      # The card config for a key on a reboot save, or nil (no card).
      def self.reboot_card(key)
        return CHAPTERS[key] if !REBOOT_CARDS[key]
        art, title, place, act = REBOOT_CARDS[key]
        base = CHAPTERS[art] || CHAPTERS[:CH01]
        return base.merge(num: REBOOT_NUMS[key], title: title, act: act, location: place)
      end

      class << self
        alias_method :rb_old_play, :play

        def play(chapter_id, duration: DEFAULT_DURATION, skippable: true, play_chime: true, duck_bgm: false)
          key = resolve_key(chapter_id)
          return rb_old_play(chapter_id, duration: duration, skippable: skippable, play_chime: play_chime, duck_bgm: duck_bgm) if !key || !reboot_cards?
          cfg = reboot_card(key)
          return false if !cfg
          return false if key == :CH01 && seen.include?(:CH00)          # Chapter 1 already opened on the ferry
          return false if @playing
          @playing = true
          begin
            Player.new(cfg, duration: duration.to_f, skippable: skippable, play_chime: play_chime, duck_bgm: duck_bgm).run
          ensure
            @playing = false
          end
          return true
        rescue StandardError => e
          @playing = false
          C::Util.log("chapter card #{chapter_id.inspect} (reboot) failed: #{e.class}: #{e.message}") if defined?(C::Util)
          return false
        end
      end
    end
  end
end
