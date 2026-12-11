#===============================================================================
# Prismfall Field Effects - headless test of :ECLIPSE_FINALIS (Eclipse Finalis).
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_eclipse_finalis.rb
# Exercises every rule of the field (fourth version, 2026-12-10 night: Reuben's black-sun blueprint) through the
# real Essentials v21.1 battle engine, both sides scripted move by move:
#   1. The black sun: harsh sunlight that never ends; other weather burned away; Sunny Day fails; Desolate Land's
#      sun gives way back to it; Cloud Nine and Air Lock cannot hide it; Fire x1.5, Water x0.5; Utility Umbrella.
#   2. The eclipse's toll: at the end of every turn (never on entry) every non-Mega loses a stage of its highest of
#      Atk / Def / SpA / SpD; Megas are spared and Mega Evolving gives it all back; Clear Body, Contrary, Defiant;
#      Illuminate and Black Glasses are spared; a sound move scares one stage back; Dark and Ghost types pay
#      nothing; a turn with no damaging move is a truce (no toll, everyone heals 1/8).
#   3. Creatures of the dark: Dark x1.3, Ghost x1.3, Fire burns twice as often, Heat Rock, Dark Aura, Fairy Aura.
#   4. Light in the dark: a light move that lands blinds its target (-1 accuracy; Flash -2); what keeps eyes clear.
#   5. Moves: Black Hole Eclipse, Moongeist Beam, Sunsteel Strike x1.5; Phantom Force in one turn; Will-O-Wisp never
#      misses; Solar Beam x0.5; Morning Sun, Synthesis, Moonlight a quarter; Growth +1.
#   6. Abilities: Flash Fire lit, Rattled, Chlorophyll / Leaf Guard / Flower Gift negated.
#   7. The corona: Magical Seed and the Gauntlet's ward give back what the toll took, stop it, keep the eyes clear.
#   8. Nature and history (2026-12-11): spiders take their webs down, birds roost, the eclipse wind dies, the cold,
#      light bends around the sun, fireflies flash, the beast that eats the sun bites.
#   9. The AI is told what the field does; AI-vs-AI battles on the field finish cleanly.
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
def duel(title, mine, theirs, my_moves, their_moves, field: :ECLIPSE_FINALIS, at_start: nil, zmove: nil, &snap)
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

# Both test Pokemon have Clear Body unless a check names another ability: the eclipse's toll (section 2) lowers a
# stat of every Pokemon that enters, and the other sections measure one rule at a time. (Clear Body also keeps
# the eyes clear, so the blinding checks of section 4 name their own abilities.)
def wall(species = :WAILORD, moves = [:SPLASH], item = nil, ability: :CLEARBODY)
  god(mk(species, 50, moves, item, ability: ability), :speed => 1)
end

def striker(species, moves, item = nil, ability: :CLEARBODY)
  god(mk(species, 100, moves, item, ability: ability))
end

# One round of a double battle: `at_start` runs before the first move, battler 0 uses `move`, everything else
# Splashes, `after` runs at the end of the round. Returns the log.
def double_round(title, mine, theirs, move, at_start, &after)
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
      want = (idx == 0) ? move : :SPLASH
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
    setBattleRule("canLose"); setBattleRule("double"); setBattleRule("field", :ECLIPSE_FINALIS)
    TrainerBattle.start_core(foe_trainer(theirs))
  end
end

# Damage of the first hit of `move` on the field, divided by the same hit on no field.
def field_ratio(attacker, move, target, item: nil, ability: :CLEARBODY)
  on,  log = duel("Eclipse: #{attacker} #{move} into #{target}", striker(attacker, [move], item, ability: ability), wall(target), [move], [:SPLASH])
  off, _   = duel("No field: #{attacker} #{move} into #{target}", striker(attacker, [move], item, ability: ability), wall(target), [move], [:SPLASH], field: :NONE)
  [ratio(on[0][1], off[0][1]).round(3), log]
end

STG4 = [:ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPECIAL_DEFENSE]
def stages(b, list = STG4 + [:SPEED, :ACCURACY]); list.map { |st| b.stages[st] }; end

#-------------------------------------------------------------------------------
section("1. The black sun")
sky = []
sun_rows, sun_log = duel("Eclipse: the black sun holds", striker(:MEW, [:RAINDANCE, :SUNNYDAY, :SANDSTORM, :SPLASH]), wall,
                         [:SPLASH, :RAINDANCE, :SUNNYDAY, :SANDSTORM, :SPLASH, :SPLASH, :SPLASH, :SPLASH], [:SPLASH] * 8) { |b|
  sky << [b.field.weather, b.field.weatherDuration]
  nil
}
check("Harsh sunlight from the first round to the eighth, and it never counts down (duration -1)",
      sky.length == 8 && sky.all? { |w, d| w == :Sun && d < 0 }, sky.inspect)
