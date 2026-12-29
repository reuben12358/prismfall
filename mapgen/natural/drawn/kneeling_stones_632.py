"""The Kneeling Stones (632).
1. What you'd tell a friend: the wind has been cutting people out of that plateau.  Nine are finished and on their knees with their backs to it.  The plaque says nine.  There's a tenth coming out of the wall.
2. The big thing: the row of them, from the plateau in the north-west where they come out of the rock, past the three great ones, to the ones in the east that have been there longest and are nearly sand
   again.  They all bow the same way, and every shadow points at the same bit of the north wall, wherever the sun is.
3. Who lives here: the ones that like a place where nobody stops.  A Cacturne has taken a place in the row.  Oricorio dance for the great stone, a Baltoy goes round them all, a Mandibuzz keeps checking.
4. The small places: the tenth, with its back still in the wall; the door the shadows point at; the caravan that has been waiting for the Embalmers long enough to pitch a tent; the water-bearer in the
   lee of the ninth; the old one that has lost its head, and the head.
Heights: 0 the sand, 1 to 3 a stone, up to 5 the plateau."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *

# ------------------------------------------------ the plateau, in digits: what the wind hasn't got to yet
z = Canvas(72, 54, '0'); Z = z.area
Z('5', (-1, -1), (73, -1), (73, 9), (66, 8), (61, 11), (55, 8), (46, 8), (43, 9), (40, 11), (32, 11), (30, 9), (27, 11), (21, 9), (17, 11), (15, 12), (6, 13), (4, 17), (4, 25), (2, 34), (-1, 36))                                 # the north and the west of it
Z('6', (-1, -1), (28, -1), (22, 3), (12, 4), (6, 8), (-1, 12)); Z('6', (48, -1), (73, -1), (73, 3), (62, 4), (52, 2)); Z('4', (73, 9), (73, 25), (67, 25), (64, 20), (63, 12)); Z('4', (73, 28), (73, 55), (56, 55), (59, 49), (64, 46), (66, 39), (67, 29)); Z('3', (41, 55), (43, 52), (50, 51), (58, 49), (58, 55))
Z('4', (31, 55), (29, 54), (23, 53), (17, 53), (9, 53), (3, 51), (2, 46), (-1, 45), (-1, 55))
# ------------------------------------------------ the nine, each one cut by hand.  Every line of a stone is one higher than the one round it
STONES = [
 (19, 14, ["....11111....", "...1222221...", "..122222221..", ".12222222211.", ".122222222111", "12222222.1221", "12222222.1221", "122222221.111", "122222221....", "12222222211..", "122222222221.", "122222222221.", "111111111111."]),
 (6, 23, ["......1111......", ".....122221.....", "...1122222211...", "..122222222221..", ".12222222222211.", "1222222222211111", "12222222222.1221", "12222222222.1221", "122222222222.111", "122222222222....", "1222222222221...", "12222222222221..", "11111111111111.."]),
 (39, 16, ["...1111....", "..122221...", ".12222211..", "12222221111", "122222.1221", "122222.1111", "1222222....", "12222222...", "11111111..."]),
 (39, 26, ["....1111....", "...122221...", "..12222221..", ".1222222111.", ".12222221221", "122222221221", "12222222.11.", "122222222...", "1222222222..", "1111111111.."]),
 (54, 18, ["..1111...", ".122221..", "12222111.", "12222122.", "122221111", "1222221..", "11111111."]),
 (24, 29, ["...111...", "..12221..", ".1222211.", "122221221", "122221221", "12222211.", "12222221.", "11111111."]),
 (50, 41, ["..1111...", ".122221..", ".1222211.", "12222121.", "1222211..", "1222221..", "1111111.."]),
 (4, 43, ["...111....", "..122211..", ".12222211.", "1222221221", "1222221221", "12222211..", "11111111.."]),
 (24, 43, ["..1111...", ".122221..", ".1222221.", "122221221", "122221111", "1222221..", "12222221.", "11111111."])]
# the tenth, that the wind is still at: its back is in the wall
TENTH = (4, 8, ["33333322111.....", "333333332221....", "3333333332221...", "33333333322221..", "333333333222221.", "3333333322222221", "33333332211.1221", "3333333221..1221", "3333333221...11.", "3333332221......", "33333222221.....", "222222222221....", "11111111111....."])
# what's left of older ones, that nobody counts any more
WORN = [(40, 45, ["..111..", ".12221.", "122221.", "1222211", "1111111"]), (59, 33, ["..11..", ".1111.", "111111", "111.11", "11111."]), (52, 36, [".11..", "1111.", "11111", "1111."]), (64, 39, [".111", "1111", "1111"])]
d = Canvas(72, 54, '.'); A = d.area; R = d.run
d.g[z.g != '0'] = ':'
G = lambda k, *p: A(k, *p, on='.')
# the caravan road, trodden down to the earth: in from the Marrow Road, down to the Leach, and off to Vigil as far as the barrier.  None goes to the door: nobody has made one
R('_', 4, (-3, 40), (8, 40), (18, 42), (30, 42), (36, 43), (36, 57)); R('_', 4, (34, 42), (44, 40), (52, 36), (58, 30), (64, 26), (75, 26)); R('_', 2, (36, 41), (36, 32))
# only out of the wind, under the bowed heads, does anything grow
G('r', (31, 19), (34, 21), (34, 26), (32, 28), (30, 23)); G('r', (21, 28), (24, 30), (24, 37), (19, 38), (20, 33)); G('r', (48, 21), (53, 20), (54, 24), (49, 25)); G('r', (49, 30), (53, 30), (52, 35), (48, 37)); G('r', (31, 34), (34, 34), (33, 39), (28, 40))
G('r', (57, 43), (63, 39), (62, 45), (57, 49)); G('r', (56, 9), (64, 11), (64, 17), (61, 18), (57, 14)); G('r', (17, 13), (21, 10), (27, 10), (24, 14), (19, 17)); G('r', (31, 47), (34, 48), (34, 52), (31, 52)); G('r', (4, 23), (8, 22), (6, 30), (4, 36), (2, 36))
COVER = d.text()
KEY = dict(r='tg_rust', y='tg_straw')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(72, 54, 56, rock('rust'), "0-53| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='rust', shade='e', hedge='dry', ground=DIRT, roads=[('patch', 'E_floorpatch_')])
h.ht = z.g.astype(int)
for x, y, rows in STONES + [TENTH] + WORN:
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c in '123': h.ht[y + j, x + i] = max(h.ht[y + j, x + i], int(c))
h.settle(); h.ridges = True; h.rocky = h.ht > 0
# ------------------------------------------------ their shadows.  Each one falls as far as the next stone, and the last of them on the door
q = Canvas(72, 54, '.'); S = lambda *p: q.area('s', *p)
S((27, 13), (32, 17), (35.5, 12.5), (34, 11.5)); S((14, 22), (21, 26), (22, 19), (18, 17)); S((40, 17), (45, 16), (41, 12), (39, 12)); S((38, 30), (43, 26), (39, 18), (39, 14), (37, 14)); S((53, 20), (58, 18), (45, 11), (41, 11), (42, 12))
S((27, 30), (32, 31), (35, 21), (35.5, 15), (33.5, 17))          # the three by the road throw theirs on the road, and people walk on them
m = h.two((q.g == 's') & (h.ht == 0) & (h.c != '_')); h.road(('patch', 'cs_wet_'), m); e = shapes(m); h.raws += [(2, int(x), int(y), K.P1('cs_wet_%02d' % e[y, x])) for y, x in np.argwhere(m)]
P = h.put
P('nt_hollow', 35, 8); P('nr_col', 33, 11); P('nr_col', 39, 11); P('nr_colfall', 37, 14)
P('pf_signpost', 8, 36); P('pf_signpost', 32, 42); P('pf_signpost', 65, 23); P('pf_roadstone', 35, 20)
for y in (25, 26, 27): P('pf_barricade', 67, y)
P('wr_tent_bone', 14, 44); P('wr_well', 16, 49); P('hb_barrel2', 17, 46)
# the caravan for Vigil, that has been waiting at the barrier long enough to put up a tent
P('x_boulder_rust', 48, 46); P('pf_wagon', 60, 28); P('wr_supply', 56, 26); P('wr_tent_w', 62, 21); h.tile('wr_firering', (61, 25)); h.tile('wr_sacks', (55, 27), (58, 27))
for n, x, y in (('x_dead_bone', 19, 45), ('x_dead_bone', 54, 14), ('x_dead_bone', 60, 45)): h.tree(n, x, y)
# the wind, on the sand it blows over: always from the west
for x, y, n in ((23, 12, 4), (25, 13, 3), (12, 21, 5), (10, 22, 3), (41, 14, 0), (46, 26, 4), (52, 26, 3), (51, 27, 0), (40, 36, 3), (41, 37, 2), (20, 40, 0), (3, 36, 4), (4, 37, 3), (48, 50, 4), (41, 51, 5), (43, 44, 5), (57, 36, 3), (58, 39, 3), (18, 49, 5), (20, 50, 4), (46, 12, 4), (53, 38, 3)):
    for i in range(n): h.tile('wr_ripple%d' % ((x + y + i) % 3), (x + i, y))
# ------------------------------------------------ who lives here
L = h.life
L('CACTURNE', 34, 33, 'stands', face='right', why='has been standing in line with the stones since morning, facing the way they face.  At dusk somebody will come close enough')
L('SILICOBRA', 33, 25, 'sleeps', why='is coiled up in the only shade there is at noon')
L('ORICORIO', 38, 18, 'stands', face='left', why='dances for the great stone')
L('ORICORIO', 38, 20, 'stands', face='left', why='dances for the great stone, a beat behind the first')
L('TRAPINCH', 16, 19, 'stands', face='up', why="has its pit where the wind drops what it cuts off the tenth one")
L('TRAPINCH', 24, 12, 'sleeps', why='waits in its pit with its mouth open')
L('SANDSLASH', 23, 32, 'stands', face='right', why="sharpens its claws on a pilgrim's back")
L('BALTOY', 20, 39, 'walks', [(26, 40), (33, 38), (26, 40)], why='goes round the stones and spins once in front of every one')
L('MARACTUS', 19, 49, 'stands', face='left', why='has come for the water, and shakes for it')
L('NUMEL', 59, 26, 'sleeps', why='belongs to the caravan.  It was told to wait')
L('YAMASK', 70, 26, 'stands', face='left', why='is on the other side of the barrier, looking through')
L('MANDIBUZZ', 30, 15, 'flies', [(44, 17), (50, 27), (32, 30), (14, 24)], why='goes from head to head and never finds one that falls over')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
