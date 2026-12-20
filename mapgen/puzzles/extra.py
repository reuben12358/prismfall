"""The 12-19 optional puzzles (design/PUZZLES_EXTRA.md): Reborn, Rejuvenation and Unbound mechanics, each with a twist,
proved here before Gemini lays the rooms.  Reuben, 2026-12-19: "we need more complex puzzles similar to those from
reborn/rejuv/unbound / study them and design our additional puzzles".

Every room is an ASCII grid (the proof IS the layout: Gemini's map must keep the walls, pieces and plates where they
are; tiles, props and size around them are hers).  Run:  python3 -I -m puzzles.extra   (from mapgen/)

X1 The Twin Stones     Unbound's linked boulders (Distortion World, Challenging): a chained pair moves together
X2 The Seven Crystals  Unbound's Registeel crystals / Reborn's Iolia: three colours, each touch turns a crystal and
                       its chained neighbours; colour gates open on one crystal's colour
X3 The Shelf Ledger    Reborn's Lapis library (Shelly): reversible levers each lift two shelves; a shelf at the top
                       opens an aisle, and the aisles decide which levers you can reach
X4 The Cracked Glyph   Unbound's Regice floor / Reborn's Calcenon (Charlotte): every cracked tile once, end on the
                       seal; stone tiles take any number of steps
X5 The Sliding Mural   Unbound's Hoopa tiles (Challenging): eight panels slide into the gap
X6 The Lift Shafts     Unbound's Dehara gym: three lifts on three floors; each bulb sends two lifts the other way
"""
from collections import deque
from .core import Model, Device, verify, machine, grid_cells

DIRS = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}


# ---- X1 The Twin Stones --------------------------------------------------------------------------------------------
# Two stones (A, B) share one chain: push either and the other slides the same way if it can; if its way is blocked
# it stays, and that is how the pair comes apart.  The loose stone (L) moves alone.  Both chained stones on the two
# plates (P) lower the gate (D).  The reset lever stands at the entrance (E).
X1_ROWS = [
    '#####G###',
    '#####D###',
    '###.B.#.#',
    '#.P.#...#',
    '#..#....#',
    '##.P....#',
    '#...#.L.#',
    '#....A..#',
    '###E#####',
]
X1_MAP = 9001          # a design id: the room's real map is Gemini's


class TwinModel(Model):
    pass


def x1_model(rows=X1_ROWS, chained=True):
    cells, where = grid_cells(X1_MAP, rows)
    plates = {(x, y) for x, y in where.get('P', [])}
    door = (X1_MAP,) + where['D'][0]
    v0 = (where['A'][0], where['B'][0], where['L'][0])

    def solved(v): return {v[0], v[1]} == plates

    def passable(c, v):
        if c == door: return solved(v)
        return (c[1], c[2]) not in v

    def free(p, stones):
        return (X1_MAP,) + p in cells and (X1_MAP,) + p != door and p not in stones

    def push(i, d):
        dx, dy = DIRS[d]

        def act(v, c):
            s = v[i]
            if (c[1], c[2]) != (s[0] - dx, s[1] - dy): return None
            t = (s[0] + dx, s[1] + dy)
            others = set(v) - {s}
            if not free(t, others): return None
            nv = list(v); nv[i] = t
            if chained and i < 2:
                j = 1 - i
                t2 = (v[j][0] + dx, v[j][1] + dy)
                if free(t2, set(nv) - {v[j]}) and t2 != (c[1], c[2]) and t2 != s: nv[j] = t2
            return tuple(nv), (X1_MAP,) + s
        return act

    stand = sorted(cells)
    devs = [Device('push %s %s' % ('ABL'[i], d), stand, push(i, d), label='%s %s' % ('ABL'[i], d))
            for i in range(3) for d in DIRS]
    start = (X1_MAP,) + where['E'][0]
    goal = {(X1_MAP,) + where['G'][0]}
    # Reset Puzzle is in the pause menu (Puzzles 002): every state can be put back, so every cell is a reset
    return TwinModel('X1 the Twin Stones', cells, passable, start, v0, devs, goal, resets=set(cells))


