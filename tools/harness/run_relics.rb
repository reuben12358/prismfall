#===============================================================================
# Prismfall Core - headless test of the Imprint Relics (040_ImprintRelics.rb, pbs/items_relics.txt)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_relics.rb
# Reuben, 2026-12-11: "u can start work on it right now" (Gemini's Imprint Relics, our version of Rejuvenation's
# crests). Through the real Essentials v21.1 battle engine, moves scripted, rolls fixed (no random crits, no misses,
# the middle damage roll):
#   1. Data: eighteen relics, one per species, each species in the game
#   2. Rules: only its species works it; it can't be knocked off or tricked away; it wakes once a battle
#   3. Each relic does what its description says (damage measured against the same Pokemon without it)
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

OUT = ENV["PRISM_OUT"]
FileUtils.mkdir_p(OUT) if OUT && !OUT.empty?
TRANSCRIPT = []
RESULTS = []
REL = Prismfall::Relics
FE = defined?(FieldEffects) ? FieldEffects : nil

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def section(title)
  RESULTS << [title, nil, ""]
  puts "", "== #{title}"
end

def mk(species, level, moves, item = nil, ability: nil, form: nil)
  p = Pokemon.new(species, level)
  p.form = form if form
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

def near(x, want, tol = 0.04); (x - want).abs <= tol * [want.abs, 1].max; end

ORIG_NIGHT = FE ? FE.method(:night?) : nil
def at_night(on)
  FE.define_singleton_method(:night?) { on } if FE
  yield
ensure
  FE.define_singleton_method(:night?, ORIG_NIGHT) if FE
end

# One battle, both sides scripted (one move a round each). at_start(battle) runs before the first choice;
# the block runs after every round and its result is added to that round's row [damage to me, damage to them, ...].
def duel(title, mine, theirs, my_moves, their_moves, field: :MEADOW, at_start: nil, &snap)
  fresh
  $player.party = Array(mine)
  rows = []
  plan = { 0 => my_moves.dup, 1 => their_moves.dup }
  hp = nil
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| x / 2 }
    started = false
    ai = battle.instance_variable_get(:@battleAI)
    ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      if !started
        started = true
        at_start&.call(@battle)
        hp = [@battle.battlers[0].hp, @battle.battlers[1].hp]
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
    TrainerBattle.start_core(foe_trainer(Array(theirs)))
  end
  [rows, log]
end

def wall(species = :WAILORD, moves = [:SPLASH], item = nil, ability: :CLEARBODY)
  god(mk(species, 50, moves, item, ability: ability), :speed => 1)
end

# Damage one move does in round 1, with and without the relic: returns [with, without].
def compare(sp, move, relic, target: nil, field: :MEADOW, level: 50, at_start: nil, mine_mod: nil, form: nil)
  out = [relic, nil].map do |it|
    me = mk(sp, level, [move], it, form: form)
    mine_mod&.call(me)
    god(me, :speed => 999)
    rows, = duel("#{sp} #{move} #{it || 'no relic'}", me, target ? target.call : wall, [move], [:SPLASH],
                 :field => field, :at_start => at_start)
    rows[0] ? rows[0][1] : 0
  end
  out
end

# Damage taken in round 1 from the foe's move, with and without the relic.
def compare_taken(sp, relic, foe_sp, foe_move, field: :MEADOW, ability: nil, form: nil)
  [relic, nil].map do |it|
    me = god(mk(sp, 50, [:SPLASH], it, ability: ability, form: form), :speed => 1)
    foe = god(mk(foe_sp, 50, [foe_move], nil, ability: :CLEARBODY), :speed => 999)
    rows, = duel("#{sp} takes #{foe_move} #{it || 'no relic'}", me, foe, [:SPLASH], [foe_move], :field => field)
    rows[0] ? rows[0][0] : 0
  end
end

