#===============================================================================
# Velmoran forms (Prismfall Core/048_VelmoraForms.rb, pbs/*_velmora.txt, design/VELMORA_FORMS.md), headless:
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_velmora_forms.rb
# The forms compile with the designed types and the species' own base stat total; wild, gift and egg Pokémon are
# Velmoran and trainers' aren't unless they ask; evolution keeps the form; the signature moves and Gloam Harvest
# work in real battles.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

TYPES = { :TROPIUS => [:GRASS, :FAIRY], :GOLDEEN => [:WATER, :ICE], :SEAKING => [:WATER, :ICE],
          :DRIFLOON => [:ELECTRIC, :FLYING], :DRIFBLIM => [:ELECTRIC, :FLYING], :TRAPINCH => [:FIRE],
          :VIBRAVA => [:FIRE, :DRAGON], :FLYGON => [:FIRE, :DRAGON], :LEDYBA => [:BUG, :FIGHTING],
          :LEDIAN => [:BUG, :FIGHTING], :BRONZOR => [:GHOST, :PSYCHIC], :BRONZONG => [:GHOST, :PSYCHIC],
          # wave 2
          :BALTOY => [:ROCK, :GHOST], :CLAYDOL => [:ROCK, :GHOST], :MURKROW => [:STEEL, :DARK],
          :HONCHKROW => [:STEEL, :DARK], :KRICKETOT => [:BUG, :STEEL], :KRICKETUNE => [:BUG, :STEEL],
          # wave 3
          :BARBOACH => [:WATER, :ELECTRIC], :WHISCASH => [:WATER, :ELECTRIC], :HOOTHOOT => [:DARK, :PSYCHIC],
          :NOCTOWL => [:DARK, :PSYCHIC], :SUNKERN => [:GRASS], :SUNFLORA => [:GRASS, :FIRE], :DUCKLETT => [:ICE, :FAIRY],
          :SWANNA => [:ICE, :FAIRY], :WOOBAT => [:POISON, :PSYCHIC], :SWOOBAT => [:POISON, :PSYCHIC] }
SIGNATURE = { :LANTERNFRUIT => [:FAIRY, "LowerTargetAttack1"], :HARPOONLANCE => [:ICE, "TrapTargetInBattle"],
              :SKYLANTERN => [:FLYING, "RaiseUserSpAtk1"], :CINDERSONG => [:FIRE, "BurnTarget"],
              :FLURRYJAB => [:FIGHTING, "HitTwoToFiveTimes"], :KNELL => [:GHOST, "DoublePowerIfAllyFaintedLastTurn"],
              :TOMBSTONE => [:ROCK, "EffectivenessIncludesGhostType"], :IRONVERDICT => [:STEEL, "DoublePowerIfTargetActed"],
              :VESPERTOLL => [:STEEL, "None"],
              :SILTSHOCK => [:ELECTRIC, "LowerTargetAccuracy1"], :OWLSVIGIL => [:DARK, "LowerTargetSpDef1"],
              :CINDERBLOOM => [:FIRE, "BurnTarget"], :FROSTWALTZ => [:ICE, "LowerTargetSpeed1"], :MIASMANOTE => [:POISON, "PoisonTarget"] }

Harness.new_game_state
$prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
Prismfall.set_difficulty(:STANDARD) if Prismfall.respond_to?(:set_difficulty)
$player.badges = Array.new(18, true)      # Lv 50 test Pokémon must obey

# --- data -----------------------------------------------------------------------------------------------------
bad = TYPES.reject do |sp, types|
  f = GameData::Species.get_species_form(sp, 1)
  b = GameData::Species.get(sp)
  f.form == 1 && f.types == types && f.base_stats.values.sum == b.base_stats.values.sum && f.form_name == "Velmoran"
end
check("#{TYPES.length} Velmoran forms compile with their types and their species' base stat total", bad.empty?, bad.keys.inspect)
bad = SIGNATURE.reject { |m, (t, code)| GameData::Move.exists?(m) && GameData::Move.get(m).type == t && GameData::Move.get(m).function_code == code }
check("#{SIGNATURE.length} signature moves compile (#{SIGNATURE.keys.join(', ')})", bad.empty?, bad.keys.inspect)
check("Gloam Harvest compiles and is Velmoran Tropius's hidden ability",
      GameData::Ability.exists?(:GLOAMHARVEST) && GameData::Species.get_species_form(:TROPIUS, 1).hidden_abilities == [:GLOAMHARVEST])
