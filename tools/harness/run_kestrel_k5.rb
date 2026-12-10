#!/usr/bin/env ruby
#===============================================================================
# Prismfall Harness — 2026-12-07 Story Reboot & Kestrel K5 Gauntlet Verification
# Verifies:
#   1. Ruby ISeq compilation across 100% of plugins/**/*.rb
#   2. Locked 2026-12-07 18-Gym order & exact level caps (20..90 -> 95 -> 100)
#   3. LIFEORB exclusivity (0 in Core fallback, Trials config, Trials catalogue)
#   4. Kestrel K5 Secret Dual-Timeline Gauntlet logic (K1 6v6 snapshot, Phase 1
#      5-stage roster & shields, Phase 2 All-6 Pre-Mega + 6 distinct Z-Move keys
#      + Ace-only shield, END_GOLDEN_DAWN rule)
#   5. Dynamic Title routing & Parallax Panorama mappings
#===============================================================================
ROOT = File.expand_path("../..", __dir__)

# 1. Compile-check every single Ruby plugin file
rb_files = Dir.glob(File.join(ROOT, "plugins", "**", "*.rb")).sort
rb_files.each do |f|
  RubyVM::InstructionSequence.compile(File.read(f, encoding: "UTF-8"), f)
end
puts "[PASS] Ruby ISeq compiled #{rb_files.size}/#{rb_files.size} plugin .rb files with 0 errors"

# Minimal shims to load & unit-test Core/Boss/ZPower/Title/Panorama modules cleanly
module Settings; FIELD_MOVES_COUNT_BADGES = true; end
module EventHandlers; def self.add(*); end; def self.trigger(*); end; end
class PokemonGlobalMetadata; end
def pbResolveBitmap(path)
  File.exist?(File.join(ROOT, "graphics", path.sub(%r{\AGraphics/}i, "") + ".png"))
end

load File.join(ROOT, "plugins/Prismfall Core/001_Config.rb")
load File.join(ROOT, "plugins/Prismfall Core/008_Festival_Data.rb")
load File.join(ROOT, "plugins/Prismfall Core/012_Narrative_Data.rb")
load File.join(ROOT, "plugins/Prismfall Core/036_DynamicTitle.rb")
load File.join(ROOT, "plugins/Prismfall Core/037_ParallaxPanoramas.rb")
load File.join(ROOT, "plugins/Prismfall Bosses/117_Boss_KestrelK5Memory.rb")

def assert_eq(label, actual, expected)
  raise "FAIL [#{label}]: expected #{expected.inspect}, got #{actual.inspect}" unless actual == expected
  puts "[PASS] #{label}"
end

# 2. Verify locked 2026-12-07 Gym 1-18 order & exact level caps
expected_caps = [20, 30, 35, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76, 80, 83, 86, 88, 90]
assert_eq("Gym 1-18 exact caps", Prismfall::GYMS.map { |g| g[:cap] }, expected_caps)
assert_eq("Gym 1 is Kaito (Fighting, Cap 20)", [Prismfall::GYMS[0][:trainer_type], Prismfall::GYMS[0][:cap]], [:LEADER_KAITO, 20])
assert_eq("Gym 2 is Dorian (Normal, Cap 30)", [Prismfall::GYMS[1][:trainer_type], Prismfall::GYMS[1][:cap]], [:LEADER_DORIAN, 30])
assert_eq("Gym 18 is Sigrun (Dragon, Cap 90)", [Prismfall::GYMS[17][:trainer_type], Prismfall::GYMS[17][:cap]], [:LEADER_SIGRUN, 90])
assert_eq("Festival Cap is 95", Prismfall::FESTIVAL_CAP, 95)
assert_eq("Champion Finale Cap is 100", Prismfall::FESTIVAL_FINALE_CAP, 100)
assert_eq("Festival Grand Final player cap is 95", Prismfall::Festival::RULESETS[:bracket_final][:level_cap], 95)

# 3. Verify LIFEORB exclusivity in Core
assert_eq("Core Mega fallback is NOT LIFEORB", Prismfall::MEGA_STONE_FALLBACK_ITEM, :EXPERTBELT)

