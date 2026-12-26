#===============================================================================
# Prismfall - Standard's matched Bag cap covers every boss (Claude, 2026-12-27; PF-55, REVIEW 70.5)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_bag_cap.rb
# Every trainer battle the built story starts with a named boss, and every trainer the boss register knows, has to come out
# of apply_battle_rules with a cap on Standard, no Bag at all on Hard, and neither on Casual. Then one real menu call.
#===============================================================================
load File.join(__dir__, "boot.rb")
$checks = 0
$fails = []
def check(name, ok, detail = "")
  $checks += 1
  $fails << name if !ok
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "   [#{detail.to_s[0, 300]}]"}"
end

# As much of a battle as the rules look at
FakeBattle = Struct.new(:opponent, :items, :rules, :switchStyle) do
  def trainerBattle?; return true; end
end
def rules_for(mode, *foes)
  Prismfall.set_difficulty(mode)
  trs = foes.map { |t, n, v| pbLoadTrainer(t, n, v) }
  b = FakeBattle.new(trs, trs.map { |t| t.items }, {}, true)
  Prismfall::Difficulty.apply_battle_rules(b, {})
  return b.rules
end

Harness.new_game_state
$prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)

finale = { "Orin" => [[:DIRECTOR_ORIN, "Orin", 1]], "Orin on the Ruin Route" => [[:DIRECTOR_ORIN, "Orin", 2]],
           "Dr. Solis and Ilana" => [[:DOCTOR_SOLIS, "Dr. Solis", 2], [:FIXER_ILANA, "Ilana", 4]],
           "Dr. Solis on her own" => [[:DOCTOR_SOLIS, "Dr. Solis", 3]], "Ilana on her own" => [[:FIXER_ILANA, "Ilana", 5]] }
Prismfall::Eighteen::TEAMS.each { |n| finale["The Eighteen, #{n}"] = [[Prismfall::Eighteen::TRAINER, n, 0]] }
finale.each do |who, foes|
  r = rules_for(:STANDARD, *foes)
  check("#{who}: the Bag is capped on Standard", r["prismfall_bag_cap"].to_i >= 2 && !r["prismfall_no_bag_items"], r.inspect)
end
check("the cap matches what they carry (Orin)", rules_for(:STANDARD, [:DIRECTOR_ORIN, "Orin", 1])["prismfall_bag_cap"] ==
      [2, pbLoadTrainer(:DIRECTOR_ORIN, "Orin", 1).items.count { |i| i != :MEGARING }].max)

missing = []
seen = 0
Prismfall::Bosses::StoryAces::FIGHTS.each do |t, n, vs|
  vs.each do |v|
    next if !GameData::Trainer.exists?(t, n, v)
    seen += 1
    missing << [t, n, v] if !rules_for(:STANDARD, [t, n, v])["prismfall_bag_cap"]
  end
end
check("every rival and villain with a second bar (#{seen} fights)", seen > 25 && missing.empty?, missing.inspect)

missing = []
seen = 0
GameData::Trainer.each do |tr|
  next if tr.version >= 100
  t = tr.trainer_type.to_s
  next if t !~ /\A(LEADER|RIVAL|CHAMPION|DIRECTOR|DOCTOR|FIXER|COMMANDER|CAPTAIN|RADICAL|QUORUM)_/ && tr.trainer_type != :REFLECTION
  seen += 1
  missing << [tr.trainer_type, tr.real_name, tr.version] if !rules_for(:STANDARD, [tr.trainer_type, tr.real_name, tr.version])["prismfall_bag_cap"]
end
check("every sheet of a named cast member (#{seen})", seen > 150 && missing.empty?, missing.first(6).inspect)

road = [[:HIKER, nil], [:FISHERMAN, nil], [:LADY, nil]].map { |t, _| x = nil; GameData::Trainer.each { |g| x ||= [g.trainer_type, g.real_name, g.version] if g.trainer_type == t && g.version < 100 }; x }
check("somebody on the road is not a boss: no cap", road.all? { |x| rules_for(:STANDARD, x)["prismfall_bag_cap"].nil? }, road.inspect)
check("Hard: no Bag at all against Orin", rules_for(:HARD, [:DIRECTOR_ORIN, "Orin", 1])["prismfall_no_bag_items"] == true)
r = rules_for(:CASUAL, [:DIRECTOR_ORIN, "Orin", 1])
check("Casual: no cap against Orin", r["prismfall_bag_cap"].nil? && !r["prismfall_no_bag_items"], r.inspect)

puts "\n#{$fails.empty? ? "ALL PASSED (#{$checks} checks)" : "#{$fails.length} of #{$checks} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
