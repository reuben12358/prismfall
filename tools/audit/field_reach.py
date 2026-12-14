#!/usr/bin/env python3
"""field_reach.py - walk the built world with only the field moves the player's badges allow, the way a player
trying to break the game would, and report where the main path needs a move that isn't there yet, and where the
player can walk into a place with no way back out.

The flood fill is mapgen/reach.py's (the engine's own passability, read from maps_out/Data), changed in three ways:
  * Surf only with Surf's badge count, waterfalls with Waterfall's, RockClimb cliffs with Rock Climb's; Cut trees,
    Rock Smash rocks and Strength boulders stay solid until their move is allowed (FIELD_MOVE_BADGES in
    plugins/Prismfall Core/001_Config.rb);
  * it fills from ONE arrival at a time, so a pocket you can drop into but not leave shows up;
  * it follows the player between maps: doors, warps and scripted transfers (any page, so a superset of every story
    state), map edges, and Fly to visited towns once Fly's badge count is reached.

Checks, per badge count 0-18 (the story segment the player is in; design/maps.json gives each map's segment):
  gym       the map where Warden N+1's battle is must be reachable with N badges (no move from later in the game),
  hm        the map that hands out each field move must be reachable with that move's badge count,
  trap      an arrival (where a transfer, a fall or a scripted move puts the player) on a map the story has opened by
            then, from which nothing leads back to the start with the moves of that segment - the player is stuck
            unless an Escape Rope or a lost battle saves them.

    python3 -I tools/audit/field_reach.py [--badges N] [--verbose]
Story events are a superset (every page counts), so a "reachable" here may still be story-locked; an "unreachable" is
a real block (or an area the fill can't model: puzzle rooms and scripted relocations, marked approximate)."""
import argparse, glob, os, re, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, 'mapgen')
sys.path.insert(0, MAPGEN)
import reach as R  # noqa: E402

BIT, DIRS, WATER, SOLID, NONE = R.BIT, R.DIRS, R.WATER, R.SOLID, R.NONE
OBSTACLE = {'pbCut': 'CUT', 'pbRockSmash': 'ROCKSMASH', 'pbStrength': 'STRENGTH', 'pbPushThisBoulder': 'STRENGTH',
            'pfm_smash_silk': 'CUT'}


def field_badges():
    src = open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '001_Config.rb'), encoding='utf-8').read()
    blk = src[src.index('FIELD_MOVE_BADGES = {'):]
    blk = blk[:blk.index('}')]
    return {k: int(v) for k, v in re.findall(r':(\w+)\s*=>\s*(\d+)', blk)}


class CapView(R.MapView):
    """MapView with only some field moves."""

    def __init__(self, mid, m, ts, caps):
        super().__init__(mid, m, ts)
        self.caps = caps
        self.climb = {}                                   # (x, y) of a RockClimb event -> steps
        for ev in m.events.values():
            s = ' '.join(R.scripts(pg) for pg in ev.pages)
            need = {mv for k, mv in OBSTACLE.items() if re.search(r'\b%s\b' % k, s)}
            if need and not need <= caps:
                self.opts[ev.id] = {SOLID}
            mm = re.match(r'RockClimb(?:\((\d+)\))?', ev.name or '')
            if mm and 'ROCKCLIMB' in caps:
                self.climb[(ev.x, ev.y)] = int(mm.group(1) or 2)
        self._ok = {}

    def water_kind(self, x, y):
        for z in (2, 1, 0):
            t = int(self.L[z, y, x])
            if t == 0: continue
            tg = self.tag(t)
            if tg in (0, 13, 15): continue
            return tg
        return 0

    def steps(self, x, y):
        """reach.MapView.steps, with Surf only when allowed and waterfalls only with Waterfall."""
        surf = 'SURF' in self.caps
        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy
            if not self.valid(nx, ny): continue
            b, ob = BIT[(dx, dy)], BIT[(-dx, -dy)]
            foot = self.ok(x, y, b, False) and self.ok(nx, ny, ob, True)
            if foot and self.ledge(nx, ny):
                lx, ly = x + 2 * dx, y + 2 * dy
                if self.ok(lx, ly, 0, True): yield (lx, ly)
                continue
            if foot:
                yield (nx, ny); continue
            if not surf: continue
            if self.water_kind(nx, ny) == 8 and 'WATERFALL' not in self.caps: continue
            if self.water(nx, ny) and self.ok(nx, ny, ob, True, surf=True) and \
                    (not self.water(x, y) or self.ok(x, y, b, False, surf=True)):
                yield (nx, ny); continue
            if self.water(x, y) and self.ok(nx, ny, ob, True): yield (nx, ny)
        # a RockClimb cliff event next to us: climb its steps in that direction
        for dx, dy in DIRS:
            k = (x + dx, y + dy)
            if k in self.climb:
                n = self.climb[k]
                tx, ty = x + dx * (n + 1), y + dy * (n + 1)
                if self.valid(tx, ty) and self.ok(tx, ty, 0, True):
                    yield (tx, ty)


