"""Pyre Keep, the Hall of Oaths (247).
WHO BUILT IT   Veyra Ashfall, who swore the Law of Plain Speech and then wanted somewhere to enforce it.
WHAT IT'S FOR  Being asked.
WHAT'S HAPPENED SINCE   Nobody's taken the fire out.  The garrison has its dinner in the west end, by the door, because you never know.  The east end's filled up with everything anybody's ever sworn to.
THE BIG THING  To get to the Dominar you walk over the fire, on an iron grating, to a floor with nothing round it; and there's somebody on it, and they ask you something.
THE PLAN       A square hall, a square pit in it, and an island in the pit.  There's no way to the north door but across.
TWO ENDS       West: the table, the spears, the stair to the dead.  East: the stones.  One for every treaty, duel and boast.  They're running out of floor.
The same house as 246 (through the north door) and 254 (down the stair)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 33, 23; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = k
box('h', 13, 5, 19, 8); box('h', 11, 9, 21, 18); box('h', 4, 11, 10, 19); box('h', 22, 11, 28, 19); box('h', 29, 13, 29, 17); box('h', 3, 12, 3, 14); box('h', 8, 19, 24, 20); box('h', 4, 20, 8, 20); box('h', 4, 21, 7, 21); box('h', 14, 21, 18, 22)
ROOM = dict(h=(['fl_taupe'], 4))
# ---- the pit, and the island in it
pit = np.zeros((H, W), bool); pit[9:19, 11:22] = True; pit[11:17, 13:20] = False; pit[9:19, 15:18] = False
d = Canvas(W, H, '.'); d.g[pit] = '~'
h = Sketch(W, H, 61, rock('basalt'), "0-22| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), steps='basalt', ground=P1('fl_taupe')); h.wild[:] = False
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
h.raws += [(0, x, y, P1('lm_grate')) for x in (15, 16, 17) for y in (9, 10, 17, 18)]                                                 # the iron
STEP = bit('stt_stair_long', 1, 1)
def behind(*at): h.raws.extend((2, x, y, 0) for x, y in at)                                             # where something stands up against the foot of a wall
behind((4, 10), (6, 10), (8, 10), (9, 10), (10, 10), (23, 10), (26, 10), (28, 10))
# ================================ the north door, and who's beside it
h.raws += [(z, x, y, NIGHT if z == 0 else 0) for z in (0, 1) for x in (15, 16, 17) for y in (3, 4)]
P(('stt_arch_wide', 14, 2), ('dragon_sit', 18, 3), ('wr_ban_ash', 13, 6))
# ================================ THE ISLAND
P(('fw_brazier', 16, 12))
# ================================ WEST: dinner, and what you'd want if it was interrupted
h.raws += [(0, 3, y, STEP) for y in (12, 13)]; P(('pf_signpost', 4, 10), ('fw_stone', 6, 10), ('fw_stone', 8, 15), ('wr_rack', 8, 10), ('wr_rack', 9, 10), ('wr_ban_ash', 10, 9))
for i in (0, 1): T(3358 + i, (5 + i, 15)); T(3366 + i, (5 + i, 16), (5 + i, 17)); T(3374 + i, (5 + i, 18))
T('mn_dt_plate', (5, 15), (6, 16), (5, 17)); T(2861, (6, 15), (6, 17)); T('mn_dt_cand', (5, 16)); T(5147, (4, 15), (4, 17), (7, 15), (7, 18))
P(('hb_cask', 10, 18), ('hb_barrel2', 4, 19)); T('hb_keg', (5, 19)); T('lm_junk1', (6, 20)); T('wr_sacks', (4, 21), (5, 21))
# ================================ EAST: everything anybody's sworn to, in the order they ran out of room
P(('fw_stone', 26, 10), ('fw_stone', 24, 15))                                                                 # the two that count
P(('pf_roadstone', 28, 10), ('pf_roadstone', 23, 10), ('pf_roadstone', 26, 12), ('fw_stone', 28, 15), ('pf_roadstone', 22, 14), ('pf_roadstone', 26, 16), ('fw_stone', 22, 17), ('pf_roadstone', 28, 18), ('pf_roadstone', 24, 18)); T('cv_tools', (25, 13))
P(('x_boulder_basalt', 26, 18), ('stt_rubble', 25, 18)); T(2233, (23, 12), (25, 15))
# ================================ the door you came in by
P(('wr_ban_ash', 13, 18), ('pf_logbench', 20, 20))
# ================================ who's here
L('MAGCARGO', 12, 13, 'flies', [(12, 17), (12, 11)], face='down', why="goes round the pit.  It's heard every oath there is, from underneath")
L('KLEFKI', 5, 11, 'flies', [(5, 11)], face='down', why="has the key of the crypts, and gives it up when it's asked properly")
L('HOUNDOUR', 8, 18, face='left', why="is under the table as far as anybody's concerned")
L('CHARMELEON', 7, 21, 'flies', [(7, 21)], face='left', why="does the cooking.  Everything's very well done")
L('BAGON', 27, 14, face='left', why="has been trying to knock that one over since it was a fortnight old.  It's a wedding")
L('SALANDIT', 20, 14, 'flies', [(20, 14)], face='left', why="lies on the edge, where it's hot, and looks as if it's listening") 
L('ROGGENROLA', 27, 17, 'flies', [(27, 17)], face='left', why="thinks they're all its relations")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
