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
          :LEDIAN => [:BUG, :FIGHTING], :BRONZOR => [:GHOST, :PSYCHIC], :BRONZONG => [:GHOST, :PSYCHIC] }
SIGNATURE = { :LANTERNFRUIT => [:FAIRY, "LowerTargetAttack1"], :HARPOONLANCE => [:ICE, "TrapTargetInBattle"],
              :SKYLANTERN => [:FLYING, "RaiseUserSpAtk1"], :CINDERSONG => [:FIRE, "BurnTarget"],
              :FLURRYJAB => [:FIGHTING, "HitTwoToFiveTimes"], :KNELL => [:GHOST, "DoublePowerIfAllyFaintedLastTurn"] }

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
check("12 Velmoran forms compile with their types and their species' base stat total", bad.empty?, bad.keys.inspect)
bad = SIGNATURE.reject { |m, (t, code)| GameData::Move.exists?(m) && GameData::Move.get(m).type == t && GameData::Move.get(m).function_code == code }
check("6 signature moves compile (#{SIGNATURE.keys.join(', ')})", bad.empty?, bad.keys.inspect)
check("Gloam Harvest compiles and is Velmoran Tropius's hidden ability",
      GameData::Ability.exists?(:GLOAMHARVEST) && GameData::Species.get_species_form(:TROPIUS, 1).hidden_abilities == [:GLOAMHARVEST])
sig_learners = { :LANTERNFRUIT => :TROPIUS, :HARPOONLANCE => :SEAKING, :SKYLANTERN => :DRIFBLIM, :CINDERSONG => :FLYGON,
                 :FLURRYJAB => :LEDIAN, :KNELL => :BRONZONG }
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

fails = RESULTS.count { |x| !x[1] }
puts
puts "#{RESULTS.length - fails}/#{RESULTS.length} checks passed"
exit(fails.zero? ? 0 : 1)