check("The field announces the black sun once", sun_log.text.scan("A black sun hangs over the crucible").length == 1, "")
check("Rain Dance and Sandstorm are burned away, with the field's line (twice)",
      sun_log.text.scan("The corona burned the clouds away before they could gather!").length == 2, "")
check("Sunny Day fails: the sun is already up", sun_log.text.include?("But it failed!"), "")
check("It never wears off (no 'The sunlight faded.')", !sun_log.text.include?("The sunlight faded."), "")
ss = nil
duel("Eclipse: Sand Stream enters", striker(:MEW, [:SPLASH]), wall(:TYRANITAR, [:SPLASH], nil, ability: :SANDSTREAM), [:SPLASH], [:SPLASH],
     at_start: proc { |b| ss = b.field.weather })
check("Sand Stream cannot raise its sandstorm", ss == :Sun, ss.inspect)
prim = nil
duel("Eclipse: Desolate Land's sun ends", striker(:MEW, [:SPLASH]), wall, [:SPLASH], [:SPLASH],
     at_start: proc { |b|
       b.field.weather = :HarshSun
       b.field.weatherDuration = -1
       b.pbEndPrimordialWeather           # nobody has Desolate Land: the harsh sun lifts...
       prim = [b.field.weather, b.field.weatherDuration]
     })
check("When Desolate Land's harsher sun lifts, the black sun is back at once", prim == [:Sun, -1], prim.inspect)
c9 = nil
duel("Eclipse: Cloud Nine", striker(:MEW, [:SPLASH]), wall(:GOLDUCK, [:SPLASH], nil, ability: :CLOUDNINE), [:SPLASH], [:SPLASH],
     at_start: proc { |b| c9 = [b.pbWeather, b.battlers[1].abilityActive?] })
check("Cloud Nine cannot hide the eclipse (the battle's weather still reads Sun; the ability is negated)", c9 == [:Sun, false], c9.inspect)
fire, = field_ratio(:MEW, :FLAMETHROWER, :SNORLAX)
water, = field_ratio(:MEW, :SURF, :SNORLAX)
norm, = field_ratio(:MEW, :TACKLE, :SNORLAX)
check("Fire x1.5 and Water x0.5, as in any sun; Normal untouched", near(fire, 1.5) && near(water, 0.5) && near(norm, 1.0), [fire, water, norm].inspect)
umb, = field_ratio(:MEW, :FLAMETHROWER, :SNORLAX, item: :UTILITYUMBRELLA)
check("Utility Umbrella shields its holder from the sun (its Flamethrower x1.0)", near(umb, 1.0), umb)

#-------------------------------------------------------------------------------
section("2. The eclipse's toll")
# The toll is taken at the end of every round (Reborn's Swamp drains Speed the same way), never on entry.
toll = {}
[[:MACHAMP, :NOGUARD, :ATTACK], [:ALAKAZAM, :SYNCHRONIZE, :SPECIAL_ATTACK], [:SHUCKLE, :STURDY, :DEFENSE],
 [:BLISSEY, :NATURALCURE, :SPECIAL_DEFENSE], [:MEW, :SYNCHRONIZE, :ATTACK]].each do |sp, ab, want|
  entry = nil
  rows, = duel("Eclipse: the toll on #{sp}", striker(:MEW, [:TACKLE]), wall(sp, [:SPLASH], nil, ability: ab), [:TACKLE] * 3, [:SPLASH] * 3,
               at_start: proc { |b| entry = stages(b.battlers[1], STG4) }) { |b|
    [STG4.select { |st| b.battlers[1].stages[st] != 0 }.map { |st| [st, b.battlers[1].stages[st]] }]
  }
  toll[sp] = [entry, rows.map { |r| r[2] }]
  check("#{sp}: nothing on entry, then one stage of its highest stat (#{want}#{sp == :MEW ? ', all four equal: the first in order' : ''}) at the end of every turn",
        entry == [0, 0, 0, 0] && rows.size == 3 && rows[0][2] == [[want, -1]] && rows[1][2] == [[want, -2]] && rows[2][2] == [[want, -3]],
        toll[sp].inspect)
end
_, toll_log = duel("Eclipse: the toll is announced", striker(:MEW, [:TACKLE], nil, ability: :SYNCHRONIZE), wall(:MACHAMP, [:SPLASH], nil, ability: :NOGUARD),
                   [:TACKLE] * 3, [:SPLASH] * 3)
