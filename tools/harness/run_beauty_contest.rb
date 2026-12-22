#===============================================================================
# Prismfall Trials - headless test of the Beauty Contest (016_Trials_BeautyContest.rb, 126_Quests_BeautyContest.rb)
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_beauty_contest.rb
# The King of Diamonds' number game from Alice in Borderland, as a sidequest:
#   1. the rules, one by one: 0.8 of the average, closest wins, ties, duplicates invalid, an exact hit doubles the
#      loss, 100 beats 0 with two left, the 0 / 1 / 100 triangle; numbers written as people write them
#   2. a whole game, scripted pick by pick: out at -10, the new rule for each player knocked out (in the show's
#      order), the two-left rule, last one standing wins; three out at once; the Casual cushion (-13)
#   3. the rivals, 2000 seeded games per strategy: every game ends, every number is 0-100; watching the room
#      (following the last target) wins most games, the "rational" 0 none, a reasoner who ignores the room few
#   4. the quest through the real scene script: losing changes nothing but the quest being taken; winning completes
#      it and hands over Feebas with the Prism Scale; repeat games pay $5000
# Writes docs/beauty_contest_test/REPORT.md and transcript.txt. Exit 1 on any failure.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

OUT = ENV["PRISM_OUT"] || File.expand_path("../../docs/beauty_contest_test", HARNESS_DIR)
FileUtils.mkdir_p(OUT)
TRANSCRIPT = []
RESULTS = []

def pbMessage(message, commands = nil, _cmd_if_cancel = 0, _skin = nil, default_cmd = 0, &_block)
  text = Harness.clean(message.to_s)
  TRANSCRIPT << "  #{text}" + (commands ? "  [choices: #{commands.join(' / ')}]" : "")
  return default_cmd if commands
  return 0
end
def pbNickname(_pkmn); end
def pbSEPlay(*_a); end
def pbMEPlay(*_a); end

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts format("%-6s %s %s", ok ? "PASS" : "FAIL", name, (ok || detail.to_s.empty?) ? "" : "(#{detail})")
  ok
end

def section(title)
  TRANSCRIPT << "" << "=== #{title} ==="
  puts "--- #{title}"
end

BC = Prismfall::BeautyContest

#-------------------------------------------------------------------------------
section("1. The rules")
r = BC.resolve({ :a => 22, :b => 31, :c => 18, :d => 40 }, [])
check("0.8 of the average is the target, the closest wins, everyone else loses a point (22, 31, 18, 40: 27.75 -> 22.2)",
      r[:average] == Rational(111, 4) && BC.fmt(r[:average]) == "27.75" && BC.fmt(r[:target]) == "22.2" &&
      r[:winners] == [:a] && r[:losers] == [:b, :c, :d] && r[:penalty] == 1, r.inspect)
r = BC.resolve({ :a => 8, :b => 12, :c => 0, :d => 30 }, [])
check("A tie for closest: both win (8 and 12 around a target of 10)", r[:target] == 10 && r[:winners] == [:a, :b], r.inspect)
dup  = BC.resolve({ :a => 20, :b => 20, :c => 50, :d => 0 }, [:DUPLICATES])
nodup = BC.resolve({ :a => 20, :b => 20, :c => 50, :d => 0 }, [])
check("Duplicates: the same number twice is invalid, closest or not (20, 20, 50, 0: target 18; 0 wins, not 20)",
      dup[:invalid] == [:a, :b] && dup[:winners] == [:d] && dup[:losers].sort == [:a, :b, :c] && nodup[:winners] == [:a, :b],
      [dup, nodup].inspect)
ex   = BC.resolve({ :a => 8, :b => 2, :c => 20 }, [:DUPLICATES, :EXACT_DOUBLE])
noex = BC.resolve({ :a => 8, :b => 2, :c => 20 }, [:DUPLICATES])
check("An exact hit doubles the losers' loss (8, 2, 20: target exactly 8), and only under its rule",
      ex[:exact] && ex[:penalty] == 2 && !noex[:exact] && noex[:penalty] == 1, [ex, noex].inspect)
