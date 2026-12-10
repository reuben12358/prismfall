#===============================================================================
# Prismfall Field Effects - headless test of :STARLIGHT, the Starlight Arena (after Reborn's, with Rejuvenation's
# later moves): the summits on a clear night.
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_starlight.rb
# Through the real Essentials v21.1 battle code, the player's moves scripted and the damage rolls fixed:
#   1. the damage boosts, each against the same hit with no field: Psychic and Dark x1.5, Fairy x1.3, stars x2,
#      light and moonlight x1.5; a named move takes its own boost only; a move the field does not name is untouched
#   2. a clear sky: under rain none of them apply, and the field says so once
#   3. wishes and the rest: Wish and Moonlight 3/4 HP, Lunar Blessing 1/2, Cosmic Power +2/+2, Geomancy in one turn,
#      Trick Room 8 turns, Aurora Veil with no hail
#   4. Healing Wish: the Pokemon that comes in gets +1 Attack and +1 Sp. Atk
#   5. abilities, the seed, Solar Beam's added Fairy type, Dark Void -> New Moon
#   6. the summits take the field at night only (FieldEffects::MAP_NIGHT_FIELDS)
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

# One battle of the player's Mew against a wall, on `field` (:NONE = no field), with `moves` in order.
# Returns [damage dealt in each round, log].
def hits(title, field, moves, wall: :SNORLAX, weather: nil, ability: nil)
  fresh
  mew = god(mk(:MEW, 100, [moves.first]))
  mew.ability = ability if ability
  $player.party = [mew]
  rows = []
  log = run(title, staged(rows, queue(*moves)) { |b| [b.battlers[1].hp] }) do
    setBattleRule("canLose"); setBattleRule("field", field)
    setBattleRule("weather", weather) if weather
    TrainerBattle.start_core(foe_trainer([god(mk(wall, 5, [:SPLASH]), :speed => 1)]))
  end
  hp = [60_000] + rows.map { |r| r[0] }
  [hp.each_cons(2).map { |a, b| a - b }, log]
end

def ratio(a, b); (b && b > 0 && a) ? (a.to_f / b) : 0; end
def near(x, want); (x - want).abs < 0.02; end

#-------------------------------------------------------------------------------
section("1. The damage boosts, against the same hits with no field")
list = [:PSYSHOCK, :CRUNCH, :PLAYROUGH, :SWIFT, :METEORMASH, :NIGHTSLASH, :DAZZLINGGLEAM, :MOONBLAST, :FLASHCANNON, :TACKLE]
lit, log_lit = hits("Starlight: ten moves into a wall", :STARLIGHT, list)
dry, _       = hits("No field: the same ten moves", :NONE, list)
r = list.each_with_index.map { |m, i| [m, ratio(lit[i], dry[i]).round(3)] }.to_h
check("Psychic x1.5 (Psyshock)", near(r[:PSYSHOCK], 1.5), r[:PSYSHOCK])
check("Dark x1.5 (Crunch)", near(r[:CRUNCH], 1.5), r[:CRUNCH])
check("Fairy x1.3 (Play Rough)", near(r[:PLAYROUGH], 1.3), r[:PLAYROUGH])
check("stars x2 (Swift, Meteor Mash)", near(r[:SWIFT], 2.0) && near(r[:METEORMASH], 2.0), [r[:SWIFT], r[:METEORMASH]].inspect)
check("a named move takes its own boost, not its type's as well: Night Slash x1.5 (not 2.25), Dazzling Gleam x1.5 (not 1.95), Moonblast x1.5",
      near(r[:NIGHTSLASH], 1.5) && near(r[:DAZZLINGGLEAM], 1.5) && near(r[:MOONBLAST], 1.5), [r[:NIGHTSLASH], r[:DAZZLINGGLEAM], r[:MOONBLAST]].inspect)
check("light x1.5 (Flash Cannon), and Tackle is untouched", near(r[:FLASHCANNON], 1.5) && near(r[:TACKLE], 1.0), [r[:FLASHCANNON], r[:TACKLE]].inspect)
check("the field speaks for the Pokemon (a star move, a Psychic move)",
      log_lit.text.include?("pulled its Swift down out of the stars!") && log_lit.text.include?("read its strike in the stars!"), "")
