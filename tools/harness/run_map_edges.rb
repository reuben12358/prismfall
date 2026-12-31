#===============================================================================
# Prismfall Core - headless test of the camera at the edges of maps (105_MapEdges.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_map_edges.rb [map ids]
# On the built maps, joined as they are: nowhere you can stand is there a gap in the picture; you're never at its rim; walking
# over every seam the picture never jumps; a scene's own scroll is left alone; maps with SnapEdges, and dark ones, are as they were.
#===============================================================================
load File.join(__dir__, "boot.rb")
$fails = []; $n = 0
def check(name, ok, detail = "")
  $n += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end
ROOT = File.expand_path("../..", __dir__)
ME = Prismfall::MapEdges
{ RPG::Map => %i[tileset_id width height autoplay_bgm bgm autoplay_bgs bgs encounter_list encounter_step data events], RPG::Event => %i[id name x y pages],
  RPG::Tileset => %i[id name tileset_name autotile_names panorama_name panorama_hue fog_name fog_hue fog_opacity fog_blend_type fog_zoom fog_sx fog_sy battleback_name passages priorities terrain_tags] }.each { |k, at|
  at.each { |a| k.class_eval { attr_accessor a if !method_defined?(a) } }
}
$raw = {}
def raw(id); return $raw[id] ||= Marshal.load(File.binread(File.join(ROOT, "maps_out", "Data", format("Map%03d.rxdata", id)))).tap { |m| m.events = {} }; end      # the ground only
Object.send(:alias_method, :__me_load_data, :load_data)
Object.send(:define_method, :load_data) { |f| f =~ /Data\/Map(\d+)\.rxdata/ ? raw($1.to_i) : __me_load_data(f) }
$now = 1000.0
module System; def self.uptime; $now; end; end
module Graphics; def self.width; 512; end; def self.height; 384; end; end
$dir = 0
module Input; def self.dir4; $dir; end; end
class NoScene; def spriteset(*) = nil; end
def pbSEPlay(*) = nil
def pbBattleOnStepTaken(*) = nil
def pbAutoplayOnTransition(*) = nil
%i[on_enter_map on_leave_map].each { |k| EventHandlers.define_singleton_method(:"quiet_#{k}") { nil } }
class << EventHandlers
  alias __me_trigger trigger
  def trigger(ev, *a); return if %i[on_enter_map on_leave_map on_map_or_spriteset_change on_game_map_setup].include?(ev); __me_trigger(ev, *a); end
end

