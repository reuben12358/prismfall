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
#===============================================================================
module Prismfall
  module MainQuest
    REBOOT_TITLES = { 1 => "Low Tide, Open Road", 2 => "Threads Under Tension", 3 => "Whiteout & Saltwater",
                      4 => "Lights Out in Lumen" }.freeze      # Act II's chapters have no reboot titles yet
    REBOOT_STEP_VARS = { 1 => 150, 2 => 151, 3 => 152, 4 => 153 }.freeze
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
        0 => ["The Brass Road", "Take the Brass Road west out of Lumen toward Duneholt."]
      }
    }.freeze
    REBOOT_SPIRE = ["The Lumen Spire", "Rook's Circuit Gym is shut while he's at the Exhibition preview. Find him up the Lumen Spire."].freeze
    REBOOT_MORNING = ["The morning after", "Step out of the Lumen Pokémon Center. Someone's been waiting by the steps."].freeze
    # V119 INTERLUDE_ACTIVE 6: Tessa's section (028, interlude 6)
    REBOOT_INTERLUDES = { 6 => ["Tessa", "The hum in the wood",
                                "You are Tessa. Something behind the old shrine in Gossamer Wood is scaring the silk-moths."] }.freeze

    def self.reboot?(ch = nil)
      return false if !defined?(Prismfall::Reboot) || !Prismfall::Reboot.act1?
      ch ||= chapter
      return ch.between?(0, 5)
    end

    def self.reboot_chapter(ch); return [ch, 1].max; end      # the ferry (V102 0) is the reboot's Chapter 1

    def self.reboot_step(ch)
      v = REBOOT_STEP_VARS[reboot_chapter(ch)]
      return v ? var(v) : 0
    end

    def self.reboot_objective(ch, st)
      rc = reboot_chapter(ch)
      return REBOOT_SPIRE if rc == 4 && st == 0 && (pfm?(:rb_ch4_gym_shut) rescue false)        # the gym's note (story_reboot_ch4.py)
      return REBOOT_MORNING if rc == 4 && st == 3 && (pfm?(:rb_ch4_night_over) rescue false)
      table = REBOOT_OBJECTIVES[rc] || {}
      key = table.keys.select { |k| k <= st }.max || table.keys.min
      return key ? table[key] : ["", ""]
    end

    def self.reboot_heading(ch, inter = 0)
      if inter == 6
        return "Interlude · #{REBOOT_INTERLUDES[6][0]}"
      end
      rc = reboot_chapter(ch)
      act = (rc >= 5) ? "Act II" : "Act I"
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
        if inter == 6 && REBOOT_INTERLUDES[6]
          title, text = REBOOT_INTERLUDES[6][1], REBOOT_INTERLUDES[6][2]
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
        return (1...reboot_chapter(ch)).to_a.reverse.map { |c| ["Chapter #{c} · #{REBOOT_TITLES[c]}", "Act I"] }
      end
    end
    end
  end
end

#===============================================================================
# The chapter cards on a reboot save (020 ChapterOpeningCards plays them when V102 changes). The old cards are the old
# chapters (Tidewatch, Curtain Call, The Weaver's Debt, Both Ways); here the reboot's titles and places go on the card
# art that matches the place (Ch2 Briarwick on the old Briarwick art, Ch3 Ebbmouth on the Ebbmouth art, Ch4 Lumen on
# the Lumen art) until Gemini paints reboot cards. Lumen's tower is the Lumen Spire (Gemini's Rev 2.1 decision,
# CH2_4_FILLER_LINES.md); the map banners still say Meridian until the cut-over renames them. The reboot's Chapter 1 starts on the ferry, so the prologue card
# (V102 0) shows Chapter 1 and the Chapter 1 card (V102 1, the pier) is then skipped. The old Chapter 5 card
# (Ten Years of Light, the gala the reboot retired) does not play at the end of Act I; Act II isn't rebuilt yet.
#===============================================================================
if defined?(Prismfall::ChapterCards) && defined?(Prismfall::ChapterCards::CHAPTERS)
  module Prismfall
    module ChapterCards
      REBOOT_ACT1 = "ACT I · BEFORE THE ICE BREAKS"
      # the key V102 asks for => [the old card whose art it uses, title, place]
      REBOOT_CARDS = {
        :CH00 => [:CH01, "Low Tide, Open Road",   "Ferrow's Landing · Saltmere"],
        :CH01 => [:CH01, "Low Tide, Open Road",   "Ferrow's Landing · Saltmere"],
        :CH02 => [:CH03, "Threads Under Tension", "The Weavers' Road · Briarwick"],
        :CH03 => [:CH04, "Whiteout & Saltwater",  "Frostwick · Ebbmouth"],
        :CH04 => [:CH05, "Lights Out in Lumen",   "Lumen City · Lumen Spire"]
      }.freeze
      REBOOT_NUMS = { :CH00 => "CHAPTER 1", :CH01 => "CHAPTER 1", :CH02 => "CHAPTER 2", :CH03 => "CHAPTER 3",
                      :CH04 => "CHAPTER 4" }.freeze

      def self.reboot_cards?
        return defined?(Prismfall::Reboot) && Prismfall::Reboot.act1?
      end

      # The card config for a key on a reboot save, or nil (no card).
      def self.reboot_card(key)
        return CHAPTERS[key] if !REBOOT_CARDS[key] && key != :CH05
        return nil if key == :CH05
        art, title, place = REBOOT_CARDS[key]
        return CHAPTERS[art].merge(num: REBOOT_NUMS[key], title: title, act: REBOOT_ACT1, location: place)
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
