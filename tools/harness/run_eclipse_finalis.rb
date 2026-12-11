#===============================================================================
# Prismfall Field Effects - headless test of :ECLIPSE_FINALIS (Eclipse Finalis).
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_eclipse_finalis.rb
# Exercises every rule of the field (third version, 2026-12-10: the Eclipsed status on the clock) through the real
# Essentials v21.1 battle engine, both sides scripted move by move:
#   1. The Clock: Penumbra 2 / Totality 2 / Diamond Ring 1, its messages, the HUD accessor.
#   2. Syzygy: attacker + move + target of one type = super effective (and only then).
#   3. Totality: everything that can be Eclipsed is: the second type is gone (types, grounding, weaknesses, STAB).
#   4. An Eclipsed Pokemon cannot guard against slicing moves; other moves and other Pokemon are guarded as usual.
#   5. Diamond Ring: every stat change burns away; every hit that round is a critical hit.
#   6. Magical Seed: +1 Def / +1 Sp. Def and a corona that keeps stat changes through the flare.
#   7. The AI plans around the clock and the shadow; AI-vs-AI battles on the field finish cleanly.
#   8. The Eclipsed status: who gets it, who cannot, what it does, what feeds on it, what lifts it. No sunlight.
#   9. The fade: an Eclipsed Pokemon loses a random stat stage every round; what stops it; the flare gives it back.
#  10. Moves that live on sunlight starve in Totality and drink the flare in the Diamond Ring's round.
#  11. Single moves and abilities: Black Hole Eclipse, Sucker Punch, Hex, Phantom Force, Night Shade, moon moves,
#      Substitute, Safeguard, Flash and Illuminate in a double battle.
#===============================================================================
require "fileutils"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

OUT = ENV["PRISM_OUT"]
FileUtils.mkdir_p(OUT) if OUT && !OUT.empty?
TRANSCRIPT = []
RESULTS = []

def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false, detail.to_s]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

def section(title)
  RESULTS << [title, nil, ""]
  puts "", "== #{title}"
end


def mk(species, level, moves, item = nil, ability: nil)
  p = Pokemon.new(species, level)
  GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
  p.forget_all_moves
  moves.each { |m| p.learn_move(m) }
  p.item = item if item
  p.nature = :HARDY
  p.ability_index = 0
  p.ability = ability if ability
  p.calc_stats
  p.heal
  p
end

def god(pkmn, hp: 60_000, speed: 999)
  pkmn.instance_variable_set(:@totalhp, hp)
  pkmn.instance_variable_set(:@hp, hp)
  pkmn.instance_variable_set(:@speed, speed)
  pkmn
end

def fresh
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new
  Prismfall.record_starter(:CHARMANDER) if Prismfall.respond_to?(:record_starter)
  $PokemonEncounters = PokemonEncounters.new
  $player.badges = Array.new(18, true)
  Prismfall.state.level_cap_override = 100
  Prismfall.set_difficulty(:STANDARD)
end

def foe_trainer(party)
  tr = NPCTrainer.new("Tester", :YOUNGSTER)
  tr.party = party
  tr.items = []
  tr
end


def run(title, setup)
  log = Harness.run_battle(title, :seed => 7, :setup => setup) { yield }
  TRANSCRIPT << "" << log.text
  log.errors.each { |e| check("no engine error in '#{title}'", false, "#{e[:class]}: #{e[:message]} #{e[:backtrace].first(3).join(' ')}") }
  log
end

def ratio(a, b); (b && b > 0 && a) ? (a.to_f / b) : 0; end
def near(x, want, tol = 0.04); (x - want).abs <= tol * [want, 1].max; end

# One battle with BOTH sides scripted: mine/theirs are Pokemon, my_moves/their_moves
# one move per round. Rolls are fixed (pbRandom(x) = x/2: no random crits, no
# misses, the middle damage roll). Returns [rows, log]; a row is taken after
# every round: [damage to me, damage to them, *whatever the block returns].
def duel(title, mine, theirs, my_moves, their_moves, field: :ECLIPSE_FINALIS, at_start: nil, &snap)
  fresh
  $player.party = [mine]
  rows = []
  plan = { 0 => my_moves.dup, 1 => their_moves.dup }
  hp   = nil
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| x / 2 }
    started = false
    ai = battle.instance_variable_get(:@battleAI)
    ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      if !started
        started = true
        hp = [@battle.battlers[0].hp, @battle.battlers[1].hp]
        at_start&.call(@battle)
      end
      mv = plan[idx & 1].shift
      if mv.nil?
        @battle.decision = 3
        next
      end
      b.moves.each { |m| m.pp = m.total_pp if m }
      i = b.moves.index { |m| m.id == mv }
      if !i
        b.moves[0] = Battle::Move.from_pokemon_move(@battle, Pokemon::Move.new(mv))
        i = 0
      end
      @battle.pbRegisterMove(idx, i, false)
    end
    battle.define_singleton_method(:pbEndOfRoundPhase) do
      ret = super()
      now = [battlers[0].hp, battlers[1].hp]
      rows << [hp[0] - now[0], hp[1] - now[1]] + Array(snap ? snap.call(self) : nil)
      hp = now
      ret
    end
  end
  log = run(title, setup) do
    setBattleRule("canLose"); setBattleRule("field", field)
    TrainerBattle.start_core(foe_trainer([theirs]))
  end
  [rows, log]
end

# Both test Pokemon have Clear Body unless a check names another ability: the fade (section 9) lowers a stat of
# every Eclipsed Pokemon each round, and sections 1-8 measure one rule at a time.
def wall(species = :WAILORD, moves = [:SPLASH], item = nil, ability: :CLEARBODY)
  god(mk(species, 50, moves, item, ability: ability), :speed => 1)
end

def striker(species, moves, item = nil, ability: :CLEARBODY)
  god(mk(species, 100, moves, item, ability: ability))
end

# One round of a double battle: `at_start` runs before the first move, battler 0 uses `move`, everything else
# Splashes, `after` runs at the end of the round. Returns the log.
def double_round(title, mine, theirs, move, at_start, &after)
  fresh
  $player.party = mine
  setup = lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| x / 2 }
    started = false
    rounds = 0
    ai = battle.instance_variable_get(:@battleAI)
    ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      if !started
        started = true
        at_start&.call(@battle)
      end
      if rounds >= 1
        @battle.decision = 3
        next
      end
      want = (idx == 0) ? move : :SPLASH
      i = b.moves.index { |m| m.id == want }
      if !i
        b.moves[0] = Battle::Move.from_pokemon_move(@battle, Pokemon::Move.new(want))
        i = 0
      end
      @battle.pbRegisterMove(idx, i, false)
    end
    battle.define_singleton_method(:pbEndOfRoundPhase) do
      ret = super()
      rounds += 1
      after&.call(self)
      ret
    end
  end
  run(title, setup) do
    setBattleRule("canLose"); setBattleRule("double"); setBattleRule("field", :ECLIPSE_FINALIS)
    TrainerBattle.start_core(foe_trainer(theirs))
  end
