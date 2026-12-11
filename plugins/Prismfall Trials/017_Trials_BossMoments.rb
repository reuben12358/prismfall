#===============================================================================
# Prismfall Trials - signature moments for the optional event bosses (design/BOSS_AUDIT.md)
#
# Reuben, 2026-12-11: "look for necessary boss fights and optional boss fights and find ways to creatively buff them".
# The event bosses' bar breaks only raised a stat. Each now does something that belongs to that Pokemon and that
# place, through Prismfall Bosses' break effects (:weather, :item, :learn, :ability) or one of these procs
# (|battle, boss, state|, run when the bar breaks; they say what happens and change nothing else).
# Casual fights these bosses with one bar, so it never sees a break.
#===============================================================================
module Prismfall
  module Trials
    module BossMoments
      def self.say(battle, msg, *args)
        battle.pbDisplay(_INTL(msg, *args))
      end

      # Silkthief (Spidops): strings the stolen silk across the player's path.
      WEB = proc { |battle, boss, _st|
        side = boss.pbOpposingSide
        next false if side.effects[PBEffects::StickyWeb]
        next false if defined?(Prismfall::Relics) && Prismfall::Relics.web_blocked?(battle, boss)
        side.effects[PBEffects::StickyWeb] = true
        Prismfall::Trials::BossMoments.say(battle, "{1} strings the stolen silk across the path! A sticky web lies beneath {2}'s feet!",
                                           boss.pbThis, boss.pbOpposingTeam(true))
        true
      }

      # Postmaster (Bombirdier, Rocky Payload): drops its payload over the player's side of the ledge.
      ROCKS = proc { |battle, boss, _st|
        side = boss.pbOpposingSide
        next false if side.effects[PBEffects::StealthRock]
        side.effects[PBEffects::StealthRock] = true
        Prismfall::Trials::BossMoments.say(battle, "{1} lets its payload fall! Sharp stones scatter around {2}!",
                                           boss.pbThis, boss.pbOpposingTeam(true))
        true
      }

      # Old Pincer (Pinsir, the great sap tree): shakes the tree; sticky sap slows everyone it fights.
      SAP = proc { |battle, boss, _st|
        Prismfall::Trials::BossMoments.say(battle, "{1} wrenches the sap tree! Sticky sap rains down on {2}!",
                                           boss.pbThis, boss.pbOpposingTeam(true))
        boss.allOpposing.each do |b|
          next if !b.pbCanLowerStatStage?(:SPEED, boss)
          b.pbLowerStatStage(:SPEED, 1, boss)
        end
        true
      }

      # Legate Kosk's Haxorus: the legion beats its shields; the axes find their edge (Focus Energy).
      WHETSTONE = proc { |battle, boss, _st|
        next false if boss.effects[PBEffects::FocusEnergy] >= 2
        boss.effects[PBEffects::FocusEnergy] = 2
        Prismfall::Trials::BossMoments.say(battle, "The legionnaires beat their shields! {1}'s axes are honed to a killing edge!",
                                           boss.pbThis)
        true
      }
    end
  end
end
