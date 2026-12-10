#===============================================================================
# Prismfall Field Effects - headless test of :GLITCH (after Reborn's Glitch Field): the Meridian Black Site.
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_glitch.rb
# Through the real Essentials v21.1 battle code, the player's moves scripted and the damage rolls fixed:
#   1. category by type, and the one Special stat
#   2. the old type chart, and Fairy as ???
#   3. the rest: Psychic, critical hits by Speed, no recharge after a knockout, Explosion, Roar, the seed
#   4. the map
# Mew attacks in most of these: its Attack and Sp. Atk are equal, so a change of category alone moves nothing and
# what is measured is the rule under test.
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
section("1. Category by type, and one Special stat")
row, _ = entry("Glitch: what the moves are read as", :GLITCH, god(mk(:MEW, 100, [:FIREPUNCH, :SHADOWBALL, :MOONBLAST, :SPLASH]))) { |b|
  b.battlers[0].moves.map { |m| [m.id, m.physicalMove?, m.specialMove?, m.statusMove?] }
}
cat = (row || []).map { |id, ph, sp, st| [id, st ? :status : (ph ? :physical : (sp ? :special : :neither))] }.to_h
check("Fire Punch (a Fire move) is special and Shadow Ball (a Ghost move) is physical", cat[:FIREPUNCH] == :special && cat[:SHADOWBALL] == :physical, cat.inspect)
check("a Fairy move keeps its own category, and a status move stays a status move", cat[:MOONBLAST] == :special && cat[:SPLASH] == :status, cat.inspect)
row0, _ = entry("No field: what the moves are", :NONE, god(mk(:MEW, 100, [:FIREPUNCH, :SHADOWBALL, :SPLASH]))) { |b| b.battlers[0].moves.map { |m| [m.id, m.physicalMove?] } }
check("(with no field Fire Punch is physical and Shadow Ball is not)", row0.to_h.slice(:FIREPUNCH, :SHADOWBALL) == { :FIREPUNCH => true, :SHADOWBALL => false }, row0.inspect)

# Alakazam's Shadow Ball is physical here: it strikes with Attack 136 in place of Sp. Atk 306, into Defense in place of Sp. Def.
stat = nil
kz = lambda do |field|
  rows, _ = play("#{field}: Alakazam's Shadow Ball into a wall", field, [god(mk(:ALAKAZAM, 100, [:SHADOWBALL]))],
                 [god(mk(:BLASTOISE, 5, [:SPLASH]), :speed => 1)], [:SHADOWBALL]) { |b|
    me, foe = b.battlers[0], b.battlers[1]
    stat ||= (me.attack.to_f / me.spatk) * (foe.spdef.to_f / foe.defense)
    [foe.hp]
  }
  60_000 - rows[0][0]
end
a, b0 = kz.call(:GLITCH), kz.call(:NONE)
check("a frail special attacker's Ghost move hits with its Attack (#{a} against #{b0}, x#{stat && stat.round(3)} by the stats)", near(ratio(a, b0), stat, 0.05), ratio(a, b0).round(3))

# One Special stat: Blissey's Flamethrower uses its Sp. Def (the higher), and Alakazam takes it on its Sp. Atk (the higher).
want = nil
one = lambda do |field|
  rows, _ = play("#{field}: Blissey's Flamethrower into an Alakazam wall", field, [god(mk(:BLISSEY, 100, [:FLAMETHROWER]))],
                 [god(mk(:ALAKAZAM, 5, [:SPLASH]), :speed => 1)], [:FLAMETHROWER]) { |b|
    me, foe = b.battlers[0], b.battlers[1]
    want ||= (me.spdef.to_f / me.spatk) * (foe.spdef.to_f / foe.spatk)
    [foe.hp]
  }
  60_000 - rows[0][0]
end
a, b0 = one.call(:GLITCH), one.call(:NONE)
check("one Special stat on both sides: the higher of Sp. Atk and Sp. Def attacks, the higher defends (x#{want && want.round(3)} by the stats)", near(ratio(a, b0), want, 0.06), ratio(a, b0).round(3))

#-------------------------------------------------------------------------------
section("2. The old chart")
pair = lambda do |move, wall|
  on, log = hits("Glitch: #{move} into #{wall}", :GLITCH, [move], :wall => wall)
  off, _  = hits("No field: #{move} into #{wall}", :NONE, [move], :wall => wall)
  [on[0], off[0], log]
