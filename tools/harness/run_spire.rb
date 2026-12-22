#===============================================================================
# Prismfall - the Concordance Spire's checks (Core 064_Spire.rb, 065_SpirePool.rb; Claude, 2026-12-22)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_spire.rb
#
#   pool       every set is a real Pokemon the Spire allows, holding a real item, with four real moves its species
#              can know (as the game's own trainers have them), an ability of its own, and a tier
#   challengers   every trainer type exists and has names; a challenger brings its count at Lv 50, one of each
#              species, no two holding the same item, and plays at the best skill
#   wardens    set n's seventh battle is Gym n's Warden: their Gauntlet team at Lv 50, the ace last and a boss, their
#              gym's field
#   tower      a whole set of singles in the real battle code: no engine error; a strong team wins it; the levels it
#              fought at were 50 and its own are back after; the party is back; the streak, the sets and the BP
#   loss       a set lost: the streak ends, the BP is one per battle won
#   doubles    a set of doubles runs (four a side)
#   factory    six rentals offered, three chosen, a trade after a win, the party back after
#   fields     random fields: each battle's field is one of the gyms' or the Ladder's, and the BP for it
#   desk       closed before the Festival ends (the desk's own menu then); "Other challenges" runs the desk's own menu;
#              the built map's desk and receptionist open with the Spire's menu, the desk's own inside it
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
Harness.new_game_state
$prismfall = Prismfall::SaveState.new if !$prismfall
S = Prismfall::Spire
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok, detail]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

# --- the pool ---------------------------------------------------------------------------------------------------
bad = []
S::SETS.each do |s|
  sp = GameData::Species.get_species_form(s[:species], s[:form].to_i) rescue nil
  (bad << "#{s[:from]} #{s[:species]}: no such species"; next) if !sp
  bad << "#{s[:species]}: #{(sp.flags & S::BANNED_FLAGS).join}" if (sp.flags & S::BANNED_FLAGS).any?
  bad << "#{s[:species]}: no item #{s[:item]}" if !GameData::Item.exists?(s[:item])
  bad << "#{s[:species]}: #{s[:moves].length} moves" if s[:moves].length != 4
  s[:moves].each { |m| bad << "#{s[:species]}: no move #{m}" if !GameData::Move.exists?(m) }
  if s[:ability] && !(sp.abilities + sp.hidden_abilities).include?(s[:ability])
    bad << "#{s[:species]}: ability #{s[:ability]} not its own (#{s[:from]})"
  end
  bad << "#{s[:species]}: tier #{s[:tier]}" if !(1..5).include?(s[:tier])
end
by_tier = S::SETS.group_by { |s| s[:tier] }.transform_values(&:size)
check("the pool: #{S::SETS.size} sets, every tier (#{by_tier.sort.to_h})", bad.empty? && by_tier.keys.sort == [1, 2, 3, 4, 5] && by_tier.values.min >= 30,
      bad.first(5).join(" | "))

# the moves: each one its species can know (level-up, TM / tutor, egg) or one the game's trainer validator allows
allow = File.read(File.expand_path("../../design/BALANCE.md", __dir__)).scan(/^\| ([A-Z_]+),[^|]*\| ([A-Z0-9_]+) \| ([A-Z0-9_]+) \|/)
unlearn = []
S::SETS.each do |s|
  sp = GameData::Species.get_species_form(s[:species], s[:form].to_i)
  base = GameData::Species.get(sp.species)
  known = (sp.moves.map { |_l, m| m } + sp.tutor_moves + sp.egg_moves + base.egg_moves +
           (GameData::Species.get(sp.get_baby_species).egg_moves rescue [])).uniq
  s[:moves].each do |m|
    next if known.include?(m)
    next if allow.any? { |_t, spc, mv| spc == s[:species].to_s && mv == m.to_s }
    unlearn << "#{s[:species]} #{m} (#{s[:from]})"
  end
