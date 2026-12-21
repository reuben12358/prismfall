#===============================================================================
# Prismfall - boss trainer AI checks (Claude, 2026-12-21; plugins/Prismfall Bosses/010_Bosses_TrainerAI.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_boss_ai.rb
#
# Real trainer battles through the real battle code; the player's side is scripted, the boss's side is the AI.
# Every turn the boss's scored choices and its pick are recorded. Checks:
#   pick         Hard: the boss's pick is a top-scoring choice on every turn (v21.1 draws among the top ~5%).
#   second       Standard: when the next-best move scores within the margin, it is used about SECOND_PICK_CHANCE % of
#                the time; never when it is out of the margin. (Reuben: "put the random into standard".)
#   priority     a boss that is slower and KO'd this turn uses its priority attack; not when the hit wouldn't KO it.
#   replacement  after a faint the boss sends in the reserve that is faster and KOs, not the slower one with the bigger
#                super-effective moves that can't KO (v21.1's choice; still made on Casual).
#   prediction   Hard: the player's Pokemon falls to the boss's best attack and can't KO back, so about half the time
#                (at the first such spot) the boss aims at the reserve that would come in; never on Standard.
#   reads        the odds after that follow the player: up for one who always switches out, down for one who never does.
#   lookahead    the one-turn lookahead calls a move lost (KO'd before it acts, a foe's priority move included), a sure KO,
#                a two-hit race won, or a plain trade; it boosts stats against a harmless foe and not into a KO.
#   damage       the estimate the boss decides with is the real damage, within a few %, on fields and through
#                immunities (absorbing abilities, Levitate, Wonder Guard): engine rolls fixed at the top roll.
#   scope        Casual, a low-skill trainer and the player's side keep v21.1's AI.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
load File.join(HARNESS_DIR, "probes.rb")
Harness.new_game_state
$prismfall = Prismfall::SaveState.new if !$prismfall

BOSS_TYPE = :LEADER_DORIAN     # SkillLevel 100
GRUNT_TYPE = :HOLLOW_GRUNT     # SkillLevel 32 / 48
def mk(*a, **k); Harness::Probes.mk(*a, **k); end

# One scripted battle. player_script: per turn a move ID, [:SWITCH, i] or nil (= end). Returns
# { :turns => [{ :choices, :moves, :pick, :probe }], :news => [party indexes sent in, by a faint or a switch], :log, :hp }.
def boss_battle(title, mode:, party:, foe:, script:, field: nil, trainer_type: BOSS_TYPE, seed: 1, top_roll: false,
                probe: nil)
  Prismfall::Difficulty.set(mode)
  $player.badges = Array.new([$player.badges.length, 18].max) { true }   # no disobedience
  $player.party = party
  tr = NPCTrainer.new("Boss", trainer_type)
  tr.party = foe
  rec = { :turns => [], :news => [], :hp => [] }
  setup = proc do |battle|
    rec[:battle] = battle
    if top_roll
      battle.define_singleton_method(:pbRandom) { |x| x - 1 }   # top damage roll, no crits, no misses at 100 acc
    end
    queue = script.dup
    ai = battle.instance_variable_get(:@battleAI)
    ai.define_singleton_method(:pbChooseMove) do |choices|
      rec[:turns] << { :choices => choices.map { |c| c.dup }, :user => @user.battler.name,
                       :moves => @user.battler.moves.map { |m| m.id } }
      rec[:turns].last[:probe] = probe.call(self) if probe
      super(choices)
      ch = @battle.choices[@user.index]
      rec[:turns].last[:pick] = (ch[0] == :UseMove) ? @user.battler.moves[ch[1]].id : ch[0]
    end
    ai.define_singleton_method(:pbDefaultChooseNewEnemy) do |idx|
      if @battle.pbOwnedByPlayer?(idx)   # the scripted player sends in the next one in party order
        nxt = @battle.pbParty(idx).each_index.find { |i| @battle.pbCanSwitchIn?(idx, i) }
        next nxt || -1
      end
      r = super(idx)
      rec[:news] << r
      r
    end
    ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      if @battle.pbOwnedByPlayer?(idx)
        b = @battle.battlers[idx]
        rec[:hp] << b.hp
        step = queue.shift
        if step.nil?
          @battle.decision = 3
        elsif step.is_a?(Array) && step[0] == :SWITCH
          @battle.pbRegisterSwitch(idx, step[1])
        else
          i = b.moves.index { |m| m.id == step } || 0
          @battle.pbRegisterMove(idx, i, false)
        end
        next
      end
      super(idx)
      ch = @battle.choices[idx]
      rec[:news] << ch[1] if ch && ch[0] == :SwitchOut   # a switch it chose for the round also says who comes in
    end
  end
  log = Harness.run_battle(title, :seed => seed, :setup => setup) do
    setBattleRule("field", field || "none")
    setBattleRule("canLose")
    TrainerBattle.start(tr)
  end
  rec[:log] = log
  rec
