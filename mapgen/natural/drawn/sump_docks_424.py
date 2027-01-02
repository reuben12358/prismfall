"""Underveil, the Sump Docks (424).
1. What it is: a harbour, the morning after the water left.  It dropped twenty feet in a night; the piers are standing on their legs, the boats are lying down, and everything anybody ever let go of here is out in
   the open, on top of what was there first.
2. The one big thing: the edge the water's gone back to, slanting across the harbour from under the middle pier to the right-hand wall.  The harbour wall's green up to where it was the day before.
3. Who lives here: who got left behind, who came to look, and who hasn't noticed.
4. Small places: Aurelia's street, with the docks built over the end of it, and the brass sun in its square that somebody has got down on their knees and cleaned; the Wailmer, and the bucket line; the crates that
   were sunk under the pier so as not to be found; the Slowpoke still fishing off the dry end; the barge, which had the sense to be anchored out.
5. What it's built of: what a harbour's built of anywhere.  Boards, tar and a chimney: the net loft, the fishmonger with his sign, the eating house that's open when the boats are in, and the captain's narrow house
   with blue tiles he brought home himself.  Behind the loft, the company's black boxes come to the edge and stop, because nobody from the tiers wants to live with the smell.
6. Its own building: none of them.  It's the street in the mud.
Heights: 8 the loft, 4 the quay, 0 the bottom of the harbour.  Weed on everything under 4."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 36
class Shut(Dyed):
    """the same, and the doors nobody answers are drawn and shut (Lit in sketch.py does this too)"""
    def brush(self, L, ts):
        super().brush(L, ts)
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
R((21, -1), (27, -1), (27, 4), (34, 4), (42, 5), (43, 9), (41, 14), (6, 14), (5, 9), (6, 5), (16, 5), (21, 4))
R((5, 13), (42, 13), (44, 17), (44, 24), (3, 24), (4, 17)); R((2, 22), (45, 22), (49, 25), (49, 37), (-1, 37), (-1, 30), (1, 25))
# ---- the water, as far as it's gone
d.area('~', (49, 26), (49, 37), (15, 37), (17, 34), (20, 32), (22, 30), (29, 30), (31, 27), (33, 24), (36, 23), (41, 24), (45, 24), (47, 25), (49, 27))
# ---- the streets: down from the city, along the loft, down again, along the quay
r = lambda ch, w, *p: d.run(ch, w, *p, on='.')
r('_', 4, (24, -2), (24, 5), (26, 7), (30, 8), (30, 15)); r('_', 3, (24, 7.5), (12, 8.5), (8, 8.5)); r('_', 3, (30, 7.5), (39, 8)); r('_', 3, (11.5, 8), (11.5, 15)); r('_', 3, (7, 17.5), (20, 17.5), (32, 17.5), (41, 18)); r('_', 4, (24, 17), (24, 20)); r('_', 4, (11, 17), (11, 20)); r('_', 4, (36, 18), (36, 20))
# ---- and Aurelia's own
r('=', 4, (-2, 34), (4, 31), (10, 30), (15, 27), (17, 23)); d.area('=', (1, 28), (8, 27), (9, 33), (6, 35), (1, 35), (-1, 33), on='.')
for x, y, x1, y1 in ((3, 27, 4, 27), (7, 30, 8, 32), (1, 34, 2, 35), (5, 33, 6, 35), (10, 32, 12, 32), (14, 28, 15, 29), (16, 25, 17, 25), (12, 28, 13, 29), (0, 31, 0, 33)): d.g[y:y1 + 1, x:x1 + 1] = np.where(d.g[y:y1 + 1, x:x1 + 1] == '=', '.', d.g[y:y1 + 1, x:x1 + 1])          # where the mud's kept it
d.g[29:34, 2:7] = '.'                                                                                   # the square, where the sun is
r('_', 2, (15.5, 16), (15.5, 17)); r('_', 2, (21.5, 16), (21.5, 17)); r('_', 2, (35.5, 16), (35.5, 17))
G = lambda k, *p: d.area(k, *p, on='.')
G('w', (-1, 25), (3, 24), (6, 25), (6, 27), (1, 28)); G('w', (18, 24), (21, 24), (21, 28), (19, 29), (18, 27)); G('w', (28, 24), (33, 24), (31, 26), (28, 28)); G('w', (7, 33), (12, 33), (14, 36), (8, 37))
G('v', (39, 5), (42, 5), (43, 8), (41, 8)); G('a', (5, 9), (8, 10), (8, 13), (5, 13)); G('v', (14, 10), (20, 10), (19, 12), (14, 12)); G('a', (41, 14), (44, 17), (44, 19), (42, 20), (41, 17)); G('v', (4, 14), (6, 14), (6, 19), (4, 19))
COVER = d.text()
KEY = dict(v='tg_violet', a='tg_ash', w=['nt_fern1'])
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Shut(W, H, 60, rock('night'), "0-35| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk'), ('street', 'pale')], steps='night', shade='n', hedge='night', ground=G4)
for i in range(4): edge(h, 8 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 11, 0), (9, 10, 0), (22, 9, 0), (35, 10, 0), (41, 11, 1))])
for i in range(4): edge(h, 4 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 19, 0), (14, 20, 0), (28, 20, 0), (40, 19, 1))])
g = h.c != '#'; far = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht += np.minimum(far, 4); h.rocky |= ~g; h.settle(); h.ridges = True; h.wild[:] = False; Y, X = np.mgrid[0:H, 0:W]
sea = Canvas(W, H, '.').area('#', (-1, 17), (3, 19), (45, 19), (49, 17), (49, 37), (-1, 37)); h.dyed = [(sea & (h.ht < 4), 'moss')]
P1 = K.P1; h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (far[y, x] - 1) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(far > 4)]
mud = g & (h.ht == 0) & (h.c != '~') & (Y > 20) & ~h.roads[1][1]; mud[29:34, 2:7] = False; s = shapes(mud | ~g); h.raws += [(1, int(x), int(y), P1('cs_wet_%02d' % s[y, x])) for y, x in np.argwhere(mud)] + [(2, int(x), int(y), P1('nt_fern1')) for y, x in np.argwhere(mud & (h.c == 'w'))]       # mud, and the weed lying down on it
def pier(x0, y0, x1, y1, legs, dry=True):
    """boards on legs: rails down both sides, because it's a long way down now"""
    h.planks(x0, y0, x1, y1, 'pier'); h.raws[:] = [q for q in h.raws if not (x0 <= q[1] <= x1 and y0 <= q[2] <= y1)]
    for y in range(21, y1): h.raws += [(2, x0, y, RAIL['w']), (2, x1, y, RAIL['e'])]
    for x in range(x0, x1 + 1): h.raws += [(2, x, y1, RAIL['sw' if x == x0 else 'se' if x == x1 else 's'])] + [(2, x, y1 + 1 + j, P1('pr_leg%d' % (0 if x == x0 else 2 if x == x1 else 1))) for j in range(legs)]
