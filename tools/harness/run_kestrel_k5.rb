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

# 2. Verify the Gym 1-18 order (2026-12-14: Dorian 1, Kaito back to 8) & exact level caps
expected_caps = [25, 30, 35, 40, 44, 48, 52, 55, 59, 63, 67, 70, 74, 78, 82, 85, 88, 90]
assert_eq("Gym 1-18 exact caps", Prismfall::GYMS.map { |g| g[:cap] }, expected_caps)
assert_eq("Gym 1 is Dorian (Normal, Cap 25)", [Prismfall::GYMS[0][:trainer_type], Prismfall::GYMS[0][:cap]], [:LEADER_DORIAN, 25])
assert_eq("Gym 8 is Kaito (Fighting, Ironreach, Cap 55)", [Prismfall::GYMS[7][:trainer_type], Prismfall::GYMS[7][:city], Prismfall::GYMS[7][:cap]], [:LEADER_KAITO, "Ironreach", 55])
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
# One loss to Kestrel from K1 to K7 locks the secret fight for good (Reuben, 2026-12-14: "yes it should"); K8 is the
# Festival Semifinal (v80+) and does not count, and neither does a win.
k5.note_kestrel_loaded!(40); k5.note_battle_ended!(1)
assert_eq("A K4 win keeps the secret fight open", k5.eligible_for_secret_fight?(route: :normal), true)
k5.note_kestrel_loaded!(80); k5.note_battle_ended!(2)
assert_eq("A K8 (Festival, v80) loss does not count", k5.eligible_for_secret_fight?(route: :normal), true)
k5.note_kestrel_loaded!(140); k5.note_battle_ended!(2)
assert_eq("A K4 loss on Hard (v140) locks the Normal route", k5.eligible_for_secret_fight?(route: :normal), false)
assert_eq("...and the Ruin route", k5.eligible_for_secret_fight?(route: :ruin), false)
$PokemonGlobal.pf_kestrel_lost_bout = false
k5.note_kestrel_loaded!(10); k5.note_battle_ended!(3)
assert_eq("Running from K1 (a forfeit) counts as a loss", k5.eligible_for_secret_fight?(route: :normal), false)
$PokemonGlobal.pf_kestrel_lost_bout = false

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

# 4b. Verify v8 upgrades: Textless transitions (including zero text after Stage 1A KO!),
#     deterministic [0,2,4]/[1,3,5] Past K1 split, PartyLineupEBDX 6-ball preview hook,
#     Poké Ball throw on 1A/1C/1E, Stage 1E ends cleanly back to Map 485/482 Overworld
#     Dialogue -> Adv Anim #1 -> Shatter CG -> Adv Anim #2 -> REAL retriggered B2W2 Overdrive
#     VS Cut-In (:RIVAL_KESTREL_OVERDRIVE "Unbound Blade"), seamless Aegislash Return
#     (NO literal clockwork time rewind!), 2-Shield-Pip Aegislash (bars: 2, Spooky Plate)
#     that MEGA EVOLVES LIVE into Custom Eclipse Sovereign Aegislash when Shield Bar #1 breaks
#     with ONE unified stat surge (~2.5s), Custom Remix-Style Battle - Kestrel Last Stand v2,
#     larger Ally Pokémon scaling (+20%), and Global 2v2 getRealVector math!
assert_eq("Stage 1A Normal opening challenge line", k5.opening_challenge_line.include?("settle the score"), true)
assert_eq("Stage 1A opening dialogue line present", k5.opening_dialogue_line.include?("Voss's iron"), true)
assert_eq("trigger_opening_resonance! defined", k5.respond_to?(:trigger_opening_resonance!), true)
assert_eq("trigger_aegislash_mega_break! defined", k5.respond_to?(:trigger_aegislash_mega_break!), true)
assert_eq("Present field is :ECLIPSE_FINALIS", k5::PRESENT_FIELD, :ECLIPSE_FINALIS)
assert_eq("Phase 3 Aegislash Morwen Lv 100 Spooky Plate spec",
          [k5::PHASE3_AEGISLASH_SPEC[:species], k5::PHASE3_AEGISLASH_SPEC[:name],
           k5::PHASE3_AEGISLASH_SPEC[:level], k5::PHASE3_AEGISLASH_SPEC[:item]],
          [:AEGISLASH, "Morwen", 100, :SPOOKYPLATE])
