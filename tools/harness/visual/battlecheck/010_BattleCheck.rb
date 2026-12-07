#===============================================================================
# Battle check in the real engine, dev tool: mkxp-z + Elite Battle: DX + every Prismfall plugin, the AI on both
# sides (001_DemoAutorun.rb's `battle`). Not a balance test: it plays one battle of every KIND the game starts
# (gym double, tag battle with a partner, two trainers without one, a multi-bar boss, a foe that Mega Evolves, the
# player's own Mega, a Z-move user, a wild battle with its rules, a cameo, a wild double) and logs any exception
# with its backtrace. The headless suites (tools/harness/run_*.rb) cover the logic; this covers what only exists
# with the battle scene loaded.
#   RUN_TIMEOUT=3000 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/battlecheck/010_BattleCheck.rb --plan battlecheck
#   BC_ONLY=tag,boss limits it; BC_TURNS (default 10) is the turn limit of each battle. No frames are kept.
# RESULT lines in demo.log: "RESULT <name>: ok" or "RESULT <name>: EXCEPTION ...".
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("battlecheck")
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
      battle(name, party, :turns => (turns || (ENV["BC_TURNS"] || 10).to_i)) { yield }
      (pbDeregisterPartner rescue nil)
      $game_temp.clear_battle_rules rescue nil
      $player.heal_party
      line = (@bc_exc) ? @bc_exc.lines.first(14).join.strip : "ok"
      bc_log0("RESULT #{name}: #{line} (#{(System.uptime - t0).round(1)} s)")
      (@bc_results ||= []) << [name, @bc_exc.nil?]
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

      bc("gym_double", bc_team(74)) { Prismfall.gym_battle(16, :double => true, :can_lose => true) }          # Nyx: illusions on both sides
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
      bc("z_gym", bc_team(80)) { Prismfall.gym_battle(17, :can_lose => true) }                               # Celestine: Z in place of a Mega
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
      bc("volcanic_gym", bc_team(39)) { Prismfall.gym_battle(7, :can_lose => true) }                         # a field that changes mid-battle

      bad = (@bc_results || []).reject { |_n, ok| ok }
      log("RESULT battle check: #{(@bc_results || []).length} battles, #{bad.length} with an exception#{bad.empty? ? '' : ': ' + bad.map(&:first).join(', ')}")
      log("done")
    end
  end
end
