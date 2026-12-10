#===============================================================================
# Prismfall Field Effects - headless test of :ECLIPSE_FINALIS (Eclipse Finalis).
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_eclipse_finalis.rb
# Exercises every mechanic through the real Essentials v21.1 battle engine:
#   1. Damage boosts vs no field: Slicing/blade moves x1.5 (Sacred Sword, Night Slash,
#      Shadow Claw, Iron Head), Prism/aura focus x1.25 (Psychic, Focus Blast, Fire Blast),
#      Dark/Steel/Ghost non-blade x1.3 (Crunch, Bullet Punch, Shadow Ball),
#      Dragon non-blade x1.25 (Dragon Claw), untouched move x1.0 (Tackle).
#   2. Crit boost (+1 stage on slicing/blade moves).
#   3. Fairy neutrality vs Dark & Dragon when Rain is absent, lifted under Rain + Water x1.3.
#   4. Knockout Surge (+1 Attack for physical KO, +1 Sp. Atk for special KO).
#   5. Bloodied Edge (Recover loses 1/4 max HP when no Rain; safe under Rain) &
#      King's Shield royal steel heal (+1/8 max HP).
#   6. On-entry Focus Energy for Stance Change / Sharpness / Super Luck / Justified,
#      plus Magical Seed (+1 Sp. Def, +1 Speed, Focus Energy).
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

def hits(title, field, moves, wall: :WAILORD, weather: nil, ability: nil, attacker: :MEW)
  fresh
  mon = god(mk(attacker, 100, [moves.first], nil, ability: ability))
  $player.party = [mon]
  rows = []
  log = run(title, staged(rows, queue(*moves)) { |b| [b.battlers[1].hp] }) do
    setBattleRule("canLose"); setBattleRule("field", field)
    setBattleRule("weather", weather) if weather
    TrainerBattle.start_core(foe_trainer([god(mk(wall, 50, [:SPLASH]), :speed => 1)]))
  end
  hp = [60_000] + rows.map { |r| r[0] }
  [hp.each_cons(2).map { |a, b| a - b }, log]
end

def ratio(a, b); (b && b > 0 && a) ? (a.to_f / b) : 0; end
def near(x, want); (x - want).abs < 0.03; end

#-------------------------------------------------------------------------------
section("1. Damage boosts on :ECLIPSE_FINALIS vs no field")
list = [:SACREDSWORD, :NIGHTSLASH, :SHADOWCLAW, :IRONHEAD,
        :PSYCHIC, :FOCUSBLAST, :FIREBLAST,
        :CRUNCH, :BULLETPUNCH, :SHADOWBALL,
        :DRAGONCLAW, :TACKLE]
ec, log_ec = hits("Eclipse Finalis: 12 moves into Wailord", :ECLIPSE_FINALIS, list)
no, _      = hits("No field: 12 moves into Wailord", :NONE, list)
r = list.each_with_index.map { |m, i| [m, ratio(ec[i], no[i]).round(3)] }.to_h

check("Slicing/blade moves x1.5 (Sacred Sword, Night Slash, Shadow Claw, Iron Head)",
      [:SACREDSWORD, :NIGHTSLASH, :SHADOWCLAW, :IRONHEAD].all? { |m| near(r[m], 1.5) },
      [:SACREDSWORD, :NIGHTSLASH, :SHADOWCLAW, :IRONHEAD].map { |m| [m, r[m]] }.inspect)
check("Prism/aura focus x1.25 (Psychic, Focus Blast, Fire Blast)",
      [:PSYCHIC, :FOCUSBLAST, :FIREBLAST].all? { |m| near(r[m], 1.25) },
      [:PSYCHIC, :FOCUSBLAST, :FIREBLAST].map { |m| [m, r[m]] }.inspect)
check("Dark/Steel/Ghost non-blade x1.3 (Crunch, Bullet Punch, Shadow Ball)",
      [:CRUNCH, :BULLETPUNCH, :SHADOWBALL].all? { |m| near(r[m], 1.3) },
      [:CRUNCH, :BULLETPUNCH, :SHADOWBALL].map { |m| [m, r[m]] }.inspect)
check("Dragon non-blade x1.25 (Dragon Claw)", near(r[:DRAGONCLAW], 1.25), r[:DRAGONCLAW])
check("Untouched Normal move x1.0 (Tackle)", near(r[:TACKLE], 1.0), r[:TACKLE])
check("Field intro & flavor messages fire",
      log_ec.text.include?("Eclipse Finalis closes around the battlefield") &&
      log_ec.text.include?("drank the eclipse light!"), "")

