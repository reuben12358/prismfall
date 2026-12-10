#===============================================================================
# Prismfall Field Effects - headless test of :CHESS_BOARD (after Reborn's Chess Board, with Rejuvenation's castling
# and gambits): the floor of the Accord Palace.
#   PRISM_RUN_DIR=<private run copy> [PRISM_COMPILE=1] ruby tools/harness/run_chess_board.rb
# Through the real Essentials v21.1 battle code, the player's moves scripted and the damage rolls fixed:
#   1. the pieces: who is what, the King's Rock and Supreme Overlord, the foe's side, a wild Pokemon
#   2. what each piece gets: the Pawn's stand, the entry boosts, the King's priority, the Queen's x1.5, the Knight's
#      x3 into a Queen
#   3. chess moves and gambits against the same hits with no field
#   4. Calm Mind, Nasty Plot, Trick Room, King's Shield, castling, the seed
#   5. the board upended -> Grand Stage; the two palace maps take the field
# Prints one line per check; writes REPORT.md and transcript.txt to PRISM_OUT if it is set. Exit 1 on any failure.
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

def mk(species, level, moves, item = nil)
  p = Pokemon.new(species, level)
  GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
  p.forget_all_moves
  moves.each { |m| p.learn_move(m) }
  p.item = item if item
  p.nature = :HARDY          # no nature swing: the damage figures are compared with each other
  p.ability_index = 0        # nor a random ability (Snorlax's Thick Fat halves the Fire hits and their rounding with them)
  p.calc_stats
  p.heal
  p
end

# A test Pokemon that can't be knocked out and moves first (logic checks, not balance).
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

# setup: fixed damage rolls, the player's side scripted by `chooser` (a move id per turn, nil = stop the battle),
# `first` run once at the first command phase (the arena's state exists by then), and after every round `snap`.
def staged(rows, chooser, first: nil, &snap)
  lambda do |battle|
    battle.define_singleton_method(:pbRandom) { |x| x / 2 }
    did = false
    ai = battle.instance_variable_get(:@battleAI)
    orig = ai.method(:pbDefaultChooseEnemyCommand)
    ai.define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      b = @battle.battlers[idx]
      next orig.call(idx) if !@battle.pbOwnedByPlayer?(idx)
      if !did
        did = true
        first&.call(@battle)
      end
      mv = chooser.call(@battle, b)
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
      orig.call(idx) if !@battle.pbRegisterMove(idx, i, false)
    end
    battle.define_singleton_method(:pbEndOfRoundPhase) do
      ret = super()
      row = snap.call(self)
      rows << row if row
      ret
    end
  end
end

def run(title, setup)
  log = Harness.run_battle(title, :seed => 7, :setup => setup) { yield }
  TRANSCRIPT << "" << log.text
  log.errors.each { |e| check("no engine error in '#{title}'", false, "#{e[:class]}: #{e[:message]} #{e[:backtrace].first(3).join(' ')}") }
  log
end

def queue(*moves)
  q = moves.dup
  proc { |_battle, _b| q.shift }
end

FE = FieldEffects
CH = FieldEffects::Chess

def ratio(a, b); (b && b > 0 && a) ? (a.to_f / b) : 0; end
def near(x, want, tol = 0.02); (x - want).abs < tol; end
def splash(species, level = 100, item = nil); mk(species, level, [:SPLASH], item); end

# The player's party against a foe party on `field`, the player's lead using `moves` in order.
# After every round `snap` is called with the battle; rows and the log come back.
def play(title, field, mine, theirs, moves, double: false, wild: nil, &snap)
  fresh
  $player.party = mine
  rows = []
  log = run(title, staged(rows, queue(*moves), &snap)) do
    setBattleRule("canLose"); setBattleRule("field", field)
    setBattleRule("double") if double
    if wild
      WildBattle.start_core(wild)
    else
      TrainerBattle.start_core(foe_trainer(theirs))
    end
  end
  [rows, log]