class World:
    def __init__(self):
        self.specs = []
        for f in sorted(glob.glob(os.path.join(MAPGEN, 'specs', '*.yaml'))):
            for s in yaml.safe_load_all(open(f, encoding='utf-8')):
                if isinstance(s, dict) and 'id' in s: self.specs.append(s)
        self.by_id = {s['id']: s for s in self.specs}
        self.rc = R.Reach(self.specs)
        self.maps = self.rc.maps
        self.views = {}
        self.conn = {}                                    # mid -> [(dir, to, span, to_span)]
        for s in self.specs:
            for c in s.get('connections', []) or []:
                if c.get('type', 'edge') != 'edge' and 'dir' not in c: continue
                d = c['dir'][0].upper()
                a, b = int(c.get('offset', 0)), int(c.get('to_offset', 0))   # tile a on this edge meets tile b on theirs
                self.conn.setdefault(s['id'], []).append((d, c['to'], b - a))
                back = {'N': 'S', 'S': 'N', 'W': 'E', 'E': 'W'}[d]
                self.conn.setdefault(c['to'], []).append((back, s['id'], a - b))
        self.exits = {mid: list(self.exit_events(mid)) for mid in self.maps}
        self.fly = {}
        for s in self.specs:
            hs = (s.get('metadata') or {}).get('HealingSpot')
            if hs: self.fly[s['id']] = (int(hs[0]), int(hs[1]), int(hs[2]))

    def view(self, mid, caps):
        k = (mid, frozenset(caps))
        if k not in self.views:
            m = self.maps[mid]
            self.views[k] = CapView(mid, m, self.rc.tsets[m.tileset_id], caps)
        return self.views[k]

    def exit_events(self, mid):
        """(event, target map, x, y): every transfer on the map (any page)."""
        m = self.maps[mid]
        for ev, pg, tm, x, y in R.transfers(m):
            yield ev, (mid if tm is None else tm), x, y
        for ev, tm, fix in R.swaps(m):
            for x, y in fix or []:
                yield ev, tm, x, y

    def flood(self, mid, start, caps):
        V = self.view(mid, caps)
        seen = set(); todo = [start]
        while todo:
            c = todo.pop()
            if c in seen or not V.valid(*c): continue
            seen.add(c)
            for n in V.steps(*c):
                if n not in seen: todo.append(n)
        return V, seen

    def out_of(self, mid, start, caps):
        """arrivals reachable from one arrival on a map: [(map, x, y, how)]"""
        V, seen = self.flood(mid, start, caps)
        out = []
        for ev, tm, x, y in self.exits.get(mid, []):
            if R.reached(V, ev, seen) or (ev.x, ev.y) in seen:
                out.append((tm, x, y, '"%s"' % ev.name))
        for d, to, off in self.conn.get(mid, []):
            if to not in self.maps: continue
            T = self.maps[to]
            for (x, y) in sorted(seen):
                hit = (d == 'N' and y == 0) or (d == 'S' and y == V.H - 1) or (d == 'W' and x == 0) or (d == 'E' and x == V.W - 1)
                if not hit: continue
                along = x if d in 'NS' else y
                lim = T.width if d in 'NS' else T.height
                if not (0 <= along + off < lim): continue
                if d == 'N': tx, ty = along + off, T.height - 1
                elif d == 'S': tx, ty = along + off, 0
                elif d == 'W': tx, ty = T.width - 1, along + off
                else: tx, ty = 0, along + off
                out.append((to, tx, ty, 'edge %s of %d' % (d, mid)))
        return out, seen

    def explore(self, caps, start):
        """(maps reached, arrivals that can't get back to the start).  The way back may use Fly (once allowed, from
        any map with an outdoor HealingSpot town visited) but not Escape Rope or a blackout, which the player may lack."""
        done = {}; todo = [start]; visited = set()
        while todo:
            a = todo.pop()
            k = a[:3]
            if k in done or a[0] not in self.maps: continue
            outs, seen = self.out_of(a[0], (a[1], a[2]), caps)
            done[k] = [o[:3] for o in outs]
            visited.add(a[0])
            for o in outs:
                if o[:3] not in done: todo.append(o)
        fly = [f for m, f in self.fly.items() if m in visited] if 'FLY' in caps else []
        for f in fly:
            if f not in done and f[0] in self.maps:
                outs, _ = self.out_of(f[0], (f[1], f[2]), caps); done[f] = [o[:3] for o in outs]
        # reverse reachability to the start
        back = {}
        for k, outs in done.items():
            for o in outs: back.setdefault(o, set()).add(k)
            for f in fly:
                back.setdefault(f, set()).add(k)        # Fly from anywhere (outdoors is close enough for a softlock check)
        ok = set(); todo = [start[:3]]
        while todo:
            k = todo.pop()
            if k in ok: continue
            ok.add(k); todo += list(back.get(k, ()))
        traps = [k for k in done if k not in ok]
        return visited, traps, done


