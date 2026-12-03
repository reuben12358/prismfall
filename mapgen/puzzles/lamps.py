"""Gym 13, the Lamp Galleries (Cragholm; Bastian Ore, Rock, :CRYSTAL_CAVERN, cap 63): GYM_PUZZLES "Gym 13" ("light
remembers its colour"), as Gemini built it (mapgen/layouts/cragholm_gym.py, maps 370-374; commit 49164303).

These proofs run on the BUILT maps and on the rooms' OWN runtime, not on the design grid:
  * walking is maps_out/Data/Map370-374.rxdata as Essentials decides it (puzzles/built.py: tiles, directional passage,
    each gate's and shutter's page by its switch; mirrors, lamps, receptors, the prism, trainers and NPCs are solid;
    the beam overlays are Through); the rooms' exits back out are not part of a room;
  * the beam is PrismfallPuzzles.beam (plugins/Prismfall Puzzles/004_Puzzles_Tracers.rb) ported line for line: from the
    lamp in the direction its page faces, over the map's "Beam x,y" overlay squares ONLY (a square with no overlay ends
    the beam), devices by event name (Mirror: even state "/", odd "\"; Prism: on and both sides; Filter c; Block /
    Boulder stop it; Receptor takes it), the first matching event by id on a square wins;
  * the room rules are the Gym13BeamRuntime event Gemini put on each room (::PrismfallGym13): its tables (the 371
    mirror start, the 372 boulder start, the push zone and its forbidden squares, the 374 seam order and colours) are
    READ from the spec's runtime script, so the proof and the engine share one source; recalc is ported as written
    (371: an alarm hit snaps every mirror back; 372: the glow red -> blue -> green -> amethyst, each step only on its own
    receptor and colour, re-checked at once; boulders move one square in the facing direction inside the zone, never
    onto another event).
  370 Lamp Room (TEACH)       T1, T2: 2 turns (the design: "turn both mirrors")
  371 Prism Gallery (TWIST)   the design's 3 turns (M2, M3, M4: red then blue, "the last filter wins"); unsolvable
                              without M4; the alarm and Pell / the lever reset; the white side crystal opens the alcove
  372 Quarry (COMBINE)        Q1 twice (red, blue: the glow reaches green), then boulders: block the west fork (green
                              alone -> amethyst), block the east fork and clear the west (amethyst alone -> S366). The
                              whole boulder space is searched (the three boulders as a set: the runtime treats them
                              alike and the reset puts all three back), every state can still reach the gate or the
                              winch; cached (proofcache) while the module and the maps are unchanged
  374 Bastian's Seam (MASTERY, optional)  the turret's four aims light their own crystals on the built overlays; the
                              sequence amethyst, red, green, blue (Bastian's long cut on 363 and 370's plaque) opens the
                              alcove, and only that one; the alcove's cache is out of reach until it opens
Gym 13 is rated 9 in GYM_PUZZLES; 370 / 371 are checked against it. 372's boulder space is larger than a rating budget
by nature (positions, not decisions); its shortest solution is checked against the rating's move cap instead."""
import os, re
from collections import deque
from .core import Model, Device, verify, machine, RATING_BUDGET
from . import built as BT

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = {370: '370_cragholm_gym_lamp_room.yaml', 371: '371_cragholm_gym_prism_gallery.yaml',
        372: '372_cragholm_gym_quarry.yaml', 374: '374_cragholm_gym_bastians_seam.yaml'}
RATING = 9
D = {2: (0, 1), 4: (-1, 0), 6: (1, 0), 8: (0, -1)}
SLASH = {8: 6, 6: 8, 2: 4, 4: 2}
BACKSL = {8: 4, 4: 8, 2: 6, 6: 2}
SIDES = {8: (4, 6), 2: (4, 6), 4: (8, 2), 6: (8, 2)}
DEV = re.compile(r'^(Mirror|Prism|Filter|Block|Boulder|Receptor)')
S_GATE_1, S_GATE_2, S_STORY, S_TEACH, S_SIDE = 365, 366, 367, 368, 369
V_GLOW = 365