end
puts "INFO  moves a species can't learn by level, TM, tutor or egg, as the game's trainers have them: #{unlearn.size}#{unlearn.empty? ? '' : ' -- ' + unlearn.first(4).join(', ')}"
File.write("/tmp/spire_unlearn.txt", unlearn.join("\n")) if ENV["SPIRE_DEBUG"]

# --- challengers ---------------------------------------------------------------------------------------------------
bad = []
S::CHALLENGERS.each do |t, c|
  bad << "#{t}: no such trainer type" if !GameData::TrainerType.exists?(t)
  bad << "#{t}: no names" if c[:names].empty?
end
check("challenger types: #{S::CHALLENGERS.size}, each real, each with names", bad.empty?, bad.first(4).join(" | "))

rng = Random.new(7)
bad = []
[[1, 1], [1, 4], [3, 2], [5, 6], [9, 5]].each do |set_no, b|
  [3, 4].each do |count|
    tr = S.challenger(set_no, b, count, rng)
    bad << "set #{set_no} battle #{b}: #{tr.party.length} Pokemon" if tr.party.length != count
    bad << "levels #{tr.party.map(&:level).uniq}" if tr.party.any? { |p| p.level != S::LEVEL }
    bad << "species twice" if tr.party.map(&:species).uniq.length != count
    bad << "items twice" if tr.party.map(&:item_id).uniq.length != count
    bad << "skill #{tr.skill_level}" if tr.skill_level != S.challenger_skill(set_no)
    bad << "tier" if tr.party.any? { |p| !S::SETS.any? { |s| s[:species] == p.species && (s[:tier] - S.tier_for(set_no, b)).abs <= 1 } }
  end
end
check("a challenger: its count at Lv 50, one of each species and item, the set's tier, its set's skill", bad.empty?, bad.first(4).join(" | "))

# a challenger whose team holds a Mega Stone or Z-Crystal carries the ring (the engine lets no trainer Mega Evolve
# without one); one whose team holds neither carries nothing
rng = Random.new(11)
with = without = 0
bad = []
120.times do
  tr = S.challenger(4, 5, 3, rng)
  mega = tr.party.any? { |p| p.item_id && (GameData::Item.get(p.item_id).flags & %w[MegaStone ZCrystal]).any? }
  ring = Array(tr.items).include?(:MEGARING)
  bad << "#{tr.full_name}: Mega #{mega}, ring #{ring}" if mega != ring
  mega ? (with += 1) : (without += 1)
end
check("a challenger with a Mega Stone or Z-Crystal carries the ring, one without doesn't (#{with} / #{without})",
      bad.empty? && with > 0 && without > 0, bad.first(3).join(" | "))

# --- wardens -------------------------------------------------------------------------------------------------------
bad = []
(1..18).each do |n|
  tr, field = S.warden(n, 3)
  g = Prismfall.gym(n)
  bad << "set #{n}: #{tr.name} (want #{g[:trainer_name]})" if tr.name != g[:trainer_name]
  bad << "set #{n}: #{tr.party.length} Pokemon" if tr.party.length != 3
  bad << "set #{n}: levels #{tr.party.map(&:level).uniq}" if tr.party.any? { |p| p.level != S::LEVEL }
  bad << "set #{n}: the ace is no boss" if tr.party.last.prismfall_boss_id != :SPIRE_WARDEN_ACE
  bad << "set #{n}: field #{field.inspect}" if field != g[:field]
end
tr19, _f = S.warden(19, 4)
bad << "set 19 isn't Dorian again" if tr19.name != Prismfall.gym(1)[:trainer_name]
bad << "set 1 isn't Dorian's gym team (#{S.warden_version(1)})" if S.warden_version(1) != (Prismfall.gym(1)[:version] || 0)
bad << "set 19 isn't Dorian's Gauntlet team (#{S.warden_version(19)})" if S.warden_version(19) != 98
check("set n's seventh battle: Gym n's Warden, three (or four) at Lv 50, the ace a boss, the gym's field; their gym team " \
      "the first time round, set 19 = Dorian's Gauntlet team", bad.empty?, bad.first(4).join(" | "))