end

#-------------------------------------------------------------------------------
section("1. The pieces")
six = lambda do |rock_on = nil|
  [[:GARCHOMP, nil], [:SKARMORY, nil], [:RAMPARDOS, nil], [:NINJASK, nil], [:ALAKAZAM, nil], [:VOLCARONA, nil]].map do |sp, _|
    splash(sp, 100, sp == rock_on ? :KINGSROCK : nil)
  end
end
board = nil
rows, log = play("Chess Board: six against four", :CHESS_BOARD, six.call,
                 [splash(:SNORLAX), splash(:RAMPARDOS), splash(:CHANSEY), splash(:MEWTWO)], [:SPLASH]) { |b| board ||= CH.board(b)[:pieces].dup; [1] }
mine = (0..5).map { |n| board && board[[0, n]] }
check("the player's six: lead Pawn, Skarmory Rook, Rampardos Bishop, Ninjask Knight, Alakazam (least HP) King, last Queen",
      mine == [:PAWN, :ROOK, :BISHOP, :KNIGHT, :KING, :QUEEN], mine.inspect)
theirs = (0..3).map { |n| board && board[[1, n]] }
check("the foe's four: lead Pawn, Rampardos (least HP of the two left) King, Chansey Rook, last Queen",
      theirs == [:PAWN, :KING, :ROOK, :QUEEN], theirs.inspect)
check("the player is told their pieces when the board is set",
      log.text.include?("Your pieces: Garchomp (Pawn), Skarmory (Rook), Rampardos (Bishop), Ninjask (Knight), Alakazam (King), Volcarona (Queen)."), "")
check("and each Pokemon says its piece as it takes its square", log.text.include?("took a Pawn's square at the front of the board!"), "")

board = nil
play("Chess Board: a King's Rock", :CHESS_BOARD, six.call(:RAMPARDOS), [splash(:SNORLAX), splash(:MEWTWO)], [:SPLASH]) { |b| board ||= CH.board(b)[:pieces].dup; [1] }
mine = (0..5).map { |n| board && board[[0, n]] }
check("a King's Rock makes its holder the King (Rampardos), and Alakazam plays as a Bishop",
      mine == [:PAWN, :ROOK, :KING, :KNIGHT, :BISHOP, :QUEEN], mine.inspect)

board = nil
play("Chess Board: Supreme Overlord", :CHESS_BOARD,
     [splash(:GARCHOMP), splash(:ALAKAZAM), splash(:KINGAMBIT), splash(:VOLCARONA)].each { |p| p.ability = :SUPREMEOVERLORD if p.species == :KINGAMBIT },
     [splash(:SNORLAX), splash(:MEWTWO)], [:SPLASH]) { |b| board ||= CH.board(b)[:pieces].dup; [1] }
mine = (0..3).map { |n| board && board[[0, n]] }
check("a Supreme Overlord is the King over lower HP (Kingambit King, Alakazam a Bishop)", mine == [:PAWN, :BISHOP, :KING, :QUEEN], mine.inspect)

board = nil
play("Chess Board: a wild Pokemon", :CHESS_BOARD, [splash(:GARCHOMP), splash(:VOLCARONA)], nil, [:SPLASH],
     :wild => [[:CLEFABLE, 50]].flatten) { |b| board ||= CH.board(b)[:pieces].dup; [1] }
check("a wild Pokemon alone is its side's Queen", board && board[[1, 0]] == :QUEEN, board.inspect)