check("Said in the engine's words every turn, with the field's line only the first two times",
      toll_log.text.scan("The black sun bore down on").size == 2 && toll_log.text.scan(/Machamp's Attack fell!/).size == 3, "")
mm = mk(:MAWILE, 50, [:SPLASH], :MAWILITE, ability: :HYPERCUTTER)
mm.makeMega
god(mm, :speed => 1)
mega, = duel("Eclipse: an already-Mega Mawile", striker(:MEW, [:TACKLE]), mm, [:TACKLE] * 3, [:SPLASH] * 3) { |b|
  [[b.battlers[1].mega?, stages(b.battlers[1], STG4)]]
}
check("A Mega pays nothing, turn after turn", mega.size == 3 && mega.all? { |r| r[2] == [true, [0, 0, 0, 0]] }, mega.map { |r| r[2] }.inspect)
me = {}
_, me_log = duel("Eclipse: Mega Evolving gives it all back", god(mk(:LUCARIO, 80, [:TACKLE], :LUCARIONITE, ability: :STEADFAST)), wall,
                 [:TACKLE] * 3, [:SPLASH] * 3) { |b|
  me[:rounds] = (me[:rounds] || 0) + 1
  (me[:seen] ||= []) << stages(b.battlers[0], STG4)
  if me[:rounds] == 2
    b.pbMegaEvolve(0)
    me[:after] = stages(b.battlers[0], STG4)
    me[:mega]  = b.battlers[0].mega?
  end
  nil
}
check("Lucario pays two turns (Sp. Atk -2: 115 beats its 110 Attack); Mega Evolving gives both back; then it pays no more",
      me[:seen] && me[:seen][0] == [0, 0, -1, 0] && me[:seen][1] == [0, 0, -2, 0] && me[:mega] && me[:after] == [0, 0, 0, 0] &&
      me[:seen][2] == [0, 0, 0, 0] && me_log.text.include?("The light of Mega Evolution pierced the eclipse"), me.inspect)
[[:WAILORD, :CLEARBODY, nil, "Clear Body stops it", [0, 0, 0, 0]],
 [:WAILORD, :CONTRARY, nil, "Contrary turns it into a raise (Attack +2 over two turns)", [2, 0, 0, 0]],
 [:PRIMEAPE, :DEFIANT, nil, "Defiant answers it every turn (Attack -1 then +2, twice)", [2, 0, 0, 0]],
 [:WAILORD, :ILLUMINATE, nil, "Illuminate is spared (a light of its own)", [0, 0, 0, 0]],
 [:WAILORD, :OBLIVIOUS, :BLACKGLASSES, "Black Glasses are spared (eclipse glasses)", [0, 0, 0, 0]]].each do |sp, ab, item, what, want|
  rows, lg = duel("Eclipse: the toll and #{ab}#{item ? " with #{item}" : ''}", striker(:MEW, [:TACKLE]), wall(sp, [:SPLASH], item, ability: ab),
                  [:TACKLE] * 2, [:SPLASH] * 2) { |b| [stages(b.battlers[1], STG4)] }
  got = rows.last && rows.last[2]
  extra = (ab == :ILLUMINATE) ? lg.text.include?("own light held the eclipse off") :
          (item ? lg.text.include?("let it look straight into the eclipse") : true)
  check(what, rows.size == 2 && got == want && extra, rows.map { |r| r[2] }.inspect)
end
# The old remedy: a sound move scares one stage back.
din = {}
[[:quiet, [:SPLASH, :SPLASH, :SPLASH]], [:loud, [:SPLASH, :SPLASH, :HYPERVOICE]]].each do |k, moves|
  rows, lg = duel("Eclipse: the pots and drums (#{k})", striker(:MEW, [:TACKLE]), wall(:MACHAMP, moves, nil, ability: :NOGUARD),
                  [:TACKLE] * 3, moves) { |b| [b.battlers[1].stages[:ATTACK]] }
  din[k] = [rows.map { |r| r[2] }, lg.text.include?("The din scared the black sun off")]
end
check("A sound move gives back one stage the toll took (Machamp: Attack -2 after three turns with Hyper Voice, -3 without)",
      din[:quiet] == [[-1, -2, -3], false] && din[:loud] == [[-1, -2, -2], true], din.inspect)
# Creatures of the dark pay nothing.
night = {}
[[:UMBREON, :SYNCHRONIZE], [:GENGAR, :CURSEDBODY], [:SABLEYE, :KEENEYE]].each do |sp, ab|
  rows, lg = duel("Eclipse: the toll and #{sp}", striker(:MEW, [:TACKLE]), wall(sp, [:SPLASH], nil, ability: ab), [:TACKLE] * 2, [:SPLASH] * 2) { |b|
    [stages(b.battlers[1], STG4)]
  }
  night[sp] = [rows.map { |r| r[2] }, lg.text.include?("belongs to the dark")]
end
check("Dark and Ghost types pay nothing, turn after turn (Umbreon, Gengar, Sableye)",
      night.values.all? { |r, said| r == [[0, 0, 0, 0], [0, 0, 0, 0]] && said }, night.inspect)
# Thales' truce: a round with no damaging move from either side.
tr = nil
trows, tr_log = duel("Eclipse: a truce", striker(:MEW, [:SPLASH]), wall(:MACHAMP, [:SPLASH], nil, ability: :NOGUARD),
                     [:SPLASH, :TACKLE], [:SPLASH, :SPLASH], at_start: proc { |b| b.battlers[1].hp = 1000; tr = b.battlers[1].totalhp }) { |b|
  [b.battlers[1].stages[:ATTACK], b.battlers[1].hp]
}
t = trows.map { |r| r[2, 2] }
check("A turn in which nobody strikes is a truce: no toll, and everyone heals 1/8 (Machamp Attack 0, 1000 -> #{1000 + tr.to_i / 8})",
      t[0] == [0, 1000 + tr.to_i / 8] && tr_log.text.include?("A truce held in the dark") && tr_log.text.include?("caught its breath"), t.inspect)
check("...and the next turn, with a Tackle thrown, the toll is back (Attack -1)", t[1] && t[1][0] == -1, t.inspect)

#-------------------------------------------------------------------------------
section("3. Creatures of the dark")
dk, = field_ratio(:MEW, :DARKPULSE, :WAILORD)
gh, = field_ratio(:MEW, :SHADOWBALL, :WAILORD)
check("Dark-type moves x1.3, Ghost-type moves x1.3", near(dk, 1.3) && near(gh, 1.3), [dk, gh].inspect)
hr, = field_ratio(:MEW, :FLAMETHROWER, :SNORLAX, item: :HEATROCK)
check("Heat Rock: the holder's Fire moves x1.2 on top of the sun (x1.8 in all)", near(hr, 1.8), hr)
da, = field_ratio(:MEW, :DARKPULSE, :WAILORD, ability: :DARKAURA)
check("Dark Aura x1.5 here (x4/3 elsewhere): x1.3 x 1.125 = x1.46 against the same Pokemon off the field", near(da, 1.4625), da)
fa, = field_ratio(:MEW, :DAZZLINGGLEAM, :WAILORD, ability: :FAIRYAURA)
check("Fairy Aura x1.1 here: x0.825 against the same Pokemon off the field", near(fa, 0.825), fa)
burn = {}
[[:ECLIPSE_FINALIS, :on], [:NONE, :off]].each do |fld, k|
  duel("#{k}: Lava Plume's burn", striker(:MEW, [:LAVAPLUME]), wall, [:LAVAPLUME], [:SPLASH], field: fld) { |b| burn[k] = b.battlers[1].status; nil }
end
check("Fire moves burn twice as often (Lava Plume 30% -> 60%: the middle roll burns on the field and not off it)",
      burn == { :on => :BURN, :off => :NONE }, burn.inspect)

#-------------------------------------------------------------------------------
section("4. Light in the dark")
acc = proc { |b| [b.battlers[1].stages[:ACCURACY]] }
dg_rows, dg_log = duel("Eclipse: Dazzling Gleam", striker(:MEW, [:DAZZLINGGLEAM]), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS),
                       [:DAZZLINGGLEAM], [:SPLASH], &acc)
dg_off, = duel("No field: Dazzling Gleam", striker(:MEW, [:DAZZLINGGLEAM]), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS),
               [:DAZZLINGGLEAM], [:SPLASH], field: :NONE, &acc)
