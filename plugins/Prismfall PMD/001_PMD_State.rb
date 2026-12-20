#===============================================================================
# Prismfall PMD - 001 Persistent State, Act Level Caps & Rental Squad Helpers
#-------------------------------------------------------------------------------
# Marshal-safe state stored on $PokemonGlobal.pf_pmd.
#   * 100% Pokémon-only Fernveil ("Village Hidden in the Forest")
#   * Rental Hero (Personality Quiz, 12-mon pool, NO Froakie) +
#     Baby Ninja Partner (6-mon pool, NO Froakie), permanently kept at Act V!
#   * HP/PP-only PMD combat (NO Belly meter — Sitrus Berry replaces Apple).
#   * Rental Level Caps gated strictly by current Prismfall Act Upper Cap:
#       Act I (0-4 badges): 40 | Act II (5-8): 55 | Act III (9-12): 70
#       Act IV (13-16):     85 | Act V (17+):  90
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_pmd
end

module PrismfallPMD
  HUB_MAPS = [530, 531].freeze

  # Act Upper Level Cap gating (matches design/FERNVEIL_PMD_QUEST.md §2)
  ACT_LEVEL_CAPS = [
    [17, 90],  # Act V Start (17+ badges)
    [13, 85],  # Act IV (13-16 badges)
    [9,  70],  # Act III (9-12 badges)
    [5,  55],  # Act II (5-8 badges)
    [0,  40]   # Act I (0-4 badges)
  ].freeze

  # Exact 5 Rank Tiers (Naruto-style D -> C -> B -> A -> S Shinobi Ranks)
  RANKS = [
    { :id => :UNRANKED, :name => "Initiate",      :min_badges => 2,  :cap => 40 },
    { :id => :D,        :name => "D-Rank Genin",  :min_badges => 2,  :cap => 40 },
    { :id => :C,        :name => "C-Rank Scout",  :min_badges => 5,  :cap => 55 },
    { :id => :B,        :name => "B-Rank Chunin", :min_badges => 9,  :cap => 70 },
    { :id => :A,        :name => "A-Rank Jonin",  :min_badges => 13, :cap => 85 },
    { :id => :S,        :name => "S-Rank Leaf Crown", :min_badges => 17, :cap => 90 }
  ].freeze

  # 8-item compact HP/PP-only PMD Dungeon Bag (NO Apples / NO Belly!)
  DEFAULT_TOOLBOX = {
    :ORAN_BERRY   => 3,
    :SITRUS_BERRY => 2,
    :MAX_ELIXIR   => 2,
    :REVIVER_SEED => 2,
    :GRAVELEROCK  => 6,
    :SLUMBER_ORB  => 2,
    :WARP_ORB     => 2,
    :ESCAPE_ORB   => 1
  }.freeze

  ITEM_META = {
    :ORAN_BERRY   => { :name => "Oran Berry",   :desc => "Restores 100 HP." },
    :SITRUS_BERRY => { :name => "Sitrus Berry", :desc => "Restores full HP." },
    :MAX_ELIXIR   => { :name => "Max Elixir",   :desc => "Restores all move PP." },
    :REVIVER_SEED => { :name => "Reviver Seed", :desc => "Auto-revives a fainted teammate." },
    :ESCAPE_ORB   => { :name => "Escape Orb",   :desc => "Warps safely out keeping all Poké & loot." },
    :SLUMBER_ORB  => { :name => "Slumber Orb",  :desc => "Puts all foes in the room to sleep." },
    :WARP_ORB     => { :name => "Warp Orb",     :desc => "Warps all foes in the room away." },
    :GRAVELEROCK  => { :name => "Gravelerock",  :desc => "Throws a stone 6 tiles straight." }
  }.freeze

  TOOLBOX_CAPACITY = 16

  module_function

  def state
    return {} if !$PokemonGlobal
    h = ($PokemonGlobal.pf_pmd ||= {})
    h[:active]          = false if h[:active].nil?
    h[:rank]            ||= 0
    h[:rental_party]    ||= []
    h[:graduated]       = false if h[:graduated].nil?
    h[:toolbox]         ||= DEFAULT_TOOLBOX.dup
    h[:storage]         ||= {}
    h[:poke]            ||= 300
    h[:bank_poke]       ||= 0
    h[:board]           ||= []
    h[:board_stamp]     ||= nil
    h[:main_stage]      ||= 0
    h[:cleared_ranks]   ||= []
    h[:bounties_done]   ||= 0
    h[:endless_best]    ||= 0
    h[:saved_char]      ||= nil
    h
  end

  def active?
    return !!state[:active]
  end

  def rental_party
    return state[:rental_party] || []
  end

  def has_rentals?
    return rental_party.length >= 2
  end

  def graduated?
    return !!state[:graduated]
  end

  def badge_count
    return Prismfall.badge_count if defined?(Prismfall) && Prismfall.respond_to?(:badge_count)
    return ($player ? $player.badge_count : 0) rescue 0
  end

  def act_level_cap
    b = badge_count
    ACT_LEVEL_CAPS.each do |min_b, cap|
      return cap if b >= min_b
    end
    return 40
  end

  def rank_index
    return (state[:rank] || 0).to_i.clamp(0, RANKS.length - 1)
  end

  def rank_name
    return RANKS[rank_index][:name]
  end

  def toolbox_count
    return state[:toolbox].values.sum
  end

  def add_toolbox_item(sym, qty = 1)
    return false if !ITEM_META.key?(sym) || qty <= 0
    return false if toolbox_count + qty > TOOLBOX_CAPACITY
    state[:toolbox][sym] = (state[:toolbox][sym] || 0) + qty
    return true
  end

  def remove_toolbox_item(sym, qty = 1)
    cur = state[:toolbox][sym] || 0
    return false if cur < qty
    state[:toolbox][sym] = cur - qty
    state[:toolbox].delete(sym) if state[:toolbox][sym] <= 0
    return true
  end

  def heal_rentals!
    rental_party.each { |p| p.heal if p && p.respond_to?(:heal) }
  end

  # Grants EXP to a Rental Pokémon strictly clamped to the current Act Upper Level Cap!
  def grant_rental_exp!(pkmn, amount)
    return 0 if !pkmn || amount <= 0
    cap = act_level_cap
    return 0 if pkmn.level >= cap
    gained_levels = 0
    if pkmn.respond_to?(:growth_rate) && pkmn.growth_rate
      max_exp = pkmn.growth_rate.minimum_exp_for_level(cap)
      new_exp = [pkmn.exp + amount.to_i, max_exp].min
      old_lv  = pkmn.level
      pkmn.exp = new_exp
      pkmn.calc_stats if pkmn.respond_to?(:calc_stats)
      gained_levels = [pkmn.level - old_lv, 0].max
    else
      # Headless / minimal Pokemon mock support
      old_lv = pkmn.level
      while pkmn.level < cap && amount >= 100
        pkmn.level += 1
        amount -= 100
        gained_levels += 1
      end
    end
    return gained_levels
  end
end
