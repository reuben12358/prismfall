#===============================================================================
# Prismfall Field Effects - headless test of :SWAMP (149_Field_Swamp.rb), the plain marsh (2026-12-11).
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_swamp.rb
# Through the real Essentials v21.1 battle engine, both sides scripted move by move:
#   1. The mud: every grounded Pokemon loses a stage of Speed at the end of every turn (nothing on entry); airborne,
#      Swift Swim, Quick Feet, Heavy-Duty Boots and rooted Pokemon are spared; Clear Body stops it, Contrary turns it,
#      Defiant stays quiet; the Telluric Seed roots its holder.
#   2. The murk: mud and murk moves x1.5, Smack Down hits as Water too, Poison x1.5 into a grounded target only,
#      quakes x0.25, explosions fail.
#   3. Sleep: Sleep Powder never misses; the swamp saps a sleeper 1/16 a turn.
#   4. Water: Aqua Ring twice, Dry Skin, Water Compaction +2 a turn, Gooey two stages, Strength Sap 30% more.
#   5. In and out: Water + Grass Pledge flood a Meadow into a Swamp (not a gym's field); two Sludge Waves turn it
#      into the Corrosive Mire; the maps, the puddle environment, the Weeping Fen's borrow pool; Roar.
#   6. The AI is told what the field does; AI-vs-AI battles on the field finish cleanly.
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
def duel(title, mine, theirs, my_moves, their_moves, field: :SWAMP, at_start: nil, zmove: nil, &snap)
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

# Both test Pokemon have Clear Body unless a check names another ability: the mud (section 1) lowers the Speed of
# every grounded Pokemon every turn, and the other sections measure one rule at a time.
def wall(species = :WAILORD, moves = [:SPLASH], item = nil, ability: :CLEARBODY)
  god(mk(species, 50, moves, item, ability: ability), :speed => 1)
end

def striker(species, moves, item = nil, ability: :CLEARBODY)
  god(mk(species, 100, moves, item, ability: ability))
end

# One round of a double battle: `at_start` runs before the first move, battler 0 uses `move`, everything else
# Splashes, `after` runs at the end of the round. Returns the log.
def double_round(title, mine, theirs, move, at_start, dfield = :SWAMP, moves2 = nil, &after)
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
  on,  log = duel("Swamp: #{attacker} #{move} into #{target}", striker(attacker, [move], item, ability: ability), wall(target), [move], [:SPLASH])
  off, _   = duel("No field: #{attacker} #{move} into #{target}", striker(attacker, [move], item, ability: ability), wall(target), [move], [:SPLASH], field: :NONE)
  [ratio(on[0][1], off[0][1]).round(3), log]
end

STG4 = [:ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPECIAL_DEFENSE]
def stages(b, list = STG4 + [:SPEED, :ACCURACY]); list.map { |st| b.stages[st] }; end

#-------------------------------------------------------------------------------
section("1. The mud")
THREE = [:SPLASH, :SPLASH, :SPLASH].freeze
def speed_rows(title, foe, my_moves = THREE, their_moves = THREE, **kw)
  rows, log = duel(title, striker(:MEW, [:SPLASH]), foe, my_moves, their_moves, **kw) { |b| [b.battlers[1].stages[:SPEED]] }
  [rows.map { |r| r[2] }, log]
end
entry = nil
sp, sp_log = speed_rows("Swamp: a walker", wall(:MACHAMP, [:SPLASH], nil, ability: :NOGUARD),
                             at_start: proc { |b| entry = b.battlers[1].stages[:SPEED] })
check("A grounded Pokemon pays nothing on entry, then a stage of Speed at the end of every turn (0 -> -1, -2, -3)",
      entry == 0 && sp == [-1, -2, -3], [entry, sp].inspect)
