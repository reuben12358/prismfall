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
  ROAD = { :rb0 => [520, 521],
           :rb1 => [520, 521, 527, 528, 149],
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
    # Act I's other fights (story_reboot_ch1-4.py), each at the level the real-battle walk arrives with
    boss = lambda do |key, label, cap, lvcap, badges, pool, bag, size, start|
      out[key] = { :label => label, :cap => cap, :lvcap => lvcap, :badges => badges, :size => size, :pool => pool, :bag => bag,
                   :stage => (cap >= 16 ? 1 : 0), :start => start }
    end
    two = proc { setBattleRule("canLose"); setBattleRule(($player.able_pokemon_count >= 2) ? "2v2" : "1v2") }
    boss.call("RR1", "Ch1 Reid on the pier (Lillipup 5; the starter alone; the story goes on if you lose)", 5, 25, 0, :rb0, :none, 1,
              proc { setBattleRule("canLose"); TrainerBattle.start(:RIVAL_REID, "Reid", 1) })
    boss.call("RJ0", "Ch1 Juno's spar on Windfall Row (optional; team of three at 8)", 8, 25, 0, :rb0, :ch1, 3,
              proc { setBattleRule("canLose"); TrainerBattle.start(:RIVAL_JUNO, "Juno", 5) })
    boss.call("RHER", "Ch1 #8 the orchard Heracross (boss, Lv 10; team of three at 9)", 9, 25, 0, :rb0, :ch1, 3,
              proc { setBattleRule("canLose"); Prismfall::Bosses.wild_battle(:WINDFALL_HERACROSS) })
    boss.call("RSALT", "Ch2 #9 the salt-pans' wild pair (Drifloon 25 + Grimer 27; team at 25)", 25, 30, 1, :rb1, :rg1, 6,
              proc { setBattleRule("canLose"); Prismfall::Reboot.wild_pair([[:DRIFLOON, 25, 1], [:GRIMER, 27, 0]], :BEACH) })
    boss.call("RARI", "Ch2 #13 the Dyers' Ford Ariados (boss, Lv 27; team at 26)", 26, 30, 1, :rb2, :rg2, 6,
              proc { setBattleRule("canLose"); Prismfall::Bosses.wild_battle(:DYERS_ARIADOS) })
    boss.call("RMILA", "Ch3 the Rimewood herd beside Mila (Snover 30 + Beartic 32; team at 31)", 31, 35, 2, :rb3, :rg3, 6,
              proc { setBattleRule("canLose"); Prismfall::Reboot.partner_wild_pair([:RIVAL_MILA, "Mila", 1], [[:SNOVER, 30, 0], [:BEARTIC, 32, 0]], :SILKWOOD) })
    boss.call("RKIL", "Ch3 #15 the Gullcry Kilowattrel (boss, Lv 32; team at 33)", 33, 35, 2, :rb3, :rg3, 6,
              proc { setBattleRule("canLose"); Prismfall::Bosses.wild_battle(:GULLCRY_KILOWATTREL) })
    boss.call("RCORV", "Ch3 #17 Burglar Corvo in the Gullcry Caves (team at 33)", 33, 35, 2, :rb3, :rg3, 6,
              proc { setBattleRule("canLose"); TrainerBattle.start(:BURGLAR, "Corvo") })
    boss.call("RPOACH", "Ch3 #4 the poachers, a double (Sailor Corran + Biker Dace; team at 34)", 34, 35, 2, :rb3, :rg3, 6,
              proc { two.call; TrainerBattle.start(:SAILOR, "Corran", :BIKER, "Dace") })
    boss.call("RCABLE", "Ch3 #16 the slipway's wild pair (Lanturn 33 + Electrode 33; team at 34)", 34, 35, 2, :rb3, :rg3, 6,
              proc { setBattleRule("canLose"); Prismfall::Reboot.wild_pair([[:LANTURN, 33, 0], [:ELECTRODE, 33, 0]], :WATER_SURFACE) })
    boss.call("RVAULT", "Ch4 Plate Vault 952: Ilana + Vex, beside Rook (team at 40; the story goes on if you lose)", 40, 44, 4, :rb4, :rg4, 6,
              proc { pbRegisterPartner(:LEADER_ROOK, "Rook", 61); setBattleRule("canLose"); setBattleRule("field", :NEON_GRID)
                     r = TrainerBattle.start(:FIXER_ILANA, "Ilana", 1, :FIXER_VEX, "Vex", 2); pbDeregisterPartner; r })
    # The boss wave's Act I bosses (127, Claude 2026-12-21; Gemini places them): a team at the boss's level, from the
    # road walked by then. WVnn = the wave's nth boss of Act I, in chapter order.
    road = { 1 => [:rb1, :ch1, 4, 0], 2 => [:rb2, :rg2, 6, 1], 3 => [:rb3, :rg3, 6, 2], 4 => [:rb4, :rg4, 6, 3] }
    Prismfall::Bosses.ids.select { |i| i.to_s =~ /\AWAVE_C0[1-4]_/ }.sort.each_with_index do |id, k|
      ch = id.to_s[/WAVE_C(\d+)/, 1].to_i
      d = Prismfall::Bosses.get(id)
      pool, bag, size, badges = road[ch]
      boss.call(format("WV%02d", k + 1), "Ch#{ch} wave boss #{d[:species]} (Lv #{d[:level]}; team of #{size} at #{d[:level]})",
                d[:level], [25, 30, 35, 40][ch - 1], badges, pool, bag, size,
                proc { setBattleRule("canLose"); Prismfall::Bosses.wild_battle(id) })
    end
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

# The reboot's Acts II-III (story_reboot_ch5-12.py): its new trainer fights, each at the cap in force (re-keyed below)
# on the field the scene sets, and the two side stories with their own five (028_Interludes.rb loadouts 7 and 8).
[["R5ROM", :RIVAL_ROMAN, "Roman", 1, 4, :DESERT, "Ch5 Roman's wall, Sunbleach Flats (Desert; the story goes on if you lose)"],
 ["R6JUN", :RIVAL_JUNO, "Juno", 6, 5, :SWAMP, "Ch6 Juno on Wormwood Lea (Swamp; the story goes on if you lose)"],
 ["R6VEX", :FIXER_VEX, "Vex", 3, 5, :CORROSIVE_MIRE, "Ch6 Vex at the Mirefen Infirmary (Corrosive Mire)"],
 ["R7DAR", :RADICAL_DARO, "Daro", 1, 6, :VOLCANIC, "Ch7 Daro at the Forge gate (Volcanic)"],
 ["R9HOL", :COMMANDER_HOLLIS, "Hollis", 1, 8, :MEADOW, "Ch9 the siege: Hollis at the Vault (Meadow)"],
 ["R9ROM", :RIVAL_ROMAN, "Roman", 2, 8, :CITY, "Ch9 the siege: Roman at the gates (City)"],
 ["R10TES", :RIVAL_TESSA, "Tessa", 2, 9, :SNOWY_MOUNTAIN, "Ch10 Tessa's split, the Whalebone Road (Snowy Mountain; the story goes on if you lose)"],
 ["R11SOL", :DOCTOR_SOLIS, "Dr. Solis", 1, 10, :MOUNTAIN, "Ch11 Dr. Solis on the Windcutter (Mountain)"]
].each do |key, tt, nm, v, b, field, label|
  WR::FIGHTS[key] = WR4.story(tt, nm, v, b, 0, field, label)
end
pov = lambda do |key, n, tt, nm, v, b, field, label|
  WR::FIGHTS[key] = { :label => label, :cap => 0, :badges => b, :size => 1, :field => field, :foe => proc { [tt, nm, v] }, :r4 => true,
                      :start => proc {
                        Prismfall::Interlude.start(n)
                        setBattleRule("canLose"); setBattleRule("field", field)
                        r = TrainerBattle.start(tt, nm, v)
                        Prismfall::Interlude.finish
                        r
                      } }
end
pov.call("R7REID", 7, :RADICAL_DARO, "Radical Squad", 2, 7, :VOLCANIC, "Ch7 side story: Reid's five (Lv 49) and Daro's squad (Volcanic; scripted to go on either way)")
pov.call("R11MILA", 8, :FIXER_VEX, "Vex", 4, 10, :STORMFRONT, "Ch11 side story: Mila's five (Lv 64) and Vex on the Spire roof (Stormfront; goes on either way)")
# The three trainers Mila meets on the way up (found walking Chapter 11, 2026-12-26: they are the Spire's own, at Chapter 12's
# levels, against her fixed five). Each from full health here; in the game they come one after another on her one bag.
pov.call("R11NIM",   8, :SUPERNERD,     "Nim",   0, 10, :STORMFRONT, "Ch11 side story: Mila's five and Super Nerd Nim (Spire 1F)")
pov.call("R11SKYE",  8, :BIRDKEEPER,    "Skye",  0, 10, :STORMFRONT, "Ch11 side story: Mila's five and Bird Keeper Skye (Spire 2F)")
pov.call("R11GALEN", 8, :COOLTRAINER_M, "Galen", 0, 10, :STORMFRONT, "Ch11 side story: Mila's five and Cool Trainer Galen (Spire 2F)")

# Acts IV-V (story_reboot_ch13-20.py, 2026-12-20): the boss and rival fights, each on the field its scene sets, with
# the badges held when it comes (the chapter's gym comes after it). Two foes at once is a double, as in the game.
# The finale's tag battle is measured with Reid beside you (Prismfall::Reboot.finale_partner's first pick).
duo = lambda do |key, foes, b, field, label|
  WR::FIGHTS[key] = { :label => label, :cap => 0, :badges => b, :size => 6, :field => field, :double => true,
                      :foe => proc { foes[0, 3] }, :r4 => true,
                      :start => proc {
                        setBattleRule("canLose"); setBattleRule("double"); setBattleRule("field", field) if field
                        TrainerBattle.start(*foes)
                      } }
end
[["R13ILA", :FIXER_ILANA, "Ilana", 2, 12, :VOLCANIC, "Ch13 Ilana at the Forge (Volcanic)"],
 ["R14JUN", :RIVAL_JUNO, "Juno", 7, 13, :HOLLOW_CATHEDRAL, "Ch14 Juno in the Hollow Cathedral"],
 ["R15ROM", :RIVAL_ROMAN, "Roman", 3, 14, :FACTORY, "Ch15 Roman at the Cogworks (Factory; the story goes on if you lose)"],
 ["R16VEX", :FIXER_VEX, "Vex", 5, 15, :NEW_MOON, "Ch16 Vex in the Drowned Cathedral (New Moon)"],
 # after Gym 18 (story_reboot_ch18 step 0 is Sigrun), so the player has 18 badges and the cap is 95. Until 2026-12-26 these
 # were measured at 17 badges against four Pokemon each.
 ["R18KAEL", :ASHKAAR_OFFICER, "Ember-Marshal Kael", 0, 18, :GLASS_DUNES, "Ch18 Ember-Marshal Kael (Glass Dunes)"],
 ["R18YRSA", :ISENMAR_OFFICER, "Flood-Marshal Yrsa", 0, 18, :GLASS_DUNES, "Ch18 Flood-Marshal Yrsa (Glass Dunes)"],
 ["R20ORIN", :DIRECTOR_ORIN, "Orin", 1, 18, :PRISM_ARENA, "Ch20 Director Orin (Prism Arena)"],
 ["R20ORIN_R", :DIRECTOR_ORIN, "Orin", 2, 18, :PRISM_ARENA, "Ch20 Director Orin, Ruin Route (Prism Arena)"],
 ["R17ILA_R", :FIXER_ILANA, "Ilana", 3, 17, :FAIRY_TALE, "Ch17 Ilana on the Cloister steps, Ruin Route (Fairy Tale)"],
 ["R19JUN_R", :RIVAL_JUNO, "Juno", 8, 18, :MOUNTAIN, "Ch19 Juno at the Eighteen Gates, Ruin Route (Mountain)"],
 ["R19HAR_R", :CHAMPION_HARLAN, "Harlan", 2, 18, :PRISM_ARENA, "Ch19 Harlan and Zygarde Complete, Ruin Route (Prism Arena)"],
 # the Wardens' last stands on the Ruin Route (Core 038/078): each bout on its own; in the game they come back to back
 ["RG1BAS_R", :LEADER_BASTIAN, "Bastian", 96, 13, :DARK_CRYSTAL, "Ruin last stand: Bastian (Dark Crystal)"],
 ["RG2YSO_R", :LEADER_YSOLDE, "Ysolde", 96, 14, :HOLLOW_CATHEDRAL, "Ruin last stand: Ysolde (Hollow Cathedral; upright here, inverted in the game)"],
 ["RG4TAM_R", :LEADER_TAMSIN, "Tamsin", 96, 17, :SILKWOOD, "Ruin last stand: Tamsin (Silkwood)"],
 ["RG4JUN_R", :RIVAL_JUNO, "Juno", 96, 17, :FLOWER_GARDEN, "Ruin last stand: Juno and Ogerpon (Flower Garden)"],
 ["RG6DOR_R", :LEADER_DORIAN, "Dorian", 96, 18, :GRAND_STAGE, "Ruin last stand: Dorian (Grand Stage)"],
 ["RG6KAI_R", :LEADER_KAITO, "Kaito", 96, 18, :COLOSSEUM, "Ruin last stand: Kaito, Mega Lucario (Colosseum)"]
].each do |key, tt, nm, v, b, field, label|
  WR::FIGHTS[key] = WR4.story(tt, nm, v, b, 0, field, label)
end
duo.call("R15HOLROM", [:COMMANDER_HOLLIS, "Hollis", 2, :RIVAL_ROMAN, "Roman", 4], 14, :FACTORY, "Ch15 Hollis and Roman (Factory, double)")
duo.call("R15HOLMAG", [:COMMANDER_HOLLIS, "Hollis", 2, :LEADER_MAGNUS, "Magnus", 50], 14, :FACTORY, "Ch15 Hollis and Magnus (Factory, double)")
duo.call("R16ROMTES", [:RIVAL_ROMAN, "Roman", 5, :RIVAL_TESSA, "Tessa", 3], 15, :NEW_MOON, "Ch16 Roman and Tessa (New Moon, double)")
duo.call("R16REIMIL", [:RIVAL_REID, "Reid", 4, :RIVAL_MILA, "Mila", 2], 15, :NEW_MOON, "Ch16 Reid and Mila (New Moon, double)")
duo.call("R20TESMIL", [:RIVAL_TESSA, "Tessa", 4, :RIVAL_MILA, "Mila", 4], 18, :PRISM_ARENA, "Ch20 Ruin Route: Tessa and Mila (Prism Arena, double)")
duo.call("R20REIROM", [:RIVAL_REID, "Reid", 6, :RIVAL_ROMAN, "Roman", 6], 18, :PRISM_ARENA, "Ch20 Ruin Route: Reid and Roman (Prism Arena, double)")
duo.call("R19HOLAST_R", [:COMMANDER_HOLLIS, "Hollis", 4, :CAPTAIN_ASTRID, "Astrid", 2], 18, :MOUNTAIN, "Ch19 Hollis and Astrid at the Eighteen Gates, Ruin Route (Mountain, double)")
# Ch19, the Festival (Core 082-084): anybody the web can send. FW_REID as they come in the first three rounds (their ace on two
# bars), FWF_REID in the final (their Hard team, three bars). The rivals' three stages (Bosses 123) aren't staged here: all six at once.
Prismfall::FestivalWeb::PEOPLE.each do |who, d|
  tt, nm, v = d[:trainer]
  { "FW" => [2, 0], "FWF" => [4, (who == :HARLAN) ? 0 : 100] }.each do |key, (n, more)|
    WR::FIGHTS["#{key}_#{who}"] = WR4.story(tt, nm, v, 18, 0, :PRISM_ARENA, "Ch19 #{nm}, #{n == 4 ? 'the final' : 'the first rounds'} (Prism Arena)").merge(
      :start => proc {
        setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
        begin
          Prismfall::FestivalWeb.fighting = n
          TrainerBattle.start(tt, nm, v + (Prismfall::Difficulty.standard? ? more : 0))
        ensure
          Prismfall::FestivalWeb.fighting = nil
        end
      })
  end
end
WR::FIGHTS["R20TAG"] = WR4.tag(:RIVAL_REID, "Reid", 98, [:DOCTOR_SOLIS, "Dr. Solis", 2, :FIXER_ILANA, "Ilana", 4], 18, 0,
                               :PRISM_ARENA, "Ch20 the tag battle: Reid beside you vs Dr. Solis and Ilana (Prism Arena)")

# The Eighteenth Door (v8's 1E): you send your partner up to the stands and take the two of them alone, one after the other, on
# one team and no rest between. R20SOL and R20ILA are each fight from full health, to see which of the two is the wall.
door = { :SOL => [:DOCTOR_SOLIS, "Dr. Solis", 3], :ILA => [:FIXER_ILANA, "Ilana", 5] }
door.each { |k, foe| WR::FIGHTS["R20#{k}"] = WR4.story(*foe, 18, 0, :PRISM_ARENA, "Ch20 the Eighteenth Door: #{foe[1]} on her own, you at full health (Prism Arena)") }
WR::FIGHTS["R20DOOR"] = WR4.story(*door[:SOL], 18, 0, :PRISM_ARENA, "Ch20 the Eighteenth Door: Dr. Solis, then Ilana, one team, no rest (Prism Arena)").merge(
  :start => proc {
    door.values.all? { |foe| setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA); TrainerBattle.start(*foe) }
  })

