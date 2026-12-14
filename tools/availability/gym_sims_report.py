#!/usr/bin/env python3
"""gym_sims_report.py - docs/GYM_SIMS.md from tools/harness/run_gym_sims.rb's two runs: with the act floors
(docs/gym_sims.json) and without them, every available Pokemon allowed (docs/gym_sims_baseline.json).

    python3 -I tools/availability/gym_sims_report.py
"""
import csv, importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOCS = os.path.join(ROOT, 'docs')
ACT = {1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V'}
FLOOR = {'S': 16, 'A': 12, 'B': 8, 'C': 4, 'D': 0, 'V': 0}
BEFORE = '99a10d0'


def held_back(n, wtype):
    """answers to Gym n's type the player could have by then that the floors keep out, strongest first"""
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'availability'))
    import stages as ST
    spec = importlib.util.spec_from_file_location('bb', os.path.join(ROOT, 'tools', 'availability', 'by_badge.py'))
    BB = importlib.util.module_from_spec(spec); spec.loader.exec_module(BB)
    # the distribution before the move (commit 99a10d0, the day the floors were set): what the floors took away
    import io, subprocess
    before = lambda f: io.StringIO(subprocess.run(['git', '-C', ROOT, 'show', BEFORE + ':design/' + f], capture_output=True,
                                                  text=True, check=True).stdout)
    rows = list(csv.DictReader(before('pokemon_by_badge.csv')))
    st = {r['id']: r for r in csv.DictReader(before('pokemon_strength.csv'))}
    s = max(x for x in range(19) if ST.next_gym(x) <= n)
    out = [r for r in rows if int(r['stage']) <= s and r['legendary'] != 'yes' and st[r['id']]['starter'] != 'yes'
           and FLOOR.get(st[r['id']]['band'], 0) > s and BB.answers([t.upper() for t in r['types'].split('/')], wtype)]
    out.sort(key=lambda r: -int(r['bst']))
    return ['%s (%s)' % (r['pokemon'], st[r['id']]['band']) for r in out]


