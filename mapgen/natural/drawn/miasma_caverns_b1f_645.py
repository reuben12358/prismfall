"""Miasma Caverns B1F (645).

ONE SENTENCE   The gas in here is heavier than air, so it came down the stairs and lay down, and it's been lying here so long that it's set.
THE BIG THING  The heart: one island in a lake that gives off light, with everything the gas ever turned into standing round it, and somebody on it playing the bass.
WHO            What the bog threw away, and what's come to live on that; and one Swanna.
SMALL PLACES   1. the heap, under a hole in the roof: it was a tree once, and a street, and Soot's working through it   2. the black lake, where the fall lands without a sound you'd want to hear
               3. the grove, that shines enough to read by, and Quill reading   4. five dials somebody carved into the wall for something to do   5. the steps, and the last warm light
THE AIR        There isn't any.  Nothing grows but what grows on rot, and no lamp's lit that has to breathe: what light there is comes out of the stone.
0 all of it.  It's the bottom; things have stopped falling."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 55, 51
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); X = lambda *p: d.area('#', *p); Q = lambda k, *p: d.area(k, *p, on='.')
# ---- the foot of the steps, and the hall with the dials
R((21, 41), (24, 38), (31, 38), (35, 40), (36, 45), (32, 47), (30, 52), (24, 52), (23, 47), (20, 46)); R((8, 38), (13, 39), (17, 37), (24, 38), (24, 44), (15, 43), (11, 45), (7, 43))
# ---- the long gallery up the west side, and the shore of the black lake
R((5, 21), (7, 18), (12, 18), (15, 21), (16, 26), (14, 31), (15, 36), (13, 41), (7, 41), (5, 36), (4, 30)); R((11, 18), (16, 17), (21, 14), (24, 14), (24, 20), (17, 21), (12, 21))
# ---- the heart, and the neck of rock you get to it by
R((21, 19), (20, 15), (23, 12), (29, 11), (34, 12), (36, 15), (35, 20), (33, 24), (30, 27), (24, 28), (22, 24)); R((24, 26), (30, 26), (29, 32), (30, 36), (31, 40), (25, 40), (25, 35), (26, 31))
# ---- the grove
R((34, 13), (38, 11), (48, 10), (50, 16), (49, 20), (51, 25), (49, 30), (45, 33), (40, 32), (39, 27), (41, 22), (38, 18), (34, 18))
# ---- the water: what falls, which is black; and what's been lying in the middle, which isn't any more
d.area('~', (6, 9), (15, 9), (20, 9), (21, 12), (19, 16), (15, 18), (12, 17), (8, 16), (5, 13)); d.area('~', (35, 9), (40, 7), (46, 8), (50, 10), (47, 12), (41, 11), (37, 12)); d.g[0:9, 11:14] = '~'
d.area('~', (17, 23), (22, 24), (24, 28), (26, 31), (25, 35), (24, 38), (20, 39), (17, 36), (16, 30)); d.area('~', (33, 23), (36, 20), (38, 24), (38, 30), (36, 35), (33, 38), (30, 37), (29, 32), (30, 27))
d.area('~', (35, 41), (39, 40), (45, 38), (51, 41), (50, 47), (42, 48), (36, 46)); R((43, 41), (48, 41), (49, 43), (47, 45), (43, 45))
d.g[17, 17] = '~'; d.g[18, 16:19] = '.'
HEAP = Canvas(W, H, '.'); HEAP.area('#', (2, 23), (6, 24), (8, 26), (9, 27), (9, 31), (2, 31)); HEAP = HEAP.g == '#'; d.g[HEAP] = '#'
floor = d.g != '#'; floor[0:9, 11:14] = False
S = lambda k, w, *p: d.run(k, w, *p, on='.')
S('_', 3, (27, 52), (27, 45), (27, 40), (27.5, 34), (27, 28)); Q('_', (23, 43), (31, 42), (33, 45), (29, 48), (24, 47)); Q('_', (22, 21), (23, 15), (27, 13), (32, 15), (33, 20), (30, 25), (26, 27), (24, 24)); S('_', 2, (26, 42), (19, 41.5), (11, 41.5)); S('_', 2, (22, 17), (16, 19), (12, 20)); S('_', 2, (34, 15), (41, 17), (45, 20), (44, 26), (43, 29)); Q('_', (37, 13), (49, 13), (49, 16), (38, 17))
Q('=', (7, 21), (10, 22), (12, 26), (13, 30), (12, 35), (9, 38), (6, 37), (5, 33), (9, 33), (10, 28), (8, 25), (4, 23)); Q('=', (11, 32), (15, 34), (13, 36), (11, 35))
COVER = d.text()
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Dyed(W, H, 58, rock('basalt'), "0-50| 0", COVER, {}, water=('auto', 'Lock Water', 'pf'), roads=[('patch', 'L_floorpatch_'), ('patch', 'wf_e')], steps='slate', ground=G4, ease=False)
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
top = np.full((H, W), 3)
def lift(v, *p):
    c = Canvas(W, H, '.'); c.area('#', *p); top[c.g == '#'] = v
lift(6, (-2, -2), (24, -2), (22, 9), (10, 10), (-2, 14)); lift(4, (22, -2), (57, -2), (57, 10), (36, 10), (24, 12)); lift(2, (36, 18), (41, 18), (40, 28), (37, 24)); lift(2, (12, 20), (22, 20), (20, 40), (14, 40)); lift(2, (34, 33), (57, 33), (57, 53), (34, 53))
h.ht = np.where(floor, 0, np.minimum(far, top)); h.ht[0:9, 6:19] = np.array([6, 6, 6, 6, 5, 4, 3, 2, 1])[:, None]
h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
near = lambda *b: h.box(*b)[iy, ix] & ~floor
h.dyed = [(HEAP | (d.area('?', (-1, 20), (3, 22), (4, 27), (4, 32), (2, 33), (-1, 36)) & ~floor), 'brown'), (~floor & (h.box(13, 20, 23, 39) | h.box(24, 24, 31, 40) | h.box(36, 17, 40, 32) | near(20, 11, 35, 27) & h.box(20, 0, 36, 20) | near(30, 21, 39, 39) & h.box(30, 32, 40, 39)), 'night')]                    # brown, what fell; purple, wherever the light gets to
deep = far - top - 1
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (deep > 0)):
        if (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('L_m%d%s' % (min(3, (int(deep[y, x]) - 1) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.dyes = {'b': h.box(16, 20, 39, 39)}
WAIVE = {(17, 17)}                                                                                      # the Swanna is on the water, as it says; you call her from the shore
h.raws += [(z, x, y, t) for x, k in ((26, 0), (27, 1), (28, 2)) for y in range(46, 51) for z, t in ((0, G4[0][0]), (1, 0), (2, K.P1('st_slate%d' % k)))]                                        # up
# ---- the heart
for n, x, y in (('pf_shrine', 26, 19), ('cr_purple_t', 28, 15), ('cr_purple_t', 25, 13), ('cr_purple_e', 24, 14), ('cr_blue_t', 30, 13), ('cr_purple_c', 31, 14), ('cr_purple_t', 33, 15), ('cr_teal_e', 34, 17), ('cr_purple_t', 22, 15), ('cr_blue_e', 21, 17), ('cr_purple_c', 23, 16), ('cr_purple_t', 32, 20), ('cr_purple_e', 31, 22), ('cr_blue_c', 33, 22), ('cr_purple_e', 23, 22), ('cr_teal_c', 22, 23), ('cr_purple_c', 24, 25), ('cr_purple_c', 30, 26),
                ('cr_blue_c', 25, 37), ('cr_teal_c', 31, 39), ('cr_purple_c', 16, 38), ('cr_blue_e', 15, 27),                                   # the further from it, the smaller
                # the foot of the steps
                ('fw_brazier', 22, 42), ('pf_logbench', 23, 46), ('hb_keg', 21, 44), ('L_stal', 33, 43), ('L_stal', 34, 40), ('L_stal', 21, 46), ('cv_lamp_off', 30, 45), ('cv_lamp_off', 24, 47),
                # the heap
                ('nt_stump_big', 3, 22), ('E_stal', 7, 26), ('nt_log', 5, 27), ('lm_junk3', 7, 29), ('lm_junk0', 11, 28), ('lm_junk1', 11, 30), ('lm_junk2', 12, 26), ('hb_boxes', 13, 31), ('hb_barrel', 14, 26), ('cv_tools', 12, 32), ('wr_sacks', 14, 33), ('cv_lamp_off', 13, 24), ('E_rubble0', 10, 27), ('E_rubble1', 11, 34), ('E_rubble0', 7, 34), ('E_rock0', 6, 33), ('E_stal', 6, 35), ('cv_drift', 8, 37), ('x_dead_char', 13, 36), ('cv_fung1', 7, 36), ('cv_fung1', 12, 34), ('cv_fung0', 10, 36), ('cv_fung1', 8, 23), ('cv_shelf', 6, 22), ('cv_fung0', 6, 20),
                # the black lake
                ('cs_wrock0', 9, 12), ('cs_wrock1', 17, 13), ('cs_wrock2', 19, 11), ('cs_wrock0', 44, 9), ('L_stal', 20, 16), ('L_stal', 13, 18), ('cv_drift', 7, 14), ('cv_wrack', 15, 18),
                # the grove
                ('cr_teal_t', 49, 17), ('cr_blue_t', 48, 19), ('cr_teal_e', 49, 21), ('cr_green_t', 50, 24), ('cr_teal_c', 48, 22), ('cr_green_e', 48, 26), ('cr_teal_t', 41, 23), ('cr_blue_c', 42, 24), ('cr_green_t', 40, 27), ('cr_teal_e', 41, 30), ('cr_green_c', 43, 32), ('cr_teal_t', 45, 31), ('cr_blue_e', 47, 30), ('cr_green_c', 46, 28), ('cr_teal_c', 38, 17),
                ('pf_logbench', 46, 25), ('hb_boxes', 47, 24), ('hb_keg', 45, 27), ('wr_firering', 42, 27), ('mn_books', 48, 28),
                # what nobody can get to
                ('gd_spire', 45, 41), ('cr_purple_t', 44, 42), ('cr_teal_t', 47, 42), ('cr_blue_e', 43, 43), ('cr_purple_c', 48, 43), ('cs_wrock1', 39, 44), ('cs_wrock2', 40, 46), ('cs_wrock0', 41, 41),
                ('L_rubble0', 28, 37), ('L_rubble1', 14, 42), ('L_rubble0', 40, 19), ('L_rubble1', 24, 19), ('L_rubble0', 30, 23), ('L_rock0', 9, 43), ('L_rock1', 22, 40), ('L_rock0', 38, 19)): h.put(n, x, y)
for x, y in ((12, 9), (13, 10)): h.put('lm_steam0', x, y)
for x, y in ((19, 30), (22, 34), (35, 25), (33, 32), (20, 26), (46, 40), (8, 20), (41, 14)): h.put('fw_smoke_a', x, y)
# ---- who's down here
L = h.life
L('TOXEL', 25, 18, 'stands', face='right', why='front row'); L('TOXEL', 29, 18, 'stands', face='left', why='front row, and has learned the first four notes'); L('SALANDIT', 24, 20, 'stands', face='up', why='has come down for this from two floors up'); L('GLOOM', 31, 18, 'sleeps', why='it is a slow one')
L('WEEZING', 20, 28, 'flies', [(35, 31), (28, 24), (22, 36)], why='does the lap of the lake'); L('MUK', 35, 28, 'swims', [(34, 32), (32, 35)], why='does it the other way'); L('GRIMER', 20, 36, 'swims', [(20, 31), (22, 29)], why='wants to be out there with it')
L('GARBODOR', 11, 25, 'stands', face='down', why='it was its heap first'); L('TRUBBISH', 13, 28, 'stands', face='left', why='with it'); L('SHIINOTIC', 9, 36, 'stands', face='right', why='lit; it is the nearest thing to a lamp on this side', turns=False); L('MORELULL', 11, 37, 'grazes', why='not lit yet')
L('CROBAT', 12, 14, 'flies', [(27, 9), (43, 13), (24, 20)], why='can hear exactly how big it is'); L('SABLEYE', 47, 20, 'stands', face='right', why='eating the one on the end'); L('ARIADOS', 42, 21, 'stands', face='up', why='does well here; everybody is a bit slow')
L('SCOLIPEDE', 45, 23, 'sleeps', why='in the light, like a cat'); L('SKORUPI', 39, 15, 'walks', [(47, 14)], face='right', why='looks at itself in each bell'); L('GLIMMORA', 45, 44, 'stands', face='down', why='the others were all this once, or are going to be', turns=False); L('GLIMMET', 44, 44, 'stands', face='right', why='practising', turns=False)
L('GASTLY', 30, 42, 'flies', [(23, 44), (27, 35)], why='is a bit of what you came down through')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
