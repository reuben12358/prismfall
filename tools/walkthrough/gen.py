#!/usr/bin/env python3
"""Fill data placeholders in tools/walkthrough/template.md from live JSON dumps in WT_TMP.

Supported placeholders:
  {{ENC:id}}               Full encounter table (base v0 + badge tiers + Bleed-spread v1 note)
  {{ENCLINE:id}}           One-line encounter summary
  {{ITEMS:id}}             Item balls and hidden items on a compiled map
  {{TRAINERS:id}}          Route / gym trainers on a compiled map
  {{TRLIST:id1,id2,...}}   Combined bullet list of trainers across maps (e.g. a multi-room gym)
  {{AREAS:id1,id2,...}}    Built-map summary table (Map, Field, Wild Pokémon)
  {{AREADETAILS:id1,...}}  Per-map items, hidden items, and trainers for maps that have them
  {{TEAM:TYPE|Name|v}}     Full Standard team table + Hard / Casual lines
  {{TEAMLINE:TYPE|Name|v}} One-line team summary
  {{QUESTS:ch}}            Live Trials sidequests for Story Reboot chapter ch (0..21; excludes Ruin Contracts)
  {{RUINQUESTS:all}}       All 6 live Ruin Route Sabotage Contracts (125_Quests_RuinContracts.rb)
  {{POSTGAMEQUESTS:tier}}  Live Post-Game Registry quests (t1, t2, t3, extra)
  {{EVENTMONS:ch}}         Live Event Pokémon for Story Reboot chapter ch
  {{STONES:ch}}            Mega Stones and Z-Crystals available in Story Reboot chapter ch
  {{WARDEN_GAUNTLET:all}}  All 18 Wardens' post-game Gauntlet teams in Reboot Gym 1-18 order
  {{RUIN_GAUNTLET:id}}     Live PBS teams for all trainer bouts in a Ruin Gauntlet (RG1..RG7)
  {{FIELD:id}}             Map's default field from FIELD_DEFAULTS.yaml
"""
import json
import re
import sys
from paths import repo, tmp

names = json.load(open(tmp('names.json'), encoding='utf-8'))
enc = json.load(open(tmp('enc.json'), encoding='utf-8'))
evs = json.load(open(tmp('map_events.json'), encoding='utf-8'))
trs = json.load(open(tmp('trainers.json'), encoding='utf-8'))
quests = json.load(open(tmp('quests.json'), encoding='utf-8'))
stones = json.load(open(tmp('stones.json'), encoding='utf-8'))
evm = json.load(open(tmp('eventmons.json'), encoding='utf-8'))

maps_list = json.load(open(repo('design', 'maps.json'), encoding='utf-8'))['maps']
maps = {m['id']: m for m in maps_list}
built = set(json.load(open(repo('maps_out', 'manifest.json'), encoding='utf-8'))['built'])
map_names = names.get('map_names', {})
FORMNAMES = names.get('forms', {})

# Field display names from design/FIELDS.md headers
FIELDNAME = {'NONE': 'none'}
for line in open(repo('design', 'FIELDS.md'), encoding='utf-8'):
    m = re.match(r'^## (.+?) \(`:(\w+)`\)', line)
    if m:
        FIELDNAME[m.group(2)] = m.group(1).replace(' Field', '')
FIELDNAME['ASHEN_WASTE'] = 'Cinderglass (`:ASHEN_WASTE`)'
FIELDNAME['DRAGONS_DEN'] = "Dragon's Den (`:DRAGONS_DEN`)"


def fname(fid):
    if not fid:
        return 'none'
    n = FIELDNAME.get(fid, fid)
    return n if '`' in n else ('%s (`:%s`)' % (n, fid) if fid != 'NONE' else 'none')


def mname(mid):
    if str(mid) in map_names:
        return map_names[str(mid)]
    if mid in maps:
        return maps[mid]['name']
    return 'Map %d' % mid


def sp(s, form=None):
    if form and int(form) > 0:
        fk = '%s_%s' % (s, form)
        if fk in FORMNAMES and s in names['species']:
            fn = FORMNAMES[fk].replace(' Forme', '').replace(' Form', '')
            base = names['species'][s]
            return '%s %s' % (fn, base) if fn.split()[0] in ('Alolan', 'Galarian', 'Hisuian', 'Paldean') else '%s (%s)' % (base, fn)
    if s in names['species']:
        return names['species'][s]
    m = re.match(r'^(\w+?)_(\d+)$', s)
    if m and m.group(1) in names['species']:
        fn = FORMNAMES.get(s)
        base = names['species'][m.group(1)]
        if fn:
            fn = fn.replace(' Forme', '').replace(' Form', '')
            return '%s %s' % (fn, base) if fn.split()[0] in ('Alolan', 'Galarian', 'Hisuian', 'Paldean') else '%s (%s)' % (base, fn)
        return '%s (form %s)' % (base, m.group(2))
    return s.title()


def item(i):
    if not i:
        return ''
    if re.match(r'^(TM|HM)\d+$', i):
        mv_name = names['tm_moves'].get(i, '')
        return ('%s %s' % (i, mv_name)).strip()
    return names['items'].get(i, i.title())


def mv(m):
    return names['moves'].get(m, m.title())


def ab(a):
    return names['abilities'].get(a, a.title())


def tclass(t):
    return names['ttypes'].get(t, t.replace('_', ' ').title())


