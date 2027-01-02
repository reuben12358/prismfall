"""The Salt Chapel (535): the hole in the south wall of the lower gallery, Brinecut Mine.
What it is: the miners cut themselves a church, out of the salt, in their own time, by the light off their hats.  The pillars are salt, and the walls, and there's salt under the paving, and a cloth on the altar that somebody washes.
The big thing: you come in off a dirty gallery with a cart line in it, and there's a nave.  A window up the far end with nothing behind it but a lamp.
Since: the shift stopped coming.  It's still swept.
Who's here: a Hoothoot, who sweeps it, up and down with its wings.  A Mawile in the front row with its hat off.  A Phantump at the very back, by the door, in case it isn't allowed.  A Woobat that used to hang off the
chandelier, and doesn't now they've seen it do it.
Small places: the side they never finished, where the wall's still raw and the last of it's in heaps with the pick laid down by it; the font, which is brine; the pick and the rope by the door, left there so as not to
bring them in.
0 the nave, 1 the step up to the altar."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Salt Chapel"
MOVED = {(5, 8): (30, 12), (29, 11): (15, 18), (13, 10): (22, 7)}                # the best ball's behind the blocks on the side they didn't finish; the candy under a bench; the ice stone on the altar step, with the other offerings
W, H = 38, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
nave = M((13, 9), (26, 9), (26, 21), (21, 21), (21, 27), (18, 27), (18, 21), (13, 21))
altar = M((16, 5), (23, 5), (23, 10), (16, 10))
font = M((8, 12), (14, 12), (14, 17), (8, 17))
raw = M((25, 10), (29, 9), (32, 10), (33, 13), (31, 16), (28, 17), (28, 19), (25, 19))
floor = nave | altar | font | raw
d = C()
d.g[13:15, 9:11] = '~'; d.area('_', (13, 9), (26, 9), (26, 21), (13, 21)); d.area('_', (16, 5), (23, 5), (23, 9), (16, 9)); d.area('_', (8, 12), (14, 12), (14, 17), (8, 17), on='.'); d.area('=', (18, 21), (21, 21), (21, 27), (18, 27))
SALT = [[P1('salt0'), P1('salt1')], [P1('salt2'), P1('salt0')]]
h = Dyed(W, H, 57, rock('bone'), "0-29| 4", d.text(), {}, water=('auto', 'Salt Lake', 'pf'), roads=[], steps='bone', shade='e', hedge='dry', ground=SALT, ease=False)
low = np.zeros((H, W), int); low[:10, 16:23] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
S = M((25, 5), (32, 5), (35, 9), (35, 13), (32, 13), (30, 9), (25, 9)) | M((3, 17), (12, 18), (12, 22), (5, 22)); far[S & ~floor] = np.minimum(far[S & ~floor], 2)
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 3)); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
h.flight(18, 9, 3, 1, 'bone')
h.road(('street', 'pale'), d.g == '_'); h.road(('patch', 'L_floorpatch_'), d.g == '=')                       # laid after the step, so the paving keeps its corners
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(ND.binary_erosion(~floor & (far > 2), np.ones((3, 3)), border_value=1)):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the east end
P(('mn_oculus', 18, 3), ('mn_candelabra', 17, 5), ('mn_candelabra', 21, 5), ('mn_statue', 16, 5), ('mn_statue', 22, 5))
for x, k in ((18, 'w'), (19, ''), (20, 'e')): T('mn_dt_n' + k, (x, 5)); T('mn_dt_s' + k, (x, 6))                          # the altar
T('mn_dt_cand', (19, 5))
# ---- the pillars
P(*[('lm_pillar', x, y) for y in (9, 13, 17) for x in (14, 24)])
# ---- the benches
P(*[('pf_stonebench', x, y) for y in (12, 14, 16, 18) for x in (16, 21)])
# ---- the font
P(('cr_clear_t', 8, 12), ('cr_clear_t', 11, 12), ('hb_salt1', 8, 15))
# ---- the side they didn't finish
P(('hb_salt2', 28, 11), ('stw_rubble', 30, 13), ('stw_rubble', 28, 13), ('hb_salt0', 28, 15), ('cr_pink_e', 27, 9), ('cr_pink_t', 31, 9), ('cr_clear_e', 30, 9), ('cv_post', 26, 16)); T('cv_xsalt', (28, 9), (32, 12), (27, 17)); T('cv_tools', (27, 12)); T('cr_clear_c', (26, 18))
# ---- left at the door
T('cv_tools', (16, 20), (17, 20)); T('hb_rope', (15, 20))
L = h.life
L('HOOTHOOT', 19, 12, 'walks', [(19, 20)], why='sweeps it.  Up, and then down')
L('MAWILE', 18, 11, face='up', why="front row, with its hat off", turns=False)
L('PHANTUMP', 22, 19, face='up', why="at the very back, in case it isn't allowed", turns=False)
L('WOOBAT', 22, 11, 'flies', [(16, 11)], face='left', why="used to hang off the chandelier, until somebody coughed")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
