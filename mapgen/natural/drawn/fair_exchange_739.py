"""Fair Exchange (739): the mouth in the bank behind the umbrella man's, at Antumbra Threshold.
What it is: a well.  There's a city down in the lake, the other way up, and it's got the same well.  It's only got the one middle.
What's happened since: somebody let a bun down it on a rope, and when he pulled it up it was a pear.  It was quite a good pear.  So they tried it with other things.
The big thing: the well, as wide as a cottage, with a winch over it.  You get in the bucket.  You go down.  Something else comes up, and it's always very pleased with itself.
Who's here: on this side, with their bags packed, a Phantump, a Pumpkaboo and a Haunter.  On that side, a Trevenant, a Gourgeist and a Gengar.  A Dhelmise works the winch.  A Meowstic writes it down.  And there's a Spoink who's been
down nine times, and every time it comes back up a Spoink.
Nobody's asked where the other ones go.
0 all of it.
Where things are: all three of them came up.  The metal coat's what they got for a Honedge, and there's been a letter about it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Fair Exchange"
W, H = 30, 26; P1 = K.P1
MOVED = {(7, 8): (23, 8), (21, 9): (25, 13), (11, 6): (19, 6)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 11), (4, 8), (7, 7), (9, 4), (19, 4), (20, 3), (25, 3), (27, 6), (28, 9), (28, 14), (25, 16), (24, 18), (20, 20), (17, 20), (17, 23), (14, 23), (14, 20), (10, 20), (7, 18), (4, 18), (2, 15))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (9, 6), (21, 6), (22, 9), (22, 14), (20, 17), (17, 17), (17, 23), (14, 23), (14, 17), (10, 17), (8, 14), (8, 8), on='.')
h = Sketch(W, H, 57, rock('basalt'), "0-25| 0", d.text(), {}, roads=[('street', 'pale')], steps='basalt', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 14 + i, 22, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the well: its coping, its front, and the water in it
pool = RC.vauto('pf', 'Cave Pool', 0)
h.raws += [(z, x, y, (pool, 0, 0)[z]) for x in range(13, 18) for y in range(8, 11) for z in (0, 1, 2)]
col = lambda x: 0 if x == 12 else 2 if x == 18 else 1
for x in range(12, 19): h.bit('cr_water_c', col(x), 0, (x, 7)); h.bit('cr_water_a', col(x), 4, (x, 11)); h.bit('cr_water_a', col(x), 5, (x, 12))
for y in range(8, 11): h.bit('cr_water_c', 0, 2, (12, y)); h.bit('cr_water_c', 2, 2, (18, y))
P(('hb_crane', 11, 8))
h.raws += [(2, x, y, P1('cv_walllamp')) for x, y in ((15, 9), (17, 8), (17, 10))]                             # that's not us.  Those are their windows
# ---- this side: bags, and somewhere to wait
P(('pf_stonebench', 6, 13), ('pf_stonebench', 6, 15), ('pf_wlamp', 8, 15), ('pf_wlamp', 21, 15), ('mn_console', 9, 8)); T('mn_trunk', (5, 14), (8, 13)); T('mn_hatboxes', (5, 12)); T('mn_trunk_open', (4, 15))
# ---- that side: what came up for what went down
P(('hb_barrel2', 25, 5), ('hb_fish', 23, 4), ('mn_statue', 21, 4), ('mn_palm', 26, 6), ('hb_boxes', 25, 10), ('lm_plant', 23, 6)); T('mn_orchid', (22, 5)); T('cs_shell0', (25, 8)); T('hb_buoy', (26, 9)); T('mn_dt_plate', (21, 8))
# ---- and the rest of the hole
P(('L_stal', 4, 9), ('L_stal', 11, 4), ('x_boulder_basalt', 24, 16)); T('tg_violet', (3, 11), (3, 12), (4, 11), (2, 12), (5, 16), (5, 17), (6, 17), (4, 17), (27, 12), (27, 13), (26, 14)); T('L_rubble0', (7, 9), (12, 18), (23, 12)); T('L_rubble1', (9, 5), (19, 18), (17, 5)); T('L_rock0', (11, 18), (8, 7))
L('DHELMISE', 10, 11, face='right', why="works the winch.  Was a ship's anchor, so it's used to going up and down and not being told why")
L('SPOINK', 13, 14, face='up', why="ten.  This'll be the one")
L('PHANTUMP', 9, 13, face='right', why="next.  Has said goodbye to everybody twice"); L('PUMPKABOO', 7, 13, 'flies', [(7, 13)], face='right', why="after that.  Wants to come back tall"); L('HAUNTER', 6, 15, 'flies', [(6, 15)], face='right', why="says it's only here to see somebody off")
L('TREVENANT', 21, 10, face='left', why="went down on Tuesday.  Or somebody did"); L('GOURGEIST', 20, 13, face='left', why="can't stop looking at its own hands"); L('GENGAR', 22, 13, face='left', why="keeps telling them it's just the same.  It's got a funny way of saying it")
L('MEOWSTIC', 10, 9, face='down', why="writes it down.  One in, one out.  It's never once been wrong, and that's what worries it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
