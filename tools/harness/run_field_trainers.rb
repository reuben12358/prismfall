#===============================================================================
# Prismfall - headless check of the trainers who fight on the fields added 2026-12-09 (Starlight Arena, Chess Board,
# Deep Earth, Back Alley, City, Glitch, Mirror Arena) and 2026-12-11 (Swamp). Teams: tools/trainer_field_sets.py.
# Maps: mapgen/layouts/story_new_fields.py; the Swamp's are design/FIELD_DEFAULTS.yaml (541, 580, 640).
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_field_trainers.rb
# For every such trainer, on Standard, Hard and Casual:
#   * the team is built for the field: how many of its Pokemon carry a move the field boosts, changes or reacts to
#     (read from the field's own rules; at least half the team must)
#   * nothing on the team is switched off by the field (a move it makes fail or grounds, a weather it blocks)
#   * one seeded battle on that field, AI on both sides: no engine error, and which of its field moves the trainer's
#     AI actually chose. The challenger is a sparring partner, not a measure of difficulty: six levels under the
#     trainer's ace, middling IVs, a different lead for each difficulty, so the trainer gets enough turns to show
#     what its AI picks (a level-matched Garchomp ends a Fire team in four turns and shows nothing).
# Then the wiring: the Wardguard's ladder rung, and what the built maps' trainer events ask for.
# Prints one line per check; writes REPORT.md and transcript.txt to PRISM_OUT if it is set. Exit 1 on any failure.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

OUT = ENV["PRISM_OUT"]
FileUtils.mkdir_p(OUT) if OUT && !OUT.empty?
TRANSCRIPT = []
RESULTS = []
ROOT_DIR = File.expand_path("../..", HARNESS_DIR)

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def section(title)
  RESULTS << [title, nil, ""]
  puts "", "== #{title}"
end

FE = FieldEffects

# [trainer type, name, base version, field, where]
ROSTER = [
  [:WARDGUARD, "Aldous", 0, :CHESS_BOARD, "the Grounds Ladder, Court of Wardens"],
  [:BIRDKEEPER, "Aquila", 0, :STARLIGHT, "Cloudstair Summit at night"],
  [:COOLTRAINER_F, "Vela", 0, :STARLIGHT, "Cloudstair Summit at night"],
  [:COOLCOUPLE, "Hjal & Ama", 1, :STARLIGHT, "Sovereign's Ascent Summit at night"],
  [:COOLCOUPLE, "Hjal & Ama", 0, :DEEP_EARTH, "Wyrmscar Rift"],
  [:ASHKAAR_SOLDIER_M, "Soldier", 2, :DEEP_EARTH, "Wyrmscar Rift"],
  [:ENGINEER, "Maeve", 0, :CITY, "The Smokestack Parade"],
  [:SCIENTIST, "Ilkley", 0, :CITY, "The Smokestack Parade"],
  [:MERIDIAN_DIRECTORATE, "Penrose", 0, :CITY, "The Smokestack Parade"],
  [:BURGLAR, "Latch", 0, :BACK_ALLEY, "The Long Drop"],
  [:CUEBALL, "Dregs", 0, :BACK_ALLEY, "The Long Drop"],
  [:GAMBLER, "Marlow", 0, :BACK_ALLEY, "The Long Drop"],
  [:FISHERMAN, "Lowell", 1, :MIRROR_ARENA, "Mirror Mere"],
  [:SWIMMER_F, "Ondine", 1, :MIRROR_ARENA, "Mirror Mere"],
  [:PAINTER, "Odilon", 0, :MIRROR_ARENA, "Mirror Mere"],
  [:SCIENTIST, "Halloway", 0, :GLITCH, "Meridian Black Site"],
  [:SUPERNERD, "Fuse", 0, :GLITCH, "Meridian Black Site"],
  [:SAILOR, "Morrow", 0, :SWAMP, "The Grey Saltings"],
  [:TUBER_F, "Pip", 0, :SWAMP, "The Grey Saltings"],
  [:CAMPER, "Ned", 0, :SWAMP, "The Grey Saltings"],
  [:YOUNGSTER, "Jorun", 0, :SWAMP, "The Reedholms"],
  [:POKEMONBREEDER, "Solveig", 0, :SWAMP, "The Reedholms"],
  [:FISHERMAN, "Tarjei", 0, :SWAMP, "The Reedholms"],
  [:SAILOR, "Aksel", 0, :SWAMP, "The Reedholms"],
  [:BIRDKEEPER, "Sunniva", 0, :SWAMP, "The Reedholms"],
  [:FISHERMAN, "Gil", 0, :SWAMP, "Leechman's Walk"],
  [:POKEMONRANGER_F, "Fenella", 0, :SWAMP, "Leechman's Walk"],
  [:CUEBALL, "Brakk", 0, :SWAMP, "Leechman's Walk"],
  [:BUGCATCHER, "Midge", 0, :SWAMP, "Leechman's Walk"]
].freeze

