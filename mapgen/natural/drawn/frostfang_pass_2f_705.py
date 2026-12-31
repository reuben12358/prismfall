"""Frostfang Pass, the top (705).
What it is: the hole the wind made.  It came in at the north-east and went out at the bottom, for as long as there's been a mountain, and there's nothing up here that doesn't lean.
The big thing: where it comes in.  The whole corner of the mountain's gone, and there's a country down there: the glacier, then the sands, then fires, in a ring, a good deal more of them than there ought to be.
Which way the air goes: north-east to south-west, always.  So every rock's white with rime on the side it comes from and has a tail of snow on the side it goes to, and everything alive is in somebody's lee.
Who's here: four Eiscue in a line behind one rock, taking turns at the front; a Beartic asleep on the windy side of her cubs; two Sandshrew that curl up and let it blow them down the hall, and walk back.
Small places: Bryn's post by the cairn, with a fence against the wind, a bedroll, and a board for counting on; the fire in the lee of the middle rock; the crack the Crawdaunt's in.
1 the hall, 5 the shelf."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 55, 51
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); X = lambda *p: d.area('#', *p); Q = lambda k, *p: d.area(k, *p, on='.')
# ---- the hall under the hole
R((22, 48), (32, 48), (34, 47), (43, 47), (46, 45), (45, 42), (38, 42), (37, 38), (43, 37), (49, 37), (50, 33), (46, 31), (40, 31), (37, 29), (32, 29), (31, 25), (24, 25), (23, 28), (19, 30), (16, 27), (15, 25), (9, 25), (5, 28), (4, 32), (6, 37), (13, 38), (18, 38), (20, 42), (21, 46))
# ---- the rocks that are too hard for it
X((23, 29), (27, 29), (29, 31), (28, 34), (24, 34), (23, 32)); X((26, 37), (30, 36), (31, 39), (29, 42), (26, 41)); X((12, 30), (15, 29), (18, 32), (16, 34), (12, 33)); X((38, 33), (42, 33), (42, 36), (39, 36))
# ---- the shelf, and the way out over the top
R((19, 21), (17, 17), (18, 12), (22, 9), (24, 7), (26, 5), (26, -2), (29, -2), (29, 5), (31, 8), (32, 11), (32, 17), (30, 21))
floor = d.g == '.'
SKY = Canvas(W, H, '.'); SKY.area("'", (31, -2), (31, 4), (32, 7), (33, 10), (33, 18), (35, 21), (40, 22), (47, 24), (57, 25), (57, -2)); SKY = SKY.g == "'"
# ---- the tails: each starts as wide as its rock and comes to a point, and they all point the same way
Q('=', (22, 30), (24, 34), (28, 34), (23, 37), (17, 41), (18, 37), (20, 34)); Q('=', (25, 38), (30, 42), (26, 45), (21, 48), (22, 43)); Q('=', (11, 30), (16, 34), (12, 36), (6, 38), (5, 35), (8, 33)); Q('=', (38, 33), (42, 36), (38, 38), (31, 42), (34, 37)); Q('=', (32, 29), (36, 29), (33, 32), (29, 34), (30, 31))
Q('=', (25, -2), (30, -2), (30, 7), (26, 9), (22, 13), (19, 17), (18, 15), (21, 10), (24, 7)); Q('=', (38, 42), (44, 42), (42, 45), (36, 48), (33, 48), (36, 45))
d.run('_', 3, (27, 47), (31, 44), (33, 39), (31, 35), (30, 29), (28, 25), on='.'); d.run('_', 3, (27, 20), (27, 14), on='.')
COVER = d.text()
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Hung(W, H, 57, rock('basalt'), "0-50| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_'), ('patch', 'wf_s')], steps='basalt', ground=G4, ease=False)
h.sky = SKY; low = np.ones((H, W), int); low[:23] = 5
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
top = np.full((H, W), 5)
def lift(v, *p):
    c = Canvas(W, H, '.'); c.area('#', *p); top[c.g == '#'] = v
lift(9, (-2, -2), (33, -2), (33, 25), (-2, 23)); lift(4, (-2, 38), (57, 38), (57, 53), (-2, 53)); lift(3, (-2, 42), (4, 41), (9, 43), (13, 47), (14, 53), (-2, 53)); lift(2, (-2, 46), (3, 46), (7, 48), (8, 53), (-2, 53)); lift(3, (36, 50), (43, 48), (48, 53), (36, 53)); lift(3, (22, 28), (30, 28), (30, 35), (22, 35)); lift(3, (25, 35), (32, 35), (32, 43), (25, 43)); lift(2, (11, 28), (19, 28), (19, 35), (11, 35)); lift(2, (37, 32), (43, 32), (43, 37), (37, 37))
ICE = Canvas(W, H, '.')
for p in (((-2, 22), (8, 24), (6, 30), (6, 36), (14, 38), (19, 38), (21, 46), (24, 48), (24, 53), (-2, 53)), ((30, 47), (46, 45), (52, 53), (30, 53)), ((14, 7), (20, 9), (18, 16), (19, 22), (12, 22)), ((26, 28), (30, 28), (30, 34), (28, 33)), ((28, 35), (32, 35), (32, 41), (30, 40)), ((15, 28), (19, 30), (18, 34), (16, 32)), ((40, 32), (43, 32), (43, 36), (41, 35)), ((31, 3), (34, 9), (34, 19), (31, 18), (31, 9))): ICE.area('#', *p)
ICE = ICE.g == '#'
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, np.maximum(top, low[iy, ix] + 1))); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor & ~SKY; h.dyed = [(ICE, 'ice')]
bad = floor & (h.ht != low); print('floor sunk', [(int(x), int(y), int(h.ht[y, x])) for y, x in np.argwhere(bad)][:40])
h.flight(25, 21, 5, 4, 'basalt')
# ---- further into the mountain than anybody's been, it's dark
def dark(L, was=h.late):
    was(L)
    for y, x in np.argwhere(~floor & ~ICE & ~SKY & (far > 6)):
        if x > 44: continue
        if (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('L_m%d%s' % (min(3, (int(far[y, x]) - 7) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
h.late = dark
# ---- what's through the hole: the sky, the Mast Glacier on the edge of the world, the sands where the last of the light is, and the near side of the mountain with none
iron = []; I = lambda z, x, y, t: iron.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
def view(k, *p):
    c = Canvas(W, H, '.'); c.area('#', *p); return c.g == '#'
far_sand, near, nearest = view('', (28, 6), (57, 6), (57, 8), (52, 9), (47, 8), (42, 8), (37, 8), (34, 9), (28, 9)), view('', (28, 11), (35, 11), (37, 10), (42, 9), (46, 10), (50, 12), (57, 11), (57, 30), (28, 30)), view('', (28, 18), (36, 19), (39, 17), (43, 18), (47, 20), (52, 18), (57, 18), (57, 30), (28, 30))
S1, S2, S3 = shapes(far_sand), shapes(near), shapes(nearest)
STARS = {(34, 1): 2, (39, 0): 1, (44, 2): 5, (48, 1): 4, (52, 2): 2, (36, 3): 1, (46, 0): 1, (50, 3): 5, (54, 0): 1, (41, 1): 4, (32, 0): 1}
for y, x in np.argwhere(SKY):
    x, y = int(x), int(y)
    if y < 6: I(0, x, y, 'lm_deep%d' % STARS.get((x, y), 0))
    elif nearest[y, x]: I(0, x, y, 'wf_e00'); I(1, x, y, 'wf_n%02d' % S3[y, x])
    elif near[y, x]: I(0, x, y, G4[y % 2][x % 2]); I(1, x, y, 'wf_e%02d' % S2[y, x])
    else:
        I(0, x, y, 'E_f%d' % ((x * 3 + y * 7) % 4))
        if far_sand[y, x]: I(1, x, y, 'cs_wet_%02d' % S1[y, x])
F = rock('ice')['rock']
for y, a, b in ((3, 37, 39), (4, 35, 41), (5, 33, 44)):
    for x in range(a, b + 1): I(1, x, y, F['nw' if x == a else 'ne' if x == b else 'n' if not 37 <= x <= 39 or y == 3 else 'c'])
for x, y in ((36, 10), (38, 9), (39, 9), (41, 10), (42, 11), (43, 13), (41, 14), (40, 15), (38, 15), (36, 14), (34, 13), (34, 11), (46, 11), (49, 13), (48, 15), (52, 12)): I(2, x, y, 'cv_walllamp')              # the ring, and the ones that wouldn't fit in it
for i, (x, y) in enumerate(((36, 11), (40, 11), (38, 10), (40, 13), (36, 12), (38, 14), (44, 11), (45, 13), (47, 11), (50, 13), (44, 15), (47, 16), (51, 15), (53, 11), (43, 9), (49, 10))): I(2, x, y, 'wr_ember%d' % (i % 3))
for x, y in ((34, 7), (40, 7), (47, 7), (52, 7), (44, 8), (37, 7), (49, 9)): I(2, x, y, 'wr_ripple0')
back = {(x, y): t for z, x, y, t in iron if z == 0}
for y, x in np.argwhere(~SKY & ND.binary_dilation(SKY, np.ones((3, 3))) & ~floor):                       # behind the rim's own corners, whatever's behind them
    t = next((back[q] for q in ((x + 1, y), (x + 1, y - 1), (x, y - 1), (x + 1, y + 1), (x - 1, y - 1)) if q in back), 0)
    if t and (x > 31 or y > 4) and int(y) < 26: I(0, int(x), int(y), t)
h.iron = iron
h.raws += [(1, 26 + i, 47, K.P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 48, (K.P1('L_m3a'), 505, 0)[z]) for x in range(26, 29) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- the cairn, and where Bryn's been living: a fence against the wind, a bedroll, and a board for counting on
P(('x_boulder_basalt', 26, 11), ('fw_stone', 27, 11), ('wr_tally', 20, 12), ('wr_tripod', 31, 14), ('pf_sigpole', 24, 9), ('wr_sacks', 21, 16), ('pf_logbench', 22, 17), ('wr_firering', 23, 15)); one('fw_pal_h', (21, 14), (22, 14), (23, 14))
# ---- down in the hall: a fire in the lee of the middle rock, and the boards by the stair
P(('fw_brazier', 23, 43), ('pf_signpost', 24, 45), ('pf_signpost', 30, 45), ('pf_logbench', 21, 43), ('fw_wood', 21, 45), ('fw_sled', 33, 43))
P(('x_boulder_basalt', 13, 27), ('x_boulder_basalt', 44, 32), ('x_boulder_basalt', 34, 38), ('x_boulder_ice', 6, 35)); one('fw_gust0', (30, 7), (26, 9), (29, 17), (33, 27), (30, 33), (20, 28), (35, 34)); one('fw_gust1', (24, 11), (28, 8), (31, 26), (16, 36), (25, 36), (33, 45)); one('fw_gust2', (29, 12), (22, 19), (26, 26), (9, 31), (36, 32))
one('S_rubble0', (12, 26), (35, 30), (21, 36), (31, 43), (45, 35), (19, 19)); one('S_rubble1', (9, 27), (39, 32), (28, 35), (39, 44), (24, 20))
one('fw_crack0', (10, 25), (12, 25), (9, 26)); one('fw_crack1', (11, 26), (13, 26), (10, 27)); one('cr_clear_c', (14, 25), (8, 26))
one('fw_tracks1', (27, 7), (26, 8), (28, 5))
L = h.life
L('CORVISQUIRE', 23, 10, 'stands', face='right', why="Bryn's.  It carries what she counts down the mountain, and brings the answer back")
for x, y in ((22, 35), (21, 36), (20, 37), (19, 38)): L('EISCUE', x, y, 'stands', face='down', why="in a line behind the rock.  The one at the front's the only one that's cold, and they take turns")
L('BEARTIC', 11, 34, 'sleeps', face='left', why='asleep on the windy side of its cubs'); L('CUBCHOO', 10, 35, 'stands', face='right', why='out of the wind'); L('CUBCHOO', 9, 36, 'stands', face='up', why='out of the wind')
L('SANDSHREW_1', 38, 30, 'walks', [(38, 30), (34, 36), (31, 42)], face='left', why="curled up and blowing down the hall.  It'll walk back up and do it again"); L('SANDSHREW_1', 41, 32, 'stands', face='left', why='next go')
L('CRABOMINABLE', 40, 43, 'stands', face='down', why='digging out its front door, again'); L('CRYOGONAL', 30, 26, 'flies', [(30, 26), (24, 36), (14, 36), (8, 30)], why='the only thing up here that likes it: it goes where the wind goes')
L('BERGMITE', 45, 31, 'stands', face='up', why='gets bigger on the windy side'); L('DELIBIRD', 25, 44, 'stands', face='left', why='at the fire, waiting for a better day')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
