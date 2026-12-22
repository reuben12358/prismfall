"""Doors, stairs and map exits that did not work as a door should (Claude, 2026-12-19; Reuben: "go thru each and every
map and make sure that all the doors / stairs and map elements that should result in a map transition are working as
intended. if they arent then fix them"). Found by tools/audit/doors.py; the list is in design/DOORS.md.

A layer, so the maps' own layouts are untouched and a regenerated spec gets the fixes back
(tools/rerun_story_layers.sh runs this after every other story_* layer):

  RELAND   the way back from B set the player down far from the door they had used on A (17 to 57 tiles): it lands by
           the door now
  EXTEND   an exit strip narrower than the opening it stands in: the player walked to the map's edge beside it and
           nothing happened. The strip covers the opening
  RETURNS  a walk-through exit with no door back at the other end: the Siege Camp's road to Glasswake, the Rimed
           Sands' road to Skaldfast, the root curtain under Grudgestone Quarry (it only talked), Crownhaven's south
           gate (it skipped the Coronation Road)
  SHARED   two maps' exits arrive at one gate, whose way back knew only one of them: the gate sends you back the way
           you came (the Looking-Glass Wood's west trail; Underveil's north-east gate)
  NEW      map art that is a way through with nothing on it: the ladder shaft in Gullcry Caves (the floor below could
           not be reached at all), the Skyport steps and the Council Ward stair in Lumen (both districts could not be
           reached), the skiff under Ebbmouth's quay (the Sea Grotto could not be reached)
  EARLY    six side roads that let a reboot save walk into Act IV-V ground in any chapter: shut on a reboot save
           until the chapter that goes there (old saves are untouched)

The shut and open lines are Gemini's (her post-game outline's item 8, 2026-12-22), in place of my placeholders.

    python3 -I layouts/story_zzz_door_fixes.py && python3 -I build.py <ids it prints> --no-preview
"""
import copy
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_act1_walk import spec_events
from story_reboot_ch1 import page, ev

TAG = 'door_fixes'
DIR = {'down': 2, 'left': 4, 'right': 6, 'up': 8}
BACK = {"script": "pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)"}
XFER = re.compile(r'(player_new_map_id\s*=\s*)(\d+)(\s*[;\n]\s*\$game_temp\.player_new_x\s*=\s*)(\d+)'
                  r'(\s*[;\n]\s*\$game_temp\.player_new_y\s*=\s*)(\d+)(\s*[;\n]\s*\$game_temp\.player_new_direction\s*=\s*)(\d+)')


def go(mid, x, y, d, se='Door exit'):
    return {'script': 'pbSEPlay("%s", 80, 100)\npbFadeOutIn do\n  $game_temp.player_new_map_id = %d\n'
                      '  $game_temp.player_new_x = %d\n  $game_temp.player_new_y = %d\n'
                      '  $game_temp.player_new_direction = %d\n  $scene.transfer_player\nend' % (se, mid, x, y, DIR[d])}


def walk(obj, fn):
    """fn over every string of a command tree, in place"""
    if isinstance(obj, list):
        for i, v in enumerate(obj):
            if isinstance(v, str): obj[i] = fn(v)
            else: walk(v, fn)
    elif isinstance(obj, dict):
        for k, v in list(obj.items()):
            if isinstance(v, str): obj[k] = fn(v)
            else: walk(v, fn)


def retarget(e, old_map, new):
    """every transfer of e to old_map goes to new = (map, x, y, dir) instead"""
    nm, x, y, d = new
    hits = [0]
    if isinstance(e.get('to'), dict) and e['to'].get('map') == old_map:
        e['to'] = {'map': nm, 'x': x, 'y': y, 'dir': d}; hits[0] += 1

    def fn(s):
        def sub(m):
            if int(m.group(2)) != old_map: return m.group(0)
            hits[0] += 1
            return '%s%d%s%d%s%d%s%d' % (m.group(1), nm, m.group(3), x, m.group(5), y, m.group(7), DIR[d])
        s = XFER.sub(sub, s)
        return s.replace('Data/Map%03d.rxdata' % old_map, 'Data/Map%03d.rxdata' % nm)
    walk(e.get('pages', []), fn)
    for p in e.get('pages', []):
        for c in p.get('commands', []):
            if isinstance(c, dict) and isinstance(c.get('transfer'), dict) and c['transfer'].get('map') == old_map:
                c['transfer'] = {'map': nm, 'x': x, 'y': y, 'dir': d}; hits[0] += 1
    if not hits[0]:
        import json
        blob = json.dumps(e)
        done = (isinstance(e.get('to'), dict) and (e['to'].get('map'), e['to'].get('x'), e['to'].get('y')) == (nm, x, y)) or \
            any(int(m.group(2)) == nm and int(m.group(4)) == x and int(m.group(6)) == y for m in XFER.finditer(blob.replace('\\n', '\n')))
        if not done: raise SystemExit('door_fixes: %r has no transfer to %d' % (e.get('name'), old_map))
    return e


