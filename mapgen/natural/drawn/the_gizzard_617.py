"""The Gizzard (617), under the belly camp on the Rib Road.
What it is: the stones out of its stomach.  It swallowed one in every sea it swam through, to grind with, and they're all still here in a heap, every one a different colour and every one worn round.
What made it: the animal.  When the rest of it went to sand the stones held the roof up, so there's a hollow the shape of what they were in: a bag, sagging to one side, and the stones have rolled to the low end of it.
Since: the drivers found it, squared off the first few yards for a cellar because it's cool, and have left the rest alone.
Who's here: a Sandshrew curled up in the heap, passing for one of them, and it has been for a long time.  A Klawf that knows one of these is good to eat and is trying them in order.  A Rockruff that buried something under one
and has forgotten which colour.  A Baltoy spinning on the flattest of them: the only level place in the country.
Where things are: the candy's in the cellar with the stores.  The scale is up the far end, where the rest of the animal went on.  The moon stone is in the heap.  It would be.
1 the cellar and the top of the bag, 0 the low end."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Gizzard"
MOVED = {(8, 14): (17, 23), (30, 6): (20, 8), (10, 10): (10, 15)}
W, H = 38, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.')
# ---- the way in, and the drivers' cellar: the only corners in it
cellar = C().area('#', (18, 25), (21, 25), (21, 31), (18, 31)) | C().area('#', (15, 21), (24, 21), (24, 25), (15, 25))
# ---- the bag
bag = C().area('#', (9, 7), (14, 5.4), (19, 6), (22, 8), (23.4, 12), (23, 16), (22.4, 19), (21, 21), (16, 21), (11, 20), (7.6, 18.4), (6, 15), (6, 11), (7, 9))
# ---- and the low end of it, where they've rolled
low = C().area('#', (5, 12), (8, 11), (13, 11), (15, 13), (16, 16), (15, 19), (14, 22), (5, 22)) & bag
floor = cellar | bag
d = C()
d.area('_', (18, 24), (21, 24), (21, 31), (18, 31)); d.area('_', (16, 22), (23, 22), (23, 25), (16, 25))
h = Dyed(W, H, 57, rock('sand'), "0-33| 5", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'E_floorpatch_')], steps='sand', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]], ease=False)
h.ht[:] = 5; h.ht[floor] = 1; h.ht[low] = 0
h.settle(); h.ridges = True; h.rocky = ~floor; h.wet &= h.ht == 0
h.flight(10, 10, 2, 1, 'sand')
far = ND.distance_transform_cdt(~floor, 'chessboard')
for y, x in np.argwhere(far > 2): h.raws += [(0, int(x), int(y), P1('E_m%d%s' % (min(3, (far[y, x] - 3) // 2), 'ab'[int((x * 5 + y * 3) % 7 < 2)]))), (1, int(x), int(y), 0), (2, int(x), int(y), themes.SEAL)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the stones, each where it stopped rolling: most of them down in the corner, and the last few not quite there
P(('x_boulder_salt', 6, 13), ('x_boulder_violet', 8, 14), ('x_boulder_moss', 7, 16), ('x_boulder_ice', 9, 17), ('x_boulder_rust', 11, 15), ('x_boulder_grey', 12, 17), ('x_boulder_basalt', 13, 13), ('x_boulder_slate', 7, 11))
T('cs_wrock0', (9, 13), (14, 16)); T('cs_wrock1', (11, 17), (6, 15)); T('nt_stone_gl', (13, 12)); T('nt_rocks_s0', (11, 19))
# ---- the drivers' end of it: water and flour kept cool, a lamp, and a bench at the lip, because somebody comes down to look at them
P(('hb_barrels', 23, 20), ('hb_barrel', 22, 21), ('hb_boxes', 15, 21), ('cv_lamp_on', 22, 23), ('pf_stonebench', 17, 14)); T('wr_sacks', (16, 24)); T('hb_keg', (15, 23)); T('hb_rope', (13, 10))
L = h.life
L('SANDSHREW', 8, 18, 'sleeps', face='down', why='curled up in the corner of the heap, passing for one of them.  It has been for a long time')
L('KLAWF', 12, 14, 'stands', face='down', turns=False, why='knows one of these is good to eat, and is trying them in order')
L('ROCKRUFF', 9, 12, 'walks', path=[(12, 12)], face='right', why='buried something under one of them and has forgotten which colour')
L('BALTOY', 17, 16, 'stands', face='left', why='looking down at the only other things in the desert that are round all the way.  Has not got up the nerve')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
