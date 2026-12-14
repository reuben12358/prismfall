#===============================================================================
# Prismfall - headless test of the evolution floors (plugins/Prismfall Core/051_EvolutionFloors.rb, 2026-12-14)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_evolution_floors.rb
# An evolution into a Pokemon whose strength band opens in a later act waits for that act's Warden Seals (S 16, A 12,
# B 9, C 5); starters' lines and Velmoran forms are exempt; the player is told where they tried (a level change, a
# battle's end, an item), once per Pokemon, target and badge count; quiet checks (the party screen) say nothing.
#===============================================================================
load File.join(__dir__, "boot.rb")
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

Harness.new_game_state
$prismfall = Prismfall::SaveState.new if !$prismfall
SAID = []
def pbMessage(message, commands = nil, _c = 0, _s = nil, default_cmd = 0, &_b)
  SAID << message.to_s
  return commands ? default_cmd : 0
end
def badges(n) = ($player.badges = Array.new(18) { |i| i < n })
def mk(species, level, form = 0)
  pk = Pokemon.new(species, level)
  pk.form = form if form > 0
  pk.calc_stats
  pk
end

ef = Prismfall::EvolutionFloors
check("the generated table is loaded (#{ef::GATES.size} species)", ef::GATES.size > 150 &&
      ef::GATES[:GYARADOS] == 12 && ef::GATES[:GARCHOMP] == 16 && ef::GATES[:GOLBAT] == 5)
check("starters' lines and Velmoran forms aren't in it", !ef::GATES.key?(:CHARIZARD) && !ef::GATES.key?(:GRENINJA) &&
      !ef::GATES.key?(:FLYGON_1))

karp = mk(:MAGIKARP, 20)
badges(5)
check("Magikarp at Lv 20 with 5 seals doesn't become Gyarados (A: 12 seals)", karp.check_evolution_on_level_up.nil?)
badges(12)
check("...with 12 it does", karp.check_evolution_on_level_up == :GYARADOS)

gible = mk(:GABITE, 52)
badges(15)
check("Gabite at Lv 52 with 15 seals stays Gabite (Garchomp is S: Act V)", gible.check_evolution_on_level_up.nil?)
badges(16)
check("...with 16 it evolves", gible.check_evolution_on_level_up == :GARCHOMP)

badges(0)
check("a starter evolves whenever its level says (Charmeleon, Lv 36, no seals)", mk(:CHARMELEON, 36).check_evolution_on_level_up == :CHARIZARD)
check("a Velmoran form isn't held back (Vibrava form 1, Lv 45)", !mk(:VIBRAVA, 45, 1).check_evolution_on_level_up.nil? ||
      !GameData::Species.exists?(:VIBRAVA_1))
check("a D-band evolution isn't held back (Bidoof -> Bibarel, Lv 15)", mk(:BIDOOF, 15).check_evolution_on_level_up == :BIBAREL)

eevee = mk(:EEVEE, 30)
badges(3)
check("a Water Stone does nothing to Eevee with 3 seals (Vaporeon is A)", eevee.check_evolution_on_use_item(:WATERSTONE).nil?)
check("  the party screen's quiet check says nothing", ef.pending.empty?)
badges(12)
check("  with 12 seals the stone works", eevee.check_evolution_on_use_item(:WATERSTONE) == :VAPOREON)

# What the player sees: a level change (Rare Candy, Exp. Candy) runs inside the same announcing block as these
# (pbChangeLevel, pbChangeExp, pbGainExpFromExpCandy and item use are wrapped; their windows need a real screen)
check("the level-change, Exp. and item paths are wrapped", defined?(__pf_floors__pbChangeLevel) && defined?(__pf_floors__pbChangeExp) &&
      defined?(__pf_floors__pbGainExpFromExpCandy) && ItemHandlers.respond_to?(:__pf_floors__triggerUseOnPokemon))
badges(5)
SAID.clear
karp2 = mk(:MAGIKARP, 20)
ef.announcing { karp2.check_evolution_on_level_up }
check("a held-back evolution where the player tried one is told, once",
      SAID.count { |m| m.include?("can't evolve into Gyarados until you hold 12 Warden Seals") } == 1, SAID.inspect)
SAID.clear
ef.announcing { karp2.check_evolution_on_level_up }
check("...and isn't repeated at the same seal count", SAID.none? { |m| m.include?("can't evolve") }, SAID.inspect)
badges(6)
SAID.clear
ef.announcing { karp2.check_evolution_on_level_up }
check("...but is again after the next seal", SAID.count { |m| m.include?("can't evolve into Gyarados") } == 1, SAID.inspect)
check("nothing is left queued after the message", ef.pending.empty?)

# after a battle (pbEvolutionCheck)
badges(5)
SAID.clear
karp3 = mk(:MAGIKARP, 25)
$player.party = [karp3]
$game_temp.party_levels_before_battle = [24]
pbEvolutionCheck
check("after a battle the level-up's held-back evolution is told", SAID.any? { |m| m.include?("Magikarp can't evolve into Gyarados") },
      SAID.inspect)

passed = RESULTS.count { |r| r[1] }
puts "\n#{passed}/#{RESULTS.size} passed"
exit(passed == RESULTS.size ? 0 : 1)
