"""Brinecut Mine 1F (544): the salt mine under Thistledown Lea.
What it is: the hole they've made in a hill by eating it.  Everybody licks the wall once, and so does everything else.
The big thing: the Cut.  It's where the salt was best, so they took it, and went on taking it till there was nothing under them: a black gap from one side of the mine to the other, and one thin line of rails over it that the cart knows and
nobody walks.  The winding tower stands on the edge of it with its wheels stopped.  It hasn't been down since the night of the Prismfall.
How it goes: in at the south, off the Saltings, to the depot.  The cart takes you over.  The blind drift, where they'd just started on a new face; through the crawl, that isn't on the board; the points gallery; the ladder gallery next to it; and a long way
round to the east the old adit, with the grass blowing in from the Lea.  Two ways back down to the depot, both of them a jump.
Who's here: the line at the lick, west of the door: a Skiddo, a Wooloo, a Bidoof who's pushed in.  They come down off the Lea every morning, and the wall's worn in a groove the height of a Wooloo.  Ebb lets them.  Five blocks of salt cut and stacked in the
blind drift, and one of them's a Nacli.  A Machop learning to punch a wall.  Woobat in the dark over the Cut, and a Hoothoot on the tower.
What goes wrong: the props in the ladder gallery are new.  Somebody thinks the roof's moving.
Height 3 is the floor, 0 the bottom of the Cut; the rock goes up to 6."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
WAIVE = {(33, 28), (42, 1), (30, 7)}                                                        # a mouth in the rock, not a hole in the floor; the galleries: the cart goes there and nobody walks, and you come back down over a drop
W, H = 48, 38; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
# ---- the floors, a room at a time
drift = M((3, 6), (6, 6), (7, 5), (10, 5), (10, 7), (12, 8), (12, 13), (4, 13), (3, 11))
points = M((14, 7), (16, 6), (22, 6), (23, 8), (23, 13), (14, 13))
ladder = M((25, 9), (27, 7), (29, 7), (29, 5), (32, 5), (32, 7), (34, 7), (36, 9), (37, 11), (37, 13), (25, 13)) | M((22, 10), (26, 10), (26, 12), (22, 12))
neck = M((13, 12), (19, 12), (19, 26), (13, 26), (13, 18), (12, 17), (12, 14))
adit = M((41, -2), (44, -2), (44, 5), (46, 7), (46, 13), (47, 16), (47, 26), (42, 26), (42, 17), (41, 13), (39, 13), (39, 9), (41, 7))
depot = M((2, 28), (12, 28), (13, 24), (31, 24), (31, 29), (40, 29), (41, 24), (47, 24), (47, 30), (45, 32), (36, 32), (33, 34), (13, 34), (12, 35), (12, 39), (9, 39), (9, 34), (4, 34), (2, 32))
nook = M((42, 31), (45, 31), (45, 36), (42, 36))
floor = drift | points | ladder | neck | adit | depot | nook
# ---- the Cut: where there's nothing
cut = M((-2, 15), (11, 16), (11, 20), (-2, 20)) | M((21, 16), (38, 16), (38, 21), (22, 21)) | M((5, 15), (9, 15), (9, 21), (5, 21))
# ---- and as far as you can see into it from above, standing on this side: you look over an edge and there's no wall under it
over = M((-2, 15), (11, 15), (11, 19), (12, 20), (12, 24), (8, 24), (6, 23), (-2, 23)) | M((20, 19), (40, 19), (41, 21), (41, 24), (38, 25), (34, 24), (20, 24))
d = C(); S = '_'
d.area(S, (14, 13), (18, 13), (18, 26), (22, 26), (22, 32), (20, 33), (14, 33), (12, 34), (12, 39), (9, 39), (9, 30), (14, 27)); d.run(S, 3, (20, 30.5), (28, 31), (36, 30), (41, 28.5), (45, 27), (45, 15), (43.5, 11), (42.5, 8), (42.5, -2))
d.area(S, (5, 9), (11, 9), (11, 12), (5, 12)); d.area(S, (15, 9), (22, 8), (23, 10), (26, 10), (29, 8), (29, 6), (32, 6), (33, 8), (35, 12), (15, 12)); 
SALT = [[P1('salt0'), P1('salt1')], [P1('salt2'), P1('salt0')]]
h = Dyed(W, H, 57, rock('bone'), "0-37| 3", d.text(), {}, water=('auto', 'Salt Lake', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='bone', shade='e', hedge='dry', ground=SALT, ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 4, mode='edge'), 'chessboard')[4:-4, 4:-4]
h.ht = np.where(floor, 3, 3 + np.minimum(far, 3)); h.ht[cut] = 0
h.settle(); h.ridges = True; h.wild[:] = False
lip = floor & (ND.minimum_filter(h.ht, size=3) < 3); h.rocky = ~floor | lip
void = (h.ht == 0) | over & ~floor; dark = ND.binary_erosion(h.ht == 6, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark, and so it is at the bottom of the Cut"""
    for y, x in np.argwhere(dark | void):
        if over[y, x] and not floor[y, x] or (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at); BLACK = P1('L_m3a')
