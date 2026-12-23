"""Main-path puzzles for the chapters short of Reborn's and Rejuvenation's (design/PUZZLES_ROAD.md; Claude, 2026-12-22).

tools/audit/puzzles_by_chapter.py: on the main path (gym rooms and the story's dungeons), Chapters 1, 2 and 3 are one
behind the higher of the two games, 6 and 8 level with it, and the Festival (19) has nothing against Reborn's Victory
Road (13 puzzles after its 18th badge). These rooms close that: one each on the walked road of Chapters 1, 2, 3, 6
and 8, and six on the road to the Festival. Reuben, 2026-12-19: "we want people to experience our puzzles, no matter
how bullshit they are" - so they sit on the road, not beside it.

Every room is an ASCII grid or a small machine; the proof IS the layout (Gemini's map keeps the walls, pieces, plates,
gates and ice where they are; the tiles, props and size around them are hers). Run from mapgen/:
    python3 -I -m puzzles.road

Grid legend:  #  wall          .  floor        S  start (the room's door)    E  the way on
              I  ice (you slide until something stops you)              R  the reset lever (puts the room back;
                 no crate goes onto it, the door or the way on)
              C  crate (push it; one at a time)   P  plate (a crate on it)   D  door: open while every plate holds a crate
              H  pit (a crate pushed in fills it and becomes floor; you can't step in)
              r  red gate, b  blue gate: open while the room's colour is theirs (it starts red)
              x  colour switch: stepping onto it flips the room's colour
A grid room's proof walks every reachable state (where you stand, the crates, the filled pits, the colour): the way
on can be reached, and from every state the way on or the reset lever still can (no soft-lock). Its rating counts
the moves of the shortest solution (pushes, slides and switch steps) against the gyms' budget (GYM_PUZZLES 0b); the
walking between them is free.
"""
from collections import deque
from .core import machine, RATING_BUDGET

DIRS = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}


class Grid:
    def __init__(self, rows):
        self.rows = rows
        self.at = {}
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                self.at[(x, y)] = ch
        find = lambda c: [p for p, ch in self.at.items() if ch == c]
        self.start = find('S')[0]
        self.exit = set(find('E'))
        self.reset = set(find('R'))
        self.plates = frozenset(find('P'))
        self.crates0 = frozenset(find('C'))
        self.holes = frozenset(find('H'))

    def ch(self, p):
        return self.at.get(p, '#')

    def open_door(self, crates):
        return self.plates <= crates

    def floorlike(self, p, crates, filled, red):
        """can a crate or the player be here (ignoring crates)"""
        c = self.ch(p)
        if c == '#': return False
        if c == 'H' and p not in filled: return False
        if c == 'D' and not self.open_door(crates): return False
        if c == 'r' and not red: return False
        if c == 'b' and red: return False
        return True


