"""Gym 10, the Lake Hall (Rimeholt; Anja Sorrel, Ice, :FROZEN_LAKE, cap 51): GYM_PUZZLES "Gym 10", as Gemini built it
(mapgen/layouts/rimeholt_gym.py, maps 310-316, commit 1e5df70d).  Like infirmary.py and foundry.py, the proofs run on
the BUILT maps only: ice is the tiles' own terrain tag (Ice, 12), walls and NPCs are Essentials' passability
(puzzles/built.py), and the cracks and blocks are the events on maps_out/Data/Map310-315.rxdata.  The moves are what the
engine and the Gym 10 runtime do (mapgen/ruby/023_Gym10Ice.rb, promoted from Gemini's bootstrap event):

ICE REMEMBERS WEIGHT.
  * Slide: a step onto Ice keeps you moving that way while the tile you are on is Ice and the next tile lets you in
    (Essentials' pbSlideOnIce, re-checked every step); you stop against a wall, an NPC, a block, or on the first
    tile that isn't Ice.
  * A crack ("Crack x,y", self switches A / B / C) holds once: the first step over it (walking or sliding) cracks it
    (A); a step onto a cracked (A) or broken (B) crack drops you (A becomes B) into the Under-ice Grotto (316), whose
    ladder puts you back at the room's start with the cracks as they are.  A plugged crack (C) is rough ice: it stops
    a slide on it.
  * A block ("Block N") is pushed with USE while you stand still: it slides that way while the next tile is Ice, its
    tiles let it through, nothing solid stands there and you don't; on a broken crack it sinks and plugs it (C).
  * Liv (311, 312, 315) resets the room: cracks fresh, blocks home, you at the start.  On 310 the net-mender refreezes
    its one crack.
  The proof counts moves as GYM_PUZZLES does: a slide, a step between ice and floor, or a push (walking on floor is free).

  310 Boathouse (TEACH): 5 moves F -> E; the Pearl line over the crack is optional and costs a second visit.
  311 Ice Hall (TWIST, "every crack once"): 17 slides.          312 Crackwalk (COMBINE, blocks and plugs): 16 actions.
  315 The Sounding (MASTERY, optional): 33 actions.
Rating (GYM_PUZZLES 0b): Gym 10 is 7/10 (20 moves, 16 384 states a required room); the Mastery may sit two above (9/10).

Found on the built maps (2026-12-02): the runtime looked cracks up by the name PREFIX "Crack", which also matched 312's
"Crackwalk Cleared Trigger" on the exit tile (18, 7): the second time you walked over the exit (coming back down from
the Warden Arena) you fell through the floor.  023_Gym10Ice.rb matches "Crack x,y" exactly, and so does this model."""
import re
from collections import deque
from .core import machine, DIRS

ICE = 12
CRACK = re.compile(r'^Crack \d+,\d+$')
RATING = 7
D = {'D': (0, 1), 'L': (-1, 0), 'R': (1, 0), 'U': (0, -1)}
BIT = {(0, 1): 1, (-1, 0): 2, (1, 0): 4, (0, -1): 8}

# where you arrive, where the room is cleared (the exit tile), the grotto ladder's return, the reset (who, from where)
LAKE = {
    310: dict(name='g10_310 (Boathouse, TEACH)', start=(10, 15), goal=(11, 5), fall=(10, 12), reset=('net-mender', (12, 13), (10, 12)),
              moves=5, rating=RATING),
    311: dict(name='g10_311 (Ice Hall, TWIST: every crack once)', start=(14, 23), goal=(14, 7), fall=(14, 17), reset=('Liv', (22, 22), (14, 17)),
              moves=17, rating=RATING),
    312: dict(name='g10_312 (Crackwalk, COMBINE: blocks and plugs)', start=(14, 23), goal=(18, 7), fall=(14, 17), reset=('Liv', (22, 22), (14, 17)),
              moves=16, rating=RATING),
    315: dict(name='g10_315 (The Sounding, MASTERY)', start=(10, 17), goal=(13, 4), fall=(10, 16), reset=('Liv', (7, 17), (10, 16)),
              moves=33, rating=RATING + 2, lines=[(4, 4), (4, 11)]),
}


