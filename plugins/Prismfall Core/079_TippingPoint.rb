#===============================================================================
# Prismfall Core - 079 The tipping point (Claude, 2026-12-22; design/RUIN_OUTLINE.md)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-22: "ruin route currently feels like a 'rogue decision' in the 'spur of the moment' / I kinda want this
# to be a culmination of bad decisions that eventually cross a tipping point / it kinda feels like ur doing ruin on ur
# own accord with no external help/influence/assistance".
#
# Vex makes five offers between Chapters 5 and 11. Each pays far better than anything on the road at that point, each is
# easy to explain to yourself, and the game never says it was wrong: somebody you hurt is standing in the next chapter,
# and they don't know it was you. The offers and a few of the story's own choices add up to a weight nobody is shown. At
# the Veiled Throne (Ch12) Vex reads it back to you. Over TIP, he can offer you the Plate. Under it, you never learn there
# was anything to take. Harlan can be saved either way: the last step is always the player's.
#
# Nothing here reads the player's Pokemon (his rule of the same evening: the story never knows which ones you use).
# Scenes: mapgen/layouts/story_zzz_tipping_point.py. Test: tools/harness/run_tipping_point.rb.
#===============================================================================
module Prismfall
  module Tipping
    TIP = 8
    FAVOUR = 2          # what each of Vex's weighs
    # choice key => what he pays (money, items). Every one of these is normally a long way further on.
    OFFERS = {
      :vex_lumen      => { :chapter => 5,  :money => 30_000, :items => [[:LEFTOVERS, 1]] },
      :vex_mirefen    => { :chapter => 6,  :money => 0,      :items => [[:FULLRESTORE, 5], [:MAXREVIVE, 3], [:ASSAULTVEST, 1]] },
      :vex_cindervault => { :chapter => 7, :money => 50_000, :items => [[:CHOICEBAND, 1]] },
      :vex_verdance   => { :chapter => 9,  :money => 0,      :items => [[:LIFEORB, 1], [:ABILITYCAPSULE, 1]] },
      :vex_skyreach   => { :chapter => 11, :money => 0,      :items => [[:CHOICESCARF, 1], [:GOLDBOTTLECAP, 1]] }
    }.freeze
    # The story's own choices that weigh too: [key, value] => weight.
    STORY = {
      [:ch4_lumen_split, :rush_vault]  => 1,    # you left the square, and Reid stood in it alone
      [:ch8_reids_bridge, :let_cross]  => 2,    # you let him walk over to them
      [:ch8_reids_bridge, :cover]      => 1,    # you lied to Tessa about it
      [:ch10_standoff, :hollis]        => 1     # you helped the Mandate through a border
    }.freeze

    module_function

    def took?(key); return Prismfall::Choices.get(key) == :took; end
    def asked?(key); return !Prismfall::Choices.get(key).nil?; end
    def count; return OFFERS.keys.count { |k| took?(k) }; end

    def weight
      return count * FAVOUR + STORY.sum { |(k, v), w| Prismfall::Choices.get(k) == v ? w : 0 }
    end

    def tipped?; return weight >= TIP; end

    # An event calls these. The pay comes with the yes.
    def take(key)
      o = OFFERS[key]
      raise ArgumentError, "No offer #{key.inspect}" if !o
      return false if asked?(key)
      pf_choose(key, :took)
      if o[:money] > 0
        $player.money += o[:money]
        pbMessage(_INTL("\\me[Item get]You got ${1}!", o[:money].to_s_formatted))
      end
      o[:items].each { |it, n| pbReceiveItem(it, n) }
      return true
    end

    def leave(key)
      return false if asked?(key)
      pf_choose(key, :left)
      return true
    end
  end
end

Prismfall::Narrative::CHOICES.merge!({
  :vex_lumen       => { :values => [:took, :left], :once => true, :description => "Ch5: the drawer in Lumen's open vault (Vex)" },
  :vex_mirefen     => { :values => [:took, :left], :once => true, :description => "Ch6: ten minutes at the infirmary's back door (Vex)" },
  :vex_cindervault => { :values => [:took, :left], :once => true, :description => "Ch7: walk somewhere else tonight (Vex)" },
  :vex_verdance    => { :values => [:took, :left], :once => true, :description => "Ch9: six numbers that belong to a boy who waters ferns (Vex)" },
  :vex_skyreach    => { :values => [:took, :left], :once => true, :description => "Ch11: a name (Vex)" }
}) if defined?(Prismfall::Narrative::CHOICES)