# Early Faces (Trials 020, 2026-12-22): later characters fought early, all optional. Ch3's is one dragon far over the
# team's level and is meant to be lost; the tag has Kaito beside you.
def pbReceiveItem(_item, *_a); return true; end     # their parting gifts: nothing to show here
WR::FIGHTS["EF_SIGRUN"] = { :label => "Ch3 Sigrun on the Gullcry cliffs (one Salamence, Lv 50; team at 34)", :lvcap => 35, :cap => 34, :badges => 2,
                            :size => 6, :pool => :rb3, :bag => :rg3, :stage => 1, :start => proc { Prismfall::EarlyFaces.fight(:sigrun) } }
[["EF_ANJA", :anja, 4, :DESERT, "Ch5 Anja in Duneholt, melting (Desert)"],
 ["EF_NYX", :nyx, 5, :NEW_MOON, "Ch6 Somebody in the Dark, Mirefen (New Moon)"],
 ["EF_STONE", :stonework, 7, :COLOSSEUM, "Ch8 Magnus and Bastian, Kaito beside you (Colosseum, tag)"],
 ["EF_CELEST", :celestine, 9, :FAIRY_TALE, "Ch10 Celestine's story (Fairy Tale)"],
 ["EF_HARLAN", :harlan, 10, nil, "Ch11 Harlan's Zygarde at ten percent"]
].each do |key, id, b, field, label|
  WR::FIGHTS[key] = { :label => label, :cap => 0, :badges => b, :size => 6, :field => field, :r4 => true, :double => id == :stonework,
                      :foe => proc { [*Prismfall::EarlyFaces::FIGHTS[id][:foes][0], 5] }, :start => proc { Prismfall::EarlyFaces.fight(id) } }
