"""Verdance, Rootward (296).
What it is: the street under the garden.  Everything up there drinks first, so nothing down here grows; and the roots come down through the wall looking for more.
The big thing: the roots.  They come out of the terrace wall in the north, as thick as harbour piles, and cross the whole quarter to the dead well; the lanes go round them, and so did the houses.
Who lives here: things that dig, things that wash, things that wait.
The small places: the well, with nobody's shadow on it and three ribbons tied to it; the washing green, under the arch where the pollen doesn't reach; the digger's hole; the arch the freight goes out by.
Heights: 0 the street, 4 the foot of the Glasshouse Ward."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
class Town(Sketch):
    """h.knock: doors you knock at, drawn and shut (Fern's line)"""
    def brush(self, L, ts):
        super().brush(L, ts)
        for x, y in getattr(self, 'knock', ()): L[1, y, x] = L[2, y, x] or L[1, y, x]; L[2, y, x] = 505
d = Canvas(44, 32, '#'); A = lambda *p: d.area('.', *p)
A((-1, 7), (45, 7), (45, 30), (39, 31), (5, 31), (3, 27), (-1, 24)); A((18, -1), (25, -1), (25, 8), (18, 8))
# ---- the drain: what comes down off the Glasshouse Ward, and as much of it as gets this far
d.run('~', 2, (-3, 20), (3, 20), (8, 21), (12, 20), (17, 20), (22, 20), (27, 19), (33, 19), (36, 18))
# ---- the lanes
W = dict(off='~')
d.run('=', 3, (21.5, -2), (21.5, 14)); d.run('+', 3, (-3, 15.5), (8, 15.5), (16, 15.5), (24, 16), (32, 15.5), (39, 15), (41, 18), (41, 23), (48, 23.5), **W); d.run('+', 3, (24, 16), (26, 22), (22, 27), (12, 28.5), (6, 28.5), **W); d.run('+', 3, (26, 23), (26, 27), (28, 29.5), (39, 29.5), **W)
d.area('+', (11, 22), (18, 22), (24, 21), (26, 24), (24, 28), (17, 28), (11, 26), **W)
d.area('&', (25, -1), (45, -1), (45, 8), (25, 8), on='#'); d.area('&', (-1, -1), (18, -1), (18, 8), (-1, 8), on='#')
COVER = d.text().replace('+', 'e')
h = Town(44, 32, 53, rock('chalk'), "0-31| 0", COVER, {}, wood=['x_tree_ash', 'x_tree_ash', 'x_pine_ash'], wood2={'&': ['tr_oak']}, ground=K.P1('S_floorpatch_00'), hedge='ash', water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
edge(h, 4, (0, 2), (8, 3), (15, 3), (28, 3), (37, 2), (41, 1)); edge(h, 3, (0, 3), (7, 4), (16, 4), (27, 4), (38, 3), (42, 2)); edge(h, 2, (0, 5), (6, 5), (17, 5), (26, 5), (39, 4), (42, 3)); edge(h, 1, (0, 6), (18, 6), (37, 6), (42, 5))
h.ridges = True; h.settle(); h.flight(20, 3, 3, 4, 'chalk')
# ---- the ground: ash, all of it, right up to the foot of the wall; and trodden earth where people go
low = h.ht == 0; h.c[~low & (h.c != '=')] = '`'; h.road(('patch', 'E_floorpatch_'), low & (h.c == 'e')); h.road(('street', 'warm'), h.c == '=')
ASH, LEAF = h.hedge, (4852, 4853, 4854); under, brush = h.under, h.brush
def floor(L):
    under(L)
    for y, x in np.argwhere(low): L[0, y, x] = K.P1('S_floorpatch_00')                               # no moss, no needles: the wood down here stands on the same ash
def bushes(L, ts):
    w = h.wild
    for m, k in ((low, ASH), (~low, LEAF)): h.wild, h.hedge = w & m, k; brush(L, ts)
    h.wild = w
h.under, h.brush = floor, bushes
h.planks(24, 18, 26, 21, 'pier'); h.planks(10, 19, 12, 22, 'pier')
def cut(name, new, x0, x1, y0, y1): S = K.STAMPS[name]; K.STAMPS[new] = dict(S, w=x1 - x0 + 1, h=y1 - y0 + 1, layers=[[r[x0:x1 + 1] for r in L[y0:y1 + 1]] for L in S['layers']])
cut('pf_g_elder', 'vr_rootw', 2, 4, 9, 11); cut('pf_g_elder', 'vr_roote', 7, 9, 10, 11)
# ---- the tree from the end of the Glasshouse walk.  That's as much of it as you can see from down here; and this is where it's going
h.put('pf_g_elder', 24, -5)
for n, x, y in (('vr_rootw', 22, 9), ('vr_roote', 39, 11), ('vr_rootw', 32, 22), ('vr_roote', 10, 24)): h.put(n, x, y)
for n, x, y in (('new_flat', 8, 12), ('th_d', 14, 13), ('th_s', 17, 13), ('th_k', 26, 13), ('wh_c', 31, 13), ('th_q', 37, 13), ('th_ap', 6, 27), ('th_f', 36, 28), ('th_aj', 29, 28)): h.house(n, x, y)
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
# ---- the well.  Nobody's drawn from it since before anybody here was married
put(('pf_well', 21, 23), ('pf_signpost', 23, 13), ('pf_stonebench', 21, 27)); h.tile(4941, (20, 25))
# ---- the washing green, as far under the wall's shadow as they can get it
put(('hb_washline', 15, 21), ('hb_washline', 13, 27), ('hb_barrel2', 13, 23), ('hb_barrel2', 18, 23), ('hb_washline', 1, 10), ('hb_barrel2', 4, 11))
# ---- the digger's hole; the freight, waiting for a lift that isn't coming
put(('hb_crates4', 38, 25), ('sh_crates', 41, 25), ('lm_lift', 42, 18), ('hb_crane', 37, 17), ('nt_log', 33, 27), ('cv_tools', 32, 26)); h.tile('nt_rocks_s0', (30, 23)); h.tile('nt_rocks_s2', (32, 24)); h.tile('nt_rocks_s1', (33, 24))
# ---- a grating where the drain comes out from under the street above
h.tile('lm_grate', (36, 17), (37, 17)); put(('hb_barrel2', 19, 12), ('fw_wood', 10, 13), ('gl_lamp', 19, 9), ('gl_lamp', 23, 7), ('pf_lantern', 39, 27), ('pf_lantern', 9, 23))
tree('x_tree_ash', (3, 24), (1, 27), (42, 10)); tree('x_dead_ash', (23, 29))
h.knock = ((29, 28),)                    # nobody in
# ---- who lives here
L = h.life
L('EXCADRILL', 30, 20, 'stands', face='down', why='digs with the digger, and has never seen a root win before'); L('DRILBUR', 27, 24, 'stands', face='right', why='is allowed to do the edges')
L('MARILL', 13, 25, 'stands', face='right', why='treads the sheets'); L('MARILL', 16, 24, 'stands', face='left', why='treads the ones Marill\'s done'); L('MINCCINO', 19, 14, 'grazes', why='sweeps the yellow off the bottom step, all day'); L('CINCCINO', 23, 15, 'stands', face='up', why='sees it coming down again')
L('GRIMER', 4, 20, 'swims', path=((7, 20),), face='right', why='sits where the drain comes in; it\'s the only one that likes what comes down'); L('GRIMER', 17, 19, 'swims', path=((21, 20),), face='left', why='the same, further down')
L('CACNEA', 28, 17, 'stands', why='is the only thing that has ever come up here by itself'); L('CACNEA', 42, 29, 'stands', why='so is this one')
L('LITWICK', 23, 25, 'stands', face='left', why='has taken the place of the candle that burnt out on the well'); L('CUBONE', 19, 27, 'stands', face='right', why='comes and sits by the well; nobody asks')
L('CONKELDURR', 40, 20, 'stands', face='right', why='has been told the lift will be ten minutes'); L('MACHOKE', 41, 21, 'stands', face='up', why='was told the same yesterday'); L('RATICATE', 40, 24, 'bolts', face='right', why='has started on the freight'); L('RATTATA', 39, 24, 'bolts', face='right', why='is learning')
L('HERDIER', 9, 14, 'sleeps', why='sleeps across the step, so that nobody goes up without it knowing'); L('AMBIPOM', 3, 9, 'stands', face='down', why='pegs out with one hand and unpegs with the other')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
