#===============================================================================
# Prismfall Field Effects - headless test of :DEEP_EARTH (after Rejuvenation's Deep Earth): the floor of the Lightless
# Deep and the Wyrmscar Rift.
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_deep_earth.rb
# Through the real Essentials v21.1 battle code, the player's moves scripted and the damage rolls fixed:
#   1. the pull: gravity for the whole battle, doubled weight, the moves gravity forbids, who still floats
#   2. the damage rules against the same hits with no field: heavy moves, the earth's types, quick and slow moves
#   3. the move Gravity: the deep's answer, and a boss holding against it
#   4. abilities, items, the seed, Autotomize and Eerie Impulse, the weather
#   5. the two maps that take the field
# (Splash can't be used under gravity, so the idle move here is Celebrate.)
# Prints one line per check; writes REPORT.md and transcript.txt to PRISM_OUT if it is set. Exit 1 on any failure.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

OUT = ENV["PRISM_OUT"]
FileUtils.mkdir_p(OUT) if OUT && !OUT.empty?
TRANSCRIPT = []
RESULTS = []

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def section(title)
  RESULTS << [title, nil, ""]
  puts "", "== #{title}"
end

def mk(species, level, moves, item = nil)
  p = Pokemon.new(species, level)
  GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
  p.forget_all_moves
  moves.each { |m| p.learn_move(m) }
  p.item = item if item
  p.nature = :HARDY          # no nature swing: the damage figures are compared with each other
  p.ability_index = 0        # nor a random ability (Snorlax's Thick Fat halves the Fire hits and their rounding with them)
  p.calc_stats
  p.heal
  p
end

# A test Pokemon that can't be knocked out and moves first (logic checks, not balance).
def god(pkmn, hp: 60_000, speed: 999)
  pkmn.instance_variable_set(:@totalhp, hp)
  pkmn.instance_variable_set(:@hp, hp)
  pkmn.instance_variable_set(:@speed, speed)
  pkmn
end

def fresh
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  Prismfall.record_starter(:CHARMANDER) if Prismfall.respond_to?(:record_starter)
  $PokemonEncounters = PokemonEncounters.new
  $player.badges = Array.new(18, true)
  Prismfall.state.level_cap_override = 100
  Prismfall.set_difficulty(:STANDARD)
end

def foe_trainer(party)
  tr = NPCTrainer.new("Tester", :YOUNGSTER)
  tr.party = party
  tr.items = []
  tr
end

# setup: fixed damage rolls, the player's side scripted by `chooser` (a move id per turn, nil = stop the battle),
# `first` run once at the first command phase (the arena's state exists by then), and after every round `snap`.
def staged(rows, chooser, first: nil, &snap)
  lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| x / 2 }
    did = false
    ai = battle.instance_variable_get(:@battleAI)
    orig = ai.method(:pbDefaultChooseEnemyCommand)
    ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      next orig.call(idx) if !@battle.pbOwnedByPlayer?(idx)
      if !did
        did = true
        first&.call(@battle)
      end
      mv = chooser.call(@battle, b)
      if mv.nil?
        @battle.decision = 3
        next
      end
      b.moves.each { |m| m.pp = m.total_pp if m }
      i = b.moves.index { |m| m.id == mv }
      if !i
        b.moves[0] = Battle::Move.from_pokemon_move(@battle, Pokemon::Move.new(mv))
        i = 0
      end
      orig.call(idx) if !@battle.pbRegisterMove(idx, i, false)
    end
    battle.define_singleton_method(:pbEndOfRoundPhase) do
      ret = super()
      row = snap.call(self)
      rows << row if row
      ret
    end
  end
end

def run(title, setup)
  log = Harness.run_battle(title, :seed => 7, :setup => setup) { yield }
  TRANSCRIPT << "" << log.text
  log.errors.each { |e| check("no engine error in '#{title}'", false, "#{e[:class]}: #{e[:message]} #{e[:backtrace].first(3).join(' ')}") }
  log
end

def queue(*moves)
  q = moves.dup
  proc { |_battle, _b| q.shift }
end

