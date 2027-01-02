"""Geode Hollow B1F (765).
ONE SENTENCE   The way in is the same shape as an agate: round, and round, and in.
THE BIG THING  The pit.  Upstairs the bands go up round you; down here they go down, violet, white, blue, to black water, and in the middle of it there's one pillar left with the heart of the place on top.  You can see
               it from the first shore you come to, and it's the last place you get to.
WHO            Whoever eats stone, whoever is stone, and what's living in what the lake upstairs has let through.
SMALL PLACES   1. the two doors with the sand coming out of them   2. what the Tyranitar did to the north gallery   3. the salt, and who's been brought to it   4. where something came through the roof
A lock's still the colour of its key: violet on the bridge, blue across the way north, green on the way in.  The banks of the pit are sheer the whole way round, and the north bridge lies along a rib, so nobody swims it.
0 the water, 1 and 2 the bands, 3 the floor; then rock for ever."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 54, 50
d = Canvas(W, H, '#'); A = d.area
# ================================ the pit, and the way the water leaves it
A('o', (17, 13), (39, 13), (39, 38), (29, 38), (15, 38), (14, 30), (14, 20)); A('o', (29, 37), (38, 37), (38, 41), (44, 51), (35, 51), (34, 45), (32, 43), (29, 42))
# ================================ the floor.  West, with its two doors, and round by the south
A('.', (8, 21), (12, 20), (14, 22), (15, 25), (15, 29), (16, 30), (16, 34), (18, 36), (21, 37), (30, 37), (30, 42), (28, 44), (28, 46), (22, 47), (19, 45), (12, 43), (7, 42), (5, 38), (6, 35), (4, 33), (4, 30), (7, 30), (6, 26))
A('.', (25, 45), (29, 45), (29, 47), (28, 47), (28, 51), (25, 51))
# ---- east
A('.', (39, 15), (47, 15), (48, 19), (50, 23), (50, 27), (48, 31), (49, 35), (51, 38), (50, 42), (47, 44), (42, 44), (39, 42), (37, 42), (37, 37), (39, 35), (39, 29), (38, 26), (38, 17))
# ---- the gate in the wall, and the north
A('.', (39, 13), (47, 13), (47, 16), (39, 16)); A('.', (22, 11), (24, 9), (29, 9), (31, 8), (37, 9), (41, 8), (47, 8), (49, 10), (49, 13), (47, 14), (23, 14)); A('.', (37, 13), (39, 13), (39, 18), (38, 18))
# ---- the middle
A('.', (23, 20), (30, 20), (32, 23), (32, 27), (30, 30), (28, 31), (25, 31), (22, 28), (22, 23))
# ---- where people have been: from the stair to the first bridge, and as far as the prism
d.run('_', 3, (26.5, 51), (26.5, 43), (28, 41), (30, 41), on='.'); d.run('_', 2, (25, 42), (17, 41), (11, 37), (10, 31), (10, 26), on='.')
# ---- the sand
A('=', (4, 30), (8, 30), (9, 32), (7, 34), (4, 33)); A('=', (11, 33), (16, 33), (17, 35), (13, 36), (11, 35))
G = d.g.copy(); G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(W, H, 57, rock('night'), "0-49| 0", d.text().replace('o', '#'), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_'), ('patch', 'E_floorpatch_')], steps='night', ground=G4, hedge='night', ease=False)
pit = G == 'o'; land = ~pit & (G != '#'); up = G == '#'
D = lambda m: ND.distance_transform_cdt(np.pad(~m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
far = D(land); h.ht = np.where(land, 3, np.where(pit, np.maximum(0, 3 - far), np.minimum(3 + far, 9)))
yy, xx = np.mgrid[0:H, 0:W]
rib = pit & (yy < 20) & (abs(xx - 26) <= 3); h.ht[rib] = np.maximum(h.ht[rib], 2 - np.maximum(0, abs(xx[rib] - 26) - 2))                     # the rib the north bridge lies along
door = (xx >= 12) & (xx <= 14) & (yy >= 30) & (yy <= 32); h.ht[door] = 4                                                                       # the stone the cellar's cut into
fall = (abs(xx - 19) <= 1) & (yy < 17); side = (abs(xx - 19) <= 3) & (yy < 16); h.ht[side] = np.clip(15 - yy[side], 0, 5); h.ridges = True
def ease():
    while True:
        p = np.pad(h.ht, 1, mode='edge'); m = ND.minimum_filter(p, size=3)[1:-1, 1:-1] + 1
        if (h.ht <= m).all(): return
        h.ht = np.minimum(h.ht, m)
ease(); h.wild[:] = False; h.rocky = up | pit | door; h.wet = (pit & (h.ht == 0)) | fall
BAND = {1: 'night', 2: 'night', 3: 'basalt', 4: 'night'}; PIT = {2: 'chalk', 1: 'ice'}
def late(L, was=h.late):
    lo = h.F['rock']['nw']; R = h.pieces
    for y, x in np.argwhere(h.rocky):
        b = PIT.get(int(h.ht[y, x]), 'night') if h.ht[y, x] < 3 else BAND.get(int(h.ht[y, x]) - 3, 'basalt'); hi = K.STAMPS['rk_' + b]['layers'][1][0][0]
        for z in (0, 1):
            if lo <= L[z, y, x] < lo + 48: L[z, y, x] += hi - lo
        if (x, y) not in R and h.ht[y, x] > 3 and not door[y, x] and not h.wet[y, x] and not h.fell[y, x]: L[0, y, x] = K.P1('L_m%d%s' % (min(3, max(0, int(far[y, x]) - 6)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))
    was(L)
h.late = late
h.keep(765, (29, 39, 37, 41), (25, 13, 27, 20))                                                                # the two bridges, tile for tile
for x, y in ((5, 29), (13, 32)): h.raws += [(1, x, y, 0), (2, x, y, 0)]                                            # and there's a way in at each
def cr(colour, *at):
    """a crystal: t tall, e a small one, c a cluster; y is the row it stands on"""
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ================================ the foot of the stair.  There's one lamp, and it's the last
h.flight(25, 46, 3, 4, 'night'); P(('pf_signpost', 23, 45), ('cv_lamp_on', 24, 43), ('hb_boxes', 21, 45))
# ================================ violet: the prism in the west, and the gate on the first bridge
cr('purple', ('t', 8, 22), ('t', 10, 22), ('t', 11, 22), ('t', 12, 23), ('t', 7, 24), ('e', 13, 24), ('t', 7, 26), ('e', 11, 24), ('c', 8, 25), ('t', 14, 26), ('e', 6, 28), ('c', 13, 27), ('c', 7, 28), ('e', 14, 29), ('c', 10, 33), ('e', 6, 36), ('c', 9, 41), ('e', 13, 42), ('c', 17, 38), ('c', 27, 42), ('e', 28, 38))
cr('purple', ('t', 29, 38), ('t', 30, 38), ('t', 29, 42), ('t', 30, 43), ('e', 38, 38))
# ---- the two doors.  The first is where the sand gets in; the second was in somebody's house, until the floor went
P(('hb_barrel2', 15, 33), ('hb_keg', 11, 32), ('cv_saltblocks', 4, 33))
# ---- what the Aggron's having
P(('cv_cart', 9, 36), ('cv_rail_h', 11, 36), ('cv_rail_end', 12, 36), ('cv_tools', 8, 34)); h.tile('L_rubble0', (10, 30), (12, 28), (10, 37), (20, 41), (24, 40)); h.tile('L_rubble1', (12, 30), (9, 29), (16, 40), (22, 43))
# ================================ blue: the prism in the east, and the gate north of it
P(('cv_xblue2', 43, 23), ('cv_xblue2', 46, 24), ('cv_xblue2', 48, 21), ('cv_xblue2', 48, 27))
cr('blue', ('t', 44, 24), ('t', 45, 24), ('t', 47, 23), ('t', 42, 24), ('t', 49, 24), ('e', 41, 25), ('e', 48, 26), ('c', 46, 27), ('c', 42, 27), ('t', 47, 28), ('c', 40, 22), ('e', 46, 20), ('c', 43, 19), ('e', 40, 32), ('c', 46, 32), ('c', 44, 34))
cr('blue', ('t', 38, 14), ('t', 38, 16), ('t', 47, 14), ('t', 47, 16), ('t', 48, 17), ('e', 39, 18))
P(('x_boulder_violet', 45, 33), ('x_boulder_violet', 41, 35)); h.tile('L_stal', (47, 30), (46, 18), (48, 34), (40, 36)); h.tile('L_rubble0', (43, 21), (45, 30), (41, 34)); h.tile('L_rubble1', (45, 22), (42, 31), (40, 25))
# ================================ the salt
for x, y, n in ((44, 37, 0), (45, 37, 1), (46, 37, 2), (47, 37, 0), (43, 38, 3), (44, 38, 1), (45, 38, 0), (46, 38, 1), (47, 38, 2), (48, 38, 1), (44, 39, 2), (45, 39, 1), (46, 39, 3), (47, 39, 0), (48, 39, 0), (49, 39, 2), (45, 40, 0), (46, 40, 1), (47, 40, 3), (48, 40, 1), (46, 41, 0), (47, 41, 2)): h.tile('salt%d' % n, (x, y))
P(('cv_saltblocks', 48, 37), ('hb_salt1', 48, 40), ('cv_xsalt', 46, 36), ('cv_xsalt', 43, 37), ('cv_xsalt', 49, 38), ('cv_xsalt', 45, 41))
# ================================ green: the prism in the north, and the gate on the second bridge
h.put('gd_spire', 23, 9); cr('green', ('t', 25, 9), ('t', 27, 9), ('e', 24, 12), ('c', 28, 11), ('t', 24, 13), ('t', 28, 13), ('t', 22, 13), ('c', 30, 12), ('t', 33, 9), ('e', 38, 9))
# ---- the way it came in, and what it came in through
h.raws += [(z, x, y, (K.P1('cv_pit0'), 505, 0)[z]) for x, y in ((29, 7), (30, 7), (29, 8), (30, 8)) for z in (0, 1, 2)]
cr('grey', ('t', 28, 8), ('t', 31, 8), ('e', 31, 11), ('c', 33, 12), ('e', 36, 12)); h.tile('L_rubble0', (29, 9), (30, 10), (34, 12), (29, 12)); h.tile('L_rubble1', (30, 9), (28, 12), (31, 9), (33, 10)); P(('x_boulder_violet', 33, 13))
# ---- where something came through the roof
P(('cv_shaft', 44, 7), ('cv_shaft', 46, 7), ('x_boulder_violet', 47, 11), ('x_boulder_violet', 41, 8)); cr('clear', ('c', 43, 9), ('c', 46, 12), ('e', 48, 10)); h.tile('L_rubble0', (44, 11), (43, 11), (47, 9)); h.tile('L_rubble1', (45, 11), (46, 9), (42, 10))
# ================================ the middle: the ring, and the heart of the place in it
P(('cr_pink_t', 24, 22), ('cr_pink_e', 25, 22), ('cr_pink_t', 27, 22), ('cr_pink_e', 28, 22)); cr('purple', ('t', 23, 22), ('t', 30, 22), ('t', 31, 24), ('t', 31, 26), ('t', 30, 28), ('t', 29, 30), ('t', 24, 30), ('t', 23, 28), ('t', 22, 26), ('t', 22, 24), ('e', 27, 30), ('e', 25, 30), ('c', 29, 26), ('c', 28, 28), ('t', 24, 20), ('t', 28, 20)); cr('pink', ('t', 26, 25))
h.tile('hb_glint0', (25, 26), (28, 25), (17, 20), (33, 25), (20, 34), (33, 33), (37, 46)); h.tile('hb_glint1', (27, 24), (18, 27), (34, 17), (27, 34), (39, 49))
# ================================ who eats stone
L = h.life
L('ARON', 10, 35, face='down', why='has started on the cart'); L('ARON', 13, 36, face='left', why='has started on the rail, from the other end')
L('SABLEYE', 45, 28, 'bolts', face='up', why='is only looking at them'); L('PUPITAR', 35, 9, face='down', why='in the wall it was laid in.  It is why the big one has not gone home')
L('DWEBBLE', 7, 32, 'grazes', why='came out of the Sand Den to look for a better stone'); L('CRUSTLE', 18, 42, face='right', why='found one') 
# ---- who's stone
L('GLIMMET', 28, 24, face='left', why='what the ones upstairs are growing into; watches the big one to see how it is done'); L('GLIMMET', 25, 27, face='up', why='the same')
L('BELDUM', 43, 27, 'flies', [(43, 31), (40, 31), (40, 27), (43, 27)], why='goes round the Metang'); L('BELDUM', 39, 31, 'flies', [(39, 27), (43, 32), (39, 31)], why='goes round the Metang, further out')
L('BRONZONG', 37, 11, face='left', why='sounds when a prism is struck.  It has sounded twice since it got here'); L('MINIOR', 46, 10, face='left', why='came through the roof after whatever that was')
L('GARGANACL', 46, 38, 'sleeps', why='was brought here with a split hand'); L('NACLSTACK', 47, 40, face='up', why='brought it'); L('NACLI', 44, 38, face='right', why='brought what it could carry')
# ---- and what the lake's let through
L('LANTURN', 18, 22, 'swims', [(18, 28), (18, 22)], why='fell down the fall when it was a Chinchou'); L('CHINCHOU', 37, 46, 'swims', [(37, 48), (40, 48), (37, 48), (37, 46)], why='going on down, and thinking better of it'); L('CHINCHOU', 24, 34, 'swims', [(32, 34), (24, 34)], why='along under the pillar')
L('SWOOBAT', 21, 17, 'flies', [(16, 30), (34, 33), (35, 18), (21, 17)], why='round the pit, where the air comes up')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
