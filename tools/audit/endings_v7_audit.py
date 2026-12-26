#!/usr/bin/env python3
"""Exact 78,732-history verifier for the v8 Multi-Ending & Ruin Architecture (Gemini, 2026-12-26).

Built directly on Claude's live-table loader (`tools/audit/endings_reach.py`) so every number is
read straight out of the real Ruby tables (`085_WhoYouBecome.rb`, `052_RebootTallies.rb`,
`079_TippingPoint.rb`) and 100% reproducible by Claude — zero Monte Carlo approximations and
zero uncommitted scratch scripts.

Checks:
  1. Exact 78,732-history enumeration under BOTH current live 085 weights (throne=3) AND
     proposed v8 balanced weights (throne=2 + pre-throne cumulative tie-break).
  2. Exact reachability of Route I (1A/1B/1C/1D/1E), Route II (entry + 2A/2B culmination),
     Route III (entry + 3A/3B culmination), and Route IV Ruin (079 non-circular bound + 4A/4B).
  3. Complete static validation of `SHOWCASE_SCRIPTBOOK.md` (all 42 dialogue boxes <= 2 lines,
     <= 95 rendered chars) + canon/leak checks across `SHOWCASE_SCRIPTBOOK.md` and
     `docs/STORY_REVIEW_PACKET_V8.md` (0 banned/retired words, 0 Pokémon-control collar gadgets,
     0 stale Covenant / 30-year-ahead / Zenith-harbor / 20-year Zygarde contradictions).

Usage:
    python3 -I tools/audit/endings_v7_audit.py
    python3 -I tools/audit/endings_v7_audit.py --check
"""
import collections
import itertools
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import endings_reach as ER  # noqa: E402

V7_DIR = os.path.join(ROOT, 'gemini_recommends', '2026-12-26_v7-multi-ending-and-ruin-architecture')
SCRIPTBOOK = os.path.join(V7_DIR, 'SHOWCASE_SCRIPTBOOK.md')
PROPOSAL = os.path.join(V7_DIR, 'PROPOSAL.md')
PACKET = os.path.join(ROOT, 'docs', 'STORY_REVIEW_PACKET_V8.md')

BELIEFS = ER.BELIEFS


def lead_with_mode(W, keys, c, tie_mode='latest'):
    s = {b: 0 for b in BELIEFS}
    for k in keys:
        for b, n in W[k][c[k]].items():
            s[b] += n
    top = max(s.values())
    level = [b for b in BELIEFS if s[b] == top]
    if len(level) == 1:
        return level[0], s
    if tie_mode == 'pre_throne_then_latest':
        pre = {b: 0 for b in BELIEFS}
        for k in keys[:-1]:
            for b, n in W[k][c[k]].items():
                pre[b] += n
        ptop = max(pre[b] for b in level)
        plevel = [b for b in level if pre[b] == ptop]
        if len(plevel) == 1:
            return plevel[0], s
        for k in reversed(keys[:-1]):
            said = {b: n for b, n in W[k][c[k]].items() if b in plevel}
            if len(said) == 1:
                return max(said, key=said.get), s
        return plevel[0], s
    for k in reversed(keys):
        said = {b: n for b, n in W[k][c[k]].items() if b in level}
        if len(said) == 1:
            return max(said, key=said.get), s
    return level[0], s