FE = FieldEffects
DE = FieldEffects::DeepEarth

def ratio(a, b); (b && b > 0 && a) ? (a.to_f / b) : 0; end
def near(x, want, tol = 0.02); (x - want).abs < tol; end
def idle(species, level = 100, item = nil); mk(species, level, [:CELEBRATE], item); end

def play(title, field, mine, theirs, moves, &snap)
  fresh
  $player.party = mine
  rows = []
  log = run(title, staged(rows, queue(*moves), &snap)) do
    setBattleRule("canLose"); setBattleRule("field", field)
    TrainerBattle.start_core(foe_trainer(theirs))
  end
  [rows, log]
end

# Damage dealt each round by a Mew using `moves` into a 60,000 HP wall.
def hits(title, field, moves, wall, level: 5)
  rows, log = play(title, field, [god(mk(:MEW, 100, [moves.first]))], [god(mk(wall, level, [:CELEBRATE]), :speed => 1)], moves) { |b| [b.battlers[1].hp] }
  hp = [60_000] + rows.map { |r| r[0] }
  [hp.each_cons(2).map { |a, b| a - b }, log]
end

#-------------------------------------------------------------------------------
section("1. The pull")
rows, log = play("Deep Earth: nine rounds of nothing", :DEEP_EARTH, [god(mk(:MEW, 100, [:CELEBRATE, :FLY]))],
                 [god(mk(:PIDGEOT, 100, [:CELEBRATE]), :speed => 1)], [:CELEBRATE] * 9) { |b|
  me = b.battlers[0]
  [b.field.effects[PBEffects::Gravity], me.pbWeight, me.pokemon.weight, b.battlers[1].airborne?,
   b.pbCanChooseMove?(0, me.moves.index { |m| m.id == :FLY }, false)]
}
check("gravity is on for the whole battle (nine rounds) and never 'returns to normal'",
      rows.length >= 9 && rows.all? { |r| r[0] > 0 } && !log.text.include?("Gravity returned to normal"), rows.map { |r| r[0] }.inspect)
check("the field says so when it starts", log.text.include?("The pull of the deep holds everything to the floor!"), "")
check("every Pokemon weighs twice as much", rows[0] && rows[0][1] == rows[0][2] * 2, rows[0].inspect)
check("a Flying type is on the floor, and Fly can't be chosen", rows[0] && rows[0][3] == false && rows[0][4] == false, rows[0].inspect)
quake, _  = hits("Deep Earth: Earthquake into a Flying type", :DEEP_EARTH, [:EARTHQUAKE], :PIDGEOT)
quake0, _ = hits("No field: Earthquake into a Flying type", :NONE, [:EARTHQUAKE], :PIDGEOT)
check("Ground moves reach a Flying type down here (and not above)", quake[0] > 0 && quake0[0] == 0, [quake[0], quake0[0]].inspect)

fresh
floater = god(mk(:MEW, 100, [:CELEBRATE])); floater.ability = :CONTRARY
$player.party = [floater]
rows = []
log = run("Deep Earth: Contrary falls up", staged(rows, queue(:CELEBRATE)) { |b| [b.battlers[0].airborne?, b.battlers[1].airborne?] }) do
  setBattleRule("canLose"); setBattleRule("field", :DEEP_EARTH)
  TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:CELEBRATE]), :speed => 1)]))
end
check("Contrary stays off the floor all the same, and says so", rows[0] == [true, false] && log.text.include?("stays off the floor, pull or no pull!"), rows.inspect)

