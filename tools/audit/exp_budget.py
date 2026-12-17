#!/usr/bin/env python3
"""exp_budget.py - does a team keep up with the road without grinding? (the EXP the game hands out, by badge)

    python3 -I tools/audit/exp_budget.py [--wilds 4] [--no-expall] [--md OUT.md]

A model, not a playthrough: six Pokémon (Medium Fast growth) walk the built maps in order (badge segment, then hops
from Ferrow's Landing: tools/audit/level_ramp.py), beat every route and gym-floor trainer once and WILDS wild Pokémon on
each map with grass or a cave table, then the Warden, with the game's own EXP formula (scaled by level, no trainer
bonus, the Exp. All's half share for the five that didn't fight, the level cap). No grinding, no losses, no story
bosses' EXP. Every optional side map counts, so this is the most a player has without grinding.
It answers one question per badge: the level the team reaches the gym with, against the cap and the trainers' aces.
Checked against the real-battle walks of Act I (design/ACT1_DIFFICULTY.md): within a level at Gyms 1-4.
"""
import collections, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import level_ramp as LR  # noqa: E402
import trainer_bands as TB  # noqa: E402

BASE_PBS = os.environ.get('PRISM_BASE_PBS', '/home/claude/run_trhA/PBS')


def base_exp():
    out = {}
    for f in ('pokemon.txt', 'pokemon_forms.txt', 'pokemon_base_Gen_9_Pack.txt'):
        p = os.path.join(BASE_PBS, f)
        if not os.path.exists(p): continue
        for b in re.split(r'\n(?=\[)', open(p, encoding='utf-8', errors='replace').read()):
            m = re.match(r'\[([A-Z0-9_]+)(?:,\d+)?\]', b)
            e = re.search(r'^BaseExp\s*=\s*(\d+)', b, re.M)
            if m and e: out.setdefault(m.group(1), int(e.group(1)))
    return out


def teams_species():
    out = {}
    for b in re.split(r'\n(?=\[)', open(os.path.join(ROOT, 'pbs', 'trainers.txt'), encoding='utf-8').read()):
        m = re.match(r'\[(\w+)\s*,\s*([^,\]]+?)\s*(?:,\s*(\d+))?\]', b.split('\n', 1)[0].strip())
        if m:
            out[(m.group(1), m.group(2).strip(), int(m.group(3) or 0))] = \
                [(s, int(l)) for s, l in re.findall(r'^\s*Pokemon\s*=\s*(\w+)\s*,\s*(\d+)', b, re.M)]
    return out


def wild_tables():
    out = {}
    for b in re.split(r'\n(?=\[\d+)', open(os.path.join(ROOT, 'pbs', 'encounters.txt'), encoding='utf-8').read()):
        m = re.match(r'\[(\d+)(?:,(\d+))?\]', b)
        if not m or m.group(2) not in (None, '0'): continue
        sec, slots = None, []
        for line in b.split('\n')[1:]:
            s = line.strip()
            mm = re.match(r'(\d+),([A-Z0-9_]+),(\d+)(?:,(\d+))?', s)
            if mm and sec in ('Land', 'Cave'):
                slots.append((int(mm.group(1)), mm.group(2), (int(mm.group(3)) + int(mm.group(4) or mm.group(3))) / 2.0))
            elif s and not mm and not s.startswith('#'):
                sec = s.split(',')[0]
        if slots: out[int(m.group(1))] = slots
    return out


def gyms():
    src = open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '001_Config.rb'), encoding='utf-8').read()
    return re.findall(r'trainer_name:\s*"([^"]+)",\s*trainer_type:\s*:(\w+)', src)


def main():
    wilds = int(sys.argv[sys.argv.index('--wilds') + 1]) if '--wilds' in sys.argv else 4
    expall = '--no-expall' not in sys.argv
    bx, tsp, wt = base_exp(), teams_species(), wild_tables()
    cap_of = TB.caps()
    maps = {v['id']: v for v in json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))['maps']}
    g = LR.graph()
    dist = {100: 0}; q = collections.deque([100])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)

    def seg(mid):
        s = (maps.get(mid) or {}).get('segment')
        if s is None: s = (maps.get((maps.get(mid) or {}).get('parent')) or {}).get('segment')
        return s
    on_map = collections.defaultdict(list)
    for mid, cls, name, v in TB.calls():
        if TB.STORY.search(cls) or TB.SKIP.search(cls) or 920 <= mid <= 930: continue
        if tsp.get((cls, name, v)): on_map[mid].append(tsp[(cls, name, v)])
    order = sorted((m for m in set(on_map) | set(wt) if seg(m) is not None and m in dist), key=lambda m: (seg(m), dist[m], m))
    exp = [125.0] * 6                      # six at Lv 5
    turn = [0]

    def level(e): return max(1, int(round(e ** (1 / 3.0) - 0.5 + 1e-9)) if False else int(e ** (1 / 3.0) + 1e-9))

    def ko(species, lf, cap):
        b = bx.get(species, 100)
        i = turn[0] % 6; turn[0] += 1
        for k in range(6):
            if k != i and not expall: continue
            lp = level(exp[k])
            if lp >= cap: continue
            a = b * lf / 5.0
            if k != i: a /= 2.0
            gain = int(a * ((2 * lf + 10.0) / (lf + lp + 10.0)) ** 2.5) + (1 if k == i else 0)
            exp[k] = min(exp[k] + gain, cap ** 3)

    gy = gyms()
    rows = []
    cur = None; first = None; foes = []
    def close(s):
        if s is None: return
        cap = cap_of[min(s, len(cap_of) - 1)]
        arrive = sum(level(e) for e in exp) / 6.0
        leader = tsp.get((gy[s][1], gy[s][0], 0)) if s < len(gy) else None
        rows.append((s, cap, first, arrive, min(foes) if foes else None, max(foes) if foes else None,
                     ('%d-%d' % (min(l for _s, l in leader), max(l for _s, l in leader))) if leader else '-'))
        if leader:
            for sp, l in leader: ko(sp, l, cap_of[min(s + 1, len(cap_of) - 1)])
    for mid in order:
        s = seg(mid)
        if s != cur:
            close(cur); cur = s; first = sum(level(e) for e in exp) / 6.0; foes = []
        cap = cap_of[min(s, len(cap_of) - 1)]
        if mid in wt:
            tot = float(sum(r for r, _sp, _l in wt[mid]))
            for n in range(wilds):
                r, sp, l = wt[mid][n % len(wt[mid])]
                ko(sp, l, cap)
        for team in on_map.get(mid, []):
            foes.append(max(l for _s, l in team))
            for sp, l in team: ko(sp, l, cap)
    close(cur)
    out = ['| Badges | Cap | Team enters at | Team reaches the gym at | Route trainers\' aces | Warden |', '|---|---|---|---|---|---|']
    for s, cap, a0, a1, lo, hi, lead in rows:
        out.append('| %d | %d | %.1f | %.1f | %s | %s |' % (s, cap, a0, a1, ('%d-%d' % (lo, hi)) if lo else '-', lead))
    text = '\n'.join(out)
    if '--md' in sys.argv: open(sys.argv[sys.argv.index('--md') + 1], 'w', encoding='utf-8').write(text + '\n')
    print(text)


if __name__ == '__main__':
    main()
