#===============================================================================
# Prismfall Field Effects - move hints on the Fight menu (Claude, 2026-12-22)
#
# Reuben, 2026-12-22: the move buttons should show how effective a move is, and "field effect moves should show as
# benefitial/hindered based on popular mods or showcases in the game. u could always show them in casual but in
# standard they only show if u have the field effect readout. in hard it doesnt show".
#
# What a button shows (drawn by EBDX Bridge 019):
#   effectiveness   x4 / x2 / /2 / /4 / x0 against each opposing Pokemon (none when neutral, for a status move, or
#                   when the field makes the move fail),
#                   from the move's type as it will be used (the field's type changes, -ate abilities) and the foe's
#                   types as they appear (an Illusion shows the disguise's)
#   the field       a green + (the field boosts it: power, an added effect, a longer duration, better accuracy or
#                   priority), a red - (it weakens it), a brown X (the field makes it fail); and the type icon shows
#                   the type the field turns the move into
# The look follows Rejuvenation: the field's buffs and debuffs as a green + and a red - on the button, and the
# ShowMoveEffectiveness mod's five marks (Ineffective, 1/4, 1/2, x2, x4).
#
# Who sees them:
#   Casual     always
#   Standard   when your Field Notes already had this field before the battle (its readout: Field Notes 009 record a
#              field the first time you battle on it); a battle with no field shows effectiveness only
#   Hard       never
# Options > "Move hints" turns them off on any difficulty.
#===============================================================================
module Prismfall
  module MoveHints
    EPS = 0.001

    module_function

    def option_on?
      return true if !$PokemonSystem || !$PokemonSystem.respond_to?(:pf_move_hints)
      return $PokemonSystem.pf_move_hints == 0
    end

    def difficulty
      return :STANDARD if !defined?(Prismfall::Difficulty)
      return Prismfall::Difficulty.current
    end

    # The fields this battle's Field Notes knew when each field started (set by the hook below).
    def known_fields(battle)
      return battle.instance_variable_get(:@pf_hint_known) || []
    end

    def readout?(battle)
      id = FieldEffects.current(battle)
      return true if id.nil? || id == FieldEffects::NONE
      return known_fields(battle).include?(id)
    end

    # :all (effectiveness and the field), :none
    def shown(battle)
      return :none if !battle || !option_on?
      case difficulty
      when :CASUAL then return :all
      when :HARD   then return :none
      end
      return readout?(battle) ? :all : :none
    end

    def foes(battle, user)
      return battle.allOtherSideBattlers(user.index).reject { |b| !b || b.fainted? }
    end

    # The move's type as it will be used (the field's change included).
    def move_type(battle, user, move)
      return move.pbCalcType(user)
    rescue StandardError
      return move.type
    end

    # The type the field alone turns the move into, or nil.
    def field_type(battle, user, move)
      return nil if !FieldEffects.active?(battle)
      base = move.pbBaseType(user)
      new_type, _msg = FieldEffects.changed_move_type(battle, user, move, base)
      return (new_type && new_type != base && GameData::Type.exists?(new_type)) ? new_type : nil
    rescue StandardError
      return nil
    end

    # Effectiveness multiplier of a damaging move against one foe (1.0 = neutral), or nil for a status move.
    def effectiveness(battle, user, move, target, type = nil)
      return nil if !move.damagingMove? || !target
      type ||= move_type(battle, user, move)
      return nil if !type
      disguise = (defined?(PBEffects::Illusion) && target.effects[PBEffects::Illusion]) rescue nil
      if disguise.respond_to?(:types)
        ret = Effectiveness::NORMAL_EFFECTIVE_MULTIPLIER
        disguise.types.uniq.each { |t| ret *= move.pbCalcTypeModSingle(type, t, user, target) }
      else
        ret = move.pbCalcTypeMod(type, user, target)
      end
      return ret.to_f / Effectiveness::NORMAL_EFFECTIVE_MULTIPLIER
    rescue StandardError
      return nil
    end

    def mark_for(mult)
      return nil if !mult
      return :x0 if mult <= EPS
      return :x4 if mult >= 4 - EPS
      return :x2 if mult >= 2 - EPS
      return :q4 if mult <= 0.25 + EPS
      return :q2 if mult <= 0.5 + EPS
      return nil
    end

    # :boosted / :weakened / :fails / nil
    def field_mark(battle, user, move, target = nil, type = nil)
      return nil if !FieldEffects.active?(battle)
      return :fails if FieldEffects.move_failure_message(battle, user, move)
      type ||= move_type(battle, user, move)
      if move.damagingMove?
        m = FieldEffects.damage_multiplier(battle, user, target, move, type) rescue 1.0
        return :boosted if m > 1 + EPS
        return :weakened if m < 1 - EPS
      end
      worse = false
      better = FieldEffects.active_defs(battle).any? do |d|
        v = d[:effect_durations] && d[:effect_durations][move.id]
        worse ||= v && v[0].to_i < 0
        v && v[0].to_i > 0
      end
      [:move_stat_boosts, :added_effects].each do |key|
        break if better
        better = FieldEffects.rules(battle, key).any? { |r| FieldEffects.move_matches?(r, battle, user, target, move, type) }
      end
      FieldEffects.rules(battle, :accuracy_mods).each do |r|
        next if !FieldEffects.move_matches?(r, battle, user, target, move, type)
        better = true if r[:always_hit] || (r[:mult] && r[:mult] > 1)
        worse = true if r[:mult] && r[:mult] < 1
      end
      FieldEffects.rules(battle, :priority_mods).each do |r|
        next if !FieldEffects.move_matches?(r, battle, user, nil, move, type)
        better = true if r[:add].to_i > 0
        worse = true if r[:add].to_i < 0
      end
      return :boosted if better
      return :weakened if worse
      return nil
    rescue StandardError
      return nil
    end

    # Everything a button shows: { :marks => [mark per foe, left to right], :field => mark, :type => type or nil }.
    # foes_in_order: the opposing battlers as they stand on screen (the scene's order), else by index.
    def for_move(battle, user, move, foes_in_order = nil)
      return nil if !battle || !user || !move || shown(battle) == :none
      list = foes_in_order || foes(battle, user)
      type = move_type(battle, user, move)
      field = field_mark(battle, user, move, list.first, type)
      marks = list.map { |t| (field == :fails) ? nil : mark_for(effectiveness(battle, user, move, t, type)) }
      return { :marks => marks, :field => field, :type => field_type(battle, user, move) }
    rescue StandardError
      return nil
    end
  end

end

# Field Notes record a field when it starts (009): note first whether they already had it.
module FieldEffects
  class << self
    alias pf_hints_on_field_start on_field_start unless method_defined?(:pf_hints_on_field_start)
    def on_field_start(battle, old_id, initial)
      id = current(battle)
      if battle && id && id != NONE && FieldNotes.seen?(id)
        known = battle.instance_variable_get(:@pf_hint_known) || []
        battle.instance_variable_set(:@pf_hint_known, known | [id])
      end
      pf_hints_on_field_start(battle, old_id, initial)
    end
  end
end

class PokemonSystem
  attr_writer :pf_move_hints
  def pf_move_hints
    return @pf_move_hints || 0
  end
end

MenuHandlers.add(:options_menu, :pf_move_hints, {
  "name"        => _INTL("Move hints"),
  "order"       => 87,
  "type"        => EnumOption,
  "parameters"  => [_INTL("On"), _INTL("Off")],
  "description" => _INTL("Show how effective a move is and how the field changes it (Casual; Standard once your Field Notes have the field)."),
  "get_proc"    => proc { next $PokemonSystem.pf_move_hints },
  "set_proc"    => proc { |value, _scene| $PokemonSystem.pf_move_hints = value }
})