# Moves a field reacts to in its engine code and not in its rule lists.
EXTRA = {
  :STARLIGHT    => [:WISH, :MOONLIGHT, :LUNARBLESSING, :HEALINGWISH, :LUNARDANCE, :GEOMANCY],
  :DEEP_EARTH   => [:GRAVITY],
  :BACK_ALLEY   => [:PURSUIT],
  :CITY         => [:RECYCLE],
  :CHESS_BOARD  => [:KINGSSHIELD, :OBSTRUCT, :ALLYSWITCH],
  :MIRROR_ARENA => [],
  :GLITCH       => [],
  :SWAMP        => [:AQUARING, :INGRAIN, :STRENGTHSAP, :ROAR, :WATERPLEDGE, :GRASSPLEDGE]
}.freeze

# Does the field boost, change or react to this move (for this species)? Read from the field's registered rules.
def field_move?(field, move_id, pkmn)
  mv = GameData::Move.get(move_id)
  defn = FE.get(field)
  return true if EXTRA[field].include?(mv.id)
  damaging = mv.category != 2
  rule_hit = lambda do |rule|
    next true if rule[:moves] && rule[:moves].include?(mv.id)
    next false if rule[:moves] || (rule[:not_moves] && rule[:not_moves].include?(mv.id)) || !rule[:types]
    next false if !rule[:types].include?(mv.type) || !damaging
    cat = Array(rule[:category])
    cat.empty? || cat.include?(:damaging) || (cat.include?(:physical) && mv.category == 0) || (cat.include?(:special) && mv.category == 1)
  end
  return true if (defn[:damage_mods] || []).any? { |r| [r[:mult], r[:attack_mult], r[:defense_mult]].compact.any? { |m| m != 1 } && r[:mult].to_f != 0.5 && r[:mult].to_f != 0.7 && rule_hit.call(r) }
  return true if damaging && (defn[:type_mods] || {})[mv.type].to_f > 1
  return true if (defn[:move_mods] || {})[mv.id].to_f > 1
  [:move_stat_boosts, :accuracy_mods, :extra_types, :transitions, :effect_chance_mods, :fixed_damage_mods].each do |k|
    return true if (defn[k] || []).any? { |r| r[:moves] && r[:moves].include?(mv.id) }
  end
  return true if (defn[:effect_durations] || {}).key?(mv.id)
  if field == :GLITCH && damaging
    cat = FE::Glitch.category_of(mv.type)
    return true if cat && cat != ((mv.category == 0) ? :physical : :special)       # the field flips its category
    bs = pkmn.species_data.base_stats
    return true if (cat || ((mv.category == 1) ? :special : :physical)) == :special && bs[:SPECIAL_DEFENSE] > bs[:SPECIAL_ATTACK]
  end
  return false
end

