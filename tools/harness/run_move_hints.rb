#===============================================================================
# Move hints on the Fight menu (Field Effects 016; EBDX Bridge 019 draws them). Claude, 2026-12-22.
#   PRISM_RUN_DIR=<private run dir> ruby tools/harness/run_move_hints.rb
# Real Essentials v21.1 battles. Checks:
#   effectiveness   x2 / /2 / x0 against the foe's types; neutral shows nothing; status moves show nothing;
#                   in a double battle one mark per foe
#   the field       Volcanic: Fire +, Ice -; Underwater: Fire X (it fails); Mountain: Tailwind + (it lasts longer);
#                   Fairy Tale: Cut shows as Steel
#   who sees them   Casual always; Standard only once Field Notes had the field before the battle (no field:
#                   effectiveness only); Hard never; Options "Move hints" Off hides them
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

H = Prismfall::MoveHints
Harness.new_game_state
$PokemonSystem ||= PokemonSystem.new

# One wild battle; at the player's first command, block runs with (battle, battler) and its value is returned.
def probe(field:, party:, foe:, double: false, &blk)
  Harness.new_game_state if !$player
  $player.badges = Array.new(18, true)
  $player.party = party
  out = nil
  setup = lambda do |battle|
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |idx|
      if @battle.pbOwnedByPlayer?(idx)
        out = blk.call(@battle, @battle.battlers[idx]) if out.nil?
        @battle.decision = 3
      else
        @battle.pbRegisterMove(idx, 0, false)
      end
    end
  end
  log = Harness.run_battle("hints #{field}", :seed => 7, :setup => setup) do
    setBattleRule("field", (field == :NONE) ? "none" : field)
    setBattleRule("canLose")
    setBattleRule("cannotRun")
    setBattleRule("double") if double
    WildBattle.start(*foe)
  end
  $stdout.puts "  battle errors: #{log.errors.map { |e| e.to_s[0, 200] }.join(' | ')}" if !log.errors.empty?
  return out
end

def hints(battle, b)
  b.moves.map { |m| [m.id, H.for_move(battle, b, m)] }.to_h
end

def set_mode(mode)
  Prismfall::Difficulty.set(mode) rescue Prismfall.state.instance_variable_set(:@difficulty, mode)
end

def forget_fields!
  FieldEffects::FieldNotes.data = {}
end

#--- Casual: everything shows ---------------------------------------------------------------------------------------
set_mode(:CASUAL)
forget_fields!
$PokemonSystem.pf_move_hints = 0
user = mk(:LAPRAS, 50, moves: [:EMBER, :ICEBEAM, :WATERGUN, :GROWL])
h = probe(field: :VOLCANIC, party: [user], foe: [:BULBASAUR, 50]) { |bt, b| hints(bt, b) }
check("Casual, Volcanic: Ember is boosted (+) and super effective on Bulbasaur",
      h && h[:EMBER] && h[:EMBER][:field] == :boosted && h[:EMBER][:marks] == [:x2], h && h[:EMBER].inspect)
check("Casual, Volcanic: Ice Beam is weakened (-) and super effective", h && h[:ICEBEAM][:field] == :weakened &&
      h[:ICEBEAM][:marks] == [:x2], h && h[:ICEBEAM].inspect)
check("Water Gun on Bulbasaur shows /2, Growl (a status move) shows no effectiveness",
      h && h[:WATERGUN][:marks] == [:q2] && h[:GROWL][:marks] == [nil], h && [h[:WATERGUN], h[:GROWL]].inspect)

h = probe(field: :UNDERWATER, party: [mk(:LAPRAS, 50, moves: [:EMBER, :WATERGUN])], foe: [:MAGIKARP, 50]) { |bt, b| hints(bt, b) }
check("Underwater: Ember fails there (X), and then no effectiveness mark", h && h[:EMBER][:field] == :fails &&
      h[:EMBER][:marks].compact.empty?, h && h[:EMBER].inspect)

