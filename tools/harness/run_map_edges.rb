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
  go(100, 64, 23)
  x0 = $game_map.display_x
  check("at the edge of Ferrow's Landing the picture stops at the edge", x0 == (68 * 128) - (512 * 4), x0)
  runs = true
  $game_system.map_interpreter.define_singleton_method(:running?) { runs }
  $game_map.start_scroll(6, 4, 4)
  tick(200)
  check("a scene's scroll goes where it's told", $game_map.display_x == x0 + (4 * 128), ($game_map.display_x - x0) / 128.0)
  tick(60)
  check("and stays there while the scene runs", $game_map.display_x == x0 + (4 * 128))
  $game_map.start_scroll(4, 4, 4)
  tick(200)
  check("and comes back the same", $game_map.display_x == x0)
  $game_map.start_scroll(8, 5, 4)
  tick(200)
  runs = false
  tick(120)
  check("one it left somewhere else goes home by itself afterwards", $game_map.display_x == x0 && !gap, [$game_map.display_x - x0, gap].inspect)
  go(146, 45, 8)
  check("Saltmere's harbour (SnapEdges) is as it was", !ME.ours?($game_map))
rescue StandardError => e
  check("the suite runs to the end", false, "#{e.class}: #{e.message}\n    #{(e.backtrace || []).first(8).join("\n    ")}")
end
puts "#{$n - $fails.length}/#{$n} checks passed, #{$fails.length} failed"
exit($fails.empty? ? 0 : 1)
