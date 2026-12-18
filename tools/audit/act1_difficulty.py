"""Difficulty from a real-battle walk (tools/harness/visual/rb_ch1/020_RealBattles.rb, RB_REAL=1): Act I, and from
2026-12-18 Acts II-III (the file keeps its first name).

    python3 -I tools/audit/act1_difficulty.py RUN.jsonl [RUN2.jsonl ...] [--md OUT.md]

Reads Captures/real_battles.jsonl (one line per battle attempt, town visit, retreat, retry and wall) and prints, per run:
the party at every Gym Leader, rival and boss against the foe's levels and the level cap; which trainer fights were lost
and how many tries and grind battles each took; and the totals a player feels (wild battles, blackouts, retreats).
"""
import json
import sys


def load(path):
    return [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]


def levels(rows):
    return sorted((r[1] for r in rows), reverse=True)


def lv_text(rows):
    lv = levels(rows)
    return '%s (avg %.1f)' % ('/'.join(map(str, lv)), sum(lv) / max(len(lv), 1)) if lv else '-'


def report(path):
    rows = load(path)
    out = ['## %s' % path.split('/')[-1], '']
    battles = [r for r in rows if r['kind'] in ('trainer', 'boss', 'wild')]
    trainers = [r for r in battles if r['kind'] == 'trainer' and not r.get('interlude')]
    wild = [r for r in battles if r['kind'] == 'wild']
    first = [r for r in trainers if r['try'] == 1]
    lost_first = [r for r in first if r['outcome'] in (2, 5)]
    walls = [r for r in rows if r['kind'] == 'wall']
    retries = [r for r in rows if r['kind'] == 'retry']
    out.append('- trainer fights: %d, lost on the first try: %d (%d%%); walls (lost every try): %d' % (
        len(first), len(lost_first), 100 * len(lost_first) // max(len(first), 1), len(walls)))
    out.append('- wild battles: %d (won %d, caught %d, lost %d); of them grind battles after a loss: %d' % (
        len(wild), sum(r['outcome'] == 1 for r in wild), sum(r['outcome'] == 4 for r in wild),
        sum(r['outcome'] in (2, 5) for r in wild), sum(r.get('grind_battles', 0) for r in retries)))
    out.append('- retreats to a Center mid-route: %d; blackouts to trainers: %d; hangs: %d' % (
        sum(r['kind'] == 'retreat' for r in rows), len(retries) + len(walls), sum(bool(r.get('hung')) for r in battles)))
    out += ['', '| # | Ch | Where | Fight | Cap | Party levels | Foe levels | Result | Tries | Grind |', '|---|---|---|---|---|---|---|---|---|---|']
    seen = {}
    for r in battles:
        if r['kind'] == 'wild':
            continue
        t = r['title']
        key = (t, r['map'])
        seen.setdefault(key, []).append(r)
    for (t, _m), tries in seen.items():
        r0, rl = tries[0], tries[-1]
        big = any(k in t for k in ('LEADER_', 'RIVAL_', 'FIXER_', 'RADICAL_', 'COMMANDER_', 'DOCTOR_')) or r0['kind'] == 'boss'
        lost_any = any(x['outcome'] in (2, 5) for x in tries)
        if not (big or lost_any):
            continue
        g = sum(x.get('grind_battles', 0) for x in retries if x['title'] == t)
        wall = any(w['title'] == t for w in walls)
        res = 'WALL' if wall else ('won' if rl['outcome'] == 1 else {2: 'lost', 5: 'draw', 3: 'fled', 4: 'caught'}.get(rl['outcome'], '?'))
        if r0.get('can_lose') and r0['outcome'] in (2, 5):
            res = 'lost (story goes on)'
        if r0.get('interlude'):
            res += ' [side story]'
        if r0.get('partner'):
            res += ' [partner]'
        out.append('| %d | %s | %s | %s | %s | %s | %s | %s | %d | %d |' % (
            r0['n'], r0.get('chapter', ''), r0['map_name'], t.replace('|', '/'), r0.get('cap'), lv_text(r0['before']),
            '/'.join(str(l) for _s, l in r0['foes']), res, len(tries), g))
    out.append('')
    return '\n'.join(out)


def main():
    argv = sys.argv[1:]
    md = None
    if '--md' in argv:
        i = argv.index('--md'); md = argv[i + 1]; del argv[i:i + 2]
    text = '\n'.join(report(p) for p in argv)
    if md:
        open(md, 'w', encoding='utf-8').write(text)
    print(text)


if __name__ == '__main__':
    main()
