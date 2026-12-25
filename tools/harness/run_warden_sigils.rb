#===============================================================================
# Prismfall Bosses - headless test of the Warden sigils (104_Boss_HardWardens.rb, 2026-12-11)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_warden_sigils.rb
# On Hard every Warden's ace is a 2-bar boss whose break does that Warden's own thing; Brann (locked) keeps the
# generic resolve. Since 2026-12-21 the sigil aces are Standard's too from Gym 5 on (Act I's Tamsin, Marisol and Rook
# stay Hard-only; their Standard last stand keeps its effect); Casual has none. Three gym fights are played through
# on Hard (the player's Mewtwo knocks out the team, then breaks the ace's bar) and the rest are checked as data.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

OUT = ENV["PRISM_OUT"]
FileUtils.mkdir_p(OUT) if OUT && !OUT.empty?
TRANSCRIPT = []
RESULTS = []
B = Prismfall::Bosses
S = Prismfall::Bosses::Sigils

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def section(title)
  RESULTS << [title, nil, ""]
  puts "", "== #{title}"
end

section("1. Every Warden has a sigil on Hard; Brann keeps the old resolve")
names = S::WARDENS.map { |w| w[1] }
check("16 Wardens with a sigil here, Brann (locked) and Dorian (his Matinee carries it) not among them",
      names.size == 16 && !names.include?("Brann") && !names.include?("Dorian"), names.inspect)
missing = S::WARDENS.reject { |_t, n, _l, _e| B.exists?(S.boss_id(n)) && B.trainer_rules["HARD_#{n.upcase}".to_sym] }
check("each sigil is a registered boss with a Hard rule", missing.empty?, missing.map { |w| w[1] }.inspect)
brann = B.trainer_rules[:HARD_BRANN]
check("Brann's rule is unchanged (WARDEN_ACE_2BAR, Hard, v0/v100)", brann && brann[:boss] == :WARDEN_ACE_2BAR && brann[:versions] == [0, 100], brann.inspect)
tr = Struct.new(:trainer_type, :name)
Prismfall.set_difficulty(:STANDARD)
std = S::WARDENS.select { |t, n, _l, _e| r = B.trainer_rules["HARD_#{n.upcase}".to_sym]; r[:condition].call(tr.new(t, n)) }
want = S::WARDENS.map { |w| w[1] } - S::ACT1_WARDENS
check("on Standard the sigil applies from Gym 5 on, not to Act I's Tamsin, Marisol and Rook (#{want.size})",
      std.map { |w| w[1] } == want, std.map { |w| w[1] }.inspect)
Prismfall.set_difficulty(:CASUAL)
cas = S::WARDENS.select { |t, n, _l, _e| r = B.trainer_rules["HARD_#{n.upcase}".to_sym]; r[:condition].call(tr.new(t, n)) }
check("on Casual no sigil applies", cas.empty?, cas.map { |w| w[1] }.inspect)
juno = B.trainer_rules[:HARD_JUNO]
check("Juno's rule names her gym team (versions 30-32, Hard 130-132)", juno && juno[:versions] == [30, 31, 32, 130, 131, 132], juno && juno[:versions].inspect)

section("2. Played through on Hard")
def mewtwo
  p = Pokemon.new(:MEWTWO, 100)
  p.moves = [:PSYSTRIKE, :THUNDERBOLT, :ICEBEAM, :SURF].map { |m| Pokemon::Move.new(m) }
  p.calc_stats
  p.instance_variable_set(:@totalhp, 60_000)
  p.instance_variable_set(:@hp, 60_000)
  p
end

def gym(type, name, move = :PSYSTRIKE, difficulty: :HARD, version: 0, badges: 18, &snap)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(difficulty)
  Prismfall.state.level_cap_override = 100 if Prismfall.state.respond_to?(:level_cap_override=)
  $player.party = [mewtwo]
  $player.badges = Array.new(18) { |i| i < badges }
  rows = []
  turns = 0
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| 0 }
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      next @battle.pbRegisterMove(idx, b.moves.index { |m| m && m.damagingMove? } || 0, false) if !@battle.pbOwnedByPlayer?(idx)
      foe = @battle.battlers[1]
      st = B.state_for(foe)
      rows << [st && st.bars_left, snap.call(@battle, foe, b)]
      turns += 1
      if turns > 30
        @battle.decision = 3
        next
      end
      b.moves.each { |m| m.pp = m.total_pp if m }
      # the move that hits this foe hardest (no immunities, no absorbing abilities)
      best = (0...b.moves.length).max_by do |i|
        m = b.moves[i]
        t = m.pbCalcType(b)
        tm = m.pbCalcTypeMod(t, b, foe)
        tm = 0 if (t == :ELECTRIC && foe.hasActiveAbility?([:STORMDRAIN, :LIGHTNINGROD, :VOLTABSORB, :MOTORDRIVE])) ||
                  (t == :WATER && foe.hasActiveAbility?([:STORMDRAIN, :WATERABSORB, :DRYSKIN]))
        tm
      end
      @battle.pbRegisterMove(idx, best, false)
    end
  end
  log = Harness.run_battle("#{name} v#{version} (#{difficulty})", :seed => 7, :setup => setup) do
    setBattleRule("canLose")
    TrainerBattle.start(type, name, version)
  end
  TRANSCRIPT << "" << log.text
  log.errors.each { |e| check("no engine error vs #{name}", false, "#{e[:class]}: #{e[:message]} #{e[:backtrace].first(3).join(' ')}") }
  broke = rows.index { |r| r[0] == 1 }
  [broke ? rows[broke] : nil, log, rows]
