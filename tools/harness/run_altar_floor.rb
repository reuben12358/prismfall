#===============================================================================
# The Altar Floor (Field Effects 150, Claude 2026-12-27), under the Eighteen.
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_altar_floor.rb
# Gemini's rules for it (REVIEW 71.5): Multitype is never retyped; the floor changes with each team; it gives the player something to
# use, and the boss nothing. Real battles through the engine, both sides scripted, every roll fixed.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
load File.expand_path("../../maps_out/Plugins/Prismfall Maps/006_MapStory.rb", __dir__) if !respond_to?(:pfm_set, true)      # pfm_get, pfm_set
$checks = 0
$fails = []
def check(name, ok, more = "")
  $checks += 1
  $fails << name if !ok
  puts "#{ok ? "PASS" : "FAIL"}  #{name}#{ok ? "" : "  -- #{more}"}"
end

AF = FieldEffects::AltarFloor
def mk(species, moves, item = nil, hp: 60_000, speed: 1, ability: nil)
  p = Pokemon.new(species, 100)
  GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
  p.forget_all_moves
  moves.each { |m| p.learn_move(m) }
  p.item = item if item
  p.nature = :HARDY
  p.ability = ability if ability
  p.calc_stats
  p.heal
  p.instance_variable_set(:@totalhp, [hp, 60_000].max)
  p.instance_variable_set(:@hp, hp)
  p.instance_variable_set(:@speed, speed)
  p
end
def arceus(plate, hp: 60_000)
  p = mk(:ARCEUS, [:SPLASH, :JUDGMENT], plate, :ability => :MULTITYPE)
  PrismfallHeldForms.settle(p)                               # as a trainer's are (Base Fixes 012)
  p.instance_variable_set(:@totalhp, 60_000)
  p.instance_variable_set(:@hp, hp)
  p.instance_variable_set(:@speed, 1)
  p
end

# mine and theirs are parties; one move a round each. Returns [one row a round (who's out, their types, and whatever the block adds), the log text]
def fight(stage, mine, theirs, my_moves, their_moves, field = :ALTAR_FLOOR, &each)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  $player.badges = Array.new(18, true)
  Prismfall.state.level_cap_override = 100
  Prismfall.set_difficulty(:STANDARD)
  pf_choose(:ch12_ruin_ponr, :ruin) if $ruin
  pf_choose(:ch2_moths, $who) if $who                       # :them, :proof or :tamsin: who you've been
  $player.party = mine
  rows = []
  plan = { 0 => my_moves.dup, 1 => their_moves.dup }
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| x / 2 }
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      mv = plan[idx & 1].shift
      if mv.nil?
        @battle.decision = 3
        next
      end
      b = @battle.battlers[idx]
      i = b.moves.index { |m| m.id == mv }
      if !i
        b.moves[0] = Battle::Move.from_pokemon_move(@battle, Pokemon::Move.new(mv))
        i = 0
      end
      @battle.pbRegisterMove(idx, i, false)
    end
    battle.define_singleton_method(:pbEndOfRoundPhase) do
      ret = super()
      rows << { :b => battlers.map { |b| b && b.pokemon }, :types => battlers.map { |b| b && b.pbTypes }, :battle => self }.merge(each ? each.call(self) : {})
      ret
    end
  end
  log = Harness.run_battle("altar floor", :seed => 7, :setup => setup) do
    setBattleRule("canLose"); setBattleRule("field", field); setBattleRule("fieldStage", stage)
    tr = NPCTrainer.new("Tester", :YOUNGSTER)
    tr.party = theirs
    tr.items = []
    TrainerBattle.start_core(tr)
  end
  log.errors.each { |e| check("no engine error", false, "#{e[:class]}: #{e[:message]} #{e[:backtrace].first(3).join(' ')}") }
  return rows, log.text.to_s
