#!/usr/bin/env python3
"""wild_floors.py - move every wild slot that comes before its strength band's act to a badge-tier overlay on the same
map, opening with that act's Warden Seals (Reuben, 2026-12-14: "S band only appears in act 5, a in act 4, b in act 3,
c in act 2 and d in act 1", then "move them later").

A slot is early when the stretch it opens in (tools/availability/stages.py: the map's segment, its method's unlock, an
overlay's badges) comes before the first stretch its species' band allows (S 16, A 12, B 9, C 5 Warden Seals; the same
table as the evolution floors, tools/availability/by_badge.py). Such a slot leaves its table (a base table's other
slots take its weight, in proportion) and joins the map's overlay for that many badges ([map, 100 + b] in
pbs/encounters_badgetiers.txt, the "after Badge b" tables the rumours announce), at the levels of that tier (the level
cap while holding b badges, minus 6 to minus 3; never lower than it was) and at most 5 in weight (rare, as the
overlays are). The Pokemon stay on the maps they were placed on; they turn up once the player is strong enough to
meet them. Starters' lines, Velmoran forms (unrated) and D-band Pokemon never move. Encounter versions 1 and 2
(Bleed-spread, the Ruin Route) aren't switched on anywhere yet and are left alone; version 3 is post-game.

    python3 -I tools/availability/wild_floors.py            # report what would move
    python3 -I tools/availability/wild_floors.py --apply    # move it (a second run finds nothing)
"""
import argparse, json, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import stages as ST
import by_badge as BB
import smogon_strength as SS

BASE = os.path.join(ROOT, 'pbs', 'encounters.txt')
TIERS = os.path.join(ROOT, 'pbs', 'encounters_badgetiers.txt')
MAX_W = 5
HEAD = re.compile(r'^\[(\d+)(?:,(\d+))?\]\s*(#.*)?$')
SLOT = re.compile(r'^(\s+)(\d+),(\w+),(\d+)(?:,(\d+))?\s*(#.*)?$')
METH = re.compile(r'^(\w+)(?:,(\d+))?\s*(#.*)?$')


def parse(path):
    """[{'map', 'ver', 'head', 'blocks': [{'meth', 'line', 'slots': [[w, sp, lo, hi, indent, comment]]}], 'pre': [lines]}],
    the lines before the first section"""
    secs, pre, cur, blk = [], [], None, None
    for line in open(path, encoding='utf-8').read().split('\n'):
        m = HEAD.match(line)
        if m:
            cur = {'map': int(m.group(1)), 'ver': int(m.group(2) or 0), 'head': line, 'blocks': [], 'tail': []}
            secs.append(cur); blk = None; continue
        if cur is None:
            pre.append(line); continue
        s = SLOT.match(line)
        if s and blk is not None:
            blk['slots'].append([int(s.group(2)), s.group(3), int(s.group(4)), int(s.group(5) or s.group(4)), s.group(1), s.group(6),
                                 s.group(5) is not None])
            continue
        mm = METH.match(line)
        if mm and not line.startswith(' ') and line.strip() and not line.startswith('#'):
            blk = {'meth': mm.group(1), 'line': line, 'slots': [], 'after': []}
            cur['blocks'].append(blk); continue
        (blk['after'] if blk is not None else cur['tail']).append(line)
    return pre, secs


