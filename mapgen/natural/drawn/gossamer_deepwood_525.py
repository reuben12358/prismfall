"""Gossamer Deepwood (525), drawn by Aster.

WHAT IT IS.  The oldest part of the wood, where it's never quite day.  There's one tree in the middle so big that the only way on is all the way round it; and from the far side a wedge of
glass is coming in through the pines, one tree at a time, pointing straight at it.  That's what you'd tell a friend: you can stand by the Moth Tree and count how many are left before it.
THE BIG THING.  The Moth Tree.  The weavers' track gives out on this side of it.  You go round by the west, past the brook and the girl who's lost, under it by the dew pond, up past the
rangers' fire, and you're back where you started with the glass in front of you.
WHO LIVES HERE.  Moths, in the tree, thousands of years of them.  What eats moths.  What only comes out where it's dark enough to glow.  Two rangers who say they're not worried.
SMALL PLACES.  The weavers' camp above the fall, left the day the silk began to ring.  The ring of caps with the dancers asleep in it.  The dew pond at the roots.  The rangers' fire, with its back to
the glass, which is not how you'd sit if you weren't worried.  The first glass tree, and the Deerling that has come to look at it.
4 the upper wood, 1 the wood, 0 the fern bank and the brook's pool."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(44, 40, '#'); R = lambda *p: d.area('.', *p)
# ---- above the fall: the glove over the water, the weavers' camp, the ring of caps
R((2, 3), (5, 3), (5, 5), (6.5, 5), (6.5, 8), (3, 8), (1, 6)); R((8.5, 5), (11, 5), (13, 5), (14, 3), (18, 3), (19, 5), (17, 8), (18, 9), (18, 12), (14, 12), (13, 11), (8.5, 11))
# ---- the way in, and the way round
R((-1, 16.5), (4, 15), (6, 15), (12, 15.5), (14, 14.5), (19, 15), (22, 16), (31, 17), (35, 17), (37, 18.5), (40, 18.5), (40, 21), (37, 22), (35, 23), (35, 26), (37, 28), (41, 30), (42, 34), (40, 36), (35, 35), (31, 35.5), (29, 38), (22, 38), (18, 34), (16, 30), (14, 28), (13, 25), (15, 22), (13, 20.5), (-1, 20.5))
d.area('#', (20, 21), (31, 21), (31, 32), (30, 33), (21, 33), (19, 27))
# ---- the silk hollow: before it, in it, behind it
R((22, 9), (23, 5.5), (26, 3), (30, 2.5), (30, 6), (29, 10), (33, 11), (32, 13), (22, 13))
R((30, 7), (37, 7), (37, 10), (30, 10)); R((31, 2), (36, 1.5), (40, 3), (41, 6), (31, 6))
# ---- the fern bank
R((3, 20), (6, 20), (6, 27), (7, 31), (4, 32), (1, 30), (2, 26))
# ---- the brook, the pool it makes, the dew pond
d.run('~', 3, (7.5, -2), (7.5, 26)); d.area('~', (6, 25), (9, 25), (10, 28), (14, 30), (15, 33), (12, 36), (8, 37), (5, 35), (5, 32), (7, 30)); d.area('%', (24, 34), (28, 34), (29, 35), (29, 37), (27, 38), (24, 38), (23, 37), (23, 35), (24, 35))
# ---- long grass where the light gets to it, and ferns where it doesn't
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (9, 5), (13, 5), (13, 8), (9, 8)); G('"', (22, 9), (25, 6), (27, 4), (27, 8), (24, 13), (22, 13)); G('"', (32, 2), (37, 2), (36, 4), (33, 4)); G('"', (33, 7), (37, 7), (37, 10), (35, 10)); G('"', (1, 21), (6, 21), (6, 24), (3, 27), (2, 25))
G('"', (13, 22), (15, 22), (14, 27), (17, 33), (15, 30), (13, 27)); G('"', (28, 35), (33, 34), (36, 36), (30, 38), (27, 38)); G('"', (32, 21), (34, 21), (35, 25), (33, 27)); G('"', (36, 27), (41, 30), (42, 33), (39, 32), (36, 30)); G('"', (17, 19), (22, 20), (20, 24), (18, 24)); G('"', (0, 15), (6, 15), (6, 17), (0, 17)); G('"', (26, 16), (35, 17), (33, 18.5), (26, 18))
# ---- the weavers' track, and what's left of it on the far side of the brook
d.run('_', 3, (-3, 18.5), (11, 18.5), off='~'); d.run('_', 2, (10, 18), (16, 17), (20, 18.5), off='~'); d.run('_', 3, (16.5, 18), (16.5, 9), off='~'); d.run('_', 2, (23, 18), (26, 19), off='~')
# ---- how high
hi = Canvas(44, 40, '1'); V = lambda n, *p: hi.area(n, *p)
V('2', (-2, -2), (46, -2), (46, 13), (41, 15), (37, 17), (31, 16.5), (27, 17), (25, 15.5), (21, 15.5), (19, 14), (11, 14), (9, 14), (4, 14), (-2, 15.5)); V('3', (-2, -2), (46, -2), (46, 10), (41, 12), (37, 14), (33, 14.5), (28, 15), (21, 14.5), (19, 13), (11, 13), (-2, 13)); V('4', (-2, -2), (46, -2), (46, 8), (41, 10.5), (37, 12), (33, 13.5), (21, 13.5), (18, 12), (-2, 12))
V('0', (-2, 26), (3, 25), (10, 25), (12, 27), (16, 30), (17, 34), (14, 38), (11, 42), (-2, 42))
d.g[17:24, 41:44] = '#'; d.g[20, 40:44] = '.'; d.g[21:23, 36:39] = '.'; d.g[11, 32] = '.'                                                              # one square wide at the crystal silk, and nothing round it
for x, y in ((29, 7), (29, 8), (30, 10), (25, 7), (33, 9)): d.g[y, x] = '#'                                      # shut ground under the first curtain, two cocoons and the posts, as it always was: the silk isn't all that holds you
COVER = d.text()
KEY = {}
h = Sketch(44, 40, 53, rock('slate'), "0-39| 1", COVER, KEY, wood=['nt_pine_b'], pitch=(2, 2), lean=(0, 1), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate', pond=('auto', 'Still water', 'rejuvenation'))
h.ht = hi.g.astype(int); h.settle()
h.flight(15, 11, 3, 3, 'slate'); h.flight(24, 13, 2, 3, 'slate'); h.flight(3, 24, 2, 1, 'slate')
h.planks(6, 17, 9, 19, 'pier')
# ---- the light.  The floor of the wood is everywhere; grass only shows where a beam comes down, and I put every one of them there
lit = Canvas(44, 40, '#'); B = lambda *p: lit.area('.', *p)                 # they all fall the same way, from the top left
B((-2, 14), (3, 15.5), (8, 21), (2, 21), (-2, 18)); B((1, 2), (4, 2.5), (6, 7), (3, 8)); B((13, 2), (17, 2.5), (20, 8), (15, 8)); B((9, 5), (12, 5), (14, 9), (10, 9)); B((24, 3), (27, 3), (30, 9), (26, 9)); B((32, 1), (37, 1.5), (41, 6), (35, 6)); B((31, 7), (34, 7), (37, 10), (33, 10))
B((22, 15), (26, 15.5), (29, 20), (25, 20)); B((13, 22), (16, 22), (20, 29), (16, 29)); B((1, 25), (4, 25), (7, 31), (3, 32)); B((20, 32), (28, 33), (33, 39), (23, 39)); B((33, 27), (38, 27.5), (43, 35), (36, 35))
# ---- and the glass, how far it's got: it comes in off the east side in a wedge, and the point of it is on the road
gl = Canvas(44, 40, '.'); gl.area('g', (46, 9), (42, 12), (39, 16), (36, 17.5), (33, 19.5), (36, 21), (38, 23), (41, 26), (46, 30)); gl.area('g', (29, 18), (31, 17.5), (32, 19), (30, 20))
def under(L):
    m = h.two(lit.g == '#'); s2 = shapes(m)
    for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_g%02d' % s2[y, x])
    m = h.two(gl.g == 'g'); s2 = shapes(m)
    for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_s%02d' % s2[y, x])
h.under = under
bushes = h.brush; ICE = dict(zip((4852, 4853, 4854), [K.P1(t) if isinstance(t, str) else t for t in themes.TINT['hedge_glass']]))
def brush(L, ts):
    bushes(L, ts)
    for y, x in np.argwhere(gl.g == 'g'):
        for z in (1, 2): L[z, y, x] = ICE.get(int(L[z, y, x]), L[z, y, x])
h.brush = brush
h.put('pf_g_elder', 20, 21); h.wild[21:29, 20:32] = True; h.cleared[21:29, 20:32] = False; h.noplant[21:33, 20:32] = True; h.tree('nt_pine_b', 30, 19)                # you go round it, not under it
for n, x, y in (('pf_signpost', 2, 15),
# ---- the weavers' camp, as they left it: the racks still strung, the spool they were winding, and what has moved in since
                ('gw_rack', 9, 7), ('gw_rack', 12, 6), ('gw_spool', 10, 9), ('pf_p_web', 11, 7), ('pf_p_web1', 9, 9), ('hb_keg', 9, 9) if 0 else ('gw_cocoons', 18, 6),
# ---- the fall: the smooth stones
                ('x_boulder_slate', 9, 15), ('nt_reed1', 9, 22), ('nt_reed1', 5, 21), ('x_boulder_slate', 5, 27),
# ---- the Moth Tree: nests in the forks, dyed silk round the trunk
                ('gw_cocoons', 29, 19), ('gw_cocoons', 24, 23), ('gw_cocoons', 27, 22), ('gw_cocoons', 21, 27), 
# ---- the brook's pool, and an old tree that has come down into it
                ('nt_stump_big', 2, 31), ('nt_birch_h', 4, 34), ('nt_log', 7, 34), ('nt_reed1', 13, 29), ('nt_reed1', 14, 33), ('nt_lily', 10, 31), ('nt_lily', 7, 32), ('nt_lily', 12, 34),
# ---- the dew pond
                ('nt_reed1', 28, 33), ('nt_reed1', 23, 36), ('x_boulder_slate', 21, 36),
# ---- the rangers: the tent, the log on its bench, the fire, and which way they sit
                ('wr_tent_b', 37, 27), ('sh_campfire', 34, 31), ('pf_logbench', 31, 33), ('hb_barrel2', 36, 27), ('fw_wood', 35, 34), ('nt_stump_big', 40, 29),
# ---- the edge of the glass
                ('cr_teal_e', 34, 17), ('gd_shard2', 36, 20), ('gd_shard0', 38, 17), ('cr_teal_t', 39, 21), ('cr_teal_c', 35, 21), ('gd_spire', 40, 17), ('x_dead_ash', 29, 16) if 0 else ('cr_teal_c', 30, 18)): h.put(n, x, y)
for x in (6, 7, 8): h.tile('pf_stepstone%d' % (x % 2), (x, 6))
h.tile('pf_stepstone0', (10, 16)); h.tile('pf_stepstone1', (10, 15))
for t, *at in (('cv_fung0', (14, 4), (15, 3), (16, 3), (17, 4), (17, 6), (15, 7), (14, 6), (19, 30), (20, 32), (21, 33), (32, 29), (33, 31), (24, 10), (23, 11), (28, 3), (6, 30), (4, 29), (4, 22), (35, 9), (36, 8), (17, 21), (13, 23), (30, 36)), ('cv_shelf', (24, 31), (27, 31), (22, 32), (29, 30), (15, 11) if 0 else (28, 32)), ('nt_fern0', (3, 28), (5, 30), (3, 30), (5, 23), (18, 23), (33, 24), (20, 35), (31, 35), (27, 12), (12, 5), (32, 3), (39, 4), (36, 29)), ('nt_fern1', (4, 30), (2, 27), (22, 12), (18, 20)), ('gd_sheen0', (37, 19), (39, 19)), ('gd_sheen1', (35, 20), (38, 20)), ('gd_spill0', (36, 22), (38, 22), (37, 21)), ('gd_spill1', (37, 22), (36, 21), (38, 21), (39, 20))): h.tile(t, *at)
for x, y in ((15, 4), (34, 30), (25, 34), (3, 5), (16, 25), (33, 3)): h.put('pf_glow', x, y)
for x, y, c in ((24, 29, 'r0'), (25, 29, 'y0'), (26, 29, 'b0'), (27, 29, 'r1')): h.raws.append((2, x, y, K.P1('dl_cloth_' + c)))      # the dyed silk, round the bark: rose, saffron, woad
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('DUSTOX', 21, 20, 'flies', ((18, 25), (19, 32), (26, 34), (33, 31), (34, 23), (28, 19)), 'left', 'goes round the Moth Tree all night, and it is always night'), ('DUSTOX', 23, 19, 'flies', ((18, 24), (19, 31), (25, 34), (33, 32), (34, 24), (29, 19)), 'left', 'goes after the first one'), ('MOTHIM', 32, 27, 'flies', ((33, 32), (28, 34), (20, 33), (18, 26), (22, 20)), 'down', 'goes round the other way'),
    ('VENOMOTH', 19, 22, 'sleeps', (), 'right', 'so old that the silk has grown over one wing'), ('NOCTOWL', 33, 25, 'stands', (), 'left', 'sits across from the tree the way you would sit across from a bakery'),
    ('SHIINOTIC', 18, 5, 'sleeps', (), 'left', 'leads the dance. Only after dark, and it has stopped being able to tell'), ('MORELULL', 13, 4, 'sleeps', (), 'right', 'danced itself out'), ('MORELULL', 17, 7, 'sleeps', (), 'up', 'the same'), ('JOLTIK', 16, 5, 'sleeps', (), 'down', 'asleep in the exact middle of the ring'),
    ('ARIADOS', 14, 9, 'stands', (), 'up', "has been using the weavers' racks since they went. She thinks they were badly strung"),
    ('PARAS', 5, 22, 'grazes', (), 'left', 'out for the damp'), ('PARAS', 5, 26, 'grazes', (), 'right', 'out for the damp as well'), ('RELLOR', 2, 29, 'walks', ((4, 29), (4, 31)), 'right', 'has been pushing the same ball round the fern bank since spring'),
    ('LEDYBA', 18, 31, 'stands', (), 'up', 'waits for the big one to land'), ('LEDYBA', 17, 28, 'stands', (), 'right', 'waits with it'),
    ('SURSKIT', 9, 30, 'swims', ((13, 31), (11, 34), (9, 33)), 'down', 'the only thing on the pool that moves'),
    ('PHANTUMP', 30, 34, 'bolts', (), 'left', "follows whoever goes round, three trees behind"),
    ('DEERLING', 33, 20, 'stands', (), 'right', 'has come to look at the first glass tree. It grew up under that tree'), ('DEERLING', 32, 21, 'bolts', (), 'right', 'came with it, and would like to go now'),
    ('HERDIER', 33, 29, 'stands', (), 'right', "the rangers' dog, and the only one at the fire who is facing the glass"),
    ('PINSIR', 39, 33, 'stands', (), 'left', "took a tent pole. Isn't giving it back")): h.life(who, x, y, does, path, face, why)
SORTS = {'#': ['nt_pine_b', 'nt_pine_b', 'nt_dpine_sh', 'nt_pine_b', 'x_pine_night'], 'n': ['x_pine_night', 'nt_pine_b', 'x_pine_night', 'nt_dpine_sh', 'x_pine_night'], 'g': ['x_pine_glass', 'x_pine_glass', 'x_pine_glass', 'nt_pine_b', 'x_pine_glass']}
leaf = Canvas(44, 40, '#'); leaf.area('n', (17, -2), (30, -2), (26, 6), (22, 14), (17, 10)); leaf.area('n', (-2, 28), (6, 34), (20, 36), (34, 37), (46, 34), (46, 42), (-2, 42)); leaf.area('n', (-2, -2), (14, -2), (8, 4), (-2, 12)); leaf.area('g', (46, 10), (41, 12), (38, 15), (34, 18), (35, 23), (41, 27), (46, 31))
h.deepwood(*h.woods); h.woods = None
for i, t in enumerate(h.items):
    if t[1] in h.lattice: k = SORTS[leaf.g[min(max(t[5] + 1, 0), 39), min(max(t[4] + 1, 0), 43)]]; h.items[i] = (*t[:3], k[(t[4] // 2 * 2 + t[5] // 2) % 5], *t[4:])
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
