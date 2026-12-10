#===============================================================================
# Prismfall Field Effects - headless test of :PRISM_ARENA as reworked on 2026-12-09 ("the Plates answer the trainers")
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_prism_arena.rb
# Through the real Essentials v21.1 battle code, the player's moves scripted:
#   1. FLARE   the first damaging move of each type a side lands is x1.3 and lights that Plate; the second is not;
#              a Trainer's side has a ring, a wild Pokemon's side has none
#   2. ASCEND  a knockout makes the Plate of the blow ascend at the end of that round (the arena borrows that type's
#              gym field); each Plate ascends once; with no knockout nothing turns (there is no timer)
#   3. CHORD   six Plates lit by one side: its active Pokemon recover 1/4 HP and lose their lowered stats, once
#   4. the timed modes still work for whoever sets an order (Arceus's bars: tools/harness/run_finale_bosses.rb), the
#      old tour of all eighteen on request, and a boss forcing the Plates in the default mode
#   5. the [:prism] contract the bosses read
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

def prism(battle); FieldEffects.state(battle)[:prism]; end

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

#-------------------------------------------------------------------------------
section("1. Flare: each Plate answers each side once")
fresh
$player.party = [god(mk(:MEW, 100, [:FLAMETHROWER]))]
wall = god(mk(:SNORLAX, 5, [:SPLASH]), :speed => 1)      # Lv 5 behind 60,000 HP: hits in the thousands, so x1.3 shows cleanly
rows = []
log = run("Flare: Flamethrower twice, then Surf, into a Trainer's wall",
          staged(rows, queue(:FLAMETHROWER, :FLAMETHROWER, :SURF, :SURF)) { |b|
            pr = prism(b)
            [b.battlers[1].hp, pr[:lit][0].dup, pr[:lit][1].dup, pr[:mode], FE.borrowed_fields(b).dup]
          }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  TrainerBattle.start_core(foe_trainer([wall]))
end
dmg = rows.each_cons(2).map { |a, b| a[0] - b[0] }
first_fire = 60_000 - (rows[0] ? rows[0][0] : 60_000)
ratio = (dmg[0] && dmg[0] > 0) ? first_fire.to_f / dmg[0] : 0
check("the default mode is :answer, and the arena starts with no borrowed field", rows[0] && rows[0][3] == :answer && rows[0][4].empty?, rows[0].inspect)
check("the first Flamethrower is x1.3 of the second (#{first_fire} against #{dmg[0]})", (ratio - 1.3).abs < 0.01, ratio.round(3))
check("the Flame Plate is lit for the player's side after it, and only once announced",
      rows[0] && rows[0][1] == [:FIRE] && log.text.scan("The Flame Plate flared for your team!").length == 1, rows[0].inspect)
surf_ratio = (dmg[2] && dmg[2] > 0) ? dmg[1].to_f / dmg[2] : 0
check("Surf flares in its turn (x1.3 of the second Surf), lighting the Splash Plate", (surf_ratio - 1.3).abs < 0.01 && rows[2] && rows[2][1] == [:FIRE, :WATER],
      "#{surf_ratio.round(3)} #{rows[2].inspect}")
check("a foe that only splashes lights nothing", rows.all? { |r| r[2].empty? }, rows.map { |r| r[2] }.inspect)

fresh
$player.party = [god(mk(:MEW, 5, [:SPLASH]))]
rows = []
log = run("Flare: a Trainer's Pokemon hits the player",
          staged(rows, queue(:SPLASH, :SPLASH, :SPLASH)) { |b| [b.battlers[0].hp, prism(b)[:lit][1].dup] }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:BODYSLAM]), :speed => 1)]))
end
dmg = [60_000 - rows[0][0]] + rows.each_cons(2).map { |a, b| a[0] - b[0] }
check("a Trainer's side has a ring: its first Body Slam is x1.3 of its second and lights the Blank Plate",
      dmg[1] && dmg[1] > 0 && (dmg[0].to_f / dmg[1] - 1.3).abs < 0.01 && rows[0][1] == [:NORMAL] &&
      log.text.include?("The Blank Plate flared for the opposing team!"), "#{dmg.inspect} #{rows[0][1].inspect}")

