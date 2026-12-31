"""Lower Crownhaven, the Pilgrims' Quarter (497).
What it is: the hole in the city wall.  The stone ran out before they got round to this corner, and people moved into the gap; and on the night the glass came down they hung lanterns in it, so that anybody outside could find
the way home, and they've hung them out every night since.
The big thing: that gap.  The great white wall comes in from the north and just stops, five courses high, with the last blocks lying where they were put down; it starts again along the bottom; and in between there's a ledge,
some grass, and nothing at all to stop the wind.
Who lives here: whoever came for one night ten years ago and stayed.  They feed anybody.
The small places: the soup queue, out of the door, along the street and down the steps; the candles at the end of the ledge; the tents of those the hostels had no room for; the washing.
Heights: 0 outside, 4 the court and the ledge, 6 the street along the top, 9 the city."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
class Town(Sketch):
    """the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        a = themes.TINT['street_pale'][0]
        for y, x in np.argwhere(self.c == '_'):
            if L[1, y, x] == a or L[1, y, x] >= a + 48 and L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
            elif L[0, y, x] < 28400: L[0, y, x] = a
        cob = RC.vauto('pf', 'Saltmere Cobbles', 0)
        for y, x in np.argwhere((self.c == '+') | (self.c == '_') & (L[0] >= 384) & (L[0] < 28400)):
            if self.c[y, x] == '+': L[0, y, x] = cob
            if cob <= L[1, y, x] < cob + 48: L[1, y, x] = 0
        super().late(L)
d = Canvas(44, 32, '+')
# ---- the ledge: turf, and the way people have worn across it
d.area('.', (-1, 16), (4, 16), (4, 23), (9, 24), (13, 25), (15, 27), (15, 29), (14, 32), (-1, 32)); d.run('=', 2, (12, 23), (11, 26), (8, 27), (6, 27))
# ---- the way in from the strangers' street, as far as the well; and the top street
d.run('_', 3, (47, 16), (38, 16), (33, 17), (27, 17), (23, 16)); d.run('_', 2, (47, 11), (29, 11), (24, 12), (14, 12), (12, 11), (5, 11))
COVER = d.text()
h = Town(44, 32, 55, rock('chalk'), "0-31| 0", COVER, {}, water=('auto', 'Ocean', 'rejuvenation'), roads=[('street', 'pale'), ('auto', 'DirtDark', 'rejuvenation'), ('auto', 'Saltmere Cobbles', 'pf')], steps='chalk')
# ---- the ledge, and how it ends
edge(h, 4, (0, 16), (1, 17), (2, 19), (3, 26), (4, 29), (14, 31)); edge(h, 3, (0, 17), (1, 19), (2, 26), (3, 29), (4, 30), (13, 31)); edge(h, 2, (0, 19), (1, 26), (2, 29), (3, 30), (4, 31)); edge(h, 1, (0, 26), (1, 29), (2, 30), (3, 31))
# ---- the top street, and the city over it
edge(h, 6, (0, 12), (18, 13), (27, 12), (39, 13)); edge(h, 5, (0, 13), (17, 14), (28, 13), (38, 14))
edge(h, 9, (0, 1), (13, 0), (31, 1)); edge(h, 8, (0, 2), (14, 1), (30, 2)); edge(h, 7, (0, 3), (15, 2), (29, 3))
h.ridges = True; h.settle()
for x, y, w, n in ((21, 13, 3, 2), (12, 12, 2, 2), (36, 12, 2, 2)): h.flight(x, y, w, n, 'chalk')
h.c[(h.c == '.') & (d.g != '.') & (d.g != '=')] = '+'                                                            # a road that's been squared up to its steps leaves cobbles, not turf
P1, PALE = K.P1, themes.TINT['street_pale'][0]; h.raws += [(0, x, y, PALE) for (x, y), k in h.roles().items() if h.ht[y, x] > 4]
# ---- the wall: its top, its edge on the town side, and how high it is where it stops
def course(x0, x1, y, *rows):
    for j, n in enumerate(rows):
        for x in range(x0, x1 + 1): t = n + ('m' if '_N' in n or x0 < x < x1 else 'w' if x == x0 else 'e'); h.raws += [(0, x, y + j, PALE), (1, x, y + j, P1(t)), (2, x, y + j, 0)]
h.raws += [(z, x, y, [PALE, P1('lmw_E') if x == 4 else 0, 0][z]) for x in range(5) for y in range(0, 12) for z in (0, 1, 2)]
course(2, 4, 11, 'lmw_lip', 'lmw_face', 'lmw_face', 'lmw_face', 'lmw_base'); course(0, 1, 12, 'lmw_lip', 'lmw_face', 'lmw_face', 'lmw_face', 'lmw_base')
h.raws += [(z, x, 31, [PALE, P1('lmw_N' + ('w' if x == 15 else 'm')), 0][z]) for x in range(15, 44) for z in (0, 1, 2)]
DOORS = []
def street(*who):
    for n, x, y in who: a, b = K.STAMPS[n]['door']; h.put(n, x, y - b); DOORS.append((x + a, y))
def known(*who):
    for n, x, y in who: h.house(n, x, y); DOORS.append((x, y))
