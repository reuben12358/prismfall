"""The Thornwar Marches (861).  The idea: every step in the hill is a line somebody held.  A palisade along the lip of each, broken where it was broken, and behind the third there's a garrison
that nobody's told.  The stream they fought over still comes down through all three.  0 the foot of it, 4 the rain camp, 8 the garrison, 12 the top.
The first two lines have gone to the grass.  The garrison's hasn't a stake missing.
Small places: the garrison keeping house, with beans in rows, washing on the line and the days cut into a board; two graves over the stream, where it's quiet; the rain camp, one side's tent next to the other's and
a puddle full of Goomy; and the engines at the foot of the hill, that Axew cut their teeth on.
Built of (Flint, 2027-01-02): one round tower of the march's tan stone and a stretch of wall, which is all that's left of a fort that had four.  What they've added since is canvas and stakes."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 92, '#')
# ---- the top
d.area('.', (31, -2), (43, -2), (43, 7), (52, 8), (62, 12), (63, 19), (50, 22), (34, 21), (20, 22), (11, 20), (10, 14), (18, 11), (25, 8), (31, 6))
# ---- the garrison
d.area('.', (13, 27), (22, 25), (40, 25), (56, 27), (67, 29), (67, 37), (58, 41), (46, 42), (36, 41), (31, 46), (12, 46), (11, 38), (15, 33))
# ---- the rain camp
d.area('.', (8, 51), (22, 50), (34, 53), (50, 53), (60, 55), (62, 62), (55, 66), (40, 65), (28, 66), (18, 62), (9, 60))
# ---- the foot
d.area('.', (0, 71), (14, 70), (30, 71), (46, 70), (58, 69), (66, 72), (66, 80), (64, 88), (56, 88), (54, 82), (40, 81), (24, 82), (10, 81), (0, 80))
# ---- the stream
d.run('~', 4, (60, -3), (57, 6), (59, 14), (57, 22), (55, 30), (51, 37), (49, 44), (50, 51), (55, 57), (57, 64), (61, 70), (66, 78), (69, 86), (76, 92), off='')
d.area('~', (52, 53), (58, 53), (62, 57), (60, 61), (54, 60), (51, 57))                                       # the puddle that got big
# ---- the road
d.run('_', 4, (36, -3), (36, 7), (31, 11), (24, 13), (24, 28), (22, 36), (17, 42), (16, 46), (16, 53), (20, 56), (29, 58), (40, 60), (50, 62), (52, 64), (52, 72), (46, 76), (30, 76), (14, 75), (-3, 76), off='~')
# ---- what's grown over it
d.area('r', (40, 9), (52, 9), (54, 13), (46, 16), (40, 14), on='.'); d.area('r', (62, 13), (63, 19), (60, 21), (60, 15), on='.'); d.area('r', (11, 15), (20, 13), (22, 16), (20, 21), (11, 20), on='.'); d.area('r', (28, 18), (31, 16), (35, 18), (35, 21), (28, 21), on='.')
d.area('r', (13, 28), (21, 27), (20, 34), (15, 39), (11, 39), on='.'); d.area('r', (27, 38), (32, 39), (38, 40), (41, 39), (36, 42), (31, 44), (27, 43), (25, 41), on='.'); d.area('r', (58, 29), (67, 29), (67, 37), (58, 40), (55, 36), on='.')
d.area('r', (8, 52), (13, 52), (15, 57), (18, 61), (9, 60), on='.'); d.area('r', (28, 61), (40, 63), (48, 66), (40, 65), (28, 66), on='.'); d.area('.', (60, 30), (67, 30), (67, 34), (60, 34))
d.area('r', (0, 70), (14, 70), (26, 71), (26, 73), (12, 72), (0, 73), on='.'); d.area('r', (18, 79), (34, 79), (46, 78), (53, 80), (52, 82), (40, 81), (24, 82), on='.'); d.area('r', (56, 80), (64, 82), (64, 88), (56, 88), on='.'); d.area('r', (32, 71), (46, 70), (48, 72), (36, 73), on='.')
d.area('#', (30, 45), (44, 43), (46, 46), (30, 47)); d.area('#', (43, 16), (52, 17), (52, 20), (44, 20)); d.area('#', (24, 28), (28, 28), (28, 31), (25, 31));
d.area('"', (28, 9), (33, 7), (33, 9), (28, 13), on='.'); d.area('"', (26, 13), (38, 14), (36, 16), (27, 16), on='.'); d.area('"', (20, 61), (27, 60), (27, 64), (22, 64), on='.'); d.area('"', (56, 71), (62, 70), (64, 78), (57, 78), on='.'); d.area('"', (18, 51), (28, 53), (30, 56), (22, 54), on='.')
d.area('"', (37, 18), (43, 17), (44, 21), (36, 21), on='.')
COVER = d.text()
KEY = dict(r='tg_red')
WAIVE = {(26, 65)}
h = Sketch(72, 92, 53, rock('brown'), "0-91| 0", COVER, KEY, wood=['nt_tree_red'] * 5 + ['x_dead_char'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='brown')
LIP = {4: ((0, 65), (10, 67), (44, 66), (64, 64)), 8: ((0, 48), (32, 46), (56, 45)), 12: ((0, 25), (10, 23), (34, 22), (64, 20))}
edge(h, 12, *LIP[12]); edge(h, 11, (0, 26), (9, 24), (34, 23), (65, 21)); edge(h, 10, (0, 28), (8, 25), (34, 24), (66, 23)); edge(h, 9, (0, 29), (7, 26), (34, 25), (67, 25))
edge(h, 8, *LIP[8]); edge(h, 7, (0, 49), (32, 47), (57, 47)); edge(h, 6, (0, 50), (33, 48), (58, 48)); edge(h, 5, (0, 51), (34, 49), (59, 50))
edge(h, 4, *LIP[4]); edge(h, 3, (0, 66), (9, 68), (44, 67), (65, 66)); edge(h, 2, (0, 68), (8, 69), (45, 68), (66, 67)); edge(h, 1, (0, 69), (7, 70), (45, 69), (67, 69))
mass(h, 12, 3, (-4, -4), (20, -4), (16, 4), (8, 9), (-4, 12)); mass(h, 0, 3, (-4, 96), (-4, 88), (12, 87), (28, 89), (40, 88), (44, 96))
h.ridges = True; h.settle(); h.wet |= h.c == '~'
FL = ((22, 23, 4), (14, 48, 4), (50, 66, 4))
for x, y, w in FL: h.flight(x, y, w, 4, 'brown')
h.planks(53, 14, 61, 15, 'pier'); h.planks(50, 31, 58, 32, 'pier')
PAL = '=====-====.===-=======.==--=====.====-===.======-==.-====.=======-==='                                   # whole, broken, gone
for top, runs in LIP.items():                                                                         # the line itself, and sandbags where the steps come up
    for x in range(72):
        y = [r[1] for r in runs if r[0] <= x][-1]
        if h.ht[y, x] != top or h.wet[max(0, y - 1):y + 2, max(0, x - 1):x + 2].any() or any(fx - 2 <= x <= fx + w + 1 and abs(y - fy) < 3 for fx, fy, w in FL): continue
        k = '=' if top == 8 and x < 47 else PAL[(x + top * 5) % len(PAL)]                              # the garrison's own line is kept up
        if k != '.': h.cleared[y, x] = True; h.wild[y, x] = False; h.put('wr_pal_h' if k == '=' else 'wr_pal_hb', x, y)
        elif x % 2: h.put('wr_stakes', x, y)
for x, y, w in FL:
    for k in (x - 2, x - 1, x + w, x + w + 1): h.put('wr_sandbags', k, y)
# ---- the garrison: the tower, the command tent and its colours, arms where they can be reached
for n, x, y in (('stt_tower_round', 30, 24), ('stt_wall_ruin', 33, 25), ('stt_rubble', 32, 31), ('stt_post_square', 40, 26), ('wr_wartent', 37, 29), ('wr_ban_ash_t', 29, 28), ('wr_ban_ash_t', 33, 28), ('wr_ban_ash_t', 42, 29), ('wr_rack', 35, 30), ('wr_rack', 34, 30), ('wr_firering', 38, 35), ('wr_well', 27, 34), ('wr_trebuchet', 15, 28), ('wr_tent_r', 45, 27), ('wr_tent_r', 49, 26)): h.put(n, x, y)
# ---- and the rest of what twenty years needs: the tally, the washing, the beans, and stakes cut ready for the wall
for n, x, y in (('wr_tally', 30, 31), ('hb_washline', 46, 31), ('hb_barrel2', 48, 28), ('nt_log', 23, 43), ('nt_log', 23, 44), ('nt_log', 25, 44), ('wr_sacks', 43, 34)): h.put(n, x, y)
for y in (35, 37, 39):
    for x in (42, 43, 44, 45, 46): (x, y) != (46, 39) and h.tile('nt_fern%d' % (y == 37), (x, y))
# ---- the graves, over the water
for x, (a, b) in ((62, (672, 680)), (64, (672, 680))): h.tile(a, (x, 31)); h.tile(b, (x, 32))
F = [4939, 4941, 5639]
h.tile(F[0], (61, 32), (63, 32), (65, 32)); h.tile(F[1], (62, 33), (64, 33))
# ---- the rain camp: Isenmar's tent, Ashkaar's tent, one cart between them
for n, x, y in (('wr_tent_b', 31, 53), ('wr_tent_r', 35, 52), ('wr_supply', 40, 54), ('hb_barrel2', 43, 54), ('hb_boxes', 45, 55), ('wr_firering', 39, 57)): h.put(n, x, y)
# ---- the engines at the foot, where they stopped
for n, x, y in (('wr_treb_broken', 34, 70), ('wr_tower_wreck', 17, 71), ('wr_ban_ise_t', 24, 77), ('wr_treb_broken', 44, 11), ('nt_rocks_s2', 33, 73), ('nt_rocks_s0', 47, 14)): h.put(n, x, y)
for n, x, y in (('nr_ruin', 13, 15), ('nr_ruin', 45, 8), ('wr_ban_ash_t', 20, 18), ('wr_ban_ash_t', 27, 18), ('wr_bonecart', 11, 56)): h.put(n, x, y)
# ---- the wire that was going to tell them: three poles, and then no more poles
for x, y in ((27, 14), (26, 31), (21, 40)): h.put('wr_telegraph', x, y)
for n, x, y in (('pf_signpost', 33, 6), ('pf_signpost', 9, 76), ('pf_signpost', 34, 37), ('nt_reed1', 56, 27), ('nt_reed1', 50, 42), ('nt_reed1', 59, 58), ('nt_reed1', 60, 57), ('nt_reed1', 63, 72), ('nt_reed1', 57, 11), ('x_boulder_rust', 59, 22), ('x_boulder_rust', 54, 53), ('x_boulder_rust', 64, 75)): h.put(n, x, y)
for x, y in ((47, 12), (43, 13), (37, 73), (16, 73), (22, 72)): h.put('wr_ember%d' % (x % 3), x, y)
# ---- who's still here
h.life('MACHOKE', 28, 45, 'stands', face='down', why='keeps the garrison\'s line whole; it was told to, and nobody has told it to stop')
h.life('CYCLIZAR', 33, 34, 'stands', face='right', why='saddled every morning to take the dispatch, if there is ever a dispatch')
h.life('CAPSAKID', 44, 36, 'stands', face='down', why='in with the beans; they have been watering it')
h.life('TALONFLAME', 27, 23, 'flies', path=[(35, 23), (35, 30), (27, 30)], why='nests on the tower and goes round it at every change of the watch')
h.life('FRAXURE', 58, 37, 'sleeps', face='right', why='in the red grass past the graves; it does not let anything else sleep there')
h.life('CHANSEY', 35, 56, 'stands', face='right', why='the medic is a deserter and so is this')
h.life('DRAMPA', 46, 57, 'stands', face='right', why='keeps an eye on the boy, who has not noticed')
h.life('GOOMY', 54, 56, 'swims', path=[(58, 56)], why='one of the puddle')
h.life('GOOMY', 56, 58, 'swims', path=[(56, 60), (57, 60)], why='another of the puddle')
h.life('SLIGGOO', 53, 58, 'swims', path=[(53, 55)], why='was a Goomy last week; still thinks it fits')
h.life('AXEW', 33, 71, 'stands', face='right', why='sharpening its tusks on the trebuchet, as its mother did')
h.life('AXEW', 38, 72, 'stands', face='left', why='has the other end')
h.life('DRUDDIGON', 15, 72, 'sleeps', face='right', why='lies up against the iron of the siege tower once the sun has been on it')
h.knock = [(39, 32)]                                                                                   # the command tent's flap: you read what's on it, and nobody asks you in
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
