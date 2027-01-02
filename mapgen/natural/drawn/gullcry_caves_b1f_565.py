"""Gullcry Caves, B1F (565).
1. What it is: where the sea goes when it goes out.
2. The one big thing: the plughole.  All the pools upstairs drain down here: three falls in, each a different size, and one out, into the dark, and nobody's ever heard the bottom of it.  Everything the sea has ever
   been dropped goes round once and ends up at the lip, and somebody's strung a boom across it to see what turns up.
   There's no tide mark down here, because all of it's under it: green to the top.
3. Who lives here: whoever came down with the water and stopped at the boom; whoever goes through what's in the boom.
4. Small places: the shaft, that's dry; the boards over the middle fall; the rock in the pool, where they sort it; the brine cache; the grotto with the shells that ring; the cold hole.
3 the floor and the pool, 6 the shaft and the springs, 0 wherever it goes."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 32, 30
WAIVE = ((16, 0),)                                                                                   # the ladder's against the wall there now; it used to stand in the open
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); lv = Canvas(W, H, '3'); T = lambda n, *p: lv.area(n, *p); box = lambda ch, x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), ch)
# ---- the foot of the shaft, and the steps down out of the dry
R((11, 3), (14, 1), (19, 1), (20, 3), (18, 5), (12, 5)); box('.', 15, 1, 17, 7); T('6', (4, -1), (26, -1), (26, 7), (21, 7.9), (14, 7.9), (13.9, 10.9), (1, 10.9)); T('6', (20.6, -1), (28, -1), (28, 9.9), (20.6, 9.9))
# ---- the landing, and round to the east side
R((14, 8), (18, 8), (20, 10), (28, 10), (28, 12), (14, 12)); box('#', 19, 8, 21, 8); box('#', 20, 9, 21, 9); R((26, 10), (28, 10), (30, 12), (29, 16), (31, 18), (31, 20), (29, 23), (30, 27), (23, 28), (22, 25), (25, 23), (25, 18), (24, 14))
# ---- the west side, down to the cove
R((2, 14), (7, 14), (7, 19), (5, 21), (6, 24), (5, 28), (2, 28), (1, 24), (2, 18))
# ---- the water: down the three, round, and out.  It gets narrower the nearer you are to it
box('~', 3, 6, 6, 13); box('~', 9, 6, 10, 13); d.area('~', (3, 11), (10, 11), (12, 12), (24, 12), (25, 15), (24, 19), (22, 21), (20, 23), (13, 23), (11, 21), (8, 19), (8, 14)); box('~', 23, 6, 25, 13); box('~', 14, 23, 18, 28); T('0', (12, 27), (20, 27), (20, 30), (12, 30))
# ---- the rock in the middle
d.area('.', (13, 15), (16, 14.6), (19, 15.4), (18.6, 18), (14, 18.4))
# ---- where there's sand
w = lambda *p: d.area('_', *p, on='.'); w((2, 20), (5, 20), (5, 24), (3, 25), (1, 23)); w((24, 24), (29, 24), (30, 28), (23, 28)); w((14, 15), (18, 15), (18, 17), (14, 18))
COVER = d.text()
G4 = [[K.P1('L_f0'), K.P1('L_f1')], [K.P1('L_f3'), K.P1('L_f2')]]
h = Dyed(W, H, 57, rock('basalt'), "0-29| 3", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_')], steps='basalt', shade='n', hedge='ash', ground=G4, ease=False)
ground = h.c != '#'; low = lv.g.astype(int)
iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.wet &= h.c == '~'
A = lambda *p: Canvas(W, H, '.').area('#', *p)
h.dyed = [(~ground & (h.ht < 7) & ~A((10, -1), (21, -1), (21, 5), (10, 5)), 'moss'), (A((28, 14), (32, 14), (32, 21), (29, 21)) & ~ground, 'ice')]
def late(L, was=h.late):
    for y, x in np.argwhere(~ground):
        k = int(far[y, x])
        if k > 3 and (x, y) not in h.pieces: L[0, y, x] = K.P1('S_m%d%s' % (min(3, k - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])); L[2, y, x] = L[2, y, x] or 505
    was(L)
h.late = late
h.flight(15, 5, 3, 3, 'basalt')
h.planks(7, 16, 13, 17, 'pier'); h.planks(19, 16, 24, 17, 'pier'); h.planks(22, 10, 26, 11, 'pier')
# ---- nobody's heard the bottom of it
BLACK = K.P1('cv_pit0'); h.raws += [(z, x, y, t) for x in range(14, 19) for y in (27, 28, 29) for z, t in ((0, BLACK), (1, 0), (2, 505))]
P = lambda *t: [h.put(*q) for q in t]
STONE, CHIP = 28380, 28381
# ---- the foot of the shaft: the diver's kit, drying
P(('cv_ladder', 16, 0), ('cv_lamp_on', 14, 1), ('hb_barrel2', 19, 2), ('hb_buoy2', 12, 2)); h.tile('hb_rope', (18, 4)); h.tile('wr_sacks', (18, 2))
# ---- the landing and the post
P(('cv_post', 19, 9), ('cv_lamp_on', 15, 8), ('cv_lamp_on', 28, 10)); h.tile('cv_kelp0', (17, 11), (26, 12), (14, 10)); h.tile('cv_kelp1', (18, 9), (27, 14)); h.tile('cv_barn', (14, 9), (28, 11), (26, 15)); h.tile('cv_wrack', (16, 11), (26, 13)); h.tile(STONE, (18, 8), (29, 13))
# ---- the boom, and what's in it.  Nobody knows whose the piano was
P(('hb_posts2', 12, 21), ('hb_posts2', 14, 22), ('hb_posts2', 16, 22), ('hb_posts2', 18, 22), ('hb_posts2', 20, 21), ('mn_piano', 15, 19), ('hb_boat4', 18, 20), ('hb_buoy', 13, 20)); h.tile('hb_keg', (18, 19), (12, 20)); h.tile('mn_trunk', (20, 19)); h.tile('hb_keg', (14, 21))
# ---- the rock where they sort it: worth something at the back, not worth anything at the front
P(('mn_clock', 18, 14), ('mn_mirror', 14, 14)); h.tile('mn_rocking', (15, 15)); h.tile('mn_trunk_open', (17, 15)); h.tile('hb_rope', (14, 17)); h.tile('mn_shards', (16, 17)); h.tile('hb_keg', (18, 18))
# ---- the west side and the cove
P(('cv_lamp_on', 5, 21), ('hb_barrels', 1, 22), ('hb_salt1', 4, 24), ('cv_saltblocks', 1, 26)); h.tile('cv_barn', (2, 14), (6, 18)); h.tile('cv_kelp0', (5, 14), (3, 18)); h.tile('cv_kelp1', (6, 15), (2, 16)); h.tile('cv_wrack', (4, 17)); h.tile('hb_glint0', (3, 16)); h.tile('hb_rope', (4, 27)); h.tile(STONE, (6, 14), (2, 19)); h.tile(CHIP, (5, 19), (4, 23))
# ---- the grotto
P(('cv_xsea2', 23, 23), ('cv_xsea2', 30, 24), ('cv_lamp_on', 26, 19)); h.tile('cv_xsea', (24, 24), (23, 26)); h.tile('hb_glint0', (26, 25), (26, 27)); h.tile('hb_glint2', (28, 27), (27, 25)); h.tile('cv_kelp1', (28, 21)); h.tile('cv_shelf', (26, 22))
# ---- the cold hole
P(('cr_clear_t', 30, 16), ('cr_clear_e', 28, 16)); h.tile('cr_clear_c', (31, 19), (30, 20), (29, 21)); h.tile('cr_clear_c', (27, 16))
# ---- who lives here
h.life('KINGLER', 14, 20, 'swims', [(14, 20)], face='right', why="plays.  There's one note it can reach, and by now the whole cave's in tune with it")
h.life('DHELMISE', 21, 19, 'swims', [(21, 19)], face='down', why="everybody takes it for the anchor on the boom.  The boom never had one")
h.life('BUIZEL', 10, 19, 'swims', [(10, 19), (12, 19), (11, 18), (9, 18)], face='right', why="brings things off the boom to the rock.  It's paid in fish and has never been short-changed twice")
h.life('SPHEAL', 5, 12, 'flies', [(5, 12), (9, 12), (9, 7), (5, 7)], face='right', why="up the little one and down the big one, all day.  Nobody's told it you can't go up them")
h.life('DEWGONG', 20, 14, 'swims', [(20, 14), (19, 13), (21, 13)], face='left', why="comes to the rock whenever somebody lands on it and looks at the pearl, and then at them.  It was a friend's")
h.life('WIMPOD', 26, 14, 'bolts', face='down', why="was eating the barnacles off the wall, and you're the worst thing that's ever happened")
h.life('SHELLDER', 25, 25, face='down', why="the shells that ring: when the draught comes up they shut one after another.  This is the low note")
h.life('SHELLDER', 27, 24, face='down', why="the middle one, which comes in late")
h.life('SHELLDER', 29, 25, face='left', why="the top one")
h.life('CLAMPERL', 25, 27, face='right', why="has put her pearl down for a minute, just there, and is watching you not find it")
h.life('BERGMITE', 27, 19, face='left', why="came out of the cold hole to see what warm was like.  It's going back in")
h.life('WIGLETT', 4, 18, face='down', why="wants to be a Wugtrio, and is two short.  They make it stand over there")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
