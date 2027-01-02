"""The Rainbow Scar (868).  The idea: a rainbow came down here once and never went up again.  The light ran up from Wyrmrest's arch, hit the hill, split it, and fell over on both sides in colours; and whatever's grown since has grown in
the colour it happened to be standing in.
The big thing: the rainbow.  You're standing inside it.  It goes up one side of the map, over the top of the hill, trees, flowers, rock and all, and down the other side into a pool, and it goes on down in the water.  It's red on the
outside like a real one, and pale in the middle like a real one, and outside it it's darker than it ought to be.  To go west you walk out through all of it, and the last of it's red, and then it's just a road.
Who's here: a Flabebe for every colour there's a flower for.  A Kecleon that keeps going back to the start.  A Meowth, digging at the end of it.  It's the wrong end.
Small places: the split, with steps at the top where the light stopped; the Scholar's fire, on the brink; the ledge over the split where a Smeargle hasn't started yet; the two ends.
0 everywhere, and the hill 3."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 44, 38
# ---- how high: the hill the light ran into, and the split it made in it
U = Canvas(W, H, '0'); e = lambda k, *p: U.area(k, *p)
e('1', (-2, -2), (46, -2), (46, 17), (42, 17), (40, 16), (39, 14), (38, 13), (36, 13), (36, 15), (34, 16), (34, 17), (28, 17), (28, 15), (27, 15), (27, 13), (26, 13), (26, 12), (25, 12), (25, 10), (24, 10), (24, 8), (23, 8), (23, 7), (20, 7), (20, 9), (21, 9), (21, 11), (22, 11), (22, 15), (21, 15), (21, 16), (19, 16), (19, 17), (17, 17), (16, 16), (14, 15), (11, 15), (9, 14), (6, 14), (4, 13), (2, 12), (-2, 12))
e('2', (-2, -2), (46, -2), (46, 16), (43, 16), (41, 15), (40, 13), (38, 12), (36, 12), (35, 13), (35, 15), (33, 15), (33, 16), (29, 16), (29, 14), (28, 14), (28, 12), (27, 12), (27, 11), (26, 11), (26, 9), (25, 9), (25, 6), (19, 6), (19, 10), (20, 10), (20, 12), (21, 12), (21, 14), (20, 14), (20, 15), (16, 15), (15, 14), (12, 14), (10, 12), (7, 12), (5, 12), (3, 11), (-2, 11))
e('3', (-2, -2), (46, -2), (46, 14), (44, 14), (42, 13), (41, 12), (38, 11), (36, 11), (34, 12), (34, 14), (30, 14), (30, 13), (29, 13), (29, 11), (28, 11), (28, 10), (27, 10), (27, 8), (26, 8), (26, 5), (18, 5), (18, 11), (19, 11), (19, 14), (17, 14), (16, 13), (13, 12), (11, 11), (8, 10), (6, 10), (4, 9), (-2, 9))
hts = U.g.astype(int)
# ---- which colour falls where: from the outside in, and each one lies as it fell
B = Canvas(W, H, 'n'); b = lambda k, *p: B.area(k, *p)
b('r', (-2, 40), (-2, 13), (1, 10), (4, 7.5), (8, 5), (13, 3), (19, 1.8), (25, 2), (31, 3.2), (36, 5.6), (40, 9), (43, 13), (46, 17), (46, 40))
b('o', (0.5, 40), (0.3, 30), (0, 24), (1.5, 18), (3, 14), (6, 10.6), (10, 7.6), (15, 5.4), (20, 4.4), (26, 4.6), (31, 6), (35.6, 8.6), (39, 12), (41, 16.5), (42.4, 22), (42, 30), (42.6, 40))
b('y', (3.4, 40), (3, 31), (3.4, 24), (4.4, 19), (6.4, 15), (9.4, 11.4), (13, 9), (17, 7.4), (22, 6.8), (27, 7.4), (31, 9), (34.6, 12), (37.4, 16), (39, 21), (39.4, 28), (39, 40))
b('g', (6, 40), (6.6, 32), (6.4, 26), (7.4, 21), (9, 17), (11.6, 13.6), (15, 11), (19, 9.6), (24, 9.6), (28, 10.8), (31.6, 13.4), (34, 17), (35.6, 22), (36, 29), (36.6, 40))
b('b', (9.4, 40), (9, 33), (9.4, 27), (10, 22.6), (11.8, 18.6), (14.4, 15.4), (17.6, 13), (21.4, 12), (25.4, 12.6), (28.6, 14.6), (31, 18), (32.4, 22.6), (33, 28), (32.6, 34), (33.4, 40))
b('p', (12, 40), (12, 33), (12.4, 28), (13, 23.4), (14.6, 20), (17, 17), (20, 15), (23.4, 14.8), (26.4, 16.4), (28.4, 19.4), (29.6, 23.6), (30, 29), (29.8, 34), (30.4, 40))
b('w', (14.4, 40), (14.6, 34), (15, 28.6), (15.8, 24), (17.4, 20.4), (19.4, 18), (22, 17), (24.4, 17.6), (26.2, 20), (27.2, 24), (27.6, 29), (27.4, 34), (27.8, 40))
# ---- what lies on it.  The pool the other foot of it stands in; the light, up from the arch and on into the hill, and what splashed; the road, that stops where the colour starts
d = Canvas(W, H, '.'); P = lambda k, *p: d.area(k, *p, on='.')
P('#', (-2, -2), (46, -2), (46, 9), (43, 9), (42, 6), (38, 4), (34, 2), (30, 1), (24, 0), (17, 0), (12, 1), (8, 3), (4, 5), (2, 7), (-2, 8))
d.area('~', (46, 26), (43, 26), (40, 28), (36, 27), (33, 28), (31, 30), (30, 32), (28, 33), (28, 36), (29, 40), (46, 40))
P('_', (20, 40), (20, 36), (19, 34), (19, 32), (20, 30), (20, 28), (18, 26), (17, 24), (17, 21), (19, 19), (20, 17), (22, 16), (23, 15), (23, 12), (22, 12), (22, 10), (21, 10), (21, 6), (23, 6), (23, 9), (24, 9), (24, 11), (25, 11), (25, 13), (26, 14), (26, 16), (27, 19), (26, 22), (24, 24), (23, 26), (24, 29), (24, 32), (25, 34), (25, 40))
P('_', (27, 24), (29, 24), (29, 26), (28, 26), (28, 27), (25, 27), (25, 25), (27, 25))
P('=', (4, 33), (6, 33), (6, 35), (4, 35)); P('=', (7, 34), (9, 34), (9, 36), (7, 36)); P('=', (-2, 14), (2, 14), (3, 15), (5, 15), (5, 17), (3, 17), (2, 18), (-2, 18))
FL = dict(r='R', o='O', y='Y', g='G', b='L', p='V', w='W')
def bloom(*p):                                                                                      # a clearing: whatever comes up in it comes up in the colour that falls there
    m = Canvas(W, H, '.').area('x', *p)
    for y, x in np.argwhere(m & (d.g == '.') & np.isin(B.g, list(FL))): d.g[y, x] = FL[B.g[y, x]]
bloom((0, 19), (3, 18), (6, 19), (9, 19), (12, 19), (14, 20), (14, 24), (12, 26), (10, 25), (8, 27), (6, 26), (3, 25), (2, 22), (0, 21)); bloom((5, 30), (8, 28), (9, 31), (8, 34), (5, 34)); bloom((14, 19), (17, 18), (16, 23), (14, 23))
bloom((10, 5), (15, 3), (20, 2), (24, 2), (24, 4), (20, 4), (17, 6), (15, 9), (12, 10), (9, 8)); bloom((12, 10), (15, 9), (18, 8), (18, 12), (14, 12)); bloom((25, 3), (30, 2), (33, 5), (35, 7), (33, 8), (28, 5), (25, 5))
bloom((31, 19), (33, 18), (34, 19), (36, 17), (38, 18), (40, 19), (42, 21), (43, 24), (40, 26), (38, 25), (36, 26), (34, 25), (32, 26), (30, 25), (30, 21)); bloom((34, 9), (38, 7), (42, 8), (44, 12), (41, 12), (38, 10), (36, 10)); bloom((38, 26), (44, 24), (44, 27), (39, 27))
bloom((14, 24), (17, 25), (17, 28), (14, 28)); bloom((17, 31), (19, 31), (19, 35), (16, 34)); bloom((24, 28), (27, 27), (30, 28), (28, 32), (25, 32)); bloom((27, 21), (30, 21), (30, 24), (27, 24)); bloom((27, 17), (29, 17), (31, 20), (29, 21), (27, 20)); bloom((10, 30), (13, 31), (14, 34), (12, 37), (8, 37), (9, 34))
def soft(k):                                                                                        # a corner that sticks out is a tuft and not a square
    g = d.g == k; q = np.pad(g, 1); n = q[:-2, 1:-1].astype(int) + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:]
    near = np.isin(d.g, list(FL.values())); q = np.pad(near, 1); n = q[:-2, 1:-1].astype(int) + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:]
    for y, x in np.argwhere(g & (n <= (2 if k == 'G' else 1))): d.g[y, x] = 'f' if k == 'G' else '.'
for k in FL.values(): soft(k)
for x, y in ((31, 6), (36, 9), (36, 18)): d.g[y, x] = '.'
# flowers and long grass off the old sheets, as they are: red, orange, yellow with a little blue in it, long green grass, blue, violet, and white inside
COVER = d.text(); KEY = dict(R=4933, O=4940, Y=5638, G=4838, L=4939, V=5646, W=4941, f=['nt_fern0', 'nt_fern1'])
WARM, COOL = np.isin(B.g, list('nro')), np.isin(B.g, list('bp'))
class Hill(Sketch):
    """the hill's in three rocks, all of them the old sheets' own: warm on the outside, pale in the middle, and the walls of the split in the dark one.  The map says which line is which"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet)
        for (x, y), k in R.items():
            if wet[y, x]: continue
            if COOL[y, x]: L[1, y, x] = DARK['rock'][k]
            elif WARM[y, x]: L[1, y, x] = RED['grass'].get(k) or RED['rock'][k]
        return R, fl
