#!/usr/bin/env python3
"""smogon_strength.py - how strong each Pokemon in the by-badge list is by Smogon's tiers, and which strong ones the
player can get before their act (Reuben, 2026-12-14: "we want to have all strong pokemon locked behind later chapters
aside from starters"; 13:32: "S band only appears in act 5, a in act 4, b in act 3, c in act 2 and d in act 1", and
"take the pokemon's strongest state since generation 4 and use that as its band strength").

Strength comes from Pokemon Showdown's formats-data (Smogon's own tiers) for every generation from 4 to 9: singles
(`tier`) and doubles (`doublesTier`, from Gen 5), plus Gen 9 National Dex (`natDexTier`) where it is UU or higher (its
lowest tier, RU, holds over 500 Pokemon and says nothing). A Pokemon's band is its PEAK: the best tier it has held in any
of those generations in either format, so a Garchomp (Gen 4 Uber) or a Weavile (Gen 4 OU) is rated by its best days.

  S   Uber / AG / DUber                   the legendary-grade ones
  A   OU / UUBL / DOU / (OU)              the standard of competitive play
  B   UU / RUBL / DUU                     strong
  C   RU / NUBL                           solid
  D   NU and below, (DUU), NFE, LC        the rest
A generation's catch-all bottom tier counts as D (Gen 5 doubles has only DUber, DOU and DUU, so its DUU is the rest).

Floors (the first stretch of the story a band may appear in; stretches are maps.json segments, see stages.py):
  D Act I (any time), C Act II (stage 4), B Act III (stage 8), A Act IV (stage 12), S Act V (stage 16).
Starters (and their evolutions) are exempt: the player picks 1 of 27. Mega Stones are rated by the Mega's peak (Gen 6
and 7 singles and doubles, National Dex) and come at max(the Mega Ring's stage, the stone's).

Velmoran forms are Prismfall's own (new types and stats), so Smogon has no tier for them. A fully evolved Velmoran form
is rated against the regular Pokémon nearest it in base stats (Reuben 2026-12-14: "make the velmora form strength relative
to the strength of alternative pokemon of that strength"): the K_PEERS non-legendary final forms nearest it by all six
stats, by base stat total and by battle profile (better attacking stat, Speed, bulk), the mean of their peak scores
giving its band (stat_score). Its unevolved forms are NFE (D); the line's floor is its final form's
(tools/availability/by_badge.py line_floors).

    python3 -I tools/availability/smogon_strength.py --showdown DIR    # DIR: data/formats-data.ts and the gen4-8 mods
    python3 -I tools/availability/smogon_strength.py                   # from the saved snapshot design/smogon_tiers.json
Writes design/POKEMON_STRENGTH.md and design/pokemon_strength.csv. Reads design/pokemon_by_badge.csv (run by_badge.py
first)."""
import argparse, csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = '/home/claude/ref/ebdx_renovation'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stages as ST
SNAP = os.path.join(ROOT, 'design', 'smogon_tiers.json')

S_SCORE = {'AG': 8, 'Uber': 7, 'OU': 6, 'UUBL': 5.5, 'UU': 5, 'RUBL': 4.5, 'RU': 4, 'NUBL': 3.5, 'NU': 3,
           'PUBL': 2.5, 'PU': 2, 'ZUBL': 1.5, 'ZU': 1, 'NFE': 0.5, 'LC': 0, 'LC Uber': 0.5}
