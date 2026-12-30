"""map_ways.py [ID...] [--check] : can you still get everywhere you could, and nowhere you couldn't?  (Claude 2026-12-28, after Hazel's and Gorse's scripts)

Every map that was drawn by hand is walked from every way in, on foot, swimming and climbing falls, with its gates shut and with them open, and set beside the map as it was before (commit 08be95f2).  It's walked from its doors and from every edge that joins another map (Dill's part), once more with the
people who stand still counted as walls.  Whoever or whatever you could reach then you have to be able to reach now, and the other way round.  prove.py looks at single squares; this caught a cliff road that had been cut in two and a gate you could walk round.
mapgen/data/ways_ok.txt lists differences that are meant: `ID name of the thing: why`."""
import collections, contextlib, io, os, re, subprocess, sys
from collections import deque
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path[:0] = [os.path.join(ROOT, 'mapgen'), os.path.join(ROOT, 'mapgen', 'layouts')]
import render as RD, rmarshal as M
BEFORE = '08be95f2'; C = '/tmp/prismfall_before'
SHUT = re.compile(r'gate\b(?! to| \()|barrier|barricade|curtain|cordon|chain|sapling|cut tree|smash|boulder|brambl|thorn|portcullis|roadblock|blockade|veil(?! to)|hedge|shutter|silk', re.I)
NOT = re.compile(r'sign|plaque|notice|^Life:|warp|exit|weaver|\bguard|trainer|gatekeeper|keeper', re.I)

CONN = collections.Counter()
for _l in open(os.path.join(ROOT, 'maps_out', 'PBS', 'map_connections_prismfall.txt'), encoding='utf-8'):
    _v = [v.strip() for v in _l.split('#')[0].split(',')]
    if len(_v) >= 6 and _v[0].isdigit(): CONN[int(_v[0])] += 1; CONN[int(_v[3])] += 1

def before(i):
    f = '%s/Map%03d.rxdata' % (C, i); os.makedirs(C, exist_ok=True)
    if not os.path.exists(f):
        d = subprocess.run(['git', '-C', ROOT, 'show', '%s:maps_out/Data/Map%03d.rxdata' % (BEFORE, i)], capture_output=True).stdout
        if not d: return None
        open(f, 'wb').write(d)
    return M.load_file(f)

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

def edges(L, ts):                                                                                   # one start for every way off the side of the map, about in the middle of it
    H, W = L.shape[1:]; out = []; side = [[(x, 0) for x in range(W)], [(x, H - 1) for x in range(W)], [(0, y) for y in range(H)], [(W - 1, y) for y in range(H)]]
    for s in side:
        run = []
        for q in s + [None]:
            if q is not None and len(flood(L, ts, q, set(), 0)) > 40: run.append(q)
            else:
                if len(run) > 1: out.append(run[len(run) // 2])
                run = []
    return out

def look(i, T=RD.tilesets()):
    a, b = before(i), M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % i))
    if a is None or a.data.data.shape != b.data.data.shape: return []
    ev = [(e.x, e.y, str(e.name)) for e in a.events.values()]; here = {(e.x, e.y) for e in b.events.values() if not str(e.name).startswith('Life:')}; ev = [e for e in ev if (e[0], e[1]) in here]
    way = set(warps(a)); gates = {(x, y) for x, y, n in ev if SHUT.search(n) and not NOT.search(n) and (x, y) not in way}; starts = []; out = {}
    for s in warps(a):
        s = (int(s[0]), int(s[1]))
        if not any(abs(s[0] - q[0]) + abs(s[1] - q[1]) == 1 for q in starts): starts.append(s)
    LA, LB, TA, TB = a.data.data, b.data.data, T[a.tileset_id], T[b.tileset_id]
    if CONN.get(i): starts += [q for q in edges(LA, TA) if q in set(edges(LB, TB)) or len(flood(LB, TB, q, set(), 0)) > 40]
    fa, fb = folk(a), folk(b)
    near = lambda g: {(x, y, n) for x, y, n in ev if any((x + p, y + q) in g for p, q in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)))}
    for shut, tag in (([(gates, ' gates shut'), (gates | {0}, ' gates shut, people in the way')] if gates else []) + [(set(), ''), ({0}, ' people in the way')]):
        for surf in (0, 1, 2):
            for s in starts:
                o, w = near(flood(LA, TA, s, (shut | fa if 0 in shut else shut) - {s}, surf)), near(flood(LB, TB, s, (shut | fb if 0 in shut else shut) - {s}, surf))
                for k, d in (('LOST', o - w), ('NEW', w - o)):
                    for t in d: out.setdefault((k, t), []).append('%d,%d%s%s' % (*s, ('', ' swimming', ' climbing falls')[surf], tag))
    return [(k, t, v) for (k, t), v in sorted(out.items(), key=lambda q: (q[0][0], q[0][1][2]))]

if __name__ == '__main__':
    N = os.path.join(ROOT, 'mapgen', 'natural', 'done.txt'); ids = [int(v) for v in sys.argv[1:] if v.isdigit()] or [int(l.split()[0]) for l in open(N, encoding='utf-8') if len(l.split()) > 2 and l.split()[2] == 'hand']
    okf = os.path.join(ROOT, 'mapgen', 'data', 'ways_ok.txt'); fine = [l.split(':')[0].strip().split(' ', 1) for l in open(okf, encoding='utf-8') if l[:1].isdigit()] if os.path.exists(okf) else []; bad = 0
    for i in ids:
        r = [q for q in look(i) if not any(int(f[0]) == i and f[1].lower() in q[1][2].lower() for f in fine)]
        g = {}
        for k, t, v in r: g.setdefault((k, tuple(v[:2])), []).append('%s@%d,%d' % (t[2][:34], t[0], t[1]))
        for (k, v), n in g.items(): bad += 1; print('%4d %s from %s: %s%s' % (i, 'CAN NO LONGER REACH' if k == 'LOST' else 'CAN NOW REACH', '; '.join(v), ', '.join(n[:5]), ' and %d more' % (len(n) - 5) if len(n) > 5 else ''))
    print('map_ways: %s (%d maps walked, %d differences)' % ('FAIL' if bad else 'ok', len(ids), bad)); sys.exit(1 if bad else 0)
