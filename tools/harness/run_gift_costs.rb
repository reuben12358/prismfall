#===============================================================================
# Prismfall Trials - headless test of what a gift costs (006_Trials_EventMons.rb, :cost)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_gift_costs.rb
# Reuben, 2026-12-25: "feels like we are giving out too many freebies". Wave 2's 56 gifts each ask one thing first:
# a fight, an item, the hour, or a Pokemon of a type. Every one has a cost it can be asked for in its chapter; each
# kind refuses when unmet and hands over when met; an item is used up once and a fight is fought once; a gift with no
# cost is as it was.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
require "csv"
ROOT = File.expand_path("../..", __dir__) if !defined?(ROOT)
def pbNickname(_pkmn); end   # no naming screen in the harness
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def badges!(n)
  $player.badges.length.times { |i| $player.badges[i] = false }
  n.times { |i| $player.badges[i] = true }
end

def fresh(badges)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  Prismfall.set_difficulty(:STANDARD)
  badges!(badges)
  me = Pokemon.new(:MEWTWO, 100)
  me.moves = [:PSYSTRIKE, :AURASPHERE].map { |m| Pokemon::Move.new(m) }
  me.calc_stats
  $player.party = [me]
end

EM = Prismfall::EventMons
wave = EM.instance_variable_get(:@mons).select { |id, d| id.to_s.start_with?("EW_") && d[:kind] == :gift }
kinds = wave.values.map { |d| d[:cost].is_a?(Hash) ? d[:cost][:kind] : nil }
check("all #{wave.length} of wave 2's gifts have a cost", wave.length >= 56 && kinds.none?(&:nil?), kinds.tally.inspect)
check("of five kinds, none more than a third of them: #{kinds.tally.inspect}",
      (kinds.uniq - %i[fight item night day show]).empty? && kinds.uniq.length == 5 && kinds.tally.values.max <= wave.length / 3 + 1)
check("an item asked for is a real item", wave.values.select { |d| d[:cost][:kind] == :item }.all? { |d| GameData::Item.exists?(d[:cost][:item]) })

# a type asked for can be caught in the wild by that chapter (design/pokemon_by_badge.csv)
first = {}
CSV.foreach(File.join(ROOT, "design", "pokemon_by_badge.csv"), :headers => true) do |r|
  next if !r["how"].to_s.start_with?("wild")
  r["types"].to_s.upcase.split("/").each { |t| first[t.to_sym] = [first[t.to_sym] || 99, r["badges"].to_i].min }
end
late = wave.select { |_id, d| d[:cost][:kind] == :show && (first[d[:cost][:type]] || 99) > d[:badges].to_i }
check("every type a giver asks to see is in the wild by its chapter", late.empty?, late.map { |id, d| [id, d[:cost][:type], first[d[:cost][:type]]] }.inspect)

pick = lambda { |kind| wave.find { |_id, d| d[:cost][:kind] == kind } }

# an item
id, d = pick.call(:item)
fresh(d[:badges].to_i)
item = d[:cost][:item]
$bag.remove(item, 99) while $bag.has?(item)
check("#{id} (#{item}): without one it is not offered, and asking anyway gives nothing",
      !EM.ready?(id) && EM.gift(id) == false && EM.status(id) != :gifted && $player.party.length == 1)
$bag.add(item, 2)
check("with one: offered, handed over, one #{item} gone, and the cost marked paid",
      EM.ready?(id) && EM.gift(id) == true && EM.status(id) == :gifted && $bag.quantity(item) == 1 && EM.cost_paid?(id) && $player.party.length == 2,
      [EM.status(id), $bag.quantity(item), $player.party.length].inspect)

# a type
id, d = pick.call(:show)
fresh(d[:badges].to_i)
type = d[:cost][:type]
check("#{id} (a #{type} type): Mewtwo alone is not enough", !EM.ready?(id) && EM.gift(id) == false && EM.status(id) != :gifted)
shown = GameData::Species.keys.find { |s| GameData::Species.get(s).types.include?(type) && GameData::Species.get(s).form == 0 }
$player.party << Pokemon.new(shown, 10)
check("with a #{shown} along it is handed over, and nothing is taken", EM.ready?(id) && EM.gift(id) == true && EM.status(id) == :gifted && $player.party.length == 3)

# the hour
[[:night, true], [:day, false]].each do |kind, night|
  id, d = pick.call(kind)
  fresh(d[:badges].to_i)
  PBDayNight.define_singleton_method(:isNight?) { |*_a| !night }
  wrong = !EM.ready?(id) && EM.gift(id) == false && EM.status(id) != :gifted
  PBDayNight.define_singleton_method(:isNight?) { |*_a| night }
  right = EM.ready?(id) && EM.gift(id) == true && EM.status(id) == :gifted
  check("#{id} (by #{kind}): not at the wrong hour, handed over at the right one", wrong && right, [wrong, right].inspect)
end

# a fight: lost, then won
id, d = pick.call(:fight)
fresh(d[:badges].to_i)
weak = Pokemon.new(:MAGIKARP, 1)
weak.moves = [Pokemon::Move.new(:SPLASH)]
$player.party = [weak]
setup = lambda do |battle|
  n = 0
  battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
    next @battle.pbRegisterMove(idx, 0, false) if !@battle.pbOwnedByPlayer?(idx)
    n += 1
    if n > 120
      @battle.decision = 3
      next
    end
    @battle.pbRegisterMove(idx, 0, false)
  end
end
got = nil
log = Harness.run_battle("gift cost, lost", :seed => 3, :setup => setup) { got = EM.gift(id) }
check("#{id} (a fight): a lost fight gives nothing, heals the party and leaves the cost unpaid",
      EM.ready?(id) && got == false && EM.status(id) != :gifted && !EM.cost_paid?(id) && $player.party[0].hp == $player.party[0].totalhp && log.errors.empty?,
      [got, EM.status(id), $player.party[0].hp, log.errors.map { |e| e[:message] }].inspect)
me = Pokemon.new(:MEWTWO, 100)
me.moves = [:PSYSTRIKE, :AURASPHERE].map { |m| Pokemon::Move.new(m) }
me.calc_stats
$player.party = [me]
balls = $bag.quantity(:POKEBALL)
log = Harness.run_battle("gift cost, won", :seed => 3, :setup => setup) { got = EM.gift(id) }
foe = log.respond_to?(:text) ? log.text.to_s : ""
check("a won fight hands it over: the #{d[:species]} it fought is the one that joins, and no Ball was thrown",
      got == true && EM.status(id) == :gifted && EM.cost_paid?(id) && $player.party.length == 2 && $player.party[1].species == d[:species] &&
      $bag.quantity(:POKEBALL) == balls && log.errors.empty?,
      [got, EM.status(id), $player.party.map(&:species), log.errors.map { |e| e[:message] }].inspect)
check("it is not fought twice", EM.gift(id) == false && $player.party.length == 2)

# a gift with no cost is as it was
plain = EM.instance_variable_get(:@mons).find { |pid, pd| pd[:kind] == :gift && !pd[:cost] && !pd[:floor] && !pd[:quest] && !pid.to_s.start_with?("EW_") }
if plain
  fresh(18)
  check("#{plain[0]} (no cost) is offered and given as before", EM.ready?(plain[0]) && EM.cost(plain[0]).nil? && EM.gift(plain[0]) == true)
end

fails = RESULTS.count { |x| !x[1] }
puts "", "#{RESULTS.size - fails}/#{RESULTS.size} checks passed"
puts(fails == 0 ? "ALL PASSED" : "#{fails} failed")
exit(fails == 0 ? 0 : 1)