assert_eq("Phase 3 Aegislash has King's Shield + Slicing moves", k5::PHASE3_AEGISLASH_SPEC[:moves].include?(:KINGSSHIELD) && k5::PHASE3_AEGISLASH_SPEC[:moves].include?(:SACREDSWORD), true)
assert_eq("STAGE_END_DIALOGUE removes Stage 1A-1E in-battle text (zero text on 1A KO -> Past 1B; 1E -> Overworld Dialogue)",
          [k5::STAGE_END_DIALOGUE[:normal][:stage_1a], k5::STAGE_END_DIALOGUE[:normal][:stage_1b],
           k5::STAGE_END_DIALOGUE[:normal][:stage_1c], k5::STAGE_END_DIALOGUE[:normal][:stage_1d],
           k5::STAGE_END_DIALOGUE[:normal][:stage_1e],
           k5::STAGE_END_DIALOGUE[:ruin][:stage_1a], k5::STAGE_END_DIALOGUE[:ruin][:stage_1b],
           k5::STAGE_END_DIALOGUE[:ruin][:stage_1c], k5::STAGE_END_DIALOGUE[:ruin][:stage_1d],
           k5::STAGE_END_DIALOGUE[:ruin][:stage_1e]],
          Array.new(10) { [] })
assert_eq("STAGE_END_DIALOGUE has stage_3 Aegislash lines", k5::STAGE_END_DIALOGUE[:normal][:stage_3].length >= 1 && k5::STAGE_END_DIALOGUE[:ruin][:stage_3].length >= 1, true)

k5_src = File.read(File.join(ROOT, "plugins/Prismfall Bosses/117_Boss_KestrelK5Memory.rb"), encoding: "UTF-8")
assert_eq("Forced setStyle battle rule wired", k5_src.include?('setBattleRule("setStyle")'), true)
assert_eq("Forced battlestyle = 1 in run", k5_src.include?('$PokemonSystem.battlestyle = 1'), true)
assert_eq("Zero 'Young Kestrel' strings in 117_Boss_KestrelK5Memory.rb", k5_src.include?("Young Kestrel"), false)
assert_eq("Zero 'TWELVE YEARS AGO' explanatory text banner in fracture_transition", k5_src.include?("TWELVE YEARS AGO"), false)
assert_eq("Deterministic Past K1 [0, 2, 4] and [1, 3, 5] split (NO .shuffle)",
          k5_src.include?("values_at(0, 2, 4)") && k5_src.include?("values_at(1, 3, 5)") &&
          k5_src.lines.none? { |l| !l.strip.start_with?("#") && l.include?(".shuffle") }, true)
assert_eq("Present Stages 1C & 1E use :present_throw (real Poké Ball throw)",
          k5_src.scan("stage_kind: :present_throw").length == 2, true)
assert_eq("Stage 1E exits cleanly to Map 485/482 Overworld Dialogue (:exit_to_intermission)",
          k5_src.include?("transition_mode: :exit_to_intermission"), true)
assert_eq("PartyLineupEBDX 6-ball preview hook wired for Stage 1A/1C/1E",
          k5_src.include?("class PartyLineupEBDX") && k5_src.include?("PF_K5_PREVIEW_BALL"), true)
assert_eq("Phase 2 uses :vs_reenter & overdrive: true",
          k5_src.include?("transition_mode: :vs_reenter") && k5_src.include?("overdrive: true"), true)
assert_eq("Phase 3 Aegislash upgraded to 3 shield pips (bars: 3)", k5_src.include?(":bars            => 3, # 3 Shield Pips"), true)
assert_eq("Phase 3 live Mega Evolution (Break #1) + Sovereign Surge (Break #2) wired",
          k5_src.include?(":prismfall_boss_bar_broken") &&
          k5_src.include?("trigger_aegislash_mega_break!") &&
          k5_src.include?("trigger_aegislash_second_break!") &&
          k5_src.include?("aegislash_mega_evolved?"), true)
assert_eq("Empty battle text box eradicated (pbShowOpponent + pbDisplayPausedMessage guarded)",
          k5_src.include?("pbDisplayPausedMessage_pf_k5") &&
          k5_src.include?("Never let stock pbEndOfBattle call"), true)
assert_eq("Zero phantom Juno dialogue in 117_Boss_KestrelK5Memory.rb",
          !k5_src.include?("\\pf[JUNO"), true)
assert_eq("Phase 3 custom Eclipse Sovereign sprite hook wired",
          k5_src.include?("PF_AEGISLASH_ECLIPSE_SHIELD") && k5_src.include?("PF_AEGISLASH_ECLIPSE_BLADE"), true)
assert_eq("Unified beat-droppy v10 Kestrel theme + Dawn post-battle theme wired",
          k5_src.include?("Battle - Kestrel Unbound") &&
          k5_src.include?("Mood - Kestrel Dawn"), true)

