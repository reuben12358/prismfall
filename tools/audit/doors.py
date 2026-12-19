#!/usr/bin/env python3
"""doors.py - walk every way off every built map and say which ones do not work as a door should (Reuben, 2026-12-19:
"go thru each and every map and make sure that all the doors / stairs and map elements that should result in a map
transition are working as intended").

check_map_events proves a transfer's target map exists; map_faults `land` that the landing is on the map and not inside
something solid; mapgen/reach.py that every door can be walked to. This looks at each door as a PAIR, and at the art:

  stuck     a way in whose landing has no way out at all: no door, no warp, no map edge, nothing to trigger
  noback    a walk-through door (touch, or an opening door) from A to B where nothing the player can reach from the
            landing leads back to A.  [low] when the page is a cutscene's (talk / autorun) or the door says it is
            one-way (a chute, a ledge, a slide, a drop, "one-way" in its name)
  mismatch  the way back to A exists but sets the player down somewhere else: more than FAR steps from the door they
            came through (or in a part of A the door can't be walked to from)
  facing    a door's landing faces the player back INTO the door they just came out of... not checked: Essentials keeps
            the direction given; see `bounce`
  bounce    a landing ON a touch-transfer tile that is always there and has no "onEvent?"/direction guard: in
            Essentials a transfer onto a touch event does not fire it, so this is only [low] (it fires on the next
            step off and back on), listed because it is where a door that "sends you straight back" comes from
  artdoor   map art that is a door, stairs, a ladder or a cave mouth (a tile that sits under a transfer in at least
            MIN_SEEN other places and under one at least RATIO of the times it is drawn) with no transfer on it or
            beside it
  openedge  a walkable tile on the edge of a map that the player can reach, on a side with no map connection and no
            transfer on the tile: the player walks to the end of the world and stops

    python3 -I tools/audit/doors.py [--map N ...] [--kind KIND] [--all] [--summary] [--json FILE]
Lines: `KIND map NNN "name" (x,y) "event": message`.  Exit 0 always (a hunting tool); `--strict` exits 1 when a
stuck / noback / mismatch line that is not [low] and not in design/doors_known.json is printed."""
import argparse, collections, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, 'mapgen')
sys.path.insert(0, MAPGEN)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reach as R        # noqa: E402
import map_faults as MF  # noqa: E402

FAR = 6                                       # steps between where a return sets you down and the door you used
MIN_SEEN, RATIO = 3, 0.7                     # artdoor: how sure a tile has to be a door
ONEWAY = re.compile(r'one[- ]?way|chute|slide|drop|fall|ledge|jump|pit\b|hole|trapdoor|whirl|current|eject|'
                    r'thrown|wash|sink|hatch \(down\)|escape|blackout|reset|restart|return to (?:start|entrance)|wrong turn|'
                    r'fast-?(?:exit|return)|return rope|shortcut|way out|back to (?:the )?(?:entrance|start|lobby)', re.I)
SCENE = re.compile(r'TrainerBattle|WildBattle|pbTrainerBattle|gym_battle|rival_battle|pf_event_battle|pf_chapter_card|'
                   r'pf_cutscene|pf_movie|Prismfall::Movies|pf_scene|Bosses\.wild_battle|pbWildBattle|wild_pair|partner_battle')
CUT = (3, 4)                                  # autorun, parallel
KNOWN = os.path.join(ROOT, 'design', 'doors_known.json')


def door_pages(V, ev):
    """(page, kind) for the pages of ev that send the player to another map at their first level or in a branch.
    kind: 'walk' (touch, or an opening door: the player walks through), 'talk' (action button), 'cut' (autorun)."""
    for pg in ev.pages:
        talk = sum(1 for c in pg.list if c.code == 101)
        if pg.trigger in CUT: k = 'cut'
        elif R.is_door(ev): k = 'walk'
        elif pg.trigger in (1, 2):
            # a touch page that talks, asks or fights before it moves the player is a scene's trigger, not a doorway
            k = 'scene' if talk >= 3 or any(c.code == 102 for c in pg.list) or SCENE.search(R.scripts(pg)) else 'walk'
        else: k = 'talk'
        yield pg, k


def flood(V, start, sink):
    seen = set(); todo = [c for c in start if V.valid(*c)]; landed = set(todo)
    while todo:
        c = todo.pop()
        if c in seen: continue
        seen.add(c)
        if c in sink and c not in landed: continue
        for n in V.steps(*c):
            if n not in seen: todo.append(n)
    return seen


