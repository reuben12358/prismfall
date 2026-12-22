#===============================================================================
# Prismfall Bosses - 132 The Unseen Quorum Voice & Encounter Runner
# (Gemini, 2026-12-22)
#-------------------------------------------------------------------------------
# Loaded after 131_Boss_Quorum.rb (Claude's Quorum boss bars & trainer rules)
# and Core 071_GlassHorizon_EpisodesVoice.rb.
#
# Does two things without touching Claude's 131_Boss_Quorum.rb or balance:
#   1. Rebinds each Quorum trainer-boss rule in Prismfall::Bosses.trainer_rules
#      to a per-fight voiced boss definition that keeps 131's exact :bars,
#      :cure_status, :reset_stats, and StoryAces::RISE proc while speaking each
#      Envoy's bespoke shield-break lines from 071_GlassHorizon_EpisodesVoice.rb.
#   2. Provides pf_quorum_fight(num) for the 19 live Quorum post-game encounter
#      events placed by mapgen/layouts/quorum_encounters.py (handling pre-battle
#      dialogue, exact quorum_teams.py field, v61/v98 doubles partner register
#      + cleanup, TrainerBattle.start, post-battle dialogue, and completion flag).
#
# Zero em-dashes in runtime strings; 100% compatible with run_boss_wave / run_all.
#===============================================================================

return unless defined?(Prismfall::Bosses) && defined?(Prismfall::Bosses::Quorum)