end

def best_of(turn)
  top = turn[:choices].map { |c| c[1] }.max
  turn[:choices].select { |c| c[1] == top }.map { |c| turn[:moves][c[0]] }
end

RESULTS = []
def check(name, ok, detail)
  RESULTS << [name, ok, detail]
  puts "#{ok ? 'PASS' : 'FAIL'}   #{name}: #{detail}"
end
ERRS = []
def note_errors(rec)
  ERRS.concat(rec[:log].errors.map { |e| "#{rec[:log].title}: #{e[:message] || e.inspect}"[0, 300] })
end

#-------------------------------------------------------------------------------
# pick: Standard boss always takes a top-scoring choice
#-------------------------------------------------------------------------------
def foe_chomp; [mk(:GARCHOMP, 60, :moves => %i[EARTHQUAKE DRAGONCLAW FIREFANG POISONJAB])]; end
def player_snorlax; [mk(:SNORLAX, 100, :moves => %i[SPLASH])]; end
off = 0
stand = { :turns => 0, :top => 0 }
casual = { :turns => 0, :top => 0 }
12.times do |s|
  r = boss_battle("pick hard #{s}", :mode => :HARD, :party => player_snorlax, :foe => foe_chomp,
                  :script => [:SPLASH] * 6, :seed => 100 + s)
  note_errors(r)
  r[:turns].each { |t| stand[:turns] += 1; stand[:top] += 1 if best_of(t).include?(t[:pick]) }
  r = boss_battle("pick casual #{s}", :mode => :CASUAL, :party => player_snorlax, :foe => foe_chomp,
                  :script => [:SPLASH] * 6, :seed => 100 + s)
  note_errors(r)
  r[:turns].each { |t| casual[:turns] += 1; casual[:top] += 1 if best_of(t).include?(t[:pick]) }
end
check("pick", stand[:turns] > 30 && stand[:top] == stand[:turns],
      "Hard boss took a top-scoring move #{stand[:top]}/#{stand[:turns]} turns " \
      "(Casual, v21.1's draw: #{casual[:top]}/#{casual[:turns]})")

#-------------------------------------------------------------------------------
# second: Hard uses the next-best move about 25% of eligible turns, never out of the margin
#-------------------------------------------------------------------------------
elig = 0; second = 0; out_of_margin_bad = 0; hard_turns = 0
100.times do |s|
  r = boss_battle("second standard #{s}", :mode => :STANDARD, :party => player_snorlax, :foe => foe_chomp,
                  :script => [:SPLASH] * 6, :seed => 300 + s)
  note_errors(r)
  r[:turns].each do |t|
    hard_turns += 1
    sorted = t[:choices].sort_by { |c| -c[1] }
    top = sorted[0][1]
    tops = best_of(t)
    nxt = sorted.find { |c| !tops.include?(t[:moves][c[0]]) }
    in_margin = nxt && nxt[1] >= Battle::AI::MOVE_BASE_SCORE && nxt[1] >= top * Prismfall::BossAI::SECOND_PICK_MARGIN
    picked_second = !tops.include?(t[:pick])
    if in_margin
      elig += 1
      second += 1 if picked_second
    elsif picked_second
      out_of_margin_bad += 1
    end
  end