#-------------------------------------------------------------------------------
section("2. The damage rules, against the same hits with no field")
list = [:BODYSLAM, :HAMMERARM, :STORMTHROW, :EARTHQUAKE, :ROCKSLIDE, :PSYSHOCK, :SMACKDOWN, :QUICKATTACK, :AVALANCHE, :TACKLE, :LOWKICK, :SEISMICTOSS]
on, log_on = hits("Deep Earth: twelve moves into a wall", :DEEP_EARTH, list, :BLASTOISE)
off, _     = hits("No field: the same twelve moves", :NONE, list, :BLASTOISE)
r = list.each_with_index.map { |m, i| [m, ratio(on[i], off[i]).round(3)] }.to_h
check("crashing, hammer and throwing moves x1.5 (Body Slam, Hammer Arm, Storm Throw)", near(r[:BODYSLAM], 1.5) && near(r[:HAMMERARM], 1.5) && near(r[:STORMTHROW], 1.5), r.inspect)
check("Ground x1.5, Rock x1.3, Psychic x1.3 (Earthquake, Rock Slide, Psyshock)", near(r[:EARTHQUAKE], 1.5) && near(r[:ROCKSLIDE], 1.3) && near(r[:PSYSHOCK], 1.3), r.inspect)
check("Smack Down x2, its own boost and not Rock's as well", near(r[:SMACKDOWN], 2.0), r[:SMACKDOWN])
check("a quick move x0.7 (Quick Attack), a slow one x1.3 (Avalanche), Tackle untouched", near(r[:QUICKATTACK], 0.7) && near(r[:AVALANCHE], 1.3) && near(r[:TACKLE], 1.0), r.inspect)
check("Low Kick: x1.5, and the wall weighs twice as much (85.5 kg -> 171 kg: power 80 -> 100), x1.875 in all", near(r[:LOWKICK], 1.875, 0.04), r[:LOWKICK])
check("Seismic Toss deals 1.5x the user's level (150 against 100)", on[11] == 150 && off[11] == 100, [on[11], off[11]].inspect)
check("the deep speaks for the Pokemon", log_on.text.include?("came down with its whole weight!") && log_on.text.include?("A quick move carries no weight down here..."), "")
gg, _  = hits("Deep Earth: Earthquake into a Ground type", :DEEP_EARTH, [:EARTHQUAKE], :SANDSLASH)
gg0, _ = hits("No field: Earthquake into a Ground type", :NONE, [:EARTHQUAKE], :SANDSLASH)
check("Ground gets no boost into a Ground type", near(ratio(gg[0], gg0[0]), 1.0), ratio(gg[0], gg0[0]).round(3))

#-------------------------------------------------------------------------------
section("3. The move Gravity")
rows, log = play("Deep Earth: Gravity, twice", :DEEP_EARTH, [god(mk(:MEW, 100, [:GRAVITY]))],
                 [god(mk(:SNORLAX, 100, [:CELEBRATE]), :speed => 1)], [:GRAVITY, :GRAVITY]) { |b| [b.battlers[1].hp, b.field.effects[PBEffects::Gravity]] }
check("Gravity does not fail: the deep answers and the foe loses half the HP it has left (60,000 -> 30,000 -> 15,000)",
      rows.map { |x| x[0] } == [30_000, 15_000] && log.text.include?("The pull redoubled!") && !log.text.include?("But it failed!"), rows.inspect)
# A Warden's ace made a two-bar boss (WARDEN_ACE_2BAR), as Hard mode does. Its HP is read before and after the move.
boss = mk(:SNORLAX, 100, [:CELEBRATE])
Prismfall::Bosses.make_boss(boss, :WARDEN_ACE_2BAR)
before = nil
rows, log = play("Deep Earth: Gravity against a boss", :DEEP_EARTH, [god(mk(:MEW, 100, [:GRAVITY]))], [boss], [:GRAVITY]) { |b|
  foe = b.battlers[1]
  [foe.hp, foe.totalhp, Prismfall::Bosses.boss_pokemon?(foe.pokemon)]
}
check("a boss Pokemon holds against it (its HP is untouched)",
      rows[0] && rows[0][2] && rows[0][0] == rows[0][1] && log.text.include?("held against the pull!") && !log.text.include?("was crushed against the floor!"), rows.inspect)

