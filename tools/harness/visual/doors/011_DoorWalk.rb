#===============================================================================
# Every door in the game, opened in the real engine (Claude, 2026-12-19; Reuben: "go thru each and every map and make
# sure that all the doors / stairs and map elements that should result in a map transition are working as intended").
#
# tools/audit/doors.py reads the built maps and says where each transfer should set the player down. This runs them:
#   MAP   every built map is set up in the engine (tileset, events, spriteset) with the player on one of its arrival
#         tiles; a map that raises is a finding
#   DOOR  for every transfer on a page the player walks through or talks to (doors.py --export; one per strip): the
#         player is put on the tile beside it, the page's own command list is run by the map interpreter, and the
#         result is compared with the audit: the map and tile it lands on, whether the engine lets the player stand
#         there, and whether they can take a step off it
# A door's page can be shut by the story. Each is tried in four states, stopping at the first that lets it through:
#   old     a new game, the old story        reboot       a new game with S195 (the reboot's events)
#   late    every *_STEP variable 99, STORY_CHAPTER 21, 18 badges, switches 100-399 on (old story)
#   lateRB  the same with S195
# "shut" = it let the player through in none of them (story doors whose key is a flag the states don't set; listed for
# a look, not a failure). Autorun and battle pages are scenes, not doors: not run.
#
#   python3 -I tools/audit/doors.py --export /tmp/doors.json && python3 -I tools/harness/visual/doors/export_tsv.py /tmp/doors.json /tmp/doors
#   cp maps_out/Data/Map*.rxdata maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt "$RUN/game/Data/"
#   DOORS_DIR=/tmp/doors RUN_TIMEOUT=7200 ACT1_FAST=300 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/doors/011_DoorWalk.rb --plan rbch1walk
# Lines in Captures/demo.log: "MAP ...", "DOOR ...", "RESULT DOORS ...". DOORS_ONLY="634,661" limits it to those maps.
#===============================================================================
# The file is 011 so that it loads after a 010_RebootCh1Walk.rb left in the game's "ZZ Demo Autorun" plugin folder by
# an earlier walk (run_intro.sh clears only 006-009), and it does nothing unless DOORS_DIR is set.
if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk") && !ENV["DOORS_DIR"].to_s.empty? && !DemoRun.respond_to?(:w_frame)
  load "/home/claude/prismfall/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb"
end

