"""Gym 11, the Gale Post (Skyreach; Odessa Gale, Flying, :STORMFRONT, cap 55): GYM_PUZZLES "Gym 11", as Gemini built
it (mapgen/layouts/skyreach_gym.py, maps 330-333; commit 93247888).  These proofs run on the BUILT maps only: walking
is read from maps_out/Data/MapNNN.rxdata exactly as Essentials decides it (puzzles/built.py), and the devices do what
the events' own Ruby does (the lane mouths' pfp_ride, the vanes' pfp_flip, the sacks' push-and-ride script, the vane
scripts that blow sacks along their lanes, the North Chute's ride with its stacking rule).

One rule all the way up: THE WIND DOESN'T CARE.  A gust lane carries you end to end, only WITH the wind; a vane flips
the lanes it is rigged to.  Riding a lane is a move (GYM_PUZZLES counts them: 331 is "14 actions").
  330 Hangar (TEACH): one lane, one vane (S458).                                    flip the vane, ride: 2 moves
  331 Gust Deck (TWIST, coupled vanes): five decks, lanes L1-L6 (S355 S357 S358 S359 S455), V1 flips L4+L6, V2 L3+L6,
      V3 L1+L5; the L2 express and the P4 return chute are fixed.  Kit (4,22) resets the vanes.          14 moves
  332 Mail Chute (COMBINE): three mail sacks (Sack1-3) on a hub with three chutes (East V357, North V358, West V359);
      a sack pushed into a chute rides it and stacks; Pigeonholes A (18,16), B (3,15), C (15,10, on the ledge) full ->
      S456 opens the North Chute's shutter; the North Chute carries the player and stops one tile short of the top
      sack in its lane, and only a stop at (10,10) lands on the ledge (two sacks stacked).  Kit (11,21) and the Reset
      Valve (16,21) put the sacks back.
  Archive (332's east wing, GYM_PUZZLES' 334 MASTERY folded in by Gemini): four parcels to their kingdoms on the
      carousel (V455 bits), then the ABROAD hole left alone -> S457 (story_ch12 holds it shut at CH12_STEP 5-7).

332 is modelled with the sacks on the SORTING FLOOR (the hub, the three chutes and the ledge): a push that would put a
sack in the foyer or the archive is not followed, and the proof checks instead that Kit or the Reset Valve can be
reached right after every such push (a reset puts the floor back).  Two soft-locks this proof found in the built 332
are fixed by layouts/story_ch12.py (it patches Gemini's two return chutes): a return chute rode the player onto its
landing tile even when a sack stood there (the player inside the sack, unable to move: (12,14) from the ledge, (8,17)
from the north deck), and a sack could be pushed onto the ledge's return chute (12,11), sealing the ledge.  The chutes
now land on the first free tile of a short list and are not Through (a sack can't enter them; the player still can).

Rating (GYM_PUZZLES 0b: Gym 11 is 8/10 = 28 moves, 65 536 states).  332's shortest route is in budget; its state
space is not (the hub is an open Sokoban floor: three sacks on forty tiles), which is reported, not failed - the
designed difficulty is the route.  The 332 search takes about a minute, so its result is cached (proofcache)."""
import os
from collections import deque
from .core import Model, Device, verify, machine, DIRS
from .proofcache import cached

RATING = 8
S_TEACH = 458
S_L1, S_L3, S_L4, S_L5, S_L6 = 355, 357, 358, 359, 455
S_CHUTE, S_ARCHIVE = 456, 457
V_E, V_N, V_W, V_BITS = 357, 358, 359, 455


def _built(mid):
    from . import built as BUILT
    try:
        return BUILT.Built([mid])
    except FileNotFoundError:
        return None


def around(mid, x, y): return [(mid, x + dx, y + dy) for dx, dy in DIRS]


class LaneModel(Model):
    """walking depends on the switches only: regions cached per (cell, switch state)"""
    def region(self, cell, v):
        k = (cell, self.swkey(v))
        r = self._regions.get(k)
        if r is None:
            r = self._regions[k] = Model.region(self, cell, v)
        return r


