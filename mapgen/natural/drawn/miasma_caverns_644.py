"""Miasma Caverns (644).

ONE SENTENCE   This is the underneath of the bog: it comes in through the roof, and it eats what it lands on, and then it breathes out.
THE BIG THING  The lip.  All of the mire that gets this far runs across one shelf of rock, splits round the only piece of it that's still there to stand on, and goes over the edge in two falls.  You come in at
               the bottom and look up at it.
WHO            Whatever can breathe it, and the further in you go the more they like it.
SMALL PLACES   1. the last good air: a brazier, a bench, and people who've changed their minds   2. Vane's table, forty samples and a space   3. Grubb's camp   4. the hole in the roof, and everything it's
               ever dropped, and who gets first pick   5. the bubble, a cave nobody's breathed in, and what grew there because of it
THE AIR        Pale stone at the bottom, ferns, and lamps that are lit.  Green stone from the lip up, and a lamp here and there, round the wheels.  Past the gas the stone's gone black and the lamps have been out for years, and it
               goes on down the stair, because it's heavier than you are.
0 the way in, 2 the shelf."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 55, 51
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); X = lambda *p: d.area('#', *p); Q = lambda k, *p: d.area(k, *p, on='.')
# ---- where the mere got in by the back door, and the hall it left
R((-1, 41), (5, 40), (8, 38), (14, 38), (20, 37), (37, 37), (37, 43), (35, 46), (31, 47), (30, 52), (25, 52), (24, 49), (20, 49), (17, 46), (12, 45), (5, 45), (-1, 44)); X((-1, 39), (3, 39), (3, 41), (-1, 41)); X((-1, 44), (3, 44), (3, 46), (-1, 46))
d.area('%', (3, 47), (6, 45), (11, 44), (15, 45), (17, 47), (18, 49), (13, 50), (4, 50))
# ---- the west gallery: two bells the drip made, and the neck between them
R((6, 20), (7, 17), (11, 17), (14, 19), (13, 23), (11, 25), (14, 26), (17, 28), (17, 38), (5, 38), (5, 29), (7, 26), (6, 23))
# ---- the island in the middle, that everything goes round
R((18, 28), (20, 24), (23, 23), (32, 23), (35, 25), (37, 29), (37, 38), (18, 38))
# ---- the east terrace
R((39, 22), (42, 19), (48, 19), (50, 22), (49, 26), (50, 29), (49, 32), (46, 34), (43, 36), (43, 38), (39, 38), (38, 30))
# ---- past the gas
R((20, 18), (20, 12), (22, 11), (25, 11), (25, 5), (30, 5), (31, 8), (34, 10), (34, 18)); R((41, 17), (38, 12), (40, 8), (44, 6), (48, 7), (50, 11), (48, 17))
# ---- the water: in through the roof, along the shelf, round the island, over the lip
d.area('~', (16, 9), (19, 9), (20, 12), (21, 14), (22, 17), (28, 17), (34, 17), (36, 13), (38, 12), (39, 15), (43, 16), (47, 16), (51, 14), (52, 18), (50, 20), (42, 20), (39, 22), (37, 23), (34, 23), (21, 23), (19, 26), (15, 26), (14, 20), (15, 14))
d.run('~', 3, (17, 24), (17, 39)); d.area('~', (15, 24), (19, 24), (18, 29), (16, 29)); d.run('~', 3, (37, 22), (37, 32), (39, 35), (39, 40)); d.area('~', (36, 38), (48, 38), (52, 41), (51, 47), (45, 50), (38, 48), (36, 43)); d.area('~', (14, 38), (19, 38), (19, 40), (17, 41), (15, 40))
d.g[0:10, 16:19] = '~'; d.g[31:34, 16:19] = '~'; d.g[31:34, 36:39] = '~'; d.g[16:20, 43:46] = '~'; d.g[36:39, 16:19] = '~'; d.g[38:41, 15:20] = '~'; d.g[40, 15] = d.g[40, 19] = '.'; d.g[36:39, 38:41] = '~'; d.g[36:38, 41] = '.'
d.g[17:23, 26:29] = '.'                                                                                  # one piece of the shelf it hasn't eaten yet: the way over, when the gas lets you
for y, a, b in ((31, 15, 19), (32, 15, 19), (33, 15, 19), (31, 35, 39), (32, 35, 39), (33, 35, 39)): d.g[y, a] = d.g[y, b] = '.'
for x in (43, 44, 45): d.g[15, x] = d.g[20, x] = '.'
X((20, 39), (24, 39), (24, 41), (20, 41)); d.g[38:41, 14] = '.'; d.g[41, 19:24] = '.'                          # a lump the lake left, with a hole in it
floor = d.g != '#'
# ---- what's been let in, what's been walked on, and what the gas has done to the floor
S = lambda k, w, *p: d.run(k, w, *p, on='.')
S('_', 3, (27, 52), (27, 46), (25, 42.5), (19, 43)); S('_', 2, (21, 43), (16, 42.5), (12, 42), (8, 43)); S('_', 3, (6, 42), (-1, 42)); S('_', 3, (27, 46), (30, 42), (34.5, 39)); Q('_', (21, 42), (27, 40), (32, 41), (31, 46), (25, 47)); Q('_', (19, 30), (24, 27), (31, 27), (36, 30), (36, 34), (34, 36), (22, 36), (19, 34)); S('_', 2, (8, 23), (9, 26), (12, 30), (15, 32)); S('_', 2, (40, 32), (44, 30), (44, 26))
Q('=', (26, 16), (22, 15), (21, 13), (23, 12), (25, 9), (25, 5), (30, 5), (31, 8), (30, 11), (32, 13), (31, 15), (29, 17), (29, 23), (32, 23), (33, 25), (30, 26), (28, 25), (25, 27), (22, 25), (24, 24), (26, 23)); Q('=', (7, 17), (11, 17), (13, 19), (11, 20), (8, 19)); Q('=', (47, 19), (51, 22), (50, 26), (48, 24)); Q('=', (8, 39), (10, 37), (15, 37), (15, 41), (12, 41), (11, 40))
COVER = d.text()
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Dyed(W, H, 58, rock('moss'), "0-50| 0", COVER, {}, water=('auto', 'Lock Water', 'pf'), pond=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'S_floorpatch_'), ('patch', 'L_floorpatch_')], steps='moss', ground=G4, ease=False)
# ---- the lip
edge(h, 2, (0, 32), (5, 34), (8, 35), (12, 36), (41, 36), (45, 35), (48, 33), (51, 31)); edge(h, 1, (0, 33), (4, 35), (7, 36), (11, 37), (42, 37), (46, 36), (49, 34), (52, 32)); low = h.ht.copy()
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
# ---- how much of the roof is left: thick where it's dry, one line of it where it's been dripped through
top = np.full((H, W), 4)
def lift(v, *p):
    c = Canvas(W, H, '.'); c.area('#', *p); top[c.g == '#'] = v
lift(7, (13, -2), (36, -2), (36, 4), (31, 10), (13, 11)); lift(5, (36, -2), (57, -2), (57, 4), (36, 8)); lift(6, (-2, 12), (13, 12), (13, 20), (3, 18), (-2, 20)); lift(3, (44, 18), (57, 16), (57, 32), (48, 34)); lift(3, (13, 15), (20, 22), (18, 30), (12, 26)); lift(3, (-2, 45), (40, 44), (40, 53), (-2, 53))
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, np.maximum(top, low[iy, ix] + 1))); h.ht[0:10, 14:21] = np.array([7, 7, 7, 7, 7, 7, 6, 5, 4, 3])[:, None]; h.ht[39:41, 20:24] = 1; h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
BONE = (low[iy, ix] == 0) & ~floor | h.box(0, 34, 5, 50) | h.box(8, 34, 9, 37) | h.box(23, 36, 25, 37) | h.box(30, 36, 30, 37) | h.box(43, 36, 45, 38)      # limestone: where the air's still good, and where it runs down the lip and sets
GAS = (iy < 18) & (ix > 18) & (ix < 36) & ~floor & h.box(19, 0, 54, 18); h.dyed = [(BONE, 'bone'), (GAS, 'night')]
# ---- the rest of the hill, that nothing's got to yet
deep = far - (np.maximum(top, low[iy, ix] + 1) - low[iy, ix]) - 1
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (deep > 0)):
        if (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('S_m%d%s' % (min(3, (int(deep[y, x]) - 1) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.flight(34, 36, 2, 2, 'moss')
# ---- what people put in: three wheels, a lever, a console to say sorry to, and three beds that were going to get it clean
for n, x, y in (('cv_pump', 24, 28), ('cv_pump', 29, 28), ('cv_pump', 9, 21), ('cv_pump', 44, 24), ('wr_dial', 27, 24)): h.put(n, x, y)
for k, (x, y) in enumerate(((46, 21), (46, 26), (46, 30))):                                                       # the first took what it was given, the second cracked, and the third's so clean there's nothing in it
    for i in range(3):
        for j in range(2):
            e = ('n' if j == 0 else 's') + 'we'[i // 2] * (i != 1); m = np.zeros((4, 5), bool); m[1:3, 1:4] = True; t = RC.vauto('pf', 'Lock Water', 0) + int(shapes(m)[j + 1, i + 1]) if k == 0 else K.P1('L_floorpatch_%02d' % shapes(m)[j + 1, i + 1]) if k == 1 else K.P1('brine_' + e)
            h.raws += [(0, x + i, y + j, G4[0][0]), (1, x + i, y + j, t), (2, x + i, y + j, 0)]
for n, x, y in (('fw_brazier', 22, 43), ('pf_signpost', 24, 45), ('pf_logbench', 20, 45), ('hb_keg', 23, 47), ('pf_stonebench', 30, 45), ('cv_lamp_on', 32, 43), ('cv_lamp_on', 7, 39), ('cv_lamp_on', 24, 47),               # the last good air
                ('lm_desk', 25, 39), ('hb_boxes', 32, 40), ('hb_keg', 29, 38), ('hb_keg', 30, 38), ('hb_keg', 31, 38), ('mn_tea', 32, 38),                                          # samples one to forty
                ('wr_firering', 8, 29), ('pf_logbench', 6, 28), ('hb_boxes', 7, 31), ('hb_keg', 11, 31), ('cv_lamp_on', 13, 27),                                                    # Grubb's camp
                ('cv_lamp_on', 21, 28), ('cv_lamp_on', 33, 28), ('cv_lamp_off', 24, 23), ('cv_lamp_off', 40, 27), ('cv_lamp_off', 23, 13), ('cv_lamp_off', 31, 7), ('cv_lamp_off', 45, 28), ('cv_tools', 32, 25), ('df_sluice', 49, 24), ('hb_barrel2', 43, 22),
                ('cv_drift', 19, 11), ('cv_drift', 20, 14), ('nt_log', 14, 24), ('cv_wrack', 21, 13), ('cv_wrack', 14, 22), ('hb_boat3', 44, 43), ('hb_posts2', 41, 41), ('cv_drift', 40, 45), ('S_stal', 15, 40), ('lm_junk1', 13, 40), ('lm_junk0', 12, 39), ('E_rubble0', 13, 39), ('E_rubble1', 14, 39), ('cv_wrack', 11, 40),        # what's come through the roof
                ('cs_wrock0', 16, 25), ('cs_wrock1', 18, 28), ('cs_wrock2', 37, 26), ('cs_wrock0', 38, 28), ('cs_wrock1', 22, 19), ('cs_wrock2', 32, 20), ('cs_wrock0', 40, 18), ('cs_wrock1', 49, 41), ('cs_wrock2', 38, 43), ('cs_wrock0', 47, 46), ('cs_wrock1', 17, 13), ('cs_wrock0', 7, 47), ('cs_wrock2', 14, 47),
                ('S_stal', 6, 24), ('S_stal', 13, 18), ('S_stal', 5, 33), ('S_stal', 13, 32), ('S_stal', 20, 25), ('S_stal', 34, 25), ('S_stal', 40, 21), ('S_stal', 41, 28), ('S_stal', 35, 41), ('S_stal', 31, 47), ('S_stal', 19, 46), ('S_stal', 3, 38),
                ('L_stal', 21, 13), ('L_stal', 33, 11), ('L_stal', 32, 14), ('L_stal', 29, 8),
                ('cr_green_c', 25, 16), ('cr_green_e', 23, 15), ('cr_green_c', 30, 16), ('cr_green_t', 31, 14), ('cr_green_c', 32, 23), ('cr_green_c', 23, 24), ('cr_green_c', 6, 18), ('cr_green_c', 49, 28), ('cr_purple_e', 30, 5), ('cr_purple_c', 24, 6),
                ('cr_purple_t', 40, 9), ('cr_teal_t', 42, 6), ('cr_green_t', 46, 6), ('cr_purple_e', 48, 9), ('cr_teal_e', 49, 11), ('cr_green_e', 39, 12), ('cr_teal_c', 41, 8), ('cr_purple_c', 45, 7), ('cr_green_c', 48, 13), ('cr_teal_c', 47, 14), ('cr_purple_c', 41, 14), ('cr_clear_t', 47, 7), ('cr_clear_e', 41, 11), ('cr_clear_c', 46, 13),   # the bubble
                ('cv_shelf', 6, 27), ('cv_fung0', 11, 18), ('cv_fung0', 7, 34), ('cv_fung0', 14, 29), ('cv_fung1', 42, 34), ('cv_fung0', 20, 24), ('cv_fung0', 34, 31), ('S_rubble0', 28, 39), ('S_rubble1', 33, 41), ('S_rubble0', 12, 21), ('S_rubble1', 42, 30), ('S_rubble0', 22, 27), ('S_rubble1', 31, 27), ('S_rubble0', 10, 43),
                ('nt_fern1', 25, 49), ('nt_fern1', 30, 48), ('nt_fern1', 29, 50), ('nt_fern1', 32, 46), ('nt_fern1', 23, 49), ('nt_fern1', 1, 41), ('nt_fern1', 3, 43), ('nt_fern1', 5, 44), ('nt_fern1', 6, 40), ('ak_fern', 33, 45), ('ak_fern', 19, 48)): h.put(n, x, y)
for x, y in ((27, 8), (25, 12), (29, 13), (23, 20), (31, 19), (33, 22), (47, 19), (40, 17)): h.put('fw_smoke_a', x, y)
for x, y in ((16, 38), (18, 39), (38, 38), (40, 39), (16, 10), (18, 11)): h.put('lm_steam0', x, y)                   # spray
h.raws += [(z, x, y, t) for x, k in ((26, 0), (27, 1), (28, 2)) for y in (5, 6) for z, t in ((0, K.P1('L_m3a')), (1, 505 if y == 5 else 0), (2, K.P1('st_slate%d' % k) if y == 6 else 0))]     # down
# ---- who breathes it
L = h.life
L('NIDORINA', 21, 46, 'sleeps', why='as near the brazier as you can get'); L('NIDORINO', 29, 44, 'stands', face='down', why='is waiting for her, outside, where the air is; this is as far outside as she will go')
L('MURKROW', 10, 39, 'stands', face='right', why='the big one\'s; it brings him things that came through the roof'); L('MURKROW', 13, 42, 'stands', face='up', why='the big one\'s; it did not bring anything, and hopes that has not been noticed')
L('SKRELP', 7, 48, 'swims', [(12, 48)], why='being a bit of weed'); L('MAREANIE', 16, 46, 'swims', [(15, 47)], why='following a bit of weed'); L('POLIWAG', 11, 45, 'swims', [(12, 46), (9, 46)], why='came in from the mere by the wrong door and is not sorry')
L('ZUBAT', 9, 38, 'flies', [(20, 41), (33, 44), (26, 47)], why='this is its front door as well'); L('PORYGON', 29, 39, 'stands', face='left', why='Vane\'s; does the numbers, and does not have to breathe', turns=False)
L('BOLDORE', 6, 29, 'stands', face='right', why='Grubb\'s; it does not breathe either, and cannot see what he is complaining about'); L('FOONGUS', 7, 25, 'stands', face='down', why='is a ball somebody dropped; is right next to one, for comparison')
L('PARAS', 11, 19, 'grazes', why='on the ones that glow'); L('PARAS', 9, 32, 'grazes', why='on the ones that glow')
L('CROAGUNK', 20, 32, 'stands', face='left', why='spits in it, and watches it go over'); L('GOLBAT', 24, 26, 'flies', [(38, 24), (44, 18), (30, 21)], why='works the wheels, when somebody is stuck at one')
L('WHIRLIPEDE', 41, 31, 'walks', [(44, 29), (42, 24)], why='goes round the pump like it was told to'); L('TRUBBISH', 47, 27, 'stands', face='left', why='has moved into the bed that cracked'); L('TRUBBISH', 44, 27, 'stands', face='right', why='wants to')
L('KOFFING', 30, 19, 'flies', [(23, 21), (34, 18)], why='filling up'); L('KOFFING', 24, 18, 'flies', [(31, 21), (22, 15)], why='full'); L('HAUNTER', 30, 11, 'flies', [(25, 14), (29, 8)], why='the lamps are out because it blew them out')
L('GLIMMET', 43, 7, 'stands', face='down', why='got in when it was a pebble; nobody else ever has', turns=False)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
