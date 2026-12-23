#===============================================================================
# Prismfall Trials - headless test of Early Faces (020_Trials_EarlyFaces.rb, story_zzz_early_faces.py)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_early_faces.rb      (PRISM_COMPILE=1 after a PBS change)
# Six later characters fought early (Reuben, 2026-12-22). Checks: their teams are legal; every fight runs from its
# event's call, won and lost, and the party is healed; each handicap does what it says; the Warden knows how it went,
# once, in place of the Familiar Face line; and each scene stands on its map, for its chapter, on the new story only.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

GOT = []
def pbReceiveItem(item, *_a); GOT << item; true; end

EF = Prismfall::EarlyFaces
$fails = []
def check(name, ok, detail = "")
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end

def fresh(chapter = 3, mode = :STANDARD)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(mode)
  Prismfall::Reboot.act1 = true
  $game_variables[102] = chapter
  $player.badges = Array.new(18) { |_i| true }
end

def mon(species, moves, hp = nil, level = 100)
  p = Pokemon.new(species, level)
  p.moves = moves.map { |m| Pokemon::Move.new(m) }
  p.calc_stats
  if hp
    p.instance_variable_set(:@totalhp, hp)
    p.instance_variable_set(:@hp, hp)
  end
  p
end

# Runs an early fight the way its event does. `rounds`: give up (lose) after that many.
def play(id, rounds: 40, &pick)
  setup = lambda do |battle|
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      if @battle.pbOwnedByPlayer?(idx)
        if @battle.turnCount >= rounds
          @battle.decision = 2
          next
        end
        i = pick ? pick.call(@battle, idx, @battle.turnCount) : 0
        @battle.pbRegisterMove(idx, i || 0, false)
      else
        super(idx)
      end
    end
  end
  won = nil
  log = Harness.run_battle(id.to_s, :seed => 5, :setup => setup) { won = EF.fight(id) }
  return won, log
end
def errs(log); return log.errors.map { |e| e[:message] }.join("; ")[0, 400]; end

puts "== the teams"
bad = []
EF::FIGHTS.each do |id, f|
  (f[:foes] + [f[:partner]].compact).each do |t, n|
    [0, 100, 200].each do |off|
      if !GameData::Trainer.exists?(t, n, EF::VERSION + off)
        bad << "#{id}: no #{t} #{EF::VERSION + off}"
        next
      end
      fresh
      pbLoadTrainer(t, n, EF::VERSION + off).party.each do |pk|
        sp = pk.species_data
        learn = sp.moves.select { |l, _m| l <= pk.level }.map { |_l, m| m } + sp.tutor_moves + sp.get_egg_moves
        base = GameData::Species.get_species_form(sp.get_baby_species, 0)
        learn += base.moves.map { |_l, m| m } + base.tutor_moves + base.get_egg_moves
        bad += pk.moves.map(&:id).reject { |m| learn.include?(m) }.map { |m| "#{id}: #{pk.species} can't learn #{m}" }
        bad << "#{id}: #{pk.species} has #{pk.ability_id}" if ![*sp.abilities, *sp.hidden_abilities].include?(pk.ability_id)
      end
    end
  end
end
check("every team exists on all three difficulties, and every move and Ability is its own", bad.uniq.empty?, bad.uniq.join("; "))
fresh(11)
check("nobody has a shield but Zygarde, whose cells run back together", EF::FIGHTS.values.flat_map { |f| f[:foes] }.all? { |t, n|
  tr = pbLoadTrainer(t, n, 5); EventHandlers.trigger(:on_trainer_load, tr); tr.party.map(&:prismfall_boss_id).compact == (n == "Harlan" ? [:EARLY_ZYGARDE] : []) })