def grid_room(name, rows, rating, moves=None, cap=2_000_000):
    """the proof of one grid room: (ok, lines)"""
    g = Grid(rows)
    start = (g.start, g.crates0, frozenset(), True)

    def step(s, d):
        (x, y), crates, filled, red = s
        dx, dy = DIRS[d]
        n = (x + dx, y + dy)
        pushes = 0
        if n in crates:                                   # push the crate one tile
            t = (n[0] + dx, n[1] + dy)
            if t in crates or g.ch(t) in 'RSE' or not g.floorlike(t, crates, filled, red) and g.ch(t) != 'H': return None
            if g.ch(t) in 'rbD' and not g.floorlike(t, crates, filled, red): return None
            nc = set(crates); nc.discard(n)
            nf = filled
            if g.ch(t) == 'H' and t not in filled: nf = filled | {t}            # it drops in and fills the pit
            elif g.ch(t) == 'I':                                                 # a crate slides on ice too
                while True:
                    u = (t[0] + dx, t[1] + dy)
                    if g.ch(u) != 'I' or u in nc or not g.floorlike(u, crates, filled, red): break
                    t = u
                nc.add(t)
            else:
                nc.add(t)
            crates = frozenset(nc); filled = nf; pushes = 1
        elif not g.floorlike(n, crates, filled, red):
            return None
        pos = n
        flips = 1 if g.ch(n) == 'I' and not pushes else 0                        # a slide is a move
        while g.ch(pos) == 'I':                                                  # slide on
            u = (pos[0] + dx, pos[1] + dy)
            if u in crates or not g.floorlike(u, crates, filled, red): break
            pos = u
            if g.ch(pos) == 'x': red = not red; flips += 1
        if g.ch(pos) == 'x' and g.ch(n) == 'x' and pos == n: red = not red; flips += 1
        return (pos, crates, filled, red), pushes + flips

    def actions(s):
        out = []
        for d in DIRS:
            r = step(s, d)
            if r: out.append((d, r[0]))
        if s[0] in g.reset and s != start: out.append(('reset', start))
        return out

    # breadth first over every reachable state
    dist = {start: 0}; prev = {start: None}; q = deque([start]); edges = {}
    while q:
        s = q.popleft(); edges[s] = []
        for lab, t in actions(s):
            edges[s].append(t)
            if t not in dist:
                dist[t] = dist[s] + 1; prev[t] = (s, lab); q.append(t)
                if len(dist) > cap: return False, ['FAIL %s: over %d states' % (name, cap)]
    goals = [s for s in dist if s[0] in g.exit]
    if not goals: return False, ['FAIL %s: the way on cannot be reached (%d states)' % (name, len(dist))]
    best = min(goals, key=lambda s: dist[s]); path = []; s = best
    while prev[s]: path.append(prev[s][1]); s = prev[s][0]
    path = path[::-1]
    # the shortest by uses (pushes + colour flips), walking free: a 0-1 search
    w = {start: 0}; dq = deque([start])
    while dq:
        s = dq.popleft()
        for d in DIRS:
            r = step(s, d)
            if not r: continue
            t, c = r
            if t not in w or w[s] + c < w[t]:
                w[t] = w[s] + c
                (dq.appendleft if c == 0 else dq.append)(t)
    uses = min(w[s] for s in goals if s in w)
    good = set(goals); rev = {}
    for s, ns in edges.items():
        for n in ns: rev.setdefault(n, []).append(s)
    st = list(good)
    while st:
        s = st.pop()
        for p in rev.get(s, []):
            if p not in good: good.add(p); st.append(p)
    ok = True; out = []
    dead = [s for s in dist if s not in good]
    if dead:
        ok = False; out.append('FAIL %s: %d soft-locked states, e.g. standing at %r, crates %r' % (name, len(dead), dead[0][0], sorted(dead[0][1])))
    else:
        out.append('  proved: from every reachable state the way on or the reset lever is still in reach')
    if moves is not None and uses != moves:
        ok = False; out.append('FAIL %s: the shortest solution takes %d moves, the design says %d' % (name, uses, moves))
    mx, _ms = RATING_BUDGET[rating]
    if uses > mx:
        ok = False; out.append('FAIL %s: harder than its rating %d/10 (%d moves, max %d)' % (name, rating, uses, mx))
    else:
        out.append('  rated %d/10: %d moves (max %d)' % (rating, uses, mx))
    out.insert(0, '%s %s: %d reachable states, shortest solution %d steps (%d moves: pushes, slides, switches): %s' % (
        'ok  ' if ok else 'FAIL', name, len(dist), len(path), uses, ''.join(p if len(p) == 1 else ' %s ' % p for p in path)))
    return ok, out



def lantern_room(name, n_row, n_col, start, rating, moves):
    """lanterns in a grid: lighting one flips it and the lanterns beside it (not across a corner); all lit opens the
    way on"""
    cells = n_row * n_col

    def actions(s):
        out = []
        for i in range(cells):
            x, y = i % n_col, i // n_col
            t = list(s)
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                u, v = x + dx, y + dy
                if 0 <= u < n_col and 0 <= v < n_row: t[v * n_col + u] ^= 1
            out.append(('lantern %d,%d' % (x + 1, y + 1), tuple(t)))
        return out
    return machine(name, tuple(start), actions, lambda s: all(s), moves=moves, rating=rating)


