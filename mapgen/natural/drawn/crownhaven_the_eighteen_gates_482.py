"""Crownhaven, the Eighteen Gates (482).
What it is: three white walls one above another, and the water comes down the middle of them, where you'd expect the road to be.  The stairs go up either side.  It's the only place in the country that was built to make you
feel small, and it works.
The big thing: the water.  It starts in the court at the top, falls over one wall, runs under a bridge, falls over the next, goes out under the walk to the
right, and off down through the lower city between the pink trees.  Ten years ago something else came
down that way, and there's a strip of darker stone either side of it that's newer than the rest.
What it's built of: one stone and nothing else (stw).  No shop, no awning, no roof but the guards'.  The walls, the towers and the top gate are all the same white block, the biggest the quarry would give; the two gatehouses are the
Wardguard's own grey pattern (dv6), the same as their barracks down the hill and the palace gate up it, so you know whose they are.
Its one thing nobody else has: the gates.
The gates: six towers, three each side, three gates to a tower.  They took the doors off when they signed the peace, and since then it's been cloth.
Who's here: guards, for show; the Choir, practising; and a Magikarp.
The small places: the bridge; the garden that's had to be a dye-yard since the banners came late; the Magikarp's two falls, and what's in the basin at the top of them.
Heights: 0 the bottom court, 4 the bridge, 8 the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
class Town(Sketch):
    """the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        for ch, t in (('_', 'street_pale'), ('=', 'street_slate')):
            a = themes.TINT[t][0]
            for y, x in np.argwhere((self.c == ch) & ~self.wet):
                if L[1, y, x] == a or L[1, y, x] >= a + 48 and L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
                elif L[0, y, x] < 28400: L[0, y, x] = a
        super().late(L)
d = Canvas(64, 48, '#')
# ---- three terraces: the top one's gardens are the deepest
d.area('.', (7, 4), (57, 4), (57, 15), (7, 15)); d.area('.', (5, 19), (59, 19), (59, 31), (5, 31)); d.area('.', (4, 35), (60, 35), (60, 45), (54, 48), (10, 48), (4, 45))
# ---- paving: the top court, the bridge's, the bottom court and the way out; the walks along the gardens
d.area('_', (21, 4), (43, 4), (43, 15), (21, 15)); d.area('_', (27, -1), (37, -1), (37, 5), (27, 5)); d.area('_', (22, 19), (42, 19), (42, 31), (22, 31)); d.area('_', (24, 35), (40, 35), (40, 44), (36, 45), (36, 49), (28, 49), (28, 45), (24, 44))
d.run('_', 3, (8, 10), (22, 10)); d.run('_', 3, (42, 10), (56, 10)); d.run('_', 3, (6, 24.5), (22, 24.5)); d.run('_', 3, (42, 24.5), (58, 24.5)); d.run('_', 3, (9, 43), (56, 43))
# ---- the water, and the newer stone
d.area('=', (28, 9), (36, 9), (36, 15), (28, 15)); d.area('=', (28, 19), (36, 19), (36, 31), (28, 31)); d.area('=', (28, 35), (36, 35), (36, 38), (39, 38), (39, 43), (25, 43), (25, 38), (28, 38))
d.area('~', (29, 8), (35, 8), (35, 12), (34, 12), (34, 49), (30, 49), (30, 12), (29, 12)); d.area('.', (28, 42), (36, 42), (36, 49), (28, 49)); d.area('~', (30, 35), (34, 35), (34, 37), (37, 39), (37, 41), (35, 42), (29, 42), (27, 41), (27, 39), (30, 37)); d.area('_', (28, 42), (36, 42), (36, 49), (28, 49))
# ---- and out: under the walk, along the foot of the garden, and over the edge at x 45 to 47, which is where it comes down into 480 (as far to the right of the stair there as it is of the way out here)
d.area('=', (34, 43), (39, 43), (39, 44), (49, 44), (49, 48), (34, 48)); d.run('~', 3, (36.5, 40), (36.5, 45)); d.run('~', 2, (36, 46), (47, 46)); d.run('~', 3, (46.5, 45.5), (46.5, 51))
COVER = d.text()
h = Town(64, 48, 53, rock('chalk'), "0-47| 0", COVER, {}, wood=['tr_pine2'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'slate')], steps='chalk')
for i in range(4): edge(h, 8 - i, (0, 15 + i)); edge(h, 4 - i, (0, 31 + i))
h.settle(); h.wet &= h.c == '~'; h.wild &= h.ht % 4 == 0
for x in (24, 36):
    for y in (15, 31): h.flight(x, y, 4, 4, 'chalk')