puts "== won, and lost"
EF::FIGHTS.each_key do |id|
  fresh
  $player.party = [mon(:MEWTWO, [:PSYSTRIKE, :ICEBEAM, :AURASPHERE, :FLAMETHROWER], 60_000), mon(:LUCARIO, [:AURASPHERE, :FLASHCANNON, :CLOSECOMBAT, :EARTHQUAKE], 60_000)]
  GOT.clear
  won, log = play(id) { |b, i, _r| b.battlers[i].pokemon.species == :MEWTWO ? ((b.battlers[1].pbHasType?(:DARK)) ? 2 : 1) : 0 }
  check("#{id}: beaten, remembered, and it leaves something", won && EF.result(id) == :won && GOT == [EF::FIGHTS[id][:reward]] && errs(log).empty?,
        [won, EF.result(id), GOT, errs(log)].inspect)
  fresh
  $player.party = [mon(:MAGIKARP, [:SPLASH], nil, 5)]
  GOT.clear
  won, log = play(id)
  check("#{id}: lost, and the story goes on with everybody healed", !won && EF.result(id) == :lost && GOT.empty? && $player.party[0].hp == $player.party[0].totalhp &&
        $PokemonGlobal.partner.nil? && errs(log).empty?, [won, EF.result(id), errs(log)].inspect)
end

puts "== what each is about"
fresh
$player.party = [mon(:MEWTWO, [:SPLASH], 60_000)]
hp = nil
_w, log = play(:sigrun, :rounds => 2) { |b, _i, r| b.battlers[1].hp = b.battlers[1].totalhp / 4 if r == 1; 0 }
check("Sigrun: losing after hurting her dragon badly counts", EF.result(:sigrun) == :marked, [EF.result(:sigrun), errs(log)].inspect)
fresh
$player.party = [mon(:MEWTWO, [:SPLASH], 60_000)]
_w, log = play(:anja, :rounds => 3)
check("Anja: her ice is melting", log.text.scan("is melting in the heat!").length >= 2, errs(log))
_w, log = play(:nyx, :rounds => 2)
check("Nyx: nobody is named, not even the Pokemon", log.text.include?("Somebody in the Dark") && !log.text.include?("Nyx") && log.text.include?("???") &&
      %w[Sneasel Zoroark Murkrow Umbreon].none? { |n| log.text.lines.reject { |l| l.include?(">>") || l.include?("[") || l =~ /HP / }.join.include?(n) }, log.text[0, 900])
fresh(11)
$player.party = [mon(:MEWTWO, [:SPLASH], 60_000)]
won, log = play(:harlan, :rounds => 8) { |b, _i, r|
  z = b.battlers[1]
  if r == 1 || r == 2
    z.pbReduceHP(z.hp, false)
    Prismfall::Bosses.process(b)
  elsif r == 4
    z.hp = z.totalhp / 4
  end
  0 }
check("Harlan's comes apart twice, then he calls it off at a third, and it's yours", won && log.text.scan("came apart!").length == 2 && log.text.include?("called") && EF.result(:harlan) == :won, [won, errs(log)].inspect)
fresh
$player.party = [mon(:MEWTWO, [:SPLASH], 60_000)]
_w, log = play(:celestine, :rounds => 2) { |b, i, _r| $dragon = b.battlers[i].pbHasType?(:DRAGON); 0 }
check("Celestine: you're the dragon, whatever you are", $dragon && log.text.include?("is the dragon now!") && errs(log).empty?, errs(log))
fresh
$player.party = [mon(:MEWTWO, [:FLASHCANNON], 60_000, 95)]
st = []
_w, log = play(:celestine, :rounds => 6) { |b, _i, _r| st << [b.battlers[1].pokemonIndex, b.battlers[1].stages[:SPEED]]; b.battlers[1].hp = 1; 0 }
check("and the children shout louder for each one that falls", st.uniq.any? { |_i, v| v >= 2 } && log.text.include?("The children are shouting for") && errs(log).empty?, [st, errs(log)].inspect)
_w, log = play(:stonework, :rounds => 2)
check("Magnus and Bastian fight you and Kaito", log.text.include?("Magnus") && log.text.include?("Bastian") && log.text.include?("Kaito"), errs(log))

