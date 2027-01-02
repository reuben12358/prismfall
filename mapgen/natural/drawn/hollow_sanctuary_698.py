"""The Hollow Sanctuary (698), drawn by Aster.

WHAT IT IS.  A chapel under a tree, with forty people living in it.  You're so far down between the roots that all you see of the tree is its foot, up on the bank above the north wall, and that's as wide as a house.  The aisle is made of rugs, a different one from every family, because nobody had one that was long enough.  That's what you'd tell a friend.
THE BIG THING.  The hall.  The roots come down on both sides like the fingers of two hands, and between every two fingers somebody has hung a cloth and put up a bed.
WHO LIVES HERE.  Whoever Nadir and Ironreach had no room for, and their Pokemon.  They've given everyone a job so that nobody has to ask what happens now.
SMALL PLACES.  The choir stall with its seven lamps.  The one place the rain gets in, and the only grass, and the herb.  The chair nobody sits in, by the lamp, since the Gazette came.  The kitchen.
The look-out by the arch.  No water you can swim in, no sky.
2 the chapel floor at the foot of the tree; 0 the hall and the places between the roots; 4 the wood on top of it all."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
WAIVE = {(1, 1)}                                                                                      # where the scene with Wick is kept
d = Canvas(56, 48, '#'); hi = Canvas(56, 48, '4'); V = lambda n, *p: hi.area(n, *p); F = lambda *p: (d.area('.', *p), hi.area('0', *p))
# ---- the lines of root round the hall.  They run together at the ends of the fingers and drift apart behind the beds
V('3', (18, 21), (12, 22), (7, 25), (6, 31), (4, 34), (5, 40), (9, 46), (17, 49), (39, 49), (45, 46), (50, 42), (51, 35), (49, 30), (57, 30), (57, 19), (44, 19), (40, 21))
V('2', (18, 22), (12, 23), (9, 26), (9, 30), (7, 33), (7, 38), (11, 40), (11, 44), (17, 47), (22, 49), (34, 49), (38, 46), (45, 45), (48, 42), (48, 38), (50, 35), (48, 30), (50, 29), (57, 29), (57, 20), (44, 20), (39, 21))
V('1', (20, 22), (13, 24), (10, 26), (10, 29), (15, 31), (9, 32), (8, 36), (11, 39), (12, 44), (17, 46), (24, 47), (24, 49), (32, 49), (33, 46), (43, 45), (47, 42), (46, 38), (49, 34), (47, 30), (43, 29.5), (57, 28), (57, 21), (43, 21), (38, 22))
F((22, 23), (36, 23), (38, 26), (37, 31), (36, 36), (37, 41), (34, 45), (31, 49), (25, 49), (22, 45), (20.5, 41), (20, 36), (20, 31), (21, 26))
F((13, 25), (22, 24), (22, 29), (15, 29.5), (11, 28)); F((10, 33), (21, 32), (22, 37), (13, 38), (9, 36)); F((13, 40.5), (22, 40), (23, 44), (17, 45), (13, 43))
F((36, 23), (44, 22), (58, 22), (58, 27), (49, 27.5), (42, 28), (36, 28)); F((36, 31), (45, 31), (48, 33), (45, 36), (36, 36)); F((36, 39), (44, 39), (46, 41), (42, 44), (35, 44))
# ---- the chapel floor
V('3', (6, 5), (15, 3), (38, 3), (45, 7), (46, 15), (43, 21.5), (14, 21.5), (6, 16)); V('2', (8, 6.5), (15, 5), (37, 5), (43, 9), (44, 14), (41, 21), (17, 21.5), (9, 15)); hi.area('2', (17, 18), (41, 18), (41, 21.6), (17, 21.6))
R = lambda *p: d.area('.', *p); R((10, 8), (14, 7), (27, 7), (36, 7), (41, 10), (42, 15), (40, 21), (19, 21), (15, 18), (11, 13))
edge_ = [(17, 41, 21, '2'), (17, 41, 22, '1')]
for x0, x1, y, k in edge_: hi.g[y, x0:x1 + 1] = k
# ---- where the rain gets in
d.area('%', (33, 10), (36, 9), (38, 10), (39, 12), (39, 14), (36, 15), (35, 13), (33, 12)); G = lambda k, *p: d.area(k, *p, on='.'); G('`', (31, 8), (35, 7), (39, 9), (41, 13), (41.5, 19), (38, 20.5), (35, 17), (32, 13)); G('"', (39, 15), (41, 14), (40, 19), (37, 19), (38, 16))
COVER = d.text()
KEY = {}
h = Sketch(56, 48, 53, rock('brown'), "0-47| 4", COVER, KEY, wood=['nt_dark_sh'], steps='brown', shade='g', ground=K.P1('wf_e00'), pond=('auto', 'Still water', 'rejuvenation'))
h.ht = hi.g.astype(int); h.settle(); h.wild &= h.ht >= 3; h.ridges = True
h.flight(26, 21, 5, 2, 'brown')
# ---- the tree
h.put('pf_g_elder', 23, -9)                 # whole, and most of it off the top of the map: all you see from down here is its foot, up on the bank
for x, y in ((20, 28), (34, 28), (35, 37)): h.put('nt_stump_big', x, y)                 # where a root comes up through the floor and was cut level, long ago
# ---- the aisle: everybody's rugs, from the root curtain to the foot of the steps, as they came
def rug(k, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): p = ('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else ''); h.tile('mn_rug%s_%s' % (k, p or 'c'), (x, y))
for q in (('R', 27, 23, 29, 25), ('G', 26, 26, 28, 28), ('B', 27, 29, 30, 31), ('R', 28, 32, 30, 34), ('G', 26, 35, 29, 37), ('B', 27, 38, 29, 41), ('R', 26, 42, 28, 44), ('B', 17, 27, 18, 28), ('R', 12, 34, 14, 36), ('G', 42, 41, 43, 42), ('B', 39, 42, 40, 43)): rug(*q)
for n, x, y in (
# ---- the foot of the tree: Wick's two lamps, the shrine, and the chair that somebody lights a candle by
                ('pf_shrine', 20, 17), ('fw_brazier', 24, 18), ('fw_brazier', 32, 18), ('mn_chair_down', 23, 16), ('mn_candelabra', 22, 15), ('gw_drape0', 24, 11), ('gw_cocoons', 25, 13),
# ---- the choir stall
                ('pf_logbench', 13, 12), ('pf_logbench', 16, 12), ('pf_logbench', 19, 12), ('pf_logbench', 15, 14), ('pf_logbench', 18, 14), ('mn_books', 25, 6), ('mn_trunk', 11, 11), ('mn_candelabra', 22, 11),
# ---- where the rain gets in, and what they've put under the rest of the drips
                ('nt_reed1', 33, 13), ('nt_reed1', 38, 13), ('x_boulder_moss', 39, 8), ('hb_barrel2', 34, 6), ('hb_keg', 41, 18), ('nt_lily', 36, 10),
# ---- the benches
                ('pf_logbench', 23, 24), ('pf_logbench', 23, 26), ('pf_logbench', 32, 24), ('pf_logbench', 32, 26),
# ---- between the first two fingers, where the small ones sleep
                ('wr_tent_bone', 13, 25), ('gw_drape1', 19, 24), ('mn_trunk', 16, 27), ('hb_washline', 16, 24), ('mn_rocking', 12, 28),
# ---- the weaver's
                ('pf_p_loom', 11, 33), ('gw_spool', 14, 33), ('hb_rugline2', 16, 33), ('hb_boxes', 9, 35), ('gw_drape0', 20, 34),
# ---- the stores
                ('sh_crates', 14, 41), ('hb_barrel2', 16, 41), ('hb_cask', 17, 41), ('wr_sacks', 18, 42), ('wr_sacks', 19, 43), ('hb_boxes', 16, 43), ('hb_crates4', 18, 45) if 0 else ('hb_keg', 14, 44),
# ---- the look-out by the arch
                ('pf_signpost', 49, 25), ('fw_brazier', 47, 21), ('pf_logbench', 44, 23), ('gw_drape0', 51, 21), ('gw_drape1', 53, 21), ('hb_boxes2', 41, 26),
# ---- the kitchen
                ('sh_campfire', 39, 33), ('hb_tables', 44, 31), ('hb_cask', 37, 31), ('hb_keg', 38, 32), ('hb_barrel2', 46, 33), ('fw_wood', 42, 32),
# ---- the sick
                ('gw_rack', 38, 39), ('pf_p_vat_b', 42, 40), ('mn_fern', 41, 40), ('mn_fern', 43, 40), ('gw_drape0', 44, 40), ('mn_trunk', 44, 43),
# ---- the root curtain
                ('gw_drape0', 24, 44), ('gw_drape1', 26, 45), ('gw_drape0', 28, 44), ('gw_drape1', 30, 45), ('pf_signpost', 24, 43), ('pf_lantern', 32, 42), ('pf_lantern', 21, 41) if 0 else ('gw_cocoons', 23, 45)): h.put(n, x, y)
for x, y in ((23, 18), (31, 18), (21, 16), (20, 18), (36, 12), (46, 22), (31, 43), (13, 9), (17, 9), (21, 9)): h.put('pf_glow', x, y)
for t, *at in (('cv_fung0', (11, 15) if 0 else (12, 13), (16, 18), (40, 9), (37, 26) if 0 else (39, 25), (10, 37) if 0 else (18, 36), (22, 33), (36, 34), (35, 42), (13, 43)), ('cv_fung1', (18, 19), (35, 25), (21, 29), (43, 27), (21, 45) if 0 else (22, 44), (33, 44)), ('cv_shelf', (24, 14), (33, 14), (20, 31)), ('nt_fern0', (32, 12), (40, 12), (36, 17), (35, 16)), (4941, (34, 8), (35, 16)), (5639, (40, 16), (39, 17)), (4940, (37, 16),)): h.tile(t, *at)
# ---- who lives here, and what each of them has been given to do
for who, x, y, does, path, face, why in (
    ('ARIADOS', 24, 46, 'stands', (), 'up', "draws the root curtain for people who walk softly, and draws it again behind them"), ('ROGGENROLA', 33, 43, 'stands', (), 'up', "came up from the quarry behind somebody. Nobody has asked it to leave, and it's beginning to believe it"),
    ('STOUTLAND', 23, 17, 'sleeps', (), 'right', "was his. Sleeps by his chair, and won't have it moved"), ('KRICKETUNE', 24, 10, 'stands', (), 'left', 'plays the half of the hymn everybody knows, and stops where the book was taken'),
    ('WHISMUR', 15, 8, 'stands', (), 'down', 'the choir. They have been asked to practise quietly, and it is costing them a great deal'), ('WHISMUR', 17, 8, 'stands', (), 'down', 'the choir'), ('WHISMUR', 19, 8, 'stands', (), 'down', 'the choir, half a note behind'),
    ('MACHOKE', 33, 17, 'walks', ((31, 19), (30, 20), (30, 25), (31, 28), (32, 32), (37, 34)), 'down', "carries the water down from the rain to the kitchen, all day, and won't be helped"),
    ('CROAGUNK', 40, 35, 'stands', (), 'up', "cooks. It is Mirefen cooking and people have stopped asking what's in it"), ('PAWMI', 42, 35, 'stands', (), 'left', 'lit the fire and would like that remembered'), ('SKWOVET', 38, 35, 'stands', (), 'right', 'first in the queue. There is no queue yet'),
    ('MAREEP', 18, 29, 'sleeps', (), 'left', "the small ones sleep against it"), ('ESPURR', 15, 28, 'stands', (), 'down', "watches everybody who comes in. It was new here itself in the spring"),
    ('LEAVANNY', 13, 36, 'stands', (), 'up', "has the loom when the weaver's hands are bad"), ('TRUBBISH', 21, 43, 'grazes', (), 'left', "came out of Ironreach with the barrels, and keeps the stores very clean, in its own way"), ('TIMBURR', 26, 32, 'walks', ((36, 32), (36, 34)), 'right', 'brings one stick at a time, properly'),
    ('MURKROW', 48, 22, 'stands', (), 'right', 'the look-out. Has never yet been wrong about a uniform'), ('PURRLOIN', 43, 24, 'sleeps', (), 'right', "was on the night watch. That's its story"),
    ('BUDEW', 38, 18, 'stands', (), 'up', 'the only thing that has ever come up here by itself'), ('CHANSEY', 41, 43, 'stands', (), 'up', "sits with whoever's in the end bed"), ('SWOOBAT', 28, 24, 'flies', ((34, 30), (30, 38), (23, 33)), 'down', 'lives up in the roots, and was here first')): h.life(who, x, y, does, path, face, why)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
