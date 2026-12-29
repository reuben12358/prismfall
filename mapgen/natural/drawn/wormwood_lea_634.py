"""Wormwood Lea (634).
1. What you'd tell a friend: the river can't make up its mind there.  It turns round and comes back so many times that you cross it three times and it's always the same water.  The prettiest pool on it is
   the one nothing drinks from.
2. The big thing: the Leach, in flat country, in one great loop that nearly closes.  It comes in at the top, swings all the way to the west round a tongue of meadow, comes back, and goes out at the
   bottom.  Below it lies the loop before, that it cut off and left behind: a horseshoe of still water, and that's the pretty one.
3. Who lives here: Bouffalant that come to stand in the flash; sheep up on the chalk with a Stoutland across the top of the steps, so that none of them goes down to drink; Surskit on the moons; a Wooper
   and a Quagsire who have the warm place under the pipe and think it's the best on the river.
4. The small places: the stills, with the wormwood in rows; the creek, brass yellow until it gets to Juno's moss and clear after it; the horseshoe, in rings of colour round three dead trees, where a
   Gogoat stands between its kid and the water and a Psyduck has had one mouthful; the grille in the bank with the first blue on the Leach coming out of it.
Heights: 0 the lea, 3 the chalk down in the corner, the only dry ground there is."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(76, 54, '#'); A = d.area; R = d.run
# ---- the meadows, cut out of the trees
A('.', (32, -1), (76, -1), (76, 25), (72, 27), (71, 33), (71, 38), (67, 43), (62, 46), (60, 51), (55, 55), (30, 55), (10, 55), (8, 49), (3, 46), (-1, 46), (-1, 38), (4, 38), (9, 34), (5, 31), (5, 18), (9, 13), (10, 7), (17, 5), (24, 6), (29, 9), (32, 8))
# ---- the river, five wide and never straight
R('~', 5, (55, -4), (53, 3), (49, 8), (47, 13), (46.5, 17), (41, 20), (35, 20), (28, 19), (21, 20), (16.5, 22.5), (14.5, 26), (15.5, 32), (20, 35.5), (27, 37), (34, 36.5), (43, 36.5), (48, 35), (52, 36), (53.5, 40), (49.4, 43), (49, 48), (46, 58))
# ---- the horseshoe it left behind when it cut through
R('~', 4, (16, 58), (12, 51), (15, 47), (21, 46), (27, 47), (29, 51), (26, 58))
# ---- and where it lay before that: thin moons of water, one inside the other
R('~', 2, (24, 30), (28, 31), (32, 30.5)); R('~', 2, (58, 26), (62, 31), (63, 36), (62, 41), (59, 45)); R('~', 2, (64, 25), (67, 30), (68, 36)); R('~', 2, (9, 18), (7, 23), (7, 29))
A('~', (43, 26), (47, 24), (52, 25), (53, 28), (49, 31), (43, 30), (41, 28))                                                                                             # the flash, that comes and goes with the rain
# ---- the ground it wets
W = lambda *p: A('=', *p, on='.')
W((38, 25), (45, 22), (54, 23), (56, 28), (51, 33), (41, 33)); W((57, 28), (59, 28), (61, 34), (60, 42), (57, 42)); W((63, 28), (66, 31), (67, 38), (64, 42)); W((8, 44), (30, 43), (34, 48), (32, 55), (8, 55)); W((8, 20), (13, 18), (12, 30), (8, 30)); W((18, 28), (33, 28), (33, 33), (20, 33))
# ---- the road
R('_', 5, (38, -3), (38, 11)); R('_', 4, (38, 10), (36, 15), (36, 28), (34, 32), (34, 40), (37, 45), (38, 57), off='~'); R('_', 3, (38, 13), (42, 14), (52, 14.5), (57, 18), (64, 20), (78, 20), off='~')
R('_', 3, (-3, 42), (10, 42), (22, 42), (34, 42), off='~'); R('_', 2, (37, 9), (31, 11), (26, 16), (17, 16), off='~'); R('_', 2, (67, 20), (67, 14), off='~')
# ---- what grows.  Wormwood's the silver one: it stands wherever the water has been
G = lambda k, *p: A(k, *p, on='.=')
G('w', (17, 24), (22, 24), (21, 26), (17, 28)); G('w', (18, 33), (25, 33), (32, 33), (31, 35), (24, 35), (20, 34)); G('w', (59, 30), (61, 32), (62, 37), (60, 37)); G('w', (65, 29), (67, 32), (67, 39), (64, 39), (65, 34)); G('w', (9, 20), (12, 19), (12, 23), (10, 27), (11, 32), (8, 33)); G('w', (41, 40), (50, 40), (47, 44), (44, 46), (41, 44))
G('v', (38, 23), (47, 22), (43, 25), (40, 27), (38, 28)); G('v', (50, 30), (55, 26), (56, 32), (52, 33), (47, 33)); G('g', (44, -1), (51, -1), (50, 3), (47, 6), (45, 11), (42, 11), (43, 6), (45, 3)); G('"', (41, 1), (44, 0), (44, 4), (42, 7), (41, 7)); G('g', (28, 13), (34, 13), (33, 16), (27, 16)); G('g', (71, 22), (76, 22), (76, 25), (72, 26), (69, 25))
G('p', (17, 50), (25, 50), (26, 55), (17, 55)); G('p', (31, 44), (33, 44), (35, 48), (35, 53), (32, 53)); G('p', (8, 45), (12, 45), (10, 49), (9, 52)); G('"', (57, 47), (60, 46), (59, 51), (55, 53), (54, 50)); G('"', (10, 34), (14, 35), (18, 38), (14, 39), (8, 38)); G('"', (23, 23), (32, 22), (32, 25), (24, 25)); G('"', (55, 22), (62, 22), (66, 25), (58, 25)) 
A('#', (70, -1), (76, -1), (76, 9), (74, 8), (72, 3)); G('"', (62, -1), (70, -1), (71, 3), (66, 2), (62, 2)); G('g', (69, 6), (72, 6), (76, 11), (76, 13), (71, 11))
for y in (8, 10): d.g[y, 19:29] = 'w'                                                                                                                                   # the still-keeper's, in rows
d.g[45:47, 12] = '~'
COVER = d.text()
KEY = dict(w='tg_ash', p='tg_pink', v='tg_violet', g='tg_gold')
h = Sketch(76, 54, 53, rock('chalk'), "0-53| 0", COVER, KEY, wood=['tr_teal', 'nt_round_sh', 'tr_teal'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation'), ('patch', 'cs_wet_')], steps='chalk')
h.ridges = True
# ---- the down: chalk, and short grass on it.  The river has eaten into the end of it
mass(h, 0, 3, (60, -4), (80, -4), (80, 17), (72, 16), (69, 15), (55, 15), (53, 12), (55, 8), (58, 4)); mass(h, 0, 1, (52, 45), (57, 45), (57, 48), (52, 48)); h.settle(); h.flight(66, 12, 3, 3, 'chalk')
# ---- colour: the brass in Juno's creek, that stops where her moss begins; the horseshoe; and the first blue on the Leach, a yard long
q = {k: Canvas(76, 54, '.') for k in 'bry'}; Q = lambda k, w, *p: q[k].run(k, w, *p)
Q('y', 5, (30, 31), (34, 31)); Q('b', 2, (51, 47), (49, 49), (48, 52))
isle = h.box(16, 48, 26, 53) & ~h.wet; off = ND.distance_transform_cdt(~isle, 'chessboard'); here = h.box(7, 42, 33, 53)                      # it lies on the water the way oil does, in rings from the middle out: blue, yellow, red
q['b'].g[here & (off <= 2)] = 'b'; q['y'].g[here & (off >= 2) & (off <= 3)] = 'y'; q['r'].g[here & (off >= 3)] = 'r'
h.dyes = {k: q[k].g == k for k in 'rby'}
h.planks(34, 16, 37, 23, 'pier'); h.planks(32, 33, 35, 39, 'pier'); h.planks(43, 13, 50, 15, 'pier'); h.planks(28, 26, 34, 27, 'pier')
P = h.put
P('pf_signpost', 34, 4); P('pf_signpost', 61, 17); P('pf_signpost', 9, 44); P('pf_signpost', 34, 49); P('pf_shrine', 7, 38); P('pf_minemouth', 57, 13)
# ---- the stills
P('gl_cot', 10, 4); h.last = [(16, 4, 0)]; P('pf_well', 17, 11); P('lm_gen', 20, 13); P('lm_gen', 23, 13); P('fw_smoke_a', 20, 11); P('fw_smoke_a', 24, 11); P('hb_crates4', 10, 14); P('hb_cask', 14, 13); P('hb_cask', 15, 13); P('pf_hayrick', 29, 9)
# ---- Juno's creek: the stone, and the moss on it
P('pf_roadstone', 23, 24); h.tile('gr_clover1', (22, 25), (24, 25), (25, 25), (22, 26), (23, 26), (24, 24), (25, 27)); h.tile('gr_clover0', (22, 24), (21, 26), (23, 27)); P('wr_tripod', 30, 24)
# ---- the pipe
h.raws += [(2, 52, 47, K.P1('lm_vent'))]; P('fw_smoke_w', 52, 45)
# ---- the Ironway comes down as far as this
for x in range(68, 76): h.tile('cv_rail_h', (x, 18))
P('cv_cart', 69, 18); P('hb_crates4', 70, 16); P('hb_barrel2', 74, 16)
for n, x, y in (('tr_teal', 31, 13), ('nt_round_sh', 12, 19), ('tr_teal', 26, 22), ('tr_teal', 18, 37), ('nt_round_sh', 40, 31), ('tr_teal', 54, 33), ('tr_teal', 45, 40), ('nt_round_sh', 57, 23), ('tr_teal', 70, 27), ('tr_pink', 30, 44), ('tr_pink', 6, 47), ('x_dead_ash', 17, 51), ('x_dead_ash', 20, 52), ('x_dead_bone', 23, 51), ('tr_teal', 56, 41)): h.tree(n, x, y)
for x, y in ((56, 16), (54, 6), (63, 15)): P('x_boulder_grey', x, y)
for n, x, y in (('nt_reed1', 43, 29), ('nt_reed1', 44, 30), ('nt_reed1', 52, 26), ('nt_lily', 47, 24), ('nt_lily', 42, 27), ('nt_reed1', 63, 34), ('nt_reed1', 62, 39), ('nt_lily', 67, 33), ('nt_reed1', 8, 21), ('nt_lily', 7, 26)): P(n, x, y)
P('pf_stonebench', 60, 6)
# ------------------------------------------------ who lives here
L = h.life
L('BOUFFALANT', 48, 32, 'grazes', why='comes down to the flash in the evening to stand in it'); L('BOUFFALANT', 54, 29, 'stands', face='left', why='stands with it, and faces the other way'); L('BOUFFALANT', 41, 25, 'sleeps', why='has eaten')
L('WOOLOO', 63, 5, 'grazes', why="is kept up here where it's dry"); L('WOOLOO', 66, 7, 'grazes', why="is kept up here where it's dry"); L('WOOLOO', 68, 4, 'sleeps', why='has found the one hollow with no wind in it')
L('STOUTLAND', 65, 10, 'stands', face='down', why="lies across the top of the steps.  Nobody goes down to drink while he's there")
L('GRAVELER', 64, 17, 'sleeps', why='is where it stopped rolling')
L('GOGOAT', 32, 47, 'stands', face='right', why='is standing between the kid and the water'); L('SKIDDO', 34, 47, 'stands', face='left', why='only wants to see the colours')
L('PSYDUCK', 13, 44, 'stands', face='down', why='had one mouthful')
L('FOONGUS', 21, 50, 'stands', why='does well here'); L('FOONGUS', 19, 53, 'stands', face='left', why='does well here')
L('COMBEE', 28, 44, 'flies', [(22, 52), (10, 47), (26, 41)], why='works the pink flowers.  The honey comes out pink as well, and nobody buys it')
L('SURSKIT', 7, 24, 'swims', [(7, 28), (8, 20)], why='skates up the old river and back'); L('SURSKIT', 63, 38, 'swims', [(62, 41), (63, 34)], why='skates down the moon and back')
L('WOOPER', 50, 46, 'swims', [(49, 47), (50, 48)], why="has the warm place under the pipe"); L('QUAGSIRE', 53, 49, 'stands', face='left', why="thinks this is the best place on the whole river, and it's warm")
L('MASQUERAIN', 29, 32, 'flies', [(20, 24), (13, 30), (24, 34)], why='hunts over the creek')
L('RUFFLET', 59, 10, 'stands', face='left', why='is working up to it: the river is a long way down')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
