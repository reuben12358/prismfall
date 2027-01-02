"""map_ways.py [ID...] [--check] : can you still get everywhere you could, and nowhere you couldn't?  (Claude 2026-12-28, after Hazel's and Gorse's scripts)

Every map that was drawn by hand is walked from every way in, on foot, swimming and climbing falls, with its gates shut and with them open, and set beside the map as it was before (commit 08be95f2).  It's walked from its doors and from every edge that joins another map (Dill's part), once more with the
people who stand still counted as walls.  Whoever or whatever you could reach then you have to be able to reach now, and the other way round.  prove.py looks at single squares; this caught a cliff road that had been cut in two and a gate you could walk round.
mapgen/data/ways_ok.txt lists the differences that are meant: `ID | LOST, NEW or both | name@x,y, or part of it, or * | words every one of its ways has to have ("gates shut", "swimming") | why`."""
import collections, contextlib, io, os, re, subprocess, sys
from collections import deque
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path[:0] = [os.path.join(ROOT, 'mapgen'), os.path.join(ROOT, 'mapgen', 'layouts')]
import render as RD, rmarshal as M
BEFORE = '08be95f2'; C = '/tmp/prismfall_before'
SHUT = re.compile(r'gate\b(?! to| \()|barrier|barricade|curtain|cordon|chain|sapling|cut tree|smash|boulder|brambl|thorn|portcullis|roadblock|blockade|veil(?! to)|hedge|shutter|silk|searchlight beam|blast door|bulkhead|vault door|tidal weir', re.I)
NOT = re.compile(r'sign|plaque|notice|^Life:|warp|exit|weaver|\bguard|trainer|gatekeeper|keeper', re.I)

JOIN = []                                                                                          # (map, side, offset, map, side, offset)
for _l in open(os.path.join(ROOT, 'maps_out', 'PBS', 'map_connections_prismfall.txt'), encoding='utf-8'):
    _v = [v.strip() for v in _l.split('#')[0].split(',')]
    if len(_v) >= 6 and _v[0].isdigit(): JOIN.append((int(_v[0]), _v[1][0].upper(), int(_v[2]), int(_v[3]), _v[4][0].upper(), int(_v[5])))
CONN = {}
for _a, _s, _o, _b, _t, _q in JOIN: CONN.setdefault(_a, set()).add(_s); CONN.setdefault(_b, set()).add(_t)

def before(i):
    f = '%s/Map%03d.rxdata' % (C, i); os.makedirs(C, exist_ok=True)
    if not os.path.exists(f):
        d = subprocess.run(['git', '-C', ROOT, 'show', '%s:maps_out/Data/Map%03d.rxdata' % (BEFORE, i)], capture_output=True).stdout
        if not d: return None
        open(f, 'wb').write(d)
    return M.load_file(f)

def tiles_then():
    """the tilesets as they were then: a number a painted house gave back is a real one's now, and its walk flags with it"""
    import json
    T = dict(RD.tilesets()); d = json.loads(subprocess.run(['git', '-C', ROOT, 'show', BEFORE + ':maps_out/tilesets_prismfall.json'], capture_output=True).stdout)
    for t in d: T[t['id']] = t
    return T