end
on, off, _ = pair.call(:DRAGONPULSE, :DRATINI)
check("Dragon is always neutral: Dragon Pulse into a Dragon is x0.5 of what it was", near(ratio(on, off), 0.5), ratio(on, off).round(3))
on, off, _ = pair.call(:XSCISSOR, :GRIMER)
check("Bug is super effective on Poison (x4 of the resisted hit)", near(ratio(on, off), 4.0, 0.08), ratio(on, off).round(3))
on, off, _ = pair.call(:SLUDGEBOMB, :SCYTHER)
check("Poison is super effective on Bug (x2)", near(ratio(on, off), 2.0, 0.04), ratio(on, off).round(3))
on, off, _ = pair.call(:ICEBEAM, :PONYTA)
check("Ice is neutral on Fire (x2 of the resisted hit)", near(ratio(on, off), 2.0, 0.04), ratio(on, off).round(3))
on, off, log = pair.call(:SHADOWBALL, :ABRA)
check("Ghost moves do nothing to a Psychic type", on == 0 && off > 0, [on, off].inspect)
on, off, log = pair.call(:MOONBLAST, :DRATINI)
check("a Fairy move is ??? type: neutral into a Dragon (x0.5 of the super-effective hit), and the Lattice says so",
      near(ratio(on, off), 0.5) && log.text.include?("type not found. Reading as ???."), ratio(on, off).round(3))

#-------------------------------------------------------------------------------
section("3. The rest")
on, off, _ = pair.call(:PSYCHIC, :BLASTOISE)
check("Psychic x1.2", near(ratio(on, off), 1.2), ratio(on, off).round(3))
row, _ = entry("Glitch: critical hits by Speed", :GLITCH, god(mk(:MEW, 100, [:TACKLE, :SPLASH]))) { |b|
  me, foe = b.battlers[0], b.battlers[1]
  tackle = me.moves.find { |m| m.id == :TACKLE }
  [FE.crit_change(b, me, foe, tackle, :NORMAL), FE.crit_change(b, foe, me, tackle, :NORMAL)]
}
check("the faster species lands critical hits one stage more easily (Mew on Snorlax +1, Snorlax on Mew +0)", row && row[0][0] == 1 && row[1][0] == 0, row.inspect)
rows, log = play("Glitch: Hyper Beam takes a knockout, then hits a wall", :GLITCH, [god(mk(:MEW, 100, [:HYPERBEAM]))],
                 [mk(:RATTATA, 5, [:SPLASH]), god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)], [:HYPERBEAM, :HYPERBEAM]) { |b| [b.battlers[0].effects[PBEffects::HyperBeam]] }
check("no recharge after a knockout, and the usual recharge after a hit that is not one",
      rows[0] == [0] && rows[1] && rows[1][0] > 0 && log.text.include?("skips its recharge."), rows.inspect)
boom = lambda do |field|
  rows, _ = play("#{field}: Explosion into a wall", field, [god(mk(:MEW, 100, [:EXPLOSION])), mk(:MAGIKARP, 100, [:SPLASH])],
                 [god(mk(:BLASTOISE, 5, [:SPLASH]), :speed => 1)], [:EXPLOSION, :SPLASH]) { |b| [b.battlers[1].hp] }
  60_000 - rows[0][0]
end
a, b0 = boom.call(:GLITCH), boom.call(:NONE)
check("Explosion halves the target's Defense (x2)", near(ratio(a, b0), 2.0, 0.05), ratio(a, b0).round(3))
rows, log = play("Glitch: Roar", :GLITCH, [god(mk(:MEW, 100, [:ROAR]))],
                 [god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1), mk(:MAGIKARP, 100, [:SPLASH])], [:ROAR]) { |b| [b.battlers[1].species] }
check("Roar is not found", rows[0] == [:SNORLAX] && log.text.include?("ERR. Move not found."), rows.inspect)
row, log = entry("Glitch: the Synthetic Seed", :GLITCH, god(mk(:MEW, 100, [:SPLASH], :SYNTHETICSEED))) { |b|
  me = b.battlers[0]; [me.stages[:DEFENSE], me.stages[:SPECIAL_DEFENSE], me.pbTypes(true), me.item_id]
}
check("Synthetic Seed: +1 Defense, +1 Sp. Def, the holder is ??? type", row == [1, 1, [:QMARKS], nil], row.inspect)

#-------------------------------------------------------------------------------
section("4. The map")
FakeBattle = Struct.new(:wild) do
  def wildBattle?; wild; end
  def opponent; nil; end
  def environment; :None; end
end
FakeMap = Struct.new(:map_id)
keep_map = $game_map
begin
  got = [699, 199].map { |mid| $game_map = FakeMap.new(mid); [mid, FE.default_field_for_battle(FakeBattle.new(false))[0]] }.to_h
  check("the Meridian Black Site is the Glitch; the Dark Stone Core keeps the Factory", got == { 699 => :GLITCH, 199 => :FACTORY }, got.inspect)
ensure
  $game_map = keep_map
end

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Glitch - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_glitch.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
