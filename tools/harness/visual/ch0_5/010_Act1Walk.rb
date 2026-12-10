#===============================================================================
# ACT I in ONE walk, New Game -> STORY_CHAPTER 6, in the real engine (dev tool; Reuben's NOTHING FAKED rule).
#   Game.start_new (the Dovetail, 109) -> Ch0 the last ferry -> Ch1 Ferrow's Landing / the Orchard / the Hales' farm
#   -> Ch2 Saltmere (J1, Gym 1, the Pageant) -> Ch3 Briarwick (Thistle, Gym 2, the Matriarch, the Gale Post)
#   -> Ch4 the Hoar Road / Ebbmouth (K2 .. Larch, Gym 3) -> the towpath seam 160 -> 580 -> Ch5 Lumen (Dex, the
#   blackout, Gym 4, the Gala, the raid, the Shatter, the testimony, Larch at 3 a.m.) -> Interlude I -> V102 = 6.
# Zero hand-set variables / switches and zero teleports: the plan never writes $game_variables, $game_switches,
# self switches or player_new_*; it only presses USE, picks menu choices, and walks (move_generic one tile at a
# time) through exits that exist on the map (Transfer Player events on their live page, connected map edges).
# The router plans each leg on the live map: Game_Map#passable? for the player, events with a sprite are walls.
# Battles are AUTO-WON by the harness (Battle#pbCommandPhase sets the decision: the fights are proven by the battle
# harness, not here). Name entry is answered "Wren" / no nickname. Choices: by label rules (W_PICKS), else option 0.
# Every change of V101 / V102 / V124 / V125 and S101-S115 is logged as
#   RESULT step Vnnn a -> b on map M (event id "name")        and every map change as  RESULT map A (x,y) -> B (x,y)
# Checkpoints: the walk saves (Game.save, as a player would) at each stretch into /home/claude/prismfall_chain/act1_saves;
# a walk from New Game ends by saving /home/claude/prismfall_chain/ch5_end.rxdata (the chapter chain: Ch6 starts there).
# ACT1_FROM=chN resumes from such a save to re-test a later stretch (iteration only: the report's run has no FROM).
# ACT1_SHOTS=1: sparse PNG frames of the key beats into Captures/chNN_<beat> (every ACT1_EVERY-th, default 30):
#   Ch5's (lowlight, gym4, gala, shatter, testimony, larch, lamplight) and, since 2026-12-10, the opening's:
#   ch00_ferry, ch00_docking, ch01_starter, ch01_k1, ch01_orchard, ch01_seal, ch02_j1, ch02_pageant.
# ACT1_HOUR=17 pins the game clock to that hour (pbGetTimeNow), so outdoor frames are not shaded by whatever hour
#   of the night the capture happens to run at. A setting, like playing at that hour; nothing else changes.
#   python3 -I mapgen/export_tilesets_rxdata.py
#   cp maps_out/Data/Map*.rxdata maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt "$RUN/game/Data/"
#   RUN_TIMEOUT=7000 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch0_5/010_Act1Walk.rb --plan act1walk
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("act1walk")
  if ENV["ACT1_HOUR"]
    def pbGetTimeNow
      t = Time.now
      return Time.new(t.year, t.month, t.day, ENV["ACT1_HOUR"].to_i, 30, 0)
    end
  end
  module Act1
    @battles = []; @choices = []; @text = ""; @press = nil; @maps = []
    class << self; attr_accessor :battles, :choices, :text, :press, :maps; end
    SAVES = "/home/claude/prismfall_chain/act1_saves"   # re-test points (not /tmp: it is wiped on restart)
    CHAIN_END = "/home/claude/prismfall_chain/ch5_end.rxdata"   # the chapter chain: Ch6's walk starts here
    STEP_VARS = [101, 102, 124, 125, 114]          # + KESTREL_STAGE
    FLAGS = (101..115).to_a
    # choice rules: the first rule whose pattern matches one of the commands picks that command
    PICKS = [/\AStandard/, /\ANo\b.*nickname|\ANo\z/]
  end

  # the manifest / nickname / text entries would wait for typing
  def pbTrainerName(*_args)
    $player.name = "Wren"
    DemoRun.log("name entry: Wren")
    return true
  end
  def pbEnterPlayerName(*_args); return "Wren"; end
  def pbEnterPokemonName(*_args); return ""; end

  alias act1_pbMessageDisplay pbMessageDisplay unless defined?(act1_pbMessageDisplay)
  def pbMessageDisplay(msgwindow, message, *args, &block)
    Act1.text = message.to_s
    return act1_pbMessageDisplay(msgwindow, message, *args, &block)
  end

  alias act1_pbShowCommands pbShowCommands unless defined?(act1_pbShowCommands)
  def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
    if DemoRun.auto && commands && commands.length > 1
      pick = 0
      if Act1.text =~ /nickname/i && (i = commands.index { |c| c.to_s =~ /\ANo/ })
        pick = i
      elsif (i = commands.index { |c| c.to_s =~ Act1::PICKS[0] })
        pick = i
      end
      Act1.choices << [commands[pick], $game_map&.map_id]
      DemoRun.log("choice #{pick}: #{commands[pick].inspect} of #{commands.map(&:to_s).inspect} (map #{$game_map&.map_id})")
      12.times { Graphics.update }
      return pick
    end
    return act1_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
  end
  public :pbShowCommands

  class << DemoRun
    alias act1_log0 log unless method_defined?(:act1_log0)
    def log(msg); act1_log0((@rec && msg.to_s.start_with?("RESULT")) ? "#{msg} shot=#{@shots}" : msg); end

    W_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

    def w_frame
      Graphics.update; Input.update
      $scene.update
    end

    def w_run(limit, min = 20)
      f = 0
      loop do
        w_frame
        f += 1
        break if f > limit
        break if f > min && yield
      end
      return f
    end

    def w_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.moving? ||
             $game_player.move_route_forcing || $game_temp.message_window_showing || $game_temp.in_battle ||
             $game_player.jumping? || $game_map.events.values.any?(&:starting)
    end

    def w_story_busy?
      return $game_system.map_interpreter.running? || $game_temp.player_transferring || $game_player.move_route_forcing ||
             $game_temp.message_window_showing || $game_temp.in_battle || $game_map.events.values.any?(&:starting)
    end

    def w_state
      return "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} ACT=#{$game_variables[101]} " \
             "CH=#{$game_variables[102]} CH4=#{$game_variables[124]} CH5=#{$game_variables[125]} " \
             "S101-115=#{Act1::FLAGS.map { |s| $game_switches[s] ? 1 : 0 }.join} badges=#{$player.badge_count rescue '?'}"
    end

    def w_fail(msg)
      log("FAIL #{msg} | #{w_state} | t=#{(System.uptime - @t0).round rescue '?'}")
      it = $game_system.map_interpreter
      log("  interpreter: ev=#{it.instance_variable_get(:@event_id)} idx=#{it.instance_variable_get(:@index)} " \
          "msg=#{$game_temp.message_window_showing} last_text=#{Act1.text[0, 80].inspect}") rescue nil
      self.auto = false
      stop
      log("done")
      exit
    end

    def w_ev(name)
      return $game_map.events.values.find { |e| e.name == name }
    end

    def w_selfsw(name, ch = "A")
      ev = w_ev(name)
      return nil if !ev
      return $game_self_switches[[$game_map.map_id, ev.id, ch]]
    end

    # events the player cannot walk through: a sprite, not Through (Game_Character#passable? for the player)
    def w_solid
      s = {}
      $game_map.events.each_value do |e|
        next if e.through || e.character_name.to_s == ""
        s[[e.x, e.y]] = true
      end
      return s
    end

    # one move from (x, y) in d: the tile it lands on (a ledge jumps two), or nil
    def w_next(x, y, d, solid)
      dx, dy = W_DIRS[d]
      nx = x + dx; ny = y + dy
      return nil if !$game_map.valid?(nx, ny)
      return @w_warps[[nx, ny]] if @w_warps && @w_warps[[nx, ny]] && !solid[[nx, ny]]   # walked onto or bumped
      return nil if !$game_map.passable?(x, y, d, $game_player)
      return nil if !$game_map.passable?(nx, ny, 10 - d, $game_player)
      return nil if solid[[nx, ny]]
      if @w_webs                       # Gym 2's canopy: a taut web throws (PrismfallPuzzles.web_throw), chained
        k = PrismfallPuzzles.web_kind(nx, ny)
        if k == :taut
          jump = @w_webs[:jump] || 3
          tx, ty = nx, ny
          20.times do
            tx += dx * jump; ty += dy * jump
            case PrismfallPuzzles.web_kind(tx, ty)
            when :taut then next
            when :sticky, :floor then return [tx, ty]
            else return @w_fall ? (@w_webs[:start] || nil) : nil   # the safety net lowers you to the hall's start
            end
          end
          return nil
        end
      end
      if $game_map.terrain_tag(nx, ny).ledge
        lx = nx + dx; ly = ny + dy
        return nil if !$game_map.valid?(lx, ly) || solid[[lx, ly]] || !$game_map.passable?(lx, ly, 10 - d, $game_player)
        return [lx, ly]
      end
      return [nx, ny]
    end

    # breadth-first from the player to any goal tile -> [dirs, goal] or nil
    def w_plan(goals)
      @w_fall = false
      r = w_plan1(goals)
      return r if r || !@w_webs
      @w_fall = true                   # no way on the webs: Tamsin's net is the way down (PrismfallPuzzles.web_fall)
      return w_plan1(goals)
    end

    def w_plan1(goals)
      st = [$game_player.x, $game_player.y]
      return [[], st] if goals.key?(st)
      solid = w_solid
      @w_webs = (defined?(PrismfallPuzzles) && PrismfallPuzzles.respond_to?(:web_data)) ? PrismfallPuzzles.web_data : nil
      @w_warps = {}                    # same-map stairs / ladders: stepping on one lands on its target
      $game_map.events.each_value do |e|
        next if !e.list || ![1, 2].include?(e.trigger)
        c = e.list.find { |cm| cm.code == 201 && cm.parameters[0] == 0 && cm.parameters[1] == $game_map.map_id }
        @w_warps[[e.x, e.y]] = [c.parameters[2], c.parameters[3]] if c
      end
      prev = { st => nil }
      q = [st]; i = 0
      while i < q.length
        c = q[i]; i += 1
        W_DIRS.each_key do |d|
          n = w_next(c[0], c[1], d, solid)
          next if !n || prev.key?(n)
          prev[n] = [c, d]
          if goals.key?(n)
            dirs = []; k = n
            while prev[k]; dirs.unshift([prev[k][1], k]); k = prev[k][0]; end
            return [dirs, n]
          end
          q << n
        end
      end
      return nil
    end

    # walk to a goal tile, then do its action. goals: {[x, y] => [kind, dir]}, kind :here / :use (face, USE) /
    # :touch (move into it) / :edge (move off the map). Returns true once the action has run (or, with want_map, once
    # the map is want_map). Fails the run when no way is found for 300 tries.
    def w_drive(label, limit = 30000, want_map: nil, &goals_fn)
      f = 0; nopath = 0; acted = nil; seen = false; map0 = $game_map.map_id; tries = 0; @w_ban = {}; @w_reached = false
      dirs = nil; goal = nil
      loop do
        w_frame
        f += 1
        w_fail("#{label}: no result after #{limit} frames") if f > limit
        @w_reached = true if want_map && want_map.include?($game_map.map_id)   # an event may carry you on at once
        if w_busy?
          seen = true if acted
          dirs = nil if w_story_busy?      # an event / battle / transfer moved things: plan again after it
          next
        end
        return true if want_map && (want_map.include?($game_map.map_id) || @w_reached)
        if acted
          if want_map
            next if f - acted < 30
          else
            return true if seen || $game_map.map_id != map0
            next if f - acted < 50
          end
          tries += 1
          fx = $game_player.x + (W_DIRS[$game_player.direction] || [0, 0])[0]
          fy = $game_player.y + (W_DIRS[$game_player.direction] || [0, 0])[1]
          info = $game_map.events.values.select { |e| e.at_coordinate?(fx, fy) || e.at_coordinate?($game_player.x, $game_player.y) }.map do |e|
            "#{e.id}:#{e.name}@#{e.x},#{e.y} trig=#{e.trigger} over=#{e.over_trigger?} list=#{e.list&.length} start=#{e.starting}"
          end
          log("  try #{tries} for #{label}: at #{$game_player.x},#{$game_player.y} dir=#{$game_player.direction} " \
              "fix=#{$game_player.instance_variable_get(:@direction_fix)} lock=#{$game_player.instance_variable_get(:@locked)} facing #{fx},#{fy}: #{info.join(' | ')}")
          w_fail("#{label}: the action did nothing (#{tries} tries)") if tries > 4
          @w_ban[[$game_player.x, $game_player.y]] = true if !want_map
          acted = nil; dirs = nil
        end
        if !dirs
          gs = goals_fn.call
          gs = gs.reject { |k, _v| @w_ban[k] } if @w_ban.length < gs.length
          w_fail("#{label}: no goal tile on map #{$game_map.map_id}") if gs.empty?
          r = w_plan(gs)
          if !r
            nopath += 1
            if nopath == 1
              sol = w_solid; px, py = $game_player.x, $game_player.y
              nb = W_DIRS.keys.map { |d| "#{d}:#{w_next(px, py, d, sol).inspect}" }.join(" ")
              nb2 = W_DIRS.keys.map { |d| "#{d}:#{w_next(px, py + 1, d, sol).inspect}" }.join(" ")
              log("  no path for #{label}: warps=#{@w_warps.to_a.first(3).inspect}(#{@w_warps.length}) webs=#{!@w_webs.nil?} " \
                  "from #{px},#{py}: #{nb} | from #{px},#{py + 1}: #{nb2}")
            end
            w_fail("#{label}: no way to #{gs.keys.first(6).inspect} from #{$game_player.x},#{$game_player.y}") if nopath > 300
            next
          end
          dirs, goal = r[0], r[1]
          @w_goal = gs[goal]
          @w_at = [$game_player.x, $game_player.y]
        end
        if dirs.empty?
          kind, d = @w_goal
          case kind
          when :here
            return true if !want_map
            acted = f; seen = false; dirs = nil
            next
          when :use, :usehere
            $game_player.turn_generic(d) if d && kind == :use
            Act1.press = DemoRun.frame + 1
          when :touch, :edge
            $game_player.move_generic(d)
          end
          acted = f; seen = false; dirs = nil
          next
        end
        if [$game_player.x, $game_player.y] != @w_at    # blocked (someone stepped in the way) or pushed: plan again
          dirs = nil
          next
        end
        d, @w_at = dirs.shift
        $game_player.move_generic(d)
      end
    end

    # tiles next to (x, y) that face it (a counter tile between counts), for :use / :touch
    def w_around(x, y, kind)
      g = {}
      W_DIRS.each do |d, (dx, dy)|
        g[[x - dx, y - dy]] = [kind, d]
        if $game_map.valid?(x - dx, y - dy) && w_counter?(x - dx, y - dy)
          g[[x - 2 * dx, y - 2 * dy]] = [kind, d]
        end
      end
      return g
    end

    def w_counter?(x, y)
      pas = $game_map.instance_variable_get(:@passages)
      [2, 1, 0].any? { |z| (t = $game_map.data[x, y, z]) && t > 0 && (pas[t] & 0x80) != 0 } rescue false
    end

    def w_log_step(label, extra = "")
      log("RESULT #{label}: #{w_state}#{extra.empty? ? '' : ' ' + extra} t=#{(System.uptime - @t0).round}")
    end

    # talk to / use an event by name (:use), walk into it (:touch), or stand on it (:here / :usehere = stand + USE)
    # from: only these stand tiles (a puzzle model's stand cells: the Live Wire Hall's socket refuses a player on the wire)
    def w_do(name, how = :use, limit = 30000, from: nil)
      ev = w_ev(name)
      w_fail("#{name}: no such event on map #{$game_map.map_id}") if !ev
      w_drive(name, limit) do
        e = w_ev(name)
        g = case how
            when :here, :usehere then { [e.x, e.y] => [how, nil] }
            else w_around(e.x, e.y, how)
            end
        from ? g.select { |k, _v| from.include?(k) } : g
      end
      w_settle
      w_log_step(name)
    end

    # walk onto (x, y) (touch strips run on arrival)
    def w_to(x, y, label = nil)
      w_drive(label || "to #{x},#{y}") { { [x, y] => [:here, nil] } }
      w_settle
    end

    def w_settle(limit = 6000)
      w_run(limit, 10) { !w_busy? }
    end

    # the exits of this map that lead to map `to`, on their live pages
    def w_exits(to, only = nil)
      g = {}
      $game_map.events.each_value do |e|
        next if !e.list || ![0, 1, 2].include?(e.trigger)
        next if only && e.name != only
        hit = e.list.any? do |c|
          (c.code == 201 && c.parameters[0] == 0 && c.parameters[1] == to) ||
            (c.code == 355 && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{to}\b/)
        end
        next if !hit
        if e.trigger == 0
          g.merge!(w_around(e.x, e.y, :use)) { |_k, a, _b| a }
          g[[e.x, e.y]] ||= [:usehere, nil] if e.through || e.character_name.to_s == ""
        else                           # walk onto it, or bump into it where its tile is solid (check_event_trigger_touch)
          g.merge!(w_around(e.x, e.y, :touch)) { |_k, a, _b| a }
          g[[e.x, e.y]] = [:here, nil] if e.through || e.character_name.to_s == ""
        end
      end
      if !only && MapFactoryHelper.mapsConnected?($game_map.map_id, to)
        w, h = $game_map.width, $game_map.height
        edge = []
        (0...w).each { |x| edge << [x, 0, 8] << [x, h - 1, 2] }
        (0...h).each { |y| edge << [0, y, 4] << [w - 1, y, 6] }
        edge.each do |x, y, d|
          dx, dy = W_DIRS[d]
          nm = $map_factory.getNewMap(x + dx, y + dy) rescue nil
          next if !nm || nm[0].map_id != to
          next if !$game_player.passable?(x, y, d)
          g[[x, y]] = [:edge, d]
        end
      end
      return g
    end

    # walk map to map along a chain of map ids, through real exits only
    def w_go(*chain)
      chain.each do |to|
        only = nil
        to, only = to.first if to.is_a?(Hash)          # {map => "exit event name"}: through that exit only
        tos = Array(to)
        next if tos.include?($game_map.map_id)
        from = $game_map.map_id
        w_drive("hop #{from} -> #{to}", 40000, want_map: tos) do
          g = {}
          tos.each { |t| g.merge!(w_exits(t, only)) { |_k, a, _b| a } }
          w_fail("hop #{from} -> #{to}: no exit to #{to} on map #{$game_map.map_id} (live pages)") if g.empty?
          g
        end
        w_settle
        if !tos.include?($game_map.map_id)
          w_fail("hop #{from} -> #{to}: on map #{$game_map.map_id}") if !@w_reached
          log("RESULT hop #{from} -> #{to}: reached, and an event there carried the player on to #{$game_map.map_id}")
        end
      end
    end

    def w_wait(label, limit = 20000, &cond)
      f = w_run(limit) { cond.call && !w_busy? }
      w_log_step(label, "frames=#{f}")
      w_fail("#{label}: never happened") if !cond.call
    end

    def w_want(label, &cond)
      w_fail("#{label}: not so after the beat") if !cond.call
    end

    def w_save(tag)
      Dir.mkdir(File.dirname(Act1::SAVES)) rescue nil
      Dir.mkdir(Act1::SAVES) rescue nil
      ok = Game.save("#{Act1::SAVES}/#{tag}.rxdata", safe: true)
      log("RESULT checkpoint #{tag}: saved=#{ok} #{w_state}")
    end

    def w_rec(name, ch = "ch05")
      return if ENV["ACT1_SHOTS"] != "1"
      record("#{ch}_#{name}")
      log("RESULT recording #{ch}_#{name}")
    end

    def w_rec_off; @rec = nil; end

    # ACT1_SHOTS=1 writes PNG, not BMP
    alias act1_tick0 tick unless method_defined?(:act1_tick0)
    def tick
      return act1_tick0 if ENV["ACT1_SHOTS"] != "1" || DemoRun::SLOW
      @frame += 1
      update_idle
      return if !@rec || @frame % @every != 0
      Graphics.screenshot(format("%s/f%05d.png", @rec, @shots))
      @shots += 1
    end

    def w_names
      File.foreach("Data/system_prismfall.txt") do |l|
        next if l.start_with?("#")
        kind, id, name = l.chomp.split("\t", 3)
        next if !name
        list = (kind == "S") ? $data_system.switches : $data_system.variables
        list[id.to_i] = name if list[id.to_i].to_s.empty?
      end
    rescue StandardError => e
      log("names: #{e.message}")
    end

    #---------------------------------------------------------------------------
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      from = ENV["ACT1_FROM"].to_s
      log("act1 walk boot ok; from=#{from.empty? ? 'NEW GAME' : from}")
      Graphics.transition(0)
      w_names                         # the installer's switch / variable names (System.rxdata in a shipped game)
      if from.empty?
        Game.start_new                # PrismfallMaps.apply_start_position: the Dovetail's deck
      else
        Game.load(SaveData.read_from_file("#{Act1::SAVES}/#{from}.rxdata"))
        $game_system.map_interpreter.setup(nil, 0) if $game_system.map_interpreter.running?
        $map_factory.setup($game_map.map_id)   # the save keeps its maps' events: read the rebuilt map instead
        $game_player.center($game_player.x, $game_player.y)
      end
      $scene.disposeSpritesets rescue nil
      $scene.createSpritesets
      $PokemonSystem.textspeed = 3
      $PokemonSystem.battlescene = 1
      Prismfall::AdvancedAnimations.auto_advance = true if defined?(Prismfall::AdvancedAnimations)
      self.every = (ENV["ACT1_EVERY"] || "30").to_i
      if ENV["ACT1_FAST"].to_i > 60        # game time = frames / 60 (DemoRun's virtual clock), frames as fast as allowed
        enable_virtual_clock
        Graphics.frame_rate = ENV["ACT1_FAST"].to_i
        log("fast: virtual clock, frame_rate #{Graphics.frame_rate}")
      end
      self.auto = true
      @t0 = System.uptime
      it = $game_system.map_interpreter
      log("RESULT start: #{w_state} interpreter: running=#{it.running?} ev=#{it.instance_variable_get(:@event_id)} " \
          "map=#{it.instance_variable_get(:@map_id)} len=#{it.instance_variable_get(:@list)&.length} idx=#{it.instance_variable_get(:@index)}")
      if !from.empty? && it.running? && it.instance_variable_get(:@map_id) != $game_map.map_id
        log("RESULT WARN the #{from} save carried another map's running event list (map #{it.instance_variable_get(:@map_id)}): cleared (re-test only)")
        it.setup(nil, 0)
      end
      w_run(30) { false }
      order = %w[ch0 ch1 ch1b ch1c ch2 ch2b ch3 ch3b ch4 ch4b ch5 ch5a ch5b ch5c ch5d]
      start = from.empty? ? 0 : order.index(from)
      upto = ENV["ACT1_UNTIL"].to_s          # ACT1_UNTIL=ch1c: stop after that stretch (a partial walk; no chain save)
      last = upto.empty? ? order.length - 1 : order.index(upto)
      order[start..last].each { |c| send("w_#{c}") }
      if !upto.empty?
        log("RESULT ACT I walked to the end of #{upto}: #{w_state} badges=#{Prismfall.badge_count} battles=#{Act1.battles.length} " \
            "choices=#{Act1.choices.length} maps=#{Act1.maps.length} secs=#{(System.uptime - @t0).round}")
        w_run(60, 60) { true }
        self.auto = false
        stop
        log("done")
        return
      end
      log("RESULT ACT I DONE: #{w_state} battles=#{Act1.battles.length} choices=#{Act1.choices.length} " \
          "maps=#{Act1.maps.length} secs=#{(System.uptime - @t0).round}")
      if from.empty?                  # only a walk from New Game writes the chain's end save (as a player saves)
        ok = Game.save(Act1::CHAIN_END)
        log("RESULT chain save: #{Act1::CHAIN_END} saved=#{ok} #{w_state}")
      end
      w_run(60, 60) { true }
      self.auto = false
      stop
      log("done")
    end

    #--- Ch0: the last ferry (109) ----------------------------------------------
    def w_ch0
      w_rec("ferry", "ch00")
      w_wait("ch0 prologue") { w_selfsw("Prologue intro") == true }
      3.times do
        break if $game_switches[101]
        w_do("Rail watch 1", :here)
        off = [$game_player.x, $game_player.y + 1]
        w_drive("off the rail") { { off => [:here, nil] } } if !$game_switches[101]
      end
      w_want("PRO_FERRY_DONE") { $game_switches[101] }
      w_rec_off
      w_rec("docking", "ch00")                    # the Docking autorun plays on arrival: the queue walks through the gate
      w_go(100)
    end

    #--- Ch1: Ferrow's Landing, the Orchard, the Hales' farm ----------------------
    def w_ch1
      w_save("ch1")
      w_rec("docking", "ch00") if !@rec           # (a walk resumed at ch1 starts it here) then the scan: NULL
      w_settle
      w_do("Customs gate 2", :here)
      w_want("customs (S102)") { $game_switches[102] }
      w_rec_off
      w_go(103)
      w_rec("starter", "ch01")
      w_settle
      w_do("Starter table", :use)
      w_want("the starter (S103)") { $game_switches[103] }
      w_rec_off
      w_go(100)
      w_rec("k1", "ch01")
      w_wait("K1") { $game_switches[104] }
      w_rec_off
      w_go(520, 521, 522)
      w_rec("orchard", "ch01")
      w_settle
      w_do("Glassed Wurmple")                     # the swarm settles (SWARM)
      w_do("Lost Skwovet")                        # Biscuit (BISCUIT); he wanders
      w_do("Bleed Veil 1", :here)                 # back through the Veil: Larch's Lecture One
      w_wait("the Orchard (S105)") { $game_switches[105] }
      w_rec_off
    end

    def w_ch1b
      w_save("ch1b")
      w_go(521, 523)
      w_do("Bed", :use)
      w_wait("ch1 close") { $game_variables[102] >= 2 }
    end

    #--- Ch1, the 2026-12-07 reboot: Gym 1 is Kaito's Accord Proving Ring (111) in Ferrow's Landing. Since 2026-12-09
    # the Accord guards on 520 let nobody west without his seal (mapgen/layouts/story_gym1_gate.py), so the walk
    # earns it before the coast road, as a player has to.
    def w_ch1c
      w_save("ch1c")
      w_go(521, 520, 100, 111)
      w_rec("seal", "ch01")
      w_settle
      w_do("Warden Kaito Ren", :use)
      w_want("the Promise Seal (badge 1)") { Prismfall.has_badge?(1) }
      w_rec_off
    end

    #--- Ch2: Saltmere ------------------------------------------------------------
    def w_ch2
      w_save("ch2")
      w_go(100, 520, 527, 528, 140)
      w_rec("j1", "ch02")
      w_settle
      w_do("Juno J1", :use)
      w_want("J1 (S109)") { $game_switches[109] }
      w_rec_off
      w_go(147, 150, 154)
      w_rec("pageant", "ch02")
      w_do("Curtain rope", :use)
      w_do("Dorian", :use)
      w_want("Gym 1 (S110)") { $game_switches[110] }
      w_rec_off
    end

    def w_ch2b
      w_save("ch2b")
      w_go(150, 147, 140, 145)
      w_do("Pageant", :use)
      w_want("the Pageant (S108)") { $game_switches[108] }
      w_go(140)                                   # Kestrel by the stage door, then "(Next morning...)" (story_act1_walk.py)
      w_wait("ch2 close") { $game_variables[102] >= 3 && $game_variables[114] >= 1 && pfm?(:ch2_closed) }
    end

    #--- Ch3: Briarwick ------------------------------------------------------------
    def w_ch3
      w_save("ch3")
      w_go(541, 552, 540, 524, 120)
      w_settle
      w_do("Tamsin (square)", :touch)             # :met_tamsin (the pylon's watchers wait for it)
      w_want("met Tamsin") { pfm?(:met_tamsin) }
      w_do("Pylon watch 1", :touch)
      w_want("Thistle (S106)") { $game_switches[106] }
      # Gym 2, the Canopy (puzzles/canopy.py: Joltik 1 > Joltik 2; the webs are walked by the router's throw model)
      w_go(130, 131)
      w_do("Joltik 1")
      w_do("Joltik 2")
      w_do("Tamsin")
      w_want("Gym 2") { ($player.badge_count rescue 0) >= 2 }
    end

    def w_ch3b
      w_save("ch3b")
      # Tamsin's confession (:ch2_tamsin) plays in the Warden's loft right after the badge (gen_loomhouse.py); it
      # opens the Deepwood's crystal silk. The Guildhall loft (123) keeps a guarded copy for a player who leaves first.
      log("RESULT the confession: :ch2_tamsin=#{(pf_choice(:ch2_tamsin) rescue '?').inspect}")
      if pf_choice(:ch2_tamsin).nil?
        w_go(130, 120, 123)
        w_settle
        w_do("Tamsin (loft)")
      end
      w_want("the confession (:ch2_tamsin)") { !pf_choice(:ch2_tamsin).nil? }
      # the Matriarch (puzzles/dungeons.py d3: anchor 2)
      w_go(130, 120, 524, 525)
      w_do("Crystal silk")
      w_go(548)
      w_settle
      w_do("Anchor 2")
      w_do("Glass Matriarch")
      w_want("the Matriarch (S107)") { $game_switches[107] }
      w_go(525, 524, 120)
      w_settle
      ev = w_ev("Charcoal child")
      w_do("Charcoal child") if ev && ev.list && ev.list.length > 1
      w_go(121)
      w_do("Gale Post desk")
      w_wait("ch3 close") { $game_variables[102] >= 4 }
    end

    #--- Ch4: the Hoar Road, Ebbmouth, Gym 3 ---------------------------------------
    def w_ch4
      w_save("ch4")
      w_go(120, 566, 577, 570, 578, 562, 561, 564, { 561 => "North mouth" })   # Gullcry: the cliffs' south half -> the caves -> the north half
      w_settle
      w_go(160)                                  # 561's gap strips (K2) lie on the way north
      w_wait("K2 and the arrival") { $game_variables[124] >= 1 }
      w_do("Eel stall 1", :touch)
      w_wait("the eel stall") { $game_variables[124] >= 2 }
      w_go(167)
      w_wait("the strike vote") { $game_variables[124] >= 3 }
      w_go(160)
      w_wait("the night", 30000) { $game_variables[124] >= 4 }
      if $game_map.map_id == 164
        w_settle
        w_go(166)
        w_do("Bereaved Lookout") if w_ev("Bereaved Lookout")&.character_name.to_s != ""
        w_do("Bereaved Courier") if w_ev("Bereaved Courier")&.character_name.to_s != ""
        w_go(164)
      end
      w_go(160) if $game_map.map_id != 160
      w_wait("the morning after", 30000) { $game_variables[124] >= 5 }
    end

    def w_ch4b
      w_save("ch4b")
      # Gym 3 (puzzles/tidelock.py: practice gate > wheel; basins E > gate > E > W > C > the Race)
      w_go(170)
      w_do("Practice gate lever")
      w_do("Practice wheel")
      w_go(171)
      w_do("Wheel E")                            # Low -> Mid (172)
      w_do("Gate lever")
      w_do("Wheel E")                            # Mid -> High (173): the raft parks at the island
      w_do("Wheel W")                            # High -> Mid
      w_do("Wheel C")                            # Mid -> High, from the island
      w_do("The Race", :touch)
      w_go(174)
      w_do("Marisol")
      w_wait("gym 3") { $game_variables[124] >= 6 }
      w_go(160)                                  # Marisol brings you up on the quay (story_ch4.py); Pick One plays
      w_settle
      w_go(161)
      w_wait("larch's tide tables") { $game_variables[124] >= 7 }
      w_do("Gale Post desk")
      w_wait("ch4 close") { $game_variables[102] >= 5 }
      w_go(160, 580)                             # the towpath gate: the 160 -> 580 seam, walked
    end

    #--- Ch5: the Lock Road, Lumen, the Gala, the Shatter; Interlude I --------------
    def w_ch5
      w_save("ch5")
      w_go(580, 592, 590, 591)
      w_do("Gale Post Clerk")
      w_wait("Juno's letter") { $game_variables[125] >= 1 }
      w_go(590, 581, 595, 594)
      w_wait("the Four Ways") { $game_variables[125] >= 2 }
    end

    def w_ch5a
      w_save("ch5a")
      w_go(593, 582)
      w_do("Scanner", :touch)
      w_wait("the West Gate") { $game_variables[125] >= 3 }
      w_go(180)
      w_settle
      w_go(181)
      w_rec("lowlight")
      w_do("Dex", :touch)
      w_wait("Dex") { $game_variables[125] >= 4 }
      w_do("Rook")                                # the stream; his floodlights pull the Rotom out (LUMEN_BLACKOUT)
      w_want("the blackout (S424)") { $game_switches[424] }
      w_rec_off
      4.times do |i|
        break if $game_variables[125] >= 5
        n = "Junction box #{i + 1}"
        w_do(n) if w_ev(n)&.list.to_a.length > 1
      end
      w_wait("the blackout ends") { $game_variables[125] >= 5 }
    end

    def w_ch5b
      w_save("ch5b")
      # Gym 4 (puzzles/circuit.py: 190 node 5,9 > node 13,9; 191 node 6,15 > node 21,10 > node 11,10;
      # 192 dock > recall > turn c x2 > dock > recall; 193 splice)
      w_go(180, 190)
      w_do("Node 5,9"); w_do("Node 13,9")
      w_go(191)
      w_do("Node 6,15"); w_do("Node 21,10"); w_do("Node 11,10")
      w_go(192)
      sock = [[7, 16], [8, 17]]                  # circuit.py model_192: the socket's stand cells (off the wire)
      w_do("Socket", from: sock); w_do("Socket", from: sock)
      w_do("Node 17,16"); w_do("Node 17,16")
      w_do("Socket", from: sock); w_do("Socket", from: sock)
      w_go(193)
      w_do("Splice node")
      w_rec("gym4")
      w_do("Rook")
      w_wait("gym 4") { $game_variables[125] >= 6 }
      w_rec_off
    end

    def w_ch5c
      w_save("ch5c")
      w_go(192, 191, 190, 180, 185, 186)
      w_rec("gala")
      w_wait("the Gala") { $game_variables[125] >= 7 }
      w_do("Replica")
      w_wait("the raid") { $game_variables[125] >= 8 }
      w_rec_off
      w_go(951, 952)
      w_rec("shatter")
      w_wait("the Shatter", 40000) { $game_variables[125] >= 9 }
      w_rec_off
      w_go(608)
      w_settle
      w_rec("testimony")
      w_do("Valen at the Veil")
      w_wait("Valen") { $game_variables[125] >= 10 }
      w_do("Testimony")
      w_wait("the testimony") { $game_variables[125] >= 11 }
      w_rec_off
    end

    def w_ch5d
      w_save("ch5d")
      w_go(952)
      w_rec("larch")
      w_wait("Larch at 3 a.m.", 30000) { $game_variables[125] >= 12 && $game_map.map_id == 106 }
      w_rec_off
      w_go(105)
      w_do("Trunk")
      w_wait("the trunk", 30000) { PrismfallMaps.flags[:il1_packed] }
      w_go(106)
      w_rec("lamplight")
      gallery = [$game_player.x + 1, $game_player.y]
      w_drive("the gallery step") { { gallery => [:here, nil] } }
      w_wait("END OF ACT I", 40000) { $game_variables[102] >= 6 && $game_map.map_id == 182 }
      w_rec_off
    end
  end

  # USE: once when the walker asks (Act1.press), and every 12th frame while a message, an event, a battle or a
  # menu runs (never while the player walks free, so nothing is talked to by accident)
  module Input
    class << self
      alias act1_trigger? trigger? unless method_defined?(:act1_trigger?)
      def trigger?(button)
        if button == Input::USE && DemoRun.auto
          if Act1.press                          # held for the whole frame: every caller sees it (a follower's
            return true if DemoRun.frame == Act1.press   # own USE check must not eat the press meant for the map)
            Act1.press = nil if DemoRun.frame > Act1.press
          end
          busy = $game_temp && ($game_temp.message_window_showing || $game_temp.in_battle ||
                                $game_system.map_interpreter.running? || $game_temp.in_menu)
          return busy && DemoRun.frame % 12 == 0
        end
        return act1_trigger?(button)
      end
    end
  end

  # every step / flag change, every map change; a heartbeat every 1200 frames
  module Graphics
    @act1_tick = 0
    @act1_seen = nil
    @act1_map = nil
    class << self
      alias act1_update update unless method_defined?(:act1_update)
      def update
        act1_update
        @act1_tick += 1
        return if !$game_variables || !DemoRun.started || !$game_map
        cur = Act1::STEP_VARS.map { |v| $game_variables[v] } + Act1::FLAGS.map { |s| $game_switches[s] ? 1 : 0 }
        if @act1_seen && cur != @act1_seen
          it = $game_system.map_interpreter
          eid = it.instance_variable_get(:@event_id) rescue nil
          en = ($game_map.events[eid].name rescue "?")
          cur.each_with_index do |v, i|
            next if v == @act1_seen[i]
            id = i < Act1::STEP_VARS.length ? "V#{Act1::STEP_VARS[i]}" : "S#{Act1::FLAGS[i - Act1::STEP_VARS.length]}"
            DemoRun.log("RESULT step #{id} #{@act1_seen[i]} -> #{v} on map #{$game_map.map_id} (event #{eid} #{en.inspect})")
          end
        end
        @act1_seen = cur
        it = $game_system.map_interpreter
        if it.running? && (im = it.instance_variable_get(:@map_id)) != $game_map.map_id && im != @act1_foreign
          @act1_foreign = im
          DemoRun.log("RESULT WARN the map interpreter runs map #{im}'s list on map #{$game_map.map_id} (len #{it.instance_variable_get(:@list)&.length})")
        end
        m = [$game_map.map_id, $game_player.x, $game_player.y]
        if @act1_map && m[0] != @act1_map[0]
          DemoRun.log("RESULT map #{@act1_map[0]} (#{@act1_map[1]},#{@act1_map[2]}) -> #{m[0]} (#{m[1]},#{m[2]})")
          Act1.maps << m[0]
        end
        @act1_map = m
        return if @act1_tick % 1200 != 0
        it = $game_system.map_interpreter
        DemoRun.log("tick #{@act1_tick} map=#{m[0]} pos=#{m[1]},#{m[2]} run=#{it.running?} ev=#{it.instance_variable_get(:@event_id)} " \
                    "idx=#{it.instance_variable_get(:@index)} msg=#{$game_temp.message_window_showing} battle=#{$game_temp.in_battle} " \
                    "text=#{Act1.text[0, 50].inspect}") rescue nil
      end
    end
  end

  # what the map interpreter is given to run (who started a scene): list length, event, map, its first line
  class Interpreter
    alias act1_setup setup unless method_defined?(:act1_setup)
    def setup(list, event_id, map_id = nil)
      if DemoRun.started && list && list.length > 2 && self.equal?($game_system.map_interpreter)
        first = list.find { |c| [101, 355].include?(c.code) }
        DemoRun.log("  run ev=#{event_id} map=#{map_id || $game_map&.map_id} len=#{list.length} " \
                    "(#{($game_map.events[event_id].name rescue '-').inspect}) #{first&.parameters&.first.to_s[0, 50].inspect}")
      end
      act1_setup(list, event_id, map_id)
    end
  end

  class Battle
    alias act1_pbCommandPhase pbCommandPhase unless method_defined?(:act1_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}/#{t.version rescue '?'}" }
        names = ["wild #{(@battlers[1].pokemon.species rescue '?')}"] if names.empty?
        DemoRun.log("RESULT battle (auto-won) vs #{names.join(' + ')} on map #{$game_map&.map_id}")
        Act1.battles << names
        20.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      act1_pbCommandPhase
    end
  end
end
