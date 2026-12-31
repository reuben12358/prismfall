"""The Bone-Carters' Camp (930).
What it is: there's a white wall across the desert with a gap in it for the road, and every stone in it is somebody.
The big thing: the wall.  It comes in out of the dunes in the south, crosses the road, turns, and goes along behind the camp, and there it stops, because that's as far as they've got.  It's older than this war and the one
before.  The camp's in the crook of it.
Who's here: a Marowak that sets the stones and two Cubone that hand them up.  A Rolycoly that's what they write the names with.  Mudsdale with white ribbons.  A Kricketune that plays while the embalmer works, because she says
the song's what matters most.  Three Litwick, that turned up by themselves, and are lit every night for the ones who came in that day.
The small places: the end of the wall, and the stones for tomorrow; the ones off to one side, that nobody's put a name to yet; the flat stone with the scorch round it, that's kept clear; the embalmer's white tents; the cart
yard; the kitchen, on the far side of the wall, because of the smoke."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 44, 32; C = lambda: Canvas(W, H, '.'); P1 = K.P1; DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(W, H, 56, rock('sand'), "0-31| 0", C().text(), {}, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='sand', shade='e', hedge='dry', ground=DIRT)
WHITE = np.zeros((H, W), bool)
def up(n, *p): h.raise_(n, C().area('#', *p))
def wall(w, *p): m = C().run('#', w, *p) & (h.ht == 0); h.raise_(1, m); WHITE[:] |= m
# ---- the dunes: over the north of it, one steep one in the south-east with a pocket in it, and the edge of the map where the road isn't
up(1, (-2, -2), (46, -2), (46, 13.6), (43, 13.6), (42, 9), (38, 6), (33, 5), (27, 4), (20, 3), (14, 4), (9, 3), (3, 3), (1, 5), (1, 15), (-2, 15)); up(2, (14, -2), (46, -2), (46, 12), (44, 12), (43, 8), (39, 5), (33, 4), (28, 2), (21, 1), (15, 2)); up(3, (24, -2), (46, -2), (46, 7), (41, 4), (34, 2), (28, 0))
up(1, (46, 19), (43, 19), (41, 23), (43, 27), (43, 30), (38, 31), (36, 28), (31, 27), (24, 29), (16, 30), (10, 29), (4, 31), (1, 28), (1, 19), (-2, 19), (-2, 34), (46, 34)); up(2, (46, 20), (44, 20), (43, 23), (44, 27), (44, 31), (37, 32), (34, 29), (31, 28), (25, 30), (18, 31), (12, 34), (46, 34))
h.settle()
# ---- the wall
wall(2, (6, 33), (5, 28), (4, 24), (5, 20)); wall(2, (4, 13), (4, 10), (8, 9), (13, 9), (18, 7), (25, 7), (27, 9), (30, 9))
h.settle(); h.ridges = True; WHITE &= h.ht > 0; WHITE[29:] = False; h.rocky |= WHITE
# ---- the ground: the road, that goes round the scorched stone; the chalk dust, along the inside of the wall and thickest where they're working
of = lambda *ps: np.logical_or.reduce([C().area('#', *p) for p in ps]); way = lambda w, *p: C().run('#', w, *p)
road = way(4, (-3, 16.5), (10, 16.5), (19, 16.5), (25, 17.5), (33, 18), (38, 16.5), (47, 16.5)) | way(2, (2, 15), (2, 8)); dust = of(((5, 10), (14, 10), (19, 8), (26, 9), (33, 9), (35, 11), (30, 13), (23, 11), (16, 11), (9, 12), (6, 13)), ((6, 20), (8, 22), (7, 28), (6, 28)))
scorch = of(((18, 21), (20, 19), (23, 19), (25, 21), (25, 24), (22, 26), (19, 25), (17, 23)))
flat = h.ht == 0; GROUND = [('S_floorpatch_', dust & flat), ('E_floorpatch_', road & flat), ('L_floorpatch_', scorch & flat)]
if not hasattr(h, 'plain'):
    h.plain, h.late0 = h.paint, h.late; _sa, _ch = rock('sand')['rock']['nw'], rock('chalk')['rock']['nw']
    def paint():
        """the wall's chalk; the dunes are sand"""
        o = h.plain()
        for z in range(3): m = WHITE & (o[z] >= _sa) & (o[z] < _sa + 48); o[z][m] += _ch - _sa
        return o
    def late(L):
        h.late0(L); st = {}
        for fam, m in GROUND:
            m = h.two(m); sh = shapes(m)
            for y, x in np.argwhere(m): t = P1('%s%02d' % (fam, sh[y, x])); st[y, x] = [t] if sh[y, x] == 0 else st.get((y, x), [int(L[0, y, x])]) + [t]
        for (y, x), t in st.items():
            if not h.cl[y, x]: L[:, y, x] = (t + [0, 0])[:3] if len(t) < 4 else [t[0], t[-2], t[-1]]
        L[1, 21, 21], L[2, 21, 21] = P1('pf_stepstone0'), themes.SEAL          # the landing stone: flat, and you don't stand on it
    h.late, h.paint = late, paint
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; A, S = rock('chalk'), rock('sand')
stone = lambda *at: [h.tile(A['heap'][k], (x, y)) for x, y, k in at]; rubble = lambda *at: [h.tile(S['heap'][k], (x, y)) for x, y, k in at]; cone = lambda f, *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(f['big'])]
# ---- the gap in the wall, and the banner either side of it
P(('wr_ban_bone', 4, 10), ('wr_ban_bone', 5, 19), ('wr_ban_bone', 8, 10), ('fw_brazier', 5, 13))
# ---- where the wall's got to.  The stones for tomorrow are in a heap, and the chalk line's been snapped for them
stone((31, 9, 0), (32, 10, 1), (33, 9, 0), (31, 11, 1)); cone(A, (34, 9)); P(('wr_bonecart', 32, 12), ('wr_tripod', 36, 8)); h.tile('cv_tools', (30, 11)); h.tile('hb_rope', (27, 11))
# ---- the ones without a name.  They're kept off to one side, facing the road
stone((36, 12, 1), (38, 12, 0), (37, 14, 0), (35, 14, 1), (39, 10, 1)); h.tile('fw_peg', (36, 13), (38, 13))
# ---- the elder's fire
P(('wr_tent_bone', 18, 9), ('wr_tent_bone', 22, 8), ('pf_logbench', 19, 13), ('pf_logbench', 25, 13), ('hb_barrel2', 21, 9)); h.tile('wr_firering', (23, 14))
# ---- the kitchen, round the back
P(('fw_rack', 3, 5), ('hb_tables', 4, 7), ('hb_barrel2', 1, 10), ('fw_wood', 8, 7), ('fw_smoke_w', 5, 5)); h.tile('wr_firering', (3, 8)); rubble((9, 5, 0), (12, 6, 1))
# ---- the cart yard
P(('wr_bonecart', 13, 20), ('wr_bonecart', 9, 20), ('pf_wagon', 14, 23), ('hb_barrel2', 11, 23), ('wr_supply', 10, 26), ('pf_hayrick', 14, 27)); h.tile('wr_sacks', (12, 26), (13, 25)); h.tile('wr_rut0', (8, 18), (15, 18), (28, 19), (36, 17)); h.tile('wr_rut1', (12, 18), (24, 18), (33, 19), (39, 16))
# ---- the lookout's end of the wall
P(('x_boulder_sandstone', 4, 28), ('x_boulder_sandstone', 6, 29), ('wr_tripod', 7, 22), ('pf_logbench', 8, 27)); stone((7, 20, 1), (7, 28, 0))
# ---- the scorched stone
h.tile('wr_ember0', (19, 21), (24, 23)); h.tile('wr_ember1', (23, 20), (20, 24)); P(('wr_ban_bone', 17, 19))
# ---- the embalmer's
P(('wr_tent_w', 35, 21), ('wr_tent_w', 30, 21), ('hb_washline', 37, 25), ('hb_salt1', 28, 22), ('hb_barrels', 34, 21), ('hb_boxes', 39, 22), ('mn_sheet_sofa', 31, 25), ('mn_sheet_sofa', 34, 25), ('mn_sheet_sofa', 32, 27), ('mn_sheet_sofa', 35, 27))
P(('wr_tent_bone', 24, 25), ('hb_barrel2', 29, 25))
# ---- the east end, where it turns into the Dry Tide
P(('pf_signpost', 40, 12), ('pf_whalebone', 41, 18), ('pf_whalebone', 42, 12)); h.tile('cs_shell0', (39, 19), (42, 19)); h.tile('cs_shell1', (41, 26)); h.tile('wr_bones0', (39, 26), (37, 10)); rubble((38, 19, 0), (42, 21, 1), (39, 29, 0)); h.tile('wr_ripple0', (15, 6), (28, 6), (12, 13)); h.tile('wr_ripple1', (35, 7), (40, 24), (20, 6)); h.tile('wr_ripple2', (26, 21), (16, 26))
h.tree('x_dead_bone', 11, 6); h.tree('x_dead_bone', 17, 27); h.tree('x_dead_bone', 1, 23)
# ---------------- who's here
L = h.life
L('MAROWAK', 31, 8, 'stands', face='left', why='sets the stones.  Knocks each one twice, and listens')
L('CUBONE', 34, 8, 'stands', face='up', why='hands them up')
L('CUBONE', 30, 12, 'stands', face='up', why="hands them up.  Hasn't dropped one yet")
L('CUBONE', 35, 15, 'stands', face='up', why='sits with the ones that have no name.  Nobody told it to')
L('ROLYCOLY', 26, 11, 'stands', face='up', why="is the charcoal.  They write the names with a corner of it")
L('LITWICK', 16, 9, 'stands', face='down', why='lit for one of the ones who came in today')
L('LITWICK', 14, 12, 'stands', face='down', why='and another')
L('LITWICK', 11, 11, 'stands', face='down', why='and another.  They turned up by themselves the first night')
L('MUDSDALE', 11, 21, 'stands', face='left', why='in harness, between two carts, with the ribbon in its mane')
L('MUDSDALE', 16, 21, 'sleeps', face='left', why='out of harness until tonight')
L('MUDBRAY', 16, 25, 'stands', face='down', why="at the hay.  Will be let to pull something next year")
L('KRICKETUNE', 33, 20, 'stands', face='left', why='plays while the embalmer works.  It knows the song better than she does')
L('NACLI', 27, 23, 'stands', face='right', why="is the salt, and doesn't mind")
L('DUSCLOPS', 17, 13, 'stands', face='down', why='walks in front of the carts at night with its eye lit.  By day it stands about being no trouble')
L('DRIFLOON', 17, 22, 'flies', path=[(18, 23), (16, 22)], face='left', why="tied to the wagon, to make it lighter.  It isn't clear that it does")
L('HIPPOWDON', 41, 28, 'sleeps', face='left', why='has slept in that pocket since before there was a camp')
L('VULLABY', 5, 9, 'stands', face='up', why='has been given a job in the kitchen, so as to give it something else to think about')
L('HOUNDSTONE', 6, 18, 'sleeps', face='left', why='sleeps in the gap, and every cart goes round it')
L('GREAVARD', 7, 14, 'stands', face='right', why='counts them in')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