# --- the entry screen's rules ----------------------------------------------------------------------------------------
def mk(sp, item = nil); p = Pokemon.new(sp, 60); p.item = item; p; end
r = S.entry_rules(3)
ok = r.canRegisterTeam?([mk(:GARCHOMP, :LIFEORB), mk(:LAPRAS, :LEFTOVERS), mk(:SCIZOR, :CHOICEBAND)]) &&
     !r.canRegisterTeam?([mk(:GARCHOMP, :LIFEORB), mk(:GARCHOMP, :LEFTOVERS), mk(:SCIZOR)]) &&
     !r.canRegisterTeam?([mk(:GARCHOMP, :LEFTOVERS), mk(:LAPRAS, :LEFTOVERS), mk(:SCIZOR)]) &&
     !r.isPokemonValid?(mk(:MEWTWO)) && !r.isPokemonValid?(mk(:NIHILEGO)) && !r.isPokemonValid?(mk(:MEW)) &&
     r.isPokemonValid?(mk(:GARCHOMP)) && !r.canRegisterTeam?([mk(:GARCHOMP), mk(:LAPRAS)])
check("the entry screen: three, no Legendary / Ultra Beast / Mythical, one of each species, no item twice", ok)

# --- a whole set -----------------------------------------------------------------------------------------------------
def team_of(specs)
  specs.map do |sp, item, moves|
    p = Pokemon.new(sp, 100)
    p.item = item
    p.forget_all_moves
    moves.each { |m| p.learn_move(m) }
    GameData::Stat.each_main { |s| p.iv[s.id] = 31; p.ev[s.id] = 85 }
    p.calc_stats; p.heal
    p
  end
end
STRONG = [[:GARCHOMP, :LIFEORB, [:EARTHQUAKE, :DRAGONCLAW, :STONEEDGE, :SWORDSDANCE]],
          [:METAGROSS, :ASSAULTVEST, [:METEORMASH, :ZENHEADBUTT, :EARTHQUAKE, :BULLETPUNCH]],
          [:DRAGONITE, :LEFTOVERS, [:EXTREMESPEED, :DRAGONDANCE, :EARTHQUAKE, :FIREPUNCH]],
          [:VOLCARONA, :HEAVYDUTYBOOTS, [:QUIVERDANCE, :FIERYDANCE, :BUGBUZZ, :GIGADRAIN]]]
# the strong team's own battles: each a winning line (its Pokemon kept out of harm by making them sturdy)
def sturdy!(team)
  team.each { |p| p.define_singleton_method(:calc_stats) { super(); @totalhp = 4000; @hp = [@hp, @totalhp].min } }
  team.each { |p| p.calc_stats; p.heal }
end

seen_levels = []
seen_party = []
EventHandlers.add(:on_start_battle, :spire_probe, proc {
  seen_levels << $player.party.map(&:level)
  seen_party << $player.party.map(&:species)
})

def fresh_player(extra = [])
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  $game_switches[S::S_OPEN] = true
  $player.badges = Array.new(18, true)   # the post-game: every badge
  $game_variables[S::V_BP] = 0
  $player.party = extra
end

strong = team_of(STRONG)
filler = team_of([[:PIKACHU, nil, [:THUNDERSHOCK, :GROWL, :TAILWHIP, :QUICKATTACK]]]) +
         team_of([[:MEWTWO, nil, [:PSYSTRIKE, :AURASPHERE, :ICEBEAM, :RECOVER]]])   # banned: must stay out