def sinks(V):
    out = set()
    for (x, y), evs in V.at.items():
        for e in evs:
            if all(p.trigger in (1, 2) and V.over_trigger(e, p) and any(c.code == 201 and c.indent == 0 for c in p.list)
                   for p in e.pages) and not all(R.has_cond(p) for p in e.pages):
                out.add((x, y))
    return out


class Doors:
    def __init__(self, only=None):
        self.specs = MF.load_specs(); self.by_id = {s['id']: s for s in self.specs}
        self.RC = R.Reach(self.specs); self.maps = self.RC.maps; self.only = only
        self.out = []; self._sink = {}; self._region = {}
        # every cross-map transfer: src map -> [(ev, pg, kind, dst, x, y)]
        self.tr = collections.defaultdict(list)
        for sid, m in self.maps.items():
            V = self.RC.view(sid)
            kinds = {}
            for ev in m.events.values():
                for pg, k in door_pages(V, ev): kinds[(ev.id, id(pg))] = k
            for ev, pg, tm, x, y in R.transfers(m):
                if tm is None or tm == sid: continue
                self.tr[sid].append((ev, pg, kinds.get((ev.id, id(pg)), 'talk'), tm, x, y))
        self.swap_out = collections.defaultdict(set)             # maps a swap / plugin move leads to from here
        for tm, lst in self.RC.swap_in.items():
            for src, _why in lst: self.swap_out[src].add(tm)

    def name(self, mid): return self.by_id.get(mid, {}).get('name', '?')

    def F(self, kind, mid, pos, ev, msg, low=False):
        self.out.append({'kind': kind, 'map': mid, 'name': self.name(mid), 'pos': list(pos) if pos else None,
                         'event': ev, 'msg': msg, 'low': low})

    def sink(self, mid):
        if mid not in self._sink: self._sink[mid] = sinks(self.RC.view(mid))
        return self._sink[mid]

    def region(self, mid, x, y):
        """Cells the player can walk to from a landing at (x, y) on mid, using same-map warps they reach."""
        k = (mid, x, y)
        if k in self._region: return self._region[k]
        V = self.RC.view(mid); m = V.m
        start = {(x, y)}
        if any(R.is_door(e) for e in V.at.get((x, y), [])): start.add((x, y + 1))
        seen = flood(V, start, self.sink(mid))
        pending = list(self.RC.local.get(mid, []))
        while True:
            more = [t for eid, t in pending if t not in seen and R.reached(V, m.events[eid], seen)]
            if not more: break
            seen |= flood(V, set(more) | seen, self.sink(mid))
            pending = [(eid, t) for eid, t in pending if t not in seen]
        self._region[k] = seen
        return seen

    def ways_out(self, mid, seen):
        """[(ev, pg, kind, dst, x, y)] the player can trigger from these cells, plus the connected sides they touch."""
        V = self.RC.view(mid); out = []
        for ev, pg, k, tm, x, y in self.tr.get(mid, []):
            if k == 'cut' or R.reached(V, ev, seen, [pg]): out.append((ev, pg, k, tm, x, y))
        sides = set()
        for d in self.RC.sides.get(mid, ()):
            edge = [(0, yy) for yy in range(V.H)] if d == 'W' else [(V.W - 1, yy) for yy in range(V.H)] if d == 'E' else \
                   [(xx, 0) for xx in range(V.W)] if d == 'N' else [(xx, V.H - 1) for xx in range(V.W)]
            if any(c in seen for c in edge): sides.add(d)
        return out, sides

    # ---------------------------------------------------------------------------------------------------- pairs
    def pairs(self):
        for sid in sorted(self.tr):
            if self.only and sid not in self.only: continue
            VA = self.RC.view(sid)
            done = set(); seen_strip = {}
            for ev, pg, kind, tm, x, y in self.tr[sid]:
                key = (ev.id, tm, x, y, kind)
                if key in done: continue
                done.add(key)
                if tm not in self.maps: continue                       # check_map_events owns unbuilt targets
                VB = self.RC.view(tm)
                if not VB.valid(x, y): continue                        # map_faults `land` owns it
                approx = bool(self.RC.why(tm))
                seen = self.region(tm, x, y)
                outs, sides = self.ways_out(tm, seen)
                other = [o for o in outs if o[2] != 'cut']
                swaps = self.swap_out.get(tm, set())
                label = '"%s" -> %d %s (%d,%d)' % (ev.name, tm, self.name(tm), x, y)
                if not outs and not sides and not swaps:
                    # nothing at all to leave by; a room the fill can't follow gets the benefit of the doubt
                    acts = [e for e in VB.m.events.values() if R.reached(VB, e, seen) and
                            any(p.trigger == 0 and R.real_cmds(p) for p in e.pages)]
                    scripted = any(re.search(r'player_new_map_id|pbTransferPlayer|reserve_transfer|pf_\w*transfer|pfm_go|'
                                             r'pbStartOver|Prismfall\.\w*(?:warp|travel|ending|credits)', R.scripts(p))
                                   for e in VB.m.events.values() for p in e.pages)
                    self.F('stuck', sid, (ev.x, ev.y), ev.name,
                           '%s: nothing to leave by from the landing (%d tiles to stand on, %d things to press)%s'
                           % (label, len(seen), len(acts), ' [a script on the map moves the player]' if scripted else ''),
                           low=approx or scripted or kind == 'cut')
                    continue
                if kind != 'walk': continue
                back = [o for o in other if o[3] == sid and o[2] == 'walk'] or [o for o in other if o[3] == sid]
                oneway = bool(ONEWAY.search(ev.name)) or approx or bool(self.RC.why(sid))
                strip = (tm, x, y)
                if strip in seen_strip: seen_strip[strip][1] += 1; continue
                if not back:
                    # is A reachable again by any chain? (two hops is enough to tell a loop from a trap)
                    hop = {o[3] for o in outs} | swaps
                    self.F('noback', sid, (ev.x, ev.y), ev.name,
                           '%s: no door back to %d from where it sets you down%s'
                           % (label, sid, '; ways on: ' + ', '.join(str(h) for h in sorted(hop)) if hop else
                              ('; a map edge leads on' if sides else '')),
                           low=oneway or bool(sides) or any(o[3] == sid for o in outs))   # an edge or a scene leads on / back
                    seen_strip[strip] = [self.out[-1], 0]
                    continue
                # the way back should set you down by the door you used
                reg_cache = {}
                best = None
                for bev, bpg, bk, _tm, bx, by in back:
                    if not VA.valid(bx, by): continue
                    d = abs(bx - ev.x) + abs(by - ev.y)
                    if best is None or d < best[0]: best = (d, bev, bx, by)
                if best is None: continue
                d, bev, bx, by = best
                if d > FAR:
                    # far apart by design? (a long building with doors at both ends lands by its other door)
                    twins = [e2 for e2, p2, k2, t2, x2, y2 in self.tr[sid]
                             if t2 == tm and abs(e2.x - bx) + abs(e2.y - by) <= FAR and e2.id != ev.id]
                    self.F('mismatch', sid, (ev.x, ev.y), ev.name,
                           '%s: the way back ("%s" at %d,%d on %d) sets you down at (%d,%d), %d steps from this door%s'
                           % (label, bev.name, bev.x, bev.y, tm, bx, by, d,
                              '; it lands by "%s", another door to %d' % (twins[0].name, tm) if twins else ''),
                           low=oneway or bool(twins))
                    seen_strip[strip] = [self.out[-1], 0]
                else:
                    reg = self.region(sid, bx, by)
                    # a strip is one door: any tile of it that can be walked to will do
                    strip_evs = [(e2, p2) for e2, p2, k2, t2, x2, y2 in self.tr[sid] if (t2, x2, y2) == (tm, x, y)]
                    if not any(R.reached(VA, e2, reg, [p2]) for e2, p2 in strip_evs) and not self.RC.why(sid):
                        self.F('mismatch', sid, (ev.x, ev.y), ev.name,
                               '%s: the way back sets you down at (%d,%d), from where this door cannot be walked to'
                               % (label, bx, by), low=oneway)
                        seen_strip[strip] = [self.out[-1], 0]
            self.strips(seen_strip)

    def strips(self, seen_strip):
        for f, n in seen_strip.values():
            if n: f['msg'] += ' (+%d more door(s) of the same strip)' % n

    # ---------------------------------------------------------------------------------------------------- bounce
    def bounce(self):
        for sid in sorted(self.tr):
            for ev, pg, kind, tm, x, y in self.tr[sid]:
                if self.only and sid not in self.only and tm not in self.only: continue
                if tm not in self.maps: continue
                VB = self.RC.view(tm)
                if (x, y) in self.sink(tm):
                    e2 = [e for e in VB.at.get((x, y), []) if any(c.code == 201 for p in e.pages for c in p.list)]
                    self.F('bounce', sid, (ev.x, ev.y), ev.name, 'lands on %d (%d,%d), on the touch door "%s"'
                           % (tm, x, y, e2[0].name if e2 else '?'), low=True)

    # ---------------------------------------------------------------------------------------------------- artdoor
    def artdoor(self):
        under = collections.Counter(); total = collections.Counter(); where = collections.defaultdict(list)
        near = {}
        for sid, m in self.maps.items():
            V = self.RC.view(sid); ts = m.tileset_id
            tpos = set()
            for ev in m.events.values():
                if any(c.code == 201 for p in ev.pages for c in p.list) or \
                   any(re.search(r'player_new_map_id|pbTransferPlayer|pfp_swap_map|reserve_transfer|pf_gym_door|pfm_door',
                                 R.scripts(p)) for p in ev.pages):
                    tpos.add((ev.x, ev.y))
            near[sid] = tpos
            for y in range(V.H):
                for x in range(V.W):
                    for z in (1, 2):                                    # doors are drawn on the upper layers
                        t = int(V.L[z, y, x])
                        if t < 384: continue                            # autotiles (water, grass, cliffs) are not doors
                        total[(ts, t)] += 1
                        if (x, y) in tpos: under[(ts, t)] += 1
                        else: where[(ts, t)].append((sid, x, y))
        for key, n in under.items():
            if n < MIN_SEEN or n / total[key] < RATIO: continue
            for sid, x, y in where[key]:
                if self.only and sid not in self.only: continue
                tp = near[sid]
                beside = any((x + dx, y + dy) in tp for dx in (-1, 0, 1) for dy in (-2, -1, 0, 1, 2))
                self.F('artdoor', sid, (x, y), None,
                       'tile %d of tileset %d is under a door in %d of the %d places it is drawn; here nothing leads '
                       'anywhere%s' % (key[1], key[0], n, total[key], ' (a door stands beside it)' if beside else ''),
                       low=beside)

    # ---------------------------------------------------------------------------------------------------- openedge
    def openedge(self):
        for sid in sorted(self.maps):
            if self.only and sid not in self.only: continue
            V = self.RC.view(sid)
            if self.RC.why(sid): continue
            seen, _start = self.RC.solve(sid)
            sides = self.RC.sides.get(sid, set())
            tpos = {(e.x, e.y) for e in V.m.events.values()
                    if any(c.code == 201 for p in e.pages for c in p.list) or
                    any(re.search(r'player_new_map_id|pbTransferPlayer', R.scripts(p)) for p in e.pages)}
            for d, cells, bit in (('N', [(x, 0) for x in range(V.W)], 8), ('S', [(x, V.H - 1) for x in range(V.W)], 1),
                                  ('W', [(0, y) for y in range(V.H)], 2), ('E', [(V.W - 1, y) for y in range(V.H)], 4)):
                if d in sides: continue
                # a tile the player stands on and could step off the map from (the tile lets them leave that way)
                open_ = [c for c in cells if c in seen and c not in tpos and V.ok(c[0], c[1], bit, False)
                         and not any(V.tag(int(V.L[z, c[1], c[0]])) in R.WATER for z in range(3))]
                if not open_: continue
                runs = []; cur = [open_[0]]
                for c in open_[1:]:
                    if abs(c[0] - cur[-1][0]) + abs(c[1] - cur[-1][1]) == 1: cur.append(c)
                    else: runs.append(cur); cur = [c]
                runs.append(cur)
                art = lambda c: tuple(int(V.L[z, c[1], c[0]]) for z in range(3))
                for r in runs:
                    # the opening goes on past the end of an exit strip: same ground, no exit on it
                    ends = [(r[0][0] - (d in 'NS'), r[0][1] - (d in 'WE')), (r[-1][0] + (d in 'NS'), r[-1][1] + (d in 'WE'))]
                    gap = [e for e in ends if e in tpos and any(art(e) == art(c) for c in (r[0], r[-1]))]
                    self.F('openedge', sid, r[0], None,
                           '%s edge: %d walkable tile(s) from (%d,%d) with no connection and no exit on them%s'
                           % ({'N': 'north', 'S': 'south', 'W': 'west', 'E': 'east'}[d], len(r), r[0][0], r[0][1],
                              '; the exit strip beside them stops short of the opening' if gap else ''), low=not gap)

    def export(self, path):
        """tools/harness/visual/doors/011_DoorWalk.rb reads this: one row per (event, page, target), and for each map a
        tile to arrive on."""
        rows = []; arrive = {}
        for sid in sorted(self.maps):
            V = self.RC.view(sid); seen, start = self.RC.solve(sid)
            pick = sorted(start & seen) or sorted(seen)
            arrive[sid] = list(pick[len(pick) // 2]) if pick else [V.W // 2, V.H // 2]
            for ev, pg, kind, tm, x, y in self.tr.get(sid, []):
                s = R.scripts(pg)
                if re.search(r'game_over|pbStartOver|pbCallTitle|pf_ending|credits', s, re.I): kind = 'skip'
                if SCENE.search(s): kind = 'scene' if kind != 'cut' else 'cut'
                stand = None
                if V.over_trigger(ev, pg):
                    stand = [c for c in ((ev.x + dx, ev.y + dy) for dx, dy in R.DIRS) if c in seen]
                    stand = list(stand[0]) if stand else ([ev.x, ev.y] if (ev.x, ev.y) in seen else None)
                else:
                    near = [c for c in ((ev.x + dx, ev.y + dy) for dx, dy in R.DIRS) if c in seen]
                    stand = list(near[0]) if near else None
                rows.append({'map': sid, 'ev': ev.id, 'name': ev.name, 'page': ev.pages.index(pg), 'kind': kind,
                             'ex': ev.x, 'ey': ev.y, 'to': tm, 'x': x, 'y': y, 'stand': stand,
                             'built': tm in self.maps})
        json.dump({'arrive': {str(k): v for k, v in arrive.items()}, 'doors': rows,
                   'names': {str(k): self.name(k) for k in self.maps}}, open(path, 'w'))
        print('doors: %d transfer rows, %d maps -> %s' % (len(rows), len(arrive), path))

    def run(self, kinds):
        if kinds & {'stuck', 'noback', 'mismatch'}: self.pairs()
        if 'bounce' in kinds: self.bounce()
        if 'artdoor' in kinds: self.artdoor()
        if 'openedge' in kinds: self.openedge()
        self.out = [o for o in self.out if o['kind'] in kinds]
        return self.out


ALL = ['stuck', 'noback', 'mismatch', 'bounce', 'artdoor', 'openedge']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--map', type=int, nargs='*'); ap.add_argument('--kind', nargs='*')
    ap.add_argument('--all', action='store_true'); ap.add_argument('--summary', action='store_true')
    ap.add_argument('--json'); ap.add_argument('--strict', action='store_true')
    ap.add_argument('--export', help='write every transfer (with a tile to stand on) for the in-engine door walk')
    a = ap.parse_args()
    D = Doors(set(a.map) if a.map else None)
    if a.export:
        D.export(a.export); return
    out = D.run(set(a.kind or ALL))
    known = set()
    if os.path.exists(KNOWN):
        known = {(k['kind'], k['map'], tuple(k['pos'] or ()), k.get('event')) for k in json.load(open(KNOWN))['known']}
    shown = [o for o in out if a.all or not o['low']]
    n_tr = sum(len(v) for v in D.tr.values())
    if a.json: json.dump({'transfers': n_tr, 'maps': len(D.maps), 'findings': out}, open(a.json, 'w'), indent=1)
    bad = 0
    if not a.summary:
        for o in shown:
            k = (o['kind'], o['map'], tuple(o['pos'] or ()), o['event'])
            tagk = ' [known]' if k in known else ''
            if o['kind'] in ('stuck', 'noback', 'mismatch') and not o['low'] and not tagk: bad += 1
            print('%-8s map %03d "%s" %s%s: %s%s%s' % (o['kind'], o['map'], o['name'],
                  '(%d,%d)' % tuple(o['pos']) if o['pos'] else '', ' "%s"' % o['event'] if o['event'] else '',
                  o['msg'], ' [low]' if o['low'] else '', tagk))
    c = collections.Counter((o['kind'], o['low']) for o in out)
    for k in ALL:
        if c[(k, False)] or c[(k, True)]: print('%-9s %4d   (+%d low)' % (k, c[(k, False)], c[(k, True)]))
    print('doors: %d transfer(s) off %d map(s) looked at; %d finding(s), %d low' %
          (n_tr, len(D.maps), sum(1 for o in out if not o['low']), sum(1 for o in out if o['low'])))
    if a.strict and bad: sys.exit(1)


if __name__ == '__main__':
    main()
