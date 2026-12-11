#===============================================================================
# Prismfall Field Effects - 015 Combos: two moves that change a field together
#-------------------------------------------------------------------------------
# Reuben, 2026-12-11 (a community idea from the Reborn forums: fields made by
# move combinations): "fields by combos is a good idea, lets look into those
# such that it is logically possible on that field, not applicable for all
# times".
#
# A combo is two moves landing close together: the second within the same
# round as the first or the round after, by anyone on either side (the sky does
# not care who called the rain). Each combo lists the only fields it works on,
# and some only work at a time of day (a rainbow needs the sun; stars need the
# night). The change happens the moment the second move lands, as a field's own
# transitions do (004: the old field lingers for the rest of that move).
#
#   FieldEffects.combo(:ID, {
#     :on      => [fields],            # the only fields it works on
#     :first   => [moves], :then => [moves],
#     :either_order => true,           # default true; false: :first must come first
#     :when    => :day / :night,       # optional
#     :to      => FIELD, :message => "...",
#     :hint    => "..."                # optional, said when a :first move lands
#     :count_failed => [moves]         # these count even when they "fail": Rain Dance
#                                      # in the rain (it is raining), Moonlight at full
#                                      # HP (the moon is still up), Gravity under Gravity
#   })
# Pledge combinations (mainline's own combos) are in PLEDGE_FIELDS below; Water
# + Grass is the Swamp's (149).
#===============================================================================
module FieldEffects
  COMBOS = {}
  COMBO_KEYS = [:on, :first, :then, :either_order, :when, :to, :message, :hint, :why, :count_failed].freeze
  COMBO_WINDOW = 1   # rounds: the second move may land this round or the next

  def self.combo(id, data)
    bad = data.keys - COMBO_KEYS
    raise ArgumentError, "FieldEffects.combo(:#{id}): unknown keys #{bad.inspect}" if !bad.empty?
    COMBOS[id] = data.merge(:id => id).freeze
  end

  def self.combos_on(field_id)
    return COMBOS.values.select { |c| c[:on].include?(field_id) }
  end

  def self.combo_time_ok?(c)
    case c[:when]
    when :night then return self.night?
    when :day   then return !self.night?
    end
    return true
  end

  def self.combo_log(battle)
    st = self.raw_state(battle)
    return nil if !st
    return st[:combo_log] ||= []
  end

  def self.combo_counts?(c, id, failed)
    return !failed || Array(c[:count_failed]).include?(id)
  end

  # After a move's own transitions: does it finish (or start) a combo here?
  def self.check_combos(battle, user, move)
    return if !move || !user
    failed = user.lastMoveFailed ? true : false
    st = self.raw_state(battle)
    return if !st || st[:changing] || self.lingering?(battle)
    field = self.current(battle)
    log = self.combo_log(battle)
    round = battle.turnCount
    log.reject! { |e| e[1] < round - COMBO_WINDOW }
    id = move.id
    self.combos_on(field).each do |c|
      next if !self.combo_time_ok?(c)
      in_first = c[:first].include?(id)
      in_then  = c[:then].include?(id)
      next if !in_first && !in_then
      next if !self.combo_counts?(c, id, failed)
      either = c.key?(:either_order) ? c[:either_order] : true
      partner = []
      partner += c[:first] if in_then
      partner += c[:then]  if in_first && either
      if log.any? { |mid, _r, f| partner.include?(mid) && self.combo_counts?(c, mid, f) }
        log.clear
        return if self.perform_transition(battle, { :to => c[:to], :message => c[:message] })
      elsif c[:hint] && (in_first || (either && in_then))
        battle.pbDisplay(self.format(c[:hint]))
      end
    end
    log << [id, round, failed]
  end

  class << self
    alias prismfall_combo_check_move_transitions check_move_transitions unless method_defined?(:prismfall_combo_check_move_transitions)
    def check_move_transitions(battle, user, targets, move)
      before = battle.respond_to?(:field_effect) ? battle.field_effect : nil
      prismfall_combo_check_move_transitions(battle, user, targets, move)
      return if battle.respond_to?(:field_effect) && battle.field_effect != before
      self.check_combos(battle, user, move)
    end
  end

  #-----------------------------------------------------------------------------
  # The combos. Every one is something that could happen in that place.
  #-----------------------------------------------------------------------------
  OPEN_SKY = [:MEADOW, :BEACH, :WATER_SURFACE, :MOUNTAIN].freeze
  WIND_MOVES = [:HURRICANE, :TAILWIND, :GUST, :TWISTER, :AIRCUTTER, :WHIRLWIND].freeze
  STAR_MOVES = [:SWIFT, :METEORMASH, :METEORBEAM, :COSMICPOWER, :DRACOMETEOR, :DOOMDESIRE].freeze
  SLEEP_MOVES = [:HYPNOSIS, :SLEEPPOWDER, :SPORE, :SING, :GRASSWHISTLE, :LOVELYKISS, :DARKVOID, :YAWN].freeze

  combo(:SUNSHOWER, {
    :on => OPEN_SKY, :first => [:RAINDANCE], :then => [:SUNNYDAY], :when => :day, :to => :RAINBOW,
    :count_failed => [:RAINDANCE, :SUNNYDAY],
    :message => "Sunlight broke through the rain: a rainbow arched over the field!",
    :why => "a rainbow is sunlight through rain; only by day, only under an open sky"
  })
  combo(:GATHERING_STORM, {
    :on => OPEN_SKY, :first => [:RAINDANCE], :then => WIND_MOVES, :to => :STORMFRONT,
    :count_failed => [:RAINDANCE, :TAILWIND],
    :message => "The wind drove the rain into a storm!",
    :why => "rain and a gale make a storm; under an open sky, any time"
  })
  combo(:CLOUDS_PART, {
    :on => [:MOUNTAIN, :SNOWY_MOUNTAIN, :MEADOW, :BEACH, :WATER_SURFACE], :first => [:MOONLIGHT], :then => STAR_MOVES,
    :when => :night, :to => :STARLIGHT, :count_failed => [:MOONLIGHT, :COSMICPOWER],
    :message => "The clouds parted: the whole sky of stars came out!",
    :why => "moonlight and a falling star on a clear night, somewhere with a sky (Cloudstair Summit is Starlight at night already)"
  })
  combo(:INTO_THE_DREAM, {
    :on => [:NEW_MOON, :STARLIGHT, :FAIRY_TALE], :first => SLEEP_MOVES, :then => [:DREAMEATER, :NIGHTMARE],
    :either_order => false, :to => :MINDSCAPE,
    :message => "Something reached into a dream, and the battle fell in after it!",
    :why => "sleep, then a move that feeds on dreams, on the fields of night and stories"
  })
  combo(:LAMPS_LIT, {
    :on => [:CITY], :first => [:CHARGE, :ELECTRICTERRAIN], :then => [:FLASH, :DISCHARGE, :PARABOLICCHARGE, :RISINGVOLTAGE],
    :when => :night, :to => :NEON_GRID, :count_failed => [:ELECTRICTERRAIN],
    :message => "The current reached the street lamps: the whole street lit up!",
    :why => "the street's lamps and signs, charged and lit after dark"
  })
  combo(:SINKHOLE, {
    :on => [:CAVE], :first => [:GRAVITY], :then => [:EARTHQUAKE, :FISSURE, :MAGNITUDE], :to => :DEEP_EARTH,
    :count_failed => [:GRAVITY],
    :message => "Under the crushing weight the cave floor gave way! The battle fell into the deep!",
    :why => "gravity and a quake open a sinkhole; only where there is a floor over a deep"
  })

  # Mainline's pledge combinations, by the field they happen on.
  PLEDGE_FIELDS = {
    :Rainbow   => { :on => [:NONE] + OPEN_SKY, :to => :RAINBOW,
                    :message => "The pledges combined: a rainbow spanned the whole field!" },
    :SeaOfFire => { :on => [:MEADOW, :SILKWOOD], :to => :WILDFIRE,
                    :message => "The pledges combined: the sea of fire caught the field alight!" }
  }.freeze
