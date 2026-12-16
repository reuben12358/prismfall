#===============================================================================
# The story reboot's Act I in the win-rate test (Claude, 2026-12-16): Gyms 1-4 and the act's rival and boss fights at
# the reboot's level caps (25 / 30 / 35 / 40), against a challenger built from what the road has by then.
#   PRISM_FIGHTS=RG1,RG2,RG3,RG4 PRISM_MODES=STANDARD ruby tools/harness/run_winrates.rb
# Loaded by run_winrates.rb. The catch pools are read from pbs/encounters.txt at run time (the best grass / cave rate
# of each species on the maps walked before the fight), so they never go stale.
#   RGn    a typical team: the starter at the cap, the catches 1-3 under it
#   RGnC   a trained team: all six at the cap
#   RGnU   an undertrained team: the starter 2 under the cap, the catches 4-6 under (what the real-battle walk of
#          Act I arrives with: tools/harness/visual/rb_ch1/020_RealBattles.rb)
#===============================================================================
module WRB
  ROAD = { :rb1 => [520, 521, 527, 528, 149],
           :rb2 => [520, 521, 527, 528, 149, 541, 552, 540, 524],
           :rb3 => [527, 528, 149, 541, 552, 540, 524, 566, 577, 578, 562, 561, 564],
           :rb4 => [541, 552, 540, 524, 566, 577, 578, 562, 561, 564, 580, 592, 581, 594, 593] }

  def self.pool(maps)
    w = Hash.new(0)
    maps.each do |m|
      data = (GameData::Encounter.get(m, 0) rescue nil)
      next if !data
      data.types.each do |type, slots|
        next if type.to_s !~ /\A(Land|Cave)/
        slots.each { |rate, species, _lo, _hi| w[species] = [w[species], rate].max }
      end
    end
    return w
  end

  UNDER = [4, 4, 5, 5, 6]
  def self.fights
    out = {}
    [[1, 25, 0, :rb1, :rg1, "Gym 1 Dorian (Grand Stage, single)"],
     [2, 30, 1, :rb2, :rg2, "Gym 2 Tamsin (Silkwood, double)"],
     [3, 35, 2, :rb3, :rg3, "Gym 3 Marisol (Water Surface, single)"],
     [4, 40, 3, :rb4, :rg4, "Gym 4 Rook (Neon Grid, single)"]].each do |n, cap, badges, pool, bag, label|
      base = { :cap => cap, :badges => badges, :size => 6, :pool => pool, :bag => bag, :stage => 1,
               :start => proc { Prismfall.gym_battle(n, :can_lose => true) } }
      out["RG#{n}"]  = base.merge(:label => "#{label}: typical team (cap #{cap}, catches 1-3 under)")
      out["RG#{n}C"] = base.merge(:label => "#{label}: all six at the cap", :offsets => [0, 0, 0, 0, 0])
      out["RG#{n}U"] = base.merge(:label => "#{label}: undertrained (starter #{cap - 2}, catches 4-6 under)",
                                  :cap => cap - 2, :lvcap => cap, :offsets => UNDER.map { |u| u - 2 })
    end
    # Gym 1's house (the townsfolk met come to watch; the reboot's Tide Stone choice moves it +-3)
    g1 = out["RG1"]
    out["RG1H"] = g1.merge(:label => "Gym 1 Dorian: typical team, good house (10 met)",
                           :start => proc { wr_house(10); Prismfall.gym_battle(1, :can_lose => true) })
    out["RG1F"] = g1.merge(:label => "Gym 1 Dorian: typical team, full house (18 met)",
                           :start => proc { wr_house(18); Prismfall.gym_battle(1, :can_lose => true) })
    rival = lambda do |key, label, cap, badges, pool, bag, type, name, ver|
      out[key] = { :label => label, :cap => cap, :badges => badges, :size => 6, :pool => pool, :bag => bag, :stage => 1,
                   :start => proc { setBattleRule("canLose"); TrainerBattle.start(type, name, ver) } }
    end
    rival.call("RR2", "Reid at Briarwick's gate (cap 30, after Gym 1)", 30, 1, :rb2, :rg2, :RIVAL_REID, "Reid", 2)
    rival.call("RT1", "Tessa on the Grey Saltings (cap 30, straight after Gym 1: a team still at 25)", 25, 1, :rb1, :rg1, :RIVAL_TESSA, "Tessa", 1)
    return out
  end
end

WR::STARTERS.each_value { |lines| lines.freeze }
WR::BAG[:rg1] = [:POTION] * 4
WR::BAG[:rg2] = [:SUPERPOTION] * 4
WR::BAG[:rg3] = [:SUPERPOTION] * 4
WR::BAG[:rg4] = [:SUPERPOTION] * 5
WRB::ROAD.each { |k, maps| WR::POOLS[k] = WRB.pool(maps) }
# PRISM_PREPARED=1: the best type answers the road has by then (rare finds included), all at the cap
WR::PREPARED[:rb1] = [:SHUPPET, :SANDYGAST, :POOCHYENA, :ROLYCOLY, :SHINX, :SPINARAK, :NICKIT]     # Ghosts, Rock, Dark
WR::PREPARED[:rb2] = [:PONYTA, :SIZZLIPEDE, :ROLYCOLY, :SQUAWKABILLY, :PIKIPEK, :LITLEO, :DODUO]      # Fire, Flying, Rock
WR::PREPARED[:rb3] = [:MAREEP, :BLITZLE, :SHINX, :SKIDDO, :DEERLING, :MORELULL, :SEWADDLE]            # Electric, Grass
WR::PREPARED[:rb4] = [:SANDYGAST, :SILICOBRA, :SKIDDO, :DEERLING, :CUBCHOO, :ROLYCOLY, :PHANTUMP]     # Ground, Grass
WRB.fights.each { |k, v| WR::FIGHTS[k] = v }

# PRISM_PLAYER_EV=1: the challenger's Pokémon carry the EVs a played team has by then (min(level x 1.5, 85) in each
# stat, what Standard trainers get) in place of none. A sensitivity check, not the default yardstick (BALANCE.md 9).
if ENV["PRISM_PLAYER_EV"] == "1"
  module WR
    class << self
      alias wrb_party party unless method_defined?(:wrb_party)
      def party(fight, starter_lines, seed)
        ps = wrb_party(fight, starter_lines, seed)
        ps.each do |pk|
          GameData::Stat.each_main { |s| pk.ev[s.id] = [(pk.level * 1.5).floor, 85].min }
          pk.calc_stats; pk.heal
        end
        return ps
      end
    end
  end
end
