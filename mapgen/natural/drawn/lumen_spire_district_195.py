"""Lumen City: the Spire District (195).

ONE SENTENCE   The Spire is standing in the middle of somebody else's sundial.
THE BIG THING  The dial.  There was a sun-tower here three hundred years ago with eighteen pillars round it, and the ground is still the shape it made it: three rings of white stone going down from the foot
               of the Spire like a stage, with eleven of the pillars still standing round the middle one.  The company laid its avenue straight across the lot.
WHO            Two sorts.  What loved the tower still comes: anything that turns its face to the sun.  What loves the Spire lies along the brass, drinking.  And the press.
SMALL PLACES   1. the press pen, for people who arrive at eight   2. the stump that's kept clean, and what comes to it at noon   3. the cherry garden with the pond, under the lowest ring, where the
               Spire's shadow doesn't reach until four   4. the east rail
BUILT OF       What the rest of Lumen's built of (Lantern's Concourse): glass and steel in blocks, and nothing with a pitched roof.  The old stone is the ground, not the houses.  (Ford, 2027-01-02)
11 the Spire, 8, 6 and 4 the rings down to the avenue, 2 the garden."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
STEPS['marble'] = tuple(K.P1('lm_stair_' + e) for e in 'lmr')
d = Canvas(44, 48, '.'); A = lambda k, *p: d.area(k, *p)
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k
# ---- the dial, in the old warm stone: as much of it as they left
A('+', (-1, 14), (41, 14), (38, 20), (34, 25), (28, 29), (16, 29), (10, 25), (6, 20), (-1, 18))
# ---- the avenue, that comes in from the Concourse and goes up the middle; the top step, where the doors are
B('_', 0, 32, 38, 38); B('_', 20, 13, 24, 32); B('_', 0, 12, 40, 13); B('_', 0, 29, 9, 31); B('_', 33, 28, 38, 32); B('_', 12, 28, 15, 31)
# ---- the garden
A('~', (13, 43), (19, 43), (20, 45), (17, 47), (13, 47), (11, 45)); A('_', (20, 38), (25, 38), (25, 42), (24, 44), (23, 49), (20, 49), (20, 44)); A('_', (0, 42), (20, 42), (20, 43), (12, 43), (8, 45), (6, 47), (2, 47), (0, 46)); A('_', (24, 42), (36, 42), (38, 45), (36, 47), (30, 46), (25, 44))
A('#', (-1, -1), (13, -1), (13, 4), (9, 5), (0, 5)); A('#', (31, -1), (38, -1), (38, 5), (31, 5)); A('#', (0, 21), (4, 22), (0, 22))
B('.', 26, 33, 33, 34); B('.', 4, 36, 17, 37); B('.', 27, 36, 36, 37); B('_', 0, 38, 38, 39)                                  # two long beds down the avenue, to walk between
COVER = d.text(); KEY = {}
h = Sketch(44, 48, 60, rock('chalk'), "0-47| 0", COVER, KEY, wood=['tr_oak2', 'tr_oak'], water=('auto', 'Still water', 'rejuvenation'), steps='marble')
h.ridges = True; on = lambda k: np.isin(h.c, list(k)); h.road(('street', 'warm'), on('+')); h.road(('street', 'pale'), on('_'))
# ---- the rings
def ring(n, *pts): h.raise_(n, Canvas(44, 48, '.').area('#', *pts))
h.ht[:] = 2; h.level(4, (0, 43, 40)); h.level(3, (0, 43, 41))
ring(5, (-1, -1), (45, -1), (45, 20), (39, 21), (35, 26), (29, 30), (15.5, 30), (14, 27), (9, 26), (5, 21), (-1, 20)); ring(6, (-1, -1), (45, -1), (45, 19), (38, 20), (34, 25), (28, 29), (17, 29), (15, 26), (10, 25), (6, 20), (-1, 19))
ring(7, (-1, -1), (45, -1), (45, 16), (35, 17), (31, 21), (27, 23), (17, 23), (13, 21), (9, 17), (-1, 16)); ring(8, (-1, -1), (45, -1), (45, 15), (34, 16), (30, 20), (26, 22), (18, 22), (14, 20), (10, 16), (-1, 15))
a = h.ht[:, 38].copy()
for i in (1, 2, 3): h.ht[i:, 38 + i] = np.minimum(h.ht[i:, 38 + i], np.maximum(a[:48 - i] - i, 0)); h.ht[:i, 38 + i] = a[0] - i
h.ht[:, 42:] = h.ht[:, 41:42]; h.settle()
h.flight(20, 21, 5, 2, 'marble'); h.flight(20, 28, 5, 2, 'marble'); h.flight(20, 40, 5, 2, 'marble')
SLABS = {k: themes.TINT['street_' + k][0] for k in ('pale', 'warm')}; _late = h.late
def late(L):
    """where the paving is whole it goes on the bottom, so that two things can stand on one slab"""
    for y, x in np.argwhere(on('_+')):
        v = int(L[1, y, x])
        if any(v == s or s + 48 <= v < s + 51 for s in SLABS.values()): L[0, y, x], L[1, y, x] = v, 0
    _late(L)
h.late = late
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
for y in range(48):
    for x in (42, 43): ink(0, 'lm_deep%d' % ((x + y * 5) % 6), (x, y)); ink(1, 505, (x, y)); ink(2, 0, (x, y))
# ---- the Spire, and it's the one you can see from the Concourse (180), brick for brick: the station in front with its dishes, the glass going up behind it out of sight, and the two shoulders that stop where the
# middle doesn't.  If one of them changes, change the other
def glass(x, y, rows):
    """some floors of the glass tower, one under another, laid under whatever stands in front of it"""
    S = K.STAMPS['glass_tower']['layers']
    for j, q in enumerate(rows):
        for i in range(5):
            if y + j >= 0: h.raws += [(1, x + i, y + j, max(S[z][q][i] for z in range(3))), (2, x + i, y + j, 0)]
glass(15, 1, [0, 1, 5, 6, 7, 8, 9, 13, 14, 15]); glass(25, 1, [0, 1, 5, 6, 7, 8, 9, 13, 14, 15]); glass(20, 0, [9, 10, 11, 12, 7, 8, 9, 10, 11])
part(h, 'neo_lab', 19, 5, range(8)); h.raws = [q for q in h.raws if not (q[0] == 2 and q[3] == 0 and 19 <= q[1] <= 25 and 5 <= q[2] <= 12)]
# ---- who can afford to stand next to it.  The Charter Archive, lit, because lawyers are; two lots of security glass; the Transmission Bureau, that only its own people have been up; and Grid Operations, in the pillared
# front the Directorate had before it had the Spire
for n, x, y in (('ap_bluehall', 4, 11), ('hg97', 34, 11), ('ap_club', 6, 28)): h.house(n, x, y)
part(h, 'glass_tower', 9, 3, [0, 1, 5, 6, 7, 8, 13, 14, 15]); part(h, 'glass_tower', 0, 19, [0, 1, 5, 6, 7, 8, 9, 13, 14, 15])
h.knock = [(4, 11), (34, 11), (6, 28)]                                                                 # the plates are on the doors, and the doors are locked
# ---- the brass, that carries: up the avenue to the steps
ink(0, 'lm_inlay_h', *[(x, 35) for x in range(0, 22)]); ink(0, 'lm_inlay_v', *[(22, y) for y in (*range(13, 21), *range(23, 28), *range(30, 35))]); ink(0, 'lm_inlay_nw', (22, 35)); ink(1, 0, *[(x, 35) for x in range(0, 23)], *[(22, y) for y in (*range(13, 21), *range(23, 28), *range(30, 35))])
# ---- the eighteen pillars, or what's left of them.  They stood at the hours
STOOD = ((2, 16), (6, 17), (9, 19), (11, 21), (14, 23), (17, 25), (27, 25), (30, 23), (33, 21), (35, 19), (37, 17))
P(*[('nr_col', x, y) for x, y in STOOD]); P(('nr_colfall', 28, 27)); h.tile('nt_rocks_s0', (10, 23), (32, 25), (16, 27)); h.tile('nt_rocks_s1', (12, 24), (29, 27))
P(('pf_roadstone', 18, 13), ('lm_viewer', 37, 29))
F = {'r': (5630, 5642), 'm': (5638, 5650, 5646), 'p': (5639, 5651), 'b': (4939,), 'w': (4941,), 'v': (5658, 5646)}
def bed(k, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile(F[k][(x + y) % len(F[k])], (x, y))
bed('r', 6, 36, 8, 36); bed('r', 12, 36, 14, 36); bed('m', 29, 36, 31, 36); bed('b', 28, 33, 30, 33); bed('p', 9, 46, 11, 47); bed('p', 28, 43, 29, 43); bed('w', 33, 47, 35, 47); bed('v', 26, 47, 28, 47)
for n, x, y in (('lm_tree', 4, 34), ('lm_tree', 10, 34), ('lm_tree', 16, 34), ('lm_tree', 27, 34), ('lm_tree', 33, 34), ('lm_tree', 32, 31), ('lm_bannerlamp_w', 19, 13), ('lm_bannerlamp_w', 25, 13), ('lm_bannerlamp_w', 19, 24), ('lm_bannerlamp_w', 25, 24), ('lm_bannerlamp_w', 19, 30), ('lm_bannerlamp_w', 25, 30), ('lm_arclamp', 1, 36), ('lm_arclamp', 9, 30), ('lm_arclamp', 19, 36), ('lm_arclamp', 25, 36), ('lm_arclamp', 37, 34), ('lm_arclamp', 19, 41), ('lm_arclamp', 1, 11), ('lm_arclamp', 38, 11), ('lm_topiary', 8, 11), ('lm_topiary', 13, 11)): h.put(n, x, y)
# ---- the press, who were told eight and came at five
P(('lm_cam', 26, 30), ('lm_cam', 28, 30), ('lm_cam', 30, 30), ('lm_monitors', 33, 29), ('hb_boxes', 31, 29), ('hb_crates4', 27, 29), ('pf_barricade', 26, 32), ('pf_barricade', 28, 32), ('pf_barricade', 30, 32), ('lm_holo', 16, 29)); h.tile('lm_cables', (29, 31), (32, 31))
# ---- the works at the foot of the ring, where the architect is listening to it
P(('lm_pylon', 11, 28)); h.tile('cv_tools', (13, 29)); h.tile('lm_gearbox', (13, 31))
# ---- the garden under the wall
for n, x, y in (('tr_pink', 9, 43), ('tr_pink', 28, 44), ('tr_pink', 33, 43), ('tr_pink', 7, 46), ('tr_oak2', 35, 25)): h.tree(n, x, y)
P(('lm_bench', 10, 42), ('lm_bench', 25, 43), ('lm_bench', 31, 46), ('lm_bench', 2, 42))
# ---- who lives here.  What the tower left
L = h.life
L('XATU', 26, 17, 'stands', face='down', why='has watched the shadow go round the dial since before the Spire was the thing that threw it'); L('NATU', 28, 18, 'stands', face='down', why='learning to'); L('NATU', 30, 17, 'stands', face='left', why='learning to, and watching the wrong thing')
L('SUNFLORA', 12, 15, 'stands', face='up', why='all four of them face the same way, and it moves'); L('SUNFLORA', 14, 18, 'stands', face='up', why='the second'); L('SUNFLORA', 16, 17, 'stands', face='up', why='the third'); L('SUNFLORA', 15, 15, 'stands', face='right', why='the fourth, which has lost its place')
L('SOLROCK', 9, 21, 'flies', [(14, 25), (17, 27), (27, 27), (32, 24), (36, 19), (31, 14), (14, 14)], face='right', why='goes round the pillars once a day, in the order they were lit'); L('HELIOLISK', 35, 18, 'sleeps', face='left', why='flat out in the last of the sun')
L('HELIOPTILE', 33, 19, 'sleeps', face='right', why='hers')
# what the Spire brought
L('JOLTIK', 10, 35, 'stands', face='right', why='on the brass'); L('JOLTIK', 13, 35, 'stands', face='left', why='on the brass'); L('PAWMI', 17, 35, 'sleeps', face='left', why='on the brass, which hums, and is warm all down one side')
L('MAGNEZONE', 24, 18, 'flies', [(30, 13), (22, 25), (12, 13)], face='down', why='the door. The two in uniform are for show'); L('PORYGON2', 34, 31, 'stands', face='left', why='does the pictures, and has already sent them')
L('CHATOT', 17, 39, 'stands', face='left', why='saying what the correspondent says, a second later, better'); L('AIPOM', 32, 32, 'bolts', face='up', why='has a lens cap')
L('MINCCINO', 30, 38, 'walks', [(6, 38)], face='left', why='sweeps the avenue from one end to the other, and then there is the other end')
# the garden
L('CHERRIM', 26, 45, 'stands', face='up', why='opens at noon and shuts at four, when the shadow gets here')
L('CHERUBI', 27, 46, 'stands', face='down', why='under the tree with the others that fell off it'); L('MARILL', 15, 45, 'swims', [(18, 45), (18, 44), (14, 44)], face='right', why='has the pond to itself, because everybody is upstairs'); L('SPOINK', 21, 45, 'grazes', face='up', why='cannot stop, and has come down the steps')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
