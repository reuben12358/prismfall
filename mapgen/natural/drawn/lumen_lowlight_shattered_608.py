"""Lumen City: the Lowlight, shattered (608).  The same streets as 181, tile for tile; draw changes to the ground there first.

ONE SENTENCE   It all stopped in the same second: the water, the washing, the lamps, and twelve people.
THE BIG THING  The Gutter, turned to glass from the hole in the wall to the edge.  Where it dropped into the court it had begun to rear up, and it's still rearing up.  The hole beside it is where the break
               went through; the cracks run out from there along every street, and what was standing on them fell in.
WHO            Nobody was caught but people.  What lived with them is still here, each beside the one it belongs to.  Nothing here is a joke.
SMALL PLACES   1. the wave   2. the sofa behind the houses, the fire out, and the Houndour   3. the patch of sun, that still comes, on a dead cherry   4. the landing, where the tape is
BUILT OF       The same houses, every one on its own door, so you can walk it and know where you are.  The four that were lit took it worst: the Golden Lamp burnt from the fifth floor down, the Rose's glass roof came
               in, the music hall lost its doors, and where the arcade was there's a hole with its sign gone down it.  One box on Market Row and one on the Edge Walk went the same way.  The flats look just as they did.
ITS OWN        The Golden Lamp, black, with its sign still up.
0 the air, 2 the Edge Walk, 4 Market Row and the court, 6 Shadow Row, 7 the landing."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(60, 44, '.'); A = lambda k, *p: d.area(k, *p); L_ = lambda w, *p: d.run('_', w, *p, off='gwv')
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k
# ---- the ground, as in 181
B('w', 0, 0, 59, 4); B('w', 23, 5, 24, 9); B('w', 28, 5, 29, 9); B('.', 0, 0, 8, 11); B('w', 0, 0, 1, 2)
B('g', 25, 5, 27, 13); B('g', 27, 13, 34, 14); B('g', 32, 15, 34, 29); B('g', 24, 29, 34, 30); B('g', 23, 29, 25, 41)
B('_', 0, 4, 6, 10); B('_', 2, 0, 4, 4); L_(3, (4, 9), (5, 13), (9, 13)); L_(2, (8, 12), (56, 12)); B('_', 22, 16, 31, 22); L_(3, (7, 13), (7, 26)); L_(2, (1, 25), (56, 25)); L_(3, (7, 26), (7, 38)); L_(2, (46, 12), (46, 38)); L_(2, (1, 38), (56, 38)); L_(2, (48, 5), (48, 12))
A('`', (51, 17), (54, 16), (56, 17), (56, 21), (54, 22), (51, 21)); B('v', 57, 0, 59, 43); B('v', 0, 42, 59, 43)
# ---- the break.  One hole, in the court, and three more where it ran: under the arcade, under a box on Market Row, under the last house before the flats
A('x', (25, 18), (27, 17), (30, 17), (31, 19), (28, 20), (26, 20)); A('x', (29, 6), (32, 5), (34, 7), (33, 9), (31, 10), (29, 9)); A('x', (15, 18), (19, 17), (20, 20), (18, 22), (16, 21)); A('x', (28, 32), (31, 32), (32, 34), (30, 36), (28, 35))
COVER = d.text()
BR = [K.P1('lm_low%d' % i) for i in range(4)]
h = Sketch(60, 44, 60, rock('slate'), "0-43| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), steps='slate', ground=[[BR[0], BR[1]], [BR[2], BR[0]]])
h.ridges = True; on = lambda k: np.isin(h.c, list(k)); cells = lambda k: [(int(x), int(y)) for y, x in np.argwhere(on(k))]
edge(h, 7, (0, 14), (3, 11), (9, -1)); edge(h, 6, (0, 15), (10, 14), (25, 15), (36, 14), (43, 15)); edge(h, 5, (0, 16), (11, 15), (25, 16), (37, 15), (42, 16))
edge(h, 4, (0, 27), (12, 28), (21, 27), (36, 28), (43, 27)); edge(h, 3, (0, 28), (11, 29), (22, 28), (35, 29), (44, 28)); edge(h, 2, (0, 40)); edge(h, 1, (0, 41)); h.ht[:5, 9:] = 6; h.settle()
h.flight(3, 11, 3, 1, 'slate'); h.flight(6, 15, 3, 2, 'slate'); h.flight(22, 14, 2, 2, 'slate'); h.flight(45, 15, 2, 2, 'slate'); h.flight(6, 27, 3, 2, 'slate'); h.flight(45, 27, 2, 2, 'slate')
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
for x, y in cells('w'): ink(0, BR[0], (x, y)); ink(1, 'qy_f%dm%d' % (2 if h.c[y + 1, x] != 'w' else 1, (x + y) % 2), (x, y)); ink(2, 0, (x, y))
for x, y in cells('v'): ink(0, 'lm_nadir%d' % ((x * 5 + y) % 3) if y == 43 else 'lm_deep%d' % ((x * 7 + y * 3) % 6), (x, y)); ink(1, 505 if x > 56 else 0, (x, y)); ink(2, 0, (x, y))
for x, y in cells('_'): ink(0, 'lm_road%d' % ((x * 3 + y) % 2), (x, y))
for x, y in cells('x'): ink(0, 'lm_void%d' % ((x * 3 + y) % 4), (x, y)); ink(1, 0, (x, y)); ink(2, 0, (x, y))
# ---- the Gutter, glass.  You can't stand on it
G = on('g'); G[42:44, 23:26] = True; s = shapes(G)
for y, x in np.argwhere(G): ink(0, BR[0] if y < 42 else 'lm_deep0', (int(x), int(y))); ink(1, 'gd_ice_%02d' % s[y, x], (int(x), int(y))); ink(2, 505, (int(x), int(y)))
def deck(t, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): ink(1, t, (x, y)); ink(2, 0, (x, y)); h.clear(x, y, x, y)
deck('tb_stair_m', 24, 11, 28, 12); deck('bw_h', 31, 24, 35, 26); deck('tb_stair_m', 22, 37, 26, 38); deck('bw_v', 28, 29, 28, 30)
for x in (25, 26, 27): ink(0, 'lm_deep0', (x, 3)); ink(1, 'lm_grate_off', (x, 3), (x, 4)); ink(0, 'lm_deep0', (x, 4)); ink(2, 505, (x, 3), (x, 4))
for n, x, y in (('ap_goldruin', 12, 10), ('hg111', 17, 10), ('ap_brickb', 21, 10), ('hg110', 36, 10), ('ap_brickv', 42, 10), ('dp39', 44, 10), ('dp72', 53, 10),      # Shadow Row
                ('dp39', 2, 23), ('ap_nightclub', 10, 23), ('ap_casinoruin', 39, 23),                                                                    # Market Row
                ('hg111', 3, 36), ('dp39', 12, 36), ('ap_brickb', 19, 36), ('hg113', 42, 36), ('hg110', 49, 36), ('ap_brickv', 55, 36)): h.house(n, x, y)     # the Edge Walk
h.put('ap_stallhouse', 47, 18); h.put('ap_flatsruin', 35, 28)
h.put('lm_lift', 9, 29); h.put('lm_sdoor', 48, 3)
adrift(h, 'gd_wave', 30, 14)
# ---- the twelve, where they were
for g, x, y in ((2, 4, 7), (0, 13, 12), (4, 15, 24), (5, 40, 25), (6, 36, 13), (3, 7, 31), (1, 20, 37), (0, 21, 37), (7, 45, 31), (1, 24, 16), (4, 11, 25)): h.put('lm_fixed%d' % g, x, y - 1)
h.put('cr_purple_t', 48, 6)                                                                           # Aldo Fisk.  A scene walks behind him, and the figures' heads are solid: in the glass, then, not of it
# ---- the lamps, all of them out
P(*[('cv_lamp_off', x, y) for x, y in ((2, 8), (7, 8), (10, 12), (20, 12), (38, 12), (52, 12), (9, 25), (36, 23), (44, 25), (11, 30), (5, 38), (17, 38), (28, 38), (39, 38), (51, 38))]); ink(2, 'cv_walllamp_off', (1, 1)); P(('hb_keg', 0, 11), ('hb_boxes', 0, 12), ('lm_arclamp_off', 23, 18), ('lm_holo', 6, 1))
# ---- what was being sold, and washed, and carried
P(('lm_stall_c', 18, 25), ('lm_stall_b', 37, 25), ('hb_boxes', 21, 25), ('hb_barrel2', 5, 25), ('hb_barrel2', 52, 25), ('hb_barrel2', 40, 12), ('lm_cobbler', 14, 13), ('lm_junk0', 49, 13), ('lm_junk3', 50, 13), ('lm_bench', 54, 13), ('lm_washline', 14, 11), ('lm_washline', 50, 11), ('lm_washline', 32, 37), ('lm_bench', 9, 33), ('lm_junk0', 11, 33), ('hb_barrel2', 8, 35), ('lm_bench', 9, 39), ('lm_bench', 43, 39), ('lm_viewer', 35, 38), ('hb_boxes', 47, 38), ('hb_crates4', 14, 39))
ink(0, 'lm_grate_off', (8, 31), (8, 32)); ink(1, 0, (8, 31), (8, 32)); P(('mn_sofa', 26, 34), ('hb_keg', 27, 33), ('mn_rocking', 27, 32))
# the backs of things, as they were
P(('hb_washline', 15, 16), ('hb_barrel2', 20, 16), ('hb_boxes', 19, 20), ('hb_keg', 19, 23), ('hb_washline', 38, 16), ('hb_barrel2', 43, 17), ('hb_boxes', 42, 17), ('hb_keg', 43, 22), ('hb_washline', 2, 29), ('hb_washline', 12, 30), ('hb_barrel2', 17, 32), ('hb_barrel2', 16, 34),
  ('hb_washline', 40, 30), ('hb_barrel2', 43, 30), ('hb_shed', 49, 29), ('hb_barrel2', 51, 30), ('hb_washline', 53, 29))
# ---- what was standing over the holes
P(('nr_ruin', 32, 9), ('lm_junk3', 30, 11), ('nr_ruin', 14, 22), ('lm_junk2', 18, 22), ('nr_ruin', 30, 36), ('lm_junk2', 32, 31), ('lm_junk2', 41, 11))
# amber where it's old, violet where it's fresh
P(('cr_purple_t', 25, 20), ('cr_orange_t', 31, 17), ('cr_purple_e', 27, 20), ('cr_orange_t', 43, 19), ('cr_purple_t', 35, 21), ('cr_orange_e', 37, 18), ('cr_purple_t', 14, 20), ('cr_orange_e', 19, 21), ('cr_orange_t', 28, 34), ('cr_purple_e', 31, 31), ('cr_purple_t', 34, 8), ('cr_orange_e', 28, 6), ('cr_purple_t', 35, 16), ('cr_purple_e', 22, 30))
h.tile('cr_orange_c', (24, 19), (44, 22), (17, 22), (31, 34), (38, 11), (29, 23), (50, 22)); h.tile('cr_purple_c', (30, 20), (36, 17), (21, 19), (29, 31), (42, 11), (33, 31), (12, 34), (34, 38))
# ---- the cracks: out of the court, along every street
for i, (x, y) in enumerate(((24, 20), (23, 21), (22, 22), (22, 23), (21, 24), (20, 24), (19, 25), (17, 25), (16, 26), (14, 25), (13, 26), (12, 25), (10, 26), (29, 21), (30, 23), (29, 24), (28, 25), (27, 26), (36, 24), (38, 24), (39, 24), (41, 25), (42, 24), (44, 24), (46, 25), (47, 25), (49, 25), (50, 24), (30, 12), (32, 11), (34, 12), (35, 11), (37, 12), (39, 11), (41, 12), (43, 11), (45, 12), (47, 12), (22, 13), (21, 12), (19, 11), (17, 12), (16, 11), (46, 18), (46, 20), (45, 22), (27, 36), (28, 37), (30, 38), (31, 37), (19, 39), (18, 37), (46, 33), (46, 35), (7, 24), (7, 21), (6, 19))): h.tile('gd_crack%d' % (i % 2), (x, y))
h.tile('S_rubble0', (15, 23), (21, 21), (43, 23), (27, 35), (33, 33), (29, 11), (34, 11)); h.tile('L_rubble1', (20, 18), (35, 20), (32, 35), (33, 11), (24, 21), (21, 23)); h.tile('E_rubble0', (14, 17), (38, 17), (30, 37), (39, 11), (31, 21))
h.tile('lm_bleed0', (10, 11), (22, 17), (28, 22), (33, 11), (40, 13), (18, 24), (43, 25), (47, 30), (6, 33), (50, 38)); h.tile('lm_bleed1', (12, 13), (23, 23), (35, 25), (48, 12), (8, 24), (29, 38), (45, 37)); h.tile('lm_bleed2', (6, 13), (26, 22), (38, 26), (54, 24), (8, 37), (40, 37))
ink(2, 'lm_veil0', (0, 3), (0, 6), (0, 9)); ink(2, 'lm_veil1', (0, 4), (0, 7), (0, 10)); ink(2, 'lm_veil2', (0, 5), (0, 8))
# ---- the patch of sun
h.tree('x_dead_ash', 53, 17); P(('lm_bench', 51, 21))
# ---- who's waiting.  They're the ones from 181
L = h.life
L('PURRLOIN', 52, 19, 'stands', face='left', why='in the patch of sun, awake'); L('SKITTY', 55, 20, 'sleeps', face='right', why='in the patch of sun')
L('LAMPENT', 37, 12, 'flies', [(37, 14), (35, 14), (35, 12)], face='left', why='goes round and round Hob Carrow, who lit the lamps with it'); L('MORPEKO', 23, 17, 'stands', face='right', why='at the noodle pot, where Benno would have fed it'); L('CHARJABUG', 41, 25, 'stands', face='left', why='beside Nessa. Its light is out')
L('MACHOKE', 8, 33, 'stands', face='up', why="at the lift. It won't wind without Sukie's hand on the lever"); L('GLAMEOW', 14, 24, 'sleeps', face='right', why="against Old Jory's boots"); L('PANCHAM', 19, 38, 'stands', face='up', why="at Ilo and Mattie's step")
L('PIDOVE', 45, 33, 'stands', face='up', why='the one Gran Osk was bending to. It flew, and it came back'); L('HOUNDOUR', 26, 35, 'sleeps', face='right', why='by the sofa and the bucket. The fire is out'); L('LITWICK', 9, 13, 'stands', face='right', why='on its corner. It is the only light on Shadow Row')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
