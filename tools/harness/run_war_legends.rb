#===============================================================================
# The two Chapter 19 war legends, AI against AI, counted (boss workstream; companion to run_glass_dunes.rb).
#   PRISM_RUN_DIR=<private run dir> PRISM_OUT=<out dir> ruby tools/harness/run_war_legends.rb
#   PRISM_SEEDS=12 (runs per cell)   PRISM_MODES=CASUAL,STANDARD,HARD   PRISM_BOSSES=RESHIRAM_GLASS_DUNES,KYOGRE_GLASS_DUNES
# Real Essentials v21.1 battle code + Prismfall Core / Field Effects / Bosses. Logic test only.
#
# Why it exists: the Flooded Dunes field was scrapped (2026-12-06) and both fights' first break now brings the sea
# in as WATER_SURFACE (Water x1.5, every Fire move halved against grounded targets, Ground moves fail) instead of
# the old field (Water x1.3, white fire exempt, Ground moves became mud). The earlier counts (design/BALANCE.md
# 9c: Reshiram 7 of 8, Kyogre 5 of 8) came from a runner that was never committed, so this one is run on both the
# old and the new code to say what the swap did: same parties, same seeds.
#
# The challenger: a well-built Lv 85 six a player could field in Ch19 (two parties, one per fight, each a general
# team with the obvious answers in it, not a counter-team), piloted by the v21 AI. One run = one seed.
# Prints a table; writes WAR_LEGENDS.md and war_legends.json to PRISM_OUT if it is set.
#===============================================================================
require "json"
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
load File.join(HARNESS_DIR, "probes.rb")

OUT   = ENV["PRISM_OUT"]
SEEDS = (ENV["PRISM_SEEDS"] || "12").to_i
MODES = (ENV["PRISM_MODES"] || "STANDARD,HARD").split(",").map { |m| m.strip.upcase.to_sym }
BOSSES = (ENV["PRISM_BOSSES"] || "RESHIRAM_GLASS_DUNES,KYOGRE_GLASS_DUNES").split(",").map { |b| b.strip.upcase.to_sym }
FileUtils.mkdir_p(OUT) if OUT

def six(list)
  list.map do |species, item, nature, evs, moves, ability|
    p = Harness::Probes.mk(species, 85, :moves => moves, :ability => ability, :item => item)
    p.nature = nature
    evs.each { |stat, v| p.ev[stat] = v }
    p.calc_stats
    p.heal
    p
  end
end

# vs Reshiram (Dragon / Fire, Turboblaze): Ground, Rock, Dragon and Water answers a Ch19 player has.
PARTY_RESHIRAM = lambda do
  six([[:GARCHOMP,  :YACHEBERRY, :JOLLY,   { :ATTACK => 252, :SPEED => 252 },          [:EARTHQUAKE, :DRAGONCLAW, :STONEEDGE, :SWORDSDANCE]],
       [:TYRANITAR, :LEFTOVERS,  :ADAMANT, { :HP => 252, :ATTACK => 252 },             [:STONEEDGE, :CRUNCH, :EARTHQUAKE, :DRAGONDANCE]],
       [:SWAMPERT,  :LEFTOVERS,  :RELAXED, { :HP => 252, :DEFENSE => 252 },            [:EARTHQUAKE, :SCALD, :ICEBEAM, :STEALTHROCK]],
       [:DRAGONITE, :LUMBERRY,   :ADAMANT, { :ATTACK => 252, :SPEED => 252 },          [:DRAGONCLAW, :EXTREMESPEED, :EARTHQUAKE, :DRAGONDANCE]],
       [:MILOTIC,   :LEFTOVERS,  :BOLD,    { :HP => 252, :DEFENSE => 252 },            [:SCALD, :ICEBEAM, :RECOVER, :DRAGONTAIL]],
       [:TOGEKISS,  :LEFTOVERS,  :CALM,    { :HP => 252, :SPECIAL_DEFENSE => 252 },    [:DAZZLINGGLEAM, :AIRSLASH, :ROOST, :THUNDERWAVE]]])
end
# vs Kyogre (Water, Drizzle): Electric, Grass and bulk.
PARTY_KYOGRE = lambda do
  six([[:MAGNEZONE, :LEFTOVERS,  :MODEST,  { :HP => 252, :SPECIAL_ATTACK => 252 },     [:THUNDERBOLT, :FLASHCANNON, :VOLTSWITCH, :THUNDERWAVE]],
       [:ROSERADE,  :BLACKSLUDGE, :TIMID,  { :SPECIAL_ATTACK => 252, :SPEED => 252 },  [:GIGADRAIN, :SLUDGEBOMB, :LEAFSTORM, :SLEEPPOWDER]],
       [:LUDICOLO,  :LEFTOVERS,  :MODEST,  { :HP => 252, :SPECIAL_ATTACK => 252 },     [:GIGADRAIN, :SCALD, :ICEBEAM, :LEECHSEED], :SWIFTSWIM],
       [:GARCHOMP,  :YACHEBERRY, :JOLLY,   { :ATTACK => 252, :SPEED => 252 },          [:EARTHQUAKE, :DRAGONCLAW, :STONEEDGE, :SWORDSDANCE]],
       [:DRAGONITE, :LUMBERRY,   :ADAMANT, { :ATTACK => 252, :SPEED => 252 },          [:DRAGONCLAW, :EXTREMESPEED, :THUNDERPUNCH, :DRAGONDANCE]],
       [:FERROTHORN, :LEFTOVERS, :RELAXED, { :HP => 252, :SPECIAL_DEFENSE => 252 },    [:POWERWHIP, :GYROBALL, :LEECHSEED, :PROTECT]]])