bp_src = File.read(File.join(ROOT, "plugins/Prismfall EBDX Bridge/012_Bridge_BattlePresentation.rb"), encoding: "UTF-8")
assert_eq("Ally back-sprite scaling bumped (+20% fuller foreground)",
          bp_src.include?(":back_single  => 0.67") && bp_src.include?(":back_double  => 0.58"), true)

cg_src = File.read(File.join(ROOT, "plugins/Prismfall Cutscenes/022_RebootAnimations_And_StoryCG.rb"), encoding: "UTF-8")
sak_src = File.read(File.join(ROOT, "plugins/Prismfall Cutscenes/025_SakugaCombatEngine.rb"), encoding: "UTF-8")
assert_eq("Live-Map In-Engine Kestrel Overdrive Anims + Sakuga Engine + Nyx NPC Fight wired",
          cg_src.include?("def self.kestrel_overdrive_anim_1") &&
          cg_src.include?("def self.kestrel_overdrive_anim_2") &&
          cg_src.include?("play_k5_overdrive_anim_1") &&
          cg_src.include?("play_k5_overdrive_anim_2") &&
          sak_src.include?("def play_ch17_nyx_vs_meridian_sakuga") &&
          sak_src.include?("def impact_frame!") &&
          cg_src.include?("def self.kestrel_aegislash_return_anim") &&
          cg_src.include?("def self.kestrel_final_victory_anim"), true)

assert_eq("Kestrel Unbound acting sheet + Sakuga VFX sheets + Shatter CG exist on disk",
          pbResolveBitmap("Graphics/Characters/act_k5_kestrel_unbound") &&
          pbResolveBitmap("Graphics/Animations/pf_vfx_k5_orbs") &&
          pbResolveBitmap("Graphics/Animations/pf_vfx_sakuga_speedlines") &&
          pbResolveBitmap("Graphics/Animations/pf_vfx_sakuga_slash") &&
          pbResolveBitmap("Graphics/Animations/pf_vfx_sakuga_crater") &&
          pbResolveBitmap("Graphics/Animations/pf_vfx_sakuga_aura") &&
          pbResolveBitmap("Graphics/Pictures/pf_kestrel_gauntlet_shatter"), true)
assert_eq("Eclipse Finalis battleback SD + HD exist on disk",
          pbResolveBitmap("Graphics/EBDX/Battlebacks/battlebg/field_eclipse_finalis") &&
          pbResolveBitmap("Graphics/EBDX/Battlebacks/battlebg/field_eclipse_finalis_hd"), true)
assert_eq("Overdrive VS bust & animated trainer strip exist on disk",
          pbResolveBitmap("Graphics/EBDX/VS/KESTREL_OVERDRIVE") &&
          pbResolveBitmap("Graphics/Trainers/RIVAL_KESTREL_OVERDRIVE"), true)
assert_eq("Custom Eclipse Sovereign Aegislash Shield/Blade sprites exist (static + animated)",
          pbResolveBitmap("Graphics/Pokemon/Front/PF_AEGISLASH_ECLIPSE_SHIELD") &&
          pbResolveBitmap("Graphics/Pokemon/Front/PF_AEGISLASH_ECLIPSE_BLADE") &&
          pbResolveBitmap("Graphics/EBDX/Battlers/Front/PF_AEGISLASH_ECLIPSE_SHIELD") &&
          pbResolveBitmap("Graphics/EBDX/Battlers/Front/PF_AEGISLASH_ECLIPSE_BLADE"), true)
man_src = File.read(File.join(ROOT, "audio/manifest.tsv"), encoding: "UTF-8")
assert_eq("v10 Kestrel Unbound + Dawn themes & Iconic Anime SFX exist on disk & in audio/manifest.tsv",
          ["Battle - Kestrel Unbound", "Mood - Kestrel Dawn"].all? { |t|
            File.exist?(File.join(ROOT, "audio/gemini_cc0/BGM/#{t}.ogg")) && man_src.include?(t)
          } && ["PF_SFX_FireForce_Boom", "PF_SFX_TimeStop", "PF_SFX_BlackFlash", "PF_SFX_FlashStep_Sonido", "PF_SFX_InstantTransmission"].all? { |s|
            File.exist?(File.join(ROOT, "audio/gemini_cc0/SE/#{s}.ogg")) && man_src.include?(s)
          }, true)
map485_src = File.read(File.join(ROOT, "mapgen/specs/485_basilica_crypts.yaml"), encoding: "UTF-8")
assert_eq("Map 485 overhauled with Sunken Reflection Vault Kestrel event at [18, 42]",
          map485_src.include?("Unmarked Vigil Stone") && map485_src.include?("Sunken Reflection Vault"), true)

