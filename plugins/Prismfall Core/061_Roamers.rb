#===============================================================================
# Prismfall Core - 061 Roaming Pokemon (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-19: "i dont think we ever talked about new gift/event pokemon or even static pokemon roaming the
# game". The engine's roaming (Overworld_RoamingPokemon) was set to its sample list: Latias, Latios, Kyogre and Entei
# on switches 53-55 and Kanto's map numbers. Nothing turns those on, but one stray switch would have put a legendary
# on a random Prismfall map. The list is Prismfall's now.
#
# Four roamers, none legendary (no legendary is caught or gifted in the main story), one to an act, each on the roads
# of its own act at a level under that act's cap. A roamer starts roaming when its chapter is reached on a reboot
# save, pauses in a side story, and does what the engine's roamers do: moves to another of its maps whenever you
# change map, flees on its first turn, keeps the HP you took off it, and is gone for good once caught. Knock it out
# and it comes back after the next Warden (the engine's reset, called on a badge here).
#
#   Smeargle   28  from Chapter 3   Act I's southern roads (540, 541, 552, 560, 561, 566)
#   Absol      46  from Chapter 7   Act II's dunes and canyons (600, 601, 620, 621, 640, 641)
#   Froslass   63  from Chapter 10  Act III's sled road and glaciers (700, 701, 720, 721, 724, 726)
#   Zoroark    76  from Chapter 14  Act IV's ridges and drownings (780, 781, 800, 801, 820, 821)
#
# Switches 610-613 (free; design/FLAGS.md). Who first tells the player about each one (a rumour, a sighting) is
# Gemini's: gemini_recommends/REVIEW.md, 2026-12-19.
#===============================================================================
module Prismfall
  module Roamers
    # [species, level, switch, encounter type (1 = grass or cave), battle BGM, maps, from chapter]
    SLATE = [
      [:SMEARGLE, 28, 610, 1, nil, [540, 541, 552, 560, 561, 566], 3],
      [:ABSOL,    46, 611, 1, nil, [600, 601, 620, 621, 640, 641], 7],
      [:FROSLASS, 63, 612, 1, nil, [700, 701, 720, 721, 724, 726], 10],
      [:ZOROARK,  76, 613, 1, nil, [780, 781, 800, 801, 820, 821], 14]
    ].freeze

    # every map leads to every other of its set
    def self.areas(maps)
      return maps.each_with_object({}) { |m, h| h[m] = maps - [m] }
    end

    def self.engine_list
      return SLATE.map { |sp, lv, sw, enc, bgm, maps, _ch| [sp, lv, sw, enc, bgm, areas(maps)] }
    end

    # Turns each roamer's switch on or off for where the story is.
    def self.update
      return if !$game_switches || !$game_variables
      reboot = $game_switches[195]
      ch = $game_variables[102].to_i
      side = $game_variables[119].to_i != 0
      changed = false
      SLATE.each do |_sp, _lv, sw, _enc, _bgm, _maps, from|
        on = reboot && !side && ch >= from
        next if $game_switches[sw] == on
        $game_switches[sw] = on
        changed = true
      end
      $game_map.need_refresh = true if changed && $game_map
    end
  end
end

Settings::ROAMING_SPECIES.replace(Prismfall::Roamers.engine_list)

EventHandlers.add(:on_enter_map, :prismfall_roamers, proc { |_old| Prismfall::Roamers.update })
EventHandlers.add(:on_player_step_taken, :prismfall_roamers, proc { Prismfall::Roamers.update })

# A roamer knocked out (not caught) comes back after the next badge (Core 003 triggers this on every badge).
EventHandlers.add(:prismfall_badge_awarded, :prismfall_roamers, proc { |_n| pbResetAllRoamers })
