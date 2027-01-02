"""Aurelia, the Air Halls (825).
1. What it is: an aquarium, and you're what's in it.  The Court built it to walk dry under the strait and look at the sea.  The Court went.  The sea's still looking.
2. The one big thing: the glass.  All round, and at the top of the stair a whole wall of it, with the red seats still in rows in front.
3. Who lives here: on the inside, whoever came in out of the wet; on the outside, the audience.
4. Small places: the cloakroom, where they left their umbrellas before a walk along the bottom of the sea; the cracked pane, and what's sitting on it; the bath, with the water lying over to one side; the east hall, which hasn't
   got an east any more, and the band's things down at the water's edge where they slid; the Calloways' iron door, and what goes up their stair one spoon at a time.
Which way it fell: over to the right, the same as the Spires.  So whatever wasn't screwed down is against a right-hand wall, the water lies to the right of its basin, and on the left there are only the marks.
The left is the cliff.  The Calloways' stair comes down inside it.
BUILT OF       The same white stone as the Spires, and glass wherever there was something to look at: the great window, the long passage, the panes at the ends of the little ones.  A wall here is a white kerb round a lit
               room, with the dark on the other side of it.  The ballroom's wall has gone in four pieces, and you can see what it was made of.
OUTSIDE        Further down, the lower town: two of its round towers, whole, and an arch and a half.  They're the towers you'll have swum past on your way in.
(Ford, 2027-01-02: the three painted towers are off, and the grey walls and light strips a script had put round the rooms are white stone now.  The light's only in the glass.  Every square's as open or as shut as it was.)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 56; P1 = K.P1; SEA = RC.vauto('rejuvenation', 'Sea deep', 0)
class Glass(Hung):
    """Rooms with the sea round them.  h.sky is the sea outside; the walls, which stand in it, are h.iron.  h.in_ is the sea inside, and it has no edge against the sea outside where the wall's gone"""
    def roles(self): return {k: v for k, v in super().roles().items() if self.rocky[k[1], k[0]]}
    def late(self, L):
        Sketch.late(self, L); near = ND.binary_dilation(self.sky, np.ones((3, 3))); out = self.sky.copy()
        for z, x, y, t in self.iron: out[y, x] = False
        s = shapes(self.in_ | out)
        for y, x in np.argwhere(near & (L[0] == 0)): L[0, y, x] = SEA
        for y, x in np.argwhere(self.sky): L[:, y, x] = SEA, 0, 0
        for y, x in np.argwhere(self.sky & ND.binary_dilation(self.in_, np.ones((3, 3)))): L[2, y, x] = 505         # you can swim in the ballroom, but not out of it
        for y, x in np.argwhere(self.in_): L[0, y, x] = SEA + s[y, x]
        for z, x, y, t in self.iron: L[z, y, x] = t
d = Canvas(W, H, "'")
# ================ the cliff
d.area('#', (-1, -1), (21, -1), (21, 1), (20, 4), (10, 4), (10, 13), (8, 17), (3, 17), (3, 24), (2, 31), (1, 38), (-1, 40))
# ================ the rooms
for x0, y0, x1, y1 in ((10, 9, 21, 14), (22, 7, 26, 14), (27, 8, 42, 14),                                # the lobby: the gold wall, the vault, the great window
                       (18, 18, 31, 36), (18, 37, 30, 44), (20, 45, 28, 48), (16, 49, 33, 53),           # the middle hall, the long glass, the way in
                       (3, 21, 12, 38), (13, 21, 17, 23), (13, 32, 17, 33),                              # the bath, and its two passages
                       (32, 21, 35, 23), (36, 21, 45, 24), (36, 25, 42, 25), (36, 26, 39, 26), (36, 27, 37, 27)): d.g[y0:y1 + 1, x0:x1 + 1] = '.'          # and the ballroom, as far as it goes
