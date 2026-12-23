#===============================================================================
# Prismfall Core - headless test of the tipping point (079_TippingPoint.rb, story_zzz_tipping_point.py; design/RUIN_OUTLINE.md)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_tipping_point.rb
# Reuben, 2026-12-22: Ruin is "a culmination of bad decisions that eventually cross a tipping point", with outside help, and
# "at no point in the story does your choice of pokemon at any given time matter". Checks: what weighs, and how much; no way
# over the line without Vex; each offer pays once; every scene is on its map for its chapter, and not in the old story; the
# Veiled Throne lets you take the Plate for yourself only over the line, always lets you save Harlan, and warns about nothing.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

GOT = []
def pbReceiveItem(item, n = 1, *_a); GOT << [item, n]; true; end
def pbMessage(*_a); 0; end

T = Prismfall::Tipping
$fails = []
def check(name, ok, detail = "")
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end

def fresh(choices = {})
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall::Reboot.act1 = true
  GOT.clear
  choices.each { |k, v| pf_choose(k, v) }
end

puts "== the weight"
keys = T::OFFERS.keys
fresh
check("nobody starts with anything on them", T.weight == 0 && !T.tipped?, T.weight)
story = { :ch4_lumen_split => :rush_vault, :ch8_reids_bridge => :let_cross, :ch10_standoff => :hollis }
fresh(story)
check("the story's own worst calls don't get there without Vex", !T.tipped?, T.weight)
(0..5).each do |n|
  fresh(keys.first(n).to_h { |k| [k, :took] })
  check("#{n} of his offers: #{n >= 4 ? 'over' : 'under'} the line", T.tipped? == (n >= 4) && T.count == n, T.weight)
end
fresh(keys.first(3).to_h { |k| [k, :took] }.merge(:ch8_reids_bridge => :let_cross))
check("three, and Reid walks over to them: over", T.tipped?, T.weight)
fresh(keys.first(2).to_h { |k| [k, :took] }.merge(story))
check("two, and every bad call the story had: over", T.tipped?, T.weight)
fresh(keys.to_h { |k| [k, :left] })
check("saying no to all five weighs nothing", T.weight == 0, T.weight)
check("the story's keys and values are real ones", T::STORY.keys.all? { |k, v| Prismfall::Narrative::CHOICES[k] && Prismfall::Narrative::CHOICES[k][:values].include?(v) })

puts "== the pay"
keys.each do |k|
  o = T::OFFERS[k]
  fresh
  m = $player.money
  r = T.take(k)
  first = [r, $player.money - m, GOT.dup]
  again = T.take(k)
  check("#{k} pays what it says, once", first == [true, o[:money], o[:items]] && !again && $player.money - m == o[:money] && GOT == o[:items], first.inspect)
  fresh
  m = $player.money
  T.leave(k)
  check("#{k}: no means no pay, and he doesn't ask again", $player.money == m && GOT.empty? && !T.take(k) && !T.took?(k))
end
check("every item is real", T::OFFERS.values.flat_map { |o| o[:items] }.all? { |i, _n| GameData::Item.exists?(i) })

puts "== on the maps"
data = File.expand_path("../../maps_out/Data", __dir__)
iv = lambda { |o, n| o.instance_variable_get(n) }     # built maps are plain data here (no RPG:: readers)
maps = Hash.new { |h, id| h[id] = iv.call(Marshal.load(File.binread(File.join(data, format("Map%03d.rxdata", id)))), :@events).values }
find = lambda { |id, name| maps[id].find { |x| iv.call(x, :@name) == name } }
conds = lambda { |e| iv.call(e, :@pages).map { |p| c = iv.call(p, :@condition)
  [iv.call(c, :@variable_valid) ? [iv.call(c, :@variable_id), iv.call(c, :@variable_value)] : nil, iv.call(c, :@self_switch_valid) ? iv.call(c, :@self_switch_ch) : nil] } }
text = lambda { |e| iv.call(e, :@pages).flat_map { |p| iv.call(p, :@list).map { |c| iv.call(c, :@parameters).join(" ") } }.join(" ") }
offers = { :vex_lumen => [180, "Lumen", [102, 5], 6], :vex_mirefen => [220, "Mirefen", [155, 3], 7], :vex_cindervault => [240, "Cindervault", [156, 1], 8],
           :vex_verdance => [280, "Verdance", [158, 2], 10], :vex_skyreach => [320, "Skyreach", [160, 2], 12] }
