#===============================================================================
# Prismfall Core - headless test of the Cap Lock (042_CapLock.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_cap_lock.rb
# Optional fights keep pace with your cap from Act II on; mandatory ones never move. Bob of Lantern Isle early, at
# home and late, on every difficulty and after the Champion; side-quest homes (chapter, unlock); a quest scene's
# fights; an Act I quest left alone; cameo homes; default moves relearned; every fight outside an optional one as
# built; a levelled Bob through the real engine.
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

def bob_now
  return levels(Prismfall::CapLock.optional_quest(:SQ_BOB) { pbLoadTrainer(:SAILOR, "Bob", 0) })
end

Harness.new_game_state
$prismfall = Prismfall::SaveState.new
Prismfall.set_difficulty(:STANDARD)
CL = Prismfall::CapLock

check("chapter caps follow the walkthrough table (Ch4 35, Ch5 40, Ch6 45, Ch9 57, Ch16 81, Ch19 90, Ch20 95, Ch22 100)",
      [4, 5, 6, 9, 16, 19, 20, 22].map { |c| CL.chapter_cap(c) } == [35, 40, 45, 57, 81, 90, 95, 100],
      [4, 5, 6, 9, 16, 19, 20, 22].map { |c| CL.chapter_cap(c) }.inspect)

# Bob
bob = pbs_levels(:SAILOR, "Bob", 0)
check("Bob's home is Chapter 9's cap, Lv 57", CL.quest_home(:SQ_BOB) == [57, 9], CL.quest_home(:SQ_BOB).inspect)
badges!(6)
check("at cap 53 (Lantern Isle opens) he's as built: #{bob.inspect}", bob_now == bob)
badges!(7)
check("at cap 57 he's as built", bob_now == bob)
badges!(11)
check("at cap 72, 15 levels up (first visit or a comeback alike): #{bob_now.inspect}", bob_now == bob.map { |l| l + 15 })
tr = CL.optional_quest(:SQ_BOB) { pbLoadTrainer(:SAILOR, "Bob", 0) }
check("  same crew, names, moves and items",
      tr.party.map { |p| [p.species, p.name, p.moves.map(&:id), p.item_id] } ==
        GameData::Trainer.get(:SAILOR, "Bob", 0).pokemon.map { |d| [d[:species], d[:real_name], d[:moves], d[:item]] })
fresh = tr.party.map { |p| q = p.clone; q.calc_stats; [q.totalhp, q.attack, q.speed] }
check("  stats are the new level's, at full HP",
      tr.party.each_with_index.all? { |p, i| [p.totalhp, p.attack, p.speed] == fresh[i] && p.hp == p.totalhp })
check("  Jellyfish is still female", tr.party.find { |p| p.species == :JELLICENT }&.female?)
Prismfall.set_difficulty(:HARD)
hard = pbs_levels(:SAILOR, "Bob", 100)
check("Hard: his Hard team, 15 up", bob_now == hard.map { |l| l + 15 })
Prismfall.set_difficulty(:CASUAL)
check("Casual: his Casual team, 15 up", bob_now == pbs_levels(:SAILOR, "Bob", 200).map { |l| l + 15 })
Prismfall.set_difficulty(:HARD)
badges!(18)
Prismfall::LevelCap.unlock_finale!
check("after the Champion (cap 100) the Hard team tops out at Lv 100", bob_now == hard.map { |l| [l + 43, 100].min },
      bob_now.inspect)
Prismfall::LevelCap.lock_finale!
Prismfall.set_difficulty(:STANDARD)

# Mandatory fights never move
badges!(11)
check("Bob outside his optional fight (a plain load) is as built at cap 72", levels(pbLoadTrainer(:SAILOR, "Bob", 0)) == bob)
badges!(17)
moved = []
GameData::Trainer.each do |t|
  next if t.version >= 100 || t.pokemon.empty?
  moved << "#{t.trainer_type} #{t.real_name} #{t.version}" if levels(pbLoadTrainer(t.trainer_type, t.real_name, t.version)) !=
                                                               t.pokemon.map { |p| p[:level] }
end
check("every trainer fought outside an optional fight is as built at cap 90 (gyms, rivals, story, routes)",
      moved.empty?, moved.first(5).join(", "))