fresh
$player.party = [god(mk(:MEW, 5, [:SPLASH]))]
rows = []
log = run("Flare: a wild Pokemon has no ring",
          staged(rows, queue(:SPLASH, :SPLASH, :EMBER)) { |b| [b.battlers[0].hp, prism(b)[:lit][1].dup, prism(b)[:lit][0].dup] }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  WildBattle.start_core(god(mk(:SNORLAX, 100, [:BODYSLAM]), :speed => 1))
end
dmg = [60_000 - rows[0][0]] + rows.each_cons(2).map { |a, b| a[0] - b[0] }
check("a wild Pokemon's side has none: both Body Slams do the same, nothing lit for it",
      dmg[0] > 0 && dmg[0] == dmg[1] && rows.all? { |r| r[1].empty? } && !log.text.include?("flared for the opposing team"), dmg.inspect)
check("the player still has theirs in a wild battle", rows.last && rows.last[2] == [:FIRE], rows.last.inspect)

#-------------------------------------------------------------------------------
section("2. Ascend: a knockout makes the Plate of the blow ascend")
fresh
$player.party = [god(mk(:MEW, 100, [:FLAMETHROWER]))]
fodder = Array.new(5) { mk(:RATTATA, 5, [:SPLASH]) }
rows = []
log = run("Ascend: knockouts with Fire, Water, Fire again, then a quiet round, then Grass",
          staged(rows, queue(:FLAMETHROWER, :SURF, :EMBER, :SPLASH, :ENERGYBALL)) { |b|
            pr = prism(b)
            [FE.borrowed_fields(b).first, pr[:field], pr[:type], pr[:spent].dup, pr[:pending], pr[:rotation]]
          }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  TrainerBattle.start_core(foe_trainer(fodder + [god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)]))
end
check("a Fire knockout: the Volcanic Field is borrowed at the end of that round, the Flame Plate ascendant",
      rows[0] && rows[0][0] == :VOLCANIC && rows[0][1] == :VOLCANIC && rows[0][2] == :FIRE && rows[0][3] == [:FIRE] && rows[0][4].nil?, rows[0].inspect)
check("it is announced at the knockout and again when it ascends",
      log.text.include?("The Flame Plate rises over the fallen! After this turn, the arena becomes the") &&
      log.text.include?("The Flame Plate ascends! The arena becomes the"), "")
check("a Water knockout: the arena moves on to the Water Surface", rows[1] && rows[1][0] == :WATER_SURFACE && rows[1][3] == [:FIRE, :WATER], rows[1].inspect)
check("a second Fire knockout changes nothing: each Plate ascends once", rows[2] && rows[2][0] == :WATER_SURFACE && rows[2][5] == 2, rows[2].inspect)
check("a round with no knockout changes nothing: there is no timer", rows[3] && rows[3][0] == :WATER_SURFACE && rows[3][5] == 2, rows[3].inspect)
check("a Grass knockout: the Flower Garden", rows[4] && rows[4][0] == :FLOWER_GARDEN && rows[4][3] == [:FIRE, :WATER, :GRASS], rows[4].inspect)

fresh
$player.party = [god(mk(:MEW, 100, [:SPLASH]))]
rows = []
log = run("No knockout: eight quiet rounds",
          staged(rows, queue(*([:SPLASH] * 8))) { |b| [FE.borrowed_fields(b).first, prism(b)[:rotation]] }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)]))
end
check("eight rounds without a knockout: the Plates never turn", rows.length == 8 && rows.all? { |r| r[0].nil? && r[1] == 0 } &&
      !log.text.include?("begins to glow"), rows.inspect)