SWITCH = {}
for line in open(repo('design', 'FLAGS.md'), encoding='utf-8'):
    m = re.match(r'^\| S(\d+) \| (\w+) \|', line)
    if m:
        SWITCH[m.group(1)] = m.group(2)

# ---------------------------------------------------------------- encounters
METHOD = {
    'Land': 'Grass',
    'LandDay': 'Grass (day)',
    'LandNight': 'Grass (night)',
    'LandMorning': 'Grass (morning)',
    'Cave': 'Cave',
    'Water': 'Surf (from Badge 7)',
    'OldRod': 'Old Rod',
    'GoodRod': 'Good Rod (Ebbmouth, Ch4)',
    'SuperRod': 'Super Rod (Rimeholt, Ch11)',
    'HeadbuttLow': 'Headbutt (low trees)',
    'HeadbuttHigh': 'Headbutt (high trees)',
    'RockSmash': 'Rock Smash (from Badge 2)',
}


def lvl(a, b):
    return '%d' % a if a == b else '%d–%d' % (a, b)


def merge_rows(rows):
    out = {}
    order = []
    for c, s, a, b in rows:
        if s in out:
            oc, oa, ob = out[s]
            out[s] = (oc + c, min(oa, a), max(ob, b))
        else:
            out[s] = (c, a, b)
            order.append(s)
    return [(out[s][0], s, out[s][1], out[s][2]) for s in order]


def enc_cells(types, pct=True):
    cells = []
    for t, rows in types.items():
        rows = merge_rows(rows)
        meth = METHOD.get(t, t)
        if t == 'Land' and 'LandNight' in types:
            meth = 'Grass (morning / day)'
        body = ', '.join(
            '%s %s (%s)' % (sp(s), lvl(a, b), ('%d%%' % c) if pct else ('≈%d%%' % c))
            for c, s, a, b in sorted(rows, key=lambda r: -r[0])
        )
        cells.append((meth, body))
    return cells


def ENC(mid):
    k = '%d,0' % mid
    if k not in enc['base']:
        return '_No wild encounters on this map._'
    v = enc['base'][k]
    out = ['| Method | Pokémon (levels, rate) |', '|---|---|']
    for meth, body in enc_cells(v['types']):
        out.append('| %s | %s |' % (meth, body))
    tiers = sorted((int(t.split(',')[1]), tv) for t, tv in enc['tiers'].items() if int(t.split(',')[0]) == mid)
    for ver, tv in tiers:
        b = ver % 100
        parts = []
        for t, rows in tv['types'].items():
            lab = {
                'Land': '', 'LandNight': 'night: ', 'Cave': '', 'OldRod': 'Old Rod: ',
                'GoodRod': 'Good Rod: ', 'HeadbuttHigh': 'Headbutt (high): ',
                'HeadbuttLow': 'Headbutt (low): ', 'Water': 'Surf: ',
            }.get(t, t + ': ')
            parts.append(lab + ', '.join('%s %s (rare, +%d)' % (sp(s), lvl(a, bb), c) for c, s, a, bb in rows))
        out.append('| **After Badge %d** (added) | %s |' % (b, '; '.join(parts)))
    k1 = '%d,1' % mid
    if k1 in enc['base']:
        v1 = enc['base'][k1]
        allrows = [r for rows in v1['types'].values() for r in rows]
        lo = min(r[2] for r in allrows)
        hi = max(r[3] for r in allrows)
        out.append('| **Act IV on** (Bleed-spread table, v1) | %s (Lv %s) |' % (
            ', '.join(sp(r[1]) for r in merge_rows(allrows)[:8]), lvl(lo, hi)
        ))
    return '\n'.join(out)


def ENCLINE(mid):
    k = '%d,0' % mid
    if k not in enc['base']:
        return '_no wild encounters_'
    v = enc['base'][k]
    parts = []
    for t, rows in v['types'].items():
        rows = merge_rows(rows)
        meth = METHOD.get(t, t).split(' (')[0]
        if t == 'LandNight':
            meth = 'night'
        if t in ('SuperRod',):
            continue
        top = sorted(rows, key=lambda r: -r[0])
        parts.append('%s: %s' % (meth, ', '.join('%s %s' % (sp(s), lvl(a, b)) for c, s, a, b in top)))
    return '; '.join(parts)


# ---------------------------------------------------------------- items
def hidden_desc(name):
    n = re.sub(r'^HiddenItem\s*', '', name).strip()
    n = n.strip('()').strip()
    return n


def extract_items(mid):
    rows = evs.get(str(mid), [])
    vis, hid = [], []
    for e in rows:
        for s in e['scripts']:
            m = re.search(r'pbItemBall\(:(\w+)(?:,\s*(\d+))?', s)
            if not m:
                continue
            nm = item(m.group(1)) + (' ×%s' % m.group(2) if m.group(2) else '')
            at = '%d,%d' % tuple(e['at'])
            if e['g'] == '':
                d = hidden_desc(e['name'])
                if d.lower() in (item(m.group(1)).lower(), 'item', m.group(1).lower(), 'hiddenitem'):
                    d = ''
                hid.append('%s (%s%s)' % (nm, (d + ', ') if d and d.lower() != 'item' else '', at))
            else:
                vis.append('%s (%s)' % (nm, at))
            break
    return vis, hid


def ITEMS(mid):
    vis, hid = extract_items(mid)
    out = [
        '- **Items:** ' + (' · '.join(vis) if vis else 'none on the map'),
        '- **Hidden items:** ' + (' · '.join(hid) if hid else 'none'),
    ]
    return '\n'.join(out)


