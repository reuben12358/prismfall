#===============================================================================
# Prismfall Core - 073 Velmora Guild Field Help: Casting, Stations & Voice
# (Gemini, 2026-12-22)
#-------------------------------------------------------------------------------
# Loaded after 068_FieldHelp.rb (Claude's Field Help engine).
# Implements Gemini's deliverables from design/FIELD_HELP.md & REVIEW 24:
#   1. Casts and names all 9 Velmoran working-guild Pokémon in PARTNERS
#      (preserves :SCYTHER on :CUT and "The ..." naming for run_items.rb).
#   2. Adds voiced early-chapter hire-station menus wrapping Claude's
#      pf_field_hire_ride / pf_field_hire_flight helpers:
#        - pf_guild_ferry_station(hub_id)   (Ferrow / Saltmere / Ebbmouth / Mirefen)
#        - pf_guild_roost_station(town, fee) (Briarwick / Saltmere / Lumen / Duneholt / Ironreach)
#        - pf_guild_licence_ledger           (shows all 9 guilds & live licence status)
#   3. Speaks an in-character guild-licence callout the first time the player
#      receives the 4 story-layer-owned machines (HM01, TM70, HM02, TM100) so
#      all 9 guilds explain that holding their machine + badge summons their
#      working Pokémon without needing a party move slot.
#
# Style & harness contract:
#   - Zero em-dashes in runtime strings (bitmap font renders '--')
#   - Zero edits to 068_FieldHelp.rb; 100% compatible with tools/harness/run_items.rb
#===============================================================================

return unless defined?(Prismfall::FieldHelp)

