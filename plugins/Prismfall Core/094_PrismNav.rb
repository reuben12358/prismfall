#===============================================================================
# Prismfall Core - 094 PrismNav & Shared Midnight-Glass Internal UI Suite
#-------------------------------------------------------------------------------
# Replaces stock Essentials' bare Pokégear with Velmora's Midnight-Slate & Warm
# Gold PrismNav hub (6 live apps) and provides shared UI drawing primitives for
# the internal QoL suite (094-098):
#   1. Velmora Map & Fly    (PokemonRegionMap_Scene with Fly support)
#   2. Species Radar        (Visual upgrade for 060_Tracker.rb with silhouettes,
#                            caught pips, chain bonus tiers & 1-click toggle)
#   3. Guild Licences       (Visual 3x3 directory of all 9 FieldHelp guilds +
#                            live [Q] Ask / At Once toggle)
#   4. Field & World        (Current map field -> Field Notes shortcut, Saltmere
#                            Tide, Repel steps, Cap/Mode & Fernveil Hub status)
#   5. Velmora Jukebox      (Curated installed Prismfall OST + map BGM reset)
#   6. Cast Comms           (Rev 2.1 chapter-reactive calls from Larch, Juno,
#                            Reid, Tessa, Mila, Roman, Guild Dispatch + [Q] Controls)
#===============================================================================
module Prismfall
  module InternalUI
    # Exact Midnight-Slate & Warm Gold palette shared with 047_PrismfallPauseMenu.rb
    BG_DARK      = Color.new(9, 14, 24, 255)
    VEIL_COL     = Color.new(6, 10, 18, 170)
    HEADER_BG    = Color.new(12, 18, 30, 245)
    PANEL_BG     = Color.new(15, 22, 35, 238)
    CARD_BG      = Color.new(22, 32, 49, 242)
    CARD_DIM     = Color.new(17, 24, 37, 210)
    ROW_SEL_BG   = Color.new(44, 68, 92, 248)
    OUTER_FRAME  = Color.new(4, 7, 13, 235)
    BORDER_SUB   = Color.new(88, 112, 142, 165)
    GOLD         = Color.new(238, 208, 122)
    GOLD_DIM     = Color.new(186, 158, 92, 180)
    GOLD_PILL_BG = Color.new(78, 62, 26, 238)
    CYAN         = Color.new(108, 204, 244)
    CYAN_PILL_BG = Color.new(24, 64, 92, 238)
    TEXT_WHITE   = Color.new(240, 244, 250)
    TEXT_MUTED   = Color.new(152, 168, 190)
    TEXT_DIM     = Color.new(112, 126, 148)
    SHADOW       = Color.new(0, 0, 0, 220)
    GREEN        = Color.new(78, 216, 132)
    GREEN_BG     = Color.new(26, 86, 56, 235)
    AMBER        = Color.new(244, 196, 66)
    AMBER_BG     = Color.new(92, 70, 22, 235)
    RED          = Color.new(238, 92, 92)
    RED_BG       = Color.new(96, 32, 38, 235)
    PURPLE       = Color.new(188, 138, 244)

    TYPE_COLORS = {
      :NORMAL   => Color.new(158, 158, 138),
      :FIRE     => Color.new(232, 108, 52),
      :WATER    => Color.new(72, 144, 236),
      :ELECTRIC => Color.new(232, 192, 44),
      :GRASS    => Color.new(96, 192, 78),
      :ICE      => Color.new(108, 204, 216),
      :FIGHTING => Color.new(204, 68, 58),
      :POISON   => Color.new(168, 78, 184),
      :GROUND   => Color.new(204, 164, 88),
      :FLYING   => Color.new(132, 154, 238),
      :PSYCHIC  => Color.new(236, 94, 146),
      :BUG      => Color.new(158, 184, 48),
      :ROCK     => Color.new(180, 154, 82),
      :GHOST    => Color.new(122, 98, 178),
      :DRAGON   => Color.new(112, 94, 236),
      :DARK     => Color.new(118, 94, 82),
      :STEEL    => Color.new(156, 168, 194),
      :FAIRY    => Color.new(234, 136, 188)
    }.freeze

    module_function

    def type_color(type_id)
      return TYPE_COLORS[type_id] || Color.new(126, 138, 158)
    end

    # The small font at `size`, on a bitmap that already has it. The size is set outright: "make it smaller if it's bigger" left every row of a
    # list after the first at the size of the smallest thing on the row before. And the engine lifts the small font eight pixels to make up for
    # the air over it at its own size (21); smaller, it has less, and the words stood on the top edge of their boxes. (Claude, 2026-12-27)
    def font(bmp, size)
      bmp.font.size = size
      bmp.text_offset_y = 4 if bmp.respond_to?(:text_offset_y=)
    end

    # ... at `size`, or as much smaller as it takes for `text` to fit in `max_w`
    def font_to_fit(bmp, text, max_w, size)
      size.downto(11) do |s|
        font(bmp, s)
        break if bmp.text_size(text).width <= max_w
      end
    end

    def draw_backdrop(bmp, w = bmp.width, h = bmp.height)
      bmp.fill_rect(0, 0, w, h, BG_DARK)
      # Subtle midnight gradient bands
      8.times do |i|
        band_y = (h * i) / 8
        band_h = (h / 8) + 1
        shade  = Color.new(10 + i, 15 + (i * 2), 26 + (i * 2), 255)
        bmp.fill_rect(0, band_y, w, band_h, shade)
      end
      # Subtle horizontal geometric hairline accents
      bmp.fill_rect(0, 34, w, 2, GOLD_DIM)
      bmp.fill_rect(0, h - 28, w, 1, BORDER_SUB)
    end

    def draw_box(bmp, x, y, w, h, bg = PANEL_BG, border = BORDER_SUB)
      bmp.fill_rect(x, y, w, h, OUTER_FRAME)
      bmp.fill_rect(x + 1, y + 1, w - 2, h - 2, border)
      bmp.fill_rect(x + 2, y + 2, w - 4, h - 4, bg)
    end

    def draw_header(bmp, title, right_text = nil, w = bmp.width)
      bmp.fill_rect(0, 0, w, 34, HEADER_BG)
      bmp.fill_rect(0, 32, w, 2, GOLD_DIM)
      bmp.fill_rect(0, 0, 4, 32, GOLD)
      pbSetSmallFont(bmp)
      Prismfall::InternalUI.font(bmp, 20)
      pos = [[title.to_s, 12, 6, :left, GOLD, SHADOW]]
      if right_text && !right_text.to_s.empty?
        Prismfall::InternalUI.font(bmp, 17)
        pbDrawTextPositions(bmp, [[right_text.to_s, w - 10, 8, :right, TEXT_WHITE, SHADOW]])
        Prismfall::InternalUI.font(bmp, 20)
      end
      pbDrawTextPositions(bmp, pos)
    end

    def draw_footer(bmp, text, w = bmp.width, h = bmp.height)
      bmp.fill_rect(0, h - 26, w, 26, HEADER_BG)
      bmp.fill_rect(0, h - 26, w, 1, BORDER_SUB)
      pbSetSmallFont(bmp)
      Prismfall::InternalUI.font(bmp, 16)
      pbDrawTextPositions(bmp, [[text.to_s, w / 2, h - 22, :center, CYAN, SHADOW]])
    end

    def draw_pill(bmp, x, y, w, h, text, bg = CARD_BG, border = BORDER_SUB, text_col = TEXT_WHITE, font_size = 15)
      bmp.fill_rect(x, y, w, h, OUTER_FRAME)
      bmp.fill_rect(x + 1, y + 1, w - 2, h - 2, border)
      bmp.fill_rect(x + 2, y + 2, w - 4, h - 4, bg)
      pbSetSmallFont(bmp)
      Prismfall::InternalUI.font(bmp, font_size)
      pbDrawTextPositions(bmp, [[text.to_s, x + (w / 2), y + ((h - font_size) / 2) - 1, :center, text_col, SHADOW]])
    end

    def draw_bar(bmp, x, y, w, h, ratio, fill_col, bg_col = OUTER_FRAME)
      bmp.fill_rect(x, y, w, h, bg_col)
      r = ratio.to_f.clamp(0.0, 1.0)
      fw = (w * r).round
      fw = 2 if r > 0 && fw < 2
      bmp.fill_rect(x, y, fw, h, fill_col) if fw > 0
    end

    def wrap_lines(bmp, text, max_w, max_lines = 4)
      words = text.to_s.strip.split(/\s+/)
      return [] if words.empty?
      lines = []
      cur = ""
      words.each do |w|
        cand = cur.empty? ? w : "#{cur} #{w}"
        if bmp.text_size(cand).width <= max_w
          cur = cand
        else
          lines.push(cur) if !cur.empty?
          cur = w
          break if lines.length >= max_lines
        end
      end
      lines.push(cur) if !cur.empty? && lines.length < max_lines
      if lines.length == max_lines && lines.join(" ").length < words.join(" ").length
        last = lines[-1]
        while last.length > 3 && bmp.text_size("#{last}...").width > max_w
          last = last[0...-1]
        end
        lines[-1] = "#{last.rstrip}..."
      end
      return lines
    end

    def time_phase_label
      if defined?(PBDayNight)
        return _INTL("Night")   if PBDayNight.isNight?
        return _INTL("Evening") if PBDayNight.isEvening?
        return _INTL("Morning") if PBDayNight.isMorning?
      end
      return _INTL("Day")
    rescue StandardError
      return _INTL("Day")
    end

    def clock_string
      t = (defined?(pbGetTimeNow)) ? pbGetTimeNow : Time.now
      return sprintf("%02d:%02d", t.hour, t.min)
    rescue StandardError
      return "--:--"
    end

    # Resolve the default battle field for the player's current map without starting a battle.
    def current_map_field
      return [nil, 1] if !defined?(FieldEffects) || !$game_map
      map_id = $game_map.map_id
      entry = FieldEffects::MAP_FIELDS[map_id] || FieldEffects::MAP_DEFAULT_FIELDS[map_id]
      if FieldEffects.const_defined?(:MAP_NIGHT_FIELDS) && FieldEffects::MAP_NIGHT_FIELDS[map_id] &&
         (FieldEffects.respond_to?(:night?) ? FieldEffects.night? : false)
        night_entry = FieldEffects::MAP_NIGHT_FIELDS[map_id]
        nid, = FieldEffects.split_field_entry(night_entry)
        entry = night_entry if nid && FieldEffects.exists?(nid)
      end
      id, stage = FieldEffects.split_field_entry(entry)
      if !id && FieldEffects.const_defined?(:MAP_WILD_FIELDS)
        wentry = FieldEffects::MAP_WILD_FIELDS[map_id] || FieldEffects::MAP_DEFAULT_WILD_FIELDS[map_id]
        id, stage = FieldEffects.split_field_entry(wentry)
      end
      id = nil if id && FieldEffects.const_defined?(:NONE) && id == FieldEffects::NONE
      return [id, stage || 1]
    rescue StandardError
      return [nil, 1]
    end
  end

  #=============================================================================
  # PrismNav Hub Data & App Logic (Headless-testable helpers)
  #=============================================================================
  module PrismNav
    # Curated Velmora OST catalog: [Audio/BGM filename, Display Title, Category]
    JUKEBOX_CATALOG = [
      ["Title - Prismfall",        "Prismfall Main Theme",            "Themes"],
      ["Town - Ferrows Landing",   "Ferrow's Landing",                "Towns"],
      ["Town - Elowen",            "Elowen Hearth Towns",             "Towns"],
      ["Town - Isenmar",           "Isenmar Frost Harbors",           "Towns"],
      ["Town - Zenith",            "Zenith Spire Cities",             "Towns"],
      ["Town - Nadir",             "Nadir Basin Towns",               "Towns"],
      ["Town - Ashkaar",           "Ashkaar Forge Towns",             "Towns"],
      ["Town - Ossaria",           "Ossaria Desert Towns",            "Towns"],
      ["Town - Antumbra",          "Antumbra Lantern Towns",          "Towns"],
      ["Town - Crownhaven",        "Crownhaven Capital",              "Towns"],
      ["Route - Elowen",           "Elowen Sunlit Roads",             "Routes"],
      ["Route - Elowen Forest",    "Gossamer & Glasswood",            "Routes"],
      ["Route - Zenith",           "Zenith Skyways",                  "Routes"],
      ["Route - Isenmar",          "Isenmar Coast Roads",             "Routes"],
      ["Route - Ashkaar",          "Ashkaar Volcanic Passes",         "Routes"],
      ["Route - Ossaria",          "Ossaria Dunes",                   "Routes"],
      ["Route - Antumbra",         "Antumbra Glass Roads",            "Routes"],
      ["Route - Nadir",            "Nadir Sumps & Tunnels",           "Routes"],
      ["Dungeon - Ruins",          "Velmora Ruins & Chambers",        "Dungeons"],
      ["Dungeon - Cave",           "Deep Cavern Echoes",              "Dungeons"],
      ["Dungeon - Deep",           "Victory Ascent",                  "Dungeons"],
      ["Battle - Trainer",         "Velmora Trainer Battle",          "Battles"],
      ["Battle - Wild",            "Wild Encounter",                  "Battles"],
      ["Battle - Warden",          "Warden Gym Battle",               "Battles"],
      ["Battle - Juno",            "Rival Juno",                      "Battles"],
      ["Battle - Tessa",           "Rival Tessa",                     "Battles"],
      ["Battle - Mila",            "Rival Mila",                      "Battles"],
      ["Battle - Roman",           "Rival Roman",                     "Battles"],
      ["Battle - Astrid",          "Captain Astrid",                  "Battles"],
      ["Battle - Nyx",             "Warden Nyx (New Moon)",           "Battles"],
      ["Battle - Ilana",           "Fixer Ilana",                     "Battles"],
      ["Battle - Vex",             "Fixer Vex",                       "Battles"],
      ["Battle - Meridian",        "Directorate Field Agents",        "Battles"],
      ["Battle - Solis",           "Dr. Solis",                       "Battles"],
      ["Battle - Hollis",          "Commander Hollis",                "Battles"],
      ["Battle - Orin",            "Director Orin Vey",               "Battles"],
      ["Battle - Harlan",          "Champion Harlan",                 "Battles"],
      ["Battle - Harlan Ruin",     "Champion Harlan (Ruin)",          "Battles"],
      ["Battle - Boss",            "Multi-Bar Boss Battle",           "Battles"],
      ["Battle - Legendary",       "Legendary Encounter",             "Battles"],
      ["Battle - Arceus",          "Seventeen Plates Finale",         "Battles"],
      ["Mood - Emotion",           "Quiet Reflection",                "Moods"],
      ["Mood - Mystery",           "The Bleed's Whisper",             "Moods"],
      ["Ending - Homecoming",      "Homecoming",                      "Themes"]
    ].freeze

    # Rev 2.1 Cast Comms contacts: strictly reboot-clean canon, reactive to badge count
    CONTACTS = [
      {
        :id    => :larch,
        :name  => "Professor Larch",
        :role  => "Velmora Naturalist · Ferrow's Landing",
        :min_b => 0,
        :lines => proc { |badges, map_name|
          if badges == 0
            "\"Taking notes in #{map_name}? Watch how the terrain shifts a battle's rules—press [Q] in battle any time to study the field before committing a switch.\""
          elsif badges < 4
            "\"#{badges} Warden seal#{'s' if badges != 1} already! Keep your Species Radar handy on new roads—longer chains turn up rare abilities and stronger IVs.\""
          elsif badges < 8
            "\"Halfway across the lower reaches! Remember each Guild Licence you earn lets their working Pokémon clear obstacles without costing your team a move slot.\""
          elsif badges < 14
            "\"The upper provinces push every field effect to its limit. Check your Bag's TM party compatibility strip before challenging the next Warden.\""
          elsif badges < 18
            "\"Every page of the Living Atlas is filling in fast. Stay sharp—the Directorate doesn't leave witnesses to its relocations.\""
          else
            "\"Eighteen seals, and still mapping the horizon. Whatever waits at Crownhaven or beyond the Outer Shatter, your notes will outlast all of us.\""
          end
        }
      },
      {
        :id    => :juno,
        :name  => "Juno Hale",
        :role  => "Verdance Heir & Traveling Rival",
        :min_b => 0,
        :lines => proc { |badges, _map_name|
          if badges < 2
            "\"Don't fall behind on the Saltmere road. Dorian's stage hits harder than the ferry gossip lets on—pack a Fighting or priority answer.\""
          elsif badges < 9
            "\"I'm keeping tabs on your badge count. When you reach Verdance, I'm not holding back just because we started out on the same dock.\""
          elsif badges < 18
            "\"Good match back in the garden. Don't let the late-Act Wardens rattle you—bring a field-changer or a Seed if their arena locks you down.\""
          else
            "\"We both made it through all eighteen. Meet me at full strength whenever we cross paths again—no excuses.\""
          end
        }
      },
      {
        :id    => :reid,
        :name  => "Reid",
        :role  => "Surveyor · Orange Jacket",
        :min_b => 1,
        :lines => proc { |badges, _map_name|
          if badges < 5
            "\"Heard you're moving through Elowen and Lumen. Keep an eye on Saltmere's tide bench too—low tide exposes routes people walk right past at noon.\""
          elsif badges < 12
            "\"The Directorate's survey crews have been buying up freight lines all week. If you spot black-trimmed crates, expect company.\""
          else
            "\"Watch your back near Cogsworth and Underveil. We're close enough to the truth that polite warnings stop working.\""
          end
        }
      },
      {
        :id    => :tessa,
        :name  => "Tessa",
        :role  => "Courier Scout · Red Scarf",
        :min_b => 2,
        :lines => proc { |badges, _map_name|
          if badges < 8
            "\"Ironreach's courier roost won't clear unlicensed flights until you've got eight badges—until then, keep stocked on Repels and mark your favorite Bag items with [D].\""
          elsif badges < 15
            "\"Wind's clean over the midland routes today. Press [Q] in a Pokémon Center PC if you lose track of a counter you raised ten boxes ago.\""
          else
            "\"Sky's tight over Crownhaven. Keep your whole bench ready—single-core teams crack fast up here.\""
          end
        }
      },
      {
        :id    => :mila,
        :name  => "Mila",
        :role  => "Trail Challenger",
        :min_b => 3,
        :lines => proc { |badges, _map_name|
          if badges < 10
            "\"Race you to the next Warden! Don't forget you can relearn old level-up moves right from a Pokémon's Summary Moves page with [Q]—zero Heart Scales needed.\""
          else
            "\"Still climbing? Good. Push your IV checks on the Summary Stats page ([Q]) so your speed tiers don't lose by a single point.\""
          end
        }
      },
      {
        :id    => :roman,
        :name  => "Roman",
        :role  => "Street Tactician",
        :min_b => 4,
        :lines => proc { |badges, _map_name|
          if badges < 12
            "\"Stash spare cash in Fernveil's bank once you find it. Amateurs walk into blackouts broke.\""
          else
            "\"Anyone calling a field 'cosmetic' deserves to get swept. Pack a real counter.\""
          end
        }
      },
      {
        :id    => :dispatch,
        :name  => "Velmora Guild Dispatch",
        :role  => "Field Licences & Regional Advisory",
        :min_b => 0,
        :lines => proc { |badges, _map_name|
          lic = 0
          if defined?(Prismfall::FieldHelp)
            lic = Prismfall::FieldHelp::PARTNERS.keys.count { |m| Prismfall::FieldHelp.can_call?(m) }
          end
          cap = (defined?(Prismfall::LevelCap) && Prismfall::LevelCap.respond_to?(:current)) ? Prismfall::LevelCap.current : 25
          nxt = (defined?(Prismfall::GYMS) && badges < Prismfall::GYMS.length) ? Prismfall::GYMS[badges] : nil
          nxt_str = nxt ? "Next Accord Warden: #{nxt[:warden]} (#{nxt[:city]} · #{nxt[:type].to_s.capitalize})." : "All 18 Accord seals recorded."
          "\"Active Guild Licences: #{lic}/9. Current Level Cap: Lv.#{cap}. #{nxt_str} Tip: Toggle Field Help 'At once' in Guild Licences or Options for instant HM calls.\""
        }
      }
    ].freeze

    module_function

    # Who would not pick up (Claude, 2026-12-26; every line is still Gemini's). The contacts answered by badge count
    # alone, so Reid rang with tips about the Directorate after he had crossed to it, and all five friends were still
    # chatting on the Ruin Route after the throne. A contact is off the line while the built story has them gone:
    #   the five friends   on the Ruin Route (:ch12_ruin_ponr = :ruin): they are the ones hunting you
    #   Reid               from the ore bridge (Ch8: he leaves on all three answers) until he rides into the ice vault
    #                      (you covered for him, and Mila's split road is behind you) or walks out on Ilana under Cragholm (Ch13)
    #   Tessa              from the Ch10 standoff, if she left with Astrid (Tallies.tessa_splits?), until Chapter 14
    FRIENDS = [:juno, :reid, :tessa, :mila, :roman].freeze

    def story_chapter
      return ($game_variables ? $game_variables[102].to_i : 0)
    end

    def story_choice(key)
      return nil if !defined?(Prismfall::Choices)
      return (Prismfall::Choices.get(key) rescue nil)
    end

    def on_the_line?(contact)
      id = contact[:id]
      return true if !FRIENDS.include?(id) || !defined?(Prismfall::Tallies)
      return false if Prismfall::Tallies.ruin?
      case id
      when :reid
        rode_in = story_choice(:ch8_reids_bridge) == :cover && !story_choice(:ch10_mila_split).nil?
        return false if !story_choice(:ch8_reids_bridge).nil? && !rode_in && story_chapter < 14
      when :tessa
        return false if !story_choice(:ch10_standoff).nil? && Prismfall::Tallies.tessa_splits? && story_chapter < 14
      end
      return true
    rescue StandardError
      return true
    end

    def available_contacts(badges = nil)
      b = badges.nil? ? (($player && $player.respond_to?(:badge_count)) ? $player.badge_count.to_i : 0) : badges.to_i
      return CONTACTS.select { |c| b >= c[:min_b] && on_the_line?(c) }
    end

    def contact_message(contact, badges = nil, map_name = nil)
      b = badges.nil? ? (($player && $player.respond_to?(:badge_count)) ? $player.badge_count.to_i : 0) : badges.to_i
      m = map_name || (($game_map && $game_map.respond_to?(:name)) ? $game_map.name.to_s : "Velmora")
      m = "Velmora" if m.empty?
      return contact[:lines].call(b, m)
    end

    def available_jukebox_tracks
      tracks = []
      seen = {}
      JUKEBOX_CATALOG.each do |file, title, cat|
        next if seen[file]
        exists = defined?(Prismfall::AudioCue) ? Prismfall::AudioCue.exists?("BGM", file) : false
        if exists
          tracks.push({ :file => file, :title => title, :category => cat })
          seen[file] = true
        end
      end
      # Append any other loose BGM files installed in Audio/BGM (desktop/unpacked builds)
      if File.directory?("Audio/BGM")
        Dir.glob("Audio/BGM/*.{ogg,wav,mp3,mid,midi}").sort.each do |path|
          base = File.basename(path, ".*")
          next if seen[base] || base.start_with?(".")
          tracks.push({ :file => base, :title => base, :category => "Archive" })
          seen[base] = true
        end
      end
      return tracks
    rescue StandardError
      return []
    end

    def radar_bonuses(chain)
      n = chain.to_i
      ivs = 0
      if defined?(Prismfall::Tracker::IV_STEPS)
        ivs = (Prismfall::Tracker::IV_STEPS.find { |min, _k| n >= min } || [0, 0])[1]
      else
        ivs = (n >= 30) ? 4 : ((n >= 20) ? 3 : ((n >= 10) ? 2 : ((n >= 5) ? 1 : 0)))
      end
      ha_pct    = (n > 0) ? [n, 25].min : 0
      egg_pct   = (n > 0) ? [n * 2, 50].min : 0
      shiny_r   = [n / 5, 8].min
      return { :ivs => ivs, :ha_pct => ha_pct, :egg_pct => egg_pct, :shiny_rolls => shiny_r }
    end

    def draw_app_icon(bmp, icon_key, x, y, active)
      ui  = Prismfall::InternalUI
      col = active ? ui::GOLD : ui::TEXT_WHITE
      acc = active ? ui::CYAN : ui::TEXT_MUTED
      dk  = ui::BG_DARK
      case icon_key.to_s
      when "map"
        bmp.fill_rect(x + 2,  y + 4, 6, 16, col)
        bmp.fill_rect(x + 9,  y + 6, 6, 16, acc)
        bmp.fill_rect(x + 16, y + 4, 6, 16, col)
        bmp.fill_rect(x + 11, y + 10, 3, 3, ui::GOLD)
      when "radar"
        bmp.fill_rect(x + 4,  y + 2, 16, 20, col)
        bmp.fill_rect(x + 6,  y + 4, 12, 16, dk)
        bmp.fill_rect(x + 11, y + 4, 2,  16, acc)
        bmp.fill_rect(x + 6,  y + 11, 12, 2, acc)
        bmp.fill_rect(x + 10, y + 10, 4,  4, ui::GOLD)
      when "guilds"
        bmp.fill_rect(x + 4,  y + 2, 16, 14, col)
        bmp.fill_rect(x + 6,  y + 16, 12, 4, col)
        bmp.fill_rect(x + 9,  y + 20, 6,  3, col)
        bmp.fill_rect(x + 7,  y + 5, 10,  9, dk)
        bmp.fill_rect(x + 10, y + 7, 4,   5, acc)
      when "monitor"
        bmp.fill_rect(x + 2,  y + 3, 20, 14, col)
        bmp.fill_rect(x + 4,  y + 5, 16, 10, dk)
        bmp.fill_rect(x + 6,  y + 11, 3,  2, acc)
        bmp.fill_rect(x + 10, y + 8,  3,  5, ui::GREEN)
        bmp.fill_rect(x + 14, y + 6,  4,  7, ui::GOLD)
        bmp.fill_rect(x + 8,  y + 18, 8,  3, col)
      when "jukebox"
        bmp.fill_rect(x + 10, y + 3, 10, 3, col)
        bmp.fill_rect(x + 10, y + 6, 2, 12, col)
        bmp.fill_rect(x + 18, y + 6, 2, 10, col)
        bmp.fill_rect(x + 5,  y + 15, 7, 5, acc)
        bmp.fill_rect(x + 13, y + 13, 7, 5, acc)
      else # comms / phone
        bmp.fill_rect(x + 3,  y + 4, 18, 13, col)
        bmp.fill_rect(x + 5,  y + 6, 14, 9,  dk)
        bmp.fill_rect(x + 7,  y + 9, 10, 2,  acc)
        bmp.fill_rect(x + 7,  y + 12, 6, 2,  acc)
        bmp.fill_rect(x + 6,  y + 17, 5, 4,  col)
      end
    end

    def app_subtitle(icon_key)
      case icon_key.to_s
      when "map"
        can_fly = defined?(Prismfall::FieldHelp) && Prismfall::FieldHelp.badge_ok?(:FLY) &&
                  ($player && $player.get_pokemon_with_move(:FLY))
        return can_fly ? _INTL("Atlas & Fast Fly Ready") : _INTL("Velmora Regional Atlas")
      when "radar"
        if defined?(Prismfall::Tracker) && Prismfall::Tracker.tracking?
          sp = GameData::Species.get(Prismfall::Tracker.target).name rescue "?"
          return _INTL("Active: {1} (x{2})", sp, Prismfall::Tracker.chain)
        elsif defined?(Prismfall::Tracker) && !Prismfall::Tracker.candidates.empty?
          return _INTL("{1} species on this ground", Prismfall::Tracker.candidates.length)
        end
        return _INTL("Wild Grass & Cave Radar")
      when "guilds"
        if defined?(Prismfall::FieldHelp)
          n = Prismfall::FieldHelp::PARTNERS.keys.count { |m| Prismfall::FieldHelp.can_call?(m) }
          return _INTL("{1}/9 Working Guilds Ready", n)
        end
        return _INTL("9 Field Support Guilds")
      when "monitor"
        fid, = Prismfall::InternalUI.current_map_field
        if fid && defined?(FieldEffects)
          defn = FieldEffects.get(fid) rescue nil
          return defn ? _INTL("Field: {1}", defn[:name]) : _INTL("Field & World Status")
        end
        return _INTL("Field · Tide · Cap · Hub")
      when "jukebox"
        bgm = ($game_system && $game_system.playing_bgm) ? $game_system.playing_bgm.name.to_s : ""
        return bgm.empty? ? _INTL("Velmora Soundtrack") : _INTL("Now: {1}", bgm[0, 18])
      when "comms"
        return _INTL("{1} Active Frequencies", available_contacts.length)
      else
        return _INTL("Velmora Utility")
      end
    rescue StandardError
      return _INTL("Velmora App")
    end

    def app_description(icon_key)
      case icon_key.to_s
      when "map"     then _INTL("View Velmora's provinces, routes, and towns. Fly instantly once licensed.")
      when "radar"   then _INTL("Visual Species Radar: hunt grass/cave Pokémon to chain 31-IVs, HA, Egg Moves & Shinies.")
      when "guilds"  then _INTL("Inspect all 9 Field Help Guild licences, badge gates, and toggle instant 'At once' calls.")
      when "monitor" then _INTL("Live battle field readout, Field Notes jump, Saltmere Tide, Repel counter, Cap & Fernveil Hub.")
      when "jukebox" then _INTL("Listen to Velmora's installed OST themes and battle remixes, or restore the map BGM.")
      when "comms"   then _INTL("Hail Professor Larch, rivals, and Guild Dispatch—or press [Q] for the Controls Guide.")
      else _INTL("Select an application.")
      end
    end

    #===========================================================================
    # App 2: Visual Species Radar Scene (upgrades 060_Tracker.rb)
    #===========================================================================
    class RadarScene
      COLS = 2
      VISIBLE_ROWS = 3
      VISIBLE_SLOTS = COLS * VISIBLE_ROWS

      def pbStartScene
        @ui = Prismfall::InternalUI
        @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @viewport.z = 99999
        @sprites = {}
        @icon_sprites = []
        @sprites["bg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"].z = 10
        @index = 0
        @top_row = 0
        rebuild_list
        draw_all
        pbFadeInAndShow(@sprites) { pbUpdate }
      end

      def rebuild_list
        tr = Prismfall::Tracker
        @items = []
        cands = tr.candidates.sort_by { |c| (GameData::Species.get(c[0]).name rescue c[0].to_s) }
        cands.each do |sp, lo, hi, base|
          @items.push({
            :species => sp,
            :lo      => lo,
            :hi      => hi,
            :base    => base,
            :seen    => ($player && $player.seen?(sp)),
            :owned   => ($player && $player.owned?(sp)),
            :best    => (tr.data && tr.data[:best]) ? tr.data[:best][sp].to_i : 0
          })
        end
        @index = @index.clamp(0, [@items.length - 1, 0].max)
      end

      def dispose_icons
        @icon_sprites.each { |s| s.dispose if s && !s.disposed? }
        @icon_sprites.clear
      end

      def draw_all
        ui = @ui
        bg = @sprites["bg"].bitmap
        bg.clear
        ui.draw_backdrop(bg)
        map_name = ($game_map && $game_map.respond_to?(:name)) ? $game_map.name.to_s : "Velmora"
        tr = Prismfall::Tracker
        right_hdr = tr.tracking? ? _INTL("CHAIN x{1}", tr.chain) : _INTL("{1}", map_name)
        ui.draw_header(bg, _INTL("SPECIES RADAR"), right_hdr)
        ui.draw_footer(bg, _INTL("[C] Track / Stop   [Q] Stop Active Hunt   [X] Back"))

        fg = @sprites["fg"].bitmap
        fg.clear
        dispose_icons

        # Top Chain & Perk Telemetry Bar (y = 40..94)
        ui.draw_box(fg, 10, 40, Graphics.width - 20, 56, ui::PANEL_BG, tr.tracking? ? ui::GOLD : ui::BORDER_SUB)
        pbSetSmallFont(fg)
        if tr.tracking?
          sp_name = GameData::Species.get(tr.target).name rescue tr.target.to_s
          b = Prismfall::PrismNav.radar_bonuses(tr.chain)
          Prismfall::InternalUI.font(fg, 18)
          pbDrawTextPositions(fg, [
            [_INTL("HUNTING: {1}", sp_name), 22, 46, :left, ui::GOLD, ui::SHADOW],
            [_INTL("CHAIN {1}  (BEST {2})", tr.chain, tr.data[:best][tr.target].to_i), Graphics.width - 22, 46, :right, ui::CYAN, ui::SHADOW]
          ])
          # 4 Perk Pills
          ui.draw_pill(fg, 22,  70, 108, 20, _INTL("31-IV: {1} stat{2}", b[:ivs], b[:ivs] == 1 ? "" : "s"),
                       b[:ivs] > 0 ? ui::GOLD_PILL_BG : ui::CARD_DIM, b[:ivs] > 0 ? ui::GOLD : ui::BORDER_SUB,
                       b[:ivs] > 0 ? ui::GOLD : ui::TEXT_MUTED, 14)
          ui.draw_pill(fg, 136, 70, 106, 20, _INTL("HA: {1}%", b[:ha_pct]),
                       b[:ha_pct] > 0 ? ui::CYAN_PILL_BG : ui::CARD_DIM, b[:ha_pct] > 0 ? ui::CYAN : ui::BORDER_SUB,
                       b[:ha_pct] > 0 ? ui::TEXT_WHITE : ui::TEXT_MUTED, 14)
          ui.draw_pill(fg, 248, 70, 114, 20, _INTL("Egg Move: {1}%", b[:egg_pct]),
                       b[:egg_pct] > 0 ? ui::GREEN_BG : ui::CARD_DIM, b[:egg_pct] > 0 ? ui::GREEN : ui::BORDER_SUB,
                       b[:egg_pct] > 0 ? ui::TEXT_WHITE : ui::TEXT_MUTED, 14)
          ui.draw_pill(fg, 368, 70, 122, 20, _INTL("Shiny Rolls: +{1}", b[:shiny_rolls]),
                       b[:shiny_rolls] > 0 ? ui::AMBER_BG : ui::CARD_DIM, b[:shiny_rolls] > 0 ? ui::AMBER : ui::BORDER_SUB,
                       b[:shiny_rolls] > 0 ? ui::GOLD : ui::TEXT_MUTED, 14)
        else
          Prismfall::InternalUI.font(fg, 17)
          pbDrawTextPositions(fg, [
            [_INTL("Select any seen species below to rustle a nearby patch."), 22, 47, :left, ui::TEXT_WHITE, ui::SHADOW]
          ])
          chain = _INTL("Chains: one 31 IV at 5, up to four at 30 · Hidden Ability 25% · Egg Move 50% · Shiny +8")
          ui.font_to_fit(fg, chain, Graphics.width - 44, 15)
          pbDrawTextPositions(fg, [[chain, 22, 70, :left, ui::TEXT_MUTED, ui::SHADOW]])
        end

        if @items.empty?
          ui.draw_box(fg, 40, 132, Graphics.width - 80, 130, ui::CARD_BG, ui::BORDER_SUB)
          Prismfall::InternalUI.font(fg, 19)
          pbDrawTextPositions(fg, [
            [_INTL("The brush is quiet here."), Graphics.width / 2, 164, :center, ui::GOLD, ui::SHADOW],
            [_INTL("No wild grass or cave habitats exist on this map."), Graphics.width / 2, 194, :center, ui::TEXT_MUTED, ui::SHADOW]
          ])
          return
        end

        cur_row = @index / COLS
        @top_row = cur_row if cur_row < @top_row
        @top_row = cur_row - VISIBLE_ROWS + 1 if cur_row >= @top_row + VISIBLE_ROWS
        max_top = [((@items.length + COLS - 1) / COLS) - VISIBLE_ROWS, 0].max
        @top_row = @top_row.clamp(0, max_top)

        card_w = 240
        card_h = 74
        gap_x  = 12
        gap_y  = 8
        start_x = 10
        start_y = 106

        VISIBLE_SLOTS.times do |slot|
          idx = (@top_row * COLS) + slot
          break if idx >= @items.length
          entry = @items[idx]
          col = slot % COLS
          row = slot / COLS
          cx = start_x + (col * (card_w + gap_x))
          cy = start_y + (row * (card_h + gap_y))
          active = (idx == @index)
          is_target = tr.tracking? && tr.target == entry[:species]

          bg_c = active ? ui::ROW_SEL_BG : (is_target ? Color.new(28, 52, 46, 240) : ui::CARD_BG)
          br_c = active ? ui::GOLD : (is_target ? ui::GREEN : ui::BORDER_SUB)
          ui.draw_box(fg, cx, cy, card_w, card_h, bg_c, br_c)
          fg.fill_rect(cx + 2, cy + 2, 4, card_h - 4, is_target ? ui::GREEN : ui::GOLD) if active || is_target

          # Species Icon (silhouette if unseen!)
          ic = PokemonSpeciesIconSprite.new(entry[:species], @viewport)
          ic.setOffset(PictureOrigin::CENTER) if ic.respond_to?(:setOffset)
          ic.x = cx + 36
          ic.y = cy + 36
          ic.z = 20
          ic.tone = Tone.new(-255, -255, -255, 0) if !entry[:seen]
          @icon_sprites.push(ic)

          tx = cx + 68
          Prismfall::InternalUI.font(fg, 18)
          sp_label = entry[:seen] ? (GameData::Species.get(entry[:species]).name rescue entry[:species].to_s) : "???"
          pbDrawTextPositions(fg, [
            [sp_label, tx, cy + 8, :left, active ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW]
          ])

          # Habitat & Caught pill
          hab = (entry[:base] == :Cave) ? _INTL("CAVE") : _INTL("GRASS")
          Prismfall::InternalUI.font(fg, 15)
          lv_txt = entry[:seen] ? _INTL("Lv.{1}-{2} · {3}", entry[:lo], entry[:hi], hab) : _INTL("Unseen · {1}", hab)
          pbDrawTextPositions(fg, [
            [lv_txt, tx, cy + 30, :left, ui::TEXT_MUTED, ui::SHADOW]
          ])
          if is_target
            ui.draw_pill(fg, tx, cy + 50, 82, 17, _INTL("TRACKING"), ui::GREEN_BG, ui::GREEN, ui::TEXT_WHITE, 13)
          elsif entry[:best] > 0
            pbDrawTextPositions(fg, [[_INTL("Best Chain: {1}", entry[:best]), tx, cy + 50, :left, ui::CYAN, ui::SHADOW]])
          elsif entry[:owned]
            pbDrawTextPositions(fg, [[_INTL("Caught"), tx, cy + 50, :left, ui::GREEN, ui::SHADOW]])
          end
        end

        # Scroll markers
        Prismfall::InternalUI.font(fg, 15)
        pbDrawTextPositions(fg, [["▲", Graphics.width / 2, 95, :center, ui::GOLD, ui::SHADOW]]) if @top_row > 0
        pbDrawTextPositions(fg, [["▼", Graphics.width / 2, 344, :center, ui::GOLD, ui::SHADOW]]) if (@top_row + VISIBLE_ROWS) * COLS < @items.length
      end

      def pbUpdate
        pbUpdateSpriteHash(@sprites)
        @icon_sprites.each { |s| s.update if s && !s.disposed? }
      end

      def pbMain
        tr = Prismfall::Tracker
        loop do
          Graphics.update
          Input.update
          pbUpdate
          if Input.trigger?(Input::BACK)
            pbPlayCloseMenuSE
            break
          elsif Input.trigger?(Input::AUX1) && tr.tracking?
            pbPlayCancelSE
            tr.stop
            draw_all
          elsif Input.trigger?(Input::USE) && !@items.empty?
            entry = @items[@index]
            if tr.tracking? && tr.target == entry[:species]
              pbPlayCancelSE
              tr.stop
              draw_all
            elsif !entry[:seen]
              pbPlayBuzzerSE
              pbMessage(_INTL("You haven't spotted that species in the wild yet."))
            else
              pbPlayDecisionSE
              tr.start(entry[:species])
              if tr.spot
                pbMessage(tr.cave? ? _INTL("Close by, loose pebbles shift in the dark...") :
                                     _INTL("Close by, a tuft of grass rustles..."))
                break
              else
                pbMessage(_INTL("Nothing stirs within reach. Step into clearer ground and try again."))
                draw_all
              end
            end
          elsif @items.length > 1
            old = @index
            if Input.repeat?(Input::LEFT)
              @index = (@index - 1) % @items.length
            elsif Input.repeat?(Input::RIGHT)
              @index = (@index + 1) % @items.length
            elsif Input.repeat?(Input::UP)
              @index = (@index - COLS >= 0) ? @index - COLS : @items.length - 1
            elsif Input.repeat?(Input::DOWN)
              @index = (@index + COLS < @items.length) ? @index + COLS : 0
            end
            if @index != old
              pbPlayCursorSE
              draw_all
            end
          end
        end
      end

      def pbEndScene
        pbFadeOutAndHide(@sprites) { pbUpdate }
        dispose_icons
        pbDisposeSpriteHash(@sprites)
        @viewport.dispose
      end
    end

    #===========================================================================
    # App 3: Field Help Guild Licences Directory (3x3 visual grid)
    #===========================================================================
    class GuildDirectoryScene
      def pbStartScene
        @ui = Prismfall::InternalUI
        @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @viewport.z = 99999
        @sprites = {}
        @icons = []
        @moves = Prismfall::FieldHelp::PARTNERS.keys
        @index = 0
        @sprites["bg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"].z = 10
        draw_all
        pbFadeInAndShow(@sprites) { pbUpdate }
      end

      def dispose_icons
        @icons.each { |s| s.dispose if s && !s.disposed? }
        @icons.clear
      end

      def draw_all
        ui = @ui
        fh = Prismfall::FieldHelp
        bg = @sprites["bg"].bitmap
        bg.clear
        ui.draw_backdrop(bg)
        ready = @moves.count { |m| fh.can_call?(m) }
        mode_lbl = fh.at_once? ? _INTL("MODE: AT ONCE") : _INTL("MODE: ASK")
        ui.draw_header(bg, _INTL("GUILD LICENCES ({1}/9)", ready), mode_lbl)
        ui.draw_footer(bg, _INTL("[Arrows] Inspect   [Q] Toggle Ask / At Once   [X] Back"))

        fg = @sprites["fg"].bitmap
        fg.clear
        dispose_icons

        card_w = 158
        card_h = 74
        gap_x  = 9
        gap_y  = 7
        sx = 10
        sy = 42

        @moves.each_with_index do |move, i|
          pt = fh::PARTNERS[move]
          col = i % 3
          row = i / 3
          cx = sx + (col * (card_w + gap_x))
          cy = sy + (row * (card_h + gap_y))
          active   = (i == @index)
          licensed = fh.licence?(move)
          badge_ok = fh.badge_ok?(move)
          can_call = licensed && badge_ok

          bg_c = active ? ui::ROW_SEL_BG : (can_call ? Color.new(20, 42, 44, 240) : ui::CARD_DIM)
          br_c = active ? ui::GOLD : (can_call ? ui::GREEN : ui::BORDER_SUB)
          ui.draw_box(fg, cx, cy, card_w, card_h, bg_c, br_c)
          fg.fill_rect(cx + 2, cy + 2, 3, card_h - 4, can_call ? ui::GREEN : ui::GOLD) if active || can_call

          ic = PokemonSpeciesIconSprite.new(pt[:species], @viewport)
          ic.setOffset(PictureOrigin::CENTER) if ic.respond_to?(:setOffset)
          ic.x = cx + 28
          ic.y = cy + 36
          ic.z = 20
          ic.tone = Tone.new(-160, -160, -160, 180) if !can_call
          @icons.push(ic)

          pbSetSmallFont(fg)
          mv_name = GameData::Move.try_get(move)&.name || move.to_s.capitalize
          Prismfall::InternalUI.font(fg, 17)
          pbDrawTextPositions(fg, [
            [mv_name, cx + 54, cy + 7, :left, active ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW]
          ])
          Prismfall::InternalUI.font(fg, 14)
          item_sym = pt[:licence].first
          req_b = fh.badge_for(move)
          pbDrawTextPositions(fg, [
            [_INTL("{1} · {2} Badges", item_sym.to_s, req_b), cx + 54, cy + 27, :left, ui::TEXT_MUTED, ui::SHADOW]
          ])
          if can_call
            ui.draw_pill(fg, cx + 54, cy + 48, 86, 18, _INTL("READY"), ui::GREEN_BG, ui::GREEN, ui::TEXT_WHITE, 13)
          elsif licensed
            ui.draw_pill(fg, cx + 54, cy + 48, 94, 18, _INTL("NEED {1} BDG", req_b), ui::AMBER_BG, ui::AMBER, ui::GOLD, 13)
          else
            ui.draw_pill(fg, cx + 54, cy + 48, 88, 18, _INTL("LOCKED"), ui::CARD_DIM, ui::BORDER_SUB, ui::TEXT_DIM, 13)
          end
        end

        # Bottom detail box (y = 286..350)
        sel_move = @moves[@index]
        pt = fh::PARTNERS[sel_move]
        ui.draw_box(fg, 10, 286, Graphics.width - 20, 64, ui::PANEL_BG, ui::GOLD_DIM)
        pbSetSmallFont(fg)
        Prismfall::InternalUI.font(fg, 18)
        sp_nm = GameData::Species.try_get(pt[:species])&.name || pt[:species].to_s
        pbDrawTextPositions(fg, [
          [_INTL("{1}  —  {2} (Lv.{3})", pt[:guild], sp_nm, pt[:level]), 22, 293, :left, ui::GOLD, ui::SHADOW]
        ])
        Prismfall::InternalUI.font(fg, 15)
        status_line = if fh.can_call?(sel_move)
          _INTL("Licensed & Accord-cleared. Answers automatically—no party move slot required.")
        elsif fh.licence?(sel_move)
          _INTL("Guild machine held ({1}), awaiting {2} Accord Badges to call in the field.", pt[:licence].first.to_s, fh.badge_for(sel_move))
        else
          _INTL("Obtain {1} from the {2} and earn {3} Badges to unlock guild dispatch.", pt[:licence].first.to_s, pt[:guild], fh.badge_for(sel_move))
        end
        ui.wrap_lines(fg, status_line, Graphics.width - 44, 2).each_with_index do |ln, k|
          pbDrawTextPositions(fg, [[ln, 22, 314 + (k * 16), :left, ui::TEXT_WHITE, ui::SHADOW]])
        end
      end

      def pbUpdate
        pbUpdateSpriteHash(@sprites)
        @icons.each { |s| s.update if s && !s.disposed? }
      end

      def pbMain
        loop do
          Graphics.update
          Input.update
          pbUpdate
          if Input.trigger?(Input::BACK)
            pbPlayCloseMenuSE
            break
          elsif Input.trigger?(Input::AUX1) && $PokemonSystem
            pbPlayDecisionSE
            $PokemonSystem.pf_field_help = ($PokemonSystem.pf_field_help == 1) ? 0 : 1
            draw_all
          else
            old = @index
            @index = (@index - 1) % @moves.length if Input.repeat?(Input::LEFT)
            @index = (@index + 1) % @moves.length if Input.repeat?(Input::RIGHT)
            @index = (@index - 3) % @moves.length if Input.repeat?(Input::UP)
            @index = (@index + 3) % @moves.length if Input.repeat?(Input::DOWN)
            if @index != old
              pbPlayCursorSE
              draw_all
            end
          end
        end
      end

      def pbEndScene
        pbFadeOutAndHide(@sprites) { pbUpdate }
        dispose_icons
        pbDisposeSpriteHash(@sprites)
        @viewport.dispose
      end
    end

    #===========================================================================
    # App 4: Field & World Monitor
    #===========================================================================
    class WorldMonitorScene
      def pbStartScene
        @ui = Prismfall::InternalUI
        @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @viewport.z = 99999
        @sprites = {}
        @sprites["bg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"].z = 10
        draw_all
        pbFadeInAndShow(@sprites) { pbUpdate }
      end

      def draw_all
        ui = @ui
        bg = @sprites["bg"].bitmap
        bg.clear
        ui.draw_backdrop(bg)
        ui.draw_header(bg, _INTL("VELMORA WORLD MONITOR"), _INTL("{1} · {2}", ui.clock_string, ui.time_phase_label))
        can_notes = defined?(FieldEffects::FieldNotes) && FieldEffects::FieldNotes.seen_count > 0
        ui.draw_footer(bg, can_notes ? _INTL("[C] Open Field Notes   [X] Back") : _INTL("[X] Back"))

        fg = @sprites["fg"].bitmap
        fg.clear
        pbSetSmallFont(fg)

        # Card 1: Current Map Battle Field (top-left)
        ui.draw_box(fg, 10, 44, 242, 146, ui::PANEL_BG, ui::GOLD_DIM)
        fg.fill_rect(12, 46, 238, 3, ui::GOLD)
        fid, stage = ui.current_map_field
        defn = (fid && defined?(FieldEffects)) ? (FieldEffects.get(fid) rescue nil) : nil
        Prismfall::InternalUI.font(fg, 16)
        pbDrawTextPositions(fg, [[_INTL("LOCAL BATTLE FIELD"), 22, 54, :left, ui::GOLD, ui::SHADOW]])
        Prismfall::InternalUI.font(fg, 19)
        fname = defn ? defn[:name].to_s : _INTL("Standard Terrain")
        fname += " (Stage #{stage})" if defn && stage.to_i > 1
        pbDrawTextPositions(fg, [[fname, 22, 76, :left, ui::TEXT_WHITE, ui::SHADOW]])
        Prismfall::InternalUI.font(fg, 15)
        desc = if defn && defn[:description]
          defn[:description].to_s
        else
          _INTL("No special field modifier active on this map.")
        end
        ui.wrap_lines(fg, desc, 218, 4).each_with_index do |ln, idx|
          pbDrawTextPositions(fg, [[ln, 22, 102 + (idx * 16), :left, ui::TEXT_MUTED, ui::SHADOW]])
        end
        if can_notes
          pbDrawTextPositions(fg, [[_INTL("Press [C] to browse Field Notes"), 22, 168, :left, ui::CYAN, ui::SHADOW]])
        end

        # Card 2: Environment, Tide & Repel (top-right)
        ui.draw_box(fg, 260, 44, 242, 146, ui::PANEL_BG, ui::BORDER_SUB)
        fg.fill_rect(262, 46, 238, 3, ui::CYAN)
        Prismfall::InternalUI.font(fg, 16)
        pbDrawTextPositions(fg, [[_INTL("WORLD CONDITIONS"), 272, 54, :left, ui::CYAN, ui::SHADOW]])
        tide_txt = if !defined?(Prismfall::Tide) || !Prismfall::Tide.open?
          _INTL("High Tide (Locked)")
        elsif Prismfall::Tide.low?
          Prismfall::Tide.night? ? _INTL("Low Tide (Night)") : _INTL("Low Tide (Open)")
        else
          _INTL("High Tide (Wait at Bench)")
        end
        repel_steps = ($PokemonGlobal && $PokemonGlobal.respond_to?(:repel)) ? $PokemonGlobal.repel.to_i : 0
        repel_txt = (repel_steps > 0) ? _INTL("Active ({1} steps left)", repel_steps) : _INTL("None active")
        spd_f = (defined?(Prismfall::GameSpeed)) ? Prismfall::GameSpeed.factor : 1
        spd_txt = (spd_f > 1) ? _INTL("Fast (x{1}) — press [W]", spd_f) : _INTL("Normal (x1) — press [W]")
        Prismfall::InternalUI.font(fg, 16)
        pbDrawTextPositions(fg, [
          [_INTL("Saltmere Tide:"), 272, 78,  :left, ui::TEXT_MUTED, ui::SHADOW],
          [tide_txt,                272, 95,  :left, ui::TEXT_WHITE, ui::SHADOW],
          [_INTL("Repel Status:"),  272, 118, :left, ui::TEXT_MUTED, ui::SHADOW],
          [repel_txt,               272, 135, :left, repel_steps > 0 ? ui::GREEN : ui::TEXT_WHITE, ui::SHADOW]
        ])
        spd_line = _INTL("Game Speed: {1}", spd_txt)
        ui.font_to_fit(fg, spd_line, 220, 16)
        pbDrawTextPositions(fg, [[spd_line, 272, 162, :left, spd_f > 1 ? ui::GOLD : ui::TEXT_MUTED, ui::SHADOW]])

        # Card 3: Accord Progression & Rules (bottom-left)
        ui.draw_box(fg, 10, 198, 242, 152, ui::PANEL_BG, ui::BORDER_SUB)
        Prismfall::InternalUI.font(fg, 16)
        pbDrawTextPositions(fg, [[_INTL("ACCORD & DIFFICULTY"), 22, 208, :left, ui::GOLD, ui::SHADOW]])
        badges = ($player && $player.respond_to?(:badge_count)) ? $player.badge_count.to_i : 0
        cap = (defined?(Prismfall::LevelCap) && Prismfall::LevelCap.enabled?) ? "Lv.#{Prismfall::LevelCap.current}" : "Off"
        mode = defined?(Prismfall::Difficulty) ? Prismfall::Difficulty.label.to_s : "Standard"
        nxt = (defined?(Prismfall::GYMS) && badges < Prismfall::GYMS.length) ? Prismfall::GYMS[badges] : nil
        nxt_line = nxt ? _INTL("#{nxt[:warden]} (#{nxt[:city]})") : _INTL("All 18 Wardens Cleared")
        nxt_type = nxt ? _INTL("Type: {1} · Cap Lv.{2}", nxt[:type].to_s.capitalize, nxt[:cap]) : _INTL("Crownhaven / Outer Shatter")
        Prismfall::InternalUI.font(fg, 16)
        pbDrawTextPositions(fg, [
          [_INTL("Badges: {1}/18   Cap: {2}", badges, cap), 22, 232, :left, ui::TEXT_WHITE, ui::SHADOW],
          [_INTL("Difficulty: {1}", mode),                  22, 254, :left, ui::CYAN, ui::SHADOW],
          [_INTL("Next Warden:"),                           22, 280, :left, ui::TEXT_MUTED, ui::SHADOW],
          [nxt_line,                                        22, 299, :left, ui::GOLD, ui::SHADOW],
          [nxt_type,                                        22, 319, :left, ui::TEXT_MUTED, ui::SHADOW]
        ])

        # Card 4: Fernveil Hidden Village Hub (bottom-right)
        ui.draw_box(fg, 260, 198, 242, 152, ui::PANEL_BG, ui::BORDER_SUB)
        Prismfall::InternalUI.font(fg, 16)
        pbDrawTextPositions(fg, [[_INTL("FERNVEIL GUILD HUB"), 272, 208, :left, ui::GREEN, ui::SHADOW]])
        if defined?(Prismfall::Hub) && $PokemonGlobal
          st = Prismfall::Hub.store
          rank_nm = Prismfall::Hub.rank_name
          pts     = st[:points].to_i
          banked  = st[:bank].to_i
          taken   = (st[:taken] || []).length
          done_n  = st[:done].to_i
          pbDrawTextPositions(fg, [
            [_INTL("Team Rank: {1} ({2} pts)", rank_nm, pts),        272, 234, :left, ui::GOLD, ui::SHADOW],
            [_INTL("Vault Savings: ${1}", banked.to_s_formatted),    272, 258, :left, ui::TEXT_WHITE, ui::SHADOW],
            [_INTL("Active Jobs: {1}/4   Cleared: {2}", taken, done_n), 272, 282, :left, ui::CYAN, ui::SHADOW]
          ])
          safe = _INTL("Vault funds are safe from blackouts.")
          ui.font_to_fit(fg, safe, 220, 16)
          pbDrawTextPositions(fg, [[safe, 272, 314, :left, ui::TEXT_MUTED, ui::SHADOW]])
        else
          pbDrawTextPositions(fg, [
            [_INTL("Not yet connected to Fernveil."), 272, 244, :left, ui::TEXT_MUTED, ui::SHADOW]
          ])
        end
      end

      def pbUpdate
        pbUpdateSpriteHash(@sprites)
      end

      def pbMain
        loop do
          Graphics.update
          Input.update
          pbUpdate
          if Input.trigger?(Input::BACK)
            pbPlayCloseMenuSE
            break
          elsif Input.trigger?(Input::USE) && defined?(FieldEffects::FieldNotes) && FieldEffects::FieldNotes.seen_count > 0 &&
                defined?(pbPrismfallFieldNotes)
            pbPlayDecisionSE
            pbPrismfallFieldNotes
            draw_all
          end
        end
      end

      def pbEndScene
        pbFadeOutAndHide(@sprites) { pbUpdate }
        pbDisposeSpriteHash(@sprites)
        @viewport.dispose
      end
    end

    #===========================================================================
    # App 5: Velmora OST Jukebox
    #===========================================================================
    class JukeboxScene
      VISIBLE_ROWS = 8

      def pbStartScene
        @ui = Prismfall::InternalUI
        @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @viewport.z = 99999
        @sprites = {}
        @tracks = Prismfall::PrismNav.available_jukebox_tracks
        @index = 0
        @top_idx = 0
        @sprites["bg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"].z = 10
        draw_all
        pbFadeInAndShow(@sprites) { pbUpdate }
      end

      def draw_all
        ui = @ui
        bg = @sprites["bg"].bitmap
        bg.clear
        ui.draw_backdrop(bg)
        now_bgm = ($game_system && $game_system.playing_bgm) ? $game_system.playing_bgm.name.to_s : "None"
        ui.draw_header(bg, _INTL("VELMORA JUKEBOX"), _INTL("Now: {1}", now_bgm[0, 22]))
        ui.draw_footer(bg, _INTL("[C] Play & Lock Track   [Q] Restore Map BGM   [X] Back"))

        fg = @sprites["fg"].bitmap
        fg.clear
        pbSetSmallFont(fg)

        if @tracks.empty?
          ui.draw_box(fg, 40, 120, Graphics.width - 80, 120, ui::CARD_BG, ui::BORDER_SUB)
          Prismfall::InternalUI.font(fg, 18)
          pbDrawTextPositions(fg, [
            [_INTL("No installed BGM tracks detected."), Graphics.width / 2, 168, :center, ui::TEXT_MUTED, ui::SHADOW]
          ])
          return
        end

        @top_idx = @index if @index < @top_idx
        @top_idx = @index - VISIBLE_ROWS + 1 if @index >= @top_idx + VISIBLE_ROWS
        max_top = [@tracks.length - VISIBLE_ROWS, 0].max
        @top_idx = @top_idx.clamp(0, max_top)

        ui.draw_box(fg, 12, 44, Graphics.width - 24, 304, ui::PANEL_BG, ui::GOLD_DIM)
        row_h = 34
        VISIBLE_ROWS.times do |slot|
          idx = @top_idx + slot
          break if idx >= @tracks.length
          tr = @tracks[idx]
          y = 54 + (slot * row_h)
          active = (idx == @index)
          playing = (now_bgm == tr[:file])
          if active
            fg.fill_rect(18, y, Graphics.width - 36, row_h - 3, ui::ROW_SEL_BG)
            fg.fill_rect(18, y, 4, row_h - 3, ui::GOLD)
          end
          Prismfall::InternalUI.font(fg, 17)
          prefix = playing ? "♪ " : ""
          pbDrawTextPositions(fg, [
            ["#{prefix}#{tr[:title]}", 30, y + 6, :left, playing ? ui::GREEN : (active ? ui::GOLD : ui::TEXT_WHITE), ui::SHADOW]
          ])
          ui.draw_pill(fg, Graphics.width - 108, y + 6, 82, 19, tr[:category],
                       active ? ui::GOLD_PILL_BG : ui::CARD_DIM, active ? ui::GOLD_DIM : ui::BORDER_SUB,
                       active ? ui::GOLD : ui::TEXT_MUTED, 13)
        end
        Prismfall::InternalUI.font(fg, 15)
        pbDrawTextPositions(fg, [["▲", Graphics.width / 2, 42, :center, ui::GOLD, ui::SHADOW]]) if @top_idx > 0
        pbDrawTextPositions(fg, [["▼", Graphics.width / 2, 332, :center, ui::GOLD, ui::SHADOW]]) if @top_idx + VISIBLE_ROWS < @tracks.length
      end

      def pbUpdate
        pbUpdateSpriteHash(@sprites)
      end

      def pbMain
        loop do
          Graphics.update
          Input.update
          pbUpdate
          if Input.trigger?(Input::BACK)
            pbPlayCloseMenuSE
            break
          elsif Input.trigger?(Input::AUX1)
            pbPlayDecisionSE
            if $game_system
              $game_system.setDefaultBGM(nil) if $game_system.respond_to?(:setDefaultBGM)
              if $game_map && $game_map.respond_to?(:bgm_name) && $game_map.bgm
                pbBGMPlay(pbResolveAudioFile($game_map.bgm_name, $game_map.bgm.volume, $game_map.bgm.pitch))
              end
            end
            draw_all
          elsif Input.trigger?(Input::USE) && !@tracks.empty?
            tr = @tracks[@index]
            pbPlayDecisionSE
            if $game_system && $game_system.respond_to?(:setDefaultBGM)
              $game_system.setDefaultBGM(tr[:file])
            else
              pbBGMPlay(tr[:file], 100, 100)
            end
            draw_all
          elsif @tracks.length > 1
            old = @index
            @index = (@index - 1) % @tracks.length if Input.repeat?(Input::UP)
            @index = (@index + 1) % @tracks.length if Input.repeat?(Input::DOWN)
            @index = [@index - VISIBLE_ROWS, 0].max if Input.repeat?(Input::LEFT)
            @index = [@index + VISIBLE_ROWS, @tracks.length - 1].min if Input.repeat?(Input::RIGHT)
            if @index != old
              pbPlayCursorSE
              draw_all
            end
          end
        end
      end

      def pbEndScene
        pbFadeOutAndHide(@sprites) { pbUpdate }
        pbDisposeSpriteHash(@sprites)
        @viewport.dispose
      end
    end

    #===========================================================================
    # App 6: Cast Comms (Rev 2.1 Contacts + Quick Controls shortcut)
    #===========================================================================
    class CommsScene
      def pbStartScene
        @ui = Prismfall::InternalUI
        @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @viewport.z = 99999
        @sprites = {}
        @contacts = Prismfall::PrismNav.available_contacts
        @index = 0
        @called = nil
        @sprites["bg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"].z = 10
        draw_all
        pbFadeInAndShow(@sprites) { pbUpdate }
      end

      def draw_all
        ui = @ui
        bg = @sprites["bg"].bitmap
        bg.clear
        ui.draw_backdrop(bg)
        ui.draw_header(bg, _INTL("VELMORA COMMS"), _INTL("{1} Contacts", @contacts.length))
        ui.draw_footer(bg, _INTL("[C] Hail Contact   [Q] Controls & Shortcuts   [X] Back"))

        fg = @sprites["fg"].bitmap
        fg.clear
        pbSetSmallFont(fg)

        # Left list (186px wide)
        ui.draw_box(fg, 10, 44, 186, 304, ui::PANEL_BG, ui::GOLD_DIM)
        @contacts.each_with_index do |c, i|
          y = 52 + (i * 40)
          active = (i == @index)
          if active
            fg.fill_rect(16, y, 174, 36, ui::ROW_SEL_BG)
            fg.fill_rect(16, y, 4, 36, ui::GOLD)
          end
          Prismfall::InternalUI.font(fg, 16)
          pbDrawTextPositions(fg, [[c[:name], 26, y + 4, :left, active ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW]])
          Prismfall::InternalUI.font(fg, 13)
          role = c[:role].split("·").first.to_s.strip
          role = role.split(" & ").first if fg.text_size(role).width > 170          # the pane ends there; the whole of it is on the right
          pbDrawTextPositions(fg, [[role, 26, y + 20, :left, ui::TEXT_MUTED, ui::SHADOW]])
        end

        # Right transmission panel (296px wide)
        sel = @contacts[@index]
        ui.draw_box(fg, 204, 44, 298, 304, ui::PANEL_BG, ui::BORDER_SUB)
        fg.fill_rect(206, 46, 294, 3, ui::CYAN)
        if sel
          Prismfall::InternalUI.font(fg, 19)
          pbDrawTextPositions(fg, [[sel[:name], 218, 56, :left, ui::GOLD, ui::SHADOW]])
          Prismfall::InternalUI.font(fg, 14)
          pbDrawTextPositions(fg, [[sel[:role], 218, 78, :left, ui::CYAN, ui::SHADOW]])
          fg.fill_rect(218, 99, 270, 1, ui::BORDER_SUB)

          if @called == sel[:id]
            msg = Prismfall::PrismNav.contact_message(sel)
            Prismfall::InternalUI.font(fg, 16)
            ui.wrap_lines(fg, msg, 270, 9).each_with_index do |ln, k|
              pbDrawTextPositions(fg, [[ln, 218, 112 + (k * 20), :left, ui::TEXT_WHITE, ui::SHADOW]])
            end
          else
            Prismfall::InternalUI.font(fg, 16)
            pbDrawTextPositions(fg, [
              [_INTL("Signal steady."), 218, 124, :left, ui::GREEN, ui::SHADOW],
              [_INTL("Press [C / Enter] to open a line."), 218, 148, :left, ui::TEXT_MUTED, ui::SHADOW]
            ])
          end
        end
      end

      def pbUpdate
        pbUpdateSpriteHash(@sprites)
      end

      def pbMain
        loop do
          Graphics.update
          Input.update
          pbUpdate
          if Input.trigger?(Input::BACK)
            pbPlayCloseMenuSE
            break
          elsif Input.trigger?(Input::AUX1) && defined?(Prismfall::ControlsScene)
            pbPlayDecisionSE
            Prismfall::ControlsScene.open
            draw_all
          elsif Input.trigger?(Input::USE) && @contacts[@index]
            pbPlayDecisionSE
            @called = @contacts[@index][:id]
            draw_all
          elsif @contacts.length > 1
            old = @index
            @index = (@index - 1) % @contacts.length if Input.repeat?(Input::UP)
            @index = (@index + 1) % @contacts.length if Input.repeat?(Input::DOWN)
            if @index != old
              pbPlayCursorSE
              draw_all
            end
          end
        end
      end

      def pbEndScene
        pbFadeOutAndHide(@sprites) { pbUpdate }
        pbDisposeSpriteHash(@sprites)
        @viewport.dispose
      end
    end
  end
