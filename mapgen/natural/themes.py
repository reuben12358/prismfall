"""natural/themes.py - what a stretch of country is made of. One wood, one rock, one ground, one road to a map (design/MAP_STUDY.md)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in (HERE, os.path.join(HERE, 'layouts')):
    if p not in sys.path: sys.path.insert(0, p)
import rkit as K
import rcompose as RC
from rkit import P1, STAMPS, KITS

import craftkit as CK
for _k, _a in (('kspA', 9944), ('kspB', 9947), ('kspC', 9976), ('kspD', 9979)):
    CK.SPECIES[_k] = ([[_a, _a + 1, _a + 2], [_a + 8, _a + 9, _a + 10]], [[_a + 16, _a + 17, _a + 18], [_a + 24, _a + 25, _a + 26]], 1)

SEAL = 505                                       # an empty tile you can't walk through


def _short(k):
    r = K.KITS[k]; d = dict(r); d['rows'] = [r['rows'][0], r['rows'][1], r['rows'][-1]]; return d


for _k in ('sh', 'shs'):
    if KITS.get(_k): KITS[_k + '3'] = _short(_k)

_T = json.load(open(os.path.join(HERE, 'data', 'natural_tints.json')))                 # tools/art/tint_natural.py
for _k, _v in _T['kits'].items():
    KITS['x' + _k] = dict(N=tuple(_v['N']), W=_v['W'], E=_v['E'], rows=[tuple(r) for r in _v['rows']], inW=tuple(_v['inW']), inE=tuple(_v['inE']), l0=False); KITS['x' + _k + '3'] = _short('x' + _k)
STAMPS.update(_T['stamps']); TINT = _T['tiles']

GRASS = ('tiles', K.SH_GRASS)
SNOW = ('tiles', K.SNOW_GROUND)
PALE = ('noise', [P1('S_f%d' % i) for i in range(4)])
SLATE = ('noise', [P1('L_f%d' % i) for i in range(4)])
EARTH = ('noise', [P1('E_f%d' % i) for i in range(4)])


def auto(name, game='rejuvenation'): return ('auto', name, game)
def patch(p): return ('patch', p)


HEDGE = [4852, 4853, 4854]
FL = {'red': [5630, 5642], 'mixed': [5638, 5650, 5646], 'pink': [5639, 5651], 'blue': [4939], 'white': [4941], 'purple': [5658, 5646]}

_TT = TINT
BASE = dict(ground=GRASS, shade=True, lane=auto('DirtDark'), trail=auto('DirtDark'), kit='sh3', two=['tr_pine'], three=['tr_oak'], accent=[], hedge=HEDGE, shrub=['nt_shrub0'], rocks=['E_rock0', 'E_rock1'],
            boulder=['nt_boulder'], flowers=FL['mixed'], tall=[4838], water=auto('Sea(Grass)'), lava=None, lamp=None, massif=0.36, fill='wood', cover=0.0, open=1.0, grass=1.0, lily=False, follow=False)


def T(**k): return dict(BASE, **k)


THEMES = {
    'meadow': T(),
    'oakwood': T(two=['tr_pine2'], three=['tr_oak2'], accent=['tr_oak'], flowers=FL['blue']),
    'pinewood': T(two=['nt_pine_a'], three=['nt_teal_a'], flowers=FL['white']),
    'autumn': T(two=['nt_pine_red'], three=['nt_tree_red'], accent=['nt_olive'], flowers=FL['red'], kit='sh3'),
    'lime': T(two=['nt_pine_sh'], three=['nt_round_sh'], flowers=FL['pink']),
    'blossom': T(two=['nt_pine_pink'], three=['nt_blossom'], accent=['nt_tree_pink'], flowers=FL['pink'], kit='shc'),
    'bluewood': T(two=['nt_pine_blue'], three=['nt_tree_blue'], flowers=FL['blue'], kit='shs3'),
    'purplewood': T(two=['nt_pine_a'], three=['nt_tree_purp'], accent=['nt_tree_blue'], big=0.4, flowers=FL['purple'], kit='shs3'),
    'snow': T(ground=SNOW, shade=False, lane=auto('Packed Snow', 'pf'), trail=auto('Packed Snow', 'pf'), kit='shs3', two=['x_pine_snow'], three=['sp:snow0', 'sp:snow1'], hedge=_TT['hedge_snow'], shrub=[], rocks=[10551, 10371], boulder=['ck_boulder'],
              flowers=[9725], tall=[8331], water=auto('Still water snow', 'reborn')),
    'spruce': T(ground=SNOW, shade=False, lane=auto('Packed Snow', 'pf'), kit='shs3', two=['x_pine_snow'], three=['sp:kspA', 'sp:kspB'], hedge=_TT['hedge_snow'], shrub=[], rocks=[10551, 10371], boulder=['ck_boulder'],
                flowers=[9725], tall=[8331], water=auto('Still water snow', 'reborn')),
    'silk': T(two=['nt_pine_a'], three=['sp:silk0', 'sp:silk1'], accent=['nt_teal_a'], flowers=FL['white'], kit='xgrey3', rocks=_TT['rock_grey']),
    'coast': T(two=['nt_pine_a'], three=['nt_teal_a'], kit='shc', rocks=_TT['rock_grey'], beach=True, water=auto('Ocean'), flowers=FL['white']),
    'marsh': T(two=['nt_pine_a'], three=['nt_olive'], kit='xmoss3', rocks=_TT['rock_moss'], flowers=FL['purple'], lane=auto('DirtDark')),
    'gloom': T(two=['nt_pine_blue'], three=['nt_tree_purp'], accent=['nt_tree_blue'], kit='xslate3', rocks=_TT['rock_slate'], flowers=FL['purple']),
    'gloam': T(two=['nt_pine_blue'], three=['nt_tree_blue'], accent=['nt_blossom', 'nt_tree_purp'], kit='xviolet3', rocks=_TT['rock_violet'], flowers=FL['pink']),
    'sallow': T(two=['nt_pine_red'], three=['nt_olive'], accent=['nt_tree_red'], kit='xearth3', rocks=_TT['rock_earth'], flowers=FL['red']),
    'canyon': T(stairs=K.STAIRS_STONE, ground=EARTH, shade=False, patch='E_floorpatch_', lane=patch('E_floorpatch_'), kit='xrust3', fill='mesa', cover=0.35, two=['x_pine_rust'], three=['x_tree_rust'], hedge=_TT['hedge_rust'], shrub=[],
                rocks=_TT['rock_rust'], boulder=['dk_boulder'], flowers=_TT['hedge_rust'], tall=[17519], water=auto('Still water')),
    'slag': T(stairs=K.STAIRS_STONE, ground=EARTH, shade=False, patch='E_floorpatch_', lane=patch('E_floorpatch_'), kit='xbasalt3', fill='mesa', cover=0.2, two=['x_pine_char'], three=['x_dead_char'], hedge=_TT['hedge_char'], shrub=[],
              rocks=_TT['rock_basalt'], boulder=['ck_boulder'], flowers=_TT['hedge_ash'], tall=[17519], water=auto('Cave Pool', 'pf')),
    'lamplit': T(water=auto('Still water'), two=['tr_pine2'], three=['tr_oak2'], kit='xgrey3', rocks=_TT['rock_grey'], lane=auto('Gravel Spring', 'pf'), lamp='lm_arclamp', flowers=FL['blue']),
    'alpine': T(two=['nt_dpine_sh'], three=['nt_dark_sh'], kit='xgrey3', rocks=_TT['rock_grey'], flowers=FL['white'], massif=0.6),
    # islands in the air
    'sky': T(fill='void', two=['nt_pine_sh'], three=['nt_round_sh'], kit='xgrey3', rocks=_TT['rock_grey'], flowers=FL['white'], tall=[4838], lane=auto('Gravel Spring', 'pf'), water=auto('Still water'), stairs=K.STAIRS_STONE),
    'umbra': T(fill='void', ground=SLATE, shade=False, patch='L_floorpatch_', lane=patch('L_floorpatch_'), kit='xviolet3', two=['x_pine_night'], three=['x_tree_night'], accent=['nt_tree_purp'], hedge=_TT['hedge_night'], shrub=[],
               rocks=_TT['rock_violet'], flowers=_TT['hedge_glass'], tall=[8311], water=auto('Cave Pool', 'pf'), stairs=K.STAIRS_STONE),
    # islands in the sea: sand by the water, turf further in
    'isle': T(ground=auto('Sand shore_2'), shade=False, turf=True, beach=True, lane=None, two=['nt_pine_a'], three=['nt_teal_a'], kit='xsandstone3', rocks=_TT['rock_sandstone'], flowers=FL['pink'], tall=[10599], water=auto('Ocean'), massif=0.2),
    # the dark countries
    'night': T(stairs=K.STAIRS_STONE, ground=SLATE, shade=False, patch='L_floorpatch_', lane=patch('L_floorpatch_'), kit='xslate3', two=['x_pine_night'], three=['x_tree_night'], accent=['nt_tree_purp'], hedge=_TT['hedge_night'], shrub=[], rocks=_TT['rock_slate'],
               flowers=_TT['hedge_glass'], tall=[8311], water=auto('Cave Pool', 'pf')),
    'glass': T(ground=PALE, shade=False, patch='S_floorpatch_', lane=patch('S_floorpatch_'), kit='xgrey3', two=['x_pine_glass'], three=['x_tree_glass'], hedge=_TT['hedge_glass'], shrub=[], rocks=_TT['rock_grey'], flowers=_TT['hedge_glass'],
               tall=[8311], water=auto('Still water')),
    'bone': T(stairs=K.STAIRS_STONE, ground=PALE, shade=False, patch='S_floorpatch_', lane=patch('S_floorpatch_'), kit='xsalt3', fill='mesa', cover=0.16, two=['x_pine_ash'], three=['x_dead_bone'], hedge=_TT['hedge_ash'], shrub=[], rocks=_TT['rock_grey'],
              flowers=_TT['hedge_ash'], tall=[17519], water=auto('Still water')),
    # dry country: rock for walls, not trees
    'desert': T(ground=auto('Dirt'), shade=False, lane=patch('cs_wet_'), stairs=K.STAIRS_STONE, kit='xsandstone3', fill='mesa', cover=0.12, two=['x_pine_dry'], three=['x_dead_bone'], hedge=_TT['hedge_dry'], shrub=[],
                rocks=_TT['rock_sandstone'], boulder=['dk_boulder'], flowers=_TT['hedge_dry'], tall=[17519], water=auto('Sea(Grass)')),
    'ash': T(stairs=K.STAIRS_STONE, ground=PALE, shade=False, patch='S_floorpatch_', lane=patch('S_floorpatch_'), kit='xbasalt3', fill='mesa', cover=0.22, two=['x_pine_ash'], three=['x_dead_char'], hedge=_TT['hedge_char'], shrub=[],
             rocks=_TT['rock_basalt'], boulder=['ck_boulder'], flowers=_TT['hedge_ash'], tall=[13622], water=auto('Cave Pool', 'pf'), lava=auto('Magma', 'pf')),
    'lava': T(stairs=K.STAIRS_STONE, ground=SLATE, shade=False, patch='L_floorpatch_', lane=patch('L_floorpatch_'), kit='xbasalt3', fill='mesa', cover=0.1, two=['x_pine_char'], three=['x_dead_char'], hedge=_TT['hedge_char'], shrub=[],
              rocks=_TT['rock_basalt'], boulder=['ck_boulder'], flowers=_TT['hedge_char'], tall=[13622], water=auto('Cave Pool', 'pf'), lava=auto('Magma', 'pf')),
}


def cave(floor, mass, rock, spikes, tints, **k):
    G = {'S': PALE, 'L': SLATE, 'E': EARTH}[floor]
    return T(**dict(dict(ground=G, shade=False, patch=floor + '_floorpatch_', lane=None, mass=mass, kit='x%s3' % rock, fill='cave', two=[], three=[], hedge=_TT['rock_' + rock], shrub=[], rocks=_TT['rock_' + rock], spikes=spikes,
                         flowers=[_TT['rock_' + rock][0]], tall=[10599], water=auto('Cave Pool', 'pf'), open=1.5, bank=0.6, boulder=['x_boulder_' + rock], stairs=K.STAIRS_STONE, sconce='cv_walllamp'), **k))


THEMES.update({
    'c_earth': cave('E', 'E', 'earth', ['E_stal', 'E_rock0', 'E_rock1'], 0),
    'c_root': cave('E', 'E', 'moss', ['E_stal', 'E_rock0', 'nt_bush0', 'nt_bush1'], 0, sconce=None),
    'c_sand': cave('E', 'E', 'sandstone', ['E_stal', 'E_rock0', 'E_rock1'], 0),
    'c_slate': cave('L', 'L', 'slate', ['L_stal', 'L_rock0', 'L_rock1'], 0),
    'c_ice': cave('S', 'L', 'ice', ['cr_blue_c', 'cr_clear_c', 'S_rock0', 'cr_blue_e'], 0, sconce=None),
    'c_crystal': cave('S', 'S', 'violet', ['cr_purple_c', 'cr_pink_c', 'S_stal', 'cr_purple_e'], 0, sconce=None),
    'c_dark': cave('L', 'L', 'basalt', ['L_stal', 'L_rock0', 'cr_grey_c'], 0),
    'c_salt': cave('S', 'S', 'salt', ['cv_xsalt', 'S_stal', 'S_rock0'], 0, water=auto('Salt Lake', 'pf')),
    'c_grey': cave('S', 'S', 'grey', ['S_stal', 'S_rock0', 'S_rock1'], 0),
    'c_mire': cave('S', 'S', 'moss', ['S_stal', 'S_rock0', 'cr_green_c'], 0, water=auto('Sea Cave', 'pf')),
    'c_fire': cave('E', 'E', 'basalt', ['E_stal', 'E_rock0', 'cr_red_c'], 0, lava=auto('Magma', 'pf')),
    'c_sea': cave('S', 'L', 'ice', ['S_stal', 'cv_xsea', 'S_rock0'], 0, sconce=None, water=auto('Sea Cave', 'pf')),
    'under': cave('L', 'L', 'violet', ['L_stal', 'cr_purple_c', 'L_rock0'], 0, flowers=[P1('cv_fung0'), P1('cv_fung1')], water=auto('Cave Pool', 'pf'), open=3.0),       # the city under the city
    'c_rust': cave('L', 'L', 'rust', ['L_rock0', 'L_rock1', 'L_stal'], 0),
})