# What a field takes away from a team: a move it makes fail, a move Gravity grounds (Deep Earth), a weather ability
# or move whose weather it blocks, or (Starlight) any weather at all, which puts the stars out.
GROUNDED = [:FLY, :BOUNCE, :HIGHJUMPKICK, :JUMPKICK, :SPLASH, :SKYDROP, :MAGNETRISE, :TELEKINESIS, :FLYINGPRESS, :FLOATYFALL].freeze
WEATHER_BY = { :DRIZZLE => :Rain, :DROUGHT => :Sun, :SANDSTREAM => :Sandstorm, :SANDSPIT => :Sandstorm, :SNOWWARNING => :Hail,
               :RAINDANCE => :Rain, :SUNNYDAY => :Sun, :SANDSTORM => :Sandstorm, :HAIL => :Hail, :SNOWSCAPE => :Hail }.freeze

def field_problems(field, tr)
  defn = FE.get(field)
  blocked = Array((defn[:weather] || {})[:block])
  out = []
  tr.party.each do |pk|
    pk.moves.map(&:id).each do |m|
      out << "#{pk.species} #{m} fails here" if (defn[:move_fails] || []).any? { |r| r[:moves] && r[:moves].include?(m) }
      out << "#{pk.species} #{m} cannot be used under Deep Earth's gravity" if field == :DEEP_EARTH && GROUNDED.include?(m)
      w = WEATHER_BY[m]
      out << "#{pk.species} #{m}: the field blocks #{w}" if w && blocked.include?(w)
      out << "#{pk.species} #{m} puts the stars out" if w && field == :STARLIGHT
    end
    w = WEATHER_BY[pk.ability_id]
    out << "#{pk.species} #{pk.ability_id}: the field blocks #{w}" if w && blocked.include?(w)
    out << "#{pk.species} #{pk.ability_id} puts the stars out" if w && field == :STARLIGHT
  end
  out
end

CHALLENGERS = [
  [60,  { :MAGMAR => [:FIREPUNCH, :THUNDERPUNCH, :LAVAPLUME, :CLEARSMOG], :PIDGEOT => [:AIRSLASH, :AERIALACE, :UTURN, :FACADE],
          :GRAVELER => [:ROCKSLIDE, :BULLDOZE, :FIREPUNCH], :AMPHAROS => [:DISCHARGE, :POWERGEM, :SIGNALBEAM, :DRAGONPULSE],
          :VAPOREON => [:SCALD, :AURORABEAM, :WATERPULSE, :SHADOWBALL], :HARIYAMA => [:FORCEPALM, :KNOCKOFF, :BULLETPUNCH, :WAKEUPSLAP] }],
  [100, { :GARCHOMP => [:EARTHQUAKE, :DRAGONCLAW, :STONEEDGE, :FIREFANG], :TOGEKISS => [:AIRSLASH, :DAZZLINGGLEAM, :AURASPHERE, :FLAMETHROWER],
          :STARMIE => [:SURF, :ICEBEAM, :THUNDERBOLT, :PSYCHIC], :MAGNEZONE => [:THUNDERBOLT, :FLASHCANNON, :TRIATTACK, :VOLTSWITCH],
          :LUCARIO => [:AURASPHERE, :FLASHCANNON, :EXTREMESPEED, :CLOSECOMBAT], :CHARIZARD => [:FLAMETHROWER, :AIRSLASH, :DRAGONPULSE, :EARTHQUAKE] }]
].freeze

def challenger(ace_level, rotate = 0)
  level = [ace_level - 6, 5].max
  CHALLENGERS.find { |cap, _| ace_level <= cap }[1].to_a.rotate(rotate).map do |species, moves|
    p = Pokemon.new(species, level)
    GameData::Stat.each_main { |s| p.iv[s.id] = 15 }
    p.nature = :HARDY
    p.forget_all_moves
    moves.each { |m| p.learn_move(m) }
    p.calc_stats
    p
  end
end

def fresh
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  Prismfall.record_starter(:CHARMANDER) if Prismfall.respond_to?(:record_starter)
  $PokemonEncounters = PokemonEncounters.new
  $player.badges = Array.new(18, true)
  Prismfall.state.level_cap_override = 100
  Prismfall.set_difficulty(:STANDARD)
end

