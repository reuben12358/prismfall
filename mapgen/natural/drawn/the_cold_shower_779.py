"""The Cold Shower (779): the hole in the white face above the tarn, on top of the Jawbone Ridge.
What it is: the tarn leaks.  It's snow water, and it comes through the roof of this in three places: a dribble, a good wash, and a fall you can't hear yourself under.
What made it: that, with time.
What's happened since: it's how you get to be a Kommo-o.  You start at the left.  You stand under it in the mornings, and you don't say anything, and when it's stopped hurting you move along one.
The big thing: three falls in a row, each bigger than the last, and the same Pokemon under all three, each bigger than the last.
Who's here: him, under the big one, with his eyes shut.  A Hakamo-o under the middle one who's nearly stopped minding.  A Jangmo-o under the little one whose teeth you can hear from the door.  Another Jangmo-o at the fire, in a
towel, who'll start tomorrow.  A Hippowdon who's only here to wash, and doesn't see what all the fuss is about.
0 all of it.
Where things are: the candy's behind the big fall's pool, where you've got to go round and get wet; the ether's by the fire; the stone's what the middle fall's been polishing."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Cold Shower"
W, H = 30, 34; P1 = K.P1
MOVED = {(21, 6): (27, 11), (23, 10): (8, 20), (20, 13): (14, 14), (21, 17): (20, 13)}
WAIVE = {(21, 16)}                                                                               # where he used to hop back to; the square above his new place is open
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 12), (17, 12), (17, 9), (28, 9), (28, 20), (25, 23), (20, 24), (17, 26), (17, 31), (14, 31), (14, 26), (10, 25), (4, 23), (3, 20), (2, 17))
d.g[room] = '.'
d.area('_', (10, 16), (15, 16), (19, 15), (23, 16), (23, 19), (17, 21), (17, 25), (14, 25), (14, 21), (9, 20), on='.')
# ---- the falls, and what each one's dug for itself
FALLS = ((4, 5, 12), (9, 11, 12), (19, 23, 9))
d.area('~', (3, 12), (7, 12), (7, 14), (3, 14)); d.area('~', (8, 12), (14, 12), (14, 14), (13, 15), (9, 15), (8, 14)); d.area('~', (18, 9), (25, 9), (26, 10.6), (26, 15), (23, 16), (22.6, 14), (18, 14), (17, 13), (17, 11))
d.g[11:14, 20:22] = '.'
for x0, x1, y0 in FALLS: d.g[0:y0 + 1, x0:x1 + 1] = '~'
floor = room
h = Sketch(W, H, 57, rock('bone'), "0-33| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='bone', shade='e', hedge='char', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 5); n[14:] = 3; n[23:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n))
for x0, x1, y0 in FALLS:
    for k in range(1, y0 + 1): h.ht[y0 - k, x0:x1 + 1] = min(k, 5)
h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 30, P1('st_bone%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the fire, the towel, and where you put your things
P(('fw_brazier', 7, 17), ('pf_logbench', 4, 20), ('hb_rugline', 10, 21), ('hb_barrel2', 9, 20), ('fw_wood', 7, 18)); T('wr_sacks', (6, 21)); T('mn_trunk', (5, 22))
# ---- what the water's moved
P(('sk_boulder', 25, 18), ('x_boulder_salt', 14, 11), ('sk_pebbles', 16, 14), ('x_dead_bone', 21, 20), ('ck_pebbles', 27, 15)); T('nt_rocks_s0', (18, 15), (14, 16)); T('nt_rocks_s1', (24, 18), (8, 16), (27, 21)); T('nt_rocks_s2', (15, 16), (19, 23)); T('tg_straw', (2, 16), (2, 17), (3, 17), (3, 18), (3, 19), (26, 20), (27, 20), (26, 21), (25, 21), (25, 22), (24, 22)); T('S_rubble0', (11, 17), (18, 18)); T('S_rubble1', (20, 16), (13, 23), (15, 28))
L('HAKAMOO', 10, 12, 'flies', [(10, 12)], face='down', turns=False, why="the middle one.  Two winters.  It's nearly stopped minding")
L('JANGMOO', 5, 12, 'flies', [(5, 12)], face='down', turns=False, why="the little one.  Its first morning.  You can hear its teeth from the door")
L('JANGMOO', 5, 17, face='right', why="at the fire, in a towel.  It's starting tomorrow.  It was starting yesterday, too")
L('HIPPOWDON', 24, 13, 'swims', [(24, 11)], face='down', why="only came for a wash, and doesn't see what the fuss is about")
L('LYCANROC', 10, 18, face='right', why="came in for a drink a while ago, and hasn't liked to walk past in front of them")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