end
share = elig > 0 ? 100.0 * second / elig : 0
check("second", elig >= 120 && share >= 15 && share <= 35 && out_of_margin_bad == 0,
      "Standard: next-best move on #{second}/#{elig} eligible turns (#{share.round}%, aim #{Prismfall::BossAI::SECOND_PICK_CHANCE}%), " \
      "#{out_of_margin_bad} out-of-margin picks, #{hard_turns} turns")

#-------------------------------------------------------------------------------
# priority: slower and KO'd this turn -> priority attack
#-------------------------------------------------------------------------------
def foe_azu; [mk(:AZUMARILL, 40, :moves => %i[PLAYROUGH AQUAJET], :ability => :HUGEPOWER)]; end
pri = { :std => 0, :cas => 0, :ctrl => 0, :n => 0 }
10.times do |s|
  # Lv 100 Dragapult outspeeds and its Shadow Ball KOs the Lv 40 Azumarill from full HP
  r = boss_battle("priority hard #{s}", :mode => :HARD, :foe => foe_azu, :seed => 500 + s, :script => [:SHADOWBALL],
                  :party => [mk(:DRAGAPULT, 100, :moves => %i[SHADOWBALL])])
  note_errors(r)
  pri[:n] += 1
  pri[:std] += 1 if r[:turns][0] && r[:turns][0][:pick] == :AQUAJET
  r = boss_battle("priority casual #{s}", :mode => :CASUAL, :foe => foe_azu, :seed => 500 + s, :script => [:SHADOWBALL],
                  :party => [mk(:DRAGAPULT, 100, :moves => %i[SHADOWBALL])])
  note_errors(r)
  pri[:cas] += 1 if r[:turns][0] && r[:turns][0][:pick] == :AQUAJET
  # control: a Lv 30 Dragapult with Splash can't KO, so Play Rough
  r = boss_battle("priority control #{s}", :mode => :HARD, :foe => foe_azu, :seed => 500 + s, :script => [:SPLASH],
                  :party => [mk(:DRAGAPULT, 50, :moves => %i[SPLASH])])
  note_errors(r)
  pri[:ctrl] += 1 if r[:turns][0] && r[:turns][0][:pick] == :PLAYROUGH
end
check("priority", pri[:std] == pri[:n] && pri[:ctrl] == pri[:n],
      "slower and KO'd: Aqua Jet #{pri[:std]}/#{pri[:n]} (Casual #{pri[:cas]}/#{pri[:n]}); " \
      "not KO'd: Play Rough #{pri[:ctrl]}/#{pri[:n]}")

#-------------------------------------------------------------------------------
# replacement: faster-and-KOs beats slower-and-KO'd-but-super-effective
#-------------------------------------------------------------------------------
def foe_rep
  [mk(:PICHU, 5, :moves => %i[SPLASH]),
   mk(:POLIWRATH, 30, :moves => %i[HYDROPUMP FOCUSBLAST]),
   mk(:LUCARIO, 55, :moves => %i[AURASPHERE]),
   mk(:GARCHOMP, 60, :moves => %i[EARTHQUAKE])]
end
rep = { :std => 0, :cas => 0, :n => 0 }
8.times do |s|
  %i[STANDARD CASUAL].each do |mode|
    r = boss_battle("replacement #{mode} #{s}", :mode => mode, :foe => foe_rep, :seed => 700 + s, :script => [:CRUNCH, nil],
                    :party => [mk(:TYRANITAR, 50, :moves => %i[CRUNCH])])
    note_errors(r)
    first = r[:news].first
    rep[:n] += 1 if mode == :STANDARD
    rep[:std] += 1 if mode == :STANDARD && first == 2
    rep[:cas] += 1 if mode == :CASUAL && first == 2
  end
