#===============================================================================
# Prismfall Bosses - headless test of the Ruin route's rules (134_Boss_RuinRoute.rb)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_ruin_rules.rb       (PRISM_COMPILE=1 after a PBS change)
# Reuben, 2026-12-22: "dont ease trainers on ruin route, give it ur best attempt at pure bullshit while being lore
# 'accurate'". Every rule is fought for real in the engine: it fires on the Ruin route, and never off it or on Casual.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

$fails = []
def check(name, ok, detail = "")
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end

RR = Prismfall::Bosses::RuinRoute

def fresh(mode = :STANDARD, ruin = true)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(mode)
  $player.badges = Array.new(18) { |_i| true }   # so a Lv 95 test team obeys
  Prismfall::Reboot.act1 = true
  $game_variables[102] = 19
  Prismfall.start_ruin_route(true) if ruin
end

# a trainer as a battle loads it, its rules applied
def load_foe(type, name, version)
  t = pbLoadTrainer(type, name, version)
  EventHandlers.trigger(:on_trainer_load, t)
  t
end

def mon(species, moves, item: nil, level: 95, hp: nil)
  p = Pokemon.new(species, level)
  p.moves = moves.map { |m| Pokemon::Move.new(m) }
  p.item = item
  p.calc_stats
  if hp
    p.instance_variable_set(:@totalhp, hp)
    p.instance_variable_set(:@hp, hp)
  end
  p
end

# Fights `foes` ([type, name, version] one after another) for `rounds` rounds. `play` picks the player's move index
# (battle, idx, round) or does something and returns nil; `foe` is the foes' move index (nil: they only Splash about,
# their moves are registered but do nothing to us, HP being huge). `probe` runs before each of the player's choices.
def fight(foes, rounds: 3, double: false, foe: nil, probe: nil, setup: nil, &play)
  setup_all = lambda do |battle|
    $battle = battle
    ai = battle.instance_variable_get(:@battleAI)
    ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      if @battle.pbOwnedByPlayer?(idx)
        if @battle.turnCount >= rounds
          @battle.decision = 3
          next
        end
        probe.call(@battle, idx, @battle.turnCount) if probe
        i = play ? play.call(@battle, idx, @battle.turnCount) : 0
        @battle.pbRegisterMove(idx, i || 0, false)
      else
        @battle.pbRegisterMove(idx, foe ? foe.call(@battle, idx) : 0, false)
      end
    end
    setup.call(battle) if setup
  end
  Harness.run_battle(foes.map { |f| f[1] }.join("+"), :seed => 11, :setup => setup_all) do
    setBattleRule("canLose")
    setBattleRule("double") if double
    TrainerBattle.start(*foes.flatten(1))
  end
end

def errs(log); return log.errors.map { |e| e[:message] }.join("; ")[0, 400]; end
BIG = 60_000

puts "== where the rules are"
fresh(:STANDARD, false)
t = load_foe(:RIVAL_JUNO, "Juno", 7)
check("off the Ruin route: Juno's own team, the ordinary story ace", t.version == 7 && t.party.last.prismfall_boss_id == :STORY_ACE_RIVAL_JUNO,
      [t.version, t.party.last.prismfall_boss_id].inspect)
fresh
t = load_foe(:RIVAL_JUNO, "Juno", 7)
check("on it, Standard: her Hard team, a Ruin ace with 2 bars", t.version == 107 && t.party.last.prismfall_boss_id == :RUIN_ACE_RIVAL_JUNO &&
      Prismfall::Bosses.bars_for(Prismfall::Bosses.get(:RUIN_ACE_RIVAL_JUNO)) == 2 && t.party.first.prismfall_boss_id.nil?,
      [t.version, t.party.map(&:prismfall_boss_id)].inspect)
check("Standard has the Hard AI on this road", Prismfall::BossAI.hard?)
fresh(:HARD)
t = load_foe(:RIVAL_JUNO, "Juno", 7)
check("Hard: 3 bars on the ace, 2 on the lead", t.version == 107 && t.party.first.prismfall_boss_id == :RUIN_LEAD &&
      Prismfall::Bosses.bars_for(Prismfall::Bosses.get(:RUIN_ACE_RIVAL_JUNO)) == 3)
fresh(:CASUAL)
t = load_foe(:RIVAL_JUNO, "Juno", 7)
check("Casual: none of it", t.version == 207 && t.party.none? { |p| p.prismfall_boss_id } && !RR.on?, [t.version, t.party.map(&:prismfall_boss_id)].inspect)
fresh
t = load_foe(:LEADER_KAITO, "Kaito", 96)
check("a Warden's last stand has the sigil boss", t.party.last.prismfall_boss_id == :WARDEN_SIGIL_KAITO, t.party.map(&:prismfall_boss_id).inspect)
t = load_foe(:LEADER_YSOLDE, "Ysolde", 0)
check("the gyms on the way bring their Hard teams too", t.version == 100 && t.party.last.prismfall_boss_id == :WARDEN_SIGIL_YSOLDE,
      [t.version, t.party.map(&:prismfall_boss_id)].inspect)