class IceRoom:
    def __init__(self, mid):
        from . import built as BU
        self.mid = mid
        self.b = b = BU.Built([mid])
        m = b.maps[mid]
        self.W, self.H, self.L, self.ts = m.width, m.height, m.data.data, b.ts[mid]
        self.cracks, self.blocks = [], []
        for e in sorted(m.events.values(), key=lambda e: e.name):
            if CRACK.match(e.name): self.cracks.append((e.x, e.y))
            elif e.name.startswith('Block '): self.blocks.append((e.x, e.y))
        bset = set(self.blocks)
        for k in list(b.ev):                                  # blocks move: their cells are the state's, not the map's
            if (k[1], k[2]) in bset: b.ev[k] = [e for e in b.ev[k] if not e.name.startswith('Block ')]
        self.crack_at = {c: i for i, c in enumerate(self.cracks)}
        self._ice = {}; self._mv = {}; self._solid = {}

    def valid(self, c): return 0 <= c[0] < self.W and 0 <= c[1] < self.H

    def line_built(self, c):
        """a safety line counts only if the built map has it"""
        return any(e.name.startswith('Safety line') for e in self.b.ev.get((self.mid,) + c, []))

    def ice(self, c):
        """Game_Map#terrain_tag: the top layer with a tag decides"""
        r = self._ice.get(c)
        if r is None:
            r = False
            if self.valid(c):
                for z in (2, 1, 0):
                    t = int(self.L[z, c[1], c[0]])
                    if t == 0: continue
                    g = self.ts['terrain_tags'][t] if t < len(self.ts['terrain_tags']) else 0
                    if g: r = (g == ICE); break
            self._ice[c] = r
        return r

    def can_move(self, c, n, blocks):
        """Game_Player#can_move_in_direction?: the map (events by page) plus the blocks where they stand now"""
        if not self.valid(n) or n in blocks: return False
        k = (c, n)
        r = self._mv.get(k)
        if r is None:
            r = self._mv[k] = self.b.can_move((self.mid,) + c, (self.mid,) + n, {}, {})
        return r

    def tile_ok(self, c, d):
        """the runtime's tile_passable_ice?: the layers only, top down"""
        bit = BIT[d]
        for z in (2, 1, 0):
            t = int(self.L[z, c[1], c[0]])
            if t == 0: continue
            p = self.ts['passages'][t]
            if p & bit or p & 0x0f == 0x0f: return False
            if self.ts['priorities'][t] == 0: return True
        return True

    def solid_event(self, c):
        """PrismfallPuzzles.blocked_by_event?: a non-Through event showing a tile or a character"""
        r = self._solid.get(c)
        if r is None:
            from .built import active_page
            r = False
            for e in self.b.ev.get((self.mid,) + c, []):
                pg = active_page(e, {}, {})
                if pg and not pg.through and (pg.graphic.tile_id > 0 or pg.graphic.character_name): r = True
            self._solid[c] = r
        return r

    def region(self, p, blocks):
        """the floor you can walk over from p without stepping onto ice (walking there costs nothing)"""
        if self.ice(p): return [p]
        seen = {p}; q = deque([p])
        while q:
            c = q.popleft()
            for d in DIRS:
                n = (c[0] + d[0], c[1] + d[1])
                if n in seen or self.ice(n) or not self.can_move(c, n, blocks): continue
                seen.add(n); q.append(n)
        return sorted(seen)


def model(mid):
    """(start state, actions, goal) for one room; None when the map isn't built"""
    try:
        R = IceRoom(mid)
    except FileNotFoundError:
        return None
    spec = LAKE[mid]
    fall_to, (who, at, reset_to), goal_cell = spec['fall'], spec['reset'], spec['goal']
    lines = spec.get('lines', [])
    n_cr = len(R.cracks)

    def canon(p, cr, bl):
        reg = R.region(p, set(b for b in bl if b))
        return (reg[0], cr, bl)

    start = canon(spec['start'], (0,) * n_cr, tuple(R.blocks))
    fresh = canon(reset_to, (0,) * n_cr, tuple(R.blocks))

    def step_from(q, d, cr, bl):
        """walk / slide from q in direction d: the new state, or None if you can't move"""
        live = set(b for b in bl if b)
        n = (q[0] + d[0], q[1] + d[1])
        if not R.can_move(q, n, live): return None, ''
        cr = list(cr); t = q
        while True:
            t = (t[0] + d[0], t[1] + d[1])
            nxt = (t[0] + d[0], t[1] + d[1])
            go_on = R.ice(t) and R.can_move(t, nxt, live)            # pbSlideOnIce, then the crack handler
            k = R.crack_at.get(t)
            if k is not None:
                if cr[k] == 3: go_on = False
                elif cr[k] in (1, 2):
                    cr[k] = 2
                    return canon(fall_to, tuple(cr), bl), ' (fall)'
                else: cr[k] = 1
            if not go_on: return canon(t, tuple(cr), bl), ''

    def push(q, i, d, cr, bl):
        bl = list(bl); cr = list(cr); pos = bl[i]; moved = 0
        while moved < 64:
            n = (pos[0] + d[0], pos[1] + d[1])
            if not R.valid(n) or not R.ice(n) or n == q: break
            if not R.tile_ok(pos, d) or not R.tile_ok(n, (-d[0], -d[1])): break
            if R.solid_event(n) or any(b == n for j, b in enumerate(bl) if j != i): break
            pos = n; moved += 1
            k = R.crack_at.get(pos)
            if k is not None and cr[k] == 2:
                cr[k] = 3; pos = None
                break
        if not moved: return None
        bl[i] = pos
        return canon(q, tuple(cr), tuple(bl))

    def actions(st):
        p, cr, bl = st
        live = set(b for b in bl if b)
        reg = R.region(p, live)
        out = []
        for q in reg:
            for lab, d in D.items():
                n = (q[0] + d[0], q[1] + d[1])
                if not (R.ice(q) or R.ice(n)): continue                   # floor to floor: part of the free walk
                if n in live:
                    i = bl.index(n)
                    s2 = push(q, i, d, cr, bl)
                    if s2: out.append(('[%s]' % lab, s2))
                    continue
                s2, note = step_from(q, d, cr, bl)
                if s2: out.append((lab + note, s2))
            if abs(q[0] - at[0]) + abs(q[1] - at[1]) == 1:
                out.append(('%s resets' % who, fresh))
            for ln in lines:                       # 315's safety lines (layouts/story_ch11.py): back to the start, room kept
                if abs(q[0] - ln[0]) + abs(q[1] - ln[1]) == 1 and R.line_built(ln):
                    out.append(('safety line', canon(fall_to, cr, bl)))
        return out

    def goal(st):
        return goal_cell in R.region(st[0], set(b for b in st[2] if b))

    def move(st, q, lab):
        """the state one move from tile q (the replay helper)"""
        p, cr, bl = st
        d = D[lab.strip('[]').split(' ')[0]]
        n = (q[0] + d[0], q[1] + d[1])
        if lab.startswith('['):
            return push(q, bl.index(n), d, cr, bl) if n in bl else None
        return step_from(q, d, cr, bl)[0]
    R.move = move
    return R, start, actions, goal


