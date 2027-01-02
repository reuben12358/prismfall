"""The Carters' Ovens (532): the hole at the foot of the dune on Marram Down.
What it is: a bakehouse.  The salt carters dug it into the warm side of the dune and built three ovens across the back, so there'd be bread for the road.  They stopped.  The Fidough didn't.
The big thing: the ovens, all in one brick front, still going, and a dog lying where the loaves would come out.
Who's here: the one in charge, in front of the middle oven, which is his, and his berries with him.  One asleep at each of the others.  One bringing wood, a stick at a time, which is how the fires have stayed in.  A Meowth at
the table that's been waiting to be served for some while.
Small places: the wood store; the table, with the flour still on it in sacks; the cold corner by the way in, where the dough was left to rest.
Sand, like the rest of the hill.  0 all of it.
Art to ask for: a brick oven mouth with a fire in it, 1 by 1, and a tray of loaves, 2 by 1 (the fires are the middle square of a real fireplace)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Carters' Ovens"
MOVED = {(12, 11): (13, 13), (20, 10): (26, 14), (5, 11): (6, 16), (10, 10): (17, 24)}       # him, in front of his own; the best ball behind the wood; the potion at the far end of the table; the ice stone in the cold corner, where it's been doing some good
WAIVE = {(12, 10)}                                                                         # where he used to hop back to; the square above his new place is open
W, H = 30, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
bake = M((5, 8), (21, 8), (22, 11), (22, 17), (19, 19), (8, 19), (4, 17), (4, 10))
store = M((21, 13), (24, 12), (28, 12), (28, 17), (26, 19), (21, 18))
way = M((10, 18), (17, 18), (19, 21), (19, 26), (17, 27), (17, 31), (14, 31), (14, 26), (12, 22))
floor = bake | store | way
d = C(); d.area('_', (7, 11), (20, 11), (20, 14), (7, 14)); d.area('=', (11, 14), (16, 14), (16, 19), (17, 22), (17, 31), (14, 31), (14, 23), (11, 18))
h = Dyed(W, H, 57, rock('sand'), "0-33| 4", d.text(), {}, roads=[('street', 'warm'), ('patch', 'E_floorpatch_')], steps='sand', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((19, 19), (23, 19), (22, 23), (19, 23)); S2 = M((6, 20), (11, 21), (12, 25), (8, 24)) | M((22, 8), (26, 9), (26, 11), (22, 11))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the ovens: one brick front, three rows high, and a mouth every four squares
for x in range(7, 20):
    e = 'w' if x == 7 else 'e' if x == 19 else 'm'
    T('qy_lip%s0' % e, (x, 8)); T('qy_f1%s0' % e, (x, 9))
    if x not in (9, 13, 17): T('qy_f2%s0' % e, (x, 10))
h.bit('mn_fire_lit', 1, 1, (9, 10), (13, 10), (17, 10))
# ---- his berries
T('mn_soil', (11, 12), (15, 12))
# ---- the table, the flour, the wood
P(('hb_tables', 7, 15)); P(('hb_barrel2', 5, 9)); T('wr_sacks', (5, 13), (5, 14), (6, 13)); T('hb_keg', (5, 15))
P(('fw_wood', 24, 12), ('fw_wood', 24, 13), ('nt_log', 24, 17), ('fw_wood', 26, 17)); T('cv_tools', (22, 17))
T('hb_keg', (18, 23), (18, 24)); P(('hb_boxes', 17, 21)); T('nt_rocks_s1', (20, 17))
L = h.life
L('FIDOUGH', 9, 12, 'sleeps', face='right', why="asleep in front of the first oven.  It's the best one; the draught's right"); L('FIDOUGH', 17, 12, 'sleeps', face='left', why='asleep in front of the third')
L('FIDOUGH', 23, 15, 'walks', [(18, 15)], face='left', why='brings the wood, a stick at a time.  This is why the fires are still in')
L('MEOWTH', 10, 17, face='up', why='waiting to be served')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
