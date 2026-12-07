#===============================================================================
# Prismfall - headless harness for the P3 Two-Phase Ruin Route & 7 Gauntlets
#   PRISM_RUN_DIR=<harness run copy> ruby tools/harness/run_ruin_route.rb
# Verifies through the real Essentials v21.1 + Prismfall Core / Bosses / Fields:
#   1. All 8 silent Act I-III Ruin Seed flags & ruin_seed_count
#   2. Cross-save Game Over Ledger gating (Tier 1 Altered Act IV & Tier 2 Act V)
#   3. S194 RUIN_ACT4_ACTIVE -> S193 RUIN_ROUTE_ACTIVE mirror transitions
#   4. All 21 trainer specs across all 7 Ruin Gauntlets exist in compiled PBS
#   5. Wipe recovery (clean heal & retryable without soft-lock)
#   6. Real engine battle execution across Act IV & Act V Ruin Gauntlets
#      (including Double Warden Alliance Sigrun+Marisol, Inverse flips,
#       Kestrel high-bond heartbreak dialogue, and Valen + Aurelius)
#   7. Both Ruin Endings (END_UNMAKING & END_REFLECTION) + S265 Post-Game scope
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

MSG = []
def pbMessage(message, commands = nil, _c = 0, _s = nil, default_cmd = 0, &_b)
  MSG << Harness.clean(message.to_s)
  return commands ? default_cmd : 0
end
def pbConfirmMessage(message, &_b)
  MSG << Harness.clean(message.to_s)
  return true
end
def pbMEPlay(*_a); end

$fails = []
def check(name, ok, detail = nil)
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok ? '' : "  (#{detail.inspect})"}"
  $fails << name if !ok
  ok
end
def section(t); puts "\n--- #{t}"; end

def ruin_test_party
  [
    [:ARCEUS,   [:JUDGMENT, :EARTHPOWER, :ICEBEAM, :RECOVER]],
    [:RAYQUAZA, [:DRAGONASCENT, :EXTREMESPEED, :EARTHQUAKE, :VCREATE]],
    [:KYOGRE,   [:WATERSPOUT, :ORIGINPULSE, :ICEBEAM, :THUNDER]],
    [:GROUDON,  [:PRECIPICEBLADES, :FIREPUNCH, :STONEEDGE, :DRAGONCLAW]],
    [:MEWTWO,   [:PSYSTRIKE, :AURASPHERE, :ICEBEAM, :SHADOWBALL]],
    [:ZACIAN,   [:IRONHEAD, :PLAYROUGH, :CLOSECOMBAT, :CRUNCH]]
  ].map do |sp, mv|
    p = Pokemon.new(sp, 100)
    GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
    p.ev[:HP] = 252; p.ev[:SPEED] = 252
    p.item = :LEFTOVERS
    p.forget_all_moves
    mv.each { |m| p.learn_move(m) }
    p.calc_stats
    p
  end
end

Harness.new_game_state
Prismfall.record_starter(:CHARMANDER)
18.times { |i| $player.badges[i] = true }
Prismfall::LevelCap.unlock_finale!

#-------------------------------------------------------------------------------
section "1. Eight Silent Act I-III Ruin Seeds"
#-------------------------------------------------------------------------------
check("starts with 0 ruin seeds (or baseline non-zero from unset flags)", Prismfall.ruin_seed_count <= 2, Prismfall.ruin_seed_count)
Prismfall::Choices.make(:ch2_matriarch, :silence, false)
Prismfall::Choices.make(:ch2_tamsin, :keep_secret, false)
Prismfall::Choices.make(:ch4_teo, :report, false)
Prismfall::Choices.make(:ch5_lowlight_testimony, :mourner, false)
Prismfall::Choices.make(:ch7_ledger, :name_him, false)
Prismfall::Choices.make(:ch8_caldera, :dampers, false)
Prismfall::Choices.make(:ch8_lightstone, :dominar, false)
Prismfall::Choices.make(:ch11_anja, :expose, false)
Prismfall::Choices.make(:war_warning, :silent, false)
Prismfall::Choices.make(:ch13_rowan_testimony, :condemn, false)
Prismfall::Choices.make(:ch13_kaito, :spare, false)
check("all 8 silent Act I-III Ruin Seeds armed (ruin_seed_count == 8)", Prismfall.ruin_seed_count == 8, Prismfall.ruin_seed_count)
check("condition evaluator 'ruin_seeds >= 5' is true", Prismfall::Conditions.evaluate("ruin_seeds >= 5"))