# ---- the rooms -------------------------------------------------------------------------------------------------------
# chapter: where it sits; maps: the road maps of that chapter it could go on (tools/audit/puzzles_by_chapter.py counts
# a room once `map` names the built map it is on, in that map's chapter, if the map is on the chapter's road)
ROAD = {
    'R1': {'chapter': 1, 'name': 'The Four Lanterns', 'rating': 2, 'map': 527, 'maps': [527, 528, 520],
           'lanterns': (1, 4, (1, 0, 1, 0), 3),
           'note': 'four lanterns in a row; lighting one flips it and its neighbours; two start lit (1st and 3rd); all '
                   'four lit open the way on. Three lightings (the 1st, 2nd, 3rd).'},
    'R2': {'chapter': 1, 'name': 'The Salt Crate', 'rating': 2, 'map': 528, 'maps': [527, 528, 520],
           'rows': ['#######',
                    '###E###',
                    '###D###',
                    '#.....#',
                    '#.C.P.#',
                    '#.RS..#',
                    '#######'],
           'note': 'one crate onto one plate opens the gate; two pushes.'},
    'R3': {'chapter': 2, 'name': 'The Frost Pond', 'rating': 4, 'map': 552, 'maps': [540, 541, 552],
           'rows': ['#########',
                    '##..E####',
                    '#IIIIIII#',
                    '#III#III#',
                    '#IIIIII##',
                    '##IIIIII#',
                    '#IIIIIII#',
                    '####S####'],
           'note': 'an ice pond with three rocks; seven slides to the far bank.'},
    'R4': {'chapter': 3, 'name': 'The Two Plates', 'rating': 3, 'map': 566, 'maps': [561, 566, 577],
           'rows': ['#########',
                    '####E####',
                    '####D####',
                    '#.......#',
                    '#.C.#.C.#',
                    '#P.....P#',
                    '#...SR..#',
                    '#########'],
           'note': 'two crates onto two plates, one each side of a pillar; four pushes.'},
    # The road comes down from the bone-char towers (634) to Mirefen (220), so the start is on the north side.
    'R5': {'chapter': 6, 'name': 'The Bog Steps', 'rating': 5, 'map': 633, 'maps': [632, 633, 634, 620],
           'rows': ['#########',
                    '#..RS...#',
                    '#.C...C.#',
                    '#.......#',
                    '##HH#HH##',
                    '#.......#',
                    '#####H###',
                    '#...E...#',
                    '#########'],
           'note': 'sinkholes take a crate and become ground; the first crate crosses the near row, the second has to be '
                   'brought over it to fill the single hole beyond. Ten pushes.'},
    'R6': {'chapter': 8, 'name': 'The Signal Gates', 'rating': 5, 'map': 661, 'maps': [661, 635, 660, 672],
           'rows': ['#############',
                    '#E.r...x...r#',
                    '###b#####r#.#',
                    '#.r.....b.#.#',
                    '#.#####.#x#.#',
                    '#.....R.x...#',
                    '######S######'],
           'note': 'red and blue gates; stepping onto a switch flips which colour stands open (it starts red). Four '
                   'switch steps, in the right order of approach.'},
    'R7': {'chapter': 19, 'name': 'The Crown of Lanterns', 'rating': 7, 'map': 893, 'maps': [893, 880],
           'lanterns': (3, 3, (0, 0, 0, 0, 1, 0, 0, 0, 0), 8),
           'note': 'nine lanterns, three by three; lighting one flips it and the lanterns beside it; only the centre burns '
                   'at first; all nine lit open the way on. Eight lightings: every lantern but the centre, once.'},
    'R8': {'chapter': 19, 'name': 'The Pilgrim Sinkholes', 'rating': 8, 'map': 880, 'maps': [880, 893],
           'rows': ['#########',
                    '#...E...#',
                    '#####H###',
                    '#.......#',
                    '###H#H###',
                    '#.......#',
                    '##HH#HH##',
                    '#.......#',
                    '#.C.C.C.#',
                    '#...SR..#',
                    '#########'],
           'note': 'three rows of sinkholes and three crates: each crate must be walked over the holes the ones before it '
                   'filled. Seventeen pushes.'},
    'R9': {'chapter': 19, 'name': 'The Glass Pond', 'rating': 6, 'map': 880, 'maps': [893, 880],
           'rows': ['###########',
                    '#########E#',
                    '#III#III#I#',
                    '#IIIII#III#',
                    '#II#IIIII##',
                    '#IIIIIIIII#',
                    '#I#II#IIII#',
                    '##III#IIII#',
                    '####RS#####',
                    '###########'],
           'note': 'one way onto the ice (from the lever\'s landing) and one tile to stop on at the top right; eleven '
                   'slides.'},
}