# ---------------------------------------------------------------- trainers
STARTER_ROOT = {}
for root, line in (
    ('BULBASAUR', ['BULBASAUR', 'IVYSAUR', 'VENUSAUR']),
    ('CHARMANDER', ['CHARMANDER', 'CHARMELEON', 'CHARIZARD']),
    ('SQUIRTLE', ['SQUIRTLE', 'WARTORTLE', 'BLASTOISE']),
):
    for x in line:
        STARTER_ROOT[x] = root
STARTERS = set(STARTER_ROOT)
RIVALS = ('RIVAL_KESTREL',)


def team_short(key, starter=False):
    if key not in trs:
        return '_(%s)_' % key
    t = trs[key]
    parts = []
    for m in t['mons']:
        s = sp(m['sp'], m.get('Form'))
        if starter and m['sp'] in STARTERS:
            s = '*rival starter* (%s line)' % sp(STARTER_ROOT[m['sp']])
        parts.append('%s %d' % (s, m['lv']))
    return ', '.join(parts)


def tlabel(t, n):
    c = tclass(t)
    return c if n.lower() == c.split()[-1].lower() else '%s %s' % (c, n)


def extract_trainers(mid):
    rows = evs.get(str(mid), [])
    seen = []
    out = []
    for e in rows:
        for s in e['scripts']:
            m = re.search(r'TrainerBattle\.start\((.*)\)', s)
            if not m:
                continue
            parts = re.findall(r':(\w+),\s*"([^"]+)"(?:,\s*(\d+))?', m.group(1))
            key = tuple(parts)
            if not parts or key in seen:
                continue
            seen.append(key)
            if len(parts) == 2:
                (t1, n1, v1), (t2, n2, v2) = parts
                k1 = '%s|%s|%d' % (t1, n1, int(v1 or 0))
                k2 = '%s|%s|%d' % (t2, n2, int(v2 or 0))
                if k1 in trs and k2 in trs:
                    out.append('- **%s** + **%s** (double): %s / %s' % (
                        tlabel(t1, n1), tlabel(t2, n2), team_short(k1), team_short(k2)
                    ))
            else:
                t1, n1, v1 = parts[0]
                k1 = '%s|%s|%d' % (t1, n1, int(v1 or 0))
                if k1 not in trs:
                    continue
                dbl = ' (double)' if t1 == 'TWINS' or '&' in n1 else ''
                out.append('- **%s**%s: %s' % (tlabel(t1, n1), dbl, team_short(k1)))
    return out


def TRAINERS(mid):
    out = extract_trainers(mid)
    if not out:
        return '- **Trainers:** none on the map'
    return '- **Trainers** (Standard; Hard +1 level, Casual −1):\n' + '\n'.join('    ' + o for o in out)


def TRLIST(spec):
    lines = []
    for i in [int(x) for x in spec.split(',') if x.strip()]:
        for o in extract_trainers(i):
            lines.append('- ' + o[2:] + ' *(map %d)*' % i)
    return '\n'.join(lines) if lines else '_No regular gym trainers on these maps._'


def AREAS(spec):
    ids = [int(x) for x in spec.split(',') if x.strip()]
    out = ['| Map (ID) | Field | Wild Pokémon (from `pbs/encounters.txt`) |', '|---|---|---|']
    for i in ids:
        out.append('| %s (%d) | %s | %s |' % (mname(i), i, FIELD(i), ENCLINE(i)))
    return '\n'.join(out)


def AREADETAILS(spec):
    ids = [int(x) for x in spec.split(',') if x.strip()]
    blocks = []
    for i in ids:
        vis, hid = extract_items(i)
        tr_list = extract_trainers(i)
        if not vis and not hid and not tr_list:
            continue
        lines = ['**%s (%d):**' % (mname(i), i)]
        if vis:
            lines.append('- **Items:** ' + ' · '.join(vis))
        if hid:
            lines.append('- **Hidden items:** ' + ' · '.join(hid))
        if tr_list:
            lines.append('- **Trainers** (Standard; Hard +1, Casual −1):')
            for o in tr_list:
                lines.append('    ' + o)
        blocks.append('\n'.join(lines))
    return '\n\n'.join(blocks) if blocks else '_No item pickups or route trainers placed on these maps._'


# ---------------------------------------------------------------- teams
def moves_of(m):
    return ', '.join(mv(x) for x in m.get('Moves', '').split(',') if x) or '(level-up moves)'


def team_line(key, rival=False):
    if key not in trs:
        return '_`%s` not found_' % key
    t = trs[key]
    parts = []
    for m in t['mons']:
        s = sp(m['sp'], m.get('Form'))
        if rival and m['sp'] in STARTERS:
            s = 'Starter'
        it = item(m.get('Item', ''))
        parts.append('%s %d%s' % (s, m['lv'], (' @' + it) if it else ''))
    return ', '.join(parts)


