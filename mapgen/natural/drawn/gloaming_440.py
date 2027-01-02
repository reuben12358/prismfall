"""Gloaming (440), drawn by Aster."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(84, 68, '#'); R = lambda *p: d.area('.', *p)
# ---- the top: the lacemaker's close, the Tree's court, the way along to the cloister, and the terrace the chapel and the cloister stand on
R((3, 16), (5, 14), (16, 14), (18, 13), (29, 13), (31, 15), (35, 15), (36, 16), (66, 16), (68, 19), (67, 24), (56, 24), (33, 24), (31, 23), (28, 22), (27, 21), (4, 21), (3, 18))
R((37, 10), (40, 8), (50, 8), (53, 9), (54, 4), (68, 4), (68, 16), (37, 16))
# ---- the town
R((-2, 36), (2, 35), (5, 31), (9, 27), (14, 24), (20, 22), (34, 23), (56, 23), (67, 24), (72, 27), (77, 31), (80, 36), (79, 41), (75, 46), (60, 47), (0, 47), (-2, 44))
d.area('#', (-1, 45.6), (9, 45.6), (9, 48.4), (-1, 48.4))
# ---- below the town: the Queen's garden, the forge and the inn, the gate, the pool
R((9, 52), (12, 48), (18, 46), (24, 46), (29, 49), (31, 54), (31, 62), (27, 66), (14, 66), (10, 62)); R((29, 47), (57, 47), (58, 52), (56, 58), (49, 61), (46, 64), (44, 70), (38, 70), (38, 64), (34, 61), (30, 56))
R((54, 48), (78, 47), (80, 54), (80, 62), (76, 66), (60, 66), (48, 64), (46, 62), (50, 57))
# ---- the water comes out from under the town's lowest root, stands, and goes off east
d.area('%', (67, 48), (72, 48), (74, 51), (77, 54), (78, 57), (75, 60), (70, 59), (66, 60), (62, 62), (58, 61), (56, 58), (58, 54), (62, 52), (66, 51)); d.run('%', 3, (76, 57), (80, 57.5), (86, 57))
# ---- the lit way goes round the town in a ring, and it's the only thing in Gloaming that's lit
S = lambda w, *p, ch='_': d.run(ch, w, *p, off='%')
S(4, (-3, 39.5), (6, 39.5), (12, 40), (18, 40), (22, 38), (24, 33), (24, 23)); d.area('_', (17, 38), (21, 35), (26, 37), (27, 41), (30, 42), (30, 44), (17, 44))
d.area('_', (21, 17), (27, 17), (27, 20), (21, 20)); S(3, (26, 17.5), (36, 17.5), (44, 18), (52, 19), (58, 19)); d.area('_', (57, 16), (66, 16), (66.5, 19), (65, 23), (58, 23), (57, 20)); d.area('_', (42, 16), (47, 16), (47, 18), (42, 18))
S(3, (61.5, 23), (61.5, 33), (60, 39), (57, 42.5)); S(3, (60, 42.5), (48, 43), (36, 43), (28, 43))
# ---- and the lanes, that aren't
E2 = lambda w, *p: S(w, *p, ch='=')
E2(2, (13.5, 37), (13.5, 40)); E2(2, (11.5, 14), (12, 17), (17, 18.5), (21, 18.5)); E2(2, (38.5, 36), (38.5, 42)); E2(2, (52.5, 36), (53, 39), (55, 42)); E2(2, (62, 41), (66, 40.5), (69.5, 39), (69.5, 37))
E2(3, (20.5, 44), (20.5, 50), (20.5, 57)); E2(3, (38.5, 44), (38.5, 50), (39.5, 55), (41, 59), (41, 71)); E2(3, (63.5, 45), (63.5, 49)); E2(2, (63.5, 62), (58, 64.5), (50, 64), (43, 62)); E2(2, (22, 50), (27, 53.5), (32, 55), (38, 54))
# ---- long grass where nobody's lit a lamp: violet under the wall and in the corners, rose by the water
G = lambda ch, *p: d.area(ch, *p, on='.')
G('v', (3, 15), (9, 14), (10, 16), (6, 17), (4, 19), (3, 18)); G('v', (36, 20), (44, 20), (50, 21), (56, 21), (56, 23), (39, 23), (36, 22)); G('v', (2, 42), (10, 42), (15, 44), (8, 45), (0, 46)); G('v', (70, 28), (75, 30), (79, 35), (78, 38), (74, 34), (71, 32))
G('v', (40, 27), (43, 28), (42, 31), (40, 33), (37, 28)) if 0 else None; G('v', (56, 27), (59, 27), (59, 33), (57, 37), (56, 32)); G('v', (10, 27), (14, 25), (19, 24), (20, 28), (17, 30), (11, 30)); G('v', (9, 58), (12, 58), (11, 66), (9, 62)); G('v', (31, 58), (35, 61), (37, 66), (33, 66), (30, 62))
G('p', (48, 58), (55, 58), (57, 61), (52, 63.5), (47, 62)); G('p', (66, 62), (74, 61), (79, 60), (80, 64), (74, 66), (66, 65)); G('p', (73, 48), (78, 48), (79, 52), (76, 51)); G('v', (47, 57), (50, 56), (54, 50), (56, 53), (52, 58)) if 0 else None
for x in (12, 13, 14, 15, 17, 18, 22, 23, 25, 26, 27, 28, 29): d.g[56, x] = 'h'
for x in range(33, 39): d.g[64, x] = 'h'
for x in range(43, 49): d.g[64, x] = 'h'
d.area('=', (15, 60), (18, 60), (18, 62), (15, 62))
COVER = d.text(); KEY = dict(v='tg_violet', p='tg_pink')
h = Sketch(84, 68, 53, RED, "0-67| 0", COVER, KEY, wood=['nt_tree_pink'], roads=[('auto', 'Gravel(G)', 'rejuvenation'), ('auto', 'DirtDark', 'rejuvenation')], steps='red', pond=('auto', 'Still water', 'rejuvenation'))
# ---- how high.  Three lines down from the Tree's court to the town, three more down to the low ground; and one more under the chapel and the cloister
edge(h, 3, (0, 43), (8, 44), (58, 45), (75, 43), (78, 40), (81, 37)); edge(h, 2, (0, 44), (8, 45), (25, 46), (31, 45), (58, 46), (76, 44), (79, 41), (82, 38)); edge(h, 1, (0, 45), (8, 46), (24, 48), (32, 46), (58, 47), (77, 45), (80, 42), (83, 39))
edge(h, 6, (0, 20), (28, 21), (31, 22), (38, 23), (67, 21), (69, 18), (70, 15), (73, 11), (76, 8), (81, 4)); edge(h, 5, (0, 21), (14, 22), (20, 21), (28, 22), (31, 23), (38, 24), (50, 25), (56, 24), (68, 22), (70, 19), (72, 16), (75, 12), (79, 8), (83, 5)); edge(h, 4, (0, 22), (12, 24), (19, 22), (28, 23), (31, 24), (38, 25), (50, 26), (56, 25), (69, 23), (71, 21), (74, 17), (77, 13), (81, 9))
h.settle()
mass(h, 6, 1, (36.6, 15.4), (37, 12), (39, 9), (42, 7), (47, 6), (51, 6.5), (53, 4), (56, 2.6), (65, 2.6), (68.4, 5), (68.4, 11), (67.4, 13), (67.4, 15.4))                 # the knoll the chapel and the cloister stand on
# ---- the roots.  Each comes off the wall under the Tree and goes to a house, and the house is what grew at the end of it
ROOTS = (((14, 22), (18, 22), (16, 25), (12, 28), (9, 31), (6, 35), (4, 35), (7, 30), (10, 26)),                     # to the West Gate: the first thing anybody sees of the Tree
         ((32, 24), (33.4, 24), (33.4, 27.6), (34.4, 28), (34.4, 36), (33, 37), (32.6, 32), (32, 28)),                            # to the cottage by the Mart
         ((49, 25), (52, 25), (53, 28), (52, 30), (50, 30), (49, 28)),                                               # to the root-gardener's
         ((64, 24), (68, 24), (70, 27), (69, 30), (67, 30), (66, 27)))                                               # to the last house, where the deserters are
for pts in ROOTS: h.rocky |= mass(h, 3, 1, *pts)
for pts in (((25, 46), (29, 46), (31, 50), (31, 54), (29, 54), (28, 50)), ((54, 46), (58, 46), (58, 50), (56, 52), (55, 49))): h.rocky |= mass(h, 0, 1, *pts)
h.flight(21, 20, 6, 3, 'red'); h.flight(60, 23, 3, 3, 'red'); h.flight(43, 15, 3, 1, 'red'); h.flight(60, 15, 3, 1, 'red')
h.flight(19, 44, 3, 3, 'red'); h.flight(37, 45, 3, 3, 'red'); h.flight(62, 45, 3, 3, 'red')
h.planks(62, 50, 64, 62, 'pier')
# ---- the Tree, and what stands behind it; then the houses that grew, and the three that were built
h.noplant[0:13, 0:54] = True                 # nothing but the Tree grows up here
for n, x, y in (('pf_g_tree4p', -1, 1), ('pf_g_tree2', 5, -2), ('pf_g_tree4p', 8, -1), ('pf_g_tree2', 2, 6), ('pf_g_tree4p', 14, -3), ('pf_g_tree2', 15, 3), ('pf_g_tree4p', 20, -2), ('pf_g_tree4p', 26, -3), ('pf_g_tree4p', 29, 2), ('pf_g_tree2', 33, 5),
                ('pf_g_tree2', 34, -2), ('pf_g_tree4p', 38, -1), ('pf_g_tree2', 44, -3), ('pf_g_tree4p', 47, 0)): h.put(n, x, y)
h.house('pf_g_elder', 23, 16); h.house('pf_g_tree4', 11, 13); h.house('pf_g_tree4', 38, 35); h.house('pf_g_tree4', 52, 35); h.house('pf_g_tree6', 69, 36)
h.house('sh_help', 13, 36); h.house('gl_mart', 27, 35); h.put('sh_inn', 44, 47); h.knock = [(46, 56)]
h.keep(440); h.house('ap_nightrose', 61, 14)                                     # the cloister: the one rose-coloured house in a violet wood, and its garden goes all the way round
# ---- where the light falls: along the lit way, and a pool of it wherever somebody keeps a lamp
lit = Canvas(84, 68, '#'); B = lambda *p: lit.area('.', *p)
lit.run('.', 8, (-3, 39.5), (6, 39.5), (12, 40), (18, 40), (22, 38), (24, 33), (24, 15)); B((9, 37), (12, 34), (21, 32), (29, 35), (32, 40), (32, 45), (16, 45)); lit.run('.', 7, (24, 18), (36, 17.5), (44, 18), (52, 19), (60, 19)); B((55, 14), (67, 14), (68, 19), (66, 24), (56, 24)); B((39, 10), (43, 8), (48, 8), (52, 10), (51, 15), (47, 17), (42, 17), (39, 15))
lit.run('.', 7, (61.5, 23), (61.5, 33), (60, 39), (57, 42.5)); lit.run('.', 6, (60, 42.5), (48, 43), (36, 43), (28, 43)); B((41, 31), (48, 30), (50, 34), (47, 37), (42, 36)); B((64, 39), (71, 38), (74, 41), (72, 45), (65, 45)); B((4, 15), (12, 13), (17, 15), (16, 19), (6, 20))
B((17, 52), (23, 51), (25, 55), (23, 58), (18, 58), (16, 55)); B((39, 50), (45, 49), (48, 56), (45, 59), (40, 58)); B((38, 60), (44, 60), (46, 64), (43, 67), (38, 67)); B((35, 54), (39, 54), (40, 58), (36, 59))
def under(L):
    m = h.two((lit.g == '#') & ~h.cl & ~h.rocky); s2 = shapes(m)
    for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_g%02d' % s2[y, x])
h.under = under
for n, x, y in (
# ---- the signs
                ('pf_signpost', 38, 10), ('pf_signpost', 54, 13), ('pf_signpost', 28, 15), ('pf_signpost', 16, 53),
# ---- the Quiet Way: seven dusk-chapels, from the gate to the cloister, each with its own light
                ('pf_shrine', 5, 34), ('pf_shrine', 17, 33), ('pf_shrine', 27, 26), ('pf_shrine', 14, 15), ('pf_shrine', 33, 13), ('pf_shrine', 44, 8), ('pf_shrine', 64, 19),
# ---- lamps: the gate, the keeper's, the foot and the head of the Root Stair, the chapel step, the cloister's steps and stair, the market, the two bolted doors
                ('gl_lamp', 3, 36), ('gl_lamp', 19, 35), ('gl_lamp', 20, 24), ('gl_lamp', 27, 18), ('gl_lamp', 20, 17), ('gl_lamp', 42, 13), ('gl_lamp', 46, 13), ('gl_lamp', 58, 16), ('gl_lamp', 64, 16), ('gl_lamp', 59, 26), ('gl_lamp', 63, 26),
                ('gl_lamp', 31, 39), ('gl_lamp', 41, 39), ('gl_lamp', 49, 39), ('gl_lamp', 56, 39), ('gl_lamp', 50, 35), ('gl_lamp', 71, 36), ('gl_lamp', 38, 62), ('gl_lamp', 22, 54), ('gl_lamp', 18, 54),
# ---- under the Tree: the bench, and the chimes by the door nobody's opened
                ('pf_logbench', 30, 20), ('pf_bellpost', 9, 12), ('pf_bellpost', 41, 34),
# ---- the chapel: the bells the Hymn is sung to, and somewhere to sit and not sing it
                ('vb_rack', 47, 8), ('pf_stonebench', 40, 11), ('pf_stonebench', 40, 13),
# ---- the bakery booth; the market, four stalls with their backs to the town
                ('pf_stall1', 44, 32), ('gl_tables', 47, 30), ('pf_stall0', 27, 39), ('pf_stall4', 33, 39), ('pf_stall2', 45, 39), ('pf_stall3', 51, 39),
# ---- the deserters: one fire, a blue tent and a red one, and the rack where nobody has to look at it
                ('sh_campfire', 66, 42), ('wr_tent_b', 73, 36), ('wr_tent_r', 74, 40), ('wr_rack', 77, 38),
# ---- the forge and its well; the inn's tables; the fruit cart
                ('sh_small', 33, 50), ('pf_well', 35, 56), ('fw_brazier', 37, 54), ('gl_tables', 42, 49), ('pf_wagon', 22, 49),
# ---- forty years of roses.  The oldest is the one she's looking at; the bare bed is this year's
                ('nt_azalea2', 20, 58), ('nt_azalea0', 12, 58), ('nt_azalea1', 14, 59), ('nt_azalea0', 24, 58), ('nt_azalea1', 26, 59), ('nt_azalea0', 24, 62), ('nt_azalea1', 27, 62), ('nt_azalea1', 13, 63), ('nt_azalea0', 16, 64), ('nt_azalea1', 19, 64), ('nt_azalea0', 22, 64),
                ('nt_sapling', 16, 60), ('pf_stonebench', 23, 61),
# ---- and the cloister's own roses, either side of the door
                ('nt_azalea2', 55, 11), ('nt_azalea1', 56, 13), ('nt_azalea0', 57, 9), ('nt_azalea1', 66, 9), ('nt_azalea0', 66, 12), ('pf_stonebench', 65, 14)): h.put(n, x, y)
for t, *at in (('gr_clover0', (29, 19), (31, 19), (32, 20), (28, 20), (33, 19)), ('gr_clover1', (30, 19), (32, 19), (29, 20), (34, 20), (28, 18))): h.tile(t, *at)
for n, x, y in (('nt_blossom', 55, 8), ('nt_blossom', 57, 29), ('nt_tree_purp', 75, 31), ('nt_blossom', 51, 59), ('nt_tree_purp', 9, 50), ('nt_tree_pink', 76, 49)): h.tree(n, x, y)
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('NOCTOWL', 34, 14, 'flies', ((48, 21), (62, 30), (52, 41), (30, 41), (22, 30), (24, 19)), 'right', 'goes round the lit way once an hour, to see that it is still there'),
    ('HOOTHOOT', 17, 15, 'stands', (), 'down', "keeps the hour at the Tree's foot. It is always the same hour, and it has never once been wrong"),
    ('VENOMOTH', 30, 14, 'bolts', (), 'left', "the one Tamsin has been waiting for since Tuesday. It only comes out when nobody's sorry, and somebody always is"),
    ('ARIADOS', 6, 18, 'stands', (), 'right', 'does the fine work. The lacemaker does the selling'),
    ('MORELULL', 40, 21, 'stands', (), 'down', 'a light in the long grass that is not a lamp'), ('MORELULL', 46, 22, 'sleeps', (), 'down', 'another'), ('MORELULL', 52, 22, 'stands', (), 'left', 'and a third. People count the chapels by them and get ten'),
    ('CHIMECHO', 49, 10, 'stands', (), 'down', 'hangs with the bells, and is the one that is in tune'),
    ('SNUBBULL', 57, 20, 'sleeps', (), 'right', "the Cloister's doorkeeper. Takes it very seriously between naps"),
    ('AUDINO', 11, 38, 'stands', (), 'left', 'listens to the road from the Center step. Knows who is limping before they are in sight'),
    ('SAWSBUCK', 14, 27, 'grazes', (), 'left', 'comes in from the Gloamwood at dusk, which it always is'), ('DEERLING', 17, 28, 'grazes', (), 'right', 'hers'), ('DEERLING', 12, 29, 'grazes', (), 'left', 'also hers, and further off than it should be'),
    ('SHIINOTIC', 9, 42, 'stands', (), 'right', "waits in the dark with its lights on, just off the road. It is what the Lantern Keeper's warning is about"),
    ('TEDDIURSA', 26, 41, 'stands', (), 'right', "has been told the honey's weight is truthful, and would like to check"), ('DUSTOX', 36, 40, 'stands', (), 'down', 'for sale, and has views on the price'),
    ('IMPIDIMP', 37, 41, 'stands', (), 'left', 'is listening for somebody to buy something without asking what it costs'),
    ('KLEFKI', 41, 37, 'stands', (), 'up', 'has every key in Gloaming except this one'),
    ('SWIRLIX', 43, 36, 'stands', (), 'up', 'Juno used twice the clover honey. Somebody approves'), ('SLURPUFF', 49, 35, 'sleeps', (), 'left', 'the taster. Asleep since the third cake'),
    ('FLYGON', 72, 44, 'sleeps', (), 'left', "would not fly at children. Hasn't been asked to fly at anything since, and sleeps like it"), ('MAMOSWINE', 72, 39, 'stands', (), 'left', 'carried the blue tent the length of Velmora, and is too warm'),
    ('MUNCHLAX', 41, 50, 'stands', (), 'right', 'has been looking at an empty trencher since before the bread ran out'), ('PONYTA', 48, 59, 'stands', (), 'left', "a traveller's. Tied to nothing; it is only being polite"),
    ('ROLYCOLY', 38, 55, 'stands', (), 'left', "feeds the smith's fire, a little of itself at a time"),
    ('TSAREENA', 25, 55, 'stands', (), 'down', 'on duty with the escort. Has been told the Queen is resting, and does not believe it either'),
    ('ROSELIA', 14, 61, 'walks', ((18, 62), (22, 62)), 'right', 'dead-heads along the beds. The Queen does the pruning herself'), ('ROSERADE', 22, 59, 'stands', (), 'left', 'was planted the first year, with the first rose'),
    ('BUDEW', 17, 62, 'stands', (), 'right', "this year's. Just in"), ('CUTIEFLY', 25, 60, 'flies', ((27, 61), (24, 63)), 'left', 'from one rose to the next'), ('CUTIEFLY', 13, 60, 'flies', ((15, 63), (12, 62)), 'right', 'and the other way'),
    ('COMBEE', 26, 57, 'flies', ((27, 50), (29, 44)), 'up', 'carries it up from the roses to the honey stall'), ('COMBEE', 28, 46, 'flies', ((27, 52), (25, 58)), 'down', 'and comes back down for more'),
    ('FINNEON', 66, 56, 'swims', ((70, 56), (73, 54), (68, 53)), 'right', 'a light under the water, going round'), ('FINNEON', 69, 57, 'swims', ((73, 58), (67, 55)), 'left', 'another, going round the other way'),
    ('AZUMARILL', 71, 50, 'swims', ((70, 53), (74, 56)), 'down', 'the only one in town who swims out to the lights'),
    ('CLEFAIRY', 69, 63, 'stands', (), 'right', 'dancing, as far from the lamps as it can get'), ('CLEFAIRY', 70, 62, 'stands', (), 'down', 'dancing'), ('CLEFAIRY', 70, 64, 'stands', (), 'up', 'dancing, and the one who keeps count')): h.life(who, x, y, does, path, face, why)
# ---- the wood: rose where the town's light gets to it, then violet, then the blue of the Gloamwood
leaf = Canvas(84, 68, 'v'); leaf.area('r', (-2, 30), (4, 28), (10, 22), (14, 14), (56, 14), (56, 6), (68, 5), (72, 12), (72, 24), (80, 28), (82, 40), (76, 46), (80, 52), (81, 60), (72, 68), (46, 68), (36, 66), (32, 68), (12, 68), (6, 60), (8, 48), (-2, 46))
leaf.area('b', (72, -2), (86, -2), (86, 24), (80, 16), (74, 6)); leaf.area('b', (-2, 56), (3, 58), (6, 66), (34, 66), (34, 70), (-2, 70)); leaf.area('b', (46, 66), (72, 66), (80, 62), (86, 48), (86, 70), (46, 70))
SORTS = dict(r=['nt_tree_pink', 'nt_tree_pink', 'nt_blossom', 'nt_tree_pink', 'nt_tree_purp'], v=['nt_tree_purp', 'nt_tree_purp', 'nt_tree_pink', 'nt_tree_purp', 'nt_tree_purp'], b=['nt_tree_blue', 'nt_tree_purp', 'nt_tree_blue', 'nt_tree_blue', 'nt_tree_purp'])
h.deepwood(*h.woods); h.woods = None
for i, t in enumerate(h.items):
    if t[1] in h.lattice: k = SORTS[leaf.g[min(max(t[5] + 1, 0), 67), min(max(t[4] + 1, 0), 83)]]; h.items[i] = (*t[:3], k[(t[4] // 3 * 2 + t[5] // 2) % 5], *t[4:])
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