zh   = BC.resolve({ :a => 0, :b => 100 }, [:DUPLICATES, :EXACT_DOUBLE, :ZERO_HUNDRED])
nozh = BC.resolve({ :a => 0, :b => 100 }, [:DUPLICATES, :EXACT_DOUBLE])
check("Two left: if one chooses 0, the one who chooses 100 wins (without the rule, 0 is closer to 40)",
      zh[:zero_hundred] && zh[:winners] == [:b] && nozh[:winners] == [:a], [zh, nozh].inspect)
all = [:DUPLICATES, :EXACT_DOUBLE, :ZERO_HUNDRED]
tri = { "0 beats 1" => BC.resolve({ :a => 0, :b => 1 }, all)[:winners] == [:a],
        "1 beats 100" => BC.resolve({ :a => 1, :b => 100 }, all)[:winners] == [:a],
        "100 beats 0" => BC.resolve({ :a => 100, :b => 0 }, all)[:winners] == [:a],
        "0 and 0: nobody" => BC.resolve({ :a => 0, :b => 0 }, all)[:winners].empty? }
check("The endgame triangle: #{tri.keys.join(', ')}", tri.values.all?, tri.inspect)
bad = (BC.resolve({ :a => 101 }, []) rescue :raised)
check("A number outside 0-100 is refused", bad == :raised, bad.inspect)
check("Numbers are written as people write them (40, 22.2, 27.75, 13.33)",
      [BC.fmt(Rational(40)), BC.fmt(Rational(111, 5)), BC.fmt(Rational(111, 4)), BC.fmt(Rational(40, 3))] == ["40", "22.2", "27.75", "13.33"], "")

#-------------------------------------------------------------------------------
section("2. A whole game, scripted")
GAME4 = { :name => "test", :host => nil, :rivals => [
  { :id => :R1, :name => "One", :style => :reasoner, :k => 1, :noise => 0 },
  { :id => :R2, :name => "Two", :style => :reasoner, :k => 1, :noise => 0 },
  { :id => :R3, :name => "Three", :style => :reasoner, :k => 1, :noise => 0 }] }
# Rivals pick from a script (round => { id => n }) instead of thinking.
def scripted_match(script, casual: false)
  m = BC::Match.new(GAME4, rng: Random.new(1), player_name: "You", casual: casual)
  orig = BC.method(:rival_pick)
  BC.define_singleton_method(:rival_pick) { |seat, match, _rng| script.call(match.round + 1)[seat.id] }
  begin
    yield m
  ensure
    BC.define_singleton_method(:rival_pick) { |seat, match, rng| orig.call(seat, match, rng) }
  end
  m
end
seen = []
m = scripted_match(proc { |rd|
  if rd <= 10 then { :R1 => 20, :R2 => 20, :R3 => 100 }                      # You, One, Two tie at 20; Three loses
  elsif rd == 11 then { :R1 => 2, :R2 => 20 }                                   # You 8: exactly 8, but one rule only
  elsif rd <= 20 then rd.odd? ? { :R1 => 25, :R2 => 100 } : { :R1 => 30, :R2 => 100 }
  else { :R1 => { 21 => 0, 22 => 100, 23 => 3, 24 => 50 }[rd] }
  end
}) do |mt|
  you = { 21 => 100, 22 => 1, 23 => 2, 24 => 5 }
  until mt.over?
    rd = mt.round + 1
    # rounds 12-20: odd, you win (30 against 25 and 100); even, you and Two share 100 (invalid) and One wins
    pick = rd <= 10 ? 20 : (rd == 11 ? 8 : (rd <= 20 ? (rd.odd? ? 30 : 100) : you[rd]))
    seen << mt.play_round(pick)
  end