def _spec(mid):
    import yaml
    return yaml.safe_load(open(os.path.join(HERE, 'specs', SPEC[mid]), encoding='utf-8'))


def runtime_src(mid=371):
    ev = next(e for e in _spec(mid)['events'] if e.get('name') == 'Gym13BeamRuntime')
    return ev['pages'][0]['commands'][0]['script']


def tables():
    src = runtime_src()
    m371 = dict((k, int(v)) for k, v in re.findall(r'"(Mirror M\d)" => (\d)', src))
    b372 = dict((k, (int(x), int(y))) for k, x, y in re.findall(r'"(Boulder \d)" => \[(\d+), (\d+)\]', src))
    order = [int(n) for n in re.search(r'SEAM_ORDER, \[([\d, ]+)\]', src).group(1).split(',')]
    seam = dict((int(d), (int(c), n)) for d, c, n in re.findall(r'(\d) => \[(\d), "(Receptor \w+)"', src))
    z = re.search(r'in_zone = \(nx >= (\d+) && nx <= (\d+) && ny >= (\d+) && ny <= (\d+)\)', src)
    zone = tuple(int(g) for g in z.groups())
    forbid = {(int(x), int(y)) for x, y in re.findall(r'\(nx == (\d+) && ny == (\d+)\)', src)}
    q_fixed = dict((k, int(v)) for k, v in re.findall(r'set_mirror_state\("(Mirror Q[23])", (\d)\)', src))
    q1_start = int(re.search(r'if !store_flag\(:g13_372_init\)\s+set_mirror_state\("Mirror Q1", (\d)\)', src).group(1))
    return dict(m371=m371, b372=b372, order=order, seam=seam, zone=zone, forbid=forbid, q_fixed=q_fixed, q1=q1_start)


def arrival(mid_from, name):
    """where a gate's transfer script sets the player down"""
    ev = next(e for e in _spec(mid_from)['events'] if e.get('name') == name)
    src = ' '.join(c['script'] for p in ev['pages'] for c in p.get('commands') or [] if isinstance(c, dict) and 'script' in c)
    g = lambda k: int(re.search(r'player_new_%s = (\d+)' % k, src).group(1))
    return g('map_id'), g('x'), g('y')