end

# Damage of the first hit of `move` on the field, divided by the same hit on no field.
def field_ratio(attacker, move, target)
  on,  log = duel("Eclipse: #{attacker} #{move} into #{target}", striker(attacker, [move]), wall(target), [move], [:SPLASH])
  off, _   = duel("No field: #{attacker} #{move} into #{target}", striker(attacker, [move]), wall(target), [move], [:SPLASH], field: :NONE)
  [ratio(on[0][1], off[0][1]).round(3), log]
end

#-------------------------------------------------------------------------------
section("1. The Clock")
clock_rows, clock_log = duel("Eclipse: seven quiet rounds", striker(:MEW, [:SPLASH]), wall, [:SPLASH] * 7, [:SPLASH] * 7) { |b|
  c = FieldEffects.eclipse_clock(b)
  [c[:phase], c[:position], c[:rounds_left], c[:next], c[:to_flare]]
}
seq = clock_rows.map { |r| r[2..] }
check("Phase of the round that follows rounds 1-7: Penumbra, Totality x2, Diamond Ring, Penumbra x2, Totality",
      seq.map { |r| r[0] } == [:penumbra, :totality, :totality, :ring, :penumbra, :penumbra, :totality], seq.map { |r| r[0] }.inspect)
check("Clock position runs 1,2,3,4,0,1,2", seq.map { |r| r[1] } == [1, 2, 3, 4, 0, 1, 2], seq.map { |r| r[1] }.inspect)
check("Rounds left in the phase: 1,2,1,1,2,1,2", seq.map { |r| r[2] } == [1, 2, 1, 1, 2, 1, 2], seq.map { |r| r[2] }.inspect)
check("Next phase: Totality, Ring, Ring, Penumbra, Totality, Totality, Ring",
      seq.map { |r| r[3] } == [:totality, :ring, :ring, :penumbra, :totality, :totality, :ring], seq.map { |r| r[3] }.inspect)
check("Rounds to the flare: 3,2,1,5,4,3,2", seq.map { |r| r[4] } == [3, 2, 1, 5, 4, 3, 2], seq.map { |r| r[4] }.inspect)
[["field intro", "Eclipse Finalis closes around the battlefield"],
 ["Penumbra at the start", "Penumbra. The shadow has only begun to cross the sun."],
 ["Totality called a round ahead", "Totality falls next round!"],
 ["Totality", "Totality! The sun is gone"],
 ["Diamond Ring called a round ahead", "The Diamond Ring flares next round!"],
 ["Diamond Ring", "The Diamond Ring flares!"],
 ["every hit a critical hit", "every blow this round will be a critical hit"],
 ["back to Penumbra", "The light fades, and the shadow starts across the sun once more."]].each do |what, text|
  check("Message: #{what}", clock_log.text.include?(text), text)
end
check("With no stat changes on the field the flare burns nothing (no message)",
      !clock_log.text.include?("burned away"), "")
check("Seven quiet rounds: nobody took damage", clock_rows.all? { |r| r[0] == 0 && r[1] == 0 }, clock_rows.map { |r| r[0, 2] }.inspect)
off_clock = :unset
duel("No field: the clock does not exist", striker(:MEW, [:SPLASH]), wall, [:SPLASH], [:SPLASH], field: :NONE,
     at_start: proc { |b| off_clock = FieldEffects.eclipse_clock(b) })
check("FieldEffects.eclipse_clock is nil off the field", off_clock.nil?, off_clock.inspect)

#-------------------------------------------------------------------------------
section("2. Syzygy")
[[:SCIZOR,    :IRONHEAD,  :SKARMORY, 4.0, "Steel user, Steel move, Steel target: resisted -> super effective (x4 of no field)"],
 [:BLASTOISE, :SURF,      :WAILORD,  4.0, "Water into Water: resisted -> super effective (x4)"],
 [:MEW,       :PSYCHIC,   :MEW,      4.0, "Psychic into Psychic: resisted -> super effective (x4)"],
 [:SNORLAX,   :TACKLE,    :BLISSEY,  2.0, "Normal into Normal: neutral -> super effective (x2)"],
 [:GARCHOMP,  :DRAGONCLAW, :DRATINI, 1.0, "Dragon into Dragon was already super effective: unchanged"],
 [:MEW,       :IRONHEAD,  :SKARMORY, 1.0, "A Psychic-type using a Steel move on a Steel target: no alignment, unchanged"],
 [:SCIZOR,    :IRONHEAD,  :WAILORD,  1.0, "A Steel-type using a Steel move on a Water target: no alignment, unchanged"],
 [:SCIZOR,    :TACKLE,    :SKARMORY, 1.0, "Two Steel-types and a Normal move: no alignment, unchanged"]].each do |atk, mv, tgt, want, why|
  got, = field_ratio(atk, mv, tgt)
  check("#{why}", near(got, want), "#{atk} #{mv} -> #{tgt}: x#{got}, wanted x#{want}")
end
syz_rows, syz_log = duel("Eclipse: five aligned hits", striker(:BLASTOISE, [:SURF]), wall, [:SURF] * 2, [:SPLASH] * 2)
check("Syzygy is called out and the hit reads as super effective",
      syz_log.text.include?("Syzygy! ") && syz_log.text.include?("super effective"), "")
many_rows, many_log = duel("Eclipse: Syzygy call-outs stop after two", striker(:SNORLAX, [:TACKLE]), wall(:BLISSEY), [:TACKLE] * 5, [:SPLASH] * 5)
check("The Syzygy call-out is shown twice, then left out", many_log.text.scan("Syzygy! ").length == 2,
      many_log.text.scan("Syzygy! ").length)

#-------------------------------------------------------------------------------
section("3. Totality: the second type is swallowed")
tot_rows, tot_log = duel("Eclipse: Earthquake into Salamence for six rounds",
                         striker(:GARCHOMP, [:EARTHQUAKE]), wall(:SALAMENCE), [:EARTHQUAKE] * 6, [:SPLASH] * 6) { |b|
  foe = b.battlers[1]
  [foe.pbTypes.dup, foe.airborne?, b.battlers[0].pbTypes.dup, foe.types.dup]
}
dmg = tot_rows.map { |r| r[1] }
check("Earthquake cannot touch Dragon/Flying Salamence in Penumbra (rounds 1-2)", dmg[0] == 0 && dmg[1] == 0, dmg.inspect)
check("In Totality (rounds 3-4) Salamence is a grounded pure Dragon and Earthquake lands", dmg[2] > 0 && dmg[3] > 0, dmg.inspect)
check("In the Diamond Ring and the next Penumbra (rounds 5-6) it flies again", dmg[4] == 0 && dmg[5] == 0, dmg.inspect)
check("pbTypes after rounds 1-5: both, Dragon, Dragon, both, both",
      tot_rows.first(5).map { |r| r[2] } == [[:DRAGON, :FLYING], [:DRAGON], [:DRAGON], [:DRAGON, :FLYING], [:DRAGON, :FLYING]],
      tot_rows.first(5).map { |r| r[2] }.inspect)