sig_learners = { :LANTERNFRUIT => :TROPIUS, :HARPOONLANCE => :SEAKING, :SKYLANTERN => :DRIFBLIM, :CINDERSONG => :FLYGON,
                 :FLURRYJAB => :LEDIAN, :KNELL => :BRONZONG, :TOMBSTONE => :CLAYDOL, :IRONVERDICT => :HONCHKROW,
                 :VESPERTOLL => :KRICKETUNE, :SILTSHOCK => :WHISCASH, :OWLSVIGIL => :NOCTOWL, :CINDERBLOOM => :SUNFLORA,
                 :FROSTWALTZ => :SWANNA, :MIASMANOTE => :SWOOBAT }
bad = sig_learners.reject { |m, sp| GameData::Species.get_species_form(sp, 1).moves.any? { |lv, mv| mv == m } }
check("each signature move is on its form's level-up list", bad.empty?, bad.inspect)
bad = sig_learners.select { |m, sp| GameData::Species.get(sp).moves.any? { |lv, mv| mv == m } }
check("  and not on the regular form's", bad.empty?, bad.inspect)

# --- which form a new Pokémon gets ------------------------------------------------------------------------------
wild = Pokemon.new(:TROPIUS, 30)
check("a wild/gift Tropius (the player's) is Velmoran: #{wild.types.inspect}, #{wild.ability_id}",
      wild.form == 1 && wild.types == [:GRASS, :FAIRY])
check("  and knows Velmoran moves (#{wild.moves.map(&:id).join(', ')})",
      wild.moves.all? { |m| GameData::Species.get_species_form(:TROPIUS, 1).moves.any? { |lv, mv| mv == m.id } })
npc = NPCTrainer.new("Noelani", :BEAUTY)
tr = Pokemon.new(:TROPIUS, 30, npc)
check("a trainer's Tropius with no Form line stays the regular form", tr.form == 0 && tr.types == [:GRASS, :FLYING])
tr1 = Pokemon.new(:TROPIUS, 30, npc); tr1.form = 1
check("  and Form = 1 gives a trainer the Velmoran form", tr1.form == 1 && tr1.types == [:GRASS, :FAIRY])
other = Pokemon.new(:PIKACHU, 30)
check("species without a Velmoran form are untouched", other.form == 0)
g = Pokemon.new(:GOLDEEN, 33)
g.species = :SEAKING
check("evolution keeps the form (Goldeen -> Seaking: #{g.types.inspect})", g.form == 1 && g.types == [:WATER, :ICE])
tp = Pokemon.new(:TRAPINCH, 35); tp.species = :VIBRAVA
check("  Trapinch -> Vibrava: #{tp.types.inspect}", tp.form == 1 && tp.types == [:FIRE, :DRAGON])
egg_form = MultipleForms.call("getFormOnEggCreation", Pokemon.new(:LEDYBA, 1))
check("eggs hatch Velmoran", egg_form == 1, egg_form.inspect)

# --- battles ------------------------------------------------------------------------------------------------------
def tank(sp, lv, form, ability, moves, item = nil)
  p = Pokemon.new(sp, lv)
  p.form = form
  p.ability = ability if ability
  p.item = item
  p.moves = moves.map { |m| Pokemon::Move.new(m) }
  p.calc_stats
  p.instance_variable_set(:@totalhp, 4000); p.instance_variable_set(:@hp, 4000)
  p
end

def control(moves_by_side, turns)
  n = 0
  lambda do |battle|
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      n += 1 if @battle.pbOwnedByPlayer?(idx)
      if n > turns
        @battle.decision = 3
        next
      end
      @battle.pbRegisterMove(idx, @battle.pbOwnedByPlayer?(idx) ? moves_by_side[0] : moves_by_side[1], false)
    end
  end
end

# Gloam Harvest: the Sitrus Berry comes back every turn (plain Harvest is a coin flip outside the sun)
harvested = { :GLOAMHARVEST => 0, :HARVEST => 0 }
[:GLOAMHARVEST, :HARVEST].each do |ab|
  # Teatime eats the held Berry every turn, so there is always a used Berry to restore at the end of it
  me = tank(:TROPIUS, 50, 1, ab, [:TEATIME], :SITRUSBERRY)
  $player.party = [me]
  foe = tank(:MACHAMP, 50, 0, nil, [:BULKUP])
  log = Harness.run_battle("gloam_#{ab}", :seed => 11, :setup => control([0, 0], 8)) { WildBattle.start(foe) }
  harvested[ab] = log.text.scan(/harvested one Sitrus Berry/).length
  check("#{ab}: the battle runs with no engine error", log.errors.empty?, log.errors.map { |e| e[:message] }.join("; "))
