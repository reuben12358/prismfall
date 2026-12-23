#===============================================================================
# Prismfall Core - headless test of the seventeen Plates over the arena (090_SeventeenPlates.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_seventeen_plates.rb
# Every Plate is its type's own, and Arceus's own form; the three choirs are the last fight's three teams, in the same order; everything
# the scenes ask for runs, in the order the scenes ask, on both routes; and nothing is left on the screen afterwards.
#===============================================================================
load File.join(__dir__, "boot.rb")
$fails = []; $n = 0
def check(name, ok, detail = "")
  $n += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end
ROOT = File.expand_path("../..", __dir__)
SP = Prismfall::SeventeenPlates
Ev = Struct.new(:name, :x, :y)

begin
  Harness.new_game_state
  puts "== what they are"
  bad = SP::PLATES.reject { |item, form, type| GameData::Item.exists?(item) && GameData::Species.get_species_form(:ARCEUS, form).types == [type] }
  check("seventeen, each with Arceus's form of its type", SP::PLATES.length == 17 && bad.empty? && SP::PLATES.map(&:last).uniq.length == 17, bad.inspect)
  teams = Prismfall::Eighteen::TEAMS.map { |n| pbLoadTrainer(:ARCEUS_CHORUS, n, 0).party.map { |p| (p.form > 0) ? GameData::Species.get_species_form(:ARCEUS, p.form).types[0] : (SP::PLATES.find { |x| x[0] == p.item_id } || [0, 0, :NORMAL])[2] } }
  mine = SP::CHOIRS.map { |r| SP::PLATES[r].map(&:last) }
  mine[2] += [:NORMAL]
  check("the three choirs are the last fight's three teams", mine.map(&:sort) == teams.map(&:sort), [mine, teams].inspect)
  check("a colour for each", (SP::PLATES.map(&:last) - SP::COLORS.keys).empty?)

  puts "== what they do"
  $game_map.define_singleton_method(:map_id) { 491 }
  ring = [[6, 6], [8, 5], [10, 5], [14, 5], [16, 5], [18, 6], [19, 8], [19, 10], [19, 12], [18, 14], [16, 15], [14, 15], [10, 15], [8, 15], [6, 14], [5, 12], [5, 10], [5, 8]]
  evs = ring.each_with_index.to_h { |(x, y), i| [i + 1, Ev.new("Pylon #{i + 1}", x, y)] }
  $game_map.define_singleton_method(:events) { evs }
  $game_map.define_singleton_method(:display_x) { 0 }
  $game_map.define_singleton_method(:display_y) { 0 }
  SP.define_singleton_method(:over) { |n, &b| [0.25, 0.5, 0.75, 1.0].each { |k| b.call(k) } }          # no waiting about
  SP.define_singleton_method(:body) { |form, x, y| s = Sprite.new; s.bitmap = Bitmap.new(512, 512); s.opacity = 0; { :sprite => s, :x => x.to_f, :y => y.to_f, :form => form } }
  runs = { "Canon, the Plates given back" => [[:rise], [:cut], [:let_go], [:choir, 0], [:quiet], [:choir, 1], [:quiet], [:choir, 2], [:alone], [:up]],
           "the watch" => [[:there], [:let_go], [:choir, 0], [:quiet], [:choir, 1], [:quiet], [:choir, 2], [:alone], [:back]],
           "seven ways" => [[:there], [:let_go], [:alone], [:seven]],
           "Ruin" => [[:there], [:slam], [:choir, 0], [:quiet], [:choir, 1], [:quiet], [:choir, 2], [:stone]] }
  runs.each do |name, acts|
    err = nil
    states = []
    begin
      acts.each { |a| pf_plates(*a); SP.update; states << [a[0], SP.plates.count { |p| p.sprite.opacity > 0 }] }
    rescue StandardError => e
      err = "#{e.class} #{e.message} #{e.backtrace.first(2).join(' | ')}"
    end
    check("#{name}: #{acts.map(&:first).join(', ')}", err.nil?, err)
    puts "      lit: #{states.map { |a, n| "#{a} #{n}" }.join(', ')}"
    pf_plates(:off)
    check("  and nothing's left", !SP.on?)
  end
  pf_plates(:there)
  $game_map.define_singleton_method(:map_id) { 100 }
  SP.update
  check("leaving the arena clears them, and they're nowhere else", !SP.on? && pf_plates(:rise) == false && !SP.on?)
rescue => e
  check("the test ran to the end", false, "#{e.class}: #{e.message} #{e.backtrace.first(4).join(' | ')}")
end

puts "\n#{$fails.empty? ? "ALL PASSED (#{$n} checks)" : "#{$fails.length} of #{$n} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
