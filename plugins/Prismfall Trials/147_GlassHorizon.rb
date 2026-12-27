#===============================================================================
# Prismfall Trials - 147 The Glass Horizon: the post-game's nine episodes and four chains (Claude, 2026-12-22)
#-------------------------------------------------------------------------------
# Story, places and lines are Gemini's (gemini_recommends/2026-12-22_reborn_caliber_postgame_outline/PROPOSAL.md; the
# lines come from Core 071). This file is what an event calls. One call plays a whole section: its opening, the
# villain's fight, the legend, the closing lines, and the quest log moves on. A fight lost or a legend declined stops
# there, and the next talk picks up at that point; nothing already played repeats.
#
#   Script: pf_glass(3, 2)              section 3.2, from wherever it stopped. false = not this section's turn, so the
#                                       event can say something else.
#   Script: pf_glass_open(8, 2)         only the opening lines (at the entrance, when the rest is deep inside)
#   Script: pf_glass_legend(:PG_X)      a legend standing where it lives. The last one of a section closes it. One that
#                                       was knocked out can be fought again; a caught one is gone (returns false).
#   Script: pf_glass_chain(:PG_CHAIN_ATLAS)   the chain's giver: offers the next part, checks it, pays it
#   Script: pf_glass_find(:PG_CHAIN_LEDGER)   the thing to find for the part taken (a cache, a core, timber). Each
#                                       event counts once; true when it counted (set the self switch then)
#   Script: pf_champion_defence         after the epilogue: the five rounds again, the last seat drawn by lot
#   Script: pf_mint_stall, pf_bottle_cap_exchange, pf_egg_move_tutor, pf_core_enforcer_tutor   what the chains open
#   Page condition: glass(3, 2)         true while section 3.2 is the one to do; glass_done(3, 2) once it's over;
#                                       glass_fight(5) while the Quorum's fight #5 is still to be won;
#                                       glass_legend(:PG_X) while that legend is standing there;
#                                       glass_chain(:PG_CHAIN_X) == 2 while its giver has part 2 to talk about;
#                                       glass_find(:PG_CHAIN_X, 2) while part 2's things are still to be found;
#                                       glass_open(:mints) once a chain has opened that service
#
# Which section comes next is also the main objective in the quest log once the story is over.
# The placed trainers of each section are ordinary map trainers (version 62; table in 146, "episode.section").
#===============================================================================
module Prismfall
  module GlassHorizon
    EPISODES = {
      1 => "The Open Harbor",          2 => "Braille & Mirrors",   3 => "Null & Iron Scrolls",
      4 => "Wings Over Hallow Strait", 5 => "Canopy & Moon",       6 => "Tempest & Ember",
      7 => "Truth, Ideals & Starfall", 8 => "The Unfiled Vault",   9 => "The Nineteenth Dais"
    }.freeze

    # :fight    the Quorum's fight (FIGHTS)          :split   how many of the climax lines come before the fight,
    # :legends  who has to be met                             or before the legends where there is no fight
    # :first    legends met before the climax        :apart   the legends stand in their own places (pf_glass_legend)
    # :gift     given                                :rounds  :pit / :defence / :guard
    # :needs    a chain that must be done first      :log     what the quest log says (two lines of the pinned box)
    # :title    the log's title, where the voice pack's reads like an outline or gives the end away
    SECTIONS = {
      "1.1" => { :legends => [:PG_MELOETTA], :split => 2,
                 :log => "Crownhaven's opera opens tonight without a censor. Dorian kept you a seat." },
      "1.2" => { :legends => [:PG_OKIDOGI, :PG_MUNKIDORI, :PG_FEZANDIPITI], :apart => true, :split => 2,
                 :log => "Elowen's border stones are humming. Juno is on the Ferrymen's Mile." },
      "1.3" => { :fight => 1, :split => 1, :legends => [:PG_OGERPON],
                 :log => "Brass shavings lead from the border stones to the Bride Grove." },
      "1.4" => { :legends => [:PG_PECHARUNT], :split => 2,
                 :log => "Black mochi is seeping up under the Moon Market. Find Corvin there." },
      "1.5" => { :fight => 2, :split => 2,
                 :title => "Breakwater Reach", :log => "Sail with Captain Astrid from Ferrow's pier to Breakwater Reach." },
      "1.6" => { :log => "Professor Larch is unpacking on Breakwater Reach's terrace." },

      "2.1" => { :legends => [:PG_REGIROCK], :split => 2,
                 :log => "The Braille at Stonesleep is warm to the touch. Try the west chamber." },
      "2.2" => { :fight => 3, :split => 1, :legends => [:PG_REGICE, :PG_REGISTEEL], :apart => true,
                 :title => "Copper Wire", :log => "Copper wire runs on through Stonesleep. Calista is after the titans." },
      "2.3" => { :first => [:PG_REGIELEKI, :PG_REGIDRAGO], :legends => [:PG_REGIGIGAS], :split => 2,
                 :log => "Two younger titans keep Stonesleep's last vault shut." },
      "2.4" => { :legends => [:PG_UXIE, :PG_MESPRIT, :PG_AZELF], :apart => true, :split => 2,
                 :log => "Three mirror lakes stopped reflecting the sky. Ilsa is in the Speculum." },
      "2.5" => { :log => "Cross the Shatterglass Causeway, north out of Breakwater Reach." },
      "2.6" => { :fight => 4,
                 :log => "Someone in an obsidian cloak is waiting on the causeway's north bridge." },

      "3.1" => { :gift => :PG_TYPENULL, :split => 1,
                 :log => "The bulkhead at the old Black Site has blown. Roman is going in." },
      "3.2" => { :fight => 5, :split => 1, :legends => [:PG_GENESECT],
                 :log => "Quorum demolition is coming through the Black Site's archive wall." },
      "3.3" => { :rounds => :pit, :gift => :PG_KUBFU,
                 :log => "Kaito has opened the Iron Pit: five rounds, one after another." },
      "3.4" => { :legends => [:PG_ROAM_COBALION, :PG_ROAM_TERRAKION, :PG_ROAM_VIRIZION], :apart => true, :split => 2,
                 :log => "Three horned silhouettes went down the old mine shafts. Ask Kaito." },
      "3.5" => { :fight => 6,
                 :log => "Dax is back at the Iron Pit, with a crew. Roman wants you beside him." },
      "3.6" => { :title => "Driftwood Bastion", :log => "Maren wants everyone at Driftwood Bastion. The clues fit together." },

      "4.1" => { :legends => [:PG_ROAM_ARTICUNO, :PG_ROAM_ZAPDOS, :PG_ROAM_MOLTRES], :apart => true, :split => 1,
                 :log => "Three winged gales broke out over the peaks. Odessa is at Hallow Strait." },
      "4.2" => { :fight => 7, :split => 1,
                 :log => "A Quorum siphon barge lies in Hallow Strait. Astrid means to board it." },
      "4.3" => { :legends => [:PG_ROAM_LATIAS, :PG_ROAM_LATIOS, :PG_ROAM_MANAPHY], :apart => true, :split => 1,
                 :log => "Marisol is at Tide-Vault Shoals. Something is sheltering in the deep." },
      "4.4" => { :fight => 8,
                 :log => "The water churned white between Tide-Vault's reef bridges." },
      "4.5" => { :legends => [:PG_TAPUKOKO, :PG_TAPULELE, :PG_TAPUBULU, :PG_TAPUFINI], :apart => true,
                 :log => "Four altars, four Guardians. Captain Edda sails to the Shardfall Isles." },
      "4.6" => { :fight => 9,
                 :log => "Kellen's flagship has dropped anchor off the Shardfall Isles." },

      "5.1" => { :legends => [:PG_ROAM_DARKRAI, :PG_ROAM_CRESSELIA], :apart => true, :split => 1,
                 :title => "The Dreaming Quarter", :log => "Half the Dreaming Quarter hasn't woken since midnight. Find Ysolde." },
      "5.2" => { :fight => 10,
                 :title => "The Laugh in the Square", :log => "Someone is laughing in the Dreaming Quarter's square. It isn't a dream." },
      "5.3" => { :legends => [:PG_ROAM_DIANCIE, :PG_ROAM_SHAYMIN, :PG_ROAM_CELEBI], :apart => true, :split => 1,
                 :log => "Something is mending the Gloamwood. Celestine is under its canopy." },
      "5.4" => { :legends => [:PG_ROAM_HOOPA, :PG_ROAM_MARSHADOW], :apart => true, :split => 1,
                 :log => "Rings are opening out of thin air in the Moon Market. Nyx saw one." },
      "5.5" => { :fight => 11, :split => 1,
                 :log => "Mireya has walked into the Gloamwood alone." },
      "5.6" => { :legends => [:PG_GLASTRIER, :PG_SPECTRIER, :PG_CALYREX], :apart => true, :split => 1,
                 :log => "An old harvest crown is stirring in the Hoarwood." },

      "6.1" => { :legends => [:PG_ROAM_RAIKOU, :PG_ROAM_ENTEI, :PG_ROAM_SUICUNE], :apart => true, :split => 1,
                 :log => "Three beasts are running the old circuit. Rook is at Mirror Mere." },
      "6.2" => { :fight => 12, :legends => [:PG_KYOGRE],
                 :log => "Quorum ice-breakers have rammed the shelf at the Whalebone Vault." },
      "6.3" => { :legends => [:PG_ROAM_HEATRAN, :PG_ROAM_VOLCANION], :apart => true,
                 :log => "Drills have gone through Cinderhorn's vent wall. Brann needs a hand." },
      "6.4" => { :fight => 13, :split => 1, :legends => [:PG_GROUDON],
                 :log => "Dust is climbing out of the Undersands. Dax is trying to wake it." },
      "6.5" => { :legends => [:PG_RAYQUAZA], :split => 1,
                 :log => "Sea and earth woke on one day. Climb to Skyreach's summit." },
      "6.6" => { :fight => 14, :split => 1,
                 :title => "Ashen Atoll", :log => "Falk is on Ashen Atoll's obsidian bridge. He asked for you by name." },
      "6.7" => { :legends => [:PG_WOCHIEN, :PG_CHIENPAO, :PG_TINGLU, :PG_CHIYU], :apart => true, :split => 1,
                 :log => "Four disaster seals have cracked. Ask in Duneholt's bazaar." },

      "7.1" => { :legends => [:PG_ROAM_VICTINI, :PG_ROAM_JIRACHI, :PG_ROAM_ZERAORA, :PG_ROAM_MEW, :PG_ROAM_DEOXYS],
                 :apart => true,
                 :log => "Five Wardens each found something quiet. Tamsin is at Driftwood Bastion." },
      "7.2" => { :legends => [:PG_ZEKROM, :PG_RESHIRAM, :PG_KYUREM], :apart => true,
                 :log => "Black lightning and white fire over Stormwatch. Rook is on the roof." },
      "7.3" => { :fight => 15,
                 :title => "The Last Breaker", :log => "One last Quorum officer is holding Stormwatch's roof." },
      "7.4" => { :title => "Starfall Observatory", :log => "Climb Starfall Observatory, north of Driftwood Bastion." },
      "7.5" => { :legends => [:PG_NIHILEGO, :PG_POIPOLE, :PG_WALKINGWAKE, :PG_IRONLEAVES, :PG_DIALGA, :PG_PALKIA,
                              :PG_NECROZMA], :apart => true,
                 :log => "Seven rifts hang over Starfall Observatory. Larch is watching them." },
      "7.6" => { :fight => 16,
                 :log => "Mireya is on Starfall's astrolabe ring. She has a question for you." },
      "7.7" => { :title => "The Living Atlas", :log => "Professor Larch wants you on Breakwater Reach, before the Vault." },

      "8.1" => { :title => "The Parole Hearing", :log => "Orin Vey asked for a parole hearing, at the Prism Arena in Crownhaven." },
      "8.2" => { :fight => 17, :split => 1,
                 :title => "The Unfiled Vault", :log => "The Unfiled Vault, under Ashen Atoll. Two Envoys hold the first chamber." },
      "8.3" => { :fight => 18, :split => 1,
                 :title => "The Hall of Mirrors", :log => "The Vault's second chamber. Mireya walks it with you." },
      "8.4" => { :legends => [:PG_GIRATINA], :split => 1,
                 :log => "Falk's core tore a way through to Antumbra. Something is looking back." },
      "8.5" => { :fight => 19,
                 :title => "The Containment Core", :log => "The Vault's third chamber. Falk is at the console." },
      "8.6" => { :needs => :PG_CHAIN_VIGIL, :legends => [:PG_ZYGARDE], :split => 1,
                 :title => "The Quiet Vigil", :log => "Four Cores, one guardian. Harlan is keeping watch in Upper Crownhaven." },

      "9.1" => { :rounds => :defence, :split => 1,
                 :title => "The Champion Defence", :log => "Five challengers want the Champion's title. The Prism Arena, Crownhaven." },
      "9.2" => { :rounds => :guard,
                 :title => "The Sky-Bridge", :log => "Falk's last auditors have locked the sky-bridge north of Starfall." },
      "9.3" => { :log => "The Nineteenth Dais. Every Warden in Velmora is on the outer ring." },
      "9.4" => { :fight => 20,
                 :title => "The Null-Crown", :log => "Falk stands under the black spire with the Null-Crown." },
      "9.5" => { :legends => [:PG_ARCEUS], :split => 1,
                 :title => "The Convergence", :log => "Something came down onto the golden sunburst, of its own free will." },
      "9.6" => { :rounds => :epilogue,
                 :title => "Sunset at Ferrow's Landing", :log => "Sunset at Ferrow's Landing. Everyone is on the quay." }
    }.freeze

    # The Quorum's fights by the blueprint's number (teams: tools/content/quorum_teams.py)
    FIGHTS = {
      1  => { :foes => [[:QUORUM_CALISTA, "Calista", 1]] },
      2  => { :foes => [[:QUORUM_SOREN, "Kellen", 1]] },
      3  => { :foes => [[:QUORUM_CALISTA, "Calista", 2]] },
      4  => { :foes => [[:QUORUM_LYRA, "Mireya", 1]] },
      5  => { :foes => [[:QUORUM_DAX, "Dax", 1]] },
      6  => { :foes => [[:QUORUM_DAX, "Dax", 2]], :partner => [:RIVAL_ROMAN, "Roman", 61] },
      7  => { :foes => [[:DIRECTORATE_RECON, "Halstead", 1], [:SCIENTIST, "Verity", 1]],
              :partner => [:CAPTAIN_ASTRID, "Astrid", 61] },
      8  => { :foes => [[:QUORUM_SOREN, "Kellen", 2]] },
      9  => { :foes => [[:QUORUM_SOREN, "Kellen", 3]], :partner => [:LEADER_MARISOL, "Marisol", 61] },
      10 => { :foes => [[:QUORUM_CALISTA, "Calista", 3]] },
      11 => { :foes => [[:QUORUM_LYRA, "Mireya", 2]] },
      12 => { :foes => [[:QUORUM_SOREN, "Kellen", 4]] },
      13 => { :foes => [[:QUORUM_DAX, "Dax", 3]] },
      14 => { :foes => [[:QUORUM_ROWE, "Falk", 1]] },
      15 => { :foes => [[:QUORUM_DAX, "Dax", 4]] },
      16 => { :foes => [[:QUORUM_LYRA, "Mireya", 3]] },
      17 => { :foes => [[:QUORUM_SOREN, "Kellen", 5], [:QUORUM_CALISTA, "Calista", 4]], :partner => [:RIVAL_REID, "Reid", 98] },
      18 => { :foes => [[:QUORUM_DAX, "Dax", 5], [:WARDGUARD, "Borin", 1]], :partner => [:QUORUM_LYRA, "Mireya", 61] },
      19 => { :foes => [[:QUORUM_ROWE, "Falk", 2]] },
      20 => { :foes => [[:QUORUM_ROWE, "Falk", 3]] }
    }.freeze

    # What an episode pays when it closes.
    REWARDS = {
      1 => { :money => 20_000, :items => [[:BOTTLECAP, 2]] },
      2 => { :money => 20_000, :items => [[:ABILITYCAPSULE, 1], [:BOTTLECAP, 2]] },
      3 => { :money => 25_000, :items => [[:PPMAX, 2], [:BOTTLECAP, 3]] },
      4 => { :money => 25_000, :items => [[:ABILITYPATCH, 1]] },
      5 => { :money => 30_000, :items => [[:GOLDBOTTLECAP, 1]] },
      6 => { :money => 30_000, :items => [[:ABILITYPATCH, 1], [:PPMAX, 3]] },
      7 => { :money => 40_000, :items => [[:GOLDBOTTLECAP, 1], [:BEASTBALL, 10]] },
      8 => { :money => 40_000, :items => [[:ABILITYPATCH, 1], [:GOLDBOTTLECAP, 1]] },
      9 => { :money => 100_000, :items => [[:GOLDBOTTLECAP, 2]] }
    }.freeze
    GIVERS = { 1 => "Dorian", 2 => "Mila", 3 => "Roman", 4 => "Odessa", 5 => "Ysolde", 6 => "Rook", 7 => "Tamsin",
               8 => "Harlan", 9 => "Reid" }.freeze

    SETTLED = [:caught, :joined, :won, :gifted].freeze
    GONE    = [:caught, :joined, :gifted].freeze      # it isn't standing there any more

    # Where it stands on the maps, when the Registry's own note says it another way.
    PLACES = {
      :PG_OKIDOGI => "the Bride Grove's north stone", :PG_MUNKIDORI => "the Bride Grove's east stone",
      :PG_FEZANDIPITI => "the Bride Grove's south stone", :PG_REGICE => "Stonesleep", :PG_REGISTEEL => "Stonesleep",
      :PG_REGIELEKI => "Stonesleep", :PG_REGIDRAGO => "Stonesleep", :PG_UXIE => "Mirror Mere", :PG_MESPRIT => "the Speculum",
      :PG_AZELF => "the Speculum", :PG_ROAM_ZAPDOS => "the Conductors' Causeway", :PG_ROAM_ENTEI => "Sunbleach Flats",
      :PG_ROAM_SUICUNE => "Rimeholt's harbour", :PG_ROAM_DEOXYS => "Geode Hollow", :PG_ROAM_MARSHADOW => "the Inverted Ward",
      :PG_ROAM_JIRACHI => "Briarwick's shrine", :PG_ROAM_MEW => "Lucent", :PG_ROAM_ZERAORA => "Cogsworth",
      :PG_ROAM_VICTINI => "the Lantern Theatre", :PG_ROAM_HOOPA => "the Moon Market", :PG_ROAM_VOLCANION => "Scaldwater",
      :PG_NIHILEGO => "Starfall Observatory", :PG_POIPOLE => "Starfall Observatory", :PG_WALKINGWAKE => "Starfall Observatory",
      :PG_IRONLEAVES => "Starfall Observatory", :PG_DIALGA => "Starfall Observatory", :PG_PALKIA => "Starfall Observatory",
      :PG_NECROZMA => "Starfall Observatory"
    }.freeze

    # Spots the maps already have, from the Registry's cards (pf_trial_talk keys): the episodes use them too, before the
    # card's own scene. LEGEND_SPOTS: the legend that stands there. HOSTS: the sections whose main event it is; :here
    # means all of the section's legends are met at that one spot, as the card does it.
    LEGEND_SPOTS = {
      :PG_STONE_NORTH => :PG_OKIDOGI, :PG_STONE_EAST => :PG_MUNKIDORI, :PG_STONE_SOUTH => :PG_FEZANDIPITI,
      :PG_REGI_ICE => :PG_REGICE, :PG_REGI_STEEL => :PG_REGISTEEL, :PG_REGI_ELEKI => :PG_REGIELEKI, :PG_REGI_DRAGO => :PG_REGIDRAGO,
      :PG_LAKE_UXIE => :PG_UXIE, :PG_LAKE_MESPRIT => :PG_MESPRIT, :PG_LAKE_AZELF => :PG_AZELF,
      :PG_GLASTRIER_GROUND => :PG_GLASTRIER, :PG_SPECTRIER_GROUND => :PG_SPECTRIER, :PG_HARVEST_KING => :PG_CALYREX
    }.freeze
    HOSTS = {
      :PG_BRIDE_TREE_OGRE => [[1, 3]], :PG_REGI_ROCK => [[2, 1]], :PG_REGI_GIGAS => [[2, 3]], :PG_DASK_ILSA => [[2, 4]],
      :PG_BLACK_SITE_DOOR => [[3, 1]], :PG_NULL_CRADLE => [[3, 1]], :PG_NULL_ARCHIVE => [[3, 2]], :PG_KAITO_PIT => [[3, 3], [3, 4], [3, 5]],
      :TRIAL_PG_TAPUS => [[4, 5, :here]], :PG_HARVEST_KING => [[5, 6]], :PG_VAULT_KYOGRE => [[6, 2]], :PG_UNDERSANDS => [[6, 4]],
      :PG_SKYREACH_SUMMIT => [[6, 5]], :TRIAL_PG_RUIN_QUARTET => [[6, 7, :here]], :TRIAL_PG_TAO_TRIO => [[7, 2, :here], [7, 3]],
      :TRIAL_PG_GIRATINA => [[8, 4]], :TRIAL_PG_ZYGARDE => [[8, 6]]
    }.freeze

    # Voiced (Gemini, REVIEW 26): 7.7 when the Atlas still has blank pages (the voice pack's lines have it finished).
    ATLAS_OPEN = {
      :opening   => ["\\pf[LARCH,happy]Professor Larch: Look at that board, \\PN. Still a few blank leaves pinned along the bottom row, and every one of them deserves a proper field entry.",
                     "\\pf[LARCH,neutral]Professor Larch: They'll keep. Arch-Auditor Falk won't wait for my index cards—finish the wall once the sky stops shaking."],
      :climax    => ["\\pf[REID,serious]Reid: Good. Let's get up to the Prism Arena and hear what Orin Vey makes of his own Chief Actuary."],
      :aftermath => nil
    }.freeze

    # The Champion Defence after the epilogue: who may take the last seat for Harlan, and what a clean one pays
    WILDCARDS = [:LEADER_DORIAN, :LEADER_TAMSIN, :LEADER_MARISOL, :LEADER_ROOK, :LEADER_SAHAR, :LEADER_CORVIN, :LEADER_BRANN,
                 :LEADER_KAITO, :LEADER_ANJA, :LEADER_ODESSA, :LEADER_ILSA, :LEADER_BASTIAN, :LEADER_YSOLDE, :LEADER_MAGNUS,
                 :LEADER_NYX, :LEADER_CELESTINE, :LEADER_SIGRUN].freeze
    DEFENCE_BP = 15

    class << self
      def tr;    return Prismfall::Trials; end
      def voice; return Prismfall::GlassHorizonVoice; end
      def quest_id(ep); return :"PG_EP#{ep}"; end
      def key(ep, sec); return "#{ep}.#{sec}"; end
      def last_section(ep); return SECTIONS.keys.count { |k| k.start_with?("#{ep}.") }; end

      # The ending has to have left a world to walk in, and Larch's Registry has to be open.
      def open?
        return Prismfall::Trials::Registry.open? && Prismfall::Trials::Registry.scope == :full
      end

      # [ep, sec] of the section to do now, or nil (not open, or all done).
      def current
        return nil if !open?
        EPISODES.each_key do |ep|
          id = quest_id(ep)
          next if tr.done?(id)
          return [ep, tr.step(id).to_s.delete("s").to_i] if tr.active?(id)
          return (tr.available?(id)) ? [ep, 1] : nil
        end
        return nil
      end

      def current?(ep, sec); return current == [ep, sec]; end

      def done?(ep, sec)
        id = quest_id(ep)
        return true if tr.done?(id)
        return tr.active?(id) && tr.step(id).to_s.delete("s").to_i > sec
      end

      def finished?; return tr.done?(quest_id(9)); end

      #-------------------------------------------------------------------------
      # Lines
      #-------------------------------------------------------------------------
      def lines(list)
        Array(list).each { |l| pbMessage(_INTL(l)) }
      end

      # A voice line for the battle screen: no portrait command, no name in front.
      def battle_line(l)
        return nil if !l
        return _INTL(l.sub(/\A\\pf\[[^\]]*\]/, "").sub(/\A[^:]{1,28}: /, "")).gsub("\\PN", $player.name)
      end

      def section_lines(k, part)
        if k == "7.7" && !tr.done?(:PG_CHAIN_ATLAS) && !atlas_full? && ATLAS_OPEN[part]
          return ATLAS_OPEN[part]
        end
        ep, sec = k.split(".").map(&:to_i)
        return voice.episode_section(ep, sec)[part]
      end

      #-------------------------------------------------------------------------
      # A section
      #-------------------------------------------------------------------------
      # What happens in it, in order. Each piece returns false to stop there (a loss, a "not yet").
      def pieces(k)
        s = SECTIONS[k]
        climax = Array(section_lines(k, :climax))
        before = climax[0, s[:split] || 0] || []
        after  = climax[(s[:split] || 0)..-1] || []
        list = [[:lines, section_lines(k, :opening)]]
        list.push([:needs, s[:needs]]) if s[:needs]
        list.push([:legends, s[:first], true]) if s[:first]
        list.push([:lines, before]) if !before.empty?
        if s[:fight] || s[:rounds]
          list.push(s[:fight] ? [:fight, s[:fight]] : [:rounds, s[:rounds], k])
          list.push([:lines, after]) if !after.empty?
          list.push([:gift, s[:gift]]) if s[:gift]
          list.push([:legends, s[:legends], s[:apart]]) if s[:legends]
        else
          list.push([:legends, s[:legends], s[:apart]]) if s[:legends]
          list.push([:gift, s[:gift]]) if s[:gift]
          list.push([:lines, after]) if !after.empty?
        end
        list.push([:lines, section_lines(k, :aftermath)])
        return list
      end

      def stage(ep, sec);        return tr.flag(quest_id(ep), :"stage#{sec}").to_i; end
      def set_stage(ep, sec, n); tr.set_flag(quest_id(ep), :"stage#{sec}", n);      end

      # Is it this section's turn? Starts the episode with its first section.
      def turn?(ep, sec)
        return false if !current?(ep, sec)
        tr.start(quest_id(ep)) if !tr.active?(quest_id(ep))
        return true
      end

      def open_lines(ep, sec)
        return false if !turn?(ep, sec) || stage(ep, sec) > 0
        lines(section_lines(key(ep, sec), :opening))
        set_stage(ep, sec, 1)
        return true
      end

      # Script: pf_glass(ep, sec). false: not its turn. :stopped: come back. :done: the section is over.
      # here: its legends are all met at this one spot, wherever they usually stand.
      def run(ep, sec, here: false)
        return false if !turn?(ep, sec)
        k = key(ep, sec)
        @running = true
        @here = here
        list = pieces(k)
        n = stage(ep, sec)
        said = false
        while n < list.length
          kind, *args = list[n]
          case kind
          when :lines   then lines(args[0]); said = true; ok = true
          when :needs   then ok = needs(args[0])
          when :fight   then ok = fight(args[0])
          when :rounds  then ok = rounds(args[0], args[1])
          when :gift    then Prismfall::EventMons.gift(args[0]); ok = true
          when :legends then ok = legends(args[0], args[1], said)
          end
          return :stopped if !ok
          n += 1
          set_stage(ep, sec, n)
        end
        finish(ep, sec)
        return :done
      ensure
        @running = false
        @here = false
      end

      # What a spot of the Registry's cards does for the episode now: [:legend, id], [:section, ep, sec, here] or nil.
      def spot(talk)
        leg = LEGEND_SPOTS[talk]
        if leg && !GONE.include?(status(leg)) && !(q = Prismfall::EventMons.get(leg)[:quest] and tr.active?(q)) && legend_ready?(leg)
          return [:legend, leg]
        end
        h = (HOSTS[talk] || []).find { |ep, sec, _h| current?(ep, sec) }
        return h ? [:section, h[0], h[1], h[2] == :here] : nil
      end

      def play_spot(talk)
        kind, a, b, here = spot(talk)
        return false if !kind
        return legend(a) if kind == :legend
        return run(a, b, :here => here) ? true : false
      end

      def finish(ep, sec)
        id = quest_id(ep)
        if sec < last_section(ep)
          tr.set_step(id, "s#{sec + 1}")
        else
          tr.complete(id)
          tr.start(quest_id(ep + 1)) if EPISODES[ep + 1] && tr.available?(quest_id(ep + 1))
        end
      end

      # A chain has to be done first: its keepers say how it stands.
      def needs(chain)
        return true if tr.done?(chain)
        part = Chains.part(chain)
        lines(voice.chain_step(chain, part)[Chains.accepted?(chain, part) ? :progress : :offer])
        return false
      end

      #-------------------------------------------------------------------------
      # The Quorum
      #-------------------------------------------------------------------------
      def fight_section(n); return SECTIONS.keys.find { |k| SECTIONS[k][:fight] == n }.split(".").map(&:to_i); end

      # Its section is the one to do, and it isn't won yet: the villain is standing there.
      def fight_due?(n)
        ep, sec = fight_section(n)
        return false if !current?(ep, sec)
        return stage(ep, sec) <= pieces(key(ep, sec)).index { |p| p[0] == :fight }
      end

      def fight(n)
        f = FIGHTS[n]
        v = voice.quorum_battle(n)
        ledger = (n == 20 && Prismfall::Bosses::Quorum.ledger_done?)
        lines((ledger && v[:pre_battle_ledger]) || v[:pre_battle])      # the shield-break lines: Bosses 132
        return false if !battle(f[:foes], v[:field], :partner => f[:partner], :lose_text => battle_line(v[:defeat]))
        lines(v[:post_battle])
        return true
      end

      # One battle: foes [[type, name, version], ...], a partner for a double. A loss heals and returns false.
      def battle(foes, field, partner: nil, lose_text: nil, speech: nil, double: false)
        specs = foes.map { |t, nm, ver| [t, nm, ver] }
        specs[0] = [*specs[0], lose_text] if lose_text
        had = $PokemonGlobal.partner
        pbRegisterPartner(*partner) if partner
        setBattleRule("canLose")
        setBattleRule("double") if partner || foes.length > 1 || double
        tr.set_field(field)
        EliteBattle.set(:nextBattleScript, speech) if speech && !speech.empty? && defined?(EliteBattle)
        won = TrainerBattle.start(*specs)
        $player.heal_party if !won && $player
        return won ? true : false
      ensure
        if partner
          pbDeregisterPartner
          $PokemonGlobal.partner = had if had
        end
      end

      #-------------------------------------------------------------------------
      # Rounds
      #-------------------------------------------------------------------------
      # Fights one after another, the party healed in between. A loss keeps the rounds already won, except in the Iron
      # Pit on Hard: "five straight rounds" is what Kaito asks for there.
      def rounds(kind, k)
        return epilogue if kind == :epilogue
        ep, sec = k.split(".").map(&:to_i)
        list = Prismfall::GlassHorizon::TRAINERS[k]
        id = quest_id(ep)
        won = tr.count(id, :"rounds#{sec}")
        (won...list.length).each do |i|
          t, nm, ver, field, double = list[i]
          if kind == :defence
            return false if !defence_bout(i + 1, [t, nm, ver], field)
          else
            pbMessage(_INTL("Round {1} of {2}: {3}.", i + 1, list.length, nm)) if kind == :pit
            if !battle([[t, nm, ver]], field, :double => double)
              tr.record(id)[:counts][:"rounds#{sec}"] = 0 if kind == :pit && hard?
              return false
            end
          end
          tr.add_count(id, :"rounds#{sec}", 1)
          $player.heal_party if i < list.length - 1
        end
        return true
      end

      def hard?; return Prismfall::Difficulty.current == :HARD; end

      def defence_bout(n, spec, field)
        v = voice.defence_round(n) || {}
        lines(v[:intro])
        ok = battle([spec], field, :speech => { "faintedOppBeforeLast" => battle_line(v[:mid_battle]) })
        lines(ok ? v[:player_win] : v[:player_lose])
        return ok
      end

      # Once the epilogue is over: the same five at any time. The last seat is Harlan's or a Warden's, by lot.
      def champion_defence
        return false if !finished?
        return true if tr.pick(_INTL("Defend the Champion's title? Five challengers, one after another."), ["Yes", "Not today"], 1) != 0
        list = Prismfall::GlassHorizon::TRAINERS["9.1"]
        5.times do |i|
          t, nm, ver, field = list[i]
          if i == 4 && rand(2) == 0
            t = WILDCARDS.sample
            nm = t.to_s.sub("LEADER_", "").capitalize
            v = voice.defence_round(:WILDCARD)
            lines(v[:intro])
            pbMessage(_INTL("It's Warden {1}!", nm))
            ok = battle([[t, nm, 98]], field)
            lines(ok ? v[:player_win] : v[:player_lose])
          else
            ok = defence_bout(i + 1, [t, nm, ver], field)
          end
          return true if !ok
          $player.heal_party
        end
        $game_variables[Prismfall::Spire::V_BP] = $game_variables[Prismfall::Spire::V_BP].to_i + DEFENCE_BP
        pbMessage(_INTL("The title is defended. You receive {1} BP.", DEFENCE_BP))
        return true
      end

      def epilogue
        [:REID, :TESSA, :MILA, :ROMAN, :MINA, :HARLAN, :TOVE, :LARCH, :ASTRID, :MAREN, :LYRA].each { |who| lines(voice.epilogue(who)) }
        lines(voice.epilogue(:HEARTHS_BONUS)) if tr.done?(:PG_CHAIN_HEARTHS)
        return true
      end

      #-------------------------------------------------------------------------
      # Legends
      #-------------------------------------------------------------------------
      def status(id);   return Prismfall::EventMons.status(id); end
      def settled?(id); return SETTLED.include?(status(id)); end

      def legend_name(id); return GameData::Species.get(Prismfall::EventMons.get(id)[:species]).name; end

      # "the Whalebone Vault", from the event's own :where ("Odessa: the Hoarwood", "the Whalebone Vault (308)")
      def legend_place(id)
        return Prismfall::GlassHorizon::PLACES[id] if Prismfall::GlassHorizon::PLACES[id]
        w = Prismfall::EventMons.get(id)[:where].to_s
        w = w.split(": ", 2).last if w =~ /\A[A-Z][a-z]+: /
        w = w.sub(/: [A-Z][a-z]+\z/, "").sub(/: Sigrun tests you first\z/, "")
        return w.gsub(/\s*\(\d+\)/, "").strip
      end

      # The section's legends. Here: one after another, each asked first. Apart: they're met where they live, so this
      # says who is left and where, and stops until they are.
      def legends(ids, apart, said)
        left = Array(ids).reject { |id| settled?(id) }
        return true if left.empty?
        if apart && !@here
          pbMessage(_INTL("Still to meet: {1}.", left.map { |id| "#{legend_name(id)} (#{legend_place(id)})" }.join(", "))) if !said
          return false
        end
        left.each do |id|
          return false if tr.pick(_INTL("Step up to {1}?", legend_name(id)), ["Yes", "Not yet"], 1) != 0
          Prismfall::EventMons.battle(id)
          return false if !settled?(id)
        end
        return true
      end

      # Every legend's section
      def legend_section(id)
        @legend_sections ||= SECTIONS.each_with_object({}) { |(k, s), h| (Array(s[:first]) + Array(s[:legends])).each { |l| h[l] = k } }
        return @legend_sections[id]
      end

      # Can it be met yet? From its section on, or once its Registry card is taken.
      def legend_ready?(id)
        ep, sec = legend_section(id).to_s.split(".").map(&:to_i)
        return true if ep && (done?(ep, sec) || (current?(ep, sec) && stage(ep, sec) > 0))
        q = Prismfall::EventMons.get(id)[:quest]
        return q && (tr.active?(q) || tr.done?(q)) ? true : false
      end

      # Is it standing in its place now?
      def legend_here?(id); return !GONE.include?(status(id)) && legend_ready?(id); end

      # Script: pf_glass_legend(:PG_X), at the place where it stands.
      def legend(id)
        id = id.to_sym
        raise ArgumentError, "Unknown legend #{id.inspect}" if !Prismfall::EventMons.exists?(id)
        return false if !legend_here?(id)
        return true if tr.pick(_INTL("Step up to {1}?", legend_name(id)), ["Yes", "Not yet"], 1) != 0
        Prismfall::EventMons.battle(id)
        settle
        return true
      end

      # The last of a section's legends is settled: the section goes on by itself, wherever that was. Also reached a
      # frame later when the legend was met some other way (its Registry card, an older event).
      def settle
        return false if @running
        ep, sec = current
        return false if !ep || stage(ep, sec) == 0
        piece = pieces(key(ep, sec))[stage(ep, sec)]
        return false if !piece || piece[0] != :legends || !piece[2]
        return false if !piece[1].all? { |id| settled?(id) }
        return run(ep, sec) ? true : false
      end

      attr_accessor :settle_due

      #-------------------------------------------------------------------------
      # The quest log's main objective, once the story is over
      #-------------------------------------------------------------------------
      def objective
        return nil if !Prismfall::Trials::Registry.postgame? || Prismfall::Trials::Registry.scope != :full
        if !Prismfall::Trials::Registry.open?
          return { :heading => _INTL("After the story"), :title => _INTL("The Registry"),
                   :text => _INTL("Professor Larch has a board up in the Concordance Spire's lobby, in Crownhaven. She wants you to see it.") }
        end
        ep, sec = current
        return nil if !ep
        s = SECTIONS[key(ep, sec)]
        text = _INTL(s[:log])
        if stage(ep, sec) > 0
          left = (Array(s[:first]) + Array(s[:legends])).reject { |id| settled?(id) }
          if !left.empty? && (s[:apart] || s[:first])
            first = "#{legend_name(left[0])} (#{legend_place(left[0])})"
            text = (left.length > 1) ? _INTL("Still to meet: {1}, and {2} more.", first, left.length - 1) : _INTL("Still to meet: {1}.", first)
          end
        end
        return { :heading => _INTL("Episode {1} · {2}", ep, _INTL(EPISODES[ep])),
                 :title => _INTL(s[:title] || voice.episode_section(ep, sec)[:title]), :text => text }
      end
    end

    #===========================================================================
    # The four chains
    #===========================================================================
    module Chains
      # :after   the section that has to be over before the part is offered
      # :species pages the Living Atlas needs      :find  how many things to find (pf_glass_find), :what it is
      # :guard   a fight first (146's table)       :pay   what the part pays; :opens  a service (see below)
      PARTS = {
        :PG_CHAIN_ATLAS => {
          1 => { :after => "1.6", :species => 150, :pay => [[:EXPCHARM, 1], [:ULTRABALL, 30]] },
          2 => { :after => "3.6", :species => 300, :pay => [[:ABILITYPATCH, 2], [:RARECANDY, 5]] },
          3 => { :after => "5.6", :species => 500, :pay => [[:MASTERBALL, 1], [:GOLDBOTTLECAP, 2]] },
          4 => { :after => "7.6", :species => 900, :pay => [[:SHINYCHARM, 1], [:LIVINGATLAS, 1]], :exhibition => true }
        },
        :PG_CHAIN_LEDGER => {
          1 => { :after => "2.5", :find => 1, :what => "Siphon Cache #1", :guard => "LEDGER.1", :money => 50_000, :pay => [[:CHOICESCARF, 1]] },
          2 => { :after => "4.6", :find => 1, :what => "Siphon Cache #2", :guard => "LEDGER.2", :pay => [[:CHOICESPECS, 1], [:ABILITYCAPSULE, 1]] },
          3 => { :after => "6.7", :find => 1, :what => "Siphon Cache #3", :guard => "LEDGER.3", :pay => [[:LIFEORB, 1], [:ASSAULTVEST, 1]] },
          4 => { :after => "8.1", :find => 1, :what => "Master Relay #4", :guard => "LEDGER.4", :pay => [] }
        },
        :PG_CHAIN_HEARTHS => {
          1 => { :after => "2.5", :find => 3, :what => "salvaged timber", :pay => [[:PEARLSTRING, 2]], :opens => :mints },
          2 => { :after => "4.6", :find => 3, :what => "bog-herb bundle", :pay => [[:BOTTLECAP, 2]], :opens => :caps },
          3 => { :after => "6.7", :find => 3, :what => "jammed valve", :pay => [[:PPMAX, 2]], :opens => :eggmoves },
          4 => { :after => "8.1", :find => 4, :what => "gala invitation", :pay => [], :ribbon => :PRISM }
        },
        :PG_CHAIN_VIGIL => {
          1 => { :after => "1.6", :find => 1, :what => "Zygarde Core", :pay => [[:RARECANDY, 5]] },
          2 => { :after => "3.6", :find => 1, :what => "Zygarde Core", :pay => [[:ZYGARDECUBE, 1]] },
          3 => { :after => "5.6", :find => 1, :what => "Zygarde Core", :pay => [[:PPMAX, 1]], :opens => :coreenforcer },
          4 => { :after => "8.4", :find => 1, :what => "Zygarde Core", :pay => [] }
        }
      }.freeze
      # What pf_glass_find says; {1} found, {2} needed.
      FOUND = {
        "Siphon Cache #1"  => "The cache's copper coils go dark. That's the first.",
        "Siphon Cache #2"  => "You cut the anchor chain. The cache rolls off the reef and is gone.",
        "Siphon Cache #3"  => "The furnace tap comes away in your hands. The cache stops humming.",
        "Master Relay #4"  => "The master relay cracks down its whole length. Every light in the bunker goes out.",
        "salvaged timber"  => "You shoulder a length of salvaged timber. ({1} of {2})",
        "bog-herb bundle"  => "You gather a clean bundle of bog-herbs. ({1} of {2})",
        "jammed valve"     => "The old valve gives with a crack, and silt drains out of it. ({1} of {2})",
        "gala invitation"  => "You hand over an invitation to the gala. ({1} of {2})",
        "Zygarde Core"     => "A green shimmer slips out of the rock and settles in your palm. The Core is warm."
      }.freeze
      ONLY_ONE = [:EXPCHARM, :SHINYCHARM, :ZYGARDECUBE, :LIVINGATLAS].freeze   # with a stand-in if you have it already
      STAND_IN = [:EXPCANDYXL, 5].freeze

      class << self
        def tr;    return Prismfall::Trials; end
        def gh;    return Prismfall::GlassHorizon; end
        def voice; return Prismfall::GlassHorizonVoice; end

        def part(id)
          return 4 if tr.done?(id)
          return (tr.active?(id)) ? tr.step(id).to_s.delete("p").to_i : 1
        end

        def open?(id, n)
          return gh.open? && gh.done?(*PARTS[id][n][:after].split(".").map(&:to_i))
        end

        def accepted?(id, n); return tr.active?(id) && tr.flag(id, :"taken#{n}") ? true : false; end

        def ready?(id, n)
          p = PARTS[id][n]
          return $player.pokedex.owned_count >= p[:species] if p[:species]
          return tr.count(id, :"found#{n}") >= p[:find]
        end

        # The giver. false: nothing to say about it now.
        def talk(id)
          return false if tr.done?(id)
          n = part(id)
          v = voice.chain_step(id, n)
          if !accepted?(id, n)
            return false if !open?(id, n)
            gh.lines(v[:offer])
            tr.start(id) if !tr.active?(id)
            tr.set_flag(id, :"taken#{n}", true)
            return true if !ready?(id, n)          # an Atlas that already has the pages is paid at once
          end
          if !ready?(id, n)
            gh.lines(v[:progress])
            pbMessage(_INTL("The Living Atlas has {1} of its {2} pages.", $player.pokedex.owned_count, PARTS[id][n][:species])) if PARTS[id][n][:species]
            return true
          end
          gh.lines(v[:complete])
          pay(id, n)
          return true
        end

        def pay(id, n)
          p = PARTS[id][n]
          if p[:exhibition] && !tr.flag(id, :exhibition)
            return if !gh.battle([Prismfall::GlassHorizon::TRAINERS["ATLAS.4"][0][0, 3]], Prismfall::GlassHorizon::TRAINERS["ATLAS.4"][0][3])
            tr.set_flag(id, :exhibition, true)
          end
          tr.give_money(p[:money]) if p[:money]
          p[:pay].each do |item, qty|
            item, qty = STAND_IN if ONLY_ONE.include?(item) && $bag.has?(item)
            pbReceiveItem(item, qty)
          end
          ribbon(p[:ribbon]) if p[:ribbon]
          if n < 4
            tr.set_step(id, "p#{n + 1}")
          else
            tr.complete(id)
            pfm_set(:pg_chain_ledger_done, true) if id == :PG_CHAIN_LEDGER && defined?(pfm_set)
          end
        end

        # Everyone in the party wears it.
        def ribbon(rib)
          return if !GameData::Ribbon.exists?(rib)
          $player.party.each { |pk| pk.giveRibbon(rib) if !pk.egg? }
          pbMessage("\\me[Item get]" + _INTL("Your party received the {1}!", GameData::Ribbon.get(rib).name))
        end

        # Something to find for the part that's been taken. Each event counts once.
        def find(id, event_key = nil)
          n = part(id)
          return false if !accepted?(id, n) || ready?(id, n)
          p = PARTS[id][n]
          return false if !p[:find]
          event_key ||= [$game_map.map_id, (pbMapInterpreter.get_self.id rescue 0)]
          seen = (tr.flag(id, :"seen#{n}") || []).dup
          return false if seen.include?(event_key)
          if p[:guard]
            t, nm, ver, field = Prismfall::GlassHorizon::TRAINERS[p[:guard]][0]
            return false if !gh.battle([[t, nm, ver]], field)
          end
          tr.set_flag(id, :"seen#{n}", seen.push(event_key))
          tr.add_count(id, :"found#{n}", 1)
          pbMessage("\\se[Item get]" + _INTL(FOUND[p[:what]], tr.count(id, :"found#{n}"), p[:find]))
          return true
        end

        # The part its giver has something to say about (to offer, check or pay), or 0.
        def business(id)
          return 0 if tr.done?(id)
          n = part(id)
          return (accepted?(id, n) || open?(id, n)) ? n : 0
        end

        # Is there still something to find for part n?
        def looking?(id, n); return part(id) == n && accepted?(id, n) && !ready?(id, n); end

        # A service a part opened (:mints, :caps, :eggmoves, :coreenforcer)
        def opened?(what)
          PARTS.each do |id, parts|
            parts.each { |n, p| return tr.done?(id) || part(id) > n if p[:opens] == what }
          end
          return false
        end
      end
    end

    def self.atlas_full?
      return $player.pokedex.owned_count >= Chains::PARTS[:PG_CHAIN_ATLAS][4][:species]
    end
  end