def flood(L, ts, start, shut, surf):
    P, R, T = ts['passages'], ts['priorities'], ts['terrain_tags']; H, W = L.shape[1:]
    def ok(x, y, bit):
        for z in (2, 1, 0):
            t = int(L[z, y, x])
            if not t or T[t] == 13: continue
            if T[t] in (8, 9): return surf > 1                                              # 2 = he can climb a fall as well (Gorse)
            if T[t] in (5, 6, 7): return bool(surf)
            if P[t] & bit or P[t] & 15 == 15: return False
            if R[t] == 0: return True
        return True
    seen = {start}; q = deque([start])                                                            # a door or a cave mouth is a solid square: you come out of it onto the one beside it
    if not any(ok(*start, b) for b in (1, 2, 4, 8)):
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            a, c = start[0] + dx, start[1] + dy
            if 0 <= a < W and 0 <= c < H and (a, c) not in shut and ok(a, c, 0) : seen.add((a, c)); q.append((a, c)); break
    while q:
        x, y = q.popleft()
        for dx, dy, b, o in ((0, 1, 1, 8), (-1, 0, 2, 4), (1, 0, 4, 2), (0, -1, 8, 1)):
            a, c = x + dx, y + dy
            if 0 <= a < W and 0 <= c < H and (a, c) not in seen and (a, c) not in shut and ok(x, y, b) and ok(a, c, o): seen.add((a, c)); q.append((a, c))
    return seen

def warps(m): return [(e.x, e.y) for e in m.events.values() for p in e.pages[:1] if any(c.code == 201 for c in p.list)]

def folk(m): return {(e.x, e.y) for e in m.events.values() for p in e.pages[:1] if p.graphic.character_name and not p.through and p.trigger == 0}

def edges(L, ts, sides='NSWE'):                                                                                   # one start for every way off the side of the map, about in the middle of it
    H, W = L.shape[1:]; out = []; side = [[(x, 0) for x in range(W)], [(x, H - 1) for x in range(W)], [(0, y) for y in range(H)], [(W - 1, y) for y in range(H)]]
    for s in [q for q, c in zip(side, 'NSWE') if c in sides]:
        run = []
        for q in s + [None]:
            if q is not None and len(flood(L, ts, q, set(), 0)) > 40: run.append(q)
            else:
                if len(run) > 1: out.append(run[len(run) // 2])
                run = []
    return out

def look(i, T=RD.tilesets(), THEN=tiles_then()):
    a, b = before(i), M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % i))
    if a is None or a.data.data.shape != b.data.data.shape: return []
    ev = [(e.x, e.y, str(e.name)) for e in a.events.values()]; here = {(e.x, e.y) for e in b.events.values() if not str(e.name).startswith('Life:')}; ev = [e for e in ev if (e[0], e[1]) in here]
    way = set(warps(a)); gates = {(x, y) for x, y, n in ev if SHUT.search(n) and not NOT.search(n) and (x, y) not in way}; starts = []; out = {}
    for s in warps(a):
        s = (int(s[0]), int(s[1]))
        if not any(abs(s[0] - q[0]) + abs(s[1] - q[1]) == 1 for q in starts): starts.append(s)
    LA, LB, TA, TB = a.data.data, b.data.data, THEN[a.tileset_id], T[b.tileset_id]
    if CONN.get(i): starts += [q for q in edges(LA, TA, CONN[i]) if q in set(edges(LB, TB, CONN[i])) or len(flood(LB, TB, q, set(), 0)) > 40]
    fa, fb = folk(a), folk(b)
    near = lambda g: {(x, y, n) for x, y, n in ev if any((x + p, y + q) in g for p, q in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)))}
    for shut, tag in (([(gates, ' gates shut'), (gates | {0}, ' gates shut, people in the way')] if gates else []) + [(set(), ''), ({0}, ' people in the way')]):
        for surf in (0, 1, 2):
            for s in starts:
                o, w = near(flood(LA, TA, s, (shut | fa if 0 in shut else shut) - {s}, surf)), near(flood(LB, TB, s, (shut | fb if 0 in shut else shut) - {s}, surf))
                for k, d in (('LOST', o - w), ('NEW', w - o)):
                    for t in d: out.setdefault((k, t), []).append('%d,%d%s%s' % (*s, ('', ' swimming', ' climbing falls')[surf], tag))
    for tag, u, w in (('', set(), set()), (' people in the way', fa, fb)):                                # from nowhere at all, with everything open and Surf and Waterfall: no line in ways_ok.txt covers this one
        gone = near(set().union(*[flood(LA, TA, s, u - {s}, 2) for s in starts] or [set()])) - near(set().union(*[flood(LB, TB, s, w - {s}, 2) for s in starts] or [set()]))
        for t in gone: out.setdefault(('GONE', t), []).append('anywhere%s' % tag)
    return [(k, t, v) for (k, t), v in sorted(out.items(), key=lambda q: (q[0][0], q[0][1][2]))]