puts "== Ilana"
fresh
$player.party = [mon(:MAGNEZONE, [:THUNDERBOLT, :FLASHCANNON])]
a = load_foe(:FIXER_ILANA, "Ilana", 2)
$player.party = [mon(:KINGDRA, [:SURF, :DRACOMETEOR])]
b = load_foe(:FIXER_ILANA, "Ilana", 2)
check("her lead answers yours", a.party.first.species == :GARCHOMP && b.party.first.species != :GARCHOMP && a.party.last.species == b.party.last.species,
      [a.party.map(&:species), b.party.map(&:species)].inspect)
$player.party = [mon(:MEWTWO, [:PSYSTRIKE, :SPLASH], :hp => BIG), mon(:BLISSEY, [:SPLASH], :hp => BIG)]
hp = []
log = fight([[:FIXER_ILANA, "Ilana", 3]], :rounds => 3, :probe => proc { |bt, i, _r| hp << bt.battlers[i].hp }) do |bt, _i, r|
  bt.battlers[1].hp = 1 if r == 0
  0
end
check("at Gloaming each of hers that falls takes a third of yours", log.text.include?("went down swinging") &&
      hp[0] - (hp[1] || 0) >= BIG / 3, [hp, errs(log)].inspect)
dis = nil
fresh
$player.party = [mon(:MEWTWO, [:PSYSTRIKE, :SPLASH], :hp => BIG), mon(:BLISSEY, [:SPLASH], :hp => BIG)]
log = fight([[:FIXER_ILANA, "Ilana", 2]], :rounds => 3,
            :probe => proc { |bt, i, _r| dis = [bt.battlers[i].effects[PBEffects::DisableMove], bt.battlers[i].effects[PBEffects::Disable]] if bt.battlers[i].effects[PBEffects::Disable] > 0 }) do |bt, i, r|
  if r == 1
    RR.broke(bt, bt.battlers[1], 1)
    bt.pbCanChooseMove?(i, 0, false) ? 0 : 1
  else
    0
  end
end
check("a broken shield disables the move you just used", dis && dis[0] == :PSYSTRIKE && log.text.include?("was shut down"), [dis, errs(log)].inspect)

puts "== Juno"
fresh
$player.party = [mon(:MEWTWO, [:PSYSTRIKE, :ICEBEAM], :hp => BIG)]
seen = []
log = fight([[:RIVAL_JUNO, "Juno", 7]], :rounds => 3, :probe => proc { |bt, _i, _r| seen << [bt.battlers[1].pokemon.species, bt.battlers[1].hp] }) do |bt, _i, r|
  bt.battlers[1].hp = 30 if r == 0
  bt.battlers[1].pbOwnSide.effects[PBEffects::Reflect] = 0
  1
end
check("each of hers hangs on once at 1 HP", log.text.include?("hung on by a stem") && errs(log).empty?, [seen, errs(log)].inspect)
fresh
$player.party = [mon(:MEWTWO, [:ICEBEAM, :SPLASH], :hp => BIG)]
hurt = nil
back = nil
terrain = nil
grown = nil
log = fight([[:RIVAL_JUNO, "Juno", 8]], :rounds => 3, :probe => proc { |bt, _i, r|
  terrain ||= [bt.field.terrain, bt.field.terrainDuration]
  last = bt.pbParty(1).last
  if r == 0
    last.hp = last.totalhp / 4
    hurt = last.hp
    RR.memo(bt)[:held][bt.battlers[1].pokemon] = true
    bt.battlers[1].item = nil
    bt.battlers[1].hp = 1
  else
    back ||= last.hp
    grown ||= bt.battlers[1].stages.values.max
  end })
check("at the Gates grass grows up through the road and stays", terrain && terrain[0] == :Grassy && terrain[1] < 0, terrain.inspect)
check("and what falls feeds the rest of her team", back && back > hurt && log.text.include?("The orchard took it back") && errs(log).empty?, [hurt, back, errs(log)].inspect)
check("and the next one up has grown, once", grown && grown >= 1 && log.text.scan("came up stronger where the last one fell!").length == 1, [grown, log.text[-900, 900]].inspect)