h = probe(field: :NONE, party: [mk(:PIKACHU, 50, moves: [:THUNDERSHOCK, :TACKLE])], foe: [:GEODUDE, 50]) { |bt, b| hints(bt, b) }
check("no field: Thunder Shock on Geodude x0, Tackle /2, no field marks",
      h && h[:THUNDERSHOCK][:marks] == [:x0] && h[:TACKLE][:marks] == [:q2] && h[:TACKLE][:field].nil?, h.inspect)

h = probe(field: :MOUNTAIN, party: [mk(:PIDGEOT, 50, moves: [:TAILWIND, :GUST])], foe: [:RATTATA, 50]) { |bt, b| hints(bt, b) }
check("Mountain: Tailwind is boosted (+), it lasts longer", h && h[:TAILWIND][:field] == :boosted, h && h[:TAILWIND].inspect)

h = probe(field: :FAIRY_TALE, party: [mk(:SCYTHER, 50, moves: [:CUT, :QUICKATTACK])], foe: [:RATTATA, 50]) { |bt, b| hints(bt, b) }
check("Fairy Tale: Cut shows as a Steel move", h && h[:CUT][:type] == :STEEL && h[:QUICKATTACK][:type].nil?, h && h[:CUT].inspect)

party2 = [mk(:LAPRAS, 50, moves: [:ICEBEAM, :WATERGUN]), mk(:PIKACHU, 50, moves: [:THUNDERSHOCK])]
h = probe(field: :NONE, party: party2, foe: [:BULBASAUR, 50, :CHARMANDER, 50], double: true) { |bt, b| hints(bt, b) }
check("double battle: one mark per foe (Ice Beam x2 on Bulbasaur, /2 on Charmander)",
      h && h[:ICEBEAM][:marks].length == 2 && h[:ICEBEAM][:marks].sort_by(&:to_s) == [:q2, :x2].sort_by(&:to_s), h && h[:ICEBEAM].inspect)

#--- Standard: only with the field's readout ------------------------------------------------------------------------
set_mode(:STANDARD)
forget_fields!
h = probe(field: :VOLCANIC, party: [mk(:LAPRAS, 50, moves: [:EMBER])], foe: [:BULBASAUR, 50]) { |bt, b| hints(bt, b) }
check("Standard, first battle on Volcanic: no hints (no readout yet)", h && h[:EMBER].nil?, h.inspect)
check("  and that battle wrote the field into Field Notes", FieldEffects::FieldNotes.seen?(:VOLCANIC))
h = probe(field: :VOLCANIC, party: [mk(:LAPRAS, 50, moves: [:EMBER])], foe: [:BULBASAUR, 50]) { |bt, b| hints(bt, b) }
check("Standard, the next battle on Volcanic: hints show", h && h[:EMBER] && h[:EMBER][:field] == :boosted, h.inspect)
h = probe(field: :NONE, party: [mk(:PIKACHU, 50, moves: [:THUNDERSHOCK])], foe: [:GEODUDE, 50]) { |bt, b| hints(bt, b) }
check("Standard, no field: effectiveness shows", h && h[:THUNDERSHOCK] && h[:THUNDERSHOCK][:marks] == [:x0], h.inspect)

#--- Hard, and the option --------------------------------------------------------------------------------------------
set_mode(:HARD)
h = probe(field: :VOLCANIC, party: [mk(:LAPRAS, 50, moves: [:EMBER])], foe: [:BULBASAUR, 50]) { |bt, b| hints(bt, b) }
check("Hard: never, even with the readout", h && h[:EMBER].nil?, h.inspect)
set_mode(:CASUAL)
$PokemonSystem.pf_move_hints = 1
h = probe(field: :VOLCANIC, party: [mk(:LAPRAS, 50, moves: [:EMBER])], foe: [:BULBASAUR, 50]) { |bt, b| hints(bt, b) }
check("Move hints Off: nothing, on Casual too", h && h[:EMBER].nil?, h.inspect)
$PokemonSystem.pf_move_hints = 0
found = false
MenuHandlers.each(:options_menu) { |id, _h| found = true if id == :pf_move_hints }
check("Options has Move hints", found)
set_mode(:STANDARD)

failed = RESULTS.count { |_n, ok, _d| !ok }
$stdout.puts "#{RESULTS.length - failed}/#{RESULTS.length} checks passed"
exit(failed == 0 ? 0 : 1)