end
PARTIES = { :RESHIRAM_GLASS_DUNES => PARTY_RESHIRAM, :KYOGRE_GLASS_DUNES => PARTY_KYOGRE }

# PRISM_TWEAK="RESHIRAM_GLASS_DUNES.HARD.SPECIAL_ATTACK=1.3;KYOGRE_GLASS_DUNES.HARD.SPEED=1.1": try a stat multiplier
# without editing the boss file (re-registers the boss with that one number changed; printed, so a table says so).
ENV["PRISM_TWEAK"].to_s.split(";").each do |t|
  next if t.strip.empty?
  path, value = t.strip.split("=")
  id, mode, stat = path.split(".").map { |x| x.strip.upcase.to_sym }
  d = Prismfall::Bosses.get(id).dup
  sm = (d[:stat_mults] || {}).transform_values(&:dup)
  sm[mode] = (sm[mode] || {}).dup
  sm[mode][stat] = value.to_f
  d[:stat_mults] = sm
  d.delete(:id)
  Prismfall::Bosses.register(id, d)
  puts "TWEAK #{id} #{mode} #{stat} = #{value.to_f} -> stat_mults #{sm[mode].inspect}"
end

Harness.new_game_state
rows = []
BOSSES.each do |boss|
  MODES.each do |mode|
    wins = 0; turns = []; fields = Hash.new(0); errors = 0; left = []
    SEEDS.times do |i|
      Harness.new_game_state
      Prismfall::Difficulty.set(mode)
      $game_map = Harness::FakeMap.new(926)
      $player.badges = [true] * 18          # Ch19: the party obeys at Lv 85 (a new game's 0 badges made it loaf)
      $player.party = PARTIES[boss].call
      setup = nil
      if ENV["PRISM_AISCORES"] == "1"          # the boss's field score for each of its moves, before it chooses
        setup = lambda do |battle|
          ai = battle.instance_variable_get(:@battleAI)
          orig = ai.method(:pbDefaultChooseEnemyCommand)
          ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
            b = @battle.battlers[idx]
            if b && !b.fainted? && !@battle.pbOwnedByPlayer?(idx)
              parts = b.moves.compact.map do |m|
                type = m.pbCalcType(b)
                "#{m.name} #{format('%+d', FieldEffects::AIField.score_change(@battle, b, m, type))}"
              end
              Harness.log&.add("[AIField @ #{@battle.field_effect} st#{@battle.field_stage} weather #{@battle.pbWeather}] #{parts.join(', ')}", "  ")
            end
            orig.call(idx)
          end
        end
      end
      log = Harness.run_battle("#{boss} #{mode} seed #{i + 1}", :seed => 1000 + i + (ENV["PRISM_SEED_OFFSET"] || "0").to_i, :setup => setup) do
        Prismfall::Bosses.wild_battle(boss, :can_lose => true)
      end
      res = (Prismfall::Bosses.last_result || {})[:result]
      puts "    seed #{i + 1}: last_result=#{Prismfall::Bosses.last_result.inspect[0, 160]} outcome=#{log.outcome.inspect} turns=#{log.turns.inspect}" if ENV["PRISM_DEBUG"] == "1"
      won = (res == :turned_back)
      wins += 1 if won
      errors += 1 if !log.errors.empty?
      turns << (log.turns rescue 0).to_i
      left << $player.party.count { |p| !p.fainted? } if won
      seq = log.field_changes.map { |o, n, st| (o == n) ? "#{n} st#{st}" : n.to_s }.join(" > ")
      fields[seq] += 1
      File.write(File.join(OUT, "#{boss.to_s.downcase}_#{mode.to_s.downcase}_#{i + 1}.txt"), log.text) if OUT && (ENV["PRISM_LOGS"] == "1" || !log.errors.empty?)
    end
    avg = turns.empty? ? 0 : (turns.sum.to_f / turns.length).round(1)
    row = { :boss => boss, :mode => mode, :wins => wins, :runs => SEEDS, :avg_turns => avg, :errors => errors,
            :avg_left_when_won => (left.empty? ? nil : (left.sum.to_f / left.length).round(1)),
            :fields => fields.sort_by { |_k, v| -v }.first(4).to_h }
    rows << row
    puts format("%-22s %-9s player wins %2d / %-2d  avg turns %5.1f  left when won %-4s errors %d", boss, mode, wins, SEEDS, avg,
                row[:avg_left_when_won].inspect, errors)
    row[:fields].each { |k, v| puts "    #{v}x  #{k}" }
  end
end
if OUT
  File.write(File.join(OUT, "war_legends.json"), JSON.pretty_generate(rows))
  md = ["# The Ch19 war legends: AI challenger (Lv 85 six) against each boss", "",
        "| Boss | Mode | Player wins | Avg turns | Left when won | Errors |", "|---|---|---|---|---|---|"]
  rows.each { |r| md << "| `#{r[:boss]}` | #{r[:mode]} | #{r[:wins]} / #{r[:runs]} | #{r[:avg_turns]} | #{r[:avg_left_when_won].inspect} | #{r[:errors]} |" }
  File.write(File.join(OUT, "WAR_LEGENDS.md"), md.join("\n") + "\n")
end
puts "errors: #{rows.sum { |r| r[:errors] }}"
