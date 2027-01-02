"""Ferrow's Landing (100), "Elowen's Door on the Sea", the first place you set foot.

One sentence: a small harbour in a bowl of chalk, where every house is painted its own colour so that whoever's out in a boat can find their own door.
Built of: small boarded houses, no two of a colour: yellow is the inn, pink the lighthouse keeper's, red and green people who've always lived there, blue the dockmaster's; a white one with glass in its corners for the customs,
a tin shed for the boats, and the ring in a hall with a crest over the door.  Nobody here has ever owned a second pot of paint.
Its own building: Larch's station.  It's the old Tidewatch: a hall, and out of the roof of it a tower in red and white with two floors of glass at the top, to watch the water from.  It's the first thing you see from the ship,
on the headland, across the harbour from the lighthouse.  (Ford, 2027-01-02: the painted laboratory and the log houses with the dyed roofs are off.  Every door's on the square it was on.)
The big thing: the bowl.  Two arms of cliff come round the harbour, the lighthouse on one and the ring on the other; the sea wall joins them, the town stands on the wall, and the bank stands over the town with a shelf either side of
the lane: the Center on the left one, Larch's station on the right.  You come up the pier with the ship beside you and see all of it at once.
Who lives here: 212 people and what they feed.  Machop who carry, a Cramorant who steals, Pidove who own the square until you walk across it, a Slowpoke the inn has given up on.
Small places: the lookout on the west arm; the net loft side of the quay with kelp drying; the keeper's cottage and its washing; the sparring yard; Larch's specimen beds; the porter's crates with one turnip box chewed open;
two coves either side of the quay where the boats are pulled up.
Heights: 0 the quay and the sand, 2 the town and the lane, 4 the two shelves."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(68, 60, '#'); R = lambda *p: d.area('.', *p)
R((31, -1), (36, -1), (36, 2), (43, 3), (43, 18), (49, 19), (57, 20), (62, 22), (66, 24), (67, 27), (67, 40), (65, 43), (61, 47), (63, 52), (62, 54), (60, 48), (60, 45), (54, 44), (54, 37), (18, 37), (18, 46), (9, 46), (9, 50), (4, 53), (-1, 53), (-1, 45), (2, 40), (2, 29), (6, 25), (13, 22), (22, 20), (29, 19), (30, 6), (31, 3))
R((11, 10), (15, 8), (20, 8), (24, 6), (27, 5), (28, 18), (12, 19), (10, 16)); R((46, 5), (50, 3), (57, 4), (60, 8), (60, 15), (57, 18), (50, 18), (44, 17), (44, 6)); R((0, 45), (9, 45), (9, 50), (4, 53), (0, 53))
d.area('s', (19, 36), (53, 36), (53, 45), (60, 45), (60, 48), (57, 51), (53, 49), (53, 48), (19, 48), (17, 50), (12, 51), (9, 50), (9, 46), (19, 46))
# ---- the lane off the Mile, brown; the square and the street, paved
d.run('_', 4, (33, -2), (33, 3), (35, 5.5), (38, 8.5), (38, 13), (37, 17), (35.5, 20), (34, 23), (34, 25)); d.run('_', 2, (24, 15), (25, 17), (25, 20), (26, 24), (28, 27)); d.run('_', 2, (24, 16), (13, 17)); d.run('_', 2, (53, 12), (53, 14), (47, 14), (46, 16), (46, 19), (44, 21), (42, 25))
d.run('_', 2, (25, 32), (17, 32), (9, 33), (8, 36), (7, 42)); d.area('_', (11, 31), (13, 31), (13, 33), (11, 33)); d.run('_', 2, (8, 40), (10, 43), (14, 43)); d.run('_', 2, (60, 31), (60, 39), (56, 40))
d.area('=', (26, 26), (30, 26), (30, 24), (40, 24), (40, 26), (43, 26), (43, 29), (66, 29), (66, 32), (50, 32), (50, 35), (47, 35), (47, 33), (28, 33), (28, 35), (25, 35), (25, 28), (26, 28))
G = lambda *p: d.area('"', *p, on='.')
G((46, 6), (49, 6), (49, 12), (46, 12)); G((11, 18), (17, 18), (12, 20)) ; G((60, 40), (66, 37), (65, 44), (61, 45)); G((0, 46), (4, 45), (6, 49), (2, 53), (0, 53)); G((14, 20), (21, 20), (21, 24), (15, 24)); G((57, 9), (60, 9), (60, 16), (56, 18))
for b in (((57, 12), (60, 12), (60, 14), (57, 14)), ((30, 19), (32, 19), (32, 22), (30, 22)), ((62, 35), (66, 35), (66, 39), (62, 39))): d.area('+', *b)          # dug ground: Larch's beds, the lane garden, the ring's yard
COVER = d.text() + '''
34| 30 ffff 36 ffff 41 fff
16| 26 ff
28| 50 ff 59 f
43| 15 ff
7| 37 ff 41 f
23| 39 f
15| 58 hh
10-11| 42 h
19-22| 29 h
0| 36 hhh
36| 8 hhhh
'''
KEY = dict(f=[5638, 5650, 5646])
h = Sketch(68, 60, 51, rock('chalk'), "0-59| 0", COVER, KEY, wood=['tr_oak'], water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation'), ('street', 'warm'), ('auto', 'Dirt', 'rejuvenation')], steps='chalk')
# ---- the sea wall and the two arms of the harbour: two lines
mass(h, 0, 1, (-1, -1), (69, -1), (69, 58), (64, 58), (64, 54), (62, 54), (62, 50), (60, 50), (60, 46), (56, 46), (56, 45), (53, 45), (53, 42), (52, 42), (52, 37), (45, 37), (45, 38), (29, 38), (29, 37), (19, 37), (19, 47), (10, 47), (10, 50), (8, 50), (8, 52), (4, 52), (4, 54), (-1, 54))
mass(h, 1, 1, (-1, -1), (69, -1), (69, 57), (65, 57), (65, 53), (63, 53), (63, 49), (61, 49), (61, 45), (57, 45), (57, 44), (54, 44), (54, 41), (53, 41), (53, 36), (44, 36), (44, 37), (30, 37), (30, 36), (18, 36), (18, 46), (9, 46), (9, 49), (7, 49), (7, 51), (3, 51), (3, 53), (-1, 53))
# ---- the bank behind the town: two lines, and a shelf either side of the lane
mass(h, 2, 1, (-1, 3), (6, 3), (6, 2), (14, 2), (14, 1), (22, 1), (22, 2), (28, 2), (28, 6), (30, 6), (30, 18), (29, 18), (29, 19), (22, 19), (22, 20), (13, 20), (13, 22), (7, 22), (7, 24), (-1, 24)); mass(h, 3, 1, (-1, 4), (7, 4), (7, 3), (15, 3), (15, 2), (21, 2), (21, 3), (27, 3), (27, 7), (29, 7), (29, 17), (28, 17), (28, 18), (21, 18), (21, 19), (12, 19), (12, 21), (6, 21), (6, 23), (-1, 23))
mass(h, 2, 1, (69, 2), (62, 2), (62, 1), (47, 1), (47, 2), (45, 2), (45, 4), (43, 4), (43, 18), (49, 18), (49, 19), (57, 19), (57, 21), (69, 21)); mass(h, 3, 1, (69, 3), (61, 3), (61, 2), (48, 2), (48, 3), (46, 3), (46, 5), (44, 5), (44, 17), (50, 17), (50, 18), (58, 18), (58, 20), (69, 20))
h.settle(); h.wild &= h.ht > 0; h.sand &= h.ht == 0; h.wet |= (h.ht == 0) & ~h.sand
for x, y, w in ((25, 35, 3), (47, 35, 3), (24, 17, 2), (45, 16, 2)): h.flight(x, y, w, 2, 'chalk')
h.planks(50, 40, 52, 45, (50, 51, 52)); h.planks(21, 48, 22, 51, 'pier'); h.planks(19, 46, 52, 47, (33, 34, 35, 21, 22)); h.planks(33, 48, 35, 59, 'pier'); h.put('ferry', 36, 46)                                       # the Dovetail, alongside
# ---- the houses.  Every one's painted its own colour, so that whoever's in a boat can find their own door: that's the story, and nobody's ever repainted.  The yellow's the inn, the pink one's the lighthouse keeper's
for n, x, y in (('dp92', 53, 11),                                                                      # Larch's Tidewatch station, on the headland: a hall, and a glass room on a tower to watch the water from
                ('ap_pcred', 24, 14), ('gl_martblue', 46, 28), ('dp80', 11, 30), ('port_house', 22, 44), ('ap_row', 44, 43), ('dp64', 56, 37)): h.house(n, x, y)      # the Center, the Mart, the inn, the customs, the dockmaster, the ring
h.put('lighthouse', 3, 25); h.house('hg51', 14, 41); h.house('dp30', 40, 5); h.house('gl_shed', 32, 16); h.put('sh_small', 11, 10); h.put('sh_small', 19, 25); h.house('dp44', 55, 27); h.house('dp71', 63, 27); h.put('pf_anchor', 32, 29)
h.fence(31, 42, 35); h.rail(61, 34, 66, 39, gaps=((61, 36), (61, 37))); 
# ---- signs
for n, x, y in (('pf_signpost', 54, 37), ('pf_roadstone', 37, 46), ('pf_signpost', 35, 8), ('pf_signpost', 28, 33), ('pf_signpost', 27, 26), ('pf_morris', 38, 26), ('hb_barrels', 47, 43), ('pf_signpost', 43, 24),
                # the quay: what is landed, what is dried, what is sold
                ('hb_tubs', 31, 39), ('hb_fish', 35, 39), ('pf_p_net', 25, 39), ('pf_p_net', 27, 39), ('hb_boxes', 25, 43), ('pf_stall0', 37, 41), ('hb_crates4', 40, 38), ('sh_crates', 48, 38), ('hb_rope', 49, 45), ('hb_bollard0', 24, 47), ('hb_bollard0', 42, 47), ('hb_bollard0', 32, 50), ('hb_rope', 28, 43),
                ('hb_boat1', 23, 49), ('hb_boat3', 18, 50), ('hb_boat4', 28, 52), ('hb_boat2', 12, 48), ('hb_boat4', 56, 48), ('pf_p_net', 15, 47), ('hb_crane', 57, 43), ('hb_barrels', 54, 47), ('hb_post1', 20, 51),
                ('pf_lacearch', 7, 53), ('pf_seastack2', 24, 54), ('hb_buoy2', 27, 56),
                # the square and the street
                ('pf_stall1', 25, 30), ('pf_logbench', 39, 32), ('pf_logbench', 29, 31), ('gl_lamp', 24, 33), ('gl_lamp', 45, 33), ('gl_lamp', 40, 23), ('gl_lamp', 29, 23), ('gl_lamp', 40, 15), ('hb_cask', 48, 28), ('hb_tables', 16, 30), ('mn_trunk', 13, 33), ('hb_barrel2', 59, 27), ('hb_barrel2', 42, 28),
                # yards
                ('hb_washline', 11, 42), ('hb_barrel2', 18, 41), ('hb_washline', 49, 22), ('pf_well', 41, 19), ('pf_logbench', 19, 15), ('hb_crates4', 13, 8), ('hb_boxes', 18, 11), ('hb_barrel2', 20, 13), ('hb_rugline', 16, 13), ('pf_logbench', 47, 11),
                ('pf_stonebench', 5, 44), ('pf_beacon', 1, 46), ('hb_keg', 59, 8), ('pf_logbench', 57, 16), ('pf_sigpole', 58, 8)): h.put(n, x, y)
h.trees('tr_oak', (41, 12), (14, 24), (24, 21), (47, 20), (50, 19), (59, 21), (15, 33), (63, 41), (30, 9), (61, 9), (21, 33))
# ---- who lives here
L = h.life
L('PIDOVE', 30, 26, 'bolts', why='four in the square, until you walk across it'); L('PIDOVE', 31, 27, 'bolts', face='right', why='the second'); L('PIDOVE', 29, 28, 'bolts', face='left', why='the third'); L('PIDOVE', 32, 26, 'bolts', why='the fourth')
L('MACHOP', 43, 46, 'walks', [(48, 46)], face='right', why='carries along the quay'); L('CRAMORANT', 46, 44, face='right', why='next to the fish barrels, very still'); L('SLOWPOKE', 11, 35, 'sleeps', why='the inn has given up moving it')
L('WINGULL', 21, 50, face='down', why='on the little jetty'); L('WINGULL', 30, 50, 'flies', [(24, 55), (38, 48), (20, 49)], why='round the pier'); L('PELIPPER', 54, 51, 'flies', [(44, 40), (52, 32)], why='brings the Gale Post in to Orla'); L('MAGIKARP', 31, 57, 'swims', [(31, 53), (28, 57)], why='the one Odo keeps throwing back')
L('BUIZEL', 26, 50, 'swims', [(26, 54), (18, 53)], why='in and out of the boats'); L('KRABBY', 15, 49, 'walks', [(11, 49)], face='left', why='under the nets, waiting'); L('TYROGUE', 63, 36, face='right', why='sparring'); L('MACHOP', 64, 36, face='left', why='sparring with it')
L('SMEARGLE', 58, 11, face='left', why='has started on the side of the station and nobody has noticed yet'); L('SKITTY', 46, 10, face='up', why='comes for the lute'); L('PICHU', 47, 9, face='left', why='so does this'); L('GOSSIFLEUR', 58, 13, face='down', why='in the specimen beds, asleep or a specimen'); L('CHANSEY', 22, 16, face='down', why='out of the Center for some air'); L('LILLIPUP', 42, 32, face='left', why='with the woman with the crate, hoping'); L('MARILL', 33, 26, face='down', why='wants a turn at the rope')
L('WINGULL', 3, 47, face='right', why='on the point'); L('SENTRET', 33, 9, 'bolts', why='in the hedge by the lane (not a Skwovet: the town is looking for one)')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