d.area('~', (36, 25), (45, 24), (45, 34), (42, 36), (36, 36), on="'")
d.g[25:31, 8:12] = '~'; d.g[28:32, 23:28] = '~'                                                           # what's left in the basins, over on the right-hand side
COVER = d.text()
G4 = [[P1('lm_pave0'), P1('lm_pave1')], [P1('lm_pave2'), P1('lm_pave4')]]
h = Glass(W, H, 59, rock('slate'), "0-55| 0", COVER, {}, water=('auto', 'Sea deep', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk', shade='n', hedge='night', ground=G4, ease=False)
cliff = d.g == '#'; h.sky = d.g == "'"; h.in_ = d.g == '~'; h.rocky[:] = cliff; h.ridges = True; h.iron = []; h.ht[:] = 0; h.wild[:] = False
far = ND.distance_transform_cdt(np.pad(cliff, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht[cliff] = np.minimum(far, 4)[cliff]; h.settle()
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (far[y, x] - 1) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(cliff)]
F = lambda x, y, t: h.raws.append((0, x, y, P1(t)))
def up(name, x, y, z=None):
    """something that stands in the sea: a wall, a pane, a column"""
    S = K.STAMPS[name]
    for l in range(3):
        for j in range(S['h']):
            for i in range(S['w']):
                t = int(S['layers'][l][j][i])
                if t: h.iron.append((l if z is None else z, x + i, y + j, t))
def shut(x, y): h.iron.append((2, x, y, 505))
def st(name, c, r, x, y, z=1, shut_=True):
    """one square of the white stone, standing in the sea"""
    t = max(K.STAMPS[name]['layers'][q][r][c] for q in range(3)); h.iron.append((z, x, y, t)); shut_ and z < 2 and shut(x, y)
def glass(x, y0, y1):
    """a pane end on: gold, light, gold"""
    for y in range(y0, y1 + 1): up('lm_strip_v_on', x, y); shut(x, y)
def side(x, y0, y1, to='e', foot=False):
    """a wall running away from you, white, hard up against the room: to says which side of it the room is on.  foot: where it ends in the open and you see its face"""
    n = 'stw_wall_v2' if to == 'e' else 'stw_wall_v'
    for y in range(y0, y1 + 1): st(n, 0, 0 if not foot or y < y1 - 1 else 1 if y == y1 - 1 else 2, x, y)
def front(x0, x1, y, deep=2, on='lm_plaza0', turn='we'):
    """the near side of a room, from outside: the top of the wall, and its face going down into the dark.  on: the floor that runs up to it; turn: the ends where it turns the corner into a wall running away"""
    for x in range(x0, x1 + 1):
        h.iron.append((0, x, y, P1(on))); st('stw_wall_m', 0, 0, x, y)
        for j in range(1, deep + 1): st('stw_wall_w' if x == x0 and 'w' not in turn else 'stw_wall_e' if x == x1 and 'e' not in turn else 'stw_wall_m', 0, 2 if j == deep else 1, x, y + j)
    for k, x, c, n in (('w', x0 - 1, 2, 'stw_wall_v2'), ('e', x1 + 1, 1, 'stw_wall_v')):
        if k in turn:
            st(n, 0, 1, x, y); st('stw_wall_corners', c, 1, x, y, 2)                                                                # the corner of the coping, and the face of the wall under it
            for j in range(1, deep + 1): st(n, 0, 2 if j == deep else 1, x, y + j)
def pane(x0, x1, y, n, posts=()):
    """the far side of a room, which is the one you can see through: a gold rail, n rows of sea, and the sill at y"""
    for x in range(x0, x1 + 1): up('lm_strip_h_on', x, y - n - 1); shut(x, y - n - 1); st('stw_wall_m', 0, 0, x, y)
    for x in posts: up('lm_pillar', x, y - 2)
def gold(x0, x1, y, n=1):
    """a wall that's only a wall"""
    for x in range(x0, x1 + 1):
        k = 'w' if x == x0 else 'e' if x == x1 else 'm'; m = '1' if k == 'm' and x % 3 == 0 else ''
        up('Y_lip' + k + m, x, y - n - 1); up('Y_base' + k, x, y)
        for j in range(n): up('Y_face' + k + m, x, y - 1 - j)
def lay(x0, y0, x1, y1, *t, but=()):
    """a floor, a square at a time"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if d.g[y, x] == '.' and (x, y) not in but: F(x, y, t[(x * 5 + y * 3 + x * y) % len(t)])
def carpet(x0, y0, x1, y1, open_=''):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            k = ('n' if y == y0 and 'n' not in open_ else 's' if y == y1 and 's' not in open_ else '') + ('w' if x == x0 else 'e' if x == x1 else ''); h.raws.append((1, x, y, P1('lm_carpet_' + (k or 'c'))))
def basin(x0, y0, x1, y1, dry):
    """a kerb, the far side of it going down, and the lining where the water's run off it; dry: the last column with no water in"""
    for x in range(x0, x1 + 1): F(x, y0 - 1, 'lm_kerbS'); F(x, y1 + 1, 'lm_kerbN'); h.raws.append((1, x, y0, max(K.STAMPS['stw_wall_m']['layers'][z][2][0] for z in range(3)))); h.raws.append((2, x, y0, 505))
    for y in range(y0, y1 + 1): F(x0 - 1, y, 'lm_kerbE'); F(x1 + 1, y, 'lm_kerbW')
    for y in range(y0, y1 + 1):
        for x in range(x0, dry + 1): F(x, y, 'T_f1'); h.raws.append((2, x, y, 505))
put = h.put
# ================ floors
lay(10, 7, 42, 14, 'lm_plaza0', 'lm_plaza1'); lay(18, 18, 31, 36, 'lm_plaza0', 'lm_plaza1'); lay(36, 21, 45, 27, 'lm_plaza0', 'lm_plaza1'); lay(3, 21, 12, 38, 'Y_f0', 'Y_f1', 'Y_f2')
for x, y in ((20, 38), (27, 44), (22, 50), (30, 52), (15, 22), (33, 23)): F(x, y, 'lm_pave3')
# ================ the lobby
gold(10, 21, 8, 2); gold(22, 26, 6, 2); pane(27, 42, 7, 5, (29, 32, 38, 41)); glass(43, 1, 14); front(10, 21, 15, turn='w'); front(27, 42, 15, turn='e'); side(9, 9, 14)
up('lm_vault', 23, 4)
for y in range(15, 18):
    for x in range(22, 27): h.iron += [(0, x, y, P1('lm_plaza0')), (1, x, y, P1('mn_stair_' + ('l' if x == 22 else 'r' if x == 26 else 'm'))), (2, x, y, 0)]
carpet(23, 8, 25, 14, 's')
# ================ the middle hall, the long glass, and the way in
side(17, 18, 20); side(17, 24, 31); side(17, 34, 36); side(32, 18, 20, 'w'); side(32, 24, 36, 'w'); glass(17, 37, 44); glass(31, 37, 44); front(18, 18, 45, on='lm_pave0', turn='w'); front(30, 30, 45, on='lm_pave0', turn='e')
side(19, 45, 48); side(29, 45, 48, 'w'); gold(16, 18, 48, 0); gold(30, 33, 48, 1); side(15, 47, 53); side(34, 46, 53, 'w'); front(16, 33, 54, 1, 'lm_pave0')
basin(21, 27, 27, 31, 22); h.put('lm_sun', 22, 32)
for y in range(41, 54): F(22, y, 'lm_inlay_v'); F(26, y, 'lm_inlay_v')
for x in range(23, 26): F(x, 40, 'lm_inlay_h')
F(22, 40, 'lm_inlay_se'); F(26, 40, 'lm_inlay_sw'); carpet(23, 41, 25, 53)
lay(23, 18, 25, 24, 'lm_pave5', 'lm_pave6', 'lm_pave7'); carpet(28, 18, 30, 24)
for x, y in ((14, 9), (15, 9), (18, 9), (19, 9), (20, 9), (31, 13), (32, 13), (38, 11), (39, 11), (40, 9), (40, 13), (19, 28), (18, 28), (18, 35)): F(x, y, 'lm_pave5')         # and where other things were
#                           # where the hall's carpet was, and where it is
# ================ the bath
gold(3, 12, 20, 1); pane(13, 17, 20, 1); front(13, 17, 24, on='lm_pave0', turn=''); pane(13, 17, 31, 1); front(13, 17, 34, on='lm_pave0', turn=''); side(13, 25, 28, 'w'); side(13, 35, 38, 'w'); front(3, 12, 39, on='fl_yellow'); side(2, 18, 38)
basin(5, 24, 11, 30, 7)
# ================ the ballroom
pane(32, 35, 20, 1); front(32, 35, 24, on='lm_pave0', turn=''); gold(36, 45, 20, 1); side(46, 18, 24, 'w'); side(35, 25, 31, 'e')
# ================ what works: the wheels
for x, y in ((7, 23), (24, 26), (41, 23)): put('cv_sluice', x, y)
put('mn_plinth', 20, 42)
# ================ the Calloways' door, and a bit of the stair behind it
IRON = 26037
h.iron += [(1, 10, 7, IRON), (1, 10, 8, IRON), (1, 11, 7, P1('Y_Nm')), (0, 11, 8, P1('T_f1')), (1, 11, 8, P1('st_slate1')), (2, 11, 8, 505)]
# ================ what's on the walls.  Every picture hangs over to the right
for n, x, y in (('mn_portK_c', 14, 6), ('mn_portQ_c', 16, 6), ('mn_portL_c', 19, 6), ('mn_portF_c', 21, 6), ('mn_sconce', 13, 6), ('mn_sconce', 18, 6), ('mn_portX_c', 4, 19), ('mn_portL_c', 11, 19), ('mn_portQ_c', 38, 19), ('mn_portK_c', 44, 19), ('mn_sconce', 31, 47), ('mn_oculus', 7, 18), ('mn_oculus', 41, 18)): up(n, x, y, 2)
# ================ what was screwed down: the seats, the lights, the left-hand columns
for x, y in ((29, 9), (31, 9), (36, 9), (38, 9), (29, 11), (31, 11), (36, 11), (29, 13), (36, 13), (38, 13)): put('mn_sofa_up', x, y)
for x, y in ((21, 9), (27, 9), (22, 41), (26, 41), (20, 50), (28, 50), (19, 23), (4, 22), (12, 35)): put('mn_candelabra', x, y - 1)
for x, y in ((19, 26), (19, 31), (19, 36), (30, 36)): put('lm_pillar', x, y - 2)
put('mn_armour', 26, 9); put('mn_palm_big', 18, 42); put('mn_fountain', 6, 35); put('lm_grate_off', 9, 37)
for x, y in ((21, 47), (28, 47)): put('mn_palm', x, y - 1) if x != 21 else None
# ================ what wasn't
for n, x, y in (('mn_clock', 42, 8), ('mn_china', 41, 10), ('mn_sideboard2', 41, 12), ('mn_statue', 42, 13), ('mn_trunk', 41, 14), ('mn_chairR_left', 40, 12), ('mn_bust', 40, 13),
                ('nr_colfall', 29, 26), ('mn_books2', 30, 27), ('mn_sofaG', 30, 29), ('mn_globe', 31, 30), ('mn_chair_left', 30, 31), ('mn_clock', 31, 31), ('mn_trunk', 30, 33), ('mn_chair_down', 31, 33),
                ('mn_rail', 30, 49), ('mn_coat', 32, 49), ('mn_coat', 33, 50), ('mn_umbrella', 32, 51), ('mn_umbrella', 33, 52), ('mn_umbrella', 31, 51), ('mn_mirror', 33, 48),
                ('mn_bench', 11, 33), ('mn_bench', 11, 37), ('mn_bench', 10, 38), ('mn_umbrella', 12, 36)): put(n, x, y)
for i, (x, y) in enumerate(((13, 11), (17, 10), (19, 12), (15, 13), (28, 12), (20, 28), (18, 33), (21, 20), (18, 24), (19, 38), (17, 51), (18, 50), (20, 52), (4, 26), (3, 34), (4, 37), (5, 33), (37, 22), (39, 22))): put('mn_dust%d' % (i % 3), x, y)
# ================ the ballroom: the band's things, and where the floor went
put('mn_piano', 38, 24); put('mn_harp', 44, 22); put('mn_gramophone', 36, 26); put('mn_chairR_left', 43, 24)
h.raws += [q for n, x, y in (('mn_chairR_down', 40, 28), ('mn_chairR_right', 43, 27), ('mn_trunk', 38, 29)) for q in ((1, x, y, int(K.STAMPS[n]['layers'][1][0][0])), (2, x, y, 505))]
for x, y in ((39, 31), (44, 29)): put('nr_col', x, y - 1)
for x in range(40, 44): h.iron += [(0, x, 33, P1('lm_plaza%d' % (x % 2))), (1, x, 33, 0), (2, x, 33, 0), (2, x, 34, 505), (1, x, 34, max(K.STAMPS['stw_wall_' + ('w' if x == 40 else 'e' if x == 43 else 'm')]['layers'][z][2][0] for z in range(3)))]
side(46, 26, 28, 'w', True); side(46, 30, 31, 'w', True); side(35, 33, 34, 'e', True)                # what's left of its walls
# ================ the crack, and what gets in round the edges of what's on it
for n, x, y in (('fw_crack1', 31, 40), ('fw_crack0', 31, 41), ('fw_crack2', 31, 42)): h.iron += [(0, x, y, P1('lm_strip_v_on')), (1, x, y, P1(n)), (2, x, y, 505)]
for n, x, y in (('hb_glint0', 29, 41), ('hb_glint3', 30, 43), ('hb_glint1', 29, 42), ('hb_glint2', 37, 26), ('hb_glint0', 41, 25), ('hb_glint1', 39, 25)): put(n, x, y)
# ================ light on the glass
for i, (x, y) in enumerate(((28, 3), (31, 5), (34, 2), (37, 4), (40, 3), (42, 5), (30, 2), (39, 6), (14, 19), (16, 19), (33, 19), (15, 30))): up('gd_sheen%d' % (i % 2), x, y, 1)
# ================ and out there, further down, the town
def drum(x, y, rows):
    """a round tower of the Spires, as many courses of it as are left"""
    for j, r in enumerate(rows):
        for c in (0, 1): st('stw_tower_round', c, r, x + c, y + j)
        if j > len(rows) - 3: st('stw_tower_round', 2, r, x + 2, y + j, 2)
drum(37, 39, (0, 1, 2, 3, 4, 3, 4, 5)); drum(44, 45, (0, 1, 2, 3, 4, 5))
for i, c in enumerate((1, 2, 3, 0, 1, 2, 3)):                                                     # and a bit of the lower town's arcade
    for j in (0, 1, 2): st('stw_bridge_land', c, j, 36 + i, 50 + j)
for x in (36, 40):
    for c in (0, 1): st('stw_tower_round', c, 5, x + c, 53)
HEAD = int(K.STAMPS['lm_arclamp']['layers'][2][0][0])
for x, y in ((35, 48), (37, 49), (40, 49), (42, 51), (45, 53), (42, 54), (46, 46)): h.iron += [(1, x, y, HEAD), (2, x, y, 505)]
for i, (x, y) in enumerate(((36, 40), (41, 40), (45, 43), (35, 43), (42, 46), (47, 50), (14, 43), (11, 46), (13, 51), (8, 44), (6, 6), (44, 9), (46, 14), (45, 38))): up('gd_sheen%d' % (2 + i % 2), x, y, 1)
# ================ the way out
for x in range(23, 26): h.iron += [(0, x, 54, P1('lm_pave0')), (1, x, 54, P1('lm_stair_' + 'lmr'[x - 23])), (2, x, 54, 505)]
L = h.life
# ---- the audience
L('DONDOZO', 35, 6, 'swims', [(36, 6)], face='down', why='has the middle of the front row, on its side of the glass', turns=False); L('LUMINEON', 41, 4, 'flies', [(28, 5), (41, 3)], why='the evening show; it goes past the window and back'); L('FINNEON', 40, 5, 'flies', [(29, 4), (42, 5)], why='in the show'); L('FINNEON', 39, 3, 'flies', [(28, 3), (40, 4)], why='in the show, and behind')
L('STARMIE', 16, 38, 'swims', [(16, 44)], face='right', why='up and down the one pane; that\'s why you can see through it', turns=False); L('BRUXISH', 32, 42, 'swims', [(32, 43)], face='left', why="there's another one in the glass and it won't back down", turns=False)
L('INKAY', 14, 28, 'swims', [(16, 28)], face='down', why='hanging in the gap between two rooms, seeing both'); L('SHARPEDO', 33, 39, 'flies', [(35, 45), (37, 47), (36, 39)], why='up and down outside the long glass; the only one here for a different reason')
# ---- in out of the wet
L('TATSUGIRI', 34, 9, face='up', why='got in; the big one couldn\'t.  They look at each other', turns=False); L('QUAGSIRE', 31, 13, face='up', why="came in for the show, some time ago.  It hasn't finished", turns=False)
L('BISHARP', 22, 9, face='down', why="guards the vault with the other one, and hasn't noticed the other one's only armour", turns=False)
L('HONCHKROW', 15, 10, face='down', why='came down the stair from Underveil; it does the counting'); L('MURKROW', 40, 10, 'flies', [(30, 8), (14, 11), (30, 12)], why='brings the spoons over from the sideboard, one at a time'); L('MURKROW', 17, 12, 'flies', [(30, 10), (39, 11), (28, 13)], why='the same, going the other way')
L('KLANG', 10, 22, face='down', why='turns when the wheel does'); L('MUK_1', 9, 37, face='down', why='lives in the drain, and comes up to see what else is going down it')
L('ARAQUANID', 20, 28, 'walks', [(20, 34)], why='wears its own water to come in here; everybody else has to choose'); L('TOXAPEX', 30, 41, face='left', why="sat down on the crack because of the draught.  It's all that's keeping the sea out", turns=False)
L('GOLETT', 30, 52, face='left', why="still has everybody's coats")
L('KRABBY', 37, 24, 'walks', [(37, 25)], why='up and down in front of the keys; the only tune anybody\'s played here since'); L('CRAWDAUNT', 42, 25, face='down', why="keeps the tide back.  It's never come further than this", turns=False); L('BARBARACLE', 42, 33, face='up', why='has the last of the dance floor')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