#===============================================================================
section("1. Data: eighteen relics, one per species")
#===============================================================================
check("18 relics registered", REL::SPECIES.size == 18, REL::SPECIES.size.to_s)
missing_items = REL::SPECIES.keys.reject { |i| GameData::Item.exists?(i) }
check("every relic is an item (pbs/items_relics.txt compiled)", missing_items.empty?, missing_items.inspect)
missing_sp = REL::SPECIES.values.reject { |s| GameData::Species.exists?(s) }
check("every relic's species exists", missing_sp.empty?, missing_sp.inspect)
check("one relic per species", REL::SPECIES.values.uniq.size == REL::SPECIES.size)
bad_desc = REL::SPECIES.select do |i, s|
  !GameData::Item.exists?(i) || !GameData::Item.get(i).description.include?(GameData::Species.get(s).name)
end
check("each description names its species", bad_desc.empty?, bad_desc.keys.inspect)
check("relics can't be bought or sold", REL::SPECIES.keys.all? { |i| GameData::Item.exists?(i) && GameData::Item.get(i).price == 0 })

#===============================================================================
section("2. Rules")
#===============================================================================
# Forms pinned: a player's Noctowl is born Velmoran (form 1) once there is a player, and the first Pokémon here is
# made before the harness has one, so an unpinned pair compares a Normal-type Noctowl with a Dark/Psychic one.
w, wo = compare(:NOCTOWL, :HYPERVOICE, :NIGHTWATCHFEATHER, form: 0)
check("Noctowl with its feather: Sp. Atk x1.5 (Hyper Voice #{w} vs #{wo})", near(w.to_f / wo, 1.5), [w, wo].inspect)
w, wo = compare(:NOCTOWL, :HYPERVOICE, :NIGHTWATCHFEATHER, form: 1)
check("Velmoran Noctowl with the feather: Sp. Atk x1.5 too (Hyper Voice #{w} vs #{wo})", near(w.to_f / wo, 1.5), [w, wo].inspect)
w, wo = compare(:HOOTHOOT, :HYPERVOICE, :NIGHTWATCHFEATHER, form: 0)
check("Hoothoot holding Noctowl's feather gets nothing (#{w} vs #{wo})", w == wo, [w, wo].inspect)

seen = {}
rows, log = duel("Knock Off and Trick against a relic", god(mk(:NOCTOWL, 50, [:SPLASH], :NIGHTWATCHFEATHER), :speed => 1),
                 god(mk(:WEAVILE, 50, [:KNOCKOFF, :TRICK], :LEFTOVERS), :speed => 999), [:SPLASH, :SPLASH], [:KNOCKOFF, :TRICK]) do |b|
  b.battlers[0].item_id
end
check("Knock Off can't take a relic", rows[0] && rows[0][2] == :NIGHTWATCHFEATHER, rows.inspect)
check("Trick can't swap a relic away", rows[1] && rows[1][2] == :NIGHTWATCHFEATHER, rows.inspect)
check("the relic wakes once a battle (\"stirred\" said once)", log.text.scan("stirred").size == 1, log.text.scan("stirred").size.to_s)

#===============================================================================
section("3. Each relic")
#===============================================================================
# Noctowl: in the dark its moves can't miss and crit more easily
at_night(true) do
  rows, = duel("Noctowl at night", god(mk(:NOCTOWL, 50, [:AIRSLASH], :NIGHTWATCHFEATHER)), wall, [:AIRSLASH], [:SPLASH]) do |b|
    u = b.battlers[0]; t = b.battlers[1]; mv = u.moves[0]
    mods = { :base_accuracy => 95, :accuracy_stage => 0, :evasion_stage => 0, :accuracy_multiplier => 1.0, :evasion_multiplier => 1.0 }
    Battle::ItemEffects.triggerAccuracyCalcFromUser(u.item, mods, u, t, mv, mv.type)
    [mods[:base_accuracy], Battle::ItemEffects.triggerCriticalCalcFromUser(u.item, u, t, 0)]
  end
  check("Noctowl at night: its moves can't miss and crit one stage more easily", rows[0] && rows[0][2] == 0 && rows[0][3] == 1, rows.inspect)