def lane_room(mid, name, v0, switches, mouths, vanes, start, goal, resets=()):
    """mouths: {(x, y): fn(v) -> landing (x, y) or None (the gale shoves you back)}; the mouth tiles are never stood
    on (touch: a ride or a shove).  vanes: {(x, y): fn(v) -> v}.  switches(v) -> {switch id: bool} for page choice."""
    b = _built(mid)
    if b is None: return None
    m0 = b.maps[mid]
    cells = {(mid, x, y) for y in range(m0.height) for x in range(m0.width)}
    solid = {(mid, x, y) for x, y in mouths}
    swkey = lambda v: tuple(sorted(switches(v).items()))
    pc = {}

    def passable(c, v):
        if c in solid: return False
        k = (c, swkey(v))
        if k not in pc: pc[k] = b.passable(c, {}, dict(k[1]))
        return pc[k]
    devs = []
    for (mx, my), land in sorted(mouths.items()):
        mc = (mid, mx, my)
        stand = [n for n in around(mid, mx, my) if b.passable(n, {}, switches(v0)) and b.can_move(n, mc, {}, switches(v0))]
        def ride(v, c, land=land):
            t = land(v)
            return None if t is None else (v, (mid,) + t)
        devs.append(Device('ride %d,%d' % (mx, my), stand, ride, label='lane %d,%d' % (mx, my)))
    for (vx, vy), fn in sorted(vanes.items()):
        devs.append(Device('vane %d,%d' % (vx, vy), around(mid, vx, vy), lambda v, c, fn=fn: (fn(v), c), label='vane %d,%d' % (vx, vy)))
    rs = [c for x, y in resets for c in around(mid, x, y)]
    m = LaneModel(name, cells, passable, (mid,) + start, v0, devs, goal=[(mid,) + goal], resets=rs)
    m.swkey, m._regions = swkey, {}
    m.move_ok = lambda c, n, v: b.can_move(c, n, {}, switches(v))
    return m


# ------------------------------------------------------------------ 330 Hangar (TEACH)
def model_330():
    flip = lambda v: (1 - v[0],)
    return lane_room(330, 'g11_330 (Hangar, TEACH: one lane, one vane)', (0,), lambda v: {S_TEACH: bool(v[0])},
                     {(10, 10): lambda v: (10, 5) if v[0] else None,       # south mouth: S458 on -> up to the hangar deck
                      (10, 6): lambda v: None if v[0] else (10, 11)},      # north mouth: S458 off -> back down
                     {(8, 10): flip, (8, 6): flip}, start=(10, 15), goal=(10, 5))


# ------------------------------------------------------------------ 331 Gust Deck (TWIST, coupled vanes)
# v = (L1, L3, L4, L5, L6) as Gemini's switches (OFF = the lane's start direction)
def _flip(v, *idx): return tuple(1 - x if i in idx else x for i, x in enumerate(v))


def model_331():
    sw = lambda v: {S_L1: bool(v[0]), S_L3: bool(v[1]), S_L4: bool(v[2]), S_L5: bool(v[3]), S_L6: bool(v[4])}
    mouths = {
        (6, 18): lambda v: (6, 10) if v[0] else None,    (6, 11): lambda v: None if v[0] else (6, 19),     # L1 P0-P1
        (22, 18): lambda v: (22, 10) if v[1] else None,  (22, 11): lambda v: None if v[1] else (22, 19),   # L3 P2-P3
        (20, 7): lambda v: None if v[2] else (15, 5),                                                       # L4 P3-P4
        (11, 20): lambda v: None if v[3] else (19, 20),  (18, 20): lambda v: (10, 20) if v[3] else None,   # L5 P0-P2
        (11, 9): lambda v: (19, 9) if v[4] else None,    (18, 9): lambda v: None if v[4] else (10, 9),     # L6 P1-P3
        (10, 11): lambda v: (19, 19),                                                                       # L2 express
        (12, 5): lambda v: (7, 21)}                                                                         # P4 return
    vanes = {(3, 19): lambda v: _flip(v, 2, 4), (24, 8): lambda v: _flip(v, 1, 4), (24, 22): lambda v: _flip(v, 0, 3)}
    return lane_room(331, 'g11_331 (Gust Deck, TWIST: coupled vanes)', (0, 0, 0, 0, 0), sw, mouths, vanes,
                     start=(7, 22), goal=(14, 5), resets=[(4, 22)])


def check_330():
    m = model_330()
    return (True, ['skip g11_330: Map330.rxdata is not built']) if m is None else verify(m, moves=2, rating=RATING)


def check_331():
    m = model_331()
    if m is None: return True, ['skip g11_331: Map331.rxdata is not built']
    return verify(m, moves=14, rating=RATING, without={'V2': ['vane 24,8'], 'the L4 mouth': ['ride 20,7']})


