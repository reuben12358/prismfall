#===============================================================================
# Prismfall Bosses - 131 The Unseen Quorum's aces are bosses (post-game; Claude, 2026-12-22)
#-------------------------------------------------------------------------------
# The twenty fights of Gemini's blueprint (gemini_recommends/2026-12-22_reborn_caliber_postgame_outline/PROPOSAL.md
# section 2), teams in pbs/trainers.txt from tools/content/quorum_teams.py. Each ace has the blueprint's bars on
# Standard and Hard (Hard = version + 100); Casual (+ 200) has none, as for the story's aces (126).
# The break: like the story aces, the ace shakes off status and lowered stats and its stronger attacking stat and its
# Speed rise one stage. The lines are Gemini's (their voice pack's quorum_battle lines can replace the generic ones).
# Falk's last fight has four bars; the blueprint's Ledger chain (PG_CHAIN_LEDGER) takes one away: set the flag
# :pg_chain_ledger_done (pfm) and it has three.
#===============================================================================
module Prismfall
  module Bosses
    module Quorum
      # [trainer type, name, Standard version, bars]
      FIGHTS = [
        [:QUORUM_CALISTA, "Calista", 1, 2], [:QUORUM_SOREN, "Kellen", 1, 2], [:QUORUM_CALISTA, "Calista", 2, 2],
        [:QUORUM_LYRA, "Mireya", 1, 2], [:QUORUM_DAX, "Dax", 1, 2], [:QUORUM_DAX, "Dax", 2, 2],
        [:DIRECTORATE_RECON, "Mercer", 1, 2], [:DIRECTORATE_RECON, "Varro", 1, 2],
        [:QUORUM_SOREN, "Kellen", 2, 2], [:QUORUM_SOREN, "Kellen", 3, 2], [:QUORUM_CALISTA, "Calista", 3, 2],
        [:QUORUM_LYRA, "Mireya", 2, 2], [:QUORUM_SOREN, "Kellen", 4, 2], [:QUORUM_DAX, "Dax", 3, 2],
        [:QUORUM_ROWE, "Falk", 1, 3], [:QUORUM_DAX, "Dax", 4, 2], [:QUORUM_LYRA, "Mireya", 3, 3],
        [:QUORUM_SOREN, "Kellen", 5, 3], [:QUORUM_CALISTA, "Calista", 4, 3], [:QUORUM_DAX, "Dax", 5, 3],
        [:DIRECTORATE_RECON, "Rennick", 1, 2],
        [:QUORUM_ROWE, "Falk", 2, 3], [:QUORUM_ROWE, "Falk", 3, 4]
      ].freeze

      def self.boss_id(bars); return "QUORUM_ACE_#{bars}BAR".to_sym; end

      def self.ledger_done?
        return true if defined?(Prismfall::Trials) && Prismfall::Trials.exists?(:PG_CHAIN_LEDGER) && Prismfall::Trials.done?(:PG_CHAIN_LEDGER)
        return defined?(pfm?) ? (pfm?(:pg_chain_ledger_done) rescue false) : false
      end
    end
  end
end

# Falk's last fight goes dark on its final bar: the Prism Arena becomes Eclipse Finalis (the blueprint's 9.4).
Prismfall::Bosses::Quorum::ECLIPSE = { :field => :ECLIPSE_FINALIS }.freeze
[[2, 2, nil], [3, 3, nil], [4, 4, { 3 => Prismfall::Bosses::Quorum::ECLIPSE }], [:LEDGER, 3, { 2 => Prismfall::Bosses::Quorum::ECLIPSE }]].each do |tag, bars, breaks|
  bid = (tag == :LEDGER) ? :QUORUM_ACE_LEDGER : Prismfall::Bosses::Quorum.boss_id(tag)
  next if Prismfall::Bosses.exists?(bid)
  Prismfall::Bosses.register(bid, {
    :bars          => bars,
    :breaks        => breaks || {},
    :break_message => "{1}'s shield shattered!",
    :on_break      => { :messages => ["{1} won't go down yet!"], :cure_status => true, :reset_stats => :negative,
                        :proc => Prismfall::Bosses::StoryAces::RISE }
  })
end

Prismfall::Bosses::Quorum::FIGHTS.each do |type, name, ver, bars|
  versions = [ver, ver + 100]
  if bars == 4
    # Falk's last stand: four bars, three once the Ledger chain is done
    Prismfall::Bosses.register_trainer_boss("QUORUM_#{name.upcase}_#{ver}_FULL".to_sym, {
      :trainer_type => type, :name => name, :versions => versions, :slot => :ace,
      :condition => proc { |_t| !Prismfall::Difficulty.casual? && !Prismfall::Bosses::Quorum.ledger_done? },
      :boss => Prismfall::Bosses::Quorum.boss_id(4)
    })
    Prismfall::Bosses.register_trainer_boss("QUORUM_#{name.upcase}_#{ver}_LEDGER".to_sym, {
      :trainer_type => type, :name => name, :versions => versions, :slot => :ace,
      :condition => proc { |_t| !Prismfall::Difficulty.casual? && Prismfall::Bosses::Quorum.ledger_done? },
      :boss => :QUORUM_ACE_LEDGER
    })
    next
  end
  Prismfall::Bosses.register_trainer_boss("QUORUM_#{name.upcase}_#{ver}".to_sym, {
    :trainer_type => type, :name => name, :versions => versions, :slot => :ace,
    :condition => proc { |_t| !Prismfall::Difficulty.casual? },
    :boss => Prismfall::Bosses::Quorum.boss_id(bars)
  })
end
