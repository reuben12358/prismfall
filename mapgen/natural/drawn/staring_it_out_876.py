"""Staring It Out (876): the mouth in the south wall of the last groove, in the Wyrmscar Rift, near the hot end.
What it is: somebody cut a dragon out of the rock in here, before there was a wall at Wyrmrest or anybody to live behind it.  It's sitting down, and it's looking straight in front of it.
What's happened since: a Druddigon came in one day to get warm.  It looked up, and there was somebody staring at it.
The big thing: the two of them.  It's been eighty years.  Neither of them's looked away.
Who's here: the Druddigon.  It thinks the other one's starting to go.  Two sides: a Garchomp, a Hakamo-o, a Noivern and a very small Axew for the Druddigon; for the statue there's only a Duraludon, who's been right about everything so far.
A Turtonator holding the money.  A Gible who brings him his dinner and has to put it where he can reach it without looking.
0 the ring, 1 behind the statue.
Where things are: the candy's his dinner; the PP Up's in the money; the seed's in the statue's lap, where a bird left it, and if it ever comes up that's going to be a great day for somebody."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Staring It Out"
W, H = 30, 34; P1 = K.P1
MOVED = {(22, 6): (12, 16), (5, 17): (23, 21), (24, 21): (15, 10)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 12), (5, 10), (5, 7), (8, 5), (21, 5), (23, 7), (26, 8), (27, 11), (27, 18), (25, 21), (21, 24), (17, 26), (17, 31), (14, 31), (14, 26), (9, 25), (7, 23), (3, 21), (2, 17))
d.g[room] = '.'; floor = d.g == '.'
d.area('~', (22, 8), (27, 8), (27, 15), (25, 16), (23, 14), (22, 12), on='.'); d.area('~', (2, 17), (5, 17), (6, 19), (5, 21), (3, 21), on='.')
d.area('_', (10, 13), (19, 13), (21, 15), (21, 18), (18, 21), (17, 23), (17, 29), (14, 29), (14, 23), (11, 21), (8, 18), (8, 15), on='.')                          # where everybody's stood to watch
G4 = [[P1('E_f1'), P1('E_f0')], [P1('E_f3'), P1('E_f2')]]
h = Dyed(W, H, 61, rock('rust'), "0-33| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='basalt', shade='e', hedge='night', ground=G4, ease=False)
low = np.zeros((H, W), int); low[A((8, 0), (21, 0), (21, 11), (19, 12), (10, 12), (8, 11))] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor; h.wet &= (h.c == '~') & (h.ht == 0)
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.flight(13, 11, 4, 1, 'basalt')
h.raws += [(1, 14 + i, 30, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- it, and what they stood either side of it
P(('dragon_rust', 12, 5), ('pillar_black', 8, 2), ('pillar_black', 18, 2), ('fw_brazier', 11, 9), ('fw_brazier', 17, 9))
L('DRUDDIGON', 14, 14, face='up', turns=False, why="eighty years in the spring.  It thinks the other one's starting to go")
# ---- his dinners
T('mn_dt_plate', (13, 16), (16, 16), (16, 17)); T('hb_keg', (12, 15))
# ---- the money
T('nt_stone_gl', (21, 19), (22, 20), (20, 21)); T('nt_stone_gl2', (22, 19), (21, 21)); T('wr_sacks', (22, 21), (23, 20))
# ---- seats; and the heat
P(('nt_boulder', 6, 14), ('nt_boulder', 5, 22), ('nt_boulder', 24, 17), ('E_stal', 6, 8), ('E_stal', 23, 6), ('E_stal', 11, 24), ('E_stal', 26, 19)); T('E_rock0', (8, 20), (9, 22), (5, 11), (20, 24)); T('E_rock1', (7, 20), (22, 16), (20, 13)); T('E_rubble0', (6, 12), (21, 14), (12, 25), (10, 11), (25, 20)); T('E_rubble1', (7, 9), (19, 23), (17, 27), (22, 7), (8, 24)); T('nt_rocks_s0', (7, 17), (21, 17)); T('nt_rocks_s1', (9, 14),)
cr('red', ('e', 21, 9), ('t', 26, 8), ('c', 21, 11), ('e', 25, 17), ('c', 24, 16), ('c', 2, 15), ('e', 6, 17), ('c', 6, 21), ('t', 4, 13), ('c', 5, 9), ('c', 22, 23))
L('GARCHOMP', 9, 17, face='right', turns=False, why="backs the Druddigon.  Always has.  Is down eleven"); L('HAKAMOO', 9, 19, face='right', turns=False, why="backs the Druddigon.  Is doing the noise, quietly"); L('NOIVERN', 8, 15, face='right', turns=False, why="backs the Druddigon.  Says it can hear the other one's heart going")
L('DURALUDON', 20, 15, face='left', turns=False, why="backs the statue.  Has been right about everything so far"); L('TURTONATOR', 20, 19, face='left', why="holds the money.  Won't say how much it's got to")
L('GIBLE', 14, 20, 'walks', [(14, 17), (11, 17), (11, 20)], face='up', why="brings him his dinner, and has to put it where he can reach without looking")
L('AXEW', 11, 15, face='right', turns=False, why="has been told if it's very good it can stay till somebody wins")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