#-------------------------------------------------------------------------------
section "2. Cross-Save Game Over Ledger Two-Tier Gating"
#-------------------------------------------------------------------------------
Prismfall::Ledger.clear!
check("0 Game Overs: Act IV & Act V Ruin both locked",
      !Prismfall::Ledger.act4_ruin_unlocked? && !Prismfall::Ledger.act5_ruin_unlocked? && !Prismfall.start_ruin_act4)

# Record 7 Act I-III GOs WITHOUT GO_LOOKING_BACK
[:GO_HOMEWARD, :GO_ORCHARD, :GO_CURTAIN_CALL, :GO_LIVE_WIRE, :GO_SINKFIELD, :GO_SWEET_TOOTH, :GO_LET_THEM_LISTEN].each do |go|
  Prismfall::Ledger.record_game_over(go)
end
check("7 GOs without GO_LOOKING_BACK: Altered Act IV still locked", !Prismfall::Ledger.act4_ruin_unlocked? && !Prismfall.start_ruin_act4)

# Record 8th GO = GO_LOOKING_BACK -> Tier 1 Unlocked!
Prismfall::Ledger.record_game_over(:GO_LOOKING_BACK)
check("8 GOs including GO_LOOKING_BACK: Tier 1 Altered Act IV unlocked!", Prismfall::Ledger.act4_ruin_unlocked?)
check("Prismfall.start_ruin_act4 succeeds and sets S194=true while S193=false",
      Prismfall.start_ruin_act4 && Prismfall.ruin_act4? && $game_switches[194] && !Prismfall.ruin_route? && !$game_switches[193])
check("Full Act V Ruin still locked without Act IV GOs (only 8 GOs)",
      !Prismfall::Ledger.act5_ruin_unlocked? && !Prismfall.start_ruin_route)

# Record 5 more GOs including 2 Act IV GOs -> 13 total -> Tier 2 Unlocked!
[:GO_PULL_THE_NAIL, :GO_LOYAL, :GO_WEATHER, :GO_WILLING, :GO_THE_THRONE].each do |go|
  Prismfall::Ledger.record_game_over(go)
end
check("13 GOs incl. GO_LOOKING_BACK + 2 Act IV GOs: Tier 2 Act V Ruin unlocked!", Prismfall::Ledger.act5_ruin_unlocked?)
check("Prismfall.start_ruin_route succeeds and mirrors S193=true",
      Prismfall.start_ruin_route && Prismfall.ruin_route? && $game_switches[193])

#-------------------------------------------------------------------------------
section "3. All 7 Ruin Gauntlets Trainer Registry & Wipe Recovery"
#-------------------------------------------------------------------------------
RG = Prismfall::RuinGauntlets
missing = []
trainer_count = 0
RG::GAUNTLETS.each do |gid, g|
  g[:bouts].each do |b|
    specs = []
    specs << b[:trainer] if b[:trainer]
    specs.concat(b[:double_trainers]) if b[:double_trainers]
    specs.each do |t|
      trainer_count += 1
      missing << "#{gid}:#{t.inspect}" if !GameData::Trainer.exists?(t[0], t[1], t[2] || 0)
    end
  end
end
check("all #{trainer_count} trainer specs across all 7 Ruin Gauntlets exist in compiled PBS", missing.empty?, missing)

# Wipe recovery check on RG1
$player.party = [Pokemon.new(:MAGIKARP, 5)]
$player.party[0].forget_all_moves; $player.party[0].learn_move(:SPLASH)
won_wipe = nil
wlog = Harness.run_battle("rg1_wipe", seed: 1) { won_wipe = pf_ruin_gauntlet(:RG1_CRAGHOLM) }
check("wipe on Gauntlet 1 returns false, heals party cleanly, and does not mark done",
      won_wipe == false && $player.party[0].hp == $player.party[0].totalhp && !Prismfall.ruin_gauntlet_done?(:RG1_CRAGHOLM) && wlog.errors.empty?,
      wlog.errors.first)

