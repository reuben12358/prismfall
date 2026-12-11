#===============================================================================
# Prismfall Field Effects - headless test of field combos (015_FieldEffects_Combos.rb, 2026-12-11)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_field_combos.rb
# Reuben: "fields by combos is a good idea, lets look into those such that it is logically possible on that field,
# not applicable for all times". Through the real Essentials v21.1 battle engine, moves scripted:
#   1. Each combo works on its fields, at its time of day, and nowhere else: sunshower -> Rainbow (by day), rain and
#      wind -> Stormfront, moonlight and a falling star -> Starlight (at night), sleep then a dream-eating move ->
#      Mindscape, the street lamps lit -> Neon Grid (at night), gravity and a quake -> Deep Earth
#   2. The rules of a combo: either order unless it says otherwise; the second move within a round of the first;
#      either side can finish it
#   3. Pledges: Fire + Water -> Rainbow, Fire + Grass -> Wildfire (on open ground), Water + Grass -> Swamp
#   4. The Field Notes list the combos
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


def mk(species, level, moves, item = nil, ability: nil)
  p = Pokemon.new(species, level)
  GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
  p.forget_all_moves
  moves.each { |m| p.learn_move(m) }
  p.item = item if item
  p.nature = :HARDY
  p.ability_index = 0
  p.ability = ability if ability
  p.calc_stats
  p.heal
  p
end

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


def run(title, setup)
  log = Harness.run_battle(title, :seed => 7, :setup => setup) { yield }
  TRANSCRIPT << "" << log.text
  log.errors.each { |e| check("no engine error in '#{title}'", false, "#{e[:class]}: #{e[:message]} #{e[:backtrace].first(3).join(' ')}") }
  log
end

def ratio(a, b); (b && b > 0 && a) ? (a.to_f / b) : 0; end
def near(x, want, tol = 0.04); (x - want).abs <= tol * [want, 1].max; end

# One battle with BOTH sides scripted: mine/theirs are Pokemon, my_moves/their_moves
# one move per round. Rolls are fixed (pbRandom(x) = x/2: no random crits, no
# misses, the middle damage roll). Returns [rows, log]; a row is taken after
# every round: [damage to me, damage to them, *whatever the block returns].
def duel(title, mine, theirs, my_moves, their_moves, field: :MEADOW, at_start: nil, zmove: nil, &snap)
  fresh
  $player.party = [mine]
  rows = []
  plan = { 0 => my_moves.dup, 1 => their_moves.dup }
  hp   = nil
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| x / 2 }
    started = false
    ai = battle.instance_variable_get(:@battleAI)
    ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      if !started
        started = true
        hp = [@battle.battlers[0].hp, @battle.battlers[1].hp]
        at_start&.call(@battle)
      end
      mv = plan[idx & 1].shift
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
      @battle.pbRegisterMove(idx, i, false)
      # zmove: the player's first move is unleashed as this Z-move (built on it, as in a battle)
      if zmove && idx == 0 && !@z_done
        @z_done = true
        @battle.choices[0][2] = PrismfallZ.build(@battle, b.moves[i], zmove)
      end
    end
    battle.define_singleton_method(:pbEndOfRoundPhase) do
      ret = super()
      now = [battlers[0].hp, battlers[1].hp]
      rows << [hp[0] - now[0], hp[1] - now[1]] + Array(snap ? snap.call(self) : nil)
      hp = now
      ret
    end
  end
  log = run(title, setup) do
    setBattleRule("canLose"); setBattleRule("field", field)
    TrainerBattle.start_core(foe_trainer([theirs]))
  end
  [rows, log]
end

# Both test Pokemon have Clear Body unless a check names another ability.
def wall(species = :WAILORD, moves = [:SPLASH], item = nil, ability: :CLEARBODY)
  god(mk(species, 50, moves, item, ability: ability), :speed => 1)
end

def striker(species, moves, item = nil, ability: :CLEARBODY)
  god(mk(species, 100, moves, item, ability: ability))
end

