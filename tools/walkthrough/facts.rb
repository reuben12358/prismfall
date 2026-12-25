#===============================================================================
# Prismfall - the facts a walkthrough is written from (Claude, 2026-12-25)
#   PRISM_RUN_DIR=<private run copy> ruby tools/walkthrough/facts.rb --maps 100,520        area cards
#   ... --chapter 3 --log <a real-engine walk's demo.log made with RB_BLIND=1>           a chapter's sheet
# Reuben, 2026-12-25: "make a bigjra style walkthrough for my game so far with everything in detail so i can read and
# tell u if stuff needs to be changed". The walkthrough's prose is written by hand; every fact in it comes from here,
# and everything here comes from the built game: the maps as a new save sees them (the page rules of
# tools/harness/run_new_story_reach.rb, whose first half this file runs), the compiled trainers and wild tables, the
# Trials' quests and event Pokemon, and, for the order things happen in, the transcript of a real-engine walk.
# An area card: field, wild Pokemon (with the badge tiers), trainers and their Standard teams, items (x,y), hidden
# items, gifts, event Pokemon, shops, berries, quest givers, puzzle boxes.
#===============================================================================
HEAD = File.read(File.join(__dir__, "..", "harness", "run_new_story_reach.rb"), encoding: "utf-8")
eval(HEAD[0...HEAD.index("#--- ROOMS")].gsub("__dir__", File.join(__dir__, "..", "harness").inspect) + "\n$reach_maps = maps\n", TOPLEVEL_BINDING, "reach_head")
ROOT = File.expand_path("../..", __dir__)
MAPS = $reach_maps
TR = Prismfall::Trials
EM = Prismfall::EventMons
INFO = (load_data("Data/MapInfos.rxdata") rescue {})
SPEC_NAMES = Dir[File.join(ROOT, "mapgen/specs/*.yaml")].map { |f| [File.basename(f)[/\A(\d+)_/, 1].to_i, File.basename(f, ".yaml")] }.to_h
require "json"
MJ = JSON.parse(File.read(File.join(ROOT, "design/maps.json")))["maps"].map { |m| [m["id"], m] }.to_h
# The game's own names first (the list the build installs). design/maps.json is the plan, and 21 of its names are
# older than the maps (it had "Meridian Spire - Gala Hall" for what the game calls "Lumen Spire - Exhibition Hall").
GAME_NAMES = File.readlines(File.join(ROOT, "maps_out/Data/mapinfos_prismfall.txt"), encoding: "utf-8").reject { |l| l.start_with?("#") }
                 .map { |l| l.chomp.split("\t") }.select { |p| p.length >= 3 }.to_h { |p| [p[0].to_i, p[2]] }
def mname(id); return GAME_NAMES[id] || (MJ[id] && MJ[id]["name"]) || (INFO[id] && INFO[id].name) || SPEC_NAMES[id].to_s; end
def sp(s, form = 0)
  d = GameData::Species.get_species_form(s, form.to_i) rescue GameData::Species.get(s)
  n = d.real_name
  n += " (#{d.real_form_name})" if d.form.to_i > 0 && !d.real_form_name.to_s.empty?
  return n
end
def item(i); return (GameData::Item.get(i).real_name rescue i.to_s); end
def move(m); return (GameData::Move.get(m).real_name rescue m.to_s); end
RAW = {}
def raw(id); return RAW[id] ||= Marshal.load(File.binread(File.join(DATA, format("Map%03d.rxdata", id)))); end
def at(id, ev); e = iv(raw(id), :@events)[ev.id]; return e ? [iv(e, :@x), iv(e, :@y)] : [0, 0]; end
# the chapter a page waits for, if it says: STORY_CHAPTER (V102) or one of the new steps (V150-V169)
def from_ch(p)
  c = 0
  p.vars.each { |v, n| c = [c, n].max if v == 102; c = [c, v - 149].max if v.between?(150, 169) && n.to_i > 0 }
  return c
end
FIELDS = (defined?(FieldEffects::MapDefaults::MAP_FIELDS) ? FieldEffects::MapDefaults::MAP_FIELDS : nil)
def field_of(id)
  f = (FieldEffects.respond_to?(:default_for_map) ? FieldEffects.default_for_map(id) : nil) rescue nil
  f ||= (FIELDS && FIELDS[id])
  return f
end