#-------------------------------------------------------------------------------
section("2. What each piece gets")
# A lone Mew (the Queen) knocks its way through a party of four Lv 5 pieces.
seen = {}
rows, log = play("Chess Board: the Pawn's stand, then each piece in turn", :CHESS_BOARD, [god(mk(:MEW, 100, [:AURASPHERE]))],
                 [mk(:SNORLAX, 5, [:TACKLE]), mk(:RAMPARDOS, 5, [:TACKLE, :GROWL]), mk(:CHANSEY, 5, [:TACKLE]), mk(:ALAKAZAM, 5, [:TACKLE])],
                 [:AURASPHERE] * 12) { |b|
  foe = b.battlers[1]
  me  = b.battlers[0]
  if !foe.fainted?
    tackle = foe.moves.find { |m| m.id == :TACKLE }
    growl  = foe.moves.find { |m| m.id == :GROWL }
    seen[foe.species] ||= { :piece => CH.piece(b, foe), :def => foe.stages[:DEFENSE], :spdef => foe.stages[:SPECIAL_DEFENSE],
                            :atk => foe.stages[:ATTACK], :spatk => foe.stages[:SPECIAL_ATTACK], :hp => foe.hp,
                            :pri => tackle && FE.priority_change(b, foe, tackle), :pri_status => growl && FE.priority_change(b, foe, growl),
                            :into_queen => tackle && FE.damage_multiplier(b, foe, me, tackle, :NORMAL) }
  end
  [me.stages[:DEFENSE], me.stages[:SPECIAL_DEFENSE], CH.piece(b, me)]
}
check("the Pawn, hit from full HP by a blow that would take it, holds on 1 HP", seen[:SNORLAX] && seen[:SNORLAX][:piece] == :PAWN && seen[:SNORLAX][:hp] == 1, seen[:SNORLAX].inspect)
check("and says so, once (the second blow takes it)", log.text.scan("held its square!").length == 1 && seen.length == 4, seen.keys.inspect)
check("the Rook comes in with +1 Defense and +1 Sp. Def", seen[:CHANSEY] && seen[:CHANSEY][:piece] == :ROOK && seen[:CHANSEY][:def] == 1 && seen[:CHANSEY][:spdef] == 1, seen[:CHANSEY].inspect)
check("the King's attacks have +1 priority and its status moves do not",
      seen[:RAMPARDOS] && seen[:RAMPARDOS][:piece] == :KING && seen[:RAMPARDOS][:pri] == 1 && seen[:RAMPARDOS][:pri_status] == 0, seen[:RAMPARDOS].inspect)
king_turn = log.text.split(/^--- Turn \d+ ---$/).find { |t| t.include?("Rampardos used Tackle!") }
check("so the King's Tackle comes before a far faster foe's move, in the same turn",
      king_turn && king_turn.index("Rampardos used Tackle!") < (king_turn.index("Mew used Aura Sphere!") || -1), king_turn.to_s[0, 160])
check("the Queen comes in with +1 Defense and +1 Sp. Def (the foe's last, and the player's lone Mew)",
      seen[:ALAKAZAM] && seen[:ALAKAZAM][:piece] == :QUEEN && seen[:ALAKAZAM][:def] == 1 && seen[:ALAKAZAM][:spdef] == 1 &&
      rows[0] == [1, 1, :QUEEN], [seen[:ALAKAZAM], rows[0]].inspect)

# The Knight into the Queen, the Bishop's boosts, the Queen's own x1.5: read off the field's multiplier with each piece in.
seen = {}
play("Chess Board: a Knight and a Bishop come in against a Queen", :CHESS_BOARD, [god(mk(:MEW, 100, [:AURASPHERE]))],
     [mk(:SNORLAX, 5, [:TACKLE]), mk(:CHANSEY, 5, [:TACKLE], :KINGSROCK), mk(:NINJASK, 5, [:TACKLE]), mk(:RAMPARDOS, 5, [:TACKLE]), mk(:MEWTWO, 5, [:TACKLE])],
     [:AURASPHERE] * 14) { |b|
  foe = b.battlers[1]
  me  = b.battlers[0]
  if !foe.fainted?
    seen[foe.species] ||= { :piece => CH.piece(b, foe), :atk => foe.stages[:ATTACK], :spatk => foe.stages[:SPECIAL_ATTACK],
                            :into_queen => FE.damage_multiplier(b, foe, me, foe.moves[0], :NORMAL),
                            :queen_out  => FE.damage_multiplier(b, me, foe, me.moves[0], :FIGHTING) }
  end
  [1]
}
check("the Knight deals x3 into a Queen", seen[:NINJASK] && seen[:NINJASK][:piece] == :KNIGHT && near(seen[:NINJASK][:into_queen], 3.0), seen[:NINJASK].inspect)
check("the Bishop comes in with +1 Attack and +1 Sp. Atk, and gets no multiplier of its own",
      seen[:RAMPARDOS] && seen[:RAMPARDOS][:piece] == :BISHOP && seen[:RAMPARDOS][:atk] == 1 && seen[:RAMPARDOS][:spatk] == 1 && near(seen[:RAMPARDOS][:into_queen], 1.0), seen[:RAMPARDOS].inspect)