#-------------------------------------------------------------------------------
section("2. Crit-stage bonus on slicing/blade moves")
fresh
$player.party = [god(mk(:MEW, 100, [:NIGHTSLASH], :SCOPELENS))]
crit_got = nil
crit_log = run("Eclipse Finalis: crit stage + guaranteed Scope Lens Night Slash crit", staged([], queue(:NIGHTSLASH)) { |b|
  me = b.battlers[0]
  mv = Battle::Move.from_pokemon_move(b, Pokemon::Move.new(:SACREDSWORD))
  crit_got = FieldEffects.crit_change(b, me, b.battlers[1], mv, :FIGHTING)
  nil
}) do
  setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS)
  TrainerBattle.start_core(foe_trainer([god(mk(:WAILORD, 50, [:SPLASH]), :speed => 1)]))
end
check("Sacred Sword gains +1 critical-hit stage on :ECLIPSE_FINALIS", crit_got && crit_got[0] == 1, crit_got.inspect)
check("Scope Lens (+1) + Night Slash (+1) + Eclipse Finalis (+1) lands guaranteed Stage-3 crit",
      crit_log.text.include?("A critical hit!"), "")

#-------------------------------------------------------------------------------
section("3. Fairy neutrality vs Dark & Dragon + Rain counterplay")
fd_ec, _ = hits("Eclipse: Moonblast vs Umbreon (Dark)", :ECLIPSE_FINALIS, [:MOONBLAST], wall: :UMBREON)
fd_no, _ = hits("No field: Moonblast vs Umbreon (Dark)", :NONE, [:MOONBLAST], wall: :UMBREON)
check("Fairy deals neutral (0.5x vs normal 2.0x SE) to Dark without Rain",
      near(ratio(fd_ec[0], fd_no[0]), 0.5), ratio(fd_ec[0], fd_no[0]).round(3))

fdr_ec, _ = hits("Eclipse: Moonblast vs Dratini (Dragon)", :ECLIPSE_FINALIS, [:MOONBLAST], wall: :DRATINI)
fdr_no, _ = hits("No field: Moonblast vs Dratini (Dragon)", :NONE, [:MOONBLAST], wall: :DRATINI)
check("Fairy deals neutral (0.5x vs normal 2.0x SE) to Dragon without Rain",
      near(ratio(fdr_ec[0], fdr_no[0]), 0.5), ratio(fdr_ec[0], fdr_no[0]).round(3))

rain_ec, _ = hits("Eclipse+Rain: Moonblast & Surf vs Umbreon", :ECLIPSE_FINALIS, [:MOONBLAST, :SURF], wall: :UMBREON, weather: :Rain)
rain_no, _ = hits("No field+Rain: Moonblast & Surf vs Umbreon", :NONE, [:MOONBLAST, :SURF], wall: :UMBREON, weather: :Rain)
check("Under Rain, Fairy regains full SE damage vs Dark (1.0x vs no-field)",
      near(ratio(rain_ec[0], rain_no[0]), 1.0), ratio(rain_ec[0], rain_no[0]).round(3))
check("Under Rain, Water gains x1.3 on top of Rain",
      near(ratio(rain_ec[1], rain_no[1]), 1.3), ratio(rain_ec[1], rain_no[1]).round(3))

#-------------------------------------------------------------------------------
section("4. Knockout Surge (+1 higher offensive stat on KO)")
fresh
phys = god(mk(:GALLADE, 100, [:SACREDSWORD]))
$player.party = [phys]
ko_rows = []
ko_log = run("Eclipse: Physical KO boosts Attack", staged(ko_rows, queue(:SACREDSWORD, :SPLASH)) { |b|
  [b.battlers[0].stages[:ATTACK], b.battlers[0].stages[:SPECIAL_ATTACK]]
}) do
  setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS)
  TrainerBattle.start_core(foe_trainer([mk(:MAGIKARP, 5, [:SPLASH]), god(mk(:WAILORD, 50, [:SPLASH]), :speed => 1)]))
end
check("Physical attacker (Gallade) gains +1 Attack on KO",
      ko_rows[0] == [1, 0] && ko_log.text.include?("Eclipse Finalis answered the knockout"), ko_rows.inspect)