known(('th_r', 6, 9), ('th_l', 11, 9), ('wh_f', 17, 9), ('th_v', 25, 9), ('th_o', 29, 9), ('th_ap', 34, 9), ('th_d', 6, 23), ('th_aj', 10, 22), ('th_u', 34, 22), ('th_ak', 18, 28), ('th_an', 25, 28), ('th_q', 32, 29))
street(('th_k', 39, 9), ('th_f', 40, 25))
h.knock = DOORS
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def cut(name, new, y0, y1): S = K.STAMPS[name]; K.STAMPS[new] = dict(S, h=y1 - y0 + 1, layers=[L[y0:y1 + 1] for L in S['layers']])
cut('gl_tables', 'ch_table', 0, 1); cut('hb_tubs', 'ch_tub', 0, 1)
# ---- what was left over: the last of the blocks, lying where they were put down.  One's by the well, and the mason has it to lean on
K.STAMPS['ch_block'] = dict(w=2, h=2, layers=[[[0, 0], [0, 0]], [[P1('lmw_facew'), P1('lmw_facee')], [P1('lmw_basew'), P1('lmw_basee')]], [[0, 0], [0, 0]]])
put(('ch_block', 5, 14), ('ch_block', 9, 14), ('ch_block', 25, 20))
# ---- the lanterns in the gap: seven of them, along the edge, and nothing past them
put(*(('pf_lantern', x, y - 2) for x, y in ((2, 10), (3, 16), (4, 18), (5, 25), (10, 28), (12, 28), (14, 28))))
# ---- the shrine at the end of the ledge, and everybody's candle
put(('pf_shrine', 5, 26)); h.tile('cr_yellow_c', (6, 25), (7, 25), (8, 26), (9, 28), (11, 28))
# ---- the kitchen, the vegetables, the well
put(('fw_wood', 13, 10), ('hb_barrel2', 14, 8), ('ch_table', 27, 10), ('hb_boxes', 20, 7), ('pf_well', 21, 18), ('gl_lamp', 20, 14), ('gl_lamp', 24, 14), ('gl_lamp', 38, 13), ('gl_lamp', 17, 28))
# ---- those the hostels had no room for
put(('wr_tent_r', 13, 16), ('wr_tent_w', 16, 17), ('wr_tent_b', 28, 19), ('wr_tent_bone', 36, 22), ('wr_firering', 16, 21), ('pf_logbench', 13, 20), ('wr_sacks', 31, 21), ('wr_supply', 36, 9), ('hb_barrel2', 31, 17))
# ---- the washhouse, its yard, and what's strung from one window to the next
put(('ch_tub', 20, 25), ('hb_washline', 20, 22), ('hb_washline', 20, 27), ('hb_washline', 41, 27), ('hb_barrel2', 30, 22), ('pf_signpost', 36, 18), ('hb_crates4', 40, 13), ('pf_wagon', 37, 28), ('hb_barrel2', 34, 24)); h.put('pf_p_laundry', 24, 6, base=90)
for n, x, y in (('pf_lstring0', 5, 8), ('pf_lstring2', 8, 8), ('pf_lstring1', 32, 7), ('pf_lstring0', 33, 7), ('pf_lstring2', 34, 7), ('pf_lstring1', 35, 7), ('pf_lstring0', 32, 26), ('pf_lstring2', 33, 20)): h.put(n, x, y, base=90)
# ---- who's here
L = h.life
for who, x, y, f, w in (('SWINUB', 20, 11, 'left', "is next: came down with the Isenmar people, and it's the smell"), ('NUMEL', 21, 12, 'left', 'came with an Ashkaar family; it could walk past the Swinub and has not thought of it'), ('BUNNELBY', 21, 13, 'up', 'is from Elowen, and is holding a place for six'),
                        ('CROAGUNK', 21, 14, 'up', 'is from Nadir, and has its own bowl'), ('TRAPINCH', 21, 15, 'up', "is from Ossaria, and will have it cold if they've got it"), ('PACHIRISU', 20, 16, 'right', 'is from Zenith, and this is its second time round'), ('SLAKOTH', 19, 16, 'right', 'is last, and does not mind')): L(who, x, y, 'stands', face=f, why=w)
L('KRABBY', 30, 11, 'stands', face='left', why='chops the carrots; nobody taught it'); L('VULPIX', 11, 27, 'stands', face='left', why='goes along and lights the ones the wind has had'); L('EEVEE', 5, 24, 'stands', face='right', why="was the granddaughter's, and sits on her step at the time she used to come in", turns=False)
L('GOLETT', 7, 16, 'stands', face='left', why='was laying the wall; it is still waiting for somebody to pass it the next block', turns=False); L('NOCTOWL', 3, 9, 'stands', face='left', why='sits by the first lantern and looks out for people, all night')
L('QUAXWELL', 21, 24, 'stands', face='down', why='does the sheets, very fast and extremely well, and hopes it is being watched'); L('KOMALA', 34, 29, 'sleeps', why='has the cot by the door of the annex; it has had it ten years and nobody has ever seen it awake')
L('SKITTY', 17, 21, 'sleeps', why='sleeps by whichever tent has the fire'); L('MUDBRAY', 41, 11, 'stands', face='left', why='brings the blankets round to the Aid House, and has one on')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
