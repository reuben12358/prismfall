#===============================================================================
# Walls: which Pokemon the player can have by a boss fight are immune to EVERY attacking move one of the boss's
# Pokemon has (Reuben 2026-12-21: "a gastrodon with storm drain completely counters [a Lanturn with only Water and
# Electric moves]... we should ensure such cases are happening at minimal").
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_walls.rb [--json out.json] [--fights G1,G2,...]
# A wall: for some ability the Pokemon can have (hidden ones too: the game hands out Ability Patches), each damaging
# move of the boss's Pokemon does nothing to it, as the battle would compute it on the boss's own field:
#   * type immunity (with the field's :effectiveness_mods that lift one: Corrosive Mire, Hollow Cathedral), Scrappy /
#     Mind's Eye, Thousand Arrows on fliers and Levitate;
#   * Levitate / Earth Eater, Flash Fire / Well-Baked Body, Volt Absorb / Lightning Rod / Motor Drive, Water Absorb /
#     Storm Drain / Dry Skin, Sap Sipper, Soundproof (sound moves), Bulletproof (ball and bomb moves), Wind Rider
#     (wind moves), Wonder Guard (anything not super effective); Mold Breaker, Teravolt and Turboblaze ignore these;
#   * the move's real type: -ate abilities, Normalize, Liquid Voice, Hidden Power, Revelation Dance, Judgment and
#     Multi-Attack / Techno Blast by the held item.
# "Can have by then": design/pokemon_by_badge.csv (species and forms, with the badges they come at), a fight with b
# badges seeing every row with badges <= b. A boss Pokemon with no damaging move is listed apart (anything walls it).
#===============================================================================
load File.join(__dir__, "boot.rb")
require "json"
require "csv"
Harness.new_game_state   # trainers are built against a player (their foreign IDs)

ARGS = ARGV.dup
json_out = (i = ARGS.index("--json")) ? ARGS[i + 1] : nil
only = (i = ARGS.index("--fights")) ? ARGS[i + 1].split(",") : nil

# ---- who the player can have, and from when ---------------------------------------------------------------------------
pool = []
CSV.foreach(File.expand_path("../../design/pokemon_by_badge.csv", __dir__), headers: true) do |r|
  id = r["id"].to_s
  base, form = id.match(/\A(.+?)(?:_(\d+))?\z/).captures
  sp = (GameData::Species.get_species_form(base.to_sym, form.to_i) rescue nil)
  next if !sp
  abil = (sp.abilities + sp.hidden_abilities).uniq
  next if r["stage"].to_i >= 19                      # post-game only (Heatran and the other roamers)
  pool << { :id => id, :sp => sp, :types => sp.types.uniq, :abilities => abil, :badges => r["badges"].to_i }
end

IGNORERS = %i[MOLDBREAKER TERAVOLT TURBOBLAZE]
ATE = { :PIXILATE => :FAIRY, :REFRIGERATE => :ICE, :AERILATE => :FLYING, :GALVANIZE => :ELECTRIC }
ABSORB = { :LEVITATE => :GROUND, :EARTHEATER => :GROUND, :FLASHFIRE => :FIRE, :WELLBAKEDBODY => :FIRE,
           :VOLTABSORB => :ELECTRIC, :LIGHTNINGROD => :ELECTRIC, :MOTORDRIVE => :ELECTRIC, :WATERABSORB => :WATER,
           :STORMDRAIN => :WATER, :DRYSKIN => :WATER, :SAPSIPPER => :GRASS }
PLATE = { :FLAMEPLATE => :FIRE, :SPLASHPLATE => :WATER, :ZAPPLATE => :ELECTRIC, :MEADOWPLATE => :GRASS,
          :ICICLEPLATE => :ICE, :FISTPLATE => :FIGHTING, :TOXICPLATE => :POISON, :EARTHPLATE => :GROUND,
          :SKYPLATE => :FLYING, :MINDPLATE => :PSYCHIC, :INSECTPLATE => :BUG, :STONEPLATE => :ROCK,
          :SPOOKYPLATE => :GHOST, :DREADPLATE => :DARK, :DRACOPLATE => :DRAGON, :IRONPLATE => :STEEL,
          :PIXIEPLATE => :FAIRY }

