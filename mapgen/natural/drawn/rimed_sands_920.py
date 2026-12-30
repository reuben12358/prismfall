"""The Rimed Sands (920).
What it is: Isenmar brought its own winter, three walls of it, and stood them up across a desert.  It's melting from one side.
The big thing: the three lines, on the slant, all facing the same way.  The first is whole and blue and you can walk along the top of it.  The second isn't there any more: two stumps, and the field where it was.
The third is ice on the side that looks home and wet sand on the side that looks at the enemy.
Who lives here: an army that likes the cold, at work.  Glaceon that breathe on the walls, dusk and dawn, and the ones at the third line, who are losing.  An Avalugg that is the gate.  Swinub digging the second line out
again.  A Delibird with the post.  And on the ice, which is there because somebody tried to drown the place, children's Pokemon, sliding.
The small places: the sled-yard, with the forts drawn up in a ring; the sea that got this far and was stopped, with a boat still in it; the horn; the dressing station, with bandages on the line; the bone-carters, out past
the third wall under a white flag, because both sides let them.  0 the sand, 2 the walls, 3 the watch.
The field in the middle is kept bare on purpose: the battle is fought on it, and the glass is laid over it square by square."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
C = lambda: Canvas(60, 36, '.')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(60, 36, 56, rock('sand'), "0-35| 0", C().text(), {}, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='ice', shade='e', hedge='dry', ground=DIRT)
ICE = np.zeros((36, 60), bool)
def up(n, *p, ice=True):
    m = C().area('#', *p); h.raise_(n, m); ICE[m] = ice
# ---- the first line: whole.  North of the road, with a stair up the end of it; and south
up(1, (17, -2), (26, -2), (25, 3), (23, 6), (21, 8), (20, 11), (13, 11), (14, 8), (16, 4)); up(2, (18, -2), (25, -2), (24, 3), (22, 5), (20, 8), (19, 10), (14, 10), (15, 8), (17, 4))
up(1, (0, 19), (9, 19), (8, 23), (6, 27), (-2, 27), (-2, 20)); up(2, (1, 20), (8, 20), (7, 23), (5, 26), (-2, 26), (-2, 21))
# ---- the bank the sea came over, between the first line and the second
up(1, (24, -2), (33, -2), (33, 3), (24, 3)); up(2, (24, -2), (33, -2), (33, 2), (24, 2)); up(3, (24, -2), (33, -2), (33, 1), (24, 1))
# ---- the second: what's left of it
up(1, (31, -2), (38, -2), (38, 3), (36, 5), (36, 8), (32, 8), (32, 4)); up(2, (32, -2), (37, -2), (37, 2), (35, 4), (35, 7), (33, 7), (33, 3)); up(1, (31, 32), (33, 31), (35, 31), (36, 33), (37, 38), (28, 38), (29, 34))
# ---- the third: the watch stands on the north end of it, where the dune was high to start with
up(1, (37, -2), (62, -2), (62, 13), (59, 13), (58, 8), (56, 5), (54, 7), (47, 7), (46, 9), (38, 9), (37, 5)); up(2, (38, -2), (62, -2), (62, 4), (55, 4), (53, 6), (46, 6), (45, 8), (39, 8), (38, 5)); up(3, (39, -2), (62, -2), (62, 3), (54, 3), (52, 5), (45, 5), (44, 7), (40, 7), (39, 4))
up(1, (41, 18), (49, 18), (48, 22), (46, 26), (44, 32), (36, 32), (37, 29), (39, 27), (40, 22)); up(2, (42, 19), (48, 19), (47, 22), (45, 26), (43, 31), (37, 31), (38, 29), (40, 27), (41, 22))
# ---- dunes that were here first
up(1, (-2, 30), (2, 30), (3, 33), (6, 34), (6, 38), (-2, 38), ice=False); up(1, (11, 34), (12, 31), (14, 30), (17, 30), (17, 34), (24, 34), (30, 34), (30, 38), (10, 38), ice=False)
up(1, (36, 34), (44, 34), (50, 32), (56, 29), (62, 27), (62, 38), (36, 38), ice=False); up(2, (46, 35), (51, 33), (57, 30), (62, 28), (62, 38), (46, 38), ice=False)
h.settle(); h.ridges = True
# ---- and the ridge down the east side, that the Steamline is on the other side of
up(4, (55, -2), (62, -2), (62, 2), (56, 2), ice=False); up(5, (57, -2), (62, -2), (62, 1), (58, 1), ice=False); up(1, (59, 17), (62, 17), (62, 30), (56, 30), (58, 26), (58, 20), ice=False)
h.settle()
# ---- how far the cold reaches: the walls are ice as far east as this line, and then they're what they were made of
thaw = C().area('#', (56, -2), (62, -2), (62, 12), (50, 12), (49, 6), (52, 4), (52, 1)) | C().area('#', (45, 17), (62, 17), (62, 38), (39.6, 38), (40, 30), (42, 28), (42, 25), (44, 23), (44, 20)); ICE &= ~thaw; h.rocky |= ICE & (h.ht > 0)
# ---- the ground: frozen a yard deep in the west and not at all in the east.  Trodden where they tread
of = lambda *ps: np.logical_or.reduce([C().area('#', *p) for p in ps]); way = lambda w, *p: C().run('#', w, *p)
frost = of(((-2, -2), (40, -2), (41, 9), (47, 12), (46, 17), (41, 18), (39, 24), (36, 30), (31, 30), (31, 22), (27, 20), (18, 20), (18, 28), (13, 31), (11, 38), (-2, 38)))
damp = of(((51, 21), (54, 21), (55, 24), (52, 25)), ((46, 28), (49, 27), (50, 29), (47, 30)), ((42, 9), (47, 11), (62, 12), (62, 17), (49, 18), (48, 24), (46, 31), (40, 33), (42, 28), (47, 21), (47, 17), (42, 17)))
road = way(4, (-3, 15), (9, 15), (14, 14.6), (27, 15.4), (36, 15), (48, 15), (63, 15)) | way(3, (10, 15), (10, 19), (9, 24), (8.6, 29), (8.6, 38)) | way(3, (9, 15), (9, 9)) | way(3, (41.5, 15), (41.5, 9))
pond = of(((25, 3), (30, 3), (30, 6), (31, 8), (30, 11), (27, 12.4), (23, 12), (21, 10), (22, 8), (25, 6))); glass = of(((54, 18), (59, 17), (59, 26), (57, 27), (55, 24), (53, 21)))
flat = (h.ht == 0) & ~h.box(47, 7, 57, 11); GROUND = [('S_floorpatch_', frost), ('cs_wet_', damp & flat), ('E_floorpatch_', road & flat), ('gd_ice_', pond & flat), ('gd_floor_', glass & flat)]
h.flight(15, 9, 3, 2, 'ice'); h.flight(2, 25, 3, 2, 'ice'); h.flight(40, 6, 3, 3, 'ice'); h.flight(38, 30, 3, 2, 'sand')
# ---- the islet: tile for tile, because it's a puzzle, and shut on the sides it was shut on
h.lay(920, 47, 7, 57, 11, only=['gd_ice_%02d' % i for i in range(48)] + ['gd_shard2'])
if not hasattr(h, 'plain'):
    h.plain, h.late0 = h.paint, h.late; _sa, _ic = rock('sand')['rock']['nw'], rock('ice')['rock']['nw']
    def late(L):
        """the ground, one sort on another: frost, then damp, then what's been trodden, then ice and glass"""
        h.late0(L); st = {}
        for fam, m in GROUND:
            m = h.two(m); sh = shapes(m)
            for y, x in np.argwhere(m): t = K.P1('%s%02d' % (fam, sh[y, x])); st[y, x] = [t] if sh[y, x] == 0 and fam != 'cs_wet_' else st.get((y, x), [int(L[0, y, x])]) + [t]
        for (y, x), t in st.items():
            if h.cl[y, x]:
                if L[0, y, x] == DIRT: L[0, y, x] = t[0]
            elif not (h.rocky[y, x] and h.ht[y, x]): L[:, y, x] = (t + [0, 0])[:3] if len(t) < 4 else [t[0], t[-2], t[-1]]
    def paint():
        """a wall is ice where the cold still reaches: the same pieces off the other sheet"""
        o = h.plain()
        for z in range(3): m = ICE & (o[z] >= _sa) & (o[z] < _sa + 48); o[z][m] += _ic - _sa
        return o
    h.late, h.paint = late, paint
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; I, S = rock('ice'), rock('sand')
cone = lambda f, *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(f['big'])]; rubble = lambda f, *at: [h.tile(f['heap'][k], (x, y)) for x, y, k in at]
P(('pf_signpost', 3, 11), ('wr_sledfort', 0, 17))
# ---- where the sea was stopped: it came over the bank, and that's as far as it got.  There's a boat in it
P(('fw_fall', 26, 0), ('fw_boat', 27, 6), ('x_boulder_ice', 31, 10), ('fw_sled', 20, 12)); rubble(I, (24, 5, 0), (31, 5, 1), (30, 4, 0)); h.tile('fw_crack0', (24, 9), (29, 10)); h.tile('fw_crack1', (25, 11), (28, 5))
# ---- the sled-yard: the forts in a ring, the fire in the middle.  They were dragged here black side to the east
P(('wr_sledfort2', 0, 3), ('wr_sledfort2', 4, 1), ('wr_sledfort', 11, 5), ('wr_sledfort', 11, 2), ('wr_sledfort2', 1, 8), ('wr_tent_b', 0, 5), ('wr_tent_b', 5, 3), ('fw_rack', 4, 9), ('fw_wood', 8, 3), ('pf_logbench', 5, 7), ('pf_logbench', 10, 8), ('fw_sled', 11, 10), ('wr_ban_ise', 14, 3), ('wr_ban_ise', 3, 1), ('hb_barrel2', 10, 2))
h.tile('wr_firering', (8, 7)); h.tile('fw_drift1', (2, 7), (13, 9), (7, 10), (4, 6), (14, 7)); h.tile('fw_tracks0', (9, 11), (9, 12), (10, 12), (12, 12))
# ---- the first line, and what they keep behind it
P(('fw_brazier', 14, 11), ('fw_brazier', 18, 11), ('wr_ban_ise', 24, 0), ('wr_tent_b', 5, 28), ('wr_tent_w', 1, 28), ('fw_wood', 4, 32), ('fw_brazier', 1, 26), ('hb_barrel2', 4, 30), ('wr_ban_ise', 11, 28)); P(('wr_trebuchet', 1, 21), ('x_boulder_ice', 4, 23)); h.tile('wr_sandbags', (22, 2), (21, 4), (19, 6), (7, 20), (6, 22)); h.tile('fw_drift1', (20, 7), (3, 22), (1, 23))
h.tile('wr_stakes', (11, 19), (11, 21), (10, 24)); h.tile('fw_tracks0', (10, 21), (9, 27), (9, 30), (8, 33))
# ---- the second.  You can still see where it ran
h.tile('wr_trench0', (34, 10), (33, 12), (33, 18), (32, 20), (31, 28), (31, 30)); h.tile('wr_trench1', (34, 9), (34, 11), (33, 19), (31, 29)); h.tile('wr_stakes', (36, 10), (35, 12), (33, 29), (34, 28)); rubble(I, (32, 9, 0), (35, 9, 1), (32, 11, 1), (30, 29, 1), (33, 30, 0), (36, 9, 0)); cone(I, (35, 29))
P(('fw_stone', 17, 17))
# ---- the trench on the near side of the field, boarded up.  It's what the flood breaks over: the water starts from the foot of these boards
h.tile('wr_trench0', (19, 19), (21, 19)); h.tile('wr_trench1', (20, 19)); h.tile('fw_pal_v', (18, 22), (18, 23), (18, 24), (18, 25), (18, 26), (18, 27)); h.tile('wr_sandbags', (18, 21), (18, 28))
# ---- the skald's fire, and the dressing station behind him
P(('pf_logbench', 28, 18), ('wr_tent_w', 34, 16), ('hb_washline', 37, 17), ('hb_boxes', 37, 19), ('hb_barrel2', 36, 19)); h.tile('wr_firering', (29, 17))
# ---- the watch: a horn as long as a sledge, and nobody's blown it twice
P(('cv_frame', 39, 1), ('pf_whalebone', 40, 1), ('fw_brazier', 42, 0), ('wr_tent_b', 46, 0), ('wr_tripod', 43, 4), ('wr_ban_ise', 50, 0), ('hb_boxes', 49, 2), ('fw_wood', 47, 3)); h.tile('fw_drift1', (41, 5), (44, 0), (45, 3)); rubble(I, (47, 11, 0), (47, 9, 1), (46, 9, 0))
# ---- the third
P(('fw_brazier', 43, 9), ('fw_brazier', 39, 9), ('wr_rack', 42, 12), ('wr_ban_ise', 48, 12), ('fw_brazier', 49, 16), ('wr_ban_ise_t', 40, 27), ('fw_sled', 55, 12))
h.tile('wr_stakes', (51, 18), (50, 19), (50, 22), (49, 23), (48, 25), (46, 31)); h.tile('wr_sandbags', (46, 19), (45, 21), (43, 24), (42, 26)); rubble(I, (37, 28, 0), (39, 21, 1), (50, 26, 1))
# ---- the bone-carters.  Both sides let them
P(('wr_bonecart', 53, 28), ('wr_ban_bone', 55, 27), ('wr_treb_broken', 51, 23), ('wr_glasssled', 55, 19), ('gd_shard0', 57, 22), ('gd_shard1', 58, 18), ('gd_shard0', 54, 22)); h.tile('gd_shard2', (56, 25), (55, 18)); h.tile(S['heap'][1], (48, 30), (50, 29), (52, 30), (50, 31)); h.tile('gd_sheen0', (56, 22)); h.tile('wr_bones0', (54, 25)); h.tile('wr_ember0', (56, 28), (53, 21), (58, 28))
h.tile('fw_drift1', (16, 28), (12, 21), (12, 28), (37, 13), (36, 24), (16, 19)); h.tile('wr_frost0', (24, 21), (13, 29), (33, 23), (7, 12)); h.tile('wr_frost1', (36, 22), (19, 21), (5, 12)); h.tile('wr_frost2', (31, 25), (15, 20), (22, 29))
h.tree('x_dead_ash', 13, 19)
# ---------------- who lives here
L = h.life
L('MAMOSWINE', 46, 12, 'stands', face='left', why="walked over the glacier and has been promised it'll walk back")
L('AVALUGG', 45, 17, 'sleeps', face='right', why='is the gate in the third line.  When they want it open they ask it')
L('GLACEON', 13, 12, 'stands', face='up', why='breathes on the first wall, dusk and dawn.  Takes a pride in it')
L('GLACEON', 37, 22, 'stands', face='right', why='breathes on the third wall all day')
L('GLACEON', 37, 27, 'stands', face='right', why='breathes on the third wall all night.  They pass each other twice, and neither of them looks at the far side')
L('SWINUB', 34, 13, 'stands', face='up', why='digging the second line out again, nose first')
L('SWINUB', 36, 12, 'stands', face='left', why='digging, but it has smelled a mushroom')
L('PILOSWINE', 32, 13, 'stands', face='right', why='carries the sand away.  It is a lot of sand')
L('SNEASEL', 20, 4, 'stands', face='right', why='top of the first line, where nothing has happened since the autumn, watching')
L('SNEASEL', 44, 22, 'stands', face='right', why='top of the third line.  Has stopped blinking')
L('CETODDLE', 24, 8, 'walks', path=[(26, 8)], face='right', why='slides')
L('CETODDLE', 26, 10, 'stands', face='up', why='wants its go')
L('SPHEAL', 29, 9, 'stands', face='left', why="doesn't slide so much as roll, and wins")
L('WALREIN', 23, 12, 'sleeps', face='right', why='came in with the sea, and is waiting for it to start again')
L('DELIBIRD', 11, 13, 'walks', path=[(11, 16), (16, 16)], face='down', why='the post.  Three weeks late and very welcome')
L('BEARTIC', 8, 5, 'stands', face='down', why='does the cooking')
L('CUBCHOO', 9, 6, 'stands', face='down', why='does the tasting')
L('ABOMASNOW', 14, 6, 'stands', face='left', why='brought along as a windbreak, and works')
L('FROSMOTH', 45, 20, 'flies', path=[(43, 28), (40, 31), (44, 24), (49, 18)], face='down', why='goes up and down the third line shaking snow on it.  It helps for about an hour')
L('EISCUE', 57, 12, 'stands', face='right', why='walked over to see what the noise was.  Its face is starting to go')
L('MUDSDALE', 52, 29, 'stands', face='right', why='pulls the bone cart.  There is a white ribbon in its mane, and both sides look for the ribbon')
L('SALANDIT', 56, 27, 'bolts', face='left', why='one of theirs, over here to count the braziers')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