module Prismfall
  module Bosses
    module QuorumVoice
      # Map fight # (1..20)
      # to exact 131 rule key(s), trainer call, field, double flag, and partner.
      ENCOUNTERS = {
        1  => { :rule => :QUORUM_CALISTA_1, :type => :QUORUM_CALISTA, :name => "Calista", :ver => 1,
                :field => :FLOWER_GARDEN, :double => false, :bars => 2 },
        2  => { :rule => :QUORUM_KELLEN_1,  :type => :QUORUM_SOREN,   :name => "Kellen",  :ver => 1,
                :field => :BEACH,         :double => false, :bars => 2 },
        3  => { :rule => :QUORUM_CALISTA_2, :type => :QUORUM_CALISTA, :name => "Calista", :ver => 2,
                :field => :CAVE,          :double => false, :bars => 2 },
        4  => { :rule => :QUORUM_MIREYA_1,  :type => :QUORUM_LYRA,    :name => "Mireya",  :ver => 1,
                :field => :GLASS_DUNES,   :double => false, :bars => 2 },
        5  => { :rule => :QUORUM_DAX_1,     :type => :QUORUM_DAX,     :name => "Dax",     :ver => 1,
                :field => :GLITCH,        :double => false, :bars => 2 },
        6  => { :rule => :QUORUM_DAX_2,     :type => :QUORUM_DAX,     :name => "Dax",     :ver => 2,
                :field => :FACTORY,       :double => true,  :bars => 2,
                :partner => [:RIVAL_ROMAN, "Roman", 61] },
        7  => { :rule => :QUORUM_HALSTEAD_1, :rule2 => :QUORUM_VERITY_1,
                :type => :DIRECTORATE_RECON, :name => "Halstead", :ver => 1,
                :type2 => :SCIENTIST,        :name2 => "Verity",  :ver2 => 1,
                :field => :WATER_SURFACE, :double => true,  :bars => 2,
                :partner => [:CAPTAIN_ASTRID, "Astrid", 61] },
        8  => { :rule => :QUORUM_KELLEN_2,  :type => :QUORUM_SOREN,   :name => "Kellen",  :ver => 2,
                :field => :UNDERWATER,    :double => false, :bars => 2 },
        9  => { :rule => :QUORUM_KELLEN_3,  :type => :QUORUM_SOREN,   :name => "Kellen",  :ver => 3,
                :field => :STORMFRONT,    :double => true,  :bars => 2,
                :partner => [:LEADER_MARISOL, "Marisol", 61] },
        10 => { :rule => :QUORUM_CALISTA_3, :type => :QUORUM_CALISTA, :name => "Calista", :ver => 3,
                :field => :MINDSCAPE,     :double => false, :bars => 2 },
        11 => { :rule => :QUORUM_MIREYA_2,  :type => :QUORUM_LYRA,    :name => "Mireya",  :ver => 2,
                :field => :NEW_MOON,      :double => false, :bars => 2 },
        12 => { :rule => :QUORUM_KELLEN_4,  :type => :QUORUM_SOREN,   :name => "Kellen",  :ver => 4,
                :field => :FROZEN_LAKE,   :double => false, :bars => 2 },
        13 => { :rule => :QUORUM_DAX_3,     :type => :QUORUM_DAX,     :name => "Dax",     :ver => 3,
                :field => :DESERT,        :double => false, :bars => 2 },
        14 => { :rule => :QUORUM_FALK_1,    :type => :QUORUM_ROWE,    :name => "Falk",    :ver => 1,
                :field => :VOLCANIC,      :double => false, :bars => 3 },
        15 => { :rule => :QUORUM_DAX_4,     :type => :QUORUM_DAX,     :name => "Dax",     :ver => 4,
                :field => :STORMFRONT,    :double => false, :bars => 2 },
        16 => { :rule => :QUORUM_MIREYA_3,  :type => :QUORUM_LYRA,    :name => "Mireya",  :ver => 3,
                :field => :STARLIGHT,     :double => false, :bars => 3 },
        17 => { :rule => :QUORUM_KELLEN_5,  :rule2 => :QUORUM_CALISTA_4,
                :type => :QUORUM_SOREN,     :name => "Kellen",  :ver => 5,
                :type2 => :QUORUM_CALISTA,  :name2 => "Calista", :ver2 => 4,
                :field => :FACTORY,         :double => true, :bars => 3,
                :partner => [:RIVAL_REID, "Reid", 98] },
        18 => { :rule => :QUORUM_DAX_5,     :type => :QUORUM_DAX,     :name => "Dax",     :ver => 5,
                :type2 => :WARDGUARD,       :name2 => "Borin", :ver2 => 1,
                :field => :NEON_GRID,     :double => true,  :bars => 3,
                :partner => [:QUORUM_LYRA, "Mireya", 61] },
        19 => { :rule => :QUORUM_FALK_2,    :type => :QUORUM_ROWE,    :name => "Falk",    :ver => 2,
                :field => :GLITCH,        :double => false, :bars => 3 },
        20 => { :rule => :QUORUM_FALK_3_FULL, :rule_ledger => :QUORUM_FALK_3_LEDGER,
                :type => :QUORUM_ROWE,    :name => "Falk",    :ver => 3,
                :field => :PRISM_ARENA,   :double => false, :bars => 4 }
      }.freeze

      # Strip portrait tags (\pf[...]) for clean in-battle dialogue lines.
      def self.clean_battle_line(str)
        return str.to_s.gsub(/\\pf[a-z]?\[[^\]]*\]/, "").gsub("\u2014", " - ").strip
      end

      def self.voice_entry(num)
        return nil unless defined?(Prismfall::GlassHorizonVoice::QUORUM_BATTLES)
        return Prismfall::GlassHorizonVoice::QUORUM_BATTLES[num]
      end

      # The boss 131 gave this fight (its bars, its rise, Falk's change of field), with the fight's own lines on its breaks.
      def self.build_voiced_boss(boss_id, base_id, lines)
        base = Prismfall::Bosses.get(base_id).reject { |k, _v| k == :id }
        breaks = (base[:breaks] || {}).transform_values(&:dup)
        Array(lines).each_with_index do |raw, idx|
          (breaks[idx + 1] ||= {})[:messages] = [clean_battle_line(raw)]
        end
        on_break = (base[:on_break] || {}).reject { |k, _v| k == :messages }      # "won't go down yet!" gives way to the line
        Prismfall::Bosses.register(boss_id, base.merge(:on_break => on_break, :breaks => breaks))
        return boss_id
      end

      def self.install_voices!
        rules = Prismfall::Bosses.trainer_rules
        ENCOUNTERS.each do |num, cfg|
          v = voice_entry(num)
          next if !v
          if num == 20
            full_id   = build_voiced_boss(:QUORUM_VOICE_20_FULL,   :QUORUM_ACE_4BAR, v[:shield_break])
            ledger_id = build_voiced_boss(:QUORUM_VOICE_20_LEDGER, :QUORUM_ACE_LEDGER, v[:shield_break_ledger] || v[:shield_break])
            rules[cfg[:rule]][:boss]        = full_id   if rules[cfg[:rule]]
            rules[cfg[:rule_ledger]][:boss] = ledger_id if rules[cfg[:rule_ledger]]
          elsif num == 17
            lines = Array(v[:shield_break])
            k_id = build_voiced_boss(:QUORUM_VOICE_17_KELLEN,  :QUORUM_ACE_3BAR, [lines[0], lines[0]].compact)
            c_id = build_voiced_boss(:QUORUM_VOICE_17_CALISTA, :QUORUM_ACE_3BAR, [lines[1] || lines[0], lines[1] || lines[0]].compact)
            rules[cfg[:rule]][:boss]  = k_id if rules[cfg[:rule]]
            rules[cfg[:rule2]][:boss] = c_id if rules[cfg[:rule2]]
          else
            bid = build_voiced_boss(:"QUORUM_VOICE_#{num}", Prismfall::Bosses::Quorum.boss_id(cfg[:bars]), v[:shield_break])
            rules[cfg[:rule]][:boss] = bid if rules[cfg[:rule]]
          end
        end
      end

      def self.run_encounter(num)
        cfg = ENCOUNTERS[num]
        return false if !cfg
        v = voice_entry(num)
        if v
          intro = (num == 20 && Prismfall::Bosses::Quorum.ledger_done? && v[:pre_battle_ledger]) ?
                  v[:pre_battle_ledger] : v[:pre_battle]
          pbMessage(_INTL(intro)) if intro && !intro.empty?
        end
        partner_added = false
        begin
          setBattleRule("field", cfg[:field]) if cfg[:field] && defined?(setBattleRule)
          setBattleRule("double") if cfg[:double] && defined?(setBattleRule)
          if cfg[:partner] && defined?(pbRegisterPartner)
            pbRegisterPartner(*cfg[:partner])
            partner_added = true
          end
          won = if cfg[:type2]
                  TrainerBattle.start(cfg[:type], cfg[:name], cfg[:ver],
                                      cfg[:type2], cfg[:name2], cfg[:ver2])
                else
                  TrainerBattle.start(cfg[:type], cfg[:name], cfg[:ver])
                end
        ensure
          pbDeregisterPartner if partner_added && defined?(pbDeregisterPartner)
        end
        if won
          pbMessage(_INTL(v[:post_battle])) if v && v[:post_battle] && !v[:post_battle].empty?
          pfm_set(:"pg_quorum_#{num}") if defined?(pfm_set)
          return true
        end
        return false
      end
    end
  end
end

Prismfall::Bosses::QuorumVoice.install_voices!

# In the game the fight is part of its section (Trials 147): the event plays the whole of it, and nothing out of turn.
# true once it's over (the event sets its self switch then).
def pf_quorum_fight(num)
  gh = defined?(Prismfall::GlassHorizon) ? Prismfall::GlassHorizon : nil
  return Prismfall::Bosses::QuorumVoice.run_encounter(num) if !gh
  ep, sec = gh.fight_section(num)
  gh.run(ep, sec) if gh.current?(ep, sec)
  return gh.done?(ep, sec)
end