end
at_night(false) do
  rows, = duel("Noctowl by day on a Meadow", god(mk(:NOCTOWL, 50, [:AIRSLASH], :NIGHTWATCHFEATHER)), wall, [:AIRSLASH], [:SPLASH]) do |b|
    u = b.battlers[0]; t = b.battlers[1]; mv = u.moves[0]
    mods = { :base_accuracy => 95, :accuracy_stage => 0, :evasion_stage => 0, :accuracy_multiplier => 1.0, :evasion_multiplier => 1.0 }
    Battle::ItemEffects.triggerAccuracyCalcFromUser(u.item, mods, u, t, mv, mv.type)
    [mods[:base_accuracy], Battle::ItemEffects.triggerCriticalCalcFromUser(u.item, u, t, 0)]
  end
  check("Noctowl by day on a Meadow: no change", rows[0] && rows[0][2] == 95 && rows[0][3] == 0, rows.inspect)
  rows, = duel("Noctowl by day in a Cave", god(mk(:NOCTOWL, 50, [:AIRSLASH], :NIGHTWATCHFEATHER)), wall, [:AIRSLASH], [:SPLASH], :field => :CAVE) do |b|
    u = b.battlers[0]; t = b.battlers[1]
    Battle::ItemEffects.triggerCriticalCalcFromUser(u.item, u, t, 0)
  end
  check("Noctowl by day in a Cave: the dark counts", rows[0] && rows[0][2] == 1, rows.inspect)
end

# Sawsbuck: the land's type, following the field
types = nil
rows, log = duel("Sawsbuck in a Factory, then on a Snowy Mountain", god(mk(:SAWSBUCK, 50, [:TACKLE], :IMPRINTANTLER)), wall,
                 [:TACKLE, :TACKLE], [:SPLASH, :SPLASH], :field => :FACTORY) do |b|
  u = b.battlers[0]
  r = [u.pbTypes.dup, u.moves[0].pbCalcType(u)]
  FE.perform_transition(b, { :to => :SNOWY_MOUNTAIN, :message => "Snow covers the factory." }) if FE && FE.current(b) == :FACTORY
  r
end
check("Sawsbuck in a Factory is Steel/Grass and its Tackle is Steel", rows[0] && rows[0][2].sort == [:GRASS, :STEEL] && rows[0][3] == :STEEL, rows.inspect)
check("when the field turns to a Snowy Mountain, Sawsbuck turns Ice/Grass", rows[1] && rows[1][2].sort == [:GRASS, :ICE] && rows[1][3] == :ICE, rows.inspect)
# Winter Sawsbuck with no field: Tackle turns Ice (still STAB, Sawsbuck being Ice/Grass), x1.2 power and x1.2 Attack;
# Snorlax takes Ice and Normal alike.
w, wo = compare(:SAWSBUCK, :TACKLE, :IMPRINTANTLER, :field => :NONE, :target => proc { wall(:SNORLAX) },
                :mine_mod => proc { |p| p.form = 3 })
check("Sawsbuck's Normal moves take the land's type, x1.2, and its Attack x1.2 (Tackle #{w} vs #{wo})", near(w.to_f / wo, 1.44, 0.05), [w, wo].inspect)
rows, = duel("Sawsbuck with no field", god(mk(:SAWSBUCK, 50, [:TACKLE], :IMPRINTANTLER, form: 3)), wall, [:TACKLE], [:SPLASH], :field => :NONE) do |b|
  [b.battlers[0].pbTypes.dup]
end
check("Sawsbuck (winter form) with no field takes the season's type: Ice", rows[0] && rows[0][2].sort == [:GRASS, :ICE], rows.inspect)

