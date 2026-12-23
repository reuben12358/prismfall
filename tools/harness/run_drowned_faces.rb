#===============================================================================
# Prismfall Bosses - headless test of the Zoroark under the Drowned Cathedral (137_Boss_DrownedFaces.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_drowned_faces.rb
# It has Roman's ace's face on before anyone sees it; it is Dark under every face; a hit takes the face off; each bar is
# the next of the four; one round bare and it finds another; the last bar is its own; and it can be beaten.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
$fails = []
def check(name, ok, detail = "")
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end

DF = Prismfall::DrownedFaces

def fresh(mode)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(mode)
  $player.badges = Array.new(18) { true }
  Prismfall::Reboot.act1 = true
  $game_variables[102] = 16
  Prismfall.start_ruin_route(true)
end

def mon(species, moves, hp)
  p = Pokemon.new(species, 95)
  p.moves = moves.map { |m| Pokemon::Move.new(m) }
  p.calc_stats
  p.instance_variable_set(:@totalhp, hp)
  p.instance_variable_set(:@hp, hp)
  p
end

# `play`: the player's move index each round; `see`: what the boss looks like at the start of each round
def fight(rounds, see, &play)
  boss = lambda do |battle|
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      if @battle.pbOwnedByPlayer?(idx)
        if @battle.turnCount >= rounds then @battle.decision = 3; next; end
        b = @battle.battlers[1]
        st = Prismfall::Bosses.state_for(b)
        see << { :name => b.name, :shown => b.displaySpecies, :types => b.pbTypes(true), :bars => st.bars_left, :moves => b.moves.map(&:id), :hp => b.hp }
        @battle.pbRegisterMove(idx, play.call(b, @battle.turnCount), false)
      else
        @battle.pbRegisterMove(idx, 3, false)
      end
    end
  end
  return Harness.run_battle("drowned", :seed => 5, :setup => boss) { Prismfall::Bosses.wild_battle(:ZOROARK_CATHEDRAL, can_lose: true) }
end

puts "== whose faces"
fresh(:STANDARD)
who = DF.faces.map { |n, pk| [n, pk.species] }
check("the four on the steps, in the order they fell, each with their best", who.map(&:first) == %w[Roman Tessa Reid Mila] && who.map(&:last).uniq.length == 4, who.inspect)
check("each has a move of its own to lend", DF.faces.all? { |_n, pk| DF.borrowed(pk) }, DF.faces.map { |_n, pk| DF.borrowed(pk) }.inspect)

puts "== the fight, Standard"
$player.party = [mon(:MEWTWO, [:SPLASH, :DAZZLINGGLEAM], 60_000), mon(:BLISSEY, [:SPLASH], 60_000)]
see = []
# hit it once at round 1 (the face comes off), leave it alone for two rounds, then a bar a round
log = fight(12, see) { |b, r| b.hp = 1 if r >= 4; (r == 1 || r >= 4) ? 1 : 0 }
err = log.errors.map { |e| e[:message] }.join("; ")[0, 300]
faces = who.map(&:last)
check("it comes up as #{faces[0]}, not as itself", see[0] && see[0][:shown] == faces[0] && !log.text[/\A.*?Turn 1/m].to_s.include?("Zoroark"), [see[0], log.text[0, 700]].inspect)
check("and says whose, and where they really are", log.text.include?("Roman is still outside, on the steps"))
check("it is Dark under all of them", see.all? { |s| s[:types] == [:DARK] }, see.map { |s| s[:types] }.inspect)
check("a hit takes the face off", see[2] && see[2][:shown] == :ZOROARK && log.text.include?("illusion wore off"), see[2].inspect)
check("one round bare and it has found another", see[3] && see[3][:shown] != :ZOROARK && see[3][:bars] == see[0][:bars], see[2..3].inspect)
after = see.reject { |s| [1, 5].include?(s[:bars]) }.uniq { |s| s[:bars] }
check("each bar is the next of the four", after.map { |s| s[:shown] } == faces[1..3], after.map { |s| [s[:bars], s[:shown]] }.inspect)
check("with one of that partner's own moves", after.each_with_index.all? { |s, i| s[:moves][3] == DF.borrowed(DF.faces[i + 1][1]) }, after.map { |s| s[:moves] }.inspect)
last = see.find { |s| s[:bars] == 1 }
puts log.text[/--- Turn 5 ---.*?--- Turn 8 ---/m] if ENV["LOUD"]
check("the last bar has no face, and doesn't get one", last && last[:shown] == :ZOROARK && last[:moves].include?(:FOCUSBLAST) && log.text.include?("run out of faces"), last.inspect)
check("and it goes under", log.text.include?("Nothing comes up after it but the Plate") && err.empty?, [Prismfall::Bosses.last_result, err, log.text[-500, 500]].inspect)

puts "== the same answer twice"
fresh(:STANDARD)
$player.party = [mon(:MEWTWO, [:SPLASH, :DAZZLINGGLEAM, :AURASPHERE], 60_000), mon(:BLISSEY, [:SPLASH], 60_000)]
see = []
# break the first bar with Fairy, then hit the next once with Fairy and once with Fighting
log = fight(5, see) do |b, r|
  b.hp = 1 if r == 0
  b.hp = b.totalhp if r >= 1
  b.effects[PBEffects::Illusion] = nil
  [1, 1, 2, 1, 1][r] || 0
end
hits = log.text.scan(/HP \?\?\? \(foe\): (\d+) -> (\d+) \/ (\d+)/).map { |a, z, _t| a.to_i - z.to_i }.select { |d| d > 0 }
check("it says so when a bar breaks", log.text.include?("It won't fall for Fairy twice."), log.text[-600, 600])
check("and Fairy does about half of what Fighting does to the next bar", hits.length >= 2 && (hits[0].to_f / hits[1]).between?(0.3, 0.8), hits.inspect)     # the dark moon lifts Dazzling Gleam by about 1.4
fresh(:CASUAL)
$player.party = [mon(:MEWTWO, [:SPLASH, :DAZZLINGGLEAM], 60_000), mon(:BLISSEY, [:SPLASH], 60_000)]
log = fight(3, []) { |b, _r| b.hp = 1; 1 }
check("not on Casual", !log.text.include?("twice"))

puts "== the rest"
%i[CASUAL HARD].each do |mode|
  fresh(mode)
  $player.party = [mon(:MEWTWO, [:SPLASH, :DAZZLINGGLEAM], 60_000), mon(:BLISSEY, [:SPLASH], 60_000)]
  see = []
  log = fight(8, see) { |b, _r| b.hp = 1; 1 }
  check("#{mode}: #{see[0] && see[0][:bars]} bars, and it can be beaten", log.errors.empty? && log.text.include?("Nothing comes up after it"), log.errors.map { |e| e[:message] }.join[0, 300])
end
check("losing to it is a game over of its own", Prismfall::FatalFights::BOSSES[:ZOROARK_CATHEDRAL] == :GO_RB_WATER_CLOSES && Prismfall::FatalFights::GAME_OVERS[:GO_RB_WATER_CLOSES])
puts $fails.empty? ? "ALL PASSED" : "#{$fails.length} FAILED: #{$fails.join(' | ')}"
exit($fails.empty? ? 0 : 1)