end

#===============================================================================
# Upgrade PokemonPokegear_Scene to Midnight-Glass PrismNav Hub (100% compatible)
#===============================================================================
if defined?(PokemonPokegear_Scene)
  class PokemonPokegear_Scene
    COLS = 2

    def pbUpdate
      pbUpdateSpriteHash(@sprites)
    end

    def pbStartScene(commands)
      @commands = commands || []
      @index = 0
      @ui = Prismfall::InternalUI
      @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @viewport.z = 99999
      @sprites = {}
      @sprites["bg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
      @sprites["fg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
      @sprites["fg"].z = 10
      draw_hub
      pbFadeInAndShow(@sprites) { pbUpdate }
    end

    def draw_hub
      return if !@sprites || !@sprites["bg"] || @sprites["bg"].disposed?
      ui = @ui
      bg = @sprites["bg"].bitmap
      bg.clear
      ui.draw_backdrop(bg)
      map_name = ($game_map && $game_map.respond_to?(:name)) ? $game_map.name.to_s : "Velmora"
      map_name = "Velmora" if map_name.empty?
      badges   = ($player && $player.respond_to?(:badge_count)) ? $player.badge_count.to_i : 0
      ui.draw_header(bg, _INTL("PRISMNAV"), _INTL("{1} · {2} · {3}/18", map_name[0, 18], ui.clock_string, badges))
      ui.draw_footer(bg, _INTL("[Arrows] Select App   [C] Open   [Q] Controls   [X] Close"))

      fg = @sprites["fg"].bitmap
      fg.clear
      pbSetSmallFont(fg)

      card_w = 240
      card_h = 74
      gap_x  = 12
      gap_y  = 10
      sx = 10
      sy = 46

      @commands.each_with_index do |cmd, i|
        icon_key = cmd[0].to_s
        name     = cmd[1].to_s
        col = i % COLS
        row = i / COLS
        cx = sx + (col * (card_w + gap_x))
        cy = sy + (row * (card_h + gap_y))
        active = (i == @index)

        ui.draw_box(fg, cx, cy, card_w, card_h, active ? ui::ROW_SEL_BG : ui::CARD_BG, active ? ui::GOLD : ui::BORDER_SUB)
        fg.fill_rect(cx + 2, cy + 2, 4, card_h - 4, ui::GOLD) if active

        # Icon well
        ui.draw_box(fg, cx + 12, cy + 16, 40, 40, ui::HEADER_BG, active ? ui::GOLD_DIM : ui::BORDER_SUB)
        Prismfall::PrismNav.draw_app_icon(fg, icon_key, cx + 20, cy + 24, active)

        Prismfall::InternalUI.font(fg, 19)
        pbDrawTextPositions(fg, [[name, cx + 62, cy + 14, :left, active ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW]])
        Prismfall::InternalUI.font(fg, 14)
        sub = Prismfall::PrismNav.app_subtitle(icon_key)
        pbDrawTextPositions(fg, [[sub, cx + 62, cy + 40, :left, active ? ui::CYAN : ui::TEXT_MUTED, ui::SHADOW]])
      end

      # Bottom description banner (y = 298..352)
      ui.draw_box(fg, 10, 298, Graphics.width - 20, 52, ui::PANEL_BG, ui::GOLD_DIM)
      if @commands[@index]
        Prismfall::InternalUI.font(fg, 16)
        desc = Prismfall::PrismNav.app_description(@commands[@index][0])
        ui.wrap_lines(fg, desc, Graphics.width - 42, 2).each_with_index do |ln, k|
          pbDrawTextPositions(fg, [[ln, 22, 306 + (k * 18), :left, ui::TEXT_WHITE, ui::SHADOW]])
        end
      end
    end

    def pbScene
      draw_hub
      ret = -1
      loop do
        Graphics.update
        Input.update
        pbUpdate
        if Input.trigger?(Input::BACK)
          pbPlayCloseMenuSE
          break
        elsif Input.trigger?(Input::AUX1) && defined?(Prismfall::ControlsScene)
          pbPlayDecisionSE
          Prismfall::ControlsScene.open
          draw_hub
        elsif Input.trigger?(Input::USE) && !@commands.empty?
          pbPlayDecisionSE
          ret = @index
          break
        elsif @commands.length > 1
          old = @index
          if Input.repeat?(Input::LEFT)
            @index = (@index - 1) % @commands.length
          elsif Input.repeat?(Input::RIGHT)
            @index = (@index + 1) % @commands.length
          elsif Input.repeat?(Input::UP)
            @index = (@index - COLS >= 0) ? @index - COLS : @commands.length - 1
          elsif Input.repeat?(Input::DOWN)
            @index = (@index + COLS < @commands.length) ? @index + COLS : 0
          end
          if @index != old
            pbPlayCursorSE
            draw_hub
          end
        end
      end
      return ret
    end

    def pbEndScene
      pbFadeOutAndHide(@sprites) { pbUpdate }
      dispose
    end

    def dispose
      pbDisposeSpriteHash(@sprites) if @sprites
      @viewport.dispose if @viewport && !@viewport.disposed?
    end
  end
end

#===============================================================================
# Hook Tracker.menu so opening Tracker from Pause Menu launches Visual Radar!
#===============================================================================
if defined?(Prismfall::Tracker)
  module Prismfall
    module Tracker
      class << self
        alias __pf_nav_text_menu menu unless method_defined?(:__pf_nav_text_menu)
        def menu
          if defined?(Viewport) && defined?(BitmapSprite) && defined?(PokemonSpeciesIconSprite)
            pbFadeOutIn do
              scene = Prismfall::PrismNav::RadarScene.new
              scene.pbStartScene
              scene.pbMain
              scene.pbEndScene
            end
          else
            __pf_nav_text_menu
          end
        end
      end
    end
  end
end

#===============================================================================
# Register the 6 Live Velmora Apps on :pokegear_menu & rename Pause Menu entry
#===============================================================================
if defined?(MenuHandlers)
  # Cleanly remove stock bare :phone entry and replace :pokegear_menu with 6 Velmora apps
  MenuHandlers.remove(:pokegear_menu, :phone) if MenuHandlers.respond_to?(:remove)

  MenuHandlers.add(:pokegear_menu, :map, {
    "name"      => _INTL("Velmora Map"),
    "icon_name" => "map",
    "order"     => 10,
    "effect"    => proc { |menu|
      pbFadeOutIn do
        scene = PokemonRegionMap_Scene.new(-1, false)
        screen = PokemonRegionMapScreen.new(scene)
        ret = screen.pbStartScreen
        if ret
          $game_temp.fly_destination = ret
          menu.dispose
          next 99999
        end
      end
      next $game_temp.fly_destination
    }
  })

  MenuHandlers.add(:pokegear_menu, :radar, {
    "name"      => _INTL("Species Radar"),
    "icon_name" => "radar",
    "order"     => 20,
    "condition" => proc { next defined?(Prismfall::Tracker) && Prismfall::Tracker.available? },
    "effect"    => proc { |_menu|
      pbFadeOutIn do
        scene = Prismfall::PrismNav::RadarScene.new
        scene.pbStartScene
        scene.pbMain
        scene.pbEndScene
      end
      next false
    }
  })

  MenuHandlers.add(:pokegear_menu, :guilds, {
    "name"      => _INTL("Guild Licences"),
    "icon_name" => "guilds",
    "order"     => 30,
    "condition" => proc { next defined?(Prismfall::FieldHelp) },
    "effect"    => proc { |_menu|
      pbFadeOutIn do
        scene = Prismfall::PrismNav::GuildDirectoryScene.new
        scene.pbStartScene
        scene.pbMain
        scene.pbEndScene
      end
      next false
    }
  })

  MenuHandlers.add(:pokegear_menu, :monitor, {
    "name"      => _INTL("Field & World"),
    "icon_name" => "monitor",
    "order"     => 40,
    "effect"    => proc { |_menu|
      pbFadeOutIn do
        scene = Prismfall::PrismNav::WorldMonitorScene.new
        scene.pbStartScene
        scene.pbMain
        scene.pbEndScene
      end
      next false
    }
  })

  MenuHandlers.add(:pokegear_menu, :jukebox, {
    "name"      => _INTL("Velmora OST"),
    "icon_name" => "jukebox",
    "order"     => 50,
    "effect"    => proc { |_menu|
      pbFadeOutIn do
        scene = Prismfall::PrismNav::JukeboxScene.new
        scene.pbStartScene
        scene.pbMain
        scene.pbEndScene
      end
      next false
    }
  })

  MenuHandlers.add(:pokegear_menu, :comms, {
    "name"      => _INTL("Cast Comms"),
    "icon_name" => "comms",
    "order"     => 60,
    "effect"    => proc { |_menu|
      pbFadeOutIn do
        scene = Prismfall::PrismNav::CommsScene.new
        scene.pbStartScene
        scene.pbMain
        scene.pbEndScene
      end
      next false
    }
  })

  # Upgrade Pause Menu :pokegear label to "PrismNav" (exact Fly return contract!)
  MenuHandlers.add(:pause_menu, :pokegear, {
    "name"      => _INTL("PrismNav"),
    "order"     => 40,
    "condition" => proc { next $player && $player.has_pokegear },
    "effect"    => proc { |menu|
      pbPlayDecisionSE
      pbFadeOutIn do
        scene = PokemonPokegear_Scene.new
        screen = PokemonPokegearScreen.new(scene)
        screen.pbStartScreen
        ($game_temp.fly_destination) ? menu.pbEndScene : menu.pbRefresh
      end
      next pbFlyToNewLocation
    }
  })
end

# Add crisp custom PrismNav compass-diamond icon to Pause Menu drawer
if defined?(Prismfall::PauseMenuUI)
  module Prismfall
    module PauseMenuUI
      class << self
        alias __pf_nav_draw_cmd_icon draw_cmd_icon unless method_defined?(:__pf_nav_draw_cmd_icon)
        def draw_cmd_icon(bmp, name, x, y, active)
          if name.to_s.downcase.include?("prismnav")
            col = active ? GOLD : Color.new(168, 186, 210)
            hi  = active ? CYAN : Color.new(124, 144, 170)
            bmp.fill_rect(x + 2, y + 1, 8, 10, col)
            bmp.fill_rect(x + 3, y + 2, 6, 8, Color.new(14, 20, 30))
            bmp.fill_rect(x + 5, y + 3, 2, 6, hi)
            bmp.fill_rect(x + 4, y + 5, 4, 2, hi)
            bmp.fill_rect(x + 5, y + 5, 2, 2, active ? TEXT_WHITE : col)
          else
            __pf_nav_draw_cmd_icon(bmp, name, x, y, active)
          end
        end
      end
    end
  end
end
