#===============================================================================
# Prismfall Bosses - the boss wave's checks (127_Boss_Wave.rb, tools/content/plan_bosses.rb; Claude, 2026-12-21)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_boss_wave.rb
#
# Every new boss encounter of the wave, as data and in a real battle:
#   data     a real, non-legendary species at a stage it can be at its level (by evolving, or met wild there); every move
#            learnable by it (level-up by then; from Act II also TM / tutor / egg); one bar on Casual, two (a shield) on Standard and Hard,
#            Act I's too (a lone boss Pokemon may have a shield there); not catchable
#   battle   started as an event starts it (Prismfall::Bosses.wild_battle) on Standard; a Lv 100 Mewtwo that can't be
#            knocked out attacks it: no engine error, and its shield breaks and the break does its thing
#   dress    Gemini's names and lines (Prismfall::Bosses.dress) take text only
#   placed   how many are on a built map yet (Gemini places them, design/BOSS_WAVE.md): reported, not failed
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
Harness.new_game_state
$prismfall = Prismfall::SaveState.new if !$prismfall
B = Prismfall::Bosses
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok, detail]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

ids = B.ids.select { |i| i.to_s.start_with?("WAVE_C") }.sort
check("the wave is registered (#{ids.size} bosses)", ids.size >= 40, ids.size.to_s)

# species met wild at a level (the game's own tables): one met wild there is a stage it can be at
wild_at = Hash.new { |h, k| h[k] = 999 }
File.readlines(File.expand_path("../../pbs/encounters.txt", __dir__)).each do |l|
  wild_at[$1.to_sym] = [wild_at[$1.to_sym], $2.to_i].min if l =~ /^\s*\d+,\s*([A-Z0-9_]+),(\d+)/
end

bad = []
ids.each do |id|
  d = B.get(id)
  ch = id.to_s[/WAVE_C(\d+)/, 1].to_i
  sp = GameData::Species.get_species_form(d[:species], d[:form].to_i)
  bad << "#{id}: legendary" if (sp.flags & %w[Legendary Mythical UltraBeast Paradox]).any?
  learn = sp.moves.select { |l, _m| l <= d[:level] }.map { |_l, m| m }
  learn = (learn + sp.tutor_moves + sp.egg_moves + (GameData::Species.get(sp.get_baby_species).egg_moves rescue [])).uniq if ch >= 5   # Act I: level-up moves only
  (d[:moves] - learn).each { |m| bad << "#{id}: can't learn #{m}" }
  # a stage it can be at its level: no level evolution above it into this species
  prev = GameData::Species.keys.find do |k|
    o = GameData::Species.get(k) rescue nil
    o && o.form == 0 && (o.get_evolutions(true) rescue []).any? { |e| e[0] == d[:species] && e[2].is_a?(Integer) && e[2] > d[:level] && e[1].to_s.start_with?("Level") }
  end
  # One boss is under its evolution on purpose: the Sun-Loom Volcarona of Gossamer Wood (Chapter 2), a named set piece that
  # is driven off and can never be caught or joined. It used to pass because a Lv 29 Volcarona stood in a wild table that
  # never ran ([524,1]); that slot is a Larvesta now (validate_encounters), so the exception is said here (REVIEW 54).
  set_piece = { :WAVE_C02_VOLCARONA => 27 }
  bad << "#{id}: a set piece must stay uncatchable at its listed level" if set_piece[id] && (d[:catch] != false || d[:level] != set_piece[id] || d[:joins])
  bad << "#{id}: Lv #{d[:level]} is below its evolution (from #{prev})" if prev && wild_at[d[:species]] > d[:level] + 2 && !set_piece[id]
  want = { :CASUAL => 1, :STANDARD => 2, :HARD => 2 }
  bad << "#{id}: bars #{d[:bars].inspect}" if d[:bars] != want
  bad << "#{id}: catchable" if d[:catch] != false
end
check("every boss: a real stage at its level, learnable moves, its bars, not catchable", bad.empty?, bad.first(6).join(" | "))

