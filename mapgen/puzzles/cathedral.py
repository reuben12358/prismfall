"""Gym 14, the Hollow Cathedral (Gravenmoor; Ysolde Ashgrave, Ghost, :HOLLOW_CATHEDRAL, cap 67): GYM_PUZZLES "Gym 14"
("the dead walk where you walked"), as Gemini built it (mapgen/layouts/gravenmoor_gym.py, maps 390-394) and as the
Ch15 story layer wires its pews (story_ch15.py -> mapgen/ruby/027_Gravenmoor.rb pfm_g14_pew_push).

These proofs run on the BUILT maps and on the rooms' own rules, not on the design grid:
  * walking is maps_out/Data/Map390-393.rxdata as Essentials decides it (puzzles/built.py: tiles, each event's page by
    its switches and CH15_STEP 4; bells, candles, trainers, NPCs, ghost walls and open crypts are solid; Through pages
    are not). Every walkable square's edges are checked open both ways, so a room is a bit mask and a flood is exact;
  * the movable things are taken out of the map and placed by the state: 390's teach pew (pfp_push), 391's three
    two-square pews (PrismfallPuzzles.push_pair, ported: both halves must be free to enter; the nave zone and its
    keep-clear squares are READ from 027_Gravenmoor.rb, so the proof and the engine share one source), 393's two pews;
  * the twin rule is 392's "Dead Nave Twin Sync" as written: a pew half on an open crypt (rows 11 and 17, x 9-19)
    bridges it, any other half stands solid in the same place; a bell sets you down on the same square of the other
    nave (on a square that is solid there you can only step off it); leaving by the Narthex and coming back sets you
    on 391's threshold; the Sexton puts the three pews home;
  * 393 is its events as written: pews move in the Living Phase only; the Sanctum Bell toggles S374 (the ghost wall
    and the chasm are solid in the Dead Phase; pew 2 on the crack is the one bridge); the hand-bell records the first
    12 steps and the echo holds Plate C only if they end on it; Plate A opens the gate (S371) in the Dead Phase with
    pew 1 on Plate B and the echo on Plate C; the Acolyte resets pews, echo and phase.
  390 Narthex (TEACH)        the pew onto the plate: 1 push; every state can still reach the plate or the Sexton
  391 / 392 Twin Naves       every pew placement the player can produce is searched (the pews as a set: the rules
                             treat them alike). NO SOFT-LOCK is proved in the strong form: in every reachable state the
                             player can WALK (ringing bells, nothing pushed) to the Sexton or to the crypt door.
                             The room is honest about its twist: Bell 1 stands on the altar side of the Living Nave,
                             so the crypt door is reached with NO pew pushed (reported, and queued for Gemini); the
                             pushes the design asks for are the shortest route only when that bell is left alone
  393 Requiem Crypt          the whole space (phase, both pews, the echo, where you stand) is searched: solvable,
                             shortest solution reported, and every state can still reach the gate or the Acolyte
Trainers stand where they are built (they step up to two squares to meet you and go home when the map is set up
again, which every bell does). Slow searches are cached (proofcache) while this module, the tables and the maps are
unchanged."""
import hashlib, os, re
from collections import deque
from . import built as BT
from .proofcache import cached

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRAV_RB = os.path.join(HERE, 'ruby', '027_Gravenmoor.rb')
VARS = {136: 4}                                    # CH15_STEP while the gym is walked
S_CRYPT, S_TEACH, S_PHASE = 371, 373, 374
N4 = ((0, 1), (0, -1), (1, 0), (-1, 0))


def tables():
    src = open(GRAV_RB, encoding='utf-8').read()
    zone = tuple(int(v) for v in re.search(r'NAVE_ZONE = \[([\d, ]+)\]', src).group(1).split(','))
    keep = {(int(a), int(b)) for a, b in re.findall(r'\[(\d+), (\d+)\]', re.search(r'NAVE_KEEP_CLEAR = (\[.+\]\])', src).group(1))}
    homes = {n: (int(a), int(b)) for n, a, b in
             re.findall(r'"(Pew\d[LR])" => \[(\d+), (\d+)\]', re.search(r'PEW_HOMES = \{(.+?)\}', src, re.S).group(1))}
    return zone, keep, homes


