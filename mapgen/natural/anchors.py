"""natural/anchors.py - what the story needs of a map's ground, read off the built map.

  land     cells the ground lets you stand on (whatever the people on it are doing)
  reach    the ones you can actually get to from the arrivals
  must     cells that stay open: where an event stands or is touched, the free cells beside it, a trainer's line of sight, every step
           somebody takes in a scene, where you arrive, and the mouth of every way out
  exits    [(x, y)] one middle cell for each way out of the map
  nodes    [(x, y, weight)] the things worth walking to

The redraw only ever takes land away (new land is a part of old land), so nothing that was shut can come open."""
import glob
import os
import pickle
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if HERE not in sys.path: sys.path.insert(0, HERE)
import yaml

DIRV = {2: (0, 1), 4: (-1, 0), 6: (1, 0), 8: (0, -1)}
STEP = {1: (0, 1), 2: (-1, 0), 3: (1, 0), 4: (0, -1), 5: (-1, 1), 6: (1, 1), 7: (-1, -1), 8: (1, -1)}
_R = None


def reach(base=None):
    global _R
    if _R is None:
        import reach as RE
        if base: RE.OUT = base
        ld = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
        specs = [d for f in sorted(glob.glob(os.path.join(HERE, 'specs', '*.yaml'))) for d in yaml.load_all(open(f, encoding='utf-8'), Loader=ld) if d]
        _R = RE.Reach(specs)
    return _R


def walked(m, land):
    """cells people and the player step on in the scenes and patrols of this map"""
    H, W = land.shape; out = set()
    inb = lambda x, y: 0 <= x < W and 0 <= y < H
    start = {e.id: (e.x, e.y) for e in m.events.values()}

    def run(pos, face, route):
        x, y = pos
        for c in route.list:
            d = None
            if c.code in STEP: d = STEP[c.code]
            elif c.code in (12, 13):
                dx, dy = DIRV.get(face, (0, 1)); d = (dx, dy) if c.code == 12 else (-dx, -dy)
            elif c.code == 14: d = tuple(c.parameters[:2])
            elif 16 <= c.code <= 19: face = {16: 2, 17: 4, 18: 6, 19: 8}[c.code]
            if d:
                x, y = x + d[0], y + d[1]
                if d in ((0, 1), (-1, 0), (1, 0), (0, -1)): face = {(0, 1): 2, (-1, 0): 4, (1, 0): 6, (0, -1): 8}[d]
                if inb(x, y): out.add((x, y))
        return (x, y), face

    for ev in m.events.values():
        for pg in ev.pages:
            g = pg.graphic
            if pg.move_type == 3 and pg.move_route: run((ev.x, ev.y), g.direction, pg.move_route)
            if pg.move_type in (1, 2):
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        if inb(ev.x + dx, ev.y + dy): out.add((ev.x + dx, ev.y + dy))
            if not any(c.code in (209, 202) for c in pg.list): continue
            here = [(ev.x, ev.y)] if pg.trigger in (1, 2) else [(ev.x + dx, ev.y + dy) for dx, dy in STEP.values() if abs(dx) + abs(dy) == 1 and inb(ev.x + dx, ev.y + dy) and land[ev.y + dy, ev.x + dx]]
            for p0 in here or [(ev.x, ev.y)]:
                pos = dict(start); pos[-1] = p0
                d = (ev.x - p0[0], ev.y - p0[1]); face = {-1: {(0, 1): 2, (-1, 0): 4, (1, 0): 6, (0, -1): 8}.get(d, 8)}
                for c in pg.list:
                    if c.code == 209:
                        who = c.parameters[0]; who = ev.id if who == 0 else who
                        if who in pos: pos[who], face[who] = run(pos[who], face.get(who, 2), c.parameters[1])
                    elif c.code == 202 and c.parameters[1] == 0:
                        who = c.parameters[0] or ev.id; pos[who] = tuple(c.parameters[2:4])
                        if inb(*pos[who]): out.add(pos[who])
    return out


def road_rooms():
    """{map: [(x0, y0, x1, y1)]}: the puzzle rooms on the roads, wall to wall (mapgen/puzzles/road.py)"""
    from puzzles import road as P
    out = {}
    for rid, spec in P.ROAD.items():
        room = P.ROOMS.get(rid.lower())
        if not spec.get('map') or not room or 'rows' not in spec: continue
        g = P.Grid(spec['rows']); x, y = room['start'][0] - g.start[0], room['start'][1] - g.start[1]
        out.setdefault(spec['map'], []).append((x, y, x + len(spec['rows'][0]) - 1, y + len(spec['rows']) - 1))
    return out


