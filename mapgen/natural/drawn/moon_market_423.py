"""Underveil, the Moon Market (423).
1. What it is: the only light the city's got comes past the end of this street, and they've put up a roof to keep it out.  The roof's cloth, sewn together out of whatever there was, and the moon the market's named
   after is the hole in it.
2. The one big thing: the moon.  A round of daylight on the ground at the foot of the steps, with the whole market set out round the edge of it and nobody's stall in it.
3. Who lives here: whoever likes it dark, and whoever's hired by the hour to be a candle.  And two Clefairy, who came for the moon and haven't been told.
4. Small places: the stall with nothing on it; the stall that burned; the kennel, with somebody waiting outside; the Kecleon's stall and, next to it, the Kecleon; the astronomer, who had the bright idea of moving
   here for the dark and has one hole to look through.
There isn't one lamp-post.  A trader has a rug, a candle, and the light turned down.
5. What it's built of: cloth.  There are only three houses in it, and they're here because they don't need to be seen: a tavern that was a lamp store, a mask shop that was the front of somebody's theatre, and the boarded-up
   brick box the astronomer rents.  The rest of what you see over the stalls is the backs of the tiers: nobody's front door's in here, and nobody would say so if it was.
6. Its own building: the mask shop, a violet front with pillars and nothing at all behind it.
Heights: 0 the market, 4 the terrace.  The water's the cathedral's, on its way under the street to the lake."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 38
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
R((4, 12), (6, 8), (12, 7), (17, 5), (26, 6), (33, 7), (36, 6), (42, 6), (46, 9), (46, 16), (40, 17), (28, 19), (19, 19), (8, 17), (4, 16))
R((3, 21), (6, 18), (16, 15), (32, 15), (42, 17), (46, 20), (45, 28), (43, 36), (34, 37), (28, 34), (27, 39), (20, 39), (20, 35), (13, 36), (8, 33), (3, 28))
# ---- the cathedral's water: in at the top right, over the edge, across under the street, and out by the wall on the left
d.run('~', 3, (44.5, -2), (44.5, 25), (42, 28), (36, 29), (30, 28), (24, 27), (18, 26.5), (14, 28), (10, 31), (5, 32.5), (-2, 32.5)); d.area('~', (18, 25), (30, 25), (31, 28), (29, 30), (20, 30), (18, 28))
# ---- the streets
r = lambda w, *p: d.run('_', w, *p, on='.')
r(4, (24, 40), (24, 25)); d.area('_', (17, 20), (20, 17), (28, 17), (31, 20), (31, 25), (28, 26), (19, 26), (16, 24), on='.'); r(3, (17, 23.5), (7, 22.5), (5, 24), (6, 26.5), (12, 26.5)); r(3, (31, 23.5), (41, 23)); r(2, (41, 23), (41, 18)); r(3, (7.5, 23), (7.5, 18)); r(8, (24, 19), (24, 14)); r(3, (24, 12.5), (9, 12.5)); r(3, (24, 12.5), (38, 12.5)); r(2, (21, 31), (15, 32), (13, 34)); r(2, (27, 31.5), (35, 33))
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (4, 9), (8, 8), (8, 11), (6, 14), (4, 14)); G('v', (41, 17), (46, 20), (46, 27), (42, 26), (42, 20)); G('a', (3, 20), (7, 18), (12, 17), (11, 21), (4, 22)); G('v', (28, 6), (34, 8), (34, 10), (30, 9), (27, 9)); G('v', (30, 34), (36, 32), (43, 31), (43, 36), (34, 37)); G('a', (8, 33), (12, 32), (12, 36), (9, 35)); G('v', (18, 33), (20, 34), (20, 37), (17, 36)); G('v', (3, 24), (4, 24), (5, 30), (3, 29))
COVER = d.text()
KEY = dict(v='tg_violet', a='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Lit(W, H, 60, rock('night'), "0-37| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='bone', shade='n', hedge='night', ground=G4)
Y, X = np.mgrid[0:H, 0:W]; h.lit = (X - 23.5) ** 2 + (Y - 23.5) ** 2 <= 4.95 ** 2                                       # the moon
g = h.c != '#'
for i in range(4): edge(h, 4 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 16, 0), (8, 15, 0), (18, 15, 0), (30, 15, 0), (41, 15, 0))])
far = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
s = Canvas(W, H, '3'); s.area('1', (-1, 34), (12, 35), (20, 37), (27, 37), (34, 36), (43, 35), (49, 29), (49, 39), (-1, 39))
h.ht += np.minimum(far, s.g.astype(int)); h.rocky |= ~g; h.settle(); h.ridges = True; h.wild[:] = False
h.raws += [(0, int(x), int(y), K.P1('L_m%d%s' % (min(3, max(0, (far[y, x] - 1) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere((far > 0) & ~h.lit)]
h.flight(20, 15, 8, 4, 'night'); h.flight(6, 15, 3, 4, 'night'); h.flight(40, 15, 2, 4, 'night')
h.planks(22, 25, 25, 30, 'pier'); h.planks(34, 27, 35, 31, 'pier'); h.raws += [(1, x, y, K.P1('bw_h')) for y in range(25, 29) for x in range(22, 26) if h.lit[y, x]]          # it falls on the planks as well
P1 = K.P1
for n, x, y in (('gl_cottage', 9, 11), ('ap_brickb', 37, 11)): h.house(n, x, y)
for n, x, y in (('ap_nightclub', 12, 15), ('hg112', 18, 1), ('ap_brickv', 28, 0), ('hg110', 23, 1)): h.put(n, x, y)
def rug(kind, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            k = ('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else ''); h.raws.append((2, x, y, P1('mn_rug%s_%s' % (kind, k or 'c'))))
# ================ the pitches: a rug, a candle, and what there is
rug('R', 16, 23, 18, 24); rug('G', 29, 23, 31, 24); rug('B', 35, 22, 38, 23); rug('R', 16, 30, 18, 31); rug('B', 13, 33, 16, 34); rug('G', 38, 33, 41, 34)
for n, x, y in (('pf_stall0', 16, 21), ('mn_dt_cand', 19, 21), ('lm_stall_c', 29, 21), ('hb_lamp2', 32, 20), ('hb_lamp2', 28, 20), ('mn_dt_cand', 33, 20), ('pf_stall4', 35, 20), ('hb_boxes', 38, 20), ('mn_dt_cand', 34, 21),
                ('hb_boxes', 14, 30), ('mn_dt_cand', 19, 30), ('lm_cobbler', 16, 29), ('hb_tables', 27, 30), ('mn_dt_cand', 30, 31), ('mn_bust', 12, 33), ('mn_globe', 13, 32), ('mn_mirror', 17, 32), ('mn_dt_cand', 14, 32), ('pf_stall2', 38, 31), ('mn_dt_cand', 41, 32), ('pf_signpost', 20, 33),
                ('pf_stall1', 18, 6), ('mn_dt_cand', 21, 7), ('lm_stall_a', 24, 6), ('mn_dt_cand', 27, 7), ('hb_barrel2', 13, 10), ('hb_barrel2', 7, 9)): h.put(n, x, y)
# ================ the stall with no goods, and the one that burned
h.raws += [(2, 14 + i, 7, int(K.STAMPS['pf_p_awning']['layers'][1][0][i] or K.STAMPS['pf_p_awning']['layers'][2][0][i])) for i in range(3)]; h.put('dl_post', 14, 8); h.put('dl_post', 16, 8)
for n, x, y in (('dl_post', 32, 8), ('fw_smoke_a', 33, 6), ('lm_junk0', 33, 8), ('L_rubble1', 35, 8), ('x_boulder_basalt', 31, 9)): h.put(n, x, y)
h.raws += [(2, x, y, P1(n)) for x, y, n in ((34, 8, 'wr_ember0'), (32, 9, 'wr_ember1'), (33, 10, 'wr_ember2'), (36, 9, 'L_rubble0'))]
# ================ the kennel
for x in range(6, 13): h.put('qy_rail_' + ('w' if x == 6 else 'e' if x == 12 else 'm'), x, 24)
for x in (6, 8, 10, 12): h.put('cv_gate_shut', x, 25)
# ================ the roof, where you can see it: what's hanging down from the seams, and the shade of it
AW = [int(K.STAMPS['pf_p_awning']['layers'][1][0][i] or K.STAMPS['pf_p_awning']['layers'][2][0][i]) for i in range(3)]
for x0, y, cloth in ((5, 13, 'AAAAAArrAAA'), (28, 13, 'AAAbbAAAAAAyyAA'), (17, 9, 'AAArrAA'), (4, 20, 'AAAbbAAA'), (28, 19, 'AAAAAA'), (31, 25, 'AAAyyAAAA'), (21, 32, 'AArrAAA'), (20, 36, 'AAAbbAAA'), (6, 30, 'AAA')):          # sewn together out of whatever there was
    for i, c in enumerate(cloth):
        x = x0 + i; first, last = i == 0 or cloth[i - 1] != 'A', i == len(cloth) - 1 or cloth[i + 1] != 'A'
        if h.c[y, x] not in '#~': h.raws += [(2, x, y, AW[0 if first else 2 if last else 1] if c == 'A' else P1('dl_cloth_%s%d' % (c, x % 2)))]
        if h.c[y + 1, x] not in '#~' and h.ht[y + 1, x] == h.ht[y, x]: h.raws += [(2, x, y + 1, P1('L_shadow'))]
L = h.life
L('CLEFAIRY', 20, 24, 'grazes', why='came for the moon'); L('CLEFAIRY', 26, 24, 'grazes', why='came for the moon; is beginning to wonder, since it never sets'); L('LUNATONE', 23, 18, 'flies', [(27, 20), (28, 25), (23, 28), (19, 24), (20, 19)], why='goes round the edge of it all day and thinks it has found a relation')
L('UMBREON', 30, 25, face='left', why='sits just outside the light and looks at it'); L('HOUNDOUR', 9, 27, 'sleeps', why="its mother's in the middle cage"); L('KECLEON', 36, 33, face='right', why="that's its stall; it is not at its stall, it is over here and you haven't seen it")
L('MIMIKYU', 12, 22, face='right', why="the mask shop's best customer"); L('GENGAR', 17, 19, face='down', why="tries them on when there's nobody looking, and there's never anybody looking"); L('GRAFAIAI', 33, 23, face='right', why='did the picture; Zara did the words')
L('MURKROW', 31, 11, 'grazes', why='waits for the scraps from the noodles that are not there any more'); L('LITWICK', 22, 10, face='down', why='hired by the hour'); L('LITWICK', 28, 9, face='down', why='hired by the hour, on its break'); L('LITWICK', 39, 23, face='left', why='hired by the hour')
L('GIMMIGHOUL', 20, 31, face='down', why='in with the stock; there is a price on it'); L('MEOWTH_1', 29, 33, face='up', why='can see all the hands at the table'); L('PURRLOIN', 18, 33, 'bolts', why="has a hand in the rumour man's boxes")
L('HOOTHOOT', 35, 10, face='down', why="the astronomer's; it's the only clock down here that doesn't need winding"); L('SCRAFTY', 26, 35, face='left', why='on the door, to say who may come in; says nothing'); L('TRUBBISH', 13, 12, 'sleeps', why='behind the tavern, full')
L('SKUNTANK', 33, 35, 'sleeps', why='nobody has asked it to move'); L('CHINCHOU', 44, 23, 'swims', [(44, 25), (42, 28), (38, 29)], why='carries its own'); L('BARBOACH', 10, 31, 'swims', [(5, 32), (3, 32)], why='on its way under the wall')
h.knock = ((9, 11), (37, 11), (13, 20))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
