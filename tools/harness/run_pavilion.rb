#===============================================================================
# Prismfall - the Prism Pavilion's checks (Core 074/075, Bosses 133; Claude, 2026-12-22)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_pavilion.rb
#
#   roster    240 trainers, 48 to a tier, no two alike; each brings the same six every time, at the level asked for
#   bosses    all 36, in Gemini's order, each with a team of six (three, four), an ace with bars and a field that exists
#   rentals   twelve teams of six: every Pokemon real, its moves ones it can learn, its ability its own, no item twice
#   set       a set of ten for real: levels, the boss on the tenth, streak, BP; Open leaves your levels alone; the party
#             is back; a loss ends the streak
#   draft     the field is named and in the Field Notes before the six are chosen; five bouts, all on it
#   rush      shut until the epilogue; a leg of nine; the ribbon once all 36 have been beaten
#   counter   BP buys, and not on credit; the tutor's list holds only what the species can be taught
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
Harness.new_game_state
$prismfall = Prismfall::SaveState.new if !$prismfall
P = Prismfall::Pavilion
S = Prismfall::Spire
V = Prismfall::GlassHorizonVoice
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok, detail]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

# --- the 240 --------------------------------------------------------------------------------------------------------
all = P.roster.flatten(1)
check("240 trainers, 48 to a tier, no two alike", P.roster.map(&:length) == [48] * 5 && all.map { |t, n, _x| [t, n] }.uniq.length == 240, P.roster.map(&:length).inspect)
rng = Random.new(3)
bad = []
(1..5).each do |tier|
  48.times do |i|
    a = P.trainer(tier, i, 6, 100, rng)
    b = P.trainer(tier, i, 6, 50, rng)
    bad << "tier #{tier} #{a.full_name}: #{a.party.length}" if a.party.length != 6
    bad << "tier #{tier} #{a.full_name}: not the same six" if a.party.map(&:species) != b.party.map(&:species)
    bad << "tier #{tier} #{a.full_name}: levels" if a.party.any? { |p| p.level != 100 } || b.party.any? { |p| p.level != 50 }
    bad << "tier #{tier} #{a.full_name}: species or item twice" if a.party.map(&:species).uniq.length != 6 || a.party.map(&:item_id).uniq.length != 6
  end
end
three = P.trainer(3, 7, 3, 50, rng)
check("each brings their own six, the same every time, at the level asked for", bad.empty? && three.party.length == 3, bad.first(4).join(" | "))

# --- the bosses -------------------------------------------------------------------------------------------------------
bad = []
P.boss_ids.each_with_index do |id, i|
  v = V::PAVILION_BOSSES[id]
  bad << "#{id}: rank #{v[:rank]}" if v[:rank] != i + 1
  [[6, 100], [3, 50], [4, 50]].each do |n, lv|
    foe, field = P.boss(id, n, lv)
    bad << "#{id}: #{foe.party.length} of #{n}" if foe.party.length != n
    bad << "#{id}: levels #{foe.party.map(&:level).uniq}" if foe.party.any? { |p| p.level != lv }
    bad << "#{id}: no field #{field}" if !FieldEffects.exists?(field)
    bad << "#{id}: the ace has no bars" if foe.party.last.prismfall_boss_id != :PAVILION_BOSS_ACE || foe.party[0..-2].any?(&:prismfall_boss_id)
    bad << "#{id}: #{foe.name}" if foe.name.downcase != id.to_s.downcase
  end
end
check("all 36 bosses in order, with three, four or six, an ace with bars and their own field", bad.empty? && P.boss_ids.length == 36, bad.first(5).join(" | "))