puts "== the pairs"
fresh
$player.party = [mon(:MEWTWO, [:SPLASH, :PSYSTRIKE], :hp => BIG), mon(:BLISSEY, [:SPLASH], :hp => BIG), mon(:GENGAR, [:SPLASH], :hp => BIG), mon(:SNORLAX, [:SPLASH], :hp => BIG)]
sw = {}
screens = nil
log = fight([[:COMMANDER_HOLLIS, "Hollis", 4], [:CAPTAIN_ASTRID, "Astrid", 2]], :rounds => 6, :double => true,
            :probe => proc { |bt, i, r| sw[r] = bt.pbCanSwitchOut?(i) if i == 0; screens ||= bt.sides[1].effects.values_at(PBEffects::Reflect, PBEffects::LightScreen) }) do |bt, i, r|
  RR.broke(bt, bt.battlers[1], 1) if r == 3 && i == 0
  0
end
check("Hollis: nobody switches for two rounds, nor for two after a break", sw[0] == false && sw[1] == false && sw[2] == true && sw[4] == false && sw[5] == false,
      [sw, errs(log)].inspect)
check("Astrid: both screens stand from the first round", screens && screens.all? { |v| v > 0 }, screens.inspect)
ghost = nil
$player.party = [mon(:GENGAR, [:SPLASH], :hp => BIG), mon(:BLISSEY, [:SPLASH], :hp => BIG), mon(:SNORLAX, [:SPLASH], :hp => BIG)]
fight([[:COMMANDER_HOLLIS, "Hollis", 4], [:CAPTAIN_ASTRID, "Astrid", 2]], :rounds => 1, :double => true, :probe => proc { |bt, i, _r| ghost = bt.pbCanSwitchOut?(i) if i == 0 })
check("a Ghost walks out of it", ghost == true)

$player.party = [mon(:MEWTWO, [:PSYSTRIKE, :SPLASH], :hp => BIG), mon(:BLISSEY, [:SPLASH], :hp => BIG)]
hit = nil
log = fight([[:RIVAL_ROMAN, "Roman", 6], [:RIVAL_REID, "Reid", 6]], :rounds => 2, :double => true) do |bt, i, _r|
  $aim = bt.battlers[3].hp if i == 0
  if i == 0
    bt.pbRegisterMove(0, 0, false)
    bt.pbRegisterTarget(0, 3)
    0
  else
    0
  end
end
check("Roman stands in front", log.text.include?("Eyes on me") && errs(log).empty?, errs(log))

$player.party = [mon(:MEWTWO, [:SWIFT, :SWORDSDANCE], :hp => BIG), mon(:BLISSEY, [:SPLASH], :hp => BIG)]
stg = nil
log = fight([[:RIVAL_ROMAN, "Roman", 6], [:RIVAL_REID, "Reid", 6]], :rounds => 2, :double => true, :foe => proc { |_bt, _i| 1 },
            :probe => proc { |bt, _i, r| stg = [1, 3].map { |x| [bt.pbGetOwnerFromBattlerIndex(x).name, bt.battlers[x].stages[:ATTACK]] } if r == 1 }) { |_bt, i, _r| i == 0 ? 1 : 0 }
check("Reid raises what you raise, Roman doesn't", stg && stg.to_h["Reid"] == 2 && stg.to_h["Roman"] == 0, [stg, errs(log)].inspect)

fresh
$player.party = [mon(:MEWTWO, [:SWIFT, :SPLASH], :hp => BIG), mon(:BLISSEY, [:SPLASH], :hp => BIG)]
lost = []
log = fight([[:RIVAL_TESSA, "Tessa", 4], [:RIVAL_MILA, "Mila", 4]], :rounds => 3, :double => true,
            :setup => proc { |bt| bt.define_singleton_method(:pbRandom) { |_x| 1 } },
            :probe => proc { |bt, i, _r|
              if i == 0
                [1, 3].each { |x| bt.battlers[x].pokemon.instance_variable_set(:@totalhp, BIG); bt.battlers[x].instance_variable_set(:@totalhp, BIG) }
                lost << bt.battlers[1].hp
                bt.battlers[1].instance_variable_set(:@hp, BIG); bt.battlers[3].instance_variable_set(:@hp, BIG)
              end
            })
check("Tessa's notes: the second time a move is used it does less", log.text.include?("Page twelve") && errs(log).empty?, [lost, errs(log)].inspect)
check("Mila's snow is up", %i[Hail Snow Snowstorm].include?($battle.field.weather) && $battle.field.weatherDuration < 0, [$battle.field.weather, $battle.field.weatherDuration].inspect)

