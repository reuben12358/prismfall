#!/usr/bin/env python3
"""smogon_strength.py - how strong each Pokemon in the by-badge list is by Smogon's tiers, and which strong ones the
player can get earlier than their strength allows (Reuben, 2026-12-14: "we want to have all strong pokemon locked
behind later chapters aside from starters").

Strength comes from Pokemon Showdown's formats-data (Smogon's own tiers): Gen 9 singles (`tier`), Gen 9 doubles
(`doublesTier`) and National Dex singles (`natDexTier`); a species that isn't in Gen 9 takes its Gen 8 (or Gen 7)
singles and doubles tiers, the last ones it had. A Pokemon's band is its best showing in either format:

  S   Uber / AG / DUber                   the legendary-grade ones
  A   OU / UUBL / DOU                     the standard of competitive play
  B   UU / RUBL / DUU                     strong
  C   RU / NUBL                           solid
  D   NU and below, (DUU), NFE, LC        the rest

Floors (the earliest badge count each band should appear at; the proposal, set in FLOORS below):
  S at 14 badges (Act IV), A at 8 (Act III), B at 3 (Act II), C and D any time.
Starters (and their evolutions) are exempt: the player picks 1 of 27. Mega Stones are rated by the Mega's National Dex
tier and come at max(the Mega Ring's badges, the stone's).

Velmoran forms are Prismfall's own (new types and stats): Smogon has nothing to say about them, so they are listed
apart with their base stat total.

    python3 -I tools/availability/smogon_strength.py --showdown DIR    # DIR: data/formats-data.ts and the gen8/gen7 mods
    python3 -I tools/availability/smogon_strength.py                   # from the saved snapshot design/smogon_tiers.json
Writes design/POKEMON_STRENGTH.md and design/pokemon_strength.csv. Reads design/pokemon_by_badge.csv (run by_badge.py
first)."""
import argparse, csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = '/home/claude/ref/ebdx_renovation'
SNAP = os.path.join(ROOT, 'design', 'smogon_tiers.json')

S_SCORE = {'AG': 8, 'Uber': 7, 'OU': 6, 'UUBL': 5.5, 'UU': 5, 'RUBL': 4.5, 'RU': 4, 'NUBL': 3.5, 'NU': 3,
           'PUBL': 2.5, 'PU': 2, 'ZUBL': 1.5, 'ZU': 1, 'NFE': 0.5, 'LC': 0, 'LC Uber': 0.5}
D_SCORE = {'DUber': 7, 'DOU': 6, 'DUU': 4.5, '(DUU)': 2, 'DNU': 2, 'NFE': 0.5, 'LC': 0}
BANDS = [('S', 7), ('A', 5.5), ('B', 4.5), ('C', 3.5), ('D', -1)]
FLOORS = {'S': 14, 'A': 8, 'B': 3, 'C': 0, 'D': 0}
ACT = lambda b: ('Act I' if b <= 2 else 'Act II' if b <= 7 else 'Act III' if b <= 13 else 'Act IV-V' if b <= 18
                 else 'post-game')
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
    data = {'gen9': parse_formats(os.path.join(sd, 'data_formats-data.ts')),
            'gen8': parse_formats(os.path.join(sd, 'data_mods_gen8_formats-data.ts')),
            'gen7': parse_formats(os.path.join(sd, 'data_mods_gen7_formats-data.ts'))}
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


def tiers_for(sid, data):
    """(singles tier, its generation, doubles tier, its generation, natdex tier)"""
    g9 = data['gen9'].get(sid, {})
    s = d = None; sg = dg = ''
    if g9.get('tier') and g9['tier'] not in ('Illegal', 'Unreleased'): s, sg = g9['tier'], 'SV'
    if g9.get('doublesTier') and not g9.get('isNonstandard'): d, dg = g9['doublesTier'], 'SV'
    for gen, lab in (('gen8', 'SwSh'), ('gen7', 'USUM')):
        e = data[gen].get(sid, {})
        if s is None and e.get('tier') and e['tier'] not in ('Illegal', 'Unreleased') and not e.get('isNonstandard'):
            s, sg = e['tier'], lab
        if d is None and e.get('doublesTier') and not e.get('isNonstandard'): d, dg = e['doublesTier'], lab
    return s, sg, d, dg, g9.get('natDexTier')