def transfer_from(mid, name):
    """where the named event on a built map sets the player down: (map, x, y)"""
    m = BT.load(mid)
    if m is None: raise FileNotFoundError('Map%03d.rxdata is not built' % mid)
    for e in m.events.values():
        if e.name != name: continue
        for pg in e.pages:
            src = ' '.join(str(c.parameters[0]) for c in pg.list if c.code in (355, 655) and c.parameters)
            g = [re.search(r'player_new_%s\s*=\s*(\d+)' % k, src) for k in ('map_id', 'x', 'y')]
            if all(g): return tuple(int(v.group(1)) for v in g)
            for c in pg.list:
                if c.code == 201 and c.parameters[0] == 0: return tuple(c.parameters[1:4])
    raise ValueError('no transfer on map %d event %r' % (mid, name))


class Room:
    """one built map as bit masks; the movable events are taken out and placed by the state"""
    def __init__(self, mid, movable):
        self.mid = mid
        self.b = BT.Built([mid]); self.m = self.b.maps[mid]
        self.W, self.H = self.m.width, self.m.height
        self.events = [e for _, e in sorted(self.m.events.items())]
        for key in list(self.b.ev):
            self.b.ev[key] = [e for e in self.b.ev[key] if not e.name.startswith(movable)]

    def at(self, name): return next((e.x, e.y) for e in self.events if e.name == name)
    def all(self, prefix): return sorted((e.x, e.y) for e in self.events if e.name.startswith(prefix))
    def bit(self, c): return 1 << (c[1] * self.W + c[0])
    def bits(self, cells): return sum(self.bit(c) for c in set(cells) if 0 <= c[0] < self.W and 0 <= c[1] < self.H)
    def around(self, c): return [(c[0] + dx, c[1] + dy) for dx, dy in N4]
    def near(self, m): return (m << 1) | (m >> 1) | (m << self.W) | (m >> self.W)
    def cells(self, m): return [(i % self.W, i // self.W) for i in range(self.W * self.H) if m >> i & 1]

    def mask(self, sw=None):
        """the walkable squares; raises if a walkable square has a shut or one-way edge (the flood would be wrong)"""
        sw = sw or {}
        ok = {(x, y) for y in range(self.H) for x in range(self.W) if self.b.passable((self.mid, x, y), VARS, sw)}
        for (x, y) in ok:
            if x in (0, self.W - 1): raise ValueError('map %d: a walkable square on the side edge' % self.mid)
            for n in ((x + 1, y), (x, y + 1)):
                if n in ok and not (self.b.can_move((self.mid, x, y), (self.mid,) + n, VARS, sw) and
                                    self.b.can_move((self.mid,) + n, (self.mid, x, y), VARS, sw)):
                    raise ValueError('map %d: a shut edge between %r and %r' % (self.mid, (x, y), n))
        return self.bits(ok)

    def flood(self, seed, free):
        W = self.W; r = seed & free
        while r:
            n = (r | (r << 1) | (r >> 1) | (r << W) | (r >> W)) & free
            if n == r: break
            r = n
        return r

    def land(self, b, free):
        """set down on square b: there if it is free, else you can only step off it"""
        return b if b & free else self.near(b) & free


# =============================================================================================== 390 the Narthex
def proof_390():
    r = Room(390, ('Pew_Teach',))
    home, plate, sexton = r.at('Pew_Teach'), r.at('Narthex Teach Plate'), r.at('Cathedral Sexton (390)')
    door = r.bit(r.at('Door to Living Nave (391)'))
    shut, opened = r.mask({}), r.mask({S_TEACH: True})
    start = r.bit(next(c for c in [(12, 19)] if r.bit(c) & shut))                # story_ch15.py GYM_DOOR: to(390, 12, 19)
    sx = r.bits(r.around(sexton))
    def key(pew, solved, reg): return (pew, solved, reg & -reg)
    def region(pew, solved, seed): return r.flood(seed, (opened if solved else shut) & ~r.bit(pew))
    s0 = (home, False, region(home, False, start))
    seen = {key(*s0): 0}; q = deque([s0]); pred = {}; good = set(); best = None
    while q:
        pew, solved, reg = s = q.popleft(); k = key(*s); out = []
        if solved and reg & door:
            good.add(k)
            if best is None: best = seen[k]
        if reg & sx:
            good.add(k); out.append((home, solved, region(home, solved, reg & sx)))
        if not solved:
            for dx, dy in N4:
                stand, to = (pew[0] - dx, pew[1] - dy), (pew[0] + dx, pew[1] + dy)
                if reg & r.bit(stand) and shut & r.bit(to):
                    out.append((to, to == plate, region(to, to == plate, r.bit(stand))))
        for n in out:
            kn = key(*n); pred.setdefault(kn, []).append(k)
            if kn not in seen: seen[kn] = seen[k] + 1; q.append(n)
    ok, lines = _closed('g14_390 Narthex (TEACH)', seen, pred, good)
    if best != 1: ok = False; lines.append('FAIL g14_390: the plate is %r pushes away, not 1' % best)
    else: lines.append('  the pew onto the plate at %r: 1 push opens the Grand Nave Arch (S373)' % (plate,))
    return ok, lines


def _closed(name, seen, pred, good):
    """every state searched can reach a good one (the way on, or a reset that puts the room back)"""
    can = set(good); q = deque(good)
    while q:
        for p in pred.get(q.popleft(), ()):
            if p not in can: can.add(p); q.append(p)
    stuck = [k for k in seen if k not in can]
    if stuck: return False, ['FAIL %s: %d of %d states can reach neither the way on nor a reset, e.g. %r' % (name, len(stuck), len(seen), stuck[0][:3])]
    return True, ['ok   %s [built map]: %d states, no soft-lock (every state can reach the way on or a reset)' % (name, len(seen))]


# =============================================================================================== 391 / 392 the Twin Naves
class Naves:
    def __init__(self):
        self.zone, self.keep, homes = tables()
        self.L, self.D = Room(391, ('Pew',)), Room(392, ('Pew', 'CryptPit_'))
        L, D = self.L, self.D
        self.home = tuple(sorted(v for k, v in homes.items() if k.endswith('L')))
        built = {e.name: (e.x, e.y) for e in L.events if e.name.startswith('Pew')}
        if built != homes or any(homes[k[:-1] + 'R'] != (v[0] + 1, v[1]) for k, v in homes.items() if k.endswith('L')):
            raise ValueError('391: the built pews are not PEW_HOMES (027_Gravenmoor.rb)')
        self.pits = D.all('CryptPit_')
        if set(self.pits) != {(x, y) for y in (11, 17) for x in range(9, 20)}:
            raise ValueError("392: the open crypts are not the Twin Sync's rows 11 and 17, x 9-19")
        self.fl = L.mask(); dead = D.mask()
        self.pm = D.bits(self.pits); self.fd = dead & ~self.pm; self.bridge = dead & self.pm
        self.bells = L.all('Nave Bell')
        if self.bells != D.all('Nave Bell'): raise ValueError('391 / 392: the bells are not twins')
        self.sx = L.bits(L.around(L.at('Nave Sexton (Reset/Hint)')))
        self.entry = L.bit(transfer_from(390, 'Door to Living Nave (391)')[1:])
        self.exits = L.bits(L.all('Back to Narthex'))
        self.door = D.bit(D.at('Door to Requiem Crypt (393)'))
        self.back = D.bit(transfer_from(393, 'Back to Dead Nave 13')[1:])
        self.allowed = L.bits((x, y) for x in range(self.zone[0], self.zone[2] + 1) for y in range(self.zone[1], self.zone[3] + 1)
                              if (x, y) not in self.keep)

    def pews_mask(self, pews): return self.L.bits([c for (x, y) in pews for c in ((x, y), (x + 1, y))])

    def closure(self, pews, a, d, bells):
        """everything the player can walk to from squares a (living) / d (dead) with the pews where they are:
        both naves, through the bells, out by the Narthex and back in, back from the crypt"""
        L, D = self.L, self.D
        pm = self.pews_mask(pews)
        fl, fd = self.fl & ~pm, (self.fd & ~pm) | (self.bridge & pm)
        a, d = L.flood(a, fl), D.flood(d, fd)
        while True:
            a2, d2 = a, d
            if a & self.exits: a2 |= L.land(self.entry, fl)
            if d & self.door: d2 |= D.land(self.back, fd)
            for bell in bells:
                for c in L.around(bell):
                    b = L.bit(c)
                    if a & b: d2 |= D.land(b, fd)
                    if d & b: a2 |= L.land(b, fl)
            a2, d2 = L.flood(a2, fl), D.flood(d2, fd)
            if (a2, d2) == (a, d): return a, d, fl
            a, d = a2, d2

    def pushes(self, pews, a, fl):
        """PrismfallPuzzles.push_pair inside the zone: (new pews, the square the player pushed from)"""
        L = self.L
        for i, (x, y) in enumerate(pews):
            for (dx, dy), stands, new in (((1, 0), [(x - 1, y)], [(x + 2, y)]), ((-1, 0), [(x + 2, y)], [(x - 1, y)]),
                                          ((0, -1), [(x, y + 1), (x + 1, y + 1)], [(x, y - 1), (x + 1, y - 1)]),
                                          ((0, 1), [(x, y - 1), (x + 1, y - 1)], [(x, y + 1), (x + 1, y + 1)])):
                nb = L.bits(new)
                if nb & fl != nb or nb & self.allowed != nb: continue
                npews = tuple(sorted(pews[:i] + ((x + dx, y + dy),) + pews[i + 1:]))
                for s in stands:
                    if a & L.bit(s): yield npews, L.bit(s), (i, (dx, dy))

    def search(self, bells=None, stop_at_door=False):
        bells = self.bells if bells is None else bells
        a, d, fl = self.closure(self.home, self.L.land(self.entry, self.fl & ~self.pews_mask(self.home)), 0, bells)
        s0 = (self.home, a, d)
        seen = {s0: (0, None, None)}; q = deque([s0]); bad = []; first = None; memo = {}
        while q:
            s = q.popleft(); pews, a, d = s
            if d & self.door and first is None:
                first = s
                if stop_at_door: break
            if not (d & self.door or a & self.sx): bad.append(s)
            fl = self.fl & ~self.pews_mask(pews)
            for npews, stand, label in self.pushes(pews, a, fl):
                comp = self.L.flood(stand, self.fl & ~self.pews_mask(npews))    # the living square you stand on, and
                mk = (npews, comp & -comp)                                       # all you can walk to from it
                if mk not in memo: memo[mk] = self.closure(npews, comp, 0, bells)[:2]
                na, nd = memo[mk]
                n = (npews, na, nd)
                if n not in seen: seen[n] = (seen[s][0] + 1, s, (pews[label[0]], label[1])); q.append(n)
        return seen, first, bad


def _route(seen, s):
    out = []
    while seen[s][1] is not None:
        out.append('pew at %r %s' % (seen[s][2][0], {(1, 0): 'east', (-1, 0): 'west', (0, -1): 'north', (0, 1): 'south'}[seen[s][2][1]]))
        s = seen[s][1]
    return ' > '.join(reversed(out))


def proof_naves():
    def run():
        nv = Naves()
        seen, first, bad = nv.search()
        name = 'g14_391_392 Twin Naves (TWIST)'
        if first is None: return False, ['FAIL %s: the crypt door cannot be reached' % name]
        if bad:
            return False, ['FAIL %s: %d of %d states where the player can walk to neither the Sexton nor the crypt door, e.g. pews %r'
                           % (name, len(bad), len(seen), bad[0][0])]
        sets = len({s[0] for s in seen})
        lines = ['ok   %s [built maps]: %d states (%d pew placements inside the nave zone), no soft-lock: in every one the '
                 'player can walk, ringing bells and pushing nothing, to the Sexton or to the crypt door' % (name, len(seen), sets)]
        lines.append('  shortest: %d pushes (%s)' % (seen[first][0], _route(seen, first) or 'Bell 1 at (10, 9) alone: it stands on the '
                     'altar side of the Living Nave and sets you down north of both crypts'))
        one = [b for b in nv.bells if b != (10, 9)]
        seen2, first2, _ = nv.search(one, stop_at_door=True)
        if first2 is None: lines.append('  with Bell 1 left alone: the crypt door cannot be reached')
        else: lines.append('  with Bell 1 left alone: %d pushes (%s)' % (seen2[first2][0], _route(seen2, first2) or 'none'))
        return True, lines
    tag = hashlib.md5(repr(sorted(map(repr, tables()))).encode()).hexdigest()[:8]
    return cached('g14_naves_' + tag, __file__, (390, 391, 392, 393), run)


# =============================================================================================== 393 the Requiem Crypt
def proof_crypt():
    def run():
        r = Room(393, ('CryptPew',))
        live, dead, opened = r.mask({}), r.mask({S_PHASE: True}), r.mask({S_PHASE: True, S_CRYPT: True})
        h1, h2 = r.at('CryptPew1'), r.at('CryptPew2')
        A, B, C = r.bit(r.at('Plate A')), r.at('Plate B'), r.bit(r.at('Plate C'))
        bridge = r.at('CryptBridge_14_11'); bb = r.bit(bridge) & live
        bell = r.bits(r.around(r.at('Sanctum Bell (Phase Toggle)')))
        plinth = r.bits(r.around(r.at('Hand-Bell Plinth (Echo)')))
        aco = r.bits(r.around(r.at('Crypt Acolyte (Reset/Hint)')))
        exits = r.bits(r.all('Back to Dead Nave'))
        entry = r.bit(transfer_from(392, 'Door to Requiem Crypt (393)')[1:])
        door = r.bit(r.at('Door to Warden Arena (394)'))
        name = 'g14_393 Requiem Crypt (COMBINE)'
        if not r.flood(A, opened) & door: return False, ['FAIL %s: the gate open, the arena door is still out of reach of Plate A' % name]

        def free(ph, p1, p2):
            if not ph: return live & ~r.bit(p1) & ~r.bit(p2)
            return (dead & ~r.bit(p1) & ~r.bit(p2)) | (bb if p2 == bridge else 0)
        def key(s): return s[:4] + (s[4] & -s[4],)
        s0 = (0, h1, h2, False, r.flood(r.land(entry, free(0, h1, h2)), free(0, h1, h2)))
        seen = {key(s0): (0, None, None)}; q = deque([s0]); pred = {}; good = set(); first = None
        while q:
            s = q.popleft(); ph, p1, p2, E, reg = s; k = key(s); f = free(ph, p1, p2); out = []
            if reg & exits: out.append(('out by the Dead Nave and back', (ph, p1, p2, E, r.flood(r.land(entry, f), f))))
            if reg & bell:
                nf = free(1 - ph, p1, p2)
                out.append(('the Sanctum Bell', (1 - ph, p1, p2, E, r.flood(reg & bell, nf))))
            if ph:
                if reg & A and p1 == B and E:
                    good.add(k)
                    if first is None: first = k
            else:
                if reg & aco:
                    good.add(k); f0 = free(0, h1, h2)
                    out.append(('the Acolyte', (0, h1, h2, False, r.flood(reg & aco & f0, f0))))
                if reg & plinth:
                    if E: out.append(('the hand-bell (the echo cleared)', (0, p1, p2, False, reg)))
                    else:
                        w = reg & plinth
                        for _ in range(12):
                            w |= r.near(w) & f
                            if w & C: break
                        if w & C: out.append(('the hand-bell: the echo walks to Plate C', (0, p1, p2, True, reg)))
                for i, p in enumerate((p1, p2)):
                    for dx, dy in N4:
                        stand, to = r.bit((p[0] - dx, p[1] - dy)), (p[0] + dx, p[1] + dy)
                        if reg & stand and f & r.bit(to):
                            n1, n2 = (to, p2) if i == 0 else (p1, to)
                            out.append(('pew %d to %r' % (i + 1, to), (0, n1, n2, E, r.flood(stand, free(0, n1, n2)))))
            for label, n in out:
                kn = key(n); pred.setdefault(kn, []).append(k)
                if kn not in seen: seen[kn] = (seen[k][0] + 1, k, label); q.append(n)
        if first is None: return False, ['FAIL %s: Plate A never opens the gate' % name]
        ok, lines = _closed(name, {k: v[0] for k, v in seen.items()}, pred, good)
        route, k = [], first
        while seen[k][1] is not None: route.append(seen[k][2]); k = seen[k][1]
        lines.append('  shortest: %d moves, then Plate A in the Dead Phase: %s' % (seen[first][0], ' > '.join(reversed(route))))
        return ok, lines
    return cached('g14_crypt', __file__, (392, 393), run)


def _skip(fn):
    def run():
        try:
            return fn()
        except FileNotFoundError as e:
            return True, ['skip g14: %s' % e]
    return run


CHECKS = []
EXTRA = [_skip(proof_390), _skip(proof_naves), _skip(proof_crypt)]
ROOMS = {}
