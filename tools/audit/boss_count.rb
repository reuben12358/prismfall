#===============================================================================
# Prismfall - boss fights per chapter, against Rejuvenation's (Claude, 2026-12-21)
#   PRISM_RUN_DIR=<private run copy> ruby tools/audit/boss_count.rb [--write]
#
# Reuben, 2026-12-21: "we should be averaging more than it at all times" (design/benchmarks/boss_fights.json).
# Counts, on Standard, every boss fight a story-reboot save meets on a built map, by the chapter it is fought in:
#   wild / event bosses   Prismfall::Bosses.wild_battle, the loyal three, EventMons :boss gifts and battles
#   trainer fights        TrainerBattle.start, RivalMemory.duel, gym / rival / cameo / partner battles whose ace a
#                         boss rule makes a boss on Standard (Bosses.rule_matches?, as the game applies it at load)
# A page counts when a reboot save sees it (visible?, below); a fight's chapter is its map's (design/maps.json, segment
# + 1), or the chapter its page or its branch waits for if later (V102, or a reboot chapter step V150 + n - 1). In a
# conditional branch or a choice with more than one arm the arms are alternatives: one fight a save takes.
# The boss wave (127) not yet placed is counted apart, as planned, by the chapter in its ID.
# --write puts the result in boss_fights.json ("prismfall"). --check (run_checks): a chapter whose running total of
# placed fights falls below the one written there prints BELOW BASELINE (a fight lost or moved later; --write again
# when that was meant). --list prints each chapter's fights.
#===============================================================================
load File.join(__dir__, "..", "harness", "boot.rb")
require "json"
ROOT = File.expand_path("../..", __dir__)
BENCH = File.join(ROOT, "design", "benchmarks", "boss_fights.json")
maps = JSON.parse(File.read(File.join(ROOT, "design", "maps.json")))["maps"].map { |m| [m["id"], m] }.to_h
def s(x); x.is_a?(String) ? x.dup.force_encoding("UTF-8").scrub : x.to_s; end
def iv(o, n); o.instance_variable_get("@#{n}"); end
REBOOT_SW = 195
CH_VAR = 102
# A page a reboot save can see (the model of tools/audit/reboot_leftovers.py): an "RB " event, or an event the reboot
# doesn't retire (Reboot::RETIRED, Core 057's included) whose page waits on no switch but the reboot's, and on no step of
# the old story above 0 (V122-V142, CHn_STEP: a reboot save never moves them, design/FLAGS.md).
RETIRED = Prismfall::Reboot::RETIRED
OLD_STEPS = (122..142).freeze
def visible?(mid, name, pg)
  return true if name.start_with?("RB ")
  return false if (RETIRED[mid] || []).include?(name)
  c = iv(pg, :condition)
  [[iv(c, :switch1_valid), iv(c, :switch1_id)], [iv(c, :switch2_valid), iv(c, :switch2_id)]].each { |v, sid| return false if v && sid != REBOOT_SW }
  return false if iv(c, :variable_valid) && OLD_STEPS.include?(iv(c, :variable_id)) && iv(c, :variable_value).to_i > 0
  true
end
def page_ch(pg); c = iv(pg, :condition); (iv(c, :variable_valid) && iv(c, :variable_id) == CH_VAR) ? iv(c, :variable_value).to_i : 0; end

B = Prismfall::Bosses
Prismfall.set_difficulty(:STANDARD)
FakeTrainer = Struct.new(:trainer_type, :name, :version)
def boss_rules_for(type, name, version)
  t = FakeTrainer.new(type, name, version)
  B.trainer_rules.select { |_k, r| B.rule_matches?(r, t) }.keys
end
EM = Prismfall::EventMons
GYMS_BY_TYPE = (1..18).map { |n| Prismfall.gym(n) }.compact.map { |g| [g[:trainer_type], g] }.to_h

