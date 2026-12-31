"""The Cinderhorn Caldera (666).
1. What it is: the top of the Cinderhorn, and why it's only got the one horn.  It used to have two.  The other one fell in.
2. The one big thing: the fallen horn.  It broke off at the stump in the west and came down across the lava, and it's still lying there, thick end first, in four pieces with the fire up through the breaks:
   the ledge, the island, the piece nobody can get to, and the tip stuck in the far shore.  All of it's paler than the mountain, because it's from higher up.  To get to the altar you walk along it.
3. Who lives here: whatever can't get warm anywhere else.
4. Small places: the rest-fire, and what's wrapped round it; the Directorate's rig, which nobody's been up to read; the altar in its cove; the rim walk, with the fire on one side and nothing on the other;
   the lamps at the end of it, under the horn that's left.
What's shut stays shut: three channels of lava (11-13,24-26; 26-28,35-40; 26-28,26-29) with gratings that come up when the vents below are opened.  Nothing else crosses.
4 the crater, 7 the terrace over the altar, 6 and 8 the rim walk, 10 the north rim, and the horn on up."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 55, 51
d = Canvas(W, H, '.')
# ---- where the mountain stops: a bite out of it between the two horns, and most of the south-west gone
S = lambda *p: d.area("'", *p)
S((-1, -1), (4, -1), (3, 3), (1, 6), (2, 9), (4, 11), (1, 13), (1, 17), (3, 22), (5, 24), (4, 28), (2, 31), (4, 35), (5, 41), (8, 45), (10, 48), (16, 49), (17, 52), (-1, 52)); S((55, 46), (52, 48), (47, 49), (41, 50), (40, 52), (55, 52)); d.g[0, 12:55] = "'"; d.g[:, 54] = "'"; d.g[1, 33:38] = "'"
d.g[4:7, 53] = "'"; d.g[11:13, 53] = "'"; d.g[34:38, 53] = "'"; d.g[1, 52:54] = "'"                    # bites out of the edge, where it's still coming away
# ---- the lava
d.area('~', (11, 22), (12, 19), (13, 18), (21, 17), (35, 17), (39, 19), (43, 20), (42, 24), (40, 27), (41, 31), (43, 33), (43, 37), (40, 41), (36, 42), (32, 40), (29, 41), (24, 41), (20, 39), (16, 40), (13, 37), (11, 33), (12, 29))
# ---- the horn, thick end first, and the cove the altar's in
B = lambda *p: d.area('=', *p)
B((14, 20), (18, 19), (21, 21), (23, 26), (21, 29), (16, 29), (14, 27)); B((22, 31), (25, 30), (29, 30), (32, 31), (34, 34), (33, 36), (30, 36), (28, 35), (23, 35)); B((35, 34), (38, 34), (41, 37), (40, 39), (37, 39), (35, 37))
d.area('.', (25, 16), (33, 16), (33, 20), (31, 22), (31, 25), (25, 25), (24, 22), (25, 20)); d.g[24:27, 11:14] = '~'; d.g[18:24, 13] = '~'; d.g[18, 13:17] = '~'; d.g[35:41, 26:29] = '~'; d.g[34, 25:30] = '='; d.g[25, 25:31] = '.'; d.g[26:30, 26:29] = '~'
# ---- trodden
r = lambda w, *p: d.run('_', w, *p, on='.')
r(3, (27, 48), (27, 41)); r(2, (27, 45), (22, 44), (16, 42), (11, 41), (8, 37), (8, 32), (9, 28), (9, 25)); r(2, (28, 44), (34, 44), (40, 43), (45, 41), (47, 37), (45, 33), (44, 29), (46, 25), (45, 21), (44, 17)); r(3, (44, 14), (44, 13)); r(2, (43, 12), (37, 13), (31, 12), (27, 12))
r(2, (46, 41), (49, 45), (52, 46), (52, 44)); r(1, (52, 41), (52, 34), (53, 28), (52, 22), (52, 19)); r(1, (52, 16), (52, 11)); r(1, (52, 8), (51, 5), (46, 3), (38, 4), (31, 3), (26, 3), (14, 3)); r(2, (27, 25), (27, 22))
G = lambda *p: d.area('"', *p, on='.')
G((16, 45), (20, 45), (23, 46), (22, 48), (17, 47)); G((22, 40), (26, 41), (26, 43), (23, 43)); G((5, 30), (7, 30), (7, 33), (5, 34), (4, 32)); G((6, 35), (7, 35), (8, 39), (8, 42), (7, 40)); G((9, 34), (11, 34), (12, 36), (10, 36))
G((35, 46), (39, 45), (43, 46), (41, 48), (36, 48)); G((29, 41), (33, 41), (36, 43), (33, 43)); G((48, 33), (50, 33), (50, 37), (48, 36)); G((41, 24), (43, 24), (44, 29), (43, 31), (41, 29)); G((46, 22), (48, 22), (48, 25), (47, 25))
G((32, 10), (39, 10), (38, 12), (34, 12)); G((39, 1), (44, 1), (44, 3), (40, 4)); G((27, 4), (31, 4), (32, 6), (26, 6)); G((34, 2), (38, 3), (37, 5), (35, 5))
COVER = d.text(); KEY = {}
G4 = [[K.P1('L_f0'), K.P1('L_f1')], [K.P1('L_f3'), K.P1('L_f2')]]
h = Hung(W, H, 61, rock('basalt'), "0-50| 4", COVER, KEY, water=('auto', 'Magma', 'pf'), roads=[('patch', 'E_floorpatch_'), ('patch', 'S_floorpatch_')], steps='basalt', shade='e', hedge='char', ground=G4, tall=13622, ease=False)
h.sky = d.g == "'"; h.ridges = True
A = lambda *p: Canvas(W, H, '.').area('#', *p)
def up(n, *p): m = A(*p); h.ht = np.where(m, np.maximum(h.ht, n), h.ht); return m
# ---- the back wall: close together over the cove, with an elbow each side of it, and in the west it runs down behind the stump
edge(h, 5, (0, 13), (14, 17), (18, 16), (23, 18), (25, 16), (33, 19), (36, 18), (40, 17), (50, 16)); edge(h, 6, (0, 12), (14, 16), (17, 15), (22, 16), (25, 15), (32, 17), (36, 17), (39, 16), (50, 15)); edge(h, 7, (0, 11), (13, 14), (18, 13), (22, 15), (25, 14), (33, 16), (38, 15), (50, 14))
edge(h, 8, (0, 10), (6, 11), (12, 12), (17, 11), (24, 9), (31, 8), (42, 9), (47, 10), (49, 16)); edge(h, 9, (0, 9), (5, 8), (9, 10), (14, 11), (17, 10), (19, 9), (26, 7), (43, 7), (48, 9)); edge(h, 10, (0, 8), (5, 7), (8, 9), (12, 10), (15, 8), (18, 7), (24, 6), (34, 5), (41, 6), (47, 7), (51, 9))
# ---- the rim walk, and the wall under it: two lines, then four
up(5, (49, 18), (55, 18), (55, 43), (49, 43), (48, 39), (49, 35), (49, 29), (50, 27), (50, 21)); up(6, (50, 17), (55, 17), (55, 42), (50, 42), (49, 39), (50, 35), (50, 29), (51, 27), (51, 21)); up(8, (50, 11), (55, 11), (55, 17), (50, 17)); up(10, (49, 1), (55, 1), (55, 9), (50, 9))
# ---- the stump, with its top off; and the one that's still standing
st = [up(5, (3, 12), (11, 13), (12, 17), (12, 21), (9, 23), (4, 22), (2, 18)), up(6, (3, 12), (11, 13), (12, 20), (8, 22), (4, 21), (2, 17)), up(7, (4, 12), (10, 13), (11, 18), (9, 20), (5, 20), (3, 17)), up(8, (4, 13), (10, 14), (10, 17), (8, 19), (5, 18), (4, 16)), up(9, (5, 13), (9, 14), (9, 16), (7, 17), (5, 16))]
hn = [up(11, (2, 0), (12, 0), (13, 3), (11, 7), (7, 9), (3, 8), (1, 6)), up(12, (3, 0), (12, 0), (12, 3), (10, 7), (7, 7), (6, 5), (4, 4)), up(13, (5, 0), (11, 0), (11, 3), (9, 5), (7, 4)), up(14, (7, 0), (11, 0), (10, 2), (8, 2))]
# ---- its back, where it still stands up out of the fire
bk = [up(5, (15, 19), (18, 18), (21, 21), (23, 26), (21, 29), (19, 28), (20, 24), (17, 21)), up(6, (18, 19), (21, 22), (22, 26), (21, 27), (20, 23)), up(5, (30, 31), (32, 31), (34, 34), (33, 36), (30, 36), (30, 33)), up(6, (31, 32), (33, 34), (32, 35)), up(5, (22, 31), (24, 30), (24, 32), (23, 34), (22, 33)), up(5, (35, 34), (38, 34), (41, 37), (40, 39), (37, 39), (35, 37)), up(6, (43, 38), (45, 39), (44, 41)), up(5, (42, 38), (45, 38), (46, 40), (44, 42), (42, 41))]
# ---- the underside
low = lambda n, *steps: [h.ht.__setitem__((slice(y, None), slice(x, x1)), np.minimum(h.ht[y:, x:x1], n)) for (x, y), (x1, _) in zip(steps, list(steps[1:]) + [(W, 0)])]
low(3, (0, 42), (7, 46), (10, 47), (15, 48), (20, 49), (32, 48), (40, 49), (46, 48), (50, 47)); low(2, (0, 43), (7, 47), (10, 48), (15, 49), (20, 50), (32, 49), (40, 50), (46, 49))
h.settle(); pale = (h.ht > 10) & A((0, -1), (13, -1), (13, 9), (0, 9)) | np.logical_or.reduce(st) | np.logical_or.reduce(bk); h.rocky |= pale & (h.ht > 4) & ~h.sky; h.wet &= h.ht == 4; h.rocky[36, 36:39] = False
h.flight(43, 15, 3, 3, 'basalt'); h.flight(51, 8, 3, 2, 'basalt'); h.flight(51, 14, 3, 3, 'basalt'); h.flight(51, 41, 3, 2, 'basalt')
P = lambda *t: [h.put(*q) for q in t]
# ---- the top step: down into the dark, the sign, a flag, and the stones.  Everybody who gets up here puts down a bit of the horn they've picked up on the way
STONE, CHIP, BRIT = 28380, 28381, (28359, 28360, 28361)
h.flight(26, 46, 3, 2, 'basalt'); h.raws += [(0, x, 48, 23906) for x in (26, 27, 28)] + [(1, x, 48, 505) for x in (26, 27, 28)]
P(('pf_signpost', 24, 46), ('wr_ban_ash', 30, 45)); h.tile(STONE, (31, 47), (32, 47), (32, 46), (22, 46)); h.tile(CHIP, (31, 46), (33, 47))
# ---- the rest-fire
P(('fw_brazier', 31, 42), ('pf_logbench', 34, 45)); h.tile('wr_sacks', (35, 42), (36, 42))
# ---- the gauge, on its wire: the other end's in the lava
h.tile('wr_dial', (21, 43)); h.tile('lm_cable_v', (21, 42), (21, 41), (21, 40)); h.tile('lm_gearbox', (20, 43))
# ---- the Directorate's rig, still running; and the tent of whoever was going to come back up and read it
P(('cv_pump', 46, 25), ('lm_gen', 47, 28), ('lm_rack', 49, 27), ('wr_tent_w', 47, 30), ('hb_boxes', 45, 31), ('wr_tripod', 43, 21)); h.tile('lm_cable_h', (45, 26), (44, 26), (43, 26), (42, 26))
# ---- the altar in the cove: the same stones, carried the rest of the way
P(('fw_brazier', 27, 20), ('pf_roadstone', 25, 17), ('pf_roadstone', 31, 18)); h.tile(STONE, (26, 21), (29, 21)); h.tile(CHIP, (28, 21), (25, 20))
# ---- the rim: somebody's bench, and the one tree that ever had a go
P(('pf_stonebench', 29, 3), ('lm_viewer', 53, 29), ('x_dead_char', 31, 1))
# ---- glass, where he's walked
P(('cr_orange_t', 48, 1), ('cr_orange_e', 47, 3), ('cr_orange_e', 45, 2), ('cr_orange_t', 52, 2))
# ---- what came off when it broke: big and pale under the stump, smaller further on
P(('x_boulder_basalt', 5, 24), ('x_boulder_basalt', 6, 27), ('x_boulder_basalt', 40, 42)); h.tile(STONE, (8, 24), (7, 26), (10, 30), (9, 22), (42, 44), (12, 41)); h.tile(CHIP, (6, 29), (10, 22), (43, 45), (13, 42), (10, 34)); h.tile('S_rubble0', (8, 26), (9, 29), (7, 30), (43, 44)); h.tile('S_rubble1', (9, 24), (15, 22), (18, 27), (24, 32), (29, 33))
# ---- the mountain's own
P(('L_stal', 11, 42), ('L_stal', 41, 9), ('L_stal', 24, 10), ('L_stal', 47, 41), ('L_stal', 46, 43)); h.tile('L_rock0', (45, 46), (48, 20), (27, 10), (38, 2), (6, 38), (43, 19), (10, 44), (47, 47)); h.tile('L_rock1', (47, 45), (47, 19), (26, 11), (7, 40), (31, 22), (46, 12)); h.tile('L_rubble0', (15, 44), (40, 11), (33, 10), (43, 32)); h.tile('L_rubble1', (38, 44), (30, 10), (19, 45), (20, 4))
# brittle white scrub, in out of the wind
for t, q in zip(BRIT * 5, ((29, 9), (30, 9), (31, 10), (45, 11), (45, 10), (46, 11), (48, 21), (47, 21), (48, 22), (7, 42), (8, 43), (6, 41), (22, 4), (23, 4), (24, 5))): h.tile(t, q)
# ---- the breaks, with the fire up through them; and the stump, which hasn't gone out
P(('cr_orange_e', 14, 27), ('cr_orange_e', 17, 27), ('cr_orange_e', 23, 33)); [h.put(n, x, y, 99) for n, x, y in (('fw_smoke_a', 7, 13), ('fw_smoke_a', 22, 28), ('lm_steam0', 34, 31), ('fw_smoke_a', 41, 36), ('lm_steam1', 13, 21))]
# ---- who lives here
h.life('CENTISKORCH', 32, 43, 'sleeps', face='left', why="wrapped round the foot of the rest-fire.  Everybody who gets up here says how kind it is that somebody keeps it lit.  It's never been a fire; it's whatever she's lying against")
h.life('TORKOAL', 19, 43, face='right', why="watching the needle on the gauge.  When it goes over he lets his own steam off, to keep it company")
h.life('CAMERUPT', 38, 36, 'sleeps', face='left', why="asleep on the piece of the horn that nobody can get to, two humps in a heap of rock, and has been long enough that it's on the climbers' map as two rocks")
h.life('MAGCARGO', 16, 34, 'flies', [(16, 34), (21, 36), (24, 37), (21, 38), (17, 37)], face='right', why="going across the lava the way you'd go across a wet field, not hurrying")
h.life('SLUGMA', 15, 36, 'flies', [(15, 36), (18, 35), (22, 36), (22, 38), (18, 38)], face='right', why="hers, behind, going round everything she went straight through")
h.life('SALAZZLE', 47, 38, face='left', why="has the warm side of the tip, where it's stuck in the shore, and doesn't fetch anything herself")
h.life('SALANDIT', 44, 37, 'walks', [(44, 37), (45, 37), (46, 37), (45, 37)], face='right', why="first in the line, with something for her")
h.life('SALANDIT', 43, 36, face='right', why="second, holding his up already")
h.life('SALANDIT', 43, 34, face='down', why="third, and he's just seen that there's a ball lying there and nobody's said whose")
h.life('HEATMOR', 47, 27, face='up', why="found the rig when it was hissing and has been licking the pump ever since.  It's why the needle on the rack says what it says")
h.life('HOUNDOOM', 16, 43, face='right', why="counting people up the steps, and her own two behind her")
h.life('HOUNDOUR', 14, 45, 'sleeps', face='right', why="hers, in the ash, which is warm from underneath")
h.life('HOUNDOUR', 15, 45, 'bolts', face='up', why="hers too, supposed to be asleep")
h.life('NUMEL', 38, 44, 'grazes', face='down', why="its hump's alight.  It's got a feeling there was something")
h.life('TURTONATOR', 10, 37, face='right', why="sits at the edge with its back to you, all spikes, and waits for somebody to try it")
h.life('GEODUDE', 9, 31, face='down', why="lying in with the bits of horn as if it had come down with them.  It's the wrong colour")
h.life('DRAMPA', 30, 11, face='right', why="comes up to hear Dorn practise what he's going to say when he wins.  It's the only one who hasn't told him to stop")
h.life('SIZZLIPEDE', 29, 23, 'sleeps', face='left', why="under the altar, on the side the heat comes from")
h.life('SIZZLIPEDE', 30, 23, 'sleeps', face='right', why="end to end with the other, so they make one long one, like their mother")
h.life('DRUDDIGON', 43, 4, face='up', why="on the top edge with its wings open to the fire, getting warm for the night.  It's got the cold side of the mountain to go home to")
h.life('TALONFLAME', 34, 22, 'flies', [(34, 22), (38, 21), (39, 25), (36, 28), (32, 27)], face='right', why="going round and round over the middle, where the air goes up by itself, not moving a feather")
h.life('SKARMORY', 4, 5, 'flies', [(4, 5)], face='down', why="nests on the shoulder of the horn that's left.  She was on the other one before")
# her nest, and what the horn's like inside: it shows at every broken end
h.iron = [(1, 5, 5, 23935), (2, 6, 12, 22898), (1, 6, 13, 22899), (2, 9, 15, 22896), (1, 9, 16, 22897)]
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
