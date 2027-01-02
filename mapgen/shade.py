"""shade.py - the shadow a building throws on the ground, the same for every building on every map (Claude 2026-12-28).

    cast(layers, tileset) -> the same map with the shadows laid in

build.py runs it on every map drawn with the PF Rejuv sheet, and hand.picture() for the picture.  The drawings and data/raw never hold a shadow, so nobody has to think of it.  Light comes from the
top left, so a shadow lies to the right of a house and along its foot.  data/house_shade.json (tools/art/hand_houses.py) says which tile goes where round which building; the part of the shadow
that falls inside a building's own tiles is painted into them.

A shadow is see-through, lies over the ground and under whatever stands on it, and has the Neutral terrain tag (13), so the game asks the tile under it whether you can walk there, whether it's tall
grass, whether it's water.  It has no priority, so people walk on top of it."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D = None; NEUTRAL = 13; VOID = (505,)


def data():
    global D
    if D is None:
        st = {}
        for f in ('stamps_rj.json', 'stamps_rjc.json', 'house_roofs.json'):
            p = os.path.join(HERE, 'data', f); st.update(json.load(open(p))) if os.path.exists(p) else None
        p = os.path.join(HERE, 'data', 'house_shade.json'); sh = json.load(open(p)) if os.path.exists(p) else {}; D = {}
        for n, s in sh.items():
            if n not in st: continue                                                                # a painted house that's gone for good
            g = np.array(st[n]['layers']); D[n] = (s['row'], [(c, int(t)) for c, t in enumerate(g[:, s['row']].max(0)) if t], s['cells'], set(g[g > 0].tolist()))
    return D


def standing(L):
    """[(name, x, y)]: every building whose foot is on the map"""
    d = data(); H, W = L.shape[1:]; at = {}
    want = {}
    for n, (r, foot, _, _) in d.items():
        for c, t in foot: want.setdefault(t, []).append((n, c, r))
    if not want: return []
    m = np.isin(L, np.array(list(want)))
    for z, y, x in np.argwhere(m):
        for n, c, r in want[int(L[z, y, x])]: at.setdefault((n, int(x) - c, int(y) - r), set()).add(c)
    out = []; cand = sorted(((len(s) / max(1, sum(0 <= x + c < W for c, _ in d[n][1])), len(s), n, x, y) for (n, x, y), s in at.items()), key=lambda k: (-k[1] * k[0], k[2:])); had = {}
    for share, k, n, x, y in cand:
        if share < .75 or k < 2: continue
        cells = {(x + c, y + d[n][0]) for c, _ in d[n][1]}
        if len(cells & set(had)) > len(cells) // 3: continue
        for q in cells: had[q] = n
        out.append((n, x, y))
    return out


def cast(L, tid, skipped=None):
    import render as RD
    ts = RD.tilesets().get(tid)
    if not ts or ts['tileset_name'] != 'PF Rejuv' or not data(): return L
    P, Q = ts['passages'], ts['priorities']; d = data(); H, W = L.shape[1:]; built = set().union(*[v[3] for v in d.values()]); mine = {t for v in d.values() for _, _, t in v[2]}
    def thing(t): return t >= 384 and (P[t] & 15 == 15 or Q[t] > 0)                                     # it stands on the ground: the shadow goes under it
    L = L.copy(); full = lambda t: t < 384 and t % 48 == 0 or t >= 384 and not Q[t] and _solid(ts, t)
    for n, x, y in standing(L):
        for dx, dy, t in d[n][2]:
            X, Y = x + dx, y + dy
            if not (0 <= X < W and 0 <= Y < H): continue
            a, b, c = (int(v) for v in L[:, Y, X])
            if {a, b, c} & built or {a, b, c} & mine or b in VOID or not (a or b or c): continue
            if not c:
                if b and thing(b): L[1, Y, X], L[2, Y, X] = t, b
                else: L[2, Y, X] = t
            elif not b: L[1, Y, X] = t
            elif thing(c) and full(b): L[0, Y, X], L[1, Y, X] = b, t
            elif not thing(c) and full(b) and not a: L[0, Y, X], L[1, Y, X], L[2, Y, X] = b, c, t
            elif skipped is not None: skipped.append((n, X, Y, a, b, c))
    return L


_S = {}
def _solid(ts, t):
    """nothing under this tile shows"""
    if t not in _S:
        import render as RD
        if 'tc' not in _S: _S['tc'] = RD.TileCache(ts)
        im = _S['tc'].tile(t); _S[t] = im is not None and im.getchannel('A').getextrema()[0] == 255
    return _S[t]
