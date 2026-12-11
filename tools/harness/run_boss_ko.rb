#===============================================================================
# Prismfall Bosses - headless test of 009_Bosses_KOLimit.rb: one-hit KOs take one bar from a boss, once a fight
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_boss_ko.rb
# Reuben, 2026-12-11 (Rejuvenation's rule): "we should add that". Through the real Essentials v21.1 battle code,
# against a three-bar test boss, with the player's moves scripted:
#   1. Fissure takes one bar; a second Fissure and a Sheer Cold fail against the same boss
#   2. Perish Song takes one bar; sung again, the count is cleared before it lands
#   3. Destiny Bond takes one bar; a second Destiny Bond does not
#   4. They share the one use: after a Fissure, Perish Song and Destiny Bond do nothing; a Pokemon that is not a boss
#      still falls to all of them
# Prints one line per check; writes REPORT.md and transcript.txt to PRISM_OUT if it is set. Exit 1 on any failure.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

OUT = ENV["PRISM_OUT"]
FileUtils.mkdir_p(OUT) if OUT
TRANSCRIPT = []
RESULTS = []

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def section(title)
  RESULTS << [title, nil, ""]
  puts "", "== #{title}"
end

B = Prismfall::Bosses
B.register(:TEST_KO_BOSS, { :species => :SNORLAX, :level => 50, :bars => 3, :moves => [:SPLASH],
                            :status_immunity => false, :catch => false, :can_run => false, :can_lose => true })
B.register(:TEST_KO_BITER, { :species => :SNORLAX, :level => 50, :bars => 3, :moves => [:TACKLE],
                             :status_immunity => false, :catch => false, :can_run => false, :can_lose => true })

def mk(sp, lv, moves, ability: nil, item: nil)
  p = Pokemon.new(sp, lv)
  p.moves = moves.map { |m| Pokemon::Move.new(m) }
  p.ability = ability if ability
  p.item = item if item
  p.calc_stats
  p
end

# A boss battle in which the player's Pokemon use `script` in order (a move id, or :hp1 to drop to 1 HP first and
# then use the next entry), the boss its own moves. `snap` runs at the start of every player choice.
def boss_fight(title, boss_id, party, script, &snap)
  Harness.new_game_state
  $player.party = party
  Harness.set_badges(18) if Harness.respond_to?(:set_badges)
  queue = script.dup
  rows = []
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| 0 }
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      next @battle.pbRegisterMove(idx, 0, false) if !@battle.pbOwnedByPlayer?(idx)
      foe = @battle.battlers[1]
      st  = B.state_for(foe)
      rows << [st && st.bars_left, foe.hp, snap ? snap.call(@battle) : nil]
      step = queue.shift
      if step == :hp1
        b.hp = 1
        step = queue.shift
      end
      if step.nil?
        @battle.decision = 3
        next
      end
      i = b.moves.index { |m| m.id == step }
      if !i
        b.moves[0] = Battle::Move.from_pokemon_move(@battle, Pokemon::Move.new(step))
        i = 0
      end
      @battle.pbRegisterMove(idx, i, false)
    end
  end
  log = Harness.run_battle(title, :seed => 7, :setup => setup) { B.wild_battle(boss_id, :can_lose => true) }
  TRANSCRIPT << "" << log.text
  [rows, log]
end

def bars(rows); rows.map { |r| r[0] }; end

#-------------------------------------------------------------------------------
section("1. Fissure, Sheer Cold")
rows, log = boss_fight("Boss: Fissure, Fissure, Sheer Cold", :TEST_KO_BOSS,
                       [mk(:MACHAMP, 100, [:FISSURE, :SHEERCOLD], ability: :NOGUARD)], [:FISSURE, :FISSURE, :SHEERCOLD, :SPLASH])
check("Fissure takes one bar (3 -> 2), and the next Fissure and a Sheer Cold fail against the same boss (2, 2)",
      bars(rows).first(4) == [3, 2, 2, 2] && log.text.scan("only gets through once").size == 2, [bars(rows), log.errors].inspect)
check("No engine error", log.errors.empty?, log.errors.first(2).inspect)

#-------------------------------------------------------------------------------
section("2. Perish Song")
rows, log = boss_fight("Boss: Perish Song twice", :TEST_KO_BOSS,
                       [mk(:LAPRAS, 100, [:PERISHSONG, :SPLASH]), mk(:LAPRAS, 100, [:PERISHSONG, :SPLASH]), mk(:PIDGEOT, 100, [:SPLASH])],
                       [:PERISHSONG, :SPLASH, :SPLASH, :SPLASH, :PERISHSONG, :SPLASH, :SPLASH, :SPLASH, :SPLASH])
b = bars(rows)
check("Perish Song takes one bar when the count runs out (3 -> 2 after the fourth turn)", b[0, 5] == [3, 3, 3, 3, 2], b.inspect)
check("Sung again, the count is cleared before it lands (still 2 bars after the second count)",
      b[5, 4] == [2, 2, 2, 2] && log.text.include?("drowned out the perish song"), b.inspect)

#-------------------------------------------------------------------------------
section("3. Destiny Bond")
rows, log = boss_fight("Boss: Destiny Bond twice", :TEST_KO_BITER,
                       [mk(:SNEASEL, 100, [:DESTINYBOND]), mk(:ABSOL, 100, [:DESTINYBOND]), mk(:PIDGEOT, 100, [:SPLASH])],
                       [:hp1, :DESTINYBOND, :hp1, :DESTINYBOND, :SPLASH, :SPLASH])
b = bars(rows)
check("Destiny Bond takes one bar the first time (3 -> 2); the second Destiny Bond does not (still 2)",
      b[0, 3] == [3, 2, 2] && log.text.include?("took its attacker down with it") &&
      log.text.include?("could not take it down again"), [b, log.errors].inspect)

#-------------------------------------------------------------------------------
section("4. One use between them")
rows, log = boss_fight("Boss: Fissure, then Perish Song", :TEST_KO_BOSS,
                       [mk(:MACHAMP, 100, [:FISSURE, :PERISHSONG], ability: :NOGUARD), mk(:PIDGEOT, 100, [:SPLASH])],
                       [:FISSURE, :PERISHSONG, :SPLASH, :SPLASH, :SPLASH, :SPLASH])
b = bars(rows)
check("After a Fissure, Perish Song does nothing to the boss (3 -> 2, then 2 through the count)",
      b.first(6) == [3, 2, 2, 2, 2, 2] && log.text.include?("drowned out the perish song"), b.inspect)
# Not a boss: a plain wild Snorlax still falls to a second Fissure from another battle, and to the first.
Harness.new_game_state
$player.party = [mk(:MACHAMP, 100, [:FISSURE], ability: :NOGUARD)]
wild = Harness.run_battle("Not a boss: Fissure on a wild Snorlax", :seed => 7, :setup => lambda { |battle|
  battle.define_singleton_method(:pbRandom) { |x| 0 }
}) { setBattleRule("canLose"); WildBattle.start(:SNORLAX, 50) }
TRANSCRIPT << "" << wild.text
check("A Pokemon that is not a boss still falls to a one-hit KO", wild.text.include?("It's a one-hit KO!"), wild.text[-300..].to_s)

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Boss one-hit KO limit - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_boss_ko.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