module Prismfall
  module FieldHelp
    # Replace placeholder PARTNERS from 068_FieldHelp.rb with Velmora-cast guilds.
    # Keeps 9 entries, valid Gen 1-9 species, :SCYTHER on :CUT, and "The ..." callouts.
    VELMORA_PARTNERS = {
      :CUT => {
        :licence => [:HM01],
        :guild   => "Briarwick Timber-Cutters",
        :species => :SCYTHER,
        :level   => 30,
        :calls   => "The Timber-Cutters' Scyther",
        :home    => "Briarwick",
        :label   => "Cut"
      },
      :ROCKSMASH => {
        :licence => [:TM98],
        :guild   => "Brinecut Salt-Miners",
        :species => :EXCADRILL,
        :level   => 30,
        :calls   => "The Salt-Miners' Excadrill",
        :home    => "Brinecut Mine",
        :label   => "Rock Smash"
      },
      :FLASH => {
        :licence => [:TM70],
        :guild   => "Lumen Lamplighters",
        :species => :CHANDELURE,
        :level   => 38,
        :calls   => "The Lamplighters' Chandelure",
        :home    => "Lumen City",
        :label   => "Flash"
      },
      :STRENGTH => {
        :licence => [:HM04],
        :guild   => "Duneholt Sand-Excavators",
        :species => :GOLURK,
        :level   => 45,
        :calls   => "The Sand-Excavators' Golurk",
        :home    => "Duneholt",
        :label   => "Strength"
      },
      :SURF => {
        :licence => [:HM03],
        :guild   => "Mirefen Bog-Ferrymen",
        :species => :LAPRAS,
        :level   => 48,
        :calls   => "The Bog-Ferrymen's Lapras",
        :home    => "Mirefen",
        :label   => "Surf"
      },
      :FLY => {
        :licence => [:HM02],
        :guild   => "Gale Post Sky-Couriers",
        :species => :CORVIKNIGHT,
        :level   => 55,
        :calls   => "The Sky-Couriers' Corviknight",
        :home    => "Ironreach & Skyreach",
        :label   => "Fly"
      },
      :ROCKCLIMB => {
        :licence => [:TM100],
        :guild   => "Rimeholt Ice-Climbers",
        :species => :MAMOSWINE,
        :level   => 60,
        :calls   => "The Ice-Climbers' Mamoswine",
        :home    => "Rimeholt",
        :label   => "Rock Climb"
      },
      :WATERFALL => {
        :licence => [:HM05],
        :guild   => "Skyreach Cascade-Guides",
        :species => :MILOTIC,
        :level   => 65,
        :calls   => "The Cascade-Guides' Milotic",
        :home    => "Skyreach",
        :label   => "Waterfall"
      },
      :DIVE => {
        :licence => [:HM06],
        :guild   => "Cogsworth Bathysphere Works",
        :species => :DHELMISE,
        :level   => 78,
        :calls   => "The Bathysphere's Dhelmise",
        :home    => "Cogsworth",
        :label   => "Dive"
      }
    }.each_value(&:freeze).freeze

    remove_const(:PARTNERS) if const_defined?(:PARTNERS, false)
    const_set(:PARTNERS, VELMORA_PARTNERS)

    #---------------------------------------------------------------------------
    # Coastal Ferry Network (early-chapter paid Lapras rides before Surf)
    # Each destination unlocks only once the player has reached that town/badge
    # so ferries save backtracking without sequence-breaking any chapter gate.
    #---------------------------------------------------------------------------
    FERRY_PORTS = {
      :FERROW => {
        :name      => "Ferrow's Landing",
        :map       => 100,
        :x         => 34,
        :y         => 45,
        :dir       => 2,
        :min_badge => 0,
        :seen_maps => [100],
        :routes    => [
          { :to => :SALTMERE, :price => 150 },
          { :to => :EBBMOUTH, :price => 200 },
          { :to => :MIREFEN,  :price => 300 }
        ]
      },
      :SALTMERE => {
        :name      => "Saltmere Harbour",
        :map       => 146,
        :x         => 81,
        :y         => 40,
        :dir       => 4,
        :min_badge => 1,
        :seen_maps => [140, 146],
        :routes    => [
          { :to => :FERROW,   :price => 150 },
          { :to => :EBBMOUTH, :price => 200 },
          { :to => :MIREFEN,  :price => 250 }
        ]
      },
      :EBBMOUTH => {
        :name      => "Ebbmouth Quay",
        :map       => 160,
        :x         => 27,
        :y         => 43,
        :dir       => 2,
        :min_badge => 2,
        :seen_maps => [160],
        :routes    => [
          { :to => :FERROW,   :price => 200 },
          { :to => :SALTMERE, :price => 200 },
          { :to => :MIREFEN,  :price => 250 }
        ]
      },
      :MIREFEN => {
        :name      => "Mirefen Marsh Pier",
        :map       => 220,
        :x         => 12,
        :y         => 36,
        :dir       => 2,
        :min_badge => 5,
        :seen_maps => [220],
        :routes    => [
          { :to => :EBBMOUTH, :price => 250 },
          { :to => :SALTMERE, :price => 250 },
          { :to => :FERROW,   :price => 300 }
        ]
      }
    }.freeze

    # In-character guild licence explanations for the 4 story-layer-owned givers
    # (the other 5 givers speak their guild line directly inside their map events).
    STORY_GIVER_CALLOUTS = {
      :HM01  => {
        :move  => :CUT,
        :lines => [
          "Cutter: Keep HM01 with Tamsin's badge and our Scyther answers at any dead sapling.",
          "Cutter: No move slot needed. Just walk up and give the sign."
        ]
      },
      :TM70  => {
        :move  => :FLASH,
        :lines => [
          "Rook: Keep TM70 with my Arclight Badge and Lumen's Chandelure lights dark caves on entry.",
          "Rook: Zero move slots burned. Saves your eyes too."
        ]
      },
      :HM02  => {
        :move  => :FLY,
        :lines => [
          "Odessa: That HM02 doubles as a Gale Post licence. Once you hold eight badges,",
          "Odessa: our Corviknight picks you up straight from your Town Map, free of charge."
        ]
      },
      :TM100 => {
        :move  => :ROCKCLIMB,
        :lines => [
          "Ice-Climber Halvor: Carry TM100 with Anja's badge and our Mamoswine hauls you up cliffs.",
          "Ice-Climber Halvor: No move slot required. Just keep your footing."
        ]
      }
    }.freeze

    class << self
      # A port opens once the player has got there on their own feet. Not by badge count: with Badge 5 the ferry
      # would otherwise land them in Mirefen before Chapter 6's road, and with Badge 2 in Ebbmouth (Claude, REVIEW 26).
      def port_unlocked?(port_id)
        port = FERRY_PORTS[port_id]
        return false if !port
        return true if port[:min_badge] <= 0
        visited = $PokemonGlobal ? $PokemonGlobal.visitedMaps : nil
        return !!(visited && port[:seen_maps].any? { |mid| visited[mid] })
      end

      def licence_status_line(move)
        pt = PARTNERS[move]
        return nil if !pt
        req = badge_for(move)
        state = if can_call?(move)
                  "ACTIVE"
                elsif licence?(move)
                  "Needs #{req} Badges"
                else
                  "Unlicensed"
                end
        return _INTL("{1}: {2} [{3}]", pt[:label] || move.to_s, pt[:calls], state)
      end

      def show_licence_ledger
        active_count = PARTNERS.keys.count { |m| can_call?(m) }
        pbMessage(_INTL("Velmora Field Guild Ledger ({1} of {2} licences active).",
                        active_count, PARTNERS.size))
        pbMessage(_INTL("Active licences summon each guild's working Pokémon with no move slot needed."))
        lines = PARTNERS.keys.map { |m| licence_status_line(m) }.compact
        lines.each_slice(3) do |chunk|
          pbMessage(chunk.join("\n"))
        end
        return active_count
      end

      def ferry_station(hub_id)
        hub = FERRY_PORTS[hub_id]
        return false if !hub
        if can_call?(:SURF)
          pbMessage(_INTL("Guild Ferryman: {1} Slip! You've got our Surf licence, so Lapras answers on any coast.",
                          hub[:name]))
          pbMessage(_INTL("Guild Ferryman: You're still welcome to charter a fast crossing here."))
        else
          pbMessage(_INTL("Guild Ferryman: Bog-Ferrymen charter slip at {1}. No Surf licence yet?",
                          hub[:name]))
          pbMessage(_INTL("Guild Ferryman: Our Lapras can ferry you to any port you've reached on foot."))
        end
        choices = []
        actions = []
        hub[:routes].each do |rt|
          dst = FERRY_PORTS[rt[:to]]
          next if !dst
          if port_unlocked?(rt[:to])
            choices << _INTL("{1} (${2})", dst[:name], rt[:price].to_s_formatted)
            actions << [:ride, rt, dst]
          end
        end
        choices << _INTL("Check Guild Licences")
        actions << [:ledger]
        choices << _INTL("Never mind")
        actions << [:cancel]
        if actions.none? { |a| a[0] == :ride }
          pbMessage(_INTL("Guild Ferryman: Reach Saltmere or Ebbmouth by road first, then our ferry opens direct runs."))
        end
        pick = pbMessage(_INTL("Guild Ferryman: Where are we bound?"), choices, choices.length)
        act = actions[pick]
        return false if !act || act[0] == :cancel
        if act[0] == :ledger
          show_licence_ledger
          return false
        end
        rt = act[1]
        dst = act[2]
        return pf_field_hire_ride(:SURF, rt[:price], dst[:map], dst[:x], dst[:y], dst[:dir])
      end

      def roost_station(town_name, price)
        if can_call?(:FLY)
          pbMessage(_INTL("Gale Post Courier: {1} Roost! You hold Odessa's Fly licence, so Corviknight answers free.",
                          town_name))
          cmd = pbMessage(_INTL("Gale Post Courier: Want to check your Guild Licence Ledger while you're here?"),
                          [_INTL("Check Guild Licences"), _INTL("All set")], 2)
          show_licence_ledger if cmd == 0
          return false
        end
        pbMessage(_INTL("Gale Post Courier: {1} Roost! No Fly licence yet? Corviknight flies for ${2}.",
                        town_name, price.to_s_formatted))
        cmd = pbMessage(_INTL("Gale Post Courier: Ready to charter a Corviknight to any visited town?"),
                        [_INTL("Charter Flight (${1})", price.to_s_formatted),
                         _INTL("Check Guild Licences"),
                         _INTL("Maybe later")], 3)
        if cmd == 0
          return pf_field_hire_flight(price)
        elsif cmd == 1
          show_licence_ledger
        end
        return false
      end

      def announce_story_licence_once(item_id)
        return if !item_id
        sym = item_id.to_sym rescue nil
        entry = STORY_GIVER_CALLOUTS[sym]
        return if !entry
        return if !$PokemonGlobal || !defined?(pbMessage)
        noted = ($PokemonGlobal.instance_variable_get(:@pf_guild_licence_noted) ||
                 $PokemonGlobal.instance_variable_set(:@pf_guild_licence_noted, {}))
        return if noted[entry[:move]]
        noted[entry[:move]] = true
        Array(entry[:lines] || entry[:line]).each { |ln| pbMessage(_INTL(ln)) }
      rescue StandardError
        nil
      end
    end
  end