def check(mid):
    spec = LAKE[mid]
    got = model(mid)
    if got is None: return True, ['skip %s: Map%03d.rxdata is not built' % (spec['name'], mid)]
    R, start, actions, goal = got
    ok, out = machine(spec['name'] + ' [built map]', start, actions, goal, moves=spec['moves'])
    from .core import RATING_BUDGET
    mx, ms = RATING_BUDGET[spec['rating']]
    got = re.search(r'(\d+) reachable states, shortest solution (\d+) moves', out[0])
    if not got: return ok, out
    states, n = int(got.group(1)), int(got.group(2))
    if n > mx:
        ok = False; out.append('FAIL %s: harder than its rating %d/10 (shortest %d moves, max %d)' % (spec['name'], spec['rating'], n, mx))
    elif states > ms:     # the state budget is a design target, not a fault: say so, don't stop the build
        out.append('  WARN rated %d/10 but %d reachable states (budget %d; shortest %d of %d moves): over the state budget' % (
            spec['rating'], states, ms, n, mx))
    else:
        out.append('  rated %d/10: within budget (%d of %d moves, %d of %d states)' % (spec['rating'], n, mx, states, ms))
    if mid == 312:      # the exit tile must never count as a crack (the prefix bug above)
        named = [e.name for e in R.b.maps[mid].events.values() if (e.x, e.y) == spec['goal'] and e.name.startswith('Crack')]
        import os
        rb = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'ruby', '023_Gym10Ice.rb')
        exact = os.path.exists(rb) and 'CRACK_NAME = /\\ACrack \\d+,\\d+\\z/' in open(rb).read()
        if named and not exact:
            ok = False; out.append('FAIL %s: the exit tile %r has %r and the runtime matches cracks by prefix: walking back over the '
                                   'exit drops you' % (spec['name'], spec['goal'], named))
        elif named:
            out.append('  exit tile %r: %r is not a crack (023_Gym10Ice.rb matches "Crack x,y" exactly)' % (spec['goal'], named[0]))
    return ok, out


def check_310(): return check(310)
def check_311(): return check(311)
def check_312(): return check(312)
def check_315(): return check(315)


CHECKS = []
EXTRA = [check_310, check_311, check_312, check_315]
ROOMS = {}       # Gemini's rooms keep their own runtime (023_Gym10Ice.rb); nothing generated into the registry
RUBY = ''



def concrete_route(mid):
    """the shortest solution as [(x, y, move)]: the tile you stand on and the move (U/D/L/R, or [X] to push), for
    replaying it in the engine (tools/harness/visual/ch11/010_Ch11StoryCapture.rb)"""
    got = model(mid)
    if got is None: return None
    R, start, actions, goal = got
    dist = {start: 0}; prev = {start: None}; q = deque([start])
    while q:
        s = q.popleft()
        if goal(s): break
        for lab, t in actions(s):
            if t not in dist: dist[t] = dist[s] + 1; prev[t] = (s, lab); q.append(t)
    end = min((s for s in dist if goal(s)), key=lambda s: dist[s])
    steps = []; s = end
    while prev[s]: steps.append((prev[s][0], prev[s][1], s)); s = prev[s][0]
    out = []
    for s, lab, t in reversed(steps):
        cell = next(c for c in R.region(s[0], set(b for b in s[2] if b)) if R.move(s, c, lab) == t)
        out.append((cell[0], cell[1], lab))
    return out