# --- the rentals ------------------------------------------------------------------------------------------------------
allow = File.read(File.expand_path("../../design/BALANCE.md", __dir__)).scan(/^\| ([A-Z_]+),[^|]*\| ([A-Z0-9_]+) \| ([A-Z0-9_]+) \|/)
bad = []
V::RENTAL_TEAMS.each_key { |id| bad << "#{id}: no team" if !P::RENTALS[id] }
P::RENTALS.each do |id, team|
  bad << "#{id}: #{team.length}" if team.length != 6
  bad << "#{id}: an item twice" if team.map { |s| s[:item] }.uniq.length != 6
  team.each do |s|
    sp = GameData::Species.get_species_form(s[:species], s[:form].to_i) rescue nil
    (bad << "#{id} #{s[:species]}: no such species"; next) if !sp
    bad << "#{id} #{s[:species]}: no item #{s[:item]}" if !GameData::Item.exists?(s[:item])
    bad << "#{id} #{s[:species]}: ability #{s[:ability]}" if !(sp.abilities + sp.hidden_abilities).include?(s[:ability])
    base = GameData::Species.get(sp.species)
    chain = [sp, base, GameData::Species.get(sp.get_baby_species)]
    prev = sp.get_previous_species
    chain << GameData::Species.get(prev) if prev
    chain << GameData::Species.get_species_form(sp.get_baby_species, s[:form].to_i)      # an Alolan line's egg moves
    known = chain.flat_map { |x| x.moves.map { |_l, m| m } + x.tutor_moves + x.egg_moves }.uniq
    s[:moves].each do |m|
      next if s[:species] == :ROTOM && [nil, :OVERHEAT, :HYDROPUMP, :BLIZZARD, :AIRSLASH, :LEAFSTORM][s[:form]] == m   # its form's own
      next if GameData::Move.exists?(m) && (known.include?(m) || allow.any? { |_t, a, b| a == s[:species].to_s && b == m.to_s })
      bad << "#{id} #{s[:species]}: #{m}"
    end
  end
end
check("the twelve rental teams: real, legal, no item twice", bad.empty? && P::RENTALS.length == 12, "#{bad.length}: " + bad.first(40).join(" | "))

# --- a set for real ---------------------------------------------------------------------------------------------------
def strong(level = 100)
  $player.party = [[:GARCHOMP, %i[EARTHQUAKE DRAGONCLAW STONEEDGE SWORDSDANCE], :LIFEORB], [:SCIZOR, %i[BULLETPUNCH XSCISSOR UTURN SUPERPOWER], :LEFTOVERS],
                   [:TOGEKISS, %i[AIRSLASH DAZZLINGGLEAM THUNDERWAVE ROOST], :SITRUSBERRY], [:TYRANITAR, %i[CRUNCH STONEEDGE EARTHQUAKE ICEPUNCH], :CHOPLEBERRY],
                   [:MILOTIC, %i[SCALD ICEBEAM RECOVER TOXIC], :FLAMEORB], [:HYDREIGON, %i[DARKPULSE DRACOMETEOR FLAMETHROWER EARTHPOWER], :CHOICESPECS]].map do |sp, mv, it|
    pk = Pokemon.new(sp, level); pk.nature = :HARDY; GameData::Stat.each_main { |x| pk.iv[x.id] = 31 }
    pk.ev[:HP] = 252; pk.ev[:SPEED] = 252; pk.item = it; pk.forget_all_moves; mv.each { |m| pk.learn_move(m) }; pk.calc_stats; pk.heal; pk
  end
end
$foes = []
module Prismfall
  module Pavilion
    class << self
      alias_method :true_fight, :fight
      def fight(foe, double, field)
        $foes << [foe.name, foe.party.map(&:level).uniq, $player.party.map(&:level).uniq, $player.party.length, double, field]
        return $stub.nil? ? true_fight(foe, double, field) : $stub.call($foes.length)
      end
    end
  end
end
strong(97)
mine = $player.party.map { |p| [p.personalID, p.level, p.exp] }
$stub = nil
log = nil
r = P.record(:singles, 50, 3)
(9..16).each do |sd|      # until one is won, so both a win and a loss are seen
  log = Harness.run_battle("A Pavilion set", seed: sd) { P.run(:singles, 3, 50, seed: sd); $game_variables[1] }
  break if r[:best] > 0 || !log.errors.empty?
end
check("flat singles, real battles: both sides at 50, three each; the party back at its own levels",
      log.errors.empty? && $foes.length >= 1 && $foes.all? { |f| f[1] == [50] && f[2] == [50] && f[3] == 3 } && $player.party.map { |p| [p.personalID, p.level, p.exp] } == mine,
      [log.errors.first(1), $foes.first(2)].inspect[0, 400])
check("the best streak is kept and the BP paid (#{r[:best]} won, #{S.bp} BP)", r[:best] > 0 && S.bp > 0, r.inspect)

$foes.clear
$stub = proc { |n| n <= 13 }
bp = S.bp
S.answers = [true, false]
P.run(:singles, 6, 100, seed: 2)
r = P.record(:singles, 100, 6)
check("Open, six each: them at 100, yours as they are; the tenth is Dorian on the Grand Stage; bout 11 on, tier 2; a loss ends the streak",
      $foes.length == 14 && $foes[9][0] == "Dorian" && $foes[9][5] == :GRAND_STAGE && $foes.all? { |f| f[1] == [100] && f[2] == [97] && f[3] == 6 } &&
      r == { :streak => 0, :best => 13, :sets => 0 } && P.roster[1].any? { |_t, n, _x| n == $foes[10][0] } && S.bp == bp + 14 + 3, [$foes.length, $foes[9], r, S.bp - bp].inspect)
