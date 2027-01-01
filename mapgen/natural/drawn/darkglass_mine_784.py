"""The Darkglass Mine (784).
ONE SENTENCE   They found one black vein, and they've been walking along it for two hundred years.
THE BIG THING  The vein.  It comes in under the south wall as wide as a road, runs up the middle of the mine, goes under the sump, comes out at the foot of the stair and goes on up the north wall into the dark, and every
               drift and prop and rail in the place has gone after it.  Whoever's locked the doors has locked them across it.
WHO            Who works here and hasn't been told to stop; and who's moved in since the lamps went out.
SMALL PLACES   1. the camp, that's the only light left   2. the pump, and who's on it   3. the cutting floor, with the slabs stood on edge   4. the side drift the Durant are robbing
A crystal by a lamp's lit; where they've shot the lamp it's gone out.  And you can follow the cable from each lever to its door.
0 the sump, 3 the floor, 7 the north gallery, up a stair; then rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 56, 50
d = Canvas(W, H, '#'); A = d.area
# ================================ the sump.  It was cut, not worn: the sides are straight
A('o', (28, 23), (37, 23), (37, 29), (35, 30), (35, 35), (39, 38), (39, 44), (36, 46), (31, 46), (30, 41), (28, 37))
# ================================ west: the room with the breaker, the hall up the vein, the drift in from Cragholm
A('.', (8, 27), (13, 27), (13, 26), (15, 26), (15, 30), (18, 30), (18, 29), (28, 29), (28, 37), (29, 38), (29, 41), (28, 42), (27, 47), (18, 47), (18, 40), (14, 40), (14, 39), (11, 39), (11, 36), (14, 36), (14, 35), (17, 35), (17, 34), (9, 33), (7, 31), (7, 28))
A('#', (17, 31), (23, 31), (23, 34), (17, 34)); A('.', (21, 45), (24, 45), (24, 51), (21, 51))
# ---- east: round the head of the sump, and down the far side
A('.', (24, 20), (41, 20), (44, 22), (48, 23), (49, 27), (49, 33), (47, 37), (45, 40), (39, 40), (39, 37), (35, 34), (35, 30), (37, 29), (37, 23), (24, 23))
# ---- north, up the stair
A('.', (16, 9), (37, 9), (37, 13), (35, 17), (20, 17), (16, 15)); A('.', (25, 8), (31, 8), (31, 10), (25, 10)); A('#', (14, 11), (18, 11), (18, 13), (14, 13))
# ================================ the vein
V = Canvas(W, H, '.'); V.area('v', (18, 51), (26, 51), (27, 44), (29, 38), (32, 31), (34, 25), (32, 20), (31, 14), (33, 8), (33, 0), (26, 0), (25, 8), (24, 14), (25, 20), (27, 25), (25, 31), (21, 36), (20, 44)); vein = V.g == 'v'
d.g[vein & (d.g == '.')] = '_'
d.run('=', 2, (12, 37), (18, 37.5), (20, 40), on='.'); d.run('=', 2, (36, 32), (41, 30), (44, 27), (42, 23), (36, 21.5), on='.'); A('+', (15, 30), (18, 30), (18, 32), (15, 31)); A('+', (16, 9), (19, 9), (19, 10), (17, 11), (16, 10)); A('+', (16, 13), (18, 13), (18, 14), (16, 15)); A('+', (33, 9), (37, 9), (36, 11)); A('+', (19, 34), (22, 34), (22, 35), (20, 36))
G = d.g.copy(); G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(W, H, 57, rock('rust'), "0-49| 0", d.text().replace('o', '#'), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'gd_floor_'), ('patch', 'L_floorpatch_'), ('patch', 'E_floorpatch_')], steps='rust', ground=G4, hedge='night', ease=False)
yy, xx = np.mgrid[0:H, 0:W]; pit = G == 'o'; land = ~pit & (G != '#'); up = G == '#'; low = np.where((yy < 18) & land, 7, 3)
iy, ix = ND.distance_transform_edt(~land, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~land, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(land, low, np.where(pit, np.maximum(0, 3 - far), np.minimum(low[iy, ix] + far, low[iy, ix] + 3)))
dam = pit & (yy >= 30) & (yy <= 34); h.ht[dam] = np.maximum(h.ht[dam], 2 - np.maximum(0, abs(yy[dam] - 32) - 1))                                # the grate goes along the top of a wall they left standing
h.ridges = True
def ease():
    while True:
        p = np.pad(h.ht, 1, mode='edge'); m = ND.minimum_filter(p, size=3)[1:-1, 1:-1] + 1
        if (h.ht <= m).all(): return
        h.ht = np.minimum(h.ht, m)
ease(); h.wild[:] = False; h.rocky = up | pit; h.wet = pit & (h.ht == 0)
out = ND.distance_transform_cdt(np.pad(~(land | pit), 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
DOORS = [(16, 8), (34, 8), (16, 12), (22, 28), (16, 29), (20, 33)]
def late(L, was=h.late):
    lo = h.F['rock']['nw']; R = h.pieces
    for y, x in np.argwhere(h.rocky | land):
        if vein[y, x]:
            for z in (0, 1):
                if lo <= L[z, y, x] < lo + 48: L[z, y, x] += K.STAMPS['rk_basalt']['layers'][1][0][0] - lo                            # the vein goes through the rock as well
        if up[y, x] and ((x, y) not in R or out[y, x] > 4): L[1:, y, x] = 0; L[0, y, x] = K.P1('L_m%d%s' % (min(3, max(0, int(out[y, x]) - 4)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))
    was(L)
    for y, x in np.argwhere(h.rocky & ~h.wet & (L[2] == 0)): L[2, y, x] = 0 if (x, y) in DOORS else 505                                 # nobody climbs along the sides of the sump
h.late = late
h.keep(784, (27, 31, 35, 33), (25, 16, 28, 20))                                                                # the grate and the stair, tile for tile
for x, y in DOORS: h.raws += [(1, x, y, 0), (2, x, y, 0)]                                                      # and there's a way in at each
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
def cr(colour, *at):
    """a crystal: t tall, e a small one, c a cluster; y is the row it stands on"""
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
def shot(*at):
    """a lamp, and what's left of the glass"""
    for x, y in at: h.put('cv_lamp_off', x, y - 1); h.tile('mn_shards', (x + 1, y))