def gym_maps(world):
    order = re.findall(r'trainer_type: :LEADER_(\w+)',
                       open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '001_Config.rb'), encoding='utf-8').read())[:18]
    out = {}
    for mid, m in world.maps.items():
        for ev in m.events.values():
            for pg in ev.pages:
                for mm in re.finditer(r'gym_battle\(\s*(?:pfm_gym\(:LEADER_(\w+)\)|(\d+))', R.scripts(pg)):
                    n = order.index(mm.group(1)) + 1 if mm.group(1) in order else int(mm.group(2) or 0)
                    out.setdefault(n, set()).add(mid)
    return [(i + 1, nm, out.get(i + 1, set())) for i, nm in enumerate(order)]


HM_MAPS = {'CUT': 125, 'FLASH': 193, 'STRENGTH': 210, 'SURF': 220, 'FLY': 270, 'ROCKCLIMB': 303, 'WATERFALL': 323,
           'DIVE': 400, 'ROCKSMASH': 544}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--badges', type=int, nargs='*')
    ap.add_argument('--verbose', action='store_true')
    ap.add_argument('--start', default='109,0,0')
    a = ap.parse_args()
    fb = field_badges()
    W = World()
    # the new game puts the player on the ferry (109); its arrival seeds are the transfers into it
    start_map = 109
    seeds = sorted(W.rc.seeds.get(start_map, [])) or [(10, 10)]
    start = (start_map, seeds[0][0], seeds[0][1], 'new game')
    gyms = gym_maps(W)
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'availability'))
    import by_badge as BB                                    # design/maps.json: the story segment (badges) of each map
    minfo = BB.map_info()
    seg = lambda mid: BB.seg_of(mid, minfo)
    problems = 0; cache = {}
    for b in (a.badges if a.badges is not None else range(0, 19)):
        caps = frozenset(mv for mv, n in fb.items() if b >= n)
        if caps not in cache: cache[caps] = W.explore(caps, start)
        visited, traps, done = cache[caps]
        line = ['badges %2d: moves %s; %d maps reachable' % (b, ','.join(sorted(caps)) or '-', len(visited))]
        if b < 18:
            n, nm, gm = gyms[b]
            if gm and not (gm & visited):
                # a gym whose way in runs through a puzzle room (water levels, swapped maps) is beyond this fill
                feeders = {mid for mid in W.maps for ev, tm, x, y in W.exits.get(mid, []) if tm in gm}
                approx = [f for f in feeders if f in visited and W.rc.why(f)]
                line.append('  GYM%s: Warden %d (%s) at map %s is NOT reachable with %d badges%s' % (
                    ' (approx)' if approx else '', n, nm, sorted(gm), b,
                    ' - its way in is through map %d, %s' % (approx[0], W.rc.why(approx[0])[0]) if approx else ''))
                if not approx: problems += 1
        for mv, mp in HM_MAPS.items():
            if fb.get(mv) == b and mp not in visited:
                line.append('  HM: %s is handed out on map %d, which is NOT reachable with %d badges' % (mv, mp, b))
                problems += 1
        if True:
            for t in sorted(traps):
                if seg(t[0]) > b: continue                       # the story doesn't bring the player here yet
                approx = W.rc.why(t[0])
                line.append('  TRAP%s: arriving on map %d at %d,%d, nothing leads back to the start with these moves%s' % (
                    '' if not approx else ' (approx)', t[0], t[1], t[2], '' if not approx else ' - ' + approx[0]))
                if not approx: problems += 1
        print('\n'.join(line))
    print('field_reach: %d problem(s)' % problems)


if __name__ == '__main__':
    main()