check("airborne? follows it: true, false, false, true, true",
      tot_rows.first(5).map { |r| r[3] } == [true, false, false, true, true], tot_rows.first(5).map { |r| r[3] }.inspect)
check("The attacker loses its second type too (Dragon/Ground Garchomp -> Dragon)",
      tot_rows[1][4] == [:DRAGON] && tot_rows[0][4] == [:DRAGON, :GROUND], [tot_rows[0][4], tot_rows[1][4]].inspect)
check("The Pokemon's real types are never rewritten", tot_rows.all? { |r| r[5] == [:DRAGON, :FLYING] }, tot_rows.map { |r| r[5] }.uniq.inspect)

stab_rows, = duel("Eclipse: Salamence Wing Attack into Wailord", striker(:SALAMENCE, [:WINGATTACK]), wall, [:WINGATTACK] * 5, [:SPLASH] * 5)
sd = stab_rows.map { |r| r[1] }
check("STAB goes with the type: Salamence's Flying move loses its x1.5 in Totality",
      near(ratio(sd[0], sd[2]), 1.5) && near(ratio(sd[1], sd[3]), 1.5), sd.inspect)

weak_rows, = duel("Eclipse: Flamethrower into Scizor", striker(:MEW, [:FLAMETHROWER]), wall(:SCIZOR), [:FLAMETHROWER] * 5, [:SPLASH] * 5)
wd = weak_rows.map { |r| r[1] }
check("A double weakness halves: Bug/Steel Scizor takes x2 from Fire in Totality instead of x4",
      near(ratio(wd[2], wd[0]), 0.5) && near(ratio(wd[3], wd[1]), 0.5), wd.inspect)

mono_rows, = duel("Eclipse: Thunderbolt into Wailord", striker(:MEW, [:THUNDERBOLT]), wall, [:THUNDERBOLT] * 4, [:SPLASH] * 4) { |b| [b.battlers[1].pbTypes.dup] }
md = mono_rows.map { |r| r[1] }
check("A single-type Pokemon is untouched by Totality", md.uniq.length == 1 && mono_rows.all? { |r| r[2] == [:WATER] }, md.inspect)

#-------------------------------------------------------------------------------
section("4. An Eclipsed Pokemon cannot guard against a blade")
guard_plan = [:SPLASH, :PROTECT, :SPLASH, :PROTECT, :SPLASH]
slice_rows, slice_log = duel("Eclipse: Psycho Cut into Protect", striker(:MEW, [:PSYCHOCUT]), wall(:WAILORD, [:SPLASH, :PROTECT]),
                             [:PSYCHOCUT] * 5, guard_plan)
sl = slice_rows.map { |r| r[1] }
check("Protect stops Psycho Cut while its user is not Eclipsed (Penumbra, round 2)", sl[0] > 0 && sl[1] == 0, sl.inspect)
check("Protect does not stop Psycho Cut once its user is Eclipsed (Totality, round 4)", sl[3] > 0 && sl[3] == sl[2], sl.inspect)
check("A slicing move feeds on the Eclipsed target: x1.3 in Totality", near(ratio(sl[2], sl[0]), 1.3), sl.inspect)
check("The pierced guard is called out", slice_log.text.include?("came out of the dark, past every guard!"), "")
blunt_rows, blunt_log = duel("Eclipse: Flamethrower into Protect", striker(:MEW, [:FLAMETHROWER]), wall(:WAILORD, [:SPLASH, :PROTECT]),
                             [:FLAMETHROWER] * 5, guard_plan)
bl = blunt_rows.map { |r| r[1] }
check("A move that is not a slicing move is still blocked in Totality", bl[1] == 0 && bl[3] == 0 && bl[2] > 0, bl.inspect)
check("...does not feed on the shadow (same damage in Totality) and gets no blade message",
      bl[2] == bl[0] && !blunt_log.text.include?("came out of the dark") && !blunt_log.text.include?("fed on the shadow"), bl.inspect)
ks_rows, ks_log = duel("Eclipse: Leaf Blade into a Water-type's King's Shield", striker(:MEW, [:LEAFBLADE], nil, ability: :SYNCHRONIZE),
                       wall(:WAILORD, [:SPLASH, :KINGSSHIELD]),
                       [:LEAFBLADE] * 3, [:KINGSSHIELD, :SPLASH, :KINGSSHIELD]) { |b|
  [b.battlers[0].stages[:ATTACK], FieldEffects.eclipse_clock(b)[:eclipsed]]
}
check("King's Shield in Penumbra (round 1): no damage, the contact costs the attacker Attack, and the shield's shadow Eclipses it",
      ks_rows[0][1] == 0 && ks_rows[0][2] < 0 && ks_rows[0][3] == [0] && ks_log.text.include?("Mew was eclipsed!"),
      ks_rows.map { |r| r[1, 3] }.inspect)
check("King's Shield of an Eclipsed Pokemon (Totality, round 3): the blade lands and the shield does nothing",
      ks_rows[2][1] > 0 && ks_rows[2][2] == ks_rows[1][2], ks_rows.map { |r| r[1, 2] }.inspect)
gh_rows, = duel("Eclipse: Psycho Cut into Aegislash's King's Shield", striker(:MEW, [:PSYCHOCUT]), wall(:AEGISLASH, [:SPLASH, :KINGSSHIELD]),
                [:PSYCHOCUT] * 4, [:SPLASH, :SPLASH, :KINGSSHIELD, :SPLASH]) { |b| [b.battlers[1].pbTypes.dup, FieldEffects.eclipse_clock(b)[:eclipsed]] }
check("A Ghost-type is never Eclipsed: Aegislash's King's Shield holds in Totality (round 3) and it keeps both types",
      gh_rows[2][1] == 0 && gh_rows[1][2] == [:STEEL, :GHOST] && gh_rows[2][2] == [:STEEL, :GHOST] && !gh_rows[1][3].include?(1),
      gh_rows.map { |r| [r[1], r[2], r[3]] }.inspect)
flagless = [:SLASH, :LEAFBLADE, :PSYCHOCUT, :SACREDSWORD, :XSCISSOR, :AIRSLASH].reject { |m|
  FieldEffects::Eclipse.cutting?(Battle::Move.from_pokemon_move(nil, Pokemon::Move.new(m)))
}
check("The older slicing moves count on either base project, flag or no flag", flagless.empty?, flagless.inspect)
check("Tackle, Crunch, Shadow Claw and Iron Head are not blades; neither is a status move",
      [:TACKLE, :CRUNCH, :SHADOWCLAW, :IRONHEAD, :SWORDSDANCE].none? { |m|
        FieldEffects::Eclipse.cutting?(Battle::Move.from_pokemon_move(nil, Pokemon::Move.new(m)))
      }, "")

