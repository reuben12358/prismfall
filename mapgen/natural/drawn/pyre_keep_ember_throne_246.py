"""Pyre Keep, the Ember Throne (246).
WHO BUILT IT   The first Dominar, for his dragon.
WHAT IT'S FOR  Her.  He had a chair put at the top end, later, so that he could be near her.
WHAT'S HAPPENED SINCE   It's been a stable for a hundred and eighty years and nobody's ever called it one.  Hrothgar's at the front, and he's taken the dragons.
THE BIG THING  It's a stable.  Three stalls down each side, a name on every one, and at the top the king's seat with its back to the whole crater: there's no wall there, and no glass, because that's how they come in.
THE PLAN       A nave for something with wings.  The stalls are as deep as a dragon is long.  Whoever's in the chair's got the fire behind him, so you can't see his face.
WHO'S LEFT     The one who's too old to go, in the end stall on the left.  A Bagon who's too young, and who's got hold of a cloak.  The people who look after the place, and say it's an honour.
The same house as 247, through the south door."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 27, 27; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = k
box('w', 6, 0, 20, 5)                                                                                            # the crater
box('h', 6, 6, 20, 9); box('h', 9, 10, 17, 24)                                                                   # the seat, and the nave
for y0, y1 in ((12, 14), (17, 19), (22, 23)): box('s', 3, y0, 8, y1); box('s', 18, y0, 23, y1)                     # the stalls
box('h', 11, 25, 15, 26)
ROOM = dict(h=(['fl_taupe'], 2), s=([14414], 2), w=(['fl_taupe'], 1))
d = Canvas(W, H, '.'); d.g[0:5, 6:21] = '~'
h = Sketch(W, H, 61, rock('basalt'), "0-26| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), steps='basalt', ground=P1('fl_taupe')); h.wild[:] = False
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
build('tan')
h.raws = [r for r in h.raws if not (r[0] == 0 and d.g[r[2], r[1]] == '~')]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def behind(*at): h.raws.extend((2, x, y, 0) for x, y in at)
# ================================ THE WINDOW.  Two pillars, and she's on the rock between them where she always came down
P(('dragon_rust', 11, 0), ('pillar_black', 6, -2), ('pillar_black', 19, -2)); T('qy_rail_w', (8, 5), (16, 5)); T('qy_rail_m', (9, 5), (17, 5)); T('qy_rail_e', (10, 5), (18, 5))
# ================================ THE SEAT
h.raws += [(1, 13, 5, 2177), (2, 13, 5, 505)]
for j in (0, 1, 2): [T(2176 + 8 * j + i, (12 + i, 5 + j)) for i in (0, 1, 2) if (i, j) != (1, 0)]                     # basalt, and not comfortable
P(('fw_brazier', 10, 7), ('fw_brazier', 16, 7)); T('mn_trunk', (17, 9))
P(('pf_beacon', 13, 13),)
behind((7, 11), (8, 11), (20, 11), (7, 16), (8, 16), (18, 16), (21, 16), (3, 21), (23, 21))
# ================================ THE STALLS.  If there's a flag up, she's in
P(('wr_ban_ash', 8, 10), ('pf_hayrick', 3, 12), ('hb_barrel2', 7, 11)); T('wr_bones0', (4, 14))                       # the old one's
P(('mn_rail', 7, 16),); T(14324, (3, 18)); T(14325, (4, 18)); T(14326, (5, 18)); T('hb_rope', (7, 19))      # at the front
T('mn_hatboxes', (3, 22)); T('mn_rocking', (4, 23)); P(('mn_coat', 3, 21)); T('hb_keg', (8, 22))                         # the nursery
T('lm_bars_l', (18, 12)); T('lm_bars_m', (18, 13)); T('lm_bars_r', (18, 14)); P(('pf_hayrick', 22, 12), ('hb_barrels', 20, 11)); T('wr_bones1', (22, 14)); T('wr_bones0', (19, 14))      # his
P(('wr_ban_ash', 18, 15), ('pf_roadstone', 21, 16)); T('mn_orchid', (20, 17), (22, 17)); T(2233, (20, 18), (22, 18), (21, 18))      # the one that isn't coming back
P(('mn_sofa', 21, 23), ('mn_books', 23, 21), ('hb_boxes', 18, 22)); T('mn_tea', (20, 23)); T(5147, (20, 22))               # whoever looks after the place
P(('wr_rack', 9, 23), ('wr_rack', 17, 23)); T('wr_sacks', (10, 24))
# ================================ who's here
L('SALAMENCE', 5, 13, 'sleeps', face='right', why="carried his father.  She's as deaf as a post, and nobody's liked to tell her there's a war on")
L('BAGON', 6, 23, face='left', why="has got somebody's cloak.  It's always a Bagon, and it's always a cloak")
L('VIBRAVA', 8, 6, face='up', why="was left behind.  It's watching for them coming back, and it's watching very hard")
L('DREEPY', 20, 13, 'flies', [(20, 13)], face='left', why="is asleep in the Dominar's own dragon's bed, as if it was anybody's")
L('TORKOAL', 15, 17, face='left', why="belongs to the Flame-Keeper.  It's the Flame-Keeper's idea of a spare")
L('SWABLU', 22, 19, 'flies', [(22, 19)], face='up', why="does the dusting in here.  Does this one last, and takes its time")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
