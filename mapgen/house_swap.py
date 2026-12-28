"""house_swap.py - the flat fronts out, the painted houses in (Claude 2026-12-28).  A map keeps tile numbers, so a map from before the houses were painted has to have them changed.

    renew(layers) -> the same map with every old th_, sp_ and wh_ front as the house that stands there now

tools/art/hand_houses.py does it to data/raw; natural/sketch.py does it to whatever it copies off an old map."""
import collections, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); _T = None


def table():
    global _T
    if _T is None: _T = json.load(open(os.path.join(HERE, 'data', 'house_tiles.json')))
    return _T


def find(a):
    """every old house on a map: [(name, x, y, cells that are there, cells that could be)], and the old tiles that belong to none"""
    T = table(); old = {n: np.array(g) for n, g in T['old'].items()}; where = collections.defaultdict(list)
    for n, g in old.items():
        for (r, c), t in np.ndenumerate(g): where[int(t)].append((n, r, c))
    H, W = a.shape[1:]; left = {(int(z), int(y), int(x)): int(a[z, y, x]) for z, y, x in np.argwhere(np.isin(a, list(where)))}; votes = collections.Counter((n, x - c, y - r) for (z, y, x), t in left.items() for n, r, c in where[t]); out = []
    def score(k): n, x, y = k; return [(z, y + r, x + c) for (r, c), t in np.ndenumerate(old[n]) for z in range(3) if left.get((z, y + r, x + c)) == t]
    cand = sorted(votes, key=lambda k: (-votes[k], k))
    while left and cand:
        best = None
        for k in cand:
            if best and votes[k] < best[0]: break
            s = score(k); n, x, y = k; size = sum(0 <= x + c < W and 0 <= y + r < H for r, c in np.ndindex(old[n].shape))
            if s and (best is None or (len(s), len(s) / size) > best[:2]): best = (len(s), len(s) / size, k, s, size)
        if not best: break
        out.append((*best[2], len(best[3]), best[4], best[3])); cand.remove(best[2])
        for q in best[3]: del left[q]
    return out, left


def renew(a, done=None):
    """done: only these houses, if not all of them have been painted yet"""
    T = table(); mart = set(T['mart']); new = {n: np.array(g) for n, g in T['new'].items()}; b = a.copy(); H, W = a.shape[1:]
    if not set(np.unique(a).tolist()) & {t for g in T['old'].values() for r in g for t in r}: return b
    there = find(a)[0]
    for n, x, y, k, size, cells in there:
        if done is not None and n not in done or k <= 6 and all(int(a[c]) in mart for c in cells): continue          # the mart in its old coat shares eight tiles with th_s
        if k == 1:                                                                                       # one tile of a roof left lying on somebody else's: theirs goes back
            z, Y, X = cells[0]; o = next(((m, u, v) for m, u, v, q, g, _ in there if q >= .8 * g and 0 <= Y - v < new[m].shape[0] and 0 <= X - u < new[m].shape[1]), None)
            if o: b[z, Y, X] = new[o[0]][Y - o[2], X - o[1]]; continue
        for z, Y, X in cells: b[z, Y, X] = new[n][Y - y, X - x]
        if k < .8 * size: continue                                                                       # only the top of it was ever meant to show (the Drownings)
        for r, c in np.ndindex(new[n].shape):                                                             # a hedge along the edge of the map had the top row of some roofs: they go behind it, where there's a sheet free
            Y, X = y + r, x + c
            if T['flags'][n][r][c] == [2, 0, 1] and 0 <= Y < H and 0 <= X < W and not (b[:, Y, X] == new[n][r, c]).any() and b[1, Y, X] == 0 and b[2, Y, X]: b[1, Y, X] = new[n][r, c]
    return b
