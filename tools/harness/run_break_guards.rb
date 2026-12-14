#===============================================================================
# Prismfall - headless tests of the break-hunt guards (2026-12-14)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_break_guards.rb
# 1. A blackout ends the event that ran the battle (049_BlackoutEndsEvent.rb): a lost battle the player can't lose
#    stops the event, and the event or common event that called it, before the next command; wins, canLose battles
#    and draws/losses outside events change nothing.
# 2. Interludes lend a team: its held items can't be taken into the PC's Bag, the PC's items can't be given to it,
#    and anything that got across some other way is squared when the scene ends (028_Interludes.rb).
# 3. A sound a map plays that isn't in Audio/ falls back to the nearest stock sound (050_SoundFallbacks.rb).
#===============================================================================
load File.join(__dir__, "boot.rb")
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

Harness.new_game_state
$prismfall = Prismfall::SaveState.new if !$prismfall
# Only the handler under test: the others (Shadow Pokemon, EBDX) want a live battle's state.
EventHandlers.remove(:on_end_battle, :check_ready_to_purify)

# The harness's RPG classes are empty stubs; the interpreter only reads code, indent and parameters.
TestCommand = Struct.new(:code, :indent, :parameters)
def cmd(code, indent, params)
  TestCommand.new(code, indent, params)
end

def script(src, indent = 0) = cmd(355, indent, [src])
def switch_on(id, indent = 0) = cmd(121, indent, [id, id, 0])
def list_of(*cmds) = cmds + [cmd(0, 0, [])]

# Runs an interpreter on a list until it stops (or 200 updates).
def run_list(list)
  it = Interpreter.new(0, false)
  it.setup(list, 0)
  200.times do
    break if !it.running?
    it.update
  end
  return it
end

def battle_end(decision, can_lose) = "EventHandlers.trigger(:on_end_battle, #{decision}, #{can_lose})"

S = [151, 152, 153, 154, 155]
def reset_switches = S.each { |s| $game_switches[s] = false }

# --- 1. Blackout ---------------------------------------------------------------
reset_switches
it = run_list(list_of(switch_on(S[0]), script(battle_end(2, false)), switch_on(S[1]), switch_on(S[2])))
check("a loss with no canLose ends the event: commands before the battle ran, none after",
      $game_switches[S[0]] && !$game_switches[S[1]] && !$game_switches[S[2]] && !it.running?,
      S.first(3).map { |s| $game_switches[s] }.inspect)
reset_switches
run_list(list_of(script(battle_end(5, false)), switch_on(S[1])))
check("a draw with no canLose ends it too", !$game_switches[S[1]])
reset_switches
run_list(list_of(script(battle_end(1, false)), switch_on(S[1])))
check("a win carries on", $game_switches[S[1]])
reset_switches
run_list(list_of(script(battle_end(2, true)), switch_on(S[1])))
check("a loss the player may take (canLose) carries on", $game_switches[S[1]])
reset_switches
run_list(list_of(script(battle_end(3, false)), switch_on(S[1])))
check("running away carries on", $game_switches[S[1]])
reset_switches
run_list(list_of(script("if pbTrainerBattleStub; else; #{battle_end(2, false)}; end".sub("pbTrainerBattleStub", "false")),
                 cmd(111, 0, [12, "true"]), switch_on(S[1], 1), cmd(0, 1, []), cmd(412, 0, []), switch_on(S[2])))
check("a battle inside a conditional: nothing after it runs", !$game_switches[S[1]] && !$game_switches[S[2]])

# A common event (child interpreter) that loses: it stops, and so does the event that called it.
reset_switches
inner = list_of(script(battle_end(2, false)), switch_on(S[1]))
outer = list_of(script("@child_interpreter = Interpreter.new(@depth + 1); @child_interpreter.setup($pf_test_inner, 0)"),
                switch_on(S[2]))
$pf_test_inner = inner
run_list(outer)
check("a loss inside a called common event ends it and the event that called it", !$game_switches[S[1]] && !$game_switches[S[2]],
      [$game_switches[S[1]], $game_switches[S[2]]].inspect)

# A loss outside any event (a wild encounter on foot) dooms nobody: the next event runs whole.
reset_switches
EventHandlers.trigger(:on_end_battle, 2, false)
run_list(list_of(switch_on(S[3])))
check("a loss outside events leaves the next event alone", $game_switches[S[3]])
check("  and nothing is left marked", Prismfall::BlackoutGuard.doomed.empty? && Prismfall::BlackoutGuard.running.empty?)

# The next event after a blackout runs normally.
reset_switches
run_list(list_of(script(battle_end(2, false)), switch_on(S[1])))
run_list(list_of(switch_on(S[4])))
check("the event after a blackout runs whole", $game_switches[S[4]] && !$game_switches[S[1]])

# Without the guard, Essentials runs the rest of the event after the blackout (what the guard is for).
EventHandlers.remove(:on_end_battle, :prismfall_blackout_ends_event)
reset_switches
run_list(list_of(script(battle_end(2, false)), switch_on(S[1])))
check("(control) with the handler removed the event runs on past the loss, as in plain Essentials", $game_switches[S[1]])
load Dir[File.join(RUN_DIR, "Plugins", "Prismfall Core", "049_*.rb")].first
reset_switches

# --- 2. Interlude held items -----------------------------------------------------
class FakeItemScene
  attr_reader :said
  def initialize; @said = []; end
  def pbDisplay(msg); @said << msg; end
  def pbConfirm(_msg); true; end
  def pbUpdate; end
  def pbRefresh; end
  def pbHardRefresh; end