fresh
spec = god(mk(:ALAKAZAM, 100, [:PSYCHIC]))
$player.party = [spec]
sp_rows = []
run("Eclipse: Special KO boosts Sp. Atk", staged(sp_rows, queue(:PSYCHIC, :SPLASH)) { |b|
  [b.battlers[0].stages[:ATTACK], b.battlers[0].stages[:SPECIAL_ATTACK]]
}) do
  setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS)
  TrainerBattle.start_core(foe_trainer([mk(:MAGIKARP, 5, [:SPLASH]), god(mk(:WAILORD, 50, [:SPLASH]), :speed => 1)]))
end
check("Special attacker (Alakazam) gains +1 Sp. Atk on KO", sp_rows[0] == [0, 1], sp_rows.inspect)

#-------------------------------------------------------------------------------
section("5. Bloodied Edge (healing recoil) & King's Shield royal heal")
fresh
healer = god(mk(:MEW, 100, [:RECOVER]), hp: 40_000)
healer.instance_variable_set(:@hp, 20_000)
$player.party = [healer]
h_rows = []
h_log = run("Eclipse: Recover suffers Bloodied Edge (-1/4 max HP)", staged(h_rows, queue(:RECOVER)) { |b| [b.battlers[0].hp] }) do
  setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS)
  TrainerBattle.start_core(foe_trainer([god(mk(:WAILORD, 50, [:SPLASH]), :speed => 1)]))
end
# 20,000 + 20,000 (50% Recover) - 10,000 (25% Bloodied Edge) = 30,000
check("Recover heals net +25% (20,000 -> 30,000) due to Bloodied Edge",
      h_rows[0] == [30_000] && h_log.text.include?("drained"), h_rows.inspect)

fresh
healer_r = god(mk(:MEW, 100, [:RECOVER]), hp: 40_000)
healer_r.instance_variable_set(:@hp, 20_000)
$player.party = [healer_r]
hr_rows = []
run("Eclipse+Rain: Recover lifts Bloodied Edge", staged(hr_rows, queue(:RECOVER)) { |b| [b.battlers[0].hp] }) do
  setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS); setBattleRule("weather", :Rain)
  TrainerBattle.start_core(foe_trainer([god(mk(:WAILORD, 50, [:SPLASH]), :speed => 1)]))
end
check("Under Rain, Recover heals full +50% (20,000 -> 40,000)", hr_rows[0] == [40_000], hr_rows.inspect)

fresh
aegi = god(mk(:AEGISLASH, 100, [:KINGSSHIELD], nil, ability: :STANCECHANGE), hp: 40_000)
aegi.instance_variable_set(:@hp, 20_000)
$player.party = [aegi]
ks_rows = []
ks_log = run("Eclipse: King's Shield heals 1/8 HP + Stance Change Focus Energy", staged(ks_rows, queue(:KINGSSHIELD)) { |b|
  me = b.battlers[0]
  [me.hp, me.effects[PBEffects::FocusEnergy]]
}) do
  setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS)
  TrainerBattle.start_core(foe_trainer([god(mk(:WAILORD, 50, [:SPLASH]), :speed => 1)]))
end
check("King's Shield restores 1/8 max HP (20,000 -> 25,000)",
      ks_rows[0] && ks_rows[0][0] == 25_000 && ks_log.text.include?("golden shield drank in the eclipse"), ks_rows.inspect)
check("Stance Change gains Focus Energy on entry", ks_rows[0] && ks_rows[0][1].to_i >= 2, ks_rows.inspect)

#-------------------------------------------------------------------------------
section("6. Entry abilities & Magical Seed")
fresh
$player.party = [god(mk(:ABSOL, 100, [:SPLASH], :MAGICALSEED, ability: :SUPERLUCK))]
seed_rows = []
run("Eclipse: Super Luck + Magical Seed", staged(seed_rows, queue(:SPLASH)) { |b|
  me = b.battlers[0]
  [me.stages[:SPECIAL_DEFENSE], me.stages[:SPEED], me.effects[PBEffects::FocusEnergy], me.item_id]
}) do
  setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS)
  TrainerBattle.start_core(foe_trainer([god(mk(:WAILORD, 50, [:SPLASH]), :speed => 1)]))
end
check("Magical Seed consumes for +1 SpD, +1 Spe, Focus Energy",
      seed_rows[0] && seed_rows[0][0] == 1 && seed_rows[0][1] == 1 && seed_rows[0][2].to_i >= 2 && seed_rows[0][3].nil?,
      seed_rows.inspect)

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
