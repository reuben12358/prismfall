#===============================================================================
# Prismfall Core - what a new save can get to: rooms, quests, stones, tools (Claude, 2026-12-24)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_new_story_reach.rb [--why 783] [--host HESPER,LARCH] [--list]
# The old story is off the maps on a new save (Core 053/057), and its steps (V124-V142) and switches (S101-S194) never
# move (Core 053 holds the steps at 0). What waited for one of them waits for ever, and nothing says so: the road is open, the walk goes past, and the
# lighthouse, the Undersands, Venusaurite and a dozen quests are simply never there. Found by hand on 2026-12-24.
# Here: a page counts if nothing it asks for is out of reach (an old switch only counts if something live still throws
# it, worked out until nothing changes), an IF on one is read the way it would go, and then:
#   ROOMS   every built map is reached from the first deck, or is in SHUT with the reason
#   QUESTS  every quest that isn't a stub can be offered (its :unlock comes true) and every scene its talk rows name has
#           somebody live and reachable to play it, or it is in GONE with the reason
#   THINGS  every HM, rod, Mega Stone and Z-crystal is handed out by something live
#   FLAGS   a map's own flag (pfm_set), a choice (pf_choose) or a carried thing that something live asks for is set, made or
#           given by something live, or is in FLAG_OK with the reason. (Ysolde's ghost and his front door were lost to one.)
# It never says a thing CAN be had for sure (a puzzle might be in the way); it says when it can't.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(__dir__, "new_story_reach_allowed.rb")                         # SHUT, GONE, NO_THING
DATA = File.expand_path("../../maps_out/Data", __dir__)
def iv(o, n); return o.instance_variable_get(n); end
def opt(k); i = ARGV.index(k); return i && ARGV[i + 1]; end

Harness.new_game_state
$prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
Prismfall::Reboot.act1 = true
$game_variables[102] = 1
OLD_VARS = Prismfall::Reboot::OLD_STEPS                                       # Core 053 keeps them at 0 on a new save
OLD_SWITCHES = ((101..159).to_a + (161..194).to_a).freeze                      # S160: the credits, which the new ending sets too
STEP_NAME = File.read(File.expand_path("../../design/FLAGS.md", __dir__), encoding: "utf-8").scan(/^\| V(\d+) \| (CH\d+_STEP) /).map { |v, n| [n, v.to_i] }.to_h

Ev = Struct.new(:map, :name, :pages, :id)
Pg = Struct.new(:vars, :sws, :own, :ops, :ev)                                             # ops: [kind, data], flat, with the IFs kept as blocks
maps = {}
def ops(list)
  out, i = [], 0
  stack = [out]
  cond = nil
  while i < list.length
    code, prm = iv(list[i], :@code), iv(list[i], :@parameters)
    case code
    when 201 then stack[-1] << [:door, prm[1]] if prm[0] == 0
    when 121 then (prm[0]..prm[1]).each { |s| stack[-1] << [:sw, s] } if prm[2] == 0
    when 123 then stack[-1] << [:own, prm[0]] if prm[1] == 0
    when 122 then (prm[0]..prm[1]).each { |v| stack[-1] << [:var, v, prm[3] == 0 ? prm[4].to_i : 99] }
    when 111
      a, b = [], []
      stack[-1] << [:if, prm, a, b]
      stack[-1] << [:script, prm[1].to_s] if prm[0] == 12
      stack << b << a
      stack.pop; stack.pop
      stack << a
      (cond ||= []) << [iv(list[i], :@indent), a, b]
    when 411
      c = (cond || [])[-1]
      (stack.pop; stack << c[2]) if c
    when 412
      (cond || []).pop
      stack.pop if stack.length > 1
    when 355
      s = prm[0].to_s.dup
      (i += 1; s << "\n" << iv(list[i], :@parameters)[0].to_s) while list[i + 1] && iv(list[i + 1], :@code) == 655
      stack[-1] << [:script, s]
    end
    i += 1
  end
  return out