# Side quests
check("Ashkaar Ashes (Chapter 8, badges >= 8 since its Houndour moved to Act III): home 60", CL.quest_home(:AS_ASHES) == [60, 8], CL.quest_home(:AS_ASHES).inspect)
check("Shiv (Chapter 18 = 85, but badges >= 17 = 90): home 90", CL.quest_home(:AN_SHIV) == [90, 18], CL.quest_home(:AN_SHIV).inspect)
ser = pbs_levels(:MERIDIAN_DIRECTORATE, "Sergeant", 6)
badges!(8)
check("the Ashes Sergeant at cap 60: as built #{ser.inspect}",
      levels(CL.optional_quest(:AS_ASHES) { pbLoadTrainer(:MERIDIAN_DIRECTORATE, "Sergeant", 6) }) == ser)
badges!(10)
t2 = CL.optional_quest(:AS_ASHES) { pbLoadTrainer(:MERIDIAN_DIRECTORATE, "Sergeant", 6) }
check("  at cap 68: 8 levels up #{levels(t2).inspect}", levels(t2) == ser.map { |l| l + 8 })
sd = GameData::Trainer.get(:MERIDIAN_DIRECTORATE, "Sergeant", 6)
i = sd.pokemon.index { |p| !p[:moves] || p[:moves].empty? }
if i
  ref = Pokemon.new(t2.party[i].species, t2.party[i].level)
  check("  #{t2.party[i].name} (no set moves) relearns its default moves at Lv #{t2.party[i].level}",
        t2.party[i].moves.map(&:id) == ref.moves.map(&:id))
end
cad = pbs_levels(:OCTAVE_SINGER, "Cadence", 50)
badges!(17)
check("an Act I side quest (Octave: Off Beat, Chapter 5) is as built at cap 90",
      levels(CL.optional_quest(:ZE_OCTAVE_OFF_BEAT) { pbLoadTrainer(:OCTAVE_SINGER, "Cadence", 50) }) == cad)

# A quest scene's fights run as optional ones
seen = nil
Prismfall::Trials.quest(:TEST_CAPLOCK, { :trial => :ELOWEN, :title => "test", :chapter => 12, :unlock => "badges >= 11",
                                         :scenes => { :main => [{ :script => proc { |ctx| seen = CL.context } }] } })
Prismfall::Trials::Script.run_scene(:TEST_CAPLOCK, :main)
check("a side quest's scene runs under its home (Chapter 12 = 68, badges >= 11 = 72)", seen == [72, 12], seen.inspect)
check("  and nothing is left running after it", CL.context.nil?)

# Cameo fights
check("Garret's cameo takes his side quest's home (Chapter 9, Lv 57)", CL.cameo_home(:FESTIVAL_GARRET, "Garret", 1) == [57, 9],
      CL.cameo_home(:FESTIVAL_GARRET, "Garret", 1).inspect)
check("Nova's cameo (no quest) goes by her top level: Lv 90", CL.cameo_home(:FESTIVAL_NOVA, "Nova", 1) == [90, nil],
      CL.cameo_home(:FESTIVAL_NOVA, "Nova", 1).inspect)
garret = pbs_levels(:FESTIVAL_GARRET, "Garret", 1)
badges!(12)
check("Garret at cap 75: 18 levels up", levels(CL.optional_cameo(:FESTIVAL_GARRET, "Garret", 1) {
  pbLoadTrainer(:FESTIVAL_GARRET, "Garret", 1) }) == garret.map { |l| l + 18 })
inner = CL.optional_quest(:AS_ASHES) { CL.optional_cameo(:FESTIVAL_NOVA, "Nova", 1) { CL.context } }
check("a cameo fought inside a quest scene keeps the quest's home", inner == [60, 8], inner.inspect)

# Through the real engine: Bob at cap 72 on the Underwater field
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
  won = CL.optional_quest(:SQ_BOB) { TrainerBattle.start(:SAILOR, "Bob") }
end
check("in battle his Pokemon are the levelled ones: #{seen.map { |s| "#{s[0]} #{s[1]}" }.join(', ')}",
      !seen.empty? && seen.all? { |s| s[1] >= 67 }, seen.inspect)
check("the fight runs to the end with no engine error", log.errors.empty? && won == true,
      (log.errors.map { |e| e[:message] } + [won.inspect]).join("; "))

fails = RESULTS.count { |x| !x[1] }
puts "", "#{RESULTS.size - fails}/#{RESULTS.size} checks passed"
exit(fails == 0 ? 0 : 1)
