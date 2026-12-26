#===============================================================================
# Prismfall Core - 099 The ending you earned (Claude, 2026-12-27; v8, PF-54 step 2)
#-------------------------------------------------------------------------------
# Chapter 20 ended on a menu: the Open Sky or the Quiet Vigil, and the Seven Hearths if three things had gone one way in Acts I
# to III, which nothing ever told you. Twenty chapters, and then you picked one off a list. Reuben, 2026-12-23: "your choices are
# the reason for the outcome". So nobody asks any more. Who you have been since Saltmere (Core 085) says which it is:
#
#   :land    The Open Sky        v8's 1A: the Plates go back to the wild
#   :people  The Seven Hearths   v8's 1B: the towns carry the winter together
#   :sums    The Quiet Vigil     v8's 1C: you stand the watch with Harlan and Zygarde
#
# Two things change what you see inside whichever it is (v8's 1D and 1E, folded in by PF-54):
#   empty_ring?       nobody turned out for you in Chapter 16 and you got past it anyway (2.9% of stories)
#   door_open?        all three towns did, you never lied for Reid, and Astrid respects you (5.1%): the Eighteenth Door is there
#                     to be tried: send your partner up to clear the stands, and take the two of them alone (:ch20_door).
# and outer_autonomy (Core 052), which used to be the gate, is a detail now: at 3 or more the Plates part seven ways as they go.
#
# The scenes: mapgen/layouts/story_reboot_ch20.py. The cards and the Ledger: Core 053 and 059.
# Test: tools/harness/run_who_you_become.rb ("Chapter 20: the ending you earned"). Shares: tools/audit/endings_v7_audit.py.
#===============================================================================
module Prismfall
  module EarnedEnding
    BY_BELIEF = { :land => :open_sky, :people => :seven_hearths, :sums => :quiet_vigil }.freeze

    module_function

    # :open_sky, :seven_hearths or :quiet_vigil. A save that was never asked anything goes by what it did for the outer towns.
    def kind
      who = Prismfall::Beliefs.lead
      return BY_BELIEF[who] if who
      return many_hands? ? :seven_hearths : :open_sky
    end

    def many_hands?; return Prismfall::Tallies.outer_autonomy >= 3; end

    def empty_ring?; return !Prismfall::Tallies.ruin? && Prismfall::Tallies.turned_out.empty?; end

    def door_open?
      t = Prismfall::Tallies
      banner = (pfm?(:sq_bone_carters_banner_done) rescue false)              # pfm? is the Maps plugin's
      return !t.ruin? && t.turned_out.length == t::TURN_OUT.length && t.roman_clean? && t.astrid_respect?(banner)
    end
  end
end