#--- wild tables -------------------------------------------------------------------------------------------------------
TIERS = Hash.new { |h, k| h[k] = {} }
cur = nil; kind = nil
File.foreach(File.join(ROOT, "pbs/encounters_badgetiers.txt"), encoding: "utf-8") do |l|
  l = l.sub(/#.*/, "").rstrip
  next if l.strip.empty?
  if (m = /\A\[(\d+),(\d+)\]/.match(l)) then cur = [m[1].to_i, m[2].to_i]; kind = nil
  elsif l !~ /\A\s/ then kind = l.strip
  elsif cur && kind
    w, s, lo, hi = l.strip.split(",")
    ((TIERS[cur[0]][cur[1]] ||= {})[kind] ||= []) << [w.to_i, s.to_sym, lo.to_i, (hi || lo).to_i]
  end
end
def wild_lines(id)
  out = []
  enc = GameData::Encounter.get(id, 0) rescue nil
  if enc
    enc.types.each do |k, slots|
      tot = slots.sum { |s| s[0] }.to_f
      merged = Hash.new { |h, key| h[key] = [0, 999, 0] }
      slots.each { |w, s, lo, hi| m = merged[s]; m[0] += w; m[1] = [m[1], lo].min; m[2] = [m[2], hi || lo].max }
      out << "  #{k}: " + merged.sort_by { |_s, m| -m[0] }.map { |s, m| "#{sp(s)} #{m[1]}#{m[2] != m[1] ? "-#{m[2]}" : ''} (#{(100 * m[0] / tot).round}%)" }.join(", ")
    end
    TIERS[id].select { |v, _t| v.between?(100, 199) }.sort.each do |v, t|
      out << "  after Badge #{v - 100}: " + t.map { |k, slots| "#{k}: " + slots.map { |w, s, lo, hi| "#{sp(s)} #{lo}-#{hi}" }.join(", ") }.join("; ")
    end
  end
  return out
end

#--- trainers ----------------------------------------------------------------------------------------------------------
BIG = /\A(LEADER_|RIVAL_|CHAMPION|DIRECTOR_|CAPTAIN_|COMMANDER_|DOCTOR_|FIXER_|FESTIVAL_|ECHO_|ARCHSEER|SUMP_BARON|PUNK_ZARA|QUORUM_|OCTAVE_)/
def team(type, name, v, full = nil)
  t = GameData::Trainer.try_get(type, name, v)
  return "(no such trainer: #{type} #{name} #{v})" if !t
  full = type.to_s =~ BIG if full.nil?
  mons = t.pokemon.map do |pk|
    s = "#{sp(pk[:species], pk[:form])} #{pk[:level]}"
    if full
      bits = []
      bits << "@#{item(pk[:item])}" if pk[:item]
      bits << (GameData::Ability.get(pk[:ability]).real_name rescue pk[:ability].to_s) if pk[:ability]
      bits << (pk[:moves] || []).map { |m| move(m) }.join("/") if pk[:moves]
      s += " [#{bits.join('; ')}]" if !bits.empty?
    end
    s
  end
  tn = (GameData::TrainerType.get(type).real_name rescue type.to_s)
  extra = [100, 200].map { |o| GameData::Trainer.try_get(type, name, v + o) ? { 100 => "H", 200 => "C" }[o] : nil }.compact.join
  return "#{tn} #{name}#{v > 0 ? " (v#{v})" : ''}#{extra.empty? ? '' : " {#{extra}}"}: " + mons.join(full ? " | " : ", ")
end
def trainer_calls(s)
  out = []
  s.scan(/TrainerBattle\.start(?:_core)?\(\s*:(\w+),\s*"([^"]+)"(?:,\s*(\d+))?(?:,\s*:(\w+),\s*"([^"]+)"(?:,\s*(\d+))?)?/) do |a, b, c, d, e, f|
    out << [a.to_sym, b, c.to_i]; out << [d.to_sym, e, f.to_i] if d
  end
  s.scan(/partner_battle\(\s*\[:(\w+),\s*"([^"]+)"(?:,\s*(\d+))?\]((?:,\s*:\w+,\s*"[^"]+"(?:,\s*\d+)?)+)/) do |a, b, c, rest|
    out << [:"PARTNER #{a}", b, c.to_i]
    rest.scan(/:(\w+),\s*"([^"]+)"(?:,\s*(\d+))?/) { |x, y, z| out << [x.to_sym, y, z.to_i] }
  end
  s.scan(/gym_battle\(\s*pfm_gym\(:(\w+)\)/) { |a| g = Prismfall.gym_for_trainer_type(a[0].to_sym); out << [a[0].to_sym, g ? g[:trainer_name] || g[:name].to_s.split.first : "?", 0, :gym] }
  return out
end

#--- one map -----------------------------------------------------------------------------------------------------------
def card(id, upto = 99)
  evs = MAPS[id] || []
  out = ["### #{id} #{mname(id)}#{field_of(id) ? "  [field #{field_of(id)}]" : ''}"]
  w = wild_lines(id)
  out << "WILD" if !w.empty?
  out.concat(w)
  tr, items, hidden, gifts, mons, shops, berries, quests, boxes, bosses, wilds, stones, later = [], [], [], [], [], [], Hash.new(0), [], [], [], [], [], 0
  evs.each do |e|
    x, y = at(id, e)
    e.pages.each do |p|
      next if !page?(p)
      ch = from_ch(p)
      (later += 1; next) if ch > upto
      tag = ch > 0 ? " (Ch#{ch}+)" : ""
      each_op(p.ops) do |k, a|
        next if k != :script || shut_script?(a)
        trainer_calls(a).each { |c| tr << [e.name, x, y, c, tag] }
        a.scan(/pbItemBall\(\s*:(\w+)(?:,\s*(\d+))?/) { |i, n| (e.name =~ /hidden/i ? hidden : items) << "#{item(i)}#{n && n.to_i > 1 ? " x#{n}" : ''} (#{x},#{y})#{tag}" }
        a.scan(/(?:pbReceiveItem|pfm_item)\(\s*:(\w+)(?:,\s*(\d+))?/) { |i, n| gifts << "#{e.name}: #{item(i)}#{n && n.to_i > 1 ? " x#{n}" : ''}#{tag}" if GameData::Item.exists?(i.to_sym) }
        a.scan(/pf_(?:mega_stone|z_crystal)\(\s*:(\w+)/) { |i| stones << "#{item(i[0])} (#{x},#{y}) #{e.name}#{tag}" }
        a.scan(/pf_event_(gift|battle|join|egg|trade)\(\s*:(\w+)/) do |how, m|
          d = (EM.get(m.to_sym) rescue nil)
          mons << "#{e.name} (#{x},#{y}): #{how} #{d ? "#{sp(d[:species], d[:form] || 0)} Lv #{d[:level]}#{d[:item] ? " @#{item(d[:item])}" : ''}#{d[:wants] ? " for your #{sp(d[:wants])}" : ''}" : m}#{tag} [#{m}]"
        end
        a.scan(/pbPokemonMart\(\s*\[([^\]]*)\]/m) { |l| shops << "#{e.name}: " + l[0].scan(/:(\w+)/).flatten.map { |i| item(i) }.join(", ") }
        a.scan(/pbPickBerry\(\s*:(\w+)(?:,\s*(\d+))?/) { |i, n| berries[item(i)] += (n || 1).to_i }
        a.scan(/pf_trial_talk\(\s*:(\w+)/) { |key| t = TR::TALK[key[0].to_sym]; quests << [e.name, x, y, t[:rows].map(&:first).uniq, tag] if t }
        a.scan(/pf_box\(\s*:(\w+)/) { |b| boxes |= [b[0]] }
        a.scan(/Bosses\.wild_battle\(\s*:(\w+)/) do |b|
          d = (Prismfall::Bosses[b[0].to_sym] rescue nil)
          info = d ? "#{d[:nickname] || d[:name]} #{sp(d[:species], d[:form] || 0)} Lv #{d[:level]}, #{(d[:bars].is_a?(Hash) ? d[:bars][:STANDARD] : d[:bars]) || 1} bar(s)#{d[:field] ? ", #{d[:field]}" : ''}#{d[:item] ? " @#{item(d[:item])}" : ''} [#{(d[:moves] || []).map { |m| move(m) }.join('/')}]#{d[:catch] ? ' CATCHABLE' : ''}" : b[0]
          bosses << "#{e.name} (#{x},#{y}): boss #{info}#{tag}"
        end
        a.scan(/WildBattle\.start\(\s*:(\w+),\s*(\d+)/) { |s, l| wilds << "#{e.name} (#{x},#{y}): #{sp(s)} Lv #{l}#{tag}" }
        a.scan(/wild_pair\(\s*\[\[:(\w+),\s*(\d+)[^\]]*\],\s*\[:(\w+),\s*(\d+)/) { |s1, l1, s2, l2| wilds << "#{e.name} (#{x},#{y}): #{sp(s1)} #{l1} + #{sp(s2)} #{l2} (double)#{tag}" }
        a.scan(/pbAddPokemon\(\s*:(\w+),\s*(\d+)/) { |s, l| mons << "#{e.name} (#{x},#{y}): given #{sp(s)} Lv #{l}#{tag}" }
      end
    end
  end
  if !tr.empty?
    out << "TRAINERS"
    seen = {}
    tr.each do |nm, x, y, c, tag|
      next if seen[[c[0], c[1], c[2]]]
      seen[[c[0], c[1], c[2]]] = true
      line = c[0].to_s.start_with?("PARTNER ") ? "partner #{team(c[0].to_s.sub('PARTNER ', '').to_sym, c[1], c[2], true)}" : team(c[0], c[1], c[2])
      out << "  (#{x},#{y}) #{nm}#{tag}: #{line}"
    end
  end
  { "ITEMS" => items, "HIDDEN" => hidden, "GIVEN" => gifts.uniq, "STONES" => stones.uniq, "POKEMON" => mons.uniq, "STATIC" => (wilds + bosses).uniq, "SHOPS" => shops.uniq }.each do |h, l|
    out << "#{h}: " + l.join(l.join.length > 160 ? "\n  " : "; ") if !l.empty?
  end
  out << "BERRIES: " + berries.map { |k, n| "#{k} x#{n}" }.join(", ") if !berries.empty?
  # doors: where this map lets out to (each other map once, at the first tile that leads there)
  doors = {}
  evs.each { |e| e.pages.each { |p| next if !page?(p); each_op(p.ops) { |k, v| doors[v] ||= at(id, e) if k == :door && v != id } } }
  out << "DOORS: " + doors.map { |m, (x, y)| "#{mname(m)} [#{m}] (#{x},#{y})" }.join("; ") if !doors.empty?
  out << "PUZZLE BOXES: #{boxes.join(', ')}" if !boxes.empty?
  shown = ($quest_shown ||= {})          # a quest is listed once a sheet, where its giver is first met
  quests.each do |nm, x, y, qs, tag|
    qs.each do |q|
      h = TR.get(q)
      next if !h || h[:stub] || GONE.key?(q) || shown[q] || h[:chapter].to_i > upto + 1
      # the giver is whoever plays the offer; the quest's other props (a stall, a plank) aren't listed
      offer = TR::TALK.any? { |key, t| t[:rows].any? { |r| r[0] == q && r[2].to_s =~ /offer|ask|start/ } && MAPS[id].any? { |e| e.name == nm && e.pages.any? { |p| p.ops.flatten.any? { |z| z.is_a?(String) && z.include?("pf_trial_talk(:#{key})") } } } }
      next if !offer && quests.any? { |n2, _x, _y, q2, _t| n2 != nm && q2.include?(q) } && h[:giver].to_s.split.none? { |wd| nm.include?(wd) }
      shown[q] = true
      rw = h[:reward] || {}
      r = []
      r << "$#{rw[:money]}" if rw[:money]
      r.concat((rw[:items] || []).map { |i, n| "#{item(i)}#{n.to_i > 1 ? " x#{n}" : ''}" })
      (r << ((d = EM.get(rw[:pokemon]) rescue nil) ? "#{sp(d[:species], d[:form] || 0)} Lv #{d[:level]}" : rw[:pokemon].to_s)) if rw[:pokemon]
      (h[:outcomes] || {}).each { |o, orw| r << "(#{o}: #{((orw[:items] || []).map { |i, n| item(i) } + [orw[:money] ? "$#{orw[:money]}" : nil]).compact.join(', ')})" if orw.is_a?(Hash) && (orw[:items] || orw[:money]) }
      out << "QUEST (#{x},#{y}) #{nm}#{tag}: \"#{h[:title]}\" [#{q}] ch#{h[:chapter]}, #{h[:unlock]}#{h[:rank].to_i > 1 ? ", rank #{h[:rank]}" : ''} | #{h[:summary].to_s[0, 200]} | #{(h[:steps] || {}).values.join(' > ')[0, 260]} | reward: #{r.join(', ')}#{h[:points] ? " +#{h[:points]} #{h[:trial]}" : ''}"
    end
  end
  out << "(#{later} more page(s) open in later chapters)" if later > 0
  return out
end

#--- a chapter, from a walk's transcript ---------------------------------------------------------------------------
# The log of tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb run with RB_BLIND=1: every line shown, every choice with
# its options, every map entered, every battle. Chapters are cut where STORY_CHAPTER (V102) moves.
def tidy(t)
  t = t.gsub(/\\+pf\[[^\]]*\]/, "").gsub(/\\+(?:me|se|wtnp|c|wt|w)\[[^\]]*\]/, "").gsub(/\\+PN/, "<you>").gsub(/\\+[a-zA-Z]+/, "").gsub(/<icon=[^>]*>/, "").gsub(/\s+/, " ").strip
  return t
end
NOISE = /\AYou put the |Would you like to give a nickname|\AChoose a difficulty|\APlay on |\AIs this you|in the <you>'s Bag|Bag's .* pocket|\AWhich region's partners|\APick a partner/
def chapters_of(log)
  ch = 0
  parts = Hash.new { |h, k| h[k] = [] }
  last_say = nil
  File.foreach(log, encoding: "utf-8", invalid: :replace) do |l|
    l = l.scrub.chomp
    if (m = /RESULT step V102 (\d+) -> (\d+)/.match(l)) then ch = m[2].to_i; next end
    if (m = /\ARESULT start: .* CH=(\d+)/.match(l)) then ch = m[1].to_i; next end      # a walk that starts from a later act's save
    o = parts[ch]
    case l
    when /\ARESULT map (\d+) \((-?\d+),(-?\d+)\) -> (\d+) \((-?\d+),(-?\d+)\)/ then o << [:map, $4.to_i, "from #{$1} (#{$2},#{$3}) to (#{$5},#{$6})"]
    when /\ABLIND objective now: .*? \/ (.*)\z/ then o << [:obj, $1] if o.reverse.find { |x| x[0] == :obj }&.last != $1
    when /\ASAY m(\d+): (.*)\z/
      t = tidy($2)
      next if t.empty? || t =~ NOISE || t == last_say
      last_say = t
      o << [:say, t]
    when /\Achoice (\d+): "(.*?)" of (\[.*\])/ then o << [:choice, "CHOICE #{$3} -> picked #{$2.inspect}"]
    when /\ARESULT battle \(([^)]*)\) vs (.*?) on map (\d+)/ then o << [:battle, $2]
    when /\ARESULT (gym .*|road room .*|GAME OVER.*|GYM .*|Gym .*)\z/ then o << [:note, $1[0, 200]]
    when /\ARESULT step V(1[5-6]\d) (\d+) -> (\d+) on map \d+ \(event \d+ "(.*)"\)/ then o << [:step, "step #{$3} (#{$4})"]
    when /\ARESULT step S(\d+) 0 -> 1 on map \d+ \(event \d+ "(.*)"\)/ then nil
    when /BLIND battle: party \[(.*?)\] vs on field \[(.*?)\]/ then nil
    end
  end
  return parts
end

if (n = opt("--chapter"))
  n = n.to_i
  parts = chapters_of(opt("--log"))
  seen_before = parts.select { |c, _| c < n }.values.flatten(1).select { |x| x[0] == :map }.map { |x| x[1] }.uniq
  g = Prismfall.gym(n) if n.between?(1, 18)
  cap = g ? g[:cap] : (Prismfall::LevelCap::FESTIVAL_CAP rescue nil)
  puts "# CHAPTER #{n}: #{Prismfall::MainQuest::REBOOT_TITLES[n] rescue ''}  | badges held #{n - 1}, level cap #{cap}"
  puts "GYM #{n}: #{g.reject { |k, _| %i[rematch_versions].include?(k) }.inspect}" if g
  (Prismfall::Reboot::CHOICES || {}).each { |k, c| puts "CHOICE KEY #{k}: #{c[:values].inspect} #{c[:description]}" if c[:description].to_s =~ /\ACh#{n}\b/ }
  puts "\n## AS WALKED"
  here = []
  (parts[n] || []).each do |kind, a, b|
    case kind
    when :map then puts "\n== #{a} #{mname(a)} (#{b})"; here |= [a]
    when :obj then puts "OBJECTIVE: #{a}"
    when :say then puts "  #{a[0, 170]}"
    when :choice then puts "  #{a[0, 300]}"
    when :battle then puts "  BATTLE #{a}"
    when :note then puts "  * #{a}"
    when :step then puts "  -- #{a}"
    end
  end
  first = here - seen_before
  puts "\n## AREAS (first visited this chapter)"
  first.each { |id| puts card(id, n); puts }
  again = here & seen_before
  puts "## SEEN AGAIN: #{again.map { |i| "#{i} #{mname(i)}" }.join(', ')}" if !again.empty?
  seg = MJ.values.select { |m| m["segment"].to_i + 1 == n && MAPS[m["id"]] && !SHUT.key?(m["id"]) && !here.include?(m["id"]) && !seen_before.include?(m["id"]) }.map { |m| m["id"] }
  puts "\n## OFF THE ROAD (this chapter's other maps)"
  seg.each { |id| puts card(id, n); puts }
end

if (m = opt("--maps"))
  upto = (opt("--upto") || 99).to_i
  m.split(",").each { |id| puts card(id.to_i, upto); puts }
end
