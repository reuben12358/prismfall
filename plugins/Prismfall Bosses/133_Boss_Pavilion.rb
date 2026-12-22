#===============================================================================
# Prismfall Bosses - 133 The Prism Pavilion's bosses (Core 074; Claude, 2026-12-22)
# Every tenth bout, and all of the Sovereign Rush: the ace has two bars.
#===============================================================================
if !Prismfall::Bosses.exists?(:PAVILION_BOSS_ACE)
  Prismfall::Bosses.register(:PAVILION_BOSS_ACE, {
    :bars          => 2,
    :break_message => "{1}'s shield shattered!",
    :on_break      => { :messages => ["{1} holds the Pavilion's floor!"], :cure_status => true, :reset_stats => :negative,
                        :proc => Prismfall::Bosses::StoryAces::RISE }
  })
end
