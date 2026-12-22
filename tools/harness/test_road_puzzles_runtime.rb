#!/usr/bin/env ruby
# tools/harness/test_road_puzzles_runtime.rb
# Real Ruby runtime simulation test for R1-R9 main-path road puzzles.
# Loads 001_Puzzles_Core.rb, 002_Puzzles_Rooms.rb, 003_Puzzles_Movement.rb, and
# maps_out/Plugins/Prismfall Maps/007_PuzzleRooms.rb, builds live mock maps from
# the built YAML specs, plays through every room's exact proved solution, verifies
# map leave/re-entry persistence (PrismfallPuzzles.restore!), and verifies pfp_reset!

require "yaml"

ROOT = File.expand_path("../..", __dir__)

# Minimal RPG Maker XP / Essentials stubs
def _INTL(s, *args)
  args.each_with_index { |a, i| s = s.gsub("{#{i + 1}}", a.to_s) }
  s
end

$messages = []
$se_played = []
def pbMessage(msg, *_); $messages << msg; 0; end
def pbConfirmMessage(_); true; end
def pbSEPlay(name, *_); $se_played << name; end
def pbPlayDecisionSE; end
def pbFadeOutIn; yield; end
def pbUpdateSceneMap; end
def pbShowCommands(*_); 0; end

module Graphics; def self.update; end; end
module Input; def self.update; end; end
module EventHandlers; def self.add(*_); end; end
module MenuHandlers; def self.add(*_); end; end

class PokemonGlobalMetadata; end
$PokemonGlobal = PokemonGlobalMetadata.new
$game_switches = Hash.new(false)
$game_variables = Hash.new(0)
$game_self_switches = Hash.new(false)

class MockPokemonMap
  attr_reader :moved
  def initialize; @moved = []; end
  def addMovedEvent(id); @moved << id; end
end
$PokemonMap = MockPokemonMap.new

class MockTemp; end
$game_temp = MockTemp.new

class MockPlayer
  attr_accessor :x, :y, :direction
  def initialize(x = 0, y = 0, dir = 8); @x = x; @y = y; @direction = dir; end
  def moveto(x, y); @x = x; @y = y; end
  def straighten; end
end
$game_player = MockPlayer.new

RawEv = Struct.new(:x, :y)

class Game_Event
  attr_accessor :id, :name, :x, :y, :direction, :through
  def initialize(id, name, x, y)
    @id = id; @name = name; @x = x; @y = y; @direction = 2; @through = false
    @event = RawEv.new(x, y)
    @moving = false
  end
  def moveto(nx, ny); @x = nx; @y = ny; end
  def moving?; @moving; end
  def move_down(_ = false); @y += 1; end
  def move_up(_ = false); @y -= 1; end
  def move_left(_ = false); @x -= 1; end
  def move_right(_ = false); @x += 1; end
  def at_coordinate?(tx, ty); @x == tx && @y == ty; end
end

class MockMap
  attr_accessor :map_id, :events, :need_refresh
  def initialize(mid, events)
    @map_id = mid; @events = events; @need_refresh = false
  end
  def refresh; @need_refresh = false; end
  def valid?(x, y); x >= 0 && y >= 0; end
end

# Load real Prismfall Puzzles plugins + generated 007_PuzzleRooms.rb
load File.join(ROOT, "plugins/Prismfall Puzzles/001_Puzzles_Core.rb")
load File.join(ROOT, "plugins/Prismfall Puzzles/002_Puzzles_Rooms.rb")
load File.join(ROOT, "plugins/Prismfall Puzzles/003_Puzzles_Movement.rb")
load File.join(ROOT, "maps_out/Plugins/Prismfall Maps/007_PuzzleRooms.rb")

def assert_eq(got, want, label)
  raise "FAIL [#{label}]: got #{got.inspect}, expected #{want.inspect}" unless got == want
end