class Anchors:
    def __init__(self, mid):
        R = reach(); V = R.view(mid); m = V.m; self.m, self.V, self.mid = m, V, mid
        H, W = V.H, V.W; self.H, self.W = H, W
        self.land = np.array([[V.layers_ok(x, y, 0) or V.layers_ok(x, y, 0, bridge=True) for x in range(W)] for y in range(H)])
        self.water = np.array([[V.water(x, y) for x in range(W)] for y in range(H)])
        walk = np.array([[V.layers_ok(x, y, 0) or (V.layers_ok(x, y, 0, bridge=True) and any(V.tag(int(V.L[z, y, x])) == 15 for z in range(3))) for x in range(W)] for y in range(H)])
        self.water &= ~walk                                                     # steps and planks laid over water are ground
        under = self.water & ~np.array([[V.layers_ok(x, y, 0, surf=True) or V.layers_ok(x, y, 0, bridge=True, surf=True) for x in range(W)] for y in range(H)])
        self.water &= ~under; self.under = under                                # water with something solid standing on it
        self.land &= ~self.water & ~under
        self.bridge = np.array([[any(V.tag(int(V.L[z, y, x])) == 15 for z in range(3)) for x in range(W)] for y in range(H)])
        self.ledge = np.array([[V.ledge(x, y) for x in range(W)] for y in range(H)])
        self.partial = np.array([[self.land[y, x] and not self.bridge[y, x] and any(not V.layers_ok(x, y, b) for b in (1, 2, 4, 8)) for x in range(W)] for y in range(H)])
        seen, start = R.solve(mid)
        self.why = R.why(mid)
        self.reached = np.zeros((H, W), bool)
        for x, y in seen: self.reached[y, x] = True
        self.start = sorted(start)
        self.sides = R.sides.get(mid, set())
        self.seeds = set(c for c in R.seeds.get(mid, set()) if V.valid(*c)) | set(t for _i, t in R.local.get(mid, []))
        spec = R.by_id[mid]; self.spec = spec
        for p in spec.get('walk_from', []) or []: self.seeds.add(tuple(p))
        ok = self.land & self.reached
        must = np.zeros((H, W), bool); self.kind = {}; nodes = []; self.beside = []

        def add(x, y):
            if 0 <= x < W and 0 <= y < H and self.land[y, x]: must[y, x] = True

        for ev in m.events.values():
            x, y = ev.x, ev.y; add(x, y)
            solid = any(p.graphic.character_name and not p.through for p in ev.pages) or any(p.trigger == 0 and any(c.code not in (0, 108, 408) for c in p.list) for p in ev.pages)
            warp = any(c.code == 201 for p in ev.pages for c in p.list)
            seenish = any(p.graphic.character_name or p.graphic.tile_id for p in ev.pages)
            if warp:
                for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)): add(x + dx, y + dy)
            elif solid:                                                   # you talk to it from beside: any of these will do
                nb = [(x + dx, y + dy) for dx, dy in ((0, 1), (-1, 0), (1, 0), (0, -1)) if 0 <= x + dx < W and 0 <= y + dy < H and self.land[y + dy, x + dx] and self.reached[y + dy, x + dx]]
                if nb and not (self.land[y, x] and self.reached[y, x] and not any(p.graphic.character_name and not p.through for p in ev.pages)): self.beside.append(((x, y), nb))
            mm = re.search(r'(?:sight|trainer|counter)\((\d+)\)', ev.name or '', re.I)
            if mm:
                for p in ev.pages:
                    dx, dy = DIRV.get(p.graphic.direction, (0, 1))
                    for k in range(1, int(mm.group(1)) + 1):
                        if not (0 <= x + k * dx < W and 0 <= y + k * dy < H and self.land[y + k * dy, x + k * dx]): break
                        add(x + k * dx, y + k * dy)
            k = 'warp' if warp else 'trainer' if mm else 'person' if any(p.graphic.character_name and p.graphic.character_name.lower().startswith(('trainer', 'npc', 'pf_ow')) for p in ev.pages) else 'thing' if seenish else 'trigger' if any(p.trigger in (1, 2) for p in ev.pages) else 'spot' if solid else 'other'
            self.kind[ev.id] = k
            if (k in ('trainer', 'person', 'thing', 'spot') or warp) and (solid or warp): nodes.append((x, y, {'warp': 4, 'trainer': 3, 'person': 2, 'thing': 1.5, 'spot': 1}[k]))
        for x, y in walked(m, self.land): add(x, y)
        for x, y in self.seeds:
            add(x, y)
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)): add(x + dx, y + dy)
        for g in spec.get('gates', []) or []:
            c = g.get('at') if isinstance(g, dict) else None
            if c: add(*c[:2])
        for ev in m.events.values():                                   # scripted places on this map
            for p in ev.pages:
                for c in p.list:
                    if c.code in (355, 655):
                        for a, b in re.findall(r'moveto\(\s*(\d+)\s*,\s*(\d+)', str(c.parameters[0])): add(int(a), int(b))
        self.must = must; self.nodes = nodes
        # ways out: the open spans of a joined edge, and warps on or beside the border
        self.exits = []; self.edge = np.zeros((H, W), bool)
        for d in self.sides:
            line = [(x, 0) for x in range(W)] if d == 'N' else [(x, H - 1) for x in range(W)] if d == 'S' else [(0, y) for y in range(H)] if d == 'W' else [(W - 1, y) for y in range(H)]
            run = []
            for c in line + [None]:
                if c and ok[c[1], c[0]]: run.append(c)
                elif run:
                    self.exits.append(run[len(run) // 2]); 
                    for x, y in run: self.edge[y, x] = True
                    run = []
        warps = sorted({(ev.x, ev.y) for ev in m.events.values() if self.kind[ev.id] == 'warp'})
        left = set(warps)
        while left:
            st = [left.pop()]; grp = []
            while st:
                a = st.pop(); grp.append(a)
                for b in [b for b in left if abs(a[0] - b[0]) + abs(a[1] - b[1]) <= 2]: left.discard(b); st.append(b)
            grp.sort(); self.exits.append(grp[len(grp) // 2])
        # and where you come in by the border, when the way out is a story scene and not a plain warp
        for x, y in self.start:
            if min(x, y, W - 1 - x, H - 1 - y) <= 4 and ok[y, x] and all(abs(x - a) + abs(y - b) > 7 for a, b in self.exits): self.exits.append((x, y))

    def summary(self):
        import collections
        return '%d %dx%d land %d reached %d must %d exits %s %s %s' % (self.mid, self.W, self.H, self.land.sum(), (self.reached & self.land).sum(), self.must.sum(), self.exits, dict(collections.Counter(self.kind.values())), 'approx: ' + self.why[0][:60] if self.why else 'exact')


if __name__ == '__main__':
    reach('/home/claude/scratch/maps/base_out')
    for a in sys.argv[1:]: print(Anchors(int(a)).summary())
