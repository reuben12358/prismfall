#===============================================================================
# Audit 2026-12-02 (dev tool): heal at two of Gemini's redesigned Pokemon Centers in the real engine,
# leave through the exit, and show two chapter cards. RESULT lines in demo.log; a few single shots in intro_auditpc.
#   bash tools/harness/visual/intro/run_intro.sh --capture "$PWD/tools/harness/visual/audit/009_AuditCenters.rb" --plan auditpc   (Map240 Map241 Map400 Map401 + system_prismfall.txt into "$RUN/game/Data" first)
# RESULT lines in demo.log; a handful of .bmp in frames/intro_auditpc*: delete them after looking.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("auditpc")
  class << DemoRun
    AP_DIR = "#{DemoRun::ROOT}/intro_auditpc"
    AP_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    def ap_shot(name)
      Dir.mkdir(AP_DIR) if !Dir.exist?(AP_DIR)
      Graphics.screenshot("#{AP_DIR}/#{name}.bmp")
    end

    def ap_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_map.events.values.any?(&:starting)
    end

    def ap_run(limit, min = 5)
      f = 0
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        break if f > limit
        break if f > min && yield
      end
      return f
    end

    def ap_goto(map, x, y, dir)
      $game_temp.player_new_map_id = map; $game_temp.player_new_x = x; $game_temp.player_new_y = y
      $game_temp.player_new_direction = dir; $game_temp.player_transferring = true
      ap_run(300, 5) { $game_map.map_id == map && !$game_temp.player_transferring }
      ap_run(600, 20) { !ap_busy? }
    end

    # first step of a shortest walk to stand ON (tx, ty), or 0 if there, nil if no path
    def ap_route(tx, ty)
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.through
        blocked[[e.x, e.y]] = true if e.character_name.to_s != "" || e.tile_id > 0
      end
      start = [$game_player.x, $game_player.y]
      return 0 if start == [tx, ty]
      first = { start => nil }
      q = [start]
      until q.empty?
        c = q.shift
        AP_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if first.key?(n) || (blocked[n] && n != [tx, ty]) || !$game_player.passable?(c[0], c[1], d)
          first[n] = first[c] || d
          return first[n] if n == [tx, ty]
          q << n
        end
      end
      return nil
    end

    def ap_walk_to(tx, ty, limit = 3000)
      f = 0
      loop do
        Graphics.update; Input.update
        $scene.update
        f += 1
        return false if f > limit
        next if ap_busy?
        d = ap_route(tx, ty)
        return false if d.nil?
        return true if d == 0
        $game_player.move_generic(d)
      end
    end

    def ap_center(pc, parent)
      ap_goto(pc, ($game_map.width rescue 25) > 0 ? 0 : 0, 0, 8) if false
      arrive = nil
      log("--- Center #{pc}")
      # arrive as the parent's door does: read the door's transfer
      pm = load_data(sprintf("Data/Map%03d.rxdata", parent))
      pm.events.each_value do |e|
        e.pages.each { |pg| pg.list.each { |c| arrive = [c.parameters[2], c.parameters[3]] if c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == pc } }
      end
      log("RESULT #{pc}: parent #{parent} door lands at #{arrive.inspect}")
      if $game_map.map_id == 1 || $game_map.map_id == 0
        # straight off the new game: no full update on the start map (its intro autorun would wait for input)
        $game_map.setup(pc)
        $game_player.moveto(arrive[0], arrive[1]); $game_player.turn_up
        $scene.disposeSpritesets rescue nil
        $scene.createSpritesets
        $game_map.need_refresh = true
        ap_run(120, 20) { !ap_busy? }
      else
        ap_goto(pc, arrive[0], arrive[1], 8)
      end
      run_ev = ($game_system.map_interpreter.running? rescue false)
      log("RESULT #{pc}: state after arrival: interpreter running #{run_ev}, message #{$game_temp.message_window_showing}")
      log("RESULT #{pc}: on map #{$game_map.map_id} at #{$game_player.x},#{$game_player.y} (#{$game_map.width}x#{$game_map.height})")
      $player.party.each { |pk| pk.hp = 1 }
      nurse = $game_map.events.values.find { |e| e.name == "Nurse" }
      if !nurse
        log("RESULT #{pc}: FAIL no Nurse event"); return
      end
      ok = ap_walk_to(nurse.x, nurse.y + 2)
      log("RESULT #{pc}: walked to #{$game_player.x},#{$game_player.y} facing the nurse at #{nurse.x},#{nurse.y}: #{ok}")
      $game_player.turn_up
      ap_run(4, 1) { true }
      before = $stats.poke_center_count
      self.auto = true
      $game_player.send(:check_event_trigger_there, [0, 2])
      shot = false
      ap_run(2400, 30) do
        if !shot && $game_system.map_interpreter.running? && !$game_temp.message_window_showing
          ap_shot("#{pc}_heal"); shot = true
        end
        # once the heal has run, face away: the auto USE presses must not start the nurse again
        $game_player.turn_down if $stats.poke_center_count > before && $game_player.direction != 2
        $stats.poke_center_count > before && !ap_busy?
      end
      self.auto = false
      $game_player.turn_down
      hp = $player.party.map { |pk| "#{pk.hp}/#{pk.totalhp}" }
      healed = $player.party.all? { |pk| pk.hp == pk.totalhp }
      log("RESULT #{pc}: heal #{healed ? 'OK' : 'FAIL'} party #{hp.join(' ')}; poke_center_count #{before} -> #{$stats.poke_center_count}; " \
          "pokecenterMapId #{$PokemonGlobal.pokecenterMapId}")
      # any event whose script calls Prismfall::Choices.is? (401's broadcast): run it, it must not raise
      $game_map.events.values.each do |e|
        next if !e.list || !e.list.any? { |c| [355, 655].include?(c.code) && c.parameters[0].to_s.include?("Choices.is?") }
        begin
          if ap_walk_to(*[[e.x, e.y + 1], [e.x - 1, e.y], [e.x + 1, e.y], [e.x, e.y - 1]].find { |x, y| $game_map.passable?(x, y, 0) } || [e.x, e.y + 1])
            dx = e.x - $game_player.x; dy = e.y - $game_player.y
            $game_player.send(:turn_generic, dx > 0 ? 6 : dx < 0 ? 4 : dy > 0 ? 2 : 8)
            self.auto = true
            $game_player.send(:check_event_trigger_there, [0, 2])
            started = false
            ap_run(1200, 5) do
              started ||= ap_busy?
              $game_player.turn_down if started && $game_player.direction != 2
              started && !ap_busy?
            end
            self.auto = false
            $game_player.turn_down
            log("RESULT #{pc}: ran \"#{e.name}\" (Choices.is?) without an error")
          end
        rescue Exception => ex
          raise if ex.is_a?(SystemExit)
          log("RESULT #{pc}: FAIL \"#{e.name}\": #{ex.class} #{ex.message}")
        end
      end
      ex = $game_map.events.values.select { |e| e.name.start_with?("Exit") }.min_by { |e| (e.x - $game_player.x).abs + (e.y - $game_player.y).abs }
      walked = ap_walk_to(ex.x, ex.y)
      ap_run(400, 10) { $game_map.map_id != pc && !$game_temp.player_transferring }
      ap_run(600, 20) { !ap_busy? }
      log("RESULT #{pc}: exit \"#{ex.name}\" at #{ex.x},#{ex.y} (walked #{walked}) -> map #{$game_map.map_id} at #{$game_player.x},#{$game_player.y}")
      ap_shot("#{pc}_out")
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("auditpc boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Wren"
      $PokemonSystem.textspeed = 2
      pbChangePlayer(1)
      $game_system.map_interpreter.clear rescue nil
      self.auto = false                                  # USE is pressed only while an interaction runs (below)
      pbAddPokemonSilent(Pokemon.new(:SAMUROTT, 50))
      pbAddPokemonSilent(Pokemon.new(:ARCANINE, 50))
      [[241, 240], [401, 400]].each do |pc, parent|
        begin
          ap_center(pc, parent)
        rescue Exception => e
          raise if e.is_a?(SystemExit)
          log("EXCEPTION #{pc} #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(8).join("\n  "))
        end
      end
      begin
        self.every = 60
        [:CH23, :CH14].each do |id|
          record("intro_auditpc_#{id.to_s.downcase}")
          ok = pbChapterOpeningCard(id)
          stop
          log("RESULT card #{id}: #{ok.inspect}")
        end
      rescue Exception => e
        raise if e.is_a?(SystemExit)
        log("EXCEPTION cards #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(8).join("\n  "))
      end
      log("done")
    end
  end
end