puts "== at the gym"
def gym(type, name, version = 0)
  $player.party = [mon(:MEWTWO, [:SPLASH], 60_000), mon(:BLISSEY, [:SPLASH], 60_000)]
  setup = lambda do |battle|
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      @battle.decision = 3 if @battle.turnCount >= 1
      @battle.pbRegisterMove(idx, 0, false)
    end
  end
  Harness.run_battle(name, :seed => 7, :setup => setup) { setBattleRule("canLose"); TrainerBattle.start(type, name, version) }
end
EF::KNOWS.each do |(type, name), (id, lines)|
  v = (type == :CHAMPION_HARLAN) ? 1 : 0
  [:won, :lost].each do |res|
    fresh
    EF.book[id] = res
    Prismfall::FamiliarFaces::CAMEOS.each { |k, c| Prismfall::FamiliarFaces.meet(k) if c[:trainer][0] == type }
    log = gym(type, name, v)
    fam = Prismfall::FamiliarFaces::CAMEOS.values.find { |c| c[:trainer][0] == type }
    check("#{name} knows how it went (#{res})", log.text.scan(lines[res][0, 30]).length == 1 && (!fam || !log.text.include?(fam[:knows][0, 30])) && errs(log).empty?, errs(log))
  end
end
fresh
log = gym(:LEADER_SIGRUN, "Sigrun")
check("never met on the cliffs: she says nothing about it", !log.text.include?("Gullcry"))

puts "== on the maps"
where = { "Sigrun" => [561, 3, 5], "Anja" => [200, 5, 6], "Lamplighter" => [220, 6, 7], "Bastian" => [260, 8, 9], "Magnus" => [260, 8, 9],
          "Celestine" => [304, 10, 11], "Harlan" => [324, 11, 12] }
data = File.expand_path("../../maps_out/Data", __dir__)
iv = lambda { |o, n| o.instance_variable_get(n) }     # built maps are plain data here (no RPG:: readers)
calls = []
where.each do |n, (map, from, till)|
  m = Marshal.load(File.binread(File.join(data, format("Map%03d.rxdata", map))))
  e = iv.call(m, :@events).values.find { |x| iv.call(x, :@name) == "RB Early #{n}" }
  if !e
    check("#{n} is on map #{map}", false)
    next
  end
  pages = iv.call(e, :@pages)
  conds = pages.map { |p| iv.call(p, :@condition) }
  vars = conds.map { |c| iv.call(c, :@variable_valid) ? [iv.call(c, :@variable_id), iv.call(c, :@variable_value)] : nil }
  # Bastian and Magnus come after Kaito has faced Hollis (RB_CH8_STEP 1), or he'd be in two places at once
  starts = (%w[Bastian Magnus].include?(n)) ? [157, 1] : [102, from]
  check("#{n} is on map #{map} from Chapter #{from} until #{till}, and gone once fought", vars[1] == starts && vars[2] == [102, till] &&
        iv.call(conds[3], :@self_switch_valid) && iv.call(conds[3], :@self_switch_ch) == "A", vars.inspect)
  calls += pages.flat_map { |p| iv.call(p, :@list).map { |c| iv.call(c, :@parameters).join(" ") } }.join(" ").scan(/EarlyFaces\.fight\(:(\w+)\)/).flatten
end
check("the six events call the six fights", calls.uniq.map(&:to_sym).sort == EF::FIGHTS.keys.sort, calls.uniq.inspect)
Prismfall::Reboot.act1 = false
check("and none of them is on the old story's maps", where.all? { |n, (map, *_)| Prismfall::Reboot.left_out?(map, "RB Early #{n}") })

puts "\n#{$fails.empty? ? 'ALL PASSED' : "#{$fails.length} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