#-------------------------------------------------------------------------------
section("3. Chord: six Plates lit by one side")
fresh
mew = god(mk(:MEW, 100, [:EMBER]))
mew.instance_variable_set(:@hp, 20_000)
$player.party = [mew]
rows = []
six = [:EMBER, :WATERGUN, :VINEWHIP, :THUNDERSHOCK, :POWDERSNOW, :CONFUSION, :ROCKTHROW, :EMBER]
log = run("Chord: six types in six rounds, the foe growling all the while",
          staged(rows, queue(*six)) { |b|
            pr = prism(b)
            [b.battlers[0].hp, b.battlers[0].stages[:ATTACK], pr[:lit][0].length, pr[:chord][0], pr[:chord][1], FieldEffects.prism_ring(b)]
          }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  TrainerBattle.start_core(foe_trainer([god(mk(:SNORLAX, 100, [:GROWL]), :speed => 1)]))
end
check("five Plates: no chord yet, Attack down five", rows[4] && rows[4][2] == 5 && !rows[4][3] && rows[4][1] == -5 && rows[4][0] == 20_000, rows[4].inspect)
check("the sixth Plate rings the chord: 1/4 HP back (20000 -> 35000)", rows[5] && rows[5][2] == 6 && rows[5][3] && rows[5][0] == 35_000, rows[5].inspect)
check("and the lowered Attack is cleared (the Growl after it leaves -1, not -6)", rows[5] && rows[5][1] == -1, rows[5].inspect)
check("it rings once: a seventh Plate does not heal again", rows[6] && rows[6][2] == 7 && rows[6][0] == 35_000 &&
      log.text.scan("Six Plates ring together! A chord sounds for your team!").length == 1, rows[6].inspect)
check("the other side has not rung", rows.all? { |r| !r[4] }, "")
check("the fifth Plate says one more rings the chord, once",
      log.text.scan("Five Plates burn for your team. One more rings the chord!").length == 1, "")
ring = rows[5] && rows[5][5]
check("FieldEffects.prism_ring gives a HUD the ring: six lit for the player, chord rung, nothing ascendant, a copy",
      ring && ring[:mode] == :answer && ring[:lit][0].length == 6 && ring[:lit][1] == [] && ring[:chord][0] == true && ring[:chord_at] == 6 &&
      ring[:ascendant].nil? && ring[:spent] == [] && !ring[:lit][0].equal?(rows[5][5][:lit][1]), ring.inspect)

#-------------------------------------------------------------------------------
section("4. The timed modes, and a boss forcing the Plates")
fresh
$player.party = [god(mk(:MEW, 100, [:SPLASH]))]
rows = []
log = run("The old tour on request: set_order(nil, :curated)",
          staged(rows, queue(*([:SPLASH] * 8)), :first => proc { |b| prism(b)[:set_order].call(b, nil, :curated) }) { |b|
            [FE.borrowed_fields(b).first, prism(b)[:mode], prism(b)[:rounds_left]]
          }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  WildBattle.start_core(god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1))
end
check(":curated runs on the timer as before: three quiet rounds, then the Volcanic Field, then the Water Surface three rounds on",
      rows.length == 8 && rows[0][1] == :curated && rows[1][0].nil? && rows[2][0] == :VOLCANIC && rows[4][0] == :VOLCANIC && rows[5][0] == :WATER_SURFACE,
      rows.map { |r| r[0] }.inspect)
check("and announces each turn a round ahead", log.text.include?("begins to glow... After the next turn, the arena becomes the"), "")

fresh
$player.party = [god(mk(:MEW, 100, [:SPLASH]))]
rows = []
log = run("A custom order (a boss's bar): two fields, timed",
          staged(rows, queue(*([:SPLASH] * 9)), :first => proc { |b| prism(b)[:set_order].call(b, [:NEW_MOON, :FACTORY], :custom) }) { |b|
            [FE.borrowed_fields(b).first, prism(b)[:mode]]
          }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  WildBattle.start_core(god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1))
end
seen = rows.map { |r| r[0] }.compact.chunk_while { |a, b| a == b }.map(&:first)
check(":custom cycles its own list on the timer (New Moon, Factory, New Moon)", rows[0][1] == :custom && seen.first(3) == [:NEW_MOON, :FACTORY, :NEW_MOON], seen.inspect)

fresh
$player.party = [god(mk(:MEW, 100, [:SPLASH]))]
rows = []
# (not named `forced`, `rows`' neighbours matter: the plugins are evaluated in this script's top-level scope, so a
# lambda-local of the same name in a plugin IS this variable)
turned_by_boss = []
chooser = proc do |battle, _b|
  turned_by_boss << prism(battle)[:turn].call(battle) if battle.turnCount == 1 || battle.turnCount == 2
  (rows.length < 4) ? :SPLASH : nil
end
log = run("A boss forces the Plates in the default mode ([:turn] at a bar break)",
          staged(rows, chooser) { |b| [FE.borrowed_fields(b).first, prism(b)[:spent].dup] }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  WildBattle.start_core(god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1))
end
check("[:turn] in :answer mode ascends the next Plate of the tour that has not ascended (Volcanic, then Water Surface)",
      turned_by_boss == [true, true] && rows[1] && rows[1][0] == :VOLCANIC && rows[2] && rows[2][0] == :WATER_SURFACE && rows[2][1] == [:FIRE, :WATER],
      "#{turned_by_boss.inspect} #{rows.inspect}")

#-------------------------------------------------------------------------------
section("5. The [:prism] contract")
fresh
$player.party = [god(mk(:ARCEUS, 100, [:JUDGMENT]))]
rows = []
keys = nil
log = run("Contract: keys, Multitype and Judgment follow the ascendant Plate",
          staged(rows, queue(:FLAMETHROWER, :JUDGMENT, :SPLASH), :first => proc { |b| keys = prism(b).keys }) { |b|
            [b.battlers[0].pbTypes(true), prism(b)[:type], prism(b)[:plate], FE.prism_state(b), prism(b)[:lit][0].dup]
          }) do
  setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
  TrainerBattle.start_core(foe_trainer([mk(:RATTATA, 5, [:SPLASH]), god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1)]))
end
want = [:field, :type, :plate, :next_field, :next_type, :next_plate, :rounds_left, :rotation, :interval, :telegraph, :type_map,
        :plate_map, :turn, :order, :mode, :gym_order, :set_order, :lit, :spent, :chord, :pending]
check("every key the bosses read is still there, with the four new ones", keys && (want - keys).empty?, (want - (keys || [])).inspect)
check("after a Fire knockout Arceus (Multitype) is Fire and the summary says so",
      rows[0] && rows[0][0] == [:FIRE] && rows[0][1] == :FIRE && rows[0][2] == :FLAMEPLATE && rows[0][3][:field] == :VOLCANIC && rows[0][3].frozen?, rows[0].inspect)
check("Judgment took the ascendant Plate's type: after it only the Flame Plate is lit for the player, not the Blank one",
      rows[1] && rows[1][4] == [:FIRE], rows[1] && rows[1][4].inspect)

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Prism Arena - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_prism_arena.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
