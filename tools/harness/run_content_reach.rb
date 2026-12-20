#===============================================================================
# Which Trials quests a story-reboot save can start, and from which chapter (for tools/audit/content_by_chapter.py)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_content_reach.rb > out.json
# A reboot save as the game makes one: S195 on, every old switch off, every old step variable 0; V101 STORY_ACT and
# V102 STORY_CHAPTER move; Chapter n is walked holding n-1 badges (it ends with Gym n). A quest counts from the first
# chapter it is on offer (Trials.state == :available and STORY_CHAPTER >= its :chapter, the rule Core 053 gives its
# giver). Quests offered earlier are taken as done, with their Trial points, so chains and rank gates open as in play.
#===============================================================================
load File.join(__dir__, "boot.rb")
require "json"
Harness.new_game_state
tr = Prismfall::Trials
act_of = lambda { |ch| ch <= 4 ? 1 : ch <= 8 ? 2 : ch <= 12 ? 3 : ch <= 16 ? 4 : 5 }
first = {}
(1..20).each do |ch|
  $game_switches[195] = true
  $game_variables[101] = act_of.call(ch)
  $game_variables[102] = ch
  (1..ch).each { |c| $game_variables[149 + c] = 99 }   # the reboot's chapter steps (V150 + n - 1): this chapter at any point
  $player.badges = Array.new(18) { |i| i < [ch - 1, 18].min }
  4.times do
    tr.quest_ids.each do |qid|
      next if first[qid]
      q = tr.get(qid)
      next if q[:stub]
      next if tr.state(qid) != :available || (q[:chapter] && ch < q[:chapter].to_i)
      first[qid] = ch
      tr.store[:quests][qid] = { :state => :done, :times => 1 }
      tr.store[:points][q[:trial]] = (tr.store[:points][q[:trial]] || 0) + (q[:points] || 0) if q[:trial]
    end
  end
end
out = { "quests" => {} }
tr.quest_ids.each do |qid|
  q = tr.get(qid)
  out["quests"][qid.to_s] = { "chapter" => first[qid], "stub" => q[:stub] ? true : false,
                              "tags" => Array(q[:tags]).map(&:to_s), "unlock" => q[:unlock].to_s, "map" => q[:map],
                              "title" => q[:title].to_s }
end
STDOUT.puts "CONTENT_JSON " + JSON.generate(out)