end

#===============================================================================
# The quests
#===============================================================================
if defined?(Prismfall::GlassHorizonVoice)
  gh = Prismfall::GlassHorizon
  gh::EPISODES.each do |ep, title|
    keys = gh::SECTIONS.keys.select { |k| k.start_with?("#{ep}.") }
    Prismfall::Trials.quest(gh.quest_id(ep), {
      :trial => :POSTGAME, :title => "Episode #{ep}: #{title}", :giver => gh::GIVERS[ep], :map => gh.voice.episode_section(ep, 1)[:map],
      :rank => 1, :points => 3, :rec_level => 92 + ep, :chapter => 22, :board => false,
      :unlock => "switch(160) && switch(270) && !switch(265)", :requires => (ep > 1) ? [gh.quest_id(ep - 1)] : [],
      :tags => [:episode], :touches => [:POSTGAME],
      :summary => gh::SECTIONS[keys[0]][:log],
      :steps => keys.each_with_object({}) { |k, h| h[:"s#{k.split('.')[1]}"] = gh::SECTIONS[k][:log] },
      :reward => gh::REWARDS[ep]
    })
  end

  {
    :PG_CHAIN_ATLAS   => ["The Living Atlas", "Professor Larch", 970, "1.6"],
    :PG_CHAIN_LEDGER  => ["The Unfiled Ledger", "Broker Maren", 973, "2.5"],
    :PG_CHAIN_HEARTHS => ["The Seven Hearths", "Marisol", 140, "2.5"],
    :PG_CHAIN_VIGIL   => ["The Quiet Vigil", "Harlan", 970, "1.6"]
  }.each do |id, (title, giver, map, _after)|
    step = {
      :PG_CHAIN_ATLAS   => ["Fill 150 pages of the Living Atlas, then see Professor Larch on Breakwater Reach.",
                            "Fill 300 pages of the Living Atlas.", "Fill 500 pages of the Living Atlas.",
                            "Fill all 900 pages of the Living Atlas."],
      :PG_CHAIN_LEDGER  => ["Falk's first siphon cache is humming under Lumen's Lowlight. Break it.",
                            "The second cache is anchored under the coral at Tide-Vault Shoals. Sink it.",
                            "The third taps the furnaces in the old Slag-Vault. Shut it down.",
                            "The Master Relay is on Ashen Atoll's west shelf. Without it, Falk's Null-Crown loses a barrier."],
      :PG_CHAIN_HEARTHS => ["Saltmere's breakwater crew needs three lengths of salvaged timber.",
                            "Mirefen's clinic needs three bundles of bog-herbs.",
                            "Three jammed valves are choking Duneholt's east well.",
                            "Four invitations to the gala at Crownhaven's opera."],
      :PG_CHAIN_VIGIL   => ["The first Zygarde Core: the cliff road by Breakwater Reach.",
                            "The second Core: the basalt arches of the Ironway.",
                            "The third Core: the roots of the Gloamwood.",
                            "The fourth Core: Crownhaven's open terrace."]
    }[id]
    Prismfall::Trials.quest(id, {
      :trial => :POSTGAME, :title => title, :giver => giver, :map => map, :rank => 1, :points => 3, :rec_level => 93,
      :chapter => 22, :board => false, :unlock => "switch(160) && switch(270) && !switch(265)", :tags => [:chain],
      :touches => [:POSTGAME], :summary => step[0],
      :steps => { :p1 => step[0], :p2 => step[1], :p3 => step[2], :p4 => step[3] }
    })
  end
