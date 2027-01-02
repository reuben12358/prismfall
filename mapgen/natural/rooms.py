"""rooms.py: an indoor map in real walls and real floors, every square where it was.  (Claude 2027-01-02)

The rooms were drawn with wall sets a script had made (H N F A P G Z Q Y T, and the balcony B).  They all have the same parts: the dark outside, the top of a wall, its face, its foot, the floor.  dress() finds those parts on a finished
map and lays AkizaKura16's real ones in their place: the same rooms, the same doors, the same things in them.  Which walls and which floor a place gets is chosen by hand in mapgen/data/rooms.yaml.  A map with no entry there is left alone.

    L = rooms.dress(L, map_id)          natural/put.py does it to every map it puts in
    python3 natural/rooms.py ID...      does it to mapgen/data/raw/ID.npy, for the maps nobody has drawn by hand (then build them); --dry only says what would change

What was open stays open and what was shut stays shut: where a door stood in a wall, the wall behind it is a piece of the same paper you can walk through (wo_)."""
import json, os, re, sys
import numpy as np
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = os.path.join(_M, 'data')
WALLS = 'HNFAPGZQYTBELS'; VOIDS = re.compile(r'm[0-3P][ab]?$|[EW]$|N[wme]$|in[EW]\d$'); _C = {}
# which square of a wall set closes the dark off against the room, by the sides the room is on (north, south, west, east)
EDGE = {(1, 0, 0, 0): (1, 0), (0, 1, 0, 0): (1, 2), (0, 0, 1, 0): (0, 1), (0, 0, 0, 1): (2, 1), (1, 0, 1, 0): (0, 0), (1, 0, 0, 1): (2, 0), (0, 1, 1, 0): (0, 2), (0, 1, 0, 1): (2, 2), (1, 1, 0, 0): (5, 2), (0, 0, 1, 1): (7, 3),
        (1, 1, 1, 0): (4, 2), (1, 1, 0, 1): (6, 2), (1, 0, 1, 1): (7, 2), (0, 1, 1, 1): (7, 4), (1, 1, 1, 1): (3, 2)}

# the stone sets: which square of which piece goes where the dark meets the room.  ruin and water (Phyromatical's two dungeons) let the floor show at their edges; tan and white (Magiscarf's town walls) stand on the dark
def _stone(A, B, C, post): return {'s': (A, 1, 4), 'n': (C, 1, 0), 'w': (C, 0, 2), 'e': (C, 2, 2), 'nw': (C, 0, 0), 'ne': (C, 2, 0), 'sw': (A, 0, 4), 'se': (A, 2, 4), 'ns': (A, 1, 4), 'we': (A, 0, 1), 'nsw': (A, 0, 4), 'nse': (A, 2, 4), 'nwe': post, 'swe': post, 'nswe': post,
                                   'SE': (B, 0, 1), 'SW': (B, 2, 1), 'NE': (B, 0, 5), 'NW': (B, 2, 5), 'face': (A, 1, 5), 'foot': (A, 1, 6), 'top': ((A, 0, 4), (A, 1, 4), (A, 2, 4))}
def _town(t):
    q, c, m = 'st%s_tower_sq' % t, 'st%s_wall_corners' % t, 'st%s_wall_m' % t; post = ('st%s_post_square' % t, 0, 0)
    return {'s': (m, 0, 0), 'n': (q, 1, 0), 'w': (q, 0, 1), 'e': (q, 2, 1), 'nw': (q, 0, 0), 'ne': (q, 2, 0), 'sw': (q, 0, 2), 'se': (q, 2, 2), 'ns': (m, 0, 0), 'we': ('st%s_wall_v' % t, 0, 0), 'nsw': (q, 0, 2), 'nse': (q, 2, 2), 'nwe': post, 'swe': post, 'nswe': post,
            'SE': (c, 2, 2), 'SW': (c, 1, 2), 'NE': (c, 2, 1), 'NW': (c, 1, 1), 'face': (m, 0, 1), 'foot': (m, 0, 2), 'top': (('st%s_wall_w' % t, 0, 0), (m, 0, 0), ('st%s_wall_e' % t, 0, 0))}
STONE = {'ruin': _stone('cr_ruin_a', 'cr_ruin_b', 'cr_ruin_c', ('cr_ruin_p', 0, 0)), 'water': _stone('cr_water_a', 'cr_water_b', 'cr_water_c', ('cr_water_a', 0, 4)), 'tan': _town('t'), 'white': _town('w')}