def _proof(rid):
    r = ROAD[rid]
    name = 'road %s %s (Chapter %d, %s)' % (rid, r['name'], r['chapter'], 'map %d' % r['map'] if r['map'] else 'planned')
    if 'lanterns' in r:
        nr, nc, start, moves = r['lanterns']
        return lambda: lantern_room(name, nr, nc, start, r['rating'], moves)
    return lambda: grid_room(name, r['rows'], r['rating'], moves=None, cap=1_500_000)


CHECKS = []
EXTRA = [_proof(k) for k in ROAD]
ROOMS = {
    'r1': {'name': 'The Four Lanterns',     'map': 527, 'start': [60, 27, 8],  'reset': {}, 'home': False},
    'r2': {'name': 'The Salt Crate',        'map': 528, 'start': [98, 34, 8],  'reset': {'forget': ['r2']}, 'home': ['R2 Crate']},
    'r3': {'name': 'The Frost Pond',        'map': 552, 'start': [38, 60, 8],  'reset': {}, 'home': False},
    'r4': {'name': 'The Two Plates',        'map': 566, 'start': [39, 82, 8],  'reset': {'forget': ['r4']}, 'home': ['R4 Crate']},
    'r5': {'name': 'The Bog Steps',         'map': 633, 'start': [51, 52, 2],  'reset': {'forget': ['r5']}, 'home': ['R5 Crate']},
    'r6': {'name': 'The Signal Gates',      'map': 661, 'start': [17, 37, 8],  'reset': {}, 'home': False},
    'r7': {'name': 'The Crown of Lanterns', 'map': 893, 'start': [51, 45, 8],  'reset': {}, 'home': False},
    'r8': {'name': 'The Pilgrim Sinkholes', 'map': 880, 'start': [62, 33, 8],  'reset': {'forget': ['r8']}, 'home': ['R8 Crate']},
    'r9': {'name': 'The Glass Pond',        'map': 880, 'start': [94, 12, 8],  'reset': {}, 'home': False},
}
RUBY = """
# R1-R9 main-path road puzzles (design/PUZZLES_ROAD.md, built by mapgen/tools/build_road_puzzles.py)
module PrismfallPuzzles
  def self.road_selfs(map_id)
    return if !$game_map || $game_map.map_id != map_id
    $game_map.events.each do |eid, ev|
      v = yield(ev.name.to_s)
      $game_self_switches[[map_id, eid, "A"]] = v if !v.nil?
    end
    $game_map.need_refresh = true
  end

  def self.road_lantern(rid, map_id, idx, nr, nc, start_bits)
    st = ($PokemonGlobal.pf_puzzle ||= {})
    bits = (st[rid] ||= start_bits.dup)
    x = idx % nc
    y = idx / nc
    [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]].each do |dx, dy|
      u = x + dx
      v = y + dy
      next if u < 0 || u >= nc || v < 0 || v >= nr
      k = v * nc + u
      bits[k] = 1 - bits[k]
    end
    pbSEPlay("Anim/Switch", 85, 110) rescue nil
    solved = bits.all? { |b| b == 1 }
    prefix = rid.to_s.upcase
    road_selfs(map_id) do |nm|
      if nm =~ /^#{prefix} Lantern (\\d+)$/
        k = $1.to_i
        bits[k] != start_bits[k]
      elsif nm == "#{prefix} Gate"
        solved
      else
        nil
      end
    end
    if solved
      pbSEPlay("Mining reveal full", 90, 105) rescue nil
      pbMessage(_INTL("Every lantern burns bright! The road gate slides open!"))
    end
  end

  def self.road_push(rid, map_id, ev_id, prefix, valid_cells, plates)
    return if !$game_map || $game_map.map_id != map_id
    ev = $game_map.events[ev_id]
    return if !ev
    dir = $game_player.direction
    dx, dy = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }[dir] || [0, 0]
    nx = ev.x + dx
    ny = ev.y + dy
    if !valid_cells.include?([nx, ny])
      pbSEPlay("Player bump", 75, 80) rescue nil
      return
    end
    all_crates = $game_map.events.values.select { |e| e.name.to_s.start_with?("#{prefix} Crate ") }
    crates = all_crates.select { |e| !$game_self_switches[[map_id, e.id, "A"]] }
    if crates.any? { |c| c.id != ev.id && c.x == nx && c.y == ny }
      pbSEPlay("Player bump", 75, 80) rescue nil
      return
    end
    # Smooth animated 1-tile shift (falls back deterministically to moveto if needed)
    if respond_to?(:shift) && ev.respond_to?(:moving?) && ev.respond_to?(:move_down)
      shift(ev, dir)
      wait_while { ev.moving? } if respond_to?(:wait_while)
    end
    ev.moveto(nx, ny) if ev.x != nx || ev.y != ny
    $PokemonMap.addMovedEvent(ev.id) if defined?($PokemonMap) && $PokemonMap && $PokemonMap.respond_to?(:addMovedEvent)
    # Persist all crate positions so map leave/re-entry never desyncs crates from plates/holes
    save_positions(rid.to_s, all_crates.map(&:name)) if respond_to?(:save_positions)
    # Check unfilled sinkhole at [nx, ny]
    hole = $game_map.events.values.find do |e|
      e.name.to_s.start_with?("#{prefix} Hole ") && e.x == nx && e.y == ny && !$game_self_switches[[map_id, e.id, "A"]]
    end
    if hole
      $game_self_switches[[map_id, hole.id, "A"]] = true
      $game_self_switches[[map_id, ev.id, "A"]] = true
      pbSEPlay("Battle damage weak", 85, 95) rescue nil
      $game_map.need_refresh = true
      return
    end
    pbSEPlay("Strength push", 80, 100) rescue nil
    if !plates.empty?
      active_pos = crates.map { |c| [c.x, c.y] }
      done = plates.all? { |p| active_pos.include?(p) }
      was_open = false
      $game_map.events.each do |gid, gev|
        if gev.name.to_s.start_with?("#{prefix} Gate")
          was_open = true if $game_self_switches[[map_id, gid, "A"]]
          $game_self_switches[[map_id, gid, "A"]] = done
        end
      end
      $game_map.need_refresh = true
      if done && !was_open
        pbSEPlay("Mining reveal full", 90, 105) rescue nil
        pbMessage(_INTL("Every plate locks down! The road gate slides open!"))
      end
    end
  end

  def self.road_flip_color(rid, map_id, prefix)
    st = ($PokemonGlobal.pf_puzzle ||= {})
    red = st.key?(rid) ? !st[rid] : false
    st[rid] = red
    pbSEPlay("Anim/Switch", 85, red ? 115 : 90) rescue nil
    road_selfs(map_id) do |nm|
      if nm.start_with?("#{prefix} Red Gate")
        !red
      elsif nm.start_with?("#{prefix} Blue Gate")
        !red
      else
        nil
      end
    end
  end

  ROAD_RESETS = {
    :r1 => proc {
      ($PokemonGlobal.pf_puzzle ||= {})[:r1] = [1, 0, 1, 0]
      road_selfs(527) { |n| n.start_with?("R1 ") ? false : nil }
    },
    :r2 => proc {
      road_selfs(528) { |n| n.start_with?("R2 ") ? false : nil }
    },
    :r3 => proc {},
    :r4 => proc {
      road_selfs(566) { |n| n.start_with?("R4 ") ? false : nil }
    },
    :r5 => proc {
      road_selfs(633) { |n| n.start_with?("R5 ") ? false : nil }
    },
    :r6 => proc {
      ($PokemonGlobal.pf_puzzle ||= {})[:r6] = true
      road_selfs(661) { |n| n.start_with?("R6 ") ? false : nil }
    },
    :r7 => proc {
      ($PokemonGlobal.pf_puzzle ||= {})[:r7] = [0, 0, 0, 0, 1, 0, 0, 0, 0]
      road_selfs(893) { |n| n.start_with?("R7 ") ? false : nil }
    },
    :r8 => proc {
      road_selfs(880) { |n| n.start_with?("R8 ") ? false : nil }
    },
    :r9 => proc {}
  }
  ROAD_RESETS.each { |id, pr| ROOMS[id][:reset][:proc] = pr if ROOMS[id] }
end
"""

if __name__ == '__main__':
    for f in EXTRA:
        ok, out = f()
        print('\n'.join(out))