def run_enumeration(D, throne_w, tie_mode):
    W = {k: {v: dict(m) for v, m in d.items()} for k, d in D['weights'].items()}
    keys = list(W)
    throne = keys[-1]
    for v in W[throne]:
        for b in W[throne][v]:
            W[throne][v][b] = throne_w
    throne_belief = {v: max(by, key=by.get) for v, by in W[throne].items()}

    total = ignition = alive = 0
    same_th = flips = picks_all = 0
    by_lead = collections.Counter()
    r1 = collections.Counter()
    r2_elig = r2_2a = r2_2b = 0
    r3_elig = r3_3a = r3_3b = 0
    r4_4b = r4_4a_locked = 0
    story_w_max = 0

    for vals in itertools.product(*[list(W[k]) for k in keys]):
        c = dict(zip(keys, vals))
        if not ER.possible(c):              # Reid only rides in if you covered for him (Claude, 2026-12-27)
            continue
        total += 1
        sw = ER.story_weight(D, c)
        if sw > story_w_max:
            story_w_max = sw
        out = ER.turned_out(D, c)
        if not out and ER.plates_lost(D, c) >= D['ignition_at']:
            ignition += 1
            continue
        alive += 1
        who, s = lead_with_mode(W, keys, c, tie_mode)
        by_lead[who] += 1
        same_th += (who == throne_belief[c[throne]])
        others = [lead_with_mode(W, keys, dict(c, **{throne: v}), tie_mode)[0] for v in W[throne] if v != c[throne]]
        flips += any(o != who for o in others)
        picks_all += (len(set(others + [who])) == 3)

        roman_clean = c['ch8_reids_bridge'] not in ('cover', 'let_cross')
        astrid_ok = c['ch10_standoff'] != 'hollis'
        if len(out) == 3 and roman_clean and astrid_ok:
            r1['1E_elig'] += 1
        if not out:
            r1['1D'] += 1
        else:
            r1[{'land': '1A', 'people': '1B', 'sums': '1C'}[who]] += 1

        # Route II: Act I (ch1, ch2, ch4) sums >= 3
        act1_sums = sum(W[k][c[k]].get('sums', 0) for k in keys[:3])
        if act1_sums >= 3:
            r2_elig += 1
            if who == 'sums' and len(out) <= 1:
                r2_2b += 1
            else:
                r2_2a += 1

        # Route III: Ch 1-8 (ch1, ch2, ch4, ch6, ch8) land + people >= 5
        pre9_lp = sum(W[k][c[k]].get('land', 0) + W[k][c[k]].get('people', 0) for k in keys[:5])
        if pre9_lp >= 5:
            r3_elig += 1
            if c['ch12_throne'] == 'zygarde' or (len(out) >= 2 and astrid_ok):
                r3_3a += 1
            else:
                r3_3b += 1

        # Route IV: 4B bond foundation (people >= 7 OR (cover && spare))
        if s['people'] >= 7 or (c['ch8_reids_bridge'] == 'cover' and c['ch11_broadcast'] == 'spare'):
            r4_4b += 1
        else:
            r4_4a_locked += 1

    return {
        'total': total, 'ignition': ignition, 'alive': alive, 'story_w_max': story_w_max,
        'by_lead': by_lead, 'same_th': same_th, 'flips': flips, 'picks_all': picks_all,
        'r1': r1, 'r2_elig': r2_elig, 'r2_2a': r2_2a, 'r2_2b': r2_2b,
        'r3_elig': r3_elig, 'r3_3a': r3_3a, 'r3_3b': r3_3b,
        'r4_4b': r4_4b, 'r4_4a_locked': r4_4a_locked,
    }


def check_scriptbook():
    raw = open(SCRIPTBOOK, encoding='utf-8').read()
    boxes = []
    cur = []
    for line in raw.splitlines():
        if line.startswith('> '):
            cur.append(line[2:].rstrip())
        else:
            if cur:
                boxes.append(cur)
                cur = []
    if cur:
        boxes.append(cur)

    errors = []
    max_chars = 0
    max_lines = 0
    dlg_boxes = [b for b in boxes if re.match(r'\*\*[A-Z][A-Z0-9 .&\-]+\*\*', b[0])]
    for idx, b in enumerate(dlg_boxes, 1):
        dlg = [ln.strip() for ln in b[1:] if ln.strip()]
        if not dlg:
            errors.append(f'box {idx}: empty dialogue')
            continue
        rendered = ' '.join(re.sub(r'\*([^*]+)\*', r'\1', ln) for ln in dlg)
        max_lines = max(max_lines, len(dlg))
        max_chars = max(max_chars, len(rendered))
        if len(dlg) > 2:
            errors.append(f'box {idx}: {len(dlg)} lines (> 2): {rendered[:60]}')
        if len(rendered) > 95:
            errors.append(f'box {idx}: {len(rendered)} chars (> 95): {rendered}')

    forbidden = [
        (r'\b(Kestrel|Valen|Morwen|Voss|Hesper|Meridian|Octave)\b', 'banned pre-reboot name'),
        (r'\b(dampener collar|tether clamp|control collar)\b', 'banned Pokémon-control gadget'),
        (r'\bCovenant\b', 'stale Covenant term (should be Jewel)'),
        (r'thirty years ahead', 'stale 30-year age clash'),
        (r'keep the harbor warm', 'stale Zenith/Saltmere geography clash'),
        (r'twenty years', 'stale 20-year Zygarde clock (should be 12 years)'),
    ]
    for path, label in ((SCRIPTBOOK, 'scriptbook'), (PACKET, 'review_packet')):
        if not os.path.exists(path):
            errors.append(f'missing {label}: {os.path.relpath(path, ROOT)}')
            continue
        txt = open(path, encoding='utf-8').read()
        for pat, why in forbidden:
            for m in re.finditer(pat, txt, re.I):
                errors.append(f'{label} {why}: {m.group(0)!r}')
    return len(dlg_boxes), max_lines, max_chars, errors