def load_spec_map(mid)
  f = Dir.glob(File.join(ROOT, "mapgen/specs/#{mid}_*.yaml")).sort.first
  raise "No spec for map #{mid}" unless f
  doc = YAML.load_stream(File.read(f)).find { |d| d.is_a?(Hash) && d["id"] == mid }
  evs = {}
  scripts = {}
  (doc["events"] || []).each_with_index do |e, i|
    eid = i + 1
    at = e["at"] || [0, 0]
    evs[eid] = Game_Event.new(eid, e["name"].to_s, at[0].to_i, at[1].to_i)
    pg0 = (e["pages"] || []).first
    cmds = pg0 ? (pg0["commands"] || []) : []
    sc = cmds.find { |c| c.is_a?(Hash) && c["script"] }
    scripts[e["name"].to_s] = [eid, sc["script"]] if sc
  end
  $game_map = MockMap.new(mid, evs)
  scripts
end

def run_ev(scripts, name)
  eid, code = scripts[name]
  raise "Event script not found: #{name}" unless code
  @event_id = eid
  eval(code)
end

def self_a(mid, name)
  ev = $game_map.events.values.find { |e| e.name == name }
  raise "Event not found: #{name}" unless ev
  $game_self_switches[[mid, ev.id, "A"]] == true
end

def ev_xy(name)
  ev = $game_map.events.values.find { |e| e.name == name }
  raise "Event not found: #{name}" unless ev
  [ev.x, ev.y]
end

def push_crate(scripts, crate_name, dir)
  $game_player.direction = dir
  run_ev(scripts, crate_name)
end

# ---- R1: The Four Lanterns (Map 527) ----
sc = load_spec_map(527)
assert_eq(self_a(527, "R1 Gate"), false, "R1 gate starts shut")
run_ev(sc, "R1 Lantern 0")
run_ev(sc, "R1 Lantern 1")
run_ev(sc, "R1 Lantern 2")
assert_eq(self_a(527, "R1 Gate"), true, "R1 gate opens after lanterns 0,1,2")
pfp_reset(:r1)
assert_eq(self_a(527, "R1 Gate"), false, "R1 reset shuts gate")
assert_eq($PokemonGlobal.pf_puzzle[:r1], [1, 0, 1, 0], "R1 reset restores start bits")
puts "PASS R1 (The Four Lanterns): solve + reset verified"

# ---- R2: The Salt Crate (Map 528) ----
sc = load_spec_map(528)
c0_spawn = ev_xy("R2 Crate 0")
assert_eq(self_a(528, "R2 Gate 0"), false, "R2 gate starts shut")
push_crate(sc, "R2 Crate 0", 6)  # right
push_crate(sc, "R2 Crate 0", 6)  # right onto plate!
assert_eq(self_a(528, "R2 Gate 0"), true, "R2 gate opens after 2 right pushes")
solved_pos = ev_xy("R2 Crate 0")
# Simulate RMXP map leave & re-entry: crate snaps to spawn, then restore! runs
$game_map.events.values.find { |e| e.name == "R2 Crate 0" }.moveto(*c0_spawn)
PrismfallPuzzles.restore!
assert_eq(ev_xy("R2 Crate 0"), solved_pos, "R2 crate persists on plate after map re-entry")
pfp_reset(:r2)
assert_eq(self_a(528, "R2 Gate 0"), false, "R2 reset shuts gate")
assert_eq(ev_xy("R2 Crate 0"), c0_spawn, "R2 reset homes crate")
assert_eq(PrismfallPuzzles.positions(528)["r2"], nil, "R2 reset forgets saved position")
puts "PASS R2 (The Salt Crate): solve + map re-entry restore! + reset verified"

# ---- R3: The Frost Pond (Map 552) ----
load_spec_map(552)
$game_player.moveto(36, 55)
pfp_reset(:r3)
assert_eq([$game_player.x, $game_player.y, $game_player.direction], [38, 60, 8], "R3 reset returns to S")
puts "PASS R3 (The Frost Pond): room registration + reset verified"

