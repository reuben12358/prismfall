#!/usr/bin/env python3
"""quest_fights.py - every trainer a Trial quest fights, against the quest's own board level (Claude, 2026-12-25).

A quest's scenes name their fights as [:CLASS, "Name", version] (plugins/Prismfall Trials/1*.rb, the tr.quest blocks);
the teams are in pbs/trainers.txt and pbs/trainers_trials.txt. The board shows the quest's :rec_level, and Cap Lock
(Core 042) only ever adds levels to a quest fight, so a team built far under that number stays far under it for good.
Found 2026-12-25: twelve quests whose fights were 5 to 32 levels under their board (teams borrowed from an earlier
chapter of the story, or left on the old curve when the quest's unlock moved).

    python3 -I tools/audit/quest_fights.py          flags only
    python3 -I tools/audit/quest_fights.py --all    every fight

UNDER  the team's Standard ace is more than 6 under the quest's board level (a gauntlet's first bouts run 4-5 under)
BOARD  the board level itself is over the cap the quest opens at, or more than 8 under it ("badges >= N" unlocks)
A fight over the board level is not flagged: optional fights are allowed to be hard. Exit 0 always."""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UNDER_BY = 6


def caps():
    src = open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '001_Config.rb'), encoding='utf-8').read()
    gyms = [int(x) for x in re.findall(r'\bcap:\s*(\d+)', src.split('GYMS', 1)[1].split('\n  ]', 1)[0])] if 'GYMS' in src else []
    return (gyms if len(gyms) == 18 else [25, 30, 35, 40, 44, 48, 52, 55, 59, 63, 67, 70, 74, 78, 82, 85, 88, 90]) + [95]


def teams():
    out = {}
    for f in glob.glob(os.path.join(ROOT, 'pbs', 'trainers*.txt')):
        cur = None
        for ln in open(f, encoding='utf-8'):
            m = re.match(r'\[(\w+),([^,\]]+)(?:,(\d+))?\]', ln)
            if m:
                cur = (m.group(1), m.group(2), int(m.group(3) or 0)); out[cur] = []; continue
            m = re.match(r'Pokemon\s*=\s*(\w+),(\d+)', ln)
            if m and cur: out[cur].append(int(m.group(2)))
    return out


def segments():
    import json
    try:
        return {m['id']: m['segment'] for m in json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))['maps']
                if isinstance(m.get('segment'), int) and not m.get('postgame')}
    except Exception:
        return {}


SEGMENT = segments()


def main():
    cp, tm = caps(), teams()
    rows = []
    boards = set()
    for f in sorted(glob.glob(os.path.join(ROOT, 'plugins', 'Prismfall Trials', '1*.rb'))):
        src = open(f, encoding='utf-8').read()
        # tr.quest(:ID, ...) and the helpers that wrap it: pf_reboot_simple_quest(tr, :ID, ...) (found 12-26: Orchard Troop's
        # board said Lv 23 for a quest that opens at eight badges, and this check never read a helper's quest)
        for p in re.split(r'\n(?=\w+\.(?:quest|call)\(:|\w*quest\w*\(\w+, :)', src):
            m = re.match(r'\w+\.quest\(:(\w+)', p) or re.match(r'\w*quest\w*\(\w+, :(\w+)', p)
            if not m: continue
            rec = re.search(r':rec_level\s*=>\s*(\d+)', p)
            unl = re.search(r':unlock\s*=>\s*"([^"]*)"', p)
            b = re.search(r'badges >= (\d+)', unl.group(1)) if unl else None
            rec = int(rec.group(1)) if rec else None
            ch = re.search(r'var\(102\) >= (\d+)', unl.group(1)) if unl else None      # a chapter gate: chapter n is walked holding n - 1 badges
            held = max(int(b.group(1)) if b else 0, int(ch.group(1)) - 1 if ch else 0) if (b or ch) else None
            # a quest also waits for its giver's map: one in a later town opens when the road gets there (maps.json `segment`)
            qm = re.search(r':map\s*=>\s*(\d+)', p)
            seg = SEGMENT.get(int(qm.group(1))) if qm else None
            if held is not None and seg is not None: held = max(held, seg)
            cap = cp[min(held, len(cp) - 1)] if held is not None else None
            # Chapter 1 runs from Lv 5 to its cap, so a no-badge board may sit anywhere under it
            if rec and cap and (rec > cap or (rec < cap - 8 and held > 0)): boards.add((m.group(1), rec, cap))
            seen = set()
            for t in re.finditer(r'\[:(\w+),\s*"([^"]+)",\s*(\d+)\]', p):
                k = (t.group(1), t.group(2), int(t.group(3)))
                if k in seen or not tm.get(k): continue
                seen.add(k)
                rows.append((m.group(1), rec, cap, k, max(tm[k]), len(tm[k])))
    flagged = 0
    for q, rec, cap, k, ace, n in sorted(rows, key=lambda r: (r[1] or 0, r[0])):
        fl = 'UNDER' if rec and ace < rec - UNDER_BY else ''
        if fl: flagged += 1
        if fl or '--all' in sys.argv:
            print('%-5s %-24s board %-3s cap %-4s %s %s v%d  ace %d (%d)' % (fl, q, rec, cap or '-', k[0], k[1], k[2], ace, n))
    for q, rec, cap in sorted(boards):
        print('BOARD %-24s board %d, opens at cap %d' % (q, rec, cap))
    print('quest_fights: %d fights in %d quests, %d under their board, %d boards off their cap' % (
        len(rows), len({r[0] for r in rows}), flagged, len(boards)))


if __name__ == '__main__':
    main()
