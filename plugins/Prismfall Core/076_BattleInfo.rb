#===============================================================================
# Prismfall - Battle info: what the battle has shown so far, on one screen (Claude, 2026-12-22; design/QOL_RESEARCH.md)
#
# Q on the battle's command or Fight menu opens it (Sword and Shield's battle info, Reborn's Battle Inspect). This file
# collects the facts; EBDX Bridge 020 draws them. Rule: nothing the player hasn't been told.
#   a foe's Ability    only once it has shown itself; its moves only once used; its held item never
#   an Illusion        reads as the Pokémon it looks like
#   random turn counts (sleep, confusion, binding moves) are never given
#   a rock or Light Clay on their side shows only when the usual turns run out (the count reads 5, 4, 3, 2, 1, then
#                      the turns really left)
#   the field's effects follow the move hints' rule: Casual always, Standard once your Field Notes had the field before
#                      this battle, Hard never. The field's name is always there
#   a foe's types      Casual and Standard; not on Hard
#===============================================================================
module Prismfall
  module BattleInfo
    STATS = [[:ATTACK, "Attack"], [:DEFENSE, "Defense"], [:SPECIAL_ATTACK, "Sp. Atk"], [:SPECIAL_DEFENSE, "Sp. Def"],
             [:SPEED, "Speed"], [:ACCURACY, "Accuracy"], [:EVASION, "Evasion"]].freeze

    # Set by a move or Ability for a number of turns anybody can count.
    FIELD_TURNS = [[:TrickRoom, "Trick Room"], [:WonderRoom, "Wonder Room"], [:MagicRoom, "Magic Room"],
                   [:Gravity, "Gravity"], [:MudSportField, "Mud Sport"], [:WaterSportField, "Water Sport"],
                   [:FairyLock, "Fairy Lock"]].freeze
    SIDE_TURNS = [[:Reflect, "Reflect"], [:LightScreen, "Light Screen"], [:AuroraVeil, "Aurora Veil"],
                  [:Tailwind, "Tailwind"], [:Safeguard, "Safeguard"], [:Mist, "Mist"], [:LuckyChant, "Lucky Chant"],
                  [:Rainbow, "Rainbow"], [:SeaOfFire, "Sea of fire"], [:Swamp, "Swamp"]].freeze
    SIDE_LAYERS = [[:Spikes, "Spikes", 3], [:ToxicSpikes, "Toxic Spikes", 2]].freeze
    SIDE_FLAGS = [[:StealthRock, "Stealth Rock"], [:StickyWeb, "Sticky Web"]].freeze

    # [effect, text, how to read it]: :turns = a count everybody knows, :on = on or off, :seat = an index or -1
    BATTLER_EFFECTS = [
      [:Substitute, "Behind a substitute", :on], [:Confusion, "Confused", :on], [:Attract, "In love", :seat],
      [:LeechSeed, "Seeded", :seat], [:Curse, "Cursed", :on], [:Nightmare, "Having a nightmare", :on],
      [:SaltCure, "Salt cured", :on], [:Splinters, "Splinters", :on], [:Syrupy, "Covered in syrup", :on],
      [:TarShot, "Covered in tar", :on],
      [:Taunt, "Taunted", :turns], [:Torment, "Tormented", :on], [:Encore, "Encore", :turns],
      [:Disable, "Disabled move", :turns], [:HealBlock, "Heal Block", :turns], [:Embargo, "Embargo", :turns],
      [:ThroatChop, "Can't use sound moves", :turns], [:Yawn, "Drowsy", :on], [:PerishSong, "Perish count", :turns],
      [:Trapping, "Bound", :on], [:MeanLook, "Can't escape", :seat], [:JawLock, "Can't escape", :seat],
      [:NoRetreat, "Can't escape", :on], [:Octolock, "Caught in Octolock", :seat], [:Ingrain, "Rooted", :on],
      [:AquaRing, "Aqua Ring", :on], [:MagnetRise, "Floating", :turns], [:Telekinesis, "Lifted", :turns],
      [:SmackDown, "Knocked to the ground", :on], [:FocusEnergy, "Ready to land critical hits", :on],
      [:LaserFocus, "Next hit is critical", :on], [:Charge, "Charged", :on], [:Stockpile, "Stockpile", :count],
      [:GastroAcid, "Ability suppressed", :on], [:PowerTrick, "Attack and Defense swapped", :on],
      [:Foresight, "Identified", :on], [:MiracleEye, "Identified", :on], [:Minimize, "Shrunk", :on],
      [:SlowStart, "Slow start", :turns], [:HyperBeam, "Has to recharge", :on], [:Transform, "Transformed", :on]
    ].freeze

    module_function

    #---------------------------------------------------------------------------
    # What the battle has shown (kept on the battle)
    #---------------------------------------------------------------------------
    def notes(battle)
      n = battle.instance_variable_get(:@pf_info)
      if !n
        n = { :abilities => {}, :moves => {}, :first => {}, :own => {} }
        battle.instance_variable_set(:@pf_info, n)
      end
      return n
    end

    # The Pokémon as the player knows it: under Illusion, the one it looks like.
    def key(battler)
      return battler.displayPokemon.object_id if battler.displayPokemon
      return battler.pokemon.object_id
    end

    def saw_ability(battle, battler)
      return if !battler || !battler.ability_id
      list = (notes(battle)[:abilities][key(battler)] ||= [])
      list << battler.ability_id if !list.include?(battler.ability_id)
    end

    # A move it called through another (Metronome, Sleep Talk) isn't one of its own.
    def saw_move(battle, battler, move_id)
      return if !battler || !battler.moves.any? { |m| m && m.id == move_id }
      list = (notes(battle)[:moves][key(battler)] ||= [])
      list << move_id if !list.include?(move_id)
    end

    def set_by(battle, what, user)
      notes(battle)[:own][what] = (user) ? !user.opposes? : false
      notes(battle)[:first].delete(what)
    end

    # At the start of every command phase: the first count seen of everything that runs out.
    def snapshot(battle)
      first = notes(battle)[:first]
      now = {}
      now[:weather] = battle.field.weatherDuration if battle.field.weather != :None
      now[:terrain] = battle.field.terrainDuration if battle.field.terrain != :None
      FIELD_TURNS.each { |id, _t| now[id] = effect(battle.field, id).to_i }
      2.times { |s| SIDE_TURNS.each { |id, _t| now[[s, id]] = effect(battle.sides[s], id).to_i } }
      now.delete_if { |_k, v| v.nil? || v <= 0 }
      first.delete_if { |k, v| !now[k] || now[k] > v }
      now.each { |k, v| first[k] ||= v }
    end

    def effect(owner, id)
      return nil if !PBEffects.const_defined?(id)
      return owner.effects[PBEffects.const_get(id)]
    end

    # The turns to show. A rock or Light Clay makes 8 of the usual 5; on their side that is a secret until the fifth
    # turn has passed, so those read three short until there is nothing left to hide.
    SECRET = [:weather, :terrain, :Reflect, :LightScreen, :AuroraVeil].freeze

    def turns(battle, what, left, own = false)
      return left if own || left <= 0 || !SECRET.include?(Array(what).last)
      first = notes(battle)[:first][what] || left
      return left if first <= 5 || left <= 3
      return left - 3
    end

    def turns_text(n)
      return "" if n.nil? || n < 0
      return (n == 1) ? _INTL("last turn") : _INTL("{1} turns", n)
    end

    #---------------------------------------------------------------------------
    # Pages
    #---------------------------------------------------------------------------
    def battle_page(battle)
      lines = []
      w = battle.field.weather
      if w != :None
        d = battle.field.weatherDuration
        lines << [GameData::BattleWeather.get(w).name,
                  turns_text((d < 0) ? nil : turns(battle, :weather, d, notes(battle)[:own][:weather]))]
      end
      t = battle.field.terrain
      if t != :None
        d = battle.field.terrainDuration
        lines << [terrain_name(t), turns_text((d < 0) ? nil : turns(battle, :terrain, d, notes(battle)[:own][:terrain]))]
      end
      FIELD_TURNS.each do |id, text|
        v = effect(battle.field, id).to_i
        lines << [_INTL(text), turns_text(v)] if v > 0
      end
      sides = [0, 1].map do |s|
        side = battle.sides[s]
        list = SIDE_TURNS.map { |id, text| [text, effect(side, id).to_i, id] }.select { |x| x[1] > 0 }
                         .map { |text, v, id| [_INTL(text), turns_text(turns(battle, [s, id], v, s == 0))] }
        SIDE_LAYERS.each { |id, text, max| (v = effect(side, id).to_i) > 0 && list << [_INTL(text), _INTL("{1} of {2}", v, max)] }
        SIDE_FLAGS.each { |id, text| list << [_INTL(text), ""] if effect(side, id) }
        list
      end
      return { :kind => :battle, :title => _INTL("The battle"), :turn => battle.turnCount + 1, :lines => lines,
               :mine => sides[0], :theirs => sides[1] }
    end

    def terrain_name(id)
      name = GameData::BattleTerrain.get(id).name
      return (name =~ /terrain/i) ? name : _INTL("{1} Terrain", name)
    end

    # The same rule as the move hints, whatever their own option says.
    def field_readout?(battle)
      return false if !defined?(MoveHints)
      case MoveHints.difficulty
      when :CASUAL then return true
      when :HARD   then return false
      end
      return MoveHints.readout?(battle)
    end

    def field_page(battle)
      id = (defined?(::FieldEffects)) ? ::FieldEffects.current(battle) : nil
      none = !id || id == ::FieldEffects::NONE
      return nil if none
      page = { :kind => :field, :title => ::FieldEffects.name_of(id), :lines => [] }
      if field_readout?(battle)
        defn = ::FieldEffects.get(id)
        page[:lines] << _INTL(defn[:description]) if defn[:description]
        page[:lines].concat(::FieldEffects::FieldNotes.effect_lines(id).map { |l| "- " + l })
      elsif MoveHints.difficulty != :HARD
        page[:lines] << _INTL("New to you. Your Field Notes will know it next time.")
      end
      return page
    end

    def battler_page(battle, b)
      mine = !b.opposes?
      page = { :kind => :battler, :title => b.name, :mine => mine, :index => b.index, :lines => [] }
      hard = defined?(MoveHints) && MoveHints.difficulty == :HARD
      page[:types] = shown_types(b) if mine || !hard
      page[:stages] = STATS.map { |id, text| [_INTL(text), b.stages[id].to_i] }
      page[:lines] << [_INTL("Status"), GameData::Status.get(b.status).name] if b.status != :NONE
      BATTLER_EFFECTS.each do |id, text, how|
        v = effect(b, id)
        case how
        when :on    then next if !v || v == 0
        when :seat  then next if !v || v.to_i < 0
        when :turns, :count then next if v.to_i <= 0
        end
        value = ""
        value = turns_text(v.to_i) if how == :turns && ![:PerishSong].include?(id)
        value = v.to_i.to_s if how == :count || id == :PerishSong
        text2 = _INTL(text)
        text2 = _INTL("{1} disabled", GameData::Move.get(effect(b, :DisableMove)).name) if id == :Disable && effect(b, :DisableMove)
        text2 = _INTL("Encore: {1}", GameData::Move.get(effect(b, :EncoreMove)).name) if id == :Encore && effect(b, :EncoreMove)
        next if page[:lines].any? { |l| l[0] == text2 }
        page[:lines] << [text2, value]
      end
      page[:ability] = ability_text(battle, b, mine)
      page[:item] = (b.item) ? b.itemName : _INTL("None") if mine
      page[:moves] = (mine) ? nil : (notes(battle)[:moves][key(b)] || []).map { |m| GameData::Move.get(m).name }
      return page
    end

    # A foe under Illusion shows the types of what it looks like.
    def shown_types(b)
      ill = b.effects[PBEffects::Illusion]
      return (ill) ? ill.types.dup : b.pbTypes(true)
    end

    def ability_text(battle, b, mine)
      return b.abilityName if mine
      seen = notes(battle)[:abilities][key(b)] || []
      return seen.include?(b.ability_id) ? b.abilityName : _INTL("Not seen yet")
    end

    # The battle, the field (if there is one), their Pokémon, yours.
    def pages(battle, idx = 0)
      list = [battle_page(battle), field_page(battle)].compact
      foes = battle.battlers.select { |b| b && !b.fainted? && b.opposes? }
      mine = battle.battlers.select { |b| b && !b.fainted? && !b.opposes? }
      return list + (foes + mine).map { |b| battler_page(battle, b) }
    end
  end
