#===============================================================================
# Prismfall Core - headless test of the Pokemon that live on the maps (104_MapLife.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_map_life.rb [map ids]
# On the built maps, with the engine's own Game_Map, Game_Event and Game_Player and a clock of its own: they keep to their
# ways, never stand on anybody or on anything, let you by, answer the button without a word, sleep, bolt, stand still for a
# scene, make room for its actors, live through a save, and clear off on the Ruin Route.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.expand_path("../../maps_out/Plugins/Prismfall Maps/011_Caves.rb", __dir__) if !respond_to?(:pfm_tide_tick, true)      # Gullcry Caves (564) counts your steps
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
ML.define_singleton_method(:cry) { |who, vol| $cries << [who, vol] }
ML.define_singleton_method(:balloon) { |e, kind| $balloons << [e, kind] }
def pbSEPlay(*) = nil
def pbFadeOutIn(*) = yield                     # out of breath in the drowned city (824): the clock here doesn't go while a screen fades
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
  Prismfall::Breath.fill if map_id == 824                          # you come in with your lungs full, as you do in the game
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

# Every square on its way, going round from home
def way_squares(e)
  x, y = e.original_x, e.original_y
  out = { [x, y] => true }
  e.pf_life[:way].each_char { |c| w = ML::WAY[c] or next; x += w[0]; y += w[1]; out[[x, y]] = true }
  return out.keys
end

def them; $game_map.events.values.select { |e| e.pf_life }; end
def one(does, n = 0); them.select { |e| e.pf_life[:does] == does }[n]; end
def gone?(e); e.instance_variable_get(:@erased) ? true : false; end
# (one that's `held` is only half there, and may be seen in a pool: The pool in 858 shows each of them what they'll be)
def ground?(e, x, y); return true if e.pf_life[:does] == :held && $game_map.terrain_tag(x, y).can_surf
  e.pf_life[:does] == :swims ? $game_map.terrain_tag(x, y).can_surf_freely : $game_map.playerPassable?(x, y, 2) || $game_map.playerPassable?(x, y, 4); end
# Squares beside it that you could stand on: [x, y, the way from there to it]
def sides(e)
  [[0, 1, 8], [0, -1, 2], [1, 0, 4], [-1, 0, 6]].map { |dx, dy, d| [e.x + dx, e.y + dy, d] }
    .select { |x, y, d| $game_map.passable?(x, y, d, $game_player) && $game_map.passable?(e.x, e.y, 10 - d, $game_player) && $game_map.events.values.none? { |o| o.x == x && o.y == y } }
end

raw = File.binread(File.join(ROOT, "maps_out", "Data", "Tilesets_prismfall.rxdata"))
have = Marshal.load(raw)
$tilesets = []
(have.is_a?(Hash) ? have.values : have).compact.each { |t| $tilesets[t.id] = t }
# usage: [map ids]  With more than six maps each gets a minute instead of three, and is walked into from two sides instead of four.
MAPS = ARGV.map(&:to_i).reject(&:zero?)
MAPS.concat(Dir[File.join(ROOT, "mapgen", "data", "life", "*.yaml")].map { |f| File.basename(f, ".yaml").to_i }.sort) if MAPS.empty?
LONG = MAPS.length <= 6