pier(9, 19, 13, 28, 3); pier(21, 20, 27, 29, 0); pier(34, 20, 38, 28, 1)
h.flight(28, 9, 4, 4, 'night'); h.flight(10, 10, 3, 4, 'night'); h.flight(3, 19, 3, 5, 'moss')
# ================ the loft
h.house('gl_flat1', 37, 6); h.put('ap_brickv', 16, 0); h.put('hg113', 10, 0)
for n, x, y in (('pf_anchor', 8, 3), ('hb_boxes', 18, 5), ('hb_crates4', 14, 5), ('pf_p_net', 30, 4), ('pf_p_net', 32, 4), ('hb_rope', 34, 6), ('hb_barrel2', 34, 4), ('pf_lantern', 21, 3), ('pf_lantern', 27, 3), ('pf_lantern', 27, 7), ('pf_lantern', 9, 8), ('wr_sacks', 17, 6)): h.put(n, x, y)
# ================ the quay, with its back to the loft
for n, x, y in (('ap_row', 15, 15), ('gl_fish', 21, 15), ('ap_diner', 36, 15)): h.house(n, x, y)
for n, x, y in (('pf_signpost', 20, 16), ('hb_tubs', 24, 12), ('hb_barrel2', 26, 14), ('hb_crane', 41, 13), ('pf_lantern', 13, 13), ('pf_lantern', 32, 13), ('pf_lantern', 9, 13), ('hb_boxes', 7, 14), ('hb_keg', 6, 16), ('hb_posts3', 15, 18), ('hb_posts3', 30, 18), ('hb_buoy2', 18, 18), ('hb_bollard1', 29, 19), ('hb_bollard0', 17, 19), ('cv_ladder', 17, 20), ('cv_ladder', 31, 20),
                ('hb_keg', 23, 21), ('hb_keg', 25, 21), ('hb_boxes', 25, 23), ('hb_keg', 23, 23), ('pf_lantern', 26, 20), ('hb_barrel2', 22, 22),          # the ring of crates where the captains meet, and the lantern
                 ('hb_keg', 35, 26), ('hb_fish', 37, 24), ('hb_barrel2', 37, 21), ('hb_bollard1', 12, 26)): h.put(n, x, y)