class Room:
    """one built room: its events by id, its overlay squares, the tracer, and Built passability"""
    def __init__(self, mid, dynamic=()):
        self.mid = mid
        self.b = BT.Built([mid])
        self.m = self.b.maps[mid]
        self.events = [e for _, e in sorted(self.m.events.items())]
        self.by_name = {e.name: e for e in self.events}
        self.beam = {(e.x, e.y) for e in self.events if e.name.startswith('Beam ')}
        self.dynamic = set(dynamic)                       # names of events that move (boulders): placed by the state
        for n in self.dynamic:                            # ... so Built forgets where they stand in the rxdata
            e = self.by_name[n]
            self.b.ev[(mid, e.x, e.y)] = [o for o in self.b.ev[(mid, e.x, e.y)] if o is not e]
        self.static_dev = {}
        for e in self.events:
            if e.name in self.dynamic or not DEV.match(e.name): continue
            self.static_dev.setdefault((e.x, e.y), e.name)  # the first by id on a square
        self.cells = {(mid, x, y) for y in range(self.m.height) for x in range(self.m.width)}
        self.blocked = set()
        for e in _spec(mid)['events']:                    # the warps and exits out: not part of the room
            if e.get('type') in ('warp', 'exit', 'door') or (e.get('type') == 'event' and e.get('to')):
                self.blocked.add((mid, e['at'][0], e['at'][1]))

    def facing(self, name):
        return self.by_name[name].pages[0].graphic.direction

    def trace(self, lamp, colour, state, boulders=(), lamp_dir=None):
        """PrismfallPuzzles.beam: {receptor name: colour}; state = {mirror name: k}"""
        src = self.by_name[lamp]
        dev_at = dict(self.static_dev)
        for (x, y) in boulders:                           # boulders come after the static events by id: a boulder on
            dev_at.setdefault((x, y), 'Boulder')          # a square that already holds a device changes nothing there
        lit, seen = {}, set()
        q = deque([(src.x, src.y, lamp_dir or self.facing(lamp), colour)])
        while q:
            x, y, d, c = q.popleft()
            for _ in range(200):
                x += D[d][0]; y += D[d][1]
                if not (0 <= x < self.m.width and 0 <= y < self.m.height) or (x, y, d, c) in seen: break
                seen.add((x, y, d, c))
                name = dev_at.get((x, y))
                kind = DEV.match(name).group(1) if name else None
                if kind == 'Receptor':
                    lit[name] = c; break
                if kind in ('Block', 'Boulder'): break
                if kind == 'Mirror':
                    d = SLASH[d] if state.get(name, 0) % 2 == 0 else BACKSL[d]; continue
                if kind == 'Prism':
                    for s in SIDES[d]: q.append((x, y, s, c))
                    continue
                if kind == 'Filter':
                    f = re.match(r'^Filter (\d)', name)
                    c = int(f.group(1)) if f else c; continue
                if (x, y) not in self.beam: break
        return lit

    def around(self, x, y):
        return [(self.mid, x + dx, y + dy) for dx, dy in D.values()]

    @staticmethod
    def gkey(g):
        return tuple(sorted(g[0].items())), tuple(sorted(g[1].items()))

    def adj(self, g):
        """the walk graph of one game state (switches / variables), built once: {cell: [cells a step away]}"""
        k = self.gkey(g)
        if not hasattr(self, '_adj'): self._adj = {}
        if k not in self._adj:
            vars_, sw = g
            ok = {c for c in self.cells if c not in self.blocked and self.b.passable(c, vars_, sw)}
            self._adj[k] = {c: [n for n in self.around(c[1], c[2]) if n in ok and self.b.can_move(c, n, vars_, sw)] for c in ok}
        return self._adj[k]

    def passable_fn(self, game, extra_solid=lambda v: ()):
        def passable(cell, v):
            if (cell[1], cell[2]) in extra_solid(v): return False
            return cell in self.adj(game(v))
        return passable

    def move_ok_fn(self, game):
        def move_ok(c, n, v):
            return n in self.adj(game(v)).get(c, ())
        return move_ok


class Fast(Model):
    """core.Model with the room's cached walk graph (and the state's moving solids) for the flood fill"""
    def region(self, cell, v):
        g = self.room.adj(self.game(v))
        solid = {(self.room.mid, x, y) for x, y in self.solid(v)}
        seen = {cell}; q = [cell]
        while q:
            for n in g.get(q.pop(), ()):
                if n not in seen and n not in solid:
                    seen.add(n); q.append(n)
        return frozenset(seen)


# ---------------------------------------------------------------------------------------------------------- 370 TEACH
def model_370():
    r = Room(370)
    gate = r.by_name['North Gate to Prism Gallery']
    T = ['Mirror T1', 'Mirror T2']

    def game(v): return {}, {S_TEACH: v[2]}

    def toggle(i):
        def act(v, c):
            w = list(v); w[i] ^= 1
            lit = r.trace('Lamp 370', 1, {T[0]: w[0], T[1]: w[1]})
            if not w[2] and lit.get('Receptor Gate370'): w[2] = True
            return tuple(w), c
        return act
    devs = [Device(T[i], [c for c in r.around(r.by_name[T[i]].x, r.by_name[T[i]].y)], toggle(i), T[i]) for i in (0, 1)]
    m = Fast('g13_370 (Lamp Room, TEACH) [built map]', r.cells, r.passable_fn(game), (370, 12, 19), (1, 1, False), devs,
             [(370, gate.x, gate.y)])
    m.move_ok = r.move_ok_fn(game)
    m.room, m.game, m.solid = r, game, lambda v: ()
    return m


