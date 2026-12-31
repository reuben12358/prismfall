"""The Caravan Well (931).
What it is: the one place in the war where everybody leaves their spears at the door.
The big thing: the well, in the middle of a round of old paving that's broken through on one side, in the bottom of a dish.  Every caravan that ever stopped here has worn it down a bit further, and it's older than both of
the countries that are fighting over the road to it.  Isenmar waits on the west of it and Ashkaar on the east, and what's between them is water.
Who's here: a Golett that draws the water, and did before there was a rope.  A Clodsire that lives down there and comes up to see who it is.  Somebody's Cubchoo and somebody else's Fuecoco, who've found out they both like
splashing, while two armies look the other way.
The small places: the racks either side of the gap, with everybody's spears in them; the trough, and the only green for a mile; the sleds on the west lane; the keeper's tent."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 21, 17; C = lambda: Canvas(W, H, '.'); P1 = K.P1; DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
d = C(); d.area('~', (4, 4), (8, 4), (8, 6), (4, 6))
# ---- the round, with a bite out of the south-east where the sand got in, and the way worn up to it
d.area('_', (8, 5), (11, 5), (11, 7), (13, 7), (14, 8), (14, 10), (12, 10), (12, 12), (11, 13), (11, 19), (9, 19), (9, 13), (7, 12), (6, 9), (7, 7), off='~')
d.area('l', (2, 5), (4, 3), (9, 3), (9, 5), (4, 7), (3, 8), (2, 7), on='.')
h = Sketch(W, H, 56, rock('sand'), "0-16| 0", d.text(), dict(l='tg_lime'), water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'warm')], steps='sand', shade='e', hedge='dry', ground=DIRT)
def up(n, *p): h.raise_(n, C().area('#', *p))
# ---- the lip of the dish, with the dunes leaning in over it.  Slumped on the north-west; steep on the east
up(1, (-2, -2), (23, -2), (23, 19), (12, 19), (12, 15), (16, 15), (19, 13), (19.6, 9), (19, 5), (17, 3), (13, 2.4), (8, 2), (4, 2), (2, 4), (1, 7), (1, 11), (3, 14), (6, 15), (9, 15), (9, 19), (-2, 19))
up(2, (9, -2), (23, -2), (23, 19), (15, 19), (15, 16), (17, 16), (20, 14), (20.6, 9), (20, 4), (18, 2), (13, 1.4), (9, 0)); up(2, (-2, 9), (0, 9), (0, 13), (2, 15), (5, 16), (7, 16), (7, 19), (-2, 19))
h.settle(); h.ridges = True
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; S = rock('sand'); rubble = lambda *at: [h.tile(S['heap'][k], (x, y)) for x, y, k in at]
# ---- the well, and the banner that hangs here first
P(('wr_well', 9, 7), ('wr_ban_bone', 12, 5), ('hb_barrel2', 10, 4)); h.tile('cv_chalkx', (8, 9)); h.tile('gd_spill0', (8, 7))
# ---- the keeper's
P(('wr_tent_bone', 13, 3), ('pf_logbench', 16, 5), ('hb_boxes', 17, 6)); h.tile('wr_sacks', (18, 6)); h.tile('wr_firering', (14, 7))
# ---- the west lane
P(('fw_sled', 2, 10), ('fw_sled', 3, 12), ('wr_ban_ise', 3, 7)); h.tile('fw_drift1', (2, 11), (5, 11)); h.tile('fw_tracks0', (7, 13), (6, 12))
# ---- the east
P(('hb_barrel2', 16, 8), ('wr_ban_ash', 18, 9), ('wr_supply', 15, 11)); h.tile('wr_ember0', (16, 13)); h.tile('wr_ember1', (17, 12))
# ---- the gap.  You leave them here
P(('wr_rack', 7, 13), ('wr_rack', 6, 13), ('wr_rack', 12, 13)); h.tile('wr_rut0', (10, 14)); h.tile('wr_rut1', (9, 15)); h.tile('wr_ripple0', (14, 14), (12, 2)); h.tile('wr_ripple1', (4, 13), (18, 11))
rubble((17, 4, 0), (3, 3, 1), (12, 11, 1), (13, 11, 0), (5, 14, 0)); h.tree('x_tree_dry', 1, 6)
# ---------------- who's here
L = h.life
L('GOLETT', 7, 8, 'stands', face='right', why='draws the water.  It did it before there was a rope')
L('CLODSIRE', 10, 10, 'stands', face='down', why="lives down the well.  Comes up to see who it is, and goes down again if it's nobody")
L('WOOPER_1', 11, 11, 'stands', face='left', why='has never been this far from the well before')
L('CUBCHOO', 5, 7, 'stands', face='right', why='splashing.  Belongs to the sled-team')
L('FUECOCO', 7, 6, 'stands', face='left', why="splashing back.  Belongs to the other lot.  Nobody's noticed, on purpose")
L('PILOSWINE', 4, 10, 'sleeps', face='right', why='has pulled a sled for nine days to have a drink of water and lie down')
L('HOUNDOUR', 14, 10, 'stands', face='left', why="has been told to stay on this side of the well.  It's got one foot on the paving")
L('SNEASEL', 6, 10, 'stands', face='right', why='has been told the same.  It has two')
L('MUDBRAY', 14, 8, 'stands', face='down', why="the keeper's.  White ribbon, white blaze, no opinion")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