# the damaging moves of one boss Pokemon, each as [move id, type the battle gives it, flags]
def attacks_of(pkmn)
  ab = pkmn.ability_id
  pkmn.moves.map { |m| GameData::Move.try_get(m.id) }.compact.reject { |mv| mv.category == 2 }.map do |mv|
    t = mv.type
    fc = mv.function_code.to_s
    t = pbHiddenPower(pkmn)[0] if fc == "TypeDependsOnUserIVs" && defined?(pbHiddenPower)
    t = pkmn.types[0] if fc == "TypeIsUserFirstType"
    if %w[TypeDependsOnUserPlate TypeDependsOnUserMemory TypeDependsOnUserDrive].include?(fc) && pkmn.item_id
      t = PLATE[pkmn.item_id] || t
    end
    t = ATE[ab] if ATE[ab] && t == :NORMAL
    t = :NORMAL if ab == :NORMALIZE
    t = :WATER if ab == :LIQUIDVOICE && mv.flags.any? { |f| f.to_s == "Sound" }
    [mv.id, t, mv.flags.map(&:to_s)]
  end
end

# does this attack do nothing to a Pokemon of these types with this ability, on this field?
def nothing?(atk, types, ability, attacker_ability, lifted)
  id, t, flags = atk
  scrappy = %i[SCRAPPY MINDSEYE].include?(attacker_ability)
  mult = types.map do |d|
    e = Effectiveness.get_type_effectiveness(t, d).to_f / Effectiveness::NORMAL_EFFECTIVE
    e = 1.0 if e == 0 && lifted.include?([t, d])
    e = 1.0 if e == 0 && scrappy && d == :GHOST && %i[NORMAL FIGHTING].include?(t)
    e = 1.0 if e == 0 && id == :THOUSANDARROWS && d == :FLYING
    e
  end.inject(1.0) { |a, b| a * b }
  return true if mult == 0
  return false if !ability || IGNORERS.include?(attacker_ability)
  return true if ABSORB[ability] == t && !(id == :THOUSANDARROWS && ability == :LEVITATE)
  return true if ability == :SOUNDPROOF && flags.include?("Sound")
  return true if ability == :BULLETPROOF && flags.include?("Bomb")
  return true if ability == :WINDRIDER && flags.include?("Wind")
  return true if ability == :WONDERGUARD && mult <= 1.0
  false
end

def walls_for(pkmn, field, cands)
  if pkmn.respond_to?(:hasMegaForm?) && pkmn.hasMegaForm?
    pkmn = pkmn.clone
    pkmn.makeMega rescue nil
  end
  atks = attacks_of(pkmn)
  return nil if atks.empty?
  defn = (FieldEffects.definition_for(field) rescue nil) || (FieldEffects.get(field) rescue nil) || {}
  lifted = Array(defn[:effectiveness_mods]).select { |m| m[:set].to_f > 0 && !m[:target] }
                                           .flat_map { |m| Array(m[:attack]).product(Array(m[:defend])) }
  cands.select do |c|
    ([nil] + c[:abilities]).any? { |ab| atks.all? { |a| nothing?(a, c[:types], ab, pkmn.ability_id, lifted) } }
  end.map { |c| c[:id] }
end

# ---- the fights --------------------------------------------------------------------------------------------------------
fights = []
Prismfall::GYMS.each_with_index do |g, i|
  n = i + 1
  v = g[:version] || 0
  [["G#{n}", v, "Standard"], ["G#{n}H", v + 100, "Hard"]].each do |key, ver, mode|
    fights << { :key => key, :label => "Gym #{n} #{g[:trainer_name]} (#{mode})", :team => [g[:trainer_type], g[:trainer_name], ver],
                :badges => n - 1, :field => g[:field] }
  end
