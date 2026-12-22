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

# A card's spot is often on the map only while its card is taken ("Condition: quest_step(:PG_LAKES) == :lakes"). When the
# episode wants that spot, its page counts as active too.
module Prismfall
  module Trials
    module PageConditions
      TALK_KEY = /pf_trial_talk\(:([A-Z_0-9]+)\)/
      @talk_keys = {}

      class << self
        def talk_key(page)
          id = page.object_id
          return @talk_keys[id] if @talk_keys.has_key?(id)
          cmd = (page.list || []).find { |c| [355, 655].include?(c.code) && c.parameters[0].to_s =~ TALK_KEY }
          return @talk_keys[id] = cmd ? cmd.parameters[0].to_s[TALK_KEY, 1].to_sym : nil
        end

        alias_method :pf_gh_passes?, :passes?
        def passes?(page)
          return true if pf_gh_passes?(page)
          key = talk_key(page)
          return key && Prismfall::GlassHorizon.spot(key) ? true : false
        end
      end
    end
  end
end if defined?(Prismfall::Trials::PageConditions)