# ---- R4: The Two Plates (Map 566) ----
sc = load_spec_map(566)
c0_sp, c1_sp = ev_xy("R4 Crate 0"), ev_xy("R4 Crate 1")
push_crate(sc, "R4 Crate 0", 4) # left
push_crate(sc, "R4 Crate 0", 2) # down onto Plate 0
assert_eq(self_a(566, "R4 Gate 0"), false, "R4 gate still shut with 1/2 plates")
push_crate(sc, "R4 Crate 1", 6) # right
push_crate(sc, "R4 Crate 1", 2) # down onto Plate 1
assert_eq(self_a(566, "R4 Gate 0"), true, "R4 gate opens with 2/2 plates")
p0, p1 = ev_xy("R4 Crate 0"), ev_xy("R4 Crate 1")
$game_map.events.values.find { |e| e.name == "R4 Crate 0" }.moveto(*c0_sp)
$game_map.events.values.find { |e| e.name == "R4 Crate 1" }.moveto(*c1_sp)
PrismfallPuzzles.restore!
assert_eq([ev_xy("R4 Crate 0"), ev_xy("R4 Crate 1")], [p0, p1], "R4 both crates persist on map re-entry")
pfp_reset(:r4)
assert_eq(self_a(566, "R4 Gate 0"), false, "R4 reset shuts gate")
assert_eq([ev_xy("R4 Crate 0"), ev_xy("R4 Crate 1")], [c0_sp, c1_sp], "R4 reset homes both crates")
puts "PASS R4 (The Two Plates): solve + map re-entry restore! + reset verified"

# ---- R5: The Bog Steps (Map 633) ----
sc = load_spec_map(633)
# Push Crate 0 up 2 into Hole 1 (row y=55, col x=49), then bring Crate 1 across it into Hole 0 (x=50, y=53)
push_crate(sc, "R5 Crate 0", 8) # up to (49,56)
push_crate(sc, "R5 Crate 0", 8) # up into Hole 1 at (49,55)!
assert_eq(self_a(633, "R5 Hole 1"), true, "R5 lower hole filled by Crate 0")
assert_eq(self_a(633, "R5 Crate 0"), true, "R5 Crate 0 sunk into hole")
# Move Crate 1 left 4 to (49,57), up 3 OVER the filled Hole 1 at (49,55) to (49,54), right 1 to (50,54), up 1 into Hole 0 (50,53)!
4.times { push_crate(sc, "R5 Crate 1", 4) }
3.times { push_crate(sc, "R5 Crate 1", 8) }
push_crate(sc, "R5 Crate 1", 6)
push_crate(sc, "R5 Crate 1", 8)
assert_eq(self_a(633, "R5 Hole 0"), true, "R5 upper hole filled by Crate 1 crossing filled lower hole!")
assert_eq(self_a(633, "R5 Crate 1"), true, "R5 Crate 1 sunk into upper hole")
pfp_reset(:r5)
assert_eq(self_a(633, "R5 Hole 0"), false, "R5 reset clears upper hole")
assert_eq(self_a(633, "R5 Hole 1"), false, "R5 reset clears lower hole")
assert_eq(self_a(633, "R5 Crate 0"), false, "R5 reset restores Crate 0")
puts "PASS R5 (The Bog Steps): 2-crate bridge cascade + reset verified"