# ================ the barge, which was anchored out
h.planks(22, 31, 30, 34)
for n, x, y in (('hb_wheelhouse', 22, 31), ('cv_pump', 26, 31), ('hb_barrel2', 29, 31), ('hb_crates4', 26, 33), ('hb_bollard1', 30, 33), ('hb_boat4', 33, 32), ('hb_boat1', 39, 26)): h.put(n, x, y)
# ================ the bottom: whose boats these are
for n, x, y in (('hb_boat2', 14, 25), ('hb_boat3', 5, 25), ('hb_bollard0', 14, 24),
                ('hb_crates4', 17, 24), ('hb_boxes', 19, 25), ('hb_rope', 18, 26), ('cs_pool_a', 14, 30), ('cs_pool_b', 28, 26)): h.put(n, x, y)
# ================ and whose street
h.put('lm_sun', 2, 29)
for n, x, y in (('nr_col', 8, 27), ('mn_statue', 1, 27), ('nr_col', 8, 33), ('nr_colfall', 9, 34), ('nr_col', 15, 27), ('mn_statue', 13, 33), ('nr_ruin', 15, 23), ('L_rubble1', 17, 25), ('hb_keg', 7, 30), ('cv_tools', 7, 31)): h.put(n, x, y)
h.raws += [(2, x, y, P1(n)) for n, x, y in (('cs_wrack0', 15, 34), ('cs_wrack2', 16, 33), ('cs_wrack1', 17, 33), ('cs_wrack3', 18, 31), ('cs_wrack0', 19, 30), ('cs_wrack2', 20, 29), ('cs_wrack1', 13, 35), ('cs_wrack3', 14, 34), ('cs_shell0', 17, 35), ('cs_shell1', 18, 33), ('cs_shell0', 7, 27),          # where it stopped for a while on its way out
                                              ('cs_wrack1', 10, 24), ('cs_wrack0', 12, 24), ('cs_kelp0', 16, 28), ('cs_kelp1', 17, 28), ('cs_kelp0', 18, 23), ('cs_kelp1', 28, 23), ('cs_kelp0', 32, 23), ('cs_kelp1', 7, 23), ('cs_kelp1', 0, 29), ('cs_kelp0', 9, 32), ('cs_kelp1', 13, 32), ('wr_ripple0', 16, 30), ('wr_ripple1', 17, 30), ('wr_ripple2', 15, 33))]
part(h, 'stw_tower_round', 43, 29, [0, 1, 2, 3]); part(h, 'stw_tower_step', 36, 31, [0, 1, 2, 3, 4])                          # the tops of Aurelia, south of the piers
L = h.life
# ---- left behind
L('WAILMER', 18, 31, face='left', why='was asleep when it went', turns=False); L('SQUIRTLE', 16, 32, face='right', why='keeps it wet'); L('MARILL', 17, 33, 'walks', [(17, 32), (17, 31)], why='the bucket line'); L('AZUMARILL', 15, 34, face='up', why='runs the bucket line')
L('PYUKUMUKU', 9, 33, face='down', why="isn't worried; it comes back, it always comes back"); L('KRABBY', 3, 26, 'grazes', why="has the best hole in the harbour, now that it's a hole"); L('KRABBY', 2, 24, 'grazes', why='thinks it was here first'); L('KINGLER', 6, 24, face='left', why='was'); L('DHELMISE', 17, 28, face='down', why='has been somebody\'s anchor for a hundred years, and is waiting for somebody to notice'); L('CORSOLA_1', 14, 33, face='down', why="what's left of Aurelia's reef")
# ---- come to look
L('GRAPPLOCT', 20, 27, face='up', why="nobody's to touch the crates"); L('SCRAGGY', 10, 24, face='right', why="says they aren't his either"); L('MACHOKE', 33, 18, 'walks', [(27, 17), (24, 18), (24, 21)], why="fetches for the barge"); L('MEOWTH', 22, 16, face='up', why='front of the queue at the fishmonger\'s'); L('SKITTY', 22, 17, face='up', why='behind it in the queue'); L('TATSUGIRI', 23, 16, face='down', why="is on the slab, isn't for sale, and likes to see people's faces")
L('PELIPPER', 26, 27, face='left', why="Edda's; has the mail")
# ---- hasn't noticed
L('SLOWPOKE', 10, 27, face='down', why="has fished off this pier for eleven years and hasn't looked down")
L('SHARPEDO', 41, 28, 'swims', [(41, 30), (36, 30), (32, 30)], why="goes up and down in front of the net loft and looks at what's hanging in it"); L('JELLICENT', 42, 33, 'swims', [(45, 34), (42, 34), (41, 30)], why='came up with the towers'); L('FRILLISH', 36, 34, 'swims', [(35, 34), (36, 31)], why='came up with it')
h.knock = ((37, 6), (15, 15), (21, 15), (36, 15))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