check("A light move that lands blinds its target (accuracy -1), with the field's line; off the field it does not",
      dg_rows[0][2] == -1 && dg_off[0][2] == 0 && dg_log.text.include?("was blinding in the dark!"), [dg_rows[0][2], dg_off[0][2]].inspect)
fl_rows, = duel("Eclipse: Flash", striker(:MEW, [:FLASH]), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS), [:FLASH], [:SPLASH], &acc)
check("Flash: -2 in all (its own stage, and the dark's)", fl_rows[0][2] == -2, fl_rows[0][2])
fc_rows, = duel("Eclipse: Flash Cannon", striker(:MEW, [:FLASHCANNON]), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS),
                [:FLASHCANNON], [:SPLASH], &acc)
check("Flash Cannon blinds too", fc_rows[0][2] == -1, fc_rows[0][2])
pr_rows, = duel("Eclipse: Dazzling Gleam into Protect", striker(:MEW, [:DAZZLINGGLEAM]), wall(:WAILORD, [:PROTECT], nil, ability: :OBLIVIOUS),
                [:DAZZLINGGLEAM], [:PROTECT], &acc)
check("A light move that does not land (Protect) blinds nothing", pr_rows[0][1] == 0 && pr_rows[0][2] == 0, pr_rows[0].inspect)
[[:KEENEYE, nil, "Keen Eye"], [:OBLIVIOUS, :BLACKGLASSES, "Black Glasses"], [:CLEARBODY, nil, "Clear Body"]].each do |ab, item, what|
  rows, lg = duel("Eclipse: Dazzling Gleam into #{what}", striker(:MEW, [:DAZZLINGGLEAM]), wall(:WAILORD, [:SPLASH], item, ability: ab),
                  [:DAZZLINGGLEAM], [:SPLASH], &acc)
  check("#{what} keeps the eyes clear (no drop, no line)", rows[0][2] == 0 && !lg.text.include?("was blinding"), rows[0][2])