end

if defined?(Battle::Move::PledgeMove)
  class Battle::Move::PledgeMove
    alias prismfall_combo_pbEffectAfterAllHits pbEffectAfterAllHits unless method_defined?(:prismfall_combo_pbEffectAfterAllHits)
    def pbEffectAfterAllHits(user, target)
      effect = @pledgeCombo ? @comboEffect : nil
      prismfall_combo_pbEffectAfterAllHits(user, target)
      rule = effect && FieldEffects::PLEDGE_FIELDS[effect]
      return if !rule || !@battle.respond_to?(:change_field)
      return if !rule[:on].include?(FieldEffects.current(@battle))
      @battle.change_field(rule[:to], rule[:message])
    end
  end
end

# The Field Notes list a field's combos with the rest of its rules.
if defined?(FieldEffects::FieldNotes)
  module FieldEffects
    module FieldNotes
      class << self
        alias prismfall_combo_effect_lines effect_lines unless method_defined?(:prismfall_combo_effect_lines)
        def effect_lines(id)
          ret = prismfall_combo_effect_lines(id)
          FieldEffects.combos_on(id).each do |c|
            a = c[:first].first(2).map { |m| GameData::Move.try_get(m)&.name || m.to_s }.join("/")
            b = c[:then].first(2).map { |m| GameData::Move.try_get(m)&.name || m.to_s }.join("/")
            time = { :day => _INTL(" (by day)"), :night => _INTL(" (at night)") }[c[:when]] || ""
            ret.push(_INTL("Combo: {1} + {2} -> {3}{4}", a, b, self.field_label(c[:to]), time))
          end
          return ret
        end
      end
    end
  end
end