# One round of a double battle: `at_start` runs before the first move, battler 0 uses `move`, everything else
# Splashes, `after` runs at the end of the round. Returns the log.
def double_round(title, mine, theirs, move, at_start, dfield = :MEADOW, moves2 = nil, &after)
  fresh
  $player.party = mine
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| x / 2 }
    started = false
    rounds = 0
    ai = battle.instance_variable_get(:@battleAI)
    ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      if !started
        started = true
        at_start&.call(@battle)
      end
      if rounds >= 1
        @battle.decision = 3
        next
      end
      want = (idx == 0) ? move : ((moves2 && moves2[idx]) || :SPLASH)
      i = b.moves.index { |m| m.id == want }
      if !i
        b.moves[0] = Battle::Move.from_pokemon_move(@battle, Pokemon::Move.new(want))
        i = 0
      end
      @battle.pbRegisterMove(idx, i, false)
    end
    battle.define_singleton_method(:pbEndOfRoundPhase) do
      ret = super()
      rounds += 1
      after&.call(self)
      ret
    end
  end
  run(title, setup) do
    setBattleRule("canLose"); setBattleRule("double"); setBattleRule("field", dfield)
    TrainerBattle.start_core(foe_trainer(theirs))
  end
end

# Damage of the first hit of `move` on the field, divided by the same hit on no field.
def field_ratio(attacker, move, target, item: nil, ability: :CLEARBODY)
  on,  log = duel("Combo: #{attacker} #{move} into #{target}", striker(attacker, [move], item, ability: ability), wall(target), [move], [:SPLASH])
  off, _   = duel("No field: #{attacker} #{move} into #{target}", striker(attacker, [move], item, ability: ability), wall(target), [move], [:SPLASH], field: :NONE)
  [ratio(on[0][1], off[0][1]).round(3), log]
end

STG4 = [:ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPECIAL_DEFENSE]
def stages(b, list = STG4 + [:SPEED, :ACCURACY]); list.map { |st| b.stages[st] }; end


FE = FieldEffects
ORIG_NIGHT = FE.method(:night?)
def at_night(on)
  FE.define_singleton_method(:night?) { on }
  yield
ensure
  FE.define_singleton_method(:night?, ORIG_NIGHT)
end

# Runs two (or three) rounds: the player's moves, the foe's moves; returns the field after each round.
def combo_run(title, field, mine, theirs, my_moves, their_moves)
  fields = []
  _, log = duel(title, mine, theirs, my_moves, their_moves, field: field) { |b| fields << FE.current(b); nil }
  [fields, log]
end
NOW = { :day => false, :night => true }.freeze

#-------------------------------------------------------------------------------
section("1. Each combo, where and when it makes sense")
cases = [
  ["Sunshower on a Meadow by day", :MEADOW, :day, [:RAINDANCE, :SUNNYDAY], :RAINBOW],
  ["Sunshower on a Meadow at night", :MEADOW, :night, [:RAINDANCE, :SUNNYDAY], :MEADOW],
  ["Sunshower in a Cave (no sky)", :CAVE, :day, [:RAINDANCE, :SUNNYDAY], :CAVE],
  ["Rain and Hurricane on a Mountain", :MOUNTAIN, :night, [:RAINDANCE, :HURRICANE], :STORMFRONT],
  ["Rain and Tailwind on a Beach", :BEACH, :day, [:RAINDANCE, :TAILWIND], :STORMFRONT],
  ["Moonlight and Swift on a Mountain at night", :MOUNTAIN, :night, [:MOONLIGHT, :SWIFT], :STARLIGHT],
  ["Moonlight and Swift on a Mountain by day", :MOUNTAIN, :day, [:MOONLIGHT, :SWIFT], :MOUNTAIN],
  ["Hypnosis then Dream Eater under the New Moon", :NEW_MOON, :day, [:HYPNOSIS, :DREAMEATER], :MINDSCAPE],
  ["Charge then Discharge in the City at night", :CITY, :night, [:CHARGE, :DISCHARGE], :NEON_GRID],
  ["Charge then Discharge in the City by day", :CITY, :day, [:CHARGE, :DISCHARGE], :CITY],
  ["Gravity then Earthquake in a Cave", :CAVE, :day, [:GRAVITY, :EARTHQUAKE], :DEEP_EARTH],
  ["Gravity then Earthquake on a Meadow (no deep below)", :MEADOW, :day, [:GRAVITY, :EARTHQUAKE], :MEADOW]
]
results = {}
cases.each do |title, field, time, moves, want|
  got = nil
  at_night(NOW[time]) do
    fields, log = combo_run("Combo: #{title}", field, striker(:MEW, moves), wall(:SNORLAX, [:SPLASH], nil, ability: :CLEARBODY),
                            moves, [:SPLASH] * moves.size)
    got = [fields.last, log.errors.empty?]
  end
  results[title] = got
  check("#{title} -> #{FE.name_of(want)}", got == [want, true], got.inspect)
