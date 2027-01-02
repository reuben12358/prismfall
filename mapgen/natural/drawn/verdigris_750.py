"""Verdigris (750).  The idea: a border you can see.  It comes down through the middle of the town and you could put a foot either side of it.  West of it is Elowen's: trodden earth, timber, blossom,
and a brook that goes where it likes.  East of it is Zenith's: laid stone, copper roofs, black pines, and the other water, off the copper, green, in a cut as straight as a rule.
THE BIG THING  The two waters.  The clear one wanders in from the woods; the green one comes down the copper mountain and through the town in one line, turns one corner, and they go out together.
Small places: the fountain that stands on the line, half of it on stone and half on turf; the rack where new bells are hung in the spray to go green; the chandler's garden by the brook; the works' yard,
where new copper is laid out in the rain in rows and goes bright, then brown, then green, under a pylon that the lightning likes.
BUILT OF (Briar, 2027-01-02): the same house, both sides.  Same round door, same timber, same carpenter.  Then Elowen puts a roof of wood tiles on it and Zenith bends a sheet of copper over it, and each side thinks the other's is the
one that'll leak.  So you can read the east side like a clock: the smelter's went on last month and it's still the colour of a new coin; the brick house's has gone red; the big house and the Guildhall are as green as the water.
ITS OWN BUILDING: the Guildhall, the oldest copper in the town, at the head of the stairs with the green fall beside it; and the works, with its crest over an arch you could drive a cart through.
Roof colour is age: bright copper, brown, green.  0 the market and the lower town, 2 the upper street, 3 and up the copper mountain."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 58, '#')
# ---- whose wood: blossom on Elowen's side, black pine on Zenith's
d.area('Z', (37, -1), (73, -1), (73, 59), (36, 59), (36, 30))
# ---- the upper street and what's behind it
d.area('.', (2, 5), (8, 4), (14, 8), (20, 9), (30, 9), (32, 5), (38, 5), (43, 8), (55, 8), (56, 17), (52, 23), (40, 24), (26, 24), (14, 23), (10, 19), (7, 12), (2, 9))
# ---- the market, gate to gate
d.area('.', (-1, 25), (8, 21), (16, 23), (26, 24), (40, 24), (56, 23), (66, 24), (73, 25), (73, 37), (60, 37), (44, 37), (36, 40), (24, 40), (10, 37), (-1, 36))
# ---- the lower town, a street of it either side of the water
d.area('.', (7, 34), (17, 36), (24, 38), (34, 38), (36, 54), (20, 54), (11, 53), (8, 46)); d.area('.', (36, 37), (52, 36), (54, 41), (65, 33), (67, 35), (67, 50), (62, 54), (36, 54)); d.area('.', (50, 33), (67, 33), (67, 51), (50, 51)); d.area('.', (68.5, 25), (73, 25), (73, 54), (68.5, 54)); d.area('.', (54, 49), (70, 49), (70, 54), (54, 54))
# ---- blossom comes in where Elowen's hasn't built; and what Zenith plants, it plants in a line
d.area('#', (17, 39), (24, 41), (33, 41), (33, 43), (25, 44), (22, 44), (15, 42)); d.area('#', (23, 6), (30, 5), (30, 9), (23, 9)); d.area('#', (4, 32), (8, 33), (8, 37), (4, 37))
# ---- the clear water, and the green
d.run('~', 3, (21, -3), (21, 24), (18.5, 29), (20, 33), (25, 38), (35, 38)); d.run('%', 3, (41, -3), (41, 38), (35, 38)); d.area('~', (34, 39), (38, 39), (38, 59), (34, 59)); d.area('%', (36, 37), (38, 37), (38, 44), (36, 42))
W = '~%'
# ---- gravel, where Zenith hasn't got round to paving it
d.area('+', (43, 22), (73, 22), (73, 29), (43, 29), on='.'); d.area('+', (43, 5), (56, 5), (58, 20), (43, 20), on='.'); d.area('+', (43, 33), (66, 33), (66, 51), (38, 51), (38, 40), (43, 39), on='.'); d.area('.', (54, 15), (59, 15), (59, 17), (54, 17)); d.area('+', (54, 15), (59, 15), (59, 17), (54, 17), on='.')
# ---- earth
d.run('_', 3, (-3, 30), (10, 30), (22, 30), (34, 30), off=W); d.area('_', (27, 25), (35, 25), (35, 34), (30, 34), (27, 31), off=W); d.run('_', 3, (12, 18), (34, 18), off=W); d.run('_', 3, (26.5, 17), (26.5, 28), off=W); d.run('_', 2, (34, 18), (34, 13), (35, 10), off=W); d.run('_', 2, (13, 18), (11, 12), (6, 8), off=W)
d.run('_', 2, (12, 31), (11, 38), (13, 45), (16, 51), (34, 51), off=W); d.run('_', 2, (10, 26), (11, 30), off=W)
# ---- stone
d.area('=', (35, 17), (55, 17), (55, 20), (35, 20), off=W); d.area('=', (35, 25), (40, 25), (40, 34), (35, 34), off=W); d.area('=', (35, 29), (73, 29), (73, 33), (35, 33), off=W); d.area('=', (47, 19), (50, 19), (50, 53), (47, 53), off=W); d.area('=', (69, 25), (73, 25), (73, 54), (69, 54), off=W); d.area('=', (38, 51), (73, 51), (73, 53), (38, 53), off=W)
COVER = d.text()
KEY = {}
h = Sketch(72, 58, 63, RED, "0-57| 0", COVER, KEY, wood=['nt_blossom', 'nt_tree_pink', 'nt_blossom'], wood2={'Z': ['nt_dpine_sh', 'nt_pine_sh', 'nt_dpine_sh']}, water=('auto', 'Stream', 'pf'), roads=[('auto', 'DirtDark', 'rejuvenation'), ('street', 'slate'), ('auto', 'Gravel Spring', 'pf')], steps='stone')
edge(h, 2, (0, 18), (6, 19), (11, 21), (18, 21), (31, 21), (37, 20), (44, 20), (53, 21), (57, 22), (64, 20)); edge(h, 1, (0, 19), (5, 20), (10, 22), (18, 22), (30, 22), (37, 21), (45, 21), (52, 22), (56, 23), (65, 21))
h.level(3, (30, 54, 5), (55, 58, 14), (59, 71, 17)); h.level(4, (31, 55, 4), (56, 60, 11), (61, 71, 15)); h.level(5, (33, 56, 3), (57, 62, 9), (63, 71, 12)); h.level(6, (34, 57, 2), (58, 64, 7), (65, 71, 10)); h.level(7, (36, 58, 1), (59, 66, 5), (67, 71, 8)); h.level(8, (37, 60, 0), (61, 71, 3))
h.ridges = True; h.settle(); h.rocky |= h.ht > 2; h.wild &= h.ht <= 2; h.others = [(m & (h.ht <= 2), v) for m, v in h.others]
h.flight(25, 21, 3, 2, 'red'); h.flight(47, 20, 3, 2, 'red')
# ---- over the clear water, planks; over the green, stone, with an iron rail
h.planks(19, 17, 23, 19, 'pier'); h.planks(16, 29, 22, 31, 'pier'); h.planks(33, 51, 38, 52, 'pier')
T = K.P1
for y0, y1 in ((17, 19), (29, 32)):
    h.clear(39, y0 - 1, 43, y1 + 1)
    for x in (39, 40, 41, 42, 43): h.raws += [(z, x, y, T('sb_m') if z == 0 else 0) for y in range(y0, y1 + 1) for z in (0, 1, 2)] + [(2, x, y, T('qy_rail_m')) for y in (y0 - 1, y1 + 1) if 40 <= x <= 42 and y != 20]
# ---- Elowen's houses: the chandler's by the brook, the townhouse, the seedsman's; and the inventor's shed, a long way from anybody it might fall on
h.house('mm20', 15, 16); h.house('mm20', 19, 49); h.house('mm18', 30, 50); h.put('gl_shed', 1, 1)
# ---- the Center, on neither side
h.house('ap_pcred', 26, 16)
# ---- Zenith's: the Guildhall, the smelter's forge, the big house and the brick one
h.house('mm231', 48, 16); h.house('mm232', 54, 28); h.house('mm231', 42, 49); h.house('mo9', 51, 50)
WAIVE = ((26, 15), (25, 16), (27, 16))                                            # the Center's front wall: its door is the same square, the house comes a row further out than the old one
# ---- the bell
h.put('vb_bell', 29, 16)
# ---- new bells in the spray, going green
h.put('vb_rack', 35, 12)
# ---- the square: the fountain has a foot on either side
h.put('pf_fountain', 33, 25); h.put('pf_roadstone', 31, 26)
for n, x, y in (('pf_stall2', 29, 23), ('pf_stall1', 36, 23), ('pf_stall0', 9, 23), ('pf_logbench', 28, 33), ('pf_stonebench', 37, 33)): h.put(n, x, y)
# ---- what the two sides put outside.  The chandler: mint and may, and hives for the wax
h.tile('hb_keg', (7, 14), (8, 14), (9, 14)); h.tile('nt_fern0', (7, 16), (8, 16), (9, 16)); F = [4939, 4941, 5639]; h.tile(F[0], (7, 17), (8, 17), (9, 17)); h.tile(F[2], (19, 12), (19, 13)); h.tile(F[1], (19, 14), (19, 15))
# the inventor: what didn't work
h.put('lm_gen', 6, 5); h.tile('lm_junk2', (3, 8)); h.tile('lm_junk0', (2, 9)); h.tile('lm_junk1', (8, 6))
# the brewer: five years of it, in the shade behind the Center
for n, x, y in (('hb_cask', 30, 10), ('hb_cask', 31, 10), ('hb_cask', 32, 10), ('nt_stump', 36, 7)): h.put(n, x, y)
# a garden along the brook, that bends where the brook does
h.tile(F[0], (22, 33), (23, 33), (24, 34), (25, 34)); h.tile(F[1], (24, 33), (25, 33), (26, 34), (27, 34)); h.tile(F[2], (26, 35), (27, 35), (28, 35), (29, 35), (30, 35)); h.tile('nt_fern0', (28, 34), (29, 34), (31, 35), (32, 35))
# between the townhouse and the seedsman's: a well, a line of washing, and the copper-smith's boxes
for n, x, y in (('pf_well', 24, 46), ('hb_barrel', 23, 48)): h.put(n, x, y)
# ---- Zenith's side: wire on the drum, ore by the forge, rain in a barrel
for n, x, y in (('gw_spool', 58, 26), ('gw_spool', 60, 26), ('gw_spool', 59, 24), ('gw_spool', 52, 10), ('gw_spool', 52, 13), ('hb_boxes', 43, 15), ('hb_barrel', 38, 48), ('hb_barrel', 46, 47), ('mn_tea', 45, 50), ('lm_arclamp', 44, 26)): h.put(n, x, y)
# the copper works, its back to the avenue: the chimney, the hoist over the pit where the bells are cast, and what came out of the last one
h.put('dp38', 51, 36)
for n, x, y in (('hb_crane', 55, 44), ('hb_tables', 51, 43), ('hb_barrel', 58, 42)): h.put(n, x, y)
h.tile('cv_hole', (57, 48)); h.tile('nt_rocks_s0', (56, 49)); h.tile('E_rock0', (58, 49), (55, 49)); h.tile('hb_keg', (54, 48), (54, 49))
# the sheet yard: a row for this month's, a row for last year's, a row for the ones that are done
for y, t in ((36, 'dy_y15'), (38, 'dy_r15'), (40, 'mix_g80')):
    for x in (60, 61, 63, 64): y == 38 and h.tile('dy_y15', (x, y)); h.tile(t, (x, y))
h.tile('gd_sheen2', (60, 36), (64, 36), (61, 36)); h.tile('qy_rail_w', (60, 42)); h.tile('qy_rail_m', (61, 42), (62, 42), (63, 42)); h.tile('qy_rail_e', (64, 42)); h.put('wr_rack', 65, 37)
# the pylon in the corner.  The other two are lit
h.put('lm_pylon_off', 60, 43); h.tile('wr_ember0', (62, 46), (58, 45)); h.tile('wr_ember1', (61, 48), (59, 47)); h.tile('lm_cable_h', (62, 45), (63, 45)); h.put('lm_gen', 63, 47); h.tile('lm_junk0', (65, 49))
for y in (26, 36): h.clear(66, y, 67, y + 3); h.put('lm_pylon', 66, y)
# ore, off the mountain, on rails to the back of the Guildhall
h.put('pf_minemouth', 55, 12); h.tile('cv_rail_v', (56, 15)); h.tile('cv_rail_nw', (56, 16)); h.tile('cv_rail_h', (55, 16), (54, 16)); h.tile('cv_cart', (55, 15)); h.tile('E_rock0', (58, 15)); h.tile('nt_rocks_s0', (57, 16))
# the wheel under the green fall; it runs the lamps on this side and nothing on the other
h.put('eb_wheel1', 40, 23); h.put('lm_gen', 43, 24); h.tile('lm_cable_h', (45, 25))
# behind the big house: a garden with corners to it, and a line where nobody at the front can see
for n, x, y in (('lm_topiary', 43, 34), ('lm_topiary', 46, 34), ('lm_topiary', 43, 37), ('lm_topiary', 46, 37), ('pf_stonebench', 44, 36), ('hb_washline', 44, 39)): h.put(n, x, y)
# the avenue, by the gate
for n, x, y in (('lm_arclamp', 68, 23), ('lm_arclamp', 68, 47), ('lm_planter', 67, 33), ('lm_planter', 67, 50)): h.put(n, x, y)
# ---- lanterns on the earth side, by the water
for n, x, y in (('pf_lantern', 23, 26), ('pf_lantern', 25, 50), ('pf_signpost', 7, 25), ('pf_signpost', 64, 25), ('hb_boxes', 12, 23)): h.put(n, x, y)
for n, x, y in (('nt_blossom', 3, 25), ('nt_blossom', 13, 25), ('nt_tree_pink', 1, 23), ('nt_blossom', 14, 33), ('nt_tree_pink', 17, 35), ('nt_blossom', 14, 37), ('nt_blossom', 19, 52), ('nt_tree_pink', 13, 53), ('nt_blossom', 31, 7), ('nt_tree_pink', 16, 41), ('nt_blossom', 15, 45),
                ('nt_dpine_sh', 51, 34), ('nt_dpine_sh', 54, 34), ('nt_dpine_sh', 57, 34), ('nt_dpine_sh', 60, 34), ('nt_dpine_sh', 63, 34)): h.tree(n, x, y)
for n, x, y in (('nt_reed1', 19, 34), ('nt_reed1', 24, 38), ('nt_reed1', 22, 8), ('nt_reed1', 20, 11)): h.put(n, x, y)
# ---- who lives on which side
h.life('CUTIEFLY', 10, 13, 'flies', path=[(14, 13), (14, 8), (10, 8)], why="works for the chandler, and is paid in may")
h.life('BUDEW', 10, 16, 'stands', face='down', why='in the mint, where it was planted, it says')
h.life('BUDEW', 13, 9, 'grazes', face='right', why='was planted too, and has got out')
h.life('WOOPER', 24, 37, 'swims', path=[(31, 37)], face='right', why='in the clear water; goes down as far as where it turns green, and back')
h.life('CLODSIRE', 41, 35, 'swims', path=[(41, 38), (37, 38)], face='down', why='in the green water; comes up as far as where it turns clear, and stops to talk')
h.life('CHINGLING', 38, 15, 'stands', face='left', why='under the new bells, learning the note')
h.life('PIDOVE', 30, 32, 'bolts', face='right', why='after crumbs on the earth side')
h.life('PIDOVE', 32, 33, 'bolts', face='right', why='after the same crumbs')
h.life('PIDOVE', 38, 34, 'grazes', face='left', why='after crumbs on the stone side, where they are easier to see')
h.life('CUFANT', 49, 31, 'walks', path=[(49, 24)], face='up', why='carries copper to the forge, a trunkful at a time')
h.life('MACHOP', 58, 48, 'stands', face='left', why='on the rope of the hoist, waiting for the shout')
h.life('KLINK', 62, 39, 'flies', path=[(62, 35), (65, 35), (65, 39)], why='goes round the sheets, turning; nobody has told it that it is not helping')
h.life('JOLTIK', 62, 28, 'sleeps', face='left', why='under the wire drum, full')
h.life('PURRLOIN', 40, 50, 'sleeps', face='right', why='on the big house step; the notice on the door is about it as far as it knows')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
