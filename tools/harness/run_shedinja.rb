#===============================================================================
# Prismfall - no major fight can be walled by a Shedinja (Claude, 2026-12-19)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_shedinja.rb [--all]
#
# Reuben, 2026-12-19: "every major fight in the game after the availability of shedinja needs to have some way to
# not get cheesed by a shedinja". Nincada is in the grass from Badge 12 on (pbs/encounters_badgetiers.txt, Lv 68-71 since 2026-12-25; the cap is 74 by then),
# so every major fight with a Pokemon at Lv 70 or more is checked: the Wardens, the rivals, the story's named bosses,
# the bound legends and the Eighteen, the post-game's Unseen Quorum (placed or not), on every difficulty, as the reboot's events start them (and the Eighteen and the
# rival's memory, which code starts). Events on a reboot save: the reboot's own and the old ones it keeps.
# A team of three or more needs two members with an answer (knock the one out first and Shedinja walls the rest).
# In tools/run_checks.sh.
#
# A team has an answer to Wonder Guard when one of its Pokemon has:
#   a damaging move of a type Shedinja is weak to (Fire, Flying, Rock, Ghost, Dark; Judgment counts by its Plate);
#   damage that is not a hit: Toxic, Will-O-Wisp, Poison Powder, Toxic Spikes, Stealth Rock, Spikes, Sandstorm or
#   Sand Stream, Leech Seed, a Ghost's Curse, Perish Song, Destiny Bond;
#   a move or ability that ignores abilities: Mold Breaker, Teravolt, Turboblaze, Sunsteel Strike, Moongeist Beam,
#   Photon Geyser;
#   a move that takes Wonder Guard away: Gastro Acid, Worry Seed, Simple Beam, Entrainment (2026-12-22; Skill Swap
#   fails against Wonder Guard; the probe below has the AI do it to a Shedinja).
# The AI uses such a move against Wonder Guard (Base Fixes 011).
#===============================================================================
require "json"
require "yaml"
load File.join(__dir__, "boot.rb")
Harness.new_game_state
$prismfall = Prismfall::SaveState.new if !$prismfall

SE_TYPES  = %i[FIRE FLYING ROCK GHOST DARK].freeze
INDIRECT  = %i[TOXIC WILLOWISP POISONPOWDER TOXICSPIKES STEALTHROCK SPIKES SANDSTORM LEECHSEED PERISHSONG DESTINYBOND].freeze
PIERCE_MV = %i[SUNSTEELSTRIKE MOONGEISTBEAM PHOTONGEYSER].freeze
PIERCE_AB = %i[MOLDBREAKER TERAVOLT TURBOBLAZE SANDSTREAM].freeze
UNGUARD   = %i[GASTROACID WORRYSEED SIMPLEBEAM ENTRAINMENT].freeze   # Wonder Guard taken away (2026-12-22)
MAJOR     = /\A(LEADER|RIVAL|CHAMPION|COMMANDER|DIRECTOR|DOCTOR|FIXER|RADICAL|CAPTAIN|ARCEUS|QUORUM)_/
FLOOR     = 70

def answer_of(pkmn)
  return "ability #{pkmn.ability_id}" if PIERCE_AB.include?(pkmn.ability_id)
  pkmn.moves.each do |m|
    next if !m || !m.id
    md = GameData::Move.get(m.id)
    return "#{m.id}" if INDIRECT.include?(m.id) || PIERCE_MV.include?(m.id) || UNGUARD.include?(m.id)
    return "#{m.id}" if m.id == :CURSE && pkmn.hasType?(:GHOST)
    next if md.status?
    t = md.type
    if m.id == :JUDGMENT && pkmn.species == :ARCEUS
      t = GameData::Species.get_species_form(:ARCEUS, pkmn.form).types.first rescue t
    end
    return "#{m.id} (#{t})" if SE_TYPES.include?(t)
  end
  return nil
end

def team_answers(party)
  return party.compact.map { |p| (a = answer_of(p)) ? "#{p.species}: #{a}" : nil }.compact
end

# One answer is a single point of failure: knock that Pokemon out first and Shedinja walls the rest. A team of three
# or more needs two members with an answer; a lone boss needs its one.
def enough?(party, answers)
  need = (party.compact.length >= 3) ? 2 : 1
  return answers.length >= need
end