end

# A legend settled some other way (its Registry card, an older event on the map) still counts: looked at on the map,
# once no event is running.
module Prismfall
  module EventMons
    class << self
      if method_defined?(:set_status) && !method_defined?(:pf_gh_set_status)   # (tools/trials_docs.rb loads this as data)
        alias_method :pf_gh_set_status, :set_status
        def set_status(id, value)
          ret = pf_gh_set_status(id, value)
          Prismfall::GlassHorizon.settle_due = true if id.to_s.start_with?("PG_")
          return ret
        end
      end
    end
  end
end

if defined?(EventHandlers)
  EventHandlers.add(:on_frame_update, :pf_glass_settle, proc {
    next if !Prismfall::GlassHorizon.settle_due || $game_temp.in_menu || $game_temp.in_battle || pbMapInterpreterRunning?
    next if $game_player.moving?
    Prismfall::GlassHorizon.settle_due = false
    Prismfall::GlassHorizon.settle
  })
end

# The main objective after the story.
module Prismfall
  module MainQuest
    if respond_to?(:current)
      class << self
        if !method_defined?(:pf_gh_current)
          alias_method :pf_gh_current, :current
          def current
            ret = pf_gh_current
            o = Prismfall::GlassHorizon.objective
            return (o) ? ret.merge(o) : ret
          end
        end
      end
    end
  end
