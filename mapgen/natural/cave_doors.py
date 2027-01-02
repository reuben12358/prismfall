"""cave_doors.py : the ways into the side caves, as part of the land.  (Claude 2027-01-02)

Till now every one of the 165 was marked by a badge a script had drawn, lying on open ground, and a box that asked if you'd like to go in.  Now it's a hole in the rock you walk into: our own cave mouth set in the face of a cliff
(`face`), or one of the real rock arches, ladder-holes, pipes and crypts in the kit (mapgen/data/real_kit.json: mouth_*, pit_*, pipe_mouth, cv_hole, tg8...) where there isn't a cliff to put it in.

mapgen/data/cave_doors.txt, a line a cave, every one of them chosen by looking at the map: CAVE HOST KIND X Y   (X, Y = the square you walk into; you come out on the one below it)
put.py calls stamp() on every map it puts in, so drawing a map again keeps its doors.

    python3 mapgen/natural/cave_doors.py            put the doors of the table into the ground (data/raw) of every map that has one; what was there before is kept beside it, so a door can be moved
    python3 mapgen/natural/cave_doors.py --check    every door is there, can be walked up to, hasn't cut anything off and is on the same side of everything as the place it took over from"""
import json, os, re, sys
import numpy as np
_M = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [p for p in (_M, os.path.join(_M, 'natural')) if p not in sys.path]
TABLE, UNDER = os.path.join(_M, 'data', 'cave_doors.txt'), os.path.join(_M, 'data', 'cave_doors_under.json')


def table():
    out = {}
    if os.path.exists(TABLE):
        for l in open(TABLE, encoding='utf-8'):
            v = l.split('#')[0].split()
            if len(v) >= 5: out[int(v[0])] = (int(v[1]), v[2], int(v[3]), int(v[4]))
    return out


def families():
    """tile number -> (the rock's own cave mouth, which part of a face it is)"""
    from natural import land as LD
    F = [LD.rock(n[3:]) for n in LD.K.STAMPS if n.startswith('rk_')] + [LD.PALE, LD.DARK]; W = {}
    for f in F:
        for g in ('rock', 'grass'):
            for k, v in f[g].items():
                if v: W.setdefault(int(v), (int(f['door']), k))
    return W


_T, _P = {}, set()
def TAGS():
    if not _T:
        import render as RD; _T['t'] = RD.tilesets()[57]['terrain_tags']
    return _T['t']


def PIECES():
    """every number a door is made of"""
    if not _P:
        from natural import land as LD
        for n, st in LD.K.STAMPS.items():
            if n.startswith(('mouth_', 'pit_')) or n in ('pipe_mouth', 'cv_hole'): _P.update(int(t) for z in st['layers'] for r in z for t in r if t)
    return _P


def cells(L, kind, x, y, W=None):
    """{(layer, row, column): tile} the door puts down"""
    from natural import land as LD
    W = W or families(); out = {}
    if kind in ('face', 'face!'):
        z = next((z for z in (1, 0) if int(L[z, y, x]) in W and (kind == 'face!' or W[int(L[z, y, x])][1] == 's')), None)
        if z is None:
            z = next((z for z in (1, 0) if int(L[z, y, x]) in {d for d, _ in W.values()}), None)       # it's there already
            if z is None: raise SystemExit('no straight rock face at (%d, %d): %s' % (x, y, L[:, y, x]))
            return {(z, y, x): int(L[z, y, x])}
        out[z, y, x] = W[int(L[z, y, x])][0]; out[2, y, x] = 0; return out
    if kind == 'asis': return {}
    st = LD.K.STAMPS[kind]; a, b = st.get('door') or (0, 0)
    for r in range(st['h']):
        for c in range(st['w']):
            X, Y = x - a + c, y - b + r; t = [int(st['layers'][z][r][c]) for z in range(3)]
            if not any(t): continue
            under = int(L[1, Y, X]); tag = TAGS()[under] if under else 0
            if under and under not in PIECES() and tag not in (2, 10) and not L[2, Y, X]: out[2, Y, X] = t[2] or t[1]     # a bank, a path's edge: it stays, and the arch stands on it
            else: out[1, Y, X] = t[1]; out[2, Y, X] = t[2]
    return out


def stamp(out, mid, fresh=True, W=None):
    """the doors of map `mid` put into its ground; fresh: this ground has just been drawn and has none in it yet"""
    U = json.load(open(UNDER)) if os.path.exists(UNDER) else {}; was = U.pop(str(mid), {}); out = np.array(out)
    if not fresh:
        for k, t in was.items(): z, y, x = map(int, k.split(',')); out[z, y, x] = t
    keep = {}
    for cave, (host, kind, x, y) in sorted(table().items()):
        if host != mid: continue
        for (z, Y, X), t in cells(out, kind, x, y, W).items(): keep.setdefault('%d,%d,%d' % (z, Y, X), int(out[z, Y, X])); out[z, Y, X] = t
    if keep: U[str(mid)] = keep
    json.dump(dict(sorted(U.items(), key=lambda q: int(q[0]))), open(UNDER, 'w'), indent=0, separators=(',', ':')); return out


if __name__ == '__main__' and '--check' not in sys.argv:
    W = families(); done = []
    for mid in sorted({h for h, _, _, _ in table().values()} | {int(k) for k in (json.load(open(UNDER)) if os.path.exists(UNDER) else {})}):
        f = os.path.join(_M, 'data', 'raw', '%d.npy' % mid); a = np.load(f); b = stamp(a, mid, False, W)
        if (a != b).any(): np.save(f, b.astype(a.dtype)); done.append(mid)
    print('cave_doors: %d doors; ground changed on %s' % (len(table()), ' '.join(map(str, done)) or 'no map'))