end
r10 = seen[9]
check("Out at -10: Three, after ten rounds of losing; the first new rule (duplicates) joins",
      r10[:out] == [:R3] && r10[:new_rules] == [:DUPLICATES] && m.rules == [:DUPLICATES, :EXACT_DOUBLE] &&
      seen[0][:rules] == [] && seen[10][:rules] == [:DUPLICATES], [r10[:out], r10[:new_rules], seen[10][:rules]].inspect)
check("An exact hit before its rule costs the losers one point (round 11: 8, 2, 20)",
      seen[10][:target] == 8 && seen[10][:penalty] == 1 && !seen[10][:exact], seen[10].inspect)
r20 = seen.find { |x| x[:out] == [:R2] }
check("Two knocked out: the exact-hit rule joins, and with two left the 0-100 rule",
      r20 && r20[:new_rules] == [:EXACT_DOUBLE, :ZERO_HUNDRED] && m.history[r20[:round]][:rules] == [:DUPLICATES, :EXACT_DOUBLE, :ZERO_HUNDRED],
      r20 && [r20[:round], r20[:new_rules], r20[:scores]].inspect)
fin = seen.select { |x| x[:rules].include?(:ZERO_HUNDRED) }
check("The last two: 100 beats 0, 1 beats 100, an exact hit (2 against 3: target 2) costs two, last one standing wins",
      fin.size >= 3 && fin[0][:zero_hundred] && fin[0][:winners] == [:player] && fin[1][:winners] == [:player] &&
      fin[2][:exact] && fin[2][:penalty] == 2 && m.over? && m.won? && m.seat(:R1).out,
      fin.map { |x| [x[:picks], x[:winners], x[:penalty], x[:scores]] }.inspect)
# Three out at once: both rules join together, and the game is over.
m3 = scripted_match(proc { |_rd| { :R1 => 100, :R2 => 100, :R3 => 100 } }) { |mt| mt.play_round(50) until mt.over? }
last = m3.history.last
check("Three out in the same round: both rules join at once, and the last one standing wins",
      m3.round == 10 && last[:out] == [:R1, :R2, :R3] && last[:new_rules] == [:DUPLICATES, :EXACT_DOUBLE] && m3.won?,
      [m3.round, last[:out], last[:new_rules]].inspect)
mlose = scripted_match(proc { |_rd| { :R1 => 20, :R2 => 21, :R3 => 22 } }) { |mt| mt.play_round(100) until mt.over? }
mcas  = scripted_match(proc { |_rd| { :R1 => 20, :R2 => 21, :R3 => 22 } }, casual: true) { |mt| mt.play_round(100) until mt.over? }
check("Losing every round: out after 10 (Standard), after 13 on Casual (the rivals still go at -10)",
      mlose.round == 10 && !mlose.won? && mcas.round == 13 && !mcas.won? && mcas.limit(mcas.seat(:R1)) == -10,
      [mlose.round, mcas.round].inspect)

#-------------------------------------------------------------------------------
section("3. The rivals (:ZE_EXCHANGE: Dalia deep k2, Vex k1, Moll near 50), 2000 seeded games per strategy")
final = proc { |mt, rr|
  opp = mt.alive.find { |s| !s.human }
  x = rr.rand
  mt.human.score < opp.score ? (x < 0.5 ? 100 : (x < 0.8 ? 1 : 0)) : (x < 0.45 ? 0 : (x < 0.85 ? 1 : 100))
}
follow = proc { |k| proc { |mt, rr|
  if mt.alive.size == 2 then final.call(mt, rr)
  else
    v = mt.history.empty? ? 35 : (mt.history.last[:target].to_f * 0.8 ** k).round
    v = 2 + rr.rand(5) if mt.rules.include?(:DUPLICATES) && v <= 1
    v
  end } }
