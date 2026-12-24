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
  $bag.add(:MEGARING) if ch > 16 && !$bag.has?(:MEGARING)                       # Brann's, once Nyx is beaten (433)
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
# A quest needs someone to give it (2026-12-21): when talk rows name it, at least one of those talk keys must be on a
# built map (an event calling pf_trial_talk / pf_trial_ready? with it). Fernveil's ninjas left when the village went
# Pokemon-only; their quests must not be counted while nobody hosts them.
# The built maps (ours, maps_out/Data) after every layer and the Trial overlay: every script on any page.
placed_keys = []
Dir[File.expand_path("../../maps_out/Data/Map[0-9][0-9][0-9].rxdata", __dir__)].each do |f|
  m = (Marshal.load(File.binread(f)) rescue nil)
  iv = lambda { |o, k| o.instance_variable_get(k) }     # the harness's RPG classes don't all have readers
  next if !m
  (iv.call(m, :@events) || {}).each_value do |ev|
    (iv.call(ev, :@pages) || []).each do |pg|
      (iv.call(pg, :@list) || []).each do |c|
        next if ![355, 655, 111].include?(iv.call(c, :@code))
        txt = (iv.call(c, :@parameters) || []).find { |x| x.is_a?(String) }.to_s
        placed_keys += txt.scan(/pf_trial_(?:talk|ready\?)\(:([A-Z0-9_]+)/).flatten
        placed_keys << "PMD_SHIFTRY" if txt.include?("pf_pmd_shiftry")
      end
    end
  end
end
placed_keys.uniq!
talk_of = Hash.new { |h, k| h[k] = [] }     # the talk keys that offer each quest (else any that name it)
any_of = Hash.new { |h, k| h[k] = [] }
tr::TALK.each do |key, t|
  t[:rows].each { |q, _c, sc| any_of[q] << key.to_s; talk_of[q] << key.to_s if sc == :offer }
end
any_of.each { |q, ks| talk_of[q] = ks if talk_of[q].empty? }
out = { "quests" => {} }
tr.quest_ids.each do |qid|
  q = tr.get(qid)
  keys = talk_of[qid].uniq
  hosted = keys.empty? || !(keys & placed_keys).empty?
  out["quests"][qid.to_s] = { "chapter" => (hosted ? first[qid] : nil), "unhosted" => !hosted, "stub" => q[:stub] ? true : false,
                              "tags" => Array(q[:tags]).map(&:to_s), "unlock" => q[:unlock].to_s, "map" => q[:map],
                              "title" => q[:title].to_s }
end
# Fernveil's rank missions (Gemini's PMD plugin, 006): Elder Shiftry offers each from its badge count, so it is on offer
# from that chapter (badges + 1) once she stands on a built map.
out["pmd"] = {}
if defined?(PrismfallPMD::MAIN_MISSIONS) && placed_keys.include?("PMD_SHIFTRY")
  PrismfallPMD::MAIN_MISSIONS.each do |m|
    out["pmd"]["PMD_#{m[:rank]}"] = { "chapter" => m[:min_badges] + 1, "title" => m[:title].to_s }
  end
end
STDOUT.puts "CONTENT_JSON " + JSON.generate(out)
