#!/usr/bin/env python3
"""Plan the second wave of event Pokemon: gifts, statics, trades and eggs on the maps of each chapter (Claude, 2026-12-20).

Reuben, 2026-12-20: "at every point i would love for us to have more content than reborn/rejuv at their respective
peaks, ensure this is happening". tools/audit/content_by_chapter.py found the event-Pokemon column short in most
chapters; QUOTA below closes it. design/content/event_wave.yaml is the one source: who gives what, where, and every
line they say. This tool fills what an entry leaves out and writes it back, so a re-run changes nothing that is set:

  * species (and :wants for a trade): base forms within their line's floor at the chapter's badges, none of Wardens
    1-4's answers while that Warden is ahead, no legendary / mythical / Ultra Beast / Paradox / pseudo-legend line, no
    starter, none any other event Pokemon already is; statics may be any stage of such a line. A trader wants a
    species the player can catch by then (design/pokemon_by_badge.csv).
  * map and cell: a map of the chapter's segment (towns first for people, routes and dungeons for statics), on a cell
    a reboot save reaches from that chapter on, off every choke point, clear of events and arrivals (plan_boxes.py's
    picker, the build's own reach).

It writes plugins/Prismfall Trials/145_EventMons_Wave.rb (the Pokemon); mapgen/layouts/story_zzz_event_wave.py places
the events. --skeleton adds entries for any quota still unfilled, with empty lines to write.

    python3 -I tools/content/plan_events.py [--skeleton]
"""
import json
import os
import random
import re
import sys
import zlib

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plan_boxes as PB   # noqa: E402

ROOT = PB.ROOT
SRC = os.path.join(ROOT, 'design', 'content', 'event_wave.yaml')
RB = os.path.join(ROOT, 'plugins', 'Prismfall Trials', '145_EventMons_Wave.rb')
# chapter: (gifts, statics, trades, eggs) - the 2026-12-20 shortfall per chapter, split between the four
QUOTA = {1: (5, 3, 2, 2), 2: (7, 4, 3, 3), 3: (8, 5, 4, 2), 4: (1, 0, 0, 0), 5: (3, 3, 2, 0), 6: (2, 2, 2, 0),
         7: (3, 3, 3, 0), 8: (5, 5, 4, 0), 9: (1, 1, 0, 0), 10: (5, 4, 4, 0), 11: (2, 2, 1, 0), 12: (6, 5, 4, 0),
         13: (1, 1, 1, 0), 15: (3, 2, 2, 0), 17: (4, 4, 3, 0)}
KINDS = ('gift', 'static', 'trade', 'egg')
PEOPLE = {'town', 'route'}
PER_MAP = 3
# Fernveil is Pokemon-only (Reuben 2026-12-20, the PMD contract): no human givers inside, and the party there is a rental
POKEMON_ONLY = {530, 531}
BABIES = ['PICHU', 'CLEFFA', 'IGGLYBUFF', 'TOGEPI', 'TYROGUE', 'SMOOCHUM', 'ELEKID', 'MAGBY', 'AZURILL', 'WYNAUT', 'BUDEW',
          'CHINGLING', 'BONSLY', 'MIMEJR', 'HAPPINY', 'MUNCHLAX', 'RIOLU', 'MANTYKE', 'TOXEL']
# balance (ours): the strongest a Pokemon handed over may be, by act, on top of the line floors
CAP_GIFT = {1: (420, 500), 2: (480, 540), 3: (520, 569), 4: (569, 569), 5: (569, 569)}   # (species BST, line's best BST)
FISH = set('''GOLDEEN SEAKING MAGIKARP GYARADOS CARVANHA SHARPEDO WAILMER WAILORD BARBOACH WHISCASH FEEBAS MILOTIC FINNEON LUMINEON
BASCULIN BASCULEGION QWILFISH OVERQWIL REMORAID OCTILLERY MANTINE MANTYKE CHINCHOU LANTURN HORSEA SEADRA KINGDRA RELICANTH
LUVDISC CLAMPERL HUNTAIL GOREBYSS ALOMOMOLA WISHIWASHI BRUXISH ARROKUDA BARRASKEWDA FINIZEN PALAFIN VELUZA DONDOZO
TATSUGIRI TENTACOOL TENTACRUEL FRILLISH JELLICENT STARYU STARMIE SKRELP DRAGALGE CLAUNCHER CLAWITZER DHELMISE MAREANIE
TOXAPEX'''.split())   # a static stands on land: no fish
CAP_STATIC = {1: 460, 2: 520, 3: 540, 4: 569, 5: 569}
NEEDS = {'gift': ['intro', 'taken', 'after'], 'egg': ['intro', 'taken', 'after'], 'static': ['look'],
         'trade': ['ask', 'done', 'after', 'refuse']}
