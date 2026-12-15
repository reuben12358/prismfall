#===============================================================================
# Prismfall Core - headless test of the dojo mentor (044b_DojoMentor.rb) and Open Mats (Trials 139)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_dojo_mentor.rb
# Reuben, 2026-12-14: every act ends on a multiple of 5, and "a trainer inside each of the dojo's who will bring each
# pokemon up to the previous level cap for you for free if you complete a sidequest post act 1".
# The caps, the target by badges, the quest from locked to done, the training through the engine's own pbChangeLevel
# (its two UI waits, the move prompt and the evolution scene are shimmed: they wait for a button), and her place on
# the dojo floor.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

# --- UI shims (each waits for input in the real game) --------------------------
$confirm = true
def pbConfirmMessage(_msg, &_b); $confirm; end
def pbTopRightWindow(_text, _scene = nil); end
$offered = []
def pbLearnMove(pkmn, move, _ignore_if_known = false, _by_machine = false, &_b)
  $offered << [pkmn.species, move]
  pkmn.learn_move(move) if !pkmn.hasMove?(move)
  true
end
def pbFadeOutInWithMusic; yield if block_given?; end
$evolved = []
class PokemonEvolutionScene
  def pbStartScreen(pkmn, new_species); @pk = pkmn; @to = new_species; end
  def pbEvolution; $evolved << [@pk.species, @to]; @pk.species = @to; @pk.calc_stats; end
  def pbEndScreen; end
end

Harness.new_game_state
$prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
Prismfall.set_difficulty(:STANDARD)
DM = Prismfall::DojoMentor
TR = Prismfall::Trials
def badges!(n)
  $player.badges.length.times { |i| $player.badges[i] = false }
  n.times { |i| $player.badges[i] = true }
end

#-------------------------------------------------------------------------------
puts "== 1. The caps: every act ends on a multiple of 5"
caps = Prismfall::GYMS.map { |g| g[:cap] }
ends = DM::ACT_END_GYMS.map { |g| caps[g - 1] }
check("the last Warden of each act sits on a multiple of 5: #{ends.inspect}", ends == [40, 55, 70, 85, 90], ends.inspect)
check("each act climbs: #{caps.each_slice(4).map(&:first).inspect} to #{ends.inspect}", caps == caps.sort && caps.uniq.length == 18, caps.inspect)

want = { 0 => nil, 3 => nil, 4 => 40, 7 => 40, 8 => 55, 11 => 55, 12 => 70, 15 => 70, 16 => 85, 17 => 85, 18 => 90 }
got = want.keys.map { |n| badges!(n); [n, DM.target_level] }.to_h
check("the target is the last finished act's cap: #{got.inspect}", got == want, got.inspect)
over = (0..18).select { |n| badges!(n); t = DM.target_level; t && t > Prismfall::LevelCap.current }
check("never above the current cap (0-18 badges)", over.empty?, over.inspect)
Prismfall::LevelCap.unlock_finale!
check("after the Champion: the Festival's 95", DM.target_level == 95, DM.target_level.inspect)
Prismfall::LevelCap.lock_finale!

#-------------------------------------------------------------------------------
puts "== 2. Open Mats"
q = TR.get(:SQ_OPEN_MATS)
check("the quest exists, on Nadir's board, given by Mentor Tove, unlocked by four badges",
      q && q[:trial] == :NADIR && q[:giver] == "Mentor Tove" && q[:unlock] == "badges >= 4" && TR::TRIALS[q[:trial]], q.inspect[0, 120])
badges!(3)
check("locked with three badges", TR.state(:SQ_OPEN_MATS) == :locked, TR.state(:SQ_OPEN_MATS).inspect)
DM.talk
check("talking to her with three badges starts nothing", TR.record(:SQ_OPEN_MATS).nil?)
badges!(4)
check("available with four", TR.state(:SQ_OPEN_MATS) == :available, TR.state(:SQ_OPEN_MATS).inspect)
$confirm = false
DM.talk
check("saying no starts nothing", !TR.active?(:SQ_OPEN_MATS))
$confirm = true
DM.talk
check("saying yes starts it at :spar", TR.active?(:SQ_OPEN_MATS) && TR.step(:SQ_OPEN_MATS) == :spar, TR.step(:SQ_OPEN_MATS).inspect)
check("no training yet", !DM.unlocked?)
$PokemonGlobal.pf_dojo_return = nil
check("a win outside a dojo counts nothing", DM.record_spar_win == false)
$PokemonGlobal.pf_dojo_return = { map_id: 201, x: 8, y: 15, dir: 8 }   # Duneholt's dojo
check("Duneholt's floor counts", DM.record_spar_win == true && DM.cities_won == [201], DM.cities_won.inspect)
check("  twice in Duneholt counts once", DM.record_spar_win == false && DM.cities_won.length == 1)
$PokemonGlobal.pf_dojo_return = { map_id: 221, x: 6, y: 13, dir: 2 }   # Mirefen
DM.record_spar_win
check("Mirefen makes two, still at :spar", DM.cities_won.length == 2 && TR.step(:SQ_OPEN_MATS) == :spar)
$PokemonGlobal.pf_dojo_return = { map_id: 141, x: 8, y: 15, dir: 8 }   # Saltmere (an Act I city counts too)
DM.record_spar_win
check("Saltmere makes three: :report", DM.cities_won.length == 3 && TR.step(:SQ_OPEN_MATS) == :report, TR.step(:SQ_OPEN_MATS).inspect)
src = File.read(File.expand_path("../../plugins/Prismfall Core/044_KaitoDojos.rb", HARNESS_DIR))
check("the Sparring Master reports a won spar or bout", src.include?("Prismfall::DojoMentor.record_spar_win if won"))