end
ps_rows, = duel("Eclipse: Psychic", striker(:MEW, [:PSYCHIC]), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS), [:PSYCHIC], [:SPLASH], &acc)
check("A move that is not a light move blinds nothing (Psychic)", ps_rows[0][2] == 0, ps_rows[0][2])

#-------------------------------------------------------------------------------
section("5. Moves")
bhe = {}
[[:ECLIPSE_FINALIS, :on], [:NONE, :off]].each do |fld, k|
  rows, = duel("#{k}: Black Hole Eclipse", striker(:MEW, [:DARKPULSE]), wall, [:DARKPULSE], [:SPLASH], field: fld, zmove: :BLACKHOLEECLIPSE)
  bhe[k] = rows[0][1]
end
check("Black Hole Eclipse x1.5 (and x1.3 as a Dark move: x1.95 in all)", near(ratio(bhe[:on], bhe[:off]), 1.95), bhe.inspect)
mg, = field_ratio(:MEW, :MOONGEISTBEAM, :WAILORD)
st, = field_ratio(:MEW, :SUNSTEELSTRIKE, :WAILORD)
check("Moongeist Beam x1.5 (and x1.3 as a Ghost move: x1.95); Sunsteel Strike x1.5", near(mg, 1.95) && near(st, 1.5), [mg, st].inspect)
sb_on,  sb_log = duel("Eclipse: Solar Beam", striker(:MEW, [:SOLARBEAM]), wall(:SNORLAX), [:SOLARBEAM], [:SPLASH] * 2)
sb_off, = duel("No field: Solar Beam", striker(:MEW, [:SOLARBEAM]), wall(:SNORLAX), [:SOLARBEAM], [:SPLASH] * 2, field: :NONE)
check("Solar Beam fires at once in the black sun, at half power (x0.5 of the charged beam off the field)",
      sb_on[0][1] > 0 && sb_off[0][1] == 0 && near(ratio(sb_on[0][1], sb_off[1][1]), 0.5) &&
      sb_log.text.include?("but almost no light"), [sb_on.map { |r| r[1] }, sb_off.map { |r| r[1] }].inspect)
pf_on,  pf_log = duel("Eclipse: Phantom Force", striker(:MEW, [:PHANTOMFORCE]), wall, [:PHANTOMFORCE], [:SPLASH] * 2)
pf_off, = duel("No field: Phantom Force", striker(:MEW, [:PHANTOMFORCE]), wall, [:PHANTOMFORCE], [:SPLASH] * 2, field: :NONE)
check("Phantom Force strikes in the first round (x1.3 as a Ghost move); off the field it strikes in the second",
      pf_on[0][1] > 0 && pf_off[0][1] == 0 && near(ratio(pf_on[0][1], pf_off[1][1]), 1.3) &&
      pf_log.text.include?("The darkness hid"), [pf_on.map { |r| r[1] }, pf_off.map { |r| r[1] }].inspect)
wow = {}
[[:ECLIPSE_FINALIS, :on], [:NONE, :off]].each do |fld, k|
  duel("#{k}: Will-O-Wisp into +6 evasion", striker(:MEW, [:WILLOWISP]), wall, [:WILLOWISP], [:SPLASH], field: fld,
       at_start: proc { |b| b.battlers[1].stages[:EVASION] = 6 }) { |b| wow[k] = b.battlers[1].status; nil }
end
check("Will-O-Wisp never misses (into +6 evasion: burns on the field, misses off it)", wow == { :on => :BURN, :off => :NONE }, wow.inspect)
heals = {}
[[:MORNINGSUN, :ECLIPSE_FINALIS, nil], [:SYNTHESIS, :ECLIPSE_FINALIS, nil], [:MOONLIGHT, :ECLIPSE_FINALIS, nil],
 [:MORNINGSUN, :NONE, nil], [:MORNINGSUN, :ECLIPSE_FINALIS, :UTILITYUMBRELLA]].each do |mv, fld, item|
  got = nil
  # The wall throws a Dream Eater (a damaging move that fails on a waking target): no truce heals the healer.
  duel("#{fld} #{mv} #{item}", striker(:MEW, [mv], item), wall(:WAILORD, [:DREAMEATER]), [mv], [:DREAMEATER], field: fld,
       at_start: proc { |b| b.battlers[0].hp = 1 }) { |b| got ||= b.battlers[0].hp - 1; nil }
  heals[[mv, fld, item]] = got
end
check("Morning Sun, Synthesis and Moonlight restore a quarter (60,000 HP: 15,000); half off the field; half under an umbrella",
      heals[[:MORNINGSUN, :ECLIPSE_FINALIS, nil]] == 15_000 && heals[[:SYNTHESIS, :ECLIPSE_FINALIS, nil]] == 15_000 &&
      heals[[:MOONLIGHT, :ECLIPSE_FINALIS, nil]] == 15_000 && heals[[:MORNINGSUN, :NONE, nil]] == 30_000 &&
      heals[[:MORNINGSUN, :ECLIPSE_FINALIS, :UTILITYUMBRELLA]] == 30_000, heals.values.inspect)
