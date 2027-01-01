"""Brassfall (590).

ONE SENTENCE   It's a company town at the bottom of one enormous frozen waterfall, and there's a pipe: you can tell what the company cares about by where the pipe goes.
THE BIG THING  The fall.  Nine rows of it, standing in a notch in the rock with the whole town sat round in front like people at a theatre, on three steps, with its backs to the wall: the Union and
               the lift on the top one, the road and the Center in the middle, the store and the cottages at the bottom.  One street goes straight up through all three.
WHO            Ice-cutters, paid by the block and in scrip.  What they work with, what they keep warm with, and what hangs about the store.
SMALL PLACES   1. the cut: blocks sawn out of the beck and stacked, on a day's strike  2. the pipe, from the Union boiler, behind the Center, over the beck, past the lift and down to the store,
               with the only green in town growing along it and somebody asleep on every joint  3. the cottages, that it doesn't go to, with woodpiles up to the sills  4. the store's back yard
0 the cottages and the store, 2 the road, 5 the Union and the lift, and up."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(40, 36, '#'); R = lambda *p: d.area('.', *p); I = lambda *p: d.area('~', *p); G = lambda *p: d.area('"', *p, on='.')
# ---- the top step, either side of the notch
R((4, 5), (20, 5), (20, 13), (4, 13), (3, 9)); R((28, 5), (38, 5), (39, 8), (38, 13), (28, 13))
# ---- the middle one: the road through, and the foot of the fall
R((-1, 15), (4, 15), (6, 14), (34, 14), (38, 15), (41, 16), (41, 22), (20, 24), (19, 26), (2, 26), (-1, 23)); R((21, 7), (28, 7), (28, 16), (21, 16))
# ---- the bottom one
R((2, 27), (19, 26), (27, 24), (38, 22), (39, 27), (37, 31), (30, 32), (25, 33), (16, 34), (2, 34))
# ---- the beck
I((22, 8), (27, 8), (27, 15), (28, 16), (28, 19), (26, 23), (21, 23), (20, 18), (22, 15)); I((21, 25), (26, 25), (26, 29), (24, 32), (23, 37), (18, 37), (19, 32), (20, 29)); d.g[21:23, 26:28] = '.'
# ---- the road, that has to go round the front of the Center; the street; and the two ways down
d.run('_', 3, (-3, 19), (3, 19), (6, 22), (10, 23), (16, 23), off='~'); d.run('_', 3, (17, 15), (17, 24), off='~'); d.run('_', 3, (19, 19), (42, 19), off='~'); d.run('_', 3, (10, 11), (17, 11), off='~'); d.run('_', 3, (32, 15), (32, 18), off='~')
d.run('_', 3, (17, 27), (10, 28), (9, 30), (9, 33), (4, 33), off='~'); d.run('_', 3, (9, 33), (14, 33), off='~'); d.run('_', 2, (37, 23), (37, 28), (33, 29), (27, 29), off='~')
# ---- grass: there isn't much room for it.  Behind the Union, at the edge of the wood by the store, and in the corner by the west road
G((0, 15), (5, 15), (4, 17), (2, 18), (0, 17)); G((33, 30), (37, 27), (38, 24), (39, 28), (37, 32), (31, 33)); G((15, 5), (19, 5), (19, 9), (17, 8), (15, 7)); G((0, 22), (3, 22), (5, 25), (0, 25))
COVER = d.text(); KEY = {}
h = Sketch(40, 36, 52, rock('ice'), "0-35| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
h.ridges = True
# ---- the wall at the back, five lines of it and more over the top of the picture; it comes round at each end to hold the town in
edge(h, 10, (0, 5), (1, 3), (2, 0), (13, -1), (39, 1)); edge(h, 9, (0, 6), (2, 4), (3, 1), (14, -1), (24, 0), (38, 2)); edge(h, 8, (0, 7), (3, 5), (4, 2), (15, 0), (21, 1), (24, 2), (37, 3))
edge(h, 7, (0, 8), (3, 6), (5, 3), (38, 5)); edge(h, 6, (0, 10), (3, 8), (4, 7), (6, 4), (38, 6), (39, 8))
# ---- the notch the fall stands in
edge(h, 5, (0, 12), (20, 5), (29, 12)); edge(h, 4, (0, 13), (21, 6), (28, 13)); edge(h, 3, (0, 14), (22, 7), (27, 14))
# ---- and the step down to the cottages
edge(h, 2, (0, 40), (1, 25), (19, 23), (27, 21), (39, 40)); edge(h, 1, (0, 40), (2, 26), (20, 24), (28, 22), (38, 40))
h.settle(); h.wet[:8] = False; h.wet[23:25] = False
h.flight(16, 12, 3, 3, 'ice'); h.flight(31, 12, 3, 3, 'ice'); h.flight(16, 25, 3, 2, 'ice'); h.flight(36, 21, 2, 2, 'ice')
def put(z, x, y, t): h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the fall: it comes in over the top of the picture, five wide, and nobody has ever seen where from
for y, r in ((0, 1), (1, 2), (2, 0), (3, 1), (4, 0), (5, 2), (6, 0), (7, 1), (8, 3)):
    for x, c in ((22, 0), (23, 1), (24, 2), (25, 1), (26, 3)): put(0, x, y, h.water if y == 8 else 10395); put(1, x, y, 19294 + 4 * r + c); put(2, x, y, 0)
h.put('fw_fall', 21, 22); h.put('fw_fall', 22, 22)                                                   # and what's left of it, over the second step
# ---- the Ice Elevator goes up the wall beside it: stone, and two brass tracks
for y in range(0, 7):
    for x in (30, 33): put(0, x, y, 10395); put(1, x, y, 'qy_f1m%d' % ((x // 3 + y) % 2)); put(2, x, y, 0)
    for x in (31, 32): put(0, x, y, 10395); put(1, x, y, 'lm_strip_v'); put(2, x, y, 505)
h.clear(30, 0, 33, 6); h.put('lm_lift', 31, 7); P(('pf_signpost', 30, 9))
def deck(t, cells):
    h.singles = [s for s in h.singles if (s[1], s[2]) not in set(cells)]
    for x, y in cells: h.raws += [(1, x, y, K.P1(t)), (2, x, y, 0)] + ([(0, x, y, h.water)] if d.g[y, x] == '~' else []); h.clear(x, y, x, y)
for x in range(19, 29): deck('fw_bridge_n%d' % (x % 2), [(x, 18)]); deck('fw_bridge_m%d' % (x % 3 == 0), [(x, 19)]); deck('fw_bridge_s%d' % (x % 2), [(x, 20)])
deck('bw_h', [(x, y) for x in range(19, 27) for y in (28, 29)])
# ---- the cut: a square taken out of the ice, the blocks beside it, the sledge
LEAD, DEEP = RC.vauto('rejuvenation', 'KristilineWatersFrozen', 0), RC.vauto('reborn', 'Still water snow', 0)
m = h.box(23, 10, 25, 12); s = shapes(m)
for y, x in np.argwhere(m): put(0, x, y, h.water if s[y, x] else DEEP); put(1, x, y, LEAD + int(s[y, x]) if s[y, x] else 0); put(2, x, y, 0)
P(('cr_clear_t', 22, 12), ('cr_clear_t', 23, 12), ('cr_clear_t', 22, 13), ('cr_clear_t', 24, 12), ('fw_sled', 23, 14))
# ---- the houses.  Every one has its back to a step
h.house('wb_long', 10, 10); h.house('wb_hut', 36, 10); h.house('wb_pc', 11, 21); h.house('wb_short', 32, 27); h.house('wb_hut', 5, 31); h.house('wb_hut', 13, 32)
# ---- the pipe.  Out of the rock under the boiler; one way to the Center, the other past the lift and down to the store.  Not to the cottages
P(('lm_gen', 17, 9)); h.tile('cv_sluice', (19, 15), (6, 15), (36, 15), (35, 26))
for x in [*range(7, 19), *range(20, 36)]: put(2, x, 15, 'lm_cable_h')
for y in [*range(16, 27)]: put(2, 36, y, 'lm_cable_v')
for y in (21, 22): put(1, 36, y, 'st_ice0')
h.tile('gr_tuft0', (8, 14), (13, 15), (20, 14), (30, 16), (35, 17), (37, 16), (35, 24)); h.tile('gr_tuft1', (9, 15), (18, 16), (29, 14), (34, 14), (37, 24)); h.tile('gr_tuft2', (7, 14), (14, 14), (37, 17), (35, 25))
# ---- things, and why
P(('pf_signpost', 16, 9), ('fw_ban_i', 5, 9), ('fw_ban_i', 15, 9), ('pf_signpost', 4, 21), ('pf_pcsign', 6, 20), ('pf_signpost', 28, 27), ('hb_barrel2', 28, 24), ('hb_boxes', 28, 22),
  ('pf_wlamp', 20, 15), ('fw_brazier', 10, 28),
  ('fw_wood', 2, 30), ('fw_wood', 2, 31), ('fw_wood', 2, 29), ('fw_smoke_w', 6, 25), ('fw_smoke_w', 14, 26), ('hb_washline', 2, 27), ('fw_wood', 16, 32), ('fw_wood', 16, 31))
# ---- who lives here
L = h.life
L('BEARTIC', 25, 13, 'stands', face='up', why="does the cutting, with its hands. Nobody has managed to explain to it about the strike"); L('CUBCHOO', 22, 16, 'stands', face='up', why='has been told it can carry the next one, and is looking at the size of them')
L('ROLYCOLY', 18, 11, 'stands', face='up', why='stands in front of the Union boiler and is allowed to warm its lamp at it'); L('MAGNETON', 34, 5, 'flies', [(32, 2), (30, 5), (32, 6)], face='left', why="round and round the lift's tracks, which have stopped, and it wants to know why")
L('MEOWTH', 10, 15, 'sleeps', face='left', why='on the pipe'); L('TORKOAL', 35, 16, 'sleeps', face='down', why='under the valve, which drips, and every drip is warm')
L('GUMSHOOS', 33, 28, 'stands', face='down', why="the company's: counts people into the store and counts them out again"); L('RATTATA_1', 27, 25, 'bolts', face='right', why="has found the one side of the store that isn't watched")
L('SLUGMA', 8, 30, 'sleeps', face='left', why="against the cottage wall. They don't get the pipe, so they got him"); L('SNORUNT', 12, 33, 'stands', face='down', why='one side of the door: a house that Snorunt come to does well, so nobody has sent them off'); L('SNORUNT', 14, 33, 'stands', face='down', why='the other side of it')
# ---- along the edge the trees are the next map's: its kinds, in its rows, so that it's one wood
def edge_wood(*strips):
    """(squares, trees, pitch, lean, at) for each edge; everything else keeps this map's own wood"""
    names, pitch, lean, at = h.woods; free = ~np.any([m for m, *_ in strips], axis=0); h.deepwood(names, pitch, lean, at, where=h.wild & free)
    for m, v in h.others: h.deepwood(v, pitch, lean, at, m & ~h.cleared & free); h.wild |= m & ~h.cleared
    for m, *w in strips: h.deepwood(*w, where=h.wild & m)
    h.woods = None
X = np.ones((36, 1), int) * np.arange(40); edge_wood((X < 4, ['x_pine_snow', 'x_pine_snow', 'x_tree_snow'], (3, 2), (0, 1), (1, 0)))        # the Haul's trees along the edge
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
