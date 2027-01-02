#===============================================================================
# Prismfall Core - headless test of the people on the road who come back on the Ruin Route (089_RuinReturns.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_ruin_returns.rb
# Read off the built maps: every road trainer in a robbed land comes back, and nobody else; when each Plate is gone; who they bring,
# at what level, on each difficulty; two at once; they rob you back, and take rubbish too; and they go home for good.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
load File.expand_path("../../maps_out/Plugins/Prismfall Maps/006_MapStory.rb", __dir__) if !respond_to?(:pfm_set, true)      # pfm?, pfm_set
require "json"
$fails = []; $n = 0
def check(name, ok, detail = "")
  $n += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end
ROOT = File.expand_path("../..", __dir__)
RR = Prismfall::RuinReturns
# The harness has the RPG:: classes as bare data: give them their readers
{ RPG::Map => %i[events], RPG::Event => %i[id name x y pages], RPG::Event::Page => %i[condition graphic move_type move_speed move_frequency move_route through trigger list],
  RPG::Event::Page::Condition => %i[switch1_valid switch1_id], RPG::EventCommand => %i[code indent parameters], RPG::MoveRoute => %i[repeat skippable list],
  RPG::MoveCommand => %i[code parameters] }.each { |k, at| at.each { |a| k.class_eval { attr_accessor a if !method_defined?(a) } } }
MAPS = Dir[File.join(ROOT, "maps_out", "Data", "Map[0-9]*.rxdata")].sort.map { |f| f[/Map(\d+)/, 1].to_i }
def map(id); return Marshal.load(File.binread(File.join(ROOT, "maps_out", "Data", format("Map%03d.rxdata", id)))); end

def fresh(mode, ch = 13, ruin = true, step = {})
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(mode)
  $player.badges = Array.new(18) { |i| i < ch - 1 }
  Prismfall::Reboot.act1 = true
  $game_variables[102] = ch
  Prismfall.start_ruin_route(true) if ruin
  pf_choose(:ch12_ruin_ponr, :ruin) if ruin
  PrismfallMaps.flags.clear
  (160..170).each { |v| $game_variables[v] = 0 }
  step.each { |k, v| k.is_a?(Integer) ? $game_variables[k] = v : pfm_set(k, v) }
end
def at(map_id); $game_map.define_singleton_method(:map_id) { map_id }; end