gr = {}
[[:ECLIPSE_FINALIS, :on, nil], [:NONE, :sun, :Sun]].each do |fld, k, wx|
  duel("#{k}: Growth", striker(:MEW, [:GROWTH]), wall, [:GROWTH], [:SPLASH], field: fld,
       at_start: proc { |b| (b.field.weather = wx; b.field.weatherDuration = -1) if wx }) { |b|
    gr[k] = [b.battlers[0].stages[:ATTACK], b.battlers[0].stages[:SPECIAL_ATTACK]]
    nil
  }
end
check("Growth raises Attack and Sp. Atk by one stage here (two in an ordinary sun)", gr == { :on => [1, 1], :sun => [2, 2] }, gr.inspect)

#-------------------------------------------------------------------------------
section("6. Abilities")
ff = nil
_, ff_log = duel("Eclipse: Flash Fire", striker(:MEW, [:SPLASH]), wall(:HOUNDOOM, [:SPLASH], nil, ability: :FLASHFIRE), [:SPLASH], [:SPLASH],
                 at_start: proc { |b| ff = b.battlers[1].effects[PBEffects::FlashFire] })
check("Flash Fire is lit by the corona on entry", ff == true && ff_log.text.include?("The corona's heat lit"), ff.inspect)
rt = nil
duel("Eclipse: Rattled", striker(:MEW, [:SPLASH]), wall(:SUDOWOODO, [:SPLASH], nil, ability: :RATTLED), [:SPLASH], [:SPLASH],
     at_start: proc { |b| rt = b.battlers[1].stages[:SPEED] })
check("Rattled raises Speed on entry", rt == 1, rt)
neg = {}
[[:VENUSAUR, :CHLOROPHYLL], [:LEAFEON, :LEAFGUARD], [:CHERRIM, :FLOWERGIFT], [:RAYQUAZA, :AIRLOCK]].each do |sp, ab|
  duel("Eclipse: #{ab}", striker(:MEW, [:SPLASH]), wall(sp, [:SPLASH], nil, ability: ab), [:SPLASH], [:SPLASH],
       at_start: proc { |b| neg[ab] = b.battlers[1].abilityActive? })
end
check("Chlorophyll, Leaf Guard, Flower Gift and Air Lock do nothing here", neg.values.none?, neg.inspect)
lg = nil
duel("Eclipse: Will-O-Wisp into Leaf Guard", striker(:MEW, [:WILLOWISP]), wall(:LEAFEON, [:SPLASH], nil, ability: :LEAFGUARD),
     [:WILLOWISP], [:SPLASH]) { |b| lg = b.battlers[1].status; nil }
check("...so a Leaf Guard Pokemon can be burned in the sun", lg == :BURN, lg.inspect)

#-------------------------------------------------------------------------------
section("7. The corona")
sd = nil
sd_rows, = duel("Eclipse: Magical Seed", striker(:MEW, [:DAZZLINGGLEAM]), wall(:WAILORD, [:SPLASH], :MAGICALSEED, ability: :OBLIVIOUS),
                [:DAZZLINGGLEAM, :SPLASH], [:SPLASH, :SPLASH],
                at_start: proc { |b| sd = [stages(b.battlers[1], STG4), FieldEffects::Eclipse.warded?(b, b.battlers[1])] }) { |b|
  [stages(b.battlers[1], STG4 + [:ACCURACY])]
}
check("Magical Seed: +1 Sp. Def and a corona on entry; in it, Wailord pays no toll turn after turn",
      sd && sd[0] == [0, 0, 0, 1] && sd[1] == true && sd_rows.size == 2 && sd_rows.all? { |r| r[2][0, 4] == [0, 0, 0, 1] },
      [sd, sd_rows.map { |r| r[2] }].inspect)
check("...and keeps its eyes clear (Dazzling Gleam: accuracy 0)", sd_rows[0] && sd_rows[0][2][4] == 0, sd_rows.map { |r| r[2] }.inspect)
wd = []
_, wd_log = duel("Eclipse: the Gauntlet's corona", striker(:MEW, [:TACKLE]), wall(:MACHAMP, [:SPLASH], nil, ability: :NOGUARD),
                 [:TACKLE] * 3, [:SPLASH] * 3) { |b|
  wd << b.battlers[1].stages[:ATTACK]
  if wd.size == 2
    FieldEffects::Eclipse.ward(b, b.battlers[1])
    wd << b.battlers[1].stages[:ATTACK]
  end
  nil
}
check("FieldEffects::Eclipse.ward (Kestrel's Gauntlet) gives back all the toll took (-2 -> 0) and stops it",
      wd == [-1, -2, 0, 0] && wd_log.text.include?("gave back what the eclipse took"), wd.inspect)