#-------------------------------------------------------------------------------
section("5. Diamond Ring")
ring_rows, ring_log = duel("Eclipse: boosts and drops up to the flare",
                           striker(:MEW, [:SWORDSDANCE, :SCREECH, :SPLASH]), wall(:WAILORD, [:AMNESIA, :SPLASH], nil, ability: :OBLIVIOUS),
                           [:SWORDSDANCE, :SCREECH, :SPLASH, :SPLASH, :SWORDSDANCE, :SPLASH],
                           [:AMNESIA, :SPLASH, :SPLASH, :SPLASH, :SPLASH, :SPLASH]) { |b|
  [b.battlers[0].stages[:ATTACK], b.battlers[1].stages[:SPECIAL_DEFENSE], b.battlers[1].stages[:DEFENSE]]
}
st = ring_rows.map { |r| r[2..] }
check("Stat changes stand through Penumbra and Totality (after rounds 1-3: +2 Atk, +2 Sp. Def, -2 Def)",
      st[0] == [2, 2, 0] && st[1] == [2, 2, -2] && st[2] == [2, 2, -2], st.inspect)
check("The flare at the end of round 4 burns raised and lowered stats on both sides to 0", st[3] == [0, 0, 0], st.inspect)
check("A boost made during the Diamond Ring round stands again (round 5 Swords Dance: +2 after rounds 5 and 6)",
      st[4] == [2, 0, 0] && st[5] == [2, 0, 0], st.inspect)
check("Message: every stat change burned away", ring_log.text.include?("Every stat change on the field burned away!"), "")

crit_rows, crit_log = duel("Eclipse: Tackle every round", striker(:MEW, [:TACKLE]), wall, [:TACKLE] * 6, [:SPLASH] * 6) { |b|
  [b.battlers[1].damageState.critical ? true : false]
}
cr = crit_rows.map { |r| r[2] }
cd = crit_rows.map { |r| r[1] }
check("Only the Diamond Ring round (5) is a critical hit: F F F F T F", cr == [false, false, false, false, true, false], cr.inspect)
check("That hit does x1.5 of the others", near(ratio(cd[4], cd[0]), 1.5) && cd[5] == cd[0], cd.inspect)
armor_rows, = duel("Eclipse: Tackle into Battle Armor", striker(:MEW, [:TACKLE]), wall(:WAILORD, [:SPLASH], nil, ability: :BATTLEARMOR),
                   [:TACKLE] * 5, [:SPLASH] * 5) { |b| [b.battlers[1].damageState.critical ? true : false] }
check("Battle Armor still stops the Diamond Ring's critical hits", armor_rows.none? { |r| r[2] } && armor_rows[4][1] == armor_rows[0][1],
      armor_rows.map { |r| [r[1], r[2]] }.inspect)
status_rows, = duel("Eclipse: Diamond Ring leaves status moves alone", striker(:MEW, [:GROWL]), wall(:WAILORD, [:SPLASH], nil, ability: :OBLIVIOUS),
                    [:SPLASH] * 4 + [:GROWL], [:SPLASH] * 5) { |b|
  [b.battlers[1].stages[:ATTACK]]
}
check("A status move in the Diamond Ring round works as usual (Growl: -1 Attack)", status_rows[4][2] == -1, status_rows.map { |r| r[2] }.inspect)

#-------------------------------------------------------------------------------
section("6. Magical Seed")
warded_at = nil
seed_rows, seed_log = duel("Eclipse: Magical Seed holder through the flare",
                           striker(:MEW, [:SWORDSDANCE, :SPLASH], :MAGICALSEED), wall(:WAILORD, [:AMNESIA, :SPLASH]),
                           [:SWORDSDANCE] + [:SPLASH] * 4, [:AMNESIA] + [:SPLASH] * 4) { |b|
  me = b.battlers[0]
  warded_at ||= FieldEffects.eclipse_clock(b)[:warded]
  [me.stages[:ATTACK], me.stages[:DEFENSE], me.stages[:SPECIAL_DEFENSE], me.item_id, b.battlers[1].stages[:SPECIAL_DEFENSE]]
}
sr = seed_rows.map { |r| r[2..] }
check("Magical Seed is consumed for +1 Defense and +1 Sp. Def", sr[0] == [2, 1, 1, nil, 2], sr[0].inspect)
check("The holder is listed as warded for the HUD", warded_at == [0], warded_at.inspect)
check("After the flare the holder keeps everything; the other side is burned to 0", sr[3] == [2, 1, 1, nil, 0], sr[3].inspect)
check("Messages: the corona on entry and at the flare",
      seed_log.text.include?("wrapped it in a corona of light!") && seed_log.text.include?("corona carried its stat changes through the flare!"), "")

#-------------------------------------------------------------------------------
section("7. The AI and the clock")
ai_scores = {}
ai_err = nil
probe = proc { |b|
  begin
    hook = FieldEffects.hooks(b, :ai_score).first
    ai   = b.instance_variable_get(:@battleAI)
    c    = FieldEffects::Eclipse.clock(b)
    keep = c[:round]
    [[:penumbra_1, 0], [:totality_1, 2], [:totality_2, 3], [:ring, 4]].each do |name, pos|
      c[:round] = pos
      ai.set_up(1)
      ai.trainer.instance_variable_set(:@skill, 100)   # the test trainer is a Youngster; the hints are for skilled AI
      user = ai.user
      row = {}
      (user.battler.moves + [:SURF, :MORNINGSUN, :BLACKHOLEECLIPSE].map { |x| Battle::Move.from_pokemon_move(b, Pokemon::Move.new(x)) }).each do |m|
        ai.move.set_up(m)
        row[m.id] = hook.call(100, ai.move, user, ai, b)
      end
      ai_scores[name] = row
    end
    c[:round] = keep
  rescue StandardError => e
    ai_err = "#{e.class}: #{e.message} #{e.backtrace.first(2).join(' ')}"
  end
}
duel("Eclipse: what the AI thinks of its moves at each point of the clock",
     striker(:GALLADE, [:NIGHTSLASH, :SPLASH]), wall(:WAILORD, [:SWORDSDANCE, :PROTECT, :RECOVER, :GROWL]),
     [:SPLASH], [:GROWL], at_start: probe)
