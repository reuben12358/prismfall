"""The Line (607): the hole by the path at the very top of the Icefall Locks, where the ice stops and there's grass.
What it is: Isenmar says the winter's theirs, the Crownland says the grass is theirs, and there was some argument about whether that went for what's underneath.  So they each sent a surveyor and dug to find out.  It goes all the way down.
The big thing: the back wall.  Two falls, side by side, ten steps apart, off the same brook.  One's running.
What's happened since: they put a row of stones down the middle, shook hands, and left a flag each.
Who's here: two Bergmite, as near as they care to come.  A Skwovet whose dinner's gone and rolled over.  A Hoothoot on the middle stone, who belongs to nobody.  A Kricketot who plays for the warm side and a Snom who claps.
0 all of it.
Where things are: the candy's the Skwovet's dinner, on the wrong side; the ball's by the cold pool; the firestone's in among the flowers, where the ground's warmest."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Line"
W, H = 30, 34; P1 = K.P1
MOVED = {(7, 9): (4, 15), (8, 17): (13, 18), (12, 19): (24, 23)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 11), (5, 9), (13, 9), (13, 10), (18, 10), (18, 9), (26, 9), (26, 12), (28, 13), (28, 23), (24, 24), (17, 24), (17, 31), (14, 31), (14, 23), (8, 22), (8, 20), (3, 19))
d.g[room] = '.'; floor = room; warm = floor & (np.arange(W) >= 16)
d.g[warm] = '`'
d.g[0:10, 20:24] = '~'; d.area('~', (18, 11), (20, 9), (24, 9), (25, 11), (25, 14), (22, 15), (18, 15))
d.area('~', (21, 14), (23, 14), (23, 15), (21, 15))
d.area('_', (5, 9), (11, 9), (12, 11), (12, 15), (9, 16), (6, 16), (4, 13))                                # the same pool, on the other side
d.g[11:14, 16:18] = '~'; d.g[11:14, 12:15] = '_'                                                        # and where they'd meet, if anybody'd let them
h = Dyed(W, H, 57, rock('slate'), "0-33| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'gd_ice_')], steps='slate', shade='g', hedge='snow', ground=10395, ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
n = np.full((H, W), 4); n[12:] = 3
h.ht = np.where(floor, 0, np.minimum(far, n)); h.ht[:10, 20:24] = np.minimum(np.array([4, 4, 4, 4, 4, 4, 3, 2, 1, 0])[:, None], 4); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.c[~floor & (np.arange(W) >= 16) & (far < 2)] = '`'
h.raws += [(1, 14 + i, 30, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
P(('fw_fall', 7, 5))
# ---- the stones, from the wall to the door
P(('pf_roadstone', 15, 9), ('pf_roadstone', 15, 13), ('pf_roadstone', 15, 16), ('pf_roadstone', 15, 19), ('pf_roadstone', 15, 22))
P(('fw_ban_i', 13, 21), ('fw_ban_e', 18, 21), ('wr_tripod', 10, 18), ('wr_tripod', 20, 18))
# ---- what grows on each side of it
P(('x_pine_snow', 3, 16), ('x_pine_snow', 5, 17), ('nt_pine_sh', 26, 15), ('nt_sapling', 24, 21), ('cr_clear_e', 11, 8), ('nt_reed1', 19, 9), ('nt_lily', 25, 9))
T(8331, (6, 16), (7, 16), (8, 16), (8, 17), (9, 17), (7, 17), (9, 18), (9, 19), (8, 18), (8, 19), (9, 20), (3, 12), (3, 13), (4, 12 + 2)); T(4838, (25, 16), (26, 18), (25, 18), (27, 18), (27, 19), (26, 19), (25, 19), (24, 19), (27, 20), (26, 20), (25, 20), (28, 21), (27, 21), (27, 22), (26, 22), (25, 22), (28, 22))
T(5638, (20, 16), (21, 16), (20, 17)); T(5639, (22, 16), (22, 17), (23, 16)); T(4941, (21, 17), (23, 17), (21, 21), (22, 21)); T(5658, (19, 22), (20, 22), (21, 22), (20, 21), (22, 22))
T('fw_drift0', (12, 16), (14, 25)); T('fw_drift1', (4, 11), (11, 20)); T('fw_drift2', (14, 20), (13, 15)); T('cr_clear_c', (6, 9), (3, 15)); T('gr_tuft0', (16, 17), (16, 21), (20, 20)); T('gr_tuft1', (17, 15), (22, 19), (16, 27)); T('gr_clover0', (18, 19), (16, 24)); T('fw_tracks1', (14, 23), (14, 28), (12, 19))
P(('nt_log', 21, 15),)
L('BERGMITE', 14, 12, face='right', why="as near as it cares to come.  It looks at the water"); L('BERGMITE', 13, 13, face='right', why="behind the first one, and wants to know what it can see")
L('SKWOVET', 17, 18, face='left', why="that's its dinner over there, on the other side of the stones.  It rolled.  It hasn't worked out what to do about it")
L('HOOTHOOT', 15, 15, 'flies', [(15, 15)], face='down', why="sits on the stone, belongs to nobody, and sleeps with the left eye shut because that side's brighter")
L('KRICKETOT', 20, 20, face='left', why="plays for the warm side.  It's always the same tune, and it's always summer in it"); L('SNOM', 11, 15, 'grazes', face='right', why="eats the edge of the winter, here, every day.  It's never got any further")
L('TADBULB', 21, 12, 'swims', [(23, 12), (19, 13)], face='left', why="goes as far as the line and turns round.  It did try it once")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
