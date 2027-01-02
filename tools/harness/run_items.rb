#===============================================================================
# Prismfall - item rules (Claude, 2026-12-22)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_items.rb
#
#   tms        every TM is reusable (Core 067): a TM, not a TR, important (kept when used, no count, can't be held),
#              still teaching its move; the kit the win-rate test reads says so too
#   field help (Core 068) every field skill has a guild, a licence the game hands out and a working Pokémon; with the
#              licence and the badge that Pokémon answers the field routines (never in the party); without either,
#              nobody does; a party Pokémon that knows the move goes first; Fly from the Town Map; the "At once"
#              option answers the routine's own question; the hire services are there
#   party      (Core 069) Remember moves (only with something to remember), Nickname (only your own), Strengths
#   hyper     (Core 069) Bottle Cap / Gold Bottle Cap from Lv 50: one IV or all to 31 (ivMaxed)
#   quick save (Core 069) Q on a still map saves at once; not where the pause menu would refuse
#   water      (Core 068) with Field help at At once, walking into surfable water starts surfing
#   speed      (Core 070) the game's clock runs x2/x3/x4 only while on, never backwards; play time, a timed choice and
#              a locked scene keep real time; Off means the key does nothing
#===============================================================================
load File.join(__dir__, "boot.rb")
Harness.new_game_state
$prismfall = Prismfall::SaveState.new if !$prismfall
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok, detail]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

#--- TMs ------------------------------------------------------------------------------------------------------------
tms = []
GameData::Item.each { |it| tms << it if it.id.to_s =~ /\ATM\d+\z/ }
bad = tms.reject { |it| it.is_TM? && !it.is_TR? && it.is_important? && !it.consumed_after_use? && !it.can_hold? && it.move }
check("every TM (#{tms.size}) is reusable: a TM, not a TR, kept when used, no count, not held, teaching its move",
      tms.size >= 100 && bad.empty?, bad.first(5).map(&:id).inspect)
check("Facade is still TM42, Work Up TM10, U-turn TM89 (the maps hand these out by number)",
      GameData::Item.get(:TM42).move == :FACADE && GameData::Item.get(:TM10).move == :WORKUP &&
      GameData::Item.get(:TM89).move == :UTURN)
# the Bag's rule for an item used from it (Item_Utilities pbUseItem): used up only when consumed_after_use?
$bag.add(:TM42)
it = GameData::Item.get(:TM42)
$bag.remove(:TM42) if it.consumed_after_use?
check("a TM used from the Bag stays in the Bag", $bag.has?(:TM42))
load File.join(HARNESS_DIR, "kit.rb")
c = Kit.tm_copies(18, true)
check("the win-rate kit gives a found TM to every member (#{c.size} TMs by the 18th badge, all reusable)",
      Kit.reusable_tms? && !c.empty? && c.values.all? { |n| n == 99 })

def enum_has(menu, option)
  found = false
  MenuHandlers.each(menu) { |o, _h| found = true if o == option }
  return found
end

#--- field help -------------------------------------------------------------------------------------------------------
FH = Prismfall::FieldHelp
bad = []
FH::PARTNERS.each do |mv, pt|
  bad << "#{mv}: no move" if !GameData::Move.exists?(mv)
  bad << "#{mv}: species #{pt[:species]}" if !GameData::Species.exists?(pt[:species])
  bad << "#{mv}: licence #{pt[:licence]}" if pt[:licence].none? { |it| GameData::Item.exists?(it) && GameData::Item.get(it).move == mv }
  bad << "#{mv}: no badge in FIELD_MOVE_BADGES" if FH.badge_for(mv) < 0
end
check("each field skill (#{FH::PARTNERS.size}) has a real move, a licence that teaches it, a badge and a working Pokemon",
      FH::PARTNERS.size == 9 && bad.empty?, bad.first(4).join(" | "))
# the maps hand the licences out (pbReceiveItem / pfm_item in the built maps: tools/audit/road_kit.rb's sources)
kit = JSON.parse(File.read(Kit::FILE))["sources"] rescue []
given = kit.select { |r| r["kind"] == "tm" }.map { |r| r["id"].to_sym }.uniq
miss = FH::PARTNERS.keys.reject { |mv| given.include?(mv) }
check("the game hands every licence out on its maps (#{FH::PARTNERS.size - miss.size} of #{FH::PARTNERS.size})", miss.empty?, miss.inspect)

def set_badges(n); $player.badges = Array.new(18) { |i| i < n }; end
def fresh_party
  pk = Pokemon.new(:PIKACHU, 30, $player)
  pk.forget_all_moves; pk.learn_move(:THUNDERSHOCK)
  $player.party = [pk]
