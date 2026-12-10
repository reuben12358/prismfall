#===============================================================================
# Prismfall Field Effects - headless test of :MIRROR_ARENA (after Reborn's Mirror Arena): the Mirror Mere, the Hall of
# Mirrors, the Speculum.
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_mirror_arena.rb
# Through the real Essentials v21.1 battle code, the player's moves scripted and the damage rolls fixed:
#   1. hiding and finding: critical-hit stages from accuracy and evasion, beams that find a hidden target, a charge
#      at a reflection
#   2. light, Mirror Shot, screens, Mirror Coat
#   3. what comes in: abilities, items, the seed
#   4. the shatter -> Inverse, and Topsy-Turvy back
#   5. the maps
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
section("1. Hiding and finding")
rows, log = play("Mirror Arena: the foe hides, then a beam and a charge", :MIRROR_ARENA, [god(mk(:MEW, 100, [:ICEBEAM, :TACKLE, :SPLASH]))],
                 [god(mk(:SNORLAX, 100, [:DOUBLETEAM]), :speed => 1)], [:SPLASH, :SPLASH, :SPLASH, :ICEBEAM, :TACKLE]) { |b|
  me, foe = b.battlers[0], b.battlers[1]
  beam = me.moves.find { |m| m.id == :ICEBEAM }
  tack = me.moves.find { |m| m.id == :TACKLE }
  [foe.hp, foe.stages[:EVASION], me.hp, beam && FE.damage_multiplier(b, me, foe, beam, :ICE), tack && FE.crit_change(b, foe, me, tack, :NORMAL)[0]]
}
check("Double Team raises evasion two stages a time", rows[0] && rows[0][1] == 2 && rows[2] && rows[2][1] == 6, rows.map { |r| r[1] }.inspect)
check("each raised stage is a stage of critical-hit chance for the one hiding, up to three (2 after one Double Team, 3 after two)",
      rows[0] && rows[0][4] == 2 && rows[1] && rows[1][4] == 3, rows.map { |r| r[4] }.inspect)
check("a reflected beam is x2 into a hidden target", rows[2] && near(rows[2][3], 2.0), rows[2] && rows[2][3])
check("and a special beam finds a target at +6 evasion (Ice Beam lands)", rows[3] && rows[2] && rows[3][0] < rows[2][0], [rows[2] && rows[2][0], rows[3] && rows[3][0]].inspect)
check("a physical contact move that misses goes through a mirror: the user loses 1/4 max HP (60,000 -> 45,000)",
      rows[4] && rows[4][2] == 45_000 && rows[4][0] == rows[3][0] && log.text.include?("went straight through a mirror!"), rows[4].inspect)
check("and the target it missed loses one of its reflections (a stage of raised evasion; it Double Teams again after)",
      log.text.scan("One of the opposing Snorlax's reflections is gone!").length == 1, "")
row, _ = entry("Mirror Arena: nobody hiding", :MIRROR_ARENA, god(mk(:MEW, 100, [:ICEBEAM, :SPLASH]))) { |b|
  me, foe = b.battlers[0], b.battlers[1]
  beam = me.moves.find { |m| m.id == :ICEBEAM }
  [FE.damage_multiplier(b, me, foe, beam, :ICE), FE.crit_change(b, me, foe, beam, :ICE)[0]]
}
check("with nobody hiding a beam is an ordinary beam and there is no extra critical-hit chance", row && near(row[0], 1.0) && row[1] == 0, row.inspect)

#-------------------------------------------------------------------------------
section("2. Light, Mirror Shot, screens, Mirror Coat")
list = [:FLASHCANNON, :MIRRORSHOT, :TACKLE]
on, _, _  = hits("Mirror Arena: Flash Cannon, Mirror Shot, Tackle", :MIRROR_ARENA, list)
off, _, _ = hits("No field: the same three", :NONE, list)
r = list.each_with_index.map { |m, i| [m, ratio(on[i], off[i]).round(3)] }.to_h
check("light x1.5 (Flash Cannon), Mirror Shot x2, Tackle untouched", near(r[:FLASHCANNON], 1.5) && near(r[:MIRRORSHOT], 2.0) && near(r[:TACKLE], 1.0), r.inspect)
rows, log = play("Mirror Arena: Mirror Shot, Reflect, Flash", :MIRROR_ARENA, [god(mk(:MEW, 100, [:MIRRORSHOT]))],
                 [god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)], [:MIRRORSHOT, :REFLECT, :FLASH]) { |b|
  me, foe = b.battlers[0], b.battlers[1]
  [foe.stages[:ACCURACY], me.stages[:EVASION], b.sides[0].effects[PBEffects::Reflect]]
}
check("Mirror Shot always lowers accuracy", rows[0] && rows[0][0] == -1, rows[0].inspect)
check("Reflect lasts 3 turns longer (7 left after its own round) and gives the user +1 evasion", rows[1] && rows[1][2] == 7 && rows[1][1] == 1, rows[1].inspect)
check("Flash lowers accuracy two stages (-1 -> -3)", rows[2] && rows[2][0] == -3, rows[2].inspect)
rows, log = play("Mirror Arena: Mirror Coat into a Water Gun", :MIRROR_ARENA, [god(mk(:MEW, 100, [:MIRRORCOAT]))],
                 [god(mk(:SNORLAX, 100, [:WATERGUN]), :speed => 1)], [:MIRRORCOAT]) { |b|
  me = b.battlers[0]
  [me.stages[:EVASION], me.stages[:DEFENSE], me.stages[:SPECIAL_DEFENSE]]
}
check("a Mirror Coat that lands: +1 evasion, +1 Defense, +1 Sp. Def", rows[0] == [1, 1, 1], rows.inspect)