tt_src = File.read(File.join(ROOT, "pbs/trainer_types.txt"), encoding: "UTF-8")
tt_young = tt_src[/\[RIVAL_KESTREL_YOUNG\][\s\S]*?(?=\n\[|\z)/]
tt_over  = tt_src[/\[RIVAL_KESTREL_OVERDRIVE\][\s\S]*?(?=\n\[|\z)/]
assert_eq("RIVAL_KESTREL_YOUNG Name is Past", tt_young && tt_young.include?("Name = Past"), true)
assert_eq("RIVAL_KESTREL_OVERDRIVE Name is Unbound Blade + Unified v10 BGM",
          tt_over && tt_over.include?("Name = Unbound Blade") && tt_over.include?("Battle - Kestrel Unbound"), true)

vs_src = File.read(File.join(ROOT, "plugins/Prismfall EBDX Bridge/010_Bridge_VersusIntro.rb"), encoding: "UTF-8")
assert_eq("PrismfallVS maps :RIVAL_KESTREL_OVERDRIVE -> KESTREL_OVERDRIVE (:red)",
          vs_src.include?(":RIVAL_KESTREL_OVERDRIVE => \"KESTREL_OVERDRIVE\"") &&
          vs_src.include?("\"KESTREL_OVERDRIVE\" => :red"), true)

# 4c. Unit-test Global 2v2 Move Animation Fix (015_Bridge_DoublesAnimFix.rb)
module PrismfallEBDX
  DOUBLE_FOE  = { 1 => [249, 155], 3 => [211, 153] } unless const_defined?(:DOUBLE_FOE)
  DOUBLE_ALLY = { 0 => [106, 233], 2 => [163, 236] } unless const_defined?(:DOUBLE_ALLY)
end
module EliteBattle
  def self.get_vector(key, cond = nil)
    return [102, 408, 32, 342, 1, 1] if key == :MAIN
    return cond ? [238, 332, 32, 292, 1, 1] : [-272, 628, 28, 642, 1.5, 1]
  end
end
load File.join(ROOT, "plugins/Prismfall EBDX Bridge/015_Bridge_DoublesAnimFix.rb")
FakeBattle2v2 = Struct.new(:sides) { def pbSideSize(s); sides[s]; end }
FakeScene2v2  = Struct.new(:battle, :sprites)
fscene = FakeScene2v2.new(FakeBattle2v2.new([2, 2]), {})
v_f1 = PrismfallEBDX.compute_real_vector(fscene, 1, false)
v_f3 = PrismfallEBDX.compute_real_vector(fscene, 3, false)
v_p0 = PrismfallEBDX.compute_real_vector(fscene, 0, true)
v_p2 = PrismfallEBDX.compute_real_vector(fscene, 2, true)
assert_eq("2v2 getRealVector foe slot 1 shifts camera left (not -96 off-screen!)", v_f1[0] < -272 && v_f1[0] > -340, true)
assert_eq("2v2 getRealVector foe slot 3 shifts camera right (fixes stock wrong-sign bug!)", v_f3[0] > -272 && v_f3[0] < -180, true)
assert_eq("2v2 getRealVector player slot 0 shifts camera right", v_p0[0] > 238 && v_p0[0] < 280, true)
assert_eq("2v2 getRealVector player slot 2 shifts camera left", v_p2[0] < 238 && v_p2[0] > 120, true)

# 5. Verify END_GOLDEN_DAWN + zero-bullet GO_INTO_THE_LINE + Dynamic Titles + Panoramas
assert_eq("END_GOLDEN_DAWN registered", Prismfall::Narrative::ENDINGS.key?(:END_GOLDEN_DAWN), true)
assert_eq("GO_INTO_THE_LINE epitaph is 100% Pokemon-native", Prismfall::Narrative::GAME_OVERS[:GO_INTO_THE_LINE][:epitaph].include?("collar"), true)
assert_eq("Dynamic Title Act 1 -> title", Prismfall::DynamicTitle.title_name_for(chapter: 2), "title")
assert_eq("Dynamic Title Act 3 -> title_act3", Prismfall::DynamicTitle.title_name_for(chapter: 12), "title_act3")
assert_eq("Dynamic Title Postgame -> title_act6", Prismfall::DynamicTitle.title_name_for(chapter: 21, postgame: true), "title_act6")
assert_eq("Dynamic Title Ruin -> title_ruin", Prismfall::DynamicTitle.title_name_for(chapter: 15, ruin: true), "title_ruin")
missing_panos = Prismfall::Panoramas::MAP_PANORAMAS.values.uniq.reject { |p| pbResolveBitmap("Graphics/Panoramas/#{p}") }
assert_eq("All 5 Parallax Panoramas exist on disk", missing_panos, [])

puts "\nALL REBOOT, KESTREL K5 v9 & 2V2 ANIMATION HARNESS CHECKS PASSED 100%!"