end

if defined?(Prismfall::Conditions::FUNCTIONS)
  Prismfall::Conditions::FUNCTIONS["glass"]      = [2, proc { |ep, sec| Prismfall::GlassHorizon.current?(ep, sec) }]
  Prismfall::Conditions::FUNCTIONS["glass_done"] = [2, proc { |ep, sec| Prismfall::GlassHorizon.done?(ep, sec) }]
  Prismfall::Conditions::FUNCTIONS["glass_fight"] = [1, proc { |n| Prismfall::GlassHorizon.fight_due?(n) }]
  Prismfall::Conditions::FUNCTIONS["glass_legend"] = [1, proc { |id| Prismfall::GlassHorizon.legend_here?(id) }]
  Prismfall::Conditions::FUNCTIONS["glass_chain"] = [1, proc { |id| Prismfall::GlassHorizon::Chains.business(id) }]
  Prismfall::Conditions::FUNCTIONS["glass_find"]  = [2, proc { |id, n| Prismfall::GlassHorizon::Chains.looking?(id, n) }]
  Prismfall::Conditions::FUNCTIONS["glass_open"]  = [1, proc { |what| Prismfall::GlassHorizon::Chains.opened?(what) }]
end

#===============================================================================
# Map event calls
#===============================================================================
def pf_glass(ep, sec);              return Prismfall::GlassHorizon.run(ep, sec);         end
def pf_glass_open(ep, sec);         return Prismfall::GlassHorizon.open_lines(ep, sec);  end
def pf_glass_legend(id);            return Prismfall::GlassHorizon.legend(id);           end
def pf_glass_chain(id);             return Prismfall::GlassHorizon::Chains.talk(id);     end
def pf_glass_find(id, key = nil);   return Prismfall::GlassHorizon::Chains.find(id, key); end
def pf_champion_defence;            return Prismfall::GlassHorizon.champion_defence;     end

