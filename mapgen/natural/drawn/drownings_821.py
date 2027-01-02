"""The Drownings (821).  The idea: you can still see the street plan.  The stair comes down a sea cliff to a strip of beach and the street just goes on, out under the water: two rows of roofs, only
the tops of them, with the buoys down the middle, bending the way the street bent.  The one hill the town had is an island now, and you get to it round the outside, by jetty and mudbank, because
boats kept hitting chimneys.
What it was built of: small houses in every colour there is, one each, so that a boat coming home in a fog could find its own street and a man his own door.  The boats still steer by them: red to port, yellow to starboard.  They're the same
houses in the same order as on the street itself, under the water (822).  The round towers are the old harbour wall's, and the Coastwatch has the
last of them that's still dry.  What's been built since is all up on the cliff, out of reach: the lifeboat shed, the lookout, the cottage.
What nobody else has: the roofs.
  0 the sea and what stands out of it, 4 the cliff."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(84, 68, '~'); A = d.area
# ---- the cliff, the whole length of the north
A('#', (-1, -1), (85, -1), (85, 11), (70, 10), (60, 13), (40, 14), (24, 14), (14, 11), (6, 6), (-1, 4)); A('.', (26, -1), (57, -1), (59, 5), (55, 11), (40, 11), (27, 11), (24, 5))
# ---- the beach under it, the headland, the spit, the bank, and the hill
A('s', (12, 11), (24, 13), (40, 13), (52, 13), (54, 15), (50, 18), (44, 18), (37, 20), (27, 20), (18, 17))
A('s', (64, 10), (84, 10), (84, 52), (80, 56), (70, 58), (63, 54), (60, 49), (60, 41), (62, 34), (60, 27), (62, 20)); A('.', (65, 12), (84, 10), (84, 50), (78, 54), (69, 54), (64, 49), (64, 41), (66, 33), (65, 25), (66, 18)); A('#', (80, 11), (84, 10), (84, 50), (80, 52), (81, 43), (78, 35), (81, 25), (79, 17))
A('s', (-1, 36), (8, 34), (13, 36), (17, 41), (17, 46), (14, 50), (17, 55), (21, 59), (16, 63), (9, 62), (6, 56), (-1, 55)); A('.', (-1, 38), (6, 36), (11, 39), (12, 45), (8, 52), (-1, 54))
A('s', (19, 34), (24, 32), (29, 34), (29, 38), (24, 40), (19, 38))
A('s', (26, 46), (30, 43), (37, 42), (47, 41), (53, 43), (55, 48), (52, 53), (46, 56), (36, 55), (29, 51)); A('.', (30, 46), (38, 44), (47, 43), (52, 45), (52, 49), (46, 53), (36, 52), (31, 50))
# ---- the ways
d.run('_', 5, (42, -3), (42, 11), off='~'); d.run('_', 3, (-3, 46), (7, 46), (13, 43), off='~'); d.run('_', 3, (29, 47), (38, 46), (46, 47), (52, 47), off='~'); d.run('_', 3, (62, 47), (66, 46), (69, 40), (69, 24), (71, 19), off='~')
G = lambda *p: d.area('"', *p, on='.')
G((66, 26), (68, 26), (68, 38), (65, 42), (64, 41), (67, 34)); G((66, 48), (76, 45), (80, 50), (76, 53), (69, 53)); G((72, 20), (79, 19), (80, 24), (72, 25)); G((0, 38), (6, 37), (10, 40), (8, 44), (0, 44)); G((0, 49), (9, 48), (7, 52), (0, 53)); G((31, 49), (43, 49), (46, 52), (36, 52)); G((38, 43), (52, 44), (52, 45), (36, 45)); G((26, 5), (30, 10), (38, 10), (38, 9)); G((46, 1), (54, 1), (57, 6), (54, 9), (46, 9))
A('f', (24, 1), (27, 1), (27, 3), (25, 3), on='.'); A('f', (48, 50), (52, 50), (50, 52), on='.'); A('f', (70, 42), (77, 42), (77, 43), (70, 44), on='.')
COVER = d.text()
KEY = dict(f=[4939, 4941, 5639])
h = Sketch(84, 68, 55, rock('sand'), "0-67| 0", COVER, KEY, wood=['nt_teal_a', 'nt_pine_a'], water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='sand')
for i in range(4): edge(h, 4 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 1, 0), (5, 3, -1), (10, 6, -1), (17, 8, -1), (25, 10, -1), (52, 9, 1), (60, 7, 1), (70, 6, 0), (80, 7, 0))])
h.wild &= h.ht % 4 == 0; h.settle(); h.wet &= h.ht == 0; h.sand &= h.ht == 0; h.flight(40, 10, 5, 4, 'sand')
P = 'pier'
for x0, y0, x1, y1 in ((20, 17, 23, 35), (14, 36, 20, 38), (25, 38, 28, 47), (53, 46, 62, 48), (29, 18, 33, 28), (10, 51, 12, 57) if 0 else (3, 33, 5, 37)): h.planks(x0, y0, x1, y1, P)
h.clear(70, 25, 77, 43); h.put('ap_light', 72, 26); h.put('stw_bastion_back', 69, 11); h.put('stw_bastion', 69, 13); h.put('stw_gate_low_door', 70, 16); h.bit('stw_wall_m', 0, 0, (71, 11))           # the Coastwatch: a round stone fort with one door, and the only one of the town's towers that's still dry
def roof(n, x, y, k):
    """a house the sea's had: the first k rows of it, and the rest under water"""
    S = K.STAMPS[n]
    for j in range(k):
        for i in range(S['w']):
            t = [int(S['layers'][z][j][i]) for z in range(3)]; t = [v for v in t if v]
            if t and 0 <= x + i < 84 and 0 <= y + j < 68 and h.c[y + j, x + i] == '~': h.raws.append((2, x + i, y + j, t[-1]))
