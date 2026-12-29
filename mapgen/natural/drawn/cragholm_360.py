"""Cragholm (360).
1. What you'd tell a friend: everything in that town is on its way down.  The ore goes down the east side, the water goes down the west, and people live on the landings.
2. The big thing: the crag itself, an island of bare red rock with nothing round it but the drop, split down the middle at the top.  A timber trestle carries the ore line and the people across the split; you can follow
   one set of rails from the lift cage to the furnace without lifting your eyes.
3. Who lives here: the ones who work the ore down (a queue for the cage, a Machoke on the trestle, a Lairon for a counterweight, a Copperajah with the bars), the ones who live off it (two Aron who are eating
   the rails), and the ones with somebody down there (a Growlithe on the square, a Yamper on the step of an office that's been shut since Tuesday).
4. The small places: the split behind the trestle, where an Onix has slept since before the town; the shelves in the cliff, with a street's worth of houses and no street; the bell on the square; the two
   blocks of rock the cutters haven't finished with.
Heights: 0 the canyon, 4 the quarry, 8 the town, 12 the two horns (lifts on one, the Gym on the other), 15 the peak over the lifts; 6 and 10 the shelves in the faces, where the miners' houses are."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
HT = dict(zip('0123456789ABCDEF', range(16)))
z = Canvas(88, 74, '0'); Z = z.area
# ------------------------------------------------ the skirts of it, that nobody walks on
Z('2', (-1, -1), (89, -1), (89, 52), (88, 64), (87, 71), (82, 76), (10, 76), (5, 70), (2, 60), (0, 54), (-1, 46))
# ------------------------------------------------ the quarry
Z('4', (-1, -1), (89, -1), (89, 44), (86, 52), (87, 63), (85, 69), (79, 72), (62, 73), (49, 73), (28, 73), (25, 74), (14, 74), (9, 70), (4, 60), (4, 50), (-1, 40))
# ------------------------------------------------ the shelf in the face between, with houses on it
Z('6', (-1, -1), (89, -1), (89, 40), (85, 47), (78, 50), (70, 48), (62, 49), (55, 49), (52, 53), (42, 54), (38, 52), (37, 49), (18, 49), (10, 51), (4, 48), (2, 40), (-1, 34))
# ------------------------------------------------ the town
Z('8', (2, -1), (86, -1), (86, 34), (85, 42), (78, 47), (66, 46), (62, 49), (56, 49), (53, 46), (46, 47), (38, 46), (36, 49), (18, 49), (12, 48), (6, 46), (4, 41), (3, 28), (2, 20))
# ------------------------------------------------ the shelves halfway up the horns, and the horns
Z('A', (-1, -1), (44, -1), (44, 25), (33, 25), (31, 27), (22, 28), (12, 27), (6, 26), (2, 20), (-1, 18)); Z('A', (51, -1), (89, -1), (89, 24), (84, 26), (78, 27), (71, 25), (66, 25), (66, 26), (55, 26), (51, 25), (51, 8))
Z('C', (1, -1), (44, -1), (44, 25), (33, 25), (31, 22), (24, 21), (16, 22), (9, 21), (5, 18), (4, 8)); Z('C', (51, -1), (86, -1), (84, 8), (85, 18), (80, 21), (74, 21), (71, 25), (66, 25), (66, 26), (54, 26), (51, 25))
Z('C', (38, -1), (56, -1), (55, 6), (49, 7), (43, 7), (38, 6))
# ---- the two peaks
Z('F', (6, -1), (39, -1), (38, 6), (31, 8), (19, 8), (15, 6), (8, 7), (5, 4)); Z('F', (57, -1), (83, -1), (82, 5), (77, 8), (71, 8), (69, 5), (58, 6), (56, 3))
# ------------------------------------------------ what lies on it
d = Canvas(88, 74, '.'); A = d.area; R = d.run
# where people have worn the rock down to dust: yards, and the ground behind the houses
E = lambda *p: A('=', *p)
E((14, 11), (18, 8), (32, 8), (36, 11), (37, 17), (30, 18), (16, 17)); E((9, 28), (16, 27), (27, 28), (33, 25), (35, 27), (35, 37), (28, 40), (22, 39), (15, 38), (8, 35)); E((39, 27), (52, 25), (66, 27), (80, 28), (82, 34), (81, 42), (76, 45), (60, 44), (42, 45), (38, 40)); E((57, 14), (72, 13), (80, 15), (80, 19), (70, 21), (57, 21))
# the water: in over the back of the split, under the trestle, past the gem-cutter, round behind the street and over the edge into the cistern
R('~', 3, (47.5, -4), (47.5, 9), (47.5, 25)); A('~', (44, 23), (50, 23), (51, 26), (49, 29), (45, 31), (43, 30)); R('~', 2, (44, 30), (31, 30), (27, 31), (27, 42), (22, 44), (21, 46)); R('~', 4, (21, 44), (21, 53))
A('~', (9, 53), (14, 51), (22, 51), (22, 55), (21, 60), (17, 62), (11, 61), (8, 57))
# the streets
A('_', (22, 8), (27, 8), (28, 13), (26, 16), (20, 16), (21, 12)); R('_', 3, (12.5, 18), (22, 17), (30, 18.5), (37.5, 19.5)); R('_', 3, (37.5, 18), (37.5, 40))
R('_', 3, (56.5, 19), (57.5, 17), (62, 16.5), (69, 17), (75, 18)); A('_', (60, 15), (69, 15), (69, 17), (60, 17)); R('_', 3, (68.5, 18), (68.5, 40))
R('_', 3, (-2, 36.5), (12, 36.5), (22, 38.5), (32, 39.5), (40, 40)); A('_', (39, 34), (43, 32), (51, 32), (54, 36), (53, 41), (47, 43), (39, 42)); R('_', 4, (50, 40), (62, 40), (74, 40.5), (77, 39)); R('_', 3, (61.5, 36), (61.5, 40)); R('_', 3, (20.5, 34), (20.5, 38)); R('_', 2, (10.5, 33), (10.5, 37))
R('_', 3, (34.5, 40), (34.5, 52), (35.5, 58), (40, 63), (44.5, 66), (44.5, 76)); R('_', 3, (58.5, 40), (58.5, 57), (53, 61), (45, 64)); R('_', 3, (58, 60), (66, 62), (76, 64)); R('_', 2, (38, 63), (28, 63), (24, 66), (20, 70)) 
G = lambda k, *p: A(k, *p, on='.=')
G('r', (8, 38), (16, 40), (17, 44), (9, 43)); G('r', (71, 42), (81, 38), (82, 41), (76, 45), (70, 44)); G('y', (8, 63), (14, 63), (17, 67), (16, 69), (10, 67)); G('y', (60, 64), (70, 66), (74, 67), (66, 69), (58, 69)); G('r', (39, 26), (42, 26), (41, 29), (39, 29)); G('r', (51, 26), (56, 26), (54, 31), (50, 31)); G('y', (78, 50), (84, 49), (84, 60), (80, 58)); G('y', (79, 65), (84, 63), (84, 67), (78, 70), (73, 70), (74, 68)); G('y', (46, 65), (54, 63), (55, 68), (47, 68)); G('y', (24, 68), (32, 66), (41, 66), (41, 68), (26, 70))
COVER = d.text()
KEY = dict(r='tg_rust', y='tg_straw')
G4 = [[23799, 23800], [23801, 23802]]
h = Sketch(88, 74, 60, rock('rust'), "0-73| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), steps='rust', shade='e', hedge='dry', ground=G4, roads=[('street', 'slate'), ('patch', 'E_floorpatch_')])
for k, v in HT.items(): h.ht[z.g == k] = v
h.settle(); h.ridges = True; h.rocky = h.ht > 4
h.flight(36, 21, 3, 4, 'rust'); h.flight(67, 21, 3, 4, 'rust'); h.flight(33, 45, 3, 4, 'rust'); h.flight(57, 45, 3, 4, 'rust'); h.flight(43, 71, 3, 2, 'rust')
h.pier(40, 54, 19); h.planks(0, 35, 7, 37, 'pier'); h.planks(25, 37, 28, 40, 'pier'); h.planks(35, 28, 39, 31, 'pier')
P = h.put
# ------------------------------------------------ the houses.  Brick and slate, because that's what there is; every one with its back to the rock
h.house('wh_a', 12, 16); h.house('cv_lantern', 64, 14); h.house('th_ad', 75, 16)
h.house('th_b', 10, 33); h.house('cv_pc', 20, 34); h.house('cv_mart', 30, 37); h.house('lb_arcade', 61, 35); h.house('cv_customs', 75, 37)
h.house('wh_d', 28, 61); h.house('th_ai', 19, 68); h.house('wh_e', 66, 60); h.house('wh_c', 75, 62)
# on the shelves, where there's no street, only ladders
P('th_v', 10, 19); P('th_s', 15, 18); P('th_f', 23, 18); P('th_h', 28, 17); P('th_q', 79, 18); P('th_t', 74, 18)
P('th_ag', 39, 42); P('th_ah', 42, 41); P('th_m', 47, 45)
P('cv_ladder', 21, 25); P('cv_ladder', 45, 51); P('cv_ladder', 78, 24)
# ---- the lift: two cages, the way in between them, and the fires that mark it
P('pf_minemouth', 23, 5); P('lm_lift', 20, 5); P('lm_lift', 27, 5); P('fw_brazier', 22, 6); P('fw_brazier', 26, 6)
P('pf_signpost', 21, 9); P('pf_signpost', 57, 17); P('pf_signpost', 43, 39); P('pf_signpost', 42, 67); P('wr_tally', 58, 38)
P('hb_crates4', 15, 14); P('hb_barrel2', 15, 15); P('lm_gen', 16, 11); P('pf_barricade', 18, 10); P('pf_barricade', 18, 12)                       # what the Directorate brought, and where it says you can't go
P('nt_log', 6, 13); P('nt_log', 7, 14); P('nt_log', 5, 14); P('cv_frame', 6, 10)                                                                # pit props, and one put together
P('x_boulder_rust', 31, 11); P('x_boulder_rust', 29, 13); P('ck_boulder', 32, 13)                                                              # what came up that wasn't ore
# ---- the ore line
rail = lambda k, *q: h.tile('cv_rail_' + k, *q)
rail('h', *[(x, 8) for x in range(29, 34)]); rail('sw', (34, 8)); rail('v', *[(34, y) for y in range(9, 20)]); rail('ne', (34, 20)); rail('h', *[(x, 20) for x in [35, 36, 37, 38, 39, *range(55, 60)]])
h.raws += [(1, x, 20, 4288 if x == 40 else 4290 if x == 54 else 4289) for x in range(40, 55)] + [(2, x, 20, K.P1('cv_rail_h')) for x in range(40, 55)]                 # on the trestle it lies on the deck
P('hb_crane', 60, 17); rail('h', *[(x, 28) for x in range(55, 62)]); rail('se', (54, 28)); rail('v', *[(54, y) for y in range(29, 43)]); P('hb_crane', 55, 40)
rail('v', *[(55, y) for y in range(51, 55)]); rail('ne', (55, 55)); rail('h', *[(x, 55) for x in range(56, 63)])
P('cv_cart', 30, 8); P('cv_cart', 31, 8); P('cv_cart', 57, 28); P('cv_cart', 58, 28); P('cv_cart', 61, 55); P('cv_cart', 62, 55)
# ---- the square: the bell that changes the shift, the stalls, and a wall to lean on over the drop
P('vb_bell', 46, 29); P('hb_keg', 49, 38); P('pf_stall3', 43, 32); P('pf_stall1', 39, 33); P('pf_stall0', 49, 33); P('hb_boxes', 52, 33); P('hb_barrel2', 42, 32); P('pf_stonebench', 40, 42); P('pf_stonebench', 50, 42)
# ---- lamps, at every stair and where the road turns.  This is the town that makes them
for x, y in ((35, 19), (39, 24), (66, 19), (70, 24), (32, 43), (36, 43), (56, 43), (60, 43), (46, 67), (38, 31), (52, 41), (39, 17), (56, 14), (70, 14), (24, 35), (8, 33), (80, 36), (57, 50), (33, 50), (37, 61)): P('cv_lamp_on', x, y)
P('fw_brazier', 62, 14); P('fw_brazier', 66, 14)
for n, x, y in (('cr_purple_t', 59, 14), ('cr_blue_e', 60, 14), ('cr_pink_t', 68, 14), ('cr_orange_e', 69, 14), ('cr_teal_c', 58, 15), ('cr_purple_c', 70, 16)): P(n, x, y)
# ---- backs and yards
P('hb_washline', 20, 23); P('hb_washline', 28, 42); P('hb_barrels', 13, 31); P('hb_cask', 7, 33); P('hb_rope', 8, 34); h.tile('hb_rope', (12, 34))
P('pf_stonebench', 24, 30); P('hb_barrel2', 35, 35); P('hb_keg', 31, 27)
P('hb_crates4', 80, 34); P('hb_boxes2', 81, 32)
# ---- the quarry floor.  Two blocks left standing with the cuts in them
h.raise_(5, h.box(47, 53, 53, 57)); h.raise_(6, h.box(48, 54, 52, 56)); h.raise_(5, h.box(40, 55, 44, 58)); h.rocky |= h.box(47, 53, 53, 57) | h.box(40, 55, 44, 58)
for n, x, y in (('cr_purple_e', 46, 56), ('cr_purple_t', 54, 56), ('cr_blue_c', 45, 58), ('cr_orange_c', 46, 58), ('cv_tools', 45, 55)): P(n, x, y)
# the foundry: coal on one side, slag on the other, bars in front
for x, y in ((60, 51), (62, 50), (64, 51)): P('x_boulder_basalt', x, y)
P('fw_smoke_a', 69, 51); P('hb_boxes', 71, 59); P('pf_wagon', 60, 63); P('hb_barrels', 72, 57); P('x_boulder_slate', 80, 60); P('x_boulder_slate', 82, 62); P('x_boulder_slate', 72, 66); P('cv_cart', 79, 63)
# the caravans, that go down the Vertebrae before it's light
P('pf_wagon', 32, 65); P('pf_wagon', 48, 65); P('hb_boxes', 36, 65); P('sh_campfire', 26, 67); P('wr_tent_bone', 29, 67); P('pf_hayrick', 32, 60); P('hb_barrels', 24, 59)
# the cistern
P('hb_barrel2', 23, 53); P('hb_barrel2', 24, 54); P('cv_pump', 22, 66); P('hb_washline', 10, 64); P('ck_boulder', 41, 72); P('ck_boulder', 46, 72)
for n, x, y in (('x_pine_rust', 81, 25), ('x_tree_rust', 83, 40), ('x_pine_rust', 14, 40), ('x_tree_rust', 8, 46), ('x_pine_rust', 65, 29), ('x_tree_rust', 41, 24), ('x_pine_rust', 52, 28), ('x_tree_rust', 82, 52), ('x_pine_rust', 10, 66), ('x_tree_rust', 44, 12), ('x_pine_rust', 49, 8)): h.tree(n, x, y)
# ------------------------------------------------ who lives here
L = h.life
# the ore, and the ones it lives on
L('TIMBURR', 19, 9, 'stands', face='right', why='is first in the queue for the cage.  Nobody goes down before the bell')
L('DRILBUR', 18, 9, 'stands', face='right', why='is second in the queue, and could have dug it by now')
L('DRILBUR', 17, 10, 'sleeps', why='is third, and has lain down')
L('MACHOKE', 34, 12, 'walks', [(34, 19), (38, 20), (53, 20), (58, 20)], why='pushes the tubs over the trestle and walks back for the next')
L('GURDURR', 64, 20, 'stands', face='left', why='has the brake of the upper crane.  When he sneezes the whole square looks up')
L('ARON', 62, 28, 'stands', face='left', why='has eaten the last two yards of the rail and is starting on the next')
L('ARON', 63, 27, 'sleeps', why='has had enough rail for today')
L('LAIRON', 54, 43, 'stands', face='right', why="is the counterweight on the lower crane.  It's a good job: you sit")
L('MAGNEMITE', 60, 54, 'stands', face='right', why='has stuck itself to the tubs and rides in with them')
L('COALOSSAL', 72, 55, 'stands', face='down', why="stands where the foundry's coal bunker should be, because he is the coal bunker")
L('ROLYCOLY', 61, 53, 'grazes', why='plays in the heap'); L('ROLYCOLY', 66, 51, 'grazes', why='plays in the heap')
L('MAGCARGO', 65, 62, 'stands', face='up', why='keeps the foundry door warm so that it opens easily')
L('COPPERAJAH', 60, 61, 'walks', [(52, 61), (46, 64), (44, 67)], face='left', why='carries the bars to the head of the stair, where the wagons are')
L('CUFANT', 63, 65, 'stands', face='left', why='has one bar, and is very careful with it')
# the square
L('SKITTY', 46, 34, 'stands', face='left', why='sits under the date-bread stall with her mouth open')
L('PIDOVE', 47, 32, 'bolts', why="lives under the bell and has never got used to it")
L('PIDOVE', 48, 33, 'bolts', why='lives under the bell and has never got used to it')
L('LAMPENT', 56, 36, 'stands', face='down', why="hangs with the lamps outside the lamp-house.  It's on no shift's tally")
L('LITWICK', 58, 36, 'stands', face='left', why='is with it')
L('GROWLITHE', 40, 36, 'stands', face='right', why='waits for somebody who went down on the early shift')
L('YAMPER', 76, 38, 'sleeps', why="lies on the step of the locked office.  'Back after lift inspection' was on Tuesday")
L('MACHOP', 48, 38, 'stands', face='right', why='is arm-wrestling for the last ginger biscuit'); L('MACHOP', 50, 38, 'stands', face='left', why='is winning')
L('AUDINO', 23, 36, 'stands', face='left', why='knows who has been underground by the cough, and has a word with them before they reach the door')
# the water
L('BUIZEL', 46, 26, 'swims', [(48, 24), (46, 28)], why='rides the falls down to the pool and walks back up')
L('PANPOUR', 24, 40, 'stands', face='right', why="is minding the washing for the miner's wife")
L('CHINCHOU', 14, 55, 'swims', [(18, 57), (12, 58)], why='lights the cistern from underneath.  The keeper pays it in berries'); L('CHINCHOU', 17, 54, 'swims', [(20, 56), (13, 54)], why='is learning to')
L('KLINK', 23, 65, 'stands', face='left', why='is the third wheel on the hoist.  It only has two')
# the shelves
L('MINCCINO', 19, 24, 'stands', face='down', why='sweeps the dust off the edge.  It lands on the watch-house'); L('CUBONE', 46, 50, 'stands', face='down', why='sits with its feet over the drop'); L('GLAMEOW', 77, 23, 'sleeps', why='has the warmest ledge in Cragholm')
L('ONIX', 44, 14, 'sleeps', why='was here before the town.  They dug round him in the second year and he has slept through it since')
L('SKARMORY', 62, 24, 'flies', [(49, 16), (36, 10), (47, 5), (70, 12)], why='goes round the two horns looking for loose metal')
# the quarry and the caravans
L('CONKELDURR', 55, 58, 'stands', face='left', why='is thinking about where to hit it')
L('SABLEYE', 46, 60, 'stands', face='up', why="catches the chips that fly off the cutter's stone")
L('ROGGENROLA', 42, 60, 'sleeps', why='has been stacked with the cut stone twice'); L('ROGGENROLA', 43, 60, 'sleeps', why='has been stacked with the cut stone twice')
L('NUMEL', 34, 67, 'sleeps', why='starts at midnight'); L('NUMEL', 37, 68, 'grazes', why='starts at midnight'); L('DONPHAN', 31, 63, 'stands', face='right', why="won't have a harness on until the lamps are lit"); L('PHANPY', 33, 63, 'grazes', why='rolls down the yard and has to be fetched')
L('DIGLETT', 80, 54, 'bolts', why='comes up in the dry grass, where the ground is soft'); L('SANDSHREW', 13, 67, 'bolts', why='lives under the hoist house')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