end
# the story reboot's boss fights (the cells of winrates_reboot.rb: badges held, the field the scene sets); Hard is +100
STORY = [
  ["R5ROM", [[:RIVAL_ROMAN, "Roman", 1]], 4, :DESERT], ["R6JUN", [[:RIVAL_JUNO, "Juno", 6]], 5, :SWAMP],
  ["R6VEX", [[:FIXER_VEX, "Vex", 3]], 5, :CORROSIVE_MIRE], ["R7DAR", [[:RADICAL_DARO, "Daro", 1]], 6, :VOLCANIC],
  ["R9HOL", [[:COMMANDER_HOLLIS, "Hollis", 1]], 8, :MEADOW], ["R9ROM", [[:RIVAL_ROMAN, "Roman", 2]], 8, :CITY],
  ["R10TES", [[:RIVAL_TESSA, "Tessa", 2]], 9, :SNOWY_MOUNTAIN], ["R11SOL", [[:DOCTOR_SOLIS, "Dr. Solis", 1]], 10, :MOUNTAIN],
  ["R13ILA", [[:FIXER_ILANA, "Ilana", 2]], 12, :VOLCANIC], ["R14JUN", [[:RIVAL_JUNO, "Juno", 7]], 13, :HOLLOW_CATHEDRAL],
  ["R15ROM", [[:RIVAL_ROMAN, "Roman", 3]], 14, :FACTORY],
  ["R15HOLROM", [[:COMMANDER_HOLLIS, "Hollis", 2], [:RIVAL_ROMAN, "Roman", 4]], 14, :FACTORY],
  ["R15HOLMAG", [[:COMMANDER_HOLLIS, "Hollis", 2], [:LEADER_MAGNUS, "Magnus", 50]], 14, :FACTORY],
  ["R16ROMTES", [[:RIVAL_ROMAN, "Roman", 5], [:RIVAL_TESSA, "Tessa", 3]], 15, :NEW_MOON],
  ["R16REIMIL", [[:RIVAL_REID, "Reid", 4], [:RIVAL_MILA, "Mila", 2]], 15, :NEW_MOON],
  ["R16VEX", [[:FIXER_VEX, "Vex", 5]], 15, :NEW_MOON],
  ["R18KAEL", [[:ASHKAAR_OFFICER, "Ember-Marshal Kael", 0]], 17, :GLASS_DUNES],
  ["R18YRSA", [[:ISENMAR_OFFICER, "Flood-Marshal Yrsa", 0]], 17, :GLASS_DUNES],
  ["R20TAG", [[:DOCTOR_SOLIS, "Dr. Solis", 2], [:FIXER_ILANA, "Ilana", 4]], 18, :PRISM_ARENA],
  ["R20SOL", [[:DOCTOR_SOLIS, "Dr. Solis", 3]], 18, :PRISM_ARENA], ["R20ILA", [[:FIXER_ILANA, "Ilana", 5]], 18, :PRISM_ARENA],
  ["R20ORIN", [[:DIRECTOR_ORIN, "Orin", 1]], 18, :PRISM_ARENA], ["R20ORIN_R", [[:DIRECTOR_ORIN, "Orin", 2]], 18, :PRISM_ARENA],
  ["R20TESMIL", [[:RIVAL_TESSA, "Tessa", 4], [:RIVAL_MILA, "Mila", 4]], 18, :PRISM_ARENA],
  ["R20REIROM", [[:RIVAL_REID, "Reid", 6], [:RIVAL_ROMAN, "Roman", 6]], 18, :PRISM_ARENA],
  ["E18_TIDE", [[:ARCEUS_CHORUS, "the Tide", 0]], 18, nil], ["E18_ECLIPSE", [[:ARCEUS_CHORUS, "the Eclipse", 0]], 18, nil],
  ["E18_DAWN", [[:ARCEUS_CHORUS, "the Dawn", 0]], 18, nil]
]
STORY.each do |key, teams, b, field|
  [[key, 0, "Standard"], [key + "H", 100, "Hard"]].each do |k, add, mode|
    fights << { :key => k, :label => "#{key} #{teams.map { |t| t[1] }.join(' & ')} (#{mode})",
                :teams => teams.map { |tt, nm, v| [tt, nm, v + add] }, :badges => b, :field => field }
  end
end
fights.select! { |f| only.include?(f[:key]) } if only

