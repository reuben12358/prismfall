#===============================================================================
# The battle info screen's facts (Core 076; EBDX Bridge 020 draws them). Claude, 2026-12-22.
#   PRISM_RUN_DIR=<private run dir> ruby tools/harness/run_battle_info.rb
# Real Essentials v21.1 battles, read at each of the player's turns. Checks that the pages say what the battle has shown
# and nothing else: a foe's Ability only once seen, moves only once used, never its item; a rock or Light Clay on their
# side stays hidden until the fifth turn has gone; Illusion holds; the field's effects follow the move hints' rule.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
load File.join(HARNESS_DIR, "probes.rb")

RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok, detail]
  $stdout.puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{detail.to_s.empty? ? '' : "  (#{detail})"}"
end

def mk(*a, **k); Harness::Probes.mk(*a, **k); end

I = Prismfall::BattleInfo
Harness.new_game_state
$PokemonSystem ||= PokemonSystem.new

# mine / theirs: the move slot used on each turn (the last one repeats). The block sees (battle, own battler, turn) at
# every one of the player's turns; its values come back as a list.
def battle(party:, foe:, mine: [0], theirs: [0], turns: 1, field: :NONE, &blk)
  $player.badges = Array.new(18, true)
  $player.party = party
  out = []
  setup = lambda do |battle|
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      n = @battle.turnCount
      if @battle.pbOwnedByPlayer?(idx)
        out << blk.call(@battle, @battle.battlers[idx], n)
        next @battle.decision = 3 if out.length >= turns
        @battle.pbRegisterMove(idx, mine[[n, mine.length - 1].min], false)
      else
        @battle.pbRegisterMove(idx, theirs[[n, theirs.length - 1].min], false)
      end
    end
  end
  log = Harness.run_battle("battle info", :seed => 7, :setup => setup) do
    setBattleRule("field", (field == :NONE) ? "none" : field)
    setBattleRule("canLose")
    setBattleRule("cannotRun")
    WildBattle.start(foe)
  end
  $stdout.puts "  battle errors: #{log.errors.map { |e| e.to_s[0, 300] }.join(' | ')}" if !log.errors.empty?
  check("  the battle ran without an error", false, log.errors.first.to_s[0, 200]) if !log.errors.empty?
  return out
end

def page(bt, i); I.battler_page(bt, bt.battlers[i]); end
def value(list, name); (list.find { |l| l[0] == name } || [])[1]; end
def set_mode(mode); Prismfall::Difficulty.set(mode); end

set_mode(:STANDARD)
wall = lambda { |*m| mk(:SNORLAX, 60, moves: m) }

#--- what a foe has shown -------------------------------------------------------------------------------------------
foe = mk(:BULBASAUR, 50, moves: [:GROWL, :LEECHSEED], item: :LEFTOVERS)
r = battle(party: [wall.call(:SPLASH)], foe: foe, theirs: [0, 1], turns: 3) { |bt, b, n| [page(bt, 1), page(bt, 0), I.pages(bt).map { |p| p[:kind] }] }
check("turn 1: the foe's Ability isn't seen, no moves, no item, no stat changes",
      r[0][0][:ability] == "Not seen yet" && r[0][0][:moves] == [] && !r[0][0].key?(:item) && r[0][0][:stages].all? { |_t, v| v == 0 }, r[0][0].inspect)
check("turn 2: Growl is on its list, and your Attack reads -1", r[1][0][:moves] == ["Growl"] && value(r[1][1][:stages], "Attack") == -1,
      [r[1][0][:moves], r[1][1][:stages]].inspect)
check("turn 3: Leech Seed too, and yours is Seeded", r[2][0][:moves] == ["Growl", "Leech Seed"] && r[2][1][:lines].any? { |l| l[0] == "Seeded" },
      [r[2][0][:moves], r[2][1][:lines]].inspect)
check("yours shows its Ability and item, not a list of moves seen", r[0][1][:ability] != "Not seen yet" && r[0][1][:item] && r[0][1][:moves].nil?)
check("no field: the pages are the battle, their Pokemon, yours", r[0][2] == [:battle, :battler, :battler], r[0][2].inspect)

r = battle(party: [wall.call(:SPLASH)], foe: mk(:GYARADOS, 50, moves: [:SPLASH], ability: :INTIMIDATE), turns: 1) { |bt, _b, _n| page(bt, 1) }
check("Intimidate has shown itself: the Ability is named", r[0][:ability] == "Intimidate", r[0][:ability].inspect)

#--- turn counts ----------------------------------------------------------------------------------------------------
count = lambda { |bt, name, side = nil| p = I.battle_page(bt); value(side ? p[side] : p[:lines], name) }
r = battle(party: [wall.call(:SPLASH)], foe: mk(:SNORLAX, 60, moves: [:RAINDANCE, :SPLASH], item: :DAMPROCK), theirs: [0, 1], turns: 9) { |bt, _b, _n| count.call(bt, "Rain") }
check("their Rain Dance with a Damp Rock counts 4, 3, 2, 1, then the three turns really left",
      r == [nil, "4 turns", "3 turns", "2 turns", "last turn", "3 turns", "2 turns", "last turn", nil], r.inspect)
