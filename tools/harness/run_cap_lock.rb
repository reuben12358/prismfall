#===============================================================================
# Prismfall Core - headless test of the Cap Lock (042_CapLock.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_cap_lock.rb
# A fight you come back to keeps pace with your cap from Act II on: Bob of Lantern Isle (pinned to Lv 56) early, at
# home and late, on every difficulty and after the Champion; an ordinary trainer first fought at one cap and fought
# again at a higher one (default moves relearned, set IVs kept); the same trainer somewhere new; Act I left alone;
# every first fight as built; the Festival's Lv 100 field; the note kept in the save; a levelled fight through the
# real engine.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def badges!(n)
  $player.badges.length.times { |i| $player.badges[i] = false }
  n.times { |i| $player.badges[i] = true }
end

def levels(tr)
  return tr ? tr.party.map(&:level) : nil
end

def pbs_levels(type, name, version)
  d = GameData::Trainer.try_get(type, name, version)
  return d ? d.pokemon.map { |p| p[:level].to_i } : nil
end

def fresh_save!
  $prismfall = Prismfall::SaveState.new
  Prismfall.set_difficulty(:STANDARD)
end

Harness.new_game_state
fresh_save!
CL = Prismfall::CapLock
check("Act II starts at Rook's cap, Lv 44", CL.act_two_cap == 44, CL.act_two_cap.inspect)

# Bob: pinned to the cap he was built for
CL.map_override = 658   # Lantern Isle
bob = pbs_levels(:SAILOR, "Bob", 0)
check("Bob is pinned to the Brann cap, Lv 56", CL.home_cap(:SAILOR, "Bob", 0) == 56)
badges!(6)
check("at cap 52 (Lantern Isle opens) he's as built: #{bob.inspect}", levels(pbLoadTrainer(:SAILOR, "Bob", 0)) == bob)
badges!(7)
check("at cap 56 he's as built", levels(pbLoadTrainer(:SAILOR, "Bob", 0)) == bob)
fresh_save!
badges!(11)
tr = pbLoadTrainer(:SAILOR, "Bob", 0)
check("walk past him and come back at cap 72: 16 levels up even on a first fight: #{levels(tr).inspect}",
      levels(tr) == bob.map { |l| l + 16 })
check("  same crew, names, moves and items",
      tr.party.map { |p| [p.species, p.name, p.moves.map(&:id), p.item_id] } ==
        GameData::Trainer.get(:SAILOR, "Bob", 0).pokemon.map { |d| [d[:species], d[:real_name], d[:moves], d[:item]] })
fresh = tr.party.map { |p| q = p.clone; q.calc_stats; [q.totalhp, q.attack, q.speed] }
check("  stats are the new level's, at full HP",
      tr.party.each_with_index.all? { |p, i| [p.totalhp, p.attack, p.speed] == fresh[i] && p.hp == p.totalhp })
check("  Jellyfish is still female", tr.party.find { |p| p.species == :JELLICENT }&.female?)
Prismfall.set_difficulty(:HARD)
hard = pbs_levels(:SAILOR, "Bob", 100)
check("Hard: his Hard team, 16 up", levels(pbLoadTrainer(:SAILOR, "Bob", 0)) == hard.map { |l| l + 16 })
Prismfall.set_difficulty(:CASUAL)
casual = pbs_levels(:SAILOR, "Bob", 200)
check("Casual: his Casual team, 16 up", levels(pbLoadTrainer(:SAILOR, "Bob", 0)) == casual.map { |l| l + 16 })
Prismfall.set_difficulty(:HARD)
badges!(18)
Prismfall::LevelCap.unlock_finale!
check("after the Champion (cap 100) the Hard team tops out at Lv 100",
      levels(pbLoadTrainer(:SAILOR, "Bob", 0)) == hard.map { |l| [l + 44, 100].min },
      levels(pbLoadTrainer(:SAILOR, "Bob", 0)).inspect)
Prismfall::LevelCap.lock_finale!

# An ordinary trainer: lose at one cap, come back at a higher one
fresh_save!
CL.map_override = 602   # Candle Down
aldous = GameData::Trainer.get(:GENTLEMAN, "Aldous", 0)
built = aldous.pokemon.map { |p| p[:level] }
badges!(5)
check("Gentleman Aldous, first fight at cap 48: as built #{built.inspect}", levels(pbLoadTrainer(:GENTLEMAN, "Aldous", 0)) == built)
badges!(9)
t2 = pbLoadTrainer(:GENTLEMAN, "Aldous", 0)
check("  back at cap 64: 16 levels up #{levels(t2).inspect}", levels(t2) == built.map { |l| l + 16 })
i = aldous.pokemon.index { |p| !p[:moves] || p[:moves].empty? }
if i
  ref = Pokemon.new(t2.party[i].species, t2.party[i].level)
  check("  #{t2.party[i].name} (no set moves) relearns its default moves at Lv #{t2.party[i].level}",
        t2.party[i].moves.map(&:id) == ref.moves.map(&:id))
