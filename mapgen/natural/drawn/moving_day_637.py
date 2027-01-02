"""Moving Day (637): the hole in the open sand by the Marrow Road.
What it is: a Dwebble cuts itself a stone out of the wall, with its mouth, and lives in it.  When it's too big for that one it cuts another.  Everything in here that's square was a house.
What's happened since: the big one's cut a new one.  It took it all winter.  That means the one it's in is going, and the next one down wants that; and so on.
The big thing: the line of them, and the stones, each one a size smaller than the one before, all the way from the back wall round to the door, and everybody standing next to the one he's having.
Who's here: a Crustle; four Dwebble; and a Klawf at the end, who's never had a stone, and has come to see if there's anything going.
0 all of it.
Where things are: in the holes in the wall where the stones came out.  You get used to looking in them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Moving Day"
W, H = 30, 26; P1 = K.P1
MOVED = {(21, 6): (26, 10), (5, 10): (3, 14), (8, 13): (15, 6)}
d = Canvas(W, H, '#'); box = lambda x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), '.')
box(5, 8, 24, 17); box(14, 18, 16, 22)
# ---- every one of these was somebody's house
box(6, 6, 7, 7); box(9, 4, 12, 7); box(15, 6, 16, 7); box(18, 6, 20, 7); box(3, 10, 4, 11); box(2, 14, 4, 16); box(25, 9, 27, 11); box(25, 14, 26, 15); box(7, 18, 9, 19); box(19, 18, 21, 19)
d.g[8, 22:25] = '#'; d.g[16:18, 23:25] = '#'; d.g[17, 5] = '#'; d.g[8, 5] = '#'
d.area('_', (4, 10), (11, 9), (16, 11), (23, 12), (23, 15), (16, 15), (10, 13.6), (4, 13.6), on='.')      # where they've been dragging things about since it got light
floor = d.g != '#'
h = Dyed(W, H, 57, rock('sand'), "0-25| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='sand', shade='e', hedge='dry', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 2)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 22, P1('st_sand%d' % i)) for i in range(3)] + [(z, x, 23, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life; G = rock('sand')
# ---- the stones, biggest first: the new one, and then whose each of them was yesterday
P(('dk_rock_big', 5, 9), ('dk_boulder', 10, 11), ('nt_boulder', 14, 12)); T('nt_stone_gl2', (18, 13)); T('nt_rocks_s1', (21, 13))
# ---- and everything they own, out on the floor
P(('hb_boxes', 8, 13), ('mn_mirror', 9, 8)); T('mn_trunk', (12, 15)); T('mn_hatboxes', (13, 10)); T('mn_globe', (16, 11)); T('mn_rocking', (17, 15)); T('hb_keg', (19, 11)); T('mn_umbrella', (20, 15)); T('mn_orchid', (22, 11)); P(('mn_mat', 7, 15),)
# ---- chips, in the hole the big one came out of.  That's a winter's work
T(G['heap'][0], (9, 5), (12, 7)); T(G['heap'][1], (11, 4)); T('S_rubble0', (10, 6), (11, 7), (27, 10), (8, 18)); T('S_rubble1', (12, 5), (9, 7), (4, 15), (20, 19)); T('S_rock1', (26, 14), (7, 7)); T('E_rubble1', (18, 7), (21, 17), (12, 16))
T('tg_straw', (3, 16), (2, 16), (2, 15), (20, 18), (21, 18), (21, 19), (27, 11), (26, 11)); P(('E_stal', 24, 15),)
L('CRUSTLE', 8, 11, face='left', turns=False, why="has the new one.  Is checking it all over before it lets go of the old one")
L('DWEBBLE', 12, 12, face='left', turns=False, why="next.  Has had its eye on that one since it was little"); L('DWEBBLE', 16, 13, face='left', turns=False, why="third, and its boxes have been packed since Sunday")
L('DWEBBLE', 19, 14, face='left', turns=False, why="fourth"); L('DWEBBLE', 22, 14, face='left', turns=False, why="last, and the smallest.  Whatever it gets is going to be a palace")
L('KLAWF', 18, 17, face='up', why="has never had a stone.  Has come to see if there's anything going")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
