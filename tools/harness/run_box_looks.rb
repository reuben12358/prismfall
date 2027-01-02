#===============================================================================
# Prismfall Puzzles - headless test of what the puzzle boxes look like on the map (009_Puzzles_Boxes.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_box_looks.rb
# Every box is worked through its own solution, and after every step each device on the map has to look like what the box says it is.
#===============================================================================
load File.join(__dir__, "boot.rb")
require "json"
$fails = []; $n = 0
def check(name, ok, detail = "")
  $n += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end
ROOT = File.expand_path("../..", __dir__)
B = PrismfallPuzzles::Box
PLAN = JSON.parse(File.read(File.join(ROOT, "mapgen", "puzzles", "boxes_plan.json")))
LIST = PLAN.is_a?(Array) ? PLAN : (PLAN["boxes"] || PLAN.values)
load File.join(ROOT, "maps_out", "Plugins", "Prismfall Maps", "007_PuzzleRooms.rb") if PrismfallPuzzles::BOXES.empty?
class Thing
  attr_reader :name, :direction, :pattern
  def initialize(n); @name = n; @direction = 2; @pattern = 0; end
end
class MapOf
  attr_accessor :need_refresh, :map_id
  attr_reader :events
  def initialize(names); @events = names.each_with_index.to_h { |n, i| [i + 1, Thing.new(n)] }; end
end
def pbMessage(*) = 0
def pbConfirmMessage(*) = true
def pbSEPlay(*) = nil
def pbReceiveItem(*) = true
def pf_event_gift(*) = true
Harness.new_game_state
ROW = { 2 => 0, 4 => 1, 6 => 2, 8 => 3 }
def rows(id, n); (0...n).map { |i| ROW[$game_map.events.values.find { |e| e.name == "Box #{id} #{i}" }.direction] }; end
wrong = Hash.new { |h, k| h[k] = [] }
LIST.each do |b|
  id = b["id"]; n = b["cells"].length - 1; fam = b["family"]
  $game_map = MapOf.new(["Box #{id} plaque"] + (0...n).map { |i| "Box #{id} #{i}" })
  B.store.delete(:"box_#{id}")
  B.dress(id)
  want = lambda {
    s = B.st(id)[:s]
    case fam
    when "toggle"   then s.dup
    when "dials"    then s.map { |v| v % 4 }
    when "levers"   then s.last(n).map { |v| v == 1 ? 2 : 0 }
    when "sequence" then (0...n).map { |i| B.solved?(id) || b["params"]["order"][0, s[0]].include?(i) ? 1 : 0 }
    else [0] * n
    end
  }
  wrong["as it's found"] << id if rows(id, n) != want.call
  if %w[toggle dials levers sequence].include?(fam)
    b["solution"].each { |k| B.use(id, k); B.dress(id); wrong["after every step"] << id if rows(id, n) != want.call }
    wrong["solved by its own solution"] << id if !B.solved?(id)
    wrong["lamps all lit at the end"] << id if fam == "toggle" && rows(id, n) != [1] * n
    wrong["the tablet has its candles once it's solved"] << id if $game_map.events[1].direction != 4
  end
  wrong["nothing turns to look at you"] << id if fam != "swaps" && fam != "logic" && fam != "riddle" && $game_map.events.values.any? { |e| !e.instance_variable_get(:@direction_fix) }
end
["as it's found", "after every step", "solved by its own solution", "lamps all lit at the end", "the tablet has its candles once it's solved", "nothing turns to look at you"].each { |w|
  check("#{LIST.length} boxes: #{w}", wrong[w].empty?, wrong[w].uniq.first(8).inspect) }
b = LIST.find { |x| x["family"] == "toggle" }; id = b["id"]; n = b["cells"].length - 1
$game_map = MapOf.new(["Box #{id} plaque"] + (0...n).map { |i| "Box #{id} #{i}" })
B.store.delete(:"box_#{id}"); B.use(id, b["solution"][0]); B.reset(id)
check("putting it back puts the lamps back", rows(id, n) == b["params"]["start"], rows(id, n).inspect)
art = LIST.flat_map { |x| [x["sprite"], x["plaque_sprite"]] }.uniq.reject { |s| File.exist?(File.join(ROOT, "graphics", "Characters", "#{s}.png")) }
check("every device has its picture", art.empty?, art.inspect)
puts
puts $fails.empty? ? "ALL PASSED (#{$n} checks)" : "#{$fails.length} of #{$n} FAILED: #{$fails.join('; ')}"
exit($fails.empty? ? 0 : 1)
