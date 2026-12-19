#===============================================================================
# Gyms 13-18 played blind: no route, no proof, no knowledge of the rooms (Claude, 2026-12-19).
# Loaded by 050_RebootActs45.rb. Reuben, 2026-12-19: "walk thru the gym puzzles, preferbly with 0 knowledge of how to
# do them".
#
# The player knows only what a newcomer knows: there are doors, things to talk to and things to push. In every room it
#   1. takes any way into a room of this gym it has not been in yet;
#   2. otherwise does something it has not yet done in this state of the room: talks to or uses each thing from each
#      side it can stand on (which is how pews, boulders and mirrors are moved), walks onto each plate, and answers
#      each menu with each of its choices in turn (one more each time the same thing is asked in the same state);
#   3. otherwise goes back through a door it has used, to change the room from the other side.
# "The state of the room" is what a player could see change: puzzle switches and counters, which things have been
# used, and where everything stands. Nothing is set by hand.
#
# RB_BLIND_STOP=1 ends the walk when the gym is done.
# On only when asked: RB_BLIND_GYMS=1 (with an Acts IV-V walk, ACT1_FROM=rb24..rb29). Without it the walk sets the
# player down in each arena as before.
#
# Each gym gets ACTIONS tries (RB_BLIND_ACTIONS, 400). If it has not reached the arena by then, the player takes the
# 'puzzleskip' password's way (the apprentices offer to solve a room) and goes on: the result says which gyms fell to
# trial and error, which needed the skip, and which neither could open.
#
# RB_BLIND_NOSKIP=1 (Reuben, 2026-12-19: "no no we arent allowing them to do that, ensure all the puzzles work without
# skips"): the Puzzle Skip is never taken, S301 is turned off, and no menu choice or thing that says "skip" is ever
# picked. Every gym with a puzzle is covered (2-18; Gym 1 is a walk-through), in its one-gym mode (ACT1_GYM=n).
# A newcomer also walks about when nothing new is left to poke: "walk about" goes to the farthest tile it can reach.
#===============================================================================
module Act1
  class << self; attr_accessor :blind_pick, :blind_len, :blind_skip_idx; end
  BLIND_GYMS = {   # gym => [the rooms' maps, the arena, (what counts as through, when entering the arena does not)]
    2 => [[130, 131], 131, proc { $player.badge_count >= 2 }],           # Tamsin waits on the Canopy's top ledge
    3 => [[170, 171, 172, 173], 174], 4 => [[190, 191, 192, 193], 193, proc { $game_switches[422] }],   # the arena door
    5 => [[210, 211, 212], 213], 6 => [[230, 231, 232], 233], 7 => [[250, 251, 252], 253], 8 => [[270, 271, 272, 273], 274],
    9 => [[290, 291, 292], 293], 10 => [[310, 311, 312, 316], 313], 11 => [[330, 331, 332], 333],
    12 => [[350, 351, 352, 353], 354],
    13 => [[370, 371, 372], 373], 14 => [[390, 391, 392, 393], 394], 15 => [[410, 411, 412], 413],
    16 => [[430, 431, 432], 433], 17 => [[450, 451, 452, 453], 454], 18 => [[470, 471, 472, 473], 474]
  }
  # The optional mastery rooms (374 Bastian's Seam, 434 the Ledger ...) are left out: their doors are signed
  # "Optional Mastery Chamber", which a newcomer reads, and the walk is about getting to the Warden.
  NOSKIP = ENV["RB_BLIND_NOSKIP"] == "1"
end

# a menu asked during the blind walk: the choice the explorer is on for this thing in this state
alias b_pbShowCommands pbShowCommands unless defined?(b_pbShowCommands)
def pbShowCommands(msgwindow, commands = nil, cmdIfCancel = 0, defaultCmd = 0)
  if DemoRun.auto && commands && commands.length > 1 && Act1.blind_pick && (!Act1.queue || Act1.queue.empty?)
    Act1.blind_len = [Act1.blind_len.to_i, commands.length].max
    si = commands.index { |c| c.to_s =~ /skip/i }
    Act1.blind_skip_idx = si if si
    pick = Act1.blind_pick % commands.length
    if Act1::NOSKIP                                   # never the skip: the choices that remain, in turn
      fair = (0...commands.length).reject { |i| commands[i].to_s =~ /skip/i }
      pick = fair[Act1.blind_pick % fair.length] if !fair.empty?
    end
    DemoRun.log("blind choice #{pick}: #{commands[pick].inspect} of #{commands.map(&:to_s).inspect} (map #{$game_map&.map_id})")
    12.times { Graphics.update }
    return pick
  end
  return b_pbShowCommands(msgwindow, commands, cmdIfCancel, defaultCmd)