end
check("replacement", rep[:std] == rep[:n] && rep[:cas] < rep[:n],
      "who replaces the lead vs Tyranitar: Lucario (faster, KOs) #{rep[:std]}/#{rep[:n]} on Standard; " \
      "Casual (v21.1, rates Poliwrath's Focus Blast higher) #{rep[:cas]}/#{rep[:n]}")

#-------------------------------------------------------------------------------
# prediction: Hard aims at the reserve that would come in, about half the time
#-------------------------------------------------------------------------------
def foe_pred; [mk(:GARCHOMP, 60, :moves => %i[EARTHQUAKE FIREFANG DRAGONCLAW])]; end
def player_pred; [mk(:ARCANINE, 45, :moves => %i[BITE]), mk(:SKARMORY, 50, :moves => %i[SPLASH])]; end
pred = { :hard => 0, :std => 0, :n => 0 }
40.times do |s|
  r = boss_battle("prediction hard #{s}", :mode => :HARD, :party => player_pred, :foe => foe_pred, :seed => 900 + s,
                  :script => [:BITE, nil])
  note_errors(r)
  pred[:n] += 1
  pred[:hard] += 1 if r[:turns][0] && r[:turns][0][:pick] == :FIREFANG
  r = boss_battle("prediction std #{s}", :mode => :STANDARD, :party => player_pred, :foe => foe_pred, :seed => 900 + s,
                  :script => [:BITE, nil])
  note_errors(r)
  pred[:std] += 1 if r[:turns][0] && r[:turns][0][:pick] == :FIREFANG
end
pshare = 100.0 * pred[:hard] / [pred[:n], 1].max
check("prediction", pshare >= 30 && pshare <= 70 && pred[:std] == 0,
      "Arcanine (falls to Earthquake, can't KO back) with Skarmory behind: Hard aims Fire Fang at the Skarmory " \
      "#{pred[:hard]}/#{pred[:n]} (#{pshare.round}%, aim #{Prismfall::BossAI::PREDICT_CHANCE}%); Standard #{pred[:std]}/#{pred[:n]}")

#-------------------------------------------------------------------------------
# reads: the prediction's odds follow what the player does in danger
#-------------------------------------------------------------------------------
def reads_of(r); r[:battle] && r[:battle].instance_variable_get(:@prismfall_reads); end
sw = { :ok => 0, :n => 0, :info => [] }
st = { :ok => 0, :n => 0, :info => [] }
6.times do |s|
  # always switches out of the danger spot (Arcanine out, Skarmory in, and back)
  r = boss_battle("reads switcher #{s}", :mode => :HARD, :foe => foe_pred, :seed => 1100 + s,
                  :party => player_pred, :script => [[:SWITCH, 1], [:SWITCH, 0], [:SWITCH, 1], [:SWITCH, 0], [:SWITCH, 1], nil])
  note_errors(r)
  rd = reads_of(r)
  sw[:n] += 1
  sw[:info] << (rd ? "#{rd[:switched]}/#{rd[:spots]}" : "none")
  sw[:ok] += 1 if rd && rd[:spots] >= 2 && rd[:switched] == rd[:spots] && Prismfall::BossAI.predict_chance(r[:battle]) >= 75
  # never switches: three Arcanine stay in and fall, Skarmory last
  r = boss_battle("reads stayer #{s}", :mode => :HARD, :foe => foe_pred, :seed => 1200 + s,
                  :party => [mk(:ARCANINE, 45, :moves => %i[BITE]), mk(:ARCANINE, 45, :moves => %i[BITE]),
                             mk(:ARCANINE, 45, :moves => %i[BITE]), mk(:SKARMORY, 50, :moves => %i[SPLASH])],
                  :script => [:BITE] * 4)
  note_errors(r)
  rd = reads_of(r)
  st[:n] += 1
  st[:info] << (rd ? "#{rd[:switched]}/#{rd[:spots]}" : "none")
  st[:ok] += 1 if rd && rd[:spots] >= 2 && rd[:switched] == 0 && Prismfall::BossAI.predict_chance(r[:battle]) <= 34