begin
  MAPS.each do |id|
    puts "== map #{id}"
    srand(id)
    go(id, 0, 0)
    all = them
    check("somebody lives there, and they're the last events on the map", all.any? && all.map(&:id).min > ($game_map.events.keys - all.map(&:id)).max.to_i, all.length)
    check("to the engine there's nobody there", all.all? { |e| e.through && !e.at_coordinate?(e.x, e.y) && e.list.length == 1 && e.trigger == 0 })
    # a while with nobody about: the screen on each of them in turn, and the rest off it
    bad = []
    taken = ($game_map.events.values - all).to_h { |e| [[e.x, e.y], e.name] }
    went = Hash.new { |h, k| h[k] = {} }
    all.each do |look|
      $game_map.display_x = (look.x - 8) * Game_Map::REAL_RES_X
      $game_map.display_y = (look.y - 6) * Game_Map::REAL_RES_Y
      tick((LONG ? 10_800 : 3600) / all.length) do
        all.each do |e|
          l = e.pf_life
          bad << "#{e.name.split[0, 2].join(' ')} in a trainer's sight" if !l[:pts] && ML.watched?($game_map, e.x, e.y)
          went[e][[e.x, e.y]] = true
          next if l[:pts] || l[:run] || l[:on]                       # (on the sofa: that may be as solid as it likes)
          bad << "#{e.name.split[0, 2].join(' ')} on #{taken[[e.x, e.y]]}" if taken[[e.x, e.y]]
          bad << "#{e.name.split[0, 2].join(' ')} at #{e.x},#{e.y}: nothing to stand on" if !ground?(e, e.x, e.y)
        end
      end
    end
    check("they keep to the ground, or the water, off everything, and out of every trainer's sight", bad.empty?, bad.tally.first(6).inspect)
    # (every square of a way, or as many as there's been time for)
    ways = all.select { |e| e.pf_life[:way] != "" }.to_h { |e| [e, way_squares(e)] }
    lazy = ways.select { |e, w| went[e].length < [w.length, 5].min }.map { |e, w| [e.name[/:(\S+ \d+)/, 1], went[e].length, w.length] }
    still = all.select { |e| e.pf_life[:pts] && ML.curve(e.name, e.pf_life[:pts])[-1][2] > 8 && went[e].length < 4 }
    check("the ones that go anywhere do", lazy.empty? && still.empty?, [lazy, still.map(&:name)].inspect)
    check("and only where they were sent", ways.all? { |e, w| (went[e].keys - w).empty? }, ways.map { |e, w| [e.name[/:(\S+ \d+)/, 1], went[e].keys - w] }.reject { |r| r[1].empty? }.first(4).inspect)
    # (a step more for the ones somebody out walking has moved on)
    off = all.select { |e| e.pf_life[:does] == :grazes }.to_h { |e| [e.name[/:(\S+ \d+)/, 1], went[e].keys.map { |x, y| (x - e.original_x).abs + (y - e.original_y).abs }.max] }
    check("the ones that graze stay about home", off.values.all? { |n| n <= 4 }, off.select { |_k, n| n > 4 }.inspect)
    frozen = all.select { |e| e.pf_life[:does] == :held }
    check("the held ones haven't moved, turned or changed by a hair", frozen.all? { |e| went[e].length == 1 && e.direction == e.pf_life[:face] && e.opacity == 175 && e.pattern.odd? }, frozen.map { |e| [e.name, went[e].keys, e.direction, e.opacity, e.pattern] }.first(3).inspect) if frozen.any?
    strays = all.select { |e| %i[stands sits sleeps bolts].include?(e.pf_life[:does]) && went[e].keys.any? { |x, y| (x - e.original_x).abs + (y - e.original_y).abs > 1 } }
    check("the ones that don't, don't (but for a step out of somebody's way)", strays.empty?, strays.map { |e| [e.name, went[e].keys] }.inspect)

    kin = all.select { |e| e.pf_life[:kin] }.group_by { |e| e.pf_life[:kin] }.values
    near = Hash.new(0); apart = Hash.new(0)
    time = (LONG) ? 3600 : 1500
    tick(kin.empty? ? 0 : time) do
      kin.each do |b|
        b.combination(2) do |p, q|
          far = Math.hypot(p.real_x - q.real_x, p.real_y - q.real_y) / 128
          near[b] += 1.0 / time / b.length if p.pf_life[:pts] && far < 0.7
          home = Math.hypot(p.original_x - q.original_x, p.original_y - q.original_y)
          apart[b] += 1.0 / time / (b.length * (b.length - 1) / 2) if p.pf_life[:way] != "" && p.pf_life[:way] == q.pf_life[:way] && far > home + 4
        end
      end
    end
    call = lambda { |h, n| h.select { |_b, v| v > n }.map { |b, v| [b.map { |e| e.name[/:(\S+ \d+)/, 1] }, v.round(2)] }.inspect }
    check("a family that flies doesn't fly through each other", near.values.all? { |v| v < 0.08 }, call.call(near, 0.08)) if kin.any?
    check("a family that walks the same way stays together", apart.values.all? { |v| v < 0.2 }, call.call(apart, 0.2)) if kin.any?

    # into every one of them, from every side you can get at it, on foot
    slow = []; tried = 0
    all.map(&:id).each do |i|
      (LONG ? 4 : 2).times do |k|
        go(id, 0, 0)
        e = $game_map.events[i]
        next if !%i[stands sits grazes walks sleeps held].include?(e.pf_life[:does])
        s = sides(e)[k]
        next if !s
        x, y = e.x, e.y
        put_me(s[0], s[1], s[2])
        $dir = s[2]
        n = 0
        (tick; n += 1) until [$game_player.x, $game_player.y] == [x, y] || n > 90
        $dir = 0
        tried += 1
        slow << [e.name[/:(\S+ \d+)/, 1], s, n] if n > 60
      end
    end
    check("you're past any of them inside a second (#{tried} ways into them)", slow.empty?, slow.first(5).inspect)
  end

  if (MAPS & [821]).any?
    puts "== the Drownings, one thing at a time"
    srand(1)
    go(821, 31, 14, 4)
    e = one(:stands)
    $game_player.check_event_trigger_there([0, 2])
    tick
    check("spoken to, it turns to you, cries and has a balloon", e.direction == 6 && $cries.last == ["PELIPPER", 80] && $balloons.last[0] == e, [e.direction, $cries.last].inspect)
    check("and nothing's running: you can walk off", !$game_system.map_interpreter.running? && !e.starting)
    tick(240)
    check("then it looks where it was looking", e.direction == 2 || e.pf_life[:hold].to_f > 0, e.direction)

    e.pf_life[:still] = true                         # one that doesn't turn (h.life(..., turns=False))
    $cries.clear; $balloons.clear
    e.direction = e.pf_life[:face] = 8
    tick(600)
    $game_player.check_event_trigger_there([0, 2])
    tick(30)
    check("one that never turns only cries", e.direction == 8 && $cries == [["PELIPPER", 80]] && $balloons.empty?, [e.direction, $cries, $balloons.length].inspect)
    $dir = 4; tick(40); $dir = 0; tick(30)
    check("and doesn't look round when it's moved over, either", e.direction == 8 && e.y != 14, [e.direction, e.x, e.y].inspect)

    # one that's held (the built ones come with their page; here the Kingler is told it is)
    go(821, 0, 0)
    e = them.find { |o| o.pf_life[:who] == "KINGLER" }
    e.instance_variable_set(:@pf_life, ML.read("Life:KINGLER 1 held face=4").tap { |h| e.pf_life_begin(h) })
    e.instance_variable_set(:@step_anime, false)
    x, y, pat = e.x, e.y, e.pattern
    $cries.clear; $balloons.clear
    s = sides(e)[0]
    put_me(s[0], s[1], s[2])
    tick(300)
    said = $game_player.check_event_trigger_there([0, 2])
    tick(30)
    check("a held one doesn't look round, breathe or answer", e.direction == 4 && e.pattern == pat && e.bob_height == 0 && !said && $cries.empty? && $balloons.empty?, [e.direction, e.pattern, said, $cries].inspect)
    $dir = s[2]; n = 0
    (tick; n += 1) until [$game_player.x, $game_player.y] == [x, y] || n > 90
    $dir = 0
    check("you walk through it after one bump, and it hasn't stirred", n <= 45 && [e.x, e.y, e.direction, e.pattern] == [x, y, 4, pat], [n, e.x, e.y].inspect)
    put_me(0, 0)
    npc = $game_map.events.values.find { |o| !o.pf_life && o.character_name != "" && !o.through }
    npc.moveto(x, y - 1); npc.direction = 2; npc.move_down
    tick(40)
    check("nor for anybody who's walked onto it in a scene", [npc.x, npc.y] == [x, y] && [e.x, e.y] == [x, y])
    npc.moveto(0, 1)

    go(821, 31, 14, 4)
    e = one(:sleeps)
    put_me(e.x - 1, e.y, 6)
    tick(30)
    check("asleep it doesn't move", !e.instance_variable_get(:@step_anime))
    $game_player.check_event_trigger_there([0, 2])
    tick(5)
    check("spoken to, it wakes and looks at you", e.instance_variable_get(:@step_anime) && e.direction == 4 && $balloons.last == [e, :dots])
    tick(200)
    check("and goes back to sleep", !e.instance_variable_get(:@step_anime) && e.direction == e.pf_life[:face], [e.direction, e.pf_life, $game_player.x, $game_player.y, e.x, e.y].inspect)
    $dir = 6; tick(40); $dir = 0
    check("walked into, it shuffles over and sleeps on", [e.x, e.y] != [e.original_x, e.original_y] && !e.instance_variable_get(:@step_anime), [e.x, e.y].inspect)
    put_me(e.original_x - 6, e.original_y)
    $game_map.display_x = (e.original_x - 8) * 128; $game_map.display_y = (e.original_y - 6) * 128
    tick(120)
    check("and goes back to its place when you've gone", [e.x, e.y] == [e.original_x, e.original_y], [e.x, e.y].inspect)

    go(821, 43, 17, 6)
    e = one(:bolts)
    tick(60)
    check("four squares off it hasn't seen you", !e.pf_life[:run])
    put_me(44, 17, 6)
    $balloons.clear
    tick(3)
    check("at three it has", e.pf_life[:run] && $balloons == [[e, :exclaim]])
    tick(150)
    check("and it's gone", gone?(e))
    i = e.id
    go(821, 43, 17, 6)
    check("until you come back", !gone?($game_map.events[i]))
    e = $game_map.events[i]
    ML.define_singleton_method(:wings?) { |_who| true }
    tick(60)
    put_me(44, 17, 6)
    tick(60)
    check("one with wings goes up", e.pf_life[:lift] && e.y_offset < -10, e.y_offset)
    tick(120)
    check("and away", gone?(e))
    ML.singleton_class.send(:remove_method, :wings?)
    ML.module_eval { module_function :wings? }
    check("a Doduo has wings and runs; a Wingull doesn't run", !ML.wings?("DODUO") && ML.wings?("WINGULL") && !ML.wings?("KRABBY"))

    # nowhere to step: you go through it
    go(821, 31, 14, 4)
    e = one(:stands)
    e.define_singleton_method(:pf_life_open?) { |*_a| false }
    x, y = e.x, e.y
    $dir = 4; n = 0
    (tick; n += 1) until [$game_player.x, $game_player.y] == [x, y] || n > 90
    $dir = 0
    check("in a gap one square wide you go through it", n <= 45 && [e.x, e.y] == [x, y], n)

    # a swimmer lets the button through the second time
    go(821, 0, 0)
    e = one(:swims)
    put_me(e.x - 1, e.y, 6)
    a = $game_player.check_event_trigger_there([0])
    tick(80)
    put_me(e.x - 1, e.y, 6)
    b = $game_player.check_event_trigger_there([0])
    check("a swimmer answers once, then the button's yours (to surf)", a == true && b == false, [a, b].inspect)

    # a scene
    go(821, 13, 44, 2)
    e = one(:walks)
    runs = false
    $game_system.map_interpreter.define_singleton_method(:running?) { runs }
    runs = true
    k = one(:bolts)
    tick(60)
    was = [e.x, e.y]
    tick(600)
    check("in a scene the walkers stand", [e.x, e.y] == was)
    put_me(k.x - 1, k.y, 6)
    tick(60)
    check("and nobody bolts", !k.pf_life[:run])
    put_me(13, 44, 2)                                # (back to where you can see it)
    tick(2)
    npc = $game_map.events.values.find { |o| !o.pf_life && o.character_name != "" && !o.through }
    npc.moveto(e.x, e.y - 1)
    npc.direction = 2
    npc.move_down
    check("an actor walks onto its square", [npc.x, npc.y] == was)
    tick(30)
    check("and it's got out of the way", [e.x, e.y] != was, [e.x, e.y].inspect)
    npc.moveto(0, 0)
    runs = false
    tick(1200)
    check("and it's back at work after", e.pf_life[:off].empty?, e.pf_life[:off].inspect)

    # a save
    go(821, 13, 44, 2)
    tick(500)
    e = one(:walks)
    before = [e.x, e.y, e.pf_life]
    back = Marshal.load(Marshal.dump($game_map))
    e2 = back.events[e.id]
    # (the harness's own RPG:: objects come back empty from a dump; the game's don't)
    back.instance_variable_set(:@map, $game_map.instance_variable_get(:@map))
    back.events.each { |i, o| %i[@event @page @list].each { |v| o.instance_variable_set(v, $game_map.events[i].instance_variable_get(v)) } }
    check("a save keeps what it was doing", [e2.x, e2.y, e2.pf_life] == before)
    $game_map = back
    $map_factory.maps[0] = back
    $now = 3.0                                       # the game was closed: its clock starts again
    been = {}
    tick(1200) { been[[e2.x, e2.y]] = true }
    check("and it carries on from there", been.length > 3, been.keys.inspect)

    puts "== Ruin"
    go(821, 0, 0, 2, ruin: true)
    check("nothing sleeps", them.none? { |o| o.pf_life[:does] == :sleeps && !gone?(o) })
    e = one(:stands)
    $game_map.display_x = (e.x - 8) * 128; $game_map.display_y = (e.y - 6) * 128
    put_me(e.x + 6, e.y + 1, 4)
    tick(5)
    check("not before you've had a look at them", !e.pf_life[:run])
    tick(60)
    check("they run while you're six squares off", e.pf_life[:run])
    tick(240)
    check("and they're gone", gone?(e))
    w = one(:flies)
    put_me(w.x, w.y)
    tick(60) { put_me(w.x, w.y) if !w.pf_life[:lift] }
    check("even the gulls", w.pf_life[:lift])
    go(821, 0, 0)
    check("on the other road they don't", them.none? { |o| o.pf_life[:shy] && o.pf_life[:does] != :bolts })

    go(821, 48, 40)
    t = Process.clock_gettime(Process::CLOCK_MONOTONIC)
    1200.times { $now += 1 / 60.0; them.each(&:update) }
    puts format("INFO  sixteen of them cost %.3f ms a frame", (Process.clock_gettime(Process::CLOCK_MONOTONIC) - t) / 1.2)
  end
rescue StandardError => e
  check("the suite runs to the end", false, "#{e.class}: #{e.message}\n    #{(e.backtrace || []).first(8).join("\n    ")}")
end
puts "#{$n - $fails.length}/#{$n} checks passed, #{$fails.length} failed"
exit($fails.empty? ? 0 : 1)
