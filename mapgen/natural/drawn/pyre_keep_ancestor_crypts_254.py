"""Pyre Keep, the Ancestor Crypts (254).
WHO BUILT IT   The second Dominar, for the first.  "Stand straight before the mountain, or do not stand at all," it says on him.  So they stood him up.
WHAT IT'S FOR  The Ashfall dead.  They've all been buried standing, since.  Nobody wanted to be the first who wasn't.
THE BIG THING  The parade.  The kings and queens are drawn up on the west, and the riders on the east, in armour, in ranks, facing in; and you have to walk up between them to get to him.
THE PLAN       It's a drill yard with a roof on.  A parade ground down the middle, with the fire let into the floor to keep them dry, and a barrack room each side of it.  The kings' is longer.  There've been more of them.
THE GAP        There's a place in the front rank on the west with nobody in it.  It's been swept.  Hrothgar had it measured.
WHAT STAYED    Rows 11 and 18, where the bells are, and the square in front of each of them.
The same house as 247, which is up the stair."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 33, 29; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = k
box('h', 11, 5, 21, 9); box('h', 9, 10, 23, 22); box('h', 12, 23, 20, 25); box('h', 14, 26, 18, 28)              # where he is, the ground, the stair
box('b', 3, 11, 7, 20); box('b', 2, 21, 6, 24); box('b', 25, 11, 29, 20); box('b', 8, 15, 8, 17); box('b', 24, 15, 24, 17)                # the two barracks
ROOM = dict(h=(['fl_dark'], 4), b=(['fl_taupe'], 3))
pit = np.zeros((H, W), bool)
for x0, y0, x1, y1 in ((9, 11, 10, 14), (9, 18, 10, 21), (22, 11, 23, 14), (22, 18, 23, 21)): pit[y0:y1 + 1, x0:x1 + 1] = True
d = Canvas(W, H, '.'); d.g[pit] = '~'
h = Sketch(W, H, 61, rock('basalt'), "0-28| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), steps='basalt', ground=P1('fl_dark')); h.wild[:] = False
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
h.raws = [r for r in h.raws if not (r[0] == 0 and pit[r[2], r[1]])]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def behind(*at): h.raws.extend((2, x, y, 0) for x, y in at)
STEP = bit('stt_stair_long', 1, 1); h.raws += [(0, x, y, STEP) for x in (15, 16, 17) for y in (26, 27, 28)]
# ================================ THE FIRST.  Upright
P(('monument', 14, 1), ('dragon_black', 11, 3), ('fw_brazier', 13, 8), ('fw_brazier', 20, 5)); T(2233, (15, 7), (17, 7)); T('mn_orchid', (18, 6))
# ================================ THE GUARD, down both sides of the way in
P(*[('mn_armour', x, y - 1) for x, y in ((13, 14), (13, 20), (13, 22), (19, 14), (19, 16), (19, 20), (19, 22))])
# ================================ WEST: who ruled.  Five ranks, the oldest at the back, and the gap.  They've had to let the far wall out twice
P(*[('mn_armour', x, y - 1) for x, y in ((3, 14), (4, 14), (5, 14), (3, 18), (4, 18), (5, 18), (6, 18), (3, 20), (4, 20), (6, 20), (2, 22), (3, 22), (4, 22), (5, 22), (2, 24), (3, 24))]); h.raws.append((0, 5, 20, P1('fl_cream')))
P(('fw_stone', 6, 11), ('wr_ban_ash', 3, 9)); T(4846, (7, 11), (4, 11), (7, 20), (6, 24)); behind((3, 10)); T(2234, (7, 13))
# ================================ EAST: who rode, and what they rode
P(('fw_stone', 26, 11), ('dragon_sit', 25, 16)); [T(bit('dragon_sit', c, r), (28 + c, 12 + r)) for c in (0, 1) for r in (0, 1, 2, 3)]; P(*[('mn_armour', x, y - 1) for x, y in ((29, 18), (28, 20), (29, 20))]); T(4846, (25, 11), (29, 11)); T('mn_plinth', (27, 16)); T('wr_bones0', (29, 16))
# ================================ whoever does the polishing
P(('cv_lamp_on', 13, 23), ('wr_ban_ash', 19, 23)); T(5147, (12, 24)); T('wr_sacks', (12, 25)); T('hb_keg', (12, 23))
# ================================ who's here
L('GOLETT', 13, 16, face='down', turns=False, why="is filling in for one that fell over.  That was in AF 250")
L('RUNERIGUS', 21, 8, 'flies', [(21, 8)], face='left', why="is an epitaph.  Nobody's ever asked whose")
L('SHELGON', 28, 17, 'sleeps', face='left', why="is waiting to be something you could ride")
L('SLUGMA', 9, 12, 'flies', [(9, 13), (10, 12)], face='down', why="lives in the pit, and keeps them all nice and dry")
L('MURKROW', 17, 2, 'flies', [(17, 2)], face='left', why="sits on the First.  He's been told it's an honour")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