# Ariados
rows, log = duel("Ariados enters", god(mk(:ARIADOS, 50, [:SPLASH], :SPINNERSSPOOL)), wall, [:SPLASH], [:SPLASH]) do |b|
  [b.battlers[1].pbOwnSide.effects[PBEffects::StickyWeb], b.battlers[0].pbSpeed]
end
check("Ariados spins a Sticky Web under the foe on entry", rows[0] && rows[0][2] == true && log.text.include?("spun a sticky web"), rows.inspect)
rows, log = duel("Ariados on Eclipse Finalis", god(mk(:ARIADOS, 50, [:SPLASH], :SPINNERSSPOOL)), wall, [:SPLASH], [:SPLASH], :field => :ECLIPSE_FINALIS) do |b|
  b.battlers[1].pbOwnSide.effects[PBEffects::StickyWeb]
end
check("...but not where webs fail (Eclipse Finalis)", rows[0] && rows[0][2] == false, rows.inspect)
spd = []
[:SPINNERSSPOOL, nil].each do |it|
  rows, = duel("Ariados speed #{it}", mk(:ARIADOS, 50, [:SPLASH], it), wall, [:SPLASH], [:SPLASH]) { |b| b.battlers[0].pbSpeed }
  spd << (rows[0] ? rows[0][2] : 0)
end
check("Ariados Speed x1.5 (#{spd.inspect})", near(spd[0].to_f / spd[1], 1.5, 0.02), spd.inspect)
rows, = duel("Ariados crits", god(mk(:ARIADOS, 50, [:SPLASH], :SPINNERSSPOOL)), wall, [:SPLASH], [:SPLASH]) do |b|
  u = b.battlers[0]; t = b.battlers[1]
  a = Battle::ItemEffects.triggerCriticalCalcFromUser(u.item, u, t, 0)
  t.stages[:SPEED] = -1
  c = Battle::ItemEffects.triggerCriticalCalcFromUser(u.item, u, t, 0)
  t.stages[:SPEED] = 0
  t.status = :POISON
  d = Battle::ItemEffects.triggerCriticalCalcFromUser(u.item, u, t, 0)
  t.status = :NONE
  [a, c, d]
end
check("Ariados: a sure critical hit on a slowed or poisoned foe, not otherwise", rows[0] && rows[0][2] == 0 && rows[0][3] > 50 && rows[0][4] > 50, rows.inspect)

# Kricketune
w, wo = compare(:KRICKETUNE, :BUGBUZZ, :FIDDLEBOW)
check("Kricketune's sound moves x1.5 (Bug Buzz #{w} vs #{wo})", near(w.to_f / wo, 1.5), [w, wo].inspect)
w, wo = compare(:KRICKETUNE, :XSCISSOR, :FIDDLEBOW)
check("...and only its sound moves (X-Scissor #{w} vs #{wo})", w == wo, [w, wo].inspect)

# Ledian
rows, log = duel("Ledian punches", god(mk(:LEDIAN, 50, [:MACHPUNCH], :STARGLOVE)), wall, [:MACHPUNCH], [:SPLASH])
one, = duel("Ledian punches without", god(mk(:LEDIAN, 50, [:MACHPUNCH])), wall, [:MACHPUNCH], [:SPLASH])
check("Ledian's punches strike three times (#{rows[0] && rows[0][1]} vs one #{one[0] && one[0][1]})",
      log.text.include?("Hit 3 times") && rows[0] && one[0] && near(rows[0][1].to_f / one[0][1], 3.0, 0.1), [rows, one].inspect)
rows, = duel("Ledian added effects", god(mk(:LEDIAN, 50, [:ICEPUNCH], :STARGLOVE)), wall, [:ICEPUNCH], [:SPLASH]) do |b|
  u = b.battlers[0]; t = b.battlers[1]; mv = u.moves[0]
  u.instance_variable_set(:@prism_relic_hit, 0); first = mv.pbAdditionalEffectChance(u, t)
  u.instance_variable_set(:@prism_relic_hit, 1); second = mv.pbAdditionalEffectChance(u, t)
  [first, second]
