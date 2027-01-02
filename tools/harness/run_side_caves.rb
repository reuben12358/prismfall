#===============================================================================
# Prismfall - headless test of the ways into the side caves, and of the bosses who live in them
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_side_caves.rb
# With the engine's own Game_Map, Game_Event and Game_Player on the built maps: stand below each of the 165 doors and press up, and
# you're in the cave; walk back down and out, and you're on the square you left.  Nothing is asked and nothing is marked.  Then the 46 of
# the Boss Wave: each turns to you, cries, and when it's beaten it goes, without a word of narration (139_Boss_Stage.rb).
#===============================================================================
load File.join(__dir__, "boot.rb")
require "yaml"
load File.expand_path("../../maps_out/Plugins/Prismfall Maps/011_Caves.rb", __dir__) if !respond_to?(:pfm_tide_tick, true)
$fails = []; $n = 0
def check(name, ok, detail = "")
  $n += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end
ROOT = File.expand_path("../..", __dir__)
ML = Prismfall::MapLife
# The harness has the RPG:: classes as bare data: give them their readers
{ RPG::Map => %i[tileset_id width height autoplay_bgm bgm autoplay_bgs bgs encounter_list encounter_step data events], RPG::Event => %i[id name x y pages],
  RPG::Event::Page => %i[condition graphic move_type move_speed move_frequency move_route walk_anime step_anime direction_fix through always_on_top trigger list],
  RPG::Event::Page::Condition => %i[switch1_valid switch2_valid variable_valid self_switch_valid switch1_id switch2_id variable_id variable_value self_switch_ch],
  RPG::Event::Page::Graphic => %i[tile_id character_name character_hue direction pattern opacity blend_type],
  RPG::Tileset => %i[id name tileset_name autotile_names panorama_name panorama_hue fog_name fog_hue fog_opacity fog_blend_type fog_zoom fog_sx fog_sy battleback_name passages priorities terrain_tags],
  RPG::EventCommand => %i[code indent parameters], RPG::MoveRoute => %i[repeat skippable list], RPG::MoveCommand => %i[code parameters] }.each { |k, at|
  at.each { |a| k.class_eval { attr_accessor a if !method_defined?(a) } }
}
Object.send(:alias_method, :__ml_load_data, :load_data)
Object.send(:define_method, :load_data) do |f|
  f =~ /Data\/(Map\d+\.rxdata)/ ? Marshal.load(File.binread(File.join(ROOT, "maps_out", "Data", $1))) : __ml_load_data(f)
end

# A clock that goes when it's told to, a screen, and buttons
$now = 1000.0
module System; def self.uptime; $now; end; end
module Graphics; def self.width; 512; end; def self.height; 384; end; end
$dir = 0
module Input; def self.dir4; $dir; end; end
class NoScene; def spriteset(*) = nil; end
$cries = []; $balloons = []
def pbSEPlay(*) = nil
def pbWild(*) = nil
def pbBattleOnStepTaken(*) = nil                # no wild battles while we look

def go(map_id, x, y, dir = 2, ruin: false)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  Prismfall::Reboot.act1 = true
  pf_choose(:ch12_ruin_ponr, :ruin) if ruin
  $data_tilesets = $tilesets
  $data_common_events = []
  $data_system = Struct.new(:switches).new([])                     # no switch has a name, so none is on: the maps as they first are
  $scene = NoScene.new
  $game_screen = Game_Screen.new
  MapFactoryHelper.class_variable_set(:@@MapConnections, [])       # one map at a time
  $game_map = Game_Map.new
  $map_factory = PokemonMapFactory.allocate
  { :@maps => [$game_map], :@mapIndex => 0, :@fixup => false, :@mapChanged => false }.each { |k, v| $map_factory.instance_variable_set(k, v) }
  $game_map.setup(map_id)
  $game_player = Game_Player.new
  put_me(x, y, dir)
  tick(2)
end

def put_me(x, y, dir = 2)
  $game_player.moveto(x, y)
  $game_player.direction = dir
end

def tick(n = 1)
  n.times do
    $now += 1 / 60.0
    $game_player.update
    $game_map.update
    yield if block_given?
  end
end

raw = File.binread(File.join(ROOT, "maps_out", "Data", "Tilesets_prismfall.rxdata"))
have = Marshal.load(raw)
$tilesets = []
(have.is_a?(Hash) ? have.values : have).compact.each { |t| $tilesets[t.id] = t }