D_SCORE = {'DUber': 7, 'DOU': 6, 'DUU': 4.5, '(DUU)': 2, 'DNU': 2, 'NFE': 0.5, 'LC': 0}
BANDS = [('S', 7), ('A', 5.5), ('B', 4.5), ('C', 3.5), ('D', -1)]
FLOORS = {'S': 16, 'A': 12, 'B': 8, 'C': 4, 'D': 0}          # stages: Act V, IV, III, II, I
FLOOR_ACT = {'S': 'Act V', 'A': 'Act IV', 'B': 'Act III', 'C': 'Act II', 'D': 'Act I'}
GENS = [('gen9', 'SV'), ('gen8', 'SwSh'), ('gen7', 'SM'), ('gen6', 'XY'), ('gen5', 'BW'), ('gen4', 'DPP')]
CATCH_ALL = {('gen5', 'doublesTier'): 'DUU'}                  # a generation's bottom tier that holds "the rest"
NO_TIER = ('Illegal', 'Unreleased', 'CAP', 'CAP LC', 'CAP NFE')
ACT = lambda st: ST.ACTS[ST.act_of(st)]
MEGA = {'MANECTITE': 'manectricmega', 'GLALITITE': 'glaliemega', 'AMPHAROSITE': 'ampharosmega',
        'SCEPTILITE': 'sceptilemega', 'BLASTOISINITE': 'blastoisemega', 'VENUSAURITE': 'venusaurmega',
        'BEEDRILLITE': 'beedrillmega', 'ALTARIANITE': 'altariamega', 'SLOWBRONITE': 'slowbromega',
        'ALAKAZITE': 'alakazammega', 'AERODACTYLITE': 'aerodactylmega', 'PINSIRITE': 'pinsirmega',
        'AGGRONITE': 'aggronmega', 'GARDEVOIRITE': 'gardevoirmega', 'MAWILITE': 'mawilemega', 'SCIZORITE': 'scizormega',
        'ABOMASITE': 'abomasnowmega', 'ABSOLITE': 'absolmega', 'SABLENITE': 'sableyemega', 'BANETTITE': 'banettemega',
        'PIDGEOTITE': 'pidgeotmega', 'METAGROSSITE': 'metagrossmega', 'GENGARITE': 'gengarmega',
        'SHARPEDONITE': 'sharpedomega', 'SWAMPERTITE': 'swampertmega', 'CHARIZARDITEY': 'charizardmegay',
        'CAMERUPTITE': 'cameruptmega', 'CHARIZARDITEX': 'charizardmegax', 'GYARADOSITE': 'gyaradosmega',
        'HOUNDOOMINITE': 'houndoommega', 'TYRANITARITE': 'tyranitarmega', 'GARCHOMPITE': 'garchompmega',
        'SALAMENCITE': 'salamencemega', 'GALLADITE': 'gallademega', 'MEDICHAMITE': 'medichammega',
        'HERACRONITE': 'heracrossmega', 'LOPUNNITE': 'lopunnymega', 'KANGASKHANITE': 'kangaskhanmega',
        'STEELIXITE': 'steelixmega', 'BLAZIKENITE': 'blazikenmega', 'LUCARIONITE': 'lucariomega', 'AUDINITE': 'audinomega',
        'LATIASITE': 'latiasmega', 'LATIOSITE': 'latiosmega'}
SUFFIX = {'Alolan': 'alola', 'Galarian': 'galar', 'Hisuian': 'hisui', 'Paldean': 'paldea'}
SPECIAL = {'INDEEDEE_1': 'indeedeef', 'ORICORIO_1': 'oricoriopompom', 'GIRATINA_1': 'giratinaorigin',
           'ZYGARDE_2': 'zygardecomplete', 'DARMANITAN_2': 'darmanitangalar', 'MEOWTH_2': 'meowthgalar',
           'DARUMAKA_2': 'darumakagalar', 'NIDORANfE': 'nidoranf', 'NIDORANmA': 'nidoranm'}


def parse_formats(path):
    """{showdown id: {tier, doublesTier, natDexTier, isNonstandard}} read as data (no code is run)."""
    out = {}
    cur = None
    for line in open(path, encoding='utf-8'):
        m = re.match(r'^\t(\w+): \{', line)
        if m: cur = out.setdefault(m.group(1), {}); continue
        m = re.match(r'^\t\t(tier|doublesTier|natDexTier|isNonstandard): "([^"]*)"', line)
        if m and cur is not None: cur[m.group(1)] = m.group(2)
    return out


def snapshot(sd):
    data = {'gen9': parse_formats(os.path.join(sd, 'data_formats-data.ts'))}
    for g in (8, 7, 6, 5, 4):
        data['gen%d' % g] = parse_formats(os.path.join(sd, 'data_mods_gen%d_formats-data.ts' % g))
    return data


def form_names():
    names = {}
    for f in ('pokemon_forms.txt', 'pokemon_forms_Gen_9_Pack.txt'):
        p = os.path.join(BASE, 'PBS', f)
        if not os.path.exists(p): continue
        key = None
        for line in open(p, encoding='utf-8-sig'):
            m = re.match(r'^\[(\w+),(\d+)\]', line)
            if m: key = '%s_%s' % m.groups(); continue
            m = re.match(r'^FormName\s*=\s*(.+)', line)
            if m and key: names[key] = m.group(1).strip()
    return names