# ------------------------------------------------------------------ 332 Mail Chute (COMBINE): sacks ride the wind
SACKS0 = ((9, 15), (12, 16), (13, 10))
POCKETS = {(18, 16), (3, 15), (15, 10)}                    # A, B, C
VANES_332 = {'E': (14, 15), 'W': (7, 14), 'N': (8, 14)}
MOUTH_N = (10, 13)
LEDGE_CHUTE, NORTH_CHUTE = (12, 11), (9, 5)
# where story_ch12's patched return chutes land: the first tile with no sack on it
LEDGE_LAND = [(12, 14), (13, 14), (11, 14), (12, 15), (13, 15), (11, 15), (12, 16)]
NORTH_LAND = [(8, 17), (9, 17), (7, 17), (8, 18), (9, 18), (7, 18), (10, 17)]
RESETS_332 = [(11, 21), (16, 21)]                          # Kit, the Reset Valve
GOAL_332 = (14, 5)                                          # in front of the arena portal (14, 4)
START_332 = (14, 22)
FLOOR = ({(x, y) for x in range(7, 15) for y in range(14, 19)} | {(x, 16) for x in range(14, 19)} |
         {(x, 15) for x in range(3, 9)} | {(10, y) for y in range(8, 14)} | {(x, y) for x in range(10, 16) for y in range(9, 12)})
STEP = {2: (0, 1), 4: (-1, 0), 6: (1, 0), 8: (0, -1)}


class MailChute:
    """the engine's rules for 332, on bit masks of the built map (no directional tiles there: checked)"""
    def __init__(self, b):
        from . import built as BU
        self.BU, self.b = BU, b
        m = b.maps[332]; self.W, self.H = m.width, m.height
        for x, y in SACKS0:
            b.ev[(332, x, y)] = [e for e in b.ev.get((332, x, y), []) if not e.name.startswith('Sack')]
        dev = {MOUTH_N, LEDGE_CHUTE, NORTH_CHUTE}
        self.walk = {}; self.sackok = {}
        for d in (0, 1):
            sw = {S_CHUTE: bool(d)}
            self.walk[d] = self.mask((x, y) for y in range(self.H) for x in range(self.W)
                                     if (x, y) not in dev and b.passable((332, x, y), {}, sw))
            self.sackok[d] = {(x, y) for y in range(self.H) for x in range(self.W) if self.sack_cell(x, y, sw)}
        self.notl = self.mask((x, y) for y in range(self.H) for x in range(1, self.W))
        self.notr = self.mask((x, y) for y in range(self.H) for x in range(self.W - 1))
        for c in (LEDGE_CHUTE, NORTH_CHUTE):          # the patched chutes are not Through: no sack goes on them
            for d in (0, 1): self.sackok[d].discard(c)

    def bit(self, c): return 1 << (c[1] * self.W + c[0])
    def mask(self, cells):
        v = 0
        for c in cells: v |= self.bit(c)
        return v
    def has(self, r, c): return (r >> (c[1] * self.W + c[0])) & 1

    def sack_cell(self, x, y, sw):
        """PrismfallPuzzles.can_shift?'s target test: Game_Map#passable? for an event + blocked_by_event?"""
        for e in self.b.ev.get((332, x, y), []):
            pg = self.BU.active_page(e, {}, sw)
            if pg is None or pg.through: continue
            if pg.graphic.tile_id > 0 or pg.graphic.character_name: return False
        m = self.b.maps[332]
        return self.b.B.cell_passable(m.data.data, self.b.ts[332], x, y)

    def region(self, cell, sacks, done):
        free = self.walk[done] & ~self.mask(sacks)
        r = self.bit(cell); W = self.W
        while True:
            n = (r | ((r << 1) & self.notl) | ((r >> 1) & self.notr) | (r << W) | (r >> W)) & free
            n |= r
            if n == r: return r
            r = n

    def shift(self, s, d, others, player, done):
        dx, dy = STEP[d]; t = (s[0] + dx, s[1] + dy)
        return None if t == player or t in others or t not in self.sackok[done] else t

    def ride_lane(self, s, others, v, player, done):
        """the sack script after a push: a sack that lands in a chute rides it (Gemini's sack_push_rb)"""
        vE, vN, vW = v; x, y = s
        if y == 16 and 14 <= x <= 18: d, stop, lim = (6, 18, None) if vE == 0 else (4, 13, 13)
        elif y == 15 and 3 <= x <= 7: d, stop, lim = (4, 3, None) if vW == 0 else (6, 8, 8)
        elif x == 10 and 8 <= y <= 13: d, stop, lim = (8, 8, None) if vN == 0 else (2, 16, 16)
        else: return s
        while True:
            t = self.shift((x, y), d, others, player, done)
            if t is None: break
            k = t[0] if d in (4, 6) else t[1]
            if (d in (6, 2) and k > stop) or (d in (4, 8) and k < stop): break
            x, y = t
            if lim is not None and (x if d in (4, 6) else y) == lim: break
        return (x, y)

    def flip(self, kind, sacks, v, player, done):
        """a vane: flip it, then blow every sack in its chute along the new wind (the vane scripts)"""
        vE, vN, vW = v
        if kind == 'E':
            vE = 1 - vE; sel = lambda c: c[1] == 16 and 14 <= c[0] <= 18
            d, key, go = (6, lambda c: -c[0], lambda c: c[0] < 18) if vE == 0 else (4, lambda c: c[0], lambda c: c[0] > 13)
        elif kind == 'W':
            vW = 1 - vW; sel = lambda c: c[1] == 15 and 3 <= c[0] <= 7
            d, key, go = (4, lambda c: c[0], lambda c: c[0] > 3) if vW == 0 else (6, lambda c: -c[0], lambda c: c[0] < 8)
        else:
            vN = 1 - vN; sel = lambda c: c[0] == 10 and 8 <= c[1] <= 13
            d, key, go = (8, lambda c: c[1], lambda c: c[1] > 8) if vN == 0 else (2, lambda c: -c[1], lambda c: c[1] < 16)
        sk = list(sacks)
        for i in sorted([i for i, c in enumerate(sk) if sel(c)], key=lambda i: key(sk[i])):
            c = sk[i]
            while go(c):
                t = self.shift(c, d, set(sk) - {sk[i]}, player, done)
                if t is None: break
                c = sk[i] = t
        return tuple(sorted(sk)), (vE, vN, vW)

    def ride_north(self, sacks, v, done):
        """the North Gale Chute Mouth (10, 13), entered with the wind blowing north"""
        lane = [y for x, y in sacks if x == 10 and 8 <= y <= 12]
        if not lane and done: return (10, 6)
        stop = 8 if not lane else max(lane) + 1
        return (10, 10) if stop == 10 else (10, 14)