out = []
fights.each do |f|
  teams = f[:teams] || [f[:team]]
  trs = teams.map do |tt, nm, v|
    GameData::Trainer.try_get(tt, nm, v) || (tt.to_s.start_with?("LEADER_") ? GameData::Trainer.try_get(tt, nm, v + 30) : nil) ||
      (v >= 100 ? GameData::Trainer.try_get(tt, nm, v - 100) : nil)   # a fight with no Hard team uses its Standard one
  end
  if trs.any?(&:nil?)
    out << { "fight" => f[:key], "label" => f[:label], "missing" => true }
    next
  end
  party = trs.flat_map { |t| t.to_trainer.party }
  cands = pool.select { |c| c[:badges] <= f[:badges] }
  mons = party.map do |pk|
    w = walls_for(pk, f[:field], cands)
    { "species" => pk.species.to_s, "form" => pk.form, "level" => pk.level, "ability" => pk.ability_id.to_s,
      "moves" => pk.moves.map { |m| m.id.to_s }, "walls" => w, "no_attacks" => w.nil? }
  end
  out << { "fight" => f[:key], "label" => f[:label], "badges" => f[:badges], "field" => f[:field].to_s, "mons" => mons,
           "teams" => trs.map { |t| [t.trainer_type.to_s, t.real_name, t.version] } }
end

walled = out.sum { |f| (f["mons"] || []).count { |m| m["walls"] && !m["walls"].empty? } }
total = out.sum { |f| (f["mons"] || []).length }
out.each do |f|
  (f["mons"] || []).each do |m|
    next if !m["walls"] || m["walls"].empty?
    puts "#{f['label']}: #{m['species']} (#{m['moves'].join('/')}) is walled by #{m['walls'].length}: #{m['walls'].first(12).join(', ')}"
  end
  (f["mons"] || []).select { |m| m["no_attacks"] }.each { |m| puts "#{f['label']}: #{m['species']} has no damaging move" }
end
# ---- --fix out.json: for each walled boss Pokemon, one legal move swap that leaves no wall but Shedinja --------------
EXEMPT = %w[]   # Reuben 2026-12-21: Shedinja too ("yes give it moves that hits shedinja")
KEEP_STATUS = %i[STEALTHROCK SPIKES TOXICSPIKES STICKYWEB RECOVER ROOST SLACKOFF SOFTBOILED MOONLIGHT SYNTHESIS MORNINGSUN
                 SHOREUP WISH STRENGTHSAP REFLECT LIGHTSCREEN AURORAVEIL TRICKROOM TAILWIND DESTINYBOND PROTECT DETECT
                 SPIKYSHIELD KINGSSHIELD BANEFULBUNKER SILKTRAP FAKEOUT FOLLOWME RAGEPOWDER SPORE SLEEPPOWDER
                 WILLOWISP TOXIC THUNDERWAVE LEECHSEED GLARE]
SETUP = %i[SWORDSDANCE DRAGONDANCE QUIVERDANCE CALMMIND NASTYPLOT BULKUP SHELLSMASH SHIFTGEAR CLANGOROUSSOUL COIL GEOMANCY
           TAILGLOW VICTORYDANCE AGILITY ROCKPOLISH IRONDEFENSE COTTONGUARD CURSE AMNESIA GROWTH WORKUP HONECLAWS]
BAD_NEW = %i[SOLARBEAM SOLARBLADE HYPERBEAM GIGAIMPACT SKYATTACK FOCUSPUNCH EXPLOSION SELFDESTRUCT FINALGAMBIT DREAMEATER
             FUTURESIGHT DOOMDESIRE BELCH SNORE LASTRESORT SYNCHRONOISE SPITUP FLING NATURALGIFT TRUMPCARD COUNTER MIRRORCOAT
             METALBURST BIDE ENDEAVOR SUPERFANG NATURESMADNESS RUINATION FLY DIG DIVE BOUNCE PHANTOMFORCE SHADOWFORCE
             METEORBEAM SKULLBASH RAZORWIND GEOMANCY STEELBEAM MINDBLOWN UPROAR STEELROLLER RISINGVOLTAGE HIDDENPOWER]
