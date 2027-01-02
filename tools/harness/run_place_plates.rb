#===============================================================================
# Prismfall Core - headless test of the place-name plates (108_PlacePlates.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_place_plates.rb
#===============================================================================
load File.join(__dir__, "boot.rb")
$fails = []; $n = 0
def check(name, ok, detail = "")
  $n += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end
P = Prismfall::PlacePlates
wide = lambda { |t, small| t.length * (small ? 8 : 11) }              # about what the two fonts come to
say = lambda { |n| P.lines(n, &wide) }
check("a short name is left to the engine", say.call("The Pip").nil?)
check("a district goes under its city", say.call("Skyreach - Lower Gantries") == ["Skyreach", "Lower Gantries"])
check("a long name is written small", say.call("The Cinderglass Barrens") == ["The Cinderglass Barrens"])
check("a longer one on two lines, cut near the middle", say.call("Necropolis of the Electors of Old") == ["Necropolis of the", "Electors of Old"], say.call("Necropolis of the Electors of Old").inspect)
text = File.read(File.expand_path("../../maps_out/PBS/map_metadata_prismfall.txt", __dir__), :encoding => "UTF-8")
names = text.scan(/^\[(\d+)\].*\nName = (.+)$/).map { |i, n| [i.to_i, n.strip] }
over = names.map { |_i, n| [n, (say.call(n) || [n]).map { |l| wide.call(l, !say.call(n).nil?) }.max] }.select { |_n, w| w > P::ROOM + 12 }
check("every one of the #{names.length} names fits", over.empty?, over.first(8).inspect)
M = Struct.new(:name, :outdoor_map, :battle_background)
META = { 515 => M.new("The Count", nil, "rocky"), 246 => M.new("Pyre Keep", nil, "cave1"), 101 => M.new("Ferrow's Landing Pokemon Center", nil, "indoor1") }
GameData::MapMetadata.define_singleton_method(:try_get) { |id| META[id] }
want = { 100 => "HGSS town", 180 => "HGSS city", 520 => "HGSS route", 524 => "HGSS forest", 541 => "HGSS sea", 742 => "HGSS lake", 294 => "HGSS park", 515 => "HGSS cave", 246 => nil, 101 => nil }
got = want.keys.to_h { |i| [i, P.plate_for(i)] }
check("each kind of place has its own plate, and a building the plain one", got == want, got.inspect)
kinds = P::KINDS.values.flatten
check("no map is two kinds of place", kinds.length == kinds.uniq.length, kinds.tally.select { |_k, v| v > 1 }.inspect)
puts
puts $fails.empty? ? "ALL PASSED (#{$n} checks)" : "#{$fails.length} of #{$n} FAILED: #{$fails.join('; ')}"
exit($fails.empty? ? 0 : 1)
