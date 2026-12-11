#===============================================================================
# Headless test: both base projects end up with the same battle data.
#   PRISM_RUN_DIR=<run copy of either base> [PRISM_COMPILE=1] ruby tools/harness/run_base_sync.rb
#
# plugins/~Prismfall Base Fixes/007_BaseDataSync.rb carries option A's value for every move and species field the
# two base projects of docs/SETUP.md disagree on, and Prismfall's legacy TM rule (Scald). This suite reads the
# compiled .dat files as the base left them, then the data the game runs on, and checks:
#   1. which base this is, and how many table entries it had to change (option A: none; option B: most of them);
#   2. every table entry holds in the loaded data;
#   3. the cases that were wrong on option B behave right (slicing flags, Gallade's Sharpness, Mega Scizor);
#   4. the legacy TM rule: Scald is a TM move again for the listed species and for nothing else.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")

OUT = ENV["PRISM_OUT"]
FileUtils.mkdir_p(OUT) if OUT && !OUT.empty?
RESULTS = []

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def section(title)
  RESULTS << [title, nil, ""]
  puts "", "== #{title}"
end

SYNC = PrismfallBaseSync
raw_moves   = load_data("Data/moves.dat")       # as compiled from this base's PBS, before the sync touched anything
raw_species = load_data("Data/species.dat")

def want_value(attr, val)
  return SYNC::STAT_ORDER.each_with_index.map { |s, i| [s, val[i]] }.to_h if attr == :base_stats
  val
end

#-------------------------------------------------------------------------------
section("1. Which base, and what the sync had to change")
puts "base project: #{Harness::BASE[:label]}"
changed_moves = SYNC::MOVES.sum { |id, want| raw_moves[id] ? want.count { |a, v| raw_moves[id].instance_variable_get("@#{a}") != v } : 0 }
changed_species = SYNC::SPECIES.sum { |id, want|
  raw_species[id] ? want.count { |a, v| raw_species[id].instance_variable_get("@#{a}") != want_value(a, v) } : 0
}
raw_scald = SYNC::LEGACY_TUTOR_MOVES[:SCALD].count { |id|
  sp = raw_species[id]
  sp && !(sp.tutor_moves.include?(:SCALD) || sp.moves.any? { |m| m[1] == :SCALD } || (sp.egg_moves || []).include?(:SCALD))
}
puts "compiled data that differs from the table: #{changed_moves} move fields, #{changed_species} species fields, " \
     "#{raw_scald} of #{SYNC::LEGACY_TUTOR_MOVES[:SCALD].length} species without Scald"
if Harness::BASE[:option] == "A"
  check("On option A the table changes no move and no species field (it IS option A's data)",
        changed_moves == 0 && changed_species == 0, "#{changed_moves} move fields, #{changed_species} species fields")
  check("On option A the legacy rule has work to do: the Gen 9 learnsets dropped Scald from every listed species",
        raw_scald == SYNC::LEGACY_TUTOR_MOVES[:SCALD].length, raw_scald)
else
  check("On option B the table has work to do (over 100 move fields, over 10 species fields)",
        changed_moves > 100 && changed_species > 10, "#{changed_moves} move fields, #{changed_species} species fields")
  check("On option B the listed species already learn Scald (the legacy rule changes nothing)", raw_scald == 0, raw_scald)
end
missing = SYNC::MOVES.keys.reject { |id| GameData::Move::DATA[id] } + SYNC::SPECIES.keys.reject { |id| GameData::Species::DATA[id] }
check("Every move and species in the table exists on this base", missing.empty?, missing.first(8).inspect)

#-------------------------------------------------------------------------------
section("2. The loaded data is the table")
bad = []
SYNC::MOVES.each do |id, want|
  mv = GameData::Move::DATA[id]
  next if !mv
  want.each { |a, v| bad << "#{id}.#{a} #{mv.send(a).inspect}" if mv.send(a) != v }
end
check("All #{SYNC::MOVES.length} moves: every listed field has the table's value", bad.empty?, bad.first(6).join("; "))
bad = []
SYNC::SPECIES.each do |id, want|
  sp = GameData::Species::DATA[id]
  next if !sp
  want.each { |a, v| bad << "#{id}.#{a} #{sp.send(a).inspect}" if sp.send(a) != want_value(a, v) }
end
check("All #{SYNC::SPECIES.length} species and forms: every listed field has the table's value", bad.empty?, bad.first(6).join("; "))
check("The table is frozen and the data holds copies (a later edit of one cannot reach the other)",
      SYNC::MOVES.frozen? && !GameData::Move.get(:NIGHTSLASH).flags.equal?(SYNC::MOVES[:NIGHTSLASH][:flags]), "")
before = SYNC.applied.dup
GameData::Move.load
GameData::Species.load
after = SYNC.applied
check("Loading the data again applies it again (a Debug recompile keeps the sync)",
      GameData::Move.get(:NIGHTSLASH).flags.include?("Slicing") && GameData::Species.get(:PELIPPER).tutor_moves.include?(:SCALD),
      [before, after].inspect)