def x1():
    m = x1_model()
    ok, out = verify(m, moves=X1_MOVES, without={'the loose stone': ['push L %s' % d for d in DIRS]}, rating=7)
    free = x1_model(chained=False).solve()[0]
    out.append('  the chain is part of the answer: unchained, the room %s' % ('takes %d moves' % len(free) if free else 'cannot be solved'))
    return ok, out


X1_MOVES = 19


# ---- X2 The Seven Crystals ------------------------------------------------------------------------------------------
# Seven crystals, each red (0), green (1) or blue (2).  Touching one turns it and the crystals chained to it one colour
# on (red -> green -> blue -> red).  All seven one colour opens the seal.  Two colour gates: gate g1 is open while
# crystal 4 is blue, gate g2 while crystal 2 is green; crystals 6 and 7 stand behind g1, crystal 5 behind g2.
X2_CHAINS = {1: (2, 4), 2: (1, 3), 3: (2, 6), 4: (1, 5, 7), 5: (4,), 6: (3, 7), 7: (4, 6)}
X2_START = (1, 0, 0, 0, 2, 1, 2)          # crystals 1..7
X2_GATES = {6: ('g1', 4, 2), 7: ('g1', 4, 2), 5: ('g2', 2, 1)}   # crystal -> (gate, crystal it watches, colour it opens on)


def x2(chains=X2_CHAINS, start=X2_START, gates=X2_GATES, moves=8):
    def reachable(v, k):
        g = gates.get(k)
        return g is None or v[g[1] - 1] == g[2]

    def actions(v):
        out = []
        for k in range(1, 8):
            if not reachable(v, k): continue
            nv = list(v)
            for j in (k,) + tuple(chains[k]):
                nv[j - 1] = (nv[j - 1] + 1) % 3
            out.append(('crystal %d' % k, tuple(nv)))
        return out
    ok, out = machine('X2 the Seven Crystals', start, actions, lambda v: len(set(v)) == 1, moves=moves, rating=5)
    if gates:
        free = x2(chains, start, {}, None)[1][0]
        n = int(free.split('shortest solution ')[1].split(' moves')[0])
        out.append('  the gates are the difficulty: with every crystal in reach it takes %d moves' % n)
    return ok, out


# ---- X3 The Shelf Ledger --------------------------------------------------------------------------------------------
# Five shelves (heights 0-3) and five levers.  A lever pulled down lifts its two shelves one notch; pushed back up, it
# lowers them again (Shelly's computers).  A shelf at 3 is out of the aisle, which opens; the levers stand in the
# aisles, so which levers you can reach depends on the shelves.  All five aisles open = the ledger room.
X3_LEVERS = {'a': (0, 1, 3), 'b': (1, 3), 'c': (2, 4), 'd': (1,), 'e': (3, 4)}
X3_START = (2, 1, 2, 1, 1)
X3_NEEDS = {'a': None, 'b': None, 'c': 1, 'd': 2, 'e': 1}     # lever -> the shelf whose aisle it stands in (None: hall)


def x3(levers=X3_LEVERS, start=X3_START, needs=X3_NEEDS, moves=6):
    # state: (heights, levers down).  The librarian in the hall puts every lever back up (Shelly's reset).
    s0 = (start, tuple(False for _ in levers))

    def actions(s):
        h, down = s
        out = [('the librarian resets', s0)] if s != s0 else []
        for i, (name, pair) in enumerate(sorted(levers.items())):
            need = needs[name]
            if need is not None and h[need] < 3: continue
            d = -1 if down[i] else 1
            nh = list(h)
            if any(not 0 <= nh[p] + d <= 3 for p in pair): continue
            for p in pair: nh[p] += d
            nd = list(down); nd[i] = not down[i]
            out.append(('%s %s' % (name, 'up' if down[i] else 'down'), (tuple(nh), tuple(nd))))
        return out
    return machine('X3 the Shelf Ledger', s0, actions, lambda s: all(x == 3 for x in s[0]), moves=moves, rating=4)


# ---- X4 The Cracked Glyph -------------------------------------------------------------------------------------------
# Cracked tiles (c) give way after one step: step on each exactly once.  Stone tiles (o) bear any number.  Start on the
# threshold (E); the seal (S) opens only when every cracked tile has been crossed, and ends the walk.  Stepping onto a
# cracked tile already crossed drops you to the floor below (the reset).
X4_ROWS = [
    '#########',
    '#occcccc#',
    '##c#cccc#',
    '##ccc#co#',
    '#ccccccc#',
    '#ccccccc#',
    '#S#####E#',
]


