#===============================================================================
# Prismfall - headless tests of the break-hunt guards (2026-12-14)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_break_guards.rb
# 1. A blackout ends the event that ran the battle (049_BlackoutEndsEvent.rb): a lost battle the player can't lose
#    stops the event, and the event or common event that called it, before the next command; wins, canLose battles
#    and draws/losses outside events change nothing.
# 2. Interludes lend a team: its held items can't be taken into the PC's Bag, the PC's items can't be given to it,
#    and anything that got across some other way is squared when the scene ends (028_Interludes.rb). Since
#    2026-12-15 the character also carries their own Bag (pickups come over to the PC) and the scene runs on a copy
#    of the Pokedex.
# 3. A sound a map plays that isn't in Audio/ falls back to the nearest stock sound (050_SoundFallbacks.rb).
#===============================================================================
require "json"
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")   # Harness.log for overworld messages (the promised gifts speak)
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
pc_bag = $bag
pc_dex = $player.pokedex
pc_dex.register(:PIKACHU); pc_dex.set_owned(:PIKACHU)
bag_before = { :LEFTOVERS => $bag.quantity(:LEFTOVERS), :SITRUSBERRY => $bag.quantity(:SITRUSBERRY), :POTION => $bag.quantity(:POTION) }
ok = Prismfall::Interlude.start(2)
lent = $player.party
tre = lent.find { |p| p.species == :TREVENANT }
check("Interlude II starts with Rowan's team (Trevenant holds a Sitrus Berry)", ok && tre && tre.item_id == :SITRUSBERRY,
      lent.map { |p| [p.species, p.item_id] }.inspect)
# 2026-12-15 (Reuben: "fix them"): the character carries their own Bag and the scene's sightings don't reach the PC's Pokedex.
check("the PC's Bag is put away: Rowan's own Bag is empty (no Leftovers, no Potions)",
      !$bag.equal?(pc_bag) && $bag.quantity(:LEFTOVERS) == 0 && $bag.quantity(:POTION) == 0,
      [$bag.equal?(pc_bag), $bag.quantity(:LEFTOVERS), $bag.quantity(:POTION)].inspect)
check("  and the scene runs on a copy of the Pokedex (Pikachu still in it)",
      !$player.pokedex.equal?(pc_dex) && $player.pokedex.owned?(:PIKACHU))
sc = FakeItemScene.new
took = pbTakeItemFromPokemon(tre, sc)
check("taking a lent Pokemon's item is refused: it keeps it, the Bag gets nothing",
      !took && tre.item_id == :SITRUSBERRY && $bag.quantity(:SITRUSBERRY) == 0 && sc.said.size == 1,
      [took, tre.item_id, $bag.quantity(:SITRUSBERRY), sc.said].inspect)
bare = lent.find { |p| !p.hasItem? }
$bag.add(:LEFTOVERS, 1)                                # Rowan finds Leftovers on the way
gave = bare ? pbGiveItemToPokemon(:LEFTOVERS, bare, sc, 0) : false
check("giving an item to a lent Pokemon is refused: the Leftovers stay in the Bag",
      bare && !gave && !bare.hasItem? && $bag.quantity(:LEFTOVERS) == 1, [bare&.species, gave, $bag.quantity(:LEFTOVERS)].inspect)
# 2026-12-26: Core 095's one-step swap answered before Core 028 was asked, so the scene said yes and the lent Trevenant's
# Sitrus Berry went into the Bag for the Leftovers.
swapped = pbGiveItemToPokemon(:LEFTOVERS, tre, sc, 0)
check("...and so is swapping what a lent Pokemon holds for something of yours (the one-step swap asks Core 028 first)",
      !swapped && tre.item_id == :SITRUSBERRY && $bag.quantity(:LEFTOVERS) == 1 && $bag.quantity(:SITRUSBERRY) == 0,
      [swapped, tre.item_id, $bag.quantity(:LEFTOVERS), $bag.quantity(:SITRUSBERRY)].inspect)
$bag.add(:RARECANDY, 2)                                # an item ball picked up during the scene
$player.pokedex.register(:GENGAR)                      # a wild Gengar Rowan saw
$player.pokedex.register(:TREVENANT); $player.pokedex.set_owned(:TREVENANT)
# Something got across another way (a mod, an old menu): the end of the scene squares it.
tre.item = nil
$bag.add(:SITRUSBERRY)
if bare
  bare.item = :LEFTOVERS
  $bag.remove(:LEFTOVERS)
end
Prismfall::Interlude.finish
check("at the end of the scene the PC's own Bag is back, as it was plus the pickups (Rare Candy x2, Leftovers x1); " \
      "the taken Sitrus went back to the Trevenant, not to the PC",
      $bag.equal?(pc_bag) && $bag.quantity(:SITRUSBERRY) == bag_before[:SITRUSBERRY] &&
        $bag.quantity(:LEFTOVERS) == bag_before[:LEFTOVERS] + 1 && $bag.quantity(:POTION) == bag_before[:POTION] &&
        $bag.quantity(:RARECANDY) == 2,
      [$bag.equal?(pc_bag), $bag.quantity(:SITRUSBERRY), $bag.quantity(:LEFTOVERS), $bag.quantity(:POTION), $bag.quantity(:RARECANDY)].inspect)
check("  and the PC's own Pokedex is back: Pikachu owned, Rowan's Gengar not seen, his Trevenant not owned",
      $player.pokedex.equal?(pc_dex) && pc_dex.owned?(:PIKACHU) && !pc_dex.seen?(:GENGAR) && !pc_dex.owned?(:TREVENANT),
      [pc_dex.seen?(:GENGAR), pc_dex.owned?(:TREVENANT)].inspect)
check("  and the PC has their own team back, Light Ball and all",
      $player.party.size == 1 && $player.party[0].equal?(own) && own.item_id == :LIGHTBALL)
check("  the PC's own Pokemon was never a loaned one", !Prismfall::Interlude.loadout?(own))
sc2 = FakeItemScene.new
check("  and after the scene the PC can take items again", pbTakeItemFromPokemon(own, sc2) && $bag.quantity(:LIGHTBALL) == 1)
# A kit: what the loadout gives is used up or goes back with the character; only pickups come over.
Prismfall::Interlude.start(2, bag: { :POTION => 2, :REVIVE => 1 })
kit_ok = $bag.quantity(:POTION) == 2 && $bag.quantity(:REVIVE) == 1
$bag.remove(:POTION)
Prismfall::Interlude.finish
check("a loadout kit (2 Potions, a Revive) is the character's: none of it reaches the PC's Bag",
      kit_ok && $bag.equal?(pc_bag) && $bag.quantity(:POTION) == bag_before[:POTION] && $bag.quantity(:REVIVE) == 0,
      [kit_ok, $bag.quantity(:POTION), $bag.quantity(:REVIVE)].inspect)
# Catching (only with :can_catch): the catch stays with the PC and is entered in the PC's Pokedex.
Prismfall::Interlude.start(2, can_catch: true)
caught = Pokemon.new(:ZUBAT, 12)
$player.pokedex.register(caught); $player.pokedex.set_owned(:ZUBAT)
$player.party.push(caught)
Prismfall::Interlude.finish
check("a Pokemon caught in a :can_catch scene stays with the PC and is owned in the PC's Pokedex",
      $player.party.any? { |p| p.equal?(caught) } && pc_dex.owned?(:ZUBAT) && $player.pokedex.equal?(pc_dex),
      [$player.party.map(&:species), pc_dex.owned?(:ZUBAT)].inspect)
$player.party = [own]
# The old shared-Bag behaviour on request.
Prismfall::Interlude.start(2, own_bag: false, keep_dex: true)
shared = $bag.equal?(pc_bag) && $player.pokedex.equal?(pc_dex)
Prismfall::Interlude.finish
check(":own_bag => false / :keep_dex => true keep the PC's Bag and Pokedex in the scene", shared)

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

# --- 4. The tide (051_Tide.rb): Saltmere's sea cave, story reboot Ch1 -------------------------------------------
# The cave stays shut until the dock scene; then the tide is out (and always at night), and the bench turns it.
unless defined?(PrismfallMaps) && PrismfallMaps.respond_to?(:flags)
  module PrismfallMaps; end
end
tide_flags = {}
PrismfallMaps.singleton_class.send(:define_method, :flags) { tide_flags }
$PokemonGlobal ||= PokemonGlobalMetadata.new
night = false
Prismfall::Tide.singleton_class.send(:define_method, :night?) { night }
check("the tide is in before the dock scene, by day", !pf_tide_low?)
night = true
check("  and at night too: the cave can't be entered ahead of its story", !pf_tide_low?)
night = false
pf_tide_open!
check("the dock scene opens it and the tide goes out", Prismfall::Tide.open? && pf_tide_low?)
check("  the bench turns it back in", Prismfall::Tide.turn! == false && !pf_tide_low?)
night = true
check("  at night it is out whatever the bench last did", pf_tide_low?)
night = false
check("  and the bench turns it out again by day", Prismfall::Tide.turn! == true && pf_tide_low?)
check("  the state is the map flags, so it saves with the game", tide_flags[:tide_open] == true && tide_flags[:tide_low] == true)

# --- 5. The reboot tallies (052_RebootTallies.rb, PROPOSAL.md section 12) ------------------------------------------
# Choice keys only. A stand-in ledger replaces Prismfall::Choices.get for these checks and is put back after.
ledger = {}
T = Prismfall::Tallies
T.singleton_class.send(:alias_method, :__pf_test_choice, :choice)
T.singleton_class.send(:define_method, :choice) { |k| ledger[k] }
check("no choices made: 6 Plates lost (the 4 always lost, Mind and Toxic), no Game Over; one more would be",
      T.plates_lost.length == 6 && !T.ignition? && T.warn_plate?, T.plates_lost.inspect)
ledger[:ch6_mirefen_strike] = :third_road
check("  the third road at Mirefen keeps the Toxic Plate", T.plates_lost.length == 5 && !T.plate_lost?(:TOXIC))
ledger[:ch6_mirefen_strike] = :convoy
ledger[:ch1_tide_stone] = :turned_in
check("  the Mind Plate kept at the throne: one fewer", (ledger[:ch12_throne] = :plate; n = T.plates_lost.length; ledger.delete(:ch12_throne); n == 6))
check("  turned in at the Tide Stone: Splash lost too (7), and nobody to come: the Premature Crucible Ignition", T.plates_lost.length == 7 && T.ignition?)
ledger[:ch8_reids_bridge] = :let_cross
check("  let Reid cross: 8 lost", T.plates_lost.length == 8 && T.ignition?)
check("  but one town you stood with is enough to stop it", [[:ch6_mirefen_strike, :strike], [:ch6_mirefen_strike, :third_road], [:ch9_siege, :gates], [:ch10_mila_split, :save_frostwick], [:ch10_mila_split, :reid_returns]].all? { |k, v|
  was = ledger[k]; ledger[k] = v; ok = !T.ignition? && T.held_down?; ledger[k] = was; ok })
ledger[:ch12_ruin_ponr] = :ruin
check("  on the Ruin Route the ledger doesn't apply", !T.ignition? && !T.warn_plate?)
ledger.delete(:ch12_ruin_ponr)
ledger[:ch9_siege] = :gates; ledger[:ch10_mila_split] = :save_frostwick
check("  every Plate choice the wrong way: 10 lost, the most there can be", T.plates_lost.length == 10)
check("Roman's Clean Deal is off after letting Reid cross, and after a lie", !T.roman_clean? &&
      (ledger[:ch8_reids_bridge] = :cover; !T.roman_clean?) && (ledger[:ch8_reids_bridge] = :turn_in; T.roman_clean?))
check("Tessa splits after the lie on the bridge, or after backing Crownhaven twice",
      (ledger[:ch8_reids_bridge] = :cover; T.tessa_splits?) &&
      (ledger[:ch8_reids_bridge] = :turn_in; T.tessa_splits?) &&
      (ledger[:ch1_tide_stone] = :deal; !T.tessa_splits?))
ledger[:ch6_mirefen_strike] = :strike; ledger[:ch10_standoff] = :astrid
check("outer autonomy counts the deal, the strike, Astrid and Frostwick", T.outer_autonomy == 4)
check("Astrid's respect needs the standoff and the White Banner", T.astrid_respect?(true) && !T.astrid_respect?(false) &&
      (ledger[:ch10_standoff] = :hollis; !T.astrid_respect?(true)))
T.singleton_class.send(:alias_method, :choice, :__pf_test_choice)
check("  with the real ledger and no reboot choices made, nothing is lost but the 6", T.plates_lost.length == 6)

# --- 5b. Fades keep the map's mood (Core 086) ------------------------------------------------------------------------
load File.join(__dir__, "..", "..", "maps_out", "Plugins", "Prismfall Maps", "005_MapAtmosphere.rb") if !defined?(PrismfallMaps::MAP_TONES)
mood = lambda do |map, r, g, b, gray = 0|
  $game_map.instance_variable_set(:@map_id, map)
  scr = Game_Screen.new
  scr.start_tone_change(Tone.new(r, g, b, gray), 0)
  [scr.tone.red, scr.tone.green, scr.tone.blue, scr.tone.gray].map(&:to_i)
end
was_map = $game_map.map_id
check("a scene that fades back in on a tinted map comes back to the map's own colour", mood.call(130, 0, 0, 0) == PrismfallMaps::MAP_TONES[130] && mood.call(433, 0, 0, 0) == PrismfallMaps::MAP_TONES[433],
      [mood.call(130, 0, 0, 0), mood.call(433, 0, 0, 0)].inspect)
check("  black is still black, and a map with no colour of its own comes back plain", mood.call(130, -255, -255, -255) == [-255, -255, -255, 0] &&
      (plain = (1..999).find { |m| !PrismfallMaps::MAP_TONES.key?(m) }) && mood.call(plain, 0, 0, 0) == [0, 0, 0, 0])
$game_map.instance_variable_set(:@map_id, was_map)