# ================================ the line: in from Cragholm, round, and out to the headframe
for x in range(10, 18): h.put('cv_rail_h', x, 37)
for y in range(38, 43): h.put('cv_rail_v', 18, y)
P(('cv_rail_sw', 18, 37), ('cv_rail_ne', 18, 43), ('cv_rail_h', 19, 43), ('cv_rail_h', 20, 43), ('cv_rail_h', 21, 43), ('cv_rail_sw', 22, 43)); [h.put('cv_rail_v', 22, y) for y in range(44, 50)]
P(('cv_cart', 20, 43), ('cv_frame', 21, 46), ('pf_signpost', 19, 45), ('hb_boxes', 18, 45))
# ================================ the camp
P(('wr_tent_w', 24, 43), ('cv_lamp_on', 24, 40), ('cv_lamp_on', 27, 40), ('wr_firering', 22, 41), ('hb_keg', 27, 44), ('cv_tools', 19, 41)); cr('clear', ('e', 27, 38), ('c', 19, 44), ('c', 26, 37)); cr('yellow', ('c', 20, 41))
# ---- the pump
P(('cv_pump', 25, 34), ('hb_barrel', 27, 34))
# ================================ west: the breaker, and its cable all the way to its door
P(('lm_gen', 11, 27), ('lm_gearbox', 10, 30), ('lm_gearbox', 26, 30)); h.put('lm_cable_v', 10, 29); [h.put('lm_cable_h', x, 30) for x in range(11, 26)]
shot((8, 29), (13, 32)); cr('grey', ('t', 7, 29), ('c', 8, 32), ('e', 14, 33), ('c', 12, 27), ('e', 19, 30), ('c', 24, 33), ('c', 24, 29), ('e', 17, 39))
P(('hb_boxes2', 11, 32), ('cv_tools', 9, 31))
# ================================ east: the lever, and its cable, by way of the cutting floor
[h.put('lm_cable_h', x, 21) for x in range(29, 43)]; [h.put('lm_cable_v', 43, y) for y in (22, 23, 24)]; P(('lm_gearbox', 43, 21), ('lm_gearbox', 43, 25), ('lm_cable_h', 44, 25))
P(('hb_crane', 38, 23), ('hb_crates4', 38, 20), ('hb_tables', 44, 27), ('wr_glasssled', 40, 26), ('cv_tools', 47, 24), ('cv_frame', 36, 29))
def slab(x, y):
    """three squares of the vein, cut out of it: the load off the sled, without the sled"""
    h.raws += [(z, x + i, y, l[1][i]) for z, l in enumerate(K.STAMPS['wr_glasssled']['layers']) for i in range(3) if l[1][i]]
