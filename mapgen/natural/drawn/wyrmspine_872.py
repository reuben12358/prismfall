"""The Wyrmspine (872).  The idea: Ashkaar's right.  There's a row of humps along the middle of the mountain, evenly spaced, biggest in the middle and tapering to a tail, and it bends the way
a thing that's asleep bends; the only way up is between two of them.  South's the belly, which is why the springs are warm.  0 the belly, 4 the back, 8 the roost.

Who lives here: dragons, at every age.
The small places: the jump, a gap in the back-bones where Bagon go off the edge one after another because one of these days it'll work; the roost by the gate, with its poles, its saddles on the
rail and a keeper's house; the drill ground on the west crest; the springs, with the towels out; and the mother's cave, in the ribs.
Built of (Flint, 2027-01-02): what Wyrmrest's built of, because this is its front step: two black pillars with nothing on top of them, and the roost-keeper's house in black clay, with a hide over the roof and another over the yard, where the saddles dry."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(108, 60, '#'); R = lambda *p: d.area('.', *p)
# ---- the roost, and the nest shelf
R((71, -2), (81, -2), (82, 6), (90, 9), (97, 11), (96, 16), (88, 19), (76, 20), (64, 19), (61, 14), (64, 9), (70, 7)); R((12, 13), (17, 10), (26, 9), (34, 11), (43, 12), (45, 17), (43, 20), (38, 21), (24, 21), (14, 19))
# ---- the back
R((33, 24), (44, 22), (58, 23), (72, 22), (86, 23), (97, 25), (99, 31), (94, 35), (82, 37), (60, 37), (46, 38), (36, 38), (33, 32))
# ---- the belly
R((-2, 43), (14, 42), (28, 43), (38, 41), (54, 41), (68, 40), (80, 40), (92, 39), (99, 42), (100, 48), (106, 50), (105, 56), (90, 57), (74, 55), (60, 57), (44, 56), (34, 54), (22, 53), (10, 53), (-2, 52))
# ---- the hot springs: three of them, running one into the next
d.area('~', (43, 44), (47, 42), (54, 43), (57, 46), (57, 51), (60, 52), (59, 55), (55, 57), (50, 56), (47, 53), (42, 52), (40, 48)); d.area('.', (47, 44), (52, 44), (52, 47), (47, 47))
# ---- the road
d.run('_', 4, (76, -3), (76, 6), (74, 13), (75, 20), (75, 26), (72, 32), (67, 36), (66, 44), (62, 48), (52, 49), (40, 48), (28, 46), (14, 47), (-3, 47), off='~'); d.run('_', 2, (72, 31), (62, 30), (50, 31), (40, 30), (38, 25), (38, 17), (30, 15), (20, 15), off='~'); d.run('_', 2, (66, 45), (76, 46), (88, 46), off='~')
# ---- what comes up where it's melted
G = lambda *p: d.area('"', *p, on='.')
G((64, 10), (71, 8), (72, 14), (66, 17), (62, 15)); G((80, 9), (90, 10), (96, 13), (90, 17), (80, 18), (79, 13)); G((13, 12), (22, 10), (30, 10), (27, 13), (17, 14)); G((16, 17), (30, 18), (36, 20), (22, 21)); G((40, 13), (45, 15), (43, 19), (41, 19))
G((42, 23), (56, 23), (68, 23), (72, 25), (68, 28), (56, 27), (44, 28)); G((78, 24), (90, 24), (97, 26), (92, 30), (82, 31), (78, 28)); G((74, 33), (84, 32), (92, 31), (90, 35), (76, 37)); G((44, 33), (52, 33), (52, 36), (45, 37)); G((56, 32), (65, 33), (64, 36), (57, 36)); G((33, 26), (36, 28), (37, 37), (34, 34))
G((0, 43), (14, 42), (24, 43), (20, 45), (0, 45)); G((0, 50), (14, 49), (28, 50), (32, 54), (20, 53), (8, 53), (0, 52)); G((30, 43), (40, 42), (41, 46), (32, 45)); G((34, 50), (41, 52), (46, 56), (36, 55)); G((58, 41), (64, 41), (64, 45), (58, 47)); G((70, 41), (84, 40), (84, 44), (70, 44))
G((62, 51), (74, 48), (86, 49), (84, 54), (72, 55), (62, 56)); G((92, 48), (100, 50), (106, 52), (104, 56), (90, 56), (88, 52)); G((96, 41), (99, 43), (99, 48), (96, 47))
COVER = d.text()
h = Sketch(108, 60, 52, rock('basalt'), "0-59| 0", COVER, {}, wood=['x_tree_snow', 'x_pine_snow', 'x_pine_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395)
Y, X = np.mgrid[0:60, 0:108]
LIP = ((0, 41), (9, 40), (20, 39), (34, 38), (50, 37), (82, 36), (95, 34))                              # the ridge line itself
edge(h, 8, (0, 23), (12, 22), (24, 21), (34, 20), (46, 21), (63, 20), (88, 18), (99, 15)); edge(h, 7, (0, 24), (11, 24), (25, 22), (34, 21), (45, 22), (64, 21), (89, 19), (100, 17)); edge(h, 6, (0, 27), (10, 25), (26, 24), (35, 22), (44, 23), (65, 22), (90, 21), (101, 18)); edge(h, 5, (0, 28), (9, 27), (27, 25), (36, 23), (43, 24), (66, 23), (91, 22), (102, 21))
for i in range(4): edge(h, 4 - i, *[(x + (i if k > 3 else -i if 0 < k < 3 else 0), y + i) for k, (x, y) in enumerate(LIP)])
def hump(cx, rx, n):
    """one of its back-bones: steep to the south, long to the north"""
    e = [y for x, y in LIP if x <= cx][-1]
    for i in range(n):
        r = rx - i * 1.5; m = ((X - cx) / r) ** 2 + ((Y - (e - .6 - i * .3)) / np.where(Y < e - 1, r * .62, r * .34 + .8)) ** 2 <= 1; h.raise_(5 + i, ND.binary_opening(np.pad(m, 6, mode='edge'), np.ones((3, 3)))[6:-6, 6:-6])
for cx, rx, n in ((3.5, 4, 2), (14, 5, 3), (27, 6.4, 4), (42, 7.4, 4), (56.5, 6, 3), (76, 6.4, 4), (89, 5.4, 3), (102, 4.6, 2)): hump(cx, rx, n)
mass(h, 8, 3, (-4, -4), (30, -4), (26, 3), (14, 6), (6, 12), (-4, 14)); mass(h, 8, 3, (92, -4), (112, -4), (112, 8), (102, 6))
h.ridges = True; h.settle(); h.wild &= np.isin(h.ht, (0, 1, 2, 3, 4, 8, 9, 10, 11)) | (Y < 30); h.wet &= h.ht == 0
h.flight(37, 20, 2, 4, 'basalt'); h.flight(73, 20, 4, 4, 'basalt'); h.flight(65, 37, 4, 4, 'basalt'); h.planks(39, 47, 58, 50, 'pier')
m = mass(h, 0, 3, (85, 40), (94, 40), (94, 44), (85, 44)); h.wild &= ~m; h.settle(); h.put('pf_minemouth', 88, 41); h.raws += [(1, 89, 43, 22778), (2, 89, 43, 0)]
# ---- fire at the gate and at the head and foot of every stair; nowhere else
for x, y in ((71, 9), (78, 9), (72, 19), (77, 19), (72, 25), (77, 25), (36, 19), (39, 19), (39, 25), (64, 36), (69, 36), (64, 42), (69, 42), (86, 45), (92, 45)): h.put('fw_brazier', x, y - 1)
for n, x, y in (('pillar_black', 70, 0), ('pillar_black', 80, 0), ('pf_signpost', 71, 6), ('pf_signpost', 9, 46), ('pf_signpost', 41, 45), ('wr_ban_ash', 73, 5), ('wr_ban_ash', 78, 5)): h.put(n, x, y)
# ---- the roost: the keeper's house, the poles, the saddles, something for them to eat
for n, x, y in (('tn2', 83, 4), ('cv_frame', 80, 12), ('cv_frame', 84, 13), ('cv_frame', 88, 12), ('mn_rail', 91, 9), ('fw_rack', 93, 10), ('fw_wood', 82, 10), ('cv_frame', 64, 11), ('cv_frame', 68, 13), ('pf_sigpole', 67, 8)): h.put(n, x, y)
# ---- the drill ground on the west crest: a flat bit of snow between four pegs, and the old roost
h.tile('fw_peg', (22, 12), (31, 12), (22, 17), (31, 17)); h.tile('fw_tracks1', (25, 16), (27, 16), (29, 16), (26, 13), (28, 13)); h.put('cv_frame', 40, 14); h.put('fw_wood', 41, 17)
# ---- the roost-keeper's camp on the back, out of the wind behind a bone
for n, x, y in (('wr_tent_r', 47, 28), ('sh_campfire', 53, 30), ('fw_rack', 60, 27), ('fw_wood', 57, 27), ('fw_wood', 59, 26), ('wr_supply', 50, 27)): h.put(n, x, y)
# ---- the springs: a warm stone, towels, steam
for n, x, y in (('fw_stone', 49, 44), ('hb_washline', 58, 45), ('hb_barrel2', 57, 45)): h.put(n, x, y)
for x, y in ((45, 42), (55, 44), (43, 44), (44, 51), (48, 52), (52, 51), (57, 52), (54, 53)): h.put('lm_steam0', x, y, 99)
# ---- the mother's cave: ribs either side of it, and the nest
for x, y in ((84, 43), (85, 44), (93, 44), (94, 43)): h.put('pf_whalebone', x, y)
h.tile('cv_nest', (90, 46), (91, 46), (91, 47)); h.tile('wr_bones0', (87, 47))
for n, x, y in (('x_boulder_basalt', 14, 43), ('x_boulder_basalt', 33, 43), ('x_boulder_basalt', 57, 42), ('x_boulder_basalt', 41, 52), ('x_boulder_basalt', 61, 54), ('x_boulder_basalt', 35, 34), ('x_boulder_basalt', 95, 25), ('x_boulder_basalt', 79, 42)): h.put(n, x, y)            # at the foot of it, all of them
for x, y in ((64, 17), (62, 13), (94, 14), (15, 11), (19, 19), (33, 18), (48, 25), (86, 27), (82, 33), (12, 52), (36, 54), (31, 51), (71, 53), (67, 51), (96, 52), (82, 43), (102, 54)): h.tree('x_pine_snow', x, y)
# ---- who's here, youngest first
J_ = 'waiting its turn'
h.life('BAGON', 63, 36, 'stands', face='down', why='next off the edge'); h.life('BAGON', 63, 34, 'stands', face='down', why=J_); h.life('BAGON', 64, 32, 'stands', face='down', why=J_); h.life('BAGON', 62, 42, 'stands', face='up', why='has just been, and is looking at where it went wrong'); h.life('SHELGON', 60, 43, 'sleeps', why='jumped until it couldn\'t get up; it knows something now that they don\'t')
D_ = 'drill, every morning: whatever the big one does, they do'
h.life('HAKAMOO', 27, 13, 'stands', face='down', why='takes the drill')
for x in (25, 27, 29): h.life('JANGMOO', x, 16, 'stands', face='up', why=D_)
h.life('ALTARIA', 82, 16, 'sleeps', why='on the ground under its own pole; the young ones have got it'); h.life('SWABLU', 81, 12, 'flies', [(85, 13), (89, 12), (85, 10)], why='pole to pole'); h.life('SWABLU', 89, 11, 'flies', [(84, 12), (81, 11), (86, 14)], why='pole to pole')
h.life('DRAGONITE', 92, 12, 'stands', face='left', why='being fetched its saddle: it takes the post down to Thornwatch'); h.life('NOIVERN', 66, 13, 'sleeps', why='works nights')
h.life('HAXORUS', 57, 29, 'stands', face='up', why='splits the logs for the roost-fire, with its face'); h.life('AXEW', 60, 29, 'walks', [(63, 29)], why='carries off the small bits')
h.life('GOODRA', 52, 55, 'swims', [(56, 54), (51, 53)], why='only comes out of there to eat'); h.life('DRUDDIGON', 38, 52, 'sleeps', why='flat on the warm ground by the spring; it can\'t move until it\'s warm'); h.life('CUBCHOO', 60, 47, 'bolts', face='up', why='after a towel')
F_ = 'racing the other one, up and down under the long grass with only a fin out'
h.life('FRIGIBAX', 4, 50, 'walks', [(26, 50)], why=F_); h.life('FRIGIBAX', 6, 51, 'walks', [(27, 51)], why=F_); h.life('ARCTIBAX', 24, 44, 'stands', face='down', why='too big for that sort of thing.  Watching, though')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