S.answers = []
$foes.clear
$stub = proc { |n| n <= 10 }
S.answers = [false]
P.run(:doubles, 4, 50, seed: 2)
S.answers = []
check("doubles: four each, a double every time; stopping after a set keeps the streak",
      $foes.length == 10 && $foes.all? { |f| f[4] && f[3] == 4 } && P.record(:doubles, 50, 4)[:streak] == 10, $foes.length.inspect)

# --- the draft --------------------------------------------------------------------------------------------------------
$foes.clear
FieldEffects::FieldNotes.data.delete(:NEON_GRID)
S.answers = [1, 0, false]
P.run(:field_draft, 6, 50, seed: 2)
S.answers = []
check("Field-Draft: Neon Grid is in the notes before the six are chosen, then five bouts on it",
      FieldEffects::FieldNotes.seen?(:NEON_GRID) && $foes.length == 5 && $foes.all? { |f| f[5] == :NEON_GRID } && P.draft_field(1) == :SWAMP, $foes.map(&:last).inspect)
S.answers = [3]
n = $foes.length
P.run(:field_draft, 6, 50, seed: 2)
S.answers = []
check("Field-Draft: 'not now' takes no one in", $foes.length == n)

# --- rentals played ----------------------------------------------------------------------------------------------------
$foes.clear
S.answers = [2, true, false]
before = $player.party.map(&:personalID)
$rented = nil
$stub = proc { |k| $rented ||= $player.party.map(&:species); k <= 10 }
P.run(:rental, 6, 100, seed: 2)
S.answers = []
check("Rental Showcase: Harlan's six go in, your own party waits", $rented == P::RENTALS[:HARLAN].map { |s| s[:species] } && $player.party.map(&:personalID) == before, $rented.inspect)

# --- the Sovereign Rush --------------------------------------------------------------------------------------------------
$foes.clear
shut = P.rush
$fin = false
Prismfall::GlassHorizon.define_singleton_method(:finished?) { $fin }
$fin = true
$stub = proc { |_k| true }
P.store[:bosses].clear
bp = S.bp
S.answers = []
4.times { P.rush }
check("the Sovereign Rush: shut, then 36 bosses in four legs, paid by the leg, and the ribbon at the end",
      shut == 0 && $foes.length == 36 && $foes.map(&:first) == P.boss_ids.map { |id| P::BOSS_TEAMS[id][1] } && S.bp == bp + 4 * P::RUSH_BP &&
      P.store[:sovereign] && $player.party.all? { |p| p.hasRibbon?(:PRISMSOVEREIGN) }, [shut, $foes.length, S.bp - bp, P.store[:sovereign]].inspect)

# --- the counter and the tutor --------------------------------------------------------------------------------------------
$game_variables[S::V_BP] = 50
S.answers = [0]
P.counter
a = [$bag.quantity(:ABILITYPATCH), S.bp]
S.answers = [0]
P.counter
check("the counter: 50 BP is one Ability Patch, and nothing on credit", a == [1, 0] && $bag.quantity(:ABILITYPATCH) == 1, a.inspect)
check("every item on the counter is real", P::COUNTER.all? { |it, _c| GameData::Item.exists?(it) }, P::COUNTER.reject { |it, _c| GameData::Item.exists?(it) }.inspect)
t = P.tutor_moves($player.party[0])
check("the tutor: moves the species can be taught and doesn't know (#{t.length})", t.length > 20 && (t & $player.party[0].moves.map(&:id)).empty?)

# --- the desk, on its map ---------------------------------------------------------------------------------------------------
$game_switches[160] = false
opened = []
P.define_singleton_method(:desk) { opened << :pavilion }
$game_map.instance_variable_set(:@map_id, 973)
pf_spire_desk { opened << :legacy }
check("Driftwood Bastion's desk is the Pavilion's", opened == [:pavilion], opened.inspect)

fails = RESULTS.reject { |x| x[1] }
puts "\nPrism Pavilion: #{RESULTS.length - fails.length} / #{RESULTS.length} passed"
exit(fails.empty? ? 0 : 1)