end

# The Ruin Route's patrols (Core 088, 2026-12-23): two at once, on a road of that chapter. PAT<ch>, and PAT<ch>H with the type the
# test's teams use most already known (the worst case: a one-type player). The fourth patrol's third trainer comes after, on its own: PATT.
{ 13 => [773, :MOUNTAIN], 15 => [801, :DESERT], 17 => [841, :SILKWOOD], 18 => [872, :MOUNTAIN] }.each do |ch, (map, field)|
  { "" => nil, "H" => :known }.each do |tail, known|
    WR::FIGHTS["PAT#{ch}#{tail}"] = { :label => "Ch#{ch} Ruin: a patrol#{known ? ', and they know what you use' : ''} (#{field}, double)", :cap => 0, :badges => ch - 1, :size => 6, :field => field, :r4 => true, :double => true,
                                      :foe => proc { [:WARDGUARD, "Aldous", 0] },
                                      :start => proc {
                                        $game_variables[102] = ch
                                        $game_map.define_singleton_method(:map_id) { map }
                                        r = Prismfall::RuinPatrols
                                        r.book[:hits].clear
                                        if known
                                          best = $player.party.flat_map(&:moves).select { |m| m.power.to_i > 1 }.map(&:type).tally.max_by { |_t, n| n }
                                          r::HEARD_FROM.times { r.hit(best[0]) } if best
                                        end
                                        setBattleRule("canLose"); setBattleRule("field", field)
                                        r.fight(*r.team.first(2))
                                      } }
  end
