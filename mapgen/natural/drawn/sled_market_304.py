"""Rimeholt, the Sled Market (304).
1. What you'd tell a friend: you can't back a sled up, so the road just goes round in a ring there, and the market is what grew in the middle.  There's a piece out of the ring now.
2. The big thing: the ring.  The Thane's Sled-Road comes in from the east as wide as a street, turns right round the fire, and goes out again.  In the south-west it ran over ice that isn't there any more, so
   everybody cuts the corner.
3. Who lives here: the ones in harness (two Mamoswine waiting for the horn, a Wyrdeer with the post-sled, the handler's dogs), three at the storyteller's feet, a Thievul with an eye on the fish, and a Seel
   that has had the cushions off the sled that went in.
4. The small places: the hole, with the sled still in it and the tracks that go round; the market fire; the wright's yard on the rock, where an Ursaring bends the runners; the furrier's bay in the ploughed banks.
Heights: 0 the lake's ice, 3 the black rock the old town is on, 5 the ridge; the pale banks are ice too, ploughed off the road and piled up."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
z = Canvas(46, 36, '0'); Z = z.area
Z('3', (-1, -1), (47, -1), (47, 12), (44, 13), (42, 16), (33, 16), (32, 15), (28, 15), (27, 14), (24, 14), (23, 15), (10, 15), (8, 13), (5, 12), (3, 10), (-1, 9))
Z('5', (-1, -1), (9, -1), (8, 2), (5, 3), (3, 6), (-1, 6)); Z('5', (15, -1), (47, -1), (47, 6), (44, 5), (43, 3), (30, 3), (28, 2), (17, 2))
# what the ploughs have pushed up along the edges of the road
Z('b', (41, 24), (44, 23), (47, 23), (47, 37), (23, 37), (24, 34), (28, 33), (31, 31), (34, 31), (36, 33), (40, 32), (41, 28)); Z('b', (-1, 22), (2, 22), (4, 24), (4, 27), (3, 30), (-1, 31)); Z('b', (44, 13), (47, 12), (47, 17), (44, 17))
d = Canvas(46, 36, 'i'); A = d.area; R = d.run
d.g[z.g != '0'] = '.'
A('~', (-1, 32), (3, 31.5), (10, 32), (13, 31), (13.5, 27.5), (15, 26.5), (17, 28), (19, 30), (18, 33), (17, 37), (-1, 37))
S = lambda *p: A('.', *p, on='i')                                                                                   # snow lies where the wind drops it: under the rock and behind the banks
S((-1, 8), (5, 12), (10, 15), (33, 13), (45, 16), (45, 18), (34, 18), (28, 17), (17, 17), (12, 18), (-1, 17)); S((-1, 20), (12, 20), (12, 23), (13, 27), (13, 32), (3, 33), (-1, 33)); S((37, 22), (45, 22), (41, 31), (37, 33), (30, 34), (23, 36), (22, 33), (27, 32), (33, 29)); S((18, 32), (19, 32), (19, 37), (17, 37))
# the ring, and the roads into it
R('_', 3, (13.5, 26), (13.5, 21.5), (16, 18), (21, 17), (28, 17), (33, 18.5), (35.5, 21.5), (34.5, 25.5), (31, 29), (26, 31), (20, 31.5), (16, 31), off='~')
R('_', 4, (-2, 18.5), (8, 18.5), (15, 19), off='~'); R('_', 5, (36, 20.5), (48, 20.5), off='~'); R('_', 4, (12.5, -2), (12, 10), off='~'); R('_', 3, (12.5, 10), (12.5, 20), off='~'); R('_', 4, (20, 31), (20, 38), off='~')
R('_', 2, (13, 11), (22, 10.5), (30, 11), (37, 10.5), off='~'); R('_', 3, (30.5, 11), (30.5, 17), off='~'); R('_', 2, (8, 29.5), (11.5, 28), (11.5, 24), (13, 23), off='~'); R('_', 2, (38, 29.5), (35, 29), (32, 28), off='~')
COVER = d.text()
G4 = [[K.P1('sn_g0'), K.P1('sn_g1')], [K.P1('sn_g2'), K.P1('sn_g3')]]
h = Sketch(46, 36, 52, rock('basalt'), "0-35| 0", COVER, {}, water=('auto', 'Still water snow', 'reborn'), pond=('auto', 'Frozen Pond', 'pf'), steps='basalt', shade='s', hedge='snow', ground=G4, roads=[('auto', 'Packed Snow', 'pf')])
for k in '35': h.ht[z.g == k] = int(k)
bank = z.g == 'b'; h.ht[bank] = 2; h.settle(); h.ridges = True; h.rocky |= bank
def under(L):                                                                                                        # the bare ice is the floor itself, so that nothing standing on it shows snow underneath
    Sketch.under(h, L); m = h.two(h.c == 'i'); e = shapes(m)
    for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_s%02d' % e[y, x])
h.under = under
# ---- two kinds of high ground on one map: the banks are the same pieces in ice
IN, OUT = K.STAMPS['rk_basalt']['layers'][1][0][0], K.STAMPS['rk_ice']['layers'][1][0][0]
def rock_(L, wet):
    r = Sketch.rock(h, L, wet)
    for y, x in np.argwhere(bank):
        for k in (0, 1):
            if IN <= L[k, y, x] < IN + 48: L[k, y, x] += OUT - IN
    return r
h.rock = rock_
h.flight(11, 12, 3, 3, 'basalt'); h.flight(29, 12, 3, 3, 'basalt')
P = h.put
# ---- up on the rock: the wright's hall and the drovers' inn
h.house('wb_long3', 22, 9); h.house('wb_inn', 37, 9)
for x, y in ((9, 4), (15, 4), (9, 9), (15, 9)): P('pf_whalebone', x, y)                                              # the ribs over the way up to the Keep, the same as in the harbour
P('fw_sled', 17, 10); P('nt_log', 18, 11); P('hb_barrel2', 26, 8); P('fw_wood', 26, 7); P('pf_barricade', 15, 11)
P('hb_barrels', 43, 8); P('fw_sled', 34, 11); P('fw_ban_i', 32, 10); P('fw_brazier', 10, 10)
# ---- down on the ice
P('pf_signpost', 6, 14); P('pf_signpost', 42, 16); P('fw_brazier', 10, 15); P('fw_brazier', 14, 15); P('fw_brazier', 28, 15); P('fw_brazier', 32, 15)
P('sh_campfire', 23, 22); P('fw_brazier', 25, 21)                                                                                             # the fire everybody ends the evening at
P('fw_stall_i', 17, 19); P('fw_stall_e', 24, 18); P('fw_stall_i', 28, 19); P('wr_tent_b', 31, 21); P('hb_tables', 28, 25); P('hb_barrel2', 27, 19); P('fw_stall_e', 21, 27); P('hb_keg', 24, 29)
P('hb_fish', 17, 24); P('fw_rack', 15, 22); P('hb_cask', 19, 25)
# ---- where the ring went in
P('pf_barricade', 13, 25); h.tile('fw_peg', (12, 25), (17, 30)); P('fw_sled', 15, 28); P('fw_floe0', 13, 33); P('fw_floe1', 16, 30); P('fw_floe0', 10, 33); P('fw_floe1', 15, 34); P('fw_floe0', 5, 34)
h.tile('fw_crack0', (16, 27), (19, 29)); h.tile('fw_crack1', (18, 28)); h.tile('fw_crack2', (17, 26), (15, 26))
h.tile('fw_tracks0', (15, 24), (16, 26), (18, 27), (19, 28), (20, 29))
# ---- the house by the water
h.house('wb_smoke', 8, 28); P('fw_wood', 4, 28); P('hb_rope', 6, 30); P('fw_rack', 3, 21); P('hb_barrel2', 4, 26)
# ---- the war-sleds, lined up at the gate and waiting for the horn
P('wr_sledfort', 34, 17); P('wr_sledfort', 39, 17); P('hb_crates4', 41, 23); P('fw_ban_i', 44, 16); P('hb_barrel2', 43, 16)
# ---- the furrier's
h.house('wb_short', 38, 28); P('hb_rugline', 32, 30); P('fw_sled', 34, 31)
# ------------------------------------------------ who lives here
L = h.life
L('MAMOSWINE', 37, 18, 'stands', face='right', why='is in harness, and waits for the horn'); L('MAMOSWINE', 43, 18, 'stands', face='right', why='is at the head of the line, and leans on the traces')
L('WYRDEER', 27, 17, 'walks', [(32, 18), (35, 22), (33, 26), (28, 30), (21, 31)], face='right', why='goes round with the post-sled as far as the hole, and is the only one who has learnt to come back backwards')
L('HERDIER', 28, 22, 'stands', face='left', why="is the handler's lead dog, and is looking at him"); L('LILLIPUP', 29, 23, 'grazes', why='wants to be a lead dog')
L('CUBCHOO', 19, 23, 'stands', face='up', why='is listening to the storyteller with its nose running'); L('SWINUB', 20, 23, 'stands', face='up', why='is listening to the storyteller'); L('SNOVER', 21, 23, 'stands', face='up', why="has heard it before, and knows the dragon's part by heart")
L('THIEVUL', 20, 26, 'bolts', why="is waiting for the fishmonger to look round")
L('ROOKIDEE', 26, 26, 'bolts', why='is after the crumbs under the tables'); L('ROOKIDEE', 28, 27, 'bolts', why='is after the crumbs under the tables')
L('FURFROU', 34, 30, 'stands', face='left', why="stands by the furrier's rack all day and is taken for the best coat on it")
L('ABOMASNOW', 28, 32, 'sleeps', why='was ploughed up with the bank, and has not noticed')
L('SEEL', 14, 30, 'swims', [(16, 31), (14, 32)], why="has had the cushions off the sled that went in"); L('DEWGONG', 8, 34, 'swims', [(14, 34), (4, 34)], face='right', why='comes under the ice from the harbour, now that there are places to come up')
L('URSARING', 19, 10, 'stands', face='down', why='bends the runners for the wright.  He does it by hugging them'); L('TEDDIURSA', 27, 9, 'sleeps', why='has been left the honey-pot')
L('FROSMOTH', 30, 20, 'flies', [(24, 21), (17, 17), (31, 16)], why='goes from fire to fire, and is not a moth that burns')
L('SLUGMA', 28, 10, 'stands', face='right', why="is the inn's, and keeps the top of the steps from icing over")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