# ---------------------------------------------------------------------------------------------------------- 371 TWIST
def model_371():
    r = Room(371)
    tb = tables()
    M = sorted(tb['m371'])                                                   # Mirror M1..M6
    start = tuple(tb['m371'][n] for n in M)
    gate = r.by_name['North Gate to Quarry']
    arr = arrival(370, 'North Gate to Prism Gallery')
    assert arr[0] == 371, arr

    def game(v): return {}, {S_GATE_1: v[6], S_SIDE: v[7]}

    def recalc(w):
        lit = r.trace('Lamp 371', 4, dict(zip(M, w[:6])))
        if lit.get('Receptor Alarm'):
            return start + tuple(w[6:])                                      # CRACK: every mirror snaps back
        if lit.get('Receptor Side371') and not w[7]: w[7] = True
        if lit.get('Receptor Gate371') == 2 and not w[6]: w[6] = True
        return tuple(w)

    def toggle(i):
        def act(v, c):
            w = list(v); w[i] ^= 1
            return recalc(w), c
        return act

    def reset(v, c): return start + tuple(v[6:]), c
    devs = [Device(M[i], r.around(r.by_name[M[i]].x, r.by_name[M[i]].y), toggle(i), M[i]) for i in range(6)]
    lever, pell = r.by_name['Reset Mirrors Lever'], r.by_name['Pell (Prism Gallery)']
    stand_reset = r.around(lever.x, lever.y) + r.around(pell.x, pell.y)
    devs.append(Device('reset', stand_reset, reset, 'reset the mirrors'))
    m = Fast('g13_371 (Prism Gallery, TWIST) [built map]', r.cells, r.passable_fn(game), arr, start + (False, False), devs,
             [(371, gate.x, gate.y)], resets=stand_reset)
    m.move_ok = r.move_ok_fn(game)
    m.room, m.game, m.solid = r, game, lambda v: ()
    return m


def proof_371_side():
    """the white side crystal opens the alcove: its Max Revive is out of reach until S369, and reachable after it"""
    m = model_371()
    r = m.room
    item = next((e for e in r.events if e.name == 'Prism Gallery Max Revive'), None)
    if item is None: return True, ['  371: no Max Revive in the alcove (nothing to check)']
    near = set(r.around(item.x, item.y))
    dist, prev, regs, edges, emb = m.explore()
    side = [k for k in dist if k[1][7]]
    if not side: return False, ['FAIL g13_371: the side crystal never lights (S369 unreachable)']
    shut = [k for k in dist if not k[1][7] and regs[k] & near]
    if shut: return False, ['FAIL g13_371: the Max Revive alcove is reachable while its shutter is closed, e.g. vars %r' % (shut[0][1],)]
    ok = any(regs[k] & near for k in side)
    return ok, ['  371: the side crystal opens the alcove (S369 in %d of %d states; the Max Revive is reached only then)'
                % (len(side), len(dist))] if ok else ['FAIL g13_371: the Max Revive is out of reach even with the shutter open']


