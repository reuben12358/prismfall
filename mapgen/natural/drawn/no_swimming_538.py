"""No Swimming (538): the hole among the pans at the boiling-house, on the Grey Saltings.
What it is: the boiling-house leaks.  It's been leaking into this for years, and it's just the right side of too hot.  There's a notice up top about swimming in the pans, with a name on it.  This is where he goes instead.
The big thing: the pool, warm, and as blue as you like, and everybody in it.
Who's here: two Crabrawler off the ring, getting the stiffness out, and not talking about who won.  A Buneary doing lengths.  A Surskit who doesn't see what the fuss is about: it does this everywhere.  A Squawkabilly under the
sunshade.  There's no sun.  A Skwovet minding the towels, a copper each.
Small places: the beach, that somebody's brought down a bucket at a time; the bathing tent; the shallow one round the corner for the little ones; the plank.
What made it: hot brine, off the back wall.  0 all of it.
Art to ask for: steam off a pool, 2 by 2, in two or three shapes (the kit's steam has gone blank)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "No Swimming"
MOVED = {(23, 6): (26, 15), (5, 11): (10, 15), (23, 12): (11, 7)}                 # the best ball round the far side; the candy on a towel; the fang behind the tent, with somebody's clothes
W, H = 30, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
room = M((3, 9), (8, 9), (8, 6), (23, 6), (23, 8), (27, 8), (27, 19), (17, 21), (17, 27), (14, 27), (14, 22), (10, 21), (3, 21))
floor = room
d = C()
d.area('~', (14, 8), (23, 8), (25, 10), (25, 15), (23, 17), (17, 17), (14, 15), (12, 13), (12, 10)); d.g[3:10, 18:20] = '~'; d.g[18:20, 23:25] = '~'
d.area('_', (3, 13), (9, 12), (12, 14), (14, 16), (16, 18), (16, 21), (10, 21), (3, 21), on='.')
h = Dyed(W, H, 57, rock('chalk'), "0-29| 4", d.text(), {}, water=('auto', 'Salt Lake', 'pf'), roads=[('patch', 'cs_wet_')], steps='chalk', shade='e', hedge='dry', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((3, 5), (8, 5), (8, 9), (3, 9)) | M((17, 20), (24, 19), (23, 23), (17, 23)); S2 = M((4, 21), (11, 21), (11, 25), (6, 25))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces and not h.wet[y, x]: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
P(('wr_tent_b', 8, 7), ('hb_rugline', 4, 9), ('umbrella2', 4, 14), ('hb_plank', 9, 11)); T('hb_buoy', (12, 17), (16, 9), (23, 14)); T('hb_keg', (9, 19)); T('cs_shell0', (6, 19)); T('cs_shell1', (11, 19)); T('wr_sacks', (3, 19)); T('nt_rocks_s1', (26, 10), (17, 19)); T('cs_wrock0', (15, 12), (24, 12)); P(('hb_barrel2', 13, 18))
P(('mn_mat', 8, 15), ('mn_mat', 9, 17))
L = h.life
L('CRABRAWLER', 17, 14, 'swims', [(17, 15)], face='right', why='getting the stiffness out.  Lost'); L('CRABRAWLER', 20, 14, 'swims', [(20, 15)], face='left', why="getting the stiffness out.  Won.  Hasn't mentioned it")
L('BUNEARY', 14, 11, 'swims', [(23, 11)], face='right', why='doing lengths')
L('SURSKIT', 21, 9, 'swims', [(17, 9)], face='left', why="doesn't see what the fuss is about.  It does this everywhere")
L('SQUAWKABILLY', 8, 18, face='right', why="by the sunshade.  There isn't any sun")
L('SKWOVET', 7, 11, face='right', why='minds the towels.  A copper each')
L('FIDOUGH', 22, 19, face='right', why="has one paw in the shallow one and isn't sure")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