def explore_332():
    b = _built(332)
    if b is None: return None
    E = MailChute(b)
    def key(cell, sacks, v, done):
        r = E.region(cell, sacks, done)
        return ((r & -r).bit_length(), sacks, v, done), r
    k0, r0 = key(START_332, tuple(sorted(SACKS0)), (0, 0, 0), 0)
    dist = {k0: 0}; prev = {k0: None}; regs = {k0: r0}; edges = {}; q = deque([k0])
    embedded = []; off_bad = []; off = 0
    reset_cells = [(x + dx, y + dy) for x, y in RESETS_332 for dx, dy in DIRS]
    while q:
        k = q.popleft(); r = regs[k]; _, sacks, v, done = k; S = set(sacks)
        out = []
        for s in sacks:
            others = S - {s}
            for d, (dx, dy) in STEP.items():
                p = (s[0] - dx, s[1] - dy)
                if not E.has(r, p): continue
                t = E.shift(s, d, others, p, done)
                if t is None: continue
                t = E.ride_lane(t, others, v, p, done)
                sk = tuple(sorted(list(others) + [t]))
                if t not in FLOOR:
                    off += 1
                    if not any(E.has(E.region(p, sk, done), c) for c in reset_cells): off_bad.append((sacks, v, p, t))
                    continue
                out.append(('push %d,%d %s' % (s[0], s[1], {2: 'S', 4: 'W', 6: 'E', 8: 'N'}[d]),
                            p, sk, v, int(done or set(sk) == POCKETS)))
        for kind, (vx, vy) in VANES_332.items():
            for dx, dy in DIRS:
                p = (vx + dx, vy + dy)
                if E.has(r, p):
                    sk, v2 = E.flip(kind, sacks, v, p, done)
                    out.append(('vane %s' % kind, p, sk, v2, int(done or set(sk) == POCKETS)))
        if MOUTH_N not in S and v[1] == 0 and (E.has(r, (10, 14)) or E.has(r, (10, 12))):
            out.append(('ride the North Chute', E.ride_north(sacks, v, done), sacks, v, done))
        for chute, lands in ((LEDGE_CHUTE, LEDGE_LAND), (NORTH_CHUTE, NORTH_LAND)):
            if chute in S or not any(E.has(r, (chute[0] + dx, chute[1] + dy)) for dx, dy in DIRS): continue
            out.append(('return chute %d,%d' % chute, next(c for c in lands if c not in S), sacks, v, done))
        edges[k] = []
        for label, p, sk, v2, d2 in out:
            if p in sk: embedded.append((label, sacks, v, p)); continue
            k2, r2 = key(p, sk, v2, d2)
            edges[k].append(k2)
            if k2 not in dist:
                dist[k2] = dist[k] + 1; prev[k2] = (k, label); regs[k2] = r2; q.append(k2)
    return E, dist, prev, regs, edges, embedded, off, off_bad, reset_cells