#-------------------------------------------------------------------------------
section("8. Nature and history")
web = nil
_, web_log = duel("Eclipse: Sticky Web", striker(:MEW, [:STICKYWEB]), wall, [:STICKYWEB], [:SPLASH]) { |b|
  web = b.sides[1].effects[PBEffects::StickyWeb]; nil
}
check("Sticky Web fails: the spiders take their webs down in the dark", web == false && web_log.text.include?("The web would not hold"), web.inspect)
fell = nil
_, fell_log = duel("Eclipse: webs already laid", striker(:MEW, [:SPLASH]), wall, [:SPLASH, :SPLASH], [:SPLASH, :SPLASH], field: :NONE,
                   at_start: proc { |b| b.sides[0].effects[PBEffects::StickyWeb] = true }) { |b|
  if fell.nil?
    b.change_field(:ECLIPSE_FINALIS)
    fell = b.sides[0].effects[PBEffects::StickyWeb]
  end
  nil
}
check("...and webs already laid fall when the field appears", fell == false &&
      fell_log.text.include?("the spiders took down the sticky web around your team"), fell.inspect)
roost = {}
[[:on, :ECLIPSE_FINALIS], [:off, :NONE]].each do |k, f|
  rows, lg = duel("Roost (#{k})", striker(:MEW, [:ROOST]), wall(:WAILORD, [:DREAMEATER]), [:ROOST], [:DREAMEATER], field: f,
                  at_start: proc { |b| b.battlers[0].hp = 1 }) { |b| [b.battlers[0].hp - 1, b.battlers[0].totalhp] }
  roost[k] = [rows[0] && rows[0][2], rows[0] && rows[0][3], lg.text.include?("settled in to roost")]
end
check("Roost heals two thirds (the birds go to roost at totality)",
      roost[:on][0] == (roost[:on][1] * 2 / 3.0).round && roost[:off][0] == (roost[:off][1] / 2.0).round && roost[:on][2], roost.inspect)
tw = {}
[[:on, :ECLIPSE_FINALIS], [:off, :NONE]].each do |k, f|
  rows, lg = duel("Tailwind (#{k})", striker(:MEW, [:TAILWIND]), wall, [:TAILWIND], [:SPLASH], field: f) { |b|
    [b.sides[0].effects[PBEffects::Tailwind]]
  }
  tw[k] = [rows[0] && rows[0][2], lg.text.include?("eclipse wind is already dying down")]
end
check("Tailwind blows for two turns, not four (one turn left after the turn it is used; 3 elsewhere)",
      tw[:on] == [1, true] && tw[:off] == [3, false], tw.inspect)
fz = {}
[[:on, :ECLIPSE_FINALIS], [:sunny, :NONE]].each do |k, f|
  duel("Freezing (#{k})", striker(:MEW, [:SPLASH]), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS), [:SPLASH], [:SPLASH], field: f,
       at_start: proc { |b|
         (b.field.weather = :Sun; b.field.weatherDuration = 5) if f == :NONE
         fz[k] = [b.pbWeather, b.battlers[1].pbCanFreeze?(b.battlers[0], false)]
       })
end
check("The cold: a Pokemon can be frozen under the black sun (and not in ordinary sun)",
      fz[:on] == [:Sun, true] && fz[:sunny] == [:Sun, false], fz.inspect)
bent = {}
[[:on, :ECLIPSE_FINALIS], [:off, :NONE]].each do |k, f|
  rows, = duel("Flash Cannon into +6 evasion (#{k})", striker(:MEW, [:FLASHCANNON]), wall, [:FLASHCANNON], [:SPLASH], field: f,
               at_start: proc { |b| b.battlers[1].stages[:EVASION] = 6 })
  bent[k] = rows[0] && rows[0][1]
end
check("Light moves never miss: the sun bends light (Flash Cannon into +6 evasion hits; misses on no field)",
      bent[:on].to_i > 0 && bent[:off] == 0, bent.inspect)
bite, bite_log = field_ratio(:RATICATE, :HYPERFANG, :WAILORD)
check("Biting moves x1.2, the beast that eats the sun (Hyper Fang: #{bite})", near(bite, 1.2) &&
      bite_log.text.include?("bit down like the beast that eats the sun"), bite.to_s)
tg = nil
tg_log = double_round("Eclipse: Tail Glow", [striker(:VOLBEAT, [:TAILGLOW]), wall], [wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS),
                      wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS)], :TAILGLOW, nil) { |b|
  tg = [b.battlers[1].stages[:ACCURACY], b.battlers[3].stages[:ACCURACY], b.battlers[0].stages[:SPECIAL_ATTACK]]
}
check("Tail Glow flashes like a firefly and blinds every foe (accuracy -1, -1; Sp. Atk +3)",
      tg == [-1, -1, 3] && tg_log.text.include?("flashed like a firefly"), tg.inspect)

