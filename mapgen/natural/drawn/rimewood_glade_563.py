"""The Rimewood Glade (563).
1. What it is: a waterfall that isn't water, and it rings.  There's a tree up on the rock that's older than the frost; the silk came down from it the way water would, over the edge and into the pond, and it froze
   as it fell.
2. The one big thing: the rock.  It goes round three sides of the glade like the wall of a room, with the tree standing on it, the silk down the front of it, and one stair in the corner to a shelf where the
   stags sleep.
3. Who lives here: whoever can keep quiet.  The herd's asleep; everybody else goes round them.
4. Small places: the Silk-fall, and what it is in there that rings; the shrine with a pot of honey and a smoked eel on it, and who's sitting looking at each; the stags' shelf; the trapper's stone, by the ice.
The pond's a slide: one go from the west shore gets you on to the island, as it did before.  0 the glade, 3 the rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(34, 30, '#'); R = lambda *p: d.area('.', *p)
# ---- in under the firs, and the glade
R((1, 14), (5, 13), (8, 11), (10, 8), (31, 7), (33, 11), (33, 23), (28, 24), (25, 26), (20, 28), (16, 27), (9, 26), (7, 22), (5, 19), (3, 17), (1, 17)); d.g[15, 0:3] = '.'
# ---- the shelf where the stags are, and the way up
R((23, 1), (33, 1), (33, 4), (31, 5), (31, 8), (28, 8), (28, 4), (23, 4))
# ---- the pond: it's widest where the silk went in
d.area('%', (15, 8), (19, 8), (22, 9), (25, 11), (28, 13), (28, 15), (24, 17), (18, 18), (13, 17), (10, 16), (10, 14), (11, 12), (13, 11), (13, 10), (15, 10), off=''); R((18, 11), (20, 11), (20, 13), (21, 13), (21, 15), (19, 15), (19, 14), (18, 14))
# ---- trodden: in from the wood, round the bottom of the pond, up to the stair and along to the shrine
r = lambda w, *p: d.run('_', w, *p, on='.'); r(3, (-2, 15), (4, 15), (7, 17), (11, 20), (18, 21), (24, 20), (28, 18), (30, 14), (30, 7)); r(2, (27, 19), (29, 21))
G = lambda *p: d.area('"', *p, on='.')
G((19, 23), (25, 21), (29, 23), (25, 26), (20, 28), (17, 26)); G((7, 20), (11, 22), (14, 23), (12, 26), (9, 26), (7, 23)); G((23, 2), (25, 3), (25, 4), (23, 4)); G((8, 12), (10, 10), (11, 11), (9, 14), (6, 14)); G((26, 9), (29, 9), (29, 12), (27, 11))
COVER = d.text()
h = Sketch(34, 30, 52, rock('ice'), "0-29| 0", COVER, {}, wood=['sp:kspA', 'sp:kspB'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Frozen Pond', 'pf'))
h.ridges = True
edge(h, 3, (0, 7), (3, 6), (8, 5), (12, 5), (22, 5), (24, 4)); edge(h, 2, (0, 9), (4, 7), (9, 6), (22, 6), (24, 5)); edge(h, 1, (0, 11), (2, 10), (5, 8), (10, 7), (23, 7), (25, 6))
mass(h, 0, 3, (31, 5), (37, 5), (37, 26), (34, 25), (32, 22), (32, 18), (31, 15), (32, 12), (31, 9)); h.settle()
h.wild &= ~((np.mgrid[0:30, 0:34][1] > 30) & (h.ht > 0) & (h.ht < 3) & (np.mgrid[0:30, 0:34][0] > 6))
h.wet &= h.ht == 0; h.flight(28, 4, 3, 3, 'ice')
def P(*t):
    for n, x, y in t: h.put(n, x, y)
# ---- the tree on the rock, and three more that are only big
P(('pf_g_elder_ice', 11, -7), ('pf_g_tree4_ice', 3, -2), ('pf_g_tree6_ice', 0, 19), ('pf_g_tree4p_ice', 27, 24))
# ---- the Silk-fall: over the edge where the roots are, down the face and into the pond; frayed at both sides, and there are things wound up in it
P(('fw_fall', 15, 4))
h.raws += [(2, x + i, y + j, int(K.STAMPS[n]['layers'][z][j][i])) for n, x, y in (('gw_drape0', 11, 5), ('gw_drape1', 13, 5), ('gw_drape0', 19, 5), ('gw_drape1', 21, 5), ('gw_drape1', 15, 5), ('gw_drape0', 17, 6)) for z in range(3) for j in range(3) for i in range(2) if K.STAMPS[n]['layers'][z][j][i]]
P(('gw_cocoons', 12, 7), ('gw_cocoons', 20, 7), ('pf_signpost', 14, 8))
# ---- the shrine: honey on the one side, eel on the other, and the rock at its back
P(('pf_shrine', 28, 19), ('fw_brazier', 31, 19), ('fw_rack', 30, 21)); h.tile('pf_p_vat_y', (27, 21))
# ---- the trapper's stone, his log, and a bench somebody carried in to look at the silk from
P(('x_boulder_slate', 8, 15), ('nt_log', 5, 13), ('pf_logbench', 15, 21), ('x_boulder_ice', 25, 7), ('x_boulder_ice', 10, 9))
h.tile('fw_tracks1', (29, 9), (29, 11), (30, 13), (28, 16)); P(('fw_drift1', 26, 3), ('fw_drift0', 32, 3))
for x, y in ((13, 25), (8, 26), (22, 8)): h.tree('sp:kspA', x, y)
for x, y in ((22, 27), (16, 26)): h.tree('sp:kspB', x, y)
# ---- who's here, keeping it down
L = h.life
L('CHIMECHO', 18, 6, 'flies', [(18, 7)], why='hung up in the silk by its tail.  This is what rings.  Everybody thinks it is the silk'); L('CHINGLING', 13, 7, 'flies', [(13, 6)], why='learning; half a note flat')
S_ = 'eating the edge of the Silk-fall.  At this rate it has got four hundred years left'
L('SNOM', 12, 9, 'stands', face='up', why=S_); L('SNOM', 23, 10, 'stands', face='left', why=S_)
L('TEDDIURSA', 27, 22, 'stands', face='up', why='sitting in front of the honey.  Hasn\'t touched it'); L('CUBCHOO', 30, 23, 'stands', face='up', why='sitting in front of the eel.  Hasn\'t touched it either')
L('DEERLING_3', 28, 1, 'sleeps', why='pretending to be asleep, like the big ones, with one eye open'); L('DROWZEE', 24, 2, 'stands', face='right', why='has walked here from Briarwick, for what stags dream about')
L('SWINUB', 12, 16, 'flies', [(24, 16)], why='went out on the ice on Tuesday and has not met a block yet'); L('PILOSWINE', 26, 17, 'stands', face='left', why='its mother, on the bank, turning her head one way and then the other')
L('BERGMITE', 10, 18, 'stands', face='up', why='sits by the trapper\'s note in case anybody needs a block')
L('BUNEARY', 6, 18, 'bolts', face='right', why='was only passing, and froze'); L('MORELULL', 24, 25, 'stands', face='left', why='saving its light for whoever stays till dark')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