def across(ids):
    """for every pair of maps that join at an edge: on how many squares can you cross, between ground on both sides that leads somewhere? it says where that was some and is none"""
    out = []
    def side(m, s, k):                                                                             # the k-th square of a side
        return {'N': (k, 0), 'S': (k, m.height - 1), 'W': (0, k), 'E': (m.width - 1, k)}[s]
    for a, s, o, b, t, q in JOIN:
        if a not in ids and b not in ids: continue
        n = []
        for get in (before, lambda i: RD.load_map(i) if hasattr(RD, 'load_map') else M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % i))):
            with contextlib.redirect_stdout(io.StringIO()): A, B = get(a), get(b)
            if A is None or B is None: n = []; break
            T = tiles_then() if get is before else RD.tilesets(); c = 0; seen = {}
            wide = A.width if s in 'NS' else A.height; other = B.width if t in 'NS' else B.height
            for k in range(wide):
                r = k - o + q
                if not 0 <= r < other: continue
                big = []
                for m, w, z in ((A, 'a', side(A, s, k)), (B, 'b', side(B, t, r))):
                    if (w, z) not in seen:
                        f = flood(m.data.data, T[m.tileset_id], z, set(), 0)
                        for v in f: seen[w, v] = len(f)
                        seen.setdefault((w, z), 0)
                    big.append(seen[w, z])
                c += min(big) > 150
            n.append(c)
        if n and n[0] and not n[1]: out.append((a, b, n))
        if '-v' in sys.argv: print('join %d %s - %d %s: %s squares to cross on' % (a, s, b, t, n))
    return out

if __name__ == '__main__':
    N = os.path.join(ROOT, 'mapgen', 'natural', 'done.txt'); ids = [int(v) for v in sys.argv[1:] if v.isdigit()] or [int(l.split()[0]) for l in open(N, encoding='utf-8') if len(l.split()) > 2 and l.split()[2] == 'hand']
    okf = os.path.join(ROOT, 'mapgen', 'data', 'ways_ok.txt'); bad = 0
    fine = [[v.strip() for v in l.split('|')] for l in open(okf, encoding='utf-8') if l[:1].isdigit()] if os.path.exists(okf) else []
    ok = lambda i, k, t, v: any(int(f[0]) == i and (f[1] == k or f[1] == 'both' and k != 'GONE') and (f[2] == '*' or f[2].lower() in ('%s@%d,%d' % (t[2], t[0], t[1])).lower()) and all(any(c.strip() in w for c in f[3].split(' or ')) for w in v) for f in fine)
    for i in ids:
        r = [q for q in look(i) if not ok(i, *q)]
        g = {}
        for k, t, v in r: g.setdefault((k, tuple(v[:2])), []).append('%s@%d,%d' % (t[2][:34], t[0], t[1]))
        for (k, v), n in g.items(): bad += 1; print('%4d %s from %s: %s%s' % (i, {'LOST': 'CAN NO LONGER REACH', 'NEW': 'CAN NOW REACH', 'GONE': 'NOBODY CAN REACH ANY MORE,'}[k], '; '.join(v), ', '.join(n[:5]), ' and %d more' % (len(n) - 5) if len(n) > 5 else ''))
    for a, b, n in across(set(ids)): bad += 1; print('%4d and %d: %d squares joined them, and now none does' % (a, b, n[0]))
    print('map_ways: %s (%d maps walked, %d differences)' % ('FAIL' if bad else 'ok', len(ids), bad)); sys.exit(1 if bad else 0)