check("The probe ran", ai_err.nil? && ai_scores.length == 4, ai_err || ai_scores.inspect)
if ai_err.nil? && ai_scores.length == 4
  check("Setting up one round before the flare is heavily marked down (Swords Dance 100 -> 60, Growl too)",
        ai_scores[:totality_2][:SWORDSDANCE] == 60 && ai_scores[:totality_2][:GROWL] == 60, ai_scores[:totality_2].inspect)
  check("Two rounds before the flare it is marked down a little (85)", ai_scores[:totality_1][:SWORDSDANCE] == 85, ai_scores[:totality_1].inspect)
  check("Right after the flare it is marked up (108); early in the cycle it is left alone (100)",
        ai_scores[:ring][:SWORDSDANCE] == 108 && ai_scores[:penumbra_1][:SWORDSDANCE] == 100, [ai_scores[:ring], ai_scores[:penumbra_1]].inspect)
  check("Protect is marked down once its user is Eclipsed and the foe has a slicing move (70 in Totality), not before (100)",
        ai_scores[:totality_1][:PROTECT] == 70 && ai_scores[:penumbra_1][:PROTECT] == 100, [ai_scores[:totality_1], ai_scores[:penumbra_1]].inspect)
  check("Healing is marked down while its user is Eclipsed (Recover 80 in Totality, 100 in Penumbra)",
        ai_scores[:totality_1][:RECOVER] == 80 && ai_scores[:penumbra_1][:RECOVER] == 100, [ai_scores[:totality_1], ai_scores[:penumbra_1]].inspect)
  check("Attacks are never touched by the clock", ai_scores.values.all? { |r| r[:SURF] == 100 }, ai_scores.map { |k, r| [k, r[:SURF]] }.inspect)
  check("A sun-fed move is marked down in Totality (Morning Sun 65: -15, and -20 for healing while Eclipsed) and up in the Ring (115)",
        ai_scores[:totality_1][:MORNINGSUN] == 65 && ai_scores[:ring][:MORNINGSUN] == 115 && ai_scores[:penumbra_1][:MORNINGSUN] == 100,
        ai_scores.map { |k, r| [k, r[:MORNINGSUN]] }.inspect)
  check("Black Hole Eclipse is marked up while it is not dark yet (115), not in Totality (100)",
        ai_scores[:penumbra_1][:BLACKHOLEECLIPSE] == 115 && ai_scores[:totality_1][:BLACKHOLEECLIPSE] == 100,
        ai_scores.map { |k, r| [k, r[:BLACKHOLEECLIPSE]] }.inspect)
end

teams = [
  [[:ABSOL, [:NIGHTSLASH, :PSYCHOCUT, :PLAYROUGH, :SWORDSDANCE]], [:SCIZOR, [:BULLETPUNCH, :XSCISSOR, :SWORDSDANCE, :ROOST]],
   [:SALAMENCE, [:DRAGONCLAW, :EARTHQUAKE, :DRAGONDANCE, :AERIALACE]], [:AEGISLASH, [:KINGSSHIELD, :SACREDSWORD, :SHADOWSNEAK, :IRONHEAD]],
   [:GALLADE, [:SACREDSWORD, :PSYCHOCUT, :LEAFBLADE, :PROTECT]], [:MAWILE, [:PLAYROUGH, :IRONHEAD, :SUCKERPUNCH, :SWORDSDANCE]]],
  [[:GARCHOMP, [:EARTHQUAKE, :DRAGONCLAW, :SWORDSDANCE, :STONEEDGE]], [:METAGROSS, [:METEORMASH, :ZENHEADBUTT, :EARTHQUAKE, :PROTECT]],
   [:GYARADOS, [:WATERFALL, :DRAGONDANCE, :ICEFANG, :EARTHQUAKE]], [:GENGAR, [:SHADOWBALL, :SLUDGEBOMB, :PROTECT, :NASTYPLOT]],
   [:TYRANITAR, [:CRUNCH, :STONEEDGE, :DRAGONDANCE, :EARTHQUAKE]], [:TOGEKISS, [:AIRSLASH, :DAZZLINGGLEAM, :NASTYPLOT, :ROOST]]]
]
[7, 21, 88].each do |seed|
  fresh
  $player.party = teams[1].map { |sp, mv| mk(sp, 100, mv) }
  log = Harness.run_battle("Eclipse: AI vs AI six on six (seed #{seed})", :seed => seed) do
    setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS)
    TrainerBattle.start_core(foe_trainer(teams[0].map { |sp, mv| mk(sp, 100, mv, sp == :ABSOL ? :MAGICALSEED : nil) }))
  end
  TRANSCRIPT << "" << log.text
  rounds = log.text.scan("The Diamond Ring flares!").length
  check("AI vs AI six on six, seed #{seed}: ends with no engine error (#{rounds} flares)",
        log.errors.empty? && log.text.include?("Eclipse Finalis closes around the battlefield"),
        log.errors.map { |e| "#{e[:class]}: #{e[:message]} #{e[:backtrace].first(2).join(' ')}" }.join(" | "))
end

#-------------------------------------------------------------------------------
section("8. The Eclipsed status")
ecl = proc { |b| FieldEffects.eclipse_clock(b)[:eclipsed] }
# a shadow move marks what it damages; the mark shows in Penumbra
sh_rows, sh_log = duel("Eclipse: Shadow Ball into Salamence", striker(:MEW, [:SHADOWBALL, :SPLASH]), wall(:SALAMENCE),
                       [:SHADOWBALL, :SHADOWBALL, :SPLASH, :SPLASH, :SPLASH], [:SPLASH] * 5) { |b|
  [ecl.call(b), b.battlers[1].pbTypes.dup, b.battlers[1].airborne?]
}
check("A shadow move Eclipses what it damages, in Penumbra (after round 1: Salamence marked, pure Dragon, grounded)",
      sh_rows[0][2] == [1] && sh_rows[0][3] == [:DRAGON] && sh_rows[0][4] == false && sh_log.text.include?("Salamence was eclipsed!"),
      sh_rows[0][2..].inspect)
check("The second Shadow Ball feeds on the shadow the first one cast (x1.3)", near(ratio(sh_rows[1][1], sh_rows[0][1]), 1.3),
      sh_rows.map { |r| r[1] }.inspect)
check("The Eclipse is shown once, not on every hit", sh_log.text.scan("was eclipsed!").length == 1, sh_log.text.scan("was eclipsed!").length)
check("The flare at the end of round 4 drives it off (after round 4: nobody Eclipsed, both types back) and says so",
      sh_rows[3][2] == [] && sh_rows[3][3] == [:DRAGON, :FLYING] && sh_log.text.include?("The light drove every shadow off the field!"),
      sh_rows[3][2..].inspect)
check("A Pokemon that was never marked is Eclipsed only for Totality (the attacker: after rounds 2 and 3 yes, after 1 and 4 no)",
      !sh_rows[0][2].include?(0) && sh_rows[1][2].include?(0) && sh_rows[2][2].include?(0) && !sh_rows[3][2].include?(0),
      sh_rows.map { |r| r[2] }.inspect)

