#===============================================================================
# Gyms 5-12 walked through their puzzle rooms on a story-reboot save, door to Warden (Claude, 2026-12-18).
# Loaded by 010_RebootCh1Walk.rb. Each gym is played with the solution its proof finds on the built maps
# (mapgen/puzzles/dig.py, infirmary.py, foundry.py, pit.py, heartgarden.py, lakehall.py, galepost.py, reflection.py):
# the player walks to each device, uses it with the menu choices the route needs, pushes what it pushes and rides what
# it rides. Nothing is set by hand: a room counts as solved only when its own door lets the player through.
#
#   Acts II-III's walk (ACT1_FROM=act2) plays each gym this way; RB_PUZZLES=0 sets the player down in the arena instead.
#   One gym alone, from the save at the start of its chapter:
#     ACT1_GYM=8 ACT1_FROM=rb19 ACT1_FAST=300 bash tools/harness/visual/intro/run_intro.sh --capture \
#       $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
#   (gym 5 rb16, 6 rb17, 7 rb18, 8 rb19, 9 rb20, 10 rb21, 11 rb22, 12 rb23)
#
# The routes below are the proofs' own; regenerate them when a gym's maps change:
#   cd mapgen && python3 -I puzzle_check.py                  (every proof and its shortest solution)
#   python3 -I -c "from puzzles import lakehall; print(lakehall.concrete_route(311))"
#===============================================================================
module Act1
  class << self; attr_accessor :queue; end
  # Gym 8 (pit.py): U/D/L/R a step, u/d/l/r face that way and use (a push or a bell)
  PIT = {
    "271w" => "LLLLLULUUURUULLLLUUUUUUURRUUUu",
    "271e" => "RRRRRRRUUUUUUUUULLLLUUUUUUUUUUUUUURRDRr",
    "272"  => "LLUURUULUULLLLLLuUuULRuRRRRRRRUURLLLLLLLDLuDRRRRRRRRRURRRRRRUDDDDRuUuULRRUULLUULDDDRDRuLLLLLLLLRRUULLu",
    "273"  => "LUUULLUUUULUrRrRrUUUUUDDLLLULUUUrRURRRRD"
  }
  # Gym 9 (heartgarden.py): the spigots to water, in order
  WATER = { 290 => ["Spigot P0"], 291 => ["Spigot P2", "Spigot P6"],
            292 => ["Spigot A1", "Spigot A1", "Spigot A1", "Spigot A4", "Spigot B2", "Spigot B2", "Spigot B4"] }
  # Gym 10 (lakehall.concrete_route): stand here, then slide that way; [X] is a push facing X
  ICE = {
    310 => [[10, 11, "U"], [10, 7, "R"], [13, 7, "U"], [13, 6, "L"], [11, 6, "U"]],
    311 => [[14, 17, "U"], [14, 12, "R"], [19, 12, "U"], [19, 10, "L"], [17, 10, "U"], [17, 8, "L"], [10, 8, "D"], [10, 13, "L"],
            [9, 13, "D"], [9, 16, "R"], [11, 16, "U"], [11, 10, "L"], [9, 10, "D"], [9, 11, "R"], [13, 11, "U"], [13, 10, "R"], [14, 10, "U"]],
    312 => [[14, 17, "U"], [14, 10, "L"], [9, 10, "U"], [9, 9, "R"], [12, 9, "D"], [12, 11, "[R]"], [12, 11, "L"], [9, 11, "D"],
            [9, 16, "R"], [19, 16, "U"], [19, 12, "[U]"], [19, 12, "U"], [19, 9, "L"], [17, 9, "U"], [17, 8, "R"], [18, 8, "U"]]
  }
  # Gym 11 (galepost.py): 331's lanes (step on) and vanes (use); 332's pushes [stand, facing], rides, chute and vane
  G331 = [[11, 20, :touch], [24, 22, :use], [18, 20, :touch], [3, 19, :use], [6, 18, :touch], [11, 9, :touch],
          [24, 8, :use], [18, 9, :touch], [10, 11, :touch], [18, 20, :touch], [3, 19, :use], [6, 18, :touch],
          [11, 9, :touch], [20, 7, :touch]]
  G332 = [[[8, 15], 6], [[10, 16], 8], [[10, 15], 8], [[13, 16], 4], [[12, 16], 4], [[10, 17], 8], [[10, 16], 8],
          [[10, 15], 8], :ride, [[12, 10], 6], [[13, 10], 6], :chute, :vaneN, [[11, 15], 4], [[10, 15], 4],
          [[9, 15], 4], [[9, 16], 6], [[10, 16], 6], [[11, 16], 6], [[12, 16], 6], :vaneN, :ride]
  # Gym 12 (reflection.py, door to door): one key press each; a press into a wall is a bump, which the mirror copies
  MIND = {
    350 => "UULLUUUUULUUUURRR",
    351 => "UUUUUULLLLLLLLLLLUUUURRRRURRUUULLLLLLDRRURUULUUURUURRRRR",
    352 => "UUUUUULLLLLLLLLLLUUUUURDLDLLLUUULLLULLRUUURUURRRRR"
  }
  # one gym alone: [the chapter's step variable, the step at which the gym is open, where to stand in its town]
  GYM_AT = { 2 => [151, 4, nil, nil, nil], 3 => [152, 3, nil, nil, nil], 4 => [153, 1, nil, nil, nil],   # Act I: from the save
             5 => [154, 2, 200, 20, 40], 6 => [155, 3, 220, 37, 33], 7 => [156, 1, 240, 21, 6], 8 => [157, 1, 260, 33, 17],
             9 => [158, 2, 280, 46, 54], 10 => [159, 1, 300, 37, 14], 11 => [160, 2, 320, 20, 16], 12 => [161, 0, 340, 34, 22],
             # Gyms 13-18 (080_GymSolved.rb): the step each gym opens at, and the town square before its door
             13 => [162, 1, 360, 64, 17], 14 => [163, 1, 380, 43, 18], 15 => [164, 3, 400, 40, 30],
             16 => [165, 2, 420, 21, 22], 17 => [166, 1, 440, 23, 22], 18 => [167, 0, 460, 30, 30] }