def x4_unique():
    n = x4(count=True)
    return n == 1, ['%s X4 the Cracked Glyph: %d complete walk(s); the glyph has one answer' % ('ok  ' if n == 1 else 'FAIL', n)]


def x4(rows=X4_ROWS, count=False):
    cracked = set(); stone = set(); start = seal = None
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch == 'c': cracked.add((x, y))
            elif ch == 'o': stone.add((x, y))
            elif ch == 'E': start = (x, y)
            elif ch == 'S': seal = (x, y)
    walk = cracked | stone | {start, seal}
    idx = {c: i for i, c in enumerate(sorted(cracked))}
    full = (1 << len(cracked)) - 1

    def actions(s):
        (x, y), mask = s
        if (x, y) == seal: return []
        out = []
        for d, (dx, dy) in DIRS.items():
            n = (x + dx, y + dy)
            if n not in walk or n == start: continue
            if (x, y) == start and n == seal: continue
            if n == seal and mask != full: continue
            if n in idx:
                b = 1 << idx[n]
                if mask & b: continue
                out.append((d, (n, mask | b)))
            else:
                out.append((d, (n, mask)))
        return out
    if count:
        # every complete walk (how many ways round), by depth-first search
        n = 0
        st = [((start, 0), 0)]
        while st:
            s, depth = st.pop()
            if s[0] == seal: n += 1; continue
            if depth > 200: continue
            for _l, t in actions(s): st.append((t, depth + 1))
        return n
    # the walk is never soft-locked in the engine: a dead end means stepping on a crossed tile, which drops you to
    # the floor below and resets the room; so the proof here is that a full walk exists.
    dist = {(start, 0): 0}; q = deque([(start, 0)]); prev = {(start, 0): None}
    while q:
        s = q.popleft()
        for lab, t in actions(s):
            if t not in dist:
                dist[t] = dist[s] + 1; prev[t] = (s, lab); q.append(t)
    goals = [s for s in dist if s[0] == seal]
    if not goals: return False, ['FAIL X4 the Cracked Glyph: no walk crosses every cracked tile (%d states)' % len(dist)]
    s = goals[0]; path = []
    while prev[s]: path.append(prev[s][1]); s = prev[s][0]
    return True, ['ok   X4 the Cracked Glyph: %d cracked tiles, %d stone; %d states; a full walk of %d steps: %s'
                  % (len(cracked), len(stone), len(dist), len(path), ' '.join(p[0].upper() for p in path[::-1]))]


# ---- X5 The Sliding Mural -------------------------------------------------------------------------------------------
# Eight panels in a 3x3 frame and one gap; a panel next to the gap slides into it.  The finished mural opens the alcove.
X5_GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
X5_START = (4, 1, 5, 3, 6, 7, 2, 8, 0)


def x5(start=X5_START, moves=22):
    def actions(s):
        g = s.index(0); gx, gy = g % 3, g // 3; out = []
        for d, (dx, dy) in DIRS.items():
            px, py = gx - dx, gy - dy          # the panel that slides `d` into the gap
            if 0 <= px < 3 and 0 <= py < 3:
                p = py * 3 + px; t = list(s); t[g], t[p] = t[p], 0
                out.append(('panel %d %s' % (s[p], d), tuple(t)))
        return out
    return machine('X5 the Sliding Mural', start, actions, lambda s: s == X5_GOAL, moves=moves, rating=9)


# ---- X6 The Lift Shafts ---------------------------------------------------------------------------------------------
# Four floors (0 ground .. 3) and four lifts, each between two stops: a 0-1, b 1-2, c 2-3, d 0-3.  You ride a lift only
# from the stop it waits at, and it carries you to its other stop.  The bulb on each floor sends two lifts to their
# other stop.  The exit is on floor 3 beyond lift c's top door, which opens only while c waits there.
X6_LIFTS = {'a': (0, 1), 'b': (1, 2), 'c': (2, 3), 'd': (0, 3)}
X6_BULBS = {0: ('c', 'd'), 1: ('b', 'c'), 2: ('a', 'd'), 3: ('a', 'b')}
X6_START = (0, True, False, True, True)          # your floor, then a b c d waiting at their upper stop?