r = battle(party: [wall.call(:SPLASH)], foe: mk(:SNORLAX, 60, moves: [:RAINDANCE, :SPLASH]), theirs: [0, 1], turns: 6) { |bt, _b, _n| count.call(bt, "Rain") }
check("without one it reads the same and simply ends", r == [nil, "4 turns", "3 turns", "2 turns", "last turn", nil], r.inspect)
r = battle(party: [mk(:SNORLAX, 60, moves: [:RAINDANCE, :SPLASH], item: :DAMPROCK)], foe: wall.call(:SPLASH), mine: [0, 1], turns: 3) { |bt, _b, _n| count.call(bt, "Rain") }
check("your own Damp Rock is counted in full", r == [nil, "7 turns", "6 turns"], r.inspect)
r = battle(party: [wall.call(:SPLASH)], foe: mk(:SNORLAX, 60, moves: [:REFLECT, :SPLASH], item: :LIGHTCLAY), theirs: [0, 1], turns: 7) { |bt, _b, _n| count.call(bt, "Reflect", :theirs) }
check("their Light Clay stays hidden the same way", r == [nil, "4 turns", "3 turns", "2 turns", "last turn", "3 turns", "2 turns"], r.inspect)
r = battle(party: [wall.call(:SPIKES)], foe: wall.call(:STEALTHROCK), turns: 3) { |bt, _b, _n| [count.call(bt, "Spikes", :theirs), count.call(bt, "Stealth Rock", :mine)] }
check("hazards: Spikes 2 of 3 on their side, Stealth Rock on yours", r[2] == ["2 of 3", ""], r.inspect)

#--- what must stay unsaid ------------------------------------------------------------------------------------------
r = battle(party: [wall.call(:SPLASH)], foe: mk(:BULBASAUR, 50, moves: [:TACKLE]), turns: 1) do |bt, b, _n|
  f = bt.battlers[1]
  b.pbSleep("") rescue b.status = :SLEEP
  b.effects[PBEffects::Confusion] = 4
  first = page(bt, 0)[:lines]
  I.saw_move(bt, f, :FISSURE)
  called = page(bt, 1)[:moves]
  other = mk(:CHARIZARD, 50)
  f.effects[PBEffects::Illusion] = other
  I.saw_ability(bt, f)
  ill = page(bt, 1)
  f.effects[PBEffects::Illusion] = nil
  [first, called, ill, page(bt, 1)]
end
check("sleep and confusion carry no turn count", value(r[0][0], "Confused") == "" && r[0][0].none? { |l| l[1].to_s =~ /\d/ }, r[0][0].inspect)
check("a move it called through Metronome isn't listed as its own", r[0][1] == [], r[0][1].inspect)
check("under Illusion the page is the disguise's: name and types", r[0][2][:title] =~ /Charizard/i && r[0][2][:types] == [:FIRE, :FLYING], r[0][2].inspect)
check("  and what the disguise showed isn't told about the real one", r[0][3][:ability] == "Not seen yet", r[0][3][:ability].inspect)

#--- the field, by difficulty ---------------------------------------------------------------------------------------
forget = lambda { FieldEffects::FieldNotes.data = {} }
look = lambda { battle(party: [wall.call(:SPLASH)], foe: mk(:BULBASAUR, 50, moves: [:TACKLE]), field: :VOLCANIC, turns: 1) { |bt, _b, _n| [I.field_page(bt), page(bt, 1)] }[0] }
forget.call
set_mode(:CASUAL)
c = look.call
forget.call
set_mode(:STANDARD)
s1 = look.call
s2 = look.call
set_mode(:HARD)
h = look.call
check("Casual: the field's effects are there from the first battle", c[0][:lines].length > 3, c[0][:lines].length)
check("Standard: a new field gives its name and one line; the next battle on it gives the effects",
      s1[0][:title] == c[0][:title] && s1[0][:lines].length == 1 && s2[0][:lines] == c[0][:lines], [s1[0], s2[0][:lines].length].inspect)
check("Hard: the field's name and nothing else, and no types for the foe", h[0][:title] == c[0][:title] && h[0][:lines].empty? && !h[1].key?(:types) && c[1][:types], h.inspect)

#--- every effect at once: nothing breaks ---------------------------------------------------------------------------
set_mode(:CASUAL)
r = battle(party: [wall.call(:SPLASH)], foe: mk(:BULBASAUR, 50, moves: [:TACKLE]), turns: 1) do |bt, b, _n|
  saved = b.effects.dup
  bad = []
  begin
    I::BATTLER_EFFECTS.each do |id, _t, how|
      next bad << id if !PBEffects.const_defined?(id)
      b.effects[PBEffects.const_get(id)] = (how == :on) ? true : 2
      b.effects[PBEffects::DisableMove] = :TACKLE if id == :Disable
      b.effects[PBEffects::EncoreMove] = :TACKLE if id == :Encore
    end
    n = page(bt, 0)[:lines].length
    (I::FIELD_TURNS + I::SIDE_TURNS + I::SIDE_LAYERS + I::SIDE_FLAGS).each { |id, *_| bad << id if !PBEffects.const_defined?(id) }
  ensure
    saved.each_with_index { |v, i| b.effects[i] = v } if saved.is_a?(Array)
    saved.each { |k, v| b.effects[k] = v } if saved.is_a?(Hash)
  end
  [n, bad]
end
check("every effect on the list exists and shows (#{r[0][0]} lines with all of them on)", r[0][1].empty? && r[0][0] >= 30, r.inspect)

passed = RESULTS.count { |x| x[1] }
$stdout.puts "Battle info: #{passed} / #{RESULTS.length} passed"
exit(passed == RESULTS.length ? 0 : 1)