#--- What the chains open: each returns false until its part is done, so the event can say something else ---------
PF_MINTS = [:ADAMANTMINT, :JOLLYMINT, :BRAVEMINT, :NAUGHTYMINT, :LONELYMINT, :MODESTMINT, :TIMIDMINT, :QUIETMINT, :MILDMINT,
            :RASHMINT, :BOLDMINT, :IMPISHMINT, :RELAXEDMINT, :LAXMINT, :CALMMINT, :CAREFULMINT, :SASSYMINT, :GENTLEMINT,
            :HASTYMINT, :NAIVEMINT, :SERIOUSMINT].freeze

def pf_mint_stall
  return false if !Prismfall::GlassHorizon::Chains.opened?(:mints)
  pbPokemonMart(PF_MINTS)
  return true
end

# Bottle Caps for money, and five of them for a gold one.
def pf_bottle_cap_exchange
  return false if !Prismfall::GlassHorizon::Chains.opened?(:caps)
  tr = Prismfall::Trials
  loop do
    c = tr.pick(_INTL("Bottle Caps: $20,000 each. Or five of them for a Gold Bottle Cap."),
                ["Buy a Bottle Cap", "Trade five for a gold one", "Leave"], 2)
    case c
    when 0
      if $player.money < 20_000
        pbMessage(_INTL("You don't have enough money."))
      else
        $player.money -= 20_000
        pbReceiveItem(:BOTTLECAP)
      end
    when 1
      if $bag.quantity(:BOTTLECAP) < 5
        pbMessage(_INTL("That takes five Bottle Caps."))
      else
        $bag.remove(:BOTTLECAP, 5)
        pbReceiveItem(:GOLDBOTTLECAP)
      end
    else
      return true
    end
  end