def score(s, d, nd):
    def sc(t, table):
        if not t: return -1
        if t in table: return table[t]
        u = t.strip('()')
        return table.get(u, -1) - 0.5 if u in table else -1      # "(OU)": in the tier, low usage
    v = max(sc(s, S_SCORE), sc(d, D_SCORE))
    if v < 0: v = sc(nd, S_SCORE)                    # no tier in any recent format: National Dex alone
    return v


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

    out = []
    for r in rows:
        key = r['id']; b = int(r['badges'])
        velmoran = '(Velmoran)' in r['pokemon'] or (key.endswith('_1') and forms.get(key, '') == '' and
                                                     not key.startswith(('GIRATINA', 'INDEEDEE', 'ORICORIO')))
        sid = sd_id(key, forms)
        s, sg, d, dg, nd = tiers_for(sid, data)
        v = score(s, d, nd)
        bd = 'V' if velmoran else band(v)
        floor = FLOORS.get(bd)
        early = (floor is not None and b < floor and not from_starter(r) and r['legendary'] != 'yes' or
                 (r['legendary'] == 'yes' and b < 19))
        out.append(dict(pokemon=r['pokemon'], id=key, badges=b, act=ACT(b), band=bd, singles=s or '', singles_gen=sg,
                        doubles=d or '', doubles_gen=dg, natdex=nd or '', how=r['how'], where=r['where'],
                        starter='yes' if from_starter(r) else '', bst=r['bst'], floor=floor if floor is not None else '',
                        too_early=(floor - b) if (early and floor is not None and b < floor) else ''))

    # Mega Stones: the Mega's National Dex tier, available at max(ring, stone)
    mega_src = open(os.path.join(ROOT, 'plugins', 'Prismfall Mega', '001_Mega_Config.rb'), encoding='utf-8').read()
    ring = int(re.search(r'RING_BADGES\s*=\s*(\d+)', mega_src).group(1))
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
        e9, e7 = data['gen9'].get(sid, {}), data['gen7'].get(sid, {})
        nd = e9.get('natDexTier', '')
        s7 = e7.get('tier', '') if not e7.get('isNonstandard') else ''
        d7 = e7.get('doublesTier', '') if not e7.get('isNonstandard') else ''
        v = max(score(nd or None, None, None), score(s7 or None, d7 or None, None))
        bd = band(v)
        avail = max(ring, sb)
        lost = mp is not None and int(mp.group(1)) in unreached
        megas.append(dict(stone=stone, mega=sid, badges=avail, stone_badges=sb, natdex=nd, usum=s7, usum_doubles=d7,
                          band=bd, floor=FLOORS[bd], too_early=(FLOORS[bd] - avail) if avail < FLOORS[bd] else '',
                          where=where + (' (on a map nothing leads to)' if lost else '')))

    with open(os.path.join(ROOT, 'design', 'pokemon_strength.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader(); w.writerows(out)
    write_md(out, megas, ring)
    early = [o for o in out if o['too_early'] != '']
    print('smogon_strength: %d Pokemon rated; %d strong ones come before their floor; %d Mega Stones' % (
        len(out), len(early), len(megas)))


def write_md(out, megas, ring):
    L = ['# Pokémon strength by badge (Smogon tiers)', '',
         'Generated by `tools/availability/smogon_strength.py` from `design/pokemon_by_badge.csv` and Smogon\'s tiers '
         '(Pokémon Showdown\'s formats-data, saved in `design/smogon_tiers.json`).', '',
         '**Band** = a Pokémon\'s best showing in Smogon singles or doubles: **S** Uber/AG/DUber, **A** OU/UUBL/DOU, '
         '**B** UU/RUBL/DUU, **C** RU/NUBL, **D** the rest. Gen 9 tiers where the species is in Gen 9, else its last '
         '(Gen 8, then Gen 7). **Floor** = the earliest badge count the band should appear at: S 14 (Act IV), A 8 (Act '
         'III), B 3 (Act II). Starters and their evolutions are exempt. Velmoran forms are our own and not rated.', '']
    from collections import Counter
    L += ['## Bands by act', '', '| Act | Badges | S | A | B | C | D | Velmoran |', '|---|---|---|---|---|---|---|---|']
    for act, lo, hi in (('Act I', 0, 2), ('Act II', 3, 7), ('Act III', 8, 13), ('Act IV-V', 14, 18), ('post-game', 19, 19)):
        c = Counter(o['band'] for o in out if lo <= o['badges'] <= hi and o['starter'] != 'yes')
        L.append('| %s | %d-%d | %d | %d | %d | %d | %d | %d |' % (act, lo, hi, c['S'], c['A'], c['B'], c['C'], c['D'], c['V']))
    early = sorted([o for o in out if o['too_early'] != ''], key=lambda o: (-int(o['too_early']), o['band'], o['badges']))
    L += ['', '## Strong Pokémon that come before their floor (%d)' % len(early), '',
          '| Pokémon | Band | Singles | Doubles | Badges | Floor | Early by | How | Where / from |',
          '|---|---|---|---|---|---|---|---|---|']
    for o in early:
        L.append('| %s | %s | %s %s | %s %s | %d | %d | %s | %s | %s |' % (
            o['pokemon'], o['band'], o['singles'], o['singles_gen'], o['doubles'], o['doubles_gen'], o['badges'],
            o['floor'], o['too_early'], o['how'], o['where'].replace('|', '/')))
    me = [m for m in megas if m['too_early'] != '']
    L += ['', '## Mega Stones', '', 'Megas need the Mega Ring (Badge %d), so a stone counts from max(%d, its own badge).'
          % (ring, ring), '', '| Stone | Mega | Band | NatDex | USUM singles / doubles | Usable at | Floor | Where |',
          '|---|---|---|---|---|---|---|---|']
    for m in sorted(megas, key=lambda m: (m['band'], m['badges'])):
        L.append('| %s | %s | %s | %s | %s / %s | %d%s | %d | %s |' % (
            m['stone'], m['mega'], m['band'], m['natdex'], m['usum'], m['usum_doubles'], m['badges'],
            ' **(early by %d)**' % m['too_early'] if m['too_early'] != '' else '', m['floor'], m['where'].replace('|', '/')))
    v = [o for o in out if o['band'] == 'V']
    L += ['', '## Velmoran forms (not rated)', '', '| Pokémon | Badges | BST | Where / from |', '|---|---|---|---|']
    L += ['| %s | %d | %s | %s |' % (o['pokemon'], o['badges'], o['bst'], o['where'].replace('|', '/')) for o in v]
    L += ['', '## Every rated Pokémon', '', 'See `design/pokemon_strength.csv` (one row each, with its tiers).']
    open(os.path.join(ROOT, 'design', 'POKEMON_STRENGTH.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
