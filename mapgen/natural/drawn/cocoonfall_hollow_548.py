"""Cocoonfall Hollow (548), drawn by Aster; the weaver's house by Marl.

WHAT IT IS.  A weavers' hamlet that got wound up in its own silk, and then the silk went to glass.  Everybody's still in.  The only things you can walk on that don't crunch are the threads,
white on the dark ground, strung from three anchors to three bridges like a cat's cradle; and they're the real ones.  Every thread you follow goes where that anchor pulls.  That's what you'd tell a friend.
THE BIG THING.  The ravine.  It hangs across the whole hollow the way a thread hangs over three pegs, and it has the three ledges on the other side to itself.
WHO LIVES HERE.  Nobody that moves much.  Moths in glass, hanging.  A Frosmoth that isn't glass and doesn't know why.  Volbeat and Illumise, still signalling, too far apart to see.  The Matriarch.
SMALL PLACES.  The veil, with the wood still green on the other side of it.  The pond with the boat frozen in.  The washing that was out that day.  The grove of cocoons.
The weaver's house, black boards and a stretched-cane roof: the same hands built Briarwick, and it's the last one the silk has started on, from the window end.  The road south, that isn't one.
1 the hamlet and the ledges; the rock closes round it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
WAIVE = {(0, 0), (0, 1), (0, 2)}                                                                      # weather and set-up: nobody goes there
d = Canvas(38, 34, '#'); R = lambda *p: d.area('.', *p)
# ---- the hamlet
R((5, 13), (7, 10), (31, 10), (33, 12), (35, 16), (34, 22), (35, 27), (34, 32), (21, 32), (20, 34), (16, 34), (15, 31), (13, 31), (8, 32), (6, 28), (5, 21))
# ---- the ravine: it comes in thin at both ends, and between the pegs it runs up as well as down
d.area('~', (-1, 2), (3, 4), (7, 8), (32, 8), (35, 6), (39, 5), (39, 10), (35, 11), (32, 12), (30, 11), (26, 11), (24, 12.5), (22, 12), (21, 11), (17, 11), (15, 13), (13, 12), (12, 11), (8, 11), (3, 8), (-1, 7))
d.area('~', (14.5, 9), (14.5, 4), (16, 2.5), (17, 4), (17, 9)); d.area('~', (22, 9), (22, 3), (23, 2), (24.5, 4), (24.5, 9)); R((8, 5), (14.5, 5), (14.5, 9), (8, 9)); R((17, 5), (22, 5), (22, 9), (17, 9)); R((24.5, 5), (31, 5), (31, 9), (24.5, 9))
# ---- the pond
d.area('%', (6, 27), (9, 26.5), (13, 27), (14, 29), (12, 31), (8, 31), (6, 29))
# ---- the thread.  Anchor one, the left bridge, anchor two, the nest, anchor three, the right bridge, and round by the east back to anchor one: that is what each of them pulls, and it's all one line
T = lambda *p: d.run('_', 2, *p, off='~%')
T((8.5, 22), (8.5, 17), (10, 12)); T((10.5, 12), (13, 16), (15.5, 20), (16.5, 22)); T((17, 21), (18, 17), (19.5, 12)); T((19.5, 12), (21.5, 16), (24, 20), (24.5, 22)); T((25.5, 21), (26.5, 17), (28.5, 12)); T((28.5, 12), (32, 14), (33, 18), (32.5, 22), (29, 25), (18, 25), (11, 25), (8.5, 23), (8.5, 22))
# ---- outside the veil it's still green
d.area('`', (-1, 13), (4, 13), (4, 20), (-1, 20)); d.g[:, 4] = np.where(np.isin(np.arange(34), (15, 16, 17, 18)), '.', '#')
# ---- the grass that crunches
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (13, 11), (17, 11), (17, 15), (15, 18), (14, 15)); G('"', (22, 12), (26, 12), (26, 15), (24, 17), (23, 14)); G('"', (11, 18), (13, 19), (14, 22), (11, 23)); G('"', (19, 18), (21, 18), (22, 22), (19, 23)); G('"', (5, 19), (7, 18), (7, 26), (5, 25)); G('"', (31, 10), (34, 13), (35, 18), (34, 24), (33, 12)); G('"', (14, 27), (18, 27), (16, 31), (13, 31))
COVER = d.text()
KEY = {}
plum = RC.vauto('rejuvenation', 'KristilineDirt', 0)
h = Sketch(38, 34, 52, rock('slate'), "0-33| 0", COVER, KEY, wood=['sp:snowteal'], water=('auto', 'KristilineWatersFrozen', 'rejuvenation'), pond=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='slate', shade='n', hedge='snow', ground=plum, tall=8331)
h.put('pf_g_elder_ice', 13, -7); h.wild[0:5, 13:25] = True; h.cleared[0:5, 13:25] = False; h.noplant[0:5, 13:25] = True
h.put('kf_aframe', 10, -1); h.put('kf_aframe', 26, -1)
h.put('gl_flat1', 20, 25); S0 = K.STAMPS['sh_cot']; K.STAMPS['sh_cot1'] = dict(S0, layers=[[[0 if c in (0, 7) else t for c, t in enumerate(Q)] for Q in L] for L in S0['layers']]); h.house('sh_cot1', 31, 30); h.wild[0:3, 14:16] = h.wild[0:3, 24:26] = h.wild[0:2, 8:10] = h.wild[0:2, 31:33] = True
for n, x, y in (
# ---- the nest: what it's wound round, and the glass either side
                ('cr_orange_e', 17, 4), ('cr_yellow_e', 21, 4), ('cr_pink_t', 15, 4), ('cr_pink_e', 16, 4) if 0 else ('cr_yellow_t', 22, 1) if 0 else ('cr_orange_c', 21, 6), ('cr_yellow_c', 17, 7), ('pf_p_web1', 17, 5), ('pf_p_web1', 20, 5),
# ---- the two cottages on the ledges, wound right over
                ('gw_cocoons', 9, 5), ('cr_clear_c', 8, 7), ('cr_clear_e', 30, 7), ('gw_cocoons', 24, 6),
# ---- the veil
                ('cr_clear_t', 5, 13), ('cr_clear_e', 5, 19), ('pf_wlamp', 6, 13),
# ---- inside the thread: the well, the washing that was out that day, the loom that stood in the sun
                ('hb_washline', 11, 20), ('pf_well', 12, 17), ('pf_p_loom', 20, 19),
# ---- the grove
                ('pf_g_tree2_ice', 28, 16), ('gw_cocoons', 28, 18), ('gw_cocoons', 31, 18), ('gw_cocoons', 28, 20), ('gw_cocoons', 31, 20), ('gw_cocoons', 32, 16), ('gw_cocoons', 27, 19),
# ---- the pond, and the boat
                ('fw_boat', 9, 28), ('fw_reeds0', 13, 26), ('fw_reeds1', 6, 26), ('cr_blue_c', 14, 28),
# ---- the two houses nobody has wound over yet, half done
                ('gw_cocoons', 27, 27), ('hb_barrel2', 26, 29), ('fw_wood', 27, 30),
# ---- the road south
                ('cr_pink_t', 15, 32), ('cr_pink_e', 16, 32), ('cr_pink_t', 19, 32), ('cr_pink_e', 20, 32), ('cr_teal_t', 17, 31) if 0 else ('cr_pink_t', 21, 31) if 0 else ('cr_pink_e', 20, 30) if 0 else ('cr_pink_c', 16, 33), ('cr_pink_c', 20, 33), ('cr_pink_e', 18, 29),
# ---- what has come up out of the ground since
                ('cr_clear_e', 24, 12), ('cr_clear_c', 14, 13), ('cr_clear_c', 25, 14), ('cr_clear_e', 34, 16), ('cr_clear_e', 6, 21), ('cr_clear_c', 6, 24)): h.put(n, x, y)
for n, x, y in (('gw_drape0', 10, 3), ('gw_cocoons', 14, 3), ('gw_drape1', 29, 3), ('gw_cocoons', 26, 4), ('gw_drape1', 20, 28), ('gw_drape0', 24, 28), ('pf_p_web1', 22, 28), ('gw_drape1', 33, 28), ('pf_p_web1', 32, 26)): h.put(n, x, y, 60)      # over the front of the house, not behind it
for i, y in enumerate((14, 15, 16, 17, 18)): h.tile('bl_veil%d' % (i % 2), (4, y)); h.tile('bl_veil%d' % ((i + 1) % 2), (5, y))
for t, *at in (('gd_shard2', (7, 11), (26, 13), (12, 24), (23, 20), (18, 28)), ('gd_sheen0', (9, 29), (12, 28)), ('gd_sheen1', (8, 28), (23, 24)), ('fw_crack0', (7, 29), (19, 15)), ('fw_crack1', (31, 24), (9, 18)), ('wr_frost0', (10, 6), (27, 7), (19, 8)), ('gd_sheen2', (13, 7), (29, 8), (6, 16), (20, 13), (16, 24), (33, 24))): h.tile(t, *at)
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('LEAVANNY', 21, 21, 'stands', (), 'up', "the hamlet's own. She isn't glass. She's standing where she was standing"), ('FIDOUGH', 23, 31, 'stands', (), 'up', 'waits to be let in. It has been a while'),
    ('VOLBEAT', 6, 20, 'stands', (), 'right', "flashes across the hollow every few minutes and waits for an answer"), ('ILLUMISE', 34, 19, 'stands', (), 'left', "answers. There's a grove in the way"),
    ('JOLTIK', 9, 19, 'walks', ((9, 15), (10, 12)), 'up', "runs the thread, because it's the one thing here that still hums"), ('JOLTIK', 23, 19, 'walks', ((21, 15), (20, 12)), 'up', 'runs the next one'), ('JOLTIK', 28, 24, 'walks', ((14, 24),), 'left', 'has the long one'),
    ('FROSMOTH', 26, 16, 'flies', ((30, 15), (33, 19), (30, 23), (26, 20)), 'right', "goes round the grove, looking in. She got out the morning before"), ('SILCOON', 30, 22, 'sleeps', (), 'down', "not glass yet, and nobody has told it"),
    ('SKWOVET', 15, 28, 'stands', (), 'left', "can see the nut. It's under the ice"), ('RELLOR', 12, 25, 'walks', ((19, 25),), 'right', 'has been rolling the same marble along the thread all week, very pleased with how it goes'),
    ('SPINARAK', 6, 17, 'stands', (), 'right', "came in through the veil after the thread and can't get a grip on it")): h.life(who, x, y, does, path, face, why)
# ---- the wood: silver, and the last few trees of the other side of the veil
for t, *at in ((4941, (0, 14), (1, 14), (0, 18)), (4939, (2, 19), (3, 19)), ('gr_tuft0', (2, 14), (1, 18))): h.tile(t, *at)
h.deepwood(*h.woods); h.woods = None
for i, t in enumerate(h.items):
    if t[1] in h.lattice:
        if t[4] < 3 and 9 < t[5] < 23: h.items[i] = (*t[:3], ('sp:silk0', 'sp:silk1')[t[5] // 2 % 2], *t[4:])
        else: h.items[i] = (*t[:3], ('sp:snowteal', 'sp:snowteal', 'x_tree_snow', 'sp:snowteal2', 'sp:snowteal')[(t[4] // 3 * 2 + t[5] // 2) % 5], *t[4:])
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
