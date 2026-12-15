#!/usr/bin/env python3
"""wild_floors.py - move every wild slot that comes before its strength band's act to a badge-tier overlay on the same
map, opening with that act's Warden Seals (Reuben, 2026-12-14: "S band only appears in act 5, a in act 4, b in act 3,
c in act 2 and d in act 1", then "move them later").

A slot is early when the stretch it opens in (tools/availability/stages.py: the map's segment, its method's unlock, an
overlay's badges) comes before its LINE's floor: the act its strongest member's band opens in (S 16, A 12, B 9, C 5
Warden Seals; design/line_floors.json from tools/availability/by_badge.py; Reuben: "balance strictly from late game
form strength"). A Magikarp moves with Gyarados; nothing's evolution is held back. Such a slot leaves its table (a base table's other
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


FAMILIES = (('Land', 'grass'), ('Cave', 'cave'), ('Water', 'surf'), ('OldRod', 'rod'), ('GoodRod', 'rod'),
            ('SuperRod', 'rod'), ('RockSmash', 'smash'), ('Headbutt', 'headbutt'))


NEAR = {'grass': ('cave', 'headbutt'), 'cave': ('grass', 'smash'), 'smash': ('cave',), 'headbutt': ('grass',),
        'surf': ('rod',), 'rod': ('surf',)}      # where a refill may also look, a step further from home


def family(meth):
    return next((f for p, f in FAMILIES if meth.startswith(p)), meth)


def sp_types():
    sp, _names = BB.load_species('/home/claude/ref/ebdx_renovation/PBS')
    return {k: d['types'] for k, d in sp.items()}


def too_young(spc, lo, prevo):
    """True when a wild `spc` at Lv `lo` would be under the level it evolves at (validate_encounters' rule: up to
    EVO_TOLERANCE early for a level evolution; a stone, trade or friendship evolution not below NONLEVEL_EVO_MIN)"""
    pv = prevo.get(spc)
    if not pv: return False
    meth, par = pv[1], pv[2]
    if meth == 'Level' or meth in BB.VE.LEVEL_METHODS or meth.startswith('Level'):
        try: return lo < int(par) - BB.VE.EVO_TOLERANCE
        except ValueError: return False
    return lo < BB.VE.NONLEVEL_EVO_MIN


def refill(base, taken, maps, floor_badges, types, exclude):
    """Each base table that lost early slots gets their weight back as Pokemon that belong at that point of the story:
    species already wild in the same act, in the same kind of encounter (grass, cave, surf, rods, Rock Smash, Headbutt),
    on a map no later than this one, whose whole line may appear here (its floor is not after this stretch) and that the
    table doesn't have yet, and not under the level they evolve at (a step further from home too when that's short:
    NEAR). The kingdom's own types first, then the same kind of encounter, those met in the same kingdom, the most
    widespread; one newcomer for each Pokemon that left, up to five and at least 4% each, at the levels of the slots
    that left, none of them breaking a Warden gate (Revision 16). A table with nothing to
    offer spreads the weight over what it keeps, in proportion. Returns (refilled, rescaled)."""
    pool = {}                                        # (act, family) -> {species: [(seg, kingdom)]}
    for sec in base:
        if sec['ver'] != 0: continue
        seg = BB.seg_of(sec['map'], maps)
        if seg is None: continue
        kd = maps.get(sec['map'], {}).get('kingdom', '')
        for b in sec['blocks']:
            for sl in b['slots']:
                pool.setdefault((ST.act_of(seg), family(b['meth'])), {}).setdefault(sl[1], []).append((seg, kd))
    ktypes = getattr(BB.VE, 'KINGDOM_TYPES', {})
    vsp, prevo = BB.VE.parse_species('/home/claude/ref/ebdx_renovation/PBS')
    gates, grules = BB.VE.load_gates()

    def gate_errors(slots, stage):
        errs = []
        BB.VE.gate_check([(x[0], x[1]) for x in slots], ST.badges_held(stage), vsp, gates, grules, '', errs)
        return len(errs)
    done = scaled = 0
    for t in taken.values():
        sec, b, stage, w = t['sec'], t['b'], t['stage'], t['w']
        seg = BB.seg_of(sec['map'], maps)
        kd = maps.get(sec['map'], {}).get('kingdom', '')
        have = {sl[1] for sl in b['slots']}
        cands, fam = {}, family(b['meth'])
        for dist, f in enumerate((fam,) + NEAR.get(fam, ())):
            for spc, seen in pool.get((ST.act_of(seg), f), {}).items():
                if spc in have or spc in cands or '%d:%s:%s' % (sec['map'], b['meth'], spc) in exclude: continue
                if ST.stage_for_badges(floor_badges(spc)) > stage: continue
                seen = [x for x in seen if x[0] <= seg]
                if not seen or too_young(spc, t['lo'], prevo): continue
                fit = bool(set(types.get(spc, [])) & ktypes.get(kd, set()))
                cands[spc] = (not fit, dist, -sum(1 for x in seen if x[1] == kd), -len(seen), spc)
        cands = sorted(cands.values())
        n = min(len(cands), max(1, min(t['n'], 5)), max(1, w // 4))      # as many as left, up to 5, at least 4% each
        if n == 0:
            rest = b['slots']
            if not rest:
                raise SystemExit('wild_floors: %d %s would be left empty with nothing to refill it' % (sec['map'], b['meth']))
            tot = sum(x[0] for x in rest)
            add = [w * x[0] / tot for x in rest]
            whole = [int(x) for x in add]
            for i in sorted(range(len(rest)), key=lambda i: -(add[i] - whole[i]))[:w - sum(whole)]: whole[i] += 1
            for x, ww in zip(rest, whole): x[0] += ww
            scaled += 1
            continue
        lo, hi = t['lo'], t['hi']
        share = [w // n + (1 if i < w % n else 0) for i in range(n)]
        picks = []                                   # each newcomer must keep the Warden gates (Revision 16) as they were
        for *_rank, spc in cands:
            if len(picks) == n: break
            trial = b['slots'] + [[ww, x] for x, ww in zip(picks + [spc], share)]
            trial.append([w - sum(share[:len(picks) + 1]), '_'])     # the weight still to place, as nobody
            if gate_errors(trial, stage) <= gate_errors(b['slots'] + [[w, '_']], stage): picks.append(spc)
        if len(picks) < n:
            share = [w // max(1, len(picks)) + (1 if i < w % max(1, len(picks)) else 0) for i in range(len(picks))]
        if not picks:
            raise SystemExit('wild_floors: %d %s: every newcomer would break a Warden gate; exclude or fix by hand'
                             % (sec['map'], b['meth']))
        for spc, ww in zip(picks, share):
            b['slots'].append([ww, spc, lo, hi, '    ', None, hi != lo])
            pool.setdefault((ST.act_of(seg), fam), {}).setdefault(spc, []).append((seg, kd))
        done += 1
    return done, scaled


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--exclude', action='append', help='MAP:METHOD:SPECIES a refill may not add (repeatable)')
    a = ap.parse_args()
    lines = json.load(open(BB.LINE_JSON, encoding='utf-8'))      # by_badge.py: each line's floor (its strongest member)

    def floor_badges(species):
        return lines.get(species, 0)           # a Velmora species' plain key carries its Velmoran line's floor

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
    # take them out; a base table that loses slots is refilled (refill())
    taken = {}
    for sec, b, slot, is_tier, tier_b, fb, stage in moves:
        b['slots'].remove(slot)
        if not is_tier:
            t = taken.setdefault(id(b), {'sec': sec, 'b': b, 'stage': stage, 'w': 0, 'n': 0, 'lo': slot[2], 'hi': slot[3]})
            t['w'] += slot[0]; t['n'] += 1; t['lo'] = min(t['lo'], slot[2]); t['hi'] = max(t['hi'], slot[3])
    refilled, scaled = refill(base, taken, maps, floor_badges, sp_types(), set(a.exclude or []))
    print('wild_floors: %d table(s) refilled with Pokemon that belong there, %d only rescaled' % (refilled, scaled))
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
