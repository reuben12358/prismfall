"""What Holds It Up (738): the mouth in the foot of the high terrace, on the Conductors' Causeway.
What it is: the inside of the great stone.  You've been walking about on it.  There's nothing under it, and everybody in Zenith's got a theory about that.  It's the iron in it; it's the lightning; it's prayer.
The big thing: it's Drifblim.  They're all in here, up against the roof, pushing.  And there's a hole in the floor, and an airship going by underneath.
Who's here: nine of them, holding it up.  A Drifloon who's sat down for a minute, which is why it leans.  A Braviary in charge of the ballast: he puts one on when it goes up and takes one off when it goes down.  An Emolga, who's just
looked down the hole for the first time.  A Dodrio who doesn't think about it.
0 all of it.
Where things are: the hard stone's ballast, and it's on the pile; the candy's by the rope, for whoever's been up longest; the ether's on the far side of the hole."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "What Holds It Up"
W, H = 38, 30; P1 = K.P1
MOVED = {(8, 12): (22, 20), (13, 11): (5, 13), (17, 8): (29, 13)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 12), (6, 11), (6, 9), (27, 9), (29, 8), (33, 8), (35, 11), (35, 17), (32, 20), (27, 20), (25, 22), (21, 23), (21, 27), (18, 27), (18, 22), (11, 22), (8, 21), (4, 20), (3, 17))
hole = np.zeros((H, W), bool); hole[11:13, 10:21] = True; hole[13:17, 9:22] = True; hole[17:19, 11:21] = True
d.g[room] = '.'; floor = room & ~hole
d.area('_', (23, 11), (32, 11), (33, 15), (30, 18), (24, 18), (24, 14), on='.'); d.area('_', (21, 27), (18, 27), (18, 21), (20, 20), (26, 19), (27, 21), (22, 22), on='.')
d.g[~floor] = '#'
G4 = [[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]]
h = Hung(W, H, 57, rock('chalk'), "0-29| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='chalk', ground=G4, ease=False)
solid = ~room; far = ND.distance_transform_cdt(np.pad(solid, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; yy = np.arange(H)[:, None] * np.ones((1, W), int)
up = np.where(yy < 11, 5, 3)
h.ht = np.where(floor, 3, 3 + np.minimum(far, up)); SKY = hole.copy()
# ---- the far side of the hole goes down two lines where you can see it, and then there isn't any more
h.ht[11, 10:21] = 2; h.ht[12, 10:21] = 1; h.ht[12, 10] = h.ht[12, 20] = 1; SKY[11:13, 10:21] = False
h.sky = SKY; h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor & ~SKY; h.roads = [(k, m & floor) for k, m in h.roads]
def late(L, was=h.late):
    for y, x in np.argwhere(solid & (far > up)): L[0, y, x], L[1, y, x] = P1('S_m%d%s' % (min(3, int(far[y, x] - up[y, x]) - 1), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 18 + i, 26, P1('st_chalk%d' % i)) for i in range(3)] + [(z, x, 27, (P1('S_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
S = K.STAMPS['lm_airship']; h.iron = [(2, 12 + i, 15 + j, next(int(S['layers'][z][j][i]) for z in (2, 1, 0) if S['layers'][z][j][i])) for j in range(3) for i in range(6) if any(S['layers'][z][j][i] for z in (0, 1, 2))]
# ---- the ballast, and what he reads it off
P(('x_boulder_slate', 29, 9), ('x_boulder_basalt', 31, 9), ('x_boulder_basalt', 28, 11), ('x_boulder_slate', 30, 11), ('x_boulder_basalt', 32, 11), ('hb_barrel2', 25, 11), ('cv_lamp_on', 24, 9), ('cv_lamp_on', 8, 9), ('hb_boxes', 33, 15)); T('L_rock0', (27, 13), (30, 13), (34, 13)); T('L_rock1', (32, 13), (28, 14)); T('wr_dial', (26, 12)); T('hb_rope', (27, 16), (23, 19), (7, 14)); T('wr_sacks', (34, 17), (33, 18))
# ---- what they're tied to, so nobody wanders off
T('hb_bollard1', (11, 10), (14, 10), (17, 10), (20, 10), (8, 15), (23, 15)); P(('S_stal', 4, 12), ('S_stal', 33, 7)); T('S_rubble0', (5, 16), (13, 20), (24, 20)); T('S_rubble1', (6, 19), (17, 21), (30, 17)); T('S_rock0', (4, 18), (10, 21)); T('hb_keg', (32, 16))
for x, y, why in ((8, 6, "has the corner.  It's the lowest, because it's the oldest"), (11, 7, "hums while it does it"), (13, 5, "pushing"), (16, 7, "pushing, with its eyes shut"), (18, 5, "pushing, and thinking about Thursday"), (21, 7, "has asked if anybody else can hear a creak"), (23, 5, "pushing"), (26, 6, "doing the Drifloon's bit as well as its own"), (30, 5, "has been up longest, and it's its turn next")): L('DRIFBLIM', x, y, 'flies', [(x, y - 1)], face='down', why=why)
L('DRIFLOON', 26, 18, face='down', why="has sat down for a minute.  That's why it leans")
L('BRAVIARY', 26, 15, face='right', why="has the ballast.  One on when it goes up, one off when it goes down.  He hasn't looked away since spring")
L('EMOLGA', 15, 19, face='up', why="has just had a look down the hole for the first time.  It's going to sit here for a bit")
L('DODRIO', 6, 15, face='right', why="two of them don't think about it.  The third one doesn't think about anything else")
L('ALTARIA', 19, 17, 'flies', [(11, 14), (20, 14)], face='left', why="under the floor, going home")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