end
fresh_party
$bag.remove(:HM01, 99) while $bag.has?(:HM01)
set_badges(18)
check("no licence: nobody cuts (no party Pokemon knows Cut)", $player.get_pokemon_with_move(:CUT).nil?)
$bag.add(:HM01)
set_badges(1)
check("the licence without the badge (Cut asks for 2): nobody cuts", $player.get_pokemon_with_move(:CUT).nil?)
set_badges(2)
pk = $player.get_pokemon_with_move(:CUT)
check("the licence and the badge: the Cutters' Scyther, not a party Pokemon, knowing Cut",
      pk && pk.species == :SCYTHER && pk.hasMove?(:CUT) && !$player.party.include?(pk) && FH.partner?(pk) && $player.party.size == 1,
      pk.inspect[0, 80])
check("its name for \"{1} used Cut!\": #{pk&.name}", pk && pk.name.start_with?("The "))
own = Pokemon.new(:SCYTHER, 30, $player); own.forget_all_moves; own.learn_move(:CUT)
$player.party << own
check("a party Pokemon that knows Cut goes first", $player.get_pokemon_with_move(:CUT).equal?(own))
fresh_party
$bag.add(:HM02)
set_badges(7)
fly7 = (pbCheckHiddenMoveBadge(Settings::BADGE_FOR_FLY, false) && !$player.get_pokemon_with_move(:FLY).nil?)
set_badges(8)
fly8 = (pbCheckHiddenMoveBadge(Settings::BADGE_FOR_FLY, false) && !$player.get_pokemon_with_move(:FLY).nil?)
check("Fly from the Town Map: the couriers' licence at 8 badges, not at 7 (pbCanFly?'s own test)", !fly7 && fly8)
$PokemonSystem.pf_field_help = 0
FH.at_once_now = FH.at_once?
ask = FH.at_once_now
$PokemonSystem.pf_field_help = 1
FH.at_once_now = FH.at_once?
check("\"Field help\": Ask leaves the question to the player, At once answers it yes", !ask && pbConfirmMessage("Cut it?"))
FH.at_once_now = false
$PokemonSystem.pf_field_help = 0
check("the field routines are wrapped (Cut, Rock Smash, Strength, Surf, Waterfall, Dive, Rock Climb, Headbutt)",
      %i[pbCut pbRockSmash pbStrength pbSurf pbWaterfall pbDive pbRockClimb pbHeadbutt].all? { |m| Object.private_method_defined?(:"pf_fh_#{m}") })
check("the options menu has Field help, and the guilds' hire services exist",
      enum_has(:options_menu, :pf_field_help) && Object.private_method_defined?(:pf_field_hire_ride) &&
      Object.private_method_defined?(:pf_field_hire_flight))
set_badges(0)
$bag.remove(:HM01); $bag.remove(:HM02)

#--- the party menu --------------------------------------------------------------------------------------------------
Q = Prismfall::PartyQoL
pk = Pokemon.new(:BULBASAUR, 20, $player)
pk.forget_all_moves; pk.learn_move(:TACKLE)
rel = Q.relearnable(pk)
check("Remember moves: a Lv 20 Bulbasaur knowing only Tackle may remember Vine Whip, never a move above its level",
      rel.include?(:VINEWHIP) && rel.none? { |m| pk.getMoveList.any? { |lv, mv| mv == m && lv > 20 } && !(pk.first_moves || []).include?(m) })
full = Pokemon.new(:BULBASAUR, 5, $player)
check("Remember moves is offered only when there is something to remember",
      Q.relearnable(full).empty? == (MoveRelearnerScreen.new(nil).pbGetRelearnableMoves(full).empty?))
other = Pokemon.new(:PIKACHU, 10, $player)
other.owner = Pokemon::Owner.new(12345, "Rin", 1, 0)
check("Nickname: your own Pokemon yes, one with another owner no", Q.own?(pk) && !Q.own?(other))
t = Q.strengths_text(pk)
check("Strengths: six IVs, six EVs and the total", t.join(" ").scan(/HP|Attack|Defense|Sp\. Atk|Sp\. Def|Speed/).length == 12 &&
      t.last.include?("Total"))
check("the party menu has all three", %i[pf_remember_moves pf_nickname pf_strengths].all? { |o| enum_has(:party_menu, o) })

#--- Hyper Training -------------------------------------------------------------------------------------------------
HT = Prismfall::HyperTraining
young = Pokemon.new(:PIKACHU, 30, $player)
old_mon = Pokemon.new(:PIKACHU, 60, $player)
GameData::Stat.each_main { |st| old_mon.iv[st.id] = 10 }
old_mon.calc_stats
atk0 = old_mon.attack
scene = Object.new
def scene.pbDisplay(*_a); end
def scene.pbRefresh; end
def scene.pbConfirm(*_a); true; end
def scene.pbShowCommands(_t, _c, *_r); 1; end     # the second listed stat: Attack
used_young = ItemHandlers.triggerUseOnPokemon(:BOTTLECAP, 1, young, scene)
used = ItemHandlers.triggerUseOnPokemon(:BOTTLECAP, 1, old_mon, scene)
check("Bottle Cap: not under Lv 50; at Lv 60 it trains the chosen stat (Attack) to 31, the real IV unchanged",
      !used_young && used && old_mon.ivMaxed[:ATTACK] && old_mon.iv[:ATTACK] == 10 && old_mon.attack > atk0,
      "young #{used_young}, used #{used}, attack #{atk0} -> #{old_mon.attack}")
