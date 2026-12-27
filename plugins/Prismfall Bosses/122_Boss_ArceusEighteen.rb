#===============================================================================
# Prismfall Bosses - 122 The Eighteen (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-19: "i want to introduce some sort of arceus boss fight where u fight 3 teams of 6 arceus forms
# each, all chosen to be balanced and cover each others weaknesses and with 1 break bar each".
#
# Where it sits: it IS the reboot's last fight (Chapter 20, the Altar Stage, after Orin). Seventeen Type Plates rise
# from the Crucible's pillars around Arceus, which has an eighteenth form of its own; so Arceus answers through every
# Plate, six at a time. It takes the place of :ARCEUS_FINALE there (Bosses 103), which is the old story's fight: its
# bars are the old Wardens' locks, opened by the old kneeling scene. design/THE_EIGHTEEN.md.
#
#   Arceus of the Tide      Electric, Water, Ice, Ground, Bug, Fairy
#   Arceus of the Eclipse   Steel, Poison, Flying, Ghost, Dark, Dragon
#   Arceus of the Dawn      Rock, Fire, Grass, Fighting, Psychic, and Arceus itself (Normal) last of all
#
# The split is the best of all 2,858,856 ways to make three teams of six types: in each team every weakness is
# resisted by somebody else on it. Teams: pbs/trainers.txt [ARCEUS_CHORUS,...] (Hard +100, Casual +200).
#
# Every one of the eighteen is a boss with ONE break bar (:ARCEUS_ASPECT: its HP in two bars, a hit stops at the
# break). When the bar breaks the Plate flares: status cured, stat drops cleared.
#
# The field is their own, the Altar Floor (Field Effects 150, 2026-12-27), on the stage that belongs to the team. Until then there was none:
# the Prism Arena would turn every Multitype Pokemon to the ascendant Plate's type after the first knockout, and the teams are
# built on their types.
#
#   Prismfall::Eighteen.battle   -> true when the third team falls (the event then gives the ending)
#
# Rules: the party is healed before each team. A loss ends the attempt without a blackout (the event can be started
# again); on Casual and Standard the next attempt starts at the team that won, on Hard at the Tide.
#===============================================================================
Prismfall::Bosses.register(:ARCEUS_ASPECT, {
  :bars            => 2,
  # One Arceus's worth of HP across the two bars (each bar is half), so "one break bar each" is a break, not a second
  # Arceus. Standard also strikes at x0.8: measured against the prepared team (30 fights a team) that is 7%, with
  # three or four of the six falling in a lost fight, which is where the game's hardest fights sit (the old Arceus
  # 13-47%, Voss 7-10%). At full HP and full strength it was 0 of 90 with one of six falling.
  :stat_mults      => { :CASUAL   => { :HP => 0.4, :ATTACK => 0.6, :SPECIAL_ATTACK => 0.6 },
                        :STANDARD => { :HP => 0.5, :ATTACK => 0.8, :SPECIAL_ATTACK => 0.8 },
                        :HARD     => { :HP => 0.5 } },
  :status_immunity => false,
  :can_run         => false,
  :vfx_theme       => :prism,
  :break_message   => "The Plate around {1} flared white!",
  :on_break        => { :messages => ["{1} draws on its Plate. It is whole again."],
                        :cure_status => :all, :reset_stats => :negative }
})

module Prismfall
  module Eighteen
    TRAINER = :ARCEUS_CHORUS
    TEAMS   = ["the Tide", "the Eclipse", "the Dawn"].freeze
    FLAG    = :rb_eighteen_team          # map flag on the Altar Stage: how many teams have fallen in this attempt

    def self.reached
      return 0 if Prismfall::Difficulty.respond_to?(:hard?) && Prismfall::Difficulty.hard?
      n = (pfm_get(FLAG) rescue 0).to_i
      return n.clamp(0, TEAMS.length - 1)
    end

    def self.remember(n)
      pfm_set(FLAG, n) rescue nil
    end

    # The whole fight. Returns true only when all three teams are beaten.
    def self.battle
      i = reached
      while i < TEAMS.length
        $player.heal_party
        EventHandlers.trigger(:prismfall_eighteen_team, i)      # staging between teams (lines, the Plates turning)
        setBattleRule("canLose")
        setBattleRule("noMoney") rescue nil
        # The ring's own floor, turned to this team (not the Prism Arena: that retypes Multitype, and their cover would be gone).
        setBattleRule("field", :ALTAR_FLOOR)
        setBattleRule("fieldStage", i + 1)
        # it's still the arena you're standing in, until the floor has a backdrop of its own
        EliteBattle.set(:nextBattleBack, PrismfallEBDX.environment_for(:PRISM_ARENA)) if defined?(PrismfallEBDX) && defined?(EliteBattle) && PrismfallEBDX.respond_to?(:environment_for)
        if TrainerBattle.start(TRAINER, TEAMS[i], 0)
          i += 1
          remember(i)
          next
        end
        # Lost: a game over (Core 058), with no warning. "Stand again" goes on from the team reached; on Hard there is
        # no standing again, and a reloaded save starts at the first team.
        remember(i)
        if defined?(Prismfall::FatalFights) && Prismfall::FatalFights.on?
          return false if !Prismfall::FatalFights.stand_again?(Prismfall::FatalFights::EIGHTEEN)
        else
          $player.heal_party
          return false
        end
      end
      remember(0)
      $player.heal_party
      return true
    end
  end
end

# Every Pokemon of an Arceus team is a boss with one break bar, on every difficulty.
EventHandlers.add(:on_trainer_load, :prismfall_eighteen_aspects,
  proc { |trainer|
    next if !trainer || trainer.trainer_type != Prismfall::Eighteen::TRAINER
    trainer.party.each do |pkmn|
      next if !pkmn || pkmn.egg? || pkmn.prismfall_boss_id
      Prismfall::Bosses.make_boss(pkmn, :ARCEUS_ASPECT)
    end
  }
)