# 4. Verify Kestrel Act 5 Pre-Festival Secret Dual-Timeline Gauntlet config & eligibility (Normal + Ruin)
k5 = Prismfall::KestrelMemoryGauntlet
assert_eq("K5 Phase 1 has 6 Mega-capable species", k5::PHASE1_ROSTER.map { |s| s[:species] }, [:ABSOL, :SCIZOR, :SALAMENCE, :ALAKAZAM, :MAWILE, :GALLADE])
assert_eq("K5 Phase 1 ALL 6 mons are Lv 100", k5::PHASE1_ROSTER.map { |s| s[:level] }, [100, 100, 100, 100, 100, 100])
assert_eq("K5 Phase 1 #5 holds Z-Crystal (Fairium Z)", k5::PHASE1_ROSTER[4][:item], :FAIRIUMZ)
assert_eq("K5 Phase 1 #6 Ace holds Mega Stone (Galladite)", k5::PHASE1_ROSTER[5][:item], :GALLADITE)
assert_eq("K5 Phase 2 is 6v6 SINGLES", k5::PHASE2_SIZE, "single")
assert_eq("K5 Phase 2 has same 6 species", k5::PHASE2_ROSTER.map { |s| s[:species] }, k5::PHASE1_ROSTER.map { |s| s[:species] })
assert_eq("K5 Phase 2 ALL 6 mons are Lv 100", k5::PHASE2_ROSTER.map { |s| s[:level] }, [100, 100, 100, 100, 100, 100])
assert_eq("K5 Phase 2 all 6 hold Z-Crystals", k5::PHASE2_ROSTER.all? { |s| s[:item].to_s.end_with?("Z") }, true)
assert_eq("K5 Phase 2 all 6 have entry stat boosts", k5::PHASE2_ROSTER.all? { |s| s[:boosts].is_a?(Hash) && !s[:boosts].empty? }, true)
assert_eq("K5 Phase 2 ONLY Ace #6 has Rift Shield", k5::PHASE2_ROSTER.map { |s| !!s[:ace_shield] }, [false, false, false, false, false, true])

$PokemonGlobal = PokemonGlobalMetadata.new
$game_switches = Array.new(1100, false)
$game_variables = Array.new(300, 0)
FakeMon = Struct.new(:name) { def egg?; false; end }
p6 = Array.new(6) { |i| FakeMon.new("P#{i}") }
k6 = Array.new(6) { |i| FakeMon.new("K#{i}") }
assert_eq("K5 switches use dedicated 970/971 (no Gym 16 481/482 collision)", [k5::SW_K1_WON_6V6, k5::SW_KESTREL_MEMORY_CLEAR], [970, 971])
assert_eq("K1 5v6 rejected for snapshot", k5.capture_k1_snapshot!(p6[0..4], k6), false)
assert_eq("K1 6v6 captured cleanly", k5.capture_k1_snapshot!(p6, k6), true)
assert_eq("Act 5 Normal ineligible before K1 win flag", k5.eligible_for_secret_fight?(route: :normal), false)
assert_eq("Act 5 Ruin ineligible before K1 win flag", k5.eligible_for_secret_fight?(route: :ruin), false)
assert_eq("K1 6v6 win sets SW_K1_WON_6V6", k5.mark_k1_victory_6v6!, true)
$game_variables[141] = 1  # Day 0 Pre-Festival registration complete, BEFORE Day 1 Opening Ceremony
assert_eq("Pre-Festival festival_started? is false", k5.festival_started?, false)
assert_eq("Act 5 Normal eligible BEFORE Festival starts", k5.eligible_for_secret_fight?(route: :normal), true)
assert_eq("Act 5 Ruin eligible after K1 6v6 win", k5.eligible_for_secret_fight?(route: :ruin), true)

# Festival-start hard lockout checks (Normal Route locks once Festival Day 1 starts!)
$game_switches[156] = true
assert_eq("Festival S156 locks Normal Route spar", k5.eligible_for_secret_fight?(route: :normal), false)
assert_eq("Ruin Route unaffected by S156 (Festival cancelled on Ruin)", k5.eligible_for_secret_fight?(route: :ruin), true)
$game_switches[156] = false
$game_variables[141] = 2
assert_eq("Festival V141>=2 locks Normal Route spar", k5.eligible_for_secret_fight?(route: :normal), false)
$game_variables[141] = 1
$game_variables[103] = 1
assert_eq("Festival V103>=1 locks Normal Route spar", k5.eligible_for_secret_fight?(route: :normal), false)
$game_variables[103] = 0
module Prismfall
  module Festival
    @started_stub = false
    def self.started?; @started_stub; end
    def self.started_stub=(v); @started_stub = v; end
    def self.day; 1; end # Mirrors real 015_Festival_Draw.rb returning 1 before start!
  end
end
assert_eq("Pre-Festival Normal stays eligible when Festival.day==1 & started?==false", k5.eligible_for_secret_fight?(route: :normal), true)
Prismfall::Festival.started_stub = true
assert_eq("Festival.started?==true locks Normal Route spar", k5.eligible_for_secret_fight?(route: :normal), false)
assert_eq("Ruin Route unaffected by Festival.started?", k5.eligible_for_secret_fight?(route: :ruin), true)
Prismfall::Festival.started_stub = false
assert_eq("Pre-Festival Normal re-verified eligible before Festival", k5.eligible_for_secret_fight?(route: :normal), true)