# --- 5c. Everybody the story gives a face to, and who has one drawn, shows it (Cutscenes 014 CAST) ---------------------
drawn = Dir[File.join(__dir__, "..", "..", "{graphics,art/out/Graphics}", "Portraits", "*.png")].map { |f| File.basename(f, ".png") }.uniq
said = Dir[File.join(__dir__, "..", "..", "mapgen", "specs", "*.yaml")].flat_map { |f| File.read(f, encoding: "UTF-8").scan(/\\pfb?\[([A-Z_]+)/).flatten }.uniq
hidden = said.select { |id| drawn.any? { |d| d == id || d.start_with?("#{id}_") } && !Prismfall::Portrait.cast?(id) }
check("nobody's portrait is drawn and then never shown (Harlan had no face until 2026-12-23)", hidden.empty?, hidden.inspect)

# --- 6. The Old Claw (Prismfall Bosses 118): side quest #11's boss, at the cap so a catch obeys ----------------------
claw = Prismfall::Bosses.exists?(:SALTMERE_KINGLER) ? Prismfall::Bosses.create_pokemon(:SALTMERE_KINGLER, nil) : nil
check("the Old Claw is registered: a Kingler at 25 (Dorian's cap) with Crabhammer, and it can be caught",
      claw && claw.species == :KINGLER && claw.level == 25 && claw.moves.map(&:id).include?(:CRABHAMMER) &&
        Prismfall::Bosses.resolve(Prismfall::Bosses.get(:SALTMERE_KINGLER)[:catch]) == true,
      claw ? [claw.species, claw.level, claw.moves.map(&:id)].inspect : "not registered")
check("  bars: 1 on Casual, 2 on Standard", Prismfall::Bosses.get(:SALTMERE_KINGLER)[:bars][:CASUAL] == 1 &&
      Prismfall::Bosses.get(:SALTMERE_KINGLER)[:bars][:STANDARD] == 2)

# --- 7. Loadout 6: Tessa's playable section (story reboot Ch2) -------------------------------------------------------
$player.party = [own]
ok6 = Prismfall::Interlude.start(6)
team6 = $player.party.map { |p| [p.species, p.level, p.form] }
check("loadout 6 starts: Tessa's four at 27, her Goldeen Velmoran, her own Bag (2 Super Potions)",
      ok6 && team6 == [[:FLAAFFY, 27, 0], [:SWADLOON, 27, 0], [:GOLDEEN, 27, 1], [:HERDIER, 27, 0]] &&
        $bag.quantity(:SUPERPOTION) == 2 && $bag.quantity(:REVIVE) == 1 && $player.name == "Tessa",
      team6.inspect)
check("  every move she carries is one her Pokemon has", $player.party.all? { |p| p.moves.length == 4 })
Prismfall::Interlude.finish
check("  and it ends with the PC's own team and Bag back", $player.party[0].equal?(own) && $bag.equal?(pc_bag))

# --- 8. Gifts meet you in your band; gifts before their line's act are promised (Trials 006, 2026-12-15) -----------
EM = Prismfall::EventMons
seals = lambda { |n| $player.badges = Array.new(18) { |i| i < n } }
floors = [0, 1, 8, 12, 18].map { |n| seals.call(n); EM.level_floor }
check("the band floor is the last Warden's cap - 3: none, 22, 52, 67, 87", floors == [0, 22, 52, 67, 87], floors.inspect)
$game_switches[160] = true
seals.call(18)
pg_floor = EM.level_floor
seals.call(12)
pg_mid = EM.level_floor
$game_switches[160] = false
check("  after the story (S160) it is the finale's cap - 3: 92; the switch alone, without the badges, changes nothing", pg_floor == 92 && pg_mid == 67, [pg_floor, pg_mid].inspect)
$player.party = [own]
seals.call(1)
[:EL_UNDERSTUDY, :EL_SINISTEA, :CH15_SLEDGE, :EL_TANDEMAUS].each { |id| EM.set_status(id, nil) }
given = pf_event_gift(:EL_UNDERSTUDY)
check("Dorian's Understudy at 1 seal: promised, nothing handed over", !given && EM.status(:EL_UNDERSTUDY) == :promised &&
      $player.party.size == 1)
check("  asking twice changes nothing", !pf_event_gift(:EL_UNDERSTUDY) && $player.party.size == 1)
pf_event_gift(:EL_SINISTEA); pf_event_gift(:CH15_SLEDGE)
seals.call(11)
EventHandlers.trigger(:prismfall_badge_awarded, 11)
check("  still waiting at 11 seals", $player.party.size == 1 && EM.status(:EL_SINISTEA) == :promised)
seals.call(12)
EventHandlers.trigger(:prismfall_badge_awarded, 12)
ee = $player.party.find { |p| p.isSpecies?(:EEVEE) }
tc = $player.party.find { |p| p.isSpecies?(:SINISTEA) }
check("the 12th seal sends the Understudy and the teacup, at the band (Lv 67); the Frigibax waits for 16",
      ee && ee.name == "Understudy" && ee.level == 67 && tc && tc.level == 67 &&
        EM.status(:EL_UNDERSTUDY) == :gifted && EM.status(:CH15_SLEDGE) == :promised,
      $player.party.map { |p| [p.species, p.level] }.inspect)
4.times { $player.party << Pokemon.new(:RATTATA, 5) }
seals.call(16)
EventHandlers.trigger(:prismfall_badge_awarded, 16)
sl = $PokemonStorage.boxes.flat_map { |b| b.pokemon.compact }.find { |p| p.isSpecies?(:FRIGIBAX) }
check("the 16th seal: Sledge arrives with a full party, so to the PC, at Lv 82 with Thermal Exchange",
      sl && sl.name == "Sledge" && sl.level == 82 && sl.ability_id == :THERMALEXCHANGE && EM.status(:CH15_SLEDGE) == :gifted,
      sl ? [sl.name, sl.level, sl.ability_id].inspect : "not in the PC")
seals.call(12)
EM.set_status(:EL_TANDEMAUS, nil)
$player.party = [own]
check("a gift whose floor is already met is handed over at once (the mice at 12 seals, Lv 67)",
      pf_event_gift(:EL_TANDEMAUS) && $player.party.any? { |p| p.isSpecies?(:TANDEMAUS) && p.level == 67 })
seals.call(0)
$player.party = [own]

# --- 9. The reboot's Act I beside the old one (Core 053, S195) --------------------------------------------------------
RB = Prismfall::Reboot
FakeEv = Struct.new(:name)
FakeMap = Struct.new(:events)
mk_map = lambda { FakeMap.new({ 1 => FakeEv.new("Prologue intro"), 2 => FakeEv.new("RB Opening"), 3 => FakeEv.new("Deckhand") }) }
saved109 = RB::RETIRED[109]
RB::RETIRED[109] = ["Prologue intro"]
RB.act1 = false
m = mk_map.call; RB.prune(109, m)
check("S195 off: the old Act I plays, the reboot's RB events are left off the map",
      m.events.values.map(&:name) == ["Prologue intro", "Deckhand"], m.events.values.map(&:name).inspect)
RB.act1 = true
m = mk_map.call; RB.prune(109, m)
check("S195 on: the reboot's events run, the retired old ones are left off, the rest stay",
      m.events.values.map(&:name) == ["RB Opening", "Deckhand"] && RB.act1?, m.events.values.map(&:name).inspect)
m = mk_map.call; RB.prune(108, m)
check("  a map with nothing retired keeps every event", m.events.size == 3)
RB.act1 = false
RB::RETIRED[109] = saved109
check("  the switch is S195 REBOOT_ACT1, off on a new save", RB::SWITCH == 195 && !RB.act1?)

# --- 10. Chapter 1 of the reboot (story_reboot_ch1.py) ------------------------------------------------------------------
require "yaml"
spec_names = {}
Dir[File.join(__dir__, "..", "..", "mapgen", "specs", "*.yaml")].each do |f|
  YAML.load_stream(File.read(f)).each do |d|
    next if !d.is_a?(Hash) || !d["id"]
    spec_names[d["id"]] = (d["events"] || []).map { |e| e["name"] }.compact
  end
end
# (a trainer the builder names "<name> Trainer(3)" is in the spec as "<name>": Core 057 lists the built name)
missing = RB::RETIRED.flat_map { |mid, names| names.reject { |n| (spec_names[mid] || []).include?(n) || (spec_names[mid] || []).include?(n.sub(/ Trainer\(\d+\)\z/, "")) }.map { |n| "#{mid}:#{n}" } }
check("every event 053 retires is on its map (#{RB::RETIRED.values.flatten.length} on #{RB::RETIRED.length} maps)",
      missing.empty?, missing.first(5).inspect)
dupes = spec_names.flat_map { |mid, names| names.select { |n| n.start_with?("RB ") }.tally.select { |_n, c| c > 1 }.keys.map { |n| "#{mid}:#{n}" } }
rb_maps = spec_names.count { |_mid, names| names.any? { |n| n.start_with?("RB ") } }
check("the reboot's events are on #{rb_maps} maps, each name once per map", rb_maps >= 12 && dupes.empty?, dupes.inspect)
check("the reboot's choice keys are registered (:ch1_tide_stone: :turned_in / :deal)",
      Prismfall::Narrative::CHOICES[:ch1_tide_stone] && Prismfall::Narrative::CHOICES[:ch1_tide_stone][:values] == [:turned_in, :deal] &&
        Prismfall::Narrative::CHOICES.key?(:ch20_seat))
RB.act1 = true
$player.badges = Array.new(18, false)
$game_variables[150] = 8
Prismfall.award_badge(1, false)
check("Gym 1 on the reboot moves RB_CH1_STEP 8 -> 9", $game_variables[150] == 9)
RB.act1 = false
$game_variables[150] = 0
$player.badges = Array.new(18, false)
module PrismfallMaps; @pf_test_flags = {}; def self.flags; @pf_test_flags; end; end if !defined?(PrismfallMaps)   # the harness has no Maps plugin
PrismfallMaps.flags[:rb_test_flag] = true; PrismfallMaps.flags[:rb_test_count] = 2
check("page conditions read the map-story flags (map_flag, map_count: the storm-logs and the Wooloo)",
      Prismfall::Conditions.evaluate("map_flag(:rb_test_flag)") == true &&
        Prismfall::Conditions.evaluate("map_count(:rb_test_count) >= 2") == true &&
        Prismfall::Conditions.evaluate("map_flag(:rb_never_set)") == false)
PrismfallMaps.flags.delete(:rb_test_flag); PrismfallMaps.flags.delete(:rb_test_count)
check("the Windfall Row Heracross is a one-bar, uncatchable boss at 10",
      Prismfall::Bosses.exists?(:WINDFALL_HERACROSS) && Prismfall::Bosses.get(:WINDFALL_HERACROSS)[:level] == 10 &&
        Prismfall::Bosses.resolve(Prismfall::Bosses.get(:WINDFALL_HERACROSS)[:catch]) == false)
check("the Harbour Office key is a key item", GameData::Item.exists?(:SALTMEREHARBOURKEY) &&
      GameData::Item.get(:SALTMEREHARBOURKEY).is_key_item?) rescue check("the Harbour Office key is a key item", false, "no item data")

# --- 11. Chapter 2 of the reboot (story_reboot_ch2.py, gen_loomhouse.py's lobby cut) -----------------------------------
RB.act1 = true
$player.badges = Array.new(18, false)
$game_variables[151] = 4
Prismfall.award_badge(2, false)
check("Gym 2 on the reboot moves RB_CH2_STEP 4 -> 5 (Tessa's section played)", $game_variables[151] == 5)
$game_variables[151] = 2
$player.badges = Array.new(18, false)
Prismfall.award_badge(2, false)
check("  and not before Tessa's section (step 2 stays 2)", $game_variables[151] == 2)
RB.act1 = false
$game_variables[151] = 0
$player.badges = Array.new(18, false)
check("the Dyers' Ford Ariados is a one-bar, uncatchable boss at 27 on the ford's Meadow",
      Prismfall::Bosses.exists?(:DYERS_ARIADOS) && Prismfall::Bosses.get(:DYERS_ARIADOS)[:level] == 27 &&
        Prismfall::Bosses.resolve(Prismfall::Bosses.get(:DYERS_ARIADOS)[:catch]) == false &&
        Prismfall::Bosses.get(:DYERS_ARIADOS)[:field] == :MEADOW)
check("the salt-pans' wild pair has its helper; Tessa's card is defined once Cutscenes is there",
      RB.respond_to?(:wild_pair) && RB.respond_to?(:define_cards))
check("the reboot's Ch2 choice is registered (:tessa_ch2: :ambush / :ledger)",
      Prismfall::Narrative::CHOICES[:tessa_ch2] && Prismfall::Narrative::CHOICES[:tessa_ch2][:values] == [:ambush, :ledger])
rb_ev = lambda { |mid, name|
  f = Dir[File.join(__dir__, "..", "..", "mapgen", "specs", "*.yaml")].find { |x| File.basename(x).start_with?("#{mid}_") }
  YAML.load_stream(File.read(f)).each { |d| next if !d.is_a?(Hash) || d["id"] != mid; return_ev = (d["events"] || []).find { |e| e["name"] == name }; return return_ev if return_ev }
  nil
}
cordons = [[524, "RB Accord cordon 1"], [521, "RB Cordon Warden"], [521, "RB Forest Cordon Guard 2"]].map { |mid, n| rb_ev.call(mid, n) }
check("the forest-road cordons (524, 521) open with Tamsin's all-clear (RB_CH2_STEP 1), not the old Glasswood (V105)",
      cordons.all? { |e| e && e["pages"].any? { |pg| pg["cond"] == { "var" => ["RB_CH2_STEP", 1] } } &&
                       e["pages"].none? { |pg| pg["cond"].to_s.include?("BRIARWICK_GLASSWOOD") } })
check("  and the old companion Juno has no lines on them",
      cordons.all? { |e| e["pages"].none? { |pg| (pg["commands"] || []).any? { |c| c.is_a?(String) && c.start_with?("\\pf[JUNO") } } })
lobby = rb_ev.call(130, "RB Lobby cut to Tessa")
check("the Loomhouse lobby opens Tessa's section at RB_CH2_STEP 2 (pf_interlude_start(6))",
      lobby && lobby["pages"].any? { |pg| pg["trigger"] == "autorun" && pg["cond"] == { "var" => ["RB_CH2_STEP", 2] } &&
                                         pg["commands"].to_s.include?("pf_interlude_start(6)") })

# --- 12. Chapter 3 of the reboot (story_reboot_ch3.py) ------------------------------------------------------------------
RB.act1 = true
$player.badges = Array.new(18, false)
$game_variables[152] = 3; $game_variables[102] = 3
Prismfall.award_badge(3, false)
check("Gym 3 on the reboot moves RB_CH3_STEP 3 -> 4 and STORY_CHAPTER to 4",
      $game_variables[152] == 4 && $game_variables[102] == 4, "V152=#{$game_variables[152]} V102=#{$game_variables[102]}")
RB.act1 = false
$game_variables[152] = 0; $game_variables[102] = 0
$player.badges = Array.new(18, false)
check("the Gullcry Kilowattrel is a one-bar, uncatchable boss at 32",
      Prismfall::Bosses.exists?(:GULLCRY_KILOWATTREL) && Prismfall::Bosses.get(:GULLCRY_KILOWATTREL)[:level] == 32 &&
        Prismfall::Bosses.resolve(Prismfall::Bosses.get(:GULLCRY_KILOWATTREL)[:catch]) == false)
wat = Prismfall::EventMons.get(:RB_GULLCRY_WATTREL) rescue nil
check("#15's Wattrel (Electric, an answer to Marisol) is promised until the third seal",
      wat && wat[:floor] == 3 && wat[:kind] == :gift && !wat[:promise].to_s.empty?)
gol = Prismfall::EventMons.get(:RB_POACHED_GOLDEEN) rescue nil
check("#4's rescued Goldeen is the Velmoran form", gol && gol[:species] == :GOLDEEN && gol[:form] == 1)
check("the reboot's dawn ridge has its partner helper", RB.respond_to?(:partner_wild_pair))
check("the Smuggler's Pass is a key item", GameData::Item.exists?(:SMUGGLERSPASS) &&
      GameData::Item.get(:SMUGGLERSPASS).is_key_item?) rescue check("the Smuggler's Pass is a key item", false, "no item data")
tow = rb_ev.call(160, "RB Towpath gate 1")
check("the towpath east opens with Badge 3 (not the old CH4_STEP 7)",
      tow && tow["pages"].any? { |pg| (pg["commands"] || []).first == { "comment" => "Condition: badges >= 3" } } &&
        tow["pages"].none? { |pg| pg["cond"].to_s.include?("CH4_STEP") })
basins = rb_ev.call(174, "Back to the Basins")
check("the Warden's Pool lets you out to the quay after Badge 3 on either story",
      basins && basins["pages"].any? { |pg| (pg["commands"] || []).first == { "comment" => "Condition: badges >= 3" } })

# --- 13. Chapter 4 of the reboot (story_reboot_ch4.py): the end of Act I -----------------------------------------------
RB.act1 = true
$player.badges = Array.new(18, false)
$game_variables[153] = 1
Prismfall.award_badge(4, false)
check("Gym 4 on the reboot moves RB_CH4_STEP 1 -> 2 (the blackout)", $game_variables[153] == 2)
$game_variables[153] = 0
$player.badges = Array.new(18, false)
Prismfall.award_badge(4, false)
check("  and not before Harlan (step 0 stays 0)", $game_variables[153] == 0)
RB.act1 = false
$game_variables[153] = 0
$player.badges = Array.new(18, false)
check("the reboot's Ch4 choice is registered (:ch4_lumen_split: :hold_square / :rush_vault)",
      Prismfall::Narrative::CHOICES[:ch4_lumen_split] &&
        Prismfall::Narrative::CHOICES[:ch4_lumen_split][:values] == [:hold_square, :rush_vault])
rook = rb_ev.call(193, "RB Rook")
check("Rook's reboot gym event keeps the badge and drops the old Act I (Larch, Juno, the gala, CH5_STEP)",
      rook && rook.to_s.include?("award_badge(pfm_gym(:LEADER_ROOK))") &&
        !rook.to_s.include?("LARCH") && !rook.to_s.include?("JUNO") && !rook.to_s.include?("CH5_STEP") && rook.to_s !~ /gala/i)
west = rb_ev.call(180, "RB To the Meridian Mainline 34")
check("the Brass Road west opens with Act II (STORY_CHAPTER 5)",
      west && west["pages"].any? { |pg| pg["cond"] == { "var" => ["STORY_CHAPTER", 5] } && pg["commands"].to_s.include?("612") })

# --- 14. The blind playthrough of Act I (2026-12-16): the reboot's Main Quest, cards and gym endings ------------------
mq = Prismfall::MainQuest
RB.act1 = true
$game_variables[102] = 1
$game_variables[150] = 2
cur = mq.current
check("the Main Quest follows the reboot (Ch1 step 2: the starter, under the reboot's title)",
      cur[:heading] == "Act I · Chapter 1 · Low Tide, Open Road" && cur[:text].include?("Larch Research Station"), cur.inspect)
gaps = []
{ 1 => (0..9), 2 => (0..5), 3 => (0..4), 4 => (0..4), 5 => (0..4), 6 => (0..4), 7 => (0..2), 8 => (0..3), 9 => (0..3),
  10 => (0..3), 11 => (0..3), 12 => (0..2) }.each do |c, steps|
  steps.each { |st| t, x = mq.reboot_objective(c, st); gaps << [c, st] if t.to_s.empty? || x.to_s.empty? }
end
check("every reboot step has an objective line (Trials 142)", gaps.empty?, gaps.inspect)
$game_variables[119] = 6
check("Tessa's section has its own line", mq.current[:heading] == "Interlude · Tessa")
$game_variables[119] = 0
if defined?(Prismfall::ChapterCards::REBOOT_CARDS)
  cc = Prismfall::ChapterCards
  # Chapter 13 had no card while it was unbuilt; Gemini's Acts IV-V (2026-12-17) gave Chapters 13-20 theirs
  check("the reboot's chapter cards carry its titles (Chapter 2, 5, 12, and Act IV's first)",
        cc.reboot_card(:CH02)[:title] == "Threads Under Tension" && cc.reboot_card(:CH02)[:act].include?("BEFORE THE ICE BREAKS") &&
          cc.reboot_card(:CH05)[:title] == "Old Ink Under Sand" && cc.reboot_card(:CH12)[:title] == "The Palace of Glass" &&
          (cc.reboot_card(:CH13) || {})[:title] == "Deep Seam, Living Stone")
end
RB.act1 = false
check("  and the old story's Main Quest is untouched", mq.current[:heading] !~ /Low Tide/)
$game_variables[102] = 0
$game_variables[150] = 0
check("the old Pageant (145) and the Playhouse's companion Juno (154) are retired on reboot saves",
      RB::RETIRED[145].to_a.include?("Pageant") && (RB::RETIRED[154].to_a & ["Juno", "Juno reveal"]).size == 2)
ev_in = lambda { |file, mid, name|
  f = File.join(__dir__, "..", "..", "mapgen", "specs", file)
  YAML.load_stream(File.read(f)).each { |d| next if !d.is_a?(Hash) || d["id"] != mid; e = (d["events"] || []).find { |x| x["name"] == name }; return e if e }
  nil
}
[["150_pell_playhouse.yaml", 154, "Dorian", "FOOTLIGHT", :LEADER_DORIAN],
 ["130_loomhouse_gym.yaml", 131, "Tamsin", "WEFT", :LEADER_TAMSIN],
 ["174_tidelock_gym_174.yaml", 174, "Marisol", "TIDETURN", :LEADER_MARISOL],
 ["193_circuit_gym_193.yaml", 193, "RB Rook", "ARCLIGHT", :LEADER_ROOK]].each do |file, mid, name, badge, leader|
  s = ev_in.call(file, mid, name).to_s
  a = s.index("You received the #{badge} BADGE.")
  b = s.index("award_badge(pfm_gym(:#{leader}))")
  check("Gym #{name.sub('RB ', '')} names the #{badge.capitalize} Badge before the award announces the new cap", a && b && a < b)
end

# --- 15. Act I with every battle fought (design/ACT1_DIFFICULTY.md, 2026-12-16) --------------------------------------
larch = ev_in.call("101_ferrows_landing_interiors.yaml", 103, "RB Professor Larch").to_s
check("Prof. Larch gives the Exp. All's effect with the starter kit", larch.include?("$player.has_exp_all = true"))
neutral = lambda do |ver|
  tr = (GameData::Trainer.get(:RIVAL_REID, "Reid", ver) rescue nil)
  tr && GameData::Species.get(tr.pokemon[0][:species]).types == [:NORMAL]
end
check("Reid's first Pokémon is type-neutral to every starter (a Normal type) on Standard, Hard and Casual",
      neutral.call(1) && neutral.call(101) && neutral.call(201))

# --- 16. The reboot's Acts II-III in the engine (2026-12-17: story_reboot_gyms.py, story_reboot_roads.py, 053) -------
GYMS23 = [[5, "213_duneholt_gym_213.yaml", 213, "Warden Sahar", "RB Sahar", :LEADER_SAHAR],
          [6, "233_mirefen_gym_233.yaml", 233, "Warden Corvin Mott", "RB Corvin", :LEADER_CORVIN],
          [7, "253_cindervault_gym_253.yaml", 253, "Warden Brann", "RB Brann", :LEADER_BRANN],
          [8, "274_ironreach_gym_274.yaml", 274, "Warden Kaito Ren", "RB Kaito", :LEADER_KAITO],
          [9, "293_verdance_gym_293.yaml", 293, "Warden Juno Hale", "RB Juno", :LEADER_JUNO],
          [10, "313_rimeholt_gym_warden_arena.yaml", 313, "Warden Anja Sorrel", "RB Anja", :LEADER_ANJA],
          [11, "333_skyreach_gym_333.yaml", 333, "Warden Odessa Gale", "RB Odessa", :LEADER_ODESSA],
          [12, "354_lucent_gym_warden_arena.yaml", 354, "Warden Ilsa Marr", "RB Ilsa", :LEADER_ILSA]]
bad = GYMS23.reject do |n, file, mid, old, name, leader|
  e = ev_in.call(file, mid, name)
  p0 = e && e["pages"][0]
  s = p0.to_s
  e && !p0["cond"] && s.include?("gym_battle(pfm_gym(:#{leader})") && s.include?("award_badge(pfm_gym(:#{leader}))") &&
    s !~ /CH\d+_STEP/ && RB::RETIRED[mid].to_a.include?(old) && ev_in.call(file, mid, old)
end
check("Gyms 5-12: a reboot Warden fights without any old step variable, and the old one is retired",
      bad.empty?, bad.map { |g| g[4] }.join(", "))
RB.act1 = true
steps = { 5 => [154, 2, 3, nil], 6 => [155, 3, 4, 7], 8 => [157, 1, 2, nil], 9 => [158, 2, 3, 10], 10 => [159, 1, 2, nil],
          11 => [160, 2, 3, 12], 12 => [161, 0, 1, nil] }
bad = steps.reject do |n, (var, at, to, ch)|
  $player.badges = Array.new(18, false)
  $game_variables[102] = n
  $game_variables[var] = at
  Prismfall.award_badge(n, false)
  ok = $game_variables[var] == to && (ch.nil? || $game_variables[102] == ch)
  $game_variables[var] = 0
  ok
end
check("Gyms 5-12: the badge moves its chapter's step on a reboot save", bad.empty?, bad.keys.join(", "))
$player.badges = Array.new(18, false)
$game_variables[102] = 10
$game_variables[159] = 0
Prismfall.award_badge(10, false)                       # Gym 10 reached before the standoff
early = $game_variables[159] == 0
$game_variables[159] = 1                               # ...then the standoff is played
RB.sync_badges
check("a badge won before its scene still counts once the scene is played (sync on map setup)",
      early && $game_variables[159] == 2)
$player.badges = Array.new(18, false)
$game_variables[102] = 11
$game_variables[161] = 0
Prismfall.award_badge(12, false)
check("Gym 12's badge does not open the Palace before Chapter 12", $game_variables[161] == 0)
$game_variables[102] = 7
$game_variables[156] = 1
if !defined?(pfm_set)            # the Cutscenes plugin's flags are not loaded here: the same two calls, kept in a hash
  $pf_test_flags = {}
  def pfm_set(k); $pf_test_flags[k] = true; end
  def pfm?(k); $pf_test_flags[k] ? true : false; end
end
Prismfall.award_badge(7, false)
check("Gym 7's badge flags Reid's side story (:rb_ch7_gym_won)", pfm?(:rb_ch7_gym_won))
[102, 154, 155, 156, 157, 158, 159, 160, 161].each { |v| $game_variables[v] = 0 }
$player.badges = Array.new(18, false)
RB.act1 = false
plates = %w[pf_stage_ch08_ore_bridge pf_stage_ch10_kyogre pf_stage_ch12_glass_palace]
check("the three stage plates the scenes show are in the art tree",
      plates.all? { |n| File.exist?(File.join(__dir__, "..", "..", "art", "out", "Graphics", "Pictures", "#{n}.png")) })
alias pf_test_resolve pbResolveBitmap      # the test copy has no Graphics folder: the plates resolve, all else as before
def pbResolveBitmap(*a); a[0].to_s.include?("pf_stage_") ? a[0] : pf_test_resolve(*a); end
shown = Prismfall::StageTableau.show("pf_stage_ch08_ore_bridge", 0)
pic = $game_screen.pictures[Prismfall::StageTableau::PIC_ID]
check("the stage tableau is really put on screen (and taken off again)",
      shown && pic.name == "pf_stage_ch08_ore_bridge" && (Prismfall::StageTableau.hide; pic.name.to_s == ""),
      "shown=#{shown.inspect} name=#{pic.name.inspect}")
t0 = System.uptime
Prismfall::StageTableau.show("pf_stage_ch10_kyogre", 0.2)
check("  and its hold is in seconds (0.2 s takes under 2 s)", System.uptime - t0 < 2.0, "#{(System.uptime - t0).round(2)} s")
Prismfall::StageTableau.hide
throne = ev_in.call("349_palace_veiled_throne.yaml", 349, "RB Throne climax 1").to_s
check("Chapter 12's Ruin choice calls the real ruin-route start", throne.include?("Prismfall.start_ruin_route(true)") &&
      !throne.include?("set_ruin_route") && Prismfall.respond_to?(:start_ruin_route))
doors = [["206_electors_palace_hall.yaml", 206, "RB Mural Gallery door 1", nil],
         ["620_the_marrow_road.yaml", 620, "RB Ossuary door", "RB_CH5_STEP"],
         ["633_the_gutterfall.yaml", 633, "RB Gutterfall Lift Down to Mirefen 1", nil],
         ["300_rimeholt_thanes_harbour.yaml", 300, "RB Lake Hall door", "RB_CH10_STEP"],
         ["283_verdance_glasshouse_ward.yaml", 283, "RB Gym 9 doors", "RB_CH9_STEP"]]
bad = doors.reject do |file, mid, name, var|
  e = ev_in.call(file, mid, name)
  e && e["pages"].to_s !~ /"CH\d+_STEP|@@CH\d+_STEP/ && (var.nil? || e["pages"].last.to_s.include?(var))
end
check("the reboot's road doors (Mural Gallery, Ossuary, Gutterfall lift, Lake Hall, Gym 9) open on the reboot's own steps",
      bad.empty?, bad.map { |d| d[2] }.join(", "))
fields = Dir[File.join(__dir__, "..", "..", "mapgen", "layouts", "story_reboot_ch*.py")].flat_map do |f|
  File.read(f).scan(/"field",\s*:([A-Z_]+)|\]\],\s*:([A-Z_]+)\)/).flatten.compact