# ---------------------------------------------------------------------------------------------------------- 372 COMBINE
def model_372(stage=None):
    tb = tables()
    names = sorted(tb['b372'])
    r = Room(372, dynamic=names)
    x0, x1, y0, y1 = tb['zone']
    forbid = tb['forbid']
    fixed = {}
    for e in r.events:                                                       # what a pushed boulder may not land on
        if e.name in names or e.name.startswith('Beam '): continue
        fixed[(e.x, e.y)] = e.name
    qstate = dict(tb['q_fixed'])
    gate = r.by_name['North Gate to Warden Arena']
    arr = arrival(371, 'North Gate to Quarry')
    assert arr[0] == 372, arr
    start_b = frozenset(tb['b372'].values())

    def game(v): return {V_GLOW: v[1]}, {S_GATE_2: v[2]}

    def recalc(q1, glow, s366, bs):
        while True:
            col = glow % 4 + 1
            st = dict(qstate, **{'Mirror Q1': q1})
            lit1 = r.trace('Lamp 1', col, st, bs)
            lit2 = r.trace('Lamp 2', col, st, bs)
            if glow == 0 and lit1.get('Receptor PracticeRed') == 1: glow = 1; continue
            if glow == 1 and lit1.get('Receptor PracticeBlue') == 2: glow = 2; continue
            if glow == 2 and lit2.get('Receptor Green372') == 3 and not lit2.get('Receptor Amethyst372'): glow = 3; continue
            if glow == 3 and not s366 and lit2.get('Receptor Amethyst372') == 4 and not lit2.get('Receptor Green372'):
                s366 = True
            return q1, glow, s366, bs

    def toggle_q1(v, c):
        return recalc(v[0] ^ 1, v[1], v[2], v[3]), c

    def push(d):
        dx, dy = D[d]
        def act(v, c):
            b = (c[1] + dx, c[2] + dy)
            if b not in v[3]: return None
            n = (b[0] + dx, b[1] + dy)
            if not (x0 <= n[0] <= x1 and y0 <= n[1] <= y1) or n in forbid or n in fixed or n in v[3]: return None
            return recalc(v[0], v[1], v[2], (v[3] - {b}) | {n}), c
        return act

    def winch(v, c):
        return recalc(v[0], v[1], v[2], start_b), c
    zone_ring = {(372, x, y) for x in range(x0 - 1, x1 + 2) for y in range(y0 - 1, y1 + 2)}
    q1 = r.by_name['Mirror Q1']
    lever, foreman = r.by_name['Reset Quarry Boulders'], r.by_name['Quarry Foreman']
    stand_reset = r.around(lever.x, lever.y) + r.around(foreman.x, foreman.y)
    devs = [Device('Q1', r.around(q1.x, q1.y), toggle_q1, 'Q1')]
    devs += [Device('push %s' % {2: 'down', 4: 'left', 6: 'right', 8: 'up'}[d], sorted(zone_ring), push(d),
                    'push %s' % {2: 'down', 4: 'left', 6: 'right', 8: 'up'}[d]) for d in (8, 2, 4, 6)]
    devs.append(Device('winch', stand_reset, winch, 'the winch (boulders back)'))
    v0 = recalc(tb['q1'], 0, False, start_b)
    if stage == 'upper':                                                     # from the glow at green, start boulders
        v0 = recalc(v0[0], 2, False, start_b)
        devs = [d for d in devs if d.name != 'Q1']
    # vars = (q1, glow, s366, frozenset of the boulders' squares): the runtime treats the three alike, the winch puts all
    # three back
    m = Fast('g13_372 (Quarry, COMBINE)%s [built map]' % (' upper' if stage else ''), r.cells,
             r.passable_fn(game, lambda v: v[3]), arr, v0, devs, [(372, gate.x, gate.y)], resets=stand_reset)
    m.move_ok = r.move_ok_fn(game)
    m.room, m.game, m.solid = r, game, lambda v: v[3]
    plain = [d for d in devs if not d.name.startswith('push ')]
    pushes = {d.name: d for d in devs if d.name.startswith('push ')}

    def moves(reg, v, skip=()):
        """core.Model.moves, but a push is only tried from the square behind each boulder (same results, fewer calls)"""
        for d in plain:
            if d.name in skip: continue
            done = set()
            for c in d.stand:
                if c not in reg: continue
                res = d.act(v, c)
                if res is None or res in done: continue
                done.add(res); yield d, c, res
        for dd, (dx, dy) in D.items():
            dev = pushes['push %s' % {2: 'down', 4: 'left', 6: 'right', 8: 'up'}[dd]]
            if dev.name in skip: continue
            for b in sorted(v[3]):
                c = (372, b[0] - dx, b[1] - dy)
                if c not in reg: continue
                res = dev.act(v, c)
                if res is not None: yield dev, c, res
    m.moves = moves
    zone = {(372, x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
    rings = {}

    def ring(v):
        """the walkable squares outside the zone joined to the stairs without crossing it (P4: that is all of them)"""
        k = Room.gkey(game(v))
        if k not in rings:
            g = r.adj(game(v))
            seen = {arr}; q = [arr]
            while q:
                for n in g[q.pop()]:
                    if n not in zone and n not in seen: seen.add(n); q.append(n)
            inner = set(g) - seen                     # the zone, and the few squares reached only through it
            rings[k] = (frozenset(seen), {c for c in seen if any(n in inner for n in g[c])}, inner)
        return rings[k]

    def zone_reach(v, solid):
        """the squares inside (the zone and its pockets) the walker reaches from outside, around the boulders"""
        g = r.adj(game(v))
        rg, edge, inner = ring(v)
        seen = set(); q = [n for c in edge for n in g[c] if n in inner and n not in solid]
        seen.update(q)
        while q:
            for n in g[q.pop()]:
                if n in inner and n not in seen and n not in solid: seen.add(n); q.append(n)
        return seen

    def region(cell, v):
        solid = {(372, x, y) for x, y in v[3]}
        rg = ring(v)[0]
        zr = zone_reach(v, solid)
        if cell in rg or cell in zr: return rg | zr
        return Fast.region(m, cell, v)                                         # (never, by P1: kept exact anyway)
    m.region, m.ring, m.zone_reach, m.zone = region, ring, zone_reach, zone
    return m


def proof_372():
    """The boulder squares make the full state space large (positions, not decisions), so 372 is proved in parts that
    together say what verify() says (solvable; no soft-lock):
      P1 no trap: over EVERY boulder layout the pushes can reach (the push graph, searched whole), the walker is never
         cut off from the stairs: so the winch (and the foreman's reset, both downstairs) is always in reach, and the
         winch puts the three boulders back on their start squares, the glow kept;
      P2 the lower lamp never meets the boulder zone (so the glow's red -> blue -> green steps don't care where the
         boulders are), and the upper lamp never meets the Q mirrors (so Q1 is inert from the green glow on);
      P3 from the start layout at every glow the amethyst gate can be opened (shortest solutions by BFS on the exact
         rules: red, whose solution runs through blue and green, and amethyst), the walk exact (Built passability, the
         boulders solid);
      P4 the gate's approach and the stairs lie outside the zone and are joined for every layout (the boulders never
         leave the zone). P1 + P3 + P4: every reachable state can reach the gate (through the winch if need be)."""
    from .proofcache import cached
    def run():
        m = model_372()
        r, tb = m.room, tables()
        x0, x1, y0, y1 = tb['zone']
        zone = {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
        out, ok = [], True
        g0 = r.adj(m.game(m.vars0))
        lever, foreman = r.by_name['Reset Quarry Boulders'], r.by_name['Quarry Foreman']
        resets = set(r.around(lever.x, lever.y) + r.around(foreman.x, foreman.y)) & set(g0)
        stairs = m.start
        # P4: the cells outside the zone are joined (stairs, gate approach, winch) whatever the boulders do
        ring = {c for c in g0 if (c[1], c[2]) not in zone}
        seen = {stairs}; q = [stairs]
        while q:
            for n in g0[q.pop()]:
                if n in ring and n not in seen: seen.add(n); q.append(n)
        gate = (372, r.by_name['North Gate to Warden Arena'].x, r.by_name['North Gate to Warden Arena'].y)
        open_gate = r.adj(({V_GLOW: 3}, {S_GATE_2: True}))
        approach = [c for c in r.around(gate[1], gate[2]) if gate in open_gate.get(c, ())]
        if not (resets <= seen and any(c in seen for c in approach)):
            ok = False; out.append('FAIL g13_372: outside the zone, the stairs, the winch and the gate are not joined')
        else:
            out.append('  P4: outside the boulder zone the stairs, the winch / foreman and the gate approach are joined (%d squares; '
                       '%d more are reached only through the zone and count as inside)' % (len(seen), len(ring - seen)))
        # P2: the lamps' reach
        low, up = set(), set()
        for col in (1, 2, 3, 4):
            for q1 in (0, 1):
                st = dict(tb['q_fixed'], **{'Mirror Q1': q1})
                low |= _visited(r, 'Lamp 1', col, st)
                up |= _visited(r, 'Lamp 2', col, st)
        qsq = {(e.x, e.y) for e in r.events if e.name.startswith('Mirror Q')}
        if low & zone or up & qsq:
            ok = False; out.append('FAIL g13_372: the lamps cross (lower in the zone %r, upper on a Q mirror %r)' % (sorted(low & zone)[:3], sorted(up & qsq)))
        else:
            out.append('  P2: the lower lamp stays out of the boulder zone, the upper lamp never meets a Q mirror')
        # P1: the push graph, whole
        n_lay, trapped = _push_graph(m, r, tb, zone, stairs)
        if trapped:
            ok = False; out.append('FAIL g13_372: a push can cut the walker off from the stairs, e.g. %r' % (trapped,))
        else:
            out.append('  P1: %d boulder layouts reachable; in none of them is the walker cut off from the stairs (the winch is always in reach)' % n_lay)
        # P3: from the start layout at every glow, shortest solutions on the exact rules
        best = None
        # glow 0 is the room as you enter it; its shortest solution passes through the start layout at the blue and
        # green glows (after one and two Q1 turns), so those are solved by its suffixes; amethyst is checked on its own
        for glow in (0, 3):
            v = (tb['q1'] if glow == 0 else 0, glow, False, m.vars0[3])
            path = _shortest(m, v)
            if path is None:
                ok = False; out.append('FAIL g13_372: from the start layout at glow %d the gate cannot be opened' % glow)
            else:
                out.append('  P3: from the start layout at glow %d: %d moves (%s)' % (glow, len(path), ' > '.join(path)))
                if glow == 0: best = path
        cap = RATING_BUDGET[RATING][0]
        if best is not None:
            if len(best) != 7:
                ok = False; out.append('FAIL g13_372: the shortest solution is %d moves, the design reads 7' % len(best))
            if len(best) > cap:
                ok = False; out.append('FAIL g13_372: %d moves, over rating %d\'s cap %d' % (len(best), RATING, cap))
            else:
                out.append('  rated %d/10: shortest %d of %d moves' % (RATING, len(best), cap))
        out.insert(0, '%s g13_372 (Quarry, COMBINE) [built map]: %s' % ('ok  ' if ok else 'FAIL', 'solvable, no soft-lock' if ok else 'see below'))
        return ok, out
    return cached('g13_372_quarry', __file__, (371, 372), run)


def _visited(r, lamp, col, st):
    """the squares a lamp's beam crosses (the tracer, recording)"""
    seen = set()
    src = r.by_name[lamp]
    q = deque([(src.x, src.y, r.facing(lamp), col)])
    dev_at = dict(r.static_dev)
    while q:
        x, y, d, c = q.popleft()
        for _ in range(200):
            x += D[d][0]; y += D[d][1]
            if not (0 <= x < r.m.width and 0 <= y < r.m.height) or (x, y, d, c) in seen: break
            seen.add((x, y, d, c))
            name = dev_at.get((x, y))
            kind = DEV.match(name).group(1) if name else None
            if kind in ('Receptor', 'Block', 'Boulder'): break
            if kind == 'Mirror':
                d = SLASH[d] if st.get(name, 0) % 2 == 0 else BACKSL[d]; continue
            if kind == 'Prism':
                for s in SIDES[d]: q.append((x, y, s, c))
                continue
            if kind == 'Filter': continue
            if (x, y) not in r.beam: break
    return {(x, y) for x, y, _, _ in seen}


def _push_graph(m, r, tb, zone, stairs):
    """every boulder layout the pushes reach (from any square the walker can stand on), and on EVERY push the square the
    walker pushed from is still joined to the stairs afterwards; returns (layouts, a trap or None)"""
    x0, x1, y0, y1 = tb['zone']
    forbid = tb['forbid']
    fixed = {(e.x, e.y) for e in r.events if not e.name.startswith('Beam ') and not e.name.startswith('Boulder')}
    mid = r.mid
    v = m.vars0
    rg = m.ring(v)[0]
    start = v[3]
    todo = deque([start]); seen = {start}
    while todo:
        lay = todo.popleft()
        solid = {(mid, x, y) for x, y in lay}
        reach = rg | m.zone_reach(v, solid)
        for b in lay:
            for d, (dx, dy) in D.items():
                c = (mid, b[0] - dx, b[1] - dy)
                if c not in reach: continue
                n = (b[0] + dx, b[1] + dy)
                if not (x0 <= n[0] <= x1 and y0 <= n[1] <= y1) or n in forbid or n in fixed or n in lay: continue
                new = (lay - {b}) | {n}
                if c not in rg and c not in m.zone_reach(v, {(mid, x, y) for x, y in new}):
                    return len(seen), (sorted(lay), b, n)
                if new not in seen:
                    seen.add(new); todo.append(new)
    return len(seen), None


def _shortest(m, v0):
    """BFS on the exact model from vars v0 at the arrival; stops at the first state whose region holds the gate"""
    k0, r0 = m.key(m.start, v0)
    prev = {k0: None}; regs = {k0: r0}; q = deque([k0])
    while q:
        k = q.popleft(); r = regs[k]; v = k[1]
        if r & m.goal:
            path = []
            while prev[k]: path.append(prev[k][1]); k = prev[k][0]
            return path[::-1]
        for d, c, (v2, c2) in m.moves(r, v):
            k2, r2 = m.key(c2, v2)
            if k2 not in prev:
                prev[k2] = (k, d.label); regs[k2] = r2; q.append(k2)
    return None


# ---------------------------------------------------------------------------------------------------------- 374 MASTERY
def proof_374():
    tb = tables()
    r = Room(374)
    out, ok = [], True
    for d, (col, rec) in sorted(tb['seam'].items()):
        lit = r.trace('Lamp 374', col, {}, lamp_dir=d)
        if lit != {rec: col}:
            ok = False; out.append('FAIL g13_374: aiming %d lights %r, not %s' % (d, lit, rec))
    order = tb['order']
    names = [tb['seam'][d][1].split()[-1] for d in order]

    def actions(s):
        return [('aim %s' % tb['seam'][d][1].split()[-1], (s + 1) if (s < 4 and order[s] == d) else (4 if s == 4 else 0))
                for d in (8, 6, 2, 4)]
    k, lines = machine('g13_374 (Bastian\'s Seam, MASTERY)', 0, actions, lambda s: s == 4, moves=4)
    ok &= k; out = lines + out
    want = ['SeamAmethyst', 'SeamRed', 'SeamGreen', 'SeamBlue']
    if names != want:
        ok = False; out.append('FAIL g13_374: the seam order is %r, Bastian\'s story says %r' % (names, want))
    else:
        out.append('  the order is Bastian\'s long cut: amethyst, red, green, blue (363 and the 370 plaque)')
    # the alcove: its cache is out of reach until S367
    cache = r.by_name.get('Telluric Seed Cache')
    if cache:
        def reach(sw):
            m = Fast('374 walk', r.cells, r.passable_fn(lambda v: ({}, {S_STORY: sw})), (374, 3, 10), 0, [], [])
            m.room, m.game, m.solid = r, (lambda v: ({}, {S_STORY: sw})), lambda v: ()
            return m.region((374, 3, 10), 0)
        near = set(r.around(cache.x, cache.y))
        shut, open_ = bool(reach(False) & near), bool(reach(True) & near)
        if shut or not open_:
            ok = False; out.append('FAIL g13_374: the Telluric Seed cache reachable shut=%s open=%s' % (shut, open_))
        else:
            out.append('  the alcove (Telluric Seeds, Light Clay, the note) opens only on the full sequence')
    return ok, out


def proof_rooms():
    out, ok = [], True
    for make, kw in ((model_370, dict(moves=2, without={'mirror T2': ['Mirror T2']}, rating=RATING)),
                     (model_371, dict(moves=3, without={'mirror M4': ['Mirror M4']}, rating=RATING))):
        try:
            k, lines = verify(make(), **kw)
        except FileNotFoundError as e:
            return True, ['skip g13: %s' % e]
        ok &= k; out += lines
    return ok, out


def _skip(fn):
    def run():
        try:
            return fn()
        except FileNotFoundError as e:
            return True, ['skip g13: %s' % e]
    return run


CHECKS = []
EXTRA = [_skip(proof_rooms), _skip(proof_371_side), _skip(proof_372), _skip(proof_374)]
ROOMS = {}
