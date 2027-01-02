"""The Mule Way (550): the hole by the pit props in the lower gallery, Brinecut Mine.
What it is: the stable.  Before the cart line there were mules, and they lived down here, a stall each, with a lamp over it and a manger in it.  The morning the line came they were all taken up into the daylight.
The big thing: the stalls.  Seven in a row, six of them bare, and the lamp lit over the last one, with clean straw down.
Who's here: a Mudbray that was given a whole field, and walked back down.  It goes along to where the tubs used to be, and waits a bit, and comes back.  A Lillipup that was sent to fetch it home, and has slept in front of its
stall two nights running.  A Spinarak in number three.  A Hoothoot on the harness.
Small places: the harness room, with seven pegs and six collars; the trough; the cobbles, worn down the middle.
Somebody's bringing the straw.  0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Mule Way"
MOVED = {(22, 9): (12, 7), (6, 10): (4, 21), (19, 12): (21, 7)}                  # the best ball in with the Spinarak; the candy at the back of the harness room; the magnet in number six, where somebody threw a shoe
W, H = 30, 26; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
stable = M((4, 6), (26, 6), (26, 14), (24, 15), (4, 15))
harness = M((3, 18), (14, 18), (14, 21), (10, 21), (9, 22), (3, 22))
way = M((14, 14), (19, 14), (17, 17), (17, 23), (14, 23))
floor = stable | harness | way
d = C(); d.area('_', (4, 10), (26, 10), (26, 14), (24, 15), (18, 15), (17, 17), (17, 23), (14, 23), (14, 15), (4, 15))
SALT = [[P1('salt0'), P1('salt1')], [P1('salt2'), P1('salt0')]]
h = Dyed(W, H, 57, rock('bone'), "0-25| 4", d.text(), {}, roads=[('street', 'slate')], steps='bone', shade='e', hedge='dry', ground=SALT, ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((19, 15), (23, 15), (23, 18), (19, 18)); S2 = M((18, 18), (21, 18), (21, 21), (18, 21))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the partitions, and a post at the end of each
for x in (7, 10, 13, 16, 19, 22): T(RAIL['w'], (x, 6), (x, 7)); P(('cv_post', x, 8))
# ---- a manger and a lamp to each of them
T('mn_grave_l', (5, 6), (8, 6), (11, 6), (14, 6), (17, 6), (20, 6), (23, 6)); P(*[('cv_walllamp_off', x, 5) for x in (6, 9, 12, 15, 18, 21)]); P(('cv_walllamp', 24, 5))
T('tg_straw', (23, 7), (24, 7), (25, 7), (23, 8), (24, 8), (25, 8), (24, 6), (25, 6), (24, 9)); T('tg_straw', (6, 7), (15, 7), (17, 8), (9, 6)); T('mn_web_r', (12, 6))
P(('pf_hayrick', 24, 11))
# ---- the trough, and the harness
T('mn_grave_l', (12, 14), (13, 14)); P(('hb_barrel2', 11, 13), ('cv_lamp_on', 19, 13))
P(*[('hb_rope', x, 17) for x in (4, 5, 6, 8, 9, 10)]); P(('fw_wood', 8, 21), ('hb_boxes', 3, 19)); T('wr_sacks', (6, 21)); T('cv_tools', (7, 21)); T('hb_keg', (11, 20))
L = h.life
L('MUDBRAY', 22, 10, 'walks', [(21, 12), (6, 12)], face='left', why="goes along to where the tubs used to be, waits a bit, and comes back")
L('LILLIPUP', 23, 10, 'sleeps', face='left', why='was sent to fetch it home.  Two nights ago')
L('SPINARAK', 11, 8, face='down', why='has number three.  Nobody has ever asked for the rent')
L('HOOTHOOT', 7, 18, face='down', why='roosts on the spare peg')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