check("Said in the engine's words every turn, with the field's line only the first two times",
      sp_log.text.scan("The swamp is sucking").size == 2 && sp_log.text.scan(/Machamp's Speed fell!/).size == 3, "")
spared = {}
[["a Flying type (Pidgeot)", wall(:PIDGEOT, [:SPLASH], nil, ability: :KEENEYE)],
 ["Levitate", wall(:BRONZONG, [:SPLASH], nil, ability: :LEVITATE)],
 ["an Air Balloon", wall(:MACHAMP, [:SPLASH], :AIRBALLOON, ability: :NOGUARD)],
 ["Swift Swim", wall(:MACHAMP, [:SPLASH], nil, ability: :SWIFTSWIM)],
 ["Quick Feet", wall(:MACHAMP, [:SPLASH], nil, ability: :QUICKFEET)],
 ["Heavy-Duty Boots", wall(:MACHAMP, [:SPLASH], :HEAVYDUTYBOOTS, ability: :NOGUARD)],
 ["Clear Body", wall(:MACHAMP, [:SPLASH], nil, ability: :CLEARBODY)]].each do |what, foe|
  rows, = speed_rows("Swamp: spared by #{what}", foe)
  spared[what] = rows
end
check("Spared: #{spared.keys.join(', ')}", spared.values.all? { |r| r == [0, 0, 0] }, spared.inspect)
rooted, = speed_rows("Swamp: Ingrain", wall(:MACHAMP, [:INGRAIN], nil, ability: :NOGUARD), [:SPLASH] * 3, [:INGRAIN, :SPLASH, :SPLASH])
check("Rooted (Ingrain on turn 1): the roots hold it up, no stage is lost", rooted == [0, 0, 0], rooted.inspect)
contrary, = speed_rows("Swamp: Contrary", wall(:MACHAMP, [:SPLASH], nil, ability: :CONTRARY))
check("Contrary turns it into a raise (+1, +2, +3)", contrary == [1, 2, 3], contrary.inspect)
dfi = nil
rows, = duel("Swamp: Defiant", striker(:MEW, [:SPLASH]), wall(:BISHARP, [:SPLASH], nil, ability: :DEFIANT), [:SPLASH] * 2, [:SPLASH] * 2) { |b|
  [[b.battlers[1].stages[:SPEED], b.battlers[1].stages[:ATTACK]]]
}
dfi = rows.map { |r| r[2] }
check("Defiant stays quiet: nobody lowered it (Speed -1, -2; Attack 0)", dfi == [[-1, 0], [-2, 0]], dfi.inspect)
seed = nil
srows, = duel("Swamp: Telluric Seed", striker(:MEW, [:SPLASH]), wall(:MACHAMP, [:SPLASH], :TELLURICSEED, ability: :NOGUARD),
              [:SPLASH] * 2, [:SPLASH] * 2, at_start: proc { |b| seed = [stages(b.battlers[1], [:DEFENSE, :SPECIAL_DEFENSE]), b.battlers[1].effects[PBEffects::Ingrain]] }) { |b|
  [b.battlers[1].stages[:SPEED]]
}
check("Telluric Seed: +1 Def, +1 Sp. Def and Ingrain on entry; rooted, it never sinks",
      seed && seed[0] == [1, 1] && seed[1] && srows.map { |r| r[2] } == [0, 0], [seed, srows.map { |r| r[2] }].inspect)

#-------------------------------------------------------------------------------
section("2. The murk")
murk = {}
[[:MEW, :MUDSHOT, :WAILORD], [:MEW, :SURF, :WAILORD], [:MEW, :BRINE, :WAILORD], [:MEW, :GUNKSHOT, :WAILORD],
 [:MEW, :EARTHQUAKE, :WAILORD], [:MEW, :SLUDGEBOMB, :WAILORD], [:MEW, :SLUDGEBOMB, :PIDGEOT], [:MEW, :SMACKDOWN, :ARCANINE],
 [:MEW, :TACKLE, :WAILORD]].each do |att, mv, tgt|
  murk["#{mv}>#{tgt}"], = field_ratio(att, mv, tgt)
end
check("Mud Shot, Surf, Brine x1.5 (#{murk['MUDSHOT>WAILORD']}, #{murk['SURF>WAILORD']}, #{murk['BRINE>WAILORD']})",
      near(murk["MUDSHOT>WAILORD"], 1.5) && near(murk["SURF>WAILORD"], 1.5) && near(murk["BRINE>WAILORD"], 1.5), murk.inspect)
check("Gunk Shot x1.5 as murk and x1.5 as Poison into a grounded target: x2.25 (#{murk['GUNKSHOT>WAILORD']})", near(murk["GUNKSHOT>WAILORD"], 2.25), murk.inspect)
check("Sludge Bomb x1.5 into a grounded target, x1 into a flier (#{murk['SLUDGEBOMB>WAILORD']}, #{murk['SLUDGEBOMB>PIDGEOT']})",
      near(murk["SLUDGEBOMB>WAILORD"], 1.5) && near(murk["SLUDGEBOMB>PIDGEOT"], 1.0), murk.inspect)
check("Smack Down hits as Water too, and x1.5: into Arcanine x2 more (Rock and Water both super effective) x1.5 = x3 (#{murk['SMACKDOWN>ARCANINE']})",
      near(murk["SMACKDOWN>ARCANINE"], 3.0), murk.inspect)
check("Earthquake x0.25 in the soup (#{murk['EARTHQUAKE>WAILORD']}); Tackle untouched (#{murk['TACKLE>WAILORD']})",
      near(murk["EARTHQUAKE>WAILORD"], 0.25) && near(murk["TACKLE>WAILORD"], 1.0), murk.inspect)
boom = nil
_, boom_log = duel("Swamp: Explosion", striker(:MEW, [:EXPLOSION]), wall, [:EXPLOSION], [:SPLASH]) { |b| boom = b.battlers[0].fainted?; nil }
check("Explosion fails in the damp, and its user stays standing", boom == false && boom_log.text.include?("The dampness prevents the explosion!"), boom.inspect)

#-------------------------------------------------------------------------------
section("3. Sleep")
sp_hit = {}
[[:on, :SWAMP], [:off, :NONE]].each do |k, f|
  duel("Sleep Powder into +6 evasion (#{k})", striker(:MEW, [:SLEEPPOWDER]), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS),
       [:SLEEPPOWDER], [:SPLASH], field: f, at_start: proc { |b| b.battlers[1].stages[:EVASION] = 6 }) { |b| sp_hit[k] = b.battlers[1].status; nil }
end
check("Sleep Powder never misses here (asleep through +6 evasion; it misses on no field)", sp_hit[:on] == :SLEEP && sp_hit[:off] == :NONE, sp_hit.inspect)
sap = {}
[[:on, :SWAMP], [:off, :NONE]].each do |k, f|
  rows, lg = duel("A sleeper (#{k})", striker(:MEW, [:SPLASH]), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS), [:SPLASH] * 2, [:SPLASH] * 2,
                  field: f, at_start: proc { |b| b.battlers[1].status = :SLEEP; b.battlers[1].statusCount = 9 })
  sap[k] = [rows.map { |r| r[1] }, lg.text.include?("strength is sapped by the swamp")]
