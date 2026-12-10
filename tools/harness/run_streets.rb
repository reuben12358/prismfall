#===============================================================================
# Prismfall Field Effects - headless test of :BACK_ALLEY and :CITY (after Rejuvenation's pair): the Long Drop and the
# Lowlight; the Smokestack Parade and Lower Crownhaven.
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_streets.rb
# Through the real Essentials v21.1 battle code, the player's moves scripted and the damage rolls fixed:
#   1. the Back Alley's damage rules against the same hits with no field; Thief when there is something to take
#   2. the Back Alley's other rules: healing cut by a third, Poison Gas, entry abilities, Frisk, Hustle, stat moves,
#      Pursuit, the seed
#   3. the City's damage rules and its other rules
#   4. each turns into the other
#   5. the maps that take them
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

def ratio(a, b); (b && b > 0 && a) ? (a.to_f / b) : 0; end
def near(x, want, tol = 0.02); (x - want).abs < tol; end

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
def hits(title, field, moves, wall: :BLASTOISE, wall_item: nil, ability: nil)
  mew = god(mk(:MEW, 100, [moves.first]))
  mew.ability = ability if ability
  rows, log = play(title, field, [mew], [god(mk(wall, 5, [:SPLASH], wall_item), :speed => 1)], moves) { |b| [b.battlers[1].hp, b.battlers[0].item_id] }
  hp = [60_000] + rows.map { |r| r[0] }
  [hp.each_cons(2).map { |a, b| a - b }, log, rows]
end

# One round with `lead` in front; returns the snapshot row.
def entry(title, field, lead, foe = nil, &snap)
  rows, log = play(title, field, [lead], [foe || god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)], [:SPLASH], &snap)
  [rows[0], log]
end

#-------------------------------------------------------------------------------
section("1. Back Alley: the damage rules, against the same hits with no field")
list = [:FIRSTIMPRESSION, :CRUNCH, :DARKPULSE, :NIGHTSLASH, :XSCISSOR, :BUGBUZZ, :SLUDGEBOMB, :FLASHCANNON, :MOONBLAST, :POISONJAB, :EMBER]
on, log_on = hits("Back Alley: eleven moves into a wall", :BACK_ALLEY, list)
off, _     = hits("No field: the same eleven moves", :NONE, list)
r = list.each_with_index.map { |m, i| [m, ratio(on[i], off[i]).round(3)] }.to_h
check("physical Dark x1.5 (Crunch); special Dark gets nothing (Dark Pulse)", near(r[:CRUNCH], 1.5) && near(r[:DARKPULSE], 1.0), r.inspect)
check("Bug, Poison and Steel x1.3 (Bug Buzz, Sludge Bomb, Flash Cannon); Fairy x0.5 (Moonblast); Ember untouched",
      near(r[:BUGBUZZ], 1.3) && near(r[:SLUDGEBOMB], 1.3) && near(r[:FLASHCANNON], 1.3) && near(r[:MOONBLAST], 0.5) && near(r[:EMBER], 1.0), r.inspect)
check("a knife in the dark x1.5, its own boost only: Night Slash (not x2.25), X-Scissor (not x1.95)", near(r[:NIGHTSLASH], 1.5) && near(r[:XSCISSOR], 1.5), r.inspect)
check("watch your back x1.5 (Poison Jab, not x1.95)", near(r[:POISONJAB], 1.5), r[:POISONJAB])
check("First Impression x1.5 (and Dark type: still neutral into a Water type)", near(r[:FIRSTIMPRESSION], 1.5), r[:FIRSTIMPRESSION])
check("the alley speaks for the Pokemon", log_on.text.include?("Street rules!") && log_on.text.include?("This is no place for fairytales..."), "")
th, _, rows_th = hits("Back Alley: Thief, twice, into a wall holding a Smooth Rock", :BACK_ALLEY, [:THIEF, :THIEF], :wall_item => :SMOOTHROCK)
th0, _         = hits("No field: Thief, twice", :NONE, [:THIEF, :THIEF], :wall_item => :SMOOTHROCK)
check("Thief x2 when there is something to take, and the user ends up holding it", near(ratio(th[0], th0[0]), 2.0) && rows_th[0][1] == :SMOOTHROCK, [ratio(th[0], th0[0]).round(3), rows_th[0]].inspect)
check("with its hands full the second Thief is an ordinary one (x1)", near(ratio(th[1], th0[1]), 1.0), ratio(th[1], th0[1]).round(3))
hu, _  = hits("Back Alley: Hustle's Vital Throw (it cannot miss)", :BACK_ALLEY, [:VITALTHROW], :ability => :HUSTLE)
hu0, _ = hits("No field: Hustle's Vital Throw", :NONE, [:VITALTHROW], :ability => :HUSTLE)
check("Hustle is x1.75 strong here, not x1.5 (x1.167 on top)", near(ratio(hu[0], hu0[0]), 1.75 / 1.5), ratio(hu[0], hu0[0]).round(3))