def mewtwo
  p = Pokemon.new(:MEWTWO, 100)
  p.moves = [:PSYSTRIKE, :THUNDERBOLT, :ICEBEAM, :FLAMETHROWER].map { |m| Pokemon::Move.new(m) }
  p.define_singleton_method(:calc_stats) { super(); @totalhp = 60_000 }
  p.calc_stats
  p.heal
  p
end

fails = []
breaks = 0
later = 0
nobreak = []
ids.each do |id|
  ch = id.to_s[/WAVE_C(\d+)/, 1].to_i
  Prismfall.set_difficulty(:STANDARD)
  Prismfall.state.level_cap_override = 100 if Prismfall.state.respond_to?(:level_cap_override=)
  $player.party = [mewtwo]
  $player.badges = Array.new(18) { |i| i < [ch - 1, 18].min }
  turns = 0
  setup = lambda do |battle|
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      next super(idx) if !@battle.pbOwnedByPlayer?(idx)
      turns += 1
      (@battle.decision = 3; next) if turns > 30
      b = @battle.battlers[idx]
      foe = @battle.battlers[1]
      b.moves.each { |m| m.pp = m.total_pp if m }
      best = (0...b.moves.length).max_by { |i| m = b.moves[i]; m.pbCalcTypeMod(m.pbCalcType(b), b, foe) }
      @battle.pbRegisterMove(idx, best, false)
    end
  end
  log = Harness.run_battle("wave #{id}", :seed => 5, :setup => setup) { B.wild_battle(id, :can_lose => true) }
  fails << "#{id}: #{log.errors.first[:message]}" if !log.errors.empty?
  fails << "#{id}: no battle" if log.outcome.nil?
  later += 1
  if log.text.include?("shrugs off the blow") then breaks += 1 else nobreak << id end
end
check("every boss fights through the real battle code with no engine error (#{ids.size})", fails.empty?, fails.first(4).join(" | "))
check("every boss's shield breaks on Standard, with its break (#{breaks}/#{later})", breaks == later, "no break: #{nobreak.join(', ')}")

# Gemini's names and lines go on with dress (text only); anything else is refused
d0 = B.get(ids.first).dup
B.dress(ids.first, :nickname => "Test", :intro => ["A test line."], :break_message => "{1} reels!")
dd = B.get(ids.first)
refused = (B.dress(ids.first, :level => 99) rescue :refused)
check("dress puts text on a wave boss and refuses anything else",
      dd[:nickname] == "Test" && dd[:break_message] == "{1} reels!" && dd[:moves] == d0[:moves] && refused == :refused)
B.register(ids.first, d0.reject { |k, _v| k == :id })

# placed on a built map yet (reported only: Gemini's to place)
placed = []
Dir[File.expand_path("../../maps_out/Data/Map[0-9][0-9][0-9].rxdata", __dir__)].each do |f|
  m = (Marshal.load(File.binread(f)) rescue nil) or next
  iv = lambda { |o, k| o.instance_variable_get(k) }
  (iv.call(m, :@events) || {}).each_value do |ev|
    (iv.call(ev, :@pages) || []).each do |pg|
      (iv.call(pg, :@list) || []).each do |c|
        next if ![355, 655, 111].include?(iv.call(c, :@code))
        txt = (iv.call(c, :@parameters) || []).find { |x| x.is_a?(String) }.to_s
        placed += txt.scan(/wild_battle\(:(WAVE_C\w+)/).flatten
      end
    end
  end
end
placed.uniq!
puts "INFO  placed on a built map: #{placed.size} of #{ids.size}#{placed.empty? ? ' (Gemini places them: design/BOSS_WAVE.md)' : ''}"

failed = RESULTS.count { |_n, ok, _d| !ok }
puts "#{RESULTS.size - failed}/#{RESULTS.size} boss-wave checks passed#{failed > 0 ? " (#{failed} failed)" : ''}"
exit(failed == 0 ? 0 : 1)