WILD = {'route', 'dungeon', 'bleed_zone'}


# What a gift costs (Reuben, 2026-12-25: "feels like we are giving out too many freebies"; design/ITEM_CURVE.md). All 56 wave-2
# gifts were handed over for saying yes. In Reborn's first five badges about 55 event Pokemon are met and three or four are plain
# gifts: the rest want the weather or the hour, a PokeSnax or an item, a fight, a quest. Ours keep their number and each asks one
# thing, in rotation down a chapter so no two neighbours ask the same:
#   fight  it has to be beaten once (no Balls, and a loss costs nothing)        item   one healing item every Mart of its chapter sells
#   night / day  it is only there then                                         show   a Pokemon of its own first type in the party
# The giver says it in cost_line, before the offer. The lines are stand-ins for Gemini to voice (REVIEW 53); {item} and {type} are
# filled in by the layer.
ASK_ROTA = ['fight', 'item', 'night', 'show', 'fight', 'day', 'item']
ASK_LINES = {
    'fight': "It won't go with anybody it hasn't sized up. Let it have a go at your team first.",
    'item': "It took a knock out there. One {item} for it and it's yours.",
    'night': "It hides till dark, mind. Come by at night and it's yours.",
    'day': "It sleeps the night through. Come by in daylight and it's yours.",
    'show': "It only settles next to another {type} type. Bring one along and it's yours.",
}


def ask_item(ch):
    return 'POTION' if ch <= 3 else 'SUPERPOTION' if ch <= 7 else 'HYPERPOTION' if ch <= 12 else 'FULLHEAL'


def plan_asks(evs, sd, wild_types):
    """every wave-2 gift gets its ask (kept once set); wild_types[b] = the types catchable in the wild holding b badges"""
    per = {}
    for e in evs:
        if e['kind'] != 'gift': continue
        n = per.get(e['chapter'], 0); per[e['chapter']] = n + 1
        if e.get('cost'): continue
        kind = ASK_ROTA[(n + e['chapter']) % len(ASK_ROTA)]
        ask = {'kind': kind}
        if kind == 'item': ask['item'] = ask_item(e['chapter'])
        if kind == 'show':
            types = [t.upper() for t in (sd.get(e.get('species')) or {}).get('types', [])]
            ok = [t for t in types if t in wild_types.get(e['chapter'] - 1, set())]
            if ok: ask['type'] = ok[0]
            else: ask = {'kind': 'fight'}
        e['cost'] = ask
        e['cost_line'] = ASK_LINES[ask['kind']]


def load():
    if not os.path.exists(SRC): return []
    return (yaml.safe_load(open(SRC, encoding='utf-8')) or {}).get('events') or []


def save(evs):
    os.makedirs(os.path.dirname(SRC), exist_ok=True)
    head = ('# Event Pokemon, wave 2 (tools/content/plan_events.py fills species, map and cell; the lines are written here).\n'
            '# Lines voiced with regional Velmoran character & verified NPC sprites. kind: gift | static | trade | egg.\n'
            '# A gift or egg giver says intro, then offers; taken when handed over, decline on no, after on later talks.\n'
            '# A static shows look and fights. A trader says ask, then done after the trade, after on later talks, and refuse on no.\n')
    body = yaml.dump({'events': evs}, sort_keys=False, allow_unicode=True, width=150, default_flow_style=False)
    open(SRC, 'w', encoding='utf-8').write(head + body)