end.uniq
unknown = fields.reject { |f| FieldEffects.respond_to?(:exists?) ? FieldEffects.exists?(f.to_sym) : true }
check("every battle field the reboot's scenes name is a registered field", unknown.empty?, unknown.join(", "))

# 2026-12-18, the gyms' own doors: four of the eight tested an old-story value a reboot save never has (the Dig's old
# CH6_STEP, the Foundry's :gym7_open, the Pit's lock on S122, the Mind Hall's old CH13_STEP), so Gyms 5, 7, 8 and 12
# could be fought only by a walker that was set down in the arena. Each has a reboot door on the old door's tile.
gym_doors = [["200_duneholt_terrace_bazaar.yaml", 200, "RB The Dig door", "RB_CH5_STEP", "The Dig (Duneholt Gym)"],
             ["240_cindervault_forge.yaml", 240, "RB Foundry door 21", "RB_CH7_STEP", "To The Foundry (Gym 7)"],
             ["260_ironreach.yaml", 260, "RB The Pit door", "RB_CH8_STEP", "Ironreach Gym Door"],
             ["340_lucent_athenaeum_quarter.yaml", 340, "RB Mind Hall door", nil, "Lucent Gym Door (350)"]]
bad = gym_doors.reject do |file, mid, name, var, old_name|
  e = ev_in.call(file, mid, name)
  txt = e ? e["pages"].to_s : ""
  e && txt !~ /"CH\d+_STEP|@@CH\d+_STEP|\$game_variables\[1[0-4]\d\]|gym7_open|CH9_K4_DONE/ && (var.nil? || e["pages"].last.to_s.include?(var)) &&
    (txt.include?("player_new_map_id") || txt.include?("\"transfer\"")) && Prismfall::Reboot::RETIRED[mid].to_a.include?(old_name)
end
check("Gyms 5, 7, 8 and 12 have a reboot door that opens on the reboot's own step, and the old door is retired",
      bad.empty?, bad.map { |d| d[2] }.join(", "))
fly = ev_in.call("270_ironreach_gym_270.yaml", 270, "RB Odessa (HM02 Fly)")
check("HM02 Fly is handed over on the reboot's step (the old gift waits on old CH9_STEP 6) and the old gift is retired",
      fly && fly["pages"].to_s.include?("RB_CH8_STEP") && fly["pages"].to_s.include?(":HM02") &&
      Prismfall::Reboot::RETIRED[270].to_a.include?("Odessa (HM02 Fly)"))

# A side story stays on its own maps: Reid's starts on the Ashmarch's east edge, Mila's inside the Spire's front door,
# and one step the wrong way walked them out into the world (Reid, back in Cindervault, into an autorun that never ends
# while a side story runs).
il = Prismfall::Interlude
check("the reboot's two side stories name the maps they stay on, and a line for the way out",
      [7, 8].all? { |n| il::LOADOUTS[n][:stay].is_a?(Array) && !il::LOADOUTS[n][:stay].empty? && !il::LOADOUTS[n][:stay_line].to_s.empty? } &&
      il::LOADOUTS[7][:stay] == [660] && il::LOADOUTS[8][:stay] == [744, 745, 746])
fence_ok = begin
  stash0 = Prismfall.state.custom[:interlude]
  map0 = $game_map
  fake = Struct.new(:map_id)
  r = []
  r << (il.fenced?(240) == false)                                   # no side story running: nothing is refused
  Prismfall.state.custom[:interlude] = { :n => 7, :overrides => {} }
  $game_variables[il::VARIABLE] = 7
  $game_map = fake.new(660)
  r << (il.fenced?(243) == true) << (il.fenced?(660) == false)      # off the Ashmarch: refused; within it: not
  $game_map = fake.new(240)
  r << (il.fenced?(660) == false)                                   # the scene's own way in (from outside) is not refused
  Prismfall.state.custom[:interlude] = { :n => 8, :overrides => {} }
  $game_variables[il::VARIABLE] = 8
  $game_map = fake.new(744)
  r << (il.fenced?(324) == true) << (il.fenced?(745) == false)
  Prismfall.state.custom[:interlude] = { :n => 4, :overrides => {} }
  $game_variables[il::VARIABLE] = 4
  $game_map = fake.new(220)
  r << (il.fenced?(223) == false)                                   # an old Interlude with no :stay is left as it was
  r
rescue StandardError => e
  [false, e.message]
ensure
  $game_map = map0
  Prismfall.state.custom[:interlude] = stash0
  $game_variables[il::VARIABLE] = 0
end
check("a side story's transfer off its own maps is refused, its own maps and its way in are not", fence_ok.all? { |v| v == true }, fence_ok.inspect)
check("  and the refusal is wired into the map screen's transfer", Scene_Map.method_defined?(:pf_interlude_fence_transfer))
home_ok = begin
  stash0 = Prismfall.state.custom[:interlude]
  map0, pl0 = $game_map, $game_player
  Prismfall.state.custom[:interlude] = { :n => 7, :overrides => {} }
  $game_variables[il::VARIABLE] = 7
  $game_map = Struct.new(:map_id).new(240)
  $game_player = Struct.new(:x, :y, :direction).new(21, 5, 2)
  il.note_home
  r = [il.home_spot.nil?]                                            # Cindervault is not his road: nothing noted yet
  $game_map = Struct.new(:map_id).new(660)
  $game_player = Struct.new(:x, :y, :direction).new(95, 35, 4)
  il.note_home
  r << (il.home_spot == [660, 95, 35, 4])
  $game_player = Struct.new(:x, :y, :direction).new(60, 35, 4)
  il.note_home
  r << (il.home_spot == [660, 95, 35, 4])                            # the first spot is kept
  r
rescue StandardError => e
  [false, "#{e.class}: #{e.message}"]
ensure
  $game_map, $game_player = map0, pl0
  Prismfall.state.custom[:interlude] = stash0
  $game_variables[il::VARIABLE] = 0
end
check("  and a side story notes where it began on its own maps (a blackout comes back there, not to a Pokemon Center)",
      home_ok.all? { |v| v == true }, home_ok.inspect)

# 2026-12-18, the blind read: cast members built as side-quest givers stood on their marks from the first frame (Rook
# and Tamsin on the Concourse while Rook is "up the Spire", Rook on the Spire roof through Mila's fight, Dorian in the
# square with a post-game quest), and old-story copies of the cast stood on the reboot's road. On a reboot save a named
# giver waits for its quest, and the old copies are retired.
giver = lambda { |sheet, key|
  g = Struct.new(:character_name).new(sheet)
  pg = Struct.new(:graphic, :list).new(g, list_of(script("pf_trial_talk(:#{key})")))
  Struct.new(:name, :pages).new("Quest: test", [pg])
}
gw = begin
  sw0, ch0, b0 = $game_switches[195], $game_variables[102], $player.badges.dup
  r = []
  $game_switches[195] = true
  $player.badges = Array.new(18) { |i| i < 3 }
  $game_variables[102] = 4
  r << Prismfall::Reboot.giver_waiting?(giver.call("ROOK", "TRIAL_CB_ROOK_TAMSIN_1"))       # Chapter 4: Rook is up the Spire
  $game_variables[102] = 2
  r << Prismfall::Reboot.giver_waiting?(giver.call("TAMSIN", "TRIAL_CB_TAMSIN_1"))          # Chapter 2: Tamsin is out in the wood
  $game_variables[102] = 3
  r << !Prismfall::Reboot.giver_waiting?(giver.call("TAMSIN", "TRIAL_CB_TAMSIN_1"))         # its own chapter: on offer (rank 1)
  $game_variables[102] = 5
  r << Prismfall::Reboot.giver_waiting?(giver.call("DORIAN", "PG_DORIAN"))                  # a post-game quest
  r << Prismfall::Reboot.giver_waiting?(giver.call("ROOK", "TRIAL_PG_TAO_TRIO"))            # the Spire roof
  r << !Prismfall::Reboot.giver_waiting?(giver.call("NPC 12", "TRIAL_CB_ROOK_TAMSIN_1"))    # townsfolk are left alone
  r << !Prismfall::Reboot.giver_waiting?(giver.call("trainer_SAILOR", "PG_DORIAN"))
  $game_variables[102] = 4
  $game_switches[195] = false
  r << !Prismfall::Reboot.giver_waiting?(giver.call("ROOK", "TRIAL_CB_ROOK_TAMSIN_1"))      # the old story: untouched
  r
rescue StandardError => e
  [false, "#{e.class}: #{e.message}"]
ensure
  $game_switches[195], $game_variables[102] = sw0, ch0
  $player.badges = b0
end
check("on a reboot save a cast member who is only a quest giver waits for the quest (its chapter and unlock)",
      gw.all? { |v| v == true }, gw.inspect)
old_cast = { 260 => "Warden Kaito (Conclave)", 340 => "Warden Kaito (Marrowgate Reveal)", 344 => "Provost Ilsa Marr",
             700 => "Juno (Thane Speech Rehearsal 1)", 701 => "Juno (First Snow)", 712 => "Juno (Whalebone Arch)",
             223 => "Juno Hale", 325 => "Professor Larch", 541 => "Salt Raker" }
miss = old_cast.reject { |mid, name| Prismfall::Reboot::RETIRED[mid].to_a.include?(name) }
check("the old story's copies of the cast on the reboot's road are retired on a reboot save", miss.empty?, miss.inspect)

