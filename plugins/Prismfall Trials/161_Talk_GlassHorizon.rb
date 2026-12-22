#===============================================================================
# Prismfall Trials - 161 The post-game's episodes at the spots the maps already have (Claude, 2026-12-22)
# After every TALK file: the Registry cards' spots (pf_trial_talk) play the Glass Horizon's section first, when it is
# that section's turn (Trials 147: LEGEND_SPOTS, HOSTS). Otherwise the card's own scene, as before.
#===============================================================================
module Prismfall
  module Trials
    if respond_to?(:talk)
      class << self
        if !method_defined?(:pf_gh_talk)
          alias_method :pf_gh_talk, :talk
          alias_method :pf_gh_talk_ready?, :talk_ready?
          def talk(key)
            return true if Prismfall::GlassHorizon.play_spot(key.to_sym)
            return pf_gh_talk(key)
          end

          def talk_ready?(key)
            return true if Prismfall::GlassHorizon.spot(key.to_sym)
            return pf_gh_talk_ready?(key)
          end
        end
      end
    end
  end
end