hurt = { :vex_lumen => [220, "Lowlight Nurse", 6, 8], :vex_mirefen => [240, "Mirefen Orderly", 7, 9], :vex_cindervault => [260, "Woman with a Blanket", 8, 10],
         :vex_verdance => [300, "Wendell", 10, 12], :vex_skyreach => [340, "Courier's Girl", 12, 14] }
friends = { "Tessa" => [260, [157, 1], 9], "Juno" => [280, [102, 10], 11], "Roman" => [320, [102, 12], 13] }
names = []
offers.each do |k, (map, n, from, till)|
  e = find.call(map, "RB Vex offer (#{n})")
  names << [map, "RB Vex offer (#{n})"]
  c = e && conds.call(e)
  t = e ? text.call(e) : ""
  check("#{k}: Vex is on #{map} for his chapter, and gone once answered", e && c[1][0] == from && c[2][0] == [102, till] && c[3][1] == "A" &&
        t.include?("Tipping.take(:#{k})") && t.include?("Tipping.leave(:#{k})"), c.inspect)
end
hurt.each do |k, (map, n, from, till)|
  e = find.call(map, "RB #{n}")
  names << [map, "RB #{n}"]
  c = e && conds.call(e)
  check("#{k}: #{n} is on #{map} afterwards, and only if you took it", e && c[1][0] == [102, from] && c[2] == [[102, from], "A"] && c[4][0] == [102, till] &&
        text.call(e).include?("Tipping.took?(:#{k})"), c.inspect)
end
friends.each do |n, (map, from, till)|
  e = find.call(map, "RB #{n} (notices)")
  names << [map, "RB #{n} (notices)"]
  c = e && conds.call(e)
  check("#{n} notices, on #{map}", e && c[1][0] == from && c[2] == [from, "A"] && c[4][0] == [102, till] && text.call(e).include?("Tipping.count >="), c.inspect)
end
Prismfall::Reboot.act1 = false
check("and nobody of them is in the old story", names.all? { |m, n| Prismfall::Reboot.left_out?(m, n) })
species = GameData::Species.keys.map { |s| GameData::Species.get(s).real_name }.uniq.select { |s| s.length > 3 }
said = names.map { |m, n| (e = find.call(m, n)) ? text.call(e) : "" }.join(" ")
check("nobody says a word about what's on your team", !said.match?(/starter|your (partner|team|pok[eé]mon)/i) && species.none? { |s| said.match?(/\b#{Regexp.escape(s)}\b/) },
      species.select { |s| said.match?(/\b#{Regexp.escape(s)}\b/) }.first(5).inspect)

puts "== the Veiled Throne"
strips = maps[349].select { |e| text.call(e).include?("start_ruin_route") }
strips.each do |e|
  list = iv.call(iv.call(e, :@pages)[1], :@list).map { |c| [iv.call(c, :@code), iv.call(c, :@indent), iv.call(c, :@parameters)] }
  asks = list.select { |c, _i, _p| c == 102 }.map { |_c, _i, p| p[0] }
  gate = list.rindex { |c, _i, p| c == 111 && p.join.include?("Tipping.tipped?") }      # the first one is Vex's speech; the last one holds the choices
  fork = gate && list.index.with_index { |(c, i, _p), n| n > gate && c == 411 && i == list[gate][1] }
  over = gate && fork ? list[gate...fork] : []
  under = fork ? list[fork..] : []
  pick = lambda { |l| l.select { |c, _i, _p| c == 102 }.map { |_c, _i, p| p[0] } }
  check("#{iv.call(e, :@name)}: the Plate is only there over the line", gate && pick.call(over) == [["Harlan.", "The Plate, for Ilsa.", "Zygarde.", "The Plate, for me.", "Kneel to Orin."]] &&
        pick.call(under).length == 1 && pick.call(under)[0].length == 4 && over.to_s.include?("start_ruin_route") && !under.to_s.include?("start_ruin_route"), asks.inspect)
  check("  Harlan can be saved either way, nothing is warned about, and the scene ends the chapter once", over.to_s.include?(":ch12_ruin_ponr, :canon") && under.to_s.include?(":ch12_ruin_ponr, :canon") &&
        !list.to_s.include?("WARNING") && list.count { |c, _i, p| c == 122 && p[0] == 102 } == 1)
end
check("all the strips were gated", strips.count { |e| iv.call(e, :@name).start_with?("RB Throne climax") } == 3, strips.map { |e| iv.call(e, :@name) }.inspect)

puts "\n#{$fails.empty? ? 'ALL PASSED' : "#{$fails.length} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