if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk") && !ENV["DOORS_DIR"].to_s.empty?
  class << DemoRun
    D_STATES = %w[old reboot late lateRB]

    def d_names
      @d_steps = []
      File.foreach("Data/system_prismfall.txt") do |l|
        next if l.start_with?("#")
        kind, id, name = l.chomp.split("\t", 3)
        @d_steps << id.to_i if kind == "V" && name.to_s =~ /_STEP\z/
      end
    end

    def d_snapshot
      @d_sw = Marshal.dump($game_switches); @d_var = Marshal.dump($game_variables)
      @d_self = Marshal.dump($game_self_switches); @d_flags = Marshal.dump(PrismfallMaps.flags)
      @d_badges = $player.badges.dup; @d_money = $player.money
    end

    def d_state(k)
      $game_switches = Marshal.load(@d_sw); $game_variables = Marshal.load(@d_var)
      $game_self_switches = Marshal.load(@d_self)
      PrismfallMaps.flags.replace(Marshal.load(@d_flags))
      $player.badges = @d_badges.dup; $player.money = @d_money
      if k.start_with?("late")
        (100..399).each { |i| $game_switches[i] = true }
        @d_steps.each { |i| $game_variables[i] = 99 }
        $game_variables[101] = 5; $game_variables[102] = 21
        18.times { |i| $player.badges[i] = true }
      end
      $game_switches[195] = (k == "reboot" || k == "lateRB")
      $game_variables[119] = 0                       # no side story: its fence turns transfers back
      $game_switches[Settings::STARTING_OVER_SWITCH] = false
    end

    def d_quiet
      it = $game_system.map_interpreter
      it.setup(nil, 0) if it.running?
      $game_temp.message_window_showing = false
      $game_map.events.each_value do |e|
        raw = e.instance_variable_get(:@event)
        e.erase if raw.pages.any? { |p| p.trigger >= 3 }        # arrival scenes and parallel helpers: not what is tested
      end
    end

    def d_goto(map, x, y, dir = 2)
      $game_temp.player_new_map_id = map; $game_temp.player_new_x = x; $game_temp.player_new_y = y
      $game_temp.player_new_direction = dir
      $game_temp.player_transferring = true
      $scene.transfer_player
      $map_factory.setup(map)                    # again, for this state's events (the reboot's stand only with S195)
      $game_player.moveto(x, y)
      d_quiet
    end

    alias door_log0 log unless method_defined?(:door_log0)
    def log(msg)                                 # the story walker's step and map notes are not this run's subject
      return if msg.to_s =~ /\ARESULT (step|map|battle|choice) /
      door_log0(msg)
    end

    def d_step?
      x, y = $game_player.x, $game_player.y
      return [2, 4, 6, 8].any? { |d| $game_player.passable?(x, y, d) }
    end

    def d_door(r, state)
      d_state(state)
      sx, sy = r[:stand] || [r[:ex], r[:ey]]
      d_goto(r[:map], sx, sy)
      ev = $game_map.events[r[:ev]]
      return [:absent] if !ev
      page = ev.instance_variable_get(:@event).pages[r[:page]]
      return [:absent] if !page
      Act1.text.replace("") rescue nil
      it = $game_system.map_interpreter
      it.setup(page.list, r[:ev], $game_map.map_id)
      f = 0
      loop do
        w_frame
        f += 1
        break if $game_map.map_id != r[:map] && !$game_temp.player_transferring
        break if f > 20 && !it.running? && !$game_temp.message_window_showing && !$game_temp.player_transferring &&
                 !$game_player.move_route_forcing && !$game_player.moving?
        break if f > 900
      end
      moved = ($game_map.map_id != r[:map]) || ($game_player.x - sx).abs + ($game_player.y - sy).abs > 2
      got = [$game_map.map_id, $game_player.x, $game_player.y]
      step = d_step?
      d_quiet
      return [moved ? :went : (f > 900 ? :hung : :shut), got, step, f]
    end

    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      dir = ENV["DOORS_DIR"]
      log("door walk boot ok; #{dir}")
      Graphics.transition(0)
      w_names; d_names
      Game.start_new
      $map_factory.setup($game_map.map_id)
      $game_player.center($game_player.x, $game_player.y)
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $PokemonSystem.textspeed = 3
      Prismfall::AdvancedAnimations.auto_advance = true if defined?(Prismfall::AdvancedAnimations)
      if ENV["ACT1_FAST"].to_i > 60
        enable_virtual_clock
        Graphics.frame_rate = ENV["ACT1_FAST"].to_i
      end
      self.auto = true
      @t0 = System.uptime
      $player.party << Pokemon.new(:BULBASAUR, 50) if $player.party.empty?      # a door script may ask for a party
      $player.has_pokedex = true rescue nil
      d_quiet
      d_snapshot
      only = ENV["DOORS_ONLY"].to_s.split(",").map(&:to_i)
      # --- every map sets up ---------------------------------------------------------------------------------
      bad_maps = 0; n_maps = 0
      File.foreach("#{dir}/arrive.tsv") do |l|
        id, x, y = l.split("\t").map(&:to_i)
        next if !only.empty? && !only.include?(id)
        n_maps += 1
        begin
          d_state((n_maps % 2 == 0) ? "old" : "reboot")
          d_goto(id, x, y)
          w_run(2) { false }
          ok = $game_map.map_id == id && $game_map.valid?(x, y)
          stand = $game_player.passable?(x, y, 0) || d_step?
          bad_maps += 1 if !ok
          log("MAP #{id} #{ok ? 'ok' : 'BAD'} #{$game_map.width}x#{$game_map.height} events=#{$game_map.events.length} arrive=#{x},#{y} step=#{stand}")
        rescue StandardError, ScriptError => e
          bad_maps += 1
          log("MAP #{id} RAISED #{e.class}: #{e.message.to_s[0, 200]} | #{(e.backtrace || []).first(3).join(' | ')}")
        end
      end
      log("RESULT MAPS #{n_maps} set up, #{bad_maps} bad, #{(System.uptime - @t0).round}s")
      # --- every door ----------------------------------------------------------------------------------------
      tally = Hash.new(0); n = 0
      File.foreach("#{dir}/doors.tsv") do |l|
        f = l.chomp.split("\t")
        r = { :map => f[0].to_i, :ev => f[1].to_i, :page => f[2].to_i, :kind => f[3], :ex => f[4].to_i, :ey => f[5].to_i,
              :to => f[6].to_i, :x => f[7].to_i, :y => f[8].to_i, :stand => (f[9].empty? ? nil : [f[9].to_i, f[10].to_i]),
              :n => f[11].to_i, :name => f[12].to_s }
        next if !only.empty? && !only.include?(r[:map]) && !only.include?(r[:to])
        n += 1
        res = nil; used = nil
        begin
          D_STATES.each do |st|
            res = d_door(r, st); used = st
            break if res[0] == :went
          end
        rescue StandardError, ScriptError => e
          res = [:raised, [0, 0, 0], false, 0]
          log("DOOR #{r[:map]} ev#{r[:ev]} p#{r[:page]} RAISED #{e.class}: #{e.message.to_s[0, 200]} | #{(e.backtrace || []).first(3).join(' | ')}")
          $game_system.map_interpreter.setup(nil, 0)
        end
        what, got, step, fr = res
        verdict =
          if what == :went
            if got[0] != r[:to] then "ELSEWHERE"
            elsif (got[1] - r[:x]).abs + (got[2] - r[:y]).abs > 1 then "OFFSPOT"
            elsif !step then "BOXED"
            else "ok"
            end
          else what.to_s.upcase
          end
        tally[verdict] += 1
        log("DOOR #{r[:map]} (#{r[:ex]},#{r[:ey]}) ev#{r[:ev]} p#{r[:page]} #{r[:kind]} x#{r[:n]} #{verdict} state=#{used} " \
            "got=#{got ? got.join(',') : '-'} want=#{r[:to]},#{r[:x]},#{r[:y]} step=#{step} f=#{fr} \"#{r[:name]}\"")
        log("RESULT DOORS progress #{n} #{tally.inspect} #{(System.uptime - @t0).round}s") if n % 100 == 0
      end
      log("RESULT DOORS #{n} tried: #{tally.sort.map { |k, v| "#{k}=#{v}" }.join(' ')} in #{(System.uptime - @t0).round}s")
      log("RESULT SUMMARY: #{bad_maps + tally.reject { |k, _| %w[ok SHUT ABSENT].include?(k) }.values.sum} problem(s)")
      w_run(30, 30) { true }
      self.auto = false
      stop
      log("done")
    end
  end
end