STRATS = {
  "follows the last target"     => follow.call(0),
  "one step under the last target" => follow.call(1),
  "two steps under (thinks like Dalia)" => follow.call(2),
  "always 0 (the textbook answer)" => proc { |_mt, _rr| 0 },
  "a nice number near 50"       => proc { |_mt, rr| 35 + rr.rand(31) }
}
rates = {}
bad_pick = nil
max_rounds = 0
errors = []
STRATS.each do |name, bot|
  [false, true].each do |casual|
    wins = 0
    2000.times do |i|
      rr = Random.new(i)
      mt = BC::Match.new(:ZE_EXCHANGE, rng: Random.new(50_000 + i), player_name: "You", casual: casual)
      begin
        mt.play_round(bot.call(mt, rr)) until mt.over?
      rescue StandardError => e
        errors << "#{name}: #{e.class}: #{e.message}"
        break
      end
      mt.history.each { |h| h[:picks].each_value { |v| bad_pick ||= v if !v.is_a?(Integer) || v < 0 || v > 100 } }
      max_rounds = [max_rounds, mt.round].max
      wins += 1 if mt.won?
    end
    rates[[name, casual]] = (100.0 * wins / 2000).round(1)
  end
  puts format("    %-38s win %5.1f%%   Casual %5.1f%%", name, rates[[name, false]], rates[[name, true]])
  TRANSCRIPT << format("  %-38s win %5.1f%%   Casual %5.1f%%", name, rates[[name, false]], rates[[name, true]])
end
check("Every game ends (longest #{max_rounds} rounds, the safety net is #{BC::MAX_ROUNDS}) with no error, every number 0-100",
      errors.empty? && bad_pick.nil? && max_rounds < BC::MAX_ROUNDS, (errors.first(3) + [bad_pick]).compact.inspect)
check("Watching the room wins most games (following the last target: #{rates[['follows the last target', false]]}%; one step under: " \
      "#{rates[['one step under the last target', false]]}%)",
      rates[["follows the last target", false]] >= 50 && rates[["one step under the last target", false]] >= 50, rates.inspect)
check("The textbook 0 never wins against people (#{rates[['always 0 (the textbook answer)', false]]}%), nor does a nice number near 50 " \
      "(#{rates[['a nice number near 50', false]]}%); thinking like Dalia wins few (#{rates[['two steps under (thinks like Dalia)', false]]}%)",
      rates[["always 0 (the textbook answer)", false]] < 2 && rates[["a nice number near 50", false]] < 5 &&
      rates[["two steps under (thinks like Dalia)", false]] < 30, rates.inspect)
check("Casual (three points of cushion) is easier for every strategy that can win",
      STRATS.keys.all? { |n| rates[[n, true]] >= rates[[n, false]] }, rates.inspect)

#-------------------------------------------------------------------------------
section("4. The quest, through the scene script")
Harness.new_game_state
$prismfall = Prismfall::SaveState.new
Prismfall.record_starter(:CHARMANDER) if Prismfall.respond_to?(:record_starter)
$player.badges = Array.new(12, true)   # the contest opens at Milotic's line floor (12 seals, 2026-12-15)
tr = Prismfall::Trials
def scene(quest, name, answers)
  tr = Prismfall::Trials
  tr.answers = answers.dup
  TRANSCRIPT << "-- #{quest} / #{name}"
  log = Harness::BattleLog.new("#{quest}/#{name}")
  Harness.current_log = log
  begin
    tr::Script.run_scene(quest, name)
  ensure
    Harness.current_log = nil
  end
end
q = tr.get(:ZE_BEAUTY_CONTEST)
check("The quest and its prize are registered and live, and the game it plays exists",
      q && !q[:stub] && !Prismfall::EventMons.get(:ZE_BEAUTY_FEEBAS)[:stub] && Prismfall::EventMons.exists?(:ZE_BEAUTY_FEEBAS) && BC.exists?(:ZE_EXCHANGE), q.inspect[0, 200])
