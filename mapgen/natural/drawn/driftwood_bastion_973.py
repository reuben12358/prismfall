"""The Driftwood Bastion (973).

One sentence: one enormous tree came ashore here, and a capital city moved into it.
The big thing: the tree, lying where it stopped.  Its roots are in the west, and you come in from the Atoll underneath them.  Its trunk is the city wall and the high street.  One limb still points north and that's the way to the Observatory; the rest of its crown is out in the sea in the east, and it's in leaf.
Everything else washed up against it afterwards: the sand, the soil, the logs, the people.
What it's built of: the tree.  They cut their boards out of the limb that broke, so the two best houses are the colour of the trunk they stand under; the people who came later made do with bark, dark boards and thatch.  Nobody has ever
carried a stone here but the one the anchor stands on.
What nobody else has: the Prism Pavilion, on top of the trunk, on legs, because a tree isn't flat.
Heights: 0 the lower town, in its lee; 4 the top of the trunk; 2 the limbs."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 72, 56
d = Canvas(W, H, '~'); A = d.area; P = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- what washed up in its lee
A('s', (-1, 30), (10, 28), (56, 22), (62, 26), (67, 33), (68, 42), (64, 49), (58, 50), (59, 57), (48, 57), (49, 50), (41, 48), (27, 49), (25, 57), (13, 57), (13, 51), (4, 49), (-1, 46))
A('.', (4, 31), (12, 27), (20, 24), (56, 22), (63, 27), (65, 33), (65, 42), (61, 47), (52, 47), (41, 45), (27, 46), (16, 48), (6, 46), (3, 42), (4, 38), on='s')
# ---- the tree, a line at a time: roots, trunk, and what's left of its limbs
TREE = {1: (((3, 16), (11, 11), (23, 9), (40, 8), (57, 8), (66, 11), (66, 21), (58, 26), (40, 26), (20, 26), (14, 29), (6, 30), (3, 26)), ((29, -1), (43, -1), (43, 12), (29, 12)),
            ((6, 19), (-1, 12), (-1, 7), (4, 7), (12, 13)), ((6, 28), (-1, 24), (-1, 19), (6, 20)), ((13, 29), (8, 34), (2, 34), (1, 31), (7, 26)),                                   # three roots
            ((54, 14), (58, 6), (66, -1), (73, -1), (73, 4), (66, 10), (64, 16)), ((62, 13), (73, 13), (73, 20), (62, 21)), ((54, 20), (63, 18), (69, 25), (72, 31), (68, 34), (63, 30), (58, 25))),                                   # three limbs
        2: (((4, 17), (12, 12), (23, 10), (40, 9), (57, 9), (65, 12), (65, 20), (58, 25), (40, 25), (20, 25), (14, 28), (7, 29), (4, 26)), ((30, -1), (42, -1), (42, 12), (30, 12)),
            ((7, 19), (0, 11), (0, 8), (4, 8), (11, 13)), ((6, 27), (-1, 23), (-1, 20), (6, 21)), ((12, 29), (7, 33), (3, 33), (2, 31), (7, 27)),
            ((55, 14), (59, 7), (66, 0), (73, 0), (73, 3), (66, 9), (63, 16)), ((62, 14), (73, 14), (73, 19), (62, 20)), ((55, 20), (62, 19), (68, 25), (71, 31), (68, 33), (64, 30), (58, 24))),
        3: (((5, 18), (12, 13), (24, 11), (40, 10), (56, 10), (64, 13), (64, 20), (57, 24), (40, 24), (20, 24), (14, 27), (7, 28), (5, 25)), ((31, -1), (41, -1), (41, 13), (31, 13))),
        4: (((7, 18), (13, 14), (24, 12), (40, 11), (56, 11), (62, 13), (62, 19), (57, 23), (40, 23), (20, 23), (14, 26), (9, 26), (7, 25)), ((32, -1), (40, -1), (40, 14), (32, 14)))}
for p in TREE[1]: A('.', *p)
# ---- the streets
d.run('_', 3, (-1, 37), (7, 37), (11, 34), (22, 32), (31, 34), on='s.'); d.run('_', 3, (18.5, 57), (18.5, 47), (21, 44), (30, 41), on='s.'); d.run('_', 3, (53.5, 57), (53.5, 47), (51, 41), (44, 38), on='s.'); d.run('_', 3, (43, 36), (51, 38), (59, 38), on='s.'); d.run('_', 3, (36, 25), (36, 32), on='s.'); d.run('_', 2, (14, 45), (19, 46), on='s.')
A('_', (30, 30), (42, 30), (45, 35), (43, 41), (37, 43), (30, 42), (28, 36), on='s.')
for x, y, k in ((2, 19, '~'), (66, 21, '~'), (2, 29, '~')): d.g[y, x] = k
COVER = d.text()
h = Sketch(W, H, 55, rock('brown'), "0-55| 0", COVER, dict(), water=('auto', 'Ocean', 'rejuvenation'), steps='brown', sand='Sand shore_2', roads=(('auto', 'DirtDark', 'rejuvenation'),))
sq = np.ones((3, 3)); below = np.ones((H, W), bool)
for n in (1, 2, 3, 4):
    m = np.zeros((H, W), bool)
    for p in TREE[n]: m |= P(*p)
    below = m = ND.binary_opening(np.pad(m & below, 2, mode='edge'), sq)[2:-2, 2:-2]; h.ht[m] = n
h.settle(); at = h.roles(); line = np.zeros((H, W), bool)
for x, y in at: line[y, x] = True
land = h.ht > 0; h.rocky |= land
gone = (h.c == '.') & ~land & ~P((9, 27), (57, 22), (61, 27), (65, 33), (65, 42), (61, 47), (52, 47), (41, 45), (27, 46), (16, 48), (6, 46), (3, 42), (4, 35), (8, 32)); h.sand |= gone & P((-1, 28), (12, 26), (12, 36), (-1, 36)); h.wet |= gone & ~h.sand; h.c[gone & h.wet] = '~'
# ---- moss, and what's grown in it
moss = P((8, 17), (13, 16), (17, 18), (13, 22), (9, 23)) | P((30, 14), (33, 13), (34, 16), (32, 19), (30, 18)) | P((39, 12), (45, 12), (43, 15), (39, 17)) | P((53, 12), (62, 13), (61, 18), (56, 18), (52, 16)) | P((57, 19), (61, 18), (59, 21), (55, 22))
h.rocky &= ~(moss & (h.ht == 4) & ~line); h.wet = (h.c == '~') & ~line & ~land; h.sand &= ~h.wet
sea = RC.vauto('rejuvenation', 'Ocean', 0); dry = RC.vauto('rejuvenation', 'Sand shore_2', 0); OUT = dict(n=(0, -1), s=(0, 1), w=(-1, 0), e=(1, 0), nw=(-1, -1), ne=(1, -1), sw=(-1, 1), se=(1, 1), inw=(-1, -1), ine=(1, -1), isw=(-1, 1), ise=(1, 1))
for (x, y), k in at.items():
    if h.ht[y, x] != 1: continue
    a, b = min(max(x + OUT[k][0], 0), W - 1), min(max(y + OUT[k][1], 0), H - 1)
    if k in ('n', 'ine', 'inw'): h.raws.append((0, x, y, h.F['rock']['c']))
    elif (h.wet | h.sand)[b, a]: h.raws.append((0, x, y, sea if h.wet[b, a] else dry))
h.flight(34, 22, 4, 4, 'brown')
h.clear(30, 28, 44, 42)
def footing(x0, y0, x1, y1): h.raws.extend([(z, x, y, t) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z, t in ((0, sea if h.wet[y, x] else h.F['rock']['c']), (1, 0), (2, 0))])                                   # level bark under a house that stands across a line of it
footing(18, 5, 28, 15); footing(41, 8, 47, 13)
# ---- the high street, along the top of the trunk
for n, x, y in (('sh_big', 18, 5), ('pf_signpost', 29, 19), ('pf_planter1', 30, 17), ('pf_planter2', 18, 18),                                   # the Prism Pavilion
                ('pf_logbench', 43, 15), ('pf_logbench', 48, 15), ('hb_lamp2', 42, 15), ('hb_lamp2', 51, 15), ('sh_cot', 40, 7), ('hg56', 9, 12), ('pf_well', 16, 14), ('hb_washline', 13, 17),                                   # the Director's court
                ('pf_g_tree6', 54, 5),                                   # the one shoot that came up again
                ('pf_wlamp', 33, 2), ('pf_wlamp', 38, 2), ('pf_wlamp', 33, 19), ('pf_wlamp', 38, 19),
                # the lower town
                ('gl_martblue', 54, 32), ('mm18', 23, 25), ('mm20', 41, 25), ('gl_flat1', 47, 28), ('gl_cot', 43, 37), ('sh_small', 25, 40), ('hg59', 60, 34),
                ('pf_anchor', 35, 30), ('pf_stall3', 31, 36), ('pf_stall1', 40, 36), ('pf_signpost', 31, 44), ('pf_minemouth', 30, 24),
                ('hb_crane', 38, 43), ('pf_beacon', 15, 49), ('pf_beacon', 21, 49), ('pf_beacon', 50, 49), ('pf_beacon', 56, 49), ('cv_drift', 9, 48), ('nt_log', 65, 45), ('hb_boat1', 28, 50), ('hb_boat3', 45, 51), ('x_boulder_basalt', 0, 33), ('x_boulder_basalt', 0, 40)): h.put(n, x, y)
h.house('ap_pcred', 14, 42); h.doorways += [(26, 13), (43, 13), (11, 16), (56, 35), (27, 32), (43, 32), (50, 32), (46, 44), (63, 38)]; h.planks(35, 46, 36, 53, 'pier'); h.planks(17, 18, 33, 20, 'pier'); h.planks(34, 0, 37, 21, 'pier'); h.planks(38, 18, 42, 20, 'pier'); h.planks(43, 17, 51, 20, 'pier')
# ---- the crown, out in the sea, in leaf
h.trees('tr_oak2', (62, 9), (68, 3), (65, 14), (71, 14), (69, 17), (60, 21), (66, 26)); h.trees('nt_teal_b', (65, 6), (71, 0), (66, 9), (68, 14), (66, 18), (63, 24), (68, 29), (64, 28))
# ---- what grows on a fallen trunk grows in a line
h.trees('tr_pine', (48, 10), (50, 10), (52, 11), (14, 13), (30, 12), (8, 15)); h.trees('nt_teal_b', (30, 15),)
h.trees('tr_oak2', (59, 30), (3, 41), (8, 44), (63, 45), (50, 45)); h.trees('nt_teal_b', (23, 34), (8, 34))
# ---- the harbour's full of logs
for x, y in ((27, 52), (29, 53), (31, 51), (32, 54), (26, 54), (38, 52), (40, 53), (42, 54), (39, 54), (41, 51), (43, 52), (30, 55), (45, 54), (37, 51), (2, 50), (5, 52), (8, 54), (10, 52), (3, 54), (62, 52), (65, 50), (67, 53), (63, 54), (69, 47), (70, 42), (17, 3), (21, 5), (24, 2), (12, 6), (47, 3), (51, 5), (45, 6), (54, 2), (1, 15)): h.put('nt_log', x, y)
# ---- the palisade
for y, x0, x1 in ((46, 5, 10), (47, 11, 15), (46, 23, 33), (46, 41, 42), (46, 57, 61)): h.tile('wr_pal_h', *[(x, y) for x in range(x0, x1 + 1)])
# ---- the grain of it, and who's cut a window
h.raws += [(1, 2, 19, sea), (1, 66, 21, sea)] + [(2, x, y, K.P1('cv_window')) for x, y in ((24, 23), (26, 24), (41, 24), (43, 23), (47, 24), (49, 23), (52, 24), (18, 24))]
# ---- the wood yard, the kitchen gardens, and round the doors
for n, x, y in (('nt_log', 19, 36), ('nt_log', 21, 36), ('nt_log', 20, 37), ('nt_log', 22, 37), ('pf_sledge', 24, 38), ('hb_plank', 18, 39), ('nt_stump', 26, 36),
                ('pf_planter0', 50, 33), ('pf_planter3', 28, 34), ('hb_washline', 18, 28), ('hb_barrel2', 21, 30), ('hb_cask', 21, 28), ('pf_hayrick', 14, 30), ('hb_dyeline', 54, 28), ('hb_barrel2', 53, 30), ('hb_barrels', 47, 31), ('hb_boxes2', 58, 36), ('nt_bush1', 12, 43), ('nt_bush1', 17, 42), ('pf_logbench', 33, 35), ('pf_logbench', 38, 35),
                ('cv_fung0', 12, 21), ('cv_fung1', 10, 23), ('cv_fung0', 13, 27), ('cv_fung1', 17, 26), ('cv_fung0', 54, 25), ('nt_fern0', 9, 21), ('nt_fern1', 14, 19), ('nt_fern0', 57, 17), ('nt_fern1', 60, 16), ('nt_fern0', 40, 15), ('nt_fern0', 31, 27), ('nt_fern1', 24, 27)): h.put(n, x, y) if K.STAMPS[n]['w'] * K.STAMPS[n]['h'] > 1 else h.tile(n, (x, y))
h.tile('tg_lime', *[(x, 42) for x in range(56, 62)], *[(x, 44) for x in range(56, 62)]); h.tile('tg_gold', *[(x, 43) for x in range(57, 61)])
for i, (x, y) in enumerate(((49, 34), (50, 34), (51, 34), (52, 34), (11, 44), (12, 44), (10, 44), (16, 44), (61, 42 - 1), (62, 41), (63, 41), (41, 33), (42, 34), (24, 35), (25, 35), (33, 28), (39, 28), (33, 29), (39, 29))): h.tile((5638, 5650, 5646)[i % 3], (x, y))
for n, x, y in (('cs_shell0', 14, 53), ('cs_wrack0', 23, 52), ('cs_wrack2', 13, 50), ('cs_shell1', 24, 49), ('cs_wrack1', 49, 53), ('cs_shell0', 57, 53), ('cs_wrack3', 58, 49), ('cs_shell1', 2, 44), ('cs_wrack0', 5, 48), ('cs_wrack2', 30, 47), ('cs_shell0', 46, 48), ('cs_wrack1', 66, 40), ('cs_shell1', 66, 34)): h.tile(n, (x, y))
# ---- who moved in
L = h.life
L('TREVENANT', 4, 31, face='down', why='does not approve'); L('PHANTUMP', 1, 28, 'flies', [(8, 32), (3, 35)], why='in and out of the roots'); L('TORTERRA', 26, 39, 'sleeps', why='thinks it has found a relative')
L('PIKIPEK', 53, 26, face='up', why='trying the bark'); L('PIKIPEK', 56, 26, face='up', why='trying it further along'); L('SHROOMISH', 12, 19, 'grazes', why='came up after the rain'); L('SHROOMISH', 10, 20, 'grazes', why='and so did this'); L('PARASECT', 13, 22, 'grazes', why='tends the shelf fungus')
L('PINSIR', 58, 19, face='left', why='has found where the sap still runs'); L('KRICKETUNE', 45, 15, face='down', why='plays at the matches'); L('SUDOWOODO', 32, 17, face='down', why='stands with the saplings and hopes'); L('ORANGURU', 48, 16, face='down', why='keeps the score')
L('GOGOAT', 18, 35, 'walks', [(26, 35)], why='hauls for the wood yard'); L('GOLDUCK', 33, 52, 'swims', [(34, 54)], why='log-rolling, and winning'); L('POLITOED', 33, 50, 'swims', [(31, 49)], why='log-rolling, and fell off')
L('LUDICOLO', 33, 39, 'grazes', why='there was music once'); L('PURRLOIN', 43, 35, face='left', why='waits for the stallkeeper to look round'); L('SNORLAX', 40, 40, 'sleeps', why='was here before the square'); L('LILLIPUP', 30, 35, face='down', why='waits outside the inn')
L('INDEEDEE', 16, 43, face='left', why='holds the door for people'); L('KECLEON', 53, 36, face='down', why='runs the other shop'); L('AIPOM', 33, 7, face='right', why='up and down the limb all day'); L('AIPOM', 38, 9, face='left', why='and so is this')
L('LEAVANNY', 56, 15, face='down', why='mends the leaves that get torn'); L('HOOTHOOT', 57, 14, 'sleeps', why='sleeps under the one shoot'); L('GREEDENT', 53, 16, 'grazes', why='gathers what falls'); L('PACHIRISU', 40, 28, face='down', why='has the window over the chandler'); L('TANGELA', 58, 45, 'grazes', why='in the kitchen gardens')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