end

#-------------------------------------------------------------------------------
section("2. The rules of a combo")
r = nil
at_night(false) { r, = combo_run("Combo: sunshower reversed", :MEADOW, striker(:MEW, [:SUNNYDAY, :RAINDANCE]), wall, [:SUNNYDAY, :RAINDANCE], [:SPLASH, :SPLASH]) }
check("Either order: Sunny Day then Rain Dance also makes the rainbow", r.last == :RAINBOW, r.inspect)
at_night(false) { r, = combo_run("Combo: dream first", :NEW_MOON, striker(:MEW, [:DREAMEATER, :HYPNOSIS]), wall(:SNORLAX, [:SPLASH], nil, ability: :CLEARBODY), [:DREAMEATER, :HYPNOSIS], [:SPLASH, :SPLASH]) }
check("A combo with an order keeps it: Dream Eater before Hypnosis does nothing", r.last == :NEW_MOON, r.inspect)
at_night(false) { r, = combo_run("Combo: too slow", :MEADOW, striker(:MEW, [:RAINDANCE, :SPLASH, :SUNNYDAY]), wall, [:RAINDANCE, :SPLASH, :SUNNYDAY], [:SPLASH] * 3) }
check("The second move must come within a round of the first (Rain Dance, a wasted turn, Sunny Day: no rainbow)", r.last == :MEADOW, r.inspect)
at_night(false) { r, = combo_run("Combo: the foe finishes it", :MEADOW, striker(:MEW, [:RAINDANCE]), wall(:SNORLAX, [:SUNNYDAY]), [:RAINDANCE], [:SUNNYDAY]) }
check("Either side can finish it: your Rain Dance, the foe's Sunny Day", r.last == :RAINBOW, r.inspect)

#-------------------------------------------------------------------------------
section("3. Pledges")
pl = {}
[["Fire + Water on a Meadow", :MEADOW, :WATERPLEDGE, :FIREPLEDGE, :RAINBOW],
 ["Fire + Grass on a Meadow", :MEADOW, :GRASSPLEDGE, :FIREPLEDGE, :WILDFIRE],
 ["Fire + Grass in a Cave", :CAVE, :GRASSPLEDGE, :FIREPLEDGE, :CAVE],
 ["Water + Grass on a Meadow", :MEADOW, :WATERPLEDGE, :GRASSPLEDGE, :SWAMP]].each do |title, field, m0, m2, want|
  got = nil
  double_round("Pledges: #{title}", [striker(:MEW, [m0]), wall(:MEW, [m2], nil, ability: :CLEARBODY)], [wall, wall], m0, nil, field, { 2 => m2 }) { |b| got = FE.current(b) }
  pl[title] = got
  check("#{title} -> #{FE.name_of(want)}", got == want, got.inspect)
end

#-------------------------------------------------------------------------------
section("4. The Field Notes")
lines = FE::FieldNotes.effect_lines(:MEADOW)
check("A Meadow's notes list its combos (#{lines.count { |l| l.start_with?('Combo:') }})",
      lines.any? { |l| l.include?("Combo: Rain Dance + Sunny Day") && l.include?("(by day)") } &&
      lines.any? { |l| l.include?("Combo: Moonlight + ") && l.include?("(at night)") }, lines.grep(/Combo/).inspect)

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Field combos - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_field_combos.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