end

# a route's menu choices, in order (a bench's fill / pour / tip menu, a crucible's aim / pour, a chute's "Drop down?")
alias g_pbShowCommands pbShowCommands unless defined?(g_pbShowCommands)
def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
  if DemoRun.auto && commands && commands.length > 1 && Act1.queue && !Act1.queue.empty?
    pick = Act1.queue.shift
    DemoRun.log("route choice #{pick}: #{commands[pick].inspect} of #{commands.map(&:to_s).inspect} (map #{$game_map&.map_id})")
    12.times { Graphics.update }
    return pick
  end
  return g_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
end
public :pbShowCommands

class << DemoRun
  G_KEY = { "U" => 8, "D" => 2, "L" => 4, "R" => 6 }
  G_DIRS = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }

  # at rest: nothing running and the player on the same tile for a few frames (between two steps of an ice slide or a
  # wind lane nothing is "busy" for a frame, and a route read then is read from the middle of the slide)
  def g_idle
    40.times do
      w_run(1200, 2) { !w_busy? }
      at = [$game_map.map_id, $game_player.x, $game_player.y, $game_player.real_x, $game_player.real_y]
      still = true
      6.times do
        w_frame
        still = false if w_busy? || at != [$game_map.map_id, $game_player.x, $game_player.y, $game_player.real_x, $game_player.real_y]
      end
      return if still
    end
  end

  def g_state
    "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y}"
  end

  def g_solid?(x, y)
    return true if $game_map.events.values.any? { |e| e.x == x && e.y == y && !e.through && (e.character_name.to_s != "" || e.tile_id.to_i > 0) }
    return [2, 4, 6, 8].none? { |d| $game_map.passable?(x, y, d) }
  end

  # one move of a route: step onto a tile (:touch) or use the device on a tile from beside it (:use)
  def g_step(label, map, x, y, how, picks = [], to = nil)
    w_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
    Act1.queue = picks.dup
    if how == :touch && to.nil? && !g_solid?(x, y)
      g_touch(label, x, y)                                         # a lane mouth or a chute on this floor: it carries you
    else
      goals = if how != :touch then w_around(x, y, :use)
              elsif g_solid?(x, y) then w_around(x, y, :touch)      # a door: walked into from beside it
              else { [x, y] => [:here, nil] }
              end
      w_drive(label, 20000, want_map: (to ? [to] : nil)) { goals }
      w_settle
    end
    left = Act1.queue.to_a.dup
    Act1.queue = nil
    w_fail("#{label}: ended on map #{$game_map.map_id}, not #{to}") if to && $game_map.map_id != to
    w_fail("#{label}: #{left.length} menu choice(s) of the route were never asked for") if !left.empty?
    log("RESULT gym #{label}: #{g_state}")
  end

  # step onto a touch tile that carries you somewhere on the same floor (a wind lane, a chute): walk there one step
  # at a time, round every other touch tile, and wait out the ride
  def g_touch(label, x, y)
    400.times do
      g_idle
      start = [$game_player.x, $game_player.y]
      blocked = {}
      $game_map.events.each_value do |e|
        next if e.x == x && e.y == y
        blocked[[e.x, e.y]] = true if (!e.through && (e.character_name.to_s != "" || e.tile_id.to_i > 0)) || [1, 2].include?(e.trigger)
      end
      first = { start => nil }
      q = [start]
      dir = nil
      until q.empty? || dir
        c = q.shift
        G_DIRS.each do |d, (dx, dy)|
          n = [c[0] + dx, c[1] + dy]
          next if first.key?(n) || blocked[n] || !$game_player.passable?(c[0], c[1], d)
          first[n] = first[c] || d
          (dir = first[n]; break) if n == [x, y]
          q << n
        end
      end
      w_fail("#{label}: no way to #{x},#{y} from #{start.join(',')} round the other touch tiles") if !dir
      last = (start[0] + G_DIRS[dir][0] == x && start[1] + G_DIRS[dir][1] == y)
      $game_player.move_generic(dir)
      w_run(600, 2) { !w_busy? }
      next if !last
      g_idle
      return
    end
    w_fail("#{label}: never got onto #{x},#{y}")
  end

  # key presses: an upper-case letter is a step (or a bump), a lower-case one faces that way and uses
  def g_keys(label, route, stop_on_map_change = true)
    map0 = $game_map.map_id
    route.each_char.with_index do |ch, i|
      g_idle
      break if stop_on_map_change && $game_map.map_id != map0
      $PokemonMap.strengthUsed = true if $PokemonMap     # Strength is out (HM04, the Excavator Foreman's, after Gym 5)
      d = G_KEY[ch.upcase]
      if ch == ch.upcase
        $game_player.move_generic(d)
        w_run(600, 2) { !w_busy? }
      else
        $game_player.turn_generic(d)
        w_run(10, 2) { true }
        Act1.press = DemoRun.frame + 1
        w_run(900, 30) { !w_busy? }
      end
    end
    g_idle
    log("RESULT gym #{label}: #{route.length} keys, #{g_state}")
  end

  # walk to a tile over plain floor only (never across ice, which would slide)
  # Walk to (tx, ty). The route is searched once and followed; it's searched again only if the player isn't on it (a wild
  # battle's step, an event in the way). Searching at every step took minutes on a 150-tile road.
  def g_floor_to(tx, ty, limit = 3000)
    f = 0
    path = nil                                       # cell => the direction to take from it
    stuck = 0
    loop do
      g_idle
      here = [$game_player.x, $game_player.y]
      return true if here == [tx, ty]
      path = nil if path && (!path.key?(here) || stuck > 0)
      if !path
        from = { here => nil }
        q = [here]
        until q.empty? || from.key?([tx, ty])
          c = q.shift
          G_DIRS.each do |d, (dx, dy)|
            n = [c[0] + dx, c[1] + dy]
            next if from.key?(n) || !$game_player.passable?(c[0], c[1], d)
            next if $game_map.terrain_tag(n[0], n[1]).ice && n != [tx, ty]
            from[n] = [c, d]
            q << n
          end
        end
        return false if !from.key?([tx, ty])
        path = {}
        n = [tx, ty]
        while from[n]
          c, d = from[n]
          path[c] = d
          n = c
        end
      end
      $game_player.move_generic(path[here])
      g_idle
      stuck = ([$game_player.x, $game_player.y] == here) ? stuck + 1 : 0
      f += 1
      return false if f > limit || stuck > 20
    end
  end

  def g_ice(mid)
    Act1::ICE[mid].each_with_index do |(x, y, mv), i|
      if $game_player.x != x || $game_player.y != y
        w_fail("#{mid} move #{i + 1}: cannot reach #{x},#{y} from #{$game_player.x},#{$game_player.y}") if !g_floor_to(x, y)
      end
      d = G_KEY[mv.delete("[]")]
      if mv.start_with?("[")
        $game_player.turn_generic(d)
        w_run(10, 2) { true }
        Act1.press = DemoRun.frame + 1
        w_run(900, 40) { !w_busy? }
      else
        $game_player.move_generic(d)
        w_run(900, 8) { !w_busy? }
      end
      g_idle
      if ENV["G_DEBUG"] == "1"
        px, py = $game_player.x, $game_player.y
        col = (py - 4..py + 1).map { |yy| "#{yy}:#{$game_map.terrain_tag(px, yy).id}#{$game_map.passable?(px, yy, 8) ? '' : 'x'}" }.join(" ")
        evs = $game_map.events.values.select { |e| (e.x - px).abs + (e.y - py).abs <= 2 }.map { |e| "#{e.name}@#{e.x},#{e.y} thr=#{e.through}" }.join(" | ")
        log("  ice #{mid} move #{i + 1} #{mv} from #{x},#{y}: at #{px},#{py} col #{col} near: #{evs}")
      end
    end
    log("RESULT gym #{mid} ice route done: #{g_state} falls=#{$game_variables[350]} S350-352=#{(350..352).map { |n| $game_switches[n] ? 1 : 0 }.join}")
  end

  # a room's trainers first (they walk up when they see you, which a step-by-step proof does not model), then out of
  # the room and back in, so the puzzle stands on its marks; then onto the route's first tile
  def g_trainers(mid, back_to, ax, ay)
    $game_map.events.values.select { |e| e.name =~ /\ATrainer\(/ }.sort_by(&:id).each do |e|
      next if $game_self_switches[[mid, e.id, "A"]]
      w_drive("#{mid} trainer at #{e.x},#{e.y}", 12000) { w_around(e.x, e.y, :use) }
      w_settle
    end
    w_go(back_to)
    w_go(mid)
    w_to(ax, ay, "#{mid}: the route's first tile")
    w_fail("#{mid}: not on the route's first tile #{ax},#{ay}") if [$game_player.x, $game_player.y] != [ax, ay]
  end

  #--- Gym 5, the Dig (sun hardens, shade sinks) ---------------------------------------------------------------------
  def g_gym5
    g_step("5 the Dig's door", 200, 8, 38, :touch, [], 210)
    g_step("5 210 the entrance drop", 210, 10, 9, :touch, [], 212)
    g_step("5 212 the cellar ladder", 212, 14, 22, :touch, [], 211)
    g_step("5 211 drop into lane c", 211, 5, 8, :touch, [], 212)
    g_step("5 212 ladder Hc", 212, 22, 12, :touch, [], 211)
    g_step("5 211 mirror M2 (1)", 211, 25, 12, :use, [0])
    g_step("5 211 mirror M2 (2)", 211, 25, 12, :use, [0])
    g_step("5 211 drop into lane b", 211, 22, 20, :touch, [], 212)
    g_step("5 212 ladder Hb", 212, 18, 20, :touch, [], 211)
    g_step("5 211 up to the arena", 211, 14, 2, :touch, [], 213)
  end

  #--- Gym 6, the Infirmary (dose makes the cure) --------------------------------------------------------------------
  def g_gym6
    g_step("6 the door", 220, 37, 29, :touch, [], 230)
    g_step("6 230 bench: fill 3", 230, 6, 9, :use, [0, 6])
    g_step("6 230 funnel <- 3", 230, 14, 9, :use, [0])
    g_step("6 230 up", 230, 10, 4, :touch, [], 231)
    g_step("6 231 bench: four from three and five", 231, 7, 14, :use, [1, 3, 4, 3, 1, 3, 6])
    g_step("6 231 funnel <- 5 (4)", 231, 14, 10, :use, [1])
    g_step("6 231 up", 231, 14, 4, :touch, [], 232)
    g_step("6 232 bench: 1 in the 3, 5 full", 232, 3, 10, :use, [0, 2, 0, 2, 6])
    g_step("6 232 cross 1, socket A <- 3", 232, 13, 10, :use, [0])
    g_step("6 232 island refill", 232, 13, 16, :use)
    g_step("6 232 tray A: 5>3", 232, 15, 10, :use, [1, 4])
    g_step("6 232 cross 2, basin B <- 5 (2)", 232, 25, 10, :use, [1])
    g_step("6 232 back west (the fumes), fill 5", 232, 3, 10, :use, [1, 6])
    g_step("6 232 cross 1, island refill", 232, 13, 16, :use)
    g_step("6 232 cross 2, basin B <- 5 (7)", 232, 25, 10, :use, [1])
    log("RESULT gym 6 doses: flasks=#{$game_variables[330]}/#{$game_variables[331]} S330-334=#{(330..334).map { |i| $game_switches[i] ? 1 : 0 }.join}")
    g_step("6 232 the arena bridge", 232, 14, 4, :touch, [], 233)
  end

  #--- Gym 7, the Foundry (pour, quench, cast) -----------------------------------------------------------------------
  def g_gym7
    g_step("7 the doors", 240, 21, 2, :touch, [], 250)
    g_step("7 250 pour (lever)", 250, 7, 13, :use)
    g_step("7 250 quench (wheel)", 250, 17, 13, :use)
    g_step("7 250 up to the Pour Floor", 250, 12, 4, :touch, [], 251)
    g_step("7 pour K1 (X1)", 251, 5, 19, :use, [1])
    g_step("7 pour K2 (X2)", 251, 8, 19, :use, [1])
    g_step("7 quench X2 (Q2)", 251, 22, 20, :use)
    g_step("7 aim K3 (X3)", 251, 11, 19, :use, [0])
    g_step("7 pour K3 (X3)", 251, 11, 19, :use, [1])
    g_step("7 chute C1", 251, 14, 22, :touch, [0], 252)
    g_step("7 ladder H up", 252, 5, 14, :touch, [], 251)
    g_step("7 chute C2", 251, 23, 8, :touch, [0], 252)
    g_step("7 north ladder up", 252, 23, 3, :touch, [], 251)
    g_step("7 up to the arena", 251, 14, 2, :touch, [], 253)
  end

  #--- Gym 8, the Pit (every step you take, they take) ---------------------------------------------------------------
  def g_gym8
    w_go(270)
    w_go(271)
    g_trainers(271, 270, 14, 22)
    g_keys("8 271 west (the pillar)", Act1::PIT["271w"])
    w_fail("8 271: the West Pillar Bell is not rung (S344)") if !$game_switches[344]
    w_to(14, 22, "8 271: back to the foot of the room")
    g_keys("8 271 east (the rope lines)", Act1::PIT["271e"])
    w_fail("8 271: the East Rope-Line Bell is not rung (S340)") if !$game_switches[340]
    w_go(272)
    g_trainers(272, 271, 14, 22)
    g_keys("8 272 boulders and plates", Act1::PIT["272"])
    w_fail("8 272: the Central Ring Bell is not rung (S341)") if !$game_switches[341]
    w_go(273)
    g_trainers(273, 272, 10, 22)
    g_keys("8 273 the gauntlet", Act1::PIT["273"])
    w_fail("8 273: the plates are not held (S342)") if !$game_switches[342]
    w_go(274)
  end

  #--- Gym 9, the Heartgarden (water grows the way) ------------------------------------------------------------------
  def g_gym9
    w_path(283) if $game_map.map_id != 283
    w_go(290)
    [290, 291, 292].each do |mid|
      Act1::WATER[mid].each do |name|
        e = w_ev(name)
        w_fail("9 #{mid}: no spigot #{name}") if !e
        w_drive("9 #{mid} #{name}", 12000) { w_around(e.x, e.y, :use) }
        w_settle
        log("RESULT gym 9 #{mid} #{name}: V345=#{$game_variables[345]} S345-348=#{(345..348).map { |s| $game_switches[s] ? 1 : 0 }.join}")
      end
      w_go(mid + 1)
    end
  end

  #--- Gym 10, the Lake Hall (every crack once) ----------------------------------------------------------------------
  def g_gym10
    w_go(310)
    g_ice(310)
    w_go(311)
    g_ice(311)
    w_go(312)
    g_ice(312)
    w_go(313)
  end

  #--- Gym 11, the Gale Post (the wind carries) ----------------------------------------------------------------------
  def g_push(tx, ty, dir)
    w_to(tx, ty, "11 332: stand at #{tx},#{ty}") if [$game_player.x, $game_player.y] != [tx, ty]
    $game_player.turn_generic(dir)
    w_run(6, 2) { true }
    Act1.press = DemoRun.frame + 1
    w_run(900, 30) { !w_busy? }
  end

  def g_gym11
    g_step("11 the Gym door", 320, 20, 10, :touch, [], 330)
    g_step("11 330 the vane", 330, 8, 10, :use)
    g_step("11 330 the lane", 330, 10, 10, :touch)
    g_step("11 330 up", 330, 10, 4, :touch, [], 331)
    Act1::G331.each_with_index { |(x, y, how), i| g_step("11 331 move #{i + 1}", 331, x, y, how) }
    g_step("11 331 up", 331, 14, 4, :touch, [], 332)
    Act1::G332.each_with_index do |mv, i|
      case mv
      when :ride  then g_step("11 332 move #{i + 1}: ride the chute", 332, 10, 13, :touch)
      when :chute then g_step("11 332 move #{i + 1}: the return chute", 332, 12, 11, :touch)
      when :vaneN then g_step("11 332 move #{i + 1}: the vane", 332, 8, 14, :use)
      else g_push(mv[0][0], mv[0][1], mv[1])
      end
    end
    w_fail("11 332: the shutter did not open (S456)") if !$game_switches[456]
    g_step("11 332 up", 332, 14, 4, :touch, [], 333)
  end

  #--- Gym 12, the Mind Hall (your reflection keeps you honest) ------------------------------------------------------
  def g_gym12
    g_step("12 the gym door", 340, 35, 16, :touch, [], 350)
    g_keys("12 350 Reading Room", Act1::MIND[350])
    w_fail("12 350 is not cleared (S362, map #{$game_map.map_id})") if $game_map.map_id != 351 || !$game_switches[362]
    g_keys("12 351 Mirror Hall", Act1::MIND[351])
    w_fail("12 351 is not cleared (S360, map #{$game_map.map_id})") if $game_map.map_id != 352 || !$game_switches[360]
    g_keys("12 352 Swap Atrium", Act1::MIND[352])
    w_fail("12 352 is not cleared (S361, map #{$game_map.map_id})") if $game_map.map_id != 354 || !$game_switches[361]
  end

  # one gym alone (ACT1_GYM=n with ACT1_FROM=the save at the start of its chapter)
  def g_only(n)
    var, step, map, x, y = Act1::GYM_AT[n]
    $game_variables[var] = step if $game_variables[var].to_i < step
    w_jump(map, x, y) if map
    log("RESULT GYM #{n} alone: #{w_state23}")
    arena, warden = { 2 => [131, "Tamsin"], 3 => [174, "Marisol"], 4 => [193, "RB Rook"], 5 => [213, "RB Sahar"], 6 => [233, "RB Corvin"], 7 => [253, "RB Brann"], 8 => [274, "RB Kaito"],
                      9 => [293, "RB Juno"], 10 => [313, "RB Anja"], 11 => [333, "RB Odessa"], 12 => [354, "RB Ilsa"],
                      13 => [373, "RB Bastian"], 14 => [394, "RB Ysolde"], 15 => [413, "RB Magnus"], 16 => [433, "RB Nyx"],
                      17 => [454, "RB Celestine"], 18 => [474, "RB Sigrun"] }[n]
    w_gym(n, arena, warden) { $player.badges[n - 1] }
    if ENV["G_FENCE"] == "1" && pf_interlude?     # Gym 7 ends in Reid's side story: he must not be able to walk off it
      before = Act1.blocked.length
      w_try("fence") { w_drive("fence: back east off the Ashmarch", 6000, want_map: [243]) { w_exits(243) } }
      Act1.blocked.slice!(before..-1)             # not getting through is the result wanted here
      w_run(400, 60) { !w_busy? }
      log("RESULT FENCE: map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} side story=#{pf_interlude?} " \
          "said=#{Act1.text.to_s[0, 70].inspect} #{($game_map.map_id == 660 && Act1.text.to_s.include?('not walking away')) ? 'HELD' : 'NOT HELD'}")
    end
    log("RESULT SUMMARY: #{Act1.blocked.length} problem(s)")
    Act1.blocked.each_with_index { |b, i| log("RESULT   #{i + 1}. #{b}") }
    w_run(60, 60) { true }
    self.auto = false
    stop
    log("done")
  end
end