end

# The people on the road who come back on Ruin (Core 089, 2026-12-23): RET<ch> two of them at once, RET<ch>1 one on their own. Who, by the map
# they stand on: [trainer type, name, version].
{ 14 => [780, :STONE, :MOUNTAIN, [:HIKER, "Gunnar"], [:COOLTRAINER_F, "Rosalind"]], 16 => [403, :IRON, nil, [:FOREMAN, "Briggs"], [:SCIENTIST, "Pask"]],
  18 => [634, :PIXIE, :MEADOW, [:AROMALADY, "Melisande"], [:FISHERMAN, "Aylmer"]], 19 => [520, :PIXIE, nil, [:YOUNGSTER, "Pim"], [:LASS, "Dory"]] }.each do |ch, (map, plate, field, *who)|
  [2, 1].each do |n|
    WR::FIGHTS["RET#{ch}#{(n == 1) ? '1' : ''}"] = { :label => "Ch#{ch} Ruin: #{who.first(n).map(&:last).join(' and ')} again (#{n})", :cap => 0, :badges => ch - 1, :size => 6, :field => field, :r4 => true, :double => n == 2,
                                                      :foe => proc { [:WARDGUARD, "Aldous", 0] },
                                                      :start => proc {
                                                        $game_variables[102] = ch
                                                        $game_map.define_singleton_method(:map_id) { map }
                                                        r = Prismfall::RuinReturns
                                                        hs = who.first(n).map { |t, nm| { :type => t, :name => nm, :version => 0, :met => true, :plate => plate } }
                                                        foes = [r.build(hs[0], n)]
                                                        foes << r.build(hs[1], n, foes[0]) if n == 2
                                                        setBattleRule("canLose"); setBattleRule("double") if n == 2
                                                        setBattleRule("field", field) if field
                                                        r.fight(foes)
                                                      } }
  end
