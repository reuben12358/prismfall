"""The Darkglass Mine, B1F (785).
ONE SENTENCE   They got to the end of the vein, and it's a room, and it's warm.
THE BIG THING  The gallery.  Upstairs the glass was a road; here it comes in under the lift no wider than that, goes down under the water, comes up the other side, and at the top of the stair there isn't anything else: the
               floor's glass and so are the walls.  There's something alight underneath, and you can see it through the cracks.
WHO            Everybody's leaving.  Whatever can walk is on its way to the lift, and nobody's told them to; whatever can't is making for the warm.  And there's whoever the Directorate brought, who's been told to stay.
SMALL PLACES   1. the drowned drift: the rails go down into the water, and the props go on without them   2. the cutting, black on both sides, with the bulkhead in the mouth of it   3. the five lamps somebody has shot, in
               order   4. where the roof came in on the old line
0 the water and the landings, 3 the relay's shelf and the east gallery, 7 the glass."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 56, 50
d = Canvas(W, H, '#'); A = d.area; yy, xx = np.mgrid[0:H, 0:W]
# ================================ the water.  It's level with the south shore, and that's the only shore it has
A('o', (17, 27), (24, 27), (26, 26), (36, 26), (36, 33), (34, 35), (34, 39), (20, 39), (19, 38), (16, 37), (16, 29))
# ================================ the way in, and the shore
A('.', (24, 43), (31, 45), (33, 46), (33, 48), (30, 48), (30, 51), (25, 51), (25, 48), (23, 47), (21, 44), (10, 44), (6, 43), (5, 41), (6, 36), (6, 35), (16, 35), (16, 37), (19, 37), (20, 38), (20, 39), (23, 39), (23, 38), (26, 38), (26, 39), (29, 39), (29, 43)); A('.', (28, 38), (30, 38), (30, 41), (28, 41))
A('o', (20, 36), (23, 36), (23, 39), (20, 39)); A('o', (26, 36), (28, 36), (28, 39), (26, 39)); A('.', (23, 41), (30, 41), (30, 48), (25, 48)); A('o', (30, 41), (34, 41), (34, 45), (30, 45)); A('#', (5, 38), (9, 38), (9, 41), (5, 41))
# ---- the relay's shelf
A('.', (8, 28), (12, 28), (13, 30), (13, 33), (7, 33), (7, 30))
# ---- the cutting, and the landing at the far end of it
A('#', (33, 33), (39, 33), (39, 38), (33, 38)); A('#', (34, 41), (39, 41), (39, 47), (34, 47)); A('.', (33, 38), (40, 38), (40, 41), (33, 41)); A('.', (39, 38), (47, 38), (49, 40), (48, 43), (44, 44), (41, 43), (39, 42))
# ---- the east gallery, and the way back round to the stair
A('.', (24, 20), (45, 20), (48, 23), (50, 27), (50, 32), (48, 35), (39, 35), (39, 23), (24, 23))
# ================================ the glass
A('.', (12, 10), (17, 10), (19, 8), (24, 7), (31, 7), (33, 10), (35, 10), (36, 9), (40, 10), (42, 9), (46, 9), (46, 14), (42, 15), (39, 16), (17, 16), (14, 15.6), (12, 14)); A('#', (42, 11), (45, 11), (45, 13), (42, 13))
V = Canvas(W, H, '.'); V.area('v', (24, 51), (31, 51), (31, 46), (33, 44), (40, 45), (40, 33), (37, 27), (36, 21), (41, 19), (46, 17), (50, 14), (52, 10), (52, 0), (5, 0), (6, 11), (9, 15), (15, 17), (21, 18), (24, 22), (24, 27), (17, 31), (17, 36), (22, 40), (24, 45)); vein = V.g == 'v'
G = d.g.copy(); d.g[vein & (d.g == '.')] = '_'
A('+', (6, 35), (11, 35), (11, 36), (9, 37), (6, 36)); A('+', (5, 41), (10, 41), (9, 43), (6, 43)); d.g[G == '#'] = '#'
d.run('=', 2, (40, 39.5), (43, 39), (42.5, 33), (43, 28), (45, 25), (42, 22), (33, 21.5), on='.')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(W, H, 57, rock('rust'), "0-49| 0", d.text().replace('o', '#'), {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'gd_floor_'), ('patch', 'L_floorpatch_'), ('patch', 'E_floorpatch_')], steps='rust', ground=G4, hedge='night', ease=False)
pit = G == 'o'; land = ~pit & (G != '#'); up = G == '#'
low = np.zeros((H, W), int); low[:34, :16] = 3; low[:36, 33:] = 3; low[:24] = 3; low[:18] = 7
iy, ix = ND.distance_transform_edt(~land, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~land, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(land, low, np.where(pit, 0, np.minimum(low[iy, ix] + far, low[iy, ix] + 3))); h.ridges = True
def ease():
    while True:
        p = np.pad(h.ht, 1, mode='edge'); m = ND.minimum_filter(p, size=3)[1:-1, 1:-1] + 1
        if (h.ht <= m).all(): return
        h.ht = np.minimum(h.ht, m)
ease(); h.wild[:] = False; h.rocky = up | (pit & (h.ht > 0)); h.wet = pit & (h.ht == 0)
STEPS_AT = [(11, 32, 3, 3), (41, 35, 3, 3)]; on = np.zeros((H, W), bool)
for x, y, w, n in STEPS_AT: h.flight(x, y, w, n, 'rust'); on[y:y + n, x:x + w] = True
DOORS = [(44, 8), (33, 9), (43, 12), (8, 34), (7, 40)]
out = ND.distance_transform_cdt(np.pad(~(land | pit), 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
def late(L, was=h.late):
    lo = h.F['rock']['nw']; R = h.pieces
    for y, x in np.argwhere(h.rocky | land):
        if vein[y, x]:
            for z in (0, 1):
                if lo <= L[z, y, x] < lo + 48: L[z, y, x] += K.STAMPS['rk_basalt']['layers'][1][0][0] - lo                            # the vein goes through the rock as well
        if up[y, x] and not on[y, x] and ((x, y) not in R or out[y, x] > 4): L[1:, y, x] = 0; L[0, y, x] = K.P1('L_m%d%s' % (min(3, max(0, int(out[y, x]) - 4)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))
    was(L)
    for y, x in np.argwhere(h.rocky & ~h.wet & ~on & (L[2] == 0)): L[2, y, x] = 0 if (x, y) in DOORS else 505            # nobody climbs round the edge of the water
    for y in (32, 33, 34): L[:, y, 10] = L[1, y, 10], K.P1('lm_cable_v'), 505
h.late = late
h.keep(785, (29, 38, 38, 40), (25, 16, 29, 20))                                                                # the grate and the stair, tile for tile
for x, y in DOORS: h.raws += [(1, x, y, 0), (2, x, y, 0)]                                                      # and there's a way in at each
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
def cr(colour, *at):
    """a crystal: t tall, e a small one, c a cluster; y is the row it stands on"""
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
def shot(name, *at):
    """a lamp, by its foot, and what's left of the glass"""
    for x, y in at: h.put(name, x, y - K.STAMPS[name]['h'] + 1); h.tile('mn_shards', (x + 1, y))
