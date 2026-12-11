#===============================================================================
# Battle check in the real engine, dev tool: mkxp-z + Elite Battle: DX + every Prismfall plugin, the AI on both
# sides (001_DemoAutorun.rb's `battle`). Not a balance test: it plays one battle of every KIND the game starts
# (gym double, tag battle with a partner, two trainers without one, a multi-bar boss, a foe that Mega Evolves, the
# player's own Mega, a Z-move user, a wild battle with its rules, a cameo, a wild double) and logs any exception
# with its backtrace. The headless suites (tools/harness/run_*.rb) cover the logic; this covers what only exists
# with the battle scene loaded.
#   RUN_TIMEOUT=3000 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/battlecheck/010_BattleCheck.rb --plan battlecheck
#   BC_ONLY=tag,boss limits it; BC_TURNS (default 10) is the turn limit of each battle. No frames are kept, except
#   for the battles named in BC_SHOTS (every BC_EVERY-th frame, default 300, in Captures/<name>; a frame is 2.3 MB).
# The p_* battles are the PLAYER's own actions, which the AI never takes: a Poke Ball (wild, at a trainer's Pokemon,
# where balls are disabled, at two wild Pokemon), running, an item from the bag, a switch, the player's Mega and the
# player's Z-move (the "Unleash its Z-Power?" box). The battle scene's four menus are answered from a script
# (BCPlayer.queue) in place of the windows; everything behind them is the game's own code and EBDX's animations.
# RESULT lines in demo.log: "RESULT <name>: ok" or "RESULT <name>: EXCEPTION ...".
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("battlecheck")
  # The player's turn, scripted: [[:move, i], [:mega, i], [:ball, :ULTRABALL], [:item, :POTION, party index or :active],
  # [:switch, party index], [:run]]. An empty queue means "the first move".
  module BCPlayer
    class << self
      attr_accessor :queue, :fails
      def active; return !@queue.nil?; end
      def peek; return @queue.first || [:move, 0]; end
      def take; return @queue.shift || [:move, 0]; end
    end
  end
  module BattleCreationHelperMethods
    class << self
      alias bc_prepare_battle prepare_battle unless method_defined?(:bc_prepare_battle)
      def prepare_battle(battle)
        bc_prepare_battle(battle)
        battle.controlPlayer = false if BCPlayer.active
      end
    end
  end
  class Battle::Scene
    alias bc_pbCommandMenu pbCommandMenu unless method_defined?(:bc_pbCommandMenu)
    def pbCommandMenu(*args)
      return bc_pbCommandMenu(*args) if !BCPlayer.active
      BCPlayer.fails = (BCPlayer.fails || 0) + 1
      if BCPlayer.fails > 8                                   # nothing in the script can be done: stop the battle
        DemoRun.log("  player: no action could be taken; battle stopped")
        @battle.decision = 3
        return 3
      end
      act = BCPlayer.peek
      DemoRun.log("  player: #{act.inspect}")
      BCPlayer.take if act[0] == :run
      return { :move => 0, :mega => 0, :ball => 1, :item => 1, :switch => 2, :run => 3 }[act[0]]
    end

    alias bc_pbFightMenu pbFightMenu unless method_defined?(:bc_pbFightMenu)
    def pbFightMenu(idxBattler, megaEvoPossible = false, &block)
      return bc_pbFightMenu(idxBattler, megaEvoPossible, &block) if !BCPlayer.active
      act = BCPlayer.take
      DemoRun.log("  player: Mega Evolution #{megaEvoPossible ? 'toggled' : 'NOT possible'}") if act[0] == :mega
      yield(-2) if act[0] == :mega && megaEvoPossible
      if yield(act[1] || 0) then BCPlayer.fails = 0 else yield(-1) end
    end

    alias bc_pbItemMenu pbItemMenu unless method_defined?(:bc_pbItemMenu)
    def pbItemMenu(idxBattler, firstAction, &block)
      return bc_pbItemMenu(idxBattler, firstAction, &block) if !BCPlayer.active
      act = BCPlayer.take
      item = GameData::Item.get(act[1])
      target = (act[2] == :active) ? @battle.battlers[idxBattler].pokemonIndex : (act[2] || 0)
      @battle.allOtherSideBattlers(idxBattler).each { |b| target = b.index } if act[0] == :ball
      ok = yield(item.id, item.battle_use, target, -1, self)
      BCPlayer.fails = 0 if ok
      DemoRun.log("  player: #{item.id} #{ok ? 'used' : 'REFUSED'}")
      return (ok) ? item.id : nil
    end

    alias bc_pbPartyScreen pbPartyScreen unless method_defined?(:bc_pbPartyScreen)
    def pbPartyScreen(idxBattler, canCancel = false, mode = 0, &block)
      return bc_pbPartyScreen(idxBattler, canCancel, mode, &block) if !BCPlayer.active
      act = (BCPlayer.peek[0] == :switch) ? BCPlayer.take : nil
      order = (act) ? [act[1]] : (0...@battle.pbParty(idxBattler).length).to_a
      order.each do |i|
        next if !yield(i, self)
        BCPlayer.fails = 0
        DemoRun.log("  player: switch to party slot #{i}")
        return i
      end
      DemoRun.log("  player: no switch possible#{act ? " (slot #{act[1]})" : ''}")
      yield(-1, self) if canCancel
      return -1
    end
  end
  class << DemoRun
    alias bc_log0 log unless method_defined?(:bc_log0)
    def log(msg)
      @bc_exc = msg.to_s if msg.to_s.start_with?("EXCEPTION")
      bc_log0(msg)
    end

    def bc(name, party, turns = nil)
      only = ENV["BC_ONLY"]&.split(",")
      return if only && !only.include?(name)
      @bc_exc = nil
      $player.badges = Array.new(18) { true }
      $bag.add(:MEGARING) if !$bag.has?(:MEGARING)
      t0 = System.uptime
      shots = (ENV["BC_SHOTS"] || "").split(",").include?(name)
      DemoRun.every = [(ENV["BC_EVERY"] || 300).to_i, 30].max if shots     # battle() records into Captures/<name>
      battle(name, party, :turns => (turns || (ENV["BC_TURNS"] || 10).to_i)) { yield }
      DemoRun.every = 1_000_000 if shots
      (pbDeregisterPartner rescue nil)
      $game_temp.clear_battle_rules rescue nil
      $player.heal_party
      line = (@bc_exc) ? @bc_exc.lines.first(14).join.strip : "ok"
      bc_log0("RESULT #{name}: #{line} (#{(System.uptime - t0).round(1)} s)")
      (@bc_results ||= []) << [name, @bc_exc.nil?]
    end

    # a battle the scripted player fights; `want` is checked against the outcome (Game Variable 1) and logged
    def bcp(name, party, actions, want = nil)
      only = ENV["BC_ONLY"]&.split(",")
      return if only && !only.include?(name)
      BCPlayer.queue = actions.dup
      BCPlayer.fails = 0
      $PokemonSystem.givenicknames = 1 if $PokemonSystem.respond_to?(:givenicknames=)      # no naming screen
      [:ULTRABALL, :POTION, :HYPERPOTION].each { |i| $bag.add(i, 5) if $bag.quantity(i) < 5 }
      $bag.add(PrismfallZ::RING) if defined?(PrismfallZ::RING) && !$bag.has?(PrismfallZ::RING)
      n0 = $player.party.length
      bc(name, party, 6) { yield }
      out = $game_variables[1]
      left = BCPlayer.queue.length
      BCPlayer.queue = nil
      note = "outcome=#{out} party #{party.length}->#{$player.party.length} unused actions=#{left}"
      bad = (want && out != want)
      bc_log0("RESULT #{name} player: #{bad ? "WRONG OUTCOME (wanted #{want})" : 'as expected'}; #{note}")
      (@bc_results ||= []) << ["#{name} (outcome)", !bad]
    end

    def bc_team(lv)
      [mon(:GARCHOMP, lv, [:EARTHQUAKE, :DRAGONCLAW, :STONEEDGE, :FIREFANG]), mon(:TOGEKISS, lv, [:AIRSLASH, :DAZZLINGGLEAM, :FLAMETHROWER, :ROOST]),
       mon(:LUCARIO, lv, [:AURASPHERE, :FLASHCANNON, :CLOSECOMBAT, :EXTREMESPEED], :LUCARIONITE), mon(:MILOTIC, lv, [:SURF, :ICEBEAM, :RECOVER, :DRAGONPULSE]),
       mon(:MAGNEZONE, lv, [:THUNDERBOLT, :FLASHCANNON, :VOLTSWITCH, :TRIATTACK]), mon(:VOLCARONA, lv, [:FIERYDANCE, :BUGBUZZ, :GIGADRAIN, :QUIVERDANCE])]
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("battle check boot ok: plugins #{PluginManager.plugins.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Tester"
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 0
      Prismfall.record_starter(:CHARMANDER)
      $player.badges = Array.new(18) { true }
      Prismfall::LevelCap.unlock_finale!
      self.every = 1_000_000 if respond_to?(:every=)          # no frames

      # Wardens are looked up by trainer type, as the map events do through pfm_gym: the 2026-12-07 reboot moved
      # Kaito from Gym 8 to Gym 1 and shifted seven others, and a number written here would test the wrong fight
      gym_of = lambda { |tt| Prismfall::GYMS.find { |h| h[:trainer_type] == tt } }
      gym_no = lambda { |tt| gym_of.call(tt)[:index] }
      bc("gym_double", bc_team(86)) { Prismfall.gym_battle(gym_no.call(:LEADER_NYX), :double => true, :can_lose => true) }   # Nyx: illusions on both sides
      bc("tag", bc_team(72)) do                                                                              # Ch17's first barricade
        pbRegisterPartner(:SUMP_BARON, "Mother Gutter", 17)
        setBattleRule("canLose"); setBattleRule("field", :CORROSIVE_MIRE)
        TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Mallory", :MERIDIAN_DIRECTORATE, "Kade")
      end
      bc("two_trainers", bc_team(73)) do                                                                     # Into the Line's fight
        setBattleRule("canLose")
        TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Renn", :MERIDIAN_DIRECTORATE, "Bray")
      end
      bc("boss_kyogre", bc_team(52)) { Prismfall::Bosses.wild_battle(:KYOGRE_WEATHER, :can_lose => true) }   # the unwinnable one
      bc("boss_zekrom", bc_team(70)) { Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE, :can_lose => true) }    # multi-bar, breaks
      bc("foe_mega", bc_team(100)) do                                                                        # the Gauntlet: a Warden who Megas
        setBattleRule("canLose")
        TrainerBattle.start(:LEADER_TAMSIN, "Tamsin", 98)
      end
      bc("z_user", bc_team(90)) do                                                                           # an Octave singer's Z-crystal
        setBattleRule("canLose"); setBattleRule("field", :NEW_MOON)
        TrainerBattle.start(:OCTAVE_SINGER, "Noct", 60)
      end
      bc("z_gym", bc_team(88)) { Prismfall.gym_battle(gym_no.call(:LEADER_CELESTINE), :can_lose => true) }   # Celestine: Z in place of a Mega
      bc("wild_rules", bc_team(55)) do                                                                       # Loyal's Ogerpon
        setBattleRule("canLose"); setBattleRule("disablePokeBalls")
        WildBattle.start(:OGERPON, 50)
      end
      bc("wild_double", bc_team(25)) do
        setBattleRule("canLose"); setBattleRule("double")
        WildBattle.start(:ZIGZAGOON, 22, :POOCHYENA, 22)
      end
      bc("cameo", bc_team(48)) { Prismfall.cameo_battle(:FESTIVAL_GARRET, "Garret", 1, :field => :COLOSSEUM) }
      bc("cameo_pair", bc_team(80)) do                                                                       # two cameos on one side, one call
        Prismfall.cameo_battle(:FESTIVAL_AMARIA, "Amaria", 1, :field => :WATER_SURFACE, :second => [:FESTIVAL_TITANIA, "Titania", 1])
      end
      bc("volcanic_gym", bc_team(56)) { Prismfall.gym_battle(gym_no.call(:LEADER_BRANN), :can_lose => true) }   # a field that changes mid-battle
      # the first Warden of the reboot. Map 274's Chapter 9 page (CH9_STEP 5) still makes this same call,
      # Prismfall.gym_battle(pfm_gym(:LEADER_KAITO)), so the team logged here is also the one Ironreach fields
      bc("reboot_gym1", bc_team(20)) do
        g = gym_of.call(:LEADER_KAITO)
        tr = pbLoadTrainer(g[:trainer_type], g[:trainer_name], g[:version] || 0)
        bc_log0("LEADER_KAITO is gym #{g[:index]} (pfm_gym: #{(pfm_gym(:LEADER_KAITO) rescue 'n/a').inspect}), " \
                "team #{tr.party.map { |pk| "#{pk.species} #{pk.level}" }.join(', ')}")
        Prismfall.gym_battle(g[:index], :can_lose => true)
      end

      # the Prism Arena as reworked on 2026-12-09: flares, a Plate ascending at a knockout (the backdrop swap through
      # the EBDX bridge), the chord. Valen's Final, both sides on the AI.
      bc("prism_arena", bc_team(100), 14) do
        setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
        TrainerBattle.start(:CHAMPION_VALEN, "Valen", 0)
      end

      # the Starlight Arena (2026-12-09): a field with no art or bridge profile yet, so this is also the check that the
      # bridge's fallback room carries a battle on it.
      bc("starlight", bc_team(60), 10) do
        setBattleRule("canLose"); setBattleRule("field", :STARLIGHT)
        WildBattle.start(:CLEFABLE, 60)
      end

      # the Chess Board and Deep Earth (2026-12-09), both on the bridge's fallback room: a Trainer battle on the board
      # (pieces for both parties, the roster line, entry lines), a wild one in the deep (gravity from the first turn).
      bc("chess_board", bc_team(60), 10) do
        setBattleRule("canLose"); setBattleRule("field", :CHESS_BOARD)
        TrainerBattle.start(:CHAMPION_VALEN, "Valen", 0)
      end
      bc("deep_earth", bc_team(84), 10) do
        setBattleRule("canLose"); setBattleRule("field", :DEEP_EARTH)
        WildBattle.start(:TYRANITAR, 84)
      end

      # the last four fields of 2026-12-09, each with one of the trainers rebuilt for it (tools/trainer_field_sets.py),
      # all on the bridge's fallback room.
      bc("back_alley", bc_team(54), 10) do
        setBattleRule("canLose"); setBattleRule("field", :BACK_ALLEY)
        TrainerBattle.start(:BURGLAR, "Latch", 0)
      end
      bc("city", bc_team(82), 10) do
        setBattleRule("canLose"); setBattleRule("field", :CITY)
        TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Penrose", 0)
      end
      bc("glitch", bc_team(58), 10) do
        setBattleRule("canLose"); setBattleRule("field", :GLITCH)
        TrainerBattle.start(:SCIENTIST, "Halloway", 0)
      end
      bc("mirror_arena", bc_team(70), 10) do
        setBattleRule("canLose"); setBattleRule("field", :MIRROR_ARENA)
        TrainerBattle.start(:PAINTER, "Odilon", 0)
      end
      # Swamp (2026-12-11): Leechman's Walk's ranger, Sleep Powder and the Telluric Seed; no art of its own yet
      bc("swamp", bc_team(52), 10) do
        setBattleRule("canLose"); setBattleRule("field", :SWAMP)
        TrainerBattle.start(:POKEMONRANGER_F, "Fenella", 0)
      end
      # Eclipse Finalis (the black sun, 2026-12-10): twelve rounds against Kestrel's six from the hidden gauntlet
      # (built by his own module, fought as a plain trainer battle)
      bc("eclipse", bc_team(95), 12) do
        k = Prismfall::KestrelMemoryGauntlet
        setBattleRule("canLose"); setBattleRule("field", :ECLIPSE_FINALIS)
        TrainerBattle.start_core(k.build_trainer("Kestrel", k::PHASE1_ROSTER.map { |spec| k.build_pkmn(spec) }))
      end

      # ----- the player's own actions
      three = lambda { |lv| [mon(:GARCHOMP, lv, [:EARTHQUAKE, :DRAGONCLAW]), mon(:TOGEKISS, lv, [:AIRSLASH]), mon(:MILOTIC, lv, [:SURF])] }
      bcp("p_catch", three.call(50), [[:ball, :ULTRABALL]] * 5, 4) { setBattleRule("canLose"); WildBattle.start(:CATERPIE, 3) }
      bcp("p_run", three.call(50), [[:run]], 3) { setBattleRule("canLose"); WildBattle.start(:RATTATA, 5) }
      # a foe that lasts and hits (a Lv 34 Graveler went down in one move and nothing after it was tried)
      bcp("p_item_switch", three.call(40), [[:move, 1], [:item, :HYPERPOTION, :active], [:switch, 1], [:move, 0], [:move, 0], [:item, :POTION, :active], [:switch, 2]]) do
        setBattleRule("canLose"); WildBattle.start(:SNORLAX, 44)
      end
      bcp("p_mega", [mon(:LUCARIO, 60, [:AURASPHERE, :FLASHCANNON], :LUCARIONITE)] + three.call(60), [[:mega, 0]]) do
        setBattleRule("canLose"); TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Kemp")
      end
      bcp("p_z", [mon(:GARCHOMP, 70, [:EARTHQUAKE, :DRAGONCLAW], :GROUNDIUMZ)] + three.call(70), [[:move, 0]]) do
        setBattleRule("canLose"); TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Sayle")
      end
      bcp("p_ball_at_trainer", three.call(73), [[:ball, :ULTRABALL]]) { setBattleRule("canLose"); TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Renn") }
      bcp("p_ball_disabled", three.call(55), [[:ball, :ULTRABALL]]) do
        setBattleRule("canLose"); setBattleRule("disablePokeBalls"); WildBattle.start(:OGERPON, 50)
      end
      bcp("p_ball_at_two", three.call(30), [[:ball, :ULTRABALL]]) do
        setBattleRule("canLose"); setBattleRule("double"); WildBattle.start(:ZIGZAGOON, 22, :POOCHYENA, 22)
      end
      bcp("p_run_boss", bc_team(70), [[:run]]) { Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE, :can_lose => true) }   # must not escape

      bad = (@bc_results || []).reject { |_n, ok| ok }
      log("RESULT battle check: #{(@bc_results || []).length} battles, #{bad.length} with an exception#{bad.empty? ? '' : ': ' + bad.map(&:first).join(', ')}")
      log("done")
    end
  end
end