end

# Remembering moves is free from the party menu already. Duneholt's elders teach what a Pokémon could only have been
# born knowing: its egg moves, free.
def pf_egg_move_tutor
  return false if !Prismfall::GlassHorizon::Chains.opened?(:eggmoves)
  pbChoosePokemon(1, 3, proc { |pk| !pk.egg? && !pk.shadowPokemon? && !Prismfall::GlassHorizon.egg_moves(pk).empty? })
  pk = $game_variables[1].to_i >= 0 ? $player.party[$game_variables[1]] : nil
  return true if !pk
  moves = Prismfall::GlassHorizon.egg_moves(pk)
  i = Prismfall::Trials.pick(_INTL("Which one should {1} learn?", pk.name), moves.map { |m| GameData::Move.get(m).name } + ["None"], moves.length)
  pbLearnMove(pk, moves[i]) if i < moves.length
  return true
end

# Fernveil's Electivire, in the Healing Lodge (531): an egg move for a Heart Scale (Gemini, REVIEW 74; PF-67, 2026-12-27). It used to charge
# a scale for remembering a move, which the party menu and the Summary do for nothing. The scale goes only if something was learned.
def pf_electivire_tutor
  say = lambda { |text| pbMessage(_INTL("Electivire: {1}", text)) }
  if !$bag.has?(:HEARTSCALE)
    say.call(_INTL("Bzzt! Chatot's board pays in Heart Scales. Bring me one, and I'll teach an Egg Move."))
    return false
  end
  can = proc { |pk| pk && !pk.egg? && !pk.shadowPokemon? && !Prismfall::GlassHorizon.egg_moves(pk).empty? }
  if $player.party.none?(&can)
    say.call(_INTL("Nobody here was born with anything I can bring back out. Try me with somebody else."))
    return false
  end
  return false if !pbConfirmMessage(_INTL("Electivire: Egg Moves! What they'd have been born knowing. One Heart Scale. Deal?"))
  pbChoosePokemon(1, 3, can)
  pk = $game_variables[1].to_i >= 0 ? $player.party[$game_variables[1]] : nil
  return false if !pk
  moves = Prismfall::GlassHorizon.egg_moves(pk)
  i = Prismfall::Trials.pick(_INTL("Which one should {1} learn?", pk.name), moves.map { |m| GameData::Move.get(m).name } + ["None"], moves.length)
  return false if i >= moves.length || !pbLearnMove(pk, moves[i])
  $bag.remove(:HEARTSCALE)
  pbSEPlay("Anim/Thunder4")
  say.call(_INTL("Bzzzt! There it is. It was in there the whole time."))
  return true
end

def pf_core_enforcer_tutor
  return false if !Prismfall::GlassHorizon::Chains.opened?(:coreenforcer)
  pk = $player.party.find { |p| p.isSpecies?(:ZYGARDE) && !p.hasMove?(:COREENFORCER) }
  return false if !pk
  pbLearnMove(pk, :COREENFORCER) if pbConfirmMessage(_INTL("Teach {1} Core Enforcer?", pk.name))
  return true
end

module Prismfall
  module GlassHorizon
    # The egg moves of its whole line that it doesn't know now.
    def self.egg_moves(pk)
      sp = GameData::Species.get_species_form(pk.species, pk.form)
      baby = GameData::Species.get_species_form(sp.get_baby_species, pk.form)
      return (sp.egg_moves + baby.egg_moves).uniq.reject { |m| pk.hasMove?(m) }
    end
  end
end