#-------------------------------------------------------------------------------
section("9. The AI")
ai_scores = {}
ai_err = nil
probe = proc { |b|
  begin
    hook = FieldEffects.hooks(b, :ai_score).first
    ai   = b.instance_variable_get(:@battleAI)
    ai.set_up(1)
    ai.trainer.instance_variable_set(:@skill, 100)   # the test trainer is a Youngster; the hints are for skilled AI
    ai.instance_variable_set(:@target, ai.instance_variable_get(:@battlers)[0])
    user = ai.user
    (user.battler.moves + [:RAINDANCE, :GROWTH, :SURF, :PHANTOMFORCE].map { |x| Battle::Move.from_pokemon_move(b, Pokemon::Move.new(x)) }).each do |m|
      ai.move.set_up(m)
      ai_scores[m.id] = hook.call(100, ai.move, user, ai, b)
    end
  rescue StandardError => e
    ai_err = "#{e.class}: #{e.message} #{e.backtrace.first(2).join(' ')}"
  end
}
duel("Eclipse: what the AI thinks of its moves", striker(:MEW, [:SPLASH], nil, ability: :SYNCHRONIZE),
     wall(:WAILORD, [:SUNNYDAY, :MORNINGSUN, :DAZZLINGGLEAM, :TACKLE]), [:SPLASH], [:TACKLE], at_start: probe)
check("The probe ran", ai_err.nil? && ai_scores.length == 8, ai_err || ai_scores.inspect)
if ai_err.nil?
  check("Weather moves are written off (Sunny Day and Rain Dance 20)", ai_scores[:SUNNYDAY] == 20 && ai_scores[:RAINDANCE] == 20, ai_scores.inspect)
  check("Healing by daylight is marked down (Morning Sun 80), Growth a little (90)", ai_scores[:MORNINGSUN] == 80 && ai_scores[:GROWTH] == 90, ai_scores.inspect)
  check("A light move that will blind the target is marked up (Dazzling Gleam 110)", ai_scores[:DAZZLINGGLEAM] == 110, ai_scores.inspect)
  check("Phantom Force is marked up (115); other attacks are left alone (Surf, Tackle 100)",
        ai_scores[:PHANTOMFORCE] == 115 && ai_scores[:SURF] == 100 && ai_scores[:TACKLE] == 100, ai_scores.inspect)
end
teams = [
  [[:ABSOL, [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :SWORDSDANCE]], [:SCIZOR, [:BULLETPUNCH, :XSCISSOR, :SWORDSDANCE, :ROOST]],
   [:SALAMENCE, [:DRAGONCLAW, :EARTHQUAKE, :DRAGONDANCE, :FIREBLAST]], [:AEGISLASH, [:KINGSSHIELD, :SACREDSWORD, :SHADOWSNEAK, :IRONHEAD]],
   [:GALLADE, [:SACREDSWORD, :PSYCHOCUT, :LEAFBLADE, :PROTECT]], [:MAWILE, [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :FIREFANG]]],
  [[:GARCHOMP, [:EARTHQUAKE, :DRAGONCLAW, :SWORDSDANCE, :STONEEDGE]], [:METAGROSS, [:METEORMASH, :ZENHEADBUTT, :EARTHQUAKE, :PROTECT]],
   [:GYARADOS, [:WATERFALL, :DRAGONDANCE, :ICEFANG, :EARTHQUAKE]], [:GENGAR, [:SHADOWBALL, :SLUDGEBOMB, :PROTECT, :NASTYPLOT]],
   [:TYRANITAR, [:CRUNCH, :STONEEDGE, :DRAGONDANCE, :EARTHQUAKE]], [:TOGEKISS, [:AIRSLASH, :DAZZLINGGLEAM, :NASTYPLOT, :MORNINGSUN]]]
]
[7, 21, 88].each do |seed|
  fresh
  $player.party = teams[1].map { |sp, mv| mk(sp, 100, mv) }
  log = Harness.run_battle("Eclipse: AI vs AI six on six (seed #{seed})", :seed => seed) do
    setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS)
    TrainerBattle.start_core(foe_trainer(teams[0].map { |sp, mv| mk(sp, 100, mv, sp == :ABSOL ? :MAGICALSEED : nil) }))
  end
  TRANSCRIPT << "" << log.text
  tolls = log.text.scan("fell!").length
  check("AI vs AI six on six, seed #{seed}: ends with no engine error, the sun up throughout (#{log.turns} rounds)",
        log.errors.empty? && log.turns > 3 && !log.text.include?("The sunlight faded.") &&
        log.text.scan("The sunlight is strong.").length >= log.turns - 1,
        log.errors.map { |e| "#{e[:class]}: #{e[:message]}" }.first(2).inspect)
end

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Eclipse Finalis - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_eclipse_finalis.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