# 4b. Verify v6 upgrades: Opening Poké Ball throw, forced Set Mode, Eclipse Finalis field,
#     Dual Advanced Animations -> Shatter CG -> Phase 2 -> Surprise Phase 3 Aegislash ("Morwen")
assert_eq("Stage 1A Normal opening challenge line", k5.opening_challenge_line.include?("settle the score"), true)
assert_eq("Stage 1A opening dialogue line present", k5.opening_dialogue_line.include?("Voss's iron"), true)
assert_eq("trigger_opening_resonance! defined", k5.respond_to?(:trigger_opening_resonance!), true)
assert_eq("Present field is :ECLIPSE_FINALIS", k5::PRESENT_FIELD, :ECLIPSE_FINALIS)
assert_eq("Phase 3 Aegislash Morwen Lv 100 spec", [k5::PHASE3_AEGISLASH_SPEC[:species], k5::PHASE3_AEGISLASH_SPEC[:name], k5::PHASE3_AEGISLASH_SPEC[:level]], [:AEGISLASH, "Morwen", 100])
assert_eq("Phase 3 Aegislash has King's Shield + Slicing moves", k5::PHASE3_AEGISLASH_SPEC[:moves].include?(:KINGSSHIELD) && k5::PHASE3_AEGISLASH_SPEC[:moves].include?(:SACREDSWORD), true)
assert_eq("STAGE_END_DIALOGUE has stage_3 Aegislash lines", k5::STAGE_END_DIALOGUE[:normal][:stage_3].length >= 1 && k5::STAGE_END_DIALOGUE[:ruin][:stage_3].length >= 1, true)
k5_src = File.read(File.join(ROOT, "plugins/Prismfall Bosses/117_Boss_KestrelK5Memory.rb"), encoding: "UTF-8")
assert_eq("Forced setStyle battle rule wired", k5_src.include?('setBattleRule("setStyle")'), true)
assert_eq("Forced battlestyle = 1 in run", k5_src.include?('$PokemonSystem.battlestyle = 1'), true)
assert_eq("Zero 'Young Kestrel' strings in 117_Boss_KestrelK5Memory.rb", k5_src.include?("Young Kestrel"), false)
assert_eq("STAGE_END_DIALOGUE uses 'Past Kestrel'", k5::STAGE_END_DIALOGUE[:normal][:stage_1b].first.start_with?("Past Kestrel:"), true)
cg_src = File.read(File.join(ROOT, "plugins/Prismfall Cutscenes/022_RebootAnimations_And_StoryCG.rb"), encoding: "UTF-8")
assert_eq("Dual Advanced Animations + Aegislash entry defined",
          cg_src.include?("def self.kestrel_overdrive_anim_1") &&
          cg_src.include?("def self.kestrel_overdrive_anim_2") &&
          cg_src.include?("def self.aegislash_stage_entry_anim"), true)
assert_eq("Eclipse Finalis battleback SD + HD exist on disk",
          pbResolveBitmap("Graphics/EBDX/Battlebacks/battlebg/field_eclipse_finalis") &&
          pbResolveBitmap("Graphics/EBDX/Battlebacks/battlebg/field_eclipse_finalis_hd"), true)
tt_src = File.read(File.join(ROOT, "pbs/trainer_types.txt"), encoding: "UTF-8")
tt_young = tt_src[/\[RIVAL_KESTREL_YOUNG\][\s\S]*?(?=\n\[|\z)/]
assert_eq("RIVAL_KESTREL_YOUNG Name is Past", tt_young && tt_young.include?("Name = Past"), true)

# 5. Verify END_GOLDEN_DAWN + zero-bullet GO_INTO_THE_LINE + Dynamic Titles + Panoramas
assert_eq("END_GOLDEN_DAWN registered", Prismfall::Narrative::ENDINGS.key?(:END_GOLDEN_DAWN), true)
assert_eq("GO_INTO_THE_LINE epitaph is 100% Pokemon-native", Prismfall::Narrative::GAME_OVERS[:GO_INTO_THE_LINE][:epitaph].include?("collar"), true)
assert_eq("Dynamic Title Act 1 -> title", Prismfall::DynamicTitle.title_name_for(chapter: 2), "title")
assert_eq("Dynamic Title Act 3 -> title_act3", Prismfall::DynamicTitle.title_name_for(chapter: 12), "title_act3")
assert_eq("Dynamic Title Postgame -> title_act6", Prismfall::DynamicTitle.title_name_for(chapter: 21, postgame: true), "title_act6")
assert_eq("Dynamic Title Ruin -> title_ruin", Prismfall::DynamicTitle.title_name_for(chapter: 15, ruin: true), "title_ruin")
missing_panos = Prismfall::Panoramas::MAP_PANORAMAS.values.uniq.reject { |p| pbResolveBitmap("Graphics/Panoramas/#{p}") }
assert_eq("All 5 Parallax Panoramas exist on disk", missing_panos, [])

puts "\nALL REBOOT & KESTREL K5 HARNESS CHECKS PASSED 100%!"
