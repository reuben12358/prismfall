"""The Shatterglass Causeway (971).

One sentence: the longest splinter of whatever broke the Shardfall Isles came down here and stuck in the sea on its edge, and the road goes along the top of it.
The big thing: the splinter.  It's pale, it's four times as high as a house, and nowhere is it wider than a room.  It snapped when it landed: one half fell back to the west, one leans away east, and the road climbs up through the break.
There's a different sea on each side of it.  The west one has been trying to knock it down ever since.  The east one has never noticed.
Heights: 0 the beach in the break, 2 the eastern blade, 3 the top and the western one, 4 the causeway north."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 76, 48
d = Canvas(W, H, '~'); A = d.area; P = lambda *p: Canvas(W, H, '.').area('#', *p)
A('%', (39, -1), (77, -1), (77, 49), (39, 49))
# ---- the beach in the break
A('s', (32, 33), (46, 34), (50, 38), (46, 42), (48, 49), (30, 49), (32, 43), (28, 40), (29, 36))
# ---- the glass, a line at a time.  Three blades and the piece they came off
LINES = {1: (((28, 14), (22, 19), (9, 28), (2, 35), (2, 40), (14, 39), (24, 33), (33, 27), (37, 20), (36, 14)), ((34, 13), (45, 13), (51, 17), (51, 23), (47, 28), (46, 35), (33, 35), (33, 20)), ((44, 23), (52, 25), (62, 27), (74, 30), (75, 33), (68, 37), (56, 36), (44, 35)), ((28, -1), (50, -1), (50, 5), (45, 7), (45, 16), (32, 16), (30, 8)),
             ((5, 16), (13, 8), (16, 9), (15, 12), (8, 19), (5, 19)), ((18, 5), (22, 1), (25, 2), (24, 5), (20, 8), (17, 8)), ((57, 12), (67, 8), (70, 10), (69, 13), (60, 17), (57, 16)), ((13, 45), (20, 41), (23, 42), (21, 46), (14, 49)), ((58, 43), (64, 42), (66, 44), (62, 47), (58, 46))),                                   # and four that broke off it
         2: (((29, 15), (22, 20), (10, 28), (3, 35), (3, 39), (13, 38), (23, 32), (33, 26), (37, 21), (36, 15)), ((34, 14), (44, 14), (50, 18), (50, 23), (47, 27), (45, 34), (34, 34), (34, 20)), ((44, 24), (52, 26), (62, 28), (73, 31), (74, 32), (67, 36), (57, 35), (44, 34)), ((29, -1), (49, -1), (49, 5), (44, 7), (44, 16), (33, 16), (31, 8)), ((6, 16), (13, 9), (15, 9), (15, 11), (8, 18), (6, 18)), ((58, 12), (67, 9), (69, 10), (68, 12), (60, 15), (58, 15))),
         3: (((30, 16), (23, 20), (12, 28), (6, 33), (5, 37), (12, 37), (22, 31), (32, 25), (37, 22), (36, 16)), ((34, 15), (43, 15), (49, 19), (49, 24), (43, 25), (43, 33), (35, 33), (35, 20)), ((30, -1), (48, -1), (48, 5), (43, 7), (43, 16), (34, 16), (32, 8))),
         4: (((31, -1), (47, -1), (47, 4), (42, 7), (41, 16), (36, 16), (34, 13), (33, 6)),)}
for p in LINES[1]: A('.', *p)
A('s', (30, 18), (36, 17), (42, 17), (47, 20), (47, 23), (41, 24), (41, 31), (37, 31), (36, 24), (31, 23), (22, 29), (12, 35), (7, 36), (8, 33), (20, 24), (25, 21), (28, 19), on='.'); A('s', (46, 27), (54, 29), (64, 30), (70, 32), (66, 34), (56, 32), (46, 32), on='.'); A('s', (35, -1), (43, -1), (43, 3), (39, 8), (39, 14), (37, 14), (36, 7), on='.')
for x, y, k in ((32, 27, '.'), (50, 24, '.'), (48, 35, '.'), (49, 36, 's'), (46, 42, 's'), (29, 0, '~'), (74, 31, '%'), (74, 32, '%')): d.g[y, x] = k
COVER = d.text()
h = Sketch(W, H, 65, rock('ice'), "0-47| 0", COVER, dict(), water=('auto', 'Ocean', 'rejuvenation'), pond=('auto', 'Salt Lake', 'pf'), steps='ice', sand='Sand shore_2')
sq = np.ones((3, 3)); below = np.ones((H, W), bool)
for n in (1, 2, 3, 4):
    m = np.zeros((H, W), bool)
    for p in LINES[n]: m |= P(*p)
    below = m = ND.binary_opening(m & below, sq); h.ht[m] = n
h.settle(); at = h.roles(); line = np.zeros((H, W), bool)
for x, y in at: line[y, x] = True
land = h.ht > 0; gone = (h.c == '.') & ~land & ~P((28, 25), (51, 23), (51, 49), (28, 49)); h.c[gone] = np.where(np.arange(W)[None, :].repeat(H, 0)[gone] >= 39, '%', '~'); h.green |= h.c == '%'; h.wet = np.isin(h.c, list('~%')) & ~line & ~land; h.green &= h.wet; h.rocky |= land
h.sand = (h.c == 's') & ~line; h.sand |= (h.c == '.') & ~land
sea = RC.vauto('rejuvenation', 'Ocean', 0); still = RC.vauto('pf', 'Salt Lake', 0); dry = RC.vauto('rejuvenation', 'Sand shore_2', 0); OUT = dict(n=(0, -1), s=(0, 1), w=(-1, 0), e=(1, 0), nw=(-1, -1), ne=(1, -1), sw=(-1, 1), se=(1, 1), inw=(-1, -1), ine=(1, -1), isw=(-1, 1), ise=(1, 1))
for (x, y), k in at.items():
    a, b = min(max(x + OUT[k][0], 0), W - 1), min(max(y + OUT[k][1], 0), H - 1)
    if h.ht[y, x] == 1 and (h.wet | h.sand)[b, a] and k not in ('n', 'ine', 'inw'): h.raws.append((0, x, y, (still if h.c[b, a] == '%' else sea) if h.wet[b, a] else dry))
for (x, y), k in at.items():
    if h.ht[y, x] == 1 and k in ('n', 'ine', 'inw'): h.raws.append((0, x, y, h.F['rock']['c']))
h.sand[27, 32] = h.sand[24, 50] = False; h.raws += [(1, 32, 27, sea), (1, 50, 24, still)]
h.flight(37, 32, 4, 3, 'ice'); h.flight(45, 24, 2, 1, 'ice'); h.flight(37, 15, 2, 1, 'ice')
# ---- the western sea: black further out, and white where it meets the glass
h.dyes = {'b': h.wet & P((-2, -2), (26, -2), (21, 9), (24, 13), (16, 20), (5, 27), (-2, 33)) | h.wet & P((-2, 42), (9, 43), (25, 37), (28, 41), (28, 50), (-2, 50))}
for i, (x, y) in enumerate(((7, 28), (8, 27), (16, 20), (24, 14), (25, 14), (29, 11), (1, 36), (1, 38), (8, 41), (16, 39), (17, 39), (26, 33), (10, 18), (23, 8), (24, 43))): h.tile('cs_wrock%d' % (i % 3), (x, y))
# ---- what stands on the glass, and leans the way it was hit
for n, x, y in (('bs_arch', 35, 9),                                   # the north arch
                ('pf_wlamp', 46, 19), ('cr_teal_c', 45, 21), ('cr_teal_c', 47, 21), ('gd_spire', 47, 18),                                   # the lantern on the crest
                ('gd_shard0', 32, 21), ('gd_shard1', 29, 22), ('gd_shard1', 34, 17), ('gd_shard0', 25, 26), ('gd_shard1', 20, 29), ('gd_shard0', 41, 26), ('gd_shard1', 41, 30), ('gd_shard1', 36, 29), ('gd_spire', 34, 24), ('gd_shard0', 41, 7), ('gd_shard1', 34, 4), ('nt_log', 35, 3), ('cv_drift', 39, 5), ('gd_spire', 50, 28), ('gd_shard1', 57, 29), ('gd_shard0', 61, 32), ('gd_shard0', 71, 32),
                ('hb_post1', 9, 32), ('hb_post2', 11, 30), ('wr_tent_b', 15, 28),                                   # the falconer's pitch
                ('pf_stonebench', 66, 31), ('wr_tripod', 68, 31),                                   # the seat over the quiet side
                ('pf_signpost', 34, 42), ('hb_shed', 44, 36), ('hb_boat2', 31, 45), ('hb_tables', 40, 38), ('hb_boxes', 47, 38)): h.put(n, x, y)
for n, x, y in (('cr_red_c', 44, 41), ('cr_red_c', 45, 41), ('cr_red_c', 46, 41), ('cr_orange_c', 44, 42), ('cr_orange_c', 45, 42), ('cr_yellow_c', 44, 43), ('cr_green_c', 44, 44), ('cr_green_c', 45, 44), ('cr_green_c', 46, 44), ('cr_teal_c', 44, 45), ('cr_teal_c', 45, 45),
                ('gd_shard2', 33, 38), ('gd_shard2', 30, 38), ('gd_shard2', 31, 41), ('gd_shard2', 36, 36), ('gd_shard2', 43, 37), ('gd_shard2', 28, 21), ('gd_shard2', 39, 20), ('gd_shard2', 45, 26), ('gd_shard2', 63, 30), ('gd_shard2', 38, 4), ('gd_shard2', 13, 31)): h.tile(n, (x, y))
# ---- who lives here
L = h.life
L('BARRASKEWDA', 12, 20, 'swims', [(24, 11)], why='racing the swell'); L('BARRASKEWDA', 10, 22, 'swims', [(22, 13)], why='a length behind'); L('BARRASKEWDA', 9, 24, 'swims', [(20, 15)], why='wants a rematch'); L('GYARADOS', 24, 38, 'swims', [(26, 42)], why='has been trying to knock it down since it landed')
L('BRAVIARY', 6, 27, 'flies', [(16, 18), (27, 10)], why='the falconer has it out along the windward side'); L('RUFFLET', 10, 34, face='up', why='watching how it is done'); L('RUFFLET', 11, 35, face='up', why='has been told it can go next')
L('HOPPIP', 17, 26, 'flies', [(33, 21), (57, 28)], why='gets blown over the top every afternoon'); L('SKIPLOOM', 21, 23, 'flies', [(37, 18), (61, 26)], why='so does this'); L('JUMPLUFF', 25, 20, 'flies', [(42, 15), (66, 24)], why='this one does it on purpose')
L('MIENFOO', 26, 24, face='down', why='practises standing on the edge'); L('CHIMECHO', 41, 18, face='down', why='hangs about the arch for the wind'); L('EMOLGA', 42, 21, 'flies', [(48, 37), (46, 40)], why='jumps off the crest and walks back up')
L('SABLEYE', 43, 46, face='right', why='it is why there are no blue ones'); L('MIMEJR', 43, 35, face='up', why='has met somebody in the glass'); L('AZURILL', 32, 40, 'grazes', why='on the beach with the pickers')
L('SWANNA', 62, 21, 'swims', [(54, 22)], why='on the quiet side'); L('DUCKLETT', 64, 21, 'swims', [(56, 22)], why='first'); L('DUCKLETT', 66, 21, 'swims', [(58, 22)], why='second'); L('DUCKLETT', 69, 20, 'swims', [(61, 21)], why='third, and looking at something')
L('MILOTIC', 71, 40, 'swims', [(68, 39)], why='comes where the water is flat enough to see itself'); L('LUVDISC', 54, 41, 'swims', [(57, 40)], why='with the other one'); L('LUVDISC', 55, 42, 'swims', [(58, 41)], why='with the other one')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