slab(46, 28); slab(46, 29)                                                                                    # two on top of each other, and one on the sled under the crane
h.put('L_stal', 47, 25)                                                                     # and what splits off the ends
shot((41, 23), (45, 31), (38, 35), (43, 36)); cr('grey', ('t', 48, 25), ('t', 48, 32), ('e', 47, 34), ('t', 46, 37), ('e', 41, 38), ('c', 38, 29), ('c', 45, 33), ('c', 40, 35), ('e', 32, 20), ('c', 24, 21), ('t', 36, 20), ('c', 44, 23), ('t', 40, 39))
P(('hb_boxes', 42, 30), ('lm_arclamp', 41, 28)); h.tile('L_rubble0', (44, 35), (40, 27), (37, 32), (12, 30), (23, 45)); h.tile('L_rubble1', (45, 29), (42, 33), (30, 22), (9, 29), (20, 35), (46, 27))
# ================================ north: the mouth, and the one light they've left on, which is theirs
P(('pf_minemouth', 26, 5), ('lm_arclamp', 30, 8), ('lm_gen', 22, 8), ('lm_cables', 24, 9), ('lm_cables', 25, 9), ('hb_boxes2', 32, 9), ('cv_post', 24, 14), ('cv_post', 29, 14)); shot((20, 10), (33, 14), (21, 16))
cr('grey', ('t', 23, 12), ('t', 32, 10), ('t', 31, 15), ('c', 32, 14), ('e', 35, 12), ('t', 19, 16)); h.tile('wr_bones0', (17, 9), (18, 10)); h.tile('wr_bones1', (17, 10)); h.tile('cv_hole', (18, 14)); h.tile('L_rubble0', (19, 14), (28, 12)); h.tile('L_rubble1', (19, 13), (34, 10))
# ================================ who hasn't been told
L = h.life
L('MACHOKE', 24, 36, face='right', why='keeps the sump down; nobody has told it the shift is over'); L('CHARJABUG', 27, 42, face='up', why='is what the emergency lamps run on')
L('GOLURK', 33, 20, face='down', why='holds the roof up, and has since the first prop was cut'); L('ROLYCOLY', 18, 39, 'walks', [(18, 42), (18, 38)], why='goes up and down its bit of the line')
L('DURANT', 23, 14, 'walks', [(20, 14), (23, 14)], why='takes the vein away, a chip at a time'); L('DURANT', 24, 13, face='right', why='cutting the next'); L('DURANT', 18, 15, face='up', why='seeing it down the hole')
# ================================ who came with the ones who shot the lamps
L('HOUNDOUR', 40, 30, face='left', why='the officer\'s; watches the grate'); L('MAGNEMITE', 24, 10, face='left', why='on the generator, for the current'); L('MAGNEMITE', 22, 11, face='up', why='on the generator, the other side')
# ================================ and who's moved in since
L('DEINO', 42, 34, 'grazes', why='never needed the lamps; goes by walking into things'); L('ZUBAT', 40, 37, 'flies', [(46, 34), (40, 30), (40, 37)], why='likes it better now'); L('ZUBAT', 30, 24, 'flies', [(34, 28), (30, 28), (30, 24)], why='over the sump')
L('DRILBUR', 45, 35, face='down', why='has started a drift of its own'); L('MAWILE', 26, 32, face='down', why='has seen somebody in the glass')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
