#===============================================================================
# Prismfall Core - headless test of the breath in the drowned city (107_Breath.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_breath.rb
# A step is a step; the bells fill it; the floodgates make it longer; running out puts you by the nearest air there is.  And on the
# built map: every place the air is can be stood on, and everything there is to do is inside one breath of air you can have by then.
#===============================================================================
load File.join(__dir__, "boot.rb")
$fails = []; $n = 0
def check(name, ok, detail = "")
  $n += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end
ROOT = File.expand_path("../..", __dir__)
B = Prismfall::Breath
{ RPG::Map => %i[tileset_id width height autoplay_bgm bgm autoplay_bgs bgs encounter_list encounter_step data events], RPG::Event => %i[id name x y pages],
  RPG::Event::Page => %i[condition graphic move_type move_speed move_frequency move_route walk_anime step_anime direction_fix through always_on_top trigger list],
  RPG::Tileset => %i[id name tileset_name autotile_names panorama_name panorama_hue fog_name fog_hue fog_opacity fog_blend_type fog_zoom fog_sx fog_sy battleback_name passages priorities terrain_tags] }.each { |k, at|
  at.each { |a| k.class_eval { attr_accessor a if !method_defined?(a) } }
}
MAP = Marshal.load(File.binread(File.join(ROOT, "maps_out", "Data", "Map824.rxdata")))
have = Marshal.load(File.binread(File.join(ROOT, "maps_out", "Data", "Tilesets_prismfall.rxdata")))
TS = (have.is_a?(Hash) ? have.values : have).compact.find { |t| t.id == MAP.tileset_id }

# the game's own rule for a square, one side of it at a time
def ok(x, y, bit)
  return false if x < 0 || y < 0 || x >= MAP.width || y >= MAP.height
  [2, 1, 0].each do |z|
    t = MAP.data[x, y, z]
    next if t == 0
    return false if [5, 6, 7, 8, 9].include?(TS.terrain_tags[t])
    next if TS.terrain_tags[t] == 13
    return false if TS.passages[t] & bit != 0 || TS.passages[t] & 0x0f == 0x0f
    return true if TS.priorities[t] == 0
  end
  return true
end
SOLID = MAP.events.values.select { |e| !e.pages[0].graphic.character_name.to_s.empty? && !e.pages[0].through }.map { |e| [e.x, e.y] }
def swim(from)
  d = { from => 0 }; q = [from]
  while (c = q.shift)
    [[0, 1, 1, 8], [-1, 0, 2, 4], [1, 0, 4, 2], [0, -1, 8, 1]].each do |dx, dy, out, into|
      n = [c[0] + dx, c[1] + dy]
      next if d[n] || SOLID.include?(n) || !ok(*c, out) || !ok(*n, into)
      d[n] = d[c] + 1; q << n
    end
  end
  d
end

class FakeMap; attr_accessor :map_id; def update; end; end
class FakePlayer
  attr_accessor :x, :y, :direction, :move_route_forcing
  def moveto(x, y); @x = x; @y = y; end
  def straighten; end
end
$sounds = []
def pbSEPlay(n, *) = $sounds << n
def pbFadeOutIn(*) = yield
def pbMapInterpreterRunning? = $running
$mode = :STANDARD
Prismfall::Difficulty.define_singleton_method(:casual?) { $mode == :CASUAL }
def fresh(map = 824)
  $game_switches = Hash.new(false); $game_variables = Hash.new(0); $running = false
  $game_map = FakeMap.new; $game_map.map_id = map; $game_player = FakePlayer.new; $game_player.moveto(24, 23); B.fill
end

puts "== the number"
fresh
check("thirty steps, and a step is one", B.left == 30 && (B.step; B.left == 29))
5.times { B.step }; B.fill
check("a bell fills it", B.left == 30)
7.times { B.step }; $game_variables[571] = 30; B.step
check("so does one that only writes its number", B.left == 29)
$mode = :CASUAL; fresh; check("forty-five on Casual", B.full == 45 && B.left == 45); $mode = :STANDARD
fresh; B::GATES.each { |s| $game_switches[s] = true }
check("ten more for every floodgate", B.full == 60)
fresh; $running = true; B.step; $running = false; a = B.left; $game_player.move_route_forcing = true; B.step; $game_player.move_route_forcing = false
check("a scene doesn't use your air", a == 30 && B.left == 30)
fresh(823); B.step; check("nor does anywhere else", $game_variables[571] == 30)

puts "== running out"
fresh; $game_player.moveto(18, 40); 30.times { B.step }
check("you come to at the nearest air there is, with your lungs full", [[$game_player.x, $game_player.y], B.left] == [[16, 48], 30], [$game_player.x, $game_player.y, B.left].inspect)
fresh; $game_player.moveto(38, 33); $game_variables[571] = 1; B.instance_variable_set(:@seen, 1); B.step
check("  and not at a bell with nothing in it", [$game_player.x, $game_player.y] != [38, 30], [$game_player.x, $game_player.y].inspect)
$game_switches[571] = true; $game_player.moveto(38, 33); $game_variables[571] = 1; B.instance_variable_set(:@seen, 1); B.step
check("  which has some once the west bell's is let go", [$game_player.x, $game_player.y] == [38, 30])
$sounds.clear; fresh; 29.times { B.step }
check("you hear the last of it", $sounds.length == B::LOW, $sounds.length)

puts "== the swims, on the map as it's built"
far = Hash[B::AIR.map { |n, a| [n, swim(a[0])] }]
check("every one of them is somewhere you can stand and get on from", far.values.all? { |d| d.length > 1000 }, far.map { |n, d| [n, d.length] }.inspect)
near = lambda { |d, e| [[0, 0], [0, 1], [0, -1], [1, 0], [-1, 0]].map { |a, b| d[[e.x + a, e.y + b]] }.compact.min }
early = %i[dive_bell west cloister halls aqueduct middle]
late = MAP.events.values.reject { |e| e.name.start_with?("Life") }.map { |e| [e.name, (early.map { |n| near.call(far[n], e) }.compact.min || 999)] }
check("everything in the city is inside one breath of air you can have without a single floodgate (the longest is #{late.map(&:last).max})", late.all? { |_n, d| d < 30 }, late.select { |_n, d| d >= 30 }.inspect)
w = MAP.events.values.find { |e| e.name.start_with?("West Air Bell") }; m = MAP.events.values.find { |e| e.name.start_with?("Middle Spire") }; t = MAP.events.values.find { |e| e.name.start_with?("Teach") }
d = far[:west]
check("the way in goes as the bells say: #{near.call(far[:dive_bell], w)} to the west bell, #{near.call(d, m)} on to the middle one, #{near.call(far[:middle], MAP.events.values.find { |e| e.name.start_with?('Portal') })} up to the halls",
      near.call(far[:dive_bell], w) < 30 && near.call(d, m) < 30 && MAP.events.values.select { |e| e.name.start_with?("Portal") }.map { |e| near.call(far[:middle], e) }.min < 30)
check("but not straight from the winch to the cloister (#{near.call(far[:dive_bell], t)}): that's what the west bell's for", near.call(far[:dive_bell], t) > 30)
puts
puts $fails.empty? ? "ALL PASSED (#{$n} checks)" : "#{$fails.length} of #{$n} FAILED: #{$fails.join('; ')}"
exit($fails.empty? ? 0 : 1)