vic, _  = hits("Starlight: Victory Star's Tackle", :STARLIGHT, [:TACKLE], :ability => :VICTORYSTAR)
vic0, _ = hits("No field: Victory Star's Tackle", :NONE, [:TACKLE], :ability => :VICTORYSTAR)
check("Victory Star: all its attacks x1.5 under the stars", near(ratio(vic[0], vic0[0]), 1.5), ratio(vic[0], vic0[0]).round(3))
ms, _  = hits("Starlight: Tackle into Marvel Scale", :STARLIGHT, [:TACKLE], :wall => :MILOTIC)
ms0, _ = hits("No field: Tackle into Marvel Scale", :NONE, [:TACKLE], :wall => :MILOTIC)
check("Marvel Scale is always active (a physical hit does 2/3)", (ratio(ms[0], ms0[0]) - 2 / 3.0).abs < 0.03, ratio(ms[0], ms0[0]).round(3))
ss, _  = hits("Starlight: Crunch into Shadow Shield", :STARLIGHT, [:CRUNCH], :wall => :LUNALA)
ss0, _ = hits("No field: Crunch into Shadow Shield", :NONE, [:CRUNCH], :wall => :LUNALA)
check("Shadow Shield takes 25% less from a super-effective hit (Dark x1.5 x 0.75 = x1.125)", near(ratio(ss[0], ss0[0]), 1.125), ratio(ss[0], ss0[0]).round(3))
dd, _  = hits("Starlight: Doom Desire", :STARLIGHT, [:DOOMDESIRE, :SPLASH, :SPLASH, :SPLASH])
dd0, _ = hits("No field: Doom Desire", :NONE, [:DOOMDESIRE, :SPLASH, :SPLASH, :SPLASH])
check("Doom Desire x2 when its star lands", dd0.sum > 0 && near(ratio(dd.sum, dd0.sum), 2.0), [dd, dd0].inspect)
sb, _  = hits("Starlight: Solar Beam into a Dragon", :STARLIGHT, [:SOLARBEAM, :SOLARBEAM], :wall => :DRATINI)
sb0, _ = hits("No field: Solar Beam into a Dragon", :NONE, [:SOLARBEAM, :SOLARBEAM], :wall => :DRATINI)
check("Solar Beam is also Fairy: x2 into a Dragon on top of its light x1.5 (x3 in all)", near(ratio(sb.sum, sb0.sum), 3.0), ratio(sb.sum, sb0.sum).round(3))

#-------------------------------------------------------------------------------
section("2. It needs a clear sky")
wet, log_wet = hits("Starlight in the rain", :STARLIGHT, [:PSYSHOCK, :SWIFT, :CRUNCH], :weather => :Rain)
wet0, _      = hits("No field in the rain", :NONE, [:PSYSHOCK, :SWIFT, :CRUNCH], :weather => :Rain)
check("under rain no starlight boost applies (Psyshock, Swift, Crunch all x1)",
      (0..2).all? { |i| near(ratio(wet[i], wet0[i]), 1.0) }, (0..2).map { |i| ratio(wet[i], wet0[i]).round(3) }.inspect)
check("and the field says so, once", log_wet.text.scan("The weather has hidden the stars!").length == 1, "")

#-------------------------------------------------------------------------------
section("3. Wishes, moonlight and the rest")
fresh
mew = god(mk(:MEW, 100, [:WISH]))
mew.instance_variable_set(:@hp, 1_000)
$player.party = [mew]
rows = []
order = [:WISH, :SPLASH, :MOONLIGHT, :COSMICPOWER, :GEOMANCY, :TRICKROOM, :AURORAVEIL, :LUNARBLESSING]
log = run("Starlight: Wish, Moonlight, Cosmic Power, Geomancy, Trick Room, Aurora Veil, Lunar Blessing",
          staged(rows, queue(*order)) { |b|
            me = b.battlers[0]
            row = [me.hp, me.stages[:DEFENSE], me.stages[:SPECIAL_DEFENSE], me.stages[:SPECIAL_ATTACK], me.stages[:SPEED],
                   me.effects[PBEffects::TwoTurnAttack], b.field.effects[PBEffects::TrickRoom],
                   b.sides[0].effects[PBEffects::AuroraVeil], b.pbWeather]
            me.hp = 1_000 if [2, 7].include?(rows.length + 1)      # back to 1,000 before Moonlight and before Lunar Blessing
            row
          }) do
  setBattleRule("canLose"); setBattleRule("field", :STARLIGHT)
  TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)]))
end
check("Wish heals 3/4 (1,000 -> 46,000 at the end of the next round)", rows[1] && rows[0][0] == 1_000 && rows[1][0] == 46_000, rows.first(2).map { |x| x[0] }.inspect)
check("Moonlight heals 3/4 under a clear sky (1,000 -> 46,000)", rows[2] && rows[2][0] == 46_000, rows[2] && rows[2][0])
check("Cosmic Power raises both defenses two stages", rows[3] && rows[3][1] == 2 && rows[3][2] == 2, rows[3].inspect)
check("Geomancy needs no charge turn: Sp. Atk and Speed +2 the turn it is used, and nothing is left charging",
      rows[4] && rows[4][3] == 2 && rows[4][4] == 2 && rows[4][2] == 4 && rows[4][5].nil? &&
      log.text.include?("The stars poured their power straight into"), rows[4].inspect)
check("Trick Room lasts 3 turns longer (7 left after its own round, not 4)", rows[5] && rows[5][6] == 7, rows[5] && rows[5][6])
check("Aurora Veil works with no hail in the sky", rows[6] && rows[6][7] > 0 && rows[6][8] == :None, rows[6].inspect)
check("Lunar Blessing heals 1/2 (1,000 -> 31,000)", rows[7] && rows[7][0] == 31_000, rows[7] && rows[7][0])

