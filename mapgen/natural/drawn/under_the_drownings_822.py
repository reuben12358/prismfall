"""Under the Drownings (822).
What you'd tell a friend: you know the two rows of roofs sticking up out of the sea?  This is that street.  You walk down the middle of it, and the lights are on.
The one big thing: the street itself, with everything still where it was: the sun gate at the top, the houses down both sides, the Customs House with its clock, the quay with the boats tied up.  They went down with the town and nobody's
    untied them.  Aurelia's own wall, white with a gold line, holds the quay up; past the last house there's only rock and the dark.
What made the hole: the town did.  Every wall of it is a house's back, a quay's face or the cliff the town was built against; the only loose end is at the bottom of the street, where the hill came down.
Who's here: the neighbours.  Nobody's told them it's shut.
What it's built of: small houses, and every one a different colour, because this was a fishing street and a man had to be able to find his own door from the water in a fog.  It still works.  It's the only colour down here.
What nobody else has: the sun gate, and the sun it's named for, in the pavement in front of the Customs House.
Small places: the barge, jammed across a lane where the wave let go of it, and its cargo all the way down to the quay; the fishmonger's, run by the fish; the back gardens, still in rows; the harbour floor, with the boats on it, tied up;
    the shrine behind the gate; the bottom of the street, where it goes on under the hill.
Heights: 0 the harbour floor, 2 the quay and every street, 4 the Customs House and the gate.
It's the street in 821: most of the same houses, in the same order, a little further along, and wherever the water's black up there the ground is open down here."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1; W, H = 66, 54

d = Canvas(W, H, 'X'); A = d.area
# ---- the harbour floor
B = A('.', (4, 36), (26, 36), (26, 41), (37, 41), (38, 44), (37, 47), (33, 48.6), (27, 49), (22, 47), (16, 46.4), (11, 47.6), (7, 46), (4, 43), (3, 39))
# ---- the quay, the lane the barge is in, the avenue, the mole; then the street, the lane behind it, and the bottom of it
Q = A('.', (-1, 27), (36, 27), (36, 40), (26, 40), (26, 35), (-1, 35)) | A('.', (3, 15), (9, 15), (9, 11), (19, 11), (19, 15), (23, 15), (23, 18), (27, 18), (27, 27), (3, 27)) | A('.', (27, 18), (37, 18), (37, 27), (27, 27))
Q |= A('.', (35, 20), (58, 20), (58, 29), (61, 30), (61, 39), (64, 40), (64, 47), (59, 48), (57, 47), (49, 47), (47, 46), (43, 45), (35, 45.4))
# ---- the Customs House's court, and behind the sun gate
F = A('.', (25, 6), (40, 6), (40, 18), (25, 18)); G = A('.', (42, 7), (46, 5), (55, 4), (59, 7), (58, 11), (59, 15), (57, 20), (42, 20))
C_ = lambda *p: d.area('_', *p, on='.')
# ---- paving, where the silt hasn't come over it yet
C_((-1, 28), (6, 28), (6, 27), (10, 27), (10, 28), (14, 28), (14, 27), (27, 27), (28, 20), (36, 20), (36, 27), (43, 27), (43, 22), (50, 22), (50, 29), (51, 29), (51, 32), (53, 32), (53, 35), (54, 35), (54, 39), (56, 39), (56, 45), (51, 45), (51, 43), (50, 43), (50, 37), (49, 37), (49, 33), (43, 33), (43, 32), (36, 32), (36, 39), (26, 39), (26, 34), (21, 34), (21, 33), (18, 33), (18, 34), (11, 34), (11, 33), (7, 33), (7, 34), (-1, 34))
C_((12, 28), (12, 23), (13, 23), (13, 18), (15, 18), (15, 20), (16, 20), (16, 24), (17, 24), (17, 28)); C_((36, 40), (43, 40), (43, 43), (51, 43), (51, 45), (45, 45), (45, 44), (37, 44), (37, 42), (36, 42)); C_((26, 9), (38, 9), (38, 11), (39, 11), (39, 18), (26, 18)); C_((46, 7), (55, 7), (55, 9), (56, 9), (56, 14), (52, 14), (52, 20), (45, 20), (45, 11), (46, 11))
# ---- and where it has
for p in (((21, 27), (24, 27), (24, 29), (22, 29), (22, 28), (21, 28)), ((4, 31), (7, 31), (7, 32), (8, 32), (8, 34), (4, 34)), ((36, 34), (36, 38), (35, 38), (35, 36), (34, 36), (34, 34)), ((26, 14), (28, 14), (28, 16), (27, 16), (27, 18), (26, 18)), ((46, 7), (48, 7), (48, 9), (46, 9)), ((53, 37), (54, 37), (54, 40), (52, 40), (52, 38))): d.area('.', *p, on='_')
D_ = lambda *p: d.area('=', *p, on='.')
D_((9, 37), (17, 37), (17, 38), (23, 38), (23, 41), (27, 41), (27, 42), (35, 42), (35, 45), (33, 45), (33, 47), (27, 47), (27, 46), (21, 46), (21, 45), (15, 45), (15, 44), (10, 44), (10, 42), (7, 42), (7, 39), (9, 39))
# ---- kelp: the harbour's; the lane's; the gardens, which are still in rows; the bed in the avenue; what's come in behind the shrine
E = lambda *p: d.area('"', *p, on='.=_')
E((4, 39), (7, 38), (9, 40), (9, 43), (13, 43), (16, 45), (12, 47), (7, 46), (4, 43)); E((17, 42), (21, 41), (26, 43), (27, 46), (31, 47.6), (27, 49), (21, 47), (17, 45)); E((32, 43), (37, 42), (38, 44), (36, 47), (33, 46))
E((10, 14), (12, 14), (12, 19), (11, 22), (10, 22)); E((15, 15), (18, 16), (18, 20), (17, 23), (16, 19))
for y in (33, 35): d.g[y, 43:49] = '"'
E((28, 22), (30, 22), (30, 26), (28, 26)); E((55, 4), (59, 6), (58, 9), (56, 8), (52, 6), (52, 5)); E((58, 21), (58, 29), (57, 28), (57, 21)); E((55, 44), (57, 44), (57, 47), (55, 47)); E((23, 15), (23, 18), (22, 18), (20, 17), (20, 16))
COVER = d.text()
h = Sketch(W, H, 57, rock('moss'), "0-53| 0", COVER, {}, roads=[('street', 'pale'), ('patch', 'E_floorpatch_')], steps='white', shade='n', tall=K.SH_TALL, ground=[[P('S_f1'), P('S_f3')], [P('S_f0'), P('S_f2')]])
# ---- the rock: high behind, one line of it in front, and the dark
g = d.g != 'X'; lv = np.zeros((H, W), int); lv[B] = 0; lv[Q] = 2; lv[F | G] = 4
far, near = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard', return_indices=True); far = far[1:-1, 1:-1]; ny, nx = (np.clip(near[k][1:-1, 1:-1] - 1, 0, m) for k, m in ((0, H - 1), (1, W - 1)))
Y, X = np.mgrid[0:H, 0:W]; ones = np.ones((3, 3)); lit = far <= np.where(ny - Y > abs(nx - X) * .7, 4, np.where(Y - ny > abs(nx - X), 1, 2)); pad = np.pad(lit, 4, mode='edge')
lit = ND.binary_opening(ND.binary_closing(pad, ones, iterations=2), ones)[4:-4, 4:-4] | (far <= 1)
lit[46:52, 48:59] = True; lit[51, 48:50] = False; lit[50:52, 57:59] = False                          # the hill at the bottom of the street, which is what came down
h.ht = np.where(g, lv, lv[ny, nx] + np.minimum(far, 4)); h.settle(); h.ht = sum(ND.binary_opening(np.pad(h.ht >= k, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2].astype(int) for k in range(1, 12)); h.settle(); h.ridges = True; h.rocky |= ~g & (h.ht > lv[ny, nx])
gloom = ND.distance_transform_cdt(np.pad(~lit, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
for y, x in np.argwhere(~lit): h.raws += [(0, int(x), int(y), P('L_m%d%s' % (min(3, int(gloom[y, x])), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))), (1, int(x), int(y), 0)]
ST = ((8, 34, 3), (28, 39, 3), (29, 16, 6), (46, 18, 4))
for x, y, w in ST: h.flight(x, y, w, 3, 'chalk')
# ---- Aurelia's wall
stair = {(x, y) for a, b, w in ST for x in range(a, a + w) for y in range(b, b + 3)}
for x0, x1, y in ((3, 25, 34), (26, 35, 39), (25, 39, 16), (42, 56, 18)):
    for x in range(x0, x1 + 1):
        for j, k in enumerate(('lip', 'face', 'base')):
            if (x, y + j) not in stair: h.raws.append((1, x, y + j, P('lmw_%sm%s' % (k, '1' if k != 'base' and (x * 5 + y) % 7 == 3 else ''))))
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
# ---- the houses.  Nobody's broken a window; a Chinchou or two has moved into most of the front rooms
# the Customs House with its tower; the sun gate, two round towers and a flat arch as wide as the stair up to it
def drum(x, y, rows):
    for j, r in enumerate(rows):
        for c in range(3):
            if any(K.STAMPS['stw_tower_round']['layers'][z][r][c] for z in range(3)): h.bit('stw_tower_round', c, r, (x + c, y + j))
for x, c in zip(range(45, 51), (0, 1, 2, 2, 3, 4)):
    h.bit('stw_bridge_land', 0, 0, (x, 14))
    for r in range(3): h.bit('stw_arch_wide', c, r, (x, 15 + r))
drum(43, 10, (0, 1, 2, 3, 2, 3, 4, 5)); drum(51, 10, (0, 1, 2, 3, 2, 3, 4, 5)); h.put('stw_tower_round', 23, 34)
for n, x, y in (('dp38', 32, 8), ('dp64', 6, 15), ('dp45', 18, 15), ('dp29', 6, 26), ('dp35', 19, 26), ('dp44', 24, 26), ('hg50', 40, 26), ('dp80', 39, 39), ('dp65', 46, 42), ('mo19', 54, 28), ('mo18', 57, 38), ('hg59', 59, 46)): h.house(n, x, y)
h.knock = [(6, 26), (19, 26), (24, 26), (6, 15), (18, 15), (40, 26), (39, 39), (46, 42), (54, 28), (57, 38), (59, 46), (32, 8)]
for r in range(4):                                                                                  # the last house but one, as far down as you can still see it
    for c in range(1, 5): h.bit('mo17', c - 1, r, (51 + c, 43 + r)) if any(K.STAMPS['mo17']['layers'][z][r][c - 1] for z in range(3)) else None
# ---- the barge, and its cargo down the lane, over the quay and into the harbour
for i, c in enumerate((0, 1, 1, 1, 1, 1, 1, 2)):
    for r in (0, 1): h.bit('hb_boat2', c, r, (9 + i, 12 + r))
put(('hb_crates4', 14, 16), ('hb_barrels', 12, 16), ('hb_boxes', 13, 20), ('hb_barrel2', 16, 22), ('hb_cask', 12, 24), ('hb_barrel', 10, 25), ('hb_barrel2', 12, 39), ('hb_cask', 11, 36)); C4 = K.STAMPS['hb_crates4']['layers']; h.raws += [(2, 11 + i, 12, max(C4[z][0][i] for z in range(3))) for i in range(4)]
T('hb_keg', (14, 23), (11, 28), (10, 38)); T('cv_chain', (11, 14), (10, 15))
# ---- the quay
put(('hb_crane', 33, 34), ('hb_boat1', 12, 38), ('hb_boat3', 16, 39), ('hb_boat1', 20, 38), ('hb_boat2', 4, 37)); T('hb_bollard0', (5, 33), (17, 33), (21, 33), (23, 33)); T('hb_bollard1', (11, 33), (27, 38)); T('hb_rope', (12, 37), (17, 38), (21, 37))
put(('hb_lamp2', 19, 28), ('hb_lamp2', 4, 28), ('hb_lamp2', 27, 34), ('nr_col', 2, 26), ('nr_col', 3, 33), ('pf_stall0', 24, 28), ('hb_fish', 21, 28), ('pf_stonebench', 7, 28))
# ---- the avenue and the court
put(('hb_lamp2', 28, 19), ('hb_lamp2', 35, 19), ('pf_stall1', 33, 22), ('lm_statue', 37, 9), ('nr_ruin', 25, 10), ('nr_col', 26, 13), ('nr_col', 38, 13), ('nr_colfall', 35, 13))
# ---- behind the gate
put(('pf_shrine', 53, 9), ('nr_col', 49, 7), ('nr_col', 57, 8), ('nr_col', 46, 8))
# ---- the street
put(('hb_lamp2', 50, 23), ('hb_lamp2', 43, 27), ('hb_lamp2', 50, 33), ('hb_lamp2', 53, 40), ('hb_washline', 37, 42), ('pf_well', 41, 42))
# ---- the hill
put(('ck_boulder', 50, 45), ('ck_boulder', 47, 44))
SUN = K.STAMPS['lm_sun']['layers']; h.raws += [(1, 30 + i, 10 + j, max(SUN[z][j][i] for z in range(3))) for i in range(5) for j in range(5)]
# ---- daylight, straight down, and what the lamps make of the pavement
h.raws += [(2, x, y, P('lm_veil%d' % ((x + y) % 3))) for x, y in ((30, 31), (31, 31), (32, 31), (31, 32), (32, 32), (33, 32), (32, 33), (33, 33), (30, 30), (31, 30))]
T('cs_shell0', (5, 30), (24, 31), (52, 36), (57, 13), (28, 45)); T('cs_shell1', (13, 25), (37, 29), (48, 38), (27, 13), (19, 44)); T('cs_wrack0', (8, 32), (20, 25), (36, 30), (52, 30), (39, 44)); T('cs_wrack1', (27, 32), (17, 26), (47, 34), (36, 15), (56, 16)); T('cs_wrack2', (9, 17), (26, 21), (54, 32), (34, 44)); T('cs_wrack3', (16, 32), (47, 36), (31, 27), (51, 42)); T('cs_kelp0', (3, 30), (44, 22), (59, 41), (27, 37), (18, 25), (25, 9)); T('cs_kelp1', (10, 27), (36, 28), (51, 31), (54, 6), (15, 18), (40, 44))
# ---- who lives here
L = h.life
L('RELICANTH', 38, 29, 'walks', [(52, 29)], face='right', why='in at one door and out at the next, all the way down the street. It lived here before there was a street')
L('RELICANTH', 40, 27, 'stands', face='up', why='waiting to be let in. It\'s been a good while')
L('CHINCHOU', 50, 25, 'stands', face='up', why='has this lamp. There\'s one to every lamp in the street, and they come on at dusk'); L('CHINCHOU', 28, 21, 'stands', face='up', why='has this one')
L('DHELMISE', 10, 16, 'stands', face='right', why='is the barge\'s anchor. It\'s still holding on, though there\'s nowhere the barge could go')
L('OCTILLERY', 34, 21, 'stands', face='down', why='has the fishmonger\'s. Eight arms, and it knows where everything is'); L('PYUKUMUKU', 33, 24, 'stands', face='up', why='first in the queue'); L('PYUKUMUKU', 33, 25, 'stands', face='up', why='second in the queue. Nobody\'s been served yet')
L('ALOMOMOLA', 29, 28, 'walks', [(35, 28)], face='right', why='waits where the divers come down, and sees them back up')
L('MANTINE', 24, 22, 'flies', [(44, 36), (60, 34), (46, 16), (30, 8)], face='right', why='goes round over the roofs, and its shadow goes round the street')
L('CORSOLA', 28, 36, 'stands', face='down', why='tidies the mole. She does it every day and it\'s never been tidier'); L('MAREANIE', 31, 36, 'stands', face='left', why='has been watching the Corsola since Tuesday and thinks nobody\'s noticed')
L('CURSOLA', 55, 12, 'stands', face='left', why='was the coral on the shrine\'s step, before the water went cold. It still keeps the step')
L('HORSEA', 45, 22, 'stands', face='right', why='has been told to stay by the wall while the big one sees who it is')
L('JELLICENT', 31, 9, 'stands', face='down', why='on the door of the Customs House. It has the moustache for it')
L('STARYU', 32, 12, 'stands', face='up', why='in the middle of the sun on the pavement. It fits')
L('LUMINEON', 31, 27, 'walks', [(31, 20)], face='up', why='up the avenue and down again, as people did of an evening')
L('BRUXISH', 47, 43, 'stands', face='up', why='showing its teeth to the one in the shop window, who does it back')
L('HUNTAIL', 51, 40, 'stands', face='right', why='grew up in the same shell as the other one, and they\'ve met by accident'); L('GOREBYSS', 53, 42, 'stands', face='left', why='is being polite about it')
L('CLAMPERL', 54, 43, 'stands', face='up', why='has its eye on that pearl. It isn\'t the one it lost, but it would do')
L('SKRELP', 46, 33, 'stands', face='down', why='third row, fourth from the end, and hopes you\'ll take it for a bean')
L('CRAWDAUNT', 32, 38, 'stands', face='right', why='has the crane, and there\'ll be no discussion')
L('PINCURCHIN', 22, 33, 'stands', face='down', why='in the row of bollards, being one'); L('STUNFISK', 13, 42, 'bolts', face='down', why='under the harbour mud, where the boats used to find it')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