end
check("only the first punch can add an effect (Ice Punch chance #{rows[0] && rows[0][2..3].inspect})", rows[0] && rows[0][2] > 0 && rows[0][3] == 0, rows.inspect)
spd = []
[true, false].each do |night|
  at_night(night) do
    rows, = duel("Ledian speed night=#{night}", mk(:LEDIAN, 50, [:SPLASH], :STARGLOVE), wall, [:SPLASH], [:SPLASH]) { |b| b.battlers[0].pbSpeed }
    spd << (rows[0] ? rows[0][2] : 0)
  end
end
check("Ledian's Speed doubles under the stars (#{spd.inspect})", near(spd[0].to_f / spd[1], 2.0, 0.02), spd.inspect)

# Lumineon
at_night(true) do
  rows, log = duel("Lumineon at night", god(mk(:LUMINEON, 50, [:SPLASH], :NEONFIN)), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS), [:SPLASH], [:SPLASH]) { |b| b.battlers[1].stages[:ACCURACY] }
  check("Lumineon entering at night lowers the foe's accuracy", rows[0] && rows[0][2] == -1 && log.text.include?("lit up the dark"), rows.inspect)
end
at_night(false) do
  rows, = duel("Lumineon by day", god(mk(:LUMINEON, 50, [:SPLASH], :NEONFIN)), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS), [:SPLASH], [:SPLASH]) { |b| b.battlers[1].stages[:ACCURACY] }
  check("...not by day on a Meadow", rows[0] && rows[0][2] == 0, rows.inspect)
  rows, = duel("Lumineon underwater", god(mk(:LUMINEON, 50, [:SPLASH], :NEONFIN)), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS), [:SPLASH], [:SPLASH], :field => :UNDERWATER) { |b| b.battlers[1].stages[:ACCURACY] }
  check("...but in the deep it does", rows[0] && rows[0][2] == -1, rows.inspect)
end
w, wo = compare(:LUMINEON, :WATERPULSE, :NEONFIN, :target => proc { wall(:SNORLAX) })
check("Lumineon's Water moves x1.3 (#{w} vs #{wo})", near(w.to_f / wo, 1.3), [w, wo].inspect)
t, to = compare_taken(:LUMINEON, :NEONFIN, :ALAKAZAM, :PSYCHIC)
check("Lumineon's Sp. Def x1.3 (takes #{t} vs #{to})", near(to.to_f / t, 1.3, 0.05), [t, to].inspect)

# Whiscash
t, to = compare_taken(:WHISCASH, :QUAKEWHISKER, :SCEPTILE, :ENERGYBALL, ability: :OBLIVIOUS, form: 0)
check("Whiscash takes Grass for normal damage, a quarter of x4 (#{t} vs #{to})", near(to.to_f / t, 4.0, 0.05), [t, to].inspect)
# the Velmoran form (Water/Electric) is only x2 weak to Grass: the whisker makes that neutral too, not a resistance
t, to = compare_taken(:WHISCASH, :QUAKEWHISKER, :SCEPTILE, :ENERGYBALL, ability: :OBLIVIOUS, form: 1)
check("Velmoran Whiscash takes Grass for normal damage, a half of x2 (#{t} vs #{to})", near(to.to_f / t, 2.0, 0.05), [t, to].inspect)
w, wo = compare(:WHISCASH, :EARTHQUAKE, :QUAKEWHISKER)
check("Whiscash's Earthquake x1.5 x1.2 = x1.8 (#{w} vs #{wo})", near(w.to_f / wo, 1.8, 0.05), [w, wo].inspect)
w, wo = compare(:WHISCASH, :WATERFALL, :QUAKEWHISKER)
check("Whiscash's other moves x1.2 (Waterfall #{w} vs #{wo})", near(w.to_f / wo, 1.2), [w, wo].inspect)