#-------------------------------------------------------------------------------
section("4. Healing Wish: the one who comes in")
fresh
$player.party = [god(mk(:MEW, 100, [:HEALINGWISH])), god(mk(:GARDEVOIR, 100, [:SPLASH]))]
rows = []
log = run("Starlight: Healing Wish, and Gardevoir comes in",
          staged(rows, queue(:HEALINGWISH, :SPLASH)) { |b| me = b.battlers[0]; [me.species, me.stages[:ATTACK], me.stages[:SPECIAL_ATTACK]] }) do
  setBattleRule("canLose"); setBattleRule("field", :STARLIGHT)
  TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)]))
end
last = rows.last
check("the Pokemon that comes in on a Healing Wish gets +1 Attack and +1 Sp. Atk",
      last && last[0] == :GARDEVOIR && last[1] == 1 && last[2] == 1 && log.text.include?("arrived on the wish of a falling star!"), rows.inspect)

#-------------------------------------------------------------------------------
section("5. Abilities, the seed, the way out")
fresh
$player.party = [god(mk(:STARYU, 100, [:SPLASH]))]            # ability 0: Illuminate
rows = []
run("Starlight: Illuminate comes in", staged(rows, queue(:SPLASH)) { |b| [b.battlers[0].ability_id, b.battlers[0].stages[:SPECIAL_ATTACK]] }) do
  setBattleRule("canLose"); setBattleRule("field", :STARLIGHT)
  TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)]))
end
check("Illuminate +1 Sp. Atk on entry", rows[0] == [:ILLUMINATE, 1], rows[0].inspect)

fresh
mew = god(mk(:MEW, 100, [:SPLASH], :MAGICALSEED))
mew.instance_variable_set(:@hp, 1_000)
$player.party = [mew]
rows = []
run("Starlight: the Magical Seed", staged(rows, queue(:SPLASH, :SPLASH)) { |b| me = b.battlers[0]; [me.stages[:SPECIAL_ATTACK], me.item_id, me.hp] }) do
  setBattleRule("canLose"); setBattleRule("field", :STARLIGHT)
  TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)]))
end
check("Magical Seed: +1 Sp. Atk, the seed is used up, and its Wish comes true by the second round",
      rows[1] && rows[0][0] == 1 && rows[0][1].nil? && rows[1][2] > 1_000, rows.inspect)

fresh
$player.party = [god(mk(:MEW, 100, [:DARKVOID]))]
rows = []
log = run("Starlight: Dark Void", staged(rows, queue(:DARKVOID, :SPLASH)) { |b| [FE.current(b)] }) do
  setBattleRule("canLose"); setBattleRule("field", :STARLIGHT)
  TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)]))
end
check("Dark Void swallows the light -> New Moon", rows[0] == [:NEW_MOON] && log.text.include?("Only a new moon is left."), rows.inspect)
defn = FE.definition_for(:STARLIGHT, 1)
check("Black Hole Eclipse is listed as the other way out, also to New Moon",
      defn && defn[:transitions].any? { |t| Array(t[:moves]).include?(:BLACKHOLEECLIPSE) && t[:to] == :NEW_MOON }, "")

#-------------------------------------------------------------------------------
section("6. The summits take the field at night")
FakeBattle = Struct.new(:wild) do
  def wildBattle?; wild; end
  def opponent; nil; end
  def environment; :None; end
end
FakeMap = Struct.new(:map_id)
keep_map = $game_map
was_night = FE.method(:night?)
begin
  got = {}
  [[726, true], [886, true], [746, true], [929, false]].each do |mid, wild|
    $game_map = FakeMap.new(mid)
    FE.define_singleton_method(:night?) { true }
    night = FE.default_field_for_battle(FakeBattle.new(wild))
    FE.define_singleton_method(:night?) { false }
    day = FE.default_field_for_battle(FakeBattle.new(wild))
    got[mid] = [night, day]
  end
  check("Cloudstair Summit: Starlight at night, Mountain by day", got[726] == [[:STARLIGHT, 1], [:MOUNTAIN, 1]], got[726].inspect)
  check("Sovereign's Ascent Summit: Starlight at night, Mountain by day", got[886] == [[:STARLIGHT, 1], [:MOUNTAIN, 1]], got[886].inspect)
  check("Stormwatch Spire Roof: Starlight at night, Stormfront by day", got[746] == [[:STARLIGHT, 1], [:STORMFRONT, 1]], got[746].inspect)
  check("The Observers' Mesa (a trainer battle): Starlight at night, Desert by day", got[929] == [[:STARLIGHT, 1], [:DESERT, 1]], got[929].inspect)
  $game_map = FakeMap.new(724)
  FE.define_singleton_method(:night?) { true }
  check("a map with no night field keeps its own at night (Cloudstair - Lower: Mountain)",
        FE.default_field_for_battle(FakeBattle.new(true)) == [:MOUNTAIN, 1], FE.default_field_for_battle(FakeBattle.new(true)).inspect)
ensure
  $game_map = keep_map
  FE.define_singleton_method(:night?, was_night)
end

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Starlight Arena - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_starlight.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