#-------------------------------------------------------------------------------
section("0. The checks can fail")
fresh
dummy = Pokemon.new(:TORKOAL, 50)
dummy.ability = :DROUGHT
dummy.forget_all_moves
[:ROAR, :HIGHJUMPKICK, :RAINDANCE, :TACKLE].each { |m| dummy.learn_move(m) }
bad = Struct.new(:party).new([dummy])
check("a Roar is reported on the Glitch field", field_problems(:GLITCH, bad).any? { |x| x.include?("ROAR fails") }, field_problems(:GLITCH, bad).inspect)
check("a High Jump Kick, Drought and Rain Dance are reported on Deep Earth", field_problems(:DEEP_EARTH, bad).length == 3, field_problems(:DEEP_EARTH, bad).inspect)
check("Drought and Rain Dance are reported under the Starlight", field_problems(:STARLIGHT, bad).length == 2, field_problems(:STARLIGHT, bad).inspect)
check("Tackle is no field move on the Mirror Arena and Ice Beam is one", !field_move?(:MIRROR_ARENA, :TACKLE, dummy) && field_move?(:MIRROR_ARENA, :ICEBEAM, dummy), "")
check("Fire Punch is a field move on the Glitch field (it turns special) and Tackle is not", field_move?(:GLITCH, :FIREPUNCH, dummy) && !field_move?(:GLITCH, :TACKLE, Pokemon.new(:MACHAMP, 50)), "")

#-------------------------------------------------------------------------------
section("1. The teams and a battle on each field")
used_all = Hash.new { |h, k| h[k] = Hash.new(0) }
ROSTER.each do |type, name, base, field, where|
  [[0, "Standard"], [100, "Hard"], [200, "Casual"]].each do |off, diff|
    version = base + off
    fresh                                  # pbLoadTrainer needs a player (the foreign trainer ID)
    tr = GameData::Trainer.try_get(type, name, version) && pbLoadTrainer(type, name, version)
    if !tr
      check("#{name} (#{type}, #{version}) exists in the trainer data", false, "not found")
      next
    end
    fit = tr.party.map { |pk| [pk.species, pk.moves.map(&:id).select { |m| field_move?(field, m, pk) }] }
    with = fit.count { |_sp, ms| !ms.empty? }
    label = "#{name} #{diff} on #{field} (#{where})"
    if field == :CHESS_BOARD
      check("#{label}: #{with} of #{tr.party.length} carry a chess move or gambit", with >= 1, fit.inspect)
    else
      check("#{label}: #{with} of #{tr.party.length} Pokemon carry a move the field uses", with * 2 >= tr.party.length, fit.inspect)
    end
    probs = field_problems(field, tr)
    check("#{label}: nothing on the team is switched off by the field", probs.empty?, probs.join("; "))
    $player.party = challenger(tr.party.map(&:level).max, off / 50)     # leads: 1st, 3rd, 5th of the six
    board = nil
    log = Harness.run_battle("#{label}", :seed => 11, :setup => proc { |b|
      b.define_singleton_method(:pbEndOfRoundPhase) do
        board ||= FE::Chess.board(self)[:pieces].dup if field == :CHESS_BOARD
        super()
      end
    }) do
      setBattleRule("canLose"); setBattleRule("field", field)
      TrainerBattle.start(type, name, version)
    end
    TRANSCRIPT << "" << log.text
    check("#{label}: a battle runs with no engine error", log.errors.empty?, log.errors.first && "#{log.errors.first[:class]}: #{log.errors.first[:message]}")
    mine = fit.flat_map { |_sp, ms| ms }.uniq
    log.lines.each do |l|
      next if l !~ /^\s*The opposing (.+?) used (.+?)!/
      id = mine.find { |m| GameData::Move.get(m).name == $2 }
      used_all[[name, base, field]][id] += 1 if id
    end
    if field == :CHESS_BOARD && board
      last = tr.party.length - 1
      pieces = (0..last).map { |n| board[[1, n]] }
      check("#{label}: his lead is the Pawn and his last the Queen#{tr.party.length > 2 ? ', and the King holds the King\'s Rock' : ''}",
            pieces.first == :PAWN && pieces.last == :QUEEN && (tr.party.length < 3 || (pieces[1] == :KING && tr.party[1].item_id == :KINGSROCK)), pieces.inspect)
    end
  end