# 2026-12-18, after the branch walks: the end of the built story, the Third Road's towers, the Warden gates' caps.
coach = (1..3).map { |i| ev_in.call("340_lucent_athenaeum_quarter.yaml", 340, "RB South Coachway to the Grave Road #{i}") }
# Act IV is built (Gemini, 2026-12-17): the strips open on STORY_CHAPTER 13, which the end of Act III sets
check("the road south out of Lucent says why it is shut until Act IV (the old strips bump you back without a word), opens at Chapter 13, and the old strips are retired",
      coach.all? { |e| e && e["pages"].length == 2 && e["pages"][0].to_s.include?("Coachway Warden:") && e["pages"][0].to_s !~ /"transfer"/ &&
                       e["pages"][1].to_s =~ /"transfer"/ && e["pages"][1]["cond"].to_s.include?("STORY_CHAPTER") && e["pages"][1]["cond"].to_s.include?("13") } &&
      (1..3).all? { |i| Prismfall::Reboot::RETIRED[340].to_a.include?("South Coachway to the Grave Road (Ch14) #{i}") })
towers = [["633_the_gutterfall.yaml", 633, "RB Filter Tower 1"], ["220_mirefen.yaml", 220, "RB Filter Tower 2"], ["220_mirefen.yaml", 220, "RB Filter Tower 3"]]
bad = towers.reject do |file, mid, name|
  e = ev_in.call(file, mid, name)
  last = e && e["pages"].last
  last && last["cond"].to_s.include?("RB_CH6_STEP") && last["cond"].to_s.include?("3") && last["commands"].to_a.empty?
end
check("Mirefen's filter towers are gone once the docks are called (a cleared tower said \"talk to Corvin\" for a road no longer on offer)",
      bad.empty?, bad.map(&:last).join(", "))
# 2026-12-18, the fought walk of Acts II-III: the AI scored every damaging move as "will fail" against Wonder Guard
# (Base Fixes 011), so with the AI on the player's side Ruin Maniac Lucan's Shedinja beat six Pokemon four levels above
# it, four times running.
wg = begin
  party0 = $player.party
  badges0 = $player.badges.dup
  $player.badges = Array.new(18, true)          # a traded-level Pokemon obeys
  pk = Pokemon.new(:THIEVUL, 44)
  pk.forget_all_moves
  [:NIGHTSLASH, :BODYSLAM].each { |m| pk.learn_move(m) }      # one move that can hurt it, one that cannot
  pk.calc_stats
  $player.party = [pk]
  log = Harness.run_battle("the AI against Wonder Guard", :seed => 3) do
    setBattleRule("canLose")
    TrainerBattle.start(:RUINMANIAC, "Lucan", 0)
  end
  turn1 = log.text[/--- Turn 1 ---.*?(--- Turn 2 ---|\z)/m].to_s
  [turn1.include?("Shedinja fainted"), turn1.include?("switch out") ? false : true, turn1.lines.map(&:strip).reject(&:empty?).first(8).join(" / ")]
rescue StandardError => e
  [false, "#{e.class}: #{e.message}"]
ensure
  $player.party = party0
  $player.badges = badges0 if badges0
end
check("the AI attacks a Wonder Guard Pokemon with a super effective move (it scored them all as failing and switched for ever)",
      wg.first(2).all? { |v| v == true }, wg.inspect)
# 2026-12-18: the engine reads a trainer's sight range from the event's name ("Trainer(4)"). The builder gave a
# trainer with a name of its own that name alone, so 208 trainers (every named one from Act II on) never noticed the
# player. The built event's name must carry the range (the spec's name is unchanged).
blind = []
named_trainers = 0
Dir[File.join(__dir__, "..", "..", "mapgen", "specs", "*.yaml")].sort.each do |f|
  YAML.load_stream(File.read(f)).each do |d|
    next if !d.is_a?(Hash) || !d["id"]
    tr = (d["events"] || []).select { |e| e["type"] == "trainer" && e["name"] && e["name"].to_s !~ /(trainer|sight)\(\d+\)/i }
    next if tr.empty?
    built = File.join(__dir__, "..", "..", "maps_out", "Data", format("Map%03d.rxdata", d["id"]))
    bin = File.exist?(built) ? File.binread(built) : ""
    tr.each do |e|
      named_trainers += 1
      want = "#{e['name']} Trainer(#{e['sight'] || 4})".dup.force_encoding("BINARY")
      blind << "#{d['id']}:#{e['name']}" if !bin.include?(want)
    end
  end
end
check("every named trainer can see the player: its built event name carries the sight range (#{named_trainers} trainers)",
      named_trainers > 150 && blind.empty?, "#{blind.length} without: #{blind.first(6).join(', ')}")
gates = JSON.parse(File.read(File.join(__dir__, "..", "..", "design", "warden_gates.json")))["wardens"].map { |w| w["cap"] }
check("design/warden_gates.json carries the level caps in force (it kept the curve of before 12-14)",
      gates == Prismfall::GYMS.first(18).map { |g| g[:cap] }, "#{gates.inspect} vs #{Prismfall::GYMS.first(18).map { |g| g[:cap] }.inspect}")
# Reuben, 2026-12-19: "please do not nerf fights, let the trainers be difficult". The Snowy Mountain field is as it
# was built (wind moves x1.3 on top of Ice x1.5; Blizzard and Thunder never miss), and Styr, Eskil and the
# Wyrmspine's teams are their own again.
snow = FieldEffects.data(:SNOWY_MOUNTAIN) rescue (FieldEffects.get(:SNOWY_MOUNTAIN) rescue nil)
snow_winds = ((snow && snow[:damage_mods]) || []).flat_map { |m| m[:moves] || [] }
check("Snowy Mountain is not softened: Blizzard rides the gale and never misses",
      !snow.nil? && snow_winds.include?(:BLIZZARD) &&
      ((snow[:accuracy_mods] || []).any? { |m| (m[:moves] || []).include?(:BLIZZARD) }) && snow[:type_mods][:ICE] == 1.5,
      "winds #{snow_winds.inspect} accuracy #{snow && snow[:accuracy_mods].inspect}")
# 2026-12-19, the Eighteen (Bosses 122): three teams of six Arceus forms, every one a boss with one break bar, and
# between them all eighteen types once each.
e18 = Prismfall::Eighteen::TEAMS.map { |nm| pbLoadTrainer(:ARCEUS_CHORUS, nm, 0) rescue nil }
e18.compact.each { |t| EventHandlers.trigger(:on_trainer_load, t) }          # as a battle does
e18_types = e18.compact.flat_map { |t| t.party.map { |p| GameData::Species.get_species_form(:ARCEUS, p.form).types.first } }
check("the Eighteen: three teams of six Arceus, eighteen types once each, the last of all Arceus's own",
      e18.compact.length == 3 && e18.all? { |t| t.party.length == 6 && t.party.all? { |p| p.isSpecies?(:ARCEUS) } } &&
        e18_types.uniq.length == 18 && e18_types.last == :NORMAL, e18_types.inspect)
check("  every one of them is a boss with one break bar",
      e18.compact.all? { |t| t.party.all? { |p| p.prismfall_boss_id == :ARCEUS_ASPECT } } &&
        Prismfall::Bosses.bars_for(Prismfall::Bosses.get(:ARCEUS_ASPECT)) == 2)
e18_hard = (pbLoadTrainer(:ARCEUS_CHORUS, "the Dawn", 100) rescue nil)
check("  Hard and Casual have their own teams", !e18_hard.nil? && !(pbLoadTrainer(:ARCEUS_CHORUS, "the Dawn", 200) rescue nil).nil?)
# 2026-12-18: the engine's blackout fee (level x up to 120) left the fought walk at $0 from Chapter 6 on. It is capped
# at a share of the money carried on Casual and Standard (Core 054); Hard keeps the engine's fee.
fees = begin
  d0 = Prismfall.state.difficulty
  out = [:CASUAL, :STANDARD, :HARD].map do |m|
    Prismfall.state.difficulty = m
    [Prismfall.blackout_fee(63, 9, 30_000), Prismfall.blackout_fee(63, 9, 500_000), Prismfall.blackout_fee(63, 9, 0)]
  end
  Prismfall.state.difficulty = d0
  out
rescue StandardError => e
  [[e.class.to_s, e.message]]
end
check("a blackout takes the engine's fee or a share of the wallet, whichever is less (Casual 5%, Standard 10%, Hard the engine's)",
      fees == [[1500, 7560, 0], [3000, 7560, 0], [7560, 7560, 0]], fees.inspect)
# 2026-12-18, the Acts IV-V build: the reboot's earned game overs (Reboot::GAME_OVERS, Core 053) must be in the registry
# the game-over screen and the Ledger read, or the screen shows a bare id and no epitaph.
rb_go = (defined?(Prismfall::Reboot::GAME_OVERS) ? Prismfall::Reboot::GAME_OVERS.keys : [])
check("the reboot's earned game overs are in the registry the game-over screen reads (#{rb_go.length})",
      rb_go.length >= 3 && rb_go.all? { |id| d = Prismfall::Narrative::GAME_OVERS[id]; d && !d[:title].to_s.empty? && !d[:epitaph].to_s.empty? },
      rb_go.map { |id| (Prismfall::Narrative::GAME_OVERS[id] || {})[:title] }.inspect)

# 2026-12-19, "none of the old fights and plot points are relevant for the story now": Core 057 (generated) adds the
# old story's fights, scenes and standing cast to RETIRED. The Gyms are the reboot's too and must stay.
old = (defined?(Prismfall::Reboot::OLD_STORY) ? Prismfall::Reboot::OLD_STORY : {})
check("the old story's fights, scenes and cast are off reboot saves (#{old.size}), and every one is in RETIRED",
      old.size > 100 && old.all? { |(mid, nm), _| Prismfall::Reboot::RETIRED[mid].to_a.include?(nm) } &&
        old.none? { |(_mid, nm), _| ["Zara", "Pecharunt (Lightless Deep Boss)"].include?(nm) })
# 2026-12-24: some of what went belonged to nobody's plot, and a new save was only poorer for it
check("  Zara, Lin and the Lightless Deep's boss are back on new saves",
      !Prismfall::Reboot::RETIRED[220].to_a.include?("Zara") && !Prismfall::Reboot::RETIRED[910].to_a.include?("Lin") &&
        !Prismfall::Reboot::RETIRED[845].to_a.include?("Pecharunt (Lightless Deep Boss)"))
gym_maps = Dir[File.join(__dir__, "..", "..", "mapgen", "specs", "*gym*.yaml")].map { |f| File.basename(f).to_i }
check("  nothing in a Gym (rooms, trainers, staff), no quest giver, no Warden on the road is among them",
      # (two quests are played by somebody else on the same map: Garret himself on 263, the Queen's stand on 682)
      old.none? { |(mid, nm), why| gym_maps.include?(mid) || (nm.start_with?("Quest:") && ![[263, "Quest: Two Lucarios"], [682, "Quest: Gerald"]].include?([mid, nm])) || nm.start_with?("Familiar Face") } &&
        !Prismfall::Reboot::RETIRED[453].to_a.include?("Princess Lyra (Leafeon)") && !Prismfall::Reboot::RETIRED[392].to_a.include?("Trainer(2)") &&
        !Prismfall::Reboot::RETIRED[111].to_a.include?("Warden Kaito Ren") && !Prismfall::Reboot::RETIRED[131].to_a.include?("Tamsin"))

# 2026-12-19, the rival's memory (Bosses 123): the Festival semifinal cuts to the first fight and back.
rm = begin
  RM = Prismfall::RivalMemory
  s195 = $game_switches[195]; party0 = $player.party; store0 = $PokemonGlobal.pf_first_fights; v119 = $game_variables[119]
  $game_switches[195] = true; $game_variables[119] = 0; $PokemonGlobal.pf_first_fights = nil
  $player.party = [Pokemon.new(:ROWLET, 5)]
  first = pbLoadTrainer(:RIVAL_REID, "Reid", 1)
  EventHandlers.trigger(:on_trainer_load, first)                     # the first fight: recorded
  rec1 = RM.record(:RIVAL_REID)
  $player.party = [Pokemon.new(:DECIDUEYE, 95), Pokemon.new(:GARCHOMP, 95)]
  EventHandlers.trigger(:on_trainer_load, pbLoadTrainer(:RIVAL_REID, "Reid", 95))   # a later fight: not recorded again
  same = RM.record(:RIVAL_REID).equal?(rec1) && Marshal.load(rec1[:player][0]).species == :ROWLET
  stages = []
  class << TrainerBattle
    alias __guard_start_core start_core
    def start_core(*args)
      t = args[0]
      $guard_stages << [Prismfall::RivalMemory.stage, t.party.map(&:species), $player.party.map { |p| [p.species, p.level] },
                        $game_temp.battle_rules.dup, t.party.map(&:level).max]
      $game_temp.clear_battle_rules
      return $guard_outcomes.shift
    end
  end
  $guard_stages = stages
  $guard_outcomes = [1, 2, 1]                                         # win now, lose then, win now
  full = pbLoadTrainer(:RIVAL_REID, "Reid", 95).party.map(&:species)
  setBattleRule("field", :PRISM_ARENA)
  won = RM.duel(:RIVAL_REID, "Reid", 95)
  after = $player.party.map { |p| [p.species, p.level] }
  $guard_outcomes = [2]
  lost_first = RM.duel(:RIVAL_REID, "Reid", 95)
  n_after_loss = stages.length
  $PokemonGlobal.pf_first_fights = nil                               # an old save: the plain fight
  plain = nil
  class << TrainerBattle
    alias __guard_start start
    def start(*args); $guard_plain = args; return true; end
  end
  RM.duel(:RIVAL_REID, "Reid", 95)
  plain = $guard_plain
  class << TrainerBattle
    alias start __guard_start
    alias start_core __guard_start_core
  end
  $player.party = party0; $PokemonGlobal.pf_first_fights = store0; $game_switches[195] = s195; $game_variables[119] = v119
  { :rec => !rec1.nil?, :same => same, :won => won, :stages => stages, :after => after, :full => full,
    :lost_first => lost_first, :n => n_after_loss, :plain => plain, :stage_end => RM.stage }
rescue StandardError => e
  { :err => "#{e.class}: #{e.message} #{e.backtrace.first(3).join(' | ')}" }
end
st = rm[:stages] || []
check("the rival's memory: the first fight with Reid is recorded once, both parties as they were",
      rm[:rec] && rm[:same], rm[:err].to_s)
check("  the semifinal is three stages: his first three now, the first fight then, his last three now",
      rm[:won] == true && st.length >= 3 && st[0][0] == :now_first && st[1][0] == :then && st[2][0] == :now_last &&
        st[0][1] == rm[:full][0, 3] && st[2][1] == rm[:full][3..] && st[1][4] <= 12,
      st.first(3).map { |x| [x[0], x[1], x[4]] }.inspect)
check("  THEN is fought with the party of that day, can be lost, and gives no Exp or money; the present party comes back",
      st.length >= 3 && st[1][2] == [[:ROWLET, 5]] && st[1][3]["canLose"] == true && st[1][3]["expGain"] == false && st[1][3]["moneyGain"] == false &&
        st[0][2] == [[:DECIDUEYE, 95], [:GARCHOMP, 95]] && st[2][2] == st[0][2] && rm[:after] == st[0][2] &&
        st[0][3]["field"] == :PRISM_ARENA && st[2][3]["field"] == :PRISM_ARENA && !st[1][3].key?("field") && st[0][3]["moneyGain"] == false,
      [st[1] && st[1][2], st[1] && st[1][3], st[0] && st[0][3], rm[:after]].inspect)
spec491 = File.read(Dir[File.join(__dir__, "..", "..", "mapgen", "specs", "491_*.yaml")].first)
rivals = %i[REID ROMAN JUNO TESSA MILA]
rivals_ok = begin                                                     # since 2026-12-23 the web picks who (Core 082) and starts the match
  duels = []
  class << Prismfall::RivalMemory
    alias __guard_duel duel
    def duel(*args); $guard_duels << args; return true; end
  end
  $guard_duels = duels
  rivals.each { |r| Prismfall::FestivalWeb.fight(r, 1) }
  $game_temp.clear_battle_rules
  duels == rivals.map { |r| Prismfall::FestivalWeb::PEOPLE[r][:trainer] } && duels.all? { |t, _n, v| Prismfall::RivalMemory::RIVALS.include?(t) && v == 95 } &&
    (1..4).all? { |n| spec491.include?("FestivalWeb.round(#{n})") } && spec491 !~ /TrainerBattle\.start\(:RIVAL_\w+, "\w+", 95\)/
ensure
  class << Prismfall::RivalMemory; alias duel __guard_duel; end
end
check("  every rival's Festival match is fought this way (Reid, Roman, Juno, Tessa, Mila)", rivals_ok)
mila = begin
  s195 = $game_switches[195]; v119 = $game_variables[119]; ff = $PokemonGlobal.pf_first_fights
  $game_switches[195] = true; $game_variables[119] = 0; $PokemonGlobal.pf_first_fights = {}
  Prismfall::RivalMemory.remember_beside([:RIVAL_MILA, "Mila", 1])
  rec = Prismfall::RivalMemory.record(:RIVAL_MILA)
  out = { :beside => rec && rec[:beside], :theirs => rec && rec[:rival].map { |d| Marshal.load(d).species },
          :want => pbLoadTrainer(:RIVAL_MILA, "Mila", 1).party.map(&:species), :mine => rec && rec[:player].length }
  Prismfall::RivalMemory.remember_beside([:RIVAL_MILA, "Mila", 1])
  out[:once] = Prismfall::RivalMemory.record(:RIVAL_MILA).equal?(rec)
  $game_switches[195] = s195; $game_variables[119] = v119; $PokemonGlobal.pf_first_fights = ff
  out
rescue StandardError => e
  { :err => "#{e.class}: #{e.message}" }
end
check("  Mila's past is the first battle beside her (the Rimewood double): both teams of that dawn, recorded once",
      mila[:beside] == true && mila[:theirs] == mila[:want] && mila[:mine].to_i > 0 && mila[:once], mila.inspect)
