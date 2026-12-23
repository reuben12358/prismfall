#===============================================================================
# Is there a team that wins? (Claude, 2026-12-23)
#   PRISM_RUN_DIR=<private run copy> SEARCH=R16ROMTES MINUTES=8 ruby tools/harness/search_planned.rb
# For the Ruin route's fights nobody has beaten in the tests (design/RUIN_ROUTE.md). Starts from the planned team (winrates_planned.rb),
# swaps one Pokemon at a time for another the road has by then (design/pokemon_by_badge.csv; a set the game's own trainers use, no
# legendaries, one Mega at most and only once there's a ring), and keeps what gets further. Then the best team fights 18 fresh
# seeds. The pilot knows the route's rules (winrates_knows.rb) and not the plan: read it as "at least".
#===============================================================================
fight = ENV["SEARCH"] or abort "SEARCH=<fight>"
ENV["PRISM_FIGHTS"] = "none"; ENV["PRISM_RUIN"] = "1"; ENV["PRISM_PLANNED"] = "1"; ENV["PRISM_KNOWS"] = "1"
ENV["PRISM_MODES"] ||= "STANDARD"; ENV["PRISM_OUT"] ||= "/tmp/search_#{fight}"
require "csv"
load File.join(__dir__, "run_winrates.rb")

F = WR::FIGHTS[fight] or abort "no such fight"
MODE = ENV["PRISM_MODES"].to_sym
Prismfall::Difficulty.set(MODE)
Prismfall.start_ruin_route(true)
HAVE = CSV.read(File.join(__dir__, "..", "..", "design", "pokemon_by_badge.csv"), :headers => true).select { |r| r["badges"].to_i <= F[:badges] && r["legendary"].to_s.empty? }.map { |r| r["id"].to_sym }
RING = F[:badges] >= PrismfallMega::RING_BADGES
POOL = Prismfall::Spire::SETS.select { |s| HAVE.include?(s[:species]) && !Prismfall.legendary_species?(s[:species]) && (RING || !Prismfall::RuinPatrols.stone?(s)) }
puts "#{POOL.length} sets of #{POOL.map { |s| s[:species] }.uniq.length} species by badge #{F[:badges]}"
def build(s, cap)
  return Prismfall::Spire.build(s, cap, $player) if s.is_a?(Hash)
  sp, moves, ab, item, nature, ev = s
  pk = Pokemon.new(sp, cap)
  GameData::Stat.each_main { |x| pk.iv[x.id] = 31 }
  WRPlanned::STAT.each_with_index { |x, i| pk.ev[x] = ev[i] }
  pk.ability = ab; pk.item = item; pk.nature = nature
  pk.forget_all_moves
  moves.each { |m| pk.learn_move(m) }
  pk.calc_stats; pk.heal
  return pk
end

def duel(team, seed)
  Harness.set_badges(F[:badges])
  Prismfall::LevelCap.set_override(F[:lvcap] || F[:cap])
  $player.party = team.map { |s| build(s, Prismfall::LevelCap.current) }
  bag = (MODE == :HARD) ? [] : WR4::BAG[WR4.bag_for(F[:badges])].dup
  $bag.clear if $bag.respond_to?(:clear)
  bag.each { |it| $bag.add(it) }
  $bag.add(:MEGARING) if RING
  log = Harness.run_battle("search", :seed => seed, :setup => proc { |b| b.ally_items = [bag.dup] }) { F[:start].call }
  Prismfall::LevelCap.clear_override
  b = log.battle
  left = b ? b.pbParty(1).count { |pk| pk && !pk.fainted? } : 12
  hp = b ? b.pbParty(1).sum { |pk| pk ? pk.hp.to_f / pk.totalhp : 0 } : 12.0
  return [log.outcome == 1, left, hp]
end

# (in a method: the plugins are evaluated at the top level, and their locals would be ours)
def run_search(fight)
  stone = lambda { |s| s.is_a?(Hash) && Prismfall::RuinPatrols.stone?(s) }
  name = lambda { |s| s.is_a?(Hash) ? "#{s[:species]}@#{s[:item]}" : "#{s[0]}@#{s[3]}" }
  sp = lambda { |s| s.is_a?(Hash) ? s[:species] : s[0] }
  score = lambda { |team, seeds| rs = seeds.map { |s| duel(team, s) }; [rs.count { |r| r[0] } * 3.0 - rs.sum { |r| r[2] } / rs.length, rs.count { |r| r[0] }] }
  rng = Random.new((ENV["RNG"] || "1").to_i)
  best = WRPlanned::TEAMS[fight].dup
  # START=HERACROSS,STOUTLAND: begin with these in the first places (their sturdiest sets)
  ENV["START"].to_s.split(",").each_with_index { |x, i| (st = POOL.select { |y| y[:species] == x.to_sym }.max_by { |y| y[:tier] }) && best[i] = st }
  seeds = (1..4).map { |i| 91_000 + i }
  top, w = score.call(best, seeds)
  puts format("start %.2f (%d/4): %s", top, w, best.map(&name).join(", "))
  stop = Time.now + (ENV["MINUTES"] || "8").to_f * 60
  n = 0
  while Time.now < stop
    n += 1
    t = best.dup
    (rng.rand < 0.25 ? 2 : 1).times { t[rng.rand(6)] = POOL[rng.rand(POOL.length)] }
    next if t.map(&sp).uniq.length < 6 || t.count(&stone) > 1
    s, w = score.call(t, seeds)
    next if s <= top
    top, best = s, t
    puts format("%4d %.2f (%d/4): %s", n, top, w, best.map(&name).join(", "))
    $stdout.flush
    seeds = seeds.map { |x| x + 10 } if w >= 3 && (top = score.call(best, seeds.map { |x| x + 10 })[0])      # harder to please once it wins
  end
  fresh = (1..18).map { |i| duel(best, 95_000 + i) }
  puts "tried #{n}"
  puts "BEST #{fight} #{MODE}: #{fresh.count { |r| r[0] }}/18, #{(fresh.sum { |r| r[1] } / 18.0).round(1)} of theirs left on average"
  best.each { |s| puts "  " + (s.is_a?(Hash) ? "#{s[:species]} @#{s[:item]} [#{s[:ability]}, #{s[:nature]}] #{s[:moves].join('/')}" : "#{s[0]} @#{s[3]} [#{s[2]}, #{s[4]}] #{s[1].join('/')}") }
end

run_search(fight)