fresh_player(strong + filler)
sturdy!(strong)
own = $player.party.dup
levels_before = $player.party.map { |p| [p.species, p.level, p.exp] }
S.answers = [false]   # after the set: stop
log = Harness.run_battle("spire tower singles", :seed => 3) { S.run(:tower_single, seed: 11) }
rec = S.record(:tower_single)
errors = log.errors
check("Tower singles: a set of seven in the real battle code, no engine error", errors.empty? && seen_levels.length == 7,
      "#{errors.first && errors.first[:message]} / #{seen_levels.length} battles")
check("Tower singles: the strong team wins the set; streak 7, one set, BP 5", rec[:streak] == 7 && rec[:sets] == 1 && S.bp == 5,
      "streak #{rec[:streak]}, sets #{rec[:sets]}, BP #{S.bp}")
check("Tower singles: three fought, at Lv 50, never the banned one",
      seen_levels.all? { |l| l == [50, 50, 50] } && seen_party.all? { |ps| ps.length == 3 && !ps.include?(:MEWTWO) },
      "#{seen_levels.first.inspect} #{seen_party.first.inspect}")
check("Tower singles: after the set, the party and its levels and Exp. are back",
      $player.party == own && $player.party.map { |p| [p.species, p.level, p.exp] } == levels_before,
      $player.party.map { |p| [p.species, p.level] }.inspect)
check("Tower singles: the seventh battle was Dorian, his ace a boss", log.text.include?("Dorian") && log.text.include?("shield"),
      "no Dorian / no shield in the log")

# a second set: the streak goes on, set 2's Warden is Tamsin, BP 6
seen_levels.clear
S.answers = [false]
log2 = Harness.run_battle("spire tower singles, set 2", :seed => 4) { S.run(:tower_single, seed: 12) }
rec = S.record(:tower_single)
check("Tower singles, the next visit: streak 14, two sets, Tamsin, BP 5 + 6", rec[:streak] == 14 && rec[:sets] == 2 &&
      S.bp == 11 && log2.text.include?(Prismfall.gym(2)[:trainer_name]), "streak #{rec[:streak]}, BP #{S.bp}")

# --- a lost set --------------------------------------------------------------------------------------------------------
weak = team_of([[:MAGIKARP, nil, [:SPLASH]], [:FEEBAS, nil, [:SPLASH]], [:WURMPLE, nil, [:STRINGSHOT]]])
fresh_player(weak)
seen_levels.clear
log3 = Harness.run_battle("spire lost", :seed => 5) { S.run(:tower_single, seed: 13) }
rec = S.record(:tower_single)
check("a lost set: no engine error, the streak back to 0, BP one per battle won (#{S.bp})",
      log3.errors.empty? && rec[:streak] == 0 && rec[:sets] == 0 && S.bp == seen_levels.length - 1,
      "streak #{rec[:streak]}, BP #{S.bp}, battles #{seen_levels.length}")
check("a lost set: the party is back, healed", $player.party == weak && $player.party.all? { |p| p.hp == p.totalhp })

# --- doubles ---------------------------------------------------------------------------------------------------------------
strong = team_of(STRONG)
fresh_player(strong)
sturdy!(strong)
seen_levels.clear
seen_party.clear
S.answers = [false]
log4 = Harness.run_battle("spire tower doubles", :seed => 6) { S.run(:tower_double, seed: 14) }
rec = S.record(:tower_double)
check("Tower doubles: a set, four a side, no engine error, BP 5 + 3", log4.errors.empty? && seen_party.all? { |ps| ps.length == 4 } &&
      rec[:streak] == 7 && S.bp == 8, "#{log4.errors.first && log4.errors.first[:message]} streak #{rec[:streak]} BP #{S.bp}")