#-------------------------------------------------------------------------------
section("4. Abilities, items, the seed, the weather")
entry = lambda do |title, ability, item|
  fresh
  lead = god(mk(:MEW, 100, [:CELEBRATE], item)); lead.ability = ability if ability
  $player.party = [lead]
  rows = []
  run(title, staged(rows, queue(:CELEBRATE)) { |b| me = b.battlers[0]; [me.stages[:DEFENSE], me.stages[:SPEED], me.stages[:SPECIAL_ATTACK], me.pbWeight, me.pokemon.weight, me.item_id] }) do
    setBattleRule("canLose"); setBattleRule("field", :DEEP_EARTH)
    TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:CELEBRATE]), :speed => 1)]))
  end
  rows[0]
end
row = entry.call("Deep Earth: Heavy Metal comes in", :HEAVYMETAL, nil)
check("Heavy Metal: +1 Defense and -1 Speed on entry", row && row[0] == 1 && row[1] == -1, row.inspect)
row = entry.call("Deep Earth: Light Metal comes in", :LIGHTMETAL, nil)
check("Light Metal: +1 Speed on entry", row && row[1] == 1 && row[0] == 0, row.inspect)
row = entry.call("Deep Earth: a Magnet comes in", nil, :MAGNET)
check("a held Magnet: +1 Sp. Atk and -1 Speed on entry", row && row[2] == 1 && row[1] == -1, row.inspect)
row = entry.call("Deep Earth: the Telluric Seed", nil, :TELLURICSEED)
check("Telluric Seed: +1 Defense, used up, and the holder weighs four times its weight above (doubled, and doubled again)",
      row && row[0] == 1 && row[5].nil? && row[3] == row[4] * 4, row.inspect)

speed = lambda do |field|
  fresh
  $player.party = [mk(:MEW, 100, [:CELEBRATE], :FLOATSTONE)]
  rows = []
  run("#{field}: a Float Stone's speed", staged(rows, queue(:CELEBRATE)) { |b| [b.battlers[0].pbSpeed] }) do
    setBattleRule("canLose"); setBattleRule("field", field)
    TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:CELEBRATE]), :speed => 1)]))
  end
  rows[0] && rows[0][0]
end
fs, fs0 = speed.call(:DEEP_EARTH), speed.call(:NONE)
check("a Float Stone's holder is x1.2 as fast", near(ratio(fs, fs0), 1.2), [fs, fs0].inspect)

rows, log = play("Deep Earth: Autotomize, Eerie Impulse, the weather", :DEEP_EARTH, [god(mk(:MEW, 100, [:AUTOTOMIZE]))],
                 [god(mk(:SNORLAX, 100, [:CELEBRATE]), :speed => 1)], [:AUTOTOMIZE, :EERIEIMPULSE, :RAINDANCE, :SANDSTORM]) { |b|
  [b.battlers[0].stages[:SPEED], b.battlers[1].stages[:SPECIAL_ATTACK], b.pbWeather, b.field.weatherDuration]
}
check("Autotomize raises Speed three stages", rows[0] && rows[0][0] == 3, rows[0].inspect)
check("Eerie Impulse lowers Sp. Atk three stages", rows[1] && rows[1][1] == -3, rows[1].inspect)
check("rain can't reach this far down", rows[2] && rows[2][2] == :None && log.text.include?("No sky reaches this far down"), rows[2].inspect)
check("a sandstorm lasts 3 turns longer (7 left after its own round, not 4)", rows[3] && rows[3][2] == :Sandstorm && rows[3][3] == 7, rows[3].inspect)

#-------------------------------------------------------------------------------
section("5. The two maps")
FakeBattle = Struct.new(:wild) do
  def wildBattle?; wild; end
  def opponent; nil; end
  def environment; :None; end
end
FakeMap = Struct.new(:map_id)
keep_map = $game_map
begin
  got = [845, 864, 844, 852].map { |mid| $game_map = FakeMap.new(mid); [mid, FE.default_field_for_battle(FakeBattle.new(true))[0]] }.to_h
  check("the floor of the Lightless Deep and the Wyrmscar Rift are Deep Earth; the level above and The Throat keep their own",
        got == { 845 => :DEEP_EARTH, 864 => :DEEP_EARTH, 844 => :DARK_CRYSTAL, 852 => :NEW_MOON }, got.inspect)
ensure
  $game_map = keep_map
end

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Deep Earth - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_deep_earth.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