end

# Ordinary road trainers (2026-12-18). The fought walk of Acts II-III (020_RealBattles.rb) lost 52% of its first tries
# against the ordinary trainers of the Snowy Mountain roads and 0-7% on most other fields, with the party above them
# in level. These cells put the same trainers in front of the test's typical team at the cap in force, on their road's
# field: RT_<name>. The last four are the yardstick: roads of the same chapters on other fields.
[["RT_HALVAR", :POKEMONRANGER_M, "Halvar", 9, :SNOWY_MOUNTAIN, "Ch10 the Hoarwood"],
 ["RT_STYR", :BLACKBELT, "Styr", 9, :SNOWY_MOUNTAIN, "Ch10 Frostfang Pass"],
 ["RT_DAGNY", :COOLTRAINER_F, "Dagny", 9, :SNOWY_MOUNTAIN, "Ch10 Frostfang Pass"],
 ["RT_BJARNE", :HIKER, "Bjarne", 9, :SNOWY_MOUNTAIN, "Ch10 Frostfang Pass"],
 ["RT_ESKIL", :COOLTRAINER_M, "Eskil", 10, :SNOWY_MOUNTAIN, "Ch11 the Thane's Sled-Road"],
 ["RT_HALLVARD", :HIKER, "Hallvard", 10, :SNOWY_MOUNTAIN, "Ch11 the Thane's Sled-Road"],
 ["RT_THORA", :SCIENTIST, "Thora", 10, :SNOWY_MOUNTAIN, "Ch11 the Thane's Sled-Road"],
 ["RT_GARROD", :SUPERNERD, "Garrod", 8, :SCRAPYARD, "Ch9 the Tailings"],
 ["RT_ROSAMUND", :LADY, "Rosamund", 8, :FAIRY_TALE, "Ch9 the Briarway"],
 ["RT_FERRO", :ENGINEER, "Ferro", 11, :STORMFRONT, "Ch12 Conductors' Causeway"],
 ["RT_ODILON", :PAINTER, "Odilon", 11, :MIRROR_ARENA, "Ch12 Mirror Mere"]
].each do |key, tt, nm, b, field, where|
  WR::FIGHTS[key] = WR4.story(tt, nm, 0, b, 0, field, "#{where}: road trainer #{nm} (#{field})")