# ---- the line.  Over the Cut it's on legs, and only the cart goes there
def line(n, *at, shut=True): h.raws.extend((z, x, y, t) for x, y in at for z, t in ((1, P1(n)), (2, 505 if shut else 0)))
line('cv_tres_v', *[(6, y) for y in range(13, 18)], *[(34, y) for y in range(13, 18)], *[(40, y) for y in range(13, 18)], *[(20, y) for y in range(19, 24)], *[(29, y) for y in range(19, 22)])
line('cv_tres_h', *[(x, 18) for x in range(7, 40) if not 13 <= x <= 18 and x not in (20, 29, 34)]); line('cv_tres_ne', (6, 18)); line('cv_tres_nw', (40, 18)); line('cv_points_tres', (20, 18), (29, 18), (34, 18)); line('cv_rail_end', (29, 22))
line('cv_rail_h', (13, 18), (18, 18)); line('cv_rail_h', *[(x, 18) for x in range(14, 18)], shut=False); line('cv_rail_v', (6, 12), (34, 12), (40, 12), (20, 24), (20, 25), shut=False)
# ---- the crawl that isn't on the board
h.raws += [(z, x, 10, 0) for x in (12, 13) for z in (0, 1, 2)]                                                                                   # nothing drawn: you can walk in it and you can't see it
# ---- two jumps
h.ledge(*[(x, 21, 's') for x in range(14, 18)], *[(x, 20, 's') for x in range(42, 47)])                                                                 # edge to edge: you can walk along a rim
h.raws += [(2, x, y, 505) for x, y in ((12, 21), (13, 21), (18, 21), (19, 21), (18, 20), (13, 20))]                                                   # the rock at either end of it: no stepping round
# ---- the winding tower, on the edge of it, and the tubs it used to let down, coupled up and left
P(('mine_hoist', 24, 17), ('pf_signpost', 23, 23)); P(*[('mine_tub', x, 32) for x in (22, 23, 24)], ('mine_tub_full', 25, 32)); T('cv_tools', (21, 33)); P(('cv_lamp_on', 29, 25), ('hb_salt0', 28, 32), ('hb_salt1', 30, 32)); T('hb_rope', (23, 26))
# ---- in at the door, and round to the lick, which nobody built
P(('cv_frame', 9, 34), ('cv_lamp_on', 12, 28), ('cv_lamp_on', 18, 24)); P(('cv_walllamp', 7, 26)); P(('stw_rubble', 2, 29), ('hb_barrel2', 3, 32)); T('hb_keg', (4, 33)); T('wr_sacks', (13, 32), (14, 32))
# ---- the east end: what's been brought down the long way and not taken any further
P(('hb_boxes', 45, 27), ('cv_lamp_on', 42, 26), ('x_boulder_salt', 40, 30), ('stw_rubble', 42, 31), ('x_boulder_salt', 44, 31)); T('wr_sacks', (45, 30), (38, 31)); T('cv_xsalt', (42, 35), (46, 23), (43, 22))
# ---- the blind drift: a new face, five blocks off it, and the tools where they stopped
P(('cv_saltblocks', 4, 8), ('cv_saltblocks', 8, 7)); T('cv_tools', (10, 8)); T('hb_rope', (3, 9)); P(('cv_post', 11, 7)); P(('cv_walllamp', 8, 4)); T('cv_xsalt', (9, 11), (4, 11))
# ---- the points gallery
P(('cv_walllamp', 19, 5)); P(('cv_post', 22, 7)); T('hb_keg', (15, 7)); T('wr_sacks', (22, 9))
# ---- the ladder gallery: too many props, and all of them new
P(('pit_snow', 29, 5), ('cv_post', 27, 7), ('cv_post', 33, 7), ('cv_post', 25, 8), ('cv_post', 35, 8), ('cv_post', 36, 11)); P(('cv_walllamp', 31, 4)); T('cv_cart', (28, 10)); T('mn_web_r', (34, 7)); T('cv_xsalt', (33, 12))
# ---- the old adit, and the weather
P(('cv_frame', 41, 4), ('cv_lamp_off', 45, 9), ('stw_rubble', 45, 14)); T('gr_tuft0', (41, 1), (43, 3)); T('gr_tuft1', (43, 1), (44, 7)); T('gr_tuft2', (41, 3), (42, 6)); T('cv_xsalt', (46, 15), (43, 17))
L = h.life
L('SKIDDO', 4, 28, face='up', why="is having his lick.  He comes down off the Lea every morning; there's a groove in the wall the height of a Wooloo")
L('WOOLOO', 5, 28, face='up', why='is having hers, and has been for some time')
L('BIDOOF', 6, 28, face='up', why='pushed in')
L('DEERLING', 4, 30, face='up', why="is next, and was before the Bidoof")
L('NACLI', 6, 8, face='down', why="is the third block along.  They've moved it twice", turns=False)
L('MACHOP', 20, 6, face='up', why="hits the wall when Taro does, a bit after")
L('MAWILE', 36, 10, face='down', why="is eating a pit prop.  It's the fourth, and everybody up here thinks the roof's moving")
L('SPINARAK', 35, 7, 'flies', [(35, 7)], face='left', why="has the best corner in the mine, and a web over it")
L('WOOBAT', 30, 15, 'flies', [(22, 16), (37, 15)], face='left', why='goes up and down the Cut, which is the only one of them who can')
L('HOOTHOOT', 26, 17, 'flies', [(26, 17)], face='down', why="sits on the winding gear.  It's sat there since it stopped")
L('SKWOVET', 44, 23, 'bolts', face='left', why="has come down the adit for something in those boxes")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