def TEAM(spec):
    typ, name, ver = spec.split('|')
    ver = int(ver)
    key = '%s|%s|%d' % (typ, name, ver)
    if key not in trs:
        return '_Team `%s` not found in pbs/trainers.txt._' % key
    t = trs[key]
    rival = typ in RIVALS and ver != 96
    out = ['| Pokémon | Lv | Item | Ability | Moves |', '|---|---|---|---|---|']
    for m in t['mons']:
        s = sp(m['sp'], m.get('Form'))
        if rival and m['sp'] in STARTERS:
            s = '**Starter**†'
        nick = (' "%s"' % m['Name']) if m.get('Name') else ''
        abil = ab(m['Ability']) if m.get('Ability') else ('(slot %s)' % m.get('AbilityIndex', 0))
        mvs = '(regenerated for the swapped species)' if (rival and m['sp'] in STARTERS) else moves_of(m)
        out.append('| %s%s | %d | %s | %s | %s |' % (s, nick, m['lv'], item(m.get('Item', '')) or '—', abil, mvs))
    extra = []
    bag = t.get('items', '')
    if bag:
        extra.append('Bag: ' + ', '.join(item(x.strip()) for x in bag.split(',') if x.strip()))
    ivs = sorted(set(m.get('IV', '') for m in t['mons']) - {''})
    if ivs:
        extra.append('IV ' + '/'.join(ivs))
    if extra:
        out.append('\n*%s.*\n' % '; '.join(extra))
    for off, lab in ((100, 'Hard'), (200, 'Casual')):
        k2 = '%s|%s|%d' % (typ, name, ver + off)
        if k2 in trs:
            out.append('- **%s:** %s' % (lab, team_line(k2, rival)))
        else:
            out.append('- **%s:** no separate variant (Core uses Standard).' % lab)
    if rival:
        out.append("\n† The rival's starter is written as the Gen 1 line in PBS; Prismfall Core swaps it at battle start for the same-generation counterpart of your starter (same stage).")
    return '\n'.join(out)


def TEAMLINE(spec):
    typ, name, ver = spec.split('|')
    ver = int(ver)
    key = '%s|%s|%d' % (typ, name, ver)
    if key not in trs:
        return '_`%s` not in pbs/trainers.txt_' % key
    return team_line(key, typ in RIVALS and ver != 96)


# ---------------------------------------------------------------- quests
# Reboot Chapter routing for quests whose pre-reboot :chapter tag predated the Ch5-Ch9 shift:
#   Ch6 = Darkened Lumen (Gym 4 Rook)
#   Ch7 = Duneholt (Gym 5 Sahar)
#   Ch8 = Mirefen (Gym 6 Corvin)
#   Ch9 = Cindervault (Gym 7 Brann) + Ironreach Conclave (Gym 8 Kaito)
QUEST_CH_REBOOT = {
    'OS_OCTAVE_NOON_BELL': 7, 'OS_KEVIN': 7, 'OS_RIDDLE_CARAVAN': 7,
    'OS_TOMB_FREIGHT': 7, 'OS_UNOWN_MURALS': 7,
    'NA_OCTAVE_LAMPS_OUT': 8, 'NA_CLEAN_WATER': 8, 'NA_NOODLE_SCORE': 8, 'OS_SINKFIELD': 8,
    'AS_OCTAVE_TOO_LOUD': 9, 'AS_SEVEN_BOUTS': 9, 'AS_DRUDDIGON': 9, 'AS_ADEQUATE_SWORDS': 9,
    'AS_AFRAID_OF_HEIGHTS': 9, 'AS_ASHES': 9, 'AS_TRIAL_OF_TRUTH': 9,
    'NA_BEDSIDE_MANNER': 22, 'CR_ACCORD_CHAMPIONS': 22,
}

EVM_CH_REBOOT = {
    'OS_CARBINK': 7, 'OS_TRAPINCH': 7,
    'NA_GRIMER': 8, 'OS_STUNFISK': 8,
    'AS_RANK_DEINO': 9, 'AS_DRUDDIGON': 9, 'AS_NOIBAT': 9, 'AS_HOUNDOUR': 9,
}


def unlock_text(u, reqs=None):
    parts = []
    u = (u or '').strip('`').strip()
    if u:
        u = re.sub(r'switch\((\d+)\)', lambda m: 'S%s %s' % (m.group(1), SWITCH.get(m.group(1), '')), u)
        u = u.replace('badges >= ', 'Badges ≥ ').replace('&&', 'and')
        u = re.sub(r'var\(102\) >= (\d+)', r'Chapter \1 reached', u)   # V102 = STORY_CHAPTER
        u = u.replace('ruin_act4', 'Altered Act IV (`S194`)').replace('ruin_route', 'Full Act V Ruin Route (`S193`)')
        parts.append(u)
    if reqs:
        parts.append('after ' + ', '.join(reqs))
    return '; '.join(parts) if parts else 'available on arrival'


def fmt_reward_dict(r):
    if not r:
        return ''
    parts = []
    if r.get('money'):
        parts.append('₽%d' % int(r['money']))
    for it, qty in (r.get('items') or []):
        nm = item(it)
        parts.append('%s ×%d' % (nm, qty) if qty and int(qty) > 1 else nm)
    if r.get('pokemon'):
        pk = r['pokemon']
        if isinstance(pk, dict):
            s = sp(pk['species'], pk.get('form'))
            nick = ' "%s"' % pk['nickname'] if pk.get('nickname') else ''
            ab_s = ' (%s)' % ab(pk['ability']) if pk.get('ability') else ''
            parts.append('%s%s Lv %s%s' % (s, nick, pk.get('level', '?'), ab_s))
        else:
            parts.append(str(pk))
    if r.get('effects'):
        parts.append(r['effects'])
    if r.get('text'):
        parts.append(r['text'])
    return ', '.join(parts)


