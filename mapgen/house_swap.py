"""house_swap.py - the flat fronts out, the painted houses in (Claude 2026-12-28).  A map keeps tile numbers, so a map from before the houses were painted has to have them changed.

    renew(layers) -> the same map with every old front as the house that stands there now
    at_home(layers, map) -> the same map with everybody at home: where one front stood for several houses the others are somebody else's (INSTEAD), towers and gates are the ones of the kingdom they stand
                            in (LANDS), and where the lights have gone out they're out (DARK).  Doing it twice changes nothing

tools/art/hand_houses.py does both to data/raw; natural/sketch.py does the first to whatever it copies off an old map, natural/put.py the second to a drawing on its way into the game, so a drawing just
says gt_tower."""
import collections, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); _T = None; _S = None; _W = {}

# where a town used one front for several houses, the second and third are somebody else's now: (the house, where its top left corner is): who lives there instead.  Same size, same door
LOWLIGHT = {('lb_l5a', 15, 5): 'lb_l5c', ('lb_l5a', 36, 5): 'lb_l5d', ('lb_l5a', 16, 18): 'lb_l5c', ('lb_l5a', 1, 31): 'lb_l5d', ('lb_l5a', 39, 31): 'lb_l5c', ('lb_l4a', 29, 31): 'lb_l4b', ('lb_l4a', 47, 31): 'lb_l4b', ('lb_l3a', 53, 5): 'lb_l3b', ('lb_l3a', 42, 18): 'lb_l3b', ('lb_l6b', 9, 17): 'lb_l6c'}
INSTEAD = {
    140: {('sp_books', 0, 0): 'th_ah', ('sp_books', 56, 0): 'th_ag', ('sp_books', 67, 0): 'th_ah', ('sp_books', 65, 17): 'th_ag', ('sp_books', 13, 35): 'th_ah', ('sp_books', 37, 42): 'th_ag', ('th_o', 59, 1): 'th_aj', ('th_o', 16, 35): 'th_aj', ('th_s', 81, 14): 'th_h'},
    146: {('wh_a', 79, 12): 'wh_h', ('wh_a', 0, 24): 'wh_h', ('wh_f', 6, 12): 'th_ab', ('wh_d', 72, 12): 'wh_g', ('wh_d', 20, 24): 'wh_g'},
    147: {('th_h', 78, 8): 'th_ak', ('th_ae', 49, 8): 'th_ao', ('th_t', 19, 51): 'th_ak', ('th_s', 43, 51): 'th_h', ('th_q', 59, 8): 'th_u', ('th_m', 52, 41): 'th_ap'},
    280: {('th_y', 12, 39): 'th_an', ('th_k', 25, 31): 'th_ai', ('th_k', 19, 38): 'th_a', ('th_ae', 23, 38): 'th_ao', ('sp_chand', 82, 57): 'sp_berry', ('th_m', 88, 58): 'th_ap', ('th_m', 28, 68): 'th_ap', ('th_h', 12, 68): 'th_ak'},
    420: {('wh_d', 40, 51): 'wh_g', ('th_aa', 50, 26): 'th_am'},                                            # Underveil: the way down to the docks, and the bell tower
    811: {('th_k', 48, 9): 'th_ai', ('th_k', 92, 9): 'th_ai', ('th_ac', 60, 7): 'th_al'}, 820: {('wh_c', 45, 28): 'wh_i', ('wh_c', 21, 47): 'wh_i'}, 821: {('th_y', 51, 33): 'th_an', ('th_y', 45, 61): 'th_an', ('th_ac', 43, 64): 'th_al'},
    832: {('th_ac', 44, 7): 'th_al', ('th_aa', 56, 4): 'th_am'},
    180: {('lb_t8b', 11, 0): 'lb_t8a', ('lb_t5a', 30, 0): 'lb_apt', ('lb_t5a', 66, 50): 'lb_apt', ('lb_t6b', 0, 10): 'lb_t6c'},
    181: LOWLIGHT, 608: LOWLIGHT,
    652: {('gt_tower', 58, 2): 'gt_tower_o'}, 660: {('gt_tower', 41, 16): 'gt_tower_o', ('gt_tower', 38, 23): 'gt_tower_o', ('gt_tower', 8, 21): 'gt_tower_o'}, 662: {('gt_tower', 59, 37): 'gt_tower_o', ('gt_tower', 70, 34): 'gt_tower_o'}}     # nobody lights the ones that went under
# whose stone it is.  The rest, Saltmere and the Free Coast, have the grey towers with blue slates
LANDS = {'n': (303, 305, 581, 592, 921, 922), 'e': (240, 243, 245, 652, 660, 662, 670, 673, 892, 927), 'l': (280, 284, 693, 700), 'c': (480, 482, 483, 486, 495, 893, 963), 'r': (821, 824, 963)}                                       # 963: the gate still stands, the tower doesn't
DARK = (608,)


def table():
    global _T
    if _T is None: _T = json.load(open(os.path.join(HERE, 'data', 'house_tiles.json')))
    return _T


def grid(n):
    """the tile numbers of a house, as they stand on a map: a painted one, or any other in stamps_rjc.json"""
    global _S
    g = table()['new'].get(n)
    if g is None or not all(map(all, g)):
        if _S is None: _S = json.load(open(os.path.join(HERE, 'data', 'stamps_rjc.json')))
        s = np.array(_S[n]['layers']).max(0) if n in _S and _S[n]['layers'] else np.array(g); return s
    return np.array(g)


