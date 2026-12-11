#===============================================================================
# Prismfall Trials - headless test of the optional bosses' signature moments (017_Trials_BossMoments.rb and the
# :breaks of the eight event bosses)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_boss_moments.rb
# Reuben, 2026-12-11: "look for necessary boss fights and optional boss fights and find ways to creatively buff
# them". Each event boss is started the way EventMons.boss_battle starts it; the player's Mewtwo breaks a bar and
# the test looks at what the break did.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

OUT = ENV["PRISM_OUT"]
FileUtils.mkdir_p(OUT) if OUT && !OUT.empty?
TRANSCRIPT = []
RESULTS = []
B  = Prismfall::Bosses
EM = Prismfall::EventMons

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def section(title)
  RESULTS << [title, nil, ""]
  puts "", "== #{title}"
end

def mewtwo
  p = Pokemon.new(:MEWTWO, 100)
  p.moves = [:PSYSTRIKE, :THUNDERBOLT, :SURF, :SPLASH].map { |m| Pokemon::Move.new(m) }
  p.calc_stats
  p.instance_variable_set(:@totalhp, 60_000)   # it only has to survive long enough to break the bars
  p.instance_variable_set(:@hp, 60_000)
  p
end

# Start event boss `id` as EventMons.boss_battle does; the player uses `script` (one move a turn).
# Returns [rows, log]; a row is taken at each player choice: [bars left, what `snap` returns].
def event_boss(id, script, difficulty: :STANDARD, &snap)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(difficulty) if Prismfall.respond_to?(:set_difficulty)
  $player.party = [mewtwo]
  d = EM.get(id)
  bid = "EVENT_TEST_#{id}_#{difficulty}".to_sym
  B.register(bid, d[:boss].merge(:species => d[:species], :level => d[:level], :field => d[:field], :can_lose => true))
  queue = script.dup
  rows = []
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| 0 }
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      # the boss always attacks (its first damaging move), so a protecting move can't stall the test
      next @battle.pbRegisterMove(idx, b.moves.index { |m| m && m.damagingMove? } || 0, false) if !@battle.pbOwnedByPlayer?(idx)
      st = B.state_for(@battle.battlers[1])
      rows << [st && st.bars_left, snap ? snap.call(@battle, @battle.battlers[1], b) : nil]
      step = queue.shift
      if step.nil?
        @battle.decision = 3
        next
      end
      b.moves.each { |m| m.pp = m.total_pp if m }
      @battle.pbRegisterMove(idx, b.moves.index { |m| m.id == step } || 0, false)
    end
  end
  log = Harness.run_battle("#{id} (#{difficulty})", :seed => 7, :setup => setup) do
    pkmn = B.create_pokemon(bid)
    EM.apply_mon_overrides(pkmn, d) if EM.respond_to?(:apply_mon_overrides)
    B.start_wild(pkmn, bid, :can_lose => true)
  end
  TRANSCRIPT << "" << log.text
  log.errors.each { |e| check("no engine error in #{id}", false, "#{e[:class]}: #{e[:message]} #{e[:backtrace].first(3).join(' ')}") }
  [rows, log]
end

# the first row after the first break
def after_break(rows, n = 1)
  start = rows[0] && rows[0][0]
  rows.find { |r| start && r[0] && r[0] <= start - n }
end

section("Optional bosses: what their bars do when they break")

rows, log = event_boss(:EL_SANDYGAST, [:SURF, :SPLASH]) { |bt, _f, _m| bt.pbWeather }
r = after_break(rows)
check("Crown (Sandygast): the dunes lift - a sandstorm", r && r[1] == :Sandstorm && log.text.include?("dunes lift"), rows.inspect)

rows, log = event_boss(:EL_SPIDOPS, [:PSYSTRIKE, :SPLASH]) { |_bt, _f, me| me.pbOwnSide.effects[PBEffects::StickyWeb] }
r = after_break(rows)
check("Silkthief (Spidops): strings a Sticky Web under the player", r && r[1] == true && log.text.include?("stolen silk across the path"), rows.inspect)

rows, log = event_boss(:AS_LITLEO, [:SURF, :SPLASH]) { |_bt, foe, _m| [foe.item_id, foe.moves.map(&:id)] }
r = after_break(rows)
check("Cinderpaw (Litleo): catches a Charcoal and learns Flame Charge",
      r && r[1][0] == :CHARCOAL && r[1][1].include?(:FLAMECHARGE) && log.text.include?("tosses Cinderpaw"), rows.inspect)

rows, log = event_boss(:IS_BOMBIRDIER, [:THUNDERBOLT, :SPLASH]) { |_bt, _f, me| me.pbOwnSide.effects[PBEffects::StealthRock] }
r = after_break(rows)
check("Postmaster (Bombirdier): drops its payload - Stealth Rock on the player's side", r && r[1] == true && log.text.include?("payload fall"), rows.inspect)

rows, log = event_boss(:EL_OLD_PINCER, [:PSYSTRIKE, :SPLASH]) { |_bt, _f, me| me.stages[:SPEED] }
r = after_break(rows)
check("Old Pincer (Pinsir): sticky sap - the player's Speed falls a stage", r && rows[0] && r[1] < rows[0][1] && log.text.include?("sap rains"), rows.inspect)

rows, log = event_boss(:AS_OLD_CINDER, [:SURF, :SPLASH]) { |bt, _f, _m| bt.pbWeather }
r = after_break(rows)
check("Old Cinder (Charizard): calls the sun over the roost", r && r[1] == :Sun && log.text.include?("burns white"), rows.inspect)
rows, log = event_boss(:AS_OLD_CINDER, [:SURF, :SURF, :SPLASH], difficulty: :HARD) { |_bt, foe, _m| foe.stages[:SPEED] }
r = after_break(rows, 2)
check("Old Cinder on Hard (3 bars): the second break makes it faster", r && r[1] == 1 && log.text.include?("burning faster"), rows.inspect)

rows, log = event_boss(:IS_CAUSEWAY_MATRIARCH, [:PSYSTRIKE, :PSYSTRIKE, :SPLASH]) { |_bt, foe, _m| foe.ability_id }
r = after_break(rows, 2)
check("The Matriarch (Kangaskhan): her young climbs into her pouch - Parental Bond on the last bar",
      r && r[1] == :PARENTALBOND && log.text.include?("into her pouch"), rows.inspect)

rows, log = event_boss(:AS_BOSS_HAXORUS, [:PSYSTRIKE, :PSYSTRIKE, :SPLASH]) { |_bt, foe, _m| foe.effects[PBEffects::FocusEnergy] }
r = after_break(rows)
check("Legate Kosk's Haxorus: the legion beats its shields - Focus Energy", r && r[1] == 2 && log.text.include?("killing edge"), rows.inspect)

rows, log = event_boss(:EL_SPIDOPS, [:PSYSTRIKE, :SPLASH], difficulty: :CASUAL) { |_bt, _f, me| me.pbOwnSide.effects[PBEffects::StickyWeb] }
check("Casual: one bar, so no break and no moment", rows.all? { |x| x[1] != true } && !log.text.include?("across the path"), rows.inspect)

fails = RESULTS.count { |x| x[1] == false }
total = RESULTS.count { |x| !x[1].nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
  File.write(File.join(OUT, "REPORT.md"), "# Optional boss moments\n\n" +
             RESULTS.map { |n, ok, d| ok.nil? ? "\n## #{n}\n" : "- #{ok ? 'PASS' : 'FAIL'} #{n}#{d.empty? || ok ? '' : " (#{d})"}" }.join("\n") + "\n")
end
exit(fails == 0 ? 0 : 1)