def dump(pre, secs):
    out = list(pre)
    for sec in secs:
        if not any(b['slots'] for b in sec['blocks']) and sec['ver'] >= 100:
            continue                                            # an overlay left empty goes
        out.append(sec['head'])
        out += sec['tail']
        for b in sec['blocks']:
            if not b['slots']: continue
            out.append(b['line'])
            for w, sp, lo, hi, ind, com, explicit in b['slots']:
                out.append('%s%d,%s,%d%s%s' % (ind or '    ', w, sp, lo, (',%d' % hi) if (hi != lo or explicit) else '', (' ' + com) if com else ''))
            out += b['after']
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true')
    a = ap.parse_args()
    sp, _names = BB.load_species('/home/claude/ref/ebdx_renovation/PBS')
    gates_all = {}
    data = json.load(open(SS.SNAP, encoding='utf-8'))
    forms = SS.form_names()
    starter_line, todo = set(), list(BB.starters())
    while todo:
        k = todo.pop()
        if k in starter_line or k not in sp: continue
        starter_line.add(k)
        todo += [t for t, m, _p in sp[k]['evos'] if m != 'None']

    def floor_badges(species):
        key = species
        base = key.partition('_')[0]
        if key.endswith('_1') and base in BB.VELMORA: return 0
        if base in BB.VELMORA and '_' not in key: return 0      # a wild Velmoran species is its Velmoran form
        if key in starter_line or base in starter_line: return 0
        if key not in gates_all:
            gates_all[key] = BB.FLOOR_BADGES.get(SS.band(SS.peak(SS.sd_id(key, forms), data)[5]), 0)
        return gates_all[key]

    maps = BB.map_info()
    pre_b, base = parse(BASE)
    pre_t, tiers = parse(TIERS)
    moves = []                                                  # (map, ver, meth, slot, from_tier, to_badges)
    for secs, is_tier in ((base, False), (tiers, True)):
        for sec in secs:
            ver, tier_b = sec['ver'], 0
            if is_tier: tier_b, ver = ver % 100, ver // 100 - 1
            if ver in (1, 2): continue
            vmin = ST.POSTGAME if ver == 3 else 0
            seg = BB.seg_of(sec['map'], maps)
            for b in sec['blocks']:
                for slot in list(b['slots']):
                    fb = floor_badges(slot[1])
                    if not fb: continue
                    stage = max(seg, BB.unlock_stage(b['meth']), vmin, ST.stage_for_badges(tier_b) if tier_b else 0)
                    if stage >= ST.stage_for_badges(fb): continue
                    moves.append((sec, b, slot, is_tier, tier_b, fb, stage))
    print('wild_floors: %d early slot(s) on %d map(s)' % (len(moves), len({m[0]['map'] for m in moves})))
    for sec, b, slot, is_tier, tier_b, fb, stage in moves:
        print('  %-28s %-10s %-12s %2d%%  %s -> after Badge %d' % (
            maps.get(sec['map'], {}).get('name', sec['map'])[:28], b['meth'], slot[1], slot[0],
            ('after Badge %d' % tier_b) if is_tier else 'base', fb))
    if not a.apply or not moves:
        return 0
    # take them out
    emptied = []
    for sec, b, slot, is_tier, tier_b, fb, stage in moves:
        b['slots'].remove(slot)
        if not is_tier:
            rest = b['slots']
            if not rest:
                emptied.append((sec['map'], b['meth'])); continue
            tot = sum(s[0] for s in rest)
            add = [slot[0] * s[0] / tot for s in rest]
            whole = [int(x) for x in add]
            left = slot[0] - sum(whole)
            for i in sorted(range(len(rest)), key=lambda i: -(add[i] - whole[i]))[:left]: whole[i] += 1
            for s, w in zip(rest, whole): s[0] += w
    if emptied:
        raise SystemExit('wild_floors: these tables would be left empty, fix them by hand first: %s' % emptied)
    # put them in the overlays
    by_key = {(s['map'], s['ver']): s for s in tiers}
    for sec, b, slot, is_tier, tier_b, fb, stage in moves:
        cap = ST.GYM_CAPS[fb] if fb < 18 else ST.FESTIVAL_CAP
        lo, hi = max(slot[2], cap - 6), max(slot[3], cap - 3)
        lo, hi = min(lo, cap), min(hi, cap)
        ver = 100 * ((sec['ver'] // 100 - 1 if is_tier else sec['ver']) + 1) + fb
        tgt = by_key.get((sec['map'], ver))
        if tgt is None:
            name = maps.get(sec['map'], {}).get('name', str(sec['map']))
            tgt = {'map': sec['map'], 'ver': ver, 'head': '[%d,%d] # %s - after Badge %d (strength floor)' % (sec['map'], ver, name, fb),
                   'blocks': [], 'tail': [], 'new': True}
            by_key[(sec['map'], ver)] = tgt
            tiers.append(tgt)
        blk = next((x for x in tgt['blocks'] if x['meth'] == b['meth']), None)
        if blk is None:
            blk = {'meth': b['meth'], 'line': b['meth'], 'slots': [], 'after': []}
            tgt['blocks'].append(blk)
        old = next((s for s in blk['slots'] if s[1] == slot[1]), None)
        if old:
            old[0] = min(MAX_W, old[0] + slot[0]); old[2] = min(old[2], lo); old[3] = max(old[3], hi)
        else:
            blk['slots'].append([min(MAX_W, slot[0]), slot[1], lo, hi, '    ', None, True])
    # new sections go in map order after the old ones, under one banner
    old_secs = [s for s in tiers if not s.get('new')]
    new_secs = sorted([s for s in tiers if s.get('new')], key=lambda s: (s['map'], s['ver']))
    banner = {'map': -1, 'ver': 100, 'head': '', 'blocks': [], 'tail': []}
    text_t = dump(pre_t, old_secs)
    if new_secs:
        text_t = text_t.rstrip('\n') + '\n\n' + '\n'.join([
            '#===============================================================================',
            '# STRENGTH FLOORS (2026-12-14): Pokemon moved here from earlier tables by tools/availability/wild_floors.py,',
            '# so none comes before its strength band\'s act (S 16, A 12, B 9, C 5 Warden Seals; design/POKEMON_STRENGTH.md).',
            '#===============================================================================']) + '\n' + dump([], new_secs)
    open(TIERS, 'w', encoding='utf-8').write(text_t.rstrip('\n') + '\n')
    open(BASE, 'w', encoding='utf-8').write(dump(pre_b, base).rstrip('\n') + '\n')
    print('wild_floors: moved %d slot(s); %d new overlay section(s)' % (len(moves), len(new_secs)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