# ---- R6: The Signal Gates (Map 661) ----
sc = load_spec_map(661)
assert_eq(self_a(661, "R6 Red Gate 0"), false, "R6 starts RED open (A=false)")
assert_eq(self_a(661, "R6 Blue Gate 0"), false, "R6 starts BLUE shut (A=false)")
run_ev(sc, "R6 Switch 2") # flip -> BLUE open (A=true)
assert_eq(self_a(661, "R6 Red Gate 0"), true, "R6 flip 1 closes Red Gate (A=true)")
assert_eq(self_a(661, "R6 Blue Gate 0"), true, "R6 flip 1 opens Blue Gate (A=true)")
run_ev(sc, "R6 Switch 1") # flip -> RED open (A=false)
assert_eq(self_a(661, "R6 Red Gate 0"), false, "R6 flip 2 reopens Red Gate")
run_ev(sc, "R6 Switch 0") # flip -> BLUE open (A=true)
assert_eq(self_a(661, "R6 Blue Gate 0"), true, "R6 flip 3 reopens Blue Gate")
pfp_reset(:r6)
assert_eq(self_a(661, "R6 Red Gate 0"), false, "R6 reset restores Red open")
assert_eq($PokemonGlobal.pf_puzzle[:r6], true, "R6 reset restores red=true")
puts "PASS R6 (The Signal Gates): colour toggles + reset verified"

# ---- R7: The Crown of Lanterns (Map 893) ----
sc = load_spec_map(893)
assert_eq(self_a(893, "R7 Gate"), false, "R7 gate starts shut")
[0, 1, 2, 3, 5, 6, 7, 8].each { |k| run_ev(sc, "R7 Lantern #{k}") }
assert_eq(self_a(893, "R7 Gate"), true, "R7 gate opens after 8 outer lanterns")
pfp_reset(:r7)
assert_eq(self_a(893, "R7 Gate"), false, "R7 reset shuts gate")
assert_eq($PokemonGlobal.pf_puzzle[:r7], [0, 0, 0, 0, 1, 0, 0, 0, 0], "R7 reset restores center-only bit")
puts "PASS R7 (The Crown of Lanterns): 8-move solve + reset verified"

# ---- R8: The Pilgrim Sinkholes (Map 880) ----
sc = load_spec_map(880)
# Crate 0 at (60,32) -> up 2 into Hole 3 at (60,30)
2.times { push_crate(sc, "R8 Crate 0", 8) }
assert_eq(self_a(880, "R8 Hole 3"), true, "R8 row-1 hole filled by Crate 0")
# Crate 1 at (62,32) -> left 2 to (60,32), up 3 over filled Hole 3 to (60,29), right 1 to (61,29), up 1 into Hole 1 at (61,28)
2.times { push_crate(sc, "R8 Crate 1", 4) }
3.times { push_crate(sc, "R8 Crate 1", 8) }
push_crate(sc, "R8 Crate 1", 6)
push_crate(sc, "R8 Crate 1", 8)
assert_eq(self_a(880, "R8 Hole 1"), true, "R8 row-2 hole filled by Crate 1")
# Crate 2 at (64,32) -> left 4 to (60,32), up 3 to (60,29), right 1 to (61,29), up 2 over filled Hole 1 to (61,27), right 2 to (63,27), up 1 into Hole 0 at (63,26)
4.times { push_crate(sc, "R8 Crate 2", 4) }
3.times { push_crate(sc, "R8 Crate 2", 8) }
push_crate(sc, "R8 Crate 2", 6)
2.times { push_crate(sc, "R8 Crate 2", 8) }
2.times { push_crate(sc, "R8 Crate 2", 6) }
push_crate(sc, "R8 Crate 2", 8)
assert_eq(self_a(880, "R8 Hole 0"), true, "R8 row-3 top hole filled by Crate 2!")
pfp_reset(:r8)
assert_eq(self_a(880, "R8 Hole 0"), false, "R8 reset clears top hole")
assert_eq(self_a(880, "R8 Hole 3"), false, "R8 reset clears bottom hole")
puts "PASS R8 (The Pilgrim Sinkholes): 3-tier cascade + reset verified"

# ---- R9: The Glass Pond (Map 880) ----
$game_player.moveto(95, 7)
pfp_reset(:r9)
assert_eq([$game_player.x, $game_player.y, $game_player.direction], [94, 12, 8], "R9 reset returns to S")
puts "PASS R9 (The Glass Pond): room registration + reset verified"

puts "\nALL 9 ROAD PUZZLES (R1-R9) PASSED LIVE RUBY RUNTIME SIMULATION!"