h = Hill(W, H, 55, PALE, '0-37| 0', COVER, KEY, wood=['nt_dark_sh', 'nt_dpine_sh'], water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'Sand shore_2', 'rejuvenation'), ('auto', 'DirtDark', 'rejuvenation')], steps='wood')
h.ht = hts; h.settle(); h.wet &= h.ht == 0; P1 = K.P1
h.flight(21, 4, 2, 3, 'wood'); h.flight(36, 10, 2, 3, 'wood')
# ---- in the water it goes on down, and shivers: the same bands, pulled a square to one side or the other, row by row.  The stock dye brush; where two of its three colours lie over each other they mix
SHIVER = dict(zip(range(24, 38), (0, 0, 0, 0, 1, 0, -1, 0, 1, 1, 0, -1, 0, 1)))
S_ = np.array([[B.g[y, min(W - 1, max(0, x + SHIVER.get(y, 0)))] for x in range(W)] for y in range(H)])
h.dyes = {'y': np.isin(S_, list('oyg')), 'b': np.isin(S_, list('gbp')), 'r': np.isin(S_, list('rop'))}
# ---- the wood, a colour at a time
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
T('nt_tree_red', (3, 6), (5, 5), (9, 3), (13, 2), (17, 1), (26, 1), (30, 2), (39, 8), (-1, 19), (41, 19)); T('nt_pine_red', (21, -1), (24, 0), (33, 4), (36, 6), (42, 10), (8, 5), (42, 24))
T('x_tree_rust', (6, 7), (11, 5), (15, 4), (38, 7), (0, 22), (-1, 25), (0, 28), (-1, 31), (0, 34), (39, 16), (39, 22))
T('x_tree_dry', (12, 8), (15, 7), (32, 8), (6, 14), (3, 26), (3, 29), (2, 32), (37, 15), (36, 22))
T('nt_lime', (9, 15), (33, 16), (5, 21), (33, 21))
T('nt_tree_blue', (29, 16), (9, 27), (9, 30), (10, 33), (30, 23)); T('nt_pine_blue', (14, 15), (11, 24), (31, 19))
T('nt_tree_purp', (12, 25), (12, 29), (12, 32), (27, 20)); T('nt_pine_purp', (16, 17), (14, 23), (13, 27), (13, 35))
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
put(('kf_tree', 15, 29), ('kf_tree', 26, 27))                                                          # two white ones, either side of the way in
# ---- what the light broke into, standing where it broke: all round the place, in order; and two and two along the way out
put(('cr_red_t', 18, 21), ('cr_orange_t', 18, 19), ('cr_yellow_t', 20, 17), ('cr_green_t', 22, 15), ('cr_teal_t', 24, 16), ('cr_blue_t', 25, 18), ('cr_purple_t', 26, 20), ('cr_pink_t', 25, 22), ('cr_clear_e', 21, 22), ('cr_clear_e', 23, 23))
put(('cr_red_t', 3, 13), ('cr_red_e', 2, 18), ('cr_orange_t', 5, 13), ('cr_orange_e', 5, 18), ('cr_yellow_t', 8, 18), ('cr_green_e', 11, 16), ('cr_green_t', 9, 20), ('cr_blue_t', 12, 21), ('cr_purple_t', 15, 20))
put(('pf_signpost', 25, 33), ('pf_signpost', 6, 14))
# ---- somebody's been told what there is at the end of a rainbow
put(('cr_purple_e', 30, 26), ('cr_clear_e', 26, 35), ('cr_clear_c', 20, 28), ('cr_clear_c', 24, 32)); h.tile('nt_rocks_s1', (5, 36)); h.tile('nt_stone_gl', (3, 35))
L = h.life
L('MEOWTH', 6, 34, 'stands', face='down', turns=False, why='has been told there\'s gold at the end of it, and is digging.  This is the second hole'); L('GIMMIGHOUL', 34, 26, 'stands', face='down', turns=False, why='the gold.  It\'s at the other end')
L('FLABEBE', 2, 20, 'stands', face='right', why='has found a red flower'); L('FLABEBE_2', 11, 9, 'stands', face='down', why='has found an orange one'); L('FLABEBE_1', 38, 21, 'stands', face='left', why='yellow'); L('FLABEBE_3', 10, 22, 'stands', face='down', why='blue'); L('FLABEBE_4', 18, 36, 'stands', face='right', why='and white, and wouldn\'t swap')
L('KECLEON', 9, 18, 'walks', path=[(4, 17)], face='left', turns=False, why='has walked this way eleven times and still can\'t get it right')
L('SMEARGLE', 16, 11, 'stands', face='down', turns=False, why='brought every colour it has, and sat down here, and hasn\'t started')
L('CLEFABLE', 20, 23, 'walks', path=[(23, 22), (24, 19), (21, 18), (19, 20)], face='right', why='dancing, all the way round and back'); L('CLEFAIRY', 19, 24, 'stands', face='up', why='learning it')
L('TOGEKISS', 10, 13, 'flies', path=[(16, 7), (23, 5), (31, 8), (37, 14), (31, 8), (23, 5), (16, 7)], face='right', why='goes over the top of it, along the green, and back')
L('DEDENNE', 31, 10, 'sleeps', face='left', why='by the Scholar\'s fire'); L('MIMIKYU', 39, 5, 'stands', face='left', why='outside it, in the dark.  Its cloth would fade')
L('AZUMARILL', 31, 32, 'swims', path=[(37, 31), (41, 33), (35, 35)], face='right', why='goes in blue and comes out red'); L('RIBOMBEE', 35, 24, 'grazes', face='left', why='does the yellow ones, and only the yellow ones')
L('SLURPUFF', 20, 2, 'stands', face='left', why='can smell red'); L('HATTERENE', 10, 36, 'stands', face='right', why='where it\'s quiet and there\'s only one colour'); L('GRANBULL', 28, 23, 'sleeps', face='down', why='among the violets.  Don\'t mention it')
L('COMFEY', 21, 30, 'walks', path=[(22, 27), (22, 32)], face='up', why='going up for the coloured ones and coming back with white'); L('PONYTA_1', 27, 25, 'stands', face='left', why='has a mane like this place and has come to see what it\'s standing next to')
# ---- the Scholar's camp
put(('wr_tent_w', 30, 4), ('sh_campfire', 29, 8))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
