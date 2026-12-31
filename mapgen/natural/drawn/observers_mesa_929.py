"""The Observers' Mesa (929).
What it is: the best seat in the house.  Somebody's carried chairs up a cliff to watch a war, and put them in a row.
The big thing: the edge.  The mesa's broken off all along the north, and below it, small, there's the whole of it: the white side, the black side, the steam, and the green where they met, still smoking.  Everything up here
points at that, and so does everybody.
Who's here: the Directorate's, and they like it.  A Magneton that's most of the generator.  Two Elgyem reading dials to each other.  A Plusle and a Minun, cheering, one for each side.  And the ones who live here: goats on
the ledges, eating the telegraph; a Braviary whose nest got moved for a tent.
The small places: the row of chairs, and the tea; the telegraph, and its wire going off over the edge; the dial that's stuck; the nest, on the ledge where they put it down; the carters' cairn, that was here first and had
to be shifted a yard because it was in front of a lens."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 36, 28; C = lambda: Canvas(W, H, '.'); P1 = K.P1; DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(W, H, 56, rock('sand'), "0-27| 0", C().text(), {}, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='sand', shade='e', hedge='dry', ground=DIRT)
def up(n, *p): h.raise_(n, C().area('#', *p))
# ---- the mesa.  The three lines run together down the east; in the north-west they part, and there's a ledge
up(1, (3, 30), (1, 24), (0, 18), (1, 12), (3, 8), (8, 4), (13, 2), (22, 1), (27, 3), (32, 5), (35, 9), (36, 12), (36, 30), (20, 30), (20, 26), (15, 26), (15, 30))
up(2, (5, 30), (3, 24), (2, 19), (2, 14), (5, 9), (9, 6), (14, 3), (22, 2), (26, 4), (31, 6), (34, 10), (35, 17), (34, 22), (33, 30), (21, 30), (21, 25), (14, 25), (14, 30))
up(3, (6, 26), (4, 22), (4, 18), (5, 14), (8, 11), (12, 10), (13, 7), (15, 4), (21, 3), (25, 5), (30, 7), (33, 11), (34, 17), (33, 21), (29, 24), (22, 25), (21, 24), (14, 24), (11, 26))
h.settle(); h.ridges = True; h.rocky |= h.ht > 0; h.flight(16, 23, 3, 3, 'sand')
# ---- the ground: what's below, and the way they've worn across the top
of = lambda *ps: np.logical_or.reduce([C().area('#', *p) for p in ps]); way = lambda w, *p: C().run('#', w, *p)
white = of(((-2, -2), (9, -2), (7, 2), (2, 6), (-2, 14))); black = of(((25, -2), (38, -2), (38, 10), (33, 6), (28, 3))); star = of(((9, -2), (25, -2), (24, 1), (18, 1), (13, 2), (10, 3), (7, 4), (8, 1)))
path = way(3, (17.5, 28), (17.5, 20), (17, 14), (17.5, 5)) | way(2, (17, 13), (24, 12), (27, 11)) | way(2, (18, 20), (25, 21), (30, 20))
low = h.ht == 0; GROUND = [('S_floorpatch_', white & low), ('L_floorpatch_', black & low), ('gd_floor_', star & low), ('cs_wet_', path & (h.ht == 3) | path & low)]
if not hasattr(h, 'plain'):
    h.plain, h.late0 = h.paint, h.late
    def late(L):
        h.late0(L); st = {}
        for fam, m in GROUND:
            m = h.two(m); sh = shapes(m)
            for y, x in np.argwhere(m): t = P1('%s%02d' % (fam, sh[y, x])); st[y, x] = [t] if sh[y, x] == 0 and fam != 'cs_wet_' else st.get((y, x), [int(L[0, y, x])]) + [t]
        for (y, x), t in st.items():
            if h.cl[y, x]: L[0, y, x] = t[0] if L[0, y, x] == DIRT else L[0, y, x]
            elif not L[2, y, x]: L[:, y, x] = (t + [0, 0])[:3] if len(t) < 4 else [t[0], t[-2], t[-1]]
    h.late = late
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; S = rock('sand')
cone = lambda *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(S['big'])]; rubble = lambda *at: [h.tile(S['heap'][k], (x, y)) for x, y, k in at]
# ---- down there
h.tile('wr_trench0', (2, 1), (4, 2), (1, 4)); h.tile('wr_trench1', (3, 1), (5, 2), (0, 6)); h.tile('gd_shard2', (12, 0), (20, 0)); h.tile('gd_sheen0', (15, 0), (23, 0)); h.tile('wr_ember0', (30, 1), (33, 3)); h.tile('wr_ember1', (28, 0), (34, 6)); h.tile('fw_drift1', (6, 0), (2, 3)); P(('lm_steam0', 10, 0), ('lm_steam1', 11, 1), ('lm_steam0', 25, 0), ('fw_smoke_w', 31, 2), ('gd_shard0', 27, 0))
# ---- the lenses, along the edge
P(('wr_tripod', 17, 2), ('wr_tripod', 20, 4), ('lm_viewer', 23, 5), ('wr_tripod', 14, 5), ('wr_tripod', 29, 8)); h.tile('wr_sacks', (22, 6), (28, 9))
# ---- and the chairs.  Four of them, and the tea
h.tile('mn_chair_up', (15, 7), (18, 7), (19, 7)); h.tile('mn_chairR_up', (16, 7)); h.tile('mn_tea', (20, 7))
# ---- Dr. Quent's end
P(('wr_tent_w', 21, 14), ('lm_gen', 11, 11), ('hb_boxes', 13, 12)); h.tile('wr_dial', (9, 13)); h.tile('lm_junk0', (10, 13)); h.tile('lm_cable_h', (13, 11), (14, 11), (15, 11), (16, 11), (17, 11), (18, 11), (19, 11)); h.tile('lm_cable_v', (20, 9), (20, 10), (20, 8)); h.tile('lm_junction', (20, 11))
# ---- the telegraph, and the wire
P(('lm_desk', 27, 10), ('wr_telegraph', 30, 9), ('wr_telegraph', 31, 14), ('wr_telegraph', 32, 18), ('hb_boxes2', 25, 8)); h.tile('mn_chair_up', (28, 11))
# ---- where they sleep, and what they brought
P(('wr_tent_w', 26, 14), ('wr_tent_w', 28, 17), ('hb_crates4', 23, 19), ('hb_boxes', 25, 17), ('hb_barrel2', 31, 18), ('hb_washline', 8, 20), ('wr_tent_bone', 6, 16), ('hb_barrel2', 9, 17), ('pf_logbench', 11, 18)); h.tile('wr_firering', (12, 20)); h.tile('wr_sacks', (27, 21)); h.tile('mn_trunk_open', (24, 16)); h.tile('lm_junk1', (31, 21)); h.tile('lm_junk2', (30, 22))
# ---- the head of the goat-path
P(('fw_brazier', 14, 21), ('fw_brazier', 20, 21), ('wr_ban_bone', 22, 21)); rubble((23, 23, 0), (24, 23, 1), (23, 22, 1))
# ---- the nest, where they put it down
h.tile('cv_nest', (8, 9)); h.tile('wr_bones0', (9, 10)); rubble((5, 12, 0), (11, 8, 1), (4, 13, 1), (7, 23, 0), (31, 10, 1)); cone((8, 22), (32, 14))
P(('x_boulder_sandstone', 14, 26), ('x_boulder_sandstone', 19, 26))
# ---------------- who's here
L = h.life
L('PLUSLE', 16, 5, 'stands', face='up', why='cheering for the left')
L('MINUN', 18, 5, 'stands', face='up', why='cheering for the right.  They swap at teatime')
L('MAGNETON', 11, 10, 'flies', path=[(12, 10)], face='down', why='is most of the generator')
L('MAGNEMITE', 16, 12, 'stands', face='left', why='sees to the join in the cable')
L('ELGYEM', 10, 15, 'stands', face='up', why='reads the dial out loud')
L('ELGYEM', 12, 15, 'stands', face='left', why='writes it down.  It has written the same thing for an hour, very neatly')
L('BEHEEYEM', 23, 7, 'stands', face='up', why="looks through the lens with one eye and at Dr. Quent with the other")
L('PORYGON', 24, 13, 'walks', path=[(19, 13), (19, 17)], face='left', why='goes along the cable from one end to the other, to make sure that it is still a cable')
L('KADABRA', 21, 8, 'stands', face='up', why="does the tea.  It hasn't touched the pot")
L('ROTOM', 28, 8, 'flies', path=[(29, 9)], face='left', why='has got into the telegraph, and adds a word here and there')
L('NOCTOWL', 24, 10, 'stands', face='down', why="the only one up here looking at the people instead")
L('GOGOAT', 3, 17, 'stands', face='right', why="it's called a goat-path because it's theirs")
L('SKIDDO', 7, 11, 'stands', face='right', why='on the ledge nobody else can get to, looking pleased')
L('SKIDDO', 30, 13, 'stands', face='up', why='eating the telegraph')
L('BRAVIARY', 9, 7, 'flies', path=[(16, 1), (26, 3), (33, 12), (30, 24), (10, 24), (3, 15)], face='right', why='goes round and round.  There used to be a nest where that tent is')
L('RUFFLET', 10, 9, 'stands', face='down', why='stands by the nest, which is in the wrong place, and shouts')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
