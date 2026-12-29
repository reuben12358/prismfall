"""The Leach Canyons (621).
1. What you'd tell a friend: a red gorge with a red wood along the bottom, and you take it for autumn, until you find the one spring where the trees are still green.
2. The big thing: the River Leach.  It comes in at the top of the west side through a slot in the rock, opens out into a bowl full of trees under the fisherman's ledge, squeezes through a pinch with a
   bridge high over it, falls apart into a wide red-wood valley and goes out at the bottom.  It carries a stripe for every adit that weeps into it: yellow from upstream, red from the adit under the
   ledge, blue from the watchman's.  By the bottom it runs in ribbons.
3. Who lives here: the ones that profit (a Grimer in the adit's mouth, a Gulpin where the blue brook goes over, two Trubbish in the foundry's rubbish), the ones that have learnt to queue for the
   filtered water, and one Azumarill with two young who found the last clean pool and stays in it.
4. The small places:  the watchman's adit and the blue brook that jumps off his ledge; the filter yard, where the river goes through three beds of burnt bone and there's a queue at the last one;
   the green spring behind the spur.
Heights: 0 the bottom of the gorge, 2 the watchman's ledge and the shelf across from it (the bridge joins them), 4 the rim, bare rock, 6 and 7 what stands on the rim."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *

# ------------------------------------------------ how high the ground is: a drawing in digits, by hand
z = Canvas(80, 56, '4'); Z = z.area
# the mesas that stand on the rim, and the crack in the east one with the spring in it
Z('7', (-1, -1), (21, -1), (20, 2), (12, 1), (-1, 1)); Z('6', (24, -1), (36, -1), (35, 1), (31, 3), (26, 2)); Z('6', (45, -1), (54, -1), (54, 6), (49, 5)); Z('6', (31, 7), (35, 6), (37, 8), (36, 10), (32, 10))
Z('7', (52, -1), (81, -1), (81, 14), (75, 14), (72, 13), (66, 14), (57, 13), (54, 10), (54, 4)); Z('4', (60, 2), (71, 2), (73, 5), (72, 9), (67, 11), (62, 12), (52, 12), (50, 9), (58, 9), (60, 7))
Z('6', (-1, 34), (9, 34), (14, 36), (13, 39), (-1, 39)); Z('7', (77, 18), (81, 16), (81, 57), (77, 57), (73, 48), (75, 40), (78, 32)); Z('6', (0, 14), (4, 15), (3, 24), (-1, 25)); Z('6', (18, 35), (22, 36), (21, 39), (17, 39))
# the bottom of the gorge
Z('0', (-1, 4), (9, 4), (14, 6), (18, 9), (20, 13), (23, 15), (37, 15), (38, 18), (37, 25), (39, 28), (53, 28), (54, 21), (71, 21), (73, 24), (73, 33), (70, 37), (62, 38), (60, 41), (66, 41), (69, 44), (67, 49), (64, 57),
  (33, 57), (31, 54), (27, 54), (23, 53), (14, 53), (10, 55), (4, 55), (2, 54), (-1, 54), (-1, 44), (12, 44), (22, 43), (25, 39), (20, 37), (19, 33), (28, 33), (28, 20), (24, 19), (16, 16), (12, 14), (6, 12), (-1, 12))
# the watchman's ledge, and the shelf across from it
Z('2', (7, 19), (18, 19), (22, 20), (28, 20), (28, 32), (17, 32), (14, 34), (7, 33), (5, 28), (5, 22)); Z('2', (39, 16), (52, 16), (53, 20), (52, 25), (51, 27), (40, 27), (38, 24))
# ------------------------------------------------ what lies on it
d = Canvas(80, 56, ':'); A = d.area; R = d.run
low = np.isin(z.g, ['0']); d.g[low] = '#'; d.g[z.g == '2'] = '.'; d.g[(z.g == '4') & (np.mgrid[0:80, 0:56][0].T > 59) & (np.mgrid[0:80, 0:56][1].T < 11)] = '.'          # the ground of the spring is earth, not rock
A('.', (46, 28), (53, 28), (54, 21), (71, 21), (73, 24), (73, 37), (56, 37), (54, 39), (54, 41), (60, 43), (61, 41), (66, 41), (69, 44), (67, 49), (64, 57), (52, 57), (52, 50), (46, 50), (47, 47), (51, 46), (51, 41), (48, 36), (46, 33), on='#')   # the east side
A('#', (61, 49), (68, 46), (68, 57), (64, 57), (64, 51), on='.')
A('.', (-1, 44), (13, 44), (16, 45), (34, 45), (34, 50), (25, 51), (33, 50), (31, 54), (24, 54), (23, 51), (18, 51), (14, 53), (8, 54), (-1, 54), on='#')                                                                                      # the west road
# the river
A('~', (-1, 5), (9, 5), (13, 7), (17, 10), (20, 14), (23, 15), (31, 15), (33, 18), (34, 21), (34, 26), (37, 29), (41, 32), (43, 36), (44, 41), (44, 46), (45, 51), (47, 57), (35, 57), (33, 51), (34, 45), (32, 40), (28, 37), (21, 37), (20, 33),
  (28, 33), (28, 20), (24, 19), (20, 18), (16, 16), (12, 14), (8, 12), (-1, 12))
river = d.g == '~'
R('~', 2, (10, 19), (10, 21), (13, 23), (18, 24), (20, 26), (21, 29), (22, 30), (22, 34))                         # the blue brook, from the adit to where it jumps
R('~', 2, (42, 34), (54, 34))                                                                                     # the leat
# ways worn into it
R('_', 4, (40, -3), (40, 3), (42, 7), (45, 10), (45, 20), off='~'); R('_', 3, (45, 21), (36, 23), off='~'); R('_', 4, (45, 20), (48, 23), (48, 37), (51, 40), (53, 45), (57, 50), (58, 58), off='~')
R('_', 4, (-3, 51), (8, 51), (16, 49), (23, 48), (33, 48), off='~'); R('_', 4, (45, 48), (54, 48), off='~'); R('_', 2, (50, 30), (58, 27), (68, 30), off='~'); R('_', 2, (26, 23), (16, 21), (12, 21), off='~')
G = lambda *p: A('r', *p, on='.')
G((7, 27), (15, 28), (18, 31), (14, 34), (7, 33), (5, 28)); G((48, 16), (52, 16), (53, 21), (51, 24), (49, 20))
G((55, 42), (59, 43), (62, 46), (61, 50), (57, 47)); G((61, 42), (66, 41), (68, 45), (66, 47), (62, 46)); G((-1, 44), (7, 44), (6, 47), (-1, 48)); G((67, 22), (72, 22), (73, 32), (70, 31), (69, 26)); G((11, 45), (22, 45), (20, 47), (11, 48))
A('~', (64, 5), (67, 5), (68, 6), (68, 8), (66, 9), (63, 9), (63, 8), (62, 8), (62, 6), (64, 6)); A('"', (68, 6), (71, 6), (71, 9), (69, 10), (66, 10), (68, 8), on='.')
COVER = d.text()
z.g[river] = '0'          # the river cuts its own bed
# ------------------------------------------------ colour in the water, one stripe for every adit
q = Canvas(80, 56, '.')
q.run('y', 3, (-3, 8), (8, 8), (13, 11), (18, 15), (23, 18), (29, 20), (30, 24), (31, 28), (34, 33), (37, 38), (38, 45), (38, 50), (40, 58)); q.run('r', 3, (30, 15), (32, 18), (33, 21), (33, 26), (36, 30), (40, 34), (42, 39), (42, 46), (43, 51), (45, 58))
q.run('b', 3, (10, 19), (10, 23), (13, 23), (18, 24), (20, 26), (21, 29), (22, 30), (22, 34), (26, 34), (31, 37), (34, 42), (35, 46), (35, 51), (37, 58)); q.run('r', 2, (41, 34), (54, 34))
KEY = dict(r='tg_rust')

G4 = [[23799, 23800], [23801, 23802]]
h = Sketch(80, 56, 60, rock('rust'), "0-55| 0", COVER, KEY, wood=['x_tree_rust', 'x_pine_rust', 'x_tree_rust'], water=('auto', 'Still water', 'rejuvenation'), steps='rust', shade='e', hedge='rust', ground=G4, roads=[('patch', 'cs_wet_')])
h.ht = z.g.astype(int); h.settle(); h.ridges = True; h.rocky = h.ht > 0; h.rocky &= ~((h.ht == 2) & np.isin(h.c, list('._r~'))); h.rocky &= ~((h.ht == 4) & np.isin(h.c, list('."~'))); h.wild &= h.ht == 0
h.dyes = {k: q.g == k for k in 'ryb'}
h.flight(43, 14, 4, 2, 'rust'); h.flight(46, 26, 4, 2, 'rust')
h.planks(24, 21, 39, 23, 'pier'); h.planks(32, 46, 45, 49, 'pier'); h.planks(46, 32, 49, 35, 'pier'); h.planks(15, 22, 17, 25, 'pier')
# ---- the watchman's ledge: his adit, and what it does to the trees
P = h.put
P('pf_minemouth', 9, 15); P('cv_lamp_on', 12, 17); P('cv_tools', 13, 18); P('cv_cart', 14, 19)
for n, x, y in (('x_dead_char', 6, 22), ('x_dead_ash', 12, 25)): h.tree(n, x, y)
# ---- the adit under the fisherman's ledge
P('pf_minemouth', 29, 12)
# ---- the filter yard: a kiln for the bones, three beds of burnt bone, clean water in the last
for k, x0, x1 in (('brp', 55, 58), ('brx', 60, 63), ('brine', 65, 68)):
    for y, r in ((32, 'n'), (33, ''), (34, 's')):
        for x in range(x0, x1 + 1): h.tile('%s_%s' % (k, (r + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'), (x, y))
for x in (59, 64): h.tile('wr_sacks', (x, 32), (x, 34)); h.tile('df_slab_y' if 0 else 'wr_sacks', (x, 33))
P('gl_shed', 55, 19); P('nt_cave_sh', 60, 24); P('fw_smoke_a', 61, 22); P('wr_bonecart', 64, 25); P('wr_tent_bone', 66, 20); P('wr_well', 69, 28)
h.tile('wr_bones0', (63, 27), (64, 27)); h.tile('wr_bones1', (63, 26)); h.tile('wr_sacks', (59, 26), (59, 25))
P('hb_crane', 59, 12); P('pf_whalebone', 56, 13); P('pf_whalebone', 64, 14); h.tile('wr_bones0', (57, 14), (57, 15), (63, 15)); h.tile('wr_bones1', (58, 15))
# ---- the spring
A2 = Canvas(80, 56, '.'); h.shades.append(A2.area('g', (59, 1), (74, 1), (74, 10), (68, 11), (60, 11)))
for n, x, y in (('tr_oak', 61, 3), ('nt_lime', 64, 2), ('tr_oak', 67, 3), ('nt_lime', 69, 5)): h.tree(n, x, y)
# ---- signs
P('pf_signpost', 44, 6); P('pf_signpost', 7, 47); P('pf_signpost', 54, 51)
# ---- the fisherman's ledge, and the rim
P('hb_cask', 28, 6); P('pf_logbench', 24, 7)
for x, y in ((37, 10), (47, 6), (41, 23), (54, 12), (71, 14), (24, 3)): P('x_boulder_rust', x, y)
# ---- where the foundry's rubbish washes up
P('cv_cart', 26, 51); P('hb_barrel', 27, 52); P('cv_drift', 29, 53); h.tile('lm_junk2', (28, 53)); h.tile('lm_junk3', (24, 53))
for n, x, y in (('x_pine_rust', 21, 52), ('x_pine_rust', 30, 50), ('x_tree_rust', 15, 43), ('x_pine_rust', 60, 41), ('x_pine_rust', 60, 48), ('x_tree_rust', 23, 44), ('x_pine_rust', 26, 45), ('x_pine_rust', 10, 53), ('x_tree_rust', 53, 36)): h.tree(n, x, y)
P('pf_wlamp', 25, 24); P('pf_wlamp', 40, 18); P('pf_wlamp', 31, 43); P('pf_wlamp', 46, 43)
h.tile('wr_bones0', (63, 45), (66, 42)); h.tile('wr_bones1', (62, 44))
# ------------------------------------------------ who lives here
L = h.life
L('GRIMER', 10, 20, 'swims', [(10, 21), (12, 22)], why='wades up to the mouth of the adit, where the brine comes out warm, and lets it run over him')
L('GULPIN', 23, 29, 'stands', face='left', why='sits where the blue brook goes over the edge with his mouth open')
L('GLIGAR', 24, 12, 'flies', [(31, 17), (36, 13), (31, 17)], why='drops off the ledge, crosses the pinch without a wingbeat, and climbs the other wall')
L('SKWOVET', 29, 7, 'bolts', face='left', why="is robbing the fisherman's cask.  Dunn doesn't eat what's in it either, but he hasn't told her")
L('TORKOAL', 61, 27, 'stands', face='up', why="breathes into the kiln.  It's his fire: the char-burner only shovels")
L('MUDBRAY', 52, 31, 'walks', [(51, 37), (52, 41), (55, 46)], face='down', why='brings bones up from the Charwell road to the kiln and goes back for more')
L('SANDSHREW', 66, 31, 'stands', face='down', why='drinks from the last bed, the clean one')
L('FLAAFFY', 64, 31, 'stands', face='right', why='is next at the clean bed, and waits')
L('EKANS', 62, 31, 'stands', face='right', why="is behind the Flaaffy and leaves her alone: nobody fights in the queue")
L('TRUBBISH', 29, 51, 'grazes', why='picks through what the foundry threw in the river')
L('TRUBBISH', 24, 51, 'stands', face='right', why='has found something and is not going to share it')
L('MASCHIFF', 65, 44, 'stands', face='left', why='is digging for the bone he buried, half a yard from where it is')
L('MASCHIFF', 63, 43, 'sleeps', why='sleeps on his own bones, so that nobody has to look for them')
L('AZUMARILL', 66, 7, 'swims', [(64, 7), (65, 6)], face='left', why="found the last clean water on the Leach and doesn't leave it")
L('AZURILL', 65, 10, 'grazes', why='has never seen the river, and thinks this is one')
L('AZURILL', 61, 8, 'stands', face='right', why='is being called in and pretends not to hear')
L('DRIFLOON', 41, 28, 'flies', [(36, 36), (39, 44), (37, 36)], why='goes down the gorge on the air over the water')
L('GOLETT', 48, 11, 'stands', face='down', why='stands at the brink where somebody left him to keep watch.  The somebody has been gone six hundred years')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