end
check("The swamp saps a sleeper 1/16 a turn (3750 of 60000 each turn; nothing on no field)",
      sap[:on] == [[3750, 3750], true] && sap[:off] == [[0, 0], false], sap.inspect)

#-------------------------------------------------------------------------------
section("4. Water")
heal = lambda do |title, mon, move, field, hp|
  got = nil
  duel(title, mon, wall, [move], [:SPLASH], field: field, at_start: proc { |b| b.battlers[0].hp = hp }) { |b| got = b.battlers[0].hp - hp; nil }
  got
end
ar_on  = heal.call("Aqua Ring (on)", striker(:MEW, [:AQUARING]), :AQUARING, :SWAMP, 1000)
ar_off = heal.call("Aqua Ring (off)", striker(:MEW, [:AQUARING]), :AQUARING, :NONE, 1000)
check("Aqua Ring heals twice as much (#{ar_on} against #{ar_off} on no field)", ar_off == 3750 && ar_on == 7500, [ar_on, ar_off].inspect)
ds = heal.call("Dry Skin", striker(:MEW, [:SPLASH], nil, ability: :DRYSKIN), :SPLASH, :SWAMP, 1000)
check("Dry Skin drinks the murk (1/16: #{ds})", ds == 3750, ds.inspect)
wc, = duel("Swamp: Water Compaction", striker(:MEW, [:SPLASH]), wall(:SANDYGAST, [:SPLASH], nil, ability: :WATERCOMPACTION),
           [:SPLASH] * 2, [:SPLASH] * 2) { |b| [b.battlers[1].stages[:DEFENSE]] }
check("Water Compaction +2 Defense every turn on the ground (#{wc.map { |r| r[2] }.inspect})", wc.map { |r| r[2] } == [2, 4], wc.inspect)
goo = {}
[[:on, :SWAMP], [:off, :NONE]].each do |k, f|
  duel("Gooey (#{k})", striker(:PIDGEOT, [:TACKLE], nil, ability: :KEENEYE), wall(:GOODRA, [:SPLASH], nil, ability: :GOOEY),
       [:TACKLE], [:SPLASH], field: f) { |b| goo[k] = b.battlers[0].stages[:SPEED]; nil }