gold = ItemHandlers.triggerUseOnPokemon(:GOLDBOTTLECAP, 1, old_mon, scene)
again = ItemHandlers.triggerUseOnPokemon(:GOLDBOTTLECAP, 1, old_mon, scene)
check("Gold Bottle Cap trains the rest; a second one has no effect",
      gold && !again && HT.trainable(old_mon).empty?, "gold #{gold}, again #{again}")
check("both caps are items with icons", [:BOTTLECAP, :GOLDBOTTLECAP].all? { |i| GameData::Item.exists?(i) } &&
      File.exist?(File.join(HARNESS_DIR, "../../graphics/Items/BOTTLECAP.png")) && File.exist?(File.join(HARNESS_DIR, "../../graphics/Items/GOLDBOTTLECAP.png")))

#--- quick save -----------------------------------------------------------------------------------------------------
QS = Prismfall::QuickSave
$game_system ||= Game_System.new
$game_system.save_disabled = false
open_ok = QS.allowed?
$game_system.save_disabled = true
blocked = !QS.allowed?
$game_system.save_disabled = false
saved = 0
had_game_save = Game.respond_to?(:pf_test_real_save)
class << Game
  alias pf_test_real_save save unless method_defined?(:pf_test_real_save)
end
Game.define_singleton_method(:save) { |*_a, **_k| saved += 1; true }
$game_temp.begun_new_game = false
alias pf_test_pbMessage pbMessage
def pbMessage(*_a, **_k); nil; end
QS.save!
alias pbMessage pf_test_pbMessage
Game.define_singleton_method(:save) { |*a, **k| pf_test_real_save(*a, **k) }
check("quick save: allowed on a still map, not where saving is disabled, and it saves", open_ok && blocked && saved == 1,
      "open #{open_ok}, blocked #{blocked}, saved #{saved}")
check("Options has Quick save", enum_has(:options_menu, :pf_quick_save))

#--- walking into water ---------------------------------------------------------------------------------------------
FH2 = Prismfall::FieldHelp
fake = Object.new
def fake.move_route_forcing; false; end
def fake.x; 5; end
def fake.y; 5; end
def fake.direction; 2; end
def fake.busy=(b); @busy = b; end
def fake.passable?(x, y, d); !@busy && [x, y, d] == [5, 6, 0] && $PokemonGlobal.surfing == true; end
water = Struct.new(:can_surf_freely).new(true)
def fake.tag=(t); @tag = t; end
def fake.pbFacingTerrainTag; @tag; end
fake.tag = water
$game_map ||= Object.new
had_passable = $game_map.respond_to?(:passable?)
$game_map.define_singleton_method(:passable?) { |*_a| true } if !had_passable
$PokemonGlobal.surfing = false
$PokemonSystem.pf_field_help = 0
FH2.bump_surf_pending = false
FH2.bump_surf_check(fake)
asked = FH2.bump_surf_pending
$PokemonSystem.pf_field_help = 1
FH2.bump_surf_check(fake)
at_once = FH2.bump_surf_pending
FH2.bump_surf_pending = false
fake.busy = true
FH2.bump_surf_check(fake)
full = FH2.bump_surf_pending
fake.busy = false
FH2.bump_surf_pending = false
fake.tag = Struct.new(:can_surf_freely).new(false)
FH2.bump_surf_check(fake)
dry = FH2.bump_surf_pending
check("walking into water starts surfing only with Field help at At once, and only at water",
      !asked && at_once && !dry, "ask #{asked}, at once #{at_once}, dry #{dry}")
check("and not where something already sits on the water in front of you (you'd be surfing on dry land)",
      !full && $PokemonGlobal.surfing == false, "pending #{full}, surfing #{$PokemonGlobal.surfing}")
FH2.bump_surf_pending = false
$PokemonSystem.pf_field_help = 0

#--- speed-up ---------------------------------------------------------------------------------------------------------
GS = Prismfall::GameSpeed
gap = proc { a = System.uptime; b = System.uptime; b - a }
GS.off!
normal = gap.call
check("speed-up is off to start, and the game's clock then runs as the real one", !GS.fast && (normal - 0.05).abs < 1e-6,
      "gap #{normal}")