end

# Acts IV-V (2026-12-19): every ordinary trainer the start-to-finish fought run met on the reboot's road from Chapter 13
# on, each on their road's field with the badges the run had there: RT<chapter>_<name>. (The run's own party had
# turned into three Ice types by then, so its losses to Ashkaar's fire roads say little; these cells are the measure.)
[["RT13_BRACE82", :ENGINEER, "Brace", 82, 12, :MOUNTAIN, "Ch13 The Vertebrae"],
 ["RT13_ANSELM81", :HIKER, "Anselm", 81, 12, :MOUNTAIN, "Ch13 The Vertebrae"],
 ["RT13_OPALINE", :LADY, "Opaline", 0, 12, :DESERT, "Ch13 Cragholm"],
 ["RT13_GRANE", :MERIDIAN_DIRECTORATE, "Grane", 0, 13, :DARK_CRYSTAL, "Ch13 Darkglass Mine"],
 ["RT13_TULL", :MERIDIAN_DIRECTORATE, "Tull", 0, 13, :DARK_CRYSTAL, "Ch13 Darkglass Mine B1F"],
 ["RT14_GUNNAR", :HIKER, "Gunnar", 0, 13, :SNOWY_MOUNTAIN, "Ch14 The Jawbone Ridge"],
 ["RT14_ROSALIND", :COOLTRAINER_F, "Rosalind", 0, 13, :SNOWY_MOUNTAIN, "Ch14 The Jawbone Ridge"],
 ["RT14_BRASK", :COOLTRAINER_M, "Brask", 0, 13, :SNOWY_MOUNTAIN, "Ch14 The Jawbone Ridge"],
 ["RT14_WENNA", :CHANNELER, "Wenna", 0, 14, :INVERSE, "Ch14 The Noonless Road"],
 ["RT14_ILSE", :CHANNELER, "Ilse", 0, 14, :INVERSE, "Ch14 The Noonless Road"],
 ["RT14_FARADAY", :GENTLEMAN, "Faraday", 0, 14, :CAVE, "Ch14 Barrow of the Wardens"],
 ["RT15_HALE", :SCIENTIST, "Hale", 0, 14, :WASTELAND, "Ch15 The Slag Mesa"],
 ["RT15_RIGG", :ROCKER, "Rigg", 0, 14, :WASTELAND, "Ch15 The Slag Mesa"],
 ["RT15_RATCHET", :BIKER, "Ratchet", 0, 14, :WASTELAND, "Ch15 The Slag Mesa"],
 ["RT15_DOYLE", :ENGINEER, "Doyle", 0, 14, :WASTELAND, "Ch15 The Slag Mesa"],
 ["RT15_MAEVE", :ENGINEER, "Maeve", 0, 14, :CITY, "Ch15 The Smokestack Parade"],
 ["RT15_ILKLEY", :SCIENTIST, "Ilkley", 0, 14, :CITY, "Ch15 The Smokestack Parade"],
 ["RT15_PENROSE", :MERIDIAN_DIRECTORATE, "Penrose", 0, 14, :CITY, "Ch15 The Smokestack Parade"],
 ["RT15_CARDEW", :GENTLEMAN, "Cardew", 0, 14, :FACTORY, "Ch15 Cogsworth"],
 ["RT15_DELPHINE", :COOLTRAINER_F, "Delphine", 0, 14, :FACTORY, "Ch15 Cogsworth"],
 ["RT15_OYELARAN", :FOREMAN, "Oyelaran", 0, 14, :FACTORY, "Ch15 Strade Works - Foundry Floor"],
 ["RT17_SILAS81", :MOON_BROKER, "Silas", 81, 16, :NEW_MOON, "Ch17 The Throat"],
 ["RT17_OSRIC81", :LANTERN_ACOLYTE, "Osric", 81, 16, :NEW_MOON, "Ch17 The Throat"],
 ["RT17_STEN", :HARPOONER, "Sten", 0, 16, :CAVE, "Ch17 The Blindwater"],
 ["RT17_TANSY81", :LAMP_RUNNER, "Tansy", 81, 16, :CRYSTAL_CAVERN, "Ch17 The Blindwater"],
 ["RT17_ALDOUS81", :WARDGUARD, "Aldous", 81, 16, :CAVE, "Ch17 The Blindwater"],
 ["RT17_JASPER81", :BUGCATCHER, "Jasper", 81, 16, :CAVE, "Ch17 Mothwell"],
 ["RT17_HATTIE81", :PICNICKER, "Hattie", 81, 16, :CAVE, "Ch17 Mothwell"],
 ["RT17_BROME81", :THORNWATCH, "Brome", 81, 16, :SILKWOOD, "Ch17 The Gloamwood Verge"],
 ["RT17_MALLORY", :MERIDIAN_DIRECTORATE, "Mallory", 0, 16, :WILDFIRE, "Ch17 The Gloamwood Verge"],
 ["RT18_ISOLDE", :COOLTRAINER_F, "Isolde", 0, 17, :DRAGONS_DEN, "Ch18 The Gloamwood"],
 ["RT18_SOLDIER", :ISENMAR_SOLDIER_F, "Soldier", 0, 17, :FAIRY_TALE, "Ch18 The Gloamwood"],
 ["RT18_SOLDIER1", :ASHKAAR_SOLDIER_M, "Soldier", 1, 17, :SNOWY_MOUNTAIN, "Ch18 The Thornwar Marches"],
 ["RT18_SOLDIER1_ERM", :ISENMAR_SOLDIER_M, "Soldier", 1, 17, :SNOWY_MOUNTAIN, "Ch18 The Thornwar Marches"],
 ["RT18_SOLDIER1_ERF", :ASHKAAR_SOLDIER_F, "Soldier", 1, 17, :SNOWY_MOUNTAIN, "Ch18 The Thornwar Marches"],
 ["RT18_GARROK", :ASHKAAR_SOLDIER, "Garrok", 0, 17, :SNOWY_MOUNTAIN, "Ch18 The Thornwar Marches"],
 ["RT18_VHARN", :ASHKAAR_EMBER_RIDER, "Vharn", 0, 17, :DRAGONS_DEN, "Ch18 The Wyrmspine"],
 ["RT18_ASHILD", :ASHKAAR_EMBER_RIDER, "Ashild", 0, 17, :DRAGONS_DEN, "Ch18 The Wyrmspine"],
 ["RT18_KESSA", :ASHKAAR_EMBER_RIDER, "Kessa", 0, 17, :DRAGONS_DEN, "Ch18 The Wyrmspine"],
 ["RT18_CAPTAIN", :ASHKAAR_OFFICER, "Captain", 0, 17, :DRAGONS_DEN, "Ch18 The Wyrmspine"],
 ["RT18_HJALAMA", :COOLCOUPLE, "Hjal & Ama", 0, 18, :DEEP_EARTH, "Ch18 Wyrmscar Rift"],
 ["RT18_SOLDIER2", :ASHKAAR_SOLDIER_M, "Soldier", 2, 18, :DEEP_EARTH, "Ch18 Wyrmscar Rift"],
 ["RT18_EMBERMARSH", :ASHKAAR_OFFICER, "Ember-Marshal Kael", 0, 18, :GLASS_DUNES, "Ch18 The Rimed Sands"],
 ["RT18_FLOODMARSH", :ISENMAR_OFFICER, "Flood-Marshal Yrsa", 0, 18, :WATER_SURFACE, "Ch18 The Rimed Sands"],
 ["RT19_KIRI", :STREAMER, "Kiri", 0, 18, :GRAND_STAGE, "Ch19 The Coronation Road"]
].each do |key, tt, nm, v, b, field, where|
  WR::FIGHTS[key] = WR4.story(tt, nm, v, b, 0, field, "#{where}: road trainer #{nm} (#{field})")
