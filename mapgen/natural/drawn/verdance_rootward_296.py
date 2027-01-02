"""Verdance, Rootward (296).
What it is: the street under the garden.  Everything up there drinks first, so nothing down here grows; and the roots come down through the wall looking for more.
The big thing: the roots.  They come out of the terrace wall in the north, as thick as harbour piles, and cross the whole quarter to the dead well; the lanes go round them, and so did the houses.
WHAT IT'S BUILT OF (Briar, 2027-01-02): thatch, mud and posts, because that's what you can build with when everybody uphill has had the trees.  The houses went in wherever two roots left room for one, so no two stand in a line;
every eave has a water butt under it, since the rain's the only thing that gets to them first.  The one log hut belongs to the guild, which is why it's the one with a lock.
ITS OWN BUILDING: it hasn't got one, it's got the underneath of somebody else's: the tree that came up through the Palm House.  The house with two pipes (hg61) is the nearest it comes, the wash-house, and the pipes are its coppers.
Who lives here: things that dig, things that wash, things that wait.
The small places: the well, with nobody's shadow on it and three ribbons tied to it; the washing green, under the arch where the pollen doesn't reach; the digger's hole; the arch the freight goes out by.
Heights: 0 the street, 4 the foot of the Glasshouse Ward."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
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
GREYSOIL = RC.vauto('rejuvenation', 'Gravel(G)', 0)                                     # nothing's grown in it for a long time
h = Sketch(44, 32, 53, rock('chalk'), "0-31| 0", COVER, {}, wood=['x_tree_ash', 'x_tree_ash', 'x_pine_ash'], wood2={'&': ['tr_oak']}, ground=GREYSOIL, hedge='ash', water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
edge(h, 4, (0, 2), (8, 3), (15, 3), (28, 3), (37, 2), (41, 1)); edge(h, 3, (0, 3), (7, 4), (16, 4), (27, 4), (38, 3), (42, 2)); edge(h, 2, (0, 5), (6, 5), (17, 5), (26, 5), (39, 4), (42, 3)); edge(h, 1, (0, 6), (18, 6), (37, 6), (42, 5))
h.ridges = True; h.settle(); h.flight(20, 3, 3, 4, 'chalk')
# ---- the ground: ash, all of it, right up to the foot of the wall; and trodden earth where people go
low = h.ht == 0; h.c[~low & (h.c != '=')] = '`'; h.road(('patch', 'E_floorpatch_'), low & (h.c == 'e')); h.road(('street', 'warm'), h.c == '=')
ASH, LEAF = h.hedge, (4852, 4853, 4854); under, brush = h.under, h.brush
def floor(L):
    under(L)
    for y, x in np.argwhere(low): L[0, y, x] = GREYSOIL                               # no moss, no needles: the wood down here stands on the same ash
def bushes(L, ts):
    w = h.wild
    for m, k, shut in ((low, ASH, ()), (~low, LEAF, h.knock)): h.wild, h.hedge, h.knock = w & m, k, shut; brush(L, ts)          # the brush shuts the doors too, and it goes over them once
    h.wild = w
h.under, h.brush = floor, bushes
h.planks(24, 18, 26, 21, 'pier'); h.planks(10, 19, 12, 22, 'pier')
def root(x, y, c0, c1, r0, r1):                                                   # the end of one root, off the big tree, set down where it comes out of the ground
    for r_ in range(r0, r1 + 1):
        for c in range(c0, c1 + 1):
            if max(K.STAMPS['pf_g_elder']['layers'][z][r_][c] for z in range(3)): h.bit('pf_g_elder', c, r_, (x + c - c0, y + r_ - r0))
# ---- the tree from the end of the Glasshouse walk.  That's as much of it as you can see from down here; and this is where it's going
h.put('pf_g_elder', 24, -5)
root(22, 9, 2, 4, 9, 11); root(39, 11, 7, 9, 10, 11); root(32, 22, 2, 4, 9, 11); root(10, 24, 7, 9, 10, 11)
# ---- the houses, where the roots leave room
for n, x, y in (('hg63', 8, 12), ('hg56', 16, 13), ('hg60', 27, 12), ('hg59', 34, 13), ('hg61', 6, 27), ('gl_shed', 28, 28), ('hg56', 35, 28)): h.house(n, x, y)
DOORS = {(37, 13): (8, 12), (31, 13): (16, 13), (26, 13): (27, 12), (17, 13): (34, 13), (6, 27): (28, 28)}                        # the guild's crest is on the shed
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
# ---- the well.  Nobody's drawn from it since before anybody here was married
put(('pf_well', 21, 23), ('pf_signpost', 23, 13), ('pf_stonebench', 21, 27)); h.tile(4941, (20, 25))
# ---- the washing green, as far under the wall's shadow as they can get it
put(('hb_washline', 15, 21), ('hb_washline', 13, 27), ('hb_barrel2', 13, 23), ('hb_barrel2', 18, 23), ('hb_washline', 1, 10), ('hb_barrel2', 4, 11))
# ---- the digger's hole; the freight, waiting for a lift that isn't coming
put(('hb_crates4', 39, 28), ('sh_crates', 41, 25), ('lm_lift', 42, 18), ('hb_crane', 37, 17), ('cv_tools', 32, 26)); h.tile('nt_rocks_s0', (30, 23)); h.tile('nt_rocks_s2', (32, 24)); h.tile('nt_rocks_s1', (33, 24))
# ---- a grating where the drain comes out from under the street above
h.tile('lm_grate', (36, 17), (37, 17)); put(('hb_barrel2', 13, 12), ('hb_barrel2', 30, 12), ('hb_barrel2', 24, 12), ('hb_barrel2', 2, 26), ('hb_barrel2', 32, 27), ('nt_log', 12, 11), ('gl_lamp', 19, 7), ('gl_lamp', 23, 7), ('pf_lantern', 40, 24), ('pf_lantern', 9, 23))
tree('x_tree_ash', (3, 24), (1, 27), (42, 10)); tree('x_dead_ash', (23, 29))
h.knock = ()                                                                     # the doorways with nobody in are shut by the tools now
# ---- who lives here
L = h.life
L('EXCADRILL', 30, 20, 'stands', face='down', why='digs with the digger, and has never seen a root win before'); L('DRILBUR', 28, 23, 'stands', face='right', why='is allowed to do the edges')
L('MARILL', 13, 25, 'stands', face='right', why='treads the sheets'); L('MARILL', 16, 24, 'stands', face='left', why='treads the ones Marill\'s done'); L('MINCCINO', 19, 14, 'grazes', why='sweeps the yellow off the bottom step, all day'); L('CINCCINO', 23, 15, 'stands', face='up', why='sees it coming down again')
L('GRIMER', 4, 20, 'swims', path=((7, 20),), face='right', why='sits where the drain comes in; it\'s the only one that likes what comes down'); L('GRIMER', 17, 19, 'swims', path=((21, 20),), face='left', why='the same, further down')
L('CACNEA', 28, 17, 'stands', why='is the only thing that has ever come up here by itself'); L('CACNEA', 41, 14, 'stands', why='so is this one')
L('LITWICK', 23, 25, 'stands', face='left', why='has taken the place of the candle that burnt out on the well'); L('CUBONE', 19, 27, 'stands', face='right', why='comes and sits by the well; nobody asks')
L('CONKELDURR', 40, 20, 'stands', face='right', why='has been told the lift will be ten minutes'); L('MACHOKE', 41, 21, 'stands', face='up', why='was told the same yesterday'); L('RATICATE', 40, 24, 'bolts', face='right', why='has started on the freight'); L('RATTATA', 39, 24, 'bolts', face='right', why='is learning')
L('HERDIER', 9, 14, 'sleeps', why='sleeps across the step, so that nobody goes up without it knowing'); L('AMBIPOM', 3, 9, 'stands', face='down', why='pegs out with one hand and unpegs with the other')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
