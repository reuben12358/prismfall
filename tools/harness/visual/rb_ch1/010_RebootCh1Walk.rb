#===============================================================================
# The story reboot's CHAPTER 1 in one walk, New Game -> V102 STORY_CHAPTER 2, in the real engine (Claude, 2026-12-16;
# story/50_REBOOT_SCRIPT_CH1.md, mapgen/layouts/story_reboot_ch1.py). Built on the Act I walker
# (tools/harness/visual/ch0_5/010_Act1Walk.rb): the same router, auto-won battles, choice rules and logs.
#   the Dovetail (110 -> 109) -> Ferrow's Landing (100) -> the field station (103) -> Reid on the pier -> the Mile (520):
#   Tessa -> Lacecliff Walk (527) -> Marram Down (528) -> Saltmere (140) -> the harbour (146): Orin, the standoff, the
#   tide -> the sea cave (149): the crew, the Tide Stone -> the Playhouse (147 -> 150 -> 154): Gym 1 -> the North Gate ->
#   the Grey Saltings (541): Tessa's road check -> STORY_CHAPTER 2.
# One hand-set switch: S195 REBOOT_ACT1 at New Game, before the first map is set up. It is the save's choice of story
# (Debug > "Story reboot: Act I" until the cut-over, when New Game sets it); everything after is walked, pressed and
# chosen as a player would. Choices: option 0 unless a rule picks (difficulty Standard, no nicknames).
# Ends Chapter 1 by saving /home/claude/prismfall_chain/rb_ch1_end.rxdata (Chapter 2's walk starts there).
# CHAPTER 2 (story/51_REBOOT_SCRIPT_CH2.md, mapgen/layouts/story_reboot_ch2.py), legs rb5-rb8: the Weavers' Road
#   (541 -> 552 -> 540) -> Gossamer Wood (524): Tamsin and the broods -> Briarwick (120): Reid -> the Loomhouse (130):
#   Tessa's section (524 -> 529: the ledger, or with RB_TESSA=ambush the fight with Vex) -> Gym 2 (131) -> the north
#   gate: STORY_CHAPTER 3. ACT1_FROM=ch2 starts from Chapter 1's chain end save (as a player loads their save) and
#   writes /home/claude/prismfall_chain/rb_ch2_end.rxdata; ACT1_UNTIL=rb4 stops after Chapter 1.
# RB_SIDE=1 walks the side content as well (#3, #5, #6, #7, #8, #10, J0, Octave #1) and saves no chain end; with
# ACT1_HOUR=22, since the Lost Thread cove on Lacecliff Walk is out of the water only at night.
#   python3 -I mapgen/export_tilesets_rxdata.py
#   cp maps_out/Data/Map*.rxdata maps_out/Data/system_prismfall.txt maps_out/Data/mapinfos_prismfall.txt "$RUN/game/Data/"
#   RUN_TIMEOUT=3600 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk")
  if ENV["ACT1_HOUR"]
    def pbGetTimeNow
      t = Time.now
      return Time.new(t.year, t.month, t.day, ENV["ACT1_HOUR"].to_i, 30, 0)
    end
  end
  module Act1
    @battles = []; @choices = []; @text = ""; @press = nil; @maps = []
    class << self; attr_accessor :battles, :choices, :text, :press, :maps, :snap_next_say, :snap_at, :snap_label; end
    # RB_BLIND=1: what the player sees - screenshots on every new map, every scene's first line, every battle
    BLIND_DIR = ENV["RB_BLIND_DIR"] || "/home/claude/run_intro/game/Captures/blind"
    @snaps = 0
    def self.snap(label)
      return if ENV["RB_BLIND"] != "1"
      Dir.mkdir(BLIND_DIR) rescue nil
      @snaps += 1
      name = format("%s/%04d_m%03d_%s.png", BLIND_DIR, @snaps, ($game_map.map_id rescue 0), label.to_s.gsub(/[^A-Za-z0-9]+/, "_")[0, 40])
      Graphics.screenshot(name) rescue nil
      DemoRun.log("SNAP #{File.basename(name)}")
    end
    # RB_REAL=1 (020_RealBattles.rb: every battle fought) keeps its own saves: its party is a played one, and the
    # story chain's saves stay the auto-won walk's
    CHAIN_DIR = (ENV["RB_REAL"] == "1") ? "/home/claude/prismfall_chain/real#{ENV['RB_RUN']}" : "/home/claude/prismfall_chain"
    (Dir.mkdir(CHAIN_DIR) rescue nil)
    SAVES = "#{CHAIN_DIR}/rb_ch1_saves"   # re-test points (not /tmp: it is wiped on restart)
    CHAIN_END = "#{CHAIN_DIR}/rb_ch1_end.rxdata"   # the chapter chain: Ch2's walk starts here
    CHAIN2_END = "#{CHAIN_DIR}/rb_ch2_end.rxdata"  # Ch3's walk starts here
    CHAIN3_END = "#{CHAIN_DIR}/rb_ch3_end.rxdata"  # Ch4's walk starts here
    CHAIN4_END = "#{CHAIN_DIR}/rb_act1_end.rxdata" # the end of Act I: Act II's walk starts here
    STEP_VARS = [101, 102, 150, 313]          # + KESTREL_STAGE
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
    if ENV["RB_BLIND"] == "1" && DemoRun.started     # the player's-eye transcript: every line, as shown
      DemoRun.log("SAY m#{$game_map&.map_id}: #{message.to_s.gsub(/\s+/, ' ')}")
      if Act1.snap_next_say                          # a scene's first line: the shot once the text is drawn
        Act1.snap_next_say = false
        orig = block
        shot = false
        block = proc {
          if !shot && msgwindow && !(msgwindow.busy? rescue false)
            shot = true
            Act1.snap("say")
          end
          orig&.call
        }
      end
    end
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
      elsif ENV["RB_SPLIT"] == "rush" && (i = commands.index { |c| c.to_s =~ /\ARush Plate Vault/ })
        pick = i                                   # Ch4's split, the other half
      elsif !ENV["RB_PICK"].to_s.empty? && (i = commands.index { |c| c.to_s =~ Regexp.new(ENV["RB_PICK"]) })
        pick = i                                   # the other branches: RB_PICK="Cover for Reid|Market Gates" (a regexp)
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
      raise Act1::GameOverStop, Act1.game_over.to_s if Act1.respond_to?(:game_over) && Act1.game_over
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
             "CH=#{$game_variables[102]} RB1=#{$game_variables[150]} RB2=#{$game_variables[151]} RB3=#{$game_variables[152]} RB4=#{$game_variables[153]} AUD=#{$game_variables[313]} S195=#{$game_switches[195] ? 1 : 0} " \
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

    # A touch warp to another map that is not where you are going is walked round, as a player would (the Foundry's
    # Mould Floor lands you beside the ladder back up); only if there is no other way is it walked over.
    def w_plan1(goals)
      st = [$game_player.x, $game_player.y]
      return [[], st] if goals.key?(st)
      off = {}
      $game_map.events.each_value do |e|
        next if !e.list || ![1, 2].include?(e.trigger) || goals.key?([e.x, e.y])
        away = e.list.any? do |cm|
          (cm.code == 201 && cm.parameters[0] == 0 && cm.parameters[1] != $game_map.map_id) ||
            ([355, 655].include?(cm.code) && cm.parameters[0].to_s =~ /player_new_map_id\s*=\s*(\d+)/ && $1.to_i != $game_map.map_id)
        end
        off[[e.x, e.y]] = true if away
      end
      r = off.empty? ? nil : w_plan2(goals, st, off)
      return r || w_plan2(goals, st, {})
    end

    def w_plan2(goals, st, off)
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
          next if !n || prev.key?(n) || off[n]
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
            ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*#{to}\b/)   # 655: a later line of the script
        end
        next if !hit
        if e.trigger == 0
          g.merge!(w_around(e.x, e.y, :use)) { |_k, a, _b| a }
          g[[e.x, e.y]] ||= [:usehere, nil] if e.through || e.character_name.to_s == ""
        elsif (e.through || (e.character_name.to_s == "" && e.tile_id.to_i == 0)) && ENV["ACT1_FROM"].to_s =~ /\A(act2|rb(1[6-9]|2\d))\z/
          g[[e.x, e.y]] = [:here, nil]   # a strip with no sprite runs when stood on (Acts II-III: the roads' edge warps)...
          ed = (e.x == 0) ? 4 : (e.x == $game_map.width - 1) ? 6 : (e.y == 0) ? 8 : (e.y == $game_map.height - 1) ? 2 : nil
          if ed                          # ...or, on a solid edge tile, when walked into from inside the map
            dx, dy = W_DIRS[ed]
            g[[e.x - dx, e.y - dy]] = [:touch, ed]
          end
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
      return log("RESULT checkpoint #{tag}: not saved (RB_NOSAVE: a branch walk keeps the chain's saves as they are)") if ENV["RB_NOSAVE"] == "1"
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
      log("reboot ch1 walk boot ok; from=#{from.empty? ? 'NEW GAME' : from}")
      Graphics.transition(0)
      w_names                         # the installer's switch / variable names (System.rxdata in a shipped game)
      if %w[ch2 ch3 ch4 act2].include?(from)   # a chapter's end save, loaded as a player would
        Game.load(SaveData.read_from_file({ "ch2" => Act1::CHAIN_END, "ch3" => Act1::CHAIN2_END, "ch4" => Act1::CHAIN3_END,
                                            "act2" => Act1::CHAIN4_END }[from]))
        $game_system.map_interpreter.setup(nil, 0) if $game_system.map_interpreter.running?
        $map_factory.setup($game_map.map_id)
        $game_player.center($game_player.x, $game_player.y)
      elsif from.empty?
        Game.start_new                # PrismfallMaps.apply_start_position: the Dovetail's deck
        # New Game itself turns S195 on (Core 053 NEW_GAME, the cut-over of 2026-12-22); nothing is set by hand here
        rb = $game_map.events.values.count { |e| e.name.start_with?("RB ") }
        log("RESULT New Game: S195=#{$game_switches[195] ? 1 : 0}, map #{$game_map.map_id}, #{rb} of its events are the new story's")
        raise "New Game started the old story" if !$game_switches[195]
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
      $PokemonSystem.givenicknames = 1 if ENV["RB_REAL"] == "1" && $PokemonSystem.respond_to?(:givenicknames=)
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
      return g_only(ENV["ACT1_GYM"].to_i) if ENV["ACT1_GYM"].to_i > 0     # one gym's puzzle rooms alone (040_GymPuzzles.rb)
      if !from.empty? && it.running? && it.instance_variable_get(:@map_id) != $game_map.map_id
        log("RESULT WARN the #{from} save carried another map's running event list (map #{it.instance_variable_get(:@map_id)}): cleared (re-test only)")
        it.setup(nil, 0)
      end
      w_run(30) { false }
      order = %w[rb0 rb1 rb2 rb3 rb4 rb5 rb6 rb7 rb8 rb9 rb10 rb11 rb12 rb13 rb14 rb15]
      more = (from == "act2" || from =~ /\Arb(1[6-9]|[23]\d)\z/) ? Act1::MORE_LEGS : []   # Acts II-III (030), IV-V (050)
      order += more
      start = from.empty? ? 0 : ({ "ch2" => order.index("rb5"), "ch3" => order.index("rb9"), "ch4" => order.index("rb12"),
                                   "act2" => order.index("rb16") }[from] || order.index(from))
      upto = ENV["ACT1_UNTIL"].to_s          # ACT1_UNTIL=rb4: stop after that stretch (Chapter 1 only)
      last = upto.empty? ? order.length - 1 : order.index(upto)
      order[start..last].each do |c|
        begin
          send("w_#{c}")
        rescue Act1::GameOverStop => e         # the story ended the game (050): the walk ends there, with its summary
          log("RESULT THE WALK ENDS AT A GAME OVER (#{e.message}) in leg #{c}: #{w_state}")
          w_done45 if respond_to?(:w_done45, true)
          self.auto = false
          stop
          log("done")
          return
        end
        if c == "rb8" && (from.empty? || from == "ch2" || from =~ /\Arb[5-8]\z/) && !side? && ENV["RB_TESSA"].to_s.empty?
          log("RESULT REBOOT CH2 DONE: #{w_state} battles=#{Act1.battles.length} secs=#{(System.uptime - @t0).round}")
          ok = Game.save(Act1::CHAIN2_END)
          log("RESULT chain save: #{Act1::CHAIN2_END} saved=#{ok} #{w_state}")
        end
        if c == "rb11" && !side? && (from.empty? || from =~ /\Ach[23]\z/ || from =~ /\Arb([5-9]|1[01])\z/) && ENV["RB_TESSA"].to_s.empty?
          ok = Game.save(Act1::CHAIN3_END)
          log("RESULT chain save: #{Act1::CHAIN3_END} saved=#{ok} #{w_state}")
        end
        next if c != "rb4" || !from.empty? || side?
        log("RESULT REBOOT CH1 DONE: #{w_state} battles=#{Act1.battles.length} choices=#{Act1.choices.length} " \
            "maps=#{Act1.maps.length} secs=#{(System.uptime - @t0).round}")
        ok = Game.save(Act1::CHAIN_END)   # only a walk from New Game writes the chain's end save (as a player saves)
        log("RESULT chain save: #{Act1::CHAIN_END} saved=#{ok} #{w_state}")
      end
      if !more.empty?                      # Acts II-III: its own summary; Act I's chain saves are left alone
        w_run(60, 60) { true }
        self.auto = false
        stop
        log("done")
        return
      end
      if !upto.empty? && upto != order.last
        log("RESULT ACT I walked to the end of #{upto}: #{w_state} badges=#{Prismfall.badge_count} battles=#{Act1.battles.length} " \
            "choices=#{Act1.choices.length} maps=#{Act1.maps.length} secs=#{(System.uptime - @t0).round}")
        w_run(60, 60) { true }
        self.auto = false
        stop
        log("done")
        return
      end
      log("RESULT REBOOT ACT I DONE: #{w_state} battles=#{Act1.battles.length} choices=#{Act1.choices.length} " \
          "maps=#{Act1.maps.length} secs=#{(System.uptime - @t0).round}")
      # a chapter's checkpoints come from a walk that started at the chapter before's end save, so a walk resumed from
      # one of them is still one player's game
      if !side? && ENV["RB_TESSA"].to_s.empty? && ENV["RB_SPLIT"].to_s.empty? && (from.empty? || from =~ /\Ach[234]\z/ || from =~ /\Arb\d+\z/)
        ok = Game.save(Act1::CHAIN4_END)
        log("RESULT chain save: #{Act1::CHAIN4_END} saved=#{ok} #{w_state}")
      end
      w_run(60, 60) { true }
      self.auto = false
      stop
      log("done")
    end


    #--- the Dovetail: the cabin, then Edda at the rail -----------------------------
    def w_rb0
      w_wait("the cabin (RB Wake-up)") { $game_map.map_id == 110 && w_selfsw("RB Wake-up") == true }
      w_go(109)
      w_wait("Edda at the rail (V150 1)") { $game_variables[150] >= 1 }
      w_go(100)
      w_wait("the pier arrival (V150 2)") { $game_variables[150] >= 2 }
    end

    #--- Ferrow's Landing: the starter, Reid on the pier -------------------------------
    def w_rb1
      w_save("rb1")
      w_go(103)
      w_do("RB Professor Larch", :use)
      w_want("the starter (V150 3, S103)") { $game_variables[150] >= 3 && $game_switches[103] && $player.party.length >= 1 }
      w_go(100)
      if side?
        w_do("RB Harbor Master", :use)
        w_want("#3 the storm-logs started") { pfm?(:sq03_storm_logs_started) }
        w_do("RB Closed case", :use)
        w_want("#7 the closed case") { pfm?(:sq07_tessa_porch_found) }
      end
      w_do("RB Pier steps 2", :here)
      w_wait("Reid on the pier (V150 4)") { $game_variables[150] >= 4 }
    end

    #--- the Strand Road to Saltmere: Tessa on the Mile -----------------------------------
    def w_rb2
      w_save("rb2")
      w_go(520)
      w_do("RB Road check 3", :here)
      w_wait("Tessa on the road (V150 5)") { $game_variables[150] >= 5 }
      if ENV["RB_REAL"] == "1" && ENV["RB_TRAINERS"] != "0"   # the thorough player goes north first, as Larch says:
        w_go(521)                                                # Windfall Row (its trainers and grass), to the cordon and back
        w_go(520)
      end
      if side?
        w_do("RB Storm-Log 1", :use)
        3.times { |i| w_do("RB Wooloo #{i + 1}", :use) }
        w_do("RB Shepherd", :use)
        w_want("#5 the Wooloo home, the Silk Scarf") { pfm?(:sq05_wooloo_done) && $bag.has?(:SILKSCARF) }
        w_go(521)
        w_do("RB Juno", :use)
        w_want("J0 Juno") { pfm?(:ch1_juno_j0_done) }
        w_do("RB Orchard Heracross", :use)
        w_want("#8 the Heracross driven off") { pfm?(:sq08_heracross_driven) }
        w_go(520, 527)
        # the Lost Thread cove (the log by the Tide-rock, the crate, the rubbing) is out of the water only at night:
        # a side walk runs with ACT1_HOUR=22
        w_do("Tide-rock", :use)                  # at night: "you can squeeze past it"
        w_do("RB Storm-Log 2", :use)
        w_do("RB Waxed crate", :use)
        w_do("RB Charcoal rubbing", :use)
        w_want("#6 the Lost Thread (Black Glasses, the rubbing)") { $bag.has?(:BLACKGLASSES) && pfm?(:sq06_lost_thread_rubbing) }
        w_go(528)
        w_do("RB Storm-Log 3", :use)
      end
      w_go(527, 528, 140)
    end

    #--- Saltmere harbour and the sea cave ---------------------------------------------------
    def w_rb3
      w_save("rb3")
      if side?                                    # #10: the baker's pie thief, market -> Old Town -> the breakwater
        w_do("RB Saltmere Baker", :use)
        w_go(147)
        w_do("RB Nickit Stop 1", :use)
        w_go(140)                                 # Old Town has no way straight onto the harbour
      end
      w_go(146)
      if side?
        w_do("RB Nickit Final", :use)
        w_want("#10 the Nickit caught or beaten") { pfm?(:sq10_nickit_beaten) }
      end
      w_wait("Orin on the harbour (V150 6)") { $game_variables[150] >= 6 }
      # the standoff's strips stand either side of the cave mouth: walk to the nearer, and stop as the scene ends (the
      # mouth beside them leads into the cave once the tide is out)
      w_drive("the standoff") do
        if $game_variables[150] >= 7
          { [$game_player.x, $game_player.y] => [:here, nil] }
        else
          $game_map.events.values.select { |e| e.name.start_with?("RB Standoff") }.to_h { |e| [[e.x, e.y], [:here, nil]] }
        end
      end
      w_settle
      w_wait("the standoff, the tide out (V150 7)") { $game_variables[150] >= 7 && Prismfall::Tide.open? }
      w_go(149)
      w_do("RB Tide Stone", :use)
      w_want("the Tide Stone (V150 8, :ch1_tide_stone)") { $game_variables[150] >= 8 && !Prismfall::Choices.get(:ch1_tide_stone).nil? }
    end

    #--- Gym 1 and the road north --------------------------------------------------------------
    def w_rb4
      w_save("rb4")
      w_go(146)
      if side?
        w_do("RB Storm-Log 4", :use)
        w_want("all four storm-logs") { pfm_count(:sq03_logs_found) >= 4 }
      end
      w_go(140)
      if side?
        w_do("RB Saltmere Baker", :use)
        w_want("#10 the Amulet Coin") { pfm?(:sq10_nickit_done) && $bag.has?(:AMULETCOIN) }
      end
      w_go(147)
      if side?
        w_do("RB Octave Wren", :use)
        w_want("Octave #1 (a Leaf Stone banked)") { pfm?(:octave_1_done) && Prismfall::Reboot.octave_banked[1] == :LEAFSTONE }
      end
      w_go(150, 154)
      w_do("Curtain rope", :use)
      w_do("Dorian", :use)
      w_want("Gym 1 (badge 1, V150 9)") { $player.badge_count >= 1 && $game_variables[150] >= 9 }
      w_go(150, 147, 140, 541)
      w_do("RB Saltings check 3", :here)
      w_wait("Tessa's road check, Chapter 2 (V102 2)") { $game_variables[102] >= 2 }
      if side?                                    # back down the coast to hand the logs in
        w_go(140, 528, 527, 520, 100)
        w_do("RB Harbor Master", :use)
        w_want("#3 the storm-logs handed in, the Mystic Water") { pfm?(:sq03_storm_logs_done) && $bag.has?(:MYSTICWATER) }
      end
    end

    #--- Chapter 2: the Weavers' Road ---------------------------------------------------------------
    def w_rb5
      w_save("rb5")
      w_go(541) if $game_map.map_id != 541
      if side?
        w_do("RB Salt-Pan Warden", :use)
        w_want("#9 the salt-pans (TM18 Rain Dance)") { pfm?(:sq09_salt_pans_done) && $bag.has?(:TM18) }
        if $bag.has?(:SALTMEREHARBOURKEY)        # :ch1_tide_stone :turned_in
          w_do("RB Wreckers' cache", :here)
          w_want("the wreckers' cache") { pfm?(:sq_wreckers_cache_opened) && $bag.has?(:HEARTSCALE) }
        else
          log("RESULT the wreckers' cache stays shut (no Harbour Office key: :ch1_tide_stone=#{Prismfall::Choices.get(:ch1_tide_stone).inspect})")
        end
      end
      w_go(552)
      if side?
        w_do("RB Dye Merchant", :use)
        w_want("#13 the snagged wagon (Shed Shell, TM89 U-turn)") { pfm?(:sq13_snagged_wagon_done) && $bag.has?(:SHEDSHELL) && $bag.has?(:TM89) }
      end
      w_go(540, 524)
      w_do("RB Tamsin", :use)                     # the clearing's strips play her scene on the way in
      w_want("Tamsin and Juno (#12 started)") { pfm?(:sq12_tamsin_met) }
      3.times { |i| w_do("RB Brood #{i + 1}", :use) }
      w_do("RB Tamsin", :use)
      w_want("#12 the broods home, the Loomhouse open (V151 1)") do
        $game_variables[151] >= 1 && $bag.has?(:SILVERPOWDER) && $bag.has?(:MOONSTONE)
      end
    end

    #--- Briarwick: Reid at the gate, then the Loomhouse doors close ---------------------------------
    def w_rb6
      w_save("rb6")
      w_go(120)
      w_do("RB Briarwick gate 3", :here)
      w_wait("Reid at the gate (V151 2)") { $game_variables[151] >= 2 }
      w_go(130)
      w_wait("Tessa's section: the shrine (V151 3)") { $game_variables[151] >= 3 && $game_map.map_id == 529 }
      w_settle
      w_want("playing as Tessa (Interlude 6)") { pf_interlude?(6) && $player.party.length == 4 }
    end

    #--- Tessa at the shrine: the ledger (unseen), or RB_TESSA=ambush --------------------------------
    def w_rb7
      w_save("rb7")
      # either way the scene ends in the Loomhouse lobby (130): drive until the map changes
      if ENV["RB_TESSA"] == "ambush"
        w_drive("walk straight up to the shrine", want_map: [130]) { { [18, 7] => [:here, nil] } }
      elsif ENV["RB_TESSA"] == "spotted"          # stand in the west patrol's lane until it turns and sees her
        w_to(8, 22)
        w_wait("spotted by the west patrol, the ambush, back in the lobby") { $game_map.map_id == 130 }
      else
        # Vex watches the shrine's column 20 (rows 10-12) and the patrols their own lanes (x 8, x 27): up the east
        # side of the clearing, along row 12 east of her, onto the crate
        w_to(22, 14)
        w_to(22, 11)
        w_drive("the ledger crate", want_map: [130]) { { [23, 10] => [:here, nil] } }
      end
      w_wait("back in the lobby (V151 4)") { $game_variables[151] >= 4 && $game_map.map_id == 130 && !pf_interlude? }
      w_settle
      w_want(":tessa_ch2 (#{ENV['RB_TESSA'] || 'ledger'})") do
        Prismfall::Choices.get(:tessa_ch2) == (ENV["RB_TESSA"].to_s.empty? ? :ledger : :ambush)
      end
      w_want("the player's own name and party back") { $player.name == "Wren" && $player.party.none? { |pk| pk.level == 27 && pk.isSpecies?(:FLAAFFY) } }
    end

    #--- Gym 2, then Briarwick's north gate ----------------------------------------------------------
    def w_rb8
      w_save("rb8")
      # Gym 2, the Canopy (puzzles/canopy.py: Joltik 1 > Joltik 2; the webs are walked by the router's throw model)
      w_go(131)
      w_do("Joltik 1")
      w_do("Joltik 2")
      w_do("Tamsin")
      w_want("Gym 2 (badge 2, V151 5)") { $player.badge_count >= 2 && $game_variables[151] >= 5 }
      w_go(130, 120)
      w_do("RB Hoar Road gate 3", :here)
      w_wait("the Hoar Road, Chapter 3 (V102 3)") { $game_variables[102] >= 3 }
    end

    #--- Chapter 3: the Hoar Road, the hailstorm, the dawn ridge ----------------------------------------
    def w_rb9
      w_save("rb9")
      w_go(566, 577, 570)
      w_wait("the hailstorm and the waystation night (V152 1)") { $game_variables[152] >= 1 && $game_map.map_id == 569 }
      w_settle
      if side?
        w_do("RB Sled-Pack Bench", :use)
        w_go(570)
        3.times { |i| w_do("RB Stray Snom #{i + 1}", :use) }
        w_go(569)
        w_do("RB Sled-Pack Bench", :use)
        w_want("#14 the sled-pack home (Never-Melt Ice)") { pfm?(:sq14_sled_pack_done) && $bag.has?(:NEVERMELTICE) }
      end
      w_go(570, 578)
      w_wait("the dawn ridge beside Mila (V152 2)") { $game_variables[152] >= 2 }
      w_settle
    end

    #--- down Rimewood and the Gullcry Cliffs into Ebbmouth: Marisol on the pier -------------------------
    def w_rb10
      w_save("rb10")
      w_go(562, 561, 564)                         # the cliffs' south half -> the caves -> the north half
      if side?
        w_do("RB Hooded Scout", :use)
        w_want("#17 Maren's scout (Black Sludge, the Smuggler's Pass)") { pfm?(:sq17_maren_scout_done) && $bag.has?(:SMUGGLERSPASS) }
      end
      w_go({ 561 => "North mouth" })
      if side?
        w_do("RB Cliff Watcher", :use)
        w_want("#15 the cliff nest (Heavy-Duty Boots, the Wattrel promised)") do
          pfm?(:sq15_cliff_nest_done) && $bag.has?(:HEAVYDUTYBOOTS) && pf_event_mon(:RB_GULLCRY_WATTREL) == :promised
        end
      end
      w_go(160)
      w_do("RB Marisol (pier)", :use)
      w_want("the pier dispute, the Tidelock open (V152 3)") { $game_variables[152] >= 3 }
      if side?
        w_do("RB Wharf Mechanic", :use)
        w_want("#16 the harbour cable (TM43 Volt Switch)") { pfm?(:sq16_harbor_cable_done) && $bag.has?(:TM43) }
        w_do("RB Open-Mat Coach", :use)
        w_want("#1 the dojo circuit") { pfm?(:sq01_dojo_circuit_open) }
        w_go(167)
        w_do("RB Dock Tough 1", :use)
        w_want("#4 the poachers (the rescued Velmoran Goldeen)") do
          pfm?(:sq04_poaching_pt1_done) && pf_event_mon(:RB_POACHED_GOLDEEN) == :gifted
        end
        w_go(160)
      end
    end

    #--- Gym 3 (puzzles/tidelock.py: practice gate > wheel; basins E > gate > E > W > C > the Race) -------------
    def w_rb11
      w_save("rb11")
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
      w_wait("Gym 3: badge 3, V152 4, Chapter 4") { $player.badge_count >= 3 && $game_variables[152] >= 4 && $game_variables[102] >= 4 }
      w_settle
      w_want("the old Chapter 4 left alone (CH4_STEP 0)") { $game_variables[124] == 0 }
      if side?
        w_want("the Wattrel arrives with the third seal") { pf_event_mon(:RB_GULLCRY_WATTREL) == :gifted }
      end
      w_go(160) if $game_map.map_id != 160
      if side? && pfm?(:sq09_salt_pans_done)
        w_do("RB Packet Skipper", :use)          # Board. -> Saltmere harbour
        w_want("the Coastal Packet to Saltmere") { $game_map.map_id == 146 }
      end
    end

    #--- Chapter 4: the Lock Road, Lumen, Harlan backstage ------------------------------------------------------
    def w_rb12
      w_save("rb12")
      w_go(160) if $game_map.map_id != 160
      w_go(580, 592, 590, 581, 595, 594, 593, 582, 180)
    end

    def w_rb13
      w_save("rb13")
      if side?
        w_go(183)
        w_do("RB Arcade Floor Manager", :use)
        3.times { |i| w_do("RB Arcade Rotom #{i + 1}", :use) }
        w_do("RB Arcade Floor Manager", :use)
        w_want("#18 the Arcade's Rotom (Light Clay)") { pfm?(:sq18_arcade_rotom_done) && $bag.has?(:LIGHTCLAY) }
        w_go(180)
      end
      w_do("RB Gym gate", :touch)                # shut: Rook's up the Spire (the strip turns you back)
      w_want("the Circuit Gym shut before Harlan") { $game_map.map_id == 180 && $game_variables[153] == 0 }
      w_go(185, 186)
      w_do("RB Harlan", :use)
      w_want("Harlan and Zygarde 10% (V153 1)") { $game_variables[153] >= 1 }
    end

    #--- Gym 4 (puzzles/circuit.py: 190 node 5,9 > node 13,9; 191 node 6,15 > node 21,10 > node 11,10;
    #    192 dock > recall > turn c x2 > dock > recall; 193 splice) ------------------------------------------------
    def w_rb14
      w_save("rb14")
      w_go(185, 180, 190)
      w_do("Node 5,9"); w_do("Node 13,9")
      w_go(191)
      w_do("Node 6,15"); w_do("Node 21,10"); w_do("Node 11,10")
      w_go(192)
      sock = [[7, 16], [8, 17]]
      w_do("Socket", from: sock); w_do("Socket", from: sock)
      w_do("Node 17,16"); w_do("Node 17,16")
      w_do("Socket", from: sock); w_do("Socket", from: sock)
      w_go(193)
      w_do("Splice node")
      w_do("RB Rook")
      w_want("Gym 4 (badge 4, V153 2)") { $player.badge_count >= 4 && $game_variables[153] >= 2 }
      w_go(192, 191, 190, 180)
      w_wait("the blackout and the split (V153 3)") { $game_variables[153] >= 3 }
      w_settle
      w_want(":ch4_lumen_split (#{ENV['RB_SPLIT'] || 'hold_square'})") do
        Prismfall::Choices.get(:ch4_lumen_split) == (ENV["RB_SPLIT"] == "rush" ? :rush_vault : :hold_square)
      end
    end

    #--- the vault, the night, the morning, the end of Act I -------------------------------------------------------
    def w_rb15
      w_save("rb15")
      w_do("RB League Field Medic", :use) if side?
      w_drive("the Spire's service lift", 30000, want_map: [952]) { { [85, 13] => [:here, nil] } }
      w_wait("the vault, the tag battle beside Rook, the night over") { pfm?(:rb_ch4_night_over) && $game_map.map_id == 182 }
      w_settle
      w_wait("Reid in the Center") { pfm?(:rb_ch4_reid_bench) }
      w_go(180)
      w_wait("the morning: Roman, Orin's airship, Tessa; END OF ACT I (V101 2, V102 5)", 30000) do
        $game_variables[153] >= 4 && $game_variables[101] >= 2 && $game_variables[102] >= 5
      end
      w_settle
      w_want("the Brass Road west open") { w_exits(612).length > 0 }
    end

    # RB_SIDE=1: the side content too (#3, #5, #7, #8, J0, Octave #1); such a walk writes no chain save
    def side?; return ENV["RB_SIDE"] == "1"; end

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
          if ENV["RB_BLIND"] == "1"
            q = (Prismfall::MainQuest.current rescue {}) || {}
            DemoRun.log("BLIND map #{m[0]} \"#{(pbGetMapNameFromId(m[0]) rescue '?')}\" | objective: #{q[:heading]} / #{q[:title]}: #{q[:text]}")
            Act1.snap_at = @act1_tick + 40; Act1.snap_label = "arrive"
          end
        end
        @act1_map = m
        if Act1.snap_at && @act1_tick >= Act1.snap_at
          Act1.snap(Act1.snap_label); Act1.snap_at = nil
        end
        if ENV["RB_BLIND"] == "1" && @act1_tick % 300 == 0
          q = (Prismfall::MainQuest.current rescue {}) || {}
          t = "#{q[:title]}: #{q[:text]}"
          DemoRun.log("BLIND objective now: #{q[:heading]} / #{t}") if t != @blind_obj && @blind_obj
          @blind_obj = t
        end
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
        Act1.snap_next_say = true if ENV["RB_BLIND"] == "1"
        DemoRun.log("  run ev=#{event_id} map=#{map_id || $game_map&.map_id} len=#{list.length} " \
                    "(#{($game_map.events[event_id].name rescue '-').inspect}) #{first&.parameters&.first.to_s[0, 50].inspect}")
      end
      act1_setup(list, event_id, map_id)
    end
  end

  class Battle
    alias act1_pbCommandPhase pbCommandPhase unless method_defined?(:act1_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto && ENV["RB_REAL"] != "1"      # RB_REAL=1: the battle is fought (020_RealBattles.rb)
        names = (@opponent || []).map { |t| "#{t.trainer_type}/#{t.name}/#{t.version rescue '?'}" }
        names = ["wild #{(@battlers[1].pokemon.species rescue '?')}"] if names.empty?
        DemoRun.log("RESULT battle (auto-won) vs #{names.join(' + ')} on map #{$game_map&.map_id}")
        if ENV["RB_BLIND"] == "1"
          mine = ($player.party.map { |pk| "#{pk.speciesName} #{pk.level}" }.join(", ") rescue "?")
          foes = (@battlers.each_with_index.select { |b, i| b && i.odd? }.map { |b, _i| "#{b.pokemon.speciesName} #{b.level}" }.join(", ") rescue "?")
          foe_party = ((@opponent || []).each_with_index.map { |_t, i| pbParty(1).compact.map { |pk| "#{pk.speciesName} #{pk.level}" } }.first.join(", ") rescue "?")
          DemoRun.log("BLIND battle: party [#{mine}] vs on field [#{foes}] foe party [#{foe_party}] cap #{(Prismfall.level_cap rescue '?')}")
          Act1.snap("battle")
        end
        Act1.battles << names
        20.times { @scene.pbUpdate rescue Graphics.update }
        @decision = 1
        return
      end
      act1_pbCommandPhase
    end
  end
end

# Acts II-III's legs (rb16-rb23; ACT1_FROM=act2) and Gyms 5-12's puzzle rooms
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/030_RebootActs23.rb" if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk")
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/040_GymPuzzles.rb" if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk")
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/050_RebootActs45.rb" if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk")
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/060_RebootRuin.rb" if ENV["RB_RUIN"] == "1"
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/080_GymSolved.rb" if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk")
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/090_RoadRooms.rb" if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk")
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/070_GymBlind.rb" if ENV["DEMO_PLAN"].to_s.start_with?("rbch1walk") && ENV["RB_BLIND_GYMS"] == "1"
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/095_EarlyFaces.rb" if ENV["RB_EARLY"] == "1"
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/100_TippingPoint.rb" if ENV["RB_TIP"].to_s != ""
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/110_WhoYouBecome.rb" if ENV["RB_WYB"].to_s != ""
load (ENV["RB_KIT"] || "/home/claude/prismfall") + "/tools/harness/visual/rb_ch1/120_EveryScene.rb" if ENV["RB_SCENES"].to_s != ""      # RB_KIT: another worktree
load (ENV["RB_KIT"] || "/home/claude/prismfall") + "/tools/harness/visual/rb_ch1/130_FestivalWeb.rb" if ENV["RB_WEB"].to_s != ""      # RB_KIT: another worktree
# RB_REAL=1: every battle is fought, not auto-won (the Act I difficulty walk)
load "/home/claude/prismfall/tools/harness/visual/rb_ch1/020_RealBattles.rb" if ENV["RB_REAL"] == "1"