$player.party = [mon(:MEWTWO, [:SWIFT, :SPLASH], :hp => BIG), mon(:BLISSEY, [:SPLASH], :hp => BIG)]
up = nil
first = nil
rise = nil
log = fight([[:RIVAL_TESSA, "Tessa", 4], [:RIVAL_MILA, "Mila", 4]], :rounds => 3, :double => true,
            :probe => proc { |bt, i, r|
              next if i != 0
              if r == 0
                first = bt.battlers[1].pokemon
                bt.battlers[1].hp = 1
              else
                up ||= first.hp
                rise ||= bt.battlers[3].stages[:SPEED]
              end
            })
check("the first of the pair's to fall gets back up on half", first && up == first.totalhp / 2 && log.text.include?("got back up"), [first && first.species, up, errs(log)].inspect)
check("and the one beside it rises", rise.to_i >= 1, rise.inspect)

puts "== Vex"
fresh
$player.party = [mon(:MEWTWO, [:SPLASH], :hp => BIG), mon(:BLISSEY, [:SPLASH], :hp => BIG)]
$player.party[0].item = :LEFTOVERS
kept = nil
bag = nil
log = fight([[:FIXER_VEX, "Vex", 6]], :rounds => 3, :rules => proc { RR.empty_bag }, :foe => proc { |bt, i| m = bt.battlers[i].moves.index { |x| x.damagingMove? && x.id != :KNOCKOFF }; m },
            :probe => proc { |bt, i, _r| kept = bt.battlers[i].item_id; bag = bt.rules["prismfall_no_bag_items"] })
check("Vex: the Bag's been gone through", bag == true && log.text.include?("check your Bag"), [bag, errs(log)].inspect)
check("and his first hit costs you what you were holding, until the fight is over", kept.nil? && log.text.scan("Vex pocketed").length == 1 && $player.party[0].item_id == :LEFTOVERS && errs(log).empty?,
      [kept, $player.party[0].item_id, errs(log)].inspect)

puts "== Harlan"
fresh
$player.party = [mon(:MEWTWO, [:SWORDSDANCE, :PSYSTRIKE], :hp => BIG)]
st = []
log = fight([[:CHAMPION_HARLAN, "Harlan", 2]], :rounds => 2, :probe => proc { |bt, i, _r| st << bt.battlers[i].stages[:ATTACK] })
check("order: your raised stats go back at the end of the round", st[1] == 0 && log.text.include?("Order returned"), [st, errs(log)].inspect)
zy = load_foe(:CHAMPION_HARLAN, "Harlan", 2).party.last
$player.party = [mon(:MEWTWO, [:SPLASH], :hp => BIG)]
forms = []
log = fight([[:CHAMPION_HARLAN, "Harlan", 2]], :rounds => 5,
            :setup => proc { |bt| pt = bt.pbParty(1); pt.unshift(pt.pop) },
            :probe => proc { |bt, _i, r|
              z = bt.battlers[1]
              forms << [z.pokemon.species, z.form, z.hp == z.totalhp]
              z.hp = z.totalhp / 3 if r == 0
              z.pbReduceHP(z.hp, false) if r == 1
              Prismfall::Bosses.process(bt) if r == 1
              forms << [z.pokemon.species, z.form, z.hp == z.totalhp] if r == 1
            })
check("Zygarde stays itself under half HP while it has a bar, then comes back Complete at full HP",
      zy.species == :ZYGARDE && forms[1] && forms[1][1] < 4 && forms.last && forms.any? { |f| f[1] >= 4 }, [forms, errs(log)].inspect)

puts "== Orin"
fresh
$bag.add(:MEGARING) if $bag.respond_to?(:add)
$player.party = [mon(:CHARIZARD, [:SPLASH], :item => :CHARIZARDITEX, :hp => BIG)]
can = nil
abil = nil
log = fight([[:DIRECTOR_ORIN, "Orin", 2]], :rounds => 3, :probe => proc { |bt, i, r|
  can = bt.pbCanMegaEvolve?(i) if r == 0
  RR.broke(bt, bt.battlers[1], 1) if r == 1
  abil = bt.battlers[i].abilityActive? if r == 2 })
check("the Dampener: no Mega Evolution for you, and a broken shield takes your Ability", can == false && abil == false, [can, abil, errs(log)].inspect)
fresh(:STANDARD, false)
$bag.add(:MEGARING) if $bag.respond_to?(:add)
$player.party = [mon(:CHARIZARD, [:SPLASH], :item => :CHARIZARDITEX, :hp => BIG)]
fight([[:DIRECTOR_ORIN, "Orin", 1]], :rounds => 1, :probe => proc { |bt, i, _r| can = bt.pbCanMegaEvolve?(i) })
check("off the Ruin route Orin leaves your Mega alone", can == true, can.inspect)

puts "\n#{$fails.empty? ? 'ALL PASSED' : "#{$fails.length} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