def format_quest_reward(q):
    parts = []
    base = fmt_reward_dict(q.get('reward_raw'))
    if base:
        parts.append(base)
    for ok, ov in (q.get('outcomes') or {}).items():
        s = fmt_reward_dict(ov)
        if s:
            parts.append('%s: %s' % (ok, s))
    if q.get('points'):
        parts.append('+%d pts' % int(q['points']))
    return '; '.join(parts) if parts else 'Trial progress'


def format_quest_line(q):
    where = q.get('where') or (mname(q['map']) if q.get('map') else '')
    loc = '%s, %s (%s)' % (q['giver'], where, q['map']) if q.get('map') else '%s, %s' % (q['giver'], where)
    what = q.get('what', '').strip()
    if what and not what.endswith(('.', '."', '!', '?', '!"', '?"')):
        what += '.'
    rec = (' · Rec. Lv %d' % q['rec_level']) if q.get('rec_level') else ''
    return '- **%s** (`%s`, %s%s). %s. Unlock: %s. %s Reward: %s.' % (
        q['name'], q['id'], q['trial_name'], rec, loc,
        unlock_text(q.get('unlock'), q.get('requires')), what, format_quest_reward(q)
    )


def QUESTS(ch):
    ch_i = int(ch)
    rows = []
    for q in quests:
        if q['id'].startswith('RUIN_CT_'):
            continue
        qch = QUEST_CH_REBOOT.get(q['id'], int(q['ch']) if str(q['ch']).isdigit() else -1)
        if qch == ch_i:
            rows.append(q)
    if not rows:
        return '_No Trial quests open in this chapter._'
    return '\n'.join(format_quest_line(q) for q in rows)


def RUINQUESTS(_arg):
    rows = [q for q in quests if q['id'].startswith('RUIN_CT_')]
    return '\n'.join(format_quest_line(q) for q in rows)


def POSTGAMEQUESTS(tier):
    t1 = {'PG_MELOETTA', 'PG_OGERPON', 'PG_PECHARUNT', 'PG_REGIS', 'PG_LAKES', 'PG_TYPENULL', 'PG_KUBFU', 'PG_ROAMERS'}
    t2 = {'PG_UBS', 'PG_TAPUS', 'PG_RUIN_QUARTET', 'PG_PARADOX', 'PG_CALYREX'}
    t3 = {'PG_WEATHER_TRIO', 'PG_TAO_TRIO', 'PG_GIRATINA', 'PG_ZYGARDE', 'PG_BOX_LEGENDS', 'PG_ARCEUS'}
    extra = {'CR_LIN', 'CR_ACCORD_CHAMPIONS', 'NA_BEDSIDE_MANNER'}
    target = {'t1': t1, 't2': t2, 't3': t3, 'extra': extra}[tier]
    rows = [q for q in quests if q['id'] in target]
    return '\n'.join(format_quest_line(q) for q in rows)


# ---------------------------------------------------------------- event mons
def EVENTMONS(ch):
    ch_i = int(ch)
    out = []
    for r in evm:
        ech = EVM_CH_REBOOT.get(r['id'], int(r['ch']) if str(r['ch']).isdigit() else -1)
        if ech != ch_i:
            continue
        s = sp(r['species'], r.get('form'))
        nick = ' "%s"' % r['nickname'] if r.get('nickname') else ''
        ab_s = ' (%s)' % ab(r['ability']) if r.get('ability') else ''
        lv_s = ' Lv %s' % r['level'] if r.get('level') else ''
        how = r.get('how', '').strip().rstrip('.')
        where = r.get('where', '').strip()
        out.append('- **%s%s**%s%s: %s, %s.%s' % (
            s, nick, lv_s, ab_s, r['kind'], where, (' ' + how + '.') if how else ''
        ))
    return '\n'.join(out) if out else '_None this chapter._'


# ---------------------------------------------------------------- mega stones & z-crystals
# Map badge unlock threshold -> earliest Story Reboot chapter where that badge count is held
BADGE_TO_REBOOT_CH = {
    0: 1, 1: 2, 2: 3, 3: 4, 4: 6, 5: 7, 6: 8, 7: 9,
    8: 10, 9: 11, 10: 12, 11: 13, 12: 14, 13: 15, 14: 16,
    15: 17, 16: 18, 17: 19, 18: 22, 21: 20,
}

