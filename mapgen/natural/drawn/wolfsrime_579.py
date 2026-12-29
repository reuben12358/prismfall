"""The Wolfsrime (579).
What it is: the widest road in the country, and nobody's on it.  They used to bring a thousand head down here to the Pass every autumn, and the road is as wide as that was, worn down between its banks
like a river bed; then Frostwick blazed the other way round, and the wood has started coming down off the banks to have it back.
The big thing: the road itself, a sunk white avenue through black trees, down two flights of steps wide enough for a herd, and the frozen river it has to cross.  You only ever go down it.
Who lives here: Mightyena.  They walk along the top of the bank and keep level with you.  And the flock: some of the last drove never got to the Pass, and their great-grandchildren sleep in the fold by
the bothy, one ram on his feet.
The small places: the wagon that went into the ford the last autumn and is still in it; the drovers' stand and the kiln gone cold; the fold; the hollow in the west bank, and who it's for.  Three white
birches, each with something to say: the one with claw marks, the one with the bell, the one with the skull.  4 the top, 2 the middle, 0 the river and the way out."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(80, 88, '#')
R = lambda *p: d.area('.', *p)
# ---- the drove road, as wide as the herd was
R((34, -2), (44, -2), (46, 9), (49, 15), (46, 21), (47, 26), (54, 27), (54, 36), (51, 43), (49, 48), (47, 54), (50, 60), (55, 67), (53, 74), (50, 79), (47, 84), (47, 90), (37, 90), (38, 82), (39, 74), (35, 68), (28, 60), (27, 52), (28, 45), (34, 38), (38, 32), (38, 27), (36, 20), (34, 14), (33, 6))
# ---- the hollow in the bank on the one side
R((37, 25), (32, 26), (26, 27), (23, 24), (26, 20), (32, 20), (37, 21))
# ---- the den on the other, round behind the birch
R((47, 27), (51, 23), (55, 18), (58, 14), (63, 13), (70, 14), (72, 18), (67, 21), (60, 22), (56, 25), (54, 29))
# ---- the drovers' stand
R((14, 43), (19, 42), (28, 43), (30, 48), (29, 53), (22, 52), (14, 50), (13, 46))
# ---- below the river: the fork on one bank, the bothy on the other
R((25, 62), (36, 62), (38, 70), (30, 70), (26, 67)); R((48, 59), (59, 57), (60, 63), (63, 68), (68, 70), (68, 75), (62, 77), (56, 76), (50, 78), (50, 64))
# ---- the top of the east bank, where they walk
R((57, 27), (60, 26), (60, 41), (57, 41))
# ---- the river, frozen where it stood
d.run('~', 5, (84, 48), (72, 51), (63, 54), (52, 55), (42, 55), (32, 57), (22, 60), (10, 59), (-3, 63), off='')
# ---- the landings at the steps are still whole
S = lambda *p: d.area('_', *p, on='.')
S((37, 22), (45, 22), (45, 24), (37, 24)); S((37, 26), (45, 26), (45, 28), (37, 28)); S((31, 42), (41, 42), (41, 44), (31, 44)); S((31, 46), (41, 46), (41, 48), (31, 48))
G = lambda *p: d.area('"', *p, on='.')
G((33, 6), (36, 7), (37, 13), (38, 20), (36, 20), (34, 14)); G((42, -2), (44, -2), (46, 9), (49, 15), (47, 18), (44, 12), (42, 5)); G((23, 24), (26, 20), (32, 20), (31, 22), (26, 25), (25, 27)); G((48, 27), (52, 27), (54, 30), (54, 36), (51, 38), (51, 31)); G((38, 30), (41, 32), (40, 36), (35, 40), (33, 40), (37, 35)); G((63, 13), (70, 14), (72, 18), (68, 19), (66, 16)); G((56, 22), (62, 20), (62, 22), (56, 25))
G((13, 46), (17, 48), (24, 51), (28, 51), (28, 53), (14, 51)); G((43, 46), (49, 46), (48, 51), (44, 53), (41, 50)); G((25, 63), (29, 65), (29, 69), (26, 67)); G((49, 60), (54, 62), (57, 67), (52, 67), (48, 63)); G((36, 64), (39, 66), (42, 73), (41, 80), (38, 82), (39, 74), (34, 68)); G((49, 75), (54, 76), (50, 79), (47, 84), (47, 78)); G((63, 68), (68, 70), (68, 75), (64, 76), (65, 71))
COVER = d.text()
h = Sketch(80, 88, 52, rock('slate'), "0-87| 0", COVER, {}, wood=['x_tree_night', 'x_pine_night', 'x_tree_night'], water=('auto', 'Frozen Pond', 'pf'), roads=[('street', 'slate')], steps='slate', tall=8331, shade='s', hedge='night', ground=10395)
h.ridges = True
def ring(n, *pts): h.raise_(n, Canvas(80, 88, '.').area('#', *pts))
# ---- the road drops twice, and the steps are as wide as it was
edge(h, 4, (0, 37), (24, 38), (32, 35), (35, 30), (36, 24), (46, 22), (50, 18), (54, 13), (60, 11), (73, 12)); edge(h, 3, (0, 38), (25, 39), (33, 36), (36, 31), (37, 25), (47, 23), (51, 19), (55, 14), (61, 12), (72, 13))
edge(h, 2, (0, 40), (29, 44), (47, 44)); edge(h, 1, (0, 41), (28, 45), (48, 45))
# ---- its banks: a thousand years of hooves put it this far down
ring(5, (-2, -2), (33, -2), (32, 6), (33, 13), (32, 18), (26, 19), (22, 22), (21, 28), (-2, 32)); ring(6, (-2, -2), (32, -2), (31, 6), (32, 12), (31, 16), (25, 17), (20, 21), (19, 26), (-2, 30))
ring(5, (45, -2), (47, 8), (50, 13), (53, 10), (60, 8), (82, 10), (82, -2)); ring(6, (46, -2), (48, 7), (52, 8), (60, 6), (82, 8), (82, -2))
ring(3, (55, 26), (59, 23), (67, 23), (73, 20), (82, 17), (82, 43), (52, 43), (55, 36)); ring(4, (56, 27), (60, 24), (68, 24), (74, 21), (82, 19), (82, 42), (54, 42), (56, 36))
ring(1, (-2, 67), (24, 67), (27, 71), (35, 71), (38, 75), (37, 81), (36, 90), (-2, 90)); ring(2, (-2, 69), (23, 69), (26, 73), (34, 73), (37, 76), (36, 81), (35, 90), (-2, 90))
ring(1, (48, 90), (48, 84), (52, 79), (65, 78), (71, 74), (82, 73), (82, 90)); ring(2, (49, 90), (49, 85), (53, 80), (66, 80), (72, 76), (82, 75), (82, 90))
h.settle(); h.wet &= h.ht == 0
h.flight(37, 24, 8, 2, 'slate'); h.flight(31, 44, 10, 2, 'slate')
# ---- what still shows of the rest of the paving, stone by stone: row, first, last
stone, more = themes.TINT['street_slate']
for y, x0, x1 in ((0, 36, 39), (1, 36, 40), (2, 36, 40), (3, 37, 40), (4, 37, 39), (5, 38, 38), (8, 40, 42), (9, 39, 42), (10, 40, 43), (11, 41, 42), (15, 40, 41), (16, 39, 43), (17, 40, 43), (18, 40, 43), (19, 39, 42), (20, 38, 43), (21, 39, 44),
                  (29, 39, 43), (30, 41, 44), (31, 43, 44), (33, 45, 48), (34, 44, 48), (35, 45, 47), (36, 46, 48), (37, 47, 47), (39, 41, 43), (40, 38, 43), (41, 33, 40), (49, 33, 38), (50, 34, 37), (51, 36, 36),
                  (61, 39, 41), (62, 39, 43), (63, 41, 44), (64, 42, 44), (65, 43, 43), (68, 45, 47), (69, 45, 48), (70, 46, 48), (71, 46, 47), (75, 43, 45), (76, 43, 46), (77, 44, 46), (78, 44, 44), (81, 42, 43), (82, 41, 44), (83, 40, 43), (84, 41, 41)):
    for x in range(x0, x1 + 1): h.tile(stone + 48 + (y * 3 + x * 5) % more if (y * 7 + x * 13) % 5 == 0 and more else stone, (x, y))
h.mouth(63, 12)
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the wood coming down to have the road back
T('x_tree_night', (42, 13), (34, 17), (44, 7), (36, 34), (50, 33), (44, 36), (28, 47), (45, 48), (42, 68), (49, 73), (36, 62), (52, 63), (40, 77))
T('x_pine_night', (42, 5), (37, 13), (45, 17), (41, 14), (43, 31), (49, 29), (39, 37), (36, 49), (47, 41), (43, 64), (47, 65), (46, 73), (38, 80), (45, 81), (57, 63), (62, 66), (33, 40), (39, 48), (35, 10), (64, 70), (16, 50))
# ---- three birches
T('x_dead_bone', (45, 27), (39, 32), (30, 66))
P(('pf_bellpost', 42, 32), ('wr_bones1', 33, 68))
# ---- the stones they set to find the road by
P(('fw_stone', 35, 4), ('fw_stone', 45, 20), ('fw_stone', 36, 22), ('fw_stone', 30, 43), ('fw_stone', 42, 43), ('fw_stone', 29, 53), ('fw_stone', 46, 51), ('fw_stone', 37, 59), ('fw_stone', 48, 58), ('pf_signpost', 40, 5))
# ---- the last wagon
P(('pf_wagon', 35, 55), ('fw_crack0', 34, 57), ('fw_crack1', 38, 56), ('fw_crack0', 39, 54), ('hb_boxes', 40, 58), ('x_boulder_slate', 50, 53), ('x_boulder_slate', 26, 58), ('x_boulder_slate', 61, 54), ('x_boulder_slate', 14, 58), ('fw_crack1', 18, 60), ('fw_crack0', 56, 56), ('fw_crack1', 68, 51))
# ---- the drovers' stand: kiln cold, stools still round the fire
P(('nt_rock_big', 19, 42), ('fw_rack', 24, 43), ('pf_logbench', 23, 49), ('wr_firering', 22, 50), ('pf_lantern', 26, 44), ('hb_keg', 17, 45), ('fw_drift1', 18, 45), ('fw_drift1', 21, 45), ('fw_wood', 15, 44))
# ---- the hollow
P(('pf_fleececross', 29, 19), ('fw_drift1', 28, 22), ('fw_drift1', 31, 22))
# ---- the den: a giant came down over it
P(('nt_birch_h', 60, 14), ('nt_birch_h2', 64, 13), ('x_boulder_slate', 65, 14), ('wr_bones0', 60, 19), ('wr_bones1', 65, 18), ('x_boulder_slate', 57, 16))
# ---- the bothy, and the fold beside it with half its rails down
h.house('wb_hut', 60, 74); P(('fw_wood', 63, 74), ('fw_smoke_w', 61, 69))
h.rail(51, 69, 56, 74, gaps=((53, 74), (54, 74), (51, 71), (55, 69)))
P(('wr_stakes', 56, 58), ('wr_bones0', 55, 59), ('hb_barrel2', 57, 73))
# ---- where it stops: a bank of packed snow, and the marks of everything that went down it
h.tile('lgs_w', (39, 87)); h.tile('lgs_m', *[(x, 87) for x in (40, 41, 42, 43)]); h.tile('lgs_e', (44, 87)); h.tile('fw_tracks0', (42, 85), (42, 86), (42, 87), (40, 86), (40, 87)); P(('fw_sled', 44, 84), ('fw_drift1', 38, 86), ('fw_drift1', 45, 86), ('fw_drift1', 42, 11), ('fw_drift1', 46, 33), ('fw_drift1', 39, 1), ('fw_drift1', 41, 62), ('fw_drift1', 47, 70))
L = h.life
L('MIGHTYENA', 58, 30, 'walks', [(58, 30), (58, 39)], face='down', why='on top of the bank, keeping level with whoever is on the road'); L('MIGHTYENA', 58, 34, 'stands', face='left', why='on top of the bank, looking down at the road')
L('MIGHTYENA', 58, 61, 'stands', face='down', why='at the edge of the trees below the river, counting the flock')
L('DUBWOOL', 53, 73, 'stands', face='up', why='the ram: stands in the gap where the gate was'); L('WOOLOO', 54, 70, 'sleeps', face='left', why='the flock that never got to the Pass'); L('WOOLOO', 53, 71, 'sleeps', face='right', why='the flock that never got to the Pass'); L('WOOLOO', 54, 71, 'sleeps', face='down', why='the flock that never got to the Pass'); L('WOOLOO', 49, 70, 'grazes', face='left', why='out through the broken rail, as usual')
L('TREVENANT', 41, 18, 'stands', face='down', why='the wood taking the road back, in person')
L('MURKROW', 34, 55, 'stands', face='right', why='on the wagon, where there was once something to eat'); L('MURKROW', 38, 58, 'stands', face='left', why='the wagon crows'); L('MURKROW', 36, 53, 'flies', [(36, 53), (41, 51), (33, 50)], why='the wagon crows')
L('SNOM', 21, 46, 'sleeps', why='lives in the flue of the cold kiln; out for some air')
L('FROSLASS', 27, 22, 'stands', face='right', why='in the hollow by the fleece cross. She was there before it was')
L('MORELULL', 66, 17, 'stands', face='left', why='all that sleeps in the den now'); L('SHIINOTIC', 67, 16, 'stands', face='left', why='all that sleeps in the den now'); L('MORELULL', 60, 17, 'stands', face='right', why='all that sleeps in the den now')
L('STANTLER', 30, 51, 'bolts', face='right', why='down to the ice to cross, and thinking better of it')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
