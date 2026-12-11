#===============================================================================
# Prismfall Bosses - headless test of the Warden sigils (104_Boss_HardWardens.rb, 2026-12-11)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_warden_sigils.rb
# On Hard every Warden's ace is a 2-bar boss whose break does that Warden's own thing; Brann (locked) keeps the
# generic resolve; Standard and Casual are unchanged. Three gym fights are played through on Hard (the player's
# Mewtwo knocks out the team, then breaks the ace's bar) and the rest are checked as data.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

OUT = ENV["PRISM_OUT"]
FileUtils.mkdir_p(OUT) if OUT && !OUT.empty?
TRANSCRIPT = []
RESULTS = []
B = Prismfall::Bosses
S = Prismfall::Bosses::Sigils

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def section(title)
  RESULTS << [title, nil, ""]
  puts "", "== #{title}"
end

section("1. Every Warden has a sigil on Hard; Brann keeps the old resolve")
names = S::WARDENS.map { |w| w[1] }
check("16 Wardens with a sigil here, Brann (locked) and Dorian (his Matinee carries it) not among them",
      names.size == 16 && !names.include?("Brann") && !names.include?("Dorian"), names.inspect)
missing = S::WARDENS.reject { |_t, n, _l, _e| B.exists?(S.boss_id(n)) && B.trainer_rules["HARD_#{n.upcase}".to_sym] }
check("each sigil is a registered boss with a Hard rule", missing.empty?, missing.map { |w| w[1] }.inspect)
brann = B.trainer_rules[:HARD_BRANN]
check("Brann's rule is unchanged (WARDEN_ACE_2BAR, Hard, v0/v100)", brann && brann[:boss] == :WARDEN_ACE_2BAR && brann[:versions] == [0, 100], brann.inspect)
tr = Struct.new(:trainer_type, :name)
Prismfall.set_difficulty(:STANDARD)
std = S::WARDENS.select { |t, n, _l, _e| r = B.trainer_rules["HARD_#{n.upcase}".to_sym]; r[:condition].call(tr.new(t, n)) }
check("on Standard no sigil applies", std.empty?, std.map { |w| w[1] }.inspect)

section("2. Played through on Hard")
def mewtwo
  p = Pokemon.new(:MEWTWO, 100)
  p.moves = [:PSYSTRIKE, :THUNDERBOLT, :ICEBEAM, :SURF].map { |m| Pokemon::Move.new(m) }
  p.calc_stats
  p.instance_variable_set(:@totalhp, 60_000)
  p.instance_variable_set(:@hp, 60_000)
  p
end

def gym(type, name, move = :PSYSTRIKE, difficulty: :HARD, version: 0, &snap)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(difficulty)
  Prismfall.state.level_cap_override = 100 if Prismfall.state.respond_to?(:level_cap_override=)
  $player.party = [mewtwo]
  rows = []
  turns = 0
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| 0 }
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      next @battle.pbRegisterMove(idx, b.moves.index { |m| m && m.damagingMove? } || 0, false) if !@battle.pbOwnedByPlayer?(idx)
      foe = @battle.battlers[1]
      st = B.state_for(foe)
      rows << [st && st.bars_left, snap.call(@battle, foe, b)]
      turns += 1
      if turns > 30
        @battle.decision = 3
        next
      end
      b.moves.each { |m| m.pp = m.total_pp if m }
      # the move that hits this foe hardest (no immunities, no absorbing abilities)
      best = (0...b.moves.length).max_by do |i|
        m = b.moves[i]
        t = m.pbCalcType(b)
        tm = m.pbCalcTypeMod(t, b, foe)
        tm = 0 if (t == :ELECTRIC && foe.hasActiveAbility?([:STORMDRAIN, :LIGHTNINGROD, :VOLTABSORB, :MOTORDRIVE])) ||
                  (t == :WATER && foe.hasActiveAbility?([:STORMDRAIN, :WATERABSORB, :DRYSKIN]))
        tm
      end
      @battle.pbRegisterMove(idx, best, false)
    end
  end
  log = Harness.run_battle("#{name} v#{version} (#{difficulty})", :seed => 7, :setup => setup) do
    setBattleRule("canLose")
    TrainerBattle.start(type, name, version)
  end
  TRANSCRIPT << "" << log.text
  log.errors.each { |e| check("no engine error vs #{name}", false, "#{e[:class]}: #{e[:message]} #{e[:backtrace].first(3).join(' ')}") }
  broke = rows.index { |r| r[0] == 1 }
  [broke ? rows[broke] : nil, log, rows]
