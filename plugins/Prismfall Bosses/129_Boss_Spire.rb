#===============================================================================
# Prismfall Bosses - the Concordance Spire's Wardens (Core 064_Spire.rb; Claude, 2026-12-22)
# The seventh battle of every Spire set is a Warden, their ace a boss: two bars, and at the break it shakes off its
# status and its lowered stats. Gemini's to voice (Prismfall::Bosses.dress).
#===============================================================================
if !Prismfall::Bosses.exists?(:SPIRE_WARDEN_ACE)
  Prismfall::Bosses.register(:SPIRE_WARDEN_ACE, {
    :bars          => 2,
    :break_message => "{1}'s shield shattered!",
    :on_break      => { :messages => ["{1} won't fall at the top of the Spire!"], :cure_status => true, :reset_stats => :negative }
  })
end