end
j = aldous.pokemon.index { |p| p[:iv] }
check("  set IVs stay as set", j.nil? || aldous.pokemon[j][:iv].all? { |k, v| t2.party[j].iv[k] == v })
CL.map_override = 612
check("  the same trainer somewhere new is a new fight, as built", levels(pbLoadTrainer(:GENTLEMAN, "Aldous", 0)) == built)
CL.map_override = 602
badges!(4)
check("  never fewer than built (cap back at 44)", levels(pbLoadTrainer(:GENTLEMAN, "Aldous", 0)) == built)

# Act I: left alone
fresh_save!
CL.map_override = 520
dory = pbs_levels(:LASS, "Dory", 0)
badges!(0)
pbLoadTrainer(:LASS, "Dory", 0)
badges!(17)
check("an Act I fight (Lass Dory, first fought at cap 20) is as built at cap 90",
      levels(pbLoadTrainer(:LASS, "Dory", 0)) == dory)

# Every first fight is as built (only pinned fights can open levelled)
fresh_save!
CL.map_override = 999
badges!(17)
moved = []
GameData::Trainer.each do |t|
  next if t.version >= 100 || t.pokemon.empty?
  next if CL::PINNED.has_key?([t.trainer_type, t.real_name])
  got = levels(pbLoadTrainer(t.trainer_type, t.real_name, t.version))
  moved << "#{t.trainer_type} #{t.real_name} #{t.version}" if got != t.pokemon.map { |p| p[:level] }
end
check("every unpinned trainer's first fight is as built (cap 90)", moved.empty?, moved.first(5).join(", "))

# The Festival's Lv 100 field
fresh_save!
CL.map_override = 499
badges!(18)
fest = []
GameData::Trainer.each do |t|
  next if t.version >= 100 || !t.trainer_type.to_s.start_with?("FESTIVAL_") || t.pokemon.empty?
  fest << t if t.pokemon.map { |p| p[:level] }.min >= 100
end
fest.each { |t| pbLoadTrainer(t.trainer_type, t.real_name, t.version) }
Prismfall::LevelCap.unlock_finale!
stay = fest.all? { |t| levels(pbLoadTrainer(t.trainer_type, t.real_name, t.version)).all? { |l| l == 100 } }
check("the Festival's #{fest.size} Lv 100 teams stay Lv 100 after the Champion", !fest.empty? && stay)
Prismfall::LevelCap.lock_finale!

# The note is part of the save
fresh_save!
CL.map_override = 602
badges!(5)
pbLoadTrainer(:GENTLEMAN, "Aldous", 0)
back = Marshal.load(Marshal.dump(Prismfall.state))
check("the first-fight note survives a save and load",
      back.custom[:cap_lock][[:GENTLEMAN, "Aldous", 0, 602]] == 48, back.custom[:cap_lock].inspect)

# Through the real engine: Bob at cap 72 on the Underwater field
fresh_save!
CL.map_override = 658
badges!(11)
me = Pokemon.new(:MEWTWO, 100)
me.moves = [:PSYSTRIKE, :THUNDERBOLT].map { |m| Pokemon::Move.new(m) }
me.calc_stats
me.instance_variable_set(:@totalhp, 60_000); me.instance_variable_set(:@hp, 60_000)
$player.party = [me]
seen = []
setup = lambda do |battle|
  battle.define_singleton_method(:pbRandom) { |x| 0 }
  n = 0
  battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
    b = @battle.battlers[1]
    seen << [b.species, b.level] if b && !b.fainted? && !seen.include?([b.species, b.level])
    next @battle.pbRegisterMove(idx, 0, false) if !@battle.pbOwnedByPlayer?(idx)
    n += 1
    if n > 150
      @battle.decision = 3
      next
    end
    @battle.pbRegisterMove(idx, 1, false)
  end
end
won = nil
log = Harness.run_battle("CapLock Bob", :seed => 7, :setup => setup) do
  setBattleRule("field", :UNDERWATER)
  setBattleRule("canLose")
  won = TrainerBattle.start(:SAILOR, "Bob")
end
check("in battle his Pokemon are the levelled ones: #{seen.map { |s| "#{s[0]} #{s[1]}" }.join(', ')}",
      !seen.empty? && seen.all? { |s| s[1] >= 69 }, seen.inspect)
check("the fight runs to the end with no engine error", log.errors.empty? && won == true,
      (log.errors.map { |e| e[:message] } + [won.inspect]).join("; "))
CL.map_override = nil

fails = RESULTS.count { |x| !x[1] }
puts "", "#{RESULTS.size - fails}/#{RESULTS.size} checks passed"
exit(fails == 0 ? 0 : 1)