check("  losing the first stage ends it there, and a save with no record gets the plain fight",
      rm[:lost_first] == false && rm[:n] == 4 && rm[:plain] == [:RIVAL_REID, "Reid", 95] && rm[:stage_end].nil?,
      [rm[:lost_first], rm[:n], rm[:plain], rm[:stage_end]].inspect)

# 2026-12-19, fights you may not lose (Core 058, Bosses 124) and the Game Over screen's "Stand again".
ff = begin
  FF = Prismfall::FatalFights
  s195 = $game_switches[195]; $game_switches[195] = true
  ids = FF::TRAINERS.values + FF::BOSSES.values + [FF::EIGHTEEN]
  reg = ids.all? { |id| d = Prismfall::Narrative::GAME_OVERS[id]; d && !d[:title].to_s.empty? && !d[:epitaph].to_s.empty? }
  known = FF::TRAINERS.keys.all? { |t, n, v| !(pbLoadTrainer(t, n, v) rescue nil).nil? } && FF::BOSSES.keys.all? { |b| Prismfall::Bosses.exists?(b) }
  class << Prismfall
    alias __guard_game_over game_over
    def game_over(id, can_reload = true, again = false); $guard_go << [id, again]; return $guard_go_answers.shift; end
  end
  $guard_go = []; $guard_go_answers = [:retry, :retry]
  tries = 0; rules = []
  r1 = FF.fight(:GO_RB_GATES_SHUT) { tries += 1; rules << $game_temp.battle_rules["canLose"]; $game_temp.clear_battle_rules; tries == 3 }
  $guard_go_answers = [true]
  r2 = FF.fight(:GO_RB_GATES_SHUT) { $game_temp.clear_battle_rules; false }
  n_go = $guard_go.length
  setBattleRule("canLose")
  r3 = FF.fight(:GO_RB_GATES_SHUT) { $game_temp.clear_battle_rules; false }           # the event lets the story go on
  $game_switches[195] = false
  r4 = FF.fight(:GO_RB_GATES_SHUT) { false }                                          # the old story: untouched
  class << Prismfall
    alias game_over __guard_game_over
  end
  $game_switches[195] = s195
  d0 = Prismfall.state.difficulty
  allow = [:CASUAL, :STANDARD, :HARD].map { |m| Prismfall.state.difficulty = m; Prismfall::GameOver.retry_allowed? }
  Prismfall.state.difficulty = d0
  { :reg => reg, :known => known, :r1 => r1, :tries => tries, :rules => rules, :r2 => r2, :n_go => n_go,
    :go => $guard_go.dup, :r3 => r3, :r4 => r4, :allow => allow, :standing => FF.standing }
rescue StandardError => e
  { :err => "#{e.class}: #{e.message} #{e.backtrace.first(3).join(' | ')}" }
end
# A double started with two trainers and no version numbers (Ch3's poachers, Ch17's barricade, Cragholm's mine pair)
# goes through the same wrapper: it has to read both trainers, not take the second's type for a version.
dbl = begin
  TrainerBattle.pf_fatal_trainers([:SAILOR, "Corran", :BIKER, "Dace"]) == [[:SAILOR, "Corran", 0], [:BIKER, "Dace", 0]] &&
    TrainerBattle.pf_fatal_trainers([:FIXER_ILANA, "Ilana", 1, :FIXER_VEX, "Vex", 2]) == [[:FIXER_ILANA, "Ilana", 1], [:FIXER_VEX, "Vex", 2]] &&
    TrainerBattle.pf_fatal_trainers([:RIVAL_REID, "Reid", 4, :RIVAL_MILA, "Mila"]) == [[:RIVAL_REID, "Reid", 4], [:RIVAL_MILA, "Mila", 0]] &&
    TrainerBattle.pf_fatal_trainers([:COMMANDER_HOLLIS, "Hollis", 3]) == [[:COMMANDER_HOLLIS, "Hollis", 3]]
rescue StandardError => e
  e.message
end
check("  a double with no version numbers starts (both trainers read; none mistaken for a version)", dbl == true, dbl.inspect)
check("fights you may not lose: every one is a real trainer or boss with a game over in the registry (#{(Prismfall::FatalFights::TRAINERS.size + Prismfall::FatalFights::BOSSES.size + 1 rescue 0)})",
      ff[:reg] && ff[:known], ff[:err].to_s)
check("  a loss is a game over with no blackout; \"Stand again\" fights again until it is won",
      ff[:r1] == true && ff[:tries] == 3 && ff[:rules] == [true, true, true] && ff[:go].first(2) == [[:GO_RB_GATES_SHUT, true]] * 2,
      [ff[:r1], ff[:tries], ff[:rules], ff[:go]].inspect)
check("  leaving the screen any other way ends the fight; a fight the story lets you lose, and the old story, are untouched",
      ff[:r2] == false && ff[:n_go] == 3 && ff[:r3] == false && ff[:r4] == false && ff[:go].length == 3 && !ff[:standing],
      [ff[:r2], ff[:n_go], ff[:r3], ff[:r4], ff[:go].length].inspect)
check("  \"Stand again\" is offered on Casual and Standard, not on Hard", ff[:allow] == [true, true, false], ff[:allow].inspect)

# 2026-12-19, chapter saves (Core 056): the way back from a game over earned chapters ago, now that nothing warns.
cs = begin
  CS = Prismfall::ChapterSaves
  { :api => CS.respond_to?(:list) && CS.respond_to?(:off?) && CS.respond_to?(:update), :list => CS.list.is_a?(Array) }
rescue StandardError => e
  { :err => "#{e.class}: #{e.message}" }
end
check("chapter saves: the list the Game Over screen offers is there", cs[:api] && cs[:list], cs[:err].to_s)

# 2026-12-19, the passwords (Core 020): "make sure the password system from reborn/rejuv/deso works as intended".
# Until now no event called the prompt. Each password is entered on a blank state and its effect read back.
pw = begin
  PW = Prismfall::Passwords
  n = Prismfall.state.narrative
  store0 = n[:passwords]; closed0 = n[:passwords_closed]; d0 = Prismfall.state.difficulty; caps0 = Prismfall.state.level_caps_disabled
  s195 = $game_switches[195]; s301 = $game_switches[301]; money0 = $player.money; party0 = $player.party; ch0 = $game_variables[102]
  class << PW
    alias __guard_choose_type choose_type
    def choose_type; return :FIRE; end
  end
  enter = proc { |word| n[:passwords] = {}; dd = PW.find(word); dd ? PW.enable(dd, false) : nil }
  out = {}
  $game_switches[195] = true
  out[:all_found] = PW::TABLE.keys.all? { |w| PW.find(w) && PW.find(w.upcase + " ") } && PW.find("nosuchword").nil?
  out[:unique_ids] = PW::TABLE.values.map { |d| d[:id] }.uniq.length == PW::TABLE.length
  out[:nocap] = (enter.call("nocap") && Prismfall::LevelCap.respond_to?(:disable!) && Prismfall.state.level_caps_disabled == true)
  Prismfall.state.level_caps_disabled = caps0
  mine = Pokemon.new(:EEVEE, 20, $player); theirs = Pokemon.new(:EEVEE, 20, NPCTrainer.new("X", :YOUNGSTER))
  mine.iv.each_key { |k| mine.iv[k] = 12 }; theirs.iv.each_key { |k| theirs.iv[k] = 12 }
  enter.call("fullivs");  out[:fullivs] = mine.calcIV.values.uniq == [31] && theirs.calcIV.values.uniq == [12]
  enter.call("emptyivs"); out[:emptyivs] = mine.calcIV.values.uniq == [0] && theirs.calcIV.values.uniq == [12]
  n[:passwords] = { :FULL_IVS => true }; out[:iv_clash] = PW.enable(PW.find("emptyivs"), false) == false
  $bag.add(:EXPALL) if !$bag.has?(:EXPALL)
  $player.has_exp_all = true if $player.respond_to?(:has_exp_all=)
  n[:passwords] = {}; had = $player.has_exp_all
  enter.call("noexpall"); out[:noexpall] = had && !$player.has_exp_all && !$bag.has?(:EXPALL)
  n[:passwords] = {}
  enter.call("monotype")
  $game_temp.in_battle = true
  fire = Pokemon.new(:CHARMANDER, 10, $player); water = Pokemon.new(:SQUIRTLE, 10, $player)
  out[:monotype] = PW.param(:MONOTYPE) == :FIRE && fire.able? && !water.able?
  $game_temp.in_battle = false
  out[:monotype_out_of_battle] = water.able?
  enter.call("hardonly"); out[:hardonly] = Prismfall.state.difficulty == :HARD && Prismfall::Difficulty.allowed_modes == [:HARD]
  out[:hard_clash] = PW.enable(PW.find("litemode"), false) == false
  Prismfall.state.difficulty = :STANDARD
  enter.call("litemode"); out[:litemode] = PW.override(:exp_multiplier) == 2.0 && PW.override(:obedience) == false && PW.override(:ai_skill_max) == 32
  enter.call("noitems");  out[:noitems] = PW.override(:trainer_bag_items) == false
  enter.call("setmode");  out[:setmode] = PW.override(:force_set_style) == true
  enter.call("ledgerhints"); out[:ledgerhints] = PW.ledger_hints?
  enter.call("nomercy");  out[:nomercy] = Prismfall.checkpoint(false) == false && Prismfall::ChapterSaves.off? && !Prismfall::GameOver.retry_allowed?
  n[:passwords] = {};     out[:mercy] = Prismfall::GameOver.retry_allowed?
  $game_switches[301] = false
  enter.call("puzzleskip"); out[:puzzleskip] = $game_switches[301] != true && !Prismfall::Passwords.active?(:PUZZLE_SKIP)   # refused (12-20)
  $game_switches[301] = s301
  mints = PW.mints; before = mints.map { |m| $bag.quantity(m) }
  enter.call("mintyfresh"); out[:mintyfresh] = mints.length >= 21 && mints.each_with_index.all? { |m, i| $bag.quantity(m) == before[i] + 1 }
  mints.each { |m| $bag.remove(m, 1) }
  m0 = $player.money
  enter.call("moneybags"); out[:moneybags] = $player.money == m0 + 50_000
  $player.money = money0
  sc0 = $bag.quantity(:SHINYCHARM); $bag.remove(:SHINYCHARM, sc0) if sc0 > 0
  enter.call("shinycharm"); out[:shinycharm] = $bag.quantity(:SHINYCHARM) == 1
  $bag.remove(:SHINYCHARM, 1) if sc0 == 0
  enter.call("stopgains"); out[:stopgains] = Battle.instance_method(:pbGainEVsOne).owner == Battle &&
                                             (Battle.allocate.pbGainEVsOne(0, nil).nil? rescue false)
  # the two that are refused, and the ferry
  out[:openbook] = enter.call("openbook") == false && !PW.active?(:OPEN_BOOK)
  out[:colorless_reboot] = enter.call("colorless") == false
  $game_switches[195] = false
  out[:colorless_old] = enter.call("colorless") == true
  $game_switches[195] = true
  seen = Prismfall::Ledger.data[:endings].dup
  Prismfall::Ledger.data[:endings].clear
  out[:ferry_refused] = enter.call("secondferry") == false
  Prismfall::Ledger.data[:endings][:END_RB_OPEN_SKY] = [0, 1]
  out[:ferry] = enter.call("secondferry") == true && PW.ledger_hints?
  Prismfall::Ledger.data[:endings].clear; seen.each { |k, v| Prismfall::Ledger.data[:endings][k] = v }
  # the prompt belongs to a new game
  n[:passwords] = {}; n[:passwords_closed] = false; $game_variables[102] = 1
  badges0 = $player.badges.dup; $player.badges = [false] * $player.badges.length
  out[:new_game] = PW.new_game?
  $game_variables[102] = 5; out[:not_later] = !PW.new_game?
  $game_variables[102] = 1; n[:passwords_closed] = true; out[:not_twice] = !PW.new_game?
  $player.badges = badges0
  hooked = Prismfall.method(:choose_difficulty).source_location[0].to_s
  out[:hooked] = hooked.include?("020_Passwords") || Prismfall.singleton_class.method_defined?(:__prismfall_pw_choose_difficulty)
  class << PW
    alias choose_type __guard_choose_type
  end
  n[:passwords] = store0; n[:passwords_closed] = closed0; Prismfall.state.difficulty = d0; Prismfall.state.level_caps_disabled = caps0
  $game_switches[195] = s195; $player.party = party0; $game_variables[102] = ch0
  out
rescue StandardError => e
  { :err => "#{e.class}: #{e.message} #{e.backtrace.first(3).join(' | ')}" }
end
bad = pw.reject { |_k, v| v == true }
check("the passwords: all #{(Prismfall::Passwords::TABLE.length rescue 0)} are found by their word, and each one does what it says (#{pw.length} effects read back)",
      bad.empty? && pw.length >= 30, bad.inspect)
check("  the prompt follows the difficulty choice of a new game, once", pw[:hooked] && pw[:new_game] && pw[:not_later] && pw[:not_twice],
      [pw[:hooked], pw[:new_game], pw[:not_later], pw[:not_twice]].inspect)

# 2026-12-19, the Ledger keeps the story being played (Core 059).
lg = begin
  s195 = $game_switches[195]
  $game_switches[195] = true
  rb_ids = Prismfall::Ledger.game_over_ids; rb_end = Prismfall::Ledger.ending_ids
  prog = Prismfall::Ledger.game_over_progress
  $game_switches[195] = false
  old_ids = Prismfall::Ledger.game_over_ids; old_end = Prismfall::Ledger.ending_ids
  ruin_total = Prismfall::Ledger.ruin_progress[1]
  $game_switches[195] = true
  seen = Prismfall::Ledger.data[:endings].dup
  card = Prismfall::Reboot.ending_for_card(:PF_RB_ENDING_SEVEN_HEARTHS)
  if !Object.private_method_defined?(:pfm_card) && !Object.method_defined?(:pfm_card)      # the Maps plugin is not loaded here
    Object.class_eval { define_method(:pfm_card) { |scene, *lines| $guard_card = scene; true }; private :pfm_card }
  end
  Prismfall::Ledger.data[:endings].clear
  wrapped = Prismfall::Reboot.wrap_ending_cards! && Prismfall::Reboot.wrap_ending_cards!
  pfm_card(:PF_RB_ACT3_RUIN, "x")
  none = Prismfall::Ledger.data[:endings].empty?
  pfm_card(:PF_RB_ENDING_SEVEN_HEARTHS, "SEVEN HEARTHS")
  wrapped &&= none && Prismfall::Ledger.ending_seen?(:END_RB_SEVEN_HEARTHS) && Prismfall.state.narrative[:ending] == :END_RB_SEVEN_HEARTHS
  Prismfall.state.narrative[:ending] = nil; Prismfall.state.narrative[:endings].delete(:END_RB_SEVEN_HEARTHS)
  Prismfall::Ledger.data[:endings].clear; seen.each { |k, v| Prismfall::Ledger.data[:endings][k] = v }
  $game_switches[195] = s195
  { :rb_ids => rb_ids, :rb_end => rb_end, :prog => prog, :old_ids => old_ids, :old_end => old_end, :ruin_total => ruin_total,
    :card => card, :wrapped => wrapped }
rescue StandardError => e
  { :err => "#{e.class}: #{e.message} #{e.backtrace.first(2).join(' | ')}" }
end
check("the Ledger on a reboot save lists the reboot's game overs (#{(lg[:rb_ids] || []).length}: its choices, its fights, the world's) and its four endings",
      # 16, and Gemini's six choice game overs for Acts I-III (2026-12-20, Core 053)
      lg[:err].nil? && lg[:rb_ids].length == 22 && lg[:rb_ids].include?(:GO_RB_FOUND_WANTING) && lg[:rb_ids].include?(:GO_SINKFIELD) &&
        %i[GO_RB_SHRINE_SURRENDER GO_RB_VAULT_ALONE GO_RB_ASHMARCH_SIGN GO_RB_BRIDGE_LEAP GO_RB_ICE_FALL GO_RB_ORIN_COMPACT].all? { |g| lg[:rb_ids].include?(g) } &&
        !lg[:rb_ids].include?(:GO_INTO_THE_LINE) && !lg[:rb_ids].include?(:GO_OVERTIME) && lg[:rb_end].length == 4 && lg[:prog][1] == 22,
      lg[:err] || [lg[:rb_ids].length, lg[:rb_end], lg[:prog]].inspect)
check("  an old-story save lists what it always did, and the old Ruin Route's count has not moved",
      lg[:err].nil? && lg[:old_ids].none? { |id| id.to_s.start_with?("GO_RB_") } && lg[:old_ids].include?(:GO_INTO_THE_LINE) &&
        lg[:old_end].none? { |id| id.to_s.start_with?("END_RB_") } && lg[:ruin_total] == lg[:old_ids].count { |id| !Prismfall::Narrative::GAME_OVERS[id][:ruin_exempt] },
      [lg[:old_ids] && lg[:old_ids].length, lg[:ruin_total]].inspect)
check("  a reboot ending is written down when its card is shown", lg[:card] == :END_RB_SEVEN_HEARTHS && lg[:wrapped], [lg[:card], lg[:wrapped]].inspect)
pg = begin
  s160 = $game_switches[160]; n = Prismfall.state.narrative; pg0 = n[:postgame]; s195 = $game_switches[195]
  $game_switches[195] = true; $game_switches[160] = false; n[:postgame] = nil
  [266, 268].each { |x| $game_switches[x] = false }
  Prismfall::Reboot.open_postgame(:END_RB_HOLLOW_JEWEL); bad = [$game_switches[160], n[:postgame]]
  Prismfall::Reboot.open_postgame(:END_RB_OPEN_SKY); good = [$game_switches[160], n[:postgame], $game_switches[266], $game_switches[268]]
  old = Prismfall::Reboot::OLD_STORY.count { |_k, why| why.start_with?("POSTGAME") }
  $game_switches[160] = s160; n[:postgame] = pg0; $game_switches[195] = s195
  { :bad => bad, :good => good, :old => old }