end
check("reads", sw[:ok] == sw[:n] && st[:ok] == st[:n],
      "a player who switches out of every danger spot: #{sw[:info].join(' ')} (switched/spots) -> odds up to 75%+ " \
      "#{sw[:ok]}/#{sw[:n]}; one who never does: #{st[:info].join(' ')} -> odds down to a third or less #{st[:ok]}/#{st[:n]}")

#-------------------------------------------------------------------------------
# lookahead: how a move plays out this turn, and set-up safety
#-------------------------------------------------------------------------------
la_probe = proc do |mv|
  proc do |ai|
    tgt = nil
    ai.each_foe_battler(ai.user.side) { |x, _i| tgt ||= x }
    m = ai.user.battler.moves.find { |x| x.id == mv }
    Prismfall::BossAI.outcome(ai, ai.user, tgt, m)
  end
end
LA_CASES = [
  ["Earthquake vs a Mamoswine whose Ice Shard KOs first", :GARCHOMP, 60, :EARTHQUAKE, :MAMOSWINE, 80, %i[ICESHARD],     :lost],
  ["a slower Abomasnow whose Ice Beam would KO: Fire Fang lands first", :GARCHOMP, 60, :FIREFANG, :ABOMASNOW, 60, %i[ICEBEAM], :ko, :SOUNDPROOF],
  ["a slower Mamoswine whose Icicle Crash KOs after: Earthquake trades", :GARCHOMP, 60, :EARTHQUAKE, :MAMOSWINE, 50, %i[ICICLECRASH], :trade],
  ["Earthquake KOs Heatran",                               :GARCHOMP, 60, :EARTHQUAKE, :HEATRAN,   50, %i[SPLASH],       :ko],
  ["Earthquake 2HKOs a Snorlax that can't hurt back",      :GARCHOMP, 60, :EARTHQUAKE, :SNORLAX,   50, %i[SPLASH],       :race_win],
  ["Dragon Claw needs three hits on a Lv 100 Snorlax",     :GARCHOMP, 60, :DRAGONCLAW, :SNORLAX,  100, %i[SPLASH],       :trade]
]
la_lines = []
la_ok = 0
LA_CASES.each do |label, asp, alv, mv, dsp, dlv, dmoves, want, dab|
  r = boss_battle("lookahead #{label}", :mode => :STANDARD, :seed => 1, :script => [dmoves[0], nil],
                  :foe => [mk(asp, alv, :moves => [mv])], :party => [mk(dsp, dlv, :moves => dmoves, :ability => dab)], :probe => la_probe.call(mv))
  note_errors(r)
  got = r[:turns][0] && r[:turns][0][:probe]
  la_ok += 1 if got == want
  la_lines << "#{label}: #{got.inspect}#{got == want ? '' : " (want #{want.inspect})"}"
end
la_lines.each { |l| puts "         #{l}" }
check("lookahead", la_ok == LA_CASES.length, "#{la_ok}/#{LA_CASES.length} outcomes right")

def foe_dnite; [mk(:DRAGONITE, 60, :moves => %i[DRAGONDANCE DRAGONCLAW])]; end
setup = { :safe => 0, :threat => 0, :n => 0, :safe_off => 0, :threat_off => 0 }
8.times do |s|
  [false, true].each do |off|
    $prismfall_lookahead_off = off
    r = boss_battle("setup safe #{s}", :mode => :HARD, :foe => foe_dnite, :seed => 1300 + s, :script => [:SPLASH, nil],
                    :party => [mk(:SNORLAX, 100, :moves => %i[SPLASH])])
    note_errors(r)
    setup[off ? :safe_off : :safe] += 1 if r[:turns][0] && r[:turns][0][:pick] == :DRAGONDANCE
    # a slower Mamoswine whose Icicle Crash KOs Dragonite after it moves: boosting first is a waste
    r = boss_battle("setup threat #{s}", :mode => :HARD, :foe => foe_dnite, :seed => 1300 + s, :script => [:ICICLECRASH, nil],
                    :party => [mk(:MAMOSWINE, 55, :moves => %i[ICICLECRASH])])
    note_errors(r)
    setup[off ? :threat_off : :threat] += 1 if r[:turns][0] && r[:turns][0][:pick] == :DRAGONDANCE
  end
  setup[:n] += 1
end
$prismfall_lookahead_off = nil
check("setup", setup[:safe] == setup[:n] && setup[:threat] == 0,
      "Dragon Dance against a harmless Snorlax #{setup[:safe]}/#{setup[:n]} (without the lookahead #{setup[:safe_off]}/#{setup[:n]}); " \
      "against a Mamoswine that KOs it this turn #{setup[:threat]}/#{setup[:n]} (without #{setup[:threat_off]}/#{setup[:n]})")

#-------------------------------------------------------------------------------
# damage: the estimate vs the real hit (top roll, no crit)
#-------------------------------------------------------------------------------
CASES = [
  ["Earthquake on Heatran",            :GARCHOMP, 60, :EARTHQUAKE, nil,          :HEATRAN,  55, nil,           nil],
  ["Dragon Claw, Dragon's Den",        :DRAGONITE, 60, :DRAGONCLAW, nil,         :SNORLAX,  60, nil,           :DRAGONS_DEN],
  ["Shadow Ball, Hollow Cathedral",    :GENGAR,   60, :SHADOWBALL, nil,          :SNORLAX,  60, nil,           :HOLLOW_CATHEDRAL],
  ["Hyper Voice with Pixilate",        :SYLVEON,  60, :HYPERVOICE, :PIXILATE,    :HYDREIGON, 60, nil,          nil],
  ["Flamethrower, Volcanic",           :ARCANINE, 60, :FLAMETHROWER, nil,        :SNORLAX,  60, nil,           :VOLCANIC],
  ["Thunderbolt into Volt Absorb",     :JOLTEON,  60, :THUNDERBOLT, nil,         :LANTURN,  60, :VOLTABSORB,   nil],
  ["Earthquake into Levitate",         :GARCHOMP, 60, :EARTHQUAKE, nil,          :BRONZONG, 60, :LEVITATE,     nil],
  ["Surf into Wonder Guard",           :VAPOREON, 60, :SURF,       nil,          :SHEDINJA, 60, nil,           nil],
  ["Shadow Ball into Wonder Guard",    :GENGAR,   60, :SHADOWBALL, nil,          :SHEDINJA, 60, nil,           nil]
]
dmg_ok = 0
dmg_lines = []
CASES.each do |label, asp, alv, mv, aab, dsp, dlv, dab, field|
  hit = nil
  probe = proc do |ai|
    b = ai.user.battler
    m = b.moves.find { |x| x.id == mv }
    tgt = nil
    ai.each_foe_battler(ai.user.side) { |x, _i| tgt ||= x }
    # the engine's own number for the hit: damageState.calcDamage at the first HP loss (uncapped by the HP left)
    tb = tgt.battler
    tb.define_singleton_method(:pbReduceHP) do |amt, *rest|
      hit ||= @damageState.calcDamage
      super(amt, *rest)
    end
    ai.prismfall_damage_of(ai.user, tgt, m)
  end
  r = boss_battle("damage #{label}", :mode => :STANDARD, :field => field, :top_roll => true, :seed => 1,
                  :foe => [mk(asp, alv, :moves => [mv], :ability => aab)],
                  :party => [mk(dsp, dlv, :moves => %i[SPLASH], :ability => dab)],
                  :script => [:SPLASH, nil], :probe => probe)
  note_errors(r)
  est = r[:turns][0] && r[:turns][0][:probe]
  real = r[:turns][0] ? (hit || 0) : nil
  ok = if est.nil? || real.nil? then false
       elsif real == 0 then est == 0
       else (est - real).abs <= [real * 0.05, 2].max
       end
  dmg_ok += 1 if ok
  dmg_lines << "#{label}: estimate #{est.inspect}, real #{real.inspect}#{ok ? '' : ' MISMATCH'}"
end
dmg_lines.each { |l| puts "         #{l}" }
check("damage", dmg_ok == CASES.length, "#{dmg_ok}/#{CASES.length} estimates within 5% of the real hit")

#-------------------------------------------------------------------------------
# scope: Casual, a low-skill trainer and the player's side are not "boss AI"
#-------------------------------------------------------------------------------
scope = []
probe = proc { |ai| Prismfall::BossAI.active?(ai) }
r = boss_battle("scope standard boss", :mode => :STANDARD, :party => player_snorlax, :foe => foe_chomp, :script => [:SPLASH, nil], :probe => probe)
scope << ["Standard boss", r[:turns][0] && r[:turns][0][:probe], true]
r = boss_battle("scope hard boss", :mode => :HARD, :party => player_snorlax, :foe => foe_chomp, :script => [:SPLASH, nil], :probe => probe)
scope << ["Hard boss", r[:turns][0] && r[:turns][0][:probe], true]
r = boss_battle("scope casual boss", :mode => :CASUAL, :party => player_snorlax, :foe => foe_chomp, :script => [:SPLASH, nil], :probe => probe)
scope << ["Casual boss", r[:turns][0] && r[:turns][0][:probe], false]
r = boss_battle("scope hard grunt", :mode => :HARD, :party => player_snorlax, :foe => foe_chomp, :script => [:SPLASH, nil], :probe => probe,
                :trainer_type => GRUNT_TYPE)
scope << ["Hard grunt", r[:turns][0] && r[:turns][0][:probe], false]
# the player's side: the harness's model player (skill 100) on Hard
Prismfall::Difficulty.set(:HARD)
side0 = nil
$player.party = player_snorlax
tr = NPCTrainer.new("Boss", BOSS_TYPE); tr.party = foe_chomp
log = Harness.run_battle("scope player side", :seed => 3, :setup => proc { |battle|
  ai = battle.instance_variable_get(:@battleAI)
  ai.define_singleton_method(:pbChooseMove) do |choices|
    side0 = Prismfall::BossAI.active?(self) if @battle.pbOwnedByPlayer?(@user.index) && side0.nil?
    super(choices)
  end
  n = 0
  battle.define_singleton_method(:pbCommandPhase) { n += 1; @decision = 3 if n > 2; super() if n <= 2 }
}) { setBattleRule("canLose"); TrainerBattle.start(tr) }
ERRS.concat(log.errors.map { |e| "scope player side: #{e[:message] || e.inspect}"[0, 300] })
scope << ["the player's own side", side0, false]
scope_ok = scope.all? { |_n, got, want| got == want }
check("scope", scope_ok, scope.map { |n, got, want| "#{n} #{got.inspect}#{got == want ? '' : " (want #{want})"}" }.join(", "))

check("no exceptions", ERRS.empty?, ERRS.empty? ? "0" : ERRS.first(5).join(" | "))
failed = RESULTS.count { |_n, ok, _d| !ok }
puts "#{RESULTS.length - failed}/#{RESULTS.length} boss-AI checks passed#{failed > 0 ? " (#{failed} failed)" : ''}"
exit(failed == 0 ? 0 : 1)