# Relicanth
w, wo = compare(:RELICANTH, :HEADSMASH, :OLDWORLDSCALE)
check("Relicanth's Attack x1.3 (Head Smash #{w} vs #{wo})", near(w.to_f / wo, 1.3), [w, wo].inspect)
t, to = compare_taken(:RELICANTH, :OLDWORLDSCALE, :ALAKAZAM, :PSYCHIC)
check("Relicanth's Sp. Def x1.5 (takes #{t} vs #{to})", near(to.to_f / t, 1.5, 0.05), [t, to].inspect)
rows, = duel("Relicanth Ancient Power", god(mk(:RELICANTH, 50, [:ANCIENTPOWER], :OLDWORLDSCALE)), wall, [:ANCIENTPOWER], [:SPLASH]) do |b|
  b.battlers[0].stages[:ATTACK]
end
check("Relicanth's Ancient Power always raises its stats", rows[0] && rows[0][2] == 1, rows.inspect)

# Seaking
w, wo = compare(:SEAKING, :MEGAHORN, :FALLSHORN)
check("Seaking's horn moves x1.5 (Megahorn #{w} vs #{wo})", near(w.to_f / wo, 1.5), [w, wo].inspect)
rows, = duel("Seaking Waterfall", god(mk(:SEAKING, 50, [:WATERFALL], :FALLSHORN)), wall, [:WATERFALL], [:SPLASH]) do |b|
  b.battlers[0].moves[0].pbAdditionalEffectChance(b.battlers[0], b.battlers[1])
end
check("Seaking's Waterfall flinches half the time (chance #{rows[0] && rows[0][2]})", rows[0] && rows[0][2] == 50, rows.inspect)

# Shiinotic
gains = []
[:GLOWCAP, nil].each do |it|
  me = god(mk(:SHIINOTIC, 50, [:GIGADRAIN], it), :hp => 2000)
  rows, = duel("Shiinotic Giga Drain #{it}", me, wall, [:GIGADRAIN], [:SPLASH],
               :at_start => proc { |b| b.battlers[0].hp = 100 })
  gains << [-rows[0][0], rows[0][1]] if rows[0]
end
check("Shiinotic's drains restore 3/4 of the damage (#{gains.inspect})",
      gains.size == 2 && near(gains[0][0].to_f / gains[0][1], 0.75, 0.03) && near(gains[1][0].to_f / gains[1][1], 0.5, 0.03), gains.inspect)

# Palossand
t, to = compare_taken(:PALOSSAND, :SANDCASTLESHELL, :BLASTOISE, :SURF, ability: :SANDVEIL)
check("Palossand takes half from Water (#{t} vs #{to})", near(to.to_f / t, 2.0, 0.05), [t, to].inspect)
rows, = duel("Palossand hit by Water", god(mk(:PALOSSAND, 50, [:SPLASH], :SANDCASTLESHELL, ability: :SANDVEIL), :speed => 1),
             god(mk(:BLASTOISE, 50, [:WATERGUN]), :speed => 999), [:SPLASH], [:WATERGUN]) { |b| b.battlers[0].stages[:DEFENSE] }
check("...and Water raises its Defense two stages", rows[0] && rows[0][2] == 2, rows.inspect)
rows, log = duel("Palossand in the Desert", mk(:PALOSSAND, 50, [:SPLASH], :SANDCASTLESHELL), wall, [:SPLASH], [:SPLASH], :field => :DESERT,
                 :at_start => proc { |b| b.battlers[0].hp = 10 }) { |b| b.battlers[0].hp }
check("in the Desert it rebuilds 1/8 each turn", rows[0] && -rows[0][0] == mk(:PALOSSAND, 50, []).totalhp / 8 && log.text.include?("rebuilt itself"), rows.inspect)