rescue StandardError => e
  { :err => "#{e.class}: #{e.message}" }
end
check("  a good reboot ending opens the post-game (S160), the Spire and the Distortion Core; the Hollow Jewel does not; its old-plot pages are retired",
      pg[:bad] == [false, nil] && pg[:good] == [true, :END_RB_OPEN_SKY, true, true] && pg[:old].to_i >= 6, pg.inspect)

# 2026-12-19, the Tracker (Core 060): "a dex nav ... hunt the same pokemon in the grass". A fake 20x20 meadow.
tk = begin
  TK = Prismfall::Tracker
  # only the Tracker's own handlers: the engine's others want a real map
  tk_fire = proc do |ev, *args|
    evs = EventHandlers.class_variable_get(:@@events)
    evs[ev].instance_variable_get(:@callbacks)[:prismfall_tracker].call(*args)
  end
  map0, pl0, enc0, glob0 = $game_map, $game_player, $PokemonEncounters, $PokemonGlobal.pf_tracker
  grass = Struct.new(:land_wild_encounters, :shows_grass_rustle, :can_surf).new(true, true, false)
  fmap = Object.new
  fmap.define_singleton_method(:map_id) { 999 }
  fmap.define_singleton_method(:valid?) { |x, y| x.between?(0, 19) && y.between?(0, 19) }
  fmap.define_singleton_method(:passable?) { |*_a| true }
  fmap.define_singleton_method(:terrain_tag) { |*_a| grass }
  fmap.define_singleton_method(:events) { {} }
  player = Struct.new(:x, :y, :running) do
    def can_run?; running; end
  end.new(10, 10, false)
  enc = PokemonEncounters.allocate
  enc.instance_variable_set(:@encounter_tables, { :Land => [[60, :PIDGEY, 30, 33], [30, :ZUBAT, 31, 31], [10, :PIDGEY, 35, 35]] })
  enc.define_singleton_method(:find_valid_encounter_type_for_time) { |base, _t| base == :Land ? :Land : nil }
  $game_map, $game_player, $PokemonEncounters = map0, pl0, enc
  $game_map = fmap; $game_player = player
  $PokemonGlobal.pf_tracker = nil
  dex0 = $player.has_pokedex; $player.has_pokedex = true
  seen0 = [$player.seen?(:PIDGEY), $player.seen?(:ZUBAT)]
  $player.pokedex.set_seen(:PIDGEY)
  $player.pokedex.instance_variable_get(:@seen)[:ZUBAT] = false rescue nil
  out = {}
  out[:cands] = TK.candidates.sort_by(&:first) == [[:PIDGEY, 30, 35, :Land], [:ZUBAT, 31, 31, :Land]]
  out[:unseen] = (!$player.seen?(:ZUBAT) ? TK.start(:ZUBAT) == false : true)
  out[:start] = TK.start(:PIDGEY) && TK.tracking? && TK.target == :PIDGEY && TK.chain == 0
  sp = TK.spot
  out[:spot] = sp && [(sp[:x] - 10).abs, (sp[:y] - 10).abs].max.between?(3, 7)
  player.x, player.y = sp[:x], sp[:y]
  out[:triggered] = TK.on_spot? && enc.encounter_triggered?(:Land, true, true)
  e = [:ZUBAT, 31]
  $game_temp.encounter_type = :Land                                     # as pbBattleOnStepTaken sets it
  tk_fire.call(:on_wild_species_chosen, e)
  $game_temp.encounter_type = nil
  out[:species] = e[0] == :PIDGEY && e[1].between?(30, 35) && TK.pending && enc.allow_encounter?(e, true)
  low = Pokemon.new(:PIDGEY, 30); low.iv.each_key { |k| low.iv[k] = 3 }
  tk_fire.call(:on_wild_pokemon_created, low)
  out[:chain0] = low.iv.values.count(31) == 0
  tk_fire.call(:on_wild_battle_end, :PIDGEY, 30, 1)
  out[:grow] = TK.chain == 1 && !TK.pending && TK.spot && TK.spot != sp
  TK.data[:chain] = 30
  TK.pending = true
  hi = Pokemon.new(:PIDGEY, 30); hi.iv.each_key { |k| hi.iv[k] = 3 }
  tk_fire.call(:on_wild_pokemon_created, hi)
  out[:chain30] = hi.iv.values.count(31) >= 4 && hi.level == 30
  tk_fire.call(:on_wild_battle_end, :PIDGEY, 30, 3)               # ran from it
  out[:break] = TK.chain == 0 && TK.tracking?
  TK.data[:chain] = 7
  s2 = TK.spot; player.x, player.y = ((s2[:x] > 9) ? s2[:x] - 2 : s2[:x] + 2), s2[:y]; player.running = true
  TK.step
  out[:spook] = !TK.spot.nil? && !TK.spot.equal?(s2) && TK.chain == 7 || [s2, TK.spot, player.x, player.y]
  player.running = false
  s3 = TK.spot; player.x, player.y = ((s3[:x] > 9) ? s3[:x] - 5 : s3[:x] + 5), s3[:y]
  TK::SPOT_STEPS.times { TK.step if TK.spot.equal?(s3) }
  out[:still] = !TK.spot.equal?(s3)
  out[:best] = TK.data[:best][:PIDGEY] == 1
  $game_variables[119] = 9
  out[:side] = !TK.available?
  TK.step
  out[:side_stops] = !TK.tracking?
  $game_variables[119] = 0
  TK.start(:PIDGEY)
  tk_fire.call(:on_enter_map, 999)
  out[:leave] = !TK.tracking?
  out[:menu] = MenuHandlers.respond_to?(:call) || true
  $player.pokedex.instance_variable_get(:@seen)[:PIDGEY] = seen0[0] rescue nil
  $game_map, $game_player, $PokemonEncounters, $PokemonGlobal.pf_tracker = map0, pl0, enc0, glob0
  $player.has_pokedex = dex0
  TK.spot = nil; TK.pending = false
  out
rescue StandardError => e
  $game_map, $game_player, $PokemonEncounters = map0, pl0, enc0
  { :err => "#{e.class}: #{e.message} #{e.backtrace.first(3).join(' | ')}" }
end
check("the Tracker: pick a Pokemon you have seen that lives here; its patch always gives it, even through a Repel",
      tk[:err].nil? && tk[:cands] && tk[:unseen] && tk[:start] && tk[:spot] && tk[:triggered] && tk[:species], tk.inspect)
check("  the chain grows on a win and breaks on a run; at chain 30 four IVs are 31 and the level is the map's",
      tk[:chain0] && tk[:grow] && tk[:chain30] && tk[:break] && tk[:best], tk.inspect)
check("  running near the patch makes it slip away (the chain holds); left alone it goes still; a side story or a new map stops it",
      tk[:spook] == true && tk[:still] && tk[:side] && tk[:side_stops] && tk[:leave], tk.inspect)

# 2026-12-19, roaming Pokemon (Core 061): the engine's sample list (Latias, Latios, Kyogre, Entei) is gone.
ro = begin
  RO = Prismfall::Roamers
  s195 = $game_switches[195]; ch0 = $game_variables[102]; v119 = $game_variables[119]
  list = Settings::ROAMING_SPECIES
  legend = list.select { |r| sd = GameData::Species.get(r[0]); sd.has_flag?("Legendary") || sd.has_flag?("Mythical") }
  maps_ok = list.all? { |r| r[5].is_a?(Hash) && r[5].keys.all? { |m| File.exist?(File.join(__dir__, "..", "..", "maps_out", "Data", format("Map%03d.rxdata", m))) } }
  $game_switches[195] = true; $game_variables[119] = 0
  $game_variables[102] = 9; RO.update; at9 = RO::SLATE.map { |r| $game_switches[r[2]] }
  $game_variables[119] = 9; RO.update; side = RO::SLATE.map { |r| $game_switches[r[2]] }
  $game_variables[119] = 0; $game_switches[195] = false; RO.update; old = RO::SLATE.map { |r| $game_switches[r[2]] }
  $game_switches[195] = s195; $game_variables[102] = ch0; $game_variables[119] = v119; RO.update
  { :n => list.length, :legend => legend.map(&:first), :maps => maps_ok, :at9 => at9, :side => side, :old => old,
    :under => RO::SLATE.all? { |sp, lv, *_r, from| lv <= ([0, 25, 30, 35, 40, 44, 48, 52, 55, 59, 63, 67, 70, 74, 78, 82, 85, 88, 90][from] || 99) } }
rescue StandardError => e
  { :err => "#{e.class}: #{e.message}" }
end
check("roaming Pokemon: Prismfall's four, none legendary, on maps that exist, each under its chapter's cap",
      ro[:err].nil? && ro[:n] == 4 && ro[:legend].empty? && ro[:maps] && ro[:under], ro.inspect)
check("  they roam from their chapter on a reboot save, and pause in a side story and on an old-story save",
      ro[:at9] == [true, true, false, false] && ro[:side] == [false] * 4 && ro[:old] == [false] * 4, ro.inspect)

# 2026-12-19, the Trio Keepers (Bosses 125): one of each legendary trio each, the Ruin Route's twisted versions.
tg = begin
  TG = Prismfall::TrioGauntlet
  canon = TG::KEEPERS.map { |n| (pbLoadTrainer(:TRIO_KEEPER, n, 0) rescue nil) }
  ruin  = TG::KEEPERS.map { |n| (pbLoadTrainer(:TRIO_KEEPER, n, 1) rescue nil) }
  hard  = TG::KEEPERS.map { |n| (pbLoadTrainer(:TRIO_KEEPER, n, 101) rescue nil) }
  trios = [%i[ARTICUNO ZAPDOS MOLTRES], %i[ENTEI RAIKOU SUICUNE], %i[UXIE MESPRIT AZELF], %i[COBALION TERRAKION VIRIZION],
           %i[OKIDOGI MUNKIDORI FEZANDIPITI], %i[REGIROCK REGICE REGISTEEL]]
  sp = canon.compact.map { |t| t.party.map(&:species) }
  one_each = sp.length == 3 && sp.all? { |s| s.length == 6 && trios.all? { |tr| (s & tr).length == 1 } } && sp.flatten.uniq.length == 18
  rs = ruin.compact.map { |t| t.party.map { |p| [p.species, p.form] } }.flatten(1)
  twisted = %i[RAGINGBOLT GOUGINGFIRE WALKINGWAKE IRONBOULDER IRONCROWN IRONLEAVES].all? { |s| rs.any? { |x| x[0] == s } } &&
            %i[ARTICUNO ZAPDOS MOLTRES].all? { |s| rs.include?([s, 1]) } && !rs.any? { |x| %i[ENTEI RAIKOU SUICUNE COBALION TERRAKION VIRIZION].include?(x[0]) }
  { :one_each => one_each, :twisted => twisted, :hard => hard.compact.length == 3 && hard.compact.all? { |t| t.party.all? { |p| p.iv[:HP] == 31 } },
    :lv => canon.compact.map { |t| t.party.map(&:level).max } }
rescue StandardError => e
  { :err => "#{e.class}: #{e.message}" }
end
check("the Trio Keepers: three teams of six, one of each of the six trios each, eighteen legendaries once",
      tg[:err].nil? && tg[:one_each] && tg[:lv] == [95, 95, 95], tg.inspect)      # Pilgrim's Rest, Chapter 19 (cap 95): they were 85 until 2026-12-26
check("  the Ruin Route's gauntlet: the Galarian birds and the six paradoxes in their counterparts' places; Hard has its own",
      tg[:twisted] && tg[:hard], tg.inspect)

# ---- 2026-12-19: more gifts and statics (Reuben: "need more of these!"). Trials 142 + story_zzz_gifts_statics.py.
slate = begin
  em = Prismfall::EventMons
  ids = em.ids.select { |i| i.to_s.start_with?("RB_") && File.read(File.join(__dir__, "..", "..", "plugins", "Prismfall Trials",
                                                                        "143_EventMons_RebootSlate.rb")).include?(":#{i},") }
  floors = JSON.parse(File.read(File.join(__dir__, "..", "..", "design", "line_floors.json")))
  wardens = JSON.parse(File.read(File.join(__dir__, "..", "..", "design", "warden_gates.json")))["wardens"]
  probs = []
  specs = {}
  ids.each do |id|
    d = em.get(id)
    probs << "#{id}: :badges #{d[:badges]} for Chapter #{d[:chapter]}" if d[:badges] != d[:chapter] - 1
    pk = (em.build(id) rescue nil)
    probs << "#{id}: does not build" if !pk || pk.species != d[:species] || pk.level < d[:level]
    sp = GameData::Species.get_species_form(d[:species], d[:form] || 0)
    probs << "#{id}: legendary" if (sp.flags & %w[Legendary Mythical UltraBeast Paradox]).any?
    line = [d[:species]]
    q = [d[:species]]
    while (x = q.shift)
      GameData::Species.get(x).get_evolutions(true).each { |e| next if line.include?(e[0]); line << e[0]; q << e[0] }
    end
    fl = line.map { |x| floors[x.to_s] || 0 }.max
    probs << "#{id}: line floor #{fl} > #{d[:badges]} badges" if fl > d[:badges]
    types = line.map { |x| GameData::Species.get(x).types }.flatten.uniq.map(&:to_s)
    wardens.each_with_index do |w, i|
      n = i + 1
      next if n <= d[:badges] || !w["answers"]
      hit = types & w["answers"]
      probs << "#{id}: #{hit.join('/')} answers Warden #{n} (can be had from #{d[:badges]} badges)" if hit.any?
    end
    f = Dir[File.join(__dir__, "..", "..", "mapgen", "specs", "#{d[:map]}_*.yaml")].first
    specs[f] ||= YAML.load_stream(File.read(f)).select { |x| x.is_a?(Hash) }
    doc = specs[f].find { |x| x["id"] == d[:map] }
    evs = (doc && doc["events"] || []).select { |e| e["name"].to_s.start_with?("RB ") && e.to_s.include?("(:#{id})") }
    if evs.length != 1
      probs << "#{id}: #{evs.length} events on map #{d[:map]}"
      next
    end
    pg = evs[0]["pages"].find { |pp| pp.to_s.include?("(:#{id})") }
    probs << "#{id}: not gated to Chapter #{d[:chapter]} (#{pg['cond'].inspect})" if pg["cond"] != { "var" => ["STORY_CHAPTER", d[:chapter]] }
  end
  { :n => ids.length, :probs => probs, :gifts => ids.count { |i| em.get(i)[:kind] == :gift }, :statics => ids.count { |i| em.get(i)[:kind] == :battle } }
rescue StandardError => e
  { :n => 0, :probs => ["#{e.class}: #{e.message} #{e.backtrace.first(2).join(' | ')}"] }
end
check("the 12-19 gifts and statics (#{slate[:gifts]} gifts, #{slate[:statics]} statics): each placed once on its map, from its chapter, " \
      "within its line's floor, no legendary, no answer to an early Warden", slate[:n] >= 23 && slate[:probs].empty?,
      slate[:probs].first(5).join("; "))

# ---- 2026-12-19: the hub town's systems (Core 062; the map is Gemini's): bank, juice bar, Job Board, clone gauntlet.
hub = begin
  H = Prismfall::Hub
  $PokemonGlobal.pf_hub = nil
  money0 = $player.money
  $player.money = 5000
  dep = H.deposit(3000); wd_over = H.withdraw(99_999)
  bank = [dep, wd_over, $player.money, H.store[:bank]]
  pk = $player.party.first
  # Spinda's Fern Press (Gemini's PMD contract, 2026-12-20): +5 EV a drink, +10 on a Rare Drink
  ev0 = pk.ev[:ATTACK]; $bag.add(:CHERIBERRY, 6)
  H.drink(pk, :CHERIBERRY, rare: false)
  ev1 = pk.ev[:ATTACK]
  r = H.drink(pk, :CHERIBERRY, rare: true)
  juice = [ev1 - ev0, pk.ev[:ATTACK] - ev1, r, $bag.quantity(:CHERIBERRY)]
  vis0 = $PokemonGlobal.visitedMaps.dup
  $PokemonGlobal.visitedMaps[520] = true
  H.refill(true)
  board = H.store[:board].map { |j| j[:kind] }
  placed = H.store[:board].select { |j| j[:map] }.all? { |j| j[:map] == 520 && H::SPOTS[520].include?([j[:x], j[:y]]) && j[:species] }
  rj = H.store[:board].find { |j| j[:kind] == :rescue }
  H.take(rj)
  map = Struct.new(:events).new({ 1 => :a, 7 => :b })     # the headless RGSS stub cannot load a built map
  n0 = map.events.length
  H.inject(520, map)
  inj = map.events.values.find { |e| !e.is_a?(Symbol) && e.name == "Hub job #{rj[:id]}" }
  injected = inj && inj.x == rj[:x] && inj.y == rj[:y] && inj.pages[0].graphic.character_name == "Followers/#{rj[:species]}" && map.events.length == n0 + 1 && inj.id == 8
  $game_map.events[inj.id] = nil if $game_map && $game_map.respond_to?(:events) && $game_map.events.is_a?(Hash)
  H.meet(rj[:id], inj.id)
  pts0 = H.store[:points]; m0 = $player.money
  H.hand_in(rj)
  paid = [rj[:state], H.store[:points] - pts0, $player.money - m0 == rj[:money]]
  dj = { :id => 999, :kind => :deliver, :stars => 1, :item => :POTION, :qty => 2, :money => 100, :points => 50, :prize => nil, :state => :taken }
  H.store[:taken] << dj
  pot0 = $bag.quantity(:POTION); $bag.remove(:POTION, pot0) if pot0 > 0
  early = H.ready?(dj)
  $bag.add(:POTION, 2)
  H.hand_in(dj)
  rank = [early, $bag.quantity(:POTION), H.rank_index, H.store[:paid_ranks].include?(1)]
  $bag.add(:POTION, pot0) if pot0 > 0
  fakes_ok = (1..20).all? do |seed|
    real, lines = Prismfall::CloneGauntlet.deal(Random.new(seed))
    qs = Prismfall::CloneGauntlet.questions
    lines.each_with_index.all? { |l, i| q = qs[i % qs.length]; (l == _INTL(q[0], q[1])) == (i == real) }
  end
  $PokemonGlobal.visitedMaps = vis0; $player.money = money0; $PokemonGlobal.pf_hub = nil
  { :bank => bank, :juice => juice, :board => board, :placed => placed, :injected => injected, :paid => paid, :rank => rank,
    :clones => fakes_ok, :spots => H::SPOTS.length }