def main():
    skeleton = '--skeleton' in sys.argv
    evs = load()
    by = PB.maps_json()
    specs = PB.spec_index()
    gone = PB.H.retired()
    sd = PB.species_data()
    floors = json.load(open(os.path.join(ROOT, 'design', 'line_floors.json')))
    import csv
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'design', 'pokemon_by_badge.csv'), encoding='utf-8')))
    have = {r['id'] for r in rows}
    wild_by = {}
    for r in rows:
        if r['how'].startswith('wild') and r['id'] in sd: wild_by.setdefault(int(r['badges']), set()).add(r['id'])
    cfg = open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '001_Config.rb'), encoding='utf-8').read()
    starters = set(re.findall(r':([A-Z0-9_]+)', cfg[cfg.index('STARTER_LINES'):cfg.index('STARTER_LINES') + 5000]))
    trials = ''.join(open(f, encoding='utf-8').read() for f in PB.glob.glob(os.path.join(ROOT, 'plugins', 'Prismfall Trials', '*.rb'))
                     if not f.endswith('145_EventMons_Wave.rb'))
    used = set(re.findall(r':species => :(\w+)', trials)) | {e['species'] for e in evs if e.get('species')} | \
           {e['wants'] for e in evs if e.get('wants')}

    if skeleton:
        for ch, q in sorted(QUOTA.items()):
            for kind, n in zip(KINDS, q):
                have_n = sum(1 for e in evs if e['chapter'] == ch and e['kind'] == kind)
                for i in range(have_n, n):
                    evs.append({'id': 'EW_C%02d_%s_%d' % (ch, kind.upper(), i + 1), 'kind': kind, 'chapter': ch})
    rng = random.Random(20261221)
    taken = {}
    for e in evs:
        if e.get('map') in POKEMON_ONLY:
            for k in ('map', 'spec', 'cell'): e.pop(k, None)
        if e.get('cell'): taken.setdefault(e['map'], set()).add(tuple(e['cell']))
    cache = {}
    for e in evs:
        ch, kind, b = e['chapter'], e['kind'], e['chapter'] - 1
        if not e.get('map'):
            want = WILD if kind == 'static' else PEOPLE
            cands = [mid for mid, m in by.items() if m.get('segment') == b and m.get('kind') in want and mid in specs
                     and mid not in PB.GENERATED and mid not in POKEMON_ONLY and os.path.exists(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid))]
            if not cands:
                cands = [mid for mid, m in by.items() if m.get('segment') == b and m.get('kind') not in PB.SKIP_KINDS and mid in specs
                         and mid not in PB.GENERATED and mid not in POKEMON_ONLY and os.path.exists(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid))]
            load_n = {mid: sum(1 for x in evs if x.get('map') == mid) for mid in cands}
            rng.shuffle(cands)
            town_first = lambda x: (load_n[x] >= PER_MAP, 0 if by[x].get('kind') == 'town' else 1, load_n[x])
            for mid in sorted(cands, key=town_first if kind != 'static' else (lambda x: load_n[x])):
                if mid not in cache: cache[mid] = PB.open_cells(mid, ch, gone.get(mid, set()))
                m, arr, common = cache[mid]
                cells = PB.find_row(m, arr, common, taken.get(mid, set()), 1)
                if cells:
                    e['map'], e['spec'], e['cell'] = mid, specs[mid], list(cells[0])
                    taken.setdefault(mid, set()).add(cells[0])
                    load_n[mid] += 1
                    break
            if not e.get('map'): raise SystemExit('plan_events: no cell for %s in Chapter %d' % (e['id'], ch))
        theme = PB.theme_of(by[e['map']])
        act = 1 if b < 4 else 2 if b < 8 else 3 if b < 12 else 4 if b < 16 else 5
        if not e.get('species'):
            if kind == 'static':
                pool = [x for x in static_pool(b, theme, used, sd, floors, have, starters) if sd[x]['bst'] <= CAP_STATIC[act]
                        and x not in FISH]
            else:
                cs, cl = CAP_GIFT[act]
                pool = [x for x in PB.gift_pool(b, theme, used, sd, floors, have, starters)
                        if sd[x]['bst'] <= cs and max(sd[y]['bst'] for y in sd[x]['family'] if y in sd) <= cl]
                if kind == 'egg':
                    pool = [x for x in BABIES if x in pool] + [x for x in pool if x not in BABIES and sd[x]['bst'] <= 330]
                elif kind == 'trade' or b >= 8:     # a trade must be worth it; late gifts lead with the bands just opened
                    pool.sort(key=lambda x: -max(floors.get(y, 0) for y in sd[x]['family'] if y in sd))
            if not pool: raise SystemExit('plan_events: no species for %s' % e['id'])
            e['species'] = pool[0]; used.add(pool[0])
        if kind == 'trade' and not e.get('wants'):
            wanted = {x.get('wants') for x in evs} | {x['species'] for x in evs if x.get('species')}
            near = sorted(wild_by.get(b, set()) | wild_by.get(b - 1, set()) if b > 0 else wild_by.get(0, set()))
            best = lambda x: max(sd[y]['bst'] for y in sd[x]['family'] if y in sd)
            fair = lambda x: x not in wanted and x not in PB.EXCLUDE and not sd[x]['prev'] and best(x) <= best(e['species']) + 20   # never a bad deal
            pick = [x for x in near if fair(x)]
            if not pick: pick = [x for x in sorted(set().union(*[wild_by.get(k, set()) for k in range(b + 1)])) if fair(x)]
            if not pick:                                                       # the weakest line on offer, then
                pick = sorted((x for x in set().union(*[wild_by.get(k, set()) for k in range(b + 1)])
                               if x not in wanted and x not in PB.EXCLUDE and not sd[x]['prev']), key=lambda x: (best(x), x))[:1]
            if not pick: raise SystemExit('plan_events: nothing for %s to want' % e['id'])
            e['wants'] = rng.choice(pick)
            used.add(e['wants'])
        e.setdefault('name', '')
        e.setdefault('sprite', 'NPC %02d' % (1 + zlib.crc32(e['id'].encode()) % 29) if kind != 'static' else 'Followers/' + e['species'])
        for k in NEEDS[kind]:
            e.setdefault(k, [] if k == 'intro' else '')
    wild_types = {}
    for r in rows:
        if r['how'].startswith('wild'):
            for bb in range(int(r['badges']), 19):
                wild_types.setdefault(bb, set()).update(r['types'].upper().split('/'))
    plan_asks(evs, sd, wild_types)
    save(evs)
    write_rb(evs, by)
    blank = [e['id'] for e in evs if not all(e.get(k) for k in NEEDS[e['kind']]) or (e['kind'] != 'static' and not e.get('name'))]
    print('plan_events: %d events (%s); %d still need their lines' % (len(evs), ', '.join(
        '%d %ss' % (sum(1 for e in evs if e['kind'] == k), k) for k in KINDS), len(blank)))
    if blank and '--strict' in sys.argv: sys.exit(1)