# Druddigon
rows, log = duel("Druddigon on Volcanic", mk(:DRUDDIGON, 50, [:SPLASH], :SUNSCALE), wall, [:SPLASH], [:SPLASH], :field => :VOLCANIC,
                 :at_start => proc { |b| b.battlers[0].hp = 10 })
check("Druddigon heals 1/8 on hot ground", rows[0] && -rows[0][0] >= mk(:DRUDDIGON, 50, []).totalhp / 8 && log.text.include?("basked"), rows.inspect)
rows, log = duel("Druddigon on a Meadow by day", mk(:DRUDDIGON, 50, [:SPLASH], :SUNSCALE), wall, [:SPLASH], [:SPLASH],
                 :at_start => proc { |b| b.battlers[0].hp = 10 })
check("...not on a Meadow", rows[0] && rows[0][0] == 0 && !log.text.include?("basked"), rows.inspect)
w, wo = compare(:DRUDDIGON, :DRAGONCLAW, :SUNSCALE)
check("Druddigon's Dragon moves x1.3 (#{w} vs #{wo})", near(w.to_f / wo, 1.3), [w, wo].inspect)

# Magcargo
rows, = duel("Magcargo Shell Smash", god(mk(:MAGCARGO, 50, [:SHELLSMASH], :EMBERSHELL)), wall, [:SHELLSMASH], [:SPLASH]) do |b|
  u = b.battlers[0]; [u.stages[:ATTACK], u.stages[:DEFENSE], u.stages[:SPECIAL_DEFENSE], u.stages[:SPEED]]
end
check("Magcargo's Shell Smash costs it no Defense or Sp. Def", rows[0] && rows[0][2..5] == [2, 0, 0, 2], rows.inspect)
w, wo = compare(:MAGCARGO, :FLAMETHROWER, :EMBERSHELL, :target => proc { wall(:SNORLAX) })
check("Magcargo's Fire moves x1.2 (#{w} vs #{wo})", near(w.to_f / wo, 1.2), [w, wo].inspect)

# Hypno
rows, = duel("Hypno Hypnosis", god(mk(:HYPNO, 50, [:HYPNOSIS], :OLDPENDULUM)), wall, [:HYPNOSIS], [:SPLASH]) do |b|
  u = b.battlers[0]; t = b.battlers[1]; mv = u.moves[0]
  mods = { :base_accuracy => 60, :accuracy_stage => 0, :evasion_stage => 0, :accuracy_multiplier => 1.0, :evasion_multiplier => 1.0 }
  Battle::ItemEffects.triggerAccuracyCalcFromUser(u.item, mods, u, t, mv, mv.type)
  mods[:base_accuracy]
end
check("Hypno's Hypnosis hits 90% of the time", rows[0] && rows[0][2] == 90, rows.inspect)
asleep = proc { |b| b.battlers[1].status = :SLEEP; b.battlers[1].statusCount = 5 }
w, wo = compare(:HYPNO, :PSYCHIC, :OLDPENDULUM, :at_start => asleep)
check("Hypno's attacks x1.5 on a sleeping foe (#{w} vs #{wo})", near(w.to_f / wo, 1.5), [w, wo].inspect)
gains = []
[:OLDPENDULUM, nil].each do |it|
  rows, = duel("Hypno Dream Eater #{it}", god(mk(:HYPNO, 50, [:DREAMEATER], it), :hp => 2000), wall, [:DREAMEATER], [:SPLASH],
               :at_start => proc { |b| asleep.call(b); b.battlers[0].hp = 100 })
  gains << [-rows[0][0], rows[0][1]] if rows[0]
end
check("Hypno's Dream Eater restores 3/4 (#{gains.inspect})",
      gains.size == 2 && near(gains[0][0].to_f / gains[0][1], 0.75, 0.03) && near(gains[1][0].to_f / gains[1][1], 0.5, 0.03), gains.inspect)