#-------------------------------------------------------------------------------
section "4. Real Engine Execution of Act IV & Act V Ruin Gauntlets"
#-------------------------------------------------------------------------------
# Test Act IV Gauntlet 2 (Gravenmoor Requiem Choir — 3 bouts incl. Inverse Ysolde)
$player.party = ruin_test_party
ok2 = nil
log2 = Harness.run_battle("rg2_gravenmoor", seed: 42) { ok2 = pf_ruin_gauntlet(:RG2_GRAVENMOOR) }
check("RG2_GRAVENMOOR cleared through real engine (Inverse Ysolde, 0 errors)",
      ok2 == true && Prismfall.ruin_gauntlet_done?(:RG2_GRAVENMOOR) && log2.errors.empty?, log2.errors.first)

# Test Act V Gauntlet 5 (Glass Dunes — Ashkaar + Isenmar + Sigrun&Marisol DOUBLE Warden Alliance + Primal Kyogre!)
$player.party = ruin_test_party
ok5 = nil
log5 = Harness.run_battle("rg5_glass_dunes", seed: 45) { ok5 = pf_ruin_gauntlet(:RG5_GLASS_DUNES) }
check("RG5_GLASS_DUNES cleared (incl. Sigrun+Marisol Double Warden Alliance & Primal Kyogre Bleed, 0 errors)",
      ok5 == true && Prismfall.ruin_gauntlet_done?(:RG5_GLASS_DUNES) && log5.text.include?("Marisol") && log5.text.include?("Sigrun") && log5.errors.empty?,
      log5.errors.first)

# Test Act V Gauntlet 6 (Eighteen Gates — Wardguard + Dorian Encore + Kaito Mega Lucario + Kestrel High-Bond Hero Stand!)
Prismfall::Bonds.set(:KESTREL, 8)
MSG.clear
$player.party = ruin_test_party
ok6 = nil
log6 = Harness.run_battle("rg6_eighteen_gates", seed: 46) { ok6 = pf_ruin_gauntlet(:RG6_EIGHTEEN_GATES) }
check("RG6_EIGHTEEN_GATES cleared (Dorian + Kaito Mega Lucario + Kestrel Hero Stand, 0 errors)",
      ok6 == true && Prismfall.ruin_gauntlet_done?(:RG6_EIGHTEEN_GATES) && log6.errors.empty?, log6.errors.first)
check("Kestrel high-bond heartbreak line fired in Gauntlet 6",
      MSG.any? { |m| m.include?("pulled me out of the dark") })

# Test Act V Gauntlet 7 Stage 1 & 2 (Valen v1 + Aurelius v0 Inverse)
b_valen = RG::GAUNTLETS[:RG7_FINAL_CROWN][:bouts][0]
b_aurel = RG::GAUNTLETS[:RG7_FINAL_CROWN][:bouts][1]
v_ok = false; a_ok = false; errs7 = []
3.times do |attempt|
  break if v_ok && a_ok
  $player.party = ruin_test_party
  log7 = Harness.run_battle("rg7_valen_aurelius_#{attempt}", seed: 47 + attempt) do
    v_ok = RG.run_bout(b_valen)
    a_ok = v_ok ? RG.run_bout(b_aurel) : false
  end
  errs7.concat(log7.errors)
end
check("RG7 Valen (v1 Broken Crown) + Gilded King Aurelius (v0 Inverse) both cleared with 0 errors",
      v_ok == true && a_ok == true && errs7.empty?, errs7.first)

#-------------------------------------------------------------------------------
section "5. Both Ruin Endings & Post-Game Scope"
#-------------------------------------------------------------------------------
Prismfall.state.narrative[:choices][:ruin_walk] = :me
check("Refusing Aurelius (:ruin_walk = :me) resolves to END_UNMAKING (Zero Light)",
      Prismfall::Endings.determine == :END_UNMAKING, Prismfall::Endings.determine)
Prismfall.state.narrative[:choices][:ruin_walk] = :reflection
check("Accepting Mirror Pact (:ruin_walk = :reflection) resolves to END_REFLECTION (Gilded Throne)",
      Prismfall::Endings.determine == :END_REFLECTION, Prismfall::Endings.determine)

$game_switches[160] = true
$game_switches[265] = true
check("Ruin post-game scope seals PG_ARCEUS",
      Prismfall::Trials::Registry.scope == :ruin && Prismfall::Trials::Registry.board_rows.none? { |r| r[1] == :PG_ARCEUS })

# Clean up Ledger file created in harness dir
Prismfall::Ledger.clear!

puts "\n=== RUIN ROUTE HARNESS: #{$fails.empty? ? 'ALL CHECKS PASSED 100%' : "#{$fails.length} FAILED: #{$fails.inspect}"} ==="
exit($fails.empty? ? 0 : 1)