check("the Queen's own attacks are x1.5, and a Queen's into a Queen is x1.5 as well",
      seen[:NINJASK] && near(seen[:NINJASK][:queen_out], 1.5) && seen[:MEWTWO] && near(seen[:MEWTWO][:into_queen], 1.5), [seen[:NINJASK], seen[:MEWTWO]].inspect)

#-------------------------------------------------------------------------------
section("3. Chess moves and gambits, against the same hits with no field")
# Mew leads a party of two, so it is a Pawn and has no multiplier of its own; the wall leads a party of two as well.
def hits(title, field, moves, wall)
  rows, log = play(title, field, [god(mk(:MEW, 100, [moves.first])), splash(:MAGIKARP)],
                   [god(mk(wall, 5, [:SPLASH]), :speed => 1), splash(:MAGIKARP, 5)], moves) { |b| [b.battlers[1].hp] }
  hp = [60_000] + rows.map { |r| r[0] }
  [hp.each_cons(2).map { |a, b| a - b }, log]
end
list = [:STRENGTH, :PSYCHIC, :ANCIENTPOWER, :SMARTSTRIKE, :SHADOWSNEAK, :TACKLE]
on, log_on = hits("Chess Board: six moves into a wall", :CHESS_BOARD, list, :BLASTOISE)
off, _     = hits("No field: the same six moves", :NONE, list, :BLASTOISE)
r = list.each_with_index.map { |m, i| [m, ratio(on[i], off[i]).round(3)] }.to_h
check("chess moves x1.5 (Strength, Psychic, Ancient Power)", near(r[:STRENGTH], 1.5) && near(r[:PSYCHIC], 1.5) && near(r[:ANCIENTPOWER], 1.5), r.inspect)
check("gambits x1.5 (Smart Strike, Shadow Sneak), and Tackle is untouched", near(r[:SMARTSTRIKE], 1.5) && near(r[:SHADOWSNEAK], 1.5) && near(r[:TACKLE], 1.0), r.inspect)
check("the board speaks for the Pokemon", log_on.text.include?("across the board like a piece!") && log_on.text.include?("played a gambit!"), "")
fly, _  = hits("Chess Board: Psychic into a Flying type", :CHESS_BOARD, [:PSYCHIC], :PIDGEOT)
fly0, _ = hits("No field: Psychic into a Flying type", :NONE, [:PSYCHIC], :PIDGEOT)
check("a chess move is also Rock type: Psychic is super effective on a Flying type (x1.5 x 2 = x3)", near(ratio(fly[0], fly0[0]), 3.0, 0.04), ratio(fly[0], fly0[0]).round(3))
dull, _  = hits("Chess Board: Strength into Oblivious", :CHESS_BOARD, [:STRENGTH], :SLOWPOKE)
dull0, _ = hits("No field: Strength into Oblivious", :NONE, [:STRENGTH], :SLOWPOKE)
check("x2 again into Oblivious (x3 in all)", near(ratio(dull[0], dull0[0]), 3.0, 0.04), ratio(dull[0], dull0[0]).round(3))
keen, _  = hits("Chess Board: Strength into Synchronize", :CHESS_BOARD, [:STRENGTH], :ABRA)
keen0, _ = hits("No field: Strength into Synchronize", :NONE, [:STRENGTH], :ABRA)
check("halved into Synchronize (x0.75 in all)", near(ratio(keen[0], keen0[0]), 0.75), ratio(keen[0], keen0[0]).round(3))