class Map:
    """One map's events while the fixes are made; `out` is what the layer writes back."""

    def __init__(self, fname, mid):
        self.fname, self.mid = fname, mid
        self.evs = spec_events(fname, mid); self.out = {}

    def named(self, prefix, exact=False):
        hit = lambda e: str(e.get('name', '')).strip() == prefix if exact else str(e.get('name', '')).startswith(prefix)
        got = [e for e in self.evs if hit(e)]
        if not got: raise SystemExit('door_fixes: map %d has no event %r' % (self.mid, prefix))
        mine = [e for k, e in self.out.items() if hit(e) and not any(self.key(g) == k for g in got)]   # added this run
        return [self.take(e) for e in got] + mine

    @staticmethod
    def key(e):
        return (e['name'], tuple(e['at']))            # a strip's events can share one name: the tile tells them apart

    def take(self, e):
        k = self.key(e)
        if k not in self.out:
            c = copy.deepcopy(e); c.pop('story', None); self.out[k] = c
        return self.out[k]

    def add(self, e):
        self.out[self.key(e)] = e

    def write(self):
        """storylayer.patch by (name, tile): an event of the layer replaces the one of that name ON THAT TILE where it
        stands in the list (event ids follow list order), or is appended; one the layer made before and no longer
        makes is dropped."""
        path = os.path.join(SL.HERE, 'specs', self.fname)
        chunks = open(path, encoding='utf-8').read().split('\n---\n')
        for i, chunk in enumerate(chunks):
            doc = yaml.safe_load(chunk)
            if not doc or doc.get('id') != self.mid: continue
            evs = [e for e in (doc.get('events') or []) if e.get('story') != TAG or self.key(e) in self.out]
            for k, new in self.out.items():
                new = dict(new, story=TAG)
                j = next((n for n, e in enumerate(evs) if e.get('name') == k[0] and tuple(e.get('at') or ()) == k[1]), None)
                if j is None: evs.append(new)
                else: evs[j] = new
            lines = chunk.split('\n')
            at = max(n for n, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, at, evs, i == len(chunks) - 1)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
            return
        raise SystemExit('door_fixes: no map %d in %s' % (self.mid, path))


MAPS = {}
FILES = {}


