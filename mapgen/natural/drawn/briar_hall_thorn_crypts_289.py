"""Briar Hall, the Thorn Crypts (289).
WHO BUILT IT   Aldric's son, who wanted him under something heavy.
WHAT IT'S FOR  Kings.
WHAT'S HAPPENED SINCE   It's under the garden.  The roots found them.
THE BIG THING  Every king's got a tree standing on him.  They come down through the roof, as thick as a man, and take hold of the lid.  That's why nothing rots down here, and it's why the roses are that colour.
THE PLAN       It's what holds the house up.  A fat pier wherever there's a wall upstairs, and a king in each bay between.  The west end's half come in, since the wing did.  Down at the south there's one vault with nothing over it
               but grey earth, and nothing grows in that at all.
SMALL PLACES   Griselda's candles.  The one on the east with no tree and no lid: that's the Queen's.  It's been ready since she was twenty-one, and it's kept very clean.  The flowers somebody left in the south vault, which are still fine."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 35, 31; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = k
box('s', 16, 3, 18, 4); box('s', 14, 5, 20, 8)                                                                  # the foot of the stair
box('s', 11, 9, 23, 21); box('s', 4, 11, 10, 21); box('s', 24, 11, 30, 21); box('s', 3, 17, 3, 20); box('s', 31, 13, 31, 17)          # the undercroft
for x0, y0, x1, y1 in ((8, 11, 9, 13), (25, 11, 26, 13), (8, 19, 9, 21), (25, 18, 26, 21), (12, 18, 13, 21), (21, 18, 22, 21)): box(' ', x0, y0, x1, y1)     # the piers
box('g', 14, 22, 20, 23); box('g', 12, 24, 22, 27); box('g', 14, 28, 20, 28)                                     # the south vault
ROOM = dict(s=(['fl_crypt'], 3), g=(['L_floorpatch_00'], 3))
h = Sketch(W, H, 59, rock('chalk'), "0-30| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_crypt')); h.wild[:] = False
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
NIGHT = bit('wl_cream', 1, 1)
def build(TRIM):
    """floors, the stone that stands over them, and the dark with the top of a wall round it: real pieces, the way natural/rooms.py lays them"""
    fl = f != ' '; wall = {}; S = rooms.STONE[TRIM]; ins = lambda x, y: 0 <= x < W and 0 <= y < H and bool(fl[y, x] or (x, y) in wall)
    for y, x in np.argwhere(fl):
        for j in range(ROOM[f[y, x]][1]):
            if y - 1 - j < 0 or fl[y - 1 - j, x]: break
            wall.setdefault((int(x), int(y) - 1 - j), (j, ROOM[f[y, x]][1], int(x), int(y)))
    def ground(x, y):
        F = ROOM[f[y, x]][0]; t = F[(x + y * 3) % len(F)]; return t if isinstance(t, int) else P1(t)
    for y in range(H):
        for x in range(W):
            if fl[y, x]: h.raws.append((0, x, y, ground(x, y))); continue
            if (x, y) in wall:
                j, n, a, b = wall[x, y]; t = bit(*S['foot']) if j == 0 else bit(*S['top'][0 if (x - 1, y) not in wall and not fl[y, x - 1] else 2 if (x + 1, y) not in wall and not fl[y, x + 1] else 1]) if j == n - 1 else bit(*S['face'])
                h.raws += [(0, x, y, ground(a, b) if j == 0 else t if 0 < j < n - 1 else NIGHT), (1, x, y, 0 if 0 < j < n - 1 else t), (2, x, y, 505)]; continue
            solid = TRIM in ('tan', 'white'); ins2 = lambda a, b: ins(a, b) and not (solid and (a, b) in wall and b > y)                            # a town wall has its own top: nothing over it
            side = [ins2(*q) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y))]; name = ''.join(k for k, q in zip('nswe', side) if q) or next((k for k, q in zip(('SE', 'SW', 'NE', 'NW'), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if ins2(*q)), None)
            near = next((q for q in ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)) if 0 <= q[0] < W and 0 <= q[1] < H and fl[q[1], q[0]]), None)
            h.raws += [(0, x, y, ground(*near) if near and name and not solid else NIGHT), (1, x, y, bit(*S[name]) if name else 0), (2, x, y, 505)]
build('white')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.raws += [(0, x, y, bit('stw_stair_long', 1, 1)) for x in (16, 17, 18) for y in (3, 4)]
# ================================ THE KINGS, and what's standing on them
def king(x, y, rows, near=()):
    """(x, y): the left end of the lid.  The tree comes down behind it from as high as you like, and its feet go over the top"""
    part(h, 'pf_g_tree2', x - 1, y - len(rows), rows); P(('pf_stonebench', x, y)); [T(t, q) for t, *qs in near for q in qs]
king(13, 13, [3, 3, 3, 3, 3, 3, 4, 5], [(17836, (16, 12)), (17831, (11, 12))])                     # Aldric
king(20, 13, [3, 3, 3, 3, 3, 3, 4, 5], [(17836, (23, 12)), (17831, (18, 12))])                                      # Isolde
king(6, 14, [3, 3, 3, 3, 3, 4, 5], [(17831, (4, 13))])                                                            # the son, who had the idea
P(('pf_stonebench', 10, 20), ('pf_stonebench', 23, 19)); T(17864, (10, 19)); T(17868, (24, 18)); T(17831, (23, 18)); T(17836, (15, 18))      # two it's only just got to
# ---- what the west wing did when it came down
P(('x_boulder_moss', 6, 19), ('stw_rubble', 5, 20), ('stw_rubble', 7, 16)); [T(t, q) for t, q in ((5608, (3, 17)), (5611, (4, 17)), (5608, (3, 18)), (5610, (4, 18)), (5611, (5, 18)), (5608, (6, 21)), (5611, (7, 21)), (5608, (4, 21)), (5611, (5, 21)))]
# ---- hers.  No tree, and no lid
P(('pf_stonebench', 28, 14), ('mn_candelabra', 27, 13)); T('mn_orchid', (30, 15)); h.raws += [(1, x, y, P1('mn_rugG_' + k)) for (x, y), k in zip(((27, 15), (28, 15), (29, 15), (27, 16), (28, 16), (29, 16)), ('nw', 'n', 'ne', 'sw', 's', 'se'))]
# ---- the stair, and the piers
P(('cv_lamp_on', 11, 9), ('cv_lamp_on', 23, 14), ('pf_wlamp', 15, 21)); T(5868, (12, 7), (4, 9)); T(5869, (5, 9), (26, 12)); T(5870, (22, 7), (8, 12)); T('cv_fung0', (11, 15), (30, 20)); T('cv_shelf', (24, 20), (4, 16))
# ---- Griselda's candles.  She looks along row 16, so there are none on it
T(2234, (11, 14), (9, 15), (12, 16), (9, 18), (11, 18))
# ================================ THE SOUTH VAULT.  Three beds, dug and dug again
S = np.zeros((H, W), bool)
for x0, y0, x1, y1 in ((13, 26, 14, 27), (19, 25, 21, 26), (18, 23, 20, 23)): S[y0:y1 + 1, x0:x1 + 1] = True
sh = shapes(S); h.raws += [(1, int(x), int(y), P1('S_floorpatch_%02d' % sh[y, x])) for y, x in np.argwhere(S)] + [(1, 17, 27, 4941), (2, 17, 27, 505)]
T('cv_tools', (13, 25)); T('wr_sacks', (22, 24)); T('wr_bones0', (16, 24))
# ================================ who's here
L('ODDISH', 19, 25, face='down', why="has planted itself, to help"); L('ODDISH', 20, 25, face='left', why="has planted itself too"); L('ODDISH', 21, 25, face='up', why="isn't sure it's working")
L('MINCCINO', 30, 14, 'flies', [(30, 14)], face='left', why="does the Queen's every morning.  You could eat off it")
L('TANGELA', 8, 15, face='left', why="came in with the roots, and hasn't noticed it isn't one")
L('DUSKULL', 8, 18, 'flies', [(8, 18)], face='right', why="is sitting up with Griselda.  Keeps nodding off")
L('GOLBAT', 24, 12, 'flies', [(18, 9), (27, 17)], face='left', why="sleeps in the tree over Isolde, and the tree's just been moved by somebody putting a light on")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
