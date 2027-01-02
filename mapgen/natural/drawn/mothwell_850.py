"""Mothwell (850).
What you'd tell a friend: it's a well.  The roof of the underground river fell in once, and there's a town at the bottom of the hole; grass grows in one round patch, where the light gets down, and at dusk the moths come down it.
The one big thing: the hole.  Rock all the way round, five lines of it, and black beyond; the river comes in out of the dark on one side, goes wide in the middle, and leaves under the trees on the other.
What they live on: silk.  It's wound on the top ledge, dyed on the next, sold in the Guildhall with the great window, and shipped to Nadir from the quay for ore and fish.
What they hang out to dry: that.  Red, blue and yellow along the brink, where you see it from the river.
Where everyone passes: the big lamp at the head of the middle bridge, and so do the moths.
What's behind the houses: the wall of the well, with cocoons up it.
Where the town gives up: the river's end on the left.  Two lamps nobody goes to light any more, and then the dark.
Small places: the hay barn, and a dent in the hay with a Munchlax in one corner of it; the lantern pool and its ring of Morelull; the boatyard under the cliff; the gardener's turnips; strings of lanterns from bridge to bridge.
BUILT OF (Briar, 2027-01-02): timber, every stick of it floated down the river, because nothing grows here to cut: pale logs for the people who came from Elowen, black frames for the ones who came up from Nadir.  Every window's lit,
all day, and that's half of why the moths come.
ITS OWN BUILDING: the Silk Guildhall (gl_hall), dead above the middle bridge, with its back up the wall of the well and a window in it three floors high, so the weavers get what light there is.
Heights: 0 the river and its banks, 3 the ledge with the houses, 6 the spinner's.  Tileset 57 instead of 53, for the Blindwater's own water (the next map up the river has it)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *

d = Canvas(74, 56, 'X')
# ---- the hole: one outline, by hand.  In from the dark on the left, out to the wood on the right, down to the Rootdeep at the bottom, and a bite out of the top corner where the spinner lives
d.area('.', (-1, 21), (7, 21), (8, 17), (10, 13), (14, 10), (20, 9), (34, 9), (43, 9), (44, 5), (46, 2), (50, 1), (64, 1), (67, 3), (67, 8), (69, 12), (69, 18), (71, 21), (75, 21), (75, 33), (71, 35), (69, 41), (65, 48), (59, 52), (50, 54), (41, 55), (41, 57), (30, 57), (30, 53), (22, 52), (15, 51), (9, 47), (5, 41), (3, 34), (-1, 33))
# ---- the river, wide in the middle; what falls in from the top; the pool that has its own light
d.area('~', (-1, 27), (6, 27), (14, 26), (22, 25), (31, 25), (33, 26), (42, 26), (44, 25), (54, 25), (57, 26), (66, 27), (75, 27), (75, 31), (66, 32), (58, 33), (48, 35), (38, 35), (27, 34), (18, 33), (9, 31), (-1, 31))
d.run('~', 3, (20.5, -2), (20.5, 27), off=''); d.area('~', (58, 45), (62, 45), (64, 46), (64, 48), (62, 49), (59, 49), (57, 47))
# ---- where people walk
S = lambda w, *p: d.run('_', w, *p, on='.')
S(2, (62, 17), (59, 17)); S(3, (-2, 23.5), (12, 23), (30, 22.5), (33, 23.5), (43, 23.5), (47, 22.5), (60, 23.5), (76, 23.5)); S(2, (12, 17), (30, 17), (36, 17.5), (44, 17), (61, 17)); S(5, (37.5, 24), (37.5, 40)); S(4, (37.5, 38), (37, 57)); S(3, (15.5, 24), (15.5, 38)); S(3, (58.5, 24), (58.5, 38))
S(3, (12, 38), (24, 38), (36, 37.5), (50, 38), (60, 38)); S(2, (15, 38), (18, 43), (18, 49), (13, 49)); S(2, (36, 52), (28, 52)); S(2, (38, 50), (45, 50)); S(2, (58, 38), (56, 42), (56, 46)); S(2, (53, 10), (53, 17)); d.area('_', (31, 36), (44, 36), (46, 39), (43, 42), (32, 42), (29, 39), on='.')
G = lambda k, *p: d.area(k, *p, on='.')
G('y', (19, 41), (22, 39.5), (25, 41), (25.5, 45), (25, 49), (22, 51), (19, 49)); G('y', (8, 42), (10, 40), (11, 43), (11, 47), (9, 46)); G('l', (50, 47), (54, 47), (57, 48), (59, 51), (56, 52), (51, 51)); G('l', (62, 39), (66, 38), (68, 41), (66, 46), (64, 45), (63, 42)); G('l', (47, 41), (52, 39.5), (54, 41), (52, 44), (49, 43)); G('v', (68, 32), (75, 31), (75, 33), (71, 35), (68, 37)); G('l', (24, 35), (31, 35), (30, 36), (24, 36))
COVER = d.text()
KEY = dict(y='tg_gold', l='tg_lime', v='tg_violet')
h = Sketch(74, 56, 57, rock('moss'), "0-55| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'slate'), ('patch', 'L_floorpatch_')], steps='moss')
# ---- heights.  0 the river and its banks, 3 the ledge with the houses, 6 the spinner's; then the wall, from wherever you're standing, and the dark
g = h.c != 'X'; g[:9, 19:22] = False
for i in range(3): edge(h, 3 - i, (0, 17 + i), (11 + i, 18 + i), (30 - i, 19 + i), (43 + i, 18 + i), (62 + i, 10 + i))
for i in range(3): edge(h, 6 - i, (0, -1), (45 - i, 7 + i))
h.ht[~g] = 0; far, near = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard', return_indices=True); far = far[1:-1, 1:-1]; ny, nx = (np.clip(near[k][1:-1, 1:-1] - 1, 0, m) for k, m in ((0, 55), (1, 73)))
Y, X = np.mgrid[0:56, 0:74]; n = np.where(Y < 21, 5, np.where(Y < 38, 3, 2)); h.ht = np.where(g, h.ht, h.ht[ny, nx] + np.minimum(far, n)); h.settle()
h.ht = sum(ND.binary_opening(np.pad(h.ht >= k, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2].astype(int) for k in range(1, 16)); h.settle(); h.rocky |= ~g          # no spur of rock one tile thin
h.raws += [(0, int(x), int(y), K.P1('L_m%d%s' % (min(3, (far[y, x] - n[y, x] + 1) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere((far > n) & (h.c != '~'))]
h.flight(25, 18, 3, 3, 'moss'); h.flight(48, 18, 3, 3, 'moss'); h.flight(52, 7, 3, 3, 'moss')
# ---- the light: grass grows in one round patch, where it gets down, and a bit where the way out to the wood lets the evening in.  Everywhere else is the river's own black floor
DAY = (((X - 38) / 20) ** 2 + ((Y - 30.5) / 16.5) ** 2 <= 1) | (X > 66 + (Y - 26) ** 2 / 9) & (Y > 12)
for b in ((14, 25, 16, 33), (35, 25, 39, 35), (57, 25, 59, 33), (18, 21, 22, 24), (18, 16, 22, 17), (65, 24, 67, 27)): h.planks(*b, 'pier')
h.raws += [(0, int(x), int(y), K.P1('L_floorpatch_00')) for y, x in np.argwhere((far == 1) & ~DAY & (h.c != '~'))]                      # and under the foot of the wall
DECK = np.zeros((56, 74), bool)
for a, b, c, e, _ in h.boards: DECK[b:e + 1, a:c + 1] = True
h.road(('patch', 'L_floorpatch_'), np.isin(h.c, list('.yl')) & ~DAY & g & ~h.box(30, 8, 38, 12)); h.raws += [(0, int(x), int(y), K.P1('L_floorpatch_00')) for y, x in np.argwhere(g & ~DECK & ~DAY & (h.c != '~') & ~ND.binary_dilation(DAY & np.isin(h.c, list('.ylv')), np.ones((3, 3))))]
# ---- houses
for q in (('ap_pcred', 26, 15), ('gl_flat1', 14, 15), ('gl_hall', 35, 14), ('sh_cot', 59, 15), ('tl2', 13, 47), ('gl_ell', 28, 47), ('sh_cot', 46, 48)): h.house(*q)
DOORS = {(15, 15): (14, 15), (32, 15): (35, 14), (47, 14): (59, 15), (13, 47): (13, 47), (31, 47): (28, 47), (45, 48): (46, 48)}
h.raws = [t for t in h.raws if not (t[0] == 0 and 31 <= t[1] <= 37 and 8 <= t[2] <= 12)]                                     # the Guildhall's own floorboards, not the river's
WAIVE = ((31, 48),)                                                               # the old bakery's doorstep: it's the tea-table now
P = K.P1; T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
FACE = set(h.roles()) | {(a + i, b + j) for a, b, w, m, _ in h.flights for i in range(w) for j in range(m)}
def lamp(x, y):
    """a lantern on a pole with its foot at (x, y), and the round of light under it"""
    h.put('pf_lantern', x, y - 2); h.raws += [(2, x + i, y + j, t) for i, j, t in ((-1, 0, 17874), (1, 0, 17875), (-1, 1, 17881), (0, 1, 17882), (1, 1, 17883)) if (x + i, y + j) not in FACE and h.c[y + j, x + i] != '~']
# ---- the lamps: both ends of every bridge, the heads of the steps, and the way out
for q in ((13, 25), (17, 25), (13, 34), (17, 34), (34, 25), (40, 25), (34, 35), (40, 35), (56, 25), (60, 25), (56, 34), (60, 34), (24, 17), (47, 17), (50, 6), (56, 6), (62, 6), (35, 45), (40, 48), (35, 54), (41, 54), (54, 45), (68, 22), (20, 39)): lamp(*q)
put(('cv_lamp_off', 8, 21), ('cv_lamp_off', 3, 21))                                                             # and the two at the dark end that nobody goes to light any more
# ---- strings of them over the water, from bridge to bridge
for a, b, y in ((17, 34, 28), (40, 56, 30)):
    h.raws += [(2, x, y + (1 if (x - a) % 8 in (3, 4, 5) else 0), P('pf_lstring%d' % (1 + x % 2))) for x in range(a, b + 1)]
# ---- the lamp they all come to
put(('pf_beacon', 38, 21))
# ---- silk.  It's wound at the top, dyed on the ledge, and hung out along the brink
put(('pf_p_loom', 61, 1), ('gw_spool', 64, 5), ('gw_spool', 46, 3), ('gw_rack', 48, 1), ('gw_rack', 55, 1), ('gw_rack', 49, 12), ('gw_rack', 54, 11), ('gw_rack', 54, 13), ('gw_spool', 50, 14), ('hb_dyeline', 42, 11))
T('pf_p_vat_r', (43, 14)); T('pf_p_vat_b', (45, 14)); T('pf_p_vat_y', (47, 14))
for x, c in zip(range(31, 43), ('post', 'r0', 'r1', 'b0', 'b1', 'post', 'y0', 'y1', 'r0', 'b1', 'y0', 'post')): h.tile('dl_' + (c if c == 'post' else 'cloth_' + c), (x, 18))
for x, y in ((25, 5), (28, 4), (43, 5), (12, 7), (16, 6), (62, 8), (58, 8)):                                 # cocoons, up the wall, where it's warm and nobody can reach
    S_ = K.STAMPS['gw_cocoons']; h.raws += [(2, x, y + j, max(int(S_['layers'][z][j][0]) for z in range(3))) for j in (0, 1)]
h.raws += [(2, x, y, P('cv_shelf')) for x, y in ((9, 12), (13, 8), (7, 15), (30, 7), (47, 8), (66, 12), (4, 18))]
# ---- the hay barn, the ricks, and the dent
put(('pf_hayrick', 19, 43), ('pf_hayrick', 23, 41), ('pf_hayrick', 24, 45), ('pf_hayrick', 22, 47), ('pf_hayrick', 20, 48), ('hb_barrel', 17, 40))
# ---- the gardener's turnips
T('mn_trough_l', (25, 39), (28, 39)); T('mn_trough_r', (26, 39), (29, 39)); T('mn_soil', (27, 39)); T('gr_clover0', (23, 38), (30, 41)); T('gr_clover1', (24, 37), (28, 36))
# ---- the square
put(('pf_signpost', 33, 39), ('pf_signpost', 21, 15), ('pf_logbench', 41, 37), ('pf_logbench', 36, 42), ('pf_well', 43, 39), ('wr_sacks', 25, 51), ('hb_washline', 51, 45), ('nt_log', 51, 48), ('hb_barrel2', 42, 47), ('pf_planter0', 48, 49))
# ---- the quay: what goes down to Nadir and what comes back
put(('hb_fish', 47, 21), ('hb_barrel2', 45, 20), ('hb_boxes', 30, 23), ('hb_boat1', 27, 26), ('hb_boat3', 48, 26), ('hb_boat4', 65, 16), ('hb_boat2', 66, 13), ('hb_boat2', 68, 28), ('hb_shed', 64, 11), ('nt_log', 67, 19), ('hb_post1', 26, 24), ('hb_post1', 64, 27))
# ---- the lantern pool
h.raws += [(2, x + i, y + j, K.STAMPS['pf_glow']['layers'][2][j][i]) for x, y in ((59, 46), (61, 47), (60, 45), (62, 46)) for i in (0, 1) for j in (0, 1)]
T('cv_fung1', (56, 44), (57, 43), (63, 43), (65, 45), (56, 48), (58, 50), (62, 50), (64, 49)); T('cv_fung0', (55, 46), (60, 43), (65, 47), (60, 50)); put(('pf_stonebench', 61, 43))
put(('x_boulder_moss', 66, 41), ('x_boulder_moss', 4, 39), ('x_boulder_moss', 26, 51), ('x_boulder_moss', 53, 51), ('x_boulder_moss', 68, 16)); T('cv_fung0', (67, 37), (65, 39), (52, 48)); T('cv_fung1', (66, 38), (51, 50))
# ---- the dark end
for x, y in ((5, 34), (7, 36), (4, 37), (9, 19), (11, 21)): h.put('L_stal', x, y)
for n, x, y in (('nt_tree_purp', 70, 18), ('nt_tree_blue', 71, 32), ('nt_tree_purp', 69, 34), ('nt_pine_blue', 72, 19), ('nt_tree_blue', 72, 34)): h.tree(n, x, y)
# ---- who's here: the moths, who they belong to, and who'd like to catch one
L = h.life; M_ = 'down for the lamp'
L('VENOMOTH', 33, 22, 'flies', [(35, 28), (42, 29), (45, 22), (39, 19)], face='right', why=M_); L('BEAUTIFLY', 44, 26, 'flies', [(40, 31), (32, 29), (35, 20), (42, 20)], face='left', why=M_)
L('DUSTOX', 38, 33, 'flies', [(31, 31), (30, 24), (38, 19), (46, 27)], face='left', why=M_); L('MOTHIM', 24, 29, 'flies', [(30, 28), (33, 30), (27, 32), (20, 30)], face='right', why='along the string of lanterns and back. It thinks they are all one very long lamp')
L('MASQUERAIN', 52, 28, 'flies', [(46, 31), (42, 28), (49, 25)], face='left', why='the other string'); L('VENONAT', 37, 22, 'stands', face='right', why='can\'t fly yet. It has walked down')
L('LARVESTA', 35, 24, 'stands', face='up', why='the Volcarona\'s, told to stay off the bridge')
C_ = 'on the rack with the rest, till it opens'
L('SILCOON', 47, 6, 'sleeps', why=C_); L('CASCOON', 48, 6, 'sleeps', why=C_); L('SILCOON', 49, 5, 'sleeps', why='on the rack with the rest. That one was yesterday\'s; she\'s keeping it another night')
L('WURMPLE', 60, 5, 'walks', [(54, 5)], face='left', why='next year\'s, going round the spinner\'s feet')
L('LEAVANNY', 56, 15, 'stands', face='left', why='does the hems. The Guild would shut without her')
L('ARIADOS', 52, 13, 'stands', face='left', why='spins as well, by the yard, and isn\'t in the Guild. There have been words')
L('LILLIPUP', 40, 38, 'stands', face='up', why='has barked at every one of them so far tonight. There have been nine hundred')
L('FIDOUGH', 30, 51, 'stands', face='down', why='the baker\'s. It is not for sale and people keep asking')
L('MUNCHLAX', 22, 45, 'sleeps', face='left', why='has moved into one corner of the dent'); L('BURMY', 19, 45, 'stands', why='in hay'); L('BURMY', 49, 15, 'stands', face='down', why='in somebody\'s best silk')
L('BUNNELBY', 27, 40, 'bolts', face='up', why='it wasn\'t a turnip')
L('SHIINOTIC', 65, 44, 'stands', face='left', why='lit when the pool is, and nobody has worked out which of them starts it'); L('MORELULL', 55, 47, 'stands', face='right', why='round the pool, facing in'); L('MORELULL', 59, 50, 'stands', face='up', why='round the pool, facing in'); L('MORELULL', 57, 49, 'stands', face='left', why='round the pool, facing in')
L('MACHOKE', 32, 24, 'walks', [(32, 22), (28, 22)], face='down', why='Nadir\'s, off the boat: silk down, ore up, and wipe your hands in between')
L('KRICKETUNE', 46, 40, 'stands', face='left', why='plays until the last lamp is out, and the last lamp is never out')
L('TOEDSCOOL', 38, 53, 'walks', [(38, 45)], face='up', why='up from the Rootdeep to see what all the light is about')
L('NOIBAT', 6, 24, 'flies', [(11, 28), (6, 32), (2, 28)], face='right', why='comes to where the lamps begin, and goes back in')
L('LANTURN', 47, 32, 'swims', [(52, 31), (50, 28)], face='right', why='goes along under the lanterns with one of its own')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