def spec_file(mid):
    """the spec that holds map `mid` (a file can hold several maps; names change when a place is renamed)"""
    if not FILES:
        import glob
        import yaml
        for f in sorted(glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml'))):
            for d in yaml.safe_load_all(open(f, encoding='utf-8')):
                if isinstance(d, dict) and 'id' in d: FILES[d['id']] = os.path.basename(f)
    return FILES[mid]


def M(_fname, mid):
    if mid not in MAPS: MAPS[mid] = Map(spec_file(mid), mid)
    return MAPS[mid]


def as_event(e):
    """a `warp` as a paged event with the same transfer, so commands can go before it"""
    if e.get('type') == 'event': return e
    t = e['to']
    new = ev(e['name'], e['at'], page([go(t['map'], t['x'], t['y'], t.get('dir', 'down'), e.get('se', 'Door exit'))],
                                     trigger='touch', through=True))
    e.clear(); e.update(new)
    return e


def first_cmds(e):
    return e['pages'][0]['commands']


# ------------------------------------------------------------------------------------------------------------ RELAND
RELAND = [  # (spec, map, event name prefix, the map it leads to, where it should set the player down)
    ('661_the_ironway.yaml', 661, 'West to Leach Ford (Wormwood Lea)', 634, (634, 73, 20, 'left')),      # was 58,20
    ('640_leechmans_walk.yaml', 640, 'South-West to The Weeping Fen', 648, (648, 54, 2, 'down')),         # was 20,4
    ('921_skaldfast_outer_walls.yaml', 921, 'West Road to Mast Glacier', 721, (721, 69, 65, 'left')),     # was 36,65
    ('200_duneholt_terrace_bazaar.yaml', 200, 'West to Dry Tide', 810, (810, 93, 15, 'left')),            # was 40,15
    ('360_cragholm.yaml', 360, 'West Rim Trail', 768, (768, 65, 27, 'left')),    # was 34,15; 768's rim trail is at 67,25-29
    ('850_mothwell.yaml', 850, 'West Gate to Blindwater', 840, (840, 69, 24, 'left')),                    # was 64,24
]

# ------------------------------------------------------------------------------------------------------------ EXTEND
EXTEND = [  # (spec, map, the strip's event to copy, the tiles of the opening it did not cover)
    ('564_gullcry_caves.yaml', 564, 'South mouth', [[6, 39]]),
    ('621_the_leach_canyons.yaml', 621, 'West to The Rib Road 1', [[0, 45], [0, 46], [0, 47]]),
    ('641_lake_sallow.yaml', 641, 'South Pier to Lantern Isle 1', [[x, 55] for x in range(36, 41)]),
    ('641_lake_sallow.yaml', 641, 'South Pier to Lantern Isle 5', [[x, 55] for x in range(46, 57)]),
    ('641_lake_sallow.yaml', 641, "West to Leechman's Walk 1", [[0, y] for y in range(21, 26)]),
    ('641_lake_sallow.yaml', 641, "West to Leechman's Walk 5", [[0, y] for y in range(31, 36)]),
    ('670_glasswake.yaml', 670, 'West to Ashkaar Siege Camp 5', [[0, y] for y in range(32, 56)]),
    ('681_prism_falls.yaml', 681, 'NW Rainbow Stair to The Briarway 1', [[x, 0] for x in range(30, 36)]),
    ('682_the_royal_chase.yaml', 682, 'East Back-Fence Gate to Briarway Hedge 4', [[83, y] for y in range(16, 21)]),
    ('693_the_briarway.yaml', 693, 'West Gate to The Royal Chase 1', [[0, y] for y in range(50, 56)]),
    ('701_the_hoarwood.yaml', 701, 'North Gorge to Frostfang Pass 1', [[x, 0] for x in range(32, 38)]),
    ('730_anchorhold.yaml', 730, 'South Glacier Gate to The Mast Glacier 5', [[x, 59] for x in range(35, 41)]),
    ('750_verdigris.yaml', 750, 'West Crown Road to Candle Down 5', [[0, y] for y in range(31, 36)]),
    ('750_verdigris.yaml', 750, 'East Gate to The Wired Wood 5', [[71, y] for y in range(31, 54)]),
    ('810_the_dry_tide.yaml', 810, 'West Gate to Bone-Carters Camp 1', [[0, y] for y in range(23, 28)]),
    ('810_the_dry_tide.yaml', 810, 'West Gate to Bone-Carters Camp 5', [[0, y] for y in range(33, 51)]),
    ('820_the_hanging_stair.yaml', 820, 'Gate to The Drownings 9', [[x, 71] for x in range(41, 45)]),
    ('821_the_drownings.yaml', 821, 'Gate to Hanging Stair 1', [[x, 0] for x in range(27, 40)]),
    ('821_the_drownings.yaml', 821, 'Gate to Hanging Stair 5', [[x, 0] for x in range(45, 57)]),
    ('821_the_drownings.yaml', 821, 'Pier to Underveil 1', [[0, y] for y in range(38, 44)]),
    ('821_the_drownings.yaml', 821, 'Pier to Underveil 5', [[0, y] for y in range(49, 54)]),
    ('840_the_blindwater.yaml', 840, 'East Dock Gate to Mothwell 5', [[71, y] for y in range(27, 32)]),
    ('870_thornwatch.yaml', 870, 'To Wyrmspine 5', [[47, 24], [47, 25], [47, 26]]),
    ('892_dominars_toll.yaml', 892, 'To Pilgrim Pass 1', [[0, 12], [0, 13]]),
    ('952_meridian_plate_vault.yaml', 952, ('Up to the lifts', (12, 18)), [[11, 18], [13, 18]]),
]


def reland():
    for fname, mid, prefix, old_map, new in RELAND:
        for e in M(fname, mid).named(prefix): retarget(e, old_map, new)


def extend():
    for fname, mid, src, tiles in EXTEND:
        mp = M(fname, mid)
        at = None
        if isinstance(src, tuple): src, at = src
        base = next((e for e in mp.evs if str(e.get('name', '')).strip() == src.strip() and
                     (at is None or tuple(e['at']) == at)), None)
        if base is None: raise SystemExit('door_fixes: map %d has no strip event %r' % (mid, src))
        base = mp.out.get(mp.key(base), base)
        for (x, y) in tiles:
            c = copy.deepcopy(base); c.pop('story', None)
            c['name'] = '%s (wide %d,%d)' % (src.strip(), x, y); c['at'] = [x, y]
            mp.add(c)


# ------------------------------------------------------------------------------------------------------------ RETURNS
def returns():
    # 924 the Siege Camp: Glasswake's west road arrives on the camp's track at 52,20; the track runs on to the east
    # edge with nothing on it
    mp = M('924_siege_camp.yaml', 924)
    for i, y in enumerate((19, 20, 21)):
        mp.add({'type': 'warp', 'name': 'East Track to Glasswake %d' % (i + 1), 'at': [55, y],
                'to': {'map': 670, 'x': 2, 'y': 29, 'dir': 'right'}, 'se': 'Door exit'})
    # 920 the Rimed Sands: Skaldfast's east road arrives at 2,15; the road runs to the west edge with nothing on it
    mp = M('920_rimed_sands.yaml', 920)
    for i, y in enumerate((13, 14, 15)):
        mp.add({'type': 'warp', 'name': 'West Road to Skaldfast %d' % (i + 1), 'at': [0, y],
                'to': {'map': 921, 'x': 77, 'y': 35, 'dir': 'left'}, 'se': 'Door exit'})
    # 880 the Pilgrim Pass: Wormwood Lea's south-west road arrives at 108,32, three tiles from the east edge, which
    # had nothing on it (the pass's east gate, fifteen rows south, leads to Dominar's Toll)
    mp = M('880_the_pilgrim_pass.yaml', 880)
    for i, y in enumerate((30, 31, 32, 33, 34)):
        mp.add({'type': 'warp', 'name': 'North-East Road to Wormwood Lea %d' % (i + 1), 'at': [111, y],
                'to': {'map': 634, 'x': 2, 'y': 42, 'dir': 'right'}, 'se': 'Door exit'})
    # 480 Lower Crownhaven: the south gate went to the Ascent's summit (or, were that not built, the Pilgrim Pass),
    # past the Coronation Road, whose north end leads into Crownhaven at this gate
    for e in M('480_lower_crownhaven.yaml', 480).named('South Sovereign Gate'):
        e['pages'][0]['commands'] = [go(893, 51, 2, 'down', 'Door enter')]
    # 685 Grudgestone Quarry B1F: the Hollow Sanctuary's south root-curtain drops the player in front of this
    # curtain, which only said what is behind it. With the Sanctuary found (S171) it lets them back through
    mp = M('685_grudgestone_quarry_b1f.yaml', 685)
    e = mp.named('Hanging Root Curtain (Hollow Sanctuary Hook)', exact=True)[0]
    s = first_cmds(e)[0]['script']
    if 'player_new_map_id = 698' not in s:
        a = 'drift from the Hollow Sanctuary deeper within."))\n'
        if a not in s: raise SystemExit('door_fixes: 685 root curtain script changed')
        first_cmds(e)[0]['script'] = s.replace(a, a + '  ' + go(698, 27, 45, 'up', 'Door enter')['script'].replace('\n', '\n  ') + '\n')


# ------------------------------------------------------------------------------------------------------------ SHARED
def came_from(setter_map, setter_prefix, flag, gate_map, gate_prefix, back, clearers=()):
    """`setter` and another map's exit both arrive at `gate`, whose way back knew only the other map: `setter` sets
    `flag`, the gate reads it (and clears it) and sends the player back to `back`; `clearers` are the other ways in."""
    for e in M(*setter_map).named(setter_prefix):
        as_event(e)
        if not (isinstance(first_cmds(e)[0], dict) and str(first_cmds(e)[0].get('script', '')).startswith('pfm_set(:%s' % flag)):
            first_cmds(e).insert(0, {'script': 'pfm_set(:%s, true)' % flag})
    for e in M(*gate_map).named(gate_prefix):
        as_event(e)
        c = first_cmds(e)
        if c and isinstance(c[0], dict) and c[0].get('if') == 'pfm?(:%s)' % flag: continue
        e['pages'][0]['commands'] = [{'if': 'pfm?(:%s)' % flag,
                                      'then': [{'script': 'pfm_set(:%s, false)' % flag}, go(*back)], 'else': c}]
    for spec, prefix in clearers:
        for e in M(*spec).named(prefix):
            as_event(e)
            if not (isinstance(first_cmds(e)[0], dict) and str(first_cmds(e)[0].get('script', '')).startswith('pfm_set(:%s' % flag)):
                first_cmds(e).insert(0, {'script': 'pfm_set(:%s, false)' % flag})


def shared():
    # 752 the Looking-Glass Wood's west trail led to Mirror Mere whichever way you came; Antumbra Threshold's east
    # trail arrives there too
    came_from(('743_antumbra_threshold.yaml', 743), 'East Trail to Looking-Glass Wood', 'door_lgw_from_antumbra',
              ('752_the_looking_glass_wood.yaml', 752), 'West Trail to Mirror Mere', (743, 73, 32, 'left'),
              clearers=[(('742_mirror_mere.yaml', 742), 'East-South Trail to Looking-Glass Wood')])
    # 594 Wallshadow Row's west gate led to Coppice Ride whichever way you came; Lanternroot's west trail arrives
    # there too
    came_from(('690_lanternroot.yaml', 690), 'West Trail to Crown Road', 'door_wallshadow_from_lanternroot',
              ('594_wallshadow_row.yaml', 594), 'To Coppice Ride', (690, 2, 25, 'right'),
              clearers=[(('595_coppice_ride.yaml', 595), 'To Wallshadow Row')])
    # 660 the Ashmarch's east gate led to the Caldera Gate whichever way you came; the Forge Terraces' own west
    # road arrives there too
    came_from(('240_cindervault_forge.yaml', 240), 'To The Ashmarch', 'door_ashmarch_from_forge',
              ('660_the_ashmarch.yaml', 660), 'East to Cindervault Caldera Gate', (240, 3, 24, 'right'),
              clearers=[(('243_caldera_gate.yaml', 243), 'To The Ashmarch')])
    # 420 Underveil's north-east gate led up the Hanging Stair's lift whichever way you came; the Drownings' pier
    # arrives there too
    came_from(('821_the_drownings.yaml', 821), 'Pier to Underveil', 'door_underveil_from_pier',
              ('420_underveil.yaml', 420), 'Gate to Hanging Stair (820)', (821, 2, 46, 'right'),
              clearers=[(('820_the_hanging_stair.yaml', 820), 'Secret Between-Floors Lift Cage')])


# ------------------------------------------------------------------------------------------------------------ NEW
OPEN_LUMEN = '$game_variables[102] >= 6'      # STORY_CHAPTER: Act I's Festival week is over in both stories


def new():
    # 564 Gullcry Caves: the shaft's ladder was a sign ("rusted away ... nobody's been down in years") and the floor
    # below, with its Cavern Diver, TM55, the Shell Bell and the Floe Pearl, could not be reached. It is a ladder
    mp = M('564_gullcry_caves.yaml', 564)
    e = mp.named('Shaft', exact=True)[0]
    at = e['at']; e.clear()
    e.update({'type': 'warp', 'name': 'Shaft', 'at': at, 'to': {'map': 565, 'x': 16, 'y': 2, 'dir': 'down'}, 'se': 'Door exit'})
    # 180 the Concourse. The Skyport steps can be walked onto (round the rail at 77,4) and led nowhere; the Skyport
    # Terrace (196) and its Customs hall (959) could not be reached. Shut with the guard's own line through Act I
    mp = M('180_lumen_concourse.yaml', 180)
    guard = next(e for e in mp.evs if e.get('name') == 'Skyport guard')['pages'][0]['commands'][0]
    for x in (73, 74, 75, 76):
        mp.add(ev('Skyport steps %d' % x, (x, 0), page([{'if': OPEN_LUMEN, 'then': [go(196, 20, 33, 'up', 'Door enter')],
                                                        'else': [guard, BACK]}], trigger='touch', through=True)))
    # the Council Ward's stair is railed off from the street (the rail is art: not mine to cut), and the Council Ward
    # (194) and its Chamber (197) could not be reached. After Act I the guard lets you up
    mp.take(next(e for e in mp.evs if e.get('name') == 'Council guard'))
    g = next(v for k, v in mp.out.items() if k[0] == 'Council guard')
    g['pages'] = [p for p in g['pages'] if p.get('story') != TAG] + [dict(page([
        "Directorate Security: The Council's gavel is down for the week. Keep your badge visible and you may walk the upper marble.",
        {'choices': ['Go up.', 'Not now.'], 'branches': [[go(194, 24, 37, 'up', 'Door enter')], []]}],
        'trainer_SCIENTIST', 'down', cond={'var': ['STORY_CHAPTER', 6]}), story=TAG)]
    # 160 Ebbmouth: the Sea Grotto (723: five swimmers, Lv 60 wilds, the Slowbronite) leads back to the quay at
    # 50,37 and nothing led out to it. A skiff under the quay, from ten badges (its trainers say the Ebb is running
    # again and its wild Pokemon are Lv 60)
    mp = M('160_ebbmouth.yaml', 160)
    mp.add(ev('Grotto skiff', (49, 39), page([{'if': '$player.badge_count >= 10', 'then': [
        "A tarred skiff tugs gently at its mooring ring beneath the quay. The ebb is slack enough to slip past the breakwater into the sea caves.",
        {'choices': ['Row out to the Sea Grotto.', 'Leave it.'], 'branches': [[go(723, 24, 42, 'up', 'Door exit')], []]}],
        'else': ["A tarred skiff slaps hard against the pilings. Whitecaps boil over the outer breakwater. No sane oar crosses that tide yet."]}])))


# ------------------------------------------------------------------------------------------------------------ EARLY
EARLY = [  # (spec, map, event name prefix, STORY_CHAPTER a reboot save needs, the shut line: Gemini's)
    ('200_duneholt_terrace_bazaar.yaml', 200, 'West to Dry Tide', 14, "Heavy iron bars lock the west Sandgate. Drift-sand has piled half up the timbers since the last caravan."),
    ('680_the_rootdeep.yaml', 680, 'North Trail to Mothwell', 17, "A fresh mudslide chokes the north ravine, marked with surveyor's red hemp until the wardens clear the scree."),
    ('634_wormwood_lea.yaml', 634, 'South-West to Pilgrim Pass', 19, "A braided bronze chain hangs across the Pilgrim Pass, its Accord wax seal still unbroken until the Festival summons."),
    ('670_glasswake.yaml', 670, 'West to Ashkaar Siege Camp', 18, "Ashkaar outriders bar the west cutting with crossed lances. No civilian passage while the camp drums beat."),
    ('673_the_wyrmtongue.yaml', 673, 'North to Cinder Cape Warfort', 18, "Dominion pickets stand shoulder to shoulder across the basalt causeway, waving every traveller south of the cape."),
    ('721_the_mast_glacier.yaml', 721, 'East War-Road to Skaldfast Outer Walls', 18, "Isenmar shield-bearers hold the glacial bridgehead, turning all non-military traffic back from Skaldfast's outer curtain."),
]


def early():
    for fname, mid, prefix, ch, line in EARLY:
        cond = '$game_switches[195] && $game_variables[102] < %d' % ch
        for e in M(fname, mid).named(prefix):
            as_event(e)
            c = first_cmds(e)
            if c and isinstance(c[0], dict) and c[0].get('if') == cond:   # already shut: keep its line current
                c[0]['then'] = [line, BACK]
                continue
            e['pages'][0]['commands'] = [{'if': cond, 'then': [line, BACK], 'else': c}]


def main():
    reland(); extend(); returns(); shared(); new(); early()
    for mid in sorted(MAPS): MAPS[mid].write()
    print('story_zzz_door_fixes: ' + ' '.join(str(m) for m in sorted(MAPS)))


if __name__ == '__main__':
    main()