AREAS = YAML.load_file(File.join(ROOT, "design", "content", "optional_areas.yaml"))["areas"]
def pbFadeOutIn(*) = yield
def words(e) = e.instance_variable_get(:@event).pages.flat_map { |p| p.list.select { |c| [355, 655].include?(c.code) }.map { |c| c.parameters[0] } }.join("\n")
# press a way until an event of this name starts: the event, or nil
def press(dir, name, steps = 40)
  $dir = dir; hit = nil
  steps.times { tick(1); hit ||= $game_map.events.values.find { |e| e.name.start_with?(name) && e.starting } ; break if hit }
  $dir = 0
  hit
end
class NoScene; def transfer_player(*) = ($went = [$game_temp.player_new_map_id, $game_temp.player_new_x, $game_temp.player_new_y]); end

puts "== the doors"
bad = Hash.new { |h, k| h[k] = [] }
(ENV["ONLY_BOSSES"] ? [] : AREAS).group_by { |a| a["host"] }.sort.each do |host, here|
  here.each do |a|
    x, y = a["door"]; id = a["id"]
    go(host, x, y + 1, 8)
    bad["you can stand below it"] << id if !$game_map.playerPassable?(x, y + 1, 8) && !$game_map.playerPassable?(x, y + 1, 2)
    e = press(8, "OA way in #{a['name']}")
    if !e then bad["press up and you go in"] << id; next; end
    bad["it has no badge"] << id if !e.character_name.to_s.empty?
    bad["nothing is asked"] << id if words(e) =~ /pbConfirm|pbMessage/
    $went = nil; eval(words(e))
    bad["it leads to its cave"] << id if $went != [id, *a["arrive"]]
    go(id, *a["arrive"], 2)
    bad["you can stand where you arrive"] << id if !$game_map.playerPassable?(*a["arrive"], 2)
    o = press(2, "OA way out", 120)
    if !o then bad["walk back down and you're out"] << id; next; end
    $went = nil; eval(words(o))
    bad["on the square you left"] << id if $went != [host, x, y + 1]
  end
end
["you can stand below it", "press up and you go in", "it has no badge", "nothing is asked", "it leads to its cave", "you can stand where you arrive", "walk back down and you're out", "on the square you left"].each { |w|
  check("#{AREAS.length} doors: #{w}", bad[w].empty?, bad[w].inspect) }

puts "== the ones who live there"
WAVE = File.read(File.join(ROOT, "mapgen", "tools", "place_boss_wave.py")).scan(/^    \("(WAVE_\w+)", (\d+), "(\w+)", (\d+), "([^"]+)", "(\w+)", "(\w+)"\)/)
check("there are 46 of them", WAVE.length == 46, WAVE.length)
module Graphics; def self.update = tick(1); end
module Input; def self.update = nil; end
class RPG::MoveRoute; def initialize; @repeat = false; @skippable = true; @list = []; end; end
class RPG::MoveCommand; def initialize(code = 0, parameters = []); @code = code; @parameters = parameters; end; end
$cried = []; $said = []
def pbMessage(t, *) = ($said << t)
def pf_emote(*) = nil
Prismfall::BossStage.define_singleton_method(:cry) { |s, f| $cried << s }
odd = []; stay = []; quiet = []
WAVE.each do |id, map, sp, _f, title, meet, leave|
  m = Marshal.load(File.binread(File.join(ROOT, "maps_out", "Data", format("Map%03d.rxdata", map.to_i))))
  ev = m.events.values.find { |e| e.name == title }
  odd << title if !ev || !Prismfall::BossStage::MEET.key?(meet.to_sym) || !Prismfall::BossStage::LEAVE.key?(leave.to_sym)
  next if !ev
  quiet << title if ev.pages.any? { |p| p.list.any? { |c| [101, 401].include?(c.code) } }
  go(map.to_i, ev.x, ev.y + 1, 8)
  me = $game_map.events.values.find { |e| e.name == title }
  $cried.clear
  Prismfall::BossStage.meet(me, sp.to_sym, 0, meet.to_sym)
  odd << "#{title} #{me.direction} #{$cried}" if me.direction != 2 || $cried != [sp.to_sym] || [me.x, me.y] != [ev.x, ev.y]
  Prismfall::BossStage.leave(me, leave.to_sym)
  stay << "#{title} #{me.opacity}" if me.opacity != 0
end
check("each turns to you and cries, and stands where it stood", odd.empty?, odd.first(6).inspect)
check("each has gone when it's beaten", stay.empty?, stay.first(6).inspect)
check("not one of them is narrated", quiet.empty? && $said.empty?, quiet.inspect)
puts
puts $fails.empty? ? "ALL PASSED (#{$n} checks)" : "#{$fails.length} of #{$n} FAILED: #{$fails.join('; ')}"
exit($fails.empty? ? 0 : 1)
