"""Big Sister (614): the hole by the iron seam, at the bottom of the Static Tunnels.
What it is: the last yard of tunnel the company ever dug, and the thing that dug it.  It got this far and the money stopped.  They took the men out and left her, because there wasn't a way to turn her round.
The big thing: her face.  She's stuck out of the end wall, as wide as the tunnel, because the tunnel's as wide as she is.
What's happened since: an Orthworm came through the side, and stopped.  It's the biggest Orthworm she's ever seen, and it's asleep.  She's brought it something every day since.
Who's here: her, lying in front of it; a Golett, who used to drive, and still comes to work; two Pawmi, one daring the other to touch it; and a Bronzor, that's never met anybody else who was round.
0 all of it.
Where things are: all three are presents, laid out in front of it in order of how much she thought of them.  The best one's gone furthest in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Big Sister"
W, H = 30, 30; P1 = K.P1
MOVED = {(20, 7): (16, 12), (10, 12): (13, 11), (17, 10): (15, 10)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
bore = A((11, 9), (20, 9), (20, 24), (11, 24)) | A((14, 24), (17, 24), (17, 27), (14, 27))
worm = S(4, (4, 8), (6, 9), (8, 12), (12, 14)) | A((2, 7), (6, 6), (7, 10), (3, 11)) | S(4, (20, 17), (23, 17.6), (25, 20), (25, 23)) | A((22, 20), (27, 21), (27, 25), (22, 25))
d.g[bore | worm] = '.'; d.area('_', (12, 9), (19, 9), (19, 11), (17, 13), (17, 27), (14, 27), (14, 13), (12, 12), on='.')
floor = d.g != '#'
h = Dyed(W, H, 57, rock('brown'), "0-29| 0", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.raws += [(1, 14 + i, 26, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 27, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
# ---- her face: the wheel that did the cutting, and the shield round it
G7 = P1('lm_grate'); SUN = K.STAMPS['lm_sun']['layers']
for x, y in [(x, y) for x in range(12, 19) for y in (3, 9)] + [(x, y) for x in (12, 18) for y in range(4, 9)]: h.raws += [(0, x, y, P1('E_f0')), (1, x, y, G7), (2, x, y, 505)]
for j in range(5):
    for i in range(5): h.raws += [(1, 13 + i, 4 + j, next(int(SUN[z][j][i]) for z in (2, 1, 0) if SUN[z][j][i])), (2, 13 + i, 4 + j, 505)]
P(('lm_gen', 10, 8), ('lm_gen', 19, 8), ('cv_frame', 14, 21), ('cv_frame', 14, 16)); T('lm_gearbox', (11, 7), (19, 7))
# ---- the line that took the spoil out, and the last tub
T('cv_rail_v', *[(15, y) for y in range(13, 26)]); T('cv_rail_end', (15, 12)); T('cv_cart', (15, 19)); T('cv_lever_r', (19, 11)); T('lm_cables', (19, 10))
# ---- what she broke through last, and nobody cleared
G = rock('brown')
for a, b in ((11, 21), (18, 19)):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][0], (13, 22), (18, 21), (12, 19)); T(G['heap'][1], (11, 20), (19, 22), (23, 24)); T('E_rubble0', (13, 20), (17, 22), (6, 9), (24, 19)); T('E_rubble1', (18, 18), (12, 16), (4, 9), (22, 18)); P(('E_stal', 4, 6), ('E_stal', 26, 22))
# ---- presents
T('cr_grey_c', (12, 11), (17, 14)); T('cr_orange_c', (17, 11)); T('lm_junk2', (13, 13), (17, 13)); T('E_rock0', (12, 12)); T('cr_clear_c', (11, 12)); T('hb_rope', (18, 13)); T('cv_tools', (11, 14)); T('nt_stone_gl2', (14, 13))
# ---- where she sleeps, when she does go home
T('nt_rocks_s1', (3, 9), (5, 7)); T('E_rock1', (6, 11), (23, 21)); P(('x_boulder_rust', 24, 20),)
L('ORTHWORM', 15, 14, face='up', turns=False, why="has never met another one her size.  Brings it something every day.  It hasn't woken up yet, but she's sure it's been breathing")
L('GOLETT', 18, 15, face='up', why="the driver.  He comes to work every morning, stands where he can see the lever, and goes home at night")
L('PAWMI', 12, 17, face='up', why="has been dared to touch it"); L('PAWMI', 13, 17, face='up', why="did the daring, from back here")
L('BRONZOR', 17, 10, 'flies', [(17, 9)], face='up', why="has never met anybody else who was round")
L('ORTHWORM', 24, 23, 'sleeps', face='left', why="her brother.  He's told her.  She won't hear it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
