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
        :breaks    => { 2 => { :messages => ["The whole of Lake Rime is rising around {1}!"] } },
        :on_defeat => [{ :messages => ["{1} sank back beneath the waves..."], :result => :defeated }]
      },
      :GROUDON_UNDERSANDS => {
        :field     => :VOLCANIC,
        :intro     => ["The vault floor split open, and Groudon climbed out of it!"],
        :breaks    => { 1 => { :messages => ["{1} stamps, and the rock under the vault runs like water!"] },
                        2 => { :messages => ["The Stone Plate is ringing in the wall!", "The molten rock rises to meet {1}!"] } },
        :on_defeat => [{ :messages => ["{1} sank back into the rock, and the rock closed over it..."], :result => :defeated }],
        :description => "Ch13 Darkglass Mine B1F (785): Groudon, woken by the drills"
      },
      :GIRATINA_DEPTHS => {
        :intro     => ["Every sound in the Depths stops at once...", "Giratina came up out of the rift!"],
        :breaks    => { 1 => { :messages => ["{1} turns, and the Depths turn over with it!"] },
                        2 => { :messages => ["The rift behind {1} gives way completely!", "{1} pulls its true shape through from the other side!"] } },
        :on_defeat => [{ :messages => ["{1} stopped fighting.", "It looks at you for a long time."], :end_battle => 1, :result => :yielded }],
        :description => "Ch14 Giratina's Reverse Depths (806): Altered, then Origin on the last bar"
      },
      :ZEKROM_ENGINE => {
        :intro         => ["Zekrom came down through the foundry roof, and every lamp in Strade Works went white!"],
        :break_message => "The charge around {1} burst!",
        :on_break      => { :messages => ["{1} drags the lightning back in out of the wires!"] },
        :breaks        => { 2 => { :field_message => "The furnaces tore loose! The foundry floor collapsed into scrap!" } },
        :on_defeat     => [{ :messages => ["The storm went out of {1}'s tail.", "It beat its wings once, and went back up through the roof!"],
                             :end_battle => 1, :result => :freed }],
        :description   => "Ch15 the Foundry Floor (403): Zekrom, drawn by the Iron Plate in the Crucible's core"
      },
      :RESHIRAM_WYRMREST => {
        :intro     => ["White fire runs the length of the altar...", "Reshiram came down out of it, looking straight at you!"],
        :breaks    => { 1 => { :messages => ["The altar stone cracks in the heat! {1}'s fire burns white!"] },
                        2 => { :messages => ["{1} roars, and all of Wyrmspine roars it back!"] } },
        :on_defeat => [
          { :condition => proc { |_battle, _battler, _st| Prismfall::Tallies.ruin? },
            :messages  => ["{1}'s white fire gutters out..."], :end_battle => 1, :result => :weighed },
          { :messages  => ["{1}'s white fire gentles...", "It folds its wings, and lowers its head."], :end_battle => 1, :result => :weighed }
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