#-------------------------------------------------------------------------------
section("3. What was wrong on option B")
slicers = [:AERIALACE, :AIRCUTTER, :AIRSLASH, :CROSSPOISON, :CUT, :FURYCUTTER, :LEAFBLADE, :NIGHTSLASH, :PSYCHOCUT,
           :RAZORLEAF, :RAZORSHELL, :SACREDSWORD, :SECRETSWORD, :SLASH, :SOLARBLADE, :XSCISSOR, :BEHEMOTHBLADE]
no_flag = slicers.reject { |m| Battle::Move.from_pokemon_move(nil, Pokemon::Move.new(m)).slicingMove? }
check("The seventeen older slicing moves are slicing moves (Sharpness boosts them)", no_flag.empty?, no_flag.inspect)
wind = [:HURRICANE, :BLIZZARD, :ICYWIND, :HEATWAVE, :TAILWIND, :SANDSTORM, :GUST, :TWISTER].reject { |m|
  GameData::Move.get(m).has_flag?("Wind")
}
check("Wind moves carry the Wind flag (Wind Rider, Wind Power)", wind.empty?, wind.inspect)
check("Gallade can have Sharpness", GameData::Species.get(:GALLADE).abilities.include?(:SHARPNESS),
      GameData::Species.get(:GALLADE).abilities.inspect)
g = Pokemon.new(:GALLADE, 50)
g.ability_index = 1
check("...and a Gallade with its second ability has it", g.ability_id == :SHARPNESS, g.ability_id)
sz = GameData::Species.get_species_form(:SCIZOR, 1).base_stats
check("Mega Scizor: Speed 75, Sp. Atk 65, Sp. Def 100 (option B has the three in the wrong order)",
      sz[:SPEED] == 75 && sz[:SPECIAL_ATTACK] == 65 && sz[:SPECIAL_DEFENSE] == 100, sz.inspect)
mg = GameData::Species.get_species_form(:METAGROSS, 1).base_stats
check("Mega Metagross: 80 / 145 / 150 / 105 / 110 / 110",
      [mg[:HP], mg[:ATTACK], mg[:DEFENSE], mg[:SPECIAL_ATTACK], mg[:SPECIAL_DEFENSE], mg[:SPEED]] == [80, 145, 150, 105, 110, 110], mg.inspect)
check("Recover has 5 PP and Luster Purge 95 power (the Gen 9 values)",
      GameData::Move.get(:RECOVER).total_pp == 5 && GameData::Move.get(:LUSTERPURGE).power == 95,
      [GameData::Move.get(:RECOVER).total_pp, GameData::Move.get(:LUSTERPURGE).power].inspect)

#-------------------------------------------------------------------------------
section("4. The legacy TM rule")
tm = GameData::Item.try_get(:TM49)
check("TM49 is Scald on this base", tm && tm.move == :SCALD, tm && tm.move)
can = proc { |sp, form = 0| p = Pokemon.new(sp, 50); p.form = form if form > 0; p.compatible_with_move?(:SCALD) }
users = [[:PELIPPER, 0], [:WINGULL, 0], [:TOXAPEX, 0], [:MAREANIE, 0], [:POLITOED, 0], [:GOLDUCK, 0], [:GASTRODON, 0],
         [:MASQUERAIN, 0], [:BLASTOISE, 0], [:SLOWKING, 1]]
cannot = users.reject { |sp, f| can.call(sp, f) }
check("Every species our trainers use Scald on can be taught it (Pelipper, Toxapex, Politoed, Golduck, Gastrodon, " \
      "Masquerain, Blastoise, Galarian Slowking and their earlier stages)", cannot.empty?, cannot.inspect)
others = [:CHARIZARD, :PIKACHU, :GARCHOMP, :FERROTHORN, :GENGAR].select { |sp| can.call(sp) }
check("Species that never learned Scald still cannot", others.empty?, others.inspect)
dup = SYNC::LEGACY_TUTOR_MOVES[:SCALD].select { |id| (sp = GameData::Species::DATA[id]) && sp.tutor_moves.count(:SCALD) > 1 }
check("No species lists Scald twice after two loads", dup.empty?, dup.first(5).inspect)
megas = SYNC::LEGACY_TUTOR_MOVES[:SCALD].select { |id| (sp = GameData::Species::DATA[id]) && sp.mega_stone }
check("No Mega form is in the list", megas.empty?, megas.inspect)

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed on #{Harness::BASE[:label]}"
if OUT && !OUT.empty?
  lines = ["# Base data sync - headless test", "", "#{total - fails}/#{total} checks passed on #{Harness::BASE[:label]} " \
           "(tools/harness/run_base_sync.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
end
exit(fails.zero? ? 0 : 1)