# Explicit chapter placement overrides for items whose map is reached later than their badge count
STONE_CH_OVERRIDE = {
    'Manectite': 6,        # Zenith Prize Exchange rank 3 (Lumen City 194)
    'Glalitite': 11,       # Isenmar Great Tally rank 3 (Rimeholt 306)
    'Ampharosite': 5,      # EL_LAMP_LENS (Ferrow Lighthouse 106, Badges >= 3 -> Ch5/late Ch4)
    'Icium Z': 4,          # Frostwick Pass 577 (Rock Smash, Ch4)
    'Steelium Z': 7,       # Static Tunnels Depths 605 (Flash, Ch7 Brass Road)
    'Sceptilite': 10,      # Royal Chase 682 (Ch10)
    'Blastoisinite': 18,   # Prism Falls 681 (Badges >= 16 since the Ring moved to 15)
    'Rockium Z': 10,       # Grudgestone Quarry B1F 685 (Ch10)
    'Grassium Z': 10,      # Rootdeep 680 (Ch10)
    'Venusaurite': 11,     # Heartgarden 294 after J3 (Ch11)
    'Beedrillite': 19,     # Gossamer Heartwood 703 (Badges >= 17)
    'Altarianite': 18,     # Tetherline 732 (Badges >= 16)
    'Slowbronite': 11,     # Ebbmouth Sea Grotto 723 (Ch11)
    'Flyinium Z': 12,      # Cloudstair Summit 726 (Ch12)
    'Alakazite': 18,       # Lucent Athenaeum 345 (Badges >= 16)
    'Aerodactylite': 14,   # Sahar Dig Lab 209, Badges >= 12 (Ch14)
    'Pinsirite': 18,       # Gossamer Heartwood 703, EL_OLD_PINCER (Badges >= 16)
    'Gardevoirite': 18,    # Looking-Glass Wood 752 (Badges >= 16)
    'Mawilite': 20,        # Speculum 346, AN_SMILE_BEHIND_GLASS (Badges >= 18)
    'Scizorite': 19,       # Vane Hall 383, Gravenmoor (Badges >= 17)
    'Abomasite': 14,       # Hoarwood 701 (Badges >= 13)
    'Psychium Z': 14,      # Hindmoor 781 (Ch14)
    'Buginium Z': 18,      # Jawbone Ridge 780 (Badges >= 16)
    'Fairium Z': 18,       # Darkglass Mine B1F 785 (Badges >= 16)
    'Mimikium Z': 18,      # Lantern Hospice 384, Gravenmoor (Badges >= 16)
    'Absolite': 16,        # Slag Mesa 801 (Ch16)
    'Sablenite': 18,       # Barrow of the Wardens 804 (Badges >= 16)
    'Banettite': 16,       # Thistledown Manor 547, EL_DOLL_WHO_WAITED (Ch16)
    'Pidgeotite': 16,      # Gale Post Hall 325, ZE_RETURN_TO_SENDER (Ch16)
    'Metagrossite': 19,    # Strade Works 403 (Badges >= 17)
    'Gengarite': 19,       # Barrow Sanctum 805 (Badges >= 17)
    'Poisonium Z': 16,     # Smokestack Parade 811 (Ch16)
    'Ghostium Z': 16,      # Thistledown Manor 547 (Ch16)
    'Electrium Z': 16,     # Gale Post Hall 325 (Ch16)
    'Sharpedonite': 17,    # Underveil Sump Docks 424 (Ch17)
    'Swampertite': 17,     # The Drownings 821 (Ch17)
    'Charizardite Y': 17,  # The Brink 832 (Ch17)
    'Cameruptite': 17,     # Hearthguild Hall 244, AS_FORGE_REMEMBERS (Ch17)
    'Charizardite X': 17,  # Pyre Keep 248, AS_OLD_CINDER (Ch17)
    'Gyaradosite': 17,     # Aurelia Drowned Spires 824 (Ch17)
    'Houndoominite': 17,   # Underveil Moon Market 423 (Ch17)
    'Tyranitarite': 17,    # Cragholm 360, OS_TYRANT_HEART (Ch17)
    'Garchompite': 17,     # The Dry Tide 810 (Ch17)
    'Salamencite': 18,     # Crucible 240, AS_BRAZIER_WRIT (Badges >= 16)
    'Firium Z': 18,        # Crucible 240 (with the Salamencite)
    'Groundium Z': 17,     # Cragholm 360 (Ch17)
    'Darkinium Z': 17,     # Underveil Moon Market 423 (Ch17)
    'Dragonium Z': 17,     # Pyre Keep 248 (Ch17)
    'Waterium Z': 17,      # Under the Drownings 822 (Ch17)
    'Galladite': 18,       # Gloamwood Verge 841 (Ch18)
    'Medichamite': 18,     # Iron Pit 263 (Ch18)
    'Heracronite': 18,     # Gossamer Wood 524 (Ch18)
    'Lopunnite': 18,       # Pell Playhouse 154, EL_ENCORE (Ch18)
    'Kangaskhanite': 18,   # Frostflat Causeway 560, IS_CAUSEWAY_MATRIARCH (Ch18)
    'Normalium Z': 18,     # Pell Playhouse 154 (Ch18)
    'Snorlium Z': 18,      # Mothwell 850 (Ch18)
    'Steelixite': 19,      # Wyrmscar Rift 864 (Ch19)
    'Blazikenite': 19,     # Thornwatch 870 (Ch19)
    'Lucarionite': 19,     # Last Rung 260, NA_MEMORY_KATA (Ch19)
    'Fightinium Z': 19,    # Last Rung 260 (Ch19)
    'Audinite': 22,        # Post-game Mirefen Infirmary 223, NA_BEDSIDE_MANNER (Ch22)
    'Latiasite': 22,       # Shardfall Isles 905 (Ch22)
    'Latiosite': 22,       # Shardfall Isles 905 (Ch22)
}


def STONES(ch):
    ch_i = int(ch)
    out = []
    for r in stones:
        if r['item'].startswith('Aggronite') or r['item'] == 'Eevium Z':
            continue
        c = STONE_CH_OVERRIDE.get(r['item'], BADGE_TO_REBOOT_CH.get(r['badges'], 22))
        if c != ch_i:
            continue
        kind = 'Mega Stone' if r['kind'] == 'stone' else 'Z-crystal'
        loc = re.sub(r'\s*\((\d+)\)\s*$', r' (map \1)', r['where'])
        out.append('- **%s** (%s, from Badge %d): %s. %s.' % (
            r['item'], kind, r['badges'], loc, r['how'].replace('`', '').rstrip('.')
        ))
    return '\n'.join(out) if out else '_None placed for this chapter._'