# Which fights have a break on Standard (two bars or more: a shield to break), by label
SHIELD = {}
def bars_of(data); data ? B.bars_for(data) : 1; end
def em_shield?(d); n = B.resolve((d[:boss] || {})[:bars]); (n.is_a?(Integer) ? n : B::DEFAULT_BARS) >= 2; end
# The boss fights one script starts, in order: [label, kind]; a double's trainers are one fight
def fights_in(text)
  out = []
  text.scan(/Bosses\.wild_battle\(\s*:(\w+)/) do |(id)|
    out << [id, "wild"]
    SHIELD[id] = bars_of(B.get(id.to_sym)) >= 2
  end
  text.scan(/loyal_three/) do
    out << ["LOYAL_THREE", "wild"]
    SHIELD["LOYAL_THREE"] = B.ids.select { |i| i.to_s.start_with?("LOYAL_THREE") }.any? { |i| bars_of(B.get(i)) >= 2 }
  end
  text.scan(/pf_event_(?:gift|battle|join|egg|trade)\(\s*:(\w+)|EventMons\.battle\(\s*:(\w+)/) do |a, b|
    d = EM.get((a || b).to_sym) rescue nil
    next if !d || d[:kind] != :boss
    out << [(a || b), "event"]
    SHIELD[(a || b)] = em_shield?(d)
  end
  if text =~ /Eighteen\.battle/   # Bosses 122: three Arceus teams, every Pokemon a boss
    Prismfall::Eighteen::TEAMS.each { |t| out << ["The Eighteen: #{t}", "trainer"]; SHIELD["The Eighteen: #{t}"] = bars_of(B.get(:ARCEUS_ASPECT)) >= 2 }
  end
  text.scan(/FestivalWeb\.round\((\d)\)/) do |(n)|   # Core 082 picks who; Bosses 135 shields their ace, whoever it is
    label = "Festival round #{n}"
    out << [label, "trainer"]
    SHIELD[label] = bars_of(B.get(n == "4" ? :FESTIVAL_FINAL : :FESTIVAL_ACE)) >= 2
  end
  calls = []
  text.scan(/gym_battle\(\s*(?:(\d+)|pfm_gym\(\s*:(\w+)\s*\))/) do |n, type|
    g = n ? Prismfall.gym(n.to_i) : GYMS_BY_TYPE[type.to_sym]
    next if !g
    v = g[:rival_battle] ? Prismfall::Rival.version_for(g[:rival_battle]) : (g[:version] || 0)   # a rival's gym: its rival battle
    calls << [[g[:trainer_type], g[:trainer_name], v]]
  end
  text.scan(/rival_battle\(\s*:(\w+)\s*,\s*"([^"]*)"\s*,\s*(\d+)/) do |t, n, b|
    (calls << [[t.to_sym, n, Prismfall::Rival.version_for(b.to_i)]]) rescue nil
  end
  text.scan(/(?:TrainerBattle\.start|RivalMemory\.duel|cameo_battle|partner_battle)\(([^)]*)\)/) do |(args)|
    toks = args.scan(/:(\w+)|"([^"]*)"|(\d+)/).map { |a, b, c| a ? a.to_sym : (b ? b : c.to_i) }
    triples = []
    i = 0
    while i < toks.length
      if toks[i].is_a?(Symbol) && toks[i + 1].is_a?(String)
        v = toks[i + 2].is_a?(Integer) ? toks[i + 2] : 0
        triples << [toks[i], toks[i + 1], v]
        i += toks[i + 2].is_a?(Integer) ? 3 : 2
      else
        i += 1
      end
    end
    calls << triples if !triples.empty?
  end
  calls.each do |tr|
    keys = tr.flat_map { |t| boss_rules_for(*t) }
    next if keys.empty?
    label = tr.map { |t| "#{t[1]} #{t[2]}" }.join(" & ")
    out << [label, "trainer"]
    SHIELD[label] = keys.any? { |k| bars_of(B.get(B.trainer_rules[k][:boss])) >= 2 }
  end
  out
end

# A page's fights as slots: each slot is one fight a save on that page has, as the set of fights it could be. In a
# conditional branch with an else the two arms are alternatives (a save takes one): their slots merge, in order. A
# branch on the Ruin Route (Tallies.ruin? / ruin_route?) tags its arms :ruin / :canon.
Slot = Struct.new(:alts, :path, :ch)   # alts: [label, kind] set; ch: the chapter it is fought in
# The chapter a condition waits for: the reboot's chapter steps (V150 + n - 1, RB_CHn_STEP) and V102 STORY_CHAPTER
def cond_ch(str)
  chs = []
  str.scan(/\$game_variables\[(\d+)\]/) { |(v)| chs << v.to_i - 149 if (150..169).include?(v.to_i) }
  str.scan(/\$game_variables\[102\](?:\.to_i)?\s*(?:>=|==)\s*(\d+)/) { |(n)| chs << n.to_i }
  chs.max
end
def merge_alts(arms)
  arms = arms.reject(&:empty?)
  return arms[0] || [] if arms.size <= 1
  # a fight every arm has is the same fight whichever arm a save takes: once; the rest of the arms' fights pair up
  # in order as alternatives
  key = lambda { |sl| sl.alts.sort }
  shared = arms.map { |a| a.map(&key) }.reduce(:&)
  out = shared.map do |k|
    xs = arms.map { |a| a.find { |sl| key.call(sl) == k } }
    pth = xs.map(&:path).uniq
    Slot.new(xs[0].alts, pth.size == 1 ? pth[0] : :both, xs.map(&:ch).max)
  end
  rest = arms.map { |a| a.reject { |sl| shared.include?(key.call(sl)) } }
  (0...rest.map(&:length).max.to_i).each do |k|
    xs = rest.map { |a| a[k] }.compact
    pth = xs.map(&:path).uniq
    out << Slot.new(xs.flat_map(&:alts).uniq, pth.size == 1 ? pth[0] : :both, xs.map(&:ch).max)
  end
  out
end

def walk(list, i, ind, path, ch)
  slots = []
  while i < list.length
    cmd = list[i]
    code = iv(cmd, :code); cind = iv(cmd, :indent).to_i; par = iv(cmd, :parameters)
    return [slots, i] if cind < ind
    if cind > ind   # inside another block (a loop): in sequence
      sub, i = walk(list, i, cind, path, ch)
      slots.concat(sub)
      next
    end
    case code
    when 102   # Show Choices: each choice's commands (402 ... at ind + 1, to 404) are alternatives
      arms = []
      i += 1
      while i < list.length && iv(list[i], :indent).to_i >= ind
        c2 = iv(list[i], :code)
        if iv(list[i], :indent).to_i == ind && [402, 403].include?(c2)
          arm, i = walk(list, i + 1, ind + 1, path, ch)
          arms << arm
        elsif iv(list[i], :indent).to_i == ind && c2 == 404
          i += 1
          break
        else
          i += 1
        end
      end
      merge_alts(arms).each { |sl| slots << sl }
    when 355, 655
      fights_in(s(par[0])).each { |f| slots << Slot.new([f], path, ch) }
      i += 1
    when 111
      cond = par[0] == 12 ? s(par[1]) : ""
      fights_in(cond).each { |f| slots << Slot.new([f], path, ch) }   # a fight that is the branch's own condition
      arm_ch = [ch, cond_ch(cond) || 0].max
      ruin = cond =~ /ruin(?:_route)?\?/
      neg = ruin && cond =~ /!\s*\(?\s*(?:Prismfall(?:::\w+)*\.)?(?:\w+\.)?ruin(?:_route)?\?/
      then_path = ruin ? (neg ? :canon : :ruin) : path
      else_path = ruin ? (neg ? :ruin : :canon) : path
      a, i = walk(list, i + 1, ind + 1, then_path, arm_ch)
      b = []
      if i < list.length && iv(list[i], :code) == 411 && iv(list[i], :indent).to_i == ind
        b, i = walk(list, i + 1, ind + 1, else_path, ch)
      end
      i += 1 if i < list.length && iv(list[i], :code) == 412 && iv(list[i], :indent).to_i == ind
      merge_alts([a, b]).each { |sl| slots << sl }
    when 411, 412, 404
      return [slots, i]   # the end of the arm the caller is walking
    else
      i += 1
    end
  end
  [slots, i]
end

found = Hash.new { |h, k| h[k] = [] }   # chapter => [[slot, where]]
all_maps = Dir[File.join(ROOT, "maps_out", "Data", "Map[0-9][0-9][0-9].rxdata")].sort.map do |f|
  mid = f[/Map(\d+)/, 1].to_i
  [mid, Marshal.load(File.binread(f))]
end
all_maps.each do |mid, mp|
  seg = maps[mid] && maps[mid]["segment"]
  next if seg.nil? || seg >= 19   # segment 19: the post-game
  where = "#{mid} #{maps[mid]['name']}"
  iv(mp, :events).each_value do |ev|
    name = s(iv(ev, :name))
    iv(ev, :pages).each do |pg|
      next if !visible?(mid, name, pg)
      c = iv(pg, :condition)
      vch = (iv(c, :variable_valid) && (150..169).include?(iv(c, :variable_id))) ? iv(c, :variable_id) - 149 : 0
      ch = [seg + 1, page_ch(pg), vch].max
      slots, _ = walk(iv(pg, :list) || [], 0, 0, name =~ /ruin/i ? :ruin : :both, ch)
      slots.each { |sl| found[[sl.ch, 20].min] << [sl, where] }
    end
  end
end

# Quest bosses (EventMons :kind => :boss): fought in the quest, from the first chapter a reboot save is offered it (the
# rule of tools/harness/run_content_reach.rb: Trials.state :available and STORY_CHAPTER >= its :chapter, with someone
# on a built map to give it). One placed on a map by its own event is counted there instead.
placed_keys = []
all_maps.each do |_mid, mp|
  iv(mp, :events).each_value do |ev|
    iv(ev, :pages).each do |pg|
      (iv(pg, :list) || []).each do |cmd|
        next if ![355, 655, 111].include?(iv(cmd, :code))
        txt = (iv(cmd, :parameters) || []).find { |x| x.is_a?(String) }.to_s
        placed_keys += s(txt).scan(/pf_trial_(?:talk|ready\?)\(:([A-Z0-9_]+)/).flatten
      end
    end
  end
end
placed_keys.uniq!
tr = Prismfall::Trials
talk_of = Hash.new { |h, k| h[k] = [] }
any_of = Hash.new { |h, k| h[k] = [] }
tr::TALK.each { |key, t| t[:rows].each { |q, _c, sc| any_of[q] << key.to_s; talk_of[q] << key.to_s if sc == :offer } }
any_of.each { |q, ks| talk_of[q] = ks if talk_of[q].empty? }
Harness.new_game_state
first = {}
(1..20).each do |ch|
  $game_switches[195] = true
  $game_variables[101] = ch <= 4 ? 1 : ch <= 8 ? 2 : ch <= 12 ? 3 : ch <= 16 ? 4 : 5
  $game_variables[102] = ch
  (1..ch).each { |c| $game_variables[149 + c] = 99 }
  $player.badges = Array.new(18) { |i| i < [ch - 1, 18].min }
  4.times do
    tr.quest_ids.each do |qid|
      next if first[qid]
      q = tr.get(qid)
      next if q[:stub] || tr.state(qid) != :available || (q[:chapter] && ch < q[:chapter].to_i)
      first[qid] = ch
      tr.store[:quests][qid] = { :state => :done, :times => 1 }
      tr.store[:points][q[:trial]] = (tr.store[:points][q[:trial]] || 0) + (q[:points] || 0) if q[:trial]
    end
  end
end
map_labels = found.values.flatten(1).flat_map { |x, _w| x.alts.map(&:first) }
EM.ids.each do |id|
  d = EM.get(id)
  next if d[:kind] != :boss || !d[:quest] || map_labels.include?(id.to_s)
  ch = first[d[:quest]]
  keys = talk_of[d[:quest]].uniq
  next if !ch || (!keys.empty? && (keys & placed_keys).empty?)
  found[[ch, 20].min] << [Slot.new([[id.to_s, "quest"]], :both, ch), "quest #{d[:quest]}"]
  SHIELD[id.to_s] = em_shield?(d)
end

# A chapter's fights: its slots, one each; the same fight on two pages or two maps (a copy, a retry) once, and a slot
# whose fights another slot already holds (one of its alternatives fought elsewhere) once. Canon: the Ruin's apart.
counted = {}
ruin_only = {}
(1..20).each do |ch|
  sl = found[ch].map { |x, _w| x }
  canon = sl.reject { |x| x.path == :ruin }.map { |x| x.alts.sort }.uniq
  canon = canon.reject { |a| canon.any? { |b| b != a && (a - b).empty? } }   # a subset of a wider slot
  canon = canon.reject.with_index { |a, k| canon[0...k].any? { |b| !(a & b).empty? } }   # overlapping slots: once
  counted[ch] = canon
  ruin_only[ch] = sl.select { |x| x.path == :ruin }.map { |x| x.alts.sort }.uniq.reject { |a| canon.any? { |b| !(a & b).empty? } }
end
placed = found.values.flatten(1).flat_map { |x, _w| x.is_a?(Slot) ? x.alts.map(&:first) : [] }.uniq
planned = Hash.new { |h, k| h[k] = [] }
B.ids.map(&:to_s).select { |i| i.start_with?("WAVE_C") && !placed.include?(i) }.each { |i| planned[i[/WAVE_C(\d+)/, 1].to_i] << i }

bench = JSON.parse(File.read(BENCH))
rj = bench["rejuvenation"]
rj_n = rj.keys.map(&:to_i).max
rj_total = rj.values.sum { |v| v["count"] }
cum = 0; cum_p = 0; rcum = 0; behind = []; behind_p = []
puts "Ch  placed  +wave  | cumulative (placed, with wave) | Rejuvenation cumulative"
(1..20).each do |ch|
  n = counted[ch].size
  w = planned[ch].size
  cum += n; cum_p += n + w
  rcum += rj[ch.to_s]["count"] if rj[ch.to_s]
  target = rj[ch.to_s] ? rcum : (rj_total.to_f / rj_n * ch)   # past Rejuvenation's last chapter: its average
  behind << ch if cum <= target
  behind_p << ch if cum_p <= target
  puts format("%2d  %6d  %5d  | %6d %6d | %6.1f", ch, n, w, cum, cum_p, target)
end
shielded = (1..20).sum { |ch| counted[ch].count { |a| a.any? { |l, _k| SHIELD[l] } } }
wave_sh = planned.values.flatten.count { |i| bars_of(B.get(i.to_sym)) >= 2 }
puts "INFO with a break to win (two bars or more on Standard): #{shielded} of #{cum} placed, #{wave_sh} of the wave's " \
     "#{planned.values.flatten.size}; the others are one-bar bosses (Act I, where only a lone boss Pokemon may have a shield)"
puts "INFO boss fights placed on Standard: #{cum} (#{(cum / 20.0).round(2)} a chapter); with the wave placed: #{cum_p} " \
     "(#{(cum_p / 20.0).round(2)}); Rejuvenation #{rj_total} over #{rj_n} (#{(rj_total.to_f / rj_n).round(2)})"
puts "INFO at or behind Rejuvenation's running total in chapters: #{behind.empty? ? 'none' : behind.join(', ')} " \
     "(with the wave placed: #{behind_p.empty? ? 'none' : behind_p.join(', ')})"
if ARGV.include?("--list")
  (1..20).each do |ch|
    puts "CH#{ch}: " + counted[ch].map { |a| a.map(&:first).join(" | ") }.join(" ; ") +
         (ruin_only[ch].empty? ? "" : "   [Ruin only: " + ruin_only[ch].map { |a| a.map(&:first).join(" | ") }.join(" ; ") + "]")
  end
end
puts "INFO boss wave not yet placed: #{planned.values.flatten.size} (design/BOSS_WAVE.md)"
if ARGV.include?("--check") && bench["prismfall"].is_a?(Hash)
  base = 0; now = 0
  (1..20).each do |ch|
    base += bench["prismfall"][ch.to_s].is_a?(Hash) ? bench["prismfall"][ch.to_s]["count"].to_i : 0
    now += counted[ch].size
    puts "BELOW BASELINE chapter #{ch}: #{now} boss fights by its end, #{base} before (#{BENCH.sub(ROOT + '/', '')})" if now < base
  end
end
if ARGV.include?("--write")
  bench["prismfall"] = (1..20).map do |ch|
    [ch.to_s, { "count" => counted[ch].size, "fights" => counted[ch].map { |a| a.map { |l, k| "#{k}: #{l}" }.join(" | ") },
                "ruin_route_only" => ruin_only[ch].map { |a| a.map(&:first).join(" | ") },
                "wave_planned" => planned[ch] }]
  end.to_h
  bench["method"]["prismfall"] = "tools/audit/boss_count.rb: every boss fight a story-reboot save meets on a built " \
    "map, on Standard, by chapter (wild and event bosses; trainer fights whose ace a boss rule makes a boss on " \
    "Standard, matched as the game matches them). wave_planned: the boss wave registered (127) and not yet placed."
  File.write(BENCH, JSON.pretty_generate(bench) + "\n")
  puts "wrote #{BENCH}"
end