#-------------------------------------------------------------------------------
puts "== 3. The training"
badges!(8)   # target 55
mk = lambda do |sp, lv, item = nil|
  p = Pokemon.new(sp, lv); p.item = item if item; p.calc_stats; p
end
machamp = mk.call(:MACHAMP, 30)
charm   = mk.call(:CHARMANDER, 10)
stone   = mk.call(:CHARMANDER, 10, :EVERSTONE)
high    = mk.call(:GARCHOMP, 60)
exact   = mk.call(:LUCARIO, 55)
egg     = Pokemon.new(:RIOLU, 1); egg.steps_to_hatch = 5000
$player.party = [machamp, charm, stone, high, exact, egg]
before = [machamp, charm, stone, high, exact, egg].map(&:level)
want_moves = machamp.getMoveList.select { |l, _m| l > 30 && l <= 55 }.map { |_l, m| m }
check("her trainees: the three under 55 (not the Lv 60, the Lv 55 or the egg)", DM.trainees(55) == [machamp, charm, stone],
      DM.trainees(55).map(&:species).inspect)
$offered.clear; $evolved.clear
DM.talk   # completes the quest, then offers the training (yes)
check("telling her completes Open Mats", TR.done?(:SQ_OPEN_MATS) && DM.unlocked?)
check("Machamp 30 -> 55, Exp at Lv 55's floor", machamp.level == 55 && machamp.exp == machamp.growth_rate.minimum_exp_for_level(55),
      [machamp.level, machamp.exp].inspect)
got_moves = $offered.select { |sp, _m| sp == :MACHAMP }.map(&:last)
check("  it was offered every level-up move from 31 to 55 (#{want_moves.length})", got_moves == want_moves, [got_moves, want_moves].inspect)
check("Charmander 10 -> 55, and the evolution check ran (Charmeleon)", charm.level == 55 && $evolved.include?([:CHARMANDER, :CHARMELEON]),
      [charm.level, $evolved].inspect)
check("the Everstone one reached 55 and stayed a Charmander", stone.level == 55 && stone.species == :CHARMANDER, [stone.level, stone.species].inspect)
check("the Lv 60, the Lv 55 and the egg are untouched", [high.level, exact.level, egg.level] == [before[3], before[4], before[5]] && egg.egg?)
DM.talk
check("asked again, nobody is under 55: no training", $player.party.select { |pk| !pk.egg? }.all? { |pk| pk.level >= 55 })
badges!(12)
late = mk.call(:TOXEL, 20)
$player.party << late
DM.talk
check("twelve badges: a new catch goes to 70", late.level == 70, late.level.inspect)
$confirm = false
fresh = mk.call(:RIOLU, 15); $player.party = [fresh]
DM.talk
check("saying no trains nobody", fresh.level == 15)
$confirm = true

#-------------------------------------------------------------------------------
puts "== 4. On the dojo floor"
FakeMap = Struct.new(:map_id, :events)
# The harness's RPG classes are stubs (an RPG::Event::Page has no graphic here), so the dojo's own builder can't run:
# record what she asks it for, as every master on the floor goes through the same builder.
built = []
Prismfall::KaitoDojos.singleton_class.send(:alias_method, :__test_build_event, :build_event)
Prismfall::KaitoDojos.define_singleton_method(:build_event) { |*a| built << a; :rpg }
Game_Event.singleton_class.send(:alias_method, :__test_new, :new)
Game_Event.define_singleton_method(:new) { |mid, rpg, map| [:game_event, mid, rpg] }
fm = FakeMap.new(Prismfall::KaitoDojos::DOJO_MAP_ID, {})
$PokemonGlobal.pf_dojo_return = { map_id: 261, x: 8, y: 15, dir: 8 }
DM.place(fm)
check("in a city's dojo she stands at (16, 13), facing the floor, and talks through DojoMentor.talk",
      built == [[DM::EVENT_ID, "Mentor Tove", 16, 13, "trainer_COOLTRAINER_M", 4, 0, "Prismfall::DojoMentor.talk"]] &&
      fm.events[DM::EVENT_ID] == [:game_event, Prismfall::KaitoDojos::DOJO_MAP_ID, :rpg], [built, fm.events].inspect)
fm2 = FakeMap.new(Prismfall::KaitoDojos::DOJO_MAP_ID, {})
$PokemonGlobal.pf_dojo_return = nil
DM.place(fm2)
check("in Kaito's own ring (no city dojo open) she is not there", fm2.events.empty?)
taken = [[6, 5], [8, 5], [12, 5], [14, 5], [5, 10], [15, 10], [10, 4], [7, 13], [13, 13], [9, 15], [10, 15], [11, 15], [10, 14]]
check("her tile is no other master's, exit's or the arrival's", !taken.include?([DM::X, DM::Y]))
Prismfall::KaitoDojos.singleton_class.send(:alias_method, :build_event, :__test_build_event)
Game_Event.singleton_class.send(:alias_method, :new, :__test_new)

fails = RESULTS.count { |x| !x[1] }
puts "", "#{RESULTS.size - fails}/#{RESULTS.size} checks passed"
exit(fails == 0 ? 0 : 1)