# ---------------------------------------------------------------- postgame 18-warden gauntlet
WARDEN_GAUNTLET_ORDER = [
    (1, 'Kaito Ren', 'Fighting', 'LEADER_KAITO|Kaito|98'),
    (2, 'Dorian Pell', 'Normal', 'LEADER_DORIAN|Dorian|98'),
    (3, 'Tamsin Loom', 'Bug', 'LEADER_TAMSIN|Tamsin|98'),
    (4, 'Marisol Reyes', 'Water', 'LEADER_MARISOL|Marisol|98'),
    (5, 'Rook Calder', 'Electric', 'LEADER_ROOK|Rook|98'),
    (6, 'Sahar Ostrand', 'Ground', 'LEADER_SAHAR|Sahar|98'),
    (7, 'Corvin Mott', 'Poison', 'LEADER_CORVIN|Corvin|98'),
    (8, 'Brann Holloway', 'Fire', 'LEADER_BRANN|Brann|98'),
    (9, 'Juno Hale', 'Grass', 'LEADER_JUNO|Juno|60'),
    (10, 'Anja Sorrel', 'Ice', 'LEADER_ANJA|Anja|98'),
    (11, 'Odessa Gale', 'Flying', 'LEADER_ODESSA|Odessa|98'),
    (12, 'Ilsa Marr', 'Psychic', 'LEADER_ILSA|Ilsa|98'),
    (13, 'Bastian Ore', 'Rock', 'LEADER_BASTIAN|Bastian|98'),
    (14, 'Ysolde Ashgrave', 'Ghost', 'LEADER_YSOLDE|Ysolde|98'),
    (15, 'Magnus Strade', 'Steel', 'LEADER_MAGNUS|Magnus|98'),
    (16, 'Nyx Calloway', 'Dark', 'LEADER_NYX|Nyx|98'),
    (17, 'Celestine Aubade', 'Fairy', 'LEADER_CELESTINE|Celestine|98'),
    (18, 'Sigrun Ashfall', 'Dragon', 'LEADER_SIGRUN|Sigrun|98'),
]


def WARDEN_GAUNTLET(_arg):
    out = ['| # | Warden | Type | Standard Team (from `pbs/trainers.txt`, v98 / Juno v60–62) |', '|---|---|---|---|']
    for idx, wname, wtype, key in WARDEN_GAUNTLET_ORDER:
        rival = key.startswith('LEADER_JUNO')
        out.append('| %d | **%s** | %s | %s |' % (idx, wname, wtype, team_line(key, rival)))
    return '\n'.join(out)


# ---------------------------------------------------------------- ruin gauntlets
RUIN_GAUNTLET_SPECS = {
    'RG1_CRAGHOLM': [
        ('Bout 1/4: Miners\' Vanguard (Foreman Garrett)', 'FOREMAN|Garrett|96', ':CRYSTAL_CAVERN', None),
        ('Bout 2/4: Deep-Seam Foremen (Foreman Maren)', 'FOREMAN|Maren|96', ':CRYSTAL_CAVERN', None),
        ('Bout 3/4: Warden Bastian Ore (Last Stand)', 'LEADER_BASTIAN|Bastian|96', ':DARK_CRYSTAL', None),
        ('Bout 4/4: Unleashed Primordial Groudon *(50% HP/PP heal before)*', None, ':DESERT', 'Boss `:GROUDON_UNDERSANDS` (3 Bars, Lv 66 boss scaling)'),
    ],
    'RG2_GRAVENMOOR': [
        ('Bout 1/3: Synod Bell-Ringers (Cantor Sera)', 'CANTOR|Sera|96', ':HOLLOW_CATHEDRAL', None),
        ('Bout 2/3: Mourner\'s Choir (Embalmer Vane)', 'EMBALMER|Vane|96', ':HOLLOW_CATHEDRAL', None),
        ('Bout 3/3: Warden Ysolde (Broken Vow)', 'LEADER_YSOLDE|Ysolde|96', ':HOLLOW_CATHEDRAL + Inverse', None),
    ],
    'RG3_CROSSFIRE': [
        ('Bout 1/4: Meridian Directorate Strike Squad (Drax)', 'MERIDIAN_DIRECTORATE|Drax|96', ':FACTORY', None),
        ('Bout 2/4: Sump Baron Enforcers (Mirella, Double)', 'SUMP_BARON|Mirella|96', ':CORROSIVE_MIRE (Double)', None),
        ('Bout 3/4: Warden Magnus (Grid Lock) *(50% HP/PP heal before)*', 'LEADER_MAGNUS|Magnus|1', ':FACTORY', None),
        ('Bout 4/4: Warden Nyx (Inverse Assassination)', 'LEADER_NYX|Nyx|1', ':NEW_MOON + Inverse', None),
    ],
    'RG4_GLOAMWOOD': [
        ('Bout 1/4: Thornguard Phalanx (Rowe, Double)', 'THORNGUARD|Rowe|96', ':SILKWOOD (Double)', None),
        ('Bout 2/4: Warden Tamsin (Last Silk)', 'LEADER_TAMSIN|Tamsin|96', ':SILKWOOD', None),
        ('Bout 3/4: Juno & Ogerpon (Heartbreak Ambush) *(50% HP/PP heal before)*', 'RIVAL_JUNO|Juno|96', ':FLOWER_GARDEN', None),
        ('Bout 4/4: Warden Celestine (Inverted Fairy Tale)', 'LEADER_CELESTINE|Celestine|1', ':FAIRY_TALE + Inverse', None),
    ],
    'RG5_GLASS_DUNES': [
        ('Bout 1/4: Ashkaar Pyre Vanguard (Officer Bram)', 'ASHKAAR_OFFICER|Bram|96', ':VOLCANIC', None),
        ('Bout 2/4: Isenmar Frost Wall (Officer Soren)', 'ISENMAR_OFFICER|Soren|96', ':FROZEN_LAKE', None),
        ('Bout 3/4: Sigrun & Marisol Emergency Alliance (Double) *(50% HP/PP heal before)*', 'DOUBLE:LEADER_SIGRUN|Sigrun|1+LEADER_MARISOL|Marisol|96', ':GLASS_DUNES (Double)', None),
        ('Bout 4/4: Dual-Legend Bleed Clash *(50% HP/PP heal before)*', None, ':BLEED', 'Boss `:KYOGRE_GLASS_DUNES` (3 Bars, Lv 85 boss scaling)'),
    ],
    'RG6_EIGHTEEN_GATES': [
        ('Bout 1/4: Crownhaven Wardguard Line (Vanguard, Double)', 'WARDGUARD|Vanguard|96', ':COLOSSEUM (Double)', None),
        ('Bout 2/4: Pageant Master Dorian (Defiant Encore)', 'LEADER_DORIAN|Dorian|96', ':GRAND_STAGE (Stage 3)', None),
        ('Bout 3/4: Veteran Kaito (No Mercy) *(50% HP/PP heal before)*', 'LEADER_KAITO|Kaito|96', ':COLOSSEUM', None),
        ('Bout 4/4: Kestrel Vane — Hero\'s Last Stand *(50% HP/PP heal before)*', 'RIVAL_KESTREL|Kestrel|96', ':PRISM_ARENA', None),
    ],
    'RG7_FINAL_CROWN': [
        ('Stage 1/3: Broken Sovereign Valen', 'CHAMPION_VALEN|Valen|1', ':PRISM_ARENA', None),
        ('Stage 2/3: Gilded King Aurelius *(Full heal before; skipped if `:ruin_walk == :reflection`)*', 'GILDED_AURELIUS|Aurelius|0', ':PRISM_ARENA + Inverse', None),
        ('Stage 3/3: Judgment Arceus *(50% HP/PP heal before)*', None, ':PRISM_ARENA → :INVERSE', '7-Bar Boss `:ARCEUS_JUDGMENT` (Lv 100, with Giratina-Origin partner)'),
    ],
}


