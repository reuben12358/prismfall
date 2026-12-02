#===============================================================================
# Prismfall Field Effects - Wardens' mid-battle lines (the scripts' "(Mid-battle ...)" beats)
#-------------------------------------------------------------------------------
# A Warden says a line, once per battle, when:
#   :meter         a field meter (a transition rule's :id) moves for the first time  (:FROZEN_LAKE's :crack meter:
#                  "the lake's first crack", the first "The lake ice groaned and cracked!")
#   :field_change  her field turns into :to
#   :mega          one of her Pokemon of :species Mega Evolves
#   :last          her last able Pokemon is sent out
# story/30_SCRIPT_CH11.md, 313 the Warden Arena (Anja). Spoken through FieldEffects::StoryHooks.speak (the EBDX
# trainer cut-in when it is there); events from 002_FieldEffects_Registry.rb (:prismfall_field_changed) and
# Prismfall Mega (:prismfall_mega_evolved); the last-Pokemon check rides StoryHooks' sendout hook. Versions are base
# versions: v+100 (Hard) and v+200 (Casual) say the same lines.
#===============================================================================
module FieldEffects
  module WardenLines
    LINES = [
      { :trainer => [:LEADER_ANJA, "Anja"], :versions => [0],
        :meter        => { :id => :crack, :line => "Hear that? That's the lake learning you." },
        :mega         => { :species => :GLALIE, :line => "The old ones knew how to close a crack. So does he." },
        :last         => { :line => "Matriarch. Show them what's under the ice." } }
    ]

    module_function

    def say(battle, key, i, trainer, line)
      st = FieldEffects::StoryHooks.state(battle)
      return false if st[:fired][[:warden, key, i]]
      st[:fired][[:warden, key, i]] = true
      FieldEffects::StoryHooks.speak(battle, trainer, line)
      return true
    end

    def each_row(battle)
      return if !battle || !battle.opponent
      LINES.each_with_index do |row, i|
        t = FieldEffects::StoryHooks.opposing_trainer(battle, row[:trainer], row[:versions])
        yield row, i, t if t
      end
    end

    def field_changed(battle, new_id)
      each_row(battle) do |row, i, t|
        fc = row[:field_change]
        next if !fc || FieldEffects.normalize_id(new_id) != FieldEffects.normalize_id(fc[:to])
        say(battle, :field_change, i, t, fc[:line])
      end
    end

    def meter(battle, rule)
      return if !rule || !rule[:id]
      each_row(battle) do |row, i, t|
        mt = row[:meter]
        next if !mt || mt[:id] != rule[:id]
        say(battle, :meter, i, t, mt[:line])
      end
    end

    def mega_evolved(battle, battler)
      return if !battler || !battler.opposes?
      each_row(battle) do |row, i, t|
        mg = row[:mega]
        next if !mg || (mg[:species] && !battler.isSpecies?(mg[:species]))
        owner = FieldEffects::StoryHooks.owner(battle, battler)
        next if !owner || owner[0] != t
        say(battle, :mega, i, t, mg[:line])
      end
    end

    def last_pokemon(battle)
      return if !battle || battle.decision != 0
      each_row(battle) do |row, i, t|
        next if !row[:last] || t.party.count { |p| p && p.able? } != 1
        say(battle, :last, i, t, row[:last][:line])
      end
    end
  end

  class << self
    alias prismfall_wl_count_transition count_transition unless method_defined?(:prismfall_wl_count_transition)
    def count_transition(battle, rule, idx)
      ret = prismfall_wl_count_transition(battle, rule, idx)
      FieldEffects::WardenLines.meter(battle, rule) rescue nil
      return ret
    end
  end

  module StoryHooks
    class << self
      alias prismfall_wl_check_last_pokemon check_last_pokemon unless method_defined?(:prismfall_wl_check_last_pokemon)
      def check_last_pokemon(battle)
        prismfall_wl_check_last_pokemon(battle)
        FieldEffects::WardenLines.last_pokemon(battle) rescue nil
      end
    end
  end
end

EventHandlers.add(:prismfall_field_changed, :prismfall_warden_lines,
  proc { |battle, _old_id, new_id| FieldEffects::WardenLines.field_changed(battle, new_id) rescue nil }
)
EventHandlers.add(:prismfall_mega_evolved, :prismfall_warden_lines,
  proc { |battle, battler, _old_ability| FieldEffects::WardenLines.mega_evolved(battle, battler) rescue nil }
)