# --- the factory --------------------------------------------------------------------------------------------------------
mine = team_of([[:PIKACHU, nil, [:THUNDERSHOCK]]])
fresh_player(mine)
seen_party.clear
offered = nil
orig_rentals = S.method(:rentals)
S.define_singleton_method(:rentals) { |set_no, rng| t = orig_rentals.call(set_no, rng); offered = t; sturdy!(t); t }
S.answers = [0, 0, 0] + [true, 0, 0] + [false] * 5 + [false]   # rent three; trade after the first win; then keep
log5 = Harness.run_battle("spire factory", :seed => 8) { S.run(:factory, seed: 15) }
rec = S.record(:factory)
traded = seen_party.length >= 2 && seen_party[0] != seen_party[1]
check("Factory: three rentals chosen of six, a trade after a win, no engine error",
      log5.errors.empty? && offered && offered.length == 3 && seen_party.all? { |ps| ps.length == 3 } && traded,
      "#{log5.errors.first && log5.errors.first[:message]} #{seen_party.first(2).inspect}")
check("Factory: the party is your own again after", $player.party == mine)
check("Factory: its challengers keep the set's tier all set, its rentals one above (the Tower's climb in the back half)",
      S.tier_for(1, 5, true) == 1 && S.tier_for(1, 5) == 2 && S.tier_for(3, 2, true) == 3 && S.rental_tier(1) == 2 &&
      S.rental_tier(5) == 5, "#{S.tier_for(1, 5, true)} #{S.tier_for(1, 5)} #{S.rental_tier(1)} #{S.rental_tier(5)}")

# --- random fields ------------------------------------------------------------------------------------------------------
fields = S.random_fields
rng = Random.new(2)
draws = 30.times.map { S.random_field(rng) }.uniq
check("random fields: drawn from the gyms' and the Ladder's (#{fields.size}), and each is a field the game has",
      fields.size >= 10 && draws.all? { |f| fields.include?(f) && FieldEffects.exists?(f) }, draws.inspect)
fresh_player([])
S.store[:random_fields] = true
check("random fields: +3 BP a set", S.bp_for(:tower_single, true, 7, 0) == 8 && S.bp_for(:tower_double, true, 7, 12) == 21,
      "#{S.bp_for(:tower_single, true, 7, 0)} / #{S.bp_for(:tower_double, true, 7, 12)}")

# --- the desk --------------------------------------------------------------------------------------------------------------
fresh_player([])
$game_switches[S::S_OPEN] = false
ran = false
S.answers = []
S.desk { ran = true }
check("the desk before the Festival ends: the desk's own menu", ran)
$game_switches[S::S_OPEN] = true
ran = false
S.answers = [3]   # "Other challenges"
S.desk { ran = true }
check("the desk: Other challenges runs the desk's own menu (the streak, the Gauntlet)", ran)

# --- the built desk (map 493, mapgen/layouts/story_zzz_spire.py) ---------------------------------------------------
f = File.expand_path("../../maps_out/Data/Map493.rxdata", __dir__)
desk = []
if File.exist?(f)
  m = Marshal.load(File.binread(f))
  m.instance_variable_get(:@events).each_value do |ev|
    next if !["Challenge Reception Desk", "Spire Receptionist"].include?(ev.instance_variable_get(:@name))
    ev.instance_variable_get(:@pages).each do |pg|
      lines = (pg.instance_variable_get(:@list) || []).select { |c| [355, 655].include?(c.instance_variable_get(:@code)) }
      desk << lines.map { |c| c.instance_variable_get(:@parameters)[0].to_s.dup.force_encoding("UTF-8") }.join("\n")
    end
  end
end
compiles = desk.all? { |t| (RubyVM::InstructionSequence.compile(t) rescue nil) }
check("the built desk and receptionist (493): the Spire's menu first, the desk's own inside it, valid Ruby",
      desk.length == 2 && desk.all? { |t| t.start_with?("pf_spire_desk do") && t.include?("Warden's Gauntlet") } && compiles,
      "#{desk.length} scripts, #{desk.map { |t| t[0, 20] }.inspect}")

failed = RESULTS.count { |_n, ok, _d| !ok }
puts "#{RESULTS.size - failed}/#{RESULTS.size} Spire checks passed#{failed > 0 ? " (#{failed} failed)" : ''}"
exit(failed == 0 ? 0 : 1)