end

# The Eighteen (Bosses 122, 2026-12-19): the reboot's last fight, three teams of six Arceus forms, each a one-break
# boss. The party is healed before each team, so each is its own cell.
# On the Altar Floor since 2026-12-27; E18N_* is the same fight with no field, as it was.
[["TIDE", "the Tide"], ["ECLIPSE", "the Eclipse"], ["DAWN", "the Dawn"]].each_with_index do |(key, nm), i|
  WR::FIGHTS["E18N_#{key}"] = WR4.story(:ARCEUS_CHORUS, nm, 0, 18, 0, nil, "Ch20 the Eighteen: Arceus of #{nm} (no field)")
  WR::FIGHTS["E18_#{key}"] = WR4.story(:ARCEUS_CHORUS, nm, 0, 18, 0, :ALTAR_FLOOR, "Ch20 the Eighteen: Arceus of #{nm} (the Altar Floor)").merge(
    :start => proc { setBattleRule("canLose"); setBattleRule("field", :ALTAR_FLOOR); setBattleRule("fieldStage", i + 1); TrainerBattle.start(:ARCEUS_CHORUS, nm, 0) })
end

# The Trio Keepers (Bosses 125, 2026-12-19): an optional gauntlet of three. Gemini put them at Pilgrim's Rest, which
# opens in Chapter 19, so they are measured one Keeper a cell at 18 badges (cap 95; until 2026-12-26 at 16 badges with
# teams eight levels lower), the party healed for each (the gauntlet itself heals only on Casual).
[["TRIO_KNOW", "Knowledge"], ["TRIO_EMO", "Emotion"], ["TRIO_WILL", "Willpower"]].each do |key, nm|
  WR::FIGHTS[key] = WR4.story(:TRIO_KEEPER, nm, 0, 18, 0, nil, "Trio Keeper of #{nm}")
  WR::FIGHTS[key + "_R"] = WR4.story(:TRIO_KEEPER, nm, 1, 18, 0, nil, "Trio Keeper of #{nm} (Ruin Route)")