def main(argv):
    D = ER.load()
    # The rebalance is in the game since 2026-12-27 (085; PF-54 step 2). `was` is kept to show what it changed.
    was = run_enumeration(D, throne_w=3, tie_mode='latest')
    live_w = {n for by in D['weights']['ch12_throne'].values() for n in by.values()}
    prop = live = run_enumeration(D, throne_w=max(live_w), tie_mode='pre_throne_then_latest')
    pc = lambda n, d: '%.1f%%' % (100.0 * n / d)

    print('endings_v7_audit: %d exact histories from live 085/052/079 (Ignition GO: %d = %s, surviving: %d)' % (
        live['total'], live['ignition'], pc(live['ignition'], live['total']), live['alive']))
    for label, R in (('BEFORE 2026-12-27 (throne=3, latest tie)', was), ('LIVE 085 (throne=%d, pre-throne tie)' % max(live_w), live)):
        a = R['alive']
        print('\n[%s]' % label)
        print('  Beliefs: people=%s, sums=%s, land=%s' % (
            pc(R['by_lead']['people'], a), pc(R['by_lead']['sums'], a), pc(R['by_lead']['land'], a)))
        print('  Throne: same=%s, flips=%s, picks_all_3=%s' % (
            pc(R['same_th'], a), pc(R['flips'], a), pc(R['picks_all'], a)))
        print('  Route I (1D overrides 1A/1B/1C): 1A=%s, 1B=%s, 1C=%s, 1D=%s | 1E eligible=%d (%s)' % (
            pc(R['r1']['1A'], a), pc(R['r1']['1B'], a), pc(R['r1']['1C'], a),
            pc(R['r1']['1D'], a), R['r1']['1E_elig'], pc(R['r1']['1E_elig'], a)))
        print('  Route II (Act1 sums>=3): elig=%s -> 2A=%s, 2B=%s' % (
            pc(R['r2_elig'], a), pc(R['r2_2a'], R['r2_elig']), pc(R['r2_2b'], R['r2_elig'])))
        print('  Route III (Ch1-8 land+people>=5): elig=%s -> 3A=%s, 3B=%s' % (
            pc(R['r3_elig'], a), pc(R['r3_3a'], R['r3_elig']), pc(R['r3_3b'], R['r3_elig'])))
        print('  Route IV (079 max story weight=%d/%d, 0-bribe=unreachable, 1-bribe=%d/%d): 4B bond-elig=%s, 4A locked=%s' % (
            R['story_w_max'], D['tip'], R['story_w_max'] + D['favour'], D['tip'],
            pc(R['r4_4b'], a), pc(R['r4_4a_locked'], a)))

    n_boxes, max_l, max_c, sb_errs = check_scriptbook()
    print('\nScriptbook (%s) + Packet (%s): %d boxes, max_lines=%d (<=2), max_chars=%d (<=95), %d error(s)' % (
        os.path.relpath(SCRIPTBOOK, ROOT), os.path.relpath(PACKET, ROOT), n_boxes, max_l, max_c, len(sb_errs)))
    for e in sb_errs:
        print('  ERR:', e)

    if '--check' in argv:
        bad = list(sb_errs)
        for k in ('1A', '1B', '1C', '1D', '1E_elig'):
            if prop['r1'][k] == 0:
                bad.append(f'Route I {k} unreachable')
        if prop['r2_2a'] == 0 or prop['r2_2b'] == 0:
            bad.append('Route II 2A/2B unreachable')
        if prop['r3_3a'] == 0 or prop['r3_3b'] == 0:
            bad.append('Route III 3A/3B unreachable')
        if prop['r4_4b'] == 0 or prop['r4_4a_locked'] == 0:
            bad.append('Route IV 4A/4B unreachable')
        if prop['story_w_max'] + D['favour'] >= D['tip']:
            bad.append('079 tipping point reachable with <= 1 Vex offer!')
        if prop['picks_all'] / prop['alive'] > 0.10:
            bad.append('The throne picks all 3 in > 10% of histories')
        if bad:
            print('endings_v7_audit: FAIL: ' + '; '.join(bad))
            return 1
        print('endings_v7_audit: OK')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