end
public :pbShowCommands

class << DemoRun
  ACTIONS = (ENV["RB_BLIND_ACTIONS"] || 400).to_i
  SKIP_ACTIONS = (ENV["RB_SKIP_ACTIONS"] || 400).to_i       # tries allowed after the skip is taken

  def b_sig
    sw = $game_switches.instance_variable_get(:@data)
    va = $game_variables.instance_variable_get(:@data)
    mid = $game_map.map_id
    selfs = $game_self_switches.instance_variable_get(:@data).select { |k, v| k[0] == mid && v }.keys.sort
    # where the things that stay put stand (people who wander, and which way anyone faces, are not the room's state)
    evs = $game_map.events.values.select { |e| e.instance_variable_get(:@move_type).to_i == 0 }.sort_by(&:id).map { |e| [e.id, e.x, e.y] }
    return [mid, (sw[300..520] || []).map { |x| x ? 1 : 0 }, (va[300..520] || []).map(&:to_i), selfs, evs].hash
  end

  # things to do on this map: [label, goals] where goals is what w_drive wants
  def b_actions
    out = []
    $game_map.events.each_value do |e|
      next if !e.list || e.list.length <= 1
      next if e.name.to_s =~ /\ATrainer\(/ && $game_self_switches[[$game_map.map_id, e.id, "A"]]
      next if b_exit?(e)
      case e.trigger
      when 0
        W_DIRS.each do |d, (dx, dy)|
          sx, sy = e.x - dx, e.y - dy
          next if !$game_map.valid?(sx, sy)
          out << ["use #{e.id}:#{e.name} from #{d}", { [sx, sy] => [:use, d] }]
        end
      when 1, 2
        if e.through || e.character_name.to_s == ""
          out << ["stand on #{e.id}:#{e.name}", { [e.x, e.y] => [:here, nil] }]
        else
          W_DIRS.each do |d, (dx, dy)|
            sx, sy = e.x - dx, e.y - dy
            next if !$game_map.valid?(sx, sy)
            out << ["walk into #{e.id}:#{e.name} from #{d}", { [sx, sy] => [:touch, d] }]
          end
        end
      end
    end
    return out.select { |_label, goals| w_plan(goals) }     # only what can be walked to from here
  end

  # Everything here has been tried and no door can be walked to. A stuck newcomer paces about (walking turns tides
  # and moves wanderers), or puts the room back from the pause menu (Reset Puzzle, Puzzles 002) and tries the other
  # branches of the earlier states. Neither solves anything.
  def b_unstick(n, mid, sig, tried)
    if tried[[sig, "pace"]] < 12
      x, y = $game_player.x, $game_player.y
      d = W_DIRS.keys.find { |dd| $game_player.passable?(x, y, dd) }
      if d
        tried[[sig, "pace"]] += 1
        dx, dy = W_DIRS[d]
        b_try("blind #{mid} pace", { [x + dx, y + dy] => [:here, nil] })
        b_try("blind #{mid} pace back", { [x, y] => [:here, nil] })
        return true
      end
    end
    if defined?(PrismfallPuzzles) && PrismfallPuzzles.respond_to?(:rooms_here) && !PrismfallPuzzles.rooms_here.empty? &&
       (@b_resets ||= Hash.new(0))[n] < 40
      @b_resets[n] += 1
      id = PrismfallPuzzles.rooms_here.first
      log("RESULT BLIND GYM #{n}: Reset Puzzle (pause menu) on map #{mid}: #{id}")
      PrismfallPuzzles.reset(id)
      w_settle
      return true
    end
    return false
  end

  # the farthest tile it can walk to from here (walking turns tides, wakes sleepers, moves wanderers)
  def b_far
    start = [$game_player.x, $game_player.y]
    seen = { start => 0 }
    q = [start]
    until q.empty?
      c = q.shift
      W_DIRS.each do |d, (dx, dy)|
        nx, ny = c[0] + dx, c[1] + dy
        next if seen.key?([nx, ny]) || !$game_map.valid?(nx, ny)
        next if !$game_player.passable?(c[0], c[1], d)
        seen[[nx, ny]] = seen[c] + 1
        q << [nx, ny]
      end
      break if seen.length > 4000
    end
    best = seen.max_by { |_k, v| v }
    return best && best[1] >= 2 ? best[0] : nil
  end

  def b_exit?(e)
    return false if !e.list
    return e.list.any? do |c|
      (c.code == 201 && c.parameters[0] == 0) || ([355, 655].include?(c.code) && c.parameters[0].to_s =~ /player_new_map_id\s*=\s*\d+/)
    end
  end

  def b_targets(e)
    return e.list.map do |c|
      if c.code == 201 && c.parameters[0] == 0 then c.parameters[1]
      elsif [355, 655].include?(c.code) && (m = c.parameters[0].to_s.match(/player_new_map_id\s*=\s*(\d+)/)) then m[1].to_i
      end
    end.compact
  end

  # one try: walk there and do it. true if something ran (the room may have changed).
  def b_try(label, goals, limit = 9000)
    before = Act1.blocked.length
    $PokemonMap.strengthUsed = true if $PokemonMap        # HM04 is the Excavator Foreman's, long before Gym 13
    ok = w_try(label) do
      w_drive(label, limit) { goals }
      w_settle
    end
    Act1.blocked.slice!(before..-1)                        # a try that does nothing is a try, not a fault
    it = $game_system.map_interpreter
    it.setup(nil, 0) if it.running? && !$game_temp.message_window_showing && !$game_temp.in_battle && !ok
    return ok
  end

  def b_gym(n)
    rooms, arena = Act1::BLIND_GYMS[n]
    all = rooms + [arena]
    tried = Hash.new(0)
    menus = Hash.new(1)                                  # how many choices the thing asked (1: it asked none)
    skippers = {}                                        # [map, thing] => the menu choice that says "Skip"
    ever = Hash.new(0)                                   # how often each thing has been tried at all: when the room's
                                                         # state keeps changing, the least-tried thing goes first
    seen_maps = { $game_map.map_id => true }
    used_exits = Hash.new(0)
    skip = false
    acts = 0
    log("RESULT BLIND GYM #{n}: start on map #{$game_map.map_id} (rooms #{rooms.inspect}, arena #{arena})")
    through = Act1::BLIND_GYMS[n][2] || proc { $game_map.map_id == arena }
    $game_switches[301] = false if Act1::NOSKIP
    loop do
      return [:blind, acts] if through.call && !skip
      return [:skip, acts] if through.call
      return [:stuck, acts] if Act1::NOSKIP && acts >= ACTIONS
      if acts >= ACTIONS && !skip
        skip = true
        $game_switches[301] = true                       # 'puzzleskip': what a stuck player can choose at a new game
        tried.clear
        log("RESULT BLIND GYM #{n}: #{acts} tries without reaching the arena; taking the Puzzle Skip (S301) from map #{$game_map.map_id}")
      end
      return [:stuck, acts] if acts >= ACTIONS + SKIP_ACTIONS
      acts += 1
      log("RESULT BLIND GYM #{n}: progress #{acts} tries, on map #{$game_map.map_id}, rooms seen #{seen_maps.keys.sort.inspect}") if acts % 25 == 0
      g_idle
      mid = $game_map.map_id
      if !all.include?(mid)                              # out of the gym (a door back to town): go back in
        b_try("back into the gym from #{mid}", w_exits(rooms.first)) if !w_exits(rooms.first).empty?
        next
      end
      # 1. a way into a room not yet seen
      fresh = $game_map.events.values.select { |e| b_exit?(e) && [0, 1, 2].include?(e.trigger) && (b_targets(e) & all).any? { |t| !seen_maps[t] } }
      # (a door that stands on the map from the start is tried whenever it can be walked to: solving the room may
      # only open the way to it, not change the door)
      fresh.each do |e|
        to = (b_targets(e) & all).find { |t| !seen_maps[t] }
        goals = w_exits(to, e.name)
        next if goals.empty? || !w_plan(goals)
        key = [mid, e.id, b_sig]
        next if used_exits[key] > 1
        used_exits[key] += 1
        b_try("blind door #{e.id}:#{e.name} -> #{to}", goals, 6000)
        break if $game_map.map_id != mid
      end
      if $game_map.map_id != mid
        seen_maps[$game_map.map_id] = true
        log("RESULT BLIND GYM #{n}: into map #{$game_map.map_id} after #{acts} tries")
        next
      end
      # 2. something not yet done in this state (with the skip taken, the one who offers it first)
      sig = b_sig
      acts_here = b_actions
      if skip
        sk = acts_here.find { |label, _g| skippers[[mid, label]] && tried[[sig, "skip " + label]] == 0 }
        if sk
          tried[[sig, "skip " + sk[0]]] += 1
          Act1.blind_pick = skippers[[mid, sk[0]]]
          b_try("blind #{mid} skip via #{sk[0]}", sk[1])
          Act1.blind_pick = nil
          if $game_map.map_id != mid
            seen_maps[$game_map.map_id] = true
            log("RESULT BLIND GYM #{n}: the Puzzle Skip (#{sk[0]}) carried the player to map #{$game_map.map_id}")
          end
          next
        end
      end
      acts_here = acts_here.reject { |label, _g| label =~ /skip/i } if Act1::NOSKIP
      far = b_far
      acts_here << ["walk about", { far => [:here, nil] }] if far
      open_acts = acts_here.select { |label, _g| tried[[sig, label]] < menus[label] }
      pick = open_acts.min_by { |label, _g| [tried[[sig, label]], ever[[mid, label]]] }
      if pick
        label, goals = pick
        Act1.blind_pick = tried[[sig, label]]
        Act1.blind_len = nil
        Act1.blind_skip_idx = nil
        tried[[sig, label]] += 1
        ever[[mid, label]] += 1
        b_try("blind #{mid} #{label}", goals)
        menus[label] = [menus[label], Act1.blind_len.to_i].max
        skippers[[mid, label]] = Act1.blind_skip_idx if Act1.blind_skip_idx
        Act1.blind_pick = nil
        if $game_map.map_id != mid
          seen_maps[$game_map.map_id] = true
          log("RESULT BLIND GYM #{n}: #{label} carried the player to map #{$game_map.map_id} (#{acts} tries)")
        end
        next
      end
      # 3. back through a door already used, to work the room from the other side
      back = $game_map.events.values.select { |e| b_exit?(e) && (b_targets(e) & all).any? && w_plan(w_exits((b_targets(e) & all).first, e.name)) }
                       .min_by { |e| used_exits[[mid, e.id]] }
      if back
        used_exits[[mid, back.id]] += 1
        to = (b_targets(back) & all).first
        b_try("blind back #{back.id}:#{back.name} -> #{to}", w_exits(to, back.name), 6000)
        seen_maps[$game_map.map_id] = true
      elsif b_unstick(n, mid, sig, tried)
        next
      elsif (again = acts_here.min_by { |label, _g| ever[[mid, label]] })
        # a state seen before, with everything in it tried: a newcomer just does the least-tried thing again
        ever[[mid, again[0]]] += 1
        Act1.blind_pick = ever[[mid, again[0]]]
        b_try("blind #{mid} again #{again[0]}", again[1])
        Act1.blind_pick = nil
        seen_maps[$game_map.map_id] = true
      else
        log("RESULT BLIND GYM #{n}: nothing left to try on map #{mid}")
        acts = [acts, ACTIONS].max if !skip
        acts = ACTIONS + SKIP_ACTIONS if skip
      end
    end
  end

  Act1::BLIND_GYMS.each_key do |n|
    define_method("g_gym#{n}") do
      rooms, _arena = Act1::BLIND_GYMS[n]
      w_path(283) if n == 9 && $game_map.map_id != 283    # Verdance's gym door stands on the market's upper terrace
      w_go(*({ 4 => [185, 180, 190] }[n] || [rooms.first]))   # the gym's own door, from where the chapter's save stands
      how, acts = b_gym(n)
      $game_switches[301] = false
      log("RESULT BLIND GYM #{n}: #{how.to_s.upcase} after #{acts} tries#{how == :stuck ? " (on map #{$game_map.map_id})" : ''}")
      if ENV["RB_BLIND_STOP"] == "1"                     # one gym and no more: the rest of the chapter is not the question
        log("RESULT SUMMARY: blind gym #{n} done")
        w_run(60, 60) { true }
        self.auto = false
        stop
        log("done")
        exit                                             # as w_fail ends a run
      end
    end
  end
end