#-------------------------------------------------------------------------------
section("4. Thinking ahead, King's Shield, castling, the seed")
rows, log = play("Chess Board: Calm Mind, Nasty Plot, Trick Room", :CHESS_BOARD, [god(mk(:MEW, 100, [:CALMMIND])), splash(:MAGIKARP)],
                 [god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1), splash(:MAGIKARP)], [:CALMMIND, :NASTYPLOT, :TRICKROOM]) { |b|
  me = b.battlers[0]
  [me.stages[:SPECIAL_ATTACK], me.stages[:SPECIAL_DEFENSE], b.field.effects[PBEffects::TrickRoom]]
}
check("Calm Mind raises Sp. Atk and Sp. Def two stages", rows[0] && rows[0][0] == 2 && rows[0][1] == 2, rows[0].inspect)
check("Nasty Plot raises Sp. Atk three stages (2 + 3 = 5)", rows[1] && rows[1][0] == 5, rows[1].inspect)
check("Trick Room lasts 3 turns longer (7 left after its own round)", rows[2] && rows[2][2] == 7, rows[2].inspect)

rows, log = play("Chess Board: King's Shield against a status move", :CHESS_BOARD, [god(mk(:MEW, 100, [:KINGSSHIELD])), splash(:MAGIKARP)],
                 [god(mk(:SNORLAX, 100, [:GROWL]), :speed => 1), splash(:MAGIKARP)], [:KINGSSHIELD]) { |b| [b.battlers[0].stages[:ATTACK]] }
check("King's Shield stops a status move on the board (Growl does nothing)", rows[0] == [0] && log.text.include?("protected itself!"), rows.inspect)
rows0, _ = play("No field: King's Shield against a status move", :NONE, [god(mk(:MEW, 100, [:KINGSSHIELD])), splash(:MAGIKARP)],
                [god(mk(:SNORLAX, 100, [:GROWL]), :speed => 1), splash(:MAGIKARP)], [:KINGSSHIELD]) { |b| [b.battlers[0].stages[:ATTACK]] }
check("(with no field the Growl goes through, as in the base game)", rows0[0] == [-1], rows0.inspect)
rows, log = play("Chess Board: a contact move into King's Shield", :CHESS_BOARD, [god(mk(:MEW, 100, [:KINGSSHIELD])), splash(:MAGIKARP)],
                 [god(mk(:SNORLAX, 100, [:TACKLE]), :speed => 1), splash(:MAGIKARP)], [:KINGSSHIELD]) { |b| f = b.battlers[1]; [f.stages[:ATTACK], f.stages[:SPECIAL_ATTACK]] }
check("a contact move into King's Shield loses a stage of Attack and of Sp. Atk", rows[0] == [-1, -1], rows.inspect)

rows, log = play("Chess Board: castling", :CHESS_BOARD, [god(mk(:MEW, 100, [:ALLYSWITCH])), god(mk(:GARDEVOIR, 100, [:SPLASH])), splash(:MAGIKARP)],
                 [god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1), god(mk(:BLISSEY, 100, [:SPLASH]), :speed => 1), splash(:MAGIKARP)],
                 [:ALLYSWITCH, :SPLASH, :ALLYSWITCH, :SPLASH], :double => true) { |b|
  mew  = b.allSameSideBattlers(0).find { |x| x.species == :MEW }
  gard = b.allSameSideBattlers(0).find { |x| x.species == :GARDEVOIR }
  [mew && mew.stages[:DEFENSE], mew && mew.stages[:SPECIAL_DEFENSE], gard && gard.stages[:ATTACK], gard && gard.stages[:SPECIAL_ATTACK],
   mew && CH.piece(b, mew), gard && CH.piece(b, gard)]
}
check("alone on a side in a double battle, both leads are Pawns", rows[0] && rows[0][4] == :PAWN && rows[0][5] == :PAWN, rows[0].inspect)
check("castling: Ally Switch gives the user +1 Defense and +1 Sp. Def and its partner +1 Attack and +1 Sp. Atk",
      rows[0] && rows[0][0, 4] == [1, 1, 1, 1] && log.text.include?("castled!"), rows[0].inspect)