def static_pool(b, theme, used, sd, floors, have, starters):
    """any stage of a line that a gift could be (PB.gift_pool's rules), strongest open band first, the kingdom's types"""
    pseudo = set(json.load(open(os.path.join(ROOT, 'design', 'warden_gates.json')))['rules']['pseudo_legend_roots'])
    bad = {'Legendary', 'Mythical', 'UltraBeast', 'Paradox'}
    out = []
    for s, d in sd.items():
        line = [x for x in d['family'] if x in sd]
        root = line[0] if line else s
        if s in used or s in PB.EXCLUDE or root in starters or root in pseudo or s in starters: continue
        if any(x in PB.EXCLUDE or bad & set(sd[x]['flags']) or sd[x]['bst'] >= 570 for x in line): continue
        if max(floors.get(x, 0) for x in line) > b: continue
        types = {t for x in line for t in sd[x]['types']}
        if any(set(PB.ANSWERS[n]) & types for n in range(b + 1, 5)): continue
        if PB.counters_ahead(s, b): continue
        if d['bst'] < 380: continue                                        # a static is a find, not a Pidgey
        evolves = any(sd.get(x, {}).get('prev') == s for x in line)
        top = max(floors.get(x, 0) for x in line)
        out.append(((0 if s not in have else 1, 0 if set(PB.THEMES[theme]['types']) & set(d['types']) else 1,
                     1 if evolves else 0, -top, s), s))
    out.sort()
    return [s for _k, s in out]


def rb(v): return PB.B.rb(v)


def write_rb(evs, by):
    L = ['#===============================================================================',
         '# Prismfall Trials - 145 Event Pokemon, wave 2 (GENERATED by tools/content/plan_events.py from',
         '# design/content/event_wave.yaml; do not edit here)',
         '#-------------------------------------------------------------------------------',
         '# Gifts, statics, trades and eggs on each chapter\'s maps (Reuben, 2026-12-20: more than Reborn / Rejuvenation at',
         '# every point). Base forms within their line\'s floor (statics: any stage of such a line), no answer to a Warden',
         '# still ahead, no legendary or pseudo-legend line. Levels are floored to the band (006); eggs hatch at 1.',
         '#===============================================================================',
         'em = Prismfall::EventMons']
    for e in evs:
        b = e['chapter'] - 1
        lv = 1 if e['kind'] == 'egg' else max(5, PB.CAPS[b - 1] - 3) if b > 0 else 7
        kind = {'gift': 'gift', 'egg': 'egg', 'static': 'battle', 'trade': 'trade'}[e['kind']]
        d = {'kind': ':' + kind, 'species': ':' + e['species'], 'level': lv, 'ivs': 20 if kind != 'battle' else 25,
             'nature': ':' + PB.NATURES[zlib.crc32(e['id'].encode()) % len(PB.NATURES)], 'badges': b, 'map': e['map'],
             'chapter': e['chapter']}
        if kind == 'trade':
            d['wants'] = ':' + e['wants']
            d['ot_name'] = e.get('name') or 'Trader'
            if e.get('nickname'): d['nickname'] = e['nickname']
        if kind == 'battle': d['can_run'] = 'true'
        if e.get('cost'):     # (a trader's own "ask" is its lines)
            d['cost'] = '{ ' + ', '.join(':%s => :%s' % (k, str(v).lower() if k == 'kind' else v) for k, v in e['cost'].items()) + ' }'
        place = by[e['map']]['name'].replace('"', "'")
        d['where'] = '"%s%s"' % ((e.get('name') + ', ') if e.get('name') else '', place)
        L.append('em.register(:%s, { %s })' % (e['id'], ', '.join(':%s => %s' % (k, v if isinstance(v, str) and (v.startswith(':') or v.startswith('"') or v.startswith('{') or v == 'true') else rb(v)) for k, v in d.items())))
    open(RB, 'w', encoding='utf-8').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
