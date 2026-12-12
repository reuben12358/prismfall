#===============================================================================
# Prismfall Trials - headless test of Bob of Lantern Isle (019_Trials_Bob.rb, [SAILOR,Bob], story_bob.py)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_bob.rb
# His crew and their names on every difficulty, the fight on the Underwater field through the real engine, his
# stock, his quest and its payout, and Bob standing on Lantern Isle in the built game.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

CREW = [[:STARMIE, "Patrick"], [:GRAPPLOCT, "Squidward"], [:GREEDENT, "Sandy"], [:JELLICENT, "Jellyfish"],
        [:MAGCARGO, "Gary"], [:KINGLER, "Mr. Krabs"]]
Harness.new_game_state
$prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
Prismfall.set_difficulty(:STANDARD)
[0, 100, 200].each do |v|
  tr = pbLoadTrainer(:SAILOR, "Bob", v) rescue nil
  got = tr ? tr.party.map { |p| [p.species, p.name] } : nil
  check("Bob's crew v#{v}: #{got && got.map(&:last).join(', ')}", got == CREW, got.inspect)
  jelly = tr && tr.party.find { |p| p.species == :JELLICENT }
  check("  Jellyfish is female (v#{v})", jelly && jelly.female?, jelly && jelly.gender.inspect)
end

me = Pokemon.new(:MEWTWO, 60)
me.moves = [:PSYSTRIKE, :THUNDERBOLT].map { |m| Pokemon::Move.new(m) }
me.calc_stats
me.instance_variable_set(:@totalhp, 60_000); me.instance_variable_set(:@hp, 60_000)
$player.party = [me]
field = nil
gary = nil
setup = lambda do |battle|
  battle.define_singleton_method(:pbRandom) { |x| 0 }
  n = 0
  battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
    field ||= FieldEffects.current(@battle) if defined?(FieldEffects)
    g = @battle.battlers[1]
    gary ||= [g.pbTypes.dup, g.effects[PBEffects::AquaRing]] if g && !g.fainted? && g.species == :MAGCARGO
    next @battle.pbRegisterMove(idx, 0, false) if !@battle.pbOwnedByPlayer?(idx)
    n += 1
    if n > 40
      @battle.decision = 3
      next
    end
    @battle.pbRegisterMove(idx, 1, false)   # Thunderbolt: x1.5 and never misses underwater
  end
end
won = nil
log = Harness.run_battle("Bob", :seed => 7, :setup => setup) do
  setBattleRule("field", :UNDERWATER)
  setBattleRule("canLose")
  won = TrainerBattle.start(:SAILOR, "Bob")
end
check("the fight is on the Underwater field", field == :UNDERWATER, field.inspect)
check("the fight runs to the end with no engine error", log.errors.empty? && won == true,
      (log.errors.map { |e| e[:message] } + [won.inspect]).join("; "))
check("Gary's Elemental Seed takes him into the deep: pure Water, Aqua Ring", gary && gary[0] == [:WATER] && gary[1], gary.inspect)
check("Bob's line when you win: \"Order up... for YOU\"", log.text.include?("Order up"), "")

missing = Prismfall::Bob::STOCK.reject { |i| GameData::Item.exists?(i) && GameData::Item.get(i).price > 0 }
check("his stock: #{Prismfall::Bob::STOCK.map { |i| GameData::Item.get(i).name rescue i }.join(', ')}", missing.empty?, missing.inspect)
q = Prismfall::Trials.get(:SQ_BOB)
check("his quest exists (off the boards)", q && q[:board] == false && q[:map] == 658)
Prismfall::Trials.start(:SQ_BOB, false)
before = $bag.quantity(:PRISMSCALE)
Prismfall::Trials.complete(:SQ_BOB, nil, false)
check("beating him completes it, and the first Prism Scale is on the house",
      Prismfall::Trials.done?(:SQ_BOB) && $bag.quantity(:PRISMSCALE) == before + 1)
map = File.join(File.expand_path("../..", __dir__), "maps_out", "Data", "Map658.rxdata")
check("Bob stands on Lantern Isle in the built game", File.exist?(map) && File.binread(map).include?("Prismfall::Bob.talk"))

fails = RESULTS.count { |x| !x[1] }
puts "", "#{RESULTS.size - fails}/#{RESULTS.size} checks passed"
exit(fails == 0 ? 0 : 1)