def wade(name, x, y):
    """something standing in the water, over it"""
    h.raws += [(2, x + i, y + j, t) for l in K.STAMPS[name]['layers'] for j, row in enumerate(l) for i, t in enumerate(row) if t]
# ================================ the drowned drift: down the shore, in, and on under the hill
for x in range(10, 18): h.put('cv_rail_h', x, 43)
P(('cv_rail_nw', 18, 43)); [h.put('cv_rail_v', 18, y) for y in range(37, 43)]
for y in (34, 31, 28): wade('cv_frame', 17, y)
for x, y in ((25, 31), (28, 32), (33, 30), (34, 28), (24, 28)): wade('L_stal', x, y)                    # and the glass, that's under all of it, and comes up where it likes
h.raws += [(z, 18, y, (0, K.P1('cv_pit0'), 505)[z]) for y in (25, 26) for z in (0, 1, 2)]
P(('cv_cart', 12, 43), ('cv_tools', 20, 40))
# ================================ the camp at the foot of the lift
P(('pf_signpost', 24, 46), ('cv_lamp_on', 22, 42), ('cv_lamp_on', 29, 42), ('hb_boxes', 31, 45), ('hb_keg', 30, 43)); cr('clear', ('c', 23, 45), ('c', 21, 43))
# ================================ the relay on its shelf, and its cable: down the face of the rock, along the shore and in under the grate
P(('lm_gen', 8, 28), ('lm_rack', 12, 29))
for y in (31, 35, 36, 37, 38): h.put('lm_cable_v', 10, y)
h.put('lm_gearbox', 10, 39); [h.put('lm_cable_h', x, 39) for x in range(11, 29)]
shot('cv_lamp_off', (15, 36), (7, 37), (20, 42)); cr('grey', ('t', 6, 36), ('c', 14, 36), ('e', 14, 39), ('c', 9, 38), ('t', 6, 43), ('c', 8, 43), ('e', 22, 40), ('e', 7, 31), ('c', 12, 31))
# ================================ the cutting, and the far landing
P(('L_stal', 39, 41), ('L_stal', 40, 37), ('x_boulder_basalt', 46, 41)); h.tile('wr_bones0', (47, 39), (44, 42)); h.tile('wr_bones1', (45, 41)); cr('grey', ('e', 47, 41), ('c', 42, 42), ('c', 44, 38), ('t', 40, 42))
# ================================ the five lamps, in the order he did them; and the one he hasn't
shot('cv_lamp_off', (40, 34), (40, 31), (40, 28), (40, 25), (42, 23)); P(('cv_lamp_on', 47, 23)); cr('clear', ('t', 48, 25), ('e', 48, 27), ('c', 46, 23))
cr('grey', ('c', 41, 33), ('t', 39, 30), ('e', 39, 27), ('c', 41, 26), ('t', 39, 23), ('e', 44, 21), ('t', 49, 30), ('c', 47, 34), ('e', 49, 32), ('t', 44, 34))
P(('lm_gen', 47, 28), ('hb_boxes2', 44, 28))
for y in (22, 23, 24): h.put('lm_cable_v', 45, y)
h.put('lm_gearbox', 45, 21); [h.put('lm_cable_h', x, 21) for x in range(31, 45)]; h.put('lm_gearbox', 30, 21)
P(('L_stal', 24, 21), ('hb_crates4', 38, 20)); cr('grey', ('c', 34, 20), ('c', 25, 22))
h.tile('L_rubble0', (42, 28), (46, 31), (38, 22), (9, 36), (16, 42), (26, 44)); h.tile('L_rubble1', (44, 31), (42, 24), (27, 22), (12, 41), (22, 45), (43, 40))
# ================================ the gallery.  What's under it, and where it's got through
h.tile('gd_crack0', (22, 9), (24, 9), (26, 8), (28, 8), (30, 9), (21, 11), (23, 11), (25, 11), (27, 11), (29, 11), (31, 11), (33, 11), (24, 13), (26, 13), (28, 13), (30, 13), (26, 15), (36, 10), (17, 12), (19, 13), (35, 14), (38, 11))
h.tile('gd_crack1', (23, 9), (25, 8), (27, 9), (29, 9), (22, 11), (24, 11), (26, 12), (28, 12), (30, 11), (32, 11), (25, 13), (27, 13), (29, 13), (27, 15), (37, 10), (18, 12), (20, 13), (36, 14), (39, 11))
h.tile('wr_steam0', (22, 10), (32, 10)); h.tile('wr_steam1', (28, 9), (26, 14)); h.tile('wr_ember0', (25, 12), (29, 10)); h.tile('wr_ember1', (27, 12), (23, 10))
# ---- theirs: the instruments, the current, and the lamps they shot themselves
P(('lm_monitors', 20, 8), ('lm_gen', 22, 7), ('hb_boxes2', 37, 13), ('wr_tripod', 32, 8)); shot('cv_lamp_off', (18, 11), (31, 8), (35, 11), (40, 11), (21, 15))
# ---- the lift, and the old line, where the roof came in on it
P(('lm_lift', 14, 7), ('lm_junction', 15, 11), ('cv_rail_end', 18, 13)); [h.put('cv_rail_h', x, 14) for x in range(13, 18)]
P(('x_boulder_basalt', 12, 13), ('x_boulder_basalt', 16, 15), ('cv_shaft', 14, 12), ('cv_post', 12, 10)); h.tile('L_rubble0', (14, 14), (16, 13)); h.tile('L_rubble1', (13, 13), (17, 14))
# ---- and glass that nobody's cut
P(('L_stal', 19, 14), ('L_stal', 45, 12), ('L_stal', 23, 14)); cr('grey', ('t', 41, 12), ('e', 46, 10), ('c', 45, 14), ('e', 13, 11), ('c', 22, 15))
# ================================ on their way out
L = h.life
L('DIGLETT', 33, 22, face='right', why='on the way to the lift'); L('DIGLETT', 35, 22, face='right', why='on the way to the lift, behind the first'); L('DIGLETT', 37, 22, face='right', why='the same; it is not a thing they talk about')
L('SANDILE', 42, 29, face='down', why='on the way to the lift'); L('SANDILE', 42, 26, face='down', why='on the way to the lift, a bit slower'); L('BOLDORE', 44, 40, face='left', why='on the way to the lift since Tuesday')
L('ONIX', 28, 42, face='down', why='first here, and does not fit in the lift'); L('GOLBAT', 23, 44, 'flies', [(29, 44), (29, 40), (23, 44)], why='up and down in front of the shaft, asking')
# ================================ in the water, where they've known longer
L('WHISCASH', 22, 35, 'swims', [(31, 35), (31, 30), (22, 30), (22, 35)], why='felt it first; goes round and round'); L('EELEKTRIK', 18, 35, 'swims', [(18, 28), (18, 35)], why='up the drowned drift and back, and you can see the props go by'); L('RELICANTH', 29, 27, 'swims', [(33, 27), (29, 27)], why='has seen this happen before')
# ================================ making for the warm
L('TORKOAL', 40, 14, 'sleeps', why='has never been so comfortable'); L('SLUGMA', 36, 11, face='down', why='came up through the floor'); L('SLUGMA', 20, 11, face='right', why='came up through the floor, by the lift')
# ================================ and told to stay
L('PAWNIARD', 9, 36, face='right', why='the Bisharp\'s, waiting for the word'); L('PAWNIARD', 13, 38, face='left', why='the Bisharp\'s other one'); L('MIGHTYENA', 44, 32, face='down', why='the officer\'s; keeps looking at the lift')
L('JOLTIK', 44, 24, face='right', why='on the fuse box, for the current'); L('JOLTIK', 46, 27, face='right', why='on the generator, for the same')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