retired = Prismfall::Reboot::RETIRED
fights = {}    # key => [label, where]
Dir[File.join(__dir__, "..", "..", "mapgen", "specs", "*.yaml")].sort.each do |f|
  YAML.load_stream(File.read(f)).each do |d|
    next if !d.is_a?(Hash) || !d["id"]
    mid = d["id"]
    (d["events"] || []).each do |e|
      nm = e["name"].to_s
      next if retired[mid].to_a.include?(nm)
      next if !nm.start_with?("RB ") && ENV["RB_ONLY"] == "1"        # RB_ONLY=1: the reboot's own events alone
      s = e.to_s
      s.scan(/(?:TrainerBattle\.start|RivalMemory\.duel)\(\s*:(\w+)\s*,\s*\\?"([^"\\]+)\\?"\s*,\s*(\d+)/) do |t, n, v|
        fights[[:trainer, t.to_sym, n, v.to_i]] ||= "#{mid} #{nm}"
      end
      s.scan(/gym_battle\((\d+)/) { |(n)| fights[[:gym, n.to_i]] ||= "#{mid} #{nm}" }
      s.scan(/gym_battle\(pfm_gym\(:(\w+)\)/) do |(t)|                    # the arenas: gym_battle(pfm_gym(:LEADER_X))
        g = Prismfall::GYMS.find { |h| h[:trainer_type] == t.to_sym }
        fights[[:gym, Prismfall::GYMS.index(g) + 1]] ||= "#{mid} #{nm}" if g
      end
      s.scan(/Bosses\.wild_battle\(:(\w+)/) { |(b)| fights[[:boss, b.to_sym]] ||= "#{mid} #{nm}" }
      fights[[:eighteen]] ||= "#{mid} #{nm}" if s.include?("Eighteen.battle")
    end
  end
end

fights[[:trio]] = "the Trio Keepers (Bosses 125, placed by Gemini)" if defined?(Prismfall::TrioGauntlet)
Prismfall::FestivalWeb::PEOPLE.each_value { |pe| fights[[:trainer, *pe[:trainer]]] ||= "491 the Festival (Core 082 picks who)" }
# The Unseen Quorum (post-game, Bosses 131): checked before Gemini places them
GameData::Trainer.each do |t|
  next if !t.trainer_type.to_s.start_with?("QUORUM_") || t.version >= 100
  fights[[:trainer, t.trainer_type, t.real_name, t.version]] ||= "the Quorum (tools/content/quorum_teams.py)"
end

rows = []
fights.each do |key, where|
  teams = []
  case key[0]
  when :trainer, :gym
    if key[0] == :gym
      g = Prismfall.gym(key[1]) or next
      type, name, ver = g[:trainer_type], g[:trainer_name], (g[:version] || 0)
    else
      _k, type, name, ver = key
    end
    next if type.to_s !~ MAJOR && ENV["ALL_TYPES"] != "1"
    [[ver, "Standard"], [ver + 100, "Hard"], [ver + 200, "Casual"]].each do |v, diff|
      t = (GameData::Trainer.try_get(type, name, v) rescue nil)
      next if !t
      tr = t.to_trainer
      EventHandlers.trigger(:on_trainer_load, tr)
      teams << ["#{type}/#{name}/#{v} #{diff}", tr.party]
    end
  when :boss
    pk = (Prismfall::Bosses.create_pokemon(key[1]) rescue nil) or next
    teams << ["boss #{key[1]} (#{pk.species})", [pk]]
  when :trio
    Prismfall::TrioGauntlet::KEEPERS.each do |nm|
      [0, 1, 100, 101, 200, 201].each do |v|
        t = (GameData::Trainer.try_get(:TRIO_KEEPER, nm, v) rescue nil) or next
        teams << ["TRIO_KEEPER/#{nm}/#{v}", t.to_trainer.party]
      end
    end
  when :eighteen
    Prismfall::Eighteen::TEAMS.each do |nm|
      [0, 100, 200].each do |v|
        t = (GameData::Trainer.try_get(:ARCEUS_CHORUS, nm, v) rescue nil) or next
        tr = t.to_trainer
        EventHandlers.trigger(:on_trainer_load, tr)
        teams << ["ARCEUS_CHORUS/#{nm}/#{v}", tr.party]
      end
    end
  end
  teams.each do |label, party|
    top = party.compact.map(&:level).max.to_i
    next if top < FLOOR
    ans = team_answers(party)
    rows << [label, where, enough?(party, ans) ? ans.join(", ") : nil, ans]
  end
end

# The probe for the moves that take Wonder Guard away: a boss with nothing else (the Wire-Bloom Florges: Moonblast,
# Petal Dance, Worry Seed, Alluring Voice) against a player's lone Shedinja. It has to take the ability away and win.
probe_ok = true
if defined?(Prismfall::Bosses) && Prismfall::Bosses.exists?(:WAVE_C12_FLORGES)
  load File.join(HARNESS_DIR, "log_scene.rb")
  wins = 0
  3.times do |seed|
    Harness.new_game_state
    sh = Pokemon.new(:SHEDINJA, 70)
    sh.forget_all_moves
    %i[SHADOWCLAW XSCISSOR SWORDSDANCE PROTECT].each { |m| sh.learn_move(m) }
    sh.ability = :WONDERGUARD
    sh.calc_stats; sh.heal
    $player.party = [sh]
    log = Harness.run_battle("Shedinja probe #{seed}", :seed => seed + 1) { Prismfall::Bosses.wild_battle(:WAVE_C12_FLORGES, :can_lose => true) }
    wins += 1 if log.errors.empty? && log.text.include?("Worry Seed") && log.outcome == 2
    puts "  probe #{seed}: outcome #{log.outcome}, #{log.turns} turns, Worry Seed #{log.text.include?('Worry Seed')}, errors #{log.errors.length}" if ENV["PROBE_DEBUG"]
    File.write("/tmp/shed_probe_#{seed}.txt", log.text) if ENV["PROBE_DEBUG"]
  end
  probe_ok = wins == 3
  puts "#{probe_ok ? 'ok  ' : 'NONE'} probe: the Florges boss took Wonder Guard off a lone Shedinja and beat it in #{wins} of 3 battles"
end

bad = rows.reject { |r| r[2] }
rows.sort.each { |r| puts format("%-4s %-46s %-40s %s", r[2] ? "ok" : "NONE", r[0][0, 46], r[1][0, 40], r[2].to_s) } if ARGV.include?("--all")
puts "\n#{rows.length} major teams at Lv #{FLOOR}+ checked, #{bad.length} failed (fewer answers to Wonder Guard than needed: two for a team of three or more)"
bad.each { |r| puts "  NONE #{r[0]}   (#{r[1]})  has: #{r[3].empty? ? 'nothing' : r[3].join(', ')}" }
exit(bad.empty? && probe_ok ? 0 : 1)