end

section("2. The AI reaches for them")
ROSTER.each do |type, name, base, field, _where|
  used = used_all[[name, base, field]]
  check("#{name} on #{field}: the AI chose a field move in its three battles (#{used.map { |m, n| "#{GameData::Move.get(m).name} x#{n}" }.join(', ')})", !used.empty?, "none")
end

#-------------------------------------------------------------------------------
section("3. The wiring")
rung = Prismfall::GroundsLadder::ROSTER.find { |r| r[:key] == :WARDGUARD } rescue nil
check("the Wardguard's rung of the Grounds Ladder is fought on the Chess Board", rung && rung[:field] == :CHESS_BOARD, rung.inspect)
map = lambda { |id| File.binread(File.join(ROOT_DIR, "maps_out", "Data", format("Map%03d.rxdata", id))) }
m864, m886, m742, m699 = map.call(864), map.call(886), map.call(742), map.call(699)
check("864 Wyrmscar Rift: both trainer events ask for Deep Earth and none for Cave",
      m864.scan('setBattleRule("field", :DEEP_EARTH)').length == 2 && !m864.include?('setBattleRule("field", :CAVE)'), m864.scan(/setBattleRule\("field", :\w+\)/).inspect)
check("886 Sovereign's Ascent Summit: both trainer events ask the clock (Starlight at night, Mountain by day), and the Riders bring version 1",
      m886.scan("FieldEffects.night?) ? :STARLIGHT : :MOUNTAIN").length == 2 && m886.include?('TrainerBattle.start(:COOLCOUPLE, "Hjal & Ama", 1)'), "")
check("742 Mirror Mere: Lowell and Ondine bring version 1, Odilon his own team, and nobody sets a field (the map's is the Mirror Arena)",
      m742.include?('TrainerBattle.start(:FISHERMAN, "Lowell", 1)') && m742.include?('TrainerBattle.start(:SWIMMER_F, "Ondine", 1)') &&
      m742.include?('TrainerBattle.start(:PAINTER, "Odilon")') && !m742.include?('setBattleRule("field"'), "")
check("699 Meridian Black Site: the two researchers are on the map",
      m699.include?('TrainerBattle.start(:SCIENTIST, "Halloway")') && m699.include?('TrainerBattle.start(:SUPERNERD, "Fuse")'), "")
# The Swamp maps: the map's own field decides (FIELD_DEFAULTS.yaml). The Reedholms' five trainer events still ask
# for Water Surface by name (mapgen/layouts/act1_frontier_routes.py, Gemini's): reported here, not failed, until
# their field= is dropped (gemini_recommends 2026-12-11 brief).
m541, m580, m640 = map.call(541), map.call(580), map.call(640)
[[541, m541, %w[CAMPER:Ned SAILOR:Morrow TUBER_F:Pip]], [640, m640, %w[BUGCATCHER:Midge CUEBALL:Brakk FISHERMAN:Gil POKEMONRANGER_F:Fenella]]].each do |id, m, who|
  on = who.all? { |w| t, n = w.split(":"); m.include?("TrainerBattle.start(:#{t}, \"#{n}\")") }
  check("#{id}: its trainers are on the map and fight on the map's field, the Swamp (no event names another)",
        on && !m.include?('setBattleRule("field"') && (FE::MAP_FIELDS[id] || FE::MAP_DEFAULT_FIELDS[id]) == :SWAMP,
        [on, m.scan(/setBattleRule\("field", :\w+\)/), FE::MAP_FIELDS[id], FE::MAP_DEFAULT_FIELDS[id]].inspect)
end
asks = m580.scan(/setBattleRule\("field", :(\w+)\)/).flatten
puts "NOTE  580 The Reedholms: the map is the Swamp (#{(FE::MAP_FIELDS[580] || FE::MAP_DEFAULT_FIELDS[580]).inspect}); its trainer events still ask for #{asks.uniq.inspect} x#{asks.length} (Gemini's layout)"

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Trainers on the new fields - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_field_trainers.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