def x6(bulbs=X6_BULBS, start=X6_START, moves=8):
    names = 'abcd'

    def actions(s):
        f, *up = s
        nu = list(up)
        for n in bulbs[f]:
            i = names.index(n); nu[i] = not nu[i]
        out = [('bulb on floor %d' % f, (f, *nu))]
        for i, n in enumerate(names):
            lo, hi = X6_LIFTS[n]
            if (hi if up[i] else lo) == f:
                nu2 = list(up); nu2[i] = not up[i]
                out.append(('ride %s to %d' % (n, lo if up[i] else hi), (lo if up[i] else hi, *nu2)))
        return out
    return machine('X6 the Lift Shafts', start, actions, lambda s: s[0] == 3 and s[3], moves=moves, rating=4)


CHECKS = []
EXTRA = [x1, x2, x3, x4, x4_unique, x5, x6]
# Gemini's rooms (layouts/extra_puzzles.py, maps 940-945), registered for Reset Puzzle in the pause menu (Puzzles 002):
# the reset is the room's own reset terminal's (RUBY below, without its message), the stones go home and the player to
# the door. tools/audit/extra_rooms.py checks the built floors against these proofs.
ROOMS = {
    'x6': {'name': 'the Lift Shafts', 'map': 940, 'start': [10, 23, 8], 'reset': {}, 'home': False},
    'x3': {'name': 'the Shelf Ledger', 'map': 941, 'start': [11, 16, 8], 'reset': {}, 'home': False},
    'x2': {'name': 'the Seven Crystals', 'map': 942, 'start': [11, 18, 8], 'reset': {}, 'home': False},
    'x1': {'name': 'the Twin Stones', 'map': 943, 'start': [8, 15, 8], 'reset': {}, 'home': ['Chained Stone', 'Loose Stone']},
    'x4': {'name': 'the Cracked Glyph', 'map': 944, 'start': [12, 12, 8], 'reset': {}, 'home': False},
    'x5': {'name': 'the Sliding Mural', 'map': 945, 'start': [9, 14, 8], 'reset': {}, 'home': False},
}
RUBY = """
# X1-X6 (maps 940-945): each room's reset terminal state, for Reset Puzzle (the terminals' own scripts, without the message).
module PrismfallPuzzles
  def self.x_selfs(map_id)
    return if !$game_map || $game_map.map_id != map_id
    $game_map.events.each do |eid, ev|
      v = yield(ev.name.to_s)
      $game_self_switches[[map_id, eid, "A"]] = v if !v.nil?
    end
    $game_map.need_refresh = true
  end
  X_RESETS = {
    :x6 => proc { ($PokemonGlobal.pf_puzzle ||= {})[:x6] = [true, false, true, true] },
    :x3 => proc {
      ($PokemonGlobal.pf_puzzle ||= {})[:x3] = { :h => [2, 1, 2, 1, 1], :d => [false, false, false, false, false] }
      x_selfs(941) { |n| n =~ /^Shelf Gate \\d/ ? false : nil }
    },
    :x2 => proc {
      c = ($PokemonGlobal.pf_puzzle ||= {})[:x2] = [1, 0, 0, 0, 2, 1, 2]
      x_selfs(942) { |n| n.start_with?("Blue Gate g1") ? (c[3] == 2) : n.start_with?("Green Gate g2") ? (c[1] == 1) : n == "Crystal Seal" ? (c.uniq.length == 1) : nil }
    },
    :x1 => proc { x_selfs(943) { |n| n == "Chained Chamber Gate" ? false : nil } },
    :x4 => proc {
      ($PokemonGlobal.pf_puzzle ||= {})[:x4] = {}
      x_selfs(944) { |n| n.start_with?("Cracked_") ? false : nil }
    },
    :x5 => proc { ($PokemonGlobal.pf_puzzle ||= {})[:x5] = [4, 1, 5, 3, 6, 7, 2, 8, 0] }
  }
  X_RESETS.each { |id, pr| ROOMS[id][:reset][:proc] = pr if ROOMS[id] }
end
"""


def main():
    allok = True
    for fn in EXTRA:
        ok, out = fn()
        allok &= ok
        print('\n'.join(out))
    return allok

if __name__ == '__main__':
    import sys
    sys.exit(0 if main() else 1)