def sd_id(key, forms):
    if key in SPECIAL: return SPECIAL[key]
    base, _, form = key.partition('_')
    b = re.sub(r'[^a-z0-9]', '', base.lower())
    if not form: return b
    nm = forms.get(key, '')
    for word, suf in SUFFIX.items():
        if nm.startswith(word): return b + suf
    return b                                          # a cosmetic form (flower colour, season, sex): the species' tier


def sc(t, table):
    if not t: return -1
    if t in table: return table[t]
    u = t.strip('()')
    return table[u] - 0.5 if u in table else -1          # "(OU)": in the tier, low usage


def gen_tiers(sid, data, gen):
    """(singles, doubles) tiers a species held in one generation, or None where it had none"""
    e = data.get(gen, {}).get(sid, {})
    if e.get('isNonstandard') in ('Past', 'Future', 'CAP', 'LGPE', 'Custom'): return None, None
    s = e.get('tier') if e.get('tier') not in (None,) + NO_TIER else None
    d = e.get('doublesTier') if e.get('doublesTier') not in (None,) + NO_TIER else None
    if d and CATCH_ALL.get((gen, 'doublesTier')) == d: d = '(DUU)'
    return s, d


def peak(sid, data, gens=GENS):
    """the best singles tier (and its generation), the best doubles tier (and its generation), the National Dex tier,
    the peak score, and the score now (the latest generation the species has tiers in)"""
    bs = bd = None; bsg = bdg = ''; now = None
    for gen, lab in gens:
        s, d = gen_tiers(sid, data, gen)
        if now is None and (s or d): now = max(sc(s, S_SCORE), sc(d, D_SCORE))
        if s and sc(s, S_SCORE) > sc(bs, S_SCORE): bs, bsg = s, lab
        if d and sc(d, D_SCORE) > sc(bd, D_SCORE): bd, bdg = d, lab
    nd = data['gen9'].get(sid, {}).get('natDexTier')
    v = max(sc(bs, S_SCORE), sc(bd, D_SCORE))
    if sc(nd, S_SCORE) >= S_SCORE['UU']: v = max(v, sc(nd, S_SCORE))
    if now is None: now = sc(nd, S_SCORE) if sc(nd, S_SCORE) >= S_SCORE['UU'] else -1
    return bs, bsg, bd, bdg, nd, v, now


K_PEERS = 15
VELMORA_PBS = os.path.join(ROOT, 'pbs', 'pokemon_forms_velmora.txt')


def stat_table():
    """{key: {'stats': (HP, Atk, Def, Spe, SpA, SpD), 'flags', 'evolves', 'name'}}: the reference species (base forms)
    and Prismfall's Velmoran forms (key SPECIES_1; they evolve when their species does)"""
    out = {}
    for path, is_form in [(os.path.join(BASE, 'PBS', f), False) for f in ('pokemon.txt', 'pokemon_base_Gen_9_Pack.txt')] + \
                         [(VELMORA_PBS, True)]:
        if not os.path.exists(path): continue
        cur = None
        for line in open(path, encoding='utf-8-sig'):
            t = line.strip()
            m = re.match(r'^\[(\w+)(?:,(\d+))?\]$', t)
            if m:
                if is_form != bool(m.group(2) and m.group(2) != '0'): cur = None; continue
                cur = m.group(1) + ('_' + m.group(2) if is_form else '')
                b = out.get(m.group(1), {})
                out[cur] = {'stats': b.get('stats'), 'flags': b.get('flags', ''), 'evolves': b.get('evolves', False),
                            'name': b.get('name', m.group(1).title())}
                continue
            if not cur or '=' not in t or t.startswith('#'): continue
            k, v = [x.strip() for x in t.split('=', 1)]
            if k == 'BaseStats': out[cur]['stats'] = tuple(int(x) for x in v.split(','))
            elif k == 'Flags': out[cur]['flags'] = v
            elif k == 'Name': out[cur]['name'] = v
            elif k in ('Evolution', 'Evolutions'): out[cur]['evolves'] = bool(v)
    return out


def _profile(s):
    """what a Pokémon brings to a fight, in three numbers: its better attacking stat, its Speed, its bulk"""
    return (max(s[1], s[4]), s[3], s[0] + s[2] + s[5])


