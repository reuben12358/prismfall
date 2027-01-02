"""Barrow of the Wardens (804).
What it is: the hill floods.  It always has.  So they bury their Wardens in ships: two of them, afloat in the dark either side of a quay, nine Wardens at the oars in each.
The big thing: the ships.  Every Warden has an oar out, and a lamp hung over the side by it, and there's one place with neither.
Which way the water goes: up, a hand's breadth in a lifetime, and the ships with it.  It hasn't a ripple on it.
Who's been here: somebody with a saw got into the west one, a long time ago; the Sableye have been at what was left ever since.
Who's here now: Lampent, that go along the oars seeing to the lamps; a Dhelmise that's the west ship's anchor; what lives in the water under a ship; a Golurk on the door; and a Litwick in the empty place.
Small places: the holes in the west ship, with somebody in one of them; the east ship's cargo, and the cup in it; Aldous's stone in the bows; the stern lamps nobody's lit yet; the door.
1 the quay and the decks, 3 the landing.  (The steps and the ships' sides were a script's; they're real drawings now.  Ford, 2027-01-02.)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 49, 45
d = Canvas(W, H, '#')
# ---- the water, under a hill
d.area('~', (-2, 14), (2, 11), (6, 7), (14, 7), (17, 10), (18, 13), (31, 13), (34, 13), (34, 9), (36, 7), (42, 7), (46, 10), (51, 14), (51, 36), (46, 40), (31, 40), (31, 37), (18, 37), (17, 40), (3, 40), (-2, 36))
# ---- the quay, with a bit of shore at the end of it; the landing in front of the door, and the way in
d.area('_', (18, 12), (31, 12), (31, 38), (18, 38)); d.area('_', (28, 13), (34, 13), (34, 16), (28, 16)); d.area('_', (19, 36), (30, 36), (30, 41), (27, 43), (22, 43), (19, 41))
# ---- the ships, row by row: (row, first board, last board).  The west one's the older and blunter; the east one's got the better lines
WEST = ((9, 10, 11), (10, 9, 11), (11, 8, 12), (12, 7, 13), (13, 6, 14), (14, 5, 14), (15, 5, 15), (16, 5, 15), (17, 5, 15), (18, 5, 15), (19, 5, 15), (20, 5, 15), (21, 5, 15), (22, 5, 15), (23, 5, 15), (24, 5, 15), (25, 5, 15), (26, 5, 15), (27, 5, 15), (28, 5, 15), (29, 5, 15),
        (30, 5, 15), (31, 5, 15), (32, 5, 15), (33, 5, 15), (34, 6, 14), (35, 6, 14), (36, 7, 13))
EAST = ((8, 38, 38), (9, 37, 38), (10, 37, 39), (11, 36, 40), (12, 34, 41), (13, 34, 42), (14, 34, 42), (15, 33, 43), (16, 33, 43), (17, 33, 43), (18, 33, 43), (19, 33, 43), (20, 33, 43), (21, 33, 43), (22, 33, 43), (23, 33, 43), (24, 33, 43), (25, 33, 43), (26, 33, 43), (27, 33, 43),
        (28, 33, 43), (29, 33, 43), (30, 33, 43), (31, 33, 43), (32, 33, 43), (33, 34, 43), (34, 34, 42), (35, 35, 41), (36, 36, 40))
GONE = {(11, 20), (12, 20), (11, 21), (12, 21), (13, 21), (12, 22), (13, 22), (8, 28), (9, 28), (8, 29), (9, 29), (10, 29), (9, 30), (10, 30)}                       # where the boards were sawn out of the west one
deck = {(x, y) for y, a, b in WEST + EAST for x in range(a, b + 1)} - GONE
for x, y in deck: d.g[y, x] = '.'
d.g[6:10, 20:29] = '_'
COVER = d.text(); floor = (d.g != '#')
h = Dyed(W, H, 59, rock('slate'), "0-44| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'slate')], steps='slate', ground=K.P1('T_f0'), ease=False)
low = np.ones((H, W), int); low[:12, 18:31] = 3
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
top = np.full((H, W), 5); top[:14, 17:32] = 7; top[36:] = 4
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, np.maximum(top, low[iy, ix] + 1))); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
STONE = Canvas(W, H, '.'); STONE.area('#', (17, 2), (32, 2), (32, 13), (17, 13)); STONE.area('#', (15, 38), (34, 38), (34, 46), (15, 46)); h.dyed = []                    # one rock all round: a cliff that changes colour down a straight line reads as a mistake
print('floor sunk', [(int(x), int(y), int(h.ht[y, x])) for y, x in np.argwhere(floor & (h.ht != low))][:30])
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 4)):
        if far[y, x] > 5 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('F_m%d%s' % (min(3, (int(far[y, x]) - 5) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
# ---- boards fore and aft, and the side of the ship under the last of them
POOL = RC.vauto('pf', 'Cave Pool', 0)
for x, y in sorted(deck):
    h.raws += [(0, x, y, K.P1('%s_f%d' % ('A' if x < 20 else 'N', (x * 3 + y * 5) % 4))), (1, x, y, 0), (2, x, y, 0)]
    if (x, y + 1) not in deck and (x, y + 1) not in GONE: h.raws += [(0, x, y + 1, POOL), (1, x, y + 1, 4296 if (x - 1, y) not in deck else 4298 if (x + 1, y) not in deck else 4297), (2, x, y + 1, 505)]          # a real jetty's edge: the last board, the beam, the posts going down into it
h.flight(23, 10, 3, 2, 'white'); h.planks(16, 15, 17, 17, 'pier'); h.planks(16, 32, 17, 34, 'pier'); h.planks(31, 19, 32, 21, 'pier'); h.planks(31, 32, 33, 34, 'pier')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- eighteen places, and seventeen oars out, and seventeen lamps
for y in (15, 17, 19, 21, 23, 25, 27, 29, 31): one('mn_case_m', (5, y), (43, y))
for y in (15, 17, 19, 21, 23, 25, 27, 29, 31): P(('hb_plank', 0, y)); one('cv_walllamp', (4, y))
for y in (15, 17, 19, 21, 23, 25, 27, 29): P(('hb_plank', 45, y)); one('cv_walllamp', (44, y))
for y in (15, 17, 19, 21, 23, 25, 27, 29, 31):                                                           # what a lamp does to the water: one spot each, and one that isn't there
    h.raws += [(2, 3, y, K.P1('dy_y1')), (2, 3, y + 1, K.P1('dy_y4')), (2, 4, y + 1, K.P1('dy_y8'))]
    if y < 31: h.raws += [(2, 45, y, K.P1('dy_y2')), (2, 44, y + 1, K.P1('dy_y4')), (2, 45, y + 1, K.P1('dy_y8'))]
P(('pf_logbench', 7, 15), ('pf_logbench', 7, 19), ('pf_logbench', 7, 21), ('pf_logbench', 7, 25), ('pf_logbench', 7, 31), ('pf_logbench', 40, 17), ('pf_logbench', 40, 19), ('pf_logbench', 40, 21), ('pf_logbench', 40, 23), ('pf_logbench', 40, 25), ('pf_logbench', 40, 27), ('pf_logbench', 40, 29))
# ---- the west ship: what was worth having has been had, and the mast's down
P(('mn_trunk_open', 10, 19), ('mn_trunk_open', 11, 27), ('hb_plank', 9, 24), ('dl_post', 13, 24), ('mn_sheet_tall', 8, 32), ('cr_purple_e', 9, 10), ('cr_blue_e', 11, 10), ('cr_clear_e', 6, 13)); one('mn_shards', (8, 12), (9, 13), (10, 20), (12, 27), (7, 28)); one('mn_web_l', (13, 32), (6, 23)); one('mn_dust0', (11, 17), (9, 26), (13, 30)); one('mn_dust1', (8, 17), (12, 33), (14, 18))
# ---- the east one: nobody's been near it
P(('wr_telegraph', 38, 21), ('mn_trunk', 36, 21), ('mn_trunk', 35, 21), ('hb_cask', 35, 23), ('hb_cask', 36, 23), ('mn_harp', 36, 27), ('mn_mirror', 38, 27), ('mn_sheet_table', 36, 11), ('wr_rack', 38, 31), ('pf_roadstone', 40, 12), ('mn_sheet_tall', 34, 24)); one('mn_wax', (39, 13), (41, 13), (42, 30), (42, 32), (41, 31)); one('mn_web_r', (42, 24), (34, 17))
# ---- what holds the two of them, the lamps at their sterns, and the way in and out
P(('hb_bollard1', 18, 14), ('hb_bollard1', 18, 25), ('hb_bollard1', 18, 30), ('hb_bollard1', 30, 24), ('hb_bollard1', 30, 29), ('hb_rope', 19, 26), ('hb_rope', 29, 25), ('hb_rope', 20, 14))
for x in (10, 38): h.raws += [(1, x, 35, K.STAMPS['fw_brazier']['layers'][1][1][0]), (2, x, 35, 0)]
P(('fw_brazier', 20, 38), ('fw_brazier', 28, 38), ('fw_brazier', 21, 5), ('fw_brazier', 27, 5), ('mn_candelabra', 21, 21), ('mn_candelabra', 27, 21), ('mn_candelabra', 21, 28), ('mn_candelabra', 27, 28), ('pf_stonebench', 22, 38), ('nr_col', 22, 4), ('nr_col', 26, 4), ('x_boulder_slate', 18, 34))
h.raws += [(z, 23 + i, y, t) for i in range(3) for y, a, b in ((5, 0, 505), (6, (563, 564, 564)[i], 0)) for z, t in ((0, K.P1('L_m3a')), (1, a), (2, b))] + [(1, 23 + i, 42, (563, 564, 564)[i]) for i in range(3)]
L = h.life
L('LITWICK', 42, 31, 'stands', face='right', why="sitting at the empty place.  That's whose wax it is"); L('GOLURK', 21, 8, 'stands', face='down', turns=False, why="guards the door.  Nobody's told it what from, or that it can stop")
L('LAMPENT', 3, 14, 'flies', [(3, 14), (3, 32)], why='goes along the oars, seeing to the lamps'); L('LAMPENT', 46, 30, 'flies', [(46, 30), (46, 14)], why='does the other side')
L('DHELMISE', 8, 38, 'swims', [(5, 38), (15, 38)], why="the west ship's anchor.  It gets up now and then"); L('BASCULEGION', 31, 24, 'swims', [(31, 23), (31, 30)], why='up and down between the ship and the quay'); L('FRILLISH', 16, 20, 'swims', [(16, 20), (16, 30)], why='lives under the west ship'); L('FRILLISH', 12, 21, 'swims', [(12, 21), (13, 21)], why='so does this one, and it has a window')
L('COFAGRIGUS', 13, 29, 'stands', face='left', why="isn't one of the ones they brought in"); L('MIMIKYU', 9, 21, 'stands', face='left', why='having a go at rowing'); L('SINISTEA', 34, 22, 'stands', face='down', why='in with the good china')
L('BRONZOR', 42, 14, 'stands', face='left', why="sits by Aldous's stone.  There's a bell it's related to, through the door"); L('HAUNTER', 26, 31, 'grazes', why='moves the candles when nobody is looking')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