end
check("Gooey takes two stages here (#{goo[:on]}; #{goo[:off]} on no field; the attacker flies, so the mud takes none)",
      goo[:on] == -2 && goo[:off] == -1, goo.inspect)
ss = {}
[[:on, :SWAMP], [:off, :NONE]].each do |k, f|
  ss[k] = heal.call("Strength Sap (#{k})", striker(:MEW, [:STRENGTHSAP]), :STRENGTHSAP, f, 1000)
end
check("Strength Sap heals 30% more (#{ss[:on]} against #{ss[:off]})", ss[:off].to_i > 0 && ss[:on] == ss[:off] + (ss[:off] * 0.3).floor, ss.inspect)

#-------------------------------------------------------------------------------
section("5. In and out")
fl = {}
[[:MEADOW, :SWAMP], [:FLOWER_GARDEN, :FLOWER_GARDEN]].each do |from, want|
  got = nil
  lg = double_round("Pledges on #{from}", [striker(:MEW, [:WATERPLEDGE]), wall(:MEW, [:GRASSPLEDGE], nil, ability: :CLEARBODY)],
                    [wall, wall], :WATERPLEDGE, nil, from, { 2 => :GRASSPLEDGE }) { |b| got = FieldEffects.current(b) }
  fl[from] = [got, lg.text.include?("flooded the field into a swamp")]
end
check("Water Pledge + Grass Pledge flood a Meadow into a Swamp; a gym's Flower Garden stays", fl[:MEADOW] == [:SWAMP, true] && fl[:FLOWER_GARDEN] == [:FLOWER_GARDEN, false], fl.inspect)
mire = []
duel("Swamp: Sludge Wave x2", striker(:MEW, [:SLUDGEWAVE]), wall(:WAILORD, [:SPLASH], nil, ability: :CLEARBODY), [:SLUDGEWAVE] * 2, [:SPLASH] * 2) { |b|
  mire << FieldEffects.current(b); nil
}
check("Two Sludge Waves poison the swamp into the Corrosive Mire", mire == [:SWAMP, :CORROSIVE_MIRE], mire.inspect)
_, roar_log = duel("Swamp: Roar", striker(:MEW, [:ROAR]), wall, [:ROAR], [:SPLASH])
check("Roar: \"What are ya doin' in my swamp?!\"", roar_log.text.include?("What are ya doin' in my swamp?!"), "")
FE = FieldEffects
# MAP_FIELDS comes from the game's maps plugin (maps_out), which a headless run copy may not load: read its file too.
mapfields = File.read(File.expand_path("../../maps_out/Plugins/Prismfall Maps/002_MapFields.rb", HARNESS_DIR), encoding: "UTF-8")
check("The marsh maps are the Swamp: the Grey Saltings (541), the Reedholms (580), Leechman's Walk (640)",
      [541, 580, 640].all? { |m| [nil, :SWAMP].include?(FE::MAP_FIELDS[m]) && FE::MAP_DEFAULT_FIELDS[m] == :SWAMP &&
                                 mapfields.include?("FieldEffects::MAP_FIELDS[#{m}] = :SWAMP") },
      [541, 580, 640].map { |m| [FE::MAP_FIELDS[m], FE::MAP_DEFAULT_FIELDS[m]] }.inspect)
check("Mirefen's toxic marsh stays the Corrosive Mire (220, 633)", FE::MAP_DEFAULT_FIELDS[220] == :CORROSIVE_MIRE && FE::MAP_DEFAULT_FIELDS[633] == :CORROSIVE_MIRE, "")
check("The Weeping Fen's Bleed borrows the fen around it (Swamp among its fields)",
      Array(FE::MAP_BORROW_POOLS[648]).include?(:SWAMP), FE::MAP_BORROW_POOLS[648].inspect)
check("A puddle with no map field is the Swamp; surfing and fishing on the Swamp stay in it",
      FE::ENVIRONMENT_FIELDS[:Puddle] == :SWAMP && FE::ENCOUNTER_KEEP_FIELDS[:water].include?(:SWAMP) &&
      FE::ENCOUNTER_KEEP_FIELDS[:fishing].include?(:SWAMP), "")