check("once a side: the second Ally Switch adds nothing", rows.last && rows.last[0, 4] == [1, 1, 1, 1] && log.text.scan("castled!").length == 1, rows.last.inspect)

rows, log = play("Chess Board: the Synthetic Seed", :CHESS_BOARD, [god(mk(:MEW, 100, [:SPLASH], :SYNTHETICSEED)), splash(:MAGIKARP)],
                 [god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1), splash(:MAGIKARP)], [:SPLASH]) { |b| me = b.battlers[0]; [me.stages[:SPECIAL_ATTACK], me.item_id] }
check("Synthetic Seed: +1 Sp. Atk, used up, and a Magic Coat goes up", rows[0] == [1, nil] && log.text.include?("set a Magic Coat around it!"), rows.inspect)

#-------------------------------------------------------------------------------
section("5. The board upended; the palace")
rows, log = play("Chess Board: Stomping Tantrum twice", :CHESS_BOARD, [god(mk(:MEW, 100, [:STOMPINGTANTRUM])), splash(:MAGIKARP)],
                 [god(mk(:SNORLAX, 100, [:SPLASH]), :speed => 1), splash(:MAGIKARP)], [:STOMPINGTANTRUM, :STOMPINGTANTRUM, :SPLASH]) { |b| [FE.current(b)] }
check("one Stomping Tantrum rattles the board, the second upends it -> Grand Stage",
      rows[0] == [:CHESS_BOARD] && rows[1] == [:GRAND_STAGE] && log.text.include?("The pieces rattle on their squares...") &&
      log.text.include?("The board was upended!"), rows.inspect)

FakeBattle = Struct.new(:wild) do
  def wildBattle?; wild; end
  def opponent; nil; end
  def environment; :None; end
end
FakeMap = Struct.new(:map_id)
keep_map = $game_map
begin
  got = [486, 487, 488, 492].map { |mid| $game_map = FakeMap.new(mid); [mid, FE.default_field_for_battle(FakeBattle.new(false))[0]] }.to_h
  check("the Court of Wardens and the Throne Room are the Chess Board; the Gallery and the Entrance Hall stay the Grand Stage",
        got == { 486 => :CHESS_BOARD, 487 => :CHESS_BOARD, 488 => :GRAND_STAGE, 492 => :GRAND_STAGE }, got.inspect)
ensure
  $game_map = keep_map
end

#-------------------------------------------------------------------------------
fails = RESULTS.count { |_n, ok, _d| ok == false }
total = RESULTS.count { |_n, ok, _d| !ok.nil? }
puts "", "#{total - fails}/#{total} checks passed"
if OUT && !OUT.empty?
  lines = ["# Chess Board - headless test", "", "#{total - fails}/#{total} checks passed (tools/harness/run_chess_board.rb).", ""]
  RESULTS.each { |n, ok, d| lines << (ok.nil? ? "\n## #{n}" : "- #{ok ? 'PASS' : '**FAIL**'} #{n}#{ok || d.empty? ? '' : " (#{d})"}") }
  File.write(File.join(OUT, "REPORT.md"), lines.join("\n") + "\n")
  File.write(File.join(OUT, "transcript.txt"), TRANSCRIPT.join("\n"))
end
exit(fails.zero? ? 0 : 1)
