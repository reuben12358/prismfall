#===============================================================================
# Prismfall Bosses - 135 The five legends in the new story (Claude, 2026-12-23)
#-------------------------------------------------------------------------------
# Kyogre, Groudon, Giratina, Zekrom and Reshiram were written for the old story (Bosses 101, 102, 107, 108, 110), and
# the new one starts the same fights. Until now they still said the old story's lines in the middle of them: Sahar
# reading a wall she isn't standing at, the scar under your collar, your shard, the Engine's cables. On a new-story
# save (S195) they say what is in front of the player instead, and Groudon is fought where it wakes, in the lava under
# Darkglass, not in the desert. Species, level, moves, bars and stats are the same fight.
#
# A definition here is laid over the old one, hash by hash; :on_defeat is replaced whole.
#===============================================================================
module Prismfall
  module Bosses
    NEW_STORY = {
      :KYOGRE_ISENMAR => {
        :breaks    => { 2 => { :messages => ["The lake ice groans and splits! All of Lake Rime surges behind {1}!"] } },
        :on_defeat => [{ :messages => ["{1} drew the freezing swell back with it, slipping beneath the black water..."], :result => :defeated }]
      },
      :GROUDON_UNDERSANDS => {
        :field     => :VOLCANIC,
        :intro     => ["The mine floor splits along the fault seam, and Groudon hauls itself up through the slag!"],
        :breaks    => { 1 => { :messages => ["{1} drives a heel into the bedrock! The gallery floor melts into running fire!"] },
                        2 => { :messages => ["The Stone Plate rings in the dark rock like a struck anvil!", "Fresh magma boils up around {1}'s shoulders!"] } },
        :on_defeat => [{ :messages => ["{1} lowers its crest into the cooling stone, and the rift seals shut over it..."], :result => :defeated }],
        :description => "Ch13 Darkglass Mine B1F (785): Groudon, woken by the drills"
      },
      :GIRATINA_DEPTHS => {
        :intro     => ["Every drip of water in the Depths stops mid-air...", "Giratina uncoils out of the split glass!"],
        :breaks    => { 1 => { :messages => ["{1} turns its head, and the whole cavern folds upside down around you!"] },
                        2 => { :messages => ["The mirror seam behind {1} shatters open!", "{1} drags its true form through from the far side of the glass!"] } },
        :on_defeat => [{ :messages => ["{1} folds its shadow-wings and goes still.", "Six red eyes hold your gaze for a long, silent moment."], :end_battle => 1, :result => :yielded }],
        :description => "Ch14 Giratina's Reverse Depths (806): Altered, then Origin on the last bar"
      },
      :ZEKROM_ENGINE => {
        :intro         => ["Zekrom tears straight through the foundry skylight! Every arc-lamp in Strade Works blows out in blinding white!"],
        :break_message => "The storm-coil around {1} snaps in a shower of blue sparks!",
        :on_break      => { :messages => ["{1} rips the live current straight out of the foundry walls!"] },
        :breaks        => { 2 => { :field_message => "The iron gantries buckle! Sparks and twisted girders rain across the foundry floor!" } },
        :on_defeat     => [{ :messages => ["The blue roar dies out of {1}'s turbine tail.", "With one heavy beat of its wings, it climbs back out through the broken sky!"],
                             :end_battle => 1, :result => :freed }],
        :description   => "Ch15 the Foundry Floor (403): Zekrom, drawn by the Iron Plate in the Crucible's core"
      },
      :RESHIRAM_WYRMREST => {
        :intro     => ["White fire sweeps across the carved stone of Wyrmscar...", "Reshiram descends through the blaze, eyes locked straight onto yours!"],
        :breaks    => { 1 => { :messages => ["The altar stone splits under the glare! {1}'s tail flares blinding white!"] },
                        2 => { :messages => ["{1} cries out, and the ridges of Wyrmspine answer in a single roaring echo!"] } },
        :on_defeat => [
          { :condition => proc { |_battle, _battler, _st| Prismfall::Tallies.ruin? },
            :messages  => ["{1}'s white flame gutters to grey smoke, turning away from you..."], :end_battle => 1, :result => :weighed },
          { :messages  => ["{1}'s white flame softens to hearthlight...", "It folds its wings and bows its crowned head toward you."], :end_battle => 1, :result => :weighed }
        ],
        :description => "Ch18 Wyrmscar Depths (865), the White-Flame altar"
      }
    }

    def self.new_story?
      return ($game_switches && $game_switches[195]) ? true : false      # S195 REBOOT_ACT1
    end

    # old: a definition; over: what the new story changes in it. Hashes are merged, everything else is replaced.
    def self.lay_over(old, over)
      return over if !old.is_a?(Hash) || !over.is_a?(Hash)
      return old.merge(over) { |_k, a, b| lay_over(a, b) }
    end

    class << self
      alias __pf_old_story_get get unless method_defined?(:__pf_old_story_get)
      def get(id)
        data = __pf_old_story_get(id)
        return data if !data || !NEW_STORY[id] || !new_story?
        @new_story_defs ||= {}
        kept = @new_story_defs[id]
        return kept[1] if kept && kept[0].equal?(data)            # the same definition as last time
        return (@new_story_defs[id] = [data, lay_over(data, NEW_STORY[id]).freeze])[1]
      end

      def [](id); return get(id); end
    end
  end
end