BC.rng = Random.new(7)
BC.auto_pick = proc { |_mt| 100 }
party0 = $player.party.size
scene(:ZE_BEAUTY_CONTEST, :talk, ["Sit down"])
lost = BC.last_result
check("Choosing 100 every round loses (out after #{lost && lost[:rounds]} rounds): the quest is taken, nothing is handed over",
      lost && !lost[:won] && tr.active?(:ZE_BEAUTY_CONTEST) && !tr.done?(:ZE_BEAUTY_CONTEST) && $player.party.size == party0,
      [lost, tr.state(:ZE_BEAUTY_CONTEST)].inspect)
TRANSCRIPT << "  (the losing game above, picks 100 every round)"
# The winning player: follows the last target; seeds tried in order until one wins (the rivals are seeded too).
won = nil
seed = 0
until won || seed > 20
  BC.rng = Random.new(100 + seed)
  rr = Random.new(seed)
  bot = follow.call(0)
  BC.auto_pick = proc { |mt| bot.call(mt, rr) }
  scene(:ZE_BEAUTY_CONTEST, :talk, ["Sit down"])
  won = BC.last_result[:won] ? BC.last_result : nil
  seed += 1
end
fb = $player.party.find { |p| p.species == :FEEBAS }
check("Following the room wins (#{won && won[:rounds]} rounds, #{seed} game(s)): the quest completes and Feebas joins with the Prism Scale",
      won && tr.done?(:ZE_BEAUTY_CONTEST) && fb && fb.item_id == :PRISMSCALE && fb.ability_id == :ADAPTABILITY && fb.level == [24, Prismfall::EventMons.level_floor].max,
      [won, tr.state(:ZE_BEAUTY_CONTEST), fb && [fb.item_id, fb.ability_id, fb.level]].inspect)
text = TRANSCRIPT.join("\n")
check("The host says the rules, every round's numbers and target, the knock-outs and every new rule (no narration boxes)",
      text.include?("The Assessor: Everyone chooses a number from 0 to 100") && text =~ /The Assessor: .*the target is [\d.]+\./ &&
      text.include?("is out.") && text.include?("A new rule enters the floor. If two or more players choose the same number") &&
      text.include?("With two of you left: if one of you chooses 0"), "")
money0 = $player.money
again = nil
seed = 0
until again || seed > 20
  BC.rng = Random.new(300 + seed)
  rr = Random.new(seed)
  bot = follow.call(0)
  BC.auto_pick = proc { |mt| bot.call(mt, rr) }
  scene(:ZE_BEAUTY_CONTEST, :talk, ["Sit down"])
  again = BC.last_result[:won]
  seed += 1
end
check("After the prize, the same table: a won game pays $5000 and counts the win; no second Feebas",
      again && $player.money == money0 + 5000 && tr.count(:ZE_BEAUTY_CONTEST, :wins) == 1 &&
      $player.party.count { |p| p.species == :FEEBAS } == 1, [$player.money - money0, (tr.count(:ZE_BEAUTY_CONTEST, :wins) rescue :no_counter)].inspect)
BC.auto_pick = nil
BC.rng = nil

#-------------------------------------------------------------------------------
fails = RESULTS.reject { |x| x[1] }
report = ["# Beauty Contest test", "", "**#{RESULTS.length - fails.length}/#{RESULTS.length} checks passed.**", "",
          "| | Check | Detail |", "|---|---|---|"]
RESULTS.each { |n, ok, d| report << "| #{ok ? 'PASS' : '**FAIL**'} | #{n.gsub('|', '/')} | #{d.to_s.gsub('|', '/')[0, 200]} |" }
File.write(File.join(OUT, "REPORT.md"), report.join("\n") + "\n")
File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n") + "\n")
puts "#{RESULTS.length - fails.length}/#{RESULTS.length} checks passed. Report: #{OUT}/REPORT.md"
exit(fails.empty? ? 0 : 1)