end

own = Pokemon.new(:PIKACHU, 30)
own.item = :LIGHTBALL
$player.party = [own]
$bag.clear if $bag.respond_to?(:clear)
$bag.add(:LEFTOVERS, 1)
$bag.add(:POTION, 3)
bag_before = { :LEFTOVERS => $bag.quantity(:LEFTOVERS), :SITRUSBERRY => $bag.quantity(:SITRUSBERRY), :POTION => $bag.quantity(:POTION) }
ok = Prismfall::Interlude.start(2)
lent = $player.party
tre = lent.find { |p| p.species == :TREVENANT }
check("Interlude II starts with Rowan's team (Trevenant holds a Sitrus Berry)", ok && tre && tre.item_id == :SITRUSBERRY,
      lent.map { |p| [p.species, p.item_id] }.inspect)
sc = FakeItemScene.new
took = pbTakeItemFromPokemon(tre, sc)
check("taking a lent Pokemon's item is refused: it keeps it, the Bag gets nothing",
      !took && tre.item_id == :SITRUSBERRY && $bag.quantity(:SITRUSBERRY) == bag_before[:SITRUSBERRY] && sc.said.size == 1,
      [took, tre.item_id, $bag.quantity(:SITRUSBERRY), sc.said].inspect)
bare = lent.find { |p| !p.hasItem? }
gave = bare ? pbGiveItemToPokemon(:LEFTOVERS, bare, sc, 0) : false
check("giving the PC's item to a lent Pokemon is refused: the Leftovers stay in the Bag",
      bare && !gave && !bare.hasItem? && $bag.quantity(:LEFTOVERS) == 1, [bare&.species, gave, $bag.quantity(:LEFTOVERS)].inspect)
# Something got across another way (a mod, an old menu): the end of the scene squares it.
tre.item = nil
$bag.add(:SITRUSBERRY)
if bare
  bare.item = :LEFTOVERS
  $bag.remove(:LEFTOVERS)
end
Prismfall::Interlude.finish
check("at the end of the scene the Bag is as it was (taken Sitrus gone, given Leftovers back)",
      $bag.quantity(:SITRUSBERRY) == bag_before[:SITRUSBERRY] && $bag.quantity(:LEFTOVERS) == bag_before[:LEFTOVERS] &&
        $bag.quantity(:POTION) == bag_before[:POTION],
      [$bag.quantity(:SITRUSBERRY), $bag.quantity(:LEFTOVERS), $bag.quantity(:POTION)].inspect)
check("  and the PC has their own team back, Light Ball and all",
      $player.party.size == 1 && $player.party[0].equal?(own) && own.item_id == :LIGHTBALL)
check("  the PC's own Pokemon was never a loaned one", !Prismfall::Interlude.loadout?(own))
sc2 = FakeItemScene.new
check("  and after the scene the PC can take items again", pbTakeItemFromPokemon(own, sc2) && $bag.quantity(:LIGHTBALL) == 1)

# --- 3. Sound fallbacks (050_SoundFallbacks.rb) -----------------------------------
STOCK = ["Audio/ME/Pkmn healing", "Audio/SE/Anim/Teleport", "Audio/SE/Cries/CORSOLA", "Audio/SE/Door enter",
         "Audio/SE/Exclaim", "Audio/BGS/Wind - Isenmar"]
class << FileTest
  alias __pf_test_audio_exist? audio_exist? if method_defined?(:audio_exist?)
  def audio_exist?(f); STOCK.include?(f); end
end
$game_system ||= Game_System.new
played = []
$game_system.define_singleton_method(:pf_fallback_se_play) { |se| played << [:se, se.name] }
$game_system.define_singleton_method(:me_play) { |me| played << [:me, me.name] }
$game_system.define_singleton_method(:pf_fallback_bgs_play) { |bgs| played << [:bgs, bgs.name] }
$game_system.se_play(RPG::AudioFile.new("Heal party", 80, 100))
$game_system.se_play(RPG::AudioFile.new("Teleport", 80, 100))
$game_system.se_play("Cries/CORSOLA_1")
$game_system.se_play(RPG::AudioFile.new("Door open", 80, 100))
$game_system.se_play(RPG::AudioFile.new("Exclaim", 80, 100))
$game_system.se_play(RPG::AudioFile.new("Nothing like it", 80, 100))
$game_system.bgs_play(RPG::AudioFile.new("Anim/Wind1", 80, 100))
check("a missing \"Heal party\" SE plays the stock healing ME", played[0] == [:me, "Pkmn healing"], played.inspect)
check("  an Anim/ sound asked for without its folder plays from Anim/", played[1] == [:se, "Anim/Teleport"])
check("  a form's cry falls back to the base cry", played[2] == [:se, "Cries/CORSOLA"])
check("  \"Door open\" plays \"Door enter\"", played[3] == [:se, "Door enter"])
check("  a sound that exists plays as asked", played[4] == [:se, "Exclaim"])
check("  an unknown missing sound is passed on as asked (Essentials skips it)", played[5] == [:se, "Nothing like it"])
check("  the BGS \"Anim/Wind1\" plays the wind loop", played[6] == [:bgs, "Wind - Isenmar"])

passed = RESULTS.count { |r| r[1] }
puts "\n#{passed}/#{RESULTS.size} passed"
exit(passed == RESULTS.size ? 0 : 1)