def find(a, which='old'):
    """every old house on a map: [(name, x, y, cells that are there, cells that could be, where)], and the old tiles that belong to none.  Those of `keep` share tiles with some that were painted again, and
    stand as they did: they're found too, so nobody else gets their walls.  which='new': the painted ones"""
    if which not in _W:
        T = table(); g = {n: np.array(v) for n, v in {**T[which], **(T.get('keep', {}) if which == 'old' else {})}.items()}; w = collections.defaultdict(list)
        for n, v in g.items():
            for (r, c), t in np.ndenumerate(v):
                if t: w[int(t)].append((n, r, c))
        _W[which] = g, w
    old, where = _W[which]; H, W = a.shape[1:]; left = {(int(z), int(y), int(x)): int(a[z, y, x]) for z, y, x in np.argwhere(np.isin(a, list(where)))}; votes = collections.Counter((n, x - c, y - r) for (z, y, x), t in left.items() for n, r, c in where[t]); out = []
    def score(k): n, x, y = k; return [(z, y + r, x + c) for (r, c), t in np.ndenumerate(old[n]) if t for z in range(3) if left.get((z, y + r, x + c)) == t]
    cand = sorted(votes, key=lambda k: (-votes[k], k))
    while left and cand:
        best = None
        for k in cand:
            if best and votes[k] < best[0]: break
            s = score(k); n, x, y = k; size = sum(bool(old[n][r, c]) and 0 <= x + c < W and 0 <= y + r < H for r, c in np.ndindex(old[n].shape))
            if s and (best is None or (len(s), len(s) / size) > best[:2]): best = (len(s), len(s) / size, k, s, size)
        if not best: break
        out.append((*best[2], len(best[3]), best[4], best[3])); cand.remove(best[2])
        for q in best[3]: del left[q]
    return out, left


def renew(a, done=None):
    """done: only these houses, if not all of them have been painted yet"""
    T = table(); mart = set(T['mart']); new = {n: np.array(g) for n, g in T['new'].items()}; b = _unlit(a.copy()); H, W = a.shape[1:]
    if not set(np.unique(a).tolist()) & {t for g in T['old'].values() for r in g for t in r if t}: return b
    there = find(a)[0]
    for n, x, y, k, size, cells in there:
        if n not in new or done is not None and n not in done or k <= 6 and all(int(a[c]) in mart for c in cells): continue          # the mart in its old coat shares eight tiles with th_s
        if k == 1:                                                                                       # one tile of a roof left lying on somebody else's: theirs goes back
            z, Y, X = cells[0]; o = next(((m, u, v) for m, u, v, q, g, _ in there if m in new and q >= .8 * g and 0 <= Y - v < new[m].shape[0] and 0 <= X - u < new[m].shape[1] and new[m][Y - v, X - u]), None)
            if o: b[z, Y, X] = new[o[0]][Y - o[2], X - o[1]]; continue
        for z, Y, X in cells:
            if new[n][Y - y, X - x]: b[z, Y, X] = new[n][Y - y, X - x]                                    # 0: that tile of it is still the old one (the Spire, but for its wings)
        if k < .8 * size: continue                                                                       # only the top of it was ever meant to show (the Drownings)
        for r, c in np.ndindex(new[n].shape):                                                             # a hedge along the edge of the map had the top row of some roofs: they go behind it, where there's a sheet free
            Y, X = y + r, x + c
            if T['flags'][n][r][c] == [2, 0, 1] and 0 <= Y < H and 0 <= X < W and not (b[:, Y, X] == new[n][r, c]).any() and b[1, Y, X] == 0 and b[2, Y, X]: b[1, Y, X] = new[n][r, c]
    return b


def _unlit(b):
    """the wooden cottage (gl_cot) came with the bottom half of a street lamp two squares over its right-hand corner.  Off it goes, unless the lamp's other half is there"""
    LAMP, TOP, FOOT = 3255, 3247, (3067, 3068, 3069, 3070)
    for z, y, x in np.argwhere(b == LAMP):
        if y + 7 < b.shape[1] and any((b[k, y + 7, x - 3:x + 1] == FOOT).all() for k in range(3) if x >= 3) and not (y and (b[:, y - 1, x] == TOP).any()): b[z, y, x] = 0
    return b


def at_home(a, mid):
    """see the top"""
    b = a.copy(); mid = int(mid) if str(mid).isdigit() else -1; new = table()['new']; H, W = a.shape[1:]
    for (n, x, y), m in INSTEAD.get(mid, {}).items():
        g, o = grid(n), grid(m)
        for r, c in np.ndindex(g.shape):
            if g[r, c] and o[r, c] and 0 <= y + r < H and 0 <= x + c < W: q = b[:, y + r, x + c]; q[q == g[r, c]] = o[r, c]
    turn = {}
    for k, maps in LANDS.items():
        if mid in maps: turn.update({s: t for n in ('gt_tower', 'gt_gate4', 'gt_gate6') if '%s_%s' % (n, k) in new for u, v in zip(new[n], new['%s_%s' % (n, k)]) for s, t in zip(u, v) if s})
    if mid in DARK: turn.update({s: t for n in new if n + '_d' in new for u, v in zip(new[n], new[n + '_d']) for s, t in zip(u, v) if s != t})
    was = b.copy()
    for t in np.unique(was).tolist():
        if t in turn: b[was == t] = turn[t]
    return b