#-------------------------------------------------------------------------------
section("6. The AI")
ai_scores = {}
ai_err = nil
probe = proc { |b|
  begin
    hook = FieldEffects.hooks(b, :ai_score).first
    ai   = b.instance_variable_get(:@battleAI)
    ai.set_up(1)
    ai.trainer.instance_variable_set(:@skill, 100)
    ai.instance_variable_set(:@target, ai.instance_variable_get(:@battlers)[0])
    user = ai.user
    [:AGILITY, :DRAGONDANCE, :FLAMECHARGE, :INGRAIN, :AQUARING, :SLEEPPOWDER, :TACKLE].each do |x|
      m = Battle::Move.from_pokemon_move(b, Pokemon::Move.new(x))
      ai.move.set_up(m)
      ai_scores[x] = hook.call(100, ai.move, user, ai, b)
    end
  rescue StandardError => e
    ai_err = "#{e.class}: #{e.message} #{e.backtrace.first(2).join(' ')}"
  end
}
duel("Swamp: what the AI thinks of its moves", striker(:MEW, [:SPLASH]), wall(:MACHAMP, [:TACKLE], nil, ability: :NOGUARD), [:SPLASH], [:TACKLE], at_start: probe)
check("The probe ran", ai_err.nil? && ai_scores.length == 7, ai_err || ai_scores.inspect)
if ai_err.nil?
  check("A walker's Speed boosts sink (Agility, Dragon Dance 85); an attack that raises Speed is left alone (Flame Charge 100)",
        ai_scores[:AGILITY] == 85 && ai_scores[:DRAGONDANCE] == 85 && ai_scores[:FLAMECHARGE] == 100, ai_scores.inspect)
  check("Roots, Aqua Ring and Sleep Powder are marked up (120, 110, 110); Tackle left alone",
        ai_scores[:INGRAIN] == 120 && ai_scores[:AQUARING] == 110 && ai_scores[:SLEEPPOWDER] == 110 && ai_scores[:TACKLE] == 100, ai_scores.inspect)
end
teams = [
  [[:QUAGSIRE, [:EARTHQUAKE, :SURF, :TOXIC, :RECOVER]], [:SWAMPERT, [:MUDDYWATER, :WATERFALL, :STEALTHROCK, :EARTHQUAKE]],
   [:TOXICROAK, [:GUNKSHOT, :DRAINPUNCH, :SUCKERPUNCH, :SWORDSDANCE]], [:VICTREEBEL, [:SLEEPPOWDER, :SLUDGEBOMB, :LEAFBLADE, :STRENGTHSAP]],
   [:LUDICOLO, [:SURF, :GIGADRAIN, :ICEBEAM, :RAINDANCE]], [:CARNIVINE, [:INGRAIN, :SEEDBOMB, :CRUNCH, :SLEEPPOWDER]]],
  [[:GARCHOMP, [:EARTHQUAKE, :DRAGONCLAW, :SWORDSDANCE, :STONEEDGE]], [:METAGROSS, [:METEORMASH, :ZENHEADBUTT, :EARTHQUAKE, :EXPLOSION]],
   [:GYARADOS, [:WATERFALL, :DRAGONDANCE, :ICEFANG, :EARTHQUAKE]], [:GENGAR, [:SHADOWBALL, :SLUDGEBOMB, :PROTECT, :NASTYPLOT]],
   [:TYRANITAR, [:CRUNCH, :STONEEDGE, :DRAGONDANCE, :EARTHQUAKE]], [:TOGEKISS, [:AIRSLASH, :DAZZLINGGLEAM, :NASTYPLOT, :ROOST]]]
]
[7, 21, 88].each do |s|
  fresh
  $player.party = teams[1].map { |spc, mv| mk(spc, 70, mv) }
  log = Harness.run_battle("Swamp: AI vs AI six on six (seed #{s})", :seed => s) do
    setBattleRule("canLose"); setBattleRule("field", :SWAMP)
    TrainerBattle.start_core(foe_trainer(teams[0].map { |spc, mv| mk(spc, 70, mv, spc == :LUDICOLO ? :TELLURICSEED : nil) }))
  end
  TRANSCRIPT << "" << log.text
  sank = log.text.scan("Speed fell!").length
  check("AI vs AI six on six, seed #{s}: ends with no engine error, the mud at work (#{log.turns} rounds, #{sank} Speed drops)",
        log.errors.empty? && log.turns > 3 && sank > 0, log.errors.map { |e| "#{e[:class]}: #{e[:message]}" }.first(2).inspect)
end

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Swamp - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_swamp.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