DISTANCES = (                                    # the three ways a Velmoran form is compared with regular Pokémon
    ('stats', lambda a, b: sum((x - y) ** 2 for x, y in zip(a, b))),                       # all six base stats
    ('total', lambda a, b: abs(sum(a) - sum(b))),                                          # base stat total
    ('profile', lambda a, b: sum((x - y) ** 2 for x, y in zip(_profile(a), _profile(b)))),  # attack, Speed, bulk
)


def rating_pool(data, st=None):
    """the regular Pokémon a Velmoran form is measured against: non-legendary final forms with a Smogon tier"""
    st = st or stat_table()
    pool = []
    for k, d in st.items():
        if k.endswith('_1') or not d['stats'] or d['evolves']: continue
        if any(f in d['flags'] for f in ('Legendary', 'Mythical', 'UltraBeast')): continue
        v = peak(sd_id(k, {}), data)[5]
        if v >= 0: pool.append((k, d['stats'], v, d['name']))
    return pool


def stat_score(stats, pool, exclude=None):
    """the strength a set of base stats predicts: for each of the DISTANCES, the mean peak score of the K_PEERS nearest
    regular Pokémon; then the mean of the three. (Checked on the regular Pokémon themselves, each left out of its own
    pool: it lands within one band of the real one for 3 in 4. Stats alone; types, abilities and moves are not seen.)"""
    cands = [p for p in pool if p[0] != exclude]
    means = []
    for _n, dist in DISTANCES:
        near = sorted(cands, key=lambda p: dist(p[1], stats))[:K_PEERS]
        means.append(sum(p[2] for p in near) / len(near))
    return sum(means) / len(means)


def velmoran_ratings(data=None):
    """{SPECIES_1: {'band', 'score', 'bst', 'peers': [(name, band)]}} for every Velmoran form. A final form is rated
    by stat_score; an unevolved one is NFE (band D) and shares its line's floor. 'peers' = the six regular Pokémon
    nearest in all six stats, for the report."""
    data = data or json.load(open(SNAP, encoding='utf-8'))
    st = stat_table()
    pool = rating_pool(data, st)
    out = {}
    for k, d in st.items():
        if not k.endswith('_1') or not d['stats']: continue
        if d['evolves']:
            out[k] = {'band': 'D', 'score': S_SCORE['NFE'], 'bst': sum(d['stats']), 'peers': []}
            continue
        v = stat_score(d['stats'], pool)
        near = sorted(pool, key=lambda p: DISTANCES[0][1](p[1], d['stats']))[:6]
        out[k] = {'band': band(v), 'score': round(v, 2), 'bst': sum(d['stats']), 'peers': [(p[3], band(p[2])) for p in near]}
    return out


