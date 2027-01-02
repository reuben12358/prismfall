"""rooms.py: an indoor map in real walls and real floors, every square where it was.  (Claude 2027-01-02)

The rooms were drawn with wall sets a script had made (H N F A P G Z Q Y T, and the balcony B).  They all have the same parts: the dark outside, the top of a wall, its face, its foot, the floor.  dress() finds those parts on a finished
map and lays AkizaKura16's real ones in their place: the same rooms, the same doors, the same things in them.  Which walls and which floor a place gets is chosen by hand in mapgen/data/rooms.yaml.  A map with no entry there is left alone.

    L = rooms.dress(L, map_id)          natural/put.py does it to every map it puts in
    python3 natural/rooms.py ID...      does it to mapgen/data/raw/ID.npy, for the maps nobody has drawn by hand (then build them); --dry only says what would change

What was open stays open and what was shut stays shut: where a door stood in a wall, the wall behind it is a piece of the same paper you can walk through (wo_)."""
import json, os, re, sys
import numpy as np
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = os.path.join(_M, 'data')
WALLS = 'HNFAPGZQYTB'; VOIDS = re.compile(r'm[0-3P][ab]?$|[EW]$|N[wme]$|in[EW]\d$'); _C = {}
# which square of a wall set closes the dark off against the room, by the sides the room is on (north, south, west, east)
EDGE = {(1, 0, 0, 0): (1, 0), (0, 1, 0, 0): (1, 2), (0, 0, 1, 0): (0, 1), (0, 0, 0, 1): (2, 1), (1, 0, 1, 0): (0, 0), (1, 0, 0, 1): (2, 0), (0, 1, 1, 0): (0, 2), (0, 1, 0, 1): (2, 2), (1, 1, 0, 0): (5, 2), (0, 0, 1, 1): (7, 3),
        (1, 1, 1, 0): (4, 2), (1, 1, 0, 1): (6, 2), (1, 0, 1, 1): (7, 2), (0, 1, 1, 1): (7, 4), (1, 1, 1, 1): (3, 2)}


def data():
    if not _C:
        import yaml
        S = json.load(open(os.path.join(D, 'stamps_rjc.json'))); old = {}
        for n, s in S.items():
            if n[1:2] == '_' and n[0] in WALLS and isinstance(s, dict) and s.get('w') == s.get('h') == 1:
                for z in range(3):
                    if s['layers'][z][0][0]: old[s['layers'][z][0][0]] = (n[0], n[2:])
        kit = {n: np.array(s['layers']).max(0) for n, s in S.items() if n[:3] in ('wl_', 'wo_', 'fl_')}
        _C.update(old=old, kit=kit, places={})
        for k, v in yaml.safe_load(open(os.path.join(D, 'rooms.yaml')))['places'].items():
            a, _, b = str(k).partition('-'); _C['places'].update({i: v for i in range(int(a), int(b or a) + 1)})
    return _C


def part(old, c):
    """what this square was: ('void' | 'top' | 'face' | 'foot' | 'floor' | '', family, was the floor under it)"""
    q = [old[t] for t in c if t in old]; fl = next((f for f, r in q if re.match(r'f\d$', r)), None); vo = next((f for f, r in q if r[0] != 'm' and VOIDS.match(r)), None) or next((f for f, r in q if VOIDS.match(r)), None)
    for f, r in q:
        if r[:3] == 'lip': return 'top', f, fl and not vo
        if r[:4] == 'face': return 'face', f, fl
        if r[:4] == 'base': return 'foot', f, fl
    if vo and not fl: return 'void', vo, None
    return ('floor', fl, fl) if fl else ('', '', None)