end

# Acts II-V (winrates_r4.rb): its story, rival and boss fights carry the level caps of 2026-11-26. The caps were
# redone on 2026-12-14 (design/LEVEL_CURVE.md), so each fight's challenger is re-keyed to the cap in force with that
# many badges (the next gym's cap). With 18 badges: the Festival's bracket, final and hijack are fought under its
# enforced rule of 95 (Festival::RULESETS), whatever the foe's ace; the Toll, straight after Sigrun, stays at 90; the
# post-game Arceus fights stay at 100.
# The Wardens (G4-G18) already read their cap from Prismfall.gym.
module WRB
  REKEYED = {}
  def self.rekey
    WR::FIGHTS.each do |key, f|
      next if !f[:r4] || key =~ /\AG\d+\z/
      b = f[:badges].to_i
      old = f[:cap]
      ace = begin
        tt, nm, v = f[:foe].call
        (tt && tt != :NONE) ? GameData::Trainer.get(tt, nm, v).pokemon.map { |pk| pk[:level] }.max : nil
      rescue StandardError
        nil
      end
      cap = if b < 18 then Prismfall.gym(b + 1)[:cap]
            elsif key.to_s =~ /\AARC/ then old
            elsif key.to_s == "TOLL" then 90
            else 95
            end
      f[:cap] = cap
      REKEYED[key] = [b, old, cap, ace]
    end
  end
end
WRB.rekey
if ENV["PRISM_SHOW_REKEY"] == "1"
  WR::FIGHTS.each do |key, f|   # the Wardens too, for the tables (tools/audit/boss_table.py): cap unchanged
    next if WRB::REKEYED[key] || key !~ /\AR?G\d+\z/ || !f[:cap] || !f[:foe]
    ace = begin
      tt, nm, v = f[:foe].call
      GameData::Trainer.get(tt, nm, v).pokemon.map { |pk| pk[:level] }.max
    rescue StandardError
      nil
    end
    WRB::REKEYED[key] = [f[:badges].to_i, f[:cap], f[:cap], ace]
  end
  WRB::REKEYED.each { |k, (b, old, cap, ace)| puts format("REKEY %-6s badges %2d  cap %3d -> %3d  foe ace %s", k, b, old, cap, ace || "-") }
end