begin
  puts "== the lands"
  all = RR::LANDS.values.flatten
  check("no road belongs to two Plates", all.uniq.length == all.length, all.tally.select { |_k, v| v > 1 }.inspect)
  check("every one of them is a map", (all - MAPS).empty?, (all - MAPS).inspect)
  mj = JSON.parse(File.read(File.join(ROOT, "design", "maps.json")))["maps"]
  names = mj.to_h { |m| [m["id"], m["name"]] }
  gym_maps = mj.select { |m| m["kind"] == "gym" }.map { |m| m["id"] }   # by kind too: a Gym room's name can change (132 became "Loomhouse Upper Lofts", 2026-12-25)
  fresh(:STANDARD, 19, true, :rb_ruin_ilana_done => true)
  people = {}
  other = {}
  MAPS.each do |id|
    m = map(id)
    who = (m.events || {}).values.map { |e| [e.id, RR.fight_of(e)] }.select(&:last)
    next if who.empty?
    (RR.land(id) ? people : other)[id] = who
  end
  # Gyms and the places that stand for one, and Crownhaven's last roads, which are the story's
  spare = other.keys.reject { |id| gym_maps.include?(id) || names[id].to_s =~ /Gym|Playhouse|Coronation|Sovereign's Ascent/ }
  check("every road trainer in the game is in one of the lands, but for the Gyms and Crownhaven", spare.empty?, spare.map { |i| [i, names[i], other[i].map { |w| w[1][1, 2] }] }.inspect)
  bare = all.reject { |id| people[id] }
  check("and there's somebody on every road listed", bare.empty?, bare.map { |i| [i, names[i]] }.inspect)
  puts "#{people.values.flatten(1).length} people on #{people.length} maps: #{RR::LANDS.map { |k, v| "#{k} #{v.sum { |i| (people[i] || []).length }}" }.join(', ')}"

  puts "== when"
  fresh(:STANDARD, 13)
  t = lambda { RR::LANDS.keys.select { |p| RR.taken?(p) } }
  check("the morning after the throne: the Mind Plate's", RR.on? && t.call == [:MIND], t.call.inspect)
  $game_variables[162] = 3;                           check("Darkglass Mine", t.call == [:MIND, :STONE], t.call.inspect)
  fresh(:STANDARD, 14);                               check("Chapter 14", t.call == [:MIND, :STONE], t.call.inspect)
  $game_variables[163] = 3;                           check("the Barrow", t.call == [:MIND, :STONE, :SPOOKY], t.call.inspect)
  fresh(:STANDARD, 15, true, 164 => 3);               check("the Crucible", t.call.last == :IRON && t.call.length == 4, t.call.inspect)
  fresh(:STANDARD, 16, true, 165 => 2);               check("Underveil", t.call.last == :DREAD && t.call.length == 5, t.call.inspect)
  fresh(:STANDARD, 18);                               check("Gym 17 is won and the Pixie Plate is still on its tree", t.call.length == 5, t.call.inspect)
  pfm_set(:rb_ruin_ilana_done, true);                 check("and then it isn't", t.call.last == :PIXIE, t.call.inspect)
  fresh(:STANDARD, 19, true, :rb_ruin_ilana_done => true); check("all seven", t.call.length == 7)
  fresh(:STANDARD, 19, false);                        check("never on the other road", !RR.on?)
  fresh(:STANDARD, 12);                               check("not before the throne", RR.on? == true && t.call.empty?)
  fresh(:STANDARD, 20);                               check("not in Chapter 20", !RR.on?)

  puts "== on the map"
  fresh(:STANDARD, 14)
  id = 780
  at(id)
  m = map(id); before = m.events.transform_values { |e| e.pages.length }
  RR.place(id, m)
  mine = people[id].map(&:first)
  check("each of them gets one more page, over the others, and nobody else does", m.events.all? { |k, e| e.pages.length - before[k] == (mine.include?(k) ? 1 : 0) })
  RR.place(781, map(781))
  check("the road next door being set up doesn't lose them", mine.all? { |k| RR.here.key?(k) })
  pg = m.events[mine[0]].pages.last
  check("they stand, turn as you go by, and look #{RR::SIGHT} further", pg.trigger == 2 && pg.move_type == 3 && m.events[mine[0]].name =~ /\(7\)/, [pg.trigger, pg.move_type, m.events[mine[0]].name].inspect)
  check("in their own clothes", pg.graphic.equal?(m.events[mine[0]].pages[0].graphic))
  kept = RR.here.dup
  RR.instance_variable_set(:@on_map, nil)
  Object.send(:alias_method, :__rr_load_data, :load_data)
  Object.send(:define_method, :load_data) { |f| f =~ /Data\/Map(\d+)/ ? map($1.to_i) : __rr_load_data(f) }
  check("and they know who they are after you've saved there and come back", RR.here == kept && kept.length == mine.length, [RR.here.length, kept.length].inspect)
  Object.send(:alias_method, :load_data, :__rr_load_data)
  RR.gone[[id, mine[0]]] = true
  m = map(id); RR.place(id, m)
  pg = m.events[mine[0]].pages.last
  check("whoever's gone home isn't there", pg.through && pg.list.length == 1 && !RR.here.key?(mine[0]))
  at(790)
  m = map(790); before = m.events.values.map { |e| [e.name, e.pages.length] }; RR.place(790, m)
  check("a land with its Plate is as it was", RR.here.empty? && m.events.values.map { |e| [e.name, e.pages.length] } == before)

  puts "== who they bring"
  bad = []; species = Hash.new(0); own = 0; total = 0; hand = Hash.new(0)
  %i[CASUAL STANDARD HARD].each do |mode|
    people.each do |mid, who|
      fresh(mode, 19, true, :rb_ruin_ilana_done => true); at(mid)
      cap = Prismfall::LevelCap.current
      lv = { :CASUAL => cap - 12, :STANDARD => cap - 1, :HARD => cap }[mode]
      hs = who.map { |_e, f| { :type => f[1], :name => f[2], :version => f[3], :met => true, :plate => RR.land(mid) } }
      teams = [[RR.build(hs[0], 1)]]
      if hs[1]
        a = RR.build(hs[0], 2)
        teams << [a, RR.build(hs[1], 2, a)]
      end
      teams.each do |ts|
        all_p = ts.flat_map(&:party)
        want = (mode == :CASUAL) ? 3 : ((ts.length == 2) ? 4 : 6)            # (this is Chapter 19)
        tag = "#{mode} #{mid} #{ts.map(&:full_name).join('+')}"
        bad << "#{tag}: #{ts.map { |x| x.party.length }.inspect}" if ts.any? { |x| x.party.length != want }
        bad << "#{tag}: twice #{all_p.map(&:species).tally.select { |_k, v| v > 1 }.keys}" if all_p.map(&:species).uniq.length != all_p.length
        bad << "#{tag}: levels #{all_p.map(&:level).uniq}" if all_p.map(&:level).uniq != [lv]
        bad << "#{tag}: can still evolve #{all_p.select { |p| !GameData::Species.get(p.species).get_evolutions(true).empty? && !Prismfall::Spire::SETS.any? { |s| s[:species] == p.species } }.map(&:species)}" if all_p.any? { |p| !GameData::Species.get(p.species).get_evolutions(true).empty? && !Prismfall::Spire::SETS.any? { |s| s[:species] == p.species } }
        all_p.each do |p|
          bad << "#{tag}: #{p.species} has #{p.moves.length} moves" if p.moves.length < 3
          bad << "#{tag}: #{p.species} can't hurt anybody" if p.moves.none? { |x| x.power > 0 }
          bad << "#{tag}: a legendary #{p.species}" if Prismfall.legendary_species?(p.species)
          species[p.species] += 1; total += 1
          hand[p.species] += 1 if !Prismfall::Spire::SETS.any? { |s| s[:species] == p.species }
        end
        bad << "#{tag}: #{ts.map { |x| x.party.map(&:item_id) }.inspect}" if ts.any? { |x| x.party.map(&:item_id).compact.uniq.length != x.party.length }
        bad << "#{tag}: trained" if mode == :CASUAL && all_p.any? { |p| p.ev.values.sum > 0 || p.iv.values.max > 20 }
      end
    end
  end
  check("four each when there are two of them, six when there's one (three on Casual), grown up, at your cap, no two alike, no legendaries (#{species.length} species)", bad.empty?, "#{bad.length}: " + bad.uniq.first(8).inspect)
  puts "built by hand (no set to borrow): #{hand.length} species, #{hand.values.sum} of #{total}"
  fresh(:STANDARD, 19, true, :rb_ruin_ilana_done => true); at(520)
  h = lambda { |i| f = people[520][i][1]; { :type => f[1], :name => f[2], :version => f[3], :met => true, :plate => :PIXIE } }
  now = RR.build(h.call(0), 1)
  then_ = pbLoadTrainer(h.call(0)[:type], h.call(0)[:name], h.call(0)[:version])
  line = lambda { |sp| GameData::Species.get(sp).get_family_species }
  check("the first road of all: #{then_.full_name} had #{then_.party.map(&:species).join(', ')} and has #{now.party.map(&:species).join(', ')}", then_.party.all? { |p| now.party.any? { |q| line.call(p.species).include?(q.species) } })
  fresh(:STANDARD, 15, true, 164 => 3); at(780)
  g = people[780].map { |_i, f| { :type => f[1], :name => f[2], :version => f[3], :met => true, :plate => :STONE } }
  check("before Chapter 17, three each and five", [RR.build(g[0], 2).party.length, RR.build(g[0], 1).party.length] == [3, 5])
  fresh(:STANDARD, 19, true, :rb_ruin_ilana_done => true); at(520)
  check("and always the same ones", RR.build(h.call(0), 1).party.map(&:species) == now.party.map(&:species))

  puts "== what they say"
  bank = [RR::AGAIN, RR::FIRST, RR::HOME, RR::TOOK].flat_map(&:values).flatten + RR::JUNK + RR::LOSE + RR::LOSE_KID + RR::HOMEWARD + RR::HOMEWARD_KID
  check("no long dashes, nothing over 95 letters (#{bank.length} lines)", bank.none? { |l| l.include?("\u2014") || l.include?("--") || l.length > 95 })
  check("somebody for every land", RR::HOME.keys == RR::LANDS.keys)

  puts "== they rob you back"
  strong = lambda do |items|
    %i[MEWTWO DIALGA KYOGRE].each_with_index.map do |sp, i|
      p = Pokemon.new(sp, 100)
      p.moves = [Pokemon::Move.new(sp == :MEWTWO ? :DAZZLINGGLEAM : (sp == :DIALGA ? :FLASHCANNON : :SURF))]
      p.item = items[i]
      p.calc_stats; p.instance_variable_set(:@totalhp, 90_000); p.instance_variable_set(:@hp, 90_000); p.instance_variable_set(:@spatk, 9_000)
      p
    end
  end
  RR.define_singleton_method(:talk) { |*_a| }
  duel = lambda do |mode, items, seed|
    fresh(mode, 19, true, :rb_ruin_ilana_done => true); at(520)
    $player.party = strong.call(items)
    pair = [RR.build(h.call(0), 2)]
    pair << RR.build(h.call(1), 2, pair[0])
    heard = []
    won = nil
    log = Harness.run_battle("ruin_returns", :seed => seed) { setBattleRule("double"); won = RR.fight(pair) }
    [won, log, pair]
  end
  won, log, pair = duel.call(:STANDARD, %i[LEFTOVERS LIFEORB WISEGLASSES], 4)
  text = log.text
  took = text.scan(/took .*?'s ([A-Z][\w ]+)!/).flatten
  err = log.errors.map { |e| e[:message] }.join("; ")[0, 300]
  check("two of them at once, to the end, and you can win", won == true && err.empty?, [won, err].inspect)
  check("what did it is what they take (#{took.join(', ')})", took.any? && (took - ["Leftovers", "Life Orb", "Wise Glasses"]).empty?, text[-600..])
  check("somebody of theirs was holding it afterwards", pair.flat_map(&:party).any? { |p| %i[LEFTOVERS LIFEORB WISEGLASSES].include?(p.item_id) }, pair.flat_map(&:party).map(&:item_id).inspect)
  check("and it's all yours again when it's over", $player.party.map(&:item_id) == %i[LEFTOVERS LIFEORB WISEGLASSES], $player.party.map(&:item_id).inspect)
  _w, log, pair = duel.call(:STANDARD, %i[IRONBALL IRONBALL IRONBALL], 4)
  text = log.text
  check("they'll take an Iron Ball too, and say so", text =~ /took .*Iron Ball/ && RR::JUNK.any? { |l| text.include?(l) } && pair.flat_map(&:party).any? { |p| p.item_id == :IRONBALL }, text[-600..])
  _w, log, = duel.call(:STANDARD, [nil, nil, nil], 4)
  check("nothing to take, nothing taken", log.text !~ / took /)
  _w, log, = duel.call(:CASUAL, %i[LEFTOVERS LIFEORB WISEGLASSES], 4)
  check("not on Casual", log.text !~ / took /)
rescue => e
  check("the test ran to the end", false, "#{e.class}: #{e.message} #{e.backtrace.first(4).join(' | ')}")
end

puts "\n#{$fails.empty? ? "ALL PASSED (#{$n} checks)" : "#{$fails.length} of #{$n} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