P1, PALE = K.P1, themes.TINT['street_pale'][0]
# ---- the walls, over everything that isn't stairs or water
def stone(n, c, r, x, y): h.raws += [(0, x, y, PALE), (1, x, y, max(K.STAMPS[n]['layers'][z][r][c] for z in range(3))), (2, x, y, 0)]
def course(x0, x1, y, rows=(0, 1, 1, 2)):
    """real wall, row by row: 0 its coping, 1 its face, 2 its foot"""
    for x in range(x0, x1 + 1):
        for j, r in enumerate(rows): stone('stw_wall_m', 0, r, x, y + j)
    h.clear(x0, y, x1, y + len(rows) - 1)
for y in (15, 31):
    for a, b in ((0, 23), (28, 29), (34, 35), (40, 63)): course(a, b, y)
course(0, 27, 0); course(36, 63, 0); course(28, 35, 0, (0, 1))
# the top gate: the wall goes on over it, and the road goes under.  Eighteen lamps across it, three to a yard
for x, c in zip(range(28, 36), (0, 1, 2, 2, 2, 2, 3, 4)):
    for r in (0, 1): h.bit('stw_arch_flat', c, r, (x, 2 + r))
h.put('stw_tower_round', 26, -1); h.put('stw_tower_round', 36, -1)
for k, x in enumerate(range(29, 35)): h.put('pf_lstring%d' % (k % 3), x, 3, base=90)
# ---- the bridge
def deck(t, x0, x1, y0, y1):
    m = np.zeros((h.H, h.W), bool); m[y0:y1 + 1, x0 - 1:x1 + 2] = True; s = shapes(m)
    h.clear(x0, y0, x1, y1); h.raws += [(z, x, y, int(t + s[y, x]) if z == 0 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
deck(PALE, 30, 33, 26, 28); deck(PALE, 35, 37, 42, 44)
# ---- the six towers, and three gates to each: the cloth hangs where the doors were
for X, Y in ((18, 4), (43, 4), (19, 20), (42, 20), (21, 33), (40, 33)):
    h.clear(X, Y, X + 2, Y + 9); h.raws += [(0, x, y, themes.TINT['street_slate'][0]) for x in range(X, X + 3) for y in range(Y, Y + 10)]
    for j, r in enumerate((0, 1, 2, 3, 3, 3, 3, 3, 3, 4)):
        for c in range(4):
            t = max(K.STAMPS['stw_tower_sq']['layers'][z][r][c] for z in range(3)); t and h.raws.append((1 if c < 3 and j else 2, X + c, Y + j, t))
def hang(name, x, y): S = K.STAMPS[name]['layers']; h.raws += [(2, x, y - 1 + j, int(max(S[z][j][0] for z in range(3)))) for j in (0, 1)]
for k, (x, y) in enumerate(((23, 42), (23, 39), (23, 36), (21, 29), (21, 26), (21, 23), (20, 13), (20, 10), (20, 7), (40, 42), (40, 39), (40, 36), (42, 29), (42, 26), (42, 23), (43, 13), (43, 10), (43, 7))): hang(('lm_banner_w', 'cv_banner', 'lm_banner')[k % 3], x, y)
for x in (15, 49): h.house('dv6', x, 40)
h.knock = [(15, 40), (49, 40)]                                                                      # a door with only its plate to read is a shut door
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
RED_, BLUE_, WHITE_, PINK_, GOLD_, MAUVE_ = 4933, 4939, 4941, 5639, 5638, 5646
def bed(x0, y0, x1, y1, *t):
    """box, clipped, and a stripe of something inside it"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile((4852 if x == x0 else 4854 if x == x1 else 4853) if y in (y0, y1) or x in (x0, x1) else t[(x - x0) % len(t)], (x, y))
put(('pf_signpost', 27, 42), ('pf_signpost', 36, 9))
# ---- the top: the court, and a garden either side that nobody's allowed to walk on
put(('lm_statue', 23, 6), ('lm_statue', 39, 6), ('lm_bannerlamp', 23, 12), ('lm_bannerlamp_w', 40, 12), ('pf_logbench', 25, 9), ('pf_logbench', 37, 7)); bed(9, 4, 15, 8, WHITE_, BLUE_); bed(9, 12, 15, 14, BLUE_, WHITE_); bed(48, 4, 54, 8, WHITE_, BLUE_); bed(48, 12, 54, 14, BLUE_, WHITE_); put(('mn_fountain', 11, 5), ('mn_fountain', 50, 5))
put(*(('topiary', x, y - 1) for x, y in ((17, 6), (17, 12), (46, 6), (46, 12), (8, 10), (56, 9)))); put(('pf_stonebench', 12, 9), ('pf_stonebench', 50, 9))
# ---- the bridge's terrace.  On the left they've got as far as the second hedge
put(('lm_bannerlamp', 28, 19), ('lm_bannerlamp_w', 35, 19), ('lm_bannerlamp', 28, 28), ('lm_bannerlamp_w', 35, 28)); bed(9, 27, 16, 29, RED_, GOLD_); h.tile(4852, (9, 21)); h.tile(4853, *((x, 21) for x in range(10, 14))); h.tile(4854, (14, 21)); h.tile(4838, (15, 20), (16, 20), (16, 21), (15, 21), (17, 21), (17, 20), (15, 22), (16, 22)); tree('tr_pine2', (6, 20), (8, 20), (17, 28), (7, 28), (45, 20), (45, 29), (58, 20))
# and on the right they've had to give it up to the dyers
put(('hb_dyeline', 47, 20), ('hb_dyeline', 51, 20), ('hb_rugline2', 55, 20), ('hb_dyeline', 47, 28), ('gw_spool', 56, 28), ('pf_p_loom', 53, 28), ('hb_barrel2', 46, 27), ('hb_boxes', 51, 28)); h.tile('pf_p_vat_r', (50, 23)); h.tile('pf_p_vat_b', (52, 23)); h.tile('pf_p_vat_y', (54, 23)); h.tile('dye_red0', (51, 23), (49, 24)); h.tile('dye_blue0', (53, 23), (52, 25)); h.tile('dye_yellow1', (55, 24), (54, 25))
# ---- the bottom: the two gatehouses, and what guards do when nobody's coming
put(('topiary', 11, 39), ('topiary', 18, 39), ('topiary', 45, 39), ('topiary', 52, 39), ('wr_rack', 10, 40), ('wr_rack', 54, 40), ('hb_washline', 6, 37), ('hb_barrel2', 9, 39), ('gl_tables', 56, 36), ('fw_wood', 6, 41)); bed(9, 45, 25, 47, RED_, RED_, WHITE_); bed(50, 45, 54, 47, WHITE_, RED_, RED_); put(('lm_planter', 19, 41), ('lm_planter', 44, 41))
tree('tr_pine2', (4, 44), (6, 45), (8, 36), (10, 35), (20, 36), (43, 36), (53, 35), (56, 45), (58, 44))
# ---- who's here
L = h.life
L('MAGIKARP', 31, 37, 'swims', path=((31, 36), (31, 40)), face='up', why='has been trying to get up the fall for ten years'); L('MAGIKARP', 32, 23, 'swims', path=((32, 19), (32, 24)), face='up', why='got up one'); L('GYARADOS', 31, 11, 'swims', path=((33, 11), (33, 9), (31, 9)), face='right', why='got up both')
L('GOLURK', 25, 44, 'stands', face='down', why='guards this half of the gate', turns=False); L('GOLURK', 38, 44, 'stands', face='down', why='guards that half of the gate', turns=False)
L('GALLADE', 28, 5, 'stands', face='down', why='one side of the top gate'); L('GALLADE', 35, 5, 'stands', face='down', why='the other side'); L('CARBINK', 25, 5, 'stands', face='right', why='has come to be near the eighteen lamps over the gate, and would like to know if there is room for one more')
for x in (38, 39, 40): L('CHINGLING', x, 29, 'stands', face='up', why='is in the Choir, and can count to eighteen, but not every time')
L('GALVANTULA', 24, 25, 'stands', face='right', why='is doing the last hem on the last banner'); L('GRAFAIAI', 53, 25, 'stands', face='up', why='has not been asked to help with the dyeing, and is about to'); L('SCEPTILE', 12, 22, 'stands', face='up', why='does the hedges, with its elbows')
L('MIGHTYENA', 13, 42, 'sleeps', why='is the West Gatehouse Watch'); L('SNUBBULL', 49, 42, 'stands', face='down', why='is the East one, and is awake'); L('STARAVIA', 26, 11, 'bolts', face='left', why='is on the lawn it is not allowed on, or was'); L('STARAVIA', 39, 11, 'bolts', face='right', why='the same, on the other side')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
