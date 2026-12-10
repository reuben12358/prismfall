#===============================================================================
# Prismfall - how hard are the trainers on the fields added 2026-12-09? A measurement, not a pass/fail suite.
#   PRISM_RUN_DIR=<private run copy> PRISM_COMPILE=1 PHASE=before|after PRISM_OUT=<dir> ruby tools/harness/measure_field_trainers.rb
# PHASE=before: the run copy's PBS holds the teams as they were (old team, old field of the map / event).
# PHASE=after:  the current teams on the new fields (second teams where a trainer has one).
# Each cell: PRISM_SEEDS (default 10) seeded battles, AI on both sides, on Standard, Hard and Casual. The challenger is
# matched, not strong: as many Pokemon as the trainer has, at the ace's level, IV 15, no items, plain attacking sets,
# a different lead each seed. PRISM_PARTY=6 gives the challenger a full team instead (a player who arrives with six).
# PRISM_POOL=b uses a second pool for the late game (no Flying or Steel types, two Ice attackers and a Fairy: the team
# of a player who read the room before a dragon rift), because pool a is four-sixths weak to Ground once grounded.
# Writes rates_<PHASE>[_party6][_poolb].json: per cell, player wins, player Pokemon fainted, turns.
#===============================================================================
require "json"
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

PHASE = ENV["PHASE"] || "after"
OUT = ENV["PRISM_OUT"] || "/tmp"
FileUtils.mkdir_p(OUT)
SEEDS = (ENV["PRISM_SEEDS"] || "10").to_i
PARTY = ENV["PRISM_PARTY"] ? ENV["PRISM_PARTY"].to_i : nil
ONLY = ENV["PRISM_ONLY"]&.split(",")     # PRISM_ONLY=Riders,Soldier: only the cells whose label holds one of these

# [label, type, name, [before version, before field], [after version, after field]]
CELLS = [
  ["Aldous (Ladder)",        :WARDGUARD, "Aldous",            [0, :GRAND_STAGE], [0, :CHESS_BOARD]],
  ["Aquila (726 night)",     :BIRDKEEPER, "Aquila",           [0, :MOUNTAIN],    [0, :STARLIGHT]],
  ["Vela (726 night)",       :COOLTRAINER_F, "Vela",          [0, :MOUNTAIN],    [0, :STARLIGHT]],
  ["Riders (886 night)",     :COOLCOUPLE, "Hjal & Ama",       [0, :MOUNTAIN],    [1, :STARLIGHT]],
  ["Riders (864)",           :COOLCOUPLE, "Hjal & Ama",       [0, :CAVE],        [0, :DEEP_EARTH]],
  ["Soldier (864)",          :ASHKAAR_SOLDIER_M, "Soldier",   [2, :CAVE],        [2, :DEEP_EARTH]],
  ["Maeve (811)",            :ENGINEER, "Maeve",              [0, :FACTORY],     [0, :CITY]],
  ["Ilkley (811)",           :SCIENTIST, "Ilkley",            [0, :FACTORY],     [0, :CITY]],
  ["Penrose (811)",          :MERIDIAN_DIRECTORATE, "Penrose", [0, :FACTORY],    [0, :CITY]],
  ["Latch (672)",            :BURGLAR, "Latch",               [0, :SCRAPYARD],   [0, :BACK_ALLEY]],
  ["Dregs (672)",            :CUEBALL, "Dregs",               [0, :SCRAPYARD],   [0, :BACK_ALLEY]],
  ["Marlow (672)",           :GAMBLER, "Marlow",              [0, :SCRAPYARD],   [0, :BACK_ALLEY]],
  ["Lowell (742)",           :FISHERMAN, "Lowell",            [0, :MINDSCAPE],   [1, :MIRROR_ARENA]],
  ["Ondine (742)",           :SWIMMER_F, "Ondine",            [0, :MINDSCAPE],   [1, :MIRROR_ARENA]],
  ["Odilon (742)",           :PAINTER, "Odilon",              [0, :MINDSCAPE],   [0, :MIRROR_ARENA]],
  ["Halloway (699)",         :SCIENTIST, "Halloway",          nil,               [0, :GLITCH]],
  ["Fuse (699)",             :SUPERNERD, "Fuse",              nil,               [0, :GLITCH]]
].freeze

