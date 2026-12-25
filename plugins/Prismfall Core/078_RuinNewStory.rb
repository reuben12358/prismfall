#===============================================================================
# Prismfall Core - 078 The Ruin route's gauntlets in the new story (Claude, 2026-12-22; design/RUIN_ROUTE.md)
#-------------------------------------------------------------------------------
# Choosing Ruin at the Veiled Throne turns on S193 and S194, which also woke everything the OLD story had hung on them:
# Aurelius on his throne, the Fault Splinter, Kestrel at the Gates, all from the first step of Chapter 13. On the new
# story:
#   OLD_EVENTS     what belongs to people who aren't in it stays off the map
#   FROM_CHAPTER   the Wardens' last stands stay (Core 038), each once its Warden's gym is behind you: the chapter it
#                  opens in. RG3 (Magnus and Nyx) is back too: Core 053 had retired it, because it stood in Chapter 15's way
#   BOUTS          the same bouts, without the old cast: a bout set to nil is left out, a Hash replaces parts of one
# A save on the old story plays them as it always did.
#===============================================================================
module Prismfall
  module Reboot
    OLD_RUIN_EVENTS = {
      483 => ["Ruin Ch20: Gilded King Mask Echo"],
      743 => ["Ruin Ch13: The Fault Splinter (Altered Act IV Gate)"],
      806 => ["Black Glass Pane (Ruin Door)"],
      826 => ["Ruin Ch17: Gilded King Aurelius & Drop the Mask (Act V Lock)"]
    }.freeze

    RUIN_FROM_CHAPTER = {
      [360, "Ruin Act IV: Cragholm Deep-Seam Collapse (Gauntlet 1)"]  => 14,
      [380, "Ruin Act IV: Gravenmoor Requiem Choir (Gauntlet 2)"]     => 15,
      [400, "Ruin Act IV: Zenith-Nadir Crossfire (Gauntlet 3)"]       => 17,
      [443, "Ruin Ch18: The Dying Fairy Tale (Gauntlet 4)"]           => 18,
      [926, "Ruin Ch19: Dry Tide Collision (Gauntlet 5)"]             => 19,
      [482, "Ruin Ch20: The Gate of Heroes (Gauntlet 6)"]             => 19
    }.freeze

    class << self
      alias pf_ruin_left_out? left_out? unless method_defined?(:pf_ruin_left_out?)
      def left_out?(map_id, name)
        return pf_ruin_left_out?(map_id, name) if !act1?
        from = RUIN_FROM_CHAPTER[[map_id, name.to_s]]
        return !Prismfall.ruin_route? || $game_variables[102] < from if from
        return true if (OLD_RUIN_EVENTS[map_id] || []).include?(name.to_s)
        return pf_ruin_left_out?(map_id, name)
      end
    end
  end

  module RuinGauntlets
    # gauntlet => { bout number (from 0) => nil (left out) or what changes }
    NEW_STORY_BOUTS = {
      :RG1_CRAGHOLM  => { 2 => { :pre => "\\pf[BASTIAN,angry,,Bastian Ore]Bastian: You locked my miners down here?! Over my dead steel!" },
                          3 => nil },                     # Groudon: already met in Darkglass Mine
      :RG3_CROSSFIRE => { 0 => { :label => "Bout 1/4: Directorate Strike Squad" }, 1 => nil,
                          2 => { :pre => "\\pf[MAGNUS,angry,,Magnus Volkov]Magnus: My foundry's cold, my street's dark, and you're still walking? Not past me!" } },
      :RG6_EIGHTEEN_GATES => { 3 => nil }                 # Kestrel
    }.freeze
    NEW_STORY_TEXT = {
      :RG1_CRAGHOLM  => { :clear => "Cragholm's seams fracture." },
      :RG3_CROSSFIRE => { :intro => "Cogsworth's hammers and Underveil's knives haven't agreed in thirty years. Tonight, they agree you don't walk out.",
                          :clear => "Cogsworth's grid bleeds black smoke into Underveil." }
    }.freeze

    # The gauntlet as this save's story tells it.
    def self.for_story(id)
      g = GAUNTLETS[id]
      return g if !g || !Prismfall::Reboot.act1?
      changes = NEW_STORY_BOUTS[id] || {}
      bouts = g[:bouts].each_with_index.map { |b, i| changes.key?(i) ? (changes[i] && b.merge(changes[i])) : b }.compact
      bouts = bouts.each_with_index.map do |b, i|
        b.merge(:label => b[:label].to_s.sub(%r{\d+/\d+}, "#{i + 1}/#{bouts.length}"))
      end
      return g.merge(NEW_STORY_TEXT[id] || {}).merge(:bouts => bouts)
    end
  end
end
