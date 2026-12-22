#===============================================================================
# The Glass Horizon's plain events in the real engine (dev tool, Claude 2026-12-22): stands the player by a few of them
# with the quest log at their section, checks the right page shows, talks to one, and takes a still of each.
#   RUN=/home/claude/run_real2 RUN_TIMEOUT=900 DISPLAY_NUM=181 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/glass/010_GlassShot.rb --plan glassshot
# Stills: Captures/glass/<name>.png. RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("glassshot")
  class << DemoRun
    # the log set to "ep.sec", as if everything before it were done
    def glass_at(ep, sec)
      tr = Prismfall::Trials
      gh = Prismfall::GlassHorizon
      (1...ep).each { |e| tr.store[:quests][gh.quest_id(e)] = tr.new_record.merge(:state => :done, :times => 1) }
      tr.store[:quests][gh.quest_id(ep)] = tr.new_record.merge(:step => :"s#{sec}", :log => [:"s#{sec}"])
      (ep + 1..9).each { |e| tr.store[:quests].delete(gh.quest_id(e)) }
    end

    def glass_go(map, x, y)
      $game_temp.player_new_map_id = map
      $game_temp.player_new_x = x
      $game_temp.player_new_y = y
      $game_temp.player_new_direction = 8
      $scene.transfer_player
      20.times { Graphics.update; $scene.miniupdate }
      $game_map.refresh
      40.times { Graphics.update; $scene.miniupdate }
    end

    def glass_shot(name, ep, sec, map, event_name)
      glass_at(ep, sec)
      yield if block_given?
      ev = nil
      glass_go(map, 5, 5)
      ev = $game_map.events.values.find { |e| e.name == event_name }
      return log("RESULT #{name}: no event #{event_name}") if !ev
      glass_go(map, ev.x, ev.y + 1)
      ev = $game_map.events.values.find { |e| e.name == event_name }
      ok = ev.character_name != "" && !ev.through
      log("RESULT #{name}: #{ok ? 'there' : 'NOT there'} (#{ev.character_name.inspect}) at #{ev.x},#{ev.y}; objective: #{Prismfall::MainQuest.current[:title]}")
      Dir.mkdir("#{DemoRun::ROOT}/glass") rescue nil
      Graphics.screenshot("#{DemoRun::ROOT}/glass/#{name}.png")
      glass_at(9, 6) if ep < 9
      $game_map.refresh
      log("RESULT #{name}: gone later: #{ev.character_name == '' || name.start_with?('altar')}")
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("glass shot boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Tester"
      $player.badges = Array.new(18) { true }
      $player.party = [mon(:GARCHOMP, 100, [:EARTHQUAKE, :DRAGONCLAW, :STONEEDGE, :SWORDSDANCE])]
      $game_switches[195] = $game_switches[160] = $game_switches[270] = true
      $game_variables[102] = 21
      glass_shot("s11_dorian", 1, 1, 491, "RB Glass 1.1 Dorian")
      glass_shot("s13_calista", 1, 3, 708, "RB Quorum #1 Envoy Calista")
      glass_shot("s16_larch", 1, 6, 970, "RB Professor Larch (Registry Annex)")
      glass_shot("s53_celebi", 5, 3, 860, "RB Glass Celebi") { Prismfall::Trials.set_flag(:PG_EP5, :stage3, 2) }
      glass_shot("s61_rook", 6, 1, 742, "RB Glass 6.1 Rook")
      glass_shot("s75_dialga", 7, 5, 975, "RB Glass Dialga") { Prismfall::Trials.set_flag(:PG_EP7, :stage5, 1) }
      glass_shot("s94_falk", 9, 4, 977, "RB Quorum #20 Arch-Auditor Falk")
      log("done")
    rescue StandardError => e
      log("EXCEPTION #{e.class}: #{e.message} #{(e.backtrace || []).first(4).join(' < ')}")
    end
  end
end