def load(name):
    p = os.path.join(DOCS, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []


def pct(r):
    return '%d%% (%d/%d)' % (round(100.0 * r['wins'] / r['runs']), r['wins'], r['runs']) if r else '-'


def verdict(t, p, pb):
    """how a careful player fares with the floors (PREPARED is the ceiling a careful player reaches), and whether the
    floors are the reason (the same fight on the baseline pool)"""
    if p is None: return ''
    pw = p['wins'] / p['runs']; bw = pb['wins'] / pb['runs'] if pb else pw
    if pw >= 0.6: return 'makes it'
    if pw >= 0.3: return 'makes it with work' + (' (the floors cost %d points)' % round(100 * (bw - pw)) if bw - pw >= 0.15 else '')
    if bw < 0.35: return 'hard with or without the floors'
    return '**the floors wall it** (%d%% before)' % round(100 * bw)


def main():
    fl, bl = load('gym_sims.json'), load('gym_sims_baseline.json')
    get = lambda rows, n, st: next((r for r in rows if r['gym'] == n and r['style'] == st), None)
    gyms = sorted({r['gym'] for r in fl})
    runs = fl[0]['runs'] if fl else 0
    L = ['# Gym simulations with only the Pokémon available (act floors)', '',
         'Reuben, 2026-12-14: "using ONLY the pokemon available to you in the availability listed above, run simulations '
         'to see whether the teams would make them or not". `tools/harness/run_gym_sims.rb`: real Essentials v21.1 battle '
         'code with every Prismfall plugin (fields, Megas, Z-moves), AI on both sides, **Standard**, the real Warden '
         'fight (`Prismfall.gym_battle`, its field, single or double) at its level cap. %d seeded fights per cell.' % runs, '',
         '**The pool** for Gym n: every Pokémon in `design/pokemon_by_badge.csv` the player can have before Gym n, minus '
         'legendaries and the other 26 starters, minus any whose band (Smogon peak since Gen 4) isn\'t open yet: D Act I, '
         'C Act II, B Act III (from the 9th seal), A Act IV, S Act V (one banded too high stays unevolved). Plus one starter of 27 '
         'by seed. Since 2026-12-14 that IS the game: the strong Pokémon were moved to their acts (wild tables, evolution '
         'floors, gifts). **Before** = the distribution as it was before the move, every Pokémon allowed (`docs/gym_sims_baseline.json`).', '',
         '**TYPICAL** = a casual player: catches drawn toward stronger species with types spread, 1-2 levels under the '
         'cap, level-up moves and the TMs out by then, everyday held items. **PREPARED** = a careful player: the six best '
         'answers in the pool to that Warden\'s real team, all at the cap, good IVs/EVs, moves picked for the fight, role '
         'items, and from the Ring (15 badges) a Mega and a Z-crystal. Six Pokémon from Gym 1 on, as in BALANCE.md §9. '
         'The AI plays worse than a person, so read these as relative: the floors\' effect is the gap to the baseline.', '',
         '| Gym | Warden | Act | Pool (now / before) | Typical, now | Typical, before | Prepared, now | Prepared, before | Now |',
         '|---|---|---|---|---|---|---|---|---|']
    for n in gyms:
        tf, pf = get(fl, n, 'TYPICAL'), get(fl, n, 'PREPARED')
        tb, pb = get(bl, n, 'TYPICAL'), get(bl, n, 'PREPARED')
        r = pf or tf
        L.append('| %d | %s (%s%s) | %s | %d / %s | %s | %s | %s | %s | %s |' % (
            n, r['warden'], str(r['type']).title(), ', double' if r['double'] else '', ACT.get(r['act'], r['act']),
            r['pool'], (pb or tb or {}).get('pool', '-'), pct(tf), pct(tb), pct(pf), pct(pb), verdict(tf, pf, pb)))
    tot = lambda rows, st: (sum(r['wins'] for r in rows if r['style'] == st), sum(r['runs'] for r in rows if r['style'] == st))
    for name, rows in (('now', fl), ('before', bl)):
        for st in ('TYPICAL', 'PREPARED'):
            w, n = tot(rows, st)
            if not n: continue
            if name == 'now' and st == 'TYPICAL': L.append('')
            L.append('- %s, %s: %d of %d won (%d%%).' % (st.title(), name, w, n, round(100.0 * w / n)))
    hit = []
    for n in gyms:
        pf, pb = get(fl, n, 'PREPARED'), get(bl, n, 'PREPARED')
        if pf and pb and (pb['wins'] - pf['wins']) / pf['runs'] >= 0.15:
            hb = held_back(n, str(pf['type']).upper())
            what = ('%d answers held back, e.g. %s' % (len(hb), ', '.join(hb[:8]))) if hb else \
                'no answer to its type is held back: the stronger all-round picks are'
            hit.append('- **Gym %d %s** (%s, %d%% -> %d%%): %s.' % (
                n, pf['warden'], str(pf['type']).title(), round(100.0 * pb['wins'] / pb['runs']),
                round(100.0 * pf['wins'] / pf['runs']), what))
    if hit:
        L += ['', '## Where the floors cost a careful player most', '',
              'Prepared win rate before -> now, and the answers to that Warden\'s type the player could '
              'catch by then that the floors keep out (band in brackets):', ''] + hit
    crashed = sum(r.get('crashed', 0) for r in fl + bl)
    L += ['', 'Crashed fights: %d.' % crashed, '',
          'Sample teams (the first seed of each cell) are in `docs/gym_sims.json` and `docs/gym_sims_baseline.json`.']
    open(os.path.join(DOCS, 'GYM_SIMS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('gym_sims_report: wrote docs/GYM_SIMS.md (%d gyms)' % len(gyms))


if __name__ == '__main__':
    main()
