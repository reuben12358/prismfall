#===============================================================================
# The road rooms R1-R9 played on the walk (Claude, 2026-12-22). Loaded by 010_RebootCh1Walk.rb.
#
# Gemini built the nine proved road rooms (mapgen/puzzles/road.py, design/PUZZLES_ROAD.md) across the chapters' roads,
# so a walk now has to get through them. Before each hop off a map that holds one, the walker walks to the room's
# start if it can, and plays the proof's own shortest solution with the game's own events: a step is a step, a push
# is facing the crate and using it (its event moves it) and then stepping into the tile it left, a slide is the
# engine's, a switch flips when stepped on, a lantern is lit by using it. Nothing is set by hand: the room counts as
# played only when its gate stands open (a lantern room, a plate room) or the player stands on its exit.
#
# The routes come from the proofs; regenerate them when a room's grid changes:
#   python3 -I tools/harness/visual/rb_ch1/gen_road_routes.py
# RB_ROAD=0: leave the rooms to the walker's own pathing (it will stop at a shut gate).
#===============================================================================
module Act1
  ROAD_MAPS = { 527 => [:r1], 528 => [:r2], 552 => [:r3], 566 => [:r4], 633 => [:r5], 661 => [:r6], 893 => [:r7],
                880 => [:r8, :r9] }
  # [route, the exit's offset from the start]: a key route (upper case a step, lower case face and use) or, for a
  # lantern room, the lanterns to light in order
  ROUTES = {
    :r1 => [[0, 1, 2], nil],
    :r2 => ['LLUrRrRUUU', [0, -4]],
    :r3 => ['URDRULURR', [0, -6]],
    :r4 => ['ULUULdDRDlLRRRUrRURdDULLLUU', [0, -5]],
    :r5 => ['RRuURUlLlLlLDLuULLDrRDRuUuUuUuUUUR', [0, -6]],
    :r6 => ['URRRUUUULLLRLLLLLL', [-5, -5]],
    :r7 => [[0, 1, 2, 3, 5, 6, 7, 8], nil],
    :r8 => ['uULUrRDRuULLLLDrRrRrRDRuUuUuUuUDDRRDlLDLuUuUuUuUuUuUUUL', [0, -8]],
    :r9 => ['LURURDLURURU', [4, -7]]
  }
end

class << DemoRun
  def r_memo
    return ($PokemonGlobal.instance_variable_get(:@rb_road) || $PokemonGlobal.instance_variable_set(:@rb_road, {}))
  end

  def r_gate_open?(rid)
    pre = rid.to_s.upcase
    gates = $game_map.events.values.select { |e| e.name =~ /\A#{pre} Gate( \d+)?\z/ }
    return nil if gates.empty?
    return gates.all? { |e| $game_self_switches[[$game_map.map_id, e.id, "A"]] }
  end

  def r_play(rid)
    room = PrismfallPuzzles::ROOMS[rid] rescue nil
    route, exit_off = Act1::ROUTES[rid]
    return false if !room || !route
    sx, sy = room[:start][0], room[:start][1]
    pre = rid.to_s.upcase
    if !g_floor_to(sx, sy)                                   # not reachable from here (the far side, or not yet open)
      log("RESULT road room #{pre} #{room[:name]}: its start #{sx},#{sy} can't be walked to from #{g_state}")
      return false
    end
    log("RESULT road room #{pre} #{room[:name]}: at its start #{sx},#{sy}, playing the proof's route")
    if route.is_a?(Array)                                    # a lantern room: light them in order
      route.each do |k|
        ev = $game_map.events.values.find { |e| e.name == "#{pre} Lantern #{k}" }
        w_fail("road room #{pre}: no lantern #{k} on map #{$game_map.map_id}") if !ev
        g_step("#{pre} lantern #{k}", $game_map.map_id, ev.x, ev.y, :use)
      end
    else
      g_keys(pre, route)
    end
    g_idle
    gate = r_gate_open?(rid)
    on_exit = exit_off && [$game_player.x, $game_player.y] == [sx + exit_off[0], sy + exit_off[1]]
    ok = exit_off ? on_exit && gate != false : gate
    w_fail("road room #{pre} #{room[:name]}: played the proof's route, the way on isn't open (#{g_state}" \
           "#{gate.nil? ? '' : ", gate #{gate ? 'open' : 'shut'}"}#{exit_off ? ", exit #{sx + exit_off[0]},#{sy + exit_off[1]}" : ''})") if !ok
    r_memo[rid] = true
    log("RESULT road room #{pre} #{room[:name]} solved: #{g_state}")
    return true
  end

  # every unplayed room on this map the walker can walk to
  def r_rooms_here
    return if ENV["RB_ROAD"] == "0" || !$game_map
    (Act1::ROAD_MAPS[$game_map.map_id] || []).each do |rid|
      next if r_memo[rid]
      r_play(rid)
    end
  end

  # before each hop: the rooms on this map (an alias chain, as 020's own w_go wraps this one in turn)
  alias road_w_go w_go unless method_defined?(:road_w_go)
  def w_go(*chain)
    chain.each do |to|
      r_rooms_here
      road_w_go(to)
    end
  end
end
