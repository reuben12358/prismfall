"""Off Ground (813): the mouth at the far east end of the gallery, at the bottom of the Darkglass Mine.
What it is: the floor's the same black glass as the gallery, and it's what's under it that's the trouble.  It's cracked right across, and it glows.  There are stones on it where the roof's come down.
What's happened since: the little ones play the floor's on fire.  If you touch it you're out.
The big thing: nobody in the room's touching the floor.  Everybody's up on something.
Who's here: a Deino on a rock, a Drilbur on some boxes, two Pawniard on a bench that's only got room for one, a Roggenrola in a tub, a Sableye on a barrel, all working out if they can reach the next thing.  A Golurk, on the smallest
stone in the room, who was asked if he'd like to play, and is taking it very seriously.  A Dugtrio who's out, and has had it explained.  A Carbink, who's never once touched a floor in its life, and they all say that's cheating.
0 the floor, 1 home.
Where things are: one's on home; one's been dropped on the floor, so now nobody can have it; one's at the back where the cracks are, and that's what you'd have to win to get.  (You can walk on it.  It's only hot.)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Off Ground"
W, H = 34, 30; P1 = K.P1
MOVED = {(25, 6): (6, 6), (15, 11): (20, 16), (23, 10): (29, 11)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 7), (5, 5), (8, 4), (14, 4), (15, 6), (24, 6), (26, 8), (30, 8), (32, 11), (32, 16), (29, 17), (29, 20), (24, 22), (21, 23), (19, 24), (19, 27), (16, 27), (16, 23), (9, 22), (7, 20), (4, 20), (3, 17))
d.g[room] = '_'; floor = d.g == '_'
home = A((0, 0), (15, 0), (15, 8), (12, 10), (0, 10)); d.g[home & floor] = '.'
h = Sketch(W, H, 57, rock('basalt'), "0-29| 0", d.text(), {}, roads=[('patch', 'gd_floor_')], steps='basalt', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
low = home.astype(int)
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.flight(7, 9, 2, 1, 'basalt')
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 16 + i, 26, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- what's under it, showing: one long crack across, and where it's forked
T('gd_crack0', (3, 13), (5, 14), (9, 16), (11, 16), (13, 15), (15, 15), (17, 14), (19, 14), (21, 13), (23, 12), (25, 11), (27, 11), (29, 10), (16, 16), (17, 18), (19, 20), (8, 18))
T('gd_crack1', (4, 13), (6, 14), (10, 16), (12, 15), (14, 15), (16, 15), (18, 14), (20, 14), (22, 13), (24, 12), (26, 11), (28, 10), (30, 10), (17, 17), (18, 19), (20, 21), (8, 17), (9, 19))
# ---- what there is to stand on
P(('x_boulder_basalt', 7, 15), ('hb_boxes2', 12, 12), ('pf_logbench', 17, 11), ('x_boulder_slate', 26, 18), ('hb_barrel', 26, 12)); T('cv_cart', (23, 15)); T('L_rock0', (21, 18)); T('L_rock1', (12, 20))
# ---- home
P(('cv_lamp_on', 5, 5), ('hb_barrel2', 13, 5), ('pf_logbench', 9, 5)); T('mn_mat', (10, 7)) if 0 else P(('mn_mat', 9, 7)); T('hb_keg', (12, 6)); T('cv_tools', (4, 8))
# ---- and what came down off the roof
P(('L_stal', 31, 12), ('L_stal', 23, 6), ('L_stal', 4, 17), ('L_stal', 21, 21)); T('L_rubble0', (20, 8), (30, 18), (6, 19), (14, 8)); T('L_rubble1', (16, 21), (27, 16), (5, 11), (25, 8)); cr('grey', ('t', 29, 9), ('e', 17, 7), ('c', 31, 15), ('c', 5, 18), ('e', 23, 21), ('c', 10, 21), ('t', 3, 12))
up = lambda who, x, y, face, why: L(who, x, y, 'flies', [(x, y)], face=face, why=why)
up('DEINO', 8, 15, 'right', "can't see the next one, so it's going to have to trust them"); up('DRILBUR', 12, 12, 'right', "has been on these boxes for two goes and isn't getting off")
up('PAWNIARD', 17, 11, 'right', "was here first"); up('PAWNIARD', 18, 11, 'left', "was here second, and there isn't room for two")
up('ROGGENROLA', 23, 14, 'left', "it's got wheels.  It's just thought of that"); up('SABLEYE', 26, 12, 'down', "says it can touch the bench from here.  It can't")
L('GOLURK', 21, 18, 'flies', [(21, 18)], face='down', turns=False, why="was asked if he'd like to play.  He's not been out yet, and he doesn't intend to be")
L('DUGTRIO', 13, 19, face='up', why="is out.  It's been explained to it.  It's been out all its life"); L('CARBINK', 15, 13, 'flies', [(16, 13), (15, 14), (14, 13)], face='down', why="has never once touched a floor.  They all say it's cheating")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
