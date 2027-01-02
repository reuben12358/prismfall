"""The Hallow Strait Seabed (901).

One sentence: there are three ships at anchor up there, and four anchors down here.
The big thing: the light.  It comes down in three places, exactly where the water is black from above (900), and those are the squares you can go up from.  Everything green grows in it.  Between the three it's dusk, and whoever lives there carries a lamp.
Three chains come down out of the dark, each under its own ship, and go into the weed.  The fourth anchor has no chain on it at all, and it's the oldest thing on the floor but one.
The one that's older: the sanctuary in the north, cut into the foot of the shrine rock when this was dry land.  It's the cellar of the shrine up top, and it has the same sun on its floor.
Heights: 0 the floor, 1 the sanctuary's dais.  The rock stands three lines high at the back of a room, two at the sides, and one at the front."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.themes import patch
P1 = K.P1; W, H = 50, 50
d = Canvas(W, H, 'X'); A = d.area; P = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the floor: the west hole, the middle, the east one under the two big ships, and the way up to the sanctuary
A('.', (6, 20), (8, 17), (13, 17), (16, 19), (17, 22), (19, 23), (19, 29), (13, 30), (9, 28), (6, 25))
A('.', (18, 26), (22, 24), (31, 24), (33, 25), (33, 31), (34, 36), (32, 41), (27, 43), (23, 42), (19, 39), (18, 33))
A('.', (33, 24), (35, 19), (37, 14), (42, 12), (46, 15), (47, 21), (46, 28), (43, 33), (38, 34), (35, 32), (33, 31))
A('.', (19, 7), (31, 7), (32, 10), (31, 16), (29, 18), (29, 24), (22, 24), (22, 18), (19, 15), (18, 10))
A('X', (42, 22), (48, 21), (48, 24), (43, 24))                                   # a rib of the rock, between Latios's end and what the ship drops
DAIS = A('=', (21, 7), (30, 7), (30, 15), (21, 15), on='.')
# ---- the light: every square of it is under black water in 900, row by row
LIGHT = '''19| 10-12
20| 8-14
21| 8-14
22| 11-15
23| 11-15
24| 9-14
25| 9-14 34-38
26| 10-13 34-38
27| 11-13 34-39
28| 21-25 34-39
29| 20-30 34-39
30| 20-31 34-38
31| 20-32
32| 20-32
33| 20-32
34| 20-31
35| 20-31
36| 20-31
37| 21-29
38| 21-28
39| 22-25'''
light = np.zeros((H, W), bool)
for ln in LIGHT.split('\n'):
    y, runs = ln.split('|')
    for r in runs.split(): a, b = r.split('-'); light[int(y), int(a):int(b) + 1] = True
assert (d.g[light] == '.').all(); d.g[light] = '_'
# ---- weed, where the light is
A('"', (8, 24), (11, 23), (14, 25), (13, 28), (10, 27), on='_'); A('"', (20, 31), (23, 30), (24, 34), (22, 38), (20, 36), on='_'); A('"', (26, 35), (30, 34), (31, 37), (28, 39), (25, 38), on='_'); A('"', (36, 27), (39, 26), (40, 30), (37, 31), on='_')
COVER = d.text()
h = Sketch(W, H, 57, rock('grey'), "0-49| 0", COVER, {}, roads=[patch('cs_wet_'), ('street', 'pale')], steps='grey', shade='n', tall=K.SH_TALL, ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]])
# ---- the rock: you see the whole of it at the back of a room and only the lip of it in front; past that, the dark
g = d.g != 'X'; lv = np.where(DAIS, 1, 0)
far, near = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard', return_indices=True); far = far[1:-1, 1:-1]; ny, nx = (np.clip(near[k][1:-1, 1:-1] - 1, 0, m) for k, m in ((0, H - 1), (1, W - 1)))
Y, X = np.mgrid[0:H, 0:W]; cap = np.where(ny > Y, 3, np.where(ny < Y, 1, 2))
h.ht = np.where(g, lv, lv[ny, nx] + np.minimum(far, cap)); h.settle(); h.rocky |= ~g; h.ridges = True
lit = g | (far <= cap); gloom = ND.distance_transform_cdt(np.pad(~lit, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
for y, x in np.argwhere(~lit): h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, int(gloom[y, x])), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))), (1, int(x), int(y), 0)]
h.flight(23, 14, 5, 1, 'grey')
# ---- the sanctuary: the cellar of the shrine in 900, with the same sun and the same two wings
for n, x, y in (('lm_sun', 23, 9), ('lm_cradle_plate', 25, 8), ('lm_statue', 21, 7), ('lm_statue', 28, 7), ('nr_col', 22, 16), ('nr_col', 28, 16), ('nr_colfall', 19, 13), ('cv_xblue2', 20, 9), ('cv_xsea2', 30, 9), ('cv_xsea', 31, 12),
                # the anchor nobody came back for, and what's grown on it since
                ('pf_anchor', 8, 20), ('cv_xsea2', 7, 21), ('cv_xsea', 7, 23), ('cv_xblue', 6, 22), ('cv_xsea', 14, 19), ('hb_boat2', 10, 17),
                # Latios's end
                ('pf_shrine', 40, 13), ('cv_xsea2', 38, 14), ('cv_xblue2', 43, 14), ('cv_xsea2', 37, 17), ('cv_xblue2', 44, 17), ('nr_col', 36, 20),
                # under the ship where everybody eats
                ('hb_tables', 40, 25), ('hb_cask', 44, 25), ('hb_keg', 45, 27),
                # the light itself
                ('cv_shaft', 28, 29), ('cv_shaft', 11, 21), ('cv_shaft', 36, 26), ('pf_glow', 29, 33)): h.put(n, x, y)
for n, x, y in (('mn_dt_plate', 43, 26), ('mn_dt_plate', 45, 24), ('mn_shards', 44, 28), ('mn_shards', 42, 27),
                ('cs_shell0', 20, 27), ('cs_shell1', 31, 26), ('cs_shell0', 16, 25), ('cs_shell1', 35, 22), ('cs_shell0', 24, 21), ('nt_rocks_s0', 20, 14), ('nt_rocks_s1', 30, 15), ('nt_rocks_s2', 19, 12), ('nt_rocks_s1', 15, 29), ('nt_rocks_s0', 26, 41), ('nt_rocks_s2', 38, 32), ('nt_rocks_s0', 46, 19)): h.tile(n, (x, y))
# ---- under the garden ship: the first oak, that didn't take, and went over the side pot and all
h.trees('nt_deadtree', (40, 30))
# ---- the three chains: one under each ship
for x, y0, y1 in ((45, 16, 19), (44, 26, 29), (30, 37, 40)): h.tile('cv_chain', *[(x, y) for y in range(y0, y1 + 1)])
# ---- who lives here.  Nobody stands in the light: that's where people land
L = h.life
L('DHELMISE', 8, 24, face='up', why='has had an anchor to look after since AF 290, and it is not its own')
L('LUMINEON', 12, 20, 'flies', [(14, 26), (10, 25)], why='up and down the light'); L('FINNEON', 13, 21, 'flies', [(15, 27), (11, 26)], why='behind it'); L('FINNEON', 14, 22, 'flies', [(16, 28), (12, 27)], why='behind that')
L('GOREBYSS', 22, 30, 'flies', [(31, 35), (23, 38)], why='comes into the light to be looked at'); L('HUNTAIL', 19, 28, face='right', why='stays where it is dark, and looks')
L('CLAMPERL', 21, 27, face='down', why='at the edge of the light, and has not decided'); L('CLAMPERL', 23, 27, face='down', why='has not decided either'); L('CLAMPERL', 26, 27, face='down', why='is leaning one way')
L('LANTURN', 17, 26, 'grazes', why='the only lamp on the way through'); L('OCTILLERY', 43, 25, face='left', why='moved into the cask the week it came down'); L('BRUXISH', 41, 27, face='up', why='sets the table every day, with what there is')
L('CURSOLA', 39, 31, face='right', why='stands by the dead oak: it thinks it has found another one'); L('MAREANIE', 44, 19, face='right', why='has decided the chain is coral'); L('SHELLDER', 29, 40, face='right', why='holds on to the chain as if it were going somewhere')
L('RELICANTH', 31, 8, 'sleeps', why='was here when the place was cut'); L('FRILLISH', 20, 17, 'flies', [(30, 17)], why='to and fro before the steps, as somebody must have asked it to'); L('FRILLISH', 30, 19, 'flies', [(21, 19)], why='the other way')
L('QWILFISH', 13, 18, 'bolts', why='lives under the boat, blows itself up and goes'); L('VELUZA', 36, 23, 'walks', [(35, 21)], why='waits under the big ship for whatever comes over the side')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
