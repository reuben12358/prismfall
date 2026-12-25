#===============================================================================
# Prismfall Core - headless test of the Ruin Route's patrols (088_RuinPatrols.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_ruin_patrols.rb
# Only on Ruin, only from Chapter 13, only on roads; a bird first and then them; leaving in time works; who they bring, at what
# level, on each difficulty; what they've heard; the third one; and a real battle against a pair.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
$fails = []; $n = 0
def check(name, ok, detail = "")
  $n += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end
ROOT = File.expand_path("../..", __dir__)
RP = Prismfall::RuinPatrols
# The harness has no map metadata of ours: outdoors is what the built game's file says
OUT = File.read(File.join(ROOT, "maps_out", "PBS", "map_metadata_prismfall.txt")).split(/^(?=\[\d+\])/).drop(1).to_h { |b| [b[/\A\[(\d+)/, 1].to_i, b[/^Outdoor = (\w+)/i, 1].to_s.downcase == "true"] }
Meta = Struct.new(:outdoor_map)
class << GameData::MapMetadata
  def try_get(id); return OUT.key?(id) ? Meta.new(OUT[id]) : nil; end
end

def fresh(mode, ch = 13, ruin = true)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(mode)
  $player.badges = Array.new(18) { |i| i < ch - 1 }
  Prismfall::Reboot.act1 = true
  $game_variables[102] = ch
  Prismfall.start_ruin_route(true) if ruin
  pf_choose(:ch12_ruin_ponr, :ruin) if ruin
  RP.forget
end
def at(map_id)
  $game_map.define_singleton_method(:map_id) { map_id }
end

begin
  fresh(:STANDARD)
  roads = OUT.keys.sort.select { |m| RP.road?(m) }
  puts "roads: #{roads.length}"
  raise "no roads" if roads.length < 50

  puts "== when"
  at(roads[0])
  check("on Ruin, Chapter 13", RP.on?)
  fresh(:STANDARD, 12); check("not before the throne", !RP.on?)
  fresh(:STANDARD, 14, false); check("never on the other road", !RP.on?)
  fresh(:STANDARD, 20); check("not in Chapter 20", !RP.on?)
  check("not indoors, and not where the story has an army of its own", !RP.road?(101) && RP::NOT_HERE.none? { |m| RP.road?(m) })

  puts "== the bird, and then them"
  calls = []
  RP.define_singleton_method(:busy?) { false }
  RP.define_singleton_method(:spotted) { @seen = @steps; calls << [:bird, @steps] }
  RP.define_singleton_method(:caught) { calls << [:them, @steps]; book[:done][[$game_map.map_id, chapter]] = true; forget }
  fresh(:STANDARD); at(roads[0]); calls.clear
  300.times { RP.step }
  check("a bird, then twenty-six steps, then them, once", calls.map(&:first) == [:bird, :them] && calls[1][1] - calls[0][1] == RP::COME && calls[0][1].between?(30, 60), calls.inspect)
  300.times { RP.step }
  check("and nobody else on that road this chapter", calls.length == 2)
  $game_variables[102] = 14
  300.times { RP.step }
  check("the next chapter there's a new one", calls.length == 4)
  [1, 2, 3].each { |i| at(roads[i]); 300.times { RP.step } }
  check("two a chapter, and then they keep away", calls.length == 6, calls.inspect)
  fresh(:STANDARD); at(roads[0]); calls.clear
  200.times { RP.step if calls.empty? }
  5.times { RP.step }
  first = calls[0][1]
  at(roads[1]); 5.times { RP.step }
  check("get off the road in time and they don't find you", calls.length == 1)
  200.times { RP.step if calls.length < 2 }
  same_road = [RP::LOOK + (roads[1] * 7) % 21, 12].max
  check("but the next bird comes sooner", calls[1][0] == :bird && calls[1][1] == same_road - 8, [calls, same_road].inspect)

  puts "== who comes"
  bad = []
  seen = Hash.new(0)
  %i[CASUAL STANDARD HARD].each do |mode|
    (13..19).each do |ch|
      roads.each_slice(9).map(&:first).each do |m|
        fresh(mode, ch); at(m)
        cap = Prismfall::LevelCap.current
        t = RP.team
        want = (ch >= 16 && mode != :CASUAL) ? 4 : 3
        bad << "#{ch}/#{m}: #{t.length} of them" if t.length != 2
        bad << "#{ch}/#{m}: #{t.map { |x| x.party.length }.inspect}" if t.any? { |x| x.party.length != want }
        all = t.flat_map(&:party)
        bad << "#{ch}/#{m}: twice the same #{all.map(&:species).tally.select { |_k, v| v > 1 }}" if all.map(&:species).uniq.length != all.length
        lv = { :CASUAL => cap - 8, :STANDARD => cap - 1, :HARD => cap }[mode]
        bad << "#{mode} #{ch}: level #{all.map(&:level).uniq} not #{lv}" if all.map(&:level).uniq != [lv]
        bad << "#{mode} #{ch}: trained" if mode == :CASUAL && all.any? { |p| p.ev.values.sum > 0 || p.iv.values.max > 20 }
        bad << "#{ch}/#{m}: a Mega Stone" if all.any? { |p| p.item&.flags.to_a.include?("MegaStone") }
        bad << "#{ch}/#{m}: a legendary" if all.any? { |p| Prismfall.legendary_species?(p.species) }
        bad << "#{ch}/#{m}: no moves" if all.any? { |p| p.moves.empty? }
        bad << "#{ch}/#{m}: same name twice" if t.map(&:name).uniq.length != t.length
        all.each { |p| seen[p.species] += 1 }
      end
    end
  end
  check("three each to Chapter 15, four each after (three on Casual), at your cap, nobody twice, no Mega Stones (#{seen.length} species seen)", bad.empty?, bad.uniq.first(6).inspect)
  fresh(:STANDARD); at(roads[3])
  check("the same road always has the same patrol", RP.team.flat_map { |t| t.party.map(&:species) } == RP.team.flat_map { |t| t.party.map(&:species) })
  arts = RP::WHO.values.flat_map { |w| w[:who].map(&:first) }.uniq.reject { |t| GameData::TrainerType.exists?(t) }
  check("every uniform is a trainer type", arts.empty?, arts.inspect)
  check("two pairs of lines for every chapter, and no long dashes", (13..19).all? { |c| RP::LINES[c].length == 2 && RP::LINES[c].flatten.length == 4 } &&
        (RP::LINES.values.flatten + RP::HEARD + RP::THIRD + RP::BEATEN).none? { |l| l.include?("\\u2014") || l.include?("--") })

  puts "== what they've heard"
  fresh(:STANDARD, 15); at(roads[5])
  check("nothing yet", RP.heard.nil?)
  RP::HEARD_FROM.times { RP.hit(:FIRE) }; 2.times { RP.hit(:WATER) }
  check("Fire, once it's what you do", RP.heard == :FIRE)
  weak = lambda { |party| party.select { |p| Effectiveness.super_effective_type?(:FIRE, *p.types) } }
  parties = roads.first(40).map { |m| at(m); RP.team.flat_map(&:party) }
  check("whoever minds it is holding the Berry", parties.flatten.none? { |p| weak.call([p]).any? && p.item_id != :OCCABERRY }, parties.flatten.select { |p| weak.call([p]).any? }.map { |p| [p.species, p.item_id] }.first(5).inspect)
  blind = roads.first(40).map { |m| at(m); RP.book[:hits].clear; t = RP.team.flat_map(&:party); RP::HEARD_FROM.times { RP.hit(:FIRE) }; t }
  resists = lambda { |ps| (100.0 * ps.flatten.count { |p| Effectiveness.not_very_effective_type?(:FIRE, *p.types) || Effectiveness.ineffective_type?(:FIRE, *p.types) } / ps.flatten.length).round }
  check("and they send the ones that don't (#{resists.call(blind)}% resist it when nobody's talked, #{resists.call(parties)}% after)", resists.call(parties) > resists.call(blind) + 15)
  Prismfall.set_difficulty(:CASUAL)
  check("not on Casual", RP.heard.nil?)

  puts "== the third one"
  fresh(:STANDARD, 17); at(roads[7])
  RP.book[:beaten] = RP::THIRD_FROM - 2; two = RP.team.length
  RP.book[:beaten] = RP::THIRD_FROM - 1; three = RP.team.length
  Prismfall.set_difficulty(:CASUAL); cas = RP.team.length
  check("from the fourth patrol, and never on Casual", [two, three, cas] == [2, 3, 2], [two, three, cas].inspect)

  puts "== a battle"
  fresh(:STANDARD, 13); at(roads[2])
  strong = %i[MEWTWO DIALGA KYOGRE].map do |sp|
    p = Pokemon.new(sp, 100)
    p.moves = [Pokemon::Move.new(sp == :MEWTWO ? :DAZZLINGGLEAM : (sp == :DIALGA ? :FLASHCANNON : :SURF))]
    p.calc_stats; p.instance_variable_set(:@totalhp, 90_000); p.instance_variable_set(:@hp, 90_000); p.instance_variable_set(:@spatk, 9_000)
    p
  end
  $player.party = strong
  # Who a patrol is comes from the map, the chapter and the player's id (RP.rng), and a new game's id is random: this
  # fight was a different pair every run. Pinned, so a failure can be played again.
  $player.id = 16838
  pt_pair = RP.team          # (not `foes`: the plugins are evaluated at the top level, and one of them has a `foes` there)
  pt_won = nil
  log = Harness.run_battle("ruin_patrol", :seed => 4) { pt_won = RP.fight(pt_pair[0], pt_pair[1]) }
  err = log.errors.map { |e| e[:message] }.join("; ")[0, 300]
  check("two of them at once, to the end, and you can win", pt_won == true && err.empty? && pt_pair.all? { |f| f.party.all?(&:fainted?) }, [pt_won, err, pt_pair.map { |f| f.party.map(&:hp) }].inspect)
  # Six of them, but not six hits every time: a Flame Orb, recoil or a Life Orb can finish one off (5 of 14 ids tried
  # gave five to eight). What must hold is that hits are counted, and only of the types you used.
  check("and what you hit them with is known", RP.book[:hits].values.sum >= 4 && (RP.book[:hits].keys - [:FAIRY, :STEEL, :WATER]).empty?, RP.book[:hits].inspect)
rescue => e
  check("the test ran to the end", false, "#{e.class}: #{e.message} #{e.backtrace.first(4).join(' | ')}")
end

puts "\n#{$fails.empty? ? "ALL PASSED (#{$n} checks)" : "#{$fails.length} of #{$n} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