end
check("Gloam Harvest restores the Berry every turn (#{harvested[:GLOAMHARVEST]} times in 8 turns) and beats plain Harvest (#{harvested[:HARVEST]})",
      harvested[:GLOAMHARVEST] >= 7 && harvested[:GLOAMHARVEST] > harvested[:HARVEST], harvested.inspect)

# Harpoon Lance: the target can't switch out after it lands
me = tank(:SEAKING, 50, 1, :SWIFTSWIM, [:HARPOONLANCE])
$player.party = [me]
trapped = nil
setup = lambda do |battle|
  n = 0
  battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
    if @battle.pbOwnedByPlayer?(idx)
      n += 1
      if n > 2
        foe_b = @battle.battlers[1]
        trapped = !foe_b.fainted? && !@battle.pbCanSwitchOut?(1)
        @battle.decision = 3
        next
      end
      @battle.pbRegisterMove(idx, 0, false)
    else
      @battle.pbRegisterMove(idx, 0, false)
    end
  end
end
foe = tank(:GARCHOMP, 50, 0, nil, [:BULKUP])
log = Harness.run_battle("harpoon", :seed => 5, :setup => setup) { WildBattle.start(foe) }
check("Harpoon Lance hits (\"#{log.text[/[^\n]*Harpoon Lance[^\n]*/]}\") and the target can't switch out after it",
      log.errors.empty? && log.text.include?("Harpoon Lance") && trapped == true, [trapped, log.errors.map { |e| e[:message] }].inspect)

# Sky Lantern raises Sp. Atk; Flurry Jab hits 2-5 times with Iron Fist; Cinder Song is a sound move; Knell doubles
spatk = nil
me = tank(:DRIFBLIM, 50, 1, :UNBURDEN, [:SKYLANTERN])
$player.party = [me]
setup = lambda do |battle|
  n = 0
  battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
    if @battle.pbOwnedByPlayer?(idx)
      n += 1
      if n > 1
        spatk = @battle.battlers[0].stages[:SPECIAL_ATTACK]
        @battle.decision = 3
        next
      end
    end
    @battle.pbRegisterMove(idx, 0, false)
  end
end
log = Harness.run_battle("skylantern", :seed => 5, :setup => setup) { WildBattle.start(tank(:SNORLAX, 50, 0, nil, [:BULKUP])) }
check("Sky Lantern raises the user's Sp. Atk (stage #{spatk.inspect})", log.errors.empty? && spatk == 1, log.errors.inspect)

me = tank(:LEDIAN, 50, 1, :IRONFIST, [:FLURRYJAB])
$player.party = [me]
log = Harness.run_battle("flurry", :seed => 9, :setup => control([0, 0], 1)) { WildBattle.start(tank(:SNORLAX, 50, 0, nil, [:BULKUP])) }
hits = log.text[/Hit (\d+) time/, 1].to_i
check("Flurry Jab hits #{hits} times and counts as a punch", log.errors.empty? && hits.between?(2, 5) &&
      GameData::Move.get(:FLURRYJAB).flags.include?("Punching"), log.text[-300..].to_s)
check("Cinder Song is a sound move that hits both foes; Knell is a sound move",
      GameData::Move.get(:CINDERSONG).flags.include?("Sound") && GameData::Move.get(:CINDERSONG).target == :AllNearFoes &&
      GameData::Move.get(:KNELL).flags.include?("Sound"))