end

class Battle
  alias pf_info_pbCommandPhase pbCommandPhase unless method_defined?(:pf_info_pbCommandPhase)
  def pbCommandPhase
    (Prismfall::BattleInfo.snapshot(self) rescue nil)
    pf_info_pbCommandPhase
  end

  alias pf_info_pbStartWeather pbStartWeather unless method_defined?(:pf_info_pbStartWeather)
  def pbStartWeather(user, newWeather, *args)
    Prismfall::BattleInfo.set_by(self, :weather, user) if @field.weather != newWeather
    pf_info_pbStartWeather(user, newWeather, *args)
  end

  alias pf_info_pbStartTerrain pbStartTerrain unless method_defined?(:pf_info_pbStartTerrain)
  def pbStartTerrain(user, newTerrain, *args)
    Prismfall::BattleInfo.set_by(self, :terrain, user) if @field.terrain != newTerrain
    pf_info_pbStartTerrain(user, newTerrain, *args)
  end

  alias pf_info_pbShowAbilitySplash pbShowAbilitySplash unless method_defined?(:pf_info_pbShowAbilitySplash)
  def pbShowAbilitySplash(battler, *args)
    Prismfall::BattleInfo.saw_ability(self, battler)
    pf_info_pbShowAbilitySplash(battler, *args)
  end
end

class Battle::Move
  alias pf_info_pbDisplayUseMessage pbDisplayUseMessage unless method_defined?(:pf_info_pbDisplayUseMessage)
  def pbDisplayUseMessage(user)
    Prismfall::BattleInfo.saw_move(@battle, user, @id)
    pf_info_pbDisplayUseMessage(user)
  end
end