def RUIN_GAUNTLET(gid):
    rows = RUIN_GAUNTLET_SPECS[gid]
    out = ['| Bout | Field / Rules (`noBagItems`) | Team (from `pbs/trainers.txt`) |', '|---|---|---|']
    for label, key, fld, boss_note in rows:
        if boss_note:
            tm = boss_note
        elif key.startswith('DOUBLE:'):
            k1, k2 = key[7:].split('+')
            tm = '**Sigrun:** %s / **Marisol:** %s' % (team_line(k1), team_line(k2))
        else:
            tm = team_line(key)
        out.append('| %s | `%s` | %s |' % (label, fld, tm))
    return '\n'.join(out)


def FIELD(mid):
    return fname(names['fields'].get(str(mid)))


def BUILT(mid):
    return 'built' if int(mid) in built else 'not built'


FUN = {
    'ENC': lambda a: ENC(int(a)),
    'ENCLINE': lambda a: ENCLINE(int(a)),
    'ITEMS': lambda a: ITEMS(int(a)),
    'TRAINERS': lambda a: TRAINERS(int(a)),
    'TEAM': TEAM,
    'TEAMLINE': TEAMLINE,
    'QUESTS': QUESTS,
    'RUINQUESTS': RUINQUESTS,
    'POSTGAMEQUESTS': POSTGAMEQUESTS,
    'STONES': STONES,
    'FIELD': FIELD,
    'BUILT': BUILT,
    'AREAS': AREAS,
    'AREADETAILS': AREADETAILS,
    'TRLIST': TRLIST,
    'EVENTMONS': EVENTMONS,
    'WARDEN_GAUNTLET': WARDEN_GAUNTLET,
    'RUIN_GAUNTLET': RUIN_GAUNTLET,
}


def render(text):
    def rep(m):
        f, a = m.group(1), m.group(2)
        if f not in FUN:
            raise KeyError('Unknown placeholder function: %s' % f)
        return FUN[f](a)
    return re.sub(r'\{\{(\w+):([^}]+)\}\}', rep, text)


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    txt = render(open(src, encoding='utf-8').read())
    # Python-Markdown needs a blank line before a list that follows a paragraph or table
    lines, fixed, fence = txt.split('\n'), [], False
    LIST = re.compile(r'^(- |\d+\. )')
    for ln in lines:
        if ln.startswith('```'):
            fence = not fence
        if not fence and LIST.match(ln) and fixed:
            prev = fixed[-1]
            if prev.strip() and not LIST.match(prev) and not prev.startswith('    ') and not prev.startswith('>'):
                fixed.append('')
        fixed.append(ln)
    txt = '\n'.join(fixed)
    left = re.findall(r'\{\{[^}]+\}\}', txt)
    if left:
        print('UNRESOLVED', left[:10])
        sys.exit(1)
    open(dst, 'w', encoding='utf-8').write(txt)
    print('wrote', dst, len(txt.splitlines()), 'lines,', len(txt.encode('utf-8')), 'bytes')