end

r, log, rows = gym(:LEADER_MARISOL, "Marisol", :THUNDERBOLT) { |bt, _f, _m| bt.pbWeather }
check("Marisol's ace: the tide turns - rain", r && [:Rain, :HeavyRain].include?(r[1]) && log.text.include?("tide turns"), rows.last(3).inspect)
r, log, rows = gym(:LEADER_BASTIAN, "Bastian") { |_bt, _f, me| me.pbOwnSide.effects[PBEffects::StealthRock] }
check("Bastian's ace: crystal shards - Stealth Rock on the player's side", r && r[1] == true && log.text.include?("crystal from the cavern roof"), rows.last(3).inspect)
r, log, rows = gym(:LEADER_SAHAR, "Sahar") { |bt, _f, _m| bt.pbWeather }
check("Sahar's ace: the dunes come up - a sandstorm", r && r[1] == :Sandstorm && log.text.include?("dunes up off the floor"), rows.last(3).inspect)

section("3. Standard: a Warden's last stand")
r, log, rows = gym(:LEADER_MARISOL, "Marisol", difficulty: :STANDARD) { |bt, _f, _m| bt.pbWeather }
check("Marisol on Standard: her last Pokemon gets her line, and the rain",
      log.text.include?("Union rule") && rows.last && [:Rain, :HeavyRain].include?(rows.last[1]), rows.last(2).inspect)
check("...and no second bar on Standard", rows.none? { |x| x[0] }, rows.last(2).inspect)
r, log, rows = gym(:LEADER_MARISOL, "Marisol") { |bt, _f, _m| bt.pbWeather }
check("Marisol on Hard: the sigil at the break, no last-stand line", !log.text.include?("Union rule") && log.text.include?("tide turns"), "")
r, log, rows = gym(:LEADER_BRANN, "Brann", difficulty: :STANDARD) { |bt, _f, _m| bt.pbWeather }
check("Brann (locked): no last stand on Standard", log.errors.empty? && !log.text.include?(Prismfall::Bosses::Sigils::LAST_STANDS.values.first), "")

section("4. Dorian's Matinee: the second act")
r, log, rows = gym(:LEADER_DORIAN, "Dorian", difficulty: :STANDARD) { |_bt, foe, _m| [foe.form, foe.moves.map(&:id), foe.stages[:SPEED]] }
br = rows.find { |x| x[0] == 1 }
check("Standard: Meloetta has two bars and dances Act Two as Pirouette Forme",
      br && rows.last[1][0] == 1 && br[1][1].include?(:LOWSWEEP) && log.text.include?("Act Two"), rows.last(3).inspect)
check("...with no Speed boost on Standard", br && br[1][2] == 0, br.inspect)
r, log, rows = gym(:LEADER_DORIAN, "Dorian") { |_bt, foe, _m| [foe.form, foe.moves.map(&:id), foe.stages[:SPEED]] }
br = rows.find { |x| x[0] == 1 }
check("Hard: Act Two plus Dorian's sigil (+1 Speed)", br && rows.last[1][0] == 1 && br[1][2] == 1 && log.text.include?("spotlight swings"), rows.last(3).inspect)

section("5. The Hollow's flickers")
r, log, rows = gym(:HOLLOW_THISTLE, "Thistle", difficulty: :STANDARD) { |bt, _f, _m| bt.respond_to?(:field_id) ? bt.field_id : nil }
check("Thistle at the pylon: her third Pokemon cuts the line and the Bleed comes through for a round",
      log.text.include?("slashes the pylon's feed line") && log.text.include?("SILKWOOD -> BLEED"), log.text[-300..].to_s)

fails = RESULTS.count { |x| x[1] == false }
total = RESULTS.count { |x| !x[1].nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
  File.write(File.join(OUT, "REPORT.md"), "# Warden sigils\n\n" +
             RESULTS.map { |n, ok, d| ok.nil? ? "\n## #{n}\n" : "- #{ok ? 'PASS' : 'FAIL'} #{n}#{d.empty? || ok ? '' : " (#{d})"}" }.join("\n") + "\n")
end
exit(fails == 0 ? 0 : 1)
