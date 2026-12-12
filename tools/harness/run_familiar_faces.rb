#===============================================================================
# Prismfall Trials - headless test of Familiar Faces (018_Trials_FamiliarFaces.rb, story_familiar_faces.py)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_familiar_faces.rb
# Reuben, 2026-12-11: later characters cameo early, as a hidden quest. Checks: the ten faces and their quest; meeting
# one starts the hidden quest quietly; the Warden recognises you at the start of the gym fight only if you met them;
# the quest pays out once all ten are met and beaten; and each face is on its map in the built game.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

RESULTS = []
FF = Prismfall::FamiliarFaces
TR = Prismfall::Trials

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def fresh(badges = 0)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(:STANDARD)
  $player.badges = Array.new(18) { |i| i < badges }
end

def mewtwo
  p = Pokemon.new(:MEWTWO, 100)
  p.moves = [:PSYSTRIKE, :THUNDERBOLT, :ICEBEAM, :SURF].map { |m| Pokemon::Move.new(m) }
  p.calc_stats
  p.instance_variable_set(:@totalhp, 60_000)
  p.instance_variable_set(:@hp, 60_000)
  p
end

def gym_log(type, name)
  $player.party = [mewtwo]
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| 0 }
    n = 0
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      next @battle.pbRegisterMove(idx, 0, false) if !@battle.pbOwnedByPlayer?(idx)
      n += 1
      if n > 2
        @battle.decision = 3
        next
      end
      @battle.pbRegisterMove(idx, 0, false)
    end
  end
  Harness.run_battle("#{name}", :seed => 7, :setup => setup) do
    setBattleRule("canLose")
    TrainerBattle.start(type, name, 0)
  end
end

puts "== Familiar Faces"
check("ten faces, all later Wardens (gyms 6-18), none of them Brann", FF::CAMEOS.size == 10 &&
      FF::CAMEOS.values.all? { |c| c[:gym] >= 6 } && FF::CAMEOS.keys.none? { |k| k == :brann }, FF::CAMEOS.keys.inspect)
q = TR.get(:FAMILIAR_FACES)
check("the quest exists, hidden and off the boards", q && q[:hidden] && q[:board] == false, q.inspect[0, 200])
fresh
check("before meeting anyone the quest isn't started", !TR.active?(:FAMILIAR_FACES) && !FF.met?(:ilsa))
FF.meet(:ilsa)
check("meeting the girl in earmuffs starts the hidden quest and remembers her", TR.active?(:FAMILIAR_FACES) && FF.met?(:ilsa))
check("meeting her twice changes nothing", FF.meet(:ilsa) == false)

log = gym_log(:LEADER_ILSA, "Ilsa")
check("Ilsa recognises you at the start of her gym fight", log.text.include?("You were the quiet one on the concourse"),
      log.errors.map { |e| e[:message] }.join("; "))
log = gym_log(:LEADER_SAHAR, "Sahar")
check("Sahar, never met, says nothing of the sort", !log.text.include?("mill-stone at Ebbmouth") && log.errors.empty?)

fresh(17)
FF::CAMEOS.each_key { |id| FF.meet(id) }
check("all ten met but Sigrun not yet beaten: not done", !FF.check_complete && !TR.done?(:FAMILIAR_FACES))
$player.badges[17] = true
money = $player.money
check("all ten met and beaten: the quest pays out", FF.check_complete && TR.done?(:FAMILIAR_FACES) && $player.money > money,
      [$player.money, money].inspect)

# on the map, in the built game
missing = FF::CAMEOS.select do |id, c|
  path = File.join(ENV["PRISM_REPO"] || File.expand_path("../..", __dir__), "maps_out", "Data", format("Map%03d.rxdata", c[:map]))
  !File.exist?(path) || !File.binread(path).include?("Prismfall::FamiliarFaces.meet(:#{id})")
end
check("each face stands on its map in the built game", missing.empty?, missing.keys.inspect)

fails = RESULTS.count { |x| x[1] == false }
puts "", "#{RESULTS.size - fails}/#{RESULTS.size} checks passed"
exit(fails == 0 ? 0 : 1)