end

#--- Map event wrappers for Gemini's Guild Hire Stations -----------------------
def pf_guild_ferry_station(hub_id)
  return Prismfall::FieldHelp.ferry_station(hub_id)
end

def pf_guild_roost_station(town_name, price = 250)
  return Prismfall::FieldHelp.roost_station(town_name, price)
end

def pf_guild_licence_ledger
  return Prismfall::FieldHelp.show_licence_ledger
end

#--- First-receipt guild callout for story-layer-owned machines ----------------
# Hooks pbReceiveItem (and pfm_item when present) without touching 068_FieldHelp
# or $bag.add (so headless run_items.rb stays 100% clean).
if (Object.private_method_defined?(:pbReceiveItem) || Object.method_defined?(:pbReceiveItem)) &&
   !Object.private_method_defined?(:pf_fhg_pbReceiveItem) && !Object.method_defined?(:pf_fhg_pbReceiveItem)
  Object.send(:alias_method, :pf_fhg_pbReceiveItem, :pbReceiveItem)
  Object.send(:define_method, :pbReceiveItem) do |item, *args|
    ret = pf_fhg_pbReceiveItem(item, *args)
    Prismfall::FieldHelp.announce_story_licence_once(item) if ret
    next ret
  end
  Object.send(:private, :pbReceiveItem)
end

if (Object.private_method_defined?(:pfm_item) || Object.method_defined?(:pfm_item)) &&
   !Object.private_method_defined?(:pf_fhg_pfm_item) && !Object.method_defined?(:pf_fhg_pfm_item)
  Object.send(:alias_method, :pf_fhg_pfm_item, :pfm_item)
  Object.send(:define_method, :pfm_item) do |item, *args|
    ret = pf_fhg_pfm_item(item, *args)
    Prismfall::FieldHelp.announce_story_licence_once(item) if ret
    next ret
  end
  Object.send(:private, :pfm_item)
end