W, E_ = ('dp44', 'hg50', 'dp80', 'dp65', 'mo17'), ('mo19', 'mo18', 'hg59', 'dp68', 'dp45')           # the street: its west side and its east side, and how it bends
for i, (c, y, k, q) in enumerate(((43, 22, 3, 3), (44, 26, 4, 3), (46, 31, 2, 2), (48, 34, 3, 3), (50, 38, 2, 3))): roof(W[i], c - 2 - K.STAMPS[W[i]]['w'], y, k); roof(E_[i], c + 3, y - 1, q); h.put('hb_buoy', c, y + 1)
for i, (c, y) in enumerate(((44, 58), (42, 62), (40, 65))): roof(W[4 - i], c - 2 - K.STAMPS[W[4 - i]]['w'], y, 2); roof(E_[4 - i] if i < 2 else 'dp34', c + 3, y - 1, 2); h.put('hb_buoy', c, y)
for n, x, y, k in (('stw_tower_round', 12, 23, 4), ('dp29', 6, 26, 3), ('dp35', 14, 30, 2), ('stw_tower_round', 57, 22, 3), ('dp83', 56, 30, 3), ('stw_tower_round', 33, 34, 3), ('dp45', 31, 38, 2), ('mo20', 1, 21, 3), ('stw_tower_round', 3, 60, 3), ('stw_tower_round', 62, 61, 2),
                   ('mo18', 70, 62, 3), ('dp80', 25, 60, 2), ('stw_tower_round', 79, 60, 4), ('dp64', 9, 18, 3), ('stw_tower_round', 5, 14, 4), ('dp34', 0, 10, 3), ('mo19', 54, 63, 2), ('dp44', 14, 65, 2)): roof(n, x, y, k)           # the rest of the town: the seamen's hall, the big green house, and the towers the harbour wall had
for n, x, y in (('vb_blue', 28, 2), ('gl_cot', 48, 1), ('pf_signpost', 45, 15), ('stw_tower_round', 35, 4), ('hb_lamp2', 38, 14), ('hb_barrels', 34, 14), ('hb_crane', 14, 42), ('hb_wheelhouse', 10, 37), ('hb_fish', 14, 46), ('hb_boat1', 49, 15), ('hb_boat2', 31, 53), ('hb_boat3', 26, 21), ('hb_boat4', 45, 33), ('hb_boat1', 10, 56), ('hb_boat2', 49, 51), ('hb_boat3', 42, 60), ('pf_anchor', 32, 50), ('nr_col', 47, 50), ('nr_col', 35, 43), ('nr_ruin', 48, 43), ('mn_piano', 38, 47), ('hb_washline', 2, 40), ('hb_boxes', 4, 48), ('hb_crates4', 62, 24), ('hb_boxes', 61, 38), ('hb_boat2', 62, 31), ('hb_boat4', 66, 55), ('hb_barrels', 25, 34), ('hb_boat1', 24, 15),
                ('hb_post1', 19, 24), ('hb_post1', 24, 24), ('hb_post1', 19, 29), ('hb_post1', 24, 29), ('hb_post1', 28, 25), ('hb_post1', 34, 25), ('hb_post1', 24, 42), ('hb_post1', 29, 41), ('nt_boulder', 60, 13), ('nt_boulder', 17, 15), ('nt_boulder', 63, 51), ('nt_boulder', 19, 60), ('nt_boulder', 79, 54), ('nt_boulder', 27, 36), ('nt_boulder', 51, 13), ('nt_boulder', 12, 52), ('nt_boulder', 44, 54), ('nt_stump', 78, 21), ('nt_shrub0', 65, 23), ('nt_shrub1', 70, 46), ('cs_shell0', 13, 54), ('cs_shell1', 16, 58), ('cs_kelp0', 9, 58), ('cs_shell0', 26, 18), ('cs_kelp1', 42, 17), ('cs_shell1', 38, 54), ('cs_kelp0', 63, 29), ('cs_shell0', 64, 43), ('nr_colfall', 12, 60), ('hb_buoy', 17, 56), ('nt_log', 78, 50), ('hb_lamp2', 39, 8), ('hb_lamp2', 45, 8)): h.put(n, x, y)