# Galvantula
w, wo = compare(:GALVANTULA, :ELECTROWEB, :CRYSTALSILK)
check("Galvantula's Electroweb doubles (#{w} vs #{wo})", near(w.to_f / wo, 2.0), [w, wo].inspect)
rows, = duel("Galvantula accuracy", god(mk(:GALVANTULA, 50, [:ELECTROWEB], :CRYSTALSILK)), wall, [:ELECTROWEB], [:SPLASH]) do |b|
  u = b.battlers[0]; t = b.battlers[1]; mv = u.moves[0]
  mods = { :base_accuracy => 95, :accuracy_stage => 0, :evasion_stage => 0, :accuracy_multiplier => 1.0, :evasion_multiplier => 1.0 }
  Battle::ItemEffects.triggerAccuracyCalcFromUser(u.item, mods, u, t, mv, mv.type)
  mods[:base_accuracy]
end
check("...and never misses", rows[0] && rows[0][2] == 0, rows.inspect)

# Dewgong
rows, log = duel("Dewgong on a Frozen Lake", mk(:DEWGONG, 50, [:SPLASH], :FLOEPEARL), wall, [:SPLASH], [:SPLASH], :field => :FROZEN_LAKE,
                 :at_start => proc { |b| b.battlers[0].hp = 10 })
check("Dewgong heals 1/8 on the ice", rows[0] && -rows[0][0] >= mk(:DEWGONG, 50, []).totalhp / 8 && log.text.include?("rested on the ice"), rows.inspect)
t, to = compare_taken(:DEWGONG, :FLOEPEARL, :MACHAMP, :CROSSCHOP)
check("Dewgong's Defense x1.3 (takes #{t} vs #{to})", near(to.to_f / t, 1.3, 0.05), [t, to].inspect)

# Skuntank
rows, log = duel("Skuntank touched", god(mk(:SKUNTANK, 50, [:SPLASH], :STENCHGLAND), :speed => 1),
                 god(mk(:MACHAMP, 50, [:TACKLE], nil, ability: :NOGUARD), :speed => 999), [:SPLASH], [:TACKLE]) { |b| b.battlers[1].stages[:ATTACK] }
check("a foe that touches Skuntank loses one Attack stage", rows[0] && rows[0][2] == -1 && log.text.include?("stench"), rows.inspect)
w, wo = compare(:SKUNTANK, :CRUNCH, :STENCHGLAND)
check("Skuntank's Dark moves x1.3 (#{w} vs #{wo})", near(w.to_f / wo, 1.3), [w, wo].inspect)

# Hariyama
rows, log = duel("Hariyama Arm Thrust", god(mk(:HARIYAMA, 50, [:ARMTHRUST], :SUMOBELT)), wall, [:ARMTHRUST], [:SPLASH])
check("Hariyama's Arm Thrust strikes five times", log.text.include?("Hit 5 times"), log.text[-300..].to_s)
rows, log = duel("Hariyama braces", god(mk(:HARIYAMA, 50, [:SPLASH], :SUMOBELT), :speed => 1),
                 god(mk(:MACHAMP, 50, [:TACKLE], nil, ability: :NOGUARD), :speed => 999), [:SPLASH, :SPLASH], [:TACKLE, :TACKLE])
check("the first hit Hariyama takes deals half (#{rows.map(&:first).inspect})",
      rows.size >= 2 && near(rows[1][0].to_f / rows[0][0], 2.0, 0.1) && log.text.include?("braced"), rows.inspect)

#===============================================================================
fails = RESULTS.count { |r| r[1] == false }
total = RESULTS.count { |r| !r[1].nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
  File.write(File.join(OUT, "REPORT.md"), "# Imprint Relics\n\n" +
             RESULTS.map { |n, ok, d| ok.nil? ? "\n## #{n}\n" : "- #{ok ? 'PASS' : 'FAIL'} #{n}#{d.empty? || ok ? '' : " (#{d})"}" }.join("\n") + "\n")
end
exit(fails == 0 ? 0 : 1)
