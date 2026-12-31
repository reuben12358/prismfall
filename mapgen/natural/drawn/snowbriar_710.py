"""Snowbriar (710).
What you'd tell a friend: there's a fireplace in the middle of the village with no house round it.  The hedge is the walls.
The one big thing: the briar.  Two rings of it, taller than you and in flower in the snow, and the ways in are on opposite sides, so that the wind gets lost.
What they live on: people who can't get any further tonight.
What's hung out: rugs.  Everybody who comes in is given one, and it's hung by the fire for the next.
Where everyone passes: the gate, where you pick up a log, and the fire, where you put it down.
What's behind the houses: hedge.
Where it gives up: outside the hedge.  It's trees from there, and some of them are watching.
Small places: the hearth; the pond; the byre; the king's lodge, with the one dog still on duty; the trappers' corner and its Abomasnow; the woodyard.
Heights: 0 the hollow with the fire in it, 3 the terrace."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1

d = Canvas(76, 60, '#')
d.area('.', (4, 19), (8, 11), (15, 6), (34, 5), (52, 5), (63, 8), (69, 13), (71, 20), (73, 27), (78, 27), (78, 34), (73, 34), (71, 43), (65, 50), (53, 56), (36, 57), (21, 56), (10, 52), (4, 45), (3, 30))
# ---- the briar.  The outer ring, open to the east; the inner one, open to the west, with a gap in the south for whoever's going skating; and a few pieces between one yard and the next
Q = lambda w, *p: d.run('q', w, *p)
Q(4, (72, 25), (71, 19), (69, 13), (63, 8.5), (52, 5.5), (34, 5), (17, 6), (9, 10.5), (5, 18), (4, 27), (4, 37), (5, 45), (11, 52), (22, 56), (36, 57), (53, 56), (65, 50), (71, 42), (72, 36))
Q(4, (10, 11.5), (16, 8), (25, 6)); Q(4, (56, 7), (64, 11), (68, 16)); Q(4, (6, 30), (6, 36)); Q(4, (12, 50), (19, 54), (27, 55)); Q(4, (58, 53), (66, 47), (70, 39)); Q(6, (70, 21), (71, 23)); Q(6, (70, 37), (71, 40))
Q(4, (53, 25), (55, 26), (55, 32), (54, 36), (50, 38.5), (49, 39)); Q(4, (41, 39), (31, 38.5), (28, 37), (26, 35)); Q(4, (50, 24), (54, 25)); Q(4, (30, 40), (38, 40)); Q(4, (27, 24), (25, 26), (25, 27))
Q(3, (34.5, 7), (34.5, 13)); Q(4, (35, 7), (35, 10)); Q(3, (45.5, 7), (45.5, 13)); Q(3, (6, 39.5), (17, 39.5)); Q(3, (70, 46), (62, 47))
# ---- trodden
M = lambda w, *p: d.run('_', w, *p, on='.')
M(5, (78, 30.5), (69, 30.5)); M(4, (70, 30), (59, 30)); M(3, (61.5, 30), (61.5, 17)); M(3, (62, 17), (50, 17.5), (30, 17.5), (15, 17)); M(3, (21.5, 17), (21.5, 38), (22, 44), (25, 48), (31, 49), (34, 52), (44, 53), (54, 51), (59, 45), (59.5, 30)); M(4, (20, 31), (30, 31)); M(2, (16, 32), (20, 32)); M(2, (14, 48), (24, 48)); M(2, (63, 42), (58, 43)); M(3, (45, 34), (45, 44))
# ---- the hall's floor: stone, because the snow won't lie there; and the pond
d.area('=', (28, 24), (51, 24), (52, 27), (52, 33), (50, 36), (31, 36), (28, 34), on='._q'); d.area('~', (35, 45), (39, 43), (48, 43), (50, 45), (48, 49), (43, 51), (37, 50), (33, 48), on='._')
COVER = d.text()
KEY = {}
WAIVE = {(26, 15), (25, 16), (27, 16)}                                                         # the Center's own front wall: the old picture of it had a hole there
h = Sketch(76, 60, 52, rock('slate'), "0-59| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow', 'x_pine_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf'), ('street', 'warm')], steps='slate', shade='s', hedge='snow', ground=10395)
for i in range(3): edge(h, 3 - i, (0, 21 + i), (10 + i, 20 + i), (17 + i, 19 + i), (58 + i, 18 + i), (69 + i, 16 + i))
h.settle(); h.wild &= np.isin(h.ht, (0, 3))
h.flight(20, 19, 3, 3, 'slate'); h.flight(60, 18, 3, 3, 'slate')
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
# ---- the hedge is planted three deep: a bush to every two squares, another lot in the gaps, and dark behind them
FACE = np.zeros((60, 76), bool)
for x, y in h.roles(): FACE[y, x] = True
for a, b, w, n, _ in h.flights: FACE[b - 1:b + n + 1, a:a + w] = True
hedge = (h.c == 'q') & ~FACE; h.wild &= ~hedge; full = np.zeros((60, 76), bool)
BUSH = [[[max(int(K.STAMPS['nt_azalea%d' % n]['layers'][k][j][i]) for k in range(3)) for i in (0, 1)] for j in (0, 1)] for n in range(3)]
for z, ox, oy in ((1, 0, 0), (2, 1, 1)):
    for y in range(oy, 59, 2):
        for x in range(ox, 75, 2):
            if hedge[y:y + 2, x:x + 2].all(): full[y:y + 2, x:x + 2] = True; h.raws += [(z, x + i, y + j, BUSH[(x // 2 * 3 + y // 2 * 5) % 7 % 3][j][i]) for i in (0, 1) for j in (0, 1)]
h.raws += [(0, int(x), int(y), P('wf_g00')) for y, x in np.argwhere(ND.binary_erosion(np.pad(full, 1, mode='edge'), np.ones((3, 3)))[1:-1, 1:-1])]
for q in (('ch_chalet_pc', 26, 16), ('ch_chalet_a', 40, 15), ('wb_inn', 54, 16), ('wb_hut', 15, 15), ('ch_chalet_b', 15, 31), ('ch_chalet_c', 63, 41), ('kf_aframe', 14, 47)): h.house(*q)
# ---- the hearth.  There was a hall round it once, and this is the wall that had the fire in it
for x in range(29, 52): h.raws += [(1, x, 22, P('cw_top')), (1, x, 23, P('cw_face')), (1, x, 24, P('cw_base'))]
h.raws += [(1, x, y, P('cw_top' if y == 19 else 'cw_face')) for x in (41, 42, 43) for y in (19, 20, 21, 22, 23)]; put(('fw_smoke_w', 42, 17), ('mn_fire_lit', 41, 24))
h.planks(33, 26, 48, 33, 'pier')
for y in range(27, 32):
    for x in range(39, 46): T('mn_rugR_' + (('n' if y == 27 else 's' if y == 31 else '') + ('w' if x == 39 else 'e' if x == 45 else '') or 'c'), (x, y))
put(('mn_sofa_up', 41, 31), ('mn_books2', 45, 24), ('mn_clock', 39, 24), ('mn_books', 47, 24), ('mn_coat', 48, 24), ('hb_rugline', 48, 27), ('hb_rugline2', 48, 30), ('pf_logbench', 35, 32), ('pf_logbench', 46, 33))
T('mn_chairR_right', (39, 28)); T('mn_chairR_left', (45, 29)); T('mn_rocking', (45, 27)); T('mn_table_s', (46, 28)); T('mn_tea', (46, 29)) ; T('nr_wall_v', (28, 27), (28, 28), (51, 28), (51, 29)); T('nr_wall_m', (47, 35), (48, 35), (32, 35), (33, 35))
put(('fw_wood', 36, 27), ('fw_wood', 36, 28), ('pf_signpost', 36, 34), ('pf_wlamp', 29, 32), ('pf_wlamp', 29, 26))
# ---- the gate: a stack either side of it, and everybody takes one in
put(('fw_wood', 71, 28), ('fw_wood', 69, 28), ('fw_wood', 71, 33), ('fw_wood', 69, 33), ('pf_signpost', 66, 26), ('fw_ban_e', 68, 27), ('fw_ban_i', 68, 32), ('fw_sled', 63, 34), ('fw_sled', 63, 28), ('hb_boxes', 58, 33), ('pf_wlamp', 65, 31))
# ---- the terrace: the tally board, the lodge with both crowns' flags on it, the one with the skates outside
put(('pf_signpost', 32, 16), ('pf_pcsign', 30, 15), ('fw_ban_e', 50, 16), ('fw_ban_i', 58, 16), ('fw_wood', 61, 15), ('fw_wood', 61, 14), ('hb_barrel', 60, 16), ('fw_wood', 36, 15), ('hb_barrel2', 44, 15), ('pf_logbench', 43, 16), ('gw_rack', 18, 14), ('hb_barrel', 12, 15), ('fw_wood', 11, 14), ('fw_sled', 18, 17), ('hb_cask', 13, 15))
# ---- the woodyard
put(('nt_stump_big', 8, 28), ('nt_log', 10, 34), ('nt_log', 12, 35), ('nt_log', 10, 36), ('fw_wood', 18, 28), ('fw_wood', 18, 27), ('fw_wood', 18, 29), ('fw_wood', 8, 33), ('hb_shed', 8, 24), ('fw_sled', 13, 33), ('fw_wood', 11, 25), ('fw_wood', 11, 26))
# ---- the trappers' corner
put(('hb_washline', 17, 44), ('wr_rack', 17, 46), ('hb_rugline', 26, 45), ('fw_wood', 23, 49), ('fw_wood', 23, 50), ('fw_wood', 24, 51), ('hb_barrel', 11, 43), ('fw_skull', 19, 51)); T('wr_firering', (20, 48))
# ---- the byre, the pond
put(('pf_hayrick', 64, 43), ('hb_barrel', 59, 41), ('hb_keg', 60, 42), ('pf_logbench', 47, 42), ('pf_logbench', 31, 46), ('pf_wlamp', 34, 42), ('pf_wlamp', 51, 48)); T('fw_pal_h', (60, 46), (61, 46), (62, 46)) ; T('fw_crack1', (40, 46), (45, 48)); T('fw_crack2', (37, 48), (46, 45)); T('fw_hole_t', (48, 46))
T('fw_tracks0', (12, 20), (56, 21), (24, 46), (50, 20)); T('fw_tracks1', (9, 38), (66, 23), (57, 39)); T('fw_drift0', (22, 10), (39, 8), (65, 26), (28, 44), (55, 47)); T('fw_drift1', (6, 42), (30, 8), (59, 11), (44, 41), (12, 38)); T('fw_icy0', (23, 25), (58, 22)); T('fw_icy1', (18, 24), (34, 42))
for n, x, y in (('x_pine_snow', 31, 8), ('x_pine_snow', 48, 8), ('x_pine_snow', 20, 10), ('x_pine_snow', 60, 11), ('x_pine_snow', 21, 13), ('x_pine_snow', 24, 21), ('x_pine_snow', 26, 22), ('x_tree_snow', 56, 21), ('x_pine_snow', 64, 24), ('x_pine_snow', 65, 22), ('x_pine_snow', 9, 41), ('x_pine_snow', 28, 52), ('x_pine_snow', 30, 53), ('x_pine_snow', 62, 34), ('x_pine_snow', 59, 37), ('x_pine_snow', 17, 24), ('x_pine_snow', 24, 41), ('x_pine_snow', 56, 47), ('x_pine_snow', 53, 39)): h.tree(n, x, y)
# ---- who's here
L = h.life
L('PURUGLY', 41, 27, 'sleeps', face='right', why='on the hearthrug, in the middle, every day since before there wasn\'t a house')
L('INDEEDEE', 47, 26, 'stands', face='left', why='takes your coat and gives you a rug, and at the end of the week it always comes out right')
L('CYNDAQUIL', 38, 28, 'walks', [(40, 27)], face='right', why='a stick at a time, from the stack to the fire'); L('TEDDIURSA', 44, 30, 'stands', face='up', why='doing its back now')
L('MACHOKE', 21, 35, 'walks', [(22, 45), (25, 48), (34, 52), (44, 53), (54, 51), (59, 44), (60, 34), (66, 31)], face='down', why='from the woodyard to the gate, so that there\'s always something to carry in')
L('BIBAREL', 9, 36, 'stands', face='right', why='saws. It doesn\'t need a saw'); L('SKWOVET', 14, 25, 'bolts', face='left', why='there was a nut in that one')
L('EISCUE', 36, 47, 'stands', face='right', why='in goal'); L('SPHEAL', 41, 47, 'walks', [(46, 47), (43, 45)], face='right', why='the puck. It volunteered'); L('CUBCHOO', 47, 46, 'stands', face='left', why='has been told it can\'t use its nose')
L('SNOVER', 24, 47, 'stands', face='left', why='the Abomasnow\'s eldest'); L('SNOVER', 21, 50, 'grazes', why='and the other one'); L('MIGHTYENA', 15, 49, 'sleeps', face='right', why='the trapper\'s, across his doorstep')
L('GOGOAT', 61, 44, 'stands', face='right', why='at the hay'); L('SKIDDO', 60, 44, 'stands', face='right', why='waiting for it to finish with the hay')
L('FURFROU', 52, 18, 'sleeps', face='right', why='on duty at the king\'s lodge. Nobody\'s come since its grandmother\'s time, and she had the same step')
L('DELIBIRD', 28, 18, 'stands', face='left', why='in to get warm, and has forgotten which house was next')
L('SWINUB', 57, 23, 'grazes', why='after something under the snow')
R_ = 'goes round the whole hedge once a day, and that\'s why it\'s in flower'
L('FLOETTE_4', 18, 7, 'flies', [(34, 5), (52, 6), (64, 10), (70, 20), (71, 38), (64, 50), (48, 56), (30, 56), (12, 51), (5, 40), (4, 26), (9, 12)], face='right', why=R_); L('RIBOMBEE', 14, 9, 'flies', [(34, 6), (52, 5), (64, 9), (71, 20), (70, 38), (64, 51), (48, 55), (30, 57), (12, 50), (4, 40), (5, 26), (9, 13)], face='right', why='follows on behind')
L('SAWSBUCK_3', 24, 3, 'stands', face='down', why='comes out of the wood as far as the hedge and looks at the fire over the top')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
