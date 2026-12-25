#===============================================================================
# Prismfall Trials - 006 Event Pokemon (quest rewards, chases, boss rewards)
#-------------------------------------------------------------------------------
# Prismfall::EventMons.register(:ID, {
#   :species => :NICKIT, :level => 6, :ability => :STAKEOUT, :moves => [...],
#   :nature => :JOLLY, :ivs => 20 (or Hash), :item => :ORANBERRY, :nickname => "...",
#   :kind => :battle | :gift | :egg | :boss | :trade (with :wants => :SPECIES),
#   :field => :MEADOW, :can_run => false, :catchable => true, :on_ko => :retry,
#   :boss => { :bars => 2, :stat_mults => {...}, :breaks => {...} },   # :kind :boss
#   :joins => { :level => 12 },  # after a boss win the (stripped) Pokemon joins
#   :variants => { :sea => { :moves => [...] } },
#   :floor => 12, :promise => "...", :arrives => "...",   # a gift whose line comes later (below)
#   :fixed_level => true })      # keep :level even under the segment's band (below)
#
# Levels (Claude, 2026-12-15; balance is ours): a listed :level is a floor. A gift, a catch, a boss and a Pokemon that
# joins meet you in the band of the segment you are in: no lower than the last Warden's cap - 3 (design/WORLD.md s3, the
# encounter validator's floor). A quest done late, or one whose line opened later (the 12-14 strength floors), no
# longer hands over a Pokemon forty levels behind the party. Eggs keep theirs.
#
# :floor (Warden seals) is the line's floor from design/line_floors.json, for a gift the story gives before its line's
# act. The scene plays as written, but the Pokemon is promised (:promise, said at the hand-over) and arrives with the
# seal that allows it (:arrives, said then; to the party, or the PC when it is full).
# Event usage:
#   pf_event_battle(:ID)  -> :caught / :won / :lost / :fled   (also stores status)
#   pf_event_gift(:ID[, :variant])  -> true if added
#   pf_event_mon(:ID)     -> status Symbol or nil
#   pf_event_trade(:ID)   -> true if traded (:kind :trade, :wants a species from the party)
#===============================================================================
module Prismfall
  module EventMons
    OUTCOMES = { 1 => :won, 2 => :lost, 3 => :fled, 4 => :caught, 5 => :lost }.freeze

    def self.status(id)
      return Prismfall::Trials.store[:event_mons][id.to_sym]
    end

    def self.set_status(id, value)
      Prismfall::Trials.store[:event_mons][id.to_sym] = value
      Prismfall::Trials.refresh_map
      return value
    end

    # The segment's band starts at the last Warden's cap - 3 (none before the first seal).
    # After the story (S160) the last thing beaten was the finale, fought at the Festival's cap: 95 - 3 = 92, where the
    # post-game's wild Pokemon (92-99) and its road trainers (92-99) start. Until 2026-12-26 it stayed at Gym 18's 87,
    # and the Registry's legends listed at 84-86 met a Lv 95-100 party eight levels down.
    def self.level_floor
      return 0 if !$player || !defined?(Prismfall::GYMS)
      idx = Prismfall.next_gym_index
      return Prismfall::FESTIVAL_CAP - 3 if idx.nil? && defined?(Prismfall::FESTIVAL_CAP) && $game_switches && $game_switches[160]
      prev = idx.nil? ? Prismfall::GYMS[-1][:cap] : (idx > 0 ? Prismfall::GYMS[idx - 1][:cap] : nil)
      return prev ? prev - 3 : 0
    end

    def self.floored_level(d, level)
      return level if d[:kind] == :egg || d[:fixed_level]
      return [level.to_i, level_floor].max
    end

    # Value or difficulty Hash ({ :CASUAL => 9, :STANDARD => 10, :HARD => 12, :default => 10 }) or proc.
    def self.resolve(v)
      v = v.call if v.is_a?(Proc)
      if v.is_a?(Hash) && (v.key?(:default) || v.key?(:STANDARD))
        diff = (defined?(Prismfall::Difficulty) && Prismfall::Difficulty.respond_to?(:current)) ? Prismfall::Difficulty.current : nil
        return v[diff] || v[:default] || v[:STANDARD]
      end
      return v
    end

    def self.build(id, variant = nil, overrides = nil)
      d = get(id)
      raise ArgumentError, "Unknown event mon #{id.inspect}" if !d
      d = d.merge((d[:variants] || {})[variant] || {}) if variant
      d = d.merge(overrides) if overrides
      pkmn = Pokemon.new(d[:species], floored_level(d, resolve(d[:level]) || 5))
      pkmn.form = d[:form] if d[:form]
      pkmn.makeMale if d[:gender] == 0
      pkmn.makeFemale if d[:gender] == 1
      pkmn.shiny = true if d[:shiny]
      pkmn.nature = d[:nature] if d[:nature]
      if d[:ability]
        pkmn.ability = d[:ability]
      elsif d[:ability_index]
        pkmn.ability_index = d[:ability_index]
      end
      pkmn.item = d[:item] if d[:item]
      if d[:moves]
        pkmn.forget_all_moves
        d[:moves].each { |m| pkmn.learn_move(m) }
      end
      if d[:ivs]
        GameData::Stat.each_main do |s|
          pkmn.iv[s.id] = d[:ivs].is_a?(Hash) ? (d[:ivs][s.id] || pkmn.iv[s.id]) : d[:ivs].to_i
        end
      end
      (d[:evs] || {}).each { |stat, v| pkmn.ev[stat] = v }
      pkmn.name = _INTL(d[:nickname]) if d[:nickname]
      pkmn.poke_ball = d[:ball] if d[:ball]
      pkmn.happiness = d[:happiness] if d[:happiness]
      pkmn.obtain_text = _INTL(d[:obtain_text]) if d[:obtain_text]
      pkmn.calc_stats
      pkmn.heal
      return pkmn
    end

    #---------------------------------------------------------------------------
    # Gifts (rewards, kindness gifts, eggs)
    #---------------------------------------------------------------------------
    #---------------------------------------------------------------------------
    # What a gift costs (:cost; Reuben, 2026-12-25: "too many freebies"). Wave 2's 56 townspeople each ask one thing
    # before they hand theirs over (tools/content/plan_events.py has the count against Reborn's):
    #   { :kind => :fight }                     beat it once: no Balls, and losing costs nothing (canLose heals the party)
    #   { :kind => :item, :item => :X }         one of an item every Mart of that chapter sells; it is used up
    #   { :kind => :night } / { :kind => :day } it is only there then
    #   { :kind => :show, :type => :T }         a Pokemon of that type in the party
    # The giver says which, in their own line on the map, before the offer. ready? is what the map asks to know whether
    # to offer at all; a fight is always "ready" (the offer is the fight). A cost paid stays paid.
    #---------------------------------------------------------------------------
    def self.cost(id)
      d = get(id)
      return (d && d[:cost].is_a?(Hash)) ? d[:cost] : nil
    end

    def self.cost_paid?(id)
      return ((Prismfall::Trials.store[:event_costs] ||= {})[id.to_sym]) ? true : false
    end

    def self.ready?(id)
      c = cost(id)
      return true if !c || cost_paid?(id)
      case c[:kind]
      when :fight then return true
      when :item  then return $bag.has?(c[:item])
      when :night then return PBDayNight.isNight?
      when :day   then return !PBDayNight.isNight?
      when :show  then return $player.party.any? { |pk| pk && !pk.egg? && pk.hasType?(c[:type]) }
      end
      return true
    end

    # true once the cost is met (and taken, for an item or a fight)
    def self.pay_cost(id)
      c = cost(id)
      return true if !c || cost_paid?(id)
      return false if !ready?(id)
      case c[:kind]
      when :fight
        d = get(id)
        lv = [d[:level] || 5, level_floor].max
        setBattleRule("disablePokeBalls")
        setBattleRule("canLose")
        setBattleRule("cannotRun")
        WildBattle.start(d[:species], lv, can_override: false)
        if (OUTCOMES[$game_variables[1]] || :lost) != :won     # a loss, a draw or a flight and it is still not impressed
          $player.heal_party if $player
          return false
        end
      when :item
        return false if !$bag.remove(c[:item])
      end
      (Prismfall::Trials.store[:event_costs] ||= {})[id.to_sym] = true if %i[fight item].include?(c[:kind])
      return true
    end

    def self.gift(id, variant = nil)
      d = get(id)
      raise ArgumentError, "Unknown event mon #{id.inspect}" if !d
      return false if [:gifted, :joined, :caught, :promised].include?(status(id))
      return false if !pay_cost(id)
      if d[:floor] && Prismfall.badge_count < d[:floor]
        pbMessage(_INTL(d[:promise])) if d[:promise]
        set_status(id, :promised)
        (Prismfall::Trials.store[:event_mon_variants] ||= {})[id.to_sym] = variant if variant
        return false
      end
      pkmn = build(id, variant)
      if d[:kind] == :egg
        egg = pbGenerateEgg(pkmn.species, _INTL(d[:obtain_text] || "A gift"))
        ok = (egg) ? true : false
      elsif d[:nickname]
        # It comes with its name ("Sledge", "Lugnut"): no "Would you like to give a nickname?" (it can still be
        # renamed at any Name Rater).
        asks = $PokemonSystem.givenicknames
        $PokemonSystem.givenicknames = 1
        begin
          ok = pbAddPokemon(pkmn)
        ensure
          $PokemonSystem.givenicknames = asks
        end
      else
        ok = pbAddPokemon(pkmn)
      end
      set_status(id, :gifted) if ok
      return ok
    end

    # Promised gifts whose seal has come: each arrives (party, else the PC) with its :arrives line.
    def self.deliver_promised
      return 0 if !$player
      n = 0
      ids.each do |id|
        next if status(id) != :promised
        d = get(id)
        next if d[:floor] && Prismfall.badge_count < d[:floor]
        variant = (Prismfall::Trials.store[:event_mon_variants] || {})[id.to_sym]
        pkmn = build(id, variant)
        boxed = $player.party_full?
        next if !pbAddPokemonSilent(pkmn)
        set_status(id, :gifted)
        pbMessage(_INTL(d[:arrives])) if d[:arrives]
        pbMessage(_INTL("{1} was sent to the PC.", pkmn.name)) if boxed
        n += 1
      end
      return n
    end

    #---------------------------------------------------------------------------
    # Trades (Claude, 2026-12-20; Reuben: more content than Reborn / Rejuvenation at every point). The trader wants
    # one species (:wants, any form, not an egg or a Shadow Pokemon) from the party and gives the registered Pokemon,
    # named :nickname and owned by :ot_name. Once only. -> true if traded
    #---------------------------------------------------------------------------
    def self.trade_candidates(id)
      d = get(id)
      return [] if !$player || !d
      return $player.party.each_index.select do |i|
        pk = $player.party[i]
        !pk.egg? && pk.species == d[:wants] && !(pk.respond_to?(:shadowPokemon?) && pk.shadowPokemon?)
      end
    end

    def self.trade(id)
      d = get(id)
      raise ArgumentError, "Unknown event mon #{id.inspect}" if !d
      return false if status(id) == :traded
      can = trade_candidates(id)
      if can.empty?
        pbMessage(_INTL("You don't have a {1} with you.", GameData::Species.get(d[:wants]).name))
        return false
      end
      pbChoosePokemon(1, 2, proc { |pk| can.include?($player.party.index(pk)) })
      idx = pbGet(1)
      return false if idx.nil? || idx < 0 || !can.include?(idx)
      pkmn = build(id)
      pbStartTrade(idx, pkmn, d[:nickname] ? _INTL(d[:nickname]) : pkmn.name, _INTL(d[:ot_name] || "Trader"))
      set_status(id, :traded)
      return true
    end

    #---------------------------------------------------------------------------
    # Battles
    #---------------------------------------------------------------------------
    def self.battle(id)
      d = get(id)
      raise ArgumentError, "Unknown event mon #{id.inspect}" if !d
      return boss_battle(id) if d[:kind] == :boss
      pbMessage(_INTL(d[:intro])) if d[:intro]
      pkmn = build(id)
      setBattleRule((d[:can_run]) ? "canRun" : "cannotRun")
      setBattleRule("disablePokeBalls") if d[:catchable] == false
      setBattleRule("canLose")
      Prismfall::Trials.set_field(d[:field])
      WildBattle.start(pkmn, can_override: false)
      res = OUTCOMES[$game_variables[1]] || :lost
      $player.heal_party if res == :lost && $player
      set_status(id, (res == :won && d[:on_ko] == :lost) ? :lost : res)
      return res
    end

    # Boss battle (Prismfall Bosses when installed); after a win, the
    # Pokemon can join (:joins) as a normal Pokemon.
    def self.boss_battle(id)
      d = get(id)
      pbMessage(_INTL(d[:intro])) if d[:intro]
      if defined?(Prismfall::Bosses) && d[:boss]
        bid = "EVENT_#{id}".to_sym
        if !Prismfall::Bosses.exists?(bid)
          Prismfall::Bosses.register(bid, d[:boss].merge(:species => d[:species], :level => floored_level(d, resolve(d[:level])),
                                                         :field => d[:field], :can_lose => true))
        end
        pkmn = Prismfall::Bosses.create_pokemon(bid)
        apply_mon_overrides(pkmn, d)
        Prismfall::Bosses.start_wild(pkmn, bid, :can_lose => true)
      else
        pkmn = build(id)
        setBattleRule("cannotRun")
        setBattleRule("canLose")
        Prismfall::Trials.set_field(d[:field])
        WildBattle.start(pkmn, can_override: false)
      end
      res = OUTCOMES[$game_variables[1]] || :lost
      $player.heal_party if res == :lost && $player
      set_status(id, res)
      if res == :caught
        set_status(id, :joined)
      elsif res == :won && d[:joins] && !d[:join_choice]
        join(id)
      end
      return res
    end

    # A beaten boss joins the party (event script decides when for :join_choice).
    def self.join(id)
      d = get(id)
      raise ArgumentError, "Unknown event mon #{id.inspect}" if !d
      return false if status(id) == :joined
      ok = pbAddPokemon(build(id, nil, d[:joins] || {}))
      set_status(id, :joined) if ok
      return ok
    end

    # Moves/ability/nature of the event definition on top of a boss Pokemon.
    def self.apply_mon_overrides(pkmn, d)
      pkmn.form = d[:form] if d[:form]
      pkmn.makeMale if d[:gender] == 0
      pkmn.makeFemale if d[:gender] == 1
      pkmn.shiny = true if d[:shiny]
      pkmn.ability = d[:ability] if d[:ability]
      pkmn.ability_index = d[:ability_index] if !d[:ability] && d[:ability_index]
      pkmn.nature = d[:nature] if d[:nature]
      pkmn.item = d[:item] if d[:item]
      if d[:moves]
        pkmn.forget_all_moves
        d[:moves].each { |m| pkmn.learn_move(m) }
      end
      if d[:ivs]
        GameData::Stat.each_main do |s|
          pkmn.iv[s.id] = d[:ivs].is_a?(Hash) ? (d[:ivs][s.id] || pkmn.iv[s.id]) : d[:ivs].to_i
        end
      end
      (d[:evs] || {}).each { |stat, v| pkmn.ev[stat] = v }
      pkmn.name = _INTL(d[:nickname]) if d[:nickname]
      pkmn.calc_stats
      pkmn.heal
    end
  end
end

def pf_event_battle(id);              return Prismfall::EventMons.battle(id);        end
def pf_event_gift(id, variant = nil); return Prismfall::EventMons.gift(id, variant); end
def pf_event_ready(id);                return Prismfall::EventMons.ready?(id);        end
def pf_event_mon(id);                 return Prismfall::EventMons.status(id);        end
def pf_event_trade(id);               return Prismfall::EventMons.trade(id);         end

# A promised gift arrives with the seal that allows it.
EventHandlers.add(:prismfall_badge_awarded, :promised_event_mons,
  proc { |_n| Prismfall::EventMons.deliver_promised })