POOLS = [
  [60,  { :MAGMAR => [:FIREPUNCH, :THUNDERPUNCH, :LAVAPLUME, :CLEARSMOG], :PIDGEOT => [:AIRSLASH, :AERIALACE, :UTURN, :FACADE],
          :GRAVELER => [:ROCKSLIDE, :BULLDOZE, :FIREPUNCH], :AMPHAROS => [:DISCHARGE, :POWERGEM, :SIGNALBEAM, :DRAGONPULSE],
          :VAPOREON => [:SCALD, :AURORABEAM, :WATERPULSE, :SHADOWBALL], :HARIYAMA => [:FORCEPALM, :KNOCKOFF, :BULLETPUNCH, :WAKEUPSLAP] }],
  [100, { :GARCHOMP => [:EARTHQUAKE, :DRAGONCLAW, :STONEEDGE, :FIREFANG], :TOGEKISS => [:AIRSLASH, :DAZZLINGGLEAM, :AURASPHERE, :FLAMETHROWER],
          :STARMIE => [:SURF, :ICEBEAM, :THUNDERBOLT, :PSYCHIC], :MAGNEZONE => [:THUNDERBOLT, :FLASHCANNON, :TRIATTACK, :VOLTSWITCH],
          :LUCARIO => [:AURASPHERE, :FLASHCANNON, :EXTREMESPEED, :CLOSECOMBAT], :CHARIZARD => [:FLAMETHROWER, :AIRSLASH, :DRAGONPULSE, :EARTHQUAKE] }]
].freeze

POOL_B = { :MILOTIC => [:SURF, :ICEBEAM, :DRAGONPULSE, :HYDROPUMP], :GARDEVOIR => [:PSYCHIC, :MOONBLAST, :SHADOWBALL, :THUNDERBOLT],
           :MAMOSWINE => [:EARTHQUAKE, :ICICLECRASH, :ICESHARD, :STONEEDGE], :HYDREIGON => [:DARKPULSE, :DRAGONPULSE, :FLAMETHROWER, :FLASHCANNON],
           :RHYPERIOR => [:EARTHQUAKE, :STONEEDGE, :ICEPUNCH, :MEGAHORN], :ROSERADE => [:ENERGYBALL, :SLUDGEBOMB, :SHADOWBALL, :DAZZLINGGLEAM] }.freeze
USE_B = ENV["PRISM_POOL"] == "b"

def challenger(level, count, rotate)
  pool = (USE_B && level > 60) ? POOL_B : POOLS.find { |cap, _| level <= cap }[1]
  pool.to_a.rotate(rotate).first(count).map do |species, moves|
    p = Pokemon.new(species, level)
    GameData::Stat.each_main { |s| p.iv[s.id] = 15 }
    p.nature = :HARDY
    p.ability_index = 0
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

rows = []
errors = 0
CELLS.each do |label, type, name, before, after|
  version, field = (PHASE == "before") ? before : after
  field = ENV["PRISM_FIELD"].to_sym if ENV["PRISM_FIELD"]      # the same team on another field (to tell team from field)
  next if version.nil?
  next if ONLY && ONLY.none? { |o| label.include?(o) }
  [[0, "Standard"], [100, "Hard"], [200, "Casual"]].each do |off, diff|
    fresh
    if !GameData::Trainer.try_get(type, name, version + off)
      puts "#{label} #{diff}: no such trainer in this PBS"
      next
    end
    tr = pbLoadTrainer(type, name, version + off)
    ace = tr.party.map(&:level).max
    wins = 0; faints = 0; turns = 0; n = 0
    SEEDS.times do |seed|
      fresh
      $player.party = challenger(ace, PARTY || tr.party.length, seed)
      log = Harness.run_battle("#{label} #{diff} s#{seed}", :seed => 100 + seed) do
        setBattleRule("canLose"); setBattleRule("field", field)
        TrainerBattle.start(type, name, version + off)
      end
      errors += log.errors.size
      n += 1
      wins += 1 if log.text =~ /RESULT: player won/
      faints += log.text.scan(/xx fainted: .+? \(player\)/).length
      turns += log.text.scan(/--- Turn \d+ ---/).length
    end
    rows << { :label => label, :diff => diff, :field => field, :version => version + off, :size => tr.party.length, :ace => ace,
              :n => n, :wins => wins, :faints => faints, :turns => turns }
    puts format("%-22s %-8s %-13s v%-3d %dv%d  player wins %2d/%d  player faints %.1f  turns %.1f", label, diff, field, version + off,
                PARTY || tr.party.length, tr.party.length, wins, n, faints.to_f / n, turns.to_f / n)
  end
end
File.write(File.join(OUT, "rates_#{PHASE}#{PARTY ? "_party#{PARTY}" : ''}#{USE_B ? '_poolb' : ''}#{ONLY ? '_only' : ''}.json"), JSON.pretty_generate(rows))
puts "", "engine errors: #{errors}"