end

r, log, rows = gym(:LEADER_CORVIN, "Corvin") { |_bt, _f, me| me.pbOwnSide.effects[PBEffects::ToxicSpikes] }
check("Corvin's ace: the mire churns - two layers of Toxic Spikes", r && r[1] == 2 && log.text.include?("churns the mire"), rows.last(3).inspect)
r, log, rows = gym(:LEADER_BASTIAN, "Bastian") { |_bt, _f, me| me.pbOwnSide.effects[PBEffects::StealthRock] }
check("Bastian's ace: crystal shards - Stealth Rock on the player's side", r && r[1] == true && log.text.include?("crystal from the cavern roof"), rows.last(3).inspect)
r, log, rows = gym(:LEADER_SAHAR, "Sahar") { |bt, _f, _m| bt.pbWeather }
check("Sahar's ace: the dunes come up - a sandstorm", r && r[1] == :Sandstorm && log.text.include?("dunes up off the floor"), rows.last(3).inspect)

section("3. Standard: a Warden's last stand")
r, log, rows = gym(:LEADER_MARISOL, "Marisol", difficulty: :STANDARD) { |bt, _f, _m| bt.pbWeather }
check("Marisol on Standard: her last Pokemon gets her line, and the rain",
      log.text.include?("Union rule") && rows.last && [:Rain, :HeavyRain].include?(rows.last[1]), rows.last(2).inspect)
check("...and no second bar on Standard", rows.none? { |x| x[0] }, rows.last(2).inspect)
r, log, rows = gym(:LEADER_SAHAR, "Sahar", difficulty: :STANDARD) { |bt, _f, _m| bt.pbWeather }
check("Sahar on Standard: her last stand's line, then a second bar whose break brings the sandstorm",
      log.text.include?("buried worse than you") && r && r[1] == :Sandstorm && log.text.include?("dunes up off the floor"),
      rows.last(3).inspect)

section("3b. Act I: no shields in trainer fights (Prologue-Ch5, Gyms 1-3)")
r, log, rows = gym(:LEADER_MARISOL, "Marisol", :THUNDERBOLT, badges: 2) { |bt, _f, _m| bt.pbWeather }
check("Marisol (Gym 3) on Hard with two badges: her ace has no shield", rows.none? { |x| x[0] } && !log.text.include?("tide turns"), rows.last(2).inspect)
r, log, rows = gym(:LEADER_TAMSIN, "Tamsin", :FLAMETHROWER, badges: 1) { |_bt, _f, _m| nil }
check("Tamsin (Gym 2) on Hard with one badge: no shield", rows.none? { |x| x[0] }, rows.last(2).inspect)
r, log, rows = gym(:LEADER_KAITO, "Kaito", badges: 7) { |_bt, _f, _m| nil }
check("Kaito (Gym 8, Act II) on Hard with seven badges: the Colosseum sigil", r && log.text.include?("The Colosseum chants"), rows.last(2).inspect)
r, log, rows = gym(:LEADER_BRANN, "Brann", difficulty: :STANDARD) { |bt, _f, _m| bt.pbWeather }
check("Brann (locked): no last stand on Standard", log.errors.empty? && !log.text.include?(Prismfall::Bosses::Sigils::LAST_STANDS.values.first), "")

section("4. Dorian's Matinee (Gym 1, Act I): one bar on every difficulty")
[:STANDARD, :HARD].each do |d|
  r, log, rows = gym(:LEADER_DORIAN, "Dorian", difficulty: d, badges: 0) { |_bt, foe, _m| foe.form }
  st = rows.map { |x| x[0] }.compact
  check("#{d}: the Matinee still holds Meloetta back, with no second bar", st.all? { |b| b == 1 } && !log.text.include?("Act Two"), rows.last(2).inspect)