def dress(L, mid, say=None):
    d = data(); P = d['places'].get(mid)
    if not P or not any(t in d['old'] for t in np.unique(L).tolist()): return L
    import render as RD
    spec = [t for t in RD.tilesets().values() if t['tileset_name'] == 'PF Rejuv'][0]; pas, pri, tag = spec['passages'], spec['priorities'], spec['terrain_tags']; old, kit = d['old'], d['kit']; H, W = L.shape[1:]; out = L.copy()
    Q = [[part(old, [int(v) for v in L[:, y, x]]) for x in range(W)] for y in range(H)]; walls, floors = P.get('walls') or {}, P.get('floors') or {}; trim = P.get('trim')
    def is_open(c):
        for t in reversed(c):
            if t and t < len(pas):
                if pas[t] & 15 == 15 and tag[t] != 13: return False
                if pri[t] == 0 and tag[t] != 13: return True
        return True
    dark = lambda y, x: not (0 <= y < H and 0 <= x < W) or Q[y][x][0] == 'void' or Q[y][x][0] == 'top' and not Q[y][x][2]
    nothing = lambda y, x: 0 <= y < H and 0 <= x < W and Q[y][x][0] == '' and not L[:, y, x].any()
    for y in range(H):
        for x in range(W):
            k, f, fl = Q[y][x]; c = [int(v) for v in L[:, y, x]]
            if not k: continue
            rest = [t if t and t not in old else 0 for t in c]; was = is_open(c); new = None
            if dark(y, x):
                if not trim: new = None if k == 'top' else ('wl_cream', 1, 1)
                else:
                    side = tuple(int(not dark(*q) and not nothing(*q)) for q in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)))
                    if any(side): new = ('wl_' + trim, *EDGE[side])
                    else:
                        at = [not dark(*q) and not nothing(*q) for q in ((y + 1, x + 1), (y + 1, x - 1), (y - 1, x + 1), (y - 1, x - 1))]; new = ('wl_' + trim, *next((p for p, a in zip(((5, 3), (6, 3), (5, 4), (6, 4)), at) if a), (1, 1)))
            elif k == 'top':                                                                       # the top of a wall with a floor behind it: you look down on it
                w = walls.get(f)
                if w: l, r = x > 0 and Q[y][x - 1][0] == 'top', x < W - 1 and Q[y][x + 1][0] == 'top'; new = ('wl_' + w, {(1, 1): 5, (0, 1): 4, (1, 0): 6, (0, 0): 3}[(int(l), int(r))], 2)
            elif k in ('face', 'foot'):
                w = walls.get(f)
                if w: new = ('wl_' + w, x % 5, 4 if k == 'foot' else 3)
            elif k == 'floor':
                # a door or a lamp in the foot of a wall (or a candlestick on top of one), with the floor showing through behind it
                def reach(kinds, i):
                    q = x + i
                    while 0 <= q < W and Q[y][q][0] == 'floor' and any(int(v) and int(v) not in old for v in L[1:, y, q]): q += i
                    return 0 <= q < W and Q[y][q][0] in kinds
                up = Q[y - 1][x] if y else ('', '', None)
                if any(rest[1:]) and up[0] == 'face' and walls.get(up[1]) and (reach(('foot',), -1) or reach(('foot',), 1)): new = ('wl_' + walls[up[1]], x % 5, 4)
                elif any(rest[1:]) and not was and reach(('top',), -1) and reach(('top',), 1) and (walls.get(Q[y][x - 1][1]) or walls.get(Q[y][x + 1][1])): new = ('wl_' + (walls.get(Q[y][x - 1][1]) or walls[Q[y][x + 1][1]]), 5, 2)
                elif floors.get(f): new = ('fl_' + floors[f], 0, 0)
            if not new: continue
            t = int(kit[new[0]][new[2]][new[1]]); o = [t, rest[1], rest[2]]
            if rest[0]: o = [t, rest[0], rest[1] or rest[2]] if not (rest[1] and rest[2]) else o
            if was and not is_open(o) and new[0][:3] == 'wl_' and new[2] == 4: o[0] = int(kit['wo_' + new[0][3:]][0][new[1]])
            if is_open(o) != was:
                if was: say is not None and say.append('%d: %d,%d was open and is shut' % (mid, x, y))
                elif not o[2]: o[2] = 505
                else: say is not None and say.append('%d: %d,%d was shut and is open' % (mid, x, y))
            out[:, y, x] = o
    return out


if __name__ == '__main__':
    sys.path.insert(0, _M)
    for i in [int(a) for a in sys.argv[1:] if a.isdigit()]:
        f = os.path.join(D, 'raw', '%d.npy' % i); a = np.load(f); say = []; b = dress(a, i, say); print(i, int((a != b).any(0).sum()), 'squares dressed', *say[:20], sep='\n  ' if say else ' ')
        if '--dry' not in sys.argv: np.save(f, b.astype(a.dtype))