end
Dir[File.join(DATA, "Map[0-9][0-9][0-9].rxdata")].sort.each do |f|
  id = f[/Map(\d+)/, 1].to_i
  maps[id] = iv(Marshal.load(File.binread(f)), :@events).values.reject { |e| Prismfall::Reboot.left_out?(id, iv(e, :@name)) }.map do |e|
    Ev.new(id, iv(e, :@name), iv(e, :@pages).map { |p|
      c = iv(p, :@condition)
      Pg.new(iv(c, :@variable_valid) ? [[iv(c, :@variable_id), iv(c, :@variable_value)]] : [],
             %w[1 2].map { |x| iv(c, :"@switch#{x}_id") if iv(c, :"@switch#{x}_valid") }.compact,
             iv(c, :@self_switch_valid) ? iv(c, :@self_switch_ch) : nil, ops(iv(p, :@list)))
    }, iv(e, :@id)).tap { |e2| e2.pages.each { |p| p.ev = e2 } }
  end
end

# Old switches something live still throws. Plugins count where they name the number outright.
$on = {}                                                                       # old switch => true
plug = Dir[File.expand_path("../../plugins/**/*.rb", __dir__), File.expand_path("../../maps_out/Plugins/**/*.rb", __dir__)].uniq { |f| File.basename(f) }
plug.each { |f| File.read(f, encoding: "utf-8").gsub(/^\s*#.*$/, "").scan(/\$game_switches\[(\d+)\]\s*=(?![=~])\s*(?!false)/) { |n| $on[n[0].to_i] ||= File.basename(f) } }
# the mirrored switches follow the save, all but the old Ruin route's two: nothing in the new story sets that route
([*(Prismfall::Narrative::MIRROR_SWITCHES.keys rescue [])] - [193, 194]).each { |s| $on[s] ||= "Core 013" }
def sw?(s); return !OLD_SWITCHES.include?(s) || $on[s]; end
# V119 INTERLUDE_ACTIVE: 1-5 were the old interludes, the new sections are 6 and up
def var?(v, n); return n.to_i > 5 || n.to_i < 1 if v == 119; return !OLD_VARS.include?(v) || n.to_i < 1; end
# a page behind a self switch: some page that can show throws it, or a script on the map names it
SELF_SET = /[Ss]elf_?[Ss]witch|setTempSwitch/
def own?(p)
  return true if !p.own
  $own_of ||= {}
  return true if $own_of[[p.ev.map, p.ev.name, p.own]]
  q = "\"#{p.own}\""
  mine = p.ev.pages.any? { |g| g.ops.flatten.any? { |x| x.is_a?(String) && x =~ SELF_SET && x.include?(q) } }
  return $own_of[[p.ev.map, p.ev.name, p.own]] = mine || $by_script[p.ev.map].any? { |x| x.include?(q) && (x.include?(p.ev.name) || x =~ /\b#{p.ev.id}\b/) }
end
def page?(p); return own?(p) && p.vars.all? { |v, n| var?(v, n) } && p.sws.all? { |s| sw?(s) }; end
# a condition that can only go one way: :never, :always, or nil
def way(prm)
  case prm[0]
  when 0
    return nil if sw?(prm[1])
    return prm[2] == 0 ? :never : :always
  when 1
    return :never if prm[1] == 119 && prm[2] == 0 && prm[4] == 0 && prm[3].between?(1, 5)
    return nil if !OLD_VARS.include?(prm[1]) || prm[2] != 0
    return [0 == prm[3], 0 >= prm[3], 0 <= prm[3], 0 > prm[3], 0 < prm[3], 0 != prm[3]][prm[4]] ? :always : :never
  when 12
    s = prm[1].to_s.strip
    # "is this the new story?" is always yes here: the branch for old saves isn't read
    return :never if s =~ /\A!\s*\(?\s*(?:defined\?\(Prismfall::Reboot\)\s*&&\s*)?Prismfall::Reboot\.act1\?(?:\s+rescue\s+\w+)?\s*\)?\z/ || s =~ /\A!\s*\(?\$game_switches(?:\s*&&\s*\$game_switches)?\[195\]\)?\z/
    return :always if s =~ /\A\(?\s*(?:defined\?\(Prismfall::Reboot\)\s*&&\s*)?Prismfall::Reboot\.act1\?(?:\s+rescue\s+\w+)?\s*\)?\z/ || s =~ /\A\(?\$game_switches(?:\s*&&\s*\$game_switches)?\[195\]\)?\z/
    if (m = /\A\$game_switches\[(\d+)\]\z/.match(s)) then return sw?(m[1].to_i) ? nil : :never end
    if (m = /\A\(*\$game_variables\[(?:@@)?(\w+)\](?:\.to_i)?\s*(>=|==|>)\s*(\d+)\)*(\s*&&.*)?\z/m.match(s))
      v = m[1] =~ /\A\d+\z/ ? m[1].to_i : STEP_NAME[m[1]]
      return :never if v && OLD_VARS.include?(v) && m[3].to_i > (m[2] == ">" ? -1 : 0)
    end
  end
  return nil
end
def each_op(list, &blk)
  list.each do |o|
    if o[0] == :if
      w = way(o[1])
      each_op(o[2], &blk) if w != :never
      each_op(o[3], &blk) if w != :always
    else
      yield o
    end
  end
end
# what a script gives, or opens, only behind an old switch or step: "if $game_switches[143] ... end" isn't read apart, so a
# script's own old gate has to be the whole script's first word to count
def shut_script?(s)
  first = s.strip[/\A(?:next|return)?\s*(?:if|unless)\s+(.+)$/, 1]
  return false if !first || s.strip.start_with?("unless") || s =~ /^\s*els(?:e|if)\b/
  return way([12, first.sub(/\s+then\z/, "")]) == :never
end
$own_of = {}
$by_script = Hash.new { |h, k| h[k] = [] }                                    # self switches set from a script, by map ("A" named beside a setter)
maps.each { |id, evs| evs.each { |e| e.pages.each { |p| p.ops.flatten.each { |x| $by_script[id] << x if x.is_a?(String) && x =~ SELF_SET } } } }
loop do
  n = [$on.length, $own_of.length]
  maps.each_value do |evs|
    evs.each { |e| e.pages.each { |p|
      next if !page?(p)
      each_op(p.ops) do |k, a, b|
        case k
        when :own then $own_of[[e.map, e.name, a]] = true
        when :sw then $on[a] ||= "#{e.map} #{e.name}" if OLD_SWITCHES.include?(a)
        when :script
          next if shut_script?(a)
          a.scan(/\$game_switches\[(\d+)\]\s*=(?![=~])\s*(?!false)/) { |m| $on[m[0].to_i] ||= "#{e.map} #{e.name}" if OLD_SWITCHES.include?(m[0].to_i) }
        end
      end } }
  end
  break if [$on.length, $own_of.length] == n
end

#--- ROOMS ---------------------------------------------------------------------
ways = Hash.new { |h, k| h[k] = {} }
scripts = Hash.new { |h, k| h[k] = [] }                                        # map => [[event, script], ...] on pages that can show
WARP = /new_map_id\s*=\s*(\d+)|(?:pf\w*_warp|pfm_warp\w*|transfer_map|pfp_warp|pfp_swap_map|pfm_goto|pf_goto|pfm_transfer\w*)\(\s*(\d+)/
maps.each do |id, evs|
  evs.each { |e| e.pages.each { |p|
    next if !page?(p)
    each_op(p.ops) do |k, a|
      if k == :door then ways[id][a] ||= e.name
      elsif k == :script && !shut_script?(a)
        scripts[id] << [e.name, a]
        a.scan(WARP) { |x, y| ways[id][(x || y).to_i] ||= e.name }
        a.scan(/pf_\w*(?:edge|road|ferry|skiff|lift|barge)\w*\(\s*(\d+)/) { |x| ways[id][x[0].to_i] ||= e.name }
        # a door a puzzle works: the numbers it is handed are maps if they are built
        a.scan(/(?<![\d.])(\d{3})(?![\d.])/) { |x| ways[id][x[0].to_i] ||= e.name + " (?)" if maps[x[0].to_i] && a =~ /pf[mp]?_\w*(?:door|gate|exit|stair|hatch|enter|out|cable|tram|tunnel)/ }
      end
    end } }
end
Dir[File.join(DATA, "../PBS/map_connections*.txt")].each do |f|
  File.foreach(f, encoding: "bom|utf-8") do |l|
    a = l.sub(/#.*/, "").split(",").map(&:strip)
    next if a.length < 4
    ways[a[0].to_i][a[3].to_i] ||= "edge"; ways[a[3].to_i][a[0].to_i] ||= "edge"
  end
end
START = 109
got = { START => nil }
queue = [START]
(EXTRA_WAYS || {}).each { |a, b| b.each { |m, why| ways[a][m] ||= why } }
while (m = queue.shift)
  ways[m].each_key { |n| (got[n] = m; queue << n) if maps[n] && !got.key?(n) }
end
bad = []
names = (load_data("Data/MapInfos.rxdata") rescue {})
spec = Dir[File.expand_path("../../mapgen/specs/*.yaml", __dir__)].map { |f| [f[/(\d+)_/, 1].to_i, File.basename(f, ".yaml").sub(/\A\d+_/, "").tr("_", " ")] }.to_h
nm = lambda { |i| names[i] ? names[i].name : spec[i].to_s }
shut = maps.keys - got.keys
shut.each { |i| bad << "ROOM   #{i} #{nm.call(i)}: nothing a new save can use leads there" if !SHUT.key?(i) }
SHUT.each_key { |i| bad << "ROOM   #{i} is in SHUT, but it can be reached now" if got.key?(i) }

#--- QUESTS --------------------------------------------------------------------
tr = Prismfall::Trials
host = Hash.new { |h, k| h[k] = [] }
runs = Hash.new { |h, k| h[k] = [] }
got.each_key do |id|
  scripts[id].each do |ev, s|
    s.scan(/pf_trial_(?:talk|ready\?)\(\s*:([A-Z0-9_]+)/) { |k| host[k[0]] |= ["#{id} #{ev}"] }
    s.scan(/pf_quest_(?:start|run|complete|step)\w*\(\s*:([A-Z0-9_]+)/) { |k| runs[k[0]] |= ["#{id} #{ev}"] }
    s.scan(/pfm_scene_part\(\s*:([A-Z0-9_]+)/) { |k| runs[k[0]] |= ["#{id} #{ev}"] }
  end
end
# "is that map built" asks our own maps, not the run copy's; the eight singers and the Ring come on the road
alias reach_exists? pbRgssExists?
def pbRgssExists?(f); return f =~ %r{\AData/Map\d+\.rxdata\z} ? File.exist?(File.join(DATA, File.basename(f))) : reach_exists?(f); end
tr::Octave.define_singleton_method(:count) { $game_variables[102].to_i >= 15 ? 8 : 0 } if tr.const_defined?(:Octave)
everything = got.keys.flat_map { |id| scripts[id].map(&:last) }.join("\n")
def pbMessage(*_a); return 0; end                                              # the Registry says when a tier opens
$offered = {}
$on.each_key { |x| $game_switches[x] = true if OLD_SWITCHES.include?(x) && !(Prismfall::Narrative::MIRROR_SWITCHES.key?(x) rescue false) }
(1..23).each do |ch|
  $game_switches[195] = true
  $game_variables[101] = ch <= 4 ? 1 : ch <= 8 ? 2 : ch <= 12 ? 3 : ch <= 16 ? 4 : 5
  $game_variables[102] = ch
  (1..[ch, 20].min).each { |c| $game_variables[149 + c] = 99 }
  $player.badges = Array.new(18) { |i| i < [ch - 1, 18].min }
  $bag.add(:MEGARING) if ch > 16 && !$bag.has?(:MEGARING)
  # after the credits: what the ending itself opens (Core 059), then what somebody live opens. The Registry's tiers (S279,
  # S285) come from Trials 013 as its cards are done. Turning all of S263-S300 on here hid that nothing on a new save ever
  # opened the Distortion Core, and with it Tiers 2 and 3.
  Prismfall::Reboot.open_postgame(:END_RB_OPEN_SKY) if ch > 20
  $game_switches[270] = true if ch > 20 && everything =~ /pf_registry_larch/
  $game_switches[267] = true if ch > 20 && everything =~ /\$game_switches\[267\] = true/
  12.times do
    tr.quest_ids.each do |q|
      h = tr.get(q)
      next if $offered[q] || h[:stub] || tr.state(q) != :available || (h[:chapter] && ch < h[:chapter].to_i)
      $offered[q] = ch
      tr.store[:quests][q] = { :state => :done, :times => 1 }
      tr::Registry.on_quest_done(q)
      tr.store[:points][h[:trial]] = (tr.store[:points][h[:trial]] || 0) + (h[:points] || 0) if h[:trial]
    end
  end
end
plug_text = plug.map { |f| File.read(f, encoding: "utf-8").gsub(/^\s*#.*$/, "") }.join("\n")
rows = Hash.new { |h, k| h[k] = Hash.new { |g, j| g[j] = [] } }                # quest => scene => the talk keys that play it
tr::TALK.each { |key, t| t[:rows].each { |q, _c, sc| rows[q][sc] |= [key.to_s] } }
ok_quest = {}
needs = lambda { |h| Array(h[:requires]) | h[:unlock].to_s.scan(/(?<!!)quest_done\(:(\w+)\)/).flatten.map(&:to_sym) }
(tr.quest_ids.sort_by { |q| needs.call(tr.get(q)).length }).each do |q|
  h = tr.get(q)
  next if h[:stub]
  why = []
  why << "never offered (unlock #{h[:unlock].inspect})" if !$offered[q]
  needs.call(h).each { |r| why << "needs #{r}, which can't be played" if ok_quest[r] == false }
  missing = rows[q].reject { |_sc, ks| ks.any? { |k| host.key?(k) } }
  # :after is small talk; the rest is the quest
  missing = missing.reject { |sc, _ks| %w[after done idle waiting].include?(sc.to_s) }
  # one that no talk row names is started by a map script, or by a plugin (Glass Horizon, the Pavilion, the mats)
  why << "nothing live starts it" if rows[q].empty? && !runs.key?(q.to_s) && plug_text !~ /pf_quest_start\(\s*:#{q}|start\(\s*:#{q}|#{q}\b.*(?:start|begin)/ && !BY_CODE.key?(q) && !q.to_s.start_with?("PG_EP", "PG_CHAIN")
  why << "nobody plays #{missing.map { |sc, ks| "#{sc} (#{ks.join('/')})" }.join(', ')}" if !missing.empty?
  ok_quest[q] = why.empty?
  next if why.empty? && !GONE.key?(q)
  if GONE.key?(q)
    rows[q].each { |sc, ks| ks.each { |k| bad << "QUEST  #{q} is in GONE, but #{host[k].join(', ')} still talks about it (#{k})" if sc == :offer && host.key?(k) && tr::TALK[k.to_sym][:rows].all? { |r| GONE.key?(r[0]) } } }
  end
  if why.empty? then bad << "QUEST  #{q} is in GONE, but it can be played now"
  elsif !GONE.key?(q) then bad << "QUEST  #{q} \"#{h[:title]}\" (ch #{h[:chapter]}, map #{h[:map]}): #{why.join('; ')}" end
end

#--- THINGS --------------------------------------------------------------------
given = {}
item = lambda { |s, from| given[s.to_sym] ||= from }
got.each_key { |id| scripts[id].each { |ev, s| s.scan(/:([A-Z][A-Z0-9]+)\b/) { |k| item.call(k[0], "#{id} #{ev}") } } }
walk = lambda { |o, from| case o
                          when Symbol then item.call(o, from) if o =~ /\A[A-Z0-9]+\z/
                          when Array then o.each { |x| walk.call(x, from) }
                          when Hash then o.each_value { |x| walk.call(x, from) } end }
tr.quest_ids.each { |q| walk.call(tr.get(q)[:reward], "quest #{q}") if ok_quest[q]; walk.call(tr.get(q)[:scenes], "quest #{q}") if ok_quest[q] }
(tr::TRIALS rescue {}).each { |k, t| walk.call(t, "Trial #{k}") }
plug.each { |f| File.read(f, encoding: "utf-8").scan(/(?:pbReceiveItem|\$bag\.add|pbStoreItem)\(\s*:([A-Z0-9]+)/) { |k| item.call(k[0], File.basename(f)) } }
wanted = {}
GameData::Item.each do |i|
  wanted[i.id] = "HM" if i.id =~ /\AHM\d+\z/
end
[:OLDROD, :GOODROD, :SUPERROD, :MEGARING].each { |i| wanted[i] = "tool" if GameData::Item.exists?(i) }
PrismfallMega::STONES.each_key { |i| wanted[i] = "Mega Stone" } if defined?(PrismfallMega::STONES)
PrismfallMega::Z_CRYSTALS.each_key { |i| wanted[i] = "Z-crystal" } if defined?(PrismfallMega::Z_CRYSTALS)
wanted.each do |i, what|
  src = (PrismfallMega::STONES[i] || PrismfallMega::Z_CRYSTALS[i] || {}) rescue {}
  # the table says a quest gives it: then the quest has to be playable
  if src[:source] && tr.get(src[:source]) && !ok_quest[src[:source]] && (given[i].nil? || given[i] == "quest #{src[:source]}") then given.delete(i) end
  given[i] ||= "Trial #{src[:source]}" if src[:how] == :rank && (tr::TRIALS.key?(src[:source]) rescue false)
  next if given[i] || NO_THING.key?(i)
  bad << "THING  #{i} (#{what}): nothing a new save can use gives it (#{[src[:how], src[:map], src[:source]].compact.join(' ')})"
end

#--- FLAGS ---------------------------------------------------------------------
READS = /pfm\?\(\s*:(\w+)|pfm_get\(\s*:(\w+)|pfm_has\?\(\s*:(\w+)|(?:pf_)?choice\(\s*:(\w+)|pf_standing\(\s*:(\w+)|bag\.has\?\(\s*:(\w+)/
SETS = /pfm_set\(\s*:(\w+)|pfm_inc\w*\(\s*:(\w+)|pfm_item\(\s*:(\w+)|pf_mega_stone\(\s*:(\w+)|pf_choose\(\s*:(\w+)|Choices\.make\(\s*:(\w+)|pbReceiveItem\(\s*:(\w+)|pbItemBall\(\s*:(\w+)|bag\.add\(\s*:(\w+)|\[:([A-Z0-9_]+), \d+\]/
has_set = {}
asked = Hash.new { |h, k| h[k] = [] }
plug.each { |f| File.read(f, encoding: "utf-8").scan(SETS) { |a| has_set[a.compact[0]] = true } }
asks = lambda { |t, e| t.to_s.scan(READS) { |a| asked[a.compact[0]] |= ["#{e.map} #{e.name}"] } }
ifs = lambda { |list, e| list.each { |o| (asks.call(o[1][1], e) if o[1][0] == 12; w = way(o[1]); ifs.call(o[2], e) if w != :never; ifs.call(o[3], e) if w != :always) if o[0] == :if } }
got.each_key { |id| maps[id].each { |e| e.pages.each { |p|
  next if !page?(p)
  ifs.call(p.ops, e)
  each_op(p.ops) { |k, a| (a.scan(SETS) { |m| has_set[m.compact[0]] = true }; asks.call(a, e) if !shut_script?(a)) if k == :script } } } }
asked.sort.each do |f, evs|
  next if has_set[f] || FLAG_OK.any? { |k, _why| k === f }
  bad << "FLAG   #{f}: asked for by #{evs.first(3).join(', ')}#{" (+#{evs.length - 3})" if evs.length > 3}, and nothing a new save can use ever sets it"
end

(opt("--host") || "").split(",").each { |k| puts "#{k}: #{(host[k] + runs[k]).join(" | ")}" }
if (w = opt("--why"))
  w = w.to_i
  puts "#{w}: " + (got.key?(w) ? "" : "NOT REACHED. Named by: " + maps.map { |id, evs| evs.map { |e| "#{id} #{e.name}" if e.pages.any? { |p| p.ops.flatten.include?(w) } }.compact }.flatten.uniq.first(8).join(", "))
  while got[w] do puts "   from #{got[w]} by #{ways[got[w]][w]}"; w = got[w]; end
end
puts "old switches something live throws: #{$on.keys.select { |k| OLD_SWITCHES.include?(k) }.sort.map { |k| "S#{k} (#{$on[k]})" }.join(", ")}"
live = $on.keys.select { |k| OLD_SWITCHES.include?(k) }.sort
bad << "WOKEN  new_story_reach_allowed.rb says #{WOKEN.sort.inspect}, it is #{live.inspect}" if live != WOKEN.sort
puts bad
puts "#{got.length} of #{maps.length} maps, #{ok_quest.count { |_q, v| v }} of #{ok_quest.length} quests, #{wanted.length} tools and stones, #{asked.length} flags looked at; #{bad.length} fault(s)"
exit(bad.empty? || ARGV.include?("--list") ? 0 : 1)