def data():
    if not _C:
        import yaml
        S = json.load(open(os.path.join(D, 'stamps_rjc.json'))); old = {}
        for n, s in S.items():
            if n[1:2] == '_' and n[0] in WALLS and isinstance(s, dict) and s.get('w') == s.get('h') == 1:
                for z in range(3):
                    if s['layers'][z][0][0]: old[s['layers'][z][0][0]] = (n[0], n[2:])
        kit = {n: np.array(s['layers']).max(0) for n, s in S.items() if n[:3] in ('wl_', 'wo_', 'fl_', 'cr_') or n[:4] in ('stt_', 'stw_')}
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
    if not P or 'wl_cream' not in d['kit'] or not any(t in d['old'] for t in np.unique(L).tolist()): return L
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
    def ground(*near):                                                                                 # the floor of the first of these squares that has one: what shows round a stone wall's own edge
        for a, b in near:
            if 0 <= a < H and 0 <= b < W and not dark(a, b) and Q[a][b][0] not in ('top', 'face', 'foot'):
                if Q[a][b][0] == 'floor' and floors.get(Q[a][b][1]): return int(kit['fl_' + floors[Q[a][b][1]]][0][0])
                if L[0, a, b]: return int(L[0, a, b])
    for y in range(H):
        for x in range(W):
            k, f, fl = Q[y][x]; c = [int(v) for v in L[:, y, x]]
            if not k: continue
            top = max([z for z in range(3) if c[z] in old], default=-1); rest = [t if t and z > top else 0 for z, t in enumerate(c)]; was = is_open(c); new = None      # what lay under the coded wall goes with it: the real one isn't see-through
            if dark(y, x):
                if not trim: new = None if k == 'top' else ('wl_cream', 1, 1)
                else:
                    side = tuple(int(not dark(*q) and not nothing(*q)) for q in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)))
                    if trim in STONE:
                        name = ''.join(a for a, q in zip('nswe', side) if q) or next((a for a, q in zip(('SE', 'SW', 'NE', 'NW'), ((y + 1, x + 1), (y + 1, x - 1), (y - 1, x + 1), (y - 1, x - 1))) if not dark(*q) and not nothing(*q)), None); night = int(kit['wl_cream'][1][1])
                        if name:
                            under = night
                            if trim in ('ruin', 'water') and side != (0, 1, 0, 0): under = ground((y - 1, x), (y, x - 1), (y, x + 1), (y + 1, x)) or night
                            pc, u, v = STONE[trim][name]; out[:, y, x] = [under, int(kit[pc][v][u]), rest[2] or rest[1]]
                            if is_open([int(t) for t in out[:, y, x]]): out[2, y, x] = out[2, y, x] or 505
                        else: out[:, y, x] = [night, rest[1], rest[2]]
                        continue
                    if any(side): new = ('wl_' + trim, *EDGE[side])
                    else:
                        at = [not dark(*q) and not nothing(*q) for q in ((y + 1, x + 1), (y + 1, x - 1), (y - 1, x + 1), (y - 1, x - 1))]; new = ('wl_' + trim, *next((p for p, a in zip(((5, 3), (6, 3), (5, 4), (6, 4)), at) if a), (1, 1)))
            elif k == 'top':                                                                       # the top of a wall with a floor behind it: you look down on it
                w = walls.get(f)
                if w in STONE:
                    l, r = x > 0 and Q[y][x - 1][0] == 'top', x < W - 1 and Q[y][x + 1][0] == 'top'; pc, u, v = STONE[w]['top'][0 if not l and r else 2 if l and not r else 1]; new = (pc, u, v)
                elif w: l, r = x > 0 and Q[y][x - 1][0] == 'top', x < W - 1 and Q[y][x + 1][0] == 'top'; new = ('wl_' + w, {(1, 1): 5, (0, 1): 4, (1, 0): 6, (0, 0): 3}[(int(l), int(r))], 2)
            elif k in ('face', 'foot'):
                w = walls.get(f)
                if w in STONE:                                                                     # the foot of a stone wall lets the floor in front of it show
                    pc, u, v = STONE[w][k]; g = ground((y + 1, x), (y + 2, x), (y + 3, x), (y + 1, x - 1), (y + 1, x + 1)) or int(kit['wl_cream'][1][1]); out[:, y, x] = [g, int(kit[pc][v][u]), rest[2] or rest[1]]; continue
                if w: new = ('wl_' + w, x % 5, 4 if k == 'foot' else 3)
            elif k == 'floor':
                # a door or a lamp in the foot of a wall (or a candlestick on top of one), with the floor showing through behind it
                def reach(kinds, i):
                    q = x + i
                    while 0 <= q < W and Q[y][q][0] == 'floor' and any(int(v) and int(v) not in old for v in L[1:, y, q]): q += i
                    return 0 <= q < W and Q[y][q][0] in kinds
                up = Q[y - 1][x] if y else ('', '', None)
                if any(rest[1:]) and up[0] == 'face' and walls.get(up[1]) and walls[up[1]] not in STONE and (reach(('foot',), -1) or reach(('foot',), 1)): new = ('wl_' + walls[up[1]], x % 5, 4)
                elif any(rest[1:]) and not was and not set(walls.values()) & set(STONE) and reach(('top',), -1) and reach(('top',), 1) and (walls.get(Q[y][x - 1][1]) or walls.get(Q[y][x + 1][1])): new = ('wl_' + (walls.get(Q[y][x - 1][1]) or walls[Q[y][x + 1][1]]), 5, 2)
                elif floors.get(f): new = ('fl_' + floors[f], 0, 0)
            if not new: continue
            t = int(kit[new[0]][new[2]][new[1]]); o = [t, rest[1], rest[2]]
            if rest[0]: o = [t, rest[0], rest[1] or rest[2]] if not (rest[1] and rest[2]) else o
            if was and not is_open(o) and new[0][:3] == 'wl_' and new[2] == 4: o[0] = int(kit['wo_' + new[0][3:]][0][new[1]])
            if is_open(o) != was:
                if was: say is not None and say.append('%d: %d,%d was open and is shut' % (mid, x, y))
                elif not o[2]: o[2] = 505
                elif not o[1]: o[1] = 505
                else: say is not None and say.append('%d: %d,%d was shut and is open' % (mid, x, y))
            out[:, y, x] = o
    return out


if __name__ == '__main__':
    sys.path.insert(0, _M)
    for i in [int(a) for a in sys.argv[1:] if a.isdigit()]:
        f = os.path.join(D, 'raw', '%d.npy' % i); a = np.load(f); say = []; b = dress(a, i, say); print(i, int((a != b).any(0).sum()), 'squares dressed', *say[:20], sep='\n  ' if say else ' ')
        if '--dry' not in sys.argv: np.save(f, b.astype(a.dtype))
