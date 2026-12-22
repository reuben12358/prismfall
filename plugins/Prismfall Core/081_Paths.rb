#===============================================================================
# Prismfall Core - 081 What you protect first (Claude, 2026-12-23; design/ROUTES.md)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-23: "the 3 non ruin endings all kinda seem the same..? / think about how the fate stay night series has 3
# distinct routes based on things u did throughout the story". And: "'ideal ending fights' where based on what story path u
# are, u SHOULD fight this person, but circumstances can lead to differences".
#
# The choices of Chapters 1 to 14 already ask one question over and over: what do you protect first, your friends, the
# Plates, or the towns? Prismfall::Paths.now is the answer so far. Nothing on screen ever says so. Today it gives each path
# its own natural Festival final (Core 082). The routes themselves, once they're written, turn on it too.
#===============================================================================
module Prismfall
  module Paths
    ALL = [:open_sky, :quiet_vigil, :seven_hearths].freeze      # friends, the Plates, the towns
    # choice => value => which way it leans, and how far
    LEANS = {
      :ch1_tide_stone     => { :turned_in => [:quiet_vigil, 1], :deal => [:seven_hearths, 1] },
      :ch4_lumen_split    => { :hold_square => [:open_sky, 2], :rush_vault => [:quiet_vigil, 1] },
      :ch6_mirefen_strike => { :strike => [:seven_hearths, 2], :convoy => [:quiet_vigil, 1], :third_road => [:open_sky, 1] },
      :ch8_reids_bridge   => { :turn_in => [:quiet_vigil, 1], :cover => [:open_sky, 3], :let_cross => [:open_sky, 1] },
      :ch9_siege          => { :vault => [:quiet_vigil, 2], :gates => [:seven_hearths, 1] },
      :ch10_standoff      => { :astrid => [:seven_hearths, 2], :hollis => [:quiet_vigil, 1], :mediate => [:open_sky, 2] },
      :ch10_mila_split    => { :stop_solis => [:quiet_vigil, 2], :save_frostwick => [:seven_hearths, 2], :reid_returns => [:open_sky, 2] }
    }.freeze
    ORDER = LEANS.keys.freeze     # a tie goes to the later choice

    module_function

    def scores
      ret = ALL.to_h { |p| [p, 0] }
      LEANS.each { |key, vals| (path, n = vals[Prismfall::Choices.get(key)]) && ret[path] += n }
      ret[:seven_hearths] += 1 if defined?(pfm?) && pfm?(:sq_bone_carters_banner_done)      # Ch14, the White Banner
      return ret
    end

    def now
      s = scores
      last = ALL.to_h { |p| [p, -1] }
      ORDER.each_with_index { |key, i| (path, _n = LEANS[key][Prismfall::Choices.get(key)]) && last[path] = i }
      return ALL.max_by { |p| [s[p], last[p], -ALL.index(p)] }
    end
  end
end