end

section("5. The Hollow's flickers")
r, log, rows = gym(:HOLLOW_THISTLE, "Thistle", difficulty: :STANDARD) { |bt, _f, _m| bt.respond_to?(:field_id) ? bt.field_id : nil }
check("Thistle at the pylon: her third Pokemon cuts the line and the Bleed comes through for a round",
      log.text.include?("slashes the pylon's feed line") && log.text.include?("SILKWOOD -> BLEED"), log.text[-300..].to_s)

section("5. The story's rivals and villains: their aces are bosses from Act II on (126_Boss_StoryAces.rb)")
SA = Prismfall::Bosses::StoryAces
rule_for = lambda do |type, name, v|
  B.trainer_rules.values.find { |r| r[:trainer_type] == type && r[:name] == name && r[:versions].include?(v) }
end
missing = SA::FIGHTS.flat_map { |t, n, vs| vs.map { |v| [t, n, v] } }.reject { |t, n, v| GameData::Trainer.exists?(t, n, v) && GameData::Trainer.exists?(t, n, v + 100) }
check("every story fight named has its Standard and Hard team in trainers.txt (#{SA::FIGHTS.sum { |f| f[2].size }} fights)",
      missing.empty?, missing.inspect)
act1 = [[:RIVAL_REID, "Reid", 1], [:RIVAL_REID, "Reid", 2], [:RIVAL_TESSA, "Tessa", 1], [:RIVAL_JUNO, "Juno", 5],
        [:FIXER_VEX, "Vex", 1], [:FIXER_ILANA, "Ilana", 1], [:FIXER_VEX, "Vex", 2]]
check("Act I's story fights have no boss ace", act1.none? { |t, n, v| rule_for.call(t, n, v) }, act1.select { |t, n, v| rule_for.call(t, n, v) }.inspect)
r, log, rows = gym(:RIVAL_ROMAN, "Roman", difficulty: :STANDARD, version: 1) { |bt, f, _m| f.stages[:SPEED] }
check("Roman's Ch5 ace on Standard: a second bar; the break lifts its Speed",
      r && r[1].to_i >= 1 && log.text.include?("shield shattered") && log.text.include?("won't go down yet"), rows.last(3).inspect)
r, log, rows = gym(:RIVAL_ROMAN, "Roman", difficulty: :CASUAL, version: 1) { |_bt, _f, _m| nil }
check("...and none on Casual", rows.none? { |x| x[0] } && !log.text.include?("shield shattered"), rows.last(2).inspect)

# 2026-12-26: Magnus's cut bypass (Chapter 20, :magnus_crucible_weakened) is read at last: Orin's ace has one bar.
if !defined?(pfm_set)
  $pf_test_flags = {}
  def pfm_set(k, v = true); $pf_test_flags[k] = v; end
  def pfm?(k); $pf_test_flags[k] ? true : false; end
end
orin = lambda do |v, cut|
  pfm_set(:magnus_crucible_weakened, cut)
  t = pbLoadTrainer(:DIRECTOR_ORIN, "Orin", v)
  B.apply_trainer_rules(t)
  id = t.party.last.prismfall_boss_id
  [id, id ? B.bars_for(B.get(id)) : 0]
end
was = Prismfall::Difficulty.current rescue nil
Prismfall::Difficulty.set(:STANDARD) rescue nil
o = [orin.call(1, false), orin.call(1, true), orin.call(101, true), orin.call(2, true)]
pfm_set(:magnus_crucible_weakened, false)
check("Orin's ace: two bars; one when Magnus cut the bypass (Standard and Hard); two on the Ruin Route whatever the flag",
      o == [[:STORY_ACE_DIRECTOR_ORIN, 2], [:STORY_ACE_DIRECTOR_ORIN_WEAKENED, 1], [:STORY_ACE_DIRECTOR_ORIN_WEAKENED, 1], [:STORY_ACE_DIRECTOR_ORIN, 2]], o.inspect)
Prismfall::Difficulty.set(was) if was rescue nil

fails = RESULTS.count { |x| x[1] == false }
total = RESULTS.count { |x| !x[1].nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
  File.write(File.join(OUT, "REPORT.md"), "# Warden sigils\n\n" +
             RESULTS.map { |n, ok, d| ok.nil? ? "\n## #{n}\n" : "- #{ok ? 'PASS' : 'FAIL'} #{n}#{d.empty? || ok ? '' : " (#{d})"}" }.join("\n") + "\n")
end
exit(fails == 0 ? 0 : 1)