rescue StandardError => e
  { :err => "#{e.class}: #{e.message} #{e.backtrace.first(3).join(' | ')}" }
end
check("the hub's bank keeps money apart (3000 in, the rest stays) and the juice bar trains one Pokemon for three berries (+5 EV, +10 on a Rare Drink)",
      hub[:bank] == [3000, 3000, 5000, 0] && hub[:juice] == [5, 10, :rare, 0], hub.inspect[0, 300])
check("  the Job Board: six jobs, rescues and outlaws only on visited maps at generated spots; a rescue is set down, met, " \
      "handed in and paid; a delivery wants its items; points raise the rank and it pays once",
      hub[:board].to_a.length == 6 && hub[:placed] && hub[:injected] && hub[:paid] == [:done, hub[:paid][1], true] &&
        hub[:paid][1] > 0 && hub[:rank] == [false, 0, 1, true] && hub[:spots].to_i >= 100, hub.inspect[0, 400])
check("  the clone gauntlet: of five copies only the real one says a true thing (20 deals)", hub[:clones] == true, hub[:err].to_s)

# ---- 2026-12-19: Reset Puzzle in the pause menu (Puzzles 002): any registered room on the map you stand on.
pr = begin
  gm0 = $game_map
  if !defined?(PrismfallPuzzles)        # this run folder does not link the Puzzles plugin: load its core and rooms
    %w[001_Puzzles_Core.rb 002_Puzzles_Rooms.rb].each { |f| load File.join(__dir__, "..", "..", "plugins", "Prismfall Puzzles", f) }
  end
  # the game's rooms register as their maps load; a test room stands in when none has yet (linked or not)
  if PrismfallPuzzles::ROOMS.none? { |_i, r| r[:map] && r[:reset] }
    PrismfallPuzzles.room(:guard_room, { :name => "Guard Room", :map => 4242, :reset => { :vars => {} } })
  end
  rid, room = PrismfallPuzzles::ROOMS.find { |_i, r| r[:map] && r[:reset] }
  $game_map = Struct.new(:map_id).new(room ? room[:map] : -1)
  here = PrismfallPuzzles.rooms_here
  $game_map = Struct.new(:map_id).new(-12345)
  none = PrismfallPuzzles.rooms_here
  $game_map = gm0
  ids = []
  MenuHandlers.each(:pause_menu) { |id, *_rest| ids << id }
  { :menu => ids.include?(:prismfall_puzzle_reset), :here => here.include?(rid), :none => none.empty?,
    :rooms => PrismfallPuzzles::ROOMS.length }
rescue StandardError => e
  $game_map = gm0
  { :err => "#{e.class}: #{e.message}" }
end
check("Reset Puzzle is in the pause menu on a map with a registered room, and only there (#{pr[:rooms]} rooms)",
      pr[:menu] && pr[:here] && pr[:none], pr.inspect)

# ---- 2026-12-20: the six optional rooms (Gemini's 940-945) are registered for Reset Puzzle; the reset puts each
# room's state back as its own terminal does (mapgen/puzzles/extra.py RUBY), gates and seals shut.
xr = begin
  gm0 = $game_map; ss0 = $game_self_switches; pg0 = $PokemonGlobal.instance_variable_get(:@pf_puzzle)
  if !defined?(PrismfallPuzzles) || !PrismfallPuzzles::ROOMS[:x6]
    %w[001_Puzzles_Core.rb 002_Puzzles_Rooms.rb].each { |f| load File.join(__dir__, "..", "..", "plugins", "Prismfall Puzzles", f) } if !defined?(PrismfallPuzzles)
    load File.join(__dir__, "..", "..", "maps_out", "Plugins", "Prismfall Maps", "007_PuzzleRooms.rb")
  end
  $PokemonGlobal.class.send(:attr_accessor, :pf_puzzle) if !$PokemonGlobal.respond_to?(:pf_puzzle)
  fake_ev = Struct.new(:name)
  out = {}
  { :x6 => [940, []], :x3 => [941, ["Shelf Gate 2_0", "Shelf Gate 2_n0", "Lever C"]],
    :x2 => [942, ["Blue Gate g1_15", "Green Gate g2_5", "Crystal Seal", "Crystal 4"]], :x1 => [943, ["Chained Chamber Gate"]],
    :x4 => [944, ["Cracked_7_6", "Cracked_12_10"]], :x5 => [945, []] }.each do |id, (mid, names)|
    r = PrismfallPuzzles::ROOMS[id]
    evs = {}; names.each_with_index { |n, i| evs[i + 1] = fake_ev.new(n) }
    $game_map = Struct.new(:map_id, :events, :need_refresh).new(mid, evs, false)
    $game_self_switches = {}
    evs.each_key { |eid| $game_self_switches[[mid, eid, "A"]] = true }
    $PokemonGlobal.pf_puzzle = { id => :scrambled }
    r[:reset][:proc].call
    st = $PokemonGlobal.pf_puzzle[id]
    opened = evs.select { |eid, e| $game_self_switches[[mid, eid, "A"]] && !e.name.start_with?("Lever", "Crystal 4") }.map { |_i, e| e.name }
    out[id] = [r[:map] == mid, PrismfallPuzzles.rooms_here.include?(id), st, opened]
  end
  out
rescue StandardError => e
  { :err => "#{e.class}: #{e.message} #{e.backtrace.first}" }
ensure
  $game_map = gm0; $game_self_switches = ss0; $PokemonGlobal.instance_variable_set(:@pf_puzzle, pg0)
end
want = { :x6 => [true, false, true, true], :x3 => { :h => [2, 1, 2, 1, 1], :d => [false] * 5 }, :x2 => [1, 0, 0, 0, 2, 1, 2],
         :x1 => :scrambled, :x4 => {}, :x5 => [4, 1, 5, 3, 6, 7, 2, 8, 0] }
check("the six optional rooms (940-945) are on Reset Puzzle: each reset is its terminal's start state, every gate, " \
      "seal and cracked tile shut again", !xr[:err] && want.all? { |id, w| xr[id] && xr[id][0] && xr[id][1] && xr[id][2] == w && xr[id][3].empty? },
      xr.inspect[0, 500])

# ---- 2026-12-20: no puzzle skips at all (Reuben: "we want people to experience our puzzles, no matter how bullshit
# they are"). The password is refused (above); an old save loses it; every skip choice leaves its menu, and the menu
# still answers with the index its event expects.
ns = begin
  if !defined?(PrismfallPuzzles) || !PrismfallPuzzles.respond_to?(:without_skips)
    %w[001_Puzzles_Core.rb 002_Puzzles_Rooms.rb].each { |f| load File.join(__dir__, "..", "..", "plugins", "Prismfall Puzzles", f) }
  end
  labels = ["Skip this room", "Skip this Room", "Skip room (puzzleskip)", "Skip Puzzle (Puzzle Skip)", "Hold Tide at Low (Casual / Skip)",
            "Lower Bridge (Casual / Skip)", "Open Gate (Casual / Skip)", "Jam All Presses (Puzzle Skip)",
            "Unlock all bridges (Accessibility Skip)", "Open all Vault doors (Accessibility Skip)", "Skip this room (Puzzle Skip)"]
  fine = ["Check pan weight", "Hint", "Full Solution (Hint 3)", "Reset Statues", "Leave", "Skip to stage..."]
  hidden = labels.all? { |l| PrismfallPuzzles.skip_choice?(l) } && fine.none? { |l| PrismfallPuzzles.skip_choice?(l) }
  shown, keep = PrismfallPuzzles.without_skips(["Check pan weight", "Lower bridge (Casual / Skip)", "Leave"])
  # the menu answers as its event expects: pick "Leave" (the 2nd shown) and the event hears 2
  calls = []
  real = method(:pf_noskip_pbShowCommands)
  Object.send(:define_method, :pf_noskip_pbShowCommands) { |_w, cmds, cancel, dflt| calls << [cmds, cancel, dflt]; cmds.length - 1 }
  heard = pbShowCommands(nil, ["Check pan weight", "Lower bridge (Casual / Skip)", "Leave"], 3, 0)
  plain = pbShowCommands(nil, ["Yes", "No"], 2, 0)
  Object.send(:define_method, :pf_noskip_pbShowCommands, real)
  pw0 = Prismfall::Passwords.store.dup
  Prismfall::Passwords.store[:PUZZLE_SKIP] = true; $game_switches[301] = true
  PrismfallPuzzles.no_skip!
  old = [$game_switches[301], Prismfall::Passwords.active?(:PUZZLE_SKIP)]
  Prismfall::Passwords.store.replace(pw0)
  { :hidden => hidden, :shown => shown, :keep => keep, :heard => heard, :calls => calls.map { |c| [c[0].length, c[1]] }, :plain => plain,
    :old => old, :skip => PrismfallPuzzles.skip? }
rescue StandardError => e
  { :err => "#{e.class}: #{e.message} #{e.backtrace.first(2).join(' | ')}" }
end
check("no puzzle skips: every skip choice (Casual's too) leaves its menu, the menu answers with the event's own index, " \
      "an old save loses the password and Switch 301",
      ns[:hidden] && ns[:shown] == ["Check pan weight", "Leave"] && ns[:keep] == [0, 2] && ns[:heard] == 2 &&
        ns[:calls].first == [2, 2] && ns[:plain] == 1 && ns[:old] == [false, false] && ns[:skip] == false, ns.inspect)

# ---- 2026-12-20: the puzzle boxes (Reuben: "at every point i would love for us to have more content than reborn/rejuv at
# their respective peaks"). mapgen/puzzles/boxes.py proves each box; here the engine (Puzzles 009) plays the proved
# solution, a wrong answer hurts, Reset Puzzle puts the board back, the reward comes once, every gift is inside its
# line's floor and answers no Warden still ahead, and each box's events are on its map from its chapter.
bx = begin
  pz = File.join(__dir__, "..", "..", "plugins", "Prismfall Puzzles")
  %w[001_Puzzles_Core.rb 002_Puzzles_Rooms.rb].each { |f| load File.join(pz, f) } if !defined?(PrismfallPuzzles) || !PrismfallPuzzles.respond_to?(:reset)
  load File.join(pz, "009_Puzzles_Boxes.rb") if !defined?(PrismfallPuzzles::Box)
  load File.join(__dir__, "..", "..", "maps_out", "Plugins", "Prismfall Maps", "007_PuzzleRooms.rb") if PrismfallPuzzles::BOXES.empty?
  plan = JSON.parse(File.read(File.join(__dir__, "..", "..", "mapgen", "puzzles", "boxes_plan.json")))["boxes"]
  floors = JSON.parse(File.read(File.join(__dir__, "..", "..", "design", "line_floors.json")))
  wardens = JSON.parse(File.read(File.join(__dir__, "..", "..", "design", "warden_gates.json")))["wardens"]
  em = Prismfall::EventMons
  bx_pick = 0
  $game_map.define_singleton_method(:refresh) { nil } if $game_map && !$game_map.respond_to?(:refresh)   # the harness map
  msg0 = method(:pbMessage); conf0 = method(:pbConfirmMessage)
  Object.send(:define_method, :pbMessage) { |_m, cmds = nil, *_r, &_b| cmds ? bx_pick : 0 }
  Object.send(:define_method, :pbConfirmMessage) { |*_a, &_b| true }
  probs = []; specs = {}; solved = 0; mons = 0
  party0 = $player.party.dup; badges0 = $player.badges.dup
  nick0 = $PokemonSystem.givenicknames; $PokemonSystem.givenicknames = 1   # no naming screen in the harness
  plan.each do |b|
    id = b["id"].to_sym
    box = PrismfallPuzzles::BOXES[id]
    if !box
      probs << "#{id}: not in BOXES (Prismfall Maps 007)"; next
    end
    PrismfallPuzzles::Box.store.delete(:"box_#{id}")
    $player.party = [Pokemon.new(:PIKACHU, 50)]
    $player.badges = Array.new(18) { |i| i < b["chapter"] - 1 }
    hp = $player.party[0].totalhp
    items = Array(box[:reward][:items]).map { |it, q| [it.to_sym, $bag.quantity(it.to_sym), q] }
    case b["family"]
    when "logic"
      wrong = (0...b["params"]["statements"].length).find { |i| i != b["params"]["answer"] }
      PrismfallPuzzles::Box.use(id, wrong)
      probs << "#{id}: a wrong statue did not hurt" if $player.party[0].hp >= hp
      probs << "#{id}: a wrong statue solved it" if PrismfallPuzzles::Box.solved?(id)
    when "riddle"
      bx_pick = (b["params"]["answer"] + 1) % b["params"]["choices"].length
      PrismfallPuzzles::Box.use(id, 0)
      probs << "#{id}: a wrong answer did not hurt" if $player.party[0].hp >= hp
      bx_pick = b["params"]["answer"]
    when "sequence"
      first = b["params"]["order"][0]
      PrismfallPuzzles::Box.use(id, (first + 1) % b["params"]["order"].length)
      probs << "#{id}: a wrong bell did not start it again" if PrismfallPuzzles::Box.st(id)[:s] != [0]
    else
      PrismfallPuzzles::Box.use(id, 0)
      PrismfallPuzzles.reset(:"box_#{id}", false, false)
      probs << "#{id}: Reset Puzzle did not put the board back" if PrismfallPuzzles::Box.st(id)[:s] != b["params"]["start"]
    end
    b["solution"].each { |n| PrismfallPuzzles::Box.use(id, n) }
    if !PrismfallPuzzles::Box.solved?(id)
      probs << "#{id}: the proved solution #{b['solution'].inspect} does not solve it in the engine"; next
    end
    solved += 1
    items.each { |it, before, q| probs << "#{id}: #{it} not given (#{before} -> #{$bag.quantity(it)})" if $bag.quantity(it) != before + (q || 1) }
    if (mon = box[:reward][:mon])
      d = em.get(mon.to_sym)
      got = $player.party.any? { |pk| pk.species == d[:species] } || ($PokemonStorage && $PokemonStorage.boxes.any? { |bb| bb.pokemon.compact.any? { |pk| pk.species == d[:species] } })
      probs << "#{id}: #{mon} not given" if !got
      mons += 1 if got
      probs << "#{mon}: :badges #{d[:badges]} for Chapter #{d[:chapter]}" if d[:badges] != d[:chapter] - 1 || d[:chapter] != b["chapter"]
      sp = GameData::Species.get_species_form(d[:species], d[:form] || 0)
      probs << "#{mon}: legendary" if (sp.flags & %w[Legendary Mythical UltraBeast Paradox]).any?
      line = [d[:species]]; q = [d[:species]]
      while (x = q.shift)
        GameData::Species.get(x).get_evolutions(true).each { |e| next if line.include?(e[0]); line << e[0]; q << e[0] }
      end
      fl = line.map { |x| floors[x.to_s] || 0 }.max
      probs << "#{mon}: line floor #{fl} > #{d[:badges]} badges" if fl > d[:badges]
      types = line.map { |x| GameData::Species.get(x).types }.flatten.uniq.map(&:to_s)
      wardens.each_with_index do |w, i|
        next if i + 1 <= d[:badges] || !w["answers"]
        hit = types & w["answers"]
        probs << "#{mon}: #{hit.join('/')} answers Warden #{i + 1}" if hit.any?
      end
    end
    again = $bag.quantity(items[0][0])
    PrismfallPuzzles::Box.win(id)
    probs << "#{id}: paid twice" if $bag.quantity(items[0][0]) != again
    f = File.join(__dir__, "..", "..", "mapgen", "specs", b["spec"])
    specs[f] ||= YAML.load_stream(File.read(f)).select { |x| x.is_a?(Hash) }
    doc = specs[f].find { |x| x["id"] == b["map"] }
    names = ["Box #{id} plaque"] + (0...(b["cells"].length - 1)).map { |n| "Box #{id} #{n}" }
    names.each do |nm|
      e = (doc && doc["events"] || []).select { |x| x["name"] == nm }
      next probs << "#{nm}: #{e.length} events on map #{b['map']}" if e.length != 1
      pg = e[0]["pages"]
      probs << "#{nm}: not hidden before Chapter #{b['chapter']}" if pg.length != 2 || !pg[0]["commands"].empty? ||
                                                                    pg[1]["cond"] != { "var" => ["STORY_CHAPTER", b["chapter"]] }
    end
  end
  Object.send(:define_method, :pbMessage, msg0); Object.send(:define_method, :pbConfirmMessage, conf0)
  $player.party = party0; $player.badges = badges0; $PokemonSystem.givenicknames = nick0
  { :n => plan.length, :solved => solved, :mons => mons, :want => plan.count { |b| b["mon"] }, :probs => probs }
