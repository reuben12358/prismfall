"""Skaldfast, the Rime Keep (922).
What you'd tell a friend: there's a hole in the ice under the bridge that has never frozen, and it steams, in and out, like something breathing.  The castle's round it.  The benches face down.
The one big thing: the drop.  The keep's two courts are cut out of the glacier on either side of a crack in it, seventy feet deep, and the way to the hall goes over.
What they live on: the spring.  It comes up in buckets, on a chain, all day.
What's hung out to dry: nothing.  It would freeze.
Where everyone passes: the bridge, and they walk on it as if somebody were asleep downstairs.
What's behind the houses: ice, all the way up.
Where it gives up: on the floor.  The seals have the whole of the spring to lie on, and they lie at the ends.
Small places: the benches on the brink, and the stones of the ones who sang there; the tower with a prince in it, and his Trapinch; the scholar's hut; the winch; the stores.
Heights: 0 the spring, 5 the courts, then glacier."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1

d = Canvas(68, 54, '.')
# ---- the floor of it, seventy feet down: ice, and the hole that never froze
d.area('=', (-2, 26), (70, 24), (70, 36), (44, 36), (30, 42), (10, 46), (-2, 44)); d.area('~', (15, 34), (18, 31.5), (24, 30.5), (39, 30.5), (43, 31), (42, 33), (30, 34), (27, 36), (20, 37), (16, 36))
# ---- flagstones: the hall's own court and the way over; the gate's court
d.area('_', (28, 11), (40, 11), (41, 15), (40, 21), (38, 24), (29, 24), (27, 20), (27, 14)); d.area('_', (29, 39), (39, 39), (43, 41), (43, 47), (39, 49), (38, 55), (30, 55), (29, 49), (26, 47), (27, 42))
S = lambda w, *p: d.run('_', w, *p, on='.')
S(2, (28, 17), (20, 17), (15, 20), (14, 23)); S(2, (40, 13), (46, 16), (55, 17)); S(2, (39, 20), (47, 21), (50, 22)); S(2, (42, 41), (50, 41), (54, 47)); S(2, (27, 48), (17, 48), (11, 47))
COVER = d.text()
KEY = {}
h = Sketch(68, 54, 52, rock('ice'), "0-53| 0", COVER, KEY, water=('auto', 'Still water snow', 'reborn'), roads=[('street', 'slate'), ('auto', 'Frozen Pond', 'pf')], steps='slate', shade='s', hedge='snow', ground=10395)
# ---- 0 the spring, 5 the two courts, then the glacier they're cut out of
mass(h, 0, 5, (-6, -6), (74, -6), (74, 26), (66, 27), (62, 30), (49, 30), (46, 28), (40, 28), (38, 29), (24, 29), (20, 28), (17, 29), (8, 29), (4, 26), (-6, 26))
mass(h, 0, 5, (74, 30), (67, 30), (62, 32.5), (54, 32.5), (49, 33.5), (43, 34), (41, 35), (28, 35), (25, 38), (19, 39), (13, 40), (8, 37), (4, 33), (-6, 32), (-6, 60), (74, 60))
mass(h, 5, 6, (-6, -6), (74, -6), (74, 24), (65, 24), (62, 21), (63, 16), (59, 11), (52, 9), (46, 6), (40, 7), (28, 7), (25, 9), (16, 8), (9, 11), (6, 15), (5, 21), (-6, 22))
mass(h, 5, 6, (74, 36), (66, 37), (63, 40), (62, 46), (58, 50), (47, 51), (40, 54), (40, 60), (74, 60)); mass(h, 5, 6, (-6, 38), (2, 39), (6, 42), (5, 48), (12, 52), (22, 51), (28, 54), (28, 60), (-6, 60))
h.settle(); h.ht = sum(ND.binary_opening(np.pad(h.ht >= n, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2].astype(int) for n in range(1, 14)); h.settle()       # no spur one tile thin
h.wet &= h.ht == 0; h.rocky |= h.ht > 5; ICE = (h.c == '=') & (h.ht == 0); h.roads = [(a, m & (ICE if i else np.ones_like(m))) for i, (a, m) in enumerate(h.roads)]
h.planks(30, 24, 37, 39, 'pier'); h.raws += [(2, 30, y, 3480) for y in range(24, 40)] + [(2, 37, y, 3487) for y in range(24, 40)]
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
def over(name, x, y):
    S_ = K.STAMPS[name]; h.raws += [(2, x + i, y + j, t) for j in range(S_['h']) for i in range(S_['w']) for t in [max(int(S_['layers'][z][j][i]) for z in range(3))] if t]
# ---- the hall, the gate, and what's under the ice either side
put(('gt_gate6', 28, 3), ('gt_tower', 27, 48), ('gt_tower', 38, 48), ('fw_brazier', 28, 12), ('fw_brazier', 39, 12), ('fw_brazier', 29, 22), ('fw_brazier', 38, 22), ('fw_brazier', 29, 40), ('fw_brazier', 38, 40), ('wr_ban_ise', 26, 12), ('wr_ban_ise', 41, 12), ('wr_ban_ise', 41, 47))
for q in (('wb_long2', 17, 15), ('wb_smoke', 55, 15), ('kf_flat', 55, 21), ('wb_long2', 11, 46), ('wb_long', 55, 46)): h.house(*q)
# ---- a spring that did freeze, on its way down
over('fw_fall', 42, 23)
# ---- the tower with the prince in it: a good fire, an iron latch, and one square of outdoors
put(('gt_tower', 10, 16), ('fw_wood', 13, 19)); T('wr_pal_h', (9, 22), (10, 22))
# ---- the benches, and the ones who sat on them
put(('pf_stonebench', 17, 21), ('pf_stonebench', 20, 20), ('pf_stonebench', 23, 20), ('fw_stone', 18, 18), ('fw_stone', 21, 18), ('fw_stone', 24, 18), ('fw_brazier', 26, 21))
# ---- the scholar's things, left the way Anja left them
put(('wr_tripod', 49, 21), ('hb_boxes', 57, 21), ('hb_barrel', 58, 13), ('wr_rack', 44, 17), ('wr_rack', 45, 17), ('wr_rack', 60, 15), ('fw_wood', 50, 13), ('hb_barrel2', 50, 15)); T('wr_dial', (51, 21)); T('wr_firering', (47, 18)); T('hb_keg', (49, 18))
# ---- the winch: seventy feet of chain, and a bucket on the ice at the end of it
put(('wr_well', 44, 38), ('hb_barrel2', 48, 39), ('hb_barrel2', 49, 39), ('hb_barrel2', 50, 38)); h.raws += [(2, 45, y, P('cv_chain')) for y in range(32, 38)]; T('hb_keg', (45, 31)); T('fw_hole_t', (46, 31))
# ---- the stores, the stable
put(('hb_crates4', 48, 48), ('hb_barrel', 60, 43), ('fw_rack', 50, 43), ('hb_cask', 59, 45), ('pf_hayrick', 19, 42), ('pf_hayrick', 17, 43), ('fw_sled', 20, 46), ('fw_wood', 7, 47), ('pf_signpost', 29, 44))
T('wr_sacks', (47, 46), (48, 46), (48, 45))
# ---- the hole, and what it does
for x, y in ((21, 31), (24, 33), (19, 33), (27, 31), (41, 30), (22, 35)): put(('fw_smoke_w', x, y))
T('fw_crack0', (13, 33), (29, 35), (44, 32)); T('fw_crack1', (14, 37), (26, 29) , (46, 30)); T('fw_crack2', (12, 35), (18, 38), (24, 38)); T('fw_floe0', (17, 34), (40, 32)); T('fw_floe1', (26, 33), (21, 36))
T('fw_icy0', (16, 25), (28, 25), (50, 25), (13, 26)); T('fw_icy1', (18, 26), (39, 25), (54, 26)); T('fw_icy2', (25, 27), (52, 27), (58, 25)); T('fw_drift0', (44, 18), (56, 13), (23, 44), (53, 38)); T('fw_drift1', (12, 14), (33, 47)) ; T('fw_tracks0', (47, 18), (22, 48), (46, 43)); T('fw_tracks1', (16, 24), (51, 40))
put(('x_boulder_ice', 7, 21), ('x_boulder_ice', 60, 21), ('x_boulder_ice', 8, 41), ('x_boulder_ice', 59, 37), ('x_boulder_ice', 5, 30), ('x_boulder_ice', 56, 30))
# ---- who's here
L = h.life
N_ = 'no nearer than this. None of them will'
L('SEEL', 7, 32, 'stands', face='right', why=N_); L('DEWGONG', 6, 33, 'sleeps', face='right', why=N_); L('SEALEO', 9, 35, 'stands', face='right', why=N_); L('SPHEAL', 52, 30, 'stands', face='left', why=N_); L('SEEL', 60, 30, 'stands', face='left', why=N_)
L('SPHEAL', 11, 33, 'bolts', face='right', why='was dared to')
S_ = 'sings to it. Somebody always is'
L('JYNX', 20, 22, 'stands', face='down', why=S_); L('ALTARIA', 22, 22, 'stands', face='down', why=S_ + '. It has the low part'); L('POLITOED', 24, 22, 'stands', face='left', why='conducts'); L('LOUDRED', 25, 19, 'sleeps', face='left', why='has been asked, very nicely, to sit this one out')
L('TRAPINCH', 12, 23, 'stands', face='right', why='the prince\'s. It was found walking here across the snow from the desert, and nobody had the heart')
L('GLALIE', 15, 21, 'stands', face='left', why='the jailer\'s. It hasn\'t blinked')
L('CORVISQUIRE', 14, 13, 'flies', [(24, 5), (34, 2), (44, 5), (52, 12)], face='right', why='from the hall to the tower and back, with nothing in its feet, listening')
L('MACHAMP', 43, 40, 'walks', [(43, 43)], face='up', why='the winch: seventy feet of chain, forty times a day'); L('BUIZEL', 46, 41, 'stands', face='up', why='says it could just go and fetch it. It has been saying so for years')
L('MAGNEMITE', 48, 22, 'stands', face='right', why='takes the reading every hour, and hums a bit after each one')
L('FURRET', 49, 47, 'bolts', face='left', why='lives in the grain. All of the grain')
L('MAMOSWINE', 22, 45, 'sleeps', face='left', why='off shift, and in the way')
L('DELCATTY', 53, 47, 'sleeps', face='right', why='on the step, where the warm gets out')
L('SWOOBAT', 62, 28, 'flies', [(48, 30), (38, 28), (24, 29), (8, 28)], face='left', why='up and down the crack, and always over the hole, never across it'); L('CRYOGONAL', 13, 30, 'flies', [(20, 28), (26, 29), (18, 38)], face='down', why='round and round the steam. When it goes in there\'s one of them, and when it comes out there\'s one of them')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