SELF_DROP = %i[OVERHEAT LEAFSTORM DRACOMETEOR PSYCHOBOOST FLEURCANNON MAKEITRAIN SUPERPOWER HAMMERARM ICEHAMMER]   # a little less
SIGNATURE = %i[JUDGMENT MULTIATTACK TECHNOBLAST REVELATIONDANCE IVYCUDGEL RAGINGBULL]   # never the slot that gives way
fix_json = (i = ARGS.index("--fix")) ? ARGS[i + 1] : nil
if fix_json
  fixes = []
  team_used = Hash.new(0)                        # a team gets different new moves where it can
  out.each do |f|
    next if f["missing"]
    tr_party = f["teams"].flat_map { |tt, nm, v| GameData::Trainer.get(tt.to_sym, nm, v).to_trainer.party.map { |pk| [[tt, nm, v], pk] } }
    idx = Hash.new(-1)
    cands = pool.select { |c| c[:badges] <= f["badges"] }.reject { |c| EXEMPT.include?(c[:id]) }
    tr_party.each do |team, pk|
      idx[team] += 1
      next if pk.species == :DITTO
      w = walls_for(pk, f["field"].empty? ? nil : f["field"].to_sym, cands)
      next if w && w.empty?
      sp = pk.species_data
      learn = (sp.moves.select { |l, _m| l <= pk.level }.map { |_l, m| m } + sp.tutor_moves + sp.egg_moves).uniq
      have = pk.moves.map(&:id)
      pick_from = lambda do |minp|
        learn.map { |m| GameData::Move.try_get(m) }.compact.select do |mv|
          mv.category != 2 && !BAD_NEW.include?(mv.id) && !have.include?(mv.id) && mv.power.to_i >= minp &&
            (mv.accuracy.to_i == 0 || mv.accuracy.to_i >= 80)
        end
      end
      new_moves = pick_from.call(70)
      # which slot gives way: a status move that isn't a role (hazards, recovery, screens, Trick Room...), then a damaging
      # move of a type the set already has, then the weakest non-STAB attack, then a setup move, then the weakest STAB
      dmg = have.each_with_index.map { |m, i| [GameData::Move.get(m), i] }
      val = lambda { |mv| mv.power.to_i * (mv.accuracy.to_i == 0 ? 100 : mv.accuracy.to_i) }
      order = []
      dmg.each { |mv, i| order << [0, i] if mv.category == 2 && !KEEP_STATUS.include?(mv.id) && !SETUP.include?(mv.id) }
      dmg.select { |mv, _| mv.category != 2 }.group_by { |mv, _| mv.type }.each do |_t, ms|
        ms.sort_by { |mv, _| val.call(mv) }[0...-1].each { |_mv, i| order << [1, i] } if ms.length > 1
      end
      dmg.select { |mv, _| mv.category != 2 && !pk.types.include?(mv.type) && mv.priority <= 0 }.sort_by { |mv, _| val.call(mv) }.each { |_mv, i| order << [2, i] }
      dmg.each { |mv, i| order << [3, i] if SETUP.include?(mv.id) }
      dmg.each { |mv, i| order << [3, i] if mv.category != 2 && mv.priority > 0 && !pk.types.include?(mv.type) }
      dmg.select { |mv, _| mv.category != 2 && pk.types.include?(mv.type) }.sort_by { |mv, _| val.call(mv) }.each { |_mv, i| order << [4, i] }
      # first of all: an attack swapped for another of its own type that gets past the wall (Sludge Bomb -> Sludge Wave)
      order = dmg.select { |mv, _| mv.category != 2 }.map { |_mv, i| [-1, i] } + order
      order = order.uniq { |r, i| [r == -1, i] }.reject { |_r, i| SIGNATURE.include?(have[i]) }
      cats = dmg.map { |mv, _| mv.category }.reject { |c| c == 2 }
      phys = cats.empty? ? sp.base_stats[:ATTACK] >= sp.base_stats[:SPECIAL_ATTACK] : cats.count(0) * 2 >= cats.length   # the set's own side
      best = nil
      order.each do |rank, slot|
        new_moves.each do |mv|
          next if rank == -1 && mv.type != GameData::Move.get(have[slot]).type
          trial = pk.clone
          trial.moves = pk.moves.map(&:clone)
          trial.moves[slot] = Pokemon::Move.new(mv.id)
          left = walls_for(trial, f["field"].empty? ? nil : f["field"].to_sym, cands)
          next if left.nil? || !left.empty?
          score = val.call(mv) * (pk.types.include?(mv.type) ? 1.5 : 1.0) * ((mv.category == 0) == phys ? 1.0 : 0.6) *
                  (SELF_DROP.include?(mv.id) ? 0.75 : 1.0) * (0.8**team_used[[team, mv.id]])
          best = [rank, -score, slot, mv.id] if !best || ([rank, -score] <=> best[0, 2]) < 0
        end
        break if best
      end
      if !best                                   # nothing of 70+ fits: a weaker attack, the same way
        new_moves = pick_from.call(50)
        order.each do |rank, slot|
          new_moves.each do |mv|
            next if rank == -1 && mv.type != GameData::Move.get(have[slot]).type
            trial = pk.clone
            trial.moves = pk.moves.map(&:clone)
            trial.moves[slot] = Pokemon::Move.new(mv.id)
            left = walls_for(trial, f["field"].empty? ? nil : f["field"].to_sym, cands)
            next if left.nil? || !left.empty?
            score = val.call(mv) * (pk.types.include?(mv.type) ? 1.5 : 1.0) * ((mv.category == 0) == phys ? 1.0 : 0.6) *
                  (SELF_DROP.include?(mv.id) ? 0.75 : 1.0) * (0.8**team_used[[team, mv.id]])
            best = [rank, -score, slot, mv.id] if !best || ([rank, -score] <=> best[0, 2]) < 0
          end
          break if best
        end
      end
      team_used[[team, best[3]]] += 1 if best
      fixes << { "fight" => f["fight"], "team" => team, "index" => idx[team], "species" => pk.species.to_s,
                 "walls" => w ? w.first(8) : ["(no damaging move)"],
                 "old" => best ? have[best[2]].to_s : nil, "new" => best ? best[3].to_s : nil, "slot" => best && best[2] }
    end
  end
  File.write(fix_json, JSON.pretty_generate(fixes))
  fixes.each { |x| puts "FIX #{x['fight']} #{x['team'][1]} #{x['species']}: #{x['old'] || '-'} -> #{x['new'] || 'NONE FOUND'} (walls #{x['walls'].first(4).join(', ')})" }