#-------------------------------------------------------------------------------
section("2. Back Alley: the other rules")
low = god(mk(:MEW, 100, [:RECOVER])); low.instance_variable_set(:@hp, 1_000)
rows, log = play("Back Alley: Recover, then Poison Gas, Nasty Plot, Snarl", :BACK_ALLEY, [low],
                 [god(mk(:BLISSEY, 100, [:SPLASH]), :speed => 1)], [:RECOVER, :POISONGAS, :NASTYPLOT, :SNARL]) { |b|
  me, foe = b.battlers[0], b.battlers[1]
  [me.hp, foe.status, foe.effects[PBEffects::Toxic], me.stages[:SPECIAL_ATTACK], foe.stages[:SPECIAL_ATTACK]]
}
check("healing is cut by a third: Recover restores 20,000 of 60,000, not 30,000", rows[0] && rows[0][0] == 21_000, rows[0].inspect)
check("Poison Gas leaves its target badly poisoned", rows[1] && rows[1][1] == :POISON && rows[1][2] > 0 && log.text.include?("turned the opposing Blissey's poison bad!"), rows[1].inspect)
check("Nasty Plot raises Sp. Atk three stages", rows[2] && rows[2][3] == 3, rows[2].inspect)
check("Snarl lowers Sp. Atk two stages", rows[3] && rows[3][4] == -2, rows[3].inspect)

lead = god(mk(:MEW, 100, [:SPLASH])); lead.ability = :PICKPOCKET
row, _ = entry("Back Alley: Pickpocket comes in", :BACK_ALLEY, lead) { |b| [b.battlers[0].stages[:ATTACK]] }
check("Pickpocket +1 Attack on entry", row == [1], row.inspect)
lead = god(mk(:MEW, 100, [:SPLASH])); lead.ability = :ANTICIPATION
row, _ = entry("Back Alley: Anticipation comes in", :BACK_ALLEY, lead) { |b| me = b.battlers[0]; [me.stages[:DEFENSE], me.stages[:SPECIAL_DEFENSE]] }
check("Anticipation +1 Defense and +1 Sp. Def on entry", row == [1, 1], row.inspect)
lead = god(mk(:MEW, 100, [:SPLASH])); lead.ability = :FRISK
row, log = entry("Back Alley: Frisk comes in empty-handed", :BACK_ALLEY, lead, god(mk(:SNORLAX, 100, [:SPLASH], :SMOOTHROCK), :speed => 1)) { |b| [b.battlers[0].item_id, b.battlers[1].item_id] }
check("Frisk keeps the item it finds", row == [:SMOOTHROCK, nil] && log.text.include?("frisked the opposing Snorlax and kept its Smooth Rock!"), row.inspect)
lead = god(mk(:MEW, 100, [:SPLASH], :SYNTHETICSEED))
row, _ = entry("Back Alley: the Synthetic Seed", :BACK_ALLEY, lead) { |b| me = b.battlers[0]; [me.stages[:ATTACK], me.stages[:ACCURACY], me.item_id] }
check("Synthetic Seed: +1 Attack and +1 accuracy, used up", row == [1, 1, nil], row.inspect)

rows, log = play("Back Alley: Pursuit takes a knockout", :BACK_ALLEY, [god(mk(:MEW, 100, [:PURSUIT]))],
                 [mk(:RATTATA, 5, [:SPLASH]), god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)], [:PURSUIT]) { |b| [b.battlers[0].stages[:SPEED]] }
check("a knockout with Pursuit gives +1 Speed", rows[0] == [1] && log.text.include?("ran its mark down!"), rows.inspect)

#-------------------------------------------------------------------------------
section("3. The City")
list = [:FIRSTIMPRESSION, :BODYSLAM, :HYPERVOICE, :PAYDAY, :BUGBUZZ, :SLUDGEBOMB, :FLASHCANNON, :MOONBLAST, :CRUNCH]
on, log_on = hits("City: nine moves into a wall", :CITY, list)
off, _     = hits("No field: the same nine moves", :NONE, list)
r = list.each_with_index.map { |m, i| [m, ratio(on[i], off[i]).round(3)] }.to_h
check("physical Normal x1.5 (Body Slam); special Normal gets nothing (Hyper Voice)", near(r[:BODYSLAM], 1.5) && near(r[:HYPERVOICE], 1.0), r.inspect)
check("Bug, Poison and Steel x1.3; Fairy and Dark untouched here", near(r[:BUGBUZZ], 1.3) && near(r[:SLUDGEBOMB], 1.3) && near(r[:FLASHCANNON], 1.3) &&
      near(r[:MOONBLAST], 1.0) && near(r[:CRUNCH], 1.0), r.inspect)