# immunity
[[:UMBREON, :CLEARBODY, "a Dark-type"], [:GENGAR, :CLEARBODY, "a Ghost-type"], [:WAILORD, :KEENEYE, "Keen Eye"],
 [:WAILORD, :ILLUMINATE, "Illuminate"], [:WAILORD, :COMPOUNDEYES, "Compound Eyes"], [:WAILORD, :TINTEDLENS, "Tinted Lens"]].each do |sp, abil, what|
  rows, log = duel("Eclipse: Shadow Ball into #{what}", striker(:MEW, [:SHADOWBALL, :DARKPULSE]), wall(sp, [:SPLASH], nil, ability: abil),
                   [:SHADOWBALL, :DARKPULSE, :DARKPULSE], [:SPLASH] * 3) { |b| [ecl.call(b)] }
  check("#{what} cannot be Eclipsed: not by a shadow move, not by Totality, and nothing feeds on it",
        rows.none? { |r| r[2].include?(1) } && !log.text.include?("was eclipsed!") && rows[2][1] == rows[1][1], rows.map { |r| [r[1], r[2]] }.inspect)
end

# what feeds on it
[[:DARKPULSE, 1.3, "a Dark move"], [:SHADOWCLAW, 1.3, "a Ghost move"], [:LEAFBLADE, 1.3, "a slicing move"],
 [:PSYCHIC, 1.0, "a Psychic move"], [:TACKLE, 1.0, "a Normal move"]].each do |mv, want, what|
  rows, = duel("Eclipse: #{mv} before and during Totality", striker(:MEW, [mv, :SPLASH]), wall(:BLASTOISE), [:SPLASH, :SPLASH, mv], [:SPLASH] * 3)
  off,  = duel("No field: #{mv}", striker(:MEW, [mv, :SPLASH]), wall(:BLASTOISE), [:SPLASH, :SPLASH, mv], [:SPLASH] * 3, field: :NONE)
  check("#{what} into an Eclipsed target: x#{want}", near(ratio(rows[2][1], off[2][1]), want), "#{mv}: #{rows[2][1]} vs #{off[2][1]}")
end

# healing is halved
heal = {}
duel("Eclipse: healing in and out of the shadow", striker(:MEW, [:SHADOWBALL, :SPLASH]), wall(:WAILORD), [:SHADOWBALL, :SPLASH], [:SPLASH] * 2) { |b|
  if heal.empty?
    b.battlers.first(2).each_with_index do |bt, i|
      bt.hp = 1
      bt.pbRecoverHP(100)
      heal[i] = bt.hp - 1
    end
  end
  nil
}
check("All healing of an Eclipsed Pokemon is halved (100 HP: the marked one gets 50, the other one 100)", heal == { 0 => 100, 1 => 50 }, heal.inspect)

# light
li_rows, li_log = duel("Eclipse: Dazzling Gleam in and out of Totality", striker(:MEW, [:LEAFBLADE, :DAZZLINGGLEAM, :SPLASH]),
                       wall(:WAILORD, [:SPLASH, :KINGSSHIELD]),
                       [:LEAFBLADE, :DAZZLINGGLEAM, :DAZZLINGGLEAM, :SPLASH], [:KINGSSHIELD, :SPLASH, :SPLASH, :SPLASH]) { |b|
  [FieldEffects::Eclipse.clock(b)[:marked].keys]     # the lasting mark only: Totality covers everyone at the end of round 2
}
check("A light move burns the user's own shadow off (marked by King's Shield in round 1, the mark is gone after Dazzling Gleam in round 2)",
      li_rows[0][2] == [0] && li_rows[1][2] == [] && li_log.text.include?("burned the shadow off itself!"), li_rows.map { |r| r[2] }.inspect)
check("Light moves do x1.5 in Totality (round 3 against round 2)", near(ratio(li_rows[2][1], li_rows[1][1]), 1.5), li_rows.map { |r| r[1] }.inspect)

# shadow-casting abilities
cast = nil
duel("Eclipse: a Dark Aura bearer enters", striker(:MEW, [:SPLASH]), wall(:WAILORD, [:SPLASH], nil, ability: :DARKAURA), [:SPLASH], [:SPLASH],
     at_start: proc { |b| cast = FieldEffects.eclipse_clock(b)[:eclipsed] })
check("Dark Aura Eclipses the other side when its bearer enters (before the first move)", cast == [0], cast.inspect)

# no sunlight
sun = []
sun_rows, sun_log = duel("Eclipse: Sunny Day", striker(:MEW, [:SUNNYDAY, :SPLASH]), wall, [:SUNNYDAY, :SPLASH], [:SPLASH] * 2) { |b| sun << b.field.weather; nil }
check("The sun cannot be called: Sunny Day leaves no weather, and the field says why",
      sun.all? { |w| w == :None } && sun_log.text.include?("The eclipse swallowed the sunlight!"), sun.inspect)
sun2 = []
duel("Eclipse: Rain Dance still works", striker(:MEW, [:RAINDANCE, :SPLASH]), wall, [:RAINDANCE, :SPLASH], [:SPLASH] * 2) { |b| sun2 << b.field.weather; nil }
check("Other weather is untouched (Rain Dance brings rain)", sun2.first == :Rain, sun2.inspect)

#-------------------------------------------------------------------------------
section("9. The fade")
STG = [:ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPECIAL_DEFENSE, :SPEED]
total = proc { |bt| STG.sum { |st| bt.stages[st] } }
fd_rows, fd_log = duel("Eclipse: the fade", striker(:MEW, [:SHADOWBALL, :SPLASH], nil, ability: :SYNCHRONIZE),
                       wall(:SALAMENCE, [:SPLASH], nil, ability: :MOXIE),
                       [:SHADOWBALL, :SPLASH, :SPLASH, :SPLASH, :SPLASH], [:SPLASH] * 5) { |b|
  [total.call(b.battlers[0]), total.call(b.battlers[1])]
}
fd = fd_rows.map { |r| r[2, 2] }
check("An Eclipsed Pokemon loses one stat stage at the end of every round it is Eclipsed (the marked one: -1, -2, -3)",
      fd[0][1] == -1 && fd[1][1] == -2 && fd[2][1] == -3, fd.inspect)
check("One that is only Eclipsed by Totality fades once, at the end of its first round (the attacker: 0, 0, -1)",
      fd[0][0] == 0 && fd[1][0] == 0 && fd[2][0] == -1, fd.inspect)
check("The round the flare ends has no fade, and the flare gives everything back (round 4: 0 and 0; round 5 too)",
      fd[3] == [0, 0] && fd[4] == [0, 0], fd.inspect)