$PokemonSystem.pf_speed_up = 0
GS.toggle!
check("with Speed-up set to Off, the key does nothing", !GS.fast)
$PokemonSystem.pf_speed_up = 3
GS.toggle!
fast = gap.call
check("x4: the game's clock runs four times as fast", GS.fast && (fast - 0.2).abs < 1e-6, "gap #{fast}")
held = GS.real_time { gap.call }
check("a timed choice keeps real seconds", (held - 0.05).abs < 1e-6, "gap #{held}")
Prismfall::SpeedUp.lock!
locked = gap.call
Prismfall::SpeedUp.unlock!
check("a locked scene plays at 1x", (locked - 0.05).abs < 1e-6, "gap #{locked}")
$game_temp.last_uptime_refreshed_play_time = 0
p0 = $stats.play_time
v0 = System.uptime
20.times { System.uptime }
v1 = System.uptime
p1 = $stats.play_time
check("play time counts real seconds while sped up (#{(p1 - p0).round(2)} s played, #{(v1 - v0).round(2)} s of game time)",
      p1 - p0 > 0 && p1 - p0 < (v1 - v0) / 2)
seq = Array.new(50) { System.uptime }
check("the game's clock never goes backwards", seq.each_cons(2).all? { |x, y| y >= x })
GS.toggle!
check("the key turns it off again", !GS.fast && (gap.call - 0.05).abs < 1e-6)
check("Options has Speed-up, and timed choices are wrapped", enum_has(:options_menu, :pf_speed_up) &&
      Prismfall::TimedPrompt.respond_to?(:pf_gs_ask))
$PokemonSystem.pf_speed_up = 1

#--- fewer wild battles on a guild's Pokémon -----------------------------------------------------------------------------
seen = []
class PokemonEncounters
  alias pf_test_real pf_fh_encounter_triggered?
  def pf_fh_encounter_triggered?(*_a); $seen_flag << ($PokemonMap.lower_encounter_rate ? true : false); true; end
end
$seen_flag = seen
enc = PokemonEncounters.new
$PokemonGlobal.surfing = true
$PokemonMap.lower_encounter_rate = false
party = $player.party
$player.party = [Pokemon.new(:LILLIPUP, 20)]
enc.encounter_triggered?(:Water)
after = $PokemonMap.lower_encounter_rate
own = Pokemon.new(:LAPRAS, 40); own.learn_move(:SURF)
$player.party = [own]
enc.encounter_triggered?(:Water)
$PokemonGlobal.surfing = false
$player.party = [Pokemon.new(:LILLIPUP, 20)]
enc.encounter_triggered?(:Land)
check("on a guild's Pokémon the White Flute's rate, for that step only; on your own, or on foot, the usual one",
      seen == [true, false, false] && !after, [seen, after].inspect)
class PokemonEncounters; alias pf_fh_encounter_triggered? pf_test_real; end
$player.party = party

#--- party shortcuts --------------------------------------------------------------------------------------------------------
class PokemonParty_Scene
  attr_accessor :party, :activecmd
  def pf_keys_update; end
  def pbSetHelpText(_t); end
  def pbSummary(i, *_a); $keys_log << [:summary, i]; yield if block_given?; end
end
$keys_log = []
$key_down = nil
module Input
  class << self
    alias pf_test_trigger? trigger?
    def trigger?(k); return k == $key_down if $key_down; return pf_test_trigger?(k); end
  end
end
sc = PokemonParty_Scene.allocate
sc.party = [Pokemon.new(:LILLIPUP, 20), Pokemon.new(:LAPRAS, 40)]
sc.activecmd = 1
sc.pf_screen = Struct.new(:scene).new(sc)
item_hash = nil
MenuHandlers.each(:party_menu) { |o, h, *_r| item_hash = h if o == :item }
real_item = item_hash["effect"]
item_hash["effect"] = proc { |_s, _p, i| $keys_log << [:item, i] }
sc.instance_variable_set(:@pf_keys, true)
$key_down = Input::AUX1; sc.update
$key_down = Input::SPECIAL; sc.update
sc.instance_variable_set(:@pf_boxes, true); sc.update
sc.activecmd = 6; $key_down = Input::AUX1; sc.update      # the cursor on Cancel
sc.instance_variable_set(:@pf_keys, false); sc.activecmd = 0; sc.update   # choosing where to move one: no shortcuts
$key_down = nil
item_hash["effect"] = real_item
check("party screen: Q is the summary, D the Item menu (the boxes' with a Box Link), and nothing on Cancel or while switching",
      $keys_log == [[:summary, 1], [:item, 1]], $keys_log.inspect)

failed = RESULTS.count { |_n, ok, _d| !ok }
puts "#{RESULTS.size - failed}/#{RESULTS.size} checks passed#{failed > 0 ? " (#{failed} failed)" : ''}"
exit(failed == 0 ? 0 : 1)