end
# the damage of the nth hit on a Pokemon of ours or theirs, read off the log: "HP Name (foe): 100 -> 60 / 100"
def drops(text, side); return text.scan(/HP [^(]+\(#{side}\): (\d+) -> (\d+)/).map { |a, b| a.to_i - b.to_i }.select { |n| n > 0 }; end

begin
  puts "== what it says"
  want = ["The floor runs cold and blue. The Tide holds the Plates of sea, storm and soil.", "The light drains out of the floor. The Eclipse holds the Plates of night and steel.",
          "The floor warms to gold. The Dawn holds the last Plates, and Arceus's own heart."]
  d = FieldEffects.get(:ALTAR_FLOOR)
  got = [d[:intro_message], d[:stages][2][:intro_message], d[:stages][3][:intro_message]]
  check("Gemini's three lines, one a team, all under 95", got == want && got.all? { |l| l.length <= 95 }, got.inspect)

  puts "== the fallen Plates"
  mine = lambda { mk(:BLASTOISE, [:SURF, :SPLASH], nil, :speed => 999, :ability => :DAMP) }
  hit = lambda do |field|
    _r, text = fight(1, [mine.call], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SURF SURF], %i[SPLASH SPLASH SPLASH], field)
    [drops(text, "foe"), text]
  end
  on, text = hit.call(:ALTAR_FLOOR)
  off, = hit.call(:NONE)
  check("when an Arceus falls its Plate lies on the floor", text.include?("The Splash Plate drops free of the ring and settles on the altar stone."), text[-600..])
  check("the first of yours to land that type takes it up: x1.5", text.include?("Blastoise claimed the fallen Splash Plate on the strike!") && off[1].to_i > 0 && (on[1].to_f / off[1] - 1.5).abs < 0.03, [on, off].inspect)
  check("once", text.scan("claimed the fallen").length == 1 && (on[2].to_f / off[2] - 1.0).abs < 0.03, [on, off].inspect)
  _r, text = fight(1, [mk(:MACHAMP, [:TACKLE], nil, :speed => 999)], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE TACKLE], %i[SPLASH SPLASH])
  check("a move of another type leaves it where it is", !text.include?("claimed the fallen"))
  _r, text = fight(3, [mk(:MACHAMP, [:TACKLE], nil, :speed => 999)], [arceus(:SILKSCARF, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE TACKLE], %i[SPLASH SPLASH])
  check("the one that needs no Plate leaves none", !text.include?("drops free of the ring") && !text.include?("claimed the fallen"))

  puts "== Arceus"
  rows, text = fight(1, [mk(:WAILORD, [:SPLASH], nil, :speed => 1)], [arceus(:SPLASHPLATE, :hp => 60_000)], %i[SPLASH SPLASH], %i[JUDGMENT JUDGMENT])
  _r, plain = fight(1, [mk(:WAILORD, [:SPLASH], nil, :speed => 1)], [arceus(:SPLASHPLATE, :hp => 60_000)], %i[SPLASH SPLASH], %i[JUDGMENT JUDGMENT], :NONE)
  check("hits as hard as it does with no field", drops(text, "player") == drops(plain, "player") && !drops(text, "player").empty?, [drops(text, "player"), drops(plain, "player")].inspect)
  rows, text = fight(1, [mk(:WAILORD, [:SURF], nil, :speed => 999)], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE), arceus(:FLAMEPLATE)], %i[TACKLE SPLASH SPLASH], %i[SPLASH JUDGMENT JUDGMENT])
  check("keeps its own type after a knockout", rows.last[:types][1] == [:ROCK], rows.last[:types].inspect)
  _r, text = fight(1, [mk(:WAILORD, [:SURF], nil, :speed => 999)], [arceus(:STONEPLATE, :hp => 1), arceus(:STONEPLATE)], %i[SURF SPLASH SPLASH], %i[SPLASH JUDGMENT JUDGMENT])
  check("and never takes a Plate up", !text.include?("Arceus claimed"))

  puts "== what the floor gives"
  hurt = lambda { p = mk(:BLASTOISE, [:SURF, :SPLASH], nil, :speed => 999, :ability => :DAMP); p.status = :POISON; p }
  low = nil
  rows, text = fight(1, [hurt.call], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SPLASH SURF], %i[SPLASH LEER SPLASH]) { |bt| low = bt.battlers[0].stages[:DEFENSE]; { :def => low, :ring => bt.battlers[0].effects[PBEffects::AquaRing] } }
  check("the Tide washes it clean, and the water goes on running", rows[1][:def] == -1 && rows[2][:def] == 0 && rows[2][:b][0].status == :NONE && text.include?("washing every scar and drop away") && rows[2][:ring], rows.map { |r| [r[:def], r[:b][0].status] }.inspect)
  shade = lambda do |stage|
    _r, tx = fight(stage, [mine.call], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SURF SPLASH SPLASH], %i[SPLASH SPLASH JUDGMENT JUDGMENT])
    [drops(tx, "player"), tx]
  end
  dark, text = shade.call(2)
  light, = shade.call(1)
  check("the Eclipse: the dark closes round it, and the next blow does half", text.include?("Eclipse shadow folds over Blastoise") && dark.length == 2 && (dark[0].to_f / light[0] - 0.5).abs < 0.03, [dark, light].inspect)
  check("  the next one, and no more", dark.length == 2 && (dark[1].to_f / light[1] - 1.0).abs < 0.03, [dark, light].inspect)
  weak = mine.call
  seen = nil
  rows, text = fight(3, [weak], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SPLASH SURF], %i[SPLASH SPLASH SPLASH]) do |bt|
    seen ||= (bt.battlers[0].pbReduceHP(bt.battlers[0].hp - 10, false); bt.battlers[0].totalhp)
    { :hp => bt.battlers[0].hp }
  end
  check("the Dawn gives a quarter of its HP back", rows[1][:hp] == 10 && rows[2][:hp] == 10 + (seen / 4.0).ceil && text.include?("mends Blastoise"), [rows.map { |r| r[:hp] }, seen].inspect)

  puts "== and the Dawn, for the other two (Gemini, PF-78 section 3.4)"
  $who = :tamsin
  _r, tx = fight(3, [mine.call], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SURF SPLASH], %i[SPLASH SPLASH SPLASH])
  check("kept it wild: the same as if you'd never been asked", !tx.include?("crosses the ring") && !tx.include?("Dawn steadies"))
  $who = :them
  bench = mine.call; bench.calc_stats; bench.hp = 20                                          # a real one: the party is worked out afresh when a fight starts
  hurt2 = mine.call; hurt2.calc_stats; hurt2.hp = 150
  _r, tx = fight(3, [hurt2, bench], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SPLASH SURF], %i[SPLASH SPLASH SPLASH])
  check("the nearest hand: a quarter to whoever is hurt worst, and that's the one on the bench", tx.include?("Dawn warmth crosses the ring to mend #{bench.name}!") && bench.hp == 20 + (bench.totalhp / 4.0).ceil && !tx.include?("HP Blastoise (player)"), [bench.hp, bench.totalhp].inspect)
  bench.hp = bench.totalhp
  _r, tx = fight(3, [mine.call, bench], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SPLASH SURF], %i[SPLASH SPLASH SPLASH])
  check("  nothing, if nobody has a scratch on them", tx.include?("claimed the fallen") && !tx.include?("crosses the ring"))
  $who = :proof
  read = lambda do
    _r, t = fight(3, [mine.call], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SURF SPLASH SPLASH SPLASH], %i[SPLASH SPLASH JUDGMENT JUDGMENT JUDGMENT])
    [drops(t, "player"), t]
  end
  seen_coming, tx = read.call
  $who = :tamsin
  plain, = read.call
  check("the count: the floor steadies your side, and doesn't say what the foe will use", tx.include?("Dawn steadies your side against the next two strikes!") && tx !~ /Dawn (reads|reveals)/, tx[-900..])
  check("the fight doesn't bring a picture of its own: that would hide the floor's (it did, until 2027-01-02)", !File.read(File.expand_path("../../plugins/Prismfall Bosses/122_Boss_ArceusEighteen.rb", __dir__)).include?("nextBattleBack"))
  stages = lambda { |f| [f[:backdrop]] + [2, 3].map { |n| f[:stages][n][:backdrop] } }
  reg = FieldEffects.instance_variable_get(:@registry)[:ALTAR_FLOOR]
  pics = ([stages.call(reg), stages.call(reg.merge(reg[:ruin]))] + reg[:by_belief].values.map { |v| stages.call(reg.merge(v)) })
  check("a picture of its own for each team, whoever you've been; and on Ruin the Dawn's floor keeps the cold one", pics[0] == %w[field_altar_floor field_altar_floor_2 field_altar_floor_3] && pics[2..].all? { |x| x == pics[0] } &&
        pics[1] == %w[field_altar_floor field_altar_floor_2 field_altar_floor] && pics.flatten.uniq.all? { |n| File.exist?(File.expand_path("../../graphics/EBDX/Battlebacks/battlebg/#{n}.png", __dir__)) }, pics.inspect)
  check("  and the next two blows do nearly a third less, those two and no more", seen_coming.length == 3 && seen_coming.zip(plain, [0.7, 0.7, 1.0]).all? { |a, b, k| (a.to_f / b - k).abs < 0.03 }, [seen_coming, plain].inspect)
  notes = %i[them proof tamsin].map { |w| $who = w; fight(3, [mine.call], [arceus(:STONEPLATE)], %i[SPLASH], %i[SPLASH]); FieldEffects::FieldNotes.effect_lines(:ALTAR_FLOOR).find { |l| l.include?("The Dawn") } }
  check("  and the Field Notes say what yours is", notes[0].include?("hurt worst") && notes[1].include?("a third less") && notes[2].include?("it gets a quarter") && notes.uniq.length == 3, notes.inspect)
  $who = nil

  puts "== on Ruin it's cold (Gemini, PF-77 section 7)"
  $ruin = true
  rows, text = fight(1, [mine.call], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SURF SURF], %i[SPLASH LEER SPLASH]) { |bt| { :def => bt.battlers[0].stages[:DEFENSE], :ring => bt.battlers[0].effects[PBEffects::AquaRing] } }
  check("a fallen Plate goes cold", text.include?("The fallen Splash Plate goes cold on the stone. The floor offers you nothing.") && !text.include?("settles on the altar stone"), text[-500..])
  check("  nobody takes it up, and nothing hits harder for it", !text.include?("claimed the fallen") && (drops(text, "foe")[1].to_f / off[1] - 1.0).abs < 0.03, [drops(text, "foe"), off].inspect)
  check("  and nothing is washed away", rows.last[:def] == -1 && !rows.last[:ring], rows.map { |r| [r[:def], r[:ring]] }.inspect)
  _r, tx = fight(2, [mine.call], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SURF SPLASH SPLASH], %i[SPLASH SPLASH JUDGMENT JUDGMENT])
  check("  no dark closes round anybody", (drops(tx, "player")[0].to_f / light[0] - 1.0).abs < 0.03 && !tx.include?("Eclipse shadow"), [drops(tx, "player"), light].inspect)
  _r, tx = fight(3, [mine.call], [arceus(:SPLASHPLATE, :hp => 1), arceus(:STONEPLATE)], %i[TACKLE SURF SPLASH], %i[SPLASH SPLASH SPLASH])
  check("  and the Dawn doesn't warm it", tx.include?("The floor stays cold.") && !tx.include?("warms to gold") && !tx.include?("mends"), tx[0, 400])
  told = [FieldEffects.get(:ALTAR_FLOOR)[:description], *FieldEffects::FieldNotes.effect_lines(:ALTAR_FLOOR)].join(" ")
  check("  and the Field Notes say so", told.include?("goes cold") && !told.include?("x1.5"), told)
  $ruin = false
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  check("  on every other road it's what it was", FieldEffects.get(:ALTAR_FLOOR)[:description].include?("x1.5") && FieldEffects.definition_for(:ALTAR_FLOOR, 3)[:intro_message].include?("warms to gold"))

  puts "== the last fight itself"
  # until 2026-12-27 all eighteen went into battle as Normal types (Base Fixes 012)
  types = Prismfall::Eighteen::TEAMS.map { |n| pbLoadTrainer(Prismfall::Eighteen::TRAINER, n, 0).party.map { |k| k.types[0] } }
  check("eighteen Arceus, eighteen types", types.flatten.sort == (GameData::Type.keys - [:QMARKS, :SHADOW, :STELLAR]).uniq.sort && types.flatten.length == 18, types.inspect)
  asked = []
  TrainerBattle.define_singleton_method(:start) { |*a| asked << [a, $game_temp.battle_rules["field"], $game_temp.battle_rules["fieldStage"]]; $game_temp.battle_rules.clear; true }
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  won = Prismfall::Eighteen.battle
  check("each team has the floor on its own stage", won && asked.map { |a, f, s| [a[1], f, s] } == [["the Tide", :ALTAR_FLOOR, 1], ["the Eclipse", :ALTAR_FLOOR, 2], ["the Dawn", :ALTAR_FLOOR, 3]], asked.inspect)
rescue => e
  check("the test ran to the end", false, "#{e.class}: #{e.message} #{e.backtrace.first(4).join(' | ')}")
end
puts "\n#{$fails.empty? ? "ALL PASSED (#{$checks} checks)" : "#{$fails.length} of #{$checks} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