for x, y in ((78, 28), (79, 38), (70, 50), (3, 50), (5, 38) if 0 else (7, 41), (57, 4), (54, 7), (34, 50), (77, 47), (76, 14)): h.tree('nt_teal_a', x, y)
h.doorways = [(51, 8)]                                                                                   # the cottage's door, drawn and shut
# ---- the three trenches, where you can dive: a yard round the little blue roof, the open water off the jetty's end, and the middle of the street.  What's under every square of them is open ground on 822
deep = Canvas(84, 68, '.'); deep.area('x', (15, 27), (18, 27), (18, 28), (19, 28), (19, 30), (14, 30), (14, 32), (18, 32), (18, 33), (16, 33), (16, 34), (12, 34), (12, 33), (11, 33), (11, 30), (13, 30), (13, 28), (15, 28)); deep.area('x', (30, 29), (33, 29), (33, 30), (35, 30), (35, 32), (36, 32), (36, 34), (33, 34), (33, 36), (31, 36), (31, 37), (29, 37), (29, 34), (28, 34), (28, 31), (30, 31)); deep.area('x', (44, 25), (47, 25), (47, 28), (49, 28), (49, 31), (50, 31), (50, 33), (48, 33), (48, 32), (45, 32), (45, 28), (44, 28))
black = h.two((deep.g == 'x') & h.wet); s3 = shapes(black)
for y, x in np.argwhere(black): h.raws += [(0, int(x), int(y), RC.vauto('rejuvenation', 'Ocean', 0)), (1, int(x), int(y), RC.vauto('rejuvenation', 'Sea deep', 0) + int(s3[y, x]))]
# ---- who lives here
W_ = 'the gulls had the roofs before the boats came back'
h.life('WINGULL', 40, 26, 'flies', [(52, 23), (58, 34), (44, 38), (34, 30)], why=W_); h.life('WINGULL', 41, 27, 'flies', [(53, 24), (59, 35), (45, 39), (35, 31)], why=W_)
h.life('PELIPPER', 30, 14, 'stands', face='down', why='waits by the medic for scraps, every day, same spot')
h.life('KRABBY', 24, 18, 'grazes', why='the beach is theirs at low water'); h.life('KRABBY', 47, 17, 'bolts', why='sideways into the sea when you walk up'); h.life('KRABBY', 14, 58, 'grazes', why='digging at the end of the spit'); h.life('KINGLER', 17, 59, 'stands', face='left', why='big enough not to run')
h.life('LAPRAS', 26, 57, 'swims', [(26, 63), (48, 64), (48, 57)], why='swims the length of the street and back, the way it did when it was a ferry stop')
h.life('MANTYKE', 55, 24, 'swims', [(55, 29), (58, 28)], why='chasing the buoys'); h.life('WISHIWASHI', 10, 21, 'swims', [(16, 22), (17, 30), (11, 32)], why='a shoal in between the chimneys')
h.life('MACHOKE', 13, 47, 'walks', [(13, 51)], why='unloads the fish from the crane to the stall'); h.life('CRAMORANT', 33, 28, 'stands', face='down', why='fishes off the end of the dive jetty')
h.life('LOUDRED', 41, 50, 'stands', face='left', why='listens to the piano; joins in') if 0 else h.life('CORPHISH', 40, 52, 'stands', face='up', why='sits under the piano when nobody is playing it')
h.life('WOOLOO', 67, 30, 'grazes', why='the lighthouse keeper keeps three'); h.life('WOOLOO', 66, 40, 'grazes', why='the lighthouse keeper keeps three'); h.life('WOOLOO', 76, 48, 'sleeps', why='the third, asleep in the long grass')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