check("street moves x1.5, their own boost only: Pay Day (not x2.25), First Impression", near(r[:PAYDAY], 1.5) && near(r[:FIRSTIMPRESSION], 1.5), r.inspect)
lead = god(mk(:MEW, 100, [:SPLASH])); lead.ability = :EARLYBIRD
row, _ = entry("City: Early Bird comes in", :CITY, lead) { |b| [b.battlers[0].stages[:ATTACK]] }
check("Early Bird +1 Attack on entry", row == [1], row.inspect)
lead = god(mk(:MEW, 100, [:SPLASH])); lead.ability = :FRISK
row, _ = entry("City: Frisk comes in", :CITY, lead) { |b| [b.battlers[1].stages[:SPECIAL_DEFENSE]] }
check("Frisk lowers the foe's Sp. Def one stage", row == [-1], row.inspect)
low = god(mk(:MEW, 100, [:WORKUP], :ORANBERRY)); low.instance_variable_set(:@hp, 1_000)
rows, log = play("City: Work Up, Poison Gas, Recover, Recycle", :CITY, [low], [god(mk(:BLISSEY, 100, [:SPLASH]), :speed => 1)],
                 [:WORKUP, :POISONGAS, :RECOVER, :RECYCLE]) { |b|
  me, foe = b.battlers[0], b.battlers[1]
  [me.stages[:ATTACK], me.stages[:SPECIAL_ATTACK], foe.effects[PBEffects::Toxic], me.hp, me.item_id, [:ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPECIAL_DEFENSE, :SPEED, :ACCURACY, :EVASION].sum { |x| me.stages[x] }]
}
check("Work Up raises Attack and Sp. Atk two stages", rows[0] && rows[0][0] == 2 && rows[0][1] == 2, rows[0].inspect)
check("Poison Gas leaves its target badly poisoned here too", rows[1] && rows[1][2] > 0, rows[1].inspect)
check("healing is not cut on the open street: Recover restores a full half", rows[2] && rows[1] && rows[2][3] - rows[1][3] == 30_000, [rows[1] && rows[1][3], rows[2] && rows[2][3]].inspect)
check("Recycle brings the berry back and raises one stat at random", rows[3] && rows[3][4] == :ORANBERRY && rows[3][5] == rows[2][5] + 1 &&
      log.text.include?("found a use for what the city threw away!"), rows.last(2).inspect)

#-------------------------------------------------------------------------------
section("4. Each turns into the other")
rows, log = play("Back Alley: Boomburst, then Thief", :BACK_ALLEY, [god(mk(:MEW, 100, [:BOOMBURST]))],
                 [god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)], [:BOOMBURST, :SPLASH, :THIEF, :SPLASH]) { |b| [FE.current(b)] }
check("noise brings the watch: Back Alley -> City", rows[0] == [:CITY] && log.text.include?("The noise brought the watch running!"), rows.inspect)
check("a thief on the run: City -> Back Alley", rows[2] == [:BACK_ALLEY] && log.text.include?("The thief bolted down a side passage"), rows.inspect)

#-------------------------------------------------------------------------------
section("5. The maps")
FakeBattle = Struct.new(:wild) do
  def wildBattle?; wild; end
  def opponent; nil; end
  def environment; :None; end
end
FakeMap = Struct.new(:map_id)
keep_map = $game_map
begin
  got = [672, 181, 811, 480, 496, 497, 692, 180].map { |mid| $game_map = FakeMap.new(mid); [mid, FE.default_field_for_battle(FakeBattle.new(false))[0]] }.to_h
  check("the Long Drop and the Lowlight are the Back Alley; the Smokestack Parade and Lower Crownhaven's three street maps are the City; the Tailings and the Concourse keep their own",
        got == { 672 => :BACK_ALLEY, 181 => :BACK_ALLEY, 811 => :CITY, 480 => :CITY, 496 => :CITY, 497 => :CITY, 692 => :SCRAPYARD, 180 => :NEON_GRID }, got.inspect)
ensure
  $game_map = keep_map
end

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Back Alley and City - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_streets.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