end
missing = out.select { |f| f["missing"] }.map { |f| f["fight"] }
puts "missing teams: #{missing.join(', ')}" if !missing.empty?
# a Pokemon whose only wall is Shedinja and that can learn no attack Wonder Guard lets through can't be fixed by its
# moveset (Magnezone, Kingdra...): listed, not failed; its team carries the answer
WG_TYPES = %i[FIRE FLYING ROCK GHOST DARK]
no_answer = lambda do |m|
  sp = (GameData::Species.get_species_form(m["species"].to_sym, m["form"].to_i) rescue nil)
  next false if !sp || (m["walls"] - %w[SHEDINJA]).any?
  learn = (sp.moves.select { |l, _| l <= m["level"] }.map { |_l, mv| mv } + sp.tutor_moves + sp.egg_moves).uniq
  learn.none? { |mv| (d = GameData::Move.try_get(mv)) && d.category != 2 && WG_TYPES.include?(d.type) && d.power.to_i >= 40 }
end
unfixable = []
out.each { |f| (f["mons"] || []).each { |m| unfixable << "#{f['fight']} #{m['species']}" if m["walls"] && !m["walls"].empty? && no_answer.call(m) } }
puts "no attack in its learnset gets past Wonder Guard (its team answers Shedinja): #{unfixable.join(', ')}" if !unfixable.empty?
beyond = out.sum { |f| (f["mons"] || []).count { |m| m["walls"] && !(m["walls"] - EXEMPT).empty? && !no_answer.call(m) } }
puts "walls: #{walled} of #{total} boss Pokemon have a wall (#{out.length} fights); fixable: #{beyond}"
puts "#{beyond + missing.length} failed (walled boss Pokemon a move could fix, and missing teams)" if beyond > 0 || !missing.empty?
File.write(json_out, JSON.pretty_generate(out)) if json_out