have = Marshal.load(File.binread(File.join(ROOT, "maps_out", "Data", "Tilesets_prismfall.rxdata")))
$tilesets = []
(have.is_a?(Hash) ? have.values : have).compact.each { |t| $tilesets[t.id] = t }
# the game's own joins, turned into the engine's
joins = File.readlines(File.join(ROOT, "maps_out", "PBS", "map_connections_prismfall.txt"), :encoding => "UTF-8").map { |l| l.sub(/#.*/, "").strip }.reject(&:empty?).map { |l| l.split(",") }
SEAMS = joins.map { |a, da, oa, b, db, ob| [a.to_i, da[0], oa.to_i, b.to_i, db[0], ob.to_i] }
edge = lambda { |id, d, o| m = raw(id); { "N" => [o, 0], "S" => [o, m.height], "W" => [0, o], "E" => [m.width, o] }[d] }
conns = []
SEAMS.each do |a, da, oa, b, db, ob|
  c = [a, *edge.call(a, da, oa), b, *edge.call(b, db, ob)]
  [a, b].each { |i| (conns[i] ||= []) << c }
end
MapFactoryHelper.class_variable_set(:@@MapConnections, conns)

# the game's own map metadata (the run folder has the base project's)
META = {}
File.foreach(File.join(ROOT, "maps_out", "PBS", "map_metadata_prismfall.txt"), :encoding => "UTF-8") do |l|
  if l =~ /\A\[(\d+)\]/ then META[$last = $1.to_i] = { :snap_edges => false, :dark_map => false }
  elsif l =~ /\ASnapEdges\s*=\s*true/i then META[$last][:snap_edges] = true
  elsif l =~ /\ADarkMap\s*=\s*true/i then META[$last][:dark_map] = true
  end
end
MetaData = Struct.new(:snap_edges, :dark_map)
class << GameData::MapMetadata
  alias __me_try_get try_get
  def try_get(id); return __me_try_get(id) if !META[id]; return MetaData.new(META[id][:snap_edges], META[id][:dark_map]); end
end

def go(id, x, y, dir = 2)
  if !$ready
    Harness.new_game_state
    $prismfall = Prismfall::SaveState.new
    $data_tilesets = $tilesets
    $data_common_events = []
    $data_system = Struct.new(:switches).new([])
    $scene = NoScene.new
    $game_screen = Game_Screen.new
    $game_player = Game_Player.new
    $ready = true
  end
  $map_factory = nil
  $game_map = Game_Map.new
  $game_map.setup(id)
  $map_factory = PokemonMapFactory.allocate
  { :@maps => [$game_map], :@mapIndex => 0, :@fixup => false, :@mapChanged => false }.each { |k, v| $map_factory.instance_variable_set(k, v) }
  $game_player.instance_variable_set(:@move_timer, nil)
  $game_player.moveto(x, y)
  $game_player.direction = dir
  tick(2)
end

def tick(n = 1)
  n.times do
    $now += 1 / 60.0
    $game_player.update
    $map_factory.maps.each(&:update)
    $map_factory.updateMapsInternal
    yield if block_given?
  end
end

def gap; ME.gap(ME.ground($game_map), $game_map.display_x, $game_map.display_y); end
def me; return [($game_player.real_x - $game_map.display_x) / 128.0, ($game_player.real_y - $game_map.display_y) / 128.0]; end
def walk?(m, x, y); m.valid?(x, y) && m.playerPassable?(x, y, 2); end

begin
  ids = ARGV.map(&:to_i).reject(&:zero?)
  ids = Dir[File.join(ROOT, "mapgen", "natural", "drawn", "*.py")].filter_map { |f| f[/_(\d+)\.py\z/, 1]&.to_i }.sort if ids.empty?
  puts "== standing still on #{ids.length} maps"
  holes = {}; rim = {}; none = 0
  ids.each do |id|
    go(id, 0, 0)
    next none += 1 if !ME.ours?($game_map)
    rects = ME.ground($game_map)
    m = $game_map
    m.height.times do |y|
      m.width.times do |x|
        next if !walk?(m, x, y)
        cx, cy = (x * 128) - Game_Player::SCREEN_CENTER_X, (y * 128) - Game_Player::SCREEN_CENTER_Y
        next if !ME.gap(rects, cx, cy)                                # (in the middle of the map there's nothing to do)
        nx, ny = ME.keep_in(m, cx, cy)
        g = ME.gap(rects, nx, ny)
        (holes[id] ||= []) << [x, y, ((g[2] - g[0]) / 128.0).round(1), ((g[3] - g[1]) / 128.0).round(1)] if g
        (rim[id] ||= []) << [x, y] if (nx - cx).abs > ME::LEAN_X || (ny - cy).abs > ME::LEAN_Y
      end
    end
  end
  puts "INFO  #{none} of them have SnapEdges or are dark"
  bad = holes.select { |_i, h| h.length > 0 }
  puts "INFO  still a gap: " + bad.map { |i, h| "#{i} #{h.length} e.g. #{h[h.length / 2].inspect}" }.join("; ") if bad.any?
  check("nowhere you can stand is there a gap in the picture", bad.empty?, bad.map { |i, h| [i, h.length] }.inspect)
  check("and you're never at the rim of it", rim.empty?, rim.map { |i, r| [i, r.length] }.inspect)

  puts "== over the seams"
  jumps = []; crossed = 0; out = []
  step = { "N" => [0, -1, 8], "S" => [0, 1, 2], "W" => [-1, 0, 4], "E" => [1, 0, 6] }
  SEAMS.each do |a, da, oa, b, _db, ob|
    next if !ids.include?(a) && !ids.include?(b)
    [[a, da, oa, b, ob], [b, { "N" => "S", "S" => "N", "E" => "W", "W" => "E" }[da], ob, a, oa]].each do |from, d, of, to, ot|
      f, t = raw(from), raw(to)
      go(from, 0, 0)
      dx, dy, dir = step[d]
      along = (dx == 0) ? (0...f.width) : (0...f.height)
      ways = along.map { |i| (dx == 0) ? [i, (d == "N") ? 0 : f.height - 1] : [(d == "W") ? 0 : f.width - 1, i] }
      tm = Game_Map.new.tap { |g| g.instance_variable_set(:@map_id, to); g.instance_variable_set(:@map, t); g.updateTileset; g.instance_variable_set(:@events, {}) }
      ways.select! do |x, y|
        i = ((dx == 0) ? x : y) - of + ot
        there = (dx == 0) ? [i, (d == "N") ? t.height - 1 : 0] : [(d == "W") ? t.width - 1 : 0, i]
        (0..3).all? { |k| walk?($game_map, x - (dx * k), y - (dy * k)) } && (0..3).all? { |k| walk?(tm, there[0] + (dx * k), there[1] + (dy * k)) }
      end
      next if ways.empty?
      x, y = ways[ways.length / 2]
      go(from, x - (dx * 3), y - (dy * 3), dir)
      tick(20)
      was = me
      most = 0
      $dir = dir
      tick(110) do
        now = me
        most = [most, (now[0] - was[0]).abs, (now[1] - was[1]).abs].max
        was = now
        out << [from, to] if !now[0].between?(0, 15) || !now[1].between?(0, 11)
      end
      $dir = 0
      tick(80)
      crossed += 1 if $game_map.map_id == to
      jumps << [from, to, most.round(2)] if most > 0.45
      (holes[[from, to]] ||= []) << gap if gap && bad[to].nil?
    end
  end
  check("every one of them can be walked (#{crossed} ways)", crossed > 0)
  check("the picture never jumps: you don't move more than half a square on it from one frame to the next", jumps.empty?, jumps.first(12).inspect)
  check("and you never leave it", out.empty?, out.uniq.inspect)

  puts "== scenes"
  # A scene's picture and the one shown, in squares from the top left of the map
  sq = lambda { |v| (v / 128.0).round(2) }
  shown = lambda { [sq.call($game_map.display_x), sq.call($game_map.display_y)] }
  cam = lambda { $game_map.pf_cam.map { |v| sq.call(v) } }
  on = lambda { |x, y| [x - 7.5, y - 5.5] }                      # the picture with that square in the middle of it
  $worst = 0.0; $gaps = 0
  # Whatever a scene does, frame by frame: no gap, and what's shown never moves further than the scene's picture did (plus a hair)
  watch = lambda do
    v0, d0 = $game_map.pf_cam, [$game_map.display_x, $game_map.display_y]
    proc do
      v1, d1 = $game_map.pf_cam, [$game_map.display_x, $game_map.display_y]
      over = [(d1[0] - d0[0]).abs - (v1[0] - v0[0]).abs, (d1[1] - d0[1]).abs - (v1[1] - v0[1]).abs].max
      $worst = [$worst, over].max
      $gaps += 1 if gap
      v0, d0 = v1, d1
    end
  end
  runs = false
  $game_system.map_interpreter.define_singleton_method(:running?) { runs }
  Object.send(:define_method, :pbUpdateSceneMap) { $game_temp.in_mini_update = true; tick(1, &$watching); $game_temp.in_mini_update = false }
  eval(File.read(File.join(ROOT, "mapgen", "ruby", "016_Staging.rb"))[/^def pfm_pan_home.*?^end\n/m])
  scroll = lambda { |dir, n, speed = 4| $game_map.start_scroll(dir, n, speed); pbWait(0.05) while $game_map.scrolling? }
  scene = lambda do |x, y, &blk|
    runs = false
    go(100, x, y)
    $watching = watch.call
    runs = true
    blk.call
  end

  # Ferrow's Landing is 68 wide with nothing to the east: at 64,23 the picture leans in four and a half squares
  scene.call(64, 23) do
    home = shown.call
    check("a scene beside an edge begins on the leaned picture, and its own picture is on the player", home == [52.0, 17.5] && cam.call == on.call(64, 23), [home, cam.call].inspect)
    scroll.call(6, 4)
    check("a pan out over the edge of the world doesn't move", shown.call == home && cam.call == on.call(68, 23), [shown.call, cam.call].inspect)
    scroll.call(4, 4)
    check("and the pan back is where it began", shown.call == home && cam.call == on.call(64, 23), [shown.call, cam.call].inspect)
    scroll.call(4, 10)
    check("ten squares the other way ends where its author framed it: ten squares from the player", shown.call == on.call(54, 23), shown.call.inspect)
    scroll.call(6, 10)
    check("and back again is the leaned picture", shown.call == home && cam.call == on.call(64, 23), [shown.call, cam.call].inspect)
    xs = []
    $game_map.start_scroll(2, 8, 4)
    (pbWait(0.02); xs << [$game_map.display_x, ($game_map.display_y - $game_map.pf_cam[1]).abs <= 0.5]) while $game_map.scrolling?
    check("a pan along the edge goes along it: all the way down, and never off it", shown.call == [52.0, 25.5] && xs.uniq == [[52 * 128, true]], [shown.call, xs.uniq.first(3)].inspect)
    scroll.call(8, 8)
    # as the Bride Grove's scenes have it
    dx = 50 - $game_player.x; dy = 30 - $game_player.y
    $game_map.start_scroll(dx > 0 ? 6 : 4, dx.abs, 5) if dx != 0
    pbWait(0.05) while $game_map.scrolling?
    $game_map.start_scroll(dy > 0 ? 2 : 8, dy.abs, 5) if dy != 0
    pbWait(0.05) while $game_map.scrolling?
    check("a scroll worked out from where the player stands lands on its square", shown.call == on.call(50, 30), shown.call.inspect)
    pfm_pan_home(20)
    check("pfm_pan_home is the leaned picture, with the scene's own back on the player", shown.call == home && cam.call == on.call(64, 23), [shown.call, cam.call].inspect)
    scroll.call(4, 6, 5)
    check("so the next scroll sets out from the player again", shown.call == on.call(58, 23), shown.call.inspect)
    pbScrollMapTo(40, 30)
    check("pbScrollMapTo puts its square in the middle", shown.call == on.call(40, 30), shown.call.inspect)
    pbScrollMapTo(66, 23)
    check("or as near the middle as the edge lets it", shown.call == [52.0, 17.5] && cam.call == on.call(66, 23), [shown.call, cam.call].inspect)
    pbScrollMapTo(30, 20, 0)
    check("at once, when it's told to", shown.call == on.call(30, 20), shown.call.inspect)
    pbScrollMapToPlayer
    check("pbScrollMapToPlayer is the leaned picture", shown.call == home && cam.call == on.call(64, 23), [shown.call, cam.call].inspect)
    # a scene with a camera of its own (Cutscenes 017): it notes the picture it found, drives display_x itself, and puts it back
    found = [$game_map.display_x, $game_map.display_y]
    20.times { |i| $game_map.display_x = found[0] - (i * 40); $game_map.display_y = found[1] + (i * 24); tick(1, &$watching) }
    $game_map.display_x = found[0]
    $game_map.display_y = found[1]
    tick(2, &$watching)
    check("a picture put back as it was found is the player's again", shown.call == home && cam.call == on.call(64, 23), [shown.call, cam.call].inspect)
    scroll.call(4, 10)
    check("and a scroll after that is framed from the player", shown.call == on.call(54, 23), shown.call.inspect)
    pfm_pan_home(10)
    # the player walks on in the scene
    3.times { $game_player.move_left; tick(20, &$watching) }
    check("walking on in a scene, the scene's picture goes too", $game_player.x == 61 && cam.call == on.call(61, 23) && shown.call == home, [$game_player.x, cam.call, shown.call].inspect)
    3.times { $game_player.move_left; tick(20, &$watching) }
    check("and what's shown goes when there's room to", $game_player.x == 58 && shown.call == on.call(58, 23), [$game_player.x, shown.call].inspect)
    scroll.call(8, 5)
    runs = false
    tick(10, &$watching)
    check("a scene that ends with the picture somewhere else: it stays a moment", shown.call == on.call(58, 18), shown.call.inspect)
    tick(150) { $gaps += 1 if gap }
    check("and then comes home by itself", shown.call == on.call(58, 23), shown.call.inspect)
    $dir = 4; tick(60, &$watching); $dir = 0; tick(20, &$watching)
    check("and is the player's again", $game_player.x < 58 && shown.call == on.call($game_player.x, 23) && !$game_map.pf_cam_held?, [shown.call, $game_player.x].inspect)
  end
  check("in all of that there was never a gap in the picture", $gaps == 0, $gaps)
  check("and it never moved further in a frame than the scene moved it", $worst <= 9, $worst.round(1))

  # In the middle of the map nothing is any different from the engine
  scene.call(34, 30) do
    scroll.call(4, 5)
    a = shown.call
    scroll.call(8, 3, 5)
    b = shown.call
    pbScrollMapTo(40, 26)
    c = shown.call
    pfm_pan_home(20)
    check("away from every edge a scene's pans are the engine's own", [a, b, c, shown.call] == [on.call(29, 30), on.call(29, 27), on.call(40, 26), on.call(34, 30)], [a, b, c, shown.call].inspect)
  end
  # A scene that never touches the picture
  scene.call(60, 23) do
    4.times { $game_player.move_right; tick(20, &$watching) }
    check("a scene that never moves the picture: it leans as you're walked along", $game_player.x == 64 && shown.call == [52.0, 17.5] && !$game_map.pf_cam_held?, [$game_player.x, shown.call].inspect)
  end
  # A cut
  scene.call(64, 23) do
    $game_player.center(20, 40)
    tick(5, &$watching)
    check("a cut to somewhere else stays there for the scene", shown.call == on.call(20, 40), shown.call.inspect)
    $game_player.moveto(10, 5)
    tick(5, &$watching)
    check("and putting the player down somewhere brings it with them", shown.call == [2.5, 0.0], shown.call.inspect)
  end
  runs = false
  go(146, 45, 8)
  check("Saltmere's harbour (SnapEdges) is as it was", !ME.ours?($game_map))
rescue StandardError => e
  check("the suite runs to the end", false, "#{e.class}: #{e.message}\n    #{(e.backtrace || []).first(8).join("\n    ")}")
end
puts "#{$n - $fails.length}/#{$n} checks passed, #{$fails.length} failed"
exit($fails.empty? ? 0 : 1)