#-------------------------------------------------------------------------------
section("3. What comes in")
lead = god(mk(:MEW, 100, [:SPLASH])); lead.ability = :SANDVEIL
row, _ = entry("Mirror Arena: Sand Veil comes in", :MIRROR_ARENA, lead) { |b| [b.battlers[0].stages[:EVASION]] }
check("Sand Veil +1 evasion on entry", row == [1], row.inspect)
lead = god(mk(:MEW, 100, [:SPLASH], :BRIGHTPOWDER))
row, _ = entry("Mirror Arena: Bright Powder comes in", :MIRROR_ARENA, lead) { |b| [b.battlers[0].stages[:EVASION]] }
check("a held Bright Powder +1 evasion on entry", row == [1], row.inspect)
lead = god(mk(:MEW, 100, [:SPLASH])); lead.ability = :KEENEYE
row, log = entry("Mirror Arena: Keen Eye comes in", :MIRROR_ARENA, lead) { |b| me = b.battlers[0]; [me.stages[:ACCURACY], me.effects[PBEffects::LaserFocus] > 0] }
check("Keen Eye +1 accuracy and Laser Focus on entry", row == [1, true], row.inspect)
lead = god(mk(:MEW, 100, [:SPLASH])); lead.ability = :ILLUMINATE
row, _ = entry("Mirror Arena: Illuminate comes in", :MIRROR_ARENA, lead) { |b| [b.battlers[1].stages[:ACCURACY]] }
check("Illuminate lowers the foe's accuracy one stage", row == [-1], row.inspect)
lead = god(mk(:MEW, 100, [:SPLASH], :SYNTHETICSEED))
row, _ = entry("Mirror Arena: the Synthetic Seed", :MIRROR_ARENA, lead) { |b| me = b.battlers[0]; [me.stages[:EVASION], me.item_id] }
check("Synthetic Seed: +1 evasion, used up", row == [1, nil], row.inspect)

#-------------------------------------------------------------------------------
section("4. The shatter")
shell = god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1); shell.ability = :SHELLARMOR
rows, log = play("Mirror Arena: Earthquake, then Topsy-Turvy", :MIRROR_ARENA, [god(mk(:MEW, 100, [:EARTHQUAKE]))], [shell],
                 [:EARTHQUAKE, :GROWL, :TOPSYTURVY]) { |b| [FE.current(b), b.battlers[0].hp] }
check("a quake shatters every mirror -> Inverse, and the user loses 1/4 max HP to the glass (60,000 -> 45,000)",
      rows[0] == [:INVERSE, 45_000] && log.text.include?("Every mirror shattered at once!") && log.text.include?("Mew was cut by the falling glass!"), rows.inspect)
check("Shell Armor is behind cover", log.text.include?("The opposing Snorlax was behind cover when the glass came down!"), "")
check("Topsy-Turvy (on a foe with a stat to turn over) rights the world and the mirrors with it -> Mirror Arena", rows[2] && rows[2][0] == :MIRROR_ARENA, rows.inspect)
rows, log = play("Mirror Arena: the glass falls once", :MIRROR_ARENA, [god(mk(:MEW, 100, [:EARTHQUAKE]))],
                 [god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)], [:EARTHQUAKE, :EARTHQUAKE]) { |b| [FE.current(b), b.battlers[0].hp] }
check("a second quake on the Inverse field cuts nobody", rows[1] == [:INVERSE, 45_000] && log.text.scan("Mew was cut by the falling glass!").length == 1, rows.inspect)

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
  got = [742, 348, 346, 752, 355].map { |mid| $game_map = FakeMap.new(mid); [mid, FE.default_field_for_battle(FakeBattle.new(false))[0]] }.to_h
  check("the Mirror Mere, the Hall of Mirrors and the Speculum are the Mirror Arena; the Looking-Glass Wood and the Undercroft keep their own",
        got == { 742 => :MIRROR_ARENA, 348 => :MIRROR_ARENA, 346 => :MIRROR_ARENA, 752 => :MINDSCAPE, 355 => :INVERSE }, got.inspect)
ensure
  $game_map = keep_map
end

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Mirror Arena - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_mirror_arena.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