def band(v):
    for b, lim in BANDS:
        if v >= lim: return b
    return 'D'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--showdown', help='a folder with Showdown\'s formats-data files (data_formats-data.ts, '
                                       'data_mods_gen8_formats-data.ts, data_mods_gen7_formats-data.ts)')
    a = ap.parse_args()
    if a.showdown:
        data = snapshot(a.showdown)
        json.dump(data, open(SNAP, 'w', encoding='utf-8'), sort_keys=True, separators=(',', ':'))
    data = json.load(open(SNAP, encoding='utf-8'))
    forms = form_names()
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'design', 'pokemon_by_badge.csv'), encoding='utf-8')))
    by_name = {r['pokemon']: r for r in rows}

    def from_starter(r, seen=()):
        if r['how'] == 'starter': return True
        if r['how'] == 'evolution':
            src = re.sub(r'^from ', '', r['where']).strip()
            p = by_name.get(src)
            if p and p['pokemon'] not in seen: return from_starter(p, seen + (r['pokemon'],))
        return False

    vel = velmoran_ratings(data)
    lp = os.path.join(ROOT, 'design', 'line_floors.json')     # by_badge.py: badges = stages
    lines = json.load(open(lp, encoding='utf-8')) if os.path.exists(lp) else {}
    out = []
    for r in rows:
        key = r['id']; b = int(r['stage'])
        velmoran = '(Velmoran)' in r['pokemon'] or (key.endswith('_1') and forms.get(key, '') == '' and
                                                     not key.startswith(('GIRATINA', 'INDEEDEE', 'ORICORIO')))
        sid = sd_id(key, forms)
        s, sg, d, dg, nd, v, now = peak(sid, data)
        if velmoran:
            vr = vel.get(key if key.endswith('_1') else key + '_1')
            s = sg = d = dg = nd = ''
            v = now = vr['score'] if vr else -1
        bd = band(v)
        floor = max(FLOORS.get(bd, 0), lines.get(key, 0))      # its line's floor (its strongest member's), at least its own
        early = (floor is not None and b < floor and not from_starter(r) and r['legendary'] != 'yes' or
                 (r['legendary'] == 'yes' and b < 19))
        out.append(dict(pokemon=r['pokemon'], id=key, stage=b, act=ACT(b), badges=int(r['badges']), band=bd,
                        band_now=band(now), velmoran='yes' if velmoran else '', singles=s or '', singles_gen=sg,
                        doubles=d or '', doubles_gen=dg, natdex=nd or '', how=r['how'], where=r['where'],
                        starter='yes' if from_starter(r) else '', bst=r['bst'], floor=floor if floor is not None else '',
                        too_early=(floor - b) if (early and floor is not None and b < floor) else ''))

    # Mega Stones: the Mega's National Dex tier, available at max(ring, stone)
    mega_src = open(os.path.join(ROOT, 'plugins', 'Prismfall Mega', '001_Mega_Config.rb'), encoding='utf-8').read()
    ring_badges = int(re.search(r'RING_BADGES\s*=\s*(\d+)', mega_src).group(1))
    ring = ST.stage_for_badges(ring_badges)
    unreached = set(json.load(open(os.path.join(ROOT, 'design', 'map_faults.json'))).get('unreached', [])) \
        if os.path.exists(os.path.join(ROOT, 'design', 'map_faults.json')) else set()
    megas = []
    for m in re.finditer(r'^\s*:(\w+?ITE[XY]?)\s*=>\s*\{\s*:badges\s*=>\s*(\d+),(.*)$', mega_src, re.M):
        stone, sb, rest = m.group(1), int(m.group(2)), m.group(3)
        sid = MEGA.get(stone)
        if not sid: continue
        mp = re.search(r':map\s*=>\s*(\d+)', rest)
        where = re.search(r':where\s*=>\s*"([^"]*)"', rest)
        where = where.group(1) if where else ''
        s7, sg7, d7, dg7, nd, v, _ = peak(sid, data, [g for g in GENS if g[0] in ('gen7', 'gen6')])
        bd = band(v)
        avail = max(ring, ST.stage_for_badges(sb))
        lost = mp is not None and int(mp.group(1)) in unreached
        megas.append(dict(stone=stone, mega=sid, stage=avail, stone_badges=sb, natdex=nd or '',
                          usum=(s7 + ' ' + sg7) if s7 else '', usum_doubles=(d7 + ' ' + dg7) if d7 else '',
                          band=bd, floor=FLOORS[bd], too_early=(FLOORS[bd] - avail) if avail < FLOORS[bd] else '',
                          where=where + (' (on a map nothing leads to)' if lost else '')))

    with open(os.path.join(ROOT, 'design', 'pokemon_strength.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader(); w.writerows(out)
    write_md(out, megas, ring, ring_badges, vel)
    early = [o for o in out if o['too_early'] != '']
    print('smogon_strength: %d Pokemon rated; %d strong ones come before their floor; %d Mega Stones' % (
        len(out), len(early), len(megas)))


def write_md(out, megas, ring, ring_badges, vel):
    L = ['# Pokémon strength by act (Smogon tiers, peak since Gen 4)', '',
         'Generated by `tools/availability/smogon_strength.py` from `design/pokemon_by_badge.csv` and Smogon\'s tiers '
         '(Pokémon Showdown\'s formats-data for Gens 4–9, saved in `design/smogon_tiers.json`).', '',
         '**Band** = the best tier a Pokémon has held in Smogon singles or doubles in any generation from 4 to 9 (and '
         'National Dex at UU or higher): **S** Uber/AG/DUber, **A** OU/UUBL/DOU, **B** UU/RUBL/DUU, **C** RU/NUBL, '
         '**D** the rest. **Now** is the band by its latest generation alone, to show what the peak rule moved. '
         '**Floor** = the first act the band may appear in: D Act I, C Act II, B Act III, A Act IV, S Act V. '
         '**Stage** = the stretch of the story (maps.json segment; `tools/availability/stages.py`). Starters and their '
         'evolutions are exempt. Velmoran forms are rated by the regular Pokémon nearest them in base stats (below).', '',
         'The game enforces the floors (2026-12-14): a whole evolution line arrives in the act its strongest member\'s band '
         'opens in, and nothing is held back at evolution (`design/line_floors.json`, `tools/availability/by_badge.py`): '
         'wild slots sit in badge-tier overlays from that act\'s seals (`tools/availability/wild_floors.py`), and the early '
         'gifts and catches that were too strong became spars or wait. Floors in Warden Seals: S 16, A 12, B 8, C 4.', '']
    from collections import Counter
    L += ['## Bands by act', '', '| Act | Stages | S | A | B | C | D | of them Velmoran |', '|---|---|---|---|---|---|---|---|']
    for act, lo, hi in (('Act I', 0, 3), ('Act II', 4, 7), ('Act III', 8, 11), ('Act IV', 12, 15), ('Act V', 16, 18),
                        ('post-game', 19, 19)):
        c = Counter(o['band'] for o in out if lo <= o['stage'] <= hi and o['starter'] != 'yes')
        nv = sum(1 for o in out if lo <= o['stage'] <= hi and o['starter'] != 'yes' and o['velmoran'])
        L.append('| %s | %d-%d | %d | %d | %d | %d | %d | %d |' % (act, lo, hi, c['S'], c['A'], c['B'], c['C'], c['D'], nv))
    moved = [o for o in out if not o['velmoran'] and o['band'] != o['band_now'] and o['band_now']]
    L += ['', 'The peak rule raised %d Pokémon above their current band.' % len(moved)]
    early = sorted([o for o in out if o['too_early'] != ''], key=lambda o: (o['band'], o['stage'], o['pokemon']))
    L += ['', '## Pokémon that come before their act (%d)' % len(early), '',
          '| Pokémon | Band (now) | Peak singles | Peak doubles | Stage | Act | Floor | Early by | How | Where / from |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for o in early:
        L.append('| %s | %s (%s) | %s %s | %s %s | %d | %s | %s | %s | %s | %s |' % (
            o['pokemon'], o['band'], o['band_now'], o['singles'], o['singles_gen'], o['doubles'], o['doubles_gen'],
            o['stage'], o['act'], FLOOR_ACT.get(o['band'], ''), o['too_early'], o['how'], o['where'].replace('|', '/')))
    L += ['', '## Mega Stones', '', 'Megas need the Mega Ring (Badge %d, stage %d), so a stone counts from max(%d, its '
          'own stage).' % (ring_badges, ring, ring), '',
          '| Stone | Mega | Band | NatDex | Peak singles / doubles (XY–SM) | Usable at stage | Floor | Where |',
          '|---|---|---|---|---|---|---|---|']
    for m in sorted(megas, key=lambda m: (m['band'], m['stage'])):
        L.append('| %s | %s | %s | %s | %s / %s | %d%s | %s | %s |' % (
            m['stone'], m['mega'], m['band'], m['natdex'], m['usum'], m['usum_doubles'], m['stage'],
            ' **(early by %d)**' % m['too_early'] if m['too_early'] != '' else '', FLOOR_ACT[m['band']],
            m['where'].replace('|', '/')))
    L += ['', '## Velmoran forms, rated by their stats', '',
          'Each fully evolved Velmoran form against the regular fully evolved Pokémon (no legendaries) nearest it in base '
          'stats: the %d nearest by all six stats, by base stat total and by battle profile (better attacking stat, Speed, '
          'bulk); the mean of their peak scores is its score. Checked on the regular Pokémon themselves, this lands within one '
          'band of the real one for 3 in 4. Stats only: a signature ability or move is not counted. Unevolved forms are NFE '
          '(D) and share their line\'s floor.' % K_PEERS,
          '', '| Form | BST | Score | Band | Nearest in all six stats (their band) | Stage now |', '|---|---|---|---|---|---|']
    stage = {}
    for o in out:
        if o['velmoran']: stage[o['id'] if o['id'].endswith('_1') else o['id'] + '_1'] = o['stage']
    for k in sorted(vel, key=lambda k: ('SDCBA'.find(vel[k]['band']) * -1, k)):
        r = vel[k]
        if not r['peers']: continue
        L.append('| %s (Velmoran) | %d | %.2f | %s | %s | %s |' % (k[:-2].title(), r['bst'], r['score'], r['band'],
                 ', '.join('%s %s' % p for p in r['peers']), stage.get(k, '-')))
    L += ['', '## Every rated Pokémon', '', 'See `design/pokemon_strength.csv` (one row each, with its tiers).']
    open(os.path.join(ROOT, 'design', 'POKEMON_STRENGTH.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