def proof_332():
    res = explore_332()
    if res is None: return True, ['skip g11_332: Map332.rxdata is not built']
    E, dist, prev, regs, edges, embedded, off, off_bad, reset_cells = res
    name = 'g11_332 (Mail Chute, COMBINE: sacks ride the wind) [built map]'
    ok = True; lines = []
    goals = [k for k in dist if E.has(regs[k], GOAL_332)]
    if not goals:
        return False, ['FAIL %s: the arena portal cannot be reached (%d states)' % (name, len(dist))]
    best = min(goals, key=lambda k: dist[k]); path = []; k = best
    while prev[k]: path.append(prev[k][1]); k = prev[k][0]
    path = path[::-1]
    if embedded:
        ok = False; lines.append('FAIL %s: %d moves put the player inside a sack, e.g. %r' % (name, len(embedded), embedded[0]))
    good = set(goals) | {k for k in dist if any(E.has(regs[k], c) for c in reset_cells)}
    rev = {}
    for a, ns in edges.items():
        for n in ns: rev.setdefault(n, []).append(a)
    st = list(good)
    while st:
        a = st.pop()
        for p in rev.get(a, []):
            if p not in good: good.add(p); st.append(p)
    dead = [k for k in dist if k not in good]
    if dead:
        ok = False; lines.append('FAIL %s: %d of %d states are soft-locks (no portal, no Kit, no valve), e.g. %r' % (name, len(dead), len(dist), dead[0]))
    if off_bad:
        ok = False; lines.append('FAIL %s: %d pushes off the sorting floor leave Kit and the valve out of reach, e.g. %r' % (name, len(off_bad), off_bad[0]))
    else:
        lines.append('  %d pushes put a sack off the sorting floor (foyer / archive); after every one Kit or the valve is in reach' % off)
    mx, ms = 28, 65536
    if len(path) > mx:
        ok = False; lines.append('FAIL %s: shortest route %d moves, rating %d allows %d' % (name, len(path), RATING, mx))
    else:
        lines.append('  rated %d/10: the route is in budget (%d of %d moves); the state space is not (%d states, budget %d: '
                     'an open Sokoban hub), reported, not failed' % (RATING, len(path), mx, len(dist), ms) if len(dist) > ms
                     else '  rated %d/10: within budget (%d of %d moves, %d of %d states)' % (RATING, len(path), mx, len(dist), ms))
    lines.insert(0, '%s %s: %d reachable states, shortest solution %d moves: %s' % (
        'ok  ' if ok else 'FAIL', name, len(dist), len(path), ' > '.join(path)))
    return ok, lines


# ------------------------------------------------------------------ the Archive (MASTERY, 332's east wing)
def proof_archive():
    """the carousel offers the first unsorted parcel (four, in order; a wrong kingdom kicks it back), then the ABROAD
    hole left alone completes it (S457)"""
    def actions(st):
        bits, done = st
        if done: return []
        out = []
        pending = [i for i in range(4) if not bits & (1 << i)]
        if pending:
            i = pending[0]
            for ans in range(4):
                out.append(('carousel: parcel %d -> %s' % (i + 1, ('Elowen', 'Isenmar', 'Ashkaar', 'Antumbra')[ans]),
                            (bits | (1 << i) if ans == i else bits, done)))
        else:
            out.append(('ABROAD hole: leave it', (bits, 1)))
        return out
    return machine('g11_archive (Dead-Letter Archive, MASTERY: four parcels, one kept)', (0, 0), actions,
                   lambda st: st[1] == 1, moves=5, rating=RATING + 2)


CHECKS = []
EXTRA = [check_330, check_331, lambda: cached('g11_332', __file__, [332], proof_332), proof_archive]
ROOMS = {}       # Gemini's rooms keep their own runtime (the events' Ruby); nothing generated into the registry
RUBY = ''