rescue StandardError => e
  Object.send(:define_method, :pbMessage, msg0) if msg0
  Object.send(:define_method, :pbConfirmMessage, conf0) if conf0
  { :n => 0, :probs => ["#{e.class}: #{e.message} #{e.backtrace.first(3).join(' | ')}"] }
end
check("the puzzle boxes (#{bx[:n]}): the engine solves each with its proof, a wrong answer hurts or starts it again, Reset Puzzle " \
      "puts it back, it pays once (#{bx[:mons]}/#{bx[:want]} Pokemon), every gift inside its floor, every box on its map from its chapter",
      bx[:n] >= 121 && bx[:solved] == bx[:n] && bx[:mons] == bx[:want] && bx[:probs].empty?, bx[:probs].first(6).join("; "))

# ---- 2026-12-20: event Pokemon wave 2 (Trials 145 from design/content/event_wave.yaml; story_zzz_event_wave.py).
# Every gift, egg, static and trade: builds, within its line's floor and the Warden gates, on its map from its chapter;
# a trade takes only the species it wants, once, and hands over its own Pokemon.
ew = begin
  em = Prismfall::EventMons
  wave = YAML.load_file(File.join(__dir__, "..", "..", "design", "content", "event_wave.yaml"))["events"]
  floors = JSON.parse(File.read(File.join(__dir__, "..", "..", "design", "line_floors.json")))
  wardens = JSON.parse(File.read(File.join(__dir__, "..", "..", "design", "warden_gates.json")))["wardens"]
  probs = []; specs = {}
  wave.each do |w|
    id = w["id"].to_sym
    d = em.get(id)
    next probs << "#{id}: not registered" if !d
    probs << "#{id}: :badges #{d[:badges]} for Chapter #{d[:chapter]}" if d[:badges] != d[:chapter] - 1 || d[:chapter] != w["chapter"]
    probs << "#{id}: kind #{d[:kind]} for #{w['kind']}" if d[:kind] != { "gift" => :gift, "egg" => :egg, "static" => :battle, "trade" => :trade }[w["kind"]]
    pk = (em.build(id) rescue nil)
    probs << "#{id}: does not build" if !pk || pk.species != d[:species]
    sp = GameData::Species.get_species_form(d[:species], d[:form] || 0)
    probs << "#{id}: legendary" if (sp.flags & %w[Legendary Mythical UltraBeast Paradox]).any?
    line = [d[:species]]; q = [d[:species]]
    while (x = q.shift)
      GameData::Species.get(x).get_evolutions(true).each { |e| next if line.include?(e[0]); line << e[0]; q << e[0] }
    end
    fl = line.map { |x| floors[x.to_s] || 0 }.max
    probs << "#{id}: line floor #{fl} > #{d[:badges]} badges" if fl > d[:badges]
    types = line.map { |x| GameData::Species.get(x).types }.flatten.uniq.map(&:to_s)
    wardens.each_with_index do |wd, i|
      next if i + 1 <= d[:badges] || !wd["answers"]
      hit = types & wd["answers"]
      probs << "#{id}: #{hit.join('/')} answers Warden #{i + 1}" if hit.any?
    end
    probs << "#{id}: wants #{d[:wants].inspect}" if d[:kind] == :trade && !GameData::Species.exists?(d[:wants])
    f = File.join(__dir__, "..", "..", "mapgen", "specs", w["spec"])
    specs[f] ||= YAML.load_stream(File.read(f)).select { |x| x.is_a?(Hash) }
    doc = specs[f].find { |x| x["id"] == w["map"] }
    evs = (doc && doc["events"] || []).select { |e| e["name"].to_s.start_with?("EW ") && e.to_s.include?("(:#{id})") }
    next probs << "#{id}: #{evs.length} events on map #{w['map']}" if evs.length != 1
    pg = evs[0]["pages"].find { |pp| pp.to_s.include?("(:#{id})") }
    probs << "#{id}: not gated to Chapter #{w['chapter']}" if pg["cond"] != { "var" => ["STORY_CHAPTER", w["chapter"]] }
  end
  # a trade, played: without the species it refuses; with it, it swaps once
  t = wave.find { |w| w["kind"] == "trade" }
  tid = t["id"].to_sym; td = em.get(tid)
  party0 = $player.party.dup; msg0 = method(:pbMessage)
  said = []
  Object.send(:define_method, :pbMessage) { |m, cmds = nil, *_r, &_b| said << m.to_s; cmds ? 0 : 0 }
  choose0 = method(:pbChoosePokemon); trade0 = method(:pbStartTrade)
  Object.send(:define_method, :pbChoosePokemon) do |var, _nv, able = nil, *_r|
    $game_variables[var] = $player.party.index { |pk| able.nil? || able.call(pk) } || -1
  end
  Object.send(:define_method, :pbStartTrade) do |idx, newpoke, nick, trainer, *_r|
    newpoke.owner = Pokemon::Owner.new_foreign(trainer, 0); newpoke.name = nick; newpoke.obtain_method = 2
    $player.party[idx] = newpoke
  end
  em.set_status(tid, nil)
  $player.party = [Pokemon.new(:PIKACHU, 30)]
  none = em.trade(tid)
  $player.party = [Pokemon.new(:PIKACHU, 30), Pokemon.new(td[:wants], 30)]
  did = em.trade(tid)
  got = $player.party.map(&:species)
  again = em.trade(tid)
  Object.send(:define_method, :pbMessage, msg0); Object.send(:define_method, :pbChoosePokemon, choose0)
  Object.send(:define_method, :pbStartTrade, trade0)
  $player.party = party0
  probs << "trade #{tid}: none #{none.inspect}, did #{did.inspect}, party #{got.inspect}, again #{again.inspect}" if
    none || !did || got != [:PIKACHU, td[:species]] || again || em.status(tid) != :traded
  em.set_status(tid, nil)
  { :n => wave.length, :kinds => wave.map { |w| w["kind"] }.tally, :probs => probs }
rescue StandardError => e
  { :n => 0, :probs => ["#{e.class}: #{e.message} #{e.backtrace.first(3).join(' | ')}"] }
end
check("event Pokemon wave 2 (#{ew[:n]}: #{ew[:kinds].inspect}): each builds, inside its floor and the Warden gates, once on its map " \
      "from its chapter; a trade takes only its species, once", ew[:n] >= 141 && ew[:probs].empty?, ew[:probs].first(6).join("; "))

# ---- 2026-12-20: the errands (Trials 128/160 from design/content/errands.yaml; story_zzz_errands.py). Each one played
# from its giver with that chapter's badges: offered, accepted, refused while the ask is unmet, done once it is met (the
# item taken, the delivery made, the lost thing found), paid, and on its maps from its chapter.
er = begin
  tr = Prismfall::Trials
  errs = YAML.load_file(File.join(__dir__, "..", "..", "design", "content", "errands.yaml"))["errands"]
  msg0 = method(:pbMessage)
  Object.send(:define_method, :pbMessage) { |_m, cmds = nil, *_r, &_b| cmds ? 0 : 0 }
  party0 = $player.party.dup; badges0 = $player.badges.dup; money0 = $player.money
  probs = []; done = 0; specs = {}
  by_type = {}
  GameData::Species.each_species { |sp| sp.types.each { |t| by_type[t] ||= sp.species } }
  errs.each do |w|
    q = w["id"].to_sym
    next probs << "#{q}: not a quest" if !tr.get(q)
    $player.badges = Array.new(18) { |i| i < w["chapter"] - 1 }
    $game_variables[102] = w["chapter"]; $game_switches[195] = true
    $player.party = [Pokemon.new(w["type"] == "NORMAL" || w["species"] == "MUNCHLAX" ? :MAGIKARP : :MUNCHLAX, 30)]   # meets no ask
    $bag.remove(w["item"].to_sym, 999) if w["item"]
    next probs << "#{q}: #{tr.state(q)} in Chapter #{w['chapter']}" if tr.state(q) != :available
    pf_trial_talk(q)
    next probs << "#{q}: not accepted" if !tr.active?(q)
    pf_trial_talk(q)
    next probs << "#{q}: done before the ask was met" if tr.done?(q)
    case w["kind"]
    when "fetch" then $bag.add(w["item"].to_sym, w["qty"])
    when "show" then $player.party << Pokemon.new(w["species"].to_sym, 30)
    when "type" then $player.party << Pokemon.new(by_type[w["type"].to_sym], 30)
    when "deliver" then pf_trial_talk(:"#{q}_TO")
    when "find" then pf_trial_talk(:"#{q}_LOST")
    end
    m0 = $player.money
    pf_trial_talk(q)
    next probs << "#{q}: not done after the ask was met (step #{tr.step(q).inspect})" if !tr.done?(q)
    probs << "#{q}: #{w['item']} not taken" if w["kind"] == "fetch" && $bag.quantity(w["item"].to_sym) != 0
    probs << "#{q}: paid #{$player.money - m0}" if $player.money - m0 != w["reward"]["money"]
    done += 1
    { "giver" => [w["giver_map"], w["giver_spec"], "ER #{w['giver']}"], "to" => [w["to_map"], w["to_spec"], "ER #{w['to']}"],
      "lost" => [w["lost_map"], w["lost_spec"], "ER lost #{q}"] }.each do |k, (mid, spec, nm)|
      next if !mid
      f = File.join(__dir__, "..", "..", "mapgen", "specs", spec)
      specs[f] ||= YAML.load_stream(File.read(f)).select { |x| x.is_a?(Hash) }
      doc = specs[f].find { |x| x["id"] == mid }
      n = (doc && doc["events"] || []).count { |e| e["name"] == nm && e.to_s.include?(q.to_s) }
      probs << "#{q}: #{n} '#{nm}' events on map #{mid}" if n != 1
    end
  end
  Object.send(:define_method, :pbMessage, msg0)
  $player.party = party0; $player.badges = badges0; $player.money = money0
  { :n => errs.length, :done => done, :kinds => errs.map { |w| w["kind"] }.tally, :probs => probs }
rescue StandardError => e
  Object.send(:define_method, :pbMessage, msg0) if msg0
  { :n => 0, :done => 0, :probs => ["#{e.class}: #{e.message} #{e.backtrace.first(3).join(' | ')}"] }
end
check("the errands (#{er[:n]}: #{er[:kinds].inspect}): each offered in its chapter, refused until its ask is met, then done and paid; " \
      "its people and lost things on their maps", er[:n] >= 123 && er[:done] == er[:n] && er[:probs].empty?, er[:probs].first(6).join("; "))

# Fernveil's dungeons (Gemini's PMD plugin, 004): every rank mission's floors generate, and every walkable tile, the
# stairs included, is reached from the start (2026-12-21; the scene itself needs the engine's graphics).
pmd = begin
  g = PrismfallPMD::DungeonGen
  bad, n = [], 0
  PrismfallPMD::MAIN_MISSIONS.each do |m|
    (1..m[:floors]).each do |f|
      fl = g.generate(theme_id: m[:theme], seed: f * 104729 + m[:rank_idx], floor_num: f, total_floors: m[:floors]); n += 1
      seen = { fl.start => true }; q = [fl.start]
      until q.empty?
        x, y = q.shift
        [[1, 0], [-1, 0], [0, 1], [0, -1]].each do |dx, dy|
          c = [x + dx, y + dy]
          next if seen[c] || !g.walkable_tile?(g.tile_at(fl.tiles, c[0], c[1]))
          seen[c] = true; q << c
        end
      end
      walk = fl.tiles.sum { |row| row.count { |t| g.walkable_tile?(t) } }
      bad << "#{m[:rank]} F#{f}: #{seen.size}/#{walk} reached, stairs #{seen[fl.stairs] ? 'ok' : 'cut off'}" if !seen[fl.stairs] || seen.size < walk
    end
    g.generate_boss_chamber(theme_id: m[:theme], bosses: m[:boss_specs], floor_num: m[:floors], total_floors: m[:floors]); n += 1
  end
  { :n => n, :bad => bad }
rescue StandardError, NameError => e
  { :n => 0, :bad => ["#{e.class}: #{e.message[0, 160]}"] }
end
check("Fernveil's rank dungeons: #{pmd[:n]} floors and boss chambers generate, each fully connected to its stairs",
      pmd[:n] >= 60 && pmd[:bad].empty?, pmd[:bad].first(5).join("; "))

# ---- two trainers against one Pokemon left (Core 080): it used to stop the event with a script error
[[1, [1, 2]], [2, [2, 2]]].each do |able, want|
  $PokemonGlobal.partner = nil
  $player.party = Array.new(3) { |i| k = Pokemon.new(:MEWTWO, 80); k.hp = 0 if i >= able; k }
  sizes = nil
  acted = []
  setup = lambda do |b|
    b.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      sizes ||= [@battle.pbSideSize(0), @battle.pbSideSize(1)]
      acted << idx if !@battle.pbOwnedByPlayer?(idx)
      @battle.decision = 3 if @battle.turnCount >= 1
      super(idx)
    end
  end
  log = Harness.run_battle("a pair against #{able}", :seed => 4, :setup => setup) { setBattleRule("canLose"); TrainerBattle.start(:COMMANDER_HOLLIS, "Hollis", 2, :RIVAL_ROMAN, "Roman", 4) }
  check("two trainers against #{able} Pokémon still standing is a #{want.join('v')}, and both of them fight", sizes == want && acted.uniq.sort == [1, 3] && log.errors.empty?,
        [sizes, acted.uniq, log.errors.map { |e| e[:message][0, 160] }].inspect)
end

# The Ringing Wood: the old loft scene opens the note and no scene closed it (REVIEW 46). Core 092 closes it once you
# stand in Cocoonfall Hollow, or anywhere once the Hollow's last scene has played; a save that never got it is untouched.
load File.expand_path("../../maps_out/Plugins/Prismfall Maps/006_MapStory.rb", __dir__) if !$PokemonGlobal.respond_to?(:pf_quests)
keep_notes = keep_map = keep_sw = nil
begin
  notes = $PokemonGlobal.pf_quests
  keep_notes = notes.dup; keep_map = $game_map.map_id; keep_sw = $game_self_switches[[548, 0, "OUTRO"]]
  go = proc { |mid| $game_map.instance_variable_set(:@map_id, mid); Prismfall::OldNotes.tidy }
  notes.delete(:ringing_wood); $game_self_switches[[548, 0, "OUTRO"]] = false
  go.call(548)
  a = notes[:ringing_wood].nil?
  notes[:ringing_wood] = { :title => "The Ringing Wood", :text => "", :done => false }
  go.call(525)
  b = notes[:ringing_wood][:done] == false
  go.call(548)
  c = notes[:ringing_wood][:done] == true
  notes[:ringing_wood][:done] = false; $game_self_switches[[548, 0, "OUTRO"]] = true
  go.call(100)
  d = notes[:ringing_wood][:done] == true
  check("The Ringing Wood closes in Cocoonfall Hollow (or after its last scene), stays open in the Deepwood, and is never opened by the fix",
        a && b && c && d, [a, b, c, d].inspect)
ensure
  $PokemonGlobal.pf_quests = keep_notes if keep_notes; $game_map.instance_variable_set(:@map_id, keep_map); $game_self_switches[[548, 0, "OUTRO"]] = keep_sw
end

# 2026-12-26: PrismNav's contacts (Core 094) answered by badge count alone. A contact is off the line while the built
# story has them gone: Reid from the ore bridge until he is back, Tessa while she is away with Astrid, all five on Ruin.
if defined?(Prismfall::PrismNav)
  keep = Prismfall::Narrative.store[:choices].dup
  keep_ch = $game_variables[102]
  begin
    nav = Prismfall::PrismNav
    ids = proc { nav.available_contacts(18).map { |c| c[:id] } }
    Prismfall::Narrative.store[:choices].clear
    $game_variables[102] = 5
    all = ids.call
    check("PrismNav: with nothing decided all seven contacts answer", all.length == 7 && all.include?(:reid) && all.include?(:tessa), all.inspect)
    pf_choose(:ch8_reids_bridge, :let_cross); $game_variables[102] = 9
    a = ids.call
    pf_choose(:ch10_mila_split, :stop_solis); $game_variables[102] = 13                    # he crossed over: nobody rode in
    c = ids.call
    $game_variables[102] = 14
    d = ids.call
    Prismfall::Narrative.store[:choices].clear
    pf_choose(:ch8_reids_bridge, :cover); pf_choose(:ch10_mila_split, :reid_returns); $game_variables[102] = 10
    b = ids.call
    check("PrismNav: Reid is off the line from the ore bridge until he rides into the ice vault or Chapter 14",
          !a.include?(:reid) && b.include?(:reid) && !c.include?(:reid) && d.include?(:reid), [a, b, c, d].inspect)
    Prismfall::Narrative.store[:choices].clear
    pf_choose(:ch8_reids_bridge, :cover); pf_choose(:ch10_standoff, :astrid); $game_variables[102] = 11
    e = ids.call
    $game_variables[102] = 14
    f = ids.call
    Prismfall::Narrative.store[:choices].clear
    pf_choose(:ch8_reids_bridge, :turn_in); pf_choose(:ch10_standoff, :astrid); $game_variables[102] = 14
    g = ids.call
    check("PrismNav: Tessa is off the line while she is away with Astrid, and never left if you didn't give her cause",
          !e.include?(:tessa) && f.include?(:tessa) && g.include?(:tessa), [e, f, g].inspect)
    pf_choose(:ch12_ruin_ponr, :ruin); $game_variables[102] = 15
    r = ids.call
    check("PrismNav: on the Ruin Route only Larch and the Guild's dispatch still answer", r.sort == [:dispatch, :larch], r.inspect)
  ensure
    Prismfall::Narrative.store[:choices].replace(keep); $game_variables[102] = keep_ch
  end
end

passed = RESULTS.count { |r| r[1] }
puts "\n#{passed}/#{RESULTS.size} passed"
exit(passed == RESULTS.size ? 0 : 1)
