"""The Hush (808).
What you'd tell a friend: this is where the tree fell, and nobody heard it.
The one big thing: that tree.  It lies from one side of the map to the other, with its roots in the air at one end, its branches in the wood at the other and the lake underneath it.  It broke when it landed, and the way through is
    the break.
Who's here: everything that's too loud for anywhere else, asleep; and everything that can't bear noise, awake, and happy.
Small places: the roots, and the hole they came out of; the saw somebody put down when they noticed; the stage on the trunk; the pier, with one ring in the water that doesn't go away; the altar, and somebody's lips moving; the six
    bells; and the line at the north end where the sound starts again.  That's where the green starts too.
Heights: 0 the wood, 2 the trunk, up to 5 the roots.
Tileset 57, for water that keeps still."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1

d = Canvas(68, 54, '#')
# ---- the strip it tore through the wood when it came down
d.area('.', (-1, 26), (8, 26), (18, 24), (30, 19), (44, 14), (56, 8), (69, 4), (69, 22), (60, 28), (48, 25), (47, 32), (46, 37), (36, 38), (28, 38), (18, 42), (12, 48), (8, 50), (-1, 50))
# ---- the way in from the rift, the bells, the way out; the altar's glade, the stone in the north-west, the pocket in the north-east
d.area('.', (31, 55), (38, 55), (37, 49), (36, 44), (37, 39), (37, 36), (23, 36), (22, 40), (23, 46), (28, 50)); d.area('.', (21, 24), (22, 18), (24, 12), (28, 7), (32, 6), (37, 6), (42, 8), (43, 13), (43, 19), (38, 22), (28, 24))
d.area('.', (11, 21), (17, 20), (24, 21), (24, 28), (15, 30), (11, 27)); d.area('.', (11, 8), (17, 7), (21, 10), (25, 12), (24, 16), (18, 14), (12, 13)); d.area('.', (40, 7), (47, 5), (56, 5), (59, 9), (57, 13), (46, 13)); d.area('.', (32, -1), (37, -1), (37, 8), (32, 8)); d.area('#', (28, 3), (32, 3), (32, 6), (28, 7)); d.area('#', (37, 3), (42, 3), (41, 7), (37, 6))
# ---- the lake it fell across, and the hole it came out of
d.area('~', (31, 32), (30, 28), (38, 23), (40, 18), (45, 16), (50, 18), (49, 25), (46, 31), (44, 35), (38, 35), (33, 34)); d.area('~', (-1, 44), (5, 45), (9, 47), (9, 50), (5, 52), (-1, 52), on='.#')
d.area('.', (31, 33), (38, 34), (38, 38), (31, 38))
# ---- the tree.  Two pieces, and the second one has jumped
T1 = d.area('X', (-2, 35), (6, 33), (14, 30.5), (21, 27.5), (23, 29), (22, 31), (24, 33), (21, 35), (18, 37), (12, 37), (5, 42), (-2, 43)); d.area('X', (4, 31), (12, 30), (12, 34), (4, 35)); T2 = d.area('X', (30, 24), (36, 21.5), (46, 17.5), (57, 13.5), (58, 16.5), (48, 21.5), (38, 26.5), (31, 29.5), (29, 28), (30.5, 26))
L_ = lambda w, *p: d.run('X', w, *p)
L_(2, (56, 15), (60, 11), (64, 9), (68, 6)); L_(2, (57, 16), (62, 18), (69, 17)); L_(2, (51, 19), (54, 23), (59, 25)); L_(2, (49, 17), (50, 14), (49, 12)); L_(2, (3, 34), (6, 30), (5, 27)); L_(2, (8, 32), (11, 29)); L_(2, (6, 42), (11, 44), (13, 47))
# ---- and where the sound starts again, so does everything else
d.area('g', (16, -1), (23, 3), (31, 6), (38, 6), (46, 3), (55, -1), on='#')
# ---- the way through
S = lambda w, *p: d.run('_', w, *p, on='.')
S(3, (34.5, 55), (34, 48), (30, 43), (27, 38), (26.5, 30), (25.5, 24), (27, 18), (31, 12), (34.5, 8), (34.5, 5)); S(2, (28, 39), (34, 37)); S(2, (25, 26), (17, 26)); S(2, (24, 15), (17, 11)); S(2, (36, 10), (44, 9), (54, 10))
G = lambda *p: d.area('a', *p, on='.')
G((28, 8), (31, 8), (28, 13), (25, 14)); G((36, 15), (42, 14), (42, 18), (37, 20)); G((29, 16), (35, 16), (33, 20), (29, 21)); G((11, 22), (14, 20), (13, 28), (11, 28)); G((18, 21), (23, 21), (23, 24), (18, 25)); G((23, 39), (26, 40), (29, 46), (28, 49), (24, 46)); G((33, 40), (37, 40), (36, 45), (34, 45)); G((13, 41), (22, 37), (22, 41), (14, 46)); G((60, 12), (68, 10), (68, 15), (60, 16)); G((50, 22), (52, 24), (58, 27), (50, 26)); G((58, 19), (68, 19), (66, 24), (60, 24)); G((44, 6), (50, 5), (50, 8), (44, 8)); G((12, 7.5), (17, 7), (17, 9), (12, 9)); G((8, 26), (18, 25), (13, 29), (8, 30))
COVER = d.text()
KEY = dict(a='tg_ash')
SN = [[P('sn_g0'), P('sn_g1')], [P('sn_g2'), P('sn_g3')]]
GREEN = Canvas(68, 54, '.').area('g', (16, -1), (23, 3), (31, 5), (38, 5), (46, 3), (55, -1))
class Quiet(Sketch):
    def brush(self, L, ts):
        super().brush(L, ts)
        for a, b in zip(themes.TINT['hedge_glass'], (4852, 4853, 4854)): L[:, GREEN] = np.where(L[:, GREEN] == a, b, L[:, GREEN])
h = Quiet(68, 54, 57, rock('brown'), "0-53| 0", COVER, KEY, wood=['x_tree_glass', 'x_pine_glass', 'x_tree_glass'], wood2={'g': ['nt_teal_a', 'nt_teal_b']}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_')], steps='brown', shade='s', hedge='glass', ground=SN)
trunk = h.c == 'X'; far = ND.distance_transform_cdt(np.pad(trunk, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ridges = True
h.ht = np.minimum(far, 2); mass(h, 0, 5, (-6, 30), (3, 31), (7, 34), (7, 41), (4, 46), (-6, 46)); h.settle(); h.wet &= h.ht == 0; h.rocky |= h.ht > 0
h.flight(14, 35, 2, 2, 'brown')
h.raws += [(0, int(x), int(y), int(K.SH_GRASS[y % 2][x % 2])) for y, x in np.argwhere(GREEN)]
# ---- bark: on top of it, and under the inner line of it
RO = h.roles(); BARK = [P('N_f%d' % i) for i in range(4)]; STEP = {(a + i, b + j) for a, b, w, n, _ in h.flights for i in range(w) for j in range(n)}
for y, x in np.argwhere((h.ht == 2) & ((np.mgrid[0:54, 0:68][1] > 6) | (np.mgrid[0:54, 0:68][0] < 30))):
    x, y = int(x), int(y); q = RO.get((x, y))
    if (x, y) in STEP: continue
    h.raws.append((0, x, y, BARK[(y % 2) * 2 + x % 2]))
    if q: h.raws.append((1, x, y, h.F['grass'][q]))
near = ND.binary_dilation(h.wet, np.ones((3, 3))); h.raws += [(0, x, y, h.water) for (x, y), q in RO.items() if near[y, x] and h.ht[y, x] == 1 and q in ('s', 'e', 'se', 'ise') and x > 20]      # it lies in the water, not beside it
h.planks(33, 29, 35, 34, 'pier')
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
# ---- the saw somebody put down when they noticed
put(('fw_wood', 21, 37), ('fw_wood', 19, 38), ('nt_log', 23, 37)); T('cv_tools', (24, 35)); T('E_rubble0', (25, 32), (28, 29), (23, 36)); T('E_rubble1', (24, 30), (28, 33))
# ---- the altar and the glade; the stone in the north-west
put(('pf_shrine', 16, 21), ('pf_stonebench', 18, 27), ('pf_roadstone', 13, 8)); T('mn_wax', (15, 24), (18, 24)); T('mn_petals', (16, 24))
# ---- what came off the top of it
for q in (('x_dead_ash', 53, 14), ('x_dead_ash', 62, 14), ('x_dead_ash', 57, 21), ('x_dead_ash', 64, 20), ('x_dead_ash', 47, 11), ('x_pine_glass', 41, 11), ('x_pine_glass', 29, 23), ('x_tree_glass', 20, 17), ('x_pine_glass', 23, 45), ('x_pine_glass', 36, 42), ('x_tree_glass', 47, 26), ('x_pine_glass', 15, 45), ('x_pine_glass', 66, 24), ('x_pine_glass', 9, 25)): h.tree(*q)
T('mn_leaves0', (55, 12), (60, 17), (50, 23), (45, 13)); T('mn_leaves1', (58, 13), (52, 25), (63, 11), (48, 9)); T('mn_leaves2', (61, 20), (54, 16), (43, 14))
T('cv_fung0', (12, 38), (22, 26), (46, 14)); T('cv_fung1', (20, 26), (10, 28)); T('fw_drift1', (30, 37), (28, 21), (20, 11), (39, 7), (30, 45)); T('fw_tracks0', (30, 41), (26, 34), (33, 47)); T('hb_glint1', (37, 30), (32, 31))
put(('x_boulder_ice', 8, 44), ('x_boulder_ice', 45, 32))
# ---- who's here.  Everything that's too loud for anywhere else
L = h.life
Z_ = 'asleep on the trunk with her. At home nobody sleeps when she does'
L('EXPLOUD', 14, 32, 'sleeps', face='left', why='it snores. This is the only place it can go')
L('LOUDRED', 17, 32, 'sleeps', face='left', why=Z_); L('WHISMUR', 12, 33, 'sleeps', face='right', why=Z_); L('WHISMUR', 16, 34, 'stands', face='down', why='shouting as hard as it can. You can see it trying')
L('JIGGLYPUFF', 19, 31, 'stands', face='right', why='on the end of the trunk, singing. They\'re all asleep, so it thinks it\'s going well')
L('RILLABOOM', 17, 38, 'stands', face='up', why='drumming on the tree. It has never had such a good one, and it\'s the only one who knows')
L('NOIVERN', 43, 20, 'sleeps', face='right', why='hears a leaf come down four miles off. It gets one good sleep a year and has it here')
L('ELECTRODE', 31, 41, 'stands', face='left', why='went off this morning. Nobody minded'); L('KRICKETUNE', 33, 16, 'stands', face='up', why='conducting the bells')
L('BRONZONG', 41, 15, 'stands', face='left', why='has been ringing since Tuesday, and wonders why nobody comes')
L('MISDREAVUS', 29, 47, 'flies', [(33, 44), (30, 39), (27, 43)], face='right', why='gets right up behind people and screams, and goes away and thinks about it')
L('TOXTRICITY', 52, 8, 'stands', face='left', why='has come out here to write something quiet')
# ---- and everything that can't bear noise
L('HATTERENE', 16, 28, 'stands', face='up', why='in the glade, with her eyes shut. She has nobody\'s feelings in her head but her own'); L('HATENNA', 18, 28, 'stands', face='left', why='hers. It has let go of her skirt for the first time'); L('HATENNA', 14, 27, 'grazes', why='hers. It\'s playing')
L('PSYDUCK', 40, 30, 'swims', [(42, 27), (38, 32)], face='left', why='no headache'); L('SWANNA', 44, 24, 'swims', [(46, 26), (42, 32), (37, 31)], face='left', why='keeps clear of the ring in the water')
L('MEOWSTIC', 30, 36, 'stands', face='right', why='with its ears open, for once')
L('ZUBAT', 41, 8, 'stands', face='left', why='can\'t hear where the trees are, so it\'s sitting down till somebody comes'); L('ZUBAT', 46, 11, 'stands', face='right', why='the same. Neither of them knows the other\'s there')
L('AUDINO', 32, 22, 'stands', face='down', why='with a feeler against the bark, in case')
L('TREVENANT', 8, 28, 'stands', face='down', why='the only one who did hear. It felt it through the ground, and came')
# ---- the line
L('CHATOT', 36, 7, 'flies', [(35, 2)], face='up', why='in and out over the line. It has found out it does something')
L('FLETCHLING', 33, 3, 'stands', face='down', why='sings right up to the line and won\'t come over it'); L('STARLY', 32, 2, 'stands', face='down', why='the same')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
