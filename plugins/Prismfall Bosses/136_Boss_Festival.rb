#===============================================================================
# Prismfall Bosses - 136 The Festival's aces (Claude, 2026-12-23; Core 082, design/FESTIVAL_WEB.md)
#-------------------------------------------------------------------------------
# Whoever the web sends has their ace shielded, as the rivals' always were at the Festival (126): two bars, and three in the
# final (four on Hard). Harlan keeps his own (126). Not on Casual, as everywhere. A rival's match is fought in three stages
# (123): the shield goes on once, on the whole team, before it's split, so only the real ace has it.
#===============================================================================
Prismfall::Bosses.register(:FESTIVAL_ACE, {
  :bars          => 2,
  :break_message => "{1}'s shield shattered!",
  :on_break      => { :messages => ["{1} won't go down yet!"], :cure_status => true, :reset_stats => :negative,
                      :proc => Prismfall::Bosses::StoryAces::RISE }
})
Prismfall::Bosses.register(:FESTIVAL_FINAL, {
  :bars          => { :HARD => 4, :default => 3 },
  :break_message => "{1}'s shield shattered!",
  :on_break      => { :messages => ["The whole arena is on its feet!"], :cure_status => true, :reset_stats => :negative,
                      :proc => Prismfall::Bosses::StoryAces::RISE }
})

module Prismfall
  module Bosses
    class << self
      alias_method :pf_festival_apply_trainer_rules, :apply_trainer_rules unless method_defined?(:pf_festival_apply_trainer_rules)

      def apply_trainer_rules(trainer)
        n = Prismfall::FestivalWeb.fighting
        if n && trainer && trainer.respond_to?(:party) && !Prismfall::Difficulty.casual? && trainer.trainer_type != :CHAMPION_HARLAN &&
           !Prismfall::RivalMemory.stage
          ace = trainer.party.last
          make_boss(ace, (n == 4) ? :FESTIVAL_FINAL : :FESTIVAL_ACE) if ace && !ace.prismfall_boss_id
        end
        return pf_festival_apply_trainer_rules(trainer)
      end
    end
  end
end