# --- wave 2 moves in battle ---------------------------------------------------------------------------------------
clay = tank(:CLAYDOL, 50, 1, :LEVITATE, [:TOMBSTONE])
$player.party = [clay]
log = Harness.run_battle("tombstone", :seed => 11, :setup => control([0, 0], 1)) { WildBattle.start(tank(:GENGAR, 50, 0, nil, [:SPLASH])) }
eff = log.text =~ /super effective/i
log2 = Harness.run_battle("tombstone_normal", :seed => 12, :setup => control([0, 0], 1)) { WildBattle.start(tank(:SNORLAX, 50, 0, nil, [:SPLASH])) }
check("Tombstone hits Gengar super effectively (Rock and Ghost) and passes through a Normal type",
      log.errors.empty? && log2.errors.empty? && eff && log2.text =~ /doesn't affect|no effect/i, [log.text[-200..], log2.text[-200..]].inspect)
check("  its move class is defined (048_VelmoraForms.rb)",
      Battle::Move.const_defined?(:EffectivenessIncludesGhostType) && Battle::Move::EffectivenessIncludesGhostType < Battle::Move)
kt = tank(:KRICKETUNE, 50, 1, :PUNKROCK, [:VESPERTOLL])
check("Velmoran Kricketune: Bug/Steel, Punk Rock, and Vesper Toll is a sound move that hits every foe",
      kt.types == [:BUG, :STEEL] && GameData::Move.get(:VESPERTOLL).flags.include?("Sound") &&
      GameData::Move.get(:VESPERTOLL).target == :AllNearFoes)
mk = Pokemon.new(:MURKROW, 40); mk.species = :HONCHKROW
check("Murkrow -> Honchkrow keeps the form (#{mk.types.inspect}) and Iron Verdict is a Payback-style move",
      mk.form == 1 && mk.types == [:STEEL, :DARK] && GameData::Move.get(:IRONVERDICT).function_code == "DoublePowerIfTargetActed")

# Local trainers that opted in (pbs/trainers.txt "Form = 1"): they load Velmoran, with the form's abilities and with
# moves the form (or its pre-evolution) learns by that level, by tutor or as an egg move.
velmora = %i[TROPIUS GOLDEEN SEAKING DRIFLOON DRIFBLIM TRAPINCH VIBRAVA FLYGON LEDYBA LEDIAN BRONZOR BRONZONG]
opted = GameData::Trainer.keys.select do |k|
  GameData::Trainer.get(*k).pokemon.any? { |p| velmora.include?(p[:species]) && p[:form] == 1 }
end
bad = []
opted.each do |k|
  t = pbLoadTrainer(*k)
  t.party.each do |pk|
    next if !velmora.include?(pk.species)
    sd = GameData::Species.get_species_form(pk.species, pk.form)
    learn = sd.tutor_moves + sd.get_egg_moves
    fam = sd
    while fam
      learn += fam.moves.select { |lv, _m| lv <= pk.level }.map { |_lv, m| m }
      pre = fam.get_previous_species
      fam = (pre && pre != fam.species) ? GameData::Species.get_species_form(pre, pk.form) : nil
    end
    abil = sd.abilities + sd.hidden_abilities
    ok = pk.form == 1 && pk.types == sd.types && abil.include?(pk.ability_id) && pk.moves.all? { |m| learn.include?(m.id) }
    bad << "#{k.inspect} #{pk.species} f#{pk.form} #{pk.ability_id} #{pk.moves.map(&:id).inspect}" if !ok
  end
end
check("#{opted.length} trainer entries (#{opted.map { |k| k[1] }.uniq.length} local trainers, all difficulties) field Velmoran forms " \
      "with the form's abilities and legal moves", opted.length >= 30 && bad.empty?, bad.first(3).inspect)
sig = { :SEAKING => :HARPOONLANCE, :DRIFBLIM => :SKYLANTERN, :VIBRAVA => :CINDERSONG, :FLYGON => :CINDERSONG, :LEDIAN => :FLURRYJAB, :BRONZONG => :KNELL, :TROPIUS => :LANTERNFRUIT }
missing = []
opted.each { |k| pbLoadTrainer(*k).party.each { |pk| missing << "#{k[1]} #{pk.species}" if pk.form == 1 && sig[pk.species] && !pk.hasMove?(sig[pk.species]) } }
check("  the evolved ones and Tropius use their signature move", missing.empty?, missing.uniq.inspect)
bosses = opted.select { |k| k[0].to_s =~ /LEADER|CHAMPION|RIVAL|MERIDIAN|HOLLOW|ASHKAAR|ARCHSEER/ }
approved = %i[LEADER_ILSA CHAMPION_VALEN LEADER_SIGRUN]   # Reuben, 2026-12-13: their Bronzong and Flygon go Velmoran
check("  the only bosses among them are Ilsa, Valen and Sigrun (Reuben's OK), on every version they bring the Pokemon",
      bosses.all? { |k| approved.include?(k[0]) } && approved.all? { |t| bosses.count { |k| k[0] == t } >= 6 },
      bosses.map { |k| k[0] }.tally.inspect)

fails = RESULTS.count { |x| !x[1] }
puts
puts "#{RESULTS.length - fails}/#{RESULTS.length} checks passed"
exit(fails.zero? ? 0 : 1)
