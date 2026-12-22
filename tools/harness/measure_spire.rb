#===============================================================================
# Prismfall - how far a player gets in the Concordance Spire (Core 064_Spire.rb; Claude, 2026-12-22)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/measure_spire.rb [runs] [mode] [team]
#     mode: tower_single (default), tower_double, factory      team: strong (default) or typical
#
# Plays whole runs (sets back to back until a loss, at most MAX_SETS) with the harness's AI on both sides and
# prints where streaks end. The player holds every badge and the Mega Ring; in the Factory it rents the three
# strongest of the six offered. The player's team is drawn like a rental from the Spire's own pool: "strong" from
# tiers 4-5 (a post-game team of pseudo-legends and the like, with their items), "typical" from tiers 3-4.
# Not in run_checks (it is slow): its numbers go in design/SPIRE.md.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
S = Prismfall::Spire
RUNS = (ARGV[0] || 12).to_i
MODE = (ARGV[1] || "tower_single").to_sym
TEAM = (ARGV[2] || "strong").to_sym
MAX_SETS = 4
TIERS = TEAM == :strong ? [4, 5] : [3, 4]
# the player's side is piloted at the v21 AI's best skill, as run_winrates pilots it (PRISM_PLAYER_SKILL)
PLAYER_SKILL = (ENV["PRISM_PLAYER_SKILL"] || "100").to_i
class Player < Trainer
  def skill_level; PLAYER_SKILL; end
end

ends = Hash.new(0)   # battle number (1..7) of the loss, by set
streaks = []
$ms_wins_by_battle = Hash.new { |h, k| h[k] = [0, 0] }   # [set, battle] => [won, fought]
$ms_lost_to = Hash.new(0)
EventHandlers.add(:on_start_battle, :measure_spire, proc { $ms_battle = ($ms_battle || 0) + 1 })
ORIG_FIGHT = S.method(:fight)
S.define_singleton_method(:fight) do |foe, mode, field|
  won = ORIG_FIGHT.call(foe, mode, field)
  k = [($ms_battle - 1) / S::SET_LENGTH + 1, ($ms_battle - 1) % S::SET_LENGTH + 1]
  $ms_wins_by_battle[k][1] += 1
  $ms_wins_by_battle[k][0] += 1 if won
  $ms_lost_to[foe.full_name.sub(/\A\S+ /, '')] += 1 if !won && k[1] == S::SET_LENGTH
  won
end
# the Factory: a player takes the three strongest of the six offered (base stats), not the first three
S.define_singleton_method(:rentals) do |set_no, rng|
  offer = S.draw_sets(S::RENTAL_OFFER, S.rental_tier(set_no), rng).map { |s| S.build(s, S::LEVEL, $player) }
  offer.max_by(S::MODES[:factory][:count]) { |p| p.species_data.base_stat_total }
end
RUNS.times do |r|
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  $game_switches[S::S_OPEN] = true
  $player.badges = Array.new(18, true)   # the post-game: every badge (no disobedience)
  $bag.add(:MEGARING) if GameData::Item.exists?(:MEGARING)   # and Brann's ring (Ch16): the pool's Megas and Z-Moves work
  rng = Random.new(1000 + r)
  count = S::MODES[MODE][:count]
  picks = []
  TIERS.each { |t| picks += S::SETS.select { |s| s[:tier] == t } }
  team = []
  picks.shuffle(random: rng).each do |s|
    break if team.length >= count + 2
    next if team.any? { |p| p.species == s[:species] || (p.item_id && p.item_id == s[:item]) }
    team << S.build(s, 100, $player)
  end
  $player.party = team
  # the factory: no trade after a win, go on (the rentals are picked above, without a question)
  per_set = MODE == :factory ? [false] * 6 + [true] : [true]
  S.answers = per_set * (MAX_SETS - 1) + [false]
  $ms_battle = 0
  $ms_last_foe = nil
  log = Harness.run_battle("spire measure #{r}", :seed => 100 + r) { S.run(MODE, seed: 2000 + r) }
  streak = S.record(MODE)[:best]
  streaks << streak
  ends[(($ms_battle - 1) % S::SET_LENGTH) + 1] += 1 if S.record(MODE)[:streak] == 0
  puts "run #{r + 1}: #{streak} won#{log.errors.empty? ? '' : " (ERROR #{log.errors.first[:message]})"}"
  $stdout.flush
end
avg = streaks.sum.to_f / streaks.length
puts "#{MODE}, #{TEAM} team (tiers #{TIERS.join('-')}): #{RUNS} runs, battles won: average #{avg.round(1)}, " \
     "median #{streaks.sort[streaks.length / 2]}, range #{streaks.min}-#{streaks.max} (cap #{MAX_SETS * S::SET_LENGTH})"
puts "streaks ended at battle: #{ends.sort.to_h}"
puts "by set and battle (won / fought): " + $ms_wins_by_battle.sort.map { |(st, b), (w, f)| "#{st}.#{b} #{w}/#{f}" }.join("  ")
puts "Wardens who ended a run: #{$ms_lost_to.sort_by { |_k, v| -v }.to_h}"