check("It is said in the engine's own words, with one line from the field the first times",
      fd_log.text.include?("The shadow gnaws at everything it covers!") && fd_log.text.scan("The shadow gnaws").length == 2 &&
      fd_log.text =~ /Salamence's .+ fell!/, fd_log.text.scan("The shadow gnaws").length)
# which stat: the battle's own dice
picked = nil
duel("Eclipse: the fade picks by the battle's dice", striker(:MEW, [:SPLASH]), wall(:SALAMENCE, [:SPLASH], nil, ability: :MOXIE), [:SPLASH], [:SPLASH],
     at_start: proc { |b|
       FieldEffects::Eclipse.eclipse!(b, b.battlers[1], false)
       k = -1
       b.define_singleton_method(:pbRandom) { |x| (k += 1) % x }
       5.times { FieldEffects::Eclipse.fade(b) }
       picked = STG.map { |st| b.battlers[1].stages[st] }
       b.define_singleton_method(:pbRandom) { |x| x / 2 }
       b.battlers[1].pbResetStatStages
     })
check("Any of the five can fall: Attack, Defense, Sp. Atk, Sp. Def, Speed (five fades on five rolls: one stage each)",
      picked == [-1, -1, -1, -1, -1], picked.inspect)
[[:UMBREON, :SYNCHRONIZE, nil, "A Dark-type never fades (it is never Eclipsed)", 0],
 [:WAILORD, :CLEARBODY, nil, "Clear Body stops the fade, and nothing is printed about it", 0],
 [:WAILORD, :CONTRARY, nil, "Contrary turns the fade around (+1)", 1],
 [:WAILORD, :OBLIVIOUS, :MAGICALSEED, "A corona (Magical Seed) holds the fade off: +1 Def and +1 Sp. Def from the seed, nothing lost", 2]].each do |sp, abil, item, what, want|
  rows, log = duel("Eclipse: fade and #{abil}#{item ? ' with a seed' : ''}", striker(:MEW, [:SPLASH]), wall(sp, [:SPLASH], item, ability: abil),
                   [:SPLASH] * 3, [:SPLASH] * 3) { |b| [total.call(b.battlers[1])] }
  check(what, rows[2][2] == want && !log.text.include?("prevents stat loss"), rows.map { |r| r[2] }.inspect)
end
mist_rows, = duel("Eclipse: fade and Mist", striker(:MEW, [:SPLASH]), wall(:WAILORD, [:MIST, :SPLASH], nil, ability: :OBLIVIOUS),
                  [:SPLASH] * 3, [:SPLASH, :MIST, :SPLASH]) { |b| [total.call(b.battlers[1])] }
check("Mist stops the fade for its side", mist_rows[2][2] == 0, mist_rows.map { |r| r[2] }.inspect)

#-------------------------------------------------------------------------------
section("10. Moves that live on sunlight")
# Solar Beam charges for a round (rounds 1 and 3), so the attacker is asked for a move in rounds 1, 3 and 5 only.
sb_rows, sb_log = duel("Eclipse: Solar Beam by the clock", striker(:MEW, [:SOLARBEAM]), wall(:SNORLAX), [:SOLARBEAM] * 3, [:SPLASH] * 6)
sb = sb_rows.map { |r| r[1] }
check("Solar Beam charges in Penumbra and fires the round after (rounds 1-2)", sb[0] == 0 && sb[1] > 0, sb.inspect)
check("In Totality it starves: charged in round 3, half damage in round 4", sb[2] == 0 && near(ratio(sb[3], sb[1]), 0.5), sb.inspect)
check("In the Diamond Ring's round it fires at once, x1.5 (and a critical hit like every hit that round: x2.25 in all)",
      near(ratio(sb[4], sb[1]), 2.25) && sb_log.text.include?("drank the flare!"), sb.inspect)
heals = []
duel("Eclipse: Moonlight by the clock", striker(:UMBREON, [:MOONLIGHT, :SPLASH]), wall,
     [:MOONLIGHT, :SPLASH, :MOONLIGHT, :SPLASH, :MOONLIGHT], [:SPLASH] * 5,
     at_start: proc { |b| b.battlers[0].hp = 1 }) { |b|
  heals << b.battlers[0].hp - 1
  b.battlers[0].hp = 1
  nil
}
check("Moonlight restores half in Penumbra, a quarter in Totality, two thirds in the Diamond Ring's round (60,000 HP: 30,000 / 15,000 / 40,000)",
      heals.values_at(0, 2, 4) == [30_000, 15_000, 40_000], heals.inspect)
wb_rows, = duel("Eclipse: Weather Ball by the clock", striker(:MEW, [:WEATHERBALL, :SPLASH]), wall(:SNORLAX),
                [:WEATHERBALL, :SPLASH, :SPLASH, :SPLASH, :WEATHERBALL], [:SPLASH] * 5)
check("Weather Ball in the Diamond Ring's round is the Fire move it is in sunlight (x2, x1.5 as a Fire move in sun, and the round's critical hit: x4.5)",
      near(ratio(wb_rows[4][1], wb_rows[0][1]), 4.5), wb_rows.map { |r| r[1] }.inspect)
gr_rows, = duel("Eclipse: Growth by the clock", striker(:MEW, [:GROWTH, :SPLASH]), wall,
                [:SPLASH, :SPLASH, :SPLASH, :SPLASH, :GROWTH], [:SPLASH] * 5) { |b| [b.battlers[0].stages[:ATTACK], b.battlers[0].stages[:SPECIAL_ATTACK]] }
check("Growth in the Diamond Ring's round raises Attack and Sp. Atk by two", gr_rows[4][2, 2] == [2, 2], gr_rows[4][2, 2].inspect)
check("The lists hold: Solar Blade and Synthesis are sun-fed too; Solar Beam and Moonlight no longer count as light moves",
      [:SOLARBLADE, :SYNTHESIS, :MORNINGSUN].all? { |m| FieldEffects::Eclipse::SUN_FED.include?(m) } &&
      ([:SOLARBEAM, :SOLARBLADE, :MOONLIGHT, :MORNINGSUN] & FieldEffects::Eclipse::LIGHT_MOVES).empty? &&
      FieldEffects::Eclipse::LIGHT_MOVES.include?(:POWERGEM), "")

#-------------------------------------------------------------------------------
section("11. Single moves and abilities")
pos = proc { |b| FieldEffects.eclipse_clock(b)[:position] }
bh_rows, bh_log = duel("Eclipse: Black Hole Eclipse", striker(:MEW, [:BLACKHOLEECLIPSE, :SPLASH]), wall,
                       [:BLACKHOLEECLIPSE, :SPLASH, :SPLASH, :SPLASH, :BLACKHOLEECLIPSE, :SPLASH], [:SPLASH] * 6) { |b| [pos.call(b), ecl.call(b)] }
check("Black Hole Eclipse in Penumbra brings Totality at once (after round 1 the clock is in Totality's second round, both Eclipsed)",
      bh_rows[0][2] == 3 && bh_rows[0][3] == [0, 1] && bh_log.text.include?("The black hole swallowed the sun! Totality falls at once!"),
      bh_rows.map { |r| r[2, 2] }.inspect)
check("...and the clock runs on from there: Diamond Ring in round 3, Penumbra in rounds 4 and 5",
      bh_rows[1][2] == 4 && bh_rows[2][2] == 0 && bh_rows[3][2] == 1, bh_rows.map { |r| r[2] }.inspect)
check("Used again at the end of Penumbra (round 5) it does the same", bh_rows[4][2] == 3, bh_rows.map { |r| r[2] }.inspect)
sp_rows, sp_log = duel("Eclipse: Sucker Punch into a Pokemon that is not attacking", striker(:MEW, [:SUCKERPUNCH]), wall,
                       [:SUCKERPUNCH] * 3, [:SPLASH] * 3)
sp = sp_rows.map { |r| r[1] }
check("Sucker Punch fails against a target that is not attacking in Penumbra, and lands on it once it is Eclipsed (Totality)",
      sp[0] == 0 && sp[1] == 0 && sp[2] > 0 && sp_log.text.scan("But it failed!").length == 2, sp.inspect)
sp2_rows, = duel("Eclipse: Sucker Punch into a Dark-type that is not attacking", striker(:MEW, [:SUCKERPUNCH]), wall(:UMBREON),
                 [:SUCKERPUNCH] * 3, [:SPLASH] * 3)
check("...but still fails against one that cannot be Eclipsed", sp2_rows.all? { |r| r[1] == 0 }, sp2_rows.map { |r| r[1] }.inspect)
hx_rows, hx_log = duel("Eclipse: Hex", striker(:MEW, [:HEX]), wall, [:HEX] * 3, [:SPLASH] * 3)
check("Hex deals double to an Eclipsed target, and that is all it gets (x2.0, not x2.6)",
      near(ratio(hx_rows[2][1], hx_rows[0][1]), 2.0) && hx_log.text.include?("found a target already lost in the dark!"), hx_rows.map { |r| r[1] }.inspect)
hp_rows, = duel("Eclipse: Hex into a paralysed target", striker(:MEW, [:HEX]), wall, [:HEX] * 3, [:SPLASH] * 3,
                at_start: proc { |b| b.battlers[1].status = :PARALYSIS })
check("A target that already has a status is not doubled twice", near(ratio(hp_rows[2][1], hp_rows[0][1]), 1.0), hp_rows.map { |r| r[1] }.inspect)
# Phantom Force: asked for a move in rounds 1, 3 and 4
pf_rows, pf_log = duel("Eclipse: Phantom Force", striker(:MEW, [:PHANTOMFORCE, :SPLASH]), wall, [:PHANTOMFORCE, :PHANTOMFORCE, :SPLASH], [:SPLASH] * 6)
pf = pf_rows.map { |r| r[1] }
check("Phantom Force takes its two rounds in Penumbra (vanish in round 1, strike in round 2)", pf[0] == 0 && pf[1] > 0, pf.inspect)
check("The round it only vanishes, it Eclipses nothing (one 'was eclipsed' in the battle, after the strike)",
      pf_log.text.scan("was eclipsed!").length == 1 && pf_log.text.index("was eclipsed!") > pf_log.text.index("HP Wailord"), "")
check("In Totality it vanishes and strikes in the same round (round 3), feeding on the target its first strike Eclipsed (x1.3)",
      near(ratio(pf[2], pf[1]), 1.3) && pf[3] == 0, pf.inspect)
ns_rows, = duel("Eclipse: Night Shade", striker(:MEW, [:NIGHTSHADE]), wall, [:NIGHTSHADE] * 3, [:SPLASH] * 3)
check("Night Shade deals the user's level in Penumbra and half as much again in Totality (100, 100, 150)",
      ns_rows.map { |r| r[1] } == [100, 100, 150], ns_rows.map { |r| r[1] }.inspect)
mb_rows, mb_log = duel("Eclipse: Moonblast", striker(:MEW, [:MOONBLAST]), wall, [:MOONBLAST], [:SPLASH]) { |b| [ecl.call(b)] }
check("A moon move Eclipses what it damages (Moonblast)", mb_rows[0][2] == [1] && mb_log.text.include?("Wailord was eclipsed!"), mb_rows[0][2].inspect)
su_rows, su_log = duel("Eclipse: Shadow Ball into a Substitute", striker(:MEW, [:SPLASH, :SHADOWBALL]), wall(:WAILORD, [:SUBSTITUTE, :SPLASH]),
                       [:SPLASH, :SHADOWBALL], [:SUBSTITUTE, :SPLASH]) { |b| [FieldEffects::Eclipse.clock(b)[:marked].keys] }
check("A Substitute takes the shadow: the Pokemon behind it is not marked", su_rows[1][2] == [] && !su_log.text.include?("was eclipsed!"), su_rows.map { |r| r[2] }.inspect)
sg_rows, sg_log = duel("Eclipse: Shadow Ball into Safeguard", striker(:MEW, [:SPLASH, :SHADOWBALL]), wall(:WAILORD, [:SAFEGUARD, :SPLASH]),
                       [:SPLASH, :SHADOWBALL, :SPLASH], [:SAFEGUARD, :SPLASH, :SPLASH]) { |b|
  [FieldEffects::Eclipse.clock(b)[:marked].keys, ecl.call(b)]
}
check("Safeguard keeps a shadow move from Eclipsing its side, and says so; Totality takes it anyway",
      sg_rows[1][2] == [] && sg_log.text.include?("veiled by Safeguard") && sg_rows[1][3].include?(1), sg_rows.map { |r| r[2, 2] }.inspect)
# a double battle: Flash, and Illuminate beside an ally
fl = {}
double_round("Eclipse: Flash in a double battle", [striker(:MEW, [:FLASH, :SPLASH]), striker(:WAILORD, [:SPLASH])],
             [wall, wall(:SNORLAX)], :FLASH,
             proc { |b|
               [0, 2].each { |i| FieldEffects::Eclipse.eclipse!(b, b.battlers[i], false) }
               fl[:before] = FieldEffects.eclipse_clock(b)[:eclipsed]
             }) { |b| fl[:after] = FieldEffects::Eclipse.clock(b)[:marked].keys.sort }
check("Flash burns the shadow off the user and off its ally (both marked before, neither after)",
      fl[:before] == [0, 2] && fl[:after] == [], fl.inspect)
il = {}
double_round("Eclipse: Illuminate beside an ally", [striker(:MEW, [:SPLASH]), striker(:LANTURN, [:SPLASH], nil, ability: :ILLUMINATE)],
             [wall, wall(:SNORLAX)], :SPLASH,
             proc { |b|
               il[:ally_immune] = FieldEffects::Eclipse.immune?(b.battlers[0])
               il[:took] = FieldEffects::Eclipse.eclipse!(b, b.battlers[0], false)
               il[:foe_immune] = FieldEffects::Eclipse.immune?(b.battlers[1])
             })
check("Illuminate keeps the shadow off its bearer's ally as well, and not off the other side",
      il[:ally_immune] == true && il[:took] == false && il[:foe_immune] == false, il.inspect)

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Eclipse Finalis - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_eclipse_finalis.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
